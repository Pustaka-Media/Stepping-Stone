<h1>Eksperimen Terkendali: DOE dan Analisis Varians</h1>

<h2>Daftar Bab Buku 56</h2>
<p><strong>Catatan:</strong> Blueprint Buku 56 pada rumpun Pengendalian Mutu dan Six Sigma (Cabang Teknik Produksi dan Manufaktur, Bidang 02 Teknik Mesin). Mencakup perancangan eksperimen terkendali penuh dan fraksional, analisis varians (ANOVA) satu dan dua arah, pemblokan, pemodelan regresi empiris, metodologi permukaan respons (RSM), desain parameter kokoh Taguchi, serta studi kasus terpadu pembubutan CNC poros baja karbon AISI 4140. Batas tegas dijaga terhadap Buku 52 (TQM/ISO 9001), Buku 53 (Kapabilitas Distribusi), Buku 54 (Peta Kendali SPC), Buku 55 (DMAIC Six Sigma), dan Buku 57 (Biaya Mutu dan Fungsi Rugi Rupiah).</p>
<ol>
<li>Bab 1: Mengapa Eksperimen Terkendali Mengalahkan Coba-Coba (OFAT) (5 subbab)</li>
<li>Bab 2: Terminologi, Variabel, dan Prinsip Dasar DOE (ISO 3534-3) (5 subbab)</li>
<li>Bab 3: Perencanaan Eksperimen dan Strategi Pengambilan Data di Lantai Produksi (5 subbab)</li>
<li>Bab 4: Eksperimen Perbandingan Sederhana dan Ukuran Sampel (5 subbab)</li>
<li>Bab 5: Analisis Varians Satu Arah (One-Way ANOVA) (6 subbab)</li>
<li>Bab 6: Diagnostik Residu dan Uji Perbandingan Ganda (Tukey HSD) (5 subbab)</li>
<li>Bab 7: Rancangan Blok Acak Lengkap (RCBD) dan Bujur Sangkar Latin (5 subbab)</li>
<li>Bab 8: Desain Faktorial Umum dan Konsep Interaksi Dua Faktor (5 subbab)</li>
<li>Bab 9: Analisis Varians Dua Arah dengan Replikasi (5 subbab)</li>
<li>Bab 10: Desain Faktorial Penuh Dua Level (2^k) (6 subbab)</li>
<li>Bab 11: Estimasi Efek, Plot Normal, dan Pemisahan Sinyal pada 2^k (5 subbab)</li>
<li>Bab 12: Penambahan Titik Pusat dan Pengecekan Kelengkungan (5 subbab)</li>
<li>Bab 13: Desain Faktorial Fraksional (2^{k-p}), Aliasing, dan Resolusi (5 subbab)</li>
<li>Bab 14: Desain Penapisan Plackett-Burman dan Strategi Foldover (5 subbab)</li>
<li>Bab 15: Pemodelan Regresi Empiris dari Data Eksperimen (5 subbab)</li>
<li>Bab 16: Metodologi Permukaan Respons (RSM): CCD dan Box-Behnken (6 subbab)</li>
<li>Bab 17: Desain Parameter Kokoh (Taguchi) dan Desain Bersarang/Split-Plot (5 subbab)</li>
<li>Bab 18: Sintesis Studi Kasus Terpadu: Optimasi Kekasaran Permukaan Pembubutan CNC AISI 4140 (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Mengapa Eksperimen Terkendali Mengalahkan Coba-Coba (OFAT)</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membandingkan strategi One-Factor-at-a-Time (OFAT) dengan Design of Experiments (DOE) pada rekayasa proses manufaktur, menetapkan alasan ekonomi dan statistik pemilihan DOE, serta memetakan batas terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Anatomi Kegagalan Pendekatan OFAT pada Proses Multi-Faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara geometris dan numerik mengapa mengubah satu faktor satu per satu melewatkan optimum nyata ketika interaksi hadir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelemahan utama strategi OFAT dibanding desain faktorial dalam memetakan permukaan respons dua dimensi dan mengidentifikasi optimum proses.</p>
  <h4>Poin bahasan</h4><p>Definisi OFAT; jebakan optimum lokal ketika faktor berinteraksi; pemborosan jumlah percobaan untuk presisi efek yang sama; perbandingan jumlah run terhadap desain $2^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k$ adalah jumlah faktor terkendali; $n_{OFAT}$ adalah jumlah percobaan strategi satu faktor per waktu; $\hat{E}$ adalah estimasi efek faktor; interaksi $AB$ terjadi ketika efek $A$ bergantung pada level $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=2$ faktor dua level dengan presisi varians rata-rata $\sigma^2/2$: desain faktorial $2^2$ butuh $N=4$ run (2 run di level rendah dan 2 di level tinggi per faktor). Strategi OFAT setara butuh 6 run (2 pada baseline, 2 saat $A$ diubah, 2 saat $B$ diubah) dan tetap tidak mampu mengestimasi interaksi $AB$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan CNC poros AISI 4140, operator menguji kecepatan potong $v_c$ (120 vs 180 m/min) pada gerak makan $f=0{,}10$ mm/rev lalu mengunci $v_c=180$ m/min untuk menguji $f$ (0,10 vs 0,20 mm/rev). Kekasaran aktual $R_a$ pada kombinasi (120; 0,10)=1,8 $\mu$m, (180; 0,10)=1,5 $\mu$m, (180; 0,20)=2,4 $\mu$m, sedangkan kombinasi tak teruji (120; 0,20)=2,9 $\mu$m. Latihan: hitung estimasi efek $v_c$ hanya pada $f=0{,}10$ dibanding efek rata-rata faktorial. Jawaban: OFAT memberi $-0{,}3$ $\mu$m, sedangkan efek utama faktorial adalah $[(1{,}5+2{,}4)-(1{,}8+2{,}9)]/2=-0{,}4$ $\mu$m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tabel ANOVA atau rancangan fraksional. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konseptual bagi Bab 2 (terminologi DOE) dan Bab 10 (desain faktorial $2^k$).</p>
  <h4>Kesalahan umum</h4><p>Menganggap OFAT selalu lebih hemat percobaan pada setiap kondisi tanpa menghitung ulang jumlah replikasi untuk presisi yang setara.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Ekonomi dan Teknis Pemilihan DOE di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ambang keputusan kapan DOE formal wajib dipakai dan kapan observasi historis atau perbaikan kaizen sederhana sudah memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelayakan proyek DOE berdasarkan biaya per run, risiko gangguan jadwal mesin, dan keberadaan ketidakpastian interaksi antar-parameter.</p>
  <h4>Poin bahasan</h4><p>Biaya eksperimen (material, jam mesin, metrologi); syarat kendali aktif atas faktor; matriks keputusan observasi historis vs OFAT vs DOE; pemilahan fase penapisan dan optimasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{run}$ adalah biaya total satu percobaan (bahan + upah + depresiasi mesin + inspeksi); $B_{max}$ adalah anggaran eksperimen; $\Delta Y_{min}$ adalah perubahan respons minimum yang bernilai ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran maksimum run yang layak adalah $N_{max} = \lfloor B_{max} / C_{run} \rfloor$. Jika $N_{max}$ kurang dari $2^k$, pilih desain fraksional $2^{k-p}$ atau penapisan Plackett-Burman. Jika faktor dapat dikendalikan dan interaksi dicurigai bernilai lebih dari $\Delta Y_{min}$, DOE lebih unggul dari analisis regresi data historis.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pengujian pembubutan AISI 4140 memakan biaya Rp185.000 ($C_{run}$). Anggaran lini sebesar Rp4.000.000 memberi $N_{max} = \lfloor 4.000.000 / 185.000 \rfloor = 21$ run. Untuk $k=4$ faktor, faktorial penuh $2^4=16$ run ditambah 3 titik pusat ($N=19$) masih layak dalam anggaran. Latihan: jika biaya naik menjadi Rp320.000/run, hitung $N_{max}$ dan pilih desain. Jawaban: $N_{max}=12$ run; gunakan fraksional $2^{4-1}=8$ run ditambah 3 titik pusat ($N=11$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghitungan Biaya Mutu (COQ/PAF) jangka panjang yang menjadi bahasan Buku 57. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menggunakan input biaya eksperimen untuk perencanaan sumber daya di Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Kausalitas Aktif versus Korelasi Data Historis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bukti sebab-akibat dari intervensi teracak dengan korelasi semu dari log produksi masa lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa analisis korelasi atau regresi pada data historis pabrik tidak dapat menggantikan eksperimen teracak ketika faktor saling berkorelasi.</p>
  <h4>Poin bahasan</h4><p>Variabel perancu (*lurking variable*); kolinearitas alami pada operasi pabrik; peran manipulasi aktif dan pengacakan dalam mengisolasi hubungan kausal; bahaya bias seleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolinearitas terjadi ketika dua input proses $x_1$ dan $x_2$ bergerak bersamaan pada log historis (misalnya $|r(x_1,x_2)|$ tinggi); perancu $Z$ adalah variabel tak terukur yang memengaruhi $X$ maupun $Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah desain dapat memisahkan efek utama melalui matriks korelasi kolom desain $X^T X$: pada DOE ortogonal dua level, $X^T X = N I$, sehingga korelasi antar-kolom tepat 0, sementara data historis umumnya memiliki elemen luar-diagonal besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Di log produksi, laju produksi naik saat keausan pahat tinggi bukan karena pahat aus memperbaiki hasil, melainkan karena keduanya meningkat pada shift siang yang mengejar target. Pada data historis 60 lot, korelasi $v_c$ dan $f$ mencapai $r=0{,}82$, sedangkan pada desain $2^2$ nilainya $r=0{,}00$. Latihan: jelaskan mengapa mengestimasi $\beta_1$ pada $r=0{,}82$ menghasilkan simpangan baku lebih besar. Jawaban: faktor inflasi varians $VIF = 1/(1-0{,}82^2) \approx 3{,}05$, sehingga varians koefisien membengkak tiga kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode inferensi kausal observasional lanjut seperti *instrumental variables* atau *propensity score*. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar mengapa ortogonalitas dan pengacakan diwajibkan pada Bab 2 dan Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Siklus Eksperimen Berurutan (Sequential Experimentation)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aturan praktis 25% anggaran untuk eksperimen awal agar tim dapat belajar dan menyesuaikan ruang faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tahapan eksperimen berurutan dari penapisan, karakterisasi interaksi, hingga optimasi tanpa menghabiskan seluruh anggaran pada satu kali uji.</p>
  <h4>Poin bahasan</h4><p>Prinsip iterasi dalam DOE; alokasi anggaran 25% awal (strategi Montgomery); transisi dari *screening* ke *characterization* ke *optimization*; dokumentasi keputusan antar-gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase *screening* menapis $k$ besar (misal 5-10 faktor) menjadi 2-4 faktor vital; fase *characterization* mengukur efek utama dan interaksi; fase *optimization* memetakan kelengkungan dan titik optimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan alokasi: anggaran gelombang 1 berkisar $0{,}20 B_{max}$ hingga $0{,}25 B_{max}$. Sisakan minimal 50% untuk konfirmasi, *foldover*, atau penambahan titik aksial CCD apabila terdeteksi kelengkungan atau *aliasing*.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan anggaran 32 run total untuk mengoptimasi kekasaran $R_a$, tim tidak langsung menjalankan $2^5=32$ run sekali jadi. Gelombang 1 memakai $2^{5-2}_{III}=8$ run (25%) untuk menapis faktor dominan; gelombang 2 menambah 8 run *foldover* atau $2^3=8$ run karakterisasi; gelombang 3 memakai 10 run titik pusat dan aksial; sisa 6 run untuk uji konfirmasi. Latihan: berapa run yang tersisa untuk konfirmasi jika gelombang 1 memakai 8 run dan gelombang 2 memakai 12 run dari total 32 run? Jawaban: $32 - 8 - 12 = 12$ run.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci *foldover* berada di Bab 14 dan RSM/CCD berada di Bab 16. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perencanaan awal (Bab 3) dengan strategi desain lanjutan (Bab 13-16).</p>
  </details>
  <details>
  <summary><h3>E. Posisi DOE dalam Peta Kendali Mutu dan Hubungan Antar-Buku</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara Buku 56 (DOE dan ANOVA) dengan Buku 52 (TQM), 53 (Kapabilitas), 54 (SPC), 55 (DMAIC), dan 57 (Biaya Mutu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kedudukan DOE dalam ekosistem pengendalian mutu manufaktur agar tim memilih buku rujukan dan metode statistik yang tepat.</p>
  <h4>Poin bahasan</h4><p>Peran DOE pada fase *Improve* DMAIC; integrasi dengan SPC sebagai sistem pemantauan pasca-optimasi; hubungan dengan kapabilitas proses ($C_p/C_{pk}$) sebagai target; batas cakupan Buku 56.</p>
  <h4>Definisi &amp; notasi</h4><p>SPC (Buku 54) memantau proses pasif untuk mendeteksi penyebab khusus; DOE (Buku 56) mengintervensi faktor penyebab umum secara aktif guna menggeser rata-rata atau menurunkan varians.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur rekayasa mutu terpadu: (1) pastikan sistem ukur layak lewat Gage R&R (Buku 55), (2) stabilkan proses lewat SPC (Buku 54), (3) lakukan DOE untuk memperkecil varians $\sigma$ dan menargetkan $\mu$ (Buku 56), lalu (4) verifikasi kenaikan $C_{pk}$ (Buku 53) dan penurunan COPQ (Buku 57).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini bubut memiliki $C_{pk}=0{,}85$ meski peta $\bar{X}-R$ terkendali stabil. Menambah peta kendali tidak akan memperbaiki $C_{pk}$ karena sumber cacat adalah penyebab umum. Tim menjalankan DOE pada $v_c, f, a_p$ untuk menggeser rata-rata $R_a$ dari 1,9 $\mu$m ke 1,2 $\mu$m dan menekan simpangan baku. Latihan: sebutkan dua buku tetangga jika tim ingin menguji ulang alat ukur profilometer sebelum DOE dan menghitung penghematan scrap sesudah DOE. Jawaban: Buku 55 (Gage R&R) dan Buku 57 (COQ/COPQ).</p>
  <h4>Batas Cakupan</h4><p>Buku 56 tidak mengulang teori dasar ISO 9001, perhitungan $C_{pk}$, maupun peta kendali $\bar{X}-R$. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengarahkan pembaca ke fondasi terminologi di Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Terminologi, Variabel, dan Prinsip Dasar DOE (ISO 3534-3)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan kosakata eksperimen sesuai ISO 3534-3:2013 serta mengoperasionalkan tiga pilar Fisher: pengacakan, replikasi, dan pemblokan.</p>
  <details>
  <summary><h3>A. Variabel Respons, Faktor Terkendali, dan Faktor Pengganggu</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan seluruh variabel dalam ruang eksperimen pembubutan CNC agar model statistik lengkap dan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan variabel respons ($Y$), faktor terkendali, faktor pengganggu (*noise*), dan kovariat sesuai standar ISO 3534-3.</p>
  <h4>Poin bahasan</h4><p>Definisi respons kontinu vs atribut; faktor kuantitatif vs kualitatif; faktor pengganggu terukur vs tak terukur; pemisahan *setting* produksi dan parameter eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan ISO 3534-3: respons $Y$ adalah keluaran yang dimodelkan; faktor adalah variabel prediktor yang sengaja divariasikan; level adalah nilai atau kategori spesifik yang ditetapkan untuk suatu faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasi model umum: $Y = f(x_1, x_2, \ldots, x_k; z_1, \ldots, z_m) + \varepsilon$, dengan $x_i$ faktor terkendali, $z_j$ faktor pengganggu (*noise*), dan $\varepsilon$ galat acak eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan AISI 4140: respons utama $Y_1 = R_a$ ($\mu$m) dan respons sekunder $Y_2 = MRR$ (cm$^3$/min). Faktor terkendali: kecepatan potong $v_c$, gerak makan $f$, kedalaman potong $a_p$, dan geometri sisipan (kualitatif). Faktor pengganggu: suhu cairan pendingin dan kekerasan antar-batch baja. Latihan: klasifikasikan kelembapan ruang bengkel dan sudut potong pahat. Jawaban: kelembapan adalah faktor pengganggu; sudut potong pahat adalah faktor terkendali (jika dapat dipilih).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan respons multivariat simultan (MANOVA) atau regresi logistik biner. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan penamaan variabel pada seluruh desain Bab 3 hingga Bab 18.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Prinsip Fisher: Pengacakan (Randomization)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghilangkan bias urutan waktu dan keausan mesin menggunakan pengacakan penuh dan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan percobaan acak dan menjelaskan dampaknya terhadap independensi galat $\varepsilon_{ij}$.</p>
  <h4>Poin bahasan</h4><p>Bias tren waktu (*drift*) seperti pemanasan spindel dan keausan pahat; perbedaan *standard order* dan *run order*; cara membangkitkan permutasi acak; validitas asumsi independensi ANOVA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengacakan (*randomization*) adalah alokasi perlakuan dan urutan eksekusi percobaan secara acak sehingga galat observasi $\varepsilon$ bersifat independen dan terdistribusi identik (*i.i.d.*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $N$ run eksperimen, gunakan generator bilangan acak seragam $U_r \sim \text{Uniform}(0,1)$ lalu urutkan baris berdasarkan nilai $U_r$ terkecil hingga terbesar guna memperoleh *run order* yang berbeda dari *standard order*.</p>
  <h4>Contoh &amp; latihan</h4><p>Delapan run faktorial $2^3$ dalam *standard order* menempatkan seluruh level tinggi $v_c$ di paruh akhir. Jika spindel memanas seiring waktu, efek $v_c$ akan tercampur dengan suhu spindel. Dengan pengacakan, urutan eksekusi menjadi misalnya: 5, 2, 8, 1, 7, 3, 6, 4. Latihan: jika ada faktor yang sulit diubah seperti penggantian pahat, sebutkan risikonya jika dipaksa diacak penuh. Jawaban: biaya waktu setup membengkak dan berisiko kesalahan operator; solusinya adalah *split-plot* (Bab 17).</p>
  <h4>Batas Cakupan</h4><p>Pengacakan terbatas pada *split-plot* dibahas mendalam di Bab 17. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Prasyarat validitas asumsi independensi pada ANOVA satu arah (Bab 5) dan dua arah (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menulis urutan standar ke lembar kerja operator sehingga seluruh level rendah dikerjakan pagi hari dan seluruh level tinggi sore hari.</p>
  </details>
  <details>
  <summary><h3>C. Replikasi Sejati versus Pengukuran Berulang (Repeatability)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas dua konsep yang paling sering tertukar di lantai produksi dan merusak estimasi galat murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang replikasi sejati yang mengestimasi galat murni proses alih-alih sekadar mengulang pembacaan alat ukur pada benda kerja yang sama.</p>
  <h4>Poin bahasan</h4><p>Definisi replikasi sejati (*true replication*); definisi *subsampling* / pengukuran berulang (*pseudo-replication*); dampak pada derajat bebas galat; perhitungan varians rata-rata sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Replikasi sejati adalah pengulangan independen seluruh pengaturan faktor dari awal setup mesin; *pseudo-replication* adalah mengukur dua kali bagian benda kerja yang sama tanpa setup ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika replikasi sejati dilakukan sebanyak $n$ kali per kombinasi perlakuan dengan $a$ perlakuan, maka $df_E = a(n-1)$ dan $SE(\bar{y}_i) = \sigma/\sqrt{n}$. Pengukuran berulang hanya menekan varians ukur $\sigma^2_{gage}$, bukan varians proses $\sigma^2_{process}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu poros hasil bubut, teknisi mengukur $R_a$ di tiga titik sepanjang poros lalu memasukkannya sebagai $n=3$ replikasi di perangkat lunak ANOVA. Hal ini menghasilkan $MS_E$ yang terlalu kecil dan memicu positif palsu (*false positive*). Replikasi sejati menuntut pembubutan 3 poros terpisah pada setelan tersebut. Latihan: jika satu desain $2^2$ diulang $n=2$ kali penuh secara independen, hitung $df_E$. Jawaban: $df_E = 4(2-1) = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang prosedur kalibrasi atau Gage R&R dari Buku 55. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menentukan keabsahan nilai $MS_E$ dan uji-$F$ di Bab 5, 9, dan 11.</p>
  </details>
  <details>
  <summary><h3>D. Pemblokan (Blocking) untuk Faktor Pengganggu Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi variasi antar-batch material, operator, atau shift agar tidak memperbesar galat eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan prinsip pemblokan untuk memisahkan variasi pengganggu yang diketahui namun bukan objek optimasi utama.</p>
  <h4>Poin bahasan</h4><p>Kapan memblokir vs mengacak; definisi blok homogen; pemisahan $SS_{Block}$ dari $SS_E$; pengorbanan derajat bebas galat ketika blok ditambahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok adalah sekumpulan unit eksperimen yang lebih homogen di dalamnya dibanding antar-blok; pemblokan menempatkan seluruh perlakuan dalam kondisi yang setara di dalam setiap blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas dekomposisi jumlah kuadrat dengan blok: $SS_T = SS_{Treatment} + SS_{Block} + SS_E$. Jika varians antar-blok besar, $MS_E$ turun tajam sehingga statistik $F = MS_{Treatment}/MS_E$ menjadi lebih peka.</p>
  <h4>Contoh &amp; latihan</h4><p>Tersedia 12 poros baja dari 3 lot bahan baku berbeda (Lot 1, 2, 3) untuk menguji 4 jenis cairan pendingin. Alih-alih mengacak tanpa batas, setiap lot dijadikan 1 blok berisi 4 poros (masing-masing menerima 1 jenis pendingin). Latihan: hitung derajat bebas blok dan galat untuk $a=4$ perlakuan dan $b=3$ blok. Jawaban: $df_{Block}=b-1=2$ dan $df_E=(a-1)(b-1)=6$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan model matematis RCBD dan bujur sangkar Latin dilakukan di Bab 7. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Dasar bagi Bab 7 (RCBD) dan pemblokan desain faktorial $2^k$.</p>
  </details>
  <details>
  <summary><h3>E. Pengkodean Level Faktor (Coded vs Uncoded Units)</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan satuan faktor fisik ke skala tanpa dimensi $[-1, +1]$ agar koefisien regresi dapat dibandingkan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah level faktor fisik (satuan teknik) menjadi variabel terkode dan sebaliknya untuk mempermudah matriks ortogonal dan interpretasi.</p>
  <h4>Poin bahasan</h4><p>Alasan pengkodean; rumus transformasi linear $[-1, +1]$; interpretasi titik tengah 0; konversi balik koefisien ke satuan asli mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel terkode $x_i$ bernilai $-1$ untuk level rendah ($X_{low}$), $+1$ untuk level tinggi ($X_{high}$), dan $0$ untuk titik pusat ($X_0 = (X_{low}+X_{high})/2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi pengkodean: $x_i = \frac{X_i - (X_{high}+X_{low})/2}{(X_{high}-X_{low})/2}$. Konversi balik: $X_i = X_0 + x_i \cdot \Delta X$, dengan $\Delta X = (X_{high}-X_{low})/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kecepatan potong $v_c$ diuji pada $X_{low}=120$ m/min dan $X_{high}=180$ m/min. Maka $X_0=150$ m/min dan $\Delta X=30$ m/min. Pada $X=165$ m/min, nilai terkode adalah $x=(165-150)/30=+0{,}5$. Latihan: hitung nilai fisik $X$ untuk titik aksial CCD $x=-1{,}414$ pada faktor gerak makan dengan $X_{low}=0{,}10$ dan $X_{high}=0{,}20$ mm/rev. Jawaban: $X_0=0{,}15$, $\Delta X=0{,}05$, sehingga $X = 0{,}15 - 1{,}414(0{,}05) = 0{,}0793$ mm/rev.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi non-linear respons seperti Box-Cox (dibahas di Bab 6 dan Buku 53). Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Dipakai secara konsisten di Bab 10 hingga Bab 16 untuk membangun matriks desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perencanaan Eksperimen dan Strategi Pengambilan Data di Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan tujuh langkah perencanaan Montgomery ke dalam lembar kerja teknis siap pakai di lantai produksi beserta mitigasi risiko keselamatan.</p>
  <details>
  <summary><h3>A. Perumusan Masalah dan Tujuan Eksperimen yang Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah eksperimen tanpa arah dengan merumuskan metrik respons, target kuantitatif, dan hipotesis rekayasa yang dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pernyataan masalah dan sasaran eksperimen yang spesifik sebelum memilih matriks desain.</p>
  <h4>Poin bahasan</h4><p>Pernyataan masalah operasional; pemilihan respons primer vs kendala (*constraint*); penetapan target penurunan rata-rata atau varians; daftar pemangku kepentingan proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons primer adalah metrik utama yang dioptimasi (misalnya $R_a$); respons kendala adalah metrik yang harus tetap berada di batas aman (misalnya keausan tepi pahat $VB$ kurang dari 0,3 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format sasaran terukur: $\min R_a$ dengan syarat $MRR$ minimal 30 cm$^3$/min dan $VB$ kurang dari 0,3 mm pada material AISI 4140 dalam jendela operasi mesin bubut CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim semula hanya menulis 'memperbaiki hasil bubut'. Setelah dirumuskan ulang, sasaran menjadi: menurunkan rata-rata $R_a$ dari 1,90 $\mu$m menjadi kurang dari 1,25 $\mu$m tanpa menurunkan $MRR$ di bawah 30 cm$^3$/min. Latihan: identifikasi satu respons kendala lain yang relevan untuk keselamatan operator bubut. Jawaban: temperatur serpihan atau gaya potong radial maksimum agar benda kerja tidak terlempar dari cekam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan proyek lintas pabrik (dijelaskan dalam Buku 55 pada fase *Define*). Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk penentuan ruang faktor pada Bab 3B.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Faktor, Jendela Level, dan Batas Keselamatan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rentang level yang cukup lebar untuk menghasilkan sinyal tetapi tetap aman bagi mesin, pahat, dan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang level rendah dan tinggi yang seimbang antara kepekaan sinyal statistik dan keamanan operasi pemesinan.</p>
  <h4>Poin bahasan</h4><p>Jendela terlalu sempit vs terlalu lebar; batas spesifikasi pabrikan pahat (misalnya katalog sisipan karbida); pencegahan kondisi *chatter* atau panas berlebih; uji kelayakan awal (*dry run*).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal-ke-bising desain bergantung pada jarak antar-level $2\Delta X$; jendela operasi aman (*feasible operating region*) adalah domain fisik di mana mesin dan pahat tidak rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendeteksi gradien $\beta_1$ dengan lebih baik, lebarkan $\Delta X$ hingga batas aman pabrikan dengan mempertimbangkan bahwa $Var(\hat{\beta}_1) = \sigma^2 / \sum (X_i - \bar{X})^2$ menurun seiring kuadrat pelebaran rentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrikan sisipan karbida menyarankan $v_c$ antara 110 dan 210 m/min untuk AISI 4140. Menguji 145 vs 155 m/min terlalu sempit sehingga perbedaan $R_a$ tertutup galat ukur. Menguji 120 vs 180 m/min memberi rentang sinyal kuat sambil menyisakan margin aman bagi titik aksial CCD. Latihan: hitung posisi titik aksial ($\alpha=1{,}414$) jika $v_c$ dipilih 120 dan 180 m/min, dan cek apakah masih di dalam rentang 110-210 m/min. Jawaban: $150 \pm 42{,}4 = [107{,}6;\; 192{,}4]$ m/min; batas bawah sedikit di luar 110 sehingga rentang faktorial sebaiknya dipersempit menjadi 125-175 m/min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika getaran *chatter* secara analitis. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menentukan skala pengkodean pada Bab 2E dan keamanan titik bintang CCD pada Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Sistem Pengukuran Sebelum Eksperimen Dimulai</h3></summary>
  <p><strong>Catatan:</strong> Memastikan varians alat ukur tidak menenggelamkan sinyal perlakuan selama eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kesiapan alat ukur (resolusi dan pengulangan) agar daya deteksi DOE tetap terjaga.</p>
  <h4>Poin bahasan</h4><p>Rasio resolusi alat ukur terhadap $\Delta Y_{min}$; pengaruh $\sigma^2_{gage}$ terhadap $\sigma^2_{total}$ di ANOVA; cek kalibrasi harian sebelum pengukuran sampel eksperimen; dokumentasi prosedur baku ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma^2_{total} = \sigma^2_{process} + \sigma^2_{gage}$; jika porsi varians alat ukur besar, statistik $F$ tertekan dan membutuhkan replikasi lebih banyak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis resolusi: daya baca alat ukur sebaiknya kurang dari atau sama dengan $\Delta Y_{min}/10$. Contoh: untuk mendeteksi perubahan $R_a$ sebesar 0,20 $\mu$m, profilometer harus beresolusi minimal 0,02 $\mu$m (atau 0,01 $\mu$m).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menjalankan 16 run bubut, operator memeriksa kalibrasi profilometer pada blok referensi $R_a=1{,}60\,\mu$m dengan hasil 1,61 dan 1,59 $\mu$m. Jika alat ukur memiliki resolusi kasar 0,1 $\mu$m, banyak hasil run akan membulat sama. Latihan: bila $\sigma_{process}=0{,}08\,\mu$m dan $\sigma_{gage}=0{,}06\,\mu$m, hitung $\sigma_{total}$. Jawaban: $\sqrt{0{,}08^2+0{,}06^2}=0{,}10\,\mu$m (naik 25%).</p>
  <h4>Batas Cakupan</h4><p>Prosedur lengkap studi Gage R&R bersilang dan bersarang merujuk pada Buku 55. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas data respons sebelum dijalankan ke ANOVA (Bab 5).</p>
  </details>
  <details>
  <summary><h3>D. Lembar Eksekusi (Run Sheet) dan Pengendalian Data Hilang</h3></summary>
  <p><strong>Catatan:</strong> Merancang dokumen kerja operator yang meminimalkan kesalahan setelan level dan mencatat anomali waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun *run sheet* operasional lengkap dengan kolom urutan standar, urutan acak, konfirmasi setelan aktual, dan catatan anomali.</p>
  <h4>Poin bahasan</h4><p>Struktur *run sheet* siap cetak; kolom *target setting* vs *actual setting*; pencatatan *time stamp* dan kondisi sekitar; prosedur menghadapi data hilang (*missing value*) atau run gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>*Run sheet* adalah instrumen kendali eksekusi eksperimen yang memetakan kombinasi faktor terkode ke nilai mesin dalam urutan acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kualitas eksekusi dipantau melalui deviasi setelan: $|X_{actual} - X_{target}| / \Delta X$ harus kurang dari 0,05 (5% dari setengah rentang) agar desain tetap mendekati ortogonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat run ke-7 ($v_c=180$, $f=0{,}20$), listrik turun sejenak sehingga pahat berhenti di tengah poros. Operator menandai run sebagai *invalid* beserta jam dan foto serpihan, lalu menjadwalkan ulang run pengganti pada akhir blok yang sama tanpa mengarang angka. Latihan: sebutkan 3 kolom wajib tambahan pada *run sheet* selain nilai faktor dan respons. Jawaban: *Run Order*, ID lot material/pahat, dan catatan anomali/suhu aktual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma imputasi ganda untuk data hilang kompleks. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara perencanaan Bab 3 dan pengolahan data pada Bab 5-15.</p>
  </details>
  <details>
  <summary><h3>E. Uji Coba Awal (Pilot Run) dan Konfirmasi Hasil</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya *pilot run* sebelum produksi penuh eksperimen dan *confirmation run* setelah model optimal ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji rintisan (*pilot run*) untuk menguji prosedur dan merancang uji konfirmasi independen untuk memvalidasi prediksi model DOE.</p>
  <h4>Poin bahasan</h4><p>Tujuan *pilot run* (2-4 run ekstrem); verifikasi waktu siklus dan keamanan; perhitungan interval prediksi (*prediction interval*) untuk *confirmation run*; kriteria lulus validasi.</p>
  <h4>Definisi &amp; notasi</h4><p>*Confirmation run* adalah eksekusi independen tambahan pada setelan optimum yang direkomendasikan model guna menguji kesesuaian nilai aktual dengan prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model tervalidasi jika rata-rata $m$ run konfirmasi $\bar{y}_{conf}$ berada di dalam interval prediksi $95\%$: $\hat{y}_0 \pm t_{0{,}025, df_E}\, s \sqrt{\frac{1}{m} + x_0^T (X^T X)^{-1} x_0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Model memprediksi $\hat{y}_0 = 1{,}12\,\mu$m pada setelan optimum dengan interval prediksi 95% untuk $m=3$ run sebesar $[0{,}98;\; 1{,}26]\,\mu$m. Hasil 3 poros konfirmasi adalah 1,10; 1,16; dan 1,13 $\mu$m (rata-rata 1,13 $\mu$m), sehingga model dinyatakan tervalidasi. Latihan: apa tindakan jika rata-rata konfirmasi justru 1,45 $\mu$m? Jawaban: periksa adanya faktor pengganggu baru, keausan pahat, atau kelengkungan model yang terabaikan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci matriks $(X^T X)^{-1}$ berada di Bab 15. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Menutup siklus perencanaan dan kembali diuji pada studi kasus Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Eksperimen Perbandingan Sederhana dan Ukuran Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perbandingan dua perlakuan (bebas dan berpasangan) serta kalkulasi daya uji (*power*) dan ukuran sampel minimum sebelum melangkah ke tiga level atau lebih.</p>
  <details>
  <summary><h3>A. Uji-t Dua Sampel Independen untuk Dua Perlakuan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji-$t$ dua sampel gabungan dan Welch untuk membandingkan dua jenis pahat atau cairan pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik uji-$t$ dua sampel dan interval kepercayaan selisih rata-rata dua perlakuan dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Hipotesis $H_0: \mu_1 = \mu_2$; varians gabungan (*pooled*) vs Welch; derajat bebas Satterthwaite; interpretasi interval kepercayaan selisih rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_1, n_2$ adalah ukuran sampel; $\bar{y}_1, \bar{y}_2$ rata-rata sampel; $s_1^2, s_2^2$ varians sampel; $s_p^2$ varians gabungan jika asumsi homoskedastisitas terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk varians diasumsikan sama: $s_p^2 = \frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}$ dan $t_0 = \frac{\bar{y}_1-\bar{y}_2}{s_p\sqrt{1/n_1+1/n_2}}$ dengan $df = n_1+n_2-2$. Bila varians berbeda jauh, gunakan uji-$t$ Welch $t_0 = \frac{\bar{y}_1-\bar{y}_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua jenis sisipan karbida ($n_1=n_2=6$) menghasilkan $R_a$ rata-rata $\bar{y}_1=1{,}52\,\mu$m ($s_1=0{,}10$) dan $\bar{y}_2=1{,}34\,\mu$m ($s_2=0{,}12$). Diperoleh $s_p^2=(5\cdot 0{,}01+5\cdot 0{,}0144)/10=0{,}0122$, $s_p=0{,}1105$, dan $t_0=(1{,}52-1{,}34)/(0{,}1105\sqrt{2/6})=2{,}82$. Nilai kritis $t_{0{,}025,10}=2{,}228$, sehingga $H_0$ ditolak. Latihan: hitung interval kepercayaan 95% bagi $\mu_1-\mu_2$. Jawaban: $0{,}18 \pm 2{,}228(0{,}1105)(0{,}5774) = [0{,}038;\; 0{,}322]\,\mu$m.</p>
  <h4>Batas Cakupan</h4><p>Uji-$t$ tidak diperluas menjadi uji berulang untuk tiga perlakuan atau lebih; gunakan ANOVA di Bab 5. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus khusus $a=2$ sebelum perluasan ke $a \ge 3$ di Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Eksperimen Perbandingan Berpasangan (Paired Comparison)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemblokan alami pada pasangan unit serupa untuk mempertajam kepekaan perbandingan dua perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan desain dua sampel independen dengan desain berpasangan dan menghitung statistik uji-$t$ selisih.</p>
  <h4>Poin bahasan</h4><p>Konsep pasangan identik (misal dua bagian dari poros yang sama); eliminasi varians antar-unit; perhitungan rata-rata selisih $\bar{d}$ dan simpangan baku $s_d$; perbandingan derajat bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_j = y_{1j} - y_{2j}$ adalah selisih respons pada pasangan ke-$j$ ($j=1,\ldots,n$); $\bar{d}$ adalah rata-rata selisih; $s_d$ adalah simpangan baku selisih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Statistik uji: $t_0 = \frac{\bar{d}}{s_d / \sqrt{n}}$ dengan $df = n-1$, menguji $H_0: \mu_d = 0$. Pemasangan menguntungkan ketika korelasi dalam pasangan $\rho$ positif kuat sehingga $s_d$ jauh lebih kecil daripada $s_p\sqrt{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Enam batang baja AISI 4140 dipotong dua; ujung kiri diuji dengan pendingin A dan ujung kanan dengan pendingin B. Selisih $d_j$ adalah 0,12; 0,15; 0,09; 0,14; 0,11; 0,17 $\mu$m sehingga $\bar{d}=0{,}130$ dan $s_d=0{,}0290$. Didapat $t_0 = 0{,}130 / (0{,}0290/\sqrt{6}) = 10{,}98$ ($df=5$, $t_{0{,}025,5}=2{,}571$), sangat signifikan. Latihan: sebutkan kerugian utama desain berpasangan jika korelasi dalam pasangan ternyata nol. Jawaban: derajat bebas galat menyusut separuh (dari $2n-2$ menjadi $n-1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji non-parametrik Wilcoxon *signed-rank*. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Pengantar intuitif bagi konsep pemblokan pada RCBD di Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Daya Uji (Statistical Power) dan Risiko Galat Tipe I & II</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan risiko positif palsu ($\alpha$) dan negatif palsu ($\beta$) secara eksplisit dalam keputusan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara $\alpha$, $\beta$, daya uji ($1-\beta$), ukuran efek ($\delta/\sigma$), dan ukuran sampel $n$.</p>
  <h4>Poin bahasan</h4><p>Galat Tipe I ($\alpha$) dan Tipe II ($\beta$); definisi *power* $= 1-\beta$; kurva karakteristik operasi (OC curve); konsekuensi biaya kegagalan mendeteksi perbaikan nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta = |\mu_1 - \mu_2|$ adalah selisih nyata yang ingin dideteksi; $\delta/\sigma$ adalah ukuran efek terstandar; daya uji $1-\beta$ adalah peluang menolak $H_0$ ketika perbedaan $\delta$ benar-benar ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk uji dua arah dua sampel dengan $\sigma$ diketahui, nilai pendekatan daya uji diperoleh dari $z_{1-\beta} = \frac{\delta\sqrt{n}}{\sigma\sqrt{2}} - z_{1-\alpha/2}$. Peningkatan $n$ menaikkan daya uji tanpa memperbesar $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\alpha=0{,}05$ ($z_{0{,}975}=1{,}96$), $\delta=0{,}15\,\mu$m, $\sigma=0{,}12\,\mu$m, dan $n=6$ per kelompok: $\frac{\delta\sqrt{n}}{\sigma\sqrt{2}} = \frac{0{,}15(2{,}4495)}{0{,}12(1{,}4142)} = 2{,}165$, sehingga $z_{1-\beta} = 2{,}165 - 1{,}96 = 0{,}205$, daya uji hanya sekitar 58%. Latihan: berapa $z_{1-\beta}$ dan perkiraan daya uji jika $n$ dinaikkan menjadi 12 per kelompok? Jawaban: $z_{1-\beta} = 2{,}165\sqrt{2}-1{,}96=1{,}10$, daya uji naik menjadi sekitar 86%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak memakai distribusi $t$ non-sentral dilakukan dengan perangkat lunak statistik. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menentukan jumlah replikasi minimum sebelum melangkah ke Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan Ukuran Sampel Minimum untuk Target Daya Uji 80%-90%</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rumus praktis ukuran sampel agar eksperimen tidak *underpowered* atau memboroskan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran sampel minimum per perlakuan untuk target $\alpha$, $\beta$, dan ukuran efek $\delta/\sigma$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Rumus cepat normal untuk dua sampel; aturan tambahan koreksi $t$ untuk sampel kecil; sensitivitas ukuran sampel terhadap pengurangan $\sigma$ lewat kontrol eksperimen; trade-off anggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{min}$ adalah bilangan bulat terkecil per kelompok perlakuan yang memenuhi target daya uji $1-\beta$ (umumnya 0,80 atau 0,90).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi dua sampel independen (uji dua arah): $n \approx \frac{2(z_{1-\alpha/2} + z_{1-\beta})^2 \sigma^2}{\delta^2}$, lalu bulatkan ke atas dan tambahkan 1-2 unit untuk koreksi distribusi $t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ingin mendeteksi selisih $\delta=0{,}15\,\mu$m dengan $\sigma=0{,}12\,\mu$m pada $\alpha=0{,}05$ ($z=1{,}96$) dan *power* $=0{,}80$ ($z=0{,}84$). Maka $n \approx \frac{2(2{,}80)^2(0{,}12^2)}{0{,}15^2} = \frac{15{,}68(0{,}0144)}{0{,}0225} = 10{,}04 \rightarrow 11$ sampel/kelompok (koreksi $t$: sekitar 12). Latihan: berapa sampel jika $\sigma$ berhasil ditekan menjadi $0{,}09\,\mu$m? Jawaban: $n \approx 10{,}04 \times (0{,}09/0{,}12)^2 = 5{,}65 \rightarrow 6$ sampel/kelompok.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini berlaku untuk dua kelompok setara; untuk $a \ge 3$ kelompok gunakan parameter non-sentralitas $\Phi$ di Bab 5. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan alokasi anggaran replikasi pada Bab 5 dan Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Uji-t Berulang Gagal pada Tiga Perlakuan atau Lebih</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan inflasi galat Tipe I keluarga (*familywise error rate*) sebagai alasan matematis lahirnya ANOVA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembengkakan peluang positif palsu saat melakukan beberapa uji-$t$ berpasangan tanpa koreksi.</p>
  <h4>Poin bahasan</h4><p>Jumlah pasangan uji $\binom{a}{2}$; rumus *familywise error rate* (FWER); simulasi numerik untuk $a=3, 4, 5$; urgensi uji omnibus ANOVA.</p>
  <h4>Definisi &amp; notasi</h4><p>FWER adalah probabilitas munculnya setidaknya satu kesimpulan positif palsu di seluruh kumpulan uji berpasangan dalam satu eksperimen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m = \binom{a}{2} = \frac{a(a-1)}{2}$ perbandingan yang didekati independen pada taraf $\alpha$, batas atas FWER adalah $\alpha_{FWER} \le 1 - (1-\alpha)^m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eksperimen $a=4$ jenis cairan pendingin, ada $m=\binom{4}{2}=6$ uji-$t$ berpasangan. Bila tiap uji memakai $\alpha=0{,}05$, FWER membengkak menjadi $1 - (0{,}95)^6 = 0{,}265$ (26,5%), jauh di atas risiko 5% yang disetujui. Latihan: hitung $m$ dan pendekatan FWER untuk $a=5$ perlakuan pada $\alpha=0{,}05$. Jawaban: $m=10$ pasangan; $1-(0{,}95)^{10}=0{,}401$ (40,1%).</p>
  <h4>Batas Cakupan</h4><p>Detail prosedur kontrol FWER pasca-ANOVA seperti Tukey HSD dibahas di Bab 6. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju uji omnibus One-Way ANOVA di Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Analisis Varians Satu Arah (One-Way ANOVA)</h2></summary>
<p><strong>Catatan:</strong> Bab inti yang membedah dekomposisi varians total menjadi variasi antar-perlakuan dan galat dalam-perlakuan, termasuk konstruksi tabel ANOVA dan interpretasi nilai $F$ serta $p$-value.</p>
  <details>
  <summary><h3>A. Model Efek Tetap Satu Arah dan Dekomposisi Varians</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas fundamental $SS_T = SS_{Treatment} + SS_E$ untuk model satu faktor dengan $a$ level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis model linear satu arah dan menafsirkan parameter $\mu$, $\tau_i$, dan $\varepsilon_{ij}$ pada konteks eksperimen teknik.</p>
  <h4>Poin bahasan</h4><p>Model efek tetap (*fixed effects*); kendala $\sum \tau_i = 0$; partisi deviasi $(y_{ij}-\bar{y}_{..}) = (\bar{y}_{i.}-\bar{y}_{..}) + (y_{ij}-\bar{y}_{i.})$; makna fisik setiap suku kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_{ij}$ adalah respons replikasi ke-$j$ pada level ke-$i$; $a$ jumlah level faktor; $n_i$ replikasi per level; $N = \sum n_i$ total run; $\tau_i$ efek level ke-$i$; $\varepsilon_{ij} \sim N(0, \sigma^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model: $y_{ij} = \mu + \tau_i + \varepsilon_{ij}$. Dekomposisi kuadrat: $SS_T = \sum_{i=1}^a \sum_{j=1}^{n_i} (y_{ij}-\bar{y}_{..})^2 = SS_{Treat} + SS_E$, dengan $SS_{Treat} = \sum_{i=1}^a n_i (\bar{y}_{i.}-\bar{y}_{..})^2$ dan $SS_E = \sum_{i=1}^a \sum_{j=1}^{n_i} (y_{ij}-\bar{y}_{i.})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen membandingkan $a=3$ jenis geometri pahat pada $n=4$ poros per jenis ($N=12$) dengan rata-rata $R_a$: $\bar{y}_{1.}=1{,}80$, $\bar{y}_{2.}=1{,}50$, $\bar{y}_{3.}=1{,}20\,\mu$m, sehingga $\bar{y}_{..}=1{,}50\,\mu$m. Maka $SS_{Treat} = 4[(0{,}30)^2 + 0^2 + (-0{,}30)^2] = 0{,}720$. Latihan: jika $SS_T=0{,}855$, hitung $SS_E$. Jawaban: $SS_E = 0{,}855 - 0{,}720 = 0{,}135$.</p>
  <h4>Batas Cakupan</h4><p>Model efek acak (*random effects*) dan komponen varians tidak dibahas mendalam di bab ini (lihat Bab 17). Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Dasar penyusunan tabel ANOVA pada Bab 5B.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Lengkap Tabel ANOVA Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat bebas, kuadrat tengah (*mean square*), dan rasio statistik $F_0$ secara lengkap dan transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA satu arah dari data mentah dan memverifikasi keseimbangan derajat bebas dan jumlah kuadrat.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib tabel ANOVA (Sumber, $SS$, $df$, $MS$, $F_0$, $p$-value); nilai ekspektasi kuadrat tengah $E(MS)$; distribusi $F(a-1, N-a)$; verifikasi penjumlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$df_{Treat}=a-1$, $df_E=N-a$, $df_T=N-1$; $MS_{Treat}=SS_{Treat}/df_{Treat}$; $MS_E=SS_E/df_E$; $F_0=MS_{Treat}/MS_E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspektasi: $E(MS_E)=\sigma^2$ dan $E(MS_{Treat})=\sigma^2 + \frac{n\sum \tau_i^2}{a-1}$ (desain seimbang). Di bawah $H_0: \tau_1=\cdots=\tau_a=0$, rasio $F_0$ mengikuti distribusi $F_{a-1, N-a}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan data Bab 5A ($a=3, n=4, N=12, SS_{Treat}=0{,}720, SS_E=0{,}135$): $df_{Treat}=2$, $df_E=9$, $MS_{Treat}=0{,}360$, $MS_E=0{,}015$, sehingga $F_0 = 0{,}360/0{,}015 = 24{,}00$. Nilai kritis $F_{0{,}05;2,9}=4{,}26$, sehingga $H_0$ ditolak tegas. Latihan: hitung $F_0$ jika $SS_E$ justru 0,270. Jawaban: $MS_E=0{,}030$, sehingga $F_0=12{,}00$ (tetap di atas 4,26).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji non-parametrik Kruskal-Wallis. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menjadi format standar analisis untuk RCBD (Bab 7) dan faktorial (Bab 9).</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi Nilai F, p-Value, dan Signifikansi Praktis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan signifikansi statistik ($p$-value kecil) dari signifikansi rekayasa yang bernilai ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan statistik $F_0$, $p$-value, dan ukuran efek $\eta^2$ atau $\omega^2$ secara akurat tanpa melebih-lebihkan hasil uji.</p>
  <h4>Poin bahasan</h4><p>Arti eksak $p$-value sebagai peluang kondisional di bawah $H_0$; kesalahpahaman umum tentang $p$-value; ukuran efek $R^2 = SS_{Treat}/SS_T$ dan $\omega^2$; evaluasi manfaat teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>$p\text{-value} = P(F_{a-1, N-a} \ge F_0 \mid H_0)$; $R^2$ adalah proporsi variabilitas total yang dijelaskan oleh faktor perlakuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran efek tak bias omega kuadrat: $\omega^2 = \frac{SS_{Treat} - (a-1)MS_E}{SS_T + MS_E}$. Semakin dekat $\omega^2$ ke 1, semakin dominan faktor tersebut dalam menjelaskan varians respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh Bab 5B ($SS_{Treat}=0{,}720, SS_T=0{,}855, MS_E=0{,}015, a=3$): $R^2 = 0{,}720/0{,}855 = 0{,}842$ (84,2%) dan $\omega^2 = (0{,}720 - 2\cdot 0{,}015)/(0{,}855+0{,}015) = 0{,}690/0{,}870 = 0{,}793$. Artinya geometri pahat benar-benar dominan secara statistik maupun praktis. Latihan: mengapa eksperimen dengan $n=500$ bisa memberi $p=0{,}001$ namun $\omega^2=0{,}01$? Jawaban: sampel sangat besar mendeteksi selisih kecil yang secara ekonomi tidak berarti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktor Bayes atau pendekatan inferensi Bayesian. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menuntun pemilihan uji lanjutan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $p$-value $=0{,}02$ berarti probabilitas hipotesis nol benar adalah 2%.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Parameter dan Interval Kepercayaan Rata-Rata Perlakuan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $MS_E$ gabungan untuk menghasilkan interval kepercayaan yang lebih sempit dibanding varians satu kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung interval kepercayaan untuk rata-rata satu level $\mu_i$ dan selisih linier (kontras) antar-level.</p>
  <h4>Poin bahasan</h4><p>Penggunaan $\sqrt{MS_E/n}$ sebagai galat baku rata-rata perlakuan; kontras ortogonal sederhana; pengecekan tanda kontras terhadap hipotesis rekayasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras adalah kombinasi linear $C = \sum c_i \mu_i$ dengan syarat $\sum c_i = 0$; varians kontras terestimasi adalah $MS_E \sum (c_i^2 / n_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interval kepercayaan $(1-\alpha)$ untuk rata-rata level ke-$i$: $\bar{y}_{i.} \pm t_{\alpha/2, N-a} \sqrt{MS_E / n_i}$. Untuk jumlah kuadrat kontras: $SS_C = \frac{(\sum c_i \bar{y}_{i.})^2}{\sum (c_i^2/n_i)}$ dengan $df_C=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 5B ($MS_E=0{,}015, n=4, df_E=9, t_{0{,}025,9}=2{,}262$), interval kepercayaan 95% untuk pahat 3 ($\bar{y}_{3.}=1{,}20\,\mu$m) adalah $1{,}20 \pm 2{,}262\sqrt{0{,}015/4} = 1{,}20 \pm 0{,}139 = [1{,}061;\; 1{,}339]\,\mu$m. Latihan: hitung $SS_C$ untuk kontras linier $c=(-1, 0, +1)$ antara pahat 1 dan pahat 3. Jawaban: $SS_C = [(-1)(1{,}80)+0+(1)(1{,}20)]^2 / (2/4) = 0{,}36/0{,}5 = 0{,}720$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian simultan Scheffe untuk semua kontras tak direncanakan. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan ganda di Bab 6C.</p>
  </details>
  <details>
  <summary><h3>E. Daya Uji ANOVA dan Ukuran Sampel Tidak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi nyata lantai produksi saat satu atau dua sampel rusak sehingga $n_i$ tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus jumlah kuadrat untuk data tidak seimbang dan mengevaluasi ketahanan ANOVA terhadap ketidakseimbangan ringan.</p>
  <h4>Poin bahasan</h4><p>Modifikasi rumus $SS_{Treat}$ untuk $n_i$ bervariasi; dampak ketidakseimbangan terhadap sensitivitas pelanggaran homoskedastisitas; batas toleransi kehilangan run; kapan perlu mengulang run.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain seimbang memiliki $n_1 = n_2 = \cdots = n_a$; desain tidak seimbang (*unbalanced*) memiliki setidaknya satu $n_i$ berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rata-rata besar: $\bar{y}_{..} = \frac{1}{N}\sum_{i=1}^a n_i \bar{y}_{i.}$; jumlah kuadrat perlakuan: $SS_{Treat} = \sum_{i=1}^a n_i (\bar{y}_{i.} - \bar{y}_{..})^2$; $df_E = N - a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sampel pahat 2 pecah sehingga $n_1=4, n_2=3, n_3=4$ ($N=11$) dengan $\bar{y}_{1.}=1{,}80, \bar{y}_{2.}=1{,}50, \bar{y}_{3.}=1{,}20$. Nilai $\bar{y}_{..} = [4(1{,}80)+3(1{,}50)+4(1{,}20)]/11 = 16{,}5/11 = 1{,}50$. Maka $SS_{Treat} = 4(0{,}09)+3(0)+4(0{,}09)=0{,}720$, namun $df_E$ turun menjadi $11-3=8$. Latihan: mengapa desain seimbang tetap lebih dianjurkan ketika varians antar-kelompok dicurigai tidak identik? Jawaban: ANOVA paling kebal terhadap ketidakseragaman varians saat seluruh $n_i$ sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode kuadrat terkecil REML untuk ketidakseimbangan ekstrem. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengujian asumsi varians dan normalitas di Bab 6.</p>
  </details>
  <details>
  <summary><h3>F. Kontras Ortogonal dan Perbandingan Terencana (A Priori)</h3></summary>
  <p><strong>Catatan:</strong> Memecah $SS_{Treat}$ menjadi hipotesis teknik spesifik sebelum data dilihat tanpa menaikkan risiko galat keluarga secara tidak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang himpunan kontras ortogonal berjumlah $a-1$ dan menguji masing-masing kontras dengan statistik $F$ satu derajat bebas.</p>
  <h4>Poin bahasan</h4><p>Syarat kontras $\sum c_i = 0$ dan syarat ortogonalitas $\sum c_i d_i = 0$; pemecahan eksak $SS_{Treat} = \sum SS_{C_j}$; perbedaan kontras terencana (*a priori*) versus perbandingan *post hoc* di Bab 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras $C = \sum_{i=1}^a c_i \mu_i$ adalah kombinasi linier rata-rata perlakuan dengan bobot bernilai nol saat dijumlahkan; dua kontras disebut ortogonal apabila hasil kali titik vektor bobotnya nol untuk desain seimbang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk desain seimbang berukuran $n$: $SS_C = \frac{\left(\sum_{i=1}^a c_i \bar{y}_{i.}\right)^2}{\frac{1}{n}\sum_{i=1}^a c_i^2}$ dengan $df_C = 1$, sehingga $F_0 = SS_C / MS_E$ dibanding $F_{\alpha; 1, N-a}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh tiga pahat ($a=3, n=4, MS_E=0{,}015, \bar{y}_{1.}=1{,}80, \bar{y}_{2.}=1{,}50, \bar{y}_{3.}=1{,}20$): definisikan $C_1$ = pahat 1 vs rata-rata pahat 2 dan 3 dengan $c=(+2, -1, -1)$ serta $C_2$ = pahat 2 vs pahat 3 dengan $d=(0, +1, -1)$. Cek ortogonalitas: $2(0)+(-1)(1)+(-1)(-1)=0$. Hitung $SS_{C_1} = [2(1{,}80)-1{,}50-1{,}20]^2 / (6/4) = 0{,}81 / 1{,}5 = 0{,}540$ ($F_0 = 36{,}00$) dan $SS_{C_2} = [1{,}50-1{,}20]^2 / (2/4) = 0{,}09 / 0{,}5 = 0{,}180$ ($F_0 = 12{,}00$). Total $0{,}540 + 0{,}180 = 0{,}720 = SS_{Treat}$. Latihan: verifikasi apakah bobot $(+1, -1, 0)$ dan $(+1, 0, -1)$ ortogonal. Jawaban: $1(1)+(-1)(0)+0(-1)=1 \neq 0$, sehingga tidak ortogonal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi Bonferroni atau Scheffe untuk kontras non-ortogonal tak terencana; uji pasangan semua-lawan-semua dibahas di Bab 6. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menyambung dekomposisi varians Bab 5A dan menjadi jembatan menuju pembanding ganda Tukey HSD di Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Diagnostik Residu dan Uji Perbandingan Ganda (Tukey HSD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan kesimpulan ANOVA tidak menyesatkan melalui audit empat asumsi residu serta menentukan pasangan level mana yang berbeda secara nyata dengan Tukey HSD dan Dunnett.</p>
  <details>
  <summary><h3>A. Audit Empat Asumsi Residu ANOVA (Grafis dan Uji Formal)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa normalitas, homoskedastisitas, independensi urutan waktu, dan tidak adanya pencilan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan diagnostik residu sebelum memercayai nilai $F_0$ dan $p$-value dari tabel ANOVA.</p>
  <h4>Poin bahasan</h4><p>Definisi residu $e_{ij} = y_{ij} - \hat{y}_{ij}$; plot probabilitas normal (Q-Q plot); plot residu vs nilai terprediksi; plot residu vs *run order*; interpretasi pola corong atau lengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ANOVA satu arah, nilai terprediksi adalah rata-rata kelompok $\hat{y}_{ij} = \bar{y}_{i.}$, sehingga residu $e_{ij} = y_{ij} - \bar{y}_{i.}$ dan jumlah residu per kelompok tepat nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Residu terstandar (*standardized residual*): $d_{ij} = e_{ij} / \sqrt{MS_E}$. Indikasi pencilan kuat bila $|d_{ij}|$ lebih dari 3,0; cek pola corong (*megaphone*) pada plot $e_{ij}$ terhadap $\hat{y}_{ij}$ untuk mendeteksi heteroskedastisitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh Bab 5B ($MS_E=0{,}015$, $\sqrt{MS_E}=0{,}1225$), satu observasi pada pahat 1 bernilai $y_{14}=2{,}21\,\mu$m padahal $\bar{y}_{1.}=1{,}80\,\mu$m. Maka $e_{14}=+0{,}41\,\mu$m dan $d_{14}=+3{,}35$, melewati ambang 3,0 sehingga wajib ditelusuri log eksekusinya. Latihan: pola apa pada plot residu vs *run order* yang menandakan keausan pahat progresif? Jawaban: tren naik monoton dari kiri ke kanan.</p>
  <h4>Batas Cakupan</h4><p>Uji formal normalitas Anderson-Darling/Shapiro-Wilk hanya sebagai pelengkap visual Q-Q plot. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang wajib sebelum menjalankan Tukey HSD (Bab 6C) atau pemodelan regresi (Bab 15).</p>
  </details>
  <details>
  <summary><h3>B. Uji Homogenitas Varians dan Transformasi Stabilisasi Varians</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji Levene/Bartlett serta memilih transformasi akar kuadrat, logaritma, atau Box-Cox ketika ragam tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pelanggaran kesamaan varians antar-kelompok dan menerapkan transformasi penstabil varians yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Kepekaan uji Bartlett terhadap non-normalitas dibanding uji Levene (Brown-Forsythe); hubungan $\sigma_i \propto \mu_i^{\alpha}$; transformasi logaritma, akar kuadrat, dan resiprokal; seleksi $\lambda$ Box-Cox.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi daya Box-Cox: $y^{(\lambda)} = (y^\lambda - 1)/\lambda$ untuk $\lambda \ne 0$ dan $y^{(0)} = \ln(y)$ untuk $\lambda = 0$ (mensyaratkan seluruh $y$ positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kemiringan log-log: jika $\ln(s_i) \approx c + (1-\lambda)\ln(\bar{y}_{i.})$, maka $\lambda \approx 1 - \text{slope}$. Nilai $\lambda=0{,}5$ memberi $\sqrt{y}$, $\lambda=0$ memberi $\ln(y)$, dan $\lambda=-1$ memberi $1/y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengukuran cacat gores permukaan, varians meningkat tajam seiring rata-rata dengan kemiringan plot $\ln(s_i)$ vs $\ln(\bar{y}_{i.})$ sebesar $0{,}95$. Maka $\lambda \approx 1 - 0{,}95 = 0{,}05 \approx 0$, sehingga transformasi $\ln(y)$ dianjurkan sebelum ANOVA ulang. Latihan: bila kemiringan plot adalah $0{,}50$, transformasi apa yang tepat? Jawaban: $\lambda \approx 0{,}50$, gunakan $\sqrt{y}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan metode maksimum likelihood profil $\lambda$ Box-Cox dari Buku 53. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis ketika asumsi homoskedastisitas pada Bab 6A dilanggar.</p>
  </details>
  <details>
  <summary><h3>C. Metode Tukey HSD untuk Semua Perbandingan Berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan laju galat Tipe I keluarga tepat pada $\alpha$ saat membandingkan seluruh pasangan level perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang *Honestly Significant Difference* (HSD) dan interval kepercayaan simultan Tukey untuk mengidentifikasi pasangan level berbeda.</p>
  <h4>Poin bahasan</h4><p>Distribusi *studentized range* $q_{\alpha}(a, df_E)$; syarat desain seimbang dan perluasan Tukey-Kramer; pengelompokan huruf kompak (*compact letter display*); interpretasi selisih nol.</p>
  <h4>Definisi &amp; notasi</h4><p>$q_{\alpha}(a, df_E)$ adalah kuantil atas distribusi rentang terstudentisasi dengan $a$ kelompok dan $df_E$ derajat bebas galat (NIST §7.4.7.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ukuran sampel sama $n$: $T_\alpha = q_{\alpha}(a, df_E) \sqrt{\frac{MS_E}{n}}$. Dua rata-rata $\bar{y}_{i.}$ dan $\bar{y}_{j.}$ dinyatakan berbeda nyata apabila $|\bar{y}_{i.} - \bar{y}_{j.}|$ lebih dari $T_\alpha$. Untuk sampel tak sama $n_i, n_j$ (Tukey-Kramer), ganti $\sqrt{MS_E/n}$ dengan $\sqrt{\frac{MS_E}{2}(1/n_i + 1/n_j)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh Bab 5B ($a=3, n=4, df_E=9, MS_E=0{,}015$), nilai tabel $q_{0{,}05}(3, 9) = 3{,}95$. Maka $T_{0{,}05} = 3{,}95\sqrt{0{,}015/4} = 3{,}95(0{,}06124) = 0{,}242\,\mu$m. Selisih pahat 1-2 $=0{,}30$, pahat 2-3 $=0{,}30$, dan pahat 1-3 $=0{,}60$; seluruhnya melampaui 0,242 sehingga ketiganya berbeda nyata. Latihan: jika $\bar{y}_{2.}=1{,}60$, apakah pahat 1 (1,80) dan 2 (1,60) berbeda? Jawaban: $|1{,}80-1{,}60|=0{,}20$, kurang dari 0,242 sehingga tidak berbeda nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji *post-hoc* non-parametrik Dunn. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali untuk menguji perbedaan level utama di Bab 7 dan Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Uji Dunnett untuk Perbandingan terhadap Kontrol Baku</h3></summary>
  <p><strong>Catatan:</strong> Menghemat daya uji dengan hanya membandingkan kandidat perlakuan baru terhadap satu metode produksi yang sedang berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih uji Dunnett dibanding Tukey HSD ketika eksperimen berfokus pada pembandingan $a-1$ alternatif baru terhadap 1 perlakuan kontrol.</p>
  <h4>Poin bahasan</h4><p>Perbedaan hipotesis Tukey (semua pasangan) vs Dunnett (lawan kontrol); keuntungan interval lebih sempit; contoh keputusan penggantian pahat atau pendingin lama.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu_0$ adalah rata-rata perlakuan kontrol baku; hanya terdapat $a-1$ perbandingan terhadap kontrol sehingga kritik $d_{\alpha}(a-1, df_E)$ lebih kecil dibanding padanan Tukey.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interval kepercayaan simultan Dunnett: $(\bar{y}_{i.} - \bar{y}_{0.}) \pm d_{\alpha}(a-1, df_E) \sqrt{2 MS_E / n}$. Bila rentang tidak memuat angka 0, perlakuan $i$ lebih unggul atau lebih buruk dari kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pahat 1 adalah standar pabrik (kontrol), sementara pahat 2 dan 3 adalah kandidat baru. Menggunakan Dunnett ($2$ perbandingan) memberikan interval lebih sempit daripada Tukey ($3$ perbandingan), sehingga peluang mendeteksi kandidat lebih baik meningkat tanpa menaikkan FWER di atas 0,05. Latihan: berapa banyak perbandingan yang dihemat oleh Dunnett dibanding Tukey bila terdapat 6 perlakuan (1 kontrol + 5 baru)? Jawaban: Tukey melakukan $\binom{6}{2}=15$ uji, Dunnett hanya 5 uji (hemat 10 perbandingan).</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk membandingkan dua perlakuan baru satu sama lain. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Tukey HSD pada eksperimen perbandingan multi-perlakuan Bab 5 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas ANOVA terhadap Penyimpangan Asumsi dan Uji Alternatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan ANOVA klasik masih aman dipakai (ketangguhan atau *robustness*) dan kapan tim wajib beralih ke transformasi atau metode alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ketangguhan ANOVA terhadap non-normalitas ringan dan membedakannya dari pelanggaran fatal independensi.</p>
  <h4>Poin bahasan</h4><p>Hierarki tingkat keparahan pelanggaran asumsi (independensi paling fatal, lalu homoskedastisitas, terakhir normalitas ringan); aturan praktis rasio $s_{max}/s_{min}$ kurang dari 2; protokol tindakan korektif.</p>
  <h4>Definisi &amp; notasi</h4><p>*Robustness* berarti tingkat galat Tipe I dan daya uji aktual tetap dekat dengan nominal ($\alpha=0{,}05$) meski asumsi dilanggar ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat kesamaan varians desain seimbang: periksa apakah $s_{max}/s_{min}$ kurang dari atau sama dengan 2 (setara $s^2_{max}/s^2_{min} \le 4$). Jika dilanggar tajam, jalankan transformasi (Bab 6B) atau Welch ANOVA.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tiga kelompok pahat ($n=4$ seimbang), simpangan baku masing-masing adalah 0,09; 0,12; dan 0,14 $\mu$m. Rasio $s_{max}/s_{min} = 0{,}14/0{,}09 = 1{,}56$, masih di bawah ambang 2 sehingga ANOVA klasik tetap dapat diandalkan. Latihan: jika ketiga simpangan baku menjadi 0,05; 0,12; dan 0,25 $\mu$m, apa rekomendasi pertama? Jawaban: rasio 5,00 terlalu besar; cek pencilan dan lakukan transformasi $\ln(y)$ atau gunakan Welch ANOVA.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi Kruskal-Wallis atau *permutation test* secara formal. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Menutup siklus diagnostik satu arah sebelum masuk ke pemblokan multi-sumber di Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rancangan Blok Acak Lengkap (RCBD) dan Bujur Sangkar Latin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemblokan satu sumber gangguan (RCBD) dan dua sumber gangguan sekaligus (Bujur Sangkar Latin) beserta batas asumsi aditivitas antar-blok dan perlakuan.</p>
  <details>
  <summary><h3>A. Model dan Tabel ANOVA Rancangan Blok Acak Lengkap (RCBD)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan variasi antar-batch material atau shift dari galat acak agar uji efek perlakuan menjadi lebih peka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA RCBD dari eksperimen berblok dan menafsirkan peningkatan sensitivitas uji-$F$.</p>
  <h4>Poin bahasan</h4><p>Model aditif $y_{ij} = \mu + \tau_i + \beta_j + \varepsilon_{ij}$; dekomposisi $SS_T = SS_{Treat} + SS_{Block} + SS_E$; pengacakan di dalam setiap blok; derajat bebas galat $(a-1)(b-1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a$ adalah jumlah perlakuan, $b$ jumlah blok homogen, $\beta_j$ efek blok ke-$j$ dengan kendala $\sum \beta_j = 0$, dan $N=ab$ total run.</p>
  <h4>Rumus &amp; prosedur</h4><p>$SS_{Treat} = b\sum_{i=1}^a (\bar{y}_{i.}-\bar{y}_{..})^2$, $SS_{Block} = a\sum_{j=1}^b (\bar{y}_{.j}-\bar{y}_{..})^2$, $SS_E = SS_T - SS_{Treat} - SS_{Block}$. Uji perlakuan: $F_0 = MS_{Treat}/MS_E$ dengan $df=(a-1, (a-1)(b-1))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $a=4$ pendingin pada $b=3$ lot baja ($N=12$) menghasilkan $SS_T=1{,}500$, $SS_{Treat}=0{,}780$, $SS_{Block}=0{,}540$, sehingga $SS_E=0{,}180$. Diperoleh $MS_{Treat}=0{,}260$ ($df=3$), $MS_{Block}=0{,}270$ ($df=2$), $MS_E=0{,}030$ ($df=6$). Maka $F_0=0{,}260/0{,}030=8{,}67$, melampaui $F_{0{,}05;3,6}=4{,}76$. Latihan: berapa $F_0$ seandainya lot baja tidak diblokir (digabung ke galat)? Jawaban: $SS_E'=0{,}540+0{,}180=0{,}720$, $df_E'=8$, $MS_E'=0{,}090$, sehingga $F_0'=2{,}89$ (di bawah $F_{0{,}05;3,8}=4{,}07$, gagal menolak $H_0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas Rancangan Blok Tidak Lengkap Seimbang (BIBD) secara penuh (lihat Bab 7E). Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Memperluas prinsip pemblokan Bab 2D ke model formal.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Relatif Pemblokan dan Uji Interaksi Blok-Perlakuan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah pemblokan benar-benar menguntungkan dibanding desain acak lengkap (CRD) serta memeriksa asumsi aditivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi relatif (RE) RCBD terhadap CRD dan memvalidasi bahwa efek perlakuan konsisten lintas blok.</p>
  <h4>Poin bahasan</h4><p>Rumus efisiensi relatif; kapan blok tidak efektif ($MS_{Block} \approx MS_E$); plot profil perlakuan per blok; konsekuensi interaksi blok-perlakuan yang kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi relatif (RE) menyatakan rasio jumlah replikasi CRD yang dibutuhkan untuk menyamai presisi satu blok pada RCBD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi efisiensi relatif (tanpa koreksi $df$): $RE = \frac{(b-1)MS_{Block} + b(a-1)MS_E}{(ab-1)MS_E}$. Jika $RE$ lebih dari 1,10, pemblokan memberikan keuntungan presisi yang nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Bab 7A ($a=4, b=3, MS_{Block}=0{,}270, MS_E=0{,}030$): $RE = [2(0{,}270) + 3(3)(0{,}030)] / [11(0{,}030)] = (0{,}540+0{,}270)/0{,}330 = 2{,}45$. Artinya CRD memerlukan sekitar 2,45 kali lebih banyak run untuk presisi yang setara. Latihan: hitung $RE$ jika $MS_{Block}=0{,}025$ dan $MS_E=0{,}030$. Jawaban: $[2(0{,}025)+9(0{,}030)]/0{,}330 = 0{,}320/0{,}330 = 0{,}97$ (pemblokan justru sedikit merugikan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji non-aditivitas Tukey satu derajat bebas secara derivatif. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi desain blok pada faktorial $2^k$ (Bab 12).</p>
  </details>
  <details>
  <summary><h3>C. Bujur Sangkar Latin untuk Dua Sumber Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan dua sumber gangguan ortogonal sekaligus (misalnya operator dan shift) hanya dengan $p^2$ run.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak Bujur Sangkar Latin berukuran $p \times p$ dan menghitung tabel ANOVA-nya.</p>
  <h4>Poin bahasan</h4><p>Syarat tepat $p$ perlakuan, $p$ baris, dan $p$ kolom; konstruksi tata letak di mana tiap huruf muncul tepat sekali di setiap baris dan kolom; dekomposisi empat suku kuadrat; kelemahan derajat bebas galat kecil untuk $p=3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bujur Sangkar Latin ($p \times p$) memblokir faktor gangguan baris ($\alpha_i$) dan kolom ($\beta_k$) secara simultan terhadap $p$ perlakuan ($\tau_j$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model: $y_{ijk} = \mu + \alpha_i + \tau_j + \beta_k + \varepsilon_{ijk}$. Derajat bebas: $df_{Baris}=p-1$, $df_{Kolom}=p-1$, $df_{Treat}=p-1$, $df_E=(p-1)(p-2)$, total $p^2-1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $p=4$ jenis pahat pada 4 operator (baris) dan 4 mesin bubut (kolom) butuh $4^2=16$ run. Derajat bebas terbagi: Baris $=3$, Kolom $=3$, Perlakuan $=3$, Galat $=3\times 2=6$. Jika $SS_{Treat}=0{,}900$ dan $SS_E=0{,}180$, maka $MS_{Treat}=0{,}300$, $MS_E=0{,}030$, dan $F_0=10{,}00$ ($F_{0{,}05;3,6}=4{,}76$). Latihan: mengapa Bujur Sangkar Latin $3\times 3$ tanpa replikasi jarang dipakai di industri? Jawaban: derajat bebas galat hanya $(3-1)(3-2)=2$, terlalu kecil untuk daya uji memadai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Bujur Sangkar Graeco-Latin secara mendalam. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Alternatif efisien saat dua faktor gangguan hadir sebelum melangkah ke faktorial penuh Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Nilai Hilang (Missing Value) pada RCBD</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur analitis Yates untuk mempertahankan keseimbangan tabel saat satu pengamatan di RCBD gagal diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi satu nilai hilang dalam RCBD dan mengoreksi derajat bebas galat dengan benar.</p>
  <h4>Poin bahasan</h4><p>Dampak satu sel kosong pada ortogonalitas RCBD; rumus Yates satu titik hilang; pengurangan 1 pada $df_E$; penyesuaian bias positif ringan pada $SS_{Treat}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_{ij}'$ adalah total perlakuan $i$ yang diketahui, $y_{.j}'$ total blok $j$ yang diketahui, dan $y_{..}'$ grand total seluruh $ab-1$ observasi yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi titik hilang Yates: $\hat{y}_{miss} = \frac{a y_{i.}' + b y_{.j}' - y_{..}'}{(a-1)(b-1)}$. Setelah diisi, jalankan ANOVA biasa namun kurangi $df_E$ dan $df_T$ masing-masing sebesar 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada RCBD $a=4, b=3$, satu nilai pada perlakuan 2 blok 1 hilang. Data yang ada memberi $y_{2.}'=2{,}80$, $y_{.1}'=4{,}50$, dan $y_{..}'=16{,}20$. Maka $\hat{y}_{miss} = [4(2{,}80)+3(4{,}50)-16{,}20]/(3\cdot 2) = (11{,}20+13{,}50-16{,}20)/6 = 8{,}50/6 = 1{,}42\,\mu$m. Derajat bebas galat turun dari 6 menjadi 5. Latihan: jika ada 2 sel hilang di blok berbeda, apa pendekatan paling aman? Jawaban: gunakan analisis regresi linear umum (GLM) di perangkat lunak statistik.</p>
  <h4>Batas Cakupan</h4><p>Rumus tertutup Yates hanya berlaku untuk tepat satu observasi hilang di RCBD. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol penanganan data hilang pada Bab 3D.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Rancangan Blok Tidak Lengkap Seimbang (BIBD)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi keterbatasan kapasitas batch atau ukuran blok yang lebih kecil daripada jumlah perlakuan ($k$ kurang dari $a$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi kapan BIBD diperlukan dan memverifikasi syarat keseimbangan parameter $(a, b, r, k, \lambda)$.</p>
  <h4>Poin bahasan</h4><p>Masalah ukuran blok terbatas (misalnya satu batang baja hanya cukup untuk 3 sampel dari 4 perlakuan); definisi parameter $a, b, r, k, \lambda$; dua persamaan identitas BIBD; interpretasi efisiensi $\lambda a / (rk)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a$ jumlah perlakuan, $b$ jumlah blok, $k$ jumlah perlakuan per blok ($k$ kurang dari $a$), $r$ jumlah kemunculan tiap perlakuan, dan $\lambda$ jumlah blok di mana tiap pasangan perlakuan muncul bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keseimbangan BIBD: $ar = bk$ dan $\lambda(a-1) = r(k-1)$. Faktor efisiensi BIBD dibanding RCBD seukuran adalah $E = \frac{\lambda a}{rk}$ (selalu kurang dari 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Ada $a=4$ jenis pendingin namun satu batang baja hanya cukup untuk $k=3$ pemotongan. Dipilih $b=4$ batang baja (blok), sehingga tiap perlakuan diulang $r=3$ kali dan tiap pasangan muncul bersama $\lambda = r(k-1)/(a-1) = 3(2)/3 = 2$ kali. Efisiensi desain adalah $E = (2\cdot 4)/(3\cdot 3) = 8/9 = 0{,}889$. Latihan: cek apakah $a=5, b=5, k=3$ membentuk BIBD dengan $r=3$. Jawaban: $\lambda = 3(2)/4 = 1{,}5$ bukan bilangan bulat, sehingga tidak valid sebagai BIBD.</p>
  <h4>Batas Cakupan</h4><p>Analisis *intra-block* lengkap dengan penyesuaian *adjusted treatment sum of squares* tidak dijabarkan penuh di sini. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pemblokan sebelum masuk ke interaksi multi-faktor di Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Desain Faktorial Umum dan Konsep Interaksi Dua Faktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rancangan faktorial penuh multi-faktor sebagai fondasi analisis interaksi, plot interaksi, dan keuntungan efisiensi dibanding eksperimen satu faktor.</p>
  <details>
  <summary><h3>A. Definisi Efek Utama dan Efek Interaksi Secara Geometris</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan perbedaan antara dua faktor yang bekerja independen dan dua faktor yang saling memengaruhi melalui plot interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kondisi tanpa interaksi (garis sejajar) dan dengan interaksi (garis berpotongan atau tidak sejajar) serta menafsirkan implikasinya bagi setelan mesin.</p>
  <h4>Poin bahasan</h4><p>Definisi efek utama sebagai perubahan rata-rata respons; definisi interaksi sebagai kegagalan efek satu faktor untuk tetap konstan lintas level faktor lain; *synergistic* vs *antagonistic interaction*.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek utama $A$ adalah selisih rata-rata respons saat $A$ berubah dari rendah ke tinggi; interaksi $AB$ bernilai nol bila garis profil respons terhadap $A$ sejajar pada seluruh level $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua faktor dua level: $E_A = \frac{1}{2}[(\bar{y}_{A^+B^+}+\bar{y}_{A^+B^-})-(\bar{y}_{A^-B^+}+\bar{y}_{A^-B^-})]$ dan $E_{AB} = \frac{1}{2}[(\bar{y}_{A^+B^+}-\bar{y}_{A^-B^+})-(\bar{y}_{A^+B^-}-\bar{y}_{A^-B^-})]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan AISI 4140, kombinasi rata-rata $R_a$ ($\mu$m): $(v_c^-, f^-)=1{,}80$; $(v_c^+, f^-)=1{,}50$; $(v_c^-, f^+)=2{,}90$; $(v_c^+, f^+)=2{,}40$. Efek $v_c$ saat $f^-$ adalah $-0{,}30$ dan saat $f^+$ adalah $-0{,}50$. Maka interaksi $E_{v_c f} = \frac{1}{2}[(-0{,}50)-(-0{,}30)] = -0{,}10\,\mu$m. Latihan: bila pada $(v_c^+, f^+)$ nilainya berubah menjadi $3{,}40$, apakah garis berpotongan atau hanya divergen? Jawaban: efek $v_c$ saat $f^-$ adalah $-0{,}30$ dan saat $f^+$ adalah $+0{,}50$ (berbalik arah), sehingga muncul interaksi berlawanan arah (*cross-over*).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interaksi tiga faktor tinggi secara mendalam (lihat Bab 10). Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Dasar visual dan konseptual bagi ANOVA dua arah di Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki Prinsip Efek (Sparsity, Hierarchy, Heredity)</h3></summary>
  <p><strong>Catatan:</strong> Tiga prinsip empiris yang mendasari penyederhanaan model faktorial di bidang rekayasa manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip *sparsity*, *hierarchy*, dan *heredity* saat menyaring suku model yang perlu dipertahankan.</p>
  <h4>Poin bahasan</h4><p>*Effect sparsity* (sedikit efek yang dominan); *effect hierarchy* (efek utama cenderung lebih besar dari interaksi dua faktor, dan seterusnya); *strong vs weak heredity*.</p>
  <h4>Definisi &amp; notasi</h4><p>*Strong heredity* menyatakan interaksi $AB$ hanya dimasukkan ke model jika kedua efek induk $A$ dan $B$ juga signifikan; *weak heredity* mensyaratkan minimal salah satu induk signifikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyederhanaan: jika $A$ dan $B$ tidak signifikan dan $AB$ tidak signifikan, keluarkan ketiganya. Namun jika $AB$ signifikan secara statistik, pertahankan suku $A$ dan $B$ di dalam model prediksi meskipun $p$-value keduanya sedikit di atas 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model pembubutan menghasilkan $p(v_c)=0{,}002$, $p(f)=0{,}080$, dan $p(v_c \cdot f)=0{,}012$. Berdasarkan prinsip hierarki kuat, faktor $f$ tidak boleh dibuang dari model karena interaksi $v_c \cdot f$ signifikan. Latihan: sebutkan mengapa interaksi 4 faktor ($ABCD$) jarang dipertahankan pada proses pemesinan awal. Jawaban: sesuai *effect hierarchy*, interaksi orde sangat tinggi umumnya kecil dan sering kali seukuran galat acak.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian *strong heredity* kadang terjadi pada sistem kimia atau kontrol dengan titik setimbang simetris. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman seleksi model pada Bab 11, 13, dan 15.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi Relatif Faktorial Penuh versus OFAT pada k Faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengali efisiensi faktorial yang semakin membesar seiring bertambahnya jumlah faktor $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan presisi per run antara desain faktorial penuh dan OFAT untuk $k=2, 3, 4$ faktor.</p>
  <h4>Poin bahasan</h4><p>Varians estimasi efek utama pada faktorial $2^k$; kebutuhan run OFAT untuk menyamai presisi varians tersebut; bonus informasi interaksi tanpa biaya tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada desain faktorial dua level dengan total $N$ run, tiap efek utama membandingkan rata-rata dari $N/2$ run tinggi melawan $N/2$ run rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Varians estimasi efek utama faktorial adalah $Var(\hat{E}_{fact}) = \frac{4\sigma^2}{N}$. Untuk menyamai presisi tersebut tanpa mengestimasi interaksi, OFAT membutuhkan proporsi run sekitar $(k+1)/2$ kali lebih banyak dibanding faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $k=3$ faktor dua level ($N=8$ run faktorial): tiap efek utama memakai 4 run rendah dan 4 run tinggi sehingga $Var(\hat{E})=\sigma^2/2$. OFAT memerlukan 1 run baseline + 3 faktor $\times$ 1 arah = 4 kombinasi dasar, tetapi harus diulang 4 kali (16 run) agar presisi variansnya menyamai 8 run faktorial. Latihan: hitung rasio efisiensi $(k+1)/2$ untuk $k=5$ faktor. Jawaban: $(5+1)/2 = 3{,}0$ kali lebih efisien memakai faktorial.</p>
  <h4>Batas Cakupan</h4><p>Untuk $k \ge 5$, faktorial penuh menjadi besar sehingga tim beralih ke desain fraksional di Bab 13. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Memperkuat argumen Bab 1A dengan rumus varians eksplisit.</p>
  </details>
  <details>
  <summary><h3>D. Faktorial Campuran (Multi-Level) dan Strategi Kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Mengakomodasi faktor kualitatif tiga kategori bersama faktor kuantitatif dua level dalam satu desain utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah total run $N = n \prod a_i$ untuk desain faktorial campuran dan mengenali batasan anggarannya.</p>
  <h4>Poin bahasan</h4><p>Desain $2 \times 3$, $3 \times 4$, dan $2^2 \times 3$; alokasi replikasi minimum; pertimbangan menaikkan jumlah run vs memisahkan menjadi dua eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain faktorial campuran memiliki faktor dengan jumlah level berbeda, misalnya faktor $A$ memiliki $a$ level dan faktor $B$ memiliki $b$ level ($a \ne b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total run desain faktorial campuran penuh dengan $n$ replikasi per sel adalah $N = n \cdot a \cdot b \cdot c \cdots$. Derajat bebas interaksi dua faktor $AB$ adalah $(a-1)(b-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim menguji 3 jenis sisipan pahat (A, B, C) pada 2 kecepatan potong (120, 180 m/min) dan 2 gerak makan (0,10; 0,20 mm/rev) dengan $n=2$ replikasi. Total run adalah $N = 2 \times 3 \times 2 \times 2 = 24$ run. Derajat bebas galat $df_E = 12(2-1)=12$. Latihan: hitung jumlah run bila jenis sisipan ditambah menjadi 4 dan gerak makan menjadi 3 level dengan $n=2$. Jawaban: $N = 2 \times 4 \times 2 \times 3 = 48$ run.</p>
  <h4>Batas Cakupan</h4><p>Faktorial fraksional tingkat campuran (*mixed-level*) tidak dibahas mendalam di buku ini. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks sebelum ANOVA dua arah dengan $a \times b$ level di Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sederhana Saat Replikasi Hanya Satu per Sel</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi darurat ketika $n=1$ per sel sehingga derajat bebas galat murni bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan desain tanpa replikasi dan menerapkan solusi penggabungan interaksi orde tinggi ke dalam galat.</p>
  <h4>Poin bahasan</h4><p>Mengapa $df_E = ab(n-1) = 0$ saat $n=1$; strategi *pooling* suku interaksi ke galat; risiko bias jika interaksi ternyata nyata; alternatif plot normal efek untuk desain $2^k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan (*pooling*) adalah tindakan memindahkan jumlah kuadrat interaksi yang diyakini mendekati nol ke dalam suku galat $SS_E$ guna memperoleh $df_E$ positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satu desain $a \times b$ hanya memiliki $n=1$, maka $df_T = ab-1 = (a-1)+(b-1)+(a-1)(b-1)$. Dengan mengasumsikan interaksi $AB$ nol, diperoleh $MS_E = MS_{AB}$ dengan $df_E=(a-1)(b-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen $3 \times 4$ tanpa replikasi ($N=12$) tidak punya $SS_E$ murni. Bila diasumsikan interaksi jenis pahat dan lot baja tidak ada, $SS_{AB}$ dipakai sebagai penaksir galat dengan $df_E = 2\times 3 = 6$ (struktur persis sama dengan RCBD). Latihan: sebutkan bahaya utama memakai $MS_{AB}$ sebagai penaksir galat bila interaksi sebenarnya besar. Jawaban: $MS_E$ membengkak sehingga efek utama $A$ dan $B$ tampak tidak signifikan (negatif palsu).</p>
  <h4>Batas Cakupan</h4><p>Untuk desain $2^k$ tanpa replikasi, metode grafik yang lebih aman adalah plot normal efek (Bab 11). Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke ANOVA dua arah dengan replikasi di Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Analisis Varians Dua Arah dengan Replikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan model linear lengkap, perhitungan jumlah kuadrat, tabel ANOVA dua arah dengan interaksi, dan urutan pengambilan keputusan yang benar.</p>
  <details>
  <summary><h3>A. Model Linear Dua Arah dengan Suku Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan model efek tetap lengkap dengan efek utama $A$, efek utama $B$, interaksi $AB$, dan galat murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komponen efek utama dan interaksi dalam model $y_{ijk} = \mu + \tau_i + \beta_j + (\tau\beta)_{ij} + \varepsilon_{ijk}$.</p>
  <h4>Poin bahasan</h4><p>Kendala jumlah nol pada seluruh parameter efek tetap; dekomposisi empat suku kuadrat; peran replikasi $n \ge 2$ untuk memisahkan $SS_{AB}$ dari $SS_E$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a$ level faktor $A$, $b$ level faktor $B$, $n$ replikasi per sel, total $N=abn$; $(\tau\beta)_{ij}$ adalah efek interaksi pada kombinasi $(i,j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dekomposisi kuadrat: $SS_T = SS_A + SS_B + SS_{AB} + SS_E$. Khususnya, $SS_{AB} = n\sum_{i=1}^a \sum_{j=1}^b (\bar{y}_{ij.} - \bar{y}_{i..} - \bar{y}_{.j.} + \bar{y}_{...})^2$ dan $SS_E = \sum\sum\sum (y_{ijk}-\bar{y}_{ij.})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 2 kecepatan potong ($a=2$) dan 3 jenis cairan pendingin ($b=3$) dengan $n=3$ poros per sel ($N=18$). Diperoleh $SS_A=0{,}480$, $SS_B=0{,}620$, $SS_{AB}=0{,}360$, dan $SS_E=0{,}240$. Latihan: hitung $SS_T$ dan verifikasi seluruh derajat bebasnya. Jawaban: $SS_T = 1{,}700$; $df_A=1, df_B=2, df_{AB}=2, df_E=12$, total $df_T=17$ ($N-1=17$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model campuran (*mixed model*) di mana satu faktor acak (lihat Bab 17). Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Dasar penyusunan tabel ANOVA pada Bab 9B.</p>
  </details>
  <details>
  <summary><h3>B. Tabel ANOVA Dua Arah dan Tiga Hipotesis Uji-F</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tiga uji-$F$ serentak beserta urutan pembacaan yang dimulai dari baris interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA dua arah lengkap dan menguji hipotesis interaksi serta efek utama secara benar.</p>
  <h4>Poin bahasan</h4><p>Kolom tabel untuk $A, B, AB$, Galat, Total; distribusi $F$ untuk ketiga hipotesis; aturan wajib memeriksa $F_{AB}$ terlebih dahulu sebelum menafsirkan $F_A$ dan $F_B$.</p>
  <h4>Definisi &amp; notasi</h4><p>$MS_A=SS_A/(a-1)$, $MS_B=SS_B/(b-1)$, $MS_{AB}=SS_{AB}/[(a-1)(b-1)]$, dan $MS_E=SS_E/[ab(n-1)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketiga statistik uji: $F_A = MS_A/MS_E$, $F_B = MS_B/MS_E$, dan $F_{AB} = MS_{AB}/MS_E$, dibandingkan dengan kuantil kritis $F_{\alpha; df, ab(n-1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Bab 9A ($MS_A=0{,}480, MS_B=0{,}310, MS_{AB}=0{,}180, MS_E=0{,}020, df_E=12$): didapat $F_A=24{,}00$ ($F_{0{,}05;1,12}=4{,}75$), $F_B=15{,}50$ ($F_{0{,}05;2,12}=3{,}89$), dan $F_{AB}=9{,}00$ ($F_{0{,}05;2,12}=3{,}89$). Ketiga hipotesis nol ditolak pada $\alpha=0{,}05$. Latihan: mengapa analisis tidak boleh langsung menyatakan pendingin 3 terbaik hanya dari rata-rata marginal $\bar{y}_{.3.}$? Jawaban: karena interaksi $AB$ signifikan, keunggulan pendingin bergantung pada level kecepatan potong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ANOVA tiga arah secara penuh. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke analisis *simple effects* di Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan rata-rata utama $A$ secara terpisah padahal uji interaksi $F_{AB}$ signifikan kuat.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Efek Sederhana (Simple Effects) dan Perbandingan Sel</h3></summary>
  <p><strong>Catatan:</strong> Membedah interaksi signifikan dengan menguji perbedaan faktor $B$ di setiap level tetap faktor $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji *simple effects* dan Tukey HSD pada rata-rata sel $\bar{y}_{ij.}$ saat interaksi $AB$ signifikan.</p>
  <h4>Poin bahasan</h4><p>Definisi *simple effect* vs *main effect*; penerapan Tukey HSD pada seluruh $ab$ sel atau di dalam satu irisan level; pemilihan kombinasi pemenang untuk lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek sederhana faktor $B$ pada level $i$ dari faktor $A$ adalah perbandingan antar-$\bar{y}_{ij.}$ dengan indeks $i$ dikunci konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang Tukey HSD untuk membandingkan dua rata-rata sel dari total $ab$ sel (atau subset irisan): $T_\alpha = q_{\alpha}(ab, df_E)\sqrt{\frac{MS_E}{n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 9B ($a=2, b=3, ab=6, n=3, df_E=12, MS_E=0{,}020$), $q_{0{,}05}(6, 12)=4{,}75$. Ambang Tukey sel adalah $T_{0{,}05}=4{,}75\sqrt{0{,}020/3}=0{,}388\,\mu$m. Jika pada $v_c=180$ m/min pendingin 3 memberi rata-rata $1{,}10\,\mu$m dibanding pendingin 1 ($1{,}75\,\mu$m), selisih 0,65 melampaui 0,388 sehingga signifikan. Latihan: sebutkan syarat agar perbandingan marginal faktor $A$ dan $B$ boleh dilakukan langsung tanpa perbandingan sel. Jawaban: interaksi $AB$ tidak signifikan secara statistik maupun praktis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian Bonferroni lintas banyak irisan terpisah. Rujukan: [S-1], [S-6].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung metode Tukey HSD dari Bab 6C.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Residu pada Model Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan varians seragam di seluruh $ab$ sel kombinasi perlakuan, bukan hanya pada satu margin faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa residu $e_{ijk} = y_{ijk} - \bar{y}_{ij.}$ pada seluruh sel guna mendeteksi heteroskedastisitas atau pencilan tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Pola residu vs nilai terprediksi sel; uji Levene lintas $ab$ sel; dampak satu sel dengan varians ekstrem terhadap validitas $F_{AB}$; koreksi transformasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu dalam sel adalah $e_{ijk} = y_{ijk} - \bar{y}_{ij.}$, sehingga pada $n=3$ terdapat 3 residu yang berjumlah tepat nol di setiap sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek homoskedastisitas dengan membandingkan $s_{max}/s_{min}$ lintas $ab$ sel atau uji Levene berbasis median (Brown-Forsythe) dengan $df_1 = ab-1$ dan $df_2 = N-ab$.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sel ($v_c=180$, pendingin 1) mengalami getaran ringan sehingga $s=0{,}31\,\mu$m sementara lima sel lain memiliki $s$ antara 0,10 dan 0,14 $\mu$m. Rasio $s_{max}/s_{min}=3{,}1$ memperingatkan bahwa satu kondisi operasi tidak stabil dan memerlukan pengecekan mekanis sebelum memercayai tabel ANOVA. Latihan: apa yang terjadi pada $p$-value jika satu sel berpencilan besar dibiarkan tanpa diperiksa? Jawaban: $MS_E$ membengkak sehingga efek nyata bisa tertutup (negatif palsu).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode *weighted least squares* secara matematis. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyambung diagnostik residu Bab 6A ke struktur faktorial.</p>
  </details>
  <details>
  <summary><h3>E. Desain Dua Arah Tidak Seimbang (Type I vs Type III SS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa urutan variabel di perangkat lunak statistik mengubah hasil ANOVA saat ukuran sel $n_{ij}$ tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Type I (*sequential*) dan Type III (*adjusted*) *sums of squares* dan memilih opsi yang tepat pada data tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Penyebab hilangnya ortogonalitas ketika $n_{ij}$ berbeda; perbedaan rumus Type I vs Type III SS; bahaya mengabaikan pilihan perangkat lunak default; rekomendasi desain seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Type I SS menghitung tambahan variasi berurutan sesuai urutan input variabel; Type III SS mengevaluasi kontribusi tiap suku setelah seluruh suku lain masuk model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model dua arah tidak seimbang, uji interaksi $AB$ sama pada Type I dan Type III ($R(AB \mid A, B)$), tetapi efek utama berbeda: Type III selalu memakai $R(A \mid B, AB)$ dan $R(B \mid A, AB)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data bubut dengan $n_{ij}$ bervariasi antara 2 dan 4, keluaran Type I memberi $p(A)=0{,}018$ jika $A$ dimasukkan dulu, namun $p(A)=0{,}064$ jika $B$ dimasukkan dulu. Keluaran Type III memberi nilai konsisten $p(A)=0{,}051$ terlepas dari urutan penulisan. Latihan: jenis SS apa yang identik dengan rumus ANOVA klasik ketika seluruh sel memiliki $n_{ij}$ sama? Jawaban: Type I, II, dan III seluruhnya identik pada desain seimbang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontras parametrik Type IV untuk sel kosong (*missing cells*). Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke matriks ortogonal faktorial $2^k$ di Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Desain Faktorial Penuh Dua Level (2^k)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan tulang punggung DOE industri: matriks tanda Yates, notasi kontras ortogonal, serta sifat simetris desain $2^2$, $2^3$, dan $2^4$.</p>
  <details>
  <summary><h3>A. Struktur Matriks Desain 2^2 dan Notasi Standar Yates</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan notasi perlakuan `(1), a, b, ab` dan aturan pengurutan standar Yates yang dipakai semua perangkat lunak DOE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun matriks tanda lengkap desain $2^2$ dan mengonversinya antara notasi terkode $(-1, +1)$ dan notasi Yates.</p>
  <h4>Poin bahasan</h4><p>Empat kombinasi perlakuan dasar: `(1), a, b, ab`; kolom interaksi $AB = A \cdot B$; sifat ortogonalitas antar-kolom; jumlah run $n \cdot 2^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi Yates memakai huruf kecil untuk faktor di level tinggi ($+1$) dan mengosongkan huruf untuk level rendah ($-1$); `(1)` menandakan seluruh faktor di level rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap pasangan kolom berbeda $c_u, c_v$ pada matriks tanda $2^k$, hasil kali dalam memenuhi $\sum_{r=1}^{2^k} c_{ur} c_{vr} = 0$ dan $\sum c_{ur}^2 = 2^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^2$ ($A=v_c, B=f$): baris `(1)` memiliki tanda $(-,-,+)$, `a` $(+,-,-)$, `b` $(-,+,-)$, `ab` $(+,+,+)$. Cek ortogonalitas kolom $A$ dan $AB$: $(-1)(+1)+(+1)(-1)+(-1)(-1)+(+1)(+1) = -1-1+1+1 = 0$. Latihan: tuliskan notasi Yates dan tanda kolom interaksi $ABC$ untuk run dengan $A=+1, B=-1, C=+1$. Jawaban: notasi Yates `ac`; tanda $ABC = (+1)(-1)(+1) = -1$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perluasan ke kelengkungan kuadratik dilakukan di Bab 12 dan Bab 16. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar algoritma kontras efek di Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi ke Desain 2^3 dan Visualisasi Kubus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan geometri kubus tiga dimensi untuk menafsirkan 8 sudut ruang eksperimen, efek utama, dan interaksi tiga arah $ABC$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun matriks 8 run standar untuk $2^3$ dan memetakan seluruh 7 efek (3 utama, 3 dua-faktor, 1 tiga-faktor).</p>
  <h4>Poin bahasan</h4><p>Delapan sudut kubus `(1), a, b, ab, c, ac, bc, abc`; pembentukan kolom $AB, AC, BC, ABC$; interpretasi geometris bidang muka kubus sebagai rata-rata efek utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain $2^3$ memiliki $2^3 = 8$ titik perlakuan dan $2^3 - 1 = 7$ derajat bebas perlakuan yang terbagi menjadi 3 efek utama, 3 interaksi dua faktor, dan 1 interaksi tiga faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perkalian tanda: $AB = A \cdot B$, $AC = A \cdot C$, $BC = B \cdot C$, dan $ABC = A \cdot B \cdot C$ baris demi baris. Setiap kolom memiliki tepat empat tanda $+1$ dan empat tanda $-1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pembubutan AISI 4140 dengan $A=v_c$, $B=f$, dan $C=a_p$, efek utama $v_c$ membandingkan rata-rata 4 titik di sisi kanan kubus (`a, ab, ac, abc`) dengan 4 titik di sisi kiri kubus (`(1), b, c, bc`). Latihan: sebutkan 4 titik sudut yang menyusun sisi atas kubus tempat kedalaman potong $a_p$ bernilai tinggi ($+1$). Jawaban: `c, ac, bc, abc`.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemblokan kubus menjadi dua setengah bagian di subbab ini (lihat Bab 12). Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh utama perhitungan numerik pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Desain 2^4 dan Pertumbuhan Eksponensial Jumlah Run</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa desain faktorial penuh menjadi mahal saat $k \ge 4$ dan bagaimana interaksi orde tinggi mendominasi derajat bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komposisi derajat bebas pada $2^4$ dan $2^5$ untuk menilai urgensi transisi ke desain fraksional.</p>
  <h4>Poin bahasan</h4><p>Rincian 15 derajat bebas pada $2^4$ (4 utama, 6 dua-faktor, 4 tiga-faktor, 1 empat-faktor); beban 31 derajat bebas pada $2^5$; rasio informasi efektif terhadap biaya run.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah suku interaksi orde-$m$ dalam desain $2^k$ adalah koefisien binomial $\binom{k}{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas total derajat bebas perlakuan: $\sum_{m=1}^k \binom{k}{m} = 2^k - 1$. Pada $k=5$, hanya 5 dari 31 (16%) yang berupa efek utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^4$ (16 run tanpa replikasi): 4 efek utama + 6 interaksi dua faktor = 10 derajat bebas (67%), sedangkan 5 derajat bebas sisanya (33%) adalah interaksi 3 dan 4 faktor yang sering kecil. Latihan: hitung berapa jumlah interaksi dua faktor dan berapa persen sisa interaksi orde $\ge 3$ pada $2^5$ (32 run). Jawaban: $\binom{5}{2}=10$ interaksi dua faktor; interaksi orde $\ge 3$ sebanyak $31 - 5 - 10 = 16$ buah (51,6%).</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan $2^4$ atau $2^5$ menjadi setengah atau seperempat fraksi dibahas di Bab 13. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Motivasi langsung untuk desain fraksional $2^{k-p}$ di Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Proyeksi Desain 2^k ke Ruang Berdimensi Lebih Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keuntungan tersembunyi ketika satu atau lebih faktor ternyata tidak signifikan: desain otomatis menjadi ter-replikasi!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat proyeksi geometris desain $2^k$ yang menciptakan replikasi gratis saat faktor tak aktif dibuang.</p>
  <h4>Poin bahasan</h4><p>Proyeksi $2^3 \rightarrow 2^2$ dengan $n=2$ replikasi; proyeksi $2^4 \rightarrow 2^3$ atau $2^2$ dengan $n=4$ replikasi; penguatan daya uji estimasi galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi faktorial terjadi ketika $r$ faktor tak aktif dihapus dari model sehingga $2^k$ titik terpetakan menjadi desain $2^{k-r}$ penuh dengan $2^r$ replikasi per sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $r$ dari $k$ faktor dibuang, jumlah replikasi per titik pada desain terproyeksi menjadi $n_{proj} = 2^r$ dan derajat bebas galat murni dari replikasi proyeksi menjadi $df_E = 2^{k-r}(2^r - 1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah $2^3$ tanpa replikasi (8 run) menguji $v_c, f, a_p$. Ternyata kedalaman potong $a_p$ tidak berpengaruh sama sekali. Menghapus $a_p$ memproyeksikan kubus ke bujur sangkar $2^2$ ($v_c, f$) dengan $n=2$ replikasi penuh per sudut dan $df_E = 4(2-1)=4$. Latihan: berapa replikasi gratis yang didapat bila 2 faktor tak aktif dibuang dari desain $2^4$ (16 run)? Jawaban: $2^2 = 4$ replikasi per titik pada desain $2^2$.</p>
  <h4>Batas Cakupan</h4><p>Pada desain fraksional $2^{k-p}$, proyeksi penuh hanya berlaku hingga dimensi tertentu sesuai resolusi (Bab 13). Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyambung prinsip *sparsity* (Bab 8B) dengan estimasi galat pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Replikasi Penuh versus Pengukuran Duplikat di Desain 2^k</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak penambahan replikasi penuh pada varians efek dan keputusan anggaran untuk $2^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan presisi dan biaya antara satu kali $2^3$ (8 run) dengan dua kali replikasi penuh $2^3$ (16 run).</p>
  <h4>Poin bahasan</h4><p>Varians efek $4\sigma^2/(n 2^k)$; perbandingan 1 replikasi vs 2 replikasi vs titik pusat; batas keputusan anggaran di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$n$ adalah jumlah replikasi penuh desain $2^k$; total run $N = n 2^k$; derajat bebas galat $df_E = 2^k(n-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat baku setiap efek utama maupun interaksi adalah $SE(\hat{E}) = \frac{2\sigma}{\sqrt{N}}$. Menggandakan replikasi menurunkan $SE$ sebesar faktor $1/\sqrt{2} \approx 0{,}707$ (turun 29,3%).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^3$ dengan $\sigma=0{,}10\,\mu$m: untuk $n=1$ ($N=8$), $SE(\hat{E})=0{,}20/\sqrt{8}=0{,}0707\,\mu$m. Untuk $n=2$ ($N=16$), $SE(\hat{E})=0{,}20/4=0{,}0500\,\mu$m sekaligus memberi $df_E=8$. Latihan: hitung $SE(\hat{E})$ untuk $2^2$ dengan $n=4$ replikasi ($N=16$). Jawaban: sama persis $0{,}0500\,\mu$m karena total $N=16$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian *subsampling* alat ukur dari Bab 2C. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan varians efek dan uji-$t$ di Bab 11.</p>
  </details>
  <details>
  <summary><h3>F. Alokasi Anggaran Run dan Urutan Acak Terblok pada 2^k</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan matriks $2^k$ yang rapi di atas kertas menjadi jadwal mesin yang tahan perubahan shift dan keterbatasan jam produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal eksekusi $2^k$ berdasarkan biaya per run, waktu *changeover*, dan pembatasan acak ketika satu faktor membutuhkan pergantian alat lama.</p>
  <h4>Poin bahasan</h4><p>Perhitungan total jam mesin termasuk *setup* antar-run; pembedaan pengacakan penuh (*completely randomized*) vs pengelompokan shift; catatan penyimpangan eksekusi (*deviation log*); keputusan menambah titik pusat alih-alih menggandakan seluruh sudut kubus.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya eksperimen total $C_{total} = N \cdot c_{run} + n_{setup} \cdot c_{setup}$, di mana $c_{run}$ adalah biaya uji per kombinasi dan $c_{setup}$ biaya penyetelan ulang antar-level faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2^3$ ($N=8$) dibanding $2^3$ dengan 4 titik pusat ($N=12$) dan $2^3$ replikasi penuh ($N=16$): rasio penambahan biaya adalah $(12-8)/8 = 50\%$ untuk titik pusat vs $(16-8)/8 = 100\%$ untuk replikasi penuh, sementara titik pusat sudah memberi $df_{PE} = 3$ untuk estimasi galat murni sekaligus 1 derajat bebas uji kelengkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu run pembubutan memakan 12 menit (Rp150.000) dan setiap pergantian kecepatan potong memakan waktu 8 menit (Rp100.000). Pada $2^3$ satu replikasi acak penuh dengan 4 pergantian kecepatan, biaya = $8(150.000)+4(100.000) = \text{Rp}1.600.000$. Menambah 4 titik pusat ($N=12$) menambah biaya menjadi Rp2.300.000 tanpa harus menggandakan ke 16 run (Rp3.200.000). Latihan: mengapa menghilangkan pengacakan sepenuhnya demi nol biaya *changeover* berisiko merusak estimasi efek utama? Jawaban: perubahan suhu ruang atau keausan pahat sepanjang shift akan bercampur sempurna (*confounded*) dengan level faktor yang tidak diacak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma D-optimal untuk pengacakan terbatas ekstrem; kasus faktor sangat sulit diubah dilanjutkan pada desain *split-plot* di Bab 17E. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjembatani perencanaan lembar eksekusi Bab 3D dengan desain titik pusat dan pemblokan Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Estimasi Efek, Plot Normal, dan Pemisahan Sinyal pada 2^k</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah respons hasil desain $2^k$ menjadi estimasi efek, jumlah kuadrat 1 derajat bebas, koefisien regresi, dan identifikasi efek aktif tanpa replikasi melalui plot normal dan metode Lenth.</p>
  <details>
  <summary><h3>A. Perhitungan Efek dan Jumlah Kuadrat Kontras untuk Setiap Suku</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesederhanaan aritmetika ortogonal untuk menghitung seluruh efek dan $SS$ dari desain $2^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek faktor $\hat{E}$, koefisien regresi $\hat{\beta}$, dan jumlah kuadrat $SS$ dari total perlakuan pada desain $2^3$.</p>
  <h4>Poin bahasan</h4><p>Rumus kontras; hubungan pasti $\hat{\beta} = \hat{E}/2$; rumus $SS = (\text{Kontras})^2 / (n 2^k)$; verifikasi total $SS$ terhadap $SS_T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras efek $C_j = \sum_{r=1}^{2^k} c_{jr} Y_r$, dengan $Y_r$ jumlah seluruh $n$ pengamatan pada titik perlakuan ke-$r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi efek: $\hat{E}_j = \frac{C_j}{n 2^{k-1}}$. Koefisien regresi terkode: $\hat{\beta}_j = \hat{E}_j / 2$. Jumlah kuadrat ($df=1$): $SS_j = \frac{C_j^2}{n 2^k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^3$ ($n=1, N=8$), total $R_a$ ($\mu$m): `(1)=1,80; a=1,50; b=2,90; ab=2,40; c=1,90; ac=1,55; bc=3,00; abc=2,45`. Kontras $A = (1{,}50+2{,}40+1{,}55+2{,}45)-(1{,}80+2{,}90+1{,}90+3{,}00) = 7{,}90 - 9{,}60 = -1{,}70$. Maka $\hat{E}_A = -1{,}70/4 = -0{,}425\,\mu$m, $\hat{\beta}_A = -0{,}2125$, dan $SS_A = (-1{,}70)^2/8 = 0{,}36125$. Latihan: hitung kontras, efek, dan $SS$ untuk faktor $B$ ($f$). Jawaban: $B^+ = 2{,}90+2{,}40+3{,}00+2{,}45=10{,}75$; $B^- = 1{,}80+1{,}50+1{,}90+1{,}55=6{,}75$; $C_B=+4{,}00$; $\hat{E}_B=+1{,}00\,\mu$m; $SS_B=16/8=2{,}000$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengasumsikan desain seimbang dan ortogonal sempurna. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyusun daftar 7 efek yang akan disaring pada Bab 11B dan 11C.</p>
  </details>
  <details>
  <summary><h3>B. Plot Probabilitas Normal dan Half-Normal Efek (Desain Tanpa Replikasi)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sinyal aktif dari derau acak secara grafis ketika $n=1$ dan $df_E=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan plot probabilitas normal dan *half-normal* efek untuk memilih faktor signifikan pada desain $2^k$ tanpa replikasi.</p>
  <h4>Poin bahasan</h4><p>Logika distribusi normal bagi efek tak aktif; perbedaan plot normal (bertanda) vs *half-normal* (nilai mutlak); identifikasi titik keluar garis; pembentukan model awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah faktor benar-benar tak aktif ($E_j = 0$), maka estimasinya mengikuti $N(0, 4\sigma^2/N)$ sehingga seluruh efek tak aktif jatuh mendekati satu garis lurus melalui nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan $m=2^k-1$ efek dari terkecil ke terbesar, hitung posisi probabilitas plot $p_i = (i - 0{,}5)/m$, lalu plot $\hat{E}_{(i)}$ terhadap $z_{p_i}$ (normal) atau $|\hat{E}|_{(i)}$ terhadap kuantil *half-normal*.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Bab 11A, efek utama $B$ ($+1{,}00$) dan $A$ ($-0{,}425$) serta interaksi $AB$ ($-0{,}125$) menjauh dari kumpulan efek $C, AC, BC, ABC$ yang berkerumun dekat nol. Efek kecil tersebut digabung sebagai galat untuk menguji ulang dengan ANOVA. Latihan: mengapa plot *half-normal* sering lebih mudah dibaca pada $2^3$? Jawaban: nilai mutlak melipat kedua ekor sehingga garis panduan berawal tepat dari titik $(0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Bersifat visual/heuristik; kombinasikan dengan metode Lenth (Bab 11C) untuk ambang objektif. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Solusi analitis dari masalah $df_E=0$ pada Bab 8E.</p>
  </details>
  <details>
  <summary><h3>C. Metode Lenth dan Pseudo Standard Error (PSE)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan uji kuantitatif formal bagi desain faktorial tanpa replikasi berdasarkan median efek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *Pseudo Standard Error* (PSE) Lenth dan *Margin of Error* (ME) guna menyaring efek aktif secara objektif.</p>
  <h4>Poin bahasan</h4><p>Definisi $s_0 = 1{,}5 \cdot \text{median}|\hat{E}_j|$; pemotongan efek ekstrem di atas $2{,}5 s_0$; perhitungan PSE dan batas ME vs SME; keterbatasan bila lebih dari separuh efek aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>PSE Lenth adalah taksiran simpangan baku efek yang tahan (*robust*) terhadap adanya beberapa efek aktif besar pada desain tak tereplikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) $s_0 = 1{,}5 \cdot \text{median}|\hat{E}_j|$; (2) buang efek dengan $|\hat{E}_j|$ lebih dari $2{,}5 s_0$; (3) $PSE = 1{,}5 \cdot \text{median}$ dari efek yang tersisa; (4) batas signifikansi tunggal $ME = t_{0{,}975, m/3} \cdot PSE$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal 7 nilai $|\hat{E}_j|$ terurut: 0,01; 0,02; 0,03; 0,05; 0,12; 0,43; 1,00. Median $=0{,}05$, sehingga $s_0=1{,}5(0{,}05)=0{,}075$ dan batas $2{,}5 s_0=0{,}1875$. Buang 0,43 dan 1,00; sisa 5 nilai bermedian 0,03 sehingga $PSE=1{,}5(0{,}03)=0{,}045$. Dengan $df=7/3\approx 2{,}33$ ($t_{0{,}975}\approx 3{,}76$), didapat $ME \approx 0{,}169$, sehingga $A$ (0,43) dan $B$ (1,00) dinyatakan aktif. Latihan: kapan metode Lenth gagal? Jawaban: bila prinsip *effect sparsity* dilanggar (lebih dari 50% efek benar-benar aktif).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji-$F$ berbasis replikasi sejati atau titik pusat bila anggaran tersedia. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Melengkapi plot normal efek Bab 11B dan sering dipakai di desain fraksional Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Konversi ke Model Regresi Terkode dan Prediksi Titik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan efek signifikan ke persamaan prediksi sederhana yang langsung siap dipakai engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan regresi terkode $\hat{y}$ dari efek aktif dan menggunakannya untuk memprediksi respons di dalam kubus desain.</p>
  <h4>Poin bahasan</h4><p>Intersep $\hat{\beta}_0 = \bar{y}_{...}$; koefisien efek $\hat{\beta}_j = \hat{E}_j/2$; konversi koefisien terkode ke satuan asli; cek residu model tereduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk model $2^2$ dengan interaksi: $\hat{y} = \hat{\beta}_0 + \hat{\beta}_A x_1 + \hat{\beta}_B x_2 + \hat{\beta}_{AB} x_1 x_2$, dengan $x_1, x_2 \in [-1, +1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan cepat intersep dari total seluruh $N$ run: $\hat{\beta}_0 = \frac{1}{N}\sum y_r$. Untuk setiap kombinasi sudut $(x_1, x_2)$, hitung prediksi $\hat{y}$ lalu residu $e_r = y_r - \hat{y}_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Bab 11A, $\bar{y}_{...} = (7{,}90+9{,}60)/8 = 2{,}1875\,\mu$m, $\hat{\beta}_A=-0{,}2125$, dan $\hat{\beta}_B=+0{,}5000$. Model utama: $\hat{y} = 2{,}1875 - 0{,}2125 x_1 + 0{,}5000 x_2$. Pada $x_1=+1, x_2=-1$ (`a`), prediksi adalah $2{,}1875 - 0{,}2125 - 0{,}5000 = 1{,}475\,\mu$m (aktual 1,50 $\mu$m, residu $+0{,}025\,\mu$m). Latihan: hitung prediksi untuk `b` ($x_1=-1, x_2=+1$). Jawaban: $2{,}1875+0{,}2125+0{,}5000=2{,}900\,\mu$m.</p>
  <h4>Batas Cakupan</h4><p>Model ini linear dan tidak berlaku jika uji titik pusat (Bab 12) menunjukkan kelengkungan kuat. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk khusus model regresi umum di Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Pareto Efek Terstandar dan Pengambilan Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil statistik dalam visualisasi yang langsung dipahami manajemen pabrik dan operator lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram Pareto nilai $|t|$ atau efek terstandar beserta garis batas kritis $\alpha=0{,}05$ untuk komunikasi rekayasa.</p>
  <h4>Poin bahasan</h4><p>Urutan batang dari efek terbesar ke terkecil; garis referensi kritis $t_{\alpha/2, df_E}$; penekanan bahwa diagram Pareto tidak memperlihatkan arah tanda positif/negatif efek.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik $t$ efek untuk setiap suku adalah $t_j = \hat{E}_j / SE(\hat{E})$, dengan $SE(\hat{E}) = \sqrt{4 MS_E / N}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suku dianggap signifikan secara statistik apabila batang $|t_j|$ melewati garis vertikal $t_{\alpha/2, df_E}$. Untuk arah optimasi, selalu sandingkan diagram Pareto dengan *main effects plot*.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari model tereduksi Bab 11A dengan $MS_E=0{,}0025$ ($df_E=4$), $SE(\hat{E})=\sqrt{4(0{,}0025)/8}=0{,}0354$. Nilai $|t_B|=1{,}00/0{,}0354=28{,}2$ dan $|t_A|=0{,}425/0{,}0354=12{,}0$, keduanya jauh melewati $t_{0{,}025,4}=2{,}776$. Latihan: apa informasi penting yang hilang jika seorang manajer hanya membaca diagram Pareto tanpa plot efek utama? Jawaban: ia tidak tahu apakah menaikkan faktor $A$ memperkecil atau memperbesar nilai $R_a$.</p>
  <h4>Batas Cakupan</h4><p>Diagram Pareto di sini berbeda dengan Pareto cacat frekuensi pada Buku 55 (memakai nilai absolut statistik $t$). Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menutup siklus analisis $2^k$ sebelum pengujian kelengkungan di Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penambahan Titik Pusat dan Pengecekan Kelengkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara paling hemat untuk mendeteksi hubungan non-linear (kelengkungan kuadratik) sekaligus memblokir desain faktorial $2^k$ ke dalam dua shift atau lot baja.</p>
  <details>
  <summary><h3>A. Fungsi Ganda Titik Pusat (Center Points) pada Desain 2^k</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan $n_C$ run di titik $(0, 0, \ldots, 0)$ untuk memperoleh estimasi galat murni sekaligus uji kelengkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek penambahan titik pusat terhadap derajat bebas galat murni tanpa mengganggu estimasi efek utama dan interaksi.</p>
  <h4>Poin bahasan</h4><p>Lokasi titik pusat $x_i = 0$; sifat ortogonalitas tetap terjaga terhadap seluruh kontras linier dan interaksi; estimasi galat murni dari $n_C-1$ derajat bebas; rekomendasi $n_C = 3$ hingga 5.</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{y}_F$ adalah rata-rata dari $n_F$ titik faktorial sudut, dan $\bar{y}_C$ adalah rata-rata dari $n_C$ pengamatan titik pusat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat murni dari titik pusat saja: $SS_{PE} = \sum_{m=1}^{n_C} (y_{C,m} - \bar{y}_C)^2$ dengan $df_{PE} = n_C - 1$ dan $MS_{PE} = SS_{PE}/(n_C-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah desain $2^3$ ($n_F=8$) ditambah $n_C=4$ titik pusat di $(150\,\text{m/min},\; 0{,}15\,\text{mm/rev},\; 1{,}0\,\text{mm})$ dengan hasil $R_a$: 1,92; 1,98; 1,95; dan 1,91 $\mu$m ($\bar{y}_C=1{,}94\,\mu$m). Diperoleh $SS_{PE} = (-0{,}02)^2+(0{,}04)^2+(0{,}01)^2+(-0{,}03)^2 = 0{,}0030$, $df_{PE}=3$, sehingga $MS_{PE}=0{,}0010$. Latihan: hitung ulang apakah efek utama $A$ berubah nilainya setelah 4 titik pusat ditambahkan. Jawaban: tidak berubah sama sekali karena koordinat $x_1=0$ pada seluruh titik pusat.</p>
  <h4>Batas Cakupan</h4><p>Titik pusat hanya dapat mendeteksi *total* kelengkungan ($\sum \beta_{ii}$), bukan memisahkan faktor mana yang melengkung. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat uji kelengkungan (Bab 12B) dan jembatan langsung menuju CCD (Bab 16).</p>
  </details>
  <details>
  <summary><h3>B. Uji-F Kelengkungan (Curvature Test) Satu Derajat Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menguji hipotesis nol bahwa permukaan respons bersifat planar ($H_0: \sum_{i=1}^k \beta_{ii} = 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $SS_{Curv}$ dan statistik $F_{Curv}$ guna memutuskan apakah tim cukup memakai model linear atau wajib melangkah ke RSM.</p>
  <h4>Poin bahasan</h4><p>Derivasi selisih $\bar{y}_F - \bar{y}_C$; rumus $SS_{Curv}$ ($df=1$); interpretasi saat $F_{Curv}$ signifikan vs tidak signifikan; kasus pembatalan kelengkungan berlawanan tanda (*saddle*).</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\bar{y}_F - \bar{y}_C) = \sum_{i=1}^k \beta_{ii}$; apabila seluruh kelengkungan nol, rata-rata titik pusat harus dekat dengan rata-rata sudut kubus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah kuadrat kelengkungan: $SS_{Curv} = \frac{n_F n_C (\bar{y}_F - \bar{y}_C)^2}{n_F + n_C}$ ($df=1$). Uji: $F_{Curv} = SS_{Curv} / MS_{PE}$ dibandingkan dengan $F_{\alpha; 1, n_C-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan Bab 12A ($n_F=8, \bar{y}_F=2{,}1875, n_C=4, \bar{y}_C=1{,}94, MS_{PE}=0{,}0010, df_{PE}=3$): $SS_{Curv} = \frac{8\cdot 4 (0{,}2475)^2}{12} = 0{,}1634$. Maka $F_{Curv} = 0{,}1634 / 0{,}0010 = 163{,}4$, jauh melampaui $F_{0{,}05;1,3}=10{,}13$. Kelengkungan sangat signifikan! Latihan: berapa $SS_{Curv}$ bila $\bar{y}_C=2{,}16$? Jawaban: $\frac{32(0{,}0275)^2}{12} = 0{,}0020$, sehingga $F_{Curv}=2{,}0$ (tidak signifikan).</p>
  <h4>Batas Cakupan</h4><p>Jika $\beta_{11}=+0{,}5$ dan $\beta_{22}=-0{,}5$, jumlahnya nol sehingga uji ini bisa melewatkan kelengkungan pelana (*saddle*). Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Pemicu keputusan untuk memperluas desain menjadi CCD di Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kekurangan Kecocokan (Lack-of-Fit Test)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan galat sisa ($SS_E$) menjadi *pure error* dan *lack-of-fit* untuk menilai kecukupan orde model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan dekomposisi $SS_E = SS_{PE} + SS_{LOF}$ dan menafsirkan uji-$F_{LOF}$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara galat murni (*replikasi*) dan ketidakcocokan model (*lack of fit*); tabel ANOVA yang diperluas; tindakan korektif bila $p$-value LOF kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$SS_{PE}$ mengukur variasi antar-pengulangan pada titik identik; $SS_{LOF} = SS_E - SS_{PE}$ mengukur penyimpangan sistematis rata-rata titik terhadap permukaan model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Statistik uji: $F_{LOF} = \frac{SS_{LOF}/df_{LOF}}{SS_{PE}/df_{PE}}$. Nilai $F_{LOF}$ besar ($p$-value kecil) menunjukkan model linear tidak memadai untuk menjelaskan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu model linear dengan $SS_E=0{,}175$ ($df_E=5$) dan $SS_{PE}=0{,}015$ ($df_{PE}=3$): didapat $SS_{LOF}=0{,}160$ ($df_{LOF}=2$), $MS_{LOF}=0{,}080$, $MS_{PE}=0{,}005$, sehingga $F_{LOF}=16{,}0$ ($F_{0{,}05;2,3}=9{,}55$). Model linear ditolak. Latihan: sebutkan syarat mutlak agar uji *lack-of-fit* dapat dihitung. Jawaban: harus terdapat minimal satu titik dengan replikasi sejati agar $df_{PE}$ minimal 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas uji *lack-of-fit* tanpa replikasi (*nearest-neighbor*). Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali untuk mengevaluasi kecocokan model kuadratik di Bab 15 dan 16.</p>
  </details>
  <details>
  <summary><h3>D. Pemblokan Desain 2^k ke Dalam Dua Blok (Mengorbankan Interaksi Tertinggi)</h3></summary>
  <p><strong>Catatan:</strong> Membagi $2^3$ (8 run) menjadi dua blok berisi 4 run agar sesuai dengan batas satu shift kerja atau ukuran batch bahan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi desain faktorial $2^k$ secara tepat menjadi dua blok dengan membaurkan (*confounding*) efek blok pada interaksi orde tertinggi.</p>
  <h4>Poin bahasan</h4><p>Pemilihan generator pemblokan $ABC$ pada $2^3$ atau $ABCD$ pada $2^4$; daftar perlakuan Blok 1 (tanda $-$) dan Blok 2 (tanda $+$); dampak pada estimasi efek utama dan interaksi 2 faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>*Confounding* terencana dalam pemblokan berarti efek blok disengaja sama dengan tanda satu interaksi orde tertinggi yang dianggap tak penting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2^3$ menjadi 2 blok: gunakan kontras $L = x_1 + x_2 + x_3 \pmod 2$ (atau tanda $ABC$). Blok 1 (tanda $-1$): `(1), ab, ac, bc`; Blok 2 (tanda $+1$): `a, b, c, abc`.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu shift mesin hanya mampu menyelesaikan 4 poros AISI 4140 beserta pengukurannya. Dengan membaurkan $ABC$ ke blok shift pagi dan siang, seluruh 3 efek utama ($A, B, C$) dan 3 interaksi dua faktor ($AB, AC, BC$) tetap bebas penuh dari bias shift! Latihan: periksa apakah kolom efek utama $A$ ortogonal terhadap blok shift pada pembagian di atas. Jawaban: di Blok 1 ada 2 run $A^+$ (`ab, ac`) dan 2 run $A^-$ (`(1), bc`); di Blok 2 juga 2 vs 2, sehingga ortogonal sempurna.</p>
  <h4>Batas Cakupan</h4><p>Pemblokan menjadi 4 blok atau lebih membutuhkan dua generator bebas yang dibahas ringkas di Bab 13. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi matematis generator aljabar bagi desain fraksional di Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Strategis dari Model Linear ke Eksplorasi Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan tim cukup menghentikan eksperimen di desain $2^k$ dan kapan wajib menambah titik aksial (*star points*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat keputusan lanjut/henti (*go/no-go*) setelah memperoleh hasil uji kelengkungan dan uji *lack-of-fit*.</p>
  <h4>Poin bahasan</h4><p>Peta jalan 3 cabang keputusan: (1) linear memadai $\rightarrow$ konfirmasi, (2) tren monoton jauh dari optimum $\rightarrow$ *steepest descent*, (3) kelengkungan signifikan $\rightarrow$ tambah titik aksial CCD.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur penurunan tercuram (*path of steepest descent*) adalah arah pergerakan terkode $\Delta x_i = -\hat{\beta}_i$ untuk meminimalkan respons (seperti $R_a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\hat{y} = \hat{\beta}_0 - 0{,}21 x_1 + 0{,}50 x_2$, langkah pergeseran optimal proporsional terhadap $(-0{,}21,\; +0{,}50)$ ke arah minus untuk meminimasi: arah gerak $(+0{,}21,\; -0{,}50)$ (naikkan $v_c$, turunkan $f$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan AISI 4140, $F_{Curv}=163{,}4$ sangat signifikan sehingga tim tidak melakukan *steepest descent* panjang, melainkan langsung menambah $2k=6$ titik aksial (plus 2 titik pusat tambahan) pada kubus $2^3$ yang sama untuk membentuk desain CCD (total 18 run). Latihan: sebutkan syarat agar titik aksial aman dijalankan di mesin bubut. Jawaban: nilai fisik $X_0 \pm \alpha \Delta X$ tidak melampaui batas aman katalog pahat.</p>
  <h4>Batas Cakupan</h4><p>Detail perhitungan jarak $\alpha$ dan rotabilitas CCD diulas lengkap di Bab 16. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjembatani blok faktorial $2^k$ (Bab 10-12) menuju desain fraksional (Bab 13) dan RSM (Bab 16).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Desain Faktorial Fraksional (2^{k-p}), Aliasing, dan Resolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah teknik paling efisien untuk menapis banyak faktor dengan biaya minimal: pecahan setengah dan seperempat, relasi pendefinisian, struktur alias, serta klasifikasi Resolusi III, IV, dan V.</p>
  <details>
  <summary><h3>A. Konstruksi Setengah Fraksi 2^{3-1} dan Konsep Confounding</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan desain fraksional terkecil dengan $N=4$ run untuk 3 faktor dan harga statistik yang harus dibayar berupa *aliasing*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun desain $2^{3-1}$ dari $2^2$ menggunakan generator $C = AB$ dan menuliskan seluruh pasangan aliasnya.</p>
  <h4>Poin bahasan</h4><p>Fraksi utama (*principal fraction*) $I = +ABC$ vs fraksi komplemen $I = -ABC$; daftar 4 run `(1), ab, ac, bc` vs `a, b, c, abc`; mengapa efek utama $A$ tak terpisahkan dari interaksi $BC$.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi pendefinisian (*defining relation*) $I = ABC$ menyatakan kolom identitas penuh ($+1$ semua); *aliasing* terjadi saat dua kolom desain identik tanda sehingga efek terukur adalah jumlah keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menemukan alias setiap suku, kalikan suku tersebut dengan relasi $I = ABC$ memakai aturan $A^2 = B^2 = C^2 = I$: $A = BC$, $B = AC$, dan $C = AB$. Efek terestimasi ditulis $l_A = A + BC$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan 3 faktor dengan hanya 4 run (`a, b, c, abc`), tim mengestimasi $l_A = -0{,}45\,\mu$m. Angka ini sebenarnya adalah $A + BC$. Jika interaksi $BC$ (gerak makan $\times$ kedalaman potong) ternyata $+0{,}20$, maka efek murni $A$ sebenarnya $-0{,}65$. Latihan: tuliskan struktur alias untuk fraksi komplemen $I = -ABC$. Jawaban: $l_A = A - BC$, $l_B = B - AC$, dan $l_C = C - AB$.</p>
  <h4>Batas Cakupan</h4><p>Desain $2^{3-1}$ hanya direkomendasikan untuk ilustrasi pengantar atau penapisan ekstrem; untuk 3 faktor biasanya jalankan $2^3=8$ penuh. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Dasar aljabar bagi desain Resolusi IV dan V di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Resolusi Desain (III, IV, dan V)</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pemilihan fraksi terbaik melalui panjang kata terpendek dalam relasi pendefinisian (NIST §5.3.3.4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan angka Romawi resolusi sebuah desain $2^{k-p}$ dan memahami efek apa saja yang masih bersih dari *aliasing*.</p>
  <h4>Poin bahasan</h4><p>Resolusi III ($2^{3-1}, 2^{5-2}, 2^{7-4}$); Resolusi IV ($2^{4-1}, 2^{6-2}, 2^{8-3}$); Resolusi V ($2^{5-1}, 2^{8-2}$); tabel pemilihan cepat di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi desain adalah panjang kata terpendek dalam relasi pendefinisian $I = \ldots$ (kecuali $I$ itu sendiri). Makin tinggi resolusi, makin kecil risiko salah tafsir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: (1) Resolusi III: efek utama beralias dengan interaksi 2 faktor; (2) Resolusi IV: efek utama bersih dari interaksi 2 faktor, tetapi interaksi 2 faktor saling beralias; (3) Resolusi V: efek utama dan seluruh interaksi 2 faktor bersih satu sama lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^{4-1}$ dengan generator $D = ABC$, relasi pendefinisian adalah $I = ABCD$ (panjang kata $= 4$, Resolusi IV). Hasilnya: $A=BCD, B=ACD, C=ABD, D=ABC$ (semua efek utama bersih dari 2FI), sedangkan $AB=CD, AC=BD, AD=BC$. Latihan: tentukan resolusi desain $2^{5-1}$ dengan generator $E = ABCD$. Jawaban: $I = ABCDE$, panjang kata $= 5$, maka Resolusi V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi *minimum aberration* lanjutan secara teoretis penuh. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk merancang penapisan 5-8 faktor di Bab 13C-13E.</p>
  </details>
  <details>
  <summary><h3>C. Fraksi Seperempat dan Lebih Kecil (2^{k-p} Umum)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun relasi pendefinisian penuh dengan $2^p - 1$ kata menggunakan beberapa generator independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun desain $2^{6-2}$ (16 run) dan $2^{7-3}$ (16 run) serta menghitung seluruh kata dalam relasi pendefinisiannya.</p>
  <h4>Poin bahasan</h4><p>Pemilihan $p$ generator independen; perhitungan interaksi tergenerasi (*generalized interactions*) untuk melengkapi $2^p - 1$ kata; pengecekan resolusi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain $2^{k-p}$ memerlukan $2^{k-p}$ run dasar dan $p$ buah generator independen untuk mengaitkan $p$ kolom faktor tambahan ke interaksi kolom dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $p=2$ dengan kata dasar $W_1$ dan $W_2$, maka relasi pendefinisian lengkap terdiri atas $2^2 - 1 = 3$ kata: $I = W_1 = W_2 = W_1 W_2$. Resolusi adalah minimum panjang ketiga kata tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $2^{6-2}$ (16 run), pilih desain dasar $2^4$ ($A,B,C,D$) dengan generator $E=ABC$ dan $F=BCD$. Dua kata dasar adalah $W_1=ABCE$ dan $W_2=BDCF$. Interaksi tergenerasi: $W_1 W_2 = (ABCE)(BDCF) = ADEF$. Ketiga kata berpanjang 4, sehingga desain ini adalah $2^{6-2}_{IV}$ (Resolusi IV). Latihan: hitung berapa kata dalam relasi pendefinisian $2^{8-3}$ (32 run) seperti contoh NIST §5.3.3.4. Jawaban: $2^3 - 1 = 7$ kata.</p>
  <h4>Batas Cakupan</h4><p>Untuk faktor di atas 8, pertimbangkan Plackett-Burman (Bab 14) atau *Definitive Screening Design*. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyambung ke strategi pemisahan alias dengan *foldover* di Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Proyeksi pada Desain Fraksional</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa desain $2^{k-p}_{IV}$ dengan 16 run sangat digemari di industri manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat proyeksi Resolusi III, IV, dan V ke dalam faktorial penuh ketika faktor tak aktif dibuang.</p>
  <h4>Poin bahasan</h4><p>Proyeksi Resolusi $R$ menghasilkan desain penuh untuk setiap himpunan $R-1$ faktor; keunggulan $2^{6-2}_{IV}$ (selalu terproyeksi menjadi $2^3$ penuh tereplikasi); panduan praktis *screening* 4-6 faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah desain beresolusi $R$ menjamin setiap subset berjumlah $R-1$ faktor membentuk desain faktorial penuh $2^{R-1}$ (sering dengan replikasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2^{k-p}$ beresolusi IV: setiap 3 faktor selalu menjadi $2^3$ penuh. Jika $N=16$, desain terproyeksi untuk 3 faktor aktif memiliki $16/8 = 2$ replikasi penuh per sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studi penapisan 6 parameter pemesinan dijalankan memakai $2^{6-2}_{IV}$ (16 run). Hanya 3 faktor ($v_c, f$, dan radius ujung pahat $r_\varepsilon$) yang aktif. Tanpa run tambahan apa pun, 16 data tadi langsung berubah menjadi desain $2^3$ penuh dengan $n=2$ replikasi dan $df_E=8$! Latihan: berapa replikasi jika hanya 2 faktor aktif tersisa dari $2^{6-2}_{IV}$? Jawaban: $16/2^2 = 4$ replikasi per sudut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin bebas alias bila seluruh 5 atau 6 faktor ternyata aktif bersamaan. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan proyeksi faktorial penuh pada Bab 10D.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Memilih Generator Terbaik (Minimum Aberration)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua desain beresolusi sama melalui distribusi panjang kata (*word length pattern*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih desain fraksional beresolusi sama yang memiliki jumlah kata terpendek paling sedikit.</p>
  <h4>Poin bahasan</h4><p>Pengertian *word length pattern* (WLP); kriteria *minimum aberration*; praktik memilih langsung dari tabel standar Montgomery/NIST dibanding menyusun generator manual.</p>
  <h4>Definisi &amp; notasi</h4><p>WLP adalah vektor $(A_3, A_4, A_5, \ldots)$ di mana $A_i$ mencatat banyaknya kata berpanjang $i$ dalam relasi pendefinisian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di antara dua desain dengan resolusi sama, pilih desain yang memiliki nilai $A_R$ terkecil (jumlah rantai alias terburuk paling sedikit).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2^{7-2}$ (32 run), generator $F=ABC, G=ABD$ memberi $I=ABCF=ABDG=CDFG$ (WLP $A_4=3$, Resolusi IV). Pilihan lebih baik adalah $F=ABCD, G=ABDE$ yang memberi $I=ABCDF=ABDEG=CEFG$ (WLP $A_4=1, A_5=2$, tetap Resolusi IV namun jauh lebih bersih). Latihan: mengapa $A_4=1$ lebih unggul daripada $A_4=3$? Jawaban: jauh lebih sedikit pasangan interaksi dua faktor yang saling beralias.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kombinatorika tabel minimum aberration berada di luar cakupan buku. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar sebelum mempelajari Plackett-Burman dan *foldover* di Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Desain Penapisan Plackett-Burman dan Strategi Foldover</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi koleksi alat *screening* dengan desain non-pangkat-dua (12, 20, 24 run) serta prosedur *foldover* untuk memutus rantai *aliasing* secara hemat biaya.</p>
  <details>
  <summary><h3>A. Struktur Ortogonal Desain Plackett-Burman (12, 20, 24 Run)</h3></summary>
  <p><strong>Catatan:</strong> Menapis hingga 11 faktor hanya dalam 12 run atau 19 faktor dalam 20 run menggunakan baris siklik Hadamard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konstruksi desain Plackett-Burman (PB) untuk $N$ kelipatan 4 dan membedakan sifat aliasnya dari $2^{k-p}$.</p>
  <h4>Poin bahasan</h4><p>Baris generator siklik untuk $N=12$ (maks 11 faktor); sifat *partial aliasing* di mana interaksi 2 faktor tersebar ke banyak efek utama; keuntungan fleksibilitas ukuran run.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain Plackett-Burman adalah desain penapisan dua level beresolusi III dengan jumlah run $N = 4m$ (terutama menarik saat $N$ bukan pangkat dua seperti 12, 20, 24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan 1 baris generator sepanjang $N-1$, geser secara siklik ke kanan sebanyak $N-2$ kali untuk mendapatkan $N-1$ baris pertama, lalu tambahkan 1 baris berisi seluruh tanda $-1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel ingin menapis 7 faktor proses (kecepatan, gerak makan, kedalaman, jenis pahat, konsentrasi pendingin, tekanan semprot, geometri pencekam). Alih-alih memakai $2^{7-3}_{IV}=16$ run, PB-12 hanya butuh 12 run (hemat 4 run). Latihan: berapa faktor maksimum yang bisa ditampung desain PB-20? Jawaban: $20 - 1 = 19$ faktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk mengestimasi interaksi dua faktor yang kuat karena struktur alias parsial yang rumit. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Alternatif langsung dari $2^{k-p}_{III}$ (Bab 13) saat anggaran run terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Foldover Penuh (Mirror-Image Foldover) untuk Resolusi III ke IV</h3></summary>
  <p><strong>Catatan:</strong> Membalik seluruh tanda pada desain awal untuk membersihkan semua efek utama dari interaksi dua faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun blok kedua *mirror-image foldover* dan membuktikan bahwa efek utama menjadi bebas dari seluruh interaksi dua faktor.</p>
  <h4>Poin bahasan</h4><p>Aturan membalik seluruh kolom tanda ($+1 \leftrightarrow -1$); peningkatan resolusi dari III ke IV; penghitungan ulang estimasi efek gabungan ($2N$ run); kontrol efek blok antar-gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>*Mirror-image foldover* adalah penambahan blok eksperimen kedua yang seluruh tanda faktornya berlawanan dengan blok pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika blok 1 memiliki estimasi $l_{A,1} = A + BC$ dan blok 2 (tanda dibalik) memiliki $l_{A,2} = A - BC$, maka efek murni $A = \frac{1}{2}(l_{A,1} + l_{A,2})$ dan interaksi $BC = \frac{1}{2}(l_{A,1} - l_{A,2})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari desain $2^{3-1}$ (4 run) diperoleh $l_{A,1}=-0{,}45$. Tim menambahkan blok *foldover* 4 run dengan tanda terbalik dan memperoleh $l_{A,2}=-0{,}85$. Maka efek murni $A = (-0{,}45 - 0{,}85)/2 = -0{,}65\,\mu$m dan interaksi $BC = (-0{,}45 + 0{,}85)/2 = +0{,}20\,\mu$m. Latihan: berapa total run jika desain $2^{7-4}_{III}$ (8 run) di-*foldover* penuh? Jawaban: $8 + 8 = 16$ run, menjadi $2^{7-3}_{IV}$.</p>
  <h4>Batas Cakupan</h4><p>Pada blok kedua, pastikan perbedaan hari/batch diperlakukan sebagai variabel blok. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi prinsip eksperimen berurutan dari Bab 1D.</p>
  </details>
  <details>
  <summary><h3>C. Foldover Parsial (Single-Column Foldover) untuk Mengurai Satu Faktor</h3></summary>
  <p><strong>Catatan:</strong> Membalik tanda hanya pada satu kolom faktor yang dicurigai aktif untuk memisahkan semua interaksinya secara terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kolom tunggal untuk *partial foldover* ketika satu faktor tertentu mendominasi hasil penapisan awal.</p>
  <h4>Poin bahasan</h4><p>Membalik hanya kolom $A$ (bukan semua kolom); efek yang berhasil dipisahkan ($A$ dan seluruh $AB, AC, AD, \ldots$); penghematan iterasi saat hanya satu faktor kunci bermasalah.</p>
  <h4>Definisi &amp; notasi</h4><p>*Single-column foldover* menambahkan blok kedua dengan tanda faktor target dibalik ($x_A \leftarrow -x_A$) sementara kolom lain tetap sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok gabungan menghasilkan estimasi bersih bagi efek utama faktor yang dibalik sekaligus seluruh interaksi dua faktor yang memuat faktor tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam penapisan $2^{6-2}_{IV}$ (16 run), rantai alias $AB = CD = EF$ bernilai sangat besar. Karena literatur menunjukkan $A$ ($v_c$) dan $B$ ($f$) paling krusial, membalik tanda kolom $A$ saja pada blok kedua langsung memisahkan $AB$ dari $CD$ dan $EF$. Latihan: apa yang terjadi jika pada blok kedua tim keliru membalik faktor yang ternyata tidak berinteraksi? Jawaban: rantai alias penting tetap tercampur sehingga perlu putaran tambahan.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan pengetahuan rekayasa proses yang kuat untuk memilih kolom yang tepat. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Melengkapi *mirror-image foldover* (Bab 14B) sebagai strategi hemat biaya.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan Data Dua Gelombang dengan Variabel Blok</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pergeseran rata-rata antar-minggu antara eksperimen awal dan *foldover* tidak merusak estimasi efek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan indikator blok $B_{wave}$ ke model regresi gabungan gelombang 1 dan gelombang 2.</p>
  <h4>Poin bahasan</h4><p>Pemberian kode blok ($-1$ gelombang 1, $+1$ gelombang 2); pemeriksaan apakah blok terbaur dengan generator *foldover*; penafsiran koefisien blok sebagai *drift* proses.</p>
  <h4>Definisi &amp; notasi</h4><p>$B_{wave}$ bernilai $-1$ untuk seluruh run awal dan $+1$ untuk seluruh run *foldover* guna menyerap perubahan suhu ruang atau lot baja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada model gabungan: $y = \beta_0 + \beta_{block} B_{wave} + \sum \beta_i x_i + \sum \beta_{ij} x_i x_j + \varepsilon$. Khusus *mirror-image foldover* pada $2^{3-1}$, blok identik dengan $ABC$ sehingga hanya interaksi 3 faktor yang terbaur.</p>
  <h4>Contoh &amp; latihan</h4><p>Gelombang 1 dikerjakan dengan baja Lot A dan gelombang 2 dengan Lot B yang lebih keras sehingga rata-rata $R_a$ naik 0,18 $\mu$m. Memasukkan $B_{wave}$ menyerap lonjakan $+0{,}09\,\mu$m pada koefisien blok sehingga efek $v_c$ dan $f$ tetap tidak bias. Latihan: mengapa berbahaya mengabaikan $B_{wave}$ saat menggabungkan dua minggu pengujian? Jawaban: lonjakan antar-minggu langsung masuk ke $MS_E$ atau membiaskan efek yang sejajar dengan perubahan blok.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis data panel lintas banyak periode. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali konsep pemblokan Bab 7 dalam skenario DOE berurutan.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Cepat Desain Penapisan (Matriks Keputusan k = 3 hingga 11)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pilihan desain Bab 10, 13, dan 14 menjadi satu tabel praktis bagi engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih desain penapisan paling tepat berdasarkan jumlah faktor $k$ dan anggaran run maksimum $N_{max}$.</p>
  <h4>Poin bahasan</h4><p>Matriks $k=3..11$ vs $N=8, 12, 16, 32$; kapan memilih $2^k$ penuh, $2^{k-p}_{IV}$, $2^{k-p}_V$, atau PB-12; penyertaan 2-4 titik pusat opsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan penapisan menyeimbangkan tiga kendala: jumlah faktor $k$, jumlah run $N_{max}$, dan resolusi minimum yang dapat diterima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ringkas: (a) $k=3$: selalu $2^3=8$; (b) $k=4$: $2^4=16$ atau $2^{4-1}_{IV}=8$; (c) $k=5$: $2^{5-1}_V=16$; (d) $k=6..8$: $2^{k-p}_{IV}=16$; (e) $k=9..11$ anggaran ketat: PB-12 atau $2^{k-p}_{IV}=32$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim hendak menguji 5 faktor pada mesin bubut baru dengan anggaran 20 run. Pilihan terbaik adalah $2^{5-1}_V=16$ run ditambah 3 titik pusat ($N=19$) karena Resolusi V menjamin seluruh 5 efek utama dan seluruh 10 interaksi dua faktor bersih tanpa alias! Latihan: mengapa PB-12 tidak dipilih untuk kasus 5 faktor beranggaran 20 run tersebut? Jawaban: karena pada $N=19$, desain $2^{5-1}_V$ memberikan resolusi jauh lebih tinggi (V vs III).</p>
  <h4>Batas Cakupan</h4><p>Desain *Definitive Screening* (DSD) tiga level modern hanya disinggung sebagai bacaan lanjutan. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun desain penapisan sebelum masuk ke pemodelan regresi (Bab 15) dan RSM (Bab 16).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemodelan Regresi Empiris dari Data Eksperimen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan tabel ANOVA dengan persamaan kuadrat terkecil (OLS) agar model prediksi DOE dapat diuji kecocokannya, didiagnosis, dan dioptimalkan.</p>
  <details>
  <summary><h3>A. Estimasi Kuadrat Terkecil Biasa (OLS) dalam Bentuk Matriks</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan kerangka matematis $\hat{\beta} = (X^T X)^{-1} X^T y$ yang bekerja baik untuk data ortogonal maupun data tak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur matriks desain $X$ dan vektor parameter $\hat{\beta}$ untuk model linear dan kuadratik.</p>
  <h4>Poin bahasan</h4><p>Kolom intersep bernilai 1; kolom efek utama, interaksi, dan kuadratik; arti matriks kovarians $(X^T X)^{-1}\sigma^2$; kesetaraan OLS dan rumus kontras saat $X$ ortogonal.</p>
  <h4>Definisi &amp; notasi</h4><p>$X$ adalah matriks model berukuran $N \times p$ (dengan $p$ jumlah parameter termasuk intersep $\beta_0$); $y$ vektor respons $N \times 1$; $\varepsilon$ vektor galat acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penaksir kuadrat terkecil: $\hat{\beta} = (X^T X)^{-1} X^T y$. Vektor nilai prediksi: $\hat{y} = X\hat{\beta}$. Penaksir varians galat: $\hat{\sigma}^2 = MS_E = \frac{(y - \hat{y})^T (y - \hat{y})}{N - p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain faktorial $2^2$ ($N=4, p=3$ untuk model linear tanpa interaksi), matriks $X^T X$ berbentuk diagonal $\text{diag}(4, 4, 4)$, sehingga inversnya $(X^T X)^{-1} = \text{diag}(0{,}25;\; 0{,}25;\; 0{,}25)$. Ini menjelaskan mengapa seluruh koefisien saling independen dan memiliki varians sama $\sigma^2/4$. Latihan: hitung $df_E$ untuk model kuadratik penuh $k=2$ ($\beta_0, \beta_1, \beta_2, \beta_{11}, \beta_{22}, \beta_{12}$) dengan $N=13$ run CCD. Jawaban: $p=6$, sehingga $df_E = 13 - 6 = 7$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi Ridge atau LASSO untuk data berdimensi sangat tinggi. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyatu dengan bentuk khusus ortogonal di Bab 11D dan menjadi mesin utama Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Kualitas Model: R^2, Adjusted R^2, dan Predicted R^2</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan *overfitting* dengan membandingkan ketiga metrik koefisien determinasi secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan $R^2$, $R^2_{adj}$, dan $R^2_{pred}$ (berbasis PRESS) untuk menilai daya generalisasi model prediksi.</p>
  <h4>Poin bahasan</h4><p>Kelemahan $R^2$ yang selalu naik saat suku ditambah; penalti derajat bebas pada $R^2_{adj}$; konsep *leave-one-out* PRESS dan $R^2_{pred}$; aturan kesenjangan $|R^2_{adj} - R^2_{pred}|$ kurang dari 0,20.</p>
  <h4>Definisi &amp; notasi</h4><p>$PRESS = \sum_{i=1}^N [e_i / (1 - h_{ii})]^2$, dengan $h_{ii}$ elemen diagonal matriks topi (*hat matrix*) $H = X(X^T X)^{-1} X^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R^2 = 1 - \frac{SS_E}{SS_T}$; $R^2_{adj} = 1 - \frac{SS_E/(N-p)}{SS_T/(N-1)}$; $R^2_{pred} = 1 - \frac{PRESS}{SS_T}$. Model dikatakan baik bila $R^2_{pred}$ tinggi dan berselisih kurang dari 0,20 dari $R^2_{adj}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model bubut penuh (10 suku) mencatat $R^2=0{,}94$, $R^2_{adj}=0{,}87$, namun $R^2_{pred}=0{,}52$ (selisih 0,35!). Setelah 3 suku interaksi tak signifikan dibuang, model tereduksi memberi $R^2=0{,}91$, $R^2_{adj}=0{,}88$, dan $R^2_{pred}=0{,}83$ (selisih hanya 0,05). Latihan: mengapa model kedua jauh lebih aman untuk memprediksi setelan mesin baru? Jawaban: selisih $R^2_{adj} - R^2_{pred}$ kecil menandakan model tidak menghafal derau acak.</p>
  <h4>Batas Cakupan</h4><p>Nilai $R^2$ tinggi tidak otomatis membuktikan hubungan kausal tanpa pengacakan. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria seleksi akhir model pada Bab 16 dan Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Seleksi Suku Model dan Deteksi Multikolinearitas (VIF)</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit stabilitas koefisien regresi terutama pada data eksperimen yang tidak sempurna ortogonal (ada run tergeser atau hilang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan *Variance Inflation Factor* (VIF) serta menjalankan eliminasi mundur (*backward elimination*) secara terukur.</p>
  <h4>Poin bahasan</h4><p>Penyebab multikolinearitas pada data produksi; nilai ideal $VIF = 1{,}0$ pada desain ortogonal; ambang bahaya $VIF$ lebih dari 5 atau 10; aturan mempertahankan hierarki saat mengeliminasi suku.</p>
  <h4>Definisi &amp; notasi</h4><p>$VIF_j = \frac{1}{1 - R_j^2}$, di mana $R_j^2$ adalah koefisien determinasi regresi prediktor $x_j$ terhadap seluruh prediktor lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: $VIF = 1$ (ortogonal sempurna), $1$ sampai $5$ (dapat diterima), di atas $5$ (waspada ketidakstabilan tanda koefisien), di atas $10$ (kolinearitas serius). Pengkodean terkode $[-1, +1]$ membantu memangkas kolinearitas antara $x_i$ dan $x_i^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memakai satuan fisik asli $v_c \in [120, 180]$ m/min, korelasi antara $v_c$ dan $v_c^2$ sangat tinggi sehingga $VIF$ melonjak di atas 90. Setelah dipusatkan ke unit terkode $x_1 \in [-1, +1]$, nilai $VIF$ langsung turun ke $1{,}00$ untuk suku linier dan mendekati $1{,}05$ untuk suku kuadratik. Latihan: sebutkan dampak praktis $VIF$ tinggi terhadap pengujian $p$-value koefisien. Jawaban: galat baku membengkak sehingga koefisien tampak tidak signifikan padahal faktornya penting.</p>
  <h4>Batas Cakupan</h4><p>Eliminasi otomatis *stepwise* tidak boleh mengabaikan prinsip *strong heredity* (Bab 8B). Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyambung pengkodean faktor Bab 2E ke stabilitas model kuadratik Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Titik Leverage dan Jarak Cook (Cook's Distance)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pengamatan tunggal yang secara tidak proporsional menarik kemiringan permukaan respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa nilai *leverage* $h_{ii}$ dan jarak Cook $D_i$ guna mendeteksi run berpengaruh ekstrem.</p>
  <h4>Poin bahasan</h4><p>Arti geometris $h_{ii}$ (jarak dari pusat ruang faktor); ambang $h_{ii}$ lebih dari $2p/N$; jarak Cook $D_i$ yang menggabungkan residu dan *leverage*; protokol investigasi (jangan asal hapus data).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak Cook mengukur seberapa besar seluruh vektor prediksi $\hat{y}$ bergeser apabila observasi ke-$i$ dihapus dari himpunan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>$D_i = \frac{e_i^2}{p \cdot MS_E} \cdot \frac{h_{ii}}{(1 - h_{ii})^2}$. Sebagai patokan awal, selidiki run apabila $D_i$ lebih dari 1,0 (atau lebih dari $4/N$ pada sampel sedang).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain CCD ($N=18, p=6$), rata-rata *leverage* adalah $p/N = 0{,}333$. Jika satu titik aksial mengalami salah baca profilometer sehingga residunya besar dan $D_i=1{,}45$, run tersebut mendominasi koefisien kuadratik $\hat{\beta}_{11}$. Engineer memeriksa ulang poros asli dan menemukan bekas serpihan melilit. Latihan: bolehkah titik dengan $D_i=1{,}45$ langsung dihapus tanpa catatan log? Jawaban: tidak; wajib dibuktikan dulu adanya kesalahan teknis atau dilakukan ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi kokoh (*robust regression* M-estimator). Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik residu Bab 6A dan Bab 9D.</p>
  </details>
  <details>
  <summary><h3>E. Interval Kepercayaan Rata-Rata versus Interval Prediksi Run Baru</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua pita ketidakpastian yang sering tertukar saat mempresentasikan hasil prediksi DOE kepada manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membedakan *Confidence Interval* (CI) untuk rata-rata proses dan *Prediction Interval* (PI) untuk satu poros baru.</p>
  <h4>Poin bahasan</h4><p>Suku tambahan $+1$ di dalam akar pada PI; mengapa PI selalu lebih lebar dibanding CI; ketergantungan lebar pita pada jarak titik dari pusat desain; kaitan dengan batas toleransi produk.</p>
  <h4>Definisi &amp; notasi</h4><p>CI mengestimasi posisi rata-rata jangka panjang $\mu(x_0)$; PI memperkirakan rentang jatuhnya satu hasil pengamatan individu baru $y_{new}(x_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$CI = \hat{y}_0 \pm t_{\alpha/2, df_E} s \sqrt{x_0^T (X^T X)^{-1} x_0}$ dan $PI = \hat{y}_0 \pm t_{\alpha/2, df_E} s \sqrt{1 + x_0^T (X^T X)^{-1} x_0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Model memprediksi $\hat{y}_0=1{,}12\,\mu$m pada setelan optimum dengan $s=0{,}04\,\mu$m, $x_0^T(X^TX)^{-1}x_0=0{,}25$, dan $t_{0{,}025, 8}=2{,}306$. Maka $CI = 1{,}12 \pm 2{,}306(0{,}04)(0{,}50) = 1{,}12 \pm 0{,}046\,\mu$m, sedangkan $PI = 1{,}12 \pm 2{,}306(0{,}04)\sqrt{1{,}25} = 1{,}12 \pm 0{,}103\,\mu$m. Latihan: bila batas atas spesifikasi pelanggan adalah $R_a = 1{,}25\,\mu$m, pita mana yang harus dibandingkannya? Jawaban: PI (untuk menjamin poros individu), bukan hanya CI rata-rata.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas *tolerance interval* berbasis proporsi populasi $P$. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali untuk mengevaluasi uji konfirmasi di Bab 3E dan Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metodologi Permukaan Respons (RSM): CCD dan Box-Behnken</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoptimalkan proses secara kuantitatif dengan memetakan permukaan kuadratik penuh melalui Central Composite Design (CCD) dan Box-Behnken Design (BBD), lalu mencari optimum multi-respons dengan fungsi *desirability*.</p>
  <details>
  <summary><h3>A. Model Orde Kedua dan Strategi Pemetaan Permukaan Respons</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan bentuk lengkap polinomial kuadratik yang mampu menangkap bukit optimum, lembah minimum, dan pelana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kebutuhan minimal 3 level per faktor untuk mengestimasi kelengkungan dan mengidentifikasi jenis titik stasioner.</p>
  <h4>Poin bahasan</h4><p>Model orde dua penuh: $\beta_0 + \sum \beta_i x_i + \sum \beta_{ii} x_i^2 + \sum\sum \beta_{ij} x_i x_j$; jumlah parameter $p = (k+1)(k+2)/2$; plot kontur dan permukaan 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik stasioner $x_s$ memenuhi $\nabla \hat{y} = 0$, dan dapat berupa maksimum global lokal, minimum, atau titik pelana (*saddle point*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=2$ faktor: $\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_{11} x_1^2 + \beta_{22} x_2^2 + \beta_{12} x_1 x_2$ ($p=6$). Untuk $k=3$: $p=10$ parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembubutan AISI 4140 ($k=2$): $\hat{y} = 1{,}45 - 0{,}20 x_1 + 0{,}35 x_2 + 0{,}15 x_1^2 + 0{,}10 x_2^2 - 0{,}08 x_1 x_2$. Karena $\beta_{11}$ dan $\beta_{22}$ sama-sama positif dan $4(0{,}15)(0{,}10) - (-0{,}08)^2 = 0{,}0536$ lebih dari 0, permukaan membentuk mangkuk minimum sejati. Latihan: hitung nilai $p$ (parameter orde dua) untuk $k=4$ faktor. Jawaban: $p = (5\cdot 6)/2 = 15$ parameter.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan model orde tiga atau spline non-parametrik berada di luar cakupan buku. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Tindak lanjut langsung setelah uji kelengkungan signifikan pada Bab 12B.</p>
  </details>
  <details>
  <summary><h3>B. Central Composite Designs: CCC, CCI, dan CCF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga varian CCD berdasarkan jarak titik aksial $\alpha$, jumlah level per faktor, dan sifat rotabilitas (NIST §5.3.3.6.1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara CCC, CCI, dan CCF sesuai batasan ruang operasi mesin dan menghitung nilai $\alpha$ rotabilitas.</p>
  <h4>Poin bahasan</h4><p>Komposisi CCD ($2^k$ faktorial + $2k$ aksial + $n_C$ pusat); rumus $\alpha = (n_F)^{1/4}$; perbedaan CCC (5 level), CCI (5 level, masuk dalam kubus), dan CCF (3 level, $\alpha=1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Desain bersifat *rotatable* bila varians prediksi $\text{Var}(\hat{y}(x))$ hanya bergantung pada jarak dari titik pusat ruang desain, bukan arah sudutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total run CCD: $N = n_F + 2k + n_C$. Nilai rotabilitas: $\alpha = (n_F)^{1/4}$ (contoh: $k=2 \rightarrow \alpha=1{,}414$; $k=3 \rightarrow \alpha=1{,}682$). Untuk CCF (*face-centered*), $\alpha = 1{,}0$ (tidak rotatable namun hanya 3 level).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $k=3$ faktor ($n_F=8, 2k=6, n_C=6$, total $N=20$ run): CCC membutuhkan $\alpha=1{,}682$ sehingga mungkin keluar dari batas kecepatan potong katalog pahat. Jika batas mesin tidak dapat dilanggar, tim memilih CCF ($\alpha=1{,}0$) sehingga seluruh pengaturan tetap di rentang $[X_{low}, X_{high}]$. Latihan: hitung total run CCD untuk $k=4$ menggunakan $2^4=16$ titik faktorial dan $n_C=6$ titik pusat. Jawaban: $N = 16 + 8 + 6 = 30$ run (dan $\alpha = 16^{1/4} = 2{,}00$).</p>
  <h4>Batas Cakupan</h4><p>Varian *small composite design* tidak dibahas rinci. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Dapat dibangun secara berurutan tepat di atas desain $2^k$ + titik pusat dari Bab 12.</p>
  </details>
  <details>
  <summary><h3>C. Box-Behnken Designs (BBD) dan Perbandingannya dengan CCD</h3></summary>
  <p><strong>Catatan:</strong> Menawarkan desain 3 level yang menghindari titik sudut ekstrem di mana mesin berisiko rusak atau mengalami *chatter* (NIST §5.3.3.6.2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih Box-Behnken Design saat kombinasi ekstrem seluruh faktor secara bersamaan tidak aman atau tidak layak secara fisik.</p>
  <h4>Poin bahasan</h4><p>Geometri bola menyinggung titik tengah rusuk kubus; semua faktor hanya 3 level $(-1, 0, +1)$; jumlah run untuk $k=3$ ($N=15$ dengan 3 pusat); perbandingan terhadap CCD.</p>
  <h4>Definisi &amp; notasi</h4><p>BBD adalah desain permukaan respons kuadratik tiga level yang tidak memiliki titik faktorial sudut maupun titik aksial di luar batas kubus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=3$: BBD membutuhkan $12$ titik tengah rusuk + $3$ titik pusat $= 15$ run (lebih hemat dari CCD 20 run). Untuk $k=4$: BBD butuh $24 + 3 = 27$ run (sebanding dengan CCD).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengoptimasi suhu, kecepatan potong, dan gerak makan secara bersamaan, sudut ekstrem $(+1, +1, +1)$ menimbulkan panas berlebihan dan merusak sisipan karbida. BBD aman karena tidak pernah menjalankan ketiga faktor di level maksimum sekaligus. Latihan: sebutkan satu kekurangan utama BBD dibanding CCD dalam hal eksperimen berurutan. Jawaban: BBD tidak dibangun dengan menempelkan titik tambahan di atas desain faktorial $2^k$ yang sudah terlanjur dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan jika tujuan utamanya memprediksi tepat di pojok kubus ekstrem. Rujukan: [S-1], [S-5].</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan CCD (Bab 16B) pada tahap optimasi proses.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Titik Stasioner dan Analisis Plot Kontur</h3></summary>
  <p><strong>Catatan:</strong> Mencari kombinasi optimum $(x_1^*, x_2^*, \ldots, x_k^*)$ menggunakan turunan parsial serta memvalidasi lewat kurva kontur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik stasioner $x_s = -\frac{1}{2} B^{-1} b$ dan memastikan posisinya masih berada di dalam jendela desain aman.</p>
  <h4>Poin bahasan</h4><p>Penyusunan vektor linier $b$ dan matriks simetris kuadratik $B$; penyelesaian sistem linier; interpretasi *eigenvalue* matriks $B$; pemeriksaan batas fisik domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam notasi matriks: $\hat{y} = \hat{\beta}_0 + x^T b + x^T B x$, dengan elemen diagonal $B$ adalah $\hat{\beta}_{ii}$ dan luar-diagonal adalah $\hat{\beta}_{ij}/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik stasioner: $x_s = -\frac{1}{2} B^{-1} b$. Seluruh *eigenvalue* positif berarti titik minimum; seluruh negatif berarti maksimum; tanda campuran berarti titik pelana (*saddle*).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari model $k=2$ Bab 16A: $b = [-0{,}20;\; 0{,}35]^T$ dan $B = [[0{,}15;\; -0{,}04], [-0{,}04;\; 0{,}10]]$. Sistem $2 B x_s = -b$ memberi $0{,}30 x_1 - 0{,}08 x_2 = 0{,}20$ dan $-0{,}08 x_1 + 0{,}20 x_2 = -0{,}35$, menghasilkan $x_1^* \approx +0{,}22$ dan $x_2^* \approx -1{,}66$ (agak di luar $[-1, +1]$ pada $x_2$, sehingga dibatasi pada $x_2=-1{,}0$!). Latihan: jika $x_2$ dibatasi pada $-1{,}0$, apa yang terjadi pada nilai $x_1^*$ optimal bersyarat? Jawaban: $0{,}30 x_1 = 0{,}20 + 0{,}08(-1) = 0{,}12 \rightarrow x_1^* = +0{,}40$.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah mengekstrapolasi nilai prediksi jauh di luar jari-jari eksperimen. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Dasar matematis untuk studi kasus akhir Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Multi-Respons dengan Fungsi Desirability (Derringer-Suich)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan konflik klasik pemesinan: meminimalkan kekasaran $R_a$ sekaligus memaksimalkan laju pelepasan material $MRR$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor *desirability* individual $d_i$ dan *composite desirability* $D$ untuk menemukan kompromi optimum terbaik.</p>
  <h4>Poin bahasan</h4><p>Fungsi *smaller-is-better*, *larger-is-better*, dan *nominal-is-best*; bobot pentingnya respons; interpretasi $D \in [0, 1]$; penentuan setelan produksi terbaik.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_i \in [0, 1]$ mengukur kepuasan terhadap respons ke-$i$ ($0$ = tak dapat diterima, $1$ = ideal); $D$ adalah rata-rata geometrik dari seluruh $d_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target minimisasi dengan target $T$ dan batas atas $U$: $d_i = \left(\frac{U - \hat{y}_i}{U - T}\right)^w$ (bila $T \le \hat{y}_i \le U$). *Composite desirability*: $D = (d_1 d_2 \cdots d_m)^{1/m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $R_a$ (minimisasi, $T=1{,}0, U=1{,}8, w=1$) diperoleh prediksi $\hat{y}_1=1{,}16\,\mu$m sehingga $d_1=(1{,}8-1{,}16)/0{,}8=0{,}80$. Pada $MRR$ (maksimisasi, $L=20, T=40, w=1$) diperoleh $\hat{y}_2=38$ cm$^3$/min sehingga $d_2=(38-20)/20=0{,}90$. Maka $D = \sqrt{0{,}80 \times 0{,}90} = \sqrt{0{,}72} = 0{,}849$. Latihan: apa nilai $D$ jika salah satu respons melanggar batas ($d_1=0$) sementara $d_2=1{,}0$? Jawaban: $D = \sqrt{0 \times 1} = 0$ (solusi otomatis ditolak karena melanggar kendala).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan optimasi Pareto evolusioner multi-objektif di luar cakupan buku. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan konflik target $R_a$ vs $MRR$ yang dirumuskan di Bab 3A.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Titik Optimum dan Analisis Sensitivitas Permukaan Respons</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setelan optimum matematis tetap tangguh terhadap toleransi pengendali mesin yang wajar di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi lebar jendela operasi (*robust operating window*) di sekitar titik optimum menggunakan kurva sensitivitas dan interval prediksi konfirmasi.</p>
  <h4>Poin bahasan</h4><p>Pengecekan kelayakan mekanik dan keselamatan setelan prediksi; analisis sensitivitas $\pm 5\%$ pada masing-masing variabel terkode; identifikasi punggung bukit (*ridge*) vs puncak tajam; syarat wajib uji konfirmasi independen sebelum mengubah SOP.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela operasi aman adalah himpunan koordinat $(x_1, \dots, x_k)$ di sekitar titik optimum di mana seluruh prediksi batas atas/bawah interval prediksi 95% masih memenuhi spesifikasi mutu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan respons lokal akibat pergeseran kecil $\Delta x_j$ di sekitar optimum didekati dengan ekspansi Taylor orde kedua: $\Delta \hat{y} \approx \frac{\partial \hat{y}}{\partial x_j}\Delta x_j + \frac{1}{2}\frac{\partial^2 \hat{y}}{\partial x_j^2}(\Delta x_j)^2$. Di dekat puncak tajam dengan kurvatur besar $|b_{jj}|$, pergeseran kecil memicu lonjakan cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan model kekasaran $R_a$ memberi kurvatur kuat $b_{11} = +0{,}25\,\mu$m pada laju pemakanan $x_1$ di sekitar optimum $x_1^* = 0$, sementara kurvatur kecepatan potong $b_{22} = +0{,}04\,\mu$m. Pergeseran $\Delta x_1 = 0{,}20$ menaikkan $R_a$ sebesar $0{,}25(0{,}04) = 0{,}010\,\mu$m, lebih dari enam kali lipat dampak pergeseran setara pada $x_2$ ($0{,}04 \times 0{,}04 = 0{,}0016\,\mu$m). Artinya pengendalian $x_1$ wajib diberi toleransi lebih ketat di instruksi kerja. Latihan: mengapa setelan optimum hasil CCD di sudut terjauh ruang eksperimen tidak boleh langsung diterapkan tanpa uji konfirmasi? Jawaban: ketidakpastian prediksi di tepi ruang desain jauh lebih besar dan potensi ekstrapolasi model kuadratik dapat meleset.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo multi-variabel penuh untuk propagasi toleransi; uji konfirmasi operasional diselesaikan di Bab 18D. Rujukan: [S-1], [S-4], [S-5].</p>
  <h4>Keterkaitan</h4><p>Menutup optimasi RSM Bab 16 dan menjadi prasyarat langsung bagi desain kokoh Bab 17 serta validasi akhir Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Desain Parameter Kokoh (Taguchi) dan Desain Bersarang/Split-Plot</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara merancang proses agar kebal terhadap gangguan lingkungan (metode Taguchi) serta struktur analisis untuk faktor sulit diubah (*split-plot*) dan komponen varians (*nested*).</p>
  <details>
  <summary><h3>A. Konsep Desain Kokoh (Robust Parameter Design) dan Array Silang</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan faktor kendali (*inner array*) dari faktor pengganggu (*outer array*) agar proses tetap stabil meski lingkungan berubah (NIST §5.5.6).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami filosofi desain kokoh Taguchi dan merancang *crossed array* sederhana untuk menguji ketahanan terhadap variasi bahan baku atau suhu.</p>
  <h4>Poin bahasan</h4><p>Perbedaan faktor kendali vs faktor *noise*; matriks *orthogonal array* dalam (*inner*) vs luar (*outer*); prinsip menemukan titik operasi yang datar terhadap gangguan; kritik modern berbasis model respons.</p>
  <h4>Definisi &amp; notasi</h4><p>Desain parameter kokoh memilih setelan faktor terkendali $x$ sehingga keluaran proses $Y$ berada tepat di target dengan sensitivitas minimal terhadap fluktuasi faktor pengganggu $z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan *inner array* $L_4$ (4 setelan kendali) dan *outer array* $L_2$ (2 kondisi *noise*, misal suhu dingin vs panas), total percobaan adalah $4 \times 2 = 8$ run teracak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pembubutan baja yang kekerasannya berubah antar-pemasok (*noise* $z$: lunak vs keras), tim memasang *inner array* untuk $v_c$ dan $f$ serta *outer array* untuk 2 tingkat kekerasan baja. Tujuannya mencari kombinasi $(v_c, f)$ di mana $R_a$ paling jarang bergeser saat kekerasan berubah. Latihan: sebutkan satu kritik utama Montgomery terhadap penggunaan *crossed array* Taguchi yang besar. Jawaban: jumlah run membengkak tajam dibanding *combined array* fraksional yang memodelkan interaksi kendali-$\times$-*noise* langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas perancangan toleransi ekonomis berbasis rupiah (dibahas dalam Buku 57). Rujukan: [S-1], [S-7].</p>
  <h4>Keterkaitan</h4><p>Menyambung faktor pengganggu Bab 2A dan menjadi jembatan menuju fungsi rugi Taguchi di Buku 57.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Sinyal terhadap Bising (Signal-to-Noise Ratio) Taguchi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rata-rata dan variabilitas lintas *outer array* menjadi satu metrik kinerja *S/N* dalam satuan desibel (dB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan menghitung rumus rasio S/N Taguchi yang tepat untuk tiga kasus mutu: *smaller-is-better*, *larger-is-better*, dan *nominal-is-best*.</p>
  <h4>Poin bahasan</h4><p>Rumus ketiga metrik S/N; mengapa nilai S/N selalu *dimaksimalkan*; keterbatasan menggabung rata-rata dan varians menjadi satu angka; perbandingan dengan analisis terpisah $\bar{y}$ dan $\ln(s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $S/N$ menyatakan perbandingan antara daya sinyal yang diinginkan terhadap daya variabilitas tak diinginkan dalam skala logaritmik (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) *Smaller-is-better* (mis. $R_a$): $S/N = -10\log_{10}\left(\frac{1}{n}\sum y_i^2\right)$. (2) *Larger-is-better* (mis. kekuatan tarik): $S/N = -10\log_{10}\left(\frac{1}{n}\sum \frac{1}{y_i^2}\right)$. (3) *Nominal-is-best*: $S/N = 10\log_{10}\left(\frac{\bar{y}^2}{s^2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu baris *inner array*, dua kondisi *noise* menghasilkan $R_a$: 1,20 dan 1,40 $\mu$m. Rata-rata kuadrat adalah $(1{,}44 + 1{,}96)/2 = 1{,}70$. Maka $S/N_{SB} = -10\log_{10}(1{,}70) = -2{,}30$ dB. Pada baris kedua dengan $R_a$ 1,00 dan 1,10, rata-rata kuadrat $1{,}105$, sehingga $S/N_{SB} = -0{,}43$ dB (lebih tinggi, berarti lebih kokoh). Latihan: mengapa analisis terpisah pada $\bar{y}$ dan $\ln(s)$ sering disarankan mendampingi S/N? Jawaban: karena S/N dapat menyembunyikan apakah kenaikan skor berasal dari pergeseran rata-rata atau penurunan varians.</p>
  <h4>Batas Cakupan</h4><p>Fungsi rugi kuadratik moneter Taguchi $L(y)=k(y-m)^2$ dibahas rinci pada Buku 57. Rujukan: [S-1], [S-7].</p>
  <h4>Keterkaitan</h4><p>Alternatif analisis varians saat fokus utama adalah kekokohan proses.</p>
  </details>
  <details>
  <summary><h3>C. Eksperimen dengan Faktor Efek Acak dan Komponen Varians</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi seberapa besar porsi variasi berasal dari antar-batch bahan atau antar-mesin dibandingkan variasi dalam-batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan faktor efek tetap dan efek acak serta menghitung taksiran komponen varians $\hat{\sigma}^2_\tau$ dan $\hat{\sigma}^2$.</p>
  <h4>Poin bahasan</h4><p>Kapan suatu faktor diperlakukan acak (level dipilih acak dari populasi besar); ekspektasi kuadrat tengah $E(MS_{Treat}) = \sigma^2 + n\sigma^2_\tau$; metode momen estimasi varians; koreksi bila hasil negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada model acak $y_{ij} = \mu + \tau_i + \varepsilon_{ij}$, $\tau_i \sim N(0, \sigma^2_\tau)$ mewakili variabilitas populasi level (misalnya seluruh batch baja dari pemasok).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran komponen varians satu arah seimbang: $\hat{\sigma}^2 = MS_E$ dan $\hat{\sigma}^2_\tau = \frac{MS_{Treat} - MS_E}{n}$. Persentase kontribusi batch: $\frac{\hat{\sigma}^2_\tau}{\hat{\sigma}^2_\tau + \hat{\sigma}^2} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipilih acak 5 lot baja AISI 4140 ($n=4$ poros/lot). Didapat $MS_{Lot}=0{,}065$ dan $MS_E=0{,}015$. Maka $\hat{\sigma}^2=0{,}015$ dan $\hat{\sigma}^2_{Lot}=(0{,}065-0{,}015)/4=0{,}0125$. Total varians $=0{,}0275$, sehingga lot baja menyumbang $0{,}0125/0{,}0275 = 45{,}5\%$ variasi total. Latihan: apa yang dilakukan jika $MS_{Treat}$ sedikit lebih kecil dari $MS_E$? Jawaban: dalam metode momen klasik, nilai negatif dibulatkan ke 0 (atau gunakan REML).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lanjut *variance components* untuk sistem ukur khusus ada pada Gage R&R Buku 55. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teoretis desain bersarang (*nested*) di Bab 17D.</p>
  </details>
  <details>
  <summary><h3>D. Desain Bersarang (Nested Design) Dua Tahap</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur hierarkis di mana level faktor $B$ (misalnya batch) unik di dalam setiap level faktor $A$ (misalnya pemasok).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan faktor bersilang (*crossed*) dengan bersarang (*nested*) dan memakai penyebut uji-$F$ yang benar.</p>
  <h4>Poin bahasan</h4><p>Struktur hierarki Pemasok $\rightarrow$ Batch $\rightarrow$ Poros; mengapa faktor *nested* tidak memiliki interaksi $AB$; bahaya menggunakan $MS_E$ sebagai penyebut uji pemasok; perhitungan $F_A = MS_A / MS_{B(A)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor $B$ bersarang dalam $A$ (ditulis $B(A)$) jika level $B$ pada satu level $A$ berbeda secara fisik dengan level $B$ pada level $A$ lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a$ pemasok tetap, $b$ batch acak per pemasok, dan $n$ sampel per batch: $df_A=a-1$, $df_{B(A)}=a(b-1)$, $df_E=ab(n-1)$. Uji pemasok wajib memakai $F_A = MS_A / MS_{B(A)}$ (bukan $MS_E$).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 3 pemasok baja, masing-masing mengirim 4 batch unik, dan 2 poros diuji per batch ($N=24$). Diperoleh $MS_{Pemasok}=0{,}480$ ($df=2$), $MS_{Batch(Pemasok)}=0{,}120$ ($df=9$), dan $MS_E=0{,}015$ ($df=12$). Uji yang benar adalah $F_A = 0{,}480/0{,}120 = 4{,}00$ ($F_{0{,}05;2,9}=4{,}26$, tidak signifikan!). Latihan: berapa $F_A$ yang salah jika analis keliru memakai $MS_E$? Jawaban: $0{,}480/0{,}015 = 32{,}0$ (positif palsu ekstrem!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hierarki tiga tingkat ke atas secara rinci. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menyambung pengenalan komponen varians (Bab 17C) dan menjadi kontras terhadap desain bersilang (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memakai $MS_E$ sebagai penyebut uji faktor utama pada desain bersarang sehingga menghasilkan positif palsu berat.</p>
  </details>
  <details>
  <summary><h3>E. Desain Split-Plot untuk Faktor yang Sulit Diubah (Hard-to-Change)</h3></summary>
  <p><strong>Catatan:</strong> Menghemat waktu setup mesin secara drastis dengan mengelompokkan faktor mahal (mis. penggantian pahat atau suhu tungku) dalam *whole plot*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan pengacakan penuh terlalu mahal dan memisahkan analisis galat *whole plot* dari *subplot*.</p>
  <h4>Poin bahasan</h4><p>Konsep *hard-to-change* (HTC) vs *easy-to-change* (ETC) factor; dua lapisan pengacakan (struktur dua galat); mengapa analisis perangkat lunak *completely randomized* menyesatkan untuk data *split-plot*.</p>
  <h4>Definisi &amp; notasi</h4><p>*Whole plot* adalah kelompok run yang berbagi satu pengaturan faktor HTC; *subplot* adalah variasi acak faktor ETC di dalam setiap *whole plot*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor HTC dan interaksinya diuji menggunakan galat *whole plot* ($MS_{WP}$), sedangkan faktor ETC dan interaksinya dengan HTC diuji menggunakan galat *subplot* ($MS_{SP}$ yang umumnya lebih kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti dan menyetel ulang spindel/pahat bubut butuh 45 menit (HTC), sedangkan mengubah $v_c$ dan $f$ di program CNC hanya butuh 15 detik (ETC). Menjalankan 4 setup *whole plot* berisi masing-masing 4 kombinasi CNC memangkas waktu setup dari 12 jam menjadi 3 jam. Latihan: sebutkan risiko jika analis mengolah data *split-plot* tersebut seolah-olah CRD biasa. Jawaban: faktor HTC akan tampak jauh lebih signifikan daripada yang sebenarnya karena memakai galat *subplot* yang terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Analisis *split-plot* fraksional dan REML dikerjakan melalui perangkat lunak khusus. Rujukan: [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah keterbatasan pengacakan penuh yang diperkenalkan di Bab 2B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Studi Kasus Terpadu: Optimasi Kekasaran Permukaan Pembubutan CNC AISI 4140</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkai seluruh siklus DOE secara utuh (*end-to-end*) mulai dari perencanaan, penapisan, pengecekan kelengkungan, optimasi RSM, hingga uji konfirmasi dan serah terima ke SPC.</p>
  <details>
  <summary><h3>A. Tahap 1: Definisi Masalah, Pemilihan Ruang Faktor, dan Penapisan Awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sasaran terukur dan membuang faktor tak aktif melalui desain fraksional beresolusi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan penapisan awal multi-faktor secara runtut dari *run sheet* hingga daftar faktor vital.</p>
  <h4>Poin bahasan</h4><p>Sasaran $R_a$ kurang dari 1,25 $\mu$m dengan $MRR$ minimal 30 cm$^3$/min; pemilihan 4 faktor ($v_c, f, a_p, r_\varepsilon$); eksekusi $2^{4-1}_{IV}$ (8 run) + 3 titik pusat ($N=11$); pemisahan faktor aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor awal: $A=v_c$ (125-175 m/min), $B=f$ (0,10-0,20 mm/rev), $C=a_p$ (0,6-1,4 mm), dan $D=r_\varepsilon$ (0,4-0,8 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain gelombang 1 memakai generator $D = ABC$ (Resolusi IV). Total anggaran 11 run masih di bawah batas awal 25%-40% dari total anggaran 30 run.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari gelombang 1, efek utama $B$ ($f$) dan $A$ ($v_c$) serta $D$ ($r_\varepsilon$) signifikan, sedangkan kedalaman potong $C$ ($a_p$) sangat kecil sehingga dikunci pada nilai tinggi 1,4 mm demi mempertahankan $MRR$. Uji kelengkungan titik pusat juga menunjukkan $F_{Curv}$ signifikan ($p$ kurang dari 0,01). Latihan: sebutkan alasan teknis mengunci $a_p$ di nilai tinggi 1,4 mm saat pengaruhnya ke $R_a$ nol. Jawaban: memperbesar $a_p$ meningkatkan produktivitas ($MRR = v_c f a_p$) tanpa mengorbankan kekasaran permukaan.</p>
  <h4>Batas Cakupan</h4><p>Tahap ini tidak mengulang definisi dasar ISO 3534-3 dari Bab 2. Rujukan: [S-1], [S-3].</p>
  <h4>Keterkaitan</h4><p>Menyambung kerangka berurutan Bab 1D ke tahap pemodelan RSM Bab 18B.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Ekspansi ke CCD/RSM dan Validasi Model Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas eksperimen terhadap 3 faktor vital ($v_c, f, r_\varepsilon$) untuk memetakan kelengkungan permukaan secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA kuadratik, memvalidasi $R^2_{adj}$ dan $R^2_{pred}$, serta memeriksa plot residu sebelum optimasi.</p>
  <h4>Poin bahasan</h4><p>Transisi ke desain CCD/CCF ($k=3$, 20 run atau CCF 17-20 run); seleksi suku model hierarkis; pengecekan $p$-value *lack-of-fit* lebih dari 0,05; diagnostik normalitas dan homoskedastisitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Model kuadratik tereduksi memuat suku linier ($x_1, x_2, x_3$), interaksi signifikan ($x_1 x_2$), dan suku kelengkungan ($x_1^2, x_2^2$) dengan $df_E$ memadai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus model untuk optimasi: $p_{LOF}$ lebih dari 0,05, $R^2_{adj}$ lebih dari 0,85, selisih $|R^2_{adj}-R^2_{pred}|$ kurang dari 0,20, serta seluruh $|d_i|$ kurang dari 3,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Model tereduksi menghasilkan $R^2=0{,}94$, $R^2_{adj}=0{,}91$, $R^2_{pred}=0{,}87$, dan $p_{LOF}=0{,}31$. Plot Q-Q residu lurus dan tidak ada pola corong terhadap nilai terprediksi. Latihan: bila $p_{LOF}=0{,}01$, tindakan apa yang wajib diambil sebelum menjalankan fungsi *desirability*? Jawaban: periksa pencilan, transformasi respons Box-Cox (Bab 6B), atau pertimbangkan suku orde lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan matriks OLS dari Bab 15A. Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan numerik langsung bagi optimasi multi-respons Bab 18C.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Optimasi Multi-Respons dan Penetapan Setelan Optimum</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik kompromi terbaik antara kekasaran permukaan ($R_a$) dan laju pelepasan material ($MRR$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan fungsi *desirability* komposit dan menerjemahkan koordinat terkode optimum kembali ke parameter mesin CNC.</p>
  <h4>Poin bahasan</h4><p>Fungsi tujuan ganda ($R_a$ minimisasi, $MRR$ maksimisasi); penetapan batas target dan bobot; konversi balik $(x_1^*, x_2^*, x_3^*)$ ke satuan asli; pemeriksaan margin keamanan pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelan optimum rekomendasi adalah kombinasi parameter terkendali yang memaksimalkan *composite desirability* $D = (d_{R_a} \cdot d_{MRR})^{1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi balik: $v_c^* = 150 + 25 x_1^*$, $f^* = 0{,}15 + 0{,}05 x_2^*$, $r_\varepsilon^* = 0{,}60 + 0{,}20 x_3^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Optimasi memberi $(x_1^*, x_2^*, x_3^*) = (+0{,}60,\; -0{,}40,\; +1{,}00)$, sehingga setelan CNC menjadi $v_c^* = 165$ m/min, $f^* = 0{,}13$ mm/rev, $r_\varepsilon^* = 0{,}80$ mm (serta $a_p = 1{,}40$ mm). Prediksi: $\hat{R}_a = 1{,}08\,\mu$m ($d_1=0{,}88$) dan $MRR = 165\times 0{,}13\times 1{,}40 = 30{,}03$ cm$^3$/min ($d_2=0{,}50$ pada batas bawah 30), menghasilkan $D=0{,}66$. Latihan: cek apakah $v_c^*$ dan $f^*$ berada di dalam jendela aman pabrikan. Jawaban: ya, keduanya berada di dalam rentang eksperimen $[125, 175]$ dan $[0{,}10, 0{,}20]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan optimasi biaya keausan pahat per unit secara terperinci (lihat Buku 57). Rujukan: [S-1], [S-4].</p>
  <h4>Keterkaitan</h4><p>Menyambung prosedur Derringer-Suich dari Bab 16E.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Uji Konfirmasi Independen dan Verifikasi Interval Prediksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan di lantai produksi bahwa setelan baru benar-benar memberikan hasil yang diprediksi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan $m=5$ poros konfirmasi independen dan menguji kesesuaian rata-ratanya terhadap interval prediksi 95%.</p>
  <h4>Poin bahasan</h4><p>Pengambilan 5 sampel konfirmasi pada hari terpisah; penghitungan rata-rata dan simpangan baku aktual; pembandingan dengan PI 95%; pembaruan nilai $C_{pk}$ untuk serah terima.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konfirmasi dinyatakan lulus apabila rata-rata konfirmasi $\bar{y}_{conf}$ jatuh di dalam PI 95% prediksi model dan simpangan baku aktual sebanding dengan $s$ model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m=5$ run konfirmasi dengan $\hat{y}_0=1{,}08\,\mu$m dan PI 95% $[0{,}97;\; 1{,}19]\,\mu$m, cek apakah $\bar{y}_{conf}$ berada di antara 0,97 dan 1,19 $\mu$m.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima poros konfirmasi menghasilkan $R_a$: 1,06; 1,11; 1,09; 1,07; dan 1,12 $\mu$m ($\bar{y}_{conf}=1{,}09\,\mu$m, $s_{conf}=0{,}025\,\mu$m). Nilai 1,09 berada tepat di tengah PI $[0{,}97;\; 1{,}19]$ sehingga model terbukti akurat dan penurunan cacat tervalidasi. Latihan: sebutkan tindakan jika rata-rata konfirmasi justru 1,28 $\mu$m. Jawaban: jangan merilis SOP baru; investigasi apakah ada perbedaan batch baja, keausan pahat, atau suhu pendingin antar-minggu.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kelanjutan jangka panjang kapabilitas $C_{pk}$ diserahkan ke Buku 53. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung kriteria validasi Bab 3E dan Bab 15E.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5: Standardisasi SOP dan Transisi ke Peta Kendali (SPC)</h3></summary>
  <p><strong>Catatan:</strong> Mengunci keuntungan DOE agar setelan tidak kembali hanyut ke kebiasaan lama operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana transisi hasil DOE ke dokumen standar kerja (SOP), pemantauan peta kendali SPC, dan evaluasi ekonomi mutu.</p>
  <h4>Poin bahasan</h4><p>Pembaruan parameter baku CNC pada SOP mesin; penentuan parameter pemantauan $\bar{X}-R$ di lini (rujuk Buku 54); pelaporan penghematan scrap ke tim Biaya Mutu (rujuk Buku 57); daftar periksa penutupan studi DOE.</p>
  <h4>Definisi &amp; notasi</h4><p>Serah terima DOE ke operasi adalah proses pengalihan tanggung jawab kendali parameter $(v_c^*, f^*, a_p, r_\varepsilon^*)$ dari tim proyek ke supervisor produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga indikator keberlanjutan pasca-DOE: (1) kepatuhan setelan CNC aktual dalam $\pm 2\%$ dari target, (2) stabilitas peta kendali $R_a$ (Buku 54), dan (3) penurunan biaya scrap dan *rework* bulanan (Buku 57).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah uji konfirmasi lulus, parameter $(165,\; 0{,}13,\; 1{,}40,\; 0{,}80)$ dikunci sebagai program default pada pengontrol CNC, operator dilatih cara verifikasi radius sisipan, dan tim mutu mulai memantau $R_a$ tiap 20 poros pada peta $\bar{X}-R$ dengan target $1{,}09\,\mu$m. Latihan: sebutkan satu risiko utama jika parameter tidak dikunci di program CNC pasca-DOE. Jawaban: operator kembali menggunakan setelan lama akibat kebiasaan pribadi sehingga perbaikan hilang dalam hitungan minggu.</p>
  <h4>Batas Cakupan</h4><p>Perancangan batas kendali UCL/LCL peta SPC secara rinci dibahas pada Buku 54, dan penghitungan COPQ pada Buku 57. Rujukan: [S-1], [S-2].</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 56 dan menyambungkan pembaca ke Buku 54 (SPC) dan Buku 57 (Biaya Mutu).</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<ol>
<li><strong>[S-1] Montgomery, D. C. (2019).</strong> Design and Analysis of Experiments (10th ed.). Hoboken, NJ: John Wiley & Sons. ISBN 978-1-119-49244-3. Tautan: <a href="https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/design-and-analysis-of-experiments-10th-edition-p-9781119492443">https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/design-and-analysis-of-experiments-10th-edition-p-9781119492443</a></li>
<li><strong>[S-2] ISO (2013).</strong> ISO 3534-3:2013 - Statistics - Vocabulary and symbols - Part 3: Design of experiments. International Organization for Standardization. Tautan: <a href="https://cdn.standards.iteh.ai/samples/44245/c3944ff7693e4892b1b838dfb723ee92/ISO-3534-3-2013.pdf">https://cdn.standards.iteh.ai/samples/44245/c3944ff7693e4892b1b838dfb723ee92/ISO-3534-3-2013.pdf</a></li>
<li><strong>[S-3] NIST/SEMATECH (2012, diakses 2026).</strong> e-Handbook of Statistical Methods, Section 5.3.3.4: Fractional Factorial Designs and Design Resolution. Tautan: <a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3344.htm">https://www.itl.nist.gov/div898/handbook/pri/section3/pri3344.htm</a></li>
<li><strong>[S-4] NIST/SEMATECH (2012, diakses 2026).</strong> e-Handbook of Statistical Methods, Section 5.3.3.6.1: Central Composite Designs (CCD). Tautan: <a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3361.htm">https://www.itl.nist.gov/div898/handbook/pri/section3/pri3361.htm</a></li>
<li><strong>[S-5] NIST/SEMATECH (2012, diakses 2026).</strong> e-Handbook of Statistical Methods, Section 5.3.3.6.2: Box-Behnken Designs. Tautan: <a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3362.htm">https://www.itl.nist.gov/div898/handbook/pri/section3/pri3362.htm</a></li>
<li><strong>[S-6] NIST/SEMATECH (2012, diakses 2026).</strong> e-Handbook of Statistical Methods, Section 7.4.7.1: Tukey's Method for Multiple Comparisons. Tautan: <a href="https://www.itl.nist.gov/div898/handbook/prc/section4/prc471.htm">https://www.itl.nist.gov/div898/handbook/prc/section4/prc471.htm</a></li>
<li><strong>[S-7] NIST/SEMATECH (2012, diakses 2026).</strong> e-Handbook of Statistical Methods, Section 5.5.6: What are Taguchi Designs? Tautan: <a href="https://www.itl.nist.gov/div898/handbook/pri/section5/pri56.htm">https://www.itl.nist.gov/div898/handbook/pri/section5/pri56.htm</a></li>
</ol>
</details>
