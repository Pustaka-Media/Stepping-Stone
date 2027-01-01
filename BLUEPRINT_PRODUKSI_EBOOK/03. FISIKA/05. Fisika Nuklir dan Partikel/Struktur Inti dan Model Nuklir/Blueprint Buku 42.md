<h1>Blueprint Buku 42: Model Tetes Cair: Formula Massa Bethe-Weizsäcker</h1>
<p><strong>Catatan:</strong> Cetak biru produksi buku teks sarjana fisika nuklir mengenai Model Tetes Cair (Liquid Drop Model) dan Formula Massa Semi-Empiris Bethe-Weizsäcker: suku volume, permukaan, Coulomb, asimetri, pasangan, lembah kestabilan beta, energi pemisahan nukleon, serta mekanisme fisi nuklir via deformasi. TIDAK membahas model shell (dibahas di Buku 43 Fisika Nuklir dan Partikel).</p>
<h2>Daftar Bab Buku 42</h2>
<ol>
  <li>Bab 1: Kerapatan Nuklir dan Analogi Tetes Cair (6 subbab)</li>
  <li>Bab 2: Suku Volume ($a_v A$) (5 subbab)</li>
  <li>Bab 3: Suku Permukaan ($-a_s A^{2/3}$) (5 subbab)</li>
  <li>Bab 4: Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$) (5 subbab)</li>
  <li>Bab 5: Suku Asimetri ($-a_a (A-2Z)^2/A$) (5 subbab)</li>
  <li>Bab 6: Suku Pasangan ($\delta(A,Z)$) (5 subbab)</li>
  <li>Bab 7: Lembah Kestabilan Beta dan Parabola Isobar (5 subbab)</li>
  <li>Bab 8: Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF (5 subbab)</li>
  <li>Bab 9: Pengukuran Massa Presisi dan Evaluasi Tabel AME (5 subbab)</li>
  <li>Bab 10: Komputasi Numerik dan Studi Kasus Massa SEMF (5 subbab)</li>
  <li>Bab 11: Ekspansi Permukaan dan Deformasi Tetes Cair (5 subbab)</li>
  <li>Bab 12: Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas (5 subbab)</li>
  <li>Bab 13: Energetika dan Dinamika Fragmen Fisi (5 subbab)</li>
  <li>Bab 14: Getaran Klasik Tetes Cair (Ringkasan Fenomenologis) (5 subbab)</li>
  <li>Bab 15: Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron (5 subbab)</li>
  <li>Bab 16: Kesalahan Umum dan Miskonsepsi Model Tetes Cair (5 subbab)</li>
  <li>Bab 17: Latihan Komprehensif dan Soal Analitis Terpadu (5 subbab)</li>
  <li>Bab 18: Sintesis dan Transisi ke Model Shell (Buku 43) (5 subbab)</li>
</ol>
<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Krane, K. S. (1987). <em>Introductory Nuclear Physics</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-471-80553-3.</li>
  <li><strong>[S2]</strong> Bertulani, C. A. (2007). <em>Nuclear Physics in a Nutshell</em>. Princeton University Press. ISBN 978-0-691-12505-3.</li>
  <li><strong>[S3]</strong> Ring, P., &amp; Schuck, P. (2004). <em>The Nuclear Many-Body Problem</em>. Springer. ISBN 978-3-540-21206-5.</li>
</ul>
<details>
<summary><h2>Bab 1: Kerapatan Nuklir dan Analogi Tetes Cair</h2></summary>
<p><strong>Catatan:</strong> Sifat saturasi gaya inti, kerapatan konstan, dan dasar analogi makroskopik tetes cairan.</p>
  <details>
  <summary><h3>A. Jari-Jari Nuklir dan Hukum $R = r_0 A^{1/3}$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jari-jari dan volume inti dari jumlah nukleon $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Eksperimen hamburan elektron menunjukkan volume inti sebanding dengan $A$ dan rapat nukleon hampir konstan [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung jari-jari dan volume inti dari jumlah nukleon $A$. (2) Besaran dan notasi inti: $R$: jari-jari inti (fm); $r_0\approx 1,2\text{--}1,25$ fm; $A=Z+N$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$R$: jari-jari inti (fm); $r_0\approx 1,2\text{--}1,25$ fm; $A=Z+N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V=\frac{4}{3}\pi R^3 = \frac{4}{3}\pi r_0^3 A$, sehingga rapat $\rho_0\approx 0,17$ nukleon/fm$^3$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{56}$Fe ($A=56$, $r_0=1,2$ fm), $R=1,2\times 56^{1/3}=4,59$ fm. Latihan: hitung $R$ untuk $^{208}$Pb ($A=208$); jawaban: $7,11$ fm.</p>
  <h4>Batas Cakupan</h4><p>Model jari-jari seragam; tidak membahas halo neutron Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat suku volume dan Coulomb (Bab 2 dan 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira jari-jari inti bertambah linier dengan $A$.</p>
  </details>
  <details>
  <summary><h3>B. Massa Atom, Satuan Massa Atom (u), dan Defek Massa</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi defek massa menjadi energi ikat dalam MeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi ikat muncul karena massa inti lebih kecil daripada jumlah massa proton dan neutron penyusunnya [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mengonversi defek massa menjadi energi ikat dalam MeV. (2) Besaran dan notasi inti: $1\text{ u}=931,494$ MeV/$c^2$; $m_p=1,007276$ u; $m_n=1,008665$ u; $m_e=0,000549$ u (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ u}=931,494$ MeV/$c^2$; $m_p=1,007276$ u; $m_n=1,008665$ u; $m_e=0,000549$ u.</p>
  <h4>Rumus &amp; prosedur</h4><p>$B(Z,A)=[Z m_H + N m_n - M(Z,A)]c^2$ memakai massa atom netral [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Deuteron ($M=2,014102$ u): $\Delta m=1,007825+1,008665-2,014102=0,002388$ u, sehingga $B=2,224$ MeV. Latihan: hitung $B/A$ deuteron; jawaban: $1,112$ MeV/nukleon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi energi ikat elektron skala eV.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab formula massa Menghubungkan uraian pada Bab 1 (Kerapatan Nuklir dan Analogi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan massa inti telanjang dengan massa atom netral.</p>
  </details>
  <details>
  <summary><h3>C. Saturasi Gaya Nuklir Jangka Pendek</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tiap nukleon hanya berinteraksi kuat dengan tetangga terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Berbeda dari gaya Coulomb jangka panjang, gaya nuklir kuat meluruh dalam jangkauan $\sim 2$ fm sehingga $B/A$ relatif datar $\approx 8$ MeV [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan mengapa tiap nukleon hanya berinteraksi kuat dengan tetangga terdekat. (2) Besaran dan notasi inti: Jangkauan interaksi $\sim 1,4$ fm (pion); bilangan koordinasi lokal (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jangkauan interaksi $\sim 1,4$ fm (pion); bilangan koordinasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi potensial total $N$-benda interaksi penuh ($\propto A^2$) vs tersaturasi ($\propto A$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=100$, pasangan total $\binom{100}{2}=4950$, namun karena saturasi setiap nukleon hanya berikatan dengan ~12 tetangga terdekat. Latihan: mengapa inti berat tidak runtuh menjadi satu titik?; jawaban: inti tolak keras (hard core) pada $r<0,5$ fm.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan fenomologis tanpa potensi QCD Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung suku volume Bab 2 Menghubungkan uraian pada Bab 1 (Kerapatan Nuklir dan Analogi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya kuat tumbuh tak terbatas terhadap $A$.</p>
  </details>
  <details>
  <summary><h3>D. Analogi Tegangan Permukaan dan Ketidakmampatan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sifat makroskopik tetes cairan klasik ke materi nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sifat kerapatan konstan, energi ikat per nukleon konstan, dan energi permukaan sebanding $A^{2/3}$ sejajar dengan tetes air [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memetakan sifat makroskopik tetes cairan klasik ke materi nuklir. (2) Besaran dan notasi inti: $\gamma_s$: tegangan permukaan efektif (MeV/fm$^2$) (3) Prosedur kerja dan verifikasi pada [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma_s$: tegangan permukaan efektif (MeV/fm$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan luas permukaan $4\pi R^2$ dengan pengurangan ikatan nukleon tepi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=208$, rasio nukleon permukaan $\propto A^{-1/3}=0,169$; untuk $A=27$, $A^{-1/3}=0,333$ (dua kali lebih dominan). Latihan: mengapa inti ringan mempunyai $B/A$ lebih rendah dari besi?; jawaban: fraksi nukleon permukaan jauh lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Analogi berhenti pada fenomena kuantum shell (Buku 43).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan suku permukaan Bab 3 Menghubungkan uraian pada Bab 1 (Kerapatan Nuklir dan Analogi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tetes inti memiliki batas tajam sempurna tanpa ketebalan kulit.</p>
  </details>
  <details>
  <summary><h3>E. Kurva Energi Ikat per Nukleon ($B/A$)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan puncak kestabilan sekitar $A\approx 56\text{--}62$ dan konsekuensinya bagi fusi/fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kurva $B/A$ naik tajam di inti ringan, mencapai puncak $\approx 8,8$ MeV di $^{62}$Ni/$^{56}$Fe, lalu turun perlahan ke $\approx 7,6$ MeV di $^{238}$U [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memetakan puncak kestabilan sekitar $A\approx 56\text{--}62$ dan konsekuensinya bagi fusi/fisi. (2) Besaran dan notasi inti: $B/A$: energi ikat per nukleon (MeV) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B/A$: energi ikat per nukleon (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih $B/A$ untuk memperkirakan pelepasan energi per nukleon pada fusi vs fisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fisi $^{235}$U ($B/A\approx 7,6$ MeV) menjadi dua fragmen ($B/A\approx 8,5$ MeV), energi dilepas $\approx 235\times 0,9\approx 211$ MeV. Latihan: mengapa fusi dua inti besi bersifat endotermik?; jawaban: karena produk di atas $A=62$ memiliki $B/A$ lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tren makroskopik halus Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Landasan visual seluruh buku Menghubungkan uraian pada Bab 1 (Kerapatan Nuklir dan Analogi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan lokal $^{4}$He, $^{12}$C, $^{16}$O.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Formula Massa Semi-Empiris (SEMF)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan lima suku Bethe-Weizsäcker dan arti fisis masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Formula $B(Z,A)=a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(A-2Z)^2}{A} + \delta(A,Z)$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menuliskan lima suku Bethe-Weizsäcker dan arti fisis masing-masing. (2) Besaran dan notasi inti: $a_v, a_s, a_c, a_a, a_p$: konstanta empiris (MeV) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$a_v, a_s, a_c, a_a, a_p$: konstanta empiris (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan set parameter standar Rohlf/Krane: $a_v=15,5$, $a_s=16,8$, $a_c=0,72$, $a_a=23$, $a_p=34$ MeV ($A^{-3/4}$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $B/A$ aproksimasi $^{56}$Fe ($Z=26, A=56$): $868-245,9-122,3-6,6+1,7=494,9$ MeV ($8,84$ MeV/nukleon). Latihan: sebutkan suku yang selalu positif pada inti stabil; jawaban: hanya suku volume $a_v A$ (dan suku pairing untuk genap-genap).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas suku koreksi shell Strutinsky Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Peta bab 2 sampai bab 6 Menghubungkan uraian pada Bab 1 (Kerapatan Nuklir dan Analogi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan set konstanta berbeda-beda dalam satu perhitungan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Suku Volume ($a_v A$)</h2></summary>
<p><strong>Catatan:</strong> Energi ikat curah proporsional jumlah nukleon dan batas materi nuklir tak hingga.</p>
  <details>
  <summary><h3>A. Asal Fisis Suku Volume dan Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan linier $B_v = a_v A$ dari gaya nuklir jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap nukleon di bagian dalam merasakan jumlah tetangga tetap [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan ketergantungan linier $B_v = a_v A$ dari gaya nuklir jangka pendek. (2) Besaran dan notasi inti: $B_v=a_v A$; $a_v\approx 15,5\text{--}15,8$ MeV (3) Prosedur kerja dan verifikasi pada [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_v=a_v A$; $a_v\approx 15,5\text{--}15,8$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kontribusi $a_v$ pada materi nuklir simetris tak hingga ($A\to\infty, N=Z$, tanpa Coulomb) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{120}$Sn ($A=120$, $a_v=15,5$ MeV), $B_v=1860$ MeV. Latihan: berapa $B_v$ untuk $^{238}$U?; jawaban: $3689$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Model materi nuklir ideal Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan terhadap $a_s$ di Bab 3 Menghubungkan uraian pada Bab 2 (Suku Volume ($a_v A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $a_v=8$ MeV (itu nilai bersih setelah dikurangi suku lain).</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan $a_v\approx 15,5$ MeV vs $B/A\approx 8$ MeV</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pengurangan energi curah akibat permukaan, Coulomb, dan asimetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi curah tereduksi hampir separuh pada inti berat oleh gaya tolak Coulomb dan asimetri [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mengkuantifikasi pengurangan energi curah akibat permukaan, Coulomb, dan asimetri. (2) Besaran dan notasi inti: $\Delta(B/A)=a_v - B/A$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta(B/A)=a_v - B/A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rinci persen reduksi tiap suku pada $^{238}$U [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{238}$U ($a_v=15,5$): permukaan $16,8\times 38,4/238=2,71$/nukleon, Coulomb $0,72\times 92\times 91/(6,20\times 238)=4,08$/nukleon, dan asimetri $23\times 54^2/238^2=1,18$/nukleon; sisa bersih $15,5-2,71-4,08-1,18=7,53$ MeV/nukleon. Latihan: suku reduksi mana terbesar di $^{238}$U?; jawaban: suku Coulomb.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada inti berat stabil Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2–5 Menghubungkan uraian pada Bab 2 (Suku Volume ($a_v A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira $a_v$ adalah energi ikat total per nukleon.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan $a_v$ dengan Gas Fermi Nukleon</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi kinetik Fermi rata-rata materi nuklir simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi ikat curah merupakan selisih antara potensial tarik kuat (~$-39$ MeV) dan energi kinetik Fermi positif (~$+23$ MeV) [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung energi kinetik Fermi rata-rata materi nuklir simetris. (2) Besaran dan notasi inti: $E_F\approx 38$ MeV; $\langle T\rangle=\frac{3}{5}E_F\approx 22,8$ MeV (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_F\approx 38$ MeV; $\langle T\rangle=\frac{3}{5}E_F\approx 22,8$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi potensi efektif per nukleon $\langle V\rangle = -(a_v+\langle T\rangle)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $a_v=15,7$ MeV dan $\langle T\rangle=22,8$ MeV, potensi efektif $\approx -38,5$ MeV. Latihan: berapa energi kinetik Fermi rata-rata bila $E_F=33$ MeV?; jawaban: $19,8$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gambaran rata-rata gas Fermi Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Relevan dengan suku asimetri Bab 5 Menghubungkan uraian pada Bab 2 (Suku Volume ($a_v A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi kinetik nol-titik Pauli.</p>
  </details>
  <details>
  <summary><h3>D. Kompresibilitas Materi Nuklir ($K_\infty$)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kekakuan tetes cairan inti terhadap perubahan rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Modulus kompresi $K_\infty=9\rho_0^2\frac{d^2(E/A)}{d\rho^2}\approx 230\text{--}250$ MeV [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Mendefinisikan kekakuan tetes cairan inti terhadap perubahan rapat. (2) Besaran dan notasi inti: $K_\infty$: kompresibilitas materi nuklir (MeV) (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$K_\infty$: kompresibilitas materi nuklir (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan energi saat kerapatan inti ditekan 10% [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan $\Delta(E/A)\approx \frac{K_\infty}{18}(\Delta\rho/\rho_0)^2$. Untuk $K_\infty=240$ MeV dan $\Delta\rho/\rho_0=0,1$, $\Delta(E/A)=0,13$ MeV. Latihan: jika $\Delta\rho/\rho_0=0,2$, berapa $\Delta(E/A)$?; jawaban: $0,53$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konseptual tanpa EoS bintang neutron rinci Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Mendukung teori mode deformasi Bab 11 Menghubungkan uraian pada Bab 2 (Suku Volume ($a_v A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tetes inti sangat mudah dimampatkan seperti gas ideal.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas Fit Global terhadap Parameter $a_v$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis korelasi kuat antara $a_v$ dan $a_s$ dalam pencocokan massa eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Perubahan kecil $a_v$ dapat dikompensasi perubahan $a_s$ pada rentang massa tertentu [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menganalisis korelasi kuat antara $a_v$ dan $a_s$ dalam pencocokan massa eksperimen. (2) Besaran dan notasi inti: Rasio $a_s/a_v\approx 1,1\text{--}1,2$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $a_s/a_v\approx 1,1\text{--}1,2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua set parameter standar (Krane vs Myers-Swiatecki) pada $^{16}$O dan $^{208}$Pb [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih $a_v=15,5$ vs $15,8$ MeV menghasilkan beda $+62$ MeV pada $^{208}$Pb sebelum dikompensasi $a_s$. Latihan: mengapa kedua set tetap cocok di massa menengah?; jawaban: korelasi negatif antara koefisien volume dan permukaan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemahaman statistik fit Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Dasar evaluasi galat SEMF Bab 8 Menghubungkan uraian pada Bab 2 (Suku Volume ($a_v A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengutip satu angka $a_v$ seolah konstanta alam universal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Suku Permukaan ($-a_s A^{2/3}$)</h2></summary>
<p><strong>Catatan:</strong> Pengurangan energi ikat akibat ikatan nukleon yang tidak jenuh di permukaan inti.</p>
  <details>
  <summary><h3>A. Penurunan Ketergantungan $A^{2/3}$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan luas permukaan bola $4\pi R^2$ ke suku $-a_s A^{2/3}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Nukleon tepi kehilangan sekitar separuh tetangga dibandingkan nukleon dalam [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghubungkan luas permukaan bola $4\pi R^2$ ke suku $-a_s A^{2/3}$. (2) Besaran dan notasi inti: $B_s=-a_s A^{2/3}$; $a_s\approx 16,8\text{--}18,3$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_s=-a_s A^{2/3}$; $a_s\approx 16,8\text{--}18,3$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan permukaan nuklir $\sigma_s=a_s/(4\pi r_0^2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a_s=17,2$ MeV dan $r_0=1,2$ fm, $\sigma_s=17,2/(4\pi\times 1,44)=0,95$ MeV/fm$^2$. Latihan: hitung $B_s$ untuk $^{64}$Zn ($A=64$, $a_s=16,8$ MeV); jawaban: $-268,8$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Bola sempurna tanpa deformasi Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Dasar perubahan permukaan saat fisi Bab 11 Menghubungkan uraian pada Bab 3 (Suku Permukaan ($-a_s A^{2/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Salah memakai eksponen $A^{1/3}$ bukannya $A^{2/3}$.</p>
  </details>
  <details>
  <summary><h3>B. Efek Tegangan Permukaan pada Penggabungan Dua Tetes</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keuntungan energi permukaan ketika dua inti ringan bergabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penggabungan mengurangi luas permukaan total karena $(A_1+A_2)^{2/3} < A_1^{2/3}+A_2^{2/3}$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung keuntungan energi permukaan ketika dua inti ringan bergabung. (2) Besaran dan notasi inti: $\Delta B_s = a_s(A_1^{2/3}+A_2^{2/3}-A^{2/3})$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta B_s = a_s(A_1^{2/3}+A_2^{2/3}-A^{2/3})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keuntungan permukaan saat dua inti $A=100$ bergabung menjadi $A=200$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a_s=16,8$ MeV: $2\times 100^{2/3}-200^{2/3}=43,09-34,20=8,89$; keuntungan $\Delta B_s=+149$ MeV. Latihan: apakah perubahan permukaan menguntungkan fisi atau fusi?; jawaban: menguntungkan fusi (melawan fisi).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gaya Coulomb untuk isolasi efek Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Dipakai menghitung parameter fisibilitas Bab 12 Menghubungkan uraian pada Bab 3 (Suku Permukaan ($-a_s A^{2/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan permukaan mendorong inti berat membelah diri.</p>
  </details>
  <details>
  <summary><h3>C. Ketebalan Kulit Nuklir vs Model Bola Tajam</h3></summary>
  <p><strong>Catatan:</strong> Menilai batas aproksimasi distribusi rapat Fermi (Woods-Saxon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Profil rapat nyata meluruh dari 90% ke 10% dalam ketebalan kulit $t\approx 2,3$ fm [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menilai batas aproksimasi distribusi rapat Fermi (Woods-Saxon). (2) Besaran dan notasi inti: $a$: diffuseness parameter ($\approx 0,52$ fm); $t=4,4a$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$a$: diffuseness parameter ($\approx 0,52$ fm); $t=4,4a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketebalan kulit terhadap jari-jari $^{12}$C vs $^{208}$Pb [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $t/R$ pada $^{12}$C ($R=2,7$ fm) adalah 0,85 (hampir seluruh inti adalah kulit!), sedangkan pada $^{208}$Pb ($R=7,1$ fm) hanya 0,32. Latihan: mengapa tetes cair kurang akurat untuk inti sangat ringan?; jawaban: porsi nukleon permukaan terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan potensial Woods-Saxon Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan deviasi SEMF di $A<20$ (Bab 8) Menghubungkan uraian pada Bab 3 (Suku Permukaan ($-a_s A^{2/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan inti ringan seperti $^{4}$He punya bagian dalam curah konstan.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Luas Permukaan Akibat Deformasi Kuadrupol</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor koreksi $B_s(\alpha_2)$ saat bola inti memanjang menjadi elipsoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Deformasi prolat/oblat menaikkan luas permukaan sebesar $1+\frac{2}{5}\alpha_2^2$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung faktor koreksi $B_s(\alpha_2)$ saat bola inti memanjang menjadi elipsoid. (2) Besaran dan notasi inti: $E_s(\varepsilon)=E_s^0(1+\frac{2}{5}\alpha_2^2)$ (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_s(\varepsilon)=E_s^0(1+\frac{2}{5}\alpha_2^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kenaikan energi permukaan pada $\alpha_2=0,3$ untuk $^{236}$U [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $E_s^0=16,8\times 236^{2/3}=642$ MeV dan $\frac{2}{5}(0,09)=0,036$, $\Delta E_s=+23,1$ MeV. Latihan: berapa $\Delta E_s$ untuk $\alpha_2=0,2$?; jawaban: $+10,3$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi deformasi kecil hingga orde kuadratik Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Separuh pertama penurunan parameter fisibilitas Bab 12 Menghubungkan uraian pada Bab 3 (Suku Permukaan ($-a_s A^{2/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan deformasi memperkecil luas permukaan bola.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Empiris $a_s$ dari Kurva Massa</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $a_s$ dari selisih energi ikat inti simetris $N=Z$ setelah dikoreksi Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Plot $(B+B_c)/A$ terhadap $A^{-1/3}$ menghasilkan garis lurus dengan gradien $-a_s$ dan intersep $a_v$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menentukan nilai $a_s$ dari selisih energi ikat inti simetris $N=Z$ setelah dikoreksi Coulomb. (2) Besaran dan notasi inti: Regresi linier $y=a_v - a_s x$ dengan $x=A^{-1/3}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Regresi linier $y=a_v - a_s x$ dengan $x=A^{-1/3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan metode grafik tersebut untuk sekelompok inti $N=Z$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada $A^{-1/3}=0,30$ didapat $y=10,46$ dan pada $A^{-1/3}=0,40$ didapat $y=8,78$, maka $a_s=(10,46-8,78)/0,10=16,8$ MeV dan $a_v=15,5$ MeV. Latihan: berapa nilai $y$ pada $x=0$?; jawaban: $a_v=15,5$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Analisis data sederhana Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji numerik Bab 10 Menghubungkan uraian pada Bab 3 (Suku Permukaan ($-a_s A^{2/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus koreksi Coulomb sebelum melakukan regresi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)</h2></summary>
<p><strong>Catatan:</strong> Energi tolak elektrostatik antar-proton dalam bola bermuatan seragam.</p>
  <details>
  <summary><h3>A. Penurunan Energi Elektrostatik Bola Bermuatan Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $E_c=\frac{3}{5}\frac{Z^2 e^2}{4\pi\varepsilon_0 R}$ dengan integral cangkang konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi merakit bola muatan $Q=Ze$ menghasilkan koefisien $a_c=\frac{3}{5}\frac{e^2}{4\pi\varepsilon_0 r_0}$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan $E_c=\frac{3}{5}\frac{Z^2 e^2}{4\pi\varepsilon_0 R}$ dengan integral cangkang konsentris. (2) Besaran dan notasi inti: $e^2/(4\pi\varepsilon_0)=1,440$ MeV$\cdot$fm (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$e^2/(4\pi\varepsilon_0)=1,440$ MeV$\cdot$fm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai teoretis $a_c$ untuk $r_0=1,2$ fm dan $1,25$ fm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r_0=1,2$ fm: $a_c=0,6\times 1,440/1,2=0,720$ MeV. Untuk $r_0=1,25$ fm: $a_c=0,691$ MeV. Latihan: hitung $B_c$ untuk $^{208}$Pb ($Z=82$, $a_c=0,72$ MeV); jawaban: $808,9$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Muatan kontinu; koreksi diskrit $Z(Z-1)$ di subbab B.</p>
  <h4>Keterkaitan</h4><p>Inti perhitungan inti cermin Bab 7 Menghubungkan uraian pada Bab 4 (Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor geometri $3/5$ bola pejal.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi Swainteraksi $Z(Z-1)$ vs $Z^2$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghilangan interaksi diri proton pada inti ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ada $Z(Z-1)/2$ pasangan proton unik, bukan $Z^2/2$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan penghilangan interaksi diri proton pada inti ringan. (2) Besaran dan notasi inti: $B_c=-a_c \frac{Z(Z-1)}{A^{1/3}}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_c=-a_c \frac{Z(Z-1)}{A^{1/3}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan persen perbedaan $Z(Z-1)$ vs $Z^2$ pada $^4$He ($Z=2$) dan $^{238}$U ($Z=92$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^4$He, $Z(Z-1)=2$ vs $Z^2=4$ (selisih 50%!). Pada $^{238}$U, $92\times 91=8372$ vs $8464$ (hanya 1,1%). Latihan: untuk $Z=1$ (hidrogen), berapa $B_c$ dengan rumus $Z(Z-1)$?; jawaban: $0$ MeV (tepat fisis).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada koreksi swainteraksi klasik Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penting pada inti cermin ringan Menghubungkan uraian pada Bab 4 (Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Memakai $Z^2$ untuk inti ringan $Z<6$.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Pertukaran Coulomb (Exchange Term)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal koreksi kecil akibat prinsip Pauli antar-proton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Efek pertukaran kuantum sedikit mengurangi tolak Coulomb sebanding $Z^{4/3}/A^{1/3}$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Mengenal koreksi kecil akibat prinsip Pauli antar-proton. (2) Besaran dan notasi inti: $\Delta E_{ex}=-\frac{3}{4}\left(\frac{3}{2\pi}\right)^{2/3}\frac{e^2}{4\pi\varepsilon_0 r_0}\frac{Z^{4/3}}{A^{1/3}}$ (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E_{ex}=-\frac{3}{4}\left(\frac{3}{2\pi}\right)^{2/3}\frac{e^2}{4\pi\varepsilon_0 r_0}\frac{Z^{4/3}}{A^{1/3}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir besar koreksi pertukaran relatif terhadap suku Coulomb utama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{208}$Pb ($Z=82$), faktor pertukaran sekitar $-20$ MeV dibanding Coulomb langsung $+810$ MeV ($approx 2,5\%$). Latihan: mengapa koreksi pertukaran mengurangi energi tolak?; jawaban: fungsi gelombang antisimetris menjaga proton paralel sedikit lebih berjauhan.</p>
  <h4>Batas Cakupan</h4><p>Koreksi sekunder; tak perlu dihitung pada SEMF dasar.</p>
  <h4>Keterkaitan</h4><p>Menambah ketelitian fit massa Menghubungkan uraian pada Bab 4 (Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira koreksi pertukaran memperbesar energi tolak.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Energi Coulomb pada Deformasi Kuadrupol</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan energi tolak Coulomb saat bola memanjang menjadi elipsoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanjangkan bola memperbesar jarak rata-rata proton sehingga energi Coulomb turun: $E_c(\alpha_2)=E_c^0(1-\frac{1}{5}\alpha_2^2)$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung penurunan energi tolak Coulomb saat bola memanjang menjadi elipsoid. (2) Besaran dan notasi inti: $\Delta E_c=-\frac{1}{5}\alpha_2^2 E_c^0$ (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E_c=-\frac{1}{5}\alpha_2^2 E_c^0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta E_c$ untuk $^{236}$U ($E_c^0=950$ MeV) pada $\alpha_2=0,3$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\frac{1}{5}(0,09)=0,018$, $\Delta E_c=-0,018\times 950=-17,1$ MeV. Latihan: bandingkan dengan $\Delta E_s=+23,1$ MeV di Bab 3.D; apakah deformasi kecil ini stabil?; jawaban: ya, total $+6,0$ MeV (penghalang belum terlampaui).</p>
  <h4>Batas Cakupan</h4><p>Orde kuadratik deformasi aksial Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Separuh kedua penurunan parameter fisibilitas Bab 12 Menghubungkan uraian pada Bab 4 (Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan deformasi menaikkan energi Coulomb.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan $N > Z$ dan Batas Stabilitas Muatan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana suku Coulomb mendorong inti berat memiliki lebih banyak neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rasio $N/Z$ naik dari 1,0 pada $^{40}$Ca menjadi 1,54 pada $^{208}$Pb untuk meredam tolak Coulomb [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memahami bagaimana suku Coulomb mendorong inti berat memiliki lebih banyak neutron. (2) Besaran dan notasi inti: $B_c/A\propto Z^2/A^{4/3}\propto A^{2/3}$ (naik terus terhadap $A$) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_c/A\propto Z^2/A^{4/3}\propto A^{2/3}$ (naik terus terhadap $A$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $N/Z$ pada $^{16}$O, $^{56}$Fe, $^{120}$Sn, dan $^{208}$Pb [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $N/Z$: $^{16}$O (1,00), $^{56}$Fe (1,15), $^{120}$Sn (1,40), $^{208}$Pb (1,54). Latihan: mengapa tidak ada inti stabil dengan $Z>83$?; jawaban: energi tolak Coulomb dan peluruhan alpha mendominasi.</p>
  <h4>Batas Cakupan</h4><p>Menjembatani ke lembah kestabilan beta Bab 7 Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Kunci memahami kurva $N$ vs $Z$ Menghubungkan uraian pada Bab 4 (Suku Coulomb ($-a_c Z(Z-1)/A^{1/3}$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $N=Z$ selalu paling stabil untuk semua massa.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Suku Asimetri ($-a_a (A-2Z)^2/A$)</h2></summary>
<p><strong>Catatan:</strong> Efek kuantum prinsip larangan Pauli yang menghukum ketidakseimbangan $N$ dan $Z$.</p>
  <details>
  <summary><h3>A. Asal Prinsip Larangan Pauli pada Gas Fermi Dua Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan kuadrat $(N-Z)^2/A$ dari pengisian tingkat Fermi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memindahkan $\Delta=(N-Z)/2$ proton ke keadaan neutron berenergi lebih tinggi menambah energi kinetik $\propto \Delta^2/A$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan ketergantungan kuadrat $(N-Z)^2/A$ dari pengisian tingkat Fermi. (2) Besaran dan notasi inti: $N-Z=A-2Z$; $B_a=-a_a\frac{(A-2Z)^2}{A}$ (3) Prosedur kerja dan verifikasi pada [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N-Z=A-2Z$; $B_a=-a_a\frac{(A-2Z)^2}{A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan ekspresi energi kinetik selisih dua gas Fermi pada $A$ tetap [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{208}$Pb ($A=208, Z=82, N-Z=44$) dan $a_a=23$ MeV: $B_a=-23\times 1936/208=-214,1$ MeV. Latihan: berapa $B_a$ untuk inti simetris $^{40}$Ca ($N=Z=20$)?; jawaban: $0$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Termasuk kontribusi kinetik dan potensial isospin Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi 4 suku makroskopik utama Menghubungkan uraian pada Bab 5 (Suku Asimetri ($-a_a (A-2Z)^2/A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku asimetri berasal dari gaya gravitasi atau elektrostatik.</p>
  </details>
  <details>
  <summary><h3>B. Kontribusi Kinetik vs Potensial dalam $a_a\approx 23$ MeV</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen gas Fermi ideal (~12 MeV) dan interaksi isospin (~11 MeV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gas Fermi murni hanya menjelaskan sekitar separuh $a_a$; separuhnya berasal dari gaya nuklir bergantung isospin [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Memisahkan komponen gas Fermi ideal (~12 MeV) dan interaksi isospin (~11 MeV). (2) Besaran dan notasi inti: $a_a = a_a^{kin}+a_a^{pot}$ (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$a_a = a_a^{kin}+a_a^{pot}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $a_a^{kin}=E_F/3$ untuk $E_F=36$ MeV [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai $a_a^{kin}=36/3=12,0$ MeV; sisanya $\approx 11$ MeV dari interaksi kuat yang lebih menyukai pasangan $np$ dibanding $nn$/$pp$. Latihan: mengapa pasangan $np$ lebih terikat daripada $pp$ atau $nn$?; jawaban: kanal triplet spin-isospin ($S=1, T=0$) terbuka pada $np$.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan semi-kuantitatif Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan pemahaman fisika nuklir Menghubungkan uraian pada Bab 5 (Suku Asimetri ($-a_a (A-2Z)^2/A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan gas Fermi bebas saja sudah memberi $a_a=23$ MeV.</p>
  </details>
  <details>
  <summary><h3>C. Suku Asimetri Permukaan pada Model Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perbaikan ketergantungan massa pada energi simetri efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada inti menengah/ringan, permukaan mengurangi energi simetri efektif menjadi $a_a(A)=a_a^V - a_a^S A^{-1/3}$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Memperkenalkan perbaikan ketergantungan massa pada energi simetri efektif. (2) Besaran dan notasi inti: Perbandingan $S(A)$ efektif inti kecil vs curah (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan $S(A)$ efektif inti kecil vs curah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren nilai energi simetri efektif dari $A=16$ hingga $A=208$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $a_a^V=32$ MeV dan $a_a^S=48$ MeV, pada $^{208}$Pb ($A^{-1/3}=0,169$) didapat $S=32-8,1=23,9$ MeV. Latihan: berapa $S$ pada $^{27}$Al ($A^{-1/3}=0,333$)?; jawaban: $16,0$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan model tetesan diperluas (liquid drop extended) Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Membantu interpretasi kulit neutron (neutron skin) Menghubungkan uraian pada Bab 5 (Suku Asimetri ($-a_a (A-2Z)^2/A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan suku simetri volume vs permukaan pada inti kaya neutron.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Energi Parabola Isobarik ($A$ Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana suku Coulomb dan asimetri membentuk parabola massa $M(Z)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk $A$ tetap, $M(Z)$ berbentuk fungsi kuadratik terhadap $Z$ dengan minimum di $Z_{min}$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Melihat bagaimana suku Coulomb dan asimetri membentuk parabola massa $M(Z)$. (2) Besaran dan notasi inti: $Z_{min}\approx \frac{A}{2+0,0156 A^{2/3}}$ (dengan $a_c=0,72, a_a=23$) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{min}\approx \frac{A}{2+0,0156 A^{2/3}}$ (dengan $a_c=0,72, a_a=23$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $Z_{min}$ untuk isobar $A=101$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai $101/(2+0,0156\times 21,7)=101/2,338=43,2$ (isotop stabil terdekat $^{101}$Ru, $Z=44$). Latihan: hitung $Z_{min}$ untuk $A=125$; jawaban: $\approx 52,3$ ($^{125}$Te, $Z=52$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan parabola lengkap ada di Bab 7 Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke lembah kestabilan beta Menghubungkan uraian pada Bab 5 (Suku Asimetri ($-a_a (A-2Z)^2/A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih $A/2$ untuk inti berat.</p>
  </details>
  <details>
  <summary><h3>E. Drip Line Proton dan Neutron dari Suku Asimetri</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan batas maksimum neutron/proton sebelum energi pemisahan menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Di luar batas tertentu, suku asimetri membuat penambahan satu neutron lagi justru tak terikat ($S_n<0$) [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Memperkirakan batas maksimum neutron/proton sebelum energi pemisahan menjadi nol. (2) Besaran dan notasi inti: Syarat neutron drip line: $S_n(Z,N)=0$ (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat neutron drip line: $S_n(Z,N)=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung posisi kasar batas neutron pada $Z=20$ menggunakan SEMF sederhana [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Semakin jauh $N$ dari $Z$, turunan $\partial B_a/\partial N$ makin negatif hingga mengalahkan $a_v$; SEMF memprediksi drip line kasar namun mengabaikan koreksi shell. Latihan: mengapa eksperimen masih memetakan drip line untuk $Z>10$?; jawaban: inti sangat kaya neutron berumur sangat singkat dan memiliki efek kulit/shell kuat.</p>
  <h4>Batas Cakupan</h4><p>Estimasi makroskopik kasar Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup blok 4 suku utama sebelum pairing Menghubungkan uraian pada Bab 5 (Suku Asimetri ($-a_a (A-2Z)^2/A$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SEMF eksak menentukan batas drip line.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Suku Pasangan ($\delta(A,Z)$)</h2></summary>
<p><strong>Catatan:</strong> Efek korelasi spin-pasangan nukleon yang memisahkan massa inti genap-genap, ganjil-$A$, dan ganjil-ganjil.</p>
  <details>
  <summary><h3>A. Klasifikasi Empat Paritas Inti ($Z, N$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan nilai $\delta$ positif, nol, dan negatif berdasarkan kegenapan proton/neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Inti genap-genap ($+\delta$) paling terikat, ganjil-$A$ ($0$), dan ganjil-ganjil ($-\delta$) paling tak stabil [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Membedakan nilai $\delta$ positif, nol, dan negatif berdasarkan kegenapan proton/neutron. (2) Besaran dan notasi inti: $\delta=+a_p A^{-3/4}$ (ee), $0$ (ganjil-$A$), $-a_p A^{-3/4}$ (oo); $a_p\approx 34$ MeV (atau $11,2\,A^{-1/2}$ MeV) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta=+a_p A^{-3/4}$ (ee), $0$ (ganjil-$A$), $-a_p A^{-3/4}$ (oo); $a_p\approx 34$ MeV (atau $11,2\,A^{-1/2}$ MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $|\delta|$ untuk $^{56}$Fe (ee), $^{57}$Fe (eo), dan $^{58}$Co (oo) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $a_p A^{-3/4}$ ($a_p=34$ MeV), pada $A=56$: $56^{-0,75}=0,0489$, sehingga $\delta=+1,66$ MeV. Latihan: berapa $\delta$ untuk $^{238}$U (ee) dengan rumus sama?; jawaban: $+0,56$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Dua konvensi pangkat ($A^{-1/2}$ vs $A^{-3/4}$) sama-sama umum.</p>
  <h4>Keterkaitan</h4><p>Penting untuk parabola isobar ganda Bab 7 Menghubungkan uraian pada Bab 6 (Suku Pasangan ($\delta(A,Z)$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda minus pada inti ganjil-ganjil.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Empiris Kelimpahan Inti Stabil</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suku pasangan dengan fakta hanya ada 4 inti ganjil-ganjil ringan yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dari ~250+ nuklida stabil, >150 adalah genap-genap, ~100 ganjil-$A$, dan hanya 4 ganjil-ganjil ($^2$H, $^6$Li, $^{10}$B, $^{14}$N) [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghubungkan suku pasangan dengan fakta hanya ada 4 inti ganjil-ganjil ringan yang stabil. (2) Besaran dan notasi inti: Celah pasangan (pairing gap) $\Delta\approx 12/\sqrt{A}$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Celah pasangan (pairing gap) $\Delta\approx 12/\sqrt{A}$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan mengapa $^{238}$U dan $^{232}$Th stabil terhadap beta sedangkan $^{239}$Np cepat meluruh [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=100$, celah energi $2\delta\approx 2,4$ MeV memisahkan parabola ganjil-ganjil di atas parabola genap-genap. Latihan: mengapa inti ganjil-ganjil berat selalu mengalami peluruhan beta?; jawaban: dapat meluruh turun ke dua sisi menuju tetangga genap-genap yang lebih rendah energinya.</p>
  <h4>Batas Cakupan</h4><p>Fokus empiris SEMF Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Mendasari dua parabola isobar genap Bab 7 Menghubungkan uraian pada Bab 6 (Suku Pasangan ($\delta(A,Z)$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira $^{14}$N tidak stabil karena ganjil-ganjil.</p>
  </details>
  <details>
  <summary><h3>C. Efek Ganjil-Genap pada Energi Pemisahan Neutron ($S_n$)</h3></summary>
  <p><strong>Catatan:</strong> Melihat pola gigi gergaji $S_n(Z,N)$ sebagai bukti langsung energi pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi untuk melepas neutron terakhir dari inti $N$ genap selalu lebih tinggi sekitar $2\delta$ daripada $N$ ganjil [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Melihat pola gigi gergaji $S_n(Z,N)$ sebagai bukti langsung energi pasangan. (2) Besaran dan notasi inti: $S_n(Z,N)=B(Z,N)-B(Z,N-1)$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$S_n(Z,N)=B(Z,N)-B(Z,N-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pola gigi gergaji $S_n$ berurutan pada seri isotop timah $^{118}$Sn–$^{120}$Sn [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada seri timah, $S_n(^{118}\text{Sn}, N=68)=9,33$ MeV (genap), $S_n(^{119}\text{Sn}, N=69)=6,48$ MeV (ganjil), dan $S_n(^{120}\text{Sn}, N=70)=9,10$ MeV (genap) — lompatan sekitar $2\delta\approx 2,6$ MeV! Latihan: mengapa $S_n$ inti $N$ genap selalu lebih tinggi daripada $N$ ganjil tetangganya?; jawaban: memisahkan neutron dari pasangan $J=0$ memerlukan tambahan energi pasangan $2\delta$.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar yang menghubungkan SEMF ke fisi Bab 12.</p>
  <h4>Keterkaitan</h4><p>Aplikasi paling ikonik suku pairing Menghubungkan uraian pada Bab 6 (Suku Pasangan ($\delta(A,Z)$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Melupakan alasan fisis perbedaan $^{235}$U vs $^{238}$U.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Alternatif $A^{-1/2}$ vs $A^{-3/4}$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan prediksi kedua bentuk empiris pairing pada $A=20$ dan $A=200$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Krane memakai $34\,A^{-3/4}$ MeV, sedangkan banyak teks lain memakai $11,2\text{--}12\,A^{-1/2}$ MeV [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Membandingkan prediksi kedua bentuk empiris pairing pada $A=20$ dan $A=200$. (2) Besaran dan notasi inti: $\delta_1=34 A^{-3/4}$; $\delta_2=12 A^{-1/2}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta_1=34 A^{-3/4}$; $\delta_2=12 A^{-1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil keduanya pada $A=16$ dan $A=200$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=16$: $\delta_1=4,25$ MeV vs $\delta_2=3,00$ MeV. Pada $A=200$: $\delta_1=0,64$ MeV vs $\delta_2=0,85$ MeV. Latihan: mana yang memberi energi pasangan lebih besar untuk inti berat?; jawaban: $12\,A^{-1/2}$.</p>
  <h4>Batas Cakupan</h4><p>Klarifikasi notasi buku teks Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menghindari kebingungan saat mencocokkan pustaka Menghubungkan uraian pada Bab 6 (Suku Pasangan ($\delta(A,Z)$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan koefisien $34$ dengan pangkat $-1/2$.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Suku Pasangan Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa $\delta$ murni empiris dan memerlukan pasangan kuantum BCS di teori lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Model tetes cair tidak menurunkan celah pasangan dari mekanika klasik; ini jembatan menuju korelasi kuantum [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menyadari bahwa $\delta$ murni empiris dan memerlukan pasangan kuantum BCS di teori lanjut. (2) Besaran dan notasi inti: Skala celah $\Delta\approx 1,1$ MeV di timah ($A\approx 120$) (3) Prosedur kerja dan verifikasi pada [S1], [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala celah $\Delta\approx 1,1$ MeV di timah ($A\approx 120$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kapan celah pasangan eksperimen melenceng di sekitar bilangan magic [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{208}$Pb (double magic), energi pemisahan melompat jauh melampaui prediksi SEMF + pairing. Latihan: ke buku mana penjelasan tingkat tunggal dan bilangan magic diserahkan?; jawaban: Buku 43 (Model Shell).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas cakupan terhadap Buku 43 Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penutup 5 suku SEMF Menghubungkan uraian pada Bab 6 (Suku Pasangan ($\delta(A,Z)$)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira tetes air klasik dapat menjelaskan pairing spin.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Lembah Kestabilan Beta dan Parabola Isobar</h2></summary>
<p><strong>Catatan:</strong> Memprediksi jenis peluruhan $\beta^-$, $\beta^+$, EC, dan isotop stabil untuk setiap $A$.</p>
  <details>
  <summary><h3>A. Parabola Massa untuk Isobar $A$ Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan satu parabola tunggal dengan tepat satu inti stabil per massa ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Karena $\delta=0$, massa $M(Z)=\alpha+\beta Z+\gamma Z^2$ membentuk satu parabola dengan satu minimum [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan satu parabola tunggal dengan tepat satu inti stabil per massa ganjil. (2) Besaran dan notasi inti: $Q_{\beta^-}=[M(Z)-M(Z+1)]c^2$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\beta^-}=[M(Z)-M(Z+1)]c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan inti stabil tunggal untuk $A=101$ dari persamaan parabola [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan minimum $Z_{min}=43,2$, $^{101}$Mo ($Z=42$) dan $^{101}$Tc ($Z=43$) meluruh $\beta^-$ menuju $^{101}$Tc ($Z=43$, jarak $|43-43,2|=0,2$ dari minimum SEMF sederhana), sementara eksperimen menunjukkan $^{101}$Ru ($Z=44$) stabil akibat koreksi shell. Latihan: mengapa eksperimen kadang berbeda $\pm 1$ satuan $Z$?; jawaban: efek shell mikroskopik.</p>
  <h4>Batas Cakupan</h4><p>Analisis isobar murni dari SEMF Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4 dan 5 Menghubungkan uraian pada Bab 7 (Lembah Kestabilan Beta dan Parabola Isobar) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap isobar ganjil punya dua inti stabil.</p>
  </details>
  <details>
  <summary><h3>B. Parabola Ganda untuk Isobar $A$ Genap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keberadaan 2 hingga 3 isobar stabil pada massa genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Suku $\pm\delta$ memisahkan parabola genap-genap di bawah parabola ganjil-ganjil sebesar $2\delta$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan keberadaan 2 hingga 3 isobar stabil pada massa genap. (2) Besaran dan notasi inti: Jarak vertikal dua parabola: $2\delta=2a_p A^{-3/4}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak vertikal dua parabola: $2\delta=2a_p A^{-3/4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri rantai peluruhan pada $A=124$ atau $A=64$ ($^{64}$Cu bisa $\beta^-$ ke $^{64}$Zn maupun $\beta^+$/EC ke $^{64}$Ni) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=64$ ($Z_{min}\approx 28,6$), $^{64}$Cu ($Z=29$, oo) duduk di parabola atas di antara dua inti genap-genap stabil $^{64}$Ni ($Z=28$) dan $^{64}$Zn ($Z=30$). Latihan: jenis peluruhan apa yang mungkin bagi $^{64}$Cu?; jawaban: $\beta^-$, $\beta^+$, dan penangkapan elektron (EC).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan aturan isobar Mattauch Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Aplikasi ikonik suku pairing Bab 6 Menghubungkan uraian pada Bab 7 (Lembah Kestabilan Beta dan Parabola Isobar) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemisahan dua parabola pada massa genap.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Energi $Q$-Value untuk $\beta^-$, $\beta^+$, dan EC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ambang massa atom untuk setiap kanal peluruhan beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk $\beta^-$ dan EC syaratnya $M(Z)>M(Z\pm 1)$; untuk $\beta^+$ diperlukan selisih massa $>2m_e c^2=1,022$ MeV [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung ambang massa atom untuk setiap kanal peluruhan beta. (2) Besaran dan notasi inti: $Q_{\beta^+}=[M(Z)-M(Z-1)-2m_e]c^2$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\beta^+}=[M(Z)-M(Z-1)-2m_e]c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah inti dengan selisih massa 0,8 MeV dapat meluruh $\beta^+$ atau hanya EC [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $[M(Z)-M(Z-1)]c^2=0,8$ MeV, maka $Q_{EC}=+0,8$ MeV (diizinkan) sedangkan $Q_{\beta^+}=0,8-1,022=-0,222$ MeV (terlarang!). Latihan: berapa ambang minimum agar $\beta^+$ mungkin terjadi?; jawaban: $>1,022$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk spektrum energi beta Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Kriteria penentu kanal di subbab A dan B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $2m_e c^2$ saat memakai massa atom netral untuk $\beta^+$.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Inti Cermin (Mirror Nuclei) dan Penentuan $r_0$</h3></summary>
  <p><strong>Catatan:</strong> Menentukan $r_0$ langsung dari selisih massa dua inti cermin ($Z_1=N_2, N_1=Z_2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada pasangan inti cermin, suku volume, permukaan, asimetri, dan pairing identik sehingga selisih energi murni berasal dari suku Coulomb [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menentukan $r_0$ langsung dari selisih massa dua inti cermin ($Z_1=N_2, N_1=Z_2$). (2) Besaran dan notasi inti: $\Delta B_c=\frac{3}{5}\frac{e^2}{4\pi\varepsilon_0 r_0}\frac{A}{A^{1/3}}$ (memakai $Z^2-(Z-1)^2=2Z-1=A$) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta B_c=\frac{3}{5}\frac{e^2}{4\pi\varepsilon_0 r_0}\frac{A}{A^{1/3}}$ (memakai $Z^2-(Z-1)^2=2Z-1=A$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $r_0$ dari selisih energi Coulomb $^{15}$O-$^{15}$N ($\Delta E=3,54$ MeV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\Delta E=\frac{0,864}{r_0}\frac{15}{15^{1/3}}=\frac{5,256}{r_0}$ MeV, $r_0=5,256/3,54=1,48$ fm (koreksi pertukaran memberi $\sim 1,25$ fm). Latihan: mengapa inti cermin menguji simetri muatan gaya kuat?; jawaban: jika gaya kuat sama bagi $pp$ dan $nn$, selisih massa murni Coulomb + $(m_n-m_H)$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi klasik tanpa koreksi Thomas-Ehrman Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Pengukuran eksperimental independen $a_c$ Menghubungkan uraian pada Bab 7 (Lembah Kestabilan Beta dan Parabola Isobar) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan selisih massa neutron-proton ($0,782$ MeV).</p>
  </details>
  <details>
  <summary><h3>E. Peta Nuklida (Chart of Nuclides) dari Sudut Pandang SEMF</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan seluruh pita kestabilan dari hidrogen hingga uranium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SEMF berhasil memetakan kemiringan lembah kestabilan $N/Z$ dari 1 hingga 1,54 secara halus tanpa parameter per-isotop [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memvisualisasikan seluruh pita kestabilan dari hidrogen hingga uranium. (2) Besaran dan notasi inti: Garis $N=Z$ vs garis stabilitas aktual (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis $N=Z$ vs garis stabilitas aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi wilayah di mana inti meluruh $\beta^-$ (atas lembah) vs $\beta^+$/EC (bawah lembah) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=40$, $^{40}$K ($Z=19, oo$) meluruh baik ke $^{40}$Ca ($Z=20$) maupun $^{40}$Ar ($Z=18$). Latihan: di sisi mana garis $N=Z$ letak isotop pemancar $\beta^-$ berat?; jawaban: sisi kaya neutron ($N>Z$, jauh di atas garis $N=Z$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar kualitatif-kuantitatif peta nuklida Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 7 Menghubungkan uraian pada Bab 7 (Lembah Kestabilan Beta dan Parabola Isobar) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh nuklida stabil terletak tepat di garis $N=Z$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF</h2></summary>
<p><strong>Catatan:</strong> Menghitung $S_n, S_p, Q_\alpha$ dan memetakan selisih eksperimen vs model tetes cair.</p>
  <details>
  <summary><h3>A. Energi Pemisahan Neutron ($S_n$) dan Proton ($S_p$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $S_n$ dan $S_p$ langsung dari tabel massa maupun SEMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$S_n=[M(Z,N-1)+m_n-M(Z,N)]c^2$; $S_p=[M(Z-1,N)+m_H-M(Z,N)]c^2$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan rumus $S_n$ dan $S_p$ langsung dari tabel massa maupun SEMF. (2) Besaran dan notasi inti: Batas stabilitas terhadap emisi spontan: $S_n>0, S_p>0$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas stabilitas terhadap emisi spontan: $S_n>0, S_p>0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $S_n$ rata-rata untuk inti menengah ($B/A\approx 8$ MeV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Karena kurva $B/A$ hampir datar di $A=50\text{--}150$, melepas 1 neutron umumnya butuh $\approx 8$ MeV. Latihan: mengapa $S_p$ cenderung sedikit lebih kecil daripada $S_n$ pada inti berat?; jawaban: tolak Coulomb membantu proton lepas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas emisi proton terunda Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi deviasi shell di subbab D Menghubungkan uraian pada Bab 8 (Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $S_n$ dengan $B/A$ tanpa melihat perubahan suku lain.</p>
  </details>
  <details>
  <summary><h3>B. Energi Peluruhan Alpha ($Q_\alpha$) dari SEMF</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi kapan inti berat menjadi tidak stabil terhadap emisi $^4$He.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$Q_\alpha=B(^4\text{He})+B(Z-2,A-4)-B(Z,A)$ bernilai positif untuk hampir semua $A>150$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memprediksi kapan inti berat menjadi tidak stabil terhadap emisi $^4$He. (2) Besaran dan notasi inti: $B(^4\text{He})=28,296$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B(^4\text{He})=28,296$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren $Q_\alpha$ terhadap $A$ memakai penurunan gradien $B/A$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{238}$U ($A=238$), $Q_\alpha\approx 4,27$ MeV (ditembus lewat tunneling penghalang Coulomb). Latihan: mengapa $^{208}$Pb tidak meluruh alpha meski SEMF memprediksi $Q_\alpha>0$?; jawaban: energi ikat ekstra bilangan magic membuatnya jauh lebih stabil dari prediksi tetes cair.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan energetika saja, bukan laju tunneling Gamow Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan titik awal ketidakakuratan SEMF di $Z>82$ Menghubungkan uraian pada Bab 8 (Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira $Q_\alpha>0$ berarti inti langsung meledak seketika.</p>
  </details>
  <details>
  <summary><h3>C. Uji Numerik Akurasi Global SEMF</h3></summary>
  <p><strong>Catatan:</strong> Mengukur simpangan akar kuadrat rata-rata (RMS error) SEMF terhadap ~2000 massa terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SEMF 5-parameter klasik mencapai deviasi massa RMS sekitar $2\text{--}3$ MeV di seluruh peta nuklida [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Mengukur simpangan akar kuadrat rata-rata (RMS error) SEMF terhadap ~2000 massa terukur. (2) Besaran dan notasi inti: $\sigma_{RMS}=\sqrt{\frac{1}{N}\sum (M_{exp}-M_{SEMF})^2}$ (3) Prosedur kerja dan verifikasi pada [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{RMS}=\sqrt{\frac{1}{N}\sum (M_{exp}-M_{SEMF})^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan akurasi relatif $\sigma_{RMS}/B_{total}$ untuk $^{208}$Pb [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{208}$Pb ($B_{total}=1636$ MeV), deviasi ~12 MeV hanya merupakan galat relatif $0,73\%$, namun sangat berarti untuk energi reaksi! Latihan: mengapa galat 3 MeV tetap terlalu besar untuk memprediksi $Q$-value reaksi presisi?; jawaban: $Q$-value sendiri umumnya berorde beberapa MeV.</p>
  <h4>Batas Cakupan</h4><p>Tolok ukur kritis model makroskopik Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Memotivasi koreksi mikroskopik Buku 43 Menghubungkan uraian pada Bab 8 (Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SEMF sudah akurat hingga skala keV.</p>
  </details>
  <details>
  <summary><h3>D. Peta Residu $B_{exp} - B_{SEMF}$ dan Puncak Magic</h3></summary>
  <p><strong>Catatan:</strong> Menemukan jejak kuat bilangan magic 2, 8, 20, 28, 50, 82, 126 dari residu SEMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Plot selisih energi ikat eksperimen dikurangi SEMF menunjukkan puncak tajam positif (+10–12 MeV) tepat di $Z$ atau $N$ tertentu [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menemukan jejak kuat bilangan magic 2, 8, 20, 28, 50, 82, 126 dari residu SEMF. (2) Besaran dan notasi inti: $\Delta B_{res}=B_{exp}-B_{SEMF}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta B_{res}=B_{exp}-B_{SEMF}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi lokasi residu maksimum di sekitar $^{208}$Pb ($Z=82, N=126$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{208}$Pb, $B_{exp}\approx 1636,4$ MeV sedangkan prediksi SEMF halus $\approx 1624$ MeV, memberi koreksi positif sekitar $+12$ MeV. Latihan: mengapa inti di antara bilangan magic justru tampak sedikit terdeformasi dan berbeda dari bola SEMF?; jawaban: interaksi nukleon valensi memicu deformasi kolektif (Buku 44).</p>
  <h4>Batas Cakupan</h4><p>Hanya menunjukkan bukti residu; teori shell ada di Buku 43.</p>
  <h4>Keterkaitan</h4><p>Jembatan utama menuju Buku 43 dan 44 Menghubungkan uraian pada Bab 8 (Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyebut puncak residu sebagai kesalahan pengukuran massa.</p>
  </details>
  <details>
  <summary><h3>E. Batas Wilayah Keberlakuan Model Tetes Cair</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kapan SEMF unggul dan kapan model mikroskopik wajib diambil alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SEMF unggul untuk tren makroskopik global ($A>20$), energetika reaksi kasar, dan penghalang fisi, namun gagal pada spektrum tingkat eksitasi, spin/paritas, dan puncak magic [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Merangkum kapan SEMF unggul dan kapan model mikroskopik wajib diambil alih. (2) Besaran dan notasi inti: Tabel perbandingan cakupan: SEMF vs koreksi shell (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan cakupan: SEMF vs koreksi shell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih model yang tepat untuk tiga soal: estimasi energi fisi, penentuan spin $^{17}$O, dan posisi pita rotasi $^{154}$Sm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Energi fisi $\to$ SEMF; spin $^{17}$O $\to$ Model Shell (Buku 43); pita rotasi $^{154}$Sm $\to$ Model Kolektif (Buku 44). Latihan: mengapa SEMF tetap diajarkan di awal setiap mata kuliah fisika nuklir?; jawaban: karena memberi intuisi fisis dan prediksi 99% energi ikat hanya dengan 5 angka.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan batas antar-buku seri Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penutup blok analisis SEMF statis Menghubungkan uraian pada Bab 8 (Energi Pemisahan Nukleon dan Evaluasi Akurasi SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Memakai SEMF untuk memprediksi spin dan paritas keadaan dasar inti.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Pengukuran Massa Presisi dan Evaluasi Tabel AME</h2></summary>
<p><strong>Catatan:</strong> Bagaimana data massa eksperimen untuk mengkalibrasi lima konstanta SEMF diperoleh.</p>
  <details>
  <summary><h3>A. Spektrometer Massa Sektor Magnetik dan Waktu Terbang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip dasar pemisahan ion berdasarkan rasio massa-terhadap-muatan ($m/q$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ion bergerak dalam medan magnet homogen dengan jari-jari $\rho=mv/(qB)$ sehingga massa diukur relatif terhadap standar $^{12}$C [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan prinsip dasar pemisahan ion berdasarkan rasio massa-terhadap-muatan ($m/q$). (2) Besaran dan notasi inti: $1\text{ u}\equiv \frac{1}{12}M(^{12}\text{C})$; $\rho$: jari-jari lintasan (m) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ u}\equiv \frac{1}{12}M(^{12}\text{C})$; $\rho$: jari-jari lintasan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio $m/q$ untuk memisahkan isobar $^{14}$N$^+$ vs $^{14}$C$^+$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih massa isobar $A=14$ hanya $\Delta m=0,000168$ u ($\sim 156$ keV), sehingga dibutuhkan resolusi massa $m/\Delta m\ge 10^5$. Latihan: berapa energi ikat perbedaan kedua atom tersebut?; jawaban: $0,156$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika pengukuran massa Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Sumber data empiris bagi kalibrasi Bab 1–6 Menghubungkan uraian pada Bab 9 (Pengukuran Massa Presisi dan Evaluasi Tabel AME) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua spektrometer massa sanggup memisahkan isobar tanpa resolusi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perangkap Ion Penning (Penning Trap Mass Spectrometry)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana frekuensi siklotron $\omega_c=qB/m$ memberikan presisi massa sub-keV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur frekuensi gerak ion tunggal dalam perangkap magnetik-elektrostatik mencapai ketelitian relatif $\Delta m/m\sim 10^{-8}\text{--}10^{-9}$ [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Memahami bagaimana frekuensi siklotron $\omega_c=qB/m$ memberikan presisi massa sub-keV. (2) Besaran dan notasi inti: $\omega_c=qB/m$; $B$: medan magnet homogen superkonduktor (T) (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_c=qB/m$; $B$: medan magnet homogen superkonduktor (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi siklotron proton dalam medan 7 T [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $q/m=9,579\times 10^7$ C/kg dan $B=7$ T, $f_c=\frac{qB}{2\pi m}=106,7$ MHz. Latihan: berapa $f_c$ untuk ion $^{12}$C$^+$ di medan sama?; jawaban: $\approx 8,9$ MHz.</p>
  <h4>Batas Cakupan</h4><p>Pengantar metode eksperimental modern Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pemetaan residu shell sub-keV Menghubungkan uraian pada Bab 9 (Pengukuran Massa Presisi dan Evaluasi Tabel AME) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek fluktuasi medan magnet terhadap akurasi $\omega_c$.</p>
  </details>
  <details>
  <summary><h3>C. Atomic Mass Evaluation (AME) dan Konsistensi Jaringan Data</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ratusan reaksi dan pengukuran massa digabung secara statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>AME menerapkan least-squares adjustment global atas massa langsung, $Q$-value reaksi, dan energi peluruhan beta/alpha [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan bagaimana ratusan reaksi dan pengukuran massa digabung secara statistik. (2) Besaran dan notasi inti: Kelebihan massa (mass excess): $\Delta=[M(Z,A)-A]c^2$ (3) Prosedur kerja dan verifikasi pada [S1], [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan massa (mass excess): $\Delta=[M(Z,A)-A]c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan massa $^{56}$Fe ($55,934937$ u) ke mass excess dalam MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih $-0,065063\text{ u}\times 931,494=-60,606$ MeV. Latihan: berapa mass excess standar $^{12}$C menurut definisi?; jawaban: tepat $0$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi tabel data publik Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama verifikasi SEMF Menghubungkan uraian pada Bab 9 (Pengukuran Massa Presisi dan Evaluasi Tabel AME) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan mass excess $\Delta$ dengan energi ikat total $B$.</p>
  </details>
  <details>
  <summary><h3>D. Pemetaan Massa Isotop Eksotik di Jalur r-Process</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran pengukuran massa inti kaya neutron berumur milidetik bagi astrofisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ketidakpastian massa $<100$ keV menentukan jalur sintesis unsur berat (emas, platinum, uranium) saat penggabungan bintang neutron [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan peran pengukuran massa inti kaya neutron berumur milidetik bagi astrofisika. (2) Besaran dan notasi inti: Waktu paruh eksotik: $T_{1/2}\sim 1\text{--}100$ ms (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu paruh eksotik: $T_{1/2}\sim 1\text{--}100$ ms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan presisi massa r-process vs kesalahan SEMF klasik ($\sim 2,5$ MeV) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Galat 2,5 MeV mengubah laju penangkapan neutron berlipat ganda sehingga SEMF murni harus dilengkapi eksperimen dan koreksi shell. Latihan: mengapa eksperimen di fasilitas RIB (Radioactive Ion Beam) mahal dan sulit?; jawaban: inti sangat jauh dari lembah stabilitas cepat meluruh.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan aplikasi riset modern Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Memperjelas relevansi ilmiah SEMF Menghubungkan uraian pada Bab 9 (Pengukuran Massa Presisi dan Evaluasi Tabel AME) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh massa inti di alam sudah terukur presisi.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang SEMF terhadap Data AME Terbaru</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa set parameter klasik tetap menangkap 99% massa inti stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Plot $B_{AME}-B_{SEMF}$ mengisolasi dengan jelas efek kulit kuantum (Buku 43) di atas tren makroskopik mulus [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memverifikasi bahwa set parameter klasik tetap menangkap 99% massa inti stabil. (2) Besaran dan notasi inti: Metrik: galat maksimum, bias rerata, dan $\sigma_{RMS}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik: galat maksimum, bias rerata, dan $\sigma_{RMS}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persen galat relatif $^{16}$O ($B_{exp}=127,6$ MeV, $B_{SEMF}\approx 125$ MeV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Galat relatif $(127,6-125)/127,6=2,0\%$, jauh lebih besar dibanding pada $^{208}$Pb ($0,7\%$). Latihan: mengapa galat relatif SEMF membesar pada inti ringan?; jawaban: efek kulit dan struktur klaster alpha mendominasi.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik sederhana Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup blok eksperimen dan data Menghubungkan uraian pada Bab 9 (Pengukuran Massa Presisi dan Evaluasi Tabel AME) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menghakimi kualitas data eksperimen hanya karena menyimpang dari SEMF.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Komputasi Numerik dan Studi Kasus Massa SEMF</h2></summary>
<p><strong>Catatan:</strong> Menghitung tabel massa, kurva $B/A$, dan $Q$-value lengkap secara terstruktur.</p>
  <details>
  <summary><h3>A. Protokol Perhitungan Massa Atom dan $B(Z,A)$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah terstandar agar terhindar dari kesalahan konversi satuan u vs MeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan $M(Z,A)=Z m_H + N m_n - B(Z,A)/c^2$ dengan 6 digit signifikan [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menyusun langkah terstandar agar terhindar dari kesalahan konversi satuan u vs MeV. (2) Besaran dan notasi inti: $m_H=1,007825$ u; $m_n=1,008665$ u (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$m_H=1,007825$ u; $m_n=1,008665$ u.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cek penuh pada $^{56}$Fe ($Z=26, N=30$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil $B\approx 492,3$ MeV ($0,5285$ u) memberi $M(^{56}\text{Fe})\approx 55,9349$ u (eksperimen $55,934937$ u). Latihan: hitung $B/A$ dari nilai $B=492,3$ MeV; jawaban: $8,79$ MeV/nukleon.</p>
  <h4>Batas Cakupan</h4><p>Latihan perhitungan tangan/skrip Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1–6 Menghubungkan uraian pada Bab 10 (Komputasi Numerik dan Studi Kasus Massa SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $A^{1/3}$ hanya satu desimal hingga galat belasan MeV.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus Seri Isotop Timah ($Z=50$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis variasi $B/A$ dan $S_n$ sepanjang rantai isotop $A=112\text{--}124$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada $Z$ tetap, suku Coulomb hampir datar ($\propto A^{-1/3}$) sehingga lengkungan didominasi suku asimetri dan pairing [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menganalisis variasi $B/A$ dan $S_n$ sepanjang rantai isotop $A=112\text{--}124$. (2) Besaran dan notasi inti: 10 isotop stabil timah adalah yang terbanyak di alam (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>10 isotop stabil timah adalah yang terbanyak di alam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $S_n$ genap vs ganjil di rantai $^{116}$Sn hingga $^{120}$Sn [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{118}$Sn (ee) $\to$ $^{119}$Sn (eo) $\to$ $^{120}$Sn (ee), $S_n$ melompat dari $\approx 6,5$ ke $9,1$ MeV akibat suku pairing. Latihan: mengapa timah memiliki begitu banyak isotop stabil?; jawaban: $Z=50$ memberikan tambahan kestabilan shell (dibahas di Buku 43).</p>
  <h4>Batas Cakupan</h4><p>Kaitan tanpa melampaui batas cakupan Buku 43 Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata rantai isotop Menghubungkan uraian pada Bab 10 (Komputasi Numerik dan Studi Kasus Massa SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua isotop satu unsur memiliki energi ikat per nukleon identik.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Energi Reaksi Nuklir ($Q$-Value) Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi $Q$-value reaksi tangkapan neutron dan (d,p) dengan SEMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$Q=[B_{produk}-B_{reaktan}]$, memudahkan estimasi energetika reaksi tanpa mencari tabel [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mengestimasi $Q$-value reaksi tangkapan neutron dan (d,p) dengan SEMF. (2) Besaran dan notasi inti: $Q>0$ eksotermik; $Q<0$ endotermik (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q>0$ eksotermik; $Q<0$ endotermik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi $Q$ reaksi fisi biner simetris $^{236}$U $\to$ 2 $^{118}$Pd [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{236}$U, $B\approx 1790$ MeV; dua $^{118}$Pd memiliki total $2\times 995\approx 1990$ MeV, sehingga $Q\approx +200$ MeV. Latihan: ke mana sebagian besar energi $200$ MeV itu mengalir?; jawaban: energi kinetik fragmen fisi (~168 MeV).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca energi Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Transisi ke fisi Bab 11–13 Menghubungkan uraian pada Bab 10 (Komputasi Numerik dan Studi Kasus Massa SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Terbalik mengurangkan reaktan dikurangi produk untuk energi ikat.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Parameter SEMF</h3></summary>
  <p><strong>Catatan:</strong> Melihat seberapa besar pergeseran prediksi $B$ saat salah satu konstanta diubah 1%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Suku terbesar ($a_v A$) memiliki sensitivitas absolut paling tinggi ($\pm 37$ MeV pada $^{238}$U) [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Melihat seberapa besar pergeseran prediksi $B$ saat salah satu konstanta diubah 1%. (2) Besaran dan notasi inti: $\partial B/\partial a_v = A$; $\partial B/\partial a_s = -A^{2/3}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\partial B/\partial a_v = A$; $\partial B/\partial a_s = -A^{2/3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sensitivitas $^{238}$U terhadap perubahan 1% masing-masing $a_v$ dan $a_c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Perubahan 1% $a_v$ ($0,155$ MeV) menggeser $B$ sebesar $36,9$ MeV; perubahan 1% $a_c$ menggeser $B$ sebesar $9,7$ MeV. Latihan: parameter mana paling sensitif terhadap $Z$?; jawaban: $a_c$ dan $a_a$.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas linier Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Praktik baik pemodelan fisika Menghubungkan uraian pada Bab 10 (Komputasi Numerik dan Studi Kasus Massa SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter tanpa menguji efek kompensasi.</p>
  </details>
  <details>
  <summary><h3>E. Pembangunan Skrip Python SEMF Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur kerja komputasi untuk memplot kurva $B/A$ dan lembah kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Masukan array $(Z, A)$, hitung lima suku vektorisasi, lalu bandingkan dengan tabel massa AME [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Merancang alur kerja komputasi untuk memplot kurva $B/A$ dan lembah kestabilan. (2) Besaran dan notasi inti: Fungsi: `B_semf(Z, A, params)` (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi: `B_semf(Z, A, params)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi keluaran kode pada $^4$He, $^{56}$Fe, $^{120}$Sn, dan $^{238}$U [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil kode untuk $^{208}$Pb harus mendekati $B/A\approx 7,8$ MeV dan $Z_{min}(208)\approx 82,2$. Latihan: apa uji unit paling dasar fungsi `B_semf`?; jawaban: memeriksa $B(1,1)=0$ dan simetri $(Z,N)$ saat $a_c=0$.</p>
  <h4>Batas Cakupan</h4><p>Konseptual algoritma, bukan pengembangan software penuh Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Keterampilan analisis data nuklir Menghubungkan uraian pada Bab 10 (Komputasi Numerik dan Studi Kasus Massa SEMF) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa menangani pembagian nol pada $A=0$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Ekspansi Permukaan dan Deformasi Tetes Cair</h2></summary>
<p><strong>Catatan:</strong> Deskripsi geometris inti tak bulat menggunakan harmonik bola $Y_{\lambda\mu}$.</p>
  <details>
  <summary><h3>A. Ekspansi Jari-Jari $R(\theta,\phi)$ dalam Harmonik Bola</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bentuk permukaan inti dengan koefisien deformasi multipol $\alpha_{\lambda\mu}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$R(\theta,\phi)=R_0\left(1+\sum_{\lambda,\mu}\alpha_{\lambda\mu}Y_{\lambda\mu}(\theta,\phi)\right)$ dengan syarat kekekalan volume [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menyatakan bentuk permukaan inti dengan koefisien deformasi multipol $\alpha_{\lambda\mu}$. (2) Besaran dan notasi inti: $\lambda=2$: kuadrupol; $\lambda=3$: oktupol; $\lambda=4$: heksadekapul (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda=2$: kuadrupol; $\lambda=3$: oktupol; $\lambda=4$: heksadekapul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan mengapa suku $\lambda=0$ dan $\lambda=1$ tidak menyatakan deformasi bentuk [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>$\lambda=0$ mengubah volume (kompresi), sedangkan $\lambda=1$ hanya menggeser pusat massa inti tanpa mengubah bentuk. Latihan: orde multipol terendah apa yang mendeskripsikan pemanjangan elipsoid?; jawaban: kuadrupol ($\lambda=2$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada deformasi aksial simetris ($\mu=0$) Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Bahasa matematis penghalang fisi Bab 12 Menghubungkan uraian pada Bab 11 (Ekspansi Permukaan dan Deformasi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\lambda=1$ sebagai deformasi peregangan inti.</p>
  </details>
  <details>
  <summary><h3>B. Deformasi Prolat, Oblat, dan Parameter $\beta_2$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bentuk cerutu (prolat, $\beta_2>0$) dan cakram/labu (oblat, $\beta_2<0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada deformasi aksial $\alpha_{20}=\beta_2$, sumbu panjang $a=R_0(1+\sqrt{\frac{5}{4\pi}}\beta_2)$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Membedakan bentuk cerutu (prolat, $\beta_2>0$) dan cakram/labu (oblat, $\beta_2<0$). (2) Besaran dan notasi inti: $\beta_2$: parameter deformasi kuadrupol (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta_2$: parameter deformasi kuadrupol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio sumbu panjang/pendek $a/b$ untuk $\beta_2=0,3$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\sqrt{5/(4\pi)}=0,631$, $a/R_0=1+0,189=1,189$ dan $b/R_0\approx 1-0,095=0,905$, sehingga rasio $a/b=1,31$. Latihan: apa bentuk inti bila $\beta_2=-0,3$?; jawaban: oblat ($a<b$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pita rotasi kuantum (Buku 44) Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada perhitungan fisi Bab 12 Menghubungkan uraian pada Bab 11 (Ekspansi Permukaan dan Deformasi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $\beta_2$ dengan kecepatan relativistik $\beta=v/c$.</p>
  </details>
  <details>
  <summary><h3>C. Kekekalan Volume Saat Deformasi</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan kerapatan nuklir konstan melalui suku koreksi $c(\alpha)$ orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Agar $V=\frac{4}{3}\pi R_0^3$ tetap, faktor skala $c(\alpha)=1-\frac{1}{4\pi}\sum|\alpha_{\lambda\mu}|^2$ diterapkan [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Mempertahankan kerapatan nuklir konstan melalui suku koreksi $c(\alpha)$ orde dua. (2) Besaran dan notasi inti: $\Delta V=0$ karena nuklir hampir tak termampatkan (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V=0$ karena nuklir hampir tak termampatkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bagaimana perubahan volume kecil tanpa $c(\alpha)$ merusak perhitungan energi permukaan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa faktor koreksi volume, energi volume akan ikut berubah secara palsu sebesar orde $\alpha_2^2$ dan mengacaukan penghalang fisi. Latihan: sifat fisis tetes inti apa yang menjamin $V$ tetap?; jawaban: kompresibilitas tinggi materi nuklir ($K_\infty\approx 240$ MeV).</p>
  <h4>Batas Cakupan</h4><p>Koreksi geometris dasar Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penurunan eksak $\Delta E_s$ dan $\Delta E_c$.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi volume hingga mengacaukan tanda energi deformasi.</p>
  </details>
  <details>
  <summary><h3>D. Energi Deformasi Total $E_{def}(\beta_2)$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perubahan permukaan ($+\frac{2}{5}$) dan Coulomb ($-\frac{1}{5}$) ke satu kurva energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$\Delta E=E_s^0\left(\frac{2}{5}\alpha_2^2 - \frac{1}{5}\frac{E_c^0}{E_s^0}\alpha_2^2\right)=\frac{1}{5}E_s^0\alpha_2^2(2-\frac{E_c^0}{E_s^0})$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menggabungkan perubahan permukaan ($+\frac{2}{5}$) dan Coulomb ($-\frac{1}{5}$) ke satu kurva energi. (2) Besaran dan notasi inti: Batas ketidakstabilan bola: $E_c^0/E_s^0 \ge 2$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ketidakstabilan bola: $E_c^0/E_s^0 \ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah tanda koefisien $\alpha_2^2$ positif (bola stabil) atau negatif (fisi spontan) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $E_c^0/E_s^0=1,48$ ($^{238}$U), koefisien $(2-1,48)=+0,52>0$ sehingga bentuk bola masih stabil terhadap gangguan sangat kecil. Latihan: pada nilai $E_c^0/E_s^0$ berapa inti membelah tanpa penghalang?; jawaban: $\ge 2$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi harmonik kecil Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Langsung melahirkan parameter fisibilitas $x$ di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira $^{238}$U langsung tidak stabil di titik bola $\beta_2=0$.</p>
  </details>
  <details>
  <summary><h3>E. Deformasi Besar dan Pembentukan Leher (Necking)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan bentuk tetes dari bola $\to$ elipsoid $\to$ kacang (peanut) $\to$ titik pisah (scission).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Suku orde tinggi ($\lambda=4, 6$) membentuk leher sempit di tengah sebelum dua fragmen terpisah oleh gaya Coulomb [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menelusuri perubahan bentuk tetes dari bola $\to$ elipsoid $\to$ kacang (peanut) $\to$ titik pisah (scission). (2) Besaran dan notasi inti: Titik sadel (saddle point) dan titik pisah (scission point) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik sadel (saddle point) dan titik pisah (scission point).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi potensial di bola, saddle point, dan scission point [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{238}$U, penghalang di saddle point sekitar $5,7\text{--}6$ MeV di atas keadaan bola, sementara energi fragmen jauh setelah scission sekitar $-200$ MeV. Latihan: mengapa inti harus melewati bukit dulu sebelum melepas 200 MeV?; jawaban: energi permukaan awalnya naik lebih cepat daripada penurunan Coulomb.</p>
  <h4>Batas Cakupan</h4><p>Pengantar kualitatif visual Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Persiapan model Bohr-Wheeler Bab 12 Menghubungkan uraian pada Bab 11 (Ekspansi Permukaan dan Deformasi Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi fisi langsung turun monoton saat bola sedikit ditarik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas</h2></summary>
<p><strong>Catatan:</strong> Kriteria kuantitatif kapan tetes cair nuklir membelah secara spontan.</p>
  <details>
  <summary><h3>A. Parameter Fisibilitas ($x$) dan Batas $(Z^2/A)_{crit}$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan parameter tak berdimensi $x=\frac{E_c^0}{2E_s^0}=\frac{Z^2/A}{(Z^2/A)_{crit}}$ [S1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ketika $x=1$, penghalang fisi runtuh menjadi nol dan inti langsung membelah seketika [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menurunkan parameter tak berdimensi $x=\frac{E_c^0}{2E_s^0}=\frac{Z^2/A}{(Z^2/A)_{crit}}$ [S1]. (2) Besaran dan notasi inti: $(Z^2/A)_{crit}=\frac{2a_s}{a_c}\approx 47\text{--}50$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$(Z^2/A)_{crit}=\frac{2a_s}{a_c}\approx 47\text{--}50$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $Z^2/A$ dan $x$ untuk $^{235}$U ($Z=92, A=235$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{235}$U, $Z^2/A=8464/235=36,02$; dengan $(Z^2/A)_{crit}=48,0$, maka $x=0,750$. Latihan: hitung $x$ untuk $^{252}$Cf ($Z=98, A=252$); jawaban: $Z^2/A=38,11$, $x=0,794$.</p>
  <h4>Batas Cakupan</h4><p>Batas klasik tanpa stabilisasi shell superberat Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Pilar utama teori fisi tetes cair Menghubungkan uraian pada Bab 12 (Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 pada definisi $x=E_c^0/(2E_s^0)$.</p>
  </details>
  <details>
  <summary><h3>B. Tinggi Penghalang Fisi ($B_f$) sebagai Fungsi $x$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aproksimasi Bohr-Wheeler untuk memperkirakan tinggi bukit energi fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Di dekat $x=1$, $B_f\approx \frac{98}{135}E_s^0(1-x)^3$, turun sangat curam menuju nol saat $Z$ meningkat [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menggunakan aproksimasi Bohr-Wheeler untuk memperkirakan tinggi bukit energi fisi. (2) Besaran dan notasi inti: $B_f$: energi aktivasi fisi (MeV) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_f$: energi aktivasi fisi (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $B_f$ model tetes cair untuk $x=0,75$ vs $x=0,85$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $(1-x)$ turun dari 0,25 ke 0,15, faktor $(1-x)^3$ jatuh dari 0,0156 ke 0,00338 (turun $4,6\times$!). Latihan: mengapa inti $Z=104$ memiliki waktu paruh fisi spontan jauh lebih pendek daripada uranium?; jawaban: nilai $x$ mendekati 1 sehingga penghalang menyempit tajam.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi di sekitar $x\to 1$ Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan tren waktu paruh Bab 12.D Menghubungkan uraian pada Bab 12 (Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira $B_f$ turun linier terhadap $Z^2/A$.</p>
  </details>
  <details>
  <summary><h3>C. Fisi Termal vs Fisi Cepat: Perbandingan $^{235}$U dan $^{238}$U</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ambang neutron fisi menggunakan $B_f$ dan $S_n$ dari SEMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fisi terinduksi neutron terjadi bila energi eksitasi $S_n+K_n \ge B_f$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan ambang neutron fisi menggunakan $B_f$ dan $S_n$ dari SEMF. (2) Besaran dan notasi inti: $S_n(^{236}\text{U})\approx 6,55$ MeV; $S_n(^{239}\text{U})\approx 4,81$ MeV; $B_f\approx 5,7\text{--}6,0$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$S_n(^{236}\text{U})\approx 6,55$ MeV; $S_n(^{239}\text{U})\approx 4,81$ MeV; $B_f\approx 5,7\text{--}6,0$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi neutron minimum agar $^{238}$U dapat mengalami fisi cepat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{238}$U, selisih $B_f-S_n=6,0-4,8=1,2$ MeV sehingga dibutuhkan neutron cepat $\sim 1,2$ MeV. Latihan: mengapa $^{235}$U tidak butuh neutron cepat?; jawaban: karena $S_n=6,55$ MeV sudah melampaui $B_f\approx 5,7$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aplikasi desain reaktor Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penerapan gabungan Bab 6 dan 11 Menghubungkan uraian pada Bab 12 (Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan isotop $^{235}$U dan $^{238}$U sebagai bahan fisi termal.</p>
  </details>
  <details>
  <summary><h3>D. Fisi Spontan dan Penembusan Penghalang (Tunneling)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa $^{238}$U masih dapat membelah spontan dengan $T_{1/2}\sim 10^{16}$ tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Secara mekanika kuantum, deformasi inti menembus penghalang $B_f$ dengan probabilitas WKB eksponensial [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memahami mengapa $^{238}$U masih dapat membelah spontan dengan $T_{1/2}\sim 10^{16}$ tahun. (2) Besaran dan notasi inti: $P\propto \exp\left(-\frac{2}{\hbar}\int\sqrt{2B_{eff}(V-E)}\,d\alpha\right)$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$P\propto \exp\left(-\frac{2}{\hbar}\int\sqrt{2B_{eff}(V-E)}\,d\alpha\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu paruh fisi spontan $^{238}$U ($x=0,74$) vs $^{252}$Cf ($x=0,79$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan kecil $Z^2/A$ dari 35,6 ke 38,1 memangkas waktu paruh fisi spontan dari $\sim 8\times 10^{15}$ tahun ($^{238}$U) menjadi hanya $\sim 85$ tahun ($^{252}$Cf)! Latihan: mengapa waktu paruh fisi berubah begitu ekstrem terhadap $Z^2/A$?; jawaban: muncul di dalam eksponen WKB.</p>
  <h4>Batas Cakupan</h4><p>Fokus konsep tunneling penghalang tetes cair Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup teori Bohr-Wheeler Menghubungkan uraian pada Bab 12 (Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira fisi spontan membutuhkan eksitasi termal dari luar.</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan Model Tetes Cair pada Asimetri Massa Fisi</h3></summary>
  <p><strong>Catatan:</strong> Mencatat anomali bahwa tetes cair memprediksi fisi simetris, padahal $^{235}$U membelah asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Secara klasik, fisi $^{236}$U paling mudah membentuk dua fragmen sama ($A\approx 118$), namun eksperimen menunjukkan puncak ganda $A\approx 95$ dan $140$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mencatat anomali bahwa tetes cair memprediksi fisi simetris, padahal $^{235}$U membelah asimetris. (2) Besaran dan notasi inti: Distribusi massa fragmen fisi (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi massa fragmen fisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat mengapa eksperimen menghasilkan $A\approx 132\text{--}140$ (pengaruh struktur inti tertutup $Z=50, N=82$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat energi eksitasi dinaikkan tinggi (>50 MeV), pengaruh shell memudar dan distribusi fisi kembali menjadi simetris sesuai prediksi tetes cair! Latihan: apa makna fisis munculnya kembali fisi simetris pada energi tinggi?; jawaban: model tetes cair adalah latar makroskopik yang benar.</p>
  <h4>Batas Cakupan</h4><p>Batas transisi ke struktur shell (Buku 43) Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Kejujuran batas cakupan ilmiah Menghubungkan uraian pada Bab 12 (Teori Fisi Bohr-Wheeler dan Parameter Fisibilitas) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim model tetes cair murni mampu menurunkan puncak ganda $^{235}$U.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Energetika dan Dinamika Fragmen Fisi</h2></summary>
<p><strong>Catatan:</strong> Distribusi energi fisi antara energi kinetik fragmen, neutron prompt, dan gamma.</p>
  <details>
  <summary><h3>A. Tolak Coulomb pada Titik Pisah (Scission) dan TKE</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi kinetik total dua fragmen fisi dari energi tolak Coulomb dua bola bersentuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$TKE\approx \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0 (R_1+R_2+d)}$ dengan $d$ jarak antar-pusat tambahan [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung energi kinetik total dua fragmen fisi dari energi tolak Coulomb dua bola bersentuhan. (2) Besaran dan notasi inti: $TKE$: Total Kinetic Energy (~168 MeV untuk $^{235}$U) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$TKE$: Total Kinetic Energy (~168 MeV untuk $^{235}$U).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $TKE$ untuk pembelahan $^{236}$U menjadi $^{94}$Kr ($Z_1=36$) dan $^{142}$Ba ($Z_2=56$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $R_1+R_2\approx 1,2(94^{1/3}+142^{1/3})=11,7$ fm dan koreksi deformasi $d\approx 3$ fm ($D=14,7$ fm): $TKE=36\times 56\times 1,44/14,7=197$ MeV (aproksimasi kasar, eksperimen ~168 MeV akibat elongasi fragmen). Latihan: bagaimana kekekalan momentum membagi $TKE$ antara fragmen ringan dan berat?; jawaban: $K_1/K_2 = A_2/A_1$, sehingga fragmen ringan lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika energetika Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Tidak membahas rekayasa PLTN Menghubungkan uraian pada Bab 13 (Energetika dan Dinamika Fragmen Fisi) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi fisi dibagi rata 50:50 ke kedua fragmen.</p>
  </details>
  <details>
  <summary><h3>B. Anggaran Lengkap Energi ~200 MeV per Fisi</h3></summary>
  <p><strong>Catatan:</strong> Merinci pembagian energi kinetik fragmen, neutron prompt, gamma, dan neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dari ~200 MeV: TKE ~168 MeV, gamma prompt ~7 MeV, neutron prompt ~5 MeV, beta ~7 MeV, gamma tunda ~6 MeV, antineutrino ~11 MeV [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Merinci pembagian energi kinetik fragmen, neutron prompt, gamma, dan neutrino. (2) Besaran dan notasi inti: Energi terpulihkan lokal vs lolos (antineutrino) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi terpulihkan lokal vs lolos (antineutrino).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berapa persen energi total fisi yang langsung menjadi kinetik fragmen [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $168/204=82,4\%$. Antineutrino membawa $\sim 5\%$ yang lepas tak terserap. Latihan: mengapa fragmen fisi kaya neutron sehingga meluruh $\beta^-$?; jawaban: rasio $N/Z$ uranium ($1,55$) terlalu tinggi bagi inti massa menengah ($1,3\text{--}1,4$).</p>
  <h4>Batas Cakupan</h4><p>Neraca energi fisika nuklir Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi Bab 12 Menghubungkan uraian pada Bab 13 (Energetika dan Dinamika Fragmen Fisi) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat energi antineutrino yang tak terpulihkan.</p>
  </details>
  <details>
  <summary><h3>C. Energi Deformasi Fragmen dan Emisi Neutron Prompt</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana energi regangan permukaan fragmen berubah menjadi panas dan neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Di titik pisah, kedua fragmen sangat terdeformasi; saat kembali bulat, energi deformasi berubah menjadi eksitasi termal lalu menguapkan ~2,4 neutron [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjelaskan bagaimana energi regangan permukaan fragmen berubah menjadi panas dan neutron. (2) Besaran dan notasi inti: $\bar{\nu}\approx 2,43$ untuk fisi termal $^{235}$U (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{\nu}\approx 2,43$ untuk fisi termal $^{235}$U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah energi eksitasi yang dibutuhkan untuk menguapkan 2–3 neutron [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan energi pemisahan neutron rata-rata $\sim 6$ MeV dan energi kinetik $\sim 2$ MeV per neutron, 2,4 neutron membuang sekitar 19 MeV energi eksitasi. Latihan: mengapa neutron diuapkan dalam waktu $<10^{-14}$ s?; jawaban: proses emisi gaya kuat jauh lebih cepat daripada peluruhan gamma atau beta.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme tetes cair Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Kunci memahami rantai de-eksitasi fragmen Menghubungkan uraian pada Bab 13 (Energetika dan Dinamika Fragmen Fisi) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira neutron prompt berasal langsung dari pemotongan leher tanpa eksitasi fragmen.</p>
  </details>
  <details>
  <summary><h3>D. Fisi Terner dan Pengaruh Tegangan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kemungkinan jarang (~1:300) pelepasan partikel ketiga ringan (umumnya $^4$He).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Di leher tipis saat scission, fluktuasi permukaan sesekali memutus partikel alpha berenergi ~16 MeV tegak lurus sumbu fragmen [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mengenal kemungkinan jarang (~1:300) pelepasan partikel ketiga ringan (umumnya $^4$He). (2) Besaran dan notasi inti: Partikel terner: didominasi alpha ($\sim 90\%$) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Partikel terner: didominasi alpha ($\sim 90\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan arah sudut emisi alpha terner terhadap kedua fragmen berat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya tolak Coulomb dari kedua fragmen berat di kiri dan kanan memfokuskan alpha keluar hampir tegak lurus ($\sim 85^\circ$) terhadap sumbu pisah. Latihan: mengapa emisi proton terner jauh lebih jarang daripada alpha?; jawaban: energi ikat $^4$He sangat tinggi (28,3 MeV).</p>
  <h4>Batas Cakupan</h4><p>Wawasan lanjutan fenomena fisi Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12 Menghubungkan uraian pada Bab 13 (Energetika dan Dinamika Fragmen Fisi) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira alpha terner keluar searah sumbu salah satu fragmen.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas Unsur Superberat Klasik vs Pulau Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa model tetes cair memprediksi batas unsur berakhir sekitar $Z\approx 104\text{--}110$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Di atas $x=1$ ($Z\approx 110\text{--}120$), penghalang fisi klasik lenyap sepenuhnya [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menunjukkan mengapa model tetes cair memprediksi batas unsur berakhir sekitar $Z\approx 104\text{--}110$. (2) Besaran dan notasi inti: $B_f^{LDM}\to 0$ pada $Z\approx 118$ (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$B_f^{LDM}\to 0$ pada $Z\approx 118$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nasib unsur $Z=114$ menurut tetes cair murni vs dengan tambahan koreksi shell [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tetes cair murni memprediksi waktu paruh $<10^{-20}$ s di $Z=114$; namun stabilisasi shell kuantum memungkinkannya bertahan hingga detik/menit! Latihan: di buku mana fenomena stabilisasi magic unsur superberat dijelaskan?; jawaban: Buku 43 (Model Shell).</p>
  <h4>Batas Cakupan</h4><p>Batas makroskopik yang jujur Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keterkaitan ke Buku 43 Menghubungkan uraian pada Bab 13 (Energetika dan Dinamika Fragmen Fisi) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap unsur superberat tidak mungkin ada sama sekali menurut fisika nuklir.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)</h2></summary>
<p><strong>Catatan:</strong> Frekuensi osilasi permukaan klasik Rayleigh tanpa teori kuantisasi penuh (yang ada di Buku 44).</p>
  <details>
  <summary><h3>A. Osilasi Permukaan Rayleigh dan Parameter Kekakuan $C_\lambda$</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan energi potensial pemulih getaran kecil bola tetes cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk mode kuadrupol $\lambda=2$, $C_2=\frac{1}{\pi}(E_s^0 - \frac{1}{2}E_c^0)$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menyatakan energi potensial pemulih getaran kecil bola tetes cair. (2) Besaran dan notasi inti: $C_2$: kekakuan kuadrupol (MeV); $B_2$: parameter massa inersia (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_2$: kekakuan kuadrupol (MeV); $B_2$: parameter massa inersia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanda $C_2$ saat $x=E_c^0/(2E_s^0)$ mendekati 1 [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika $x\to 1$, kekakuan $C_2\propto (1-x)\to 0$, menandakan bola menjadi lunak dan mudah bergetar atau membelah! Latihan: apakah inti berat memiliki kekakuan kuadrupol lebih lunak daripada inti ringan?; jawaban: ya, karena $E_c^0/(2E_s^0)$ lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Hanya batas klasik tetes cair; kuantisasi fonon dibahas di Buku 44.</p>
  <h4>Keterkaitan</h4><p>Penghubung konseptual ke Buku 44 Menghubungkan uraian pada Bab 14 (Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Melangkah masuk ke aljabar operator bosonic (ranah Buku 44).</p>
  </details>
  <details>
  <summary><h3>B. Parameter Massa Inersia Aliran Irotasional ($B_\lambda$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi kinetik aliran fluida tak termampatkan di dalam tetes inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Asumsi aliran potensial irotasional memberi $B_\lambda=\frac{1}{\lambda}\frac{3}{4\pi}AM R_0^2$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung energi kinetik aliran fluida tak termampatkan di dalam tetes inti. (2) Besaran dan notasi inti: $T=\frac{1}{2}B_\lambda|\dot{\alpha}_\lambda|^2$ (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$T=\frac{1}{2}B_\lambda|\dot{\alpha}_\lambda|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan prediksi energi getar Rayleigh dengan eksperimen energi $2_1^+$ inti genap-genap [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Model fluida irotasional murni memprediksi $B_\lambda$ terlalu kecil sekitar faktor 2–5 dibanding eksperimen karena gesekan/viskositas kuantum di dalam inti. Latihan: bagaimana akibat $B_\lambda$ terlalu kecil terhadap frekuensi $\omega=\sqrt{C/B}$?; jawaban: frekuensi prediksi terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kritis batas model tetes Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk Buku 44 Menghubungkan uraian pada Bab 14 (Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran nukleon dalam inti persis tanpa viskositas seperti superfluid klasik ideal.</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Dipol Raksasa (GDR) sebagai Osilasi Dua Fluida</h3></summary>
  <p><strong>Catatan:</strong> Memahami osilasi kolektif proton berlawanan arah terhadap neutron (Model Goldhaber-Teller).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi eksitasi GDR berbanding terbalik $R\propto A^{-1/3}$: $E_{GDR}\approx 78\,A^{-1/3}$ MeV [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Memahami osilasi kolektif proton berlawanan arah terhadap neutron (Model Goldhaber-Teller). (2) Besaran dan notasi inti: $E_{GDR}$: energi puncak penyerapan foton gamma (MeV) (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{GDR}$: energi puncak penyerapan foton gamma (MeV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi puncak GDR pada $^{16}$O dan $^{208}$Pb [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{16}$O ($A^{1/3}=2,52$), $E_{GDR}\approx 31$ MeV; untuk $^{208}$Pb ($A^{1/3}=5,93$), $E_{GDR}\approx 13,2$ MeV (eksperimen ~13,5 MeV). Latihan: suku SEMF mana yang berperan sebagai gaya pemulih GDR?; jawaban: suku asimetri ($a_a$).</p>
  <h4>Batas Cakupan</h4><p>Gambaran makroskopik dua tetes cair Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung suku asimetri Bab 5 Menghubungkan uraian pada Bab 14 (Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira GDR mengubah posisi pusat massa inti total.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Monopol Raksasa (GMR) dan Pengukuran $K_\infty$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan mode bernapas (breathing mode) untuk mengukur kompresibilitas materi nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi mode monopol $\lambda=0$ berbanding lurus $\sqrt{K_\infty}/A^{1/3}$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menggunakan mode bernapas (breathing mode) untuk mengukur kompresibilitas materi nuklir. (2) Besaran dan notasi inti: $E_{GMR}\approx 80\,A^{-1/3}$ MeV (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{GMR}\approx 80\,A^{-1/3}$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi energi $E_{GMR}$ untuk $^{208}$Pb [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rumus pendekatan $80\,A^{-1/3}$, pada $^{208}$Pb didapat $E_{GMR}\approx 13,5$ MeV (sangat dekat dengan nilai eksperimen 13,9 MeV). Latihan: mengapa eksperimen GMR penting bagi astrofisika?; jawaban: menentukan kekakuan persamaan keadaan (EoS) materi bintang neutron.</p>
  <h4>Batas Cakupan</h4><p>Tautan singkat ke astrofisika nuklir Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 2.D Menghubungkan uraian pada Bab 14 (Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira bola inti tidak dapat berosilasi secara radial.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Cakupan Getaran Tetes Cair vs Model Kolektif (Buku 44)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas tegas antara frekuensi klasik dan pita energi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Buku 42 berhenti pada stabilitas klasik dan energi makroskopik; kuantisasi fonon $\hbar\omega_2$, pita rotasi $J(J+1)$, dan transisi E2 dibahas penuh di Buku 44 [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menegaskan batas tegas antara frekuensi klasik dan pita energi kuantum. (2) Besaran dan notasi inti: Klasik ($C_\lambda, B_\lambda$) vs kuantum ($|J, M\rangle, B(E2)$) (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Klasik ($C_\lambda, B_\lambda$) vs kuantum ($|J, M\rangle, B(E2)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan konsep yang diserahkan ke Buku 44 agar tidak terjadi tumpang tindih [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Frekuensi GDR $\sim 13$ MeV dari dua tetes cair masuk ranah Buku 42, sedangkan band rotasi $0^+, 2^+, 4^+, 6^+$ dari $^{154}$Sm masuk ranah Buku 44. Latihan: sebutkan satu besaran eksperimen utama yang tidak dapat diturunkan dari model tetes cair klasik; jawaban: rasio probabilitas transisi $B(E2)$ antar-tingkat kuantum.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan batas cakupan antar-buku Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Jembatan rapi ke Buku 44 Menghubungkan uraian pada Bab 14 (Getaran Klasik Tetes Cair (Ringkasan Fenomenologis)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengulang penurunan pita rotasi di buku ini.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron</h2></summary>
<p><strong>Catatan:</strong> Perbaikan generasi baru untuk memisahkan efek volume, permukaan, dan kulit neutron.</p>
  <details>
  <summary><h3>A. Keterbatasan Asumsi Rapat Seragam Proton dan Neutron</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa di inti kaya neutron, neutron membentuk lapisan tipis di luar proton (neutron skin).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Suku asimetri mendorong kelebihan neutron ke permukaan agar energi total minimum, menghasilkan $\Delta r_{np}=r_n-r_p>0$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Memahami bahwa di inti kaya neutron, neutron membentuk lapisan tipis di luar proton (neutron skin). (2) Besaran dan notasi inti: $\Delta r_{np}$: ketebalan kulit neutron (fm) (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta r_{np}$: ketebalan kulit neutron (fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketebalan kulit neutron khas pada $^{208}$Pb [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen modern dan model droplet menunjukkan $^{208}$Pb memiliki $\Delta r_{np}\approx 0,15\text{--}0,28$ fm. Latihan: mengapa inti ringan $N=Z$ seperti $^{16}$O tidak punya kulit neutron positif?; jawaban: jumlah proton dan neutron sama, bahkan tolak Coulomb membuat $r_p$ sedikit lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan konseptual ekstensi Myers-Swiatecki Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman di luar SEMF 5-suku Menghubungkan uraian pada Bab 15 (Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $r_n=r_p$ selalu eksak di $^{208}$Pb.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kelengkungan Permukaan (Curvature Term)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan koreksi orde $A^{1/3}$ pada energi permukaan bola kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SEMF dapat diperluas dengan suku kelengkungan $a_{curv} A^{1/3}$ untuk memperbaiki deskripsi inti sedang/ringan [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menambahkan koreksi orde $A^{1/3}$ pada energi permukaan bola kecil. (2) Besaran dan notasi inti: Ekspansi leptodermous: $A$, $A^{2/3}$, $A^{1/3}$ (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi leptodermous: $A$, $A^{2/3}$, $A^{1/3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio $A^{1/3}/A^{2/3}$ pada $A=27$ vs $A=216$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $A^{-1/3}$ bernilai $0,333$ pada $A=27$ dan turun menjadi $0,167$ pada $A=216$. Latihan: apa makna fisik mengapa ekspansi berhenti di orde kecil untuk inti sangat berat?; jawaban: inti besar semakin mendekati materi nuklir datar.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan matematis ringkas Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Pelengkap teori lanjutan Menghubungkan uraian pada Bab 15 (Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan terlalu banyak parameter tanpa verifikasi statistik.</p>
  </details>
  <details>
  <summary><h3>C. Difusivitas Permukaan dan Koreksi Coulomb $B_c^{diff}$</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki energi tolak Coulomb akibat tepi distribusi muatan yang kabur (Woods-Saxon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi elektrostatik bola bertepi halus sedikit lebih rendah daripada bola tajam: $\Delta E_c = -\frac{\pi^2}{2}\frac{a^2}{R^2}\dots$ (ekspansi orde $Z^2/A$) [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Memperbaiki energi tolak Coulomb akibat tepi distribusi muatan yang kabur (Woods-Saxon). (2) Besaran dan notasi inti: $a$: diffuseness ($\approx 0,52$ fm) (3) Prosedur kerja dan verifikasi pada [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$a$: diffuseness ($\approx 0,52$ fm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir apakah energi Coulomb bola halus lebih besar atau lebih kecil dibanding bola tajam dengan radius sama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Muatan tersebar sedikit ke luar menurunkan gaya tolak puncak di permukaan, sehingga $E_c$ turun sekitar 1–2%. Latihan: bagaimana parameter ini muncul dalam pencocokan massa global?; jawaban: sering digabung dalam konstanta efektif $a_c$ dan suku $Z^2/A$.</p>
  <h4>Batas Cakupan</h4><p>Catatan akurasi lanjutan Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan halus nilai $a_c$ Menghubungkan uraian pada Bab 15 (Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan makna fisis beda $a_c$ empiris vs teoretis.</p>
  </details>
  <details>
  <summary><h3>D. Metode Makroskopik-Mikroskopik (Strutinsky)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan latar halus tetes cair dengan koreksi shell kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Massa nuklir presisi modern ditulis $E(Z,N,\beta)=E_{LDM}(Z,N,\beta)+\delta E_{shell}(Z,N,\beta)$ [S3].</p>
  <h4>Poin bahasan</h4><p>(1) Menggabungkan latar halus tetes cair dengan koreksi shell kuantum. (2) Besaran dan notasi inti: Contoh: Finite-Range Droplet Model (FRDM) (3) Prosedur kerja dan verifikasi pada [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: Finite-Range Droplet Model (FRDM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan mengapa metode ini menjadi standar peta massa bintang r-process [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>FRDM menurunkan simpangan massa RMS global dari $\sim 2,5$ MeV (SEMF klasik) menjadi hanya $\sim 0,6$ MeV! Latihan: bagian mana dari rumus tersebut yang dibahas di Buku 42?; jawaban: $E_{LDM}(Z,N,\beta)$.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan konseptual; perhitungan $\delta E_{shell}$ ada di Buku 43.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan posisi SEMF dalam fisika nuklir modern Menghubungkan uraian pada Bab 15 (Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira koreksi shell menggantikan model tetes cair sepenuhnya.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Makroskopik pada Astrofisika Bintang Neutron</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konstanta $a_v, a_a, K_\infty$ tetes inti ke skala bintang bermassa matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bintang neutron dapat dipandang sebagai satu 'inti raksasa' ($A\sim 10^{57}$) di mana gravitasi menggantikan tegangan permukaan [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menghubungkan konstanta $a_v, a_a, K_\infty$ tetes inti ke skala bintang bermassa matahari. (2) Besaran dan notasi inti: Kepadatan inti bintang neutron: $\sim 2\text{--}5\,\rho_0$ (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan inti bintang neutron: $\sim 2\text{--}5\,\rho_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jari-jari perkiraan bintang neutron jika memakai skala $R=r_0 A^{1/3}$ ($A=10^{57}, r_0=1,2$ fm) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diperoleh $R=1,2\times 10^{-15}\times 10^{19}=12.000$ m ($12$ km!) — tepat sekali dengan ukuran bintang neutron nyata! Latihan: mengapa bintang neutron didominasi neutron dan bukan proton?; jawaban: tolak Coulomb raksasa pada $Z\approx A/2$ tidak tertahan gravitasi.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi astrofisika pengantar Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keagungan skala hukum $A^{1/3}$ Menghubungkan uraian pada Bab 15 (Ekstensi Model Tetes Cair: Droplet Model dan Kulit Neutron) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa dalam bintang neutron, gravitasi yang menahan gaya tolak/tekanan Fermi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Kesalahan Umum dan Miskonsepsi Model Tetes Cair</h2></summary>
<p><strong>Catatan:</strong> Katalog kesalahan konseptual dan matematis paling sering dalam perhitungan SEMF.</p>
  <details>
  <summary><h3>A. Kesalahan Massa Atom Netral vs Massa Inti Telanjang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah galat $Z m_e c^2$ dalam perhitungan energi ikat dan $Q$-value.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jika memakai massa atom netral $M(Z,A)$, wajib menggunakan massa hidrogen $m_H$, bukan proton telanjang $m_p$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mencegah galat $Z m_e c^2$ dalam perhitungan energi ikat dan $Q$-value. (2) Besaran dan notasi inti: $m_H - m_p = m_e = 0,511$ MeV/$c^2$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$m_H - m_p = m_e = 0,511$ MeV/$c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung besar galat jika seseorang keliru memakai $m_p$ bersama $M(^{238}\text{U})$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{238}$U ($Z=92$), galat mencapai $92\times 0,511=47,0$ MeV! Latihan: pada reaksi $\beta^+$, berapa banyak $m_e c^2$ yang tidak saling meniadakan?; jawaban: $2m_e c^2=1,022$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Checklist wajib sebelum ujian Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1 dan 7 Menghubungkan uraian pada Bab 16 (Kesalahan Umum dan Miskonsepsi Model Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan 0,511 MeV karena merasa kecil dibanding ratusan GeV.</p>
  </details>
  <details>
  <summary><h3>B. Salah Mengutip Satuan, Pangkat, dan Koefisien</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa tiga jebakan aljabar: $A^{2/3}$ vs $A^{1/3}$, $Z(Z-1)$ vs $Z^2$, dan tanda $\delta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kesalahan satu pangkat atau tanda dapat menggeser energi ikat ratusan MeV [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memeriksa tiga jebakan aljabar: $A^{2/3}$ vs $A^{1/3}$, $Z(Z-1)$ vs $Z^2$, dan tanda $\delta$. (2) Besaran dan notasi inti: Uji dimensi: semua koefisien $a_i$ bersatuan MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dimensi: semua koefisien $a_i$ bersatuan MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi kesalahan dalam ekspresi fiktif $B=15,5 A - 16,8 A^{1/3} - 0,72 Z^2/A^{2/3}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kesalahan: permukaan harus $A^{2/3}$ (bukan $A^{1/3}$) dan Coulomb harus $A^{-1/3}$ (bukan $A^{-2/3}$). Latihan: jika seseorang memasukkan $A=64$ ke rumus keliru $A^{1/3}$, berapa kali lipat terlalu kecil suku permukaannya?; jawaban: $4\times$ terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Diagnostik cepat kesalahan ujian Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup celah teknis Bab 2–6 Menghubungkan uraian pada Bab 16 (Kesalahan Umum dan Miskonsepsi Model Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa mengecek arti geometris tiap pangkat.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap SEMF Menghasilkan Energi Keadaan Dasar Eksak</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ekspektasi tepat mengenai ketidakpastian 2–3 MeV model makroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SEMF adalah rata-rata halus; selisih kecil energi di dekat bilangan magic sangat menentukan kestabilan atau umur paruh [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menjaga ekspektasi tepat mengenai ketidakpastian 2–3 MeV model makroskopik. (2) Besaran dan notasi inti: Galat tipikal: $\pm 2\text{--}3$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tipikal: $\pm 2\text{--}3$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri contoh inti di mana prediksi SEMF berbeda dari fakta eksperimen ($^{208}$Pb atau $^{101}$Ru) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Di $^{208}$Pb, energi pemisahan neutron eksperimen $7,37$ MeV sedangkan di $^{209}$Pb turun tajam menjadi $3,94$ MeV — lompatan $3,4$ MeV yang tak tertangkap SEMF halus! Latihan: mengapa lompatan besar itu terjadi?; jawaban: penutupan shell neutron $N=126$ (Buku 43).</p>
  <h4>Batas Cakupan</h4><p>Kejujuran epistemologis fisika Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 8 Menghubungkan uraian pada Bab 16 (Kesalahan Umum dan Miskonsepsi Model Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SEMF untuk memprediksi peluruhan beta orde 100 keV.</p>
  </details>
  <details>
  <summary><h3>D. Miskonsepsi Tentang Arah Gaya Permukaan vs Coulomb</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemisahan jelas mana gaya pemersatu dan mana gaya pemecah inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tegangan permukaan selalu melawan deformasi/fisi (mempertahankan bola), sedangkan tolak Coulomb mendorong pemanjangan/fisi [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memastikan pemisahan jelas mana gaya pemersatu dan mana gaya pemecah inti. (2) Besaran dan notasi inti: Kompetisi $2E_s^0$ vs $E_c^0$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kompetisi $2E_s^0$ vs $E_c^0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nasib inti hipotesis jika $a_s=0$ atau $a_c=0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $a_c=0$, bahkan inti dengan $A=1000$ tidak akan pernah membelah secara spontan; jika $a_s=0$, semua inti bermuatan langsung terpecah berkeping-keping. Latihan: sifat apakah yang membuat dua gaya tersebut seimbang pada $x=1$?; jawaban: $E_c^0=2E_s^0$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi intuisi fisis Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 11–12 Menghubungkan uraian pada Bab 16 (Kesalahan Umum dan Miskonsepsi Model Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan permukaan seperti pegas yang melempar fragmen fisi.</p>
  </details>
  <details>
  <summary><h3>E. Melewati Batas Cakupan ke Model Shell dan Kolektif</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas konsep mana yang milik Buku 42 vs Buku 43 dan 44.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Buku 42 fokus pada tetes cair dan formula massa; bilangan magic masuk Buku 43 dan pita rotasi/vibrasi kuantum masuk Buku 44 [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mempertegas konsep mana yang milik Buku 42 vs Buku 43 dan 44. (2) Besaran dan notasi inti: Tiga buku komplementer struktur inti (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga buku komplementer struktur inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji klasifikasi 3 pertanyaan fisika nuklir ke buku yang tepat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Formula Bethe-Weizsäcker (Buku 42), bilangan magic 2,8,20,28,50,82,126 (Buku 43), pita rotasi $E(J)\propto J(J+1)$ (Buku 44). Latihan: mengapa ketiga model tersebut hidup berdampingan dan bukan saling meniadakan?; jawaban: masing-masing menangkap derajat kebebasan berbeda (makroskopik, partikel independen, kolektif).</p>
  <h4>Batas Cakupan</h4><p>Menjaga kerapian seri buku Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 17–18 Menghubungkan uraian pada Bab 16 (Kesalahan Umum dan Miskonsepsi Model Tetes Cair) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu model untuk semua fenomena nuklir.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Latihan Komprehensif dan Soal Analitis Terpadu</h2></summary>
<p><strong>Catatan:</strong> Kumpulan masalah kuantitatif lintas bab dari perhitungan massa hingga fisi.</p>
  <details>
  <summary><h3>A. Soal Terpadu 1: Energi Ikat dan Massa $^{27}$Al serta $^{197}$Au</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan penuh 5 suku SEMF dengan dua rentang massa berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan parameter standar Krane pada $A=27$ dan $A=197$ untuk membandingkan $B/A$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Melatih penghitungan penuh 5 suku SEMF dengan dua rentang massa berbeda. (2) Besaran dan notasi inti: Parameter: $a_v=15,5, a_s=16,8, a_c=0,72, a_a=23, a_p=34\,A^{-3/4}$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter: $a_v=15,5, a_s=16,8, a_c=0,72, a_a=23, a_p=34\,A^{-3/4}$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap suku terpisah lalu jumlahkan sebelum membagi dengan $A$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{197}$Au ($Z=79, N=118$): $B_v=3053,5$, $B_s=-569,1$, $B_c=-761,5$, $B_a=-177,6$, $\delta=0$; total $B=1545,3$ MeV ($7,84$ MeV/nukleon, eksperimen $7,92$). Latihan: hitung $B/A$ $^{27}$Al ($Z=13, N=14$); jawaban: $B\approx 224$ MeV ($8,3$ MeV/nukleon).</p>
  <h4>Batas Cakupan</h4><p>Latihan evaluasi numerik Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 1–6 Menghubungkan uraian pada Bab 17 (Latihan Komprehensif dan Soal Analitis Terpadu) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Tidak mengecek kembali tanda negatif suku $B_s, B_c, B_a$.</p>
  </details>
  <details>
  <summary><h3>B. Soal Terpadu 2: Penentuan Isobar Stabil $A=95$ dan $A=136$</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus minimum parabola untuk massa ganjil dan genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bandingkan posisi minimum teoretis $Z_{min}$ terhadap tabel nuklida aktual [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menerapkan rumus minimum parabola untuk massa ganjil dan genap. (2) Besaran dan notasi inti: $Z_{min}=\frac{A}{2+0,0156 A^{2/3}}$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{min}=\frac{A}{2+0,0156 A^{2/3}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $Z_{min}$ untuk kedua massa dan periksa keberadaan isobar genap-genap [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=95$: $Z_{min}=95/2,325=40,86$ (terdekat $^{95}$Nb/$^{95}$Mo, stabil $^{95}$Mo $Z=42$). Untuk $A=136$: $Z_{min}=136/2,412=56,38$ (genap stabil $^{136}$Xe $Z=54$ dan $^{136}$Ba $Z=56$). Latihan: mengapa $^{136}$Cs ($Z=55, oo$) tak stabil?; jawaban: terletak di parabola atas ganjil-ganjil.</p>
  <h4>Batas Cakupan</h4><p>Latihan analitis parabola Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 7 Menghubungkan uraian pada Bab 17 (Latihan Komprehensif dan Soal Analitis Terpadu) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa paritas genap-ganap pada $A$ genap.</p>
  </details>
  <details>
  <summary><h3>C. Soal Terpadu 3: Energi Pemisahan dan Peluruhan Alpha $^{226}$Ra</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $Q_\alpha$ dari energi ikat dan membandingkannya dengan eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan $Q_\alpha=B(^4\text{He})+B(^{222}\text{Rn})-B(^{226}\text{Ra})$ [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menghitung $Q_\alpha$ dari energi ikat dan membandingkannya dengan eksperimen. (2) Besaran dan notasi inti: $B(^4\text{He})=28,30$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$B(^4\text{He})=28,30$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan tiap suku SEMF ketika $A$ turun 4 dan $Z$ turun 2 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data eksperimen, $^{226}$Ra meluruh alpha dengan $Q_\alpha=4,87$ MeV (energi kinetik alpha $\approx 4,78$ MeV karena pentalan inti anak $^{222}$Rn). Latihan: berapa fraksi energi kinetik yang dibawa partikel alpha pada peluruhan $^{226}$Ra?; jawaban: $222/226=98,2\%$.</p>
  <h4>Batas Cakupan</h4><p>Latihan energetika peluruhan Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 8 Menghubungkan uraian pada Bab 17 (Latihan Komprehensif dan Soal Analitis Terpadu) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi kinetik pentalan inti anak.</p>
  </details>
  <details>
  <summary><h3>D. Soal Terpadu 4: Ambang Fisi dan Parameter $x$ Actinide</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $x$, $B_f$, dan kemudahan fisi pada $^{232}$Th, $^{235}$U, dan $^{239}$Pu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hitung $Z^2/A$ dan evaluasi tren kelayakan fisi termal [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Membandingkan $x$, $B_f$, dan kemudahan fisi pada $^{232}$Th, $^{235}$U, dan $^{239}$Pu. (2) Besaran dan notasi inti: $(Z^2/A)_{crit}=48,0$ (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$(Z^2/A)_{crit}=48,0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan ketiga inti dari yang paling mudah membelah secara spontan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai $Z^2/A$: $^{232}$Th ($34,91$, $x=0,727$), $^{235}$U ($36,02$, $x=0,750$), $^{239}$Pu ($37,00$, $x=0,771$). Latihan: mengapa $^{239}$Pu memiliki probabilitas fisi termal tinggi seperti $^{235}$U?; jawaban: nilai $x$ lebih tinggi dan $^{239}$Pu+$n$ membentuk $^{240}$Pu genap-genap dengan $S_n$ besar.</p>
  <h4>Batas Cakupan</h4><p>Latihan komparatif Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 11–12 Menghubungkan uraian pada Bab 17 (Latihan Komprehensif dan Soal Analitis Terpadu) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek ganjil-genap $S_n$ saat membandingkan isotop actinide.</p>
  </details>
  <details>
  <summary><h3>E. Soal Terpadu 5: Estimasi Kecepatan Fragmen Fisi Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan $TKE$ dari energi Coulomb dengan hukum kekekalan momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk $^{236}$U $\to$ $^{118}$Pd+$^{118}$Pd, hitung $K$ dan $v/c$ setiap fragmen [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menggabungkan $TKE$ dari energi Coulomb dengan hukum kekekalan momentum. (2) Besaran dan notasi inti: $m_0 c^2\approx 118\times 931,5$ MeV (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$m_0 c^2\approx 118\times 931,5$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan energi kinetik non-relativistik $v/c=\sqrt{2K/(mc^2)}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $TKE=168$ MeV dibagi dua ($K=84$ MeV/fragmen) dan $mc^2\approx 109.900$ MeV, maka $v/c=\sqrt{168/109.900}=0,039$ ($3,9\%$ kecepatan cahaya!). Latihan: jika fisi asimetris $A_1=94, A_2=142$ dengan $TKE=168$ MeV, berapa $K_1$?; jawaban: $168\times 142/236=101,1$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Uji akhir mekanika klasik + nuklir Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penutup latihan terpadu Menghubungkan uraian pada Bab 17 (Latihan Komprehensif dan Soal Analitis Terpadu) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus relativistik rumit padahal $v/c\approx 0,04$ cukup non-relativistik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis dan Transisi ke Model Shell (Buku 43)</h2></summary>
<p><strong>Catatan:</strong> Merangkum capaian Model Tetes Cair dan membuka jalan ke struktur mikroskopik.</p>
  <details>
  <summary><h3>A. Lima Pilar Model Tetes Cair dalam Satu Peta Konsep</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan volume, permukaan, Coulomb, asimetri, dan pairing secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap suku mencerminkan fisika nyata: saturasi, tegangan permukaan, tolak listrik, prinsip Pauli, dan korelasi spin [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Mengintegrasikan volume, permukaan, Coulomb, asimetri, dan pairing secara utuh. (2) Besaran dan notasi inti: 5 konstanta $\to$ prediksi 99% energi ikat seluruh peta nuklida (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>5 konstanta $\to$ prediksi 99% energi ikat seluruh peta nuklida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi keterkaitan lima suku dengan fenomena stabilitas beta dan fisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Peta kestabilan menyimpang ke $N>Z$ (Coulomb vs asimetri), inti berat membelah (Coulomb vs permukaan), dan fisi termal $^{235}$U terbuka (pairing). Latihan: sebutkan satu fakta eksperimen yang didukung oleh masing-masing suku SEMF; jawaban: datar $B/A$ (volume), turun di ringan (permukaan), turun di berat (Coulomb), $N=Z$ ringan (asimetri), 4 inti oo stabil (pairing).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan terpadu Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi buku Menghubungkan uraian pada Bab 18 (Sintesis dan Transisi ke Model Shell (Buku 43)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menghafal lima suku sebagai deret matematika tanpa arti fisik.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Fenomena yang Dijawab Baik oleh Buku 42</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan nilai praktis abadi Model Tetes Cair dalam fisika nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kurva $B/A$, energi reaksi kasar, lembah kestabilan beta, parameter fisibilitas, serta energi GDR/GMR dijelaskan akurat [S2].</p>
  <h4>Poin bahasan</h4><p>(1) Menegaskan nilai praktis abadi Model Tetes Cair dalam fisika nuklir. (2) Besaran dan notasi inti: Skala ketepatan: $\pm 2\text{--}3$ MeV (3) Prosedur kerja dan verifikasi pada [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala ketepatan: $\pm 2\text{--}3$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar ini untuk memilih apakah proyek memerlukan tetes cair atau model lebih rumit [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika menghitung energi lepas fisi kasar (~200 MeV), ketelitian 2 MeV hanya galat 1%, sehingga SEMF sudah sangat memadai. Latihan: kapan SEMF gagal memberi jawaban kualitatif yang tepat?; jawaban: saat memprediksi bilangan magic, spin, dan momen magnetik inti.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kekuatan model Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Acuan akhir bagi mahasiswa Menghubungkan uraian pada Bab 18 (Sintesis dan Transisi ke Model Shell (Buku 43)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan model klasik hanya karena ada teori kuantum lebih maju.</p>
  </details>
  <details>
  <summary><h3>C. Lima Anomali Utama Pembuka Jalan Model Shell</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bukti kuat perlunya model partikel independen pada Buku 43.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Anomali: bilangan magic (2, 8, 20, 28, 50, 82, 126), lompatan $S_n/S_p$, energi $2_1^+$ tinggi di inti magic, momen kuadrupol nol, dan puncak residu massa [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Menyusun bukti kuat perlunya model partikel independen pada Buku 43. (2) Besaran dan notasi inti: Korelasi residu: $\Delta B\approx +10$ MeV di $^{208}$Pb (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Korelasi residu: $\Delta B\approx +10$ MeV di $^{208}$Pb.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan kelima anomali dengan konsep penutupan kulit kuantum [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Energi tingkat eksitasi pertama $2_1^+$ pada $^{208}$Pb melonjak hingga $2,6$ MeV dibanding $<0,1$ MeV pada tetangganya yang terdeformasi! Latihan: mengapa analogi elektron atom membantu memahami anomali tersebut?; jawaban: atom gas mulia (Z=2, 10, 18, 36...) menunjukkan kestabilan serupa akibat penutupan kulit.</p>
  <h4>Batas Cakupan</h4><p>Pengantar menuju Buku 43 tanpa mengambil alih materinya.</p>
  <h4>Keterkaitan</h4><p>Tautan erat ke Buku 43 Menghubungkan uraian pada Bab 18 (Sintesis dan Transisi ke Model Shell (Buku 43)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjelaskan bilangan magic dengan memodifikasi nilai $a_s$.</p>
  </details>
  <details>
  <summary><h3>D. Peta Hubungan Seri Struktur Inti: Buku 42, 43, dan 44</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kohesi trilogi Struktur Inti dan Model Nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Buku 42 (Tetes Cair/SEMF) $\to$ Buku 43 (Model Shell) $\to$ Buku 44 (Model Kolektif Rotasi/Vibrasi) [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Memastikan kohesi trilogi Struktur Inti dan Model Nuklir. (2) Besaran dan notasi inti: Makroskopik $\to$ Mikroskopik $\to$ Kolektif (3) Prosedur kerja dan verifikasi pada [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Makroskopik $\to$ Mikroskopik $\to$ Kolektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi input yang diwariskan Buku 42 ke kedua buku berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jari-jari $R_0 A^{1/3}$ dan kerapatan konstan diwariskan ke potensial shell (Buku 43), sedangkan parameter deformasi $\beta_2$ dan kekakuan $C_2$ menjadi dasar getaran/rotasi (Buku 44). Latihan: mengapa urutan belajar 42 $\to$ 43 $\to$ 44 paling efektif secara pedagogis?; jawaban: bergerak dari intuisi energi global menuju struktur kuantum.</p>
  <h4>Batas Cakupan</h4><p>Kohesi seri Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Penutup struktur lintas buku Menghubungkan uraian pada Bab 18 (Sintesis dan Transisi ke Model Shell (Buku 43)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari pita rotasi sebelum memahami energi deformasi.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Peta Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kompetensi akhir dan mengarahkan pembaca ke literatur klasik maupun modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca siap menerapkan SEMF untuk analisis energi ikat, kestabilan beta, dan energetika fisi secara mandiri [S1].</p>
  <h4>Poin bahasan</h4><p>(1) Merangkum kompetensi akhir dan mengarahkan pembaca ke literatur klasik maupun modern. (2) Besaran dan notasi inti: Rujukan utama: Krane [S1], Bertulani [S2], Ring & Schuck [S3] (3) Prosedur kerja dan verifikasi pada [S1], [S2], [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan utama: Krane [S1], Bertulani [S2], Ring & Schuck [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji akhir: rangkum seluruh sifat $^{208}$Pb yang dapat dan tidak dapat dijelaskan oleh tetes cair [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tetes cair menjelaskan $B\approx 1624$ MeV (hampir tepat) dan rasio $N/Z=1,54$, namun gagal menjelaskan ekstra $+12$ MeV stabilitas serta energi eksitasi pertamanya yang tinggi. Latihan: sebutkan langkah berikutnya dalam memahami $^{208}$Pb; jawaban: lanjut ke Buku 43 (Model Shell).</p>
  <h4>Batas Cakupan</h4><p>Penutup buku Berfokus pada cakupan Buku 42 tanpa mengambil alih materi bab atau buku lain yang dirujuk pada Batas Cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Selesai Menghubungkan uraian pada Bab 18 (Sintesis dan Transisi ke Model Shell (Buku 43)) dengan konsep prasyarat dan lanjutan dalam alur Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemahaman fisika nuklir tuntas hanya di SEMF.</p>
  </details>
</details>
