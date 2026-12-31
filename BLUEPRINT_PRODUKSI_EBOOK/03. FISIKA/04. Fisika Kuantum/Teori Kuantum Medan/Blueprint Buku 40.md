<h1>Renormalisasi dan Group Renormalisasi (RG)</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Divergensi UV di loop; regularisasi Pauli-Villars dan dim reg; renormalisasi charge dan mass; RG flow dan fixed points. TIDAK membahas lattice QCD (belum dialokasikan — kandidat buku baru).</p>

<details>
<summary><h2>Bab 1: Divergensi Ultraviolet (UV) dan Analisis Derajat Divergensi</h2></summary>

<p><strong>Catatan:</strong> Mengidentifikasi asal divergensi loop pada teori medan kuantum, menghitung derajat divergensi dangkal D, dan memetakan diagram primitif. Seluruh pembahasan Bab 1 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Integral Loop Momentum dan Kemunculan Divergensi UV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga untuk menyelesaikan soal Integral Loop Momentum dan Kemunculan Divergensi UV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga.</li>
    <li>Integral Loop Momentum dan Kemunculan Divergensi UV: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Callan%E2%80%93Symanzik_equation | Peskin-Schroeder.</li>
    <li>Latihan inti: Tentukan derajat divergensi integral self-energy skalar int d^4k / (k^2 - m^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penegasan arti integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga memisahkan efek divergensi ultraviolet dari sifat makroskopis inframerah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Tentukan derajat divergensi integral self-energy skalar int d^4k / (k^2 - m^2). Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup dikunci pada integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga; bahasan numerik non-perturbatif kisi menjadi kandidat buku baru.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Callan%E2%80%93Symanzik_equation | Peskin-Schroeder</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter integral d^4k / (k^2 - m^2)^n pada batas k -&gt; tak hingga MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>B. Derajat Divergensi Dangkal (Superficial Degree) D pada QED dan phi^4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Derajat Divergensi Dangkal (Superficial Degree) D pada QED dan phi^4 menggunakan rumus D = 4 - (3/2)E_f - E_gamma pada QED 4D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole rumus D = 4 - (3/2)E_f - E_gamma pada QED 4D.</li>
    <li>Derajat Divergensi Dangkal (Superficial Degree) D pada QED dan phi^4: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Buktikan mengapa hanya empat topologi diagram QED yang memiliki D &gt;= 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta rumus D = 4 - (3/2)E_f - E_gamma pada QED 4D dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas rumus D = 4 - (3/2)E_f - E_gamma pada QED 4D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Buktikan mengapa hanya empat topologi diagram QED yang memiliki D &gt;= 0. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Derajat Divergensi Dangkal (Superficial Degree) D pada QED dan phi^4 tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter rumus D = 4 - (3/2)E_f - E_gamma pada QED 4D MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi Teori: Super-Renormalisabel, Renormalisabel, Non-Renormalisabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai tanda dimensi massa konstanta kopling [g] &gt; 0, = 0, &lt; 0 saat meninjau aliran skala Klasifikasi Teori: Super-Renormalisabel, Renormalisabel, Non-Renormalisabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik tanda dimensi massa konstanta kopling [g] &gt; 0, = 0, &lt; 0.</li>
    <li>Klasifikasi Teori: Super-Renormalisabel, Renormalisabel, Non-Renormalisabel: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Tentukan dimensi massa [lambda] untuk interaksi phi^n pada ruang-waktu d dimensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 1 menegaskan makna tanda dimensi massa konstanta kopling [g] &gt; 0, = 0, &lt; 0 supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi tanda dimensi massa konstanta kopling [g] &gt; 0, = 0, &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Tentukan dimensi massa [lambda] untuk interaksi phi^n pada ruang-waktu d dimensi. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter tanda dimensi massa konstanta kopling [g] &gt; 0, = 0, &lt; 0 MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>D. Batas Kuat Teorema Weinberg tentang Konvergensi Integral Feynman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Batas Kuat Teorema Weinberg tentang Konvergensi Integral Feynman lewat syarat semua subdiagram memiliki derajat divergensi negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala syarat semua subdiagram memiliki derajat divergensi negatif.</li>
    <li>Batas Kuat Teorema Weinberg tentang Konvergensi Integral Feynman: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg (1960).</li>
    <li>Latihan inti: Berikan contoh diagram dengan D &lt; 0 tetapi tetap mengandung subdiagram divergen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional syarat semua subdiagram memiliki derajat divergensi negatif dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk syarat semua subdiagram memiliki derajat divergensi negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Berikan contoh diagram dengan D &lt; 0 tetapi tetap mengandung subdiagram divergen. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek syarat semua subdiagram memiliki derajat divergensi negatif pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg (1960)</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter syarat semua subdiagram memiliki derajat divergensi negatif MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>E. Divergensi Tumpang-Tindih (Overlapping) dan Hutan Zimmermann</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan subdiagram bersarang (nested), terpisah (disjoint), dan tumpang-tindih (overlapping), lalu menerapkan resep pengurangan BPHZ menggunakan hutan Zimmermann untuk menghasilkan integrand dua-loop yang berhingga secara lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi topologi subdiagram 1PI yang berbagi propagator internal pada diagram multi-loop.</li>
    <li>Definisi formal hutan (forest) sebagai himpunan subdiagram tak-saling-tumpang-tindih beserta hutan normal dan hutan penuh.</li>
    <li>Konstruksi operator Taylor t_gamma sesuai derajat divergensi dangkal omega(gamma) untuk setiap subdiagram.</li>
    <li>Urutan pengurangan rekursif Bogoliubov-Parasiuk-Hepp-Zimmermann (operasi R-bar dan R) tanpa menghitung ulang potongan tumpang-tindih.</li>
    <li>Contoh klasik penghapusan suku logaritma non-lokal pada koreksi diri-energi dua-loop skalar dan QED.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma menyatakan diagram 1PI induk; gamma_i adalah subdiagram divergen dengan omega(gamma_i) &gt;= 0; F(Gamma) adalah keluarga seluruh hutan Zimmermann; t_gamma adalah operator proyeksi Taylor momentum eksternal hingga orde omega(gamma); R_Gamma adalah integrand terkurangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis R_Gamma = sum_{U in F(Gamma)} prod_{gamma in U} (-t_gamma) I_Gamma dengan pengurutan inklusi dari subdiagram terdalam ke terluar. Pertama, daftarkan semua gamma dengan omega(gamma) &gt;= 0. Kedua, bentuk seluruh hutan termasuk hutan kosong. Ketiga, evaluasi tanda (-1)^{|U|} dan terapkan t_gamma secara berurutan. Keempat, periksa pembatalan divergensi sub-loop dengan teorema Weinberg.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar seluruh hutan Zimmermann untuk diagram dua-loop matahari terbit (sunset) pada teori skalar phi^4 serta koreksi dua-loop fermion QED yang memiliki tiga subdiagram vertex dan self-energy tumpang-tindih; tunjukkan suku non-lokal k^2 ln(k^2/Lambda^2) saling meniadakan pada hasil akhir R_Gamma.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada teorema konvergensi BPHZ dan pengurangan topologi tumpang-tindih dalam ruang momentum kontinu Euclidean maupun Minkowski; formalisme kisi (lattice) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan klasifikasi derajat divergensi dangkal pada subbab sebelumnya serta menjadi landasan bukti renormalisabilitas semua-orde pada bab teori counterterm dan identitas Slavnov-Taylor. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Pengantar BPHZ dan Renormalisasi</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan paling sering adalah memasukkan pasangan subdiagram tumpang-tindih ke dalam satu hutan yang sama, atau melupakan urutan aplikasi operator t_gamma dari subdiagram kecil menuju diagram induk sehingga sisa divergensi sub-loop tetap muncul.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Regularisasi Cutoff dan Pauli-Villars</h2></summary>

<p><strong>Catatan:</strong> Teknik pemotongan momentum Euclidean Lambda serta medan pengatur hantu Pauli-Villars yang menjaga invariansi gauge. Seluruh pembahasan Bab 2 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Rotasi Wick dan Cutoff Momentum Euclidean Lambda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda di Rotasi Wick dan Cutoff Momentum Euclidean Lambda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda.</li>
    <li>Rotasi Wick dan Cutoff Momentum Euclidean Lambda: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Evaluasi int_0^Lambda k_E^3 dk_E / (k_E^2 + m^2)^2 dalam bentuk analitik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penegasan arti pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda memisahkan efek divergensi ultraviolet dari sifat makroskopis inframerah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Evaluasi int_0^Lambda k_E^3 dk_E / (k_E^2 + m^2)^2 dalam bentuk analitik. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup dikunci pada pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda; bahasan numerik non-perturbatif kisi menjadi kandidat buku baru.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (Regularisasi Cutoff dan Pauli-Villars); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada pemisahan k^0 = i k_E^0 dan integrasi bola 4D berjari-jari Lambda.</p>

  </details>

  <details>
  <summary><h3>B. Masalah Pelanggaran Invariansi Gauge oleh Cutoff Tajam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian kemunculan suku massa foton palsu sebanding Lambda^2 agar pembaca cermat mengevaluasi Masalah Pelanggaran Invariansi Gauge oleh Cutoff Tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku kemunculan suku massa foton palsu sebanding Lambda^2.</li>
    <li>Masalah Pelanggaran Invariansi Gauge oleh Cutoff Tajam: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tunjukkan suku g_{mu nu} Lambda^2 yang merusak syarat transversalitas q^mu Pi_{mu nu} = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta kemunculan suku massa foton palsu sebanding Lambda^2 dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung kemunculan suku massa foton palsu sebanding Lambda^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Tunjukkan suku g_{mu nu} Lambda^2 yang merusak syarat transversalitas q^mu Pi_{mu nu} = 0. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Masalah Pelanggaran Invariansi Gauge oleh Cutoff Tajam tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (Regularisasi Cutoff dan Pauli-Villars); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada kemunculan suku massa foton palsu sebanding Lambda^2.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme Medan Pengatur Pauli-Villars</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan penambahan propagator bermassa besar M dengan bobot -1 untuk menyelesaikan soal Mekanisme Medan Pengatur Pauli-Villars.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis penambahan propagator bermassa besar M dengan bobot -1.</li>
    <li>Mekanisme Medan Pengatur Pauli-Villars: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Pauli-Villars (1949).</li>
    <li>Latihan inti: Hitung selisih 1/(k^2 - m^2) - 1/(k^2 - M^2) dan cek perilaku di k &gt;&gt; M.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 2 menegaskan makna penambahan propagator bermassa besar M dengan bobot -1 supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup penambahan propagator bermassa besar M dengan bobot -1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Hitung selisih 1/(k^2 - m^2) - 1/(k^2 - M^2) dan cek perilaku di k &gt;&gt; M. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (Regularisasi Cutoff dan Pauli-Villars); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Pauli-Villars (1949)</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada penambahan propagator bermassa besar M dengan bobot -1.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan Pauli-Villars pada Polarisasi Vakum QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Penerapan Pauli-Villars pada Polarisasi Vakum QED menggunakan pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit.</li>
    <li>Penerapan Pauli-Villars pada Polarisasi Vakum QED: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Verifikasi bahwa suku logaritmik ln(M^2/m^2) bebas dari divergensi kuadratik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Verifikasi bahwa suku logaritmik ln(M^2/m^2) bebas dari divergensi kuadratik. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (Regularisasi Cutoff dan Pauli-Villars); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada pemulihan identitas Ward q^mu Pi_{mu nu} = 0 secara eksplisit.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Pauli-Villars untuk Teori Gauge Non-Abelian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai kesulitan mempertahankan invariansi BRST pada orde loop lanjut saat meninjau aliran skala Keterbatasan Pauli-Villars untuk Teori Gauge Non-Abelian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku kesulitan mempertahankan invariansi BRST pada orde loop lanjut.</li>
    <li>Keterbatasan Pauli-Villars untuk Teori Gauge Non-Abelian: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Bandingkan kelebihan Pauli-Villars di QED satu-loop terhadap dimensional regularization.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: kesulitan mempertahankan invariansi BRST pada orde loop lanjut; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi kesulitan mempertahankan invariansi BRST pada orde loop lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Bandingkan kelebihan Pauli-Villars di QED satu-loop terhadap dimensional regularization. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Keterbatasan Pauli-Villars untuk Teori Gauge Non-Abelian di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2 (Regularisasi Cutoff dan Pauli-Villars); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada kesulitan mempertahankan invariansi BRST pada orde loop lanjut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Regularisasi Dimensi (Dimensional Regularization)</h2></summary>

<p><strong>Catatan:</strong> Metode baku 't Hooft-Veltman di d = 4 - 2*epsilon dimensi: parameter Feynman, fungsi Gamma, dan skala massa mu. Seluruh pembahasan Bab 3 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Lanjutan Analitik ke d = 4 - 2 epsilon Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Lanjutan Analitik ke d = 4 - 2 epsilon Dimensi memakai pengenalan skala massa mu dan kopling tak-berdimensi g_0 = mu^epsilon g.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik pengenalan skala massa mu dan kopling tak-berdimensi g_0 = mu^epsilon g.</li>
    <li>Lanjutan Analitik ke d = 4 - 2 epsilon Dimensi: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | 't Hooft-Veltman (1972).</li>
    <li>Latihan inti: Verifikasi dimensi massa medan skalar [phi] = (d-2)/2 dan [lambda] = 4-d.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penegasan arti pengenalan skala massa mu dan kopling tak-berdimensi g_0 = mu^epsilon g memisahkan efek divergensi ultraviolet dari sifat makroskopis inframerah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi pengenalan skala massa mu dan kopling tak-berdimensi g_0 = mu^epsilon g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Verifikasi dimensi massa medan skalar [phi] = (d-2)/2 dan [lambda] = 4-d. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup dikunci pada pengenalan skala massa mu dan kopling tak-berdimensi g_0 = mu^epsilon g; bahasan numerik non-perturbatif kisi menjadi kandidat buku baru.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | 't Hooft-Veltman (1972)</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Lanjutan Analitik ke d = 4 - 2 epsilon Dimensi.</p>

  </details>

  <details>
  <summary><h3>B. Parameterisasi Feynman dan Pergeseran Momentum Loop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Parameterisasi Feynman dan Pergeseran Momentum Loop beserta nilai parameter rumus 1/(AB) = int_0^1 dx / [xA + (1-x)B]^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter rumus 1/(AB) = int_0^1 dx / [xA + (1-x)B]^2.</li>
    <li>Parameterisasi Feynman dan Pergeseran Momentum Loop: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Gabungkan dua propagator k^2 - m^2 dan (k-p)^2 - m^2 memakai satu parameter x.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta rumus 1/(AB) = int_0^1 dx / [xA + (1-x)B]^2 dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas rumus 1/(AB) = int_0^1 dx / [xA + (1-x)B]^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Gabungkan dua propagator k^2 - m^2 dan (k-p)^2 - m^2 memakai satu parameter x. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Parameterisasi Feynman dan Pergeseran Momentum Loop tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Parameterisasi Feynman dan Pergeseran Momentum Loop.</p>

  </details>

  <details>
  <summary><h3>C. Integral Master d-Dimensi dan Fungsi Gamma Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan ekspansi Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon) di Integral Master d-Dimensi dan Fungsi Gamma Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas ekspansi Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon).</li>
    <li>Integral Master d-Dimensi dan Fungsi Gamma Euler: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Evaluasi pole 1/epsilon dan bagian hingga pada int d^d l / (l^2 + Delta)^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 3 menegaskan makna ekspansi Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon) supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi ekspansi Gamma(epsilon) = 1/epsilon - gamma_E + O(epsilon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Evaluasi pole 1/epsilon dan bagian hingga pada int d^d l / (l^2 + Delta)^2. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Integral Master d-Dimensi dan Fungsi Gamma Euler.</p>

  </details>

  <details>
  <summary><h3>D. Aljabar Matriks Dirac dalam d Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian gamma^mu gamma_mu = d dan gamma^mu gamma^nu gamma_mu = (2-d) gamma^nu agar pembaca cermat mengevaluasi Aljabar Matriks Dirac dalam d Dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik gamma^mu gamma_mu = d dan gamma^mu gamma^nu gamma_mu = (2-d) gamma^nu.</li>
    <li>Aljabar Matriks Dirac dalam d Dimensi: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Sederhanakan kontraksi gamma^mu gamma^alpha gamma^beta gamma_mu di d = 4 - 2 epsilon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional gamma^mu gamma_mu = d dan gamma^mu gamma^nu gamma_mu = (2-d) gamma^nu dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk gamma^mu gamma_mu = d dan gamma^mu gamma^nu gamma_mu = (2-d) gamma^nu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Sederhanakan kontraksi gamma^mu gamma^alpha gamma^beta gamma_mu di d = 4 - 2 epsilon. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek gamma^mu gamma_mu = d dan gamma^mu gamma^nu gamma_mu = (2-d) gamma^nu pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Aljabar Matriks Dirac dalam d Dimensi.</p>

  </details>

  <details>
  <summary><h3>E. Masalah gamma^5 di Dimensi Kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan skema HVBM ('t Hooft-Veltman-Breitenlohner-Maison) untuk teori kiral untuk menyelesaikan soal Masalah gamma^5 di Dimensi Kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter skema HVBM ('t Hooft-Veltman-Breitenlohner-Maison) untuk teori kiral.</li>
    <li>Masalah gamma^5 di Dimensi Kontinu: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Jelaskan mengapa antikomutator {gamma^5, gamma^mu}=0 bertentangan dengan trace di d!=4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: skema HVBM ('t Hooft-Veltman-Breitenlohner-Maison) untuk teori kiral; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi skema HVBM ('t Hooft-Veltman-Breitenlohner-Maison) untuk teori kiral.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Jelaskan mengapa antikomutator {gamma^5, gamma^mu}=0 bertentangan dengan trace di d!=4. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Masalah gamma^5 di Dimensi Kontinu di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Masalah gamma^5 di Dimensi Kontinu.</p>

  </details>

  <details>
  <summary><h3>F. Keunggulan Invariansi Gauge pada Dimensional Regularization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Keunggulan Invariansi Gauge pada Dimensional Regularization menggunakan tidak muncul divergensi kuadratik yang merusak simetri Ward/BRST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas tidak muncul divergensi kuadratik yang merusak simetri Ward/BRST.</li>
    <li>Keunggulan Invariansi Gauge pada Dimensional Regularization: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tunjukkan integral tak berskala int d^d k / (k^2)^n bernilai nol di dim reg.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis tidak muncul divergensi kuadratik yang merusak simetri Ward/BRST diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung tidak muncul divergensi kuadratik yang merusak simetri Ward/BRST.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Tunjukkan integral tak berskala int d^d k / (k^2)^n bernilai nol di dim reg. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Keunggulan Invariansi Gauge pada Dimensional Regularization sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 3 (Regularisasi Dimensi (Dimensional Regularization)) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Keunggulan Invariansi Gauge pada Dimensional Regularization.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teori Perturbasi Ber-Counterterm pada phi^4</h2></summary>

<p><strong>Catatan:</strong> Langkah penuh renormalisasi satu-loop teori skalar lambda*phi^4: parameter telanjang (bare), counterterm, dan syarat renormalisasi. Seluruh pembahasan Bab 4 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Hubungan Medan dan Parameter Telanjang vs Ter-renormalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan phi_0 = Z^(1/2) phi, m_0^2 = Z_m m^2, lambda_0 = Z_lambda lambda secara terstruktur guna membedah prinsip Hubungan Medan dan Parameter Telanjang vs Ter-renormalisasi di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas phi_0 = Z^(1/2) phi, m_0^2 = Z_m m^2, lambda_0 = Z_lambda lambda.</li>
    <li>Hubungan Medan dan Parameter Telanjang vs Ter-renormalisasi: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Pecah Lagrangian phi^4 menjadi L_ren + L_counterterm secara eksplisit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta phi_0 = Z^(1/2) phi, m_0^2 = Z_m m^2, lambda_0 = Z_lambda lambda dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung phi_0 = Z^(1/2) phi, m_0^2 = Z_m m^2, lambda_0 = Z_lambda lambda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Pecah Lagrangian phi^4 menjadi L_ren + L_counterterm secara eksplisit. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Hubungan Medan dan Parameter Telanjang vs Ter-renormalisasi tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 4 (Teori Perturbasi Ber-Counterterm pada phi^4); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada phi_0 = Z^(1/2) phi, m_0^2 = Z_m m^2, lambda_0 = Z_lambda lambda.</p>

  </details>

  <details>
  <summary><h3>B. Koreksi Satu-Loop Massa (Tadpole) dan Counterterm delta_m^2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Koreksi Satu-Loop Massa (Tadpole) dan Counterterm delta_m^2 memakai penghapusan pole 1/epsilon dari diagram gelembung satu-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik penghapusan pole 1/epsilon dari diagram gelembung satu-loop.</li>
    <li>Koreksi Satu-Loop Massa (Tadpole) dan Counterterm delta_m^2: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Hitung nilai delta_m^2 pada skema MS untuk teori skalar bermassa m.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 4 menegaskan makna penghapusan pole 1/epsilon dari diagram gelembung satu-loop supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup penghapusan pole 1/epsilon dari diagram gelembung satu-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Hitung nilai delta_m^2 pada skema MS untuk teori skalar bermassa m. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 4 (Teori Perturbasi Ber-Counterterm pada phi^4); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada penghapusan pole 1/epsilon dari diagram gelembung satu-loop.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Satu-Loop Verteks 4-Titik (Saluran s, t, u)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Koreksi Satu-Loop Verteks 4-Titik (Saluran s, t, u) beserta nilai parameter delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta).</li>
    <li>Koreksi Satu-Loop Verteks 4-Titik (Saluran s, t, u): analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Verifikasi faktor simetri 1/2 dan tiga saluran (s, t, u) yang menghasilkan angka 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta) dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Verifikasi faktor simetri 1/2 dan tiga saluran (s, t, u) yang menghasilkan angka 3. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta) pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 4 (Teori Perturbasi Ber-Counterterm pada phi^4); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada delta_lambda = (3 lambda^2 / (32 pi^2)) (1/epsilon + konstanta).</p>

  </details>

  <details>
  <summary><h3>D. Renormalisasi Kuat Medan Z pada Dua-Loop (Sunset Diagram)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan mengapa delta_Z = 0 di satu-loop phi^4 namun muncul di dua-loop di Renormalisasi Kuat Medan Z pada Dua-Loop (Sunset Diagram).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas mengapa delta_Z = 0 di satu-loop phi^4 namun muncul di dua-loop.</li>
    <li>Renormalisasi Kuat Medan Z pada Dua-Loop (Sunset Diagram): analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2.</li>
    <li>Latihan inti: Jelaskan alasan diagram tadpole tidak bergantung pada momentum luar p^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: mengapa delta_Z = 0 di satu-loop phi^4 namun muncul di dua-loop; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi mengapa delta_Z = 0 di satu-loop phi^4 namun muncul di dua-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Jelaskan alasan diagram tadpole tidak bergantung pada momentum luar p^2. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Renormalisasi Kuat Medan Z pada Dua-Loop (Sunset Diagram) di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 4 (Teori Perturbasi Ber-Counterterm pada phi^4); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada mengapa delta_Z = 0 di satu-loop phi^4 namun muncul di dua-loop.</p>

  </details>

  <details>
  <summary><h3>E. Skema On-Shell vs MS vs MS-bar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian perbedaan konstanta hingga gamma_E - ln(4 pi) pada pengurangan minimal agar pembaca cermat mengevaluasi Skema On-Shell vs MS vs MS-bar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik perbedaan konstanta hingga gamma_E - ln(4 pi) pada pengurangan minimal.</li>
    <li>Skema On-Shell vs MS vs MS-bar: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Bandingkan suku pengurangan pole pada MS, MS-bar, dan syarat on-shell p^2 = m^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis perbedaan konstanta hingga gamma_E - ln(4 pi) pada pengurangan minimal diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas perbedaan konstanta hingga gamma_E - ln(4 pi) pada pengurangan minimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Bandingkan suku pengurangan pole pada MS, MS-bar, dan syarat on-shell p^2 = m^2. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Skema On-Shell vs MS vs MS-bar sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 4 (Teori Perturbasi Ber-Counterterm pada phi^4); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada perbedaan konstanta hingga gamma_E - ln(4 pi) pada pengurangan minimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop</h2></summary>

<p><strong>Catatan:</strong> Tiga divergensi primitif QED (Z_1, Z_2, Z_3), identitas Ward-Takahashi (Z_1 = Z_2), dan makna fisis charge screening. Seluruh pembahasan Bab 5 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3 bertumpu pada Pi^{mu nu}(q) = (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole Pi^{mu nu}(q) = (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2).</li>
    <li>Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Hitung konstanta Z_3 = 1 - (e^2 / (12 pi^2)) (1/epsilon) pada satu-loop.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta Pi^{mu nu}(q) = (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2) dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas Pi^{mu nu}(q) = (q^2 g^{mu nu} - q^mu q^nu) Pi(q^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Hitung konstanta Z_3 = 1 - (e^2 / (12 pi^2)) (1/epsilon) pada satu-loop. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3 tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 5 (Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop) secara konsisten dalam seri Fisika Kuantum. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Polarisasi Vakum Foton dan Renormalisasi Muatan Z_3.</p>

  </details>

  <details>
  <summary><h3>B. Energi Diri Elektron (Self-Energy) dan Renormalisasi Massa Z_m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri pergeseran pole propagator elektron dari m_0 ke massa fisik m bagi kasus loop pada Energi Diri Elektron (Self-Energy) dan Renormalisasi Massa Z_m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik pergeseran pole propagator elektron dari m_0 ke massa fisik m.</li>
    <li>Energi Diri Elektron (Self-Energy) dan Renormalisasi Massa Z_m: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tunjukkan divergensi logaritmik delta_m / m akibat simetri kiral m-&gt;0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 5 menegaskan makna pergeseran pole propagator elektron dari m_0 ke massa fisik m supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi pergeseran pole propagator elektron dari m_0 ke massa fisik m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Tunjukkan divergensi logaritmik delta_m / m akibat simetri kiral m-&gt;0. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 5 (Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Energi Diri Elektron (Self-Energy) dan Renormalisasi Massa Z_m.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Verteks Gamma^{mu} dan Momen Magnetik Anomali Schwinger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan ekstraksi F_2(0) = alpha / (2 pi) ~ 0,0011614 bebas divergensi UV secara terstruktur guna membedah prinsip Koreksi Verteks Gamma^{mu} dan Momen Magnetik Anomali Schwinger di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala ekstraksi F_2(0) = alpha / (2 pi) ~ 0,0011614 bebas divergensi UV.</li>
    <li>Koreksi Verteks Gamma^{mu} dan Momen Magnetik Anomali Schwinger: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwinger (1948).</li>
    <li>Latihan inti: Hitung nilai g - 2 = alpha / pi secara numerik dari alpha = 1/137,036.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional ekstraksi F_2(0) = alpha / (2 pi) ~ 0,0011614 bebas divergensi UV dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk ekstraksi F_2(0) = alpha / (2 pi) ~ 0,0011614 bebas divergensi UV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Hitung nilai g - 2 = alpha / pi secara numerik dari alpha = 1/137,036. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek ekstraksi F_2(0) = alpha / (2 pi) ~ 0,0011614 bebas divergensi UV pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 5 (Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop) secara konsisten dalam seri Fisika Kuantum. Sumber: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwinger (1948)</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Koreksi Verteks Gamma^{mu} dan Momen Magnetik Anomali Schwinger.</p>

  </details>

  <details>
  <summary><h3>D. Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2 memakai konsekuensi invariansi gauge: e_0 = Z_3^(-1/2) e (universalitas muatan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole konsekuensi invariansi gauge: e_0 = Z_3^(-1/2) e (universalitas muatan).</li>
    <li>Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Ward (1950).</li>
    <li>Latihan inti: Jelaskan mengapa muatan elektron dan proton mengalami penyaringan yang identik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: konsekuensi invariansi gauge: e_0 = Z_3^(-1/2) e (universalitas muatan); lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi konsekuensi invariansi gauge: e_0 = Z_3^(-1/2) e (universalitas muatan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Jelaskan mengapa muatan elektron dan proton mengalami penyaringan yang identik. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2 di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 5 (Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Ward (1950)</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Identitas Ward-Takahashi dan Pembuktian Z_1 = Z_2.</p>

  </details>

  <details>
  <summary><h3>E. Pergeseran Lamb (Lamb Shift) dan Potensial Uehling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Pergeseran Lamb (Lamb Shift) dan Potensial Uehling beserta nilai parameter efek fisik polarisasi vakum memodifikasi potensial Coulomb jarak pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik efek fisik polarisasi vakum memodifikasi potensial Coulomb jarak pendek.</li>
    <li>Pergeseran Lamb (Lamb Shift) dan Potensial Uehling: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | Uehling (1935).</li>
    <li>Latihan inti: Evaluasi arah koreksi energi pada orbital 2S vs 2P atom hidrogen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis efek fisik polarisasi vakum memodifikasi potensial Coulomb jarak pendek diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung efek fisik polarisasi vakum memodifikasi potensial Coulomb jarak pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Evaluasi arah koreksi energi pada orbital 2S vs 2P atom hidrogen. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Pergeseran Lamb (Lamb Shift) dan Potensial Uehling sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 5 (Renormalisasi Elektrodinamika Kuantum (QED) Satu-Loop) secara konsisten dalam seri Fisika Kuantum. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | Uehling (1935)</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Pergeseran Lamb (Lamb Shift) dan Potensial Uehling.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Persamaan Callan-Symanzik dan Fungsi Beta</h2></summary>

<p><strong>Catatan:</strong> Penurunan persamaan grup renormalisasi Callan-Symanzik (1970) dari kebebasan besaran fisis terhadap skala pengurangan mu. Seluruh pembahasan Bab 6 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai d G_0^(n) / d(ln mu) = 0 menghasilkan hubungan diferensial parsial saat meninjau aliran skala Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku d G_0^(n) / d(ln mu) = 0 menghasilkan hubungan diferensial parsial.</li>
    <li>Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Callan%E2%80%93Symanzik_equation | Callan-Symanzik (1970).</li>
    <li>Latihan inti: Turunkan bentuk [mu d/dmu + beta(g) d/dg + n gamma(g)] G_R^(n) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta d G_0^(n) / d(ln mu) = 0 menghasilkan hubungan diferensial parsial dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung d G_0^(n) / d(ln mu) = 0 menghasilkan hubungan diferensial parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Turunkan bentuk [mu d/dmu + beta(g) d/dg + n gamma(g)] G_R^(n) = 0. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Persamaan Callan-Symanzik dan Fungsi Beta serta prasyarat analisis teori medan efektif. Sumber: https://en.wikipedia.org/wiki/Callan%E2%80%93Symanzik_equation | Callan-Symanzik (1970)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Kebebasan Fungsi Green Telanjang dari Skala Renormalisasi mu Buku 40.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Fungsi Beta beta(g) = mu dg/dmu dan Dimensi Anomali gamma(g)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Definisi Fungsi Beta beta(g) = mu dg/dmu dan Dimensi Anomali gamma(g) lewat pengukuran laju perubahan kopling dan penskalaan ulang medan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis pengukuran laju perubahan kopling dan penskalaan ulang medan.</li>
    <li>Definisi Fungsi Beta beta(g) = mu dg/dmu dan Dimensi Anomali gamma(g): analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Hubungkan gamma(g) langsung dengan turunan (1/2) mu d(ln Z)/dmu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 6 menegaskan makna pengukuran laju perubahan kopling dan penskalaan ulang medan supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup pengukuran laju perubahan kopling dan penskalaan ulang medan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Hubungkan gamma(g) langsung dengan turunan (1/2) mu d(ln Z)/dmu. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Persamaan Callan-Symanzik dan Fungsi Beta serta prasyarat analisis teori medan efektif. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Definisi Fungsi Beta beta(g) = mu dg/dmu dan Dimensi Anomali gamma(g) Buku 40.</p>

  </details>

  <details>
  <summary><h3>C. Ekstraksi Fungsi Beta dari Koefisien Pole 1/epsilon di Skema MS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Ekstraksi Fungsi Beta dari Koefisien Pole 1/epsilon di Skema MS bertumpu pada rumus cepat beta(g) = -2 g^2 d Z_g^(1) / dg pada semua orde loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi rumus cepat beta(g) = -2 g^2 d Z_g^(1) / dg pada semua orde loop.</li>
    <li>Ekstraksi Fungsi Beta dari Koefisien Pole 1/epsilon di Skema MS: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Gunakan formula pole tunggal untuk mendapatkan beta(lambda) = 3 lambda^2 / (16 pi^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional rumus cepat beta(g) = -2 g^2 d Z_g^(1) / dg pada semua orde loop dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh rumus cepat beta(g) = -2 g^2 d Z_g^(1) / dg pada semua orde loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Gunakan formula pole tunggal untuk mendapatkan beta(lambda) = 3 lambda^2 / (16 pi^2). Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek rumus cepat beta(g) = -2 g^2 d Z_g^(1) / dg pada semua orde loop pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Persamaan Callan-Symanzik dan Fungsi Beta serta prasyarat analisis teori medan efektif. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Ekstraksi Fungsi Beta dari Koefisien Pole 1/epsilon di Skema MS Buku 40.</p>

  </details>

  <details>
  <summary><h3>D. Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri metode karakteristik untuk memetakan p ke g_bar(p) bagi kasus loop pada Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku metode karakteristik untuk memetakan p ke g_bar(p).</li>
    <li>Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tulis solusi eksponensial faktor dimensi anomali untuk G_R^(n)(p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: metode karakteristik untuk memetakan p ke g_bar(p); lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi metode karakteristik untuk memetakan p ke g_bar(p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Tulis solusi eksponensial faktor dimensi anomali untuk G_R^(n)(p). Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Persamaan Callan-Symanzik dan Fungsi Beta serta prasyarat analisis teori medan efektif. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Penyelesaian Persamaan Callan-Symanzik dengan Running Coupling Buku 40.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Independen Skema pada Koefisien beta_0 dan beta_1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan invariansi dua koefisien pertama beta(g) terhadap redefinisi kopling secara terstruktur guna membedah prinsip Sifat Independen Skema pada Koefisien beta_0 dan beta_1 di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis invariansi dua koefisien pertama beta(g) terhadap redefinisi kopling.</li>
    <li>Sifat Independen Skema pada Koefisien beta_0 dan beta_1: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Buktikan beta_0' = beta_0 dan beta_1' = beta_1 di bawah g' = g + A g^3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis invariansi dua koefisien pertama beta(g) terhadap redefinisi kopling diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas invariansi dua koefisien pertama beta(g) terhadap redefinisi kopling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Buktikan beta_0' = beta_0 dan beta_1' = beta_1 di bawah g' = g + A g^3. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Sifat Independen Skema pada Koefisien beta_0 dan beta_1 sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Persamaan Callan-Symanzik dan Fungsi Beta serta prasyarat analisis teori medan efektif. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Sifat Independen Skema pada Koefisien beta_0 dan beta_1 Buku 40.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau</h2></summary>

<p><strong>Catatan:</strong> Integrasi fungsi beta positif satu-loop, penemuan pelari kopling logaritmik, dan makna fisis kutub Landau (Landau pole). Seluruh pembahasan Bab 7 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Lari Kopling QED: beta(e) = +e^3 / (12 pi^2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan muatan efektif membesar di energi tinggi (anti-screening tidak ada) untuk menyelesaikan soal Lari Kopling QED: beta(e) = +e^3 / (12 pi^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter muatan efektif membesar di energi tinggi (anti-screening tidak ada).</li>
    <li>Lari Kopling QED: beta(e) = +e^3 / (12 pi^2): analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Hitung alpha(M_Z) dari alpha(0) = 1/137 menggunakan N_f lepton dan quark.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta muatan efektif membesar di energi tinggi (anti-screening tidak ada) dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas muatan efektif membesar di energi tinggi (anti-screening tidak ada).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Hitung alpha(M_Z) dari alpha(0) = 1/137 menggunakan N_f lepton dan quark. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Lari Kopling QED: beta(e) = +e^3 / (12 pi^2) tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau, sesuai batas cakupan Buku 40. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap muatan efektif membesar di energi tinggi (anti-screening tidak ada) bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>B. Kutub Landau (Landau Pole) dan Trivialitas Kuantum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Kutub Landau (Landau Pole) dan Trivialitas Kuantum menggunakan divergensi logaritmik alpha(mu) saat mu -&gt; Lambda_Landau ~ 10^286 GeV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas divergensi logaritmik alpha(mu) saat mu -&gt; Lambda_Landau ~ 10^286 GeV.</li>
    <li>Kutub Landau (Landau Pole) dan Trivialitas Kuantum: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Landau (1955).</li>
    <li>Latihan inti: Cari rumus skala energi Lambda_L ketika penyebut 1 - (alpha_0/(3 pi)) ln(mu^2/m^2) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 7 menegaskan makna divergensi logaritmik alpha(mu) saat mu -&gt; Lambda_Landau ~ 10^286 GeV supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi divergensi logaritmik alpha(mu) saat mu -&gt; Lambda_Landau ~ 10^286 GeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Cari rumus skala energi Lambda_L ketika penyebut 1 - (alpha_0/(3 pi)) ln(mu^2/m^2) = 0. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau, sesuai batas cakupan Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Landau (1955)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap divergensi logaritmik alpha(mu) saat mu -&gt; Lambda_Landau ~ 10^286 GeV bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>C. Lari Kopling pada Teori Skalar phi^4: beta(lambda) = 3 lambda^2 / (16 pi^2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)) saat meninjau aliran skala Lari Kopling pada Teori Skalar phi^4: beta(lambda) = 3 lambda^2 / (16 pi^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)).</li>
    <li>Lari Kopling pada Teori Skalar phi^4: beta(lambda) = 3 lambda^2 / (16 pi^2): analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Peskin-Schroeder.</li>
    <li>Latihan inti: Hitung skala pemotongan UV jika lambda(mu) = 1 pada skala mu = 100 GeV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)) dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Hitung skala pemotongan UV jika lambda(mu) = 1 pada skala mu = 100 GeV. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)) pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau, sesuai batas cakupan Buku 40. Sumber: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Peskin-Schroeder</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap solusi lambda(p) = lambda_0 / (1 - (3 lambda_0/(16 pi^2)) ln(p/mu)) bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>D. Efek Ambang (Threshold Effects) dan Decoupling Appelquist-Carazzone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Efek Ambang (Threshold Effects) dan Decoupling Appelquist-Carazzone lewat mengapa partikel berat M &gt;&gt; E menghilang dari fungsi beta rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter mengapa partikel berat M &gt;&gt; E menghilang dari fungsi beta rendah.</li>
    <li>Efek Ambang (Threshold Effects) dan Decoupling Appelquist-Carazzone: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994).</li>
    <li>Latihan inti: Jelaskan cara menjumlahkan kontribusi quark b dan t saat melewati ambang M_b, M_t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: mengapa partikel berat M &gt;&gt; E menghilang dari fungsi beta rendah; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi mengapa partikel berat M &gt;&gt; E menghilang dari fungsi beta rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Jelaskan cara menjumlahkan kontribusi quark b dan t saat melewati ambang M_b, M_t. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Efek Ambang (Threshold Effects) dan Decoupling Appelquist-Carazzone di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau, sesuai batas cakupan Buku 40. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap mengapa partikel berat M &gt;&gt; E menghilang dari fungsi beta rendah bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>E. Perbedaan Tanda beta(lambda) pada d = 4 - epsilon vs d = 4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Perbedaan Tanda beta(lambda) pada d = 4 - epsilon vs d = 4 bertumpu pada kemunculan suku pohon -(4-d) lambda = -epsilon lambda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas kemunculan suku pohon -(4-d) lambda = -epsilon lambda.</li>
    <li>Perbedaan Tanda beta(lambda) pada d = 4 - epsilon vs d = 4: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Peskin-Schroeder.</li>
    <li>Latihan inti: Selesaikan persamaan beta(lambda) = 0 untuk menemukan titik tetap tak-trivial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis kemunculan suku pohon -(4-d) lambda = -epsilon lambda diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung kemunculan suku pohon -(4-d) lambda = -epsilon lambda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Selesaikan persamaan beta(lambda) = 0 untuk menemukan titik tetap tak-trivial. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Perbedaan Tanda beta(lambda) pada d = 4 - epsilon vs d = 4 sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 7: Running Coupling pada phi^4, QED, dan Kutub Landau, sesuai batas cakupan Buku 40. Sumber: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Peskin-Schroeder</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap kemunculan suku pohon -(4-d) lambda = -epsilon lambda bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kebebasan Asimptotik pada Teori Yang-Mills Non-Abelian</h2></summary>

<p><strong>Catatan:</strong> Fungsi beta negatif Gross-Wilczek-Politzer (1973), efek anti-screening gluon, dan munculnya skala dinamis Lambda_QCD. Seluruh pembahasan Bab 8 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Fungsi Beta Satu-Loop Yang-Mills: beta_0 = -(11 C_A - 4 T_F n_f)/3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan kontribusi negatif loop gluon mengalahkan kontribusi positif fermion di Fungsi Beta Satu-Loop Yang-Mills: beta_0 = -(11 C_A - 4 T_F n_f)/3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala kontribusi negatif loop gluon mengalahkan kontribusi positif fermion.</li>
    <li>Fungsi Beta Satu-Loop Yang-Mills: beta_0 = -(11 C_A - 4 T_F n_f)/3: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Evaluasi nilai beta_0 untuk SU(3) dengan n_f = 6, 5, dan 3 rasa quark.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta kontribusi negatif loop gluon mengalahkan kontribusi positif fermion dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung kontribusi negatif loop gluon mengalahkan kontribusi positif fermion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Evaluasi nilai beta_0 untuk SU(3) dengan n_f = 6, 5, dan 3 rasa quark. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Fungsi Beta Satu-Loop Yang-Mills: beta_0 = -(11 C_A - 4 T_F n_f)/3 tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Fungsi Beta Satu-Loop Yang-Mills: beta_0 = -(11 C_A - 4 T_F n_f)/3.</p>

  </details>

  <details>
  <summary><h3>B. Batas Jumlah Rasa Quark n_f &lt; 16,5 untuk Kebebasan Asimptotik SU(3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian syarat 11(3) - 2 n_f &gt; 0 menjaga beta_0 negatif agar pembaca cermat mengevaluasi Batas Jumlah Rasa Quark n_f &lt; 16,5 untuk Kebebasan Asimptotik SU(3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole syarat 11(3) - 2 n_f &gt; 0 menjaga beta_0 negatif.</li>
    <li>Batas Jumlah Rasa Quark n_f &lt; 16,5 untuk Kebebasan Asimptotik SU(3): analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Gross-Wilczek-Politzer (1973).</li>
    <li>Latihan inti: Cari batas maksimum n_f pada grup gauge umum SU(N) untuk N = 2, 3, 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 8 menegaskan makna syarat 11(3) - 2 n_f &gt; 0 menjaga beta_0 negatif supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup syarat 11(3) - 2 n_f &gt; 0 menjaga beta_0 negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Cari batas maksimum n_f pada grup gauge umum SU(N) untuk N = 2, 3, 5. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Gross-Wilczek-Politzer (1973)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Batas Jumlah Rasa Quark n_f &lt; 16,5 untuk Kebebasan Asimptotik SU(3).</p>

  </details>

  <details>
  <summary><h3>C. Transmutasi Dimensional dan Munculnya Skala Lambda_QCD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan penggantian kopling tak-berdimensi g oleh skala massa Lambda ~ 200–300 MeV untuk menyelesaikan soal Transmutasi Dimensional dan Munculnya Skala Lambda_QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik penggantian kopling tak-berdimensi g oleh skala massa Lambda ~ 200–300 MeV.</li>
    <li>Transmutasi Dimensional dan Munculnya Skala Lambda_QCD: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tuliskan alpha_s(mu) dalam bentuk 4 pi / (|beta_0| ln(mu^2 / Lambda^2)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional penggantian kopling tak-berdimensi g oleh skala massa Lambda ~ 200–300 MeV dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh penggantian kopling tak-berdimensi g oleh skala massa Lambda ~ 200–300 MeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Tuliskan alpha_s(mu) dalam bentuk 4 pi / (|beta_0| ln(mu^2 / Lambda^2)). Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek penggantian kopling tak-berdimensi g oleh skala massa Lambda ~ 200–300 MeV pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Transmutasi Dimensional dan Munculnya Skala Lambda_QCD.</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum menggunakan analogi paramagnetisme magnetik vs diamagnetisme QED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala analogi paramagnetisme magnetik vs diamagnetisme QED.</li>
    <li>Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Bedakan mekanisme fisik screening muatan listrik vs anti-screening muatan warna.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: analogi paramagnetisme magnetik vs diamagnetisme QED; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi analogi paramagnetisme magnetik vs diamagnetisme QED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Bedakan mekanisme fisik screening muatan listrik vs anti-screening muatan warna. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Tinjauan Konseptual: Anti-Screening Gluon di Ruang Vakum.</p>

  </details>

  <details>
  <summary><h3>E. Batas Cakupan Buku 40: Tidak Membahas Lattice QCD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai pembahasan berhenti pada RG perturbatif dan skala Lambda tanpa simulasi kisi saat meninjau aliran skala Batas Cakupan Buku 40: Tidak Membahas Lattice QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole pembahasan berhenti pada RG perturbatif dan skala Lambda tanpa simulasi kisi.</li>
    <li>Batas Cakupan Buku 40: Tidak Membahas Lattice QCD: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Ringkas alasan perhitungan non-perturbatif kisi memerlukan buku tersendiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis pembahasan berhenti pada RG perturbatif dan skala Lambda tanpa simulasi kisi diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas pembahasan berhenti pada RG perturbatif dan skala Lambda tanpa simulasi kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Ringkas alasan perhitungan non-perturbatif kisi memerlukan buku tersendiri. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Batas Cakupan Buku 40: Tidak Membahas Lattice QCD sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Batas Cakupan Buku 40: Tidak Membahas Lattice QCD.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi</h2></summary>

<p><strong>Catatan:</strong> Paradigma fisis Kenneth Wilson: coarse-graining momentum dalam cangkang [b*Lambda, Lambda] dan aksi efektif skala rendah. Seluruh pembahasan Bab 9 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan memakai Z = int Dphi Dchi exp(i S[phi + chi]) = int Dphi exp(i S_eff[phi]).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi Z = int Dphi Dchi exp(i S[phi + chi]) = int Dphi exp(i S_eff[phi]).</li>
    <li>Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Tuliskan bentuk eksak exp(-S_eff[phi]) setelah mengintegralkan cangkang momentum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta Z = int Dphi Dchi exp(i S[phi + chi]) = int Dphi exp(i S_eff[phi]) dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas Z = int Dphi Dchi exp(i S[phi + chi]) = int Dphi exp(i S_eff[phi]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Tuliskan bentuk eksak exp(-S_eff[phi]) setelah mengintegralkan cangkang momentum. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Pemisahan Medan Rendah phi dan Medan Tinggi chi pada Integral Lintasan selalu jelas.</p>

  </details>

  <details>
  <summary><h3>B. Tiga Langkah Transformasi RG Wilson: Integrasi, Penskalaan, Normalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Tiga Langkah Transformasi RG Wilson: Integrasi, Penskalaan, Normalisasi beserta nilai parameter b*Lambda -&gt; Lambda agar ukuran sistem dapat dibandingkan langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku b*Lambda -&gt; Lambda agar ukuran sistem dapat dibandingkan langsung.</li>
    <li>Tiga Langkah Transformasi RG Wilson: Integrasi, Penskalaan, Normalisasi: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Wilson (1971).</li>
    <li>Latihan inti: Terapkan penskalaan x' = b x, k' = k/b, dan phi'(k') = zeta phi(k).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 9 menegaskan makna b*Lambda -&gt; Lambda agar ukuran sistem dapat dibandingkan langsung supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi b*Lambda -&gt; Lambda agar ukuran sistem dapat dibandingkan langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Terapkan penskalaan x' = b x, k' = k/b, dan phi'(k') = zeta phi(k). Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Wilson (1971)</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Tiga Langkah Transformasi RG Wilson: Integrasi, Penskalaan, Normalisasi selalu jelas.</p>

  </details>

  <details>
  <summary><h3>C. Aliran Kopling di Ruang Teori Tak-Terhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan vektor parameter g_i(Lambda) bergerak menyusuri lintasan RG ke IR di Aliran Kopling di Ruang Teori Tak-Terhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis vektor parameter g_i(Lambda) bergerak menyusuri lintasan RG ke IR.</li>
    <li>Aliran Kopling di Ruang Teori Tak-Terhingga: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Jelaskan arti geometris lintasan RG dan permukaan kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional vektor parameter g_i(Lambda) bergerak menyusuri lintasan RG ke IR dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk vektor parameter g_i(Lambda) bergerak menyusuri lintasan RG ke IR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Jelaskan arti geometris lintasan RG dan permukaan kritis. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek vektor parameter g_i(Lambda) bergerak menyusuri lintasan RG ke IR pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Aliran Kopling di Ruang Teori Tak-Terhingga selalu jelas.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian kesamaan sifat invariansi partisi d Z_Lambda / d(ln Lambda) = 0 agar pembaca cermat mengevaluasi Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi kesamaan sifat invariansi partisi d Z_Lambda / d(ln Lambda) = 0.</li>
    <li>Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Tunjukkan korespondensi mu d/dmu (MS) dengan Lambda d/dLambda (Wilson).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: kesamaan sifat invariansi partisi d Z_Lambda / d(ln Lambda) = 0; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi kesamaan sifat invariansi partisi d Z_Lambda / d(ln Lambda) = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Tunjukkan korespondensi mu d/dmu (MS) dengan Lambda d/dLambda (Wilson). Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Hubungan Antara Wilsonian RG dan Callan-Symanzik Perturbatif selalu jelas.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan pengantar konseptual persamaan RG fungsional tak-terpotong untuk menyelesaikan soal Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku pengantar konseptual persamaan RG fungsional tak-terpotong.</li>
    <li>Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Polchinski (1984).</li>
    <li>Latihan inti: Tulis struktur kualitatif fungsi pengatur R_k(p) pada Wetterich ERGE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis pengantar konseptual persamaan RG fungsional tak-terpotong diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung pengantar konseptual persamaan RG fungsional tak-terpotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Tulis struktur kualitatif fungsi pengatur R_k(p) pada Wetterich ERGE. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (Group Renormalisasi Wilsonian dan Integrasi Keluar Mode Tinggi); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Polchinski (1984)</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Persamaan Aliran Eksak (ERGE) Polchinski dan Wetterich selalu jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Operator Relevan, Marjinal, dan Tidak Relevan</h2></summary>

<p><strong>Catatan:</strong> Klasifikasi dimensi penskalaan operator lokal di sekitar titik tetap Gaussian dan penjelasan fisika universalitas. Seluruh pembahasan Bab 10 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Dimensi Massa Operator phi^n dan (partial phi)^2 pada d Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri Lambda_O = d - Delta_O memisahkan tiga kelas operator bagi kasus loop pada Dimensi Massa Operator phi^n dan (partial phi)^2 pada d Dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik Lambda_O = d - Delta_O memisahkan tiga kelas operator.</li>
    <li>Dimensi Massa Operator phi^n dan (partial phi)^2 pada d Dimensi: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Tentukan kelas operator phi^2, phi^4, dan phi^6 di d = 4 dan d = 3 dimensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta Lambda_O = d - Delta_O memisahkan tiga kelas operator dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung Lambda_O = d - Delta_O memisahkan tiga kelas operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Tentukan kelas operator phi^2, phi^4, dan phi^6 di d = 4 dan d = 3 dimensi. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Dimensi Massa Operator phi^n dan (partial phi)^2 pada d Dimensi tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 10 (Operator Relevan, Marjinal, dan Tidak Relevan) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter Lambda_O = d - Delta_O memisahkan tiga kelas operator MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>B. Operator Relevan (Delta &lt; d): Penentu Fase Makroskopis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan kopling tumbuh saat mengalir ke energi rendah (contoh: suku massa m^2) secara terstruktur guna membedah prinsip Operator Relevan (Delta &lt; d): Penentu Fase Makroskopis di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter kopling tumbuh saat mengalir ke energi rendah (contoh: suku massa m^2).</li>
    <li>Operator Relevan (Delta &lt; d): Penentu Fase Makroskopis: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Analisis mengapa suku massa Higgs menimbulkan masalah hierarki di d = 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 10 menegaskan makna kopling tumbuh saat mengalir ke energi rendah (contoh: suku massa m^2) supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup kopling tumbuh saat mengalir ke energi rendah (contoh: suku massa m^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Analisis mengapa suku massa Higgs menimbulkan masalah hierarki di d = 4. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 10 (Operator Relevan, Marjinal, dan Tidak Relevan) secara konsisten dalam seri Fisika Kuantum. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter kopling tumbuh saat mengalir ke energi rendah (contoh: suku massa m^2) MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>C. Operator Tidak Relevan (Delta &gt; d) dan Prinsip Universalitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Operator Tidak Relevan (Delta &gt; d) dan Prinsip Universalitas memakai peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV.</li>
    <li>Operator Tidak Relevan (Delta &gt; d) dan Prinsip Universalitas: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Physics SE.</li>
    <li>Latihan inti: Hitung faktor supresi operator dimensi-6 pada E = 100 GeV dan Lambda = 10^16 GeV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Hitung faktor supresi operator dimensi-6 pada E = 100 GeV dan Lambda = 10^16 GeV. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 10 (Operator Relevan, Marjinal, dan Tidak Relevan) secara konsisten dalam seri Fisika Kuantum. Sumber: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Physics SE</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter peluruhan kopling seperti (E/Lambda)^(Delta-d) menghapus memori UV MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>D. Operator Marjinal (Delta = d): Marjinal Relevan vs Tak Relevan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Operator Marjinal (Delta = d): Marjinal Relevan vs Tak Relevan beserta nilai parameter penentuan nasib operator marjinal oleh tanda beta_0 satu-loop.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik penentuan nasib operator marjinal oleh tanda beta_0 satu-loop.</li>
    <li>Operator Marjinal (Delta = d): Marjinal Relevan vs Tak Relevan: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Bandingkan phi^4 (marjinal tak relevan) dengan Yang-Mills (marjinal relevan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: penentuan nasib operator marjinal oleh tanda beta_0 satu-loop; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi penentuan nasib operator marjinal oleh tanda beta_0 satu-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Bandingkan phi^4 (marjinal tak relevan) dengan Yang-Mills (marjinal relevan). Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Operator Marjinal (Delta = d): Marjinal Relevan vs Tak Relevan di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 10 (Operator Relevan, Marjinal, dan Tidak Relevan) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter penentuan nasib operator marjinal oleh tanda beta_0 satu-loop MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa Model Standar Terlihat Renormalisabel di Energi Rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan penjelasan Wilsonian menggantikan dogma renormalisabilitas klasik di Mengapa Model Standar Terlihat Renormalisabel di Energi Rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter penjelasan Wilsonian menggantikan dogma renormalisabilitas klasik.</li>
    <li>Mengapa Model Standar Terlihat Renormalisabel di Energi Rendah: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT.</li>
    <li>Latihan inti: Evaluasi dampak operator momen magnetik Pauli pada akurasi g-2 elektron.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis penjelasan Wilsonian menggantikan dogma renormalisabilitas klasik diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas penjelasan Wilsonian menggantikan dogma renormalisabilitas klasik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Evaluasi dampak operator momen magnetik Pauli pada akurasi g-2 elektron. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Mengapa Model Standar Terlihat Renormalisabel di Energi Rendah sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 10 (Operator Relevan, Marjinal, dan Tidak Relevan) secara konsisten dalam seri Fisika Kuantum. Sumber: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter penjelasan Wilsonian menggantikan dogma renormalisabilitas klasik MS-bar dengan observabel fisik langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Titik Tetap (Fixed Points) RG dan Eksponen Kritis</h2></summary>

<p><strong>Catatan:</strong> Menganalisis titik tetap Gaussian dan Wilson-Fisher (ekspansi epsilon), stabilitas linier, serta eksponen kritis nu dan eta. Seluruh pembahasan Bab 11 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Syarat Titik Tetap beta_i(g*) = 0 dan Invariansi Skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Syarat Titik Tetap beta_i(g*) = 0 dan Invariansi Skala lewat ketiadaan ketergantungan kopling terhadap skala momentum di g*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik ketiadaan ketergantungan kopling terhadap skala momentum di g*.</li>
    <li>Syarat Titik Tetap beta_i(g*) = 0 dan Invariansi Skala: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Tentukan perilaku fungsi korelasi dua-titik G(r) ~ 1/r^(d-2+eta) di titik kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta ketiadaan ketergantungan kopling terhadap skala momentum di g* dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas ketiadaan ketergantungan kopling terhadap skala momentum di g*.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Tentukan perilaku fungsi korelasi dua-titik G(r) ~ 1/r^(d-2+eta) di titik kritis. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Syarat Titik Tetap beta_i(g*) = 0 dan Invariansi Skala tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Titik Tetap (Fixed Points) RG dan Eksponen Kritis serta prasyarat analisis teori medan efektif. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada ketiadaan ketergantungan kopling terhadap skala momentum di g*.</p>

  </details>

  <details>
  <summary><h3>B. Linearisasi Aliran di Sekitar Titik Tetap dan Matriks Stabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Linearisasi Aliran di Sekitar Titik Tetap dan Matriks Stabilitas bertumpu pada nilai eigen y_i menentukan arah aliran atraktif (IR) vs repulsif (UV).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala nilai eigen y_i menentukan arah aliran atraktif (IR) vs repulsif (UV).</li>
    <li>Linearisasi Aliran di Sekitar Titik Tetap dan Matriks Stabilitas: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Klasifikasikan tiga jenis titik tetap: IR-stable, UV-stable, dan saddle point.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 11 menegaskan makna nilai eigen y_i menentukan arah aliran atraktif (IR) vs repulsif (UV) supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi nilai eigen y_i menentukan arah aliran atraktif (IR) vs repulsif (UV).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Klasifikasikan tiga jenis titik tetap: IR-stable, UV-stable, dan saddle point. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Titik Tetap (Fixed Points) RG dan Eksponen Kritis serta prasyarat analisis teori medan efektif. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada nilai eigen y_i menentukan arah aliran atraktif (IR) vs repulsif (UV).</p>

  </details>

  <details>
  <summary><h3>C. Titik Tetap Wilson-Fisher pada d = 4 - epsilon Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen bagi kasus loop pada Titik Tetap Wilson-Fisher pada d = 4 - epsilon Dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen.</li>
    <li>Titik Tetap Wilson-Fisher pada d = 4 - epsilon Dimensi: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Wilson-Fisher (1972).</li>
    <li>Latihan inti: Hitung eksponen kritis korelasi nu = 1/2 + epsilon/12 pada epsilon = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Hitung eksponen kritis korelasi nu = 1/2 + epsilon/12 pada epsilon = 1. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Titik Tetap (Fixed Points) RG dan Eksponen Kritis serta prasyarat analisis teori medan efektif. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Wilson-Fisher (1972)</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada lambda* = (16 pi^2 / 3) epsilon untuk teori phi^4 satu komponen.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi Anomali eta pada Titik Tetap Wilson-Fisher</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan eta = epsilon^2 / 54 berasal dari koreksi dua-loop secara terstruktur guna membedah prinsip Dimensi Anomali eta pada Titik Tetap Wilson-Fisher di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik eta = epsilon^2 / 54 berasal dari koreksi dua-loop.</li>
    <li>Dimensi Anomali eta pada Titik Tetap Wilson-Fisher: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2.</li>
    <li>Latihan inti: Bandingkan prediksi ekspansi epsilon (d=3) terhadap nilai numerik model Ising 3D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: eta = epsilon^2 / 54 berasal dari koreksi dua-loop; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi eta = epsilon^2 / 54 berasal dari koreksi dua-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Bandingkan prediksi ekspansi epsilon (d=3) terhadap nilai numerik model Ising 3D. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Dimensi Anomali eta pada Titik Tetap Wilson-Fisher di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Titik Tetap (Fixed Points) RG dan Eksponen Kritis serta prasyarat analisis teori medan efektif. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Jyvaskyla QFT-2</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada eta = epsilon^2 / 54 berasal dari koreksi dua-loop.</p>

  </details>

  <details>
  <summary><h3>E. Kelas Universalitas: Dari Cairan-Gas hingga Feromagnet Ising</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Kelas Universalitas: Dari Cairan-Gas hingga Feromagnet Ising memakai mengapa sistem mikroskopis berbeda berbagi eksponen kritis identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala mengapa sistem mikroskopis berbeda berbagi eksponen kritis identik.</li>
    <li>Kelas Universalitas: Dari Cairan-Gas hingga Feromagnet Ising: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Identifikasi dua faktor utama penentu kelas universalitas: dimensi d dan simetri O(N).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis mengapa sistem mikroskopis berbeda berbagi eksponen kritis identik diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung mengapa sistem mikroskopis berbeda berbagi eksponen kritis identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Identifikasi dua faktor utama penentu kelas universalitas: dimensi d dan simetri O(N). Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Kelas Universalitas: Dari Cairan-Gas hingga Feromagnet Ising sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Titik Tetap (Fixed Points) RG dan Eksponen Kritis serta prasyarat analisis teori medan efektif. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada mengapa sistem mikroskopis berbeda berbagi eksponen kritis identik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass)</h2></summary>

<p><strong>Catatan:</strong> Penanganan operator lokal seperti phi^2 atau m psi_bar psi, dimensi anomali massa gamma_m, dan lari massa quark. Seluruh pembahasan Bab 12 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Penyisipan Operator Komposit dan Kebutuhan Z_O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Penyisipan Operator Komposit dan Kebutuhan Z_O menggunakan O_0 = Z_O O_R dan divergensi tambahan pada titik yang sama x=y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis O_0 = Z_O O_R dan divergensi tambahan pada titik yang sama x=y.</li>
    <li>Penyisipan Operator Komposit dan Kebutuhan Z_O: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Buktikan mengapa Z_{phi^2} != Z_phi pada teori skalar lambda phi^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta O_0 = Z_O O_R dan divergensi tambahan pada titik yang sama x=y dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung O_0 = Z_O O_R dan divergensi tambahan pada titik yang sama x=y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Buktikan mengapa Z_{phi^2} != Z_phi pada teori skalar lambda phi^4. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Penyisipan Operator Komposit dan Kebutuhan Z_O tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass), sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Penyisipan Operator Komposit dan Kebutuhan Z_O.</p>

  </details>

  <details>
  <summary><h3>B. Dimensi Anomali Massa gamma_m dan Persamaan RGE Massa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai mu d m(mu) / dmu = -gamma_m(g) m(mu) saat meninjau aliran skala Dimensi Anomali Massa gamma_m dan Persamaan RGE Massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi mu d m(mu) / dmu = -gamma_m(g) m(mu).</li>
    <li>Dimensi Anomali Massa gamma_m dan Persamaan RGE Massa: analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Tulis solusi analitik m_R(mu) dalam bentuk integral dari gamma_m / beta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 12 menegaskan makna mu d m(mu) / dmu = -gamma_m(g) m(mu) supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup mu d m(mu) / dmu = -gamma_m(g) m(mu).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Tulis solusi analitik m_R(mu) dalam bentuk integral dari gamma_m / beta. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass), sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Dimensi Anomali Massa gamma_m dan Persamaan RGE Massa.</p>

  </details>

  <details>
  <summary><h3>C. Lari Massa Quark pada Skema MS-bar (m_b, m_t, m_c)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Lari Massa Quark pada Skema MS-bar (m_b, m_t, m_c) lewat pengurangan massa quark seiring naiknya skala energi QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku pengurangan massa quark seiring naiknya skala energi QCD.</li>
    <li>Lari Massa Quark pada Skema MS-bar (m_b, m_t, m_c): analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | PDG.</li>
    <li>Latihan inti: Bandingkan massa quark bottom pada skala m_b (~4,18 GeV) vs skala M_Z (~2,85 GeV).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional pengurangan massa quark seiring naiknya skala energi QCD dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh pengurangan massa quark seiring naiknya skala energi QCD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Bandingkan massa quark bottom pada skala m_b (~4,18 GeV) vs skala M_Z (~2,85 GeV). Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek pengurangan massa quark seiring naiknya skala energi QCD pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass), sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | PDG</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Lari Massa Quark pada Skema MS-bar (m_b, m_t, m_c).</p>

  </details>

  <details>
  <summary><h3>D. Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R bertumpu pada kekekalan suku massa di Lagrangian selama aliran energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis kekekalan suku massa di Lagrangian selama aliran energi.</li>
    <li>Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Verifikasi hubungan antara Z_m dan Z_{psi_bar psi}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: kekekalan suku massa di Lagrangian selama aliran energi; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi kekekalan suku massa di Lagrangian selama aliran energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Verifikasi hubungan antara Z_m dan Z_{psi_bar psi}. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass), sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Independensi Invarian Skala: m_0 psi_bar_0 psi_0 = m_R psi_bar_R psi_R.</p>

  </details>

  <details>
  <summary><h3>E. Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri operator berdimensi dan simetri sama saling tercampur di loop bagi kasus loop pada Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi operator berdimensi dan simetri sama saling tercampur di loop.</li>
    <li>Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994).</li>
    <li>Latihan inti: Gambarkan skema diagonalisasi matriks 2x2 gamma_{ij} untuk mencari eigen-operator.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis operator berdimensi dan simetri sama saling tercampur di loop diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas operator berdimensi dan simetri sama saling tercampur di loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Gambarkan skema diagonalisasi matriks 2x2 gamma_{ij} untuk mencari eigen-operator. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 12: Renormalisasi Operator Komposit dan Massa Berlari (Running Mass), sesuai batas cakupan Buku 40. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994)</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Pencampuran Operator (Operator Mixing) dalam Matriks Dimensi Anomali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Potensial Efektif Coleman-Weinberg dan Perbaikan RG</h2></summary>

<p><strong>Catatan:</strong> Koreksi kuantum satu-loop terhadap potensial skalar klasik, peningkatan logaritma besar via RG, dan stabilitas vakum. Seluruh pembahasan Bab 13 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Konstruksi Potensial Efektif Satu-Loop V_eff(phi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian kontribusi energi nol titik 1/2 Tr ln(-partial^2 + V''(phi)) agar pembaca cermat mengevaluasi Konstruksi Potensial Efektif Satu-Loop V_eff(phi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas kontribusi energi nol titik 1/2 Tr ln(-partial^2 + V''(phi)).</li>
    <li>Konstruksi Potensial Efektif Satu-Loop V_eff(phi): analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Coleman-Weinberg (1973).</li>
    <li>Latihan inti: Tuliskan rumus satu-loop Coleman-Weinberg untuk teori phi^4 tak bermassa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta kontribusi energi nol titik 1/2 Tr ln(-partial^2 + V''(phi)) dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas kontribusi energi nol titik 1/2 Tr ln(-partial^2 + V''(phi)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Tuliskan rumus satu-loop Coleman-Weinberg untuk teori phi^4 tak bermassa. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Konstruksi Potensial Efektif Satu-Loop V_eff(phi) tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Coleman-Weinberg (1973)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Konstruksi Potensial Efektif Satu-Loop V_eff(phi) Buku 40.</p>

  </details>

  <details>
  <summary><h3>B. Pemecahan Simetri Radiatif Coleman-Weinberg (QED Skalar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan timbulnya minimum vakum baru akibat fluktuasi loop foton untuk menyelesaikan soal Pemecahan Simetri Radiatif Coleman-Weinberg (QED Skalar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik timbulnya minimum vakum baru akibat fluktuasi loop foton.</li>
    <li>Pemecahan Simetri Radiatif Coleman-Weinberg (QED Skalar): analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Coleman-Weinberg (1973).</li>
    <li>Latihan inti: Cari posisi minimum V_eff terhadap rasio e^4 / lambda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 13 menegaskan makna timbulnya minimum vakum baru akibat fluktuasi loop foton supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi timbulnya minimum vakum baru akibat fluktuasi loop foton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Cari posisi minimum V_eff terhadap rasio e^4 / lambda. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Coleman-Weinberg (1973)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Pemecahan Simetri Radiatif Coleman-Weinberg (QED Skalar) Buku 40.</p>

  </details>

  <details>
  <summary><h3>C. Peningkatan Group Renormalisasi (RG-Improved Effective Potential)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Peningkatan Group Renormalisasi (RG-Improved Effective Potential) menggunakan resummasi logaritma besar L = ln(phi^2 / mu^2) lewat kopling berlari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter resummasi logaritma besar L = ln(phi^2 / mu^2) lewat kopling berlari.</li>
    <li>Peningkatan Group Renormalisasi (RG-Improved Effective Potential): analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Substitusikan mu = phi untuk meminimalkan suku logaritma di V_eff.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional resummasi logaritma besar L = ln(phi^2 / mu^2) lewat kopling berlari dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk resummasi logaritma besar L = ln(phi^2 / mu^2) lewat kopling berlari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Substitusikan mu = phi untuk meminimalkan suku logaritma di V_eff. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek resummasi logaritma besar L = ln(phi^2 / mu^2) lewat kopling berlari pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Peningkatan Group Renormalisasi (RG-Improved Effective Potential) Buku 40.</p>

  </details>

  <details>
  <summary><h3>D. Stabilitas Vakum Higgs Model Standar pada Skala Tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai lari kuartik lambda_H(mu) menuju negatif akibat loop quark top saat meninjau aliran skala Stabilitas Vakum Higgs Model Standar pada Skala Tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas lari kuartik lambda_H(mu) menuju negatif akibat loop quark top.</li>
    <li>Stabilitas Vakum Higgs Model Standar pada Skala Tinggi: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Degrassi et al. (2012).</li>
    <li>Latihan inti: Analisis bagaimana persaingan kopling y_t dan g mengatur tanda beta_lambda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: lari kuartik lambda_H(mu) menuju negatif akibat loop quark top; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi lari kuartik lambda_H(mu) menuju negatif akibat loop quark top.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Analisis bagaimana persaingan kopling y_t dan g mengatur tanda beta_lambda. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Stabilitas Vakum Higgs Model Standar pada Skala Tinggi di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Degrassi et al. (2012)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Stabilitas Vakum Higgs Model Standar pada Skala Tinggi Buku 40.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks lewat makna bagian imajiner V_eff sebagai laju peluruhan vakum palsu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik makna bagian imajiner V_eff sebagai laju peluruhan vakum palsu.</li>
    <li>Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg-Wu (1987).</li>
    <li>Latihan inti: Identifikasi rezim V''(phi) &lt; 0 tempat aproksimasi homogen gagal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis makna bagian imajiner V_eff sebagai laju peluruhan vakum palsu diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung makna bagian imajiner V_eff sebagai laju peluruhan vakum palsu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Identifikasi rezim V''(phi) &lt; 0 tempat aproksimasi homogen gagal. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg-Wu (1987)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan detail simulasi lattice QCD ke dalam cakupan Keterbatasan Potensial Efektif di Sekitar Minimum Tak-Konveks Buku 40.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)</h2></summary>

<p><strong>Catatan:</strong> Strategi praktis menghubungkan teori fundamental UV ke teori efektif IR secara berjenjang melintasi skala massa partikel berat. Seluruh pembahasan Bab 14 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Prinsip Pemisahan Skala dan Integrasi Medan Berat M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Prinsip Pemisahan Skala dan Integrasi Medan Berat M beserta nilai parameter ekspansi propagator 1/(p^2 - M^2) menjadi deret operator lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole ekspansi propagator 1/(p^2 - M^2) menjadi deret operator lokal.</li>
    <li>Prinsip Pemisahan Skala dan Integrasi Medan Berat M: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994).</li>
    <li>Latihan inti: Lakukan integrasi keluar skalar berat psi dalam model dua-skalar phi-psi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta ekspansi propagator 1/(p^2 - M^2) menjadi deret operator lokal dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung ekspansi propagator 1/(p^2 - M^2) menjadi deret operator lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Lakukan integrasi keluar skalar berat psi dalam model dua-skalar phi-psi. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Prinsip Pemisahan Skala dan Integrasi Medan Berat M tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap ekspansi propagator 1/(p^2 - M^2) menjadi deret operator lokal bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur Matching (Pencocokan) Koefisien Wilson di mu = M</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan menyamakan amplitudo teori penuh dan EFT pada skala batas di Prosedur Matching (Pencocokan) Koefisien Wilson di mu = M.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik menyamakan amplitudo teori penuh dan EFT pada skala batas.</li>
    <li>Prosedur Matching (Pencocokan) Koefisien Wilson di mu = M: analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994).</li>
    <li>Latihan inti: Tentukan syarat pencocokan konstanta kopling di kedua sisi ambang M.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 14 menegaskan makna menyamakan amplitudo teori penuh dan EFT pada skala batas supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup menyamakan amplitudo teori penuh dan EFT pada skala batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Tentukan syarat pencocokan konstanta kopling di kedua sisi ambang M. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap menyamakan amplitudo teori penuh dan EFT pada skala batas bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>C. Aliran Running Antara Dua Ambang M_1 &gt; mu &gt; M_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT agar pembaca cermat mengevaluasi Aliran Running Antara Dua Ambang M_1 &gt; mu &gt; M_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT.</li>
    <li>Aliran Running Antara Dua Ambang M_1 &gt; mu &gt; M_2: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994).</li>
    <li>Latihan inti: Bandingkan akurasi teori satu-skala vs EFT bertingkat pada M_1/M_2 = 100.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Bandingkan akurasi teori satu-skala vs EFT bertingkat pada M_1/M_2 = 100. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://arxiv.org/pdf/hep-th/9402117 | Kim (1994)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap resummasi logaritma besar ln(M_1 / M_2) menggunakan RGE EFT bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>D. Skema Decoupling pada MS-bar (Konvensi Berjenjang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan mengubah jumlah rasa aktif n_f secara manual di setiap ambang quark untuk menyelesaikan soal Skema Decoupling pada MS-bar (Konvensi Berjenjang).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole mengubah jumlah rasa aktif n_f secara manual di setiap ambang quark.</li>
    <li>Skema Decoupling pada MS-bar (Konvensi Berjenjang): analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Jelaskan mengapa MS-bar murni tidak otomatis memenuhi decoupling tanpa matching.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: mengubah jumlah rasa aktif n_f secara manual di setiap ambang quark; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi mengubah jumlah rasa aktif n_f secara manual di setiap ambang quark.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Jelaskan mengapa MS-bar murni tidak otomatis memenuhi decoupling tanpa matching. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Skema Decoupling pada MS-bar (Konvensi Berjenjang) di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap mengubah jumlah rasa aktif n_f secara manual di setiap ambang quark bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

  <details>
  <summary><h3>E. Validitas Prediktif EFT dan Taksiran Galat Pemotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Validitas Prediktif EFT dan Taksiran Galat Pemotongan menggunakan mengestimasi sisa efek dari operator dimensi lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik mengestimasi sisa efek dari operator dimensi lebih tinggi.</li>
    <li>Validitas Prediktif EFT dan Taksiran Galat Pemotongan: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT.</li>
    <li>Latihan inti: Hitung rasio (p/M)^2 untuk batas toleransi galat 1% di skala rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis mengestimasi sisa efek dari operator dimensi lebih tinggi diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas mengestimasi sisa efek dari operator dimensi lebih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Hitung rasio (p/M)^2 untuk batas toleransi galat 1% di skala rendah. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Validitas Prediktif EFT dan Taksiran Galat Pemotongan sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (Teori Medan Efektif (EFT) dan Pencocokan Ambang (Matching)); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap mengestimasi sisa efek dari operator dimensi lebih tinggi bermakna membuang fisika nyata secara sembarangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik</h2></summary>

<p><strong>Catatan:</strong> Tinjauan konseptual hasil modern tentang keireversibilitas aliran RG dan kemungkinan titik tetap UV tak-trivial. Seluruh pembahasan Bab 15 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan keberadaan fungsi c(g) yang selalu menurun sepanjang aliran UV -&gt; IR secara terstruktur guna membedah prinsip Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D) di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku keberadaan fungsi c(g) yang selalu menurun sepanjang aliran UV -&gt; IR.</li>
    <li>Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D): analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Zamolodchikov (1986).</li>
    <li>Latihan inti: Uji ketaksamaan c_UV &gt;= c_IR pada model minimal 2D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta keberadaan fungsi c(g) yang selalu menurun sepanjang aliran UV -&gt; IR dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas keberadaan fungsi c(g) yang selalu menurun sepanjang aliran UV -&gt; IR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Uji ketaksamaan c_UV &gt;= c_IR pada model minimal 2D. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D) tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 15 (Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik) secara konsisten dalam seri Fisika Kuantum. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Zamolodchikov (1986)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Keireversibilitas Aliran RG dan Teorema-c Zamolodchikov (2D).</p>

  </details>

  <details>
  <summary><h3>B. Teorema-a Komargodski-Schwimmer (4D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Teorema-a Komargodski-Schwimmer (4D) memakai generalisasi empat dimensi monotonisitas derajat kebebasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis generalisasi empat dimensi monotonisitas derajat kebebasan.</li>
    <li>Teorema-a Komargodski-Schwimmer (4D): analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Komargodski-Schwimmer (2011).</li>
    <li>Latihan inti: Bandingkan makna c (2D) dan a (4D) dalam mengukur anomali Weyl.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 15 menegaskan makna generalisasi empat dimensi monotonisitas derajat kebebasan supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi generalisasi empat dimensi monotonisitas derajat kebebasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Bandingkan makna c (2D) dan a (4D) dalam mengukur anomali Weyl. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 15 (Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik) secara konsisten dalam seri Fisika Kuantum. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Komargodski-Schwimmer (2011)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Teorema-a Komargodski-Schwimmer (4D).</p>

  </details>

  <details>
  <summary><h3>C. Keamanan Asimptotik (Asymptotic Safety) Weinberg</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Keamanan Asimptotik (Asymptotic Safety) Weinberg beserta nilai parameter gagasan titik tetap UV tak-Gaussian bagi teori non-renormalisabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi gagasan titik tetap UV tak-Gaussian bagi teori non-renormalisabel.</li>
    <li>Keamanan Asimptotik (Asymptotic Safety) Weinberg: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg (1979).</li>
    <li>Latihan inti: Bedakan kebebasan asimptotik (g* = 0) dari keamanan asimptotik (g* &gt; 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional gagasan titik tetap UV tak-Gaussian bagi teori non-renormalisabel dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk gagasan titik tetap UV tak-Gaussian bagi teori non-renormalisabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Bedakan kebebasan asimptotik (g* = 0) dari keamanan asimptotik (g* &gt; 0). Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek gagasan titik tetap UV tak-Gaussian bagi teori non-renormalisabel pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 15 (Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik) secara konsisten dalam seri Fisika Kuantum. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Weinberg (1979)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Keamanan Asimptotik (Asymptotic Safety) Weinberg.</p>

  </details>

  <details>
  <summary><h3>D. Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan keseimbangan beta_0 kecil negatif melawan beta_1 positif di Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku keseimbangan beta_0 kecil negatif melawan beta_1 positif.</li>
    <li>Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Banks-Zaks (1982).</li>
    <li>Latihan inti: Hitung nilai titik tetap alpha* = -4 pi beta_0 / beta_1 pada jendela konformal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: keseimbangan beta_0 kecil negatif melawan beta_1 positif; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi keseimbangan beta_0 kecil negatif melawan beta_1 positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Hitung nilai titik tetap alpha* = -4 pi beta_0 / beta_1 pada jendela konformal. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 15 (Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik) secara konsisten dalam seri Fisika Kuantum. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Banks-Zaks (1982)</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Titik Tetap Banks-Zaks pada Teori Gauge dengan Banyak Fermion.</p>

  </details>

  <details>
  <summary><h3>E. Tinjauan Ringkas Beda Metode Kontinu vs Kisi (Tanpa Bahas Lattice)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian alasan kisi menyediakan pengatur UV non-perturbatif alternatif agar pembaca cermat mengevaluasi Tinjauan Ringkas Beda Metode Kontinu vs Kisi (Tanpa Bahas Lattice).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis alasan kisi menyediakan pengatur UV non-perturbatif alternatif.</li>
    <li>Tinjauan Ringkas Beda Metode Kontinu vs Kisi (Tanpa Bahas Lattice): analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Tegaskan batas Buku 40: hanya menyebut keberadaan kisi tanpa mengulasnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis alasan kisi menyediakan pengatur UV non-perturbatif alternatif diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung alasan kisi menyediakan pengatur UV non-perturbatif alternatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Tegaskan batas Buku 40: hanya menyebut keberadaan kisi tanpa mengulasnya. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Tinjauan Ringkas Beda Metode Kontinu vs Kisi (Tanpa Bahas Lattice) sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan materi terdahulu di Bab 15 (Renormalisasi Non-Perturbatif: Teorema c, a, dan Keamanan Asimptotik) secara konsisten dalam seri Fisika Kuantum. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan salah tanda saat menuliskan suku dimensi pohon pada Tinjauan Ringkas Beda Metode Kontinu vs Kisi (Tanpa Bahas Lattice).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG</h2></summary>

<p><strong>Catatan:</strong> Koreksi salah kaprah yang kerap terjadi saat menurunkan fungsi beta, membedakan mu vs Lambda, dan menafsirkan skema. Seluruh pembahasan Bab 16 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi bertumpu pada menjaga konsistensi tanda antara beta(lambda) dan kopling tak-berdimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter menjaga konsistensi tanda antara beta(lambda) dan kopling tak-berdimensi.</li>
    <li>Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi: analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Physics SE.</li>
    <li>Latihan inti: Uji ulang tanda suku pohon (d-4) lambda saat d = 4 - epsilon &lt; 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta menjaga konsistensi tanda antara beta(lambda) dan kopling tak-berdimensi dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung menjaga konsistensi tanda antara beta(lambda) dan kopling tak-berdimensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Uji ulang tanda suku pohon (d-4) lambda saat d = 4 - epsilon &lt; 4. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG serta prasyarat analisis teori medan efektif. Sumber: https://physics.stackexchange.com/questions/786138/peskin-and-schrorders-qft-eq-12-131-beta-function-of-phi4-theory | Physics SE</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Salah Tanda pada Fungsi Beta: d-4 vs 4-d di Regularisasi Dimensi selalu jelas.</p>

  </details>

  <details>
  <summary><h3>B. Menganggap Parameter MS-bar Sebagai Besaran Teramati Langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri ketergantungan skema pada pole subtraction dan syarat observables bagi kasus loop pada Menganggap Parameter MS-bar Sebagai Besaran Teramati Langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas ketergantungan skema pada pole subtraction dan syarat observables.</li>
    <li>Menganggap Parameter MS-bar Sebagai Besaran Teramati Langsung: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Jelaskan mengapa observabel fisik harus tidak bergantung pada pilihan mu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 16 menegaskan makna ketergantungan skema pada pole subtraction dan syarat observables supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup ketergantungan skema pada pole subtraction dan syarat observables.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Jelaskan mengapa observabel fisik harus tidak bergantung pada pilihan mu. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG serta prasyarat analisis teori medan efektif. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Menganggap Parameter MS-bar Sebagai Besaran Teramati Langsung selalu jelas.</p>

  </details>

  <details>
  <summary><h3>C. Melupakan Ketergantungan Logaritmik mu di dalam Integral Feynman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan penyebab kegagalan ekstraksi koefisien beta dari satu-loop secara terstruktur guna membedah prinsip Melupakan Ketergantungan Logaritmik mu di dalam Integral Feynman di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik penyebab kegagalan ekstraksi koefisien beta dari satu-loop.</li>
    <li>Melupakan Ketergantungan Logaritmik mu di dalam Integral Feynman: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Tunjukkan cara memunculkan ln(mu^2 / p^2) dengan tepat dari faktor mu^(2 epsilon).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional penyebab kegagalan ekstraksi koefisien beta dari satu-loop dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh penyebab kegagalan ekstraksi koefisien beta dari satu-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Tunjukkan cara memunculkan ln(mu^2 / p^2) dengan tepat dari faktor mu^(2 epsilon). Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek penyebab kegagalan ekstraksi koefisien beta dari satu-loop pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG serta prasyarat analisis teori medan efektif. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Melupakan Ketergantungan Logaritmik mu di dalam Integral Feynman selalu jelas.</p>

  </details>

  <details>
  <summary><h3>D. Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi syarat regularisasi serta konsistensi Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet' memakai pandangan Wilsonian menegaskan parameter bare hanyalah batas UV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter pandangan Wilsonian menegaskan parameter bare hanyalah batas UV.</li>
    <li>Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet': analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Bandingkan filosofi subtraksi lama dengan pemahaman EFT modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: pandangan Wilsonian menegaskan parameter bare hanyalah batas UV; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi pandangan Wilsonian menegaskan parameter bare hanyalah batas UV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Bandingkan filosofi subtraksi lama dengan pemahaman EFT modern. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet' di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG serta prasyarat analisis teori medan efektif. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Menganggap Renormalisasi Sebagai 'Menyapu Ketakhinggaan ke Bawah Karpet' selalu jelas.</p>

  </details>

  <details>
  <summary><h3>E. Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca diharapkan menguasai struktur analitik Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik beserta nilai parameter beta(g*) = 0 adalah titik diam aliran skala, bukan dV/dphi = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas beta(g*) = 0 adalah titik diam aliran skala, bukan dV/dphi = 0.</li>
    <li>Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Berikan satu contoh kontras antara solusi dV/dphi=0 dan beta(lambda)=0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis beta(g*) = 0 adalah titik diam aliran skala, bukan dV/dphi = 0 diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas beta(g*) = 0 adalah titik diam aliran skala, bukan dV/dphi = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Berikan satu contoh kontras antara solusi dV/dphi=0 dan beta(lambda)=0. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penopang teknis kajian Jebakan Teknis dan Kesalahan Umum dalam Perhitungan RG serta prasyarat analisis teori medan efektif. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan perbedaan titik tetap RG dan minimum potensial klasik di Mencampuradukkan Titik Tetap UV dengan Minimum Potensial Klasik selalu jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG</h2></summary>

<p><strong>Catatan:</strong> Seri soal hitungan penuh mencakup phi^4, Yukawa, QED, dan Yang-Mills dari diagram Feynman sampai aliran kopling. Seluruh pembahasan Bab 17 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Hitung Fungsi Beta Yukawa dan Aliran Gabungan (g, lambda)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai sistem ODE kopling ganda d(lambda)/dt dan dg/dt satu-loop saat meninjau aliran skala Hitung Fungsi Beta Yukawa dan Aliran Gabungan (g, lambda).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala sistem ODE kopling ganda d(lambda)/dt dan dg/dt satu-loop.</li>
    <li>Hitung Fungsi Beta Yukawa dan Aliran Gabungan (g, lambda): analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Peskin-Schroeder.</li>
    <li>Latihan inti: Sketsa diagram fase arah panah RG pada bidang (g^2, lambda).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta sistem ODE kopling ganda d(lambda)/dt dan dg/dt satu-loop dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas sistem ODE kopling ganda d(lambda)/dt dan dg/dt satu-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Sketsa diagram fase arah panah RG pada bidang (g^2, lambda). Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Hitung Fungsi Beta Yukawa dan Aliran Gabungan (g, lambda) tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG, sesuai batas cakupan Buku 40. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Peskin-Schroeder</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter sistem ODE kopling ganda d(lambda)/dt dan dg/dt satu-loop MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi Pole 1/epsilon dan Dimensi Anomali QED</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Verifikasi Pole 1/epsilon dan Dimensi Anomali QED lewat turunan Z_2, Z_3, dan verifikasi beta(e) = e^3/(12 pi^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole turunan Z_2, Z_3, dan verifikasi beta(e) = e^3/(12 pi^2).</li>
    <li>Verifikasi Pole 1/epsilon dan Dimensi Anomali QED: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Hitung perubahan nilai kopling e pada pergeseran skala 1 GeV ke 100 GeV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 17 menegaskan makna turunan Z_2, Z_3, dan verifikasi beta(e) = e^3/(12 pi^2) supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi turunan Z_2, Z_3, dan verifikasi beta(e) = e^3/(12 pi^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Hitung perubahan nilai kopling e pada pergeseran skala 1 GeV ke 100 GeV. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG, sesuai batas cakupan Buku 40. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter turunan Z_2, Z_3, dan verifikasi beta(e) = e^3/(12 pi^2) MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>C. Hitung Nilai Eksponen Kritis Wilson-Fisher untuk Model O(N)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Hitung Nilai Eksponen Kritis Wilson-Fisher untuk Model O(N) bertumpu pada ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi asimptotik ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N.</li>
    <li>Hitung Nilai Eksponen Kritis Wilson-Fisher untuk Model O(N): analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Wilson-Fisher (1972).</li>
    <li>Latihan inti: Substitusikan N = 1 (Ising), N = 2 (XY), dan N = 3 (Heisenberg) pada d=3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Substitusikan N = 1 (Ising), N = 2 (XY), dan N = 3 (Heisenberg) pada d=3. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG, sesuai batas cakupan Buku 40. Sumber: https://users.jyu.fi/~kainulai/Sites/QFT-2_2024/harj/QFT-2_2024_5.pdf | Wilson-Fisher (1972)</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter ekspansi hingga orde O(epsilon) sebagai fungsi jumlah komponen N MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Skala Lambda_QCD dari Pengukuran alpha_s(M_Z) = 0,118</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan inti terletak pada penurunan mandiri pembalikan formula lari kopling satu-loop dan dua-loop bagi kasus loop pada Menghitung Skala Lambda_QCD dari Pengukuran alpha_s(M_Z) = 0,118.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinjauan skala pembalikan formula lari kopling satu-loop dan dua-loop.</li>
    <li>Menghitung Skala Lambda_QCD dari Pengukuran alpha_s(M_Z) = 0,118: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Evaluasi Lambda^(5) untuk n_f = 5 dari alpha_s(91,19 GeV) = 0,118.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: pembalikan formula lari kopling satu-loop dan dua-loop; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi pembalikan formula lari kopling satu-loop dan dua-loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Evaluasi Lambda^(5) untuk n_f = 5 dari alpha_s(91,19 GeV) = 0,118. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Menghitung Skala Lambda_QCD dari Pengukuran alpha_s(M_Z) = 0,118 di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG, sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter pembalikan formula lari kopling satu-loop dan dua-loop MS-bar dengan observabel fisik langsung.</p>

  </details>

  <details>
  <summary><h3>E. Audit Sisa Skala mu pada Penampang Lintang Terpotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan memvariasikan mu antara Q/2 hingga 2Q sebagai estimasi galat teoritis secara terstruktur guna membedah prinsip Audit Sisa Skala mu pada Penampang Lintang Terpotong di teori medan kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi pole memvariasikan mu antara Q/2 hingga 2Q sebagai estimasi galat teoritis.</li>
    <li>Audit Sisa Skala mu pada Penampang Lintang Terpotong: analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Hitung persentase penyusutan sensitivitas mu dari orde LO ke NLO.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis memvariasikan mu antara Q/2 hingga 2Q sebagai estimasi galat teoritis diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung memvariasikan mu antara Q/2 hingga 2Q sebagai estimasi galat teoritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Hitung persentase penyusutan sensitivitas mu dari orde LO ke NLO. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Audit Sisa Skala mu pada Penampang Lintang Terpotong sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan alur pembahasan Bab 17: Latihan Perhitungan Lengkap Renormalisasi dan RG, sesuai batas cakupan Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari menyamakan nilai parameter memvariasikan mu antara Q/2 hingga 2Q sebagai estimasi galat teoritis MS-bar dengan observabel fisik langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Integrasi: Unifikasi Kopling Gauge Model Standar</h2></summary>

<p><strong>Catatan:</strong> Penerapan persamaan RGE satu-loop terhadap ketiga kopling (alpha_1, alpha_2, alpha_3) dari M_Z menuju skala GUT ~ 10^16 GeV. Seluruh pembahasan Bab 18 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Normalisasi SU(5) untuk Kopling Hipermuatan alpha_1 = (5/3) alpha_Y</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan penyelarasan konvensi hipermuatan agar ketiga kopling setara di GUT untuk menyelesaikan soal Normalisasi SU(5) untuk Kopling Hipermuatan alpha_1 = (5/3) alpha_Y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi penyelarasan konvensi hipermuatan agar ketiga kopling setara di GUT.</li>
    <li>Normalisasi SU(5) untuk Kopling Hipermuatan alpha_1 = (5/3) alpha_Y: analisis teknis dan struktur divergensi.</li>
    <li>Kontras antara skema on-shell dan MS-bar.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Georgi-Glashow (1974).</li>
    <li>Latihan inti: Turunkan faktor normalisasi 5/3 dari penjumlahan Tr(Y^2) dan Tr(T_3^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta penyelarasan konvensi hipermuatan agar ketiga kopling setara di GUT dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung penyelarasan konvensi hipermuatan agar ketiga kopling setara di GUT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Turunkan faktor normalisasi 5/3 dari penjumlahan Tr(Y^2) dan Tr(T_3^2). Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Normalisasi SU(5) untuk Kopling Hipermuatan alpha_1 = (5/3) alpha_Y tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Georgi-Glashow (1974)</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada penyelarasan konvensi hipermuatan agar ketiga kopling setara di GUT.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien beta_0 Satu-Loop untuk (U(1)_Y, SU(2)_L, SU(3)_C)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Koefisien beta_0 Satu-Loop untuk (U(1)_Y, SU(2)_L, SU(3)_C) menggunakan b_1 = 41/10, b_2 = -19/6, b_3 = -7 untuk Model Standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku b_1 = 41/10, b_2 = -19/6, b_3 = -7 untuk Model Standar.</li>
    <li>Koefisien beta_0 Satu-Loop untuk (U(1)_Y, SU(2)_L, SU(3)_C): analisis teknis dan struktur divergensi.</li>
    <li>Uji konsistensi simetri gauge/Ward.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Hitung kemiringan garis 1/alpha_i(mu) terhadap ln(mu/M_Z).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 18 menegaskan makna b_1 = 41/10, b_2 = -19/6, b_3 = -7 untuk Model Standar supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian dimensi massa dan limit energi rendah ketika menurunkan formula tertutup b_1 = 41/10, b_2 = -19/6, b_3 = -7 untuk Model Standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Hitung kemiringan garis 1/alpha_i(mu) terhadap ln(mu/M_Z). Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada b_1 = 41/10, b_2 = -19/6, b_3 = -7 untuk Model Standar.</p>

  </details>

  <details>
  <summary><h3>C. Plot Konvergensi Garis Lurus 1/alpha_i terhadap ln(mu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV saat meninjau aliran skala Plot Konvergensi Garis Lurus 1/alpha_i terhadap ln(mu).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kajian teknis pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV.</li>
    <li>Plot Konvergensi Garis Lurus 1/alpha_i terhadap ln(mu): analisis teknis dan struktur divergensi.</li>
    <li>Pemeriksaan faktor simetri serta warna.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | PDG.</li>
    <li>Latihan inti: Tentukan titik potong sepasang (1,2), (2,3), dan (1,3) secara aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan syarat kebebasan skala d/d(ln mu) pada fungsi Green telanjang untuk memperoleh pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Tentukan titik potong sepasang (1,2), (2,3), dan (1,3) secara aljabar. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | PDG</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada pembuktian bahwa ketiga garis SM hampir bertemu namun meleset di 10^14-10^16 GeV.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas Titik Potong terhadap Konten Partikel Baru (MSSM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi mencakup ketepatan memisahkan pengurangan divergensi dan prediksi fisis Sensitivitas Titik Potong terhadap Konten Partikel Baru (MSSM) lewat mengapa tambahan mitra supersimetri merapatkan pertemuan di 2e16 GeV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dimensi mengapa tambahan mitra supersimetri merapatkan pertemuan di 2e16 GeV.</li>
    <li>Sensitivitas Titik Potong terhadap Konten Partikel Baru (MSSM): analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Dimopoulos et al. (1981).</li>
    <li>Latihan inti: Bandingkan perubahan kemiringan b_i akibat penambahan skalar dan fermion baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: mengapa tambahan mitra supersimetri merapatkan pertemuan di 2e16 GeV; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari integral loop momentum, terapkan regularisasi untuk mengekstrak pole, lalu evaluasi mengapa tambahan mitra supersimetri merapatkan pertemuan di 2e16 GeV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Praktik analitik: Bandingkan perubahan kemiringan b_i akibat penambahan skalar dan fermion baru. Rujuk sumber primer untuk mengecek koefisien numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Sensitivitas Titik Potong terhadap Konten Partikel Baru (MSSM) di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Dimopoulos et al. (1981)</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada mengapa tambahan mitra supersimetri merapatkan pertemuan di 2e16 GeV.</p>

  </details>

  <details>
  <summary><h3>E. Makna Fisik Skala GUT dan Batas Validitas Ekstrapolasi RGE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Subbab ini melatih penyusunan langkah renormalisasi yang bersih pada Makna Fisik Skala GUT dan Batas Validitas Ekstrapolasi RGE bertumpu pada penghindaran asumsi 'gurun energi' tanpa bukti langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku penghindaran asumsi 'gurun energi' tanpa bukti langsung.</li>
    <li>Makna Fisik Skala GUT dan Batas Validitas Ekstrapolasi RGE: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT.</li>
    <li>Latihan inti: Catat efek ambang partikel berat GUT terhadap nilai prediksi alpha_s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis penghindaran asumsi 'gurun energi' tanpa bukti langsung diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas penghindaran asumsi 'gurun energi' tanpa bukti langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mandiri: Catat efek ambang partikel berat GUT terhadap nilai prediksi alpha_s. Tulis tafsiran fisis hasil dalam 3 kalimat lugas.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Makna Fisik Skala GUT dan Batas Validitas Ekstrapolasi RGE sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Berelasi langsung dengan arsitektur renormalisasi dan group renormalisasi Buku 40. Sumber: https://physics.stackexchange.com/questions/461359/understanding-irrelevant-operators-in-wilsonian-rg | Schwartz QFT</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru bila mengira teori non-renormalisabel tidak dapat diprediksi di energi rendah pada penghindaran asumsi 'gurun energi' tanpa bukti langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis Akhir dan Transisi Menuju Buku 41</h2></summary>

<p><strong>Catatan:</strong> Merangkum keutuhan metode renormalisasi-RG dari divergensi UV hingga Wilsonian EFT serta jembatan menuju buku berikutnya. Seluruh pembahasan Bab 19 mematuhi Batas Cakupan Buku 40 (tanpa pembahasan lattice QCD).</p>

  <details>
  <summary><h3>A. Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dilatih memetakan hubungan parameter bare, ter-renormalisasi, dan diagram langkah baku menangani divergensi di setiap orde loop di Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik diagram langkah baku menangani divergensi di setiap orde loop.</li>
    <li>Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE: analisis teknis dan struktur divergensi.</li>
    <li>Dampak terhadap lari kopling energi tinggi.</li>
    <li>Rujukan primer: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4.</li>
    <li>Latihan inti: Buat daftar periksa 6 tahap perhitungan satu-loop yang siap pakai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan fungsi Gamma Euler, konstanta Euler-Mascheroni gamma_E, serta diagram langkah baku menangani divergensi di setiap orde loop dijaga konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan transformasi penskalaan Wilsonian di cangkang momentum lalu periksa stabilitas diagram langkah baku menangani divergensi di setiap orde loop.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerjakan: Buat daftar periksa 6 tahap perhitungan satu-loop yang siap pakai. Verifikasi seluruh tanda minus dan faktor 1/(16 pi^2).</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE tidak memperdalam teori gravitasi kuantum penuh maupun string theory.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (Sintesis Akhir dan Transisi Menuju Buku 41); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.southampton.ac.uk/~doug/qft/aqft4.pdf | Southampton AQFT4</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Peta Alur Kerja Lengkap: Regularisasi -&gt; Renormalisasi -&gt; RGE.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Dua Perspektif: Dyson-BPHZ vs Wilson-EFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan diarahkan pada pembuktian evolusi cara pandang fisikawan dari 1950-an ke abad ke-21 agar pembaca cermat mengevaluasi Perbandingan Dua Perspektif: Dyson-BPHZ vs Wilson-EFT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter evolusi cara pandang fisikawan dari 1950-an ke abad ke-21.</li>
    <li>Perbandingan Dua Perspektif: Dyson-BPHZ vs Wilson-EFT: analisis teknis dan struktur divergensi.</li>
    <li>Implikasi universalitas di titik kritis.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Ringkas kelebihan pedagogis dan teknis masing-masing sudut pandang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium Bab 19 menegaskan makna evolusi cara pandang fisikawan dari 1950-an ke abad ke-21 supaya tak tertukar antara bare dan renormalized.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameterisasi Feynman dan rotasi Wick sebelum menyelesaikan integral bagi evolusi cara pandang fisikawan dari 1950-an ke abad ke-21.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus: Ringkas kelebihan pedagogis dan teknis masing-masing sudut pandang. Soroti apakah hasil bergantung pada skema MS vs on-shell.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi aksi kisi Wilson maupun algoritma Monte Carlo QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (Sintesis Akhir dan Transisi Menuju Buku 41); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Perbandingan Dua Perspektif: Dyson-BPHZ vs Wilson-EFT.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Hasil Kunci Buku 40 (MS-bar, beta, Wilson-Fisher)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar terukur dari kemampuan mengolah persamaan tabel referensi cepat rumus satu-loop bagi phi^4, QED, dan Yang-Mills untuk menyelesaikan soal Ringkasan Hasil Kunci Buku 40 (MS-bar, beta, Wilson-Fisher).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi batas tabel referensi cepat rumus satu-loop bagi phi^4, QED, dan Yang-Mills.</li>
    <li>Ringkasan Hasil Kunci Buku 40 (MS-bar, beta, Wilson-Fisher): analisis teknis dan struktur divergensi.</li>
    <li>Kaitan erat dengan kebebasan skala mu.</li>
    <li>Rujukan primer: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3.</li>
    <li>Latihan inti: Susun tabel 4x4 berisi beta_0, tanda aliran IR/UV, dan status kutub Landau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi operasional tabel referensi cepat rumus satu-loop bagi phi^4, QED, dan Yang-Mills dipakai seragam mengikuti standar Peskin-Schroeder dan catatan AQFT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan diferensial aliran skala menggunakan metode karakteristik untuk tabel referensi cepat rumus satu-loop bagi phi^4, QED, dan Yang-Mills.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal hitungan: Susun tabel 4x4 berisi beta_0, tanda aliran IR/UV, dan status kutub Landau. Bandingkan nilai akhir terhadap batas klasik.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek tabel referensi cepat rumus satu-loop bagi phi^4, QED, dan Yang-Mills pada dimensi standar 4D dan ekspansi 4-epsilon tanpa simulasi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (Sintesis Akhir dan Transisi Menuju Buku 41); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: http://fma.if.usp.br/~burdman/QFT2/lecture_3.pdf | USP QFT2 Lecture 3</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Ringkasan Hasil Kunci Buku 40 (MS-bar, beta, Wilson-Fisher).</p>

  </details>

  <details>
  <summary><h3>D. Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran utama meliputi audit rumus dan verifikasi batas skala Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut menggunakan panduan membaca Peskin-Schroeder, Schwartz, dan catatan Cambridge/Southampton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi analitik panduan membaca Peskin-Schroeder, Schwartz, dan catatan Cambridge/Southampton.</li>
    <li>Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut: analisis teknis dan struktur divergensi.</li>
    <li>Rujukan langsung ke catatan kuliah primer.</li>
    <li>Rujukan primer: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT.</li>
    <li>Latihan inti: Pilih satu bab lanjutan untuk memperdalam topik keamanan asimptotik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besaran utama: panduan membaca Peskin-Schroeder, Schwartz, dan catatan Cambridge/Southampton; lambang skala mu, cutoff UV Lambda, parameter dimensi d = 4 - 2 epsilon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan pole tunggal 1/epsilon di skema MS ke rumus beta guna mendapatkan ekspresi panduan membaca Peskin-Schroeder, Schwartz, dan catatan Cambridge/Southampton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan utama: Pilih satu bab lanjutan untuk memperdalam topik keamanan asimptotik. Cek kesesuaian dimensi massa di setiap suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut di rezim kontinu perturbatif/Wilsonian; tidak membahas lattice QCD.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (Sintesis Akhir dan Transisi Menuju Buku 41); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://www.damtp.cam.ac.uk/user/dbs26/AQFT/Wilsonchap.pdf | Cambridge AQFT</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Daftar Pustaka Utama Terverifikasi dan Arah Bacaan Lanjut.</p>

  </details>

  <details>
  <summary><h3>E. Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir ditunjukkan oleh ketepatan memakai catatan batas cakupan: Lattice QCD belum dialokasikan di seri ini saat meninjau aliran skala Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan parameter catatan batas cakupan: Lattice QCD belum dialokasikan di seri ini.</li>
    <li>Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD): analisis teknis dan struktur divergensi.</li>
    <li>Pembedaan antara metode kontinu dan kisi.</li>
    <li>Rujukan primer: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG.</li>
    <li>Latihan inti: Rumuskan mengapa studi non-perturbatif kisi menjadi kandidat buku masa depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah teknis catatan batas cakupan: Lattice QCD belum dialokasikan di seri ini diselaraskan dengan terminologi literatur group renormalisasi modern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah parameter Lagrangian menjadi bagian ter-renormalisasi plus counterterm, kemudian hitung catatan batas cakupan: Lattice QCD belum dialokasikan di seri ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tantangan prosedur: Rumuskan mengapa studi non-perturbatif kisi menjadi kandidat buku masa depan. Periksa dampak koreksi loop orde lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konsep inti Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD) sesuai cakupan Buku 40 tanpa menyalin isi penuh QCD kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 19 (Sintesis Akhir dan Transisi Menuju Buku 41); memperdalam landasan teori medan kuantum Buku 39–41. Sumber: https://en.wikipedia.org/wiki/Renormalization_group | Wikipedia RG</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai kekeliruan melupakan faktor skala mu^(2 epsilon) pada integral Transisi ke Buku 41 dan Usulan Topik Lanjutan (Lattice QCD).</p>

  </details>

</details>
