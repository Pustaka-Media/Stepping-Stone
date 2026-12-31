<h1>Decoherence dan Munculnya Dunia Klasik</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 04. Fisika Kuantum — Rumpun Fondasi dan Interpretasi Kuantum — Buku 04.</p>
<p><strong>Batas Cakupan:</strong> Interaksi sistem–lingkungan; matriks kerapatan tereduksi; pointer states dan einselection; waktu dekoherensi (skala hamburan termal dan posisi); pengurangan koherensi efektif; jembatan kuantum–klasik. TIDAK membahas perhitungan eksplisit persamaan master mekanika kuantum terbuka secara penuh (dibahas di rumpun Metode Hampiran dan Aplikasi Mekanika Kuantum).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (3rd ed.). Cambridge University Press, ISBN <code>978-1-107-18963-8</code>.</li>
  <li><strong>[S2]</strong> Sakurai, J. J., &amp; Napolitano, J. (2020). <em>Modern Quantum Mechanics</em> (3rd ed.). Cambridge University Press, ISBN <code>978-1-108-47322-4</code>.</li>
  <li><strong>[S3]</strong> Nielsen, M. A., &amp; Chuang, I. L. (2010). <em>Quantum Computation and Quantum Information</em> (2nd ed.). Cambridge University Press, ISBN <code>978-1-107-00217-3</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Misteri Batas Kuantum–Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan mengapa prinsip superposisi kuantum yang berlaku sempurna bagi elektron dan foton tunggal tampak lenyap pada benda makroskopik sehari-hari.</p>
  <details>
  <summary><h3>A. Mengapa Kita Tidak Melihat Kucing dalam Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan isolasi sistem mikroskopik dari keterikatan tak terelakkan benda makroskopik terhadap lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif peran foton latar, molekul udara, dan fonon dalam menekan interferensi makroskopik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi koheren vs campuran statistik klasik; skala energi lingkungan $k_B T$ pada 300 K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal ruang: $k_B T\approx 0{,}0259\ \text{eV}$ pada $T=300$ K [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kerapatan tumbukan lingkungan pada atom dalam vakum ultra-tinggi vs butir debu di udara terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah butir debu berdiameter $10\ \mu\text{m}$ di udara 1 atm bertumbukan dengan lebih dari $10^{16}$ molekul nitrogen per detik [S1]. Latihan: mengapa eksperimen interferensi celah ganda elektron memerlukan ruang vakum? (jawaban: agar elektron tidak terbelit dengan molekul udara sebelum mencapai layar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan masalah pengukuran filosofis penuh (interpretasi banyak dunia/Bohm).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh pembahasan Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap superposisi hilang semata-mata karena massa benda besar melanggar persamaan Schrödinger.</p>
  </details>
  <details>
  <summary><h3>B. Interferensi Kuantum vs Campuran Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan suku interferensi silang pada probabilitas deteksi kedua kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $P(x)=|\psi_1+\psi_2|^2$ dibanding $|\psi_1|^2+|\psi_2|^2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Suku interferensi $2\operatorname{Re}(\psi_1^*\psi_2)$; visibilitas frinji $V=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|\psi_1+\psi_2|^2=|\psi_1|^2+|\psi_2|^2+2|\psi_1||\psi_2|\cos\phi$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kontras maksimum saat koherensi penuh ($\cos\phi=\pm 1$) dan saat suku silang teredam menjadi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $|\psi_1|=|\psi_2|=1/\sqrt{2}$, maka puncak konstruktif bernilai $2{,}0$, lembah destruktif $0{,}0$ ($V=1$), sedangkan campuran klasik rata-rata $1{,}0$ ($V=0$) [S1]. Latihan: jika suku silang teredam faktor $e^{-1}\approx 0{,}368$, berapa visibilitas frinji yang tersisa? (jawaban: $V\approx 0{,}368$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dua jalur; generalisasi banyak jalur dirujuk ke Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi matriks kerapatan Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan hilangnya suku interferensi dengan runtuhnya fungsi gelombang tunggal secara fisik.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Terisolasi vs Sistem Kuantum Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membedakan evolusi uniter tertutup $|\psi(t)\rangle=U(t)|\psi(0)\rangle$ dari sistem yang berinteraksi dengan reservoir $E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan Hamiltonian total $H=H_S+H_E+H_{SE}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Subsistem $S$, lingkungan $E$, dan suku interaksi kopling $H_{SE}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H_{\text{tot}}=H_S\otimes I_E + I_S\otimes H_E + H_{SE}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah kopling $H_{SE}$ dapat diabaikan pada skala waktu eksperimen $t_{\text{exp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu koherensi qubit superkonduktor ($\sim 100\ \mu\text{s}$) tetap memenuhi evolusi mendekati uniter untuk gerbang $20$ ns karena $t_{\text{exp}}/T_2=2\times 10^{-4}\ll 1$ [S3]. Latihan: mana yang termasuk sistem terbuka—atom di vakum sempurna atau neuron di otak? (jawaban: neuron di otak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan master Lindblad penuh (milik rumpun Metode Hampiran).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat keterikatan sistem–lingkungan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira evolusi uniter global tidak dapat menghasilkan perilaku non-uniter lokal pada subsistem $S$.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Decoherence dan Disipasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hilangnya informasi fase relatif ($T_2$, dekoherensi) dari hilangnya energi ke lingkungan ($T_1$, relaksasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa waktu dekoherensi $\tau_D$ sering jauh lebih pendek daripada waktu relaksasi $\tau_R$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $\tau_R/\tau_D\sim (x/\lambda_{\text{dB}})^2$ pada partikel makroskopik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\tau_R}{\tau_D}\approx\left(\frac{\Delta x}{\lambda_{\text{th}}}\right)^2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jarak pisah superposisi $\Delta x$ terhadap panjang gelombang termal partikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: butir 1 gram pada $T=300$ K ($\lambda_{\text{th}}\sim 10^{-21}$ m) yang dipisahkan $\Delta x=1$ cm memiliki rasio $\tau_R/\tau_D\sim 10^{38}$—dekoherensi terjadi nyaris seketika sebelum energi berkurang sedikit pun [S3]. Latihan: proses mana yang mengubah populasi diagonal matriks kerapatan—dephasing murni atau disipasi? (jawaban: disipasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan orde magnitudo.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama Bab 5 (waktu dekoherensi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka benda makroskopik terdekoherensi karena mengalami gesekan mekanis yang memperlambat geraknya.</p>
  </details>
  <details>
  <summary><h3>E. Peta Besar Buku dan Batas Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur Bab 2–18 serta menegaskan batas cakupan Buku 04 terhadap rumpun Metode Hampiran dan Buku 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali topik inti Buku 04: matriks kerapatan, keterikatan $S$–$E$, <em>pointer states</em>, waktu dekoherensi, dan jembatan klasik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Daftar bab inti: formalisme $\rho$ (Bab 2–3), model dephasing (Bab 4–6), <em>pointer states</em> &amp; darwinisme kuantum (Bab 7–9), eksperimen &amp; aplikasi (Bab 10–18).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta estafet: Buku 04 (dekoherensi konseptual) $\to$ Buku 05 (eksperimen landmark) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap pembahasan matematis tetap pada tingkat fondasi tanpa turunan persamaan master Lindblad penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung jejak parsial sistem dua-qubit termasuk Buku 04; menurunkan bentuk generator GKSL/Lindblad lengkap milik rumpun Metode Hampiran [S3]. Latihan: apakah eksperimen <em>cavity QED</em> dibahas mendalam di Buku 04? (jawaban: hanya singkat; ulasan utamanya di Buku 05).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas disiplin terjaga ketat.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan navigasi seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembahasan dekoherensi dengan klaim spekulatif kesadaran manusia.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Batas Cakupan dan Kaitan ke Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas yang tajam antara teori dekoherensi konseptual (Buku 04), persamaan master penuh, dan eksperimen landmark (Buku 05).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan pertanyaan mana yang dijawab langsung di Buku 04 dan mana yang dirujuk ke buku tetangga [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Fokus Buku 04: matriks kerapatan, keterikatan sistem–lingkungan, pointer states, waktu dekoherensi, dan jembatan klasik; di luar cakupan: derivasi lengkap persamaan Lindblad.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun Fondasi dan Interpretasi Kuantum: Buku 04 (dekoherensi) $\to$ Buku 05 (eksperimen) $\to$ Buku 06 (gravitasi kuantum) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap contoh perhitungan terhadap ambang kompleksitas dimensi $2\times 2$ dan skala orde magnitudo [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung elemen matriks kerapatan tereduksi qubit termasuk Buku 04, sedangkan menurunkan generator Born–Markov kontinu penuh milik rumpun Metode Hampiran [S3]. Latihan: apakah eksperimen difraksi Davisson–Germer dibahas utama di Buku 04? (jawaban: tidak, dibahas utama di Buku 05).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi eksperimen historis Buku 05 atau kalkulus sistem kuantum terbuka tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.E dan mempertegas peta estafet menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan turunan matematis panjang persamaan master non-Markovian ke dalam buku pengantar fondasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Matriks Kerapatan dan Koherensi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bahasa matematis wajib untuk mendeskripsikan keadaan murni, keadaan campuran, dan hilangnya koherensi.</p>
  <details>
  <summary><h3>A. Definisi Operator Kerapatan untuk Keadaan Murni</h3></summary>
  <p><strong>Catatan:</strong> Menulis $\rho=|\psi\rangle\langle\psi|$ untuk superposisi dua keadaan basis $|0\rangle$ dan $|1\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat Hermitian, positif semidefinit, dan $\operatorname{Tr}(\rho)=1$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Elemen diagonal (populasi $\rho_{00},\rho_{11}$) dan elemen luar-diagonal (koherensi $\rho_{01},\rho_{10}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho=|\psi\rangle\langle\psi|=\begin{pmatrix}|\alpha|^2 & \alpha\beta^* \\ \alpha^*\beta & |\beta|^2\end{pmatrix}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perkalian luar kolom dan baris vektor keadaan untuk menyusun matriks $2\times 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $|+\rangle=(|0\rangle+|1\rangle)/\sqrt{2}$, diperoleh $\rho=\begin{pmatrix}1/2 & 1/2 \\ 1/2 & 1/2\end{pmatrix}$ dengan $\operatorname{Tr}(\rho)=1$ [S2]. Latihan: berapa elemen luar-diagonal untuk keadaan $|0\rangle$? (jawaban: nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dimensi berhingga ($2\times 2$) untuk contoh eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Alat utama Bab 3–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elemen luar-diagonal selalu berupa bilangan real.</p>
  </details>
  <details>
  <summary><h3>B. Keadaan Campuran dan Kemurnian $\operatorname{Tr}(\rho^2)$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keadaan murni ($\operatorname{Tr}(\rho^2)=1$) dari campuran ($\operatorname{Tr}(\rho^2)<1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kemurnian dan menguji apakah matriks mewakili campuran klasik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Batas kemurnian dimensi $d$: $1/d\le\operatorname{Tr}(\rho^2)\le 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gamma=\operatorname{Tr}(\rho^2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan matriks $\rho$, jumlahkan elemen diagonal utamanya, lalu bandingkan dengan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: campuran maksimal $\rho=I/2=\operatorname{diag}(1/2,1/2)$ memiliki $\operatorname{Tr}(\rho^2)=1/4+1/4=1/2<1$ [S3]. Latihan: hitung kemurnian bila elemen koherensi $|+\rangle$ teredam menjadi $0{,}25$ (jawaban: $0{,}5^2+0{,}5^2+0{,}25^2+0{,}25^2=0{,}625$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kemurnian saja tidak menentukan entropi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Indikator langsung hilangnya koherensi di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan matriks dengan diagonal $(1/2,1/2)$ pasti campuran tanpa mengecek elemen luar-diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Ekspektasi Observabel dengan Aturan Jejak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata pengukuran observabel $A$ menggunakan $\langle A\rangle=\operatorname{Tr}(\rho A)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi $\langle\sigma_x\rangle$ untuk $|+\rangle$ vs campuran maksimal $I/2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Matriks Pauli $\sigma_x,\sigma_y,\sigma_z$; ketergantungan $\langle\sigma_x\rangle$ pada elemen luar-diagonal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\langle A\rangle=\operatorname{Tr}(\rho A)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan matriks $\rho$ dan $A$, lalu ambil jumlah diagonalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\rho=\begin{pmatrix}1/2 & c \\ c^* & 1/2\end{pmatrix}$, didapat $\langle\sigma_x\rangle=2\operatorname{Re}(c)$ dan $\langle\sigma_z\rangle=0$ [S2]. Latihan: bila $c=0$ (dekoherensi total), berapa $\langle\sigma_x\rangle$? (jawaban: tepat nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada observabel Hermitian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan hilangnya interferensi terukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka dekoherensi di basis $z$ mengubah hasil pengukuran $\langle\sigma_z\rangle$.</p>
  </details>
  <details>
  <summary><h3>D. Bola Bloch dan Penyusutan Vektor Bloch</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan dekoherensi sebagai memendeknya vektor Bloch $\mathbf{r}$ masuk ke bagian dalam bola satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah $\rho=\frac{1}{2}(I+\mathbf{r}\cdot\boldsymbol{\sigma})$ menjadi komponen $(r_x,r_y,r_z)$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Permukaan bola ($|\mathbf{r}|=1$) = murni; pusat bola ($\mathbf{r}=0$) = campuran maksimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho=\frac{1}{2}\begin{pmatrix}1+r_z & r_x-ir_y \\ r_x+ir_y & 1-r_z\end{pmatrix}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati gerak ujung vektor saat $r_x,r_y$ meluruh eksponensial $e^{-t/T_2}$ sementara $r_z$ tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: qubit dimulai di $|+\rangle$ ($\mathbf{r}=(1,0,0)$); setelah $t=T_2$, vektor menyusut ke $(e^{-1},0,0)$ dengan kemurnian $\frac{1}{2}(1+e^{-2})\approx 0{,}568$ [S3]. Latihan: berapa panjang $|\mathbf{r}|$ saat kemurnian $=0{,}75$? (jawaban: $\sqrt{0{,}5}\approx 0{,}707$).</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi Bloch persis hanya untuk sistem dua-tingkat (qubit).</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah intuisi <em>phase damping</em> Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik di dalam bola Bloch adalah keadaan murni beramplitudo kecil.</p>
  </details>
  <details>
  <summary><h3>E. Entropi von Neumann sebagai Ukuran Ketidaktahuan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur derajat ketercampuran sistem dari nilai eigen matriks kerapatan $\lambda_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $S(\rho)=-\sum_i\lambda_i\log_2\lambda_i$ (dalam bit) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan murni $S=0$; campuran maksimal qubit $S=1$ bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S(\rho)=-\operatorname{Tr}(\rho\log_2\rho)=-\sum_i\lambda_i\log_2\lambda_i$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagonalisasi matriks $\rho$, cari nilai eigen $\lambda_i$, lalu terapkan rumus Shannon pada $\{\lambda_i\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika nilai eigen $\rho$ adalah $0{,}5$ dan $0{,}5$, maka $S(\rho)=-(0{,}5(-1)+0{,}5(-1))=1{,}0$ bit [S3]. Latihan: hitung $S(\rho)$ untuk $\lambda_1=1, \lambda_2=0$ (jawaban: $0$ bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan konversi logaritma natural vs basis 2 (sebutkan selalu satuan nat atau bit).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada analisis keterikatan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung entropi langsung dari elemen diagonal tanpa mendiagonalisasi $\rho$ terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Keterikatan Sistem–Lingkungan dan Jejak Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana keterikatan uniter antara sistem $S$ dan lingkungan $E$ melahirkan matriks kerapatan campuran pada $S$.</p>
  <details>
  <summary><h3>A. Keadaan Gabungan Terkorelasi (Von Neumann Measurement)</h3></summary>
  <p><strong>Catatan:</strong> Menulis skema pra-pengukuran di mana keadaan sistem $|0\rangle,|1\rangle$ berinteraksi dengan dua keadaan ortogonal lingkungan $|E_0\rangle,|E_1\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan hasil akhir menjadi keadaan terbelit $|\Psi_{SE}\rangle=\alpha|0\rangle|E_0\rangle+\beta|1\rangle|E_1\rangle$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi sistem–lingkungan; tumpang tindih lingkungan $\langle E_0|E_1\rangle$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$(\alpha|0\rangle+\beta|1\rangle)|E_{\text{awal}}\rangle\xrightarrow{U_{SE}}\alpha|0\rangle|E_0\rangle+\beta|1\rangle|E_1\rangle$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa evolusi global tetap murni dan reversibel, namun informasi fase berpindah ke korelasi $S$–$E$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu foton terpantul dari objek di posisi $x_0$ menghasilkan $|E_0\rangle$ dan di $x_1$ menghasilkan $|E_1\rangle$ yang ortogonal, sistem dan foton langsung terbelit [S3]. Latihan: apakah keadaan total $|\Psi_{SE}\rangle$ masih memiliki $S(\rho_{SE})=0$? (jawaban: ya, karena evolusi global uniter).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dua cabang sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah inti penurunan jejak parsial Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dekoherensi menghancurkan informasi di alam semesta (sebenarnya hanya terdelokalisasi ke $E$).</p>
  </details>
  <details>
  <summary><h3>B. Operasi Jejak Parsial (Partial Trace)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $\rho_S=\operatorname{Tr}_E(|\Psi_{SE}\rangle\langle\Psi_{SE}|)$ ketika pengamat hanya dapat mengakses sistem $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung elemen matriks kerapatan tereduksi sebagai fungsi $\langle E_1|E_0\rangle$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor dekoherensi $r(t)=\langle E_1(t)|E_0(t)\rangle$ dengan $0\le|r|\le 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_S=\begin{pmatrix}|\alpha|^2 & \alpha\beta^*\langle E_1|E_0\rangle \\ \alpha^*\beta\langle E_0|E_1\rangle & |\beta|^2\end{pmatrix}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil jejak atas basis ortonormal lingkungan $\{|e_k\rangle\}$ dan sederhanakan memakai $\sum_k\langle E_j|e_k\rangle\langle e_k|E_i\rangle=\langle E_j|E_i\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $\langle E_1|E_0\rangle=0$ (lingkungan dapat membedakan $|0\rangle$ dan $|1\rangle$ sempurna), $\rho_S=\operatorname{diag}(|\alpha|^2,|\beta|^2)$ tanpa koherensi sama sekali [S3]. Latihan: bila $\langle E_1|E_0\rangle=1$ (lingkungan tak berubah), bagaimana $\rho_S$? (jawaban: kembali murni $|\psi\rangle\langle\psi|$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian ketunggalan <em>no-signaling</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Inti mekanisme dekoherensi seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\operatorname{Tr}_E$ dengan membuang suku lingkungan tanpa mengalikan hasil kali dalam $\langle E_1|E_0\rangle$.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Produk Banyak Derajat Kebebasan Menekan Koherensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika $N$ partikel lingkungan berinteraksi independen, faktor koherensi berlipat menjadi $\prod_{k=1}^N\langle E_{1,k}|E_{0,k}\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluruhan eksponensial saat $N$ membesar [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Bila setiap partikel memberi tumpang tindih $|\langle E_{1,k}|E_{0,k}\rangle|=\eta<1$, maka $|r|=\eta^N$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|r(N)|=\eta^N=e^{-N|\ln\eta|}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai $\eta$ mendekati 1 dan jumlah partikel $N$ yang besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun satu molekul udara saja nyaris tak membedakan posisi ($\eta=0{,}99$), setelah $N=1000$ tumbukan, faktor koherensi jatuh menjadi $0{,}99^{1000}\approx 4{,}3\times 10^{-5}$ [S3]. Latihan: berapa $N$ tumbukan bila $\eta=0{,}90$ agar $|r|<0{,}01$? (jawaban: $N>44$ tumbukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan partikel lingkungan saling independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan cepatnya waktu dekoherensi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu partikel lingkungan harus membawa informasi sempurna agar dekoherensi terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Campuran Semu (Improper Mixture) vs Campuran Sejati</h3></summary>
  <p><strong>Catatan:</strong> Membedakan campuran statistik akibat ketidaktahuan klasik dari matriks kerapatan tereduksi akibat keterikatan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa secara lokal di $S$ keduanya tidak terbedakan oleh observabel apa pun [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $\operatorname{Tr}_S(\rho_S A_S)=\operatorname{Tr}_{SE}(\rho_{SE}(A_S\otimes I_E))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara lokal: $\rho_S^{\text{improper}}=\rho_S^{\text{proper}}=\operatorname{diag}(|\alpha|^2,|\beta|^2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan contoh keadaan Bell $|\Phi^+\rangle$ vs lemparan koin klasik 50:50 untuk memeriksa korelasi lokal vs global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil pengukuran pada satu qubit dari pasangan Bell $|\Phi^+\rangle$ tampak identik dengan koin klasik acak 50:50 ($\rho_A=I/2$), meski korelasi penuh masih tersimpan bersama qubit pasangan [S3]. Latihan: pengukuran jenis apa yang dapat membedakan campuran semu dari sejati? (jawaban: pengukuran korelasi bersama antara $S$ dan $E$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsekuensi operasional; implikasi metafisik diulas ringkas di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas apa yang diselesaikan dan tidak diselesaikan oleh dekoherensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim dekoherensi saja sudah membuktikan mekanisme <em>collapse</em> tunggal secara eksak.</p>
  </details>
  <details>
  <summary><h3>E. Kemungkinan Rekoherensi dan Skala Waktu Poincaré</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa secara teoretis $r(t)$ dapat kembali bernilai 1 bila lingkungan berukuran sangat kecil ($N$ sedikit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan osilasi <em>revival</em> pada $N=2$ vs waktu tunggu astronomis pada $N\sim 10^{23}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Irreversibilitas efektif (<em>FAPP — For All Practical Purposes</em>) akibat ukuran ruang Hilbert lingkungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu rekurensi meningkat eksponensial terhadap ukuran lingkungan $N$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara kualitatif bahwa mengembalikan fase $10^{23}$ foton menyebar jauh ke angkasa secara praktis mustahil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu qubit yang berkopling ke tepat 1 qubit lingkungan menunjukkan revivals penuh tiap periode $\pi/g$, sedangkan kopling ke udara terbuka tidak pernah kembali dalam umur alam semesta [S3]. Latihan: mengapa eksperimen <em>quantum eraser</em> dapat memulihkan interferensi? (jawaban: karena lingkungan hanya berisi 1 derajat kebebasan terkendali yang diukur ulang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan batas eksak teorema rekurensi Poincaré klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab salah satu kritik utama terhadap teori dekoherensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dekoherensi selalu mustahil dibalik bahkan pada lingkungan 1 qubit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Model-Model Dasar Decoherence</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas model konseptual sederhana yang dapat dihitung dengan tangan untuk melihat bentuk peluruhan koherensi.</p>
  <details>
  <summary><h3>A. Model Dephasing Murni (Phase Damping)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan peta operator Kraus untuk kanal kehilangan fase tanpa mengubah populasi diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa $\rho_{01}\to\sqrt{1-p}\,\rho_{01}$ setelah satu langkah interaksi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Probabilitas hamburan fase $p$; operator Kraus $E_0,E_1,E_2$ dengan $\sum E_k^\dagger E_k=I$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho\mapsto\begin{pmatrix}\rho_{00} & \sqrt{1-p}\,\rho_{01} \\ \sqrt{1-p}\,\rho_{10} & \rho_{11}\end{pmatrix}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $1-p=e^{-\gamma t}$ untuk menghubungkan model langkah diskrit dengan peluruhan waktu kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dalam satu siklus probabilitas $p=0{,}10$, setelah 10 siklus faktor koherensi tersisa $(0{,}90)^5\approx 0{,}590$ [S3]. Latihan: apakah populasi $\rho_{00}$ dan $\rho_{11}$ berubah akibat kanal <em>phase damping</em>? (jawaban: tidak, tetap konstan).</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk kontinu penuh diselesaikan di rumpun Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Model dasar qubit Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\sqrt{1-p}$ menjadi $1-p$ pada definisi standar <em>phase damping</em>.</p>
  </details>
  <details>
  <summary><h3>B. Model Tumbukan Partikel Udara (Joos–Zeh)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan koherensi spasial $\rho(x,x')\to\rho(x,x')e^{-\Lambda(x-x')^2 t}$ akibat hamburan partikel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konstanta peluruhan posisi $\Lambda$ secara orde magnitudo [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jarak pisah $\Delta x=|x-x'|$; panjang gelombang de Broglie partikel lingkungan $\lambda_{\text{dB}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho(x,x',t)=\rho(x,x',0)\exp\left(-\Lambda(x-x')^2 t\right)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan ketergantungan kuadratik pada jarak pisah $\Delta x$—superposisi lebih lebar terdekoherensi jauh lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jarak pisah $\Delta x$ digandakan dari 1 nm menjadi 2 nm, laju dekoherensi $\Lambda(\Delta x)^2$ meningkat $4\times$ lebih cepat [S3]. Latihan: jika $\Lambda=10^{10}\ \text{m}^{-2}\text{s}^{-1}$ dan $\Delta x=1\ \mu\text{m}$, berapa waktu dekoherensi $\tau_D=(\Lambda\Delta x^2)^{-1}$? (jawaban: $100$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada limit hamburan jarak pendek ($\Delta x\ll\lambda_{\text{dB}}$); limit saturasi saat $\Delta x\gg\lambda_{\text{dB}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar tabel waktu dekoherensi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan skala $(x-x')^2$ terus tanpa batas saat $\Delta x$ jauh melebihi panjang gelombang partikel penghambur.</p>
  </details>
  <details>
  <summary><h3>C. Model Spin-Bath (Lingkungan Spin Inti)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dekoherensi qubit elektron akibat interaksi hiperhalus acak dengan ribuan spin inti di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan peluruhan Gaussian $e^{-(t/T_2^*)^2}$ (statis) vs eksponensial $e^{-t/T_2}$ (dinamis) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi medan Overhauser acak; fluktuasi lambat vs cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{01}(t)=\rho_{01}(0)\exp\left(-(t/T_2^*)^2\right)$ (mandi spin kuasi-statis) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah profil peluruhan awal berbentuk parabolik (Gaussian) atau linear (eksponensial).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik kuantum GaAs, ribuan spin inti menghasilkan medan acak yang memicu $T_2^*\sim 10$ ns, namun pulsa <em>spin echo</em> memperpanjangnya ribuan kali lipat [S3]. Latihan: mengapa pulsa <em>echo</em> efektif pada <em>spin bath</em> lambat? (jawaban: karena membalik evolusi fase dari medan acak statis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan diagram Feynman atau ekspansi klaster korelasi.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk qubit zat padat Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua lingkungan selalu memberikan peluruhan eksponensial Markovian.</p>
  </details>
  <details>
  <summary><h3>D. Model Radiasi Foton Termal (Benda Hitam)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh hamburan foton inframerah termal 300 K terhadap superposisi posisi partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa benda panas memancarkan foton termal yang mendekoherensi dirinya sendiri [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Panjang gelombang termal foton $\lambda_{\text{th}}=hc/(k_B T)\approx 48\ \mu\text{m}$ di 300 K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang puncak foton (Wien): $\lambda_{\text{puncak}}\approx\frac{2{,}9\times 10^{-3}\text{ m}\cdot\text{K}}{T}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ukuran superposisi $\Delta x$ terhadap panjang gelombang termal foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T=300$ K, foton termal memuncak di $\lambda\approx 9{,}7\ \mu\text{m}$; molekul fulerena $C_{60}$ yang dipanaskan di atas $1000$ K mulai memancarkan foton sendiri yang menghapus pola interferensinya [S3]. Latihan: berapa $\lambda_{\text{puncak}}$ pada suhu latar kosmik CMB $2{,}7$ K? (jawaban: $\approx 1{,}07$ mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya skala kualitatif dan estimasi orde.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke eksperimen fulerena Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menempatkan benda makroskopik panas di vakum sempurna sudah mencegah dekoherensi.</p>
  </details>
  <details>
  <summary><h3>E. Limit Markovian vs Non-Markovian Secara Intuitif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lingkungan tanpa memori (informasi langsung hilang) dari lingkungan bermemori (arus balik informasi sementara).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menenali tanda non-Markovian dari naik-turunnya kemurnian $\operatorname{Tr}(\rho^2)$ terhadap waktu [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Skala waktu korelasi lingkungan $\tau_E$ dibanding waktu evolusi sistem $\tau_S$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Markovian: $\tau_E \ll \tau_S$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu korelasi reservoir dengan waktu relaksasi sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu qubit berinteraksi dengan foton yang melompat pergi ke ruang bebas, $\tau_E\to 0$ (Markovian); bila terkurung di dalam rongga cermin ber-$Q$ tinggi, informasi memantul kembali (non-Markovian) [S3]. Latihan: apakah kemurnian $\operatorname{Tr}(\rho^2)$ turun monoton dalam rezim Markovian? (jawaban: ya).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual tanpa teorema divisibilitas penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum kuantifikasi waktu dekoherensi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua proses dekoherensi alam selalu bersifat Markovian sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Waktu Decoherence pada Berbagai Skala Benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perhitungan skala numerik waktu dekoherensi mulai dari molekul kecil hingga benda sehari-hari.</p>
  <details>
  <summary><h3>A. Skala Waktu untuk Elektron dan Atom di Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menaksir lama bertahannya superposisi pada tekanan UHV ($10^{-11}$ Torr) vs tekanan atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung laju tumbukan $\Gamma=n\sigma v$ sebagai batas bawah waktu dekoherensi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rapat molekul udara 1 atm: $n\approx 2{,}5\times 10^{25}\ \text{m}^{-3}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_D\sim\frac{1}{n\sigma v}$ (saat $\Delta x\gg\lambda_{\text{dB}}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $n=P/(k_B T)$ untuk tekanan terkait lalu kalikan penampang lintang $\sigma$ dan laju termal $v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $P=10^{-11}$ Torr ($n\approx 3{,}2\times 10^{11}\ \text{m}^{-3}$), $\sigma=10^{-18}\ \text{m}^2$, dan $v=500$ m/s, laju tumbukan hanya $\Gamma=1{,}6\times 10^{-4}\ \text{s}^{-1}$ ($\tau_D\sim 6000$ s!) [S1]. Latihan: berapa $\tau_D$ jika tekanan dinaikkan ke 1 atm ($n\approx 2{,}5\times 10^{25}\ \text{m}^{-3}$)? (jawaban: turun ke orde $10^{-10}$ s).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan medan listrik/magnet liar yang juga memperpendek koherensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa perangkap ion bekerja dalam ruang UHV.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan $n$ secara proporsional saat mengubah Torr ke Pascal.</p>
  </details>
  <details>
  <summary><h3>B. Skala Waktu untuk Molekul Besar dan Nanopartikel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas suhu dan tekanan agar interferensi molekul $C_{60}$ atau nanopartikel silika tetap terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan panjang gelombang termal partikel udara pada 300 K ($\sim 20$ pm) terhadap ukuran molekul [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Hamburan tunggal sudah cukup menghapus koherensi bila $\Delta x>\lambda_{\text{dB,udara}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_{\text{dB,N}_2}=\frac{h}{\sqrt{2\pi m_{\text{N}_2}k_B T}}\approx 19\ \text{pm}$ (pada 300 K) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek syarat satu tumbukan: bila ukuran kisi celah $\Delta x=100$ nm $\gg 19$ pm, maka 1 tumbukan sudah menghancurkan frinji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul $C_{60}$ membutuhkan vakum $<10^{-7}$ Torr sepanjang lintasan 1 m agar probabilitas bertumbukan dengan gas sisa jauh di bawah 1 [S3]. Latihan: pada jarak pisah 100 nm, apakah tumbukan N$_2$ suhu ruang langsung menghapus frinji? (jawaban: ya, dalam 1 tumbukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek gravitasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis eksperimen Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tumbukan tunggal hanya menggeser fase sedikit.</p>
  </details>
  <details>
  <summary><h3>C. Skala Waktu untuk Butir Debu Makroskopik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa butir debu $a=10\ \mu\text{m}$ bahkan di ruang antarplanet tetap cepat terdekoherensi oleh foton CMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efek udara, sinar matahari, dan radiasi latar kosmik 2,7 K [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rentang orde: udara 1 atm ($\sim 10^{-31}$ s untuk $\Delta x=1$ cm) hingga foton CMB ($\sim 1$ s untuk $a=10\ \mu\text{m}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju sebanding: $\Lambda_{\text{CMB}}\propto T_{\text{CMB}}^8$ (limit Rayleigh) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana pangkat tinggi suhu membuat pendinginan kriogenik sangat efektif menekan dekoherensi foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan di ruang hampa sempurna, butir debu $10\ \mu\text{m}$ yang terkena cahaya matahari terik kehilangan koherensi posisi $10\ \mu\text{m}$ dalam hitungan mikrodetik akibat hamburan foton [S3]. Latihan: mengapa bulan atau planet tidak mungkin berada dalam superposisi posisi? (jawaban: karena terus menerus dihujani foton, debu, dan gravitasi pada laju astronomis).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya nilai orde besaran ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan pembuka Bab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menempatkan benda makro di luar angkasa cukup untuk menjaganya tetap kuantum.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Waktu Decoherence Qubit Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merangkum angka tipikal $T_2$ pada qubit ion terjebak, atom netral, superkonduktor, dan titik kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan $T_2$ terhadap waktu satu gerbang kuantum $t_g$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor kualitas $Q=T_2/t_g$; target koreksi galat kuantum ($Q\gtrsim 10^3$–$10^4$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q=\frac{T_2}{t_g}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi waktu dekoherensi $T_2$ dengan lama pulsa satu gerbang kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: qubit superkonduktor ($T_2=100\ \mu\text{s}, t_g=25$ ns) memberi $Q=4000$; qubit ion ($T_2=1$ s, $t_g=10\ \mu\text{s}$) memberi $Q=10^5$ [S3]. Latihan: berapa $Q$ bila $T_2=10\ \mu\text{s}$ dan $t_g=50$ ns? (jawaban: $200$).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka benchmark laboratorium berkembang setiap tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan mitigasi dekoherensi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan $T_2$ mentah antar-platform tanpa membagi dengan waktu gerbang $t_g$.</p>
  </details>
  <details>
  <summary><h3>E. Cara Membaca Kurva Peluruhan Koherensi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data percobaan visibilitas frinji $V(t)$ dengan ekstraksi konstanta $\tau_D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\tau_D$ dari dua titik data $V(t_1)$ dan $V(t_2)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Model eksponensial $V(t)=V_0 e^{-t/\tau_D}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_D=\frac{t_2-t_1}{\ln(V(t_1)/V(t_2))}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil logaritma natural rasio visibilitas lalu bagi selisih waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila visibilitas turun dari $0{,}80$ pada $t=0$ ke $0{,}20$ pada $t=10$ ms, maka $\tau_D=10/\ln(4)\approx 7{,}21$ ms [S1]. Latihan: pada waktu berapa $V$ turun menjadi $0{,}10$? (jawaban: $15{,}0$ ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi peluruhan eksponensial murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan log basis 10 alih-alih $\ln$ pada rumus eksponensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pointer States dan Seleksi Lingkungan (Einselection)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa lingkungan tidak memilih sembarang basis, melainkan menyisakan basis tertentu yang stabil disebut <em>pointer states</em>.</p>
  <details>
  <summary><h3>A. Kriteria Komutasi dengan Hamiltonian Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keadaan eigen yang berkomutasi dengan $H_{SE}$ ($[H_{SE}, \Pi_n]=0$) tidak ikut terbelit lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah basis $z$ atau basis $x$ yang menjadi <em>pointer state</em> untuk kopling $H_{SE}=g\sigma_z\otimes B$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Istilah <em>einselection</em> (<em>environment-induced superselection</em>); operator proyeksi $\Pi_n=|n\rangle\langle n|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[H_{SE}, \Pi_n]=0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung komutator antara $H_{SE}$ dan matriks Pauli target untuk menentukan basis yang kebal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $H_{SE}=g\sigma_z\otimes B$, maka $[\sigma_z,\sigma_z]=0$ sehingga $|0\rangle$ dan $|1\rangle$ stabil (pointer states), sementara $[\sigma_z,\sigma_x]\neq 0$ sehingga $|+\rangle$ dan $|-\rangle$ segera terdekoherensi [S3]. Latihan: basis mana yang menjadi pointer state jika $H_{SE}=g\sigma_x\otimes B$? (jawaban: $|+\rangle$ dan $|-\rangle$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $H_S$ kuat dan tak berkomutasi dengan $H_{SE}$, terjadi persaingan basis.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep pusat seluruh Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>pointer states</em> selalu harus berupa basis energi eigen sistem.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Posisi Menang Atas Superposisi Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan karena gaya alam bersifat lokal ($V(x)$ bergantung pada posisi $x$), maka lingkungan secara alami memilih basis posisi $|x\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai rasio lokalitas interaksi gravitasi, Coulomb, dan tumbukan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Suku interaksi $H_{SE}\propto\hat{x}\otimes\hat{E}$; kestabilan paket gelombang terlokalisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[H_{SE}(\hat{x}), \hat{x}]=0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah interaksi fundamental bergantung pada posisi atau pada selisih superposisi jarak jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tumbukan molekul gas hanya peka di titik lokasi fisik atom sehingga basis $|x\rangle$ stabil, bukan superposisi $(|x_1\rangle+|x_2\rangle)/\sqrt{2}$ [S2]. Latihan: mengapa kita tidak pernah melihat kucing berada dalam superposisi hidup+mati? (jawaban: interaksi lingkungan memantau struktur makroskopik lokal yang membedakan keduanya).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada sistem mikroskopik terisolasi (mis. atom), basis energi $|E_n\rangle$ dapat menang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani ke paket gelombang koheren Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat klasik posisi bersifat bawaan tanpa kaitan dengan lokalitas interaksi.</p>
  </details>
  <details>
  <summary><h3>C. Tapisan Prediktabilitas (Predictability Sieve)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan prosedur kuantitatif Zurek untuk menemukan keadaan awal mana yang paling sedikit kehilangan kemurnian seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan entropi von Neumann $S(\rho_S(t))$ berbagai keadaan awal [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Metrik produksi entropi terendah; kemurnian maksimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(t)=\operatorname{Tr}(\rho_S^2(t))\approx 1$ (maksimum untuk pointer state) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evolusikan beberapa keadaan awal uji, hitung entropi masing-masing pada waktu $t$, lalu pilih yang paling kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kanal <em>phase damping</em> di basis $z$, $|0\rangle$ memiliki $S(t)=0$ (pemenang tapisan), sedangkan $|+\rangle$ memiliki $S(t)>0$ naik menuju 1 bit [S3]. Latihan: keadaan mana yang tercepat menghasilkan entropi dalam kopling $\sigma_z$? (jawaban: superposisi ekuator seperti $|+\rangle$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan komparatif dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut keadaan dengan entropi tertinggi sebagai pointer state.</p>
  </details>
  <details>
  <summary><h3>D. Rezim Energi vs Rezim Posisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kasus ketika $H_S$ mendominasi (atom stabil di tingkat energi) vs ketika $H_{SE}$ mendominasi (benda makro stabil di posisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan basis stabil dari perbandingan $\Delta E_S$ vs $E_{SE}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Limit kuantum ($H_S\gg H_{SE}$): basis energi; limit klasik ($H_{SE}\gg H_S$): basis posisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penentu: $\frac{\|H_{SE}\|}{\|H_S\|}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kekuatan kopling lingkungan dengan jarak antar-tingkat energi internal sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elektron dalam atom hidrogen memiliki celah energi eV $\gg$ energi tumbukan foton latar sehingga menetap di eigen energi $|1s\rangle,|2p\rangle$, sementara bola biliar memiliki celah energi amat rapat sehingga menetap di posisi $|x\rangle$ [S3]. Latihan: mana yang mendominasi pada osilator harmonik makroskopik di udara? (jawaban: $H_{SE}$, sehingga keadaan koheren lokal terpilih).</p>
  <h4>Batas Cakupan</h4>
  <p>Rezim menengah melahirkan kompromi keadaan koheren (Bab 7.A).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kedua jenis pointer state.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sistem fisik memiliki pointer state posisi.</p>
  </details>
  <details>
  <summary><h3>E. Peran Pointer States pada Pengukuran Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana jarum alat ukur hanya menampilkan nilai tertentu yang tahan dekoherensi, bukan superposisi jarum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan rantai von Neumann $S\to A\to E$ (sistem, aparat, lingkungan) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Aparat makroskopik $A$ mengalami <em>einselection</em> oleh lingkungan $E$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|\psi_S\rangle|A_0\rangle|E_0\rangle\to\sum_i c_i|s_i\rangle|A_i\rangle|E_i\rangle$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan pemutusan rantai regresi tak hingga oleh stabilitas pointer states aparat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: detektor foton tidak pernah bertahan dalam superposisi 'berbunyi + diam' karena jutaan elektron arus penguat langsung terbelit dengan fonon kristal [S2]. Latihan: apakah dekoherensi memilih satu hasil tunggal $s_i$ atau hanya menghilangkan interferensi antar $s_i$? (jawaban: hanya menghilangkan interferensi dan menstabilkan basis; pemilihan satu hasil tunggal tetap menjadi topik interpretasi Bab 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kejujuran konseptual terhadap masalah pengukuran.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim <em>einselection</em> telah menurunkan aturan Born dan kolaps tunggal tanpa asumsi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Paket Gelombang, Keadaan Koheren, dan Batas Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan dekoherensi dengan teorema Ehrenfest dan keadaan koheren osilator harmonik yang paling mirip lintasan klasik.</p>
  <details>
  <summary><h3>A. Keadaan Koheren sebagai Pointer State Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keadaan koheren $|\alpha\rangle$ (ketidakpastian minimum) bertahan paling stabil dibanding keadaan Fock $|n\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan laju produksi entropi $|\alpha\rangle$ vs superposisi kucing $|\alpha\rangle+|-\alpha\rangle$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan koheren $\hat{a}|\alpha\rangle=\alpha|\alpha\rangle$; $\Delta x\Delta p=\hbar/2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\langle x\rangle(t)=x_0\cos(\omega t);\quad \langle p\rangle(t)=-m\omega x_0\sin(\omega t)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa $|\alpha\rangle$ tetap tidak terbelit paling lama di bawah kopling posisi–osilator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: superposisi dua paket terpisah $(|\alpha\rangle+|-\alpha\rangle)/\sqrt{2}$ kehilangan koherensi pada laju $2|\alpha|^2\gamma$, sedangkan $|\alpha\rangle$ tunggal tidak menghasilkan interferensi silang yang rapuh [S1]. Latihan: bila $|\alpha|=10$ ($\bar{n}=100$ foton), berapa kali lebih cepat keadaan kucing terdekoherensi dibanding peluruhan energi $\gamma$? (jawaban: $200\times$ lebih cepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>squeezed states</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar eksperimen kucing Schrödinger rongga Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan Fock $|n=100\rangle$ yang paling dekat dengan bandul klasik.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Ehrenfest dan Keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa nilai ekspektasi $\langle x\rangle, \langle p\rangle$ mengikuti hukum Newton ketika lebar paket gelombang lebih kecil dari skala perubahan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan syarat keabsahan $\langle F(x)\rangle\approx F(\langle x\rangle)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $d\langle p\rangle/dt=-\langle\nabla V(x)\rangle$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{d\langle x\rangle}{dt}=\frac{\langle p\rangle}{m};\quad \frac{d\langle p\rangle}{dt}=-\langle V'(x)\rangle$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan lebar paket $\Delta x$ dengan skala kelengkungan potensial $V(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada potensial linear atau harmonik ($V'''=0$), teorema Ehrenfest berlaku eksak untuk semua lebar paket $\Delta x$ [S1]. Latihan: di sistem mana teorema Ehrenfest gagal paling cepat tanpa dekoherensi? (jawaban: sistem klasik kaotik di mana paket melebar eksponensial).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Ehrenfest saja tidak cukup tanpa dekoherensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema Ehrenfest sudah otomatis menjelaskan munculnya lintasan klasik benda sehari-hari.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Kekacauan Kuantum (Contoh Hyperion)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana interaksi lingkungan menyelamatkan kesesuaian prediksi kuantum–klasik pada benda langit kaotik seperti bulan Saturnus, Hyperion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung skala waktu pelebaran Ehrenfest vs waktu dekoherensi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Waktu Lyapunov $\tau_L$; pelebaran $\Delta\theta\propto e^{t/\tau_L}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{Ehrenfest}}\sim\tau_L\ln\left(\frac{\Delta\theta_0}{\Delta\theta_q}\right)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu Ehrenfest (~20 tahun untuk Hyperion) dengan waktu dekoherensi foton matahari (~10$^{-53}$ s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski secara terisolasi Hyperion semestinya masuk superposisi orientasi makroskopik dalam ~20 tahun, hujan foton matahari terus mengukurnya sehingga lintasannya tetap tampak klasik sempurna [S3]. Latihan: apakah dekoherensi mencegah terjadinya kekacauan klasik? (jawaban: tidak, ia hanya membatasi interferensi kuantum).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi ilustratif terkenal dari Zurek.</p>
  <h4>Keterkaitan</h4>
  <p>Studi kasus dramatis batas kuantum–klasik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap benda seukuran bulan otomatis aman dari pelebaran gelombang selamanya.</p>
  </details>
  <details>
  <summary><h3>D. Pengurangan Paket Gelombang Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyempitan diagonalitas matriks kerapatan tampak seperti 'kolaps efektif' di ruang posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan diagonalisasi $\rho_S$ dari hilangnya cabang lain secara ontologis [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Matriks diagonal $\sum p_i|i\rangle\langle i|$ dengan $p_i=|c_i|^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_S(t)\xrightarrow{t\gg\tau_D}\sum_i |c_i|^2 |i\rangle\langle i|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekankan bahwa semua cabang $i$ masih tetap hadir di matriks kerapatan tereduksi dengan bobot probabilitas $|c_i|^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah elektron melalui dua celah dan berdekoherensi penuh, matriks kerapatan menjadi $\frac{1}{2}|L\rangle\langle L|+\frac{1}{2}|R\rangle\langle R|$—tanpa interferensi, tetapi kedua kemungkinan tetap tercantum [S3]. Latihan: informasi mana yang hilang dari $\rho_S$ saat menuju bentuk diagonal? (jawaban: fase relatif $\phi$ antara $|L\rangle$ dan $|R\rangle$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas tegas antara hasil matematis dan klaim filosofis.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 8 (interpretasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut matriks diagonal sudah membuktikan hanya satu cabang yang tersisa di alam.</p>
  </details>
  <details>
  <summary><h3>E. Darwinisme Kuantum dan Objektivitas Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ide Zurek bahwa lingkungan menyimpan banyak salinan redundan informasi <em>pointer state</em> sehingga banyak pengamat dapat sepakat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep redundansi salinan $R_\delta$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Berbagi informasi klasik melalui fragmen foton lingkungan yang saling bebas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total informasi timbal balik: $I(S:F)\approx H_S$ untuk fragmen kecil $F\subset E$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ilustrasikan bagaimana dua pengamat berbeda yang menangkap dua kumpulan foton berbeda melihat posisi benda yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat Anda dan teman Anda melihat sebuah buku di meja, Anda berdua menangkap fragmen foton berbeda yang membawa salinan identik keadaan posisi buku tersebut [S3]. Latihan: mengapa dua pengamat tidak perlu mengganggu buku secara langsung untuk menyepakati posisinya? (jawaban: karena informasi telah disalin berulang ke lingkungan foton).</p>
  <h4>Batas Cakupan</h4>
  <p>Ulasan pengantar tanpa penurunan kapasitas informasi timbal balik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum implikasi interpretasi Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira objektivitas klasik berarti semua pengamat menangkap foton yang tepat sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Decoherence dalam Berbagai Interpretasi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan bagaimana fakta fisik dekoherensi dipandang oleh empat interpretasi utama tanpa memihak satu dogma.</p>
  <details>
  <summary><h3>A. Interpretasi Kopenhagen dan Batas Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa dekoherensi memindahkan 'garis potong' Heisenberg ke lokasi fisik yang dapat dihitung dari $\tau_D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan alat ukur makroskopik klasik (Kopenhagen lama) vs dekoherensi dinamis [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Batas kuantum–klasik menjadi transisi mulus bergantung $\tau_D$, bukan batas tajam misterius.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala transisi: $t_{\text{ukur}}\gg\tau_D$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa dalam Kopenhagen modern, dekoherensi memperjelas kapan kita boleh menggunakan bahasa klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: detektor geiger terdekoherensi dalam skala sub-pikodetik sehingga secara praktis aman diperlakukan klasik [S1]. Latihan: apakah dekoherensi menghapus kebutuhan akan aturan Born di Kopenhagen? (jawaban: tidak, aturan Born tetap diperlukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan konseptual antar-interpretasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuka Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim Kopenhagen lama dan dekoherensi saling bertentangan penuh.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi Banyak Dunia (Everett / MWI)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran penting dekoherensi dalam menjelaskan pemisahan efektif cabang-cabang dunia (<em>branching</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa cabang-cabang tidak lagi saling berinterferensi setelah $\tau_D$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Percabangan basis <em>pointer states</em>; ketiadaan mekanisme kolaps tambahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|\Psi\rangle=\sum_i c_i|s_i\rangle|A_i\rangle|E_i\rangle$ (tetap uniter global) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana dekoherensi memecahkan masalah <em>preferred basis</em> dalam MWI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah foton menyebar ke ruangan, cabang dunia $|A_0\rangle$ dan $|A_1\rangle$ praktis terpisah karena $\langle E_1|E_0\rangle\approx 0$ [S3]. Latihan: masalah utama apa yang masih diperdebatkan dalam MWI meski dekoherensi sudah diterima? (jawaban: asal-usul probabilitas aturan Born $|c_i|^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Netral secara filosofis.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan dengan Bab 8.A dan 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap percabangan MWI adalah peristiwa mekanis di luar persamaan Schrödinger.</p>
  </details>
  <details>
  <summary><h3>C. Model Kolaps Objektif (GRW / CSL)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dekoherensi lingkungan (ekuivalen uniter) dengan modifikasi persamaan Schrödinger yang menambahkan kolaps spontan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan prediksi eksperimental keduanya pada sistem makroskopik ultra-terisolasi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Modifikasi dinamika GRW: parameter laju kolaps $\lambda_{\text{GRW}}$ dan lebar $r_C$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dekoherensi saja: interferensi selalu muncul kembali bila isolasi sempurna; jika GRW: batas fundamental [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji interferensi benda bermassa tinggi ($10^7$–$10^9$ u) untuk membedakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen optomekanik partikel terisolasi ekstrem menguji apakah ada pemanasan spontan atau hilangnya interferensi berlebih di luar prediksi dekoherensi standar [S3]. Latihan: apakah kolaps GRW melanggar kekekalan energi kecil? (jawaban: ya, memprediksi laju pemanasan amat kecil yang sedang diuji eksperimen).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas parameter eksperimental terkini tidak dirinci penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke eksperimen massa tinggi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dekoherensi standar dengan kolaps fisik nyata GRW.</p>
  </details>
  <details>
  <summary><h3>D. Teori de Broglie–Bohm (Gelombang Pemandu)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dekoherensi memisahkan paket gelombang kosong dari paket aktif dalam ruang konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan peran tumpang tindih lingkungan nol dalam menekan gaya potensial kuantum silang [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Lintasan deterministik partikel + fungsi gelombang pemandu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $\langle E_1|E_0\rangle=0$, paket gelombang cabang lain tidak memengaruhi lintasan partikel [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa partikel secara efektif mengikuti lintasan klasik saat terdekoherensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat elektron celah ganda diukur di salah satu celah, cabang yang tidak dilalui partikel terpisah di ruang konfigurasi lingkungan sehingga frinji lenyap [S3]. Latihan: apakah de Broglie–Bohm memprediksi hasil pengukuran berbeda dari kuantum standar? (jawaban: tidak, prediksi statistiknya identik).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta interpretasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dekoherensi membatalkan kebutuhan terhadap interpretasi.</p>
  </details>
  <details>
  <summary><h3>E. Apa yang Dijawab dan Tidak Dijawab oleh Decoherence</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas jujur teori dekoherensi agar pembaca tidak terjebak klaim berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah 3 hal yang diselesaikan vs 2 hal yang belum diselesaikan dekoherensi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Diselesaikan: hilangnya interferensi, pemilihan basis stabil, cepatnya skala klasik; belum: mengapa satu hasil spesifik teramati (problem of outcomes).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pembeda tegas: <em>apparent collapse</em> vs <em>true collapse</em> [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel pembeda saat menulis ulasan atau berdiskusi tentang fondasi kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dekoherensi menjelaskan dengan brilian mengapa kita tidak melihat superposisi $|0\rangle+|1\rangle$ pada jarum meteran, namun tidak menjelaskan sendiri mengapa percobaan ke-17 menghasilkan $|1\rangle$ bukan $|0\rangle$ [S3]. Latihan: istilah bahasa Inggris apa yang dipakai untuk menyatakan 'seakan-akan kolaps'? (jawaban: <em>apparent collapse</em> atau FAPP).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ketelitian ilmiah buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju Bab 9 (eksperimen).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'masalah pengukuran sudah 100% tuntas karena dekoherensi'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Eksperimen Decoherence Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana fisikawan memperlambat dan mengamati proses dekoherensi secara waktu-nyata di laboratorium.</p>
  <details>
  <summary><h3>A. Interferometri Molekul Fulerena (C60) dan Molekul Besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengamatan transisi mulus dari frinji interferensi ke distribusi klasik dengan menaikkan tekanan gas latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan visibilitas terhadap tekanan $P$ ruang vakum [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Interferometer Talbot–Lau; hamburan gas sisa dan emisi termal internal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V(P)=V_0\exp(-P/P_0)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot $\ln V$ terhadap tekanan $P$ untuk mengukur penampang lintang dekoherensi molekul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen C$_{60}$, saat tekanan dinaikkan dari $10^{-7}$ mbar ke $10^{-5}$ mbar, visibilitas frinji meluruh drastis menuju nol [S3]. Latihan: mekanisme dekoherensi kedua apa yang muncul bila C$_{60}$ dipanaskan hingga $>1500$ K sebelum masuk celah? (jawaban: emisi foton termal inframerah dari molekul itu sendiri).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip dekoherensi; detail alat dirujuk ke Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 4.B dan 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap molekul sebesar 60 atom karbon tidak mungkin berinterferensi.</p>
  </details>
  <details>
  <summary><h3>B. Kucing Schrödinger di dalam Rongga Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Merangkum eksperimen Haroche yang melihat dekoherensi superposisi foton $|\alpha\rangle+|-\alpha\rangle$ saat berinteraksi dengan atom Rydberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung percepatan dekoherensi sebanding dengan jumlah foton rata-rata $\bar{n}=|\alpha|^2$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sudut pemisahan fase $\Delta\phi$; waktu dekoherensi $\tau_D=\tau_c/(2\bar{n}\sin^2(\Delta\phi/2))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_D\approx\frac{\tau_{\text{cav}}}{D^2}$ (dengan jarak fase $D=|2\alpha\sin(\Delta\phi/2)|$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan waktu hidup satu foton $\tau_{\text{cav}}$ terhadap waktu dekoherensi keadaan kucing berisi $\bar{n}$ foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rongga berumur foton $\tau_{\text{cav}}=100\ \mu\text{s}$ dengan $\bar{n}=5$ foton dan pemisahan fase penuh ($\sin(\Delta\phi/2)=1$), maka $D^2=4\bar{n}=20$ sehingga $\tau_D\approx 5\ \mu\text{s}$ [S3]. Latihan: jika $\bar{n}$ dinaikkan menjadi 20 foton, berapa $\tau_D$? (jawaban: $\approx 1{,}25\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail instrumen cavity QED dibahas lengkap di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira waktu dekoherensi keadaan kucing sama dengan waktu hidup satu foton di rongga.</p>
  </details>
  <details>
  <summary><h3>C. Ion Terjebak dan Rekayasa Reservoir Buatan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana gerak osilasi satu ion Be$^+$ atau Ca$^+$ digabung dengan derau listrik buatan untuk mengukur $\tau_D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memantau laju hilang koherensi saat amplitudo derau medan listrik dinaikkan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi $|\uparrow\rangle|\alpha\rangle+|\downarrow\rangle|-\alpha\rangle$; kontrol $\alpha$ dan spektrum derau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_D\propto\frac{1}{|\alpha|^2 S_E(\omega)}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur kepadatan spektral derau listrik $S_E(\omega)$ untuk memverifikasi ketergantungan pada $|\alpha|^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jarak pisah osilasi $|\alpha|$ digandakan, laju dekoherensi meningkat tepat $4\times$ lipat [S3]. Latihan: mengapa ion terjebak unggul untuk mempelajari dekoherensi? (jawaban: karena lingkungan alaminya dapat ditekan amat rendah lalu ditambahkan kembali secara terkendali).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsep eksperimen.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap derau selalu tak bisa dikendalikan di laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Penghapus Kuantum (Quantum Eraser) dan Keterikatan Terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan eksperimen yang membuktikan hilangnya interferensi berasal dari informasi <em>which-path</em> yang tersimpan, bukan sekadar benturan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kembalinya frinji saat foton pasangan diproyeksikan ke basis diagonal [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Informasi jalur vs visibilitas frinji ($V^2+D^2\le 1$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V^2+D^2\le 1$ (ketaksamaan komplementaritas Englert) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pola total (tanpa memilih hasil detektor pasangan) dengan pola koinsidensi bersyarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kepastian jalur $D=1$, maka visibilitas $V$ harus tepat $0$; bila $D=0{,}8$, visibilitas maksimum yang mungkin hanyalah $\sqrt{1-0{,}64}=0{,}6$ [S1]. Latihan: apakah <em>quantum eraser</em> memungkinkan pengiriman pesan lebih cepat dari cahaya? (jawaban: tidak, pola frinji hanya tampak setelah data klasik koinsidensi dibandingkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fisika informasi jalur.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 3.D dan 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>quantum eraser</em> mengubah masa lalu secara kausal.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan Eksperimen Massa Makroskopik (Optomekanik)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas sekilas upaya modern menempatkan nanopartikel kaca atau resonator mekanik ke keadaan dasar geraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung syarat bilangan fonon rata-rata $\bar{n}<1$ pada suhu rendah [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Bose–Einstein $\bar{n}=(e^{\hbar\omega/k_B T}-1)^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\bar{n}=\frac{1}{\exp(\hbar\omega/k_B T)-1}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suhu yang diperlukan agar mode getaran berfrekuensi $\omega$ berada di $\bar{n}<1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resonator mekanik 10 GHz memiliki $\hbar\omega/k_B\approx 0{,}48$ K; pada pendingin dilusi $T=10$ mK, $\bar{n}\approx e^{-48}\approx 10^{-21}$ (keadaan dasar murni!) [S1]. Latihan: mengapa resonator 1 kHz amat sulit didinginkan secara pasif ke keadaan dasar? (jawaban: karena butuh suhu $\ll 48$ nK).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada kalkulasi dasar $\bar{n}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke uji GRW Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suhu 10 mK sebagai 'keadaan dasar' untuk semua frekuensi getaran tanpa mengecek $\hbar\omega/k_B T$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Melawan Decoherence dalam Teknologi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi utama menjaga koherensi kuantum tetap panjang dalam komputasi dan sensor kuantum.</p>
  <details>
  <summary><h3>A. Pendinginan Kriogenik dan Perisai Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode pasif paling dasar: menghilangkan energi termal $k_B T$ dan molekul penabrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan populasi termal saat suhu diturunkan dari 300 K ke 15 mK [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pendingin dilusi ($10$–$20$ mK); perisai magnetik $\mu$-metal; ruang UHV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio eksitasi termal $\exp(-\Delta E/(k_B T))$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan celah energi qubit $\Delta E/h$ (mis. 5 GHz untuk superkonduktor) terhadap $k_B T/h$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: qubit 5 GHz setara $240$ mK; pada 300 K ($k_B T/h=6250$ GHz) teracak penuh, namun pada 15 mK ($k_B T/h=0{,}31$ GHz) populasi tereksitasi hanya $e^{-16}\approx 10^{-7}$ [S3]. Latihan: berapa suhu agar populasi tereksitasi qubit 10 GHz sama kecilnya? (jawaban: $30$ mK).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghilangkan derau fluktuasi dua-tingkat di bahan substrat.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suhu 4,2 K sudah cukup untuk qubit superkonduktor 5 GHz (di 4,2 K, $k_B T\gg 240$ mK).</p>
  </details>
  <details>
  <summary><h3>B. Dynamical Decoupling (Pulsa Spin Echo & CPMG)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan cara aktif membalik fase derau lambat secara berkala dengan deretan pulsa $\pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perpanjangan koherensi ketika jarak antar pulsa $\tau$ jauh lebih pendek dari waktu korelasi derau $\tau_c$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Urutan Hahn echo ($1$ pulsa), CPMG ($N$ pulsa), XY8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala umum perpanjangan: $T_2(N)\propto N^\gamma$ (tipikal $\gamma\approx 1/2\text{–}2/3$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pulsa $\pi$ berjarak $\tau$ lebih singkat dibanding fluktuasi lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $T_2(1)=10\ \mu\text{s}$ dan $\gamma=0{,}5$, urutan CPMG dengan $N=100$ pulsa dapat memperpanjang $T_2$ menjadi $\approx 100\ \mu\text{s}$ [S3]. Latihan: mengapa menaikkan $N$ hingga sejuta pulsa akhirnya gagal? (jawaban: akumulasi galat pulsa dan keterbatasan $\tau_c$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak efektif untuk derau putih Markovian murni ($\tau_c\to 0$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke kontrol koheren.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>dynamical decoupling</em> dapat memperbaiki derau kehilangan energi $T_1$.</p>
  </details>
  <details>
  <summary><h3>C. Subruang Bebas Decoherence (DFS)</h3></summary>
  <p><strong>Catatan:</strong> Menyandikan satu qubit logis ke dalam dua qubit fisik yang mengalami derau kolektif identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keadaan $|01\rangle$ dan $|10\rangle$ kebal terhadap derau fase global $\sigma_z^{(1)}+\sigma_z^{(2)}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Basis DFS: $|0_L\rangle=|01\rangle$, $|1_L\rangle=|10\rangle$; syarat simetri derau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$(Z_1+Z_2)|01\rangle=(1-1)|01\rangle=0;\quad (Z_1+Z_2)|10\rangle=(-1+1)|10\rangle=0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pergeseran fase serentak $e^{-i\phi(Z_1+Z_2)}$ pada superposisi $\alpha|01\rangle+\beta|10\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena kedua komponen menerima fase $+0$ yang sama, superposisi $\alpha|01\rangle+\beta|10\rangle$ tidak berubah sedikit pun di bawah fluktuasi medan magnet seragam [S3]. Latihan: apakah DFS tahan terhadap derau lokal berbeda pada qubit 1 dan qubit 2? (jawaban: tidak, hanya derau kolektif simetris).</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan korelasi spasial derau tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke koreksi galat kuantum Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua qubit dalam satu chip selalu mengalami derau independen.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Koreksi Galat Kuantum (QEC)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ide mengodekan 1 qubit logis ke beberapa qubit fisik (kode bit-flip 3-qubit) untuk mendeteksi dan memperbaiki galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan peluang galat logis dari $p$ menjadi $3p^2-2p^3$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kode 3-qubit; pengukuran sindrom tanpa merusak superposisi; ambang <em>threshold</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_{\text{galat,logis}}=3p^2(1-p)+p^3=3p^2-2p^3$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $P_{\text{galat,logis}}$ dengan $p$ untuk melihat kapan pengodean mulai menguntungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika galat fisik $p=0{,}01$ (1%), maka galat logis turun menjadi $3(0{,}0001)-0{,}000002\approx 0{,}0003$ (0,03%, turun $33\times$!) [S3]. Latihan: untuk nilai $p$ berapa kode 3-qubit tidak lagi menguntungkan? (jawaban: saat $p\ge 0{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kode 3-qubit hanya memperbaiki <em>bit-flip</em>, belum <em>phase-flip</em> (butuh kode Shor 9-qubit atau kode permukaan).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup teknis Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur langsung qubit fisik alih-alih sindrom paritas sehingga meruntuhkan data.</p>
  </details>
  <details>
  <summary><h3>E. Peran Isolasi Bahan dan Desain Geometri</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rekayasa pasif: kemurnian isotop $^{28}$Si (bebas spin inti) dan geometri kapasitor besar untuk menekan derau dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai alasan pemilihan $^{28}$Si ($I=0$) untuk qubit spin silikon [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Silikon alami mengandung 4,7% $^{29}$Si ($I=1/2$) sebagai sumber <em>spin bath</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan $T_2^*$ saat $^{29}$Si ditekan dari $4{,}7\%$ ke $<0{,}01\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sumber lingkungan dominan pada masing-masing platform sebelum mengoptimasi bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemurnian isotop $^{28}$Si menghilangkan medan Overhauser acak sehingga $T_2^*$ qubit spin melonjak dari orde nanodetik ke puluhan mikrodetik [S3]. Latihan: mengapa inti $^{28}$Si tidak menimbulkan dekoherensi hiperhalus? (jawaban: karena spin intinya $I=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran isotop dalam memanjangkan koherensi zat padat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Decoherence dalam Biologi dan Kimia Kuantum (Tinjauan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau secara kritis dan berbasis bukti perdebatan mengenai bertahannya koherensi kuantum di lingkungan hangat dan basah.</p>
  <details>
  <summary><h3>A. Skala Waktu Decoherence di Lingkungan Suhu Ruang 300 K</h3></summary>
  <p><strong>Catatan:</strong> Menghitung mengapa sebagian besar superposisi seluler terdekoherensi dalam skala femtodetik–pikodetik di dalam air 300 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan waktu tumbukan molekul air ($\sim 10^{-13}$ s) dengan proses saraf ($\sim 10^{-3}$ s) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rasio 10 orde besar antara dekoherensi molekular dan pensinyalan neuron.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal 300 K: $k_B T/h\approx 6{,}25\ \text{THz}$ ($\tau_{\text{th}}\sim 0{,}16$ ps) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan waktu proses biologis terhadap $\tau_{\text{th}}$ sebelum membuat klaim efek kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu dekoherensi superposisi posisi ion Ca$^{2+}$ di dalam kanal air otak diperkirakan $<10^{-13}$ s, jutaan miliar kali lebih singkat dari potensial aksi neuron ($\sim 1$ ms) [S3]. Latihan: mengapa proses biologis cepat seperti transfer eksitasi pigmen (~1 ps) masih masuk akal memperlihatkan koherensi sesaat? (jawaban: karena berlangsung sebanding dengan waktu dekoherensi lokal).</p>
  <h4>Batas Cakupan</h4>
  <p>Bersikap skeptis–ilmiah dan berbasis skala angka.</p>
  <h4>Keterkaitan</h4>
  <p>Penangkal miskonsepsi populer.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim efek kuantum koheren bertahan detik penuh di jaringan otak basah 300 K.</p>
  </details>
  <details>
  <summary><h3>B. Transfer Energi Fotosintesis (Tinjauan Kritis)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas singkat kompleks FMO yang menunjukkan osilasi koheren singkat berumur ratusan femtodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan koherensi vibronik pendek dari komputasi kuantum penuh [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Skala transfer energi $\sim 1$ ps; peran kebisingan lingkungan dalam membantu transpor (<em>dephasing-assisted transport</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi transfer tinggi $\sim 95\%$ pada rentang ratusan fs [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana dekoherensi sedang sebenarnya bisa membantu melepaskan eksitasi dari jebakan lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dekoherensi terlalu kecil, eksitasi memantul di dalam satu sub-domain; jika terlalu besar, terjadi efek Zeno kuantum yang membekukan gerak [S3]. Latihan: apakah kompleks fotosintesis bekerja seperti komputer kuantum bebas galat? (jawaban: tidak, ini transpor energi berumur sub-pikodetik).</p>
  <h4>Batas Cakupan</h4>
  <p>Riset aktif dan masih dikaji ulang (peran mode vibrasi klasik vs koherensi elektronik).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh positif peran konstruktif lingkungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melebih-lebihkan osilasi sub-pikodetik sebagai bukti kecerdasan kuantum tumbuhan.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pasangan Radikal pada Navigasi Burung</h3></summary>
  <p><strong>Catatan:</strong> Meninjau hipotesis kriptokrom di retina burung yang peka terhadap medan magnet Bumi lemah ($\sim 50\ \mu\text{T}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung skala energi Zeeman pada $50\ \mu\text{T}$ dibanding $k_B T$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran $g\mu_B B/h\approx 1{,}4$ MHz ($\sim 10^{-7}\,k_B T$); kinetika singlet–triplet non-keseimbangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $B=50\ \mu\text{T}$: $\Delta f\approx 1{,}4\ \text{MHz}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan mengapa reaksi harus bekerja jauh dari keseimbangan termal agar sinyal $10^{-7}k_B T$ tetap bermakna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pasangan radikal bereaksi dalam waktu $\tau\sim 1\ \mu\text{s}$, selisih fase Zeeman mencapai $2\pi(1{,}4)(1)\approx 8{,}8$ rad (lebih dari satu putaran penuh!) [S3]. Latihan: mengapa kesetimbangan termal biasa tidak dapat membedakan medan $50\ \mu\text{T}$? (jawaban: karena $\mu_B B/(k_B T)\sim 2\times 10^{-7}$ sangat kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Status ilmiah: hipotesis kuat yang didukung bukti in vitro, terus diteliti.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan pasangan radikal dan ESR di rumpun Fisika Molekul.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi magnet Bumi cukup kuat untuk menggeser keseimbangan Boltzmann retina.</p>
  </details>
  <details>
  <summary><h3>D. Efek Zeno Kuantum dan Anti-Zeno</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena pelambatan peluruhan keadaan tidak stabil ketika diamati/didekoherensi terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang bertahan $P(t)=[1-(t/N)^2/\tau_Z^2]^N\to 1$ saat $N\to\infty$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Peluruhan kuadratik awal $P(t)\approx 1-(t/\tau_Z)^2$ sebelum masuk hukum eksponensial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_N(t)\approx\left(1-\frac{t^2}{N^2\tau_Z^2}\right)^N\approx 1-\frac{t^2}{N\tau_Z^2}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil limit $N\to\infty$ pada interval pengamatan berulang $\Delta t=t/N$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu interval singkat memberi peluang peluruhan $10^{-4}$, melakukan 100 pengukuran dalam waktu sama menekan total peluang meluruh menjadi $\sim 10^{-2}$ (bila selang tetap) atau $\to 0$ saat $N$ membesar pada $t$ tetap [S2]. Latihan: apakah hukum eksponensial murni menunjukkan efek Zeno? (jawaban: tidak, butuh rezim kuadratik awal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada mekanisme mistis—murni sifat turunan pertama nol pada $P(t)$ di $t=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung antara dekoherensi cepat dan pembekuan dinamika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan efek Zeno dengan memakai rumus eksponensial $e^{-\Gamma t}$.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan Sains dan Klaim Populer (Pseudo-Sains)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan 4 uji kuantitatif untuk menyaring klaim 'dekoherensi kuantum' populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi klaim dengan cek: (1) suhu $T$, (2) ukuran $\Delta x$, (3) skala waktu $\tau_D$, (4) mekanisme terisolasi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Empat pertanyaan uji cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria konsistensi: $t_{\text{fungsi}}\lesssim\tau_D$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan keempat uji pada klaim medis/psikologis yang mencatut istilah 'kuantum'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim bahwa pikiran dapat menghentikan dekoherensi makroskopik pada jarak meter di suhu ruang gagal di seluruh keempat uji (suhu 300 K, $\Delta x$ besar, $\tau_D<10^{-20}$ s, tanpa isolasi) [S3]. Latihan: pertanyaan pertama apa yang harus diajukan saat membaca klaim 'efek kuantum di tubuh'? (jawaban: berapa lama waktu koherensinya dibanding skala waktu proses biologisnya?).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendidikan literasi sains.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima analogi metaforis sebagai bukti mekanisme fisika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Decoherence, Entropi, dan Panah Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kaitan erat antara aliran informasi satu arah ke lingkungan dan munculnya ireversibilitas termodinamika.</p>
  <details>
  <summary><h3>A. Pertumbuhan Entropi von Neumann Subsistem</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa meski entropi total $S(\rho_{SE})$ tetap konstan, entropi lokal $S(\rho_S)$ meningkat akibat keterikatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kenaikan $\Delta S=S(\rho_S(t))-S(\rho_S(0))$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Ketaksamaan subaditivitas $S(\rho_S)+S(\rho_E)\ge S(\rho_{SE})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S(\rho_S(t))\ge S(\rho_S(0))=0$ (dari keadaan awal produk) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $S=0$ saat $t=0$ dengan $S=1$ bit saat koherensi habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: qubit dimulai pada $|+\rangle$ ($S=0$ bit) lalu terdekoherensi total ke $I/2$ ($S=1$ bit), meski entropi gabungan $S$–$E$ tetap $0$ bit [S3]. Latihan: berapa kenaikan entropi maksimum bagi sistem $d=4$ tingkat? (jawaban: $\log_2 4=2$ bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya entropi informasi lokal; pertukaran kalor dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.E dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira entropi total alam semesta bertambah akibat evolusi uniter.</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan dengan Hukum Kedua Termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana asumsi keadaan awal produk tanpa korelasi ($\rho_S\otimes\rho_E$) melahirkan arah waktu maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan reversibilitas mikroskopik persamaan Schrödinger dari ireversibilitas makroskopik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi mengalir dari sistem ke lingkungan (<em>information scrambling</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur: keadaan produk teratur $\to$ keterikatan luas $\to$ dekoherensi lokal [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan proses difusi gas klasik ke dalam ruang kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sekali foton membawa informasi posisi atom ke luar laboratorium, secara statistik mustahil semua foton kembali serentak untuk merekoherensi atom [S3]. Latihan: apakah membalik waktu $t\to -t$ pada persamaan Schrödinger diizinkan secara matematis? (jawaban: ya, tetapi menuntut penyiapan keadaan lingkungan berkorelasi luar biasa presisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas termodinamika kuantum lanjutan (fluktuasi Jarzynski).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan dekoherensi sebagai pelanggaran simetri waktu fundamental.</p>
  </details>
  <details>
  <summary><h3>C. Batas Landauer pada Penghapusan Informasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kalor minimum $Q_{\min}=k_B T\ln 2$ yang dilepaskan ke lingkungan saat satu bit informasi dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $Q_{\min}$ pada suhu 300 K dan 4,2 K [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Landauer: penghapusan logis irreversibel selalu membuang energi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\min}=k_B T\ln 2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $k_B=1{,}381\times 10^{-23}$ J/K dan suhu $T$ dalam Kelvin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T=300$ K, menghapus 1 bit membutuhkan pembuangan panas minimal $2{,}87\times 10^{-21}$ J ($\approx 0{,}018$ eV) [S3]. Latihan: berapa $Q_{\min}$ pada suhu 15 mK? (jawaban: $\approx 1{,}44\times 10^{-25}$ J, turun $20\,000\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas teoretis kuasi-statis; komputer modern masih membuang jutaan kali lebih besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan informasi kuantum dengan energi lingkungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengukuran atau reset qubit tidak memiliki biaya energi minimum.</p>
  </details>
  <details>
  <summary><h3>D. Termalization dan Hipotesis Eigenstate Termal (ETH)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung sekilas bagaimana sistem banyak-benda terisolasi bertindak sebagai lingkungan bagi subsistem kecilnya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep <em>self-decoherence</em> dalam sistem tertutup kompleks [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Subsistem $A$ melihat sisanya $B$ sebagai reservoir termal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_A=\operatorname{Tr}_B(|\psi\rangle\langle\psi|)\approx\frac{e^{-\beta H_A}}{Z}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami analogi dengan jejak parsial Bab 3.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun seluruh kotak berisi gas berada dalam satu keadaan murni, satu atom tunggal di dalamnya berperilaku persis seperti campuran termal Maxwell–Boltzmann [S3]. Latihan: operasi apa yang menghasilkan $\rho_A$ termal dari keadaan global murni? (jawaban: jejak parsial atas sisa sistem $B$).</p>
  <h4>Batas Cakupan</h4>
  <p>Topik riset lanjut; hanya tinjauan konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira termalisasi selalu membutuhkan kontak dengan benda luar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Informasi Terhilang vs Informasi Terdelokalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan antara kehilangan sejati (non-uniter) dan delokalisasi (keterikatan uniter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjawab pertanyaan klasik apakah dekoherensi menghancurkan informasi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Total informasi global kekal; informasi lokal berkurang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I(S:E)=S(\rho_S)+S(\rho_E)-S(\rho_{SE})$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung informasi timbal balik $I(S:E)$ untuk keadaan Bell $|\Phi^+\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk keadaan Bell $|\Phi^+\rangle$, $S(\rho_S)=1$, $S(\rho_E)=1$, dan $S(\rho_{SE})=0$, sehingga informasi timbal balik $I(S:E)=2$ bit (seluruh informasi berpindah ke korelasi!) [S3]. Latihan: berapa $I(S:E)$ untuk keadaan produk $|0\rangle|0\rangle$? (jawaban: $0$ bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kerangka informasi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 2–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan entropi timbal balik nol untuk pasangan terbelit maksimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus Perhitungan Matriks Kerapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih langkah demi langkah perhitungan matriks kerapatan, jejak parsial, kemurnian, dan visibilitas pada kasus konkret.</p>
  <details>
  <summary><h3>A. Kasus 1: Qubit yang Terbelit Sebagian dengan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\rho_S$, kemurnian, dan $\langle\sigma_x\rangle$ dari keadaan terbelit dengan $\langle E_1|E_0\rangle=0{,}6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan lengkap dari $|\Psi_{SE}\rangle$ hingga observabel [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan awal $|+\rangle$; faktor tumpang tindih $r=0{,}6$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_S=\begin{pmatrix}0{,}5 & 0{,}3 \\ 0{,}3 & 0{,}5\end{pmatrix}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\operatorname{Tr}(\rho_S^2)$, nilai eigen, entropi, dan $\langle\sigma_x\rangle$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\operatorname{Tr}(\rho_S^2)=2(0{,}25+0{,}09)=0{,}68$; nilai eigen $\lambda=0{,}5\pm 0{,}3=\{0{,}8,\ 0{,}2\}$; dan $\langle\sigma_x\rangle=2(0{,}3)=0{,}60$ [S3]. Latihan: hitung $S(\rho_S)$ dalam bit untuk $\lambda=\{0{,}8, 0{,}2\}$ (jawaban: $\approx 0{,}722$ bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus tumpang tindih real.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan elemen luar-diagonal saat menghitung $\operatorname{Tr}(\rho_S^2)$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Pengaruh Decoherence pada Interferometer Mach–Zehnder</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan foton tunggal yang melintasi interferometer dengan detektor jalur berketepatan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang deteksi $P(D_1)$ dan visibilitas $V$ sebagai fungsi $r=\langle E_1|E_0\rangle$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fasa lengan $\phi$; visibilitas $V=|r|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(D_1)=\frac{1}{2}\left(1+|r|\cos\phi\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai $|r|$ untuk memetakan peralihan mulus dari $V=1$ ke $V=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $|r|=0{,}5$, peluang $P(D_1)$ berosilasi antara $0{,}25$ dan $0{,}75$ (visibilitas $=0{,}5$) [S1]. Latihan: berapa $P(D_1)$ di $\phi=0$ bila dekoherensi total ($r=0$)? (jawaban: $0{,}50$, tidak bergantung pada $\phi$).</p>
  <h4>Batas Cakupan</h4>
  <p>Interferometer simetris 50:50.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1.B dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira saat $r=0$ foton berhenti keluar di $D_1$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Tiga Qubit dengan Lingkungan Bersama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan peluruhan keadaan GHZ $(|000\rangle+|111\rangle)/\sqrt{2}$ vs keadaan satu qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan laju dekoherensi GHZ meningkat $N=3\times$ lebih cepat pada derau lokal independen [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor koherensi qubit tunggal $e^{-t/T_2}$ vs GHZ $e^{-3t/T_2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{\text{GHZ},000;111}(t)=\frac{1}{2}e^{-Nt/T_2}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan fase acak independen dari ketiga qubit pada suku silang $|000\rangle\langle 111|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $N=10$ qubit dalam keadaan GHZ dengan $T_2=100\ \mu\text{s}$, waktu koherensi efektif jatuh menjadi $T_2/10=10\ \mu\text{s}$ [S3]. Latihan: mengapa keadaan GHZ besar sangat rapuh terhadap lingkungan? (jawaban: karena dephasing satu qubit saja sudah cukup merusak koherensi seluruh keadaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Derau fase lokal independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kerentanan <em>entanglement</em> skala besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan GHZ bertahan selama $T_2$ satu qubit.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Perbandingan Kanal Depolarisasi vs Phase Damping</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan matriks kerapatan setelah kanal depolarisasi $\rho\to (1-p)\rho+(p/3)(X\rho X+Y\rho Y+Z\rho Z)$ dengan <em>phase damping</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penyusutan elemen diagonal dan luar-diagonal kedua kanal [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Depolarisasi menyusutkan ketiga sumbu Bloch sama kuat; <em>phase damping</em> hanya menyusutkan bidang $xy$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Depolarisasi: $\mathbf{r}\mapsto (1-4p/3)\mathbf{r}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi perubahan $\mathbf{r}$ dimulai dari $|0\rangle$ ($\mathbf{r}=(0,0,1)$) pada kedua kanal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $|0\rangle$, <em>phase damping</em> tidak mengubah apa pun ($\mathbf{r}=(0,0,1)$ tetap murni), sedangkan depolarisasi $p=0{,}15$ menyusutkannya menjadi $(0,0,0{,}80)$ [S3]. Latihan: keadaan mana yang tidak berubah pada kanal depolarisasi? (jawaban: campuran maksimal $I/2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai definisi kanal standar [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kanal depolarisasi dengan <em>phase damping</em> murni.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Estimasi Jarak Dekoherensi dari Data Lebar Pita</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju dekoherensi maksimum yang diizinkan agar algoritma 100 langkah tetap memberi fidelitas $>0{,}90$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan ketaksamaan $e^{-t_{\text{tot}}/T_2}\ge 0{,}90$ terhadap $T_2$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Waktu total $t_{\text{tot}}=N_g t_g$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_2\ge\frac{t_{\text{tot}}}{-\ln(F_{\min})}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $N_g, t_g$, dan target fidelitas $F_{\min}$ untuk mencari spesifikasi $T_2$ minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $100$ langkah masing-masing $50$ ns ($t_{\text{tot}}=5\ \mu\text{s}$) dan $F_{\min}=0{,}90$, dibutuhkan $T_2\ge 5/0{,}1054\approx 47{,}4\ \mu\text{s}$ [S3]. Latihan: berapa $T_2$ minimum agar fidelitas mencapai $0{,}99$? (jawaban: $\approx 497\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model eksponensial sederhana tanpa koreksi galat.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendekatan linear tanpa mengecek $\ln(0{,}90)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan Konseptual yang Sering Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima miskonsepsi utama tentang dekoherensi yang kerap muncul di kuliah maupun artikel populer.</p>
  <details>
  <summary><h3>A. Mengira Decoherence Memerlukan Pengamat Sadar</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan bahwa setiap interaksi fisik tak terhindarkan (foton, udara, panas) sudah memicu dekoherensi tanpa kehadiran manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan contoh dekoherensi kosmik jauh sebelum kehidupan muncul [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi objektif fisik vs kesadaran subjektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat dekoherensi: $\langle E_1|E_0\rangle\to 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa tidak ada simbol 'pengamat sadar' di dalam Hamiltonian $H_{SE}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batuan bulan terus mengalami dekoherensi posisi oleh foton matahari baik saat diamati teleskop maupun tidak [S3]. Latihan: apakah dekoherensi tetap terjadi dalam ruang tertutup tanpa manusia? (jawaban: ya, selama ada partikel atau radiasi yang berinteraksi).</p>
  <h4>Batas Cakupan</h4>
  <p>Meluruskan miskonsepsi budaya populer.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjelaskan eksperimen celah ganda seolah elektron 'tahu' ada manusia yang menontonnya.</p>
  </details>
  <details>
  <summary><h3>B. Mengira Decoherence = Kolaps Tunggal Eksak</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ulang perbedaan antara diagonalitas matriks kerapatan tereduksi (<em>apparent collapse</em>) dan pemilihan satu hasil pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah evolusi uniter dapat mengubah superposisi menjadi satu keadaan murni tunggal [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Linearitas persamaan Schrödinger melarang kolaps sejati uniter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uniter: $U(\alpha|0\rangle+\beta|1\rangle)=\alpha U|0\rangle+\beta U|1\rangle$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekankan kembali peran dekoherensi sebagai penekan interferensi, bukan pemotong cabang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah alat hanya melihat subsistem $S$, hasil diagonal $\operatorname{diag}(|\alpha|^2,|\beta|^2)$ identik secara statistik dengan campuran klasik, walau di tingkat global kedua cabang tetap ada [S3]. Latihan: istilah apa yang tepat untuk hasil diagonalitas lokal? (jawaban: campuran semu / <em>improper mixture</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsisten dengan Bab 3.D dan Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah klaim berlebihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis di laporan bahwa dekoherensi menurunkan kolaps tunggal secara matematis murni.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap Decoherence Menghilangkan Efek Kuantum Total</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa struktur internal (energi diskrit, ikatan kimia, stabilitas atom) tetap kuantum meski posisi makroskopik terdekoherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan dekoherensi antar-posisi dari kuantisasi keadaan dasar atom [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Stabilitas atom, spektrum garis, dan superkonduktivitas tetap bertahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi internal: $\Delta E_{\text{atom}}\sim$ eV $\gg E_{\text{lingkungan}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tanyakan derajat kebebasan mana yang mengalami dekoherensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah keping logam di udara terdekoherensi dalam posisi pusat massanya, namun sifat konduktivitas listrik dan kerapatan padatnya tetap murni konsekuensi mekanika kuantum (statistik Fermi) [S1]. Latihan: mengapa dekoherensi tidak membuat elektron jatuh ke inti atom? (jawaban: karena keadaan dasar $1s$ adalah eigen energi stabil terendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi konseptual penting.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dunia klasik berarti konstanta Planck menjadi nol di semua skala.</p>
  </details>
  <details>
  <summary><h3>D. Mengira Semua Lingkungan Mempercepat Disipasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dephasing murni ($\sigma_z$ kopling) menghancurkan koherensi tanpa mengubah energi rata-rata sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan $[H_S, H_{SE}]=0$ (dephasing murni) dari $[H_S, H_{SE}]\neq 0$ (relaksasi energi) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kekekalan energi $\langle H_S\rangle$ pada <em>phase damping</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{d\langle H_S\rangle}{dt}=0$ bila $[H_S, H_{SE}]=0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa komutator antara Hamiltonian sistem dan interaksi untuk mengetahui apakah energi berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fluktuasi medan magnet sejajar $z$ pada qubit spin $\omega_0\sigma_z/2$ mengacak fase tanpa pernah membalik populasi $|0\rangle\leftrightarrow|1\rangle$ [S3]. Latihan: apakah $T_1$ terbatas pada dephasing murni ideal? (jawaban: tidak, $T_1\to\infty$ sementara $T_2$ terbatas).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 1.D dan Bab 4.A.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan analisis $T_1$ vs $T_2$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $\langle E\rangle$ konstan maka tidak ada interaksi dengan lingkungan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Kewarasan Argumen Decoherence</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 pertanyaan cek untuk menguji ketepatan argumen dekoherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan cek: (1) sistem &amp; lingkungan jelas, (2) basis pointer state disebut, (3) $\tau_D$ dihitung, (4) beda $T_1$ vs $T_2$, (5) batas interpretasi diakui [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 5 langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat argumen lengkap: identitas $H_{SE}$ + skala $\tau_D$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan checklist ini sebelum menuliskan kesimpulan esai atau eksperimen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argumen 'objek ini terlalu besar sehingga runtuh sendiri' gagal di poin (1), (2), dan (3). Latihan: poin mana yang sering dilupakan oleh buku populer? (jawaban: poin 5, pengakuan batas antara <em>apparent</em> vs <em>true collapse</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat evaluasi mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan terpadu Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dekoherensi secara kualitatif tanpa menyebutkan Hamiltonian interaksi atau skala waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima paket latihan numerik lengkap beserta kunci jawaban eksplisit yang merangkum seluruh topik utama Buku 04.</p>
  <details>
  <summary><h3>A. Latihan 1: Matriks Kerapatan, Kemurnian, dan Entropi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kemurnian, nilai eigen, dan ekspektasi $\langle\sigma_x\rangle$ pada qubit terdekoherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis $\rho=\begin{pmatrix}0{,}6 & 0{,}2 \\ 0{,}2 & 0{,}4\end{pmatrix}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\gamma=\operatorname{Tr}(\rho^2)$ dan $\langle A\rangle=\operatorname{Tr}(\rho A)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_\pm=\frac{1\pm\sqrt{(0{,}2)^2+4(0{,}2)^2}}{2}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\gamma$, $\langle\sigma_z\rangle$, $\langle\sigma_x\rangle$, dan nilai eigen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\gamma=0{,}36+0{,}16+0{,}08=0{,}60$ (campuran); $\langle\sigma_z\rangle=0{,}20$; $\langle\sigma_x\rangle=0{,}40$; nilai eigen $\lambda_\pm\approx 0{,}724$ dan $0{,}276$ [S3]. Latihan: apakah $\rho$ tersebut bisa merupakan keadaan murni? (jawaban: tidak, karena $\gamma=0{,}60<1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dimensi qubit $2\times 2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung kuadrat matriks saat mencari $\operatorname{Tr}(\rho^2)$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Jejak Parsial dan Faktor Tumpang Tindih Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\rho_S$ untuk $|\Psi_{SE}\rangle=0{,}6|0\rangle|E_0\rangle+0{,}8|1\rangle|E_1\rangle$ dengan $\langle E_1|E_0\rangle=0{,}5$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan elemen diagonal, luar-diagonal, dan kemurnian [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan rumus jejak parsial Bab 3.B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{00}=0{,}36;\quad \rho_{11}=0{,}64;\quad \rho_{01}=(0{,}6)(0{,}8)(0{,}5)=0{,}24$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks $2\times 2$ lalu hitung $\operatorname{Tr}(\rho_S^2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\rho_S=\begin{pmatrix}0{,}36 & 0{,}24 \\ 0{,}24 & 0{,}64\end{pmatrix}$ dan kemurnian $=0{,}36^2+0{,}64^2+2(0{,}24)^2=0{,}1296+0{,}4096+0{,}1152=0{,}6544$ [S3]. Latihan: berapa $\rho_{01}$ bila lingkungan menjadi ortogonal penuh ($\langle E_1|E_0\rangle=0$)? (jawaban: $0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tumpang tindih real.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien $\alpha\beta^*$ dengan faktor $\langle E_1|E_0\rangle$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Visibilitas Frinji dan Waktu Decoherence</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\tau_D$ dan prediksi visibilitas pada waktu mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan $V(0)=0{,}90$ dan $V(4\ \mu\text{s})=0{,}30$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Model eksponensial $V(t)=V_0 e^{-t/\tau_D}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_D=\frac{4\ \mu\text{s}}{\ln(0{,}90/0{,}30)}=\frac{4}{\ln 3}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\tau_D$ lalu evaluasi $V(8\ \mu\text{s})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\tau_D\approx 3{,}64\ \mu\text{s}$; pada $t=8\ \mu\text{s}$, visibilitas turun faktor $3$ lagi menjadi $V=0{,}10$ [S1]. Latihan: bila $D=0{,}80$ pada interferometer, berapa visibilitas maksimum yang diizinkan? (jawaban: $\sqrt{1-0{,}64}=0{,}60$).</p>
  <h4>Batas Cakupan</h4>
  <p>Peluruhan eksponensial murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.E dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai basis logaritma 10.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Kucing Schrödinger di Rongga dan Keadaan GHZ</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu dekoherensi keadaan kucing $\bar{n}=8$ foton dan keadaan GHZ 5-qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Rongga memiliki $\tau_{\text{cav}}=200\ \mu\text{s}$; qubit tunggal memiliki $T_2=50\ \mu\text{s}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kucing: $\tau_D\approx\tau_{\text{cav}}/(4\bar{n})$; GHZ: $T_{2,\text{GHZ}}=T_2/N$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_{D,\text{kucing}}\approx\frac{\tau_{\text{cav}}}{4\bar{n}}$; $T_{2,\text{GHZ}}=\frac{T_2}{N}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua waktu dekoherensi secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $\tau_{D,\text{kucing}}=200/32=6{,}25\ \mu\text{s}$; $T_{2,\text{GHZ}}=50/5=10{,}0\ \mu\text{s}$ [S3]. Latihan: jika $\bar{n}$ dinaikkan ke 25 foton, berapa $\tau_{D,\text{kucing}}$? (jawaban: $2{,}0\ \mu\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan dephasing fase lokal independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 9.B dan Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $4\bar{n}$ untuk pemisahan fase penuh $\Delta\phi=\pi$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Koreksi Galat 3-Qubit dan Batas Landauer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang galat logis dan kalor penghapusan informasi pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Diberikan $p=0{,}02$ (2%) dan suhu $T=300$ K [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $P_L=3p^2-2p^3$ dan $Q_{\min}=k_B T\ln 2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P_L=3(0{,}02)^2-2(0{,}02)^3$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi galat logis dan bandingkan terhadap $p$ awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $P_L=0{,}0012-0{,}000016=0{,}001184$ ($\approx 0{,}12\%$, membaik $\approx 17\times$!); $Q_{\min}=2{,}87\times 10^{-21}$ J [S3]. Latihan: berapa $P_L$ jika $p=0{,}05$? (jawaban: $0{,}00725$, atau $0{,}725\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model galat independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 10.D dan Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa suku koreksi $-2p^3$ atau mengira perbaikan bekerja di $p>0{,}5$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rangkuman Rumus Kunci dan Glosarium Istilah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun persamaan inti dekoherensi serta glosarium istilah resmi Bahasa Indonesia–Inggris.</p>
  <details>
  <summary><h3>A. Lembar Rumus Ringkas Decoherence</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun persamaan inti dari matriks kerapatan, jejak parsial, waktu dekoherensi, dan batas Landauer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rumus ukuran koherensi dari laju peluruhan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>$\operatorname{Tr}(\rho^2)$, $S(\rho)$, $\langle A\rangle=\operatorname{Tr}(\rho A)$, $\rho_S=\operatorname{Tr}_E(\rho_{SE})$, $V(t)$, $P_L$, $Q_{\min}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{01}(t)=\rho_{01}(0)\langle E_1(t)|E_0(t)\rangle$; $\tau_R/\tau_D\approx(\Delta x/\lambda_{\text{th}})^2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar ini sebagai panduan cepat saat meninjau eksperimen atau ujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa cepat kemurnian campuran maksimal $d=2$ adalah $1/2$ dan entropinya $1$ bit [S3]. Latihan: apa syarat komutasi <em>pointer state</em>? (jawaban: $[H_{SE}, \Pi_n]=0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan penurunan rinci di bab isi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus <em>pure state</em> $|\psi\rangle$ saat sistem sudah terbelit dengan lingkungan.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah baku agar konsisten saat merujuk jurnal fondasi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan <em>decoherence</em>, <em>einselection</em>, <em>pointer state</em>, <em>partial trace</em>, dan <em>quantum Darwinism</em> [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Dekoherensi, seleksi lingkungan, keadaan penunjuk, jejak parsial, matriks kerapatan tereduksi, campuran semu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: istilah baku — <em>istilah Inggris</em> — definisi singkat [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan glosarium secara konsisten dalam naskah buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>improper mixture</em> dipadankan dengan campuran semu (campuran akibat jejak parsial keterikatan). Latihan: apa padanan Inggris untuk 'tapisan prediktabilitas'? (jawaban: <em>predictability sieve</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seluruh bab buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan <em>decoherence</em> menjadi 'keruntuhan'.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menilai penguasaan lima keterampilan inti sebelum melanjutkan ke `Buku 05`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek penguasaan perhitungan $\rho_S$, $\operatorname{Tr}(\rho^2)$, $\tau_D$, <em>pointer states</em>, dan batas interpretasi [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 latihan Bab 15 terjawab benar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor = jumlah soal Bab 15 benar (0–5) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi bab terkait bila masih bingung membedakan dekoherensi dan kolaps sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika masih keliru di perhitungan $\operatorname{Tr}_E$, ulangi Bab 3.B dan Bab 13.A. Latihan: konsep mana yang paling penting untuk memahami eksperimen <em>cavity QED</em> Buku 05? (jawaban: keadaan koheren dan faktor dekoherensi kucing Bab 7.A dan 9.B).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri non-formal.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke teori kuantum terbuka tanpa mantap pada matriks kerapatan $2\times 2$.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi Cepat Orde Waktu Decoherence</h3></summary>
  <p><strong>Catatan:</strong> Merangkum skala khas $\tau_D$ dari atom dalam UHV hingga benda makroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan orde besar waktu hidup koherensi lintas skala massa dan tekanan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Ion UHV ($\sim 1$ s), superkonduktor ($\sim 100\ \mu\text{s}$), fulerena ($10^{-3}$ s di vakum), debu $10\ \mu\text{m}$ ($<10^{-6}$ s di cahaya matahari).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang orde: dari $10^0$ s turun hingga $<10^{-30}$ s [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk memeriksa kewarasan angka saat memodelkan sistem baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhatikan jarak lebih dari 30 orde magnitudo antara ion terisolasi dan butir debu di udara terbuka [S3]. Latihan: mengapa debu makroskopik tidak memperlihatkan frinji celah ganda? (jawaban: karena $\tau_D$ jauh lebih kecil daripada waktu terbang melintasi celah).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka orde magnitudo representatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal satu angka $\tau_D$ tanpa memperhatikan tekanan dan $\Delta x$.</p>
  </details>
  <details>
  <summary><h3>E. Tiga Proyek Analisis Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyarankan tiga mini-proyek komputasi/analitik sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat plot peluruhan kemurnian, visibilitas interferometer, dan perbandingan kode koreksi galat [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Proyek 1: kurva $\operatorname{Tr}(\rho^2)$ vs $r$; Proyek 2: perbandingan $P_L(p)$ vs $p$; Proyek 3: estimasi $\tau_D$ C$_{60}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target luaran: catatan analisis 2 halaman dengan grafik dan kesimpulan fisik [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu proyek sesuai minat (fondasi, informasi kuantum, atau eksperimen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Proyek 2, plot $P_L=3p^2-2p^3$ dan $y=p$ dari $p=0$ hingga $0{,}6$ untuk memverifikasi titik potong di $p=0{,}50$ [S3]. Latihan: pada rentang mana $P_L<p$? (jawaban: $0<p<0{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek edukatif mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi kuantitatif pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar grafik tanpa menjelaskan arti fisis titik potong.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jembatan Menuju Kuantum Terbuka dan Komputasi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengantar pembaca ke dua jalur lanjutan utama: mekanika kuantum terbuka (matematis) dan koreksi galat kuantum (terapan).</p>
  <details>
  <summary><h3>A. Jalur Teoretis: Persamaan Master Lindblad (Pratinjau)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung bentuk skematis evolusi waktu $\rho$ tanpa menurunkannya secara penuh (milik rumpun Metode Hampiran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali suku evolusi uniter ($-i[H,\rho]/\hbar$) dan suku disipator ($\mathcal{D}[\rho]$) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Generator Lindblad; operator lompatan (<em>jump operator</em>) $L_k$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{d\rho}{dt}=-\frac{i}{\hbar}[H,\rho]+\sum_k\left(L_k\rho L_k^\dagger-\frac{1}{2}\{L_k^\dagger L_k,\rho\}\right)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi makna masing-masing suku secara kualitatif sebelum mempelajarinya formal di rumpun lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>phase damping</em> murni, operator lompatan sebanding dengan matriks Pauli $\sigma_z$ [S3]. Latihan: suku mana yang menghilang jika sistem terisolasi sempurna? (jawaban: seluruh suku penjumlahan $L_k$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pratinjau; derivasi lengkap berada di rumpun Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan awal Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguraikan penurunan Born–Markov lengkap di buku pengantar fondasi.</p>
  </details>
  <details>
  <summary><h3>B. Jalur Terapan: Dari Dekoherensi ke Kode Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas galat $p$ akibat dekoherensi dengan kebutuhan arsitektur komputer kuantum toleran galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep ambang galat (<em>fault-tolerance threshold</em>) $\sim 1\%$ [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kode permukaan (<em>surface code</em>); overhead ratusan hingga ribuan qubit fisik per qubit logis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat skala: $p_{\text{fisik}}<p_{\text{th}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bagaimana menurunkan laju dekoherensi memotong jumlah qubit fisik secara drastis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $p_{\text{fisik}}$ sudah berada jauh di bawah ambang $1\%$, memperluas jarak kode $d$ menekan galat logis secara eksponensial [S3]. Latihan: apa yang terjadi jika $p_{\text{fisik}}>p_{\text{th}}$? (jawaban: menambah qubit fisik justru memperburuk galat total).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibahas mendalam pada rumpun Informasi Kuantum dan Komputasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan silang dalam cabang 04. Fisika Kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah jumlah qubit fisik selalu menurunkan galat meski $p>p_{\text{th}}$.</p>
  </details>
  <details>
  <summary><h3>C. Metrologi Kuantum dan Batas Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dekoherensi membatasi keunggulan sensor terbelit (GHZ) dibanding batas kuantum standar (SQL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan skala sensitivitas $1/\sqrt{N}$ (SQL) vs $1/N$ (Heisenberg) [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kerentanan keadaan GHZ terhadap dephasing (Bab 13.C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SQL: $\Delta\phi\propto N^{-1/2}$; Heisenberg ideal: $\Delta\phi\propto N^{-1}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bagaimana dekoherensi lokal mengubah skala Heisenberg kembali mendekati SQL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dephasing menggerogoti GHZ $N$-qubit sebesar $e^{-Nt/T_2}$, waktu ukur optimal harus diperpendek menjadi $t_{\text{opt}}=T_2/(2N)$ sehingga keunggulannya tereduksi menjadi faktor konstan [S3]. Latihan: berapa faktor peningkatan ideal GHZ 100-qubit tanpa dekoherensi dibanding SQL? (jawaban: $10\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ulasan singkat sebagai wawasan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitannya dengan Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sensor kuantum selalu mencapai batas $1/N$ di lingkungan nyata berderau.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Numerik Sederhana di Komputer Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gagasan implementasi simulasi qubit $2\times 2$ yang mengalami <em>phase damping</em> dengan matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pseudokode iterasi $\rho(t+\Delta t)$ menggunakan operator Kraus [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Inisialisasi $\rho_0$, definisi matriks $E_0,E_1$, loop update $\sum E_k\rho E_k^\dagger$, cetak $\operatorname{Tr}(\rho^2)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{n+1}=E_0\rho_n E_0^\dagger + E_1\rho_n E_1^\dagger$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi di setiap iterasi bahwa jejak $\operatorname{Tr}(\rho_n)=1$ dan matriks tetap positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $p=0{,}01$ per langkah, setelah $100$ langkah elemen $\rho_{01}$ meluruh menjadi $0{,}99^{50}\approx 0{,}605$ kali nilai awal [S3]. Latihan: jika $\operatorname{Tr}(\rho_n)$ menyimpang dari 1, apa yang salah? (jawaban: syarat kelengkapan $\sum E_k^\dagger E_k=I$ tidak terpenuhi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kerangka logika tanpa pustaka eksternal khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong eksplorasi mandiri pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil konjugat transpos ($\dagger$) pada sisi kanan operator Kraus.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kaitan Lintas Cabang 04. Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 04 terhadap rumpun Informasi Kuantum dan Metode Hampiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan topik mana yang dibahas di setiap rumpun [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Fondasi (Buku 04–06), Informasi Kuantum (Buku 08+), Metode Hampiran (kuantum terbuka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta cabang 04. Fisika Kuantum [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta ini untuk memilih urutan bacaan seri sesuai target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah memahami dekoherensi di Buku 04, pembaca yang tertarik komputasi kuantum dapat langsung menuju Buku 08 [S3]. Latihan: rumpun mana yang membahas penurunan matematis lengkap persamaan master kuantum terbuka? (jawaban: rumpun Metode Hampiran dan Aplikasi Mekanika Kuantum).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga struktur keseluruhan bidang 03. FISIKA.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur cakupan lintas rumpun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Estafet ke Buku 05, dan Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum pesan utama dekoherensi, transisi ke eksperimen landmark `Buku 05`, serta pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Sintesis Utama: Dunia Klasik yang Muncul dari Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah dari Bab 1 hingga Bab 17 dalam satu narasi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan keterikatan lingkungan, <em>pointer states</em>, dan lenyapnya interferensi makroskopik [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pilar: jejak parsial ($\rho_S$), seleksi lingkungan ($[H_{SE},\Pi_n]=0$), dan skala waktu $\tau_D$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur: $H_{\text{tot}}\to|\Psi_{SE}\rangle\to\rho_S\to$ basis klasik efektif [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rangkuman ini sebagai bahan presentasi atau tinjauan akhir buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jembatan kuantum–klasik tidak memerlukan dua set hukum fisika terpisah, melainkan analisis interaksi sistem dengan lingkungannya [S3]. Latihan: sebutkan satu besaran kuantitatif terpenting untuk menilai apakah interferensi masih tampak (jawaban: visibilitas $V$ atau perbandingan $t_{\text{exp}}/\tau_D$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup isi inti Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dunia klasik terpisah sepenuhnya dari hukum kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Estafet ke Buku 05 (Eksperimen Landmark)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani pembaca menuju seri eksperimen nyata mulai dari sinar katoda, celah ganda, Davisson–Germer, hingga <em>cavity QED</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana konsep Buku 04 diuji pada eksperimen Buku 05 [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>Buku 05 mengulas sisi historis, prosedur fisis, dan data eksperimental landmark.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet: Buku 04 (Decoherence) $\to$ Buku 05 (Eksperimen Landmark) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan pemahaman tentang visibilitas frinji dan keadaan koheren sebelum membuka Buku 05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: eksperimen kucing Schrödinger rongga yang disentuh singkat di Bab 9.B akan diulas utuh dalam konteks <em>cavity QED</em> di Buku 05 [S2]. Latihan: eksperimen mana di Buku 05 yang membuktikan sifat gelombang elektron pertama kali pada kristal nikel? (jawaban: Davisson–Germer).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengambil alih materi Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Penanda kelanjutan rumpun Fondasi Kuantum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Buku 05 hanya mengulang matematika matriks kerapatan.</p>
  </details>
  <details>
  <summary><h3>C. Pratinjau Buku 06 (Kuantum Gravitasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung sekilas kaitan masa depan antara masalah pengukuran/dekoherensi dengan gravitasi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan peran dekoherensi gravitasional (hipotesis Diósi–Penrose) sebagai topik diskusi terbuka [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Skala Planck; pertanyaan apakah ruang-waktu ikut mengalami superposisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta rumpun: Buku 04 $\to$ Buku 05 $\to$ Buku 06 [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Posisikan dekoherensi gravitasional sebagai hipotesis riset terbuka yang belum terbukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apakah dua posisi massa makroskopik menimbulkan kelengkungan ruang-waktu yang berdekoherensi sendiri masih diuji eksperimental [S3]. Latihan: apakah efek dekoherensi lingkungan standar sudah terbukti secara eksperimental? (jawaban: ya, sangat mapan).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pratinjau singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur teori gravitasi kuantum spekulatif dengan dekoherensi standar.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Urutan Baca Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan membaca buku teks primer bagi mahasiswa S1 dan S2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjuk bab relevan pada [S1], [S2], dan [S3] sesuai kebutuhan kedalaman [S1][S2][S3].</p>
  <h4>Poin bahasan</h4>
  <p>[S1] untuk intuisi interferensi &amp; pengukuran; [S2] untuk matriks kerapatan &amp; teori momentum sudut; [S3] untuk kanal kuantum, Kraus, dan koreksi galat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan disarankan: [S1] $\to$ [S2] $\to$ [S3] [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari bab formalisme dasar sebelum masuk bab 8 [S3] tentang <em>quantum noise</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguasai kanal <em>phase damping</em>, <em>bit-flip</em>, dan depolarisasi secara matematis lengkap, baca Bab 8 pada [S3]. Latihan: buku mana yang paling cocok untuk mengulang teorema Ehrenfest? (jawaban: [S1] Griffiths &amp; Schroeter).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbasis edisi terbaru yang terverifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca studi lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membaca makalah riset teknis tanpa menguasai notasi matriks kerapatan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mencantumkan tiga buku teks utama terverifikasi sebagai tulang punggung seluruh Buku 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keterlacakan bibliografis seluruh rujukan [S1]–[S3] [S1][S2][S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tiga edisi standar Cambridge University Press.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka: [S1] ISBN <code>978-1-107-18963-8</code>; [S2] ISBN <code>978-1-108-47322-4</code>; [S3] ISBN <code>978-1-107-00217-3</code> [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar pustaka ini sebagai acuan resmi penyusunan naskah buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh definisi matriks kerapatan dan entropi von Neumann merujuk konvensi standar [S2] dan [S3]. Latihan: sebutkan penerbit ketiga buku rujukan utama tersebut (jawaban: Cambridge University Press).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat sumber yang benar-benar disitasi di dalam berkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nomor ISBN atau tahun terbit yang tidak terverifikasi.</p>
  </details>
</details>
