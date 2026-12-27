<h1>MSA dan Gage R&amp;R: Ketika Alat Ukur Berbohong</h1>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &middot; Cabang 06 (Teknik Produksi dan Manufaktur) &middot; Rumpun: Metrologi dan Inspeksi Teknik &middot; Kode: Blueprint Buku 29 (v1).</p>

<p><strong>Batas Cakupan:</strong> Measurement System Analysis (MSA) berdasarkan AIAG MSA edisi ke-4 (2010), ASTM E2782-24, JCGM 100:2008 (GUM), dan pendekatan EMP III (Wheeler, 2006): variasi sistem pengukuran, resolusi dan diskriminasi (<em>ndc</em>), bias, linearitas, stabilitas, studi Gage R&amp;R (<em>Average &amp; Range</em>, ANOVA, <em>crossed</em>, <em>nested</em>, dan destruktif), <em>Attribute Agreement Study</em> (Kappa, efektivitas, <em>miss rate</em>, <em>false alarm rate</em>), dampak GRR terhadap kapabilitas proses dan <em>guard banding</em>, kriteria penerimaan (<code>%GRR</code>, <code>%StudyVar</code>, <code>%Tolerance</code>), perbandingan AIAG vs EMP III, serta strategi penjadwalan ulang MSA dan audit sistem ukur. <strong>Tidak</strong> membahas perancangan peta kendali SPC dari nol (milik Buku 54), <strong>tidak</strong> membahas desain eksperimen DoE penuh (milik Buku 56), <strong>tidak</strong> membahas teori statistik umum (milik Bidang 01 Matematika &mdash; rumpun Statistika), <strong>tidak</strong> membahas penurunan ketidakpastian matematis GUM penuh untuk laboratorium kalibrasi (milik Buku 23), dan <strong>tidak</strong> membahas pemrograman CMM 3D (milik Buku 28).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li><strong>[S1]</strong> Automotive Industry Action Group (AIAG). (2010). <em>Measurement Systems Analysis (MSA) Reference Manual</em> (ed. ke-4). Chrysler Group LLC, Ford Motor Company, dan General Motors Corporation. ISBN 978-1-60-534211-5.</li>
<li><strong>[S2]</strong> ASTM International. (2024). <em>ASTM E2782-24: Standard Guide for Measurement Systems Analysis (MSA)</em>. DOI: 10.1520/E2782-24.</li>
<li><strong>[S3]</strong> Joint Committee for Guides in Metrology (JCGM). (2008). <em>Evaluation of Measurement Data &mdash; Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008)</em> (termasuk Amandemen 1:2026 tentang non-linearitas). BIPM. DOI: 10.59161/JCGM100-2008E.</li>
<li><strong>[S4]</strong> Wheeler, D. J. (2006). <em>EMP III: Evaluating the Measurement Process &amp; Using Imperfect Data</em>. SPC Press. ISBN 978-0-945320-67-8.</li>
</ul>

<h2>Daftar Bab Buku 29</h2>

<details>
<summary><h2>Bab 1: Fondasi Variasi dan Sistem Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan kerangka dasar mengapa angka ukur tidak pernah identik dengan nilai sejati benda kerja dan bagaimana variasi total terpecah menjadi variasi proses serta variasi sistem ukur.</p>
  <details>
  <summary><h3>A. Anatomi Proses Pengukuran (SWIPE)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anatomi proses pengukuran (swipe) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi enam komponen sistem pengukuran—standar, benda kerja, instrumen, personel, prosedur, dan lingkungan—yang membentuk rantai kesalahan baca.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi SWIPE (Standard, Workpiece, Instrument, Person/Procedure, Environment); pemisahan kesalahan acak dan sistematik; pemetaan aliran data dari kontak sensor hingga pencatatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi nilai terukur x_ij = mu_i + e_ij; nilai acuan y_ref; kesalahan baca e = x - y_ref; variasi total sigma_total^2 = sigma_part^2 + sigma_ms^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inventarisasi tiap elemen SWIPE untuk satu karakteristik dimensi (mis. diameter poros 20,00 mm); catat sumber gangguan dominan dan tentukan apakah bersifat lokasi atau sebaran [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran diameter poros pompa menunjukkan sigma_part = 0,040 mm dan sigma_ms = 0,030 mm sehingga sigma_total = akar(0,040^2 + 0,030^2) = 0,050 mm; artinya 36% variansi total berasal dari sistem ukur. Latihan: hitung sigma_total bila sigma_part = 0,024 mm dan sigma_ms = 0,010 mm. Kunci: akar(0,000576 + 0,000100) = 0,026 mm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada klasifikasi komponen sistem pengukuran manufaktur; tidak membahas kalibrasi primer SI.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi analisis resolusi (Bab 2) dan studi bias/linearitas (Bab 3).</p>
  </details>
  <details>
  <summary><h3>B. Sumber Variasi Lokasi vs Variasi Sebaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sumber variasi lokasi vs variasi sebaran dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas pergeseran nilai rata-rata (lokasi) terhadap pelebaran distribusi (sebaran) pada data hasil ukur industri.</p>
  <h4>Poin bahasan</h4><p>Bias, stabilitas, dan linearitas sebagai komponen lokasi; keterulangan (repeatability/EV) dan ketertiruan (reproducibility/AV) sebagai komponen sebaran; diagnosis awal pola data.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokasi diukur oleh d_bar = x_bar - y_ref; sebaran diukur oleh simpangan baku sigma_EV dan sigma_AV; variansi sistem ukur sigma_ms^2 = sigma_EV^2 + sigma_AV^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot sebaran residual e terhadap nomor pembacaan dan nilai acuan; kelompokkan temuan menjadi koreksi lokasi (offset/kalibrasi) atau reduksi sebaran (instrumen/metode) [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mikrometer memiliki EV = 0,004 mm, AV = 0,003 mm, dan bias +0,015 mm. Komponen sebaran GRR = akar(0,004^2 + 0,003^2) = 0,005 mm, sedangkan offset lokasi +0,015 mm mendominasi galat. Latihan: jika EV = 0,006 mm dan AV = 0,008 mm, hitung GRR. Kunci: 0,010 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penurunan rumus ketidakpastian tipe B lengkap [S3].</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan Bab 3 (lokasi) dan Bab 4–9 (sebaran).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Alat Terkalibrasi Tetap Bisa Berbohong</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengapa alat terkalibrasi tetap bisa berbohong dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kesenjangan antara sertifikat kalibrasi laboratorium (lingkungan ideal) dan performa aktual sistem ukur di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Kondisi referensi 20 derajat C vs lantai pabrik; variasi gaya tekan operator; kekakuan pencekam dan keausan anvil; distorsi termal benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi termal dL = L * alpha * dT; contoh baja alpha = 11,5 x 10^-6 /derajat C; beda suhu dT (derajat C); kesalahan akibat suhu tidak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pergeseran dimensi akibat beda suhu antara ruang kalibrasi dan lini mesin; bandingkan terhadap toleransi gambar teknik sebelum menyalahkan operator [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja sepanjang L = 200 mm diukur pada dT = +10 derajat C di atas 20 derajat C: dL = 200 * 11,5e-6 * 10 = 0,023 mm. Jika toleransi ±0,020 mm, ekspansi termal sendiri sudah melampaui batas. Latihan: hitung dL untuk L = 100 mm pada dT = +5 derajat C. Kunci: 0,0115 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau faktor termal linear orde satu; tidak membahas analisis elemen hingga termomekanik.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 13 (lingkungan dan stabilitas) serta Buku 23.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Pengukuran Replikatif vs Non-Replikatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep pengukuran replikatif vs non-replikatif dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah jenis pengukuran berdasarkan apakah benda kerja berubah atau rusak saat diukur sehingga menentukan desain studi MSA yang sah.</p>
  <h4>Poin bahasan</h4><p>Sistem replikatif (dimensi nondestruktif); sistem destruktif (uji tarik, torsi patah, las); sistem dinamis berubah terhadap waktu (suhu leleh, viskositas).</p>
  <h4>Definisi &amp; notasi</h4><p>Variansi antar-benda sigma_p^2; asumsi homogenitas batch pada uji destruktif; indeks perbandingan R_rep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan: (1) apakah benda dapat diukur ulang tanpa perubahan? Jika ya gunakan crossed GRR; jika tidak gunakan nested atau metode batch homogen [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kuat tarik baut mematahkan spesimen sehingga satu baut hanya memberi 1 data; gunakan 10 lot berisi 3 baut identik per operator dalam studi nested. Latihan: sebutkan desain yang tepat untuk uji ketebalan pelapisan nondestruktif. Kunci: crossed GRR.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur uji tarik ASTM E8 secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan desain di Bab 6 (crossed) dan Bab 10 (nested/destruktif).</p>
  </details>
  <details>
  <summary><h3>E. Hirarki Standar MSA: AIAG, ASTM E2782, dan EMP III</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hirarki standar msa: aiag, astm e2782, dan emp iii dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ruang lingkup dan filosofi metrik antara manual industri otomotif AIAG MSA-4, panduan ASTM E2782-24, dan pendekatan EMP III Wheeler.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pengali 6,0 vs 5,15; rasio %GRR berbasis standar deviasi vs proporsi variansi (R^2 / ICC) dalam EMP III; posisi GUM JCGM 100:2008.</p>
  <h4>Definisi &amp; notasi</h4><p>ICC = sigma_part^2 / sigma_total^2; %StudyVar = 100 * (sigma_GRR / sigma_total); hubungan %StudyVar^2 + ICC*100^2 = 100^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan nilai %GRR StudyVar ke proporsi variansi (%Kontribusi) agar tidak terjadi salah tafsir manajerial mengenai dampak alat ukur [S1][S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika %StudyVar = 30%, maka kontribusi variansi sebenarnya hanya 0,30^2 = 9,0% sementara 91,0% variasi adalah produk asli. Latihan: hitung kontribusi variansi untuk %StudyVar = 10%. Kunci: 1,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman sektoral medis FDA atau kedirgantaraan AS9100.</p>
  <h4>Keterkaitan</h4><p>Dirujuk kembali secara mendalam pada Bab 12 (perbandingan AIAG vs EMP III).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Resolusi, Diskriminasi, dan Kategori Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat kelayakan pertama sebelum melakukan studi MSA: apakah instrumen memiliki resolusi yang cukup halus untuk membedakan variasi benda kerja.</p>
  <details>
  <summary><h3>A. Aturan Sepuluh (Rule of Ten) dan Daya Pisah Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aturan sepuluh (rule of ten) dan daya pisah instrumen dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan resolusi minimum 1/10 toleransi dan 1/10 variasi proses sebelum menjalankan eksperimen Gage R&amp;R.</p>
  <h4>Poin bahasan</h4><p>Resolusi (least count, d_res); beda resolusi skala vs akurasi efektif; dampak pembulatan terhadap estimasi rentang R_bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat toleransi: d_res ≤ T / 10; syarat variasi proses: d_res ≤ 0,1 * (6 * sigma_p); jumlah nilai unik pada rentang kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa spesifikasi instrumen terhadap toleransi T gambar teknik; bila melanggar, hentikan studi GRR dan tingkatkan resolusi alat terlebih dahulu [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Toleransi diameter pin adalah T = 0,10 mm sehingga resolusi maksimum yang diizinkan d_res ≤ 0,01 mm. Jangka sorong 0,02 mm gagal memenuhi syarat. Latihan: hitung d_res maksimum untuk toleransi T = 0,05 mm. Kunci: 0,005 mm.</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis ini tidak berlaku langsung pada pengukuran atribut biner lulus/gagal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung sebelum pengumpulan data Gage R&amp;R di Bab 5–7.</p>
  </details>
  <details>
  <summary><h3>B. Number of Distinct Categories (ndc)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada number of distinct categories (ndc) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan metrik ndc sebagai ukuran kemampuan sistem ukur membagi variasi produk ke dalam kelompok tak bertumpuk.</p>
  <h4>Poin bahasan</h4><p>Definisi interval kepercayaan 97% dalam AIAG MSA-4; ambang minimum ndc ≥ 5; perbedaan antara ndc berbasis studi dan berbasis data historis.</p>
  <h4>Definisi &amp; notasi</h4><p>ndc = floor(1,41 * sigma_part / sigma_GRR); nilai dibulatkan ke bawah ke bilangan bulat terdekat sesuai konvensi AIAG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan estimasi sigma_part dan sigma_GRR dari tabel ANOVA atau Xbar-R ke rumus ndc; jika ndc kurang dari 5 nyatakan resolusi diskriminasi tidak memadai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sigma_part = 0,040 mm dan sigma_GRR = 0,010 mm, maka ndc = floor(1,41 * 4,0) = floor(5,64) = 5 (batas minimum lulus). Latihan: hitung ndc bila sigma_part = 0,030 mm dan sigma_GRR = 0,015 mm. Kunci: floor(2,82) = 2 (tidak memadai).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan resolusi fisik skala instrumen.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama %GRR pada kriteria penerimaan Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Gejala Diskriminasi Buruk pada Peta Rentang (R-Chart)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada gejala diskriminasi buruk pada peta rentang (r-chart) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kurangnya resolusi instrumen langsung dari pola berundak dan banyaknya nilai rentang nol pada peta R studi Gage R&amp;R.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis AIAG: lebih dari 25% nilai rentang sama dengan nol atau jumlah nilai rentang berbeda ≤ 3 menandakan diskriminasi tidak cukup.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase nol P_0 = (n_R0 / n_total) * 100%; nilai unik k_unik pada kumpulan R_i; ambang P_0 ≤ 25%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi R = 0 pada tabel uji ulang; jika melebihi seperempat total subgrup atau hanya ada 1–2 tingkat rentang, catat kegagalan resolusi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 30 subgrup (10 benda x 3 operator), ditemukan 12 subgrup memiliki R = 0. Maka P_0 = (12/30) * 100% = 40% (> 25%), bukti kuat instrumen terlalu kasar. Latihan: hitung P_0 bila 6 dari 30 subgrup bernilai R = 0. Kunci: 20% (aman).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi keterbatasan pembulatan skala, bukan bias.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali R-chart sebelum analisis ANOVA di Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Efek Pembulatan (Truncation) terhadap Estimasi Variansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada efek pembulatan (truncation) terhadap estimasi variansi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana pembulatan bacaan oleh alat digital atau operator menyembunyikan variasi kecil dan mendistorsi simpangan baku.</p>
  <h4>Poin bahasan</h4><p>Model galat kuantisasi seragam; variansi kuantisasi sigma_q^2 = d_res^2 / 12; bias bawah (underestimation) pada keterulangan.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_q = d_res / akar(12) ≈ 0,2887 * d_res; perbandingan sigma_q terhadap sigma_EV sejati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi ketidakpastian resolusi menggunakan distribusi segiempat sebelum membandingkan variansi instrumen berbeda [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Timbangan digital beresolusi d_res = 0,1 g memiliki simpangan baku kuantisasi sigma_q = 0,1 / 3,4641 = 0,0289 g. Latihan: hitung sigma_q untuk mikrometer 0,001 mm. Kunci: 0,000289 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan galat kuantisasi terdistribusi seragam tanpa bias sistematik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan resolusi Bab 2 dengan anggaran ketidakpastian GUM (Buku 23).</p>
  </details>
  <details>
  <summary><h3>E. Strategi Pemulihan Data Saat Resolusi Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi pemulihan data saat resolusi terbatas dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan rekayasa ketika alat beresolusi tinggi belum tersedia secara ekonomis di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan pengulangan rata-rata n bacaan (standard error reduction); seleksi fitur terukur; dokumentasi pembatasan penerimaan sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku rata-rata sigma_mean = sigma_EV / akar(n); syarat tambahan untuk menstabilkan estimasi lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit biaya-manfaat antara mengganti instrumen vs mengambil rata-rata 3–4 pembacaan berulang per spesimen, serta verifikasi ulang ndc [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sigma_EV = 0,012 mm, pengambilan n = 4 bacaan menurunkan simpangan baku rata-rata menjadi 0,012 / akar(4) = 0,006 mm. Latihan: hitung n minimum agar sigma_mean = sigma_EV / 3. Kunci: n = 9.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan rata-rata tidak mampu memperbaiki bias tetap atau keterbatasan digit tampilan yang terus mengembalikan nilai nol identik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke strategi perbaikan sistem ukur Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bias, Linearitas, dan Stabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga karakter lokasi sistem pengukuran: ketepatan rata-rata terhadap nilai acuan (bias), konsistensi bias di seluruh rentang ukur (linearitas), dan kestabilan bias seiring waktu (stabilitas).</p>
  <details>
  <summary><h3>A. Studi Bias terhadap Nilai Acuan Terketelusur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi bias terhadap nilai acuan terketelusur dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dan menguji signifikansi statistik selisih antara rata-rata pembacaan instrumen dan nilai acuan standar terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Syarat nilai acuan (master/gauge block); jumlah pengulangan n ≥ 10 pada satu nilai acuan; uji-t satu sampel terhadap nol.</p>
  <h4>Definisi &amp; notasi</h4><p>d_i = x_i - y_ref; bias = d_bar; sigma_r = s_d; statistik t = |bias| / (sigma_r / akar(n)); bias tidak signifikan jika interval kepercayaan 95% memuat nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil n = 10–15 bacaan pada benda standar oleh satu operator kompeten; hitung bias, s_d, dan rentang kepercayaan 95% dengan nilai t_kritis [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gauge block y_ref = 10,000 mm, n = 10 bacaan memberi x_bar = 10,006 mm dan s_d = 0,008 mm. Bias = +0,006 mm; SE = 0,008/akar(10) = 0,00253 mm; t = 2,37 (> t_0,025;9 = 2,262), sehingga bias signifikan secara statistik. Latihan: hitung %bias terhadap toleransi T = 0,200 mm. Kunci: 3,0%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi satu titik rentang; tidak membuktikan keseragaman di seluruh skala.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke banyak titik rentang pada subbab linearitas (Bab 3/C).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Rasio Bias terhadap Toleransi dan Koreksi Offset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis rasio bias terhadap toleransi dan koreksi offset dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah bias yang signifikan secara statistik juga signifikan secara rekayasa dan menentukan kapan offset perlu dikoreksi.</p>
  <h4>Poin bahasan</h4><p>Ambang praktis %Bias terhadap toleransi atau EV; perbedaan koreksi perangkat lunak vs penyetelan nol mekanis; risiko over-adjustment.</p>
  <h4>Definisi &amp; notasi</h4><p>%Bias = (|bias| / T) * 100%; rasio bias terhadap keterulangan R_b = |bias| / sigma_EV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan %Bias terhadap batas rekayasa (umumnya ≤ 5%–10% sesuai kekritisan produk); jika besar, periksa kerusakan fisik sebelum mengubah offset digital [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bias +0,004 mm pada toleransi T = 0,400 mm menghasilkan %Bias = 1,0% yang sering kali dapat diterima secara praktis meski signifikan pada uji-t sampel besar. Latihan: hitung %Bias bila bias = -0,012 mm dan T = 0,100 mm. Kunci: 12,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur kalibrasi bersertifikat ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan keputusan penerimaan dan guard banding di Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Studi Linearitas di Seluruh Rentang Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi linearitas di seluruh rentang operasi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah bias berubah secara proporsional atau acak ketika besaran yang diukur bergerak dari nilai minimum ke maksimum rentang kerja.</p>
  <h4>Poin bahasan</h4><p>Minimal g = 5 nilai acuan yang menutupi rentang operasi; m = 10–12 bacaan per titik; regresi linear sederhana bias terhadap nilai acuan y_ref.</p>
  <h4>Definisi &amp; notasi</h4><p>Model bias_i = b_0 + b_1 * y_ref + e; linearitas = |b_1| * PV (Process Variation); %Linearitas = (linearitas / PV) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot bias terhadap y_ref, fit regresi kuadrat terkecil untuk b_0 dan b_1, lalu evaluasi R^2 dan apakah garis y = 0 berada di dalam pita kepercayaan 95% [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Regresi menghasilkan kemiringan b_1 = 0,015 dan variasi proses PV = 0,80 mm. Linearitas = 0,015 * 0,80 = 0,012 mm; %Linearitas = (0,012 / 0,80) * 100% = 1,5%. Latihan: hitung linearitas jika b_1 = -0,025 dan PV = 1,20 mm. Kunci: 0,030 mm (2,5%).</p>
  <h4>Batas Cakupan</h4><p>Model linear orde satu tidak menangkap kelengkungan non-linear tipe parabola tanpa transformasi.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi asumsi skala proporsional sebelum studi Gage R&amp;R di Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Studi Stabilitas (Drift) terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi stabilitas (drift) terhadap waktu dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau perubahan rata-rata hasil ukur pada satu standar acuan selama periode hari atau minggu untuk menangkap pergeseran kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Pengambilan n = 3–5 bacaan per periode (mis. tiap shift/hari) selama k = 20–25 subgrup; penggunaan peta kendali Xbar-R untuk stabilitas alat.</p>
  <h4>Definisi &amp; notasi</h4><p>UCL_X = X_dbar + A_2 * R_bar; LCL_X = X_dbar - A_2 * R_bar; untuk n = 5 nilai A_2 = 0,577; selisih drift = X_bar_akhir - X_bar_awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot Xbar dan R secara kronologis; periksa titik di luar batas kendali atau tren monoton 6+ titik berturut-turut sebagai indikator keausan atau drift termal [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5 dengan X_dbar = 50,000 mm dan R_bar = 0,008 mm, UCL_X = 50,000 + 0,577*0,008 = 50,0046 mm dan LCL_X = 49,9954 mm. Latihan: hitung UCL_X jika R_bar = 0,010 mm. Kunci: 50,00577 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aturan lengkap SPC untuk proses produksi (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menentukan interval kalibrasi ulang dan jadwal MSA berkala di Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Kegagalan Lokasi terhadap Studi Gage R&amp;R</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak kegagalan lokasi terhadap studi gage r&amp;r dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa studi Gage R&amp;R yang dilakukan pada alat ber-bias atau tidak stabil dapat memberikan kesimpulan keliru.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas antara presisi (Gage R&amp;R) dan akurasi (bias/linearitas); efek drift yang membengkakkan komponen reproduksibilitas (AV).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat kuadrat rata-rata MSE_ukur = bias^2 + sigma_GRR^2; akar RMSE_ukur = akar(bias^2 + sigma_GRR^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan studi bias, linearitas, dan stabilitas dijalankan dan lulus lebih dulu sebelum menginvestasikan waktu pada studi 3 operator x 10 benda kerja [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Alat dengan sigma_GRR = 0,006 mm namun memiliki bias = 0,008 mm memberi RMSE_ukur = akar(0,006^2 + 0,008^2) = 0,010 mm—kesalahan total 67% lebih besar dari GRR semata. Latihan: hitung RMSE_ukur untuk bias = 0,005 mm dan sigma_GRR = 0,012 mm. Kunci: 0,013 mm.</p>
  <h4>Batas Cakupan</h4><p>Persamaan MSE mengasumsikan bias konstan dan independen dari variasi acak.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang masuk ke Bab 4 (perencanaan studi GRR).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perencanaan dan Desain Eksperimen Gage R&amp;R</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci bagaimana memilih benda kerja, operator, urutan acak, dan protokol buta (blind measurement) agar studi Gage R&amp;R mencerminkan kondisi produksi sejati.</p>
  <details>
  <summary><h3>A. Seleksi Benda Kerja yang Mewakili Variasi Proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada seleksi benda kerja yang mewakili variasi proses dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan cara mengambil 10 sampel benda kerja agar rentang variasi sampel merepresentasikan variasi proses produksi aktual.</p>
  <h4>Poin bahasan</h4><p>Kesalahan fatal memilih 10 benda terlalu seragam; strategi stratified sampling dari rentang operasi; kapan menggunakan toleransi vs variasi proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Total sampel k = 10 benda kerja (standar AIAG); estimasi PV = 6 * sigma_part; dampak penyempitan sampel terhadap %StudyVar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik sampel dari berbagai lot/rongga cetakan/waktu produksi sehingga mencakup ujung bawah, tengah, dan ujung atas distribusi produksi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika variasi proses sebenarnya sigma_p = 0,050 mm tetapi sampel hanya memiliki sigma_p_sampel = 0,015 mm, %StudyVar untuk sigma_GRR = 0,010 mm melompat dari 19,6% menjadi 55,5%. Latihan: hitung %StudyVar untuk sigma_GRR = 0,010 mm dan sigma_p = 0,050 mm. Kunci: 100 * 0,010 / akar(0,010^2 + 0,050^2) = 19,6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik sampling penerimaan lot atribut ISO 2859-1 (milik Buku 30).</p>
  <h4>Keterkaitan</h4><p>Prasyarat validitas estimasi sigma_part pada Bab 6 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Operator, Pelatihan, dan Pengukuran Buta</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan operator, pelatihan, dan pengukuran buta dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penunjukan operator dan prosedur pengacakan identitas sampel agar operator tidak mengingat hasil pembacaan sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Minimal 2–3 operator yang rutin memakai alat di lantai kerja; penghapusan bias memori; pengkodean acak benda kerja oleh koordinator studi.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks desain standar: k = 10 benda x m = 3 operator x r = 3 ulangan = 90 data bacaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label nomor rahasia hanya diketahui fasilitator; acak urutan penyajian di tiap putaran sehingga operator mengukur tanpa melihat data putaran sebelumnya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Studi dengan 3 operator x 10 benda x 3 ulangan menghasilkan N = 90 pengamatan dengan 60 derajat bebas galat dalam-sel. Latihan: hitung N untuk 2 operator x 10 benda x 2 ulangan. Kunci: 40 pengamatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila hanya ada satu sistem otomatis tanpa intervensi manusia (gunakan studi R/keterulangan).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dataset bersih untuk perhitungan Bab 6 (Xbar-R) dan Bab 7 (ANOVA).</p>
  </details>
  <details>
  <summary><h3>C. Pengacakan Urutan (Randomization) untuk Menangkal Drift</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengacakan urutan (randomization) untuk menangkal drift dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pengacakan penuh pada urutan pengukuran untuk mencegah konfounding antara efek operator dan pergeseran suhu atau kelelahan.</p>
  <h4>Poin bahasan</h4><p>Risiko run berurutan (Operator A pagi, B siang, C sore); penggunaan blok acak; pencatatan waktu dan suhu ruang selama studi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah permutasi urutan per putaran k! = 10! = 3.628.800 kemungkinan; pembatasan praktis blok acak terstrata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel urutan acak dengan fungsi random sebelum studi dimulai dan catat deviasi pelaksanaan aktual di lapangan [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa pengacakan, suhu bengkel naik 4 derajat C antara sesi Operator A dan Operator C sehingga ekspansi termal 0,010 mm terbaca sebagai perbedaan keterampilan operator (AV). Latihan: sebutkan dampak suhu terhadap komponen AV. Kunci: AV membengkak secara semu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pengendalian lingkungan laboratorium.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemisahan efek AV vs EV di Bab 6 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran Sampel Minimum dan Presisi Estimasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ukuran sampel minimum dan presisi estimasi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tradeoff antara jumlah benda (k), operator (m), dan ulangan (r) terhadap lebar interval kepercayaan komponen variansi.</p>
  <h4>Poin bahasan</h4><p>Mengapa menambah benda kerja k sering lebih efektif daripada menambah ulangan r untuk menstabilkan estimasi %StudyVar; derajat bebas galat.</p>
  <h4>Definisi &amp; notasi</h4><p>df_repeatability = k * m * (r - 1); df_part = k - 1; rekomendasi praktis k ≥ 10, m = 3, r = 2 atau 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketersediaan waktu mesin dan tenaga kerja; bila anggaran uji terbatas, pertahankan k ≥ 10 dan turunkan r dari 3 ke 2 [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada k = 10, m = 3, r = 3 diperoleh df_EV = 10*3*(3-1) = 60. Jika k diturunkan menjadi 5 dan r dinaikkan menjadi 6, df_EV = 75 tetapi df_part anjlok dari 9 menjadi 4 sehingga estimasi PV sangat labil. Latihan: hitung df_EV untuk k = 10, m = 3, r = 2. Kunci: 30.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rumus power eksak non-sentral distribusi F.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan desain cepat di Bab 8 (Gage R&amp;R khusus/ekonomis).</p>
  </details>
  <details>
  <summary><h3>E. Checklist Kesiapan Pra-Studi dan Form Pengumpulan Data</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada checklist kesiapan pra-studi dan form pengumpulan data dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa operasional sebelum studi dimulai agar tidak ada data cacat yang memaksa pengulangan mahal.</p>
  <h4>Poin bahasan</h4><p>Verifikasi status kalibrasi aktif, kebersihan permukaan benda kerja, stabilisasi suhu (soaking time), penomoran tersembunyi, dan format lembar pencatatan digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu perendaman termal t_soak disesuaikan massa benda kerja (mis. 30–60 menit di ruang ukur); verifikasi resolusi d_res ≤ T/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formulir terstandar berkolom: ID_Urutan, Putaran, Kode_Benda, Operator, Nilai_Ukur, Suhu, Catatan_Anomali; lakukan validasi rentang instan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 12 kasus studi ulang Gage R&amp;R di pabrik permesinan, 8 di antaranya dipicu oleh debu/burr pada datum benda atau perubahan suhu antar-shift saat data tidak diacak. Latihan: sebutkan dua item wajib pra-studi sebelum mengambil data pertama. Kunci: verifikasi resolusi/kalibrasi dan kebersihan permukaan/stabilisasi termal.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa tidak mencakup perancangan fixture khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap persiapan sebelum eksekusi perhitungan di Bab 5–7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Komponen Gage R&amp;R: Repeatability dan Reproducibility</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai makna fisik dan statistik dari dua pilar utama presisi: Repeatability (variasi peralatan/EV) dan Reproducibility (variasi penilai/AV).</p>
  <details>
  <summary><h3>A. Repeatability (Equipment Variation / EV)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada repeatability (equipment variation / ev) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa konsisten instrumen menghasilkan angka identik saat operator yang sama mengukur benda yang sama berulang kali.</p>
  <h4>Poin bahasan</h4><p>Penyebab fisik EV: kelonggaran mekanis (backlash), gesekan spindel, variasi gaya kontak, noise elektronik sensor, dan kekakuan fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_EV = R_dbar / d_2* (pada metode Xbar-R) atau akar(MS_error) (pada metode ANOVA); EV = 6 * sigma_EV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data per benda dan operator, hitung rentang ulangan R, lalu konversi ke simpangan baku menggunakan konstanta d_2* sesuai jumlah ulangan r [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 3 ulangan dan k*m = 30 subgrup, nilai d_2* ≈ 1,693. Jika R_dbar = 0,017 mm, maka sigma_EV = 0,017 / 1,693 = 0,0100 mm dan EV = 0,0602 mm. Latihan: hitung sigma_EV jika R_dbar = 0,034 mm pada d_2* = 1,693. Kunci: 0,0201 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan variasi acak dalam-sel homogen di seluruh benda kerja.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama AV untuk membentuk GRR pada Bab 5/C.</p>
  </details>
  <details>
  <summary><h3>B. Reproducibility (Appraiser Variation / AV)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada reproducibility (appraiser variation / av) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur variasi tambahan akibat perbedaan cara kerja, interpretasi garis skala, atau tekanan tangan antar-operator berbeda.</p>
  <h4>Poin bahasan</h4><p>Penyebab fisik AV: tidak adanya SOP tertulis, perbedaan posisi pemasangan benda, sudut pandang baca (paralaks), dan kekuatan genggaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Xbar-R: sigma_AV = akar( max(0, (X_diff / d_2*)^2 - (sigma_EV^2 / (k * r))) ); nilai AV = 6 * sigma_AV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata tiap operator X_bar_A, X_bar_B, X_bar_C; ambil X_diff = maks - min; koreksi pengurangan komponen EV agar tidak terhitung ganda [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan X_diff = 0,012 mm untuk m = 3 operator (d_2* = 1,91), k = 10, r = 3, sigma_EV = 0,010 mm. Maka (0,012/1,91)^2 - (0,010^2/30) = 0,00003947 - 0,00000333 = 0,00003614, sehingga sigma_AV = 0,00601 mm. Latihan: apa makna jika hasil dalam akar negatif? Kunci: sigma_AV dianggap 0.</p>
  <h4>Batas Cakupan</h4><p>Metode Xbar-R tidak memisahkan interaksi Operator x Part dari AV.</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan dengan pemisahan interaksi ANOVA di Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan EV dan AV Menjadi Total GRR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menggabungkan ev dan av menjadi total grr dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkombinasikan variasi peralatan dan variasi operator menggunakan penjumlahan kuadrat (RSS) menjadi indikator Gage R&amp;R tunggal.</p>
  <h4>Poin bahasan</h4><p>Asumsi independensi antara galat peralatan dan perbedaan operator; mengapa tidak boleh menjumlahkan EV + AV secara linear.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_GRR = akar(sigma_EV^2 + sigma_AV^2); GRR = 6 * sigma_GRR; proporsi dominan = sigma_EV^2 / sigma_GRR^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sigma_GRR dan tentukan apakah masalah utama berada pada alat (EV dominan) atau pada prosedur/operator (AV dominan) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sigma_EV = 0,010 mm dan sigma_AV = 0,006 mm, maka sigma_GRR = akar(0,000100 + 0,000036) = 0,01166 mm. Kontribusi EV = 73,5% dan AV = 26,5%, sehingga prioritas perbaikan adalah instrumen. Latihan: hitung sigma_GRR jika EV = 0,003 mm dan AV = 0,004 mm. Kunci: 0,005 mm.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan RSS memerlukan independensi antar-komponen sumber variasi.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan metrik dasar untuk %GRR Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Variasi Antar-Benda Kerja (Part Variation / PV)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada variasi antar-benda kerja (part variation / pv) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan variasi sejati produk dari variasi sistem ukur untuk menghitung total variasi teramati.</p>
  <h4>Poin bahasan</h4><p>Beda variasi teramati TV vs variasi produk sejati PV; mengapa TV selalu lebih besar atau sama dengan PV.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_PV = R_p / d_2*; sigma_TV = akar(sigma_GRR^2 + sigma_PV^2); PV = 6 * sigma_PV dan TV = 6 * sigma_TV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata per benda kerja lintas operator dan ulangan; cari rentang R_p; bagi dengan konstanta d_2* yang sesuai dengan jumlah benda k [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 10 benda (d_2* = 3,18), bila R_p = 0,159 mm maka sigma_PV = 0,050 mm. Dengan sigma_GRR = 0,012 mm, sigma_TV = akar(0,012^2 + 0,050^2) = 0,0514 mm. Latihan: hitung TV bila PV = 0,24 mm dan GRR = 0,07 mm. Kunci: 0,25 mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai PV yang tidak mewakili produksi akan mendistorsi %StudyVar dan ndc.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung %StudyVar dan ndc di Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis Rasio EV vs AV untuk Tindakan Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagnosis rasio ev vs av untuk tindakan perbaikan dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan dekomposisi variansi menjadi rencana tindakan rekayasa konkret di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Skenario EV > AV (perbaiki alat/fixture/lingkungan); skenario AV > EV (perbaiki SOP/pelatihan/gaya tekan); skenario keduanya besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dominansi D_EV = sigma_EV^2 / sigma_GRR^2; D_AV = sigma_AV^2 / sigma_GRR^2; D_EV + D_AV = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan sumber variasi berdasarkan persentase kontribusi variansi (bukan %StudyVar) sebelum mengalokasikan anggaran perbaikan [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem ukur menunjukkan %StudyVar_EV = 18% dan %StudyVar_AV = 24%. Dalam variansi, AV menyumbang 24^2/(18^2+24^2) = 64% sedangkan EV 36%, sehingga fokus pertama adalah standardisasi teknik operator. Latihan: hitung kontribusi EV jika sigma_EV = 8 dan sigma_AV = 6. Kunci: 64%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis akar masalah fisik seperti fishbone diagram.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil komputasi Bab 6–7 ke tindakan teknis Bab 16.</p>
  </details>
  <details>
  <summary><h3>F. Interaksi Operator x Benda Kerja dalam Sistem Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interaksi operator x benda kerja dalam sistem nyata dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi ketika perbedaan antar-operator tidak konstan tetapi berubah bergantung pada ukuran atau bentuk benda kerja.</p>
  <h4>Poin bahasan</h4><p>Makna fisik interaksi (mis. Operator B konsisten lebih tinggi pada benda besar tetapi lebih rendah pada benda kecil); dampak ketidakcocokan metode pencekam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ANOVA: sigma_int^2 = max(0, (MS_int - MS_error) / r); sigma_AV_ANOVA = akar(sigma_op^2 + sigma_int^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi grafik interaksi (Xbar tiap operator per benda); garis yang saling bersilangan tajam mengisyaratkan interaksi signifikan yang wajib diuji ANOVA [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji kekerasan karet, Operator A memberi +2 Shore lebih tinggi pada spesimen lunak tetapi -1 Shore pada spesimen keras dibanding Operator B. Pola silang ini adalah interaksi murni yang tersembunyi pada metode Xbar-R. Latihan: sebutkan metode analisis yang menangkap interaksi. Kunci: ANOVA dua arah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail tabel ANOVA disampaikan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung dari metode rentang (Bab 6) ke ANOVA (Bab 7).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode Average and Range (Xbar-R)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur perhitungan manual klasik AIAG Average &amp; Range secara langkah demi langkah agar pembaca memahami setiap angka di balik laporan perangkat lunak.</p>
  <details>
  <summary><h3>A. Tabulasi Data dan Perhitungan Rata-rata serta Rentang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tabulasi data dan perhitungan rata-rata serta rentang dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun data mentah menjadi subgrup benda-operator dan menghitung statistik ringkas R_bar, X_diff, dan R_p.</p>
  <h4>Poin bahasan</h4><p>Format matriks k x m x r; perhitungan rentang tiap subgrup R_ij = max - min; rata-rata per operator X_bar_j dan per benda X_bar_i.</p>
  <h4>Definisi &amp; notasi</h4><p>R_bar_j = (1/k) * sum(R_ij); R_dbar = (1/m) * sum(R_bar_j); X_diff = max(X_bar_j) - min(X_bar_j); R_p = max(X_bar_i) - min(X_bar_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh ringkasan secara sistematis dalam tabel kerja dan periksa outlier ketik sebelum menghitung batas kendali [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga operator memperoleh rata-rata X_bar_A = 10,020, X_bar_B = 10,012, X_bar_C = 10,026 mm sehingga X_diff = 10,026 - 10,012 = 0,014 mm. Jika R_bar = 0,008, 0,010, dan 0,009 mm maka R_dbar = 0,009 mm. Latihan: hitung X_diff untuk rata-rata 5,10; 5,15; dan 5,08 mm. Kunci: 0,07 mm.</p>
  <h4>Batas Cakupan</h4><p>Rentan terhadap nilai ekstrem (outlier) tunggal yang menggelembungkan rentang.</p>
  <h4>Keterkaitan</h4><p>Dasar input untuk konstanta pengali AIAG pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta d_2*, K_1, K_2, dan K_3 dalam AIAG MSA-4</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konstanta d_2*, k_1, k_2, dan k_3 dalam aiag msa-4 dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami asal-usul faktor konstanta AIAG untuk mengubah rentang sampel kecil menjadi estimasi simpangan baku populasi.</p>
  <h4>Poin bahasan</h4><p>Hubungan K_1 = 1/d_2*(r), K_2 = 1/d_2*(m), K_3 = 1/d_2*(k); perbedaan tabel lama (5,15) vs edisi ke-4 berbasis standar deviasi (6,0).</p>
  <h4>Definisi &amp; notasi</h4><p>EV = R_dbar * K_1 * 6; AV = akar(max(0, (X_diff * K_2)^2 - EV^2/(k*r*36))) * 6; PV = R_p * K_3 * 6 (bila K memakai basis 1 sigma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan pengali konsisten (1 sigma vs 6 sigma) saat membaca manual lama agar tidak salah faktor 6/5,15 = 1,165 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 2 ulangan, d_2* = 1,128 sehingga K_1(1 sigma) = 0,8862; untuk r = 3, d_2* = 1,693 sehingga K_1 = 0,5908. Jika R_dbar = 0,010 mm (r = 3), sigma_EV = 0,00591 mm. Latihan: hitung sigma_EV jika R_dbar = 0,020 mm pada r = 2. Kunci: 0,0177 mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai d_2* mengasumsikan distribusi galat normal.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan pencampuran pengali antar-versi perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Kestabilan Peta Rentang (R-Chart) dalam GRR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi kestabilan peta rentang (r-chart) dalam grr dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas kendali UCL_R untuk memeriksa apakah semua operator memiliki tingkat konsistensi keterulangan yang setara.</p>
  <h4>Poin bahasan</h4><p>Rumus batas atas rentang UCL_R = D_4 * R_dbar; tindakan saat satu atau lebih titik melampaui UCL_R; pencatatan operator inkonsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk r = 2: D_4 = 3,267; untuk r = 3: D_4 = 2,574; untuk r = 4: D_4 = 2,282; LCL_R = 0 untuk r ≤ 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap sel R_ij terhadap UCL_R; jika ada yang melewati batas, investigasi kesalahan baca atau prosedur pada subgrup tersebut sebelum mempercayai %GRR [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r = 3 ulangan dan R_dbar = 0,012 mm, UCL_R = 2,574 * 0,012 = 0,0309 mm. Satu sel Operator C bernilai R = 0,038 mm menandakan anomali keterulangan. Latihan: hitung UCL_R untuk r = 2 dan R_dbar = 0,015 mm. Kunci: 0,0490 mm.</p>
  <h4>Batas Cakupan</h4><p>Satu titik di luar UCL_R tidak otomatis berarti alat rusak; bisa berupa salah ketik atau burr.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan analisis Xbar-chart di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Peta Rata-rata (Xbar-Chart) pada Studi GRR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada membaca peta rata-rata (xbar-chart) pada studi grr dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan mengapa pada studi Gage R&amp;R titik-titik pada peta Xbar justru wajib berada di luar batas kendali.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mendasar peta Xbar SPC vs peta Xbar GRR; batas kendali dihitung dari R_dbar sehingga mencerminkan lebar variasi alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>UCL_X = X_dbar + A_2 * R_dbar; LCL_X = X_dbar - A_2 * R_dbar; r = 2: A_2 = 1,880; r = 3: A_2 = 1,023; target ≥ 50% titik di luar batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase rata-rata benda kerja yang jatuh di luar pita [LCL_X, UCL_X]; jika sebagian besar di dalam pita, alat gagal membedakan antar-benda kerja [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 30 rata-rata benda-operator, 24 titik berada di luar pita kendali (80% ≥ 50%), menandakan variasi alat cukup kecil relatif terhadap variasi benda. Latihan: hitung UCL_X bila X_dbar = 25,00 mm, R_dbar = 0,040 mm, r = 3. Kunci: 25,0409 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku sebagai kendali produksi waktu nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi grafis sebelum mengadopsi ANOVA di Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Utama Metode Average and Range</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keterbatasan utama metode average and range dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi di mana metode Xbar-R wajib diganti oleh ANOVA karena kelemahan strukturalnya.</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan memisahkan interaksi Operator x Part; estimasi AV kurang efisien dibanding ANOVA; sensitif terhadap data hilang (unbalanced).</p>
  <h4>Definisi &amp; notasi</h4><p>Bias komponen AV ketika interaksi sigma_int^2 lebih dari 0; absennya uji signifikansi F formal dan interval kepercayaan variansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Xbar-R hanya sebagai verifikasi cepat lapangan atau perhitungan darurat; gunakan ANOVA untuk keputusan penerimaan resmi dan sertifikasi pelanggan [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus interaksi silang besar namun rata-rata tiap operator kebetulan sama, X_diff = 0 sehingga Xbar-R melaporkan AV = 0% padahal kesalahan antar-operator sangat nyata. Latihan: sebutkan dua keterbatasan metode Xbar-R. Kunci: tidak mendeteksi interaksi dan tidak memberi uji-F formal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan penurunan matriks ANOVA penuh (dibahas di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Memotivasi peralihan ke metode ANOVA di Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode ANOVA untuk Gage R&amp;R</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode standar emas industri modern—Analysis of Variance dua arah—untuk memisahkan variasi benda, operator, interaksi, dan galat murni secara tepat.</p>
  <details>
  <summary><h3>A. Model Linear ANOVA Dua Arah dengan Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada model linear anova dua arah dengan interaksi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model statistik terukur untuk studi Gage R&amp;R tersilang lengkap (crossed design).</p>
  <h4>Poin bahasan</h4><p>Asumsi normalitas residual, homogenitas variansi antar-sel, dan independensi; efek acak (random effects) pada benda dan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>y_ijk = mu + alpha_i + beta_j + (alpha*beta)_ij + epsilon_ijk; i = 1..k (benda), j = 1..m (operator), k = 1..r (ulangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap suku model dalam eksperimen aktual dan konfirmasi apakah faktor benda/operator bersifat tetap (fixed) atau acak (random) [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam studi 10 benda x 3 operator x 3 ulangan, terdapat 9 derajat bebas benda, 2 derajat bebas operator, 18 derajat bebas interaksi, dan 60 derajat bebas galat. Latihan: hitung df total. Kunci: 89 (N - 1 = 90 - 1).</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan seluruh kombinasi benda dan operator terukur lengkap (balanced).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penyusunan tabel jumlah kuadrat pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Tabel ANOVA: Jumlah Kuadrat, df, MS, dan Statistik F</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tabel anova: jumlah kuadrat, df, ms, dan statistik f dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA lengkap dari data uji dan melakukan uji hipotesis signifikansi untuk interaksi, operator, dan benda kerja.</p>
  <h4>Poin bahasan</h4><p>SS_Part, SS_Op, SS_Int, SS_Error, SS_Total; Mean Square MS = SS/df; perbandingan F_hitung terhadap F_tabel pada alpha = 0,05 atau 0,25 (aturan pooling AIAG).</p>
  <h4>Definisi &amp; notasi</h4><p>F_int = MS_int / MS_error; F_op = MS_op / MS_int (model penuh); F_part = MS_part / MS_int.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai uji dari baris interaksi terlebih dahulu; bandingkan nilai-p dengan ambang 0,05 (atau 0,25 sesuai konvensi AIAG) untuk memutuskan pooling [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika MS_int = 0,00024 (df = 18) dan MS_error = 0,00010 (df = 60), maka F_int = 2,40 (> F_0,05;18,60 ≈ 1,78), interaksi signifikan sehingga tidak di-pool. Latihan: hitung MS jika SS_error = 0,0060 dan df_error = 60. Kunci: 0,00010.</p>
  <h4>Batas Cakupan</h4><p>Nilai F kritis diambil dari tabel distribusi F standar atau perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4><p>Output MS menjadi input langsung estimasi variansi di Bab 7/C.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Komponen Variansi (EMS) dan Aturan Pooling</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi komponen variansi (ems) dan aturan pooling dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak variansi sejati setiap sumber dari Expected Mean Squares dan menerapkan aturan penggabungan (pooling) interaksi bila tidak signifikan.</p>
  <h4>Poin bahasan</h4><p>Penanganan estimasi variansi negatif (dipotong ke nol); aturan AIAG pooling ketika p-value interaksi lebih dari 0,25 (atau lebih dari 0,05 sesuai kebijakan pelanggan).</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_EV^2 = MS_error; sigma_int^2 = max(0, (MS_int - MS_error)/r); sigma_op^2 = max(0, (MS_op - MS_int)/(k*r)); sigma_part^2 = max(0, (MS_part - MS_int)/(m*r)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis keputusan eksplisit apakah model menggunakan interaksi atau model tereduksi (pooled), karena angka %GRR dan ndc berubah setelah pooling [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan MS_error = 0,00010, MS_int = 0,00025, MS_op = 0,00085, k = 10, m = 3, r = 3: sigma_EV^2 = 0,00010; sigma_int^2 = 0,00005; sigma_op^2 = (0,00085-0,00025)/30 = 0,00002. Maka sigma_GRR^2 = 0,00017, sigma_GRR = 0,0130 mm. Latihan: hitung sigma_int^2 jika MS_int = 0,00016, MS_error = 0,00010, r = 3. Kunci: 0,00002.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode REML lanjutan untuk data tak seimbang ekstrem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi diagnostik residual di Bab 7/D.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik Residual: Normalitas, Homoskedastisitas, Outlier</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagnostik residual: normalitas, homoskedastisitas, outlier dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi asumsi matematis ANOVA melalui pemeriksaan residual agar putusan %GRR tidak dibelokkan oleh data menyimpang.</p>
  <h4>Poin bahasan</h4><p>Normal probability plot residual; plot residual vs nilai prediksi; uji Levene/Bartlett kesamaan variansi; identifikasi kesalahan pencatatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Residual e_ijk = y_ijk - y_hat_ijk; residual terstandar |z_ijk| lebih dari 3 sebagai kandidat outlier yang wajib diselidiki fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa grafik residual sebelum mempublikasikan laporan; jika ada pola corong, pertimbangkan transformasi data (mis. logaritma) atau investigasi heteroskedastisitas [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Satu nilai salah ketik 15,20 mm alih-alih 12,50 mm menaikkan %GRR dari 11% menjadi 68% dan menghasilkan residual terstandar +8,4. Koreksi berbasis log asli langsung memulihkan validitas model. Latihan: ambang |z| berapa yang memicu investigasi outlier? Kunci: lebih dari 3.</p>
  <h4>Batas Cakupan</h4><p>Data ekstrem tidak boleh dihapus tanpa bukti akar masalah fisik atau administratif.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan estimasi sebelum dibandingkan ke kriteria Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Interval Kepercayaan bagi Komponen Variansi GRR</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interval kepercayaan bagi komponen variansi grr dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketidakpastian statistik di sekitar angka estimasi %GRR sehingga keputusan penerimaan tidak bergantung pada estimasi titik semata.</p>
  <h4>Poin bahasan</h4><p>Mengapa %GRR = 9,8% pada sampel kecil bisa memiliki batas atas 95% sebesar 15%; metode Satterthwaite atau bootstrap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan batas kepercayaan untuk sigma_EV memakai distribusi chi-square: [ akar(df*s^2/chi^2_atas) , akar(df*s^2/chi^2_bawah) ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan interval kepercayaan 95% terutama untuk hasil borderline (antara 10% hingga 30%) agar pemangku kepentingan memahami risiko keputusan [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan df_EV = 18 dan s_EV = 0,010 mm, rentang 95% chi-square [8,23; 31,53] memberi CI 95% untuk sigma_EV: [0,0076; 0,0148] mm. Latihan: mengapa interval menyempit saat df_EV naik dari 18 ke 60? Kunci: batas chi-square mendekati df.</p>
  <h4>Batas Cakupan</h4><p>Penurunan eksak distribusi gabungan Satterthwaite dibahas ringkas secara terapan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan keputusan risiko zona marginal Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Desain Studi Khusus: Crossed, Nested, dan Expanded</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan dan strukturisasi arsitektur studi Gage R&amp;R selain desain dasar 2-faktor ketika sistem pengukuran memiliki karakteristik khusus.</p>
  <details>
  <summary><h3>A. Perbedaan Mendasar Desain Crossed vs Nested</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan mendasar desain crossed vs nested dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur faktorial tersilang penuh terhadap struktur bersarang untuk menghindari kesalahan spesifikasi model.</p>
  <h4>Poin bahasan</h4><p>Crossed: setiap benda diukur oleh semua operator; Nested: tiap benda hanya milik satu operator (unik) dan tidak pernah berpindah.</p>
  <h4>Definisi &amp; notasi</h4><p>Total pengamatan crossed = k*m*r; total pengamatan nested = m * k_per_op * r; tidak ada suku interaksi pada nested.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah benda nomor 3 yang diukur Operator A dapat diberikan kembali ke Operator B? Jika ya -> crossed; jika tidak -> nested [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji ketebalan lapisan cat dengan mikroskop pemotongan melintang menghancurkan sampel. Karena tiap sampel hanya bisa diukur sekali pada lokasi itu, gunakan desain nested dengan 5 sampel homogen per operator. Latihan: sebutkan struktur yang tepat untuk uji destruktif baut. Kunci: nested.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur statistik nested-crossed campuran tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Diperinci untuk kasus destruktif pada Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Expanded Gage R&amp;R dengan Faktor Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada expanded gage r&amp;r dengan faktor tambahan dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan faktor ketiga seperti nomor mesin ukur, shift, fixture, atau suhu ruang ke dalam model ANOVA.</p>
  <h4>Poin bahasan</h4><p>Kapan perlu expanded MSA (mis. beberapa CMM di satu pabrik); faktor tetap vs faktor acak; pembatasan ledakan ukuran sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Model 3-faktor: y = mu + Part + Op + Gage + interaksi orde dua + error; N = k * m * g * r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi jumlah faktor pada maksimal 3–4 sumber utama yang diduga dominan agar jumlah pengamatan tetap realistis di lantai produksi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit mikrometer digital dipakai bersama oleh 3 operator pada 10 benda dengan 2 ulangan: N = 10*3*2*2 = 120 bacaan untuk memisahkan variasi antar-alat dari operator. Latihan: hitung N untuk 5 benda, 2 operator, 2 alat, 2 ulangan. Kunci: 40.</p>
  <h4>Batas Cakupan</h4><p>Untuk faktor lebih dari 4, gunakan desain fraksional atau DoE (Buku 56).</p>
  <h4>Keterkaitan</h4><p>Mendukung audit multi-alat pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Studi Gage R&amp;R pada Sistem Otomatis (Tanpa Operator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi gage r&amp;r pada sistem otomatis (tanpa operator) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang evaluasi keterulangan (Gage R Study) untuk sensor inline, vision system, atau robot pengukur tanpa pengaruh manusia.</p>
  <h4>Poin bahasan</h4><p>Mengapa AV tidak relevan bila mesin otomatis 100%; penggantian faktor operator dengan faktor fixture, posisi penyajian, atau siklus pemuatan ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>N = k * r (mis. 10 benda x 5 siklus loading); sigma_GRR direduksi menjadi sigma_EV ditambah variasi antar-siklus loading.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan benda kerja ke mesin, ukur, keluarkan sepenuhnya, lalu muat ulang secara acak untuk menangkap variasi seating/fixture otomatis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kamera inspeksi dimensi mengukur 10 konektor masing-masing 5 siklus keluar-masuk palet (N = 50). Jika pengukuran dilakukan tanpa mengeluarkan benda, variasi posisi palet tersembunyi. Latihan: faktor apa yang menggantikan operator pada CMM otomatis? Kunci: fixture/siklus pemuatan ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman vision camera atau pencahayaan optik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi materi Bab 4/B dan Buku 28.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Multi-Titik dalam Satu Benda (Within-Part Variation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran multi-titik dalam satu benda (within-part variation) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan variasi bentuk geometri benda (seperti kebulatan atau kerataan) dari variasi ketidakstabilan alat ukur.</p>
  <h4>Poin bahasan</h4><p>Efek posisi titik ukur pada silinder atau pelat; penandaan lokasi pengukuran pasti vs pengukuran posisi acak.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_total^2 = sigma_part^2 + sigma_within_part^2 + sigma_EV^2 + sigma_AV^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ingin menilai alat semata, tandai lokasi ukur yang sama persis; bila ingin menilai metode inspeksi nyata, biarkan posisi mengikuti SOP lapangan [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros yang agak oval (selisih diameter 0,018 mm antar-sudut 90 derajat), pengukuran acak tanpa SOP posisi membuat ovalitas terbaca sebagai repeatability buruk alat. Latihan: bagaimana cara mengisolasi variasi ovalitas dari EV? Kunci: tandai posisi/sudut ukur tetap atau modelkan faktor posisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma fitting kebulatan CMM ISO 12181.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis ketidakpastian praktis Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Data Hilang atau Desain Tidak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menangani data hilang atau desain tidak seimbang dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak data hilang pada studi GRR dan strategi pemulihan statistik tanpa mendistorsi estimasi variansi.</p>
  <h4>Poin bahasan</h4><p>Kehilangan satu bacaan merusak ortogonalitas Xbar-R; penggunaan metode OLS/GLM atau REML pada perangkat lunak statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan sampel minimal: tidak lebih dari 5% sel kosong agar estimasi MS tidak bias berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika satu benda rusak saat studi berlangsung, lakukan pengukuran ulang lengkap hanya jika dibolehkan protokol; jika tidak, analisis menggunakan GLM/REML dan catat penyimpangan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 90 bacaan (10x3x3), satu spesimen jatuh dan tergores sehingga hilang 2 data terakhir. Jangan mengisi rata-rata buatan; gunakan perangkat lunak GLM yang menangani unbalanced ANOVA. Latihan: mengapa mengisi angka rata-rata buatan terlarang? Kunci: menekan variansi galat secara artifisial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan aljabar matriks REML.</p>
  <h4>Keterkaitan</h4><p>Menutup opsi desain lanjutan sebelum membahas studi destruktif Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: MSA untuk Pengukuran Destruktif dan Proses Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode alternatif ketika benda kerja hancur, berubah sifat setelah diuji, atau terus mengalami perubahan fisis terhadap waktu.</p>
  <details>
  <summary><h3>A. Tantangan Statistik Uji Destruktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tantangan statistik uji destruktif dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketidakmampuan mengukur ulang benda yang sama membuat variasi benda dan galat alat saling bertumpuk.</p>
  <h4>Poin bahasan</h4><p>Ketercampuran (confounding) sigma_part dan sigma_EV; prinsip substitusi homogenitas batch lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>y_ijk = mu + beta_j + alpha_i(j) + epsilon_k(ij); di mana variasi batch homogen dianggap mewakili keterulangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sampel yang diproduksi berurutan dalam kondisi mesin paling stabil untuk membentuk batch pseudo-replikasi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji kupas lem kemasan fleksibel, 30 kantong dari 1 siklus tekan berurutan dibagi ke 3 operator. Variasi antar-kantong kecil di dalam batch dianggap mendekati galat uji + variasi lokal. Latihan: apa asumsi kunci studi destruktif? Kunci: homogenitas benda di dalam satu batch kecil.</p>
  <h4>Batas Cakupan</h4><p>Jika variasi dalam-batch tinggi, %GRR akan selalu tampak lebih buruk (konservatif).</p>
  <h4>Keterkaitan</h4><p>Diperinci melalui rancangan nested di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Desain Nested untuk Uji Destruktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain nested untuk uji destruktif dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ANOVA tersarang (nested ANOVA) dan menghitung komponen variansi benda serta sistem ukur pada uji destruktif.</p>
  <h4>Poin bahasan</h4><p>Penugasan k batch homogen unik untuk setiap operator; syarat minimal ≥ 2 ulangan per batch per operator.</p>
  <h4>Definisi &amp; notasi</h4><p>df_op = m - 1; df_part(op) = m*(k_b - 1); df_error = m*k_b*(r - 1); sigma_EV^2 = MS_error; sigma_part^2 = max(0, (MS_part(op) - MS_error)/r).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji F operator memakai MS_part(op) sebagai penyebut; uji F part(op) memakai MS_error sebagai penyebut [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga operator masing-masing menguji 5 lot homogen berisi 2 spesimen las (N = 30). Diperoleh df_op = 2, df_part(op) = 12, df_error = 15. Latihan: hitung df_error untuk 2 operator, 6 lot per operator, 3 ulangan per lot. Kunci: 2*6*2 = 24.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu memisahkan interaksi Operator x Lot.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pembandingan metode nondestruktif di Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Metode Uji Non-Destruktif Pendamping (Proxy Correlation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada metode uji non-destruktif pendamping (proxy correlation) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengukuran nondestruktif korelatif untuk menyaring variasi awal sampel sebelum menjalankan uji destruktif.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi regresi proxy (mis. kekerasan/densitas vs kuat tarik); pengelompokan sampel sejenis ke dalam blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien determinasi R^2 hubungan proxy; syarat R^2 ≥ 0,70–0,80 agar pengelompokan efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur sifat fisik nondestruktif terlebih dulu, urutkan sampel, lalu kelompokkan spesimen bernilai proxy setara sebagai pasangan uji destruktif antar-operator [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum uji tekan destruktif beton, uji pantul palu digunakan mengelompokkan silinder ke dalam pasangan seragam sehingga variasi intrinsik antar-operator lebih akurat dinilai. Latihan: mengapa proxy harus berkorelasi kuat dengan sifat destruktif? Kunci: agar variasi batch benar-benar minim.</p>
  <h4>Batas Cakupan</h4><p>Proxy tidak menggantikan pengujian destruktif bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Alternatif rekayasa bila homogenitas produksi rendah.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Pengukuran dengan Benda Berubah terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sistem pengukuran dengan benda berubah terhadap waktu dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang MSA untuk material yang mengeras, mendingin, menguap, atau terdegradasi selama rentang waktu eksperimen.</p>
  <h4>Poin bahasan</h4><p>Penyesuaian waktu jeda konstan; penjadwalan blok cepat; pemodelan kovariat waktu t dalam regresi/ANOVA.</p>
  <h4>Definisi &amp; notasi</h4><p>Model y = mu + Part + Op + gamma * t + error; koreksi drift linear terhadap waktu tunggu pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat cap waktu (timestamp) eksak tiap pembacaan; jika korelasi dengan waktu t signifikan, masukkan t sebagai kovariat agar drift tidak masuk ke AV atau EV [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Viskositas resin epoksi naik 12 cP per menit setelah pencampuran. Tanpa mencatat waktu uji, operator terakhir akan selalu menghasilkan nilai lebih tinggi. Latihan: sebutkan dua cara mencegah bias waktu tersebut. Kunci: pencatatan timestamp dengan kovariat waktu atau penyamaan jeda ukur.</p>
  <h4>Batas Cakupan</h4><p>Model koreksi linear tidak berlaku untuk kurva pengerasan eksponensial tanpa transformasi.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan studi stabilitas Bab 3/D.</p>
  </details>
  <details>
  <summary><h3>E. Batasan Interpretasi %GRR pada Studi Destruktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batasan interpretasi %grr pada studi destruktif dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hasil %GRR destruktif merupakan batas atas (upper bound) kesalahan ukur dan bagaimana menyajikannya ke manajemen.</p>
  <h4>Poin bahasan</h4><p>Kombinasi variansi inheren material dalam batch; komunikasi ketidakpastian dengan jujur; strategi perbaikan sampel homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_error_teramati^2 = sigma_EV_sejati^2 + sigma_variasi_lokal_batch^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan catatan metodologis bahwa nilai %GRR uji destruktif sudah menyerap ketidakseragaman lokal spesimen uji [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika studi destruktif uji sobek plastik mencatat %GRR = 26%, tim harus memeriksa apakah homogenitas ketebalan plastik dalam batch sudah menyumbang separuh variansi tersebut sebelum mengganti mesin uji tarik. Latihan: apakah %GRR destruktif cenderung melebih-lebihkan atau meremehkan error alat? Kunci: cenderung melebih-lebihkan (batas atas).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengizinkan pelonggaran ambang keamanan untuk komponen kritis keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan sistem variabel menuju sistem atribut di Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Attribute Agreement Analysis (MSA Atribut)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas evaluasi sistem inspeksi visual atau go/no-go ketika keluarannya bersifat kategoris (lulus/gagal, tingkat cacat) alih-alih angka kontinu.</p>
  <details>
  <summary><h3>A. Desain Studi Atribut dan Penentuan Nilai Acuan (Gold Standard)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada desain studi atribut dan penentuan nilai acuan (gold standard) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang studi Attribute Agreement dengan sampel representatif di dekat batas spesifikasi dan standar acuan yang sah.</p>
  <h4>Poin bahasan</h4><p>Minimal k = 50 sampel (AIAG menyarankan ~50 dengan sebaran seimbang lulus/gagal serta area abu-abu batas); 2–3 inspektur; 2–3 putaran acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi sampel lulus sekitar 40%–60%, termasuk sampel borderline; keputusan ahli/instrumen presisi sebagai nilai acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai acuan ditentukan secara independen oleh inspektur ahli atau pengukuran variabel terkalibrasi, bukan pemungutan suara mayoritas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 komponen cat plastik: 20 jelas bagus, 20 jelas cacat, dan 10 berada pada batas toleransi goresan 0,5 mm. Tiga inspektur menilai masing-masing 2 kali (N = 300 keputusan). Latihan: mengapa sampel borderline wajib dimasukkan? Kunci: agar kesalahan penilaian tidak tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk keputusan multi-kelas nominal tak terurut tanpa matriks kontingensi penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat perhitungan efektivitas dan Kappa di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Efektivitas, Miss Rate, dan False Alarm Rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada efektivitas, miss rate, dan false alarm rate dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung empat metrik kinerja keputusan utama inspektur terhadap standar acuan pada data biner lulus/gagal.</p>
  <h4>Poin bahasan</h4><p>Matriks konfusi 2x2: TP, TN, FP (false alarm), FN (miss); perbedaan dampak risiko pelanggan (miss) vs risiko produsen (false alarm).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas = (TP + TN) / N_total; Miss Rate = FN / (TP + FN); False Alarm Rate = FP / (TN + FP).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase kesepakatan dalam-inspektur (within), antar-inspektur (between), dan terhadap standar (vs standard); bandingkan terhadap target AIAG ≥ 90% efektif [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 komponen (20 cacat sejati, 30 bagus sejati), inspektur mendeteksi 18 cacat (2 lolos/miss) dan menolak 3 bagus (false alarm). Efektivitas = (18+27)/50 = 90%; Miss Rate = 2/20 = 10%; False Alarm = 3/30 = 10%. Latihan: hitung Miss Rate jika 1 dari 25 cacat lolos. Kunci: 4%.</p>
  <h4>Batas Cakupan</h4><p>Persentase kesepakatan mentah belum mengoreksi peluang kebetulan.</p>
  <h4>Keterkaitan</h4><p>Dilengkapi koefisien Fleiss/Cohen Kappa pada Bab 10/C.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Kappa (Cohen dan Fleiss)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada koefisien kappa (cohen dan fleiss) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tingkat kesepakatan inspektur yang telah dikoreksi terhadap kesepakatan secara kebetulan (chance agreement).</p>
  <h4>Poin bahasan</h4><p>Interpretasi nilai Kappa (AIAG): lebih dari 0,75 baik; 0,40–0,75 cukup/marginal; kurang dari 0,40 buruk; paradoks Kappa pada proporsi cacat sangat timpang.</p>
  <h4>Definisi &amp; notasi</h4><p>kappa = (P_o - P_e) / (1 - P_e), di mana P_o adalah proporsi sepakat teramati dan P_e adalah proporsi sepakat kebetulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Cohen Kappa untuk pasangan dua penilaian atau dua inspektur, dan Fleiss Kappa untuk ≥ 3 inspektur [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P_o = 0,88 dan peluang kebetulan P_e = 0,52, maka kappa = (0,88 - 0,52) / (1 - 0,52) = 0,36 / 0,48 = 0,75 (ambang bawah baik). Latihan: hitung kappa bila P_o = 0,90 dan P_e = 0,50. Kunci: 0,80.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengasumsikan bobot kesalahan berbeda antara miss dan false alarm.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah perlu retraining atau alat bantu visual (Bab 10/E).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Risiko Area Abu-abu (Grey Zone) pada Gage Go/No-Go</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis risiko area abu-abu (grey zone) pada gage go/no-go dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kurva peluang penerimaan (analytic method) di sekitar batas spesifikasi bagi alat ukur atribut mekanis.</p>
  <h4>Poin bahasan</h4><p>Metode analitik AIAG untuk gage go/no-go (pin gage, snap gage); pemilihan 8 benda uji di sekitar batas toleransi; estimasi bias dan keterulangan tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva probabilitas penerimaan P(terima | x); lebar zona abu-abu dari p = 0,10 hingga p = 0,90.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot proporsi ditolak terhadap ukuran variabel terkalibrasi; gunakan regresi probit/logit sederhana untuk menemukan titik 50% (bias) dan kemiringan (repeatability) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pin go/no-go berdiameter 10,000 mm menghasilkan penolakan 10% pada 9,994 mm dan 90% pada 10,006 mm; maka lebar zona abu-abu sistem atribut adalah 0,012 mm. Latihan: sebutkan manfaat utama mengganti gage go/no-go menjadi alat ukur variabel. Kunci: data kuantitatif dan sampel MSA jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan bila dimensi sebenarnya dapat diukur dengan alat referensi variabel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan atribut dengan konsep guard banding Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Tindakan Korektif Inspeksi Visual dan Boundary Samples</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tindakan korektif inspeksi visual dan boundary samples dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perbaikan sistematis ketika studi atribut menunjukkan efektivitas rendah atau Kappa buruk.</p>
  <h4>Poin bahasan</h4><p>Pembuatan boundary samples (papan contoh batas lulus/gagal fisik); standardisasi pencahayaan lux dan jarak pandang; revisi kriteria cacat tertulis.</p>
  <h4>Definisi &amp; notasi</h4><p>Target pasca-perbaikan: efektivitas ≥ 90%, miss rate ≤ 2% (untuk cacat kritis), false alarm ≤ 5%, Kappa ≥ 0,75.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pelatihan ulang berbasis sampel borderline, pasang pencahayaan terukur, lalu jadwalkan studi atribut ulang setelah 2 minggu kerja nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan papan boundary samples berlabel goresan 0,3 mm vs 0,6 mm dan kenaikan iluminasi dari 350 lux ke 1.000 lux menaikkan Kappa rata-rata 3 inspektur dari 0,58 menjadi 0,84. Latihan: sebutkan penyebab umum Miss Rate tinggi meski pencahayaan baik. Kunci: kriteria cacat ambigu atau kelelahan inspektur.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan otomatisasi AOI jika laju produksi terlalu cepat bagi inspeksi manusia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 ke kriteria penerimaan menyeluruh Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kriteria Penerimaan %GRR dan Interpretasi Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan pengambilan keputusan penerimaan sistem pengukuran menurut AIAG MSA-4 beserta jebakan salah tafsir antara %StudyVar dan %Tolerance.</p>
  <details>
  <summary><h3>A. Ambang AIAG: kurang dari 10%, 10%–30%, dan lebih dari 30%</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ambang aiag: kurang dari 10%, 10%–30%, dan lebih dari 30% dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga zona keputusan AIAG secara bijaksana sesuai kekritisan karakteristik dan biaya peningkatan sistem ukur.</p>
  <h4>Poin bahasan</h4><p>Zona hijau (kurang dari 10%: diterima); zona kuning (10%–30%: dapat diterima bersyarat berdasarkan kepentingan aplikasi, biaya gage, dan perbaikan); zona merah (> 30%: tidak diterima).</p>
  <h4>Definisi &amp; notasi</h4><p>%GRR_SV = 100 * (sigma_GRR / sigma_total); %GRR_Tol = 100 * (6 * sigma_GRR / T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selalu tiga metrik bersama-sama: %GRR_SV, %GRR_Tol, dan ndc ≥ 5 sebelum menerbitkan keputusan persetujuan alat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah alat memperoleh %GRR_SV = 18%, %GRR_Tol = 9%, dan ndc = 7. Karena toleransi sangat longgar terhadap variasi proses, alat masuk zona hijau untuk inspeksi penyortiran tetapi zona kuning untuk SPC. Latihan: pada rentang berapa sistem ukur dinyatakan wajib diperbaiki? Kunci: lebih dari 30%.</p>
  <h4>Batas Cakupan</h4><p>Batas 10% dan 30% adalah pedoman otomotif umum, bukan hukum fisika universal.</p>
  <h4>Keterkaitan</h4><p>Dipertajam dengan analisis perspektif pelanggan vs proses di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan %StudyVar vs %Tolerance</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan %studyvar vs %tolerance dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan penggunaan %StudyVar (pemantauan/perbaikan proses) terhadap %Tolerance (penyortiran lulus/gagal).</p>
  <h4>Poin bahasan</h4><p>Mengapa proses yang sangat kapabel (Cpk tinggi) selalu memperburuk %StudyVar tetapi tetap aman pada %Tolerance.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan %StudyVar ≈ %Tolerance / C_p ketika variasi total didominasi variasi produk (asumsi rata-rata terpusat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan %Tolerance saat tujuan alat hanya menyortir terhadap batas gambar teknik; gunakan %StudyVar saat tujuan alat adalah SPC atau analisis akar masalah [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Proses memiliki C_p = 2,00 sehingga toleransi 12*sigma_p. Dengan 6*sigma_GRR = 0,18*T (%Tolerance = 18%), rasio sigma_GRR/sigma_p ≈ 0,36 sehingga %StudyVar ≈ 34% (> 30%). Latihan: metrik mana yang dipakai untuk keputusan inspeksi akhir? Kunci: %Tolerance.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kesebandingan kasar mengabaikan pergeseran rata-rata (Cpk kurang dari Cp).</p>
  <h4>Keterkaitan</h4><p>Membantu menghindari penolakan alat presisi yang salah sasaran.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Membaca %Contribution vs %StudyVar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesalahan membaca %contribution vs %studyvar dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa angka %Contribution (berbasis variansi) dan %StudyVar (berbasis simpangan baku) tidak pernah berjumlah sama.</p>
  <h4>Poin bahasan</h4><p>Sifat aditif variansi (%Cont_GRR + %Cont_Part = 100%) vs ketidakaditifan simpangan baku (%SV_GRR + %SV_Part lebih dari 100%).</p>
  <h4>Definisi &amp; notasi</h4><p>%Cont_GRR = (sigma_GRR^2 / sigma_total^2) * 100% = (%SV_GRR)^2 / 100.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kepala kolom tabel perangkat lunak secara teliti; jangan pernah menilai %Contribution dengan ambang 10%/30% milik %StudyVar (batas ekuivalen variansi adalah 1% dan 9%) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada %StudyVar = 20%, nilai %Contribution hanya 4%. Jika seseorang menganggap 4% adalah %StudyVar, risiko variasi alat dianggap jauh lebih kecil daripada kenyataan. Latihan: berapa batas %Contribution yang setara dengan %StudyVar = 30%? Kunci: 9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah keputusan teknis selama ambang dan basis konsisten.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke pendekatan EMP III di Bab 12.</p>
  </details>
  <details>
  <summary><h3>D. Penerimaan Berbasis Risiko untuk Zona Kuning (10%–30%)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penerimaan berbasis risiko untuk zona kuning (10%–30%) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan berbasis risiko bagi sistem ukur yang jatuh di zona marginal antara 10% dan 30%.</p>
  <h4>Poin bahasan</h4><p>Faktor pertimbangan: dampak keselamatan/hukum (SC/CC), tingkat kematangan teknologi alat, biaya investasi alat baru, serta ketersediaan guard banding.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan dokumentasi persetujuan pelanggan (PPAP/SQE) ketika menerima alat di zona 10%–30%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika menolak alat tidak ekonomis dan tidak ada risiko keselamatan, terapkan tindakan kompensasi seperti rata-rata n bacaan atau penyempitan batas inspeksi internal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dimensi kosmetik bumper mendapat %GRR_Tol = 19% sementara dimensi dudukan rem wajib kurang dari 10%. Dimensi kosmetik diterima dengan catatan tinjauan tahunan, sedangkan dudukan rem wajib upgrade fixture. Latihan: sebutkan dua faktor pertimbangan zona kuning. Kunci: kekritisan karakteristik dan biaya peningkatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membenarkan penggunaan alat marginal pada fitur keselamatan kritis tanpa persetujuan rekayasa.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke guard banding di Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan PTR (Precision-to-Tolerance Ratio)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghubungkan ptr (precision-to-tolerance ratio) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan rasio P/T sebagai alternatif klasifikasi cepat dari %Tolerance pada teknik manufaktur.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi langsung P/T = %Tolerance / 100 (atau 5,15/6 pada standar lama); interpretasi umum P/T ≤ 0,10 sangat baik.</p>
  <h4>Definisi &amp; notasi</h4><p>P/T = (6 * sigma_GRR) / (USL - LSL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan faktor pengali (6 atau 5,15) ditulis jelas pada laporan saat bertukar data dengan vendor dari Amerika, Jepang, atau Eropa [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk USL = 10,20 mm, LSL = 9,80 mm (T = 0,40 mm) dan sigma_GRR = 0,006 mm: P/T = (6 * 0,006) / 0,40 = 0,09 (9%). Latihan: hitung P/T untuk T = 0,20 mm dan sigma_GRR = 0,005 mm. Kunci: 0,15 (15%).</p>
  <h4>Batas Cakupan</h4><p>P/T hanya berlaku untuk spesifikasi dua sisi atau perlu penyesuaian untuk spesifikasi sepihak.</p>
  <h4>Keterkaitan</h4><p>Menutup kriteria AIAG menuju perbandingan EMP III di Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pendekatan EMP III (Wheeler) vs AIAG MSA-4</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kritik ilmiah dan metode alternatif Evaluating the Measurement Process (EMP) dari Donald J. Wheeler sebagai pembanding modern terhadap AIAG MSA-4.</p>
  <details>
  <summary><h3>A. Kritik EMP III terhadap %StudyVar dan ndc</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kritik emp iii terhadap %studyvar dan ndc dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kelemahan interpretatif %StudyVar yang bersifat non-aditif serta mengapa ndc sering membingungkan pembaca non-statistik.</p>
  <h4>Poin bahasan</h4><p>Masalah skala simpangan baku vs variansi; pengelompokan kelas monitor proses berdasarkan koefisien korelasi intrakelas (ICC).</p>
  <h4>Definisi &amp; notasi</h4><p>ICC = r = sigma_part^2 / sigma_total^2; klasifikasi Wheeler: First Class (ICC ≥ 0,80), Second Class (0,50–0,80), Third Class (0,20–0,50), Fourth Class (kurang dari 0,20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ICC dari hasil studi GRR yang sama dan bandingkan apakah kesimpulan EMP III sejalan atau bertentangan dengan ambang 10%/30% AIAG [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada %StudyVar = 30%, variansi produk menyumbang ICC = 1 - 0,30^2 = 0,91 (91%). Menurut EMP III alat ini masih tergolong First Class karena mampu mendeteksi lebih dari 90% sinyal pergeseran proses. Latihan: hitung ICC bila %StudyVar = 40%. Kunci: 1 - 0,16 = 0,84.</p>
  <h4>Batas Cakupan</h4><p>Kritik ini relevan terutama untuk pemantauan SPC, bukan kelonggaran inspeksi keselamatan.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan dari Bab 11 menuju analisis sinyal SPC di Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Pelemahan Sinyal (Signal Attenuation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aturan pelemahan sinyal (signal attenuation) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa besar kemampuan sistem ukur dalam meredam pergeseran proses sebesar 1–3 sigma.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara ICC dan daya tangkap sinyal perubahan proses; mengapa alat Second Class masih cukup berguna untuk mendeteksi lonjakan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pelemahan rasio sinyal teramati = akar(ICC) = sigma_part / sigma_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva pelemahan sinyal untuk memutuskan apakah peningkatan alat bernilai ekonomis bagi pengurangan variasi proses [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ICC = 0,81, maka akar(0,81) = 0,90; pergeseran proses 2,0 sigma tetap tampak sebagai pergeseran 1,8 sigma pada peta kendali. Latihan: hitung faktor pelemahan untuk ICC = 0,64. Kunci: 0,80.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bias sistem ukur sudah dihilangkan atau stabil.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan SPC Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Batas Spesifikasi Manufaktur (Effective Tolerance) dalam EMP</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas spesifikasi manufaktur (effective tolerance) dalam emp dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyusutan pita toleransi aman akibat galat pengukuran menggunakan konsep Probable Error (PE).</p>
  <h4>Poin bahasan</h4><p>Probable Error PE = 0,675 * sigma_GRR; penggunaan buffer 2*PE, 3*PE, atau 4*PE di dalam batas spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>USL_efektif = USL - k_PE * PE; LSL_efektif = LSL + k_PE * PE (k_PE biasanya 2 hingga 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi berapa persen ruang toleransi tersisa bagi manufaktur setelah dikurangi buffer kesalahan ukur [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sigma_GRR = 0,010 mm, PE = 0,00675 mm. Jika batas spesifikasi [9,80; 10,20] mm dan dipilih buffer 3*PE = 0,020 mm, batas manufaktur menjadi [9,82; 10,18] mm (ruang tersisa 90%). Latihan: hitung PE bila sigma_GRR = 0,020 mm. Kunci: 0,0135 mm.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari metode guard banding ISO 14253-1 yang berbasis U = k*u_c (k = 2).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi Bab 15 (guard banding).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Range Rata-rata (Honest R&amp;R Study)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis range rata-rata (honest r&amp;r study) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun analisis EMP dasar menggunakan peta rata-rata (Xbar) dan peta rentang tanpa mengandalkan asumsi sempit AIAG.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ANOM (Analysis of Means) sederhana untuk menguji kesetaraan rata-rata antar-operator; transparansi komponen error.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas deteksi beda operator memakai rata-rata rentang ulangan; uji konsistensi sebaran tiap operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil EMP III terhadap laporan AIAG pada dataset yang sama untuk mengidentifikasi apakah ada operator yang secara konsisten berbeda rata-rata [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 10 benda x 3 operator x 2 ulangan, grafik ANOM langsung menyoroti Operator B berada di luar batas atas deteksi beda rata-rata meskipun R-chart-nya paling rapi. Latihan: sebutkan keunggulan visual ANOM bagi operator lantai produksi. Kunci: langsung menampilkan siapa yang menyimpang secara rata-rata.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan pelaporan pelanggan yang secara eksplisit mewajibkan format AIAG.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perangkat visual diagnostik Bab 6 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Kerangka Kerja yang Tepat untuk Pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memilih kerangka kerja yang tepat untuk pelaporan dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan praktis kapan menggunakan bahasa AIAG MSA-4, ASTM E2782-24, atau EMP III dalam komunikasi lintas departemen.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan kontrak otomotif (AIAG wajib); riset dan analisis akar masalah internal (EMP III dan ASTM); pelaporan laboratorium terakreditasi (GUM).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan metrik wajib: AIAG (%SV, %Tol, ndc), EMP (ICC, PE, Class), GUM (u_c, U, k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan ringkasan ganda bila diperlukan: angka AIAG di halaman utama untuk kepatuhan audit dan angka ICC/variansi untuk keputusan teknik internal [S1][S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan internal pabrik menyajikan %GRR_Tol = 16% (zona kuning AIAG) sekaligus ICC = 0,94 (First Class EMP), memberi manajemen alasan kuat tidak terburu-buru membeli alat baru seharga ratusan juta. Latihan: kerangka mana yang wajib pada dokumen PPAP otomotif? Kunci: AIAG MSA-4.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengesampingkan persyaratan tertulis dalam perjanjian mutu pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengambilan keputusan dampak lingkungan Bab 13 dan kapabilitas Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengaruh Lingkungan, Fixture, dan Faktor Manusia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas faktor fisik non-statistik di lantai produksi yang paling sering menjadi penyebab tersembunyi pembengkakan EV dan AV dalam studi Gage R&amp;R.</p>
  <details>
  <summary><h3>A. Pengaruh Suhu, Gradien Termal, dan Waktu Stabilisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh suhu, gradien termal, dan waktu stabilisasi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak ekspansi termal benda kerja dan instrumen serta perbedaan suhu ruang ukur terhadap akurasi dimensi.</p>
  <h4>Poin bahasan</h4><p>Temperatur referensi internasional 20 derajat C; koefisien muai termal baja vs aluminium; panas dari genggaman tangan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>dL = L * (alpha_part * (T_part - 20) - alpha_gage * (T_gage - 20)); alpha_Al ≈ 23 x 10^-6 /derajat C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan waktu perendaman termal (soak time) yang memadai dan pegang instrumen hanya pada bantalan isolator panas saat mengukur dimensi presisi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Blok aluminium L = 150 mm pada suhu 26 derajat C diukur memakai penggaris baja pada 20 derajat C: dL = 150 * 23e-6 * 6 = 0,0207 mm. Latihan: hitung dL jika baja (alpha = 11,5e-6) diukur pada suhu sama 26 derajat C. Kunci: 0,01035 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan konduktivitas transien dan gradien non-uniform.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis termal awal dari Bab 1/C.</p>
  </details>
  <details>
  <summary><h3>B. Kebersihan Permukaan, Burr, dan Deformasi Kontak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kebersihan permukaan, burr, dan deformasi kontak dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana partikel serbuk logam, lapisan oli, atau tekanan berlebih mengubah hasil ukur dalam orde mikrometer hingga puluhan mikrometer.</p>
  <h4>Poin bahasan</h4><p>Hukum deformasi kontak Hertzian secara konseptual; keausan anvil dan spindle; prosedur pembersihan seragam sebelum pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan bacaan akibat serpihan ketebalan h_debris langsung menambah bias positif atau lonjakan EV acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan standar pembersihan datum (lap bebas serat + udara bertekanan kering aman) dan gunakan ratchet/friction thimble pada mikrometer [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Serpihan geram berdiameter 0,015 mm yang terjepit di datum benda sudah cukup menggagalkan uji Gage R&amp;R pada toleransi ±0,025 mm. Latihan: mekanisme apa pada mikrometer yang menyeragamkan gaya kontak? Kunci: ratchet stop atau friction thimble.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga kontak Hertzian penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebab tersering outlier di R-chart Bab 6/C.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan dan Kekakuan Fixture Pengukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perancangan dan kekakuan fixture pengukur dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bagaimana desain datum, penjepitan (clamping), dan penyangga memengaruhi repeatability pengukuran komponen lunak atau kompleks.</p>
  <h4>Poin bahasan</h4><p>Prinsip penempatan 3-2-1; pencegahan distorsi jepit pada dinding tipis; penggunaan gauge pin bertipe floating.</p>
  <h4>Definisi &amp; notasi</h4><p>Defleksi benda tipis delta ~ F * L^3 / (E * I) akibat gaya jepit tidak konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi stabilitas seating benda (tidak bergoyang/rocking) sebelum membaca indikator; pisahkan gaya jepit operator melalui pegas terkalibrasi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran rumah lampu plastik tipis berubah 0,08 mm hanya karena tekanan jari berbeda antar-operator. Penambahan jig penopang pegas konstan memangkas AV sebesar 70%. Latihan: mengapa prinsip 3-2-1 mengurangi AV? Kunci: menghilangkan variasi orientasi penempatan benda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan detail CAD jig &amp; fixture.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke tindakan perbaikan Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Manusia: Ergonomi, Paralaks, dan Gaya Baca</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada faktor manusia: ergonomi, paralaks, dan gaya baca dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kesalahan baca sistematik yang berasal dari posisi mata, pencahayaan, kelelahan shift, dan tekanan waktu inspeksi.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paralaks skala analog; pembacaan ujung vernier; kelelahan kognitif pada inspeksi berulang; bias konfirmasi (mengira angka sesuai spesifikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan paralaks e_p = d_scale * tan(theta_view); sudut pandang miring memperbesar offset baca.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tampilan digital bila memungkinkan, atur pencahayaan sesuai standar kerja, dan lakukan rotasi tugas inspeksi untuk mencegah kelelahan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak garis skala ke jarum jam ukur d_scale = 2,0 mm yang dilihat miring 20 derajat menimbulkan paralaks 2,0 * tan(20°) = 0,73 mm (hampir satu putaran skala kecil). Latihan: bagaimana cara menghilangkan kesalahan paralaks pada dial indicator? Kunci: baca tegak lurus dari depan (gunakan cermin latar atau beralih ke digital).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teori psikologi kognitif penuh (ranah Bidang 12).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akar masalah AV tinggi pada Bab 5/B.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Metode Pengukuran Lintas Shift dan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi metode pengukuran lintas shift dan lingkungan dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang verifikasi lapangan agar sistem ukur yang lulus di ruang QA juga tetap andal di lini mesin yang bergetar dan berdebu.</p>
  <h4>Poin bahasan</h4><p>Sumber getaran mesin terdekat; fluktuasi tegangan listrik sensor; perubahan kelembapan pada komponen higroskopis (nilon/polimer).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih variansi delta_sigma^2 = sigma_lini^2 - sigma_lab^2 sebagai penalti lingkungan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan studi perbandingan ringkas di dua lingkungan (lab vs lini) saat terjadi komplain ketidaksinkronan data antara produksi dan QA [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Alat ukur optik yang memperoleh %GRR = 8% di ruang QA melonjak menjadi 28% di samping mesin press akibat getaran lantai 20 Hz. Latihan: sebutkan dua solusi isolasi getaran sederhana. Kunci: meja granit anti-getar atau pemindahan titik ukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain akustik atau fondasi struktur bangunan.</p>
  <h4>Keterkaitan</h4><p>Menutup faktor fisik sebelum masuk ke integrasi SPC Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dari Data MSA ke SPC dan Kapabilitas Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi bagaimana kesalahan pengukuran mendistorsi estimasi indeks kapabilitas (Cp, Cpk) dan memicu alarm palsu pada pengendalian proses statistik.</p>
  <details>
  <summary><h3>A. Dampak GRR terhadap Indeks Kapabilitas Teramati (C_p dan C_pk)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak grr terhadap indeks kapabilitas teramati (c_p dan c_pk) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung hubungan antara kapabilitas proses sejati dengan kapabilitas teramati yang tercemar kesalahan ukur.</p>
  <h4>Poin bahasan</h4><p>Penyusutan Cp akibat pembengkakan penyebut sigma_total; risiko gagal memenuhi target Cpk ≥ 1,33 akibat alat ukur buruk bukan mesin buruk.</p>
  <h4>Definisi &amp; notasi</h4><p>C_p_obs = C_p_true * akar(1 - (%GRR_SV/100)^2); atau sigma_true = akar(sigma_obs^2 - sigma_GRR^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menyalahkan mesin produksi karena Cpk = 1,15 tidak mencapai 1,33, koreksi terlebih dulu estimasi sigma dengan hasil MSA aktif [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika C_p_obs = 1,20 dan %GRR_SV = 40% (kontribusi variansi 16%), maka C_p_true = 1,20 / akar(1 - 0,16) = 1,20 / 0,9165 = 1,31. Hampir seperempat kekurangan kapabilitas berasal dari alat ukur. Latihan: hitung C_p_obs bila C_p_true = 1,50 dan %GRR_SV = 30%. Kunci: 1,50 * akar(0,91) = 1,431.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi lengkap peta kendali SPC (milik Buku 54).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan analisis alarm palsu di Bab 14/B.</p>
  </details>
  <details>
  <summary><h3>B. Alarm Palsu dan Kegagalan Deteksi pada SPC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alarm palsu dan kegagalan deteksi pada spc dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak pembengkakan variasi pengukuran terhadap peluang mendeteksi pergeseran rata-rata proses (beta error).</p>
  <h4>Poin bahasan</h4><p>Mengapa batas kendali yang melebar membuat pergeseran proses sulit terdeteksi; konsekuensi penundaan reaksi operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kendali teramati melebar sebanding faktor k_w = sigma_total / sigma_part = 1 / akar(1 - r_GRR^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa %GRR terlebih dulu sebelum mengubah aturan reaksi peta kendali atau memperbanyak ukuran subgrup [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika %GRR_SV = 60% (variansi 36%), batas kendali melebar 1 / akar(0,64) = 1,25 kali lipat—menurunkan kepekaan deteksi pergeseran proses secara drastis. Latihan: hitung faktor pelebaran jika %GRR_SV = 20%. Kunci: 1 / akar(0,96) = 1,021.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan kurva OC lengkap peta Xbar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konsep pelemahan sinyal EMP III Bab 12/B.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan Akurasi Ukur untuk Proses Berkapabilitas Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kebutuhan akurasi ukur untuk proses berkapabilitas tinggi dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami paradoks bahwa semakin stabil dan presisi proses manufaktur, semakin sulit sistem ukur mencapai %StudyVar kurang dari 10%.</p>
  <h4>Poin bahasan</h4><p>Fenomena pabrik kelas dunia (Six Sigma, C_p ≥ 2,0); mengapa target %Tolerance menjadi lebih masuk akal untuk pemantauan rutin.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk target %SV ≤ 10% pada C_p = 2,0, dibutuhkan %Tolerance ≤ 10% / 2 = 5% (P/T ≤ 0,05).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan evaluasi ganda (%Tol dan %SV) serta pertimbangkan apakah perbaikan alat lebih berharga daripada mengendalikan penyebab khusus proses [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proses C_p = 2,50, pencapaian %SV = 10% menuntut alat dengan P/T ≤ 0,04—biayanya bisa melonjak eksponensial padahal tingkat cacat sudah di bawah 1 ppm. Latihan: hitung P/T yang diperlukan agar %SV = 20% saat C_p = 2,0. Kunci: 0,10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengizinkan penurunan standar kualitas pada produk berisiko tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks praktis sebelum membahas guard banding Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Variasi Pengukuran dalam Audit Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan variasi pengukuran dalam audit pemasok dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa laporan kapabilitas pemasok untuk mendeteksi apakah data terlalu mulus atau terlalu kasar akibat sistem ukur tidak tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Tanda bahaya data kapabilitas tanpa laporan MSA terlampir; pengujian kesesuaian antara pabrik pemasok dan pelanggan (gage correlation).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih rata-rata pengukuran pemasok vs pelanggan d_pp = x_bar_pelanggan - x_bar_pemasok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan pemasok melampirkan ringkasan MSA terbaru bersama setiap studi kapabilitas awal (PPAP) sebelum menyetujui lot pertama [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok melaporkan Cpk = 1,67 sedangkan inspeksi masuk pabrik pelanggan mencatat Cpk = 0,95. Studi korelasi mengungkap offset bias +0,018 mm akibat perbedaan kalibrasi datum antar-pabrik. Latihan: dokumen apa yang harus diverifikasi sebelum memercayai Cpk pemasok? Kunci: hasil MSA/kalibrasi terbaru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme hukum kontrak pengadaan pemasok.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke tata kelola sistem ukur lintas lokasi Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Harus Memperbaiki Mesin vs Memperbaiki Alat Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan harus memperbaiki mesin vs memperbaiki alat ukur dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan alokasi anggaran teknik yang rasional berdasarkan dekomposisi variansi total.</p>
  <h4>Poin bahasan</h4><p>Prioritas Pareto variansi: proporsi kontribusi mesin vs alat ukur; kalkulasi pengembalian investasi peningkatan kualitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan variansi maksimum bila alat sempurna = 1 - (sigma_part^2 / sigma_total^2) = %Cont_GRR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika %Cont_GRR kurang dari 5%, fokuskan seluruh anggaran pada perbaikan proses mesin; jika %Cont_GRR lebih dari 25%, dahulukan perbaikan sistem pengukuran [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini memiliki sigma_total = 0,050 mm dengan %Cont_GRR = 4% (%SV = 20%). Bahkan alat ukur sempurna tanpa galat hanya menurunkan sigma_total menjadi 0,049 mm. Investasi terbaik ada pada stabilitas mesin. Latihan: hitung sigma_total jika %Cont_GRR = 36% dan sigma_total awal = 0,050 mm dihilangkan seluruh galat ukurnya. Kunci: 0,040 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tidak memasukkan biaya scrap aktual dan reputasi merek.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengambilan keputusan Bab 15 dan Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Guard Banding, Ketidakpastian, dan Risiko Salah Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana menerjemahkan hasil Gage R&amp;R dan ketidakpastian ukur ke dalam aturan terima/tolak yang melindungi pelanggan dari cacat lolos.</p>
  <details>
  <summary><h3>A. Konsep Risiko Konsumen (Alpha) dan Risiko Produsen (Beta)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konsep risiko konsumen (alpha) dan risiko produsen (beta) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsekuensi salah terima produk cacat dan salah tolak produk baik akibat adanya zona ketidakpastian di sekitar batas spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Kesalahan tipe I (false reject) dan tipe II (false accept); mengapa benda tepat di garis batas USL memiliki peluang 50% salah keputusan tanpa guard band.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas penerimaan salah P_FA di sekitar batas spesifikasi bergantung pada rasio ketidakpastian diperluas U terhadap toleransi T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah karakteristik termasuk kritis keselamatan (prioritaskan tekan risiko konsumen) atau bernilai tinggi (seimbangkan risiko produsen) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada produk berdimensi sejati tepat di USL = 10,000 mm dengan sigma_GRR = 0,005 mm, 50% benda yang sedikit melebihi batas tetap terbaca ≤ 10,000 mm dan lolos ke pelanggan. Latihan: apa nama risiko lolosnya produk cacat ke pelanggan? Kunci: risiko konsumen (false accept).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalkulasi integrasi bivariat penuh JCGM 106:2012.</p>
  <h4>Keterkaitan</h4><p>Mendasari penentuan lebar guard band di subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Keputusan Guard Banding (Simple vs Guarded Acceptance)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aturan keputusan guard banding (simple vs guarded acceptance) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyempitan batas penerimaan internal sebesar lebar guard band g untuk menjamin tingkat kepercayaan kesesuaian spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Simple acceptance (shared risk, g = 0); guarded acceptance (g = U atau g = 0,5*U); guarded rejection (untuk uji ulang sengketa).</p>
  <h4>Definisi &amp; notasi</h4><p>USL_acc = USL - g; LSL_acc = LSL + g; standar umum ISO 14253-1 menggunakan g = U = 2 * u_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan aturan keputusan secara eksplisit pada kontrak atau prosedur inspeksi sebelum memeriksa sampel pertama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Batas spesifikasi [9,80; 10,20] mm dengan ketidakpastian U = 0,02 mm menggunakan guarded acceptance g = U memberi batas terima internal [9,82; 10,18] mm. Latihan: hitung lebar pita terima efektif jika T = 0,40 mm dan g = 0,02 mm di kedua sisi. Kunci: 0,36 mm (90%).</p>
  <h4>Batas Cakupan</h4><p>Pemakaian guard band terlalu lebar meningkatkan scrap/rework semu bila alat ukur belum ditingkatkan.</p>
  <h4>Keterkaitan</h4><p>Membandingkan pendekatan ISO 14253-1 dengan Probable Error Wheeler (Bab 12/C).</p>
  </details>
  <details>
  <summary><h3>C. Menghubungkan sigma_GRR dengan Ketidakpastian Diperluas (U)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghubungkan sigma_grr dengan ketidakpastian diperluas (u) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hasil studi Gage R&amp;R menjadi estimasi praktis komponen ketidakpastian standar tipe A untuk analisis kesesuaian.</p>
  <h4>Poin bahasan</h4><p>Kombinasi u_A dari studi GRR dengan u_B (kalibrasi, resolusi, termal) secara RSS; faktor cakupan k = 2 (~95,45%).</p>
  <h4>Definisi &amp; notasi</h4><p>u_c = akar(sigma_GRR^2 + u_cal^2 + u_res^2 + u_temp^2); U = k * u_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan komponen yang sudah masuk dalam sigma_GRR (seperti resolusi pada pembacaan berulang) tidak dihitung ganda pada u_c [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sigma_GRR = 0,008 mm, u_cal = 0,003 mm, dan u_temp = 0,005 mm, maka u_c = akar(64+9+25)*10^-3 = 0,0099 mm dan U (k=2) = 0,0198 mm. Latihan: hitung U bila u_c = 0,012 mm dan k = 2. Kunci: 0,024 mm.</p>
  <h4>Batas Cakupan</h4><p>Untuk penurunan anggaran ketidakpastian ISO/IEC 17025 lengkap, rujuk Buku 23.</p>
  <h4>Keterkaitan</h4><p>Mendukung penentuan toleransi inspeksi di Bab 15/B.</p>
  </details>
  <details>
  <summary><h3>D. TUR (Test Uncertainty Ratio) dalam Verifikasi Alat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tur (test uncertainty ratio) dalam verifikasi alat dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecukupan alat kalibrasi/inspeksi terhadap toleransi benda menggunakan rasio klasik TUR 4:1.</p>
  <h4>Poin bahasan</h4><p>Makna TUR ≥ 4:1; konsekuensi ketika TUR turun di bawah 4:1 (kebutuhan guard banding lebih ketat atau persetujuan pelanggan).</p>
  <h4>Definisi &amp; notasi</h4><p>TUR = (T / 2) / U_95 (untuk toleransi simetris ±T/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung TUR sebelum menetapkan penerimaan shared risk; jika TUR kurang dari 4:1, aktifkan guard band berbasis probabilitas risiko [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Toleransi ±0,040 mm diukur dengan sistem yang memiliki U_95 = 0,010 mm menghasilkan TUR = 0,040 / 0,010 = 4:1 (batas klasik diterima). Latihan: hitung TUR bila toleransi ±0,020 mm dan U_95 = 0,008 mm. Kunci: 2,5:1 (perlu guard band).</p>
  <h4>Batas Cakupan</h4><p>TUR 4:1 adalah aturan praktis tradisional yang tidak otomatis menjamin risiko false accept kurang dari 2% pada semua distribusi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metrik %Tolerance dan P/T Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Sengketa Pengukuran antara Departemen atau Vendor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menangani sengketa pengukuran antara departemen atau vendor dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan protokol teknis objektif ketika hasil uji dua laboratorium atau antara produksi dan QA berbeda melewati batas spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kompatibilitas nilai E_n (normalized error); pengujian silang pada benda acuan sama; aturan eskalasi ke laboratorium terakreditasi.</p>
  <h4>Definisi &amp; notasi</h4><p>E_n = |x_1 - x_2| / akar(U_1^2 + U_2^2); hasil kompatibel bila |E_n| ≤ 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_n terlebih dulu sebelum menyalahkan salah satu pihak; bila |E_n| lebih dari 1,0, selidiki bias, suhu, dan datum penjepitan bersama-sama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>QA mengukur 10,012 mm (U_1 = 0,010 mm) dan vendor mengukur 10,002 mm (U_2 = 0,008 mm). Maka E_n = 0,010 / akar(0,000100 + 0,000064) = 0,78 (≤ 1,0, artinya kedua hasil masih kompatibel secara metrologi). Latihan: hitung E_n bila selisih 0,020 mm dengan U sama. Kunci: 1,56 (tidak kompatibel).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan klausul arbitrase legal dalam kontrak bisnis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tindakan korektif menyeluruh di Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perbaikan Sistem Pengukuran Gagal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan taktik rekayasa praktis untuk menurunkan nilai %GRR dari zona merah (> 30%) atau kuning menuju zona hijau (kurang dari 10%) secara hemat biaya.</p>
  <details>
  <summary><h3>A. Prioritas Perbaikan Berdasarkan Dekomposisi Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prioritas perbaikan berdasarkan dekomposisi akar masalah dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan intervensi teknis sesuai kontribusi variansi terbesar agar tidak membuang biaya pada faktor kecil.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan perbaikan: resolusi rendah -> ganti alat; bias/linearitas -> kalibrasi/servis; EV tinggi -> fixture/alat; AV tinggi -> SOP/pelatihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan sigma_GRR maksimum akibat mengeliminasi satu komponen diukur melalui selisih kuadrat variansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari komponen yang menyumbang lebih dari 50% variansi GRR sebelum menyentuh faktor sekunder [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sigma_EV = 0,020 mm dan sigma_AV = 0,005 mm (sigma_GRR = 0,0206 mm), menghilangkan seluruh AV hanya menurunkan GRR menjadi 0,020 mm (turun 3%). Fokus wajib pada EV. Latihan: berapa % penurunan GRR bila EV dipangkas separuh menjadi 0,010 mm? Kunci: menjadi 0,0112 mm (turun 45,7%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis keandalan umur pakai komponen instrumen (milik rumpun Teknik Keandalan).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil diagnosis Bab 5/E.</p>
  </details>
  <details>
  <summary><h3>B. Standardisasi SOP Kerja dan Visual One-Point Lesson</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada standardisasi sop kerja dan visual one-point lesson dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan variasi operator (AV) melalui petunjuk kerja visual yang menghapus ambiguitas posisi, orientasi, dan cara baca.</p>
  <h4>Poin bahasan</h4><p>Foto orientasi datum; langkah pembersihan; urutan pembacaan; batasan gaya tangan dan penggunaan instrumen bantu.</p>
  <h4>Definisi &amp; notasi</h4><p>Target pasca-SOP: rasio AV terhadap GRR turun di bawah 20% dalam studi verifikasi ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati langsung cara ketiga operator mengukur saat studi berlangsung; dokumentasikan praktik terbaik yang paling stabil ke dalam OPL satu halaman di stasiun kerja [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Ketidaksesuaian titik ukur diameter poros berundak oleh 3 operator dikurangi lewat foto panah posisi 5 mm dari bahu poros, menurunkan %AV dari 26% menjadi 6%. Latihan: apa keunggulan OPL visual dibanding teks SOP panjang? Kunci: cepat dipahami dan langsung dieksekusi di stasiun kerja.</p>
  <h4>Batas Cakupan</h4><p>SOP tidak memperbaiki keausan mekanis atau resolusi alat.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pelatihan praktis pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pemeliharaan, Penyetelan, dan Upgrade Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemeliharaan, penyetelan, dan upgrade instrumen dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan instrumen cukup diservis/kalibrasi ulang dan kapan wajib diganti ke teknologi dengan akurasi lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelonggaran mekanis, baterai lemah, anvil tergores; perbandingan biaya upgrade jangka sorong -> mikrometer -> bore gage -> CMM.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya terhadap penurunan %GRR sebagai dasar pengajuan modal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coba servis/penyetelan dan pembersihan mekanis terlebih dulu sebelum mengajukan pembelian peralatan baru berbiaya besar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian pegas penekan dan pembersihan serbuk besi pada dial bore gage memangkas EV dari 0,014 mm menjadi 0,005 mm tanpa membeli unit baru. Latihan: sebutkan 3 komponen fisik yang sering aus pada mikrometer. Kunci: permukaan anvil, ujung spindle, dan ulir sekrup.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perbaikan desain produk atau pelonggaran toleransi gambar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi pengurangan ketidakpastian Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Peningkatan Toleransi atau Desain Fitur Mudah Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peningkatan toleransi atau desain fitur mudah ukur dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkaji kemungkinan rekayasa ulang toleransi atau penambahan datum ukur yang lebih ramah inspeksi ketika alat presisi terlalu mahal.</p>
  <h4>Poin bahasan</h4><p>Tinjauan bersama tim desain (DFM/DFI); verifikasi bahwa toleransi yang terlalu ketat (over-tolerancing) tidak memiliki fungsi mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak pelonggaran toleransi T terhadap %GRR_Tol berbanding terbalik: %Tol_baru = %Tol_lama * (T_lama / T_baru).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan kajian desain hanya jika fungsi produk dan analisis tumpukan toleransi tetap aman terpenuhi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang pengikat non-kritis yang diberi toleransi ±0,02 mm membuat %GRR_Tol = 35%. Setelah tim desain memvalidasi fungsi baut, toleransi dilonggarkan ke ±0,05 mm sehingga %GRR_Tol langsung turun menjadi 14%. Latihan: hitung %GRR_Tol baru bila T naik dua kali lipat dari nilai awal 24%. Kunci: 12%.</p>
  <h4>Batas Cakupan</h4><p>Dilarang melonggarkan toleransi fitur keselamatan tanpa validasi rekayasa resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup opsi desain sebelum membahas strategi tata kelola Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Ulang Pasca-Perbaikan dan Pembuktian Dampak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi ulang pasca-perbaikan dan pembuktian dampak dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan studi Gage R&amp;R konfirmasi pasca-perbaikan untuk membuktikan secara statistik bahwa intervensi berhasil.</p>
  <h4>Poin bahasan</h4><p>Penggunaan benda kerja pembanding yang sama bila tersedia; dokumentasi sebelum-sesudah (before/after) %GRR, ndc, dan peta Xbar-R.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji rasio variansi F = sigma_GRR_lama^2 / sigma_GRR_baru^2 untuk memastikan penurunan signifikan bukan kebetulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menutup tindakan korektif (CAPA) sebelum hasil studi konfirmasi terverifikasi lulus dan SOP baru diterapkan ke seluruh shift [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah perbaikan fixture, sigma_GRR turun dari 0,018 mm (df=30) ke 0,009 mm (df=30). Rasio F = (0,018/0,009)^2 = 4,00 (> F_0,05;30,30 ≈ 1,84), membuktikan perbaikan signifikan secara statistik. Latihan: hitung F jika sigma_GRR turun dari 0,015 ke 0,010 mm. Kunci: 2,25.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan penjadwalan audit jangka panjang (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penutupan proyek peningkatan mutu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penjadwalan Ulang MSA dan Tata Kelola Sistem Ukur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kapan studi MSA wajib diulang, bagaimana memelihara daftar status sistem ukur pabrik, dan cara menghadapi audit sistem mutu.</p>
  <details>
  <summary><h3>A. Pemicu Wajib Pengulangan Studi MSA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemicu wajib pengulangan studi msa dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi terencana dan tidak terencana yang secara otomatis membatalkan validitas hasil Gage R&amp;R lama.</p>
  <h4>Poin bahasan</h4><p>Pemicu perubahan: perbaikan/servis besar alat, jatuh/benturan, pembaruan software CMM, pergantian operator baru, revisi toleransi gambar, atau perubahan material.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval tinjauan periodik (mis. tahunan untuk SC/CC, 2–3 tahun untuk fitur standar) dalam matriks rencana kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel pemicu pengulangan MSA yang terhubung langsung ke sistem pengendalian perubahan (ECN) dan pemeliharaan alat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Revisi toleransi poros dari ±0,050 mm menjadi ±0,020 mm langsung melipatgandakan %GRR_Tol sebesar 2,5 kali sehingga MSA lama tidak sah dan wajib diulang sebelum produksi berjalan. Latihan: sebutkan dua pemicu non-jadwal pengulangan MSA. Kunci: benturan/servis alat dan operator baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan jadwal kalibrasi fisik ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Mencegah dokumen MSA kedaluwarsa saat audit.</p>
  </details>
  <details>
  <summary><h3>B. Memelihara Matriks Status Gage dan Rencana Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memelihara matriks status gage dan rencana kendali dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun registri induk sistem pengukuran pabrik yang melacak masa berlaku kalibrasi, nilai %GRR terbaru, dan karakteristik terhubung.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: ID_Alat, Lokasi, Karakteristik, Toleransi, Resolusi, Status_Kalibrasi, %GRR_SV, %GRR_Tol, ndc, Tanggal_MSA, Jadwal_Ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kepatuhan = (jumlah alat berstatus MSA aktif lulus / total alat pada rencana kendali) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau daftar induk setiap kuartal untuk mengidentifikasi alat yang mendekati batas masa berlaku 60 hari ke depan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 45 alat ukur di rencana kendali lini permesinan, 42 memiliki MSA aktif lulus dan 3 kedaluwarsa (kepatuhan 93,3%); sistem memberi peringatan otomatis untuk menjadwalkan ulang 3 alat tersebut. Latihan: berapa % kepatuhan bila 36 dari 40 alat lulus aktif? Kunci: 90%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak ERP/CMMS penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan administrasi mutu ke dokumen audit Bab 17/D.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Antara (Intermediate Check) untuk Menghemat Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada verifikasi antara (intermediate check) untuk menghemat biaya dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pemeriksaan stabilitas cepat harian atau mingguan agar interval studi Gage R&amp;R penuh tetap efisien.</p>
  <h4>Poin bahasan</h4><p>Penggunaan benda acuan tunggal (check standard/master part) untuk mengecek bias dan repeatability singkat di antara periode kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas peringatan intermediate check umumnya ±2*sigma_EV dan batas tindakan ±3*sigma_EV terhadap nilai baseline.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan check standard 3 menit di awal shift pada alat ukur kritis untuk mendeteksi kerusakan lebih dini sebelum ratusan produk cacat dihasilkan [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek harian ring gage 25,000 mm menggunakan bore gage memberi alert ketika bacaan melonjak ke 25,009 mm (+3*sigma), langsung menyelamatkan satu shift produksi dari kesalahan penyetelan. Latihan: apa manfaat utama intermediate check dibanding menunggu kalibrasi tahunan? Kunci: deteksi dini drift/kerusakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi resmi berkala.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemantauan stabilitas Bab 3/D.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan Audit Mutu (IATF 16949, ISO 9001, ISO/IEC 17025)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kesiapan audit mutu (iatf 16949, iso 9001, iso/iec 17025) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan dokumen bukti MSA yang paling sering diperiksa oleh auditor eksternal beserta kesalahan dokumentasi yang umum ditemukan.</p>
  <h4>Poin bahasan</h4><p>Bukti wajib: data mentah, grafik Xbar-R/residual, laporan hasil %GRR dan ndc, bukti persetujuan zona kuning, serta kualifikasi personel.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan penuh: setiap baris rencana kendali yang memuat fitur kritis harus merujuk pada satu studi MSA valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit internal berkala dengan menelusuri 5 karakteristik kritis secara acak dari gambar teknik -> rencana kendali -> data mentah MSA -> catatan pelatihan operator [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan mayor audit paling umum bukan %GRR tinggi, melainkan ketidakcocokan toleransi di laporan MSA dengan gambar teknik revisi terbaru atau penggunaan alat berlabel 'untuk referensi' dalam keputusan lulus/gagal. Latihan: sebutkan dua dokumen wajib dalam folder bukti MSA. Kunci: data mentah perhitungan dan bukti kualifikasi/persetujuan zona marginal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur akreditasi penuh ISO/IEC 17025 (milik Buku 30).</p>
  <h4>Keterkaitan</h4><p>Menutup aspek tata kelola sebelum masuk studi kasus Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Program Sertifikasi dan Kalibrasi Keterampilan Inspektur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada program sertifikasi dan kalibrasi keterampilan inspektur dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelenggarakan pelatihan berkala dan uji profisiensi internal bagi operator ukur baru maupun lama untuk menjaga AV rendah.</p>
  <h4>Poin bahasan</h4><p>Onboarding operator baru dengan studi perbandingan terhadap mentor ahli; penyegaran tahunan teknik baca dan pembersihan; pencatatan matriks kompetensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat lulus onboarding: deviasi rata-rata terhadap nilai acuan ≤ 1*sigma_EV dan tidak ada kesalahan paralaks/datum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 5 benda uji acuan rahasia saat pelatihan operator baru untuk langsung memvalidasi teknik pengukuran sebelum dilepas ke lini [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sertifikasi praktis 2 jam dengan uji langsung 5 poros mengurangi selisih operator baru dari 0,022 mm menjadi 0,004 mm sebelum memasuki shift pertama. Latihan: kapan operator lama wajib mengikuti penyegaran keterampilan? Kunci: saat AV meningkat tajam atau pasca-revisi SOP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen SDM penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13/D dan Bab 16/B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu MSA di Industri Manufaktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua skenario studi kasus lengkap dari pengumpulan data mentah, diagnosis statistik, hingga tindakan korektif nyata di lantai produksi.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Diameter Bore Silinder (Crossed Gage R&amp;R)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 1: diameter bore silinder (crossed gage r&amp;r) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kasus nyata pengukuran diameter lubang blok mesin dengan dial bore gage oleh tiga operator yang awalnya gagal di zona merah.</p>
  <h4>Poin bahasan</h4><p>Deskripsi data 10 benda x 3 operator x 3 ulangan; pemeriksaan R-chart dan grafik interaksi; identifikasi AV dominan akibat teknik goyangan (rocking).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi awal: %GRR_SV = 38%, %GRR_Tol = 29%, ndc = 3; kondisi akhir: %GRR_SV = 14%, %GRR_Tol = 9%, ndc = 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak perubahan langkah demi langkah: verifikasi resolusi 0,001 mm, koreksi datum seating, pembuatan SOP video 90 detik, dan ANOVA ulang [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan toleransi T = 0,040 mm, sigma_GRR awal 0,00193 mm (%Tol = 29%) turun menjadi 0,00060 mm (%Tol = 9%) setelah standardisasi teknik titik balik minimum. Latihan: hitung rasio pengurangan variansi GRR pada kasus ini. Kunci: (0,00193/0,00060)^2 ≈ 10,35 kali lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Data disederhanakan untuk kejelasan langkah pembelajaran.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, Bab 5, Bab 7, Bab 11, dan Bab 16.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Ketebalan Lapisan Pelapisan Elektroplating</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 2: ketebalan lapisan pelapisan elektroplating dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi alat ukur ketebalan XRF pada lapisan nikel menggunakan analisis linearitas, bias, dan studi Gage R&amp;R otomatis.</p>
  <h4>Poin bahasan</h4><p>Verifikasi bias pada 5 ketebalan standar foil (2, 5, 10, 20, 50 mikrometer); deteksi non-linearitas minor di atas 30 mikrometer; evaluasi siklus pemuatan ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan regresi b_1 = 0,022 pada variasi proses 20 mikrometer memberi %Linearitas = 2,2%; %GRR_SV = 8,5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pengaruh geometri posisi benda dari kesalahan tabung XRF; lakukan penyesuaian kurva kalibrasi multi-titik bila linearitas melebihi 5% [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi ulang dua titik pada rentang 10–50 mikrometer memangkas bias di titik 50 mikrometer dari +1,4 menjadi +0,2 mikrometer. Latihan: jika %GRR_SV = 8,5%, hitung ndc. Kunci: floor(1,41 * akar(1/0,085^2 - 1)) = 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan fisika fluoresensi sinar-X.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3/C (linearitas) dan Bab 8/C (sistem otomatis).</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Inspeksi Visual Permukaan Komponen Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 3: inspeksi visual permukaan komponen elektronik dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus tingginya klaim pelanggan (miss rate 14%) akibat kriteria cacat solder dan goresan yang ambigu antar-shift.</p>
  <h4>Poin bahasan</h4><p>Pengumpulan 50 papan PCB terkalibrasi (20 cacat, 30 baik) dinilai 3 inspektur x 2 putaran; analisis matriks konfusi dan Fleiss Kappa.</p>
  <h4>Definisi &amp; notasi</h4><p>Awal: efektivitas = 82%, Miss Rate = 14%, Kappa = 0,54; pasca-perbaikan papan sampel batas &amp; lampu 1.200 lux: efektivitas = 94%, Miss Rate = 3%, Kappa = 0,83.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sampel yang paling sering menimbulkan ketidaksepakatan untuk dijadikan batas acuan visual permanen di meja inspeksi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 85% kesalahan terjadi pada 6 papan borderline antara panjang retak 0,2 mm dan 0,5 mm. Penambahan kaca pembesar 5x dan foto batas menuntaskan sengketa. Latihan: berapa persentase peningkatan efektivitas? Kunci: 94% - 82% = 12 poin persentase.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman mesin AOI.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh kerangka Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Uji Tarik Las Titik Destruktif (Nested MSA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada studi kasus 4: uji tarik las titik destruktif (nested msa) dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan desain nested pada pengujian destruktif sambungan las pelat otomotif untuk menilai kesetaraan dua mesin uji tarik.</p>
  <h4>Poin bahasan</h4><p>Pemilihan 12 lot homogen berisi masing-masing 3 kupon las (6 lot per mesin); pemisahan MS_error dan MS_lot(mesin); catatan batas atas %GRR.</p>
  <h4>Definisi &amp; notasi</h4><p>MS_error = 420 N^2, MS_lot = 2.850 N^2, r = 3 sehingga sigma_EV = 20,5 N dan sigma_lot = akar((2850-420)/3) = 28,5 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan selalu %GRR terhadap toleransi kekuatan minimum sekaligus peringatan ketercampuran variasi lokal las [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan variasi total akar(20,5^2 + 28,5^2) = 35,1 N, rasio sigma_EV/sigma_total = 58% karena variasi las dalam lot kecil masih signifikan. Uji kesetaraan menunjukkan kedua mesin tidak berbeda signifikan (p = 0,31). Latihan: hitung sigma_EV jika MS_error = 400 N^2. Kunci: 20 N.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis metalografi patahan las.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kerangka Bab 9 secara nyata.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pelajaran Praktis dan Jebakan Umum Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar pelajaran praktis dan jebakan umum studi kasus dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pola kegagalan berulang di lantai pabrik Indonesia agar pembaca dapat mendeteksi masalah MSA dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p>Jebakan memilih 10 benda berurutan dari 1 lot; mencampur angka 5,15 dan 6,0; mengabaikan suhu ruang; menghapus outlier tanpa investigasi; melupakan studi bias.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi 5 menit sebelum menandatangani laporan MSA akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan sejawat (peer review) oleh insinyur kualitas lain terhadap 5 butir jebakan tersebut sebelum mengarsipkan hasil studi [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik komponen motor mengulang 18 studi GRR dalam setahun hanya karena selalu mengambil 10 sampel dari palet yang sama—membuat variasi produk terlalu sempit dan %StudyVar selalu gagal. Latihan: sebutkan dua kesalahan paling sering dalam pelaporan MSA. Kunci: sampel tidak representatif dan salah membaca %Contribution sebagai %StudyVar.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan berbasis skenario umum manufaktur diskret.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi ke kerangka kerja otomasi dan ringkasan akhir Bab 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Otomasi Analisis, Pelaporan, dan Peta Jalan Praktik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur kerja terotomasi dari pengumpulan data hingga keputusan manajemen, termasuk template pelaporan terstandar dan transisi menuju studi kasus inspeksi terintegrasi (Buku 30).</p>
  <details>
  <summary><h3>A. Otomasi Perhitungan ANOVA dan Diagnostik dengan Skrip</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada otomasi perhitungan anova dan diagnostik dengan skrip dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur kerja komputasi berulang (reproducible) menggunakan spreadsheet tervalidasi atau skrip Python/R untuk menghindari salah rumus manual.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tab data mentah, validasi input, perhitungan MS/EMS, dan grafik diagnostik; uji benchmark hasil skrip terhadap tabel referensi AIAG MSA-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi selisih numerik validasi kurang dari 0,01% terhadap angka contoh manual AIAG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci sel rumus pada spreadsheet template dan simpan contoh dataset uji standar untuk memastikan pembaruan rumus tidak merusak hasil [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji benchmark template memakai dataset contoh AIAG (k=10, m=3, r=3) wajib mereproduksi nilai EV, AV, PV, dan %GRR hingga dua desimal di belakang koma sebelum dipakai produksi. Latihan: mengapa validasi template wajib dilakukan sekali saat dibuat? Kunci: mencegah kesalahan rumus sistematik di seluruh studi berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kode sumber perangkat lunak lengkap.</p>
  <h4>Keterkaitan</h4><p>Mendukung tata kelola efisiensi Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Merancang Laporan Eksekutif MSA Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merancang laporan eksekutif msa satu halaman dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil statistik kompleks menjadi satu halaman ringkas yang langsung menjawab: apakah alat ini layak dipakai dan apa tindakan selanjutnya.</p>
  <h4>Poin bahasan</h4><p>Empat kuadran laporan: identitas &amp; toleransi, metrik inti (%SV, %Tol, ndc, ICC), grafik kunci (Xbar-R, interaksi, dekomposisi variansi), serta keputusan/jadwal ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan biner tegas: LULUS / BERSYARAT (tulis kompensasi) / DITOLAK (tulis CAPA &amp; tenggat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menumpuk seluruh tabel data mentah di halaman pertama; lampirkan data mentah di halaman belakang untuk keterlacakan audit [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Manajer pabrik memerlukan kurang dari 30 detik membaca status hijau/kuning/merah, siapa penanggung jawab perbaikan, dan kapan tanggal studi konfirmasi berikutnya. Latihan: sebutkan empat komponen inti halaman pertama laporan MSA. Kunci: identitas alat, metrik utama, grafik diagnostik, dan keputusan/tindakan.</p>
  <h4>Batas Cakupan</h4><p>Format visual dapat disesuaikan standar dokumen perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil teknik ke pengambilan keputusan manajemen.</p>
  </details>
  <details>
  <summary><h3>C. Peta Jalan Implementasi MSA 90 Hari di Pabrik Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peta jalan implementasi msa 90 hari di pabrik baru dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan realistis pembangunan program MSA dari nol bagi pabrik kecil-menengah yang baru memulai sistem manajemen mutu.</p>
  <h4>Poin bahasan</h4><p>Hari 1–30: inventarisasi alat &amp; verifikasi kalibrasi/resolusi; Hari 31–60: MSA fitur kritis keselamatan &amp; pelatihan operator; Hari 61–90: perbaikan alat merah &amp; matriks jadwal ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas Pareto: 20% karakteristik kritis biasanya mencakup 80% risiko klaim pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan tim terlebih dulu pada 5–10 sistem ukur paling kritis sebelum memperluas ke seluruh katalog alat di bengkel [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik stamping skala menengah dengan 30 alat ukur memulai dengan 6 mikrometer dan 2 kaliper untuk fitur dudukan kritis di bulan pertama, mencapai 100% kepatuhan kritis dalam 30 hari. Latihan: mengapa verifikasi resolusi dilakukan di bulan pertama? Kunci: mencegah pemborosan studi GRR pada alat yang terlalu kasar.</p>
  <h4>Batas Cakupan</h4><p>Durasi dapat bervariasi tergantung ukuran pabrik dan jumlah shift.</p>
  <h4>Keterkaitan</h4><p>Berintegrasi dengan Buku 30 (Studi Kasus Inspeksi) dan Buku 52 (Sistem Manajemen Mutu).</p>
  </details>
  <details>
  <summary><h3>D. Integrasi MSA dalam Ekosistem Metrologi Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada integrasi msa dalam ekosistem metrologi industri dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi MSA di antara disiplin terkait: kalibrasi (Buku 23), toleransi/GD&amp;T (Buku 27), CMM (Buku 28), SPC (Buku 54), dan DoE (Buku 56).</p>
  <h4>Poin bahasan</h4><p>Urutan alur rekayasa ideal: gambar teknik -> seleksi alat &amp; resolusi -> kalibrasi/bias -> Gage R&amp;R -> guard banding -> pemantauan SPC -> DoE perbaikan proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kesiapan tiap gerbang mencegah kesalahan propagasi data ke tahap hilir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta alur lintas-buku ini untuk menyusun daftar periksa peluncuran produk baru (APQP) di departemen kualitas [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan mendeteksi %GRR = 45% pada fase APQP menyebabkan eksperimen DoE di fase produksi gagal mengidentifikasi faktor suhu karena sinyal tertutup noise alat ukur. Latihan: fase mana yang wajib lulus sebelum SPC dimulai? Kunci: kalibrasi/bias dan Gage R&amp;R.</p>
  <h4>Batas Cakupan</h4><p>Rincian teknis tiap buku tetangga dibahas di berkas masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan lintas rumpun dalam Bidang 02 Teknik Mesin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Akhir dan Ringkasan Istilah Kunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa validasi akhir dan ringkasan istilah kunci dalam kerangka evaluasi sistem pengukuran manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan cepat verifikasi mutu akhir dokumen MSA serta konsistensi glosarium istilah Indonesia-Inggris sebelum produksi.</p>
  <h4>Poin bahasan</h4><p>Ringkasan padanan istilah: repeatability (keterulangan), reproducibility (ketertiruan), bias (offset/bias), linearity (linearitas), stability (stabilitas), resolution (resolusi/daya pisah), distinct categories (ndc).</p>
  <h4>Definisi &amp; notasi</h4><p>Formula inti satu baris: sigma_GRR = akar(sigma_EV^2 + sigma_AV^2); %SV = 100*sigma_GRR/sigma_total; %Tol = 600*sigma_GRR/T; ndc = floor(1,41*sigma_part/sigma_GRR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi simbol, satuan SI, rujukan edisi standar [S1]–[S4], dan tanda tangan penanggung jawab teknis sebelum merilis laporan akhir MSA [S1][S2][S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Template glosarium memastikan istilah 'presisi' tidak tertukar dengan 'akurasi' saat tim teknik mempresentasikan temuan ke manajemen. Latihan: tulis padanan baku Bahasa Indonesia untuk repeatability dan reproducibility. Kunci: keterulangan dan ketertiruan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian rumus panjang dari bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi pembaca ke Blueprint Buku 30 (Studi Kasus Inspeksi: Dari Bengkel ke Laboratorium).</p>
  </details>
</details>
