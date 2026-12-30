<h1>Koreksi Kesalahan Kuantum: Kode dan Prinsip Threshold</h1>

<h2>Daftar Bab Buku 11</h2>
<p><strong>Catatan:</strong> Buku ini menyajikan cetak biru terstruktur 19 bab (97 subbab) mengenai koreksi kesalahan kuantum (QEC), mulai dari hambatan tidak-mengklon, kode Shor, Steane, dan stabilizer, hingga teorema ambang, kode permukaan, dekoding waktu-nyata, hasil eksperimen prosesor Willow di bawah ambang (2025), kode qLDPC (2024–2025), dan estimasi sumber daya komputasi kuantum toleran galat. Fokus buku ini terpisah jelas dari Buku 08 (qubit), Buku 09 (gerbang), Buku 10 (Shor/Grover), Buku 12 (QKD), Buku 13 (teleportasi), Buku 14 (fisika perangkat keras), dan Buku 15 (fisika dekoreherensi).</p>

<details>
<summary><h2>Bab 1: Hambatan Fundamental Koreksi Kesalahan pada Sistem Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan mengapa teknik redundansi klasik gagal diterapkan langsung pada qubit serta merumuskan diskretisasi galat kontinu sebagai dasar semua kode kuantum.</p>
  <details>
  <summary><h3>A. Kontradiksi Teorema Tidak-Mengklon terhadap Redundansi Bit</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis larangan penyalinan keadaan tak diketahui dan pergeseran paradigma menuju keterbelitan kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara matematis mengapa penyalinan linier keadaan sembarang mustahil dilakukan serta merumuskan enkoding isometrik sebagai alternatif.</p>
  <h4>Poin bahasan</h4><p>Bukti tidak-mengklon Wootters-Zurek-Dieks; perbedaan salinan produk terhadap keadaan terbelit GHZ; konsekuensi langsung terhadap mayoritas suara klasik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan qubit $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$; operator uniter penyalin $U$; enkoding logis $|0_L\rangle, |1_L\rangle$ pada ruang kode $\mathcal{C} \subset \mathcal{H}_2^{\otimes n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji linieritas: jika $U|\psi\rangle|0\rangle = |\psi\rangle|\psi\rangle$ untuk $|0\rangle$ dan $|1\rangle$, maka $U(\alpha|0\rangle+\beta|1\rangle)|0\rangle = \alpha|00\rangle+\beta|11\rangle \neq (\alpha|0\rangle+\beta|1\rangle)^{\otimes 2}$ kecuali $\alpha\beta = 0$. Ganti penyalinan dengan isometri $V: \alpha|0\rangle+\beta|1\rangle \mapsto \alpha|0_L\rangle+\beta|1_L\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\alpha=\beta=1/\sqrt{2}$, hasil dalam antara keadaan GHZ $\frac{1}{\sqrt{2}}(|000\rangle+|111\rangle)$ dan keadaan produk $|+\rangle^{\otimes 3}$ bernilai $\langle\mathrm{GHZ}|+\rangle^{\otimes 3} = \frac{1}{\sqrt{2}}\cdot\frac{2}{2\sqrt{2}} = \frac{1}{2}$, sehingga selisih normanya adalah $\||\mathrm{GHZ}\rangle - |+\rangle^{\otimes 3}\| = \sqrt{2 - 2(1/2)} = 1$. Latihan: buktikan bahwa jika $|\langle\psi|\phi\rangle| \notin \{0,1\}$, tidak ada uniter universal yang menduplikasi keduanya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada implikasi teoretis terhadap desain kode kuantum; rincian protokol kriptografi kuantum dibahas di Buku 12, sedangkan representasi Bloch dasar di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: superposisi dan unitaritas (Buku 08). Menjadi landasan bagi Subbab 1B mengenai destruksi superposisi oleh pengukuran langsung. Sumber: Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Cambridge University Press, Bab 10, ISBN 9781107002173; doi:10.1017/CBO9780511976667.</p>
  <h4>Kesalahan umum</h4><p>Menganggap enkoding $|\psi\rangle \mapsto \alpha|000\rangle+\beta|111\rangle$ sebagai tiga salinan identik qubit.</p>
  </details>
  <details>
  <summary><h3>B. Runtuhnya Superposisi akibat Pengukuran Keadaan Data</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa inspeksi nilai bit merusak informasi kuantum dan memperkenalkan prinsip pengukuran sindrom tidak langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengukuran projektif pada data mentah dari pengukuran paritas menggunakan qubit ancilla yang menjaga koherensi logis.</p>
  <h4>Poin bahasan</h4><p>Proyektor pengukuran $P_0, P_1$; informasi paritas kolektif; ekstraksi galat tanpa membocorkan amplitudo $\alpha, \beta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator paritas dua qubit $Z_1 Z_2$; proyektor ruang sindrom $\Pi_\pm = \frac{1}{2}(I \pm Z_1 Z_2)$; ancilla $|a\rangle$ yang dibaca di akhir siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil $Z_1 Z_2$ pada keadaan $\alpha|000\rangle + \beta|111\rangle$: keduanya bernilai eigen $+1$ sehingga keadaan tidak kolaps. Bila $X_1$ terjadi, $Z_1 Z_2$ mengembalikan $-1$ sambil tetap mempertahankan perbandingan amplitudo $\alpha$ dan $\beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Telusuri evolusi keadaan $(\alpha|00\rangle+\beta|11\rangle)|0\rangle_a$ melewati dua CNOT dari qubit data ke ancilla. Latihan: tunjukkan mengapa pengukuran langsung qubit pertama mengubah probabilitas menjadi $|\alpha|^2$ dan $|\beta|^2$ tanpa fase relatif.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pada pengukuran projektif ideal; dinamika dekoreherensi lingkungan penuh dirujuk ke Buku 15.</p>
  <h4>Keterkaitan</h4><p>Mengikuti Subbab 1A dan mengantarkan konsep diskretisasi galat pada Subbab 1C. Sumber: Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Cambridge University Press, Bab 10, ISBN 9781107002173; doi:10.1017/CBO9780511976667.</p>
  <h4>Kesalahan umum</h4><p>Menyangka sindrom $Z_1 Z_2$ mampu mendeteksi nilai logis bit pertama atau kedua.</p>
  </details>
  <details>
  <summary><h3>C. Basis Pauli sebagai Landasan Diskretisasi Galat Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rotasi kontinu pada qubit dapat dikolapskan menjadi kombinasi diskret operator Pauli melalui pengukuran sindrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap operator galat $2\times 2$ dapat diekspansi dalam basis $\{I, X, Y, Z\}$ dan diproyeksikan menjadi galat diskret oleh pembacaan sindrom.</p>
  <h4>Poin bahasan</h4><p>Sifat ortogonalitas dan kelengkapan aljabar Pauli; dekomposisi rotasi kecil $\exp(-i\theta \hat{n}\cdot\vec{\sigma}/2)$; mekanisme proyeksi galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis Pauli $\mathcal{P}_1 = \{I, X, Y, Z\}$ dengan $\mathrm{Tr}(\sigma_j\sigma_k)=2\delta_{jk}$; ekspansi operator Kraus $K_\ell = c_{\ell I}I + c_{\ell X}X + c_{\ell Y}Y + c_{\ell Z}Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk galat kontinu $E = \cos(\epsilon)I - i\sin(\epsilon)X$, terapkan $E$ pada $|\psi_L\rangle$, lalu ukur sindrom. Probabilitas proyeksi ke cabang tanpa galat adalah $\cos^2\epsilon \approx 1-\epsilon^2$, sedangkan cabang $X$ murni terjadi dengan probabilitas $\sin^2\epsilon \approx \epsilon^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dekomposisikan rotasi $R_z(\pi/10)$ ke dalam $I$ dan $Z$, lalu hitung probabilitas proyeksi ke galat $Z$ diskret ($\sin^2(\pi/20) \approx 0{,}0245$). Latihan: perluas ekspansi untuk galat dua qubit pada basis tensor $\mathcal{P}_1^{\otimes 2}$.</p>
  <h4>Batas Cakupan</h4><p>Menganalisis galat qubit tunggal atau lokal yang dapat diwakili kanal Kraus; efek galat berkorelasi ruang-waktu dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat cukup bagi kode Shor dan CSS (Bab 3 dan Bab 5). Sumber: Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Cambridge University Press, Bab 10, ISBN 9781107002173; doi:10.1017/CBO9780511976667.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi kuantum hanya bekerja untuk bit-flip diskret dan gagal menghadapi pergeseran fase kecil.</p>
  </details>
  <details>
  <summary><h3>D. Model Kanal Galat Kraus untuk Desain Kode Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan deskripsi fisika kanal bising ke syarat aljabar koreksi kode melalui representasi jumlah-operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kanal depolarisasi, peredaman fase, dan peredaman amplitudo ke himpunan operator galat yang harus dikoreksi kode.</p>
  <h4>Poin bahasan</h4><p>Sifat komplet-positif penjaga-jejak (CPTP); syarat kelengkapan Kraus; perbandingan galat Pauli terhadap non-Pauli.</p>
  <h4>Definisi &amp; notasi</h4><p>Kanal $\mathcal{E}(\rho) = \sum_\ell K_\ell \rho K_\ell^\dagger$ dengan $\sum_\ell K_\ell^\dagger K_\ell = I$; kanal depolarisasi $\mathcal{E}_{\mathrm{dep}}(\rho) = (1-p)\rho + \frac{p}{3}(X\rho X + Y\rho Y + Z\rho Z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi rentang linier $\mathrm{span}\{K_\ell\}$; jika kode mampu mengoreksi himpunan basis $\{E_a\}$ dan setiap $K_\ell$ berada di rentang liniernya, maka koreksi bekerja pada kanal $\mathcal{E}$ seutuhnya berkat linieritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis operator Kraus untuk peredaman amplitudo $K_0 = \begin{pmatrix}1&0\\0&\sqrt{1-\gamma}\end{pmatrix}$, $K_1 = \begin{pmatrix}0&\sqrt{\gamma}\\0&0\end{pmatrix}$ dalam basis Pauli dan verifikasi bahwa $K_0^\dagger K_0 + K_1^\dagger K_1 = I$. Latihan: buktikan bahwa $\mathcal{E}_{\mathrm{dep}}$ simetris terhadap tiga sumbu Pauli.</p>
  <h4>Batas Cakupan</h4><p>Hanya merumuskan kanal sebagai masukan bagi syarat koreksi; sumber mikroskopis derau fisik dibahas khusus di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju syarat Knill-Laflamme pada Bab 4. Sumber: Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Cambridge University Press, Bab 10, ISBN 9781107002173; doi:10.1017/CBO9780511976667.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa peredaman amplitudo bukan kanal unital sehingga tidak selalu setara dengan kombinasi galat depolarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Metrik Fidelitas, Jarak Kode, dan Hierarki Kesalahan Logis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ukuran kinerja kode kuantum dari fidelitas minimum, jarak kode $d$, hingga laju galat per siklus koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara jarak kode $d$ dan jumlah galat maksimum $t$ yang dapat dikoreksi serta mengevaluasi fidelitas entanglement.</p>
  <h4>Poin bahasan</h4><p>Parameter kode $[[n, k, d]]$; hubungan $t = \lfloor(d-1)/2\rfloor$; laju galat logis $\varepsilon_L$; titik impas (break-even).</p>
  <h4>Definisi &amp; notasi</h4><p>Fidelitas keadaan murni $F(|\psi\rangle, \rho_f) = \langle\psi|\rho_f|\psi\rangle$; jarak minimum $d = \min_{E \in \mathcal{N}(S)\setminus S} \mathrm{wt}(E)$; ambang $t = \lfloor(d-1)/2\rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan qubit fisik dengan laju galat $p$ terhadap qubit logis jarak $d=3$ dengan probabilitas kegagalan $\varepsilon_L \approx c p^2$, evaluasi apakah $\varepsilon_L < p$ (syarat titik impas).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kode memiliki $n=7, k=1, d=3$, hitung kapasitas koreksi $t=1$ dan deteksi murni $d-1=2$. Latihan: tentukan batas minimum $p$ agar kode $3p^2 - 2p^3 < p$ (diperoleh $p < 0{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Menilai kode pada tingkat abstrak memori kuantum; perbandingan arsitektur perangkat keras fisik ada di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 1 dan mempersiapkan pembahasan kode repetisi pada Bab 2. Sumber: Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Cambridge University Press, Bab 10, ISBN 9781107002173; doi:10.1017/CBO9780511976667.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kemampuan mendeteksi $d-1$ galat dengan kemampuan mengoreksi $d-1$ galat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kode Bit-Flip dan Phase-Flip Tiga Qubit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua kode terkecil yang memisahkan koreksi galat $X$ dan $Z$, sekaligus membuktikan batas mendasar mengapa keduanya belum membentuk kode kuantum penuh.</p>
  <details>
  <summary><h3>A. Enkoding dan Sirkuit Pemulihan Kode Bit-Flip Tiga Qubit</h3></summary>
  <p><strong>Catatan:</strong> Membangun sirkuit enkoding, pembacaan sindrom, dan pemulihan untuk melindungi satu qubit logis dari satu galat bit-flip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sirkuit dua CNOT untuk enkoding, mengekstrak sindrom 2 bit via $Z_1Z_2$ dan $Z_2Z_3$, serta memetakan sindrom ke koreksi tunggal.</p>
  <h4>Poin bahasan</h4><p>Basis komputasi terkode $|0_L\rangle = |000\rangle$, $|1_L\rangle = |111\rangle$; tabel sindrom dua bit; operator pemulihan $R_j \in \{I, X_1, X_2, X_3\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta enkoding $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle \mapsto \alpha|000\rangle + \beta|111\rangle$; sindrom $s = (s_1, s_2)$ dari nilai eigen $(Z_1 Z_2, Z_2 Z_3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel keputusan: $(+1,+1) \to I$; $(-1,+1) \to X_1$; $(-1,-1) \to X_2$; $(+1,-1) \to X_3$. Terapkan pemulihan sesuai $s$ untuk mengembalikan keadaan ke ruang kode.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan probabilitas galat independen $p = 0{,}01$ per qubit, hitung probabilitas kegagalan koreksi: $p_{\mathrm{fail}} = 3p^2 - 2p^3 = 0{,}000298$, turun lebih dari 33 kali lipat dari $p$. Latihan: telusuri sindrom bila terjadi dua galat $X_1 X_2$ dan buktikan koreksi menghasilkan $X_1 X_2 X_3$ (galat logis).</p>
  <h4>Batas Cakupan</h4><p>Hanya melindungi dari galat $X$ murni; keberadaan satu galat $Z$ langsung merusak fase logis tanpa terdeteksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar separuh pertama kode Shor 9-qubit di Bab 3. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengukuran destruktif langsung pada tiga qubit data alih-alih mengukur paritas dengan ancilla.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Hadamard dan Kode Phase-Flip Tiga Qubit</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi perlindungan bit-flip menjadi perlindungan phase-flip melalui konjugasi Hadamard global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan enkoding basis $|+\rangle, |-\rangle$ dan menunjukkan kesetaraan aljabar antara deteksi $Z$ di basis $X$ dengan deteksi $X$ di basis $Z$.</p>
  <h4>Poin bahasan</h4><p>Identitas $HXH = Z$ dan $HZH = X$; basis kode $|0_L\rangle = |+++\rangle$, $|1_L\rangle = |---\rangle$; generator $X_1 X_2$ dan $X_2 X_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\psi_L\rangle = \alpha|+++\rangle + \beta|---\rangle$; pengukuran sindrom dalam basis $X$: $(X_1 X_2, X_2 X_3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan gerbang $H^{\otimes 3}$ sesudah enkoding bit-flip untuk menghasilkan enkoding phase-flip. Saat $Z_j$ terjadi, ia berubah menjadi $X_j$ di basis Hadamard sehingga dapat dideteksi dan dikoreksi dengan $Z_j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi aksi $Z_2$ pada $\alpha|+++\rangle + \beta|---\rangle = \alpha|+-+\rangle + \beta|-+-\rangle$, lalu hitung nilai eigen $X_1 X_2 = -1$ dan $X_2 X_3 = -1$. Latihan: rancang sirkuit pengukuran $X_1 X_2$ menggunakan dua CNOT dan dua Hadamard pada ancilla.</p>
  <h4>Batas Cakupan</h4><p>Tidak tahan terhadap bit-flip; kedua galat harus digabung melalui kode terkonsolidasi atau CSS.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Subbab 2A dan menjadi lapisan luar kode Shor. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Keliru mengukur $Z_1 Z_2$ pada kode $|+++\rangle$ sehingga sindrom selalu acak dan menghancurkan keadaan.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakmampuan Kode Repetisi Mengoreksi Galat Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara analitis bahwa kode tiga qubit gagal memenuhi syarat jarak minimum kuantum terhadap galat Pauli penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keberadaan galat berbobot 1 yang tidak terdeteksi atau memetakan dua keadaan kode ke hasil yang sama.</p>
  <h4>Poin bahasan</h4><p>Operator logis $Z_L = Z_1$ pada kode bit-flip; operator logis $X_L = X_1$ pada kode phase-flip; bobot operator logis.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kode bit-flip, $Z_1$ mengkomutasi dengan $Z_1 Z_2$ dan $Z_2 Z_3$, tetapi $Z_1|0_L\rangle = |0_L\rangle$ dan $Z_1|1_L\rangle = -|1_L\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah setiap pasangan galat $\{I, X, Y, Z\}$ pada qubit pertama memenuhi syarat pembedaan ortogonal. Karena $Z_1$ memberi sindrom $(+1,+1)$ sama dengan $I$, galat fase tidak terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis efek galat depolarisasi $p$ pada kode bit-flip tiga qubit: fidelitas terdegradasi linier sebesar $O(p/3)$ karena kanal $Z$ dan $Y$ lolos. Latihan: tunjukkan jarak kode bit-flip terhadap himpunan $\{I, X, Z\}$ adalah $d=1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode dengan panjang $n \ge 5$; batas Hamming kuantum dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memotivasi langsung penggabungan kode di Bab 3. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kode repetisi 3-qubit sebagai kode koreksi kesalahan kuantum universal.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kinerja Titik Impas Kode Repetisi di Bawah Derau Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana galat pada gerbang CNOT dan pembacaan ancilla menggeser ambang keberhasilan kode repetisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan propagasi galat satu putaran ekstraksi sindrom dan membandingkan skema putaran tunggal terhadap pengulangan mayoritas waktu.</p>
  <h4>Poin bahasan</h4><p>Derau pembacaan sindrom $q$; putaran pengukuran berulang $T$; galat waktu-ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas salah baca sindrom dalam $T$ putaran (ganjil): $q_{\mathrm{eff}} \approx \binom{T}{(T+1)/2} q^{(T+1)/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengatasi $q$ yang besar, ukur sindrom sebanyak $T=3$ kali berturut-turut dan ambil keputusan mayoritas sebelum menerapkan koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $q = 0{,}05$, pembacaan 3 kali menurunkan probabilitas salah tafsir sindrom menjadi $3(0{,}05)^2 - 2(0{,}05)^3 = 0{,}00725$. Latihan: hitung nilai $p$ maksimum agar probabilitas kegagalan total termasuk $q$ masih di bawah $p$.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat klasik-paralel untuk satu jenis galat; ekstraksi sindrom toleran galat penuh ada di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi awal tentang dimensi waktu pada kode permukaan (Bab 12). Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa ancilla sendiri dapat menyebarkan galat ke dua qubit data saat mengeksekusi CNOT.</p>
  </details>
  <details>
  <summary><h3>E. Demonstrasi Eksperimental Kode Repetisi Jarak Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji pelajaran empiris dari kode repetisi 1D hingga jarak $d=29$ dalam mendeteksi galat korelasi langka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kurva supresi galat logis eksponensial pada kode repetisi eksperimental dan mengidentifikasi lantai galat akibat radiasi pengion.</p>
  <h4>Poin bahasan</h4><p>Faktor supresi galat $\Lambda = \varepsilon_d / \varepsilon_{d+2}$; jarak $d=29$; peristiwa galat berkorelasi langka.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala asimptotik $\varepsilon_d \propto C \Lambda^{-(d+1)/2}$ pada rezim di bawah ambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik regresi linier pada plot $\log(\varepsilon_d)$ terhadap $d$; kemiringan negatif membuktikan supresi eksponensial, sementara pembelokan mendatar menandakan peristiwa berkorelasi di luar model independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva supresi kode repetisi 1D eksperimental dengan faktor $\Lambda = 2{,}14$ per kenaikan jarak $\Delta d = 2$, menaikkan jarak dari $d=5$ ke $d=15$ ($\Delta d = 10$, yakni 5 langkah) secara teoritis menekan laju galat logis sebesar $2{,}14^5 \approx 45\times$. Latihan: identifikasi gejala pada plot $\log(\varepsilon_d)$ terhadap $d$ yang menandakan galat tidak lagi independen.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kode permukaan 2D penuh; pembahasan eksperimen Willow distance-7 berada di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode repetisi sederhana ke riset mutakhir. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan supresi kode repetisi 1D sebagai bukti bahwa qubit logis telah terlindungi dari galat $X$ dan $Z$ sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kode Shor 9-Qubit sebagai Kode Koreksi Kuantum Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi historis Peter Shor (1995) yang mematahkan pesimisme dekoreherensi dengan menggabungkan kode phase-flip luar dan kode bit-flip dalam.</p>
  <details>
  <summary><h3>A. Konstruksi Concatenation Kode Phase-Flip dan Bit-Flip</h3></summary>
  <p><strong>Catatan:</strong> Merakit ruang kode 2-dimensi dalam ruang Hilbert $2^9$-dimensi dan menguji sifat normalisasi serta ortogonalitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis vektor basis logis $|0_L\rangle$ dan $|1_L\rangle$ secara eksplisit dari dua lapis enkoding tiga qubit.</p>
  <h4>Poin bahasan</h4><p>Tiga blok @3 qubit (total 9 qubit); basis GHZ lokal $\frac{1}{\sqrt{2}}(|000\rangle \pm |111\rangle)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|0_L\rangle = \frac{1}{2\sqrt{2}}(|000\rangle+|111\rangle)^{\otimes 3}$, $|1_L\rangle = \frac{1}{2\sqrt{2}}(|000\rangle-|111\rangle)^{\otimes 3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapis luar mengkodekan $|0\rangle \to |+++\rangle$, $|1\rangle \to |---\rangle$. Lapis dalam mengganti $|+\rangle \to \frac{|000\rangle+|111\rangle}{\sqrt{2}}$ dan $|-\rangle \to \frac{|000\rangle-|111\rangle}{\sqrt{2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung hasil dalam $\langle 0_L | 1_L \rangle = 0$ secara eksplisit menggunakan faktor blok. Latihan: gambar sirkuit enkoding 9-qubit yang terdiri atas 2 CNOT lapis luar, 3 gerbang $H$, dan 6 CNOT lapis dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoptimalkan jumlah qubit; reduksi menuju kode 7-qubit dan 5-qubit disajikan pada Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2 secara langsung dan menjadi contoh konkret pertama bagi syarat Knill-Laflamme di Bab 4. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan enkoding (bit-flip dulu baru phase-flip) tanpa mengubah generator sindrom menjadi basis yang sesuai.</p>
  </details>
  <details>
  <summary><h3>B. Generator Stabilizer dan Pengukuran Sindrom Sembilan Qubit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun delapan generator Pauli yang saling berkomutasi untuk mendeteksi semua galat tunggal $X$, $Y$, dan $Z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi komutasi berpasangan kedelapan generator dan memetakan pola sindrom 8-bit ke lokasi serta jenis galat.</p>
  <h4>Poin bahasan</h4><p>Enam generator tipe-$Z$ bobot 2 (dalam blok); dua generator tipe-$X$ bobot 6 (antar blok); degenerasi galat $Z$.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_1=Z_1Z_2, g_2=Z_2Z_3, g_3=Z_4Z_5, g_4=Z_5Z_6, g_5=Z_7Z_8, g_6=Z_8Z_9$; $g_7=X_1X_2X_3X_4X_5X_6, g_8=X_4X_5X_6X_7X_8X_9$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $g_1 \dots g_6$ untuk menemukan lokasi bit-flip $X_j$ di masing-masing blok; ukur $g_7, g_8$ untuk menemukan blok mana yang mengalami pergeseran fase $Z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa galat $Y_5 = i X_5 Z_5$ memicu sindrom $-1$ pada $g_3, g_4$ sekaligus $-1$ pada $g_7, g_8$. Latihan: susun tabel sindrom lengkap untuk seluruh $9 \times 3 = 27$ galat Pauli bobot 1.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pengukuran sindrom ideal; optimasi sirkuit ancilla berbasis flag qubit diulas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan istilah degenerasi untuk pertama kalinya sebelum dikaji formal di Bab 4. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $Z_1, Z_2, Z_3$ harus dibedakan satu per satu padahal semuanya memiliki efek ekuivalen pada ruang kode.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Galat Y dan Sifat Degenerasi Kode Shor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa galat fase di qubit mana pun dalam satu blok menghasilkan sindrom identik dan dapat dikoreksi dengan satu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $Z_1 Z_2$ adalah elemen stabilizer sehingga $Z_1$ dan $Z_2$ memiliki aksi logis yang sama pada ruang kode.</p>
  <h4>Poin bahasan</h4><p>Kode degenerat vs non-degenerat; ekuivalensi galat modulo stabilizer $E_a^\dagger E_b \in \mathcal{S}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada blok pertama, $Z_1|\psi_L\rangle = Z_2 (Z_1 Z_2)|\psi_L\rangle = Z_2|\psi_L\rangle$ sebab $Z_1 Z_2 \in \mathcal{S}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sindrom menunjukkan galat fase di blok 1, cukup terapkan $Z_1$ (atau $Z_2$ maupun $Z_3$) untuk mengembalikan keadaan secara eksak tanpa mengetahui qubit mana di blok itu yang terganggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa kode Shor memiliki total $2^8 = 256$ pola sindrom (yaitu $4^3 = 64$ pola dari enam cek-$Z$ dalam blok dan $4$ pola dari dua cek-$X$ antarblok), meskipun jumlah galat Pauli bobot $\le 1$ adalah $28$. Latihan: tunjukkan pasangan galat bobot-1 mana yang saling degenerat.</p>
  <h4>Batas Cakupan</h4><p>Mengkaji degenerasi sebatas contoh kode Shor; perumusan teoretis batas Hamming degenerat dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi mengapa kode kuantum dapat melanggar batas Hamming klasik non-degenerat. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengira adanya dua galat berbeda dengan sindrom sama otomatis membuat koreksi gagal.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Probabilitas Kegagalan dan Ambang Memori Kode Shor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas atas peluang kegagalan kode Shor terhadap kanal depolarisasi independen satu qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspansi suku terdepan $O(p^2)$ dan membandingkan titik impas terhadap qubit fisik tanpa koreksi.</p>
  <h4>Poin bahasan</h4><p>Batas atas kegagalan dua galat $\binom{9}{2}p^2$; probabilitas sukses koreksi $P_{\mathrm{succ}} = (1-p)^9 + 9p(1-p)^8$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\mathrm{fail}} \le 1 - (1-p)^9 - 9p(1-p)^8 = 36p^2 - 168p^3 + \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $p_{\mathrm{fail}}$ terhadap $p$ untuk menentukan titik impas memori ideal: selesaikan $36p^2 < p \implies p \lesssim 0{,}0278$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p = 0{,}01$, batas atas kegagalan adalah $36(0{,}01)^2 = 0{,}0036$, jauh lebih kecil daripada $p = 0{,}01$. Latihan: perbaiki batas tersebut dengan memperhitungkan kasus khusus ketika dua galat $X$ berada di blok berbeda (tetap terkoreksi!).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi memori ideal tanpa derau sirkuit; gerbang logis toleran galat dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi dibanding kode Steane [[7,1,3]] (Bab 5). Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\binom{9}{2}p^2$ sebagai probabilitas eksak kegagalan tanpa menyadari beberapa pola dua galat masih dapat dikoreksi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Konseptual dan Kelemahan Efisiensi Kode Shor</h3></summary>
  <p><strong>Catatan:</strong> Menilai pencapaian historis Shor (1995) dalam sejarah fisika kuantum sekaligus mengidentifikasi rasio pengkodean rendahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju kode $k/n = 1/9$, bobot stabilizer maksimum 6, dan keterbatasan implementasi lokal 2D.</p>
  <h4>Poin bahasan</h4><p>Laju kode $R = k/n = 1/9$; bobot generator maksimum $w_{\max} = 6$; ketidakefisienan terhadap kode [[7,1,3]] dan [[5,1,3]].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan parameter: Shor $[[9,1,3]]$ ($w_{\max}=6$), Steane $[[7,1,3]]$ ($w_{\max}=4$), Laflamme $[[5,1,3]]$ ($w_{\max}=4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kode menggunakan tiga metrik: efisiensi qubit ($k/n$), bobot stabilizer (biaya sirkuit ancilla), dan struktur topologi koneksi qubit.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa kode Shor sanggup mengoreksi 1 galat sebarang tetapi tidak memiliki implementasi transversal gerbang Hadamard langsung. Latihan: rangkum perbedaan struktural antara kode Shor dan kode CSS simetris.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi konseptual kode Shor; detail topologi qLDPC modern dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka perumusan teoretis umum Knill-Laflamme di Bab 4. Sumber: Shor (1995), Phys. Rev. A 52, R2493, doi:10.1103/PhysRevA.52.R2493; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kode yang ditemukan paling awal juga memiliki sifat transversal paling lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Syarat Knill-Laflamme dan Batas Informasi Kode Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan landasan teoretis formal bagi semua kode koreksi kesalahan kuantum melalui teorema perlu dan cukup Knill-Laflamme serta batas pengkodean fundamental.</p>
  <details>
  <summary><h3>A. Teorema Perlu dan Cukup Knill-Laflamme</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kriteria aljabar eksak agar suatu subruang kode dapat memulihkan himpunan galat linear tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan matriks Hermitian $C_{ab}$ untuk menguji apakah dua galat $E_a, E_b$ memetakan ruang kode ke subruang ortogonal atau secara degenerat.</p>
  <h4>Poin bahasan</h4><p>Proyektor ruang kode $P$; matriks skalar Hermitian $C_{ab}$; syarat koreksi eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>$P E_a^\dagger E_b P = C_{ab} P$, dengan $C_{ab} = C_{ba}^*$ tidak bergantung pada keadaan dalam ruang kode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung aksi $E_a^\dagger E_b$ pada basis kode $\{|i_L\rangle\}$; (2) periksa elemen luar diagonal $\langle i_L|E_a^\dagger E_b|j_L\rangle = 0$ untuk $i \neq j$; (3) periksa elemen diagonal bernilai sama untuk semua $i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji syarat pada kode Shor untuk pasangan $E_a = Z_1$ dan $E_b = Z_2$: $P Z_1 Z_2 P = 1\cdot P$, jadi $C_{ab} = 1$ (degenerat!). Latihan: buktikan syarat gagal pada kode bit-flip 3-qubit untuk $E_a = I, E_b = Z_1$.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan syarat eksak; skema koreksi hampiran (approximate QEC) diperkenalkan singkat di Subbab 4E.</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema sentral yang menyatukan kode Shor (Bab 3), CSS (Bab 5), dan stabilizer (Bab 6). Sumber: Knill & Laflamme (1997), Phys. Rev. A 55, 900, arXiv:quant-ph/9604034; Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Mengharuskan $C_{ab}$ selalu berupa matriks identitas $\delta_{ab}$ (mengabaikan kode degenerat).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Eksplisit Operator Pemulihan Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan peta pemulihan CPTP dari matriks $C_{ab}$ melalui diagonalisasi uniter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara membangun pengukuran sindrom projektif dan koreksi uniter $R_k$ ketika $P E_a^\dagger E_b P = C_{ab} P$ dipenuhi.</p>
  <h4>Poin bahasan</h4><p>Transformasi diagonalisasi $C = u^\dagger d u$; operator galat baru $F_k = \sum_a u_{ka} E_a$; dekomposisi polar $F_k P = U_k \sqrt{d_k} P$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $d_k > 0$, definisikan $R_k = U_k^\dagger P_k$ dengan $P_k = U_k P U_k^\dagger$. Maka $\mathcal{R}(\mathcal{E}(\rho)) = \sum_k R_k \mathcal{E}(\rho) R_k^\dagger = \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagonalisasi matriks Hermitian $C_{ab}$ untuk menghilangkan tumpang tindih non-diagonal antar galat, lalu konstruksi proyektor $P_k$ ke subruang hasil galat yang saling ortogonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Konstruksi $R_k$ untuk kanal depolarisasi pada kode bit-flip yang menerima galat $\{I, X_1, X_2, X_3\}$ di mana $C = \mathrm{diag}(1-p, p/3, p/3, p/3)$. Latihan: buktikan kelengkapan $\sum_k R_k^\dagger R_k = I$ dengan menambah proyektor komplemen $P_\perp$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoptimalkan kedalaman sirkuit ancilla; konstruksi gerbang fisik ada di Bab 6 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil Subbab 4A. Sumber: Knill & Laflamme (1997), Phys. Rev. A 55, 900, arXiv:quant-ph/9604034; Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Melupakan proyektor komplemen $P_\perp$ sehingga peta pemulihan gagal memenuhi sifat trace-preserving.</p>
  </details>
  <details>
  <summary><h3>C. Batas Hamming Kuantum untuk Kode Non-Degenerat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas efisiensi pengepakan ruang Hilbert untuk kode koreksi kuantum non-degenerat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah minimum qubit fisik $n$ untuk melindungi $k$ qubit logis terhadap $t$ galat sebarang.</p>
  <h4>Poin bahasan</h4><p>Jumlah pola Pauli bobot $\le t$: $\sum_{j=0}^{t} 3^j \binom{n}{j}$; dimensi ruang kode $2^k$; dimensi total $2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{j=0}^{t} 3^j \binom{n}{j} 2^k \le 2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=1, t=1$, evaluasi pertidaksamaan $1 + 3n \le 2^{n-1}$ untuk setiap bilangan bulat $n \ge 3$ guna mencari kode terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil Python: $n=3: 10 \le 4$ (salah); $n=4: 13 \le 8$ (salah); $n=5: 16 \le 16$ (tepat jenuh!); $n=6: 19 \le 32$; $n=7: 22 \le 64$. Latihan: cari nilai minimum $n$ untuk mengoreksi $t=2$ galat pada $k=1$ (diperoleh $n \ge 10$ untuk non-degenerat).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku mutlak untuk kode non-degenerat; kode degenerat tertentu dapat mendekati atau melampaui versi naif batas ini pada $t$ besar.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pencarian kode sempurna $[[5,1,3]]$ pada Bab 6. Sumber: Knill & Laflamme (1997), Phys. Rev. A 55, 900, arXiv:quant-ph/9604034; Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas Hamming kuantum melarang keberadaan kode degenerat dengan laju sedikit lebih tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Batas Singleton Kuantum dan Kode Jarak Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas $n - k \ge 2(d-1)$ menggunakan prinsip tidak-mengklon untuk partisi qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat koreksi penghapusan (erasure) untuk membatasi jarak kode kuantum maksimum pada setiap panjang blok $n$.</p>
  <h4>Poin bahasan</h4><p>Kode kuantum MDS (Maximum Distance Separable); syarat penghapusan dua bagian; batas Singleton.</p>
  <h4>Definisi &amp; notasi</h4><p>$n - k \ge 2(d - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $n$ qubit ke dalam tiga bagian $A, B$ berukuran masing-masing $d-1$ dan $C$ berukuran $n - 2(d-1)$. Karena baik $A$ maupun $B$ dapat dihapus dan dipulihkan, teorema tidak-mengklon menuntut informasi logis tidak boleh bergantung hanya pada $A$ atau $B$, sehingga ukuran $C$ harus minimal $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kode $[[5,1,3]]$: $5 - 1 = 4 = 2(3-1)$, sehingga ia kode MDS kuantum! Uji kode Steane $[[7,1,3]]$: $6 > 4$. Latihan: buktikan tidak ada kode $[[4,1,3]]$ yang dapat mengoreksi 1 galat sebarang.</p>
  <h4>Batas Cakupan</h4><p>Batas berlaku tanpa syarat untuk semua kode kuantum baik degenerat maupun non-degenerat.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap batas Hamming (Subbab 4C) dan menjadi panduan bagi keluarga kode qLDPC (Bab 16). Sumber: Knill & Laflamme (1997), Phys. Rev. A 55, 900, arXiv:quant-ph/9604034; Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan batas Singleton klasik $n - k \ge d - 1$ tanpa faktor pengali 2.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi Kesalahan Hampiran dan Teorema Batas Peredaman Amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peluang efisiensi pengkodean lebih tinggi bila syarat Knill-Laflamme dilonggarkan secara terkontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koreksi eksak terhadap koreksi hampiran dengan ralat kecil $O(\gamma^2)$ untuk kanal asimetris seperti peredaman amplitudo.</p>
  <h4>Poin bahasan</h4><p>Kode 4-qubit Leung dkk. $[[4,1,2]]$; kesalahan sisa $O(\gamma^2)$; fidelitas entanglement hampiran.</p>
  <h4>Definisi &amp; notasi</h4><p>$P E_a^\dagger E_b P = C_{ab} P + O(\gamma^2)$; enkoding 4-qubit $|0_L\rangle = \frac{1}{\sqrt{2}}(|0000\rangle+|1111\rangle)$, $|1_L\rangle = \frac{1}{\sqrt{2}}(|0011\rangle+|1100\rangle)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih mengoreksi semua galat Pauli secara simetris, desain ruang kode agar komponen dominan $K_0, K_1$ dari peredaman amplitudo memenuhi syarat Knill-Laflamme hingga orde linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa pada kode 4-qubit, bobot Hamming kedua kata kode genap dan peluang peluruhan tunggal terbedakan hingga koreksi orde $\gamma$, melampaui batas Hamming naif $n=5$ untuk kanal khusus tersebut. Latihan: identifikasi alasan kode 4-qubit tetap gagal mengoreksi galat depolarisasi penuh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya sebagai perluasan batas syarat eksak; aplikasi derau bias pada qubit bosonik/cat ada di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka kelas kode aljabar CSS pada Bab 5. Sumber: Knill & Laflamme (1997), Phys. Rev. A 55, 900, arXiv:quant-ph/9604034; Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kode 4-qubit sanggup mengoreksi semua galat Pauli tunggal secara eksak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konstruksi Calderbank-Shor-Steane (CSS) dan Kode Steane [[7,1,3]]</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan teori kode linier klasik ke ranah kuantum melalui konstruksi CSS dan membedah kode Steane 7-qubit yang sangat simetris.</p>
  <details>
  <summary><h3>A. Kode Linier Klasik, Matriks Pengecek Paritas, dan Dualitas</h3></summary>
  <p><strong>Catatan:</strong> Meninjau ringkas notasi $[n, k, d]$ klasik dan syarat ortogonalitas dual sebagai prasyarat konstruksi CSS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkonstruksi matriks generator $G$, matriks pengecek paritas $H$, dan kode dual $C^\perp$ atas lapangan biner $\mathbb{F}_2$.</p>
  <h4>Poin bahasan</h4><p>Lapangan biner $\mathbb{F}_2$; jarak Hamming $d$; hubungan $H G^T = 0 \pmod 2$; syarat $C_2 \subset C_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode linier $C = \{x G : x \in \mathbb{F}_2^k\}$; dual $C^\perp = \{y \in \mathbb{F}_2^n : y \cdot c = 0 \;\forall c \in C\}$; syarat mengandung-dual $C^\perp \subset C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kode Hamming klasik $[7,4,3]$ mengandung dualnya $[7,3,4]$: pastikan setiap baris $H$ memiliki bobot genap dan saling ortogonal modulo 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $H H^T \pmod 2$ untuk matriks paritas Hamming $3 \times 7$ standar; seluruh entri bernilai $0 \pmod 2$ sehingga $C^\perp \subset C$. Latihan: verifikasi jarak minimum $C^\perp$ bernilai 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada sifat kode biner linier yang dipakai di CSS; teori kode klasik luas di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat aljabar langsung untuk Subbab 5B. Sumber: Calderbank & Shor (1996), Phys. Rev. A 54, 1098, doi:10.1103/PhysRevA.54.1098; Steane (1996), Phys. Rev. Lett. 77, 793, doi:10.1103/PhysRevLett.77.793.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat inklusi $C_2 \subset C_1$ sehingga generator $X$ dan $Z$ tidak saling berkomutasi.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Umum Kode CSS dari Pasangan Kode Klasik</h3></summary>
  <p><strong>Catatan:</strong> Membangun keadaan logis kuantum dari koset $C_1 / C_2$ dan membuktikan pemisahan bersih koreksi bit-flip dan phase-flip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan basis logis CSS, parameter $[[n, k_1 - k_2, d]]$, serta mekanisme koreksi dua tahap via transformasi Hadamard.</p>
  <h4>Poin bahasan</h4><p>Koset $x + C_2$ dengan $x \in C_1$; dimensi kode $k = k_1 - k_2$; jarak $d \ge \min(d_1, d_2^\perp)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|x + C_2\rangle = \frac{1}{\sqrt{|C_2|}} \sum_{y \in C_2} |x + y\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1: ukur paritas $H_1$ (basis $Z$) untuk mengoreksi galat $X$. Tahap 2: terapkan $H^{\otimes n}$, ukur paritas $H_2^\perp$ (basis $X$ asli) untuk mengoreksi galat $Z$, lalu kembalikan dengan $H^{\otimes n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan transformasi $H^{\otimes n}$ pada $|x + C_2\rangle$ dan buktikan menghasilkan $\frac{1}{\sqrt{|C_1^\perp|}} \sum_{z \in C_1^\perp} (-1)^{x\cdot z} |z\rangle$ (superposisi koset di $C_2^\perp / C_1^\perp$). Latihan: hitung laju kode asimptotik Calderbank-Shor $k/n = 1 - 2H_2(2t/n)$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pada kode CSS; kode non-CSS (seperti [[5,1,3]]) membutuhkan formalisme stabilizer penuh di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung contoh utama kode Steane pada Subbab 5C. Sumber: Calderbank & Shor (1996), Phys. Rev. A 54, 1098, doi:10.1103/PhysRevA.54.1098; Steane (1996), Phys. Rev. Lett. 77, 793, doi:10.1103/PhysRevLett.77.793.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kode $C_1$ dan $C_2$ yang keduanya memiliki jarak kecil sehingga $d$ turun meski $n$ besar.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur dan Enkoding Kode Steane [[7,1,3]]</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan struktur eksplisit kode Steane dari kode Hamming $[7,4,3]$ dan dualnya $[7,3,4]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis keenam generator stabilizer bobot 4, kedua keadaan logis $|0_L\rangle, |1_L\rangle$, serta sirkuit enkoding 7-qubit.</p>
  <h4>Poin bahasan</h4><p>Tiga generator $X$ bobot 4; tiga generator $Z$ bobot 4; operator logis transversal $X_L = X^{\otimes 7}, Z_L = Z^{\otimes 7}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Generator $X_4 X_5 X_6 X_7$, $X_2 X_3 X_6 X_7$, $X_1 X_3 X_5 X_7$, dan tiga padanan $Z$ pada indeks identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena semua generator $X$ dan $Z$ memiliki irisan 0, 2, atau 4 qubit (selalu genap!), seluruh 6 generator saling berkomutasi. Enkoding membentuk superposisi merata dari 8 kata kode berparitas genap untuk $|0_L\rangle$ dan ganjil untuk $|1_L\rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa bahwa sindrom galat $X_j$ pada ketiga generator $Z$ membentuk representasi biner 3-bit dari indeks $j \in \{1,\dots,7\}$ (misal $X_5 \to (1,0,1)_2 = 5$). Latihan: tulis kedelapan basis $|0_L\rangle$ dari ruang baris $H$.</p>
  <h4>Batas Cakupan</h4><p>Analisis pada skala kode tunggal; kode Steane terkonkatenasi dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi kandidat utama gerbang transversal Clifford di Bab 10. Sumber: Calderbank & Shor (1996), Phys. Rev. A 54, 1098, doi:10.1103/PhysRevA.54.1098; Steane (1996), Phys. Rev. Lett. 77, 793, doi:10.1103/PhysRevLett.77.793.</p>
  <h4>Kesalahan umum</h4><p>Menganggap irisan ganjil antar dukungan generator $X$ dan $Z$ masih dapat membentuk stabilizer CSS yang sah.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Transversalitas Clifford pada Kode Steane</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa gerbang $H$, $S$, dan CNOT bekerja secara transversal pada kode Steane [[7,1,3]].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi aksi bitwise $H^{\otimes 7}$, $(S^\dagger)^{\otimes 7}$, dan $\mathrm{CNOT}^{\otimes 7}$ pada generator dan operator logis.</p>
  <h4>Poin bahasan</h4><p>Grup Clifford; gerbang transversal; ketiadaan propagasi galat antar-qubit dalam satu blok.</p>
  <h4>Definisi &amp; notasi</h4><p>$H^{\otimes 7} |0_L\rangle = |+_L\rangle$, $H^{\otimes 7} |1_L\rangle = |-_L\rangle$; $(S^\dagger)^{\otimes 7} Z_L (S)^{\otimes 7} = Z_L$, $(S^\dagger)^{\otimes 7} X_L (S)^{\otimes 7} = Y_L$ (karena $7 \equiv 3 \pmod 4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji aksi konjugasi setiap gerbang bitwise pada himpunan generator $\mathcal{S}$: jika $U \mathcal{S} U^\dagger = \mathcal{S}$, maka $U$ mempertahankan ruang kode tanpa memicu galat terlarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa $\mathrm{CNOT}^{\otimes 7}$ memetakan $X_L \otimes I_L \mapsto X_L \otimes X_L$ dan $I_L \otimes Z_L \mapsto Z_L \otimes Z_L$ sekaligus mempertahankan seluruh 12 generator blok kontrol dan target. Latihan: jelaskan mengapa gerbang $T$ tidak transversal pada kode Steane.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan teorema Eastin-Knill untuk gerbang non-Clifford dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan historis kode Steane dipakai dalam bukti ambang awal (Bab 9). Sumber: Calderbank & Shor (1996), Phys. Rev. A 54, 1098, doi:10.1103/PhysRevA.54.1098; Steane (1996), Phys. Rev. Lett. 77, 793, doi:10.1103/PhysRevLett.77.793.</p>
  <h4>Kesalahan umum</h4><p>Memakai $S^{\otimes 7}$ tanpa memperhatikan tanda minus dari $i^7 = -i$ sehingga mengimplementasikan $S_L^\dagger$ bukan $S_L$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Efisiensi Kode Shor [[9,1,3]] versus Steane [[7,1,3]]</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya sumber daya, bobot stabilizer, batas atas kegagalan, dan kemudahan implementasi kedua kode bersejarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan kuantitatif pada laju kode, bobot stabilizer, probabilitas kegagalan $O(p^2)$, dan transversalitas.</p>
  <h4>Poin bahasan</h4><p>Laju kode $1/7$ vs $1/9$; bobot stabilizer $4$ vs $6$; batas atas dua galat $\binom{7}{2}p^2 = 21p^2$ vs $36p^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $p=0{,}01$: $p_{\mathrm{fail}}^{\mathrm{Steane}} \le 21(10^{-4}) = 0{,}0021$, $p_{\mathrm{fail}}^{\mathrm{Shor}} \le 36(10^{-4}) = 0{,}0036$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga sumbu desain: jumlah qubit data, beban pembacaan ancilla ($w_{\max}$), dan dukungan gerbang transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio peningkatan batas atas kegagalan: $36/21 \approx 1{,}71\times$ lebih ketat pada Steane karena lebih sedikit pasangan qubit yang bisa gagal serentak. Latihan: identifikasi skenario derau bias fase sangat tinggi ketika struktur blok Shor tetap menarik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan surface code (Bab 12) atau kode bosonik (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka formalisme stabilizer umum Daniel Gottesman di Bab 6. Sumber: Calderbank & Shor (1996), Phys. Rev. A 54, 1098, doi:10.1103/PhysRevA.54.1098; Steane (1996), Phys. Rev. Lett. 77, 793, doi:10.1103/PhysRevLett.77.793.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Steane [[7,1,3]] juga merupakan kode kuantum terkecil (sebenarnya masih ada [[5,1,3]]).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Formalisme Stabilizer dan Kode Sempurna Lima Qubit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa universal koreksi kesalahan kuantum—grup Pauli, subgrup abelian stabilizer, normalizer, dan formalisme symplectic—serta kode optimal [[5,1,3]].</p>
  <details>
  <summary><h3>A. Grup Pauli n-Qubit dan Subgrup Abelian Stabilizer</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan grup Pauli $\mathcal{P}_n$, aturan komutasi/antikomutasi, serta ruang kode sebagai ruang eigen bersama $+1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dimensi ruang kode $2^{n-r}$ dari $r$ generator stabilizer independen yang saling berkomutasi dan tidak memuat $-I$.</p>
  <h4>Poin bahasan</h4><p>Grup Pauli $\mathcal{P}_n$ berorde $4^{n+1}$; subgrup stabilizer $\mathcal{S} = \langle g_1, \dots, g_r \rangle$; syarat $-I \notin \mathcal{S}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_\mathcal{S} = \{|\psi\rangle \in (\mathbb{C}^2)^{\otimes n} : g|\psi\rangle = |\psi\rangle \;\forall g \in \mathcal{S}\}$; $\dim(V_\mathcal{S}) = 2^{n-r}$ sehingga $k = n - r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memvalidasi himpunan generator $\{g_1,\dots,g_r\}$: (1) pastikan setiap pasang saling berkomutasi; (2) pastikan tak ada generator yang merupakan hasil kali generator lain; (3) pastikan $-I$ tidak terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa jika suatu $g \in \mathcal{S}$ berbentuk $-I$, maka ruang eigen $+1$ hanya berisi vektor nol. Latihan: hitung jumlah generator independen yang dibutuhkan untuk kode $[[7,1,3]]$ ($r=6$) dan $[[5,1,3]]$ ($r=4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kode subsistem gauge (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menyediakan fondasi aljabar untuk seluruh sisa buku mulai dari Bab 6B hingga Bab 19. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kondisi $-I \notin \mathcal{S}$ saat memilih tanda generator stabilizer.</p>
  </details>
  <details>
  <summary><h3>B. Normalizer, Sentralizer, dan Operator Logis Kode</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi seluruh operator yang melestarikan ruang kode namun berpotensi bertindak nontrivial pada qubit logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan stabilizer trivial ($\mathcal{S}$) dari operator logis nontrivial ($\mathcal{N}(\mathcal{S}) \setminus \mathcal{S}$) serta menurunkan definisi jarak kode $d$.</p>
  <h4>Poin bahasan</h4><p>Normalizer $\mathcal{N}(\mathcal{S}) = \{E \in \mathcal{P}_n : E \mathcal{S} E^\dagger = \mathcal{S}\}$; sentralizer $\mathcal{C}(\mathcal{S})$; operator logis $\bar{X}_j, \bar{Z}_j$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\mathcal{S} \subset \mathcal{P}_n$ tanpa $-I$, berlaku $\mathcal{N}(\mathcal{S}) = \mathcal{C}(\mathcal{S})$; jarak $d = \min_{E \in \mathcal{N}(\mathcal{S})\setminus\mathcal{S}} \mathrm{wt}(E)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan operator logis $(\bar{X}_j, \bar{Z}_j)$ sehingga $\{\bar{X}_j, \bar{Z}_j\} = 0$, $[\bar{X}_i, \bar{Z}_j] = 0$ untuk $i\neq j$, dan semuanya berkomutasi dengan $\mathcal{S}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode Steane [[7,1,3]], buktikan $X_1 X_2 X_3$ juga merupakan representasi sah bagi $\bar{X}$ karena berbeda dengan $X^{\otimes 7}$ sejauh generator stabilizer $X_4 X_5 X_6 X_7$. Latihan: jelaskan arti fisik dari fakta $\min \mathrm{wt}(\bar{X}) = 3$.</p>
  <h4>Batas Cakupan</h4><p>Mengkaji operator logis dalam grup Pauli; gerbang logis non-Pauli (Clifford dan $T$) dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan syarat Knill-Laflamme menjadi uji komutasi sederhana pada Subbab 6C. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu operator logis hanya punya satu bentuk fisik tunggal pada qubit data.</p>
  </details>
  <details>
  <summary><h3>C. Representasi Biner Symplectic dan Uji Komutasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi perkalian dan komutasi operator Pauli menjadi aljabar linier modulo 2 yang mudah diprogram di komputer klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis matriks cek paritas $[H_X \mid H_Z]$ berukuran $r \times 2n$ dan menggunakan hasil dalam symplectic untuk memeriksa komutasi.</p>
  <h4>Poin bahasan</h4><p>Vektor biner $(x \mid z) \in \mathbb{F}_2^{2n}$; matriks symplectic $\Lambda = \begin{pmatrix}0&I_n\\I_n&0\end{pmatrix}$; syarat komutasi $H \Lambda H^T = 0 \pmod 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$X^x Z^z \leftrightarrow (x \mid z)$; dua operator berkomutasi jika dan hanya jika $x_1 \cdot z_2 + z_1 \cdot x_2 = 0 \pmod 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun matriks cek paritas $r \times 2n$, lalu hitung sindrom $s = H \Lambda e^T \pmod 2$ untuk vektor galat $e = (e_X \mid e_Z)$. Vektor $s$ langsung mengungkap generator mana yang antikomutasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Representasikan $g_1 = X Z Z X I$ sebagai $(1,0,0,1,0 \mid 0,1,1,0,0)$ dan uji komutasi terhadap $g_2 = I X Z Z X = (0,1,0,0,1 \mid 0,0,1,1,0)$: hasil dalam symplectic $= 0+0+0+1+0 + 0+1+0+0+0 = 2 \equiv 0 \pmod 2$. Latihan: tulis skrip singkat untuk memverifikasi kemerdekaan linier baris matriks $H$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada representasi aljabar; kompleksitas dekoding grafis dibahas di Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk membuktikan kode [[5,1,3]] dan merancang kode qLDPC (Bab 16). Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perkalian matriks biasa $H H^T$ alih-alih produk symplectic $H \Lambda H^T$.</p>
  </details>
  <details>
  <summary><h3>D. Kode Sempurna Lima Qubit [[5,1,3]] (Laflamme-Gottesman)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kode koreksi kuantum terkecil yang sanggup mengoreksi satu galat Pauli sembarang dan menjenuhkan batas Hamming kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi komutasi empat generator siklik kode [[5,1,3]], memeriksa keunikan seluruh 15 sindrom bobot 1, dan mengkonstruksi operator logis.</p>
  <h4>Poin bahasan</h4><p>Generator siklik $g_1 = XZZXI$, $g_2 = IXZZX$, $g_3 = XIXZZ$, $g_4 = ZXIXZ$; parameter $[[5,1,3]]$; sifat non-degenerat sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah sindrom tersedia: $2^4 = 16$; jumlah pola galat $\le 1$: $1 + 5\times 3 = 16$; pemetaan satu-ke-satu sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan setiap operator Pauli bobot 1 keempat generator untuk menyusun tabel 16 entri sindrom unik 4-bit. Operator logis dapat dipilih sebagai $\bar{X} = X^{\otimes 5}$ dan $\bar{Z} = Z^{\otimes 5}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung sindrom untuk galat $Y_1 = i X_1 Z_1$: antikomutasi dengan $g_1$ (karena $Y_1$ antikomutasi dengan $X_1$), komutasi dengan $g_2$ ($I_1$), antikomutasi dengan $g_3$ ($X_1$), dan antikomutasi dengan $g_4$ ($Z_1$), menghasilkan sindrom $(1,0,1,1)$. Latihan: buktikan tidak ada dua galat bobot-1 dengan sindrom identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memiliki implementasi CSS terpisah; sifat gerbang transversal terbatas dibandingkan Steane.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan realisasi praktis dari batas Hamming dan Singleton Bab 4. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memisahkan sindrom $X$ dan $Z$ secara independen pada kode non-CSS [[5,1,3]].</p>
  </details>
  <details>
  <summary><h3>E. Grup Clifford dan Teorema Gottesman-Knill</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara konjugasi stabilizer oleh gerbang Clifford dan kemampuan simulasi efisien klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak evolusi generator stabilizer melewati gerbang $H$, $S$, dan CNOT tanpa menulis vektor keadaan berdimensi $2^n$.</p>
  <h4>Poin bahasan</h4><p>Grup Clifford $\mathcal{C}_n$; aturan transformasi $H: X\leftrightarrow Z$, $S: X\to Y, Z\to Z$, $\mathrm{CNOT}: X_c\to X_c X_t, Z_t\to Z_c Z_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas simulasi klasik sirkuit Clifford $n$-qubit dengan $m$ gerbang: $O(n^2 m)$ (skala polinomial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui setiap baris pada tabel tableau stabilizer saat gerbang Clifford diterapkan; pembaruan hanya mengubah baris matriks biner dan satu bit fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Lacak pasangan generator awal $(Z_1, Z_2)$ melewati $H_1$ lalu $\mathrm{CNOT}_{12}$: $(Z_1, Z_2) \xrightarrow{H_1} (X_1, Z_2) \xrightarrow{\mathrm{CNOT}} (X_1 X_2, Z_1 Z_2)$, yaitu keadaan Bell $|\Phi^+\rangle$. Latihan: jelaskan mengapa sirkuit QEC murni Clifford dapat disimulasikan secara efisien pada ribuan qubit (dasar simulator Stim).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi sirkuit dengan banyak gerbang non-Clifford ($T$); keterbatasan kecepatan kuantum dirujuk ke Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan metodologis bagi simulasi ambang modern (Bab 14 dan Bab 15). Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menyangka keberadaan keterbelitan besar otomatis membuat sirkuit mustahil disimulasikan secara klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kode Deteksi Kesalahan dan Strategi Post-Selection</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kelas kode jarak $d=2$ yang mendeteksi galat tunggal tanpa mengoreksinya, sebagai blok penyusun eksperimen awal dan protokol deteksi pasca-seleksi.</p>
  <details>
  <summary><h3>A. Kode [[4,2,2]] dan Pengenalan Deteksi Galat Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kode stabilizer terkecil yang menyandikan dua qubit logis sambil mendeteksi satu galat Pauli tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kedua generator bobot 4, empat operator logis bobot 2, dan aturan membuang tembakan (discard) bila sindrom nontrivial.</p>
  <h4>Poin bahasan</h4><p>Parameter $[[4,2,2]]$; generator $XXXX$ dan $ZZZZ$; laju kode $1/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator logis: $\bar{X}_1 = X_1 X_2, \bar{Z}_1 = Z_1 Z_3$; $\bar{X}_2 = X_1 X_3, \bar{Z}_2 = Z_1 Z_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap galat bobot 1 antikomutasi dengan tepat satu generator ($XXXX$ atau $ZZZZ$), sehingga selalu terdeteksi. Jika sindrom $\neq (0,0)$, hasil komputasi dibuang (post-selected out).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung peluang retensi tembakan setelah satu putaran galat independen $p = 0{,}01$: $P_{\mathrm{keep}} = (1-p)^4 \approx 0{,}9606$, dan laju galat sisa post-selected turun menjadi $O(p^2)$. Latihan: buktikan $X_1 X_2$ dan $Z_1 Z_3$ saling antikomutasi sementara $X_1 X_2$ dan $Z_1 Z_2$ saling berkomutasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu mengoreksi galat secara aktif; tidak cocok untuk komputasi sangat dalam karena tingkat penolakan tumbuh eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode stabilizer Bab 6 ke protokol distilasi keadaan sihir (Bab 10). Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengira kode [[4,2,2]] dapat menentukan qubit mana yang mengalami galat hanya dari dua bit sindrom.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Tingkat Keberhasilan vs Tingkat Penolakan pada Post-Selection</h3></summary>
  <p><strong>Catatan:</strong> Mengukur biaya pengulangan eksponensial akibat membuang percobaan saat kedalaman sirkuit meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan jumlah percobaan rata-rata $1/P_{\mathrm{keep}}^D$ sebagai fungsi kedalaman sirkuit $D$ dan laju galat $p$.</p>
  <h4>Poin bahasan</h4><p>Rasio post-selection; eksponensial decay $e^{-\lambda D}$; ambang kedalaman praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang diterima pada sirkuit berisi $N_g$ gerbang dengan laju galat $p$: $P_{\mathrm{accept}} \approx (1 - p)^{N_g} \approx e^{-p N_g}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas atas $N_g$ agar laju pengulangan $1/P_{\mathrm{accept}}$ tetap layak secara waktu eksperimen (misal $< 10^3$ kali).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p = 0{,}005$, setelah $N_g = 200$ gerbang, $P_{\mathrm{accept}} \approx e^{-1} = 0{,}368$; namun pada $N_g = 2000$, $P_{\mathrm{accept}} \approx e^{-10} = 4{,}5 \times 10^{-5}$ (butuh $>22{.}000$ ulangan). Latihan: bandingkan dengan kebutuhan kode koreksi aktif.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi post-selection pada sirkuit deteksi umum; protokol mitigasi error non-kode dirujuk ke Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa komputasi kuantum skala besar mutlak memerlukan koreksi aktif. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan fidelitas tinggi berbasis post-selection tanpa menyatakan fraksi data yang dibuang.</p>
  </details>
  <details>
  <summary><h3>C. Kode Iceberg [[2m, 2m-2, 2]] untuk Skalabilitas Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ide [[4,2,2]] ke panjang genap sebarang $n = 2m$ dengan dua generator global saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan keluarga kode ber-overhead konstan 2 qubit tambahan untuk deteksi satu galat pada banyak qubit logis.</p>
  <h4>Poin bahasan</h4><p>Parameter $[[2m, 2m-2, 2]]$; generator $X^{\otimes 2m}$ dan $Z^{\otimes 2m}$; overhead qubit konstan $2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kode $R = \frac{2m-2}{2m} = 1 - \frac{1}{m} \to 1$ untuk $m$ besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun generator global $X^{\otimes 2m}$ dan $Z^{\otimes 2m}$; keduanya berkomutasi karena $2m$ genap. Semua operator Pauli bobot 1 antikomutasi dengan minimal satu generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $m=5$ ($n=10$), kode $[[10, 8, 2]]$ menyandikan 8 qubit logis dengan rasio $80\%$. Latihan: identifikasi galat bobot 2 mana yang menjadi tak terdeteksi pada kode Iceberg.</p>
  <h4>Batas Cakupan</h4><p>Bobot stabilizer tumbuh linier dengan $n$ sehingga rentan terhadap galat propagasi saat ekstraksi sindrom besar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan menuju syarat bobot terbatas (LDPC) di Bab 16. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa satu siklus pengukuran generator bobot-$2m$ dapat memperparah peluang penolakan karena melibatkan lebih banyak CNOT.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Galat Penghapusan (Erasure) dengan Lokasi Terketahui</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan dramatis ketika sistem fisik mampu menandai qubit mana yang hilang atau bocor ke luar ruang komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapasitas koreksi erasure ($d-1$) terhadap galat Pauli tak diketahui ($\lfloor(d-1)/2\rfloor$).</p>
  <h4>Poin bahasan</h4><p>Galat penghapusan (erasure); kapasitas koreksi hingga $d - 1$ penghapusan terdeteksi; aplikasi qubit atom netral/foton.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika lokasi $e$ penghapusan diketahui, kode jarak $d$ mampu mengoreksi hingga $e \le d - 1$ penghapusan secara sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti qubit yang terhapus dengan keadaan campuran maksimal $I/2$, lalu ukur stabilizer; posisi yang diketahui mereduksi masalah dekoding menjadi penyelesaian sistem persamaan linier biner.</p>
  <h4>Contoh &amp; latihan</h4><p>Kode $[[4,2,2]]$ mampu mengoreksi 1 penghapusan tunggal (karena $d-1=1$), jauh melampaui kemampuannya yang nol terhadap koreksi galat Pauli. Latihan: jelaskan mengapa ambang kode permukaan meningkat drastis (mendekati ~4–5%) ketika galat didominasi penghapusan terdeteksi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat teoretis kode terhadap erasure; mekanisme fisika deteksi kebocoran ion/atom netral di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Mengantisipasi arsitektur qubit konversi-erasure mutakhir pada Bab 18. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kode yang sanggup memulihkan 1 erasure otomatis sanggup mengoreksi 1 galat Pauli tak terketahui.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan Kode Deteksi dalam Verifikasi dan Pengukuran Awal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kode [[4,2,2]] berguna untuk persiapan keadaan GHZ bersih dan verifikasi sirkuit ancilla.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan post-selection terbatas pada subrutin kecil (seperti pabrik keadaan logis) agar keandalan masukan meningkat kuadratik.</p>
  <h4>Poin bahasan</h4><p>Subrutin persiapan ancilla; penyaringan galat pra-injeksi; faktor pengali $O(p^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat efektif persiapan keadaan post-selected: $p_{\mathrm{prep}} \approx c_1 p^2$ dengan tingkat lolos $\approx 1 - c_2 p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi post-selection hanya di tingkat persiapan keadaan kecil (misal 4–15 qubit) yang dapat dilakukan paralel secara offline sebelum disuntikkan ke komputasi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 4 percobaan persiapan [[4,2,2]] dijalankan paralel dengan $p=0{,}01$, peluang gagal mendapatkan minimal satu keadaan bersih hanya $\sim 0{,}04^4 = 2{,}56 \times 10^{-6}$. Latihan: rancang skema buffer untuk pabrik keadaan sihir.</p>
  <h4>Batas Cakupan</h4><p>Persiapan keadaan sihir T menggunakan kode [[15,1,3]] diulas khusus pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantarkan konsep dasar toleransi galat di Bab 8. Sumber: Gottesman (1997), PhD Thesis Caltech, doi:10.48550/arXiv.quant-ph/9705052; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Mengira post-selection pada subrutin kecil akan menyebabkan penundaan eksponensial di seluruh komputer kuantum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Prinsip Dasar Komputasi Kuantum Toleran Galat (Fault Tolerance)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lompatan dari memori kuantum ke pemrosesan aktif: bagaimana mencegah satu galat fisik menyebar tak terkendali melalui gerbang dan sirkuit ekstraksi.</p>
  <details>
  <summary><h3>A. Propagasi Galat melalui Gerbang CNOT dan Perbedaan Fan-Out</h3></summary>
  <p><strong>Catatan:</strong> Melacak penyebaran galat Pauli dua arah pada gerbang pengendali-NOT sebagai sumber utama galat berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan propagasi $X$ dari kontrol ke target dan $Z$ dari target ke kontrol menggunakan konjugasi uniter.</p>
  <h4>Poin bahasan</h4><p>Propagasi $X_c \to X_c X_t$; propagasi $Z_t \to Z_c Z_t$; bahaya bobot galat ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{CNOT}(X \otimes I)\mathrm{CNOT}^\dagger = X \otimes X$; $\mathrm{CNOT}(I \otimes Z)\mathrm{CNOT}^\dagger = Z \otimes Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap gerbang dua qubit dalam sirkuit koreksi: bila satu galat pada ancilla menyebar menjadi $\ge 2$ galat pada satu blok kode $d=3$, maka sirkuit tersebut tidak toleran galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Telusuri satu galat $X$ pada qubit ancilla di tengah siklus pengukuran 4-qubit $ZZZZ$ dengan CNOT berurutan: $X_a$ menyebar menjadi $X_3 X_4$ (bobot 2 pada data!), yang melebihi kapasitas koreksi $t=1$. Latihan: ulangi penelusuran untuk galat $Z$ pada qubit ancilla di sirkuit $XXXX$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pada propagasi Pauli pada sirkuit Clifford; kebocoran energi ke luar ruang komputasi dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi definisi gadget toleran galat pada Subbab 8B. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CNOT hanya menyebarkan galat dari kontrol ke target tanpa propagasi fase balik.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Formal Gadget Toleran Galat (Syarat r-Filter dan s-Correct)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria ketat Aliferis-Gottesman-Preskill (AGP) untuk persiapan, gerbang, koreksi, dan pengukuran toleran galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat filter ideal, ketahanan terhadap $s$ galat dalam satu gadget, serta syarat tidak menggandakan bobot galat di dalam satu blok.</p>
  <h4>Poin bahasan</h4><p>Extended rectangle (ExRec); syarat AGP untuk kode $t=1$; sifat *goodness* dan *badness*.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t=1$, sebuah gadget gerbang toleran galat harus memastikan: (1) 0 galat di dalam + 1 galat di tiap masukan $\le 1$ galat di tiap keluaran; (2) 1 galat di dalam + 0 galat di masukan $\le 1$ galat di tiap keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan definisi *correct* dan *filter* secara terpisah untuk: gadget koreksi (EC), gadget gerbang (Ga), persiapan (Prep), dan pengukuran (Meas).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji syarat (2) pada gerbang transversal $\mathrm{CNOT}^{\otimes 7}$: satu galat fisik di gerbang pasangan ke-3 hanya menciptakan maksimal 1 galat di blok kontrol dan 1 galat di blok target, sehingga memenuhi kriteria toleransi galat! Latihan: tunjukkan mengapa sirkuit enkoding naif untuk kode Steane tidak memenuhi syarat toleransi galat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kode jarak $d=3$ ($t=1$); perluasan ke kode permukaan jarak $d$ besar dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi pembuktian teorema ambang pada Bab 9. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keberadaan kode koreksi kesalahan dengan berjalannya komputer kuantum yang toleran galat.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Error Correction (EC) dan Pemisahan Siklus Koreksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran penyisipan gadget EC sebelum dan sesudah setiap gerbang logis untuk menjaga jumlah galat tetap di bawah kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung struktur persegi panjang diperluas (ExRec) dan alasan kegagalan membutuhkan minimal dua kesalahan di dalamnya.</p>
  <h4>Poin bahasan</h4><p>Rectangle (Rec) dan Extended Rectangle (ExRec); leading EC dan trailing EC; pemotongan pasangan galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur satu ExRec: $\mathrm{EC}_{\mathrm{in}} \to \mathrm{Ga} \to \mathrm{EC}_{\mathrm{out}}$. Jumlah lokasi kesalahan maksimum dalam satu ExRec = $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebuah ExRec disebut *good* jika mengandung paling banyak 1 lokasi kesalahan (untuk kode $t=1$). Dengan menyusun blok-blok EC yang mengapit setiap gerbang, analisis tingkat logis terisolasi dari sisa sirkuit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah ExRec memiliki $C = 100$ lokasi dan masing-masing gagal independen dengan peluang $p = 10^{-4}$, probabilitas ExRec menjadi *bad* dibatasi atas oleh $\binom{100}{2}p^2 \approx 4{,}95 \times 10^{-5} < p$. Latihan: hitung nilai $p$ ketika $\binom{C}{2}p^2 = p$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal batas ambang rekursif diselesaikan penuh di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengubah aturan fisik sirkuit menjadi perhitungan kombinatorial sederhana. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya jumlah lokasi di dalam gerbang tanpa memasukkan lokasi di EC pengapit.</p>
  </details>
  <details>
  <summary><h3>D. Pauli Frame Tracking dalam Perangkat Lunak Kontrol Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa koreksi Pauli ($X, Z$) tidak perlu selalu diterapkan sebagai pulsa fisik melainkan cukup dilacak secara klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pembaruan kerangka Pauli saat melewati gerbang Clifford ($H, S, \mathrm{CNOT}$) hingga pengukuran akhir.</p>
  <h4>Poin bahasan</h4><p>Pauli frame; pembaruan bit klasik $(x, z)$ nol-waktu; pengecualian pada gerbang non-Clifford ($T$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pembaruan frame: melewati $H$: $(x,z)\to(z,x)$; melewati $S$: $(x,z)\to(x,x\oplus z)$; melewati CNOT: $(x_c,z_c; x_t,z_t) \to (x_c, z_c\oplus z_t; x_t\oplus x_c, z_t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap keputusan koreksi dari dekoder ke memori klasik, perbarui saat melewati setiap gerbang Clifford, dan baru sesuaikan hasil pembacaan biner akhir atau arah rotasi pada gerbang $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lacak frame awal $X_1$ pada qubit 1 melewati $H_1$ lalu $\mathrm{CNOT}_{12}$: berubah menjadi $Z_1$ sesudah $H_1$, lalu tetap $Z_1$ setelah $\mathrm{CNOT}_{12}$ (tidak menyebar ke target!). Latihan: buktikan mengapa frame $X$ mengharuskan koreksi adaptif jika bertemu gerbang $T$ ($T X = e^{-i\pi/4} S X T$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku langsung untuk gerbang Clifford; penginjeksian dan koreksi adaptif gerbang $T$ dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Teknik vital pada sistem real-time decoding Google Willow (Bab 15). Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pulsa microwave koreksi $X$ dan $Z$ di tiap siklus padahal memperbesar laju galat fisik.</p>
  </details>
  <details>
  <summary><h3>E. Kebijakan Pengukuran dan Reset Ulang Ancilla</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh kecepatan reset ancilla dan galat pembacaan berulang terhadap anggaran kesalahan total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan skema reset aktif (fast reset) versus penggunaan ulang ancilla tanpa reset melalui pelacakan perubahan paritas.</p>
  <h4>Poin bahasan</h4><p>Pengukuran deteksi perbedaan sindrom (detector); perubahan paritas antar siklus; waktu siklus $\tau_{\mathrm{cyc}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel detektor $d_t = s_t \oplus s_{t-1}$ (bila ancilla direset) atau $d_t = s_t \oplus s_{t-2}$ (bila tanpa reset dalam urutan tertentu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi detektor berbasis XOR antar putaran berurutan agar kondisi awal acak ancilla tereliminasi dan galat pembacaan terdeteksi sebagai dua peristiwa detektor berturutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu qubit mengalami galat pembacaan ancilla pada siklus $t=3$ tanpa galat data, maka detektor $d_3 = 1$ dan $d_4 = 1$ (pola tepi waktu), sedangkan galat data memicu satu detektor saja pada siklus saat terjadi. Latihan: gambar grafik ruang-waktu untuk galat data versus galat pembacaan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan graf ruang-waktu penuh ada pada dekoding MWPM di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan landasan bagi pembuktian Teorema Ambang (Threshold Theorem) di Bab 9. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu galat pembacaan pada siklus $t$ hanya menyalakan satu detektor saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema Ambang (Threshold Theorem) dan Kode Terkonkatenasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hasil teoretis terpenting dalam komputasi kuantum praktis: jika laju galat fisik di bawah nilai ambang kritis $p_{\mathrm{th}}$, komputasi panjang sembarang dapat dilakukan dengan overhead polilog.</p>
  <details>
  <summary><h3>A. Konstruksi Kode Terkonkatenasi Bertingkat L</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik mengganti setiap qubit fisik pada kode tingkat-1 dengan satu blok kode logis tingkat-1 untuk membentuk kode tingkat-2 dan seterusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pertumbuhan eksponensial jumlah qubit fisik $n^L$ dan jarak kode $d^L$ sebagai fungsi tingkat konkatenasi $L$.</p>
  <h4>Poin bahasan</h4><p>Tingkat konkatenasi $L$; ukuran blok $N_L = n^L$; jarak kode efektif $D_L = d^L$; laju kode $(k/n)^L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_L = n^L$, $D_L = d^L$; untuk Steane $[[7,1,3]]$ pada $L=3$: $N_3 = 7^3 = 343$ qubit data, $D_3 = 3^3 = 27$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan secara rekursif: sebuah qubit tingkat-$L$ terdiri atas $n$ qubit tingkat-$(L-1)$, dan setiap gerbang tingkat-$L$ dieksekusi oleh gadget toleran galat tingkat-$(L-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan konkatenasi kode Steane $[[7,1,3]]$ tingkat $L=2$ ($n=49, d=9$) dan kode [[5,1,3]] tingkat $L=2$ ($n=25, d=9$). Latihan: hitung rasio overhead untuk mencapai jarak $d=27$ pada keduanya.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan konektivitas lokal 2D; dampak geometri planar pada ambang dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan ExRec dari Bab 8 langsung ke pembuktian rekursi ambang di Subbab 9B. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengira overhead $n^L$ selalu terlalu mahal dibandingkan kebutuhan kedalaman algoritma (sebenarnya hanya polilog terhadap $T_{\mathrm{alg}}$).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Matematis Batas Ambang Akurasi Rekursif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika $p < p_{\mathrm{th}} = 1/c$, galat logis merosot secara eksponensial ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ketaksamaan rekursif $p_L \le c p_{L-1}^2$ dan mengekspresikan $p_L$ sebagai fungsi tertutup dari $p$ dan $p_{\mathrm{th}}$.</p>
  <h4>Poin bahasan</h4><p>Konstanta hitung pasangan lokasi gagal $c = \binom{C}{2}$; nilai ambang $p_{\mathrm{th}} = 1/c$; supresi eksponensial ganda $(p/p_{\mathrm{th}})^{2^L}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_L = p_{\mathrm{th}} \left(\frac{p}{p_{\mathrm{th}}}\right)^{2^L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $p_1 \le c p^2$. Substitusi ulang ke $p_2 \le c (c p^2)^2 = c^3 p^4$. Secara induksi, $p_L \le c^{2^L - 1} p^{2^L} = \frac{1}{c}(cp)^{2^L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi $c = 100$ ($p_{\mathrm{th}} = 10^{-2}$) dan $p = 10^{-3}$: tingkat $L=1: 1{,}00\times 10^{-4}$; $L=2: 1{,}00\times 10^{-6}$; $L=3: 1{,}00\times 10^{-10}$; $L=4: 1{,}00\times 10^{-18}$. Latihan: buktikan bahwa jika $p = 0{,}015 > p_{\mathrm{th}}$, konkatenasi justru memperburuk galat.</p>
  <h4>Batas Cakupan</h4><p>Penurunan mengasumsikan galat lokal independen atau Markovian dengan korelasi meluruh; pelanggaran keras dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti konseptual utama buku ini sebelum perbandingan dengan ambang kode permukaan (~1%). Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka ambang $p_{\mathrm{th}}$ bersifat universal untuk semua kode dan model derau (sebenarnya sangat bergantung pada arsitektur).</p>
  </details>
  <details>
  <summary><h3>C. Skala Overhead Polilog untuk Algoritma Kuantum Panjang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa mencapai galat total $\epsilon$ pada sirkuit berisi $G$ gerbang hanya menuntut overhead ruang dan waktu $O(\mathrm{polylog}(G/\epsilon))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $L$ yang diperlukan agar $G \cdot p_L \le \epsilon$ dan mensubstitusikannya ke ekspresi $n^L$.</p>
  <h4>Poin bahasan</h4><p>Total gerbang logis $G$; target kesalahan total $\epsilon$; kedalaman rekursi $L = O(\log\log(G/\epsilon))$; overhead $n^L = O(\log^\alpha(G/\epsilon))$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_L \le \frac{\epsilon}{G} \implies 2^L \ge \frac{\log(G/(\epsilon c))}{\log(p_{\mathrm{th}}/p)} \implies L = \lceil \log_2 \frac{\log(G p_{\mathrm{th}}/\epsilon)}{\log(p_{\mathrm{th}}/p)} \rceil$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma dua kali pada ketaksamaan supresi ganda untuk menemukan $L$, lalu hitung jumlah qubit fisik $n^L$ yang hanya tumbuh polilog terhadap $G/\epsilon$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $G = 10^{12}$, $\epsilon = 10^{-2}$, $p = 10^{-3}$, $p_{\mathrm{th}} = 10^{-2}$: target $p_L \le 10^{-14}$. Dari hitungan Subbab 9B, $L=4$ ($10^{-18}$) sudah mencukupi! Latihan: hitung nilai $\alpha = \log_2 n$ untuk kode Steane ($\alpha = \log_2 7 \approx 2{,}81$).</p>
  <h4>Batas Cakupan</h4><p>Dalam praktik rekayasa, konstanta pre-faktor overhead sangat menentukan; estimasi sumber daya riil untuk Shor ada di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa algoritma eksponensial seperti Shor (Buku 10) tetap mempertahankan keunggulan asimptotiknya. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat bahwa laju galat $p$ harus berada jauh di bawah $p_{\mathrm{th}}$ agar jumlah tingkat $L$ tidak meledak.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Ambang Analitis vs Numerik (Steane, Knill, AGP)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesenjangan besar antara bukti analitis batas bawah ($10^{-4}$–$10^{-5}$) dan hasil simulasi numerik optimistis ($10^{-2}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedah faktor konservatisme dalam perhitungan batas atas serikat (union bound) dibandingkan simulasi Monte Carlo.</p>
  <h4>Poin bahasan</h4><p>Batas analitis AGP ($\sim 6{,}7\times 10^{-4}$ untuk Steane di model depolarisasi ideal tertentu); post-selected Knill ($\sim 3\%$ dengan overhead tinggi); ambang kode permukaan ($\sim 0{,}5\text{--}1\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konservatisme $\rho = p_{\mathrm{th}}^{\mathrm{num}} / p_{\mathrm{th}}^{\mathrm{analitis}}$ sering mencapai satu hingga dua orde besaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi asumsi pembeda antar-angka ambang: apakah derau mencakup *state prep*, pengukuran, waktu diam (idle), dan konektivitas lokal 2D atau semua-ke-semua.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan kode Steane terkonkatenasi (butuh konektivitas jauh, ambang sirkuit $\sim 10^{-4}$–$10^{-3}$) dengan kode permukaan 2D (hanya tetangga terdekat, ambang sirkuit $\sim 1\%$). Latihan: jelaskan mengapa menyebutkan 'ambang 1%' tanpa menyebut kode dan model derau merupakan klaim tidak presisi.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kode permukaan mendalam berada di Bab 12 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan kebingungan umum dalam literatur terkait nilai ambang '1%'. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan ambang kode kapasitas (tanpa derau sirkuit) dengan ambang tingkat sirkuit penuh seolah setara.</p>
  </details>
  <details>
  <summary><h3>E. Kondisi Penghentian Berlakunya Teorema Ambang</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi asumsi fisika yang jika dilanggar dapat meruntuhkan konvergensi eksponensial ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh galat koheren terakumulasi, kebocoran tidak terdeteksi, galat berkorelasi spasial jarak jauh, dan ketiadaan reset/pendinginan ancilla.</p>
  <h4>Poin bahasan</h4><p>Derau non-Markovian; kebocoran (leakage); peristiwa sinar kosmik; keterbatasan klasik real-time.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika korelasi merusak $k_{\mathrm{corr}} > t$ qubit serentak dengan peluang tetap $\delta > 0$, maka $p_L \ge \delta$ tidak lagi meluruh ke nol saat $L \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit model galat perangkat keras terhadap lima syarat: (1) lokalitas spasial, (2) peluruhan korelasi waktu, (3) ketersediaan ancilla segar/reset, (4) paralelizabilitas operasi, dan (5) dekoder klasik lebih cepat dari akumulasi galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan temuan lantai galat berkorelasi langka pada prosesor superkonduktor (~1 kejadian per jam akibat dampak partikel berenergi tinggi pada substrat) sebagai contoh pelanggaran asumsi (1). Latihan: rancang strategi mitigasi perangkat keras untuk mereduksi radius kerusakan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika derau dan mitigasi perangkat keras lanjutan ada di Bab 17 dan Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengarahkan perhatian ke konstruksi gerbang universal di Bab 10. Sumber: Aliferis, Gottesman & Preskill (2006), Quant. Inf. Comput. 6, 97–165, doi:10.48550/arXiv.quant-ph/0504218; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema ambang menjamin komputer kuantum selalu dapat diskalakan tanpa mempedulikan korelasi lingkungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gerbang Logis Universal dan Teorema Eastin-Knill</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menjalankan komputasi kuantum universal pada qubit terkode—termasuk larangan semua gerbang transversal dan solusi distilasi keadaan sihir.</p>
  <details>
  <summary><h3>A. Operasi Transversal pada Kode Stabilizer dan Batasannya</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat operasional gerbang transversal yang mencegah amplifikasi galat di dalam satu blok kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa himpunan gerbang transversal untuk kode Steane $[[7,1,3]]$ (Clifford penuh) dan kode Reed-Muller $[[15,1,3]]$ ($T$ transversal tanpa $H$).</p>
  <h4>Poin bahasan</h4><p>Gerbang transversal bitwise $U^{\otimes n}$; kode Reed-Muller kuantum $[[15,1,3]]$; himpunan pembangkit universal $\{H, S, \mathrm{CNOT}, T\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode $[[15,1,3]]$ mengizinkan $T^{\otimes 15}$ (modulo konjugasi) sebagai gerbang logis $T_L$ yang transversal, tetapi tidak memiliki $H_L$ transversal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji aksi $U^{\otimes n}$ terhadap normalizer dan stabilizer kode. Bila $U^{\otimes n}$ memetakan setiap elemen $\mathcal{S}$ kembali ke $\mathcal{S}$, ia terjamin toleran galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa kode CSS apa pun dengan jumlah baris sama ($C_1^\perp = C_2$ seperti Steane) selalu memiliki $\mathrm{CNOT}^{\otimes n}$ transversal. Latihan: identifikasi alasan kode [[5,1,3]] tidak mempunyai CNOT transversal melainkan memiliki gerbang 3-qubit simetris lain.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kode 3D dan transversalitas dasar; rincian *lattice surgery* di kode permukaan ada di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti larangan universalitas transversal di Subbab 10B. Sumber: Nielsen & Chuang (2010), ISBN 9781107002173; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kode koreksi kuantum dapat mengeksekusi seluruh gerbang universal secara transversal.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Larangan Eastin-Knill</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara konseptual mengapa tidak ada satu pun kode koreksi kesalahan kuantum nontrivial yang memiliki himpunan gerbang universal murni transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis struktur grup Lie dari operator logis transversal berkesinambungan pada kode dengan jarak $d \ge 2$.</p>
  <h4>Poin bahasan</h4><p>Teorema Eastin-Knill (2009); grup simetri Lie kompak; generator hermitian bobot-1; sifat pendeteksian galat lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap elemen grup Lie yang tersusun atas produk tensor lokal $U = \bigotimes_{j=1}^n \exp(-i\theta h_j)$ memiliki generator $G = \sum_j h_j$. Untuk kode $d \ge 2$, setiap suku lokal $h_j$ memenuhi $P h_j P = c_j P$, sehingga $U$ bertindak secara trivial pada ruang kode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sketsa bukti: jika himpunan gerbang transversal rapat di grup uniter logis $U(2^k)$, maka penutup topologisnya adalah grup Lie kontinu yang tidak mungkin beraksi nontrivial pada kode dengan jarak $d \ge 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji implikasi teorema pada pasangan $\{H, T\}$: mereka menghasilkan grup tak hingga rapat di $SU(2)$, sehingga tidak mungkin keduanya serentak transversal dalam satu kode stabilizer $d \ge 2$. Latihan: sebutkan empat cara standar untuk mengakali teorema Eastin-Knill (distilasi, *code switching*, *gauge fixing*, *lattice surgery*).</p>
  <h4>Batas Cakupan</h4><p>Bukti disajikan secara struktural untuk kode dimensi berhingga; perluasan ke kode kontinu dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Secara langsung memotivasi teknik distilasi keadaan sihir di Subbab 10C. Sumber: Eastin & Knill (2009), Phys. Rev. Lett. 102, 110502, doi:10.1103/PhysRevLett.102.110502; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema Eastin-Knill melarang tercapainya komputasi kuantum universal toleran galat sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Injeksi Gerbang dan Distilasi Keadaan Sihir (Magic State Distillation)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan protokol Bravyi-Kitaev untuk mengubah banyak salinan keadaan $|T\rangle$ bising menjadi satu keadaan $|T\rangle$ berfidelitas sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kurva penurunan galat kubik $35\epsilon^3$ pada protokol 15-ke-1 menggunakan kode Reed-Muller $[[15,1,3]]$.</p>
  <h4>Poin bahasan</h4><p>Keadaan sihir $|T\rangle = \frac{|0\rangle + e^{i\pi/4}|1\rangle}{\sqrt{2}}$; teleportasi gerbang $T$; protokol distilasi 15-ke-1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika galat masukan per keadaan $|T\rangle$ adalah $\epsilon$, keluaran protokol 15-ke-1 (bila seluruh sindrom nol) memiliki galat $\epsilon_{\mathrm{out}} \approx 35\epsilon^3$ dengan peluang sukses $\approx 1 - 15\epsilon$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah protokol: (1) siapkan 15 salinan $|T\rangle$ mentah; (2) ukur stabilizer kode $[[15,1,3]]$; (3) buang jika sindrom nontrivial; (4) terapkan $T_L$ transversal dan dekode menghasilkan 1 keadaan $|T\rangle$ bersih; (5) suntikkan ke sirkuit target via teleportasi Clifford.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\epsilon = 10^{-3}$, satu putaran 15-ke-1 menurunkan galat menjadi $\epsilon_{\mathrm{out}} \approx 35(10^{-3})^3 = 3{,}5 \times 10^{-8}$. Putaran kedua menurunkannya ke $35(3{,}5\times 10^{-8})^3 \approx 1{,}5 \times 10^{-21}$! Latihan: hitung ambang masukan maksimum agar $35\epsilon^3 < \epsilon$ ($\epsilon < 1/\sqrt{35} \approx 0{,}169$ sebelum memperhitungkan galat gerbang Clifford).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi protokol klasik 15-ke-1; protokol *magic state cultivation* modern dan optimasi pabrik permukaan diulas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen biaya dominan pada estimasi sumber daya komputer kuantum toleran galat. Sumber: Bravyi & Kitaev (2005), Phys. Rev. A 71, 022316, doi:10.1103/PhysRevA.71.022316; Nielsen & Chuang (2010), ISBN 9781107002173.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa gerbang Clifford pada pabrik distilasi sendiri harus terlindungi dengan jarak kode memadai.</p>
  </details>
  <details>
  <summary><h3>D. Teleportasi Gerbang dan Koreksi Adaptif Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sirkuit teleportasi yang mengeksekusi gerbang $T$ pada qubit logis dengan hanya menggunakan CNOT, pengukuran, dan koreksi $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi antara menerapkan $T$ langsung dan mengkonsumsi keadaan sumber $|T\rangle$ melalui koreksi adaptif $S$.</p>
  <h4>Poin bahasan</h4><p>Sirkuit konsumsi keadaan $|T\rangle$; koreksi Clifford $S$; hierarki Clifford ke-$k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $T X T^\dagger = e^{-i\pi/4} S X$, bila pengukuran ancilla menghasilkan $m=1$, koreksi yang diperlukan adalah gerbang Clifford $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan qubit data $|\psi\rangle$ ke ancilla $|T\rangle$ melalui CNOT, ukur ancilla pada basis $Z$, lalu jalankan gerbang $S$ bersyarat jika hasil ukur bernilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi untuk $|\psi\rangle = \alpha|0\rangle+\beta|1\rangle$ dan $|T\rangle = \frac{|0\rangle+e^{i\pi/4}|1\rangle}{\sqrt{2}}$: setelah CNOT dan pengukuran $m=0$, keadaan tersisa tepat $\alpha|0\rangle+e^{i\pi/4}\beta|1\rangle = T|\psi\rangle$; untuk $m=1$, keadaan tersisa $\alpha|1\rangle+e^{i\pi/4}\beta|0\rangle$ yang pulih ke $T|\psi\rangle$ sesudah $S X$. Latihan: perluas metode ini untuk gerbang Toffoli (CCZ).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sintesis rangkaian rotasi kontinu Solovay-Kitaev secara penuh (disinggung singkat di 10E).</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus penggunaan keadaan sihir dari Subbab 10C. Sumber: Nielsen & Chuang (2010), ISBN 9781107002173; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengira gerbang koreksi adaptif saat $m=1$ membutuhkan gerbang $T$ tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Pengalihan Kode (Code Switching) dan Aproksimasi Solovay-Kitaev</h3></summary>
  <p><strong>Catatan:</strong> Meninjau strategi alternatif di luar distilasi untuk mencapai universalitas serta mengonversi rotasi sebarang ke barisan $\{H, S, T\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off overhead antara distilasi keadaan sihir, *code switching* ($[[7,1,3]] \leftrightarrow [[15,1,3]]$), dan kompilasi Solovay-Kitaev.</p>
  <h4>Poin bahasan</h4><p>Teorema Solovay-Kitaev; kompleksitas jumlah gerbang $T$ sebesar $O(\log^c(1/\epsilon))$; *code switching* via gauge fixing.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mendekati gerbang uniter $U \in SU(2)$ dengan presisi operator $\epsilon$, jumlah gerbang diskret dari $\{H, S, T\}$ berskala $O(\log^{3{,}97}(1/\epsilon))$ (Solovay-Kitaev klasik) atau optimal $O(\log(1/\epsilon))$ (Ross-Selinger).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi total anggaran pabrik: bila algoritma butuh $N_{\mathrm{rot}}$ rotasi sudut kecil masing-masing akurasi $\epsilon$, total konsumsi gerbang $T$ meningkat secara logaritmik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pendekatan optimal $\sim 3\log_2(1/\epsilon)$ gerbang $T$ per rotasi $R_z(\theta)$, akurasi $\epsilon = 10^{-10}$ membutuhkan $\approx 100$ gerbang $T$. Latihan: bandingkan keunggulan *code switching* versus distilasi 15-ke-1 pada arsitektur ion terjebak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kerangka arsitektural toleran galat; sintesis gerbang tingkat perangkat lunak dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka teknik ekstraksi sindrom toleran galat untuk kode kecil di Bab 11. Sumber: Nielsen & Chuang (2010), ISBN 9781107002173; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rotasi fase kontinu $R_z(\theta)$ dapat diimplementasikan langsung secara toleran galat tanpa dekomposisi diskret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ekstraksi Sindrom Toleran Galat: Shor, Steane, Knill, dan Flag Qubit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas empat arsitektur utama untuk membaca sindrom stabilizer secara aman tanpa memicu propagasi galat bobot tinggi ke qubit data.</p>
  <details>
  <summary><h3>A. Ekstraksi Sindrom Shor Berbasis Keadaan Cat Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ancilla terbelit $|00\dots 0\rangle + |11\dots 1\rangle$ agar setiap qubit data hanya terhubung ke satu qubit ancilla.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sirkuit persiapan keadaan cat berukuran $w$ lengkap dengan uji verifikasi paritas sebelum dihubungkan secara transversal ke data.</p>
  <h4>Poin bahasan</h4><p>Keadaan cat $w$-qubit; verifikasi paritas ancilla; pengulangan pengukuran sindrom 3 putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengukur generator bobot $w$, siapkan $|\mathrm{Cat}_w\rangle = \frac{|0\rangle^{\otimes w}+|1\rangle^{\otimes w}}{\sqrt{2}}$ yang diverifikasi sehingga tak ada galat $X$ ganda; terapkan $w$ CNOT terpisah ke data lalu ukur paritas ancilla.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tiap qubit data hanya menyentuh satu qubit ancilla, satu galat pada ancilla tidak mungkin menyebar ke dua qubit data sekaligus. Ulangi pembacaan jika terjadi perubahan sindrom akibat galat pembacaan ancilla.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator bobot 4 (misal $Z_1 Z_2 Z_3 Z_4$), tunjukkan bahwa satu galat $X$ di ancilla ke-2 setelah verifikasi hanya menggeser 1 qubit data (terkoreksi!). Latihan: hitung tambahan qubit ancilla dan kedalaman gerbang untuk verifikasi cat 4-qubit.</p>
  <h4>Batas Cakupan</h4><p>Tidak optimal dalam jumlah ancilla dibanding teknik flag qubit (Subbab 11D).</p>
  <h4>Keterkaitan</h4><p>Memecahkan masalah propagasi galat ancilla yang diidentifikasi di Subbab 8A. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keadaan cat tanpa langkah verifikasi sehingga galat $X$ ganda masih bisa lolos dari persiapan cat.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Sindrom Steane untuk Kode CSS</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan satu blok ancilla terkode penuh ($|+_L\rangle$ atau $|0_L\rangle$) untuk mengekstrak seluruh sindrom $X$ atau $Z$ secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sirkuit $\mathrm{CNOT}^{\otimes n}$ transversal antara blok data dan blok ancilla CSS serta membaca hasil paritas klasik.</p>
  <h4>Poin bahasan</h4><p>Ancilla logis $|+_L\rangle$ (koreksi $X$) dan $|0_L\rangle$ (koreksi $Z$); dekoding klasik dari pembacaan transversal.</p>
  <h4>Definisi &amp; notasi</h4><p>Menerapkan $\mathrm{CNOT}^{\otimes n}$ dari data ke ancilla $|0_L\rangle$ menyalin kesalahan $X$ data ke ancilla tanpa menyentuh informasi logis data; pengukuran $Z^{\otimes n}$ ancilla memberikan vektor sindrom $X$ lengkap dalam satu langkah transversal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan dan verifikasi keadaan ancilla $|0_L\rangle$ dan $|+_L\rangle$ secara offline; jalankan satu blok CNOT transversal; ukur ancilla dalam basis $Z$ (untuk $X$-error) atau basis $X$ (untuk $Z$-error).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode Steane $[[7,1,3]]$, satu blok ancilla membutuhkan $7$ qubit data ancilla (plus verifikasi) dan mengekstrak seluruh 3 bit sindrom $Z$ sekaligus dalam kedalaman CNOT = 1! Latihan: jelaskan mengapa ekstraksi Steane tidak langsung berlaku pada kode non-CSS $[[5,1,3]]$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan persiapan ancilla logis yang terverifikasi; tidak cocok untuk kode permukaan yang memakai interaksi tetangga terdekat.</p>
  <h4>Keterkaitan</h4><p>Dipergunakan secara luas pada analisis ambang tinggi untuk kode terkonkatenasi Bab 9. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan propagasi balik galat $Z$ dari ancilla $|0_L\rangle$ ke blok data saat melakukan CNOT transversal.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Sindrom Knill Berbasis Teleportasi Kode</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pembacaan sindrom dan pemulihan galat menjadi satu langkah teleportasi kuantum melalui pasangan Bell logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri teleportasi satu blok kode ke pasangan ancilla $|\Phi^+_L\rangle$ dan menunjukkan bagaimana pengukuran Bell logis mengungkap sindrom sekaligus memperbarui Pauli frame.</p>
  <h4>Poin bahasan</h4><p>Pasangan Bell logis $|\Phi^+_L\rangle$; pengukuran Bell transversal; reset kebocoran otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sirkuit: siapkan $|\Phi^+_L\rangle_{AB}$, jalankan $\mathrm{CNOT}^{\otimes n}_{\mathrm{data}\to A}$, ukur blok data pada basis $X$ dan blok $A$ pada basis $Z$. Hasil klasik memberikan bit teleportasi dan sindrom $X, Z$ sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keadaan data lama selalu diukur hancur dan digantikan oleh ancilla $B$ segar, sehingga kebocoran energi (leakage) otomatis terputus setiap siklus tanpa sirkuit reset terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode $[[7,1,3]]$, satu siklus Knill memakai $2n = 14$ qubit ancilla per blok data (dua blok ancilla untuk $|\Phi^+_L\rangle$). Latihan: bandingkan jumlah qubit ancilla total pada metode Shor, Steane, dan Knill untuk kode Steane $[[7,1,3]]$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan overhead ancilla tertinggi di antara keempat metode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi ekstraksi pada kode berjarak kecil dan perangkat ion terjebak. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengira teleportasi Knill menghilangkan kebutuhan akan verifikasi pasangan Bell logis $|\Phi^+_L\rangle$.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Flag Qubit Ber-Overhead Rendah</h3></summary>
  <p><strong>Catatan:</strong> Memangkas kebutuhan ancilla secara drastis (hanya 1 qubit flag tambahan) untuk mendeteksi propagasi galat hook pada generator bobot 4 ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang sirkuit pengukuran $w$-stabilizer dengan dua CNOT penghubung ke flag qubit dan tabel koreksi bersyarat saat flag menyala.</p>
  <h4>Poin bahasan</h4><p>Flag qubit; galat *hook* (bobot $\ge 2$ dari satu galat ancilla); koreksi adaptif berbasis kombinasi (sindrom, flag).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $Z_1 Z_2 Z_3 Z_4$, sisipkan dua CNOT dari ancilla sindrom ke flag (setelah CNOT data ke-1 dan sebelum ke-4). Jika $X$ muncul di tengah siklus dan menjalar ke $X_3 X_4$, maka ia juga menyalakan flag menjadi $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika flag bernilai $0$, gunakan aturan dekoding standar. Jika flag bernilai $1$, periksa apakah sindrom putaran berikutnya cocok dengan galat *hook* ($X_3 X_4$ atau $X_4$); terapkan koreksi yang tepat untuk mencegah galat logis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kode $[[5,1,3]]$ dan $[[7,1,3]]$ masing-masing dapat diekstrak secara toleran galat hanya dengan $2$ qubit ancilla (1 sindrom + 1 flag), turun dari 4–7 qubit pada skema Shor/Steane. Latihan: gambar diagram sirkuit flag untuk stabilizer $X_1 X_2 X_3 X_4$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kode jarak 3 dan 5; pengembangan flag pada kode qLDPC dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Salah satu inovasi efisiensi terbesar untuk perangkat keras berjumlah qubit terbatas (NISQ awal ke FTQC). Sumber: Chao & Reichardt (2018), Phys. Rev. Lett. 121, 050502, doi:10.1103/PhysRevLett.121.050502; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembacaan ulang seluruh stabilizer sesudah flag terpicu sehingga galat *hook* disalahartikan sebagai galat bobot-1.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Komparatif Empat Skema Ekstraksi Sindrom</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks pemilihan metode ekstraksi berdasarkan jumlah qubit ancilla, kedalaman sirkuit, ketahanan terhadap kebocoran, dan konektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan Shor, Steane, Knill, dan Flag pada kode Steane $[[7,1,3]]$ dan surface code planar.</p>
  <h4>Poin bahasan</h4><p>Metrik overhead ancilla; kedalaman CNOT; sifat penghapus kebocoran; kompatibilitas topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan ancilla per blok $[[7,1,3]]$: Flag $= 2$; Shor $\approx 5$; Steane $= 7$ (+ verif); Knill $= 14$ (+ verif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih skema sesuai kendala perangkat keras: Flag untuk minimisasi qubit fisik; Knill jika kebocoran parah dan qubit melimpah; ekstraksi ancilla tunggal terurut (*bare ancilla*) khusus untuk kode permukaan 2D yang toleran terhadap *hook error*.</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa kode permukaan rotated dapat memakai *bare ancilla* tanpa flag dengan mengatur urutan arah Z dan N pada keempat CNOT agar *hook error* berjalan tegak lurus terhadap rantai logis! Latihan: tentukan skema terbaik untuk arsitektur atom netral dengan koneksi rekonfigurabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas optimasi kompiler gerbang pulsa analog.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka pembahasan lengkap kode topologi pada Bab 12. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan jadwal CNOT acak pada kode permukaan sehingga galat *hook* sejajar dengan operator logis dan memotong jarak efektif menjadi setengahnya.</p>
  </details>
  <details>
  <summary><h3>F. Jadwal Sirkuit Bare Ancilla dan Penjajaran Arah Hook Error</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara eksplisit bagaimana urutan 4 CNOT menyelamatkan jarak penuh $d$ kode permukaan tanpa tambahan flag qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi empat CNOT (utara, barat, timur, selatan) pada plaquette $X$ dan $Z$ agar tak ada tabrakan waktu sekaligus menjaga jarak efektif.</p>
  <h4>Poin bahasan</h4><p>Urutan N-bentuk dan Z-bentuk; *effective circuit distance* $d_{\mathrm{eff}}$; penjadwalan bebas tabrakan gerbang dua qubit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika *hook error* $X_a \to X_3 X_4$ sejajar arah horizontal sepanjang operator logis $X_L$, maka jarak efektif jatuh menjadi $\lceil d/2 \rceil$; jika tegak lurus, jarak efektif tetap penuh $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan 4 langkah waktu CNOT pada stabilizer $X$ berbentuk huruf Z dan pada stabilizer $Z$ berbentuk huruf N (saling ortogonal) sehingga tidak ada dua ancilla yang mengakses data yang sama serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $d=5$, *hook error* yang sejajar memangkas batas koreksi dari 2 galat menjadi hanya 1 galat (+ 1 hook)! Dengan jadwal Z/N yang benar, jarak tetap $d_{\mathrm{eff}} = 5$. Latihan: verifikasi tidak ada tabrakan indeks qubit pada 4 lapisan waktu untuk kisi $3\times 3$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk kisi planar 2D; tidak otomatis berlaku pada kode qLDPC non-planar di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi implementasi eksperimental Google Willow (Bab 15). Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Aliferis, Gottesman & Preskill (2006), doi:10.48550/arXiv.quant-ph/0504218.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan CNOT dalam satu stabilizer dapat ditukar sembarangan karena operator Pauli saling berkomutasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kode Torik Kitaev dan Kode Permukaan Planar (Surface Codes)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan keluarga kode topologi dua dimensi yang hanya membutuhkan interaksi tetangga terdekat dan menawarkan ambang sirkuit tertinggi (~1%).</p>
  <details>
  <summary><h3>A. Kode Torik Kitaev di Atas Kisi Periodik 2D</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep perlindungan topologi melalui penempatan qubit di sisi kisi torus $L \times L$ dan definisi operator vertex dan plaquette.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan komutasi seluruh operator bintang $A_v$ dan plaquette $B_p$, menghitung dimensi ruang dasar (degenerasi $4$), dan mengidentifikasi operator logis non-kontraktibel.</p>
  <h4>Poin bahasan</h4><p>Hamiltonian Kitaev $H = -\sum_v A_v - \sum_p B_p$; parameter $[[2L^2, 2, L]]$; loop homologi nontrivial.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = \prod_{i \in v} X_i$, $B_p = \prod_{i \in p} Z_i$; kendala global $\prod_v A_v = I, \prod_p B_p = I$; sehingga $k = 2L^2 - (L^2-1) - (L^2-1) = 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap vertex dan plaquette berbagi $0$ atau $2$ sisi (selalu genap!), sehingga $[A_v, B_p] = 0$. Operator logis adalah rantai tertutup $X$ dan $Z$ yang melingkari keliling torus tanpa dapat dikontraksikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $L=3$, kode torik memiliki $n = 2(9) = 18$ qubit data, $k = 2$ qubit logis, dan jarak $d = 3$. Latihan: tunjukkan mengapa rantai tertutup lokal yang hanya mengelilingi satu plaquette merupakan stabilizer trivial dan bukan operator logis.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kondisi batas periodik (torus); adaptasi planar praktis dibahas di Subbab 12B.</p>
  <h4>Keterkaitan</h4><p>Dasar fisika topologi dan statistik anyon Abelian ($e$ dan $m$) untuk seluruh bab kode permukaan. Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menyangka dua operator logis pada torus dapat dibangun di satu garis yang sama tanpa memperhatikan persilangan antikomutasi.</p>
  </details>
  <details>
  <summary><h3>B. Kode Permukaan Planar dan Variasi Rotated Surface Code</h3></summary>
  <p><strong>Catatan:</strong> Memotong torus menjadi lembaran datar dengan batas kasar (*rough*) dan halus (*smooth*), serta memutar kisi $45^\circ$ untuk memangkas jumlah qubit hampir setengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah qubit data dan ancilla antara unrotated ($2d^2-2d+1$ data) dan rotated ($d^2$ data, $d^2-1$ ancilla).</p>
  <h4>Poin bahasan</h4><p>Batas $X$-type dan $Z$-type; parameter unrotated $[[d^2+(d-1)^2, 1, d]]$ vs rotated $[[d^2, 1, d]]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total qubit fisik (data + ancilla) pada rotated surface code: $N_{\mathrm{tot}} = d^2 + (d^2 - 1) = 2d^2 - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat kisi kotak $d \times d$ untuk qubit data; isi interior checkerboard dengan stabilizer bobot 4 ($X$ dan $Z$) dan tepian dengan stabilizer bobot 2 agar jarak tetap $d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi Python: untuk $d=7$, rotated surface code butuh $49$ data + $48$ ancilla $= 97$ qubit (dibanding $85$ data + $84$ ancilla $= 169$ pada unrotated!). Untuk $d=17$, totalnya $577$ qubit. Latihan: gambar batas kasar dan halus untuk patch rotated $d=3$ dan tandai $\bar{X}$ serta $\bar{Z}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satu patch logis tunggal; interaksi antar-patch via *lattice surgery* ada di Subbab 12D.</p>
  <h4>Keterkaitan</h4><p>Arsitektur langsung dari prosesor Google Willow distance-7 (101 qubit) di Bab 15. Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan qubit pada rotated code juga memangkas jarak kode $d$.</p>
  </details>
  <details>
  <summary><h3>C. Eksitasi Anyon dan Geometri Rantai Galat</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan sindrom $-1$ sebagai pasangan partikel titik (defect) yang muncul di ujung rantai galat $X$ atau $Z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan pola galat fisik ke pasangan defek berpasangan atau tunggal yang menyentuh batas kisi.</p>
  <h4>Poin bahasan</h4><p>Defek tipe-$e$ (melanggar $A_v$, akibat rantai $Z$); defek tipe-$m$ (melanggar $B_p$, akibat rantai $X$); batas penyerap defek.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika rantai galat $E$ membentang dari simpul $u$ ke $v$, hanya stabilizer di ujung $u$ dan $v$ yang terbalik menjadi $-1$; semua stabilizer di tengah rantai bernilai $+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendiagnosis galat, pasangkan setiap defek dengan pasangannya atau hubungkan ke batas terdekat. Jika rantai koreksi bersama rantai galat membentuk loop tertutup yang menghubungkan dua batas berlawanan, maka terjadilah galat logis!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada patch $d=5$, rantai galat bobot 2 memicu dua defek berjarak 2, sehingga dekoder jarak terpendek memilih rantai bobot 2 yang benar. Jika rantai bobot 3 terjadi, dekoder salah menyambung ke batas (bobot 2), melengkapi rantai bobot 5 = galat logis! Latihan: identifikasi bagaimana galat $Y$ muncul serentak pada subkisi $e$ dan $m$.</p>
  <h4>Batas Cakupan</h4><p>Model rantai galat 2D di sini mengasumsikan pengukuran sempurna; graf 3D ruang-waktu dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi geometris mutlak untuk dekoding MWPM dan Union-Find (Bab 13). Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengira rantai koreksi harus persis menumpuk di qubit yang sama dengan rantai galat (sebenarnya cukup sehomologi modulo stabilizer!).</p>
  </details>
  <details>
  <summary><h3>D. Lattice Surgery untuk Gerbang CNOT dan Pengukuran Pauli Logis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode dominan untuk mengeksekusi gerbang dua qubit logis di bidang 2D murni melalui penggabungan (*merge*) dan pemisahan (*split*) batas patch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan operasi pengukuran bersama $\bar{Z}_1 \bar{Z}_2$ dan $\bar{X}_1 \bar{X}_2$ melalui penyalaan stabilizer penghubung sementara selama $d$ siklus.</p>
  <h4>Poin bahasan</h4><p>Operasi *merge* dan *split*; pengukuran paritas logis multi-patch; overhead waktu $d$ siklus per operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>CNOT logis antara patch kontrol $C$ dan target $T$ via ancilla patch $A$: (1) ukur $\bar{Z}_C \bar{Z}_A$ (*ZZ merge/split*); (2) ukur $\bar{X}_A \bar{X}_T$ (*XX merge/split*); (3) ukur $\bar{Z}_A$ dan lakukan koreksi Pauli frame.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan *lattice surgery*, tidak perlu memindahkan patch fisik secara fisik atau melubangi kisi (*braiding*); cukup aktifkan stabilizer antarmuka antara dua batas patch selama $d$ siklus koreksi agar hasil pengukuran paritas toleran galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan jejak ruang *lattice surgery* versus *defect braiding*: *lattice surgery* mereduksi kebutuhan qubit fisik per gerbang CNOT logis secara signifikan sambil mempertahankan konektivitas planar. Latihan: telusuri aksi stabilisator saat dua patch $Z$-batas digabung selama satu langkah *merge*.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip operasi dua patch; kompilasi sirkuit Pauli-based computation penuh ada di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode permukaan memori menjadi komputer kuantum universal lengkap. Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengira tahap *merge* cukup dilakukan selama 1 siklus saja (padahal butuh $d$ siklus untuk menekan galat pengukuran batas!).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kode Permukaan vs Kode Warna (Color Codes)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pesaing topologi 2D utama yang menggunakan kisi heksagonal/tiga-warna untuk memperoleh transversalitas Clifford penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ambang sirkuit, bobot stabilizer, laju kode, dan kemampuan gerbang transversal antara surface code dan 2D color code.</p>
  <h4>Poin bahasan</h4><p>Kisi tiga-warna (mis. 6.6.6 atau 4.8.8); transversalitas $\{H, S, \mathrm{CNOT}\}$; bobot stabilizer 6–8 vs 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Surface code: $w_{\max}=4$, ambang sirkuit $\sim 0{,}7\text{--}1{,}0\%$, gerbang $S$ butuh distilasi/twist. Color code 2D: $w_{\max}=6$ (6.6.6) atau $8$ (4.8.8), ambang lebih rendah ($\sim 0{,}2\text{--}0{,}3\%$), seluruh Clifford transversal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Timbang kelebihan jumlah qubit fisik terhadap ambang derau perangkat keras: jika laju galat fisik sangat rendah ($<10^{-3}$), color code bisa lebih hemat untuk subrutin Clifford; pada derau saat ini, surface code unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kisi color code 4.8.8 jarak $d=3$, kode terkecil adalah Steane $[[7,1,3]]$ itu sendiri! Latihan: identifikasi alasan bobot stabilizer 6–8 pada color code menekan ambang tingkat sirkuitnya dibanding bobot 4 pada surface code.</p>
  <h4>Batas Cakupan</h4><p>Analisis color code 3D (transversal $T$) disinggung ringkas sebagai rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengarahkan ke algoritma dekoding klasik di Bab 13. Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap surface code tidak memiliki cara untuk melakukan gerbang $S$ atau Hadamard logis tanpa merusak jarak.</p>
  </details>
  <details>
  <summary><h3>F. Batas Bravyi-Poulin-Terhal untuk Kode Lokal 2D</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kendala geometris universal yang membatasi laju dan jarak semua kode stabilizer lokal di ruang dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pertidaksamaan $k d^2 \le O(n)$ dan konsekuensinya bahwa perbaikan overhead drastis menuntut koneksi jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Batas BPT (Bravyi-Poulin-Terhal, 2010); dimensi ruang $D=2$; trade-off $k, d, n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k d^2 \le c \cdot n$ untuk kode stabilizer lokal 2D (untuk surface code $k=1, d^2=n$, tepat mencapai skala optimal!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila sebuah arsitektur dibatasi interaksi lokal 2D semata, menaikkan jarak $d$ dua kali lipat wajib melipatgandakan jumlah qubit minimal empat kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan batas BPT untuk menjelaskan mengapa IBM mengembangkan kode *bivariate bicycle* qLDPC berinteraksi jarak jauh (Bab 16) untuk menekan rasio qubit fisik per logis. Latihan: nyatakan versi batas BPT untuk ruang 3D ($k d^{4/3} \le O(n)$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada kode stabilizer lokal; kode bosonik di satu resonator adalah mekanisme fisika berbeda (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Memberikan transisi konseptual yang kuat dari kode planar (Bab 12) ke qLDPC (Bab 16). Sumber: Kitaev (2003), Annals of Physics 303, 2–30, doi:10.1016/S0003-4916(02)00018-0; Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengira optimasi bentuk kisi 2D mampu menemukan kode lokal planar dengan $k/n$ konstan dan $d \propto n$ sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Algoritma Dekoding Klasik: MWPM, Union-Find, dan Belief Propagation</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat lunak real-time yang menerjemahkan aliran sindrom bising menjadi keputusan koreksi akurat dalam skala mikrodetik.</p>
  <details>
  <summary><h3>A. Pemetaan Sindrom ke Graf Ruang-Waktu (Decoding Graph)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rentetan bit detektor selama $d$ siklus koreksi menjadi masalah graf berbobot dengan bobot tepi $-\log(p/(1-p))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tepi spasial (galat data), tepi waktu (galat pembacaan), dan tepi diagonal (*hook*/propagasi CNOT).</p>
  <h4>Poin bahasan</h4><p>Graf detektor (DEM / Detector Error Model); bobot log-likelihood $w = \ln((1-p)/p)$; simpul batas virtual.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika peluang kesalahan tepi $e$ adalah $p_e$, bobotnya didefinisikan $w_e = \ln\frac{1-p_e}{p_e}$ sehingga jalur dengan bobot total terkecil ekuivalen dengan peluang gabungan maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun graf 3D $(x, y, t)$ tempat setiap simpul adalah bit detektor $d_t = s_t \oplus s_{t-1}$ yang bernilai 1. Hubungkan simpul-simpul yang dapat diaktifkan oleh satu kesalahan mekanisme fisik tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p_e = 0{,}01$, bobot tepi adalah $\ln(99) \approx 4{,}60$; pada $p_e = 0{,}001$, bobotnya $\ln(999) \approx 6{,}91$ (lebih mahal sehingga dekoder memilih jalur dengan mekanisme berpeluang lebih tinggi!). Latihan: buktikan mengapa mekanisme galat bobot tinggi jarang dipilih bila bobot memakai skala logaritmik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model galat tipe graf (setiap galat memicu $\le 2$ detektor); hypergraph qLDPC dibahas di Subbab 13D.</p>
  <h4>Keterkaitan</h4><p>Landasan struktur data untuk algoritma MWPM (13B) dan Union-Find (13C). Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Memberi bobot sama pada seluruh tepi graf meskipun laju galat pembacaan jauh lebih tinggi dari galat qubit diam.</p>
  </details>
  <details>
  <summary><h3>B. Minimum-Weight Perfect Matching (MWPM) dan Algoritma Blossom</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dekoder standar emas untuk kode permukaan yang menemukan pasangan defek berjarak log-likelihood total minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah algoritma Edmonds Blossom dan percepatan *Sparse Blossom* modern untuk memproses jutaan siklus.</p>
  <h4>Poin bahasan</h4><p>Matching sempurna berbobot minimum; algoritma Edmonds; kompleksitas kasus rata-rata hampir linier pada *Sparse Blossom* (PyMatching).</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan optimasi: $\min_M \sum_{(u,v)\in M} d(u,v)$ dengan seluruh simpul defek $u$ terpasang tepat satu kali ke defek lain atau ke batas virtual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pencarian jalur pendek terarah pada graf detektor, bentuk *blossom* jika muncul siklus ganjil pada wilayah pencarian, lalu pilih pencocokan minimum untuk menentukan rantai koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan dua kelas homologi pada kisi kecil: Kelas A memiliki tepat 1 rantai bobot 2 (peluang $p^2$), sedangkan Kelas B memiliki 3 rantai terpisah berbobot 3 (peluang total $3p^3$). *Most-likely-error* (MWPM) selalu memilih Kelas A karena $p^2 > p^3$ untuk semua $p<1$; sebaliknya *maximum-likelihood* sejati beralih memilih Kelas B saat $3p^3 > p^2$, yakni $p > 1/3$. Latihan: hitung perbedaan akurasi pada *most likely error* vs *maximum likelihood* di dekat titik ambang.</p>
  <h4>Batas Cakupan</h4><p>Kurang efisien untuk galat berkorelasi $Y$ tanpa reweighting antara subgraf $X$ dan $Z$.</p>
  <h4>Keterkaitan</h4><p>Dekoder acuan utama pada simulasi dan eksperimen Google Quantum AI. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan MWPM langsung pada subgraf $X$ dan $Z$ secara terpisah tanpa korelasi sehingga kehilangan informasi galat $Y$.</p>
  </details>
  <details>
  <summary><h3>C. Dekoder Union-Find Berkompleksitas Hampir Linier</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alternatif ultra-cepat Delfosse-Nickerson yang menukar sedikit penurunan ambang demi latensi FPGA rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan dua fase Union-Find: penumbuhan klaster (*syndrome validation*) dan pengupasan pohon (*peeling decoder*).</p>
  <h4>Poin bahasan</h4><p>Struktur data *disjoint-set* (Union-Find); kompleksitas $O(n \alpha(n))$ ($\alpha$ = invers fungsi Ackermann); paritas klaster.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah klaster valid apabila jumlah defek di dalamnya genap atau klaster tersebut telah menyentuh batas kisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tumbuhkan semua klaster defek ganjil secara serentak sejauh setengah tepi per iterasi; gabungkan klaster yang bertumbukan; setelah seluruh klaster valid, konstruksi *spanning forest* dan lakukan *peeling* dari daun ke akar untuk memperoleh koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $d=15$, Union-Find berjalan jauh lebih cepat dari MWPM standar di perangkat keras tertanam (FPGA/ASIC) dengan penurunan ambang kode permukaan yang sangat kecil (sekitar $\sim 0{,}05\text{--}0{,}1\%$ poin absolut). Latihan: gambar dua iterasi penumbuhan klaster pada 4 defek di kisi $5\times 5$.</p>
  <h4>Batas Cakupan</h4><p>Hanya bekerja optimal untuk kode berbasis graf/permukaan; ekstensi ke hypergraph butuh modifikasi.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan untuk kendala latensi waktu-nyata (Subbab 13E). Sumber: Delfosse & Nickerson (2021), Quantum 5, 595, doi:10.22331/q-2021-12-02-595; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pertumbuhan klaster saat semua defek saling tersambung tanpa mengecek apakah tiap klaster sudah berparitas genap.</p>
  </details>
  <details>
  <summary><h3>D. Belief Propagation dan OSD untuk Kode qLDPC Umum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kode qLDPC ber-hypergraph tidak dapat langsung didekode dengan MWPM dan memperkenalkan BP+OSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan penyampaian pesan probabilitas pada graf Tanner serta teknik *Ordered Statistics Decoding* saat BP gagal konvergen akibat degenerasi.</p>
  <h4>Poin bahasan</h4><p>Graf Tanner; siklus pendek; BP gagal konvergen (*trapping sets*); *Ordered Statistics Decoding* (OSD).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kode qLDPC, satu galat data dapat memicu $\ge 3$ cek paritas sekaligus sehingga representasinya adalah *hyperedge*, bukan tepi 2-simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1: jalankan BP iteratif untuk mengestimasi peluang marginal tiap qubit mengalami galat. Tahap 2: jika BP tidak menemukan vektor galat valid dalam $I_{\max}$ iterasi, urutkan qubit berdasarkan ketidakpastian posterior dan selesaikan sistem linier tereduksi via eliminasi Gauss (OSD).</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari koreksi pada kode *bivariate bicycle* $[[144, 12, 12]]$ (IBM, 2024) menggunakan BP+OSD menurunkan laju galat secara eksponensial terhadap jarak pada rezim fisik $p \approx 10^{-3}$. Latihan: identifikasi alasan mengapa siklus pendek panjang 4 pada graf Tanner kode kuantum sering mengacaukan BP murni.</p>
  <h4>Batas Cakupan</h4><p>OSD memiliki kompleksitas komputasi $O(n^3)$ di kasus terburuk sehingga pengembangan dekoder cepat real-time masih aktif diteliti.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemahaman kode qLDPC Bab 16. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dekoder BP klasik murni tanpa pasca-pemrosesan OSD/stabilizer pada kode kuantum degenerat.</p>
  </details>
  <details>
  <summary><h3>E. Kendala Latensi Waktu-Nyata dan Masalah Backlog</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya antrean sindrom yang menumpuk secara eksponensial bila laju pemrosesan dekoder lebih lambat dari siklus kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rumus *backlog* Terhal dan mendemonstrasikan mengapa dekoder wajib lebih cepat dari waktu siklus $\tau_{\mathrm{cyc}}$ saat menemui gerbang non-Clifford.</p>
  <h4>Poin bahasan</h4><p>Waktu siklus $\tau_{\mathrm{cyc}}$ ($\sim 1\,\mu\text{s}$ pada superkonduktor); latensi dekoder $\tau_{\mathrm{dec}}$; masalah *backlog* eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika waktu tunda reaksi sebelum gerbang $T$ tumbuh sebagai $\tau_{\mathrm{react}} = \tau_{\mathrm{dec}} \cdot f$, maka setiap lapisan gerbang $T$ memperlebar antrean sindrom secara eksponensial kecuali throughput dekoder $> 1/\tau_{\mathrm{cyc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan arsitektur *windowed decoding* (memotong aliran sindrom menjadi jendela waktu tumpang tindih) atau paralelisasi FPGA/ASIC agar laju pemrosesan rata-rata selalu melampaui laju produksi data.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksperimen Google Willow (*Nature* 638, 2025), dekoder real-time mencapai latensi rata-rata $63\,\mu\text{s}$ pada jarak $d=5$ hingga satu juta siklus dengan waktu siklus perangkat keras $1{,}1\,\mu\text{s}$! Latihan: hitung rasio bit sindrom per detik yang harus diproses pada patch $d=21$ dengan $\tau_{\mathrm{cyc}} = 1\,\mu\text{s}$ (~$440\,\text{Mbps}$ per qubit logis!).</p>
  <h4>Batas Cakupan</h4><p>Aspek perancangan chip ASIC kriogenik hanya dibahas pada tingkat spesifikasi antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka metodologi simulasi Monte Carlo serta estimasi ambang di Bab 14. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengira dekoder hanya perlu cepat saat eksperimen memori berakhir (padahal komputasi aktif memerlukan keputusan adaptif saat gerbang $T$ berjalan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Model Derau dan Metodologi Simulasi Ambang Monte Carlo</h2></summary>
<p><strong>Catatan:</strong> Bab ini menstandarkan cara mengukur dan membandingkan angka ambang secara adil di antara berbagai kode, dari model kapasitas ideal hingga derau tingkat sirkuit penuh.</p>
  <details>
  <summary><h3>A. Tiga Lapisan Model Derau: Kapasitas, Fenomenologis, dan Sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga tingkat realisme simulasi yang menghasilkan angka ambang berbeda hampir satu orde besaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komponen kesalahan mana saja yang aktif pada masing-masing model dan mencegah perbandingan apel-dengan-jeruk.</p>
  <h4>Poin bahasan</h4><p>Code capacity noise; phenomenological noise; circuit-level depolarizing noise (SI1000 / SD6).</p>
  <h4>Definisi &amp; notasi</h4><p>Kisaran ambang kode permukaan tipikal: kapasitas $\approx 10{,}3\%$ (independen $X/Z$); fenomenologis $\approx 2{,}9\text{--}3{,}3\%$; sirkuit penuh $\approx 0{,}6\text{--}1{,}0\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan definisi parameter $p$ ketika melaporkan hasil ambang: apakah $p$ adalah laju galat per qubit diam, per CNOT dua qubit, atau per siklus ekstraksi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan contoh angka: model *SI1000* (Superconducting-Inspired) menetapkan bobot derau gerbang dua qubit $= p$, pengukuran $= 5p$, reset $= 2p$, dan gerbang satu qubit $= p/10$. Latihan: jelaskan mengapa angka ambang $p_{\mathrm{th}}$ tampak lebih kecil di model sirkuit daripada kapasitas kode.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model derau Pauli standar; simulasi derau koheren non-Clifford hanya dibahas secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kebingungan angka ambang '1%' vs '10%' yang kerap disalahpahami pembaca. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kode baru mengalahkan surface code dengan membandingkan ambang kapasitas kode baru terhadap ambang sirkuit surface code.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi Stabilizer Cepat dengan Sampling Monte Carlo</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema Gottesman-Knill untuk mensimulasikan jutaan tembakan sirkuit QEC secara komputasi ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur kerja simulasi standar: bangun sirkuit $\to$ ekstrak DEM $\to$ sampel sindrom dan observabel logis $\to$ dekode $\to$ hitung galat.</p>
  <h4>Poin bahasan</h4><p>Tabel tableau; sampling kerangka Pauli (*Pauli frame sampling*); galat standar binomial $\sigma_p = \sqrt{\hat{p}(1-\hat{p})/N}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memperkirakan laju galat logis $\varepsilon_L = 10^{-4}$ dengan ketidakpastian relatif $10\%$, dibutuhkan jumlah sampel $N \approx \frac{100}{\varepsilon_L} = 10^6$ tembakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan *Pauli frame propagation* untuk menyampel jutaan riwayat galat sekali jalan tanpa perlu mengulang simulasi aljabar kuantum dari nol pada setiap tembakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selang kepercayaan 95% ketika ditemukan $k = 40$ kegagalan dalam $N = 10^5$ sampel: $\hat{p} = 4{,}0 \times 10^{-4}$, $\sigma \approx 6{,}3 \times 10^{-5}$. Latihan: tentukan jumlah sampel minimum bila ingin membuktikan $\varepsilon_L < 10^{-6}$ secara meyakinkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sintaks spesifik pustaka kode tertentu; fokus pada prinsip algoritma dan statistiknya.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan simulasi numerik yang mendukung klaim di Bab 9 dan Bab 12. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan titik data $\varepsilon_L$ dengan jumlah kegagalan $k < 10$ tanpa batang galat statistik.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi Titik Ambang dan Analisis Skala Jarak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $p_{\mathrm{th}}$ dan eksponen kritis $\nu$ melalui perpotongan kurva $\varepsilon_L(p, d)$ dan penskalaan *finite-size*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode *scaling collapse* di sekitar titik kritis untuk memperoleh ketidakpastian ambang yang rigor.</p>
  <h4>Poin bahasan</h4><p>Variabel skala tak berdimensi $x = (p - p_{\mathrm{th}}) d^{1/\nu}$; eksponen korelasi $\nu$; faktor supresi $\Lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk fungsi penskalaan di dekat ambang: $\varepsilon_L(p, d) \approx A + B x + C x^2$ dengan $x = (p - p_{\mathrm{th}}) d^{1/\nu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan titik data untuk minimal 3–4 jarak kode (mis. $d=3,5,7,9$) di sekitar titik perpotongan, lalu lakukan penyesuaian kuadrat terkecil non-linier untuk memisahkan pergeseran ukuran terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Di rezim di bawah ambang ($p \ll p_{\mathrm{th}}$), periksa apakah kurva $\log(\varepsilon_L)$ terhadap $d$ linier sehingga kemiringannya menentukan $\Lambda = \varepsilon_d / \varepsilon_{d+2} \approx p_{\mathrm{th}}/p$. Latihan: estimasi $\varepsilon_{d=17}$ apabila $\varepsilon_{d=7} = 1{,}43\times 10^{-3}$ dan $\Lambda = 2{,}14$ ($\approx 1{,}43\times 10^{-3} / 2{,}14^5 \approx 3{,}18\times 10^{-5}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila lantai galat berkorelasi langka belum mendominasi.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat analisis kuantitatif langsung untuk membaca data eksperimen Willow (Bab 15). Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis lurus ekstrapolasi jauh dari titik ambang ketika $d$ sangat kecil (efek *boundary* masih besar).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Anggaran Galat (Error Budget) per Komponen Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kontribusi masing-masing sumber kesalahan fisik terhadap penurunan faktor supresi $\Lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metode sensitivitas turunan parsial $\partial (1/\Lambda) / \partial p_i$ untuk menentukan prioritas peningkatan perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Anggaran galat; komponen dua-qubit gate (CZ/CNOT), pembacaan, reset, idle/dekoreherensi, dan kebocoran (leakage).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam aproksimasi orde pertama di bawah ambang, $\frac{1}{\Lambda} \approx \sum_i w_i p_i$, di mana $w_i$ adalah koefisien sensitivitas komponen $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu per satu parameter derau $p_i$ di simulator dan ukur perubahan $\Lambda$. Hasilnya memetakan apakah upaya rekayasa paling bernilai diarahkan ke gerbang dua qubit, waktu koherensi $T_1/T_2$, atau pembacaan ancilla.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada arsitektur superkonduktor tipikal, gerbang dua qubit dan kesalahan kebocoran/pembacaan sering menyumbang $>70\%$ dari total $1/\Lambda$. Latihan: hitung kenaikan $\Lambda$ jika kontribusi gerbang dua qubit ditekan dari $0{,}3\%$ ke $0{,}15\%$ sementara komponen lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai analisis sensitivitas arsitektural; detail optimasi pulsa perangkat keras dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Jembatan praktis antara teori QEC dan rekayasa fisika eksperimental. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan investasi hanya pada pemanjangan $T_1$ sambil mengabaikan kesalahan kebocoran ke tingkat energi $|2\rangle$ saat gerbang CZ.</p>
  </details>
  <details>
  <summary><h3>E. Teknik Sampling Kejadian Langka (Importance Sampling)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kendala komputasi saat memverifikasi target galat logis $10^{-10}$ hingga $10^{-15}$ yang mustahil dicapai dengan Monte Carlo polos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep pembobotan ulang (*subset sampling* / *splitting*) untuk mengestimasi ekor distribusi kesalahan langka secara akurat.</p>
  <h4>Poin bahasan</h4><p>Subset sampling berdasarkan berat galat $w$; bobot eksak binomial $P(w) = \binom{M}{w} p^w (1-p)^{M-w}$; ketidakpastian terkontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_L = \sum_{w=w_{\min}}^{M} P(w) \cdot P(\text{fail} \mid w)$, di mana $w_{\min} = \lceil d/2 \rceil$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih menyampel $p$ kecil langsung, sampellah tepat $w$ kesalahan secara paksa untuk $w = w_{\min}, w_{\min}+1, \dots$, ukur peluang kegagalan bersyaratnya, lalu jumlahkan dengan bobot binomial eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $M = 1000$ lokasi dan $p = 10^{-4}$, peluang eksak kejadian $w=4$ adalah $P(w=4) = \binom{1000}{4}(10^{-4})^4(1-10^{-4})^{996} \approx 3{,}75\times 10^{-6}$, yaitu rata-rata 1 kali setiap $\sim 2{,}67\times 10^5$ sampel polos, namun dapat diestimasi jauh lebih hemat variansi hanya dalam beberapa ribu sampel *subset sampling*! Latihan: periksa kapan metode ini bias jika mengabaikan suku $w > w_{\max}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh lokasi galat memiliki peluang seragam atau terkelompok ke beberapa kelas bobot.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka tinjauan eksperimen QEC historis dan mutakhir di Bab 15. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi Monte Carlo standar memadai untuk menguji target kegagalan algoritma kriptografi $10^{-12}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perkembangan Eksperimental QEC hingga Rezim Di Bawah Ambang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri tonggak eksperimen nyata koreksi kesalahan kuantum dari kode repetisi awal hingga demonstrasi bersejarah di bawah ambang kode permukaan.</p>
  <details>
  <summary><h3>A. Tonggak Awal: NMR, Ion Terjebak, dan Superkonduktor Generasi Pertama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perjalanan eksperimental dari pembuktian konsep kode 3-qubit hingga pencapaian titik impas (*break-even*) pertama di rongga bosonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bukti konsep pasif (sekali jalan) dari siklus koreksi aktif berulang (*repeated QEC*) yang melampaui umur qubit fisik terbaik.</p>
  <h4>Poin bahasan</h4><p>Pengukuran aktif berulang; definisi ketat *break-even* ($\tau_L > \max \tau_{\mathrm{phys}}$); kontrol umpan balik waktu-nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio peningkatan *gain* $G = \frac{\varepsilon_{\mathrm{phys}}}{\varepsilon_L}$ atau $\frac{\tau_L}{\tau_{\mathrm{phys,best}}}$; syarat *break-even*: $G > 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap klaim eksperimen terhadap tiga kriteria: (1) apakah sindrom dibaca aktif berulang kali; (2) apakah koreksi/Pauli frame diterapkan waktu-nyata; (3) apakah laju galat logis mengalahkan qubit fisik terbaiknya di chip yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan *break-even*: jika sebuah qubit logis mempertahankan masa koherensi $\tau_L = 1{,}2\,\text{ms}$ dengan siklus koreksi aktif tanpa membuang tembakan, sementara qubit fisik terbaiknya di chip yang sama hanya bertahan $\tau_{\mathrm{phys,best}} = 0{,}8\,\text{ms}$, maka *gain* yang dicapai adalah $G = \tau_L / \tau_{\mathrm{phys,best}} = 1{,}5 > 1$ (melampaui titik impas). Latihan: identifikasi prasyarat perangkat keras yang dulu belum terpenuhi hingga dekade 2020-an.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi pencapaian QEC; rincian mekanisme fisik ion/superkonduktor dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks historis bagi lompatan Willow di Subbab 15B. Sumber: Google Quantum AI / Acharya et al. (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menyebut demonstrasi satu siklus kode 3-qubit sebagai pembuktian *fault-tolerant quantum computing*.</p>
  </details>
  <details>
  <summary><h3>B. Terobosan Prosesor Willow: Surface Code Jarak 3, 5, dan 7</h3></summary>
  <p><strong>Catatan:</strong> Membedah data empiris utama Google Quantum AI (*Nature* 638, 2025) yang membuktikan supresi galat eksponensial di bawah ambang kode permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis nilai $\Lambda = 2{,}14 \pm 0{,}02$, laju galat logis distance-7 sebesar $0{,}143\% \pm 0{,}003\%$ per siklus, dan perbandingan terhadap qubit fisik terbaik.</p>
  <h4>Poin bahasan</h4><p>Prosesor Willow (105 qubit transmon, 101 qubit dipakai untuk $d=7$); waktu siklus $1{,}1\,\mu\text{s}$; *break-even* $2{,}4 \pm 0{,}3\times$.</p>
  <h4>Definisi &amp; notasi</h4><p>Data terukur: $\varepsilon_{d=7} = (0{,}143 \pm 0{,}003)\%$ per siklus; faktor supresi $\Lambda = \varepsilon_d / \varepsilon_{d+2} = 2{,}14 \pm 0{,}02$; estimasi $\varepsilon_{d=5} \approx 0{,}306\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi kurva: setiap kali jarak dinaikkan $\Delta d = 2$ (dari $3 \to 5 \to 7$), peluang galat logis per siklus menyusut lebih dari separuhnya secara stabil hingga jutaan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\Lambda = 2{,}14$, proyeksikan jarak yang dibutuhkan agar $\varepsilon_L \le 10^{-6}$ per siklus: dari $0{,}143\%$, perlu faktor $\approx 1430$, yaitu $k \approx \frac{\ln 1430}{\ln 2{,}14} \approx 9{,}5 \to 10$ kenaikan jarak ($\Delta d = 20$), artinya jarak $d \approx 27$ ($\sim 1{.}457$ qubit fisik!). Latihan: bandingkan estimasi ini dengan nilai jika $\Lambda$ naik ke $4$ ($d \approx 17$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada memori kuantum (pertahanan keadaan $|0_L\rangle, |1_L\rangle, |+_L\rangle, |-_L\rangle$), belum menjalankan gerbang $T$ universal.</p>
  <h4>Keterkaitan</h4><p>Bukti empiris sentral bagi validitas teori threshold Bab 9 dan Bab 12. Sumber: Google Quantum AI / Acharya et al. (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengira pencapaian memori di bawah ambang sudah berarti komputer kuantum toleran galat skala penuh (ribuan qubit logis) telah selesai.</p>
  </details>
  <details>
  <summary><h3>C. Demonstrasi Dekoding Waktu-Nyata dan Manajemen Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran DQLR (*Data Qubit Leakage Removal*) dan dekoder latensi $63\,\mu\text{s}$ dalam mempertahankan kinerja di bawah ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana qubit yang bocor ke tingkat $|2\rangle$ harus dikembalikan secara aktif agar tidak menularkan galat berkorelasi lintas siklus.</p>
  <h4>Poin bahasan</h4><p>Penghapus kebocoran (DQLR); latensi dekoder $63\,\mu\text{s}$ pada $d=5$; ketahanan hingga $10^6$ siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa reset kebocoran, populasi $|2\rangle$ tumbuh linier dan menciptakan rantai *defect* persisten melintasi banyak siklus waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan protokol DQLR secara berkala pada qubit data untuk mengosongkan tingkat $|2\rangle$ ke ruang komputasi tanpa mengganggu superposisi $|0\rangle, |1\rangle$, dipadukan dengan dekoder neural/graf waktu-nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi selisih waktu antara siklus fisik ($1{,}1\,\mu\text{s}$) dan latensi rata-rata dekoder ($63\,\mu\text{s}$): ini masih dapat ditoleransi untuk memori paralel karena *pipelining*, tetapi membatasi laju gerbang non-Clifford adaptif! Latihan: hitung rasio percepatan dekoder yang ideal untuk menjalankan algoritma Shor cepat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak terhadap QEC; fisika tingkat energi anharmonik transmon dirujuk ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang masalah *backlog* dari Subbab 13E. Sumber: Google Quantum AI / Acharya et al. (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran ke $|2\rangle$ sama mudahnya dikoreksi oleh kode permukaan standar seperti galat Pauli $X$ atau $Z$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Lintas Platform: Superkonduktor, Ion Terjebak, dan Atom Netral</h3></summary>
  <p><strong>Catatan:</strong> Menilai kekuatan dan keterbatasan masing-masing platform fisik dalam mewujudkan QEC skala besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan fidelitas gerbang 2-qubit, waktu siklus QEC, dan fleksibilitas konektivitas (planar 2D vs semua-ke-semua vs rekonfigurabel).</p>
  <h4>Poin bahasan</h4><p>Superkonduktor ($\tau_{\mathrm{cyc}} \sim 1\,\mu\text{s}$, 2D lokal); Ion terjebak (fidelitas sangat tinggi, $\tau_{\mathrm{cyc}} \sim \text{ms}$); Atom netral (konektivitas rekonfigurabel, paralelisme logis).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompromi kecepatan vs konektivitas: platform cepat memperpendek waktu total algoritma, sedangkan platform ber-konektivitas luas mempermudah kode qLDPC ber-overhead rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap platform ke pasangan kode terbaiknya: superkonduktor ke surface code/planar qLDPC; atom netral dan ion terjebak ke kode CSS transversal, kode warna, dan qLDPC jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah algoritma memerlukan $10^8$ siklus logis, waktu eksekusi pada $\tau_{\mathrm{cyc}} = 1\,\mu\text{s}$ adalah $100$ detik, sedangkan pada $\tau_{\mathrm{cyc}} = 1\,\text{ms}$ mencapai $10^5$ detik ($\approx 28$ jam). Latihan: hitung berapa faktor penghematan jumlah qubit yang dibutuhkan atom netral agar seimbang secara waktu-ruang.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat arsitektural QEC; fisika perangkap ion dan pinset optik dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan menuju kode qLDPC modern di Bab 16. Sumber: Google Quantum AI / Acharya et al. (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja platform hanya dari fidelitas gerbang dua qubit mentah tanpa memasukkan waktu siklus koreksi kesalahan.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan Tersisa Menuju Qubit Logis Komputasional</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesenjangan antara memori kuantum jarak-7 tunggal dengan prosesor berisi ratusan qubit logis yang saling berinteraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci empat pencapaian berikutnya: operasi dua qubit logis di bawah ambang, distilasi/kultivasi $T$, mitigasi sinar kosmik, dan integrasi kontrol kriogenik.</p>
  <h4>Poin bahasan</h4><p>Memori logis vs komputasi logis; lantai galat berkorelasi radiasi; skala kabel/daya kriostat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Willow $d=7$, lantai galat langka muncul setiap $\sim 1$ jam ($\sim 3\times 10^9$ siklus). Untuk komputasi skala besar yang berjalan berjam-jam pada ribuan qubit logis, laju kejadian ini harus ditekan beberapa orde besaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan pengujian eksperimental *lattice surgery* di bawah ambang dan integrasi pengurasan radiasi (*gap engineering* / pelindung timbal) pada paket chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $1000$ qubit logis, peristiwa berkorelasi sekali per jam per patch 100-qubit akan melonjak menjadi rata-rata sekali setiap $3{,}6$ detik di seluruh prosesor! Latihan: hitung berapa lama komputasi kontinu dapat bertahan tanpa menabrak peristiwa tersebut.</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan sistem kriogenik penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka era kode efisien baru (qLDPC) pada Bab 16. Sumber: Google Quantum AI / Acharya et al. (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi laju galat memori jarak-7 langsung ke jarak-27 tanpa memperhitungkan lantai galat radiasi pengion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kode Quantum Low-Density Parity-Check (qLDPC) dan Efisiensi Overhead</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lompatan revolusioner menuju komputasi kuantum ber-overhead rendah melalui keluarga kode stabilizer jarang (sparse) yang melampaui batas planar 2D.</p>
  <details>
  <summary><h3>A. Definisi Kode qLDPC dan Pembebasan dari Batas Planar</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat bobot generator dan derajat qubit terbatas ($O(1)$) sambil menaikkan laju kode $k/n$ melampaui $1/n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kode qLDPC umum (koneksi jangka panjang) dari kode permukaan 2D yang dibatasi oleh teorema BPT.</p>
  <h4>Poin bahasan</h4><p>Kode keluarga $[[n, k, d]]$ dengan bobot baris/kolom matriks $[H_X \mid H_Z]$ terbatas oleh konstanta $w$; laju asimptotik konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat qLDPC: setiap stabilizer menyentuh $\le w$ qubit data, dan setiap qubit data terlibat dalam $\le c$ stabilizer, dengan $w, c = O(1)$ saat $n \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan melepaskan syarat lokalitas planar 2D, kode qLDPC mampu menyandikan banyak qubit logis dalam satu blok besar dengan rasio $k/n$ jauh lebih tinggi dari $1/d^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan efisiensi: untuk menyandikan $k=12$ qubit logis pada jarak $d=12$, kode permukaan rotated memerlukan $12 \times (2\cdot 12^2 - 1) = 3{.}444$ qubit fisik, sedangkan kode *bivariate bicycle* $[[144, 12, 12]]$ hanya butuh $144$ data + $144$ ancilla $= 288$ qubit fisik! Latihan: hitung rasio penghematan qubitnya ($\sim 12\times$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep dan parameter kode CSS jarang; pembuktian konstruksi *balanced product* atau *expander* kompleks disederhanakan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti batas BPT yang dibuktikan di Subbab 12F. Sumber: Bravyi et al. / IBM Quantum (2024), Nature 627, doi:10.1038/s41586-024-07107-7; Eberhardt et al. (2025), PRX Quantum 6, 040330, doi:10.1103/qv65-vmzr.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kode dengan laju tinggi ($k/n$ konstan) otomatis dapat dibangun pada chip superkonduktor planar satu lapis tanpa kabel penghubung silang.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Produk Hipergraf dan Kode Bivariate Bicycle (IBM 2024)</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur aljabar kode *bivariate bicycle* (Bravyi dkk., *Nature* 2024) yang mempertahankan bobot stabilizer 6 dan struktur kisi dua lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan matriks $A$ dan $B$ berbasis polinomial bivariat siklik dan membuktikan kondisi komutasi $AB = BA$.</p>
  <h4>Poin bahasan</h4><p>Polinomial siklik $x^\ell = 1, y^m = 1$; matriks $H_X = [A \mid B]$, $H_Z = [B^T \mid A^T]$; ketebalan tata letak (biplanar, derajat 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat komutasi CSS: $H_X H_Z^T = A B + B A = 0 \pmod 2$ terpenuhi otomatis karena polinomial bivariat saling berkomutasi di $\mathbb{F}_2[x,y]/(x^\ell-1, y^m-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih parameter $(\ell, m)$ dan dua polinomial ber-bobot 3 ($A$ dan $B$). Setiap qubit hanya terhubung ke 6 tetangga pada kisi biplanar (satu lapis planar + beberapa koneksi jarak jauh terbatas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kanonik Bravyi dkk. (*Nature* 2024): $\ell=12, m=6$ ($n = 2\ell m = 144$), menghasilkan kode *gross code* $[[144, 12, 12]]$ dengan bobot cek 6 dan ambang sirkuit kompetitif ($\sim 0{,}7\text{--}0{,}8\%$)! Latihan: hitung ukuran blok data untuk $\ell=15, m=6$ ($n=180$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter dan prinsip konstruksi; detail algoritma *routing* kabel fisik chip ada di literatur teknik perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Salah satu pencapaian terpenting dalam riset QEC periode 2024–2025. Sumber: Bravyi et al. / IBM Quantum (2024), Nature 627, doi:10.1038/s41586-024-07107-7; Eberhardt et al. (2025), PRX Quantum 6, 040330, doi:10.1103/qv65-vmzr.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bobot stabilizer 6 selalu lebih buruk daripada bobot 4 padahal penghematan $10\times$ jumlah qubit dapat mengkompensasi sedikit penurunan ambang.</p>
  </details>
  <details>
  <summary><h3>C. Kode qLDPC Baik secara Asimptotik (Good qLDPC Codes)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum terobosan teoretis (Panteleev-Kalachev, Leverrier-Zémor) yang membuktikan keberadaan kode qLDPC dengan $k = \Theta(n)$ dan $d = \Theta(n)$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lompatan dari penghalang jarak $d \sim \sqrt{n}\log n$ menuju penskalaan jarak linier optimal.</p>
  <h4>Poin bahasan</h4><p>Good quantum code ($k = \Theta(n), d = \Theta(n)$); kompleks rantai 2-suku; *quantum Tanner codes*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tercapai serentak: laju konstan $k/n \ge R_0 > 0$, jarak relatif konstan $d/n \ge \delta_0 > 0$, dan bobot stabilizer $O(1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerangka aljabar homologi (*chain complex*) tiga ruang vektor $C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0$ dengan syarat $\partial_1 \partial_2 = 0$, sehingga $H_X = \partial_1, H_Z = \partial_2^T$ otomatis saling berkomutasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan penskalaan jarak untuk $n = 1000$ qubit: surface code ($d \approx \sqrt{1000} \approx 31$, $k=1$) vs kode qLDPC jarak linier ($d \propto n$, $k \propto n$). Latihan: jelaskan mengapa konstanta tersembunyi (bobot cek $w$ yang besar) membuat kode qLDPC asimptotik belum otomatis praktis untuk $n < 10^4$.</p>
  <h4>Batas Cakupan</h4><p>Disajikan pada tingkat teoretis konseptual tanpa pembuktian panjang ekspander dua sisi.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan pertanyaan terbuka 25 tahun sejak Calderbank-Shor (1996). Sumber: Bravyi et al. / IBM Quantum (2024), Nature 627, doi:10.1038/s41586-024-07107-7; Eberhardt et al. (2025), PRX Quantum 6, 040330, doi:10.1103/qv65-vmzr.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kode qLDPC baik secara asimptotik otomatis memiliki ambang sirkuit tinggi pada chip generasi sekarang.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Gerbang Logis dan Alamat Qubit pada Blok qLDPC</h3></summary>
  <p><strong>Catatan:</strong> Mengulas tantangan utama qLDPC: bagaimana menjalankan gerbang logis secara selektif terhadap satu dari $k$ qubit logis yang tersimpan dalam blok yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan gagasan *generalized lattice surgery* (menambah patch ancilla) dan *automorphism gates* untuk manipulasi logis.</p>
  <h4>Poin bahasan</h4><p>Akses alamat qubit individual (*addressability*); *generalized lattice surgery*; pertukaran memori qLDPC dengan prosesor surface code.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena banyak qubit logis terbenam bersama dalam satu blok, gerbang fisik tunggal memengaruhi beberapa operator logis sekaligus kecuali dirancang lewat pasangan ancilla pengukur paritas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan arsitektur hibrida: simpan ratusan qubit logis secara padat di blok memori qLDPC, lalu pindahkan (*teleport/swap*) qubit logis aktif ke prosesor *surface code* untuk mengeksekusi komputasi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi trade-off memori vs logika: bila sebuah algoritma hanya mengolah 10% qubit secara aktif per langkah, menggabungkan memori qLDPC dan komputasi surface code dapat memangkas total qubit fisik secara substansial. Latihan: identifikasi alasan mengapa ekstraksi sindrom paralel seluruh blok qLDPC lebih menuntut daripada surface code.</p>
  <h4>Batas Cakupan</h4><p>Riset gerbang logis qLDPC berkecepatan tinggi masih sangat aktif dan belum semapan *lattice surgery* planar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keseimbangan objektif antara keunggulan memori qLDPC dan keluwesan operasi surface code. Sumber: Bravyi et al. / IBM Quantum (2024), Nature 627, doi:10.1038/s41586-024-07107-7; Eberhardt et al. (2025), PRX Quantum 6, 040330, doi:10.1103/qv65-vmzr.</p>
  <h4>Kesalahan umum</h4><p>Mengira penghematan $10\times$ pada mode memori otomatis berarti penghematan $10\times$ yang sama untuk seluruh pabrik gerbang $T$ dan komputasi logis.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi Planar dan qLDPC Terbuka untuk Perangkat Keras 2D</h3></summary>
  <p><strong>Catatan:</strong> Meninjau upaya terbaru merancang kode qLDPC dengan batas terbuka yang mengoptimalkan metrik $k d^2 / n$ pada tata letak 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kurva kompromi antara rasio $k d^2 / n$ dan panjang koneksi fisik maksimum yang dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Metrik efisiensi $k d^2 / n$; batas terbuka (*open boundaries*); hubungan interaksi lokal jarak menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh kode planar qLDPC (*PRX Quantum* 6, 040330, 2025): $[[72,8,4]]$ ($kd^2/n = 1{,}78$), $[[128,8,6]]$ ($2{,}25$), $[[200,8,9]]$ ($3{,}24$), dan $[[288,8,12]]$ ($4{,}00$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $kd^2/n$ terhadap surface code ($kd^2/n = 1{,}00$): setiap nilai di atas $1$ menunjukkan penghematan nyata dalam sumber daya qubit fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode $[[288, 8, 12]]$, rasio $k d^2 / n = \frac{8 \times 144}{288} = 4{,}00$, empat kali lebih padat dari patch surface code terpisah. Latihan: hitung total qubit fisik yang dibutuhkan oleh 8 patch surface code $d=12$ sebagai pembanding ($8 \times 144 = 1{.}152$ data qubit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada prinsip parameter efisiensi dan bukan konstruksi batas anyon detail.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka topik kode subsistem dan galat berkorelasi di Bab 17. Sumber: Bravyi et al. / IBM Quantum (2024), Nature 627, doi:10.1038/s41586-024-07107-7; Eberhardt et al. (2025), PRX Quantum 6, 040330, doi:10.1103/qv65-vmzr.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tambahan kerumitan *routing* konektivitas silang saat membandingkan $kd^2/n$ mentah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kode Subsistem, Galat Berkorelasi, dan Kebocoran Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani dua hal di luar asumsi kode stabilizer standar: relaksasi syarat pengukuran melalui derajat kebebasan gauge dan kegagalan koreksi akibat derau berkorelasi atau kebocoran.</p>
  <details>
  <summary><h3>A. Formalisme Kode Subsistem dan Operator Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembagian ruang kode menjadi subsistem logis dan subsistem gauge yang tidak perlu dilindungi dari kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan pengukuran operator gauge berbobot rendah untuk merekonstruksi stabilizer berbobot lebih besar.</p>
  <h4>Poin bahasan</h4><p>Grup gauge non-abelian $\mathcal{G}$; pusat stabilizer $\mathcal{S} = \mathcal{Z}(\mathcal{G})$; kode Bacon-Shor $[[m^2, 1, m]]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kode Bacon-Shor $m \times m$, operator gauge hanya berupa cek bobot-2 ($X_i X_j$ dan $Z_i Z_j$ antar tetangga), sedangkan stabilizer sejatinya adalah produk kolom/baris bobot-$2m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur operator gauge bobot-2 secara lokal, lalu kalikan hasil pengukuran yang relevan di perangkat lunak klasik untuk memperoleh nilai eigen stabilizer bobot-$2m$ secara tidak langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $m=3$, kode Bacon-Shor $[[9,1,3]]$ hanya membutuhkan pengukuran paritas 2-qubit tetangga terdekat (seperti kode repetisi!), tanpa pernah perlu menjalankan pengukuran generator bobot 4 atau 6 langsung pada perangkat keras. Latihan: identifikasi alasan mengapa kode Bacon-Shor tidak memiliki *threshold* asimptotik saat $m \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada Bacon-Shor dan gagasan gauge; aplikasi *Floquet codes* disinggung ringkas di 17B.</p>
  <h4>Keterkaitan</h4><p>Memperluas formalisme stabilizer Bab 6 ke grup operator non-abelian. Sumber: Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua hasil pengukuran operator gauge harus bernilai $+1$ (sebenarnya masing-masing acak; hanya produk stabilizer yang deterministik).</p>
  </details>
  <details>
  <summary><h3>B. Kode Floquet dan Ekstraksi Sindrom Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga kode yang tidak memiliki stabilizer statis tetap melainkan membentuk qubit logis dari jadwal pengukuran bobot-2 periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan siklus 3-fase pengukuran cek $XX, YY, ZZ$ pada kisi heksagonal (*honeycomb code* Hastings-Haah).</p>
  <h4>Poin bahasan</h4><p>Grup stabilizer sesaat (*instantaneous stabilizer group*, ISG); siklus periodik 3 langkah; pengurangan bobot pengukuran ke $2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap langkah waktu $t \pmod 3$, diukur satu tipe tepi kisi ($XX$, lalu $YY$, lalu $ZZ$), menghasilkan pembaruan ISG yang secara terus-menerus membentuk satu kode jarak-$d$ tanpa pernah mengukur operator bobot $>2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sangat cocok untuk perangkat keras yang memiliki gerbang pengukuran paritas dua qubit bawaan (seperti arsitektur Majorana/fotonik atau kopler khusus).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan bobot cek pengukuran pada *honeycomb code* ($w=2$) dengan surface code ($w=4$) dan color code ($w=6$). Latihan: jelaskan bagaimana operator logis harus ikut berevolusi antar langkah siklus waktu agar tetap berada di normalizer ISG.</p>
  <h4>Batas Cakupan</h4><p>Tingkat rincian dibatasi pada pengantar konseptual tanpa pembuktian homologi kisi periodik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan alternatif di luar kode stabilizer statis. Sumber: Hastings & Haah (2021), Quantum 5, 564, doi:10.22331/q-2021-10-19-564; Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis *honeycomb code* seolah-olah semua operator pengukurnya saling berkomutasi pada waktu yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Fisika Kebocoran (Leakage) ke Luar Ruang Komputasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa transisi ke tingkat energi $|2\rangle$ atau kehilangan foton melumpuhkan asumsi aljabar Pauli dan menularkan galat antar siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *leakage* (terperangkap di $|2\rangle$) dari *seepage* (kembali acak ke $\{|0\rangle, |1\rangle\}$) dan merancang unit reduksi kebocoran (LRU).</p>
  <h4>Poin bahasan</h4><p>Populasi kebocoran $p_{\mathrm{leak}}$; efek *error bursts* ruang-waktu; unit *Leakage Reduction Unit* (LRU).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu qubit bocor selama $T_{\mathrm{leak}}$ siklus sebelum meluruh kembali, ia menciptakan sekitar $T_{\mathrm{leak}}$ peristiwa detektor berkorelasi dan menghancurkan jarak kode lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisipkan LRU (baik berbasis swap ancilla, reset microwave selektif, maupun protokol DQLR) di jadwal siklus agar masa hidup rata-rata kebocoran $< 1$ siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung jumlah siklus rata-rata sebelum kebocoran meluruh dengan peluang $p_{\mathrm{seep}} = 0{,}1$ per siklus: $\bar{T} = 1/0{,}1 = 10$ siklus, yang mampu merusak anggaran galat 10 putaran sekaligus! Latihan: bandingkan dampak kebocoran pada qubit data dibanding qubit ancilla yang rutin direset.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku tingkat QEC; desain pulsa DRAG untuk menekan eksitasi $|2\rangle$ ada di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks fisika di balik teknik DQLR Google Willow pada Subbab 15C. Sumber: Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan kebocoran hanya sebagai peningkatan kecil peluang depolarisasi satu qubit tanpa korelasi waktu.</p>
  </details>
  <details>
  <summary><h3>D. Galat Berkorelasi Spasial, Radiasi Pengion, dan Crosstalk</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pelanggaran asumsi independensi galat akibat *crosstalk* frekuensi dan tumbukan partikel kosmik/radioaktif pada substrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi mekanisme bagaimana satu peristiwa energi tinggi menghasilkan puluhan defek simultan melintasi seluruh chip.</p>
  <h4>Poin bahasan</h4><p>Quasipartikel fonon; peristiwa *error burst*; laju kejadian $\sim 10^{-4}\,\text{Hz}$ (sekali tiap beberapa jam atau menit pada chip berbeda).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila satu *burst* membalik seluruh qubit dalam radius $R > d/2$, probabilitas kegagalan logis tidak lagi meluruh saat $d$ ditambah, melainkan jenuh di lantai $p_{\mathrm{burst}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi gabungan perangkat keras dan lunak: perangkap fonon/superkonduktor *gap engineering*, pelindung timbal bawah tanah, dan desain perangkat lunak terdistribusi antar modul yang tidak berbagi substrat tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sebuah tumbukan partikel berenergi tinggi pada substrat silikon memancarkan fonon akustik yang merusak quasipartikel dalam radius propagasi $R \approx 1\text{--}2\,\text{mm}$ di sekitar titik tumbukan. Bila jarak kisi antar-qubit transmon adalah $0{,}25\,\text{mm}$, maka satu kejadian langsung mengganggu $\pi (R/0{,}25)^2 \approx 50\text{--}200$ qubit secara bersamaan; perangkap *gap engineering* bertujuan memangkas radius efektif $R$ hingga di bawah setengah jarak kode.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme mikroskopis fonon di substrat silikon dirujuk ke Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pelanggaran threshold (Subbab 9E) ke data empiris terkini. Sumber: Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penumpukan banyak qubit tambahan dalam satu keping chip tunggal selalu terus menurunkan laju galat logis tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Galat Koheren dan Teknik Randomized Compiling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa galat rotasi sistematik (over-rotation) terakumulasi jauh lebih cepat ($O(\theta^2)$ vs $O(N\theta^2)$) dan cara mengonversinya menjadi derau Pauli stokastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan *Pauli twirling* untuk menghapus suku non-diagonal kanal galat tanpa menambah kedalaman sirkuit.</p>
  <h4>Poin bahasan</h4><p>Derau koheren $\exp(-i\theta Z)$; *Pauli twirling* $\mathcal{E}_{\mathrm{twirl}}(\rho) = \frac{1}{|\mathcal{P}|}\sum_{P} P \mathcal{E}(P\rho P) P$; *randomized compiling*.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk galat koheren berulang $m$ kali, fidelitas jatuh sebagai $\sim 1 - (m\theta)^2$, sedangkan galat stokastik independen jatuh hanya sebagai $\sim 1 - m\theta^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisipkan pasangan gerbang Pauli acak yang secara logis saling meniadakan (dikompilasi ke gerbang satu qubit terdekat) di sekeliling setiap gerbang dua qubit bising sehingga kanal efektif terproyeksi menjadi Pauli murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\theta = 0{,}01$ rad dan $m = 100$ siklus, galat koheren tanpa twirling menghasilkan deviasi $(100\times 0{,}01)^2 = 1$ (gagal total!), sedangkan setelah diubah menjadi derau stokastik peluangnya hanya $100 \times (0{,}01)^2 = 0{,}01$. Latihan: buktikan bahwa merata-ratakan kanal atas grup Pauli $\{I,X,Y,Z\}$ menghapus semua elemen luar diagonal matriks $\chi$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah laju galat total rata-rata, hanya mengubah strukturnya menjadi tak berkorelasi antar siklus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka arsitektur kode bosonik serta bias-derau di Bab 18. Sumber: Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052.</p>
  <h4>Kesalahan umum</h4><p>Mengira *randomized compiling* dapat menurunkan laju galat fisik rata-rata per gerbang (ia hanya menekan akumulasi interferensi konstruktif).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kode Bosonik dan Eksploitasi Bias Derau (Noise-Biased QEC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi memperkaya ruang Hilbert secara fisik (resonator harmonik) atau memanfaatkan ketimpangan laju galat $X$ terhadap $Z$ untuk menyederhanakan koreksi.</p>
  <details>
  <summary><h3>A. Arsitektur Qubit Bosonik: Cat Code dan GKP Code</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ruang Hilbert berdimensi tak hingga dari satu mode osilator harmonik untuk menyandikan qubit logis dengan redundansi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prinsip pengkodean kode Cat (superposisi keadaan koheren $|\pm\alpha\rangle$) terhadap kode GKP (kisi posisi-momentum).</p>
  <h4>Poin bahasan</h4><p>Keadaan koheren $|\alpha\rangle$; kode Cat $|\pm\alpha\rangle$ dengan supresi bit-flip eksponensial $\sim e^{-2|\alpha|^2}$; kode GKP (Gottesman-Kitaev-Preskill).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Cat qubit stabil, laju bit-flip meluruh eksponensial $\Gamma_X \propto e^{-2|\alpha|^2}$, sementara laju phase-flip hanya tumbuh linier $\Gamma_Z \propto 2|\alpha|^2 \kappa_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih merakit 5–49 qubit fisik untuk mendapatkan satu qubit tahan galat pertama, tanamkan redundansi awal langsung dalam satu rongga gelombang mikro atau mode osilator optik, lalu lapisi kode luar ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata jumlah foton $|\alpha|^2 = 8$, faktor supresi bit-flip mencapai $e^{-16} \approx 1{,}1 \times 10^{-7}$ sambil hanya meningkatkan laju phase-flip sebanyak $16\times$! Latihan: jelaskan mengapa kode GKP ideal tidak dapat dibuat secara fisik (membutuhkan energi tak hingga) sehingga digunakan amplop Gaussian terbatasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat koreksi kesalahan kode bosonik; implementasi Hamiltonia dua-foton Kerr atau disipatif ada di literatur perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alternatif terhadap pengkodean multi-qubit murni. Sumber: Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengira kode bosonik tunggal mampu mencapai laju galat $10^{-15}$ tanpa perlu lapisan luar kode koreksi (mis. repetisi atau surface code).</p>
  </details>
  <details>
  <summary><h3>B. Konsep Bias Derau dan Ambang Kode Permukaan XZZX</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio bias $\eta = p_Z / (p_X + p_Y)$ yang tinggi meningkatkan ambang koreksi kode permukaan secara dramatis ketika stabilizer disesuaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedah modifikasi stabilizer dari $XXXX/ZZZZ$ standar menjadi satu jenis seragam $XZZX$ di seluruh plaquette.</p>
  <h4>Poin bahasan</h4><p>Bias derau $\eta = p_Z / (p_X + p_Y)$; kode permukaan XZZX (Bonilla Ataides dkk., 2021); pemisahan menjadi rantai repetisi 1D saat $\eta \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada batas bias murni ($\eta \to \infty$, hanya galat $Z$), setiap galat $Z$ hanya menciptakan pasangan defek di sepanjang diagonal 1D sehingga kode XZZX terdekomposisi menjadi kumpulan kode repetisi 1D dengan ambang kapasitas mencapai $50\%$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap plaquette $X$ dan $Z$ dengan operator identik $X_N Z_E Z_W X_S$. Untuk derau bias tinggi, dekoder langsung memperoleh manfaat orientasi rantai tanpa menambah satu pun qubit fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bias $\eta = 100$, ambang kapasitas kode XZZX melonjak jauh melampaui kode permukaan CSS standar ($\sim 10{,}9\%$), memungkinkan penghematan jumlah qubit fisik untuk target $\varepsilon_L$ sama. Latihan: buktikan bahwa dua plaquette XZZX bersebelahan saling berkomutasi karena berbagi satu $X$ dan satu $Z$ yang saling antikomutasi sebanyak dua kali.</p>
  <h4>Batas Cakupan</h4><p>Kunci sukses implementasi praktis terletak pada *bias-preserving gates* (CNOT biasa merusak bias!); dibahas di Subbab 18C.</p>
  <h4>Keterkaitan</h4><p>Menjembatani qubit Cat (Subbab 18A) dengan kode planar (Bab 12). Sumber: Bonilla Ataides et al. (2021), Nature Communications 12, 2172, doi:10.1038/s41467-021-22274-1; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan gerbang Hadamard atau CNOT standar pada qubit bias tinggi masih mempertahankan nilai bias $\eta$.</p>
  </details>
  <details>
  <summary><h3>C. Gerbang Pelestari Bias (Bias-Preserving Gates)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya konversi galat $Z$ menjadi $X$ selama pelaksanaan gerbang CNOT biasa serta solusi implementasi berbasis Cat qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa tak ada gerbang CNOT pelestari bias untuk qubit dua tingkat murni tanpa ruang tambahan.</p>
  <h4>Poin bahasan</h4><p>Teorema larangan pada qubit 2-level; gerbang CNOT pelestari bias pada ruang fase osilator; rotasi terlarang di ruang Bloch.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada qubit 2-level murni, lintasan rotasi $R_x(\theta)$ menukar $Z$ ke $Y$ dan $X$, menghancurkan bias $\eta$ dalam satu langkah gerbang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Cat qubit, eksekusi CNOT secara adiabatik mengitari ruang fase koheren menjaga penghalang energi sehingga galat $Z$ tetap berjenis $Z$ dan tidak bocor menjadi galat $X$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung dampak kebocoran bias jika satu CNOT mengonversi $1\%$ dari galat $Z$ menjadi galat $X$: bias efektif jatuh maksimal menjadi $\eta_{\mathrm{eff}} \le 100$ meskipun qubit diam memiliki $\eta = 10^6$! Latihan: identifikasi alasan mengapa pasangan Cat qubit + kode repetisi luar mampu menghasilkan ambang sangat tinggi hanya bila CNOT melestarikan bias.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum prinsip operasional tingkat gerbang; dinamika master equation Lindblad berada di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat fisik bagi klaim efisiensi kode XZZX dan Cat-Repetition. Sumber: Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai bias $\eta$ qubit diam (idle) dalam perhitungan ambang sirkuit tanpa menguji apakah CNOT merusak bias tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Qubit Konversi Penghapusan (Erasure-Conversion Qubits)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan deteksi kebocoran fisika dengan keunggulan jarak kode $d-1$ terhadap penghapusan yang diturunkan di Subbab 7D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arsitektur *dual-rail* (superkonduktor/foton) dan atom netral metastabil yang mengubah kesalahan fisik dominan menjadi penghapusan berlokasi jelas.</p>
  <h4>Poin bahasan</h4><p>Fraksi penghapusan $f_e$; kode *dual-rail* $\{|01\rangle, |10\rangle\}$; ambang kode permukaan erasure ($\sim 4\text{--}5\%$ di model sirkuit).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $f_e = 90\%$ dari seluruh galat dapat diidentifikasi lokasinya sebagai penghapusan, laju galat logis merosot tajam dibanding model Pauli buta pada laju fisik total yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan *erasure check* singkat sesudah gerbang dua qubit; tandai hasil positif sebagai simpul penghapusan ke dekoder MWPM/Union-Find yang langsung mengubah bobot tepi tersebut menjadi nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model *erasure* murni di kode permukaan, ambang kapasitas naik dari $\sim 10{,}3\%$ menjadi tepat $50\%$ (berkat dualitas ikatan *bond percolation* pada kisi kotak)! Latihan: hitung perbandingan eksponen supresi $\varepsilon_L \propto p^{(d+1)/2}$ (Pauli) vs $\varepsilon_L \propto p^d$ (erasure murni) pada $p=0{,}01, d=7$.</p>
  <h4>Batas Cakupan</h4><p>Biaya waktu pemeriksaan penghapusan dan galat palsu detektor harus ikut dimasukkan dalam anggaran sirkuit.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan konsep teoretis erasure dari Bab 7 ke perangkat keras kontemporer. Sumber: Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan deteksi penghapusan tidak pernah menimbulkan kesalahan *false-negative* atau memperlambat waktu siklus.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Arsitektur Hibrida Bosonik-Topologi</h3></summary>
  <p><strong>Catatan:</strong> Menilai posisi strategis pendekatan bosonik dan erasure dibanding kode permukaan transmon standar untuk skala jangka menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan kualitatif-kuantitatif tiga sumbu: kematangan eksperimental, penghematan jumlah komponen fisik, dan kompleksitas kontrol.</p>
  <h4>Poin bahasan</h4><p>Trade-off jumlah mode vs kompleksitas pulsa; metrik total sumber daya fisik (bukan hanya jumlah chip).</p>
  <h4>Definisi &amp; notasi</h4><p>Target perbandingan: kode permukaan transmon standar ($d \approx 17\text{--}27$), Cat + repetisi luar (membutuhkan stabilisasi 2-foton), dan dual-rail/atom netral (membutuhkan pemeriksaan erasure).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai setiap kandidat dengan mempertimbangkan tidak hanya jumlah qubit, tetapi juga saluran kontrol gelombang mikro/laser, daya pendinginan, dan waktu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan sumber daya untuk satu memori logis berfidelitas $\varepsilon_L \approx 10^{-6}$ per siklus: kode permukaan transmon jarak $d=27$ membutuhkan $2(27)^2 - 1 = 1{.}457$ qubit fisik (data + ancilla), sedangkan ilustrasi arsitektur Cat-Repetition dengan supresi bit-flip internal ($|\alpha|^2=8$, $\Gamma_X \sim 10^{-7}$) hanya memerlukan satu rantai repetisi 1D fase berjarak $d_Z \approx 11$ ($\sim 21$ mode/ancilla linier), dengan syarat gerbang CNOT melestarikan bias. Latihan: identifikasi hambatan rekayasa terbesar yang masih tersisa pada masing-masing ketiga pendekatan.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi berfokus pada sudut pandang QEC; proyeksi komersial industri tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan mengantar sintesis akhir estimasi sumber daya FTQC skala penuh di Bab 19. Sumber: Gottesman (1997), doi:10.48550/arXiv.quant-ph/9705052; Fowler et al. (2012), doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), doi:10.1038/s41586-024-08449-y.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan jumlah *bosonic modes* langsung dengan jumlah qubit transmon tanpa memperhitungkan kerumitan resonator dan pompa parametriknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Estimasi Sumber Daya dan Peta Jalan Komputasi Toleran Galat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep buku—kode, jarak, pabrik keadaan sihir, dan latensi dekoder—untuk menghitung ukuran nyata komputer kuantum yang sanggup menjalankan aplikasi berguna.</p>
  <details>
  <summary><h3>A. Arsitektur Tumpukan Penuh Komputer Kuantum Toleran Galat</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima lapis integrasi dari qubit fisik, ekstraksi sindrom, dekoding klasik waktu-nyata, pabrik keadaan sihir, hingga kompiler algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan antarmuka dan hambatan kecepatan utama (*bottleneck*) di setiap perbatasan lapis arsitektur.</p>
  <h4>Poin bahasan</h4><p>Volume ruang-waktu ($V_{\mathrm{st}} = Q_{\mathrm{log}} \times T_{\mathrm{depth}}$); throughput keadaan sihir; anggaran galat gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Total peluang kegagalan algoritma: $P_{\mathrm{fail,total}} \le P_{\mathrm{Clifford}} + P_{T} + P_{\mathrm{synth}} \le \epsilon_{\mathrm{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi anggaran galat total (mis. $\epsilon_{\mathrm{target}} = 0{,}01$) secara optimal antara memori/Clifford, distilasi keadaan sihir, dan aproksimasi rotasi agar total volume ruang-waktu minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah algoritma membutuhkan $10^9$ gerbang $T$ dan $10^{10}$ siklus Clifford, maka tiap gerbang $T$ harus memiliki galat $< 10^{-11}/3$ dan tiap operasi logis Clifford $< 10^{-12}/3$. Latihan: identifikasi lapisan mana yang paling sensitif saat laju galat fisik turun dari $10^{-3}$ ke $10^{-4}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi estimasi FTQC; rincian algoritma Shor dan Grover dibahas khusus di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan semua komponen dari Bab 8 hingga Bab 18. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Bravyi et al. (2024), Nature 627, doi:10.1038/s41586-024-07107-7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah qubit fisik dengan hanya mengalikan jumlah qubit algoritma tanpa menyertakan ancilla routing *lattice surgery* dan pabrik distilasi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Ruang-Waktu Algoritma Shor RSA-2048</h3></summary>
  <p><strong>Catatan:</strong> Menghitung orde besaran nyata sumber daya qubit fisik dan waktu jalan untuk memfaktorkan kunci RSA-2048 pada kode permukaan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jumlah gerbang Toffoli, jarak kode $d$, laju fisik $p = 10^{-3}$ vs $10^{-4}$, dan waktu siklus $1\,\mu\text{s}$.</p>
  <h4>Poin bahasan</h4><p>Kunci RSA-2048; jumlah Toffoli $\sim 10^9\text{--}10^{10}$; jumlah qubit logis komputasi $\sim 4{.}000\text{--}6{.}000$; estimasi qubit fisik orde jutaan (Fowler dkk., 2012; pembaruan mutakhir jauh lebih rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai acuan dasar dari Fowler et al. (2012): dengan $p \approx 0{,}1 \cdot p_{\mathrm{th}}$ ($\sim 10^{-3}$) dan jarak tinggi, kebutuhan per qubit logis mencapai ribuan qubit fisik (~3.600 termasuk data+ancilla+overhead), sehingga $2N \approx 4000$ qubit logis memakan orde jutaan qubit fisik dan waktu jam–hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti lima langkah estimasi: (1) tetapkan jumlah qubit logis dan Toffoli; (2) pilih target $\epsilon_{\mathrm{total}}$; (3) tentukan jarak kode $d$ dari rumus $\varepsilon_L \propto (p/p_{\mathrm{th}})^{(d+1)/2}$; (4) tambahkan ruang *routing* dan pabrik Toffoli; (5) hitung waktu dari kedalaman siklus $\times d \times \tau_{\mathrm{cyc}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan efek dramatis penurunan $p$: apabila $p$ diperbaiki dari $10^{-3}$ ke $10^{-4}$ ($\Lambda$ meningkat sekitar $10\times$!), jarak kode $d$ yang dibutuhkan turun drastis dari $\sim 27$ ke $\sim 11$ sehingga kebutuhan qubit fisik ($2d^2$) menyusut lebih dari $6\times$! Latihan: hitung pengurangan waktu eksekusi akibat penurunan jarak $d$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Angka adalah orde besaran arsitektural acuan Fowler (2012) & tren terkini; optimasi khusus *magic state cultivation* dapat memangkas angka lagi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung teori QEC di buku ini dengan aplikasi kriptografi Buku 10. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Bravyi et al. (2024), Nature 627, doi:10.1038/s41586-024-07107-7.</p>
  <h4>Kesalahan umum</h4><p>Mengutip satu angka tunggal (mis. '20 juta qubit') tanpa menyebutkan asumsi $p$, $\tau_{\mathrm{cyc}}$, kode, dan waktu eksekusi target.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Ruang vs Waktu pada Pabrik Keadaan Sihir</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana jumlah pabrik distilasi paralel menentukan apakah sebuah algoritma terbatas oleh ruang (qubit) atau waktu (siklus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan produksi Toffoli per detik dibandingkan kecepatan konsumsi sirkuit utama.</p>
  <h4>Poin bahasan</h4><p>Laju produksi pabrik $r_T$; jejak ruang pabrik $Q_{\mathrm{factory}}$; optimasi *Litinski game of surface codes*.</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu eksekusi dibatasi bawah oleh $\max(T_{\mathrm{depth,circuit}}, N_T / r_T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tata letak *fast* (banyak pabrik paralel, lebih banyak qubit, cepat) atau *compact* (satu pabrik serial, sangat hemat qubit, lebih lambat) sesuai batas chip fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika algoritma butuh $10^9$ gerbang $T$ dan 1 pabrik menghasilkan 1 keadaan bersih tiap $100\,\mu\text{s}$ ($r_T = 10^4/\text{s}$), 1 pabrik butuh $10^5$ detik ($\approx 28$ jam); menambah 10 pabrik paralel memangkas waktu menjadi $< 3$ jam. Latihan: evaluasi kapan menambah pabrik tidak lagi mempercepat algoritma.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas protokol *cultivation* eksperimental penuh yang berkembang sesudah 2024.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara konkret konsekuensi praktis Bab 10. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Bravyi et al. (2024), Nature 627, doi:10.1038/s41586-024-07107-7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas chip yang dimakan oleh pabrik distilasi (pada algoritma padat $T$, pabrik bisa memakan $>50\%$ total chip!).</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Sumber Daya untuk Simulasi Kimia Kuantum (FeMoco)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metodologi yang sama pada masalah ilmiah berdampak tinggi (katalis fiksasi nitrogen FeMoco) untuk melihat perbandingannya dengan kriptografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah qubit logis yang lebih kecil (~100–2000) dengan kebutuhan gerbang $T$ sangat tinggi pada simulasi Hamiltonian molekul.</p>
  <h4>Poin bahasan</h4><p>Molekul FeMoco; estimasi energi ground-state dengan presisi kimia ($1{,}6\,\text{mHa}$); kuantifikasi gerbang Toffoli.</p>
  <h4>Definisi &amp; notasi</h4><p>Target presisi kimia menuntut $\epsilon_{\mathrm{alg}} \approx 1{,}6\times 10^{-3}$ Hartree; kompresi Hamiltonian (*tensor hypercontraction*) berperan menekan jumlah Toffoli beberapa orde besaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil ruang-waktu kimia kuantum terhadap Shor: kimia cenderung membutuhkan lebih sedikit qubit logis namun kedalaman $T$ sangat padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi perbandingan orde besaran sumber daya FeMoco versus RSA-2048: apabila estimasi simulasi FeMoco menuntut $\sim 2{.}000$ qubit logis dengan $\sim 10^{10}$ gerbang Toffoli dan laju produksi pabrik mencapai $10^5$ Toffoli/detik, maka waktu eksekusi dibatasi bawah oleh $\sim 10^{10}/10^5 = 10^5\,\text{s}$ ($\approx 28\,\text{jam}$), menunjukkan dominasi biaya kedalaman $T$. Latihan: buat daftar 3 perbedaan utama profil QEC antara Shor dan simulasi kimia.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma kimia kuantum (*quantum phase estimation*) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keluasan dampak koreksi kesalahan di luar kriptografi. Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Bravyi et al. (2024), Nature 627, doi:10.1038/s41586-024-07107-7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan masalah dengan jumlah qubit logis kecil otomatis mudah dijalankan tanpa mengecek kedalaman gerbang $T$-nya.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Prinsip Desain dan Daftar Periksa Praktis QEC</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip inti lintas seluruh buku ke dalam panduan evaluasi bagi peneliti atau insinyur yang merancang sistem terkode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan daftar periksa 7 poin untuk mengaudit klaim QEC apa pun secara kritis dan berbasis data.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 7 poin: (1) definisi $[[n,k,d]]$, (2) model derau & arti $p$, (3) ambang vs laju operasi, (4) $\Lambda$ empiris & lantai galat, (5) biaya ekstraksi sindrom, (6) latensi dekoder, (7) dukungan gerbang universal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keberhasilan menyeluruh: $p < p_{\mathrm{th}}$ yang menghasilkan $\Lambda \ge 2$ stabil tanpa lantai galat radiasi, dipadukan dekoder real-time tanpa *backlog*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ketujuh poin audit setiap kali membaca makalah QEC baru agar dapat membedakan terobosan nyata dari klaim pemasaran berbasis *post-selection* atau simulasi kapasitas ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan daftar periksa 7 poin untuk mengevaluasi makalah Google Quantum AI (2025) versus makalah IBM qLDPC (2024): satu unggul di demonstrasi eksperimental memori di bawah ambang waktu-nyata, yang lain unggul di desain penghematan laju kode teoritis/simulasi. Latihan: tulis ringkasan 1 paragraf perbandingan kesiapan teknologi keduanya.</p>
  <h4>Batas Cakupan</h4><p>Merupakan sintesis akhir buku; tidak menambah teorema teknis baru.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Blueprint Buku 11 sekaligus menjadi jembatan konseptual ke Buku 12 (Kriptografi Kuantum), Buku 14 (Hardware), dan Buku 15 (Dekoreherensi). Sumber: Fowler et al. (2012), Phys. Rev. A 86, 032324, doi:10.1103/PhysRevA.86.032324; Google Quantum AI (2025), Nature 638(8052), 920–926, doi:10.1038/s41586-024-08449-y; Bravyi et al. (2024), Nature 627, doi:10.1038/s41586-024-07107-7.</p>
  <h4>Kesalahan umum</h4><p>Menilai kemajuan bidang koreksi kesalahan kuantum hanya dari satu angka (mis. jumlah qubit fisik mentah) tanpa melihat jarak efektif dan laju galat logis.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Aliferis, P., Gottesman, D., &amp; Preskill, J. (2006). Quantum accuracy threshold for concatenated distance-3 codes. <em>Quantum Information &amp; Computation</em>, 6(2), 97–165. https://doi.org/10.48550/arXiv.quant-ph/0504218</li>
  <li>Bravyi, S., Cross, A. W., Gambetta, J. M., Maslov, D., Rall, P., &amp; Yoder, T. J. (2024). High-threshold and low-overhead fault-tolerant quantum memory. <em>Nature</em>, 627, 778–782. https://doi.org/10.1038/s41586-024-07107-7</li>
  <li>Calderbank, A. R., &amp; Shor, P. W. (1996). Good quantum error-correcting codes exist. <em>Physical Review A</em>, 54(2), 1098–1105. https://doi.org/10.1103/PhysRevA.54.1098</li>
  <li>Eberhardt, J. N., et al. (2025). Planar Quantum Low-Density Parity-Check Codes with Open Boundaries. <em>PRX Quantum</em>, 6, 040330. https://doi.org/10.1103/qv65-vmzr</li>
  <li>Fowler, A. G., Mariantoni, M., Martinis, J. M., &amp; Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. <em>Physical Review A</em>, 86(3), 032324. https://doi.org/10.1103/PhysRevA.86.032324</li>
  <li>Google Quantum AI &amp; Collaborators (Acharya, R., et al.). (2025). Quantum error correction below the surface code threshold. <em>Nature</em>, 638(8052), 920–926. https://doi.org/10.1038/s41586-024-08449-y</li>
  <li>Gottesman, D. (1997). <em>Stabilizer Codes and Quantum Error Correction</em> (Disertasi Ph.D., California Institute of Technology). https://doi.org/10.48550/arXiv.quant-ph/9705052</li>
  <li>Kitaev, A. Yu. (2003). Fault-tolerant quantum computation by anyons. <em>Annals of Physics</em>, 303(1), 2–30. https://doi.org/10.1016/S0003-4916(02)00018-0</li>
  <li>Knill, E., &amp; Laflamme, R. (1997). Theory of quantum error-correcting codes. <em>Physical Review A</em>, 55(2), 900–911. https://arxiv.org/abs/quant-ph/9604034</li>
  <li>Nielsen, M. A., &amp; Chuang, I. L. (2010). <em>Quantum Computation and Quantum Information</em> (10th Anniversary Edition). Cambridge University Press. ISBN 9781107002173. https://doi.org/10.1017/CBO9780511976667</li>
  <li>Shor, P. W. (1995). Scheme for reducing decoherence in quantum computer memory. <em>Physical Review A</em>, 52(4), R2493–R2496. https://doi.org/10.1103/PhysRevA.52.R2493</li>
  <li>Steane, A. M. (1996). Error Correcting Codes in Quantum Theory. <em>Physical Review Letters</em>, 77(5), 793–797. https://doi.org/10.1103/PhysRevLett.77.793</li>
  <li>Bonilla Ataides, J. P., Tuckett, D. K., Bartlett, S. D., Flammia, S. T., &amp; Brown, B. J. (2021). The XZZX surface code. <em>Nature Communications</em>, 12, 2172. https://doi.org/10.1038/s41467-021-22274-1</li>
  <li>Bravyi, S., &amp; Kitaev, A. (2005). Universal quantum computation with ideal Clifford gates and noisy ancillas. <em>Physical Review A</em>, 71(2), 022316. https://doi.org/10.1103/PhysRevA.71.022316</li>
  <li>Chao, R., &amp; Reichardt, B. W. (2018). Quantum Error Correction with Only Two Extra Qubits. <em>Physical Review Letters</em>, 121(5), 050502. https://doi.org/10.1103/PhysRevLett.121.050502</li>
  <li>Delfosse, N., &amp; Nickerson, N. H. (2021). Almost-linear time decoding algorithm for topological codes. <em>Quantum</em>, 5, 595. https://doi.org/10.22331/q-2021-12-02-595</li>
  <li>Eastin, B., &amp; Knill, E. (2009). Restrictions on Transversal Encoded Quantum Gate Sets. <em>Physical Review Letters</em>, 102(11), 110502. https://doi.org/10.1103/PhysRevLett.102.110502</li>
  <li>Hastings, M. B., &amp; Haah, J. (2021). Dynamically Generated Logical Qubits. <em>Quantum</em>, 5, 564. https://doi.org/10.22331/q-2021-10-19-564</li>
</ul>
