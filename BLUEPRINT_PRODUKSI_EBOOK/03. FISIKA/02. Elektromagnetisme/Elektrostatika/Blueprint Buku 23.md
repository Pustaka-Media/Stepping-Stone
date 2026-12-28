<h1>Metode Bayangan: Solusi Cerdas Masalah Batas</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Prinsip metode bayangan; contoh: muatan di atas bidang konduktor; muatan dalam bola konduktor berongga; energi interaksi; kasus dua bidang dan sudut konduktor; kombinasi dengan superposisi; kekuatan dan keterbatasan metode. TIDAK membahas elektrostatika elementer (milik Buku 18 sampai Buku 22 (Elektromagnetisme)), tidak membahas fisika numerik PDE (bidang 01 MATEMATIKA)</p>

<p><strong>Catatan Umum:</strong> Blueprint ini disusun dengan 18 bab dan 92 subbab terverifikasi, menggunakan satuan SI konsisten, angka perhitungan teruji Python, serta 5 rujukan primer otoritatif ([S-1]–[S-5]) pada Subbab 18.E. Seluruh subbab mengikuti urutan delapan label Brief standar.</p>

<details>
<summary><h2>Bab 1: Landasan Teoretis: Persamaan Laplace, Poisson, dan Teorema Keunikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan fondasi matematis yang melegitimasi metode bayangan tanpa mengulang materi elektrostatika elementer dari Buku 18–22: persamaan Poisson/Laplace, kondisi batas Dirichlet dan Neumann, serta Teorema Keunikan Pertama dan Kedua.</p>
  <details>
  <summary><h3>A. Kedudukan Metode Bayangan dalam Elektrostatika dan Batas Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peran metode bayangan sebagai teknik analitis masalah nilai batas serta demarkasinya dari Buku 18–22 dan metode numerik PDE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan metode bayangan digunakan ketika distribusi muatan permukaan konduktor belum diketahui sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Posisi Buku 23 dalam rumpun Elektrostatika; perbedaan masalah sumber diketahui (Hukum Coulomb langsung) vs masalah syarat batas (potensial konduktor diketahui); batas terhadap Buku 18–22 dan bidang 01 Matematika (PDE numerik).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai batas (boundary value problem), potensial skalar $V(\mathbf{r})$, distribusi muatan terinduksi $\sigma(\mathbf{r})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur umum: identifikasi domain fisik $\Omega$ → periksa syarat batas $\partial\Omega$ → tempatkan muatan bayangan *di luar* $\Omega$ → cocokkan syarat batas → klaim keunikan solusi [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan titik di depan bidang konduktor berpotensial nol tidak bisa dihitung dengan Hukum Coulomb langsung karena sebaran elektron permukaan belum diketahui. Latihan: bedakan 2 soal yang cukup memakai superposisi langsung vs 2 soal yang membutuhkan metode bayangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan Hukum Coulomb atau Hukum Gauss dasar (milik Buku 18–22) dan tidak membahas diskritisasi FDM/FEM (bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju kondisi batas (Subbab 1.B) dan teorema keunikan (Subbab 1.C–D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan bayangan adalah muatan fisik nyata yang ada di dalam konduktor.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Poisson, Laplace, dan Jenis Kondisi Batas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan diferensial pengatur potensial elektrostatik dan klasifikasi kondisi batas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan domain Poisson dari domain Laplace serta menuliskan kondisi batas Dirichlet, Neumann, dan campuran.</p>
  <h4>Poin bahasan</h4><p>Persamaan Poisson $\nabla^2 V = -\rho/\varepsilon_0$; persamaan Laplace $\nabla^2 V = 0$ pada daerah bebas muatan; kondisi batas Dirichlet ($V$ ditentukan pada $\partial\Omega$) dan Neumann ($\partial V/\partial n$ ditentukan pada $\partial\Omega$) [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Laplacian $\nabla^2$, kerapatan muatan volume $\rho$ ($\text{C/m}^3$), permitivitas vakum $\varepsilon_0 = 8{,}854 \times 10^{-12}\text{ F/m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan medan-potensial $\mathbf{E} = -\nabla V$ dan hukum Gauss $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ menghasilkan $\nabla^2 V = -\rho/\varepsilon_0$. Pada konduktor berpotensial tetap $V_0$, berlaku syarat Dirichlet $V|_{\partial\Omega} = V_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ruang setengah $z > 0$ dengan satu muatan titik $q$ di $(0,0,d)$, potensial memenuhi $\nabla^2 V = -\frac{q}{\varepsilon_0}\delta(\mathbf{r}-d\hat{\mathbf{z}})$ dan syarat batas $V(x,y,0) = 0$. Latihan: identifikasi apakah muatan total tetap pada konduktor terisolasi termasuk syarat Dirichlet atau Neumann global.</p>
  <h4>Batas Cakupan</h4><p>Hanya elektrostatika linear vakum/dielektrik isotropik; tidak membahas medan berubah waktu (elektrodinamika penuh).</p>
  <h4>Keterkaitan</h4><p>Mendasari pembuktian Teorema Keunikan pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyalahgunakan persamaan Laplace $\nabla^2 V = 0$ di titik lokasi muatan titik fisik $q$.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Keunikan Pertama (Kondisi Batas Dirichlet)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika potensial diketahui pada seluruh batas domain dan distribusi muatan di dalam domain tetap, solusinya tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti identitas Green untuk Teorema Keunikan Pertama pada domain tertutup.</p>
  <h4>Poin bahasan</h4><p>Asumsi dua solusi $V_1$ dan $V_2$; fungsi selisih $V_3 = V_1 - V_2$ yang memenuhi $\nabla^2 V_3 = 0$ dan $V_3|_{\partial\Omega} = 0$; pemakaian teorema divergensi untuk membuktikan $\mathbf{E}_3 = 0$ dan $V_3 = 0$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial selisih $V_3$, teorema divergensi Gauss, kondisi batas tak-hingga ($V \to 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: $\nabla\cdot(V_3\nabla V_3) = V_3\nabla^2 V_3 + |\nabla V_3|^2 = |\nabla V_3|^2$. Integrasi volume memberi $\int_\Omega |\nabla V_3|^2 d\tau = \oint_{\partial\Omega} V_3 \nabla V_3 \cdot d\mathbf{a} = 0$, sehingga $\nabla V_3 = 0$ dan $V_3 = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk domain tak terbatas $z > 0$, syarat batas tambahan $V \to 0$ saat $r \to \infty$ menjamin integral permukaan di setengah bola tak-hingga bernilai nol. Latihan: jelaskan bagian bukti mana yang gagal jika syarat di tak-hingga tidak dipenuhi.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ruang elektrostatik linear dan domain terbatas atau potensial meluruh minimal $1/r$ di tak-hingga.</p>
  <h4>Keterkaitan</h4><p>Merupakan legitimasi matematis utama di balik seluruh trik metode bayangan Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode bayangan hanyalah aproksimasi padahal solusinya eksak di dalam domain fisik $\Omega$.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Keunikan Kedua (Konduktor dengan Muatan Total Tertentu)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas keunikan solusi untuk kasus konduktor terisolasi yang diketahui muatan totalnya $Q_i$, bukan potensialnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan keunikan medan listrik $\mathbf{E}$ ketika $\rho$ di ruang dan muatan total $Q_i$ tiap konduktor diketahui.</p>
  <h4>Poin bahasan</h4><p>Konduktor terisolasi ekuipotensial ($V_3$ konstan di tiap permukaan $S_i$); hukum Gauss memberi $\oint_{S_i} \mathbf{E}_3 \cdot d\mathbf{a} = 0$; integral permukaan $\sum_i V_{3i} \oint_{S_i} \mathbf{E}_3 \cdot d\mathbf{a} = 0$ [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktor terisolasi, muatan total $Q_i$, ekuipotensial permukaan $V_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas kunci: $\int_\Omega |\mathbf{E}_3|^2 d\tau = -\oint_{\partial\Omega} V_3 \mathbf{E}_3 \cdot d\mathbf{a} = -\sum_i V_{3i} (Q_{1i} - Q_{2i})/\varepsilon_0 = 0$, maka $\mathbf{E}_1 = \mathbf{E}_2$ di seluruh domain [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah bola konduktor terisolasi netral ($Q_{\text{tot}} = 0$) diletakkan dekat muatan $q$, kita cukup menambahkan satu muatan bayangan kedua di pusat bola agar jumlah total muatan bayangan di dalam bola tepat nol. Latihan: buktikan bahwa penambahan muatan konstanta di pusat bola tidak merusak ekuipotensial permukaan bola.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kasus konduktor ideal dalam kesetimbangan elektrostatik.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 5 (bola konduktor terisolasi dan berpotensial tetap $V_0$).</p>
  <h4>Kesalahan umum</h4><p>Mengira muatan total induksi pada konduktor terisolasi otomatis sama dengan kasus konduktor dibumikan.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Kerja dan Aturan Emas Penempatan Muatan Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prosedur sistematis agar metode bayangan selalu valid dan tidak pernah melanggar persamaan Poisson di daerah fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua syarat mutlak validitas muatan bayangan: lokasi di luar domain fisik dan kesesuaian syarat batas.</p>
  <h4>Poin bahasan</h4><p>Analogi cermin optik sebagai intuisi awal; larangan mutlak menaruh muatan bayangan di dalam domain $\Omega$ (karena mengubah $\rho$ fisik); keabsahan menghitung $\mathbf{E}$ dan $\sigma$ dari potensial bayangan hanya di dalam $\Omega$ dan pada $\partial\Omega$ [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Domain fisik $\Omega$, domain bayangan $\Omega'$, validitas lokal potensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua syarat wajib: (1) seluruh muatan bayangan $q'_j$ harus berada strictly di luar $\Omega$; (2) potensial gabungan $V = V_{\text{nyata}} + V_{\text{bayangan}}$ memenuhi semua syarat batas pada $\partial\Omega$ dan di tak-hingga [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ruang $z > 0$ di atas bidang logam $z = 0$, muatan bayangan $q' = -q$ wajib berada di $z = -d < 0$ (di luar domain fisik). Latihan: berikan contoh kesalahan penempatan bayangan di $z > 0$ dan jelaskan mengapa melanggar persamaan Poisson.</p>
  <h4>Batas Cakupan</h4><p>Prinsip konseptual umum; penerapan spesifik per geometri dikembangkan di Bab 2–15.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi setiap konfigurasi geometri sepanjang buku.</p>
  <h4>Kesalahan umum</h4><p>Mencari medan listrik di *dalam* konduktor ($z < 0$) menggunakan rumus potensial bayangan, yang seharusnya bernilai nol secara fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Muatan Titik di Atas Bidang Konduktor Tak-Berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas masalah kanonik metode bayangan: muatan titik $q$ pada jarak $d$ di atas bidang konduktor dibumikan, mencakup potensial, medan listrik, rapat muatan permukaan terinduksi, gaya tarik, dan usaha elektrostatik.</p>
  <details>
  <summary><h3>A. Konstruksi Solusi Potensial untuk Muatan di Atas Bidang Dibumikan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun potensial total pada ruang setengah $z > 0$ menggunakan satu muatan bayangan $-q$ di $-d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi potensial $V(x,y,z)$ dan memverifikasi syarat batas $V(x,y,0) = 0$ serta $V \to 0$ di tak-hingga.</p>
  <h4>Poin bahasan</h4><p>Geometri muatan nyata $+q$ di $(0,0,d)$ dan bayangan $-q$ di $(0,0,-d)$; pembuktian aljabar simetri pada bidang $z=0$; penggambaran bidang ekuipotensial dan kurva medan [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Coulomb $k = \frac{1}{4\pi\varepsilon_0} \approx 8{,}988 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$, jarak $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial untuk $z \ge 0$: $V(x,y,z) = \frac{1}{4\pi\varepsilon_0}\left[\frac{q}{\sqrt{x^2+y^2+(z-d)^2}} - \frac{q}{\sqrt{x^2+y^2+(z+d)^2}}\right]$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $z = 0$, kedua penyebut bernilai sama $\sqrt{x^2+y^2+d^2}$ sehingga $V(x,y,0) = 0$ eksak untuk setiap $(x,y)$. Latihan: tunjukkan bahwa untuk $r \gg d$, potensial mendekati potensial dipol listrik $p = 2qd$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $z \ge 0$ pada bidang datar ideal tak-berhingga; untuk $z < 0$ berlaku $V = 0$ (di dalam konduktor).</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan dasar bagi sistem dua bidang (Bab 7) dan sudut konduktor (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus potensial ini untuk menghitung medan listrik pada $z < 0$.</p>
  </details>
  <details>
  <summary><h3>B. Medan Listrik dan Tegak Lurusnya Garis Medan di Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen medan $\mathbf{E} = -\nabla V$ dan membuktikan komponen tangensial lenyap pada permukaan konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan komponen $E_x, E_y, E_z$ di ruang setengah atas dan mengevaluasi medan tepat di permukaan $z = 0^+$.</p>
  <h4>Poin bahasan</h4><p>Turunan parsial potensial; pembuktian $E_x(x,y,0^+) = E_y(x,y,0^+) = 0$; ekspresi medan normal $E_z(x,y,0^+)$ yang mengarah masuk ke konduktor untuk $q > 0$ [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen medan $(E_x, E_y, E_z)$, jarak radial silinder $\rho = \sqrt{x^2+y^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepat di atas bidang ($z = 0^+$): $E_z(\rho, 0^+) = -\frac{qd}{2\pi\varepsilon_0 (\rho^2 + d^2)^{3/2}}$ dan $E_\rho(\rho, 0^+) = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $q = 2{,}0\text{ nC}$ dan $d = 0{,}10\text{ m}$, medan tepat di bawah muatan ($\rho = 0$) sebesar $|E_z| = \frac{q}{2\pi\varepsilon_0 d^2} = 3{,}595\text{ kN/C}$ mengarah ke $-\hat{\mathbf{z}}$. Latihan: hitung besar medan di $(\rho = d, z = 0^+)$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bidang konduktor sempurna tanpa efek kekasaran permukaan mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai menghitung rapat muatan induksi pada Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 dari kontribusi gabungan muatan nyata dan bayangan saat mengevaluasi $E_z$ di $z = 0^+$.</p>
  </details>
  <details>
  <summary><h3>C. Rapat Muatan Permukaan Terinduksi dan Muatan Total</h3></summary>
  <p><strong>Catatan:</strong> Menemukan distribusi nyata elektron/muatan pada permukaan konduktor dan membuktikan totalnya tepat $-q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat muatan $\sigma(\rho)$ pada titik tertentu dan mengintegrasikannya di seluruh bidang $z=0$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\sigma = \varepsilon_0 E_n = -\varepsilon_0 \left.\frac{\partial V}{\partial z}\right|_{z=0^+}$; puncak rapat muatan tepat di bawah $q$; peluruhan asimtotik $\sigma \propto \rho^{-3}$; integrasi polar $\int_0^\infty \sigma(\rho) 2\pi\rho\,d\rho = -q$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat muatan permukaan $\sigma(\rho)$ ($\text{C/m}^2$), muatan induksi total $Q_{\text{ind}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak: $\sigma(\rho) = -\frac{qd}{2\pi(\rho^2 + d^2)^{3/2}}$ [S-1]. Nilai puncak di $\rho=0$: $\sigma(0) = -\frac{q}{2\pi d^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $q = 2{,}0\text{ nC}$ dan $d = 0{,}10\text{ m}$, $\sigma(0) = -31{,}831\text{ nC/m}^2$ dan $\sigma(d) = -11{,}254\text{ nC/m}^2$ (sekitar 35,4% nilai puncak). Integrasi luas penuh menghasilkan $Q_{\text{ind}} = -2{,}0\text{ nC}$. Latihan: hitung fraksi muatan induksi yang berada di dalam lingkaran berjari-jari $\rho = d$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bidang konduktor datar ideal tak-berhingga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konsep perisai elektrostatik (screening) pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira muatan induksi tersebar seragam di permukaan bidang logam.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Elektrostatik pada Muatan Nyata dan pada Bidang Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya tarik antara muatan titik dan permukaan logam melalui dua metode: muatan bayangan dan tekanan Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya tarik $F$ baik dari gaya Coulomb dengan $-q$ maupun integrasi $\frac{\sigma^2}{2\varepsilon_0}$ pada bidang.</p>
  <h4>Poin bahasan</h4><p>Gaya tarik terhadap muatan nyata di $(0,0,d)$ akibat medan bayangan di $(0,0,-d)$; kesetaraan hasil dengan integrasi tekanan elektrostatik $\int \frac{\sigma^2}{2\varepsilon_0} dA$ di seluruh bidang $z=0$ (uji konsistensi Hukum III Newton) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tarik $F$ (N), tekanan elektrostatik $p_e = \frac{\sigma^2}{2\varepsilon_0}$ ($\text{N/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus gaya: $\mathbf{F} = -\frac{1}{4\pi\varepsilon_0}\frac{q^2}{(2d)^2}\hat{\mathbf{z}} = -\frac{kq^2}{4d^2}\hat{\mathbf{z}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $q = 2{,}0\text{ nC}$ dan $d = 0{,}10\text{ m}$, $F = -\frac{8{,}988\times 10^9 (4\times 10^{-18})}{4(0{,}01)} = -0{,}899\ \mu\text{N}$ (tarik menuju bidang). Latihan: buktikan secara analitis bahwa $\int_0^\infty \frac{\sigma^2(\rho)}{2\varepsilon_0} 2\pi\rho\,d\rho = \frac{kq^2}{4d^2}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi muatan titik tidak menyentuh bidang ($d > 0$) dan tidak mempertimbangkan gaya image-force kuantum pada skala nanometer.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembahasan kesalahan klasik faktor $\frac{1}{2}$ energi pada Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak $d$ alih-alih $2d$ di penyebut gaya tarik Coulomb antara muatan dan bayangannya.</p>
  </details>
  <details>
  <summary><h3>E. Energi Elektrostatik dan Paradoks Faktor Setengah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam mengapa energi interaksi sistem muatan-bidang adalah setengah dari energi pasangan dua muatan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung usaha $W$ membawa muatan dari $\infty$ ke $d$ serta menjelaskan asal faktor $\frac{1}{2}$.</p>
  <h4>Poin bahasan</h4><p>Integrasi kerja $\int_\infty^d F_{\text{ext}}\,dz$; perbandingan dengan energi pasangan bebas $\frac{1}{4\pi\varepsilon_0}\frac{q(-q)}{2d}$; penjelasan fisis bahwa medan hanya ada di separuh ruang ($z > 0$), sehingga energi total medan $W = \frac{\varepsilon_0}{2}\int_{z>0} E^2 d\tau$ bernilai separuhnya [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi elektrostatik $W$ (J), kerapatan energi medan $u_e = \frac{1}{2}\varepsilon_0 E^2$ ($\text{J/m}^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus energi: $W = -\frac{1}{4\pi\varepsilon_0}\frac{q^2}{4d} = -\frac{kq^2}{4d}$ [S-1] (setengah dari $-\frac{kq^2}{2d}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $q = 2{,}0\text{ nC}$ dan $d = 0{,}10\text{ m}$, $W = -\frac{8{,}988\times 10^9 (4\times 10^{-18})}{0{,}40} = -0{,}090\ \mu\text{J}$. Latihan: hitung usaha eksternal yang diperlukan untuk menarik muatan dari $d = 0{,}10\text{ m}$ ke $d = 0{,}20\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Menghiraukan energi diri (self-energy) muatan titik yang bernilai tetap/konstan.</p>
  <h4>Keterkaitan</h4><p>Prinsip faktor $\frac{1}{2}$ ini dipakai ulang pada energi bola (Bab 4) dan sudut konduktor (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai rumus energi potensial dua muatan titik nyata $-\frac{kq^2}{2d}$ sehingga energi terhitung dua kali lipat terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Distribusi Muatan Kontinu dan Multipol di Atas Bidang Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas metode bayangan bidang datar dari muatan titik tunggal ke muatan garis lurus, dipol listrik dengan orientasi sembarang, serta muatan cincin dan keping.</p>
  <details>
  <summary><h3>A. Muatan Garis Lurus Sejajar Bidang Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Membangun solusi potensial untuk kawat bermuatan seragam $\lambda$ yang sejajar bidang konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan potensial logaritmik, medan permukaan, dan gaya per satuan panjang pada kawat sejajar bidang.</p>
  <h4>Poin bahasan</h4><p>Konstruksi kawat bayangan $-\lambda$ pada jarak $d$ di bawah bidang; potensial $V(x,z)$; profil bidang ekuipotensial berbentuk silinder lingkar (lingkaran Apollonius) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan linier $\lambda$ ($\text{C/m}$), jarak $d$, gaya per satuan panjang $f$ ($\text{N/m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial: $V(x,z) = \frac{\lambda}{4\pi\varepsilon_0}\ln\left(\frac{x^2+(z+d)^2}{x^2+(z-d)^2}\right)$. Gaya tarik per meter: $f = -\frac{\lambda^2}{4\pi\varepsilon_0(2d)}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel tegangan tinggi horizontal setinggi $d = 10\text{ m}$ dengan $\lambda = 5\ \mu\text{C/m}$ mengalami gaya tarik ke tanah sebesar $f = \frac{8{,}988\times 10^9 (25\times 10^{-12})}{20} = 0{,}0112\text{ N/m}$. Latihan: hitung rapat muatan permukaan $\sigma(x)$ tepat di bawah kawat.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kawat tipis tak-berhingga sejajar tanah datar konduktor ideal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan kapasitansi saluran transmisi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus muatan titik $1/r$ untuk menghitung gaya pada kawat panjang.</p>
  </details>
  <details>
  <summary><h3>B. Muatan Garis Miring dan Orientasi Sembarang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan refleksi cermin geometri pada garis bermuatan yang membentuk sudut $\theta$ terhadap bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lokasi bayangan garis miring serta memahami simetri refleksi komponen vektor.</p>
  <h4>Poin bahasan</h4><p>Refleksi tiap elemen $dq = \lambda\,dl$ ke titik cerminnya terhadap $z=0$; komponen garis tegak lurus dan sejajar; integrasi potensial dan pengecekan $V=0$ pada seluruh bidang [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen panjang $dl$, sudut kemiringan $\theta$, matriks refleksi cermin terhadap bidang $xy$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap titik $(x,y,z)$ pada kawat nyata dicerminkan ke $(x,y,-z)$ dengan kerapatan muatan $-\lambda$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang bermuatan sepanjang $L$ yang berdiri tegak lurus mulai $z = d$ hingga $z = d + L$ memiliki bayangan $-\lambda$ dari $z = -d$ hingga $z = -(d+L)$. Latihan: hitung potensial di sumbu $z$ untuk batang vertikal tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan efek ujung tajam konduktor jika batang menyentuh bidang ($d=0$).</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi superposisi untuk dipol miring pada Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda komponen koordinat $x$ dan $y$ ikut menjadi negatif saat melakukan refleksi terhadap bidang $z=0$.</p>
  </details>
  <details>
  <summary><h3>C. Dipol Listrik Tegak Lurus dan Sejajar Bidang Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis orientasi bayangan dipol listrik yang memiliki aturan tanda berbeda untuk komponen normal dan tangensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan momen dipol bayangan $\mathbf{p}'$ untuk orientasi tegak lurus, sejajar, dan sembarang.</p>
  <h4>Poin bahasan</h4><p>Dipol normal $+p\hat{\mathbf{z}}$ → bayangan $+p\hat{\mathbf{z}}$ (searah!); dipol paralel $+p\hat{\mathbf{x}}$ → bayangan $-p\hat{\mathbf{x}}$ (berlawanan!); gaya dan torsi penyearah (aligning torque) pada dipol miring [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipol $\mathbf{p} = q\mathbf{s}$ ($\text{C}\cdot\text{m}$), torsi $\boldsymbol{\tau} = \mathbf{p} \times \mathbf{E}'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan bayangan dipol: untuk $\mathbf{p} = (p_x, p_y, p_z)$, dipol bayangan adalah $\mathbf{p}' = (-p_x, -p_y, +p_z)$ [S-4]. Energi interaksi: $W = -\frac{p^2}{64\pi\varepsilon_0 d^3}(1 + \cos^2\theta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dipol tegak lurus ($\theta = 0$) ditarik ke bidang dengan gaya dua kali lebih kuat dibanding dipol sejajar ($\theta = 90^\circ$) pada jarak sama; akibatnya dipol bebas cenderung berputar tegak lurus bidang. Latihan: buktikan aturan tanda $\mathbf{p}' = (-p_x, -p_y, +p_z)$ dari dua muatan titik $+q$ dan $-q$ terpisah jarak sangat kecil $s$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi dipol titik ($s \ll d$); tidak membahas efek polarisasi kuantum Van der Waals.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam pemodelan molekul polar teradsorpsi pada permukaan logam (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh komponen vektor dipol berbalik tanda saat dicerminkan pada bidang konduktor.</p>
  </details>
  <details>
  <summary><h3>D. Cincin Bermuatan dan Keping Datar di Atas Bidang Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Memperluas superposisi bayangan untuk distribusi muatan melingkar simetris aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung potensial pada sumbu simetri dan gaya tarik cincin bermuatan $Q$ berjari-jari $R$ sejajar bidang.</p>
  <h4>Poin bahasan</h4><p>Cincin nyata di $z = d$ dan cincin bayangan $-Q$ di $z = -d$; potensial sumbu $z$; gaya total cincin dengan integrasi kontribusi normal elemen cincin [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari cincin $R$, muatan total $Q$, sudut $\phi$, kerapatan muatan $\lambda = Q/(2\pi R)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial pada sumbu $z$: $V(0,0,z) = \frac{Q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{R^2+(z-d)^2}} - \frac{1}{\sqrt{R^2+(z+d)^2}}\right]$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $R \ll d$, ekspansi binomial mengembalikan hasil muatan titik $V \approx \frac{Qd}{2\pi\varepsilon_0 z^2}$. Saat $R \gg d$, gaya mendekati pelat kapasitor sejajar. Latihan: tuliskan integral gaya tarik cincin terhadap bidang bayangannya.</p>
  <h4>Batas Cakupan</h4><p>Potensial di luar sumbu memerlukan integral eliptik lengkap (dibahas kualitatif).</p>
  <h4>Keterkaitan</h4><p>Menguji transisi mulus dari batas muatan titik ($R \ll d$) ke batas pelat sejajar ($R \gg d$).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan gaya antara pusat cincin nyata dan pusat cincin bayangan secara langsung seolah keduanya muatan titik.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Muatan Induksi dan Pengecekan Batas Asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keandalan solusi bayangan distribusi kontinu melalui uji limit fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keabsahan rumus distribusi kontinu menggunakan batas $d \to 0$ dan $d \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Prinsip pemeriksaan konsistensi batas (limiting cases): medan sangat dekat bidang ($d \to 0$) vs sangat jauh ($d \to \infty$); pengecekan muatan total terinduksi $Q_{\text{ind}} = -Q_{\text{nyata}}$ [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji limit asimtotik, konservasi muatan induksi, ekspansi multipol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat integral batas: untuk setiap distribusi muatan terbatas di $z > 0$, $\int_{\mathbb{R}^2} \sigma(x,y)\,dx\,dy = -\int_{z>0} \rho(\mathbf{r})\,d\tau$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah muatan $Q$ terbagi atas cincin dan titik di pusatnya tetap menghasilkan muatan induksi total tepat $-Q$ pada bidang dibumikan. Latihan: cek limit $d \gg R$ untuk energi interaksi dipol di atas bidang.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi analitis konseptual; tidak membahas simulasi numerik integral eliptik.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok geometri bidang datar tunggal sebelum masuk ke bola konduktor (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa batas asimtotik setelah menurunkan rumus integral yang panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Muatan Titik di Luar Bola Konduktor Dibumikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan inversi geometris bola untuk menyelesaikan masalah klasik muatan titik $q$ di luar bola konduktor dibumikan berjari-jari $R$, menurunkan besar dan posisi muatan bayangan, rapat muatan permukaan, gaya, serta energi.</p>
  <details>
  <summary><h3>A. Prinsip Inversi Bola dan Penurunan Besar serta Posisi Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu muatan bayangan $q'$ di titik inversi tepat membuat seluruh permukaan bola $r=R$ berpotensial nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $q' = -\frac{R}{a}q$ dan $b = \frac{R^2}{a}$ langsung dari syarat $V(R,\theta) = 0$.</p>
  <h4>Poin bahasan</h4><p>Geometri muatan $q$ di sumbu $z$ pada jarak $a > R$; pencocokan potensial untuk sudut sembarang $\theta$ (tidak hanya sumbu $z$); konsep titik inversi dalam geometri bola [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari bola $R$, jarak muatan $a$, muatan bayangan $q'$, jarak bayangan $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat $V(R,\theta) = 0$ untuk semua $\theta$ menuntut $\frac{q}{\sqrt{R^2+a^2-2Ra\cos\theta}} + \frac{q'}{\sqrt{R^2+b^2-2Rb\cos\theta}} = 0$. Ini dipenuhi eksak oleh $q' = -\frac{R}{a}q$ dan $b = \frac{R^2}{a}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: bola $R = 0{,}05\text{ m}$ dan muatan $q = 2{,}0\text{ nC}$ di $a = 0{,}15\text{ m}$ menghasilkan $q' = -\frac{0{,}05}{0{,}15}(2{,}0) = -0{,}667\text{ nC}$ pada $b = \frac{0{,}05^2}{0{,}15} = 0{,}0167\text{ m} = 1{,}67\text{ cm}$ dari pusat bola. Latihan: cek apakah $b < R$ selalu berlaku ketika $a > R$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk domain luar bola $r \ge R$ dengan syarat $V(R,\theta) = 0$ (dibumikan).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi bola terisolasi (Bab 5) dan rongga bola (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira besar muatan bayangan di dalam bola sama dengan $-q$ seperti pada bidang datar.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Total di Luar Bola dalam Koordinat Bola</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan ekspresi potensial $V(r,\theta)$ untuk seluruh ruang $r \ge R$ dan memverifikasi limit $r \to \infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi potensial di titik luar sembarang dan menguji keluruhan menuju nol saat $r \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $q'$ dan $b$ ke hukum superposisi; perilaku asimtotik monopole saat $r \gg a$ (didominasi $q + q' = q(1 - R/a) \neq 0$!); visualisasi permukaan ekuipotensial dekat dan jauh [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat bola $(r,\theta)$, potensial $V(r,\theta)$, muatan netto efektif $q + q'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus potensial ($r \ge R$): $V(r,\theta) = \frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{r^2+a^2-2ra\cos\theta}} - \frac{R/a}{\sqrt{r^2+(R^2/a)^2-2r(R^2/a)\cos\theta}}\right]$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jauh dari bola ($r \gg a$), medan terlihat seperti muatan titik tunggal sebesar $q_{\text{eff}} = q(1 - R/a)$. Untuk $R = 0{,}05\text{ m}, a = 0{,}15\text{ m}$, $q_{\text{eff}} = +1{,}333\text{ nC}$. Latihan: verifikasi langsung dengan substitusi $r = R$ dan $\theta = \pi/2$ bahwa $V = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak valid untuk $r < R$ karena secara fisik medan di dalam konduktor adalah nol.</p>
  <h4>Keterkaitan</h4><p>Mendasari turunan medan normal dan $\sigma(\theta)$ di Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan total induksi pada bola dibumikan selalu $-q$ padahal nilainya hanya $-\frac{R}{a}q$.</p>
  </details>
  <details>
  <summary><h3>C. Rapat Muatan Permukaan Terinduksi pada Bola Dibumikan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sebaran muatan $\sigma(\theta)$ sebagai fungsi sudut kutub dari arah muatan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat muatan induksi di titik terdekat ($\theta=0$) dan terjauh ($\theta=\pi$) pada bola.</p>
  <h4>Poin bahasan</h4><p>Turunan radial $E_r = -\left.\frac{\partial V}{\partial r}\right|_{r=R^+}$; bentuk kompak $\sigma(\theta)$; konsentrasi muatan maksimum di kutub terdekat $\theta=0$; pembuktian integral total $\int \sigma\,dA = q' = -\frac{R}{a}q$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kutub $\theta$, rapat muatan $\sigma(\theta)$ ($\text{C/m}^2$), elemen luas $2\pi R^2\sin\theta\,d\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak: $\sigma(\theta) = -\frac{q}{4\pi R}\frac{a^2 - R^2}{(R^2 + a^2 - 2Ra\cos\theta)^{3/2}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\theta = 0$ (menghadap $q$), $\sigma(0) = -\frac{q(a+R)}{4\pi R(a-R)^2}$; pada $\theta = \pi$ (belakang bola), $\sigma(\pi) = -\frac{q(a-R)}{4\pi R(a+R)^2}$ (seluruh permukaan bermuatan berlawanan tanda dengan $q$). Latihan: hitung rasio $\sigma(0)/\sigma(\pi)$ ketika $a = 3R$.</p>
  <h4>Batas Cakupan</h4><p>Bola konduktor dibumikan ideal; untuk bola terisolasi netral akan ada suku tambahan seragam (Bab 5).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengujian batas bidang datar pada Subbab 4.F.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisi belakang bola dibumikan bermuatan sama tanda dengan $q$ (yang sebenarnya hanya terjadi pada bola terisolasi netral).</p>
  </details>
  <details>
  <summary><h3>D. Gaya Tarik Elektrostatik pada Muatan Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya tarik antara muatan titik $q$ dan bola dibumikan serta menguji limit $a \to R$ dan $a \gg R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi gaya tarik $F(a)$ baik secara analitis maupun numerik.</p>
  <h4>Poin bahasan</h4><p>Interaksi Coulomb antara $q$ di $a$ dan $q' = -Rq/a$ di $b = R^2/a$; jarak pisah efektif $a - b = (a^2 - R^2)/a$; peluruhan jarak jauh $F \propto a^{-3}$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah efektif $a - b$, gaya tarik $F$ (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus gaya: $\mathbf{F} = -\frac{q^2}{4\pi\varepsilon_0}\frac{Ra}{(a^2 - R^2)^2}\hat{\mathbf{z}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: dengan $q = 2{,}0\text{ nC}$, $R = 0{,}05\text{ m}$, $a = 0{,}15\text{ m}$: $F = -\frac{8{,}988\times 10^9 (4\times 10^{-18})(0{,}05)(0{,}15)}{(0{,}0225 - 0{,}0025)^2} = -0{,}674\ \mu\text{N}$. Latihan: hitung gaya ketika $a$ mendekati $0{,}06\text{ m}$ (jarak $d = 1\text{ cm}$ dari permukaan bola).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $a > R$; saat $a \to R^+$, gaya divergen seperti $(a-R)^{-2}$ menuju batas bidang datar.</p>
  <h4>Keterkaitan</h4><p>Membandingkan efisiensi gaya tarik terhadap kasus bidang datar (Bab 2.D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak $a$ alih-alih $a - b$ saat menerapkan Hukum Coulomb antara $q$ dan $q'$.</p>
  </details>
  <details>
  <summary><h3>E. Energi Interaksi Muatan dan Bola Dibumikan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kerja yang diperlukan untuk memindahkan muatan dari tak-hingga ke posisi $a$ di luar bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegralkan gaya tarik bola dibumikan dan memverifikasi faktor $\frac{1}{2}$ energi induksi.</p>
  <h4>Poin bahasan</h4><p>Integrasi $W = \int_\infty^a F_{\text{ext}}\,dr$; konsistensi dengan $W = \frac{1}{2} q V'(a)$ di mana $V'(a) = \frac{q'}{4\pi\varepsilon_0(a-b)}$ [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Usaha elektrostatik $W$ (J), potensial bayangan $V'(a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak: $W = -\frac{q^2}{4\pi\varepsilon_0}\frac{R}{2(a^2 - R^2)} = -\frac{kq^2 R}{2(a^2 - R^2)}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $q = 2{,}0\text{ nC}$, $R = 0{,}05\text{ m}$, $a = 0{,}15\text{ m}$, diperoleh $W = -\frac{8{,}988\times 10^9 (4\times 10^{-18})(0{,}05)}{2(0{,}02)} = -0{,}045\ \mu\text{J}$. Latihan: buktikan bahwa $-\frac{dW}{da}$ tepat mengembalikan rumus gaya $F(a)$ di Subbab 4.D.</p>
  <h4>Batas Cakupan</h4><p>Energi diri muatan titik konstan diabaikan.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menganalisis perangkap energi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 di penyebut energi sehingga nilai $W$ terhitung dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>F. Uji Batas Geometri Bola Besar ($R \to \infty$) Menuju Bidang Datar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan rumus bola dibumikan tepat mereduksi menjadi hasil bidang datar (Bab 2) ketika kelengkungan menghilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan ekspansi aljabar $a = R + d$ dengan $d \ll R$ untuk $q'$, $b$, $F$, dan $W$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $a = R + d$; limit $q' \to -q$; jarak dari permukaan $R - b \to d$; reduksi $F \to -\frac{kq^2}{4d^2}$ dan $W \to -\frac{kq^2}{4d}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak dari permukaan $d = a - R$, parameter kecil $d/R \ll 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi orde pertama: $a^2 - R^2 = (a-R)(a+R) = d(2R + d) \approx 2Rd$, sehingga $F \approx -\frac{kq^2 R^2}{(2Rd)^2} = -\frac{kq^2}{4d^2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bola berjari-jari $R = 10\text{ m}$ dan muatan berjarak $d = 0{,}10\text{ m}$ ($d/R = 0{,}01$), hasil bola berbeda kurang dari 1% dari rumus bidang datar tak-berhingga. Latihan: turunkan limit yang sama untuk rapat muatan puncak $\sigma(0)$.</p>
  <h4>Batas Cakupan</h4><p>Validasi aljabar limit klasik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara utuh Bab 2 (bidang datar) dan Bab 4 (bola dibumikan).</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit $R \to \infty$ dengan $a$ tetap konstan, yang secara fisik mustahil karena muatan harus berada di luar bola.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bola Konduktor Terisolasi dan Berpotensial Tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas solusi inversi bola dengan menambahkan satu muatan bayangan kedua tepat di pusat bola guna menangani bola terisolasi bermuatan $Q$ maupun bola yang dijaga pada potensial tetap $V_0$.</p>
  <details>
  <summary><h3>A. Superposisi Muatan Bayangan Kedua di Pusat Bola</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa penambahan muatan sembarang $q_0$ di pusat bola tidak mengganggu bentuk ekuipotensial permukaan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan superposisi muatan inversi ($q'$ di $b$) dan muatan pusat ($q_0$ di $r=0$) untuk membentuk potensial konstan $V_0$ di permukaan bola.</p>
  <h4>Poin bahasan</h4><p>Sifat bola berpusat di titik asal: muatan $q_0$ di $r=0$ menghasilkan potensial konstan $\frac{q_0}{4\pi\varepsilon_0 R}$ di seluruh permukaan $r=R$; pemenuhan Teorema Keunikan Pertama & Kedua [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan pusat $q_0$, potensial permukaan tetap $V_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $r = R$, $V(R,\theta) = V_{q+q'}(R,\theta) + \frac{q_0}{4\pi\varepsilon_0 R} = 0 + \frac{q_0}{4\pi\varepsilon_0 R} = V_0$, sehingga $q_0 = 4\pi\varepsilon_0 R V_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola $R = 0{,}05\text{ m}$ yang dihubungkan ke baterai $V_0 = 100\text{ V}$ di dekat $q = 2{,}0\text{ nC}$ ($a = 0{,}15\text{ m}$) membutuhkan $q_0 = 0{,}556\text{ nC}$ tambahan di pusat bola. Latihan: tuliskan potensial total $V(r,\theta)$ untuk bola berpotensial tetap tersebut.</p>
  <h4>Batas Cakupan</h4><p>Asumsi jarak $a > R$ dan medium vakum linear di luar bola.</p>
  <h4>Keterkaitan</h4><p>Mendasari kasus bola terisolasi netral (Subbab 5.B) dan bermuatan $Q$ (Subbab 5.C).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan muatan $q_0$ bukan di pusat bola sehingga merusak keseragaman potensial di permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Bola Konduktor Terisolasi Netral ($Q = 0$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kondisi penting ketika sebuah bola logam tak bermuatan dan tidak dibumikan berada dekat muatan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya antara muatan titik dan bola netral serta menjelaskan mengapa sifatnya selalu tarik.</p>
  <h4>Poin bahasan</h4><p>Syarat muatan total bola $q' + q_0 = 0 \Rightarrow q_0 = -q' = +\frac{R}{a}q$; distribusi muatan polarisasi permukaan (negatif di sisi dekat, positif di sisi jauh); perubahan perilaku jarak jauh menjadi interaksi dipol terinduksi ($F \propto a^{-5}$) [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Bola terisolasi netral, polarisasi induksi, interaksi $a^{-5}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya total pada $q$: $F = \frac{q}{4\pi\varepsilon_0}\left[\frac{q'}{(a-b)^2} + \frac{q_0}{a^2}\right] = -\frac{q^2}{4\pi\varepsilon_0}\frac{R^3(2a^2 - R^2)}{a^3(a^2 - R^2)^2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jarak jauh ($a \gg R$), gaya tereduksi menjadi $F \approx -\frac{2kq^2 R^3}{a^5}$ (meluruh jauh lebih cepat daripada bola dibumikan $a^{-3}$). Latihan: hitung gaya pada $q = 2{,}0\text{ nC}$, $R = 0{,}05\text{ m}$, $a = 0{,}15\text{ m}$ dan bandingkan dengan $-0{,}674\ \mu\text{N}$ pada bola dibumikan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $Q = 0$ tepat di ruang bebas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan tarikan elektrostatik benda netral sehari-hari secara eksak.</p>
  <h4>Kesalahan umum</h4><p>Melupakan muatan pusat $q_0 = +Rq/a$ sehingga salah menggunakan gaya bola dibumikan.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Bola Terisolasi Bermuatan $Q$ dan Pergeseran Titik Tarik-Tolak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fenomena mengejutkan: dua benda bermuatan sejenis ($q$ dan $Q$ sama tanda) tetap dapat saling tarik pada jarak dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya pada muatan $q$ di dekat bola terisolasi bermuatan $Q$ dan menentukan jarak kritis keseimbangan $F = 0$.</p>
  <h4>Poin bahasan</h4><p>Penentuan $q_0 = Q - q' = Q + \frac{R}{a}q$; persaingan suku tolak jarak jauh $\frac{qQ}{a^2}$ vs suku tarik induksi jarak dekat; alasan mengapa bola bermuatan positif kecil tetap ditarik oleh bola konduktor bermuatan positif besar saat sangat dekat [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan total bola $Q$, jarak kritis keseimbangan $a_c$, gaya tolak vs tarik induksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya pada $q$: $F = \frac{q}{4\pi\varepsilon_0}\left[\frac{Q + Rq/a}{a^2} - \frac{Rq/a}{(a - R^2/a)^2}\right]$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika $a \to R^+$, suku negatif kedua divergen ke $-\infty$ dan mendominasi berapa pun besar $Q > 0$ yang berhingga, sehingga selalu terjadi tarikan pada jarak sangat dekat! Latihan: cari secara numerik/grafis titik $a_c/R$ saat $F=0$ untuk $Q = q$.</p>
  <h4>Batas Cakupan</h4><p>Analisis statis tanpa mempertimbangkan loncatan bunga api/tembus dielektrik udara saat celah terlalu sempit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Teorema Keunikan Kedua (Bab 1.D) dengan fenomena nyata elektrostatika.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari Hukum Coulomb sederhana bahwa dua bola konduktor sejenis selalu tolak-menolak pada jarak berapa pun.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Bola Terisolasi dan Distribusi Muatan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi sebaran muatan $\sigma(\theta)$ untuk bola bermuatan $Q$ atau berpotensial $V_0$ serta menemukan daerah pembalikan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku seragam $\frac{q_0}{4\pi R^2}$ pada $\sigma(\theta)$ bola dibumikan.</p>
  <h4>Poin bahasan</h4><p>Superposisi $\sigma_{\text{tot}}(\theta) = \sigma_{\text{ground}}(\theta) + \frac{q_0}{4\pi R^2}$; kondisi syarat muatan permukaan selalu positif atau muncul garis netral $\sigma(\theta_0) = 0$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis netral $\theta_0$, suku kerapatan seragam $\sigma_0 = q_0 / (4\pi R^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus lengkap: $\sigma(\theta) = \frac{Q + Rq/a}{4\pi R^2} - \frac{q(a^2-R^2)}{4\pi R(R^2+a^2-2Ra\cos\theta)^{3/2}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola netral ($Q=0$) dengan $a = 3R$, daerah kutub terdekat ($\theta = 0$) bermuatan negatif kuat sedangkan daerah kutub belakang ($\theta = \pi$) bermuatan positif lemah agar integral penuh tepat nol. Latihan: tentukan sudut batas $\theta_0$ tempat $\sigma(\theta_0) = 0$ untuk $Q=0, a=2R$.</p>
  <h4>Batas Cakupan</h4><p>Distribusi permukaan statis tanpa arus bocor.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data untuk analisis medan maksimum tembus dielektrik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan $Q$ selalu tersebar merata di permukaan bola meskipun ada muatan titik luar $q$ di dekatnya.</p>
  </details>
  <details>
  <summary><h3>E. Energi Elektrostatik pada Bola Berpotensial Tetap vs Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerja eksternal mekanis dari kerja sumber tegangan (baterai) yang menjaga potensial $V_0$ konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arah aliran muatan dari/ke baterai saat muatan eksternal $q$ mendekati bola berpotensial tetap.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua sistem: bola terisolasi (sistem tertutup, $dQ = 0$) vs bola terhubung baterai (sistem terbuka, $dQ \neq 0$, baterai melakukan kerja $V_0\,dQ$); perhitungan energi tersimpan [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja mekanis $W_{\text{mek}}$, kerja baterai $W_{\text{bat}} = V_0 \Delta Q$, energi medan $\Delta U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola terisolasi bermuatan $Q$, energi interaksi sistem adalah $W = \frac{qQ}{4\pi\varepsilon_0 a} - \frac{q^2 R}{8\pi\varepsilon_0(a^2-R^2)} + \frac{q^2 R}{8\pi\varepsilon_0 a^2}$ (tidak ada suku baterai) [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat muatan positif $q$ didekatkan ke bola yang dijaga pada $V_0 = 0$, muatan negatif mengalir *masuk* dari bumi ke bola sebesar $-Rq/a$. Latihan: jelaskan ke mana arah aliran elektron bila bola dihubungkan ke baterai $V_0$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuasistatik tanpa kehilangan radiasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan konsep energi elektrostatik untuk Bab 14 (kapasitansi).</p>
  <h4>Kesalahan umum</h4><p>Menghitung perubahan energi total sistem berpotensial tetap hanya dari kerja mekanis tanpa memperhitungkan kerja baterai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Muatan di Dalam Rongga Bola Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik geometri inversi bola ke ruang dalam ($a < R$) untuk menganalisis muatan di dalam rongga bola konduktor dibumikan maupun terisolasi, sekaligus menegaskan prinsip perisai Faraday.</p>
  <details>
  <summary><h3>A. Inversi Bola untuk Muatan di Dalam Rongga ($a < R$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa rumus inversi bola yang sama persis berlaku untuk ruang dalam, namun kini bayangan berada di *luar* bola ($b > R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi dan besar muatan bayangan $q'$ dan $b$ untuk muatan $q$ di dalam rongga bola.</p>
  <h4>Poin bahasan</h4><p>Geometri muatan $q$ pada $a < R$ (di dalam $\Omega$); bayangan $q' = -\frac{R}{a}q$ kini memiliki $|q'| > |q|$ dan terletak di $b = \frac{R^2}{a} > R$ (tetap *di luar* domain rongga $\Omega$!) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rongga bola $r \le R$, jarak dalam $a < R$, bayangan luar $b = R^2/a > R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus inversi tetap identik: $q' = -\frac{R}{a}q$ dan $b = \frac{R^2}{a}$ [S-1]. Kini validitas potensial adalah untuk $r \le R$ (di dalam rongga).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: bola berongga $R = 0{,}05\text{ m}$ dengan muatan $q = 2{,}0\text{ nC}$ di $a = 0{,}025\text{ m}$ (setengah jari-jari) menghasilkan bayangan $q' = -\frac{0{,}05}{0{,}025}(2{,}0) = -4{,}000\text{ nC}$ pada $b = \frac{0{,}05^2}{0{,}025} = 0{,}100\text{ m} = 10{,}00\text{ cm}$ di luar rongga. Latihan: cek nilai $q'$ dan $b$ saat muatan tepat di pusat rongga ($a \to 0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk menentukan medan dan potensial *di dalam* rongga ($r \le R$).</p>
  <h4>Keterkaitan</h4><p>Meneruskan sifat simetri inversi dari Bab 4 ke ruang dalam.</p>
  <h4>Kesalahan umum</h4><p>Mengira $q'$ harus selalu lebih kecil dari $q$ seperti kasus luar bola.</p>
  </details>
  <details>
  <summary><h3>B. Rapat Muatan Permukaan Dinding Dalam dan Total Muatan Induksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung melalui hukum Gauss bahwa total muatan terinduksi di dinding dalam selalu tepat $-q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat muatan dinding dalam $\sigma_{\text{in}}(\theta)$ dan membedakannya dari kasus luar bola.</p>
  <h4>Poin bahasan</h4><p>Penerapan hukum Gauss di dalam dinding konduktor ($\mathbf{E} = 0$) memastikan $Q_{\text{in}} = -q$ apa pun posisi $a < R$; ketidaksamaan $|q'| = (R/a)q$ dengan muatan induksi nyata $-q$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat muatan dinding dalam $\sigma_{\text{in}}(\theta)$, hukum Gauss tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus rapat muatan dinding dalam: $\sigma_{\text{in}}(\theta) = -\frac{q}{4\pi R}\frac{R^2 - a^2}{(R^2 + a^2 - 2Ra\cos\theta)^{3/2}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun muatan bayangan bernilai $-4{,}000\text{ nC}$, integrasi $\sigma_{\text{in}}(\theta)$ pada seluruh permukaan dalam rongga tetap menghasilkan muatan induksi nyata tepat $-2{,}000\text{ nC}$. Latihan: verifikasi bahwa saat $a = 0$, $\sigma_{\text{in}} = -\frac{q}{4\pi R^2}$ seragam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan informasi mengenai sebaran muatan di permukaan *luar* cangkang bola.</p>
  <h4>Keterkaitan</h4><p>Langsung terhubung ke pemisahan medan dalam dan luar (perisai Faraday) pada Subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan total dinding dalam sama dengan nilai muatan bayangan $q' = -(R/a)q$.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Tarik Muatan ke Dinding Terdekat Rongga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya yang dialami muatan dalam rongga dan menunjukkan posisi pusat ($a=0$) adalah kesetimbangan tak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya $F(a)$ yang menarik muatan ke dinding rongga terdekat.</p>
  <h4>Poin bahasan</h4><p>Gaya Coulomb antara $q$ di $a$ dan $q'$ di $b = R^2/a$; arah gaya menuju $+\hat{\mathbf{z}}$ (ke dinding terdekat, menjauhi pusat!); ketidakstabilan titik pusat $a = 0$ [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tarik dinding $F(a)$, kesetimbangan tak stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus gaya: $\mathbf{F} = +\frac{q^2}{4\pi\varepsilon_0}\frac{Ra}{(R^2 - a^2)^2}\hat{\mathbf{z}}$ (mengarah radial keluar ke dinding terdekat) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk $q = 2{,}0\text{ nC}$, $R = 0{,}05\text{ m}$, $a = 0{,}025\text{ m}$, diperoleh $F = +\frac{8{,}988\times 10^9 (4\times 10^{-18})(0{,}05)(0{,}025)}{(0{,}0025 - 0{,}000625)^2} = +12{,}782\ \mu\text{N}$ ke arah dinding $+\hat{\mathbf{z}}$. Latihan: hitung gaya ketika muatan tepat di pusat rongga ($a=0$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $0 \le a < R$ di ruang vakum dalam rongga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara analitis fenomena sangkar dan perangkap elektrostatik.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda negatif pada gaya dengan menganggap muatan selalu ditarik kembali ke pusat rongga.</p>
  </details>
  <details>
  <summary><h3>D. Perisai Faraday: Pemisahan Domain Dalam dan Luar Cangkang Bola</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa posisi muatan di dalam rongga tidak mengubah distribusi muatan pada permukaan luar cangkang konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan medan dan muatan di permukaan luar cangkang bola berongga baik dibumikan maupun terisolasi.</p>
  <h4>Poin bahasan</h4><p>Dua domain Laplace independen yang dipisahkan oleh logam ($\mathbf{E}=0$): permukaan luar hanya ditentukan oleh muatan total luar $Q_{\text{out}} = Q_{\text{cangkang}} + q$ dan medan eksternal, sama sekali bebas dari posisi $a$ di dalam rongga [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sangkar Faraday, dekople domain dalam-luar, $Q_{\text{out}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika cangkang netral dan terisolasi, permukaan luar selalu memiliki rapat muatan **seragam** $\sigma_{\text{out}} = \frac{+q}{4\pi R_{\text{out}}^2}$, berapa pun pergeseran posisi $q$ di dalam rongga! Jika dibumikan, $\sigma_{\text{out}} = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan muatan $q = 2{,}0\text{ nC}$ dari pusat ke $a = 0{,}025\text{ m}$ di dalam bola berongga terisolasi mengubah $\sigma_{\text{in}}(\theta)$ secara drastis, tetapi pengamat di luar bola melihat medan monopole $\frac{kq}{r^2}$ yang tak berubah sedikit pun. Latihan: jelaskan efeknya bila ada muatan kedua di luar bola.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ketebalan konduktor jauh lebih besar dari panjang saring Thomas-Fermi (logam makroskopis).</p>
  <h4>Keterkaitan</h4><p>Mendukung bahasan aplikasi perisai elektrostatik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan muatan bayangan $q' = -Rq/a$ untuk menghitung medan listrik di luar cangkang bola.</p>
  </details>
  <details>
  <summary><h3>E. Energi Interaksi di Dalam Rongga dan Pengaruh Dinding</h3></summary>
  <p><strong>Catatan:</strong> Menghitung usaha memindahkan muatan dari pusat rongga ke posisi $a$ dekat dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perbedaan energi potensial $\Delta W$ antara posisi pusat ($a=0$) dan posisi $a < R$.</p>
  <h4>Poin bahasan</h4><p>Integrasi kerja gaya tarik dinding dari $0$ ke $a$; energi turun menuju $-\infty$ saat mendekati dinding; validasi bahwa $\mathbf{F} = -\nabla W$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Beda energi potensial $\Delta W(a)$, referensi pusat $a = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan energi relatif terhadap pusat rongga: $\Delta W(a) = -\frac{q^2}{8\pi\varepsilon_0}\frac{a^2}{R(R^2 - a^2)}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $a = R/2$, energi turun signifikan dibanding pusat, menegaskan bahwa pusat adalah maksimum energi potensial lokal. Latihan: verifikasi bahwa $-\frac{d(\Delta W)}{da}$ tepat sama dengan rumus gaya di Subbab 6.C.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan batas kuantum dan jarak kontak atomik pada dinding.</p>
  <h4>Keterkaitan</h4><p>Menutup blok geometri bola (Bab 4–6) menuju geometri dua bidang (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan $r \to \infty$ sebagai titik referensi nol untuk muatan yang terkurung di dalam rongga tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dua Bidang Konduktor Sejajar dan Deret Bayangan Tak-Berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kasus refleksi berulang yang menghasilkan deret tak-berhingga muatan bayangan untuk muatan titik di antara dua bidang konduktor sejajar dibumikan.</p>
  <details>
  <summary><h3>A. Konstruksi Deret Tak-Berhingga Muatan Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan posisi dan tanda semua muatan bayangan saat dua cermin konduktor saling berhadapan sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan koordinat $z_n$ dan tanda $(-1)^n q$ dari seluruh muatan bayangan di antara bidang $z=0$ dan $z=L$.</p>
  <h4>Poin bahasan</h4><p>Muatan $q$ pada $0 < d < L$; refleksi berulang bolak-balik terhadap $z=0$ dan $z=L$; pengelompokan menjadi dua deret aritmetika (tanda positif dan tanda negatif) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-pelat $L$, posisi muatan $d$, indeks bayangan $n \in \mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua keluarga bayangan: muatan positif $+q$ di $z = 2nL + d$ ($n = 0, \pm 1, \pm 2, \dots$) dan muatan negatif $-q$ di $z = 2nL - d$ ($n = 0, \pm 1, \pm 2, \dots$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $L = 0{,}10\text{ m}$ dan $d = 0{,}05\text{ m}$ (tengah), muatan $+q$ berada di $\dots, -0{,}15, +0{,}05, +0{,}25\text{ m}$ dan $-q$ di $\dots, -0{,}05, +0{,}15, +0{,}35\text{ m}$. Latihan: cek bahwa pasangan terdekat di $z=0$ dan $z=L$ saling meniadakan potensial di kedua bidang.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk dua pelat datar tak-berhingga sejajar yang keduanya dibumikan ($V=0$).</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju sudut konduktor (Bab 8) dan deret Fourier (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada dua muatan bayangan pertama saja dengan mengira keduanya sudah cukup memenuhi syarat di kedua pelat sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Konvergensi Potensial dan Pengelompokan Pasangan Dipol</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa deret potensial konvergen mutlak dengan mengelompokkan bayangan berlawanan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis laju konvergensi deret potensial dan menghindari masalah konvergensi bersyarat.</p>
  <h4>Poin bahasan</h4><p>Pengurutan suku berdasarkan jarak membesar dari titik pengamatan; pasangan $+q$ dan $-q$ berdekatan berperilaku sebagai dipol dengan peluruhan $\sim n^{-2}$ (konvergen!) alih-alih $n^{-1}$ [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi bersyarat vs mutlak, pemotongan deret $N$, galat truncasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan tiap bayangan negatif di $2nL - d$ dengan bayangan positif terdekatnya di $2nL + d$ membentuk dipol; selisih kontribusinya meluruh secepat $\frac{2d}{(2nL)^2} \propto \frac{1}{n^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik tengah ($d = L/2$), pemotongan pada 5 pasang pertama sudah memberikan ketelitian tinggi untuk estimasi medan di dekat pusat. Latihan: jelaskan mengapa menjumlahkan seluruh bayangan positif dulu lalu negatif akan menghasilkan deret divergen.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konvergensi deret bayangan analitis; pembandingan metode Fourier dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perhitungan numerik gaya pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memotong deret dengan jumlah ganjil bayangan yang tidak berpasangan sehingga residu galat membesar.</p>
  </details>
  <details>
  <summary><h3>C. Gaya pada Muatan di Antara Dua Pelat Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya netto sebagai fungsi posisi $d$ dan membuktikan titik tengah $d = L/2$ merupakan titik setimbang tak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan deret gaya netto $F_z(d)$ dan menentukan arah gaya ketika muatan digeser sedikit dari tengah.</p>
  <h4>Poin bahasan</h4><p>Pembatalan sempurna gaya pada posisi simetris $d = L/2$; tarikan kuat ke arah pelat terdekat ketika $d < L/2$ atau $d > L/2$; ketiadaan gaya oleh bayangan positif pada posisi simetris [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya netto $F_z(d)$, posisi simetris $L/2$, ketidakstabilan kesetimbangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d = L/2$, setiap bayangan pada $+z_k$ selalu memiliki bayangan sejenis tepat di $-z_k$, sehingga gaya netto $F_z(L/2) = 0$. Saat $d$ mendekati $0$, suku terdekat $-\frac{kq^2}{4d^2}$ mendominasi penuh [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika $d = 0{,}01\text{ m}$ di antara pelat berjarak $L = 0{,}10\text{ m}$, gaya tarik ke pelat bawah jauh melampaui efek pelat atas sehingga sangat dekat dengan solusi bidang tunggal Bab 2.D. Latihan: hitung rasio kontribusi gaya bayangan di $z = 0{,}19\text{ m}$ terhadap bayangan di $z = -0{,}01\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada ruang vakum antar-pelat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan kestabilan perangkap muatan di ruang paralel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap posisi tengah $d = L/2$ bersifat setimbang stabil.</p>
  </details>
  <details>
  <summary><h3>D. Muatan Total Terinduksi pada Masing-Masing Pelat</h3></summary>
  <p><strong>Catatan:</strong> Menemukan pembagian fraksi muatan induksi antara pelat bawah ($z=0$) dan pelat atas ($z=L$) secara elegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung muatan total $Q_1$ pada pelat $z=0$ dan $Q_2$ pada pelat $z=L$ menggunakan teorema resiprositas Green.</p>
  <h4>Poin bahasan</h4><p>Bukti elegan tanpa integrasi rumit: $Q_1 = -q\left(1 - \frac{d}{L}\right)$ dan $Q_2 = -q\frac{d}{L}$ sehingga selalu $Q_1 + Q_2 = -q$ (teorema resiprositas Green) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan induksi $Q_1, Q_2$, teorema resiprositas Green.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari resiprositas antara konfigurasi nyata dan pelat paralel bermuatan ($V = V_0 z/L$): $Q_1 = -q\frac{L-d}{L}$ dan $Q_2 = -q\frac{d}{L}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $L = 0{,}10\text{ m}$, $d = 0{,}025\text{ m}$, dan $q = 2{,}0\text{ nC}$, pelat bawah menerima $Q_1 = -1{,}5\text{ nC}$ (75%) dan pelat atas $Q_2 = -0{,}5\text{ nC}$ (25%). Latihan: buktikan jumlah $Q_1 + Q_2 = -q$ dan cek limit $d \to 0$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila kedua pelat dibumikan ($V=0$).</p>
  <h4>Keterkaitan</h4><p>Contoh nyata kekuatan menggabungkan bayangan dengan teorema resiprositas (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengintegralkan $\sigma(x,y)$ deret tak-berhingga dari nol tanpa memanfaatkan teorema resiprositas.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Dua Pelat dengan Beda Potensial Tetap ($V_0$)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus umum saat salah satu pelat tidak dibumikan melainkan dijaga pada potensial konstan $V_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan medan homogen latar $E_0 = -V_0/L$ pada solusi bayangan pelat dibumikan.</p>
  <h4>Poin bahasan</h4><p>Superposisi solusi homogen ($V_h(z) = V_0 z/L$) dengan solusi khusus bayangan ($V_p = 0$ pada $z=0$ dan $z=L$); tambahan gaya konstan $qE_0$ pada muatan [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi homogen $V_h$, solusi khusus $V_p$, beda potensial $V_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{\text{tot}}(\mathbf{r}) = V_{\text{bayangan}}(\mathbf{r}) + \frac{V_0}{L}z$ dan $\mathbf{F}_{\text{tot}} = \mathbf{F}_{\text{bayangan}} - q\frac{V_0}{L}\hat{\mathbf{z}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan mengatur $V_0$ yang sesuai pada pelat atas, gaya tarik pada posisi tertentu dapat diseimbangkan dengan medan homogen eksternal. Latihan: tuliskan syarat posisi setimbang jika $V_0 = 50\text{ V}$ dan $L = 0{,}10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan arus bocor atau efek emisi elektron.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi langsung ke Bab 8 (sudut konduktor) dan Bab 14 (superposisi umum).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penambahan $V_0 z/L$ menggeser medan di kedua pelat sebesar nilai konstan yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sudut Konduktor Berpotongan dan Deret Bayangan Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji dua bidang konduktor dibumikan yang saling berpotongan membentuk sudut $\alpha$, mencakup syarat pembagian eksak $\pi/\alpha$ bilangan bulat, studi kasus sudut $90^\circ$ dan $60^\circ$, serta batas ketika metode gagal.</p>
  <details>
  <summary><h3>A. Syarat Sudut Eksak: Kapan Jumlah Bayangan Berhingga?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan syarat geometris agar pantulan cermin berulang tidak jatuh di dalam domain fisik $\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu sudut $\alpha$ dapat diselesaikan tepat oleh sejumlah berhingga muatan bayangan.</p>
  <h4>Poin bahasan</h4><p>Geometri pantulan berturut-turut di lingkaran berjari-jari $r_0$; syarat penutupan orbit sudut $n = \pi/\alpha$ merupakan bilangan bulat positif; jumlah muatan bayangan tepat $2n - 1$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut baji $\alpha$, bilangan bulat $n = \pi/\alpha$, jumlah bayangan $N = 2n - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat eksak metode bayangan: $\alpha = \frac{\pi}{n}$ dengan $n \in \{1, 2, 3, \dots\}$ (contoh: $180^\circ, 90^\circ, 60^\circ, 45^\circ, 30^\circ$). Tanda muatan ke-$k$ bergantian $(-1)^k q$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\alpha = 90^\circ$ ($n=2$), diperlukan $2(2)-1 = 3$ muatan bayangan. Untuk $\alpha = 60^\circ$ ($n=3$), diperlukan $2(3)-1 = 5$ muatan bayangan. Latihan: tentukan jumlah muatan bayangan untuk sudut $45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sudut $\alpha$ yang bukan pembagi bulat $\pi$ (dibahas di Subbab 8.E).</p>
  <h4>Keterkaitan</h4><p>Meneruskan refleksi berulang dari Bab 7 ke simetri rotasi sudut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sudut (misalnya $120^\circ$) selalu memiliki solusi bayangan berhingga tanpa memeriksa syarat $\pi/\alpha$ bulat.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus Sudut Siku $90^\circ$: Posisi, Potensial, dan Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan lengkap muatan titik $q$ pada koordinat $(d_x, d_y, 0)$ di kuadran pertama di antara dua bidang $x=0$ dan $y=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketiga muatan bayangan, potensial total, gaya netto, dan energi interaksi pada sudut $90^\circ$.</p>
  <h4>Poin bahasan</h4><p>Tiga bayangan: $-q$ di $(-d_x, d_y)$, $-q$ di $(d_x, -d_y)$, dan $+q$ di $(-d_x, -d_y)$; perhitungan gaya pada kasus simetris $d_x = d_y = d$ [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadran fisik $(x>0, y>0)$, posisi bayangan kuadran II, III, dan IV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d_x = d_y = d$: komponen gaya pada $q$ adalah $F_x = F_y = \frac{kq^2}{d^2}\left(-\frac{1}{4} + \frac{1}{8\sqrt{2}}\right)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: untuk $q = 2{,}0\text{ nC}$ dan $d = 0{,}10\text{ m}$, koefisien geometri bernilai $-\frac{1}{4} + \frac{1}{8\sqrt{2}} = -0{,}161612$, sehingga $F_x = F_y = -0{,}581\ \mu\text{N}$, besar gaya resultan $|F| = 0{,}822\ \mu\text{N}$ mengarah menuju titik sudut $(0,0)$, dan energi interaksi $W = -0{,}116\ \mu\text{J}$ [S-1]. Latihan: hitung ulang besar gaya jika $d_x = 0{,}10\text{ m}$ dan $d_y = 0{,}20\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dua pelat setengah tak-berhingga bertemu tegak lurus.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur verifikasi sudut lainnya pada Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan muatan bayangan positif $+q$ di kuadran ketiga $(-d_x, -d_y)$.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Sudut $60^\circ$ dan Simetri Heksagonal</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan lima muatan bayangan pada lingkaran berpusat di garis potong kedua pelat untuk sudut $60^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan koordinat polar $(r_0, \phi_k)$ kelima bayangan dan memverifikasi $V=0$ pada $\phi=0$ dan $\phi=\pi/3$.</p>
  <h4>Poin bahasan</h4><p>Enam titik sudut simetris ($q$ di $\phi_0$, lalu bayangan di $-\phi_0, 2\pi/3+\phi_0, 2\pi/3-\phi_0, 4\pi/3+\phi_0, 4\pi/3-\phi_0$) dengan tanda bergantian [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat polar $(r_0, \phi)$, sudut awal $0 < \phi_0 < \pi/3$, simetri $D_3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap bidang batas ($\phi = 0$ dan $\phi = \pi/3$), enam muatan selalu membentuk 3 pasang cermin berlawanan tanda tepat di jarak sama sehingga $V=0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila muatan diletakkan di garis bagi sudut ($\phi_0 = 30^\circ$), keenam muatan membentuk segi enam beraturan dengan tanda $+,-,+,-,+,-$. Latihan: buktikan bahwa $V(r, 0, z) = 0$ untuk seluruh $r > 0$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi garis sudut tak-berhingga sepanjang sumbu $z$.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan hubungan metode bayangan dengan teori grup simetri dihedral.</p>
  <h4>Kesalahan umum</h4><p>Membalik hanya satu sumbu tanpa menjaga jarak sama $r_0$ dari garis potong sudut.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Medan Dekat Garis Sudut dan Efek Ujung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana medan listrik dan rapat muatan permukaan berubah mendekati rusuk pertemuan kedua bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pelemahan rapat muatan di sudut cekung ($\alpha < \pi$) vs penguatan di sudut lancip/cembung ($\alpha > \pi$).</p>
  <h4>Poin bahasan</h4><p>Ekspansi potensial dekat rusuk: $V \propto r^{\pi/\alpha}\sin(\pi\phi/\alpha)$; di sudut $90^\circ$, $V \propto r^2\sin(2\phi)$ sehingga $E \to 0$ dan $\sigma \to 0$ tepat di pojok cekung [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pangkat singularitas $\nu = \pi/\alpha$, sudut cekung vs cembung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\alpha = \pi/2$: $E \propto r^{1} \to 0$ di pojok. Untuk tepi tajam ($\alpha = 2\pi$): $E \propto r^{-1/2} \to \infty$ (efek penangkal petir) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sudut siku dalam ($90^\circ$), debu bermuatan cenderung tidak menempel tepat di pojok dalam karena medan mendekati nol. Latihan: prediksi perilaku medan pada sudut $60^\circ$ ($\nu = 3$) saat $r \to 0$.</p>
  <h4>Batas Cakupan</h4><p>Analisis perilaku lokal dekat rusuk ideal; sudut cembung $\alpha > \pi$ diselesaikan dengan pemetaan konformal / separasi variabel (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil bayangan dengan fenomena fisika ujung tajam.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sudut logam selalu menghasilkan medan listrik tak-berhingga tanpa membedakan sudut cekung dan cembung.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan Metode Bayangan pada Sudut Non-Bulat (Contoh $120^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konkret mengapa $\alpha = 120^\circ$ tidak dapat diselesaikan oleh metode bayangan titik berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendemonstrasikan munculnya muatan bayangan yang menyusup ke dalam domain fisik pada $\alpha = 120^\circ$.</p>
  <h4>Poin bahasan</h4><p>Cek $\pi / (2\pi/3) = 1{,}5$ (bukan bilangan bulat!); pantulan muatan di $\phi_0 = 30^\circ$ terhadap $\phi=0$ ($-30^\circ$) lalu terhadap $\phi=120^\circ$ ($+270^\circ = -90^\circ$); refleksi lanjutan akhirnya jatuh di dalam rentang $(0, 120^\circ)$ dan merusak persamaan Poisson [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penyusupan domain fisik, syarat integritas $\pi/\alpha$, metode separasi variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap sudut $\alpha \neq \pi/n$ memerlukan teknik lain seperti pemetaan konformal 2D, fungsi Green sudut, atau metode numerik (bidang 01 Matematika) [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sudut $\alpha = 270^\circ$ (pojok luar balok), $n = 180/270 = 2/3$ bukan bulat sehingga mustahil diselesaikan dengan bayangan titik biasa. Latihan: lacak posisi pantulan berturut-turut untuk $\alpha = 100^\circ$ dan $\phi_0 = 20^\circ$ hingga menemukan bayangan ilegal.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas fundamental metode bayangan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menuju topik batasan dan alternatif metode pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah pantulan pada sudut $120^\circ$ tanpa menyadari bayangan baru telah masuk ke wilayah fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Antarmuka Dua Dielektrik Datar (Batas Dielektrik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas metode bayangan melampaui konduktor ideal menuju batas antara dua medium dielektrik linear dengan permitivitas relatif berbeda ($\varepsilon_1$ dan $\varepsilon_2$), menggunakan dua daerah terpisah.</p>
  <details>
  <summary><h3>A. Syarat Batas Dielektrik-Dielektrik pada Bidang $z = 0$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi sambungan potensial dan komponen normal vektor perpindahan listrik $\mathbf{D}$ di bidang antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kedua syarat batas elektrostatik untuk batas bebas muatan bebas di antara $\varepsilon_1$ dan $\varepsilon_2$.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas potensial ($V_1 = V_2$ atau $E_{1\parallel} = E_{2\parallel}$) dan kontinuitas $D_\perp$ ($\varepsilon_1 E_{1z} = \varepsilon_2 E_{2z}$) pada $z = 0$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Permitivitas $\varepsilon_1 = \varepsilon_{r1}\varepsilon_0$, $\varepsilon_2 = \varepsilon_{r2}\varepsilon_0$, vektor perpindahan $\mathbf{D}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pada $z = 0$: $V_1(x,y,0) = V_2(x,y,0)$ dan $\varepsilon_1 \left.\frac{\partial V_1}{\partial z}\right|_{0^+} = \varepsilon_2 \left.\frac{\partial V_2}{\partial z}\right|_{0^-}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batas udara ($\varepsilon_{r1} = 1$) dan kaca ($\varepsilon_{r2} = 3$), medan listrik normal di dalam kaca melemah menjadi sepertiga nilai di udara tepat di antarmuka. Latihan: jelaskan perubahan syarat batas jika terdapat muatan bebas permukaan $\sigma_f$ pada $z=0$.</p>
  <h4>Batas Cakupan</h4><p>Dielektrik linear, homogen, isotropik tanpa muatan bebas pada bidang batas.</p>
  <h4>Keterkaitan</h4><p>Mendasari penurunan muatan bayangan $q'$ dan $q''$ pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $E_{1z} = E_{2z}$ langsung di batas dielektrik seolah tidak ada muatan polarisasi terikat.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Muatan Bayangan $q'$ (Refleksi) dan $q''$ (Transmisi)</h3></summary>
  <p><strong>Catatan:</strong> Membangun dua konfigurasi bayangan terpisah: satu untuk wilayah sumber ($z > 0$) dan satu untuk wilayah lawan ($z < 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan rumus $q' = -\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}q$ dan $q'' = \frac{2\varepsilon_1}{\varepsilon_1 + \varepsilon_2}q$.</p>
  <h4>Poin bahasan</h4><p>Wilayah $z > 0$: gunakan muatan nyata $q$ di $+d$ dan bayangan $q'$ di $-d$. Wilayah $z < 0$: gunakan muatan efektif $q''$ tepat di $+d$ (di luar wilayah $z < 0$!). Pencocokan dua persamaan linear menghasilkan $q'$ dan $q''$ [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan bayangan pantul $q'$, muatan efektif transmisi $q''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi eksak (Griffiths): $q' = -\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}q$ dan $q'' = \frac{2\varepsilon_1}{\varepsilon_1 + \varepsilon_2}q$ [S-1]. Syarat kekontinuitas potensial terpenuhi melalui $q + q' = q''$, sedangkan syarat kekontinuitas komponen normal perpindahan listrik $D_n$ terpenuhi melalui $q - q' = \frac{\varepsilon_2}{\varepsilon_1}q''$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: vakum ($\varepsilon_{r1}=1$), kaca ($\varepsilon_{r2}=3$), $q = 2{,}0\text{ nC}$ di $d = 0{,}10\text{ m}$ memberi $q' = -\frac{3-1}{3+1}(2{,}0) = -1{,}000\text{ nC}$ dan $q'' = \frac{2(1)}{1+3}(2{,}0) = +1{,}000\text{ nC}$. Cek syarat: $q + q' = 1{,}0\text{ nC} = q''$ dan $\varepsilon_1(q-q') = 1(3{,}0) = 3{,}0 = \varepsilon_2 q'' = 3(1{,}0)$! Latihan: hitung $q'$ dan $q''$ jika sumber berada di dalam kaca ($\varepsilon_{r1}=3$) menghadap vakum ($\varepsilon_{r2}=1$).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid di masing-masing daerah definisinya: $(q, q')$ untuk $z > 0$ dan $q''$ untuk $z < 0$.</p>
  <h4>Keterkaitan</h4><p>Menyediakan uji limit konduktor ideal saat $\varepsilon_2 \to \infty$.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan sekaligus kontribusi $q, q',$ dan $q''$ di satu wilayah yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Gaya pada Muatan: Kapan Tarik dan Kapan Tolak?</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tanda gaya interaksi bergantung pada perbandingan $\varepsilon_2$ terhadap $\varepsilon_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah gaya (tarik atau tolak) dan menghitung besarnya pada muatan di dekat batas dielektrik.</p>
  <h4>Poin bahasan</h4><p>Jika $\varepsilon_2 > \varepsilon_1$, maka $q' < 0$ (muatan ditarik ke medium lebih rapat). Jika $\varepsilon_2 < \varepsilon_1$, maka $q' > 0$ (muatan ditolak menjauhi batas!). Energi interaksi $W = \frac{1}{4\pi\varepsilon_1}\frac{qq'}{4d}$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya batas dielektrik $F_z$, faktor refleksi $\eta = \frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus gaya: $F_z = -\frac{q^2}{16\pi\varepsilon_1 d^2}\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: untuk vakum/kaca ($1|3$), $q = 2{,}0\text{ nC}$, $d = 0{,}10\text{ m}$: $F_z = -0{,}449\ \mu\text{N}$ (tepat setengah dari gaya bidang konduktor $-0{,}899\ \mu\text{N}$). Latihan: hitung gaya bila muatan berada di dalam air ($\varepsilon_r = 80$) menghadap udara ($\varepsilon_r = 1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan gaya gravitasi atau efek polarisasi non-linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil dielektrik dengan aplikasi biologis/kimia (ion di dekat membran/air).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi gaya dengan permitivitas medium sumber $\varepsilon_1$ (menggunakan $\varepsilon_0$ ketika sumber berada di dalam kaca).</p>
  </details>
  <details>
  <summary><h3>D. Kerapatan Muatan Terikat (Polarisasi) di Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan muatan bayangan $q'$ secara fisis dengan muatan terikat $\sigma_b$ yang timbul akibat polarisasi dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sebaran muatan terikat $\sigma_b(\rho)$ dan membuktikan hubungan langsungnya dengan $q'$.</p>
  <h4>Poin bahasan</h4><p>Lompatan komponen normal medan listrik $E_{1z} - E_{2z} = \sigma_b / \varepsilon_0$; proporsionalitas langsung $\sigma_b(\rho) = -\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}\frac{qd}{2\pi\varepsilon_{r1}(\rho^2+d^2)^{3/2}}$ [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan terikat $\sigma_b$, polarisasi $\mathbf{P}$, loncatan $E_z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi $\sigma_b$ di seluruh bidang batas menghasilkan total muatan terikat $Q_b = -\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_1(\varepsilon_2 + \varepsilon_1)}\varepsilon_0 q$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\varepsilon_{r1} = 1, \varepsilon_{r2} = 3$, total muatan terikat di permukaan kaca tepat sama dengan $q' = -1{,}000\text{ nC}$. Latihan: periksa limit $\varepsilon_2 \to \infty$ dan pastikan $\sigma_b(\rho)$ menjadi rapat muatan induksi konduktor $\sigma(\rho)$ di Bab 2.C.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dielektrik linear bebas rugi.</p>
  <h4>Keterkaitan</h4><p>Memberikan makna fisis bagi muatan bayangan dielektrik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan muatan terikat $\sigma_b$ dengan muatan bebas $\sigma_f$ yang bernilai nol pada batas.</p>
  </details>
  <details>
  <summary><h3>E. Uji Limit Konduktor Ideal ($\varepsilon_2 \to \infty$) dan Ruang Homogen ($\varepsilon_2 = \varepsilon_1$)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kebenaran aljabar rumus dielektrik melalui dua kasus batas ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi reduksi ke bidang konduktor dan ruang bebas homogen.</p>
  <h4>Poin bahasan</h4><p>Limit $\varepsilon_2 \to \infty$: $q' \to -q$, $q'' \to 0$ (medan di dalam konduktor lenyap!), $F_z \to -\frac{kq^2}{4d^2}$. Limit $\varepsilon_2 = \varepsilon_1$: $q' = 0$, $q'' = q$, $F_z = 0$ [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Limit ekstrem $\varepsilon_2/\varepsilon_1 \to \infty$ dan $\varepsilon_2/\varepsilon_1 = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perilaku rasio: $\lim_{\varepsilon_2\to\infty} \frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1} = 1$ dan $\lim_{\varepsilon_2\to\infty} \frac{2\varepsilon_1}{\varepsilon_1 + \varepsilon_2} = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batas udara-air ($\varepsilon_r \approx 80$), faktor refleksi adalah $\frac{79}{81} = 0{,}975$—artinya permukaan air berperilaku sangat mirip bidang konduktor ideal bagi muatan di udara! Latihan: hitung rasio refleksi untuk batas udara-silikon ($\varepsilon_r = 11{,}7$).</p>
  <h4>Batas Cakupan</h4><p>Uji konsistensi analitis.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama buku sebelum masuk ke silinder, pelat tipis, dan teknik lanjutan (Bab 10–18).</p>
  <h4>Kesalahan umum</h4><p>Salah menempatkan indeks $\varepsilon_1$ dan $\varepsilon_2$ pada rumus sehingga limit $\varepsilon_2 \to \infty$ gagal menghilangkan medan di wilayah 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Muatan Garis dan Silinder Konduktor Sejajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode bayangan dua dimensi untuk sistem bermuatan garis sejajar sumbu silinder konduktor dibumikan maupun terisolasi, termasuk penurunan permukaan ekipotensial berbentuk lingkaran Apollonius.</p>
  <details>
  <summary><h3>A. Dua Muatan Garis Berlawanan Tanda dan Lingkaran Apollonius</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keluarga permukaan ekipotensial silinder dari pasangan muatan garis sejajar $+\lambda$ dan $-\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa lokus titik dengan perbandingan jarak konstan terhadap dua muatan garis berlawanan tanda membentuk permukaan silinder melingkar.</p>
  <h4>Poin bahasan</h4><p>Potensial logaritmik dua dimensi dari pasangan muatan garis; parameter rasio jarak $k = r_- / r_+$; transformasi ke koordinat Kartesius untuk memperoleh pusat dan jari-jari lingkaran Apollonius; kondisi potensial nol pada bidang tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat muatan garis $\lambda$ (C/m), potensial 2D $V(\rho) = -\frac{\lambda}{2\pi\varepsilon_0}\ln(\rho/\rho_0)$, jarak pemisahan garis $s$, jari-jari silinder $R$, pergeseran pusat $x_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $V(x,y) = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{r_-}{r_+} = V_0$, tetapkan $r_- / r_+ = e^{2\pi\varepsilon_0 V_0/\lambda} = \gamma$. Penataan aljabar menghasilkan $(x - x_c)^2 + y^2 = R^2$ dengan $x_c = s\frac{\gamma^2+1}{\gamma^2-1}$ dan $R = s\frac{2\gamma}{\gamma^2-1}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $s = 0{,}04\text{ m}$ dan $\gamma = 3$, diperoleh $x_c = 0{,}05\text{ m}$ dan $R = 0{,}03\text{ m}$. Latihan: verifikasi bahwa kedua garis $\pm s$ berada simetris di dalam dan di luar lingkaran dengan hasil kali jarak inversi tepat $R^2$ [S-4].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas geometri dua dimensi translasional tak-berhingga sepanjang sumbu $z$; efek ujung silinder dibahas sebagai batasan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi geometris bagi penempatan muatan garis bayangan di dalam silinder konduktor (Subbab 10.B) dan sistem dua silinder (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus potensial $1/r$ tiga dimensi untuk muatan garis alih-alih potensial logaritmik $\ln(r_-/r_+)$.</p>
  </details>
  <details>
  <summary><h3>B. Muatan Garis di Luar Silinder Konduktor Dibumikan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi dan besar muatan garis bayangan untuk silinder konduktor tak-berhingga berpotensial nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi garis bayangan $b = R^2/D$ dan gaya tarik per satuan panjang antara muatan garis dan silinder.</p>
  <h4>Poin bahasan</h4><p>Syarat batas Dirichlet $V(R, \phi) = 0$; sifat inversi geometri 2D; penurunan potensial total di ruang luar $\rho \ge R$; perhitungan rapat muatan induksi $\sigma(\phi)$ dan gaya per satuan panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak sumbu silinder ke muatan garis $D > R$, posisi garis bayangan $b = R^2/D$, muatan garis bayangan $\lambda' = -\lambda$, gaya per satuan panjang $F/L$ (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan $\lambda' = -\lambda$ pada jarak $b = R^2/D$ di bidang yang sama dengan $\lambda$. Potensial total adalah $V(\rho,\phi) = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{\sqrt{\rho^2+b^2-2\rho b\cos\phi}}{\sqrt{\rho^2+D^2-2\rho D\cos\phi}} + C_0$. Gaya tarik per satuan panjang adalah $F/L = \frac{\lambda^2}{2\pi\varepsilon_0}\left(\frac{1}{D-b} - \frac{1}{D}\right) = \frac{\lambda^2 R^2}{2\pi\varepsilon_0 D(D^2-R^2)}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: untuk $\lambda = 10\text{ nC/m}$, $R = 2{,}0\text{ cm}$, dan $D = 5{,}0\text{ cm}$, diperoleh $b = 0{,}80\text{ cm}$ dan $F/L = 6{,}848\ \mu\text{N/m}$ mengarah ke silinder [S-3]. Latihan: hitung ulang $F/L$ saat $D = 10{,}0\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup muatan titik di luar silinder konduktor (yang tidak memiliki solusi bayangan diskret tunggal dan membutuhkan fungsi Bessel/Green).</p>
  <h4>Keterkaitan</h4><p>Memperluas analogi inversi bola 3D pada Bab 4 ke ruang planar 2D, dan menjadi prasyarat bagi silinder terisolasi (Subbab 10.C).</p>
  <h4>Kesalahan umum</h4><p>Mengira besar muatan garis bayangan berubah menjadi $\lambda' = -(R/D)\lambda$ seperti pada bola; pada silinder 2D berlaku $\lambda' = -\lambda$ agar kelakuan logaritmik tetap seimbang [S-1].</p>
  </details>
  <details>
  <summary><h3>C. Silinder Konduktor Terisolasi dan Bermuatan Bebas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas metode bayangan ke silinder konduktor terisolasi dengan muatan total per satuan panjang $\lambda_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan muatan garis koaksial di pusat silinder tanpa merusak syarat ekipotensial permukaan.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi untuk kondisi batas potensial konstan tak-nol; penempatan muatan garis tambahan $\lambda_c = \lambda_0 + \lambda$ pada sumbu silinder $\rho = 0$; kondisi kesetimbangan gaya nol pada jarak kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan bebas per satuan panjang $\lambda_0$ (C/m), muatan garis pusat $\lambda_c$, jarak kritis keseimbangan $D_{\text{krit}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada silinder netral terisolasi ($\lambda_0 = 0$), tambahkan $\lambda_c = +\lambda$ tepat di sumbu $\rho = 0$ agar total muatan induksi bernilai nol. Medan total di luar silinder berasal dari tiga garis: $+\lambda$ di $D$, $-\lambda$ di $b = R^2/D$, dan $+\lambda$ di $0$. Gaya per satuan panjang menjadi $F/L = \frac{\lambda^2}{2\pi\varepsilon_0}\left(\frac{1}{D} - \frac{1}{D-b}\right)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder netral terisolasi tetap ditarik oleh muatan garis luar karena gaya tarik dari $-\lambda$ di $b$ selalu lebih besar daripada gaya tolak dari $+\lambda$ di pusat. Latihan: tentukan nilai $\lambda_0$ minimum agar silinder menolak muatan garis pada jarak $D = 2R$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi transien saat silinder baru dihubungkan ke sumber tegangan; diasumsikan kesetimbangan elektrostatik penuh.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi prosedur bola terisolasi Bab 5 ke geometri silinder, serta menyiapkan kasus rongga silinder (Subbab 10.D).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penambahan muatan garis pusat $\lambda_c$ menggeser potensial konstan permukaan namun tetap menjaga permukaan silinder sebagai ekipotensial.</p>
  </details>
  <details>
  <summary><h3>D. Muatan Garis di Dalam Rongga Silinder Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis medan di dalam rongga silinder berpenampang lingkaran akibat muatan garis eksentrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi bayangan di luar rongga dan distribusi rapat muatan pada dinding dalam rongga.</p>
  <h4>Poin bahasan</h4><p>Inversi titik dari dalam ke luar silinder ($b = R^2/D > R$); validitas domain dalam $\rho \le R$; ketidakbergantungan medan dalam terhadap muatan bebas pada dinding luar; perisai elektrostatik.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi muatan garis eksentrik $D < R$, posisi garis bayangan $b = R^2/D > R$, rapat muatan dinding dalam $\sigma_{\text{in}}(\phi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bayangan $\lambda' = -\lambda$ pada jarak $b = R^2/D$ di luar rongga. Potensial di dalam rongga $\rho \le R$ adalah $V(\rho,\phi) = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{\sqrt{\rho^2+b^2-2\rho b\cos\phi}}{\sqrt{\rho^2+D^2-2\rho D\cos\phi}}$ dengan konstanta yang menjadikan $V(R,\phi) = 0$. Gaya tarik ke dinding terdekat adalah $F/L = \frac{\lambda^2}{2\pi\varepsilon_0}\frac{D}{R^2-D^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $D \to 0$ (muatan garis tepat di sumbu), $b \to \infty$ sehingga bayangan menghilang dan gaya tarik menjadi nol karena simetri penuh. Latihan: buktikan bahwa integral rapat muatan dinding dalam $\int_0^{2\pi} \sigma_{\text{in}}(\phi) R\,d\phi = -\lambda$ [S-1].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rongga berpenampang lingkaran ideal; rongga elips atau persegi memerlukan pemetaan konformal atau metode numerik.</p>
  <h4>Keterkaitan</h4><p>Paralel langsung dengan rongga bola Bab 6, serta mendukung desain kabel koaksial eksentrik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menaruh muatan garis bayangan di dalam rongga sehingga memunculkan singularitas palsu pada domain fisik $\rho < R$.</p>
  </details>
  <details>
  <summary><h3>E. Rapat Muatan Induksi dan Gaya Lateral pada Sistem Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi sudut rapat muatan permukaan $\sigma(\phi)$ dan memverifikasi kesesuaiannya dengan gaya integral Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspresi tertutup $\sigma(\phi)$ pada permukaan silinder dan memeriksa integral muatan totalnya.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\sigma(\phi) = -\varepsilon_0 \left.\frac{\partial V}{\partial \rho}\right|_{\rho=R}$; bentuk puncak konsentrasi muatan di sisi terdekat ($\phi=0$); verifikasi gaya melalui integral tekanan elektrostatik $\frac{\sigma^2}{2\varepsilon_0}\cos\phi\,R\,d\phi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat muatan induksi $\sigma(\phi)$ (C/m$^2$), faktor geometri $u = D/R > 1$, sudut azimut $\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada silinder dibumikan dengan muatan garis $+\lambda$ di $(D,0)$, diferensiasi potensial menghasilkan $\sigma(\phi) = -\frac{\lambda}{2\pi R}\frac{D^2-R^2}{D^2+R^2-2RD\cos\phi}$ [S-2]. Rasio maksimum terhadap minimum adalah $\frac{\sigma(0)}{\sigma(\pi)} = \left(\frac{D+R}{D-R}\right)^2$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $D = 2R$, rapat muatan di titik terdekat ($\phi=0$) tepat $9$ kali lebih rapat daripada di titik terjauh ($\phi=\pi$). Latihan: verifikasi secara numerik bahwa integral $\int_0^{2\pi} \sigma(\phi)R\,d\phi = -\lambda$ untuk $D/R = 2{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tembus listrik korona di udara ketika $|\sigma|/\varepsilon_0$ melampaui kuat tembus dielektrik (~3 MV/m).</p>
  <h4>Keterkaitan</h4><p>Menutup analisis silinder tunggal dan menyediakan parameter batas bagi sistem dua silinder (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arah gaya lokal dengan arah rapat muatan tanpa mengalikan dengan komponen $\cos\phi$ saat mengintegrasikan tekanan Maxwell.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dua Silinder Sejajar dan Kapasitansi Per Satuan Panjang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan prinsip lingkaran Apollonius untuk memperoleh kapasitansi dan impedansi karakteristik eksak saluran dua kawat sejajar serta kawat di atas bidang tanah.</p>
  <details>
  <summary><h3>A. Penempatan Dua Garis Bayangan pada Dua Silinder Identik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan lokasi eksak dua muatan garis bayangan di dalam dua silinder konduktor sejajar berjari-jari sama $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi efektif $d_{\text{eff}}$ dua garis bayangan $\pm\lambda$ sehingga kedua permukaan silinder sekaligus menjadi ekipotensial.</p>
  <h4>Poin bahasan</h4><p>Konstruksi simetri cermin terhadap bidang $x=0$; hubungan geometris antara jarak antarsumbu $D$, jari-jari $R$, dan posisi bayangan $s$ dari sumbu masing-masing silinder; syarat $D > 2R$ agar tidak bersentuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari masing-masing silinder $R$, jarak antarpusat sumbu $D$, jarak garis bayangan dari titik tengah $a = \sqrt{(D/2)^2 - R^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan meletakkan $+\lambda$ di $x=+a$ dan $-\lambda$ di $x=-a$, kedua lingkaran pusat $x = \pm D/2$ berjari-jari $R$ menjadi permukaan ekipotensial tepat ketika $a = \sqrt{(D/2)^2 - R^2}$ [S-3]. Selisih potensial keduanya adalah $\Delta V = \frac{\lambda}{\pi\varepsilon_0}\operatorname{arcosh}\left(\frac{D}{2R}\right)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 1{,}0\text{ cm}$ dan $D = 10{,}0\text{ cm}$, diperoleh $a = \sqrt{0{,}05^2 - 0{,}01^2} = 4{,}899\text{ cm}$, sedikit bergeser ke dalam dari pusat sumbu $5{,}0\text{ cm}$. Latihan: cek jarak $a$ jika $D = 2{,}5R$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk dua silinder sejajar panjang tak-berhingga di medium homogen; geometri asimetris dibahas di Subbab 11.D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil lingkaran Apollonius Subbab 10.A dan menyiapkan penurunan kapasitansi eksak (Subbab 11.B).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan garis bayangan terletak tepat di sumbu pusat silinder; aproksimasi itu hanya akurat saat $D \gg R$ [S-1].</p>
  </details>
  <details>
  <summary><h3>B. Kapasitansi Eksak vs Aproksimasi Kawat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rumus kapasitansi eksak $\operatorname{arcosh}$ dengan aproksimasi logaritma kawat tipis pada berbagai rasio $D/R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi per satuan panjang eksak dan mengevaluasi galat relatif aproksimasi kawat tipis.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak $C/L = \frac{\pi\varepsilon}{\operatorname{arcosh}(D/2R)}$; aproksimasi $C/L \approx \frac{\pi\varepsilon}{\ln(D/R)}$ untuk $D \gg 2R$; perilaku saat kedua silinder hampir bersentuhan ($D \to 2R^+$); impedansi karakteristik $Z_0 = \frac{\sqrt{\mu\varepsilon}}{C/L}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi per satuan panjang $C/L$ (F/m), permitivitas medium $\varepsilon = \varepsilon_0\varepsilon_r$, impedansi karakteristik $Z_0$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak (vakum/udara): $C/L = \frac{\pi\varepsilon_0}{\operatorname{arcosh}(D/(2R))}$ dan $Z_0 = \frac{\eta_0}{\pi}\operatorname{arcosh}\left(\frac{D}{2R}\right) \approx 120\operatorname{arcosh}\left(\frac{D}{2R}\right)\ \Omega$ [S-2]. Aproksimasi kawat tipis berlaku melalui identitas $\operatorname{arcosh}(u) \approx \ln(2u)$ untuk $u \gg 1$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: untuk $R = 1{,}0\text{ cm}$ dan $D = 10{,}0\text{ cm}$ ($D/2R = 5$), diperoleh $C/L = 12{,}134\text{ pF/m}$ (eksak) vs $12{,}080\text{ pF/m}$ (aproksimasi, galat $-0{,}45\%$), serta $Z_0 = 275{,}09\ \Omega$ di udara. Latihan: hitung galat relatif aproksimasi ketika $D = 3R$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan efek kulit (*skin effect*) dan rugi dielektrik pada frekuensi tinggi; hanya berlaku pada rezim kuasi-statik TEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar desain saluran transmisi *twin-lead* dan kabel sejajar pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $2$ di dalam argumen $\operatorname{arcosh}(D/(2R))$ sehingga keliru menghasilkan kapasitansi yang menyimpang.</p>
  </details>
  <details>
  <summary><h3>C. Kawat Silinder di Atas Bidang Konduktor Tanah</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip cermin pada bidang $x=0$ untuk menghitung kapasitansi kawat sejajar di atas tanah konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperoleh kapasitansi dan medan maksimum antara konduktor silinder dan bidang tanah dari separuh sistem dua silinder.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi bidang simetri $V=0$ dengan permukaan tanah datar; substitusi $D = 2h$ dan penggandaan kapasitansi (seri vs paralel); kuat medan listrik puncak di titik terbawah kawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sumbu kawat di atas tanah $h > R$, jari-jari kawat $R$, kapasitansi kawat-tanah $C_{\text{gnd}}/L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena tegangan kawat ke bidang tengah bernilai setengah tegangan antarkawat ($\Delta V/2$), diperoleh $C_{\text{gnd}}/L = 2(C_{\text{2-kawat}}/L) = \frac{2\pi\varepsilon_0}{\operatorname{arcosh}(h/R)}$ [S-2]. Untuk $h \gg R$, $C_{\text{gnd}}/L \approx \frac{2\pi\varepsilon_0}{\ln(2h/R)}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: kawat $R = 1{,}0\text{ cm}$ pada ketinggian $h = 5{,}0\text{ m}$ di atas tanah datar memiliki $C_{\text{gnd}}/L = 8{,}054\text{ pF/m}$ [S-4]. Latihan: tentukan kuat medan maksimum di permukaan bawah kawat saat kawat bertegangan $10\text{ kV}$ terhadap tanah.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tanah merupakan konduktor sempurna datar tanpa kekasaran, kelembapan tidak merata, maupun struktur sekitar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri dua silinder (Subbab 11.B) dengan teknik saluran udara tegangan tinggi dan *microstrip* sederhana (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Membagi dua kapasitansi dua silinder alih-alih mengalikannya dua kali saat beralih ke sistem satu kawat di atas tanah.</p>
  </details>
  <details>
  <summary><h3>D. Dua Silinder Berjari-jari Berbeda dan Eksentrik</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan konfigurasi dua silinder tak-identik termasuk kasus satu silinder berada di dalam silinder lain (koaksial eksentrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi garis bayangan umum untuk dua silinder sejajar dengan jari-jari $R_1 \neq R_2$.</p>
  <h4>Poin bahasan</h4><p>Persamaan jarak inversi simultan untuk dua lingkaran terpisah; perluasan ke kasus rongga koaksial eksentrik ($D < R_2 - R_1$); rumus kapasitansi kabel koaksial eksentrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari silinder $R_1, R_2$, jarak antarpusat sumbu $D$, jarak garis bayangan dari masing-masing pusat $d_1, d_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua silinder terpisah dengan $D > R_1+R_2$, garis bayangan berada di posisi $d_1 = \frac{D^2 + R_1^2 - R_2^2}{2D}$ dan $d_2 = \frac{D^2 + R_2^2 - R_1^2}{2D}$ relatif terhadap posisi bayangan bersama; kapasitansi kabel koaksial eksentrik mengikuti $C/L = \frac{2\pi\varepsilon}{\operatorname{arcosh}\left(\frac{R_1^2+R_2^2-D^2}{2R_1R_2}\right)}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa limit konsentris $D \to 0$ pada rumus koaksial eksentrik sehingga $\operatorname{arcosh}\left(\frac{R_1^2+R_2^2}{2R_1R_2}\right) = \ln(R_2/R_1)$, memulihkan $C/L = \frac{2\pi\varepsilon}{\ln(R_2/R_1)}$. Latihan: hitung kenaikan kapasitansi kabel koaksial ($R_1=2\text{ mm}, R_2=6\text{ mm}$) akibat eksentrisitas $D=2\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi tiga konduktor atau lebih yang membutuhkan matriks koefisien potensial Maxwell ($P_{ij}$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan silinder eksentrik dari Subbab 10.D dengan kuantitas kapasitansi praktis.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $+D^2$ dan $-D^2$ di pembilang argumen $\operatorname{arcosh}$ antara kasus dua silinder eksternal dan kasus koaksial internal.</p>
  </details>
  <details>
  <summary><h3>E. Energi Elektrostatik dan Gaya Tarik-Menarik Dua Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi tersimpan per satuan panjang dan gaya tarik antara dua silinder sejajar bermuatan berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan gaya tarik per satuan panjang melalui prinsip kerja maya terhadap perubahan jarak $D$.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi $W/L = \frac{\lambda^2}{2(C/L)} = \frac{1}{2}(C/L)(\Delta V)^2$; perbedaan tanda pada kondisi muatan tetap versus tegangan tetap; perhitungan gaya per satuan panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan per satuan panjang $W/L$ (J/m), gaya per satuan panjang $F/L$ (N/m), turunan $\frac{d}{dD}\operatorname{arcosh}(D/2R) = \frac{1}{\sqrt{D^2-4R^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada muatan tetap $\pm\lambda$, gaya tarik per satuan panjang adalah $F/L = -\left.\frac{\partial (W/L)}{\partial D}\right|_{\lambda} = -\frac{\lambda^2}{\pi\varepsilon_0\sqrt{D^2-4R^2}}$ [S-2]. Pada limit kawat tipis $D \gg 2R$, rumus ini menyederhana menjadi $F/L \approx -\frac{\lambda^2}{\pi\varepsilon_0 D}$ — tidak bergantung pada jari-jari kawat [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa bahwa $F/L = -\lambda^2/(2\pi\varepsilon_0 D) \times 2$ muncul karena masing-masing kawat merasakan medan dari kawat lawannya ($\frac{\lambda}{2\pi\varepsilon_0 D}$), bukan kesalahan faktor 2. Latihan: bandingkan $F/L$ eksak dan aproksimasi untuk $D = 3R$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup gaya elektrostatik statis; gaya magnetik Lorentz akibat arus searah/bolak-balik dibahas di buku Magnetostatika.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup geometri konduktor 2D sebelum beralih ke respons dielektrik lengkung pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa suku $\frac{1}{\sqrt{D^2-4R^2}}$ merupakan hasil turunan analitis fungsi invers hiperbolik $\operatorname{arcosh}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dipol, Bola Dielektrik, dan Batas Lengkung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji batas kemampuan metode bayangan pada permukaan dielektrik lengkung, membandingkan kasus bola dielektrik di medan seragam dengan garis bayangan kontinu.</p>
  <details>
  <summary><h3>A. Mengapa Batas Dielektrik Lengkung Tidak Cukup dengan Satu Muatan Titik Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara analitis alasan muatan titik di depan bola dielektrik gagal diselesaikan hanya dengan satu muatan titik bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan ketidakkonsistenan syarat batas dielektrik pada permukaan bola jika hanya dipasang satu muatan bayangan.</p>
  <h4>Poin bahasan</h4><p>Syarat batas $V_1 = V_2$ dan $\varepsilon_1 \partial_r V_1 = \varepsilon_2 \partial_r V_2$ di $r = R$; kegagalan pemetaan inversi tunggal akibat kopling mode multipol $l$; munculnya kebutuhan garis bayangan kontinu (Neumann).</p>
  <h4>Definisi &amp; notasi</h4><p>Permitivitas dalam $\varepsilon_2$ dan luar $\varepsilon_1$, polinomial Legendre $P_l(\cos\theta)$, parameter kontras $\kappa = \frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ekspansi multipol bola dielektrik, koefisien refleksi setiap mode $l$ bernilai $R_l = -\frac{l(\varepsilon_2-\varepsilon_1)}{l\varepsilon_2 + (l+1)\varepsilon_1}$ [S-2]. Karena $R_l$ bergantung pada $l$, tidak ada satu muatan titik bayangan tunggal yang sanggup memenuhi seluruh mode sekaligus; hanya pada batas $\varepsilon_2 \to \infty$ (konduktor) semua $R_l \to -1$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\varepsilon_2/\varepsilon_1 = 4$, $R_1 = -3/6 = -0{,}500$ sedangkan $R_2 = -6/11 = -0{,}545$ dan $R_\infty = -0{,}600$. Latihan: hitung $R_1, R_3, R_{10}$ untuk $\varepsilon_2/\varepsilon_1 = 80$ (air).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema Green kontinu penuh; berfokus pada intuisi fisis dan kriteria eksak kapan metode bayangan sederhana masih bekerja.</p>
  <h4>Keterkaitan</h4><p>Menjadi kelanjutan alami antarmuka dielektrik datar (Bab 9) dan jembatan menuju perbandingan metode separasi variabel (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi rumus bayangan bidang dielektrik $q' = -\frac{\varepsilon_2-\varepsilon_1}{\varepsilon_2+\varepsilon_1}q$ langsung ke bola dielektrik tanpa koreksi suku $(l+1)$.</p>
  </details>
  <details>
  <summary><h3>B. Bola Dielektrik Linear dalam Medan Listrik Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan medan di dalam dan di luar bola dielektrik homogen dalam medan luar $\mathbf{E}_0$ memakai analogi dipol bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung medan dalam seragam $\mathbf{E}_{\text{in}}$ dan momen dipol induksi $\mathbf{p}_{\text{ind}}$ dari bola dielektrik.</p>
  <h4>Poin bahasan</h4><p>Superposisi potensial luar (medan seragam + dipol efektif di pusat); potensial dalam seragam; pencocokan dua syarat batas pada $r = R$; limit bola konduktor $\varepsilon_r \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik seragam luar $E_0$, jari-jari bola $R$, permitivitas relatif $\varepsilon_r$, momen dipol induksi $p_{\text{ind}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola dielektrik di udara: $E_{\text{in}} = \frac{3}{\varepsilon_r + 2} E_0$ dan $p_{\text{ind}} = 4\pi\varepsilon_0 R^3 \frac{\varepsilon_r - 1}{\varepsilon_r + 2} E_0$ [S-1]. Perhatikan bahwa pada limit $\varepsilon_r \to \infty$, $E_{\text{in}} \to 0$ dan $p_{\text{ind}} \to 4\pi\varepsilon_0 R^3 E_0$ (memulihkan bola konduktor) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: bola dielektrik $\varepsilon_r = 4{,}0$, $R = 5{,}0\text{ cm}$ dalam medan $E_0 = 1000\text{ V/m}$ menghasilkan $E_{\text{in}} = 500{,}0\text{ V/m}$ dan $p_{\text{ind}} = 6{,}954\text{ pC}\cdot\text{m}$. Latihan: hitung nilai $E_{\text{in}}$ untuk bola kaca ($\varepsilon_r = 6$) dan gelembung udara dalam minyak ($\varepsilon_1=2{,}2, \varepsilon_2=1$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk medan luar yang seragam secara spasial dan bola dielektrik homogen isotropik tanpa muatan bebas.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan peran gambar dipol sebagai ekstensi metode bayangan dan menjadi prasyarat gaya dielektroforetik (Subbab 12.E).</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan di dalam bola dielektrik sekadar $E_0/\varepsilon_r$ seperti pelat tak-berhingga; efek depolarisasi bola menghasilkan faktor $\frac{3}{\varepsilon_r+2}$ [S-1].</p>
  </details>
  <details>
  <summary><h3>C. Konsep Bayangan Garis Kontinu (Model Kelvin–Neumann)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan representasi bayangan garis kontinu untuk muatan titik di luar bola dielektrik homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis bentuk integral bayangan garis dari pusat bola $r=0$ hingga titik Kelvin $b = R^2/a$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan suku titik Kelvin dan ekor garis kontinu; rapat muatan garis bayangan $\lambda'(r') \propto (r'/b)^\gamma$ dengan eksponen $\gamma = \frac{\varepsilon_1}{\varepsilon_1+\varepsilon_2}$; sifat konvergensi integral di titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik Kelvin $b = R^2/a$, eksponen dielektrik $\gamma = \frac{\varepsilon_1}{\varepsilon_1+\varepsilon_2}$, rapat bayangan garis $\lambda'(r')$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk muatan titik $q$ di $a > R$ luar bola dielektrik: bayangan terdiri dari satu muatan titik $q' = -\frac{\varepsilon_2-\varepsilon_1}{\varepsilon_2+\varepsilon_1}\frac{R}{a}q$ di $b = R^2/a$ ditambah muatan garis kontinu $\lambda'(r') = \frac{\varepsilon_2-\varepsilon_1}{\varepsilon_2+\varepsilon_1}\frac{\gamma q}{R}\left(\frac{r'}{b}\right)^{\gamma-1}$ sepanjang $0 \le r' \le b$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $\varepsilon_2 \to \infty$, eksponen $\gamma \to 0$ sehingga rapat garis kontinu lenyap dan tersisa tepat muatan titik bayangan konduktor $q' = -(R/a)q$ di $b$. Latihan: buktikan bahwa total muatan bayangan (titik + integral garis) tepat bernilai nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pembuktian deret penuhnya; difokuskan pada interpretasi fisis dan verifikasi kasus batas ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menjembatani gap konseptual antara Bab 4 (bola konduktor) dan Bab 13 (separasi variabel deret Legendre).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda muatan bayangan garis sama dengan muatan titik Kelvin; keduanya berlawanan tanda agar total muatan induksi bola netral tetap nol.</p>
  </details>
  <details>
  <summary><h3>D. Bola Konduktor dalam Medan Listrik Seragam (Kasus Limit)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kembali metode bayangan sepasang muatan besar $\pm q$ sangat jauh dengan dipol bayangan di pusat bola konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan potensial bola konduktor dibumikan dalam medan seragam menggunakan limit dua muatan sumber $\pm q$ pada jarak $d \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi medan seragam dari dua muatan $\pm q$ di $z = \pm d$ dengan $E_0 = \frac{2kq}{d^2}$; kedua muatan bayangan di $z = \pm R^2/d$; pembentukan dipol bayangan eksak $p_{\text{ind}} = 4\pi\varepsilon_0 R^3 E_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak sumber pembangkit $d \gg R$, momen dipol bayangan $p_{\text{ind}}$, konsentrasi medan permukaan $E(R,\theta) = 3E_0\cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan dua bayangan $q'_{\pm} = \mp \frac{R}{d}q$ pada posisi $z'_{\pm} = \pm \frac{R^2}{d}$. Momen dipol bayangan adalah $p_{\text{ind}} = q'_{+} \cdot 2z'_{+} = 2\frac{R^3}{d^2}q = 4\pi\varepsilon_0 R^3 E_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di kutub bola ($\theta=0$), kuat medan permukaan melonjak menjadi $3E_0$, menjadi alasan penting penghindaran tonjolan logam tajam pada peralatan tegangan tinggi. Latihan: hitung rapat muatan permukaan $\sigma(\theta)$ dan total muatan induksi di belahan atas bola.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk bola konduktor ideal tanpa efek emisi elektron lapangan (*field emission*).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara elegan antara metode bayangan (Bab 4) dan superposisi medan luar (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sifat bahwa muatan total induksi pada bola konduktor tetap nol meski medan lokalnya mencapai $3E_0$.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Singkat: Dielektroforesis Partikel Bola</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya yang dialami partikel dielektrik netral dalam medan listrik tak-seragam menggunakan model dipol induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dielektroforetik (DEP) dan menentukan kapan partikel tertarik ke daerah medan kuat (pDEP) atau tertolak (nDEP).</p>
  <h4>Poin bahasan</h4><p>Rumus gaya dipol $\mathbf{F} = (\mathbf{p}\cdot\nabla)\mathbf{E}$; faktor Clausius–Mossotti $K_{\text{CM}} = \frac{\varepsilon_2-\varepsilon_1}{\varepsilon_2+2\varepsilon_1}$; perbedaan polarisasi positif dan negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Clausius–Mossotti $K_{\text{CM}}$, gradien kuadrat medan $\nabla|\mathbf{E}|^2$, gaya DEP $\mathbf{F}_{\text{DEP}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk partikel bola kecil berjari-jari $R$ dalam medium $\varepsilon_1$: $\mathbf{F}_{\text{DEP}} = 2\pi\varepsilon_1 R^3 \left(\frac{\varepsilon_2-\varepsilon_1}{\varepsilon_2+2\varepsilon_1}\right)\nabla|\mathbf{E}|^2$ [S-4]. Jika $\varepsilon_2 > \varepsilon_1$, partikel bergerak menuju medan terkuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel biologis atau partikel kaca ($\varepsilon_2 = 6$) dalam air ($\varepsilon_1 = 80$) mengalami $K_{\text{CM}} = -74/92 = -0{,}804$ (nDEP) sehingga terdorong menjauhi ujung elektroda. Latihan: hitung nilai $K_{\text{CM}}$ untuk tetes air dalam minyak ($\varepsilon_1 = 2{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas respons dielektrik kompleks bergantung frekuensi $\varepsilon^*(\omega)$ untuk arus bolak-balik.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kegunaan langsung model dipol bayangan di luar elektrostatika murni sebelum membandingkan metode PDE pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap partikel bermuatan netral nol tidak akan merasakan gaya dalam medan listrik apa pun; dalam medan tak-seragam, gaya dipol induksi tetap bekerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perbandingan Metode Bayangan dengan Separasi Variabel dan Fungsi Green</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi analitis metode bayangan terhadap teknik solusi masalah nilai batas lain seperti separasi variabel dan fungsi Green tanpa masuk ke komputasi numerik PDE.</p>
  <details>
  <summary><h3>A. Hubungan Langsung Metode Bayangan dengan Fungsi Green</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa metode bayangan pada hakikatnya adalah konstruksi eksplisit fungsi Green Dirichlet $G_D(\mathbf{r},\mathbf{r}')$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi Green elektrostatik untuk ruang setengah dan bola konduktor dari konfigurasi muatan bayangan.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi Green $\nabla^2 G_D(\mathbf{r},\mathbf{r}') = -4\pi\delta^3(\mathbf{r}-\mathbf{r}')$ dengan $G_D|_{\partial\Omega} = 0$; simetri $G_D(\mathbf{r},\mathbf{r}') = G_D(\mathbf{r}',\mathbf{r})$; rumus solusi integral boundary untuk potensial sebarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Green Dirichlet $G_D(\mathbf{r},\mathbf{r}')$, titik sumber $\mathbf{r}'$, titik bayangan $\mathbf{r}'_{\text{img}}$, potensial batas $V(\mathbf{r}')$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ruang setengah $z > 0$: $G_D(\mathbf{r},\mathbf{r}') = \frac{1}{|\mathbf{r}-\mathbf{r}'|} - \frac{1}{|\mathbf{r}-\mathbf{r}'_{\text{img}}|}$ [S-2]. Untuk sebarang distribusi batas $V_0(x',y')$ di $z'=0$, potensialnya adalah $V(\mathbf{r}) = -\frac{1}{4\pi}\iint V_0(x',y')\left.\frac{\partial G_D}{\partial z'}\right|_{z'=0}dx'dy'$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung turunan normal $-\left.\frac{\partial G_D}{\partial z'}\right|_{z'=0} = \frac{2z}{[(x-x')^2+(y-y')^2+z^2]^{3/2}}$ untuk memperoleh kembali formula integral Poisson setengah ruang. Latihan: tuliskan $G_D(\mathbf{r},\mathbf{r}')$ untuk bola berjari-jari $R$ dari hasil Bab 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Green Neumann maupun teori operator diferensial umum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode geometris intuitif Bab 2–6 dengan formulasi formal Jackson [S-2] dan mempersiapkan perbandingan separasi variabel (Subbab 13.B).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $4\pi$ atau tanda negatif pada konvensi satuan SI dibanding konvensi Gaussian Jackson [S-2].</p>
  </details>
  <details>
  <summary><h3>B. Metode Bayangan vs Separasi Variabel (Kartesius dan Sferis)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi bentuk tertutup metode bayangan terhadap solusi deret tak-berhingga separasi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara metode bayangan atau separasi variabel berdasarkan geometri batas dan kebutuhan evaluasi dekat sumber.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kecepatan konvergensi; perilaku singularitas dekat muatan titik pada ekspansi deret Legendre/Fourier; contoh kesetaraan hasil antara dua bidang sejajar (deret bayangan vs deret Fourier).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju konvergensi, ekspansi multipol Legendre $\sum_l \frac{r_<^l}{r_>^{l+1}} P_l(\cos\gamma)$, representasi tertutup (*closed-form*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola konduktor: deret Legendre $V(r,\theta) = \frac{q}{4\pi\varepsilon_0}\sum_{l=0}^\infty \left(\frac{r_<^l}{r_>^{l+1}} - \frac{R^{2l+1}}{(ra)^{l+1}}\right) P_l(\cos\theta)$ dapat dijumlahkan eksak menjadi tepat dua suku bayangan Bab 4 [S-2]. Di titik dekat permukaan ($r \approx R$), deret Legendre konvergen sangat lambat sedangkan rumus bayangan eksak dalam dua suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $a = 1{,}1R$ dan $r = R$, evaluasi deret Legendre butuh puluhan suku untuk akurasi $1\%$, sementara dua muatan bayangan memberi akurasi mesin. Latihan: tulis dua suku pertama deret bayangan dan deret Legendre untuk $a = 5R$ lalu bandingkan selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode numerik elemen hingga (FEM) atau beda hingga (FDM) yang merupakan cakupan bidang Matematika.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan mengapa metode bayangan tetap diajarkan berdampingan dengan teknik ekspansi ortogonal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi deret tak-berhingga dan solusi metode bayangan sebagai dua solusi fisika yang berbeda padahal keduanya dijamin identik oleh teorema keunikan.</p>
  </details>
  <details>
  <summary><h3>C. Kasus yang Memerlukan Deret Bayangan vs Solusi Eksak Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan geometri konduktor berdasarkan jumlah muatan bayangan yang diperlukan (berhingga vs tak-berhingga).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu segera memprediksi apakah suatu konfigurasi batas menghasilkan jumlah bayangan berhingga, tak-berhingga, atau tak bisa dipecahkan dengan bayangan diskret.</p>
  <h4>Poin bahasan</h4><p>Geometri bidang tunggal ($N=1$); sudut $\alpha = \pi/n$ ($N=2n-1$); dua bidang sejajar ($N=\infty$); sudut irasional $\alpha/\pi \notin \mathbb{Q}$; kotak persegi panjang 3D (kisi 3D bayangan).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah bayangan $N$, kondisi sudut pembagi bulat $\pi/\alpha \in \mathbb{N}$, ruang kisi bayangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kisi kriteria: (1) Bidang tunggal atau bola tunggal: $N = 1$ (eksak sederhana). (2) Sudut irisan dua bidang $\alpha = \pi/n$: $N = 2n - 1$ [S-1]. (3) Dua bidang sejajar: $N = \infty$ (deret konvergen cepat di tengah). (4) Kubus/kotak berongga: kisi bayangan 3D tak-berhingga dengan tanda bolak-balik $(-1)^{i+j+k}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotak persegi $L_x \times L_y \times L_z$ dapat direpresentasikan secara formal oleh kisi bayangan tiga dimensi, tetapi konvergensinya lambat di dekat muatan sehingga dalam praktik sering dipadukan dengan transformasi Fourier. Latihan: tentukan nilai $N$ untuk sudut $30^\circ, 45^\circ, 60^\circ, 90^\circ$, dan $120^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman penjumlahan Ewald untuk mempercepat konvergensi kisi tak-berhingga.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh geometri dari Bab 2–11 dalam satu matriks keputusan praktis (Subbab 13.D).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sudut tumpul $120^\circ$ selalu menghasilkan jumlah bayangan berhingga; hanya sudut $\alpha = 180^\circ/n$ ($90^\circ, 60^\circ, 45^\circ, \dots$) yang tertutup secara diskret [S-1].</p>
  </details>
  <details>
  <summary><h3>D. Matriks Pemilihan Metode Analitis Masalah Nilai Batas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur keputusan sistematis untuk memilih teknik elektrostatika terbaik berdasarkan geometri dan simetri soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara rasional di antara Hukum Gauss, Metode Bayangan, Separasi Variabel, dan Pemetaan Konformal 2D.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan empat metode analitis; kriteria simetri batas; kriteria jumlah media dielektrik; kebutuhan bentuk tertutup di dekat sumber titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri geometri, syarat batas Dirichlet/Neumann, dimensi ruang (2D/3D), orde singularitas lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan: (1) Jika simetri Gauss terpenuhi tanpa batas kompleks $\to$ Hukum Gauss. (2) Jika batas berupa bidang/sudut $\pi/n$/bola/silinder dengan sumber titik atau garis $\to$ Metode Bayangan. (3) Jika batas berpotensi non-seragam $V(\theta)$ atau rongga kotak $\to$ Separasi Variabel. (4) Jika geometri 2D bersudut tak-rasional $\to$ Pemetaan Konformal (hanya disebut sebagai rujukan lintas bidang) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung potensi bola berongga dengan belahan utara $+V_0$ dan selatan $-V_0$ — pilih separasi variabel (bukan bayangan). Sebaliknya, muatan titik di depan bidang dibumikan — pilih bayangan. Latihan: klasifikasikan 4 skenario elektrostatika nyata ke dalam metode yang paling efisien.</p>
  <h4>Batas Cakupan</h4><p>Tidak melatih teknik pemetaan konformal bilangan kompleks ataupun algoritma penyelesaian numerik PDE.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi masalah gabungan superposisi dan medan eksternal pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggunaan metode bayangan pada soal bola berpotensial tidak seragam $V_0\cos\theta$ padahal tidak terdapat muatan sumber bebas.</p>
  </details>
  <details>
  <summary><h3>E. Konvergensi dan Pengujian Silang Antar-Metode</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi silang numerik sederhana di beberapa titik uji untuk memastikan solusi bayangan identik dengan ekspansi multipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan antara potensial bayangan dan suku-suku awal ekspansi multipol pada medan jauh ($r \gg a, R$).</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $1/|\mathbf{r}-\mathbf{r}'|$ untuk $r \gg R$; pencocokan suku monopol ($1/r$) dan dipol ($1/r^2$); pemeriksaan batas Dirichlet langsung pada titik uji permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi medan jauh (*far-field*), momen monopol $Q_{\text{tot}}$, momen dipol efektif $\mathbf{p}_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada bola konduktor dibumikan dengan muatan $q$ di $a > R$: jumlahkan $q$ dan $q' = -(R/a)q$ untuk suku monopol $Q_{\text{tot}} = q(1 - R/a)$ [S-1]. Momen dipol relatif terhadap pusat bola adalah $p_z = qa + q'b = q(a - R^3/a^2)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $a = 2R$, diperoleh $Q_{\text{tot}} = 0{,}5q$ dan $p_z = 1{,}75qR$, tepat sama dengan suku $l=0$ dan $l=1$ deret Legendre. Latihan: verifikasi suku kuadrupol $l=2$ dari pasangan muatan $(q, q')$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi dilakukan secara analitis aljabar tanpa mensyaratkan penulisan perangkat lunak simulasi PDE.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kebiasaan validasi mandiri sebelum masuk ke kasus kombinasi superposisi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa posisi muatan bayangan $b = R^2/a$ ikut menyumbang momen dipol $q'b$ walaupun besarnya kecil saat $a \gg R$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Superposisi dengan Medan Luar dan Teorema Resiprositas Green</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan metode bayangan dengan medan listrik eksternal seragam dan memanfaatkan Teorema Resiprositas Green untuk menghitung muatan induksi total tanpa integrasi permukaan.</p>
  <details>
  <summary><h3>A. Prinsip Superposisi Linear pada Masalah Nilai Batas Campuran</h3></summary>
  <p><strong>Catatan:</strong> Memecah masalah batas kompleks menjadi jumlah solusi bayangan murni dan solusi potensial homogen eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dekomposisi linear $V = V_{\text{sumber+bayangan}} + V_{\text{medan luar}}$ sambil menjaga seluruh syarat batas tetap terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Linearitas operator Laplacian $\nabla^2$; dekomposisi syarat batas Dirichlet homogen dan tak-homogen; syarat bahwa tiap komponen tetap harus menghormati geometri konduktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial total $V = V_1 + V_2$, operator linear $\nabla^2$, komponen homogen $V_h$ dengan $\nabla^2 V_h = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $V_1$ memenuhi $\nabla^2 V_1 = -\rho/\varepsilon_0$ dengan $V_1|_{\partial\Omega} = 0$, dan $V_2$ memenuhi $\nabla^2 V_2 = 0$ dengan $V_2|_{\partial\Omega} = V_{\text{batas}}$, maka $V = V_1 + V_2$ adalah satu-satunya solusi eksak sistem [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan titik $q$ berada di antara dua pelat konduktor sejajar berpotensial $0$ dan $V_0$; solusi total adalah deret bayangan Bab 7 ditambah potensial linier $V_2(z) = V_0 z / d$. Latihan: hitung gaya total pada muatan $q$ akibat kedua kontribusi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk material dielektrik non-linear maupun media feroelektrik dengan histeresis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode bayangan Bab 2–7 dengan medan luar seragam dan menjadi dasar Subbab 14.B–14.E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan potensial medan seragam $-E_0 z$ tanpa memasang dipol bayangan pada bola konduktor sehingga syarat batas permukaan bola rusak.</p>
  </details>
  <details>
  <summary><h3>B. Muatan Titik di Atas Bidang Konduktor dalam Medan Luar Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gaya total dan kondisi pelepasan (*lift-off*) partikel bermuatan dari permukaan konduktor datar akibat medan vertikal eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kuat medan kritis $E_0$ saat gaya angkat eksternal mengalahkan gaya tarik bayangan.</p>
  <h4>Poin bahasan</h4><p>Kombinasi medan bayangan dan medan vertikal $E_0$; keberadaan titik kesetimbangan tidak stabil pada jarak $d_{\text{eq}}$; aplikasi fisik pada partikel debu bermuatan dan emisi elektroda.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik luar vertikal $E_0$, jarak dari bidang $z$, gaya total $F_z(z) = qE_0 - \frac{kq^2}{4z^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya netto pada muatan $q$ di atas bidang konduktor berpotensial nol dalam medan vertikal $+E_0\hat{\mathbf{z}}$ adalah $F_z(z) = qE_0 - \frac{kq^2}{4z^2}$ [S-3]. Jarak kesetimbangan tidak stabil terjadi saat $F_z = 0$, yakni $z_{\text{eq}} = \frac{1}{2}\sqrt{\frac{kq}{E_0}}$ (dengan tanda $qE_0 > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $q = 1{,}0\text{ nC}$ dan $E_0 = 10\text{ kV/m}$, diperoleh $z_{\text{eq}} = 0{,}5\sqrt{\frac{8{,}988\times 10^9\cdot 10^{-9}}{10^4}} = 1{,}50\text{ cm}$. Latihan: hitung beda energi potensial maksimum yang harus dilewati muatan untuk lolos dari tarikan bayangan (*efek Schottky* klasik).</p>
  <h4>Batas Cakupan</h4><p>Model klasik tidak memperhitungkan penerowosan kuantum (efek Fowler–Nordheim) pada skala nanometer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung gaya bayangan Bab 2 dengan aplikasi fisika permukaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan $q$ pasti terangkat dari jarak sangat kecil $z \to 0$ selama $E_0 > 0$; gaya bayangan $1/z^2$ selalu mendominasi pada jarak dekat.</p>
  </details>
  <details>
  <summary><h3>C. Bola Konduktor Terhubung Potensial $V_0$ di Hadapan Muatan Titik dan Medan Luar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun solusi superposisi lengkap tiga suku untuk bola konduktor pada potensial tetap $V_0$ di lingkungan medan seragam $E_0$ dan muatan titik luar $q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya total dan total muatan pada bola konduktor dalam kondisi batas majemuk.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi empat suku: muatan luar $q$, bayangan titik $q' = -(R/a)q$, muatan pusat $q_c = 4\pi\varepsilon_0 R V_0 - q'$, dan dipol bayangan $p_{\text{ind}} = 4\pi\varepsilon_0 R^3 E_0$; interaksi silang antarkomponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial konduktor $V_0$, medan luar $E_0$, dipol induksi $p_{\text{ind}}$, muatan pusat $q_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial luar bola ($r \ge R$) adalah $V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\left(\frac{q}{|\mathbf{r}-\mathbf{a}|} + \frac{q'}{|\mathbf{r}-\mathbf{b}|} + \frac{q_c}{r}\right) - E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta$ [S-2]. Total muatan pada bola tepat bernilai $Q_{\text{tot}} = q' + q_c = 4\pi\varepsilon_0 R V_0 - \frac{R}{a}q$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $V_0 = 0$ (dibumikan), $q_c = 0$ dan medan luar $E_0$ tidak mengubah total muatan induksi bola karena kontribusi dipol bayangan memiliki muatan total nol. Latihan: tuliskan gaya total yang dirasakan muatan $q$ saat berada di sumbu $z$ positif ($\theta = 0$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jarak $a > R$ dan bola tidak mengalami pelepasan korona lokal di permukaan.</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 4, Bab 5, dan Subbab 12.D dalam satu formulasi terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan potensial konduktor $V_0$ secara langsung di seluruh ruang tanpa menyertakan faktor peluruhan $R/r$.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Resiprositas Green: Konsep dan Bukti Singkat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Teorema Resiprositas Green untuk dua keadaan elektrostatik berbeda pada geometri konduktor yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas $\sum_i Q_i^{(1)} V_i^{(2)} = \sum_i Q_i^{(2)} V_i^{(1)}$ untuk melewati integrasi rapat muatan permukaan yang rumit.</p>
  <h4>Poin bahasan</h4><p>Identitas Green kedua pada domain di antara konduktor; sifat simetri matriks kapasitansi $C_{ij} = C_{ji}$; strategi memilih 'keadaan pembanding' (*auxiliary state*) yang sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan fisik $(1)$ dan keadaan bantu $(2)$, muatan konduktor $Q_i$, potensial konduktor $V_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem konduktor tetap dengan muatan ruang $\rho$: $\int \rho_1 V_2\,d\tau + \sum_i Q_i^{(1)} V_i^{(2)} = \int \rho_2 V_1\,d\tau + \sum_i Q_i^{(2)} V_i^{(1)}$ [S-3]. Pilih keadaan $(2)$ tanpa muatan ruang ($\rho_2 = 0$) dengan konduktor target berpotensial $1$ dan konduktor lain $0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan kembali muatan induksi $Q = -q(d-z)/d$ pada pelat bawah dari dua pelat sejajar (Bab 7) hanya dalam dua baris memakai keadaan bantu $V_2(z) = 1 - z/d$. Latihan: turunkan kembali muatan induksi $q' = -(R/a)q$ pada bola konduktor dibumikan (Bab 4) memakai keadaan bantu $V_2(r) = R/r$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan medium dielektrik linear dan isotropik; tidak berlaku pada media non-linear.</p>
  <h4>Keterkaitan</h4><p>Memberikan metode verifikasi super-cepat terhadap seluruh total muatan induksi pada Bab 2–11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah bentuk fisik atau posisi konduktor di antara keadaan $(1)$ dan keadaan $(2)$ — geometri seluruh konduktor wajib identik.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Shockley–Ramo untuk Arus Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan arus sesaat yang mengalir ke elektroda konduktor ketika sebuah muatan titik bergerak di dekatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus induksi $I(t)$ pada elektroda detektor memakai medan pembobot (*weighting field*) yang diperoleh dari resiprositas Green.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi muatan induksi terhadap waktu; definisi potensial pembobot $V_w$ dan medan pembobot $\mathbf{E}_w$; penerapan pada detektor partikel pelat sejajar dan koaksial.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus induksi $I(t)$ (A), kecepatan muatan $\mathbf{v}(t)$, medan pembobot $\mathbf{E}_w = -\nabla V_w$ (m$^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berdasarkan teorema resiprositas Green, arus sesaat masuk ke elektroda target akibat muatan $q$ yang bergerak dengan kecepatan $\mathbf{v}$ adalah $I(t) = -q\,\mathbf{v}\cdot\mathbf{E}_w(\mathbf{r})$ [S-4], dengan $V_w = 1$ pada elektroda target dan $0$ pada semua elektroda lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di antara dua pelat sejajar berjarak $d$, $\mathbf{E}_w = -\frac{1}{d}\hat{\mathbf{z}}$, sehingga muatan $q$ yang bergerak pada kecepatan konstan $v_z$ menimbulkan pulsa arus persegi eksak $I = \frac{qv_z}{d}$ selama berada di celah. Latihan: hitung bentuk fungsi arus $I(r)$ untuk muatan bergerak radial dalam detektor silinder koaksial.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim kuasi-statik di mana waktu transit muatan jauh lebih lama daripada waktu rambat gelombang elektromagnetik melintasi detektor.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung kuat antara elektrostatika analitis dan aplikasi instrumen fisika/teknik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus baru muncul ketika muatan secara fisik menabrak elektroda; arus induksi mulai mengalir seketika begitu muatan bergerak di ruang antar-elektroda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Teknik: Saluran Transmisi, Kapasitansi, dan Pertanahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hasil eksak metode bayangan ke persoalan rekayasa nyata: impedansi saluran dua kawat, kapasitansi parasitik jalur PCB, dan sistem elektroda pentanahan.</p>
  <details>
  <summary><h3>A. Impedansi Karakteristik Saluran Dua Kawat (*Twin-Lead*)</h3></summary>
  <p><strong>Catatan:</strong> Merancang parameter geometri saluran transmisi dua kawat sejajar menggunakan rumus eksak $\operatorname{arcosh}$ dari Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio jarak terhadap jari-jari kawat $D/R$ untuk memenuhi target impedansi karakteristik $Z_0$ tertentu pada medium dielektrik homogen.</p>
  <h4>Poin bahasan</h4><p>Hubungan $Z_0 = \frac{120}{\sqrt{\varepsilon_r}}\operatorname{arcosh}\left(\frac{D}{2R}\right)$; pemilihan bahan isolator polietilena ($\varepsilon_r \approx 2{,}25$); keterbatasan rugi radiasi pada rasio $D/\lambda$ tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik $Z_0$ ($\Omega$), permitivitas relatif isolator $\varepsilon_r$, jarak antarsumbu $D$, jari-jari konduktor $R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan membalik rumus kapasitansi eksak Bab 11.B: $Z_0 = \frac{1}{v_p (C/L)} = \frac{120}{\sqrt{\varepsilon_r}}\operatorname{arcosh}\left(\frac{D}{2R}\right)\ \Omega$, sehingga $D = 2R\cosh\left(\frac{Z_0\sqrt{\varepsilon_r}}{120}\right)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: saluran *twin-lead* tembaga ($R = 0{,}5\text{ mm}$, $D = 8{,}0\text{ mm}$) dalam isolator $\varepsilon_r = 2{,}25$ memiliki $Z_0 = 221{,}49\ \Omega$. Latihan: hitung jarak $D$ yang dibutuhkan agar kabel di udara ($\varepsilon_r = 1$) memiliki $Z_0 = 300\ \Omega$ bila $R = 0{,}5\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan medium dielektrik seragam menyeluruh di sekitar kedua kawat (mengabaikan bentuk pita tipis berlubang di udara).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara langsung persamaan Bab 11 ke desain saluran transmisi frekuensi radio.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka $\varepsilon_r$ isolator untuk perhitungan udara atau melupakan faktor $\sqrt{\varepsilon_r}$ pada penyebut $Z_0$.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitansi Parasitik Kawat dan Jalur Sinyal di Atas Bidang Tanah</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan kapasitansi parasitik konduktor penghubung di atas pelat ground memakai model bayangan kawat-bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapasitansi parasitik per satuan panjang antara kawat sinyal dan bidang pentanahan serta dampaknya pada konstanta waktu $RC$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan kembali rumus $C/L = \frac{2\pi\varepsilon_0\varepsilon_r}{\operatorname{arcosh}(h/R)}$; efek jarak $h$ terhadap *crosstalk* kapasitif; korelasi kualitatif dengan impedansi jalur *microstrip*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi parasitik $C_p/L$ (pF/m), tinggi konduktor di atas ground plane $h$, jarak antarkawat $s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kawat sejajar bidang tanah di udara: $C_p/L = \frac{2\pi\varepsilon_0}{\operatorname{arcosh}(h/R)}$ [S-2]. Pengurangan jarak $h$ menurunkan induktansi loop namun menaikkan kapasitansi parasitik terhadap tanah [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan kawat $R = 0{,}5\text{ mm}$ dari $h = 10\text{ mm}$ menjadi $h = 2\text{ mm}$ meningkatkan $C_p/L$ secara signifikan dari $15{,}1\text{ pF/m}$ menjadi $26{,}9\text{ pF/m}$. Latihan: hitung rasio *crosstalk* kopling kapasitif dari kawat sumber berjarak $s$ menggunakan pasangan bayangan empat kawat.</p>
  <h4>Batas Cakupan</h4><p>Untuk jalur PCB pipih (*microstrip*) berpenampang persegi panjang di atas substrat FR-4 non-homogen, koreksi empiris dan simulasi medan tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 11.C dengan analisis integritas sinyal elektronik modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konduktor bayangan di bawah bidang tanah ketika menghitung kopling antar dua jalur sinyal paralel.</p>
  </details>
  <details>
  <summary><h3>C. Kopling Elektrostatik Antara Saluran Udara Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien potensial induksi dari kawat saluran transmisi overhead ke kawat telekomunikasi atau pagar logam di dekatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun koefisien potensial Maxwell $P_{ij}$ dari jarak langsung $d_{ij}$ dan jarak ke bayangan tanah $D_{ij}$.</p>
  <h4>Poin bahasan</h4><p>Representasi bayangan cermin pada permukaan tanah datar; perhitungan matriks koefisien potensial $P_{ii} = \frac{1}{2\pi\varepsilon_0}\ln\frac{2h_i}{R_i}$ dan $P_{ij} = \frac{1}{2\pi\varepsilon_0}\ln\frac{D_{ij}}{d_{ij}}$; estimasi tegangan induksi terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak langsung antarkawat $d_{ij}$, jarak kawat $i$ ke bayangan kawat $j$ yakni $D_{ij}$, tinggi kawat $h_i$, jari-jari $R_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Potensial yang terinduksi pada konduktor kedua yang mengambang (bebas arus) akibat kawat pertama bertegangan $V_1$ adalah $V_2 \approx \frac{P_{12}}{P_{11}} V_1 = \frac{\ln(D_{12}/d_{12})}{\ln(2h_1/R_1)} V_1$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat tegangan tinggi $h_1 = 10\text{ m}, R_1 = 1{,}5\text{ cm}$ dapat menginduksikan beberapa ribu volt pada kawat paralel tak-dibumikan yang berjarak $5\text{ m}$ di sampingnya. Latihan: hitung $V_2/V_1$ jika $h_1 = 10\text{ m}, h_2 = 3\text{ m}$, dan jarak horizontal $4\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung kopling kapasitif elektrostatik frekuensi rendah; kopling induktif magnetik arus beban bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan alasan penting pentanahan kawat pagar atau pipa logam di sepanjang koridor saluran udara tegangan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak horizontal semata dalam perhitungan logaritma tanpa memperhitungkan jarak bayangan cermin tanah $D_{12}$.</p>
  </details>
  <details>
  <summary><h3>D. Elektroda Pentanahan Berbentuk Bola dan Batang Hemisferis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan analogi metode bayangan elektrostatik–arus tunak untuk menghitung tahanan pentanahan (*grounding resistance*) elektroda setengah bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan tahanan pentanahan $R_g = \frac{\rho}{2\pi a}$ melalui analogi cermin permukaan tanah $\mathbf{J}\cdot\hat{\mathbf{n}} = 0$.</p>
  <h4>Poin bahasan</h4><p>Analogi formal persamaan elektrostatika ($\mathbf{E}, \varepsilon, V, Q$) terhadap konduksi arus tunak ($\mathbf{E}, \sigma, V, I$); pemenuhan syarat batas Neumann di permukaan tanah datar oleh bayangan bertanda sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistivitas tanah $\rho = 1/\sigma$ ($\Omega\cdot\text{m}$), jari-jari elektroda hemisferis $a$, tahanan pentanahan $R_g$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus $I$ yang disuntikkan ke tanah melalui elektroda setengah bola: gunakan bayangan cermin dengan arus $+I$ (agar $J_z = 0$ di $z=0$). Maka bola penuh menyalurkan arus $2I$, sehingga $V(a) = \frac{(2I)\rho}{4\pi a} = \frac{I\rho}{2\pi a}$, memberi $R_g = \frac{V(a)}{I} = \frac{\rho}{2\pi a}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektroda setengah bola $a = 0{,}25\text{ m}$ pada tanah lempung $\rho = 50\ \Omega\cdot\text{m}$ menghasilkan $R_g = \frac{50}{2\pi(0{,}25)} = 31{,}8\ \Omega$. Latihan: jelaskan mengapa bayangan pada syarat batas arus Neumann bertanda $+I$ sedangkan pada syarat batas konduktor Dirichlet bertanda $-q$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tanah homogen isotropik dengan resistivitas konstan; lapisan tanah multi-lapis memerlukan metode deret bayangan seperti Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keberlakuan universal metode bayangan pada semua sistem fisika yang diatur oleh persamaan Laplace.</p>
  <h4>Kesalahan umum</h4><p>Memasang tanda bayangan negatif pada syarat batas isolasi udara–tanah ($J_z = 0$) sehingga keliru membuat potensial permukaan tanah menjadi nol.</p>
  </details>
  <details>
  <summary><h3>E. Efek Bayangan pada Kerapatan Medan Elektrostatik di Sekitar Elektroda Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi peningkatan medan puncak (*field enhancement*) ketika elektroda bulat didekatkan ke bidang tanah atau sudut konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor peningkatan medan akibat bayangan serta implikasinya terhadap risiko tembus listrik udara.</p>
  <h4>Poin bahasan</h4><p>Perbandingan medan di permukaan bola terisolasi versus bola dekat bidang tanah; peran bayangan sekunder; kriteria desain kelengkungan minimum untuk mencegah korona.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak celah minimum $s = d - R$, kuat medan puncak $E_{\text{maks}}$, kuat tembus udara standar $E_{\text{bd}} \approx 3\text{ MV/m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada celah antara bola konduktor berpotensial $V_0$ dan bidang tanah pada jarak celah $s$, distribusi medan ditentukan oleh deret bayangan iteratif Kelvin; saat $s \ll R$, medan puncak mendekati medan pelat sejajar $E_{\text{maks}} \approx V_0 / s$ dengan koreksi kelengkungan [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola $R = 5\text{ cm}$ berjarak $s = 1\text{ cm}$ dari bidang tanah, tegangan tembus awal terjadi sekitar $30\text{ kV}$ (mendekati $E_{\text{bd}} s$). Latihan: bandingkan faktor konsentrasi medan sudut konduktor $90^\circ$ (Bab 8.D) dengan ujung jarum tajam [S-4].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinamika plasma lucutan streamer dan efek kelembapan/tekanan gas terhadap tegangan tembus Paschen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis sudut tajam Bab 8.D dengan standar keselamatan isolasi peralatan tegangan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak antarpusat $d$ alih-alih jarak celah bebas $s = d - R$ saat menaksir risiko loncatan bunga api.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Fisika Permukaan: Perisai, Adsorpsi, dan Mikroskopi Atom</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas manifestasi gaya dan potensial bayangan pada skala nanometer serta teknologi modern seperti perisai Faraday, adsorpsi ion di permukaan logam, dan mikroskopi STM/AFM.</p>
  <details>
  <summary><h3>A. Potensial Bayangan Ion di Dekat Permukaan Logam (Adsorpsi)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi tarik bayangan yang dialami elektron atau ion tunggal pada jarak sub-nanometer di atas permukaan konduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi ikat adsorpsi elektrostatik klasik dan membandingkannya dengan skala energi termal $k_B T$.</p>
  <h4>Poin bahasan</h4><p>Rumus energi potensial bayangan $W(z) = -\frac{kq^2}{4z}$; skala energi dalam elektron-volt (eV); cutoff jarak fisik pada jari-jari screening Thomas–Fermi; hubungan dengan fungsi kerja (*work function*) logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan elementer $e = 1{,}602\times 10^{-19}\text{ C}$, jarak ke bidang bayangan efektif $z$, energi bayangan $W(z)$ dalam eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu muatan elementer $q = \pm e$ di atas bidang logam: $W(z) = -\frac{e^2}{16\pi\varepsilon_0 z} = -\frac{0{,}360}{z\,[\text{nm}]}\ \text{eV}$ dan $F(z) = -\frac{e^2}{16\pi\varepsilon_0 z^2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada jarak $z = 0{,}50\text{ nm}$, gaya tarik mencapai $F = 0{,}231\text{ nN}$ dan energi potensial bayangan bernilai $W = -0{,}720\text{ eV}$, jauh melampaui energi termal suhu ruang ($k_B T \approx 0{,}026\text{ eV}$). Latihan: hitung pada jarak berapa $|W(z)|$ setara $k_B T$ di suhu $300\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus klasik menyimpang (divergen) saat $z \to 0$ sehingga wajib dipotong pada skala jarak antaratom (~0,1–0,2 nm) atau dianalisis secara mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung energi interaksi Bab 2 pada kimia-fisika permukaan modern.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $1/4$ pada energi bayangan (sering tertukar dengan energi dua muatan terpisah $1/2$ tanpa faktor kerja setengah).</p>
  </details>
  <details>
  <summary><h3>B. Efek Bayangan pada Mikroskopi Gaya Atom (EFM/AFM) dan STM</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan gaya elektrostatik ujung jarum (*tip*) konduktor terhadap sampel datar maupun bola nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan ujung jarum AFM sebagai bola konduktor kecil di dekat bidang sampel dan menentukan ketergantungan gaya terhadap jarak $1/z$.</p>
  <h4>Poin bahasan</h4><p>Pendekatan bola-bidang untuk ujung tip EFM; koreksi kapasitansi turunan $\frac{1}{2}\frac{dC}{dz}V^2$; perbedaan perilaku jarak dekat ($R \gg z$) dan jarak jauh ($R \ll z$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kurvatur tip $R$, jarak ujung tip ke sampel $z$, tegangan bias $V$, gradien gaya elektrostatik $\partial F/\partial z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan *Kelvin Probe Force Microscopy* (KPFM), interaksi elektrostatik termodelkan melalui deret bayangan bola-bidang: pada jarak dekat $z \ll R$, gaya mendekati $F \approx -\frac{\pi\varepsilon_0 R V^2}{z}$ [S-4]. Pergeseran frekuensi resonansi kantilever sebanding dengan $\partial F/\partial z$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tip $R = 20\text{ nm}$, bias $V = 1{,}0\text{ V}$, dan jarak $z = 5\text{ nm}$, diperoleh gaya elektrostatik orde $-0{,}11\text{ nN}$. Latihan: periksa apakah satuan dari $\frac{\pi\varepsilon_0 R V^2}{z}$ benar-benar menghasilkan newton.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arus penerowosan kuantum STM maupun gaya van der Waals Casimir.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan deret bayangan bola-bidang dengan teknik karakterisasi material nano mutakhir.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gaya ujung jarum-sampel selalu meluruh sebagai $1/z^2$ seperti dua muatan titik; karena luas efektif bola bertambah saat mendekat, keluruhannya mendekati $1/z$.</p>
  </details>
  <details>
  <summary><h3>C. Rongga dan Perisai Faraday dalam Pengukuran Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme perisai elektrostatik sempurna memakai hasil rongga bola (Bab 6) dan rongga silinder (Bab 10.D).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan efek perisai terhadap medan luar statis dengan ketidakterisolasian terhadap medan yang berasal dari muatan di dalam rongga.</p>
  <h4>Poin bahasan</h4><p>Ketidakbergantungan medan di dalam rongga kosong terhadap muatan luar; kemunculan bayangan pada dinding dalam jika ada sumber di dalam rongga; perlunya koneksi pentanahan pada sangkar Faraday.</p>
  <h4>Definisi &amp; notasi</h4><p>Perisai elektrostatik ideal, tebal kulit konduktor, syarat batas potensial konstan $V_{\text{dinding}} = V_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila muatan eksternal $q_{\text{luar}}$ diletakkan di luar rongga bola konduktor: bayangan hanya muncul di permukaan luar; medan di dalam rongga kosong tetap tepat $\mathbf{E}_{\text{in}} = 0$ oleh teorema keunikan [S-1]. Sebaliknya, muatan di dalam rongga menimbulkan gaya bayangan dinding dalam namun tidak memengaruhi medan luar apabila cangkang dibumikan [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cangkang Faraday tidak dibumikan (terisolasi netral), muatan $+q$ di dalam rongga tetap menginduksikan muatan $+q$ di permukaan luar yang tampak seperti muatan di pusat rongga. Latihan: jelaskan mengapa kabel koaksial tanpa pembumian tidak meredam interferensi kapasitif muatan dalam.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup perisai elektrostatik DC; perisai medan magnetik frekuensi rendah dan gelombang elektromagnetik lewat celah memerlukan pembahasan terpisah.</p>
  <h4>Keterkaitan</h4><p>Merangkum implikasi praktis Bab 6 dan Bab 10.D pada desain laboratorium fisika presisi.</p>
  <h4>Kesalahan umum</h4><p>Mengira perisai logam yang berlubang-lubang halus atau tidak dibumikan bekerja identik dengan rongga konduktor tertutup sempurna untuk segala jenis sumber.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan Penghalang Fungsi Kerja (Efek Schottky Klasik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan tinggi penghalang potensial permukaan logam akibat kombinasi gaya bayangan dan medan listrik penarik luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus penurunan penghalang $\Delta\Phi = \sqrt{\frac{e^3 E_0}{4\pi\varepsilon_0}}$ dari titik puncak potensial gabungan.</p>
  <h4>Poin bahasan</h4><p>Superposisi potensial bayangan $-\frac{e}{16\pi\varepsilon_0 z}$ dan medan tarik $-E_0 z$; penentuan lokasi maksimum penghalang $z_m$; pengaruh terhadap emisi termionik katoda panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kerja logam $\Phi_0$ (eV), medan listrik eksternal $E_0$ (V/m), penurunan fungsi kerja $\Delta\Phi$ (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menurunkan $U(z) = -\frac{e^2}{16\pi\varepsilon_0 z} - e E_0 z$ terhadap $z$, maksimum tercapai di $z_m = \sqrt{\frac{e}{16\pi\varepsilon_0 E_0}}$ dengan besar penurunan penghalang $\Delta\Phi = e\sqrt{\frac{e E_0}{4\pi\varepsilon_0}} \approx 3{,}79\times 10^{-5}\sqrt{E_0\,[\text{V/m}]}\ \text{eV}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada medan $E_0 = 10^8\text{ V/m}$, fungsi kerja turun sebesar $\Delta\Phi = 0{,}379\text{ eV}$ pada jarak $z_m = 1{,}90\text{ nm}$. Latihan: hitung kenaikan relatif arus emisi termionik Richardson–Dushman pada suhu $2000\text{ K}$ akibat penurunan fungsi kerja ini.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi koreksi kuantum pada jarak sangat dekat ($z < 0{,}3\text{ nm}$).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali rumus titik kesetimbangan Subbab 14.B ke fisika elektron dan tabung vakum.</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien $\frac{1}{8\pi\varepsilon_0}$ alih-alih $\frac{1}{16\pi\varepsilon_0}$ pada energi potensial bayangan elektron sehingga nilai $\Delta\Phi$ terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Polarisasi Nanopartikel di Atas Substrat Dielektrik dan Logam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran resonansi dan interaksi adsorbat dipol terhadap substrat menggunakan model dipol bayangan Bab 3 dan 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi interaksi dipol tegak lurus dan sejajar di atas substrat logam maupun dielektrik.</p>
  <h4>Poin bahasan</h4><p>Interaksi dipol-bayangan $\mathbf{p}' = (\pm p_x, \pm p_y, \mp p_z)$ pada dielektrik dengan faktor refleksi $\beta = \frac{\varepsilon_r-1}{\varepsilon_r+1}$; orientasi energi minimum adsorbat polar.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor refleksi dielektrik $\beta = \frac{\varepsilon_r-1}{\varepsilon_r+1}$, momen dipol molekul $p$, jarak ke substrat $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada substrat dielektrik datar, dipol bayangan terkalikan oleh $\beta$: $\mathbf{p}' = \beta(-p_x, -p_y, +p_z)$ [S-1]. Energi interaksi dipol tegak lurus adalah $W_\perp = -\frac{k\beta p^2}{4d^3}$, dua kali lebih kuat daripada dipol sejajar $W_\parallel = -\frac{k\beta p^2}{8d^3}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: molekul air (dipol permanen $p = 6{,}17\times 10^{-30}\text{ C}\cdot\text{m}$) yang mendekati substrat kaca ($\varepsilon_r = 6, \beta = 0{,}714$) cenderung berorientasi tegak lurus terhadap permukaan untuk meminimalkan energi. Latihan: bandingkan $W_\perp$ untuk kaca vs logam ideal ($\beta = 1$) pada $d = 0{,}5\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Model dielektrik statis tidak menangkap pita serapan plasmon permukaan pada frekuensi optik.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep dipol bayangan (Bab 3.C) dengan faktor refleksi dielektrik (Bab 9.E).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dipol sejajar bidang tidak mengalami gaya tarik bayangan sama sekali; dipol sejajar tetap ditarik meski dengan faktor setengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kekuatan, Jebakan Umum, dan Keterbatasan Metode Bayangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit secara kritis batas keabsahan metode bayangan, mengumpulkan jebakan perhitungan paling sering terjadi, serta menjelaskan kapan metode ini wajib ditinggalkan.</p>
  <details>
  <summary><h3>A. Kekuatan Utama Metode Bayangan dalam Pemodelan Fisika</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan konseptual dan analitis metode bayangan dibandingkan pendekatan komputasi murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memformulasikan empat keuntungan utama metode bayangan pada tahap desain dan verifikasi model elektrostatika.</p>
  <h4>Poin bahasan</h4><p>Bentuk tertutup eksak (*closed-form*); validitas akurat di dekat singularitas sumber titik; kejelasan intuisi fisis (gaya tarik induksi, konsentrasi muatan, efek penangkal petir); alat verifikasi tolok ukur (*benchmark*) kode numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi tertutup, orde singularitas $1/r$, tolok ukur verifikasi (*verification benchmark*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; kerangka evaluasi memeriksa tiga metrik: (1) akurasi lokal di $r \to r'$, (2) kesederhanaan derivasi $\sigma = -\varepsilon_0 \partial_n V$, dan (3) keterbacaan parameter geometri dalam ekspresi gaya analitis [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menguji simulasi medan 3D sebuah bola konduktor dekat muatan titik, solusi eksak dua suku Bab 4 dijadikan referensi galat numerik. Latihan: sebutkan dua kasus praktis saat solusi bayangan eksak mengungguli deret Fourier panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak meremehkan peran simulasi numerik pada geometri teknik kompleks; keduanya saling melengkapi.</p>
  <h4>Keterkaitan</h4><p>Memberikan keseimbangan objektif sebelum masuk ke batas kegagalan metode (Subbab 17.B–17.C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode bayangan semata-mata trik tebakan matematika tanpa dasar teorema keunikan yang kuat.</p>
  </details>
  <details>
  <summary><h3>B. Batas Geometris: Kapan Metode Bayangan Gagal Secara Fundamental</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi geometri batas yang tidak dapat diselesaikan oleh kumpulan muatan bayangan diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali konfigurasi batas yang berada di luar jangkauan metode bayangan standar.</p>
  <h4>Poin bahasan</h4><p>Bentuk permukaan bebas lengkung tak-beraturan; sudut konduktor irasional $\alpha/\pi \notin \mathbb{Q}$; pelat bertepi terbatas (cakram/persegi datar); muatan titik di depan silinder 3D atau bola dielektrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan geometri tertutup, domain terbatas, pemecahan simetri translasi/rotasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa batas kegagalan: periksa (a) apakah bidang/bola/silinder bersifat lengkap dan ideal? (b) apakah sudut irisan membagi bulat $180^\circ$? (c) apakah seluruh muatan bayangan dapat ditempatkan di luar domain fisik $\Omega$ tanpa merusak wilayah tersebut? Jika satu syarat gagal, metode diskret tidak berlaku [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: muatan titik di depan piringan logam bundar berjari-jari $R$ gagal diselesaikan dengan satu bayangan karena efek tepi merusak simetri bidang tak-berhingga. Latihan: analisis mengapa sudut konduktor $100^\circ$ menghasilkan muatan bayangan yang masuk kembali ke domain fisik $\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas metode bayangan klasik; ekstensi bayangan kontinu dan kompleks tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku terhadap topik fisika numerik PDE (bidang 01 Matematika).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus bola konduktor atau pelat tak-berhingga pada potongan pelat bertepi pendek tanpa memeriksa syarat $d \ll L$.</p>
  </details>
  <details>
  <summary><h3>C. Batas Fisika: Efek Kuantum, Non-Linearitas, dan Kuasi-Statika</h3></summary>
  <p><strong>Catatan:</strong> Menelaah asumsi fisika elektrostatika klasik yang runtuh pada skala atomik, medan ekstrem, maupun frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas panjang, batas medan listrik, dan batas frekuensi tempat model bayangan klasik berhenti akurat.</p>
  <h4>Poin bahasan</h4><p>Panjang saringan Thomas–Fermi logam ($\sim 0{,}05$–$0{,}1\text{ nm}$); tembus listrik dan non-linearitas dielektrik; batas kuasi-statik $L \ll \lambda_{\text{EM}}$; ketergantungan waktu relaksasi muatan $\tau = \varepsilon/\sigma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang saringan (*screening length*) $\lambda_{TF}$, waktu relaksasi $\tau = \varepsilon/\sigma$, panjang gelombang $\lambda_{\text{EM}} = c/f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji validitas fisika: (1) jarak $d \gg \lambda_{TF}$ (~0,5 nm); (2) medan $E < E_{\text{bd}}$; (3) frekuensi $f \ll c/(10L)$ dan $f \ll 1/(2\pi\tau)$ agar konduktor tetap berperilaku ideal [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk saluran $L = 1\text{ m}$, batas kuasi-statik menuntut $f \ll 30\text{ MHz}$. Di atas itu, efek retardasi gelombang elektromagnetik dan radiasi wajib diperhitungkan. Latihan: hitung waktu relaksasi $\tau$ untuk air laut ($\sigma \approx 4\text{ S/m}, \varepsilon_r = 80$) dan tembaga ($\sigma \approx 5{,}8\times 10^7\text{ S/m}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan koreksi potensial bayangan dinamik dari persamaan Maxwell penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan geometris (Subbab 17.B) dengan kehati-hatian eksperimental fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai klasik $W(z) = -kq^2/(4z)$ hingga jarak $z = 0{,}01\text{ nm}$ tanpa mengakui bahwa energi bayangan akan menyimpang ke nilai tak-terhingga yang tak-fisis.</p>
  </details>
  <details>
  <summary><h3>D. Katalog 7 Kesalahan Paling Sering dalam Perhitungan Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi dan mengoreksi kesalahan klasik mahasiswa serta praktisi saat menerapkan metode bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan penempatan bayangan, faktor setengah energi, tanda gaya, dan batas domain.</p>
  <h4>Poin bahasan</h4><p>7 kesalahan klasik: (1) mengevaluasi $V_{\text{img}}$ di dalam konduktor, (2) melupakan faktor $1/2$ pada energi interaksi, (3) menukar syarat batas bola dibumikan vs terisolasi, (4) memakai $\lambda' = -(R/D)\lambda$ untuk silinder, (5) memakai sudut non-pembagi $180^\circ$, (6) lupa membalik tanda pada syarat batas Neumann, (7) menghitung gaya antara dua muatan bayangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor energi $1/2$, domain fisik $\Omega$, syarat batas Dirichlet vs Neumann.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa diagnostik cepat: sebelum menyatakan solusi benar, uji empat hal: (a) $\nabla^2 V = -\rho/\varepsilon_0$ di dalam $\Omega$, (b) $V = V_{\text{batas}}$ di seluruh $\partial\Omega$, (c) perilaku asimtotik $V \to 0$ di tak-berhingga benar, (d) gaya total $F = -\nabla W$ sesuai langsung dengan hukum Coulomb antara muatan asli dan semua bayangannya [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bola dibumikan (Bab 4), membandingkan $F = -dW/da$ dengan $W = -\frac{kq^2 R}{2(a^2-R^2)}$ wajib menghasilkan $F = -\frac{kq^2 R a}{(a^2-R^2)^2}$ — jika faktor $1/2$ terlupa, gaya menjadi dua kali lebih besar. Latihan: periksa apakah ada error tanda pada solusi sudut $60^\circ$ dengan mengecek $V(r, 60^\circ) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesalahan konseptual elektrostatika; tidak membahas kesalahan aritmetika kalkulator umum.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jaring pengaman sebelum pembaca menyusun sintesis akhir pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi energi potensial sepasang muatan nyata $W = kqq'/r_{\text{sep}}$ secara langsung untuk muatan asli dan bayangannya tanpa faktor setengah [S-1].</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Verifikasi Mandiri Solusi Metode Bayangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol uji 6 langkah untuk memvalidasi setiap solusi baru sebelum digunakan dalam perhitungan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi keabsahan potensial, medan, rapat muatan, dan energi dari setiap soal metode bayangan.</p>
  <h4>Poin bahasan</h4><p>Langkah: verifikasi domain, syarat batas, keunikan, analisis dimensi SI, uji limit ekstrem ($d \to \infty$, $R \to 0$, $\varepsilon_r \to \infty$), serta keseimbangan total muatan induksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis dimensi SI, uji limit asimtotik, teorema keunikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol 6 langkah: (1) pastikan semua bayangan berada di luar $\Omega$; (2) substitusikan koordinat permukaan batas ke $V$ dan cek kesesuaian; (3) periksa satuan SI setiap suku; (4) periksa limit jauh ($r \gg d, R$); (5) periksa limit konduktor ideal atau bola menjadi bidang ($R \to \infty$ pada jarak tetap $d = a-R$); (6) periksa tanda gaya fisik (tarik vs tolak) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bola dibumikan $q' = -(R/a)q$ dan $b = R^2/a$, saat $R \to \infty$ dengan $d = a - R$ tetap, periksa $q' \to -q$ dan $R - b = R(1 - R/(R+d)) \to d$ sehingga solusi bola pulih sempurna menjadi solusi bidang Bab 2. Latihan: terapkan protokol 6 langkah pada solusi silinder Bab 10.B.</p>
  <h4>Batas Cakupan</h4><p>Protokol verifikasi dilakukan secara analitis tanpa ketergantungan pada perangkat lunak spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman praktis yang menghubungkan seluruh bab analitis menuju sintesis akhir (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $V=0$ di satu titik permukaan saja (misalnya titik terdekat) alih-alih di seluruh keliling atau sudut permukaan batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Rujukan, dan Daftar Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta konsep metode bayangan dari Buku 23, memetakan soal evaluasi komprehensif, menjelaskan tautan ke buku tetangga dalam seri Elektrostatika, dan memuat daftar pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis benang merah teoretis mulai dari teorema keunikan hingga seluruh geometri bayangan dan aplikasi fisika permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan hubungan antara landasan matematis (Bab 1), geometri dasar (Bab 2–8), dielektrik & silinder (Bab 9–12), dan sintesis aplikasi (Bab 13–17).</p>
  <h4>Poin bahasan</h4><p>Ringkasan arsitektur buku dalam 4 klaster: Fondasi & Bidang (Bab 1–3), Bola & Sudut (Bab 4–8), Dielektrik, Silinder & Metode Terkait (Bab 9–14), serta Aplikasi Teknik & Evaluasi Kritis (Bab 15–18).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta ketergantungan konseptual, kesatuan prinsip teorema keunikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sintesis: telusuri setiap soal elektrostatika mulai dari identifikasi domain $\Omega \to$ klasifikasi syarat batas (Dirichlet/Neumann/Dielektrik) $\to$ pemilihan geometri bayangan (titik/garis/dipol/deret) $\to$ verifikasi limit ekstrem [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan jalur penurunan dari Bab 1 ke Bab 11 (2D silinder) dan dari Bab 1 ke Bab 4 (3D bola) untuk menunjukkan kesamaan sifat inversi geometri. Latihan: gambar diagram blok mandiri yang menghubungkan seluruh rumus $q'$, $b$, dan $W$ pada Bab 2, 4, 6, 9, dan 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkenalkan teorema, geometri, atau rumus baru yang belum dibahas pada Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Menutup struktur konseptual seluruh isi buku dan menyiapkan evaluasi akhir (Subbab 18.B).</p>
  <h4>Kesalahan umum</h4><p>Mempelajari rumus tiap geometri sebagai daftar hafalan terpisah alih-alih sebagai manifestasi satu teorema keunikan yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Paket Soal Evaluasi Komprehensif Lintas Bab</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur paket latihan penutup yang menguji penguasaan analitis lintas bidang, bola, sudut, dielektrik, dan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kesiapan penguasaan materi Buku 23 melalui soal terpadu bertingkat dari mudah hingga tingkat pascasarjana.</p>
  <h4>Poin bahasan</h4><p>Tiga kelompok soal: (1) pemodelan dasar & gaya/energi (Bab 2–6), (2) deret tak-berhingga, sudut & dielektrik (Bab 7–11), dan (3) superposisi, resiprositas Green & aplikasi teknik (Bab 12–16).</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik verifikasi jawaban: syarat batas eksak, tanda gaya fisik, satuan SI, dan pengecekan limit asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur penilaian latihan: setiap soal wajib menyertakan (a) sketsa domain fisik $\Omega$ dan lokasi bayangan di luar $\Omega$, (b) pembuktian syarat batas terpenuhi, (c) perhitungan kuantitatif lengkap beserta satuan SI, dan (d) pemeriksaan minimal satu limit ekstrem [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal terpadu: sebuah muatan titik $q = 2\text{ nC}$ berada pada jarak $d = 0{,}10\text{ m}$ dari sudut $90^\circ$ dua bidang konduktor dibumikan sekaligus dipengaruhi medan seragam sejajar sumbu sudut; gabungkan hasil Bab 8.B dan Bab 14.A untuk mencari gaya total. Latihan: selesaikan variasi untuk dua silinder bertegangan berbeda memakai hasil Bab 11.A.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyusun struktur blueprint paket soal; kunci jawaban penuh disediakan pada naskah buku jadi.</p>
  <h4>Keterkaitan</h4><p>Mengukur ketercapaian tujuan belajar dari Bab 1 hingga Bab 17 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menghitung angka akhir tanpa menyertakan verifikasi apakah seluruh titik bayangan berada di luar domain fisik.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Membaca dan Urutan Studi yang Disarankan</h3></summary>
  <p><strong>Catatan:</strong> Memberikan jalur belajar fleksibel bagi mahasiswa sarjana fisika, mahasiswa teknik elektro, maupun pembaca mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan urutan bab yang dipelajari sesuai latar belakang akademik dan tujuan praktis masing-masing.</p>
  <h4>Poin bahasan</h4><p>Jalur cepat sarjana fisika (Bab 1–4, 6, 8–9, 13–14, 17); jalur teknik elektro & saluran transmisi (Bab 1–2, 10–11, 14–15, 17); jalur fisika permukaan & nano (Bab 1–3, 9, 12, 14, 16).</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat matematika: kalkulus vektor dasar (gradien, divergensi, laplacian), koordinat bola dan silinder, deret geometris dan Taylor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan prasyarat antar-jalur memastikan pembaca memahami definisi kondisi batas (Bab 1.B) dan teorema keunikan (Bab 1.C) sebelum melompat ke bab aplikasi mana pun [S-1], [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: praktisi frekuensi radio dapat menuntaskan Bab 1, 2, 10, 11, dan 15 dalam satu siklus studi terfokus untuk menguasai impedansi *twin-lead* dan kapasitansi parasitik. Latihan: pilih satu jalur studi sesuai kebutuhan proyek dan identifikasi prasyarat bab yang perlu diulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kurikulum resmi program studi fisika atau teknik elektro.</p>
  <h4>Keterkaitan</h4><p>Membantu navigasi pembaca antara Buku 23 dan buku lanjutan dalam seri Elektromagnetisme (Subbab 18.D).</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke Bab 15 (aplikasi teknik) tanpa memahami asal mula faktor peluruhan $\operatorname{arcosh}$ dan sifat inversi bayangan Bab 10–11.</p>
  </details>
  <details>
  <summary><h3>D. Tautan Kurikuler ke Buku Tetangga dan Topik Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 23 secara presisi di antara buku elektrostatika elementer dan buku metode numerik/elektrodinamika lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi Buku 23 terhadap Buku 18–22 (Elektromagnetisme) serta jalur transisi menuju PDE numerik, magnetostatika, dan elektrodinamika.</p>
  <h4>Poin bahasan</h4><p>Prasyarat langsung: Hukum Coulomb, Hukum Gauss, potensial skalar, dan sifat dasar konduktor/dielektrik (Buku 18–22). Lanjutan langsung: separasi variabel lanjut, pemetaan konformal bilangan kompleks, metode elemen hingga (FEM) di bidang 01 Matematika, serta efek cermin magnetik pada buku Magnetostatika.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kurikuler antar-buku, prasyarat, topik penerus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta estafet keilmuan: Buku 18–22 (prasyarat dasar) $\to$ Buku 23 (metode bayangan analitis) $\to$ Buku lanjut Magnetostatika / Persamaan Maxwell penuh dan buku Fisika Numerik PDE (bidang 01 Matematika) [S-2], [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin menyelesaikan muatan di depan kubus konduktor dengan cepat dapat beralih ke metode beda hingga relaksasi (*finite difference relaxation*) di bidang 01 Matematika. Latihan: identifikasi satu topik batas di proyek Anda yang dapat dikerjakan dengan Buku 23 dan satu topik yang perlu beralih ke buku numerik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan isi rinci atau daftar bab dari buku tetangga agar tidak memicu duplikasi lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan batas cakupan global seri `03. FISIKA › 02. Elektromagnetisme › Elektrostatika`.</p>
  <h4>Kesalahan umum</h4><p>Mengulang materi dasar Buku 18–22 atau mencoba memaksakan kode FEM penuh ke dalam cakupan Buku 23.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh sumber primer otoritatif `[S-1]` sampai `[S-5]` yang menjadi landasan teoretis, notasi, dan verifikasi perhitungan Buku 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dan editor memiliki rujukan bibliografis lengkap yang dapat ditelusuri untuk setiap rumus, teorema, dan contoh kasus dalam buku ini.</p>
  <h4>Poin bahasan</h4><p>Verifikasi edisi, tahun terbit, ISBN, DOI, dan tautan resmi penerbit untuk lima rujukan utama elektrodinamika klasik dan fisika dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode sitasi inline `[S-1]`–`[S-5]`, nomor ISBN, DOI, URL penerbit/institusi resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar pustaka resmi: [S-1] Griffiths, D. J. (2023). *Introduction to Electrodynamics* (5th ed.). Cambridge University Press. ISBN: `978-1-009-39775-9`. DOI: `10.1017/9781009397735`. URL: https://www.cambridge.org/highereducation/books/introduction-to-electrodynamics/FD23E188E2BDCDB40199CFE3386EC08F | [S-2] Jackson, J. D. (1998). *Classical Electrodynamics* (3rd ed.). Wiley. ISBN: `978-0-471-30932-1`. URL: https://www.wiley.com/en-us/shop/general-physics/classical-electrodynamics-3rd-edition-p-9780471309321 | [S-3] Purcell, E. M., & Morin, D. J. (2013). *Electricity and Magnetism* (3rd ed.). Cambridge University Press. ISBN: `978-1-107-01402-2`. DOI: `10.1017/CBO9781139012973`. URL: https://www.cambridge.org/highereducation/books/electricity-and-magnetism/0F97BB6C5D3A56F19B9835EDBEAB087C | [S-4] Zangwill, A. (2013). *Modern Electrodynamics*. Cambridge University Press. ISBN: `978-0-521-89697-9`. URL: https://www.cambridge.org/highereducation/books/modern-electrodynamics/E5448C70CBF3651B2056F28EBF859AE9 | [S-5] Feynman, R. P., Leighton, R. B., & Sands, M. *The Feynman Lectures on Physics, Vol. II*, Chapter 6 (Electrostatic Energy & Method of Images). URL: https://assets.super.so/e745dfd7-232e-47c1-a806-753f45b941ba/files/f02d8a4c-181f-46e7-9dfd-c2c77fb6d106/The_Feynman_Lectures_on_Physics_Vol_II_E.pdf</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penelusuran: rujukan `[S-1]` mendukung notasi SI Griffiths dan kasus sudut $90^\circ$ serta bola dibumikan; `[S-2]` mendukung fungsi Green Dirichlet, bola dielektrik kontinu, dan rumus $\operatorname{arcosh}$ dua silinder; `[S-3]` mendukung teorema resiprositas Green dan penurunan fungsi kerja; `[S-4]` mendukung dielektroforesis, rongga silinder, dan teorema Shockley–Ramo; `[S-5]` mendukung intuisi fisis muatan bayangan bidang datar. Latihan: periksa konvensi satuan (SI vs Gaussian) saat membandingkan rumus Jackson [S-2] dengan Griffiths [S-1].</p>
  <h4>Batas Cakupan</h4><p>Seluruh pustaka dibatasi pada lima sumber primer terverifikasi; tidak mencantumkan rujukan sekunder tak-terverifikasi atau tautan fiktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi jangkar keterlacakan bibliografis bagi seluruh sitasi `[S-1]`–`[S-5]` dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan koefisien $\frac{1}{4\pi\varepsilon_0}$ (SI) dari [S-1] dengan rumus tak-berkonstanta $4\pi\varepsilon_0 = 1$ (Gaussian) dari [S-2] dalam satu derivasi.</p>
  </details>
  <details>
  <summary><h3>F. Catatan Penutup Editorial dan Kesiapan Penulisan Naskah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesiapan struktur, konsistensi notasi SI, dan standar visual yang perlu dijaga saat penulisan naskah penuh Buku 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penulis dan editor memperoleh pedoman produksi ringkas agar transisi dari blueprint ke naskah jadi berjalan konsisten.</p>
  <h4>Poin bahasan</h4><p>Konsistensi sistem satuan SI di seluruh bab; daftar figur esensial (geometri inversi, garis medan bayangan, lingkaran Apollonius, kurva energi adsorpsi); verifikasi ulang seluruh angka memakai skrip Python saat penyuntingan naskah.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar editorial: ejaan Bahasa Indonesia baku (EYD V), notasi vektor cetak tebal ($\mathbf{E}, \mathbf{r}$), penandaan angka desimal koma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa sebelum penerbitan naskah: (1) seluruh gambar menampilkan batas fisik $\Omega$ secara tegas dan membedakan muatan bayangan dengan garis putus-putus/warna khusus; (2) setiap bab memuat minimal 3 latihan bertingkat; (3) semua rujukan konsisten dengan Subbab 18.E [S-1], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diagram bola konduktor (Bab 4), arsir wilayah $r < R$ dengan tanda bahwa potensial bayangan tidak berlaku secara fisis di dalamnya. Latihan: susun daftar 15 diagram vektor paling krusial untuk produksi ilustrasi Buku 23.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses tata letak akhir, desain sampul, maupun distribusi percetakan.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri dokumen Blueprint Produksi Buku 23 dengan standar siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menggambar vektor medan listrik dari muatan bayangan di dalam konduktor seolah-olah medan tersebut nyata.</p>
  </details>
</details>
