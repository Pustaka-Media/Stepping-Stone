<h1>Dimensi dan Kesamaan: Analisis Dimensi dan Bilangan Tak Berdimensi</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Prinsip analisis dimensi (Buckingham Pi); bilangan tak berdimensi utama: Reynolds, Froude, Mach, Weber, Euler — makna fisik dan kapan dipakai; model dan prototipe: hukum kesamaan (dynamic similitude) dan skala pengujian; penggunaan analisis dimensi untuk mengurangi variabel eksperimen. TIDAK membahas desain eksperimen statistik penuh (milik bidang 01 MATEMATIKA), tidak membahas CFD validasi mendalam (milik Buku 12 (Konversi Energi dan Termofluida)), dan tidak membahas pengujian model kapal dan pesawat penuh (di luar cakupan seri ini).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> Buckingham, E. (1914), <em>On Physically Similar Systems; Illustrations of the Use of Dimensional Equations</em>, Physical Review, 4(4), 345–376, DOI: 10.1103/PhysRev.4.345; Rayleigh, Lord (1915), <em>The Principle of Similitude</em>, Nature, 95, 66–68; Bridgman, P. W. (1922), <em>Dimensional Analysis</em>, Yale University Press; Barenblatt, G. I. (1996), <em>Scaling, Self-Similarity, and Intermediate Asymptotics</em>, Cambridge University Press, ISBN 978-0-521-43522-2; White, F. M., &amp; Xue, H. (2022), <em>Fluid Mechanics</em> (ed. ke-9), McGraw-Hill, ISBN 978-1-260-25831-8; Gerhart, P. M., Gerhart, A. L., &amp; Hochstein, J. I. (2018), <em>Munson, Young and Okiishi's Fundamentals of Fluid Mechanics</em> (ed. ke-8), John Wiley &amp; Sons, ISBN 978-1-119-54799-0; Çengel, Y. A., &amp; Cimbala, J. M. (2024), <em>Fluid Mechanics: Fundamentals and Applications</em>, McGraw-Hill Education, ISBN 978-1-264-85842-2; ISO 80000-1:2022, <em>Quantities and units — Part 1: General</em>.</p>

<details>
<summary><h2>Bab 1: Sistem Besaran, Dimensi, dan Homogenitas Dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fondasi sistem besaran fisik ISQ/SI (ISO 80000-1:2022), representasi dimensi MLT dan FLT, serta hukum homogenitas dimensi yang menopang seluruh analisis dimensi mekanika fluida.</p>

  <details>
  <summary><h3>A. Kerangka ISQ dan tujuh besaran pokok dalam rekayasa fluida</h3></summary>
  <p><strong>Catatan:</strong> Membedakan besaran pokok, besaran turunan, dan satuan menurut ISO 80000-1:2022.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap variabel mekanika fluida ke dalam basis dimensi ISQ dan menuliskan satuannya secara koheren.</p>
  <h4>Poin bahasan</h4><p>Konsep besaran vs satuan; basis tujuh besaran pokok ISQ ($L, M, T, I, \Theta, N, J$); pengurangan menjadi empat dimensi termomekanik ($M, L, T, \Theta$) untuk fluida; satuan turunan SI koheren (Pa, N, J, W) tanpa faktor konversi.</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran $Q = \{Q\}[Q]$ dengan nilai numerik $\{Q\}$ dan satuan $[Q]$. Dimensi besaran ditulis $\operatorname{dim}(Q) = L^{\alpha} M^{\beta} T^{\gamma} \Theta^{\delta}$ (ISO 80000-1:2022). Notasi SI: massa $\text{kg}$, panjang $\text{m}$, waktu $\text{s}$, temperatur $\text{K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap variabel dalam persamaan -> ekspresikan satuan SI dalam satuan pokok ($\text{kg}, \text{m}, \text{s}, \text{K}$) -> ganti simbol satuan dengan simbol dimensi ($M, L, T, \Theta$). Koherensi mensyaratkan faktor pengali numerik sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji tekanan $p$: $\text{Pa} = \text{N/m}^2 = (\text{kg}\cdot\text{m}/\text{s}^2)/\text{m}^2 = \text{kg}/(\text{m}\cdot\text{s}^2)$, sehingga $\operatorname{dim}(p) = M L^{-1} T^{-2}$. Latihan: turunkan dimensi dan satuan SI pokok untuk viskositas kinematik $\nu$, tegangan permukaan $\sigma$, dan daya pompa $\dot{W}$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada besaran mekanik dan termal dasar; besaran elektromagnetik (MHD) dan fotometrik tidak dimasukkan. Rujukan utama: ISO 80000-1:2022 dan White & Xue (2022).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk Subbab 1B (MLT vs FLT) dan Bab 3 (matriks dimensi).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah 'dimensi' (sifat fisik) dengan 'satuan' (skala ukur), atau memasukkan awalan kilo-/mili- ke dalam ekspresi dimensi.</p>
  </details>

  <details>
  <summary><h3>B. Sistem dimensi MLT dan FLT serta konversi eksponen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ekuivalensi dua basis dimensi rekayasa utama: massa-panjang-waktu dan gaya-panjang-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi ekspresi dimensi antara sistem $MLT$ dan $FLT$ tanpa kesalahan tanda eksponen.</p>
  <h4>Poin bahasan</h4><p>Basis absolut $MLT$ vs basis gravitasi/rekayasa $FLT$; hukum kedua Newton sebagai jembatan $F = MLT^{-2}$; tabel perbandingan eksponen densitas, viskositas dinamik, tegangan geser, dan daya; keuntungan $FLT$ pada masalah gaya fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan konversi: $M = F L^{-1} T^2$ dan $F = M L T^{-2}$. Densitas $\rho$: $[\rho]_{MLT} = M L^{-3}$ menjadi $[\rho]_{FLT} = F L^{-4} T^2$. Viskositas dinamik $\mu$: $[\mu]_{MLT} = M L^{-1} T^{-1} = F L^{-2} T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ekspresi dalam $MLT$ -> substitusi $M \leftarrow F L^{-1} T^2$ -> gabungkan eksponen $L$ dan $T$ -> verifikasi balik dengan $F \leftarrow M L T^{-2}$ untuk memastikan kesamaan identitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi momentum $\dot{m}V$ (laju momentum): $[\dot{m}V]_{MLT} = (M T^{-1})(L T^{-1}) = M L T^{-2}$. Substitusi $M = F L^{-1} T^2$ menghasilkan $F^1 L^0 T^0 = F$. Latihan: konversikan energi spesifik $e = p/\rho + V^2/2$ ke sistem $FLT$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem satuan British Engineering (slug, lbf, ft) secara mendalam; konversi numerik $g_c$ hanya disinggung sebatas konteks historis Munson et al. (2018).</p>
  <h4>Keterkaitan</h4><p>Membangun langsung dari Subbab 1A; dipakai pada metode variabel berulang di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $M$ dan $F$ secara bersamaan dalam satu matriks dimensi tanpa menambahkan persamaan relasi Newton.</p>
  </details>

  <details>
  <summary><h3>C. Katalog dimensi besaran fundamental mekanika fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun dimensi seluruh besaran geometrik, kinematik, dinamik, dan sifat fluida standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi dimensi yang tepat bagi variabel aliran sebelum menyusun matriks Buckingham Pi.</p>
  <h4>Poin bahasan</h4><p>Besaran geometrik ($L, D, A, \mathcal{V}, \varepsilon$); kinematik ($V, a, Q, \omega, f, \dot{\gamma}$); dinamik ($F, \tau, p, \Delta p, \dot{W}$); sifat fluida ($\rho, \mu, \nu, \sigma, E_v, c_p, k$); sudut bidang dan sudut ruang sebagai besaran tak berdimensi bersatuan rad/sr.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser $[\tau] = M L^{-1} T^{-2}$; laju regangan geser $[\dot{\gamma}] = T^{-1}$; viskositas dinamik $[\mu] = [\tau]/[\dot{\gamma}] = M L^{-1} T^{-1}$; tegangan permukaan $[\sigma] = F/L = M T^{-2}$; modulus curah $[E_v] = M L^{-1} T^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan variabel ke kategori geometrik/kinematik/dinamik/sifat -> turunkan masing-masing dari hukum definisinya (mis. $\tau = \mu\,du/dy$, $p = F/A$) -> cek duplikasi dimensi antar-variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: dari hukum Newton viskositas $\tau = \mu (du/dy)$, $\operatorname{dim}(\mu) = (M L^{-1} T^{-2})/(L T^{-1}/L) = M L^{-1} T^{-1}$. Latihan: buktikan bahwa $\operatorname{dim}(\nu) = \operatorname{dim}(\mu/\rho) = L^2 T^{-1}$ dan setara difusivitas momentum.</p>
  <h4>Batas Cakupan</h4><p>Sifat fluida dibatasi pada fluida Newtonian isotropik; parameter reologi non-Newtonian ($n, K$ power-law) dibatasi sebagai pengantar singkat di Bab 7. Rujukan: ISO 80000-1:2022; White & Xue (2022), bab 1; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Menjadi tabel acuan utama bagi Bab 3, Bab 5, dan Bab 6. Rujukan: Çengel & Cimbala (2024).</p>
  <h4>Kesalahan umum</h4><p>Menulis dimensi tegangan permukaan $\sigma$ sebagai $M L^{-1} T^{-2}$ (tertukar dengan tekanan/tegangan geser).</p>
  </details>

  <details>
  <summary><h3>D. Prinsip homogenitas dimensi Fourier</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat keharusan bahwa setiap suku yang dijumlahkan, dikurangkan, atau disamakan dalam persamaan fisik harus berdimensi identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendeteksi kesalahan aljabar atau konversi dalam persamaan fluida melalui uji homogenitas suku demi suku.</p>
  <h4>Poin bahasan</h4><p>Pernyataan prinsip homogenitas dimensi (Fourier, 1822; dikutip Bridgman, 1922); aturan argumen fungsi transenden ($\sin, \cos, \exp, \ln$) wajib tak berdimensi; perbedaan persamaan homogen dimensi vs korelasi empiris spesifik-satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A + B = C - D$, wajib $[A] = [B] = [C] = [D]$. Argumen fungsi $f(x)$ dengan $f \in \{\exp, \ln, \sin, \cos\}$ harus memenuhi $[x] = 1$ (dimensi $M^0 L^0 T^0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah persamaan menjadi suku penjumlahan/pengurangan terpisah -> evaluasi dimensi tiap suku dalam $MLT$ -> periksa argumen logaritma/eksponensial -> tandai suku yang tidak cocok atau konstanta tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa persamaan Bernoulli: $p + \frac{1}{2}\rho V^2 + \rho g z = C$. Suku $[p] = M L^{-1} T^{-2}$, $[\rho V^2] = (M L^{-3})(L^2 T^{-2}) = M L^{-1} T^{-2}$, $[\rho g z] = (M L^{-3})(L T^{-2})(L) = M L^{-1} T^{-2}$. Ketiganya homogen. Latihan: cek homogenitas persamaan Poiseuille $\Delta p = 128\mu L Q/(\pi D^4)$.</p>
  <h4>Batas Cakupan</h4><p>Homogenitas dimensi adalah syarat perlu, bukan syarat cukup: faktor numerik ($1/2, \pi, 128$) dan tanda positif/negatif tidak dapat dideteksi lewat uji dimensi saja. Rujukan: ISO 80000-1:2022; White & Xue (2022), bab 1; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Mendasari perumusan fungsi tak berdimensi pada Bab 4 (Teorema Buckingham Pi).</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan yang homogen dimensi otomatis benar secara fisis dan akurat secara numerik.</p>
  </details>

  <details>
  <summary><h3>E. Konstanta berdimensi, konstanta universal, dan korelasi empiris</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konstanta tak berdimensi murni dari konstanta berdimensi seperti $g$, $R_u$, atau koefisien rumus empiris Hazen-Williams.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi risiko tersembunyi ketika menggunakan korelasi empiris yang tidak homogen dimensi.</p>
  <h4>Poin bahasan</h4><p>Konstanta geometrik/numerik ($\pi, 4/3, 1/2$); konstanta fisika berdimensi ($g = 9{,}81\,\text{m/s}^2$, $R_u = 8{,}314\,\text{J/(mol}\cdot\text{K)}$); korelasi empiris spesifik-satuan (mis. rumus debit weir $Q = 1{,}84 B H^{3/2}$ dalam SI).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $Q = C_e B H^{3/2}$: $[Q] = L^3 T^{-1}$ sementara $[B H^{3/2}] = L^{5/2}$, sehingga $[C_e] = L^{1/2} T^{-1}$. Nilai numerik $1{,}84$ bergantung penuh pada satuan $\text{m}$ dan $\text{s}$ serta mengandung $\sqrt{g}$ secara implisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap angka di luar $\pi$ atau bilangan bulat kecil dalam rumus rekayasa -> bagi dimensi ruas kiri dengan ruas kanan -> jika hasilnya bukan $1$, nyatakan dimensi tersembunyi dan satuan yang diwajibkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Analisis rumus weir Francis dalam SI: $Q = 1{,}84 B H^{3/2}$ berasal dari $\frac{2}{3} C_d \sqrt{2g} B H^{3/2}$. Dengan $C_d \approx 0{,}62$ dan $g = 9{,}81\,\text{m/s}^2$, diperoleh $\frac{2}{3}(0{,}62)\sqrt{19{,}62} = 1{,}831 \approx 1{,}84\,\text{m}^{1/2}/\text{s}$. Latihan: identifikasi dimensi tersembunyi pada rumus Manning $V = (1/n) R_h^{2/3} S_0^{1/2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan konstanta dasar fisika modern atau definisi SI pasca-2019 secara metrologis kuantum. Rujukan: ISO 80000-1:2022; White & Xue (2022), bab 1; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1D dan mencegah salah memasukkan konstanta tersembunyi ke Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai numerik koefisien empiris dari buku bersatuan kaki-detik (BG) langsung ke perhitungan satuan SI.</p>
  </details>

  <details>
  <summary><h3>F. Prosedur audit dimensi cepat dalam perhitungan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Merancang daftar langkah verifikasi dimensi praktis untuk memo perhitungan, kode komputasi, dan persamaan turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pemeriksaan dimensi otomatis maupun manual sebelum memvalidasi hasil perhitungan numerik.</p>
  <h4>Poin bahasan</h4><p>Strategi pengecekan baris demi baris; pengujian batas satuan (unit testing dengan pustaka dimensi); deteksi ketidakkonsistenan faktor konversi $\text{bar}$–$\text{Pa}$ atau $\text{cP}$–$\text{Pa}\cdot\text{s}$; dokumentasi satuan eksplisit di sebelah setiap variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi wajib fluida: $1\,\text{bar} = 10^5\,\text{Pa}$; $1\,\text{cP} = 10^{-3}\,\text{Pa}\cdot\text{s}$; $1\,\text{cSt} = 10^{-6}\,\text{m}^2/\text{s}$. Kesalahan faktor $10^3$ pada $\mu$ menggeser $\mathrm{Re}$ tiga orde besaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat satuan input; 2) konversi semua ke SI pokok; 3) substitusi ke persamaan; 4) evaluasi dimensi keluaran; 5) bandingkan orde besaran fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit perhitungan $\mathrm{Re}$: pipa $D = 50\,\text{mm} = 0{,}05\,\text{m}$, $V = 2\,\text{m/s}$, $\rho = 1000\,\text{kg/m}^3$, $\mu = 1{,}0\,\text{cP} = 10^{-3}\,\text{Pa}\cdot\text{s}$. Hasil benar: $\mathrm{Re} = (1000)(2)(0{,}05)/10^{-3} = 1{,}0 \times 10^5$. Bila lupa konversi $\text{cP}$, hasil keliru menjadi $100$ (salah rezim dari turbulen ke laminar). Latihan: audit perhitungan $\Delta p$ pipa untuk minyak dengan $\nu = 40\,\text{cSt}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka perangkat lunak tertentu (seperti Pint) secara tutorial mendalam; fokus pada logika verifikasi rekayasa. Rujukan: ISO 80000-1:2022; White & Xue (2022), bab 1; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan menjadi pengantar praktis menuju Bab 2 (reduksi variabel eksperimen).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\mathrm{Re}$ langsung dengan diameter dalam milimeter atau viskositas dalam centipoise tanpa konversi ke SI.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Motivasi Reduksi Variabel dalam Eksperimen Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi ledakan kombinatorial uji eksperimen jika dilakukan langsung pada variabel berdimensi dan menjelaskan bagaimana analisis dimensi merampingkan ruang uji (Rayleigh, 1915).</p>

  <details>
  <summary><h3>A. Ledakan kombinatorial pada pengujian variabel fisik langsung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan eksponensial jumlah titik uji saat tiap variabel bebas divariasikan secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan ekonomi dan teknis mengapa pengujian tanpa grup tak berdimensi tidak layak untuk sistem fluida nyata.</p>
  <h4>Poin bahasan</h4><p>Desain grid penuh naif $N = m^r$; contoh gaya hambat benda tercelup $F_D = f(D, V, \rho, \mu)$; perbandingan jumlah kurva empat variabel vs satu kurva tunggal $C_D(\mathrm{Re})$; beban waktu dan biaya terowongan angin.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ada $r$ variabel bebas dan tiap variabel diuji pada $m$ level, jumlah pengujian adalah $N_{\text{naif}} = m^r$. Setelah reduksi dimensi menjadi $k - 1$ grup $\Pi$ bebas, jumlah uji turun menjadi $N_{\Pi} = m^{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $r = n - 1$ -> hitung $N_{\text{naif}} = m^r$ -> terapkan pengurangan dimensi $j$ -> hitung $N_{\Pi} = m^{n-1-j}$ -> hitung rasio penghematan $N_{\text{naif}}/N_{\Pi} = m^j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus hambat bola ($F_D, D, V, \rho, \mu$: $n = 5, r = 4$) dengan $m = 10$ level per variabel: uji naif membutuhkan $10^4 = 10{.}000$ pengujian. Dengan $j = 3$ dimensi ($M, L, T$), tersisa $k - 1 = 1$ parameter ($\mathrm{Re}$), sehingga hanya diperlukan $10^1 = 10$ pengujian (penghematan faktor $1{.}000\times$). Latihan: hitung rasio penghematan untuk $n = 6, j = 3, m = 5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode statistik desain eksperimen (Taguchi, RSM, ANOVA) yang merupakan cakupan Bidang 01 Matematika. Rujukan: Rayleigh (1915); Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengikuti Bab 1 dan memotivasi langsung teorema Buckingham Pi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan variabel eksperimen menghilangkan kebutuhan menguji akurasi data atau mengontrol ketidakpastian alat ukur.</p>
  </details>

  <details>
  <summary><h3>B. Perspektif historis prinsip kesamaan Rayleigh (1915)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri gagasan Lord Rayleigh tentang penyederhanaan masalah fisika melalui skala dan kesamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan bagaimana pengamatan dimensi mengungkap bentuk hukum fisis sebelum eksperimen dimulai.</p>
  <h4>Poin bahasan</h4><p>Kontribusi Rayleigh (1915) di jurnal <em>Nature</em> pada getaran tetesan, senar Aeolian, dan perpindahan panas paksa; hubungan awal dengan bilangan Strouhal; peran intuisi fisis dalam memilih daftar variabel relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh Rayleigh: frekuensi getaran tetesan cair $f$ bergantung pada tegangan permukaan $\sigma$, jari-jari $a$, dan massa jenis $\rho$, menghasilkan $f \propto \sqrt{\sigma/(\rho a^3)}$. Pada kawat Aeolian: $\mathrm{St} = f d / V = \Phi(\mathrm{Re})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan fenomena fisis -> daftar variabel pengatur utama -> uji apakah variabel lain dapat diabaikan -> turunkan hubungan proporsionalitas skala -> cocokkan dengan data observasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi dimensi tetesan Rayleigh: $[\sigma/(\rho a^3)] = (M T^{-2})/((M L^{-3})(L^3)) = T^{-2}$, akarnya adalah $T^{-1} = [f]$. Latihan: turunkan hubungan frekuensi nada angin pada kawat berdiameter $d$ dengan kecepatan $V$ tanpa viskositas.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian biografi sejarah sains lengkap; fokus pada pelajaran metodologis langsung untuk mekanika fluida (Rayleigh, 1915).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi fisik ke metode eksponen langsung di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan variabel penting seperti viskositas atau gravitasi ketika menyusun daftar awal variabel fisik.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan variabel relevan dan uji independensi fisik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis untuk memasukkan variabel berpengaruh dan mengeluarkan variabel redundan atau tidak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar variabel $q_1, q_2, \dots, q_n$ yang lengkap tetapi bebas redundansi sebelum analisis dimensi.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa empat kelompok: geometri, sifat fluida, kondisi aliran, gaya eksternal; perbedaan variabel independen vs dependen fisik; bahaya memasukkan dua variabel yang terikat hubungan konstan (mis. $D$ dan luas penampang $A = \pi D^2/4$).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan variabel sah harus memenuhi $q_1 = f(q_2, \dots, q_n)$ tanpa ada $q_i = g(q_j)$ untuk $i, j \ge 2$. Penambahan variabel tak relevan menambah satu grup $\Pi$ semu yang mengaburkan analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumuskan pertanyaan rekayasa spesifik -> daftar gaya dominan (inersia, viskos, gravitasi, tekanan, kapiler, kompresibel) -> petakan tiap gaya ke sifat fluida -> hapus variabel duplikat geometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus jatuh bebas bola halus di udara: memasukkan baik diameter $D$ maupun volume $\mathcal{V} = \pi D^3/6$ menciptakan grup $\Pi$ trivial $\mathcal{V}/D^3 = \pi/6$. Hapus $\mathcal{V}$ dan pertahankan $D$. Latihan: susun daftar variabel minimal untuk kehilangan tekanan aliran fluida dalam pipa lurus berdiameter $D$ dan kekasaran $\varepsilon$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seleksi fitur statistik berbasis data (<em>machine learning feature selection</em>). Rujukan: Rayleigh (1915); Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Kritis sebagai tahap 0 sebelum penyusunan matriks dimensi Bab 3 dan metode variabel berulang Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan baik massa jenis $\rho$, berat jenis $\gamma = \rho g$, maupun gravitasi $g$ sekaligus sebagai variabel independen.</p>
  </details>

  <details>
  <summary><h3>D. Konsep kolaps data (data collapse) dan kurva universal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyajian data dalam koordinat tak berdimensi menyatukan hasil dari beragam fluida, skala, dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan grafik berdimensi yang terpecah-pecah dari kurva kolaps tak berdimensi universal.</p>
  <h4>Poin bahasan</h4><p>Contoh kolaps kurva koefisien hambat bola $C_D$ vs $\mathrm{Re}$ untuk udara, air, dan gliserin; manfaat validasi silang antar-laboratorium; deteksi anomali atau variabel yang terlewat ketika data gagal kolaps.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika model dimensi lengkap, plot $\Pi_1$ terhadap $\Pi_2$ pada $\Pi_3, \dots, \Pi_k$ konstan harus berimpit dalam batas ketidakpastian pengukuran untuk seluruh kombinasi ukuran $L$, kecepatan $V$, dan sifat fluida $\rho, \mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan data dari minimal dua ukuran atau dua fluida berbeda -> hitung koordinat $(\Pi_2, \Pi_1)$ tiap titik -> plot bersama pada sumbu yang sama -> evaluasi apakah sebaran titik membentuk satu pita kurva tunggal atau terpisah sistematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Data uji bola di udara ($D=0{,}1\,\text{m}, V=15\,\text{m/s}, \nu=1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$) dan air ($D=0{,}02\,\text{m}, V=5\,\text{m/s}, \nu=1{,}0\times 10^{-6}\,\text{m}^2/\text{s}$) keduanya memiliki $\mathrm{Re} = 1{,}0\times 10^5$, sehingga wajib menghasilkan nilai $C_D$ yang sama. Latihan: tafsirkan kondisi ketika data dua ukuran bola terpisah pada $\mathrm{Re}$ identik (petunjuk: kekasaran permukaan $\varepsilon/D$ atau efek dinding).</p>
  <h4>Batas Cakupan</h4><p>Analisis regresi non-linear atau pengujian hipotesis statistik residual berada di luar cakupan buku ini. Rujukan: Rayleigh (1915); Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Diperdalam menjadi strategi matriks uji ringkas pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memaksa kurva kolaps secara visual dengan memilih sumbu logaritmik lebar tanpa memeriksa penyimpangan sistematis.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan intrinsik analisis dimensi murni</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hal-hal yang tidak dapat diberikan oleh analisis dimensi tanpa eksperimen, teori, atau simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami batas epistemik analisis dimensi sehingga tidak berharap ia menggantikan hukum fisika.</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan menentukan bentuk fungsi $\Phi$, eksponen anomali, konstanta proporsionalitas, dan batas transisi kritis; sifat buta terhadap geometri detail (mis. sudut lancip vs tumpul); risiko salah memilih daftar variabel (White & Xue, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis dimensi hanya mereduksi $q_1 = f(q_2, \dots, q_n)$ menjadi $\Pi_1 = \Phi(\Pi_2, \dots, \Pi_k)$. Fungsi $\Phi$ dan angka kritis seperti $\mathrm{Re}_{kr} \approx 2{.}300$ tetap wajib diperoleh dari pengukuran atau solusi persamaan diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh daftar grup $\Pi$, nyatakan secara eksplisit bagian yang sudah diketahui (hubungan eksponen pada variabel berulang) dan bagian yang wajib dicari melalui uji fisik atau analisis persamaan pengatur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran pipa laminar, analisis dimensi menghasilkan $\Delta p / (\rho V^2) = \Phi(L/D, \mathrm{Re})$, namun tidak bisa menghasilkan angka eksak $64$ dalam faktor gesekan Darcy $f = 64/\mathrm{Re}$ maupun syarat linearitas terhadap $L/D$. Latihan: sebutkan dua informasi yang wajib dicari di laboratorium pada kasus gaya angkat airfoil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi CFD mendalam (ranah Buku 12). Rujukan: Rayleigh (1915); Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan bagi Bab 12 (nondimensionalisasi persamaan Navier-Stokes) sebagai pelengkap teoretis.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa teori Buckingham Pi dapat menemukan hukum alam baru tanpa pengetahuan sebelumnya tentang mekanisme gaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Matriks Dimensi dan Rank Sistem Persamaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan daftar variabel fluida ke dalam bentuk aljabar linear (matriks dimensi $D$), sehingga penentuan jumlah grup tak berdimensi bebas $k = n - j$ menjadi eksak dan bebas tebakan.</p>

  <details>
  <summary><h3>A. Konstruksi matriks dimensi dari daftar variabel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks $D$ berukuran $m \times n$ yang elemennya adalah eksponen dimensi dasar setiap variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun matriks dimensi yang rapi dan terverifikasi untuk sembarang masalah fluida.</p>
  <h4>Poin bahasan</h4><p>Definisi baris (dimensi dasar: $M, L, T, \Theta$) dan kolom (variabel fisik $q_1, \dots, q_n$); konvensi urutan menaruh variabel dependen di kolom pertama; contoh penyusunan untuk kehilangan tekanan pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $D = [d_{ij}] \in \mathbb{R}^{m \times n}$, dengan $d_{ij}$ adalah pangkat dimensi dasar ke-$i$ dalam variabel $q_j$. Produk $\Pi = \prod_{j=1}^n q_j^{a_j}$ tak berdimensi jika dan hanya jika $D\mathbf{a} = \mathbf{0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih basis dimensi ($MLT$ atau $FLT$) -> buat baris untuk tiap dimensi yang muncul -> isi eksponen tiap kolom -> periksa ulang tiap kolom terhadap katalog Subbab 1C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $q = (\Delta p, \rho, V, D, L, \mu)$ dalam basis $(M, L, T)$: baris $M = [1, 1, 0, 0, 0, 1]$; baris $L = [-1, -3, 1, 1, 1, -1]$; baris $T = [-2, 0, -1, 0, 0, -1]$. Latihan: susun matriks dimensi untuk debit pelimpah $Q = f(B, H, g, \rho, \mu, \sigma)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan basis aljabar linear dasar; tidak masuk ke komputasi numerik matriks berskala besar. Rujukan: Bridgman (1922); White & Xue (2022), bab 5; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung bagi penentuan rank (Subbab 3B) dan teorema Buckingham Pi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Salah menukar tanda eksponen penyebut (mis. menulis $+1$ untuk $T$ pada kecepatan $L T^{-1}$).</p>
  </details>

  <details>
  <summary><h3>B. Penentuan rank matriks dimensi dengan eliminasi Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rank $j = \operatorname{rank}(D)$ secara eksak alih-alih mengasumsikan $j = m$ begitu saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rank melalui reduksi baris atau determinan submatriks persegi terbesar tak-nol.</p>
  <h4>Poin bahasan</h4><p>Definisi rank baris dan kolom; hubungan $j \le \min(m, n)$; prosedur eliminasi Gauss sederhana; uji determinan minor $3 \times 3$; perbedaan antara jumlah dimensi referensi $m$ dan rank aktual $j$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rank $j = \operatorname{rank}(D)$ adalah banyaknya baris tak-nol setelah reduksi eselon baris. Jumlah grup tak berdimensi bebas adalah $k = n - j$, bukan otomatis $n - m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks $D$ -> lakukan operasi baris elementer hingga bentuk eselon baris -> hitung jumlah baris tak-nol sebagai $j$ -> hitung $k = n - j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji minor $(D, \rho, V)$ pada basis $(M, L, T)$: kolom $D=[0,1,0]^T$, $\rho=[1,-3,0]^T$, $V=[0,1,-1]^T$. Determinannya $\det = -1 \neq 0$, sehingga $j = 3$ terjamin penuh. Latihan: hitung rank matriks dimensi untuk masalah gaya angkat kinematik $Q, A, V$ tanpa massa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi nilai singular (SVD) atau bilangan kondisi matriks numerik. Rujukan: Bridgman (1922); White & Xue (2022), bab 5; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan umum pada aturan jumlah grup $\Pi$ di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengasumsikan $j = 3$ hanya karena ada massa, panjang, dan waktu dalam tabel satuan.</p>
  </details>

  <details>
  <summary><h3>C. Kasus khusus rank kurang dari jumlah dimensi dasar (j < m)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi fisik saat dua dimensi dasar selalu muncul dalam rasio tetap sehingga rank tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menangani kasus $j < m$ tanpa kehilangan satu grup $\Pi$ penting.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik gerak hanya dipengaruhi kombinasi $M/T^2$ (seperti $\sigma$ dan kekakuan $k$ tanpa inersia terpisah) atau kombinasi $L$ dan $T$ yang selalu muncul sebagai kecepatan $V$; hubungan linear antar-baris matriks dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat konstanta tak-nol $c_1, \dots, c_m$ sehingga $\sum c_i \mathbf{r}_i = \mathbf{0}$, maka baris dimensi bergantung linear dan $j < m$. Akibatnya $k = n - j$ bertambah satu grup $\Pi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah setiap dimensi dasar muncul secara terpisah atau selalu berpasangan -> lakukan eliminasi baris -> periksa baris nol -> hitung $k = n - j$ dengan nilai $j$ yang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh aliran statis kapiler: gaya $F$, tegangan permukaan $\sigma$, dan panjang $L$ memiliki dimensi $(M, L, T)$: $F=[1,1,-2]^T, \sigma=[1,0,-2]^T, L=[0,1,0]^T$. Perhatikan baris $T = -2 \times$ baris $M$! Maka rank $j = 2$ (bukan $3$), dan $k = 3 - 2 = 1$ grup yakni $\Pi = F/(\sigma L)$. Latihan: cari rank untuk variabel $(\Delta p, \tau_w, D, L)$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada kasus $m \le 4$ dalam mekanika fluida klasik. Rujukan: Bridgman (1922); White & Xue (2022), bab 5; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Menegaskan peringatan Bridgman (1922) dan White & Xue (2022) tentang kegagalan asumsi naif $k = n - m$.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menggunakan $j = 3$ pada kasus $F, \sigma, L$ lalu menyimpulkan keliru bahwa tidak ada grup tak berdimensi ($k = 0$).</p>
  </details>

  <details>
  <summary><h3>D. Ruang nol matriks dimensi dan independensi grup Pi</h3></summary>
  <p><strong>Catatan:</strong> Menginterpretasikan setiap grup tak berdimensi sebagai vektor basis ruang nol $\mathcal{N}(D)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi secara matematis bahwa himpunan grup $\Pi$ yang dihasilkan saling bebas dan lengkap.</p>
  <h4>Poin bahasan</h4><p>Teorema rank-nullitas $\dim\mathcal{N}(D) = n - \operatorname{rank}(D)$; penyusunan matriks eksponen $A$ dari vektor-vektor $\mathbf{a}^{(1)}, \dots, \mathbf{a}^{(k)}$; uji kebebasan linear grup $\Pi$ secara logaritmik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap solusi tak-nol $D\mathbf{a} = \mathbf{0}$ menghasilkan satu grup $\Pi = \prod q_j^{a_j}$. Himpunan $\{\Pi_1, \dots, \Pi_k\}$ saling bebas jika dan hanya jika vektor eksponennya bebas linear, yaitu $\operatorname{rank}([\mathbf{a}^{(1)} \cdots \mathbf{a}^{(k)}]) = k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $D\mathbf{a} = \mathbf{0}$ dengan memilih $k$ variabel bebas (biasanya diberi nilai 1 satu per satu) -> susun kolom matriks eksponen -> periksa rank-nya sama dengan $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\Pi_1 = \mathrm{Re} = \rho V D / \mu$, $\Pi_2 = \mathrm{Fr} = V / \sqrt{g D}$, dan seseorang menambahkan $\Pi_3 = \rho g D^2 / (\mu V)$, perhatikan $\Pi_3 = \Pi_1 / \Pi_2^2$. Dalam ruang eksponen, $\mathbf{a}^{(3)} = \mathbf{a}^{(1)} - 2\mathbf{a}^{(2)}$, sehingga $\Pi_3$ tidak bebas. Latihan: uji kebebasan trio $(\mathrm{Re}, \mathrm{Eu}, \Delta p D / (\mu V))$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang vektor abstrak di luar $\mathbb{R}^n$ dan logaritma besaran positif. Rujukan: Bridgman (1922); White & Xue (2022), bab 5; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar formal pembuktian Buckingham Pi di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Pi_3 = \Pi_1 \cdot \Pi_2$ dan mengira ia menambah informasi eksperimen baru.</p>
  </details>

  <details>
  <summary><h3>E. Penambahan dimensi temperatur dan konstanta termal pada fluida termal</h3></summary>
  <p><strong>Catatan:</strong> Memperluas matriks dimensi ke empat baris $(M, L, T, \Theta)$ untuk aliran gas kompresibel atau efek temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasukkan $T, c_p, R$, dan $\gamma$ dengan tepat ketika menganalisis fluida kompresibel atau perpindahan kalor fluida.</p>
  <h4>Poin bahasan</h4><p>Dimensi temperatur $\Theta$ sebagai dimensi independen keempat; dimensi konstanta gas spesifik $[R] = L^2 T^{-2} \Theta^{-1}$; kapasitas kalor $[c_p] = L^2 T^{-2} \Theta^{-1}$; mengapa $R T$ selalu menggabung menjadi $L^2 T^{-2}$ jika temperatur hanya muncul lewat $R T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gas ideal, $a = \sqrt{\gamma R T}$ memiliki dimensi $L T^{-1}$. Jika $T$ hanya muncul dalam pasangan $RT$, maka mengganti $(R, T)$ dengan satu variabel energi $e = RT$ mereduksi $m$ dari 4 ke 3 dan $n$ turun 1, menghasilkan $k$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan baris $\Theta$ jika $T$ dan sifat termal terlibat -> cek apakah kolom-kolom $T$ dan $R$ saling berpasangan -> hitung $j = \operatorname{rank}(D)$ -> pastikan tidak terjadi redundansi baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran gas isentropik dengan $(\Delta p, \rho, V, D, R, T, \gamma)$, periksa rank dalam $(M, L, T, \Theta)$: $j = 4$ dan $n = 7$ memberi $k = 3$ grup, yakni $\mathrm{Eu}, \gamma$, dan $V/\sqrt{RT}$ (yang bergabung menjadi $\mathrm{Ma} = V/\sqrt{\gamma R T}$). Latihan: evaluasi rank bila $\mu$ dan $k$ (konduktivitas termal) ikut dimasukkan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh perpindahan panas konveksi (bilangan Nusselt, Prandtl, Grashof) hanya sebagai jembatan lintas buku, tidak dibahas mendalam di sini. Rujukan: Bridgman (1922); White & Xue (2022), bab 5; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk derivasi bilangan Mach di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan satuan temperatur dalam ${}^\circ\text{C}$ untuk rumus gas ideal atau memasukkan $T$ tanpa satuan absolut $\text{K}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Teorema Buckingham Pi: Formulasi dan Pembuktian Ringkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan formulasi resmi teorema Buckingham Pi (1914), pembuktian ringkas berbasis aljabar linear dan invariansi skala, serta sifat ketakbebasan dan ketidakunikan basis grup $\Pi$.</p>

  <details>
  <summary><h3>A. Pernyataan formal Teorema Buckingham Pi (1914)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat, hipotesis, dan kesimpulan teorema Buckingham Pi secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan pernyataan teorema secara tepat pada setiap hubungan fisik homogen dimensi.</p>
  <h4>Poin bahasan</h4><p>Formulasi asli Buckingham (1914) di <em>Physical Review</em>; hubungan $f(q_1, \dots, q_n) = 0$ menjadi $\Phi(\Pi_1, \dots, \Pi_{n-j}) = 0$; interpretasi $j$ sebagai rank matriks dimensi; catatan kesamaan variabel kontinu positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suatu persamaan fisik $f(q_1, q_2, \dots, q_n) = 0$ homogen secara dimensi dengan $n$ variabel dan rank matriks dimensinya $j$, maka persamaan itu dapat direduksi menjadi $\Phi(\Pi_1, \Pi_2, \dots, \Pi_k) = 0$ dengan $k = n - j$ grup tak berdimensi saling bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa $f = 0$ memuat seluruh variabel relevan -> cek homogenitas dimensi -> hitung $n$ dan $j$ -> bentuk $k = n - j$ grup $\Pi$ bebas -> tulis dalam bentuk eksplisit $\Pi_1 = \phi(\Pi_2, \dots, \Pi_k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk persamaan hambatan silinder $F_D = f(D, L, V, \rho, \mu)$: $n = 6$, basis $(M, L, T)$ memberi $j = 3$, maka $k = 3$ grup: $\Pi_1 = F_D/(\rho V^2 D^2)$, $\Pi_2 = L/D$, dan $\Pi_3 = \rho V D / \mu = \mathrm{Re}$. Latihan: terapkan pernyataan teorema pada penurunan tekanan $\Delta p$ di pipa mendatar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perumuman teori grup Lie penuh atas invariansi diferensial. Rujukan: Buckingham (1914), DOI: 10.1103/PhysRev.4.345; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1–3 dan menjadi landasan utama Bab 5 (metode variabel berulang).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan hasil teorema sebagai $\Pi_1 = \Pi_2 \cdot \Pi_3$ padahal teorema hanya menjamin adanya fungsi tak diketahui $\phi(\Pi_2, \Pi_3)$.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian ringkas melalui invariansi perubahan skala satuan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan matematis mengapa setiap fungsi homogen dimensi tereduksi menjadi fungsi atas grup $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami logika bukti dari transformasi skala satuan pokok tanpa harus menghafal rumus teorema.</p>
  <h4>Poin bahasan</h4><p>Aksi perubahan skala dimensi pokok $(M, L, T) \to (\alpha M, \beta L, \gamma T)$; invariansi hukum fisika terhadap pilihan satuan; pemilihan $j$ variabel dasar untuk menormalisasi skala; tereduksinya $j$ argumen fungsi menjadi bilangan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $q_1, \dots, q_j$ bebas secara dimensi. Ubah skala satuan dasar sehingga nilai numerik $q_1', \dots, q_j'$ semuanya menjadi $1$. Karena hubungan fisik tak bergantung pada pilihan satuan, $f(1, \dots, 1, q_{j+1}', \dots, q_n') = 0$, di mana tiap $q_i' = \Pi_{i-j}$ merupakan grup tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $j$ variabel bebas dimensi -> tulis transformasi skala $\alpha, \beta, \gamma$ -> selesaikan agar $q_1'=\dots=q_j'=1$ -> substitusi ke $q_{j+1}', \dots, q_n'$ -> peroleh ekspresi eksplisit $\Pi_1, \dots, \Pi_{n-j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi dengan $F_D = f(D, V, \rho, \mu)$: pilih skala baru sehingga $D'=1, V'=1, \rho'=1$. Skala panjang berubah oleh $D$, waktu oleh $D/V$, dan massa oleh $\rho D^3$. Maka gaya terukur menjadi $F_D' = F_D / (\rho V^2 D^2)$ dan viskositas menjadi $\mu' = \mu / (\rho V D)$. Diperoleh $F_D/(\rho V^2 D^2) = \phi(\mu/(\rho V D))$. Latihan: lakukan bukti skala yang sama untuk periode pendulum $T = f(L, g)$.</p>
  <h4>Batas Cakupan</h4><p>Bukti dibatasi pada besaran fisik bernilai positif riil dan hubungan fisik homogen dimensi kontinu (Buckingham, 1914; Barenblatt, 1996).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konseptual dengan ruang nol pada Subbab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'mengubah satuan ke 1' mengubah besaran fisisnya, padahal yang berubah hanyalah nilai numerik pengukuran.</p>
  </details>

  <details>
  <summary><h3>C. Ketidakunikan himpunan grup Pi dan transformasi ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa banyak basis grup $\Pi$ sama-sama sah secara matematis tetapi berbeda kegunaan fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memanipulasi basis $\Pi$ (inversi, perkalian pangkat) untuk membentuk bilangan baku seperti $\mathrm{Re}, \mathrm{Fr}, \mathrm{Ma}$.</p>
  <h4>Poin bahasan</h4><p>Operasi sah yang mempertahankan independensi: pembalikan ($\Pi_i \to \Pi_i^{-1}$), perpangkatan ($\Pi_i \to \Pi_i^p$ untuk $p \neq 0$), dan perkalian antar-grup ($\Pi_a \to \Pi_a \Pi_b^q$); transformasi ke konvensi literatur.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\{\Pi_1, \dots, \Pi_k\}$ adalah basis lengkap yang sah, maka himpunan baru $\tilde{\Pi}_i = \prod_{r=1}^k \Pi_r^{c_{ir}}$ tetap sah asalkan matriks eksponen $C = [c_{ir}]$ tak-singular ($\det C \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari basis mentah hasil eliminasi -> identifikasi apakah salah satu $\Pi_i$ adalah kebalikan bilangan terkenal (mis. $1/\mathrm{Re}$) -> terapkan operasi invers/perkalian untuk mengisolasi variabel dependen di $\Pi_1$ saja -> cek $\det C \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari basis mentah $\Pi_1 = F_D/(\rho V^2 D^2)$ dan $\Pi_2 = \mu/(\rho V D)$, balikkan $\Pi_2$ menjadi $\tilde{\Pi}_2 = \mathrm{Re} = \Pi_2^{-1}$, dan kalikan $\Pi_1$ dengan konstanta $8/\pi$ (karena $A = \pi D^2/4$) sehingga $\tilde{\Pi}_1 = C_D = F_D/(\frac{1}{2}\rho V^2 A)$. Matriks transformasi jelas tak-singular. Latihan: bentuk $\mathrm{Eu}$ dan $\mathrm{Re}$ dari pasangan $\Delta p/(\rho V^2)$ dan $\Delta p D/(\mu V)$.</p>
  <h4>Batas Cakupan</h4><p>Menghindari konstanta sembarang selain konvensi standar (seperti $1/2$ pada tekanan dinamik). Rujukan: Buckingham (1914), DOI: 10.1103/PhysRev.4.345; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil aljabar Bab 5 dengan bilangan klasik pada Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua grup sehingga variabel dependen $q_1$ muncul di lebih dari satu grup $\Pi$.</p>
  </details>

  <details>
  <summary><h3>D. Aturan isolasi variabel dependen dalam satu grup Pi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin variabel keluaran rekayasa ($F_D, \Delta p, Q, f$) hanya muncul di tepat satu grup $\Pi_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memisahkan ruas kiri persamaan eksperimen tanpa manipulasi implisit yang rumit.</p>
  <h4>Poin bahasan</h4><p>Mengapa variabel dependen tidak boleh dipilih sebagai variabel berulang; bentuk eksplisit $\Pi_1 = \Phi(\Pi_2, \dots, \Pi_k)$; contoh perbaikan jika $V$ atau $\Delta p$ tercampur di dua grup.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $q_1$ adalah variabel dependen. Syarat praktis eksperimen: $q_1 \in \Pi_1$ dan $q_1 \notin \Pi_2, \dots, \Pi_k$, sehingga data dapat diplot secara langsung sebagai fungsi $\Pi_1$ terhadap $(\Pi_2, \dots, \Pi_k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan variabel keluaran tunggal -> kecualikan dari himpunan variabel berulang -> bentuk $\Pi_1$ memakai $q_1$ ditambah variabel berulang -> jika terlanjur muncul di $\Pi_2$, eliminasi dengan operasi pembagian $\Pi_2' = \Pi_2/\Pi_1^{\alpha}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam analisis gaya hambat bola, jika $\Pi_1 = F_D/(\mu V D)$ dan $\Pi_2 = \rho V D/\mu$, maka variabel $V$ masih tercampur bila kecepatan yang dicari. Eliminasi $V$ dari salah satu grup dengan membentuk $\tilde{\Pi}_1 = \Pi_1 \Pi_2 = \rho F_D / \mu^2$ (bilangan <em>Best</em>/<em>Galileo</em> termodifikasi). Latihan: isolasikan diameter $D$ dari pasangan $\Pi_1 = \Delta p D^4 / (\rho Q^2 L)$ dan $\Pi_2 = \rho Q / (\mu D)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus optimasi pemisahan variabel untuk iterasi Moody (bilangan Archimedes) hanya sebagai ilustrasi konsep. Rujukan: Buckingham (1914), DOI: 10.1103/PhysRev.4.345; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk merancang grafik kolaps data di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaruh variabel dependen ke dalam variabel berulang sehingga hasilnya muncul di seluruh grup $\Pi$.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria kelengkapan Bridgman dan syarat tak ada grup tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kembali apakah himpunan variabel dan konstanta dimensi telah memenuhi kelengkapan fisis menurut Bridgman (1922).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi variabel tersembunyi atau konstanta universal yang terlewat sebelum uji laboratorium.</p>
  <h4>Poin bahasan</h4><p>Tesis Bridgman (1922) tentang 'persamaan lengkap' (<em>complete equation</em>); uji perubahan sistem satuan; contoh kehilangan konstanta $g$ dalam aliran permukaan bebas; peran konstanta gravitasi vs berat jenis.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan $f(q_1, \dots, q_n) = 0$ disebut lengkap jika bentuk fungsionalnya tidak berubah saat satuan dasar diperbesar secara independen dengan faktor sebarang $\lambda_M, \lambda_L, \lambda_T > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji satu per satu mekanisme gaya -> tanyakan konstanta sifat fluida atau alam apa yang mengontrol mekanisme itu -> jika konstanta berubah antar-sistem satuan, wajib dimasukkan sebagai argumen.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur kecepatan gelombang permukaan dangkal $c_w = f(y, \rho)$ gagal secara dimensi karena tidak ada variabel berdimensi waktu $T$. Memasukkan percepatan gravitasi $g$ ($L T^{-2}$) melengkapi persamaan sehingga menghasilkan $\Pi_1 = c_w / \sqrt{g y}$. Latihan: identifikasi variabel hilang jika analisis aliran kapiler pipa hanya mencantumkan $(\Delta p, D, \theta)$ tanpa $\sigma$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debat filosofis mengenai sistem satuan alamiah Planck. Rujukan: Buckingham (1914), DOI: 10.1103/PhysRev.4.345; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur Bab 2C dan menjadi pengaman sebelum Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $g$ pada masalah permukaan bebas karena merasa nilainya 'konstan di bumi'.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan aturan $n-j$ terhadap kasus batas dan grup trivial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan grup $\Pi$ sejati yang bermakna fisis dari grup trivial yang konstan atau saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani variabel sudut, bilangan Reynolds rendah, dan rasio geometri konstan secara benar.</p>
  <h4>Poin bahasan</h4><p>Variabel tak berdimensi bawaan (sudut serang $\alpha$, kekasaran relatif $\varepsilon/D$, rasio aspek $L/D$); masing-masing langsung menjadi satu grup $\Pi$ tanpa perlu masuk ke matriks berulang; kasus $k = 0$ (kesalahan daftar variabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap variabel awal $q_i$ yang berdimensi $M^0 L^0 T^0$ otomatis membentuk $\Pi_i = q_i$, menurunkan masalah menjadi $n' = n - n_0$ variabel berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan seluruh variabel tak berdimensi sejak awal -> simpan langsung sebagai $\Pi$ akhir -> terapkan Buckingham Pi hanya pada sisa variabel berdimensi -> gabungkan keduanya di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada analisis hambatan pelat datar miring dengan $(F_D, c, b, \alpha, V, \rho, \mu)$: sudut $\alpha$ tak berdimensi sehingga langsung $\Pi_2 = \alpha$. Sisa $n'=6$ variabel berdimensi dengan $j=3$ memberi $3$ grup lagi ($C_D, b/c, \mathrm{Re}$), total $4$ grup sesuai $n-j=7-3=4$. Latihan: identifikasi variabel tak berdimensi bawaan pada pompa sentrifugal multi-sudu.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan koordinat kurvilinear umum tidak dibahas. Rujukan: Buckingham (1914), DOI: 10.1103/PhysRev.4.345; Bridgman (1922).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke prosedur praktis Bab 5 (Metode Variabel Berulang).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut $\alpha$ sebagai variabel berulang (mustahil karena baris matriksnya seluruhnya nol).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Metode Variabel Berulang (Repeating Variables)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengoperasionalkan Teorema Buckingham Pi melalui metode variabel berulang enam langkah standar yang dipakai di White & Xue (2022), Çengel & Cimbala (2024), dan Munson et al. (2018).</p>

  <details>
  <summary><h3>A. Kriteria pemilihan j variabel berulang yang sah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan empat aturan seleksi variabel berulang agar setiap grup $\Pi$ bebas dan bermakna rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih pasangan $(D, V, \rho)$ atau varian setaranya secara tepat dalam hitungan detik.</p>
  <h4>Poin bahasan</h4><p>Syarat 1: jumlah tepat $j$; syarat 2: mencakup seluruh dimensi dasar bersama-sama; syarat 3: tidak boleh membentuk grup $\Pi$ di antara mereka sendiri (determinan tak-nol); syarat 4: bukan variabel dependen dan pilih variabel sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk basis $(M, L, T)$ ($j = 3$), kombinasi standar paling populer adalah variabel geometrik ($L$ atau $D$), kinematik ($V$), dan sifat inersia fluida ($\rho$). Determinan submatriks dimensi wajib memenuhi $\det(D_R) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coret variabel dependen -> coret variabel tak berdimensi -> pilih 1 geometrik, 1 kinematik, 1 dinamik/densitas -> periksa tidak ada dimensi yang hilang -> cek $\det(D_R) \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengapa pasangan $(D, V, \mu)$ sah tetapi $(D, Q, V)$ tidak sah? Pada $(D, Q, V)$ dimensi $M$ tidak terwakili, dan $Q/(V D^2)$ sudah membentuk grup tak berdimensi tersendiri ($\det = 0$). Latihan: uji kelayakan tiga himpunan kandidat $(L, g, \rho)$, $(D, \mu, \nu)$, dan $(c, V, \rho)$.</p>
  <h4>Batas Cakupan</h4><p>Kriteria efisiensi numerik lanjutan (pilihan basis dengan bilangan kondisi optimal) tidak dibahas. Rujukan: Çengel & Cimbala (2024), bab 7; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengikuti syarat rank pada Bab 3 dan menjadi inti langkah 3 dalam Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memilih variabel sifat yang rumit seperti $\mu$ dan $\sigma$ bersama-sama sebagai variabel berulang saat $\rho$ tersedia.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur enam langkah metode variabel berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur kerja sistematis dari perumusan masalah hingga verifikasi akhir persamaan tak berdimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh proses reduksi dimensi secara tertib dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: daftar variabel ($n$); Langkah 2: tulis dimensi dan hitung $j$; Langkah 3: tentukan $k = n - j$ dan pilih variabel berulang; Langkah 4: bentuk tiap $\Pi_i$ satu per satu; Langkah 5: periksa dimensi tiap $\Pi_i$; Langkah 6: susun bentuk akhir $\Pi_1 = \phi(\Pi_2, \dots, \Pi_k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiap grup ke-$r$ ($r = 1, \dots, k$) dibentuk sebagai $\Pi_r = q_r \cdot R_1^{a_r} R_2^{b_r} R_3^{c_r}$, dengan $q_r$ adalah satu variabel non-berulang dan $R_1, R_2, R_3$ adalah variabel berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan langkah 1–6 berurutan -> selesaikan sistem tiga persamaan linear untuk $(a_r, b_r, c_r)$ pada tiap $\Pi_r$ -> tulis hasil dalam pecahan bersih tanpa pangkat negatif berantakan -> verifikasi dimensi akhir $M^0 L^0 T^0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Studi kasus kehilangan tekanan $\Delta p = f(D, L, V, \rho, \mu)$: $n=6, j=3, k=3$. Pilih berulang $(D, V, \rho)$. Diperoleh $\Pi_1 = \Delta p/(\rho V^2)$ (Euler), $\Pi_2 = L/D$, dan $\Pi_3 = \mu/(\rho V D) = 1/\mathrm{Re}$. Latihan: selesaikan enam langkah penuh untuk daya poros pompa $\dot{W} = f(D, \omega, Q, \rho, \mu)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode otomatis berbasis perangkat lunak simbolik. Rujukan: Çengel & Cimbala (2024), bab 7; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi template penyelesaian standar untuk seluruh contoh di Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan variabel berulang yang berbeda-beda di tengah jalan untuk $\Pi_1$ dan $\Pi_2$ pada satu masalah yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Substitusi eksponen dan penyelesaian sistem persamaan linear</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian aljabar saat menentukan eksponen $(a, b, c)$ untuk tiap grup $\Pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan persamaan dimensi tanpa kesalahan tanda atau pecahan.</p>
  <h4>Poin bahasan</h4><p>Penulisan $[q_r][R_1]^a [R_2]^b [R_3]^c = M^0 L^0 T^0$; pemisahan persamaan per dimensi dasar; urutan penyelesaian dari dimensi yang paling jarang muncul (biasanya $M$, lalu $T$, lalu $L$); pengecekan substitusi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh $\Pi = \mu D^a V^b \rho^c$: dimensi $M: 1 + c = 0 \Rightarrow c = -1$; dimensi $T: -1 - b = 0 \Rightarrow b = -1$; dimensi $L: -1 + a + b - 3c = 0 \Rightarrow a = 1 - b + 3c = 1 + 1 - 3 = -1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan dimensi dari yang muncul pada variabel paling sedikit -> selesaikan satu variabel langsung -> substitusi maju ke persamaan kedua dan ketiga -> uji hasil dengan menghitung ulang dimensi produk akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji produk hasil di atas: $\mu D^{-1} V^{-1} \rho^{-1} = \mu/(\rho V D)$. Dimensinya $(M L^{-1} T^{-1})/((M L^{-3})(L T^{-1})(L)) = M^0 L^0 T^0$. Latihan: tentukan eksponen $(a, b, c)$ untuk grup $\sigma D^a V^b \rho^c$ (menghasilkan kebalikan bilangan Weber).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem $j \le 4$; kasus matriks besar diselesaikan menggunakan bantuan aljabar linear. Rujukan: Çengel & Cimbala (2024), bab 7; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung tabel dimensi Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan eksponen $1$ dari variabel non-berulang $q_r$ pada sisi kiri persamaan dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Dampak pergantian himpunan variabel berulang pada bentuk grup Pi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil yang muncul saat variabel berulang diganti dari $(D, V, \rho)$ menjadi $(D, V, \mu)$ atau $(D, \rho, \sigma)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa perubahan variabel berulang mengubah bentuk visual grup $\Pi$ tanpa mengubah ruang fisik masalah.</p>
  <h4>Poin bahasan</h4><p>Dua studi perbandingan paralel pada gaya hambat bola: basis inersia $(D, V, \rho)$ vs basis viskos $(D, V, \mu)$; kapan basis viskos lebih menguntungkan (aliran Stokes $\mathrm{Re} \ll 1$); pembuktian kesetaraan via transformasi Bab 4C.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan basis inersia $(D, V, \rho)$: $\Pi_1 = F_D/(\rho V^2 D^2)$ dan $\Pi_2 = \mu/(\rho V D)$. Dengan basis viskos $(D, V, \mu)$: $\Pi_1' = F_D/(\mu V D)$ dan $\Pi_2' = \rho V D / \mu$. Terlihat $\Pi_1' = \Pi_1 / \Pi_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan satu masalah dengan dua set variabel berulang berbeda -> cocokkan kedua pasangan hasil -> tuliskan hubungan aljabar antar-pasangan -> pilih pasangan yang paling stabil secara fisik pada rezim target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran merayap (Stokes) di mana $F_D = 3\pi \mu V D$, basis viskos memberi konstanta sederhana $\Pi_1' = 3\pi$ saat $\mathrm{Re} \to 0$, sedangkan basis inersia menghasilkan $\Pi_1 = 3\pi / \mathrm{Re}$ yang menuju tak hingga. Latihan: bandingkan hasil basis $(L, V, \rho)$ dan $(L, g, \rho)$ untuk hambatan gelombang permukaan bebas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode asimtotik pencocokan dalam-luar (<em>matched asymptotic expansions</em>). Rujukan: Çengel & Cimbala (2024), bab 7; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi fisik untuk Bab 7 (bilangan Reynolds) dan Bab 16 (asimtotik perantara).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua mahasiswa memperoleh jawaban yang salah hanya karena salah satu memakai $\Pi_1 = F_D/(\mu V D)$ dan yang lain $F_D/(\rho V^2 D^2)$.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi pasca-reduksi sebelum masuk eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Membangun protokol audit cepat agar tidak ada grup $\Pi$ yang keliru, hilang, atau bergantung satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi keabsahan keluaran metode variabel berulang dalam lima pemeriksaan ringkas.</p>
  <h4>Poin bahasan</h4><p>Uji 1: jumlah grup $= n - j$; uji 2: setiap $\Pi_i$ berdimensi $1$; uji 3: tiap variabel non-berulang muncul tepat di satu $\Pi_i$; uji 4: variabel dependen hanya di $\Pi_1$; uji 5: grup bebas linear & sesuai tanda fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kelima uji terpenuhi, himpunan $\{\Pi_1, \dots, \Pi_k\}$ dijamin valid sebagai basis ruang nol $\mathcal{N}(D)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 1–5 satu per satu dengan menulis tanda cek -> jika satu uji gagal, lacak kembali ke langkah tempat variabel tersebut dipilih -> ulangi perhitungan sebelum merancang grafik atau uji model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh deteksi error: pada masalah pipa, seorang siswa menghasilkan $\Pi_1 = \Delta p/(\rho V^2), \Pi_2 = L/D, \Pi_3 = \rho V L/\mu$. Meski $\Pi_3$ tak berdimensi, uji 3/4 melanggar prinsip standar karena $L$ masuk di dua grup; perbaiki menjadi $\Pi_3' = \Pi_3 / \Pi_2 = \rho V D / \mu$. Latihan: audit tiga hasil keluaran acak analisis aliran pelimpah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup validasi ketidakpastian instrumen laboratorium. Rujukan: Çengel & Cimbala (2024), bab 7; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian inti metode aljabar (Bab 1–5) sebelum membandingkannya dengan Metode Rayleigh di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan satuan langsung pada $\Pi_i$ akhir setelah merasa yakin pada aljabar eksponen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Metode Rayleigh dan Penyusunan Eksponen Langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pendekatan alternatif Lord Rayleigh yang menyusun deret pangkat eksponen secara langsung, membandingkannya dengan metode variabel berulang, serta mengidentifikasi kapan masing-masing lebih unggul.</p>

  <details>
  <summary><h3>A. Formulasi deret pangkat Rayleigh dan syarat kecukupan</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan variabel dependen sebagai produk pangkat seluruh variabel bebas dikalikan konstanta tak berdimensi $C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode Rayleigh untuk masalah ringkas dengan satu grup $\Pi$ bebas.</p>
  <h4>Poin bahasan</h4><p>Persamaan indeks $q_1 = C q_2^{a} q_3^{b} \cdots q_n^{p}$; substitusikan dimensi dasar $M, L, T$; samakan eksponen kiri dan kanan; arti konstanta $C$ sebagai fungsi yang belum ditentukan bila sistem underdetermined.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $q_1 = C q_2^a q_3^b q_4^c$: $[q_1] = [q_2]^a [q_3]^b [q_4]^c$. Jika $n - 1 = j$, diperoleh solusi tunggal untuk seluruh eksponen $(a, b, c)$ dan $C$ bernilai konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis persamaan pangkat -> ganti setiap variabel dengan dimensi $MLT$ -> kumpulkan eksponen per dimensi dasar -> bentuk 3 persamaan linear -> selesaikan -> kembalikan pangkat ke bentuk pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya hambat Stokes pada bola sangat lambat bergantung pada $D, V, \mu$: $F_D = C D^a V^b \mu^c$. Dimensi: $M^1 L^1 T^{-2} = L^a (L T^{-1})^b (M L^{-1} T^{-1})^c$. Didapat $c=1, b=1, a=1$, sehingga $F_D = C \mu V D$ (dengan eksperimen/teori memberi $C = 3\pi$). Latihan: turunkan persamaan laju aliran Torricelli $V = C \sqrt{g h}$ dengan metode Rayleigh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan bahwa metode ini otomatis menemukan konstanta $3\pi$ atau $\sqrt{2}$. Rujukan: Rayleigh (1915); White & Xue (2022), bab 5; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Memperluas intuisi historis Subbab 2B dan dibandingkan dengan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil eksponen yang diperoleh tetap berlaku jika gaya baru (misalnya inersia pada $\mathrm{Re}$ tinggi) menjadi dominan.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan sistem kelebihan variabel (n - 1 > j)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan metode Rayleigh ketika jumlah eksponen yang dicari lebih banyak daripada jumlah persamaan dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan eksponen berlebih sebagai parameter bebas untuk membentuk grup tak berdimensi $\Pi$.</p>
  <h4>Poin bahasan</h4><p>Memilih variabel parameter sisa (mis. eksponen viskositas $d$ atau panjang $e$); mengelompokkan suku berpangkat sama ke dalam satu pecahan; kemunculan bentuk $\Phi(\Pi_2, \dots, \Pi_k)$ sebagai pengganti $C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $F_D = C D^a V^b \rho^c \mu^d$: $M: c+d=1 \Rightarrow c=1-d$; $T: -b-d=-2 \Rightarrow b=2-d$; $L: a+b-3c-d=1 \Rightarrow a=2-d$. Pengelompokan memberi $F_D = \rho V^2 D^2 \cdot C(\mu/(\rho V D))^d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis sistem linear -> pilih $k - 1$ eksponen yang paling erat kaitannya dengan mekanisme sekunder (seperti $\mu$ atau $\sigma$) -> selesaikan eksponen lain dalam parameter tersebut -> kelompokkan tiap pangkat sama -> ganti $\sum C_i \Pi^i$ menjadi $\Phi(\Pi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari hasil di atas, karena $d$ boleh bernilai sebarang suku dalam deret pangkat, $F_D/(\rho V^2 D^2) = \Phi(\rho V D / \mu) = \Phi(\mathrm{Re})$. Latihan: terapkan metode Rayleigh pada kehilangan tekanan pipa $\Delta p = C L^a D^b V^c \rho^d \mu^e$ dengan $a$ dan $e$ sebagai parameter bebas.</p>
  <h4>Batas Cakupan</h4><p>Validitas deret pangkat hanya berlaku lokal/konvergen; bentuk akhir tetap ditulis sebagai fungsi umum $\Phi$. Rujukan: Rayleigh (1915); White & Xue (2022), bab 5; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara langsung kesetaraan antara metode Rayleigh dan Buckingham Pi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada satu suku tunggal $C \cdot \mathrm{Re}^{-d}$ tanpa menyadari bentuk lengkapnya adalah fungsi sembarang $\Phi(\mathrm{Re})$.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan sistematis Metode Rayleigh vs Variabel Berulang</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kelebihan, kelemahan, dan efisiensi kedua metode pada berbagai kompleksitas soal mekanika fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode yang paling cepat dan minim risiko salah untuk studi kasus yang dihadapi.</p>
  <h4>Poin bahasan</h4><p>Jumlah variabel ambang ($n \le 4$ vs $n \ge 5$); kemudahan menjaga isolasi variabel dependen; struktur aljabar terorganisasi pada variabel berulang; risiko kehilangan grup pada Rayleigh saat $n$ besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan praktis: jika $k = 1$ (mis. 4 variabel, 3 dimensi), metode Rayleigh sangat ringkas. Jika $k \ge 3$ ($n \ge 6$), metode variabel berulang lebih sistematis dan mencegah salah pengelompokan eksponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $n$ dan $j$ -> jika $k = 1$ gunakan Rayleigh -> jika $k \ge 2$ gunakan variabel berulang (atau pakai Rayleigh hanya untuk cek silang hasil eksponen).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus daya kipas dengan $n = 6, j = 3$ ($k = 3$): metode Rayleigh menuntut manipulasi aljabar 5 eksponen sekaligus dalam satu persamaan, rentan salah tanda saat mengelompokkan $D, \omega, \rho$. Metode variabel berulang memecahnya menjadi 3 submasalah kecil independen. Latihan: bandingkan jumlah langkah aljabar kedua metode pada kasus gaya angkat airfoil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode matriks echelon otomatis pada komputer. Rujukan: Rayleigh (1915); White & Xue (2022), bab 5; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian metode konstruksi dimensi (Bab 3–6) sebelum beralih ke bilangan tak berdimensi utama (Bab 7–11).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan metode Rayleigh untuk sistem fluida kompleks dengan 8 variabel.</p>
  </details>

  <details>
  <summary><h3>D. Identifikasi bentuk fungsi tak diketahui dari tren eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran Rayleigh/Buckingham dengan pemetaan awal kurva daya (<em>power-law</em>) pada grafik log-log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak eksponen empiris $m$ dan koefisien $C$ dari dua titik data eksperimen pada skala log-log.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\log \Pi_1 = \log C + m \log \Pi_2$; arti kemiringan garis lurus pada grafik log-log; batas berlaku tiap rentang eksponen (mis. Stokes $m = -1$ vs inersia kuadratik $m = 0$); transisi antar-rezim.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Pi_1 = C \Pi_2^m$, maka kemiringan $m = \frac{\ln(\Pi_{1,b}/\Pi_{1,a})}{\ln(\Pi_{2,b}/\Pi_{2,a})}$. Untuk hambatan bola pada $\mathrm{Re} < 0{,}1$: $C_D = 24/\mathrm{Re}$ memberi $m = -1$ dan $C = 24$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot pasangan $(\Pi_2, \Pi_1)$ pada sumbu log-log -> cari rentang yang membentuk garis lurus -> hitung kemiringan $m$ dari dua titik terpisah jauh -> hitung $C = \Pi_1 / \Pi_2^m$ -> catat rentang validitas $\Pi_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji dua titik data hambatan bola Stokes: $\mathrm{Re}_a = 0{,}01, C_{D,a} = 2400$ dan $\mathrm{Re}_b = 0{,}1, C_{D,b} = 240$. Kemiringan $m = \ln(240/2400)/\ln(0{,}1/0{,}01) = (-2{,}3026)/(2{,}3026) = -1{,}00$. Koefisien $C = 240 \times 0{,}1^1 = 24{,}0$. Latihan: tafsirkan perubahan kemiringan dari $m = -1$ menuju $m \approx 0$ pada $\mathrm{Re} > 10^3$.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian statistik <em>curve fitting</em> atau interval kepercayaan regresi. Rujukan: Rayleigh (1915); White & Xue (2022), bab 5; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca membaca grafik bilangan Reynolds dan Euler di Bab 7 dan 10.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi hubungan daya tunggal $C \Pi_2^m$ melintasi batas transisi aliran laminar-turbulen.</p>
  </details>

  <details>
  <summary><h3>E. Metode reduksi persamaan diferensial dan perbandingannya dengan Rayleigh</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan jembatan konseptual antara aljabar dimensi Rayleigh dengan penormalan persamaan momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa Rayleigh menebak bentuk hukum daya sementara nondimensionalisasi mengekstrak koefisien langsung dari hukum kekekalan.</p>
  <h4>Poin bahasan</h4><p>Kapan aljabar Rayleigh cukup (masalah tanpa PDE tertutup); kapan persamaan diferensial lebih informatif (mengungkap rasio suku fisik secara langsung); tinjauan awal Bab 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai contoh, pada persamaan gerakan satu dimensi tanpa gravitasi, membagi seluruh suku dengan $\rho U^2 / L$ langsung menghasilkan faktor pengali $1/\mathrm{Re} = \mu/(\rho U L)$ di depan suku viskos $\nabla^{*2} \mathbf{u}^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika persamaan pengatur diketahui -> lakukan nondimensionalisasi (Bab 12). Jika mekanisme detail belum terpecahkan -> terapkan Buckingham Pi atau Rayleigh (Bab 5–6).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran lapisan batas pelat datar, metode Rayleigh memberi $\delta/x = \Phi(\mathrm{Re}_x)$, tetapi penormalan skala persamaan Prandtl langsung mengindikasikan $\delta/x \sim \mathrm{Re}_x^{-1/2}$ tanpa perlu eksperimen awal untuk mengetahui pangkat $-1/2$. Latihan: bandingkan jumlah asumsi antara kedua pendekatan.</p>
  <h4>Batas Cakupan</h4><p>Uraian penuh Navier-Stokes tak berdimensi disediakan khusus pada Bab 12. Rujukan: Rayleigh (1915); White & Xue (2022), bab 5; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan paruh pertama buku (metode aljabar) ke Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penormalan persamaan diferensial dengan metode aljabar murni tanpa memeriksa syarat batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Bilangan Reynolds: Inersia versus Viskositas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bilangan Reynolds secara fisik dan operasional—definisi, panjang karakteristik, makna rasio gaya, spektrum rezim konseptual, serta batas penerapannya—tanpa masuk ke detail pipa Moody (ranah Buku 07).</p>

  <details>
  <summary><h3>A. Definisi bilangan Reynolds dan derivasi rasio gaya inersia–viskos</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bilangan Reynolds sebagai perbandingan orde besaran gaya inersia terhadap gaya viskos pada elemen fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\mathrm{Re}$ baik dari analisis dimensi maupun dari rasio gaya fisis langsung.</p>
  <h4>Poin bahasan</h4><p>Bentuk dinamik $\mathrm{Re} = \rho V L / \mu$ dan bentuk kinematik $\mathrm{Re} = V L / \nu$; orde besaran gaya inersia $\sim \rho V^2 L^2$ vs gaya viskos $\sim \mu (V/L) L^2 = \mu V L$; kesamaan dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Re} = \frac{F_{\text{inersia}}}{F_{\text{viskos}}} \sim \frac{\rho V^2 L^2}{\mu V L} = \frac{\rho V L}{\mu} = \frac{V L}{\nu}$. Satuan SI: $\rho\,[\text{kg/m}^3]$, $V\,[\text{m/s}]$, $L\,[\text{m}]$, $\mu\,[\text{Pa}\cdot\text{s}]$, $\nu\,[\text{m}^2/\text{s}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kecepatan karakteristik $V$, panjang karakteristik $L$, dan sifat fluida pada temperatur kerja -> substitusi ke rumus -> cek satuan saling menghapus -> tafsirkan orde besaran $\mathrm{Re}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran air ($\rho=998\,\text{kg/m}^3, \mu=1{,}002\times 10^{-3}\,\text{Pa}\cdot\text{s}$) melewati pelat dengan $V=0{,}5\,\text{m/s}$ pada $L=0{,}4\,\text{m}$: $\mathrm{Re} = (998)(0{,}5)(0{,}4)/(1{,}002\times 10^{-3}) = 1{,}992\times 10^5$. Latihan: hitung $\mathrm{Re}$ untuk udara ($\nu = 1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$) pada kecepatan dan panjang yang sama.</p>
  <h4>Batas Cakupan</h4><p>Membahas makna fisis $\mathrm{Re}$; perhitungan faktor gesekan pipa dan profil kecepatan disediakan untuk Buku 07. Rujukan: White & Xue (2022), bab 5–6; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama: White & Xue (2022) dan Munson et al. (2018).</p>
  <h4>Kesalahan umum</h4><p>Menukar $\mu$ (viskositas dinamik) dan $\nu$ (viskositas kinematik) atau melupakan faktor $\rho$ saat memakai $\mu$.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan panjang karakteristik untuk beragam geometri</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi panjang $L$ yang relevan secara fisis pada aliran internal, eksternal, dan saluran terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tidak keliru membandingkan dua nilai $\mathrm{Re}$ yang menggunakan definisi $L$ berbeda.</p>
  <h4>Poin bahasan</h4><p>Diameter dalam $D$ untuk pipa bundar; diameter hidraulik $D_h = 4A/P_w$ untuk saluran tak-bundar; jarak dari tepi depan $x$ untuk pelat datar; panjang tali busur (<em>chord</em>) $c$ untuk airfoil; diameter luar $D$ untuk bola/silinder melintang.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter hidraulik $D_h = \frac{4 A_c}{P_w}$, dengan $A_c$ luas penampang aliran dan $P_w$ keliling basah (<em>wetted perimeter</em>). Untuk saluran persegi $a \times b$: $D_h = 2ab/(a+b)$. Untuk aliran terbuka lebar $b \gg y$: $D_h \approx 4y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jenis geometri -> pilih panjang yang mengontrol ketebalan geser/lapisan batas -> nyatakan subskrip tegas (mis. $\mathrm{Re}_D, \mathrm{Re}_x, \mathrm{Re}_c$) dalam setiap laporan -> jangan membandingkan $\mathrm{Re}_x$ dengan $\mathrm{Re}_D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran udara persegi $0{,}4\,\text{m} \times 0{,}2\,\text{m}$: $A_c = 0{,}08\,\text{m}^2$, $P_w = 2(0{,}4+0{,}2) = 1{,}2\,\text{m}$, sehingga $D_h = 4(0{,}08)/1{,}2 = 0{,}267\,\text{m}$. Latihan: hitung $D_h$ untuk anulus konsentris berdiameter dalam $D_i$ dan luar $D_o$ (harus menghasilkan $D_o - D_i$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi <em>laminar aspect ratio</em> spesifik untuk saluran persegi ekstrem (milik Buku 07). Rujukan: White & Xue (2022), bab 5–6; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada Bab 13 (kesamaan geometrik) dan Bab 14 (penskalaan model).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang pipa $L$ sebagai panjang karakteristik $\mathrm{Re}$ alih-alih diameter dalam $D$.</p>
  </details>

  <details>
  <summary><h3>C. Spektrum rezim aliran berdasarkan orde besaran Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perilaku kualitatif aliran dari orde $\mathrm{Re} \ll 1$ hingga $\mathrm{Re} \gg 10^6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi gaya dominan dan pendekatan pemodelan awal cukup dari orde $\mathrm{Re}$.</p>
  <h4>Poin bahasan</h4><p>Rezim Stokes/merayap ($\mathrm{Re} \ll 1$): gaya viskos mendominasi; rezim laminar ($\mathrm{Re}$ rendah–sedang): aliran berlapis teratur; rezim transisi: ketidakstabilan bergantung gangguan; rezim turbulen ($\mathrm{Re}$ tinggi): pencampuran eddi kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai ambang tipikal (bukan konstanta universal): aliran internal pipa $\mathrm{Re}_D \approx 2{.}300$ (awal transisi); lapisan batas pelat datar $\mathrm{Re}_x \approx 5 \times 10^5$ (Çengel & Cimbala, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung orde $\mathrm{Re}$ -> cocokkan dengan jenis geometri (internal vs eksternal) -> klasifikasikan rezim -> putuskan apakah aproksimasi inersia atau viskos boleh diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel debu $D = 10\,\mu\text{m} = 10^{-5}\,\text{m}$ jatuh di udara ($V=0{,}01\,\text{m/s}, \nu=1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$): $\mathrm{Re} = 6{,}7\times 10^{-3} \ll 1$ (rezim Stokes). Sebaliknya, mobil ($L=4\,\text{m}, V=25\,\text{m/s}$) memiliki $\mathrm{Re} \approx 6{,}7\times 10^6$ (turbulen). Latihan: klasifikasikan aliran darah di kapiler vs aorta berdasarkan $\mathrm{Re}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas hidrodinamik Orr-Sommerfeld atau penutupan turbulensi $k$-$\varepsilon$. Rujukan: White & Xue (2022), bab 5–6; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks pada pemotongan grup di Bab 16 dan batasan ke Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka $\mathrm{Re} = 2{.}300$ sebagai batas universal untuk aliran eksternal seperti bola atau airfoil.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas bilangan Reynolds terhadap temperatur fluida</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan temperatur mengubah $\mu$ dan $\rho$ secara berlawanan pada cairan vs gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan pengujian fluida pada temperatur berbeda dapat menggeser rezim aliran secara drastis.</p>
  <h4>Poin bahasan</h4><p>Viskositas cairan turun tajam saat dipanaskan (gaya kohesi menurun); viskositas gas naik saat dipanaskan (tumbukan molekul meningkat); pengaruh simultan terhadap $\nu = \mu/\rho$; kontrol temperatur pada terowongan angin dan saluran air.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai ilustrasi air pada tekanan 1 atm: pada $10\,{}^\circ\text{C}$, $\nu \approx 1{,}307\times 10^{-6}\,\text{m}^2/\text{s}$; pada $50\,{}^\circ\text{C}$, $\nu \approx 0{,}553\times 10^{-6}\,\text{m}^2/\text{s}$ (White & Xue, 2022). Kenaikan $40\,{}^\circ\text{C}$ menaikkan $\mathrm{Re}$ lebih dari $2{,}36\times$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur temperatur fluida uji aktual -> ambil nilai $\rho(T)$ dan $\mu(T)$ dari tabel sifat -> hitung $\mathrm{Re}$ untuk tiap run -> koreksi laju alir bila diperlukan agar $\mathrm{Re}$ tetap konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pengujian pipa air awalnya beroperasi pada $10\,{}^\circ\text{C}$ dengan $\mathrm{Re} = 1{.}800$ (laminar). Tanpa mengubah debit, temperatur air naik ke $50\,{}^\circ\text{C}$: $\mathrm{Re}$ melonjak menjadi $1{.}800 \times (1{,}307/0{,}553) \approx 4{.}254$ (masuk rezim turbulen). Latihan: jelaskan efek serupa bila gas dipanaskan dari $20\,{}^\circ\text{C}$ ke $100\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus rumus Sutherland/Andrade cukup dirujuk tanpa menurunkan parameter molekuler. Rujukan: White & Xue (2022), bab 5–6; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan strategi kesamaan Reynolds di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\nu$ air pada suhu kamar ($10^{-6}\,\text{m}^2/\text{s}$) untuk air dingin atau fluida proses panas.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan bilangan Reynolds pada fluida non-Newtonian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu angka $\mathrm{Re}$ sederhana tidak cukup ketika viskositas bergantung pada laju geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali kondisi saat definisi $\mathrm{Re}$ harus diperluas menjadi bilangan Reynolds tergeneralisasi.</p>
  <h4>Poin bahasan</h4><p>Fluida <em>power-law</em> (pseudoplastik & dilatan) dengan $\tau = K \dot{\gamma}^n$; definisi $\mathrm{Re}_{gen}$ Metzner-Reed; implikasi pada fluida industri (lumpur, polimer, darah); kapan $\mathrm{Re}$ Newtonian kembali berlaku ($n = 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Model <em>power-law</em> memiliki viskositas tampak $\mu_a = K \dot{\gamma}^{n-1}$, sehingga $\mathrm{Re}$ konstan tidak lagi ada jika laju geser berubah. Bilangan Reynolds tergeneralisasi: $\mathrm{Re}_{MR} = \frac{\rho V^{2-n} D^n}{K\,8^{n-1}\left(\frac{3n+1}{4n}\right)^n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perilaku reologi fluida terlebih dahulu -> jika viskositas tetap pada rentang laju geser kerja gunakan $\mathrm{Re}$ biasa -> jika bergantung laju geser, gunakan $\mathrm{Re}_{MR}$ beserta indeks $n$ sebagai grup $\Pi$ tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa batas Newtonian pada $\mathrm{Re}_{MR}$ dengan $n = 1$ dan $K = \mu$: faktor $8^{0} = 1$, $\left(\frac{4}{4}\right)^1 = 1$, sehingga $\mathrm{Re}_{MR} = \rho V D / \mu$ tepat kembali ke bentuk standar. Latihan: evaluasi dimensi $[K] = M L^{-1} T^{n-2}$ dan buktikan $\mathrm{Re}_{MR}$ tak berdimensi.</p>
  <h4>Batas Cakupan</h4><p>Bukan buku reologi non-Newtonian; subbab ini hanya menandai batas berlaku definisi standar. Rujukan: White & Xue (2022), bab 5–6; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah penerapan Bab 7 pada fluida polimer atau lumpur pengeboran.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan viskositas terukur pada satu titik laju geser ke rumus $\mathrm{Re}$ standar untuk fluida pseudoplastik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bilangan Froude: Inersia versus Gravitasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bilangan Froude sebagai parameter utama aliran permukaan bebas (saluran terbuka, pelimpah, gelombang gravitasi) dan membandingkannya dengan kecepatan gelombang permukaan dangkal.</p>

  <details>
  <summary><h3>A. Definisi bilangan Froude dan konvensi pangkat dalam literatur</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bilangan Froude dari rasio gaya inersia–gravitasi dan menjelaskan perbedaan konvensi $\mathrm{Fr}$ vs $\mathrm{Fr}^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca selalu memeriksa definisi eksak $\mathrm{Fr}$ dalam referensi sebelum melakukan penskalaan.</p>
  <h4>Poin bahasan</h4><p>Definisi rekayasa standar $\mathrm{Fr} = V/\sqrt{gL}$; definisi kuadrat $\mathrm{Fr}^* = V^2/(gL)$ pada beberapa literatur fisika/hidraulika; interpretasi fisik rasio gaya inersia ($\rho V^2 L^2$) vs gaya gravitasi ($\rho g L^3$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{F_{\text{inersia}}}{F_{\text{gravitasi}}} \sim \frac{\rho V^2 L^2}{\rho g L^3} = \frac{V^2}{g L} = \mathrm{Fr}^2$. Maka $\mathrm{Fr} = \frac{V}{\sqrt{g L}}$ (standar White & Xue, 2022; Munson et al., 2018; Çengel & Cimbala, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sumber memakai bentuk akar atau kuadrat -> samakan definisi sepanjang satu proyek -> nyatakan rumus eksplisit di sebelah setiap angka $\mathrm{Fr}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir dengan $V = 3\,\text{m/s}$ pada saluran kedalaman $y = 0{,}5\,\text{m}$ ($g = 9{,}81\,\text{m/s}^2$): $\mathrm{Fr} = 3/\sqrt{9{,}81 \times 0{,}5} = 3/2{,}215 = 1{,}355$ (superkritis). Dalam konvensi kuadrat, nilainya $1{,}835$. Latihan: hitung $\mathrm{Fr}$ saat $V$ dinaikkan dua kali lipat pada kedalaman tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan struktur pelimpah beton penuh atau hidraulika bendungan rinci. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7 & bab 10; White & Xue (2022), bab 10.</p>
  <h4>Keterkaitan</h4><p>Rasio gaya melengkapi Bab 7 ($\mathrm{Re}$) dan Bab 10 ($\mathrm{We, Eu}$).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka $\mathrm{Fr}$ dari satu tabel yang memakai $V^2/(gL)$ dengan batas kritis $\mathrm{Fr} = 1$ (untuk $V/\sqrt{gL}$, kebetulan sama di 1 tetapi berbeda di semua nilai lain).</p>
  </details>

  <details>
  <summary><h3>B. Interpretasi kecepatan gelombang gravitasi dangkal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bilangan Froude dengan perbandingan kecepatan aliran terhadap kecepatan rambat gelombang permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memvisualisasikan arti fisis $\mathrm{Fr} < 1, = 1, > 1$ dari propagasi riak air.</p>
  <h4>Poin bahasan</h4><p>Kecepatan gelombang gravitasi air dangkal $c_w = \sqrt{g y}$; analogi akustik dengan bilangan Mach ($V/a$); penjalaran gangguan ke hulu vs hanyut ke hilir; pembentukan loncat air (<em>hydraulic jump</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk saluran terbuka persegi kedalaman $y$, $\mathrm{Fr} = V / c_w$ dengan $c_w = \sqrt{g y}$. Untuk penampang tak-persegi, gunakan kedalaman hidraulik $D = A/T_w$ ($T_w$ = lebar muka air).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan gelombang $c_w = \sqrt{g y}$ -> bandingkan terhadap kecepatan rata-rata $V$ -> amati apakah gangguan permukaan dapat merambat melawan arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran kedalaman $y = 1{,}0\,\text{m}$, $c_w = \sqrt{9{,}81 \times 1{,}0} = 3{,}132\,\text{m/s}$. Jika $V = 2{,}0\,\text{m/s}$, riak masih merambat ke hulu dengan laju efektif $c_w - V = 1{,}132\,\text{m/s}$ ($\mathrm{Fr} = 0{,}639$). Jika $V = 4{,}0\,\text{m/s}$, semua riak hanyut ke hilir ($\mathrm{Fr} = 1{,}277$). Latihan: tentukan kedalaman kritis $y_c$ untuk debit satuan $q = 2{,}5\,\text{m}^2/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Gelombang air dalam (<em>deep-water waves</em> dengan panjang gelombang $\lambda \ll y$) mengikuti $c_w = \sqrt{g\lambda/(2\pi)}$ dan tidak menjadi fokus utama bab ini. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7 & bab 10; White & Xue (2022), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan paralelisme elegan dengan bilangan Mach di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kedalaman maksimum saluran untuk penampang trapesium alih-alih kedalaman hidraulik $A/T_w$.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi aliran subkritis, kritis, dan superkritis</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan konsekuensi praktis tiga rezim bilangan Froude pada aliran permukaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan kendali hulu-hilir serta energi spesifik pada masing-masing rezim.</p>
  <h4>Poin bahasan</h4><p>Subkritis ($\mathrm{Fr} < 1$): dalam dan lambat, dikendalikan hilir; kritis ($\mathrm{Fr} = 1$): energi spesifik minimum; superkritis ($\mathrm{Fr} > 1$): dangkal dan cepat, dikendalikan hulu; fenomena loncat air sebagai disipasi energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi spesifik $E = y + \frac{V^2}{2g} = y + \frac{q^2}{2gy^2}$. Syarat minimum $dE/dy = 1 - \frac{q^2}{gy^3} = 1 - \mathrm{Fr}^2 = 0$, sehingga $\mathrm{Fr} = 1$ tepat terjadi saat energi spesifik minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $q = Q/B$ -> cari kedalaman kritis $y_c = (q^2/g)^{1/3}$ -> bandingkan kedalaman aktual $y$ dengan $y_c$ -> klasifikasikan rezim tanpa harus menghitung $\mathrm{Fr}$ berulang kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $q = 3{,}0\,\text{m}^2/\text{s}$: $y_c = (3{,}0^2/9{,}81)^{1/3} = (0{,}9174)^{1/3} = 0{,}972\,\text{m}$. Jika kedalaman aktual $y = 0{,}60\,\text{m} < y_c$, aliran pasti superkritis ($\mathrm{Fr} = 3/(0{,}60\sqrt{9{,}81\times 0{,}60}) = 2{,}061$). Latihan: hitung $E_{\min} = \frac{3}{2} y_c$ untuk kasus di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan profil muka air bertahap (<em>gradually varied flow</em> M1/M2/S1/S2). Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7 & bab 10; White & Xue (2022), bab 10.</p>
  <h4>Keterkaitan</h4><p>Mendukung penskalaan model saluran terbuka dan pelimpah di Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran pada saluran pipa tertutup penuh bergantung pada bilangan Froude (padahal gravitasi terkompensasi oleh tekanan hidrostatik bila tak ada permukaan bebas).</p>
  </details>

  <details>
  <summary><h3>D. Penerapan bilangan Froude pada model pelimpah dan saluran terbuka</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hubungan skala kecepatan dan debit ketika kesamaan Froude ditegakkan pada model laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi kecepatan, waktu, dan debit uji model skala $1:N$ dari data prototipe.</p>
  <h4>Poin bahasan</h4><p>Skala geometri $L_r = L_m/L_p$; dengan $g_m = g_p$, diperoleh $V_r = L_r^{1/2}$, $t_r = L_r^{1/2}$, dan $Q_r = L_r^{5/2}$; contoh aplikasi saluran irigasi dan bangunan pelimpah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\mathrm{Fr}_m = \mathrm{Fr}_p$ dengan $g_m = g_p$: $\frac{V_m}{\sqrt{L_m}} = \frac{V_p}{\sqrt{L_p}} \Rightarrow V_r = \frac{V_m}{V_p} = L_r^{1/2}$. Debit $Q = V A$ memberi $Q_r = V_r L_r^2 = L_r^{5/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rasio skala $L_r = L_m/L_p$ -> turunkan $V_r = L_r^{1/2}$ -> turunkan $Q_r = L_r^{5/2}$ -> hitung debit pompa laboratorium yang diperlukan -> cek apakah $\mathrm{Re}_m$ dan $\mathrm{We}_m$ masih cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Model pelimpah dibuat skala $1:25$ ($L_r = 1/25 = 0{,}04$). Jika debit banjir prototipe $Q_p = 500\,\text{m}^3/\text{s}$ dan $V_p = 10\,\text{m/s}$, maka kecepatan model $V_m = 10\sqrt{0{,}04} = 2{,}0\,\text{m/s}$ dan debit model $Q_m = 500 \times (0{,}04)^{2{,}5} = 500 / 3125 = 0{,}16\,\text{m}^3/\text{s}$. Latihan: hitung rasio skala waktu banjir $t_m/t_p$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji model kapal skala penuh (di luar cakupan seri ini sesuai Batas Cakupan). Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7 & bab 10; White & Xue (2022), bab 10.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dengan konflik Froude–Reynolds pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika panjang diperkecil $1:25$, maka debit uji juga cukup diperkecil $1:25$.</p>
  </details>

  <details>
  <summary><h3>E. Batas pengabaian tegangan permukaan dan viskositas pada model Froude</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran minimum model laboratorium agar efek kapiler dan viskos tidak merusak kesamaan gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan batas kedalaman dan panjang minimum pada perancangan model hidrolik kecil.</p>
  <h4>Poin bahasan</h4><p>Risiko model terlalu kecil: tegangan permukaan membentuk meniskus dan menghambat gelombang; viskositas mengubah lapisan batas; ambang praktis kedalaman minimum dan bilangan Weber/Reynolds.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai panduan konseptual di banyak laboratorium hidraulika, efek tegangan permukaan pada aliran air permukaan bebas perlu diwaspadai jika kedalaman aliran $y$ sangat kecil (orde beberapa milimeter hingga $< 15\,\text{mm}$–$20\,\text{mm}$), atau ketika bilangan Weber menjadi kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $y_m, V_m$ model -> cek bilangan Weber $\mathrm{We}_m = \rho V_m^2 y_m / \sigma$ -> cek bilangan Reynolds $\mathrm{Re}_m$ -> jika terlalu kecil, perbesar skala model atau gunakan model terdistorsi (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model skala $1:100$ menghasilkan kedalaman puncak pelimpah prototipe $0{,}5\,\text{m}$ menjadi hanya $y_m = 5\,\text{mm}$, meniskus air (skala panjang kapiler $\ell_c = \sqrt{\sigma/(\rho g)} = \sqrt{0{,}0728/(998\times 9{,}81)} = 2{,}73\,\text{mm}$) menjadi lebih dari separuh kedalaman aliran! Latihan: hitung $\ell_c$ untuk air dan raksa, lalu bandingkan.</p>
  <h4>Batas Cakupan</h4><p>Angka batas minimum laboratorium berbeda antar-fasilitas; selalu verifikasi dengan panduan pengujian resmi. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7 & bab 10; White & Xue (2022), bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke Bab 10 (Weber) dan Bab 15 (konflik similitud).</p>
  <h4>Kesalahan umum</h4><p>Memperkecil model hidraulika hingga skala meja ($1:500$) tanpa memeriksa pengaruh kapiler air.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bilangan Mach: Kompresibilitas dan Kecepatan Suara</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bilangan Mach sebagai indikator efek kompresibilitas gas, batas inkompresibel $\mathrm{Ma} < 0{,}3$, spektrum rezim kecepatan tinggi, dan peran rasio kalor jenis $\gamma$ dalam kesamaan gas.</p>

  <details>
  <summary><h3>A. Definisi bilangan Mach dan kecepatan suara gas ideal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bilangan Mach dengan sifat termodinamika fluida kompresibel dan akar dari rasio gaya inersia–elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\mathrm{Ma}$ secara akurat dengan memasukkan temperatur absolut (Kelvin).</p>
  <h4>Poin bahasan</h4><p>Kecepatan suara isentropik $a = \sqrt{(\partial p/\partial \rho)_s}$; untuk gas ideal $a = \sqrt{\gamma R T}$; definisi $\mathrm{Ma} = V / a$; hubungan dengan bilangan Cauchy $\mathrm{Ma}^2 = \rho V^2 / (\gamma p) = \mathrm{Ca}/\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Ma} = \frac{V}{a}$, dengan $a = \sqrt{\gamma R T}$. Untuk udara standar: $\gamma = 1{,}4$, $R = 287\,\text{J/(kg}\cdot\text{K)}$. Temperatur $T$ wajib dalam Kelvin ($T(\text{K}) = T({}^\circ\text{C}) + 273{,}15$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi temperatur ke Kelvin -> pilih $\gamma$ dan $R$ sesuai jenis gas -> hitung kecepatan suara $a$ -> bagi kecepatan aliran lokal $V$ dengan $a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara mengalir pada $T = 20\,{}^\circ\text{C} = 293{,}15\,\text{K}$ dan $V = 100\,\text{m/s}$: $a = \sqrt{1{,}4 \times 287 \times 293{,}15} = 343{,}2\,\text{m/s}$, sehingga $\mathrm{Ma} = 100/343{,}2 = 0{,}291$. Pada suhu dingin $-40\,{}^\circ\text{C} = 233{,}15\,\text{K}$, $a = 306{,}1\,\text{m/s}$ sehingga $\mathrm{Ma} = 0{,}327$. Latihan: hitung $\mathrm{Ma}$ dalam gas helium ($\gamma=1{,}67, R=2077\,\text{J/(kg}\cdot\text{K)}$) pada $V = 300\,\text{m/s}$ dan $T = 300\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gelombang kejut miring (<em>oblique shock</em>) atau aliran Fanno/Rayleigh penuh. Rujukan: White & Xue (2022), bab 9; Çengel & Cimbala (2024), bab 12.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3E (dimensi temperatur) dan sejajar dengan Bab 8 (bilangan Froude).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan temperatur dalam derajat Celsius ke dalam rumus $a = \sqrt{\gamma R T}$.</p>
  </details>

  <details>
  <summary><h3>B. Batas aproksimasi inkompresibel Ma < 0,3</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif mengapa aliran gas dengan $\mathrm{Ma} < 0{,}3$ lazim diperlakukan sebagai inkompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi tingkat kesalahan asumsi densitas konstan sebelum menerapkan persamaan Bernoulli standar.</p>
  <h4>Poin bahasan</h4><p>Hubungan tekanan dan densitas stagnasi isentropik; perluasan deret binomial untuk $\mathrm{Ma} \ll 1$; angka kritis perubahan densitas $\Delta \rho / \rho_0 < 5\%$ pada $\mathrm{Ma} = 0{,}3$; kasus pengecualian aliran pipa sangat panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\rho_0}{\rho} = \left(1 + \frac{\gamma - 1}{2}\mathrm{Ma}^2\right)^{1/(\gamma - 1)} \approx 1 + \frac{1}{2}\mathrm{Ma}^2$. Untuk udara ($\gamma = 1{,}4$) pada $\mathrm{Ma} = 0{,}3$: $\rho_0/\rho = (1 + 0{,}2 \times 0{,}09)^{2{,}5} = 1{,}0456$, artinya perubahan densitas sekitar $4{,}6\% < 5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathrm{Ma}$ maksimum lokal dalam domain aliran -> evaluasi $\rho_0/\rho - 1$ -> bila $\mathrm{Ma} < 0{,}3$ dan tak ada pemanasan kuat, asumsi $\rho$ konstan dapat diterima untuk rekayasa awal -> jika $\mathrm{Ma} \ge 0{,}3$, wajib perhitungkan kompresibilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa perubahan densitas pada $\mathrm{Ma} = 0{,}5$ ($\gamma=1{,}4$): $\rho_0/\rho = (1 + 0{,}2 \times 0{,}25)^{2{,}5} = (1{,}05)^{2{,}5} = 1{,}1297$ (perubahan $\approx 13\%$, asumsi inkompresibel gagal!). Latihan: hitung $\mathrm{Ma}$ tepat ketika $\Delta\rho/\rho = 1\%$ untuk udara.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian berlaku jika terjadi perbedaan temperatur signifikan ($\Delta T / T_0 > 5\%$) meski $\mathrm{Ma}$ kecil. Rujukan: White & Xue (2022), bab 9; Çengel & Cimbala (2024), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi pagar keputusan di Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan suara permukaan laut $340\,\text{m/s}$ untuk mengevaluasi aliran gas panas atau gas ringan seperti helium/hidrogen.</p>
  </details>

  <details>
  <summary><h3>C. Spektrum rezim aliran berdasarkan bilangan Mach</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakteristik fisik aliran inkompresibel, subsonik, transonik, supersonik, dan hipersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perubahan sifat perambatan sinyal tekanan dan struktur gelombang di tiap rezim $\mathrm{Ma}$.</p>
  <h4>Poin bahasan</h4><p>Inkompresibel ($\mathrm{Ma} < 0{,}3$); subsonik kompresibel ($0{,}3 \le \mathrm{Ma} < 0{,}8$); transonik ($0{,}8 \le \mathrm{Ma} \le 1{,}2$): kantong supersonik lokal & gelombang kejut; supersonik ($1{,}2 < \mathrm{Ma} < 5$): kerucut Mach; hipersonik ($\mathrm{Ma} \ge 5$): pemanasan aerodinamik dan disosiasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kerucut Mach untuk aliran supersonik: $\sin \alpha_M = \frac{1}{\mathrm{Ma}}$. Pada $\mathrm{Ma} = 2{,}0$, $\alpha_M = 30^\circ$. Untuk $\mathrm{Ma} < 1$, gangguan tekanan merambat ke seluruh domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $\mathrm{Ma}$ aliran bebas -> periksa apakah percepatan lokal di sekitar benda dapat mendorong $\mathrm{Ma}_{lokal} > 1$ (transonik) -> pilih teori atau fasilitas uji yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah nosel berkecepatan $\mathrm{Ma} = 2{,}5$, sudut kerucut gangguan Mach adalah $\alpha_M = \arcsin(1/2{,}5) = \arcsin(0{,}4) = 23{,}58^\circ$. Latihan: jelaskan mengapa pesawat yang terbang di $\mathrm{Ma}_\infty = 0{,}82$ sudah mengalami gelombang kejut pada permukaan atas sayapnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian pesawat skala penuh (di luar cakupan seri ini). Rujukan: White & Xue (2022), bab 9; Çengel & Cimbala (2024), bab 12.</p>
  <h4>Keterkaitan</h4><p>Memberikan kerangka fisik untuk konflik $\mathrm{Re}$–$\mathrm{Ma}$ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang kejut baru muncul setelah kecepatan aliran bebas $\mathrm{Ma}_\infty$ tepat melampaui $1{,}0$.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan tekanan stagnasi isentropik dan koreksi kompresibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perbedaan antara rumus Bernoulli inkompresibel dengan tekanan stagnasi kompresibel pada kecepatan sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi kompresibilitas pada pembacaan tabung Pitot-statis.</p>
  <h4>Poin bahasan</h4><p>Rumus stagnasi isentropik $p_0/p$; deret Taylor $(p_0 - p)/(\frac{1}{2}\rho V^2) = 1 + \frac{\mathrm{Ma}^2}{4} + \frac{2-\gamma}{24}\mathrm{Ma}^4 + \dots$; contoh galat pengukuran kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{p_0}{p} = \left(1 + \frac{\gamma - 1}{2}\mathrm{Ma}^2\right)^{\gamma/(\gamma - 1)}$. Faktor koreksi tekanan dinamik: $C_k = 1 + \frac{\mathrm{Ma}^2}{4} + \frac{2-\gamma}{24}\mathrm{Ma}^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $p_0$ dan $p$ -> hitung rasio $p_0/p$ -> jika $(p_0 - p)/p < 0{,}06$ (sekitar $\mathrm{Ma} < 0{,}3$), rumus Pitot inkompresibel memberi galat $< 2{,}3\%$ -> selain itu gunakan rumus isentropik penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk udara ($\gamma = 1{,}4$) pada $\mathrm{Ma} = 0{,}3$: $C_k \approx 1 + (0{,}09)/4 + (0{,}6/24)(0{,}0081) = 1 + 0{,}0225 + 0{,}0002 = 1{,}0227$ (tekanan dinamik terukur $2{,}27\%$ lebih tinggi dari inkompresibel). Latihan: hitung $C_k$ pada $\mathrm{Ma} = 0{,}6$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran isentropik subsonik (tidak ada gelombang kejut di depan ujung tabung Pitot). Rujukan: White & Xue (2022), bab 9; Çengel & Cimbala (2024), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bilangan Mach dengan koefisien tekanan/Euler di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gelombang kejut normal di depan tabung Pitot ketika mengukur aliran supersonik.</p>
  </details>

  <details>
  <summary><h3>E. Peran rasio kalor jenis gamma dalam kesamaan gas berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kesamaan $\mathrm{Ma}$ saja tidak cukup jika model diuji dengan gas yang berbeda dari prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasukkan $\gamma$ sebagai grup tak berdimensi independen pada uji model kompresibel.</p>
  <h4>Poin bahasan</h4><p>Munculnya $\gamma = c_p/c_v$ dari analisis dimensi Bab 3E; perbedaan $\gamma$ gas monoatomik (He, Ar: $1{,}67$), diatomik (udara, $\text{N}_2$: $1{,}40$), dan poliatomik ($\text{CO}_2$, $\text{SF}_6$: $\approx 1{,}29$ / $1{,}10$); dampak pada hubungan isentropik.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kesamaan kompresibel lengkap memerlukan $(\mathrm{Ma}_m = \mathrm{Ma}_p)$ DAN $(\gamma_m = \gamma_p)$. Bila udara diganti gas berat $\text{SF}_6$ demi menaikkan $\mathrm{Re}$, perbedaan $\gamma$ menciptakan distorsi rasio tekanan dan temperatur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa $\gamma$ fluida prototipe dan fluida uji -> jika sama ($\text{N}_2$ vs udara), kesamaan kompresibel murni tercapai -> jika berbeda, dokumentasikan bias rasio tekanan kritis $p^*/p_0 = (2/(\gamma+1))^{\gamma/(\gamma-1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan rasio tekanan kritis nosel: udara ($\gamma = 1{,}40$) memberi $p^*/p_0 = (2/2{,}4)^{3{,}5} = 0{,}5283$; helium ($\gamma = 1{,}67$) memberi $p^*/p_0 = (2/2{,}67)^{1{,}67/0{,}67} = 0{,}4867$ (selisih hampir $8\%$). Latihan: hitung $p^*/p_0$ untuk $\text{CO}_2$ ($\gamma = 1{,}29$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan efek gas nyata dan faktor kompresibilitas $Z \neq 1$ berada di luar cakupan pengantar ini. Rujukan: White & Xue (2022), bab 9; Çengel & Cimbala (2024), bab 12.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis konflik $\mathrm{Re}$–$\mathrm{Ma}$ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menguji model dengan gas $\text{CO}_2$ lalu menganggap distribusi tekanan pada $\mathrm{Ma} = 0{,}9$ identik dengan udara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Bilangan Weber dan Bilangan Euler: Kapilaritas dan Tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi lima bilangan tak berdimensi utama dengan mengulas bilangan Weber (efek tegangan permukaan) dan bilangan Euler/angka kavitasi (gaya tekanan diferensial).</p>

  <details>
  <summary><h3>A. Definisi bilangan Weber dan rasio inersia terhadap kapilaritas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bilangan Weber dan menjelaskan kapan gaya tegangan permukaan mendominasi atau dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\mathrm{We}$ dan mengenali dominansi kapiler pada tetesan, jet kecil, dan gelembung.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{We} = \rho V^2 L / \sigma$; rasio gaya inersia ($\rho V^2 L^2$) vs gaya kapiler ($\sigma L$); catatan varian akar $\sqrt{\mathrm{We}}$ di beberapa sumber; panjang karakteristik tetesan/jet.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{We} = \frac{F_{\text{inersia}}}{F_{\text{kapiler}}} \sim \frac{\rho V^2 L^2}{\sigma L} = \frac{\rho V^2 L}{\sigma}$. Satuan SI tegangan permukaan $\sigma$: $\text{N/m}$ ($\text{kg/s}^2$). Untuk air–udara pada $20\,{}^\circ\text{C}$, $\sigma \approx 0{,}0728\,\text{N/m}$ (White & Xue, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pasangan antarmuka fluida (air–udara, minyak–air) -> ambil nilai $\sigma$ pada temperatur kerja -> pilih ukuran karakteristik (diameter tetesan $d$ atau lebar celah) -> hitung $\mathrm{We}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Semprotan tetesan air $d = 2\,\text{mm} = 0{,}002\,\text{m}$ keluar dengan $V = 5\,\text{m/s}$ ($\rho=998\,\text{kg/m}^3, \sigma=0{,}0728\,\text{N/m}$): $\mathrm{We} = (998)(25)(0{,}002)/0{,}0728 = 685{,}4$. Untuk riak lambat $V=0{,}1\,\text{m/s}$ pada $d=2\,\text{mm}$: $\mathrm{We} = 0{,}274$ (kapilaritas dominan). Latihan: hitung $\mathrm{We}$ pada tetesan bahan bakar diesel $d = 50\,\mu\text{m}, V = 40\,\text{m/s}, \rho = 840\,\text{kg/m}^3, \sigma = 0{,}028\,\text{N/m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia surfaktan maupun teori sudut kontak dinamis secara mendalam. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas pengabaian tegangan permukaan pada Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa $\sigma$ turun drastis bila air terkontaminasi deterjen atau minyak.</p>
  </details>

  <details>
  <summary><h3>B. Domain aplikasi bilangan Weber: atomisasi, tetesan, dan lapisan tipis</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fenomena fluida nyata yang dikendalikan oleh nilai kritis bilangan Weber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan nilai $\mathrm{We}$ dengan kemungkinan pemecahan tetesan atau stabilitas gelombang kapiler.</p>
  <h4>Poin bahasan</h4><p>Pemecahan tetesan sekunder (<em>droplet breakup</em>) dalam aliran udara ($\mathrm{We}_g$ kritis orde $\sim 12$ untuk <em>bag breakup</em>); kestabilan jet cair; mikrofluida dan inkjet; riak kapiler permukaan air.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tetesan cair bergerak dalam gas berkerapatan $\rho_g$: $\mathrm{We}_g = \rho_g V_{\text{rel}}^2 d / \sigma$. Bila $\mathrm{We}_g$ melampaui ambang kritis ($\sim 10$–$12$ pada viskositas rendah), tekanan dinamik gas merobek tetesan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kerapatan gas $\rho_g$ (bukan cairan!) saat mengevaluasi gaya aerodinamik yang memecah tetesan di udara -> bandingkan $\mathrm{We}_g$ dengan ambang pemecahan -> periksa juga viskositas tetesan (bilangan Ohnesorge, Bab 11E).</p>
  <h4>Contoh &amp; latihan</h4><p>Tetesan hujan $d = 4\,\text{mm}$ jatuh di udara ($\rho_g = 1{,}2\,\text{kg/m}^3$) pada kecepatan terminal $V = 9\,\text{m/s}$: $\mathrm{We}_g = (1{,}2)(81)(0{,}004)/0{,}0728 = 5{,}34$. Jika ukuran membesar menjadi $d = 8\,\text{mm}$ pada $V=9\,\text{m/s}$, $\mathrm{We}_g = 10{,}7$, mendekati batas pecah! Latihan: hitung kecepatan minimum agar tetesan air $d = 3\,\text{mm}$ mencapai $\mathrm{We}_g = 12$.</p>
  <h4>Batas Cakupan</h4><p>Perilaku kinetik tumbukan tetesan berkecepatan tinggi pada dinding panas (efek Leidenfrost) di luar cakupan bab ini. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke bilangan Bond dan Ohnesorge di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai massa jenis cairan $\rho_l$ alih-alih gas $\rho_g$ saat menghitung kriteria aerodinamik pemecahan tetesan.</p>
  </details>

  <details>
  <summary><h3>C. Definisi bilangan Euler dan koefisien tekanan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan bilangan Euler sebagai perbandingan penurunan tekanan terhadap energi kinetik per satuan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kedua konvensi penulisan $\mathrm{Eu}$ yang lazim di buku teks fluida.</p>
  <h4>Poin bahasan</h4><p>Konvensi $\mathrm{Eu} = \Delta p / (\rho V^2)$ (Munson et al., 2018; White & Xue, 2022) vs faktor $1/2$: $C_p = (p - p_\infty)/(\frac{1}{2}\rho V^2)$; sifat $\mathrm{Eu}$ pada aliran inviskos vs viskos.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Eu} = \frac{\Delta p}{\rho V^2}$, dan koefisien tekanan $C_p = \frac{p - p_\infty}{\frac{1}{2}\rho V^2} = 2\,\mathrm{Eu}$. Dalam persamaan Bernoulli ideal tanpa rugi gesek, $\Delta p = \frac{1}{2}\rho V^2$ memberi $\mathrm{Eu} = 0{,}5$ ($C_p = 1{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek apakah faktor $1/2$ disertakan dalam definisi laporan -> ubah seluruh data $\Delta p$ ke $\mathrm{Eu}$ atau $C_p$ -> periksa konsistensi pada titik stagnasi ($C_p = 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan tekanan pada suatu katup saat air ($\rho=998\,\text{kg/m}^3$) mengalir pada $V = 2{,}5\,\text{m/s}$ adalah $\Delta p = 18\,\text{kPa}$. Diperoleh $\mathrm{Eu} = 18{.}000 / (998 \times 6{,}25) = 2{,}886$. Latihan: hitung nilai $C_p$ pada titik stagnasi dan pada titik yang memiliki kecepatan lokal $1{,}5 V_\infty$ menurut Bernoulli ideal.</p>
  <h4>Batas Cakupan</h4><p>Kehilangan minor katup dan sambungan pipa secara katalog dibahas pada Buku 08. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada normalisasi suku gradien tekanan Navier-Stokes di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan faktor kehilangan tekanan $K_L = \Delta p / (\frac{1}{2}\rho V^2)$ dengan $\mathrm{Eu} = \Delta p / (\rho V^2)$ (selisih faktor 2).</p>
  </details>

  <details>
  <summary><h3>D. Angka kavitasi sebagai varian penting bilangan Euler</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan angka kavitasi untuk menilai risiko penguapan lokal fluida cair di daerah bertekanan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung angka kavitasi pada pompa, turbin, atau venturi dari tekanan absolut dan tekanan uap.</p>
  <h4>Poin bahasan</h4><p>Definisi $\sigma_c = (p_\infty - p_v)/(\frac{1}{2}\rho V^2)$ (atau tanpa $1/2$ di sebagian sumber); kewajiban memakai *<em>tekanan absolut</em><em> (bukan </em>gauge*); ketergantungan kuat $p_v(T)$ terhadap temperatur.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_c = \frac{p_\infty - p_v}{\frac{1}{2}\rho V^2}$, dengan $p_\infty$ tekanan referensi absolut dan $p_v$ tekanan uap jenuh absolut. Untuk air: $p_v(20\,{}^\circ\text{C}) \approx 2{,}34\,\text{kPa}$; $p_v(60\,{}^\circ\text{C}) \approx 19{,}9\,\text{kPa}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi semua tekanan ukur menjadi tekanan absolut ($p_{\text{abs}} = p_{\text{gauge}} + p_{\text{atm}}$) -> ambil $p_v$ sesuai temperatur cairan -> hitung $\sigma_c$ -> bandingkan dengan $\sigma_{c,\text{kritis}}$ desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Air ($\rho=998\,\text{kg/m}^3, T=20\,{}^\circ\text{C}$) mengalir pada $p_\infty = 101{,}3\,\text{kPa}$ absolut dan $V = 12\,\text{m/s}$. Maka $\sigma_c = (101{.}300 - 2{.}340) / (0{,}5 \times 998 \times 144) = 98{.}960 / 71{.}856 = 1{,}377$. Bila air memanas ke $60\,{}^\circ\text{C}$, $\sigma_c$ anjlok ke $(101{.}300 - 19{.}900)/71{.}856 = 1{,}133$. Latihan: hitung $V$ maksimum sebelum $\sigma_c = 1{,}0$ pada $20\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Desain NPSH pompa sentrifugal penuh termasuk dalam rumpun turbomachinery terkait. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata pentingnya memilih tekanan absolut sebagaimana dibahas pada Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan <em>gauge</em> (termasuk nilai negatif di sisi isap) langsung ke dalam pembilang rumus kavitasi.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan Euler sebagai variabel dependen vs parameter kendali</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran $\mathrm{Eu}$ saat menjadi keluaran aliran inkompresibel dari perannya sebagai parameter input kavitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kapan $\mathrm{Eu}$ dikontrol di laboratorium dan kapan ia diukur sebagai hasil uji.</p>
  <h4>Poin bahasan</h4><p>Pada aliran inkompresibel satu fasa tertutup: $\Delta p$ hanya ditentukan oleh $\mathrm{Re}$ dan geometri, jadi $\mathrm{Eu} = \Phi(\mathrm{Re}, \text{geom})$ adalah variabel dependen; pada aliran berkavitasi: tekanan latar $p_\infty - p_v$ adalah input bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan: (a) aliran pipa tertutup $\mathrm{Eu} = \frac{f}{2}\frac{L}{D} = \Phi(\mathrm{Re}, \varepsilon/D, L/D)$; (b) terowongan kavitasi $C_D = \Phi(\mathrm{Re}, \sigma_c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah level tekanan absolut sistem mengubah sifat fisik fluida (kavitasi/kompresibilitas) -> jika tidak, cukup atur $\mathrm{Re}$ dan ukur $\mathrm{Eu}$ -> jika ya, wajib atur $\sigma_c$ atau $\mathrm{Ma}$ secara independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengujian pipa air bebas kavitasi, menaikkan tekanan sistem dari $2\,\text{bar}$ ke $10\,\text{bar}$ tidak mengubah $\Delta p$ atau $\mathrm{Eu}$ (karena air hampir inkompresibel). Namun dalam uji baling-baling laut, menurunkan tekanan ruangan uji menurunkan $\sigma_c$ dan memicu gelembung kavitasi. Latihan: klasifikasikan peran $\mathrm{Eu}$ pada pengujian katup kupu-kupu di dalam pipa air.</p>
  <h4>Batas Cakupan</h4><p>Aliran dua fasa cair-uap non-kesetimbangan dibahas pada referensi khusus kavitasi. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan klasifikasi parameter kendali untuk Bab 13 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuang biaya membangun tangki uji bertekanan tinggi untuk aliran satu fasa tanpa kavitasi karena salah mengira $\mathrm{Eu}$ wajib disamakan secara eksternal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Bilangan Tak Berdimensi Pendukung dalam Mekanika Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi lima bilangan utama dengan enam grup tak berdimensi pendukung yang sering muncul pada aliran tak tunak, aliran gas langka, antarmuka kapiler-gravitasi, dan gaya aerodinamika.</p>

  <details>
  <summary><h3>A. Bilangan Strouhal untuk aliran tak tunak dan vortex shedding</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bilangan Strouhal untuk mengkarakterisasi frekuensi osilasi periodik aliran di belakang benda tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi frekuensi pelepasan pusaran (<em>vortex shedding</em>) pada silinder dan mengevaluasi risiko resonansi struktur.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{St} = f L / V$; fenomena jalan pusaran von Kármán; nilai $\mathrm{St} \approx 0{,}20$–$0{,}21$ pada silinder bundar dalam rentang subkritis ($10^3 < \mathrm{Re} < 2\times 10^5$); bahaya getaran terinduksi aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{St} = \frac{f L}{V}$, dengan $f\,[\text{Hz} = \text{s}^{-1}]$, $L$ lebar proyeksi benda melintang aliran, dan $V$ kecepatan aliran bebas. Pada kasus aliran osilasi umum, $1/\mathrm{St}$ mengukur skala waktu konvektif relatif terhadap periode osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathrm{Re}$ silinder terlebih dahulu -> tentukan nilai $\mathrm{St}(\mathrm{Re})$ dari kurva eksperimen -> hitung $f = \mathrm{St} \cdot V / D$ -> bandingkan $f$ dengan frekuensi natural struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Angin bertiup $V = 15\,\text{m/s}$ melewati cerobong silinder $D = 0{,}5\,\text{m}$ ($\nu = 1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$): $\mathrm{Re} = 5{,}0\times 10^5$ atau untuk $V = 6\,\text{m/s}$, $\mathrm{Re} = 2{,}0\times 10^5$ (masih dekat subkritis, $\mathrm{St} \approx 0{,}20$). Diperoleh frekuensi pusaran $f = 0{,}20 \times 6 / 0{,}5 = 2{,}40\,\text{Hz}$. Latihan: hitung $f$ untuk kabel listrik $D = 20\,\text{mm}$ pada angin $V = 10\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga dinamika struktur (FSI) penuh. Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konteks Rayleigh (1915) pada Subbab 2B dan muncul kembali di Navier-Stokes tak berdimensi (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathrm{St} = 0{,}20$ tetap berlaku untuk penampang persegi tajam atau di luar rentang $\mathrm{Re}$ silinder subkritis.</p>
  </details>

  <details>
  <summary><h3>B. Bilangan Cauchy dan hubungannya dengan elastisitas curah fluida</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan bilangan Cauchy sebagai ukuran efek kompresibilitas fluida cair maupun gas melalui modulus curah $E_v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kapan $\mathrm{Ca}$ dipakai (cairan bertekanan/palu air) dibandingkan $\mathrm{Ma}$ (gas).</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{Ca} = \rho V^2 / E_v$; sifat modulus curah air ($E_v \approx 2{,}2\,\text{GPa}$); kesetaraan $\mathrm{Ca} = \mathrm{Ma}^2$ untuk cairan dan $\mathrm{Ca} = \gamma \mathrm{Ma}^2$ untuk gas ideal; contoh lonjakan tekanan transien.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Ca} = \frac{\rho V^2}{E_v}$, dengan $E_v = \rho \left(\frac{\partial p}{\partial \rho}\right)_s$ bersatuan $\text{Pa}$. Karena kecepatan suara $a = \sqrt{E_v/\rho}$, maka secara identik $\mathrm{Ca} = (V/a)^2 = \mathrm{Ma}^2$ untuk fluida umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil modulus curah $E_v$ dari tabel sifat fluida -> hitung $\mathrm{Ca}$ -> untuk cairan normal dengan $V$ beberapa m/s, periksa bahwa $\mathrm{Ca} \ll 1$ sehingga elastisitas cairan dapat diabaikan pada aliran tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Air ($\rho = 998\,\text{kg/m}^3, E_v = 2{,}15\times 10^9\,\text{Pa}$) mengalir dengan $V = 5\,\text{m/s}$: $\mathrm{Ca} = (998)(25)/(2{,}15\times 10^9) = 1{,}16 \times 10^{-5} \ll 1$. Namun kecepatan suara dalam air cukup tinggi: $a = \sqrt{2{,}15\times 10^9 / 998} = 1{.}468\,\text{m/s}$. Latihan: hitung $\mathrm{Ca}$ untuk minyak hidrolik ($\rho = 870\,\text{kg/m}^3, E_v = 1{,}5\,\text{GPa}$) pada $V = 10\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perambatan gelombang <em>water hammer</em> Joukowsky secara penuh (ranah jaringan pipa). Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan kompresibilitas Bab 9 ke fluida cair.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $E_v$ air bebas gelembung untuk campuran air-udara (kandungan udara kecil saja menjatuhkan $E_v$ secara drastis).</p>
  </details>

  <details>
  <summary><h3>C. Bilangan Knudsen dan batas keabsahan asumsi kontinum</h3></summary>
  <p><strong>Catatan:</strong> Menilai batas fisik tempat persamaan Navier-Stokes dan syarat batas tanpa selip (<em>no-slip</em>) mulai gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah ukuran geometri mikro atau tekanan sangat rendah masih berada dalam rezim kontinum.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{Kn} = \lambda / L$; jalur bebas rata-rata molekul $\lambda$; rezim kontinum ($\mathrm{Kn} < 0{,}01$), aliran selip ($0{,}01 \le \mathrm{Kn} < 0{,}1$), transisi ($0{,}1 \le \mathrm{Kn} < 10$), dan aliran molekul bebas ($\mathrm{Kn} \ge 10$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Kn} = \frac{\lambda}{L}$. Untuk udara pada kondisi atmosfer standar ($1\,\text{atm}, 20\,{}^\circ\text{C}$), $\lambda \approx 68\,\text{nm} = 6{,}8\times 10^{-8}\,\text{m}$. Hubungan kinetik gas: $\mathrm{Kn} \propto \mathrm{Ma}/\mathrm{Re}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan skala panjang terkecil saluran $L$ -> tentukan $\lambda$ gas pada tekanan dan temperatur kerja -> hitung $\mathrm{Kn}$ -> pastikan $\mathrm{Kn} < 0{,}01$ sebelum memakai model kontinum.</p>
  <h4>Contoh &amp; latihan</h4><p>Mikrokanal gas udara $L = 1\,\mu\text{m} = 10^{-6}\,\text{m}$ pada $1\,\text{atm}$: $\mathrm{Kn} = 68\,\text{nm} / 1000\,\text{nm} = 0{,}068$. Nilai ini berada pada rezim aliran selip ($0{,}01$–$0{,}1$), sehingga kondisi batas tanpa selip tidak lagi akurat! Latihan: hitung $\mathrm{Kn}$ pada pipa $D = 10\,\text{mm}$ yang beroperasi pada tekanan rendah $p = 1\,\text{Pa}$ (dengan $\lambda \propto 1/p$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Boltzmann maupun simulasi DSMC (<em>Direct Simulation Monte Carlo</em>). Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas asumsi dasar mekanika fluida kontinum sebelum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat batas tanpa selip di mikrokanal gas tekanan rendah tanpa memeriksa $\mathrm{Kn}$.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan Bond (Eötvös): kompetisi gravitasi versus kapilaritas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gaya apung/gravitasi terhadap gaya tegangan permukaan pada gelembung, tetesan, dan permukaan bebas statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan bentuk antarmuka (bulat sempurna vs pipih) dari orde besaran $\mathrm{Bo}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{Bo} = \Delta \rho g L^2 / \sigma$; kaitannya dengan rasio $(L/\ell_c)^2$ di mana $\ell_c = \sqrt{\sigma/(\Delta\rho g)}$; transisi tetesan sferis ($\mathrm{Bo} \ll 1$) ke tetesan pipih ($\mathrm{Bo} \gg 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Bo} = \frac{\Delta \rho g L^2}{\sigma} = \left(\frac{L}{\ell_c}\right)^2$, dengan $\Delta \rho = |\rho_1 - \rho_2|$ adalah selisih massa jenis dua fasa. Perhatikan pula hubungan $\mathrm{Bo} = \mathrm{We}/\mathrm{Fr}^2$ bila $\rho_2 \ll \rho_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta \rho$ kedua fasa -> ambil $\sigma$ antarmuka -> masukkan ukuran karakteristik $L$ -> evaluasi apakah $\mathrm{Bo} \ll 1$ (kapiler menang) atau $\mathrm{Bo} \gg 1$ (gravitasi menang).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tetesan air kecil $d = 1\,\text{mm}$ di udara ($\Delta\rho \approx 997\,\text{kg/m}^3, \sigma = 0{,}0728\,\text{N/m}$): $\mathrm{Bo} = (997)(9{,}81)(10^{-6})/0{,}0728 = 0{,}134$ (bentuk cenderung bulat). Untuk genangan besar $d = 20\,\text{mm}$: $\mathrm{Bo} = 53{,}7$ (pipih karena gravitasi). Latihan: hitung diameter saat $\mathrm{Bo} = 1$ untuk gelembung udara dalam air.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada keseimbangan bentuk dasar; dinamika gerak naik gelembung non-sferis hanya diringkas secara kualitatif. Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan batas kapiler model hidraulika pada Bab 8E dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan massa jenis cairan saja alih-alih selisih $\Delta \rho$ pada sistem cair–cair yang berdensitas mirip.</p>
  </details>

  <details>
  <summary><h3>E. Bilangan Ohnesorge: peran viskositas dalam dinamika tetesan</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi kecepatan $V$ dari kombinasi $\mathrm{We}$ dan $\mathrm{Re}$ untuk memisahkan pengaruh viskositas pada stabilitas jet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah viskositas cairan akan meredam pemecahan tetesan atau mempermudahnya.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{Oh} = \sqrt{\mathrm{We}}/\mathrm{Re} = \mu / \sqrt{\rho \sigma L}$; aplikasi pada pencetakan <em>inkjet</em> ($0{,}1 < \mathrm{Oh} < 1$ sebagai jendela pencetakan stabil umum); kaitan dengan bilangan Laplace $\mathrm{La} = 1/\mathrm{Oh}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Oh} = \frac{\sqrt{\mathrm{We}}}{\mathrm{Re}} = \frac{\mu}{\sqrt{\rho \sigma L}}$. Perhatikan bahwa $\mathrm{Oh}$ murni bergantung pada sifat fluida dan geometri $L$, tidak bergantung pada kecepatan aliran $V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\sqrt{\rho \sigma L}$ -> bagi $\mu$ dengan nilai tersebut -> periksa apakah $\mathrm{Oh} \ll 1$ (redaman viskos lemah) atau $\mathrm{Oh} \ge 1$ (gaya viskos kuat mencegah pembentukan tetesan satelit atau memecah jet).</p>
  <h4>Contoh &amp; latihan</h4><p>Tetesan tinta pada nosel <em>inkjet</em> $D = 50\,\mu\text{m} = 5\times 10^{-5}\,\text{m}$ ($\rho=1050\,\text{kg/m}^3, \sigma=0{,}035\,\text{N/m}, \mu=0{,}004\,\text{Pa}\cdot\text{s}$): $\sqrt{\rho \sigma D} = \sqrt{1050 \times 0{,}035 \times 5\times 10^{-5}} = 0{,}04287\,\text{Pa}\cdot\text{s}$, sehingga $\mathrm{Oh} = 0{,}004/0{,}04287 = 0{,}0933$. Latihan: hitung ulang jika $\mu$ dinaikkan menjadi $0{,}012\,\text{Pa}\cdot\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi desain kepala cetak komersial atau reologi tinta non-Newtonian. Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Contoh nyata transformasi bebas basis grup $\Pi$ sesuai Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan jet harus diketahui sebelum dapat menghitung bilangan Ohnesorge.</p>
  </details>

  <details>
  <summary><h3>F. Koefisien gaya dan gesekan tak berdimensi sebagai Pi dependen</h3></summary>
  <p><strong>Catatan:</strong> Merangkum koefisien tak berdimensi keluaran utama rekayasa ($C_D, C_L, C_f, C_M$) beserta perbedaan luas referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca selalu memeriksa definisi luas referensi ($A_{\text{frontal}}$ vs $A_{\text{planform}}$) sebelum membandingkan koefisien antar-studi.</p>
  <h4>Poin bahasan</h4><p>Koefisien hambat $C_D = F_D/(\frac{1}{2}\rho V^2 A)$; koefisien angkat $C_L = F_L/(\frac{1}{2}\rho V^2 A)$; koefisien gesekan kulit $C_f = \tau_w/(\frac{1}{2}\rho V^2)$; koefisien momen $C_M = M/(\frac{1}{2}\rho V^2 A L)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_D = \frac{F_D}{\frac{1}{2}\rho V^2 A_\text{ref}}$. Pada benda tumpul (bola, mobil, silinder) dipakai luas frontal $A_f$; pada sayap/airfoil dipakai luas bidang datar (<em>planform</em>) $S = b \cdot c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan jenis benda -> identifikasi konvensi luas referensi standar -> hitung tekanan dinamik $q_\infty = \frac{1}{2}\rho V^2$ -> bagi gaya dengan $q_\infty A_{\text{ref}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder melintang ($D = 0{,}1\,\text{m}, L = 1{,}0\,\text{m}$) mengalami gaya hambat $F_D = 120\,\text{N}$ dalam aliran air ($\rho=998\,\text{kg/m}^3, V=1{,}5\,\text{m/s}$). Luas frontal $A_f = D L = 0{,}1\,\text{m}^2$, $q_\infty = 0{,}5(998)(2{,}25) = 1{.}122{,}75\,\text{Pa}$. Maka $C_D = 120 / (1122{,}75 \times 0{,}1) = 1{,}069$. Latihan: jelaskan mengapa nilai $C_D$ sayap berdasarkan luas frontal jauh lebih besar daripada berdasarkan luas planform.</p>
  <h4>Batas Cakupan</h4><p>Faktor gesekan pipa Darcy $f = 4 C_f$ hanya disinggung definisinya; pembahasan rinci ada di Buku 07. Rujukan: White & Xue (2022), bab 5; Çengel & Cimbala (2024), bab 7; Barenblatt (1996).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bilangan tak berdimensi (Bab 7–11) menuju persamaan Navier-Stokes di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $C_D$ dua kendaraan tanpa mengecek apakah luas frontal atau luas spion ikut dimasukkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Nondimensionalisasi Persamaan Pengatur Navier-Stokes</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan bilangan tak berdimensi langsung dari persamaan diferensial kekekalan massa dan momentum, melengkapi metode aljabar Buckingham Pi dengan wawasan orde besaran suku fisik.</p>

  <details>
  <summary><h3>A. Pemilihan skala referensi karakteristik (L, U, T0, P0)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan skala pembagi yang tepat sehingga setiap variabel tak berdimensi bernilai orde satuan $\mathcal{O}(1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa pemilihan skala yang buruk mengaburkan perbandingan suku dominan dan suku kecil.</p>
  <h4>Poin bahasan</h4><p>Variabel bintang: $\mathbf{x}^* = \mathbf{x}/L$, $\mathbf{u}^* = \mathbf{u}/U$, $t^* = t/T_0$ (pilihan konvektif $L/U$ atau osilasi $1/f$), $p^* = (p - p_\infty)/P_0$ (pilihan inersia $\rho U^2$ atau viskos $\mu U / L$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala tekanan bergantung rezim: aliran inersia tinggi memakai $P_0 = \rho U^2$; aliran Stokes lambat memakai $P_0 = \mu U / L$. Operator nabla berubah menjadi $\nabla = \frac{1}{L}\nabla^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rezim utama -> pilih skala $L$ dan $U$ fisik -> pilih $T_0$ dan $P_0$ yang menghasilkan variabel $\mathcal{O}(1)$ -> substitusi ke seluruh turunan parsial menggunakan aturan rantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aliran tunak inkompresibel di atas bola ($D=0{,}1\,\text{m}, U=5\,\text{m/s}$): skala panjang $L = D$, skala waktu konvektif $T_0 = D/U = 0{,}02\,\text{s}$, skala tekanan $P_0 = \rho U^2$. Latihan: tentukan skala $P_0$ dan $T_0$ untuk aliran udara berosilasi pada tabung piston berfrekuensi $f = 20\,\text{Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas untuk fluida Newtonian inkompresibel dengan sifat konstan ($\rho, \mu = \text{konstan}$). Rujukan: White & Xue (2022), bab 4–5; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali metode Rayleigh (Bab 6E) ke persamaan kekekalan dasar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skala tekanan $P_0 = \rho U^2$ untuk aliran merayap $\mathrm{Re} = 10^{-4}$ sehingga seluruh suku gradien tekanan tampak seolah lenyap.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan bentuk tak berdimensi persamaan kontinuitas dan momentum</h3></summary>
  <p><strong>Catatan:</strong> Melakukan substitusi skala lengkap pada persamaan Navier-Stokes inkompresibel hingga muncul grup $\Pi$ secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memunculkan $\mathrm{St}, \mathrm{Eu}, \mathrm{Fr},$ dan $\mathrm{Re}$ langsung dari koefisien di depan suku-suku persamaan.</p>
  <h4>Poin bahasan</h4><p>Persamaan dimensi awal: $\rho(\partial \mathbf{u}/\partial t + \mathbf{u}\cdot\nabla\mathbf{u}) = -\nabla p + \rho \mathbf{g} + \mu \nabla^2 \mathbf{u}$; pembagian dengan $\rho U^2 / L$; munculnya empat koefisien tak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontinuitas: $\nabla^* \cdot \mathbf{u}^* = 0$. Momentum (dengan $T_0 = 1/f$ dan $P_0 = \Delta p_0$): $\mathrm{St}\,\frac{\partial \mathbf{u}^*}{\partial t^*} + (\mathbf{u}^*\cdot\nabla^*)\mathbf{u}^* = -\mathrm{Eu}\,\nabla^* p^* + \frac{1}{\mathrm{Fr}^2}\,\hat{\mathbf{g}} + \frac{1}{\mathrm{Re}}\,\nabla^{*2}\mathbf{u}^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis persamaan dimensi lengkap -> substitusi semua variabel bertanda bintang -> tarik keluar faktor skala konstan dari tiap operator turunan -> bagi seluruh persamaan dengan koefisien suku konvektif $\rho U^2 / L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi koefisien suku viskos: $(\mu U / L^2) / (\rho U^2 / L) = \mu / (\rho U L) = 1/\mathrm{Re}$. Verifikasi suku percepatan lokal dengan $T_0 = 1/f$: $(\rho U f) / (\rho U^2 / L) = f L / U = \mathrm{St}$. Latihan: verifikasi koefisien suku gravitasi menghasilkan $1/\mathrm{Fr}^2$ dengan $\hat{\mathbf{g}} = \mathbf{g}/g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tensor tegangan turbulensi Reynolds (RANS) maupun simulasi LES/DNS. Rujukan: White & Xue (2022), bab 4–5; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti formal paling kuat dari makna rasio gaya pada Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi suku turunan kedua $\nabla^2 \mathbf{u}$ dengan $1/L^2$ sehingga eksponen $L$ di $\mathrm{Re}$ keliru.</p>
  </details>

  <details>
  <summary><h3>C. Penyederhanaan asimtotik pada batas Re sangat kecil (Stokes)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana mengubah skala tekanan ke $P_0 = \mu U / L$ menyingkap persamaan aliran Stokes yang linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa aliran sangat lambat dapat diselesaikan secara analitis tanpa suku inersia nonlinear.</p>
  <h4>Poin bahasan</h4><p>Perkalian persamaan momentum dengan $\mathrm{Re}$ saat $P_0 = \mu U / L$; penghilangan suku inersia $\mathrm{Re}(\mathbf{u}^*\cdot\nabla^*)\mathbf{u}^* \to 0$ saat $\mathrm{Re} \to 0$; sifat simetri dan reversibilitas kinematik aliran Stokes.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $\mathrm{Re} \ll 1$ dan $P_0 = \mu U/L$, persamaan tunak tanpa gravitasi menjadi $0 = -\nabla^* p^* + \nabla^{*2}\mathbf{u}^*$. Gradien tekanan diseimbangkan tepat oleh difusi viskos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah $\mathrm{Re} \ll 1$ di seluruh domain -> ganti skala tekanan ke $\mu U / L$ -> buang suku berfaktor $\mathrm{Re}$ -> periksa apakah syarat batas tidak memicu singularitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola diameter $D = 10\,\mu\text{m}$ dalam gliserin ($\mathrm{Re} = 10^{-3}$), perbandingan suku inersia terhadap viskos adalah $0{,}1\%$, sehingga solusi Stokes ($F_D = 3\pi \mu V D$) akurat hingga kesalahan orde $10^{-3}$. Latihan: jelaskan mengapa persamaan Stokes tidak dapat memakai skala $P_0 = \rho U^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paradoks Stokes pada aliran silinder dua dimensi yang membutuhkan koreksi Oseen. Rujukan: White & Xue (2022), bab 4–5; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung hasil eksperimen Rayleigh di Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pendekatan Stokes berlaku hanya karena kecepatan kecil padahal ukuran benda $L$ sangat besar.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan asimtotik pada batas Re sangat besar (Euler dan lapisan batas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks hilangnya orde turunan tertinggi saat $1/\mathrm{Re} \to 0$ dan perlunya konsep lapisan batas tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami batas pemakaian persamaan Euler inviskos dan alasan gaya gesek tetap ada pada $\mathrm{Re}$ besar.</p>
  <h4>Poin bahasan</h4><p>Pengambilan batas $1/\mathrm{Re} \to 0$ di luar lapisan tipis menghasilkan persamaan Euler; masalah hilangnya syarat batas tanpa selip di dinding; ide Prandtl (1904) memakai skala panjang melintang berbeda $\delta \ll L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aliran luar lapisan batas ($\mathrm{Re} \to \infty$), $(\mathbf{u}^*\cdot\nabla^*)\mathbf{u}^* = -\nabla^* p^* + \frac{1}{\mathrm{Fr}^2}\hat{\mathbf{g}}$. Di dekat dinding, skala normal $y^* = y/\delta$ menyeimbangkan suku viskos dan konvektif sehingga $\delta / L \sim \mathrm{Re}^{-1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan wilayah jauh dari dinding (inviskos) dengan wilayah dekat dinding (ketebalan $\delta$) -> gunakan dua skala panjang berbeda ($L$ dan $\delta$) bila gradien dinding curam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat datar $L = 1\,\text{m}$ dengan $\mathrm{Re}_L = 10^6$, ketebalan lapisan batas laminar orde $\delta/L \sim 10^{-3}$ ($\delta \approx 1\,\text{mm}$). Di luar $1\,\text{mm}$ tersebut, suku viskos $1/\mathrm{Re} = 10^{-6}$ terabaikan. Latihan: taksir ketebalan $\delta$ relatif bila $\mathrm{Re}_L$ naik menjadi $10^8$.</p>
  <h4>Batas Cakupan</h4><p>Uraian penuh profil Blasius dan lapisan batas turbulen adalah cakupan Buku 09. Rujukan: White & Xue (2022), bab 4–5; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan pemotongan grup $\Pi$ pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku viskos $1/\mathrm{Re}$ secara seragam hingga ke permukaan dinding lalu menyimpulkan gaya hambat selalu nol (paradoks d'Alembert).</p>
  </details>

  <details>
  <summary><h3>E. Keunggulan nondimensionalisasi dibanding Buckingham Pi murni</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis informasi tambahan yang hanya tersedia dari persamaan pengatur dibandingkan analisis matriks dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih strategi terbaik antara analisis matriks dimensi dan nondimensionalisasi PDE.</p>
  <h4>Poin bahasan</h4><p>Nondimensionalisasi otomatis memverifikasi kelengkapan variabel, memberi bentuk eksak suku-suku, serta mengungkap grup komposit baru seperti $\delta/L \sim \mathrm{Re}^{-1/2}$; Buckingham Pi tetap esensial ketika PDE terlalu rumit atau belum tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Selain mengidentifikasi $(\mathrm{St}, \mathrm{Eu}, \mathrm{Fr}, \mathrm{Re})$, nondimensionalisasi PDE langsung menggabungkan gaya gravitasi ke dalam tekanan piezometrik termodifikasi $p' = p + \rho g z$ pada aliran tertutup tanpa permukaan bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika persamaan diferensial + syarat batas diketahui -> mulai dari nondimensionalisasi (dan cek dengan Buckingham Pi untuk variabel geometri) -> jika tidak diketahui -> langsung gunakan metode variabel berulang (Bab 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran fluida inkompresibel tertutup tanpa permukaan bebas, suku $\rho\mathbf{g} = -\nabla(\rho g z)$ diserap ke dalam $-\nabla p'$. Akibatnya bilangan $\mathrm{Fr}$ lenyap secara otomatis dari persamaan momentum maupun syarat batas! Latihan: sebutkan syarat batas mana yang memunculkan kembali $\mathrm{Fr}$ dan $\mathrm{We}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan energi termal (Prandtl/Eckert) secara penuh. Rujukan: White & Xue (2022), bab 4–5; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi mulus ke prinsip kesamaan model-prototipe di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat batas geometrik tidak ikut memunculkan grup tak berdimensi baru di luar persamaan diferensial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Prinsip Kesamaan: Geometrik, Kinematik, dan Dinamik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan tiga syarat kesamaan klasik—geometrik, kinematik, dan dinamik—sebagai syarat mutlak agar hasil pengujian model laboratorium sah diekstrapolasi ke prototipe nyata.</p>

  <details>
  <summary><h3>A. Kesamaan geometrik dan rasio skala panjang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat proporsionalitas seluruh dimensi linear serta orientasi sudut antara model dan prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kesamaan geometrik penuh termasuk kesamaan sudut dan skala posisi.</p>
  <h4>Poin bahasan</h4><p>Rasio skala $L_r = L_m / L_p$; kesamaan seluruh sudut (mis. sudut serang $\alpha_m = \alpha_p$, kemiringan lereng); rasio luas $A_r = L_r^2$ dan volume $\mathcal{V}_r = L_r^3$; toleransi manufaktur model.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua pasangan titik korespondensi: $\frac{x_m}{x_p} = \frac{y_m}{y_p} = \frac{z_m}{z_p} = L_r$, dan untuk setiap sudut karakteristik $\theta_m = \theta_p$. Indeks $m$ = model, $p$ = prototipe.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh dimensi utama dan sudut prototipe -> bagi seluruh panjang dengan faktor skala $1:N$ -> periksa ruang uji (dinding saluran/terowongan) agar rasio penyumbatan (<em>blockage ratio</em>) tetap rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup berdiameter $D_p = 0{,}8\,\text{m}$ dan panjang badan $L_p = 1{,}2\,\text{m}$ dimodelkan pada skala $1:4$ ($L_r = 0{,}25$). Maka $D_m = 0{,}20\,\text{m}$ dan $L_m = 0{,}30\,\text{m}$, serta sudut bukaan piringan tetap sama (mis. $\theta_m = \theta_p = 30^\circ$). Latihan: hitung rasio luas penampang $A_m/A_p$ dan volume ruang fluida $\mathcal{V}_m/\mathcal{V}_p$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian pesawat dan kapal skala penuh tetap berada di luar cakupan seri ini. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pertama sebelum kesamaan kinematik (13B) dan dinamik (13C).</p>
  <h4>Kesalahan umum</h4><p>Hanya menskalakan diameter utama tanpa menskalakan radius lengkung fillet atau tebal komponen.</p>
  </details>

  <details>
  <summary><h3>B. Kesamaan kekasaran permukaan relatif pada model kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tantangan mempertahankan rasio kekasaran relatif $\varepsilon/L$ ketika ukuran model diperkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan model skala kecil sering menuntut permukaan yang jauh lebih halus daripada prototipe.</p>
  <h4>Poin bahasan</h4><p>Syarat $\varepsilon_m / L_m = \varepsilon_p / L_p \Rightarrow \varepsilon_m = L_r \varepsilon_p$; keterbatasan mesin/pemolesan untuk mencapai kekasaran mikro; pengaruh kekasaran pada transisi lapisan batas dan gesekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kekasaran harus sama: $(\varepsilon/D)_m = (\varepsilon/D)_p$. Bila $L_r = 1:20$ dan pipa baja prototipe memiliki $\varepsilon_p = 0{,}045\,\text{mm}$, maka model menuntut $\varepsilon_m = 0{,}045/20 = 2{,}25\,\mu\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur/cari kekasaran absolut $\varepsilon_p$ prototipe -> kalikan dengan $L_r$ -> bandingkan dengan kemampuan finis permukaan material model -> catat bila terjadi ketidaksesuaian kekasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika prototipe beton saluran memiliki $\varepsilon_p = 1{,}5\,\text{mm}$ dan dimodelkan skala $1:50$, model membutuhkan $\varepsilon_m = 0{,}03\,\text{mm}$ ($30\,\mu\text{m}$), setara permukaan plastik atau akrilik halus. Latihan: evaluasi kelayakan finis permukaan pada model skala $1:100$ dari pipa besi cor $\varepsilon_p = 0{,}26\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kehilangan gesekan pipa spesifik dari kekasaran dibahas pada Buku 07. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 13A dan memengaruhi strategi model terdistorsi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai material beton atau logam kasar yang sama untuk model kecil sehingga $\varepsilon_m/L_m$ puluhan kali lebih besar dari prototipe.</p>
  </details>

  <details>
  <summary><h3>C. Kesamaan kinematik: pola garis arus dan rasio waktu</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi agar perbandingan kecepatan, percepatan, dan pola garis arus di seluruh titik sepadan identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio waktu dan percepatan dari rasio panjang dan kecepatan yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Bentuk geometrik garis arus serupa; rasio kecepatan seragam $V_r = V_m/V_p$; rasio waktu $t_r = L_r / V_r$; rasio percepatan $a_r = V_r^2 / L_r$; rasio debit $Q_r = V_r L_r^2$; kesamaan aliran tak tunak via $\mathrm{St}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kesamaan kinematik: $\frac{V_m(\mathbf{x}_m^*)}{V_p(\mathbf{x}_p^*)} = V_r$ di seluruh domain, dan $\frac{t_m}{t_p} = t_r = \frac{L_r}{V_r}$. Pada aliran periodik, wajib $\mathrm{St}_m = \mathrm{St}_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kesamaan geometrik sudah terpenuhi -> tetapkan $V_r$ (dari syarat dinamik) -> turunkan $t_r, a_r, Q_r$ -> verifikasi tidak ada perubahan rezim aliran (mis. laminar vs turbulen) yang merusak pola garis arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Model katup skala $1:4$ ($L_r = 0{,}25$) diuji dengan kecepatan $V_m = 2 V_p$ ($V_r = 2$). Maka rasio skala waktu adalah $t_r = 0{,}25/2 = 0{,}125$ (kejadian berdurasi $8\,\text{s}$ di prototipe berlangsung dalam $1\,\text{s}$ di model), dan rasio debit $Q_r = 2 \times 0{,}25^2 = 0{,}125$. Latihan: hitung rasio percepatan $a_m/a_p$ pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran dalam domain geometrik serupa tanpa pergeseran titik separasi yang berbeda rezim. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung dari geometri (13A) ke dinamik gaya (13D).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan fluida model $V_m = V_p$ lalu menganggap pola garis arus otomatis sama tanpa mengecek $\mathrm{Re}$ atau $\mathrm{Fr}$.</p>
  </details>

  <details>
  <summary><h3>D. Kesamaan dinamik dan kesamaan seluruh bilangan Pi kendali</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat proporsionalitas semua gaya aktif pada titik-titik korespondensi antara model dan prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat kesamaan dinamik secara ringkas lewat persamaan $\Pi_{i,m} = \Pi_{i,p}$.</p>
  <h4>Poin bahasan</h4><p>Rasio gaya $(F_m/F_p)_{\text{inersia}} = (F_m/F_p)_{\text{viskos}} = (F_m/F_p)_{\text{gravitasi}} = \dots = F_r$; kesetaraan syarat dengan menyamakan grup $\Pi_2, \dots, \Pi_k$; akibatnya $\Pi_{1,m} = \Pi_{1,p}$ dijamin terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Pi_{i,m} = \Pi_{i,p}$ untuk seluruh $i = 2, \dots, k$ (parameter kendali), maka hubungan $\Pi_1 = \Phi(\Pi_2, \dots, \Pi_k)$ menjamin $\Pi_{1,m} = \Pi_{1,p}$ secara eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis persamaan $\Pi_1 = \Phi(\Pi_2, \dots, \Pi_k)$ -> samakan seluruh $\Pi_{2..k}$ antara model dan prototipe -> gunakan hasilnya untuk menentukan $(V_m, \rho_m, \mu_m, \dots)$ -> ukur $\Pi_{1,m}$ -> hitung besaran prototipe dari $\Pi_{1,p} = \Pi_{1,m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji gaya hambat benda tercelup tanpa permukaan bebas: $\Pi_1 = C_D = \Phi(\mathrm{Re})$. Menyamakan $\mathrm{Re}_m = \mathrm{Re}_p$ menjamin $C_{D,m} = C_{D,p}$, sehingga rasio gaya adalah $F_r = \frac{\rho_m V_m^2 L_m^2}{\rho_p V_p^2 L_p^2}$. Latihan: tuliskan syarat kesamaan dinamik untuk aliran permukaan bebas yang juga terpengaruh tegangan permukaan.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan dinamik penuh untuk seluruh gaya sekaligus sering mustahil di laboratorium nyata (dibahas pada Bab 15). Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; Çengel & Cimbala (2024), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti matematis penskalaan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menyamakan gaya absolut ($F_m = F_p$) alih-alih menyamakan rasio gaya (bilangan tak berdimensi).</p>
  </details>

  <details>
  <summary><h3>E. Hierarki dan implikasi kegagalan salah satu syarat kesamaan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ketergantungan searah: dinamik mensyaratkan kinematik, dan kinematik mensyaratkan geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendiagnosis apakah penyimpangan uji model bersumber dari cacat geometri, efek dinding, atau selisih rezim gaya.</p>
  <h4>Poin bahasan</h4><p>Diagram logika hierarki tiga lapis; efek blokade dinding terowongan (<em>wind tunnel blockage</em>); konsekuensi separasi dini akibat $\mathrm{Re}$ kurang tinggi; daftar periksa pra-uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan implikasi: Kesamaan Dinamik $\Rightarrow$ Kesamaan Kinematik $\Rightarrow$ Kesamaan Geometrik. Pelanggaran pada lapis terbawah (mis. geometri berbeda) tidak dapat dikompensasi hanya dengan menaikkan $\mathrm{Re}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit berurutan dari bawah ke atas: 1) geometri & kekasaran; 2) kondisi batas aliran masuk & efek dinding; 3) kesamaan seluruh $\Pi$ kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model diuji pada $\mathrm{Re}_m = \mathrm{Re}_p$, tetapi dipasang dalam saluran sempit sehingga luas penampang model mencapai $25\%$ luas saluran. Efek blokade merusak kesamaan geometrik domain jauh sehingga $C_{D,m}$ membengkak dan tidak dapat dipakai langsung untuk prototipe ruang terbuka. Latihan: sebutkan dua gejala fisik saat kesamaan geometrik terpenuhi tetapi kesamaan dinamik gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus koreksi blokade terowongan angin lanjutan (White & Xue, 2022).</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke perhitungan hukum skala di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengekstrapolasi data gaya dari model yang terlalu besar di dalam saluran sempit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Hukum Penskalaan dan Ekstrapolasi Model ke Prototipe</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan syarat kesamaan dinamik Bab 13 ke dalam perhitungan rasio skala kuantitatif ($V_r, F_r, Q_r, \dot{W}_r$) untuk kesamaan Reynolds, kesamaan Froude, serta koreksi sifat fluida dan ketidakpastian.</p>

  <details>
  <summary><h3>A. Konstruksi rasio skala turunan (gaya, daya, debit, tekanan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tabel rasio skala besaran rekayasa dari kombinasi tiga rasio dasar $L_r, V_r,$ dan $\rho_r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi gaya, penurunan tekanan, debit, dan daya prototipe secara cepat dan konsisten.</p>
  <h4>Poin bahasan</h4><p>Rasio dasar $L_r = L_m/L_p, V_r = V_m/V_p, \rho_r = \rho_m/\rho_p$; penurunan $Q_r, \Delta p_r, F_r, \mathcal{T}_r$ (torsi), dan $\dot{W}_r$ (daya) berdasarkan identitas dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_r = V_r L_r^2$; $\Delta p_r = \rho_r V_r^2$; $F_r = \rho_r V_r^2 L_r^2$; torsi $\mathcal{T}_r = F_r L_r = \rho_r V_r^2 L_r^3$; daya $\dot{W}_r = F_r V_r = \rho_r V_r^3 L_r^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $L_r, \rho_r$ dari rancangan uji -> hitung $V_r$ dari bilangan tak berdimensi utama -> substitusi ke rumus rasio skala target -> balikkan rasio ($X_p = X_m / X_r$) untuk mendapat nilai prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $L_r = 0{,}5$, $\rho_r = 1{,}0$, dan $V_r = 2{,}0$ (kesamaan $\mathrm{Re}$ pada fluida sama). Maka $\Delta p_r = 1(2^2) = 4$, $F_r = 1(2^2)(0{,}5^2) = 1{,}0$ (gaya sama persis!), dan $\dot{W}_r = 1(2^3)(0{,}5^2) = 2{,}0$ (model butuh daya $2\times$ prototipe!). Latihan: hitung rasio torsi $\mathcal{T}_r$ dan debit $Q_r$ untuk kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi kesamaan dinamik terpenuhi (di luar rezim distorsi Bab 15). Rujukan: White & Xue (2022), bab 5; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung inti untuk Subbab 14B dan 14C.</p>
  <h4>Kesalahan umum</h4><p>Membagi gaya prototipe dengan $L_r^2$ tetapi lupa memasukkan faktor $V_r^2$ dan $\rho_r$.</p>
  </details>

  <details>
  <summary><h3>B. Penskalaan kesamaan Reynolds penuh pada fluida sama dan berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan uji model dan gaya prototipe ketika viskositas menjadi mekanisme gaya utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami lonjakan kecepatan dan daya uji ketika model diperkecil di fluida yang sama, serta solusi fluida alternatif.</p>
  <h4>Poin bahasan</h4><p>Syarat $\mathrm{Re}_m = \mathrm{Re}_p \Rightarrow V_r = \nu_r / L_r$; konsekuensi ekstrem jika $\nu_r = 1$ (mis. skala $1:10$ butuh $V_m = 10 V_p$); penggunaan air untuk model udara ($\nu_{\text{air}}/\nu_{\text{udara}} \approx 1/15$) atau udara bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\frac{V_m L_m}{\nu_m} = \frac{V_p L_p}{\nu_p}$: $V_r = \frac{\nu_r}{L_r}$. Maka $F_r = \rho_r \left(\frac{\nu_r}{L_r}\right)^2 L_r^2 = \frac{\mu_r^2}{\rho_r}$ (independen dari $L_r$ bila $\mathrm{Re}$ identik!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan fluida uji model -> hitung $\nu_r = \nu_m / \nu_p$ dan $\rho_r = \rho_m / \rho_p$ -> hitung $V_m = V_p (\nu_r / L_r)$ -> periksa apakah $V_m$ masih di bawah batas $\mathrm{Ma} = 0{,}3$ (jika gas) -> hitung $F_p$ dari $F_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Prototipe komponen otomotif diuji udara ($V_p = 25\,\text{m/s}, \nu_p = 1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$) dibuat model skala $1:5$ ($L_r = 0{,}2$). Di udara biasa, butuh $V_m = 25/0{,}2 = 125\,\text{m/s}$ ($\mathrm{Ma} \approx 0{,}36$, kompresibilitas mulai mengganggu!). Jika diuji dalam air ($\nu_m = 1{,}0\times 10^{-6}\,\text{m}^2/\text{s}, \rho_m = 998\,\text{kg/m}^3$ dibanding $\rho_p = 1{,}2\,\text{kg/m}^3$): $V_m = 25 \times (1/15)/0{,}2 = 8{,}33\,\text{m/s}$ (sangat aman!). Latihan: hitung $F_p$ jika $F_m = 600\,\text{N}$ pada uji air tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas terowongan angin kriogenik penuh untuk pengujian pesawat skala besar. Rujukan: White & Xue (2022), bab 5; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung batas $\mathrm{Ma} = 0{,}3$ (Bab 9B) dengan perencanaan uji.</p>
  <h4>Kesalahan umum</h4><p>Menguji model skala $1:10$ prototipe udara di terowongan angin berkecepatan $10 V_p$ tanpa sadar aliran model telah masuk rezim kompresibel.</p>
  </details>

  <details>
  <summary><h3>C. Penskalaan kesamaan Froude penuh pada saluran terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan lengkap ekstrapolasi tinggi gelombang, gaya impak, dan debit dari model Froude ke prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh eksponen skala $L_r$ khas Froude secara tepat.</p>
  <h4>Poin bahasan</h4><p>Dengan $g_m = g_p$: $V_r = L_r^{1/2}$, $t_r = L_r^{1/2}$, $Q_r = L_r^{5/2}$, $F_r = \rho_r L_r^3$, dan $\dot{W}_r = \rho_r L_r^{7/2}$; penggunaan umum air tawar untuk model air laut ($\rho_p = 1025\,\text{kg/m}^3$).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi $V_r = L_r^{1/2}$ ke rumus Subbab 14A memberi: $F_r = \rho_r (L_r^{1/2})^2 L_r^2 = \rho_r L_r^3$ dan $\dot{W}_r = \rho_r (L_r^{1/2})^3 L_r^2 = \rho_r L_r^{7/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa gravitasi mendominasi dan $\mathrm{Re}_m, \mathrm{We}_m$ cukup besar -> gunakan rasio skala Froude -> sertakan faktor koreksi $\rho_p/\rho_m$ bila fluida prototipe adalah air laut.</p>
  <h4>Contoh &amp; latihan</h4><p>Model pintu air skala $1:16$ ($L_r = 1/16 = 0{,}0625$) diuji memakai air tawar ($\rho_m = 998\,\text{kg/m}^3$) untuk prototipe air laut ($\rho_p = 1025\,\text{kg/m}^3$). Jika gaya terukur $F_m = 40\,\text{N}$, maka gaya prototipe $F_p = F_m / (\rho_r L_r^3) = 40 / ((998/1025)(0{,}0625)^3) = 40 \times (1025/998) \times 4096 = 168{,}27\,\text{kN}$. Latihan: hitung rasio skala waktu dan daya bila $L_r = 1/16$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya gelombang pada anjungan lepas pantai skala penuh dengan efek viskos Morison. Rujukan: White & Xue (2022), bab 5; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8D dan menyiapkan pembahasan konflik Froude–Reynolds di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor $\rho_p / \rho_m$ (selisih $\approx 2{,}7\%$) ketika mengekstrapolasi dari air tawar ke air laut.</p>
  </details>

  <details>
  <summary><h3>D. Strategi mengubah densitas dan viskositas fluida uji</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi alternatif pemilihan fluida model untuk mempersempit jarak $\mathrm{Re}$ tanpa memperbesar daya pompa secara berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek perubahan fluida (air, udara bertekanan, minyak) terhadap parameter kesamaan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\nu$ beberapa fluida umum (udara 1 atm, udara 5 atm, air, gliserin); manfaat menaikkan tekanan udara untuk memperkecil $\nu = \mu/\rho$ (karena $\mu$ hampir bebas tekanan sementara $\rho \propto p$); keterbatasan biaya dan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gas ideal pada temperatur konstan, $\mu$ hampir tidak bergantung pada tekanan sedangkan $\rho = p/(RT)$, sehingga $\nu(p) \approx \nu_1 / (p/p_1)$. Menaikkan tekanan $5\times$ menurunkan $\nu$ sebesar $5\times$ dan menaikkan $\mathrm{Re}$ sebesar $5\times$ pada kecepatan $V$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan $V_m$ dan $\dot{W}_m$ di berbagai kandidat fluida uji -> periksa keamanan, korosi, transparansi visualisasi, dan ketersediaan fasilitas -> pilih fluida dengan kompromi biaya-akurasi terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model diuji dalam terowongan angin bertekanan $p = 4\,\text{atm}$ pada temperatur konstan. Dibanding $1\,\text{atm}$, kecepatan yang dibutuhkan untuk mencapai $\mathrm{Re}$ sama turun menjadi $1/4$, sehingga $\mathrm{Ma}$ turun $4\times$ dan daya kinetik ($\propto \rho V^3$) turun sebesar $4 \times (1/4)^3 = 1/16$! Latihan: bandingkan $\nu$ minyak ringan vs air untuk menurunkan $\mathrm{Re}$ pada studi aliran Stokes.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanik bejana tekan terowongan angin atau standar keselamatan ASME. Rujukan: White & Xue (2022), bab 5; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis atas batasan daya pada Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap viskositas dinamik $\mu$ udara ikut naik empat kali lipat saat tekanan dinaikkan menjadi $4\,\text{atm}$.</p>
  </details>

  <details>
  <summary><h3>E. Perambatan ketidakpastian pengukuran pada ekstrapolasi skala</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi bagaimana galat kecil pada pengukuran dimensi, kecepatan, dan gaya model diperbesar ke nilai prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai sensitivitas prediksi gaya dan daya prototipe terhadap presisi alat ukur model.</p>
  <h4>Poin bahasan</h4><p>Rumus perambatan ketidakpastian kuadrat jumlah akar (RSS) pada persamaan perkalian $F_p = F_m \rho_r^{-1} V_r^{-2} L_r^{-2}$; dominansi eksponen tinggi (seperti $L_r^{-3}$ atau $V_r^{-3}$); pentingnya kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $Y = c \prod X_i^{p_i}$, ketidakpastian relatif gabungan memenuhi $\frac{u_Y}{Y} = \sqrt{\sum \left(p_i \frac{u_{X_i}}{X_i}\right)^2}$. Perhatikan bahwa galat $1\%$ pada kecepatan menyumbang galat $2\%$ pada gaya dan $3\%$ pada daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi persamaan ekstrapolasi prototipe -> daftar eksponen $p_i$ tiap variabel ukur -> hitung kontribusi $p_i (u_{X_i}/X_i)$ -> gabungkan secara RSS -> perbaiki instrumen pada penyumbang galat terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekstrapolasi gaya prototipe dengan $u_{F_m}/F_m = 1{,}5\%$, $u_{V_m}/V_m = 2{,}0\%$, dan $u_{L_m}/L_m = 0{,}5\%$: $u_{F_p}/F_p = \sqrt{(1{,}5)^2 + (2 \times 2{,}0)^2 + (2 \times 0{,}5)^2} = \sqrt{2{,}25 + 16{,}00 + 1{,}00} = 4{,}39\%$. Pengukuran kecepatan mendominasi ketidakpastian! Latihan: hitung ketidakpastian daya prototipe $\dot{W}_p$ dengan galat input yang sama.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik ketidakpastian tipe A/B penuh (GUM ISO/IEC) berada di luar cakupan buku ini. Rujukan: White & Xue (2022), bab 5; Gerhart, Gerhart, & Hochstein (2018), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian ekstrapolasi ideal (Bab 13–14) sebelum menghadapi konflik similitud di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ketidakpastian alat ukur model secara apa adanya ($1{,}5\%$) tanpa memperhitungkan faktor eksponen pada rumus ekstrapolasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Konflik Similitud dan Model Terdistorsi (Incomplete Similarity)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah dilema klasik pengujian fluida nyata ketika dua atau lebih bilangan tak berdimensi tidak dapat disamakan serentak, serta strategi rekayasa untuk mengatasinya secara transparan.</p>

  <details>
  <summary><h3>A. Konflik simultan kesamaan Reynolds dan Froude</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa penyamaan $\mathrm{Re}$ dan $\mathrm{Fr}$ serentak pada gravitasi bumi menuntut fluida uji khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami akar ketidakmungkinan memakai air yang sama untuk model skala kecil yang dipengaruhi gravitasi sekaligus viskositas.</p>
  <h4>Poin bahasan</h4><p>Persamaan simultan $V_r = \nu_r / L_r$ dan $V_r = L_r^{1/2}$; syarat viskositas kinematik teoretis $\nu_m / \nu_p = L_r^{3/2}$; contoh numerik yang membuktikan tak ada cairan nyata yang memenuhi syarat untuk $L_r = 1:25$.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyamakan $\mathrm{Re}_m = \mathrm{Re}_p$ dan $\mathrm{Fr}_m = \mathrm{Fr}_p$ dengan $g_m = g_p$ menuntut $\frac{\nu_m}{\nu_p} = L_r^{3/2}$. Untuk model skala $1:25$ ($L_r = 0{,}04$): $\nu_m = 0{,}04^{1{,}5}\,\nu_p = 0{,}008\,\nu_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dua syarat kecepatan $V_r$ dari dua bilangan kendali -> samakan keduanya -> hitung rasio sifat fluida yang diperlukan -> periksa apakah fluida nyata dengan sifat tersebut ada (dan ekonomis).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika prototipe memakai air ($\nu_p \approx 1{,}0\times 10^{-6}\,\text{m}^2/\text{s}$) dan model skala $1:25$, syarat $\nu_m = 8{,}0\times 10^{-9}\,\text{m}^2/\text{s}$. Bahkan raksa hanya memiliki $\nu \approx 1{,}15\times 10^{-7}\,\text{m}^2/\text{s}$ (masih $> 14\times$ terlalu kental!). Latihan: hitung rasio $\nu_m/\nu_p$ yang diperlukan untuk model skala $1:100$.</p>
  <h4>Batas Cakupan</h4><p>Pencarian eksotik fluida kriogenik superkonduktor di luar cakupan teknik mesin praktis. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung Bab 14B dan Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa menaikkan kecepatan aliran di model dapat memperbaiki kedua bilangan sekaligus.</p>
  </details>

  <details>
  <summary><h3>B. Konflik kesamaan Reynolds dan Mach pada aliran kecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketegangan serupa ketika model udara diperkecil namun harus mempertahankan efek kompresibilitas dan lapisan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kondisi ketika $\mathrm{Re}$ dan $\mathrm{Ma}$ berbenturan dan mengevaluasi opsi penyelesaian.</p>
  <h4>Poin bahasan</h4><p>Syarat $V_r = \nu_r / L_r$ vs $V_r = a_r$; penggabungan menjadi $\frac{\nu_m}{\nu_p} = L_r \frac{a_m}{a_p}$; mengapa pada udara ambien sama ($a_r=1, \nu_r=1$) kesamaan simultan hanya terjadi pada skala $1:1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\mathrm{Re}_m = \mathrm{Re}_p$ dan $\mathrm{Ma}_m = \mathrm{Ma}_p$: $\frac{\nu_m}{a_m} = L_r \frac{\nu_p}{a_p}$. Solusi fasilitas khusus mencakup menaikkan tekanan ($\rho \uparrow \Rightarrow \nu \downarrow$) atau menurunkan temperatur ($T \downarrow \Rightarrow a \downarrow$ dan $\mu \downarrow$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah $\mathrm{Ma}_p > 0{,}3$ -> jika ya, samakan $\mathrm{Ma}_m = \mathrm{Ma}_p$ terlebih dahulu -> hitung seberapa besar penyimpangan $\mathrm{Re}_m$ terhadap $\mathrm{Re}_p$ -> periksa apakah transisi lapisan batas model terpengaruh.</p>
  <h4>Contoh &amp; latihan</h4><p>Model skala $1:10$ ($L_r = 0{,}1$) diuji udara pada suhu yang sama ($a_r = 1$). Untuk menyamakan $\mathrm{Ma}$ dan $\mathrm{Re}$ sekaligus tanpa mengubah suhu, tekanan gas terowongan harus dinaikkan menjadi $p_m = 10\,p_p = 10\,\text{atm}$ sehingga $\nu_m = \nu_p/10$. Latihan: hitung pengaruh penurunan temperatur absolut $T_m/T_p = 0{,}5$ terhadap rasio $\mathrm{Re}_m/\mathrm{Re}_p$ pada $\mathrm{Ma}$ tetap (asumsikan $\mu \propto T^{0{,}7}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan detail pesawat atau pengujian model pesawat penuh (di luar cakupan seri ini). Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 (Mach) dan Bab 14D (gas bertekanan).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji model kompresibel di air untuk menyamakan $\mathrm{Re}$ (tidak mungkin menyamakan $\mathrm{Ma}$ atau efek gelombang kejut gas).</p>
  </details>

  <details>
  <summary><h3>C. Strategi penskalaan dominan dan pemisahan komponen gaya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip konseptual memprioritaskan satu bilangan dominan sambil mengoreksi efek bilangan sekunder secara analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kerangka berpikir Froude untuk memisahkan efek gelombang dari gesekan viskos.</p>
  <h4>Poin bahasan</h4><p>Prinsip dekomposisi konseptual $C_{\text{total}}(\mathrm{Re}, \mathrm{Fr}) \approx C_w(\mathrm{Fr}) + C_f(\mathrm{Re})$; pelaksanaan uji pada $\mathrm{Fr}_m = \mathrm{Fr}_p$ lalu mengoreksi komponen gesekan dengan korelasi $\mathrm{Re}$; syarat validitas pemisahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien total prototipe diestimasi sebagai $C_{T,p} = C_{T,m} - C_{f,m}(\mathrm{Re}_m) + C_{f,p}(\mathrm{Re}_p)$, di mana $C_f$ diperoleh dari korelasi pelat datar atau pipa pada nilai $\mathrm{Re}$ masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi gaya yang paling sensitif terhadap bentuk dan gelombang (umumnya $\mathrm{Fr}$) -> jalankan pengujian model pada $\mathrm{Fr}_m = \mathrm{Fr}_p$ -> kurangi kontribusi gesekan model -> tambahkan kontribusi gesekan prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ilustratif konseptual benda permukaan bebas: jika uji model pada $\mathrm{Fr}_m = \mathrm{Fr}_p$ menghasilkan $C_{T,m} = 0{,}0060$ dengan estimasi gesekan $C_{f,m} = 0{,}0038$, maka komponen gelombang $C_w = 0{,}0022$. Pada prototipe dengan $\mathrm{Re}_p$ lebih besar, mis. $C_{f,p} = 0{,}0020$, estimasi total prototipe adalah $C_{T,p} = 0{,}0022 + 0{,}0020 = 0{,}0042$. Latihan: jelaskan keterbatasan asumsi bahwa $C_w$ dan $C_f$ tidak saling berinteraksi.</p>
  <h4>Batas Cakupan</h4><p>Pengujian lambung kapal skala penuh dan standar ITTC rinci berada di luar cakupan seri ini sesuai Batas Cakupan. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung klasifikasi parameter kendali Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi viskos menghilangkan sepenuhnya kesalahan akibat separasi aliran yang berbeda pada model kecil.</p>
  </details>

  <details>
  <summary><h3>D. Model geometrik terdistorsi untuk aliran dangkal (sungai dan pantai)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan skala vertikal sengaja diperbesar relatif terhadap skala horizontal ($Y_r > X_r$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio skala kecepatan, debit, dan kemiringan pada model terdistorsi.</p>
  <h4>Poin bahasan</h4><p>Motivasi: pada sungai selebar ratusan meter namun dangkal beberapa meter, skala isotropik menghasilkan air setebal milimeter (kapiler & laminar!); definisi faktor distorsi $D_f = Y_r / X_r$; rasio skala kecepatan dan waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala horizontal $X_r = L_{h,m}/L_{h,p}$, skala vertikal $Y_r = y_m / y_p$, faktor distorsi $Y_r / X_r$ (lazimnya $2$–$10$). Kesamaan Froude berbasis kedalaman memberi $V_r = Y_r^{1/2}$, debit $Q_r = V_r X_r Y_r = X_r Y_r^{3/2}$, waktu $t_r = X_r / Y_r^{1/2}$, dan rasio kemiringan dasar $S_r = Y_r / X_r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah skala isotropik memberi kedalaman $y_m < 20\,\text{mm}$ -> jika ya, pilih skala vertikal $Y_r$ lebih besar dari $X_r$ -> sesuaikan kekasaran dasar model agar kemiringan energi konsisten -> laporkan distorsi secara tegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah estuari panjang $10\,\text{km}$ dan kedalaman $4\,\text{m}$ dimodelkan dengan $X_r = 1:1000$ dan $Y_r = 1:100$ (distorsi $10\times$). Kedalaman model menjadi $40\,\text{mm}$ (cukup dalam!). Rasio kecepatan $V_r = \sqrt{0{,}01} = 0{,}10$, dan rasio debit $Q_r = (0{,}001)(0{,}01)^{1{,}5} = 10^{-6}$. Latihan: hitung rasio skala waktu pasang surut $t_m / t_p$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk fenomena tiga dimensi tajam di sekitar pilar jembatan atau loncat air lokal karena sudut geometri berubah. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kedalaman minimum Bab 8E dengan solusi rekayasa nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model terdistorsi untuk membaca arah pusaran tiga dimensi atau gaya tekan hidrodinamik lokal pada pilar.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian kekasaran pada model terdistorsi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana distorsi skala kemiringan $S_r = Y_r / X_r$ menuntut model dibuat jauh lebih kasar dari skala geometrik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan laboratorium menambahkan balok atau kerikil buatan di dasar model sungai terdistorsi.</p>
  <h4>Poin bahasan</h4><p>Dari rumus Manning $V = (1/n) R_h^{2/3} S^{1/2}$: syarat rasio kekasaran Manning $n_r$; hubungan $n_r = Y_r^{2/3} S_r^{1/2} / V_r = Y_r^{2/3} / X_r^{1/2}$; perbandingan dengan model tak terdistorsi ($Y_r = X_r$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk saluran lebar ($R_h \approx y$), substitusi $V_r = Y_r^{1/2}$ dan $S_r = Y_r / X_r$ ke persamaan Manning memberi $n_r = \frac{R_{h,r}^{2/3} S_r^{1/2}}{V_r} = \frac{Y_r^{2/3} (Y_r/X_r)^{1/2}}{Y_r^{1/2}} = \frac{Y_r^{2/3}}{X_r^{1/2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $n_r$ dari $(X_r, Y_r)$ -> kalikan dengan $n_p$ prototipe -> jika $n_m > n_p$, tambahkan elemen kekasaran buatan terkalibrasi pada dasar dan dinding model.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model Subbab 15D ($X_r = 1/1000, Y_r = 1/100$): $n_r = (0{,}01)^{2/3} / (0{,}001)^{1/2} = 0{,}04642 / 0{,}03162 = 1{,}468$. Artinya koefisien kekasaran Manning model harus $1{,}47\times$ lebih kasar dibanding prototipe! Latihan: hitung $n_r$ untuk model tak terdistorsi dengan $X_r = Y_r = 1/100$.</p>
  <h4>Batas Cakupan</h4><p>Korelasi Manning sendiri bersifat empiris dan berdimensi tersembunyi (lihat Subbab 1E). Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 1E, Bab 13B, dan Subbab 15D.</p>
  <h4>Kesalahan umum</h4><p>Membuat dasar model sungai terdistorsi dari kaca licin agar terlihat rapi padahal melanggar keseimbangan kemiringan energi.</p>
  </details>

  <details>
  <summary><h3>F. Dokumentasi bias skala dan batas validasi ekstrapolasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol pelaporan profesional untuk setiap kasus kesamaan tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis catatan batas validasi yang jujur agar hasil uji model tidak disalahgunakan dalam desain akhir.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan nilai $\Pi_m$ vs $\Pi_p$; estimasi sensitivitas terhadap grup $\Pi$ yang tidak cocok; batas pemakaian hasil (kualitatif vs kuantitatif); rekomendasi verifikasi lanjutan (uji skala lebih besar atau simulasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap laporan pengujian model wajib menyertakan minimal: rasio skala $L_r$, nilai seluruh $\Pi_m$ yang dicapai, seluruh $\Pi_p$ prototipe, dan persentase penyimpangan relatif $|\Pi_m - \Pi_p|/\Pi_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat semua pasangan $(\Pi_m, \Pi_p)$ dalam satu tabel -> beri tanda hijau untuk yang cocok ($<5\%$) dan kuning/merah untuk yang menyimpang -> nyatakan asumsi koreksi yang diterapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah uji model katup skala $1:4$ mencapai $\mathrm{Re}_m = 2{,}5\times 10^5$ sedangkan prototipe $\mathrm{Re}_p = 1{,}2\times 10^6$ (rasio $1:4{,}8$). Karena keduanya sudah berada jauh di rezim turbulen penuh di mana $C_D$ atau $K_L$ relatif independen terhadap $\mathrm{Re}$, penyimpangan dilaporkan sebagai 'efek skala minor terkelola'. Latihan: susun tabel audit kesamaan untuk uji model pelimpah yang mengalami deviasi $\mathrm{Re}$ dan $\mathrm{We}$.</p>
  <h4>Batas Cakupan</h4><p>Validasi CFD lanjutan berada di ranah Buku 12. Rujukan: Gerhart, Gerhart, & Hochstein (2018), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemikiran teoritis Barenblatt pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan fakta bahwa $\mathrm{Re}_m$ sepuluh kali lebih rendah dari $\mathrm{Re}_p$ saat menyajikan koefisien akhir ke tim desain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kesamaan Tidak Penuh dan Asimtotik Perantara (Barenblatt)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka modern Barenblatt (1996) mengenai kesamaan lengkap (jenis I) dan kesamaan tidak lengkap (jenis II), untuk menjelaskan mengapa beberapa parameter sangat kecil atau sangat besar tetap tidak bisa begitu saja dicoret.</p>

  <details>
  <summary><h3>A. Klasifikasi kesamaan lengkap (jenis I) dan tidak lengkap (jenis II)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua perilaku asimtotik fungsi $\Phi(\Pi_2, \dots, \Pi_k)$ ketika suatu argumen $\Pi_k$ menuju nol atau tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa asumsi '$\Pi_k$ kecil sehingga bisa dibuang' dapat salah secara fisis jika terjadi singularitas daya.</p>
  <h4>Poin bahasan</h4><p>Definisi Barenblatt (1996) untuk asimtotik jenis I: $\lim_{\Pi_k \to 0} \Phi(\Pi_2, \Pi_k) = \Phi_0(\Pi_2)$ berhingga tak-nol; jenis II: $\Phi(\Pi_2, \Pi_k) \sim \Pi_k^\alpha \Phi_1(\Pi_2/\Pi_k^\beta)$ dengan eksponen anomali $\alpha, \beta$ tak-bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kesamaan jenis I, $\Pi_k$ benar-benar menghilang dari rumus batas. Pada kesamaan jenis II, $\Pi_k$ tetap mengontrol skala lewat eksponen $\alpha$ yang tidak dapat ditentukan dari analisis dimensi murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perilaku data saat $\Pi_k$ bervariasi beberapa orde besaran (mis. $10^{-2}, 10^{-3}, 10^{-4}$) -> jika nilai $\Pi_1$ stabil konstan, itu jenis I -> jika nilai $\Pi_1$ terus bergeser mengikuti hukum daya pada plot log-log, itu jenis II.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gaya hambat pipa kasar penuh ($\mathrm{Re} \to \infty$, yaitu $1/\mathrm{Re} \to 0$), faktor gesekan $f$ mendekati nilai tetap yang hanya bergantung pada $\varepsilon/D$ (jenis I dalam $1/\mathrm{Re}$). Sebaliknya, pada aliran pipa halus turbulen, $f$ tetap terus turun mengikuti hukum daya Blasius/Prandtl (jenis II dalam $1/\mathrm{Re}$). Latihan: klasifikasikan perilaku $C_D$ bola saat $\mathrm{Re} \to 0$ dalam basis inersia vs basis viskos.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas derivasi grup renormalisasi penuh untuk persamaan diferensial parsial nonlinear (Barenblatt, 1996).</p>
  <h4>Keterkaitan</h4><p>Memperdalam secara kritis keterbatasan Bab 2E dan asumsi pemotongan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Membuang $\Pi_k$ hanya karena nilainya $0{,}001$ tanpa mengecek apakah $\Pi_k^{-0{,}5}$ justru bernilai $31{,}6$.</p>
  </details>

  <details>
  <summary><h3>B. Eksponen anomali yang tidak dapat diprediksi dari dimensi saja</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik di mekanika fluida di mana eksponen daya bersifat irasional atau empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menyadari pentingnya memverifikasi eksponen skala melalui data eksperimen atau solusi persamaan.</p>
  <h4>Poin bahasan</h4><p>Contoh hukum Blasius aliran pipa halus ($f \propto \mathrm{Re}^{-1/4}$); ketebalan lapisan batas turbulen pelat datar ($\delta/x \propto \mathrm{Re}_x^{-1/5}$); gelombang kejut ledakan Sedov-Taylor (sebagai kontras jenis I eksak $R \propto (Et^2/\rho)^{1/5}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada solusi Sedov-Taylor ($E, t, \rho$), dimensi memberi eksponen eksak $R = C (E t^2 / \rho)^{1/5}$. Sebaliknya, pada aliran turbulen, hubungan $C_f \propto \mathrm{Re}^{-1/5}$ tidak lahir dari aljabar dimensi semata melainkan dari dinamika pusaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan eksponen yang dipaksa oleh homogenitas dimensi dari eksponen yang merupakan sifat fungsi $\Phi$ -> lakukan validasi rentang $\Pi$ tempat eksponen empiris tersebut stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi hukum daya $C_f = 0{,}0592\,\mathrm{Re}_x^{-1/5}$ pada pelat datar turbulen: naikkan $\mathrm{Re}_x$ dari $10^6$ ke $10^7$ ($10\times$). Maka $C_f$ turun oleh faktor $10^{-0{,}2} = 0{,}631$, bukan konstan. Latihan: bandingkan penurunan $C_f$ antara laminar ($\propto \mathrm{Re}_x^{-1/2}$) dan turbulen ($\propto \mathrm{Re}_x^{-1/5}$) saat $\mathrm{Re}_x$ naik $100\times$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan mekanisme profil logaritmik turbulen secara rinci berada di Buku 07 dan Buku 09. Rujukan: Barenblatt (1996), ISBN 978-0-521-43522-2; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis kurva log-log pada Subbab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua eksponen dalam korelasi fluida adalah bilangan bulat atau pecahan setengah yang lahir dari Buckingham Pi.</p>
  </details>

  <details>
  <summary><h3>C. Uji sensitivitas terhadap parameter tak berdimensi kecil dan besar</h3></summary>
  <p><strong>Catatan:</strong> Membangun prosedur numerik sederhana untuk menguji apakah suatu grup $\Pi_k$ benar-benar boleh diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat keputusan pemotongan parameter secara terukur dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4><p>Variasi sistematis $\Pi_k$ dalam simulasi/data; ambang sensitivitas rekayasa (mis. perubahan $\Pi_1 < 2\%$ ketika $\Pi_k$ berubah $10\times$); dokumentasi rentang aman pemotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas logaritmik tak berdimensi: $S_k = \left|\frac{\partial \ln \Pi_1}{\partial \ln \Pi_k}\right|$. Jika $S_k \ll 1$ di seluruh rentang kerja, maka ketergantungan lokal terhadap $\Pi_k$ lemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua nilai $\Pi_k$ berbeda orde di dalam rentang operasi -> hitung $\Delta \ln \Pi_1 / \Delta \ln \Pi_k$ -> jika mendekati nol (mis. $< 0{,}02$), parameter dapat dianggap tak sensitif secara lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pengaruh $\mathrm{Ma}$ pada gaya hambat benda tumpul subsonik: pada $\mathrm{Ma} = 0{,}10$ dan $0{,}20$, perubahan $C_D$ sekitar $1\%$. Namun dari $\mathrm{Ma} = 0{,}70$ ke $0{,}90$, $C_D$ melonjak drastis karena gelombang kejut lokal ($S_{\mathrm{Ma}} \gg 1$). Latihan: hitung $S_{\mathrm{Re}}$ untuk hukum Stokes ($C_D = 24/\mathrm{Re}$) — harus tepat bernilai $1{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis sensitivitas global Sobol atau Monte Carlo. Rujukan: Barenblatt (1996), ISBN 978-0-521-43522-2; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prinsip efisiensi matriks uji pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $\Pi_k$ tidak relevan secara global hanya karena $S_k$ kecil pada satu titik lokal saja.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria pemotongan grup Pi lemah dan batas kehati-hatian</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat kehati-hatian ketika menyederhanakan model dari empat grup $\Pi$ menjadi dua grup utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghindari penyederhanaan prematur yang menyembunyikan perubahan mekanisme fisik.</p>
  <h4>Poin bahasan</h4><p>Daftar empat syarat pemotongan: 1) parameter berada jauh di rentang asimtotik; 2) tidak melintasi ambang transisi; 3) tak ada singularitas batas dinding; 4) diuji ulang pada titik ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyederhanaan $\Pi_1 = \Phi(\Pi_2, \Pi_3, \Pi_4) \approx \Phi_0(\Pi_2)$ hanya sah pada subdomain $\mathcal{D}$ tempat efek $\Pi_3$ dan $\Pi_4$ telah diverifikasi tidak melebihi toleransi galat desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan rentang validitas angka pada setiap korelasi yang disederhanakan (contoh: 'berlaku hanya untuk $\mathrm{Ma} < 0{,}3$ dan $\mathrm{Re} > 10^4$').</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model aliran saluran terbuka, mengabaikan $\mathrm{We}$ sah selama kedalaman $y_m > 20\,\text{mm}$ dan $\mathrm{We} > 100$. Saat air menyusut di atas ambang tipis hingga $y_m = 3\,\text{mm}$, kriteria gagal dan tegangan permukaan harus dimasukkan kembali. Latihan: rumuskan syarat subdomain validitas untuk korelasi $C_D(\mathrm{Re})$ bola halus.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kaidah praktis rekayasa fluida, bukan pembuktian eksistensi PDE. Rujukan: Barenblatt (1996), ISBN 978-0-521-43522-2; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15F (dokumentasi bias skala).</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus sederhana dari buku teks tanpa menyalin catatan syarat rentang berlakunya.</p>
  </details>

  <details>
  <summary><h3>E. Implikasi asimtotik perantara terhadap interpretasi data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep 'asimtotik perantara' (<em>intermediate asymptotics</em>): rentang waktu/skala yang cukup jauh dari kondisi awal tetapi belum mencapai kesetimbangan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa kurva kolaps data kadang hanya berlaku di tengah rentang uji.</p>
  <h4>Poin bahasan</h4><p>Contoh penyebaran semburan jet dan lapisan batas transisi; dua skala batas ($L_{\text{mikro}} \ll L \ll L_{\text{makro}}$); cara memvisualisasikan daerah berlakunya hukum skala pada grafik log-log.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum skala perantara berlaku ketika dua parameter tak berdimensi memenuhi $\Pi_a \ll 1 \ll \Pi_b$, yaitu domain cukup jauh dari gangguan sumber awal maupun batas akhir geometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot seluruh data -> identifikasi daerah tepi tempat pengaruh kondisi awal/ujung masih terlihat -> pisahkan pita tengah yang membentuk garis kolaps lurus sebagai domain hukum skala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa berdiameter $D$, profil kecepatan belum berkembang di zona masuk ($x/D < 10$–$60$) dan tidak terpengaruh lagi di zona jauh ($x/D > 60$). Hukum gesekan Darcy berlaku stabil pada asimtotik perantara yang cukup jauh dari sambungan masuk maupun keluar. Latihan: identifikasi skala batas bawah dan atas pada pengukuran ketebalan lapisan batas pelat datar.</p>
  <h4>Batas Cakupan</h4><p>Detail teori aliran berkembang penuh di pipa dibahas dalam Buku 07. Rujukan: Barenblatt (1996), ISBN 978-0-521-43522-2; Buckingham (1914).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian teoretis lanjutan (Bab 15–16) sebelum aplikasi perencanaan uji Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil data di dekat pipa masuk ($x/D = 3$) lalu memasukkannya ke kurva gesekan aliran berkembang penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perancangan Matriks Uji Ringkas Berbasis Grup Tak Berdimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan hasil analisis dimensi menjadi rencana pengujian laboratorium yang ringkas, efisien, dan bebas titik redundan — tanpa masuk ke desain eksperimen statistik penuh (cakupan Bidang 01 Matematika).</p>

  <details>
  <summary><h3>A. Pemetaan rentang variabel fisik ke rentang grup Pi sasaran</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi batas kemampuan fasilitas uji (debit maks, kecepatan maks, ukuran model) menjadi peta domain $\Pi$ yang dapat dijangkau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung mengetahui apakah target $\mathrm{Re}$ atau $\mathrm{Fr}$ prototipe tercapai oleh peralatan laboratorium yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Penentuan batas bawah dan atas $V, L, \rho, \mu$; perhitungan selubung operasi $[\Pi_{\min}, \Pi_{\max}]$; identifikasi kesenjangan cakupan antara model dan prototipe.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pompa menghasilkan debit $[Q_{\min}, Q_{\max}]$ dan saluran berpenampang $A$, maka rentang kecepatan adalah $[Q_{\min}/A, Q_{\max}/A]$, yang memetakan langsung ke $\mathrm{Re} \in [\mathrm{Re}_{\min}, \mathrm{Re}_{\max}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar batas fisik alat -> hitung nilai ekstrem tiap grup $\Pi$ -> bandingkan dengan nilai $\Pi_p$ prototipe -> jika ada celah, putuskan ganti skala $L$, ganti fluida, atau terapkan catatan Bab 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran air berkecepatan $V \in [0{,}5; 3{,}0]\,\text{m/s}$ dengan air $20\,{}^\circ\text{C}$ ($\nu = 1{,}0\times 10^{-6}\,\text{m}^2/\text{s}$) dan model $D = 0{,}2\,\text{m}$ dapat menjangkau $\mathrm{Re} \in [1{,}0\times 10^5; 6{,}0\times 10^5]$. Jika prototipe bekerja pada $\mathrm{Re}_p = 1{,}5\times 10^6$, terdapat kesenjangan faktor $2{,}5\times$. Latihan: hitung kenaikan temperatur air yang dibutuhkan untuk memperkecil celah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanik terowongan angin atau sistem kontrol PID pompa. Rujukan: Çengel & Cimbala (2024), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi langsung dari motivasi reduksi variabel pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Merancang matriks titik uji di atas kertas sebelum memeriksa kapasitas daya dan kecepatan maksimum fasilitas.</p>
  </details>

  <details>
  <summary><h3>B. Eliminasi titik uji redundan dalam ruang parameter tak berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan grup $\Pi$ untuk menggabungkan pasangan variabel fisik yang menghasilkan koordinat pengujian identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memangkas durasi dan biaya pengujian dengan hanya menguji titik unik dalam ruang $\Pi$.</p>
  <h4>Poin bahasan</h4><p>Deteksi titik duplikat ($\Pi_2$ sama dari kombinasi $V$ dan $D$ berbeda); menyimpan 1–2 titik tumpang tindih (<em>check points</em>) untuk validasi kolaps data; alokasi titik rapat di dekat zona transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua run fisik $(V_1, D_1, \nu_1)$ dan $(V_2, D_2, \nu_2)$ bersifat redundan secara informasi utama jika $V_1 D_1 / \nu_1 = V_2 D_2 / \nu_2$ (kecuali sengaja dipilih untuk menguji independensi variabel tersembunyi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan seluruh kandidat uji berdasarkan nilai $\Pi_2$ -> beri jarak logaritmik seragam (mis. $1, 2, 5, 10\times$) -> hapus duplikat identik kecuali 2 titik verifikasi silang antar-ukuran model.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji rentang $\mathrm{Re} \in [10^3, 10^6]$, 10 titik berjarak logaritmik merata ($10^3, 2{,}15\times 10^3, 4{,}64\times 10^3, \dots, 10^6$) jauh lebih informatif daripada 10 titik berjarak linear ($10^5, 2\times 10^5, \dots, 10^6$) yang seluruhnya menumpuk di area turbulen. Latihan: susun 7 titik uji logaritmik merata untuk rentang $\mathrm{Re}$ dari $10^2$ hingga $10^5$.</p>
  <h4>Batas Cakupan</h4><p>Metode optimalitas statistik D-optimal/Latin Hypercube merupakan materi Bidang 01 Matematika. Rujukan: Çengel & Cimbala (2024), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Subbab 2D (data collapse).</p>
  <h4>Kesalahan umum</h4><p>Menguji lima kecepatan berbeda pada bola kecil lalu mengulanginya pada bola besar tepat di nilai $\mathrm{Re}$ yang sama tanpa tujuan validasi.</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi independensi variasi satu grup Pi dalam satu seri</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan pengujian sehingga efek $\Pi_2$ dapat dipisahkan tegas dari efek $\Pi_3$ ketika keduanya aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol ubah-variabel agar kurva $\Pi_1(\Pi_2, \Pi_3)$ terpetakan tanpa kerancuan.</p>
  <h4>Poin bahasan</h4><p>Masalah terkopelnya $\mathrm{Re}$ dan $\mathrm{Fr}$ saat hanya kecepatan $V$ yang dinaikkan; cara menahan $\mathrm{Fr}$ konstan (mis. ubah skala $L$ atau kedalaman $y$) saat memvariasikan $\mathrm{Re}$, atau mengubah temperatur.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memetakan turunan parsial $\partial \Pi_1 / \partial \Pi_2$ pada $\Pi_3$ tetap, kombinasi variabel fisik wajib menjaga $\Pi_3 = \text{konstan}$ saat $\Pi_2$ berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu grup $\Pi_i$ sebagai sumbu absis utama -> tahan grup lain konstan per seri -> gunakan variabel unik yang hanya muncul di satu grup bila tersedia (mis. $\mu$ hanya di $\mathrm{Re}$, $\sigma$ hanya di $\mathrm{We}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengujian dua parameter $(\mathrm{Re}, \varepsilon/D)$, kekasaran relatif $\varepsilon/D$ ditahan tetap dengan memakai satu pipa uji, lalu $\mathrm{Re}$ disapu penuh dengan mengubah debit $Q$. Selanjutnya ganti pipa ke kekasaran baru untuk seri kurva kedua. Latihan: rancang strategi serupa untuk memisahkan efek $\mathrm{Re}$ dan $L/D$ pada katup atau nosel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis regresi multivariat ANOVA. Rujukan: Çengel & Cimbala (2024), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep independensi ruang nol Subbab 3D ke praktik laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan $V$ saluran terbuka lalu melaporkan perubahan koefisien semata-mata sebagai fungsi $\mathrm{Re}$, padahal $\mathrm{Fr}$ ikut naik.</p>
  </details>

  <details>
  <summary><h3>D. Protokol visualisasi dan pemeriksaan kolaps data antar-fluida</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar grafik hasil uji tak berdimensi untuk mendeteksi kegagalan kesamaan sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi secara visual apakah model analisis dimensi yang dipakai sudah lengkap atau masih ada parameter hilang.</p>
  <h4>Poin bahasan</h4><p>Penggunaan penanda simbol berbeda per ukuran model / jenis fluida; penyertaan batang galat (<em>error bars</em>) dari Bab 14E; diagnosis pola pemisahan sistematis (bias) vs sebaran acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva kolaps dianggap sah bila selisih antara dua seri model berbeda berada dalam rentang gabungan ketidakpastian $\sqrt{u_{\text{seri 1}}^2 + u_{\text{seri 2}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot seluruh seri data dalam satu bidang $(\Pi_2, \Pi_1)$ dengan simbol berbeda per fluida/ukuran -> periksa apakah seluruh simbol bercampur acak dalam satu pita -> jika satu seri selalu berada di atas seri lain, cari variabel hilang (mis. $\varepsilon/D$ atau efek blokade).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua ukuran model bola halus diuji di udara ($D_1 = 0{,}05\,\text{m}$ dan $D_2 = 0{,}15\,\text{m}$) pada $\mathrm{Re}$ yang sama. Bila seri $D_2$ selalu menghasilkan $C_D$ lebih tinggi $15\%$ di atas seri $D_1$, curigai efek blokade terowongan angin karena ukuran $D_2$ terlalu besar relatif terhadap penampang uji! Latihan: jelaskan dua penyebab sistematis jika seri air dan minyak gagal kolaps pada plot $C_D$ vs $\mathrm{Re}$.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian statistik uji kebaikan suai chi-kuadrat penuh. Rujukan: Çengel & Cimbala (2024), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali Subbab 2D dengan kriteria ketidakpastian dari Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh titik data lintas ukuran dengan garis rata-rata tanpa menampilkan simbol asal masing-masing seri.</p>
  </details>

  <details>
  <summary><h3>E. Standar dokumentasi kondisi batas dan sifat fluida uji</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metadata wajib yang harus dicatat pada setiap lembar uji agar data dapat direproduksi dan diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki format lembar catatan eksperimen yang mencegah kesalahan konversi satuan atau temperatur.</p>
  <h4>Poin bahasan</h4><p>Metadata wajib: temperatur dan tekanan absolut fluida, sumber tabel sifat ($\rho, \mu, \sigma, \gamma$), definisi pasti $L_{\text{ref}}$ dan $A_{\text{ref}}$, toleransi geometri dan kekasaran, serta tanggal kalibrasi sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap angka grup $\Pi$ dalam laporan wajib dapat ditelusuri kembali ke rumus definisi, nilai input berdimensi SI, dan sumber sifat fluida yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat templat satu halaman berisi tabel: [Parameter Fisik] | [Nilai & Satuan SI] | [Ketidakpastian] | [Sumber] -> hitung grup $\Pi$ secara otomatis lewat rumus terverifikasi -> arsipkan bersama grafik kolaps.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar uji mencatat '$\mathrm{Re} = 4{,}2 \times 10^4$' tanpa menyebut apakah memakai $D$ atau $R$, atau temperatur air $12\,{}^\circ\text{C}$ vs $25\,{}^\circ\text{C}$: data ini tidak dapat dipakai untuk validasi silang. Dengan mencatat $T = 18{,}5\,{}^\circ\text{C}$, $p = 101{,}1\,\text{kPa}$, $D = 50{,}2 \pm 0{,}1\,\text{mm}$, dan $\mu$ dari tabel NIST/White, data terjamin reproducible. Latihan: susun daftar metadata minimal untuk pengujian saluran terbuka skala $1:20$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen basis data laboratorium (LIMS). Rujukan: Çengel & Cimbala (2024), bab 7; White & Xue (2022), bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterlacakan data menuju studi kasus terpadu di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghapus data mentah berdimensi setelah seluruh titik diubah menjadi $\Pi$, sehingga audit ulang saat terjadi kesalahan satuan menjadi mustahil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Daftar Periksa Audit Dimensi, dan Studi Kasus Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh perangkat buku dalam satu alur kerja ujung-ke-ujung, dua studi kasus terpadu, daftar periksa audit 10 butir, serta batas transisi menuju Buku 07 dan Buku 12.</p>

  <details>
  <summary><h3>A. Alur kerja terpadu analisis dimensi hingga ekstrapolasi prototipe</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh rangkaian langkah kerja buku ini menjadi satu peta jalan operasional delapan tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan proyek analisis dimensi dan pemodelan skala baru secara mandiri dari nol hingga laporan akhir.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: rumuskan masalah & daftar variabel; 2: cek homogenitas & rank $j$; 3: turunkan $k = n - j$ grup $\Pi$; 4: transformasikan ke bilangan standar ($\mathrm{Re}, \mathrm{Fr}, \mathrm{Ma}, \mathrm{We}, \mathrm{Eu}$); 5: cek konflik similitud; 6: susun matriks uji; 7: ekstrapolasi + ketidakpastian; 8: dokumentasikan bias skala.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran wajib tiap tahap saling mengunci: kesalahan satu tahap (seperti salah hitung $j$ pada Tahap 2 atau lupa $\mathrm{Ma}$ pada Tahap 5) membatalkan validitas Tahap 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta delapan tahap sebagai kerangka daftar isi laporan rekayasa -> tandai gerbang verifikasi di antara tahap (cek dimensi, cek determinan, cek kolaps data, cek batas validitas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perencanaan uji pendingin udara berkecepatan tinggi, alur ini langsung menghentikan uji air skala kecil pada Tahap 5 begitu $\mathrm{Ma}_p = 0{,}65$ terdeteksi, lalu mengarahkan ke uji udara bertekanan dengan koreksi $\gamma$. Latihan: petakan masalah pengujian aerodinamik cerobong asap ke dalam delapan tahap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jadwal proyek atau penganggaran biaya fasilitas laboratorium. Rujukan: Buckingham (1914); Barenblatt (1996); White & Xue (2022); Gerhart, Gerhart, & Hochstein (2018); Çengel & Cimbala (2024).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh materi Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung rasio skala $V_r$ dari rumus hafalan tanpa menjalankan Tahap 1–4 terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus terpadu I: penskalaan aliran dan hambatan silinder</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh konsep buku pada satu masalah klasik utuh dari daftar variabel hingga prediksi gaya dan frekuensi pusaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melihat integrasi nyata antara Buckingham Pi, $\mathrm{Re}$, $\mathrm{St}$, $C_D$, dan ekstrapolasi ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Prototipe tiang silinder di udara ($D_p = 0{,}4\,\text{m}, L_p = 4{,}0\,\text{m}, V_p = 10\,\text{m/s}, \rho_p = 1{,}2\,\text{kg/m}^3, \nu_p = 1{,}5\times 10^{-5}\,\text{m}^2/\text{s}$); model skala $1:4$ ($D_m = 0{,}1\,\text{m}, L_m = 1{,}0\,\text{m}$) diuji dalam air ($\rho_m = 998\,\text{kg/m}^3, \nu_m = 1{,}0\times 10^{-6}\,\text{m}^2/\text{s}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi: $\mathrm{Re}_p = (10)(0{,}4)/(1{,}5\times 10^{-5}) = 2{,}67\times 10^5$ (perhatikan $L/D = 10$ sama!). Syarat $\mathrm{Re}_m = \mathrm{Re}_p$ memberi $V_m = (2{,}67\times 10^5)(10^{-6})/0{,}1 = 2{,}67\,\text{m/s}$. Rasio gaya $F_r = (\rho_m/\rho_p)(V_m/V_p)^2(D_m/D_p)^2 = (998/1{,}2)(0{,}2667)^2(0{,}25)^2 = 3{,}696$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi $L_m/D_m = L_p/D_p$ -> samakan $\mathrm{Re}$ -> hitung $V_m$ -> ukur $F_{D,m}$ dan $f_m$ -> ekstrapolasi $F_{D,p} = F_{D,m}/F_r$ dan frekuensi pusaran $f_p = f_m (V_p/V_m)(D_m/D_p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika uji model air pada $V_m = 2{,}67\,\text{m/s}$ mengukur gaya $F_{D,m} = 3{,}56\,\text{kN}$ dan frekuensi pusaran $f_m = 5{,}34\,\text{Hz}$, maka gaya prototipe $F_{D,p} = 3560/3{,}696 = 963{,}1\,\text{N}$ dan frekuensi pusaran prototipe $f_p = 5{,}34 \times (10/2{,}667) \times (0{,}1/0{,}4) = 5{,}01\,\text{Hz}$ ($\mathrm{St} = 0{,}20$). Latihan: cek apakah efek blokade dinding atau permukaan bebas perlu ditambahkan pada uji air tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas getaran lentur struktur tiang atau kelelahan bahan (<em>fatigue</em>). Rujukan: Buckingham (1914); Barenblatt (1996); White & Xue (2022); Gerhart, Gerhart, & Hochstein (2018); Çengel & Cimbala (2024).</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 5, 7, 11A, 11F, 13, dan 14B dalam satu contoh utuh.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyamakan rasio aspek $L/D = 10$ antara silinder model dan prototipe sehingga efek ujung tiga dimensi berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus terpadu II: parameter tak berdimensi pompa sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tiga grup tak berdimensi inti mesin fluida berputar (koefisien aliran, head, dan daya) sebagai aplikasi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai hukum afinitas pompa sebagai konsekuensi langsung Teorema Buckingham Pi.</p>
  <h4>Poin bahasan</h4><p>Variabel performa: $g H$ (head spesifik), $\dot{W}$ (daya), $Q$ (debit), $D$ (diameter impeler), $\omega$ (putaran rad/s), $\rho$, $\mu$; pemilihan berulang $(D, \omega, \rho)$; munculnya $C_Q, C_H, C_P$ dan $\mathrm{Re}_\omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan berulang $(D, \omega, \rho)$: $C_Q = \frac{Q}{\omega D^3}$, $C_H = \frac{g H}{\omega^2 D^2}$, $C_P = \frac{\dot{W}}{\rho \omega^3 D^5}$, dan $\mathrm{Re}_\omega = \frac{\rho \omega D^2}{\mu}$. Saat $\mathrm{Re}_\omega$ tinggi dan efek viskos lemah, diperoleh hukum afinitas: $Q \propto \omega D^3$, $H \propto \omega^2 D^2$, $\dot{W} \propto \omega^3 D^5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun variabel dan dimensi -> terapkan enam langkah Bab 5 dengan $(D, \omega, \rho)$ -> nyatakan $C_H = \Phi(C_Q, \mathrm{Re}_\omega)$ -> gunakan rasio skala untuk memprediksi titik operasi baru bila putaran $\omega$ diubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa berputar pada $N_1 = 1{.}200\,\text{rpm}$ menghasilkan $Q_1 = 0{,}05\,\text{m}^3/\text{s}$, $H_1 = 20\,\text{m}$, dan $\dot{W}_1 = 12\,\text{kW}$. Jika putaran dinaikkan ke $N_2 = 1{,}800\,\text{rpm}$ (rasio $1{,}5\times$) pada diameter sama: $Q_2 = 0{,}05 \times 1{,}5 = 0{,}075\,\text{m}^3/\text{s}$, $H_2 = 20 \times 1{,}5^2 = 45\,\text{m}$, dan $\dot{W}_2 = 12 \times 1{,}5^3 = 40{,}5\,\text{kW}$. Latihan: buktikan dimensi ketiga koefisien $C_Q, C_H, C_P$ sama dengan $M^0 L^0 T^0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometri sudu pompa, kurva NPSH, maupun optimasi kavitasi rinci. Rujukan: Buckingham (1914); Barenblatt (1996); White & Xue (2022); Gerhart, Gerhart, & Hochstein (2018); Çengel & Cimbala (2024).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi analisis dimensi di luar aliran pipa dan saluran terbuka.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan putar dalam rpm secara langsung untuk menghitung $\mathrm{Re}_\omega$ tanpa mengonversi ke rad/s.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa 10 butir audit dimensi dan kesamaan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen audit ringkas yang dapat langsung dipakai untuk memeriksa laporan tugas, skripsi, atau desain industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan cacat dimensi, konflik skala, atau salah satuan dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p>10 butir audit: (1) satuan SI pokok; (2) temperatur & tekanan absolut; (3) variabel bebas redundansi; (4) rank matriks $j$; (5) jumlah $k = n - j$; (6) tiap $\Pi$ tak berdimensi & bebas linear; (7) isolasi variabel dependen; (8) definisi konvensi ($\mathrm{Fr}$ vs $\mathrm{Fr}^2$, $C_D$ $A_{\text{ref}}$); (9) pemeriksaan konflik $\mathrm{Re}/\mathrm{Fr}/\mathrm{Ma}/\mathrm{We}$; (10) ketidakpastian skala & batas validitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap butir audit bersifat biner (LULUS / PERBAIKI) dengan satu bukti numerik singkat di sampingnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa butir 1–10 secara berurutan pada setiap laporan akhir -> tunda pengambilan keputusan desain apabila butir 2, 4, 6, atau 9 berstatus PERBAIKI.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit cepat pada laporan orang lain: menemukan rumus kecepatan suara memakai $T = 25\,{}^\circ\text{C}$ (gagal Butir 2) dan $\mathrm{Eu}$ dibandingkan terhadap $K_L$ tanpa faktor $2$ (gagal Butir 8). Perbaikan langsung menyelamatkan error sebesar faktor $>2$ pada estimasi ukuran pompa. Latihan: audit salah satu contoh kasus lama dari catatan kuliah Anda sendiri memakai kesepuluh butir tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan keselamatan proses industri formal (HAZOP). Rujukan: Buckingham (1914); Barenblatt (1996); White & Xue (2022); Gerhart, Gerhart, & Hochstein (2018); Çengel & Cimbala (2024).</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai panduan kontrol kualitas akhir seluruh Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu pengecekan dimensi akhir sudah cukup tanpa mengaudit asumsi fisik dan konvensi referensi.</p>
  </details>

  <details>
  <summary><h3>E. Peta transisi menuju aliran pipa (Buku 07) dan CFD (Buku 12)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara eksplisit bagaimana fondasi dimensi buku ini dipakai pada buku-buku berikutnya dalam rumpun Mekanika Fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi Buku 06 di dalam kurikulum serial serta batas topik yang tidak dibahas di sini.</p>
  <h4>Poin bahasan</h4><p>Jembatan ke Buku 07 (<em>Aliran Pipa: Laminar, Transisi, dan Turbulen</em>): pemakaian $\mathrm{Re}_D, \varepsilon/D,$ dan $f = 64/\mathrm{Re}$; jembatan ke Buku 08 (kehilangan minor $K_L$); jembatan ke Buku 09 (lapisan batas $\mathrm{Re}_x$); jembatan ke Buku 12 (validasi CFD tak berdimensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh keterkaitan langsung: korelasi pipa yang akan dipelajari di Buku 07 merupakan bentuk khusus $\Pi_1 = \Phi(\Pi_2, \Pi_3)$ dengan $f = \Delta p D / (\frac{1}{2}\rho V^2 L) = \Phi(\mathrm{Re}_D, \varepsilon/D)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar pustaka primer (Buckingham 1914; Rayleigh 1915; Bridgman 1922; Barenblatt 1996; White & Xue 2022; Munson et al. 2018; Çengel & Cimbala 2024; ISO 80000-1:2022) sebagai rujukan lanjut sesuai topik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji pemahaman prasyarat sebelum masuk Buku 07, verifikasi bahwa Anda dapat menurunkan $f = \frac{\Delta p D}{\frac{1}{2}\rho V^2 L} = \Phi(\mathrm{Re}_D, \varepsilon/D, L/D)$ langsung dari analisis dimensi pipa. Latihan: tuliskan dua grup tak berdimensi tambahan yang akan Anda hadapi saat mempelajari perpindahan panas konveksi paksa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi teknis mendalam Buku 07–12 agar batas antar-buku dalam rumpun Mekanika Fluida tetap bersih. Rujukan: Buckingham (1914); Barenblatt (1996); White & Xue (2022); Gerhart, Gerhart, & Hochstein (2018); Çengel & Cimbala (2024).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Mencari tabel katalog kehilangan minor katup atau tutorial simulasi CFD penuh di dalam Buku 06.</p>
  </details>

</details>
