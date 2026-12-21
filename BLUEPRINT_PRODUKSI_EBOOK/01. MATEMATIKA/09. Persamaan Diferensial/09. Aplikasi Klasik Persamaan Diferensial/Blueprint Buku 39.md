<h1>Model Sirkuit Listrik: RLC, Transien, dan Resonansi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 09. Persamaan Diferensial / 09. Aplikasi Klasik Persamaan Diferensial / Buku 39</p>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Batas Cakupan:</strong> Buku 39 memodelkan dan menyelesaikan rangkaian listrik RC, RL, serta RLC seri dan paralel menggunakan hukum Kirchhoff (KVL/KCL), persamaan diferensial linier orde satu dan dua, klasifikasi redaman (overdamped, critically damped, underdamped), respons alami dan paksa, resonansi frekuensi, faktor kualitas $Q$, serta lebar pita ($BW$). Model termal dan reaksi kimia dibahas pada Buku 40, sedangkan gerak partikel berhambatan pada Buku 41.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Alexander, C. K., &amp; Sadiku, M. N. O. (2021). <em>Fundamentals of Electric Circuits</em> (7th ed.). McGraw-Hill (Ch. 7–8, First/Second-Order Circuits; Ch. 14, Frequency Response).</li>
  <li><strong>[S2]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (12th ed.). Wiley (Ch. 3, Mechanical &amp; Electrical Vibrations).</li>
  <li><strong>[S3]</strong> Edwards, C. H., &amp; Penney, D. E. (2014). <em>Differential Equations and Boundary Value Problems: Computing and Modeling</em> (5th ed.). Pearson.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Pemodelan Sirkuit</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan hukum fisik rangkaian listrik menjadi persamaan diferensial biasa.</p>

  <details>
  <summary><h3>A. Hukum Kirchhoff tegangan (KVL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Aturan jumlah tegangan tertutup sama dengan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan KVL untuk menyusun persamaan diferensial loop tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Jumlah aljabar jatuh tegangan komponen sama dengan tegangan sumber $v_s(t)$. Batas penerapan: Terbatas pada model parameter terpusat (<em>lumped element</em>). Titik rawan: Salah menentukan tanda polaritas sumber tegangan. Rujukan bab: [S1] Ch. 1–2, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>KVL menyatakan $\sum v_k = 0$ sepanjang satu lintasan tertutup pada setiap saat $t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v_R(t) + v_L(t) + v_C(t) = v_s(t)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan hukum kirchhoff tegangan (kvl) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada loop RLC seri dengan $v_s=10$ V saat $v_R=4$ V dan $v_C=3$ V, tegangan induktor sesaat adalah $v_L = 10-4-3 = 3$ V. Latihan: Tentukan $v_L$ saat $v_R=6$ V dan $v_C=7$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada model parameter terpusat (<em>lumped element</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembentukan PD RLC seri di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan tanda polaritas sumber tegangan.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Kirchhoff arus (KCL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Aturan kekekalan muatan pada simpul rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan KCL untuk memodelkan rangkaian paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Jumlah arus masuk simpul sama dengan jumlah arus keluar simpul. Batas penerapan: Dipakai utama untuk analisis RLC paralel pada Bab 9. Titik rawan: Menjumlahkan arus masuk dan keluar dengan tanda sama. Rujukan bab: [S1] Ch. 1–2, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah arus masuk simpul sama dengan jumlah arus keluar simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\sum i_{\text{masuk}}(t) = \sum i_{\text{keluar}}(t)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan hukum kirchhoff arus (kcl) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simpul RLC paralel dengan arus sumber $i_s=2$ A, bila $i_R=0,8$ A dan $i_L=0,7$ A, arus ke kapasitor adalah $i_C = 0,5$ A. Latihan: Tentukan $i_C$ bila $i_R=1,2$ A dan $i_L=1,0$ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Dipakai utama untuk analisis RLC paralel pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Dual langsung dari KVL untuk analisis nodal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus masuk dan keluar dengan tanda sama.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan arus-tegangan resistor, induktor, kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Persamaan konstitutif R, L, dan C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hubungan diferensial dan integral untuk R, L, dan C.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Resistor bersifat aljabar ($v=Ri$), induktor menyimpan energi magnetik ($v=L\,di/dt$), dan kapasitor menyimpan energi listrik ($i=C\,dv/dt$). Batas penerapan: Komponen dianggap linier, ideal, dan tak berubah waktu. Titik rawan: Lupa mengonversi $\mu$F ke Farad ($10^{-6}$ F). Rujukan bab: [S1] Ch. 1–2, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistor bersifat aljabar ($v=Ri$), induktor menyimpan energi magnetik ($v=L\,di/dt$), dan kapasitor menyimpan energi listrik ($i=C\,dv/dt$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v_R = Ri, \quad v_L = L\frac{di}{dt}, \quad i_C = C\frac{dv}{dt}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan hubungan arus-tegangan resistor, induktor, kapasitor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $L=0,5$ H dengan laju arus $di/dt = 4$ A/s, tegangan induktor $v_L = 0,5 \times 4 = 2$ V. Latihan: Hitung $i_C$ untuk $C=50\,\mu$F jika $dv/dt = 100$ V/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Komponen dianggap linier, ideal, dan tak berubah waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan langsung orde PD rangkaian (Bab 2–4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi $\mu$F ke Farad ($10^{-6}$ F).</p>
  </details>

  <details>
  <summary><h3>D. Energi tersimpan di L dan C</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Perhitungan energi magnetik dan listrik sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi tersimpan serta memeriksa kontinuitas arus L dan tegangan C.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Energi tidak dapat meloncat seketika pada daya berhingga sehingga $i_L(0^+)=i_L(0^-)$ dan $v_C(0^+)=v_C(0^-)$. Batas penerapan: Syarat awal fisik diturunkan dari prinsip kekekalan energi. Titik rawan: Menganggap $i_L$ boleh melompat seketika saat sakelar ditutup. Rujukan bab: [S1] Ch. 1–2, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi tidak dapat meloncat seketika pada daya berhingga sehingga $i_L(0^+)=i_L(0^-)$ dan $v_C(0^+)=v_C(0^-)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $w_L = \frac{1}{2} L i^2, \qquad w_C = \frac{1}{2} C v^2$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan energi tersimpan di l dan c sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $L=0,5$ H dan $i=2$ A, energi induktor $w_L = 0,5(0,5)(4) = 1,0$ J. Latihan: Hitung $w_C$ saat $C=50\,\mu$F dan $v=10$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat awal fisik diturunkan dari prinsip kekekalan energi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai menentukan kondisi awal pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $i_L$ boleh melompat seketika saat sakelar ditutup.</p>
  </details>

  <details>
  <summary><h3>E. Analogi mekanik pegas-massa-peredam</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Pemetaan satu-ke-satu antara RLC dan osilator mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan parameter $(L,R,1/C)$ ke $(m,c,k)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Persamaan $Lq'' + Rq' + q/C = v_s$ identik secara matematis dengan $mx'' + cx' + kx = F(t)$. Batas penerapan: Menyederhanakan intuisi fisik redaman dan resonansi. Titik rawan: Menukar analogi $C$ dengan $k$ alih-alih $1/C$. Rujukan bab: [S1] Ch. 1–2, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan $Lq'' + Rq' + q/C = v_s$ identik secara matematis dengan $mx'' + cx' + kx = F(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $L \leftrightarrow m, \quad R \leftrightarrow c, \quad \frac{1}{C} \leftrightarrow k, \quad q \leftrightarrow x$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan analogi mekanik pegas-massa-peredam sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F analog dengan $m=0,5$ kg, $c=100$ N·s/m, dan $k=20.000$ N/m. Latihan: Tentukan nilai analog $k$ jika $C=100\,\mu$F.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyederhanakan intuisi fisik redaman dan resonansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan [S1] dengan [S2] Ch. 3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar analogi $C$ dengan $k$ alih-alih $1/C$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Rangkaian RC Orde Satu</h2></summary>
<p><strong>Catatan:</strong> Pengisian dan pengosongan kapasitor serta makna konstanta waktu $\tau=RC$.</p>

  <details>
  <summary><h3>A. PD pengosongan kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Respons alami rangkaian RC tanpa sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menyelesaikan PD $RC\,dv/dt + v = 0$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Tegangan kapasitor meluruh secara eksponensial dari $V_0$ menuju nol. Batas penerapan: Khusus sumber nol (source-free) dan kondisi awal $v(0)=V_0$. Titik rawan: Lupa mengalikan $R$ dalam ohm dengan $C$ dalam farad. Rujukan bab: [S1] Ch. 7.2, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan kapasitor meluruh secara eksponensial dari $V_0$ menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v(t) = V_0 e^{-t/(RC)}, \qquad \tau = RC$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan pd pengosongan kapasitor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $R=10$ k$\Omega$ dan $C=100\,\mu$F, $\tau=1,0$ s. Jika $V_0=10$ V, pada $t=1$ s diperoleh $v(1)=10e^{-1} \approx 3,68$ V. Latihan: Hitung $v(2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus sumber nol (source-free) dan kondisi awal $v(0)=V_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi sebelum pengisian RC dengan sumber DC.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $R$ dalam ohm dengan $C$ dalam farad.</p>
  </details>

  <details>
  <summary><h3>B. Respons langkah pengisian RC</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Pengisian kapasitor dengan tegangan sumber DC $V_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi lengkap jumlah respons alami dan paksa.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Solusi total menggabungkan nilai tunak $V_s$ dan peluruhan transien $(V_0-V_s)e^{-t/\tau}$. Batas penerapan: Asumsi tegangan sumber konstan setelah sakelar ditutup. Titik rawan: Mengira kapasitor mencapai penuh 100% tepat saat $t=\tau$. Rujukan bab: [S1] Ch. 7.2, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi total menggabungkan nilai tunak $V_s$ dan peluruhan transien $(V_0-V_s)e^{-t/\tau}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v(t) = V_s + (V_0 - V_s)e^{-t/\tau}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons langkah pengisian rc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $V_s=10$ V, $V_0=0$, dan $\tau=1$ s, pada $t=1$ s tegangan mencapai $v(1)=10(1-e^{-1}) \approx 6,32$ V. Latihan: Hitung kapan $v(t)=9$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tegangan sumber konstan setelah sakelar ditutup.</p>
  <h4>Keterkaitan</h4>
  <p>Pola solusi transien + tunak berulang pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitor mencapai penuh 100% tepat saat $t=\tau$.</p>
  </details>

  <details>
  <summary><h3>C. Arus transien selama pengisian</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Turunan tegangan kapasitor menghasilkan arus peluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus $i(t) = C\,dv/dt$ dan memeriksa nilai awal $i(0^+)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Arus tertinggi terjadi tepat di $t=0^+$ saat kapasitor kosong seperti hubung singkat. Batas penerapan: Hanya untuk satu loop RC sederhana. Titik rawan: Menyimpulkan arus tetap mengalir besar setelah $t \gg 5\tau$. Rujukan bab: [S1] Ch. 7.2, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tertinggi terjadi tepat di $t=0^+$ saat kapasitor kosong seperti hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = \frac{V_s - V_0}{R} e^{-t/\tau}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan arus transien selama pengisian sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat $V_s=10$ V, $V_0=0$, $R=10$ k$\Omega$, arus awal $i(0^+)=1$ mA lalu turun menjadi 0,368 mA di $t=1$ s. Latihan: Hitung $i(5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu loop RC sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi sifat kapasitor sebagai <em>open circuit</em> di kondisi tunak DC.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arus tetap mengalir besar setelah $t \gg 5\tau$.</p>
  </details>

  <details>
  <summary><h3>D. Aturan praktis $5\tau$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Durasi transien dianggap tuntas setelah lima konstanta waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi persen pencapaian pada $t=1\tau, 3\tau, 5\tau$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada $t=5\tau$, nilai $e^{-5} \approx 0,0067$ sehingga respons telah mencapai 99,3% nilai tunak. Batas penerapan: Kriteria rekayasa umum untuk waktu tunak. Titik rawan: Menganggap $5\tau$ adalah waktu tunak eksak matematis. Rujukan bab: [S1] Ch. 7.2, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $t=5\tau$, nilai $e^{-5} \approx 0,0067$ sehingga respons telah mencapai 99,3% nilai tunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $1 - e^{-5} \approx 0,9933 \; (99,3\%)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan aturan praktis $5\tau$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\tau=1$ s, transien dianggap selesai pada $t=5$ s ($v(5) \approx 9,93$ V). Latihan: Hitung waktu <em>settling</em> 99,3% bila $R=2$ k$\Omega$ dan $C=47\,\mu$F.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria rekayasa umum untuk waktu tunak.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada rangkaian RL di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $5\tau$ adalah waktu tunak eksak matematis.</p>
  </details>

  <details>
  <summary><h3>E. Daya terdisipasi di resistor</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Integrasi energi panas selama pengisian kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan separuh energi sumber hilang sebagai panas di $R$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Total energi disipasi resistor $\int_0^\infty i^2 R\,dt$ selalu sama dengan $\frac{1}{2}CV_s^2$. Batas penerapan: Khusus pengisian satu langkah tegangan konstan dari nol. Titik rawan: Menyangka resistor lebih kecil otomatis menurunkan total energi panas. Rujukan bab: [S1] Ch. 7.2, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total energi disipasi resistor $\int_0^\infty i^2 R\,dt$ selalu sama dengan $\frac{1}{2}CV_s^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $W_R = \int_0^\infty \frac{V_s^2}{R} e^{-2t/RC}\,dt = \frac{1}{2} C V_s^2$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan daya terdisipasi di resistor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C=100\,\mu$F dan $V_s=10$ V, energi tersimpan 5 mJ dan energi hilang panas di $R$ juga 5 mJ (efisiensi pengisian 50%). Latihan: Cek apakah nilai $R$ mengubah total panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus pengisian satu langkah tegangan konstan dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan efek tak terduga bahwa $W_R$ independen dari nilai $R$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka resistor lebih kecil otomatis menurunkan total energi panas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Rangkaian RL Orde Satu</h2></summary>
<p><strong>Catatan:</strong> Pertumbuhan dan peluruhan arus induktor dengan konstanta waktu $\tau = L/R$.</p>

  <details>
  <summary><h3>A. PD peluruhan arus induktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Respons alami RL tanpa sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $L\,di/dt + Ri = 0$ dengan $i(0)=I_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Arus meluruh eksponensial mengikuti konstanta waktu $\tau = L/R$. Batas penerapan: Berlaku pada rangkaian RL satu loop. Titik rawan: Tertukar rumus menjadi $\tau = RL$ alih-alih $L/R$. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus meluruh eksponensial mengikuti konstanta waktu $\tau = L/R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = I_0 e^{-t/(L/R)}, \qquad \tau = \frac{L}{R}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan pd peluruhan arus induktor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $R=50\,\Omega$ dan $L=2$ H, $\tau = 0,04$ s. Jika $I_0=2$ A, pada $t=0,04$ s arus turun ke $0,736$ A. Latihan: Hitung $i(0,12)$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rangkaian RL satu loop.</p>
  <h4>Keterkaitan</h4>
  <p>Dual dari peluruhan tegangan RC di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus menjadi $\tau = RL$ alih-alih $L/R$.</p>
  </details>

  <details>
  <summary><h3>B. Respons langkah RL</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Pertumbuhan arus ketika tegangan DC $V_s$ diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $i(t) = V_s/R + (I_0 - V_s/R)e^{-t/\tau}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Induktor bertindak sebagai <em>open circuit</em> di $t=0^+$ dan <em>short circuit</em> di $t \to \infty$. Batas penerapan: Asumsi induktor ideal tanpa resistansi kawat terpisah. Titik rawan: Menganggap arus induktor langsung melonjak ke $V_s/R$ saat sakelar ditutup. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktor bertindak sebagai <em>open circuit</em> di $t=0^+$ dan <em>short circuit</em> di $t \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = \frac{V_s}{R} + \left(I_0 - \frac{V_s}{R}\right) e^{-t/\tau}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons langkah rl sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $V_s=10$ V, $R=50\,\Omega$, $L=2$ H ($I_0=0$), arus tunaknya $0,2$ A dan pada $t=0,04$ s mencapai $0,126$ A. Latihan: Hitung waktu mencapai $0,18$ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi induktor ideal tanpa resistansi kawat terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan transien RLC orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus induktor langsung melonjak ke $V_s/R$ saat sakelar ditutup.</p>
  </details>

  <details>
  <summary><h3>C. Tegangan induktor selama transien</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Peluruhan tegangan induktor $v_L = L\,di/dt$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan lonjakan awal tegangan $v_L(0^+)=V_s$ lalu menuju nol.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Saat arus mendekati tunak, laju perubahan $di/dt \to 0$ sehingga $v_L(t) \to 0$. Batas penerapan: Tidak membahas <em>flyback diode</em> secara detail. Titik rawan: Mengira $v_L=0$ tepat saat sakelar pertama kali ditutup. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat arus mendekati tunak, laju perubahan $di/dt \to 0$ sehingga $v_L(t) \to 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v_L(t) = (V_s - I_0 R) e^{-t/\tau}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan tegangan induktor selama transien sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $V_s=10$ V dan $I_0=0$, $v_L(0^+)=10$ V lalu di $t=0,04$ s turun ke $3,68$ V. Latihan: Hitung $v_L$ jika sakelar dibuka mendadak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>flyback diode</em> secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan risiko percikan api sakelar induktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $v_L=0$ tepat saat sakelar pertama kali ditutup.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan $\tau$ RC vs RL</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Ringkasan dualitas konstanta waktu kedua rangkaian orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan peran $R$ terhadap kecepatan transien pada RC dan RL.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Memperbesar $R$ <em>memperlambat</em> transien RC ($\tau=RC$) tetapi <em>mempercepat</em> transien RL ($\tau=L/R$). Batas penerapan: Memperkuat pemahaman fisis resistansi pada dua penyimpan energi. Titik rawan: Menganggap resistansi lebih besar selalu memperlambat respons. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperbesar $R$ <em>memperlambat</em> transien RC ($\tau=RC$) tetapi <em>mempercepat</em> transien RL ($\tau=L/R$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\tau_{RC} = RC \;\text{vs}\; \tau_{RL} = \frac{L}{R}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan perbandingan $\tau$ rc vs rl sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $R$ digandakan dari $50\,\Omega$ ke $100\,\Omega$, $\tau_{RL}$ turun separuh dari $0,04$ s ke $0,02$ s, sementara $\tau_{RC}$ justru naik dua kali lipat. Latihan: Hitung rasio $5\tau_{RC}/5\tau_{RL}$ untuk data Bab 2 dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkuat pemahaman fisis resistansi pada dua penyimpan energi.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk ke parameter redaman RLC Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap resistansi lebih besar selalu memperlambat respons.</p>
  </details>

  <details>
  <summary><h3>E. Rangkaian RC/RL setara Thevenin</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Mereduksi rangkaian banyak resistor menjadi satu $\tau$ ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_{th}$ dilihat dari terminal L atau C.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Hampir semua rangkaian orde satu majemuk dapat disederhanakan memakai $R_{th}$ sehingga $\tau = R_{th}C$ atau $L/R_{th}$. Batas penerapan: Hanya untuk satu elemen penyimpan energi independen. Titik rawan: Mematikan sumber terikat saat mencari $R_{th}$. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hampir semua rangkaian orde satu majemuk dapat disederhanakan memakai $R_{th}$ sehingga $\tau = R_{th}C$ atau $L/R_{th}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\tau = R_{\text{th}} C \quad \text{atau} \quad \tau = \frac{L}{R_{\text{th}}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan rangkaian rc/rl setara thevenin sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua resistor $10$ k$\Omega$ paralel menghasilkan $R_{th}=5$ k$\Omega$, memangkas $\tau$ dengan $C=100\,\mu$F menjadi $0,5$ s. Latihan: Tentukan $\tau$ bila dua resistor tersebut diserikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu elemen penyimpan energi independen.</p>
  <h4>Keterkaitan</h4>
  <p>Penting sebelum menganalisis rangkaian orde dua majemuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan sumber terikat saat mencari $R_{th}$.</p>
  </details>

  <details>
  <summary><h3>F. Contoh sakelar dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus F: Menggunakan $i(t_1^-)$ atau $v(t_1^-)$ sebagai kondisi awal tahap kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan perubahan posisi sakelar di $t=t_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kontinuitas variabel keadaan menghubungkan solusi tahap pertama dan tahap kedua. Batas penerapan: Pengantar respons terhadap sinyal <em>piecewise</em>. Titik rawan: Mereset waktu $t$ dan mengabaikan pergeseran $(t-t_1)$. Rujukan bab: [S1] Ch. 7.3, [S2] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontinuitas variabel keadaan menghubungkan solusi tahap pertama dan tahap kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $x(t_1^+) = x(t_1^-)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan contoh sakelar dua tahap sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitor mengisi selama 1 s hingga $v(1)=6,32$ V lalu disambung ke resistor pengosongan baru, maka $v(t)=6,32e^{-(t-1)/\tau_2}$ untuk $t \ge 1$. Latihan: Hitung $v(2)$ bila $\tau_2=0,5$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar respons terhadap sinyal <em>piecewise</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan kondisi awal dinamis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mereset waktu $t$ dan mengabaikan pergeseran $(t-t_1)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Diferensial RLC Seri</h2></summary>
<p><strong>Catatan:</strong> Menurunkan PD orde dua dan parameter $\alpha$, $\omega_0$, serta $\zeta$.</p>

  <details>
  <summary><h3>A. Penurunan PD dalam arus dan muatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Bentuk integro-diferensial KVL diturunkan menjadi PD orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan $Li'' + Ri' + i/C = v_s'(t)$ dan $Lq'' + Rq' + q/C = v_s(t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Persamaan karakteristik RLC seri selalu $Ls^2 + Rs + 1/C = 0$. Batas penerapan: Khusus topologi seri murni. Titik rawan: Lupa menurunkan $v_s(t)$ menjadi $dv_s/dt$ pada bentuk arus. Rujukan bab: [S1] Ch. 8.2–8.3, [S2] Ch. 3.7, [S3] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan karakteristik RLC seri selalu $Ls^2 + Rs + 1/C = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $L\frac{d^2 i}{dt^2} + R\frac{di}{dt} + \frac{1}{C} i = \frac{dv_s}{dt}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan penurunan pd dalam arus dan muatan sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F, persamaan menjadi $i'' + 200i' + 40.000i = 0$ (tanpa sumber). Latihan: Tulis bentuk PD dalam tegangan kapasitor $v_C(t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus topologi seri murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung Bab 5–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menurunkan $v_s(t)$ menjadi $dv_s/dt$ pada bentuk arus.</p>
  </details>

  <details>
  <summary><h3>B. Faktor redaman $\alpha$ dan frekuensi alami $\omega_0$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Parameter baku untuk menentukan jenis respons transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\alpha = R/(2L)$ dan $\omega_0 = 1/\sqrt{LC}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Akar karakteristik ditentukan langsung oleh perbandingan $\alpha$ terhadap $\omega_0$. Batas penerapan: Satuan keduanya adalah rad/s (atau Np/s untuk $\alpha$). Titik rawan: Tertukar rumus $\alpha$ seri ($R/2L$) dengan paralel ($1/2RC$). Rujukan bab: [S1] Ch. 8.2–8.3, [S2] Ch. 3.7, [S3] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar karakteristik ditentukan langsung oleh perbandingan $\alpha$ terhadap $\omega_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}, \quad \alpha = \frac{R}{2L}, \; \omega_0 = \frac{1}{\sqrt{LC}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan faktor redaman $\alpha$ dan frekuensi alami $\omega_0$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama ($R=100, L=0,5, C=50\,\mu$F): $\alpha=100$ rad/s dan $\omega_0=200$ rad/s. Latihan: Tentukan nilai $\alpha$ bila $R$ naik menjadi $250\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Satuan keduanya adalah rad/s (atau Np/s untuk $\alpha$).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan klasifikasi redaman di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus $\alpha$ seri ($R/2L$) dengan paralel ($1/2RC$).</p>
  </details>

  <details>
  <summary><h3>C. Rasio redaman tak berdimensi $\zeta$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Normalisasi $\zeta = \alpha/\omega_0$ sebagai indikator bentuk gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\zeta$ dan memetakannya ke tiga rezim redaman.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Rasio redaman memadatkan tiga parameter komponen ke satu angka tunggal. Batas penerapan: Relevan langsung dengan teori kendali orde dua. Titik rawan: Salah mengira $\zeta \gt 1$ berarti sistem berosilasi. Rujukan bab: [S1] Ch. 8.2–8.3, [S2] Ch. 3.7, [S3] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio redaman memadatkan tiga parameter komponen ke satu angka tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\zeta = \frac{\alpha}{\omega_0} = \frac{R}{2}\sqrt{\frac{C}{L}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan rasio redaman tak berdimensi $\zeta$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama, $\zeta = 100/200 = 0,50$ (berosilasi meluruh). Latihan: Hitung $\zeta$ bila $R=200\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Relevan langsung dengan teori kendali orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 39 dengan konsep <em>overshoot</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira $\zeta \gt 1$ berarti sistem berosilasi.</p>
  </details>

  <details>
  <summary><h3>D. Resistansi kritis $R_{\text{kritis}}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Nilai resistansi tepat saat $\alpha = \omega_0$ ($\zeta = 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang pemisah antara respons berosilasi dan non-osilasi.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Resistansi kritis adalah batas tercepat kembali ke tunak tanpa osilasi. Batas penerapan: Titik desain penting untuk sirkuit peredam (<em>snubber</em>). Titik rawan: Lupa faktor 2 di depan akar $\sqrt{L/C}$. Rujukan bab: [S1] Ch. 8.2–8.3, [S2] Ch. 3.7, [S3] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi kritis adalah batas tercepat kembali ke tunak tanpa osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R_{\text{kritis}} = 2\sqrt{\frac{L}{C}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan resistansi kritis $r_{\text{kritis}}$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $L=0,5$ H dan $C=50\,\mu$F, $R_{\text{kritis}} = 2\sqrt{10.000} = 200\,\Omega$. Latihan: Tentukan jenis redaman saat $R=180\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik desain penting untuk sirkuit peredam (<em>snubber</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 2 di depan akar $\sqrt{L/C}$.</p>
  </details>

  <details>
  <summary><h3>E. Akar karakteristik pada bidang kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Visualisasi posisi $s_1, s_2$ di paruh kiri bidang-$s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan akar real terpisah, akar kembar, dan konjugat kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Seluruh elemen pasif positif menghasilkan $\operatorname{Re}(s) \lt 0$ sehingga rangkaian stabil asimtotik. Batas penerapan: Pengantar intuitif menuju analisis domain-$s$ (Laplace). Titik rawan: Mengira komponen negatif pasif mungkin muncul pada RLC murni. Rujukan bab: [S1] Ch. 8.2–8.3, [S2] Ch. 3.7, [S3] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh elemen pasif positif menghasilkan $\operatorname{Re}(s) \lt 0$ sehingga rangkaian stabil asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Stabil pasif} \iff \operatorname{Re}(s_{1,2}) \lt 0$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan akar karakteristik pada bidang kompleks sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama, $s_{1,2} = -100 \pm j173,21$ rad/s di kuadran kiri bidang-$s$. Latihan: Tentukan letak akar bila $R=250\,\Omega$ ($s_1=-100, s_2=-400$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif menuju analisis domain-$s$ (Laplace).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kestabilan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen negatif pasif mungkin muncul pada RLC murni.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Tiga Rezim Redaman Transien</h2></summary>
<p><strong>Catatan:</strong> Solusi eksplisit <em>overdamped</em>, <em>critically damped</em>, dan <em>underdamped</em>.</p>

  <details>
  <summary><h3>A. Respons overdamped ($\alpha \gt \omega_0$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Dua akar real negatif berbeda tanpa osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis $i(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}$ dan menentukan $A_1, A_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Redaman besar menahan osilasi tetapi membuat respons melambat akibat kutub dominan dekat nol. Batas penerapan: Tidak ada osilasi maupun <em>overshoot</em>. Titik rawan: Salah menaruh tanda positif pada eksponen sehingga arus meledak. Rujukan bab: [S1] Ch. 8.3, [S2] Ch. 3.4, [S3] Ch. 3.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Redaman besar menahan osilasi tetapi membuat respons melambat akibat kutub dominan dekat nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}, \quad s_{1,2} \lt 0$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons overdamped ($\alpha \gt \omega_0$) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=250\,\Omega, L=0,5, C=50\,\mu$F: $s_1=-100, s_2=-400$ rad/s; kutub $-100$ meluruh jauh lebih lambat dari $-400$. Latihan: Tentukan $A_1, A_2$ jika $i(0)=0, i'(0)=30$ A/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada osilasi maupun <em>overshoot</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan terhadap <em>critically damped</em> di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda positif pada eksponen sehingga arus meledak.</p>
  </details>

  <details>
  <summary><h3>B. Respons critically damped ($\alpha = \omega_0$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Akar real kembar $s_1 = s_2 = -\alpha$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan bentuk $(A_1 + A_2 t)e^{-\alpha t}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Faktor pengali $t$ menjamin dua solusi bebas linier pada akar kembar. Batas penerapan: Batas optimal kembali ke nol tanpa berayun. Titik rawan: Lupa mengalikan $A_2$ dengan variabel $t$. Rujukan bab: [S1] Ch. 8.3, [S2] Ch. 3.4, [S3] Ch. 3.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali $t$ menjamin dua solusi bebas linier pada akar kembar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = (A_1 + A_2 t) e^{-\alpha t}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons critically damped ($\alpha = \omega_0$) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=200\,\Omega$ ($\alpha=200$), jika $i(0)=0$ dan $i'(0)=20$ A/s, diperoleh $i(t)=20t\,e^{-200t}$ A dengan puncak di $t=5$ ms. Latihan: Hitung arus puncak tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas optimal kembali ke nol tanpa berayun.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting pada instrumen ukur jarum.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $A_2$ dengan variabel $t$.</p>
  </details>

  <details>
  <summary><h3>C. Respons underdamped ($\alpha \lt \omega_0$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Osilasi teredam dengan frekuensi $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis $i(t) = e^{-\alpha t}(B_1\cos\omega_d t + B_2\sin\omega_d t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Energi berpindah bolak-balik antara L dan C sambil menyusut akibat panas di R. Batas penerapan: Selubung peluruhan ditentukan oleh $e^{-\alpha t}$. Titik rawan: Memakai $\omega_0$ alih-alih $\omega_d$ di dalam $\cos$ dan $\sin$. Rujukan bab: [S1] Ch. 8.3, [S2] Ch. 3.4, [S3] Ch. 3.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi berpindah bolak-balik antara L dan C sambil menyusut akibat panas di R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = e^{-\alpha t}(B_1 \cos \omega_d t + B_2 \sin \omega_d t), \quad \omega_d = \sqrt{\omega_0^2 - \alpha^2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons underdamped ($\alpha \lt \omega_0$) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama ($\alpha=100, \omega_0=200$), frekuensi teredam adalah $\omega_d = \sqrt{40.000-10.000} = 173,21$ rad/s. Latihan: Hitung periode semu $T_d = 2\pi/\omega_d$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selubung peluruhan ditentukan oleh $e^{-\alpha t}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan transien dengan resonansi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\omega_0$ alih-alih $\omega_d$ di dalam $\cos$ dan $\sin$.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan konstanta dari syarat awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Memakai $x(0^+)$ dan $x'(0^+)$ untuk menemukan $A_1, A_2$ atau $B_1, B_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sistem $2\times 2$ dari KVL saat $t=0^+$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Nilai turunan awal $i'(0^+)$ dihitung dari $v_L(0^+)/L$, bukan ditebak. Batas penerapan: Wajib konsisten memakai batas kanan $0^+$. Titik rawan: Menganggap $i'(0^+)=0$ hanya karena $i(0)=0$. Rujukan bab: [S1] Ch. 8.3, [S2] Ch. 3.4, [S3] Ch. 3.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai turunan awal $i'(0^+)$ dihitung dari $v_L(0^+)/L$, bukan ditebak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\frac{di}{dt}(0^+) = \frac{v_L(0^+)}{L}, \qquad \frac{dv_C}{dt}(0^+) = \frac{i_C(0^+)}{C}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan menentukan konstanta dari syarat awal sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $V_s=10$ V, $v_C(0)=0$, $i(0)=0$, maka $v_L(0^+)=10$ V sehingga $i'(0^+)=10/0,5=20$ A/s. Latihan: Tentukan $B_1, B_2$ kasus utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib konsisten memakai batas kanan $0^+$.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah tersulit yang paling sering diuji.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $i'(0^+)=0$ hanya karena $i(0)=0$.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan grafik ketiga rezim</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membandingkan <em>settling time</em> dan <em>overshoot</em> ketiga jenis redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur waktu kembali ke $\pm 2\%$ nilai tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: <em>Critically damped</em> paling cepat tanpa <em>overshoot</em>; <em>underdamped</em> naik cepat namun berayun; <em>overdamped</em> paling lamban. Batas penerapan: Dasar pemilihan resistor pada desain <em>filter</em> dan <em>snubber</em>. Titik rawan: Mengejar naik cepat tanpa mempertimbangkan lonjakan tegangan kapasitor. Rujukan bab: [S1] Ch. 8.3, [S2] Ch. 3.4, [S3] Ch. 3.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Critically damped</em> paling cepat tanpa <em>overshoot</em>; <em>underdamped</em> naik cepat namun berayun; <em>overdamped</em> paling lamban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Settling: } t_s \approx \frac{4}{\alpha} \text{ (envelope underdamped)}.$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan perbandingan grafik ketiga rezim sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\alpha=100$ rad/s, waktu <em>settling</em> selubung adalah $t_s \approx 4/100 = 40$ ms. Latihan: Bandingkan $t_s$ bila $R$ turun menjadi $10\,\Omega$ ($\alpha=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar pemilihan resistor pada desain <em>filter</em> dan <em>snubber</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Diringkas kembali pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar naik cepat tanpa mempertimbangkan lonjakan tegangan kapasitor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Respons Paksa dan Respons Lengkap</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan respons alami transien dengan respons tunak akibat sumber DC maupun AC.</p>

  <details>
  <summary><h3>A. Dekomposisi respons total</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menulis $x(t) = x_n(t) + x_f(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian homogen (transien) dari solusi partikular (tunak).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Karena PD bersifat linier, superposisi respons alami dan paksa menghasilkan solusi lengkap. Batas penerapan: Konstanta $B_1, B_2$ wajib dihitung <em>setelah</em> $x_f(t)$ ditambahkan. Titik rawan: Menentukan konstanta awal dari $x_n(t)$ saja sebelum menambah $x_f(t)$. Rujukan bab: [S1] Ch. 8.5, [S2] Ch. 3.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena PD bersifat linier, superposisi respons alami dan paksa menghasilkan solusi lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $x(t) = x_{\text{alami}}(t) + x_{\text{paksa}}(t)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan dekomposisi respons total sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada step RLC seri $V_s=10$ V, $v_C(t) = 10 + e^{-\alpha t}(B_1\cos\omega_d t + B_2\sin\omega_d t)$. Latihan: Pastikan nilai tunak $v_C(\infty)=10$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $B_1, B_2$ wajib dihitung <em>setelah</em> $x_f(t)$ ditambahkan.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip umum seluruh PD linier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta awal dari $x_n(t)$ saja sebelum menambah $x_f(t)$.</p>
  </details>

  <details>
  <summary><h3>B. Respons langkah DC pada RLC seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menyelesaikan tegangan kapasitor saat sakelar DC ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai tunak $v_C(\infty)=V_s$ dan lonjakan puncak <em>overshoot</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Untuk $\zeta \lt 1$, tegangan kapasitor dapat melampaui tegangan sumber $V_s$ sementara. Batas penerapan: Penting bagi pemilihan rating tegangan kapasitor. Titik rawan: Memasang kapasitor 10 V pada sumber step 10 V tanpa menghitung <em>overshoot</em>. Rujukan bab: [S1] Ch. 8.5, [S2] Ch. 3.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\zeta \lt 1$, tegangan kapasitor dapat melampaui tegangan sumber $V_s$ sementara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\%OS = 100\, e^{-\pi \zeta / \sqrt{1-\zeta^2}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons langkah dc pada rlc seri sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama ($\zeta=0,50$), persen <em>overshoot</em> adalah $100\,e^{-\pi(0,5)/\sqrt{0,75}} \approx 16,3\%$ (puncak $\approx 11,63$ V untuk sumber 10 V). Latihan: Hitung puncak jika $\zeta=0,2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting bagi pemilihan rating tegangan kapasitor.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait desain aman Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor 10 V pada sumber step 10 V tanpa menghitung <em>overshoot</em>.</p>
  </details>

  <details>
  <summary><h3>C. Respons terhadap eksitasi sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menggunakan metode koefisien tak tentu / fasor untuk sumber AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan solusi partikular $i_p(t) = I_m\cos(\omega t + \phi)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Setelah transien meluruh, seluruh arus dan tegangan berosilasi tepat pada frekuensi sumber $\omega$. Batas penerapan: Landasan langsung menuju analisis resonansi Bab 10. Titik rawan: Menjumlahkan $R$ dan $\omega L$ langsung tanpa akar jumlah kuadrat. Rujukan bab: [S1] Ch. 8.5, [S2] Ch. 3.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah transien meluruh, seluruh arus dan tegangan berosilasi tepat pada frekuensi sumber $\omega$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $I_m = \frac{V_m}{\sqrt{R^2 + (\omega L - 1/(\omega C))^2}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons terhadap eksitasi sinusoidal sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama dengan sumber $V_m=10$ V di $\omega=200$ rad/s ($\omega L = 100, 1/\omega C = 100$), arus tunak $I_m = 10/100 = 0,1$ A. Latihan: Hitung $I_m$ bila $\omega=400$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Landasan langsung menuju analisis resonansi Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani PD domain waktu ke fasor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $R$ dan $\omega L$ langsung tanpa akar jumlah kuadrat.</p>
  </details>

  <details>
  <summary><h3>D. Beda fasa antara tegangan dan arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menentukan sudut impedansi $\theta = \arctan\big((\omega L - 1/\omega C)/R\big)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat induktif (arus tertinggal) vs kapasitif (arus mendahului).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Tanda reaktansi bersih $X = \omega L - 1/(\omega C)$ menentukan apakah arus mendahului atau tertinggal. Batas penerapan: Khusus kondisi tunak sinusoidal (AC steady-state). Titik rawan: Menggunakan sudut derajat saat memanggil fungsi trigonometri radian. Rujukan bab: [S1] Ch. 8.5, [S2] Ch. 3.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda reaktansi bersih $X = \omega L - 1/(\omega C)$ menentukan apakah arus mendahului atau tertinggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\theta = \arctan\left(\frac{\omega L - 1/(\omega C)}{R}\right)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan beda fasa antara tegangan dan arus sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\omega=400$ rad/s ($X_L=200, X_C=50$), $\theta = \arctan(150/100) \approx 56,3^\circ$ (bersifat induktif). Latihan: Hitung $\theta$ di $\omega=100$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus kondisi tunak sinusoidal (AC steady-state).</p>
  <h4>Keterkaitan</h4>
  <p>Pada resonansi, $\theta = 0^\circ$ tepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut derajat saat memanggil fungsi trigonometri radian.</p>
  </details>

  <details>
  <summary><h3>E. Respons impuls dan pengantar Laplace</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Mengaitkan respons impuls dengan konvolusi dan transformasi Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran $H(s)$ sebagai rasio keluaran-masukan di domain $s$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Untuk sinyal masukan rumit, domain Laplace mengubah PD menjadi aljabar rasional. Batas penerapan: Pengantar ringan; rincian penuh berada di cabang Transformasi Laplace. Titik rawan: Mencampur notasi $s$ Laplace dengan $s$ indeks akar. Rujukan bab: [S1] Ch. 8.5, [S2] Ch. 3.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sinyal masukan rumit, domain Laplace mengubah PD menjadi aljabar rasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Z(s) = R + sL + \frac{1}{sC}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons impuls dan pengantar laplace sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama, $Z(s) = 100 + 0,5s + 20.000/s$. Kutub dari $sZ(s)=0$ tepat memberi $-100 \pm j173,2$ rad/s! Latihan: Cek kesamaan dengan Bab 4.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringan; rincian penuh berada di cabang Transformasi Laplace.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok domain waktu secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi $s$ Laplace dengan $s$ indeks akar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Impedansi Kompleks dan Diagram Fasor</h2></summary>
<p><strong>Catatan:</strong> Aljabar bilangan kompleks untuk mempercepat analisis kondisi tunak AC.</p>

  <details>
  <summary><h3>A. Impedansi R, L, dan C</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Representasi kompleks $Z_R=R$, $Z_L=j\omega L$, $Z_C=1/(j\omega C)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan hubungan diferensial menjadi hukum Ohm kompleks $\mathbf{V} = \mathbf{I}\mathbf{Z}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Notasi $j = \sqrt{-1}$ dipakai di teknik elektro agar tidak tertukar dengan arus $i$. Batas penerapan: Hanya sah pada sinyal sinusoidal frekuensi tunggal. Titik rawan: Menggunakan tanda positif untuk reaktansi kapasitif. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $j = \sqrt{-1}$ dipakai di teknik elektro agar tidak tertukar dengan arus $i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Z = R + j\left(\omega L - \frac{1}{\omega C}\right)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan impedansi r, l, dan c sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\omega=200$ rad/s kasus utama: $Z_L=j100\,\Omega$, $Z_C=-j100\,\Omega$, sehingga $Z = 100+j0\,\Omega$. Latihan: Tulis $Z$ dalam bentuk polar di $\omega=400$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah pada sinyal sinusoidal frekuensi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat analisis Bab 10–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda positif untuk reaktansi kapasitif.</p>
  </details>

  <details>
  <summary><h3>B. Magnitudo dan sudut impedansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Konversi bentuk kartesius $R+jX$ ke polar $|Z|\angle\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $|Z| = \sqrt{R^2 + X^2}$ dan sudut fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Magnitudo $|Z|$ menentukan besarnya amplitudo arus $I_m = V_m / |Z|$. Batas penerapan: Selalu periksa kuadran sudut dengan <code>atan2</code>. Titik rawan: Menjumlahkan magnitudo $|Z_L|+|Z_C|$ alih-alih selisihnya. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Magnitudo $|Z|$ menentukan besarnya amplitudo arus $I_m = V_m / |Z|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $|Z| = \sqrt{R^2 + X^2}, \qquad \theta = \operatorname{atan2}(X, R)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan magnitudo dan sudut impedansi sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\omega=400$ rad/s ($R=100, X=150$), $|Z| = \sqrt{10.000+22.500} \approx 180,28\,\Omega$. Latihan: Hitung arus puncak $I_m$ untuk $V_m=10$ V.</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu periksa kuadran sudut dengan <code>atan2</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna untuk menyusun grafik Bode di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan magnitudo $|Z_L|+|Z_C|$ alih-alih selisihnya.</p>
  </details>

  <details>
  <summary><h3>C. Diagram fasor tegangan seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Penjumlahan vektor $\mathbf{V}_R + \mathbf{V}_L + \mathbf{V}_C = \mathbf{V}_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa tegangan $V_L$ dan $V_C$ bisa lebih besar daripada $V_s$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Karena $\mathbf{V}_L$ dan $\mathbf{V}_C$ berlawanan arah ($180^\circ$), keduanya saling meniadakan pada resonansi. Batas penerapan: Pelajaran keselamatan penting pada desain induktor dan kapasitor. Titik rawan: Mengira $V_L$ tidak mungkin melebihi tegangan sumber. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\mathbf{V}_L$ dan $\mathbf{V}_C$ berlawanan arah ($180^\circ$), keduanya saling meniadakan pada resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $V_s = \sqrt{V_R^2 + (V_L - V_C)^2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan diagram fasor tegangan seri sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $V_R=10$ V, $V_L=100$ V, dan $V_C=100$ V (resonansi $Q=10$), tegangan total tetap $V_s = 10$ V! Latihan: Jelaskan bahaya isolasi saat $Q$ tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran keselamatan penting pada desain induktor dan kapasitor.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait faktor kualitas $Q$ di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $V_L$ tidak mungkin melebihi tegangan sumber.</p>
  </details>

  <details>
  <summary><h3>D. Admitansi untuk rangkaian paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menggunakan kebalikan impedansi $Y = 1/Z = G + jB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempermudah penjumlahan cabang paralel secara aljabar.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Konduktansi $G=1/R$ dan suseptansi $B=\omega C - 1/(\omega L)$ dijumlahkan langsung. Batas penerapan: Mempercepat perhitungan Bab 9. Titik rawan: Menjumlahkan $Z$ secara langsung pada cabang paralel. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konduktansi $G=1/R$ dan suseptansi $B=\omega C - 1/(\omega L)$ dijumlahkan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Y = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan admitansi untuk rangkaian paralel sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk paralel $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F di $\omega=200$: $Y = 0,01 + j(0,01 - 0,01) = 0,01$ S. Latihan: Tulis $|Y|$ di $\omega=100$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Mempercepat perhitungan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Dual sempurna impedansi seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $Z$ secara langsung pada cabang paralel.</p>
  </details>

  <details>
  <summary><h3>E. Daya rata-rata dan faktor daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menghitung $P = \frac{1}{2} V_m I_m \cos\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran $\cos\theta$ terhadap efisiensi pengiriman daya.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Hanya resistor yang menyerap daya rata-rata; L dan C hanya menyimpan lalu mengembalikan energi. Batas penerapan: Gunakan faktor $1/2$ bila memakai nilai puncak (bukan RMS). Titik rawan: Melupakan faktor $1/2$ saat memakai $V_m$ puncak. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya resistor yang menyerap daya rata-rata; L dan C hanya menyimpan lalu mengembalikan energi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $P = \frac{1}{2} V_m I_m \cos\theta = \frac{1}{2} I_m^2 R$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan daya rata-rata dan faktor daya sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada resonansi seri kasus utama ($V_m=10, R=100, \cos\theta=1$), daya serap maksimum adalah $P = 0,50$ W. Latihan: Hitung daya pada $\omega=400$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan faktor $1/2$ bila memakai nilai puncak (bukan RMS).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan definisi frekuensi setengah daya Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1/2$ saat memakai $V_m$ puncak.</p>
  </details>

  <details>
  <summary><h3>F. Pembagian tegangan kompleks</h3></summary>
  <p><strong>Catatan:</strong> Fokus F: Menghitung keluaran $V_C$ atau $V_R$ tanpa mencari arus lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus pembagi tegangan $\mathbf{V}_{\text{out}} = \mathbf{V}_s Z_{\text{out}}/Z_{\text{total}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pembagi tegangan menghasilkan langsung fungsi transfer $H(\omega)$ filter pasif. Batas penerapan: Digunakan untuk merancang filter RC dan RLC pada Bab 13. Titik rawan: Memakai rumus pembagi tegangan saat beban keluaran menarik arus besar. Rujukan bab: [S1] Ch. 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagi tegangan menghasilkan langsung fungsi transfer $H(\omega)$ filter pasif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $H(\omega) = \frac{\mathbf{V}_{\text{out}}}{\mathbf{V}_s} = \frac{Z_{\text{out}}}{Z_{\text{total}}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan pembagian tegangan kompleks sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keluaran pada R di resonansi, $H(\omega_0) = R/R = 1$ (penguatan 0 dB). Latihan: Tulis $H(\omega)$ untuk keluaran tegangan kapasitor.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk merancang filter RC dan RLC pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fasor dengan respons frekuensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus pembagi tegangan saat beban keluaran menarik arus besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Daya, Energi, dan Faktor Daya AC</h2></summary>
<p><strong>Catatan:</strong> Penerapan konsep daya aktif, reaktif, dan koreksi faktor daya.</p>

  <details>
  <summary><h3>A. Nilai RMS dan puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Konversi $V_{\text{rms}} = V_m / \sqrt{2}$ untuk gelombang sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya menggunakan nilai efektif $P = V_{\text{rms}} I_{\text{rms}} \cos\theta$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Nilai RMS menyatakan tegangan DC setara yang menghasilkan panas sama pada resistor. Batas penerapan: Faktor $\sqrt{2}$ khusus untuk gelombang sinusoidal murni. Titik rawan: Menggunakan faktor $\sqrt{2}$ pada gelombang kotak. Rujukan bab: [S1] Ch. 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai RMS menyatakan tegangan DC setara yang menghasilkan panas sama pada resistor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $V_{\text{rms}} = \frac{V_m}{\sqrt{2}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan nilai rms dan puncak sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $V_m = 10$ V puncak, $V_{\text{rms}} \approx 7,07$ V sehingga $P = 7,07^2 / 100 = 0,50$ W. Latihan: Cari $V_m$ dari listrik PLN 220 V RMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor $\sqrt{2}$ khusus untuk gelombang sinusoidal murni.</p>
  <h4>Keterkaitan</h4>
  <p>Standar industri ketenagalistrikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $\sqrt{2}$ pada gelombang kotak.</p>
  </details>

  <details>
  <summary><h3>B. Segitiga daya (P, Q, S)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Hubungan $S^2 = P^2 + Q^2$ dalam satuan W, VAR, dan VA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya nyata, reaktif, dan semu.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Daya semu $S$ menentukan kapasitas kabel/trafo, sedangkan $P$ adalah kerja berguna. Batas penerapan: Menjelaskan mengapa beban induktif membebani jaringan. Titik rawan: Menjumlahkan $P$ dan $Q$ secara aljabar langsung. Rujukan bab: [S1] Ch. 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya semu $S$ menentukan kapasitas kabel/trafo, sedangkan $P$ adalah kerja berguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $S = \sqrt{P^2 + Q^2}, \qquad \cos\theta = \frac{P}{S}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan segitiga daya (p, q, s) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika beban menyerap $P=400$ W dan $Q=300$ VAR, maka $S=500$ VA dan faktor daya $\cos\theta=0,80$. Latihan: Hitung arus pada tegangan 220 V RMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan mengapa beban induktif membebani jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan koreksi faktor daya Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $P$ dan $Q$ secara aljabar langsung.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi faktor daya dengan kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menambahkan kapasitor paralel untuk menekan $Q$ menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai $C$ agar faktor daya naik dari $\cos\theta_1$ ke $\cos\theta_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kapasitor paralel memasok daya reaktif lokal sehingga arus saluran turun tanpa mengubah daya aktif $P$. Batas penerapan: Praktik umum di pabrik bermotor induksi besar. Titik rawan: Salah menaruh kapasitor secara seri dengan beban. Rujukan bab: [S1] Ch. 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitor paralel memasok daya reaktif lokal sehingga arus saluran turun tanpa mengubah daya aktif $P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Q_C = P(\tan\theta_1 - \tan\theta_2), \qquad C = \frac{Q_C}{\omega V_{\text{rms}}^2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan koreksi faktor daya dengan kapasitor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan $P=400$ W dari pf 0,80 ($\tan=0,75$) ke pf 1,00 butuh $Q_C=300$ VAR. Di $f=50$ Hz dan 220 V RMS, $C \approx 19,7\,\mu$F. Latihan: Hitung $C$ bila target pf 0,95.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik umum di pabrik bermotor induksi besar.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan dengan resonansi paralel Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh kapasitor secara seri dengan beban.</p>
  </details>

  <details>
  <summary><h3>D. Transfer daya maksimum AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Syarat beban konjugat $Z_L = Z_{th}^*$ agar daya serap puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya maksimum $P_{\max} = |V_{th}|^2 / (8 R_{th})$ (puncak).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Beban konjugat menghilangkan reaktansi sumber sehingga resonansi tercapai tepat pada frekuensi kerja. Batas penerapan: Penting pada telekomunikasi dan pencocokan impedansi antena. Titik rawan: Menyetel $Z_L = Z_{th}$ tanpa tanda konjugat. Rujukan bab: [S1] Ch. 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban konjugat menghilangkan reaktansi sumber sehingga resonansi tercapai tepat pada frekuensi kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Z_L = Z_{\text{th}}^* = R_{\text{th}} - j X_{\text{th}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan transfer daya maksimum ac sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sumber memiliki $Z_{th} = 50 + j30\,\Omega$, beban idealnya $Z_L = 50 - j30\,\Omega$. Latihan: Hitung daya maksimum bila $|V_{th}|=20$ V puncak.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting pada telekomunikasi dan pencocokan impedansi antena.</p>
  <h4>Keterkaitan</h4>
  <p>Efisiensi daya 50% tetap menjadi batas transfer maksimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel $Z_L = Z_{th}$ tanpa tanda konjugat.</p>
  </details>

  <details>
  <summary><h3>E. Efisiensi dan rugi saluran</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menurunkan rugi $I^2 R_{\text{saluran}}$ lewat peningkatan faktor daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan rugi kawat saat pf membaik.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Rugi saluran berbanding terbalik dengan kuadrat faktor daya ($\propto 1/\cos^2\theta$). Batas penerapan: Justifikasi ekonomi pemasangan bank kapasitor. Titik rawan: Lupa pangkat dua saat membandingkan rasio faktor daya. Rujukan bab: [S1] Ch. 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi saluran berbanding terbalik dengan kuadrat faktor daya ($\propto 1/\cos^2\theta$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\frac{P_{\text{rugi,2}}}{P_{\text{rugi,1}}} = \left(\frac{\cos\theta_1}{\cos\theta_2}\right)^2$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan efisiensi dan rugi saluran sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan pf dari 0,80 ke 1,00 menurunkan rugi saluran menjadi $0,8^2 = 0,64$ (hemat 36% rugi panas!). Latihan: Hitung persen penurunan bila pf naik dari 0,70 ke 0,95.</p>
  <h4>Batas Cakupan</h4>
  <p>Justifikasi ekonomi pemasangan bank kapasitor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok analisis daya AC.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pangkat dua saat membandingkan rasio faktor daya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Rangkaian RLC Paralel</h2></summary>
<p><strong>Catatan:</strong> Dualitas penuh RLC paralel terhadap RLC seri menggunakan KCL dan admitansi.</p>

  <details>
  <summary><h3>A. Penurunan PD RLC paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Persamaan nodal $C\,dv'' + (1/R)\,dv' + (1/L)v = i_s'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\alpha_p = 1/(2RC)$ dan $\omega_0 = 1/\sqrt{LC}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Frekuensi alami $\omega_0$ sama seperti seri, tetapi redaman paralel $\alpha_p = 1/(2RC)$ berbanding terbalik dengan $R$. Batas penerapan: Waspadai perubahan makna $R$ besar vs kecil. Titik rawan: Memakai rumus $\alpha=R/(2L)$ pada RLC paralel. Rujukan bab: [S1] Ch. 8.4 &amp; Ch. 14.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi alami $\omega_0$ sama seperti seri, tetapi redaman paralel $\alpha_p = 1/(2RC)$ berbanding terbalik dengan $R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\alpha_p = \frac{1}{2RC}, \qquad \omega_0 = \frac{1}{\sqrt{LC}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan penurunan pd rlc paralel sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F paralel: $\alpha_p = 1/(2\cdot 100\cdot 50\times 10^{-6}) = 100$ rad/s dan $\omega_0=200$ rad/s. Latihan: Apa rezim redaman jika $R$ naik menjadi $500\,\Omega$?</p>
  <h4>Batas Cakupan</h4>
  <p>Waspadai perubahan makna $R$ besar vs kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci dualitas Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $\alpha=R/(2L)$ pada RLC paralel.</p>
  </details>

  <details>
  <summary><h3>B. Resonansi paralel (tank circuit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Impedansi mencapai <em>maksimum</em> $Z=R$ pada frekuensi resonansi $\omega_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan minimum $|Z|$ pada seri vs maksimum $|Z|$ pada paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada resonansi paralel, arus induktor dan kapasitor saling meniadakan sehingga hanya arus kecil ke $R$ yang ditarik dari sumber. Batas penerapan: Banyak dipakai pada rangkaian penala radio. Titik rawan: Menyangka resonansi selalu membuat impedansi turun minimum. Rujukan bab: [S1] Ch. 8.4 &amp; Ch. 14.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi paralel, arus induktor dan kapasitor saling meniadakan sehingga hanya arus kecil ke $R$ yang ditarik dari sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $|Z(\omega_0)| = R \text{ (maksimum)}, \qquad |Y(\omega_0)| = \frac{1}{R} \text{ (minimum)}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan resonansi paralel (tank circuit) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada RLC paralel dengan $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F, impedansi puncak di $\omega_0=200$ rad/s tepat $100\,\Omega$. Latihan: Hitung arus sumber bila $I_s=0,1$ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Banyak dipakai pada rangkaian penala radio.</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan sifat terhadap resonansi seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka resonansi selalu membuat impedansi turun minimum.</p>
  </details>

  <details>
  <summary><h3>C. Faktor kualitas paralel $Q_p$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Rumus $Q_p = R/(\omega_0 L) = \omega_0 RC$ untuk selektivitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Q_p$ dan lebar pita $BW = \omega_0 / Q_p = 1/(RC)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada paralel, resistansi $R$ yang lebih <em>besar</em> justru mempersempit pita dan menaikkan $Q_p$. Batas penerapan: Kebalikan langsung dari kasus seri. Titik rawan: Memakai $R$ kecil demi menaikkan $Q$ pada rangkaian paralel. Rujukan bab: [S1] Ch. 8.4 &amp; Ch. 14.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada paralel, resistansi $R$ yang lebih <em>besar</em> justru mempersempit pita dan menaikkan $Q_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Q_p = \frac{R}{\omega_0 L} = \omega_0 RC, \qquad BW = \frac{1}{RC}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan faktor kualitas paralel $q_p$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R=100\,\Omega, \omega_0=200, L=0,5$, $Q_p = 100/100 = 1,0$; jika $R=1000\,\Omega$, $Q_p$ naik menjadi $10$ dan $BW$ menyempit ke $20$ rad/s. Latihan: Cari $R$ untuk $Q_p=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kebalikan langsung dari kasus seri.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada desain osilator dan <em>band-stop/band-pass</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $R$ kecil demi menaikkan $Q$ pada rangkaian paralel.</p>
  </details>

  <details>
  <summary><h3>D. Tabel dualitas seri vs paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Ringkasan perbandingan langsung seluruh besaran kedua topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $\alpha$, $Q$, $BW$, $|Z(\omega_0)|$, dan arah arus/tegangan.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Dualitas menukar $R \leftrightarrow G$, $L \leftrightarrow C$, $v \leftrightarrow i$, dan $Z \leftrightarrow Y$. Batas penerapan: Menghilangkan kebingungan saat berpindah soal seri/paralel. Titik rawan: Menerapkan rumus seri secara otomatis pada rangkaian paralel. Rujukan bab: [S1] Ch. 8.4 &amp; Ch. 14.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dualitas menukar $R \leftrightarrow G$, $L \leftrightarrow C$, $v \leftrightarrow i$, dan $Z \leftrightarrow Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\alpha_s = \frac{R}{2L} \leftrightarrow \alpha_p = \frac{1}{2RC}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan tabel dualitas seri vs paralel sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus $R=100\,\Omega, L=0,5, C=50\,\mu$F, nilai $\alpha$ kebetulan sama-sama 100 rad/s; begitu $R$ diubah ke $50\,\Omega$, seri menjadi $\alpha_s=50$ sedangkan paralel menjadi $\alpha_p=200$! Latihan: Hitung kedua $Q$ di $R=50\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghilangkan kebingungan saat berpindah soal seri/paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat membantu pada ujian maupun desain praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus seri secara otomatis pada rangkaian paralel.</p>
  </details>

  <details>
  <summary><h3>E. Efek resistansi kawat induktor nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Mengubah induktor tak ideal $(L, R_w)$ seri menjadi cabang paralel ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_p \approx (1+Q_L^2)R_w$ untuk estimasi redaman nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Resistansi kawat kumparan membatasi nilai $Q$ maksimum yang mungkin dicapai di dunia nyata. Batas penerapan: Menjelaskan selisih antara teori ideal dan pengukuran osiloskop. Titik rawan: Mengabaikan resistansi kawat tembaga saat merancang rangkaian $Q$ tinggi. Rujukan bab: [S1] Ch. 8.4 &amp; Ch. 14.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi kawat kumparan membatasi nilai $Q$ maksimum yang mungkin dicapai di dunia nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R_p = R_w(1 + Q_L^2), \qquad Q_L = \frac{\omega_0 L}{R_w}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan efek resistansi kawat induktor nyata sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika induktor memiliki $Q_L=10$ dan $R_w=10\,\Omega$, resistansi paralel ekuivalennya adalah $R_p = 10(1+100)=1.010\,\Omega$. Latihan: Hitung $R_p$ jika $Q_L=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan selisih antara teori ideal dan pengukuran osiloskop.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan pada Bab 17 (pengukuran laboratorium).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resistansi kawat tembaga saat merancang rangkaian $Q$ tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Resonansi Seri, Q-Factor, dan Bandwidth</h2></summary>
<p><strong>Catatan:</strong> Analisis mendalam ketajaman kurva resonansi, frekuensi setengah daya, dan selektivitas.</p>

  <details>
  <summary><h3>A. Syarat resonansi seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Saat reaktansi induktif sama dengan kapasitif: $\omega_0 L = 1/(\omega_0 C)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\omega_0 = 1/\sqrt{LC}$ dan $f_0 = 1/(2\pi\sqrt{LC})$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada resonansi, impedansi murni resistif $Z=R$, arus maksimum, dan sudut fasa nol. Batas penerapan: Berlaku pada rangkaian RLC seri. Titik rawan: Menukar satuan rad/s dengan Hertz (lupa faktor $2\pi$). Rujukan bab: [S1] Ch. 14.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi, impedansi murni resistif $Z=R$, arus maksimum, dan sudut fasa nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan syarat resonansi seri sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $L=0,5$ H dan $C=50\,\mu$F, $\omega_0=200$ rad/s atau $f_0=31,83$ Hz. Latihan: Hitung $C$ agar $f_0=1$ kHz dengan $L=10$ mH.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rangkaian RLC seri.</p>
  <h4>Keterkaitan</h4>
  <p>Tidak bergantung pada besarnya nilai resistor $R$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar satuan rad/s dengan Hertz (lupa faktor $2\pi$).</p>
  </details>

  <details>
  <summary><h3>B. Faktor kualitas $Q$ dan penguatan tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Makna fisis $Q = \omega_0 L / R$ sebagai rasio energi tersimpan terhadap terbuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $Q$ serta tegangan puncak $V_L = V_C = Q V_s$ pada resonansi.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Faktor kualitas mengukur ketajaman puncak resonansi dan besarnya amplifikasi tegangan internal. Batas penerapan: Peringatan penting agar komponen tidak jebol saat resonansi. Titik rawan: Mengira $V_L$ selalu lebih kecil daripada $V_s$. Rujukan bab: [S1] Ch. 14.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kualitas mengukur ketajaman puncak resonansi dan besarnya amplifikasi tegangan internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Q = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 CR}, \qquad |V_L(\omega_0)| = |V_C(\omega_0)| = Q V_s$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan faktor kualitas $q$ dan penguatan tegangan sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus utama ($R=100\,\Omega$), $Q=1,0$. Bila $R$ diturunkan menjadi $10\,\Omega$, $Q$ melonjak ke $10,0$ sehingga tegangan kapasitor mencapai 100 V dari sumber 10 V! Latihan: Hitung $Q$ saat $R=50\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan penting agar komponen tidak jebol saat resonansi.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan lebar pita di subbab 10.C–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $V_L$ selalu lebih kecil daripada $V_s$.</p>
  </details>

  <details>
  <summary><h3>C. Frekuensi setengah daya $\omega_1, \omega_2$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Dua frekuensi ketika daya turun menjadi separuh maksimum ($|Z|=\sqrt{2}R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\omega_1$ dan $\omega_2$ serta memeriksa rata-rata geometrik $\omega_0 = \sqrt{\omega_1\omega_2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada $\omega_1$ dan $\omega_2$, arus turun menjadi $I_{\max}/\sqrt{2}$ (titik $-3$ dB). Batas penerapan: Rata-rata geometrik eksak berlaku untuk semua nilai $Q$. Titik rawan: Menggunakan $(\omega_1+\omega_2)/2 = \omega_0$ pada $Q=1$. Rujukan bab: [S1] Ch. 14.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\omega_1$ dan $\omega_2$, arus turun menjadi $I_{\max}/\sqrt{2}$ (titik $-3$ dB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}, \qquad \omega_0 = \sqrt{\omega_1 \omega_2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan frekuensi setengah daya $\omega_1, \omega_2$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama: $\omega_1=123,61$ rad/s dan $\omega_2=323,61$ rad/s. Cek: $\sqrt{\omega_1\omega_2}=200,0$ rad/s! Latihan: Hitung daya serap di $\omega_1$ (0,25 W).</p>
  <h4>Batas Cakupan</h4>
  <p>Rata-rata geometrik eksak berlaku untuk semua nilai $Q$.</p>
  <h4>Keterkaitan</h4>
  <p>Jangan memakai rata-rata aritmetik $(\omega_1+\omega_2)/2$ bila $Q$ rendah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $(\omega_1+\omega_2)/2 = \omega_0$ pada $Q=1$.</p>
  </details>

  <details>
  <summary><h3>D. Lebar pita (<em>bandwidth</em>) $BW$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Selisih $BW = \omega_2 - \omega_1 = R/L = \omega_0/Q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan $BW$, $Q$, dan ketajaman filter.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Makin besar $Q$, makin sempit lebar pita dan makin selektif rangkaian memilih satu frekuensi. Batas penerapan: Rumus eksak tanpa aproksimasi $Q$ besar. Titik rawan: Menganggap $Q$ tinggi melebarkan pita frekuensi. Rujukan bab: [S1] Ch. 14.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin besar $Q$, makin sempit lebar pita dan makin selektif rangkaian memilih satu frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $BW = \omega_2 - \omega_1 = \frac{R}{L} = \frac{\omega_0}{Q}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan lebar pita (<em>bandwidth</em>) $bw$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=100\,\Omega$: $BW=200$ rad/s ($Q=1$). Pada $R=10\,\Omega$: $BW=20$ rad/s ($Q=10$). Latihan: Hitung $BW$ dalam Hz untuk keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus eksak tanpa aproksimasi $Q$ besar.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam perancangan filter <em>band-pass</em> Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $Q$ tinggi melebarkan pita frekuensi.</p>
  </details>

  <details>
  <summary><h3>E. Aproksimasi simetris untuk $Q \ge 10$</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menyederhanakan $\omega_{1,2} \approx \omega_0 \mp BW/2$ saat pita sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji akurasi aproksimasi untuk $Q=10$ vs $Q=1$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Bila $Q \ge 10$, kurva resonansi hampir simetris di sekitar $\omega_0$ sehingga $\omega_{1,2} \approx \omega_0 \pm BW/2$. Batas penerapan: Praktis dipakai dalam desain cepat telekomunikasi. Titik rawan: Menerapkan aproksimasi simetris pada rangkaian berredaman besar. Rujukan bab: [S1] Ch. 14.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $Q \ge 10$, kurva resonansi hampir simetris di sekitar $\omega_0$ sehingga $\omega_{1,2} \approx \omega_0 \pm BW/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\omega_{1,2} \approx \omega_0 \mp \frac{BW}{2} \quad (Q \ge 10)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan aproksimasi simetris untuk $q \ge 10$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $Q=10$ ($\omega_0=200, BW=20$), aproksimasi memberi $190$ dan $210$ rad/s (sangat dekat dengan nilai eksak $190,25$ dan $210,25$ rad/s). Latihan: Bandingkan galat aproksimasi tersebut pada $Q=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis dipakai dalam desain cepat telekomunikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Jangan diterapkan untuk $Q \lt 5$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aproksimasi simetris pada rangkaian berredaman besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Respons Frekuensi dan Skala Desibel</h2></summary>
<p><strong>Catatan:</strong> Memetakan penguatan $|H(\omega)|$ dan fasa dalam grafik Bode logaritmik.</p>

  <details>
  <summary><h3>A. Skala desibel (dB)</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Konversi rasio amplitudo tegangan $20\log_{10}|H(\omega)|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah perkalian penguatan menjadi penjumlahan pada grafik.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Titik setengah daya $|H|=1/\sqrt{2} \approx 0,707$ tepat bernilai $-3$ dB. Batas penerapan: Untuk rasio daya gunakan pengali 10, untuk tegangan/arus gunakan 20. Titik rawan: Memakai $10\log_{10}$ saat menghitung rasio tegangan. Rujukan bab: [S1] Ch. 14.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik setengah daya $|H|=1/\sqrt{2} \approx 0,707$ tepat bernilai $-3$ dB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $|H|_{\text{dB}} = 20 \log_{10} |H(\omega)|$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan skala desibel (db) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penguatan 10 bernilai $+20$ dB, penguatan 1 bernilai $0$ dB, dan pelemahan $0,1$ bernilai $-20$ dB. Latihan: Hitung nilai dB untuk $|H|=0,5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk rasio daya gunakan pengali 10, untuk tegangan/arus gunakan 20.</p>
  <h4>Keterkaitan</h4>
  <p>Standar penyajian filter di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $10\log_{10}$ saat menghitung rasio tegangan.</p>
  </details>

  <details>
  <summary><h3>B. Frekuensi sudut (<em>corner frequency</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Titik belok kurva Bode pada $\omega_c = 1/RC$ (RC) atau $R/L$ (RL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi titik $-3$ dB dan kemiringan $-20$ dB/dekade.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Di atas $\omega_c$, filter <em>low-pass</em> orde satu melemahkan sinyal sebesar 20 dB tiap kenaikan frekuensi 10 kali lipat. Batas penerapan: Hanya tepat $-20$ dB/dekade untuk orde satu. Titik rawan: Menyamakan frekuensi sudut dalam rad/s langsung dengan Hz. Rujukan bab: [S1] Ch. 14.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di atas $\omega_c$, filter <em>low-pass</em> orde satu melemahkan sinyal sebesar 20 dB tiap kenaikan frekuensi 10 kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\omega_c = \frac{1}{RC} \text{ (RC)}, \qquad |H(\omega_c)| = \frac{1}{\sqrt{2}}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan frekuensi sudut (<em>corner frequency</em>) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=10$ k$\Omega$ dan $C=100\,\mu$F, $\omega_c = 1$ rad/s ($f_c \approx 0,159$ Hz). Di $\omega=10$ rad/s penguatan turun ke $\approx -20$ dB. Latihan: Hitung penguatan di $\omega=100$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tepat $-20$ dB/dekade untuk orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Filter orde dua RLC turun $-40$ dB/dekade.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan frekuensi sudut dalam rad/s langsung dengan Hz.</p>
  </details>

  <details>
  <summary><h3>C. Asimtot fasa orde satu dan dua</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Perubahan sudut fasa dari $0^\circ$ menuju $-90^\circ$ (orde 1) atau $-180^\circ$ (orde 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai fasa $-45^\circ$ tepat di $\omega_c$ pada <em>low-pass</em> RC.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Fasa bergeser satu dekade sebelum $\omega_c$ dan tuntas satu dekade sesudahnya. Batas penerapan: Penting untuk mengevaluasi distorsi fasa sinyal audio. Titik rawan: Menganggap fasa melompat seketika $0^\circ \to -90^\circ$ di $\omega_c$. Rujukan bab: [S1] Ch. 14.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fasa bergeser satu dekade sebelum $\omega_c$ dan tuntas satu dekade sesudahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\phi(\omega) = -\arctan(\omega / \omega_c)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan asimtot fasa orde satu dan dua sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\omega=\omega_c$, $\phi=-45^\circ$; di $0,1\omega_c$, $\phi \approx -5,7^\circ$; di $10\omega_c$, $\phi \approx -84,3^\circ$. Latihan: Hitung $\phi$ di $\omega=2\omega_c$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting untuk mengevaluasi distorsi fasa sinyal audio.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar stabilitas sistem kendali.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fasa melompat seketika $0^\circ \to -90^\circ$ di $\omega_c$.</p>
  </details>

  <details>
  <summary><h3>D. Puncak resonansi pada Bode RLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Pengaruh faktor $Q$ terhadap ketinggian puncak $|H(\omega_0)|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati lonjakan $+20\log_{10}(Q)$ dB pada $V_C$ di sekitar $\omega_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Rangkaian dengan $Q \gt 1/\sqrt{2}$ memunculkan puncak resonansi di atas 0 dB. Batas penerapan: Kunci membedakan respons mulus (<em>Butterworth</em>) dari respons berdenyut. Titik rawan: Mengabaikan bahaya lonjakan dB tinggi di dekat frekuensi alami. Rujukan bab: [S1] Ch. 14.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian dengan $Q \gt 1/\sqrt{2}$ memunculkan puncak resonansi di atas 0 dB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $|H_C(\omega_0)|_{\text{dB}} = 20 \log_{10}(Q)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan puncak resonansi pada bode rlc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat $Q=10$, tegangan kapasitor naik $+20$ dB (10× sumber) tepat di $\omega_0=200$ rad/s. Latihan: Hitung kenaikan dB bila $Q=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kunci membedakan respons mulus (<em>Butterworth</em>) dari respons berdenyut.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan <em>overshoot</em> domain waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahaya lonjakan dB tinggi di dekat frekuensi alami.</p>
  </details>

  <details>
  <summary><h3>E. Cara membaca grafik Bode praktis</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menarik informasi penguatan, <em>cut-off</em>, dan redaman dari satu gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langkah audit: cek 0 dB, cari titik $-3$ dB, ukur kemiringan dekade.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Grafik Bode menyatukan informasi frekuensi rendah hingga tinggi dalam satu sumbu logaritmik. Batas penerapan: Keterampilan dasar analisis rangkaian dan kendali. Titik rawan: Membaca sumbu horizontal logaritmik seolah berskala linear. Rujukan bab: [S1] Ch. 14.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik Bode menyatukan informasi frekuensi rendah hingga tinggi dalam satu sumbu logaritmik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Dekade: } \omega_2 / \omega_1 = 10$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan cara membaca grafik bode praktis sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penurunan dari $-3$ dB ke $-43$ dB dalam 1 dekade menandakan sistem berorde dua ($-40$ dB/dekade). Latihan: Berapa orde filter jika turun 60 dB per dekade?</p>
  <h4>Batas Cakupan</h4>
  <p>Keterampilan dasar analisis rangkaian dan kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali saat merancang filter pasif Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sumbu horizontal logaritmik seolah berskala linear.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Stabilitas, Penguatan, dan Rangkaian Aktif</h2></summary>
<p><strong>Catatan:</strong> Membandingkan rangkaian pasif stabil terhadap osilator/penguat aktif.</p>

  <details>
  <summary><h3>A. Pasivitas dan stabilitas mutlak</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Semua elemen R, L, C positif menjamin $\operatorname{Re}(s) \lt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara energi bahwa energi rangkaian pasif bebas selalu turun ($dE/dt \le 0$).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Karena $dE/dt = -i^2 R \le 0$, energi tidak mungkin tumbuh tanpa batas pada rangkaian pasif tanpa sumber. Batas penerapan: Kasus $R=0$ adalah osilator harmonik marginal stabil. Titik rawan: Menyangka rangkaian pasif bisa menghasilkan resonansi tak terhingga saat $R \gt 0$. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7, [S3] Ch. 3.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $dE/dt = -i^2 R \le 0$, energi tidak mungkin tumbuh tanpa batas pada rangkaian pasif tanpa sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\frac{d}{dt}\left(\frac{1}{2}Li^2 + \frac{1}{2}Cv^2\right) = -i^2 R \le 0$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan pasivitas dan stabilitas mutlak sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=100\,\Omega$ dan $i=0,1$ A, energi berkurang dengan laju $1,0$ W seketika. Latihan: Apa yang terjadi secara matematis jika $R=0$ ideal?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $R=0$ adalah osilator harmonik marginal stabil.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan fungsi Lyapunov.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka rangkaian pasif bisa menghasilkan resonansi tak terhingga saat $R \gt 0$.</p>
  </details>

  <details>
  <summary><h3>B. Konsep <em>margin</em> fasa sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Mengenal batas aman terhadap osilasi tak diinginkan pada loop umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu selisih sudut fasa terhadap $-180^\circ$ saat penguatan tepat 0 dB.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: <em>Margin</em> fasa positif besar menjaga respons tetap teredam saat nilai komponen bergeser. Batas penerapan: Pengantar konseptual menuju teori kendali. Titik rawan: Mengevaluasi fasa di frekuensi acak bukan frekuensi 0 dB. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7, [S3] Ch. 3.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Margin</em> fasa positif besar menjaga respons tetap teredam saat nilai komponen bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $PM = 180^\circ + \angle H(\omega_{gc})$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan konsep <em>margin</em> fasa sederhana sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada frekuensi crossover 0 dB fasanya $-125^\circ$, maka margin fasanya $PM = 55^\circ$ (sehat dan stabil). Latihan: Nilai apakah stabil jika fasanya $-190^\circ$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual menuju teori kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 39 dengan teknik kontrol.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi fasa di frekuensi acak bukan frekuensi 0 dB.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa osilator membutuhkan energi aktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Pengenalan singkat kompensasi rugi $i^2 R$ oleh penguat (op-amp).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat <em>negative effective resistance</em> agar kutub berada di sumbu imajiner.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Osilator stabil memanfaatkan elemen aktif untuk tepat menggantikan energi panas yang hilang di resistor. Batas penerapan: Terbatas pada pengantar konseptual (op-amp non-linier di luar fokus). Titik rawan: Mengira osilator terus berayun selamanya tanpa catu daya. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7, [S3] Ch. 3.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Osilator stabil memanfaatkan elemen aktif untuk tepat menggantikan energi panas yang hilang di resistor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R_{\text{eff}} = R - R_{\text{aktif}} = 0 \implies \alpha = 0$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengapa osilator membutuhkan energi aktif sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mempertahankan osilasi 200 rad/s pada $R=100\,\Omega$, rangkaian aktif harus mengkompensasi rugi daya sebesar $100\,i^2$ secara tepat. Latihan: Apa yang terjadi jika kompensasi lebih besar dari 100 $\Omega$?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengantar konseptual (op-amp non-linier di luar fokus).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal mula generator sinyal laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira osilator terus berayun selamanya tanpa catu daya.</p>
  </details>

  <details>
  <summary><h3>D. Efek toleransi komponen 5–10%</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menghitung pergeseran $\omega_0$ dan $Q$ akibat toleransi pabrik L dan C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu propagasi ketidakpastian $\Delta\omega_0/\omega_0 \approx -\frac{1}{2}(\Delta L/L + \Delta C/C)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Toleransi komponen membuat frekuensi resonansi aktual bergeser beberapa persen dari nilai nominal. Batas penerapan: Sangat penting bagi rancangan produksi massal. Titik rawan: Menggunakan nilai nominal eksak tanpa margin toleransi. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7, [S3] Ch. 3.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi komponen membuat frekuensi resonansi aktual bergeser beberapa persen dari nilai nominal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\left|\frac{\Delta \omega_0}{\omega_0}\right| \le \frac{1}{2}\left(\left|\frac{\Delta L}{L}\right| + \left|\frac{\Delta C}{C}\right|\right)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan efek toleransi komponen 5–10% sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $L$ dan $C$ masing-masing bertoleransi $\pm 5\%$, pergeseran maksimum $\omega_0$ mencapai $\pm 5\%$ (untuk 200 rad/s: 190–210 rad/s). Latihan: Hitung pergeseran jika $C$ bertoleransi $\pm 10\%$ dan $L$ $\pm 2\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi rancangan produksi massal.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam pada pengujian sensitivitas Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai nominal eksak tanpa margin toleransi.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman stabilitas RLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menyatukan peta letak kutub bidang-$s$ terhadap perilaku fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan letak kutub bidang-$s$: paruh kiri = stabil, sumbu imajiner = marginal, paruh kanan = tak stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Posisi kutub terhadap sumbu imajiner sepenuhnya menentukan karakter kestabilan sistem linier. Batas penerapan: Penutup blok teori kestabilan. Titik rawan: Menyamakan kestabilan marginal dengan kestabilan asimtotik. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7, [S3] Ch. 3.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi kutub terhadap sumbu imajiner sepenuhnya menentukan karakter kestabilan sistem linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\operatorname{Re}(s) \lt 0 \;(\text{stabil}), \; =0 \;(\text{marginal}), \; \gt 0 \;(\text{tak stabil})$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan rangkuman stabilitas rlc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian RLC dengan $R \gt 0$ selalu berada di $\operatorname{Re}(s) \lt 0$, termasuk kasus $R=1\,\Omega$ ($\alpha=1$). Latihan: Di mana letak kutub jika $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F?</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup blok teori kestabilan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi menjelang desain filter Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kestabilan marginal dengan kestabilan asimtotik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Filter Pasif</h2></summary>
<p><strong>Catatan:</strong> Merancang filter <em>low-pass</em>, <em>high-pass</em>, <em>band-pass</em>, dan <em>notch</em> dari kombinasi RLC.</p>

  <details>
  <summary><h3>A. Filter low-pass RC dan RLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Meloloskan frekuensi rendah dan meredam derau frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi potong $f_c = 1/(2\pi RC)$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada filter <em>low-pass</em>, keluaran diambil dari kapasitor yang bersifat <em>short</em> di frekuensi tinggi. Batas penerapan: Filter pasif tidak dapat memberikan penguatan di atas 1 (kecuali puncak resonansi RLC). Titik rawan: Mengambil keluaran di resistor saat berniat membuat <em>low-pass</em> RC. Rujukan bab: [S1] Ch. 14.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada filter <em>low-pass</em>, keluaran diambil dari kapasitor yang bersifat <em>short</em> di frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $H_{LP}(\omega) = \frac{1}{1 + j(\omega/\omega_c)}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan filter low-pass rc dan rlc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memotong derau di atas $f_c=100$ Hz dengan $C=1\,\mu$F, dibutuhkan $R = 1/(2\pi\cdot 100\cdot 10^{-6}) \approx 1,59$ k$\Omega$. Latihan: Hitung $f_c$ bila $C$ diganti $0,47\,\mu$F.</p>
  <h4>Batas Cakupan</h4>
  <p>Filter pasif tidak dapat memberikan penguatan di atas 1 (kecuali puncak resonansi RLC).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi dasar pemrosesan sinyal audio.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keluaran di resistor saat berniat membuat <em>low-pass</em> RC.</p>
  </details>

  <details>
  <summary><h3>B. Filter high-pass RC</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Memblokir DC dan meloloskan sinyal AC berfrekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keluaran di resistor pada rangkaian seri RC.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kapasitor bersifat <em>open circuit</em> di DC sehingga memblokir komponen frekuensi nol. Batas penerapan: Sering dipakai sebagai kapasitor kopling audio. Titik rawan: Lupa pengaruh resistansi beban berikutnya yang menggeser $f_c$. Rujukan bab: [S1] Ch. 14.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitor bersifat <em>open circuit</em> di DC sehingga memblokir komponen frekuensi nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $H_{HP}(\omega) = \frac{j(\omega/\omega_c)}{1 + j(\omega/\omega_c)}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan filter high-pass rc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R=1,59$ k$\Omega$ dan $C=1\,\mu$F, sinyal DC (0 Hz) diblokir 100% sementara sinyal 1 kHz lolos hampir penuh ($|H| \approx 0,995$). Latihan: Hitung $|H|$ pada $f=100$ Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Sering dipakai sebagai kapasitor kopling audio.</p>
  <h4>Keterkaitan</h4>
  <p>Dual sederhana dari <em>low-pass</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pengaruh resistansi beban berikutnya yang menggeser $f_c$.</p>
  </details>

  <details>
  <summary><h3>C. Filter band-pass RLC seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Mengambil keluaran tegangan di resistor sehingga hanya frekuensi sekitar $\omega_0$ lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R, L, C$ untuk frekuensi tengah dan lebar pita target.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada $\omega_0$, tegangan $V_L$ dan $V_C$ saling menghapus sehingga seluruh sumber muncul di resistor. Batas penerapan: Dipakai pada penerima radio dan pemisah kanal. Titik rawan: Mengambil keluaran di $L$ atau $C$ saat ingin respons <em>band-pass</em>. Rujukan bab: [S1] Ch. 14.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\omega_0$, tegangan $V_L$ dan $V_C$ saling menghapus sehingga seluruh sumber muncul di resistor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $H_{BP}(\omega) = \frac{R}{R + j(\omega L - 1/(\omega C))}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan filter band-pass rlc seri sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $f_0=31,83$ Hz ($\omega_0=200$) dan $BW=20$ rad/s dengan $L=0,5$ H, pilih $R = L\cdot BW = 10\,\Omega$ dan $C=50\,\mu$F. Latihan: Cari $R$ agar $BW=50$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Dipakai pada penerima radio dan pemisah kanal.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keluaran di $L$ atau $C$ saat ingin respons <em>band-pass</em>.</p>
  </details>

  <details>
  <summary><h3>D. Filter band-stop (notch)</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengambil keluaran gabungan $L+C$ untuk menolak satu frekuensi pengganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang penolak dengung jala-jala 50 Hz.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada resonansi seri, impedansi cabang $L+C$ menjadi nol sehingga frekuensi $\omega_0$ teredam penuh. Batas penerapan: Efektif menghilangkan interferensi sempit tertentu. Titik rawan: Melupakan efek resistansi kawat induktor yang mengurangi kedalaman <em>notch</em>. Rujukan bab: [S1] Ch. 14.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi seri, impedansi cabang $L+C$ menjadi nol sehingga frekuensi $\omega_0$ teredam penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $H_{BS}(\omega) = \frac{j(\omega L - 1/(\omega C))}{R + j(\omega L - 1/(\omega C))}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan filter band-stop (notch) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $L=0,5$ H, memilih $C = 1/((2\pi\cdot 50)^2 \cdot 0,5) \approx 20,3\,\mu$F membentuk penolak tepat di 50 Hz! Latihan: Hitung $R$ untuk lebar pita penolakan 10 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Efektif menghilangkan interferensi sempit tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Komplemen langsung <em>band-pass</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan efek resistansi kawat induktor yang mengurangi kedalaman <em>notch</em>.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aturan desain cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Daftar periksa pemilihan topologi filter sesuai target sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu pemetaan kebutuhan $\to$ komponen keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Memilih titik ukur keluaran ($V_R$, $V_C$, $V_L$, atau $V_{L+C}$) sepenuhnya menentukan jenis filter RLC. Batas penerapan: Sangat praktis untuk pengujian cepat di laboratorium. Titik rawan: Memasang dua probe ground berbeda yang memicu hubung singkat. Rujukan bab: [S1] Ch. 14.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih titik ukur keluaran ($V_R$, $V_C$, $V_L$, atau $V_{L+C}$) sepenuhnya menentukan jenis filter RLC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $V_R \to BP; \quad V_{L+C} \to BS; \quad V_C \to LP; \quad V_L \to HP$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan ringkasan aturan desain cepat sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu rangkaian seri $R=10\,\Omega, L=0,5$ H, $C=50\,\mu$F yang sama, memindah probe osiloskop dari $R$ ke $L+C$ langsung mengubah fungsi dari <em>band-pass</em> ke <em>notch</em>! Latihan: Verifikasi nilai $|H(\omega_0)|$ di $V_R$ dan $V_{L+C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat praktis untuk pengujian cepat di laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok aplikasi filter.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua probe ground berbeda yang memicu hubung singkat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Superposisi dan Sinyal Masukan Majemuk</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan rangkaian RLC yang diberi gabungan sumber DC dan AC berbeda frekuensi.</p>

  <details>
  <summary><h3>A. Prinsip superposisi pada RLC linier</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Memecah sumber majemuk menjadi komponen frekuensi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontribusi tiap frekuensi secara terpisah lalu menjumlahkannya kembali.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Karena komponen R, L, C linier, total arus adalah jumlah aljabar respons terhadap setiap sumber frekuensi. Batas penerapan: Tidak boleh dipakai langsung untuk menghitung <em>daya</em> (daya bersifat kuadratik). Titik rawan: Menjumlahkan daya tiap frekuensi secara keliru bila ada komponen DC+AC tak ortogonal. Rujukan bab: [S1] Ch. 4.3 &amp; Ch. 10.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena komponen R, L, C linier, total arus adalah jumlah aljabar respons terhadap setiap sumber frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $i(t) = i_{\text{DC}} + i_{\omega_1}(t) + i_{\omega_2}(t)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan prinsip superposisi pada rlc linier sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sumber $v_s(t) = 5 + 10\cos(200t)$ V pada RLC seri kasus utama, komponen DC memberi $i_{\text{DC}}=0$ (diblokir C) dan komponen AC memberi $i_{\text{AC}}=0,1\cos(200t)$ A. Latihan: Cari $v_C(t)$ total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh dipakai langsung untuk menghitung <em>daya</em> (daya bersifat kuadratik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis deret Fourier pada rangkaian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan daya tiap frekuensi secara keliru bila ada komponen DC+AC tak ortogonal.</p>
  </details>

  <details>
  <summary><h3>B. Respons terhadap sinyal kotak periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menguraikan gelombang kotak menjadi deret harmonik ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati bagaimana RLC $Q$ tinggi menyaring harmonik ketiga.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Filter RLC <em>band-pass</em> yang ditala pada frekuensi dasar $\omega_0$ mengubah gelombang kotak menjadi sinus murni. Batas penerapan: Contoh nyata sinergi deret Fourier dan PD rangkaian. Titik rawan: Mengira gelombang kotak hanya punya satu frekuensi tunggal. Rujukan bab: [S1] Ch. 4.3 &amp; Ch. 10.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter RLC <em>band-pass</em> yang ditala pada frekuensi dasar $\omega_0$ mengubah gelombang kotak menjadi sinus murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $v_s(t) = \frac{4V_m}{\pi}\left(\sin\omega_0 t + \frac{1}{3}\sin 3\omega_0 t + \dots\right)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons terhadap sinyal kotak periodik sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=10\,\Omega$ ($Q=10$), harmonik pertama di $\omega_0=200$ lolos penuh ($|H|=1$), sedangkan harmonik ke-3 di $600$ rad/s ($X \approx 267\,\Omega$) teredam ke $|H| \approx 0,037$! Latihan: Hitung redaman harmonik ke-5.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh nyata sinergi deret Fourier dan PD rangkaian.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar menuju pemrosesan sinyal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang kotak hanya punya satu frekuensi tunggal.</p>
  </details>

  <details>
  <summary><h3>C. Mengaktifkan satu sumber tiap kali</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Prosedur mematikan sumber independen lain (V=0 hubung singkat, I=0 buka).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mematikan sumber dengan benar tanpa mengganggu sumber terikat.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Sumber tegangan nol diganti kawat (<em>short</em>), sumber arus nol diganti celah terbuka (<em>open</em>). Batas penerapan: Sumber dependen tidak boleh dimatikan. Titik rawan: Membuka sumber tegangan (bukan menghubungsingkatkan) saat superposisi. Rujukan bab: [S1] Ch. 4.3 &amp; Ch. 10.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumber tegangan nol diganti kawat (<em>short</em>), sumber arus nol diganti celah terbuka (<em>open</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $V_s = 0 \to \text{short}; \qquad I_s = 0 \to \text{open}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengaktifkan satu sumber tiap kali sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada rangkaian dua sumber (10 V DC dan 1 A AC), hitung $v_C$ dari 10 V saja (1 A dibuka), lalu dari 1 A saja (10 V di-short), kemudian jumlahkan. Latihan: Tulis sketsa langkahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Sumber dependen tidak boleh dimatikan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah analisis rangkaian multi-sumber.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka sumber tegangan (bukan menghubungsingkatkan) saat superposisi.</p>
  </details>

  <details>
  <summary><h3>D. Daya total dari sinyal multi-frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menggunakan RMS gabungan untuk frekuensi ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $I_{\text{rms,tot}} = \sqrt{I_{\text{DC}}^2 + I_{1,\text{rms}}^2 + I_{2,\text{rms}}^2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Komponen berbeda frekuensi saling ortogonal sehingga daya rata-rata totalnya adalah jumlah daya masing-masing. Batas penerapan: Berlaku karena integral silang dua frekuensi berbeda dalam 1 periode bernilai nol. Titik rawan: Menjumlahkan amplitudo $I_{\text{DC}}+I_1$ lalu mengkuadratkannya. Rujukan bab: [S1] Ch. 4.3 &amp; Ch. 10.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen berbeda frekuensi saling ortogonal sehingga daya rata-rata totalnya adalah jumlah daya masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $P_{\text{tot}} = I_{\text{DC}}^2 R + I_{1,\text{rms}}^2 R + I_{2,\text{rms}}^2 R$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan daya total dari sinyal multi-frekuensi sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $i(t) = 0,2 + 0,1\cos(200t)$ A pada $R=100\,\Omega$: $P_{\text{tot}} = 100(0,04 + 0,005) = 4,5$ W. Latihan: Hitung $P_{\text{tot}}$ jika amplitudo AC naik jadi $0,2$ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku karena integral silang dua frekuensi berbeda dalam 1 periode bernilai nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah kesalahan umum subbab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan amplitudo $I_{\text{DC}}+I_1$ lalu mengkuadratkannya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas linearitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Kapan superposisi gagal akibat elemen non-linier seperti dioda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri non-linearitas dalam rangkaian praktis.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kehadiran dioda, transistor jenuh, atau inti induktor jenuh membatalkan prinsip superposisi. Batas penerapan: Peringatan batas penting sebelum aplikasi industri. Titik rawan: Menerapkan superposisi pada rangkaian penyearah AC-DC. Rujukan bab: [S1] Ch. 4.3 &amp; Ch. 10.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran dioda, transistor jenuh, atau inti induktor jenuh membatalkan prinsip superposisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $T(a x_1 + b x_2) \neq a T(x_1) + b T(x_2) \implies \text{superposisi gagal}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan ringkasan batas linearitas sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyearah dioda yang diberi $5 + 10\cos(\omega t)$ tidak bisa dipecah terpisah karena ambang nyala 0,7 V bergantung pada jumlah tegangan total sesaat. Latihan: Sebutkan satu komponen non-linier lain di laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan batas penting sebelum aplikasi industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok analisis linier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan superposisi pada rangkaian penyearah AC-DC.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Metode Numerik untuk Transien RLC</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan PD RLC secara numerik memakai metode Euler dan RK4 saat sumber rumit.</p>

  <details>
  <summary><h3>A. Mengubah PD orde dua ke sistem orde satu</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menulis variabel keadaan $x_1 = q$ (atau $v_C$) dan $x_2 = i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah $Li'' + Ri' + i/C = v_s'$ menjadi dua PD orde satu kopel.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Solver numerik standar selalu menerima sistem orde satu $x' = f(t, x)$. Batas penerapan: Cocok langsung untuk Python/MATLAB (<code>scipy.integrate.solve_ivp</code>). Titik rawan: Salah tanda pada $-Ri - v_C$ dalam persamaan $di/dt$. Rujukan bab: [S2] Ch. 8, [S3] Ch. 2.4–2.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solver numerik standar selalu menerima sistem orde satu $x' = f(t, x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\frac{dv_C}{dt} = \frac{i}{C}, \qquad \frac{di}{dt} = \frac{v_s(t) - Ri - v_C}{L}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengubah pd orde dua ke sistem orde satu sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama dengan $v_s=10$ V dan awal $(v_C, i) = (0, 0)$, turunan awal adalah $(0, 20)$. Latihan: Evaluasi turunan pada langkah kedua bila $v_C=0,1$ V dan $i=0,2$ A.</p>
  <h4>Batas Cakupan</h4>
  <p>Cocok langsung untuk Python/MATLAB (<code>scipy.integrate.solve_ivp</code>).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 39 dengan simulasi komputer.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada $-Ri - v_C$ dalam persamaan $di/dt$.</p>
  </details>

  <details>
  <summary><h3>B. Langkah waktu $\Delta t$ pada metode Euler</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Memilih ukuran langkah aman terhadap kestabilan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $\Delta t$ terhadap $\tau$ dan $T_d$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Langkah Euler terlalu besar membuat solusi berosilasi liar dan meledak meski rangkaian pasif stabil. Batas penerapan: Euler hanya dipakai untuk pemahaman awal. Titik rawan: Menggunakan langkah sama dengan periode osilasi. Rujukan bab: [S2] Ch. 8, [S3] Ch. 2.4–2.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah Euler terlalu besar membuat solusi berosilasi liar dan meledak meski rangkaian pasif stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\Delta t \ll \frac{1}{\omega_0} \; (\text{disarankan } \Delta t \le 0,05\,\tau)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan langkah waktu $\delta t$ pada metode euler sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus utama ($\omega_0=200$ rad/s, $T_0=31,4$ ms), langkah aman adalah $\Delta t \le 0,5$ ms. Dengan $\Delta t=0,5$ ms, satu langkah Euler dari nol memberi $i_1 = 0 + 0,0005(20) = 0,01$ A. Latihan: Apa yang terjadi bila $\Delta t = 20$ ms?</p>
  <h4>Batas Cakupan</h4>
  <p>Euler hanya dipakai untuk pemahaman awal.</p>
  <h4>Keterkaitan</h4>
  <p>Untuk akurasi tinggi gunakan RK4 di subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan langkah sama dengan periode osilasi.</p>
  </details>

  <details>
  <summary><h3>C. Keunggulan Runge-Kutta orde 4 (RK4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menjaga akurasi fase dan amplitudo gelombang dengan galat $O(\Delta t^4)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa RK4 jauh lebih stabil daripada Euler.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: RK4 mengevaluasi empat kemiringan berbobot tiap langkah sehingga sangat akurat untuk simulasi osilasi. Batas penerapan: Metode default praktis pada hampir semua simulator sirkuit. Titik rawan: Mengabaikan kebutuhan langkah kecil pada sistem <em>stiff</em>. Rujukan bab: [S2] Ch. 8, [S3] Ch. 2.4–2.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RK4 mengevaluasi empat kemiringan berbobot tiap langkah sehingga sangat akurat untuk simulasi osilasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $x_{n+1} = x_n + \frac{\Delta t}{6}(k_1 + 2k_2 + 2k_3 + k_4)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan keunggulan runge-kutta orde 4 (rk4) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\Delta t = 0,5$ ms, galat amplitudo RK4 lebih kecil dari $10^{-5}$, jauh lebih tajam dibanding Euler yang meleset beberapa persen. Latihan: Bandingkan jumlah evaluasi fungsi per langkah RK4 vs Euler.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode default praktis pada hampir semua simulator sirkuit.</p>
  <h4>Keterkaitan</h4>
  <p>Mudah diintegrasikan dalam 15 baris Python.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebutuhan langkah kecil pada sistem <em>stiff</em>.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi sistem kaku (<em>stiff</em>) pada RLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Saat dua konstanta waktu terpaut jauh ($|s_2/s_1| \gg 100$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan metode eksplisit lambat dan perlu metode implisit.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada RLC <em>overdamped</em> ekstrem ($R$ sangat besar), akar lambat menentukan waktu simulasi sedangkan akar cepat membatasi $\Delta t$. Batas penerapan: Gunakan <code>Radau</code> atau <code>BDF</code> di SciPy untuk kasus kaku. Titik rawan: Memaksa metode eksplisit berjalan tanpa batas waktu. Rujukan bab: [S2] Ch. 8, [S3] Ch. 2.4–2.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada RLC <em>overdamped</em> ekstrem ($R$ sangat besar), akar lambat menentukan waktu simulasi sedangkan akar cepat membatasi $\Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Rasio kaku} = \frac{|s_2|}{|s_1|}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan deteksi sistem kaku (<em>stiff</em>) pada rlc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $s_1=-1$ dan $s_2=-1000$, rasio kekakuan mencapai 1.000 sehingga Euler butuh ribuan langkah hanya demi melacak peluruhan lambat. Latihan: Hitung rasio kekakuan kasus overdamped $R=250\,\Omega$ ($s_1=-100, s_2=-400$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan <code>Radau</code> atau <code>BDF</code> di SciPy untuk kasus kaku.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi wawasan simulasi SPICE modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa metode eksplisit berjalan tanpa batas waktu.</p>
  </details>

  <details>
  <summary><h3>E. Validasi kode terhadap solusi analitik</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membandingkan titik hasil numerik dengan rumus Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat absolut maksimum $|x_{\text{num}} - x_{\text{analitik}}|$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Selalu uji simulator menggunakan satu kasus analitik yang sudah diketahui jawabannya sebelum dipakai ke sinyal rumit. Batas penerapan: Disiplin dasar komputasi ilmiah. Titik rawan: Langsung mempercayai grafik simulator tanpa uji konvergensi. Rujukan bab: [S2] Ch. 8, [S3] Ch. 2.4–2.6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu uji simulator menggunakan satu kasus analitik yang sudah diketahui jawabannya sebelum dipakai ke sinyal rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\epsilon_{\max} = \max_k |v_{C,\text{num}}(t_k) - v_{C,\text{eksak}}(t_k)|$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan validasi kode terhadap solusi analitik sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus <em>underdamped</em> $V_s=10$ V, bandingkan puncak <em>overshoot</em> numerik terhadap nilai teoritis $11,63$ V; selisih di bawah $0,01$ V menandakan kode sah. Latihan: Tuliskan 3 kasus uji wajib (over/crit/under).</p>
  <h4>Batas Cakupan</h4>
  <p>Disiplin dasar komputasi ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kredibilitas hasil simulasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai grafik simulator tanpa uji konvergensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Sensitivitas dan Desain</h2></summary>
<p><strong>Catatan:</strong> Menilai dampak perubahan R, L, dan C terhadap performa sirkuit.</p>

  <details>
  <summary><h3>A. Sensitivitas $\omega_0$ terhadap L dan C</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Turunan parsial relatif $S_L^{\omega_0} = S_C^{\omega_0} = -1/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur persen perubahan $\omega_0$ akibat 1% perubahan komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kenaikan $L$ atau $C$ sebesar 1% selalu menurunkan frekuensi resonansi sebesar 0,5%. Batas penerapan: Aproksimasi linear akurat untuk perubahan kecil ($\le 10\%$). Titik rawan: Menganggap perubahan 4% pada $C$ juga menggeser $\omega_0$ sebesar 4%. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan $L$ atau $C$ sebesar 1% selalu menurunkan frekuensi resonansi sebesar 0,5%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $S_L^{\omega_0} = \frac{\partial \omega_0}{\partial L}\frac{L}{\omega_0} = -\frac{1}{2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan sensitivitas $\omega_0$ terhadap l dan c sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $C$ naik 4% (karena suhu), $\omega_0=200$ rad/s turun sekitar 2% menjadi $196$ rad/s. Latihan: Hitung sensitivitas $BW$ terhadap $R$ dan $L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi linear akurat untuk perubahan kecil ($\le 10\%$).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan kapasitor stabil suhu (NP0/C0G).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan 4% pada $C$ juga menggeser $\omega_0$ sebesar 4%.</p>
  </details>

  <details>
  <summary><h3>B. Sensitivitas $Q$ terhadap R, L, dan C</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menghitung $S_R^Q = -1$, $S_L^Q = +1/2$, $S_C^Q = -1/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi komponen paling sensitif bagi ketajaman filter.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada RLC seri, faktor kualitas paling sensitif terhadap perubahan resistansi $R$. Batas penerapan: Menjelaskan mengapa resistor presisi dibutuhkan di filter $Q$ tinggi. Titik rawan: Mengira $Q$ hanya bergantung pada rasio $L/C$. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada RLC seri, faktor kualitas paling sensitif terhadap perubahan resistansi $R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $S_R^Q = -1, \quad S_L^Q = +\frac{1}{2}, \quad S_C^Q = -\frac{1}{2}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan sensitivitas $q$ terhadap r, l, dan c sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $R$ naik 5% akibat panas, $Q$ turun tepat sekitar 5% (dari 10 ke 9,5). Latihan: Hitung perubahan $Q$ bila $L$ naik 2% dan $R$ tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan mengapa resistor presisi dibutuhkan di filter $Q$ tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis toleransi Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $Q$ hanya bergantung pada rasio $L/C$.</p>
  </details>

  <details>
  <summary><h3>C. Desain cepat dari spesifikasi $(f_0, BW)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Prosedur tiga langkah memilih R, L, dan C dari target frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan nilai standar $C$ dulu, lalu hitung $L$ dan $R$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Karena pilihan kapasitor standar jauh lebih terbatas, desain praktis selalu dimulai dari memilih nilai $C$ komersial. Batas penerapan: Sangat berguna bagi perancangan praktis. Titik rawan: Memilih nilai induktor/kapasitor ganjil yang tidak dijual di pasaran. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena pilihan kapasitor standar jauh lebih terbatas, desain praktis selalu dimulai dari memilih nilai $C$ komersial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $L = \frac{1}{(2\pi f_0)^2 C}, \qquad R = L \cdot BW$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan desain cepat dari spesifikasi $(f_0, bw)$ sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target $f_0=1$ kHz dan $BW=200\pi$ rad/s (100 Hz) dengan $C=10$ nF memberi $L \approx 2,53$ H dan $R \approx 1,59$ k$\Omega$. Latihan: Ulangi jika dipilih $C=100$ nF.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna bagi perancangan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan penuh di studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai induktor/kapasitor ganjil yang tidak dijual di pasaran.</p>
  </details>

  <details>
  <summary><h3>D. Batas daya dan panas pada resistor</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Memastikan rating watt resistor aman di atas daya resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_{\text{res}}$ dengan faktor keamanan $2\times$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada resonansi seri, seluruh daya jatuh pada resistor sehingga rating watt wajib dicek. Batas penerapan: Mencegah kerusakan komponen akibat panas berlebih. Titik rawan: Memasang resistor 1/4 W pada beban resonansi 5 W. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada resonansi seri, seluruh daya jatuh pada resistor sehingga rating watt wajib dicek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $P_{\text{rating}} \ge 2 \cdot \frac{V_m^2}{2R} = \frac{V_m^2}{R}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan batas daya dan panas pada resistor sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $V_m=10$ V dan $R=10\,\Omega$, daya rata-rata resonansi mencapai $5$ W sehingga diperlukan resistor minimal 10 W! Latihan: Hitung rating aman bila $R=100\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah kerusakan komponen akibat panas berlebih.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan kembali dengan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor 1/4 W pada beban resonansi 5 W.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Lima pengecekan wajib sebelum merakit rangkaian RLC nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu cek rezim redaman, <em>overshoot</em>, rating V kapasitor, rating W resistor, dan toleransi.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Daftar periksa lima poin ini mencegah kegagalan perangkat saat uji pertama. Batas penerapan: Standar kendali mutu rekayasa. Titik rawan: Mengabaikan tegangan puncak internal kapasitor. Rujukan bab: [S1] Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa lima poin ini mencegah kegagalan perangkat saat uji pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Desain sah} \iff \text{target } (f_0, Q) \land \text{aman } (V_C, P_R)$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan daftar periksa validasi desain sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $Q=10, V_s=10$ V, pastikan kapasitor berating minimal 150 V (di atas puncak 100 V AC) dan resistor minimal 10 W. Latihan: Terapkan daftar periksa pada desain $R=100\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kendali mutu rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk ke Bab 17 (laboratorium).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tegangan puncak internal kapasitor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pengukuran dan Verifikasi Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan hasil perhitungan PD dengan pembacaan osiloskop di meja praktik.</p>

  <details>
  <summary><h3>A. Mengukur $\tau$ dari layar osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Membaca waktu turun ke 36,8% atau naik ke 63,2%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak nilai $\tau$ eksperimen dan membandingkannya dengan $RC$ atau $L/R$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pengukuran langsung kurva langkah di osiloskop mengonfirmasi model orde satu. Batas penerapan: Perhatikan impedansi input probe osiloskop ($1\text{ M}\Omega$). Titik rawan: Membaca waktu 50% alih-alih 63,2% sebagai konstanta waktu $\tau$. Rujukan bab: [S1] Ch. 7–8 &amp; Ch. 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran langsung kurva langkah di osiloskop mengonfirmasi model orde satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\tau_{\text{ukur}} = t_{63,2\%} - t_0$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengukur $\tau$ dari layar osiloskop sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika gelombang naik dari 0 ke 6,32 V (dari puncak 10 V) dalam 1,05 s dibanding teori 1,00 s, galatnya hanya +5% (dalam toleransi kapasitor). Latihan: Hitung galat persen jika terbaca 0,92 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan impedansi input probe osiloskop ($1\text{ M}\Omega$).</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kepercayaan antara teori dan eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca waktu 50% alih-alih 63,2% sebagai konstanta waktu $\tau$.</p>
  </details>

  <details>
  <summary><h3>B. Mengukur $\alpha$ dan $\omega_d$ dari <em>ringing</em></h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menggunakan <em>logarithmic decrement</em> pada dua puncak berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\delta = \ln(y_1 / y_2) = \alpha T_d$ untuk mendapatkan $\alpha$ dan $Q$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Laju penyusutan dua puncak osilasi berurutan mengungkap resistansi total nyata termasuk resistansi kawat. Batas penerapan: Cara tercepat mengukur resistansi AC kumparan di lab. Titik rawan: Mengukur puncak ke lembah alih-alih dua puncak sefasa berurutan. Rujukan bab: [S1] Ch. 7–8 &amp; Ch. 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju penyusutan dua puncak osilasi berurutan mengungkap resistansi total nyata termasuk resistansi kawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\delta = \ln\left(\frac{y_1}{y_2}\right) = \alpha T_d \implies \alpha = \frac{\delta}{T_d}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengukur $\alpha$ dan $\omega_d$ dari <em>ringing</em> sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua puncak terukur $y_1=2,0$ V dan $y_2=0,736$ V berjarak $T_d=36,3$ ms, maka $\delta=1,0$ sehingga $\alpha \approx 27,5$ rad/s. Latihan: Cari resistansi total bila $L=0,5$ H ($R_{\text{tot}}=2\alpha L$).</p>
  <h4>Batas Cakupan</h4>
  <p>Cara tercepat mengukur resistansi AC kumparan di lab.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori Bab 5 dengan pengukuran nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur puncak ke lembah alih-alih dua puncak sefasa berurutan.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan $f_0$ dengan metode Lissajous</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Mengatur frekuensi generator hingga fasa masukan dan arus tepat $0^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari saat elips berubah menjadi garis lurus miring.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Ketika impedansi murni resistif di resonansi, beda fasa nol membuat tampilan $X$-$Y$ osiloskop tepat berupa garis lurus. Batas penerapan: Akurat mendeteksi $f_0$ bahkan pada rangkaian $Q$ rendah. Titik rawan: Menggunakan ground probe berbeda yang mengganggu loop. Rujukan bab: [S1] Ch. 7–8 &amp; Ch. 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika impedansi murni resistif di resonansi, beda fasa nol membuat tampilan $X$-$Y$ osiloskop tepat berupa garis lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\theta(f_0) = 0^\circ \iff \text{garis lurus di mode X-Y}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan menemukan $f_0$ dengan metode lissajous sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus utama, garis lurus tercapai tepat di sekitar $31,8$ Hz (bukan 20 Hz maupun 50 Hz). Latihan: Jelaskan bentuk kurva saat frekuensi jauh di atas $f_0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Akurat mendeteksi $f_0$ bahkan pada rangkaian $Q$ rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap pengukuran amplitudo puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ground probe berbeda yang mengganggu loop.</p>
  </details>

  <details>
  <summary><h3>D. Mengidentifikasi sumber galat eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Resistansi internal generator (50 $\Omega$), resistansi kawat L, dan kapasitansi parasitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan $R_{\text{gen}}=50\,\Omega$ ke dalam model $R_{\text{total}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Banyak perbedaan antara teori dan lab hilang begitu resistansi internal generator sinyal 50 $\Omega$ ditambahkan. Batas penerapan: Menjelaskan secara tuntas anomali umum praktikum elektro. Titik rawan: Menyalahkan rumus buku teks tanpa mengecek impedansi 50 $\Omega$ generator. Rujukan bab: [S1] Ch. 7–8 &amp; Ch. 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak perbedaan antara teori dan lab hilang begitu resistansi internal generator sinyal 50 $\Omega$ ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R_{\text{total}} = R + R_{\text{gen}} + R_L$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan mengidentifikasi sumber galat eksperimen sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada desain $R=10\,\Omega$, tambahan $R_{\text{gen}}=50\,\Omega$ membuat total menjadi $60\,\Omega$ dan langsung menjatuhkan $Q$ dari 10 menjadi hanya 1,67! Latihan: Solusi apa untuk mencegah pembebanan tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara tuntas anomali umum praktikum elektro.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci kejujuran analisis data laboratorium.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rumus buku teks tanpa mengecek impedansi 50 $\Omega$ generator.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan laporan praktikum RLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menyajikan tabel perbandingan teori vs ukur dalam persen galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel laporan praktikum berisi parameter, nilai teori, nilai ukur, dan galat (%).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pelaporan sistematis memudahkan penelusuran sumber deviasi pada setiap percobaan. Batas penerapan: Penutup blok eksperimen sebelum studi kasus terpadu. Titik rawan: Menghilangkan satuan atau mengabaikan angka penting. Rujukan bab: [S1] Ch. 7–8 &amp; Ch. 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan sistematis memudahkan penelusuran sumber deviasi pada setiap percobaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Galat}(\%) = \frac{|X_{\text{ukur}} - X_{\text{teori}}|}{X_{\text{teori}}} \times 100\%$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan ringkasan laporan praktikum rlc sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila teori $f_0=31,83$ Hz dan ukur $31,2$ Hz, galatnya $2,0\%$ — sangat baik untuk toleransi komponen 5%. Latihan: Susun baris tabel yang sama untuk $Q$ dan $BW$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup blok eksperimen sebelum studi kasus terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keterlacakan data ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan satuan atau mengabaikan angka penting.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu RLC Seri dan Resonansi</h2></summary>
<p><strong>Catatan:</strong> Rangkaian lengkap perhitungan transien, resonansi, $Q$-factor, daya, dan validasi Python.</p>

  <details>
  <summary><h3>A. Spesifikasi dan parameter kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Merekap komponen $R=100\,\Omega, L=0,5$ H, $C=50\,\mu$F, $V_s=10$ V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi satuan SI seluruh komponen sebelum berhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kasus terpadu menguji seluruh rumus Bab 1–17 pada satu sirkuit tunggal. Batas penerapan: Semua angka diverifikasi langsung oleh Python. Titik rawan: Salah menulis $50\,\mu$F menjadi $50\times 10^{-3}$ F. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus terpadu menguji seluruh rumus Bab 1–17 pada satu sirkuit tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R=100\,\Omega, \quad L=0,5\text{ H}, \quad C=50\,\mu\text{F}, \quad V_s=10\text{ V}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan spesifikasi dan parameter kasus sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terhitung dasar: $\alpha=100$ rad/s, $\omega_0=200$ rad/s, $f_0=31,83$ Hz, dan $\zeta=0,50$. Latihan: Verifikasi nilai $R_{\text{kritis}}=200\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua angka diverifikasi langsung oleh Python.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan bagi subbab 18.B–18.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis $50\,\mu$F menjadi $50\times 10^{-3}$ F.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan tiga rezim ($R=100, 200, 250\,\Omega$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menyajikan akar karakteristik dan bentuk respons untuk ketiga variasi $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati transisi <em>underdamped</em> $\to$ <em>critically damped</em> $\to$ <em>overdamped</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Hanya dengan mengubah resistor $R$, perilaku gelombang berubah drastis tanpa menyentuh $L$ maupun $C$. Batas penerapan: Menunjukkan kekuatan parameter kontrol tunggal $R$. Titik rawan: Mengira mengubah $R$ juga menggeser frekuensi alami $\omega_0$. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya dengan mengubah resistor $R$, perilaku gelombang berubah drastis tanpa menyentuh $L$ maupun $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $R=100: \zeta=0,5; \quad R=200: \zeta=1,0; \quad R=250: \zeta=1,25$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan perbandingan tiga rezim ($r=100, 200, 250\,\omega$) sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akar: $R=100 \to -100 \pm j173,2$; $R=200 \to -200$ (kembar); $R=250 \to -100, -400$. Latihan: Tentukan mana yang tercepat mencapai tunak tanpa <em>overshoot</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan kekuatan parameter kontrol tunggal $R$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti visual komprehensif Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengubah $R$ juga menggeser frekuensi alami $\omega_0$.</p>
  </details>

  <details>
  <summary><h3>C. Respons resonansi dan pita setengah daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menampilkan $\omega_1, \omega_0, \omega_2, BW, Q$ secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $R=100\,\Omega$ ($Q=1$) terhadap $R=10\,\Omega$ ($Q=10$).</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Penurunan $R$ sebesar 10 kali langsung menaikkan $Q$ 10 kali dan menyempitkan $BW$ 10 kali. Batas penerapan: Seluruh nilai diverifikasi eksak dengan <code>assert</code> Python. Titik rawan: Salah mengira $BW$ tidak berubah saat $R$ diubah. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan $R$ sebesar 10 kali langsung menaikkan $Q$ 10 kali dan menyempitkan $BW$ 10 kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $Q=1: BW=200\text{ rad/s}; \qquad Q=10: BW=20\text{ rad/s}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan respons resonansi dan pita setengah daya sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=100\,\Omega$: $\omega_1=123,61$, $\omega_0=200$, $\omega_2=323,61$ rad/s ($BW=200$ rad/s). Latihan: Cek ulang $\sqrt{\omega_1\omega_2}=200$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh nilai diverifikasi eksak dengan <code>assert</code> Python.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembuktian matematis Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira $BW$ tidak berubah saat $R$ diubah.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi daya dan rating komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menghitung daya resonansi dan tegangan puncak kapasitor untuk kedua pilihan $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan termal dan isolasi tegangan sebelum perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Kenaikan $Q$ meningkatkan selektivitas sekaligus menuntut komponen berating tegangan dan daya lebih tinggi. Batas penerapan: Menghubungkan desain matematis dengan keselamatan fisik. Titik rawan: Mengabaikan bahaya tegangan 100 V dari sumber hanya 10 V. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan $Q$ meningkatkan selektivitas sekaligus menuntut komponen berating tegangan dan daya lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $P(\omega_0) = \frac{V_m^2}{2R}, \qquad V_{C,\text{maks}} = Q V_m$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan evaluasi daya dan rating komponen sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $R=100\,\Omega$: $P=0,50$ W, $V_C=10$ V. Pada $R=10\,\Omega$: $P=5,00$ W, $V_C=100$ V! Latihan: Tentukan rating watt resistor aman untuk kedua kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan desain matematis dengan keselamatan fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan daftar periksa Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahaya tegangan 100 V dari sumber hanya 10 V.</p>
  </details>

  <details>
  <summary><h3>E. Adaptasi ke RLC paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membandingkan perilaku dual saat ketiga komponen yang sama disambung paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $\alpha_p, Q_p, BW_p$ dan impedansi puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Pada sambungan paralel, $R$ kecil justru memperlebar pita dan memperbesar redaman. Batas penerapan: Menutup perbandingan seri vs paralel dengan jernih. Titik rawan: Membawa intuisi $R$ kecil = $Q$ tinggi ke rangkaian paralel. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sambungan paralel, $R$ kecil justru memperlebar pita dan memperbesar redaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\alpha_p = \frac{1}{2RC}, \qquad BW_p = \frac{1}{RC}$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan adaptasi ke rlc paralel sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R=100\,\Omega$, $Q_p=1,0$ dan $BW_p=200$ rad/s; saat $R$ diturunkan ke $10\,\Omega$, $Q_p$ anjlok ke $0,1$ (sangat teredam!). Latihan: Nilai $R$ berapa yang memberi $Q_p=10$ paralel?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup perbandingan seri vs paralel dengan jernih.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hasil Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa intuisi $R$ kecil = $Q$ tinggi ke rangkaian paralel.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan dan daftar periksa akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus F: Menutup Buku 39 dengan kesiapan melangkah ke Buku 40 (termal dan kimia).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi satuan SI, syarat awal, rezim redaman, resonansi, dan rating daya rancangan akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Inti konsep: Daftar periksa akhir memastikan setiap solusi rangkaian listrik RLC bebas salah tanda, salah satuan, maupun salah asumsi. Batas penerapan: Penutup tuntas seluruh kajian sirkuit listrik orde satu dan dua. Titik rawan: Lupa melakukan cek dimensi satuan sebelum menyimpulkan hasil. Rujukan bab: [S1] Ch. 8 &amp; Ch. 14, [S2] Ch. 3.7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memastikan setiap solusi rangkaian listrik RLC bebas salah tanda, salah satuan, maupun salah asumsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan: $\text{Buku 39 tuntas} \implies \text{lanjut ke Buku 40 (Termal &amp; Reaksi Kimia)}.$. Prosedur kerja: (1) identifikasi nilai R, L, C serta syarat awal dalam satuan SI; (2) substitusi parameter ke persamaan ringkasan dan daftar periksa akhir sesuai rezim rangkaian; (3) periksa konsistensi tanda, satuan akhir, dan kewajaran fisis hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh contoh utama diverifikasi otomatis Python: $\omega_0=200$ rad/s, $f_0=31,83$ Hz, $R_{\text{kritis}}=200\,\Omega$, $BW=200$ rad/s ($Q=1$), dan $P_{\text{res}}=0,50$ W. Latihan: Simpan lembar rumus dualitas seri-paralel untuk referensi cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup tuntas seluruh kajian sirkuit listrik orde satu dan dua.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar transisi ke Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan cek dimensi satuan sebelum menyimpulkan hasil.</p>
  </details>

</details>
