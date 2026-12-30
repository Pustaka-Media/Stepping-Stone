<h1>Qubit dan Representasi Informasi Kuantum</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Representasi qubit, geometri bola Bloch, matriks densitas, jarak jejak dan fidelitas, sistem multi-qubit dan keterbelitan, encoding klasik-kuantum, realisasi fisik qubit, pengukuran dan readout, qudit dan sistem kontinu, kanal Kraus, stabilizer, pemetaan fermion, teleportasi, kompresi Schumacher, dan koreksi galat dasar.</p>

<p><strong>Rujukan Utama:</strong> Nielsen &amp; Chuang (2010), Wilde (2017), dan Sakurai &amp; Napolitano (2020).</p>

<details>
<summary><h2>Bab 1: Dari Bit Klasik Menuju Bit Kuantum (Qubit)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dari Bit Klasik Menuju Bit Kuantum (Qubit) melalui rangkaian materi: Ruang keadaan bit klasik versus ruang Hilbert qubit, Notasi Dirac ket, bra, dan hasil kali dalam kompleks, Fase global yang tak teramati vs fase relatif yang fisis, Perbedaan superposisi kuantum dan campuran probabilistik klasik, Kedudukan Buku 08 dalam rumpun Informasi dan Komputasi Kuantum.</p>

  <details>
  <summary><h3>A. Ruang keadaan bit klasik versus ruang Hilbert qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan himpunan diskret bit klasik $\{0,1\}$ dari ruang vektor kompleks dua dimensi $\mathbb{C}^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan himpunan diskret bit klasik $\{0,1\}$ dari ruang vektor kompleks dua dimensi $\mathbb{C}^2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ruang keadaan bit klasik versus ruang Hilbert qubit</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan ruang keadaan satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira superposisi berarti qubit bernilai $0$ dan $1$ secara klasik sekaligus tanpa aturan interferensi fase.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bit klasik hanya menempati satu dari dua nilai biner pasti, sedangkan qubit berada pada kombinasi linier ternormalisasi $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ dengan $\alpha, \beta \in \mathbb{C}$ dan $|\alpha|^2 + |\beta|^2 = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan basis komputasi $|0\rangle = [1, 0]^T$ dan $|1\rangle = [0, 1]^T$; 2. Periksa syarat normalisasi $|\alpha|^2 + |\beta|^2 = 1$; 3. Bandingkan dengan distribusi peluang klasik $(p, 1-p)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah vektor calon qubit tertulis $|v\rangle = 3|0\rangle + 4i|1\rangle$. Normalisasi vektor tersebut menjadi keadaan qubit sah $|\psi\rangle$ dan hitung peluang $|1\rangle$! <em>Kunci singkat:</em> Norma $\sqrt{3^2 + 4^2} = 5$, sehingga $|\psi\rangle = 0{,}6|0\rangle + 0{,}8i|1\rangle$ dengan $P(1) = 0{,}64$. <em>Latihan:</em> Normalisasi vektor $|w\rangle = 1|0\rangle + (1+i)|1\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan ruang keadaan satu qubit tanpa membahas gerbang multi-qubit (Buku 09).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan langsung menuju <em>Notasi Dirac ket, bra, dan hasil kali dalam kompleks</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Quantum bits)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira superposisi berarti qubit bernilai $0$ dan $1$ secara klasik sekaligus tanpa aturan interferensi fase.</p>

  </details>

  <details>
  <summary><h3>B. Notasi Dirac ket, bra, dan hasil kali dalam kompleks</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melakukan operasi aljabar linear menggunakan notasi bra-ket secara fasih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan operasi aljabar linear menggunakan notasi bra-ket secara fasih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Notasi Dirac ket, bra, dan hasil kali dalam kompleks</em>.</li><li>Pendalaman materi mengenai aljabar bra-ket berdimensi dua.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mengambil konjugat kompleks ($i \to -i$) saat mengubah ket $|\phi\rangle$ menjadi bra $\langle\phi|$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ket $|\psi\rangle$ adalah vektor kolom, bra $\langle\psi| = (|\psi\rangle)^\dagger$ adalah konjugat transpose (vektor baris), dan hasil kali dalam $\langle\phi|\psi\rangle$ menghasilkan skalar kompleks yang mengukur tumpang tindih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk bra $\langle\phi|$ dengan mengkonjugasi seluruh elemen kompleks; 2. Kalikan baris dengan kolom untuk $\langle\phi|\psi\rangle$; 3. Pastikan $\langle\psi|\psi\rangle = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan $|\phi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$ dan $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle - i|1\rangle)$. Hitung $\langle\phi|\psi\rangle$! <em>Kunci singkat:</em> $\frac{1}{2}(1\cdot 1 + (-i)(-i)) = \frac{1}{2}(1 - 1) = 0$ (saling ortogonal). <em>Latihan:</em> Hitung $\langle\phi|\psi\rangle$ jika $|\psi\rangle$ diganti menjadi $|+\rangle = (|0\rangle + |1\rangle)/\sqrt{2}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aljabar bra-ket berdimensi dua tanpa menguraikan ruang Hilbert tak-hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Ruang keadaan bit klasik versus ruang Hilbert qubit</em> dengan penerapan di <em>Fase global yang tak teramati vs fase relatif yang fisis</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 1.1</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil konjugat kompleks ($i \to -i$) saat mengubah ket $|\phi\rangle$ menjadi bra $\langle\phi|$.</p>

  </details>

  <details>
  <summary><h3>C. Fase global yang tak teramati vs fase relatif yang fisis</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan faktor fase global $e^{i\gamma}$ dari fase relatif $e^{i\varphi}$ antar-amplitudo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan faktor fase global $e^{i\gamma}$ dari fase relatif $e^{i\varphi}$ antar-amplitudo.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fase global yang tak teramati vs fase relatif yang fisis</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan sifat fase pada satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghapus tanda minus di depan komponen $|1\rangle$ dengan menganggapnya fase global tak berpengaruh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $e^{i\gamma}|\psi\rangle$ secara fisis identik dengan $|\psi\rangle$ karena $|e^{i\gamma}|^2 = 1$, sedangkan fase relatif $\varphi$ dalam $\cos(\theta/2)|0\rangle + e^{i\varphi}\sin(\theta/2)|1\rangle$ menghasilkan efek interferensi nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan fase dari amplitudo $|0\rangle$ agar bernilai riil positif; 2. Baca selisih fase $\varphi$ pada komponen $|1\rangle$; 3. Uji apakah fase memengaruhi pengukuran di basis $X$ atau $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah keadaan $|\psi\rangle = \frac{i}{\sqrt{2}}|0\rangle - \frac{1}{\sqrt{2}}|1\rangle$ ke bentuk standar tanpa fase global di depan $|0\rangle$! <em>Kunci singkat:</em> Faktorkan $i$ keluar: $i\left(\frac{1}{\sqrt{2}}|0\rangle + \frac{i}{\sqrt{2}}|1\rangle\right) = i|+i\rangle$, sehingga fase relatif $\varphi = \pi/2$. <em>Latihan:</em> Tentukan fase relatif keadaan $(|0\rangle - |1\rangle)/\sqrt{2}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan sifat fase pada satu qubit tanpa membahas efek fase terkontrol (kickback) di algoritma.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Notasi Dirac ket, bra, dan hasil kali dalam kompleks</em> agar siap dipakai pada analisis <em>Perbedaan superposisi kuantum dan campuran probabilistik klasik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Quantum bits)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus di depan komponen $|1\rangle$ dengan menganggapnya fase global tak berpengaruh.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan superposisi kuantum dan campuran probabilistik klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menunjukkan melalui pengukuran basis putar mengapa $|+\rangle$ tidak sama dengan koin adil $50/50$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan melalui pengukuran basis putar mengapa $|+\rangle$ tidak sama dengan koin adil $50/50$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbedaan superposisi kuantum dan campuran probabilistik klasik</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada uji pembeda eksperimental dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan matriks densitas $|+\rangle\langle +|$ dengan matriks diagonal $\mathrm{diag}(0{,}5; 0{,}5)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi murni $|+\rangle = (|0\rangle + |1\rangle)/\sqrt{2}$ menghasilkan $100\%$ hasil $|+\rangle$ pada pengukuran basis $X$, sedangkan campuran klasik $50\%$ $|0\rangle$ / $50\%$ $|1\rangle$ ($I/2$) tetap menghasilkan $50/50$ di semua basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung probabilitas di basis $Z$; 2. Putar ke basis $X$ ($\{|+\rangle, |-\rangle\}$); 3. Bandingkan ketajaman probabilitas kedua keadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung probabilitas mendapatkan hasil $|+\rangle$ saat mengukur keadaan murni $|+\rangle$ vs campuran klasik $I/2$ dalam basis $X$. <em>Kunci singkat:</em> Untuk $|+\rangle$: $P(+)=100\%$; untuk $I/2$: $P(+)=50\%$. <em>Latihan:</em> Hitung peluang memperoleh hasil $|+i\rangle$ saat mengukur $|+\rangle$ dalam basis $Y$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada uji pembeda eksperimental dasar tanpa membahas dekoherensi lingkungan (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Fase global yang tak teramati vs fase relatif yang fisis</em> utuh, parameter di sini diteruskan ke <em>Kedudukan Buku 08 dalam rumpun Informasi dan Komputasi Kuantum</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Quantum bits)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan matriks densitas $|+\rangle\langle +|$ dengan matriks diagonal $\mathrm{diag}(0{,}5; 0{,}5)$.</p>

  </details>

  <details>
  <summary><h3>E. Kedudukan Buku 08 dalam rumpun Informasi dan Komputasi Kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan transisi dari representasi keadaan (Buku 08) menuju manipulasi gerbang dan sirkuit (Buku 09).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan transisi dari representasi keadaan (Buku 08) menuju manipulasi gerbang dan sirkuit (Buku 09).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kedudukan Buku 08 dalam rumpun Informasi dan Komputasi Kuantum</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan peta kurikulum.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa langsung mempelajari sirkuit multiqubit kompleks tanpa fasih menghitung perkalian tensor dan bola Bloch.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 08 membekali pembaca dengan seluruh bahasa representasi qubit (bola Bloch, matriks densitas, tensor product, Schmidt, encoding fisik), sedangkan Buku 09 membangun dinamika gerbang uniter dan sirkuit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami struktur keadaan satu dan banyak qubit; 2. Kuasai metrik jarak dan fidelitas; 3. Teruskan ke dekomposisi gerbang di Buku 09.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah komputer kuantum prototipe memiliki $n = 10$ qubit. Hitung dimensi ruang Hilbert $d = 2^n$ dan jumlah elemen kompleks pada matriks densitas $\rho$ berukuran $d \times d$. <em>Kunci singkat:</em> $d = 2^{10} = 1.024$; jumlah elemen $\rho$ adalah $1.024^2 = 1.048.576$ elemen. <em>Latihan:</em> Hitung dimensi ruang Hilbert dan jumlah elemen $\rho$ untuk $n = 12$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan peta kurikulum tanpa membahas algoritma kuantum seperti Grover atau Shor.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbedaan superposisi kuantum dan campuran probabilistik klasik</em> dan mendasari keputusan pada <em>Pemetaan parameter sudut $(\theta, \varphi)$ ke koordinat Kartesius $(x, y, z)$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Quantum bits)</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempelajari sirkuit multiqubit kompleks tanpa fasih menghitung perkalian tensor dan bola Bloch.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Geometri Bola Bloch dan Basis Pengukuran Qubit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Geometri Bola Bloch dan Basis Pengukuran Qubit melalui rangkaian materi: Pemetaan parameter sudut $(\theta, \varphi)$ ke koordinat Kartesius $(x, y, z)$, Enam keadaan kardinal: $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$, Matriks Pauli $(I, X, Y, Z)$ sebagai basis ekspansi operator $2\times 2$, Interpretasi keadaan campuran di dalam volume bola Bloch, Visualisasi derau kuantum sebagai kontraksi bola Bloch.</p>

  <details>
  <summary><h3>A. Pemetaan parameter sudut $(\theta, \varphi)$ ke koordinat Kartesius $(x, y, z)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi keadaan murni qubit ke titik permukaan bola satuan $\mathbb{R}^3$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi keadaan murni qubit ke titik permukaan bola satuan $\mathbb{R}^3$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemetaan parameter sudut $(\theta, \varphi)$ ke koordinat Kartesius $(x, y, z)$</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan pemetaan keadaan murni satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa membagi $\theta$ dengan $2$ pada $\cos(\theta/2)$ sehingga mengira $|0\rangle$ dan $|1\rangle$ berjarak $90^\circ$ di bola Bloch (seharusnya $180^\circ$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $|\psi\rangle = \cos(\theta/2)|0\rangle + e^{i\varphi}\sin(\theta/2)|1\rangle$ ($0 \le \theta \le \pi$, $0 \le \varphi < 2\pi$) dipetakan ke vektor Bloch $\vec{r} = (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sudut polar $\theta$ dan azimut $\varphi$; 2. Evaluasi $x, y, z$; 3. Cek bahwa $x^2 + y^2 + z^2 = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koordinat vektor Bloch $(x, y, z)$ untuk keadaan $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$ ($\theta = \pi/2, \varphi = \pi/2$). <em>Kunci singkat:</em> $\vec{r} = (0, 1, 0)$ di kutub positif sumbu $y$. <em>Latihan:</em> Hitung vektor Bloch untuk $|\psi\rangle = \cos(\pi/6)|0\rangle + \sin(\pi/6)|1\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pemetaan keadaan murni satu qubit tanpa membahas visualisasi qutrit.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kedudukan Buku 08 dalam rumpun Informasi dan Komputasi Kuantum</em>, uraian ini membuka jalan menuju <em>Enam keadaan kardinal: $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Bloch sphere) &amp; Bab 2.1</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $\theta$ dengan $2$ pada $\cos(\theta/2)$ sehingga mengira $|0\rangle$ dan $|1\rangle$ berjarak $90^\circ$ di bola Bloch (seharusnya $180^\circ$).</p>

  </details>

  <details>
  <summary><h3>B. Enam keadaan kardinal: $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali eigenstate ketiga operator Pauli pada sumbu koordinat utama bola Bloch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali eigenstate ketiga operator Pauli pada sumbu koordinat utama bola Bloch.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Enam keadaan kardinal: $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada enam keadaan standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira keadaan $|+\rangle$ dan $|+i\rangle$ saling ortogonal karena berada pada sumbu berbeda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eigenstate $Z$ berada di $(0,0,\pm 1)$, eigenstate $X$ di $(\pm 1,0,0)$, dan eigenstate $Y$ di $(0,\pm 1,0)$; dua keadaan ortogonal selalu berada di titik antipodal berlawanan arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan tiap sumbu dengan operator Pauli; 2. Periksa hubungan $|\langle\psi_+|\psi_-\rangle|^2 = 0$; 3. Gunakan sebagai kerangka tomografi qubit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut ruang pada bola Bloch antara $|0\rangle$ dan $|+\rangle$, serta nilai $|\langle 0|+\rangle|^2 = \cos^2(\gamma/2)$! <em>Kunci singkat:</em> Sudut Bloch $\gamma = 90^\circ$, sehingga peluang transisi $\cos^2(45^\circ) = 0{,}5$. <em>Latihan:</em> Berapa sudut Bloch antara $|+\rangle$ dan $|-\rangle$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada enam keadaan standar tanpa menurunkan rotasi Bloch umum.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pemetaan parameter sudut $(\theta, \varphi)$ ke koordinat Kartesius $(x, y, z)$</em> dengan penerapan di <em>Matriks Pauli $(I, X, Y, Z)$ sebagai basis ekspansi operator $2\times 2$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Bloch sphere) &amp; Bab 2.1</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan $|+\rangle$ dan $|+i\rangle$ saling ortogonal karena berada pada sumbu berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Pauli $(I, X, Y, Z)$ sebagai basis ekspansi operator $2\times 2$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguraikan matriks operator qubit sembarang sebagai kombinasi linier matriks Pauli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan matriks operator qubit sembarang sebagai kombinasi linier matriks Pauli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Matriks Pauli $(I, X, Y, Z)$ sebagai basis ekspansi operator $2\times 2$</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan ekspansi satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa faktor $1/2$ saat menulis $\rho = \frac{1}{2}(I + \vec{r}\cdot\vec{\sigma})$, sehingga menghasilkan jejak $\mathrm{Tr}(\rho) = 2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat matriks Pauli $\{I, X, Y, Z\}$ saling ortogonal di bawah hasil kali dalam Hilbert-Schmidt $\mathrm{Tr}(\sigma_j \sigma_k) = 2\delta_{jk}$, sehingga $\rho = \frac{1}{2}(I + r_x X + r_y Y + r_z Z)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung komponen $r_j = \mathrm{Tr}(\rho\,\sigma_j)$; 2. Periksa panjang vektor $r = \sqrt{r_x^2 + r_y^2 + r_z^2} \le 1$; 3. Rekonstruksi matriks $\rho$ dari $\vec{r}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah matriks densitas diberikan oleh $\rho = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}2 & 0{,}2 \end{pmatrix}$. Hitung vektor Bloch $\vec{r} = (r_x, r_y, r_z)$ dan panjangnya $r$! <em>Kunci singkat:</em> $r_x = 0{,}4$, $r_y = 0$, $r_z = 0{,}6$; panjang $r = \sqrt{0{,}16 + 0{,}36} = \sqrt{0{,}52} \approx 0{,}721 < 1$ (keadaan campuran). <em>Latihan:</em> Hitung vektor Bloch untuk $\rho = \begin{pmatrix} 0{,}5 & -0{,}3i \\ 0{,}3i & 0{,}5 \end{pmatrix}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan ekspansi satu qubit tanpa membahas string Pauli $n$-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Enam keadaan kardinal: $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$</em> agar siap dipakai pada analisis <em>Interpretasi keadaan campuran di dalam volume bola Bloch</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Bloch sphere) &amp; Bab 2.1</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $1/2$ saat menulis $\rho = \frac{1}{2}(I + \vec{r}\cdot\vec{\sigma})$, sehingga menghasilkan jejak $\mathrm{Tr}(\rho) = 2$.</p>

  </details>

  <details>
  <summary><h3>D. Interpretasi keadaan campuran di dalam volume bola Bloch</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengaitkan jarak radial $r$ vektor Bloch dengan kemurnian dan entropi keadaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan jarak radial $r$ vektor Bloch dengan kemurnian dan entropi keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Interpretasi keadaan campuran di dalam volume bola Bloch</em>.</li><li>Pendalaman materi mengenai subbab ini hanya berlaku bagi bola Bloch satu qubit ($d=2$); sistem $d \ge 3$ tidak lagi berupa bola pejal sederhana.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira setiap vektor di dalam bola berdimensi $d^2-1$ untuk qutrit ($d=3$) pasti merupakan keadaan densitas sah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keadaan satu qubit, kemurnian adalah $\mathrm{Tr}(\rho^2) = \frac{1}{2}(1 + r^2)$, nilai eigennya $\lambda_{\pm} = \frac{1 \pm r}{2}$, dan pusat bola ($r=0$) mewakili campuran maksimal $I/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung radius $r = |\vec{r}|$; 2. Evaluasi nilai eigen $(1 \pm r)/2$; 3. Hitung kemurnian dan entropi von Neumann.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah qubit memiliki vektor Bloch $\vec{r} = (0{,}3; 0{,}4; 0)$ ($r = 0{,}5$), hitung nilai eigen matriks densitasnya dan kemurniannya! <em>Kunci singkat:</em> $\lambda_+ = 0{,}75$, $\lambda_- = 0{,}25$; kemurnian $\frac{1}{2}(1 + 0{,}25) = 0{,}625$. <em>Latihan:</em> Hitung nilai eigen dan entropi von Neumann bila vektor Bloch menyusut menjadi $r = 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya berlaku bagi bola Bloch satu qubit ($d=2$); sistem $d \ge 3$ tidak lagi berupa bola pejal sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Matriks Pauli $(I, X, Y, Z)$ sebagai basis ekspansi operator $2\times 2$</em> utuh, parameter di sini diteruskan ke <em>Visualisasi derau kuantum sebagai kontraksi bola Bloch</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap vektor di dalam bola berdimensi $d^2-1$ untuk qutrit ($d=3$) pasti merupakan keadaan densitas sah.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi derau kuantum sebagai kontraksi bola Bloch</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggambarkan efek kanal depolarisasi, dephasing, dan amplitude damping pada bola Bloch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan efek kanal depolarisasi, dephasing, dan amplitude damping pada bola Bloch.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Visualisasi derau kuantum sebagai kontraksi bola Bloch</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan geometri derau secara visual.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kanal amplitude damping hanya menyusutkan bola menuju pusat $(0,0,0)$ seperti depolarisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Depolarisasi menyusutkan bola Bloch secara seragam ($r \to (1-p)r$); dephasing menyusutkan sumbu $x, y$ menuju sumbu $z$; amplitude damping menarik seluruh bola ke kutub utara $|0\rangle$ (keadaan energi dasar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan transformasi afin $\vec{r}' = M\vec{r} + \vec{c}$; 2. Identifikasi titik tetap (fixed point); 3. Bandingkan laju hilangnya volume bola.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kanal depolarisasi dengan parameter $p = 0{,}2$ menyusutkan seluruh komponen vektor Bloch sebesar faktor $0{,}8$. Jika keadaan awal murni $r = 1$, berapa kemurnian setelah melewati $1$ kanal depolarisasi? <em>Kunci singkat:</em> $r' = 0{,}8$, sehingga kemurnian $\frac{1}{2}(1 + 0{,}8^2) = 0{,}82$. <em>Latihan:</em> Berapa radius $r'$ setelah melewati $3$ kali kanal depolarisasi berurutan masing-masing berparameter $p = 0{,}2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan geometri derau secara visual tanpa menurunkan seluruh operator Kraus (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Interpretasi keadaan campuran di dalam volume bola Bloch</em> dan mendasari keputusan pada <em>Kemajemukan dekomposisi ensembel (Ambiguitas Schrödinger-HJW)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.2 (Bloch sphere) &amp; Bab 2.1</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kanal amplitude damping hanya menyusutkan bola menuju pusat $(0,0,0)$ seperti depolarisasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Matriks Densitas, Kemurnian, dan Ensembel Keadaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Matriks Densitas, Kemurnian, dan Ensembel Keadaan melalui rangkaian materi: Kemajemukan dekomposisi ensembel (Ambiguitas Schrödinger-HJW), Ukuran keterbedaaan keadaan: Jarak Jejak (Trace Distance), Fidelitas kuantum Uhlmann-Jozsa, Ketaksamaan Fuchs-van de Graaf antara fidelitas dan jarak jejak, Tomografi keadaan kuantum (Quantum State Tomography) satu qubit.</p>

  <details>
  <summary><h3>A. Kemajemukan dekomposisi ensembel (Ambiguitas Schrödinger-HJW)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membuktikan bahwa dua campuran fisik berbeda dapat menghasilkan matriks densitas yang sama persis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua campuran fisik berbeda dapat menghasilkan matriks densitas yang sama persis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kemajemukan dekomposisi ensembel (Ambiguitas Schrödinger-HJW)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan ketidaktunggalan ensembel satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengklaim bahwa eksperimen pada sistem tunggal saja dapat mengetahui cara penyiapan ensembel di balik matriks $\rho = I/2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema HJW menyatakan dua ensembel $\{p_i, |\psi_i\rangle\}$ dan $\{q_j, |\phi_j\rangle\}$ memiliki matriks densitas identik jika dan hanya jika vektor sub-ternormalisasinya dihubungkan oleh matriks uniter $u_{ij}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\rho_1 = \sum p_i |\psi_i\rangle\langle\psi_i|$; 2. Hitung $\rho_2 = \sum q_j |\phi_j\rangle\langle\phi_j|$; 3. Bandingkan apakah $\rho_1 = \rho_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa campuran $50\%$ $|0\rangle$ + $50\%$ $|1\rangle$ memiliki matriks densitas identik dengan $50\%$ $|+\rangle$ + $50\%$ $|-\rangle$! <em>Kunci singkat:</em> Keduanya menghasilkan $\rho = \mathrm{diag}(0{,}5; 0{,}5) = I/2$. <em>Latihan:</em> Hitung $\rho$ dari campuran $50\%$ $|+i\rangle$ dan $50\%$ $|-i\rangle$ dan bandingkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan ketidaktunggalan ensembel satu qubit tanpa membuktikan versi umum teorema HJW.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Visualisasi derau kuantum sebagai kontraksi bola Bloch</em>, uraian ini membuka jalan menuju <em>Ukuran keterbedaaan keadaan: Jarak Jejak (Trace Distance)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa eksperimen pada sistem tunggal saja dapat mengetahui cara penyiapan ensembel di balik matriks $\rho = I/2$.</p>

  </details>

  <details>
  <summary><h3>B. Ukuran keterbedaaan keadaan: Jarak Jejak (Trace Distance)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jarak jejak $D(\rho, \sigma)$ untuk mengukur seberapa mudah dua keadaan dibedakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak jejak $D(\rho, \sigma)$ untuk mengukur seberapa mudah dua keadaan dibedakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ukuran keterbedaaan keadaan: Jarak Jejak (Trace Distance)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada definisi dan geometri jarak jejak.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa faktor $1/2$ sehingga memperoleh jarak antara $|0\rangle$ dan $|1\rangle$ bernilai $2$ alih-alih $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak jejak didefinisikan sebagai $D(\rho, \sigma) = \frac{1}{2}\mathrm{Tr}|\rho - \sigma|$; pada satu qubit nilainya tepat setengah jarak Euclidean vektor Bloch: $D(\rho, \sigma) = \frac{1}{2}|\vec{r} - \vec{s}|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai eigen matriks $\rho - \sigma$; 2. Jumlahkan nilai mutlaknya lalu bagi $2$; 3. Cek sifat batas $0 \le D \le 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jarak jejak antara $|0\rangle$ ($\vec{r}=(0,0,1)$) dan $|+\rangle$ ($\vec{s}=(1,0,0)$). <em>Kunci singkat:</em> $|\vec{r} - \vec{s}| = \sqrt{2}$, sehingga $D = \sqrt{2}/2 \approx 0{,}707$. <em>Latihan:</em> Hitung jarak jejak antara $|0\rangle$ dan campuran maksimal $I/2$ ($\vec{s}=(0,0,0)$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada definisi dan geometri jarak jejak tanpa membuktikan sifat kontraktivitas seluruh kanal CPTP.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kemajemukan dekomposisi ensembel (Ambiguitas Schrödinger-HJW)</em> dengan penerapan di <em>Fidelitas kuantum Uhlmann-Jozsa</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.4 &amp; Bab 9.2 (Trace distance &amp; fidelity)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $1/2$ sehingga memperoleh jarak antara $|0\rangle$ dan $|1\rangle$ bernilai $2$ alih-alih $1$.</p>

  </details>

  <details>
  <summary><h3>C. Fidelitas kuantum Uhlmann-Jozsa</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung fidelitas antara keadaan murni maupun campuran untuk menilai akurasi eksperimen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fidelitas antara keadaan murni maupun campuran untuk menilai akurasi eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fidelitas kuantum Uhlmann-Jozsa</em>.</li><li>Pendalaman materi mengenai subbab ini menekankan definisi fidelitas keadaan (bukan fidelitas rata-rata gerbang).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencampuradukkan konvensi $\sqrt{F}$ dengan $F$ kuadrat antar literatur eksperimen dan buku teks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keadaan murni $|\psi\rangle$ dan matriks $\rho$, fidelitas (konvensi kuadrat) adalah $F = \langle\psi|\rho|\psi\rangle$; untuk dua keadaan murni $F = |\langle\psi|\phi\rangle|^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan konvensi fidelitas ($F$ vs $\sqrt{F}$) konsisten; 2. Hitung $\mathrm{Tr}(\sqrt{\sqrt{\rho}\sigma\sqrt{\rho}})^2$; 3. Uji batas $0 \le F \le 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gerbang kuantum idealnya menghasilkan $|+\rangle$, tetapi karena derau menghasilkan $\rho = 0{,}9|+\rangle\langle +| + 0{,}1 I/2$. Hitung fidelitas keadaan $F = \langle +|\rho|+\rangle$! <em>Kunci singkat:</em> $F = 0{,}9(1) + 0{,}1(0{,}5) = 0{,}95$ ($95\%$). <em>Latihan:</em> Hitung fidelitas antara $|0\rangle$ dan $|+\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menekankan definisi fidelitas keadaan (bukan fidelitas rata-rata gerbang).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Ukuran keterbedaaan keadaan: Jarak Jejak (Trace Distance)</em> agar siap dipakai pada analisis <em>Ketaksamaan Fuchs-van de Graaf antara fidelitas dan jarak jejak</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.4 &amp; Bab 9.2 (Trace distance &amp; fidelity)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi $\sqrt{F}$ dengan $F$ kuadrat antar literatur eksperimen dan buku teks.</p>

  </details>

  <details>
  <summary><h3>D. Ketaksamaan Fuchs-van de Graaf antara fidelitas dan jarak jejak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggunakan batas dua sisi untuk mengonversi data fidelitas menjadi batas atas jarak jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas dua sisi untuk mengonversi data fidelitas menjadi batas atas jarak jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ketaksamaan Fuchs-van de Graaf antara fidelitas dan jarak jejak</em>.</li><li>Pendalaman materi mengenai hubungan dua metrik utama.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengasumsikan jarak jejak galat sebesar $1 - F = 0{,}04$ pada kasus terburuk tanpa memakai akar $\sqrt{1-F} = 0{,}20$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan Fuchs-van de Graaf menyatakan $1 - \sqrt{F(\rho, \sigma)} \le D(\rho, \sigma) \le \sqrt{1 - F(\rho, \sigma)}$ (untuk $F$ kuadrat); untuk keadaan murni berlaku kesetaraan kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan nilai $F$ ke batas bawah dan batas atas; 2. Interpretasikan implikasi error eksperimen maksimum; 3. Cek kesetaraan pada keadaan murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika eksperimen menyiapkan keadaan $\rho$ dengan fidelitas $F = 0{,}96$ terhadap target murni $|\psi\rangle$, hitung batas bawah dan atas jarak jejak $D(\rho, |\psi\rangle)$! <em>Kunci singkat:</em> Batas bawah $1 - \sqrt{0{,}96} \approx 0{,}020$; batas atas $\sqrt{1 - 0{,}96} = 0{,}200$. <em>Latihan:</em> Berapa batas atas $D$ jika fidelitas ditingkatkan menjadi $F = 0{,}99$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hubungan dua metrik utama tanpa menguraikan norm berlian (diamond norm).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Fidelitas kuantum Uhlmann-Jozsa</em> utuh, parameter di sini diteruskan ke <em>Tomografi keadaan kuantum (Quantum State Tomography) satu qubit</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jarak jejak galat sebesar $1 - F = 0{,}04$ pada kasus terburuk tanpa memakai akar $\sqrt{1-F} = 0{,}20$.</p>

  </details>

  <details>
  <summary><h3>E. Tomografi keadaan kuantum (Quantum State Tomography) satu qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merekonstruksi matriks densitas $\rho$ dari hasil pengukuran eksperimental pada tiga basis Pauli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi matriks densitas $\rho$ dari hasil pengukuran eksperimental pada tiga basis Pauli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Tomografi keadaan kuantum (Quantum State Tomography) satu qubit</em>.</li><li>Pendalaman materi mengenai tomografi linier satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menerima hasil tomografi linier ber-$r > 1$ (nilai eigen negatif) sebagai matriks densitas fisik yang sah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena satu qubit ditentukan oleh $3$ bilangan riil $(r_x, r_y, r_z)$, mengukur rata-rata ekspektasi $\langle X \rangle, \langle Y \rangle, \langle Z \rangle$ dalam banyak pengulangan (shots) sudah cukup merekonstruksi $\rho$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung frekuensi relatif tiap basis: $\langle \sigma_j \rangle = (n_+ - n_-)/N$; 2. Susun $\rho_{raw} = \frac{1}{2}(I + \sum r_j \sigma_j)$; 3. Cek apakah $r \le 1$ (jika $>1$, gunakan Maximum Likelihood Estimation).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam $N = 1.000$ shot per basis, diperoleh: basis $X$ ($n_+=800, n_-=200$), basis $Y$ ($n_+=500, n_-=500$), basis $Z$ ($n_+=900, n_-=100$). Hitung vektor Bloch $\vec{r}$ dan periksa apakah fisik ($r \le 1$)! <em>Kunci singkat:</em> $r_x = 0{,}6$, $r_y = 0$, $r_z = 0{,}8$; panjang $r = \sqrt{0{,}36 + 0{,}64} = 1{,}00$ (keadaan murni fisik!). <em>Latihan:</em> Apa yang harus dilakukan bila derau statistik menghasilkan $r_x=0{,}7$ dan $r_z=0{,}8$ ($r = 1{,}06 > 1$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tomografi linier satu qubit tanpa mengulas shadow tomography skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Ketaksamaan Fuchs-van de Graaf antara fidelitas dan jarak jejak</em> dan mendasari keputusan pada <em>Ruang Hilbert komposit $\mathcal{H}_1 \otimes \mathcal{H}_2$ dan pertumbuhan dimensi eksponensial</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.4 &amp; Bab 9.2 (Trace distance &amp; fidelity)</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil tomografi linier ber-$r > 1$ (nilai eigen negatif) sebagai matriks densitas fisik yang sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sistem Multi-Qubit dan Hasil Kali Tensor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem Multi-Qubit dan Hasil Kali Tensor melalui rangkaian materi: Ruang Hilbert komposit $\mathcal{H}_1 \otimes \mathcal{H}_2$ dan pertumbuhan dimensi eksponensial, Keadaan terpisah (separable) vs keadaan terbelit (entangled), Empat keadaan Bell sebagai basis ortonormal maksimal terbelit, Keadaan tiga qubit: kelas GHZ versus kelas W, Dekomposisi Schmidt untuk keadaan murni bipartit.</p>

  <details>
  <summary><h3>A. Ruang Hilbert komposit $\mathcal{H}_1 \otimes \mathcal{H}_2$ dan pertumbuhan dimensi eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung dimensi dan vektor basis komputasi untuk sistem berisi $n$ qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi dan vektor basis komputasi untuk sistem berisi $n$ qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ruang Hilbert komposit $\mathcal{H}_1 \otimes \mathcal{H}_2$ dan pertumbuhan dimensi eksponensial</em>.</li><li>Pendalaman materi mengenai aljabar hasil kali tensor diskret.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjumlahkan dimensi ($2 + 2 = 4$ secara kebetulan sama untuk $2$ qubit, namun untuk $3$ qubit menjadi $2^3 = 8$, bukan $6$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan bersama $n$ qubit tinggal di ruang hasil kali tensor $\mathcal{H}^{\otimes n}$ berdimensi $2^n$ dengan basis $\{|00\dots 0\rangle, \dots, |11\dots 1\rangle\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan hasil kali Kronecker antar-vektor basis; 2. Urutkan indeks dalam representasi biner besar-ke-kecil; 3. Evaluasi ukuran vektor keadaan untuk $n$ membesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung hasil kali tensor $|0\rangle \otimes |+\rangle$ dalam bentuk vektor kolom $4$-elemen! <em>Kunci singkat:</em> $\frac{1}{\sqrt{2}}[1, 1, 0, 0]^T$. <em>Latihan:</em> Tulis vektor $4$-elemen dari $|+\rangle \otimes |1\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aljabar hasil kali tensor diskret tanpa membahas partikel identik boson/fermion.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Tomografi keadaan kuantum (Quantum State Tomography) satu qubit</em>, uraian ini membuka jalan menuju <em>Keadaan terpisah (separable) vs keadaan terbelit (entangled)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.1.7 (Tensor products) &amp; Bab 2.5 (Schmidt)</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dimensi ($2 + 2 = 4$ secara kebetulan sama untuk $2$ qubit, namun untuk $3$ qubit menjadi $2^3 = 8$, bukan $6$).</p>

  </details>

  <details>
  <summary><h3>B. Keadaan terpisah (separable) vs keadaan terbelit (entangled)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguji apakah sebuah vektor murni dua qubit dapat difaktorkan menjadi hasil kali dua qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah sebuah vektor murni dua qubit dapat difaktorkan menjadi hasil kali dua qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keadaan terpisah (separable) vs keadaan terbelit (entangled)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kriteria keadaan murni dua qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira adanya tanda minus atau empat suku sekaligus selalu menandakan keterbelitan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan murni $2$-qubit $c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle$ bersifat terpisah (separable) jika dan hanya jika determinan koefisiennya nol: $c_{00}c_{11} - c_{01}c_{10} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun matriks koefisien $2\times 2$ $C$; 2. Hitung $\det(C) = c_{00}c_{11} - c_{01}c_{10}$; 3. Nilai nol berarti terpisah, tak-nol berarti terbelit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah keadaan $|\psi\rangle = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle + |11\rangle)$ terpisah atau terbelit! <em>Kunci singkat:</em> $c_{00}c_{11} - c_{01}c_{10} = \frac{1}{4} - \frac{1}{4} = 0$, jadi terpisah ($|+\rangle \otimes |+\rangle$). <em>Latihan:</em> Uji keadaan $|\phi\rangle = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle - |11\rangle)$ (keadaan cluster 2-qubit).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kriteria keadaan murni dua qubit tanpa kriteria PPT Peres-Horodecki campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Ruang Hilbert komposit $\mathcal{H}_1 \otimes \mathcal{H}_2$ dan pertumbuhan dimensi eksponensial</em> dengan penerapan di <em>Empat keadaan Bell sebagai basis ortonormal maksimal terbelit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.1.7 (Tensor products) &amp; Bab 2.5 (Schmidt)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira adanya tanda minus atau empat suku sekaligus selalu menandakan keterbelitan.</p>

  </details>

  <details>
  <summary><h3>C. Empat keadaan Bell sebagai basis ortonormal maksimal terbelit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menuliskan dan memverifikasi ortonormalitas keempat keadaan Bell.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan memverifikasi ortonormalitas keempat keadaan Bell.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Empat keadaan Bell sebagai basis ortonormal maksimal terbelit</em>.</li><li>Pendalaman materi mengenai basis Bell dua qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira empat keadaan Bell masih memiliki produk lokal yang terfaktorisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis Bell terdiri atas $|\Phi^\pm\rangle = \frac{1}{\sqrt{2}}(|00\rangle \pm |11\rangle)$ dan $|\Psi^\pm\rangle = \frac{1}{\sqrt{2}}(|01\rangle \pm |10\rangle)$, masing-masing memiliki entropi keterbelitan $1$ ebit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun keempat vektor $4$-elemen; 2. Cek $\langle B_i|B_j\rangle = \delta_{ij}$; 3. Terapkan operasi Pauli lokal ($X, Z$) untuk berpindah antar-keadaan Bell.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi operasi Pauli lokal apa yang mengubah $|\Phi^+\rangle$ menjadi $|\Psi^-\rangle$! <em>Kunci singkat:</em> $(Z \otimes X)|\Phi^+\rangle = \frac{1}{\sqrt{2}}(-|01\rangle + |10\rangle) = -|\Psi^-\rangle$ (identik hingga fase global). <em>Latihan:</em> Operasi Pauli lokal mana pada qubit pertama yang mengubah $|\Phi^+\rangle$ menjadi $|\Phi^-\rangle$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas basis Bell dua qubit tanpa menguraikan pengukuran Bell optik (Buku 09).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Keadaan terpisah (separable) vs keadaan terbelit (entangled)</em> agar siap dipakai pada analisis <em>Keadaan tiga qubit: kelas GHZ versus kelas W</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.1.7 (Tensor products) &amp; Bab 2.5 (Schmidt)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira empat keadaan Bell masih memiliki produk lokal yang terfaktorisasi.</p>

  </details>

  <details>
  <summary><h3>D. Keadaan tiga qubit: kelas GHZ versus kelas W</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan ketangguhan keterbelitan dua kelas keadaan tiga qubit yang tak setara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ketangguhan keterbelitan dua kelas keadaan tiga qubit yang tak setara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keadaan tiga qubit: kelas GHZ versus kelas W</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan GHZ dan W tiga qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh keadaan terbelit tiga qubit dapat diubah satu sama lain hanya memakai operasi lokal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $|\mathrm{GHZ}\rangle = \frac{1}{\sqrt{2}}(|000\rangle + |111\rangle)$ kehilangan seluruh keterbelitan bila $1$ qubit diukur/dibuang, sedangkan $|W\rangle = \frac{1}{\sqrt{3}}(|100\rangle + |010\rangle + |001\rangle)$ tetap menyisakan keterbelitan pada dua qubit tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan jejak parsial terhadap qubit ketiga ($\mathrm{Tr}_C$); 2. Uji apakah $\rho_{AB}$ masih terbelit; 3. Bandingkan ketahanan terhadap kehilangan qubit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika qubit ketiga pada $|\mathrm{GHZ}\rangle$ dibuang ($\mathrm{Tr}_C$), hitung matriks densitas tereduksi $\rho_{AB}$ dan kemurniannya! <em>Kunci singkat:</em> $\rho_{AB} = \frac{1}{2}|00\rangle\langle 00| + \frac{1}{2}|11\rangle\langle 11|$ (campuran klasik terpisah, kemurnian $0{,}5$). <em>Latihan:</em> Tulis $\rho_{AB}$ setelah qubit ketiga dibuang dari keadaan $|W\rangle$!</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan GHZ dan W tiga qubit tanpa mengulas klasifikasi SLOCC empat qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Empat keadaan Bell sebagai basis ortonormal maksimal terbelit</em> utuh, parameter di sini diteruskan ke <em>Dekomposisi Schmidt untuk keadaan murni bipartit</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh keadaan terbelit tiga qubit dapat diubah satu sama lain hanya memakai operasi lokal.</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi Schmidt untuk keadaan murni bipartit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memfaktorkan keadaan murni bipartit sembarang ke bentuk kanonik minimal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan keadaan murni bipartit sembarang ke bentuk kanonik minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dekomposisi Schmidt untuk keadaan murni bipartit</em>.</li><li>Pendalaman materi mengenai dekomposisi Schmidt bipartit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba mencari dekomposisi Schmidt tunggal dengan koefisien positif untuk tiga subsistem sembarang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap keadaan murni $|\Psi\rangle_{AB}$ dapat ditulis $|\Psi\rangle_{AB} = \sum_{k=1}^{r} s_k |u_k\rangle_A |v_k\rangle_B$ dengan koefisien Schmidt riil $s_k > 0$, $\sum s_k^2 = 1$, dan peringkat Schmidt $r \le \min(d_A, d_B)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk matriks koefisien $C$; 2. Lakukan SVD ($C = U\Sigma V^\dagger$); 3. Baca nilai singular $s_k$ untuk menentukan keterbelitan ($r > 1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah keadaan bipartit memiliki matriks koefisien $C = \begin{pmatrix} 0{,}6 & 0 \\ 0 & 0{,}8 \end{pmatrix}$. Tentukan koefisien Schmidt, peringkat Schmidt, dan entropi keterbelitannya! <em>Kunci singkat:</em> $s_1 = 0{,}8, s_2 = 0{,}6$; peringkat $r = 2$; entropi $H_b(0{,}64) \approx 0{,}943$ bit. <em>Latihan:</em> Tentukan peringkat Schmidt keadaan yang memiliki $s_1 = 1, s_2 = 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dekomposisi Schmidt bipartit tanpa menggeneralisasinya ke sistem tripartit.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Keadaan tiga qubit: kelas GHZ versus kelas W</em> dan mendasari keputusan pada <em>Entropi keterbelitan dan batas maksimal $\log_2 d$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.1.7 (Tensor products) &amp; Bab 2.5 (Schmidt)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari dekomposisi Schmidt tunggal dengan koefisien positif untuk tiga subsistem sembarang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ukuran Keterbelitan dan Korelasi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ukuran Keterbelitan dan Korelasi Kuantum melalui rangkaian materi: Entropi keterbelitan dan batas maksimal $\log_2 d$, Kriteria PPT Peres-Horodecki untuk keterbelitan campuran, Negativitas dan log-negativitas sebagai ukuran komputabel, Concurrence Wootters dan entanglement of formation dua qubit, Monogami keterbelitan Coffman-Kundu-Wootters.</p>

  <details>
  <summary><h3>A. Entropi keterbelitan dan batas maksimal $\log_2 d$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengukur derajat keterbelitan keadaan murni bipartit secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur derajat keterbelitan keadaan murni bipartit secara kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Entropi keterbelitan dan batas maksimal $\log_2 d$</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan ukuran keadaan murni; keadaan campuran ditangani di subbab berikutnya.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan entropi subsistem $S(\rho_A)$ sebagai ukuran keterbelitan pada keadaan campuran global.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keadaan murni bipartit $|\Psi\rangle_{AB}$, entropi keterbelitan adalah $E(|\Psi\rangle) = S(\rho_A) = S(\rho_B) = -\sum_k s_k^2 \log_2(s_k^2)$ dalam satuan ebit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kuadrat koefisien Schmidt $\lambda_k = s_k^2$; 2. Masukkan ke entropi von Neumann; 3. Bandingkan dengan $\log_2(\min(d_A, d_B))$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung entropi keterbelitan $E$ dari pasangan qutrit terbelit maksimal $\frac{1}{\sqrt{3}}(|00\rangle + |11\rangle + |22\rangle)$! <em>Kunci singkat:</em> $E = \log_2 3 \approx 1{,}585$ ebit. <em>Latihan:</em> Hitung $E$ untuk keadaan $|\psi\rangle = \sqrt{0{,}9}|00\rangle + \sqrt{0{,}1}|11\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan ukuran keadaan murni; keadaan campuran ditangani di subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dekomposisi Schmidt untuk keadaan murni bipartit</em>, uraian ini membuka jalan menuju <em>Kriteria PPT Peres-Horodecki untuk keterbelitan campuran</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 11 (Entanglement measures)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan entropi subsistem $S(\rho_A)$ sebagai ukuran keterbelitan pada keadaan campuran global.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria PPT Peres-Horodecki untuk keterbelitan campuran</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguji keterpisahan matriks densitas dua qubit memakai transpose parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keterpisahan matriks densitas dua qubit memakai transpose parsial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kriteria PPT Peres-Horodecki untuk keterbelitan campuran</em>.</li><li>Pendalaman materi mengenai sistem $2\times 2$ dan $2\times 3$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap uji PPT selalu cukup mendeteksi seluruh keterbelitan pada sistem $4\times 4$ atau lebih besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\rho_{AB}$ terpisah, maka transpose parsial $\rho_{AB}^{T_B}$ wajib positif semidefinit (seluruh nilai eigen $\ge 0$). Untuk sistem $2\times 2$ dan $2\times 3$, syarat ini adalah perlu dan cukup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tukar indeks blok $B$ pada matriks $4\times 4$ untuk membentuk $\rho^{T_B}$; 2. Hitung keempat nilai eigennya; 3. Jika ada nilai eigen negatif, keadaan pasti terbelit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan Werner $\rho_W = p|\Psi^-\rangle\langle\Psi^-| + (1-p)I/4$, nilai eigen terkecil dari $\rho_W^{T_B}$ adalah $\lambda_{min} = (1 - 3p)/4$. Hitung $\lambda_{min}$ saat $p = 0{,}6$ dan simpulkan status keterbelitannya! <em>Kunci singkat:</em> $\lambda_{min} = (1 - 1{,}8)/4 = -0{,}2 < 0$, maka pasti terbelit. <em>Latihan:</em> Berapa nilai ambang $p$ agar $\lambda_{min} = 0$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sistem $2\times 2$ dan $2\times 3$ tanpa mengulas bound entanglement berdimensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Entropi keterbelitan dan batas maksimal $\log_2 d$</em> dengan penerapan di <em>Negativitas dan log-negativitas sebagai ukuran komputabel</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 11 (Entanglement measures)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap uji PPT selalu cukup mendeteksi seluruh keterbelitan pada sistem $4\times 4$ atau lebih besar.</p>

  </details>

  <details>
  <summary><h3>C. Negativitas dan log-negativitas sebagai ukuran komputabel</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengkuantifikasi pelanggaran kriteria PPT pada keadaan campuran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi pelanggaran kriteria PPT pada keadaan campuran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Negativitas dan log-negativitas sebagai ukuran komputabel</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada ukuran negativitas komputabel.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan bahwa negativitas bernilai nol tidak selalu berarti keadaan terpisah pada sistem dimensi besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Negativitas didefinisikan sebagai $\mathcal{N}(\rho) = \frac{\|\rho^{T_B}\|_1 - 1}{2} = \sum_{\lambda_i < 0} |\lambda_i|$, sedangkan log-negativitas adalah $E_\mathcal{N}(\rho) = \log_2(2\mathcal{N}(\rho) + 1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan seluruh nilai eigen negatif $\rho^{T_B}$; 2. Jumlahkan nilai mutlaknya untuk $\mathcal{N}$; 3. Hitung $E_\mathcal{N}$ sebagai batas atas keterbelitan terdistilasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\rho_W^{T_B}$ memiliki satu nilai eigen negatif $-0{,}2$ (seperti pada $p = 0{,}6$), hitung negativitas $\mathcal{N}$ dan log-negativitas $E_\mathcal{N}$! <em>Kunci singkat:</em> $\mathcal{N} = 0{,}2$; $E_\mathcal{N} = \log_2(1 + 0{,}4) = \log_2(1{,}4) \approx 0{,}485$. <em>Latihan:</em> Hitung $\mathcal{N}$ dan $E_\mathcal{N}$ untuk keadaan Bell murni ($\lambda_{min} = -0{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada ukuran negativitas komputabel tanpa membahas relative entropy of entanglement.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kriteria PPT Peres-Horodecki untuk keterbelitan campuran</em> agar siap dipakai pada analisis <em>Concurrence Wootters dan entanglement of formation dua qubit</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 11 (Entanglement measures)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa negativitas bernilai nol tidak selalu berarti keadaan terpisah pada sistem dimensi besar.</p>

  </details>

  <details>
  <summary><h3>D. Concurrence Wootters dan entanglement of formation dua qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung concurrence eksak $C(\rho)$ untuk keadaan campuran dua qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung concurrence eksak $C(\rho)$ untuk keadaan campuran dua qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Concurrence Wootters dan entanglement of formation dua qubit</em>.</li><li>Pendalaman materi mengenai concurrence Wootters khusus dua qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengambil nilai negatif hasil pengurangan akar nilai eigen tanpa menerapkan fungsi $\max(0, \cdot)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan matriks spin-flip $\tilde{\rho} = (Y\otimes Y)\rho^*(Y\otimes Y)$, concurrence adalah $C = \max(0, \sqrt{\lambda_1} - \sqrt{\lambda_2} - \sqrt{\lambda_3} - \sqrt{\lambda_4})$, bernilai $0$ (terpisah) hingga $1$ (maksimal terbelit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\tilde{\rho}$ dan matriks $\rho\tilde{\rho}$; 2. Urutkan akar nilai eigen menurun; 3. Evaluasi $C$ lalu ubah ke $E_f$ bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan Bell murni $|\Phi^+\rangle$, keempat akar nilai eigen $\rho\tilde{\rho}$ adalah $(1, 0, 0, 0)$; untuk campuran maksimal $I/4$, nilainya $(0{,}25; 0{,}25; 0{,}25; 0{,}25)$. Hitung concurrence keduanya! <em>Kunci singkat:</em> Bell: $C = 1$; $I/4$: $C = \max(0, 0{,}25 - 0{,}75) = 0$. <em>Latihan:</em> Hitung $C$ untuk keadaan murni dengan koefisien Schmidt $(s_1, s_2) = (0{,}8; 0{,}6)$ memakai rumus $C = 2s_1 s_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas concurrence Wootters khusus dua qubit tanpa generalisasi multi-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Negativitas dan log-negativitas sebagai ukuran komputabel</em> utuh, parameter di sini diteruskan ke <em>Monogami keterbelitan Coffman-Kundu-Wootters</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 11 (Entanglement measures)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai negatif hasil pengurangan akar nilai eigen tanpa menerapkan fungsi $\max(0, \cdot)$.</p>

  </details>

  <details>
  <summary><h3>E. Monogami keterbelitan Coffman-Kundu-Wootters</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami batas pembagian keterbelitan satu qubit dengan banyak qubit sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas pembagian keterbelitan satu qubit dengan banyak qubit sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Monogami keterbelitan Coffman-Kundu-Wootters</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada monogami tiga qubit sebagai prinsip keamanan kriptografi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira satu qubit bisa terbelit maksimal dengan dua pihak sekaligus seperti korelasi klasik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan monogami CKW menyatakan bahwa untuk tiga qubit $A, B, C$, berlaku $C^2(A|B) + C^2(A|C) \le C^2(A|BC)$, artinya keterbelitan maksimal bersifat eksklusif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kuadrat concurrence pasangan $A$-$B$ dan $A$-$C$; 2. Bandingkan jumlahnya terhadap $C^2(A|BC)$; 3. Identifikasi selisihnya sebagai three-tangle $\tau_{ABC}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika qubit $A$ terbelit maksimal dengan $B$ ($C(A|B) = 1$), berapa nilai concurrence maksimum yang mungkin dimiliki $A$ dengan qubit ketiga $C$? <em>Kunci singkat:</em> Karena $C^2(A|BC) \le 1$, maka $C^2(A|C) \le 0$ sehingga $C(A|C) = 0$ (sama sekali tidak bisa terbelit). <em>Latihan:</em> Hitung selisih three-tangle untuk keadaan $|\mathrm{GHZ}\rangle$ bila $C(A|B)=C(A|C)=0$ dan $C(A|BC)=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada monogami tiga qubit sebagai prinsip keamanan kriptografi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Concurrence Wootters dan entanglement of formation dua qubit</em> dan mendasari keputusan pada <em>Basis coding dan pengaruh pilihan basis terhadap keterbacaan</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 11 (Entanglement measures)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu qubit bisa terbelit maksimal dengan dua pihak sekaligus seperti korelasi klasik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pengodean Informasi Klasik ke dalam Qubit</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengodean Informasi Klasik ke dalam Qubit melalui rangkaian materi: Basis coding dan pengaruh pilihan basis terhadap keterbacaan, Superdense coding: mengirim dua bit klasik lewat satu qubit terbelit, Quantum Random Access Coding (QRAC) $2 \mapsto 1$, Quantum Fingerprinting dan efisiensi komunikasi, Amplitude encoding, angle encoding, dan basis encoding pada QML.</p>

  <details>
  <summary><h3>A. Basis coding dan pengaruh pilihan basis terhadap keterbacaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merancang pemetaan bit klasik ke keadaan ortogonal vs non-ortogonal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pemetaan bit klasik ke keadaan ortogonal vs non-ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Basis coding dan pengaruh pilihan basis terhadap keterbacaan</em>.</li><li>Pendalaman materi mengenai pemetaan satu qubit per bit klasik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap pengodean empat keadaan ($|0\rangle, |1\rangle, |+\rangle, |-\rangle$) menggandakan kapasitas klasik satu qubit menjadi $2$ bit tanpa keterbelitan awal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengodean ortogonal ($0 \to |0\rangle, 1 \to |1\rangle$) memungkinkan pembacaan sempurna $100\%$ oleh penerima yang tahu basisnya, sedangkan pengodean non-ortogonal (seperti B92) mencegah ekstraksi sempurna oleh penyadap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih himpunan keadaan sandi $\{|\psi_x\rangle\}$; 2. Hitung matriks Gram $\langle\psi_x|\psi_y\rangle$; 3. Evaluasi peluang sukses pembacaan penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah protokol menyandikan $0 \to |0\rangle$ dan $1 \to \cos(30^\circ)|0\rangle + \sin(30^\circ)|1\rangle$. Hitung tumpang tindih $|\langle\psi_0|\psi_1\rangle|$ dan peluang Helstrom penerima! <em>Kunci singkat:</em> Tumpang tindih $\cos(30^\circ) \approx 0{,}866$; $P_{succ} = \frac{1}{2}(1 + \sin 30^\circ) = 0{,}75$ ($75\%$). <em>Latihan:</em> Hitung $P_{succ}$ jika sudut pemisahan kedua keadaan diperbesar menjadi $90^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemetaan satu qubit per bit klasik tanpa membahas kode kuantum multi-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Monogami keterbelitan Coffman-Kundu-Wootters</em>, uraian ini membuka jalan menuju <em>Superdense coding: mengirim dua bit klasik lewat satu qubit terbelit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.3 (Superdense coding)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pengodean empat keadaan ($|0\rangle, |1\rangle, |+\rangle, |-\rangle$) menggandakan kapasitas klasik satu qubit menjadi $2$ bit tanpa keterbelitan awal.</p>

  </details>

  <details>
  <summary><h3>B. Superdense coding: mengirim dua bit klasik lewat satu qubit terbelit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mendemonstrasikan protokol Bennett-Wiesner untuk menggandakan kapasitas komunikasi klasik dengan bantuan $1$ ebit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan protokol Bennett-Wiesner untuk menggandakan kapasitas komunikasi klasik dengan bantuan $1$ ebit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Superdense coding: mengirim dua bit klasik lewat satu qubit terbelit</em>.</li><li>Pendalaman materi mengenai superdense coding ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira superdense coding melanggar batas Holevo, padahal $2$ bit informasi diangkut oleh ruang dimensi $4$ gabungan Alice-Bob.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan berbagi $|\Phi^+\rangle$, Alice menerapkan salah satu dari empat gerbang Pauli ($I, X, Z, iY$) ke qubitnya lalu mengirimkannya ke Bob; Bob melakukan pengukuran basis Bell untuk membaca tepat $2$ bit klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan pasangan Bell awal bersama; 2. Alice memilih gerbang $I$ ($00$), $X$ ($01$), $Z$ ($10$), atau $ZX$ ($11$); 3. Bob memproyeksikan pada empat keadaan Bell ortogonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Alice dan Bob ingin mengirim string pesan klasik sepanjang $100$ bit menggunakan protokol superdense coding ideal, berapa jumlah minimum qubit yang harus dikirim Alice dan berapa ebit yang dikonsumsi? <em>Kunci singkat:</em> $50$ qubit dikirim dan $50$ pasangan Bell (ebit) dikonsumsi. <em>Latihan:</em> Berapa bit klasik yang bisa dikirim dalam $12$ qubit melalui superdense coding ideal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan superdense coding ideal tanpa membahas pengaruh derau saluran pada ebit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Basis coding dan pengaruh pilihan basis terhadap keterbacaan</em> dengan penerapan di <em>Quantum Random Access Coding (QRAC) $2 \mapsto 1$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.3 (Superdense coding)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira superdense coding melanggar batas Holevo, padahal $2$ bit informasi diangkut oleh ruang dimensi $4$ gabungan Alice-Bob.</p>

  </details>

  <details>
  <summary><h3>C. Quantum Random Access Coding (QRAC) $2 \mapsto 1$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung peluang sukses mengakses salah satu dari dua bit klasik yang dimampatkan ke satu qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang sukses mengakses salah satu dari dua bit klasik yang dimampatkan ke satu qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Quantum Random Access Coding (QRAC) $2 \mapsto 1$</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan konstruksi dasar $2 \mapsto 1$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira QRAC $2 \mapsto 1$ memungkinkan penerima membaca kedua bit sekaligus dengan akurasi $85{,}4\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode akses acak kuantum $2 \mapsto 1$ memetakan $x_0 x_1 \in \{0,1\}^2$ ke empat titik di lingkaran bidang $x$-$z$ bola Bloch ($\theta = \pi/4$), memberikan peluang sukses pembacaan satu bit mana saja sebesar $\cos^2(\pi/8) \approx 85{,}4\% > 75\%$ klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan $00, 01, 10, 11$ ke sudut polar simetris di bidang $x$-$z$; 2. Ukur di basis $Z$ untuk membaca $x_0$ atau basis $X$ untuk membaca $x_1$; 3. Bandingkan dengan batas strategi klasik terbaik ($75\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai desimal $\cos^2(\pi/8)$ dan keunggulannya dalam poin persentase terhadap strategi QRAC klasik terbaik ($75\%$)! <em>Kunci singkat:</em> $\cos^2(22{,}5^\circ) = (1 + 1/\sqrt{2})/2 \approx 0{,}8536$ ($85{,}4\%$), unggul $+10{,}4$ poin persentase. <em>Latihan:</em> Hitung peluang gagal pembacaan QRAC kuantum $2 \mapsto 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan konstruksi dasar $2 \mapsto 1$ tanpa membahas kode $3 \mapsto 1$ atau batas umum Nayak.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Superdense coding: mengirim dua bit klasik lewat satu qubit terbelit</em> agar siap dipakai pada analisis <em>Quantum Fingerprinting dan efisiensi komunikasi</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira QRAC $2 \mapsto 1$ memungkinkan penerima membaca kedua bit sekaligus dengan akurasi $85{,}4\%$.</p>

  </details>

  <details>
  <summary><h3>D. Quantum Fingerprinting dan efisiensi komunikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana kode sidik jari kuantum menghemat jumlah bit yang dikirim untuk uji kesamaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana kode sidik jari kuantum menghemat jumlah bit yang dikirim untuk uji kesamaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Quantum Fingerprinting dan efisiensi komunikasi</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan gagasan kompresi uji kesamaan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sidik jari kuantum dapat merekonstruksi seluruh string asli sepanjang $n$ bit dari $\log_2 n$ qubit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menguji apakah dua string panjang $n$ bit identik dalam model komunikasi simultan, klasik membutuhkan $\Theta(\sqrt{n})$ bit sedangkan sidik jari kuantum hanya membutuhkan $O(\log n)$ qubit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan kode koreksi galat klasik ke string input; 2. Sandikan ke superposisi amplitudo $O(\log n)$ qubit; 3. Bandingkan dua sidik jari memakai SWAP test.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah basis data memiliki string $n = 2^{20}$ ($\approx 10^6$) bit. Bandingkan orde ukuran sidik jari klasik $\sqrt{n}$ dengan sidik jari kuantum $\log_2 n$! <em>Kunci singkat:</em> Klasik $\sim 1.024$ bit; kuantum $\sim 20$ qubit (lebih ringkas $\sim 50\times$). <em>Latihan:</em> Hitung rasio penghematan orde untuk $n = 2^{30}$ bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan gagasan kompresi uji kesamaan tanpa menurunkan konstruksi kode Justesen.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Quantum Random Access Coding (QRAC) $2 \mapsto 1$</em> utuh, parameter di sini diteruskan ke <em>Amplitude encoding, angle encoding, dan basis encoding pada QML</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sidik jari kuantum dapat merekonstruksi seluruh string asli sepanjang $n$ bit dari $\log_2 n$ qubit.</p>

  </details>

  <details>
  <summary><h3>E. Amplitude encoding, angle encoding, dan basis encoding pada QML</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih metode pemuatan data klasik yang sesuai dengan jumlah qubit dan kedalaman sirkuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode pemuatan data klasik yang sesuai dengan jumlah qubit dan kedalaman sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Amplitude encoding, angle encoding, dan basis encoding pada QML</em>.</li><li>Pendalaman materi mengenai metode encoding data.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira amplitude encoding otomatis memberi percepatan eksponensial total tanpa menghitung waktu pemuatan data $O(2^n)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis encoding memakai $n$ qubit untuk $1$ bilangan $n$-bit; angle encoding memuat $n$ fitur ke $n$ rotasi qubit (kedalaman $O(1)$); amplitude encoding memuat $2^n$ fitur ternormalisasi ke $n$ qubit namun butuh sirkuit dalam $O(2^n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah fitur klasik $M$; 2. Bandingkan kebutuhan qubit ($M$ vs $\lceil\log_2 M\rceil$); 3. Timbang biaya waktu persiapan keadaan (state preparation).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Anda ingin memuat vektor data klasik berisi $M = 16$ fitur riil ternormalisasi. Hitung jumlah qubit minimum untuk angle encoding (1 fitur/qubit) vs amplitude encoding! <em>Kunci singkat:</em> Angle encoding butuh $16$ qubit; amplitude encoding hanya butuh $\log_2 16 = 4$ qubit. <em>Latihan:</em> Berapa qubit yang dibutuhkan amplitude encoding untuk memuat $M = 1.024$ fitur?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan metode encoding data tanpa membahas pelatihan model variational QML.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Quantum Fingerprinting dan efisiensi komunikasi</em> dan mendasari keputusan pada <em>Qubit superkonduktor Transmon: osilator LC tak-harmonik</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.3 (Superdense coding)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira amplitude encoding otomatis memberi percepatan eksponensial total tanpa menghitung waktu pemuatan data $O(2^n)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Realisasi Fisik Qubit: Superkonduktor dan Ion Terperangkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Realisasi Fisik Qubit: Superkonduktor dan Ion Terperangkap melalui rangkaian materi: Qubit superkonduktor Transmon: osilator LC tak-harmonik, Qubit ion terperangkap ($^{171}\text{Yb}^+$, $^{40}\text{Ca}^+$) dan perangkap Paul, Qubit fotonik: polarisasi, dual-rail, dan time-bin, Qubit spin dalam titik kuantum silikon (Si/SiGe) dan pusat NV intan, Atom netral (Rydberg) dan perbandingan metrik seluruh platform.</p>

  <details>
  <summary><h3>A. Qubit superkonduktor Transmon: osilator LC tak-harmonik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa sambungan Josephson diperlukan untuk memisahkan transisi $|0\rangle \to |1\rangle$ dari $|1\rangle \to |2\rangle$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa sambungan Josephson diperlukan untuk memisahkan transisi $|0\rangle \to |1\rangle$ dari $|1\rangle \to |2\rangle$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qubit superkonduktor Transmon: osilator LC tak-harmonik</em>.</li><li>Pendalaman materi mengenai prinsip fisis transmon.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengoperasikan transmon pada suhu ruang ($300\text{ K}$), padahal energi termal jauh melampaui celah transisi $5\text{ GHz}$ ($\sim 240\text{ mK}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transmon menggunakan sambungan Josephson non-linier yang menghasilkan anharmonisitas negatif $\alpha = \omega_{12} - \omega_{01} \approx -200\text{–}300\text{ MHz}$ sehingga pulsa gelombang mikro hanya mengeksitasi dua tingkat energi terbawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan frekuensi dasar $\omega_{01}/2\pi \approx 4\text{–}6\text{ GHz}$; 2. Pastikan anharmonisitas $|\alpha|$ cukup besar terhadap lebar spektrum pulsa; 3. Hitung faktor energi $E_J/E_C \gg 1$ untuk menekan derau muatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah qubit transmon memiliki $\omega_{01}/2\pi = 5{,}00\text{ GHz}$ dan anharmonisitas $\alpha/2\pi = -250\text{ MHz}$. Hitung frekuensi transisi bocor $\omega_{12}/2\pi$ dan durasi pulsa minimum kasar agar tidak bocor ($\Delta t \gtrsim 1/|\alpha|$)! <em>Kunci singkat:</em> $\omega_{12}/2\pi = 4{,}75\text{ GHz}$; durasi pulsa tipikal $> 4\text{ ns}$ (biasanya $20\text{–}40\text{ ns}$). <em>Latihan:</em> Hitung energi foton transisi $5{,}00\text{ GHz}$ dalam suhu ekuivalen $T = hf/k_B$ (untuk memahami mengapa wajib kriogenik mK).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip fisis transmon tanpa masuk ke fabrikasi litografi e-beam.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Amplitude encoding, angle encoding, dan basis encoding pada QML</em>, uraian ini membuka jalan menuju <em>Qubit ion terperangkap ($^{171}\text{Yb}^+$, $^{40}\text{Ca}^+$) dan perangkap Paul</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan transmon pada suhu ruang ($300\text{ K}$), padahal energi termal jauh melampaui celah transisi $5\text{ GHz}$ ($\sim 240\text{ mK}$).</p>

  </details>

  <details>
  <summary><h3>B. Qubit ion terperangkap ($^{171}\text{Yb}^+$, $^{40}\text{Ca}^+$) dan perangkap Paul</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami penggunaan tingkat energi hiperhalus/optik ion tunggal dalam vakum ultra-tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami penggunaan tingkat energi hiperhalus/optik ion tunggal dalam vakum ultra-tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qubit ion terperangkap ($^{171}\text{Yb}^+$, $^{40}\text{Ca}^+$) dan perangkap Paul</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada karakteristik dasar ion terperangkap.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira ion terperangkap dapat dipercepat semudah sinyal RF gigahertz tanpa terbatasi frekuensi sekuler mode gerak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ion bermuatan dikurung medan listrik RF (perangkap Paul) dan didinginkan dengan laser; qubit hiperhalus menawarkan waktu koherensi sangat lama (detik hingga menit) dan fidelitas gerbang sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi dua tingkat energi jam atom (mis. $m_F = 0$ tak-sensitif medan magnet); 2. Dinginkan gerak kolektif ion menjadi mode fonon; 3. Manipulasi keadaan memakai pulsa laser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu qubit ion terperangkap memiliki waktu koherensi $T_2 = 10\text{ s}$ dan durasi gerbang dua-qubit $t_g = 100\,\mu\text{s}$, hitung rasio jumlah maksimum operasi berurutan yang dapat dilakukan dalam $1$ waktu koherensi ($T_2/t_g$)! <em>Kunci singkat:</em> $10 / (100\times 10^{-6}) = 10^5$ ($100.000$) operasi per waktu koherensi. <em>Latihan:</em> Bandingkan rasio tersebut dengan transmon ($T_2 = 100\,\mu\text{s}, t_g = 200\text{ ns}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada karakteristik dasar ion terperangkap tanpa membahas desain cip perangkap mikro.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Qubit superkonduktor Transmon: osilator LC tak-harmonik</em> dengan penerapan di <em>Qubit fotonik: polarisasi, dual-rail, dan time-bin</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion terperangkap dapat dipercepat semudah sinyal RF gigahertz tanpa terbatasi frekuensi sekuler mode gerak.</p>

  </details>

  <details>
  <summary><h3>C. Qubit fotonik: polarisasi, dual-rail, dan time-bin</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan cara penyandian qubit pada foton tunggal untuk komunikasi dan komputasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan cara penyandian qubit pada foton tunggal untuk komunikasi dan komputasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qubit fotonik: polarisasi, dual-rail, dan time-bin</em>.</li><li>Pendalaman materi mengenai encoding foton.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai pengodean polarisasi di serat jarak jauh tanpa kompensasi acak birefringence.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengodean polarisasi menggunakan $|H\rangle, |V\rangle$; dual-rail memakai lokasi jalur pandu gelombang $|1,0\rangle, |0,1\rangle$; time-bin memakai waktu kedatangan awal vs akhir ($|E\rangle, |L\rangle$) yang tahan birefringence serat optik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih jenis encoding sesuai media (ruang bebas vs serat optik); 2. Gunakan pelat gelombang atau interferometer untuk rotasi satu qubit; 3. Antisipasi rugi foton (erasure error).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengodean time-bin di serat optik ($n = 1{,}468$), dua pulsa berpisah $\Delta t = 2{,}0\text{ ns}$. Hitung perbedaan panjang lintasan fisik serat $\Delta L = c\Delta t / n$ dalam interferometer pembaca! <em>Kunci singkat:</em> $\Delta L = (3\times 10^8 \times 2\times 10^{-9})/1{,}468 \approx 0{,}409\text{ m}$ ($40{,}9\text{ cm}$). <em>Latihan:</em> Hitung $\Delta L$ jika selisih waktu time-bin adalah $5{,}0\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas encoding foton tanpa membahas skema komputasi berbasis pengukuran FBQC penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Qubit ion terperangkap ($^{171}\text{Yb}^+$, $^{40}\text{Ca}^+$) dan perangkap Paul</em> agar siap dipakai pada analisis <em>Qubit spin dalam titik kuantum silikon (Si/SiGe) dan pusat NV intan</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 7 (Physical realizations)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pengodean polarisasi di serat jarak jauh tanpa kompensasi acak birefringence.</p>

  </details>

  <details>
  <summary><h3>D. Qubit spin dalam titik kuantum silikon (Si/SiGe) dan pusat NV intan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali keunggulan kompatibilitas CMOS qubit spin silikon dan sensor magnetik pusat NV.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keunggulan kompatibilitas CMOS qubit spin silikon dan sensor magnetik pusat NV.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qubit spin dalam titik kuantum silikon (Si/SiGe) dan pusat NV intan</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan perbandingan dasar qubit padat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan efek nukleus $^{29}\text{Si}$ alami yang memperpendek $T_2^*$ drastis jika silikon tidak dimurnikan isotop.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Qubit spin memanfaatkan spin elektron/inti tunggal ($\uparrow, \downarrow$) dalam medan magnet; silikon murni isotop ($^{28}\text{Si}$) bebas spin inti sehingga menekan dephasing dan dapat dikemas sangat rapat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan tingkat Zeeman dengan medan magnet $B_0$ ($\Delta E = g\mu_B B_0$); 2. Kendalikan rotasi lewat ESR/EDSR gelombang mikro; 3. Baca spin lewat konversi spin-ke-muatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi resonansi spin elektron Larmor ($f_L \approx 28\text{ GHz/T} \times B_0$) dalam titik kuantum silikon yang ditempatkan pada medan magnet $B_0 = 1{,}2\text{ T}$! <em>Kunci singkat:</em> $f_L = 28 \times 1{,}2 = 33{,}6\text{ GHz}$. <em>Latihan:</em> Hitung medan magnet $B_0$ yang diperlukan untuk mendapatkan frekuensi resonansi tepat $14\text{ GHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan perbandingan dasar qubit padat tanpa mengulas pertumbuhan epitaksi SiGe.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Qubit fotonik: polarisasi, dual-rail, dan time-bin</em> utuh, parameter di sini diteruskan ke <em>Atom netral (Rydberg) dan perbandingan metrik seluruh platform</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek nukleus $^{29}\text{Si}$ alami yang memperpendek $T_2^*$ drastis jika silikon tidak dimurnikan isotop.</p>

  </details>

  <details>
  <summary><h3>E. Atom netral (Rydberg) dan perbandingan metrik seluruh platform</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan secara kuantitatif waktu koherensi, fidelitas gerbang, dan kecepatan antar-platform utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif waktu koherensi, fidelitas gerbang, dan kecepatan antar-platform utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Atom netral (Rydberg) dan perbandingan metrik seluruh platform</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan perbandingan metrik orde besaran.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menilai suatu platform hanya dari jumlah qubit fisik tanpa memperhitungkan fidelitas dan konektivitasnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom netral dalam pinset optik (optical tweezers) mudah diskalakan ke ratusan/ribuan qubit dan berinteraksi kuat lewat eksitasi Rydberg; setiap platform menukar kecepatan, koherensi, dan konektivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $T_1, T_2$, durasi gerbang $t_g$, dan fidelitas $2$-qubit; 2. Evaluasi topologi konektivitas (tetangga dekat vs semua-ke-semua); 3. Pilih platform sesuai kasus guna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah gerbang dua-qubit maksimum berurutan sebelum fidelitas total turun di bawah $50\%$ ($F^N = 0{,}5$) untuk platform dengan fidelitas gerbang $F = 0{,}99$ vs $F = 0{,}999$! <em>Kunci singkat:</em> $F=0{,}99$: $N = \ln(0{,}5)/\ln(0{,}99) \approx 69$ gerbang; $F=0{,}999$: $N \approx 693$ gerbang ($10\times$ lebih dalam). <em>Latihan:</em> Hitung jumlah gerbang maksimum $N$ untuk $F = 0{,}995$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan perbandingan metrik orde besaran tanpa mengklaim satu pemenang tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Qubit spin dalam titik kuantum silikon (Si/SiGe) dan pusat NV intan</em> dan mendasari keputusan pada <em>Model pengukuran proyektif dan pembaruan keadaan (aturan Lüders)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 7 (Physical realizations)</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai suatu platform hanya dari jumlah qubit fisik tanpa memperhitungkan fidelitas dan konektivitasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengukuran Qubit, Pembacaan (Readout), dan Galat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengukuran Qubit, Pembacaan (Readout), dan Galat melalui rangkaian materi: Model pengukuran proyektif dan pembaruan keadaan (aturan Lüders), Pembacaan dispersif (dispersive readout) pada qubit superkonduktor, Matriks kebingungan (assignment matrix) dan mitigasi galat pembacaan, Derau statistik tembakan (shot noise) dan jumlah pengulangan $N$, Pengukuran tak-destruktif kuantum (QND) dan reset aktif.</p>

  <details>
  <summary><h3>A. Model pengukuran proyektif dan pembaruan keadaan (aturan Lüders)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung probabilitas keluaran sekaligus keadaan pasca-pengukuran qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung probabilitas keluaran sekaligus keadaan pasca-pengukuran qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Model pengukuran proyektif dan pembaruan keadaan (aturan Lüders)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada aturan Lüders proyektif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa menormalisasi ulang vektor keadaan setelah proyeksi $P_m|\psi\rangle$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengukuran dengan proyektor $P_m$, probabilitas keluaran adalah $p(m) = \mathrm{Tr}(P_m \rho)$ dan keadaan setelah pengukuran menjadi $\rho' = P_m \rho P_m / p(m)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $p(m) = \langle\psi|P_m|\psi\rangle$; 2. Proyeksikan vektor ke subruang hasil $m$; 3. Normalisasi kembali vektor pasca-pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua qubit berada di keadaan $|\psi\rangle = \frac{1}{\sqrt{3}}(|00\rangle + |01\rangle + |11\rangle)$. Jika qubit pertama diukur di basis $Z$ dan menghasilkan $0$, hitung peluang hasil tersebut dan keadaan qubit kedua setelahnya! <em>Kunci singkat:</em> $P(0) = 2/3$; keadaan pasca-ukur $|0\rangle \otimes \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle) = |0+\rangle$. <em>Latihan:</em> Tentukan keadaan pasca-ukur jika hasil qubit pertama adalah $1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada aturan Lüders proyektif tanpa membahas pengukuran lemah kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Atom netral (Rydberg) dan perbandingan metrik seluruh platform</em>, uraian ini membuka jalan menuju <em>Pembacaan dispersif (dispersive readout) pada qubit superkonduktor</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.2.3 (Projective measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi ulang vektor keadaan setelah proyeksi $P_m|\psi\rangle$.</p>

  </details>

  <details>
  <summary><h3>B. Pembacaan dispersif (dispersive readout) pada qubit superkonduktor</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pergeseran frekuensi resonator baca akibat keadaan qubit $|0\rangle$ vs $|1\rangle$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran frekuensi resonator baca akibat keadaan qubit $|0\rangle$ vs $|1\rangle$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pembacaan dispersif (dispersive readout) pada qubit superkonduktor</em>.</li><li>Pendalaman materi mengenai rezim dispersif linear.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengukur resonator dengan daya terlalu tinggi sehingga mengeksitasi tingkat non-linier qubit di luar subruang komputasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rezim dispersif ($|\Delta| = |\omega_q - \omega_r| \gg g$), Hamiltonian Jaynes-Cummings bergeser menjadi $\omega_r' = \omega_r \pm \chi$ dengan $\chi \approx g^2/\Delta$, memungkinkan pembacaan keadaan lewat fase transmisi gelombang mikro.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat rezim dispersif $|\Delta| \gg g$; 2. Hitung pergeseran $\chi = g^2/\Delta$; 3. Bandingkan pemisahan puncak $2\chi$ terhadap lebar garis resonator $\kappa$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah qubit transmon terhubung ke resonator baca dengan kopling $g/2\pi = 100\text{ MHz}$ dan detuning $\Delta/2\pi = 2{,}0\text{ GHz}$. Hitung besar pergeseran dispersif $\chi/2\pi$ dan pemisahan total $2\chi/2\pi$ antara keadaan $|0\rangle$ dan $|1\rangle$! <em>Kunci singkat:</em> $\chi/2\pi = 100^2 / 2.000 = 5{,}0\text{ MHz}$; pemisahan total $10{,}0\text{ MHz}$. <em>Latihan:</em> Hitung $\chi/2\pi$ bila detuning diperkecil menjadi $1{,}0\text{ GHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rezim dispersif linear tanpa menghitung peluruhan Purcell detail.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Model pengukuran proyektif dan pembaruan keadaan (aturan Lüders)</em> dengan penerapan di <em>Matriks kebingungan (assignment matrix) dan mitigasi galat pembacaan</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 1</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur resonator dengan daya terlalu tinggi sehingga mengeksitasi tingkat non-linier qubit di luar subruang komputasi.</p>

  </details>

  <details>
  <summary><h3>C. Matriks kebingungan (assignment matrix) dan mitigasi galat pembacaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memodelkan dan mengoreksi bias pembacaan bit $0 \leftrightarrow 1$ secara statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan dan mengoreksi bias pembacaan bit $0 \leftrightarrow 1$ secara statistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Matriks kebingungan (assignment matrix) dan mitigasi galat pembacaan</em>.</li><li>Pendalaman materi mengenai mitigasi pembacaan klasik satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengasumsikan galat pembacaan selalu simetris ($P(1|0) = P(0|1)$), padahal relaksasi $|1\rangle \to |0\rangle$ membuat $P(0|1)$ biasanya lebih besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kebingungan $M$ memetakan distribusi sejati $\vec{p}_{true}$ ke teramati $\vec{p}_{obs} = M\vec{p}_{true}$, dengan elemen $P(1|0)$ dan $P(0|1)$ akibat relaksasi $T_1$ selama pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalibrasi $M$ dengan menyiapkan $|0\rangle$ dan $|1\rangle$ berulang; 2. Inversi $\vec{p}_{est} = M^{-1}\vec{p}_{obs}$; 3. Pangkas nilai negatif kecil jika muncul akibat derau shot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan matriks pembacaan $M = \begin{pmatrix} 0{,}98 & 0{,}05 \\ 0{,}02 & 0{,}95 \end{pmatrix}$ dan hasil ukur $\vec{p}_{obs} = (0{,}515; 0{,}485)^T$. Tentukan rata-rata fidelitas pembacaan $\mathcal{F}_{RO}$ dan estimasi $\vec{p}_{true}$! <em>Kunci singkat:</em> $\mathcal{F}_{RO} = (0{,}98 + 0{,}95)/2 = 96{,}5\%$; periksa $M\cdot(0{,}5; 0{,}5)^T = (0{,}515; 0{,}485)^T$, jadi $\vec{p}_{true} = (0{,}5; 0{,}5)^T$. <em>Latihan:</em> Hitung $\mathcal{F}_{RO}$ bila $P(0|0)=0{,}99$ dan $P(1|1)=0{,}93$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas mitigasi pembacaan klasik satu qubit tanpa membahas koreksi korelasi silang multi-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pembacaan dispersif (dispersive readout) pada qubit superkonduktor</em> agar siap dipakai pada analisis <em>Derau statistik tembakan (shot noise) dan jumlah pengulangan $N$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.2.3 (Projective measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan galat pembacaan selalu simetris ($P(1|0) = P(0|1)$), padahal relaksasi $|1\rangle \to |0\rangle$ membuat $P(0|1)$ biasanya lebih besar.</p>

  </details>

  <details>
  <summary><h3>D. Derau statistik tembakan (shot noise) dan jumlah pengulangan $N$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jumlah shot minimum untuk mencapai presisi estimasi probabilitas tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah shot minimum untuk mencapai presisi estimasi probabilitas tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Derau statistik tembakan (shot noise) dan jumlah pengulangan $N$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada derau statistik ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengharapkan menggandakan jumlah shot $2\times$ akan memotong galat separuhnya (seharusnya perlu $4\times$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk estimasi distribusi Bernoulli berpeluang $p$ dari $N$ pengukuran independen, simpangan baku rata-rata sampel adalah $\sigma_p = \sqrt{p(1-p)/N}$, berkurang proporsional $1/\sqrt{N}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan galat baku target $\sigma_{target}$; 2. Gunakan kasus terburuk $p = 0{,}5$; 3. Hitung $N = 1/(4\sigma_{target}^2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa jumlah shot minimum $N$ yang diperlukan agar galat baku estimasi probabilitas qubit terjamin $\sigma_p \le 0{,}01$ ($1\%$) pada kasus terburuk $p = 0{,}5$? <em>Kunci singkat:</em> $N = 0{,}25 / (0{,}01)^2 = 2.500$ shot. <em>Latihan:</em> Berapa shot yang dibutuhkan untuk menekan galat baku menjadi $0{,}001$ ($0{,}1\%$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada derau statistik ideal tanpa memasukkan drift kalibrasi alat.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Matriks kebingungan (assignment matrix) dan mitigasi galat pembacaan</em> utuh, parameter di sini diteruskan ke <em>Pengukuran tak-destruktif kuantum (QND) dan reset aktif</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 2.2.3 (Projective measurements)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan menggandakan jumlah shot $2\times$ akan memotong galat separuhnya (seharusnya perlu $4\times$).</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran tak-destruktif kuantum (QND) dan reset aktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami syarat agar hasil pembacaan tetap konsisten pada pengukuran berulang berturut-turut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat agar hasil pembacaan tetap konsisten pada pengukuran berulang berturut-turut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran tak-destruktif kuantum (QND) dan reset aktif</em>.</li><li>Pendalaman materi mengenai prinsip QND dan reset aktif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh jenis pembacaan foton (mis. fotodioda klik serap) bersifat QND.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran disebut QND apabila operator interaksi sistem-alat ukur saling komut dengan Hamiltonian sistem ($[H_S, H_{int}] = 0$), memungkinkan pembacaan berulang serta active reset cepat dengan umpan balik gerbang $X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa komutator $[H_S, H_{int}]$; 2. Ukur keadaan qubit secara cepat; 3. Terapkan gerbang $X$ bersyarat jika terbaca $|1\rangle$ untuk kembali ke $|0\rangle$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa reset aktif, menunggu relaksasi pasif membutuhkan waktu sekitar $5T_1$. Jika $T_1 = 100\,\mu\text{s}$ dibanding durasi reset aktif $t_{reset} = 1{,}0\,\mu\text{s}$, berapa kali lipat laju pengulangan eksperimen meningkat? <em>Kunci singkat:</em> $500 / 1{,}0 = 500$ kali lebih cepat! <em>Latihan:</em> Jika fidelitas pembacaan hanya $97\%$, berapa persen qubit yang tertinggal di $|1\rangle$ setelah satu siklus reset aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip QND dan reset aktif tanpa merancang sirkuit FPGA kontrolnya.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Derau statistik tembakan (shot noise) dan jumlah pengulangan $N$</em> dan mendasari keputusan pada <em>Qutrit ($d=3$) dan qudit ($d$ tingkat) sebagai generalisasi qubit</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 1</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh jenis pembacaan foton (mis. fotodioda klik serap) bersifat QND.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Representasi Qubit Tinggi (Qudit) dan Sistem Kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Representasi Qubit Tinggi (Qudit) dan Sistem Kontinu melalui rangkaian materi: Qutrit ($d=3$) dan qudit ($d$ tingkat) sebagai generalisasi qubit, Matriks Gell-Mann dan representasi operator pada qutrit, Qubit dalam osilator harmonik kontinu: keadaan koheren dan Fock, Fungsi Wigner dan negativitas sebagai penanda non-klasik, Kode GKP (Gottesman-Kitaev-Preskill) dan proteksi pergeseran kontinu.</p>

  <details>
  <summary><h3>A. Qutrit ($d=3$) dan qudit ($d$ tingkat) sebagai generalisasi qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kapasitas informasi dan efisiensi penyandian pada ruang Hilbert berdimensi $d > 2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas informasi dan efisiensi penyandian pada ruang Hilbert berdimensi $d > 2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qutrit ($d=3$) dan qudit ($d$ tingkat) sebagai generalisasi qubit</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan qudit diskret.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira jumlah parameter riil matriks densitas qudit adalah $2d - 2$ (itu hanya untuk keadaan murni; matriks densitas butuh $d^2 - 1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu qudit memiliki basis ortonormal $\{|0\rangle, |1\rangle, \dots, |d-1\rangle\}$ dan menyimpan informasi klasik setara $\log_2 d$ qubit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dimensi lokal $d$; 2. Hitung kapasitas bit $\log_2 d$; 3. Evaluasi ukuran vektor ruang $N$ qudit ($d^N$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung berapa banyak qutrit ($d = 3$) yang diperlukan untuk memiliki ruang Hilbert setidaknya sebesar $n = 10$ qubit ($2^{10} = 1.024$)! <em>Kunci singkat:</em> $3^6 = 729 < 1.024$, sedangkan $3^7 = 2.187 \ge 1.024$, jadi butuh $7$ qutrit. <em>Latihan:</em> Berapa bit informasi klasik maksimum dalam satu ququart ($d = 4$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan qudit diskret tanpa membahas seluruh grup $SU(d)$ Gell-Mann.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran tak-destruktif kuantum (QND) dan reset aktif</em>, uraian ini membuka jalan menuju <em>Matriks Gell-Mann dan representasi operator pada qutrit</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah parameter riil matriks densitas qudit adalah $2d - 2$ (itu hanya untuk keadaan murni; matriks densitas butuh $d^2 - 1$).</p>

  </details>

  <details>
  <summary><h3>B. Matriks Gell-Mann dan representasi operator pada qutrit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memperluas basis Pauli ke $8$ generator Hermitean tak-berjejak pada ruang $SU(3)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas basis Pauli ke $8$ generator Hermitean tak-berjejak pada ruang $SU(3)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Matriks Gell-Mann dan representasi operator pada qutrit</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan struktur aljabar $SU(3)$ dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengasumsikan seluruh vektor $\vec{c} \in \mathbb{R}^8$ berpanjang $|\vec{c}| \le 2/\sqrt{3}$ pasti merupakan keadaan densitas qutrit sah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang matriks densitas qutrit berdimensi $3^2 - 1 = 8$ sehingga dapat diuraikan memakai identitas $I_3$ dan delapan matriks Gell-Mann $\lambda_1, \dots, \lambda_8$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sifat ortogonalitas $\mathrm{Tr}(\lambda_a \lambda_b) = 2\delta_{ab}$; 2. Ekspansi $\rho = \frac{1}{3}I_3 + \frac{1}{2}\sum c_a \lambda_a$; 3. Verifikasi $\mathrm{Tr}(\rho) = 1$ dan $\rho \ge 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan murni $|0\rangle$ pada qutrit, hitung kemurnian $\mathrm{Tr}(\rho^2) = 1$ dan panjang vektor Bloch tergeneralisasi $|\vec{c}|$ menggunakan $\mathrm{Tr}(\rho^2) = \frac{1}{3} + \frac{1}{2}|\vec{c}|^2$! <em>Kunci singkat:</em> $1 = \frac{1}{3} + \frac{1}{2}|\vec{c}|^2 \implies |\vec{c}|^2 = 4/3$, jadi $|\vec{c}| = 2/\sqrt{3} \approx 1{,}155$. <em>Latihan:</em> Hitung panjang vektor $|\vec{c}|$ untuk keadaan campuran maksimal $I_3/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan struktur aljabar $SU(3)$ dasar tanpa menurunkan konstanta struktur penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Qutrit ($d=3$) dan qudit ($d$ tingkat) sebagai generalisasi qubit</em> dengan penerapan di <em>Qubit dalam osilator harmonik kontinu: keadaan koheren dan Fock</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh vektor $\vec{c} \in \mathbb{R}^8$ berpanjang $|\vec{c}| \le 2/\sqrt{3}$ pasti merupakan keadaan densitas qutrit sah.</p>

  </details>

  <details>
  <summary><h3>C. Qubit dalam osilator harmonik kontinu: keadaan koheren dan Fock</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali cara menyandikan informasi biner di dalam ruang Fock foton/fonon tak-hingga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali cara menyandikan informasi biner di dalam ruang Fock foton/fonon tak-hingga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Qubit dalam osilator harmonik kontinu: keadaan koheren dan Fock</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan kode bosonik dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira dua keadaan koheren berbeda ($|\alpha\rangle$ dan $|-\alpha\rangle$) tepat ortogonal pada nilai $|\alpha|$ kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode bosonik dasar memakai basis Fock ($|0\rangle, |1\rangle$) atau superposisi keadaan koheren berfase berlawanan ($|\alpha\rangle$ dan $|-\alpha\rangle$, cat states) untuk mengodekan qubit tahan galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah foton rata-rata $\bar{n} = |\alpha|^2$; 2. Evaluasi tumpang tindih $|\langle -\alpha|\alpha\rangle|^2 = e^{-4|\alpha|^2}$; 3. Pastikan $|\alpha|$ cukup besar agar mendekati ortogonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk cat qubit dengan amplitudo koheren $\alpha = 2{,}0$ ($\bar{n} = 4$ foton), hitung tumpang tindih $|\langle -\alpha|\alpha\rangle|^2$ antara dua keadaan basis komputasinya! <em>Kunci singkat:</em> $e^{-4(4)} = e^{-16} \approx 1{,}13 \times 10^{-7}$ (hampir sempurna ortogonal). <em>Latihan:</em> Hitung tumpang tindih tersebut bila amplitudo dikecilkan menjadi $\alpha = 1{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan kode bosonik dasar tanpa membahas detail stabilisasi kode GKP.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Matriks Gell-Mann dan representasi operator pada qutrit</em> agar siap dipakai pada analisis <em>Fungsi Wigner dan negativitas sebagai penanda non-klasik</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a></p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua keadaan koheren berbeda ($|\alpha\rangle$ dan $|-\alpha\rangle$) tepat ortogonal pada nilai $|\alpha|$ kecil.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi Wigner dan negativitas sebagai penanda non-klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membaca representasi ruang fase $(q, p)$ untuk membedakan keadaan Gaussian dari non-Gaussian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca representasi ruang fase $(q, p)$ untuk membedakan keadaan Gaussian dari non-Gaussian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fungsi Wigner dan negativitas sebagai penanda non-klasik</em>.</li><li>Pendalaman materi mengenai indikator negativitas Wigner.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menafsirkan nilai negatif fungsi Wigner sebagai probabilitas kejadian fisis negatif yang melanggar aksioma Kolmogorov.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Wigner $W(q,p)$ adalah distribusi kuasi-probabilitas di ruang fase; untuk keadaan Gaussian (seperti keadaan koheren atau squeezed) nilainya selalu $\ge 0$, sedangkan keadaan Fock $|n \ge 1\rangle$ dan cat states memiliki area negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $W(q,p)$ pada asal $(0,0)$ memakai operator paritas $W(0,0) = \frac{2}{\pi}\mathrm{Tr}(\rho (-1)^N)$; 2. Periksa apakah terdapat nilai negatif; 3. Kaitkan dengan kebutuhan non-Gaussianitas pada komputasi universal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai fungsi Wigner di titik pusat ruang fase $W(0,0)$ untuk keadaan vakum $|0\rangle$ ($N=0$) dan keadaan satu foton $|1\rangle$ ($N=1$)! <em>Kunci singkat:</em> Untuk $|0\rangle$: $W(0,0) = +2/\pi \approx +0{,}637$; untuk $|1\rangle$: $W(0,0) = -2/\pi \approx -0{,}637$ (negatif!). <em>Latihan:</em> Berapa nilai $W(0,0)$ untuk keadaan Fock $|2\rangle$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan indikator negativitas Wigner tanpa membahas tomografi homodin eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Qubit dalam osilator harmonik kontinu: keadaan koheren dan Fock</em> utuh, parameter di sini diteruskan ke <em>Kode GKP (Gottesman-Kitaev-Preskill) dan proteksi pergeseran kontinu</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan nilai negatif fungsi Wigner sebagai probabilitas kejadian fisis negatif yang melanggar aksioma Kolmogorov.</p>

  </details>

  <details>
  <summary><h3>E. Kode GKP (Gottesman-Kitaev-Preskill) dan proteksi pergeseran kontinu</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami konsep pengodean qubit logis dalam kisi periodik ruang fase.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami konsep pengodean qubit logis dalam kisi periodik ruang fase.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kode GKP (Gottesman-Kitaev-Preskill) dan proteksi pergeseran kontinu</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip kisi GKP.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kode GKP ideal yang berenergi tak-hingga dapat dibuat langsung di laboratorium tanpa pemotongan amplop Gaussian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode GKP menyandikan $|0_L\rangle$ dan $|1_L\rangle$ sebagai deretan puncak gelombang squeezed yang terpisah jarak $2\sqrt{\pi}$ (atau $\sqrt{\pi}$), memungkinkan koreksi galat pergeseran kecil $\Delta q < \sqrt{\pi}/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan konstanta kisi ruang fase $\sqrt{\pi}$; 2. Periksa apakah pergeseran $\Delta q$ jatuh di dalam sel Voronoi $\pm\sqrt{\pi}/2$; 3. Evaluasi tingkat squeezing (dB) yang diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ambang maksimum pergeseran posisi $|\Delta q|_{max} = \sqrt{\pi}/2$ yang masih dapat dikoreksi oleh kode GKP standar! <em>Kunci singkat:</em> $\sqrt{3{,}1416}/2 \approx 0{,}886$. <em>Latihan:</em> Apakah pergeseran $\Delta q = 1{,}0$ akan terdeteksi benar atau justru menimbulkan logical bit flip pada kode GKP?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip kisi GKP tanpa membahas implementasi rangkaian pengukur stabilizernya.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Fungsi Wigner dan negativitas sebagai penanda non-klasik</em> dan mendasari keputusan pada <em>Evolusi sistem terbuka: peta CPTP (Completely Positive Trace-Preserving)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3 &amp; Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kode GKP ideal yang berenergi tak-hingga dapat dibuat langsung di laboratorium tanpa pemotongan amplop Gaussian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kanal Kuantum dan Representasi Kraus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kanal Kuantum dan Representasi Kraus melalui rangkaian materi: Evolusi sistem terbuka: peta CPTP (Completely Positive Trace-Preserving), Representasi jumlah-operator Kraus: $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$, Kanal depolarisasi, bit-flip, phase-flip, dan bit-phase-flip, Kanal amplitude damping ($T_1$) dan peluruhan energi, Isomorfisme Choi-Jamiolkowski untuk mengkarakterisasi kanal.</p>

  <details>
  <summary><h3>A. Evolusi sistem terbuka: peta CPTP (Completely Positive Trace-Preserving)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa peta perubahan matriks densitas harus positif lengkap dan menjaga jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa peta perubahan matriks densitas harus positif lengkap dan menjaga jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evolusi sistem terbuka: peta CPTP (Completely Positive Trace-Preserving)</em>.</li><li>Pendalaman materi mengenai aksioma peta CPTP.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira setiap matriks positif yang menjaga jejak pasti merepresentasikan kanal fisis kuantum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinamika keadaan kuantum terbuka dimodelkan oleh peta linier $\mathcal{E}(\rho)$ yang memenuhi $\mathrm{Tr}(\mathcal{E}(\rho)) = 1$ dan tetap menghasilkan matriks positif bahkan bila bekerja hanya pada sebagian sistem terbelit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa linearitas dan pelestarian jejak; 2. Uji positivitas lengkap lewat matriks Choi ($J(\mathcal{E}) \ge 0$); 3. Bandingkan dengan peta positif non-CP seperti transpose.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Transpose $T$ pada satu qubit menjaga jejak dan positivitas lokal, namun ketika diterapkan pada satu bagian keadaan Bell $|\Phi^+\rangle$ menghasilkan nilai eigen terkecil $-0{,}5$. Apakah $T$ termasuk peta CPTP? <em>Kunci singkat:</em> Tidak (bukan CP, sehingga tidak bisa diwujudkan sebagai proses fisis). <em>Latihan:</em> Sebutkan satu alasan mengapa sifat CP wajib ada untuk sistem yang terbelit dengan lingkungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aksioma peta CPTP tanpa menurunkan teorema dilatasi Stinespring penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kode GKP (Gottesman-Kitaev-Preskill) dan proteksi pergeseran kontinu</em>, uraian ini membuka jalan menuju <em>Representasi jumlah-operator Kraus: $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap matriks positif yang menjaga jejak pasti merepresentasikan kanal fisis kuantum.</p>

  </details>

  <details>
  <summary><h3>B. Representasi jumlah-operator Kraus: $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan operator Kraus untuk menghitung evolusi keadaan di bawah derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan operator Kraus untuk menghitung evolusi keadaan di bawah derau.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Representasi jumlah-operator Kraus: $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada bentuk Kraus satu qubit.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan bahwa syarat kelengkapan adalah $\sum K_k^\dagger K_k = I$ (bukan $\sum K_k K_k^\dagger = I$, yang hanya berlaku untuk kanal unital).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap peta CPTP pada ruang berdimensi $d$ dapat ditulis memakai maksimal $d^2$ operator Kraus $K_k$ yang memenuhi syarat kelengkapan $\sum_k K_k^\dagger K_k = I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh operator Kraus $K_k$; 2. Verifikasi $\sum_k K_k^\dagger K_k = I$; 3. Evaluasi $\sum_k K_k \rho K_k^\dagger$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kanal bit-flip dengan peluang $p$ memiliki $K_0 = \sqrt{1-p}\,I$ dan $K_1 = \sqrt{p}\,X$. Hitung keluaran $\mathcal{E}(|0\rangle\langle 0|)$ saat $p = 0{,}15$! <em>Kunci singkat:</em> $0{,}85|0\rangle\langle 0| + 0{,}15|1\rangle\langle 1| = \mathrm{diag}(0{,}85; 0{,}15)$. <em>Latihan:</em> Verifikasi secara eksplisit bahwa $K_0^\dagger K_0 + K_1^\dagger K_1 = I$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada bentuk Kraus satu qubit tanpa membahas kanal Gaussian.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Evolusi sistem terbuka: peta CPTP (Completely Positive Trace-Preserving)</em> dengan penerapan di <em>Kanal depolarisasi, bit-flip, phase-flip, dan bit-phase-flip</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.2 (Operator-sum representation)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa syarat kelengkapan adalah $\sum K_k^\dagger K_k = I$ (bukan $\sum K_k K_k^\dagger = I$, yang hanya berlaku untuk kanal unital).</p>

  </details>

  <details>
  <summary><h3>C. Kanal depolarisasi, bit-flip, phase-flip, dan bit-phase-flip</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan efek keempat kanal derau Pauli dasar terhadap keadaan qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efek keempat kanal derau Pauli dasar terhadap keadaan qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kanal depolarisasi, bit-flip, phase-flip, dan bit-phase-flip</em>.</li><li>Pendalaman materi mengenai kanal Pauli diskret.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kanal phase-flip mengubah populasi diagonal $|0\rangle$ dan $|1\rangle$ di basis komputasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kanal Pauli menerapkan $I, X, Y, Z$ dengan probabilitas masing-masing; kanal depolarisasi mengacak seluruh arah Bloch ke $I/2$ dengan peluang $p$ menurut $\mathcal{E}(\rho) = (1-p)\rho + \frac{p}{2}I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis probabilitas tiap cabang Pauli; 2. Evaluasi kontraksi komponen $(r_x, r_y, r_z)$; 3. Cek efek pada keadaan basis $Z$ vs $X$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah qubit berada di keadaan $|+\rangle$ lalu melewati kanal phase-flip ($K_0 = \sqrt{1-p}\,I$, $K_1 = \sqrt{p}\,Z$) dengan $p = 0{,}2$. Hitung fidelitas keadaan akhir terhadap $|+\rangle$! <em>Kunci singkat:</em> Karena $Z|+\rangle = |-\rangle$, fidelitas $F = 1 - p = 0{,}80$ ($80\%$). <em>Latihan:</em> Berapa fidelitas $|0\rangle$ setelah melewati kanal phase-flip yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan kanal Pauli diskret tanpa menguraikan penguatan kesalahan koheren.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Representasi jumlah-operator Kraus: $\mathcal{E}(\rho) = \sum_k K_k \rho K_k^\dagger$</em> agar siap dipakai pada analisis <em>Kanal amplitude damping ($T_1$) dan peluruhan energi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.2 (Operator-sum representation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kanal phase-flip mengubah populasi diagonal $|0\rangle$ dan $|1\rangle$ di basis komputasi.</p>

  </details>

  <details>
  <summary><h3>D. Kanal amplitude damping ($T_1$) dan peluruhan energi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memodelkan kehilangan energi spontan $|1\rangle \to |0\rangle$ menggunakan operator Kraus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kehilangan energi spontan $|1\rangle \to |0\rangle$ menggunakan operator Kraus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kanal amplitude damping ($T_1$) dan peluruhan energi</em>.</li><li>Pendalaman materi mengenai subbab ini memodelkan peluruhan suhu nol ($T \to 0$).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan faktor peluruhan koherensi ($\sqrt{1-\gamma} = e^{-t/2T_1}$) dengan faktor peluruhan populasi ($e^{-t/T_1}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator Kraus amplitude damping dengan peluang peluruhan $\gamma = 1 - e^{-t/T_1}$ adalah $K_0 = \begin{pmatrix} 1 & 0 \\ 0 & \sqrt{1-\gamma} \end{pmatrix}$ dan $K_1 = \begin{pmatrix} 0 & \sqrt{\gamma} \\ 0 & 0 \end{pmatrix}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma = 1 - e^{-t/T_1}$; 2. Evaluasi populasi $\rho_{11}' = (1-\gamma)\rho_{11}$; 3. Evaluasi koherensi $\rho_{01}' = \sqrt{1-\gamma}\,\rho_{01}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah qubit ber-$T_1 = 50\,\mu\text{s}$ dimulai di keadaan $|1\rangle$ lalu dibiarkan diam selama $t = 50\,\mu\text{s}$. Hitung $\gamma$ dan peluang qubit masih di $|1\rangle$! <em>Kunci singkat:</em> $\gamma = 1 - e^{-1} \approx 0{,}632$; peluang masih di $|1\rangle$ adalah $e^{-1} \approx 0{,}368$ ($36{,}8\%$). <em>Latihan:</em> Hitung faktor penyusutan elemen koherensi $\rho_{01}$ pada durasi yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memodelkan peluruhan suhu nol ($T \to 0$) tanpa memasukkan eksitasi termal naik (<em>generalized amplitude damping</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kanal depolarisasi, bit-flip, phase-flip, dan bit-phase-flip</em> utuh, parameter di sini diteruskan ke <em>Isomorfisme Choi-Jamiolkowski untuk mengkarakterisasi kanal</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 8.2 (Operator-sum representation)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan faktor peluruhan koherensi ($\sqrt{1-\gamma} = e^{-t/2T_1}$) dengan faktor peluruhan populasi ($e^{-t/T_1}$).</p>

  </details>

  <details>
  <summary><h3>E. Isomorfisme Choi-Jamiolkowski untuk mengkarakterisasi kanal</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merepresentasikan kanal kuantum sebagai matriks keadaan positif berdimensi $d^2 \times d^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merepresentasikan kanal kuantum sebagai matriks keadaan positif berdimensi $d^2 \times d^2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Isomorfisme Choi-Jamiolkowski untuk mengkarakterisasi kanal</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan konsep isomorfisme Choi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan bahwa matriks Choi hanya berjejak $1$ jika memakai normalisasi $|\Phi^+\rangle$ (bukan unnormalized maximally entangled state).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui isomorfisme Choi-Jamiolkowski, peta $\mathcal{E}$ diterapkan pada separuh keadaan maksimal terbelit $|\Phi^+\rangle$ menghasilkan matriks Choi $J(\mathcal{E}) = (I \otimes \mathcal{E})(|\Phi^+\rangle\langle\Phi^+|)$ yang menentukan sifat CP secara langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan keadaan terbelit $|\Phi^+\rangle$ pada ruang $d \times d$; 2. Terapkan kanal $\mathcal{E}$ pada subsistem kedua; 3. Uji apakah seluruh nilai eigen $J(\mathcal{E}) \ge 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa ukuran matriks Choi $J(\mathcal{E})$ untuk mengkarakterisasi penuh satu kanal satu-qubit ($d=2$) dan satu kanal dua-qubit ($d=4$)? <em>Kunci singkat:</em> Satu qubit: $4 \times 4$ ($16$ elemen); dua qubit: $16 \times 16$ ($256$ elemen). <em>Latihan:</em> Berapa jumlah parameter riil independen dalam tomografi proses satu qubit (kanal CPTP)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep isomorfisme Choi tanpa menguraikan detail <em>Quantum Process Tomography</em> multi-qubit.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kanal amplitude damping ($T_1$) dan peluruhan energi</em> dan mendasari keputusan pada <em>Grup Pauli $n$-qubit $\mathcal{P}_n$ dan sifat komutasi/anti-komutasi</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa matriks Choi hanya berjejak $1$ jika memakai normalisasi $|\Phi^+\rangle$ (bukan unnormalized maximally entangled state).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kuantifikasi Simetri, Basis Stabilizer, dan Representasi Pauli</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kuantifikasi Simetri, Basis Stabilizer, dan Representasi Pauli melalui rangkaian materi: Grup Pauli $n$-qubit $\mathcal{P}_n$ dan sifat komutasi/anti-komutasi, Representasi keadaan stabilizer dengan $n$ generator komutatif, Penghematan memori representasi stabilizer (tableau) vs vektor keadaan, Keadaan graf (graph states) dan keadaan klaster untuk MBQC, Ekspansi operator dalam basis Pauli (Pauli decomposition).</p>

  <details>
  <summary><h3>A. Grup Pauli $n$-qubit $\mathcal{P}_n$ dan sifat komutasi/anti-komutasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguji apakah dua operator string Pauli saling komut atau anti-komut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah dua operator string Pauli saling komut atau anti-komut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Grup Pauli $n$-qubit $\mathcal{P}_n$ dan sifat komutasi/anti-komutasi</em>.</li><li>Pendalaman materi mengenai aljabar string Pauli sebagai prasyarat representasi stabilizer.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira jika dua posisi berbeda muncul maka keduanya otomatis anti-komut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua string Pauli $n$-qubit saling komut jika jumlah posisi tempat keduanya memiliki operator non-identitas berbeda ($X, Y, Z$) bernilai genap, dan anti-komut jika bernilai ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan tiap indeks qubit satu per satu; 2. Hitung banyaknya pasangan berbeda yang keduanya bukan $I$; 3. Genap berarti komut ($+$), ganjil berarti anti-komut ($-$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan apakah $P_1 = X \otimes Z \otimes I$ dan $P_2 = Z \otimes X \otimes Y$ saling komut atau anti-komut! <em>Kunci singkat:</em> Posisi 1: $X$ vs $Z$ (beda); posisi 2: $Z$ vs $X$ (beda); posisi 3: $I$ vs $Y$ (salah satu $I$). Total posisi berbeda $= 2$ (genap), jadi keduanya saling komut! <em>Latihan:</em> Uji komutasi antara $X \otimes X \otimes X$ dan $Z \otimes Z \otimes Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aljabar string Pauli sebagai prasyarat representasi stabilizer tanpa membahas dekoder kode.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Isomorfisme Choi-Jamiolkowski untuk mengkarakterisasi kanal</em>, uraian ini membuka jalan menuju <em>Representasi keadaan stabilizer dengan $n$ generator komutatif</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.5 (Stabilizer formalism)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jika dua posisi berbeda muncul maka keduanya otomatis anti-komut.</p>

  </details>

  <details>
  <summary><h3>B. Representasi keadaan stabilizer dengan $n$ generator komutatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mendeskripsikan keadaan kuantum tertentu secara kompak tanpa vektor eksponensial $2^n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeskripsikan keadaan kuantum tertentu secara kompak tanpa vektor eksponensial $2^n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Representasi keadaan stabilizer dengan $n$ generator komutatif</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan deskripsi keadaan stabilizer.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencantumkan generator yang tidak saling komut atau berjumlah kurang dari $n$ untuk satu keadaan unik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah keadaan stabilizer $|\psi\rangle$ adalah eigenstate bersama bernilai eigen $+1$ dari $n$ operator Pauli independen saling komut $S = \langle g_1, \dots, g_n \rangle$; misalnya $|0\rangle$ distabilkan oleh $\langle +Z \rangle$ dan $|\Phi^+\rangle$ oleh $\langle XX, ZZ \rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan $n$ generator Pauli saling komut; 2. Periksa bahwa $-I \notin S$; 3. Verifikasi $g_i |\psi\rangle = +|\psi\rangle$ untuk seluruh $i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi apakah keadaan $|00\rangle$ dan $|\Phi^+\rangle$ masing-masing distabilkan oleh $XX$ dan $ZZ$! <em>Kunci singkat:</em> Untuk $|\Phi^+\rangle$: $XX|\Phi^+\rangle = |\Phi^+\rangle$ dan $ZZ|\Phi^+\rangle = |\Phi^+\rangle$; untuk $|00\rangle$: $ZZ|00\rangle = +|00\rangle$ namun $XX|00\rangle = |11\rangle \ne |00\rangle$. <em>Latihan:</em> Tentukan dua generator stabilizer unik untuk keadaan Bell $|\Psi^-\rangle$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan deskripsi keadaan stabilizer tanpa membahas gerbang Clifford dinamis (Buku 09).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Grup Pauli $n$-qubit $\mathcal{P}_n$ dan sifat komutasi/anti-komutasi</em> dengan penerapan di <em>Penghematan memori representasi stabilizer (tableau) vs vektor keadaan</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.5 (Stabilizer formalism)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan generator yang tidak saling komut atau berjumlah kurang dari $n$ untuk satu keadaan unik.</p>

  </details>

  <details>
  <summary><h3>C. Penghematan memori representasi stabilizer (tableau) vs vektor keadaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung rasio kompresi deskripsi keadaan stabilizer dibanding vektor amplitudo $2^n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio kompresi deskripsi keadaan stabilizer dibanding vektor amplitudo $2^n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penghematan memori representasi stabilizer (tableau) vs vektor keadaan</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan efisiensi penyimpanan tableau.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira setiap keadaan kuantum sembarang dapat direpresentasikan secara kompak memakai formalisme stabilizer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu vektor keadaan $n$-qubit butuh $2^n$ bilangan kompleks, sedangkan matriks biner (tableau) $n$ generator stabilizer hanya butuh $O(n^2)$ bit ($n \times (2n+1)$ bit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran tableau $n(2n+1)$ bit; 2. Bandingkan dengan memori vektor penuh $2^n \times 16$ byte; 3. Evaluasi titik potong efisiensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keadaan stabilizer $n = 100$ qubit (mis. $|0\rangle^{\otimes 100}$ atau klaster $100$-qubit), berapa bit memori yang dibutuhkan format tableau $n(2n+1)$? <em>Kunci singkat:</em> $100 \times 201 = 20.100$ bit ($\approx 2{,}5\text{ KB}$!), dibanding $2^{100}$ kompleks yang melampaui kapasitas seluruh komputer di Bumi. <em>Latihan:</em> Hitung ukuran bit tableau untuk $n = 1.000$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan efisiensi penyimpanan tableau tanpa menguraikan algoritma update Aaronson-Gottesman.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Representasi keadaan stabilizer dengan $n$ generator komutatif</em> agar siap dipakai pada analisis <em>Keadaan graf (graph states) dan keadaan klaster untuk MBQC</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.5 (Stabilizer formalism)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap keadaan kuantum sembarang dapat direpresentasikan secara kompak memakai formalisme stabilizer.</p>

  </details>

  <details>
  <summary><h3>D. Keadaan graf (graph states) dan keadaan klaster untuk MBQC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merepresentasikan kelas keadaan stabilizer multi-qubit menggunakan simpul dan sisi graf.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merepresentasikan kelas keadaan stabilizer multi-qubit menggunakan simpul dan sisi graf.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keadaan graf (graph states) dan keadaan klaster untuk MBQC</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan representasi graf.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menukar operator $X$ dan $Z$ dalam definisi generator $K_a = X_a \prod_{b \in N(a)} Z_b$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada keadaan graf $|G\rangle$, setiap simpul mewakili qubit yang diinisialisasi ke $|+\rangle$, setiap sisi mewakili gerbang $CZ$, dan generator stabilizer di simpul $a$ adalah $K_a = X_a \prod_{b \in N(a)} Z_b$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar graf $G=(V,E)$; 2. Tulis generator $K_a$ bagi tiap simpul $a$; 3. Periksa seluruh $K_a$ saling komut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis ketiga generator stabilizer untuk keadaan graf rantai lurus $3$-qubit ($1 - 2 - 3$)! <em>Kunci singkat:</em> $K_1 = X_1 Z_2$, $K_2 = Z_1 X_2 Z_3$, $K_3 = Z_2 X_3$. <em>Latihan:</em> Tulis generator stabilizer untuk graf bintang $4$-qubit dengan simpul pusat $1$ terhubung ke $2, 3, 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan representasi graf tanpa membahas skema pengukuran komputasi MBQC lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penghematan memori representasi stabilizer (tableau) vs vektor keadaan</em> utuh, parameter di sini diteruskan ke <em>Ekspansi operator dalam basis Pauli (Pauli decomposition)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar operator $X$ dan $Z$ dalam definisi generator $K_a = X_a \prod_{b \in N(a)} Z_b$.</p>

  </details>

  <details>
  <summary><h3>E. Ekspansi operator dalam basis Pauli (Pauli decomposition)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguraikan Hamiltonian molekul atau observabel kompleks menjadi jumlah berbobot string Pauli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan Hamiltonian molekul atau observabel kompleks menjadi jumlah berbobot string Pauli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ekspansi operator dalam basis Pauli (Pauli decomposition)</em>.</li><li>Pendalaman materi mengenai dekomposisi Pauli dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa membagi hasil jejak $\mathrm{Tr}(HP_k)$ dengan $2^n$ sehingga koefisien melenceng faktor $2^n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap matriks Hermitean $2^n \times 2^n$ dapat ditulis $H = \sum_k c_k P_k$ dengan koefisien riil $c_k = \frac{1}{2^n}\mathrm{Tr}(H P_k)$, sehingga ekspektasi energi diukur suku per suku di komputer kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jejak $\mathrm{Tr}(H P_k)$ dibagi $2^n$; 2. Buang suku berkoefisien nol; 3. Kelompokkan string Pauli yang saling komut (qubit-wise commuting) untuk hemat pengukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan matriks Hermitean $2\times 2$ $H = \begin{pmatrix} 3 & 1 \\ 1 & -1 \end{pmatrix}$. Uraikan $H$ ke dalam basis Pauli $\{I, X, Z\}$! <em>Kunci singkat:</em> $c_I = \mathrm{Tr}(H)/2 = 1$, $c_Z = \mathrm{Tr}(HZ)/2 = 2$, $c_X = \mathrm{Tr}(HX)/2 = 1$, sehingga $H = I + 2Z + X$. <em>Latihan:</em> Verifikasi bahwa $I + 2Z + X$ benar-benar kembali ke matriks $H$ semula.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dekomposisi Pauli dasar tanpa menguraikan transformasi fermion Jordan-Wigner.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Keadaan graf (graph states) dan keadaan klaster untuk MBQC</em> dan mendasari keputusan pada <em>Perbedaan statistik antikomutasi fermion vs operator Pauli qubit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.5 (Stabilizer formalism)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil jejak $\mathrm{Tr}(HP_k)$ dengan $2^n$ sehingga koefisien melenceng faktor $2^n$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemetaan Fermion ke Qubit dan Representasi Fisika</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemetaan Fermion ke Qubit dan Representasi Fisika melalui rangkaian materi: Perbedaan statistik antikomutasi fermion vs operator Pauli qubit, Transformasi Jordan-Wigner: bobot Pauli $O(n)$, Transformasi Bravyi-Kitaev: keseimbangan bobot $O(\log n)$, Pengurangan qubit melalui simetri paritas dan $Z_2$ tapering, Pengodean bilangan bulat dan variabel kontinu pada grid diskret.</p>

  <details>
  <summary><h3>A. Perbedaan statistik antikomutasi fermion vs operator Pauli qubit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa operator penciptaan/pemusnahan fermion tidak dapat dipetakan langsung 1-ke-1 ke $X, Y, Z$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa operator penciptaan/pemusnahan fermion tidak dapat dipetakan langsung 1-ke-1 ke $X, Y, Z$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbedaan statistik antikomutasi fermion vs operator Pauli qubit</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan motivasi pemetaan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghilangkan string $Z$ antar-qubit sehingga melanggar prinsip larangan Pauli pada simulasi molekul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator fermion memenuhi $\{a_j, a_k^\dagger\} = \delta_{jk}$ (antikomutasi antar-site berbeda), sedangkan operator Pauli pada qubit berbeda saling komut ($[X_j, X_k] = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hubungan antikomutasi fermion; 2. Identifikasi ketidakcocokan dengan sifat komutasi qubit; 3. Tambahkan rantai paritas ($Z$-string) untuk memulihkan antikomutasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem $2$-mode, buktikan bahwa pasangan operator naif $X_1$ dan $X_2$ saling komut (bukan antikomut), sedangkan $X_1$ dan $Z_1 X_2$ saling antikomut! <em>Kunci singkat:</em> $(X_1)(Z_1 X_2) = (X_1 Z_1) X_2 = -Z_1 X_1 X_2 = -(Z_1 X_2)(X_1)$, memulihkan sifat fermion. <em>Latihan:</em> Cek apakah $Y_1$ dan $Z_1 Y_2$ juga saling antikomut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan motivasi pemetaan tanpa masuk ke kimia kuantum elektron molekul besar.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Ekspansi operator dalam basis Pauli (Pauli decomposition)</em>, uraian ini membuka jalan menuju <em>Transformasi Jordan-Wigner: bobot Pauli $O(n)$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan string $Z$ antar-qubit sehingga melanggar prinsip larangan Pauli pada simulasi molekul.</p>

  </details>

  <details>
  <summary><h3>B. Transformasi Jordan-Wigner: bobot Pauli $O(n)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi operator fermion ke string Pauli dengan pengodean okupansi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi operator fermion ke string Pauli dengan pengodean okupansi lokal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Transformasi Jordan-Wigner: bobot Pauli $O(n)$</em>.</li><li>Pendalaman materi mengenai pemetaan Jordan-Wigner dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira Jordan-Wigner menghasilkan Hamiltonian berinteraksi pendek (tetangga dekat) untuk sistem 2D/3D.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jordan-Wigner memetakan $a_j^\dagger \mapsto \frac{1}{2}(X_j - iY_j) Z_{j-1} \dots Z_0$ sehingga keadaan okupansi mudah dibaca, namun panjang string $Z$ tumbuh linier $O(n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan informasi okupansi orbital di qubit ke-$j$; 2. Sisipkan rantai $Z$ dari indeks $0$ hingga $j-1$; 3. Evaluasi bobot Pauli (jumlah operator non-identitas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem $n = 20$ orbital spin, berapa bobot Pauli maksimum operator tunggal $a_{19}^\dagger$ dalam transformasi Jordan-Wigner? <em>Kunci singkat:</em> Bobot $= 20$ (terdiri atas satu operator $X/Y$ di qubit 19 dan $19$ operator $Z$ di qubit 0–18). <em>Latihan:</em> Hitung bobot Pauli operator $a_5^\dagger$ pada pemetaan Jordan-Wigner.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan pemetaan Jordan-Wigner dasar tanpa mengoptimasi penomoran orbital.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perbedaan statistik antikomutasi fermion vs operator Pauli qubit</em> dengan penerapan di <em>Transformasi Bravyi-Kitaev: keseimbangan bobot $O(\log n)$</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Jordan-Wigner menghasilkan Hamiltonian berinteraksi pendek (tetangga dekat) untuk sistem 2D/3D.</p>

  </details>

  <details>
  <summary><h3>C. Transformasi Bravyi-Kitaev: keseimbangan bobot $O(\log n)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana penyimpanan paritas pohon biner memangkas panjang string Pauli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana penyimpanan paritas pohon biner memangkas panjang string Pauli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Transformasi Bravyi-Kitaev: keseimbangan bobot $O(\log n)$</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip skala Bravyi-Kitaev.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pemetaan Bravyi-Kitaev mengurangi jumlah qubit yang dibutuhkan (jumlah qubit tetap sama $n$, hanya bobot operator yang berkurang).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Bravyi-Kitaev menyeimbangkan penyimpanan okupansi dan paritas parsial memakai matriks pohon biner sehingga bobot Pauli rata-rata maupun maksimum hanya $O(\log n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan bobot string Jordan-Wigner ($O(n)$) vs Bravyi-Kitaev ($O(\log n)$); 2. Evaluasi kedalaman sirkuit gerbang eksponensial Pauli; 3. Pilih pemetaan sesuai ukuran molekul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk molekul dengan $n = 64$ orbital spin, bandingkan orde bobot operator Jordan-Wigner ($n$) terhadap Bravyi-Kitaev ($\log_2 n$)! <em>Kunci singkat:</em> JW $\sim 64$; BK $\sim \log_2 64 = 6$ (pengurangan panjang string lebih dari $10\times$). <em>Latihan:</em> Hitung perbandingan orde untuk $n = 256$ orbital spin.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip skala Bravyi-Kitaev tanpa mengulas penyusunan matriks Fenwick penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Transformasi Jordan-Wigner: bobot Pauli $O(n)$</em> agar siap dipakai pada analisis <em>Pengurangan qubit melalui simetri paritas dan $Z_2$ tapering</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pemetaan Bravyi-Kitaev mengurangi jumlah qubit yang dibutuhkan (jumlah qubit tetap sama $n$, hanya bobot operator yang berkurang).</p>

  </details>

  <details>
  <summary><h3>D. Pengurangan qubit melalui simetri paritas dan $Z_2$ tapering</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memangkas jumlah qubit simulasi menggunakan hukum kekekalan jumlah elektron dan spin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas jumlah qubit simulasi menggunakan hukum kekekalan jumlah elektron dan spin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengurangan qubit melalui simetri paritas dan $Z_2$ tapering</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan prinsip tapering simetri.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memangkas qubit simetri tanpa mengunci sektor jumlah partikel target molekul yang benar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh suku Pauli dalam Hamiltonian molekul komut dengan simetri $Z_2$ (mis. paritas elektron spin-atas dan spin-bawah), masing-masing simetri memungkinkan pemangkasan $1$ qubit tanpa kehilangan akurasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi operator simetri paritas yang komut dengan seluruh $P_k$; 2. Tetapkan sektor nilai eigen ($\pm 1$); 3. Buang qubit redundan dari register simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simulasi molekul $\mathrm{H}_2$ pada basis minimal STO-3G memiliki $4$ orbital spin ($4$ qubit awal). Dengan memanfaatkan kekekalan paritas elektron spin-atas dan spin-bawah ($2$ simetri $Z_2$), berapa jumlah qubit tersisa? <em>Kunci singkat:</em> $4 - 2 = 2$ qubit (bahkan $1$ qubit pada simetri ekstra). <em>Latihan:</em> Jika molekul memiliki $12$ orbital spin dan $2$ simetri $Z_2$ teridentifikasi, berapa qubit minimum setelah tapering?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan prinsip tapering simetri tanpa masuk ke dekomposisi grup ruang kristal.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Transformasi Bravyi-Kitaev: keseimbangan bobot $O(\log n)$</em> utuh, parameter di sini diteruskan ke <em>Pengodean bilangan bulat dan variabel kontinu pada grid diskret</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas qubit simetri tanpa mengunci sektor jumlah partikel target molekul yang benar.</p>

  </details>

  <details>
  <summary><h3>E. Pengodean bilangan bulat dan variabel kontinu pada grid diskret</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kebutuhan qubit dan resolusi grid untuk merepresentasikan fungsi gelombang posisi $1$D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan qubit dan resolusi grid untuk merepresentasikan fungsi gelombang posisi $1$D.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengodean bilangan bulat dan variabel kontinu pada grid diskret</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pemetaan grid posisi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira resolusi grid meningkat linier saat menambah jumlah qubit (seharusnya meningkat eksponensial $2\times$ per qubit).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika domain posisi sepanjang $L$ didiskretisasi ke dalam $N = 2^n$ titik grid menggunakan $n$ qubit, maka resolusi spasi adalah $\Delta x = L / 2^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang domain $L$; 2. Pilih jumlah qubit grid $n$; 3. Hitung resolusi $\Delta x = L/2^n$ dan batas momentum Nyquist.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah paket gelombang 1D disimulasikan pada rentang $L = 10\text{ nm}$ memakai $n = 8$ qubit grid. Hitung jumlah titik grid $N$ dan resolusi spasial $\Delta x$! <em>Kunci singkat:</em> $N = 2^8 = 256$ titik; $\Delta x = 10 / 256 \approx 0{,}039\text{ nm}$ ($0{,}39\,\text{\AA}$). <em>Latihan:</em> Berapa qubit grid yang dibutuhkan agar resolusi $\Delta x$ menjadi dua kali lebih halus?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pemetaan grid posisi tanpa membahas evolusi QFT-Trotter.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengurangan qubit melalui simetri paritas dan $Z_2$ tapering</em> dan mendasari keputusan pada <em>Protokol teleportasi kuantum Bennett dkk. (1993)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira resolusi grid meningkat linier saat menambah jumlah qubit (seharusnya meningkat eksponensial $2\times$ per qubit).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teleportasi Kuantum dan Pertukaran Keterbelitan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Teleportasi Kuantum dan Pertukaran Keterbelitan melalui rangkaian materi: Protokol teleportasi kuantum Bennett dkk. (1993), Konsistensi teleportasi dengan teorema no-cloning dan no-signaling, Pengaruh fidelitas pasangan Bell tak-sempurna pada teleportasi, Entanglement swapping dan arsitektur repeater kuantum, Teleportasi gerbang (Gate Teleportation) sebagai dasar toleransi kesalahan.</p>

  <details>
  <summary><h3>A. Protokol teleportasi kuantum Bennett dkk. (1993)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melacak langkah transfer satu keadaan qubit tak diketahui tanpa memindah partikel fisiknya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak langkah transfer satu keadaan qubit tak diketahui tanpa memindah partikel fisiknya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Protokol teleportasi kuantum Bennett dkk. (1993)</em>.</li><li>Pendalaman materi mengenai teleportasi satu qubit ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira teleportasi kuantum memindahkan materi fisik atau melanggar kecepatan cahaya (wajib menunggu $2$ bit klasik).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teleportasi membutuhkan $1$ pasangan Bell bersama ($1$ ebit) dan pengiriman $2$ bit klasik; Alice mengukur qubit pesan + bagian Bell-nya pada basis Bell, lalu Bob menerapkan koreksi Pauli ($I, X, Z, ZX$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan $|\psi\rangle_A |\Phi^+\rangle_{BC}$; 2. Ekspansi sistem dalam basis Bell pada $AB$; 3. Terapkan koreksi Pauli di $C$ sesuai $2$ bit hasil ukur Alice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil pengukuran Bell Alice adalah $10$ (mengacu pada proyeksi $|\Phi^-\rangle$) saat mentransmisikan $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$, keadaan Bob sebelum koreksi adalah $\alpha|0\rangle - \beta|1\rangle$. Gerbang Pauli apa yang harus diterapkan Bob? <em>Kunci singkat:</em> Gerbang $Z$ (mengubah tanda minus menjadi plus kembali). <em>Latihan:</em> Gerbang koreksi apa yang dibutuhkan jika keadaan Bob sebelum koreksi adalah $\beta|0\rangle - \alpha|1\rangle$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teleportasi satu qubit ideal tanpa membahas teleportasi variabel kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengodean bilangan bulat dan variabel kontinu pada grid diskret</em>, uraian ini membuka jalan menuju <em>Konsistensi teleportasi dengan teorema no-cloning dan no-signaling</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.3.7 (Quantum teleportation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teleportasi kuantum memindahkan materi fisik atau melanggar kecepatan cahaya (wajib menunggu $2$ bit klasik).</p>

  </details>

  <details>
  <summary><h3>B. Konsistensi teleportasi dengan teorema no-cloning dan no-signaling</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membuktikan mengapa salinan asli selalu hancur dan tidak ada sinyal superluminal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa salinan asli selalu hancur dan tidak ada sinyal superluminal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konsistensi teleportasi dengan teorema no-cloning dan no-signaling</em>.</li><li>Pendalaman materi mengenai subbab ini mengulas uji konsistensi fundamental.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyangka Bob bisa membaca keadaan $|\psi\rangle$ secara statistik sebelum menerima hasil pengukuran Alice.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah pengukuran Bell Alice, keadaan asli di sisi Alice hancur menjadi hasil acak $2$ bit (sehingga tidak ada duplikat), dan sebelum $2$ bit itu tiba, matriks densitas Bob selalu tepat $I/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung matriks densitas tereduksi Bob sebelum komunikasi klasik; 2. Periksa ketidakbergantungan terhadap $|\psi\rangle$; 3. Konfirmasi kehancuran informasi awal di sisi Alice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam $1.000$ kali teleportasi keadaan murni $|0\rangle$, sebelum Bob menerima $2$ bit klasik Alice, berapa rata-rata jumlah hasil $|0\rangle$ yang diamati Bob jika ia langsung mengukur basis $Z$? <em>Kunci singkat:</em> Sekitar $500$ kali ($50\%$, karena $\rho_B = I/2$ acak sempurna). <em>Latihan:</em> Berapa bit klasik minimum yang harus dikirim Alice agar fidelitas teleportasi mencapai $100\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengulas uji konsistensi fundamental tanpa menguraikan kriptografi kuantum penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Protokol teleportasi kuantum Bennett dkk. (1993)</em> dengan penerapan di <em>Pengaruh fidelitas pasangan Bell tak-sempurna pada teleportasi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.3.7 (Quantum teleportation)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka Bob bisa membaca keadaan $|\psi\rangle$ secara statistik sebelum menerima hasil pengukuran Alice.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh fidelitas pasangan Bell tak-sempurna pada teleportasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung penurunan fidelitas teleportasi ketika sumber keterbelitan tercemar derau Werner.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan fidelitas teleportasi ketika sumber keterbelitan tercemar derau Werner.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengaruh fidelitas pasangan Bell tak-sempurna pada teleportasi</em>.</li><li>Pendalaman materi mengenai subbab ini menghitung kasus derau isotropik Werner.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan fidelitas teleportasi dengan $F_E$ langsung tanpa memakai faktor rata-rata bola Bloch $(2F_E+1)/3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pasangan Bell yang dibagi adalah keadaan Werner berfidelitas $F_E = (3p+1)/4$, maka fidelitas rata-rata teleportasi qubit sembarang adalah $F_{tel} = \frac{2F_E + 1}{3}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung fidelitas pasangan Bell $F_E$; 2. Substitusi ke $F_{tel} = (2F_E + 1)/3$; 3. Bandingkan dengan batas klasik <em>measure-and-prepare</em> ($F_{klas} = 2/3$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumber memproduksi pasangan Bell dengan fidelitas $F_E = 0{,}85$. Hitung fidelitas rata-rata teleportasi dan bandingkan dengan batas klasik $2/3 \approx 0{,}667$! <em>Kunci singkat:</em> $F_{tel} = (2(0{,}85) + 1)/3 = 0{,}90$ ($90\%$, unggul $+23{,}3\%$ di atas batas klasik). <em>Latihan:</em> Berapa nilai ambang minimum $F_E$ agar $F_{tel}$ masih melampaui batas klasik $2/3$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung kasus derau isotropik Werner tanpa membahas galat gerbang lokal Alice/Bob.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Konsistensi teleportasi dengan teorema no-cloning dan no-signaling</em> agar siap dipakai pada analisis <em>Entanglement swapping dan arsitektur repeater kuantum</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan fidelitas teleportasi dengan $F_E$ langsung tanpa memakai faktor rata-rata bola Bloch $(2F_E+1)/3$.</p>

  </details>

  <details>
  <summary><h3>D. Entanglement swapping dan arsitektur repeater kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami cara menyambung dua tautan terbelit jarak pendek menjadi satu tautan jarak jauh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara menyambung dua tautan terbelit jarak pendek menjadi satu tautan jarak jauh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Entanglement swapping dan arsitektur repeater kuantum</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip swapping dan motivasi repeater.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira repeater kuantum bisa menguatkan satu qubit memakai penguat optik EDFA biasa (dilarang no-cloning).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Alice–Relay berbagi Bell dan Relay–Bob berbagi Bell, pengukuran Bell di stasiun Relay memproyeksikan Alice dan Bob langsung ke keadaan terbelit meski partikel keduanya tidak pernah bertemu secara fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan dua pasangan Bell terpisah $AB_1$ dan $B_2C$; 2. Lakukan pengukuran Bell pada $B_1 B_2$; 3. Kirim hasil klasik ke ujung untuk koreksi Pauli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tautan serat $400\text{ km}$ dibagi menjadi $4$ segmen @ $100\text{ km}$. Bila atenuasi serat $\alpha = 0{,}20\text{ dB/km}$, bandingkan transmisi foton langsung $400\text{ km}$ ($10^{-80/10}$) terhadap transmisi per segmen $100\text{ km}$ ($10^{-20/10}$)! <em>Kunci singkat:</em> Langsung: $10^{-8}$ ($1$ foton per $10^8$); per segmen: $10^{-2}$ ($10^6$ kali lebih tinggi tiap segmennya!). <em>Latihan:</em> Berapa kali lipat kerugian dB berkurang jika jarak segmen dipendekkan dari $100\text{ km}$ menjadi $50\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip swapping dan motivasi repeater tanpa membahas memori atom detail.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengaruh fidelitas pasangan Bell tak-sempurna pada teleportasi</em> utuh, parameter di sini diteruskan ke <em>Teleportasi gerbang (Gate Teleportation) sebagai dasar toleransi kesalahan</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira repeater kuantum bisa menguatkan satu qubit memakai penguat optik EDFA biasa (dilarang no-cloning).</p>

  </details>

  <details>
  <summary><h3>E. Teleportasi gerbang (Gate Teleportation) sebagai dasar toleransi kesalahan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami gagasan menerapkan gerbang sulit secara offline lewat keadaan sumber daya khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami gagasan menerapkan gerbang sulit secara offline lewat keadaan sumber daya khusus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teleportasi gerbang (Gate Teleportation) sebagai dasar toleransi kesalahan</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan konsep gate teleportation.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira koreksi umpan balik untuk teleportasi gerbang $T$ memerlukan gerbang non-Clifford lagi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam komputasi toleran kesalahan, gerbang non-Clifford seperti $T$ dapat diterapkan ke data tanpa menyentuh data secara langsung oleh gerbang berisiko dengan cara menyiapkan <em>magic state</em> dan melakukan teleportasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan keadaan ancilla khusus $|T\rangle = T|+\rangle$; 2. Lakukan teleportasi bersyarat (CNOT + ukur); 3. Terapkan koreksi Clifford ($S$) bila hasil ukur $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika preparasi langsung <em>magic state</em> gagal dengan peluang $10\%$ namun dapat diulang di luar jalur (<em>offline</em>) sebelum menyentuh qubit data, berapa peluang keberhasilan dalam paling sedikit $1$ dari $3$ percobaan independen? <em>Kunci singkat:</em> $1 - (0{,}1)^3 = 0{,}999$ ($99{,}9\%$). <em>Latihan:</em> Mengapa pendekatan <em>offline</em> ini menjaga qubit data dari akumulasi galat selama menunggu preparasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan konsep gate teleportation tanpa membahas protokol distilasi Bravyi-Kitaev penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Entanglement swapping dan arsitektur repeater kuantum</em> dan mendasari keputusan pada <em>Teorema kompresi Schumacher sebagai padanan kuantum Shannon</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1.3.7 (Quantum teleportation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koreksi umpan balik untuk teleportasi gerbang $T$ memerlukan gerbang non-Clifford lagi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kompresi Data Kuantum dan Batas Sumber Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kompresi Data Kuantum dan Batas Sumber Daya melalui rangkaian materi: Teorema kompresi Schumacher sebagai padanan kuantum Shannon, Subruang tipikal (typical subspace) dan proyeksi kompresi, Konsentrasi dan distilasi keterbelitan (BBPSSW), Pengenceran keterbelitan (entanglement dilution) dan reversibilitas, Pemisahan komunikasi klasik, kuantum, dan sumber daya ebit.</p>

  <details>
  <summary><h3>A. Teorema kompresi Schumacher sebagai padanan kuantum Shannon</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jumlah qubit minimum yang dibutuhkan untuk memampatkan aliran keadaan kuantum murni.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah qubit minimum yang dibutuhkan untuk memampatkan aliran keadaan kuantum murni.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teorema kompresi Schumacher sebagai padanan kuantum Shannon</em>.</li><li>Pendalaman materi mengenai kompresi Schumacher ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan entropi Shannon $H(\{p_x\})$ langsung untuk sumber keadaan non-ortogonal sehingga melebih-lebihkan kebutuhan qubit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Schumacher membuktikan bahwa $n$ salinan i.i.d. dari sumber keadaan murni dengan matriks densitas rata-rata $\rho$ dapat dikompresi tanpa hilang fidelitas asimtotik ke dalam $n S(\rho)$ qubit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk matriks densitas rata-rata $\rho = \sum p_x |\psi_x\rangle\langle\psi_x|$; 2. Hitung entropi von Neumann $S(\rho)$; 3. Kalikan dengan $n$ untuk target register kompresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumber memancarkan $|0\rangle$ ($50\%$) atau $|+\rangle$ ($50\%$) sebanyak $n = 1.000$ qubit. Karena $S(\rho) \approx 0{,}601$ bit, berapa jumlah qubit minimum asimtotik untuk menyimpan seluruh pesan dengan fidelitas mendekati $1$? <em>Kunci singkat:</em> Sekitar $601$ qubit (hemat hampir $40\%$ ruang memori!). <em>Latihan:</em> Berapa qubit minimum jika sumber memancarkan $|0\rangle$ ($80\%$) dan $|1\rangle$ ($20\%$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kompresi Schumacher ideal tanpa merancang sirkuit pengodean/dekodeannya.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Teleportasi gerbang (Gate Teleportation) sebagai dasar toleransi kesalahan</em>, uraian ini membuka jalan menuju <em>Subruang tipikal (typical subspace) dan proyeksi kompresi</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 18 (Schumacher compression) &amp; Bab 19</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan entropi Shannon $H(\{p_x\})$ langsung untuk sumber keadaan non-ortogonal sehingga melebih-lebihkan kebutuhan qubit.</p>

  </details>

  <details>
  <summary><h3>B. Subruang tipikal (typical subspace) dan proyeksi kompresi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mekanisme pemilihan subruang berdimensi $\approx 2^{n S(\rho)}$ yang menampung hampir seluruh probabilitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mekanisme pemilihan subruang berdimensi $\approx 2^{n S(\rho)}$ yang menampung hampir seluruh probabilitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Subruang tipikal (typical subspace) dan proyeksi kompresi</em>.</li><li>Pendalaman materi mengenai konsep subruang tipikal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kompresi Schumacher menghilangkan keadaan dari ruang Hilbert tanpa risiko kegagalan kecil $\varepsilon$ pada $n$ hingga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas $n$ besar, hampir seluruh bobot probabilitas $\rho^{\otimes n}$ terkonsentrasi di dalam subruang tipikal berdimensi $(1\pm\varepsilon) 2^{n(S(\rho)\pm\delta)}$, sementara sisanya dapat dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dimensi ruang total $2^n$; 2. Hitung dimensi subruang tipikal $2^{n S(\rho)}$; 3. Evaluasi rasio pengecilan ruang Hilbert.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumber ber-$S(\rho) = 0{,}5$ bit dengan $n = 20$ qubit, bandingkan dimensi ruang total $2^{20}$ terhadap dimensi subruang tipikal $2^{n S(\rho)}$! <em>Kunci singkat:</em> Ruang total $2^{20} = 1.048.576$; subruang tipikal $\sim 2^{10} = 1.024$ ($1.024\times$ lebih kecil). <em>Latihan:</em> Hitung dimensi subruang tipikal untuk $n = 100$ dan $S(\rho) = 0{,}2$ bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan konsep subruang tipikal tanpa membuktikan hukum bilangan besar matriks penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Teorema kompresi Schumacher sebagai padanan kuantum Shannon</em> dengan penerapan di <em>Konsentrasi dan distilasi keterbelitan (BBPSSW)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 18 (Schumacher compression) &amp; Bab 19</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kompresi Schumacher menghilangkan keadaan dari ruang Hilbert tanpa risiko kegagalan kecil $\varepsilon$ pada $n$ hingga.</p>

  </details>

  <details>
  <summary><h3>C. Konsentrasi dan distilasi keterbelitan (BBPSSW)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami cara mengubah banyak pasangan Bell berisik menjadi lebih sedikit pasangan Bell berfidelitas tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara mengubah banyak pasangan Bell berisik menjadi lebih sedikit pasangan Bell berfidelitas tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konsentrasi dan distilasi keterbelitan (BBPSSW)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan prinsip distilasi BBPSSW.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba mendistilasi keadaan Werner dengan $F \le 0{,}5$, padahal keadaan itu sudah terpisah (tak terbelit).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol distilasi menggunakan operasi lokal dan komunikasi klasik (LOCC) seperti CNOT bilateral diikuti pengukuran untuk mendeteksi dan membuang pasangan berpotensi galat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan dua copy keadaan Werner berfidelitas $F$; 2. Terapkan CNOT lokal di Alice dan Bob; 3. Simpan pasangan pertama hanya jika hasil ukur paritas pasangan kedua cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada protokol BBPSSW untuk keadaan Werner berfidelitas awal $F = 0{,}70$ (ambang mulai naik adalah $F > 0{,}5$), rumus fidelitas keluaran setelah satu putaran sukses adalah $F' = \frac{F^2 + ((1-F)/3)^2}{F^2 + 2F(1-F)/3 + 5((1-F)/3)^2}$. Hitung $F'$! <em>Kunci singkat:</em> Pembilang $= 0{,}49 + 0{,}01 = 0{,}50$; penyebut $= 0{,}49 + 0{,}14 + 0{,}05 = 0{,}68$; jadi $F' \approx 0{,}735$ (meningkat!). <em>Latihan:</em> Uji apakah $F'$ meningkat jika $F$ awal bernilai $0{,}80$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan prinsip distilasi BBPSSW tanpa menguraikan protokol DEJMPS yang lebih cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Subruang tipikal (typical subspace) dan proyeksi kompresi</em> agar siap dipakai pada analisis <em>Pengenceran keterbelitan (entanglement dilution) dan reversibilitas</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 18 (Schumacher compression) &amp; Bab 19</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendistilasi keadaan Werner dengan $F \le 0{,}5$, padahal keadaan itu sudah terpisah (tak terbelit).</p>

  </details>

  <details>
  <summary><h3>D. Pengenceran keterbelitan (entanglement dilution) dan reversibilitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan laju konversi bolak-balik antara keadaan Bell dan keadaan terbelit parsial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan laju konversi bolak-balik antara keadaan Bell dan keadaan terbelit parsial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengenceran keterbelitan (entanglement dilution) dan reversibilitas</em>.</li><li>Pendalaman materi mengenai reversibilitas keadaan murni.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira konversi keterbelitan pada keadaan campuran juga selalu reversibel tanpa kehilangan ebit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keadaan murni bipartit $|\psi\rangle$, laju distilasi dan laju dilusi asimtotik sama-sama sama dengan entropi keterbelitan $E(|\psi\rangle) = S(\rho_A)$ ebit per salinan (reversibel!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung entropi keterbelitan $E(|\psi\rangle)$; 2. Kalikan jumlah salinan $n$ untuk mendapat jumlah ebit setara; 3. Bandingkan dengan kasus keadaan campuran yang bersifat irreversibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Alice dan Bob memiliki $n = 1.000$ salinan keadaan terbelit parsial dengan $E = 0{,}45$ ebit/salinan, berapa pasangan Bell murni yang dapat mereka distilasi secara asimtotik? <em>Kunci singkat:</em> $1.000 \times 0{,}45 = 450$ pasangan Bell murni. <em>Latihan:</em> Berapa salinan keadaan parsial tersebut yang bisa dibuat ulang dari $180$ pasangan Bell?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas reversibilitas keadaan murni tanpa menurunkan <em>entanglement cost</em> keadaan campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Konsentrasi dan distilasi keterbelitan (BBPSSW)</em> utuh, parameter di sini diteruskan ke <em>Pemisahan komunikasi klasik, kuantum, dan sumber daya ebit</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 18 (Schumacher compression) &amp; Bab 19</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konversi keterbelitan pada keadaan campuran juga selalu reversibel tanpa kehilangan ebit.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan komunikasi klasik, kuantum, dan sumber daya ebit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merangkum aturan tukar-menukar (<em>resource inequalities</em>) antara qubit, cbit, dan ebit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum aturan tukar-menukar (<em>resource inequalities</em>) antara qubit, cbit, dan ebit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemisahan komunikasi klasik, kuantum, dan sumber daya ebit</em>.</li><li>Pendalaman materi mengenai subbab ini menyintesis kalkulus sumber daya dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menukar cbit menjadi qubit tanpa bantuan keterbelitan awal (mustahil karena bit klasik tak menyimpan fase kuantum).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum sumber daya fundamental: teleportasi ($1\text{ ebit} + 2\text{ cbit} \ge 1\text{ qubit}$), superdense coding ($1\text{ ebit} + 1\text{ qubit} \ge 2\text{ cbit}$), dan transmisi langsung ($1\text{ qubit} \ge 1\text{ cbit}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan inventaris cbit, qubit, dan ebit; 2. Terapkan ketidaksetaraan sumber daya yang relevan; 3. Verifikasi tidak ada penciptaan kapasitas berlebih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengirim $20$ qubit informasi kuantum melalui teleportasi lalu mengirim balik $10$ cbit lewat superdense coding, hitung total kebutuhan ebit dan cbit! <em>Kunci singkat:</em> Teleportasi butuh $20$ ebit + $40$ cbit; superdense butuh $5$ ebit + $5$ qubit. Total $25$ ebit terpakai. <em>Latihan:</em> Tuliskan kombinasi sumber daya yang tepat untuk menjalankan $15$ putaran superdense coding.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis kalkulus sumber daya dasar tanpa membahas kapasitas saluran kuantum bising penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengenceran keterbelitan (entanglement dilution) dan reversibilitas</em> dan mendasari keputusan pada <em>Mengapa pengulangan klasik gagal pada qubit (no-cloning & galat fase)</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 18 (Schumacher compression) &amp; Bab 19</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar cbit menjadi qubit tanpa bantuan keterbelitan awal (mustahil karena bit klasik tak menyimpan fase kuantum).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Koreksi Galat Kuantum Dasar (Representasi Kode)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengantar Koreksi Galat Kuantum Dasar (Representasi Kode) melalui rangkaian materi: Mengapa pengulangan klasik gagal pada qubit (no-cloning & galat fase), Kode pengulangan tiga-qubit untuk bit-flip ($[[3,1,1]]$), Kode pengulangan tiga-qubit untuk phase-flip ($|+\rangle, |-\rangle$), Kode Shor 9-qubit dan koreksi galat sembarang ($[[9,1,3]]$), Parameter kode kuantum $[[n, k, d]]$ dan batas Hamming kuantum.</p>

  <details>
  <summary><h3>A. Mengapa pengulangan klasik gagal pada qubit (no-cloning & galat fase)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan tiga kendala unik koreksi galat kuantum dibanding kode klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tiga kendala unik koreksi galat kuantum dibanding kode klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Mengapa pengulangan klasik gagal pada qubit (no-cloning & galat fase)</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan konsep kode kuantum.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira galat sudut kecil kontinu tidak dapat dikoreksi karena jumlah kemungkinan sudutnya tak-hingga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kendala utama: (1) no-cloning melarang salin langsung $|\\psi\\rangle \\to |\\psi\\psi\\psi\\rangle$; (2) galat bersifat kontinu (bukan hanya bit flip); (3) pengukuran langsung menghancurkan superposisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan keterbelitan alih-alih penyalinan; 2. Diskretisasi galat lewat pengukuran sindrom Pauli; 3. Pulihkan keadaan memakai gerbang koreksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah qubit mengalami rotasi galat fase kecil $e^{i\epsilon Z} = \cos\epsilon\,I + i\sin\epsilon\,Z$ dengan $\epsilon = 0{,}05\text{ rad}$, berapa peluang proyeksi sindrom meruntuhkan galat tersebut menjadi galat $Z$ diskret vs tak ada galat? <em>Kunci singkat:</em> Peluang galat $Z$: $\sin^2(0{,}05) \approx 0{,}25\%$; peluang bebas galat: $\cos^2(0{,}05) \approx 99{,}75\%$. <em>Latihan:</em> Hitung peluang galat diskret jika $\epsilon = 0{,}1\text{ rad}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan konsep kode kuantum tanpa membahas arsitektur dekoder <em>surface code</em> besar.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemisahan komunikasi klasik, kuantum, dan sumber daya ebit</em>, uraian ini membuka jalan menuju <em>Kode pengulangan tiga-qubit untuk bit-flip ($[[3,1,1]]$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.1–10.4 (Shor code &amp; Hamming bound)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat sudut kecil kontinu tidak dapat dikoreksi karena jumlah kemungkinan sudutnya tak-hingga.</p>

  </details>

  <details>
  <summary><h3>B. Kode pengulangan tiga-qubit untuk bit-flip ($[[3,1,1]]$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyandikan satu qubit logis ke tiga qubit fisik untuk mengoreksi satu galat $X$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyandikan satu qubit logis ke tiga qubit fisik untuk mengoreksi satu galat $X$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kode pengulangan tiga-qubit untuk bit-flip ($[[3,1,1]]$)</em>.</li><li>Pendalaman materi mengenai kode $3$-qubit khusus galat $X$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengukur tiap qubit fisik satu per satu ($Z_1, Z_2, Z_3$) alih-alih paritas ($Z_1Z_2, Z_2Z_3$), sehingga meruntuhkan superposisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $|0_L\\rangle = |000\\rangle$ dan $|1_L\\rangle = |111\\rangle$ memiliki dua operator sindrom $Z_1 Z_2$ dan $Z_2 Z_3$ yang melokalisasi galat $X_1, X_2,$ atau $X_3$ tanpa membaca informasi logis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sandikan keadaan $\alpha|000\rangle + \beta|111\rangle$; 2. Ukur paritas $Z_1 Z_2$ dan $Z_2 Z_3$; 3. Terapkan $X$ pada qubit yang ditunjuk sindrom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila galat bit-flip tunggal terjadi pada tiap qubit fisik secara independen dengan peluang $p = 0{,}01$ ($1\%$), hitung peluang kegagalan logis (minimal $2$ galat terjadi bersamaan: $3p^2(1-p) + p^3$)! <em>Kunci singkat:</em> $\approx 3(0{,}0001)(0{,}99) = 0{,}000297$ ($0{,}03\%$, turun $33\times$ lebih rendah dari $1\%$!). <em>Latihan:</em> Hitung titik ambang $p$ tempat peluang gagal kode pengulangan $3$-qubit mulai lebih buruk daripada $1$ qubit tanpa kode ($p=0{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kode $3$-qubit khusus galat $X$ tanpa menggabungkannya dengan galat $Z$.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Mengapa pengulangan klasik gagal pada qubit (no-cloning & galat fase)</em> dengan penerapan di <em>Kode pengulangan tiga-qubit untuk phase-flip ($|+\rangle, |-\rangle$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.1–10.4 (Shor code &amp; Hamming bound)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur tiap qubit fisik satu per satu ($Z_1, Z_2, Z_3$) alih-alih paritas ($Z_1Z_2, Z_2Z_3$), sehingga meruntuhkan superposisi.</p>

  </details>

  <details>
  <summary><h3>C. Kode pengulangan tiga-qubit untuk phase-flip ($|+\rangle, |-\rangle$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami dualitas Hadamard yang mengubah proteksi bit-flip menjadi phase-flip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami dualitas Hadamard yang mengubah proteksi bit-flip menjadi phase-flip.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kode pengulangan tiga-qubit untuk phase-flip ($|+\rangle, |-\rangle$)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan dualitas phase-flip.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kode $3$-qubit mampu mengoreksi galat $X$ dan $Z$ secara bersamaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyandikan $|0_L\rangle = |+++\rangle$ dan $|1_L\rangle = |---\rangle$, galat $Z$ berubah menjadi pertukaran $|+\rangle \leftrightarrow |-\rangle$ yang dideteksi memakai sindrom $X_1 X_2$ dan $X_2 X_3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan gerbang Hadamard pada ketiga qubit kode bit-flip; 2. Ukur sindrom $X_1 X_2$ dan $X_2 X_3$; 3. Koreksi qubit yang ditunjuk dengan gerbang $Z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sindrom menghasilkan $X_1 X_2 = -1$ dan $X_2 X_3 = -1$ pada kode phase-flip $3$-qubit, qubit mana yang mengalami galat $Z$? <em>Kunci singkat:</em> Qubit kedua ($Z_2$), karena keduanya berbagi qubit ke-$2$. <em>Latihan:</em> Sindrom mana yang muncul bila galat $Z$ menimpa qubit ketiga?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan dualitas phase-flip tanpa membahas kode CSS umum.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kode pengulangan tiga-qubit untuk bit-flip ($[[3,1,1]]$)</em> agar siap dipakai pada analisis <em>Kode Shor 9-qubit dan koreksi galat sembarang ($[[9,1,3]]$)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.1–10.4 (Shor code &amp; Hamming bound)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kode $3$-qubit mampu mengoreksi galat $X$ dan $Z$ secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>D. Kode Shor 9-qubit dan koreksi galat sembarang ($[[9,1,3]]$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana penggabungan dua lapis kode 3-qubit melindungi satu qubit logis dari galat $X, Y, Z$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana penggabungan dua lapis kode 3-qubit melindungi satu qubit logis dari galat $X, Y, Z$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kode Shor 9-qubit dan koreksi galat sembarang ($[[9,1,3]]$)</em>.</li><li>Pendalaman materi mengenai struktur kode Shor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap jarak kode $d = 3$ mampu mengoreksi $3$ galat sekaligus (jarak $d$ mengoreksi $\lfloor(d-1)/2\rfloor = 1$ galat).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode Shor menyandikan $|0_L\rangle = \frac{1}{2\sqrt{2}}(|000\rangle+|111\rangle)^{\otimes 3}$, membutuhkan $9$ qubit fisik untuk mengoreksi satu galat Pauli sembarang pada posisi mana pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lapisan luar melindungi terhadap galat fase antar-blok; 2. Lapisan dalam melindungi bit-flip dalam tiap blok; 3. Ukur $8$ stabilizer untuk menemukan jenis dan lokasi galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kode Shor $[[9,1,3]]$, berapa jumlah qubit fisik, qubit logis, dan jumlah stabilizer independen ($n - k$) yang wajib diukur dalam satu siklus? <em>Kunci singkat:</em> $n = 9$ fisik, $k = 1$ logis, sehingga $9 - 1 = 8$ generator stabilizer. <em>Latihan:</em> Hitung laju kode (<em>code rate</em>) $R = k/n$ untuk kode Shor $9$-qubit dibanding kode Steane $[[7,1,3]]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan struktur kode Shor tanpa membahas kode Steane atau surface code detail.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kode pengulangan tiga-qubit untuk phase-flip ($|+\rangle, |-\rangle$)</em> utuh, parameter di sini diteruskan ke <em>Parameter kode kuantum $[[n, k, d]]$ dan batas Hamming kuantum</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.1–10.4 (Shor code &amp; Hamming bound)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak kode $d = 3$ mampu mengoreksi $3$ galat sekaligus (jarak $d$ mengoreksi $\lfloor(d-1)/2\rfloor = 1$ galat).</p>

  </details>

  <details>
  <summary><h3>E. Parameter kode kuantum $[[n, k, d]]$ dan batas Hamming kuantum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan jumlah minimum qubit fisik untuk kode koreksi galat non-degeneratif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah minimum qubit fisik untuk kode koreksi galat non-degeneratif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Parameter kode kuantum $[[n, k, d]]$ dan batas Hamming kuantum</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan batas Hamming non-degeneratif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghilangkan faktor $3$ di depan $n$ sehingga lupa memperhitungkan ketiga jenis galat Pauli ($X, Y, Z$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Quantum Hamming untuk kode non-degeneratif pengoreksi $t=1$ galat tunggal adalah $2^{n-k} \ge 1 + 3n$ (mengingat tiap qubit bisa terkena $X, Y,$ atau $Z$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan $k = 1$ dan $t = 1$; 2. Uji nilai $n$ terkecil yang memenuhi $2^{n-1} \ge 1 + 3n$; 3. Bandingkan dengan kode sempurna $[[5,1,3]]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji batas Quantum Hamming $2^{n-1} \ge 1 + 3n$ untuk $n = 4$ dan $n = 5$! <em>Kunci singkat:</em> Untuk $n = 4$: $2^3 = 8 < 1 + 12 = 13$ (gagal!); untuk $n = 5$: $2^4 = 16 \ge 1 + 15 = 16$ (terpenuhi tepat, kode sempurna Laflamme $[[5,1,3]]$!). <em>Latihan:</em> Berapa nilai $2^{n-k}$ untuk kode Steane $[[7,1,3]]$ dibanding nilai $1 + 3n$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan batas Hamming non-degeneratif tanpa membahas batas Singleton kuantum.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kode Shor 9-qubit dan koreksi galat sembarang ($[[9,1,3]]$)</em> dan mendasari keputusan pada <em>Konvensi pengurutan bit: Little-Endian (Qiskit) vs Big-Endian</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 10.1–10.4 (Shor code &amp; Hamming bound)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor $3$ di depan $n$ sehingga lupa memperhitungkan ketiga jenis galat Pauli ($X, Y, Z$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Representasi Qubit pada Perangkat Lunak Komputasi Kuantum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Representasi Qubit pada Perangkat Lunak Komputasi Kuantum melalui rangkaian materi: Konvensi pengurutan bit: Little-Endian (Qiskit) vs Big-Endian, Format representasi bilangan floating-point dan batas memori vektor, Jaringan tensor (Tensor Networks) dan Matrix Product States (MPS), Representasi matriks renggang (Sparse Matrix) untuk Hamiltonian, Visualisasi data qubit: histogram, city plot, dan sphere Qiskit.</p>

  <details>
  <summary><h3>A. Konvensi pengurutan bit: Little-Endian (Qiskit) vs Big-Endian</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mencegah kesalahan pemetaan indeks vektor saat menulis dan membaca kode simulasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kesalahan pemetaan indeks vektor saat menulis dan membaca kode simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konvensi pengurutan bit: Little-Endian (Qiskit) vs Big-Endian</em>.</li><li>Pendalaman materi mengenai konvensi indeks.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencampuradukkan urutan bit buku teks dengan keluaran histogram Qiskit sehingga salah menafsirkan keadaan qubit target.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Qiskit memakai konvensi little-endian ($q_0$ berada di bit paling kanan, $|q_2 q_1 q_0\rangle$), sedangkan banyak buku teks (termasuk Nielsen-Chuang) memakai big-endian ($q_0$ di kiri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa konvensi framework perangkat lunak yang dipakai; 2. Cek indeks amplitudo hasil <code>statevector</code>; 3. Konversi string biner hasil pengukuran secara konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam vektor keadaan $2$-qubit dengan konvensi little-endian ($|q_1 q_0\rangle$), indeks desimal mana (dari $0$ hingga $3$) yang berpadanan dengan $q_0 = 1$ dan $q_1 = 0$? <em>Kunci singkat:</em> String biner <code>01</code> = indeks $1$ (bukan indeks $2$ seperti big-endian <code>10</code>). <em>Latihan:</em> Indeks berapa dalam little-endian yang berpadanan dengan $q_2=1, q_1=0, q_0=1$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konvensi indeks tanpa menyertakan tutorial sintaks kode lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Parameter kode kuantum $[[n, k, d]]$ dan batas Hamming kuantum</em>, uraian ini membuka jalan menuju <em>Format representasi bilangan floating-point dan batas memori vektor</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan urutan bit buku teks dengan keluaran histogram Qiskit sehingga salah menafsirkan keadaan qubit target.</p>

  </details>

  <details>
  <summary><h3>B. Format representasi bilangan floating-point dan batas memori vektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung konsumsi RAM simulator statevector untuk berbagai jumlah qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsumsi RAM simulator statevector untuk berbagai jumlah qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Format representasi bilangan floating-point dan batas memori vektor</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada estimasi memori simulator.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira RAM yang dibutuhkan tumbuh linier saat menambah qubit pada simulator vektor keadaan penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulator statevector menyimpan $2^n$ amplitudo dalam presisi ganda (<code>complex128</code> = $16$ byte/amplitudo) atau presisi tunggal (<code>complex64</code> = $8$ byte/amplitudo).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $2^n$ dikalikan ukuran byte per elemen; 2. Konversi ke MB, GB, TB, atau PB; 3. Pilih simulator <em>matrix product state</em> (MPS) atau stabilizer bila memori tak cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung RAM yang diperlukan untuk mensimulasikan $n = 28$ qubit dengan presisi <code>complex128</code> ($16$ byte/amplitudo)! <em>Kunci singkat:</em> $2^{28} \times 16 = 2^{32}\text{ byte} = 4\text{ GiB}$ ($\approx 4{,}29\text{ GB}$). <em>Latihan:</em> Berapa RAM yang dibutuhkan bila menambah hanya $2$ qubit lagi menjadi $n = 30$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada estimasi memori simulator tanpa membahas optimasi paralel MPI/GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Konvensi pengurutan bit: Little-Endian (Qiskit) vs Big-Endian</em> dengan penerapan di <em>Jaringan tensor (Tensor Networks) dan Matrix Product States (MPS)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira RAM yang dibutuhkan tumbuh linier saat menambah qubit pada simulator vektor keadaan penuh.</p>

  </details>

  <details>
  <summary><h3>C. Jaringan tensor (Tensor Networks) dan Matrix Product States (MPS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami kompresi representasi keadaan $1$D dengan keterbelitan terbatas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami kompresi representasi keadaan $1$D dengan keterbelitan terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Jaringan tensor (Tensor Networks) dan Matrix Product States (MPS)</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan MPS secara kuantitatif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira MPS tetap efisien untuk sirkuit acak sangat dalam dengan keterbelitan hukum volume.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Representasi MPS memfaktorkan vektor $2^n$ menjadi rantai $n$ tensor lokal dengan dimensi ikatan maksimum (<em>bond dimension</em>) $\chi$, memakan memori hanya $O(n d \chi^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dimensi lokal $d = 2$; 2. Pilih batas bond dimension $\chi$; 3. Evaluasi pemotongan nilai singular SVD dan fidelitas aproksimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan jumlah parameter MPS ($n \cdot d \cdot \chi^2$) untuk $n = 50$ qubit, $d = 2$, dan $\chi = 16$ terhadap vektor penuh $2^{50}$! <em>Kunci singkat:</em> MPS butuh $50 \times 2 \times 256 = 25.600$ elemen, dibandingkan $2^{50} \approx 1{,}13 \times 10^{15}$ elemen vektor penuh! <em>Latihan:</em> Hitung jumlah elemen MPS bila dimensi ikatan digandakan menjadi $\chi = 32$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan MPS secara kuantitatif tanpa membahas algoritma optimasi DMRG.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Format representasi bilangan floating-point dan batas memori vektor</em> agar siap dipakai pada analisis <em>Representasi matriks renggang (Sparse Matrix) untuk Hamiltonian</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 3</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MPS tetap efisien untuk sirkuit acak sangat dalam dengan keterbelitan hukum volume.</p>

  </details>

  <details>
  <summary><h3>D. Representasi matriks renggang (Sparse Matrix) untuk Hamiltonian</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memanfaatkan sifat jarang matriks Hamiltonian fisis untuk menghemat memori komputasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan sifat jarang matriks Hamiltonian fisis untuk menghemat memori komputasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Representasi matriks renggang (Sparse Matrix) untuk Hamiltonian</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan konsep penyimpanan renggang.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengonversi Hamiltonian besar ke array padat (<em>dense</em>) terlebih dahulu sehingga langsung menyebabkan <em>out-of-memory</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar Hamiltonian fisika lokal (Ising, Heisenberg) hanya memiliki $O(n)$ elemen tak-nol per baris sehingga penyimpanan format CSR jauh lebih hemat dari matriks penuh $2^n \times 2^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah elemen matriks penuh $(2^n)^2$; 2. Hitung elemen tak-nol aktual ($O(n \cdot 2^n)$); 3. Terapkan perkalian matriks-vektor renggang (SpMV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Hamiltonian rantai Ising $n = 14$ qubit ($d = 2^{14} = 16.384$), bandingkan jumlah elemen matriks penuh $d^2$ dengan perkiraan elemen tak-nol rata-rata $15 \times d$! <em>Kunci singkat:</em> Matriks penuh: $\approx 2{,}68 \times 10^8$ elemen; matriks renggang: $\approx 2{,}46 \times 10^5$ elemen ($>1.000\times$ lebih hemat). <em>Latihan:</em> Berapa persentase kepadatan (density) matriks tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan konsep penyimpanan renggang tanpa menguraikan algoritma Lanczos.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Jaringan tensor (Tensor Networks) dan Matrix Product States (MPS)</em> utuh, parameter di sini diteruskan ke <em>Visualisasi data qubit: histogram, city plot, dan sphere Qiskit</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Mengonversi Hamiltonian besar ke array padat (<em>dense</em>) terlebih dahulu sehingga langsung menyebabkan <em>out-of-memory</em>.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi data qubit: histogram, city plot, dan sphere Qiskit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih diagram representasi yang tepat untuk memeriksa keadaan satu dan banyak qubit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih diagram representasi yang tepat untuk memeriksa keadaan satu dan banyak qubit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Visualisasi data qubit: histogram, city plot, dan sphere Qiskit</em>.</li><li>Pendalaman materi mengenai interpretasi visual hasil eksperimen.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyimpulkan suatu keadaan terbelit sebagai Bell $|\Phi^+\rangle$ hanya bermodal histogram $50/50$ di basis $Z$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bola Bloch cocok untuk $1$ qubit atau qubit terpisah; <em>city plot</em> memperlihatkan bagian riil/imajiner matriks densitas; histogram counts menampilkan distribusi probabilitas pengukuran basis $Z$ (tanpa informasi fase!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih diagram sesuai jumlah qubit dan kebutuhan fase; 2. Periksa normalisasi jumlah counts terhadap total shot; 3. Hindari membaca fase dari histogram basis tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah histogram pengukuran $2$-qubit pada $1.000$ shot menampilkan $502$ counts pada <code>00</code> dan $498$ counts pada <code>11</code>. Dapatkah Anda membedakan apakah keadaan tersebut $|\Phi^+\rangle$ atau $|\Phi^-\rangle$ hanya dari histogram ini? <em>Kunci singkat:</em> Tidak dapat dibedakan (keduanya memberi $50/50$ di basis $Z$; perlu pengukuran di basis $X \otimes X$!). <em>Latihan:</em> Hasil apa yang muncul saat $|\Phi^+\rangle$ vs $|\Phi^-\rangle$ diukur di basis $X \otimes X$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas interpretasi visual hasil eksperimen tanpa menyertakan kode plotting Python.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Representasi matriks renggang (Sparse Matrix) untuk Hamiltonian</em> dan mendasari keputusan pada <em>Pengukuran waktu relaksasi energi $T_1$ dengan kurva eksponensial</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 4 &amp; Bab 7</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu keadaan terbelit sebagai Bell $|\Phi^+\rangle$ hanya bermodal histogram $50/50$ di basis $Z$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Kualitas Qubit dan Benchmarking Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Verifikasi Kualitas Qubit dan Benchmarking Dasar melalui rangkaian materi: Pengukuran waktu relaksasi energi $T_1$ dengan kurva eksponensial, Eksperimen Ramsey ($T_2^*$) dan Hahn echo ($T_2$) untuk koherensi fase, Pengukuran kopling dan crosstalk antar-qubit tetangga, Fidelity keadaan awal (SPAM error: State Preparation and Measurement), Ringkasan lembar spesifikasi (datasheet) perangkat qubit modern.</p>

  <details>
  <summary><h3>A. Pengukuran waktu relaksasi energi $T_1$ dengan kurva eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengekstraksi parameter $T_1$ dari eksperimen eksitasi $\pi$-pulse dan penundaan variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstraksi parameter $T_1$ dari eksperimen eksitasi $\pi$-pulse dan penundaan variabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran waktu relaksasi energi $T_1$ dengan kurva eksponensial</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prosedur karakterisasi $T_1$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira waktu paruh populasi ($t_{1/2} = T_1 \ln 2$) sama persis dengan konstanta waktu $T_1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Qubit didorong ke $|1\rangle$ lalu dibiarkan meluruh selama waktu tunggu $t$; probabilitas terukur mengikuti $P_1(t) = A e^{-t/T_1} + B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan sapuan waktu tunda $t$; 2. Catat populasi $P_1(t)$; 3. Lakukan regresi eksponensial untuk mendapatkan $T_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu qubit memiliki $P_1(0) = 0{,}98$ dan setelah $t = 40\,\mu\text{s}$ turun menjadi $P_1 = 0{,}49$ (dengan $B = 0$). Estimasi nilai $T_1$ qubit tersebut! <em>Kunci singkat:</em> Karena populasi tepat berkurang separuh, $t = T_1 \ln 2 \implies T_1 = 40 / 0{,}693 \approx 57{,}7\,\mu\text{s}$. <em>Latihan:</em> Berapa $P_1$ tersisa pada waktu $t = 115{,}4\,\mu\text{s}$ ($2 T_1 \ln 2$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prosedur karakterisasi $T_1$ tanpa membahas fluktuasi TLS (two-level system) jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Visualisasi data qubit: histogram, city plot, dan sphere Qiskit</em>, uraian ini membuka jalan menuju <em>Eksperimen Ramsey ($T_2^*$) dan Hahn echo ($T_2$) untuk koherensi fase</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu paruh populasi ($t_{1/2} = T_1 \ln 2$) sama persis dengan konstanta waktu $T_1$.</p>

  </details>

  <details>
  <summary><h3>B. Eksperimen Ramsey ($T_2^*$) dan Hahn echo ($T_2$) untuk koherensi fase</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan dephasing lambat kuasi-statik dari dephasing tak-terbalik memakai pulsa gema $\pi$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dephasing lambat kuasi-statik dari dephasing tak-terbalik memakai pulsa gema $\pi$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Eksperimen Ramsey ($T_2^*$) dan Hahn echo ($T_2$) untuk koherensi fase</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada Ramsey dan Hahn echo.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melaporkan nilai $T_2^*$ dari eksperimen Ramsey sebagai waktu koherensi intrinsik maksimum qubit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan Ramsey ($\pi/2 - t - \pi/2$) mengukur $T_2^*$ yang sensitif terhadap drift frekuensi lambat, sedangkan Hahn echo ($\pi/2 - t/2 - \pi - t/2 - \pi/2$) membatalkan derau statik sehingga menghasilkan $T_2 \ge T_2^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan sapuan Ramsey dan ukur selubung osilasi; 2. Sisipkan satu pulsa $\pi$ di tengah untuk Hahn echo; 3. Bandingkan $T_2$ terhadap $T_2^*$ dan batas $2T_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah qubit menghasilkan $T_1 = 60\,\mu\text{s}$, $T_2^* = 25\,\mu\text{s}$, dan $T_2^{\mathrm{echo}} = 90\,\mu\text{s}$, hitung berapa kali lipat pulsa gema memperpanjang koherensi dan periksa apakah $T_2^{\mathrm{echo}} \le 2T_1$! <em>Kunci singkat:</em> Memperpanjang $90/25 = 3{,}6\times$; dan $90\,\mu\text{s} \le 120\,\mu\text{s}$ (memenuhi batas fisis). <em>Latihan:</em> Hitung waktu dephasing murni $T_\phi$ dari $T_1$ dan $T_2^{\mathrm{echo}}$ tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada Ramsey dan Hahn echo tanpa membahas urutan multi-pulsa CPMG atau XY8.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran waktu relaksasi energi $T_1$ dengan kurva eksponensial</em> dengan penerapan di <em>Pengukuran kopling dan crosstalk antar-qubit tetangga</em>. <em>Sumber:</em> Sakurai, J. J., &amp; Napolitano, J. (2020), <em>Modern Quantum Mechanics</em>, ed. 3, Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/modern-quantum-mechanics/DF43277E8AEDF83CC12EA62887C277DC">tautan penerbit</a>, Bab 5</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai $T_2^*$ dari eksperimen Ramsey sebagai waktu koherensi intrinsik maksimum qubit.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran kopling dan crosstalk antar-qubit tetangga</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mendeteksi interaksi parasitik $ZZ$ yang menggeser frekuensi satu qubit bergantung keadaan tetangganya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi interaksi parasitik $ZZ$ yang menggeser frekuensi satu qubit bergantung keadaan tetangganya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran kopling dan crosstalk antar-qubit tetangga</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan crosstalk statik $ZZ$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira qubit tetangga yang sedang menganggur (idle) tidak mungkin mengganggu qubit yang sedang berputar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crosstalk statik $ZZ$ ($\zeta_{ZZ} Z_1 Z_2$) menyebabkan frekuensi transisi qubit $1$ bergeser sebesar $\zeta_{ZZ}$ saat qubit $2$ berada di $|1\rangle$ dibanding $|0\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur frekuensi qubit $1$ dengan qubit $2$ di $|0\rangle$; 2. Ulangi dengan qubit $2$ di $|1\rangle$; 3. Hitung selisih $\zeta_{ZZ} = f_1^{(1)} - f_1^{(0)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika interaksi parasitik $ZZ$ bernilai $\zeta_{ZZ} = 1{,}0\text{ MHz}$, berapa lama waktu tunggu $t$ sebelum muncul pergeseran fase penuh yang tak diinginkan sebesar $\pi$ radian ($\Delta\phi = 2\pi \zeta_{ZZ} t = \pi$)? <em>Kunci singkat:</em> $t = 1 / (2 \times 10^6) = 500\text{ ns}$. <em>Latihan:</em> Hitung akumulasi galat fase $\Delta\phi$ setelah durasi gerbang $50\text{ ns}$ pada $\zeta_{ZZ} = 1{,}0\text{ MHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan crosstalk statik $ZZ$ tanpa membahas kompensasi pulsa aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Eksperimen Ramsey ($T_2^*$) dan Hahn echo ($T_2$) untuk koherensi fase</em> agar siap dipakai pada analisis <em>Fidelity keadaan awal (SPAM error: State Preparation and Measurement)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 7 &amp; Bab 8</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira qubit tetangga yang sedang menganggur (idle) tidak mungkin mengganggu qubit yang sedang berputar.</p>

  </details>

  <details>
  <summary><h3>D. Fidelity keadaan awal (SPAM error: State Preparation and Measurement)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memisahkan galat persiapan dan pembacaan dari galat gerbang sesungguhnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan galat persiapan dan pembacaan dari galat gerbang sesungguhnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fidelity keadaan awal (SPAM error: State Preparation and Measurement)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada definisi SPAM.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyalahkan gerbang satu-qubit ketika seluruh penurunan fidelitas berasal dari galat SPAM awal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat SPAM mencakup ketidaksempurnaan inisialisasi ke $|0\rangle$ (mis. populasi termal residual di $|1\rangle$) ditambah galat diskriminasi sinyal pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur probabilitas terbaca $|1\rangle$ setelah inisialisasi tanpa gerbang; 2. Lakukan eksperimen <em>randomized benchmarking</em> untuk memisahkan intercept SPAM; 3. Evaluasi perbaikan via reset aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah prosesor memiliki populasi termal residu $|1\rangle$ sebesar $2\%$ dan galat pembacaan $P(0|1) = 3\%, P(1|0) = 1\%$. Estimasi probabilitas total kesalahan ketika menyiapkan dan langsung membaca $|0\rangle$! <em>Kunci singkat:</em> $0{,}98(0{,}01) + 0{,}02(0{,}97) \approx 0{,}0292$ ($\approx 2{,}9\%$ galat). <em>Latihan:</em> Mengapa suhu kriogenik lebih rendah langsung menurunkan komponen kesalahan termal ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada definisi SPAM tanpa menurunkan analisis deret Clifford RB lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran kopling dan crosstalk antar-qubit tetangga</em> utuh, parameter di sini diteruskan ke <em>Ringkasan lembar spesifikasi (datasheet) perangkat qubit modern</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 7 &amp; Bab 8</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan gerbang satu-qubit ketika seluruh penurunan fidelitas berasal dari galat SPAM awal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan lembar spesifikasi (datasheet) perangkat qubit modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membaca dan mengevaluasi kesehatan cip kuantum dari kombinasi parameter fisik utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan mengevaluasi kesehatan cip kuantum dari kombinasi parameter fisik utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ringkasan lembar spesifikasi (datasheet) perangkat qubit modern</em>.</li><li>Pendalaman materi mengenai interpretasi spesifikasi tingkat pengguna.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan angka qubit terbaik (<em>champion qubit</em>) sebagai cerminan kualitas rata-rata seluruh cip.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Datasheet cip kuantum mencantumkan jumlah qubit, topologi konektivitas, median $T_1, T_2$, fidelitas $1$- dan $2$-qubit, fidelitas pembacaan, serta durasi gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa nilai median (bukan hanya qubit terbaik); 2. Hitung rasio $T_2 / t_{2q}$; 3. Evaluasi kesesuaian cip untuk target kedalaman sirkuit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu cip kuantum memiliki median $T_2 = 120\,\mu\text{s}$, durasi gerbang $2$-qubit $t_{2q} = 400\text{ ns}$, dan fidelitas gerbang $2$-qubit $F_{2q} = 0{,}992$. Hitung batas koherensi $T_2/t_{2q}$ dan batas fidelitas kedalaman $50\%$! <em>Kunci singkat:</em> Batas koherensi $300$ lapisan; batas fidelitas $\ln(0{,}5)/\ln(0{,}992) \approx 86$ gerbang (fidelitas gerbang menjadi pembatas utama!). <em>Latihan:</em> Parameter mana yang harus diperbaiki lebih dulu agar sirkuit kedalaman $200$ dapat berjalan andal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas interpretasi spesifikasi tingkat pengguna tanpa mengulas benchmark <em>Quantum Volume</em> penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Fidelity keadaan awal (SPAM error: State Preparation and Measurement)</em> dan mendasari keputusan pada <em>Peta utuh representasi informasi kuantum (Buku 08)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 7 &amp; Bab 8</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka qubit terbaik (<em>champion qubit</em>) sebagai cerminan kualitas rata-rata seluruh cip.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Studi Kasus Terpadu, dan Transisi ke Buku 09</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis, Studi Kasus Terpadu, dan Transisi ke Buku 09 melalui rangkaian materi: Peta utuh representasi informasi kuantum (Buku 08), Evaluasi terpadu 1: Diagnosa menyeluruh satu qubit dari data tomografi, Evaluasi terpadu 2: Analisis keterbelitan dua qubit dengan Schmidt dan PPT, Evaluasi terpadu 3: Memilih encoding dan estimasi sumber daya fisik, Penutup Buku 08 dan persiapan masuk ke Gerbang & Sirkuit (Buku 09), Lampiran lembar rumus cepat qubit, bola Bloch, metrik, dan kanal.</p>

  <details>
  <summary><h3>A. Peta utuh representasi informasi kuantum (Buku 08)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengintegrasikan seluruh alat representasi keadaan: ket, bola Bloch, matriks densitas, tensor, Schmidt, dan encoding.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan seluruh alat representasi keadaan: ket, bola Bloch, matriks densitas, tensor, Schmidt, dan encoding.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peta utuh representasi informasi kuantum (Buku 08)</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum benang merah Buku 08.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mempelajari gerbang kuantum sebagai rumus hafalan terpisah tanpa membayangkan aksinya di bola Bloch dan ruang Hilbert.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh operasi sirkuit kuantum di Buku 09 bekerja pada objek matematis yang telah dikuasai di Buku 08, mulai dari vektor satu qubit hingga keadaan terbelit dan stabilizer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kecocokan notasi Dirac dan matriks; 2. Hubungkan geometri Bloch dengan visualisasi rotasi gerbang; 3. Petakan peralihan ke gerbang uniter di Buku 09.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah parameter riil pada keadaan murni $3$-qubit ($2 \cdot 2^3 - 2$) dibandingkan jumlah parameter riil pada matriks densitas $3$-qubit ($2^{2\cdot 3} - 1$)! <em>Kunci singkat:</em> Keadaan murni: $14$ parameter riil; matriks densitas: $63$ parameter riil. <em>Latihan:</em> Hitung rasio ukuran parameter matriks densitas terhadap keadaan murni untuk $n = 3$ qubit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum benang merah Buku 08 tanpa mendahului pembuktian dekomposisi Solovay-Kitaev (Buku 09).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Ringkasan lembar spesifikasi (datasheet) perangkat qubit modern</em>, uraian ini membuka jalan menuju <em>Evaluasi terpadu 1: Diagnosa menyeluruh satu qubit dari data tomografi</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1–2 &amp; Bab 8–10</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari gerbang kuantum sebagai rumus hafalan terpisah tanpa membayangkan aksinya di bola Bloch dan ruang Hilbert.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi terpadu 1: Diagnosa menyeluruh satu qubit dari data tomografi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyelesaikan studi kasus lengkap vektor Bloch, nilai eigen, kemurnian, entropi, dan jarak jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan studi kasus lengkap vektor Bloch, nilai eigen, kemurnian, entropi, dan jarak jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 1: Diagnosa menyeluruh satu qubit dari data tomografi</em>.</li><li>Pendalaman materi mengenai bab 2–3 dalam satu soal hitung menyeluruh.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan diagonal $\rho$ sebagai fidelitas tanpa memeriksa apakah keadaan target memang $|0\rangle$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data eksperimen menghasilkan matriks densitas $\rho$ terukur yang harus dievaluasi sifat fisik, kemurnian, dan jaraknya terhadap keadaan target murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak $\vec{r}$ dan panjang $r$; 2. Hitung nilai eigen, kemurnian, dan entropi von Neumann; 3. Evaluasi fidelitas $F$ dan batas jarak jejak $D$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tomografi satu qubit memberi $\rho = \begin{pmatrix} 0{,}85 & 0{,}15 \\ 0{,}15 & 0{,}15 \end{pmatrix}$ terhadap target murni $|0\rangle$. Hitung kemurnian, fidelitas $F = \langle 0|\rho|0\rangle$, dan panjang vektor Bloch $r$! <em>Kunci singkat:</em> $r_x = 0{,}30$, $r_z = 0{,}70$, $r = \sqrt{0{,}09 + 0{,}49} \approx 0{,}762$; kemurnian $\frac{1}{2}(1+0{,}58) = 0{,}79$; fidelitas $F = 0{,}85$. <em>Latihan:</em> Hitung batas atas jarak jejak $D(\rho, |0\rangle)$ memakai ketaksamaan Fuchs-van de Graaf.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 2–3 dalam satu soal hitung menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta utuh representasi informasi kuantum (Buku 08)</em> dengan penerapan di <em>Evaluasi terpadu 2: Analisis keterbelitan dua qubit dengan Schmidt dan PPT</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1–2 &amp; Bab 8–10</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan diagonal $\rho$ sebagai fidelitas tanpa memeriksa apakah keadaan target memang $|0\rangle$.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 2: Analisis keterbelitan dua qubit dengan Schmidt dan PPT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguji keterbelitan keadaan murni maupun campuran dalam satu alur berurutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keterbelitan keadaan murni maupun campuran dalam satu alur berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 2: Analisis keterbelitan dua qubit dengan Schmidt dan PPT</em>.</li><li>Pendalaman materi mengenai bab 4, 5, dan 13 ke dalam satu rangkaian evaluasi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menerapkan dekomposisi Schmidt langsung pada matriks densitas campuran $\rho_{AB}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur diagnosis lengkap menggunakan determinan koefisien/Schmidt untuk keadaan murni, lalu beralih ke transpose parsial PPT dan negativitas untuk keadaan campuran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kemurnian $\mathrm{Tr}(\rho^2)$; 2. Jika murni, pakai Schmidt; 3. Jika campuran, hitung nilai eigen terkecil $\rho^{T_B}$ dan negativitas $\mathcal{N}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sumber menghasilkan keadaan Werner dengan parameter $p = 0{,}8$ (maka $\lambda_{min}^{T_B} = (1 - 3\cdot 0{,}8)/4 = -0{,}35$). Hitung fidelitas pasangan Bell $F_E = (3p+1)/4$, negativitas $\mathcal{N}$, dan fidelitas teleportasi $F_{tel} = (2F_E+1)/3$! <em>Kunci singkat:</em> $F_E = 0{,}85$; $\mathcal{N} = 0{,}35$; $F_{tel} = 0{,}90$ ($90\%$). <em>Latihan:</em> Hitung ulang ketiga nilai tersebut bila $p$ turun menjadi $0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 4, 5, dan 13 ke dalam satu rangkaian evaluasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi terpadu 1: Diagnosa menyeluruh satu qubit dari data tomografi</em> agar siap dipakai pada analisis <em>Evaluasi terpadu 3: Memilih encoding dan estimasi sumber daya fisik</em>. <em>Sumber:</em> Wilde, M. M. (2017), <em>Quantum Information Theory</em>, ed. 2, Cambridge University Press, <a href="https://www.cambridge.org/core/books/quantum-information-theory/247A740E156416531AA8CB97DFDAE438">tautan penerbit</a>, Bab 9 &amp; Bab 11</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan dekomposisi Schmidt langsung pada matriks densitas campuran $\rho_{AB}$.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi terpadu 3: Memilih encoding dan estimasi sumber daya fisik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung trade-off jumlah qubit, fidelitas pembacaan, dan memori simulasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung trade-off jumlah qubit, fidelitas pembacaan, dan memori simulasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 3: Memilih encoding dan estimasi sumber daya fisik</em>.</li><li>Pendalaman materi mengenai bab 6, 8, dan 16 untuk perencanaan eksperimen awal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa hanya menghitung ukuran memori vektor tanpa memperhitungkan biaya gerbang <em>state preparation</em> pada perangkat nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perancangan aplikasi nyata menuntut pemilihan encoding efisien (angle vs amplitude), pemeriksaan batas koherensi $T_2/t_g$, dan perhitungan RAM simulasi awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah fitur $M$ dan pilihan encoding; 2. Cek kedalaman gerbang terhadap fidelitas platform; 3. Hitung kebutuhan RAM <code>complex128</code> untuk validasi klasik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim memuat $M = 256$ fitur data memakai <em>amplitude encoding</em> ($n = 8$ qubit) dan menjalankan simulasi statevector $100$ kali dengan $N_{shot} = 2.500$ per uji. Hitung jumlah qubit dan memori RAM <code>complex128</code> yang terpakai! <em>Kunci singkat:</em> $n = \log_2 256 = 8$ qubit; memori vektor $= 256 \times 16 = 4.096\text{ byte}$ ($4\text{ KB}$, sangat ringan untuk diuji di laptop). <em>Latihan:</em> Hitung memori vektor bila data diperbesar menjadi $M = 2^{20}$ fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 6, 8, dan 16 untuk perencanaan eksperimen awal.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 2: Analisis keterbelitan dua qubit dengan Schmidt dan PPT</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 08 dan persiapan masuk ke Gerbang & Sirkuit (Buku 09)</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1–2 &amp; Bab 8–10</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung ukuran memori vektor tanpa memperhitungkan biaya gerbang <em>state preparation</em> pada perangkat nyata.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 08 dan persiapan masuk ke Gerbang & Sirkuit (Buku 09)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyimpulkan kompetensi representasi informasi kuantum dan menghubungkannya ke manipulasi uniter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kompetensi representasi informasi kuantum dan menghubungkannya ke manipulasi uniter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penutup Buku 08 dan persiapan masuk ke Gerbang & Sirkuit (Buku 09)</em>.</li><li>Pendalaman materi mengenai seluruh cakupan Buku 08 (<em>Qubit dan Representasi Informasi Kuantum</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap rotasi keadaan di bola Bloch selalu membutuhkan sudut sama persis dengan parameter argumen gerbang tanpa cek faktor $1/2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan penuh struktur keadaan qubit, matriks densitas, ukuran keterbelitan, dan kanal derau menjadi fondasi wajib sebelum merancang dan mengoptimasi sirkuit kuantum pada Buku 09.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mampu mengonversi antara notasi ket, vektor, dan bola Bloch; 2. Pahami metrik fidelitas dan batas koreksi galat dasar; 3. Lanjutkan ke Buku 09 (Gerbang Kuantum dan Sirkuit Kuantum).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek kesiapan akhir menuju Buku 09: jika sebuah qubit dimulai di $|0\rangle$ lalu diputar menjadi $|+\rangle$, berapa besar sudut rotasi polar $\theta$ pada bola Bloch yang dibutuhkan dari sumbu $+z$ ke sumbu $+x$? <em>Kunci singkat:</em> Sudut polar $\theta = \pi/2$ ($90^\circ$) di sekitar sumbu $y$ (yang kelak diwujudkan lewat gerbang $R_y(\pi/2)$ atau $H$ di Buku 09). <em>Latihan:</em> Berapa sudut rotasi dari $|+\rangle$ menuju $|+i\rangle$ pada bidang ekuator bola Bloch?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 08 (<em>Qubit dan Representasi Informasi Kuantum</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Evaluasi terpadu 3: Memilih encoding dan estimasi sumber daya fisik</em> dan mendasari keputusan pada <em>Lampiran lembar rumus cepat qubit, bola Bloch, metrik, dan kanal</em>. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1–2 &amp; Bab 8–10</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rotasi keadaan di bola Bloch selalu membutuhkan sudut sama persis dengan parameter argumen gerbang tanpa cek faktor $1/2$.</p>

  </details>

  <details>
  <summary><h3>F. Lampiran lembar rumus cepat qubit, bola Bloch, metrik, dan kanal</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan referensi satu halaman bagi seluruh definisi dan persamaan inti Buku 08.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan referensi satu halaman bagi seluruh definisi dan persamaan inti Buku 08.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lampiran lembar rumus cepat qubit, bola Bloch, metrik, dan kanal</em>.</li><li>Pendalaman materi mengenai lampiran ini merangkum rumus cepat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan rumus kemurnian satu qubit $(1+r^2)/2$ untuk qutrit ($d=3$) tanpa mengganti konstanta $1/d$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampiran merangkum pemetaan Bloch, kemurnian $(1+r^2)/2$, jarak jejak, fidelitas, ketaksamaan Fuchs-van de Graaf, kriteria PPT, concurrence, dan batas Hamming kuantum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan untuk verifikasi cepat saat mengerjakan soal sirkuit; 2. Cek konsistensi konvensi fidelitas kuadrat vs akar; 3. Rujuk buku teks utama untuk derivasi lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat tiga angka kunci Buku 08: hitung kemurnian qubit ber-$r = 0{,}8$, jarak jejak antara $|0\rangle$ dan $|1\rangle$, serta laju kode Steane $[[7,1,3]]$! <em>Kunci singkat:</em> Kemurnian $= 0{,}82$; jarak jejak $= 1{,}00$; laju kode $= 1/7 \approx 0{,}143$. <em>Latihan:</em> Hitung jumlah maksimum operator Kraus untuk kanal satu-qubit ($d^2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran ini merangkum rumus cepat tanpa menurunkan teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 08 dan persiapan masuk ke Gerbang & Sirkuit (Buku 09)</em> ke sintesis akhir. <em>Sumber:</em> Nielsen, M. A., &amp; Chuang, I. L. (2010), <em>Quantum Computation and Quantum Information</em>, 10th Anniversary ed., Cambridge University Press, <a href="https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE">tautan penerbit</a>, Bab 1–2 &amp; Bab 8–10</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus kemurnian satu qubit $(1+r^2)/2$ untuk qutrit ($d=3$) tanpa mengganti konstanta $1/d$.</p>

  </details>

</details>
