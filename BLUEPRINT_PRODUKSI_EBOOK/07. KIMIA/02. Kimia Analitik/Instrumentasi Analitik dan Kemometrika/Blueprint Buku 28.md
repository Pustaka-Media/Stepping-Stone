<h1>Ketidakpastian Pengukuran dan ISO 17025</h1>
<p><strong>Batas Cakupan:</strong> Buku ini membahas secara menyeluruh evaluasi dan pelaporan ketidakpastian pengukuran dalam kimia analitik (spesifikasi besaran ukur, diagram tulang ikan, distribusi probabilitas, evaluasi Tipe A dan Tipe B, propagasi hukum GUM dan metode Kragten, korelasi, ketidakpastian diperluas dan derajat kebebasan efektif Welch-Satterthwaite, simulasi Monte Carlo dan ketidakpastian dekat nol, pendekatan top-down Nordtest/ISO 21748/PT, integrasi bias/recovery/matriks, ketidakpastian sampling duplikat seimbang, evaluasi skor En), persyaratan teknis ISO/IEC 17025:2017, aturan keputusan ILAC-G8/JCGM 106, serta implementasi akreditasi laboratorium pengujian oleh KAN di Indonesia. TIDAK membahas teori statistika inferensial umum (Bidang 05 KEDOKTERAN DAN ILMU KESEHATAN, rumpun Epidemiologi dan Biostatistika), rincian validasi metode penuh (Buku 25), kemometrika PCA/PLS (Buku 26), maupun protokol eksperimen blanko dan spike recovery rinci (Buku 27).</p>

<h2>Referensi Utama</h2>
<ol>
<li>JCGM 100:2008. Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections). Bureau International des Poids et Mesures (BIPM). https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf</li>
<li>JCGM 101:2008. Evaluation of measurement data — Supplement 1 to the GUM: Propagation of distributions using a Monte Carlo method. Bureau International des Poids et Mesures (BIPM).</li>
<li>JCGM 106:2012. Evaluation of measurement data — The role of measurement uncertainty in conformity assessment. Bureau International des Poids et Mesures (BIPM). https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf</li>
<li>Ellison, S. L. R., & Williams, A. (eds.) (2012). Eurachem/CITAC Guide: Quantifying Uncertainty in Analytical Measurement (Ed. 3, QUAM). ISBN 978-0-948926-30-3. https://www.eurachem.org/index.php/publications/guides/quam</li>
<li>Williams, A., & Magnusson, B. (eds.) (2021). Eurachem/CITAC Guide: Use of uncertainty information in compliance assessment (Ed. 2, MUC). ISBN 978-0-948926-38-9. https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf</li>
<li>ISO/IEC 17025:2017 (diadopsi BSN sebagai SNI ISO/IEC 17025:2017). General requirements for the competence of testing and calibration laboratories. International Organization for Standardization.</li>
<li>ILAC-G17:01/2021. ILAC Guidelines for Measurement Uncertainty in Testing. International Laboratory Accreditation Cooperation. https://www.ukas.com/wp-content/uploads/schedule_uploads/759162/ILAC_G17_01_2021.pdf</li>
<li>ILAC-G8:09/2019. Guidelines on Decision Rules and Statements of Conformity. International Laboratory Accreditation Cooperation.</li>
<li>ISO 21748:2017. Guidance for the use of repeatability, reproducibility and trueness estimates in measurement uncertainty evaluation. International Organization for Standardization.</li>
<li>Thompson, M., Ellison, S., Fajgelj, A., Willetts, P., & Wood, R. (1999). Harmonised Guidelines for the Use of Recovery Information in Analytical Measurement. Pure and Applied Chemistry, 71(2), 337–348 (Codex CAC/GL 37-2001). https://www.fao.org/input/download/standards/376/CXG_037e.pdf</li>
</ol>

<h2>Daftar Bab Buku 28</h2>
<details>
<summary><h2>Bab 1: Fondasi Metrologi Kimia dan Peran Ketidakpastian Pengukuran</h2></summary>
<p><em>Konteks bab:</em> Bab pembuka menempatkan ketidakpastian pengukuran sebagai bahasa universal kualitas hasil analisis kimia dalam sistem akreditasi modern, menghubungkan konsep besaran ukur, galat, dan ketertelusuran metrologi tanpa masuk ke statistika inferensial umum.</p>
<p><strong>Catatan:</strong> Gunakan notasi GUM (JCGM 100:2008) secara konsisten sejak bab pertama agar pembaca terbiasa membedakan galat dari ketidakpastian.</p>
<details>
<summary><h3>A. Mengapa hasil uji tanpa ketidakpastian tidak lengkap secara metrologi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa angka tunggal tanpa rentang ketidakpastian tidak memadai untuk pengambilan keputusan teknis maupun hukum.</p>
<h4>Poin bahasan</h4><p>Konsep nilai benar yang tidak diketahui; peran ketidakpastian dalam membandingkan hasil terhadap baku mutu dan antar-laboratorium; implikasi pada perdagangan dan regulasi lingkungan.</p>
<h4>Definisi &amp; notasi</h4><p>Ketidakpastian pengukuran ($u$ atau $U$): parameter non-negatif yang mencirikan sebaran nilai besaran yang secara beralasan dapat diatribusikan pada besaran ukur (measurand).</p>
<h4>Rumus &amp; prosedur</h4><p>Pernyataan hasil baku ditulis $y \pm U$ disertai faktor cakupan $k$ dan tingkat kepercayaan (umumnya $k = 2$ untuk sekitar 95%).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kadar timbal (Pb) air minum dilaporkan $0{,}009 \pm 0{,}002$ mg/L ($k = 2$, 95%) terhadap ambang 0,010 mg/L. Latihan: Jelaskan perbedaan kesimpulan jika hasil hanya dilaporkan 0,009 mg/L tanpa $U$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konsep ketidakpastian analitik; teori statistika inferensial umum tidak dibahas di buku ini (dibahas di Bidang 05). Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Landasan bagi seluruh Bab 2 hingga Bab 19, khususnya aturan keputusan pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menganggap angka di belakang koma yang banyak pada layar instrumen sebagai bukti ketelitian tinggi.</p>
</details>
<details>
<summary><h3>B. Perbedaan galat, bias, presisi, dan ketidakpastian pengukuran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Meluruskan miskonsepsi klasik antara galat (error) dan ketidakpastian (uncertainty) sesuai VIM dan GUM.</p>
<h4>Poin bahasan</h4><p>Galat sebagai selisih nilai terukur terhadap nilai acuan; bias sebagai taksiran galat sistematis; presisi (keterulangan dan reproduksibilitas); ketidakpastian sebagai ukuran keraguan.</p>
<h4>Definisi &amp; notasi</h4><p>Galat: $e = x - x_{\text{ref}}$; bias: $\delta = \bar{x} - x_{\text{ref}}$; simpangan baku: $s$; ketidakpastian baku: $u(x)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Galat acak menghasilkan sebaran, sedangkan galat sistematis yang diketahui wajib dikoreksi (atau diperhitungkan jika tidak dikoreksi). Ketidakpastian bukan sekadar nilai $|e|$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran CRM Zn (sertifikat 100,0 mg/kg) memberi rata-rata 98,2 mg/kg ($s = 1{,}0$ mg/kg). Bias teramati $-1{,}8$ mg/kg, bukan otomatis $U = 1{,}8$ mg/kg. Latihan: Klasifikasikan drift baseline dan derau detektor sebagai komponen sistematis atau acak.</p>
<h4>Batas Cakupan</h4><p>Membatasi bahasan pada terminologi metrologi dasar; evaluasi recovery detail berada di Buku 27. Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Mendasari pemodelan Tipe A dan Tipe B pada Bab 5 dan Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nilai galat pengukuran tunggal dengan ketidakpastian pengukuran metode.</p>
</details>
<details>
<summary><h3>C. Ketertelusuran metrologi dan rantai kalibrasi menuju satuan SI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan bagaimana setiap angka kimia dapat ditelusuri ke satuan SI melalui rantai kalibrasi yang tak terputus.</p>
<h4>Poin bahasan</h4><p>Konsep CRM/SRM, standar primer, kalibrator bersertifikat, dan kontribusi ketidakpastian di setiap mata rantai kalibrasi.</p>
<h4>Definisi &amp; notasi</h4><p>Ketertelusuran metrologi: sifat hasil pengukuran yang dapat dihubungkan ke acuan melalui rantai kalibrasi terdokumentasi dan tak terputus, masing-masing berkontribusi pada $u$.</p>
<h4>Rumus &amp; prosedur</h4><p>Diagram rantai: SI (kg, mol, m) → NMI (mis. SNSU-BSN / NIST) → CRM / anak timbangan kelas E2/F1 → kalibrasi neraca/labu ukur → hasil uji sampel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kalibrasi neraca analitik menggunakan anak timbangan F1 ($U_{\text{sert}} = 0{,}10$ mg, $k = 2$) memberi $u_{\text{cal}} = 0{,}05$ mg. Latihan: Petakan rantai ketertelusuran untuk analisis kadar kafein dengan HPLC-UV.</p>
<h4>Batas Cakupan</h4><p>Membahas ketertelusuran dari sudut pandang laboratorium penguji; kalibrasi primer NMI berada di luar cakupan. Sumber: ISO/IEC 17025:2017; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan persyaratan ISO/IEC 17025 klausul 6.5 pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Membeli standar kimia murah tanpa sertifikat CoA/CRM lalu mengklaim hasil tertelusur ke SI.</p>
</details>
<details>
<summary><h3>D. Perbedaan ketidakpastian pengujian dan ketidakpastian kalibrasi (CMC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kewajiban evaluasi ketidakpastian antara laboratorium pengujian kimia dan laboratorium kalibrasi.</p>
<h4>Poin bahasan</h4><p>Persyaratan klausul 7.6 ISO/IEC 17025:2017; konsep Calibration and Measurement Capability (CMC); sifat matriks kimia yang kompleks.</p>
<h4>Definisi &amp; notasi</h4><p>CMC: ketidakpastian pengukuran terkecil yang dapat dicapai laboratorium kalibrasi dalam lingkup akreditasinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Laboratorium kalibrasi wajib mengevaluasi $U$ untuk semua kalibrasi. Laboratorium pengujian kimia mengidentifikasi kontribusi signifikan dan mengevaluasi $U$ secara teknis terjustifikasi (termasuk pendekatan top-down).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lab kalibrasi pipet melaporkan $U = 0{,}004$ mL pada volume 10,00 mL; lab uji COD air limbah mengevaluasi $U$ relatif 8% mencakup preparasi dan titrasi. Latihan: Bandingkan sumber $u$ dominan pada kedua lab tersebut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi lingkup akreditasi ISO/IEC 17025; prosedur kalibrasi mekanik tidak dibahas rinci. Sumber: ILAC-G17:01/2021; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 10 (top-down) dan Bab 14 (persyaratan ISO 17025).</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan ketelitian alat (resolusi) dengan CMC atau ketidakpastian hasil uji matriks nyata.</p>
</details>
<details>
<summary><h3>E. Alur empat langkah QUAM Eurachem/CITAC untuk kimia analitik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkenalkan kerangka kerja baku evaluasi ketidakpastian pengukuran kimia secara sistematis.</p>
<h4>Poin bahasan</h4><p>Empat tahap: (1) spesifikasi besaran ukur, (2) identifikasi sumber ketidakpastian, (3) kuantifikasi komponen, dan (4) penggabungan serta perluasan.</p>
<h4>Definisi &amp; notasi</h4><p>Besaran ukur (measurand): $Y = f(X_1, X_2, \dots, X_N)$ dengan $u_c(y)$ sebagai ketidakpastian baku gabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis persamaan model pengukuran; Langkah 2: buat diagram sebab-akibat (tulang ikan); Langkah 3: hitung $u(x_i)$ Tipe A/B; Langkah 4: hitung $u_c$ dan $U = k \cdot u_c$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kadar NaOH hasil titrasi: $c_{\text{NaOH}} = \frac{m_{\text{KHP}} \cdot P}{M_{\text{KHP}} \cdot V_{\text{NaOH}}}$. Latihan: Tulis keempat langkah QUAM untuk penentuan kadar air gravimetri.</p>
<h4>Batas Cakupan</h4><p>Ringkasan kerangka kerja; rincian tiap langkah diuraikan di Bab 2 hingga Bab 9. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Peta jalan bagi Bab 2 (spesifikasi), Bab 3 (sumber), Bab 5–6 (Tipe A/B), dan Bab 7–8 (gabungan & diperluas).</p>
<h4>Kesalahan umum</h4><p>Langsung memasukkan angka ke spreadsheet tanpa terlebih dahulu merumuskan persamaan model pengukuran.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Spesifikasi Besaran Ukur (Measurand) dan Pemodelan Pengukuran</h2></summary>
<p><em>Konteks bab:</em> Tahap paling menentukan dalam anggaran ketidakpastian adalah merumuskan secara tepat apa yang diukur dan hubungan matematisnya dengan seluruh besaran masukan.</p>
<p><strong>Catatan:</strong> Pastikan setiap simbol dalam persamaan model memiliki satuan eksplisit dan faktor konversi agar analisis sensitivitas di bab berikutnya konsisten.</p>
<details>
<summary><h3>A. Menulis definisi besaran ukur yang tidak ambigu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membekali analis kemampuan membedakan definisi besaran ukur total, terlarut, dapat diekstrak, dan berbasis massa kering.</p>
<h4>Poin bahasan</h4><p>Pengaruh metode preparasi terhadap definisi besaran ukur (empirical vs rational measurand); pelaporan basis basah vs basis kering.</p>
<h4>Definisi &amp; notasi</h4><p>Measurand empiris: nilai besaran bergantung pada protokol ekstraksi/pengukuran yang ditetapkan (mis. kadar abu, COD, logam terekstrak asam).</p>
<h4>Rumus &amp; prosedur</h4><p>Sebutkan analit, matriks, basis pelaporan (mg/kg berat kering atau mg/L), kondisi suhu/pH, dan standar acuan metode dalam kalimat definisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: "Konsentrasi massa timbal (Pb) total dalam air minum yang didestruksi asam nitrat sesuai SNI 6989.84:2019, dinyatakan dalam mg/L." Latihan: Perbaiki definisi ambigu "kadar logam dalam tanah".</p>
<h4>Batas Cakupan</h4><p>Terbatas pada perumusan spesifikasi analitik kimia. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Memengaruhi apakah bias ekstraksi harus masuk ke persamaan model pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mendefinisikan besaran ukur hanya sebagai "kadar zat X" tanpa menyatakan matriks dan basis satuan.</p>
</details>
<details>
<summary><h3>B. Menyusun persamaan model pengukuran $Y = f(X_1, \dots, X_N)$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan alur kerja laboratorium menjadi persamaan matematis eksplisit yang siap diturunkan.</p>
<h4>Poin bahasan</h4><p>Bentuk perkalian/pembagian murni vs bentuk penjumlahan/campuran; memasukkan faktor koreksi bernilai nominal 1 (mis. faktor recovery, bias, atau penguapan).</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi model: $y = f(x_1, x_2, \dots, x_N)$, dengan variabel koreksi $f_{\text{rec}} = 1{,}00$ atau $\Delta_{\text{bias}} = 0$ jika tidak dikoreksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari rumus perhitungan konsentrasi dasar, lalu kalikan dengan faktor pemulihan/kehilangan atau tambahkan suku blanko agar sumber tak tertulis tetap ikut terhitung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penentuan kadar protein/nitrogen atau titrasi: $c = \frac{1000 \cdot m \cdot P}{M \cdot V} \cdot f_{\text{prep}}$. Latihan: Susun persamaan model untuk pengenceran bertingkat 2 tahap pada analisis spektrofotometri.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada model deterministik satu keluaran ($Y$ skalar). Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Persiapan langsung untuk penurunan koefisien sensitivitas pada Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan faktor bernilai nominal 1 sehingga ketidakpastian preparasi atau kemurnian terabaikan.</p>
</details>
<details>
<summary><h3>C. Faktor konversi satuan dan konstanta fisik dalam model</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari kesalahan fatal akibat ketidakcocokan satuan dan penentuan apakah konstanta perlu diberi ketidakpastian.</p>
<h4>Poin bahasan</h4><p>Konversi massa-ke-volume, g ke mg, L ke mL; massa molar dari tabel IUPAC (ketidakpastian kecil vs signifikan pada presisi tinggi).</p>
<h4>Definisi &amp; notasi</h4><p>Konstanta eksak (mis. $1000$ mL/L) memiliki $u = 0$; massa atom/molar IUPAC memiliki $u$ kecil yang dihitung dari rentang distribusi persegi panjang jika relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan analisis dimensional pada setiap suku persamaan. Untuk massa molar $M_{\text{KHP}} = 204{,}2212$ g/mol, gabungkan kontribusi $u(M)$ bila menargetkan presisi titrasi primer.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada massa molar NaOH (39,9971 g/mol), kontribusi $u(M)/M$ hanya sekitar $0{,}001\%$ sehingga umumnya diabaikan pada titrasi rutin ($u_r \approx 0{,}2\%$). Latihan: Verifikasi konsistensi satuan pada rumus $C = (A - a)/(b) \cdot (V/m)$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi kimia analitik rutin; metrologi nuklir/isotop presisi ultra-tinggi tidak dicakup. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan kesetaraan dimensi pada Bab 7.B.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan mg/L dengan µg/mL atau g dengan mg di dalam satu anggaran ketidakpastian.</p>
</details>
<details>
<summary><h3>D. Menangani suku blanko dan koreksi pemulihan di dalam model</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan ketidakpastian blanko metode dan spike recovery masuk dengan tepat tanpa penghitungan ganda.</p>
<h4>Poin bahasan</h4><p>Koreksi sinyal/konsentrasi blanko ($C_{\text{sampel}} - C_{\text{blanko}}$); kapan koreksi recovery dilakukan vs dibiarkan tergabung sebagai komponen ketidakpastian.</p>
<h4>Definisi &amp; notasi</h4><p>Konsentrasi terkoreksi blanko: $C_{\text{net}} = C_{\text{ukur}} - C_{\text{blk}}$; ketidakpastian gabungan $u(C_{\text{net}}) = \sqrt{u^2(C_{\text{ukur}}) + u^2(C_{\text{blk}})}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika hasil dikoreksi dengan $R$, masukkan $1/R$ sebagai faktor dalam model. Jika tidak dikoreksi, masukkan komponen ketidakpastian bias/recovery berdasarkan bukti uji signifikansi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $C_{\text{ukur}} = 5{,}2$ µg/L ($u = 0{,}3$), $C_{\text{blk}} = 0{,}2$ µg/L ($u = 0{,}1$), maka $C_{\text{net}} = 5{,}0$ µg/L dengan $u = \sqrt{0{,}3^2 + 0{,}1^2} = 0{,}316$ µg/L. Latihan: Hitung $u(C_{\text{net}})$ bila $C_{\text{blk}}$ juga memiliki ketidakpastian sama besar.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar pemodelan; detail uji blanko dan recovery dibahas mendalam di Buku 27. Sumber: Eurachem/CITAC QUAM, 2012; Thompson dkk., 1999.</p>
<h4>Keterkaitan</h4><p>Menghindari tumpang tindih dengan Bab 11 (bias/recovery dalam anggaran MU).</p>
<h4>Kesalahan umum</h4><p>Mengurangi ketidakpastian blanko dari ketidakpastian sampel ($u_{\text{ukur}} - u_{\text{blk}}$) alih-alih menjumlahkan variansnya.</p>
</details>
<details>
<summary><h3>E. Menentukan ruang lingkup sampel dan asumsi homogenitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan model pengukuran mencerminkan apakah ketidakpastian berlaku untuk sampel laboratorium yang homogen atau lot lapangan.</p>
<h4>Poin bahasan</h4><p>Pembedaan hasil uji sampel kiriman pelanggan (test item) dari taksiran lot produksi/sungai; peran sub-sampling dalam definisi besaran ukur.</p>
<h4>Definisi &amp; notasi</h4><p>Sub-sampling: pengambilan porsi uji ($m_s$) dari sampel laboratorium yang sudah dihomogenkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan secara eksplisit dalam laporan apakah ketidakpastian mencakup pengambilan sampel primer lapangan atau hanya dimulai dari saat sampel diterima di laboratorium.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran kadar aflatoksin jagung memiliki ketidakpastian jauh lebih besar jika mencakup pengambilan sampel truk 10 ton dibanding hanya ekstrak lab homogen. Latihan: Tentukan batas tanggung jawab lab untuk sampel air yang dikirim pelanggan.</p>
<h4>Batas Cakupan</h4><p>Ketidakpastian pengambilan sampel primer dibahas terpisah pada Bab 12. Sumber: Eurachem/CITAC QUAM, 2012; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 12 (ketidakpastian sampling) dan klausul 7.3 ISO/IEC 17025.</p>
<h4>Kesalahan umum</h4><p>Menyatakan ketidakpastian hanya dari persiapan lab seolah-olah mewakili seluruh variasi lot heterogen.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Identifikasi Sumber Ketidakpastian dan Diagram Sebab-Akibat</h2></summary>
<p><em>Konteks bab:</em> Sebelum berhitung, analis harus memetakan seluruh sumber keraguan yang relevan dari penerimaan sampel hingga pelaporan, sekaligus mencegah penghitungan ganda.</p>
<p><strong>Catatan:</strong> Diagram tulang ikan (Ishikawa) bukan sekadar hiasan dokumen akreditasi, melainkan peta audit untuk memastikan tidak ada cabang utama yang terlewat atau dihitung dua kali.</p>
<details>
<summary><h3>A. Taksonomi sumber ketidakpastian dalam analisis kimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan sumber ketidakpastian berdasarkan tahapan alur kerja laboratorium kimia.</p>
<h4>Poin bahasan</h4><p>Pengambilan sampel, penyimpanan & stabilitas, penimbangan, peralatan gelas volumetrik, kemurnian reagen/standar, ekstraksi/destruksi, kurva kalibrasi, kondisi lingkungan, efek matriks, dan keterulangan operator.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen dominan: sumber yang menyumbang proporsi varians terbesar ($c_i^2 u^2(x_i)$) terhadap $u_c^2(y)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Telusuri metode secara kronologis dari langkah pertama SOP hingga angka akhir. Tandai setiap parameter yang muncul di persamaan model Bab 2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada penentuan Pb air dengan AAS nyala, sumber dominan biasanya kurva kalibrasi dan keterulangan, bukan resolusi neraca. Latihan: Daftar 6 sumber utama pada titrasi asam-basa.</p>
<h4>Batas Cakupan</h4><p>Menekankan laboratorium pengujian kimia; aspek desain pengambilan sampel lapangan diringkas di Bab 12. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Dasar penyusunan diagram sebab-akibat pada subbab 3.B.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua sumber harus diukur penuh meskipun kontribusinya di bawah 1% varians total.</p>
</details>
<details>
<summary><h3>B. Membangun diagram tulang ikan (Ishikawa) berbasis model</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan tulang utama diagram langsung ke variabel dalam persamaan model pengukuran.</p>
<h4>Poin bahasan</h4><p>Cabang utama sesuai variabel $X_i$; sub-cabang untuk efek suhu, kalibrasi, resolusi, dan keterulangan; penyederhanaan cabang duplikat.</p>
<h4>Definisi &amp; notasi</h4><p>Tulang utama: besaran masukan $X_i$ dalam $Y = f(X_1, \dots, X_N)$; sub-tulang: penyebab fisik ketidakpastian $u(X_i)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar panah utama menuju $Y$. Cabangkan masing-masing $X_i$. Kelompokkan faktor acak (mis. keterulangan penimbangan dan pembacaan) agar tidak terhitung ulang dalam presisi keseluruhan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada cabang volume labu ukur $V_{100}$, buat 3 sub-cabang: sertifikat/toleransi kalibrasi, suhu ruang ($\pm 3^\circ$C), dan keterulangan pengisian meniskus. Latihan: Buat struktur teks diagram tulang ikan untuk $C = m \cdot P / V$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keterlacakan diagram terhadap anggaran ketidakpastian. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi penting saat asesmen teknis KAN pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Membuat diagram tulang ikan generik (man, machine, method, material) yang tidak terhubung ke rumus pengukuran.</p>
</details>
<details>
<summary><h3>C. Mencegah penghitungan ganda (double counting) pada komponen presisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajarkan cara mengenali kapan variasi alat sudah terwakili dalam simpangan baku keterulangan ($s_r$).</p>
<h4>Poin bahasan</h4><p>Keterulangan penimbangan sudah mencakup sebagian efek aliran udara dan resolusi; reproduksibilitas dalam-lab sudah mencakup variasi pipet, suhu harian, dan operator.</p>
<h4>Definisi &amp; notasi</h4><p>Penggabungan ganda: memasukkan $u_{\text{repeat}}$ alat sekaligus $u_{\text{repeat}}$ metode untuk sumber acak yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan cakupan waktu dan faktor dari setiap data eksperimen. Jika $s_{Rw}$ sudah dihitung antar-hari dan antar-analis, jangan tambahkan lagi keterulangan pipet harian secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika keterulangan volume pipet sudah tercakup dalam studi presisi metode ($s_{Rw} = 2{,}5\%$), hanya komponen sistematis kalibrasi pipet (bias/sertifikat) dan suhu rata-rata yang perlu ditambahkan terpisah. Latihan: Identifikasi potensi double counting antara sertifikat neraca dan uji ulang 6 kali sampel.</p>
<h4>Batas Cakupan</h4><p>Aturan praktis pemisahan komponen bottom-up vs top-down. Sumber: ILAC-G17:01/2021; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Sangat penting ketika menggabungkan komponen di Bab 7 dan Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menambahkan seluruh komponen Tipe A dan B secara membabi buta sehingga $U$ membengkak tidak realistis.</p>
</details>
<details>
<summary><h3>D. Menyaring sumber yang tidak signifikan (prinsip 1/3 hingga 1/5)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu analis memfokuskan waktu pada sumber ketidakpastian yang benar-benar memengaruhi hasil akhir.</p>
<h4>Poin bahasan</h4><p>Dampak akar kuadrat jumlah kuadrat (RSS) terhadap komponen kecil; ambang praktis penyaringan sebelum dokumentasi justifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika $u_1 = 10$ dan $u_2 = 2$ (rasio 1/5), maka $\sqrt{10^2 + 2^2} = 10{,}20$ (peningkatan hanya 2%).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung perkiraan awal setiap komponen. Komponen di bawah $1/5$ dari komponen terbesar (atau menyumbang $<4\%$ varians) boleh diabaikan asalkan didokumentasikan alasannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u_{\text{kal}} = 0{,}050$ mg/L dan $u_{\text{neraca}} = 0{,}001$ mg/L, kontribusi neraca menaikkan $u_c$ kurang dari $0{,}02\%$. Latihan: Hitung persentase kenaikan $u_c$ saat menggabungkan $u_1 = 4{,}0$ dan $u_2 = 1{,}0$.</p>
<h4>Batas Cakupan</h4><p>Penyaringan tetap harus dijustifikasi secara tertulis sesuai ISO/IEC 17025 klausul 7.6. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori propagasi Bab 7 dengan efisiensi anggaran praktis di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menghapus komponen dari laporan tanpa mencatat alasan mengapa komponen tersebut dianggap kecil.</p>
</details>
<details>
<summary><h3>E. Efek lingkungan dan stabilitas sampel yang sering terlewat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyoroti sumber ketidakpastian non-matematis yang kerap muncul dalam asesmen laboratorium kimia.</p>
<h4>Poin bahasan</h4><p>Ekspansi termal pelarut organik (mis. asetonitril/etanol vs air), tekanan udara pada bouyancy, kelembapan sampel higroskopis, dan degradasi analit selama antrean autosampler.</p>
<h4>Definisi &amp; notasi</h4><p>Koefisien ekspansi volume air $\gamma_{\text{air}} \approx 2{,}1 \times 10^{-4}\ ^\circ\text{C}^{-1}$; etanol $\approx 1{,}1 \times 10^{-3}\ ^\circ\text{C}^{-1}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $u(V_{\text{temp}}) = \frac{V \cdot \gamma \cdot \Delta T}{\sqrt{3}}$ untuk distribusi persegi panjang dengan variasi suhu $\pm \Delta T$ dari suhu kalibrasi $20^\circ$C.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Labu ukur 100 mL berisi etanol pada suhu $20 \pm 3^\circ$C memberi $u(V_{\text{temp}}) = \frac{100 \times 1{,}1\times 10^{-3} \times 3}{\sqrt{3}} = 0{,}191$ mL ($0{,}19\%$). Latihan: Bandingkan nilainya bila pelarutnya air.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kondisi laboratorium uji standar (suhu sekitar 18–27°C). Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi input Tipe B utama pada contoh perhitungan di Bab 6 dan Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menggunakan koefisien ekspansi air untuk semua pelarut organik pada preparasi HPLC/GC.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Distribusi Probabilitas untuk Evaluasi Ketidakpastian</h2></summary>
<p><em>Konteks bab:</em> Mengubah spesifikasi teknis, sertifikat kalibrasi, dan batas toleransi menjadi ketidakpastian baku membutuhkan pemahaman tentang bentuk distribusi probabilitas yang mendasarinya.</p>
<p><strong>Catatan:</strong> Fokus pada empat distribusi yang paling sering dipakai di laboratorium kimia: normal, persegi panjang, segitiga, dan t-Student.</p>
<details>
<summary><h3>A. Distribusi normal (Gaussian) dan faktor pembagi sertifikat kalibrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi ketidakpastian diperluas pada sertifikat kalibrasi atau nilai CRM menjadi ketidakpastian baku ($u$).</p>
<h4>Poin bahasan</h4><p>Interpretasi tingkat kepercayaan 95%, 95,45%, dan 99%; pembagi $k = 2$, $k = 1{,}96$, $k = 2{,}58$, atau nilai $k$ tertulis pada sertifikat.</p>
<h4>Definisi &amp; notasi</h4><p>Ketidakpastian baku: $u = U_{\text{sert}} / k$. Bila sertifikat menyatakan 95% tanpa menyebut $k$, umumnya gunakan $k = 1{,}96$ (atau $k = 2$ untuk 95,45%).</p>
<h4>Rumus &amp; prosedur</h4><p>Baca klausa ketidakpastian di sertifikat secara teliti sebelum membagi. Gunakan nilai $k$ spesifik yang dicantumkan penerbit sertifikat jika tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sertifikat labu ukur 100 mL menyatakan $U = 0{,}04$ mL ($k = 2$). Maka $u = 0{,}04 / 2 = 0{,}02$ mL. Latihan: Hitung $u$ jika CRM mencantumkan $U = 0{,}48$ mg/kg pada 99% kepercayaan ($k = 2{,}58$).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk sertifikat berdistribusi simetris normal. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk evaluasi Tipe B pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Membagi batas toleransi pabrik (tanpa tingkat kepercayaan) dengan 2 alih-alih $\sqrt{3}$.</p>
</details>
<details>
<summary><h3>B. Distribusi persegi panjang (uniform) untuk batas toleransi dan resolusi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ketidakpastian baku bila hanya diketahui batas bawah dan atas ($\pm a$) tanpa informasi kepadatan peluang di tengah.</p>
<h4>Poin bahasan</h4><p>Toleransi peralatan gelas kelas A/B, variasi suhu ruang, kemurnian reagen (mis. $99{,}5\% \pm 0{,}5\%$), dan resolusi layar digital.</p>
<h4>Definisi &amp; notasi</h4><p>Jika nilai diyakini merata di $[x - a, x + a]$, maka $u = \frac{a}{\sqrt{3}}$. Untuk resolusi digital $d$, setengah lebar $a = d/2$ sehingga $u = \frac{d}{2\sqrt{3}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi setengah lebar interval $a = (x_{\max} - x_{\min})/2$, lalu bagi dengan $\sqrt{3} \approx 1{,}7321$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Labu ukur 100 mL kelas A bertoleransi $\pm 0{,}10$ mL memberi $u = 0{,}10 / \sqrt{3} = 0{,}0577$ mL. Resolusi neraca $0{,}1$ mg memberi $u = 0{,}1 / (2\sqrt{3}) = 0{,}0289$ mg. Latihan: Hitung $u$ untuk kemurnian NaCl minimal 99,5%.</p>
<h4>Batas Cakupan</h4><p>Model paling konservatif bila bentuk sebaran internal tidak diketahui. Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Digunakan berulang pada Bab 6.A, 6.B, dan studi kasus Bab 17.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi dua pada resolusi digital sehingga menghasilkan $d/\sqrt{3}$ alih-alih $d/(2\sqrt{3})$.</p>
</details>
<details>
<summary><h3>C. Distribusi segitiga untuk nilai yang lebih mungkin berada di tengah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan distribusi segitiga ($a/\sqrt{6}$) lebih realistis dibanding persegi panjang.</p>
<h4>Poin bahasan</h4><p>Peralatan gelas dengan kontrol mutu pabrik yang ketat (sebagian besar unit mendekati nilai nominal), serta beberapa batas suhu terkendali.</p>
<h4>Definisi &amp; notasi</h4><p>Jika nilai berada di $[x - a, x + a]$ dengan probabilitas memuncak di tengah, maka $u = \frac{a}{\sqrt{6}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan segitiga hanya jika ada alasan teknis kuat bahwa nilai di tengah lebih mungkin; jika ragu, kembali ke persegi panjang agar tidak meremehkan $u$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Toleransi labu ukur $\pm 0{,}10$ mL bila dimodelkan segitiga memberi $u = 0{,}10 / \sqrt{6} = 0{,}0408$ mL (sekitar 29% lebih kecil dari persegi panjang). Latihan: Bandingkan ketiga pembagi (2, $\sqrt{3}$, $\sqrt{6}$) untuk $a = 0{,}20$ mL.</p>
<h4>Batas Cakupan</h4><p>Hanya digunakan bila didukung pengetahuan proses/pemasok. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terkait dengan dokumentasi asumsi pada asesmen KAN (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembagi $\sqrt{6}$ semata-mata agar angka ketidakpastian terlihat lebih kecil.</p>
</details>
<details>
<summary><h3>D. Distribusi t-Student dan derajat kebebasan terbatas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa sampel ulangan kecil ($n < 10$) membutuhkan faktor cakupan $t$ yang lebih besar dari 2.</p>
<h4>Poin bahasan</h4><p>Hubungan derajat kebebasan $\nu = n - 1$ dengan lebar interval kepercayaan; pergeseran nilai $t_{0{,}95;\nu}$ menuju 1,96 saat $\nu$ membesar.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk $\nu = 3$: $t_{0{,}95} = 3{,}18$; $\nu = 5$: $2{,}57$; $\nu = 9$: $2{,}26$; $\nu = \infty$: $1{,}96$.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat satu komponen Tipe A dengan $n$ kecil mendominasi, tentukan derajat kebebasan efektif $\nu_{\text{eff}}$ (Bab 8) lalu ambil $k = t_{0{,}95;\nu_{\text{eff}}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika hanya dilakukan $n = 4$ ulangan ($\nu = 3$) dan mendominasi anggaran, penggunaan $k = 2$ hanya mencakup sekitar 86% kepercayaan, bukan 95%. Latihan: Cek dampak perubahan $k$ dari 2,00 menjadi 2,57 pada $u_c = 0{,}40$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar untuk ekspansi ketidakpastian; pembuktian distribusi t berada di buku statistika. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Diterapkan penuh pada rumus Welch-Satterthwaite di Bab 8.B.</p>
<h4>Kesalahan umum</h4><p>Selalu mengasumsikan $k = 2$ walaupun eksperimen hanya berisi 2–3 ulangan.</p>
</details>
<details>
<summary><h3>E. Distribusi asimetris dan batas satu sisi (mis. kemurnian dekat 100%)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani kasus batas atas fisik seperti kemurnian reagen $\ge 99{,}5\%$ yang tidak bisa melampaui 100%.</p>
<h4>Poin bahasan</h4><p>Perlakuan konservatif simetris vs koreksi nilai tengah pada rentang $[99{,}5\%, 100{,}0\%]$; pengenalan ketidakpastian relatif near-zero.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk batas $P \ge 99{,}5\%$: titik tengah $99{,}75\%$ dengan setengah lebar $a = 0{,}25\%$ → $u(P) = 0{,}25\%/\sqrt{3} = 0{,}144\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika tidak ingin mengubah nilai nominal 100%, gunakan setengah lebar $a = 0{,}5\%$ ($u = 0{,}5\%/\sqrt{3} = 0{,}289\%$) sebagai pendekatan aman.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kemurnian Na₂CO₃ $\ge 99{,}9\%$ dengan titik tengah 99,95% memberi $u = 0{,}05\%/\sqrt{3} = 0{,}029\%$. Latihan: Hitung $u(P)$ jika produsen hanya menulis "minimum 98,0%".</p>
<h4>Batas Cakupan</h4><p>Pendekatan asimetris lanjutan (lognormal/Monte Carlo) dibahas ringkas di Bab 9. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Melengkapi evaluasi Tipe B untuk sertifikat bahan kimia pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas atas 100% dan melaporkan interval kemurnian hingga 100,4%.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Evaluasi Ketidakpastian Tipe A (Analisis Statistik Pengulangan)</h2></summary>
<p><em>Konteks bab:</em> Evaluasi Tipe A mengkuantifikasi ketidakpastian melalui analisis statistik dari serangkaian pengamatan berulang dalam kondisi yang terdokumentasi jelas.</p>
<p><strong>Catatan:</strong> Bab ini berisi 6 subbab karena mencakup data replikat sederhana, galat baku rata-rata, ANOVA untuk komponen dalam-lab, serta regresi kalibrasi.</p>
<details>
<summary><h3>A. Simpangan baku sampel vs galat baku rata-rata ($s$ vs $s/\sqrt{n}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan dengan tegas kapan menggunakan $s$ dan kapan menggunakan $s/\sqrt{n}$ sebagai $u_A$.</p>
<h4>Poin bahasan</h4><p>Pelaporan satu pengukuran sampel vs rata-rata $n$ ulangan; kesalahan umum membagi $s_{Rw}$ dengan $\sqrt{n}$ secara keliru.</p>
<h4>Definisi &amp; notasi</h4><p>$s = \sqrt{\frac{\sum_{i=1}^n (x_i - \bar{x})^2}{n-1}}$; galat baku rata-rata: $u(\bar{x}) = s/\sqrt{n}$ dengan $\nu = n - 1$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan $s/\sqrt{n}$ hanya bila hasil akhir yang dilaporkan adalah rata-rata dari $n$ pengukuran independen tersebut. Jika hasil rutin diukur tunggal ($m=1$), gunakan $s$ (atau $s_{Rw}$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 6 pengukuran kadar Ca menghasilkan $\bar{x} = 45{,}0$ mg/L dan $s = 0{,}90$ mg/L. Jika sampel rutin diukur tunggal, $u = 0{,}90$ mg/L; jika dirata-rata dari 3 ulangan, $u = 0{,}90/\sqrt{3} = 0{,}52$ mg/L. Latihan: Tentukan $u_A$ untuk rata-rata 5 penimbangan berulang.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan pengamatan saling independen dan bebas pencilan. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Kunci utama untuk mencegah meremehkan ketidakpastian pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Membagi simpangan baku studi validasi ($n=10$) dengan $\sqrt{10}$ untuk hasil sampel tunggal.</p>
</details>
<details>
<summary><h3>B. Presisi keterulangan ($s_r$) dan presisi dalam-lab ($s_{Rw}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hirarki presisi dan bagaimana kondisi variasi (waktu, analis, lot reagen) memengaruhi nilai $u_A$.</p>
<h4>Poin bahasan</h4><p>Keterulangan kondisi sama ($s_r$) vs presisi antara / intermediate precision ($s_{Rw}$); penggunaan data QC jangka panjang ($n \ge 20$).</p>
<h4>Definisi &amp; notasi</h4><p>$s_r$: simpangan baku dalam satu batch; $s_{Rw}$: simpangan baku lintas hari, analis, dan kalibrasi ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Kumpulkan minimal 10–20 data kontrol mutu atau replikat independen pada berbagai hari. Nilai $s_{Rw}$ jauh lebih representatif untuk anggaran ketidakpastian rutin dibanding $s_r$ satu hari.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Uji dalam satu hari memberi $s_r = 0{,}8\%$, sedangkan 25 data QC selama 3 bulan memberi $s_{Rw} = 2{,}1\%$. Gunakan $2{,}1\%$ untuk estimasi realistis. Latihan: Jelaskan mengapa $s_r$ terlalu optimis untuk lab terakreditasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi komponen Tipe A dari data laboratorium sendiri. Sumber: ISO 21748:2017; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan pendekatan top-down di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan hanya 3 ulangan pada satu sore sebagai wakil seluruh variasi musiman laboratorium.</p>
</details>
<details>
<summary><h3>C. Pooling simpangan baku dari data duplikat rutin ($s_{\text{pool}}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan pasangan duplikat sampel rutin untuk memperoleh taksiran presisi yang kokoh dengan derajat kebebasan besar.</p>
<h4>Poin bahasan</h4><p>Rumus pooled dari $k$ pasangan duplikat; pemisahan relatif ($\text{RSD}$) bila simpangan baku meningkat sebanding konsentrasi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk $k$ pasang duplikat dengan selisih $d_i$: $s_r = \sqrt{\frac{\sum_{i=1}^k d_i^2}{2k}}$, derajat kebebasan $\nu = k$.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila rentang konsentrasi lebar (mis. 1–100 mg/L), hitung selisih relatif $d_{r,i} = |x_{i1} - x_{i2}| / \bar{x}_i$, lalu $s_{r,\text{rel}} = \sqrt{\frac{\sum d_{r,i}^2}{2k}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 4 pasangan duplikat memberi selisih $d = [0{,}4; 0{,}2; 0{,}6; 0{,}4]$ mg/L. $\sum d^2 = 0{,}16 + 0{,}04 + 0{,}36 + 0{,}16 = 0{,}72$; $s_r = \sqrt{0{,}72 / 8} = 0{,}30$ mg/L ($\nu = 4$). Latihan: Hitung $s_{r,\text{rel}}$ jika pasangan berada pada 10 dan 100 mg/L.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku jika presisi relatif (atau absolut) homogen di seluruh rentang kerja. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menyuplai data presisi nyata untuk pendekatan Nordtest pada Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan data dari dua rentang konsentrasi berbeda menggunakan selisih absolut mentah.</p>
</details>
<details>
<summary><h3>D. ANOVA satu arah untuk memisahkan variasi dalam-grup dan antar-grup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan varians total menjadi keterulangan murni ($s_r^2$) dan variasi antar-hari/analis ($s_{\text{antara}}^2$).</p>
<h4>Poin bahasan</h4><p>Konsep Mean Square Within ($MS_W$) dan Mean Square Between ($MS_B$); penanganan bila $MS_B < MS_W$.</p>
<h4>Definisi &amp; notasi</h4><p>$s_r^2 = MS_W$; $s_{\text{antara}}^2 = \max\left(0, \frac{MS_B - MS_W}{n}\right)$; $s_{Rw} = \sqrt{s_r^2 + s_{\text{antara}}^2}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun data seimbang ($p$ hari, $n$ ulangan/hari). Hitung $MS_B$ dan $MS_W$ dari fungsi ANOVA di spreadsheet, lalu terapkan rumus di atas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $n = 2$ ulangan/hari selama 6 hari memberi $MS_W = 0{,}04$ dan $MS_B = 0{,}14$. Maka $s_r = 0{,}20$, $s_{\text{antara}}^2 = (0{,}14 - 0{,}04)/2 = 0{,}05$, sehingga $s_{Rw} = \sqrt{0{,}04 + 0{,}05} = 0{,}30$. Latihan: Tentukan $s_{\text{antara}}^2$ bila $MS_B = 0{,}03$ dan $MS_W = 0{,}04$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekstraksi komponen varians untuk MU; uji hipotesis ANOVA umum berada di Bidang 05. Sumber: ISO 21748:2017.</p>
<h4>Keterkaitan</h4><p>Digunakan pada evaluasi ketidakpastian sampling (Bab 12) dan desain dalam-lab (Bab 10).</p>
<h4>Kesalahan umum</h4><p>Membiarkan $s_{\text{antara}}^2$ bernilai negatif saat $MS_B < MS_W$.</p>
</details>
<details>
<summary><h3>E. Ketidakpastian dari kurva kalibrasi linear ($u(x_0)$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kontribusi ketidakpastian konsentrasi yang dibaca dari kurva kalibrasi regresi linear kuadrat terkecil.</p>
<h4>Poin bahasan</h4><p>Rumus klasik $u(x_0)$ berdasarkan $s_{y/x}$, kemiringan $b_1$, jumlah titik kalibrasi $N$, ulangan sampel $p$, dan jarak dari pusat $\bar{x}$.</p>
<h4>Definisi &amp; notasi</h4><p>$u(x_0) = \frac{s_{y/x}}{b_1} \sqrt{\frac{1}{p} + \frac{1}{N} + \frac{(y_0 - \bar{y})^2}{b_1^2 \sum (x_i - \bar{x})^2}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan satuan $s_{y/x}$ sama dengan $y$ dan $b_1$ bersatuan $y/x$. Semakin dekat $y_0$ ke titik tengah $\bar{y}$, semakin kecil $u(x_0)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $s_{y/x} = 0{,}0040$ AU, $b_1 = 0{,}020$ AU/(mg/L), $N = 10$, $p = 2$, dan $y_0 = \bar{y}$. Maka $u(x_0) = (0{,}0040/0{,}020)\sqrt{1/2 + 1/10} = 0{,}20 \times 0{,}7746 = 0{,}155$ mg/L. Latihan: Hitung kenaikan $u(x_0)$ jika $p = 1$.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada kalibrasi linear tidak berbobot; validasi regresi penuh dan WLS dibahas di Buku 25. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Sering menjadi komponen terbesar dalam anggaran spektrofotometri/HPLC di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan suku jarak $(y_0 - \bar{y})^2$ ketika sampel berada jauh di ujung bawah rentang kalibrasi.</p>
</details>
<details>
<summary><h3>F. Penanganan data pencilan dan koreksi autokorelasi deret waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan evaluasi Tipe A tidak terdistorsi oleh galat kasar (blunder) atau tren drift instrumen.</p>
<h4>Poin bahasan</h4><p>Uji kewajaran teknis sebelum membuang data; pemeriksaan grafik deret waktu terhadap drift; pengaruh autokorelasi positif terhadap $s/\sqrt{n}$.</p>
<h4>Definisi &amp; notasi</h4><p>Galat kasar: penyimpangan akibat kesalahan operasional nyata (tumpahan, salah injeksi) yang wajib diinvestigasi sebelum dihapus.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan menghapus pencilan hanya karena menaikkan $s$. Cek catatan instrumen, kromatogram, dan log suhu terlebih dahulu. Bila terdapat drift linier, gunakan koreksi drift atau sertakan dalam presisi jangka panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 6 injeksi standar (100,1; 100,3; 99,8; 100,0; 100,2; 84,5), nilai 84,5 hanya boleh dibuang bila terkonfirmasi adanya gelembung udara pada vial. Latihan: Gambarkan dampak drift +0,5%/jam pada 10 pembacaan berurutan.</p>
<h4>Batas Cakupan</h4><p>Pengujian outlier parametrik umum tidak dibahas mendalam di sini. Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Berhubungan dengan jaminan mutu data harian sebelum masuk ke bagan kendali Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menghapus titik data secara statistik semata untuk memperkecil angka ketidakpastian laporan.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Evaluasi Ketidakpastian Tipe B (Sertifikat, Spesifikasi, dan Pengetahuan Teknis)</h2></summary>
<p><em>Konteks bab:</em> Evaluasi Tipe B memanfaatkan semua informasi yang tersedia di luar pengulangan statistik saat itu—sertifikat kalibrasi, spesifikasi alat, buku teks, dan batas hukum.</p>
<p><strong>Catatan:</strong> Tipe B bukan berarti "kurang ilmiah" dibanding Tipe A; kedua tipe diperlakukan sama persis sebagai simpangan baku ketika digabungkan.</p>
<details>
<summary><h3>A. Ketidakpastian penimbangan pada neraca analitik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun anggaran lengkap ketidakpastian massa untuk neraca analitik modern.</p>
<h4>Poin bahasan</h4><p>Komponen utama: kalibrasi/linearitas neraca (sertifikat), resolusi/pembacaan digital, keterulangan (bila belum di Tipe A), serta efek penimbangan selisih (tare).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk penimbangan selisih ($m = m_{\text{isi}} - m_{\text{tare}}$), komponen resolusi dan keterulangan dihitung dua kali (faktor $\sqrt{2}$).</p>
<h4>Rumus &amp; prosedur</h4><p>Gabungkan $u(m) = \sqrt{u_{\text{cal}}^2 + 2 u_{\text{res}}^2 + 2 u_{\text{rep}}^2}$ (sesuaikan bila hanya satu komponen yang tercakup di sertifikat).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Neraca dengan $U_{\text{cal}} = 0{,}20$ mg ($k=2$, $u=0{,}10$ mg) dan resolusi $d = 0{,}1$ mg ($u_{\text{res}} = 0{,}0289$ mg). Tanpa memasukkan $u_{\text{rep}}$: $u(m) = \sqrt{0{,}10^2 + 2(0{,}0289)^2} = 0{,}108$ mg. Latihan: Hitung $u_r(m)$ untuk penimbangan 100 mg vs 10 mg.</p>
<h4>Batas Cakupan</h4><p>Efek buoyancy udara dibahas ringkas sebagai catatan untuk kalibrasi presisi tinggi. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Contoh numerik langsung untuk studi kasus titrasi dan preparasi larutan di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan faktor $\sqrt{2}$ saat melakukan penimbangan dengan tare lalu lupa bahwa $u_r(m)$ melonjak tajam pada massa kecil.</p>
</details>
<details>
<summary><h3>B. Ketidakpastian peralatan gelas volumetrik (labu ukur, pipet, buret)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ketidakpastian volume gabungan dari toleransi/sertifikat, suhu, dan keterulangan pengisian.</p>
<h4>Poin bahasan</h4><p>Penggunaan toleransi pabrik kelas A (persegi panjang) vs sertifikat kalibrasi internal (normal); efek ekspansi termal cairan.</p>
<h4>Definisi &amp; notasi</h4><p>$u(V) = \sqrt{u_{\text{cal/tol}}^2 + u_{\text{temp}}^2 + u_{\text{rep}}^2}$ dengan $u_{\text{temp}} = \frac{V \cdot \gamma \cdot \Delta T}{\sqrt{3}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pipet transfer atau labu ukur berisi air ($\gamma = 2{,}1\times 10^{-4}\ ^\circ\text{C}^{-1}$), hitung ketiga komponen lalu gabungkan secara RSS.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Labu ukur 100 mL kelas A ($\pm 0{,}10$ mL → $u_{\text{tol}} = 0{,}0577$ mL), suhu $20 \pm 3^\circ$C ($u_{\text{temp}} = 0{,}0364$ mL), keterulangan pengisian $u_{\text{rep}} = 0{,}020$ mL. Maka $u(V) = \sqrt{0{,}0577^2 + 0{,}0364^2 + 0{,}020^2} = 0{,}0711$ mL. Latihan: Hitung ulang untuk labu ukur 10 mL.</p>
<h4>Batas Cakupan</h4><p>Mikropipet piston memiliki tambahan faktor viskositas dan sudut pipetting. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Dipakai langsung dalam model pengenceran bertingkat pada Bab 7 dan Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan komponen suhu ketika laboratorium bekerja di 25°C padahal alat gelas dikalibrasi pada 20°C.</p>
</details>
<details>
<summary><h3>C. Ketidakpastian kemurnian reagen dan bahan acuan bersertifikat (CRM)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak $u(P)$ dan $u(C_{\text{CRM}})$ secara tepat dari lembar Certificate of Analysis (CoA).</p>
<h4>Poin bahasan</h4><p>Pembedaan CoA produsen bahan kimia teknis vs sertifikat ISO 17034 untuk CRM; konversi persentase ke fraksi desimal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk CRM dengan $C = 1000 \pm 4$ mg/L ($k=2$): $u(C) = 2$ mg/L ($u_r = 0{,}2\%$). Untuk kemurnian $P = 99{,}5\% \pm 0{,}5\%$: $u(P) = 0{,}005/\sqrt{3} = 0{,}00289$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah sertifikat CRM sudah mencakup ketidakpastian homogenitas dan stabilitas. Bila belum atau penyimpanan melebihi kondisi baku, pertimbangkan komponen tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Larutan induk Pb 1000 mg/L ($U = 3$ mg/L, $k = 2$) diencerkan 100×. Ketidakpastian relatif dari standar induk tetap $1{,}5/1000 = 0{,}15\%$. Latihan: Bandingkan $u_r$ dari kemurnian 99,9% vs 98,0%.</p>
<h4>Batas Cakupan</h4><p>Prosedur sertifikasi internal CRM (ISO 17034) berada di luar cakupan buku. Sumber: Eurachem/CITAC QUAM, 2012; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Terkait dengan ketertelusuran metrologi pada Bab 1.C dan Bab 14.C.</p>
<h4>Kesalahan umum</h4><p>Menganggap larutan standar komersial bernilai pasti 1000,00 mg/L tanpa ketidakpastian.</p>
</details>
<details>
<summary><h3>D. Ketidakpastian pengenceran bertingkat dan persiapan larutan kerja</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung akumulasi ketidakpastian relatif pada pembuatan deret standar dari larutan induk.</p>
<h4>Poin bahasan</h4><p>Perbandingan pengenceran 1 tahap besar vs 2 tahap sedang; pilihan pipet bervolume kecil vs labu ukur besar.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk $C_{\text{kerja}} = C_{\text{induk}} \cdot \frac{V_{\text{pip1}}}{V_{\text{labu1}}} \cdot \frac{V_{\text{pip2}}}{V_{\text{labu2}}}$, varians relatif dijumlahkan: $u_r^2(C_{\text{kerja}}) = u_r^2(C_{\text{induk}}) + \sum u_r^2(V_i)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $u_r(V_i)$ untuk setiap pipet dan labu ukur secara terpisah sebelum menjumlahkan kuadratnya. Hindari mengasumsikan semua tahap memiliki ketidakpastian sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u_r(C_{\text{induk}}) = 0{,}15\%$, pipet 1 mL ($u_r = 0{,}40\%$), labu 100 mL ($u_r = 0{,}07\%$), maka $u_r(C) = \sqrt{0{,}15^2 + 0{,}40^2 + 0{,}07^2} = 0{,}433\%$. Latihan: Hitung dampaknya bila ditambah tahap pipet 2 mL ke labu 50 mL.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan ketidakpastian antar-tahap tidak berkorelasi. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi propagasi model multiplikatif pada Bab 7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan persen ketidakpastian relatif secara linear (0,15 + 0,40 + 0,07 = 0,62%) alih-alih RSS.</p>
</details>
<details>
<summary><h3>E. Memanfaatkan literatur, penilaian ahli, dan data batas regulasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi komponen Tipe B bila sertifikat atau data eksperimen langsung belum tersedia.</p>
<h4>Poin bahasan</h4><p>Sumber sahih Tipe B: buku pegangan fisik, metode standar (ISO/SNI/AOAC), pengalaman historis metode serupa, dan uji profisiensi.</p>
<h4>Definisi &amp; notasi</h4><p>Estimasi batas bawah-atas berdasarkan konsensus ahli dimodelkan dengan distribusi persegi panjang atau segitiga disertai rasional tertulis.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat sumber literatur atau dasar teknis penetapan rentang tersebut di rekaman anggaran MU. Lakukan verifikasi eksperimental segera jika komponen ini ternyata dominan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Data literatur menunjukkan kehilangan penguapan pelarut ekstraksi maksimal $\pm 2\%$, dimodelkan persegi panjang menjadi $u = 2\%/\sqrt{3} = 1{,}15\%$. Latihan: Tuliskan justifikasi Tipe B untuk stabilitas sampel air selama pengiriman 24 jam.</p>
<h4>Batas Cakupan</h4><p>Tidak boleh menggantikan data eksperimen nyata jika komponen tersebut dominan pada lingkup akreditasi. Sumber: JCGM 100:2008; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Terkait dengan persyaratan justifikasi teknis ISO/IEC 17025 pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Memilih angka tebakan tanpa mencatat sumber atau tanpa memvalidasi ulang saat komponen itu mendominasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Hukum Propagasi Ketidakpastian dan Ketidakpastian Baku Gabungan</h2></summary>
<p><em>Konteks bab:</em> Hukum propagasi ketidakpastian (Law of Propagation of Uncertainty / LPU) dalam GUM menggabungkan seluruh komponen Tipe A dan Tipe B menjadi satu ketidakpastian baku gabungan $u_c(y)$.</p>
<p><strong>Catatan:</strong> Gunakan metode diferensiasi numerik Kragten saat fungsi model terlalu rumit untuk diturunkan secara analitis.</p>
<details>
<summary><h3>A. Aturan sederhana untuk penjumlahan/pengurangan dan perkalian/pembagian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan rumus pintas LPU untuk dua struktur model pengukuran paling umum di kimia analitik.</p>
<h4>Poin bahasan</h4><p>Penjumlahan/pengurangan ($y = p + q - r$) menggunakan varians absolut; perkalian/pembagian ($y = p \cdot q / r$) menggunakan varians relatif.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk $y = p + q - r$: $u_c(y) = \sqrt{u^2(p) + u^2(q) + u^2(r)}$. Untuk $y = p \cdot q / r$: $\frac{u_c(y)}{|y|} = \sqrt{\left(\frac{u(p)}{p}\right)^2 + \left(\frac{u(q)}{q}\right)^2 + \left(\frac{u(r)}{r}\right)^2}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah seluruh operasi berbentuk linear aditif atau multiplikatif. Untuk model campuran (mis. pengurangan blanko lalu dibagi massa), hitung bertahap dari dalam ke luar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $c = m/V$ dengan $m = 100{,}0$ mg ($u = 0{,}2$ mg, $u_r = 0{,}2\%$) dan $V = 0{,}1000$ L ($u = 0{,}0001$ L, $u_r = 0{,}1\%$). Maka $u_r(c) = \sqrt{0{,}2^2 + 0{,}1^2} = 0{,}224\%$, sehingga $u_c(c) = 2{,}24$ mg/L pada $c = 1000$ mg/L. Latihan: Hitung $u_c$ untuk massa bersih $m = 1{,}250 - 0{,}250$ g jika masing-masing $u = 0{,}001$ g.</p>
<h4>Batas Cakupan</h4><p>Hanya valid bila variabel masukan tidak berkorelasi ($r_{ij} = 0$). Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju rumus umum turunan parsial pada Bab 7.B.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan ketidakpastian absolut pada rumus perkalian atau membagi ketidakpastian saat model berbentuk pembagian.</p>
</details>
<details>
<summary><h3>B. Koefisien sensitivitas ($c_i = \partial f / \partial x_i$) dan persamaan umum LPU</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung $u_c(y)$ untuk sembarang persamaan model analitik menggunakan turunan parsial.</p>
<h4>Poin bahasan</h4><p>Makna fisik koefisien sensitivitas; pemeriksaan dimensi $c_i \cdot u(x_i)$ harus sama dengan satuan $y$; persamaan lengkap untuk masukan tak berkorelasi.</p>
<h4>Definisi &amp; notasi</h4><p>$u_c(y) = \sqrt{\sum_{i=1}^N \left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)} = \sqrt{\sum_{i=1}^N c_i^2 u^2(x_i)}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan $f$ terhadap tiap $x_i$, substitusi nilai nominal semua parameter, kalikan $|c_i|$ dengan $u(x_i)$ untuk mendapatkan kontribusi dalam satuan $y$, lalu akar jumlah kuadrat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $C = (A - a)/b$ dengan $A = 0{,}500$, $a = 0{,}020$, $b = 0{,}040$ L/mg: $c_A = 1/b = 25$ mg/L, $c_a = -25$ mg/L, $c_b = -(A-a)/b^2 = -300$ (mg/L)/(L/mg). Latihan: Verifikasi satuan setiap suku $c_i \cdot u(x_i)$.</p>
<h4>Batas Cakupan</h4><p>Menggunakan pendekatan linearisasi deret Taylor orde pertama. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung untuk mengevaluasi tabel kontribusi pada Bab 7.D.</p>
<h4>Kesalahan umum</h4><p>Lupa tanda kuadrat atau salah menentukan satuan koefisien sensitivitas $c_b$.</p>
</details>
<details>
<summary><h3>C. Metode numerik Kragten dalam spreadsheet</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengimplementasikan LPU dengan praktis dan minim kesalahan turunan menggunakan metode beda hingga Kragten.</p>
<h4>Poin bahasan</h4><p>Struktur kolom matriks Kragten: nilai nominal di kolom dasar, penambahan $x_i + u(x_i)$ satu per satu di tiap kolom, selisih $y(x_i+u_i) - y_0$.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan Kragten: $c_i \cdot u(x_i) \approx f(x_1, \dots, x_i + u(x_i), \dots, x_N) - f(x_1, \dots, x_N)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Di Excel/Sheets: baris 1–N berisi nilai nominal; tambahkan $u(x_i)$ hanya pada sel diagonal kolom ke-$i$; hitung ulang rumus $y$ di setiap kolom; $u_c(y) = \sqrt{\sum (y_i - y_0)^2}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y_0 = 10{,}00$ mg/L dan mengubah $V$ dari $100{,}00$ menjadi $100{,}07$ mL menurunkan $y$ menjadi $9{,}993$ mg/L, maka kontribusi $c_V u(V) = -0{,}007$ mg/L. Latihan: Rancang tabel Kragten 3×3 untuk $c = m\cdot P/V$.</p>
<h4>Batas Cakupan</h4><p>Akurat selama fungsi model cukup linear dalam rentang $\pm u(x_i)$. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Metode standar yang paling disukai asesor KAN untuk audit rumus spreadsheet di Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menggeser dua variabel sekaligus dalam satu kolom sehingga kontribusi tercampur.</p>
</details>
<details>
<summary><h3>D. Menangani korelasi antar besaran masukan ($r(x_i, x_j)$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan suku kovarians ketika dua besaran masukan berbagi sumber variasi yang sama.</p>
<h4>Poin bahasan</h4><p>Sumber korelasi di kimia analitik: pembacaan berulang dari kurva kalibrasi yang sama, penimbangan dengan anak timbangan yang sama, atau suhu ruang bersama untuk dua labu ukur.</p>
<h4>Definisi &amp; notasi</h4><p>$u_c^2(y) = \sum_{i=1}^N c_i^2 u^2(x_i) + 2 \sum_{i=1}^{N-1} \sum_{j=i+1}^N c_i c_j u(x_i) u(x_j) r(x_i, x_j)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda $c_i c_j r_{ij}$: korelasi positif pada rasio ($x_1/x_2$, di mana $c_1>0, c_2<0$) justru menurunkan ketidakpastian gabungan, sedangkan pada penjumlahan menaikkannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $y = x_1 + x_2$ dengan $u(x_1)=u(x_2)=2{,}0$ dan $r = +0{,}5$. Maka $u_c = \sqrt{4 + 4 + 2(1)(1)(2)(2)(0{,}5)} = \sqrt{12} = 3{,}464$ (bukan $2{,}828$). Latihan: Hitung $u_c$ bila $y = x_1 - x_2$ dengan korelasi sama.</p>
<h4>Batas Cakupan</h4><p>Evaluasi korelasi matriks multivariat besar dibahas sekilas di Bab 9. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Relevan untuk korelasi intersep dan kemiringan pada regresi kalibrasi (Bab 5.E).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan korelasi suhu bersama saat kedua volume saling membagi sehingga $u_c$ terlalu besar atau terlalu kecil.</p>
</details>
<details>
<summary><h3>E. Diagram Pareto kontribusi ketidakpastian (uncertainty budget)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun tabel anggaran ketidakpastian baku dan grafik batang indeks kontribusi untuk perbaikan metode.</p>
<h4>Poin bahasan</h4><p>Format tabel anggaran baku (simbol, nilai, satuan, distribusi, pembagi, $u$, $c_i$, $|c_i|u$, % kontribusi varians).</p>
<h4>Definisi &amp; notasi</h4><p>Indeks kontribusi varians: $\%_i = \frac{(c_i u(x_i))^2}{u_c^2(y)} \times 100\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan sumber dari persentase varians terbesar ke terkecil. Satu hingga tiga sumber teratas biasanya menjelaskan lebih dari 80%–90% ketidakpastian total.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $c_1 u_1 = 0{,}40$, $c_2 u_2 = 0{,}30$, dan $u_c = 0{,}50$, maka kontribusi varians adalah $0{,}16/0{,}25 = 64\%$ dan $0{,}09/0{,}25 = 36\%$ (bukan 57% dan 43%). Latihan: Interpretasikan Pareto bila $u_{\text{kal}}$ menyumbang 82% varians.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pelaporan transparan sesuai panduan laboratorium. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi template standar bagi studi kasus Bab 17 dan Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menghitung persentase kontribusi dari rasio linier $|c_i u_i| / \sum |c_i u_i|$ alih-alih rasio kuadrat varians.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Ketidakpastian Diperluas, Faktor Cakupan, dan Pelaporan Angka Penting</h2></summary>
<p><em>Konteks bab:</em> Setelah $u_c(y)$ diperoleh, tahap akhir mengubahnya menjadi interval ketidakpastian diperluas $U$ yang bermakna bagi pelanggan dan regulator.</p>
<p><strong>Catatan:</strong> Ikuti aturan ILAC-G17 dan JCGM 100:2008: cukup maksimal dua angka penting untuk $U$, dan selaraskan desimal hasil utama $y$.</p>
<details>
<summary><h3>A. Menghitung ketidakpastian diperluas ($U = k \cdot u_c$) pada tingkat 95%</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pemilihan faktor cakupan $k$ dan makna tingkat kepercayaan pada laporan hasil uji.</p>
<h4>Poin bahasan</h4><p>Kapan $k = 2$ (sekitar 95,45% untuk distribusi normal dengan $\nu_{\text{eff}}$ besar); $k = 1{,}96$ (95%); $k = 3$ (99,7%).</p>
<h4>Definisi &amp; notasi</h4><p>Ketidakpastian diperluas: $U = k \cdot u_c(y)$, membentuk interval $[y - U, y + U]$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan $k = 2$ bila $\nu_{\text{eff}} \ge 10$–$15$ dan distribusi mendekati normal. Nyatakan nilai $k$ dan perkiraan tingkat kepercayaan di sertifikat atau laporan uji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $u_c = 0{,}36$ mg/L dengan $k = 2$ memberi $U = 0{,}72$ mg/L. Dilaporkan $y \pm 0{,}72$ mg/L ($k = 2$, tingkat kepercayaan sekitar 95%). Latihan: Hitung $U$ bila diperlukan tingkat kepercayaan sekitar 99% ($k = 2{,}58$).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan distribusi keluaran mendekati simetris normal. Sumber: JCGM 100:2008; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Digunakan langsung untuk aturan keputusan pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Melaporkan $U$ tanpa menyebutkan nilai faktor cakupan $k$ yang dipakai.</p>
</details>
<details>
<summary><h3>B. Rumus Welch-Satterthwaite untuk derajat kebebasan efektif ($\nu_{\text{eff}}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan $\nu_{\text{eff}}$ saat komponen Tipe A berjumlah ulangan kecil bercampur dengan Tipe B.</p>
<h4>Poin bahasan</h4><p>Rumus $\nu_{\text{eff}}$; penentuan $\nu_i = \infty$ untuk Tipe B sempurna atau $\nu_i$ terbatas untuk Tipe B hasil taksiran; pengambilan $k = t_{0{,}95;\nu_{\text{eff}}}$.</p>
<h4>Definisi &amp; notasi</h4><p>$\nu_{\text{eff}} = \frac{u_c^4(y)}{\sum_{i=1}^N \frac{u_i^4(y)}{\nu_i}}$ dengan $u_i(y) = |c_i| u(x_i)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pembilang $u_c^4$ dan jumlahkan suku $u_i^4/\nu_i$ (suku dengan $\nu_i = \infty$ bernilai 0). Bulatkan ke bawah $\nu_{\text{eff}}$ ke bilangan bulat lalu cari $t_{0{,}95;\nu_{\text{eff}}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $u_1 = 3{,}0$ ($\nu_1 = 4$) dan $u_2 = 4{,}0$ ($\nu_2 = \infty$). $u_c = 5{,}0$, $u_c^4 = 625$. $\nu_{\text{eff}} = 625 / (81/4) = 30{,}9 \approx 30$, sehingga $t_{0{,}95;30} = 2{,}04$ (bukan 2,78!). Latihan: Ulangi jika $u_1 = 4{,}0$ dan $u_2 = 3{,}0$.</p>
<h4>Batas Cakupan</h4><p>Hanya diperlukan jika satu komponen berderajat kebebasan ($\nu$) kecil mendominasi anggaran. Sumber: JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 4.D (t-Student) dengan pelaporan resmi Bab 8.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan $\nu = n - 1$ dari eksperimen terkecil saja sehingga $k$ menjadi terlalu besar secara berlebihan.</p>
</details>
<details>
<summary><h3>C. Aturan pembulatan dan keselarasan angka penting antara $y$ dan $U$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan hasil akhir dan ketidakpastian secara profesional tanpa kelebihan digit semu.</p>
<h4>Poin bahasan</h4><p>Maksimal dua angka penting pada $U$ (sesuai ILAC-G17 & GUM); pembulatan ke atas konservatif untuk $U$; penyesuaian tempat desimal $y$ mengikuti $U$.</p>
<h4>Definisi &amp; notasi</h4><p>Contoh format baku: $y = 12{,}34 \pm 0{,}45$ mg/L (keduanya 2 desimal), bukan $12{,}3421 \pm 0{,}45328$ mg/L.</p>
<h4>Rumus &amp; prosedur</h4><p>Bulatkan $U$ lebih dulu menjadi 1 atau 2 angka penting (mis. $0{,}123$ → $0{,}12$ atau $0{,}13$), lalu bulatkan $y$ pada posisi desimal yang sama persis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Hasil hitung $y = 25{,}678$ mg/kg, $U = 1{,}43$ mg/kg. Dibulatkan menjadi $25{,}7 \pm 1{,}4$ mg/kg (2 angka penting pada $U$, 1 desimal selaras). Latihan: Rapikan pelaporan $0{,}04872 \pm 0{,}00349$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Pengecualian berlaku bila metode/regulasi tertentu mewajibkan jumlah desimal tetap. Sumber: ILAC-G17:01/2021; JCGM 100:2008.</p>
<h4>Keterkaitan</h4><p>Bagian wajib dari klausul 7.8 pelaporan hasil ISO/IEC 17025 (Bab 14.E).</p>
<h4>Kesalahan umum</h4><p>Mempertahankan 4–5 angka penting pada $U$ atau melaporkan desimal $y$ dan $U$ tidak sejajar.</p>
</details>
<details>
<summary><h3>D. Menyatakan ketidakpastian relatif (%U) dan rentang konsentrasi berlaku</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan ketidakpastian lebih baik dilaporkan sebagai persen relatif dibanding satuan absolut.</p>
<h4>Poin bahasan</h4><p>Sifat heteroskedastis kimia analitik (presisi relatif konstan di konsentrasi tinggi, absolut konstan di dekat LOQ); pelaporan berbasis pita konsentrasi.</p>
<h4>Definisi &amp; notasi</h4><p>Ketidakpastian diperluas relatif: $U_{\text{rel}} = \frac{U}{|y|} \times 100\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk metode dengan rentang lebar (mis. 0,1–100 mg/L), bagi menjadi minimal dua pita: dekat LOQ (absolut) dan rentang kerja menengah–tinggi (relatif).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kadar Fe pada $10$ mg/L memiliki $U = 0{,}6$ mg/L ($6\%$), sedangkan pada $0{,}05$ mg/L mendekati LOQ memiliki $U = 0{,}02$ mg/L ($40\%$). Latihan: Jelaskan mengapa angka $6\%$ tidak boleh diterapkan pada $0{,}05$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi praktis di laporan uji kimia. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Mendasari tabel ketidakpastian dekat nol pada Bab 9.D.</p>
<h4>Kesalahan umum</h4><p>Menerapkan satu angka %U tunggal yang diperoleh pada konsentrasi tinggi ke sampel di dekat batas kuantifikasi.</p>
</details>
<details>
<summary><h3>E. Format kalimat pelaporan ketidakpastian pada Sertifikat Hasil Uji (CoA)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun redaksi standar yang siap pakai pada laporan laboratorium terakreditasi KAN.</p>
<h4>Poin bahasan</h4><p>Elemen wajib: nilai $y$, satuan, nilai $U$, faktor cakupan $k$, tingkat kepercayaan (~95%), serta keterangan apakah sampling termasuk atau tidak.</p>
<h4>Definisi &amp; notasi</h4><p>Template kalimat: "Ketidakpastian diperluas yang dilaporkan dinyatakan sebagai ketidakpastian baku gabungan yang dikalikan faktor cakupan $k = 2$, memberikan tingkat kepercayaan sekitar 95%."</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan laporan juga memuat acuan metode uji dan tidak mengklaim ketidakpastian mencakup pengambilan sampel jika sampel diserahkan oleh pelanggan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: "Kadar Pb: $0{,}042 \pm 0{,}005$ mg/L ($k = 2$, ~95%, tidak mencakup ketidakpastian pengambilan sampel)." Latihan: Audit kalimat laporan yang hanya menulis "± 10% error".</p>
<h4>Batas Cakupan</h4><p>Menyesuaikan dengan praktik pelaporan SNI ISO/IEC 17025:2017. Sumber: ISO/IEC 17025:2017; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 14.E dan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menulis istilah "± margin error" alih-alih ketidakpastian diperluas beserta faktor cakupan $k$.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Metode Simulasi Monte Carlo dan Ketidakpastian Dekat Batas Nol</h2></summary>
<p><em>Konteks bab:</em> Hukum propagasi GUM memiliki keterbatasan saat fungsi model sangat non-linear, distribusi masukan asimetris, atau hasil mendekati nol/LOD.</p>
<p><strong>Catatan:</strong> Bab ini memperkenalkan propagasi distribusi Monte Carlo (JCGM 101:2008) secara konseptual dan terapan di spreadsheet/Python tanpa teori simulasi stokastik berat.</p>
<details>
<summary><h3>A. Kapan hukum propagasi GUM tidak lagi memadai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kondisi di mana pendekatan linearisasi orde pertama menghasilkan estimasi $u_c$ yang bias.</p>
<h4>Poin bahasan</h4><p>Fungsi model sangat non-linear (eksponensial, logaritma/pH, rasio dengan penyebut kecil); dominasi distribusi persegi panjang/asimetris; ketidakpastian relatif besar (> 20%).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk $\text{pH} = -\log_{10}[\text{H}^+]$, distribusi simetris pada $[\text{H}^+]$ menghasilkan distribusi tidak simetris pada pH saat $u_r([\text{H}^+])$ besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Monte Carlo sebagai uji validasi GUM ketika satu komponen non-normal mendominasi atau saat hasil sangat dekat dengan batas spesifikasi kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada rasio $R = A/B$ dengan $u_r(B) = 30\%$, pendekatan GUM gagal menangkap ekor panjang distribusi ke kanan. Latihan: Identifikasi dua rumus kimia analitik lain yang bersifat sangat non-linear.</p>
<h4>Batas Cakupan</h4><p>Ringkasan batas keabsahan JCGM 100:2008; teori numerik lanjut tidak dicakup. Sumber: JCGM 101:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Dasar pemilihan Monte Carlo pada subbab 9.B.</p>
<h4>Kesalahan umum</h4><p>Memaksakan rumus linear GUM pada nilai rasio saat penyebutnya mendekati nol.</p>
</details>
<details>
<summary><h3>B. Prinsip propagasi distribusi dengan simulasi Monte Carlo (JCGM 101)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alur kerja 4 langkah simulasi Monte Carlo untuk memperoleh distribusi keluaran $Y$.</p>
<h4>Poin bahasan</h4><p>Penetapan PDF tiap masukan $X_i$; pembangkitan $M$ sampel acak (umumnya $10^5$–$10^6$ iterasi); evaluasi $y_r = f(x_{1,r}, \dots, x_{N,r})$; ekstraksi rata-rata, $u(y)$, dan interval cakupan 95%.</p>
<h4>Definisi &amp; notasi</h4><p>Interval cakupan 95% simetris: kuantil ke-2,5% dan ke-97,5% dari distribusi hasil simulasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan simulasi di Python/R atau add-in spreadsheet. Bila $M = 10^5$, rata-rata hasil simulasi memberi taksiran $y$, simpangan bakunya memberi $u(y)$, dan kuantil memberi rentang 95% tanpa perlu $k$ atau $\nu_{\text{eff}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $C = 1000 \cdot m / V$ dengan $m \sim \mathcal{N}(100{,}0; 0{,}05)$ mg dan $V \sim \text{Uniform}(99{,}5; 100{,}5)$ mL menghasilkan $C = 1000$ mg/L dengan histogram keluaran agak datar di puncak dan $u(y) = 2{,}93$ mg/L (sesuai GUM: $u_r = \sqrt{0{,}05^2 + (0{,}5/\sqrt{3})^2} = 0{,}293\%$). Latihan: Sebutkan 3 keuntungan Monte Carlo dibanding metode turunan parsial.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan bilangan acak kriptografis atau teori konvergensi mendalam. Sumber: JCGM 101:2008.</p>
<h4>Keterkaitan</h4><p>Pelengkap metode Kragten pada Bab 7.C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan terlalu sedikit iterasi (mis. $M = 200$) lalu melaporkan interval 95% yang tidak stabil.</p>
</details>
<details>
<summary><h3>C. Validasi silang hasil GUM terhadap hasil Monte Carlo</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kriteria toleransi numerik JCGM 101 untuk memastikan metode GUM sudah cukup akurat.</p>
<h4>Poin bahasan</h4><p>Bandingkan $|y_{\text{GUM}} - y_{\text{MC}}|$ serta kedua ujung interval cakupan terhadap toleransi numerik $\delta$ berbasis 1 atau 2 angka penting dari $u_c$.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi numerik $\delta = \frac{1}{2} 10^l$, dengan $l$ adalah eksponen posisi desimal angka penting terakhir $u_c$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih batas bawah $d_{\text{low}}$ dan atas $d_{\text{high}}$ antara GUM dan MC. Jika keduanya $\le \delta$, maka pendekatan GUM tervalidasi sah pada tingkat angka penting tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u_c = 0{,}36$ (2 angka penting di posisi perseratus, $l = -2$), maka $\delta = 0{,}005$. Bila selisih interval GUM dan MC sebesar $0{,}003 \le 0{,}005$, GUM lulus validasi. Latihan: Tentukan $\delta$ untuk $u_c = 1{,}4$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Diterapkan pada kasus batas atau verifikasi spreadsheet akreditasi. Sumber: JCGM 101:2008.</p>
<h4>Keterkaitan</h4><p>Mendukung penjaminan mutu perangkat lunak/spreadsheet sesuai klausul 7.11 ISO 17025 (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Membandingkan hasil GUM dan MC dengan mata telanjang tanpa menetapkan ambang toleransi numerik.</p>
</details>
<details>
<summary><h3>D. Ketidakpastian pengukuran di dekat nol, LOD, dan LOQ</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani keanehan batas bawah negatif seperti $-0{,}02 \pm 0{,}05$ mg/L saat konsentrasi sangat rendah.</p>
<h4>Poin bahasan</h4><p>Pembedaan nilai konsentrasi fisik non-negatif dari taksiran sinyal analitik yang bisa negatif; model asimetris dan interval Bayesian/truncation di Eurachem QUAM 2012.</p>
<h4>Definisi &amp; notasi</h4><p>Saat $y \approx 0$ dan $u_c = s_0$, batas bawah interval $y - 2 u_c$ secara matematis menjadi negatif walaupun konsentrasi fisik $\ge 0$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk data pengamatan internal dan agregasi rata-rata, pertahankan nilai taksiran negatif agar tidak bias positif. Untuk laporan ke pelanggan di bawah LOQ, gunakan format "< LOQ" disertai nilai LOQ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran jejak Hg memberi hasil mentah $0{,}03 \pm 0{,}06$ µg/L dengan LOQ $= 0{,}20$ µg/L. Laporkan "< 0,20 µg/L (LOQ)" alih-alih menulis interval $[-0{,}03; 0{,}09]$ µg/L. Latihan: Jelaskan mengapa mengganti data di bawah LOD dengan angka 0 membiaskan rata-rata.</p>
<h4>Batas Cakupan</h4><p>Penurunan statistik LOD/LOQ lengkap dibahas di Buku 25 dan Buku 27. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terkait dengan Bab 8.D dan pengambilan keputusan ambang rendah di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Melaporkan konsentrasi negatif kepada pelanggan atau menetapkan ketidakpastian nol pada hasil "< LOQ".</p>
</details>
<details>
<summary><h3>E. Ringkasan perangkat lunak bantu untuk evaluasi ketidakpastian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenal opsi alat hitung praktis (spreadsheet tervalidasi, R `metRology`, Python `uncertainties`/`numpy`) beserta risiko auditnya.</p>
<h4>Poin bahasan</h4><p>Peran spreadsheet buatan sendiri vs perangkat lunak metrologi komersial; kebutuhan validasi rumus dan kontrol versi.</p>
<h4>Definisi &amp; notasi</h4><p>Validasi spreadsheet: verifikasi keluaran rumus dengan data uji referensi dari GUM/Eurachem sebelum dipakai rutin.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan template terkunci dengan sel input dan output terpisah jelas. Simpan bukti verifikasi (perbandingan manual/contoh Eurachem) sebagai rekaman teknis ISO/IEC 17025.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Memverifikasi sheet Kragten dengan contoh titrasi KHP/NaOH di Appendix A1 Eurachem QUAM 2012 dan memastikan hasil cocok hingga 3 angka penting. Latihan: Daftar 3 fitur perlindungan spreadsheet yang diminta asesor.</p>
<h4>Batas Cakupan</h4><p>Tidak mempromosikan merek perangkat lunak tertentu. Sumber: ISO/IEC 17025:2017; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menghubungkan komputasi praktis dengan klausul 7.11 pengendalian data pada Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menggunakan template Excel unduhan internet tanpa pernah memverifikasi rumus dan menguncinya.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pendekatan Top-Down: Validasi, Data QC, Nordtest, dan Uji Antar-Lab</h2></summary>
<p><em>Konteks bab:</em> Dalam analisis kimia rutin, pendekatan bottom-up GUM sering terlalu rumit atau gagal menangkap efek matriks nyata; pendekatan top-down memanfaatkan data kinerja metode secara keseluruhan.</p>
<p><strong>Catatan:</strong> Pendekatan Nordtest TR 537 dan ISO 21748 adalah metode yang paling banyak dipakai laboratorium lingkungan dan pangan terakreditasi KAN.</p>
<details>
<summary><h3>A. Perbandingan pendekatan bottom-up (GUM) vs top-down (empiris)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pendekatan estimasi ketidakpastian yang paling sesuai dengan jenis laboratorium dan ketersediaan data.</p>
<h4>Poin bahasan</h4><p>Kelebihan/kelemahan bottom-up (identifikasi komponen dominan, mahal jika matriks kompleks) vs top-down (memanfaatkan data QC & PT nyata, cepat dan realistis).</p>
<h4>Definisi &amp; notasi</h4><p>Bottom-up: menjumlahkan $u(x_i)$ per langkah; Top-down: menggabungkan $u(R_w)$ (presisi dalam-lab) dan $u(\text{bias})$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan bottom-up untuk kalibrasi alat, titrasi, dan metode gravimetri sederhana; gunakan top-down (Nordtest/ISO 21748) untuk metode kimia instrumen kompleks (AAS, ICP, GC/LC-MS).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analisis residu pestisida pada sayur dengan LC-MS/MS jauh lebih realistis dievaluasi dengan data QC + PT + spike recovery (top-down) daripada merakit 40 komponen gelas dan neraca. Latihan: Tentukan pendekatan terbaik untuk uji BOD air limbah.</p>
<h4>Batas Cakupan</h4><p>Keduanya diakui setara oleh ILAC-G17 dan KAN. Sumber: ILAC-G17:01/2021; ISO 21748:2017.</p>
<h4>Keterkaitan</h4><p>Mendasari pemilihan strategi di studi kasus Bab 17 dan Bab 18.</p>
<h4>Kesalahan umum</h4><p>Memaksa menyusun model bottom-up yang tidak mencakup efek matriks sehingga $U$ jauh di bawah realitas.</p>
</details>
<details>
<summary><h3>B. Pendekatan Nordtest: menggabungkan $u(R_w)$ dan $u(\text{bias})$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan rumus praktis Nordtest yang menyatukan data kontrol mutu internal (IQC) dan bias jangka panjang.</p>
<h4>Poin bahasan</h4><p>Dua blok utama: presisi dalam-lab $u(R_w)$ (dari bagan kendali QC atau duplikat) dan ketidakpastian bias $u(\text{bias}) = \sqrt{RMS_{\text{bias}}^2 + u(C_{\text{ref}})^2}$.</p>
<h4>Definisi &amp; notasi</h4><p>$u_c = \sqrt{u(R_w)^2 + u(\text{bias})^2}$, dengan $RMS_{\text{bias}} = \sqrt{\frac{\sum (\text{bias}_i)^2}{n}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Kumpulkan minimal 10–20 data QC jangka panjang untuk $u(R_w)$. Hitung $RMS_{\text{bias}}$ dari minimal 5–6 hasil CRM atau uji profisiensi (PT) pada matriks sejenis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $u(R_w) = 3{,}0\%$, $RMS_{\text{bias}} = 2{,}5\%$, $u(C_{\text{ref}}) = 1{,}0\%$. Maka $u(\text{bias}) = \sqrt{2{,}5^2 + 1{,}0^2} = 2{,}69\%$, dan $u_c = \sqrt{3{,}0^2 + 2{,}69^2} = 4{,}03\%$, sehingga $U = 8{,}1\%$ ($k=2$). Latihan: Hitung $U$ bila $u(R_w) = 4{,}0\%$, $RMS_{\text{bias}} = 1{,}5\%$, $u(C_{\text{ref}}) = 0{,}5\%$.</p>
<h4>Batas Cakupan</h4><p>Memerlukan data QC/CRM/PT yang benar-benar mewakili matriks dan konsentrasi sampel rutin. Sumber: ILAC-G17:01/2021; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Diterapkan penuh pada studi kasus air/pangan di Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menggunakan $s_r$ satu hari sebagai pengganti $u(R_w)$ atau memasukkan bias bernilai 0 tanpa bukti CRM/PT.</p>
</details>
<details>
<summary><h3>C. Menggunakan data validasi metode dan uji reproduksibilitas (ISO 21748)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan simpangan baku reproduksibilitas ($s_R$) dari uji kolaboratif metode standar (ISO/AOAC/SNI).</p>
<h4>Poin bahasan</h4><p>Syarat ISO 21748: lab harus membuktikan kinerja $s_r$ dan biasnya konsisten dengan pernyataan presisi metode standar.</p>
<h4>Definisi &amp; notasi</h4><p>Jika $s_r$ dan bias lab memenuhi kriteria metode standar, maka $u_c(y) \approx s_R$ (ditambah komponen spesifik matriks bila belum tercakup).</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi metode ($s_{r,\text{lab}} \le s_{r,\text{metode}}$ dan bias terkendali). Jika terpenuhi, gunakan $s_R$ publikasi sebagai dasar awal $u_c$, lalu perbarui seiring terkumpulnya data QC internal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Metode standar SNI menyatakan $RSD_R = 5{,}0\%$ pada rentang 1–10 mg/L. Setelah lab membuktikan $RSD_r = 2{,}1\%$ (di bawah batas metode) dan bias tidak signifikan, estimasi awal $U = 2 \times 5{,}0\% = 10\%$. Latihan: Apa yang harus dilakukan jika $s_{r,\text{lab}}$ lebih besar dari $s_{r,\text{metode}}$?</p>
<h4>Batas Cakupan</h4><p>Terfokus pada metode standar yang memiliki data kolaboratif terpublikasi. Sumber: ISO 21748:2017.</p>
<h4>Keterkaitan</h4><p>Terkait dengan verifikasi metode klausul 7.2.1.5 ISO/IEC 17025 (Bab 14).</p>
<h4>Kesalahan umum</h4><p>Langsung menyalin $s_R$ dari dokumen SNI/AOAC tanpa membuktikan kompetensi laboratorium sendiri.</p>
</details>
<details>
<summary><h3>D. Memanfaatkan data uji profisiensi (PT) dalam evaluasi ketidakpastian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak nilai $s_R$ dan $u(\text{bias})$ dari laporan penyelenggara uji profisiensi (ISO/IEC 17043).</p>
<h4>Poin bahasan</h4><p>Penggunaan simpangan baku antar-lab ($s_R$) PT dan selisih hasil lab terhadap nilai yang ditetapkan ($x_{pt}$); syarat jumlah peserta memadai ($p \ge 12$).</p>
<h4>Definisi &amp; notasi</h4><p>$u(x_{pt}) = 1{,}25 \cdot \frac{\sigma_{pt}}{\sqrt{p}}$ (bila nilai ditetapkan dari konsensus peserta); $u_c$ dapat dibandingkan dengan $\sigma_{pt}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan riwayat minimal 4–6 putaran PT untuk menghitung $RMS_{\text{bias}}$ jangka panjang. Jangan gunakan satu hasil PT tunggal sebagai satu-satunya dasar ketidakpastian metode.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari 5 putaran PT dengan bias relatif $+2{,}0\%$, $-3{,}5\%$, $+1{,}5\%$, $-2{,}0\%$, $+1{,}0\%$: $RMS_{\text{bias}} = \sqrt{(4 + 12{,}25 + 2{,}25 + 4 + 1)/5} = \sqrt{4{,}7} = 2{,}17\%$. Latihan: Cek dampak bila satu putaran PT berstatus outlier ($z$-score > 3).</p>
<h4>Batas Cakupan</h4><p>Prosedur evaluasi skor-$z$ dan $E_n$ PT dibahas sekilas di Bab 13. Sumber: Eurachem/CITAC QUAM, 2012; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan pemantauan keabsahan hasil (klausul 7.7) pada Bab 14.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu putaran PT yang kebetulan memberi bias 0,1% untuk menyimpulkan $u(\text{bias}) = 0{,}1\%$.</p>
</details>
<details>
<summary><h3>E. Keterkaitan dengan ketidakpastian target ($U_{\text{target}}$ / fitness for purpose)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah ketidakpastian metode saat ini sudah cukup baik untuk tujuan regulasi atau pelanggan.</p>
<h4>Poin bahasan</h4><p>Konsep target measurement uncertainty (TMU); perbandingan $U_{\text{metode}}$ terhadap lebar batas spesifikasi atau persyaratan regulasi (mis. 1/5 atau 1/3 dari toleransi).</p>
<h4>Definisi &amp; notasi</h4><p>Jika spesifikasi memberi toleransi $T = U_{\text{SL}} - L_{\text{SL}}$, praktik umum menuntut $U \le T/6$ hingga $T/3$ (atau nilai maksimum eksplisit dari regulasi).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan $U$ terukur terhadap $U_{\text{target}}$ sebelum membuang waktu menurunkan ketidakpastian secara berlebihan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Regulasi mensyaratkan $U_{\text{target}} \le 15\%$ untuk analisis pestisida, sedangkan metode lab mencapai $U = 11\%$. Metode sudah fit for purpose. Latihan: Tentukan tindakan bila $U = 22\%$ saat $U_{\text{target}} = 15\%$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi kesesuaian tujuan laboratorium. Sumber: ILAC-G17:01/2021; Eurachem/CITAC MUC, 2021.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 15 (aturan keputusan dan pita pengaman).</p>
<h4>Kesalahan umum</h4><p>Mengejar ketidakpastian super kecil dengan biaya tinggi padahal $U_{\text{target}}$ sudah jauh terlampaui.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Bias, Recovery, dan Matriks dalam Anggaran Ketidakpastian</h2></summary>
<p><em>Konteks bab:</em> Pertanyaan tersulit dalam asesmen kimia analitik adalah bagaimana memperlakukan bias yang tidak dikoreksi dan ketidakpastian perolehan kembali (*spike recovery*) di dalam anggaran ketidakpastian.</p>
<p><strong>Catatan:</strong> Detail eksperimen blanko dan spike recovery berada di Buku 27; bab ini berfokus pada cara mengintegrasikan hasilnya ke dalam $u_c(y)$.</p>
<details>
<summary><h3>A. Uji signifikansi bias terhadap 100% (rasio $t$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan secara objektif apakah rata-rata recovery ($\bar{R}$) berbeda signifikan secara statistik dari 100%.</p>
<h4>Poin bahasan</h4><p>Pembedaan signifikansi statistik dari signifikansi praktis; peran ketidakpastian CRM atau spike pada penyebut uji-$t$.</p>
<h4>Definisi &amp; notasi</h4><p>$t = \frac{|\bar{R} - 1{,}00|}{u(\bar{R})}$, dengan $u(\bar{R}) = \sqrt{\left(\frac{s_R}{\sqrt{n}}\right)^2 + u^2(R_{\text{ref}})}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $t \le 2$ (atau $t_{\text{krit}}$), bias dianggap tidak signifikan; namun $u(\bar{R})$ tetap wajib masuk ke anggaran ketidakpastian agar tidak meremehkan keraguan!</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $\bar{R} = 0{,}94$ (94%), $u(\bar{R}) = 0{,}04$. Maka $t = 0{,}06/0{,}04 = 1{,}5 < 2{,}0$ (tidak signifikan). Latihan: Tentukan nilai $t$ bila $u(\bar{R}) = 0{,}02$.</p>
<h4>Batas Cakupan</h4><p>Detail desain uji recovery dan residu incurred dibahas di Buku 27. Sumber: Thompson dkk., 1999; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Dasar keputusan koreksi bias pada subbab 11.B.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan $u(\text{bias}) = 0$ hanya karena uji-$t$ menunjukkan bias tidak signifikan.</p>
</details>
<details>
<summary><h3>B. Ketidakpastian ketika hasil dikoreksi dengan recovery</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung propagasi ketidakpastian saat laboratorium secara resmi membagi hasil dengan rata-rata recovery ($C_{\text{kor}} = C_{\text{ukur}} / \bar{R}$).</p>
<h4>Poin bahasan</h4><p>Penerapan hukum propagasi pada pembagian $1/\bar{R}$; pengaruh ketidakpastian $\bar{R}$ terhadap pelebaran $U$.</p>
<h4>Definisi &amp; notasi</h4><p>$u_r(C_{\text{kor}}) = \sqrt{u_r^2(C_{\text{ukur}}) + \left(\frac{u(\bar{R})}{\bar{R}}\right)^2}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan $\bar{R}$ diperoleh dari data validasi atau CRM yang relevan dengan matriks sampel, bukan spike tunggal hari itu yang sangat bising.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $C_{\text{ukur}} = 85$ mg/kg ($u_r = 3\%$), dikoreksi dengan $\bar{R} = 0{,}85$ ($u = 0{,}03$, $u_r = 3{,}53\%$). Maka $C_{\text{kor}} = 100$ mg/kg dengan $u_r = \sqrt{3^2 + 3{,}53^2} = 4{,}63\%$ ($U = 9{,}3$ mg/kg). Latihan: Hitung $u_r(C_{\text{kor}})$ bila $u(\bar{R}) = 0{,}015$.</p>
<h4>Batas Cakupan</h4><p>Sesuai panduan harmonisasi IUPAC untuk koreksi recovery. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kebijakan Buku 27 dengan anggaran MU Buku 28.</p>
<h4>Kesalahan umum</h4><p>Mengkoreksi hasil dengan $\bar{R}$ tetapi lupa menambahkan komponen $u(\bar{R})/\bar{R}$ ke dalam $u_c$.</p>
</details>
<details>
<summary><h3>C. Ketidakpastian ketika bias tidak dikoreksi (pendekatan konservatif)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperhitungkan bias signifikan yang tidak boleh dikoreksi akibat aturan metode standar atau kebijakan pelanggan.</p>
<h4>Poin bahasan</h4><p>Metode penggabungan bias ke dalam $u_c$: pendekatan kuadrat $u(\text{bias}) = \sqrt{u^2(\bar{R}) + (1 - \bar{R})^2}$ (atau RSS seperti Nordtest) vs penambahan linear $U = k\cdot u_c + |\text{bias}|$.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam pendekatan RSS: $u(\text{bias}) = \sqrt{\text{bias}^2 + u^2(\text{bias})}$ (tidak dikali 2 sebelumnya).</p>
<h4>Rumus &amp; prosedur</h4><p>Dokumentasikan secara eksplisit rumus yang dipilih di prosedur mutu dan sampaikan ke pelanggan bahwa bias tidak dikoreksi tetapi sudah terwakili dalam $U$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Bias relatif tidak dikoreksi $-6\%$ dengan $u(\bar{R}) = 2\%$, memberi $u(\text{bias}) = \sqrt{6^2 + 2^2} = 6{,}32\%$. Jika presisi $u(R_w) = 3\%$, maka $u_c = \sqrt{3^2 + 6{,}32^2} = 7{,}00\%$ ($U = 14{,}0\%$). Latihan: Bandingkan dengan pendekatan $U = 2\sqrt{3^2+2^2} + 6 = 13{,}2\%$.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada perlakuan numerik dalam anggaran MU. Sumber: ILAC-G17:01/2021; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Selaras dengan pendekatan Nordtest pada Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan bias signifikan 10% tanpa koreksi dan tanpa memasukkannya ke dalam $U$.</p>
</details>
<details>
<summary><h3>D. Ketidakpastian dari efek matriks antar-sampel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi variasi sinyal atau recovery akibat perbedaan komposisi matriks antar sampel uji sejenis.</p>
<h4>Poin bahasan</h4><p>Penggunaan simpangan baku recovery lintas minimal 5–6 variasi matriks (mis. berbagai merek makanan atau lokasi air sungai).</p>
<h4>Definisi &amp; notasi</h4><p>$u_{\text{matriks}} = s_{R,\text{lintas matriks}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika satu lingkup akreditasi mencakup kelompok matriks (mis. sayuran daun), uji spike pada minimal 3–5 jenis sampel representatif dan sertakan sebarannya dalam $u(R_w)$ atau $u_{\text{matriks}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Recovery pestisida pada bayam (92%), kangkung (101%), selada (88%), sawi (97%), kubis (104%) memberi $s = 6{,}5\%$. Ini menjadi komponen matriks yang wajib terwakili di $u_c$. Latihan: Kapan perlu memisahkan lingkup akreditasi menjadi dua anggaran MU berbeda?</p>
<h4>Batas Cakupan</h4><p>Protokol eksperimen Matuszewski ME/RE/PE dibahas di Buku 27. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Penting pada laboratorium pangan, lingkungan, dan farmasi terakreditasi.</p>
<h4>Kesalahan umum</h4><p>Menguji ketidakpastian hanya pada akuades murni lalu menerapkannya ke sampel air limbah industri.</p>
</details>
<details>
<summary><h3>E. Ketidakpastian blanko metode di dekat batas kuantifikasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan varians blanko metode ($s_{\text{blk}}$) ketika sinyal blanko tidak dapat diabaikan dibanding sinyal sampel.</p>
<h4>Poin bahasan</h4><p>Pengurangan konsentrasi blanko; batas relatif $\le 30\%$ RL; peningkatan $u_c$ secara tajam pada sampel berlevel rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Jika $C_{\text{net}} = C_{\text{sampel}} - C_{\text{blk}}$, maka $u(C_{\text{net}}) = \sqrt{u^2(C_{\text{sampel}}) + u^2(C_{\text{blk}})}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada sampel berkonsentrasi tinggi ($>20\times$ blanko), kontribusi $u(C_{\text{blk}})$ biasanya $<0{,}2\%$ dan dapat diabaikan. Pada sampel dekat LOQ, wajib dihitung eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $C_{\text{sampel}} = 1{,}0$ µg/L ($u = 0{,}15$), $C_{\text{blk}} = 0{,}15$ µg/L ($u = 0{,}10$). Maka $C_{\text{net}} = 0{,}85$ µg/L dengan $u = \sqrt{0{,}15^2 + 0{,}10^2} = 0{,}180$ µg/L ($21\%$). Latihan: Hitung pengaruhnya jika $C_{\text{sampel}} = 20$ µg/L.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi jenis blanko lengkap berada di Buku 27. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2.D dan Bab 9.D.</p>
<h4>Kesalahan umum</h4><p>Menganggap pengurangan blanko menghasilkan nilai bersih dengan ketidakpastian nol dari sisi blanko.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Ketidakpastian Pengambilan Sampel (Sampling) dan Preparasi Heterogen</h2></summary>
<p><em>Konteks bab:</em> Pada banyak kasus pangan, tanah, limbah padat, dan udara, variasi dari pengambilan sampel primer di lapangan jauh melampaui variasi analisis di laboratorium.</p>
<p><strong>Catatan:</strong> Bab ini berisi 6 subbab karena menjelaskan desain duplikat seimbang Eurachem/Nordtest untuk memisahkan varians sampling dari varians analisis.</p>
<details>
<summary><h3>A. Mengapa ketidakpastian sampling sering mendominasi hasil total</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan perbandingan magnitudo varians lapangan ($s_{\text{samp}}^2$) terhadap varians laboratorium ($s_{\text{anal}}^2$).</p>
<h4>Poin bahasan</h4><p>Heterogenitas spasial dan temporal pada lot biji-bijian, tanah tercemar, air sungai mengalir, dan emisi udara.</p>
<h4>Definisi &amp; notasi</h4><p>$u_{\text{total}} = \sqrt{u_{\text{samp}}^2 + u_{\text{anal}}^2}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur apakah proporsi $u_{\text{samp}}^2 / u_{\text{total}}^2$ melampaui 50%–90%. Jika ya, memperketat presisi instrumen lab tidak akan banyak memperbaiki mutu keputusan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u_{\text{samp}} = 12\%$ dan $u_{\text{anal}} = 4\%$, maka $u_{\text{total}} = \sqrt{144 + 16} = 12{,}65\%$. Menekan $u_{\text{anal}}$ dari 4% ke 1% hanya menurunkan $u_{\text{total}}$ menjadi $12{,}04\%$! Latihan: Hitung persentase varians sampling pada contoh tersebut.</p>
<h4>Batas Cakupan</h4><p>Menekankan estimasi empiris; teori desain survei geostatistik tidak dicakup. Sumber: Eurachem/CITAC QUAM, 2012; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan klausul 7.3 dan 7.6 ISO/IEC 17025.</p>
<h4>Kesalahan umum</h4><p>Menghabiskan anggaran besar untuk membeli instrumen presisi ultra-tinggi tanpa memperbaiki protokol sampling.</p>
</details>
<details>
<summary><h3>B. Desain eksperimen duplikat seimbang (Balanced Duplicate Method)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang percobaan lapangan sederhana untuk memisahkan $s_{\text{samp}}$ dan $s_{\text{anal}}$ secara simultan.</p>
<h4>Poin bahasan</h4><p>Pemilihan minimal 8 target pengambilan sampel (mis. batch, lokasi, atau titik); pengambilan 2 sampel duplikat independen (S1, S2) di tiap target; pembagian masing-masing menjadi 2 uji analisis (A1, A2).</p>
<h4>Definisi &amp; notasi</h4><p>Total pengukuran $= 8 \times 2 \times 2 = 32$ hasil analisis (4 hasil per target).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kedua sampel duplikat diambil secara terpisah mengikuti SOP sampling normal (termasuk variasi posisi dan waktu yang wajar) agar mewakili variabilitas nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 8 lokasi tanah tambang masing-masing diambil 2 titik duplikat berdekatan, lalu setiap sampel dibagi menjadi 2 porsi destruksi dan analisis AAS secara acak. Latihan: Gambarkan pohon cabang 1 target → 2 sampel → 2 analisis.</p>
<h4>Batas Cakupan</h4><p>Desain standar untuk estimasi empiris dalam satu organisasi. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Data keluarannya diolah menggunakan ANOVA bersarang pada Bab 12.C.</p>
<h4>Kesalahan umum</h4><p>Membagi satu sampel yang sudah dihomogenkan lalu menyebutnya sebagai duplikat sampling.</p>
</details>
<details>
<summary><h3>C. ANOVA bersarang (nested ANOVA) untuk ekstraksi $s_{\text{samp}}$ dan $s_{\text{anal}}$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung komponen varians sampling dan analisis dari desain duplikat seimbang.</p>
<h4>Poin bahasan</h4><p>Tiga tingkat variasi: antar-target ($MS_T$), antar-sampel dalam target ($MS_S$), dan antar-analisis dalam sampel ($MS_A$).</p>
<h4>Definisi &amp; notasi</h4><p>$s_{\text{anal}}^2 = MS_A$; $s_{\text{samp}}^2 = \max\left(0, \frac{MS_S - MS_A}{2}\right)$; $u_{\text{total}} = \sqrt{s_{\text{samp}}^2 + s_{\text{anal}}^2}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan ANOVA bersarang (atau rumus jumlah kuadrat) pada data 8 target × 2 sampel × 2 analisis. Pastikan nilai $MS_S$ dan $MS_A$ memakai satuan konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $MS_S = 18{,}0$ dan $MS_A = 2{,}0$. Maka $s_{\text{anal}} = \sqrt{2{,}0} = 1{,}41$, $s_{\text{samp}} = \sqrt{(18 - 2)/2} = \sqrt{8{,}0} = 2{,}83$, dan $u_{\text{total}} = \sqrt{8 + 2} = 3{,}16$. Latihan: Hitung persentase varians sampling dan analisis.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekstraksi komponen varians; uji F tidak wajib untuk anggaran MU. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Perluasan langsung dari ANOVA satu arah pada Bab 5.D.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi $(MS_S - MS_A)$ dengan 2 sehingga varians sampling membesar dua kali lipat.</p>
</details>
<details>
<summary><h3>D. Pendekatan disederhanakan (simplified duplicate) dengan 10 pasangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi biaya analisis bila anggaran tidak cukup untuk 32 uji penuh pada seluruh sampel.</p>
<h4>Poin bahasan</h4><p>Pengambilan 2 sampel duplikat di minimal 8–10 lokasi; hanya sebagian sampel yang diuji ulang analitis untuk estimasi $s_{\text{anal}}$ jika sudah diketahui dari QC.</p>
<h4>Definisi &amp; notasi</h4><p>$s_{\text{gab}} = \sqrt{\frac{\sum d_i^2}{2k}}$, sehingga $s_{\text{samp}} = \sqrt{\max(0, s_{\text{gab}}^2 - s_{\text{anal}}^2)}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan nilai $s_{\text{anal}}$ jangka panjang dari data QC laboratorium bila kondisi matriks sama. Pastikan $k \ge 8$ pasangan duplikat sampling.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 10 pasang sampel duplikat air sungai memberi $s_{\text{gab}} = 5{,}0\%$. Dari data QC diketahui $s_{\text{anal}} = 3{,}0\%$. Maka $s_{\text{samp}} = \sqrt{25 - 9} = 4{,}0\%$. Latihan: Cek hasil bila $s_{\text{gab}} = 3{,}2\%$ dan $s_{\text{anal}} = 3{,}0\%$.</p>
<h4>Batas Cakupan</h4><p>Pendekatan alternatif pragmatis untuk laboratorium lingkungan rutin. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terkait dengan pooling duplikat pada Bab 5.C.</p>
<h4>Kesalahan umum</h4><p>Melaporkan $s_{\text{gab}}$ sebagai $s_{\text{samp}}$ murni tanpa mengurangkan varians analisisnya.</p>
</details>
<details>
<summary><h3>E. Bias pengambilan sampel dan keterwakilan alat pengambil sampel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keterbatasan desain duplikat yang hanya menangkap presisi sampling, bukan bias sistematis.</p>
<h4>Poin bahasan</h4><p>Bias akibat adsorpsi dinding botol, kehilangan senyawa volatil (VOC), pengambilan air permukaan saja pada sungai bertingkat, atau ukuran bukaan sekop tanah.</p>
<h4>Definisi &amp; notasi</h4><p>Duplikat seimbang menangkap varians acak ($s_{\text{samp}}$), namun tidak mendeteksi jika kedua sampel diambil dengan alat atau metode yang sama-sama bias.</p>
<h4>Rumus &amp; prosedur</h4><p>Kendalikan bias sampling lewat kepatuhan SOP resmi (SNI pengambilan contoh), penggunaan bahan wadah yang tepat, pengawetan di lapangan, dan blanko lapangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pengambilan sampel air tanah untuk analisis BTEX memakai gayung terbuka menghilangkan 30% analit pada kedua sampel duplikat; $s_{\text{samp}}$ tampak kecil padahal biasnya besar. Latihan: Sebutkan 2 cara mengendalikan bias sampling partikel debu.</p>
<h4>Batas Cakupan</h4><p>Rincian desain blanko lapangan dibahas di Buku 27. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 12.B dan Bab 14 (klausul 7.3 pengambilan sampel).</p>
<h4>Kesalahan umum</h4><p>Menganggap angka $s_{\text{samp}}$ kecil sudah menjamin sampel representatif terhadap seluruh lot.</p>
</details>
<details>
<summary><h3>F. Pelaporan ketidakpastian sampling dalam lingkup ISO/IEC 17025</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan transparansi ruang lingkup ketidakpastian bagi laboratorium yang melaksanakan maupun tidak melaksanakan sampling.</p>
<h4>Poin bahasan</h4><p>Kewajiban klausul 7.6.2 (lab yang melakukan sampling wajib mengevaluasi kontribusi sampling) dan klausul 7.8.2 (disclaimer bila sampel dikirim pelanggan).</p>
<h4>Definisi &amp; notasi</h4><p>Pernyataan ruang lingkup: "Hasil hanya berlaku untuk sampel yang diuji" vs "ketidakpastian mencakup tahap pengambilan sampel sesuai SNI ...".</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan dengan tegas di Sertifikat Hasil Uji apakah nilai $\pm U$ mencakup tahap sampling atau hanya tahap preparasi dan pengujian laboratorium.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lab lingkungan terakreditasi untuk sampling & uji air limbah melaporkan $U_{\text{total}} = 14\%$ (mencakup sampling); lab penerima sampel kiriman melaporkan $U_{\text{lab}} = 6\%$ disertai catatan tidak mencakup sampling. Latihan: Tulis klausul penyangkalan yang tepat untuk sampel kiriman.</p>
<h4>Batas Cakupan</h4><p>Terkait langsung dengan regulasi akreditasi KAN di Indonesia. Sumber: ISO/IEC 17025:2017; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 12 dengan persyaratan penuh ISO 17025 di Bab 14.</p>
<h4>Kesalahan umum</h4><p>Mencantumkan "terakreditasi sampling" di logo laporan padahal anggaran MU sama sekali tidak mencakup komponen sampling.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Membandingkan Dua Hasil Pengukuran dan Evaluasi Skor En</h2></summary>
<p><em>Konteks bab:</em> Ketidakpastian pengukuran menjadi penentu objektif apakah dua hasil berbeda secara nyata—baik antar-metode, antar-analis, terhadap CRM, maupun pada uji profisiensi.</p>
<p><strong>Catatan:</strong> Gunakan skor $E_n$ atau uji selisih ternormalisasi sebelum menyimpulkan adanya kegagalan metode atau ketidaksesuaian antar-laboratorium.</p>
<details>
<summary><h3>A. Skor $E_n$ untuk uji profisiensi dan uji banding antar-laboratorium</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dan menginterpretasikan skor $E_n$ menggunakan ketidakpastian diperluas kedua pihak.</p>
<h4>Poin bahasan</h4><p>Rumus skor $E_n$; kriteria $|E_n| \le 1{,}0$ (memuaskan) vs $|E_n| > 1{,}0$ (tidak memuaskan); risiko membesar-besarkan $U$ agar lolos.</p>
<h4>Definisi &amp; notasi</h4><p>$E_n = \frac{x_{\text{lab}} - x_{\text{ref}}}{\sqrt{U_{\text{lab}}^2 + U_{\text{ref}}^2}}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan $U_{\text{lab}}$ dan $U_{\text{ref}}$ menggunakan faktor cakupan yang sama (umumnya $k = 2$). Bila $|E_n| > 1{,}0$, lakukan investigasi akar masalah bias atau evaluasi ulang $U_{\text{lab}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $x_{\text{lab}} = 10{,}6$ mg/L ($U = 0{,}8$), $x_{\text{ref}} = 10{,}0$ mg/L ($U = 0{,}3$). Maka $E_n = \frac{0{,}6}{\sqrt{0{,}64 + 0{,}09}} = \frac{0{,}6}{0{,}854} = 0{,}70$ (memuaskan). Latihan: Hitung $E_n$ jika $U_{\text{lab}}$ hanya $0{,}4$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi skor $E_n$ bagi laboratorium peserta; penyelenggaraan PT ISO 17043 berada di luar cakupan. Sumber: Eurachem/CITAC QUAM, 2012; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Berkaitan dengan evaluasi data PT pada Bab 10.D dan klausul 7.7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan $U_{\text{lab}} + U_{\text{ref}}$ di penyebut alih-alih akar jumlah kuadrat $\sqrt{U_{\text{lab}}^2 + U_{\text{ref}}^2}$.</p>
</details>
<details>
<summary><h3>B. Verifikasi bias laboratorium menggunakan CRM (uji $|x - x_{\text{CRM}}| \le \sqrt{U_{\text{lab}}^2 + U_{\text{CRM}}^2}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kesesuaian hasil uji CRM secara konsisten dengan konsep ketidakpastian metrologi.</p>
<h4>Poin bahasan</h4><p>Pembedaan cek sederhana terhadap rentang sertifikat vs perbandingan metrologis yang menggabungkan kedua ketidakpastian (setara $|E_n| \le 1$).</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria kesesuaian: $\Delta = |\bar{x} - x_{\text{CRM}}| \le 2 \sqrt{u_{\text{lab}}^2 + u_{\text{CRM}}^2}$ (atau $\sqrt{U_{\text{lab}}^2 + U_{\text{CRM}}^2}$ pada $k=2$).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan $u_{\text{lab}} = s/\sqrt{n}$ (presisi rata-rata dari $n$ ulangan CRM) untuk mengecek bias metode tanpa menyembunyikan bias di balik simpangan besar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: CRM Cd ($x_{\text{CRM}} = 2{,}50$, $U_{\text{CRM}} = 0{,}10$). Lab memperoleh rata-rata 2,42 ($n = 6$, $s = 0{,}06$, $u_{\text{lab}} = 0{,}0245$, $U_{\text{lab}} = 0{,}049$). Selisih $0{,}08 \le \sqrt{0{,}049^2 + 0{,}10^2} = 0{,}111$ (sesuai). Latihan: Ulangi jika $\bar{x} = 2{,}35$.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan kajian panjang pada validasi penuh Buku 25. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Mendasari evaluasi bias untuk pendekatan Nordtest di Bab 10.B.</p>
<h4>Kesalahan umum</h4><p>Mengevaluasi bias hanya dari apakah rata-rata masuk rentang sertifikat CRM tanpa menyertakan presisi pengukuran lab.</p>
</details>
<details>
<summary><h3>C. Membandingkan dua metode uji atau dua analis (indeks kompatibilitas)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah perbedaan antara metode baru dan metode lama signifikan secara metrologi.</p>
<h4>Poin bahasan</h4><p>Perbandingan pasangan pengukuran dengan mempertimbangkan komponen independen; konsep indeks kompatibilitas metrologi.</p>
<h4>Definisi &amp; notasi</h4><p>$\zeta = \frac{|x_1 - x_2|}{\sqrt{u_1^2 + u_2^2}}$ (atau $|E_n| = \frac{|x_1 - x_2|}{\sqrt{U_1^2 + U_2^2}}$).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika kedua metode menggunakan sampel, neraca, atau standar induk yang sama, hilangkan atau korelasikan komponen bersama agar perbandingan tidak terlalu longgar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Metode HPLC ($50{,}2 \pm 2{,}0$ mg/L) vs spektrofotometri ($48{,}0 \pm 3{,}0$ mg/L) memberi $|E_n| = \frac{2{,}2}{\sqrt{4 + 9}} = \frac{2{,}2}{3{,}61} = 0{,}61 \le 1$ (kompatibel). Latihan: Jelaskan mengapa hasil tetap kompatibel meski angkanya berbeda 2,2 mg/L.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada tingkat nilai tunggal/rata-rata per sampel; perbandingan regresi Passing-Bablok di luar cakupan. Sumber: JCGM 100:2008; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Mendukung penanganan sengketa hasil pelanggan pada Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menyatakan dua lab "tidak cocok" hanya karena kedua angkanya tidak identik hingga digit terakhir.</p>
</details>
<details>
<summary><h3>D. Menghindari jebakan 'ketidakpastian terlalu besar' dalam evaluasi $E_n$</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa $|E_n| \le 1$ tidak otomatis membuktikan metode lab berkualitas tinggi.</p>
<h4>Poin bahasan</h4><p>Risiko skor $E_n$ semu akibat $U_{\text{lab}}$ yang dibengkakkan secara tidak wajar; kombinasi skor-$z$ dan skor $E_n$ pada evaluasi PT.</p>
<h4>Definisi &amp; notasi</h4><p>Bila $U_{\text{lab}}$ jauh melampaui $\sigma_{pt}$, nilai $E_n$ hampir selalu $< 1$ meskipun bias sebenarnya sangat besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu evaluasi skor $E_n$ berdampingan dengan skor-$z$ (yang tidak dipengaruhi klaim $U_{\text{lab}}$) serta bandingkan $U_{\text{lab}}$ terhadap $U_{\text{target}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lab melaporkan $13{,}0 \pm 5{,}0$ mg/L terhadap nilai acuan $10{,}0 \pm 0{,}5$ mg/L ($\sigma_{pt} = 1{,}0$). Skor $E_n = 3{,}0/5{,}02 = 0{,}60$ (terlihat lulus!), padahal skor-$z = +3{,}0$ (gagal!). Latihan: Jelaskan temuan asesor bila melihat pola ini.</p>
<h4>Batas Cakupan</h4><p>Evaluasi kinerja lab rutin. Sumber: ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Terkait dengan analisis kinerja PT pada Bab 10.D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan skor $E_n$ saja tanpa memeriksa apakah $U_{\text{lab}}$ masih wajar dan *fit for purpose*.</p>
</details>
<details>
<summary><h3>E. Menyelesaikan sengketa hasil uji antara pemasok dan pembeli</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kerangka ketidakpastian pengukuran untuk mediasi teknis yang objektif dan transparan.</p>
<h4>Poin bahasan</h4><p>Perbedaan nilai lab pemasok vs lab pembeli; pemeriksaan perbedaan metode, basis satuan, sampling, dan tumpang tindih interval $\pm U$.</p>
<h4>Definisi &amp; notasi</h4><p>Cek terlebih dahulu kompatibilitas metrologi ($E_n$); bila $|E_n| > 1$, audit rantai ketertelusuran, kalibrasi, dan penanganan sampel kedua pihak.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun daftar periksa teknis berurutan: (1) definisi besaran ukur & basis kering/basah, (2) metode uji & aturan sampling, (3) perhitungan $E_n$, (4) uji ulang sampel arsip (retain sample) bersama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemasok melaporkan kadar air kopi $11{,}8 \pm 0{,}4\%$, pembeli melaporkan $12{,}3 \pm 0{,}4\%$. Selisih $0{,}5 \le \sqrt{0{,}4^2 + 0{,}4^2} = 0{,}57$ ($E_n = 0{,}88 \le 1$), sehingga secara metrologi kedua hasil tidak bertentangan. Latihan: Tentukan langkah berikutnya bila pembeli menolak dengan alasan kontrak $\le 12{,}0\%$.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyelesaian teknis kimia, bukan litigasi hukum kontrak. Sumber: Eurachem/CITAC MUC, 2021.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju aturan keputusan kontraktual di Bab 15.</p>
<h4>Kesalahan umum</h4><p>Langsung menyalahkan instrumen lab lawan tanpa terlebih dahulu memeriksa kesamaan definisi besaran ukur dan $U$.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Persyaratan ISO/IEC 17025:2017 untuk Laboratorium Pengujian</h2></summary>
<p><em>Konteks bab:</em> Standar internasional ISO/IEC 17025:2017 (diadopsi BSN sebagai SNI ISO/IEC 17025:2017) menjadi kerangka tunggal persyaratan kompetensi laboratorium pengujian dan kalibrasi di Indonesia dan dunia.</p>
<p><strong>Catatan:</strong> Fokus pada klausul teknis (6 dan 7) yang berkaitan langsung dengan ketidakpastian pengukuran, validitas hasil, dan pelaporan.</p>
<details>
<summary><h3>A. Arsitektur ISO/IEC 17025:2017 (Klausul 4 hingga 8)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan struktur standar baru yang berbasis risiko dan proses dibandingkan edisi 2005.</p>
<h4>Poin bahasan</h4><p>Klausul 4 (ketidakberpihakan & kerahasiaan), 5 (struktur), 6 (sumber daya), 7 (proses), dan 8 (opsi sistem manajemen A/B).</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan berbasis risiko: laboratorium mengidentifikasi risiko terhadap keabsahan hasil dan ketidakberpihakan tanpa wajib menyusun "Manual Mutu" kaku seperti edisi lama.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keterlacakan klausul untuk menghubungkan prosedur mutu (SOP) dan instruksi kerja (IK) laboratorium ke tiap klausul ISO/IEC 17025:2017.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Laboratorium industri yang sudah tersertifikasi ISO 9001:2015 dapat memilih Opsi B pada Klausul 8 untuk menghindari duplikasi dokumentasi manajemen. Latihan: Sebutkan 3 perbedaan utama Klausul 7 dibanding edisi 2005.</p>
<h4>Batas Cakupan</h4><p>Ringkasan arsitektur; tidak membahas manajemen mutu korporat ISO 9001 secara luas. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Peta konteks bagi subbab 14.B hingga 14.E dan Bab 16 (KAN).</p>
<h4>Kesalahan umum</h4><p>Menyalin dokumen lama edisi 2005 mentah-mentah tanpa menambahkan aturan keputusan dan manajemen risiko.</p>
</details>
<details>
<summary><h3>B. Klausul 6.2–6.4: Kompetensi personel, lingkungan, dan peralatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana sumber daya laboratorium menentukan kualitas dan validitas anggaran ketidakpastian.</p>
<h4>Poin bahasan</h4><p>Otorisasi personel teknis (termasuk yang membuat pernyataan kesesuaian); pemantauan suhu/kelembapan ruang uji; program kalibrasi dan pengecekan antara (intermediate check) alat.</p>
<h4>Definisi &amp; notasi</h4><p>Intermediate check (pengecekan antara): verifikasi status kalibrasi alat di antara dua jadwal kalibrasi eksternal resmi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan kriteria keberterimaan kalibrasi alat (bukan sekadar dikalibrasi lalu disimpan!). Pastikan sertifikat kalibrasi berisi ketidakpastian yang dipakai untuk evaluasi Tipe B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Neraca analitik dikalibrasi eksternal setahun sekali dan dicek antara harian memakai anak timbangan kontrol bersertifikat dengan batas deviasi ±0,2 mg. Latihan: Identifikasi data dari sertifikat kalibrasi yang wajib dicek penyelia teknis.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keterkaitannya dengan keabsahan data pengujian kimia. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menyuplai data Tipe B bagi Bab 6.A dan 6.B.</p>
<h4>Kesalahan umum</h4><p>Menyimpan sertifikat kalibrasi di map tanpa pernah membaca apakah hasil kalibrasinya masih memenuhi toleransi metode.</p>
</details>
<details>
<summary><h3>C. Klausul 6.5: Ketertelusuran metrologi dan pemanfaatan CRM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjabarkan bukti yang diperlukan untuk memenuhi tuntutan ketertelusuran metrologi pada asesmen akreditasi.</p>
<h4>Poin bahasan</h4><p>Rantai kalibrasi melalui lab kalibrasi terakreditasi (ISO/IEC 17025) atau NMI; penggunaan CRM dari produsen kompeten (ISO 17034); alternatif bila ketertelusuran SI tidak memungkinkan.</p>
<h4>Definisi &amp; notasi</h4><p>Ketertelusuran SI: dibuktikan lewat sertifikat kalibrasi berlogo KAN/ILAC MRA atau CoA CRM yang memuat nilai dan ketidakpastian.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun daftar peralatan ukur kritis dan bahan acuan beserta masa berlaku, nomor sertifikat, dan ketidakpastian acuannya. Evaluasi status akreditasi lembaga kalibrasi eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Lab uji logam berat menggunakan standar induk multielemen dari produsen terakreditasi ISO 17034 yang tertelusur ke NIST SRM. Latihan: Apa yang harus dilakukan jika metode uji tidak memiliki CRM komersial?</p>
<h4>Batas Cakupan</h4><p>Prosedur kalibrasi internal rinci berada di luar cakupan buku. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Melengkapi pengantar ketertelusuran pada Bab 1.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan jasa kalibrasi murah yang tidak terakreditasi dan tidak menerbitkan ketidakpastian kalibrasi.</p>
</details>
<details>
<summary><h3>D. Klausul 7.6 & 7.7: Evaluasi ketidakpastian dan jaminan keabsahan hasil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan kewajiban evaluasi ketidakpastian (7.6) dengan pemantauan kinerja rutin (7.7).</p>
<h4>Poin bahasan</h4><p>Pembedaan klausul 7.6.1 (identifikasi kontribusi), 7.6.2 (kalibrasi), dan 7.6.3 (pengujian); integrasi IQC, blanko, duplikat, CRM, dan PT pada klausul 7.7.</p>
<h4>Definisi &amp; notasi</h4><p>Pemantauan validitas klausul 7.7 mencakup kegiatan internal (7.7.1: bagan kendali, replikat, blanko, spike) dan eksternal (7.7.2: PT atau uji banding antar-lab).</p>
<h4>Rumus &amp; prosedur</h4><p>Rancang agar data klausul 7.7 secara periodik mengalir langsung ke pembaruan anggaran ketidakpastian top-down (klausul 7.6.3) setiap tahun atau saat ada perubahan metode.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Laboratorium menggunakan 25 titik bagan kendali CRM bulanan untuk memperbarui nilai $u(R_w)$ dan $RMS_{\text{bias}}$ dalam anggaran Nordtest tiap tinjauan manajemen. Latihan: Petakan 4 kegiatan QC internal ke komponen ketidakpastian terkait.</p>
<h4>Batas Cakupan</h4><p>Aspek statistik detail bagan kendali QC dibahas di Buku 25 dan 27. Sumber: ISO/IEC 17025:2017; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan antara Bab 10 (top-down) dan audit KAN (Bab 16).</p>
<h4>Kesalahan umum</h4><p>Memisahkan berkas evaluasi ketidakpastian dari data QC rutin sehingga anggaran MU tidak pernah diperbarui selama bertahun-tahun.</p>
</details>
<details>
<summary><h3>E. Klausul 7.8 & 7.11: Pelaporan hasil dan pengendalian data/spreadsheet</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan laporan hasil uji dan perangkat lunak perhitungan memenuhi persyaratan integritas data ISO/IEC 17025.</p>
<h4>Poin bahasan</h4><p>Elemen wajib laporan uji (7.8.2); kapan $U$ wajib dicantumkan (7.8.3.1c: diminta pelanggan, relevan bagi keabsahan/penerapan, atau memengaruhi kesesuaian); validasi spreadsheet dan jejak audit (7.11).</p>
<h4>Definisi &amp; notasi</h4><p>Klausul 7.8.6: bila pernyataan kesesuaian dibuat, wajib mendokumentasikan dan menyatakan aturan keputusan yang diterapkan beserta tingkat risikonya.</p>
<h4>Rumus &amp; prosedur</h4><p>Proteksi file perhitungan ketidakpastian dan LIMS dari perubahan tanpa izin. Catat riwayat revisi, pelaku, dan tanggal setiap kali hasil uji diubah atau dikoreksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Spreadsheet anggaran MU dikunci dengan kata sandi, diberi nomor versi `IK-MU-01 Rev.02`, dan dilengkapi bukti verifikasi rumus terhadap contoh Eurachem. Latihan: Daftar 3 situasi saat $U$ wajib dicantumkan pada Sertifikat Hasil Uji.</p>
<h4>Batas Cakupan</h4><p>Keamanan siber TI umum dan arsitektur LIMS komersial berada di luar cakupan. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Mendasari aturan keputusan pada Bab 15 dan dokumentasi audit pada Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengirim laporan kesesuaian lulus/gagal kepada pelanggan tanpa mencantumkan aturan keputusan yang digunakan.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Aturan Keputusan dan Pernyataan Kesesuaian (ILAC-G8 & JCGM 106)</h2></summary>
<p><em>Konteks bab:</em> Di bawah ISO/IEC 17025:2017, laboratorium tidak boleh lagi asal menyatakan 'Lulus' atau 'Gagal' tanpa memperhitungkan ketidakpastian pengukuran melalui aturan keputusan yang disepakati.</p>
<p><strong>Catatan:</strong> Bab ini mengacu langsung pada Eurachem/CITAC MUC (2021), ILAC-G8:09/2019, dan JCGM 106:2012.</p>
<details>
<summary><h3>A. Empat skenario posisi hasil uji terhadap batas spesifikasi atas ($U_{SL}$)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan secara tekstual bagaimana interval $y \pm U$ berinteraksi dengan ambang batas regulasi.</p>
<h4>Poin bahasan</h4><p>Kasus 1: seluruh interval di bawah batas (pasti lulus); Kasus 2: $y < U_{SL}$ tetapi $y + U > U_{SL}$ (abu-abu bawah); Kasus 3: $y > U_{SL}$ tetapi $y - U < U_{SL}$ (abu-abu atas); Kasus 4: seluruh interval di atas batas (pasti gagal).</p>
<h4>Definisi &amp; notasi</h4><p>Batas spesifikasi atas: $U_{SL}$ (atau $T_U$). Batas keberterimaan (acceptance limit): $A_L = U_{SL} - w$, dengan $w$ adalah lebar pita pengaman (guard band).</p>
<h4>Rumus &amp; prosedur</h4><p>Plot nilai $y$, batas $U_{SL}$, dan rentang $y \pm U$. Hanya Kasus 1 dan Kasus 4 yang bebas dari ketidakpastian keputusan; Kasus 2 dan 3 wajib diputuskan lewat aturan keputusan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas maksimum COD air limbah $100$ mg/L dan $U = 10$ mg/L. Hasil $85$ mg/L (Kasus 1: pasti lulus), $96$ mg/L (Kasus 2: abu-abu), $104$ mg/L (Kasus 3: abu-abu), $115$ mg/L (Kasus 4: pasti gagal). Latihan: Identifikasi posisi hasil $92 \pm 12$ mg/L terhadap batas 100 mg/L.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada batas spesifikasi satu sisi dan dua sisi sederhana. Sumber: Eurachem/CITAC MUC, 2021; JCGM 106:2012.</p>
<h4>Keterkaitan</h4><p>Landasan visual bagi subbab 15.B hingga 15.D.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan "tidak memenuhi baku mutu" pada hasil abu-abu tanpa menyepakati aturan keputusan sebelumnya.</p>
</details>
<details>
<summary><h3>B. Aturan penerimaan sederhana (simple acceptance / risiko berbagi)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan aturan keputusan paling umum di mana pita pengaman bernilai nol ($w = 0$).</p>
<h4>Poin bahasan</h4><p>Konsep shared risk (risiko salah terima / salah tolak hingga 50% tepat di batas); kapan aturan ini diizinkan secara kontrak atau regulasi.</p>
<h4>Definisi &amp; notasi</h4><p>Pada penerimaan sederhana: $w = 0$, sehingga item diterima jika $y \le U_{SL}$ dan ditolak jika $y > U_{SL}$ (namun harus disertai persyaratan kapabilitas $U \le U_{\text{target}}$ bila disyaratkan).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan pelanggan memahami risiko salah keputusan mencapai 50% saat $y$ tepat berada di $U_{SL}$. Cantumkan secara tertulis "Aturan keputusan: penerimaan sederhana (shared risk, w = 0)" pada kontrak dan laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas kadar Pb $0{,}010$ mg/L, hasil $0{,}0095 \pm 0{,}0020$ mg/L. Dengan simple acceptance ($w = 0$), dinyatakan "Memenuhi syarat" meskipun peluang nilai sebenarnya $>0{,}010$ mencapai sekitar 31%. Latihan: Hitung peluang salah terima bila $y = 0{,}010$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi praktis laboratorium penguji. Sumber: ILAC-G8:09/2019; Eurachem/CITAC MUC, 2021.</p>
<h4>Keterkaitan</h4><p>Berlawanan dengan aturan pita pengaman ketat pada Bab 15.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan penerimaan sederhana diam-diam tanpa mencantumkannya di kontrak maupun laporan.</p>
</details>
<details>
<summary><h3>C. Pita pengaman (guard band) untuk mengendalikan risiko konsumen dan produsen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang batas keberterimaan $A_L = U_{SL} - w$ untuk menekan peluang salah terima atau salah tolak di bawah 5% atau 2,5%.</p>
<h4>Poin bahasan</h4><p>Pita pengaman negatif (proteksi konsumen/regulasi: $A_L = U_{SL} - w$) vs pita pengaman positif (proteksi produsen: $A_L = U_{SL} + w$); rumus $w = r \cdot U$.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk batas satu sisi dan risiko salah terima $\le 5\%$ (distribusi normal): $w = 1{,}645 \cdot u_c \approx 0{,}83 \cdot U$ (bila $k = 2$). Untuk risiko $\le 2{,}5\%$: $w = U$ ($r = 1$).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan $r$ dengan $U$ sesuai tingkat risiko yang disepakati pada kaji ulang permintaan (klausul 7.1). Terapkan pada kasus obat, residu berbahaya, atau lingkungan kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas maksimum residu pestisida $100$ µg/kg dengan $U = 16$ µg/kg ($u_c = 8$ µg/kg). Untuk risiko konsumen $\le 2{,}5\%$, $w = 16$ µg/kg sehingga $A_L = 84$ µg/kg. Hasil $90$ µg/kg dinyatakan "Tidak Memenuhi" (melampaui $A_L$). Latihan: Hitung $A_L$ untuk risiko $\le 5\%$ ($r = 0{,}83$).</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan distribusi keluaran simetris normal tanpa informasi prior. Sumber: JCGM 106:2012; Eurachem/CITAC MUC, 2021.</p>
<h4>Keterkaitan</h4><p>Berhubungan erat dengan target ketidakpastian pada Bab 10.E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan $w = U$ untuk batas satu sisi lalu mengklaim tingkat risiko tepat 5% (padahal 2,5% untuk satu sisi).</p>
</details>
<details>
<summary><h3>D. Aturan keputusan non-biner (lulus bersyarat / tidak konklusif)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan empat kategori keputusan (Lulus, Lulus Bersyarat, Gagal Bersyarat, Gagal) untuk komunikasi risiko yang lebih jujur.</p>
<h4>Poin bahasan</h4><p>Pembedaan binary decision (lulus/gagal) vs non-binary decision (menyediakan zona abu-abu / inconclusive yang memerlukan pengujian ulang atau penilaian regulator).</p>
<h4>Definisi &amp; notasi</h4><p>Zona tidak konklusif: $[U_{SL} - w, U_{SL} + w]$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan aturan non-biner bila regulasi mengizinkan dan pelanggan menginginkan informasi penuh untuk uji konfirmasi lanjutan pada lot kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas logam $10{,}0$ mg/kg dengan $U = 1{,}0$ mg/kg. Hasil $8{,}5$ (Lulus), $9{,}5$ (Lulus Bersyarat / Inconclusive), $10{,}5$ (Gagal Bersyarat), $11{,}5$ (Gagal). Latihan: Rancang tindakan operasional untuk zona Gagal Bersyarat.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan ketentuan wajib regulasi nasional tertentu (mis. aturan biner mutlak pada ekspor). Sumber: Eurachem/CITAC MUC, 2021; ILAC-G8:09/2019.</p>
<h4>Keterkaitan</h4><p>Memperluas opsi pelaporan klausul 7.8.6 ISO/IEC 17025.</p>
<h4>Kesalahan umum</h4><p>Mengeluarkan keputusan "Tidak Konklusif" ketika kontrak pelanggan secara tegas menuntut keputusan biner Lulus/Gagal.</p>
</details>
<details>
<summary><h3>E. Menyepakati aturan keputusan dalam kaji ulang permintaan (klausul 7.1)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun prosedur komunikasi awal dengan pelanggan agar aturan keputusan disepakati sebelum pengujian dimulai.</p>
<h4>Poin bahasan</h4><p>Klausul 7.1.3 ISO/IEC 17025:2017; peran regulasi pemerintah yang kadang sudah memuat aturan keputusan inheren (mis. standar SNI atau Codex).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan keputusan inheren: aturan yang sudah tertulis langsung dalam standar metode atau peraturan menteri sehingga tidak perlu disepakati ulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan pilihan aturan keputusan pada formulir kaji ulang kontrak/permintaan pengujian pelanggan. Bila pelanggan tidak menentukan, gunakan aturan default laboratorium yang diinformasikan dan disetujui tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Formulir order mencantumkan kotak centang: "( ) Tanpa pernyataan kesesuaian, ( ) Simple acceptance (w=0), ( ) Guard band w = U (risiko 2,5%)". Latihan: Tulis penjelasan singkat bahasa awam bagi pelanggan non-teknis tentang arti pita pengaman.</p>
<h4>Batas Cakupan</h4><p>Menekankan proses layanan pelanggan laboratorium uji. Sumber: ISO/IEC 17025:2017; ILAC-G8:09/2019.</p>
<h4>Keterkaitan</h4><p>Sangat sering diperiksa oleh asesor KAN saat asesmen klausul 7.1 dan 7.8.</p>
<h4>Kesalahan umum</h4><p>Menentukan aturan keputusan baru setelah hasil uji keluar dan berada dekat ambang batas.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Implementasi SNI ISO/IEC 17025:2017 dan Akreditasi KAN di Indonesia</h2></summary>
<p><em>Konteks bab:</em> Bab ini menerjemahkan standar global ke dalam praktik nyata laboratorium pengujian di Indonesia di bawah akreditasi Komite Akreditasi Nasional (KAN).</p>
<p><strong>Catatan:</strong> Pastikan selalu memantau dokumen kebijakan terbaru KAN (seri D, K, dan DP) di situs resmi KAN sebelum menghadapi asesmen.</p>
<details>
<summary><h3>A. Peran BSN, SNSU-BSN, dan KAN dalam infrastruktur mutu nasional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan hubungan kelembagaan metrologi, standardisasi, dan akreditasi di Indonesia.</p>
<h4>Poin bahasan</h4><p>BSN sebagai badan standardisasi (penerbit SNI); SNSU-BSN sebagai Lembaga Metrologi Nasional (ketertelusuran SI); KAN sebagai badan akreditasi penanda tangan ILAC MRA.</p>
<h4>Definisi &amp; notasi</h4><p>ILAC MRA (Mutual Recognition Arrangement): perjanjian saling pengakuan internasional sehingga sertifikat berlogo KAN diakui lintas negara.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan standar rujukan resmi seperti SNI ISO/IEC 17025:2017 dan SNI metode pengujian (air, tanah, udara, pangan). Pastikan laboratorium kalibrasi eksternal juga terakreditasi KAN atau penanda tangan ILAC MRA.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ekspor produk perikanan ke Uni Eropa menerima laporan uji residu dari lab Indonesia yang terakreditasi KAN untuk ruang lingkup terkait berkat pengakuan ILAC MRA. Latihan: Bedakan tugas SNSU-BSN dari tugas KAN.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada konteks teknis laboratorium kimia; aspek hukum perizinan tidak dicakup. Sumber: ISO/IEC 17025:2017; referensi resmi BSN/KAN.</p>
<h4>Keterkaitan</h4><p>Memberi konteks lokal bagi Bab 1.C (ketertelusuran) dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Menganggap sertifikasi ISO 9001 setara dengan akreditasi kompetensi pengujian ISO/IEC 17025 oleh KAN.</p>
</details>
<details>
<summary><h3>B. Tahapan akreditasi laboratorium oleh KAN (pra-asesmen hingga survailen)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun peta jalan persiapan akreditasi awal dari pembangunan sistem hingga pemeliharaan status.</p>
<h4>Poin bahasan</h4><p>Implementasi minimal 3 bulan rekaman nyata, audit internal & kaji ulang manajemen, keikutsertaan uji profisiensi minimal 1 kali, pengajuan berkas, asesmen kecukupan, asesmen lapangan, penutupan ketidaksesuaian, dan survailen.</p>
<h4>Definisi &amp; notasi</h4><p>Ketidaksesuaian (NC): Kategori 1 (mayor/kritis yang mengancam keabsahan hasil) vs Kategori 2 (minor); penutupan membutuhkan bukti tindakan korektif akar masalah.</p>
<h4>Rumus &amp; prosedur</h4><p>Jadwalkan evaluasi ketidakpastian dan verifikasi metode sebelum masa implementasi 3 bulan berakhir agar tersedia bukti penerapan nyata saat asesmen lapangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lab lingkungan menyiapkan 12 parameter SNI air limbah, menjalankan QC dan ketidakpastian selama 4 bulan, mengikuti 1 putaran PT wajib, lalu mendaftar asesmen awal KAN. Latihan: Buat linimasa 9 bulan menuju akreditasi awal.</p>
<h4>Batas Cakupan</h4><p>Jadwal dan biaya administrasi KAN mengikuti ketentuan resmi terkini. Sumber: ISO/IEC 17025:2017; panduan SNI ISO/IEC 17025 KAN.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh teori teknis Bab 1–15 dengan target akreditasi.</p>
<h4>Kesalahan umum</h4><p>Menyusun dokumen ketidakpastian satu minggu sebelum asesor datang tanpa bukti rekaman operasional.</p>
</details>
<details>
<summary><h3>C. Menyiapkan berkas evaluasi ketidakpastian yang tahan audit KAN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun paket dokumen teknis yang ringkas, tertelusur, dan mudah diverifikasi oleh asesor teknis.</p>
<h4>Poin bahasan</h4><p>Isi paket: definisi measurand, acuan metode, diagram tulang ikan, data mentah Tipe A & salinan sertifikat Tipe B, spreadsheet Kragten/Nordtest terverifikasi, tabel Pareto, dan kalimat pelaporan.</p>
<h4>Definisi &amp; notasi</h4><p>Keterlacakan silang: setiap angka pada spreadsheet MU harus dapat ditelusuri langsung ke sertifikat kalibrasi, log QC, atau laporan PT bertanggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan ringkasan 1 halaman untuk setiap parameter lingkup akreditasi yang mencantumkan $U$ berlaku, tanggal evaluasi terakhir, metode evaluasi, dan penanggung jawab teknis.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat asesor meminta bukti $u_{\text{CRM}}$ pada anggaran Pb air, analis langsung membuka tautan CoA CRM yang sesuai dengan nomor lot pada log preparasi. Latihan: Periksa 5 item kelengkapan satu paket dokumen MU.</p>
<h4>Batas Cakupan</h4><p>Praktik terbaik dokumentasi internal laboratorium. Sumber: ILAC-G17:01/2021; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi daftar temuan umum pada Bab 16.D.</p>
<h4>Kesalahan umum</h4><p>Hanya mencetak angka akhir $U = 8\%$ tanpa mampu menunjukkan lembar kerja atau asal data mentahnya.</p>
</details>
<details>
<summary><h3>D. Daftar temuan asesmen paling sering terkait ketidakpastian di Indonesia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengantisipasi 10 kesalahan klasik yang berulang kali memicu ketidaksesuaian (NC) saat asesmen KAN.</p>
<h4>Poin bahasan</h4><p>Kesalahan: $U$ tidak diperbarui bertahun-tahun; double counting; membagi toleransi pabrik dengan 2; salah pakai $s/\sqrt{n}$ untuk uji tunggal; lupa suhu; bias signifikan disembunyikan; aturan keputusan tidak ada di laporan.</p>
<h4>Definisi &amp; notasi</h4><p>Tindakan korektif akar masalah (RCA): tidak cukup hanya mengoreksi angka pada satu berkas, melainkan memperbaiki prosedur/pelatihan agar tidak terulang di parameter lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan audit internal tiruan 2 minggu sebelum asesmen lapangan menggunakan daftar periksa 10 temuan ini untuk seluruh parameter di ruang lingkup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: NC ditemukan karena lab melaporkan $U = 3{,}2\%$ dari data 3 kali ulangan satu hari ($s_r/\sqrt{3}$), lalu diperbaiki menggunakan data $s_{Rw}$ 6 bulan + $u(\text{bias})$ Nordtest. Latihan: Analisis akar masalah mengapa analis melupakan komponen suhu pada etanol.</p>
<h4>Batas Cakupan</h4><p>Berbasis praktik umum asesmen kimia di bawah SNI ISO/IEC 17025:2017. Sumber: ILAC-G17:01/2021; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Merangkum kesalahan umum dari Bab 3 hingga Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menutup temuan NC dengan hanya mengganti angka di laporan tanpa memperbarui template spreadsheet induknya.</p>
</details>
<details>
<summary><h3>E. Pemeliharaan dan perluasan lingkup akreditasi (audit internal & tinjauan manajemen)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keberlanjutan akreditasi melalui pembaruan periodik anggaran ketidakpastian dan perluasan parameter.</p>
<h4>Poin bahasan</h4><p>Kapan anggaran MU wajib dievaluasi ulang (perubahan alat, reagen, analis baru, tren QC bergeser, hasil PT gagal, atau revisi SNI metode).</p>
<h4>Definisi &amp; notasi</h4><p>Perluasan lingkup: proses penambahan parameter atau matriks baru yang memerlukan verifikasi metode, evaluasi MU, dan bila relevan uji profisiensi baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan agenda "Tinjauan Kecukupan Ketidakpastian Pengukuran" ke dalam rapat tinjauan manajemen tahunan beserta daftar perubahan yang memicu revisi dokumen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian lampu katoda berongga AAS yang menaikkan derau dasar mendorong evaluasi ulang $U$ pada konsentrasi rendah di bawah 0,1 mg/L. Latihan: Buat matriks pemicu evaluasi ulang MU.</p>
<h4>Batas Cakupan</h4><p>Menyesuaikan dengan siklus akreditasi standar. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian tata kelola sebelum masuk ke studi kasus penuh Bab 17–18.</p>
<h4>Kesalahan umum</h4><p>Menganggap dokumen ketidakpastian sebagai dokumen statis 'sekali buat seumur hidup'.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Bottom-Up Lengkap: Titrasi dan Preparasi Gravimetri-Volumetri</h2></summary>
<p><em>Konteks bab:</em> Bab ini menyajikan dua perhitungan anggaran ketidakpastian bottom-up lengkap langkah demi langkah yang siap dijadikan acuan validasi spreadsheet laboratorium.</p>
<p><strong>Catatan:</strong> Periksa ulang setiap langkah numerik menggunakan kalkulator atau Python agar pembaca dapat memverifikasi setiap kontribusi hingga 3 angka penting.</p>
<details>
<summary><h3>A. Studi kasus 1: Standardisasi larutan NaOH dengan KHP (persamaan model & input)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan persamaan model pengukuran dan memetakan seluruh besaran masukan pada titrasi asam-basa primer.</p>
<h4>Poin bahasan</h4><p>Persamaan $c_{\text{NaOH}} = \frac{1000 \cdot m_{\text{KHP}} \cdot P_{\text{KHP}}}{M_{\text{KHP}} \cdot V_{\text{NaOH}}}$; nilai nominal dan data Tipe A/B tiap parameter.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai contoh: $m = 0{,}3888$ g, $P = 0{,}9995$ (99,95% ± 0,05%), $M = 204{,}2212$ g/mol, $V = 18{,}64$ mL.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai nominal: $c_{\text{NaOH}} = \frac{1000 \times 0{,}3888 \times 0{,}9995}{204{,}2212 \times 18{,}64} = 0{,}1021$ mol/L. Siapkan kolom untuk $u(m)$, $u(P)$, $u(M)$, dan $u(V)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ini mengadaptasi struktur klasik Appendix A1 Eurachem QUAM 2012 dengan angka sederhana. Latihan: Verifikasi satuan mol/L dari kombinasi g, mL, dan g/mol dengan faktor 1000.</p>
<h4>Batas Cakupan</h4><p>Berbasis titrasi manual buret kaca kelas A. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Dilanjutkan perhitungan komponennya pada Bab 17.B dan penggabungannya pada Bab 17.C.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan faktor konversi 1000 mL/L saat menghitung konsentrasi molar.</p>
</details>
<details>
<summary><h3>B. Studi kasus 1: Evaluasi $u(m)$, $u(P)$, $u(M)$, dan $u(V)$ buret</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ketidakpastian baku relatif setiap besaran masukan secara rinci.</p>
<h4>Poin bahasan</h4><p>Komponen neraca ($u(m) = 0{,}00010$ g), kemurnian persegi panjang ($u(P) = 0{,}0005/\sqrt{3}$), massa molar ($u(M) = 0{,}0038$ g/mol), dan buret 25 mL ($u_{\text{tol}} = 0{,}03/\sqrt{3}$, $u_{\text{temp}} = 25\times 2{,}1\times 10^{-4}\times 3/\sqrt{3}$, $u_{\text{rep}} = 0{,}02$ mL).</p>
<h4>Definisi &amp; notasi</h4><p>Hasil $u_r$: $u_r(m) = 0{,}0257\%$; $u_r(P) = 0{,}0289\%$; $u_r(M) = 0{,}0019\%$; $u(V) = \sqrt{0{,}0173^2 + 0{,}0091^2 + 0{,}020^2} = 0{,}0280$ mL ($u_r(V) = 0{,}150\%$).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan keempat nilai $u_r$. Tampak jelas bahwa volume titran buret $u_r(V)$ mendominasi dibandingkan massa, kemurnian, maupun massa molar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Kontribusi $u(V_{\text{temp}})$ pada suhu $20 \pm 3^\circ$C sebesar $0{,}0091$ mL ($0{,}049\%$) masih lebih kecil dibanding keterulangan deteksi titik akhir ($0{,}020$ mL). Latihan: Hitung ulang $u(V)$ jika buret diganti mikroburet digital bertoleransi $\pm 0{,}01$ mL.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kurva titrasi potensiometrik otomatis. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Input numerik langsung untuk Bab 17.C.</p>
<h4>Kesalahan umum</h4><p>Menggunakan volume titran $V = 18{,}64$ mL alih-alih kapasitas buret $25$ mL saat menghitung ekspansi termal isi penuh buret.</p>
</details>
<details>
<summary><h3>C. Studi kasus 1: Penggabungan RSS, Pareto, dan pelaporan akhir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan keempat komponen relatif, menyusun tabel Pareto, dan membulatkan hasil akhir.</p>
<h4>Poin bahasan</h4><p>RSS varians relatif, penentuan komponen terbesar, ekspansi $k = 2$, dan pembulatan dua angka penting.</p>
<h4>Definisi &amp; notasi</h4><p>$u_r(c) = \sqrt{0{,}0257^2 + 0{,}0289^2 + 0{,}0019^2 + 0{,}150^2} = \sqrt{0{,}0240} = 0{,}155\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan $u_r(c)$ dengan $c = 0{,}1021$ mol/L untuk mendapat $u_c = 0{,}000158$ mol/L. Kalikan $k = 2$: $U = 0{,}000316$ mol/L → dibulatkan $0{,}00032$ mol/L.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Persentase kontribusi varians buret adalah $(0{,}150/0{,}155)^2 = 93{,}8\%$! Pelaporan akhir (2 angka penting pada $U$): **$0{,}10210 \pm 0{,}00032$ mol/L** ($k = 2$, ~95%). Latihan: Sarankan 2 langkah praktis paling efektif untuk menekan $U$ titrasi ini.</p>
<h4>Batas Cakupan</h4><p>Validasi penuh titrasi potensiometrik berada di luar cakupan. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kekuatan analisis Pareto (Bab 7.E) untuk optimasi laboratorium.</p>
<h4>Kesalahan umum</h4><p>Menghabiskan waktu memperbaiki akurasi neraca padahal 93,8% varians berasal dari buret.</p>
</details>
<details>
<summary><h3>D. Studi kasus 2: Pembuatan larutan standar kerja Cd 0,10 mg/L</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaplikasikan metode bottom-up pada pengenceran bertingkat untuk instrumen AAS/ICP.</p>
<h4>Poin bahasan</h4><p>Model $C_w = C_0 \cdot \frac{V_{p1}}{V_{f1}} \cdot \frac{V_{p2}}{V_{f2}}$; standar induk 1000 ± 4 mg/L ($k=2$); pipet 1 mL → labu 100 mL; lalu pipet 1 mL → labu 100 mL.</p>
<h4>Definisi &amp; notasi</h4><p>$u_r(C_0) = 0{,}20\%$; untuk pipet 1 mL kelas A ($\pm 0{,}007$ mL, suhu $20\pm 3^\circ$C): $u(V_p) = 0{,}0041$ mL ($u_r = 0{,}41\%$); untuk labu 100 mL: $u_r = 0{,}068\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gabungkan kuadrat seluruh 5 komponen relatif: $u_r(C_w) = \sqrt{0{,}20^2 + 2(0{,}41^2) + 2(0{,}068^2)} = \sqrt{0{,}385} = 0{,}621\%$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada $C_w = 0{,}1000$ mg/L, $u_c = 0{,}00062$ mg/L dan $U = 0{,}0012$ mg/L ($k = 2$, 1,2%). Pipet 1 mL menyumbang $(2\times 0{,}1681)/0{,}385 = 87\%$ varians! Latihan: Hitung penurunan $U$ bila memakai pipet 10 mL ke labu 1000 mL.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup ketidakpastian larutan standar, belum mencakup pembacaan instrumen. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menjadi input Tipe B untuk ketidakpastian kalibrasi lanjutan.</p>
<h4>Kesalahan umum</h4><p>Menganggap pengenceran 1000× dalam 2 tahap memakai pipet kecil memiliki ketidakpastian sama rendahnya dengan 1 tahap pipet besar.</p>
</details>
<details>
<summary><h3>E. Studi kasus 2: Kadar air gravimetri dan efek penimbangan berulang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan perhitungan ketidakpastian untuk rumus selisih massa $W = \frac{m_1 - m_2}{m_1 - m_0} \times 100\%$.</p>
<h4>Poin bahasan</h4><p>Model kadar air (cawan kosong $m_0$, cawan+basah $m_1$, cawan+kering $m_2$); penerapan metode Kragten untuk menangani kemunculan $m_1$ di pembilang dan penyebut.</p>
<h4>Definisi &amp; notasi</h4><p>Karena $m_1$ muncul di pembilang dan penyebut, kedua suku berkorelasi sehingga pendekatan Kragten otomatis menangkap efek pembatalan sebagian.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $W_0$, lalu geser masing-masing $m_0, m_1, m_2$ sebesar $+u(m_i)$ satu per satu menggunakan tabel Kragten. Gabungkan selisih $\Delta W_i$ secara RSS.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $m_0 = 20{,}000$ g, $m_1 = 22{,}000$ g, $m_2 = 21{,}600$ g memberi $W = 20{,}00\%$. Jika tiap penimbangan memiliki $u = 0{,}001$ g, pergeseran $m_1$ menghasilkan dampak lebih kecil dari perkiraan naif karena efek rasio. Latihan: Susun tabel Kragten 3 kolom untuk data tersebut.</p>
<h4>Batas Cakupan</h4><p>Belum memasukkan variabilitas suhu oven dan kelembapan desikator secara rinci. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menegaskan kembali keunggulan Kragten (Bab 7.C) atas rumus rasio sederhana.</p>
<h4>Kesalahan umum</h4><p>Memperlakukan $(m_1 - m_2)$ dan $(m_1 - m_0)$ sebagai dua variabel independen padahal berbagi $m_1$.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Top-Down Lengkap: Lingkungan, Pangan, dan Farmasi</h2></summary>
<p><em>Konteks bab:</em> Bab ini mendemonstrasikan penerapan pendekatan Nordtest dan ISO 21748 pada tiga sektor laboratorium uji paling umum di Indonesia.</p>
<p><strong>Catatan:</strong> Gunakan contoh angka pada setiap subbab sebagai template referensi saat membangun dokumen evaluasi ketidakpastian laboratorium nyata.</p>
<details>
<summary><h3>A. Studi kasus lingkungan: COD atau logam berat air limbah (Nordtest)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun anggaran ketidakpastian lengkap dari data QC kontrol dan riwayat uji profisiensi (PT).</p>
<h4>Poin bahasan</h4><p>Data $u(R_w)$ dari 20 kontrol standar air; $RMS_{\text{bias}}$ dari 5 putaran PT + CRM; $u(C_{\text{ref}})$ dari sertifikat CRM; evaluasi terhadap baku mutu.</p>
<h4>Definisi &amp; notasi</h4><p>Data contoh (Pb air limbah, mg/L): $u(R_w) = 3{,}2\%$, bias 5 putaran PT/CRM = $[+2{,}0; -3{,}0; +1{,}5; -2{,}5; +1{,}0]\%$, $u(C_{\text{ref}}) = 0{,}8\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>$RMS_{\text{bias}} = \sqrt{(4+9+2{,}25+6{,}25+1)/5} = \sqrt{4{,}5} = 2{,}12\%$. $u(\text{bias}) = \sqrt{2{,}12^2 + 0{,}8^2} = 2{,}27\%$. $u_c = \sqrt{3{,}2^2 + 2{,}27^2} = 3{,}92\%$. $U = 7{,}8\%$ ($k=2$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sampel air limbah menghasilkan $0{,}092$ mg/L terhadap baku mutu $0{,}10$ mg/L. Dengan $U = 7{,}8\% = 0{,}0072$ mg/L, hasil $0{,}092 \pm 0{,}007$ mg/L (Kasus 1: seluruh rentang di bawah 0,10 mg/L!). Latihan: Evaluasi ulang bila hasil terukur $0{,}096$ mg/L.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup ketidakpastian sampling lapangan bila sampel dikirim pelanggan. Sumber: ILAC-G17:01/2021; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 10.B (Nordtest) dan Bab 15 (aturan keputusan).</p>
<h4>Kesalahan umum</h4><p>Menggunakan hasil $U = 7{,}8\%$ di rentang $0{,}05$–$1{,}0$ mg/L untuk sampel dekat LOQ $0{,}005$ mg/L.</p>
</details>
<details>
<summary><h3>B. Studi kasus pangan: Residu pestisida multi-matriks (LC-MS/MS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengintegrasikan variasi presisi dalam-lab, spike recovery, dan perbedaan matriks pangan.</p>
<h4>Poin bahasan</h4><p>Pengelompokan matriks sesuai pedoman komoditas; data spike QC harian ($u(R_w)$); bias recovery rata-rata lintas matriks ($RMS_{\text{bias}}$); perbandingan terhadap batas umum 50% (SANTE) atau target pelanggan.</p>
<h4>Definisi &amp; notasi</h4><p>Data contoh (klorpirifos sayur daun): $u(R_w) = 8{,}5\%$, $RMS_{\text{bias}} = 7{,}0\%$ (dari recovery rata-rata 93%), $u(C_{\text{ref}}) = 1{,}0\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>$u(\text{bias}) = \sqrt{7{,}0^2 + 1{,}0^2} = 7{,}07\%$; $u_c = \sqrt{8{,}5^2 + 7{,}07^2} = 11{,}1\%$; $U = 22{,}1\%$ ($k = 2$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Batas maksimum residu (BMR) $0{,}10$ mg/kg. Hasil $0{,}085 \pm 0{,}019$ mg/kg berada di zona abu-abu (batas atas $0{,}104 > 0{,}10$). Laporkan keputusan sesuai aturan keputusan kontrak. Latihan: Cek apakah $U = 22\%$ memenuhi target umum $U_{\text{target}} \le 50\%$.</p>
<h4>Batas Cakupan</h4><p>Validasi spesifik residu pestisida SANTE dirujuk di Buku 27. Sumber: ILAC-G17:01/2021; Eurachem/CITAC MUC, 2021.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 27 (spike recovery pestisida) dengan Buku 28 (keputusan BMR).</p>
<h4>Kesalahan umum</h4><p>Memaksa merakit model bottom-up tanpa memasukkan variasi recovery dan efek matriks sayur.</p>
</details>
<details>
<summary><h3>C. Studi kasus farmasi: Penetapan kadar tablet parasetamol (HPLC-UV)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi ketidakpastian kadar sediaan padat farmasi dengan menggabungkan validasi metode dan keseragaman massa.</p>
<h4>Poin bahasan</h4><p>Komponen dominan: presisi metode ($s_{Rw}$), standar pembanding sekunder/CRS ($u_{\text{ref}}$), penimbangan komposit & ekstraksi, serta kurva kalibrasi atau faktor respons tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Data contoh: $u(R_w) = 0{,}90\%$, $u(\text{CRM/CRS}) = 0{,}30\%$, $RMS_{\text{bias}} = 0{,}60\%$.</p>
<h4>Rumus &amp; prosedur</h4><p>$u(\text{bias}) = \sqrt{0{,}60^2 + 0{,}30^2} = 0{,}67\%$; $u_c = \sqrt{0{,}90^2 + 0{,}67^2} = 1{,}12\%$; $U = 2{,}24\%$ ($k = 2$).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaim label 500 mg/tablet dengan rentang farmakope 90,0%–110,0% (450–550 mg). Hasil $98{,}5 \pm 2{,}2\%$ berada jauh di tengah rentang spesifikasi. Latihan: Hitung lebar pita pengaman jika digunakan risiko 2,5% satu sisi.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan CPOB/GMP industri farmasi secara menyeluruh. Sumber: ISO/IEC 17025:2017; Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 15.C (pita pengaman) dan Bab 14.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan ketidakpastian penimbangan bobot rata-rata 20 tablet dalam pelaporan mg/tablet.</p>
</details>
<details>
<summary><h3>D. Studi kasus metode standar kolaboratif: Menggunakan $s_R$ (ISO 21748)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan pernyataan presisi metode SNI/AOAC/ISO yang telah melalui uji kolaboratif resmi.</p>
<h4>Poin bahasan</h4><p>Langkah verifikasi kinerja lokal ($s_{r,\text{lab}}$ vs $s_{r,\text{SNI}}$ dan bias CRM); penggunaan $s_R$ sebagai taksiran awal $u_c$; penambahan komponen yang belum terwakili (mis. inhomogenitas sampel).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ringkas ISO 21748 bila tidak ada bias signifikan dan kondisi sama: $u_c(y) \approx s_R$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah matriks sampel rutin benar-benar tercantum pada ruang lingkup uji kolaboratif dokumen standar tersebut. Dokumentasikan seluruh perbandingan data verifikasi lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: SNI menyebutkan $r = 0{,}28$ mg/L ($s_r = r/2{,}8 = 0{,}10$ mg/L) dan $R = 0{,}84$ mg/L ($s_R = 0{,}30$ mg/L). Lab memperoleh $s_{r,\text{lab}} = 0{,}08 \le 0{,}10$ mg/L, sehingga $U = 2 \times 0{,}30 = 0{,}60$ mg/L sah digunakan sebagai taksiran awal. Latihan: Tentukan nilai $s_R$ jika SNI hanya mencantumkan batas reproduksibilitas $R = 1{,}4$%.</p>
<h4>Batas Cakupan</h4><p>Berlaku selama kinerja lab tetap dalam kendali metode standar. Sumber: ISO 21748:2017.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 10.C dengan contoh numerik konversi $r$ dan $R$.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai batas $R$ ($2{,}8 \cdot s_R$) langsung sebagai $u_c$ tanpa membagi $2{,}8$ terlebih dahulu.</p>
</details>
<details>
<summary><h3>E. Transisi dari estimasi awal ke pembaruan tahunan berbasis data QC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola siklus hidup anggaran ketidakpastian agar semakin akurat seiring bertambahnya data laboratorium.</p>
<h4>Poin bahasan</h4><p>Fase 1 (metode baru): gunakan bottom-up atau ISO 21748 ($s_R$); Fase 2 (1 tahun operasi): transisi ke Nordtest memakai data QC & PT aktual; evaluasi tren pergeseran $U$.</p>
<h4>Definisi &amp; notasi</h4><p>Evaluasi tahunan: bandingkan $U_{\text{baru}}$ terhadap $U_{\text{lama}}$ dan $U_{\text{target}}$. Jika selisih $>20\%$ relatif atau berubah kesesuaian terhadap target, lakukan pembaruan resmi dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan arsip versi lama untuk mempertahankan keterlacakan sertifikat hasil uji yang pernah diterbitkan pada tahun-tahun sebelumnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahun pertama $U$ awal dari $s_R$ adalah 12%. Setelah terkumpul 60 data QC dan 4 putaran PT, evaluasi Nordtest memberi $U = 9{,}2\%$. Dokumen diperbarui ke Rev.02 mulai tahun kedua. Latihan: Rancang tabel log revisi dokumen MU.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tata kelola berkelanjutan laboratorium uji. Sumber: ILAC-G17:01/2021; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh buku dengan perbaikan berkelanjutan pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menghapus berkas evaluasi ketidakpastian tahun lalu sehingga hasil uji lama kehilangan bukti pendukung.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Strategi Optimasi, Dokumentasi Terpadu, dan Daftar Periksa Kesiapan</h2></summary>
<p><em>Konteks bab:</em> Bab penutup menyatukan seluruh konsep evaluasi ketidakpastian pengukuran dan persyaratan ISO/IEC 17025 menjadi langkah kerja praktis yang dapat langsung diterapkan di laboratorium.</p>
<p><strong>Catatan:</strong> Jadikan bab ini panduan kerja cepat bagi penyelia teknis, manajer mutu, dan analis saat menyiapkan atau memperbarui ruang lingkup akreditasi.</p>
<details>
<summary><h3>A. Menggunakan diagram Pareto untuk optimasi biaya dan waktu lab</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprioritaskan perbaikan metode berdasarkan komponen ketidakpastian terbesar, bukan berdasarkan intuisi.</p>
<h4>Poin bahasan</h4><p>Matriks dampak vs biaya: mengganti pipet/buret, menambah ulangan sampel, memperbaiki persiapan matriks, atau meningkatkan kestabilan suhu ruang.</p>
<h4>Definisi &amp; notasi</h4><p>Jika sumber A menyumbang 80% varians, memotong $u_A$ sebesar setengah menurunkan $u_c$ sekitar 37%. Jika sumber B menyumbang 5% varians, menolkan $u_B$ hanya menurunkan $u_c$ sekitar 2,5%!</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur dampak simulasi di spreadsheet Kragten sebelum membeli peralatan baru. Pilih intervensi berbiaya terendah yang langsung menurunkan $U$ di bawah $U_{\text{target}}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Daripada membeli neraca mikro baru seharga ratusan juta, lab memperbaiki ketidaktelitian pipet dan menambah ulangan pembacaan sampel yang terbukti menyumbang 85% varians. Latihan: Hitung persentase penurunan $u_c$ jika komponen 64% varians ditekan separuhnya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada efisiensi teknis dan ekonomis laboratorium. Sumber: Eurachem/CITAC QUAM, 2012.</p>
<h4>Keterkaitan</h4><p>Merujuk kembali ke analisis Pareto pada Bab 7.E.</p>
<h4>Kesalahan umum</h4><p>Membeli instrumen mahal untuk menekan komponen yang kontribusinya di bawah 5% varians total.</p>
</details>
<details>
<summary><h3>B. Menyusun SOP Evaluasi Ketidakpastian Pengukuran internal lab</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang kerangka prosedur kerja standar (SOP/IK) yang ringkas, konsisten, dan memenuhi tuntutan ISO/IEC 17025.</p>
<h4>Poin bahasan</h4><p>Struktur minimal SOP: tujuan & lingkup, definisi (mengacu VIM/GUM), tanggung jawab, pilihan pendekatan (GUM/Kragten, Nordtest, ISO 21748), format pelaporan, jadwal tinjauan ulang, dan arsip.</p>
<h4>Definisi &amp; notasi</h4><p>Standarisasi internal memastikan setiap analis menghasilkan anggaran MU yang setara dan tidak bergantung pada gaya pribadi masing-masing.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan lampiran contoh formulir kosong 1 halaman dan referensi tautan ke spreadsheet induk terkunci agar SOP langsung operasional.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dokumen `SOP-TEKNIS-07` menetapkan aturan baku bahwa semua metode spektrum/kromatografi multi-analit memakai pendekatan Nordtest, sementara titrasi dan gravimetri memakai Kragten. Latihan: Tulis daftar isi SOP evaluasi MU untuk laboratorium Anda.</p>
<h4>Batas Cakupan</h4><p>Disesuaikan dengan ukuran dan kompleksitas masing-masing laboratorium. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan dokumentasi bagi Bab 16.C.</p>
<h4>Kesalahan umum</h4><p>Menyalin seluruh isi buku panduan GUM ke dalam SOP sehingga terlalu tebal dan tidak pernah dibaca analis.</p>
</details>
<details>
<summary><h3>C. Pelatihan analis dan uji kompetensi pembacaan ketidakpastian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun budaya metrologi di antara staf laboratorium agar ketidakpastian dipahami sebagai alat bantu kerja.</p>
<h4>Poin bahasan</h4><p>Kompetensi minimum analis: memahami arti $U$, tahu cara mengekstrak $u$ dari sertifikat, mampu menjalankan spreadsheet terkunci, dan tahu kapan melapor hasil abu-abu kepada penyelia.</p>
<h4>Definisi &amp; notasi</h4><p>Otorisasi personel (klausul 6.2.6): hanya personel yang terbukti kompeten yang boleh menyetujui laporan yang memuat ketidakpastian atau pernyataan kesesuaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Laksanakan sesi latihan studi kasus nyata sekali setahun (mis. menghitung ulang 1 contoh titrasi dan 1 contoh Nordtest) lalu simpan catatannya di berkas kompetensi personel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Analis baru diberi 1 set data QC buta dan diminta mengidentifikasi mengapa skor $E_n$ tampak lulus padahal biasnya besar. Latihan: Susun 3 pertanyaan wawancara kompetensi teknis seputar ketidakpastian.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada aspek teknis pelatihan internal. Sumber: ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Melengkapi klausul 6.2 pada Bab 14.B.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan seluruh pemahaman ketidakpastian kepada satu orang manajer mutu sehingga lab lumpuh saat orang tersebut berpindah tugas.</p>
</details>
<details>
<summary><h3>D. Daftar periksa audit mandiri sebelum asesmen akreditasi KAN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan checklist akhir 10 butir untuk memastikan seluruh ruang lingkup siap diuji asesor.</p>
<h4>Poin bahasan</h4><p>Verifikasi 10 poin: measurand jelas, model/pendekatan sesuai, tidak ada double counting, sertifikat tertelusur aktif, suhu diperhitungkan, bias/recovery ditangani, $k$ & pembulatan tepat, aturan keputusan disepakati, spreadsheet terverifikasi, dan jadwal revisi berjalan.</p>
<h4>Definisi &amp; notasi</h4><p>Status Kesiapan: "Siap" hanya jika seluruh 10 butir memiliki bukti rekaman nyata (bukan rencana di masa depan).</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa ini 1 bulan sebelum asesmen awal atau survailen tahunan. Perbaiki setiap celah dalam waktu 2 minggu dan verifikasi ulang lewat audit internal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Saat audit mandiri terdeteksi 2 parameter belum mencantumkan kalimat aturan keputusan di draf Sertifikat Hasil Uji, perbaikan dapat diselesaikan sebelum asesor tiba. Latihan: Lakukan simulasi penilaian 10 butir pada satu parameter di tempat kerja/studi Anda.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa praktis pendamping dokumen resmi KAN. Sumber: ISO/IEC 17025:2017; ILAC-G17:01/2021.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1 hingga Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menunda pemeriksaan kelengkapan bukti rekaman hingga malam sebelum kunjungan asesor.</p>
</details>
<details>
<summary><h3>E. Peta jalan menuju kemometrika dan kontrol mutu analitik lanjutan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan ketidakpastian pengukuran satu-variabel (univariat) dengan tantangan data instrumen modern multivariat.</p>
<h4>Poin bahasan</h4><p>Gambaran singkat tantangan ketidakpastian prediksi pada model kemometrika (PCA, PLS, machine learning); hubungan dengan Buku 26 dan Buku 29.</p>
<h4>Definisi &amp; notasi</h4><p>Pada model multivariat, ketidakpastian prediksi dipengaruhi jarak sampel terhadap domain pelatihan (leverage/Hotelling $T^2$ dan residual $Q$) serta error kalibrasi silang (RMSEP).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetap pegang prinsip dasar buku ini: setiap angka prediksi harus selalu didampingi indikator keraguan dan ruang lingkup keberlakuan yang tervalidasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi kadar protein jagung dengan spektroskopi NIR + PLS wajib melaporkan estimasi rentang kesalahan (mis. $\pm 2\times\text{RMSEP}$) dan menolak sampel yang berada di luar domain kalibrasi. Latihan: Bandingkan konsep $U$ univariat dengan rentang prediksi pada model kemometrika.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mendalam machine learning analitik dilanjutkan langsung pada Buku 29. Sumber: Eurachem/CITAC QUAM, 2012; ISO/IEC 17025:2017.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan alami dari Buku 28 menuju Buku 29 dalam rumpun Instrumentasi Analitik dan Kemometrika.</p>
<h4>Kesalahan umum</h4><p>Melaporkan prediksi model NIR/ML sebagai angka pasti tanpa menyatakan galat prediksi dan status outlier sampel.</p>
</details>
</details>
