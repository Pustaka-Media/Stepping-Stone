<h1>Teleportasi Kuantum dan Entanglement Swapping</h1>

<h2>Daftar Bab Buku 13</h2>
<p><strong>Catatan:</strong> Buku ini menyajikan cetak biru terstruktur 18 bab (94 subbab) mengenai teleportasi kuantum dan <em>entanglement swapping</em>, mulai dari batas teorema tidak-mengklon, protokol Bennett et al. (1993), saluran Werner berderau, sumber foton terbelit, BSM optik linier, eksperimen Bouwmeester et al. (1997), teori Żukowski et al. (1993), eksperimen Pan et al. (1998), hingga arsitektur <em>nested quantum repeater</em> (Briegel et al., 1998), pemurnian keterbelitan (BBPSSW/DEJMPS), memori kuantum dan QFC, teleportasi satelit Micius 1400 km (Ren et al., 2017), teleportasi variabel-kontinu, <em>gate teleportation</em>, tumpukan protokol internet kuantum, serta tantangan terbuka menuju perangkat keras. Cakupan buku ini terpisah jelas dari Buku 08 (qubit), Buku 09 (gerbang), Buku 10 (Shor/Grover), Buku 11 (QEC), Buku 12 (kriptografi kuantum/QKD), Buku 14 (perangkat keras qubit), dan Buku 15 (fisika dekoreherensi).</p>

<details>
<summary><h2>Bab 1: Motivasi dan Paradoks Transfer Keadaan Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan mengapa pemindahan keadaan qubit tak diketahui tidak dapat dilakukan lewat pengukuran klasik serta memosisikan teleportasi sebagai protokol informasi kuantum dasar.</p>
  <details>
  <summary><h3>A. Batas Teorema Tidak-Mengklon terhadap Salinan Keadaan</h3></summary>
  <p><strong>Catatan:</strong> Membedah larangan penyalinan linier keadaan sembarang dan dampaknya terhadap transmisi kuantum klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara matematis mengapa keadaan $|\psi\rangle$ tak diketahui tidak dapat dikirim melalui penyalinan lokal maupun pengukuran tunggal.</p>
  <h4>Poin bahasan</h4><p>Prinsip linearitas evolusi uniter; teorema tidak-mengklon Wootters–Zurek; pemindahan (<em>transfer</em>) versus penyalinan (<em>cloning</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ dengan $|\alpha|^2 + |\beta|^2 = 1$; operator penyalin $U|\psi\rangle|0\rangle \ne |\psi\rangle|\psi\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua keadaan non-ortogonal $|\psi\rangle, |\phi\rangle$, sifat uniter menuntut $\langle\psi|\phi\rangle = \langle\psi|\phi\rangle^2$, yang hanya terpenuhi bila $\langle\psi|\phi\rangle \in \{0,1\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $|\psi\rangle = |0\rangle$ dan $|\phi\rangle = |+\rangle$, maka $\langle 0|+\rangle = 1/\sqrt{2} \approx 0{,}7071 \ne (\langle 0|+\rangle)^2 = 0{,}5$, membuktikan kontradiksi penyalinan sempurna. Latihan: hitung selisih $|\langle 0|\theta\rangle - \langle 0|\theta\rangle^2|$ untuk $\theta = \pi/3$ pada $|\theta\rangle = \cos(\theta/2)|0\rangle + \sin(\theta/2)|1\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak mengulang derivasi kode koreksi kesalahan kuantum (Buku 11) dan berfokus pada pemindahan keadaan antar-simpul.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan fondasi qubit (Buku 08) menuju protokol teleportasi Bennett et al. (1993) pada Bab 2. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Mengira teleportasi kuantum memindahkan materi fisik atau menciptakan salinan kedua qubit di lokasi Bob.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Teleportasi, Komunikasi Klasik, dan Superdense Coding</h3></summary>
  <p><strong>Catatan:</strong> Memilah sumber daya ebit dan bit klasik yang dipertukarkan dalam tiga protokol komunikasi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio biaya sumber daya (<em>ebit</em> dan <em>cbit</em>) antara teleportasi kuantum dan <em>superdense coding</em>.</p>
  <h4>Poin bahasan</h4><p>Dualisme sumber daya Bennett; 1 ebit + 2 cbit $\to$ 1 qubit; 1 ebit + 1 qubit $\to$ 2 cbit.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kalkulus sumber daya: $[q \to q]$ (saluran qubit), $[c \to c]$ (saluran bit klasik), $[qq]$ (pasangan Bell terbagi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum pertukaran: $[qq] + 2[c \to c] \ge [q \to q]$ (teleportasi) dan $[qq] + [q \to q] \ge 2[c \to c]$ (<em>superdense coding</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memindahkan register $n = 10$ qubit sembarang melalui teleportasi, Alice dan Bob membutuhkan minimal $10$ pasangan Bell dan $20$ bit klasik; sebaliknya untuk mengirim $10$ bit klasik via <em>superdense coding</em> cukup $5$ pasangan Bell dan $5$ qubit fisik. Latihan: tentukan jumlah ebit dan cbit untuk memindahkan keadaan GHZ 3-qubit.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini mengasumsikan saluran klasik bebas galat dan pasangan Bell maksimal ideal tanpa derau.</p>
  <h4>Keterkaitan</h4><p>Menyediakan peta sumber daya sebelum aljabar Bell diuraikan pada Bab 2. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus biaya sehingga menyatakan teleportasi hanya membutuhkan 1 bit klasik untuk 1 qubit.</p>
  </details>
  <details>
  <summary><h3>C. Fidelitas Estimasi Klasik versus Batas Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas atas fidelitas maksimum bila Alice hanya mengukur qubitnya dan mengirim hasil klasik ke Bob.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ambang fidelitas klasik $F_{\text{cl}} = 2/3$ sebagai bukti keberhasilan eksperimen teleportasi qubit.</p>
  <h4>Poin bahasan</h4><p>Fidelitas rata-rata keadaan murni; strategi <em>measure-and-prepare</em> (M&P); ambang keunggulan kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk keadaan qubit tunggal acak seragam pada bola Bloch, batas klasik maksimum adalah $F_{\text{cl}} = \frac{2}{d+1} = \frac{2}{3}$ untuk $d=2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran proyektif acak memberikan hasil $F = \int |\langle\psi|\phi_{\text{est}}\rangle|^2 d\psi = 2/3 \approx 0{,}6667$ bila Bob menyiapkan kembali keadaan sesuai hasil pengukuran terbaik Alice.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika eksperimen melaporkan fidelitas rata-rata $F = 0{,}78 \pm 0{,}02$, maka keunggulan terhadap batas klasik $2/3$ mencapai $(0{,}78 - 0{,}6667)/0{,}02 \approx 5{,}67\sigma$, sehingga jelas bukan hasil strategi M&P klasik. Latihan: hitung batas klasik $F_{\text{cl}} = 2/(d+1)$ untuk sebuah qutrit ($d=3$).</p>
  <h4>Batas Cakupan</h4><p>Batas $2/3$ hanya berlaku untuk distribusi Haar seragam di bola Bloch; untuk himpunan terbatas (mis. 4 keadaan BB84) batas klasiknya berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur langsung evaluasi seluruh eksperimen teleportasi pada Bab 6 dan Bab 14. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim teleportasi kuantum berhasil hanya karena fidelitas di atas $50\%$.</p>
  </details>
  <details>
  <summary><h3>D. Konsistensi Kausalitas dan Larangan Sinyal Superluminal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kanal komunikasi klasik dua bit mutlak menjaga prinsip relativitas khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa matriks densitas tereduksi di sisi Bob tidak bergantung pada keadaan $|\psi\rangle$ sebelum bit klasik diterima.</p>
  <h4>Poin bahasan</h4><p>Prinsip <em>no-signaling</em>; matriks densitas tereduksi $\rho_B = \text{Tr}_{1,2}(\rho_{12B})$; rata-rata empat hasil Bell.</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_B = \frac{1}{4}\sum_{k=0}^3 U_k |\psi\rangle\langle\psi| U_k^\dagger = \frac{1}{2} I_2$ untuk sebarang $|\psi\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa informasi dua bit klasik yang menentukan koreksi $U_k \in \{I, X, Z, XZ\}$, Bob hanya memperoleh campuran maksimal acak yang tak memuat informasi $\alpha$ maupun $\beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $|\psi\rangle = |0\rangle$, rata-rata $\frac{1}{4}(|0\rangle\langle 0| + |1\rangle\langle 1| + |0\rangle\langle 0| + |1\rangle\langle 1|) = \frac{1}{2}I_2$; hasil identik muncul untuk $|\psi\rangle = |+\rangle$, sehingga Bob tidak bisa membedakannya sebelum sinyal klasik tiba pada laju $\le c$. Latihan: verifikasi identitas tersebut secara eksplisit untuk $|\psi\rangle = |i\rangle = (|0\rangle + i|1\rangle)/\sqrt{2}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini tidak membahas teori gravitasi kuantum atau interpretasi filosofis non-lokalitas di luar formalisme standar.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi fisika sebelum derivasi protokol di Bab 2. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan informasi keadaan kuantum berpindah melebihi kecepatan cahaya karena keruntuhan pasangan Bell bersifat seketika.</p>
  </details>
  <details>
  <summary><h3>E. Kedudukan Teleportasi dalam Rumpun Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 13 terhadap buku tetangga mengenai QKD, koreksi kesalahan, dan perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi prasyarat matematis serta luaran arsitektural buku bagi kajian <em>quantum internet</em>.</p>
  <h4>Poin bahasan</h4><p>Peta rumpun: Buku 08–10 (dasar/algoritma), Buku 11 (QEC), Buku 12 (QKD), Buku 13 (teleportasi/repeater), Buku 14–15 (hardware/noise).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan keterkaitan: teleportasi menjadi primitif untuk <em>measurement-based quantum computing</em>, <em>gate teleportation</em>, dan <em>quantum repeater</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam arsitektur jaringan masa depan, satu segmen <em>quantum repeater</em> memadukan distribusi Bell, <em>entanglement swapping</em>, dan <em>purification</em> untuk memperpanjang jangkauan komunikasi melampaui batas eksponensial serat optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serat $0{,}2\,\text{dB/km}$, rugi $1000\,\text{km}$ mencapai $200\,\text{dB}$ ($\eta = 10^{-20}$); teleportasi melalui rantai repeater membagi jarak menjadi $N = 10$ segmen masing-masing $100\,\text{km}$ ($20\,\text{dB}$ per segmen). Latihan: hitung rugi per segmen jika jarak $800\,\text{km}$ dibagi menjadi $16$ segmen sama panjang.</p>
  <h4>Batas Cakupan</h4><p>Buku 13 tidak membahas detail pembuatan kriostat SNSPD atau protokol komersialisasi QKD yang telah diulas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung menuju formalisme protokol Bennett et al. (1993) di Bab 2. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan teleportasi keadaan qubit tunggal dengan distribusi kunci rahasia <em>trusted-node</em> pada QKD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Protokol Teleportasi Bennett et al. (1993) untuk Satu Qubit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara lengkap ekspansi basis Bell, sirkuit kuantum teleportasi, operasi koreksi Pauli, serta generalisasi untuk keadaan campuran dan terbelit.</p>
  <details>
  <summary><h3>A. Ekspansi Aljabar Keadaan Tiga-Qubit dalam Basis Bell</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan keadaan gabungan qubit masukan dan pasangan EPR ke dalam superposisi empat keadaan Bell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan koefisien masing-masing dari empat suku basis Bell beserta operator koreksi yang bersesuaian.</p>
  <h4>Poin bahasan</h4><p>Basis Bell: $|\Phi^\pm\rangle = \frac{|00\rangle \pm |11\rangle}{\sqrt{2}}$, $|\Psi^\pm\rangle = \frac{|01\rangle \pm |10\rangle}{\sqrt{2}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\psi\rangle_1 |\Phi^+\rangle_{23} = \frac{1}{2}\big[|\Phi^+\rangle_{12}|\psi\rangle_3 + |\Phi^-\rangle_{12} Z|\psi\rangle_3 + |\Psi^+\rangle_{12} X|\psi\rangle_3 + |\Psi^-\rangle_{12} XZ|\psi\rangle_3\big]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $|00\rangle = \frac{|\Phi^+\rangle + |\Phi^-\rangle}{\sqrt{2}}$ dan $|10\rangle = \frac{|\Psi^+\rangle + |\Psi^-\rangle}{\sqrt{2}}$ ke dalam ekspansi $\alpha|0\rangle_1|\Phi^+\rangle_{23} + \beta|1\rangle_1|\Phi^+\rangle_{23}$ lalu kumpulkan suku menurut basis Bell $(1,2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $|\psi\rangle = 0{,}6|0\rangle + 0{,}8|1\rangle$, bila Alice mengukur $|\Psi^+\rangle_{12}$ (probabilitas $1/4 = 0{,}25$), keadaan qubit Bob menjadi $0{,}6|1\rangle + 0{,}8|0\rangle$, yang kembali tepat ke $|\psi\rangle$ setelah gerbang $X$. Latihan: tentukan keadaan qubit Bob sebelum koreksi jika hasil BSM adalah $|\Psi^-\rangle_{12}$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini mengasumsikan sumber EPR menghasilkan $|\Phi^+\rangle_{23}$ murni; kasus keadaan Werner berderau dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sirkuit gerbang kuantum pada Subbab 2B. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa tanda minus pada suku $|\Psi^-\rangle$ memerlukan koreksi gabungan $XZ$ (bukan hanya $X$ atau $Z$).</p>
  </details>
  <details>
  <summary><h3>B. Sirkuit Kuantum Teleportasi dan Dekomposisi BSM</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan gerbang CNOT, Hadamard, pengukuran komputasional, serta koreksi Pauli terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesetaraan antara pengukuran basis Bell (BSM) dengan gerbang $\text{CNOT}_{1\to 2}$ diikuti $H_1$ dan pengukuran basis $Z$.</p>
  <h4>Poin bahasan</h4><p>Gerbang $\text{CNOT}$, Hadamard $H$, pengukuran $M_1, M_2 \in \{0,1\}$, koreksi $X^{M_2} Z^{M_1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan basis: $|\Phi^+\rangle \mapsto |00\rangle$, $|\Phi^-\rangle \mapsto |10\rangle$, $|\Psi^+\rangle \mapsto |01\rangle$, $|\Psi^-\rangle \mapsto |11\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alice menjalankan $\text{CNOT}_{1\to 2}$, menerapkan $H_1$, mengukur $(m_1, m_2)$, mengirim dua bit tersebut ke Bob yang menerapkan $Z^{m_1}$ lalu $X^{m_2}$ pada qubit 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $(m_1, m_2) = (1, 1)$, Bob menerapkan $X Z = -iY$ pada $-iY|\psi\rangle$ (hingga fase global) dan memperoleh kembali $|\psi\rangle$ dengan fidelitas tepat $1{,}000$. Latihan: telusuri hasil sirkuit pada $|\psi\rangle = |-\rangle$ ketika $(m_1, m_2) = (1, 0)$.</p>
  <h4>Batas Cakupan</h4><p>Pada perangkat optik linier, BSM deterministik penuh 100% tidak mungkin dilakukan (dibahas di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori gerbang (Buku 09) dengan eksperimen teleportasi. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan urutan koreksi terbalik ($Z$ setelah $X$) yang memunculkan fase global tak berbahaya tetapi bisa salah pada kontrol terprogram.</p>
  </details>
  <details>
  <summary><h3>C. Teleportasi Qubit yang Terbelit dengan Sistem Referensi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa teleportasi memelihara keterbelitan antara qubit yang dipindahkan dan sistem luar (ancilla $R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan preservasi keadaan gabungan $|\chi\rangle_{R1}$ menjadi $|\chi\rangle_{R3}$ tanpa Alice maupun Bob mengetahui sistem $R$.</p>
  <h4>Poin bahasan</h4><p>Linearitas operator teleportasi $\mathcal{T}(\rho) = \rho$; fidelitas keterbelitan (<em>entanglement fidelity</em>) $F_e$.</p>
  <h4>Definisi &amp; notasi</h4><p>$(\mathbb{I}_R \otimes \mathcal{T})(|\chi\rangle_{R1}\langle\chi|) = |\chi\rangle_{R3}\langle\chi|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menulis $|\chi\rangle_{R1} = \sum_i c_i |i\rangle_R |\psi_i\rangle_1$, proses teleportasi bekerja linier pada tiap komponen sehingga korelasi kuantum dengan $R$ berpindah utuh ke qubit 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $|\chi\rangle_{R1} = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)_{R1}$, pasca teleportasi qubit 1 ke 3 diperoleh keadaan Bell utuh $\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)_{R3}$—prinsip langsung di balik <em>entanglement swapping</em>. Latihan: buktikan preservasi yang sama untuk $|\chi\rangle_{R1} = \sqrt{0{,}2}|00\rangle + \sqrt{0{,}8}|11\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi mengasumsikan operasi lokal dan saluran klasik bebas keterlambatan dekoreherensi pada qubit $R$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan teoretis paling langsung menuju <em>entanglement swapping</em> di Bab 7. Rujukan: Żukowski et al. (1993), Phys. Rev. Lett. 71, 4287, doi:10.1103/PhysRevLett.71.4287.</p>
  <h4>Kesalahan umum</h4><p>Mengira teleportasi hanya sah untuk keadaan murni terpisah dan gagal memindahkan salah satu anggota pasangan terbelit.</p>
  </details>
  <details>
  <summary><h3>D. Teleportasi dengan Saluran Bell Berbeda ($|\Psi^-\rangle, |\Phi^-\rangle, |\Psi^+\rangle$)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan tabel pengkodean dua bit klasik apabila sumber EPR menghasilkan keadaan Bell selain $|\Phi^+\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel koreksi Pauli lengkap untuk keempat kemungkinan saluran EPR standar.</p>
  <h4>Poin bahasan</h4><p>Koreksi lokal $U_k = U_{\text{out}} U_{\text{chan}}^\dagger$; simetri grup Pauli.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika saluran awal adalah $(I \otimes V)|\Phi^+\rangle$, maka koreksi Bob berubah menjadi $V U_k^\dagger$ atau padanan Pauli yang setara hingga fase global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misal untuk sumber singlet $|\Psi^-\rangle_{23} = (I \otimes XZ)|\Phi^+\rangle_{23}$, hasil pengukuran $|\Psi^-\rangle_{12}$ tidak membutuhkan koreksi ($I$), sedangkan hasil $|\Phi^+\rangle_{12}$ memerlukan koreksi $XZ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam eksperimen fotonik SPDC tipe-II yang lazim menghasilkan singlet $|\Psi^-\rangle$, hasil BSM $|\Psi^-\rangle$ memberikan langsung keadaan masukan asli tanpa perlu memutar pelat gelombang Bob. Latihan: susun keempat pasangan (hasil BSM $\to$ koreksi Bob) untuk saluran awal $|\Phi^-\rangle_{23}$.</p>
  <h4>Batas Cakupan</h4><p>Perubahan jenis saluran EPR hanya memengaruhi tabel koreksi klasik dan tidak mengubah laju sukses maupun fidelitas teoretis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar ideal Bab 2 dengan eksperimen singlet Bouwmeester et al. (1997) di Bab 6. Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel koreksi $|\Phi^+\rangle$ pada eksperimen yang memakai sumber singlet $|\Psi^-\rangle$.</p>
  </details>
  <details>
  <summary><h3>E. Generalisasi Teleportasi untuk Sistem Qudit Dimensi $d$</h3></summary>
  <p><strong>Catatan:</strong> Memperluas protokol teleportasi dari qubit ($d=2$) ke sistem $d$-tingkat menggunakan operator Weyl–Heisenberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan sumber daya bit klasik ($2\log_2 d$) dan dimensi basis Bell umum ($d^2$).</p>
  <h4>Poin bahasan</h4><p>Keadaan Bell tergeneralisasi $|\Phi_{m,n}\rangle = \frac{1}{\sqrt{d}}\sum_{j=0}^{d-1} e^{2\pi i jm/d}|j, j\oplus n\rangle$; operator $X_d, Z_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya sumber daya untuk qudit: 1 pasangan terbelit maksimal dimensi $d$ + $2\log_2 d$ bit klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Operator koreksi Bob berupa $X_d^n Z_d^m$ untuk memulihkan sembarang vektor $|\psi\rangle = \sum_{j=0}^{d-1} \alpha_j |j\rangle$ setelah hasil BSM $(m,n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah qutrit ($d=3$), basis Bell terdiri atas $d^2 = 9$ keadaan ortogonal dan pengiriman hasil pengukuran memerlukan $\log_2 9 \approx 3{,}17\,\text{bit}$ klasik (2 trit klasik). Latihan: hitung jumlah keadaan Bell dan bit klasik minimal untuk memindahkan satu qudit dengan $d=4$.</p>
  <h4>Batas Cakupan</h4><p>BSM optik linier pada qudit dimensi tinggi memiliki batas sukses dan kompleksitas interferensi yang meningkat tajam.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi teleportasi variabel-kontinu (dimensi tak hingga) pada Bab 15. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi dimensi $d$ tetap berupa empat gerbang Pauli qubit standar.</p>
  </details>
  <details>
  <summary><h3>F. Simulasi Numerik dan Verifikasi Matriks Densitas Teleportasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah verifikasi protokol teleportasi satu qubit menggunakan aljabar matriks Python atau NumPy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur simulasi numerik untuk memeriksa fidelitas keluaran terhadap seluruh empat hasil BSM.</p>
  <h4>Poin bahasan</h4><p>Representasi vektor keadaan 8-komponen ($2^3$); proyektor Bell; <em>partial trace</em> dan operator Pauli.</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_{\text{out}}^{(k)} = \frac{U_k \,\text{Tr}_{12}[(P_k \otimes I_3)\rho_{123}(P_k \otimes I_3)] U_k^\dagger}{p_k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sembarang $|\psi\rangle$ ternormalisasi, keempat proyeksi harus memberi $p_k = 0{,}25$ dan fidelitas tepat $F_k = \langle\psi|\rho_{\text{out}}^{(k)}|\psi\rangle = 1{,}0000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $|\psi\rangle = \cos(\pi/6)|0\rangle + \sin(\pi/6)|1\rangle$, uji numerik 1000 keadaan acak Haar membuktikan rata-rata fidelitas $1{,}0000 \pm 10^{-15}$ (batas presisi floating point). Latihan: tuliskan ekspresi vektor 4-komponen proyektor $P_{\Psi^-}$ pada basis komputasional $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi keadaan murni belum memasukkan derau kanal maupun efisiensi detektor.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi aljabar Bab 2 sebelum menambahkan derau Werner di Bab 3. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan normalisasi pasca-proyeksi sehingga matriks densitas hasil memiliki trace $0{,}25$ alih-alih $1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teleportasi dengan Saluran Terbelit Berderau dan Keadaan Werner</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan penurunan fidelitas teleportasi akibat dekoreherensi saluran EPR menggunakan representasi keadaan Werner serta mengaitkannya dengan kanal depolarisasi.</p>
  <details>
  <summary><h3>A. Representasi Keadaan Werner dan Ambang Keterbelitan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keluarga keadaan campuran isotropik yang paling sering dipakai memodelkan derau distribusi EPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter visibilitas $p$ minimum agar keadaan Werner masih terbelit secara kuantum.</p>
  <h4>Poin bahasan</h4><p>Keadaan Werner $\rho_W(p) = p|\Psi^-\rangle\langle\Psi^-| + \frac{1-p}{4} I_4$; kriteria PPT Peres–Horodecki.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen transposisi parsial $\rho_W^{T_B}$ adalah $\frac{1-3p}{4}$ (tunggal) dan $\frac{1+p}{4}$ (lipat tiga), sehingga terbelit jika dan hanya jika $p > 1/3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah $\rho_W(p)$ bersifat <em>separable</em>, cukup periksa apakah nilai eigen minimum $\rho_W^{T_B}$ bernilai negatif ($1 - 3p < 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p = 0{,}8$, nilai eigen minimum adalah $(1 - 2{,}4)/4 = -0{,}35 < 0$ (terbelit kuat). Pada $p = 0{,}3$, nilai eigen minimum adalah $+0{,}025 > 0$ (<em>separable</em>). Latihan: hitung fidelitas singlet $F_W = \langle\Psi^-|\rho_W(p)|\Psi^-\rangle = (3p+1)/4$ pada ambang $p = 1/3$.</p>
  <h4>Batas Cakupan</h4><p>Model Werner mengasumsikan derau isotropik penuh; derau asimetris seperti kehilangan amplitudo membutuhkan model matriks densitas umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi perhitungan fidelitas teleportasi berderau pada Subbab 3B. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap keadaan Werner dengan $p > 0$ memiliki keterbelitan berguna untuk teleportasi kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Fidelitas Teleportasi terhadap Fidelitas Saluran</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksplisit yang mengaitkan fidelitas saluran Bell $F_W$ dengan fidelitas rata-rata teleportasi $F_{\text{tel}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa teleportasi melampaui batas klasik $2/3$ tepat ketika $F_W > 1/2$ ($p > 1/3$).</p>
  <h4>Poin bahasan</h4><p>Fidelitas saluran $F_W = \langle\Phi^+|\rho_{23}|\Phi^+\rangle$; fidelitas rata-rata teleportasi $F_{\text{tel}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{tel}} = \frac{2 F_W + 1}{3} = \frac{p + 1}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $F_W = (3p+1)/4$ ke rumus Horodecki $F_{\text{tel}} = (2F_W + 1)/3$ menghasilkan $(p+1)/2$, yang linier terhadap parameter visibilitas $p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saluran menghasilkan $F_W = 0{,}85$, maka $F_{\text{tel}} = (1{,}70 + 1)/3 = 0{,}90$. Bila $F_W = 0{,}50$, maka $F_{\text{tel}} = 2/3 \approx 0{,}6667$ (tepat di batas klasik). Latihan: berapa nilai $F_W$ minimum agar fidelitas teleportasi mencapai $F_{\text{tel}} = 0{,}95$?</p>
  <h4>Batas Cakupan</h4><p>Rumus $(2F_W + 1)/3$ berlaku untuk operasi teleportasi standar berbasis depolarisasi/twirling Pauli tanpa strategi pemurnian lokal.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menghitung degradasi fidelitas pada rantai <em>entanglement swapping</em> Bab 8. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fidelitas teleportasi $F_{\text{tel}}$ langsung dengan fidelitas saluran $F_W$.</p>
  </details>
  <details>
  <summary><h3>C. Teleportasi sebagai Kanal Kuantum Depolarisasi</h3></summary>
  <p><strong>Catatan:</strong> Memandang protokol teleportasi dengan saluran Werner sebagai saluran depolarisasi efektif satu-qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter depolarisasi serta kapasitas kuantum efektif saluran teleportasi berderau.</p>
  <h4>Poin bahasan</h4><p>Kanal depolarisasi $\mathcal{E}_p(\rho) = p\rho + \frac{1-p}{2} I_2$; <em>process fidelity</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk saluran Werner $\rho_W(p)$, peta efektif teleportasi adalah $\mathcal{T}(\rho) = p\rho + (1-p)\frac{I_2}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap penggunaan teleportasi berderau mengurangi panjang vektor Bloch $\vec{r} \mapsto p\vec{r}$ secara isotropik menuju pusat bola Bloch.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p = 0{,}9$ dan keadaan di-teleportasi berturut-turut melalui $3$ lompatan simpul, vektor Bloch menyusut menjadi $p^3 = 0{,}729$, menghasilkan $F_{\text{tel}} = (0{,}729 + 1)/2 = 0{,}8645$. Latihan: setelah berapa lompatan dengan $p = 0{,}8$ fidelitas jatuh di bawah batas klasik $2/3$?</p>
  <h4>Batas Cakupan</h4><p>Penurunan $p^k$ eksponensial ini memotivasi perlunya <em>entanglement purification</em> sebelum melompat jarak jauh (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika derau (Buku 15) dengan degradasi jaringan repeater (Bab 10–12). Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan teleportasi berantai bertambah secara aditif ($p \to p - k\epsilon$) alih-alih multiplikatif ($p^k$).</p>
  </details>
  <details>
  <summary><h3>D. Dampak Kesalahan Pengukuran Bell dan Operasi Koreksi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sumber galat dari saluran EPR terhadap ketidaksempurnaan BSM Alice dan gerbang koreksi Bob.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan sumber galat dari saluran EPR terhadap ketidaksempurnaan BSM Alice dan gerbang koreksi Bob.</p>
  <h4>Poin bahasan</h4><p>Memodelkan fidelitas gabungan apabila ketiga tahap memiliki efisiensi keandalan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat BSM $\epsilon_{\text{BSM}}$; galat gerbang koreksi $\epsilon_U$; <em>twirling</em> galat lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada model depolarisasi independen, visibilitas total adalah $p_{\text{tot}} = p_{\text{ch}} \cdot p_{\text{BSM}} \cdot p_U$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $p_{\text{ch}} = 0{,}92$, $p_{\text{BSM}} = 0{,}95$, dan $p_U = 0{,}98$, maka $p_{\text{tot}} = 0{,}8565$, sehingga $F_{\text{tel}} = (1 + 0{,}8565)/2 = 0{,}9283$. Latihan: hitung $p_{\text{tot}}$ jika galat BSM memburuk menjadi $\epsilon_{\text{BSM}} = 0{,}15$ ($p_{\text{BSM}} = 0{,}85$).</p>
  <h4>Batas Cakupan</h4><p>Ketidaksamaan efisiensi detektor pada BSM juga memicu bias pascaseleksi yang harus dicatat terpisah dari fidelitas.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam anggaran kesalahan repeater Briegel et al. (1998) pada Bab 12. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan saluran optik atas seluruh penurunan fidelitas tanpa memeriksa kalibrasi gerbang koreksi Pauli Bob.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Waktu Tunggu Komunikasi Klasik dan Dekoreherensi Memori</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penyusutan fidelitas akibat waktu tempuh cahaya klasik $t_c = L/c$ selama qubit Bob menunggu di memori kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyusutan fidelitas akibat waktu tempuh cahaya klasik $t_c = L/c$ selama qubit Bob menunggu di memori kuantum.</p>
  <h4>Poin bahasan</h4><p>Menentukan waktu koherensi $T_2$ minimum memori agar teleportasi jarak jauh tetap melampaui ambang klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunda klasik $t_c = L/v_g$ (serat $v_g \approx 2\times 10^8\,\text{m/s}$); waktu dephasing $T_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk derau <em>dephasing</em> murni, elemen off-diagonal meluruh seperti $e^{-t_c/T_2}$, menurunkan fidelitas keadaan ekuatorial menjadi $F_{\text{eq}} = \frac{1 + e^{-t_c/T_2}}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak serat $L = 100\,\text{km}$, waktu tunda satu arah adalah $t_c = 10^5 / (2\times 10^8) = 0{,}5\,\text{ms}$. Bila $T_2 = 1\,\text{ms}$, maka $e^{-0{,}5} \approx 0{,}6065$, sehingga $F_{\text{eq}} = 0{,}8033$. Latihan: hitung $t_c$ dan $F_{\text{eq}}$ pada $L = 200\,\text{km}$ untuk $T_2 = 1\,\text{ms}$.</p>
  <h4>Batas Cakupan</h4><p>Operasi <em>feed-forward</em> jarak jauh menuntut memori kuantum berwaktu simpan milidetik hingga detik (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjembatani model derau Bab 3 ke kebutuhan perangkat keras memori kuantum Bab 13. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jeda klasik $t_c$ saat mengklaim fidelitas eksperimen meja optik sepanjang $2\,\text{m}$ berlaku sama pada jarak $100\,\text{km}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sumber Pasangan Foton Terbelit dan Pembuatan Keadaan Bell</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode fisik menghasilkan pasangan foton terbelit berkualitas tinggi menggunakan SPDC, titik kuantum, serta metrik verifikasi kemurniannya.</p>
  <details>
  <summary><h3>A. Konversi Parametrik Spontan (SPDC) Tipe-I dan Tipe-II</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konservasi energi dan momentum pada kristal nonlinier $\chi^{(2)}$ untuk menghasilkan pasangan foton <em>signal–idler</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konservasi energi dan momentum pada kristal nonlinier $\chi^{(2)}$ untuk menghasilkan pasangan foton <em>signal–idler</em>.</p>
  <h4>Poin bahasan</h4><p>Membedakan mekanisme pembentukan polarisasi terbelit pada kristal Tipe-II dan konfigurasi <em>Sagnac</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kristal BBO/PPKTP; syarat <em>phase matching</em> $\omega_p = \omega_s + \omega_i$ dan $\vec{k}_p = \vec{k}_s + \vec{k}_i$; interferensi <em>crossover</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada SPDC Tipe-II, irisan dua kerucut polarisasi ortogonal menghasilkan langsung $|\Psi^-\rangle = \frac{1}{\sqrt{2}}(|H\rangle_s|V\rangle_i - |V\rangle_s|H\rangle_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laser pompa memiliki panjang gelombang $\lambda_p = 405\,\text{nm}$, pemecahan terdegenerasi menghasilkan dua foton identik pada $\lambda_s = \lambda_i = 810\,\text{nm}$ ($E_s = E_i = E_p/2$). Latihan: hitung panjang gelombang pompa yang diperlukan untuk menghasilkan pasangan foton terdegenerasi di pita telekomunikasi $1550\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>SPDC bersifat probabilistik (statistik termal/Poisson), sehingga memicu masalah emisi ganda bila daya pompa terlalu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sumber foton nyata untuk eksperimen teleportasi (Bab 6) dan <em>swapping</em> (Bab 9). Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap pulsa laser pompa di kristal SPDC selalu menghasilkan tepat satu pasangan foton.</p>
  </details>
  <details>
  <summary><h3>B. Kontaminasi Emisi Multipair pada SPDC Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi trade-off antara kecerahan sumber pasangan foton dan penurunan visibilitas akibat emisi dua-pasang simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung trade-off antara kecerahan sumber pasangan foton dan penurunan visibilitas akibat emisi dua-pasang simultan.</p>
  <h4>Poin bahasan</h4><p>Menentukan probabilitas emisi per pulsa $p_1$ agar rasio <em>multipair</em> tidak merusak fidelitas <em>entanglement swapping</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter generasi rata-rata $\bar{n}$ (atau $p_{\text{pair}}$); probabilitas <em>double-pair</em> $\sim p_{\text{pair}}^2$; visibilitas dua-sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sumber SPDC bermode tunggal (statistik termal), $P(k) = \frac{\bar{n}^k}{(1+\bar{n})^{k+1}}$, sehingga rasio $P(2)/P(1) = \frac{\bar{n}}{1+\bar{n}} \approx \bar{n}$ untuk $\bar{n} \ll 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\bar{n} = 0{,}01$, $P(1) \approx 0{,}0098$ dan $P(2) \approx 9{,}7\times 10^{-5}$ (rasio kontaminasi $1\%$). Jika $\bar{n}$ dinaikkan ke $0{,}1$, rasio kontaminasi melonjak ke $9{,}1\%$, menurunkan drastis visibilitas koinsidensi empat-foton. Latihan: hitung rasio $P(2)/P(1)$ untuk $\bar{n} = 0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Masalah <em>multipair</em> ini sangat membatasi laju eksperimen <em>swapping</em> 4-foton tanpa sumber deterministik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan eksperimen Pan et al. (1998) pada Bab 9. Rujukan: Pan et al. (1998), Phys. Rev. Lett. 80, 3891, doi:10.1103/PhysRevLett.80.3891.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan daya pompa terus-menerus demi mempercepat laju hitung koinsidensi tanpa memperhatikan anjloknya fidelitas.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Enkoding Qubit Fotonik: Polarisasi, Time-Bin, dan Dual-Rail</h3></summary>
  <p><strong>Catatan:</strong> Menimbang ketahanan masing-masing derajat kebebasan foton dalam serat optik dan ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketahanan masing-masing derajat kebebasan foton dalam serat optik dan ruang bebas.</p>
  <h4>Poin bahasan</h4><p>Memilih enkoding optimal untuk tautan satelit ruang bebas versus serat telekomunikasi ratusan kilometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi ($|H\rangle, |V\rangle$); <em>time-bin</em> ($|e\rangle, |l\rangle$); <em>phase-encoded</em>; <em>polarization mode dispersion</em> (PMD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keadaan <em>time-bin</em> Bell: $|\Phi^+\rangle_{\text{tb}} = \frac{1}{\sqrt{2}}(|e\rangle_A|e\rangle_B + |l\rangle_A|l\rangle_B)$ dengan selang waktu $\Delta t$ beberapa nanodetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada serat panjang ($> 50\,\text{km}$), fluktuasi termal mengubah birefringensi polarisasi dengan cepat, sedangkan <em>time-bin</em> kebal terhadap rotasi polarisasi asalkan interferometer ketidakseimbangan pengirim dan penerima terkunci fase. Latihan: sebutkan satu keunggulan polarisasi pada tautan satelit ruang bebas dibanding <em>time-bin</em>.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan <em>time-bin</em> menuntut detektor ber-<em>jitter</em> lebih kecil dari selang waktu $\Delta t$ antar-pulsa awal dan akhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pilihan enkoding pada eksperimen Micius Bab 14. Rujukan: Ren et al. (2017), Nature 549, 70–73, doi:10.1038/nature23675.</p>
  <h4>Kesalahan umum</h4><p>Mengirim qubit polarisasi tanpa kompensasi aktif melewati serat lapangan $100\,\text{km}$ lalu mengharapkan visibilitas stabil.</p>
  </details>
  <details>
  <summary><h3>D. Sumber Titik Kuantum (Quantum Dot) dan Emisi Deterministik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kaskade biexsciton–exciton pada <em>quantum dot</em> semikonduktor untuk mendekati sumber pasangan terbelit <em>on-demand</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau kaskade biexsciton–exciton pada <em>quantum dot</em> semikonduktor untuk mendekati sumber pasangan terbelit <em>on-demand</em>.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi metrik <em>fine-structure splitting</em> (FSS), $g^{(2)}(0)$, dan <em>indistinguishability</em> foton.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaskade <em>biexciton</em>; FSS ($\Delta_{\text{FSS}}$); korelasi orde kedua $g^{(2)}(0) \ll 1$; efisiensi ekstraksi rongga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keterbelitan maksimal dicapai ketika pemisahan energi FSS jauh lebih kecil daripada lebar garis alami exciton ($\Delta_{\text{FSS}} \ll \Gamma$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan <em>quantum dot</em> ber-$g^{(2)}(0) = 0{,}005$, probabilitas <em>multipair</em> tertekan dua orde besaran dibanding SPDC pada kecerahan setara, namun memerlukan pendinginan kriogenik $\sim 4\,\text{K}$. Latihan: mengapa FSS yang terlalu besar membuat pasangan foton bi-exciton hanya berkorelasi klasik, bukan terbelit?</p>
  <h4>Batas Cakupan</h4><p>Penyelarasan panjang gelombang antar-dua <em>quantum dot</em> independen tetap menjadi tantangan utama untuk <em>entanglement swapping</em>.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif masa depan sumber SPDC bagi repeater fotonik. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sumber <em>quantum dot</em> sudah beroperasi pada suhu ruang dan siap langsung dihubungkan ke serat $1550\,\text{nm}$.</p>
  </details>
  <details>
  <summary><h3>E. Tomografi Keadaan Kuantum dan Pengukuran Fidelitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur rekonstruksi matriks densitas $\rho$ dua-qubit dari 16 atau 36 kombinasi pengukuran proyeksi polarisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan prosedur rekonstruksi matriks densitas $\rho$ dua-qubit dari 16 atau 36 kombinasi pengukuran proyeksi polarisasi.</p>
  <h4>Poin bahasan</h4><p>Menghitung <em>concurrence</em>, kemurnian $\text{Tr}(\rho^2)$, dan fidelitas $F = \langle\Phi^+|\rho|\Phi^+\rangle$ dari data cacahan koinsidensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi Pauli $(H,V,D,A,R,L)$; estimasi <em>maximum likelihood</em> (MLE); <em>concurrence</em> Wootters $C(\rho)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks densitas dua-qubit memiliki $4^2 - 1 = 15$ parameter bebas real sehingga minimal 16 proyeksi linier independen diperlukan (overcomplete 36 umum dipakai).</p>
  <h4>Contoh &amp; latihan</h4><p>Fidelitas langsung ke $|\Phi^+\rangle$ dapat dihitung tanpa tomografi penuh cukup lewat tiga korelasi basis Pauli: $F_{\Phi^+} = \frac{1 + \langle XX\rangle - \langle YY\rangle + \langle ZZ\rangle}{4}$. Latihan: hitung $F_{\Phi^+}$ bila terukur $\langle XX\rangle = 0{,}90$, $\langle YY\rangle = -0{,}88$, dan $\langle ZZ\rangle = 0{,}94$.</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi statistik Poisson pada cacahan kecil dapat menghasilkan matriks densitas linier tak-positif sehingga metode MLE wajib dipakai.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh verifikasi teleportasi dan <em>swapping</em> di Bab 6, 9, dan 14. Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Menguji visibilitas korelasi hanya di satu basis ($H/V$) lalu mengklaim keadaan tersebut terbelit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bell-State Measurement (BSM) Optik Linier dan Batas 50%</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis cara memproyeksikan dua foton ke basis Bell dengan optik linier pasif serta membuktikan mengapa laju sukses maksimumnya terbatas pada $50\%$.</p>
  <details>
  <summary><h3>A. Interferensi Hong-Ou-Mandel (HOM) dan Syarat Tak-Terbedakan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pembatalan amplitudo koinsidensi dua foton identik pada <em>beam splitter</em> 50:50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung visibilitas HOM terhadap perbedaan waktu tiba $\Delta t$ dan profil spektral kedua foton.</p>
  <h4>Poin bahasan</h4><p>Efek <em>photon bunching</em>; lebar koherensi pulsa $\tau_c$; visibilitas $V = (C_{\max} - C_{\min})/C_{\max}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi BS seimbang: $\hat{a}^\dagger \hat{b}^\dagger \to \frac{1}{2}(\hat{c}^{\dagger 2} - \hat{d}^{\dagger 2})$ untuk dua foton mode identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua foton berbeda polarisasi ($H$ dan $V$), tidak terjadi interferensi destruktif sehingga peluang koinsidensi tetap $50\%$; bila identik sempurna, koinsidensi jatuh ke $0$ (<em>HOM dip</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua foton terpisah filter spektral dengan waktu koherensi $\tau_c = 1\,\text{ps}$, ketidakcocokan jalur optik $\Delta x = 0{,}3\,\text{mm}$ menghasilkan $\Delta t = 1\,\text{ps}$ dan menurunkan visibilitas drastis. Latihan: hitung selisih panjang jalur $\Delta x$ yang setara dengan $\Delta t = 100\,\text{ps}$ di udara.</p>
  <h4>Batas Cakupan</h4><p>Syarat tak-terbedakan berlaku pada semua derajat kebebasan (spektral, temporal, spasial, dan polarisasi).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada BSM teleportasi (Bab 6) dan <em>entanglement swapping</em> (Bab 9). Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua foton dari sumber SPDC berbeda otomatis berinterferensi HOM tanpa penyaringan spektral ketat.</p>
  </details>
  <details>
  <summary><h3>B. Diskriminasi Empat Keadaan Bell dengan Optik Linier</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tanda klik detektor untuk $|\Psi^-\rangle$, $|\Psi^+\rangle$, serta alasan $|\Phi^+\rangle$ dan $|\Phi^-\rangle$ tak terpisahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas sukses $50\%$ Lütkenhaus–Calsamiglia–Norbert untuk BSM optik linier tanpa foton tambahan.</p>
  <h4>Poin bahasan</h4><p>Simetri ruang-spin bosonik; <em>polarizing beam splitter</em> (PBS); proyeksi parsial 2 dari 4 keadaan Bell.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\Psi^-\rangle \to \frac{1}{\sqrt{2}}(c_H^\dagger d_V^\dagger - c_V^\dagger d_H^\dagger)$ (2 detektor beda port); $|\Psi^+\rangle \to \frac{1}{\sqrt{2}}(c_H^\dagger c_V^\dagger - d_H^\dagger d_V^\dagger)$ (1 port, beda polarisasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keadaan $|\Phi^\pm\rangle$ selalu menggumpal ke satu port dengan polarisasi sama ($c_H^\dagger c_H^\dagger$ atau $c_V^\dagger c_V^\dagger$) sehingga tidak dapat dibedakan satu sama lain menggunakan detektor klik tunggal biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah protokol <em>entanglement swapping</em> membutuhkan $N$ BSM simultan di sepanjang rantai, probabilitas seluruh BSM sukses sekaligus merosot menjadi $(1/2)^N$. Pada $N = 4$, hanya $1/16 = 6{,}25\%$ upaya yang berhasil. Latihan: hitung peluang sukses simultan tanpa memori untuk $N = 6$ BSM berurutan.</p>
  <h4>Batas Cakupan</h4><p>Batas $50\%$ berlaku untuk BSM pasif linier tanpa foton <em>ancilla</em> maupun nonlinieritas optik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan efisiensi $25\%$ pada eksperimen awal Bouwmeester (hanya $|\Psi^-\rangle$) dan $50\%$ pada eksperimen modern. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa penambahan lebih banyak <em>beam splitter</em> dan PBS biasa dapat meningkatkan batas sukses BSM melampaui $50\%$.</p>
  </details>
  <details>
  <summary><h3>C. BSM dengan Foton Ancilla, Hyperentanglement, dan Nonlinieritas</h3></summary>
  <p><strong>Catatan:</strong> Membahas tiga jalan keluar untuk menembus batas sukses $50\%$: <em>ancilla</em> linier, <em>hyperentanglement</em>, dan interaksi nonlinier $\chi^{(2)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas tiga jalan keluar untuk menembus batas sukses $50\%$: <em>ancilla</em> linier, <em>hyperentanglement</em>, dan interaksi nonlinier $\chi^{(2)}$.</p>
  <h4>Poin bahasan</h4><p>Membandingkan efisiensi teoretis $75\%$ (<em>ancilla</em>) dan $100\%$ (<em>hyperentanglement</em> / SFG) terhadap kendala eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Boosted BSM</em> (Grice / Ewert–van Loock); <em>hyperentanglement</em> (polarisasi + energi-waktu); <em>sum-frequency generation</em> (SFG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan empat foton <em>ancilla</em> terbelit, laju sukses BSM linier naik dari $50\%$ menuju $75\%$ (dan asimptotik $100\%$ untuk <em>ancilla</em> besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Demonstrasi SFG memproyeksikan keadaan Bell secara nonlinier antara dua foton tunggal sehingga menghilangkan batas $50\%$ optik linier, meski rasio sinyal-terhadap-derau (SNR) dan efisiensi konversi tetap sangat menantang. Sebagai contoh terhitung, dengan empat foton <em>ancilla</em> peluang sukses satu BSM naik dari $0{,}50$ menjadi $0{,}75$: untuk $N=2$ BSM serentak peluangnya naik dari $(0{,}50)^2 = 25\%$ menjadi $(0{,}75)^2 = 56{,}25\%$ ($2{,}25\times$ lebih tinggi), sedangkan untuk $N=4$ BSM peluangnya melonjak dari $(0{,}50)^4 = 6{,}25\%$ menjadi $(0{,}75)^4 \approx 31{,}64\%$ ($5{,}06\times$ lebih tinggi). Latihan: hitung peluang sukses jika digunakan $N=3$ BSM serentak pada efisiensi $0{,}50$ dibandingkan $0{,}75$.</p>
  <h4>Batas Cakupan</h4><p>Metode <em>ancilla</em> sangat rentan terhadap kerugian foton karena membutuhkan deteksi koinsidensi multi-foton serentak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori BSM dengan strategi peningkatan laju <em>quantum repeater</em> (Bab 12). Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>boosted BSM</em> dapat menggandakan laju repeater secara gratis tanpa memperhitungkan biaya penyiapan foton <em>ancilla</em>.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Detektor Non-PNR dan Efek Rugi Saluran pada BSM</h3></summary>
  <p><strong>Catatan:</strong> Membedah bagaimana detektor klik <em>on/off</em> biasa gagal membedakan satu foton dari dua foton akibat <em>bunching</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana detektor klik <em>on/off</em> biasa gagal membedakan satu foton dari dua foton akibat <em>bunching</em>.</p>
  <h4>Poin bahasan</h4><p>Menghitung kontaminasi klik palsu bila terjadi kebocoran pasangan ganda (<em>multipair</em>) pada BSM.</p>
  <h4>Definisi &amp; notasi</h4><p>Detektor <em>photon-number-resolving</em> (PNR) vs detektor <em>threshold</em> (SPAD/SNSPD biasa); rasio <em>false coincidence</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada deteksi <em>threshold</em>, dua foton yang tiba bersama di satu port dianggap identik dengan satu foton ($P_{\text{click}} = 1 - (1-\eta_d)^n$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua foton berasal dari sumber A sementara sumber B kehilangan fotonnya di serat, detektor klik biasa pada BSM berpotensi memicu sinyal sukses palsu yang memangkas fidelitas <em>swapped state</em>. Sebagai contoh terhitung, pada efisiensi detektor $\eta_d = 0{,}80$, kedatangan $n=1$ foton memberi $P_{\text{click}}(1) = 1 - (1-0{,}80)^1 = 0{,}80$, sedangkan dua foton yang tiba bersama pada port yang sama memberi $P_{\text{click}}(2) = 1 - (0{,}20)^2 = 0{,}96$ tanpa kemampuan membedakan jumlah fotonnya. Latihan: hitung selisih $P_{\text{click}}(2) - P_{\text{click}}(1)$ untuk detektor berefisiensi rendah $\eta_d = 0{,}20$.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>polarizing beam splitter</em> ganda membantu mendeteksi $|\Psi^+\rangle$ bahkan tanpa detektor PNR murni.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan desain detektor Bab 4 dan eksperimen lapangan Bab 14. Rujukan: Pan et al. (1998), Phys. Rev. Lett. 80, 3891, doi:10.1103/PhysRevLett.80.3891.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek <em>two-photon background</em> ketika mengestimasi fidelitas BSM pada rugi saluran tinggi.</p>
  </details>
  <details>
  <summary><h3>E. BSM Berbasis Qubit Materi (Ion, Atom, dan Pusat NV)</h3></summary>
  <p><strong>Catatan:</strong> Menimbang BSM deterministik mendekati $100\%$ pada qubit materi terhadap BSM optik linier fotonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan BSM deterministik mendekati $100\%$ pada qubit materi terhadap BSM optik linier fotonik.</p>
  <h4>Poin bahasan</h4><p>Menilai keuntungan penggabungan interaksi <em>entangling gate</em> lokal di stasiun repeater materi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang dua-qubit lokal (CNOT/CZ) diikuti bacaan fluoresensi; fidelitas BSM $> 95\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena qubit materi berinteraksi langsung (Coulomb pada ion, <em>hyperfine</em> pada NV), sirkuit $\text{CNOT}+H$ sejati dapat dijalankan deterministik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelemahannya terletak pada efisiensi antarmuka materi-ke-foton yang sering rendah ($< 1\text{--}10\%$), sehingga pembuatan tautan EPR awal antar-simpul tetap probabilistik meski BSM lokalnya deterministik. Latihan: bandingkan laju akhir <em>swapping</em> antara repeater fotonik murni (BSM $50\%$) dan repeater NV (BSM $95\%$) untuk rantai 3 simpul.</p>
  <h4>Batas Cakupan</h4><p>Topik detail kontrol ion/NV dibahas khusus di Buku 14; di sini fokusnya murni pada fungsi BSM dan <em>swapping</em>.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembahasan memori kuantum pada Bab 13. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyangka BSM deterministik lokal otomatis menghilangkan sifat probabilistik distribusi entanglement antar-simpul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Eksperimen Teleportasi Fotonik Klasik: Bouwmeester et al. (1997)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kritis eksperimen teleportasi kuantum pertama di Innsbruck beserta isu pascaseleksi tiga-foton dan pembuktian tanpa-pascaseleksi sesudahnya.</p>
  <details>
  <summary><h3>A. Konfigurasi Eksperimen Innsbruck (Tiga Foton & BSM $|\Psi^-\rangle$)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tata letak optik pulsa laser UV ganda, kristal BBO, dan tiga lengan jalur foton (1, 2, 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana foton 1 disiapkan dalam polarisasi $+45^\circ$ sementara pasangan $(2,3)$ disiapkan sebagai singlet $|\Psi^-\rangle$.</p>
  <h4>Poin bahasan</h4><p>Sumber pulsa <em>femtosecond</em> ganda; <em>delay line</em> mikrometer untuk tumpang-tindih HOM; deteksi koinsidensi tiga lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi keberhasilan: klik koinsidensi serentak pada dua detektor BSM ($f_1, f_2$) yang memproyeksikan $(1,2)$ ke $|\Psi^-\rangle$ dan satu detektor analisis Bob ($d_1$ atau $d_2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menggeser posisi cermin <em>delay</em> melewati titik nol ($\Delta x = 0$), laju koinsidensi salah polarisasi ($-45^\circ$) turun tajam membentuk <em>dip</em> visibilitas tinggi, membuktikan keadaan masukan $+45^\circ$ berpindah utuh ke foton 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen 1997 menggunakan laju pengulangan laser $\sim 76\,\text{MHz}$ dan hanya memproyeksikan satu dari empat keadaan Bell ($|\Psi^-\rangle$, efisiensi teoretis $25\%$). Latihan: hitung selisih waktu yang setara dengan <em>scanning range</em> cermin $100\,\mu\text{m}$ (lintasan bolak-balik $200\,\mu\text{m}$).</p>
  <h4>Batas Cakupan</h4><p>Eksperimen Bouwmeester et al. (1997) tidak menyertakan <em>active feed-forward</em> operasi koreksi Pauli di sisi Bob.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori Bab 2 dan BSM Bab 5 pada tonggak eksperimen nyata. Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim eksperimen 1997 telah mentransmisikan seluruh 100% foton masukan dengan koreksi aktif <em>real-time</em>.</p>
  </details>
  <details>
  <summary><h3>B. Isu Pascaseleksi (*Post-Selection*) dan Kritik Braunstein–Kimble</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa deteksi merusak pada foton Bob menimbulkan celah bahwa foton asli belum tentu terteleportasi tanpa <em>a posteriori selection</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan teleportasi terpascaseleksi dari teleportasi <em>unconditional</em> (<em>active feed-forward</em>).</p>
  <h4>Poin bahasan</h4><p><em>A posteriori</em> teleportation; deteksi merusak foton 3; syarat bebas-pascaseleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skema pascaseleksi, keberhasilan disaring hanya bila ketiganya berbunyi serentak; jika foton 3 hilang atau tak terdeteksi, kejadian dibuang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masalah kritis muncul ketika dua pasang foton lahir sekaligus di kristal $(2,3)$ sementara sumber foton 1 kosong; kondisi <em>double-pair</em> ini bisa menghasilkan klik tiga-foton palsu bila tidak disaring.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi sejati adalah menyimpan foton 3 di jalur tunda (<em>fiber delay loop</em>), mengirim sinyal BSM secara elektronik ke <em>Pockels cell</em> Bob, lalu menerapkan koreksi uniter $U_k$ sebelum foton 3 keluar. Sebagai contoh terhitung, untuk menahan foton selama $t = 1{,}0\,\mu\text{s}$ di dalam serat silika berindeks bias $n = 1{,}47$ (dengan $c = 2{,}9979\times 10^8\,\text{m/s}$), dibutuhkan panjang serat tunda $L = (c/n)t \approx (2{,}0394\times 10^8\,\text{m/s})(10^{-6}\,\text{s}) \approx 203{,}9\,\text{m}$. Latihan: hitung panjang serat tunda jika latensi total elektronik dan sakelar <em>Pockels cell</em> mencapai $2{,}5\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Kritik ini memicu generasi eksperimen <em>full feed-forward</em> dan teleportasi jarak jauh (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengingat metodologis penting mengenai validasi data eksperimen optik. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil eksperimen <em>post-selected</em> pasif dengan kesiapan jaringan kuantum komersial.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Eksperimen Innsbruck (1997) dan Roma (1998)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan 3-foton independen Bouwmeester et al. terhadap pendekatan 2-foton Boschi et al. (Roma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelebihan dan batas masing-masing skema dalam hal laju hitung dan kemandirian qubit masukan.</p>
  <h4>Poin bahasan</h4><p>Enkoding <em>path–polarization</em> pada 2 foton (Roma); BSM deterministik 100% tanpa interferensi dua sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skema Boschi et al. (1998), qubit masukan disandikan pada derajat kebebasan polarisasi dari salah satu anggota pasangan terbelit yang sudah ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hal tersebut memungkinkan deteksi penuh keempat keadaan Bell dengan laju jauh lebih tinggi, namun tidak dapat menerima keadaan qubit luar yang benar-benar independen atau belum diketahui sumbernya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya, skema 3-foton Innsbruck mampu menerima qubit eksternal independen—syarat penting untuk <em>entanglement swapping</em> dan <em>quantum repeater</em>. Latihan: sebutkan satu aplikasi yang wajib memakai skema qubit eksternal independen (tidak bisa memakai skema Boschi).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini murni pada domain optik diskret; teleportasi CV Furusawa (1998) dibahas terpisah di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke verifikasi kuantitatif <em>swapping</em> pada Bab 7–9. Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Menganggap skema Boschi et al. (1998) dapat langsung dipakai untuk memindahkan keadaan asing dari pengguna luar yang tak terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Visibilitas, Fidelitas, dan Statistik Data</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara mengekstrak fidelitas teleportasi dari kontras antara laju koinsidensi paralel dan ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan cara mengekstrak fidelitas teleportasi dari kontras antara laju koinsidensi paralel dan ortogonal.</p>
  <h4>Poin bahasan</h4><p>Menghitung galat statistik Poisson $\sqrt{N}$ pada laju cacahan tiga-foton yang rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Visibilitas $V = (C_\parallel - C_\perp)/(C_\parallel + C_\perp)$; fidelitas $F = (1+V)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidakpastian fidelitas: $\sigma_F = \frac{1}{2}\sigma_V \approx \frac{\sqrt{C_\parallel C_\perp}}{(C_\parallel + C_\perp)^{3/2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tercatat $C_\parallel = 90$ dan $C_\perp = 10$ dalam satu jam pengukuran, maka $V = 80/100 = 0{,}80$ dan $F = 0{,}90$, dengan galat $\sigma_F = \sqrt{900}/100^{1{,}5} = 30/1000 = 0{,}03$ ($F = 0{,}90 \pm 0{,}03$). Latihan: hitung $V, F$, dan $\sigma_F$ jika terukur $C_\parallel = 160$ dan $C_\perp = 40$.</p>
  <h4>Batas Cakupan</h4><p>Menggabungkan beberapa basis polarisasi ($H/V$, $D/A$, $R/L$) wajib dilakukan untuk memastikan fidelitas bukan bias satu sumbu bola Bloch.</p>
  <h4>Keterkaitan</h4><p>Membekali pembaca membaca makalah eksperimen teleportasi dan <em>swapping</em> modern. Rujukan: Bouwmeester et al. (1997), Nature 390, 575–579, doi:10.1038/37539.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata satu basis polarisasi saja lalu mengeklaimnya sebagai fidelitas rata-rata seluruh ruang Hilbert.</p>
  </details>
  <details>
  <summary><h3>E. Evolusi Menuju Active Feed-Forward dan Teleportasi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perkembangan dari eksperimen meja optik 1997 menuju <em>feed-forward</em> elektro-optik dan tautan serat/ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perkembangan dari eksperimen meja optik 1997 menuju <em>feed-forward</em> elektro-optik dan tautan serat/ruang bebas.</p>
  <h4>Poin bahasan</h4><p>Merinci komponen tambahan yang diperlukan untuk melakukan koreksi uniter dalam waktu nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Switch Pockels elektro-optik; logika FPGA cepat; serat tunda (<em>storage loop</em>); sinkronisasi jam atom/GPS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran waktu <em>feed-forward</em>: $t_{\text{delay}} \ge t_{\text{det}} + t_{\text{logic}} + t_{\text{travel}} + t_{\text{driver}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika detektor + FPGA + driver Pockels butuh waktu $200\,\text{ns}$ dan jarak BSM ke Bob $100\,\text{m}$ di udara ($333\,\text{ns}$), total serat tunda minimal di Bob harus menahan foton selama $> 533\,\text{ns}$ (sekitar $107\,\text{m}$ serat). Latihan: berapa panjang serat tunda minimum bila total waktu elektronik + tempuh adalah $2\,\mu\text{s}$?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran aktif jarak jauh lintas kota dan ke satelit diulas lengkap pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teleportasi tunggal (Bab 1–6) dan membuka blok <em>entanglement swapping</em> (Bab 7–9). Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu tunda elektronik <em>driver</em> tegangan tinggi ketika merancang loop tunda optik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Teori Entanglement Swapping (Żukowski et al., 1993)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan mekanisme mengaitkan dua partikel yang tidak pernah berinteraksi maupun berasal dari sumber yang sama melalui pengukuran Bell pada pasangan tengahnya.</p>
  <details>
  <summary><h3>A. Prinsip Mengaitkan Dua Foton yang Tak Pernah Berinteraksi</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan keadaan produk dua pasangan Bell independen $(1,2)$ dan $(3,4)$ ke dalam basis Bell pasangan tengah $(2,3)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pengukuran Bell pada $(2,3)$ secara otomatis memproyeksikan partikel ujung $(1,4)$ ke salah satu keadaan Bell.</p>
  <h4>Poin bahasan</h4><p>Produk awal $|\Psi^-\rangle_{12} \otimes |\Psi^-\rangle_{34}$; proyeksi tengah BSM$_{23}$; korelasi ujung $(1,4)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\Psi^-\rangle_{12}|\Psi^-\rangle_{34} = \frac{1}{2}\big[|\Psi^+\rangle_{14}|\Psi^+\rangle_{23} - |\Psi^-\rangle_{14}|\Psi^-\rangle_{23} - |\Phi^+\rangle_{14}|\Phi^+\rangle_{23} + |\Phi^-\rangle_{14}|\Phi^-\rangle_{23}\big]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari ekspansi aljabar simetris tersebut, keempat hasil BSM di stasiun tengah muncul dengan peluang sama $1/4$, dan langsung menentukan keadaan Bell mana yang terbentuk antara partikel 1 dan 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika stasiun tengah mengumumkan hasil $|\Psi^-\rangle_{23}$, Alice (partikel 1) dan Bob (partikel 4) kini berbagi singlet $|\Psi^-\rangle_{14}$ tanpa perlu koreksi uniter; jika hasilnya $|\Phi^+\rangle_{23}$, Bob menerapkan $XZ$ atau penyesuaian fase lokal agar kembali ke singlet. Latihan: tentukan koreksi Pauli lokal di partikel 4 untuk mengubah $|\Psi^+\rangle_{14}$ menjadi $|\Psi^-\rangle_{14}$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran tengah tidak menciptakan sinyal superluminal; sebelum hasil BSM diumumkan, korelasi $(1,4)$ berupa campuran maksimal tak terbelit.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi teorema preservasi keterbelitan Subbab 2C. Rujukan: Żukowski et al. (1993), Phys. Rev. Lett. 71, 4287, doi:10.1103/PhysRevLett.71.4287.</p>
  <h4>Kesalahan umum</h4><p>Mengira partikel 1 dan 4 harus saling bertemu dahulu atau bertukar foton agar bisa menjadi terbelit.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Event-Ready Detectors pada Uji Bell</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan motivasi asli Żukowski et al. (1993) merancang <em>entanglement swapping</em> untuk menutup celah deteksi uji Bell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan motivasi asli Żukowski et al. (1993) merancang <em>entanglement swapping</em> untuk menutup celah deteksi uji Bell.</p>
  <h4>Poin bahasan</h4><p>Membedakan peran BSM tengah sebagai <em>herald</em> kesiapan pasangan ujung sebelum pengukuran lokal Alice–Bob.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Event-ready detectors</em>; pemisahan rugi transmisi tengah dari efisiensi deteksi ujung; bebas <em>fair-sampling</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika klik BSM tengah mengonfirmasi keberadaan pasangan $(1,4)$ tepat waktu, maka detektor Alice dan Bob hanya melakukan pengukuran lokal tanpa bias kehilangan tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Secara konseptual, klik <em>herald</em> pada stasiun perantara bertindak sebagai pemberitahuan objektif kapan kedua detektor ujung wajib menghitung peristiwa, mengurangi syarat efisiensi transmisi di sepanjang lengan panjang. Latihan: jelaskan mengapa <em>heralding</em> di stasiun tengah menolong mengatasi rugi serat dalam DI-QKD (lihat Buku 12 Bab 14).</p>
  <h4>Batas Cakupan</h4><p>Pada sumber SPDC probabilistik murni, <em>multipair</em> masih mengganggu sifat <em>event-ready</em> sempurna kecuali dikombinasikan dengan memori atau sumber deterministik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori <em>swapping</em> dengan uji Bell bebas-celah dan DI-QKD. Rujukan: Żukowski et al. (1993), Phys. Rev. Lett. 71, 4287, doi:10.1103/PhysRevLett.71.4287.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>event-ready</em> berarti laju rugi optik antara stasiun tengah dan stasiun ujung menghilang sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan Formal Teleportasi dan Entanglement Swapping</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa <em>entanglement swapping</em> secara matematis identik dengan teleportasi separuh pasangan terbelit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa <em>entanglement swapping</em> secara matematis identik dengan teleportasi separuh pasangan terbelit.</p>
  <h4>Poin bahasan</h4><p>Membuktikan kesetaraan sirkuit kedua protokol dan peran dua bit klasik BSM.</p>
  <h4>Definisi &amp; notasi</h4><p>Isomorfisme protokol: qubit masukan $|\psi\rangle_1$ digantikan oleh qubit 2 dari pasangan EPR $(1,2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasi $\text{BSM}_{23}$ + pengiriman 2 cbit ke 4 $\equiv$ memindahkan keadaan qubit 2 ke qubit 4 sambil memelihara keterbelitannya dengan qubit 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena kedua proses sama secara aljabar, setiap kendala pada teleportasi (batas $50\%$ BSM linier, kepekaan terhadap derau saluran, kebutuhan komunikasi klasik) secara persis berlaku pula pada <em>entanglement swapping</em>. Latihan: jika dua segmen masing-masing berjarak $50\,\text{km}$, bandingkan jarak total pasangan terbelit pasca <em>swapping</em> dengan jumlah waktu tunda klasik minimum.</p>
  <h4>Batas Cakupan</h4><p>Satu perbedaan operasional ialah kedua pasangan $(1,2)$ dan $(3,4)$ dapat didistribusikan secara paralel sebelum BSM dijalankan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kerangka konseptual Bab 2 dan Bab 7. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Memandang <em>entanglement swapping</em> dan teleportasi kuantum sebagai dua fenomena fisika yang sama sekali terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Delayed-Choice Entanglement Swapping</h3></summary>
  <p><strong>Catatan:</strong> Membahas skenario saat pengukuran lokal Alice dan Bob pada $(1,4)$ diselesaikan bahkan <em>sebelum</em> stasiun tengah memilih melakukan BSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas skenario saat pengukuran lokal Alice dan Bob pada $(1,4)$ diselesaikan bahkan <em>sebelum</em> stasiun tengah memilih melakukan BSM.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan paradoks 'sebab-akibat mundur' dengan menunjukkan bahwa korelasi muncul dari penyaringan data (<em>a posteriori partitioning</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Delayed-choice swapping</em>; sifat urutan waktu lokal vs korelasi gabungan; konsistensi tanpa retrokausalitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rata-rata tak bersyarat atas keempat hasil BSM tetap memberi $\rho_{14} = \frac{1}{4} I_4$ (tak berkorelasi); pengelompokan menurut hasil BSM memunculkan empat sub-ansambel Bell yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Walaupun Alice dan Bob mencatat bit hasil terlebih dahulu, tidak ada pesan atau perubahan statistik yang dapat diamati pada catatan mereka sebelum mereka menerima label dua bit klasik dari stasiun tengah. Latihan: jelaskan mengapa <em>delayed-choice swapping</em> tidak memungkinkan pengiriman pesan ke masa lalu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada formalisme statistik kuantum standar tanpa spekulasi retrokausal.</p>
  <h4>Keterkaitan</h4><p>Memperjelas aspek kausalitas yang melengkapi Subbab 1D. Rujukan: Żukowski et al. (1993), Phys. Rev. Lett. 71, 4287, doi:10.1103/PhysRevLett.71.4287.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan eksperimen <em>delayed-choice</em> sebagai bukti bahwa pilihan di masa depan menulis ulang masa lalu partikel 1 dan 4.</p>
  </details>
  <details>
  <summary><h3>E. Generalisasi Multi-Simpul dan Topologi Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas <em>swapping</em> dari 2 segmen (3 simpul) menjadi rantai $N$ segmen maupun topologi bintang (GHZ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas <em>swapping</em> dari 2 segmen (3 simpul) menjadi rantai $N$ segmen maupun topologi bintang (GHZ).</p>
  <h4>Poin bahasan</h4><p>Menghitung struktur fase Pauli akhir pasca $N-1$ operasi BSM berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai <em>swapping</em> linier; <em>entanglement routing</em>; <em>Pauli frame tracking</em> di seluruh jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah $k$ hasil BSM $(m_j, n_j)$, koreksi ujung di Bob adalah produk Pauli $\prod_j X^{n_j} Z^{m_j}$ (modulo fase global).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam jaringan <em>quantum internet</em>, simpul-simpul perantara tidak perlu mengubah qubit ujung secara langsung saat <em>swapping</em>; cukup seluruh hasil dua-bit digabungkan secara XOR ke dalam <em>Pauli frame</em> akhir di simpul tujuan. Latihan: hitung hasil gabungan $(m_{\text{tot}}, n_{\text{tot}})$ untuk tiga BSM berturut-turut dengan hasil $(1,0)$, $(0,1)$, dan $(1,1)$.</p>
  <h4>Batas Cakupan</h4><p>Skema <em>Pauli frame</em> ini hanya berlaku bila tidak ada operasi non-Clifford di antara langkah-langkah <em>swapping</em>.</p>
  <h4>Keterkaitan</h4><p>Menghantar langsung ke degradasi fidelitas <em>swapping</em> berderau di Bab 8. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap stasiun tengah harus menunggu sinyal konfirmasi dari seluruh simpul sebelum melaksanakan BSM lokalnya.</p>
  </details>
  <details>
  <summary><h3>F. Entanglement Swapping pada Sistem Hibrida Diskret–Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membahas perluasan <em>entanglement swapping</em> untuk menghubungkan pasangan qubit polarisasi dengan pasangan <em>squeezed vacuum</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas perluasan <em>entanglement swapping</em> untuk menghubungkan pasangan qubit polarisasi dengan pasangan <em>squeezed vacuum</em>.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi syarat pencocokan basis proyeksi agar korelasi melintasi antarmuka DV–CV.</p>
  <h4>Definisi &amp; notasi</h4><p>Hibrida DV–CV; <em>cat-state</em> sebagai jembatan pengkodean; <em>heterogeneous Bell measurement</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Antarmuka hibrida memetakan pasangan $|0\rangle|\alpha\rangle + |1\rangle|-\alpha\rangle$ dengan pasangan polarisasi $|\Phi^+\rangle$ melalui pengukuran tergabung.</p>
  <h4>Contoh &amp; latihan</h4><p>Skema ini memungkinkan pemanfaatan memori/prosesor qubit diskret yang terhubung lewat tautan optik <em>coherent-state</em> berkecepatan tinggi di lingkungan jaringan metropolitan. Latihan: sebutkan satu keunggulan menggabungkan simpul qubit diskret dengan transmisi optik kontinu.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam protokol CV murni tetap dikhususkan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori <em>swapping</em> diskret Bab 7 dengan teleportasi kontinu Bab 15. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap detektor homodin dapat langsung melakukan proyeksi BSM pada foton polarisasi tunggal tanpa keadaan penghubung hibrida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Entanglement Swapping Berderau dan Degradasi Fidelitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis penurunan visibilitas keadaan terbelit ujung ketika dua atau lebih pasangan masukan berupa keadaan Werner berderau.</p>
  <details>
  <summary><h3>A. Perkalian Parameter Visibilitas pada Swapping Dua Keadaan Werner</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hasil <em>entanglement swapping</em> ketika masukan adalah $\rho_W(p_1)$ dan $\rho_W(p_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus fundamental $p_{\text{out}} = p_1 p_2$ dan menghitung fidelitas singlet pasca <em>swapping</em>.</p>
  <h4>Poin bahasan</h4><p>Keadaan Werner $\rho_W(p_1), \rho_W(p_2)$; fidelitas input $F_1, F_2$; fidelitas output $F_{\text{out}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{out}} = p_1 p_2$, sehingga $F_{\text{out}} = \frac{1 + 3 p_1 p_2}{4} = \frac{1 + 3\left(\frac{4F_1-1}{3}\right)\left(\frac{4F_2-1}{3}\right)}{4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena suku <em>white noise</em> bercampur dengan komponen Bell maupun sesamanya, hanya perkalian komponen murni $p_1 p_2$ yang bertahan tetap dalam keadaan Bell yang diharapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua pasang identik berfidelitas $F_1 = F_2 = 0{,}90$ ($p = 0{,}8667$), diperoleh $p_{\text{out}} = 0{,}7511$ dan $F_{\text{out}} = (1 + 2{,}2533)/4 = 0{,}8133$. Latihan: hitung $F_{\text{out}}$ apabila $F_1 = F_2 = 0{,}80$.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku untuk BSM ideal; ketidaksempurnaan BSM mengalikan tambahan faktor $p_{\text{BSM}}$ ke dalam produk.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan ambang batas <em>quantum repeater</em> Briegel et al. (1998) pada Bab 12. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menghitung fidelitas pasca <em>swapping</em> dengan mengalikan $F_1 F_2$ langsung ($0{,}9 \times 0{,}9 = 0{,}81$ kebetulan mirip tetapi meleset jauh pada $F=0{,}5$).</p>
  </details>
  <details>
  <summary><h3>B. Swapping Berantai $N$ Segmen dan Peluruhan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan efek <em>swapping</em> pada rantai $N$ pasang Werner identik tanpa langkah pemurnian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan efek <em>swapping</em> pada rantai $N$ pasang Werner identik tanpa langkah pemurnian.</p>
  <h4>Poin bahasan</h4><p>Menentukan jumlah segmen maksimum $N_{\max}$ sebelum pasangan ujung kehilangan keterbelitan ($F_N \le 1/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Visibilitas rantai $p_N = p^N$; batas keterbelitan $p^N > 1/3$; batas pelanggaran CHSH $p^N > 1/\sqrt{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_N = \frac{1 + 3 p^N}{4}$. Syarat terbelit: $N < \frac{\ln 3}{-\ln p}$; syarat CHSH: $N < \frac{\ln \sqrt{2}}{-\ln p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiap segmen memiliki $p = 0{,}95$ ($F_1 = 0{,}9625$), pasangan ujung masih terbelit hingga $N < \ln(3)/(-\ln 0{,}95) \approx 21{,}4$ ($21$ segmen), tetapi pelanggaran CHSH ($S > 2$) sudah padam setelah $N \ge 7$ segmen ($0{,}95^7 = 0{,}698 < 0{,}707$). Latihan: hitung $N_{\max}$ untuk syarat keterbelitan dan CHSH bila $p = 0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini memperlihatkan mengapa rantai repeater panjang wajib diselingi <em>entanglement purification</em> (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori derau dengan desain hierarki repeater Bab 10. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup mempertahankan $F_1 > 0{,}9$ untuk menyambungkan ratusan segmen tanpa koreksi kesalahan atau pemurnian.</p>
  </details>
  <details>
  <summary><h3>C. Batas Pelanggaran Ketaksamaan CHSH Pasca Swapping</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi nilai parameter CHSH $S_{\text{out}}$ yang dapat diamati pada pasangan ujung pasca <em>swapping</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai parameter CHSH $S_{\text{out}}$ yang dapat diamati pada pasangan ujung pasca <em>swapping</em>.</p>
  <h4>Poin bahasan</h4><p>Menentukan ambang visibilitas dua sumber awal agar pasangan tak-berinteraksi sanggup melanggar CHSH ($S > 2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala Tsirelson keadaan Werner: $S = 2\sqrt{2}\,p$; syarat $p_1 p_2 > 1/\sqrt{2} \approx 0{,}7071$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_{\text{out}} = 2\sqrt{2}\,p_1 p_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua pasang identik ($p_1 = p_2 = p$), dibutuhkan $p > 2^{-1/4} \approx 0{,}8409$, yang setara fidelitas tiap pasangan minimal $F_1 > (1 + 3\times 0{,}8409)/4 \approx 0{,}8807$. Latihan: hitung $S_{\text{out}}$ jika kedua pasangan masukan memiliki $F_1 = F_2 = 0{,}92$.</p>
  <h4>Batas Cakupan</h4><p>Pada eksperimen Pan et al. (1998), batas pelanggaran CHSH menjadi pembuktian kuat bahwa korelasi ujung bersifat murni kuantum.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk memverifikasi data eksperimen Bab 9. Rujukan: Pan et al. (1998), Phys. Rev. Lett. 80, 3891, doi:10.1103/PhysRevLett.80.3891.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat keterbelitan $F_{\text{out}} > 0{,}5$ sebagai bukti otomatis terjadinya pelanggaran Bell $S > 2$.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Derau Non-Isotropik (Dephasing & Amplitude Damping)</h3></summary>
  <p><strong>Catatan:</strong> Menimbang degradasi <em>swapping</em> di bawah <em>dephasing</em> murni terhadap model Werner isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan degradasi <em>swapping</em> di bawah <em>dephasing</em> murni terhadap model Werner isotropik.</p>
  <h4>Poin bahasan</h4><p>Menghitung matriks densitas keluaran apabila kedua segmen hanya mengalami kesalahan fase $Z$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan Bell-diagonal; <em>dephasing</em> $\rho = F|\Phi^+\rangle\langle\Phi^+| + (1-F)|\Phi^-\rangle\langle\Phi^-|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua keadaan <em>dephasing</em> murni berfidelitas $F_1, F_2$, fidelitas keluaran memenuhi $F_{\text{out}} = F_1 F_2 + (1-F_1)(1-F_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F_1 = F_2 = 0{,}90$, derau <em>dephasing</em> murni menghasilkan $F_{\text{out}} = 0{,}81 + 0{,}01 = 0{,}82$—sedikit lebih baik dibanding model Werner ($0{,}8133$) karena dua galat fase $Z$ saling meniadakan. Latihan: bandingkan $F_{\text{out}}$ kedua model pada $F_1 = F_2 = 0{,}85$.</p>
  <h4>Batas Cakupan</h4><p>Struktur kesalahan asimetris ini dapat dimanfaatkan oleh protokol <em>purification</em> khusus (misal DEJMPS) untuk mempercepat konvergensi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis efisiensi pemurnian pada Bab 11. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Selalu menganggap derau saluran riil bersifat isotropik Werner tanpa mengukur distribusi galat $X, Y, Z$ sesungguhnya.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Ketidaksempurnaan BSM dan Jeda Memori pada Swapping</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan galat dua pasangan EPR, ketidaksempurnaan BSM tengah, serta waktu simpan memori menjadi satu rumus anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan galat dua pasangan EPR, ketidaksempurnaan BSM tengah, serta waktu simpan memori menjadi satu rumus anggaran.</p>
  <h4>Poin bahasan</h4><p>Melakukan analisis sensitivitas untuk mengidentifikasi komponen terlemah dalam satu langkah <em>swapping</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Visibilitas BSM ($p_{\text{BSM}}$); <em>storage decay</em> ($e^{-t_s/T_2}$); parameter dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{\text{total}} = p_1 p_2 p_{\text{BSM}} e^{-t_s/T_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $p_1 = p_2 = 0{,}95$, $p_{\text{BSM}} = 0{,}96$, dan $t_s/T_2 = 0{,}05$ ($e^{-0{,}05} = 0{,}9512$), maka $p_{\text{total}} = 0{,}8241$ ($F_{\text{out}} = 0{,}8681$). Latihan: di antara menaikkan $p_1$ dari $0{,}95$ ke $0{,}98$ atau memangkas $t_s/T_2$ dari $0{,}05$ ke $0{,}02$, mana yang memberi kenaikan $p_{\text{total}}$ lebih besar?</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan seluruh mekanisme derau saling bebas dan tanpa korelasi silang.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman langsung evaluasi eksperimen Bab 9 dan desain node Bab 12. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki kualitas sumber EPR secara ekstrem sambil mengabaikan waktu dekoherensi memori selama menunggu klik BSM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Eksperimen Entanglement Swapping: Pan et al. (1998) dan Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembuktian eksperimental pertama <em>entanglement swapping</em> empat-foton serta lompatan modern ke serat telekomunikasi dan <em>quantum dot</em>.</p>
  <details>
  <summary><h3>A. Desain Eksperimen Empat-Foton Innsbruck (Pan et al., 1998)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembangkitan dua pasangan singlet independen dari satu laser pompa yang memantul bolak-balik di kristal BBO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan deteksi koinsidensi empat-lipat sebagai bukti keterbelitan antara foton 1 dan foton 4.</p>
  <h4>Poin bahasan</h4><p>Dua sumber EPR independen; <em>double-pass</em> BBO; BSM $|\Psi^-\rangle$ pada foton $(2,3)$; analisis polarisasi $(1,4)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola koinsidensi 4-foton $C_{1,2,3,4}$ menguji korelasi $H/V$ dan $D/A$ pada foton $(1,4)$ bersyarat atas klik BSM $|\Psi^-\rangle_{23}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat jalur kedua sumber disinkronkan pada <em>HOM dip</em> ($\Delta t = 0$), visibilitas korelasi polarisasi $(1,4)$ melonjak melampaui ambang klasik, sementara di luar titik tumpang-tindih ($\Delta t \gg \tau_c$) korelasi menghilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Laju koinsidensi empat-foton sangat kecil (orde beberapa kejadian per jam hingga menit) akibat probabilitas generasi ganda SPDC yang rendah. Sebagai contoh terhitung, bila tiap sumber SPDC memiliki peluang lahir $p = 10^{-3}$ per pulsa dan efisiensi deteksi $\eta_d = 0{,}20$ di keempat jalur, probabilitas koinsidensi empat-foton per pulsa adalah $P_4 = p^2 \eta_d^4 = (10^{-3})^2 (0{,}20)^4 = 1{,}6\times 10^{-9}$; pada laser pengulangan $76\,\text{MHz}$, laju kejadiannya hanya $\approx 0{,}12\,\text{Hz}$ (sekitar $7{,}3$ kejadian per menit). Latihan: hitung laju kejadian per menit jika $\eta_d$ ditingkatkan menjadi $0{,}40$.</p>
  <h4>Batas Cakupan</h4><p>Eksperimen 1998 masih berbasis <em>post-selection</em> 4-foton tanpa penyimpanan memori kuantum.</p>
  <h4>Keterkaitan</h4><p>Membuktikan langsung teori Żukowski et al. (1993) pada Bab 7. Rujukan: Pan et al. (1998), Phys. Rev. Lett. 80, 3891, doi:10.1103/PhysRevLett.80.3891.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eksperimen 1998 menggunakan dua laser terpisah jarak jauh; keduanya masih berasal dari satu pulsa laser pompa yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi Dua Sumber Foton Independen Jarak Jauh</h3></summary>
  <p><strong>Catatan:</strong> Membahas lonjakan kesulitan ketika dua sumber EPR berada di laboratorium berbeda dengan laser independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas lonjakan kesulitan ketika dua sumber EPR berada di laboratorium berbeda dengan laser independen.</p>
  <h4>Poin bahasan</h4><p>Menghitung toleransi <em>timing jitter</em> detektor terhadap lebar koherensi foton agar visibilitas interferensi tetap tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laser <em>mode-locked</em> tersinkronisasi; filter spektral sempit; syarat $\tau_c \gg \Delta t_{\text{jitter}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua pulsa Gaussian dengan waktu koherensi $\tau_c$ dan <em>jitter</em> waktu $\sigma_j$, visibilitas teredam oleh faktor $1/\sqrt{1 + 2(\sigma_j/\tau_c)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Agar faktor redaman di atas $0{,}90$, rasio $\sigma_j/\tau_c$ harus ditekan di bawah $0{,}34$; untuk filter telekomunikasi berlebar pita $10\,\text{GHz}$ ($\tau_c \approx 44\,\text{ps}$), dibutuhkan sinkronisasi <em>jitter</em> di bawah $15\,\text{ps}$. Latihan: hitung visibilitas bila $\sigma_j = \tau_c$.</p>
  <h4>Batas Cakupan</h4><p>Pencapaian sinkronisasi sub-10 pikodetik di serat kota membutuhkan sistem <em>White Rabbit</em> atau penguncian jam optik khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat HOM Bab 5 dengan jaringan kota Bab 14. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua sumber SPDC pita lebar ($100\,\text{nm}$) langsung ke dua lokasi terpisah tanpa mempersempit lebar spektral.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Pelanggaran CHSH dan Non-Klasikalitas Pasca Swapping</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan cara menghitung nilai $S_{\text{CHSH}}$ dari 16 konfigurasi sudut polarisasi pada foton 1 dan 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan cara menghitung nilai $S_{\text{CHSH}}$ dari 16 konfigurasi sudut polarisasi pada foton 1 dan 4.</p>
  <h4>Poin bahasan</h4><p>Menghitung signifikansi statistik $\sigma$ terhadap batas lokal realistis $S \le 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut optimal $(0^\circ, 45^\circ)$ dan $(22{,}5^\circ, 67{,}5^\circ)$; galat standar propagasi Poisson $\sigma_S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S = |E(a_1, b_1) - E(a_1, b_2) + E(a_2, b_1) + E(a_2, b_2)| \le 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila data eksperimen melaporkan $S = 2{,}42 \pm 0{,}08$, maka pelanggaran batas klasik mencapai $(2{,}42 - 2)/0{,}08 = 5{,}25\sigma$, menolak model variabel tersembunyi lokal. Latihan: hitung visibilitas Werner efektif $p = S/(2\sqrt{2})$ dari nilai $S = 2{,}42$.</p>
  <h4>Batas Cakupan</h4><p>Dengan <em>post-selection</em>, pelanggaran CHSH tetap menggunakan asumsi <em>fair-sampling</em> sampai seluruh celah deteksi ditutup.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis CHSH teoritis Subbab 8C. Rujukan: Pan et al. (1998), Phys. Rev. Lett. 80, 3891, doi:10.1103/PhysRevLett.80.3891.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim <em>entanglement swapping</em> terbukti secara absolut tanpa menyertakan ketidakpastian statistik pada parameter $S$.</p>
  </details>
  <details>
  <summary><h3>D. Swapping Berbasis Quantum Dot dan Optik Terintegrasi (PIC)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau transisi eksperimen <em>swapping</em> dari meja optik curah (<em>bulk optics</em>) ke chip fotonik silikon/SiN dan <em>quantum dot</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau transisi eksperimen <em>swapping</em> dari meja optik curah (<em>bulk optics</em>) ke chip fotonik silikon/SiN dan <em>quantum dot</em>.</p>
  <h4>Poin bahasan</h4><p>Membandingkan keuntungan stabilitas interferometrik chip terhadap tantangan rugi kopling serat-ke-chip.</p>
  <h4>Definisi &amp; notasi</h4><p>Fotonik terintegrasi (PIC); pemandu gelombang $\text{Si}_3\text{N}_4$; interferensi dua <em>quantum dot</em> terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keuntungan <em>on-chip</em> ialah stabilitas panjang jalur sub-panjang-gelombang tanpa drift meja optik, namun rugi kopling tepi ($2\text{--}4\,\text{dB/facet}$) masih menjadi faktor kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Rugi $3\,\text{dB}$ per <em>facet</em> pada dua foton yang masuk dan keluar chip menambah total $6\,\text{dB}$ ($4\times$ penurunan laju koinsidensi 2-foton dan $16\times$ untuk 4-foton). Latihan: hitung berapa kali lipat laju koinsidensi 4-foton turun bila tiap jalur menderita rugi kopling ekstra $2\,\text{dB}$.</p>
  <h4>Batas Cakupan</h4><p>Sumber <em>quantum dot</em> menjanjikan pengurangan drastis kontaminasi <em>multipair</em> dibanding SPDC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sumber deterministik pada Bab 4. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi chip terintegrasi secara keseluruhan sama tingginya dengan visibilitas internal interferometernya.</p>
  </details>
  <details>
  <summary><h3>E. Dari Swapping Pasif ke Swapping Berbasis Memori Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan keterbatasan fundamental <em>swapping</em> tanpa memori yang membuat laju suksesnya jatuh eksponensial pada banyak segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan fundamental <em>swapping</em> tanpa memori yang membuat laju suksesnya jatuh eksponensial pada banyak segmen.</p>
  <h4>Poin bahasan</h4><p>Merumuskan perubahan penskalaan ketika setiap simpul mampu menyimpan pasangan terbelit yang lebih dulu sukses.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Simultaneous coincidence</em> vs <em>asynchronous swapping</em>; faktor percepatan memori kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa memori: peluang sukses $N$ segmen serentak $\propto p^N$. Dengan memori ideal: waktu tunggu rata-rata turun dari $O(p^{-N})$ ke $O(p^{-1}\log N)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang keberhasilan satu segmen dalam satu percobaan adalah $p = 0{,}01$, tanpa memori $N = 3$ segmen membutuhkan $\sim 10^6$ percobaan; dengan memori ideal cukup $\sim 183$ percobaan—percepatan lebih dari $5000\times$. Latihan: hitung rasio percepatan $p^{-3}$ dibanding $1{,}83/p$ untuk $p = 0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ideal ini belum memasukkan waktu koherensi terbatas $T_2$ memori kuantum.</p>
  <h4>Keterkaitan</h4><p>Menutup blok <em>entanglement swapping</em> (Bab 7–9) dan membuka blok <em>quantum repeater</em> (Bab 10–13). Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menyangka demonstrasi <em>entanglement swapping</em> 4-foton di meja optik otomatis siap dipakai untuk repeater lintas benua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Arsitektur Quantum Repeater (Briegel et al., 1998)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan arsitektur <em>nested quantum repeater</em> yang mengubah redaman eksponensial serat optik menjadi penskalaan polinomial.</p>
  <details>
  <summary><h3>A. Pembagian Jarak dan Penskalaan Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana pembagian tautan panjang menjadi $2^n$ segmen pendek mengatasi batas rugi eksponensial transmisi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembagian tautan panjang menjadi $2^n$ segmen pendek mengatasi batas rugi eksponensial transmisi langsung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan laju distribusi keterbelitan langsung terhadap skema repeater bertingkat $n$ level.</p>
  <h4>Definisi &amp; notasi</h4><p>Segmen dasar $L_0 = L/2^n$; penskalaan <em>nested</em> Briegel et al. (1998); waktu komunikasi klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa repeater, $p_{\text{direct}} = e^{-\alpha L}$ (basis $e$, $\alpha_e \approx 0{,}046\,\text{km}^{-1}$). Dengan $N = 2^n$ segmen paralel dan memori, waktu tunggu rata-rata berskala $O(L \cdot \text{poly}(N))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $L = 800\,\text{km}$ ($160\,\text{dB}$, $\eta = 10^{-16}$), membagi jalur menjadi $N = 8$ segmen ($L_0 = 100\,\text{km}$, $20\,\text{dB}$, $\eta_0 = 10^{-2}$) memangkas kebutuhan sumber daya dari orde $10^{16}$ menjadi ratusan percobaan per segmen. Latihan: hitung rugi per segmen $L_0$ jika $L = 1600\,\text{km}$ dibagi menjadi $16$ segmen sama panjang.</p>
  <h4>Batas Cakupan</h4><p>Rumus penskalaan polinomial mensyaratkan kesalahan gerbang lokal di bawah ambang tertentu (Subbab 10C).</p>
  <h4>Keterkaitan</h4><p>Mengubah degradasi eksponensial Bab 8 menjadi solusi rekayasa jaringan. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>quantum repeater</em> bekerja seperti amplifier optik EDFA yang menggandakan amplitudo cahaya.</p>
  </details>
  <details>
  <summary><h3>B. Alur Bersarang: Distribusi, Pemurnian, dan Swapping</h3></summary>
  <p><strong>Catatan:</strong> Merangkum urutan siklis tiga operasi dasar pada setiap tingkat hierarki $k = 0, 1, \dots, n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan siklis tiga operasi dasar pada setiap tingkat hierarki $k = 0, 1, \dots, n$.</p>
  <h4>Poin bahasan</h4><p>Menyusun diagram keadaan satu siklus tingkat ke-$k$ pada <em>nested repeater</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat $k$: panjang tautan $L_k = 2^k L_0$; tahap distribusi EPR, <em>purification</em>, dan <em>swapping</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap lompatan tingkat menggabungkan dua tautan $L_k$ melalui <em>swapping</em> (menurunkan fidelitas $F \to F_{\text{swap}}$), lalu segera memulihkannya lewat <em>purification</em> ke fidelitas kerja $F_{\text{work}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 3$ tingkat ($8$ segmen dasar $50\,\text{km}$), tingkat 0 membentuk pasangan $50\,\text{km}$, tingkat 1 menghasilkan pasangan $100\,\text{km}$, tingkat 2 menghasilkan $200\,\text{km}$, dan tingkat 3 menghasilkan $400\,\text{km}$. Latihan: berapa banyak tingkat hierarki $n$ diperlukan untuk menjangkau $3200\,\text{km}$ dengan segmen dasar $L_0 = 100\,\text{km}$?</p>
  <h4>Batas Cakupan</h4><p>Pada skema bersarang ini, jumlah memori di setiap simpul harus bertumbuh logaritmik terhadap total jarak ($O(\log L)$).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif <em>purification</em> di Bab 11. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan sehingga melakukan <em>swapping</em> pada seluruh $N$ segmen terlebih dahulu baru mencoba pemurnian ketika fidelitas sudah jatuh di bawah $0{,}5$.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kesalahan Gerbang Lokal dan Ambang Repeater</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi toleransi ketidaksempurnaan operasi gerbang CNOT lokal agar fidelitas tetap dapat dipulihkan pada setiap tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan toleransi ketidaksempurnaan operasi gerbang CNOT lokal agar fidelitas tetap dapat dipulihkan pada setiap tingkat.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan mengapa kesalahan gerbang sekitar $1\%$ menjadi batas atas praktis pada skema repeater generasi pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fidelitas gerbang dua-qubit $p_G$; titik tetap (<em>fixed point</em>) peta rekurensi pemurnian + <em>swapping</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta gabungan konvergen ke fidelitas berguna di atas $1/2$ hanya bila $p_G > p_{\text{th}}$ (untuk Briegel et al. 1998, galat gerbang $\epsilon_G = 1 - p_G \lesssim 1\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika galat gerbang lokal $\epsilon_G = 0{,}005$ ($0{,}5\%$), fidelitas kerja stabil tetap jauh di atas $0{,}90$. Bila $\epsilon_G = 0{,}05$ ($5\%$), setiap upaya pemurnian justru memperburuk fidelitas. Latihan: jelaskan mengapa <em>repeater</em> tidak membutuhkan ambang seketat komputer kuantum universal ($\sim 0{,}1\text{--}1\%$ tanpa <em>code distance</em> besar).</p>
  <h4>Batas Cakupan</h4><p>Ambang tepat bergantung pada protokol pemurnian (BBPSSW vs DEJMPS) dan model kesalahan asimetris.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan kajian ambang QEC pada Buku 11. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Mengira repeater dapat mengatasi galat gerbang lokal sebesar $10\%$ cukup dengan memperbanyak putaran pemurnian.</p>
  </details>
  <details>
  <summary><h3>D. Tiga Generasi Quantum Repeater (1G, 2G, 3G)</h3></summary>
  <p><strong>Catatan:</strong> Memilah tiga arsitektur repeater berdasarkan cara menangani rugi saluran dan galat operasi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga arsitektur repeater berdasarkan cara menangani rugi saluran dan galat operasi lokal.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kebutuhan memori, kecepatan laju kunci, dan tingkat kesulitan teknologi dari 1G hingga 3G.</p>
  <h4>Definisi &amp; notasi</h4><p>1G (<em>heralded entanglement + purification</em>); 2G (<em>heralded loss + QEC error</em>); 3G (<em>all-photonic QEC one-way</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu siklus 1G dan 2G dibatasi oleh waktu bolak-balik komunikasi klasik $2L/c$; 3G menghindari menunggu sinyal balik dengan mengkodekan foton dalam kode QEC toleran rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $L = 1000\,\text{km}$, waktu bolak-balik serat adalah $2L/v_g = 2\times 10^6 / (2\times 10^8) = 10\,\text{ms}$, sehingga 1G tanpa multiplexing dibatasi laju maksimum $\sim 100\,\text{Hz}$. Latihan: hitung batas laju akibat waktu bolak-balik klasik pada $L = 2000\,\text{km}$.</p>
  <h4>Batas Cakupan</h4><p>Generasi 3G menghilangkan kebutuhan memori materi berwaktu simpan panjang, tetapi menuntut pembangkitan <em>cluster state</em> multi-foton dalam jumlah besar.</p>
  <h4>Keterkaitan</h4><p>Menempatkan seluruh konsep buku pada peta jalan teknologi repeater modern. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap repeater generasi ke-3 sudah lebih matang dan mudah dibangun daripada generasi ke-1.</p>
  </details>
  <details>
  <summary><h3>E. Multiplexing Temporal, Spektral, dan Spasial</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara menaikkan laju efektif repeater 1G ribuan kali lipat melalui upaya paralel pada banyak mode sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan cara menaikkan laju efektif repeater 1G ribuan kali lipat melalui upaya paralel pada banyak mode sekaligus.</p>
  <h4>Poin bahasan</h4><p>Menghitung peningkatan probabilitas sukses per siklus bila $M$ mode paralel dioperasikan serentak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Multiplexing</em> $M$ mode; probabilitas total $P_M = 1 - (1 - p_0)^M \approx 1 - e^{-Mp_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satu mode memiliki peluang sukses $p_0 = 10^{-3}$ per upaya, menjalankan $M = 1000$ mode spektral/temporal paralel mengangkat peluang sukses siklus menjadi $1 - e^{-1} \approx 63{,}2\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan <em>multiplexing</em> $M = 500$ pada $p_0 = 2\times 10^{-3}$, laju keberhasilan efektif per siklus mendekati $63{,}2\%$ tanpa harus menambah panjang serat. Latihan: berapa banyak mode $M$ diperlukan agar $P_M \ge 90\%$ bila $p_0 = 5\times 10^{-3}$?</p>
  <h4>Batas Cakupan</h4><p><em>Multiplexing</em> membutuhkan <em>switch</em> optik cepat dan memori multi-mode berefisiensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke kebutuhan memori kuantum multi-mode di Bab 13. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P_M = M \cdot p_0$ secara linier tanpa batas sehingga menghasilkan peluang di atas $100\%$.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Skema Twin-Field QKD dan Quantum Repeater Sejati</h3></summary>
  <p><strong>Catatan:</strong> Memilah batas kemampuan TF-QKD yang melampaui PLOB tanpa memori terhadap <em>quantum repeater</em> yang mampu memindahkan keadaan kuantum sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas kemampuan TF-QKD yang melampaui PLOB tanpa memori terhadap <em>quantum repeater</em> yang mampu memindahkan keadaan kuantum sembarang.</p>
  <h4>Poin bahasan</h4><p>Menyusun kriteria kapan jaringan cukup memakai TF-QKD dan kapan wajib membangun <em>quantum repeater</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>TF-QKD (hanya distribusi kunci, penskalaan $\sqrt{\eta}$); <em>repeater</em> (distribusi <em>ebit</em>, penskalaan polinomial jarak).</p>
  <h4>Rumus &amp; prosedur</h4><p>TF-QKD membagi jarak menjadi $2$ lengan ($\sqrt{\eta}$); <em>repeater</em> membagi jarak menjadi $2^n$ segmen sehingga melampaui $\sqrt{\eta}$ pada jarak ribuan kilometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $L = 600\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$), TF-QKD masih dibatasi rugi setengah jalan $60\,\text{dB}$ ($\sqrt{\eta} = 10^{-6}$), sedangkan repeater 6-segmen menghadapi rugi hanya $20\,\text{dB}$ ($10^{-2}$) per segmen. Latihan: hitung perbandingan $\sqrt{\eta}$ terhadap rugi satu segmen repeater jika $L = 1000\,\text{km}$ dibagi $10$ segmen.</p>
  <h4>Batas Cakupan</h4><p>TF-QKD tetap jauh lebih matang secara komersial saat ini untuk aplikasi QKD antarkota (lihat Buku 12 Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan antara Buku 12 (QKD) dan Buku 13 (teleportasi & repeater). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyebut TF-QKD sebagai <em>quantum repeater</em> sejati yang mampu mendukung komputasi kuantum terdistribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Entanglement Purification dan Distilasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode mengekstrak pasangan Bell berfidelitas tinggi dari banyak salinan pasangan berderau menggunakan operasi lokal dan komunikasi klasik (LOCC).</p>
  <details>
  <summary><h3>A. Protokol BBPSSW untuk Keadaan Werner</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan peta pembaruan fidelitas satu putaran pemurnian dua-ke-satu berbasis gerbang CNOT bilateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan peta pembaruan fidelitas satu putaran pemurnian dua-ke-satu berbasis gerbang CNOT bilateral.</p>
  <h4>Poin bahasan</h4><p>Menentukan syarat konvergensi $F > 1/2$ dan menghitung probabilitas keberhasilan pasca-pengukuran paritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol Bennett–Brassard–Popescu–Schumacher–Smolin–Wootters (BBPSSW); <em>bilateral CNOT</em>; <em>Werner twirling</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F' = \frac{F^2 + \frac{1}{9}(1-F)^2}{F^2 + \frac{2}{3}F(1-F) + \frac{5}{9}(1-F)^2}$, dengan peluang sukses $P_{\text{succ}} = F^2 + \frac{2}{3}F(1-F) + \frac{5}{9}(1-F)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua pasangan awal memiliki $F = 0{,}70$, maka $F' = (0{,}49 + 0{,}01)/(0{,}49 + 0{,}14 + 0{,}05) = 0{,}50/0{,}68 \approx 0{,}7353$ dengan peluang sukses $68\%$. Pada $F = 0{,}50$, $F' = 0{,}50$ (titik tetap tak stabil). Latihan: hitung $F'$ dan $P_{\text{succ}}$ setelah satu putaran BBPSSW dimulai dari $F = 0{,}80$.</p>
  <h4>Batas Cakupan</h4><p>BBPSSW selalu membuang sekurangnya setengah pasangan (dan lebih banyak lagi saat gagal), serta menuntut komunikasi klasik dua arah.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pelengkap <em>entanglement swapping</em> pada siklus repeater Bab 10. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan BBPSSW pada pasangan dengan $F = 0{,}40$ sambil mengharapkan fidelitas naik; nyatanya fidelitas justru merosot.</p>
  </details>
  <details>
  <summary><h3>B. Protokol DEJMPS dan Keunggulan Tanpa Twirling</h3></summary>
  <p><strong>Catatan:</strong> Menimbang efisiensi protokol Deutsch et al. (DEJMPS) terhadap BBPSSW pada keadaan Bell-diagonal umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi protokol Deutsch et al. (DEJMPS) terhadap BBPSSW pada keadaan Bell-diagonal umum.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan bagaimana rotasi lokal $R_x(\pm\pi/2)$ memusatkan komponen galat dominan sebelum CNOT bilateral.</p>
  <h4>Definisi &amp; notasi</h4><p>Rotasi lokal awal $R_x(+\pi/2)$ di Alice dan $R_x(-\pi/2)$ di Bob; konvergensi lebih cepat dari BBPSSW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dari BBPSSW yang menghapus struktur asimetri via <em>twirling</em>, DEJMPS mempertahankan korelasi fase/bit sehingga membutuhkan lebih sedikit putaran distilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua pasangan awal berfidelitas $F = 0{,}75$ dengan komponen <em>dephasing</em> dominan, satu putaran DEJMPS mengangkat fidelitas jauh lebih cepat dibanding BBPSSW menuju $> 0{,}85$. Sebagai contoh terhitung, untuk dua pasangan identik dengan galat <em>dephasing</em> murni ($A = 0{,}75$, $B = 0{,}25$, $C = D = 0$), satu putaran DEJMPS memberi normalisasi $N = A^2 + B^2 = 0{,}5625 + 0{,}0625 = 0{,}625$ sehingga fidelitas melonjak menjadi $F' = A^2/N = 0{,}5625/0{,}625 = 0{,}90$. Latihan: jelaskan satu alasan praktis mengapa DEJMPS lebih disukai daripada BBPSSW pada sistem ion/NV nyata.</p>
  <h4>Batas Cakupan</h4><p>Penerapan DEJMPS memerlukan pemetaan koefisien keempat elemen diagonal Bell yang akurat.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 11A untuk derau non-isotropik (Subbab 8D). Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>twirling</em> Werner secara tidak sengaja pada data derau terarah sehingga membuang informasi berharga.</p>
  </details>
  <details>
  <summary><h3>C. Skema Entanglement Pumping vs Nested Purification</h3></summary>
  <p><strong>Catatan:</strong> Menimbang kebutuhan jumlah qubit memori antara pemurnian <em>nested</em> ($2^k$ pasangan) dan <em>entanglement pumping</em> (cukup 2 memori).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan jumlah qubit memori antara pemurnian <em>nested</em> ($2^k$ pasangan) dan <em>entanglement pumping</em> (cukup 2 memori).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa <em>pumping</em> mencapai batas atas fidelitas lebih rendah saat gerbang lokal tidak sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Nested purification</em> (simetri 2 pasangan identik); <em>entanglement pumping</em> (1 pasangan lama + 1 pasangan segar $F_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada <em>pumping</em> dengan gerbang sempurna, fidelitas terus naik menuju 1; dengan gerbang berderau, titik tetap maksimum $F_{\max}$ lebih rendah dibanding skema simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Repeater kecil dengan hanya $2$ qubit memori per segmen (seperti eksperimen awal NV-center) wajib memakai <em>entanglement pumping</em> meski konvergensinya lebih lambat. Latihan: sebutkan satu keunggulan perangkat keras utama dari <em>entanglement pumping</em>.</p>
  <h4>Batas Cakupan</h4><p>Dalam analisis Briegel et al. (1998), <em>pumping</em> berperan penting menekan biaya perangkat keras lokal.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada analisis sumber daya Bab 12. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>entanglement pumping</em> membutuhkan jumlah memori eksponensial terhadap jumlah putaran pemurnian.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Sumber Daya dan Rasio Hasil Distilasi (Yield)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi rata-rata jumlah pasangan mentah yang habis terpakai untuk memproduksi satu pasangan Bell berfidelitas target $F_{\text{target}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata jumlah pasangan mentah yang habis terpakai untuk memproduksi satu pasangan Bell berfidelitas target $F_{\text{target}}$.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi <em>overhead</em> waktu saat beberapa putaran pemurnian dijalankan berturut-turut.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konsumsi $C_k = (2 / P_{\text{succ},k}) C_{k-1}$; <em>distillable entanglement</em> $E_D(\rho)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap putaran memerlukan $2$ pasangan dan sukses dengan peluang $P_{\text{succ}} \approx 0{,}7$, maka untuk $3$ putaran dibutuhkan rata-rata $(2/0{,}7)^3 \approx 23{,}3$ pasangan mentah per 1 pasangan murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Konsumsi yang berlipat ganda cepat ini menjadi alasan mengapa kualitas pasangan awal $F_0$ yang baik ($> 0{,}90$) sangat berharga dalam menghemat total laju repeater. Latihan: hitung rata-rata pasangan mentah untuk $2$ putaran pemurnian jika $P_{\text{succ}} = 0{,}80$ tiap putaran.</p>
  <h4>Batas Cakupan</h4><p>Batas teoretis atas <em>yield</em> asimptotik dibatasi oleh <em>distillable entanglement</em> $E_D(\rho) \le 1 - h_2(F)$ untuk keadaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori distilasi dengan total laju jaringan pada Bab 12. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $1/P_{\text{succ}}$ saat menghitung biaya pasangan mentah untuk $k$ putaran distilasi.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Distilasi Keterbelitan dengan Koreksi Kesalahan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan ekuivalensi antara protokol pemurnian dua-arah (LOCC) dan kode koreksi kesalahan CSS satu-arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan ekuivalensi antara protokol pemurnian dua-arah (LOCC) dan kode koreksi kesalahan CSS satu-arah.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan kapan repeater bergeser dari pemurnian probabilistik (1G) ke kode QEC deterministik (2G).</p>
  <h4>Definisi &amp; notasi</h4><p>Dualisme Bennett et al. (1996): 2-way hashing/BBPSSW vs 1-way CSS encoding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu arah koreksi CSS menghapus kebutuhan komunikasi bolak-balik antar-stasiun selama tahap koreksi kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fidelitas saluran cukup tinggi sehingga kode CSS kecil (mis. kode Steane 7-qubit di Buku 11) mampu mengoreksi galat secara langsung, waktu siklus repeater generasi ke-2 turun drastis karena tidak perlu menunggu pengumuman gagal/sukses pemurnian. Latihan: sebutkan satu syarat kualitas gerbang yang membuat 2G unggul atas 1G.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi detail kode CSS/surface code tetap dirujuk ke Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 11 (QEC) dengan evolusi generasi repeater di Buku 13. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemurnian LOCC dua-arah dan QEC satu-arah sebagai dua konsep matematika tanpa kaitan sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisis Kinerja, Laju Kunci, dan Anggaran Galat Repeater</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun model kuantitatif lengkap untuk menghitung laju produksi pasangan terbelit ujung-ke-ujung (<em>ebit/s</em>) dan membandingkannya terhadap batas repeaterless PLOB.</p>
  <details>
  <summary><h3>A. Perhitungan Waktu Tunggu Rata-Rata pada Rantai Repeater</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan rumus ekspektasi waktu menghasilkan 1 pasangan Bell pada dua tautan paralel menggunakan faktor harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus ekspektasi waktu menghasilkan 1 pasangan Bell pada dua tautan paralel menggunakan faktor harmonik.</p>
  <h4>Poin bahasan</h4><p>Menghitung percepatan faktor $3/2$ dibanding perkiraan naif $2/p_0$ ketika kedua segmen memiliki memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi geometrik maksimum dua variabel acak: $\mathbb{E}[\max(T_1, T_2)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua segmen identik berpeluang sukses $p_0$, $\mathbb{E}[\max(T_1, T_2)] = \frac{1}{p_0} + \frac{1}{p_0} - \frac{1}{2p_0 - p_0^2} \approx \frac{3}{2 p_0}$ untuk $p_0 \ll 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p_0 = 0{,}01$, tanpa menunggu paralel waktu rata-ratanya $200$ siklus; dengan kedua segmen dijalankan paralel dan disimpan di memori, waktu rata-rata turun menjadi $150$ siklus ($1{,}5\times$ bukan $2\times$ lebih lama dari 1 segmen). Latihan: hitung $\mathbb{E}[\max(T_1, T_2)]$ untuk $p_0 = 0{,}02$ dengan rumus eksak.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan memori ideal tanpa <em>cut-off time</em> pembuangan pasangan kedaluwarsa.</p>
  <h4>Keterkaitan</h4><p>Memformalkan klaim percepatan memori Subbab 9E. Rujukan: Briegel et al. (1998), Phys. Rev. Lett. 81, 5932, doi:10.1103/PhysRevLett.81.5932.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata $1/p_0$ untuk dua segmen paralel seolah keduanya selalu selesai pada waktu yang persis sama.</p>
  </details>
  <details>
  <summary><h3>B. Kebijakan Cut-Off Time pada Memori Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dilema membuang pasangan terbelit tua dari memori untuk menjaga fidelitas ujung tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dilema membuang pasangan terbelit tua dari memori untuk menjaga fidelitas ujung tetap tinggi.</p>
  <h4>Poin bahasan</h4><p>Mengoptimalkan ambang waktu simpan maksimum $t_{\text{cut}}$ agar produk laju-fidelitas (<em>secret key rate</em>) maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter <em>cut-off</em> $t_{\text{cut}}$; <em>trade-off</em> laju vs fidelitas; laju kunci rahasia $R_{\text{key}} = R_{\text{ent}} \cdot r(F)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat segmen 1 menunggu segmen 2 melampaui $t_{\text{cut}}$, segmen 1 di-reset agar tidak merusak fidelitas hasil <em>swapping</em> menjadi di bawah ambang kunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $T_2 = 10\,\text{ms}$, menetapkan $t_{\text{cut}} = 2\,\text{ms}$ menjaga peluruhan $e^{-2/10} \approx 0{,}819$ (fidelitas terjaga), sementara membuang $t_{\text{cut}}$ hingga $20\,\text{ms}$ menaikkan laju <em>raw</em> tetapi menjatuhkan laju kunci rahasia menjadi nol. Latihan: hitung faktor peluruhan $e^{-t_{\text{cut}}/T_2}$ bila $t_{\text{cut}} = 0{,}5\,\text{ms}$ dan $T_2 = 5\,\text{ms}$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi $t_{\text{cut}}$ sangat bergantung pada nilai $p_0$, $T_2$, dan panjang jarak tiap segmen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas <em>dephasing</em> Subbab 3E dengan manajemen operasional simpul. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan pasangan terbelit selama mungkin demi memperbesar laju hitung mentah meski fidelitasnya sudah tidak berguna.</p>
  </details>
  <details>
  <summary><h3>C. Batas Repeaterless PLOB sebagai Tolok Ukur Wajib</h3></summary>
  <p><strong>Catatan:</strong> Mengukur titik jarak <em>crossover</em> ketika rantai <em>quantum repeater</em> benar-benar melampaui transmisi serat langsung tanpa repeater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai titik jarak <em>crossover</em> ketika rantai <em>quantum repeater</em> benar-benar melampaui transmisi serat langsung tanpa repeater.</p>
  <h4>Poin bahasan</h4><p>Menghitung rasio $R_{\text{rep}} / C_{\text{PLOB}}$ pada jarak $L = 300\text{--}1000\,\text{km}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kapasitas PLOB: $C_{\text{PLOB}}(\eta) = -\log_2(1 - \eta)$; <em>repeater advantage</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada serat $0{,}2\,\text{dB/km}$, setiap tambahan $100\,\text{km}$ memangkas batas PLOB sebesar dua orde besaran ($10^{-2}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Di $L = 600\,\text{km}$ ($120\,\text{dB}$), batas PLOB hanya $1{,}44\times 10^{-12}\,\text{bit/pulsa}$; repeater 4-segmen dengan <em>multiplexing</em> sanggup melampauinya jauh apabila efisiensi antarmuka memadai. Latihan: hitung $C_{\text{PLOB}}$ dalam bps untuk $L = 300\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$) pada laju detak $1\,\text{GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Pada jarak pendek ($< 200\,\text{km}$), transmisi langsung atau TF-QKD (Buku 12 Bab 13) umumnya tetap jauh lebih cepat daripada repeater 1G saat ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tolok ukur Buku 12 dengan evaluasi performa Buku 13. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sebuah eksperimen repeater telah 'mengalahkan transmisi langsung' hanya dari perbandingan ke serat lossy tanpa menguji terhadap batas PLOB.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Kesalahan Sistem dan Analisis Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Merancang tabel anggaran galat ujung-ke-ujung yang menggabungkan rugi kopling, efisiensi konversi frekuensi, fidelitas BSM, dan dekoreherensi memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel anggaran galat ujung-ke-ujung yang menggabungkan rugi kopling, efisiensi konversi frekuensi, fidelitas BSM, dan dekoreherensi memori.</p>
  <h4>Poin bahasan</h4><p>Menentukan parameter perangkat keras mana yang paling mendesak ditingkatkan terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi <em>quantum frequency conversion</em> (QFC); rugi kopling serat; anggaran <em>uptime</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total peluang sukses satu segmen: $p_0 = \eta_{\text{emit}}^2 \eta_{\text{QFC}}^2 \eta_{\text{fiber}} \eta_{\text{mem}}^2 \eta_{\text{det}}^2 \cdot p_{\text{BSM}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan kuadrat pada efisiensi pengirim/penerima: menaikkan $\eta_{\text{QFC}}$ dari $0{,}3$ ke $0{,}6$ melipatgandakan $p_0$ sebesar $4\times$! Ini menjelaskan mengapa efisiensi kopling sering menjadi leher botol lebih besar daripada redaman serat pendek. Latihan: hitung kenaikan $p_0$ jika $\eta_{\text{det}}$ naik dari $0{,}50$ ke $0{,}90$ pada kedua sisi BSM.</p>
  <h4>Batas Cakupan</h4><p>Model sensitivitas memudahkan alokasi riset antara perbaikan optik, QFC, dan memori.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi perangkat keras memori Bab 13. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan anggaran hanya pada penurunan redaman serat ($0{,}20 \to 0{,}16\,\text{dB/km}$) sambil mengabaikan rugi QFC $5\,\text{dB}$ di setiap simpul.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Laju Kunci Kuantum (E91/BB84) di Atas Jaringan Repeater</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi QBER dan laju kunci rahasia per pasangan terbelit yang dihasilkan oleh rantai repeater.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung QBER dan laju kunci rahasia per pasangan terbelit yang dihasilkan oleh rantai repeater.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan fidelitas singlet $F$ ke dalam QBER efektif dan laju ekstraksi Shor–Preskill.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan Werner–QBER: $Q = \frac{2(1-F)}{3}$; laju rahasia per pasangan $r(F) = \max(0, 1 - 2h_2(Q))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat $Q < 11\%$ ekuivalen dengan fidelitas pasangan ujung repeater minimal $F > 1 - \frac{3}{2}(0{,}11) = 0{,}835$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika repeater menghasilkan pasangan ujung pada $R_{\text{ent}} = 10\,\text{Hz}$ dengan $F = 0{,}91$ ($Q = 6\%$, $h_2 \approx 0{,}3274$), maka laju kunci rahasia adalah $10 \times (1 - 0{,}6549) \approx 3{,}45\,\text{bps}$. Latihan: hitung laju kunci rahasia bila $R_{\text{ent}} = 100\,\text{Hz}$ dan $F = 0{,}94$.</p>
  <h4>Batas Cakupan</h4><p>Untuk <em>Device-Independent QKD</em> di atas repeater, syarat fidelitas jauh lebih ketat (di atas $\sim 0{,}94$ tanpa <em>heralding</em> tambahan).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hasil akhir Buku 13 kembali ke metrik keamanan QKD Buku 12. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju produksi pasangan terbelit mentah ($R_{\text{ent}}$) langsung dengan laju kunci rahasia aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Memori Kuantum dan Antarmuka Materi–Cahaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknologi penyimpanan sementara keadaan kuantum yang memungkinkan sinkronisasi <em>asynchronous entanglement swapping</em> serta konversi panjang gelombang ke pita telekomunikasi.</p>
  <details>
  <summary><h3>A. Lima Metrik Kunci Kinerja Memori Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan parameter teknis wajib yang dibandingkan lintas platform memori kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan parameter teknis wajib yang dibandingkan lintas platform memori kuantum.</p>
  <h4>Poin bahasan</h4><p>Menentukan apakah suatu platform memori memenuhi syarat waktu simpan, efisiensi, dan fidelitas untuk jarak repeater tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi baca-tulis ($\eta_{\text{mem}}$); waktu simpan ($T_2$); fidelitas ($F$); lebar pita (<em>bandwidth</em>); kapasitas <em>multimode</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Produk waktu-lebar-pita (<em>time-bandwidth product</em>): $B \cdot T_2$, menentukan seberapa banyak upaya distribusi EPR dapat dilakukan sebelum memori memudar.</p>
  <h4>Contoh &amp; latihan</h4><p>Memori dengan $T_2 = 10\,\text{ms}$ dan <em>bandwidth</em> $B = 10\,\text{MHz}$ memiliki produk $B\cdot T_2 = 10^5$, jauh melampaui memori ber-$T_2 = 1\,\mu\text{s}$ pada <em>bandwidth</em> sama. Latihan: hitung produk $B\cdot T_2$ untuk ansambel atom dengan $T_2 = 1\,\text{ms}$ dan $B = 100\,\text{MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu platform pun yang saat ini unggul di kelima metrik sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyediakan parameter operasional memori untuk Subbab 12B–12D. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menilai keunggulan memori kuantum hanya dari rekor waktu simpan $T_2$ tanpa memeriksa efisiensi baca-tulis $\eta_{\text{mem}}$.</p>
  </details>
  <details>
  <summary><h3>B. Ansambel Atom Dingin, Kristal Rare-Earth, dan AFC</h3></summary>
  <p><strong>Catatan:</strong> Menimbang penyimpanan kolektif berbasis <em>Electromagnetically Induced Transparency</em> (EIT) dan <em>Atomic Frequency Comb</em> (AFC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penyimpanan kolektif berbasis <em>Electromagnetically Induced Transparency</em> (EIT) dan <em>Atomic Frequency Comb</em> (AFC).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan keunggulan kapasitas <em>multimode</em> temporal tinggi pada memori kristal <em>rare-earth</em> (mis. $\text{Eu}^{3+}/\text{Pr}^{3+}$).</p>
  <h4>Definisi &amp; notasi</h4><p>AFC (<em>Atomic Frequency Comb</em>); EIT; <em>spin-wave storage</em>; kapasitas penyimpanan ratusan mode temporal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu tunda gema (<em>echo time</em>) AFC ditentukan oleh jarak gigi sisir frekuensi $\Delta_f$: $t_{\text{echo}} = 1/\Delta_f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sisir frekuensi memiliki spasi gigi $\Delta_f = 1\,\text{MHz}$, gema foton dipancarkan ulang secara deterministik setelah $t_{\text{echo}} = 1\,\mu\text{s}$, memungkinkan puluhan pulsa disimpan serentak dalam satu kristal. Latihan: hitung spasi gigi $\Delta_f$ yang dibutuhkan agar $t_{\text{echo}} = 20\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Kristal <em>rare-earth</em> umumnya bekerja pada suhu kriogenik $\sim 1{,}5\text{--}4\,\text{K}$ dan sering membutuhkan konversi frekuensi menuju $1550\,\text{nm}$.</p>
  <h4>Keterkaitan</h4><p>Mendukung teknik <em>multiplexing</em> Bab 10E. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memori AFC bawaan sudah mampu menyimpan pulsa secara <em>on-demand</em> tanpa tahap transfer ke <em>spin-wave</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pusat NV Intan dan Simpul Memori Multi-Qubit</h3></summary>
  <p><strong>Catatan:</strong> Meninjau arsitektur pusat <em>Nitrogen-Vacancy</em> (NV) di intan yang memadukan spin elektron (antarmuka optik) dengan spin inti $^{13}\text{C}$ (memori panjang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau arsitektur pusat <em>Nitrogen-Vacancy</em> (NV) di intan yang memadukan spin elektron (antarmuka optik) dengan spin inti $^{13}\text{C}$ (memori panjang).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa spin $^{13}\text{C}$ memungkinkan <em>entanglement swapping</em> dan <em>purification</em> tiga-simpul di jaringan kota Delft.</p>
  <h4>Definisi &amp; notasi</h4><p>Spin elektron NV; spin inti $^{13}\text{C}$ terkopel <em>hyperfine</em>; <em>optical readout</em>; <em>nuclear memory</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Spin elektron menghubungkan simpul ke serat optik pada $637\,\text{nm}$ (dikonversi ke $1588\,\text{nm}$ via QFC), sedangkan spin inti $^{13}\text{C}$ menyimpan keadaan selama detik tanpa terganggu pulsa optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencapaian 3-simpul Delft membuktikan <em>entanglement swapping</em> deterministik di simpul tengah untuk menghasilkan keterbelitan antar dua simpul ujung yang tidak terhubung langsung. Latihan: jelaskan pembagian peran antara spin elektron dan spin inti $^{13}\text{C}$ pada simpul NV.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan struktur pita elektronik dan fabrikasi intan berada pada ruang lingkup Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori repeater Bab 10 dengan eksperimen jaringan kota Bab 14. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyangka foton $637\,\text{nm}$ langsung dapat dikirim puluhan kilometer di serat telekomunikasi standar tanpa konversi frekuensi.</p>
  </details>
  <details>
  <summary><h3>D. Ion Terjebak dan Atom Netral dalam Rongga Optik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau platform qubit memori berfidelitas gerbang tertinggi yang dipasangkan dengan rongga <em>Finesse</em> tinggi untuk ekstraksi foton terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau platform qubit memori berfidelitas gerbang tertinggi yang dipasangkan dengan rongga <em>Finesse</em> tinggi untuk ekstraksi foton terarah.</p>
  <h4>Poin bahasan</h4><p>Membandingkan efisiensi pengumpulan foton <em>Purcell-enhanced</em> terhadap kecepatan siklus entangling.</p>
  <h4>Definisi &amp; notasi</h4><p>Rongga Fabry-Pérot mikro; efek Purcell; ion $\text{Ca}^+/\text{Yb}^+$; atom netral $\text{Rb}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kooperativitas rongga $C = g^2 / (\kappa \gamma)$ menentukan efisiensi ekstraksi foton menuju serat optik sebesar $\eta_{\text{ext}} \approx \frac{2C}{2C+1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kooperativitas $C = 5$, efisiensi ekstraksi teoretis mencapai $10/11 \approx 90{,}9\%$, mengatasi hambatan radiasi isotropik ruang bebas. Latihan: hitung efisiensi ekstraksi $\eta_{\text{ext}}$ apabila kooperativitas naik menjadi $C = 10$.</p>
  <h4>Batas Cakupan</h4><p>Kendala utama ion terjebak dalam rongga ialah kebutuhan menjaga cermin dielektrik bebas muatan listrik permukaan dan stabilisasi panjang rongga nanometer.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan platform perangkat keras pada Buku 14. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap atom netral tunggal tanpa rongga mampu memancarkan foton tunggal langsung ke inti serat optik dengan efisiensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Quantum Frequency Conversion (QFC) ke Pita Telekomunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konversi panjang gelombang foton dari emisi memori ($\sim 600\text{--}900\,\text{nm}$) ke C-band ($1550\,\text{nm}$) tanpa merusak keterbelitannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan konversi panjang gelombang foton dari emisi memori ($\sim 600\text{--}900\,\text{nm}$) ke C-band ($1550\,\text{nm}$) tanpa merusak keterbelitannya.</p>
  <h4>Poin bahasan</h4><p>Menghitung pergeseran frekuensi pompa <em>difference-frequency generation</em> (DFG) dan syarat <em>noise-free conversion</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pandu gelombang PPLN; DFG: $1/\lambda_{\text{tel}} = 1/\lambda_{\text{sig}} - 1/\lambda_{\text{pump}}$; <em>anti-Stokes Raman noise</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konservasi energi DFG memastikan status polarisasi atau <em>time-bin</em> tetap terbelit selama tidak ada derau latar dari laser pompa kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengonversi foton NV ($\lambda_{\text{sig}} = 637\,\text{nm}$) ke pita telekomunikasi ($\lambda_{\text{tel}} = 1588\,\text{nm}$), dibutuhkan laser pompa dengan $1/\lambda_{\text{pump}} = 1/637 - 1/1588 \Rightarrow \lambda_{\text{pump}} \approx 1064\,\text{nm}$! Latihan: hitung panjang gelombang pompa DFG untuk mengonversi foton $\lambda_{\text{sig}} = 780\,\text{nm}$ (Rubidium) ke $\lambda_{\text{tel}} = 1550\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Efisiensi konversi ujung-ke-ujung QFC saat ini berada di kisaran $30\text{--}60\%$ termasuk rugi penyaringan spektral.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung efisiensi QFC dengan anggaran laju Bab 12D. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengira konversi panjang gelombang menggunakan penguat elektronik klasik akan mempertahankan keadaan kuantum foton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Teleportasi Jarak Jauh: Serat Kota dan Satelit Micius</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lompatan teleportasi kuantum keluar laboratorium menuju jarak ratusan kilometer serat kota dan 1400 km ruang bebas satelit-ke-darat.</p>
  <details>
  <summary><h3>A. Teleportasi Jarak Jauh di Serat Optik Metropolitan</h3></summary>
  <p><strong>Catatan:</strong> Membedah tantangan sinkronisasi jam, kompensasi <em>drift</em> polarisasi, dan <em>chromatic dispersion</em> pada teleportasi serat lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tantangan sinkronisasi jam, kompensasi <em>drift</em> polarisasi, dan <em>chromatic dispersion</em> pada teleportasi serat lapangan.</p>
  <h4>Poin bahasan</h4><p>Membandingkan rancangan eksperimen teleportasi serat kota menggunakan enkoding <em>time-bin</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan serat lapangan Calgary/Hefei; kompensasi <em>delay</em> termal; BSM di simpul tengah (<em>mid-point</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan rambat grup di serat ($v_g \approx 2\times 10^8\,\text{m/s}$) berubah terhadap suhu sekitar $\sim 40\,\text{ps/(km}\cdot\text{K)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $10\,\text{km}$, perubahan suhu tanah $1\,\text{K}$ menggeser waktu tiba foton sebesar $400\,\text{ps}$—cukup menghancurkan tumpang-tindih HOM pulsa puluhan pikodetik bila tidak dikompensasi aktif. Latihan: hitung pergeseran waktu tiba pada serat $25\,\text{km}$ untuk perubahan suhu $0{,}5\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Sistem pelacakan waktu aktif menggunakan pulsa referensi klasik yang di-multiplex secara panjang gelombang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat koherensi Bab 5 & 9 dengan implementasi luar ruang. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan panjang optik serat bawah tanah bersifat statis sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>B. Eksperimen Teleportasi Uplink Bumi-ke-Satelit Micius (Ren et al., 2017)</h3></summary>
  <p><strong>Catatan:</strong> Membedah pencapaian teleportasi foton dari stasiun bumi Ngari (Tibet) ke satelit Micius hingga jarak $1400\,\text{km}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedah pencapaian teleportasi foton dari stasiun bumi Ngari (Tibet) ke satelit Micius hingga jarak $1400\,\text{km}$.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan alasan dipilihnya konfigurasi <em>uplink</em> (sumber EPR + BSM di bumi, hanya foton 3 yang naik ke satelit).</p>
  <h4>Definisi &amp; notasi</h4><p>Stasiun Ngari ($> 5000\,\text{m}$ mdpl untuk menekan atmosfer); jarak miring $500\text{--}1400\,\text{km}$; laju pulsa $76\,\text{MHz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fidelitas rata-rata enam keadaan polarisasi ($H, V, D, A, R, L$) dilaporkan mencapai $0{,}80 \pm 0{,}01$, melampaui batas klasik $2/3$ dengan signifikansi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melalui konfigurasi <em>uplink</em>, seluruh perangkat berat sumber SPDC dan BSM tetap di bumi sementara satelit hanya membawa teleskop penerima ringan dan detektor. Latihan: hitung jarak dalam $\sigma$ antara fidelitas $0{,}80 \pm 0{,}01$ terhadap batas klasik $2/3 \approx 0{,}6667$.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>uplink</em> lebih rentan terhadap turbulensi atmosfer awal dibandingkan <em>downlink</em> QKD pada Buku 12 Bab 17.</p>
  <h4>Keterkaitan</h4><p>Puncak evolusi eksperimen teleportasi fotonik ruang bebas. Rujukan: Ren et al. (2017), Nature 549, 70–73, doi:10.1038/nature23675.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan teleportasi <em>uplink</em> Ren et al. (2017) dengan <em>downlink</em> QKD Liao et al. (2017) pada misi Micius yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Rugi Tautan dan Turbulensi pada Uplink 1400 km</h3></summary>
  <p><strong>Catatan:</strong> Memerinci besarnya rugi difraksi, turbulensi <em>beam wandering</em>, dan absorpsi atmosfer pada misi teleportasi Micius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memerinci besarnya rugi difraksi, turbulensi <em>beam wandering</em>, dan absorpsi atmosfer pada misi teleportasi Micius.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa turbulensi lapisan batas dekat tanah memperburuk pelebaran berkas <em>uplink</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi tautan total $41\text{--}52\,\text{dB}$; kompensasi APT berkecepatan tinggi; cuaca malam jernih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi kopling total $\eta = 10^{-L_{\text{dB}}/10}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rugi tautan $45\,\text{dB}$ ($\eta \approx 3{,}16\times 10^{-5}$), dari setiap $10^5$ pasangan Bell yang dipicu di bumi, rata-rata hanya $\sim 3$ foton 3 yang berhasil terdeteksi di satelit Micius. Latihan: hitung peluang lolos satu foton pada rugi tautan ekstrem $52\,\text{dB}$.</p>
  <h4>Batas Cakupan</h4><p>Rugi tinggi menuntut penekanan <em>dark count</em> detektor orbit serta jendela koinsidensi temporal ultra-sempit.</p>
  <h4>Keterkaitan</h4><p>Membandingkan anggaran tautan teleportasi terhadap QKD satelit (Buku 12 Bab 17). Rujukan: Ren et al. (2017), Nature 549, 70–73, doi:10.1038/nature23675.</p>
  <h4>Kesalahan umum</h4><p>Mengira rugi tautan <em>uplink</em> identik dengan <em>downlink</em> karena jarak geometrisnya sama.</p>
  </details>
  <details>
  <summary><h3>D. Teleportasi Multi-Derajat Kebebasan dan Qutrit</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pencapaian eksperimen memindahkan dua derajat kebebasan (polarisasi dan momentum sudut orbital/OAM) secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau pencapaian eksperimen memindahkan dua derajat kebebasan (polarisasi dan momentum sudut orbital/OAM) secara serentak.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan tantangan membangun <em>hyper-BSM</em> untuk memindahkan keadaan dimensi lebih tinggi ($d > 2$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Composite teleportation</em>; OAM + polarisasi; teleportasi qutrit ($d=3$) dengan mode jalur optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas ruang Hilbert gabungan dua qubit dalam satu foton adalah $2 \times 2 = 4$, memungkinkan transfer 4-keadaan (<em>ququart</em>) dalam satu peristiwa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam teleportasi simultan dua derajat kebebasan, dibutuhkan minimal dua pasang Bell paralel atau satu pasang <em>hyperentangled</em> serta analisis BSM ganda yang tidak saling mengganggu. Sebagai contoh terhitung, sistem gabungan satu qubit polarisasi ($\{|H\rangle,|V\rangle\}$) dan satu qutrit jalur ($\{|0\rangle,|1\rangle,|2\rangle\}$) memiliki dimensi ruang Hilbert $d = 2\times 3 = 6$ keadaan basis ortogonal (misalnya $|H,0\rangle$ hingga $|V,2\rangle$), sehingga memerlukan transfer informasi klasik sebanyak $\log_2 6 \approx 2{,}58$ bit per teleportasi penuh. Latihan: hitung dimensi ruang Hilbert dan kapasitas bit klasik minimal untuk gabungan dua qutrit.</p>
  <h4>Batas Cakupan</h4><p>Mode OAM sangat peka terhadap turbulensi atmosfer sehingga paling cocok untuk jarak pendek atau serat mode khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori qudit Subbab 2E dengan eksperimen fotonik mutakhir. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teleportasi multi-derajat kebebasan otomatis bebas dari batas $50\%$ BSM optik linier.</p>
  </details>
  <details>
  <summary><h3>E. Jaringan Tiga-Simpul dan Demonstrasi Swapping Multi-Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah krusial dari tautan 2-simpul menuju jaringan kuantum 3-simpul yang menghubungkan dua pengguna tanpa serat langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah krusial dari tautan 2-simpul menuju jaringan kuantum 3-simpul yang menghubungkan dua pengguna tanpa serat langsung.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi perbedaan fundamental antara jaringan teleportasi qubit (Tahap 3–4) dan jaringan QKD <em>trusted node</em> (Tahap 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Demonstrasi 3-simpul (Alice–Bob–Charlie); <em>remote state transfer</em>; keamanan tanpa kepercayaan simpul tengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat Charlie melakukan <em>entanglement swapping</em> antara tautan AC dan CB untuk menghubungkan Alice dan Bob, Charlie tidak memperoleh informasi keadaan qubit yang dipindahkan maupun kunci yang terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Keberhasilan ini membuktikan kelayakan arsitektur awal menuju <em>quantum internet</em> sejati tanpa harus bergantung pada keamanan fisik semua simpul perantara. Latihan: jelaskan satu perbedaan keamanan terpenting antara simpul tengah <em>entanglement swapping</em> dan <em>trusted node</em> QKD.</p>
  <h4>Batas Cakupan</h4><p>Laju saat ini masih berada di kisaran orde sub-Hz hingga beberapa Hz untuk jarak metropolitan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok eksperimen jaringan diskret dan membuka topik teleportasi kontinu Bab 15. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim jaringan <em>entanglement swapping</em> 3-simpul sudah memiliki laju data sebanding serat optik klasik.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Kesiapan Eksperimen Teleportasi Global</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pencapaian eksperimen jarak jauh (serat kota, antar-pulau ruang bebas, dan satelit Micius) dalam satu tabel tolok ukur teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pencapaian eksperimen jarak jauh (serat kota, antar-pulau ruang bebas, dan satelit Micius) dalam satu tabel tolok ukur teknis.</p>
  <h4>Poin bahasan</h4><p>Membandingkan jarak, laju kejadian, fidelitas, serta status <em>active feed-forward</em> dari masing-masing tonggak.</p>
  <h4>Definisi &amp; notasi</h4><p>Tolok ukur: jarak (km), rugi (dB), fidelitas $F$, jenis enkoding, dan ada/tidaknya <em>feed-forward</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kesenjangan terhadap target jaringan: $\text{gap laju} = R_{\text{target}} / R_{\text{exp}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sementara tautan <em>uplink</em> Micius mencapai rekor $1400\,\text{km}$ dengan fidelitas $0{,}80 \pm 0{,}01$, laju peristiwanya masih di kisaran orde sub-Hz hingga beberapa Hz—terpisah beberapa orde besaran dari kebutuhan <em>backbone</em> kilohertz. Latihan: sebutkan satu keunggulan konfigurasi <em>downlink</em> dibanding <em>uplink</em> apabila sumber EPR berdaya tinggi kelak bisa ditempatkan di satelit.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini tidak membahas jadwal peluncuran satelit komersial spesifik di masa depan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok eksperimen jarak jauh sebelum memasuki teleportasi kontinu Bab 15. Rujukan: Ren et al. (2017), Nature 549, 70–73, doi:10.1038/nature23675.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rekor jarak dua eksperimen berbeda tanpa menyertakan perbedaan besar pada rugi dB, cuaca, dan laju kejadian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Teleportasi Variabel-Kontinu (CV) dan Keadaan Terkompresi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemindahan deterministik (<em>unconditional</em>) kuadratur medan cahaya $(x, p)$ menggunakan sumber <em>two-mode squeezed vacuum</em> (TMSV) dan deteksi homodin.</p>
  <details>
  <summary><h3>A. Keadaan Two-Mode Squeezed Vacuum (TMSV) sebagai Saluran EPR Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan parameter kompresi (<em>squeezing</em>) $r$ dan korelasi Einstein–Podolsky–Rosen pada kuadratur posisi-momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan parameter kompresi (<em>squeezing</em>) $r$ dan korelasi Einstein–Podolsky–Rosen pada kuadratur posisi-momentum.</p>
  <h4>Poin bahasan</h4><p>Menghitung variansi selisih $(\hat{x}_1 - \hat{x}_2)$ dan jumlah $(\hat{p}_1 + \hat{p}_2)$ sebagai fungsi $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>TMSV; parameter kompresi $r$ (atau dB squeezing); variansi vakum $V_0 = 1\,\text{SNU}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta^2(\hat{x}_1 - \hat{x}_2) = \Delta^2(\hat{p}_1 + \hat{p}_2) = 2 e^{-2r}$ (konvensi $V_0 = 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresi $r = 1{,}15$ ($\approx 10\,\text{dB}$ <em>squeezing</em>), faktor $e^{-2r} = 0{,}10$, menekan variansi korelasi EPR hingga $10\times$ di bawah batas vakum. Latihan: hitung nilai $e^{-2r}$ untuk tingkat <em>squeezing</em> sebesar $6\,\text{dB}$ ($10\log_{10}(e^{2r}) = 6$).</p>
  <h4>Batas Cakupan</h4><p>Korelasi ideal sempurna ($r \to \infty$) menuntut energi tak hingga sehingga eksperimen selalu bekerja pada $r$ terbatas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan kuadratur Buku 12 Bab 15 dengan protokol teleportasi deterministik. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TMSV membutuhkan detektor foton tunggal seperti teleportasi polarisasi.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Braunstein–Kimble dan Eksperimen Furusawa (1998)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pencampuran <em>beam splitter</em> 50:50, deteksi homodin ganda, serta pergeseran fasa/amplitudo (<em>displacement</em>) di Bob.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah pencampuran <em>beam splitter</em> 50:50, deteksi homodin ganda, serta pergeseran fasa/amplitudo (<em>displacement</em>) di Bob.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa teleportasi CV bersifat deterministik ($100\%$ peristiwa menghasilkan keluaran tanpa pascaseleksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol Braunstein–Kimble (BK); <em>feed-forward</em> pergeseran $D(g(x_- + ip_+))$; gain $g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan <em>gain</em> satuan ($g = 1$), keluaran Bob memiliki $\hat{x}_B = \hat{x}_{\text{in}} + (\hat{x}_2 - \hat{x}_1)$ dan $\hat{p}_B = \hat{p}_{\text{in}} + (\hat{p}_2 + \hat{p}_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena detektor homodin selalu mengeluarkan arus tegangan kontinu pada setiap pulsa masukan, tidak ada peristiwa yang dibuang akibat gagal BSM—keunggulan besar dibanding batas $50\%$ DV optik linier. Sebagai contoh terhitung, pada batas tanpa <em>squeezing</em> ($r = 0$, hanya keadaan vakum), variansi kuadratur tambahan sebesar $\Delta^2(\hat{x}_2 - \hat{x}_1) = 2\,\text{SNU}$ sehingga fidelitas teleportasi keadaan koheren hanya mencapai batas klasik $F = 1/(1 + e^{-2r}) = 1/(1 + 1) = 0{,}50$. Latihan: hitung fidelitas CV ideal pada parameter <em>squeezing</em> $r = 0{,}693$ ($e^{-2r} \approx 0{,}25$).</p>
  <h4>Batas Cakupan</h4><p>Sinyal keluaran pada $r=0$ masih menerima tambahan dua unit vakum (<em>quantum duty</em> $2\,\text{SNU}$), membatasi fidelitas maksimum klasik.</p>
  <h4>Keterkaitan</h4><p>Menjawab kritik pascaseleksi Innsbruck pada Subbab 6B. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat deterministik teleportasi CV otomatis berarti fidelitasnya mencapai $100\%$ tanpa <em>squeezing</em>.</p>
  </details>
  <details>
  <summary><h3>C. Fidelitas Teleportasi CV untuk Keadaan Koheren</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan rumus fidelitas teleportasi keadaan koheren terhadap parameter kompresi $r$ dan membuktikan batas klasik $F_{\text{cl}} = 1/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus fidelitas teleportasi keadaan koheren terhadap parameter kompresi $r$ dan membuktikan batas klasik $F_{\text{cl}} = 1/2$.</p>
  <h4>Poin bahasan</h4><p>Menghitung tingkat kompresi (dB) minimum untuk mencapai fidelitas $F > 2/3$ (<em>no-cloning limit</em>) dan $F = 0{,}90$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas klasik keadaan koheren $F_{\text{cl}} = 1/2$; batas <em>no-cloning</em> $F_{\text{nc}} = 2/3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F(r) = \frac{1}{1 + e^{-2r}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa <em>squeezing</em> ($r = 0$), $F = 1/2 = 0{,}50$. Agar melampaui batas <em>no-cloning</em> $2/3$, dibutuhkan $e^{-2r} < 0{,}5$ ($> 3{,}0\,\text{dB}$). Untuk $F = 0{,}90$, dibutuhkan $e^{-2r} = 1/9$ ($\approx 9{,}5\,\text{dB}$ <em>squeezing</em>). Latihan: hitung fidelitas $F(r)$ untuk <em>squeezing</em> $6\,\text{dB}$ ($e^{-2r} \approx 0{,}251$).</p>
  <h4>Batas Cakupan</h4><p>Rugi optik saluran $\eta$ mencampurkan vakum ke dalam TMSV sehingga menurunkan tingkat <em>squeezing</em> efektif secara tajam.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan ambang CV ($1/2$) dengan ambang qubit DV ($2/3$) pada Subbab 1C. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas klasik qubit $2/3$ sebagai syarat keberhasilan minimal teleportasi keadaan koheren CV alih-alih $1/2$.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Rugi Saluran dan Kepekaan CV Teleportation</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bagaimana rugi transmisi serat membatasi jarak teleportasi CV dibandingkan DV-teleportation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan bagaimana rugi transmisi serat membatasi jarak teleportasi CV dibandingkan DV-teleportation.</p>
  <h4>Poin bahasan</h4><p>Menghitung penurunan <em>squeezing</em> efektif setelah melewati serat dengan transmitansi $\eta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmitansi serat $\eta = 10^{-\alpha L/10}$; parameter kompresi efektif $r_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan rugi saluran: $e^{-2r_{\text{eff}}} = \eta e^{-2r} + (1 - \eta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $r$ awal adalah $10\,\text{dB}$ ($e^{-2r} = 0{,}10$) dan serat $L = 15\,\text{km}$ ($\alpha = 0{,}2\,\text{dB/km}$, rugi $3\,\text{dB}$, $\eta = 0{,}5$), maka $e^{-2r_{\text{eff}}} = 0{,}5(0{,}1) + 0{,}5 = 0{,}55$ ($\approx 2{,}6\,\text{dB}$), menjatuhkan fidelitas ke $F = 1/1{,}55 \approx 0{,}645$ (di bawah <em>no-cloning limit</em>). Latihan: hitung $e^{-2r_{\text{eff}}}$ dan $F$ jika rugi serat diperkecil menjadi $1\,\text{dB}$ ($\eta \approx 0{,}794$).</p>
  <h4>Batas Cakupan</h4><p>Karena sifat kerentanan ini, teleportasi CV murni paling cocok untuk sirkuit fotonik jarak pendek atau komputasi <em>cluster state</em> optik lokal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa tautan satelit jarak jauh memakai enkoding DV, bukan CV <em>squeezed light</em>. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi serat hanya memperlambat laju sukses CV seperti halnya DV tanpa menurunkan fidelitasnya.</p>
  </details>
  <details>
  <summary><h3>E. CV Entanglement Swapping dan Aplikasi Hibrida DV–CV</h3></summary>
  <p><strong>Catatan:</strong> Membahas perluasan protokol Braunstein–Kimble untuk <em>entanglement swapping</em> Gaussian dan integrasi hibrida dengan keadaan <em>Schrödinger cat</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas perluasan protokol Braunstein–Kimble untuk <em>entanglement swapping</em> Gaussian dan integrasi hibrida dengan keadaan <em>Schrödinger cat</em>.</p>
  <h4>Poin bahasan</h4><p>Menilai potensi konversi keadaan antara qubit diskret dan mode optik kontinu dalam jaringan masa depan.</p>
  <h4>Definisi &amp; notasi</h4><p>CV <em>entanglement swapping</em>; <em>gain optimization</em>; keadaan <em>non-Gaussian</em> (<em>cat state</em>, GKP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasi Gaussian murni saja tidak dapat memurnikan keterbelitan Gaussian (<em>no-go theorem</em>); langkah non-Gaussian (misal <em>photon subtraction</em>) diperlukan untuk distilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan <em>gain</em> optimal pada CV <em>swapping</em>, korelasi dapat diperluas ke jarak lebih jauh dalam chip optik sebelum dikonversi atau diukur. Latihan: sebutkan mengapa <em>entanglement distillation</em> CV tidak dapat dilakukan hanya dengan <em>beam splitter</em> dan detektor homodin.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kode GKP optik mendalam dirujuk ke Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan CV teleportation ke arsitektur <em>gate teleportation</em> Bab 16. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang protokol pemurnian keterbelitan TMSV murni memakai operasi linier Gaussian saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gate Teleportation dan Komputasi Kuantum Terdistribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat teleportasi dari sekadar pemindahan keadaan menjadi primitif komputasi untuk menjalankan gerbang non-Clifford ($T$-gate) dan menghubungkan banyak prosesor kuantum kecil.</p>
  <details>
  <summary><h3>A. Prinsip Gate Teleportation (Gottesman–Chuang, 1999)</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan cara menerapkan gerbang uniter $U$ pada qubit data $|\psi\rangle$ cukup dengan menggunakan keadaan sumber daya $(I \otimes U)|\Phi^+\rangle$ dan BSM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan cara menerapkan gerbang uniter $U$ pada qubit data $|\psi\rangle$ cukup dengan menggunakan keadaan sumber daya $(I \otimes U)|\Phi^+\rangle$ dan BSM.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa gerbang pada hierarki Clifford ke-$k$ hanya membutuhkan koreksi dari tingkat ke-$(k-1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki Clifford $\mathcal{C}_k$; <em>gate teleportation</em>; koreksi $U X^{m_2} Z^{m_1} U^\dagger$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $U$ adalah gerbang $T = \text{diag}(1, e^{i\pi/4})$ (tingkat $\mathcal{C}_3$), maka $T X T^\dagger = e^{-i\pi/4} S X$ (tingkat $\mathcal{C}_2$ — gerbang Clifford!).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $T$-gate berada di $\mathcal{C}_3$, kesalahan koreksi $m_2 = 1$ pasca teleportasi gerbang $T$ cukup diperbaiki dengan gerbang Clifford $SX$ tanpa pernah menerapkan gerbang $T$ kedua kali pada data. Latihan: hitung $S X S^\dagger$ untuk memastikan $S \in \mathcal{C}_2$ memetakan $X$ ke Pauli ($\mathcal{C}_1$).</p>
  <h4>Batas Cakupan</h4><p>Prinsip ini menjadi mekanisme inti <em>magic state injection</em> pada komputer kuantum toleran galat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teleportasi Buku 13 ke injeksi gerbang $T$ di Buku 11. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mengira <em>gate teleportation</em> selalu membutuhkan koreksi gerbang $U$ ulang bila hasil pengukuran salah.</p>
  </details>
  <details>
  <summary><h3>B. Teleportasi CNOT Antar-Modul Prosesor Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Merancang protokol <em>non-local CNOT</em> (<em>telegate</em>) di antara dua chip kuantum terpisah menggunakan 1 pasangan Bell dan 2 bit klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol <em>non-local CNOT</em> (<em>telegate</em>) di antara dua chip kuantum terpisah menggunakan 1 pasangan Bell dan 2 bit klasik.</p>
  <h4>Poin bahasan</h4><p>Membedakan <em>teledata</em> (memindahkan qubit utuh) dari <em>telegate</em> (menjalankan gerbang antar-qubit jarak jauh).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Telegate</em> Eisert–Jacobs–Papadopoulos–Plenio; biaya 1 ebit + 2 cbit per 1 CNOT jarak jauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: CNOT lokal kontrol ke ebit$_A$ $\to$ ukur ebit$_A$ (basis $Z$) $\to$ kirim bit ke B $\to$ CNOT lokal ebit$_B$ ke target $\to$ ukur ebit$_B$ (basis $X$) $\to$ kirim bit ke A $\to$ koreksi $Z$ pada kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua chip superkonduktor masing-masing memiliki 50 qubit dan hanya terhubung 1 tautan optik <em>ebit</em> lambat, arsitektur <em>telegate</em> meminimalkan pemindahan penuh data dengan hanya memindahkan aksi gerbang CNOT lintas modul. Latihan: sebutkan satu kasus di mana <em>teledata</em> lebih hemat daripada <em>telegate</em> (mis. 5 gerbang CNOT berturut-turut ke qubit kontrol yang sama).</p>
  <h4>Batas Cakupan</h4><p>Waktu eksekusi <em>telegate</em> dibatasi oleh latensi komunikasi klasik dua arah antar-modul.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembahasan komputasi kuantum terdistribusi (<em>distributed QC</em>). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan <em>non-local CNOT</em> membutuhkan 2 pasangan Bell karena kedua qubit terlibat gerbang dua-qubit.</p>
  </details>
  <details>
  <summary><h3>C. Teleportasi dalam Measurement-Based Quantum Computing (MBQC)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa komputasi satu-arah (<em>one-way QC</em>) di atas <em>cluster state</em> adalah rangkaian <em>gate teleportation</em> beruntun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa komputasi satu-arah (<em>one-way QC</em>) di atas <em>cluster state</em> adalah rangkaian <em>gate teleportation</em> beruntun.</p>
  <h4>Poin bahasan</h4><p>Menghitung perubahan sudut pengukuran adaptif untuk mengompensasi hasil acak Pauli (<em>byproduct operators</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cluster state</em>; pengukuran satu-qubit adaptif; propagasi <em>Pauli byproduct</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menerapkan rotasi $R_z(\theta)$ diikuti $H$, pengukuran dilakukan pada basis $\{|0\rangle \pm e^{-i\theta}|1\rangle\}$; jika hasil sebelumnya $m = 1$, tanda sudut dibalik menjadi $-\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap langkah pengukuran memindahkan informasi kuantum ke node tetangga sambil menerapkan satu gerbang terprogram, menyingkirkan kebutuhan gerbang dua-qubit di tengah perhitungan. Latihan: jelaskan mengapa urutan pengukuran MBQC harus disesuaikan secara adaptif berdasarkan hasil pengukuran node sebelumnya.</p>
  <h4>Batas Cakupan</h4><p>Skema detail <em>surface-code lattice surgery</em> dan <em>cluster state</em> 3D diulas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan teoretis antara teleportasi dan model komputasi kuantum. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pengukuran pada MBQC dapat dilakukan dalam satu tembakan paralel tanpa penyesuaian sudut adaptif.</p>
  </details>
  <details>
  <summary><h3>D. Komputasi Kuantum Buta (Blind Quantum Computing / BQC)</h3></summary>
  <p><strong>Catatan:</strong> Membahas protokol yang memungkinkan klien ringan menjalankan algoritma rahasia pada server kuantum jarak jauh tanpa server mengetahui isi data maupun algoritmanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas protokol yang memungkinkan klien ringan menjalankan algoritma rahasia pada server kuantum jarak jauh tanpa server mengetahui isi data maupun algoritmanya.</p>
  <h4>Poin bahasan</h4><p>Merinci kebutuhan minimal sisi klien (cukup menyiapkan/mengirim qubit tunggal terotasi acak).</p>
  <h4>Definisi &amp; notasi</h4><p>BQC Broadbent–Fitzsimons–Kashefi; <em>universal blind quantum computing</em>; enkripsi <em>one-time pad</em> sudut $\theta_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klien mengenkripsi tiap sudut pengukuran menjadi $\delta_k = \phi_k + \theta_k + r_k \pi$ sehingga server hanya melihat sudut acak seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Server melaksanakan <em>entanglement</em> <em>cluster state</em> dan pengukuran sesuai instruksi klasik terenkripsi, sehingga bahkan jika server merekam seluruh operasi fisiknya, algoritma klien tetap tersembunyi secara informasi-teoretis. Latihan: mengapa klien pada BQC tidak perlu memiliki memori kuantum atau kemampuan membuat gerbang dua-qubit?</p>
  <h4>Batas Cakupan</h4><p>BQC mengandalkan integritas transfer foton tunggal dari klien ke server atau distribusi pasangan Bell.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi terdistribusi dengan keamanan informasi Buku 12. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan BQC dengan enkripsi homomorfik klasik yang mengandalkan asumsi kesulitan komputasional.</p>
  </details>
  <details>
  <summary><h3>E. Jaringan Prosesor Modular dan Batas Interkoneksi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tantangan rekayasa menghubungkan banyak kriostat komputer kuantum melalui interkoneksi optik-ke-mikrogelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tantangan rekayasa menghubungkan banyak kriostat komputer kuantum melalui interkoneksi optik-ke-mikrogelombang.</p>
  <h4>Poin bahasan</h4><p>Menghitung ambang laju dan fidelitas tautan Bell agar <em>overhead</em> lintas modul tidak melumpuhkan algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Transduksi <em>microwave-to-optical</em>; <em>quantum LAN</em>; rasio <em>clock speed</em> lokal vs antarmuka optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika waktu gerbang lokal superkonduktor $\sim 50\,\text{ns}$ tetapi laju tautan Bell antar-kriostat hanya $1\,\text{kHz}$ ($1\,\text{ms}$), terdapat kesenjangan empat orde besaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Strategi kompilasi cerdas (<em>circuit cutting</em> dan pengelompokan qubit aktif dalam satu chip) wajib diterapkan agar jumlah <em>telegate</em> lintas modul ditekan serendah mungkin. Latihan: hitung perbandingan waktu eksekusi $10$ gerbang CNOT lokal ($50\,\text{ns}$ tiap gerbang) terhadap $1$ <em>telegate</em> lintas modul ($1\,\text{ms}$).</p>
  <h4>Batas Cakupan</h4><p>Aspek transduksi mikroskopik dibahas mendalam pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebutuhan sistem Buku 13 dengan perangkat keras Buku 14. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua chip kuantum 100-qubit yang terhubung tautan optik lambat otomatis bekerja setara satu chip monolitik 200-qubit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Arsitektur Protokol dan Tumpukan Jaringan Internet Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun lapisan abstraksi perangkat lunak dan protokol komunikasi untuk mengelola <em>entanglement swapping</em>, perutean, dan penjadwalan pada jaringan kuantum multi-simpul.</p>
  <details>
  <summary><h3>A. Enam Tahap Fungsional Internet Kuantum (Wehner et al., 2018)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum posisi teleportasi dan <em>entanglement swapping</em> pada peta jalan enam tahap evolusi internet kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi teleportasi dan <em>entanglement swapping</em> pada peta jalan enam tahap evolusi internet kuantum.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan kemampuan aplikasi baru yang terbuka pada setiap transisi tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap 1 (<em>trusted repeater</em>); Tahap 2 (<em>prepare-and-measure</em>); Tahap 3 (<em>entanglement distribution</em>); Tahap 4 (<em>quantum memory</em>); Tahap 5 (<em>few-qubit FT</em>); Tahap 6 (<em>QC network</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lompatan paling fundamental terjadi di Tahap 3–4, ketika <em>entanglement swapping</em> dan memori memungkinkan distribusi Bell ujung-ke-ujung tanpa mempercayai simpul perantara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh aplikasi Tahap 4 mencakup <em>anonymous transmission</em>, <em>clock synchronization</em> kuantum presisi, dan BQC skala kecil; sedangkan simulasi kimia terdistribusi penuh baru muncul di Tahap 6. Latihan: pada tahap manakah jaringan yang mampu menjalankan <em>DI-QKD</em> jarak jauh tanpa <em>trusted node</em> mulai beroperasi?</p>
  <h4>Batas Cakupan</h4><p>Transisi antar-tahap tidak bersifat linear seragam di seluruh dunia; segmen metro dapat mencapai Tahap 4 lebih dulu sementara antarbenua masih di Tahap 1.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan peta jalan Buku 12 Bab 19 dengan kedalaman teknis Buku 13. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap tahap internet kuantum baru menggantikan protokol klasik TCP/IP sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Fisik, Link Layer (EGMP), dan Pemisahan Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran protokol <em>link layer</em> (seperti QEGP) yang menyembunyikan sifat probabilistik perangkat keras dari lapisan jaringan di atasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran protokol <em>link layer</em> (seperti QEGP) yang menyembunyikan sifat probabilistik perangkat keras dari lapisan jaringan di atasnya.</p>
  <h4>Poin bahasan</h4><p>Merinci parameter permintaan pasangan Bell (<em>Create-and-Keep</em> vs <em>Measure-Directly</em>) beserta jaminan fidelitas minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan fisik (emisi/deteksi foton); <em>link layer</em> (sinkronisasi percobaan & <em>heralding</em>); kanal klasik pendamping.</p>
  <h4>Rumus &amp; prosedur</h4><p>Permintaan <em>link layer</em> memuat target pasangan simpul, jumlah pasangan $M$, fidelitas minimum $F_{\min}$, dan batas waktu tunggu (<em>deadline</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena jaringan kuantum berorientasi koneksi pada tingkat <em>entanglement</em>, <em>link layer</em> memantau waktu hidup memori dan secara otomatis membuang pasangan kedaluwarsa sebelum aplikasi sempat menerimanya. Latihan: jelaskan perbedaan antara mode layanan <em>Measure-Directly</em> (QKD) dan <em>Create-and-Keep</em> (teleportasi).</p>
  <h4>Batas Cakupan</h4><p>Standardisasi protokol lapisan ini masih aktif dikembangkan oleh kelompok kerja IRTF QIRG.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol perangkat keras ke lapisan perutean Subbab 17C. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai protokol <em>packet switching</em> klasik secara mentah untuk mengirim qubit tanpa manajemen memori <em>connection-oriented</em>.</p>
  </details>
  <details>
  <summary><h3>C. Perutean Keterbelitan (Entanglement Routing) pada Topologi Mesh</h3></summary>
  <p><strong>Catatan:</strong> Membedah algoritma pemilihan jalur terbaik di jaringan banyak simpul berdasarkan metrik laju, fidelitas, dan ketersediaan memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis algoritma pemilihan jalur terbaik di jaringan banyak simpul berdasarkan metrik laju, fidelitas, dan ketersediaan memori.</p>
  <h4>Poin bahasan</h4><p>Membandingkan strategi perutean statis (<em>proactive</em>) terhadap adaptif (<em>on-demand</em>) setelah tautan mana yang sukses diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf jaringan $G=(V,E)$; bobot sisi berbasis $-\ln p_e$ dan $-\ln F_e$; <em>multi-path routing</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena probabilitas sukses jalur adalah produk $\prod_{e} p_e$ dan visibilitas adalah $\prod_{e} p_{W,e}$, meminimalkan jumlah $\sum_e (-\ln p_e)$ identik dengan memaksimalkan laju jalur ujung-ke-ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rute A terdiri atas 2 tautan ($p_1 = p_2 = 0{,}5$, total $p_A = 0{,}25$) dan rute B terdiri atas 3 tautan ($p_1 = p_2 = p_3 = 0{,}7$, total $p_B = 0{,}343$), perutean berbasis produk peluang memilih rute B meski jumlah <em>hop</em>-nya lebih banyak. Latihan: hitung visibilitas ujung-ke-ujung kedua rute bila setiap tautan memiliki $p_W = 0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan jumlah memori per simpul memicu antrean konflik ketika dua pengguna meminta rute yang melintasi simpul sama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori <em>swapping</em> berantai (Bab 8) ke skala jaringan kota. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah lompatan (<em>hop count</em>) terpendek saja sebagai kriteria perutean tunggal tanpa menimbang fidelitas tiap tautan.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Waktu Sub-Nanodetik dan Pengelolaan Frame Pauli</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kebutuhan protokol klasik tambahan untuk menyelaraskan deteksi koinsidensi dan melacak bit koreksi $X, Z$ lintas banyak <em>hop</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan protokol klasik tambahan untuk menyelaraskan deteksi koinsidensi dan melacak bit koreksi $X, Z$ lintas banyak <em>hop</em>.</p>
  <h4>Poin bahasan</h4><p>Merancang paket pesan klasik ringan yang membawa identitas <em>Bell-pair ID</em>, stempel waktu, dan dua bit BSM.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol <em>White Rabbit</em> (IEEE 1588 PTP); <em>Bell-pair ID</em>; akumulasi XOR <em>Pauli frame</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidaksamaan jam antara dua simpul sebesar $\Delta t_{\text{clk}}$ merusak pencocokan <em>time-bin</em> dan menaikkan rasio koinsidensi palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jendela koinsidensi $1\,\text{ns}$ pada tautan serat $50\,\text{km}$, sinkronisasi jam antar-stasiun wajib terjaga di bawah $\sim 100\,\text{ps}$ secara kontinu. Latihan: hitung berapa bit informasi klasik yang harus dikumpulkan Bob setelah melewati $10$ operasi <em>swapping</em> yang berurutan.</p>
  <h4>Batas Cakupan</h4><p>Latensi pengiriman paket <em>Pauli frame</em> tetap dibatasi oleh laju cahaya dalam serat ($5\,\mu\text{s/km}$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sinkronisasi Bab 9B dengan tumpukan protokol jaringan. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mengira protokol NTP internet biasa ($\sim 1\text{--}10\,\text{ms}$) cukup presisi untuk mengoperasikan jaringan <em>entanglement swapping</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan dan Privasi pada Jaringan Teleportasi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau risiko serangan <em>denial of service</em>, penyadapan pengumuman klasik, dan perlindungan autentikasi dalam jaringan Bell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau risiko serangan <em>denial of service</em>, penyadapan pengumuman klasik, dan perlindungan autentikasi dalam jaringan Bell.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa pemalsuan dua bit hasil BSM dapat merusak korelasi tanpa dapat dilihat secara langsung dari laju foton.</p>
  <h4>Definisi &amp; notasi</h4><p>Autentikasi pesan klasik BSM; integritas <em>Pauli frame</em>; deteksi serangan lewat uji CHSH/tomografi acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika penyadap membalik satu bit klasik hasil BSM dari $0$ ke $1$, keadaan akhir berubah dari $|\Psi^+\rangle$ ke $|\Psi^-\rangle$—sebuah serangan <em>man-in-the-middle</em> yang memicu QBER $100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Oleh sebab itu, seluruh pesan klasik <em>feed-forward</em> dan <em>Pauli frame</em> wajib diautentikasi (mis. dengan Wegman–Carter atau tanda tangan pasca-kuantum ML-DSA seperti pada Buku 12 Bab 21). Latihan: jelaskan mengapa penyerang yang membaca tetapi tidak mengubah dua bit klasik hasil BSM tetap tidak bisa mengetahui keadaan qubit yang diteleportasi.</p>
  <h4>Batas Cakupan</h4><p>Detail implementasi PQC hibrida merujuk ke Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keamanan tumpukan protokol jaringan. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saluran klasik dua bit pada teleportasi tidak perlu diautentikasi karena sifatnya 'bukan kunci rahasia'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Tantangan Terbuka, dan Transisi ke Perangkat Keras</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh komponen teoretis dan eksperimental teleportasi hingga <em>quantum repeater</em>, memetakan hambatan ilmiah terbuka, dan mengantar ke Buku 14.</p>
  <details>
  <summary><h3>A. Peta Perbandingan Protokol: Teleportasi DV, CV, Swapping, dan Repeater</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis komparatif menyeluruh atas mekanisme, efisiensi, kelemahan utama, dan jarak operasional keempat arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan sintesis komparatif menyeluruh atas mekanisme, efisiensi, kelemahan utama, dan jarak operasional keempat arsitektur.</p>
  <h4>Poin bahasan</h4><p>Memilih skema paling tepat untuk suatu skenario aplikasi (tautan chip lokal, metro, atau antarbenua).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kriteria: determinisme, ketahanan rugi, kebutuhan memori, efisiensi BSM, dan kematangan eksperimen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lintas dimensi: CV unggul pada determinisme lokal ($100\%$) tetapi rentan rugi; DV + memori unggul pada jarak panjang meski BSM linier terbatas $50\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk interkoneksi chip di dalam satu ruangan optik ($< 10\,\text{m}$), teleportasi CV maupun <em>all-photonic</em> menjanjikan laju tinggi; untuk tulang punggung antarkota ($> 200\,\text{km}$), <em>nested repeater</em> 1G/2G atau tautan satelit tetap tak tergantikan. Latihan: pilih arsitektur yang paling sesuai untuk mendistribusikan pasangan terbelit sejauh $1200\,\text{km}$ tanpa serat ultra-low-loss beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Sintesis ini merangkum pencapaian yang sudah terverifikasi hingga literatur acuan utama buku.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17 menjadi satu peta keputusan utuh. Rujukan: Pirandola et al. (2015), Nature Photonics 9, 641–652, doi:10.1038/nphoton.2015.154.</p>
  <h4>Kesalahan umum</h4><p>Mencari satu protokol tunggal yang diklaim optimal untuk semua jarak dari skala mikrometer chip hingga ribuan kilometer satelit.</p>
  </details>
  <details>
  <summary><h3>B. Lima Hambatan Rekayasa Terbesar Menuju Repeater Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri leher botol kritis yang masih memisahkan demonstrasi laboratorium dari jaringan <em>quantum repeater</em> komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi leher botol kritis yang masih memisahkan demonstrasi laboratorium dari jaringan <em>quantum repeater</em> komersial.</p>
  <h4>Poin bahasan</h4><p>Merumuskan indikator kuantitatif (<em>KPI</em>) yang harus dicapai pada setiap komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>KPI: $\eta_{\text{tot}} > 0{,}8$; $T_2 > 1\,\text{s}$; <em>rate</em> antar-kota $> 1\,\text{kHz}$; fidelitas BSM $> 0{,}99$; efisiensi QFC $> 0{,}8$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hambatan utama bersifat sistemik: sebuah repeater gagal melampaui batas PLOB jika satu saja dari lima KPI di atas tertinggal jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh, meski memori sudah mencapai $T_2 = 1\,\text{s}$, rugi kopling QFC $80\%$ tetap memangkas laju <em>entanglement</em> sebesar $(0{,}2)^2 = 0{,}04$ ($25\times$ lebih lambat) per segmen. Latihan: urutkan lima KPI di atas berdasarkan prioritas untuk meningkatkan jaringan 3-simpul metropolitan.</p>
  <h4>Batas Cakupan</h4><p>Penetapan target KPI bersifat estimasi rekayasa yang akan bergeser mengikuti terobosan material baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran galat Bab 12D dengan realitas riset industri. Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pencapaian satu rekor lab tunggal (misal $T_2$ panjang) otomatis membuat seluruh sistem repeater siap produksi.</p>
  </details>
  <details>
  <summary><h3>C. Peran Integrasi Fotonika, Satelit, dan Repeater Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan arsitektur hibrida masa depan yang memadukan satelit LEO untuk lompatan lintas benua dengan repeater serat metro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan arsitektur hibrida masa depan yang memadukan satelit LEO untuk lompatan lintas benua dengan repeater serat metro.</p>
  <h4>Poin bahasan</h4><p>Menilai keuntungan penggabungan <em>quantum memory</em> di orbit terhadap skenario satelit pasif saat ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Satelit memori kuantum; <em>ground-to-space entanglement swapping</em>; konstelasi LEO global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menempatkan memori kuantum pada satelit atau menjalankan <em>swapping</em> antara dua tautan darat–satelit berbeda, dua stasiun bumi berjarak $> 3000\,\text{km}$ dapat dihubungkan tanpa <em>trusted node</em> orbit.</p>
  <h4>Contoh &amp; latihan</h4><p>Model ini mengatasi batas rugi eksponensial serat sekaligus menghilangkan celah kepercayaan fisik pada satelit <em>relay</em> seperti yang dibahas di Buku 12 Bab 17. Latihan: sebutkan satu tantangan teknis baru ketika memori kuantum kriogenik harus dioperasikan di lingkungan radiasi dan vakum orbit LEO.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur satelit memori kuantum masih berada pada tahap kajian konseptual dan demonstrasi komponen awal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pencapaian Micius (Bab 14) dengan visi global Tahap 4–6. Rujukan: Ren et al. (2017), Nature 549, 70–73, doi:10.1038/nature23675.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penempatan kriostat SNSPD dan memori intan di satelit kecil semudah memasangnya di laboratorium darat.</p>
  </details>
  <details>
  <summary><h3>D. Riset Terbuka Fundamental: Teleportasi Informasi Kompleks dan Gravitasi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membahas secara proporsional batas penelitian mutakhir yang menghubungkan teleportasi dengan <em>wormhole</em> terjelajahi (<em>traversable wormhole</em> / SYK) tanpa sensasionalisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas secara proporsional batas penelitian mutakhir yang menghubungkan teleportasi dengan <em>wormhole</em> terjelajahi (<em>traversable wormhole</em> / SYK) tanpa sensasionalisme.</p>
  <h4>Poin bahasan</h4><p>Membedakan eksperimen teleportasi informasi standar dengan analogi matematis gravitasi kuantum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Hayden–Preskill scrambling</em>; <em>many-body quantum teleportation</em>; <em>quantum gravity analogues</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model <em>scrambling</em> banyak-benda, informasi qubit dapat dipulihkan dari separuh sistem setelah <em>entanglement</em> teracak kuat, membentuk analogi matematis <em>teleportation-by-size</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penting untuk menegaskan bahwa eksperimen prosesor kuantum atas model ini menguji <em>dinamika informasi kuantum</em>, bukan menciptakan lubang cacing ruang-waktu fisik di laboratorium. Latihan: jelaskan mengapa analogi <em>traversable wormhole</em> tidak melanggar larangan komunikasi superluminal (Subbab 1D).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya bersifat wawasan ilmiah singkat dan tidak memasuki derivasi teori medan konformal/AdS-CFT.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi narasi populer mengenai teleportasi kuantum di masyarakat. Rujukan: Bennett et al. (1993), Phys. Rev. Lett. 70, 1895, doi:10.1103/PhysRevLett.70.1895.</p>
  <h4>Kesalahan umum</h4><p>Mengutip tajuk berita populer yang mengklaim fisikawan telah 'membuat lubang cacing asli' saat menjalankan sirkuit teleportasi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Transisi Menuju Buku 14 dan Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis keterkaitan seluruh 18 bab Buku 13 dan membuka jalan menuju kajian fisik perangkat keras serta dekoreherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesis keterkaitan seluruh 18 bab Buku 13 dan membuka jalan menuju kajian fisik perangkat keras serta dekoreherensi.</p>
  <h4>Poin bahasan</h4><p>Menyusun daftar kesiapan konsep prasyarat sebelum mempelajari arsitektur superkonduktor, ion terjebak, dan foton di Buku 14.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan benang merah: tidak-mengklon $\to$ teleportasi $\to$ <em>swapping</em> $\to$ <em>purification</em> $\to$ <em>repeater</em> $\to$ jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh protokol komunikasi kuantum pada akhirnya dibatasi oleh dua realitas fisik: fisika perangkat keras (Buku 14) dan dinamika derau/dekoreherensi (Buku 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang telah menguasai Buku 13 kini memiliki peta kuantitatif utuh untuk menilai klaim performa setiap platform qubit baru di Buku 14. Latihan: petakan tiga konsep utama Buku 13 yang paling membutuhkan dukungan perangkat keras memori dan detektor dari Buku 14.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 18 bab Buku 13 secara tuntas.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke Buku 14 (<em>Hardware Kuantum: Superkonduktor, Ion Terjebak, dan Foton</em>) dan Buku 15 (<em>Dekoreherensi dan Noise pada Komputer Kuantum</em>). Rujukan: Wehner, Elkouss & Hanson (2018), Science 362, eaam9288, doi:10.1126/science.aam9288.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari spesifikasi perangkat keras Buku 14 tanpa memahami batas arsitektural protokol yang menuntutnya.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bennett, C. H., Brassard, G., Crépeau, C., Jozsa, R., Peres, A., &amp; Wootters, W. K. (1993). Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels. <em>Physical Review Letters</em>, 70(13), 1895–1899. https://doi.org/10.1103/PhysRevLett.70.1895</li>
  <li>Bouwmeester, D., Pan, J.-W., Mattle, K., Eibl, M., Weinfurter, H., &amp; Zeilinger, A. (1997). Experimental quantum teleportation. <em>Nature</em>, 390(6660), 575–579. https://doi.org/10.1038/37539</li>
  <li>Briegel, H.-J., Dür, W., Cirac, J. I., &amp; Zoller, P. (1998). Quantum Repeaters: The Role of Imperfect Local Operations in Quantum Communication. <em>Physical Review Letters</em>, 81(26), 5932–5935. https://doi.org/10.1103/PhysRevLett.81.5932</li>
  <li>Pan, J.-W., Bouwmeester, D., Weinfurter, H., &amp; Zeilinger, A. (1998). Experimental Entanglement Swapping: Entangling Photons That Never Interacted. <em>Physical Review Letters</em>, 80(18), 3891–3894. https://doi.org/10.1103/PhysRevLett.80.3891</li>
  <li>Pirandola, S., Eisert, J., Weedbrook, C., Furusawa, A., &amp; Braunstein, S. L. (2015). Advances in quantum teleportation. <em>Nature Photonics</em>, 9(10), 641–652. https://doi.org/10.1038/nphoton.2015.154</li>
  <li>Ren, J.-G., Xu, P., Yong, H.-L., et al. (2017). Ground-to-satellite quantum teleportation. <em>Nature</em>, 549(7670), 70–73. https://doi.org/10.1038/nature23675</li>
  <li>Wehner, S., Elkouss, D., &amp; Hanson, R. (2018). Quantum internet: A vision for the road ahead. <em>Science</em>, 362(6412), eaam9288. https://doi.org/10.1126/science.aam9288</li>
  <li>Żukowski, M., Zeilinger, A., Horne, M. A., &amp; Ekert, A. K. (1993). &quot;Event-ready-detectors&quot; Bell experiment via entanglement swapping. <em>Physical Review Letters</em>, 71(26), 4287–4290. https://doi.org/10.1103/PhysRevLett.71.4287</li>
</ul>
