<h1>SEM, EDS, dan Mikroskopi Lanjut</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 04. Material dan Metalurgi | Kelompok Pengujian Material dan Analisis Kegagalan | Blueprint Buku 51 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Scanning electron microscope (SEM): prinsip, mode SE (topografi) dan BSE (komposisi); EDS: analisis unsur titik, line scan, mapping; TEM pengantar; AFM pengantar; pemilihan instrumen berdasarkan pertanyaan; artefak dan kesalahan interpretasi; contoh aplikasi: inklusi, lapisan, dan topografi permukaan patah (penafsiran morfologi patah ada di Buku 52 (Material dan Metalurgi)). TIDAK membahas metalografi optik (milik Buku 50 (Material dan Metalurgi)), dan tidak membahas analisis kimia dan XRD (milik Buku 55 (Material dan Metalurgi)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Goldstein et al. (2018)</strong> — Joseph I. Goldstein, Dale E. Newbury, Joseph R. Michael, Nicholas W. M. Ritchie, John Henry J. Scott &amp; David C. Joy, <em>Scanning Electron Microscopy and X-Ray Microanalysis</em>, 4th ed., Springer, New York, 2018, ISBN 978-1-4939-6674-5.</li>
<li><strong>Williams &amp; Carter (2009)</strong> — David B. Williams &amp; C. Barry Carter, <em>Transmission Electron Microscopy: A Textbook for Materials Science</em>, 2nd ed., Springer, New York, 2009, ISBN 978-0-387-76500-6.</li>
<li><strong>ASM Handbook Vol. 10 (2019)</strong> — S. Lee Semiatin et al. (Ed.), <em>ASM Handbook, Volume 10: Materials Characterization</em>, ASM International, Materials Park, OH, 2019, ISBN 978-1-62708-181-8.</li>
<li><strong>Eaton &amp; West (2010)</strong> — Peter Eaton &amp; Paul West, <em>Atomic Force Microscopy</em>, Oxford University Press, Oxford, 2010, ISBN 978-0-19-957045-4.</li>
<li><strong>ASTM E1508-12a (2019)</strong> — ASTM International, <em>ASTM E1508-12a(2019): Standard Guide for Quantitative Analysis by Energy-Dispersive Spectroscopy</em>, West Conshohocken, PA, 2019.</li>
</ul>

<h2>Daftar Bab Buku 51</h2>

<details>
<summary><h2>Bab 1: Kedudukan Mikroskopi Lanjut dan Batas Resolusi</h2></summary>
<p><strong>Catatan:</strong> Bab pengantar ini menjelaskan mengapa mata dan mikroskop optik terbentur batas difraksi cahaya sehingga elektron dan probe mekanis diperlukan.</p>
<details>
<summary><h3>A. Batas Difraksi Abbe dan Mengapa Elektron Diperlukan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 1 (Kedudukan Mikroskopi Lanjut dan Batas Resolusi): Fondasi fisika gelombang untuk seluruh Bab 2–14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara kuantitatif batas resolusi mikroskop optik dibandingkan panjang gelombang elektron.</p>
<h4>Poin bahasan</h4><p>Resolusi minimum mikroskop dibatasi difraksi gelombang. Untuk cahaya tampak (<code>λ ≈ 550 nm</code>) dan lensa minyak (<code>NA = 1,4</code>), batas resolusi teoritis terhenti di sekitar <code>200–240 nm</code> (<code>0,61 × 550 / 1,4 ≈ 239,6 nm</code>). Elektron yang dipercepat oleh tegangan <code>V</code> memiliki panjang gelombang de Broglie jauh lebih pendek sehingga mampu menembus skala nanometer.</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan Abbe: <code>d_min = 0,61 λ / NA</code>; panjang gelombang de Broglie non-relativistik: <code>λ ≈ 1,226 / √V</code> (<code>nm</code>, <code>V</code> dalam volt) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis gelombang dan energi sumber. 2. Hitung <code>λ</code> (koreksi relativistik wajib bila <code>V ≥ 100 kV</code>). 3. Bandingkan batas teoritis terhadap ukuran fitur target.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>V = 20 kV</code>, <code>λ_e ≈ 0,0087 nm</code> (<code>~63.000×</code> lebih kecil dari cahaya hijau!). Di praktik SEM, aberasi lensa membatasi resolusi pada <code>~1–5 nm</code>, tetap <code>40–200×</code> lebih tajam dari optik. Latihan: berapa <code>λ_e</code> pada <code>V = 10 kV</code>? Jawaban: <code>1,226 / √10.000 = 0,0123 nm</code>.</p>
<h4>Batas Cakupan</h4><p>Dasar pemilihan instrumen antara optik (Buku 50), SEM, TEM, dan AFM.</p>
<h4>Keterkaitan</h4><p>Fondasi fisika gelombang untuk seluruh Bab 2–14.</p>
<h4>Kesalahan umum</h4><p>Mengira perbesaran layar digital tinggi otomatis meningkatkan resolusi optik asli.</p>
</details>
<details>
<summary><h3>B. Peta Perbandingan Instrumen: Optik, SEM, EDS, TEM, dan AFM</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 1 (Kedudukan Mikroskopi Lanjut dan Batas Resolusi): Peta besar yang merangkai SEM, EDS, TEM, dan AFM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan jenis informasi, skala resolusi, kedalaman fokus, dan kebutuhan preparasi tiap teknik mikroskopi.</p>
<h4>Poin bahasan</h4><p>Tidak ada satu mikroskop yang unggul di segala hal. <strong>Optik</strong> cepat untuk struktur mikro makro (<code>μm–mm</code>); <strong>SEM</strong> unggul untuk topografi <code>3D</code> dan komposisi area mikro; <strong>EDS</strong> mengukur komposisi unsur lokal; <strong>TEM</strong> menembus struktur kisi atom (<code>&lt; 0,1 nm</code>); <strong>AFM</strong> mengukur tinggi permukaan nyata hingga skala sub-nanometer.</p>
<h4>Definisi &amp; notasi</h4><p>Parameter pembanding utama: <em>resolusi lateral</em>, <em>kedalaman fokus (DOF)</em>, <em>sinyal keluaran</em>, dan <em>tebal sampel</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan pertanyaan analisis (morfologi, kimia, kristalografi, atau kekasaran <code>Z</code>). 2. Cocokkan ukuran fitur terhadap rentang resolusi instrumen. 3. Pastikan ketersediaan teknik preparasi sampel.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ingin melihat endapan karbida <code>20 nm</code> di batas butir baja, mikroskop optik gagal; pilih <strong>SEM</strong> untuk distribusi permukaan atau <strong>TEM</strong> untuk struktur kristal endapan. Latihan: instrumen mana yang langsung memberi data kekasaran <code>Ra</code> pada skala <code>5 nm</code>? Jawaban: <strong>AFM</strong>.</p>
<h4>Batas Cakupan</h4><p>Mengarahkan keputusan cepat sebelum Bab 15 (strategi pemilihan instrumen).</p>
<h4>Keterkaitan</h4><p>Peta besar yang merangkai SEM, EDS, TEM, dan AFM.</p>
<h4>Kesalahan umum</h4><p>Meminta uji TEM untuk mengukur panjang retak makro <code>20 mm</code> padahal cukup stereomikroskop.</p>
</details>
<details>
<summary><h3>C. Kedalaman Fokus (<em>Depth of Field</em>) Tinggi pada SEM</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 1 (Kedudukan Mikroskopi Lanjut dan Batas Resolusi): Penting untuk citra fraktografi yang akan ditafsirkan pada Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa citra permukaan patah dan serbuk tampak tajam tiga dimensi di SEM.</p>
<h4>Poin bahasan</h4><p>Mikroskop optik pada perbesaran <code>1.000×</code> memiliki kedalaman fokus kurang dari <code>1 μm</code> sehingga permukaan kasar tampak kabur. <strong>SEM</strong> memakai sudut divergensi berkas elektron yang sangat kecil (<code>α ≈ 2–10 mrad</code>), menghasilkan <strong>kedalaman fokus <code>100–500×</code> lebih besar</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Perkiraan DOF: <code>DOF ≈ d_resolusi / (2 · tan α)</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Perkecil bukaan <em>aperture</em> objektif (<code>α</code> turun). 2. Perbesar <em>working distance (WD)</em> bila diperlukan. 3. Catat kompromi turunnya arus berkas (<em>probe current</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>α = 5 mrad</code> dan ukuran piksel efektif <code>d = 0,2 μm</code>, maka <code>DOF ≈ 0,2 / (2 · 0,005) = 20 μm</code> (pada permukaan patah kasar, nilai praktis sering mencapai ratusan mikrometer saat perbesaran sedang). Latihan: bagaimana menaikkan DOF tanpa mengganti tegangan? Jawaban: memperbesar <em>WD</em> atau memperkecil diameter <em>aperture</em>.</p>
<h4>Batas Cakupan</h4><p>Fokus hanya pada optika geometri berkas elektron.</p>
<h4>Keterkaitan</h4><p>Penting untuk citra fraktografi yang akan ditafsirkan pada Buku 52.</p>
<h4>Kesalahan umum</h4><p>Menyetel <em>WD</em> terlalu pendek saat memotret permukaan patah curam sehingga separuh citra kabur.</p>
</details>
<details>
<summary><h3>D. Skala Ukuran Fitur Teknik dari Milimeter ke Sub-Nanometer</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 1 (Kedudukan Mikroskopi Lanjut dan Batas Resolusi): Melengkapi verifikasi kualitas citra pada Bab 6 dan Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan fitur nyata logam dan polimer dengan rentang perbesaran efektif masing-masing alat.</p>
<h4>Poin bahasan</h4><p>Rentang perbesaran berguna (<em>useful magnification</em>) ditentukan oleh resolusi instrumen dibandingkan batas resolusi mata manusia (<code>~0,1–0,2 mm</code>). Memperbesar citra melebihi batas ini hanya menghasilkan <strong>perbesaran kosong (empty magnification)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Perbesaran berguna maksimum: <code>M_max ≈ 0,1 mm / d_instrumen</code> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ketahui resolusi nyata alat (<code>d_instrumen</code>). 2. Hitung <code>M_max</code> agar tidak tertipu angka <code>100.000×</code> kosong. 3. Cantumkan selalu <em>scale bar</em> alih-alih hanya menulis perbesaran.</p>
<h4>Contoh &amp; latihan</h4><p>Jika SEM tungsten beroperasi dengan <code>d = 10 nm</code>, maka <code>M_max ≈ 100.000 nm / 10 nm = 10.000×</code>. Memotret pada <code>50.000×</code> hanya memperlebar buram! Latihan: berapa <code>M_max</code> untuk FE-SEM dengan <code>d = 1 nm</code>? Jawaban: <code>100.000×</code>.</p>
<h4>Batas Cakupan</h4><p>Standar pelaporan citra mikroskop di industri dan akademik.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi kualitas citra pada Bab 6 dan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menyimpan gambar tanpa <em>scale bar</em> sehingga ukuran objek mustahil diukur setelah dicetak.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Buku 51 vs Buku 50, Buku 52, dan Buku 55</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 1 (Kedudukan Mikroskopi Lanjut dan Batas Resolusi): Menghubungkan erat dengan Buku 50, 52, dan 55.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan batas peran instrumen mikroskopi lanjut terhadap metalografi optik, fraktografi, dan XRD.</p>
<h4>Poin bahasan</h4><p><strong>Buku 51</strong> membahas <strong>prinsip kerja, operasi, akuisisi sinyal, dan kendali artefak</strong> instrumen SEM, EDS, TEM, serta AFM. Metalografi optik konvensional dimiliki <strong>Buku 50</strong>, interpretasi mekanisme patah dimiliki <strong>Buku 52</strong>, dan uji kimia ruah/XRD dimiliki <strong>Buku 55</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga sumbu pembeda: <em>prinsip alat</em> (Buku 51) vs <em>interpretasi kegagalan</em> (Buku 52) vs <em>difraksi ruah</em> (Buku 55) (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan Buku 51 untuk menyetel <code>kV</code>, <code>WD</code>, detektor <code>SE/BSE</code>, dan validasi <code>EDS</code>. 2. Gunakan Buku 52 untuk menentukan <em>cleavage</em> atau striasi lelah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh aplikasi inklusi di Bab 17 hanya menunjukkan cara membedakan kontras <code>BSE</code> dan puncak unsur <code>EDS</code>, bukan menyimpulkan akar kegagalan struktural penuh. Latihan: di buku mana <em>stacking fault</em> XRD ruah dibahas? Jawaban: Buku 55.</p>
<h4>Batas Cakupan</h4><p>Penjaga fokus agar seluruh seri tidak tumpang tindih.</p>
<h4>Keterkaitan</h4><p>Menghubungkan erat dengan Buku 50, 52, dan 55.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan kesalahan setting instrumen SEM dengan bukti fisik kegagalan material.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Arsitektur Kolom Elektron dan Sumber Elektron SEM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen utama kolom SEM dari senjata elektron hingga lensa elektromagnetik dan sistem vakum tinggi.</p>
<details>
<summary><h3>A. Perbandingan Sumber Elektron: Tungsten, LaB₆, dan FEG</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 2 (Arsitektur Kolom Elektron dan Sumber Elektron SEM): Memengaruhi kualitas sinyal SE/BSE di Bab 4 dan 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jenis emitor elektron berdasarkan kecerahan (<em>brightness</em>), umur pakai, stabilitas arus, dan harga.</p>
<h4>Poin bahasan</h4><p>Sumber elektron menentukan seberapa terang dan kecil berkas dapat difokuskan. <strong>Tungsten hairpin (<code>W</code>)</strong> murah dan tangguh tetapi kurang terang; <strong><code>LaB₆</code></strong> menawarkan kecerahan <code>10×</code> lebih tinggi; <strong>Field Emission Gun (<code>FEG</code>, Schottky atau Cold)</strong> menghasilkan berkas nano paling tajam untuk resolusi tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Kecerahan berkas: <code>β = I_p / (A · Ω)</code> (<code>A/(cm²·sr)</code>); nilai tipikal <code>W ≈ 10⁵</code>, <code>LaB₆ ≈ 10⁶</code>, <code>FEG ≈ 10⁸–10⁹</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan target resolusi (<code>&gt; 10 nm</code> cukup <code>W</code>; <code>&lt; 2 nm</code> wajib <code>FEG</code>). 2. Evaluasi syarat vakum (<code>UHV</code> untuk <code>FEG</code>). 3. Cek biaya penggantian filamen tahunan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk laboratorium QC rutin otomotif yang hanya mengecek lapisan cat dan inklusi <code>&gt; 1 μm</code>, <strong>tungsten</strong> sangat ekonomis. Untuk riset katalis nanopartikel <code>5 nm</code>, <strong>FEG-SEM</strong> wajib dipilih. Latihan: mengapa <code>FEG</code> tidak mudah dipakai pada vakum buruk? Jawaban: ion gas sisa merusak ujung tip ultra-tajamnya.</p>
<h4>Batas Cakupan</h4><p>Dasar pemilihan perangkat keras laboratorium SEM.</p>
<h4>Keterkaitan</h4><p>Memengaruhi kualitas sinyal SE/BSE di Bab 4 dan 5.</p>
<h4>Kesalahan umum</h4><p>Menghidupkan filamen <code>LaB₆</code> tanpa menunggu tekanan vakum mencapai <code>&lt; 10⁻⁶ Torr</code>.</p>
</details>
<details>
<summary><h3>B. Lensa Kondensor, Lensa Objektif, dan <em>Aperture</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 2 (Arsitektur Kolom Elektron dan Sumber Elektron SEM): Kunci pengoperasian SEM pada Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami peran lensa elektromagnetik dalam mengecilkan diameter berkas (<em>demagnification</em>) dan mengatur arus <em>probe</em>.</p>
<h4>Poin bahasan</h4><p>Kolom SEM tidak memakai kaca, melainkan kumparan magnetik. <strong>Lensa kondensor</strong> mengecilkan berkas dan mengatur besar arus (<code>spot size</code>). <strong>Lensa objektif</strong> memfokuskan berkas tepat di permukaan sampel. <strong>Aperture</strong> memangkas sinar tepi untuk menekan aberasi sferis.</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan arus vs diameter titik ideal: <code>d_p ∝ √(I_p / β)</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih <em>spot size</em> kecil (<code>I_p</code> rendah) untuk resolusi <code>SE</code> maksimum. 2. Naikkan <em>spot size</em> (<code>I_p</code> tinggi) saat membutuhkan laju cacah <code>EDS</code> tinggi. 3. Pusatkan (<em>align</em>) <em>aperture</em> objektif sebelum memotret.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika beralih dari pemotretan <code>SE</code> resolusi tinggi ke peta <code>EDS</code>, menaikkan arus dari <code>50 pA</code> ke <code>1 nA</code> mempercepat akuisisi sinar-X hingga <code>20×</code>, tetapi diameter <em>probe</em> ikut melebar. Latihan: tanda visual <em>aperture</em> objektif belum terpusat saat memutar <em>focus knob</em>? Jawaban: gambar bergeser (<em>wobble</em>) ke kiri–kanan, bukan sekadar kabur–tajam.</p>
<h4>Batas Cakupan</h4><p>Prinsip optika elektron praktis tanpa derivasi medan magnetik rumit.</p>
<h4>Keterkaitan</h4><p>Kunci pengoperasian SEM pada Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan <em>aperture wobble alignment</em> sehingga citra selalu kabur meski fokus optimal.</p>
</details>
<details>
<summary><h3>C. Sistem Pemindaian (<em>Scan Coils</em>) dan Pembentukan Citra</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 2 (Arsitektur Kolom Elektron dan Sumber Elektron SEM): Berkaitan langsung dengan <em>frame integration</em> di Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana berkas elektron disapu dalam pola <em>raster</em> untuk membentuk piksel citra digital.</p>
<h4>Poin bahasan</h4><p>Kumparan defleksi (<em>scan coils</em>) menggerakkan berkas dari kiri ke kanan lalu turun baris demi baris (<em>raster</em>). Setiap titik <code>(x, y)</code> mencatat intensitas detektor selama <em>dwell time</em> tertentu. Rasio lebar sapuan di sampel terhadap lebar layar menghasilkan <em>perbesaran</em> (<code>M</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Perbesaran layar: <code>M = L_layar / L_sapuan</code>; waktu bingkai: <code>T_frame = N_x · N_y · t_dwell</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Atur resolusi piksel (<code>1024×768</code> atau <code>2048×1536</code>). 2. Pilih <code>t_dwell</code> cukup lama (<code>10–30 μs</code>) untuk menekan <em>noise</em>. 3. Hindari <em>charging</em> saat memindai sampel isolator.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk citra <code>1024 × 1024</code> piksel (<code>1.048.576</code> titik) dengan <code>t_dwell = 20 μs</code>, waktu tangkap satu bingkai murni sekitar <code>21,0 detik</code>. Latihan: jika lebar sapuan di sampel <code>50 μm</code> ditampilkan pada layar selebar <code>100 mm</code>, berapa perbesarannya? Jawaban: <code>100.000 / 50 = 2.000×</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada proses digitalisasi <em>raster</em> dan <em>noise</em>.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan <em>frame integration</em> di Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menyimpan gambar buram akibat <em>scan speed</em> terlalu cepat tanpa <em>averaging</em>.</p>
</details>
<details>
<summary><h3>D. Sistem Vakum Tinggi, <em>Low Vacuum</em>, dan <em>Environmental SEM</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 2 (Arsitektur Kolom Elektron dan Sumber Elektron SEM): Menghubungkan dengan teknik pencegahan <em>charging</em> di Bab 6 dan 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kebutuhan tekanan ruang sampel antara logam konduktif dan sampel biologis/isolator lembap.</p>
<h4>Poin bahasan</h4><p>Elektron cepat terserak oleh molekul udara sehingga kolom wajib bervakum tinggi (<code>10⁻⁵–10⁻⁷ Torr</code>). <strong>Mode Low Vacuum / VP-SEM</strong> memasukkan sedikit uap air atau nitrogen (<code>10–150 Pa</code>) di ruang sampel untuk menetralkan muatan listrik pada isolator tanpa pelapisan logam.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak bebas rata-rata elektron berkorelasi terbalik dengan tekanan gas <code>P</code> (<code>λ_mfp ∝ 1 / P</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>High Vacuum</em> untuk logam bersih dan resolusi tertinggi. 2. Pilih <em>Low Vacuum</em> untuk polimer, keramik, atau fosil tanpa <em>sputter coat</em>. 3. Gunakan detektor <code>GSED</code> atau <code>BSE</code> yang kompatibel tekanan rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam mode <em>VP-SEM</em> (<code>50 Pa</code>), ion positif gas sisa tertarik ke permukaan polimer bermuatan negatif sehingga citra stabil tanpa <em>charging</em>, tetapi resolusi dan akurasi titik <code>EDS</code> sedikit menurun akibat efek <em>skirt</em> berkas. Latihan: mengapa detektor <em>Everhart-Thornley</em> biasa tidak dinyalakan penuh pada mode <em>VP</em>? Jawaban: tegangan tinggi kolektor (<code>+10 kV</code>) memicu loncatan busur listrik (<em>arcing</em>) di gas.</p>
<h4>Batas Cakupan</h4><p>Panduan pemilihan atmosfer ruang sampel.</p>
<h4>Keterkaitan</h4><p>Menghubungkan dengan teknik pencegahan <em>charging</em> di Bab 6 dan 16.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sampel berminyak/basah ke ruang vakum tinggi sehingga mengontaminasi kolom.</p>
</details>
<details>
<summary><h3>E. Aberasi Utama: Sferis, Kromatik, dan Astigmatisme</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 2 (Arsitektur Kolom Elektron dan Sumber Elektron SEM): Diperlukan sebelum akuisisi citra resolusi tinggi Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali ciri visual cacat optika elektron dan cara koreksinya lewat <em>stigmator</em>.</p>
<h4>Poin bahasan</h4><p>Lensa elektromagnetik memiliki cacat bawaan: <strong>aberasi sferis (<code>C_s</code>)</strong> memfokuskan sinar tepi terlalu pendek; <strong>aberasi kromatik (<code>C_c</code>)</strong> muncul karena sebaran energi elektron; <strong>astigmatisme</strong> menarik berkas bulat menjadi elips sehingga citra memanjang ke arah tertentu.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran kontribusi aberasi: <code>d_s = 0,5 C_s α³</code>, <code>d_c = C_c (ΔE / E₀) α</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kurangi <code>α</code> untuk menekan <code>d_s</code> secara kubik! 2. Naikkan <code>E₀</code> agar <code>ΔE/E₀</code> mengecil (menekan <code>d_c</code>). 3. Putar <em>stigmator X–Y</em> hingga fitur tampak bulat tajam saat fokus.</p>
<h4>Contoh &amp; latihan</h4><p>Memotong sudut <code>α</code> separuhnya saja menurunkan aberasi sferis <strong><code>d_s</code> sebesar <code>8×</code></strong> (<code>0,5³ = 0,125</code>)! Sebaliknya, astigmatisme tidak bisa dihilangkan oleh <em>focus knob</em> saja; ciri khasnya adalah arah tarikan garis memutar <code>90°</code> ketika melewati titik fokus (<em>underfocus → overfocus</em>). Latihan: komponen mana yang dikoreksi rutin oleh operator setiap kali ganti sampel? Jawaban: <em>astigmatisme</em> (via <em>stigmator</em>).</p>
<h4>Batas Cakupan</h4><p>Diagnosa visual dan koreksi cepat di konsol SEM.</p>
<h4>Keterkaitan</h4><p>Diperlukan sebelum akuisisi citra resolusi tinggi Bab 17.</p>
<h4>Kesalahan umum</h4><p>Mengira astigmatisme adalah getaran lantai dan membiarkan gambar tampak miring kabur.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Interaksi Elektron dengan Materi dan Volume Interaksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi jantung fisika SEM/EDS: bagaimana elektron menembus, kehilangan energi, dan membangkitkan sinyal <code>SE</code>, <code>BSE</code>, serta sinar-X.</p>
<details>
<summary><h3>A. Bentuk Volume Interaksi Berbentuk Tetes Air (<em>Teardrop</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Dipakai langsung dalam pemilihan <code>kV</code> EDS (Bab 8) dan koreksi lapisan tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana hamburan elastis dan inelastis membentuk ruang sebaran elektron di bawah permukaan.</p>
<h4>Poin bahasan</h4><p>Saat berkas elektron menghantam sampel, elektron mengalami ribuan tumbukan. <strong>Hamburan elastis</strong> (oleh inti atom) membelokkan arah tanpa hilang banyak energi; <strong>hamburan inelastis</strong> (oleh elektron atom) menyerap energi hingga berhenti. Material <strong><code>Z</code> rendah</strong> menghasilkan bentuk <em>teardrop</em> dalam; <strong><code>Z</code> tinggi</strong> menghasilkan bentuk setengah bola dangkal.</p>
<h4>Definisi &amp; notasi</h4><p>Kedalaman penetrasi Kanaya–Okayama: <code>R_KO (μm) = 0,0276 · A · E₀^1,67 / (Z^0,89 · ρ)</code> (<code>E₀</code> dalam <code>keV</code>, <code>ρ</code> dalam <code>g/cm³</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat <code>A</code>, <code>Z</code>, <code>ρ</code> rata-rata material. 2. Masukkan tegangan percepatan <code>E₀</code> (<code>keV</code>). 3. Bandingkan <code>R_KO</code> terhadap ketebalan lapisan tipis atau ukuran inklusi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <strong>baja (<code>Fe</code>, <code>A=55,85, Z=26, ρ=7,87</code>)</strong> dengan <strong><code>E₀ = 20 keV</code></strong>: <code>R_KO ≈ 0,0276 × 55,85 × 148,9 / (18,17 × 7,87) ≈ 1,60 μm</code>. Pada <strong>aluminium (<code>Al</code>, <code>A=26,98, Z=13, ρ=2,70</code>)</strong>, <code>R_KO ≈ 4,2 μm</code>! Latihan: mengapa <code>E₀ = 20 keV</code> tidak cocok untuk mengukur lapisan tipis <code>TiN</code> setebal <code>0,5 μm</code>? Jawaban: elektron menembus jauh melewati lapisan hingga substrat.</p>
<h4>Batas Cakupan</h4><p>Fondasi fisika penentuan <code>kV</code> pada seluruh pengukuran SEM/EDS.</p>
<h4>Keterkaitan</h4><p>Dipakai langsung dalam pemilihan <code>kV</code> EDS (Bab 8) dan koreksi lapisan tipis.</p>
<h4>Kesalahan umum</h4><p>Menganggap sinyal EDS hanya berasal dari satu titik nol di permukaan.</p>
</details>
<details>
<summary><h3>B. Peta Zona Keluaran Sinyal: <code>SE</code>, <code>BSE</code>, dan Sinar-X Karakteristik</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Menghubungkan Bab 4, Bab 5, dan Bab 7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kedalaman asal sinyal <em>Secondary Electrons</em>, <em>Backscattered Electrons</em>, dan sinar-X.</p>
<h4>Poin bahasan</h4><p>Meski volume interaksi bisa sedalam <code>1–4 μm</code>, tidak semua sinyal berhasil lolos keluar. <strong><code>SE</code></strong> berenergi sangat rendah (<code>&lt; 50 eV</code>) sehingga hanya lolos dari <strong><code>~5–50 nm</code> paling atas</strong>. <strong><code>BSE</code></strong> berenergi tinggi sehingga lolos dari kedalaman <code>~0,1–0,3 R_KO</code>. <strong>Sinar-X karakteristik</strong> menembus hampir seluruh volume interaksi.</p>
<h4>Definisi &amp; notasi</h4><p>Hierarki resolusi lateral: <strong><code>SE</code> &gt; <code>BSE</code> &gt; Sinar-X (<code>EDS</code>)</strong> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>SE</code> untuk tepi tajam permukaan. 2. Gunakan <code>BSE</code> untuk membedakan fasa <code>Z</code> rata-rata. 3. Pastikan diameter partikel <code>&gt; 1–2 μm</code> untuk kuantifikasi <code>EDS</code> bebas sinyal substrat.</p>
<h4>Contoh &amp; latihan</h4><p>Jika menganalisis partikel oksida <code>200 nm</code> di atas baja pada <code>20 kV</code>, citra <strong><code>SE</code></strong> tampak tajam, namun spektrum <strong><code>EDS</code></strong> justru didominasi puncak <strong><code>Fe</code></strong> dari substrat baja di bawahnya! Latihan: sinyal mana yang paling dangkal asalnya? Jawaban: <strong>Secondary Electrons (<code>SE</code>)</strong> (selain elektron Auger).</p>
<h4>Batas Cakupan</h4><p>Pemahaman asal sinyal untuk mencegah salah tafsir komposisi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 4, Bab 5, dan Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mengukur komposisi nanopartikel dengan EDS pada <code>20 kV</code> dan melaporkan unsur substrat sebagai isi partikel.</p>
</details>
<details>
<summary><h3>C. Pengaruh Tegangan Percepatan (<code>E₀</code>) terhadap Resolusi dan Penetrasi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Rujukan utama untuk prosedur Bab 6 dan Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeimbangkan resolusi permukaan, rasio <em>edge effect</em>, dan eksitasi puncak sinar-X saat menyetel <code>kV</code>.</p>
<h4>Poin bahasan</h4><p>Menaikkan <strong><code>E₀</code></strong> memang mengecilkan ukuran berkas ideal dan memampukan eksitasi kulit atom dalam (<code>Kα</code> unsur berat), tetapi <strong>memperbesar volume interaksi secara drastis</strong> (<code>∝ E₀^1,67</code>). Akibatnya, detail permukaan tipis justru hilang tenggelam dan <em>charging</em> memburuk pada isolator.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio penetrasi saat <code>E₀</code> turun dari <code>20</code> ke <code>5 keV</code>: <code>(5 / 20)^1,67 ≈ 0,099</code> (<code>~10×</code> lebih dangkal!) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <strong><code>1–5 kV</code></strong> untuk detail permukaan polimer, nanolapisan, dan meminimalkan <em>charging</em>. 2. Gunakan <strong><code>15–20 kV</code></strong> untuk EDS rutin logam (rasio <em>overvoltage</em> <code>U = E₀ / E_c ≈ 2–3</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja <code>SS 316L</code> (<code>E_c Fe Kα = 7,11 keV</code>), tegangan <code>20 kV</code> memberi <em>overvoltage</em> <code>U = 20 / 7,11 = 2,81</code> yang optimal untuk EDS. Namun untuk memotret pori membran polimer <code>50 nm</code>, turun ke <strong><code>2 kV</code></strong> menampilkan detail tajam tanpa menembus pori. Latihan: berapa rasio penetrasi jika <code>E₀</code> dinaikkan dari <code>10 kV</code> ke <code>20 kV</code>? Jawaban: <code>2^1,67 ≈ 3,18×</code> lebih dalam.</p>
<h4>Batas Cakupan</h4><p>Aturan praktis pemilihan <code>kV</code> sesuai tujuan.</p>
<h4>Keterkaitan</h4><p>Rujukan utama untuk prosedur Bab 6 dan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>20 kV</code> untuk segala jenis sampel secara otomatis tanpa berpikir.</p>
</details>
<details>
<summary><h3>D. Energi <em>Crossover</em> <code>E₂</code> dan Fenomena <em>Charging</em> pada Isolator</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Terkait erat dengan artefak <em>charging</em> Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kapan elektron yang datang sama dengan elektron yang keluar sehingga isolator bebas muatan.</p>
<h4>Poin bahasan</h4><p>Koefisien emisi elektron total <strong><code>δ + η</code></strong> (gabungan <code>SE + BSE</code>) bergantung pada <code>E₀</code>. Pada tegangan sangat rendah (<code>E₀ ≈ 0,5–2 kV</code>, titik <em>crossover</em> <code>E₂</code>), <strong>jumlah elektron keluar menyamai elektron masuk (<code>δ + η = 1</code>)</strong>, sehingga sampel isolator tetap netral tanpa pelapisan logam.</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi netral muatan: <code>δ + η = 1</code> pada <code>E₀ = E₂</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Turunkan <code>E₀</code> perlahan menuju <code>1–2 kV</code> pada <em>FE-SEM</em>. 2. Bila layar mulai bergaris putih terang (muatan negatif), turunkan <code>kV</code> lagi. 3. Jika tetap bermuatan, pakai <em>Low Vacuum</em> atau <em>sputter coating</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sampel keramik <code>Al₂O₃</code> tanpa lapis karbon, <code>E₀ = 15 kV</code> membuat permukaan bermuatan negatif kuat hingga citra putih menyilaukan dan melenceng. Menurunkan ke <strong><code>1,2 kV</code></strong> menstabilkan citra jernih seketika! Latihan: apa yang terjadi bila <code>δ + η &lt; 1</code> pada sampel isolator? Jawaban: permukaan menumpuk muatan negatif (<em>negative charging</em>).</p>
<h4>Batas Cakupan</h4><p>Solusi fisika langsung untuk mencitrakan sampel non-konduktif.</p>
<h4>Keterkaitan</h4><p>Terkait erat dengan artefak <em>charging</em> Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menaikkan tegangan <code>kV</code> saat melihat isolator menyala putih, yang justru memperparah muatan.</p>
</details>
<details>
<summary><h3>E. Simulasi Monte Carlo (CASINO) sebagai Alat Verifikasi Kedalaman</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Mendukung studi kasus lapisan tipis di Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan simulasi lintasan elektron bebas untuk memperkirakan kedalaman sinyal sebelum menguji sampel berlapis.</p>
<h4>Poin bahasan</h4><p>Untuk sistem berlapis atau partikel kompleks, rumus <code>R_KO</code> hanya memberi perkiraan kasar. Perangkat lunak simulasi <em>Monte Carlo</em> seperti <strong>CASINO</strong> menghitung ribuan lintasan elektron acak guna memvisualisasikan sebaran energi dan asal sinar-X secara akurat.</p>
<h4>Definisi &amp; notasi</h4><p>Input utama: <em>ketebalan tiap lapis</em>, <em>komposisi kimia</em>, <code>E₀</code>, <em>sudut kemiringan</em>, dan <em>jumlah elektron</em> (<code>≥ 10.000</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bangun model struktur lapisan sampel. 2. Uji beberapa nilai <code>E₀</code> (<code>5, 10, 15, 20 kV</code>). 3. Pilih <code>E₀</code> tertinggi yang sinar-X substratnya masih <code>&lt; 1–5%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Saat menguji lapisan krom (<code>Cr</code>) <code>200 nm</code> di atas baja karbon, simulasi menunjukkan <code>20 kV</code> didominasi oleh substrat <code>Fe</code>, sedangkan <strong><code>5 kV</code></strong> menahan <code>&gt; 95%</code> energi interaksi tetap di dalam lapisan <code>Cr</code>. Latihan: mengapa simulasi memakai puluhan ribu elektron? Jawaban: menekan fluktuasi statistik distribusi ruang.</p>
<h4>Batas Cakupan</h4><p>Pengantar praktis verifikasi komputasi tanpa perlu membuat kode sendiri.</p>
<h4>Keterkaitan</h4><p>Mendukung studi kasus lapisan tipis di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menebak ketebalan aman lapisan tipis hanya dari tampilan warna foto.</p>
</details>
<details>
<summary><h3>F. Hamburan Balik pada Permukaan Miring (<em>Tilt</em>) dalam <code>SEM</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 3 (Interaksi Elektron dengan Materi dan Volume Interaksi): Menghubungkan langsung ke syarat <code>70°</code> <code>EBSD</code> di Bab 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pergeseran arah keluarnya <code>BSE</code> dan perubahan bentuk volume interaksi saat sampel dimiringkan.</p>
<h4>Poin bahasan</h4><p>Ketika panggung sampel dimiringkan tinggi (mis. <code>45°–70°</code>, seperti pada <strong><code>EBSD</code></strong>), volume interaksi menjadi <strong>asimetris miring ke depan</strong> dan koefisien <strong><code>η</code></strong> meningkat tajam mendekati <code>1</code>. Elektron memantul ke arah depan (<em>forward scattering</em>), sangat memperbesar efisiensi sinyal difraksi!</p>
<h4>Definisi &amp; notasi</h4><p>Arah pantul dominan: sudut keluar mendekati sudut pantul cermin (<em>specular-like</em>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Manfaatkan <em>tilt <code>70°</code></em> saat menjalankan <code>EBSD</code>. 2. Waspadai pergeseran titik fokus dan pembengkakan <em>spot</em> vertikal (memanjang <code>1 / cos θ</code>!).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kemiringan <code>70°</code>, <code>1 / cos 70° ≈ 2,92</code>, sehingga jejak berkas bulat di layar terentang menjadi elips <strong><code>~3×</code> lebih panjang</strong> sepanjang sumbu <em>tilt</em>! Latihan: mengapa perangkat lunak memiliki fitur <strong><code>tilt correction</code></strong> saat mengukur jarak pada sampel miring? Jawaban: mengompensasi pemendekan proyeksi vertikal akibat sudut <code>cos θ</code>.</p>
<h4>Batas Cakupan</h4><p>Melengkapi teori volume interaksi Bab 3 dengan kondisi miring.</p>
<h4>Keterkaitan</h4><p>Menghubungkan langsung ke syarat <code>70°</code> <code>EBSD</code> di Bab 10.</p>
<h4>Kesalahan umum</h4><p>Mengukur dimensi vertikal langsung pada foto miring <code>60°</code> tanpa mengaktifkan <em>tilt correction</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Mode Secondary Electrons (SE) dan Kontras Topografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara kerja detektor <code>SE</code> dan cara membaca terang–gelap permukaan sebagai bentuk tiga dimensi yang akurat.</p>
<details>
<summary><h3>A. Mekanisme Detektor <em>Everhart–Thornley</em> (ETD)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 4 (Mode Secondary Electrons (SE) dan Kontras Topografi): Pembanding langsung bagi detektor <em>in-lens</em> dan <em>BSE</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana elektron berenergi rendah ditarik, dipercepat, dan diubah menjadi sinyal listrik.</p>
<h4>Poin bahasan</h4><p>Detektor <strong>Everhart–Thornley (<code>ETD</code>)</strong> memiliki sangkar logam (<em>Faraday cage</em>) bermuatan positif lemah (<code>+200–300 V</code>) untuk menarik <strong><code>SE</code></strong> yang berbelok ke segala arah. Di dalamnya, elektron dipercepat oleh <code>+10–12 kV</code> menuju sintilator sehingga memancarkan kilatan cahaya yang diperkuat oleh <em>photomultiplier tube (PMT)</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang energi <code>SE</code>: <code>&lt; 50 eV</code> (puncak distribusi <code>~2–5 eV</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan <em>collector bias</em> positif untuk mode <code>SE</code>. 2. Ubah bias menjadi negatif (<code>-50 V</code>) bila hanya ingin menolak <code>SE</code> dan menangkap <code>BSE</code> arah garis lurus. 3. Atur <em>brightness/contrast</em> agar tidak <em>clipping</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Posisi fisik <code>ETD</code> di salah satu sisi ruang sampel menghasilkan efek pencahayaan samping alami: sisi yang menghadap detektor tampak terang, sedangkan sisi belakang tampak gelap berbayang! Latihan: mengapa <code>SE</code> dari balik lekukan masih bisa sampai ke detektor? Jawaban: medan listrik positif sangkar membelokkan lintasan <code>SE</code> berenergi rendah.</p>
<h4>Batas Cakupan</h4><p>Fokus pada prinsip deteksi <code>SE</code> standar.</p>
<h4>Keterkaitan</h4><p>Pembanding langsung bagi detektor <em>in-lens</em> dan <em>BSE</em>.</p>
<h4>Kesalahan umum</h4><p>Menghidupkan <code>ETD</code> dengan tegangan bias terlalu tinggi saat mode <em>Low Vacuum</em>.</p>
</details>
<details>
<summary><h3>B. Klasifikasi <code>SE1</code>, <code>SE2</code>, dan <code>SE3</code> serta Dampaknya pada Ketajaman</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 4 (Mode Secondary Electrons (SE) dan Kontras Topografi): Dasar penggunaan detektor <em>In-Lens</em> pada <code>FE-SEM</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan elektron sekunder sejati di titik impact dari elektron sekunder pengiring akibat <code>BSE</code>.</p>
<h4>Poin bahasan</h4><p>Tidak semua <code>SE</code> beresolusi nano. <strong><code>SE1</code></strong> dibangkitkan langsung oleh berkas primer di titik jatuh (resolusi sangat tajam). <strong><code>SE2</code></strong> dibangkitkan oleh <strong><code>BSE</code></strong> saat keluar kembali agak jauh dari titik jatuh (mengaburkan tepi). <strong><code>SE3</code></strong> muncul akibat <code>BSE</code> menabrak dinding ruang sampel.</p>
<h4>Definisi &amp; notasi</h4><p>Kontribusi sinyal: <code>I_SE,total = I_SE1 + I_SE2 + I_SE3</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan detektor <strong>In-Lens / TLD</strong> untuk menangkap dominasi <strong><code>SE1</code></strong> resolusi nano. 2. Gunakan <strong><code>ETD</code></strong> untuk tampilan topografi makro yang terasa alami dan berbayang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sampel logam <code>Z</code> tinggi seperti emas (<code>Au</code>), nilai <code>η</code> (<code>BSE</code>) besar sehingga porsi <strong><code>SE2</code></strong> dominan pada <code>ETD</code>; pada <strong><code>In-Lens</code></strong>, <em>filter</em> optika kolom menyaring <strong><code>SE1</code></strong> langsung sehingga tekstur butir nano tampak sangat jernih! Latihan: tipe <code>SE</code> mana yang memiliki resolusi lateral paling baik? Jawaban: <strong><code>SE1</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Pemahaman mendalam asal ketajaman citra resolusi tinggi.</p>
<h4>Keterkaitan</h4><p>Dasar penggunaan detektor <em>In-Lens</em> pada <code>FE-SEM</code>.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan <code>ETD</code> konvensional bebas latar <code>SE2</code> pada sampel paduan <code>W</code> atau <code>Au</code>.</p>
</details>
<details>
<summary><h3>C. Efek Tepi (<em>Edge Effect</em>) dan Sudut Kemiringan Permukaan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 4 (Mode Secondary Electrons (SE) dan Kontras Topografi): Sangat berguna saat menyiapkan citra fraktografi Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa sudut tajam, jarum, dan tepi retak selalu menyala putih terang pada citra <code>SE</code>.</p>
<h4>Poin bahasan</h4><p>Semakin miring permukaan terhadap berkas (<code>θ</code> meningkat), semakin panjang lintasan elektron berada di zona dangkal (<code>5–50 nm</code>) sehingga <strong><code>SE</code> yang lolos melonjak tajam</strong>. Di sudut lancip, elektron keluar dari dua sisi sekaligus sehingga tepi tampak menyala putih (<em>edge effect</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan sudut kemiringan: <code>δ(θ) ≈ δ₀ / cos θ</code> (valid hingga sudut curam sedang) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Manfaatkan efek tepi untuk menonjolkan retak mikro atau step tipis. 2. Waspadai kejenuhan putih (<em>white clipping</em>) dengan menurunkan <em>contrast</em> atau <code>kV</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika permukaan miring <code>60°</code> (<code>cos 60° = 0,5</code>), emisi <code>SE</code> meningkat kira-kira <strong><code>2×</code> lebih terang</strong> dibanding permukaan datar <code>0°</code>! Latihan: apakah terang putih di tepi retak pada mode <code>SE</code> berarti ada unsur berat di tepi tersebut? Jawaban: tidak, itu murni efek geometri topografi (<em>edge effect</em>).</p>
<h4>Batas Cakupan</h4><p>Kunci membaca citra topografi <code>SE</code> tanpa salah tafsir kimia.</p>
<h4>Keterkaitan</h4><p>Sangat berguna saat menyiapkan citra fraktografi Buku 52.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan garis terang di tepi retakan <code>SE</code> sebagai segregasi unsur berat.</p>
</details>
<details>
<summary><h3>D. Pencitraan Resolusi Tinggi dengan Detektor <em>In-Lens</em> (<code>TLD</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 4 (Mode Secondary Electrons (SE) dan Kontras Topografi): Terkait langsung dengan protokol keselamatan operasi Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoptimalkan jarak kerja pendek (<code>WD = 2–5 mm</code>) dan <code>kV</code> rendah untuk menangkap tekstur nano.</p>
<h4>Poin bahasan</h4><p>Detektor <strong><code>In-Lens</code></strong> (di dalam lensa objektif) menangkap elektron berenergi rendah yang terisap balik oleh medan magnet kuat lensa. Pada jarak kerja sangat pendek (<code>WD = 2–5 mm</code>), efisiensi tangkap <strong><code>SE1</code></strong> mencapai puncak sehingga detail pori <code>&lt; 5 nm</code> terlihat tajam.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat tipikal <code>In-Lens</code>: <code>WD ≈ 2–5 mm</code>, <code>E₀ ≈ 1–5 kV</code>, permukaan relatif datar (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Turunkan sampel dari permukaan kasar sebelum menggeser <code>WD</code> ke <code>&lt; 5 mm</code> (risiko tabrakan!). 2. Fokuskan ulang dan setel <em>stigmator</em>. 3. Matikan <code>In-Lens</code> bila menguji sampel magnetik kuat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada nanopartikel katalis <code>Pt/C</code>, <code>ETD</code> di <code>WD = 10 mm</code> hanya menampakkan gumpalan kabur, sedangkan <strong><code>In-Lens</code> pada <code>WD = 3 mm, 2 kV</code></strong> memisahkan tiap bulatan <strong><code>Pt</code> (<code>3–5 nm</code>)</strong> secara jelas! Latihan: bahaya mekanis terbesar saat memakai mode <code>In-Lens</code>? Jawaban: <strong>tabrakan sampel kasar dengan moncong lensa objektif</strong>.</p>
<h4>Batas Cakupan</h4><p>Prosedur aman pencitraan resolusi nano.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan protokol keselamatan operasi Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menaikkan panggung sampel terlalu cepat ke <code>WD = 2 mm</code> pada sampel patah bergerigi.</p>
</details>
<details>
<summary><h3>E. Keterbatasan <code>SE</code> untuk Membaca Tinggi Mutlak (<code>Z</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 4 (Mode Secondary Electrons (SE) dan Kontras Topografi): Menjadi jembatan alami menuju Bab 14 (AFM).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa intensitas <code>SE</code> adalah bayangan kualitatif, bukan data ketinggian terkalibrasi.</p>
<h4>Poin bahasan</h4><p>Meskipun citra <code>SE</code> tampak sangat <code>3D</code>, nilai piksel gelap–terangnya dipengaruhi oleh kemiringan, bayangan detektor, dan sedikit efek komposisi. Oleh sebab itu, <code>SE</code> <strong>tidak dapat langsung diukur</strong> untuk tinggi step nanometer tanpa metode <em>stereo pair</em> atau <strong>AFM</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan utama: <code>SE</code> → citra intensitas <code>I(x, y)</code> vs <code>AFM</code> → peta tinggi kuantitatif <code>Z(x, y)</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>SE</code> untuk inspeksi visual cepat morfologi. 2. Gunakan <strong>potongan silang (<code>cross-section</code>)</strong> atau <strong>AFM</strong> (Bab 14) untuk ketebalan atau kekasaran <code>Ra</code> eksak.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengukur tinggi tonjolan <code>40 nm</code> pada wafer silikon, mengukur panjang bayangan <code>SE</code> sangat rawan galat. <strong>AFM</strong> langsung memberi angka <code>40,2 ± 0,8 nm</code>. Latihan: teknik mana dalam SEM jika tetap ingin profil <code>3D</code> kuantitatif? Jawaban: <em>stereo-pair photogrammetry</em> dari dua sudut <em>tilt</em> berbeda.</p>
<h4>Batas Cakupan</h4><p>Penjelasan batas kuantifikasi citra <code>SE</code>.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju Bab 14 (AFM).</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka kekasaran permukaan <code>Ra</code> langsung dari nilai abu-abu foto <code>SE</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Mode Backscattered Electrons (BSE) dan Kontras Komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fisika hamburan balik elektron sebagai kompas fasa kimia (<code>Z</code>-contrast) untuk membedakan inklusi, endapan, dan lapisan.</p>
<details>
<summary><h3>A. Hubungan Koefisien Hamburan Balik (<code>η</code>) dengan Nomor Atom (<code>Z</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 5 (Mode Backscattered Electrons (BSE) dan Kontras Komposisi): Terhubung langsung dengan Bab 17 (inklusi &amp; lapisan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa daerah kaya unsur berat menyala lebih terang pada citra <code>BSE</code>.</p>
<h4>Poin bahasan</h4><p>Elektron primer yang mendekati inti atom bermuatan besar mengalami tolakan Coulomb kuat sehingga lebih mungkin memantul kembali keluar sebagai <strong><code>BSE</code></strong>. Semakin tinggi <strong>nomor atom (<code>Z</code>)</strong>, semakin besar fraksi pantul <strong><code>η</code></strong>, sehingga area tersebut tampak terang di layar.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan Reuter: <code>η(Z) ≈ -0,0254 + 0,016 Z - 1,86×10⁻⁴ Z² + 8,3×10⁻⁷ Z³</code>; paduan: <code>η_mix = Σ c_i · η_i</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung atau perkirakan <code>Z</code> rata-rata tiap fasa. 2. Urutkan kecerahan dari gelap (<code>Z</code> rendah) ke terang (<code>Z</code> tinggi). 3. Validasi fasa terang/gelap tersebut dengan uji titik <code>EDS</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Di dalam matriks <strong>baja karbon (<code>Fe</code>, <code>Z=26, η ≈ 0,28</code>)</strong>, inklusi <strong>aluminium oksida (<code>Al₂O₃</code>, <code>η ≈ 0,13</code>)</strong> tampak <strong>hitam gelap</strong>, sedangkan endapan <strong>tungsten karbida (<code>WC</code>, <code>η ≈ 0,48</code>)</strong> tampak <strong>putih terang menyala</strong>! Latihan: apakah rongga pori dan inklusi <code>SiO₂</code> mudah tertukar di citra <code>BSE</code>? Jawaban: ya, keduanya sama-sama gelap; wajib dicek memakai <strong><code>SE</code></strong> atau <strong><code>EDS</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Dasar fisika identifikasi fasa cepat sebelum uji <code>EDS</code>.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 17 (inklusi &amp; lapisan).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan warna putih di <code>BSE</code> pasti satu unsur tunggal tanpa cek <code>EDS</code>.</p>
</details>
<details>
<summary><h3>B. Detektor <em>Solid-State</em> <code>BSE</code> (Cincin Terbagi) dan Mode Komposisi vs Topografi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 5 (Mode Backscattered Electrons (BSE) dan Kontras Komposisi): Penting untuk evaluasi lapisan di Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan pasangan segmen detektor <code>A + B</code> untuk menonjolkan kontras komposisi atau <code>A - B</code> untuk topografi.</p>
<h4>Poin bahasan</h4><p>Detektor <strong><code>BSE</code> solid-state (<code>SSB</code>)</strong> dipasang melingkar tepat di bawah lensa objektif dan dibagi menjadi segmen simetris (<code>A, B, C, D</code>). <strong>Penjumlahan (<code>A + B</code>)</strong> saling meniadakan bayangan kemiringan sehingga menyisakan <strong>kontras komposisi (<code>COMPO</code>)</strong>; <strong>pengurangan (<code>A - B</code>)</strong> menguatkan kontras <strong>topografi (<code>TOPO</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Mode sinyal: <code>COMPO = A + B</code>; <code>TOPO = A - B</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan mode <code>A + B</code> pada sampel datar dipoles (metalografi) untuk memetakan fasa. 2. Gunakan <code>A - B</code> bila ingin menonjolkan undakan/kekasaran halus tanpa bias <code>SE</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Saat memeriksa antarmuka solder <code>Sn-Ag-Cu / Cu</code>, mode <strong><code>COMPO</code> (<code>A+B</code>)</strong> menampilkan batas fasa <em>intermetallic</em> (<code>Cu₆Sn₅</code> vs <code>Sn</code>) dengan tegas meski permukaan poles sedikit bergelombang. Latihan: mengapa sampel harus dipoles datar untuk analisis <code>Z-contrast</code> terbaik? Jawaban: relief tajam tetap menimbulkan bayangan parsial yang mengganggu nilai <code>η</code>.</p>
<h4>Batas Cakupan</h4><p>Pemanfaatan praktis detektor multi-segmen <code>BSE</code>.</p>
<h4>Keterkaitan</h4><p>Penting untuk evaluasi lapisan di Bab 17.</p>
<h4>Kesalahan umum</h4><p>Membaca beda terang di citra <code>BSE</code> permukaan kasar patah sebagai beda komposisi murni.</p>
</details>
<details>
<summary><h3>C. Kontras Saluran Elektron (<em>Electron Channeling Contrast</em> / <code>ECC</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 5 (Mode Backscattered Electrons (BSE) dan Kontras Komposisi): Melengkapi batas dengan metalografi optik (Buku 50).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kemunculan variasi abu-abu antar-butir pada sampel logam murni bebas perbedaan komposisi.</p>
<h4>Poin bahasan</h4><p>Pada logam kristalin tunggal atau polikristalin yang dipoles sangat halus (bebas lapis deformasi), orientasi kisi kristal memengaruhi seberapa dalam elektron menembus sebelum memantul. Akibatnya, <strong>butir yang berbeda orientasi tampak berbeda derajat keabuannya di citra <code>BSE</code></strong> tanpa perlu etsa kimia!</p>
<h4>Definisi &amp; notasi</h4><p>Syarat utama <code>ECC</code>: permukaan dipoles koloidal silika, bebas regangan, dan <code>WD</code> stabil (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Poles spesimen hingga <em>mirror finish</em> bebas goresan. 2. Gunakan tegangan menengah (<code>10–20 kV</code>) dan arus besar. 3. Manfaatkan perbedaan abu-abu untuk mengukur ukuran butir secara langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat <code>SS 316L</code> hasil cetak AM atau lembaran tembaga ter-annealing, citra <code>BSE</code> menampilkan <strong>peta butir poligonal dan kembaran (twins)</strong> tanpa menyentuh asam etsa berbahaya! Latihan: apakah beda abu-abu antar-butir ini menunjukkan perubahan komposisi kimia? Jawaban: tidak, itu murni efek orientasi kisi kristal (<code>ECC</code>).</p>
<h4>Batas Cakupan</h4><p>Aplikasi lanjut <code>BSE</code> untuk pengamatan butir tanpa etsa.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas dengan metalografi optik (Buku 50).</p>
<h4>Kesalahan umum</h4><p>Melakukan EDS di dua butir beda warna <code>ECC</code> dan bingung mengapa spektrum kimianya identik.</p>
</details>
<details>
<summary><h3>D. Sensitivitas Batas <code>ΔZ</code> dan Memisahkan Fasa Berdekatan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 5 (Mode Backscattered Electrons (BSE) dan Kontras Komposisi): Menghubungkan dengan kualitas citra Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui seberapa kecil beda nomor atom rata-rata yang masih dapat dibedakan citra <code>BSE</code>.</p>
<h4>Poin bahasan</h4><p>Dengan arus berkas cukup tinggi dan <em>noise</em> rendah (<em>slow scan</em>), detektor <code>BSE</code> modern mampu membedakan selisih <strong><code>ΔZ ≈ 0,1–0,5</code></strong> pada permukaan datar. Ini jauh lebih peka daripada perkiraan visual biasa.</p>
<h4>Definisi &amp; notasi</h4><p>Kondisi kontras minimum: <code>I_signal / I_noise ≥ 5</code> (kriteria Rose) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Naikkan <em>probe current</em> atau <em>dwell time</em> untuk menekan <em>noise</em>. 2. Maksimalkan <em>contrast</em> digital pada rentang abu-abu sempit di antara kedua fasa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja paduan dengan <code>Fe</code> (<code>Z=26</code>) dan karbida <code>Cr</code> (<code>Z≈24–25</code>), dengan <strong><code>dwell time</code> lambat</strong> dan <em>poles</em> datar, karbida tampak sedikit lebih gelap daripada matriks tanpa etsa! Latihan: mengapa menaikkan <code>brightness</code> terlalu tinggi justru menghilangkan kontras <code>ΔZ</code> kecil? Jawaban: kurva abu-abu menabrak batas jenuh putih (<em>clipping</em>).</p>
<h4>Batas Cakupan</h4><p>Parameter penyetelan kontras rendah pada analisis fasa logam.</p>
<h4>Keterkaitan</h4><p>Menghubungkan dengan kualitas citra Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganalisis fasa beda tipis dengan <em>fast scan</em> penuh bintik <em>noise</em>.</p>
</details>
<details>
<summary><h3>E. Kombinasi <code>SE</code> + <code>BSE</code> untuk Membedakan Cacat Berlubang vs Inklusi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 5 (Mode Backscattered Electrons (BSE) dan Kontras Komposisi): Jembatan langsung menuju studi kasus inklusi Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan alur silang cepat dua detektor pada lokasi sama agar tidak tertipu artefak gelap.</p>
<h4>Poin bahasan</h4><p>Aturan emas pemeriksaan SEM: <strong>jangan menilai fitur hanya dari satu detektor</strong>. Dalam <strong><code>BSE</code></strong>, baik <em>lubang pori</em> maupun <em>inklusi oksida (<code>Al₂O₃</code>)</em> sama-sama terlihat gelap. Berpindah ke <strong><code>SE</code></strong> langsung memperlihatkan apakah fitur tersebut berlubang cekung dalam atau terisi padat.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks diagnosis: <em>Gelap di BSE + cekung/berbayang di SE</em> = <strong>pori</strong>; <em>Gelap di BSE + rata/cembung + puncak O/Al di EDS</em> = <strong>inklusi oksida</strong> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil citra <code>BSE</code> dan <code>SE</code> pada bidang pandang identik. 2. Bandingkan titik gelap satu per satu. 3. Lakukan <code>EDS</code> titik hanya pada kandidat inklusi padat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada potongan penampang besi cor atau aluminium die-casting, metode <em>side-by-side</em> <code>SE/BSE</code> memangkas kesalahan klasifikasi pori vs inklusi hingga mendekati nol dalam <code>&lt; 30 detik</code>. Latihan: bila fitur tampak putih terang di <code>BSE</code> dan rata di <code>SE</code>, apa dugaan awalnya? Jawaban: fasa/inklusi berunsur berat (<code>Z</code> tinggi, mis. <code>Pb</code>, <code>W</code>, <code>Mo</code>).</p>
<h4>Batas Cakupan</h4><p>SOP verifikasi cepat di ruang SEM.</p>
<h4>Keterkaitan</h4><p>Jembatan langsung menuju studi kasus inklusi Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menyebut setiap bintik hitam di foto <code>BSE</code> sebagai porositas gas.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Preparasi Sampel dan Prosedur Akuisisi Citra SEM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik preparasi sampel konduktif/non-konduktif serta urutan penyetelan kolom hingga citra bebas cacat.</p>
<details>
<summary><h3>A. Pemasangan Sampel, <em>Carbon Tape</em>, dan Pelapisan Logam (<em>Sputter Coating</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 6 (Preparasi Sampel dan Prosedur Akuisisi Citra SEM): Mencegah kesalahan besar <em>overlay</em> puncak EDS di Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan jalur listrik menuju <em>ground</em> agar sampel tidak terakumulasi muatan.</p>
<h4>Poin bahasan</h4><p>Sampel SEM wajib kering, bebas minyak, dan terhubung listrik ke <em>stub</em> aluminium. <strong>Isolator</strong> (polimer, keramik, oksida tebal) memerlukan pelapisan tipis <strong><code>Au</code>, <code>Pt</code>, <code>Ir</code>, atau <code>Carbon</code> (<code>~5–15 nm</code>)</strong>. <strong>Penting:</strong> jangan melapisi <code>Au</code> bila ingin mengukur <code>EDS</code> unsur ringan atau <code>S/P</code> karena puncak <code>Au</code> tumpang tindih!</p>
<h4>Definisi &amp; notasi</h4><p>Pilihan lapisan: <em>karbon</em> (<code>~10–15 nm</code>) untuk <strong><code>EDS</code></strong>, <em>Pt/Ir/Au-Pd</em> (<code>~3–8 nm</code>) untuk <strong>resolusi tinggi <code>SE</code></strong> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tempelkan sampel erat dengan <em>carbon tape</em> atau pasta perak (<em>Ag paint</em>). 2. Gunakan pelapis <strong>karbon</strong> bila prioritas utamanya <code>EDS</code>. 3. Simpan sampel bersih memakai sarung tangan nitril (bebas minyak jari).</p>
<h4>Contoh &amp; latihan</h4><p>Pelapisan <strong><code>Au</code></strong> setebal <code>10 nm</code> mempermudah foto <code>SE</code> polimer, tetapi memunculkan puncak <strong><code>Au Mα</code> (<code>2,12 keV</code>)</strong> yang menimpa puncak <strong><code>S Kα</code> (<code>2,31 keV</code>)</strong> dan <strong><code>P Kα</code> (<code>2,01 keV</code>)</strong>! Gunakan <strong>lapisan karbon</strong> atau <strong><code>VP-SEM</code></strong> bila ingin mendeteksi sulfur/fosfor. Latihan: mengapa pasta perak sering dioleskan dari sisi sampel ke <em>stub</em>? Jawaban: membuat jembatan konduktif kuat bagi sampel isolator tebal.</p>
<h4>Batas Cakupan</h4><p>Aturan preparasi wajib sebelum memasukkan sampel ke ruang vakum.</p>
<h4>Keterkaitan</h4><p>Mencegah kesalahan besar <em>overlay</em> puncak EDS di Bab 8.</p>
<h4>Kesalahan umum</h4><p>Melapisi emas semua sampel rutin lalu melaporkan kandungan <code>Au</code> palsu di laporan EDS.</p>
</details>
<details>
<summary><h3>B. Pembersihan Sampel dan Pencegahan Kontaminasi Karbon</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 6 (Preparasi Sampel dan Prosedur Akuisisi Citra SEM): Terkait langsung dengan rantai penanganan bukti Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan minyak, debu, dan residu pemotongan agar tidak mengotori ruang vakum dan memunculkan kotak hitam.</p>
<h4>Poin bahasan</h4><p>Minyak atau sisa pelumas memicu <strong>deposit karbon</strong> di bawah sorotan elektron sehingga layar memunculkan <strong>kotak persegi hitam</strong> setiap kali perbesaran diturunkan. Bersihkan spesimen logam dengan <em>ultrasonic bath</em> dalam etanol/aseton murni lalu keringkan sempurna dengan udara hangat kering.</p>
<h4>Definisi &amp; notasi</h4><p>Tanda klasik hidrokarbon: <em>darken scan raster box</em> saat <em>zoom out</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cuci spesimen logam dalam aseton lalu etanol di <em>ultrasonic cleaner</em> (<code>5–10 menit</code>). 2. Keringkan dengan <em>hot air</em> / desikator. 3. Hindari aseton pada polimer yang mudah larut!</p>
<h4>Contoh &amp; latihan</h4><p>Satu sidik jari saja meninggalkan lapisan asam lemak tipis yang saat dipindai di SEM mengotori lensa objektif dan mengacaukan analisis <code>C</code> di EDS. Latihan: bolehkah permukaan patah terkorosi dicuci <em>ultrasonic</em> agresif dengan asam? Jawaban: <strong>tidak</strong>, bisa merusak bukti produk korosi dan morfologi patah!</p>
<h4>Batas Cakupan</h4><p>Menjaga kebersihan kolom dan keutuhan bukti sampel.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan rantai penanganan bukti Buku 52.</p>
<h4>Kesalahan umum</h4><p>Menyentuh sampel kering langsung dengan jari telanjang sebelum masuk <em>chamber</em>.</p>
</details>
<details>
<summary><h3>C. Urutan Penyetelan Kolom (<em>Alignment</em>): Fokus, <em>Wobble</em>, dan <em>Stigmator</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 6 (Preparasi Sampel dan Prosedur Akuisisi Citra SEM): Menghilangkan cacat buram optik sebelum dokumentasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan tiga langkah standar agar citra selalu tajam sebelum menekan tombol <em>save</em>.</p>
<h4>Poin bahasan</h4><p>Banyak operator langsung menyalahkan instrumen padahal belum menyetel ulang kolom setelah mengganti ketinggian sampel. Urutan bakunya: <strong>(1) Fokus kasar &amp; WD</strong> → <strong>(2) Aperture Wobble Alignment</strong> → <strong>(3) Fine Focus &amp; Stigmator X–Y</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga kontrol ketajaman: <em>Focus</em> (sumbu <code>Z</code>), <em>Aperture</em> (sentralitas berkas), <em>Stigmator</em> (bentuk bulat berkas) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Fokuskan pada fitur bulat kecil di perbesaran <code>2×</code> lebih tinggi dari target. 2. Setel <em>wobble</em> hingga gambar hanya mengembang–menciut di tengah. 3. Setel <em>stigmator</em> lalu fokus akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Penyetelan di perbesaran <code>2×</code> lebih tinggi memastikan ketajaman prima ketika diturunkan ke perbesaran target (<code>mis. setel di 10.000×, potret di 5.000×</code>). Latihan: bagaimana mengecek <em>stigmator</em> sudah sempurna? Jawaban: saat memutar <em>focus</em> sedikit maju dan mundur, fitur tampak kabur merata ke segala arah tanpa memanjang.</p>
<h4>Batas Cakupan</h4><p>Disiplin kerja operator untuk hasil konsisten antar-pengguna.</p>
<h4>Keterkaitan</h4><p>Menghilangkan cacat buram optik sebelum dokumentasi.</p>
<h4>Kesalahan umum</h4><p>Mengambil foto di perbesaran <code>10.000×</code> setelah hanya menyetel fokus di <code>500×</code>.</p>
</details>
<details>
<summary><h3>D. Optimasi <em>Signal-to-Noise Ratio</em> (<em>Scan Speed</em> dan <em>Frame Integration</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 6 (Preparasi Sampel dan Prosedur Akuisisi Citra SEM): Mendukung pencitraan nano <code>In-Lens</code> maupun pemetaan <code>EDS</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghasilkan citra bersih tanpa bintik pasir namun bebas <em>drift</em> dan <em>charging</em>.</p>
<h4>Poin bahasan</h4><p>Bintik kasar (<em>shot noise</em>) muncul bila jumlah elektron terdeteksi per piksel terlalu sedikit. Memperlambat <em>dwell time</em> (<code>slow scan</code>) memperbaiki <code>SNR</code> tetapi rawan pergeseran panggung (<em>drift</em>) dan muatan pada isolator. Solusinya adalah <strong><code>frame integration/averaging</code></strong> dari beberapa pindaian cepat.</p>
<h4>Definisi &amp; notasi</h4><p>Kenaikan <code>SNR</code>: <code>SNR ∝ √(I_p · t_total)</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Menaikkan waktu integrasi <code>4×</code> menggandakan <code>SNR</code> (<code>√4 = 2×</code>). 2. Untuk isolator, pakai <strong><code>frame averaging</code> (<code>16–32</code> frame cepat)</strong> alih-alih satu <em>slow scan</em> panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>SNR</code> awal <code>10</code> pada <code>t = 5 s</code>, menaikkan waktu tangkap menjadi <code>20 s</code> (<code>4×</code>) meningkatkan <strong><code>SNR</code> menjadi <code>20</code></strong>! Latihan: mengapa <code>frame averaging</code> lebih aman pada sampel yang mudah terisi muatan? Jawaban: tiap sapuan berlangsung singkat sehingga muatan lokal sempat mereda sebelum sapuan berikut.</p>
<h4>Batas Cakupan</h4><p>Kualitas fotografi ilmiah untuk publikasi dan laporan.</p>
<h4>Keterkaitan</h4><p>Mendukung pencitraan nano <code>In-Lens</code> maupun pemetaan <code>EDS</code>.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>t_dwell</code> sangat lambat pada polimer tidak berlapis hingga gambar terdistorsi garis miring.</p>
</details>
<details>
<summary><h3>E. Standar <em>Metadata</em>, <em>Scale Bar</em>, dan Kalibrasi Perbesaran</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 6 (Preparasi Sampel dan Prosedur Akuisisi Citra SEM): Terhubung langsung dengan dokumentasi bukti di Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap berkas citra dapat diaudit, dibandingkan, dan diukur ulang secara presisi.</p>
<h4>Poin bahasan</h4><p>Citra SEM ilmiah wajib mencantumkan <em>data bar</em> berisi <strong><code>E₀ (kV)</code></strong>, <strong><code>WD (mm)</code></strong>, <strong>detektor (<code>SE/BSE/In-Lens</code>)</strong>, <strong>perbesaran</strong>, dan <strong><code>scale bar</code></strong>. Lakukan kalibrasi perbesaran rutin menggunakan standar <em>grid</em> bersertifikat (mis. <code>Si</code> <em>pitch</em> <code>1 μm</code>) minimal sebulan sekali.</p>
<h4>Definisi &amp; notasi</h4><p>Toleransi kalibrasi dimensi umum: <code>±1%–2%</code> terhadap standar <em>pitch</em> terukur (ASTM E1508-12a, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan citra asli dalam format <em>lossless</em> (<code>TIFF</code> 8/16-bit, bukan <code>JPEG</code> terkompresi). 2. Periksa <em>data bar</em> selalu terbaca jelas sebelum masuk laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Mengukur tebal lapisan <code>Cr</code> dari citra <strong><code>JPEG</code> terkompresi tanpa <code>scale bar</code></strong> berisiko merusak batas piksel dan menghilangkan keabsahan data hukum dalam investigasi. Latihan: mengapa format <code>TIFF</code> wajib untuk analisis ukuran partikel? Jawaban: kompresi <em>lossless</em> tidak mengubah nilai intensitas piksel tepi.</p>
<h4>Batas Cakupan</h4><p>Tata kelola data dan integritas pengukuran.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan dokumentasi bukti di Buku 52.</p>
<h4>Kesalahan umum</h4><p>Memotong (<em>crop</em>) <em>scale bar</em> dari gambar ketika menyusun <em>slide</em> presentasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Fisika Sinar-X Karakteristik dan Detektor EDS</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih ke spektroskopi: bagaimana interaksi elektron melahirkan sidik jari unsur sinar-X yang dibaca detektor <em>Energy-Dispersive X-Ray Spectroscopy (EDS)</em>.</p>
<details>
<summary><h3>A. Pembangkitan Sinar-X Karakteristik (<code>K</code>, <code>L</code>, <code>M</code>) vs <em>Bremsstrahlung</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 7 (Fisika Sinar-X Karakteristik dan Detektor EDS): Prasyarat langsung untuk Bab 8 dan Bab 9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan puncak garis tajam identitas unsur dari spektrum latar menerus (<em>continuum</em>).</p>
<h4>Poin bahasan</h4><p>Saat elektron primer menendang elektron kulit dalam atom (mis. kulit <code>K</code>), kekosongan itu segera diisi elektron dari kulit luar (<code>L</code> atau <code>M</code>). Selisih energi dilepas sebagai <strong>foton sinar-X karakteristik</strong> yang unik bagi tiap unsur! Bersamaan dengan itu, perlambatan elektron di dekat inti menciptakan latar menerus <strong><code>Bremsstrahlung</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Moseley (pendekatan): <code>E_Kα ≈ 10,2 · (Z - 1)²</code> (<code>eV</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cocokkan energi puncak terhadap tabel <code>K/L/M</code>. 2. Pastikan <code>E₀</code> minimal <code>2–3×</code> lebih besar dari energi kritis <code>E_c</code> garis yang dicari (<em>overvoltage</em> <code>U</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <strong><code>Fe</code> (<code>Z=26</code>)</strong>, energi <code>Fe Kα</code> terletak di <strong><code>6,40 keV</code></strong> (tepi serapan <code>7,11 keV</code>); pada <strong><code>Cu</code> (<code>Z=29</code>)</strong>, <strong><code>Cu Kα = 8,04 keV</code></strong>. Untuk unsur berat seperti <code>W</code> (<code>Z=74</code>, <code>Kα ≈ 59 keV</code>), kita tidak bisa mengeksitasi <code>Kα</code> pada SEM <code>20 kV</code>, sehingga beralih memakai garis <strong><code>W Lα</code> (<code>8,40 keV</code>)</strong> atau <strong><code>W Mα</code> (<code>1,78 keV</code>)</strong>! Latihan: mengapa garis <code>Fe Kα</code> tidak muncul jika <code>E₀ = 5 kV</code>? Jawaban: energi <code>5 keV</code> di bawah ambang eksitasi <code>Fe K</code> (<code>7,11 keV</code>).</p>
<h4>Batas Cakupan</h4><p>Fondasi membaca spektrum <code>EDS</code> secara rasional.</p>
<h4>Keterkaitan</h4><p>Prasyarat langsung untuk Bab 8 dan Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada unsur <code>Fe</code> padahal <code>E₀</code> disetel di bawah <code>7,11 keV</code>.</p>
</details>
<details>
<summary><h3>B. Cara Kerja Detektor <em>Silicon Drift Detector</em> (<code>SDD</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 7 (Fisika Sinar-X Karakteristik dan Detektor EDS): Berperan besar dalam efisiensi <em>mapping</em> Bab 9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keunggulan <code>SDD</code> modern dibanding detektor <code>Si(Li)</code> lama berpendingin nitrogen cair.</p>
<h4>Poin bahasan</h4><p>Detektor <strong><code>SDD</code></strong> memakai keping silikon ultra-murni dengan elektroda cincin melingkar yang menyalurkan awan muatan hasil foton sinar-X ke anoda mungil. Hasilnya: <strong>bebas nitrogen cair (<code>LN₂</code>)</strong> (cukup pendingin Peltier), mampu menahan <strong>laju cacah sangat tinggi (<code>&gt; 100.000 cps</code>)</strong>, serta resolusi energi prima (<code>~125–130 eV</code> pada <code>Mn Kα</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Energi pembuatan pasangan elektron–hole di <code>Si</code>: <code>ε ≈ 3,8 eV</code>; resolusi <code>FWHM</code> tipikal <code>Mn Kα (5,89 keV) ≈ 127 eV</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pantau nilai <strong><code>dead time</code></strong> (<code>20–40%</code> adalah rentang ideal). 2. Jaga jarak sampel pada <strong>analytical working distance</strong> (mis. <code>10 mm</code>) sesuai sudut <em>take-off</em> detektor.</p>
<h4>Contoh &amp; latihan</h4><p>Dibanding <code>Si(Li)</code> yang mentok di <code>~10.000 cps</code>, <strong><code>SDD</code></strong> dapat mengumpulkan peta unsur penuh dalam <strong><code>1–3 menit</code></strong> dengan ketajaman energi jauh lebih baik! Latihan: mengapa <em>dead time</em> tidak boleh mencapai <code>80–90%</code>? Jawaban: sinyal terlalu padat sehingga terjadi tumpang tindih pulsa (<em>pulse pile-up</em>) dan puncak hantu.</p>
<h4>Batas Cakupan</h4><p>Pemahaman perangkat keras spektroskopi modern.</p>
<h4>Keterkaitan</h4><p>Berperan besar dalam efisiensi <em>mapping</em> Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menguji EDS dengan sampel sangat jauh atau terlalu dekat dari <em>analytical WD</em> sehingga sinar-X terhalang.</p>
</details>
<details>
<summary><h3>C. Geometri <em>Take-Off Angle</em> (<code>TOA</code>) dan Efek Bayangan (<em>Shadowing</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 7 (Fisika Sinar-X Karakteristik dan Detektor EDS): Krusial bagi aplikasi fraktografi Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa sisi sampel patah yang membelakangi detektor EDS menghasilkan sinyal kosong.</p>
<h4>Poin bahasan</h4><p>Detektor <code>EDS</code> terpasang pada sudut elevasi miring tertentu (<strong><code>take-off angle</code>, tipikal <code>35°</code></strong>). Foton sinar-X merambat lurus tanpa bisa dibelokkan medan listrik. Pada permukaan kasar, <strong>tonjolan bukit dapat menghalangi foton dari lembah di baliknya</strong> menuju detektor (<em>shadowing</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Syarat bebas <em>shadowing</em>: arah permukaan lokal menghadap ke detektor <code>EDS</code> dan <code>WD = WD_analitik</code> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Putar atau miringkan panggung sampel (<em>stage tilt</em>) menghadap detektor bila menganalisis dasar lubang. 2. Bandingkan peta <code>EDS</code> terhadap citra <code>SE</code> untuk mengenali area bayangan hitam.</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta unsur permukaan patah ulir baut, sisi ulir yang membelakangi detektor tampak <strong>hitam kosong</strong> di peta <code>EDS</code> — itu <strong>bukan</strong> daerah bebas logam, melainkan terhalang bukit ulir! Latihan: mengapa <code>SE</code> tetap bisa melihat bagian belakang bukit sementara <code>EDS</code> tidak? Jawaban: <code>SE</code> ditarik medan listrik positif sangkar detektor, sedangkan foton sinar-X berjalan lurus.</p>
<h4>Batas Cakupan</h4><p>Mencegah kesalahan besar saat menganalisis sampel tidak datar.</p>
<h4>Keterkaitan</h4><p>Krusial bagi aplikasi fraktografi Buku 52.</p>
<h4>Kesalahan umum</h4><p>Melaporkan tidak ada lapisan pelindung di dasar cekungan padahal sinar-X terhalang dinding cekungan.</p>
</details>
<details>
<summary><h3>D. Konsep <em>Dead Time</em> dan <em>Pulse Pile-Up</em> (<code>Sum Peaks</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 7 (Fisika Sinar-X Karakteristik dan Detektor EDS): Diperdalam pada Bab 16 (artefak spektrum).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali puncak buatan (<em>artifact peaks</em>) yang muncul bila laju cacah sinar-X terlalu tinggi.</p>
<h4>Poin bahasan</h4><p>Ketika dua foton sinar-X menghantam detektor <code>SDD</code> dalam waktu bersamaan sebelum rangkaian selesai memproses foton pertama, sistem menjumlahkan energinya menjadi <strong>satu puncak palsu (sum peak)</strong> di <code>E₁ + E₂</code>! Puncak buatan lainnya adalah <strong><code>escape peak</code></strong> di <code>E - 1,74 keV</code> (energi <code>Si Kα</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Posisi puncak artefak: <code>E_sum = E₁ + E₂</code>; <code>E_escape = E_puncak - 1,74 keV</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek kecurigaan puncak lemah di <code>2 × E_dominan</code> (mis. <code>Fe + Fe = 12,80 keV</code>). 2. Turunkan arus <em>probe</em> bila <code>dead time &gt; 50%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sampel silikon murni (<code>Si Kα = 1,74 keV</code>) ber-<code>dead time</code> <code>65%</code>, sering muncul puncak palsu di <strong><code>3,48 keV</code></strong> (<code>1,74 + 1,74</code>) yang hampir berhimpit dengan <strong><code>Ca Kα</code> (<code>3,69 keV</code>)</strong> atau <strong><code>Sb Lα</code></strong>! Latihan: di mana letak <em>escape peak</em> untuk <strong><code>Fe Kα</code> (<code>6,40 keV</code>)</strong>? Jawaban: <code>6,40 - 1,74 = 4,66 keV</code> (berhimpit dekat <code>Ti Kα = 4,51 keV</code>!).</p>
<h4>Batas Cakupan</h4><p>Penjaga kewaspadaan sebelum mempercayai tombol <em>Auto-ID</em> perangkat lunak.</p>
<h4>Keterkaitan</h4><p>Diperdalam pada Bab 16 (artefak spektrum).</p>
<h4>Kesalahan umum</h4><p>Mempercayai bulat-bulat laporan <em>Auto-ID</em> yang menyebut adanya unsur langka di posisi <em>sum peak</em>.</p>
</details>
<details>
<summary><h3>E. Batas Deteksi (<code>LOD</code>) dan Keterbatasan Unsur Ringan (<code>H, He, Li, Be</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 7 (Fisika Sinar-X Karakteristik dan Detektor EDS): Menegaskan batas Buku 51 vs analisis kimia ruah Buku 55.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan <code>EDS</code> dapat mendeteksi jejak unsur dan mengapa unsur sangat ringan tidak tampak.</p>
<h4>Poin bahasan</h4><p>Kepekaan <code>EDS</code> tidak sama dengan <code>ICP-OES</code> atau <code>WDS</code>. Batas deteksi praktisnya berkisar <strong><code>0,1–0,5 wt%</code></strong> untuk unsur sedang hingga berat, dan lebih buruk untuk unsur ringan (<code>C, N, O</code>). <strong><code>H</code>, <code>He</code>, dan <code>Li</code></strong> tidak dapat dideteksi oleh <code>EDS</code> konvensional berjendela (<em>windowed</em>) karena energi foton sinar-X terlalu rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Batas deteksi praktis <code>EDS</code>: <strong><code>~0,1–0,5 wt%</code></strong> (bukan <code>ppm</code>!) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan memakai <code>EDS</code> untuk memeriksa kadar jejak <code>P/S = 0,015%</code> di baja. 2. Gunakan <strong>ICP/OES</strong> (Buku 55) untuk unsur jejak <code>ppm</code> dan <strong>EELS/SIMS</strong> untuk <code>Li</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Spesifikasi baja struktural membatasi <code>S ≤ 0,035 wt%</code>. Karena angka ini <strong><code>10×</code> di bawah <code>LOD</code> <code>EDS</code></strong>, absennya puncak <code>S</code> pada spektrum <code>EDS</code> <strong>bukan</strong> bukti baja bebas sulfur! Latihan: mengapa analisis akurat kadar <strong>karbon (<code>C</code>)</strong> pada baja dengan <code>EDS</code> sangat sulit? Jawaban: energi <code>C Kα</code> sangat rendah (<code>0,28 keV</code>), mudah terserap, serta tercemar lapisan hidrokarbon vakum.</p>
<h4>Batas Cakupan</h4><p>Mencegah klaim keliru tentang batas kandungan unsur.</p>
<h4>Keterkaitan</h4><p>Menegaskan batas Buku 51 vs analisis kimia ruah Buku 55.</p>
<h4>Kesalahan umum</h4><p>Melaporkan <code>&#x27;0,02% C&#x27;</code> atau <code>&#x27;tidak mengandung S (&lt; 0,01%)&#x27;</code> hanya dari hasil <code>EDS</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja kuantifikasi <code>EDS</code> (<em>ZAF/φ(ρz)</em>), syarat geometri, serta tata cara mencegah salah baca puncak yang tumpang tindih.</p>
<details>
<summary><h3>A. Analisis Titik (<em>Point ID</em>) vs Area Terpilih (<em>Area Scan</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Persiapan langsung untuk <em>line scan</em> dan <em>mapping</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih ukuran area pengumpulan spektrum sesuai skala homogenitas fasa.</p>
<h4>Poin bahasan</h4><p><strong>Point ID</strong> mengarahkan berkas ke satu titik spesifik (mis. inti inklusi <code>3 μm</code>). <strong>Area Scan</strong> memindai persegi luas guna mendapatkan komposisi rata-rata bulk lokal. Ingat bahwa karena efek volume interaksi (<code>1–3 μm</code>), <code>Point ID</code> pada benda <code>&lt; 1 μm</code> tetap ikut menyerap substrat!</p>
<h4>Definisi &amp; notasi</h4><p>Syarat <code>Point ID</code> murni: ukuran fitur minimal <code>≥ 3×</code> diameter volume interaksi (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk inklusi kecil, turunkan <code>E₀</code> secukupnya (<code>10–12 kV</code>) agar volume interaksi tetap di dalam inklusi. 2. Selalu tandai titik dengan nomor di foto <code>BSE</code> acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika menganalisis lapisan pasif oksida <code>500 nm</code>, <code>Point ID</code> di <code>20 kV</code> akan menghasilkan rasio palsu akibat penetrasi ke logam dasar. Gunakan <code>5–8 kV</code> pada penampang melintang! Latihan: kapan <em>Area Scan</em> lebih disarankan daripada satu <em>Point ID</em>? Jawaban: saat ingin mengukur komposisi rata-rata paduan berfasa ganda halus (mis. perlit/solder).</p>
<h4>Batas Cakupan</h4><p>Prosedur dasar pengambilan data unsur lokal.</p>
<h4>Keterkaitan</h4><p>Persiapan langsung untuk <em>line scan</em> dan <em>mapping</em>.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan komposisi serbuk nano dari satu <code>Point ID</code> <code>20 kV</code> di atas selotip karbon.</p>
</details>
<details>
<summary><h3>B. Koreksi Kuantifikasi <code>ZAF</code> dan <code>φ(ρz)</code> pada Sampel Datar</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Membedakan kuantifikasi standar vs analisis cepat di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami faktor koreksi fisika yang mengubah tinggi puncak sinar-X menjadi persen berat (<code>wt%</code>).</p>
<h4>Poin bahasan</h4><p>Perangkat lunak EDS tidak sekadar membagi luas puncak. Ia menerapkan tiga koreksi fisika (<strong><code>ZAF</code></strong>): <strong><code>Z</code> (Atomic Number)</strong> untuk perbedaan daya henti &amp; hamburan balik; <strong><code>A</code> (Absorption)</strong> untuk sinar-X yang terserap kembali sebelum keluar; <strong><code>F</code> (Fluorescence)</strong> untuk sinar-X energi tinggi yang memicu unsur lain.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus dasar: <code>C_i / C_(std) = (I_i / I_(std)) · Z · A · F</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. <strong>Syarat mutlak <code>ZAF</code>:</strong> sampel wajib <strong>datar, halus (poles), tebal, dan homogen</strong>. 2. Ingat bahwa <code>EDS</code> tanpa standar (<em>standardless</em>) memiliki ketidakpastian relatif <code>±2–5%</code> (lebih besar untuk unsur ringan).</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat <strong><code>SS 316L</code></strong>, sinar-X <code>Cr Kα</code> (<code>5,41 keV</code>) mudah diserap oleh <code>Fe</code> tetapi juga diperkuat oleh fluoresensi dari <code>Ni/Fe</code>. Tanpa koreksi <strong><code>ZAF</code></strong>, kadar <code>Cr</code> bisa meleset beberapa persen! Latihan: apakah angka <code>wt%</code> dari <em>EDS standardless</em> pada permukaan patah kasar boleh diperlakukan sebagai angka akurat <code>±0,1%</code>? Jawaban: <strong>tidak</strong> — sifatnya murni <strong>semi-kuantitatif</strong>!</p>
<h4>Batas Cakupan</h4><p>Menjaga kejujuran ilmiah dalam pelaporan angka <code>EDS</code>.</p>
<h4>Keterkaitan</h4><p>Membedakan kuantifikasi standar vs analisis cepat di lapangan.</p>
<h4>Kesalahan umum</h4><p>Melaporkan <code>&#x27;Fe = 68,423 wt%&#x27;</code> (tiga desimal palsu) dari permukaan patah kasar.</p>
</details>
<details>
<summary><h3>C. Masalah Tumpang Tindih Puncak (<em>Peak Overlap</em>) yang Sering Terjadi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Terhubung langsung dengan Bab 16 dan Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pasangan garis energi yang berhimpit sehingga sering menipu fitur <em>Auto-ID</em>.</p>
<h4>Poin bahasan</h4><p>Resolusi <code>SDD</code> (<code>~127 eV</code>) tidak sanggup memisahkan dua garis yang jaraknya <code>&lt; 100 eV</code>. Pasangan klasik paling berbahaya adalah: <strong><code>S Kα</code> (<code>2,31 keV</code>) vs <code>Mo Lα</code> (<code>2,29 keV</code>)</strong>, <strong><code>Ti Kα</code> (<code>4,51 keV</code>) vs <code>Ba Lα</code> (<code>4,47 keV</code>)</strong>, <strong><code>W Mα</code> (<code>1,78 keV</code>) vs <code>Si Kα</code> (<code>1,74 keV</code>)</strong>, dan <strong><code>Pb Mα</code> (<code>2,34 keV</code>) vs <code>S/Mo</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Jarak puncak <code>S Kα – Mo Lα</code> hanya <strong><code>~0,02 keV</code> (<code>20 eV</code>)</strong> — jauh di bawah <code>FWHM</code> <code>SDD</code> (<code>127 eV</code>)! (ASTM E1508-12a, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. <strong>Cek selalu garis keluarga lain!</strong> Jika benar <strong><code>Mo</code></strong>, wajib muncul <strong><code>Mo Kα</code> (<code>17,48 keV</code>)</strong> (bila <code>E₀ ≥ 25 kV</code>) atau periksa bentuk asimetri puncak dan rasio <code>Lβ</code>. 2. Jika benar <strong><code>S</code></strong>, tidak ada keluarga <code>Kβ</code> terpisah jauh.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja <code>SS 316L</code> (mengandung <strong><code>2–3% Mo</code></strong>), fitur <em>Auto-ID</em> sering <strong>salah mendeteksi <code>S</code> (<code>2,31 keV</code>)</strong> padahal itu adalah puncak <strong><code>Mo Lα</code> (<code>2,29 keV</code>)</strong>! Begitu pula <strong><code>Si Kα</code> (<code>1,74 keV</code>)</strong> sering bertabrakan dengan <strong><code>W Mα</code> (<code>1,78 keV</code>)</strong> pada baja perkakas. Latihan: bila muncul puncak di <code>4,5 keV</code>, bagaimana membedakan <code>Ti</code> vs <code>Ba</code>? Jawaban: cek garis <strong><code>Ti Kβ</code> (<code>4,93 keV</code>)</strong> vs <strong><code>Ba Lβ</code> (<code>4,83 keV</code>)</strong> dan konteks material.</p>
<h4>Batas Cakupan</h4><p>Keahlian wajib analis EDS agar bebas salah identifikasi fatal.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 16 dan Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menyalin hasil klik <em>Auto-ID</em> ke laporan tanpa memeriksa pasangan <em>overlap</em> klasik.</p>
</details>
<details>
<summary><h3>D. Analisis <em>Line Scan</em> untuk Profil Difusi dan Ketebalan Lapisan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Melengkapi pemetaan <code>2D</code> pada Bab 9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur gradien konsentrasi sepanjang satu garis melintasi antarmuka lapisan atau las.</p>
<h4>Poin bahasan</h4><p><strong>Line scan</strong> mengumpulkan deretan spektrum pada titik-titik berjarak tetap sepanjang garis lurus memotong antarmuka. Ini sangat efektif untuk memvisualisasikan ketebalan <em>diffusion zone</em>, dekarburisasi, pelapisan <code>Cr/Ni</code>, serta pencampuran las beda logam (<em>dissimilar weld</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Resolusi spasial garis: dibatasi ukuran volume interaksi (<code>~1–2 μm</code> pada <code>15–20 kV</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tarik garis tegak lurus terhadap batas antarmuka. 2. Gunakan waktu integrasi cukup per titik agar kurva tidak bergerigi. 3. Hindari mengukur di area berpori atau terkelupas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada lapisan galvanis <code>Zn</code> di atas baja karbon, <em>line scan</em> memperlihatkan zona transisi <code>Fe–Zn</code> (<em>intermetallic</em>) di mana kurva <code>Zn</code> turun perlahan sementara <code>Fe</code> naik bertahap. Latihan: mengapa kurva <em>line scan</em> melintasi batas tajam ideal tidak pernah berbentuk tangga <code>90°</code> tegak lurus? Jawaban: efek konvolusi ukuran volume interaksi elektron (<code>~1 μm</code>).</p>
<h4>Batas Cakupan</h4><p>Aplikasi praktis pada penampang melintang lapisan dan sambungan.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemetaan <code>2D</code> pada Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menarik <em>line scan</em> miring tidak tegak lurus antarmuka sehingga tebal lapisan tampak lebih besar.</p>
</details>
<details>
<summary><h3>E. Standar Praktik Terbaik <code>ASTM E1508</code> untuk Analisis <code>EDS</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Melengkapi protokol dokumentasi Bab 6 dan Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengikuti alur kerja terstandar mulai dari kalibrasi energi detektor hingga pelaporan spektrum.</p>
<h4>Poin bahasan</h4><p>Standar <strong><code>ASTM E1508-12a</code></strong> mengatur prosedur akuisisi, kalibrasi energi (memakai <code>Cu</code> atau <code>Al</code>), identifikasi puncak, serta pelaporan ketidakpastian pada spektroskopi <code>EDS</code>. Mengikuti standar ini membuat data laboratorium dapat diterima dalam audit mutu dan investigasi resmi.</p>
<h4>Definisi &amp; notasi</h4><p>Titik cek kalibrasi rutin: pergeseran puncak <code>Cu Lα</code> (<code>0,93 keV</code>) dan <code>Cu Kα</code> (<code>8,04 keV</code>) harus <code>&lt; ±5–10 eV</code> (ASTM E1508-12a, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek kalibrasi <code>Cu</code> di awal sesi. 2. Catat <code>kV</code>, <code>WD</code>, <em>dead time</em>, waktu hidup (<em>live time</em>), dan status standar/tanpa standar. 3. Sertakan spektrum penuh (<code>0–20 keV</code>) di lampiran laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika puncak <strong><code>Cu Kα</code></strong> bergeser <code>+50 eV</code> ke <code>8,09 keV</code>, identifikasi seluruh puncak unsur di sebelahnya ikut kacau! Kalibrasi ulang <code>5 menit</code> dengan keping tembaga murni menyelamatkan seluruh sesi uji. Latihan: mengapa spektrum perlu ditampilkan minimal hingga <code>20 keV</code> saat <code>E₀ = 20 kV</code>? Jawaban: memastikan tidak ada garis <code>Kα</code> unsur berat yang terpotong.</p>
<h4>Batas Cakupan</h4><p>Standarisasi mutu laboratorium mikroskopi elektron.</p>
<h4>Keterkaitan</h4><p>Melengkapi protokol dokumentasi Bab 6 dan Buku 52.</p>
<h4>Kesalahan umum</h4><p>Melaporkan tabel <code>wt%</code> tanpa pernah melampirkan grafik spektrum aslinya.</p>
</details>
<details>
<summary><h3>F. Efek <em>Bremsstrahlung</em> dan Rasio <em>Peak-to-Background</em> (<code>P/B</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 8 (Analisis EDS: Titik, Line Scan, Kuantifikasi, dan Peta): Mendukung pemahaman peta <code>Net/Quant</code> di Bab 9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kualitas statistik spektrum dan memahami mengapa latar naik di daerah ber-<code>Z</code> berat.</p>
<h4>Poin bahasan</h4><p>Intensitas latar <strong><code>Bremsstrahlung</code></strong> berbanding lurus dengan nomor atom rata-rata <strong><code>Z</code></strong>. Akibatnya, unsur minor yang sama (<code>1 wt%</code>) tampak lebih mudah dibaca pada matriks ringan (mis. <code>Al</code> atau <code>C</code>) dibandingkan matriks sangat berat (<code>W</code> atau <code>Au</code>) karena rasio <strong><code>P/B</code></strong> lebih tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Kramers: <code>I_cont ∝ Z · (E₀ - E) / E</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan rasio <code>P/B</code> saat mengevaluasi apakah sebuah puncak kecil nyata atau sekadar fluktuasi latar. 2. Gunakan waktu hitung (<em>live time</em>) lebih lama pada matriks <code>Z</code> berat.</p>
<h4>Contoh &amp; latihan</h4><p>Kadar <strong><code>1 wt% Si</code></strong> menghasilkan puncak yang sangat menonjol di dalam <strong>aluminium (<code>Z=13</code>)</strong>, namun hampir tenggelam di dalam matriks <strong>emas (<code>Z=79</code>)</strong> akibat latar <em>Bremsstrahlung</em> yang <code>6×</code> lebih tinggi! Latihan: apa yang terjadi pada batas bawah spektrum <em>continuum</em> mendekati energi <code>0</code>? Jawaban: anjlok tajam ke nol akibat serapan foton oleh jendela detektor dan sampel sendiri.</p>
<h4>Batas Cakupan</h4><p>Penjelasan kuantitatif di balik latar spektrum <code>EDS</code>.</p>
<h4>Keterkaitan</h4><p>Mendukung pemahaman peta <code>Net/Quant</code> di Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengecek keberadaan puncak <code>1 wt%</code> di sampel berat dengan <em>live time</em> hanya <code>5 detik</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyusun peta sebaran unsur <code>2D</code> yang jernih, cepat, dan bebas warna palsu.</p>
<details>
<summary><h3>A. Prinsip Pemetaan Unsur <em>Hypermap</em> (<em>Spectral Imaging</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 9 (Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase): Memudahkan kerja sama antara analis SEM dan analis Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keunggulan merekam spektrum penuh pada setiap piksel dibandingkan peta jendela energi sempit.</p>
<h4>Poin bahasan</h4><p>Metode <em>mapping</em> lama hanya menyimpan cacah di jendela energi sempit (<em>windowed</em>). Sistem modern merekam <strong>spektrum <code>EDS</code> lengkap di tiap piksel <code>(x, y)</code></strong> (<em>spectral imaging / hypermap</em>). Keuntungannya luar biasa: analis dapat mengolah ulang, memilih unsur baru, atau mengekstrak spektrum dari satu pulau inklusi tanpa mengulang pemindaian di SEM!</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran data: <code>N_x × N_y × N_channel</code> (mis. <code>256 × 192 × 2048</code> kanal) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Simpan berkas proyek <em>hypermap</em> mentah. 2. Gunakan resolusi sedang (<code>256×192</code> atau <code>512×384</code>) agar cacah per piksel tetap memadai. 3. Cek ulang spektrum lokal untuk mengonfirmasi warna peta.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <em>hypermap</em>, setelah sesi SEM selesai kita tetap bisa menarik kotak kecil di atas satu bintik putih berukuran <code>2 μm</code> lalu menghasilkan spektrum <code>Point ID</code> murninya! Latihan: mengapa menaikkan resolusi peta menjadi <code>2048×1536</code> tanpa menambah waktu rekam justru merusak hasil? Jawaban: jumlah foton terbagi ke terlalu banyak piksel sehingga peta penuh bintik kosong.</p>
<h4>Batas Cakupan</h4><p>Strategi akuisisi data kaya untuk arsip investigasi.</p>
<h4>Keterkaitan</h4><p>Memudahkan kerja sama antara analis SEM dan analis Buku 52.</p>
<h4>Kesalahan umum</h4><p>Hanya mengekspor gambar <code>PNG</code> peta warna tanpa menyimpan berkas <em>hypermap</em> mentah.</p>
</details>
<details>
<summary><h3>B. Peta <em>Gross Counts</em> vs Peta <em>Quant/Net Intensity</em> (De-konvolusi)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 9 (Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase): Terkait langsung dengan pemisahan <em>overlap</em> Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kemunculan warna palsu akibat latar <em>Bremsstrahlung</em> tinggi di daerah <code>Z</code> berat.</p>
<h4>Poin bahasan</h4><p>Peta <strong><code>gross counts</code></strong> (mentah) menjumlahkan puncak ditambah latar <em>Bremsstrahlung</em>. Karena material <code>Z</code> tinggi memancarkan latar jauh lebih kuat, daerah berat sering <strong>menyala palsu di peta unsur lain yang sebenarnya tidak ada</strong>! Solusinya adalah beralih ke peta <strong><code>Net Intensity</code></strong> atau <strong><code>Quant Map</code></strong> yang mengurangkan latar dan memisahkan <em>overlap</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Sinyal bersih: <code>I_net = I_gross - I_background</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>Gross Map</em> hanya untuk pratinjau cepat saat akuisisi. 2. Wajib beralih ke <strong><code>Net / Quant Map</code></strong> sebelum menyimpulkan adanya segregasi unsur minor.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sampel solder <code>Pb–Sn</code>, peta <em>gross</em> <strong><code>Ti</code></strong> atau <strong><code>S</code></strong> bisa tampak menyala terang di seluruh area timbal (<code>Pb</code>) akibat tingginya latar <em>Bremsstrahlung</em> dan <em>overlap</em> <code>Pb Mα</code>, tetapi di <strong><code>Quant Map</code></strong> area tersebut langsung bersih kosong! Latihan: kapan latar <em>Bremsstrahlung</em> menjadi paling tinggi? Jawaban: pada matriks ber-<code>Z</code> tinggi dan energi rendah–menengah.</p>
<h4>Batas Cakupan</h4><p>Aturan pencegahan artefak paling penting dalam pemetaan unsur.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan pemisahan <em>overlap</em> Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan suatu unsur tersebar merata hanya dari peta <em>gross</em> yang penuh latar putih.</p>
</details>
<details>
<summary><h3>C. Peta Gabungan (<code>Layered Image</code>) dan Strategi Warna Kontras</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 9 (Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase): Mendukung studi kasus Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun overlay warna yang ramah dibaca tanpa saling menutupi atau membingungkan pembaca.</p>
<h4>Poin bahasan</h4><p>Menumpuk <code>6</code> peta unsur sekaligus di atas citra <code>BSE</code> akan menghasilkan warna abu-abu keruh tak terbaca. Gunakan <strong>maksimal <code>3</code> warna primer berbeda tajam</strong> (mis. Merah–Hijau–Biru atau Sian–Magenta–Kuning) untuk tiap <em>layered image</em>, dan pisahkan sisanya menjadi panel kisi kecil (<em>montage</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah visualisasi: maks <code>3</code> kanal warna bertumpuk + selalu sertakan citra <code>BSE/SE</code> referensi di sampingnya (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih palet warna ramah buta warna (mis. <em>Cyan–Yellow–Magenta</em>). 2. Tampilkan <em>panel montage</em> untuk semua unsur relevan (<code>≥ 4</code> unsur). 3. Cantumkan label unsur &amp; <code>scale bar</code> di tiap panel.</p>
<h4>Contoh &amp; latihan</h4><p>Pada korosi baja tahan karat, menampilkan panel <code>SE/BSE</code>, <strong><code>Fe</code> (biru)</strong>, <strong><code>Cr</code> (hijau)</strong>, <strong><code>O</code> (merah)</strong>, dan <strong><code>Cl</code> (kuning)</strong> secara terpisah langsung memperlihatkan endapan klorida di dasar sumuran (<em>pit</em>). Latihan: mengapa <code>Cl</code> dan <code>O</code> sebaiknya dicek pula dalam spektrum lokal sumuran? Jawaban: memastikan warna <code>Cl</code> di dasar lubang bukan akibat <em>noise</em> latar rendah.</p>
<h4>Batas Cakupan</h4><p>Standar penyajian visual laporan industri dan publikasi.</p>
<h4>Keterkaitan</h4><p>Mendukung studi kasus Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menumpuk <code>8</code> warna unsur di satu gambar tanpa legenda dan mengklaim semuanya terlihat jelas.</p>
</details>
<details>
<summary><h3>D. Peta Fasa (<em>Phase Mapping</em>) Berbasis Komposisi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 9 (Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase): Terkait dengan analisis inklusi Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelompokkan piksel berspektrum serupa menjadi peta distribusi fasa otomatis beserta persen luasnya.</p>
<h4>Poin bahasan</h4><p>Dari data <em>hypermap</em>, algoritma <em>clustering</em> dapat mengelompokkan jutaan piksel menjadi beberapa fasa diskret (mis. <em>Matriks Baja</em>, <em>Inklusi <code>MnS</code></em>, <em>Oksida <code>Al₂O₃</code></em>, <em>Pori</em>) sehingga diperoleh <strong>fraksi luas (%) tiap fasa</strong> secara otomatis.</p>
<h4>Definisi &amp; notasi</h4><p>Validasi wajib: inspeksi spektrum rata-rata (<code>sum spectrum</code>) dari tiap kelompok fasa (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan <em>phase clustering</em> pada area datar dipoles. 2. Verifikasi setiap klaster memiliki komposisi kimia yang masuk akal secara metalurgi. 3. Abaikan piksel tepi campuran (<em>boundary pixels</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam evaluasi kebersihan baja, <em>phase mapping</em> pada area <code>500 × 400 μm</code> otomatis menghitung <strong><code>0,42%</code> luas inklusi <code>MnS</code></strong> dan <strong><code>0,15%</code> oksida <code>Al₂O₃</code></strong>. Latihan: apa penyebab munculnya &#x27;fasa palsu&#x27; tipis tepat di batas antara inklusi dan matriks? Jawaban: volume interaksi melintasi batas sehingga spektrumnya merupakan campuran keduanya.</p>
<h4>Batas Cakupan</h4><p>Menjembatani EDS menuju analisis kuantitatif struktur mikro.</p>
<h4>Keterkaitan</h4><p>Terkait dengan analisis inklusi Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menerima hasil klaster otomatis tanpa memeriksa spektrum masing-masing fasa.</p>
</details>
<details>
<summary><h3>E. Mengatasi <em>Sample Drift</em> Saat Pemetaan Berdurasi Panjang</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 9 (Pemetaan Unsur (EDS Mapping) dan Kombinasi Fase): Melengkapi kualitas akuisisi Bab 6 dan Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaktifkan fitur kompensasi pergeseran mekanis (<em>drift correction</em>) pada <em>mapping</em> resolusi tinggi.</p>
<h4>Poin bahasan</h4><p>Pemetaan <code>EDS</code> beresolusi tinggi sering memakan waktu <code>15–60 menit</code>. Pergeseran panggung akibat pemuaian termal (<code>1–2 μm/jam</code>) membuat peta warna bergeser menjauh dari gambar <code>BSE</code> asli! Fitur <strong><code>drift correction</code></strong> secara berkala memotret ulang citra <code>SE/BSE</code> referensi lalu menggeser koordinat pemindaian agar tetap tepat sasaran.</p>
<h4>Definisi &amp; notasi</h4><p>Indikator visual <em>drift</em>: kontur unsur bergeser miring menjauhi batas fisik partikel pada citra referensi (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Biarkan sampel dan suhu ruang stabil <code>10–15 menit</code> sebelum mulai. 2. Aktifkan <em>drift correction</em> tiap <code>1–2</code> <em>frame</em> peta. 3. Pastikan ada fitur sudut tegas di bidang pandang sebagai jangkar <em>tracking</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika menganalisis lapisan tipis <code>500 nm</code> selama <code>30 menit</code>, <em>drift</em> sebesar <code>1 μm</code> saja langsung menggeser peta <strong><code>Cr</code></strong> keluar dari posisi lapisan aslinya! Latihan: mengapa sampel isolator yang <em>charging</em> menggagalkan <em>drift correction</em>? Jawaban: gambar referensi melompat acak sehingga algoritma pelacak kehilangan jejak fitur.</p>
<h4>Batas Cakupan</h4><p>Praktik menjaga ketepatan posisi peta unsur.</p>
<h4>Keterkaitan</h4><p>Melengkapi kualitas akuisisi Bab 6 dan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Membiarkan <em>mapping</em> berjalan semalaman tanpa <em>drift correction</em> pada lapisan sub-mikrometer.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan dua detektor lanjut yang sering dipasang bersama SEM: <em>WDS</em> untuk akurasi kimia jejak serta <em>EBSD</em> untuk peta orientasi kristal.</p>
<details>
<summary><h3>A. Prinsip <em>Wavelength-Dispersive Spectroscopy</em> (<code>WDS</code>) vs <code>EDS</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 10 (WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM): Menjelaskan batas deteksi Bab 7 dan <em>overlap</em> Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa <code>WDS</code> sanggup memisahkan puncak yang tumpang tindih dan mendeteksi kadar unsur <code>ppm</code>.</p>
<h4>Poin bahasan</h4><p>Jika <code>EDS</code> memisahkan foton sinar-X berdasarkan <strong>energi listrik</strong> di <code>SDD</code>, maka <strong><code>WDS</code></strong> memakai <strong>kristal pendifraksi (hukum Bragg)</strong> untuk memilih satu panjang gelombang secara mekanis! Hasilnya: resolusi energi <strong><code>10×</code> lebih tajam (<code>~5–15 eV</code>)</strong> dan batas deteksi turun hingga <strong><code>~100 ppm</code></strong>, tetapi prosesnya jauh lebih lambat karena memindai satu unsur tiap kali.</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Bragg: <code>n · λ = 2 · d · sin θ</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>EDS</code> untuk survei cepat semua unsur sekaligus. 2. Gunakan <strong><code>WDS</code></strong> saat wajib memisahkan <strong><code>Mo Lα</code> vs <code>S Kα</code></strong> atau mengukur kadar <strong><code>C/N/O</code> rendah</strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat <code>SS 316L</code>, <code>EDS</code> tidak bisa membedakan <code>S Kα (2,31 keV)</code> dari <code>Mo Lα (2,29 keV)</code> (jarak <code>~20 eV</code>), sedangkan <strong><code>WDS</code></strong> (<code>FWHM ~10 eV</code>) memisahkan keduanya menjadi dua puncak kembar terpisah jelas! Latihan: mengapa <code>WDS</code> tidak menggantikan <code>EDS</code> di semua laboratorium rutin? Jawaban: mahal, lambat, membutuhkan sampel datar sempurna dan kalibrasi standar ketat.</p>
<h4>Batas Cakupan</h4><p>Pelengkap kimia presisi tinggi di luar jangkauan <code>EDS</code>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan batas deteksi Bab 7 dan <em>overlap</em> Bab 8.</p>
<h4>Kesalahan umum</h4><p>Meminta analisis cepat <code>50</code> titik sekaligus pada permukaan kasar menggunakan <code>WDS</code>.</p>
</details>
<details>
<summary><h3>B. Pengantar <em>Electron Backscatter Diffraction</em> (<code>EBSD</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 10 (WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM): Melengkapi <code>ECC</code> pada Bab 5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara membaca pola pita Kikuchi untuk memetakan orientasi kristal dan ukuran butir.</p>
<h4>Poin bahasan</h4><p>Pada <strong><code>EBSD</code></strong>, sampel dipoles sangat halus dan <strong>dimiringkan curam (<code>70°</code>)</strong> terhadap berkas elektron. Elektron terdifraksi membentuk pola pita garis terang (<strong>pita Kikuchi</strong>) di layar fosfor yang langsung menentukan struktur fasa kristal (mis. <em>BCC ferit</em> vs <em>FCC austenit</em>) dan sudut orientasi tiap butir.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat wajib <code>EBSD</code>: <em>tilt</em> <strong><code>70°</code></strong>, poles koloidal silika bebas regangan plastis (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan sampel datar sempurna dan bebas lapis deformasi (<em>Beilby layer</em>). 2. Setel <code>E₀ = 20 kV</code>, arus tinggi (<code>nA</code>). 3. Petakan <em>Inverse Pole Figure (IPF)</em> dan batas butir (<em>LAGB/HAGB</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja <em>duplex stainless steel</em>, <code>EBSD</code> memisahkan dengan akurat rasio fasa <strong>austenit (<code>FCC</code>)</strong> terhadap <strong>ferit (<code>BCC</code>)</strong> sekaligus mendeteksi orientasi <em>texture</em> hasil pengerolan. Latihan: mengapa <code>EDS</code> saja sulit membedakan ferit vs austenit pada baja karbon murni? Jawaban: komposisi kimianya identik; pembedanya adalah <strong>struktur kristal</strong>!</p>
<h4>Batas Cakupan</h4><p>Pengantar kristalografi mikro di dalam SEM.</p>
<h4>Keterkaitan</h4><p>Melengkapi <code>ECC</code> pada Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sampel hasil poles mekanik kasar ke <code>EBSD</code> lalu bingung pola Kikuchi tidak muncul.</p>
</details>
<details>
<summary><h3>C. Membedakan Fasa Identik Kimia dengan <code>EBSD</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 10 (WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM): Rujukan silang ke XRD ruah (Buku 55).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan <code>EBSD</code> untuk menyelesaikan masalah polimorfisme logam, oksida, dan las.</p>
<h4>Poin bahasan</h4><p>Dua fasa bisa memiliki komposisi unsur yang sama persis (<code>Ti</code> α-<em>HCP</em> vs β-<em>BCC</em>, atau <code>ZrO₂</code> monoklinik vs tetragonal) sehingga terlihat sama di <code>EDS</code>. <code>EBSD</code> langsung membedakan keduanya dari geometri pola Kikuchi.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria identifikasi fasa: <code>MAD</code> (<em>Mean Angular Deviation</em>) <strong><code>&lt; 0,5°–1,0°</code></strong> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Siapkan <em>database</em> kandidat kristal fasa di perangkat lunak. 2. Cek nilai <code>MAD</code> untuk memastikan tidak salah indeks (<em>mis-indexing</em>). 3. Gabungkan peta <code>EBSD + EDS</code> bila fasa juga berbeda unsur.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sambungan las baja tahan karat, <code>EBSD</code> memverifikasi apakah retak panas terjadi di sepanjang batas butir <em>austenit</em> berenergi tinggi (<code>HAGB &gt; 15°</code>) atau batas kembaran (<em>twin</em>). Latihan: apakah <code>EBSD</code> dapat digunakan langsung pada permukaan patah kasar? Jawaban: tidak, permukaan patah kasar memotong lintasan difraksi Kikuchi.</p>
<h4>Batas Cakupan</h4><p>Aplikasi lanjutan SEM untuk analisis kristalografi lokal.</p>
<h4>Keterkaitan</h4><p>Rujukan silang ke XRD ruah (Buku 55).</p>
<h4>Kesalahan umum</h4><p>Menganggap angka <code>MAD = 2,5°</code> sebagai hasil identifikasi fasa yang sah.</p>
</details>
<details>
<summary><h3>D. Peta <em>Phase</em>, <em>Kernel Average Misorientation</em> (<code>KAM</code>), dan Regangan Lokal</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 10 (WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM): Mendukung evaluasi akar kerusakan pada Buku 52 dan Buku 56.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca derajat deformasi plastis dan kerapatan dislokasi secara kualitatif lewat <code>KAM</code>.</p>
<h4>Poin bahasan</h4><p>Logam yang mengalami pengerjaan dingin atau kelelahan menyimpan distorsi kisi halus yang menggeser orientasi kristal lokal antar-piksel bertetangga. Peta <strong><code>KAM</code></strong> memvisualisasikan akumulasi regangan plastis tersebut tanpa merusak sampel.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang batas <code>KAM</code> umumnya dibatasi sudut <code>&lt; 5°</code> agar batas butir sejati tidak ikut dihitung (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>KAM</code> pada ukuran langkah (<em>step size</em>) seragam. 2. Bandingkan nilai <code>KAM</code> rata-rata area dekat las vs logam induk.</p>
<h4>Contoh &amp; latihan</h4><p>Di sekitar zona terpengaruh panas (<em>HAZ</em>) baja pipa, peta <code>KAM</code> langsung menyoroti pita konsentrasi regangan tinggi yang rentan retak korosi tegangan. Latihan: mengapa <code>step size</code> berbeda tidak boleh dibandingkan mentah nilai <code>KAM</code>-nya? Jawaban: perubahan jarak piksel mengubah gradien sudut lokal yang terukur.</p>
<h4>Batas Cakupan</h4><p>Pengenalan singkat indikator mikro-deformasi berbasis <code>EBSD</code>.</p>
<h4>Keterkaitan</h4><p>Mendukung evaluasi akar kerusakan pada Buku 52 dan Buku 56.</p>
<h4>Kesalahan umum</h4><p>Membandingkan peta <code>KAM</code> hasil <code>step size</code> <code>0,1 μm</code> langsung terhadap <code>1,0 μm</code>.</p>
</details>
<details>
<summary><h3>E. Kapan Memilih <code>EDS</code> vs <code>WDS</code> vs <code>EBSD</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 10 (WDS dan EBSD sebagai Pelengkap Utama di Kolom SEM): Menghubungkan ke strategi Bab 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum keputusan cepat kombinasi detektor tambahan di dalam satu ruang SEM.</p>
<h4>Poin bahasan</h4><p>Gunakan <strong><code>EDS</code></strong> sebagai standar wajib pertama (cepat, semua unsur mayor/minor <code>&gt; 0,5 wt%</code>). Naik ke <strong><code>WDS</code></strong> bila terhambat <em>overlap</em> energi atau butuh kadar jejak <code>ppm</code>. Gunakan <strong><code>EBSD</code></strong> bila pertanyaannya adalah <strong>struktur kristal, tekstur, atau regangan lokal</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan cepat: <em>Unsur cepat</em> → <code>EDS</code>; <em>Akurasi/jejak/overlap</em> → <code>WDS</code>; <em>Kristal/butir/regangan</em> → <code>EBSD</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan sampel datar dipoles sebelum menjadwalkan <code>WDS</code> atau <code>EBSD</code>. 2. Catat estimasi waktu uji (<code>EDS</code>: menit; <code>WDS/EBSD</code>: jam).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam kasus kegagalan karbida <code>WC–Co</code>, <code>EDS</code> cukup untuk mengecek sebaran <code>Co</code>, <code>WDS</code> dipakai bila butuh kadar <code>C</code> presisi, dan <code>EBSD</code> dipakai untuk memetakan distribusi ukuran butir <code>WC</code>. Latihan: detektor mana yang tetap bisa berjalan agak baik pada sampel sedikit miring/kasar? Jawaban: <strong><code>EDS</code></strong> (asal bebas <em>shadowing</em>).</p>
<h4>Batas Cakupan</h4><p>Penutup teknis spektrum detektor di ruang SEM.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke strategi Bab 15.</p>
<h4>Kesalahan umum</h4><p>Meminta ketiga teknik dijalankan sekaligus tanpa memeriksa syarat preparasi permukaan.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan <em>Transmission Electron Microscopy (TEM)</em> yang menembus sampel ultra-tipis untuk melihat dislokasi, endapan nano, dan susunan atom.</p>
<details>
<summary><h3>A. Prinsip Transmisi Elektron Berenergi Tinggi (<code>80–300 kV</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 11 (Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi): Pembanding langsung terhadap arsitektur SEM (Bab 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa sampel TEM wajib sangat tipis (<code>&lt; 100 nm</code>) agar elektron dapat menembusnya.</p>
<h4>Poin bahasan</h4><p>Berbeda dari SEM yang menangkap elektron pantul dari permukaan, <strong><code>TEM</code></strong> menembakkan elektron berenergi <strong><code>80–300 keV</code></strong> <strong>menembus sampel ultra-tipis (<code>&lt; 100 nm</code>)</strong> lalu memproyeksikannya ke layar fosfor atau kamera <code>CMOS</code>. Resolusi atomiknya menembus <strong><code>&lt; 0,1 nm</code></strong>, cukup untuk melihat baris atom tunggal!</p>
<h4>Definisi &amp; notasi</h4><p>Panjang gelombang relativistik elektron pada <code>200 kV</code>: <strong><code>λ ≈ 0,00251 nm</code></strong> (<code>2,51 pm</code>) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>200 kV</code> untuk logam/keramik standar. 2. Turunkan ke <code>80–120 kV</code> untuk polimer atau sampel biologis yang sensitif kerusakan radiasi (<em>beam damage</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Bila sampel baja terlalu tebal (<code>&gt; 200 nm</code>), hampir seluruh elektron terserap atau terserak inelastis sehingga citra tampak hitam pekat tak terbaca. Latihan: mengapa rumus non-relativistik tidak cukup tepat pada <code>200 kV</code>? Jawaban: pada <code>200 kV</code>, kecepatan elektron mencapai <code>~70%</code> kecepatan cahaya sehingga efek massa relativistik signifikan.</p>
<h4>Batas Cakupan</h4><p>Pengantar fisika elektron transmisi tanpa formalisme kuantum berat.</p>
<h4>Keterkaitan</h4><p>Pembanding langsung terhadap arsitektur SEM (Bab 2).</p>
<h4>Kesalahan umum</h4><p>Mengirim spesimen potongan gergaji tebal <code>2 mm</code> ke operator TEM tanpa preparasi penipisan.</p>
</details>
<details>
<summary><h3>B. Mode <em>Bright Field</em> (<code>BF</code>) vs <em>Dark Field</em> (<code>DF</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 11 (Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi): Dasar membaca dislokasi dan presipitat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pembentukan kontras citra menggunakan berkas langsung versus berkas terdifraksi.</p>
<h4>Poin bahasan</h4><p>Di dalam lensa objektif TEM terdapat <strong><code>objective aperture</code></strong>. Jika kita membiarkan hanya <strong>berkas transmisi langsung</strong> yang lewat, terbentuk citra <strong><code>Bright Field (BF)</code></strong> (lubang/tipis terang, endapan padat/difraksi gelap). Jika kita memilih satu <strong>berkas terdifraksi Bragg</strong>, terbentuk citra <strong><code>Dark Field (DF)</code></strong> yang menyalakan kristal/endapan berorientasi tertentu saja!</p>
<h4>Definisi &amp; notasi</h4><p>Mekanisme kontras TEM utama: <em>mass-thickness contrast</em> (sampel amorf) dan <em>diffraction contrast</em> (sampel kristal) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>BF</code> untuk melihat gambaran umum morfologi, batas butir, dan dislokasi. 2. Pindah ke <code>DF</code> untuk memisahkan ukuran dan distribusi endapan koheren halus (<code>2–10 nm</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada paduan aluminium <code>Al–Cu</code> (<em>age-hardened</em>), citra <code>DF</code> menyorot endapan jarum <code>θ&#x27;</code> dengan sangat terang di atas latar hitam pekat sehingga distribusi panjangnya mudah dihitung! Latihan: mengapa daerah sampel yang sangat tipis tampak terang di <code>BF</code>? Jawaban: sedikit sekali elektron yang terhambur keluar dari bukaan <em>aperture</em>.</p>
<h4>Batas Cakupan</h4><p>Dua mode pencitraan klasik TEM.</p>
<h4>Keterkaitan</h4><p>Dasar membaca dislokasi dan presipitat.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan garis gelap kontras tekukan (<em>bend contour</em>) sebagai retak atau dislokasi.</p>
</details>
<details>
<summary><h3>C. Pola Difraksi Elektron Area Terpilih (<em>SAED</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 11 (Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi): Pelengkap mikro bagi XRD makro (Buku 55).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca titik atau cincin difraksi untuk mengenali kristal tunggal, polikristal, atau amorf.</p>
<h4>Poin bahasan</h4><p>Dengan menarik <em>intermediate lens</em> ke bidang fokus belakang, TEM langsung menampilkan pola <strong><code>SAED</code></strong> dari area kecil (<code>&lt; 1 μm</code>). <strong>Pola titik teratur</strong> menandakan kristal tunggal; <strong>cincin tajam konsentris</strong> menandakan polikristal nano; <strong>halo lebar kabur</strong> menandakan material amorf (kaca/polimer).</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan jari-jari cincin difraksi <code>R</code> ke jarak antar-bidang <code>d_hkl</code>: <code>R · d_hkl = L · λ</code> (<code>camera constant</code>) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalibrasi <code>L · λ</code> memakai standar emas (<code>Au</code>) atau silikon. 2. Ukur jari-jari cincin <code>R</code> atau jarak titik <code>R</code>. 3. Hitung <code>d_hkl</code> dan cocokkan ke kartu kristal (mis. <code>ICDD</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>L · λ = 2,00 Å·cm</code> dan cincin terdalam terukur <code>R = 0,98 cm</code>, maka <code>d_hkl = 2,00 / 0,98 = 2,04 Å</code> (cocok dengan bidang <code>Fe (110)</code>!). Latihan: bagaimana tampilan <code>SAED</code> lapisan karbon amorf pendukung <em>grid</em>? Jawaban: lingkaran halo samar yang kabur tanpa cincin tajam.</p>
<h4>Batas Cakupan</h4><p>Kemampuan kristalografi nano yang tak tertandingi SEM.</p>
<h4>Keterkaitan</h4><p>Pelengkap mikro bagi XRD makro (Buku 55).</p>
<h4>Kesalahan umum</h4><p>Membaca pola <code>SAED</code> dari area terlalu tebal sehingga dipenuhi sinyal hamburan ganda tak tajam.</p>
</details>
<details>
<summary><h3>D. Pencitraan Resolusi Tinggi (<code>HRTEM</code>) dan <em>Lattice Fringes</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 11 (Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi): Terkait dengan studi kasus lapisan nano Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami prinsip interferensi berkas langsung dan difraksi yang menampilkan baris kisi atom.</p>
<h4>Poin bahasan</h4><p><strong><code>HRTEM</code></strong> membuka <em>aperture</em> objektif lebar agar berkas langsung dan berkas terdifraksi saling berinterferensi (<em>phase contrast</em>). Hasilnya adalah <strong>pita-pita periodik (lattice fringes)</strong> yang jaraknya mewakili jarak antar-bidang atom <code>d_hkl</code> langsung pada skala <code>0,2 nm</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Jarak kisi atom khas logam: <code>d_111(Au) ≈ 0,235 nm</code>; <code>d_110(Fe) ≈ 0,203 nm</code> (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Luruskan orientasi kristal tepat sejajar sumbu zona (<em>zone axis</em>) via <em>double-tilt holder</em>. 2. Pastikan sampel amat tipis (<code>&lt; 20–30 nm</code>) agar interpretasi <em>phase contrast</em> valid.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk memastikan lapisan penghalang oksida <code>Al₂O₃</code> pada sambungan nano benar-benar kristalin atau amorf, <code>HRTEM</code> langsung memperlihatkan ketiadaan garis kisi (<em>amorf</em>) atau keteraturan atom (<em>kristalin</em>). Latihan: apakah setiap titik putih pada <code>HRTEM</code> selalu berarti satu atom? Jawaban: tidak selalu; tergantung ketebalan dan <em>defocus</em> lensa objektif!</p>
<h4>Batas Cakupan</h4><p>Pengenalan batas kemampuan pencitraan skala atom.</p>
<h4>Keterkaitan</h4><p>Terkait dengan studi kasus lapisan nano Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan posisi atom eksak dari <code>HRTEM</code> tanpa simulasi <em>contrast transfer function</em>.</p>
</details>
<details>
<summary><h3>E. Melihat Dislokasi dan Presipitat Koheren di TEM</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 11 (Pengantar TEM: Arsitektur, Mode Citra, dan Difraksi): Menjelaskan keunggulan mutlak TEM atas SEM untuk cacat internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kondisi <em>two-beam</em> dan kriteria tak terlihat (<code>g · b = 0</code>) untuk karakterisasi cacat kristal.</p>
<h4>Poin bahasan</h4><p>Dislokasi menimbulkan medan regangan kisi lokal yang membelokkan berkas elektron sehingga tampak sebagai <strong>garis hitam melengkung</strong> di <code>BF</code>. Dengan memiringkan kristal hingga hanya satu berkas difraksi kuat aktif (<em>two-beam</em>), dislokasi dengan vektor Burgers <code>b</code> tegak lurus vektor difraksi <code>g</code> akan menghilang (<code>g · b = 0</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria pemadaman dislokasi tepi: <strong><code>g · b = 0</code></strong> (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Amati kerapatan dislokasi pada baja hasil <em>cold work</em> vs <em>annealed</em>. 2. Gunakan variasi arah <em>tilt</em> agar tidak ada dislokasi yang tersembunyi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat yang diuji lelah, TEM memperlihatkan pembentukan <strong>dinding sel dislokasi</strong> (<em>dislocation cells</em>) dan jalur geser terlokalisasi — petunjuk penting mekanisme pengerasan siklik. Latihan: mengapa dislokasi tidak dapat dilihat di SEM standar? Jawaban: resolusi dan mekanisme kontras <code>SE/BSE</code> tidak peka terhadap medan regangan garis kisi <code>~1 nm</code>.</p>
<h4>Batas Cakupan</h4><p>Aplikasi puncak TEM untuk ilmu material logam.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keunggulan mutlak TEM atas SEM untuk cacat internal.</p>
<h4>Kesalahan umum</h4><p>Menghitung kerapatan dislokasi hanya dari satu sudut pandang tunggal (<code>b</code> sejajar kondisi padam).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Teknik Preparasi Sampel TEM dan STEM–EDS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan terbesar TEM — menyiapkan irisan setebal rambut dibagi seribu — serta mode pemindaian <code>STEM</code>.</p>
<details>
<summary><h3>A. Metode <em>Electropolishing</em> (<em>Twin-Jet</em>) untuk Logam</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 12 (Teknik Preparasi Sampel TEM dan STEM–EDS): Pembanding terhadap metode <code>FIB</code> dan <em>ion milling</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan cakram logam tipis berlubang dengan tepi transparan elektron secara cepat.</p>
<h4>Poin bahasan</h4><p>Untuk logam konduktif ruah, cakram <code>Ø 3 mm</code> ditipiskan mekanik hingga <code>~50–100 μm</code> lalu ditembak dua pancaran elektrolit dingin (<em>twin-jet electropolishing</em>). Begitu muncul lubang mikro di tengah, <strong>area tepi sekeliling lubang</strong> umumnya cukup tipis (<code>&lt; 100 nm</code>) untuk TEM!</p>
<h4>Definisi &amp; notasi</h4><p>Tahapan standar: <em>potong</em> → <em>ampelas ke <code>80 μm</code></em> → <em>punch <code>3 mm</code></em> → <em>twin-jet</em> hingga <em>auto-stop</em> sensor cahaya (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan suhu elektrolit dingin (<code>-20°C</code> s.d. <code>-40°C</code> dengan es kering/LN₂). 2. Bilas cepat di metanol/etanol murni setelah lubang terbentuk. 3. Periksa keamanan bahan kimia (hindari asam perklorat tanpa lemari asam khusus!).</p>
<h4>Contoh &amp; latihan</h4><p>Pada baja paduan homogen, <em>twin-jet</em> menghasilkan area pengamatan TEM luas dan <strong>bebas kerusakan ion</strong> dalam <code>&lt; 10 menit</code>. Latihan: kelemahan utama <em>electropolishing</em> pada paduan dua fasa sangat berbeda? Jawaban: satu fasa lebih cepat larut (<em>preferential etching</em>) sehingga fasa lainnya menonjol tebal.</p>
<h4>Batas Cakupan</h4><p>Metode klasik terbaik untuk logam paduan ruah.</p>
<h4>Keterkaitan</h4><p>Pembanding terhadap metode <code>FIB</code> dan <em>ion milling</em>.</p>
<h4>Kesalahan umum</h4><p>Mencelup cakram <code>Ø 3 mm</code> terlalu lama setelah lubang terbentuk sehingga seluruh tepi tipis larut habis.</p>
</details>
<details>
<summary><h3>B. <em>Focused Ion Beam</em> (<code>FIB</code>) untuk <em>Site-Specific Lift-Out</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 12 (Teknik Preparasi Sampel TEM dan STEM–EDS): Terkait langsung dengan artefak Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengekstrak irisan TEM tepat dari satu lokasi cacat spesifik seperti batas butir atau retak mikro.</p>
<h4>Poin bahasan</h4><p>Ketika kita ingin memeriksa <strong>tepat satu lapisan <code>10 nm</code> di bawah goresan</strong> atau <strong>tepat ujung retak mikro</strong>, <em>electropolishing</em> buta tidak bisa dipakai. <strong><code>FIB</code> (berkas ion <code>Ga⁺</code>)</strong> memahat sampel mikro di dalam ruang SEM, mengangkatnya memakai <em>micromanipulator</em>, menempelkannya di <em>grid</em>, lalu menipiskannya hingga <code>&lt; 80 nm</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Tahapan wajib <em>FIB</em>: <em>lapisan pelindung <code>Pt/C</code></em> → <em>trench cut</em> → <em>lift-out</em> → <em>thinning</em> → <em>low-kV final polish (<code>2–5 kV</code>)</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu endapkan strip pelindung <code>Pt</code> di atas area target agar tidak terkikis ion. 2. Akhiri pemolesan pada energi ion rendah (<code>2–5 kV</code>) untuk memangkas lapisan amorf <code>Ga⁺</code>!</p>
<h4>Contoh &amp; latihan</h4><p><code>FIB</code> adalah standar emas industri semikonduktor untuk mengiris tepat satu transistor yang rusak dari jutaan transistor di wafer. Latihan: artefak khas sampel TEM buatan <code>FIB</code>? Jawaban: lapisan amorf permukaan dan <strong>implantasi ion <code>Ga</code></strong> (muncul puncak <code>Ga</code> pada <code>EDS</code>!).</p>
<h4>Batas Cakupan</h4><p>Menjelaskan fleksibilitas pemilihan lokasi mikro.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan artefak Bab 16.</p>
<h4>Kesalahan umum</h4><p>Lupa melapisi pelindung <code>Pt</code> di awal <code>FIB</code> sehingga lapisan permukaan atas yang dicari langsung terhapus.</p>
</details>
<details>
<summary><h3>C. Pemolesan Ion (<em>PIPS</em>) dan <em>Ultramicrotomy</em> untuk Keramik/Polimer</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 12 (Teknik Preparasi Sampel TEM dan STEM–EDS): Menegaskan bahwa preparasi adalah <code>70%</code> kunci keberhasilan TEM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan irisan tipis bagi material non-konduktif keras (keramik) atau lunak (polimer).</p>
<h4>Poin bahasan</h4><p>Keramik tidak dapat di-<em>electropolish</em> sehingga ditipiskan dengan tembakan ion <strong><code>Ar⁺</code></strong> berenergi rendah (<em>Precision Ion Polishing System / PIPS</em>) dari sudut landai (<code>4°–8°</code>). Sebaliknya, <strong>polimer lunak</strong> dan jaringan biologis diiris menggunakan pisau intan ultra-tajam (<strong><code>ultramicrotomy</code></strong>, sering pada suhu kriogenik).</p>
<h4>Definisi &amp; notasi</h4><p>Sudut tembak <code>PIPS</code>: <code>4°–8°</code> agar pemanasan dan kerusakan kisi minimum (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk keramik getas, gunakan pendingin nitrogen cair di <em>PIPS</em>. 2. Untuk polimer ber-<code>T_g</code> rendah (mis. karet), wajib pakai <strong><code>cryo-ultramicrotomy</code></strong> agar sampel membeku keras saat diiris.</p>
<h4>Contoh &amp; latihan</h4><p>Memotong karet silikon di suhu ruang hanya membuatnya melar tertekan pisau; membekukannya di <code>-120°C</code> menghasilkan pita irisan rapi setebal <code>70 nm</code>! Latihan: mengapa keramik tidak bisa memakai <em>twin-jet</em> elektrolit? Jawaban: keramik bersifat isolator listrik sehingga tidak dapat dilalui arus anodik.</p>
<h4>Batas Cakupan</h4><p>Melengkapi peta teknik preparasi untuk semua kelas material.</p>
<h4>Keterkaitan</h4><p>Menegaskan bahwa preparasi adalah <code>70%</code> kunci keberhasilan TEM.</p>
<h4>Kesalahan umum</h4><p>Mengiris sampel elastomer di suhu ruang lalu mengira garis robekan pisau sebagai struktur mikro asli.</p>
</details>
<details>
<summary><h3>D. Mode <strong><code>STEM</code></strong> dan Detektor <strong><code>HAADF</code></strong> (<em>Z-Contrast</em> Skala Atom)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 12 (Teknik Preparasi Sampel TEM dan STEM–EDS): Menghubungkan <code>BSE</code> (SEM) dengan analog resolusi atomnya di TEM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan pemindaian titik seperti SEM dengan transmisi elektron guna menghasilkan peta <code>Z</code> atomik.</p>
<h4>Poin bahasan</h4><p>Dalam mode <strong><code>STEM</code> (Scanning TEM)</strong>, berkas elektron difokuskan menjadi titik sekecil <strong><code>0,1 nm</code></strong> lalu dipindai di atas sampel tipis. Detektor <strong><code>HAADF</code> (High-Angle Annular Dark Field)</strong> menangkap elektron pantul elastis sudut besar, menghasilkan kontras <strong>hampir murni proporsional terhadap <code>Z^1,7–2</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Intensitas <code>HAADF</code>: <strong><code>I ∝ Z^1,7–2</code></strong> (<em>incoherent Z-contrast</em>, jauh lebih tegas dari <code>BSE</code>!) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>HAADF-STEM</code> untuk memetakan atom berat (<code>Pt, Au, Pd</code>) di atas penyangga ringan (<code>C, Al₂O₃</code>). 2. Gabungkan dengan <code>EDS</code> dan <code>EELS</code> serentak di setiap piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Pada katalis <code>Pt/Al₂O₃</code>, atom tunggal <strong><code>Pt</code> (<code>Z=78</code>)</strong> menyala seperti bintang putih terang di atas latar gelap abu-abu aluminium oksida (<code>Z_eff ≈ 10</code>)! Latihan: mengapa <code>HAADF-STEM</code> sangat disukai dibanding <code>HRTEM</code> untuk nanopartikel bimetal? Jawaban: <code>HAADF</code> bebas pembalikan kontras akibat <em>defocus</em> sehingga daerah terang pasti ber-<code>Z</code> lebih tinggi.</p>
<h4>Batas Cakupan</h4><p>Pengenalan teknologi mikroskopi elektron transmisi paling mutakhir.</p>
<h4>Keterkaitan</h4><p>Menghubungkan <code>BSE</code> (SEM) dengan analog resolusi atomnya di TEM.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan partikel tebal <code>Al</code> pasti atom berat tanpa menimbang efek ketebalan sampel.</p>
</details>
<details>
<summary><h3>E. <code>STEM–EDS</code> dan Pengantar <em>Electron Energy-Loss Spectroscopy</em> (<code>EELS</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 12 (Teknik Preparasi Sampel TEM dan STEM–EDS): Menjawab keterbatasan <code>EDS</code> unsur ringan di Bab 7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan spektroskopi sinar-X vs kehilangan energi elektron pada resolusi nanometer.</p>
<h4>Poin bahasan</h4><p>Karena sampel TEM amat tipis (<code>&lt; 100 nm</code>), <strong>volume interaksi menyusut drastis</strong> — resolusi spasial <strong><code>STEM–EDS</code></strong> mencapai <strong><code>~1–5 nm</code></strong> (dibanding <code>~1 μm</code> pada SEM!). Untuk unsur sangat ringan (<code>Li, B, C, N, O</code>) dan <strong>status valensi kimia (<code>Fe²⁺</code> vs <code>Fe³⁺</code>)</strong>, kita memakai <strong><code>EELS</code></strong> yang mengukur energi yang hilang dari elektron transmisi.</p>
<h4>Definisi &amp; notasi</h4><p>Keunggulan <code>EELS</code>: resolusi energi <strong><code>~0,5–1 eV</code></strong> (lebih dari <code>100×</code> lebih tajam dibanding <code>EDS</code>!) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>STEM–EDS</code> untuk peta unsur cepat <code>&gt; 2 nm</code>. 2. Gunakan <strong><code>EELS</code></strong> bila wajib membedakan <strong><code>Fe²⁺</code> vs <code>Fe³⁺</code></strong> atau mendeteksi <strong><code>Li</code> pada baterai</strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada lapisan katoda baterai <code>Li-ion</code>, <code>EDS</code> tidak bisa melihat <code>Li</code>, tetapi <strong><code>EELS</code></strong> memetakan distribusi <code>Li</code> dan perubahan bilangan oksidasi <strong><code>Ni/Co</code></strong> dalam skala nanometer! Latihan: mengapa <code>EELS</code> mensyaratkan sampel lebih tipis lagi (<code>&lt; 50 nm</code>)? Jawaban: bila terlalu tebal, elektron mengalami hamburan majemuk (<em>plural scattering</em>) yang mengaburkan tepi serapan.</p>
<h4>Batas Cakupan</h4><p>Batas tertinggi karakterisasi kimia nano.</p>
<h4>Keterkaitan</h4><p>Menjawab keterbatasan <code>EDS</code> unsur ringan di Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencoba mengukur <code>Li</code> menggunakan <code>EDS</code> konvensional padahal harus memakai <code>EELS</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas risiko radiasi elektron berenergi tinggi pada sampel sensitif serta praktik menjaga sampel tetap utuh selama pengamatan.</p>
<details>
<summary><h3>A. Mekanisme <em>Knock-On Damage</em> vs <em>Radiolysis</em> (Ionisasi)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 13 (Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM): Melengkapi pembahasan batas <code>TEM</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kerusakan akibat tumbukan atom langsung pada logam dari pemutusan ikatan kimia pada polimer.</p>
<h4>Poin bahasan</h4><p>Elektron <code>200 kV</code> membawa energi cukup besar untuk merusak material melalui dua cara: <strong><code>knock-on damage</code></strong> (menendang atom keluar dari posisi kisinya; dominan pada <strong>logam ringan/karbon/graphene</strong> di tegangan tinggi) dan <strong><code>radiolysis</code></strong> (memutus ikatan kovalen akibat ionisasi; dominan pada <strong>polimer, oksida ionik, &amp; sampel bio</strong>).</p>
<h4>Definisi &amp; notasi</h4><p>Ambang <code>knock-on</code> karbon/graphene: <strong><code>~80–86 kV</code></strong> (di atas <code>80 kV</code> atom karbon cepat terlempar!) (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk <em>graphene/CNT</em>, turunkan tegangan ke <strong><code>60–80 kV</code></strong> untuk mencegah <em>knock-on</em>. 2. Untuk polimer/bio, gunakan dosis rendah (<em>low-dose</em>), pendingin <strong><code>cryo-TEM</code></strong>, dan jangan berlama-lama di satu titik.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika mengamati kristal <strong><code>NaCl</code></strong> atau zeolit pada <code>200 kV</code>, titik fokus <code>STEM</code> dalam hitungan detik dapat melubangi sampel seperti bor laser! Latihan: mengapa menaikkan tegangan <code>kV</code> kadang justru <strong>mengurangi</strong> <em>radiolysis</em> pada sampel organik? Jawaban: elektron lebih cepat menembus sehingga peluang tumbukan ionisasi per satuan panjang turun.</p>
<h4>Batas Cakupan</h4><p>Kesadaran keselamatan sampel sebelum memfokuskan berkas kuat.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan batas <code>TEM</code>.</p>
<h4>Kesalahan umum</h4><p>Menaikkan dosis berkas maksimal saat memfokuskan sampel polimer lalu heran bentuknya meleleh.</p>
</details>
<details>
<summary><h3>B. Pemanasan Lokal dan Perubahan Fasa Induksi Berkas</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 13 (Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM): Terhubung langsung dengan Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah pemanasan lokal yang mengubah struktur kristal atau melebur partikel nano selama observasi.</p>
<h4>Poin bahasan</h4><p>Elektron inelastis mentransfer sebagian energinya menjadi panas lokal. Pada konduktor buruk (oksida, keramik, polimer) yang menempel di <em>grid</em> tipis, suhu titik fokus dapat naik puluhan hingga ratusan derajat sehingga memicu <strong>rekristalisasi atau reduksi oksida</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Indikator visual: pertumbuhan butir spontan, pergeseran batas, atau hilangnya <em>lattice fringes</em> seiring waktu (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Turunkan arus <em>probe</em> (<em>spot size</em>). 2. Gunakan <strong><code>cryo-holder</code></strong> untuk sampel sensitif. 3. Ambil foto pertama segera setelah masuk area baru (<em>fresh area</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada nanopartikel <strong><code>CuO</code></strong>, pemindaian terlalu lama di vakum tinggi TEM dapat mereduksinya menjadi <strong><code>Cu₂O</code> atau <code>Cu</code> logam</strong>! Latihan: cara cepat membuktikan fitur berubah karena berkas? Jawaban: bandingkan foto di detik ke-1 dan detik ke-60 pada posisi yang sama persis.</p>
<h4>Batas Cakupan</h4><p>Pengendalian artefak akibat perubahan energi selama observasi.</p>
<h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengambil <code>10</code> menit untuk fokus pada area yang akan difoto alih-alih fokus di area tetangga.</p>
</details>
<details>
<summary><h3>C. Keterbatasan Statistik Area Pandang Kecil (<em>Sampling Bias</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 13 (Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM): Jembatan menuju strategi kombinasi alat Bab 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari bahwa total volume sampel yang dilihat TEM tidak sampai satu butir debu.</p>
<h4>Poin bahasan</h4><p>Area transparan TEM biasanya hanya seluas beberapa puluh mikrometer persegi dengan ketebalan <code>&lt; 100 nm</code> — setara dengan <strong><code>~10⁻¹² cm³</code></strong> material! Sangat berbahaya jika langsung mengklaim <strong>seluruh batch pipa sepanjang <code>1 km</code> bersifat homogen</strong> hanya dari satu foto TEM!</p>
<h4>Definisi &amp; notasi</h4><p>Urutan skala karakterisasi wajib: <strong>Makro/Optik (mm)</strong> → <strong>SEM (μm)</strong> → <strong>TEM (nm)</strong> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan selalu survei luas di optik dan SEM sebelum memilih lokasi TEM. 2. Amati minimal <code>3–5</code> area/partikel terpisah untuk tiap kesimpulan kuantitatif.</p>
<h4>Contoh &amp; latihan</h4><p>Jika melaporkan ukuran rata-rata nanopartikel hanya dari <strong><code>5</code> partikel</strong> di satu foto <code>HRTEM</code>, ketidakpastian statistiknya amat besar. Ukurlah minimal <strong><code>100–200</code> partikel</strong> dari banyak bingkai! Latihan: mengapa istilah <code>&#x27;finding a needle in a haystack&#x27;</code> melekat pada TEM? Jawaban: resolusinya tertinggi tetapi bidang pandangnya paling sempit.</p>
<h4>Batas Cakupan</h4><p>Kaidah kehati-hatian ilmiah dalam menyimpulkan data skala nano.</p>
<h4>Keterkaitan</h4><p>Jembatan menuju strategi kombinasi alat Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu foto <code>TEM</code> tanpa data <code>SEM/optik</code> sebagai satu-satunya bukti akar kegagalan pabrik.</p>
</details>
<details>
<summary><h3>D. Pengenalan <em>Cryo-TEM</em> untuk Sampel Lunak dan Hidrasi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 13 (Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM): Melengkapi Bab 11–12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membekukan sampel cair secara ultra-cepat (vitrifikasi) agar struktur aslinya terjaga di vakum tinggi.</p>
<h4>Poin bahasan</h4><p>Sampel cairan, suspensi nanopartikel, atau protein akan rusak dan kering saat masuk vakum TEM. <strong><code>Cryo-TEM</code></strong> membekukan lapisan cairan tipis secara kilat (<code>&gt; 10⁴ °C/s</code> dalam etana cair) membentuk <strong>es amorf (vitrified ice)</strong> tanpa kristal es merusak, sehingga struktur asli tetap utuh diamati pada <code>-180°C</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Laju pendinginan vitrifikasi: menghindari kristalisasi es heksagonal yang menusuk membran lunak (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pertahankan suhu <em>grid</em> selalu di bawah <code>-160°C</code> selama transfer. 2. Gunakan kamera <em>direct electron detector</em> dosis ultra-rendah.</p>
<h4>Contoh &amp; latihan</h4><p>Teknologi <em>cryo-TEM</em> memungkinkan visualisasi langsung nanopartikel lipid vaksin <code>mRNA</code> dalam bentuk aslinya tanpa dikeringkan atau diwarnai logam berat. Latihan: mengapa pembekuan biasa di <em>freezer</em> <code>-20°C</code> merusak sampel biologis? Jawaban: pembekuan lambat menumbuhkan kristal es tajam yang merobek struktur nano.</p>
<h4>Batas Cakupan</h4><p>Wawasan perluasan aplikasi TEM di luar logam keras.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 11–12.</p>
<h4>Kesalahan umum</h4><p>Mengeringkan suspensi liposom di suhu ruang lalu mengira bentuk pipih keriput adalah bentuk aslinya.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Persiapan Sebelum Mengajukan Uji TEM</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 13 (Kerusakan Berkas (Beam Damage) dan Batas Pengukuran TEM): Rujukan praktis sebelum Bab 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun informasi wajib yang mempercepat sesi uji dan menghemat biaya sewa instrumen mahal.</p>
<h4>Poin bahasan</h4><p>Biaya operasional TEM per jam sangat tinggi. Sebelum mengajukan sampel, siapkan <strong>(1) pertanyaan ilmiah spesifik</strong>, <strong>(2) bukti citra optik/SEM sebelumnya</strong>, <strong>(3) komposisi perkiraan &amp; sensitivitas berkas</strong>, serta <strong>(4) batas target ketebalan/area (<code>FIB</code> vs twin-jet)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip efisiensi: <em>selesaikan semua yang bisa dijawab optik/SEM terlebih dahulu</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lampirkan foto lokasi target dengan koordinat <code>marker</code>. 2. Tentukan apakah perlu <code>BF/DF</code>, <code>SAED</code>, <code>HRTEM</code>, atau <code>STEM–EDS</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Peneliti yang datang membawa peta <code>SEM</code> bertanda panah jelas dapat menyelesaikan <em>FIB lift-out</em> dan pengamatan <code>STEM</code> dalam setengah waktu dibanding yang datang tanpa data pendahuluan. Latihan: apa kerugian utama jika mengajukan uji TEM tanpa mengetahui unsur mayor sampel? Jawaban: sulit memilih elektrolit preparasi dan rentang <code>kV</code> yang aman.</p>
<h4>Batas Cakupan</h4><p>Panduan manajemen laboratorium karakterisasi.</p>
<h4>Keterkaitan</h4><p>Rujukan praktis sebelum Bab 15.</p>
<h4>Kesalahan umum</h4><p>Memesan sesi <code>TEM</code> mahal untuk sekadar mengecek apakah suatu partikel berbentuk bulat.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Pengantar Atomic Force Microscopy (AFM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan mikroskop tanpa lensa dan tanpa vakum yang &#x27;meraba&#x27; permukaan dengan jarum nano untuk menghasilkan peta tinggi <code>Z</code> sejati.</p>
<details>
<summary><h3>A. Prinsip Kerja <em>Cantilever</em>, <em>Tip</em> Nano, dan <em>Laser Optical Lever</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 14 (Pengantar Atomic Force Microscopy (AFM)): Menjawab keterbatasan <code>Z</code> kualitatif SEM di Bab 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana pembengkokan lengan pegas mikro dibaca menjadi profil tinggi sub-nanometer.</p>
<h4>Poin bahasan</h4><p><strong><code>AFM</code></strong> tidak memakai berkas cahaya maupun elektron! Ia menggeser <strong>jarum ultra-tajam (tip, radius ujung <code>~2–20 nm</code>)</strong> di ujung lengan pegas lentur (<strong><code>cantilever</code></strong>). Gaya atomik tarik/tolak (van der Waals) membengkokkan <em>cantilever</em>, yang dideteksi secara sangat peka lewat pantulan <strong>sinar laser</strong> menuju detektor fotodioda empat kuadran (<em>PSPD</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Hukum Hooke gaya sentuh: <code>F = k · Δz</code> (<code>k</code> tipikal <code>0,01–40 N/m</code>) (Eaton &amp; West, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih <em>tip</em> keras (<code>k</code> tinggi) untuk mode <em>tapping</em> pada logam/keramik. 2. Pilih <em>tip</em> lunak (<code>k</code> rendah) untuk sampel lunak polimer/sel agar tidak tergores. 3. Pastikan alat berada di atas meja peredam getaran.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <em>cantilever</em> <code>k = 0,2 N/m</code> dan pembelokan <code>Δz = 5 nm</code>, gaya sentuh ke sampel hanya <strong><code>F = 0,2 × 5 = 1,0 nN</code></strong> (satu per semiliar newton!). Latihan: mengapa <code>AFM</code> tidak memerlukan vakum atau pelapisan konduktif? Jawaban: karena bekerja dengan gaya mekanik permukaan langsung, bukan berkas elektron bermuatan.</p>
<h4>Batas Cakupan</h4><p>Fondasi fisika <code>SPM</code> (Scanning Probe Microscopy).</p>
<h4>Keterkaitan</h4><p>Menjawab keterbatasan <code>Z</code> kualitatif SEM di Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <em>cantilever</em> pegas kaku <code>40 N/m</code> mode kontak pada film polimer lunak hingga sampel terbajak.</p>
</details>
<details>
<summary><h3>B. Tiga Mode Operasi: <em>Contact</em>, <em>Non-Contact</em>, dan <em>Tapping Mode</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 14 (Pengantar Atomic Force Microscopy (AFM)): Terkait erat dengan pengukuran kekasaran <code>Ra/Rq</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih mode pindaian yang menyeimbangkan ketajaman data, umur jarum, dan keamanan sampel.</p>
<h4>Poin bahasan</h4><p>Pada <strong><code>Contact Mode</code></strong>, jarum menyeret langsung di permukaan (cepat tetapi gaya geser lateral mudah merusak polimer/sel). <strong><code>Tapping Mode</code> (Intermittent Contact)</strong> menggetarkan <em>cantilever</em> dekat frekuensi resonansinya sehingga hanya <strong>menyentuh ringan permukaan sesaat</strong> per siklus. <strong><code>Non-Contact Mode</code></strong> melayang sedikit di atas permukaan untuk mencegah kontak total.</p>
<h4>Definisi &amp; notasi</h4><p>Rentang gaya dominan: <em>repulsif</em> (Contact), <em>bolak-balik tarik–tolak</em> (Tapping), <em>atraktif van der Waals</em> (Non-Contact) (Eaton &amp; West, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jadikan <strong><code>Tapping Mode</code></strong> pilihan bawaan utama untuk hampir semua sampel. 2. Gunakan <em>Contact</em> hanya untuk sampel keras rata (mis. kaca/Si) atau pengukuran gesekan (<em>LFM</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada film tipis <em>photoresist</em> atau graphene di atas <code>SiO₂</code>, <em>Contact Mode</em> sering menggulung film, sedangkan <strong><code>Tapping Mode</code></strong> merekam topografi <code>3D</code> utuh bebas goresan! Latihan: keuntungan lain <em>Tapping Mode</em> pada sampel berfasa ganda (keras vs lunak)? Jawaban: sinyal <strong><code>Phase Imaging</code></strong> langsung membedakan kekerasan/viskoelastisitas lokal!</p>
<h4>Batas Cakupan</h4><p>SOP pemilihan mode harian di alat AFM.</p>
<h4>Keterkaitan</h4><p>Terkait erat dengan pengukuran kekasaran <code>Ra/Rq</code>.</p>
<h4>Kesalahan umum</h4><p>Menjalankan <em>Contact Mode</em> pada serat nano lepas sehingga seluruh serat tersapu keluar bidang pindai.</p>
</details>
<details>
<summary><h3>C. Mengukur Kekasaran Permukaan Kuantitatif (<code>Ra</code>, <code>Rq</code>, <code>Rmax</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 14 (Pengantar Atomic Force Microscopy (AFM)): Menjadi tolok ukur kuantitatif dibandingkan citra <code>SE</code> (Bab 4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung parameter kekasaran <code>3D</code> terkalibrasi dari matriks tinggi <code>Z(x, y)</code> asli AFM.</p>
<h4>Poin bahasan</h4><p>Keunggulan mutlak AFM adalah tiap piksel menyimpan nilai <strong>tinggi eksak <code>Z</code> (satuan <code>nm</code>)</strong>. Dari sana perangkat lunak langsung menghitung <strong><code>Ra</code> (rata-rata deviasi mutlak)</strong>, <strong><code>Rq</code> (<code>RMS</code>, akar kuadrat rata-rata kuadrat)</strong>, dan <strong><code>Rmax</code> (<code>peak-to-valley</code>)</strong> pada area terdefinisi.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus: <code>Ra = (1/N) Σ |z_i - z̄|</code>; <code>Rq = √[(1/N) Σ (z_i - z̄)²]</code> (Eaton &amp; West, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selalu lakukan <strong><code>plane fit / flattening</code></strong> orde-1 untuk menghilangkan kemiringan alas sampel! 2. Catat ukuran area pindai (<code>scan size</code>, mis. <code>5 × 5 μm</code>) bersama nilai <code>Ra/Rq</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah wafer silikon poles memiliki <strong><code>Rq = 0,25 nm</code></strong> pada area <code>2 × 2 μm</code>, sedangkan lapisan tipis <code>TiN</code> hasil <em>sputtering</em> memiliki <strong><code>Rq = 4,8 nm</code></strong>. Nilai <code>Rq</code> selalu <strong><code>≥ Ra</code></strong>! Latihan: mengapa melaporkan <code>&#x27;Ra = 5 nm&#x27;</code> tanpa mencantumkan ukuran <em>scan</em> tidak lengkap? Jawaban: kekasaran permukaan bersifat skala-dependen (area lebih luas cenderung memberi <code>Ra</code> lebih besar).</p>
<h4>Batas Cakupan</h4><p>Aplikasi metrologi paling umum AFM di industri.</p>
<h4>Keterkaitan</h4><p>Menjadi tolok ukur kuantitatif dibandingkan citra <code>SE</code> (Bab 4).</p>
<h4>Kesalahan umum</h4><p>Lupa melakukan <em>plane leveling</em> sebelum menghitung <code>Ra</code> sehingga nilai kekasaran membengkak palsu.</p>
</details>
<details>
<summary><h3>D. Artefak Konvolusi Jarum (<em>Tip Convolution</em>) dan <em>Parachute Effect</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 14 (Pengantar Atomic Force Microscopy (AFM)): Melengkapi pembahasan artefak Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pelebaran palsu partikel nano akibat bentuk ujung jarum tidak berupa titik nol.</p>
<h4>Poin bahasan</h4><p>Jarum AFM memiliki <strong>radius kelengkungan ujung <code>R_tip</code> (<code>~5–20 nm</code>)</strong> dan bentuk piramida. Saat meraba partikel bulat nano atau dinding parit curam, sisi jarum menyentuh objek lebih dulu sebelum ujungnya. Akibatnya, <strong>tinggi <code>Z</code> tetap akurat, namun lebar lateral (<code>X–Y</code>) tampak melebar semu (tip broadening)</strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Perkiraan lebar terukur partikel bulat jari-jari <code>r</code>: <code>W ≈ 4 · √(R_tip · r)</code> (bila <code>r ≤ R_tip</code>) (Eaton &amp; West, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. <strong>Gunakan tinggi <code>Z</code> (bukan lebar <code>X–Y</code>)</strong> untuk mengukur diameter nanopartikel bulat di atas substrat datar! 2. Ganti <em>tip</em> bila pola objek mulai berulang membentuk bayangan segitiga identik (<em>tip artifact</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <em>tip</em> tumpul ber-radius <strong><code>R_tip = 20 nm</code></strong> memindai nanopartikel bulat <strong><code>r = 5 nm</code></strong> (<code>D = 10 nm</code>), tinggi terukurnya tetap <strong><code>~10 nm</code></strong>, tetapi lebar lateral semu terbaca <strong><code>W ≈ 4 × √(20 × 5) = 40 nm</code></strong> (<code>4×</code> lebih lebar!)! Latihan: bagaimana mengenali bahwa <em>tip</em> AFM sudah patah/tercemar saat memindai? Jawaban: muncul banyak bentuk segitiga/kotak identik berulang di seluruh gambar (<em>tip imaging</em>).</p>
<h4>Batas Cakupan</h4><p>Pencegahan salah tafsir dimensi lateral pada skala nano.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan artefak Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengukur diameter horizontal nanopartikel dari foto AFM lalu mengabaikan pelebaran jarum.</p>
</details>
<details>
<summary><h3>E. Batas Jangkauan <code>Z</code> dan Pengukuran Lapisan Fungsional (<em>KPFM</em>, <em>MFM</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 14 (Pengantar Atomic Force Microscopy (AFM)): Menutup rangkaian empat instrumen utama sebelum sintesis Bab 15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui kapan AFM gagal karena permukaan terlalu kasar serta pengenalan mode gaya listrik/magnet.</p>
<h4>Poin bahasan</h4><p>Piezo pemindai <code>Z</code> AFM umumnya terbatas hingga <strong><code>~5–15 μm</code></strong>. Karena itu, AFM <strong>tidak cocok untuk permukaan patah logam yang kasar</strong> (<code>&gt; 100 μm</code>!). Namun pada permukaan datar, AFM dapat diperluas ke <strong><code>KPFM</code></strong> (potensial permukaan listrik) dan <strong><code>MFM</code></strong> (domain magnetik).</p>
<h4>Definisi &amp; notasi</h4><p>Batas praktis kekasaran AFM: <code>ΔZ &lt; ~2–5 μm</code> dan bebas lereng menggantung (<em>undercut</em>) (Eaton &amp; West, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa kekasaran awal di mikroskop optik sebelum mendekatkan <em>tip</em> AFM. 2. Pindah ke SEM atau <em>profilometer optik</em> bila <code>ΔZ &gt; 10 μm</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengamati domain magnetik pada <em>hard disk</em> atau lapisan <code>CoFe</code>, mode <strong><code>MFM</code></strong> dengan jarum berlapis kobalt memetakan kutub utara–selatan sekaligus topografinya. Latihan: mengapa AFM tidak bisa membaca rongga berbibir menggantung (<em>undercut</em>)? Jawaban: jarum vertikal tidak mampu masuk menyamping di bawah atap rongga.</p>
<h4>Batas Cakupan</h4><p>Penjelasan batas jangkauan mekanis AFM.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian empat instrumen utama sebelum sintesis Bab 15.</p>
<h4>Kesalahan umum</h4><p>Mencoba memindai permukaan patah baja <em>cup-and-cone</em> di AFM hingga <em>cantilever</em> langsung patah.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alur pengambilan keputusan praktis untuk memilih alat paling tepat, cepat, dan hemat biaya.</p>
<details>
<summary><h3>A. Matriks Keputusan Cepat: Topografi vs Kimia vs Struktur vs Tinggi <code>Z</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 15 (Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis): Menghubungkan Bab 1–14 menjadi satu peta kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kombinasi instrumen terpendek berdasarkan pertanyaan inti sampel.</p>
<h4>Poin bahasan</h4><p>Penghematan biaya laboratorium terbesar lahir dari ketepatan urutan uji. Jangan pernah langsung ke TEM sebelum SEM/EDS menjawab apa yang dapat dijawab lebih murah.</p>
<h4>Definisi &amp; notasi</h4><p>Panduan ringkas: <em>Topografi 3D luas</em> → <strong><code>SEM-SE</code></strong>; <em>Kontras fasa</em> → <strong><code>SEM-BSE</code></strong>; <em>Unsur &gt; 0,5%</em> → <strong><code>EDS</code></strong>; <em>Overlap/jejak</em> → <strong><code>WDS</code></strong>; <em>Orientasi butir</em> → <strong><code>EBSD</code></strong>; <em>Struktur atom/dislokasi</em> → <strong><code>TEM</code></strong>; <em>Kekasaran <code>nm</code> datar</em> → <strong><code>AFM</code></strong> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis 1 kalimat pertanyaan teknis. 2. Tentukan ukuran fitur (<code>μm</code> vs <code>nm</code>) dan sifat sampel (datar vs kasar, konduktif vs isolator). 3. Pilih urutan termurah ke termahal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk memeriksa <strong>tebal lapisan cat <code>15 μm</code> di atas baja</strong>, cukup <em>cross-section</em> optik/SEM-BSE + <code>EDS line scan</code>. Untuk memeriksa <strong>lapisan oksida pasif <code>5 nm</code> pada <code>SS 316L</code></strong>, barulah <code>FIB</code> + <code>STEM–EDS</code> dibenarkan. Latihan: alat terbaik mengukur beda orientasi <code>100</code> butir baja? Jawaban: <strong><code>EBSD</code></strong> (atau <code>ECC</code> cepat untuk kualitatif).</p>
<h4>Batas Cakupan</h4><p>Alur keputusan lintas seluruh Buku 51.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1–14 menjadi satu peta kerja.</p>
<h4>Kesalahan umum</h4><p>Memesan paket uji <em>SEM + TEM + AFM</em> sekaligus tanpa pertanyaan spesifik.</p>
</details>
<details>
<summary><h3>B. Alur Uji Berjenjang (<em>Triage Workflow</em>) dari Makro ke Nano</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 15 (Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis): Beririsan positif dengan alur dokumentasi Buku 52.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konteks makro agar sampel nano tidak lepas dari akar masalah nyata.</p>
<h4>Poin bahasan</h4><p>Selalu mulai dari <strong>mata &amp; stereomikroskop</strong> (<code>1×–50×</code>), turun ke <strong>mikroskop optik</strong> (<code>50×–1.000×</code>, Buku 50), lanjut <strong>SEM/EDS</strong> (<code>100×–50.000×</code>), dan hanya bila masih ada teka-teki nano baru masuk ke <strong>TEM</strong> atau <strong>AFM</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip piramida investigasi: <em>luas bidang turun, informasi detail naik, biaya naik</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dokumentasikan koordinat lokasi di tiap tingkat perbesaran agar mudah dicocokkan ulang. 2. Berhenti segera begitu pertanyaan teknis terjawab tuntas!</p>
<h4>Contoh &amp; latihan</h4><p>Pada investigasi kegagalan sel surya atau bilah turbin, pendekatan berjenjang ini memotong biaya uji laboratorium hingga <code>60%</code> sekaligus mempercepat waktu pelaporan. Latihan: risiko terbesar jika langsung melompat ke <code>50.000×</code> tanpa memotret <code>500×</code>? Jawaban: kehilangan konteks distribusi cacat (lokal tunggal vs merata).</p>
<h4>Batas Cakupan</h4><p>Disiplin metodologi riset dan investigasi industri.</p>
<h4>Keterkaitan</h4><p>Beririsan positif dengan alur dokumentasi Buku 52.</p>
<h4>Kesalahan umum</h4><p>Tidak mengambil foto <em>low magnification overview</em> sebelum melakukan zoom ekstrem.</p>
</details>
<details>
<summary><h3>C. Pemilihan Mode untuk Sampel Polimer, Keramik, dan Biologis</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 15 (Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis): Mendukung aplikasi Bab 17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan strategi tegangan rendah, <em>VP-SEM</em>, atau <em>AFM</em> agar sampel lunak tidak rusak.</p>
<h4>Poin bahasan</h4><p>Sampel non-konduktif peka panas dan mudah <em>charging</em>. Opsi terbaik berurutan: <strong>(1) <code>AFM</code> Tapping</strong> (bila datar &amp; butuh tinggi <code>Z</code>), <strong>(2) <code>FE-SEM</code> tegangan rendah (<code>0,5–2 kV</code>)</strong>, <strong>(3) <code>VP-SEM / Low Vacuum</code></strong>, atau <strong>(4) sputter coat karbon/Pt tipis</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Pilihan pelapis: <code>Carbon</code> bila butuh <code>EDS</code>; <code>Pt/Ir</code> bila fokus <code>SE</code> resolusi tinggi (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek sensitivitas sampel terhadap vakum (uap air/minyak). 2. Uji apakah sampel datar (bisa <code>AFM</code>) atau kasar (wajib <code>SEM</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membran filtrasi polimer berpori <code>80 nm</code>, <strong><code>FE-SEM</code> <code>1,5 kV</code> + <code>In-Lens</code></strong> dengan lapis tipis <code>Pt</code> <code>3 nm</code> menampilkan pori tajam tanpa melelehkan serat! Latihan: mengapa <code>Au</code> tebal <code>20 nm</code> buruk untuk memotret pori <code>10 nm</code>? Jawaban: ukuran butir lapisan <code>Au</code> sendiri menutupi pori asli!</p>
<h4>Batas Cakupan</h4><p>Panduan praktis lintas material non-logam.</p>
<h4>Keterkaitan</h4><p>Mendukung aplikasi Bab 17.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>20 kV</code> langsung pada membran polimer hingga berlubang terbakar.</p>
</details>
<details>
<summary><h3>D. Menentukan Anggaran Waktu dan Estimasi Biaya Preparasi</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 15 (Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis): Pelengkap praktis untuk insinyur R&amp;D maupun QC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan waktu siklus preparasi dan analisis tiap instrumen untuk perencanaan proyek.</p>
<h4>Poin bahasan</h4><p>Waktunya sering bukan habis di dalam mikroskop, melainkan di meja <strong>preparasi</strong>. <code>SEM</code> kering logam siap dalam <code>&lt; 15 menit</code>; <code>EDS mapping</code> butuh <code>10–30 menit</code>; <code>AFM</code> butuh <code>30–60 menit</code>; <strong><code>TEM + FIB</code></strong> bisa memakan <strong><code>4–8 jam</code> hanya untuk satu irisan</strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Rasio waktu preparasi:analisis tipikal — <code>SEM</code> (<code>1:2</code>), <code>EBSD</code> (<code>2:1</code>), <code>TEM</code> (<code>4:1</code>) (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rencanakan jadwal preparasi jauh sebelum jadwal mesin. 2. Kelompokkan sampel serupa agar penggantian kondisi (<code>kV</code>, <em>holder</em>) minimal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika jadwal uji 10 sampel logam harus selesai dalam satu hari kerja, <strong>SEM/BSE + EDS titik</strong> amat realistis; <strong><code>10</code> irisan <code>FIB-TEM</code></strong> butuh minimal <strong>1–2 minggu</strong>! Latihan: mengapa preparasi <code>EBSD</code> butuh waktu lebih lama dari <code>SEM</code> biasa? Jawaban: harus melewati <em>final polishing</em> koloidal silika bebas regangan plastis.</p>
<h4>Batas Cakupan</h4><p>Realitas manajemen proyek pengujian material.</p>
<h4>Keterkaitan</h4><p>Pelengkap praktis untuk insinyur R&amp;D maupun QC.</p>
<h4>Kesalahan umum</h4><p>Menjanjikan hasil <code>TEM-FIB</code> <code>10</code> sampel selesai dalam satu sore.</p>
</details>
<details>
<summary><h3>E. Menggabungkan Data dengan Buku 50, 52, dan 55 (Triangulasi)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 15 (Strategi Pemilihan Instrumen Berdasarkan Pertanyaan Analisis): Sinergi antar-buku seri Pengujian Material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan kesimpulan material selalu didukung minimal dua bukti fisik yang saling menguatkan.</p>
<h4>Poin bahasan</h4><p>Data lokal dari <strong>SEM/EDS/TEM</strong> perlu divalidasi oleh metode skala ruah atau mekanis (mis. <strong>XRD/ICP</strong> di Buku 55, <strong>metalografi optik</strong> di Buku 50, dan <strong>fraktografi</strong> di Buku 52). Triangulasi menghapus risiko salah baca akibat artefak instrumen tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Contoh triangulasi: <em>Kontras <code>BSE</code></em> + <em>Puncak <code>EDS</code></em> + <em>Difraksi <code>XRD/SAED</code></em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek konsistensi kimia <code>EDS</code> area luas terhadap sertifikat <code>ICP</code> pabrik. 2. Cek apakah fasa yang terlihat di <code>TEM</code> memang dominan menurut <code>XRD</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika <code>EDS</code> menemukan <code>Ti</code> dan <code>N</code> di permukaan pahat, <code>cross-section</code> <strong><code>SEM-BSE</code></strong> memverifikasi tebalnya (<code>3 μm</code>), dan <strong><code>XRD</code></strong> mengonfirmasi struktur kristalnya benar <strong><code>TiN</code> kubik</strong>. Latihan: apa kelemahan mengandalkan <code>EDS</code> tunggal untuk memastikan senyawa adalah <code>TiN</code>? Jawaban: <code>EDS</code> hanya melihat keberadaan unsur <code>Ti</code> dan <code>N</code>, bukan ikatan/struktur kristalnya!</p>
<h4>Batas Cakupan</h4><p>Menutup kerangka kerja pemilihan instrumen.</p>
<h4>Keterkaitan</h4><p>Sinergi antar-buku seri Pengujian Material.</p>
<h4>Kesalahan umum</h4><p>Mengumumkan ditemukannya senyawa baru hanya dari perbandingan puncak <code>EDS</code> tanpa uji difraksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Katalog Artefak dan Kesalahan Interpretasi Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini adalah panduan &#x27;detektif kesalahan&#x27; untuk mencegah tipuan visual dari <em>charging</em>, kontaminasi, puncak hantu <code>EDS</code>, hingga jarum <code>AFM</code>.</p>
<details>
<summary><h3>A. Artefak <em>Charging</em> dan Distorsi Citra di SEM</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 16 (Katalog Artefak dan Kesalahan Interpretasi Klasik): Menghubungkan kembali dengan <em>crossover</em> <code>E₂</code> Bab 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali pola garis putih, lompatan gambar, dan pergeseran koordinat akibat muatan statis.</p>
<h4>Poin bahasan</h4><p>Sampel isolator yang menumpuk elektron memantulkan berkas primer secara liar. Ciri visualnya: <strong>garis terang mendatar (streaking)</strong>, <strong>kilau putih menyilaukan</strong>, <strong>citra bergeser tiba-tiba</strong>, atau <strong>pola gelap-terang bergelombang</strong> yang berubah tiap kali <em>scan speed</em> diubah.</p>
<h4>Definisi &amp; notasi</h4><p>Uji cepat: ubah kecepatan <em>scan</em> atau putar posisi <code>90°</code> — bila pola cacat ikut berubah/berpindah, itu <strong>artefak muatan</strong>, bukan struktur nyata! (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Turunkan <code>E₀</code> mendekati <code>E₂</code> (<code>0,8–2 kV</code>). 2. Gunakan <strong><code>frame averaging</code></strong> cepat. 3. Aktifkan <em>Low Vacuum</em> atau tambahkan jembatan pasta <code>Ag</code> / lapis karbon.</p>
<h4>Contoh &amp; latihan</h4><p>Pada serbuk keramik <code>SiC</code>, <em>charging</em> sering membuat partikel terlihat bergetar dan meninggalkan ekor putih ke kanan. Menurunkan ke <strong><code>1,5 kV</code></strong> + mode <code>VP 40 Pa</code> langsung membekukan citra tajam! Latihan: mengapa <code>EDS</code> pada sampel <em>charging</em> sering memiliki <em>cutoff</em> energi lebih rendah dari <code>E₀</code>? Jawaban: potensial negatif permukaan mengerem elektron datang (mis. setel <code>20 kV</code> namun efektif tiba hanya <code>14 kV</code>!).</p>
<h4>Batas Cakupan</h4><p>Diagnosa cepat masalah paling sering di SEM.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kembali dengan <em>crossover</em> <code>E₂</code> Bab 3.</p>
<h4>Kesalahan umum</h4><p>Melaporkan garis putih miring akibat <em>charging</em> sebagai retak atau serat nano baru.</p>
</details>
<details>
<summary><h3>B. Kontaminasi Karbon (<em>Dark Box</em>) dan Debu <em>Stub</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 16 (Katalog Artefak dan Kesalahan Interpretasi Klasik): Terkait langsung dengan preparasi Bab 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kotak hitam bekas sapuan berkas elektron dari noda material sejati.</p>
<h4>Poin bahasan</h4><p>Saat <em>zoom</em> diperkecil dari <code>20.000×</code> ke <code>2.000×</code>, sering terlihat <strong>kotak persegi hitam tajam</strong> di tengah layar. Itu adalah <strong>polimerisasi karbon</strong> dari uap hidrokarbon vakum atau minyak jari yang terpanggang oleh berkas elektron!</p>
<h4>Definisi &amp; notasi</h4><p>Tanda pasti: selalu berbentuk persegi sempurna sejajar layar dan tepat di area bekas <em>zoom</em> lama (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan sampel ultrasonik sebelum masuk <em>chamber</em>. 2. Gunakan sarung tangan nitril. 3. Pindah ke area segar (<em>fresh area</em>) sebelum memotret <code>overview</code> dan hindari <em>zoom in</em> berlama-lama di titik yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mengukur kadar <strong><code>C</code></strong> di <code>EDS</code> tepat di tengah kotak hitam bekas fokus <code>10 menit</code>, kadar karbon dapat melonjak <strong><code>+15–30 wt%</code> palsu</strong>! Latihan: bagaimana urutan memotret yang benar agar <em>dark box</em> tidak mengganggu foto perbesaran rendah? Jawaban: potret <strong>perbesaran rendah dulu</strong>, baru <em>zoom</em> ke perbesaran tinggi!</p>
<h4>Batas Cakupan</h4><p>Pencegahan artefak kebersihan ruang vakum.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan preparasi Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganggap kotak hitam kontaminasi adalah fasa karbida berbentuk persegi sempurna.</p>
</details>
<details>
<summary><h3>C. Artefak Spektrum EDS: <em>Sum Peak</em>, <em>Escape Peak</em>, dan Puncak <em>Ghost</em></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 16 (Katalog Artefak dan Kesalahan Interpretasi Klasik): Melengkapi pembahasan Bab 7 dan Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring puncak palsu perangkat lunak agar tidak melaporkan unsur khayalan.</p>
<h4>Poin bahasan</h4><p>Tiga sumber unsur khayalan di <code>EDS</code>: <strong>(1) <code>Sum peak</code></strong> di <code>E₁ + E₂</code> (saat <em>dead time</em> tinggi), <strong>(2) <code>Escape peak</code></strong> di <code>E - 1,74 keV</code> (di detektor <code>Si</code>), dan <strong>(3) Puncak sistem</strong> (<code>Al/C</code> dari <em>stub</em> atau <code>Cu/Au</code> dari pelapis/panggung).</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi cepat: cek <code>dead time &lt; 40%</code>, hitung <code>2×E_utama</code> dan <code>E_utama - 1,74 keV</code> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jika ada puncak lemah asing di spektrum <code>Al</code> murni (<code>1,49 keV</code>), cek <code>2 × 1,49 = 2,98 keV</code> (<strong><code>sum peak</code></strong>, hampir berhimpit <code>Ag Lα</code>!). 2. Turunkan arus <em>probe</em> — puncak asli tetap konstan rasio, sedangkan <strong><code>sum peak</code> menyusut drastis!</strong></p>
<h4>Contoh &amp; latihan</h4><p>Puncak <code>Al</code> palsu pada sampel kecil baja sering berasal dari <strong><code>stub</code> aluminium</strong> di bawah sampel akibat elektron <em>stray</em> atau tembus tepi. Letakkan sampel di atas <em>carbon tape</em> tebal atau <em>plate</em> karbon! Latihan: apa uji paling cepat untuk membuktikan sebuah puncak lemah adalah <code>sum peak</code>? Jawaban: <strong>turunkan arus berkas hingga <code>dead time</code> turun separuh</strong> — jika rasio tinggi puncak anjlok, pasti <code>sum peak</code>!</p>
<h4>Batas Cakupan</h4><p>Prosedur audit mandiri spektrum <code>EDS</code>.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan Bab 7 dan Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menyalin semua label <em>Auto-ID</em> termasuk <code>Ag</code>, <code>Ti</code>, atau <code>Os</code> palsu dari <em>sum/escape peak</em>.</p>
</details>
<details>
<summary><h3>D. Artefak <code>FIB/TEM</code>: Implantasi <code>Ga</code>, <em>Curtaining</em>, dan Lapisan Amorf</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 16 (Katalog Artefak dan Kesalahan Interpretasi Klasik): Terkait langsung dengan Bab 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali jejak proses pengikisan ion <code>Ga⁺</code> agar tidak dianggap bagian dari material asli.</p>
<h4>Poin bahasan</h4><p>Saat mengiris dengan <strong><code>FIB</code></strong>, ion <strong><code>Ga⁺</code></strong> sebagian tertanam di permukaan irisan sehingga memunculkan puncak <strong><code>Ga</code> palsu (<code>~1–5%</code>)</strong> di <code>STEM–EDS</code>! Jika permukaan atas kasar atau berpori, perbedaan laju kikis menghasilkan garis vertikal mirip tirai (<strong><code>curtaining</code></strong>).</p>
<h4>Definisi &amp; notasi</h4><p>Pencegahan utama: <em>protective Pt cap</em> tebal + <em>final low-kV clean (<code>2 kV</code>)</em> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Abaikan/catat <code>Ga</code> sebagai artefak bila sampel dipreparasi <code>FIB</code> dan tidak mengandung galium. 2. Gunakan <em>rocking polish</em> atau <em>gentle milling</em> untuk menekan <em>curtaining</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Garis-garis belang vertikal berjarak teratur di irisan <code>FIB</code> menembus batas lapisan merupakan ciri klasik <em>curtaining</em>, bukan struktur kolom kristal. Latihan: mengapa <em>grid TEM</em> <code>Cu</code> memunculkan puncak <code>Cu</code> besar pada <code>STEM–EDS</code>? Jawaban: hamburan sinar-X/elektron menyamping mengenai batang penyangga <em>grid</em> <code>Cu</code>!</p>
<h4>Batas Cakupan</h4><p>Kesadaran artefak preparasi pada resolusi nano.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 12.</p>
<h4>Kesalahan umum</h4><p>Melaporkan adanya kontaminasi logam <code>Ga</code> dari pabrik pada sampel baja padahal berasal dari <code>FIB</code>.</p>
</details>
<details>
<summary><h3>E. Daftar Cek Anti-Salah Tafsir Sebelum Mengirim Laporan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 16 (Katalog Artefak dan Kesalahan Interpretasi Klasik): Menutup rangkaian diagnosa Bab 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan 5 pertanyaan saringan terakhir pada setiap gambar dan spektrum sebelum dipublikasikan.</p>
<h4>Poin bahasan</h4><p>Sebelum laporan ditandatangani, periksa lima hal: <strong>(1) Apakah ada scale bar &amp; metadata lengkap?</strong> <strong>(2) Apakah sudah cek <code>SE</code> vs <code>BSE</code> pada posisi sama?</strong> <strong>(3) Apakah <code>EDS</code> bebas overlap &amp; sum peak?</strong> <strong>(4) Apakah artefak charging/dark box tersingkir?</strong> <strong>(5) Apakah area sampel cukup mewakili?</strong></p>
<h4>Definisi &amp; notasi</h4><p>Prinsip kendali mutu: <em>bukti tak terlihat dua kali pada metode berbeda wajib dicurigai sebagai artefak</em> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Putar sudut pandang atau geser ke area sebelah untuk memverifikasi fitur aneh. 2. Simpan berkas asli mentah (<code>TIFF</code> + <em>hypermap</em>) sebagai bukti audit.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak <code>&gt; 80%</code> revisi laporan karakterisasi industri berasal dari pelaporan <code>scale bar</code> hilang, <code>Auto-ID</code> salah <em>overlap</em> (<code>Mo/S</code>), atau angka <code>wt%</code> terlalu banyak desimal dari sampel kasar. Latihan: tindakan terbaik jika melihat satu fitur aneh tak masuk akal di <code>SE</code>? Jawaban: cek <strong><code>BSE</code></strong>, cek <strong><code>EDS</code></strong>, dan cek apakah fitur bergerak saat mengubah <em>scan speed</em>!</p>
<h4>Batas Cakupan</h4><p>Benteng terakhir integritas data laboratorium.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian diagnosa Bab 16.</p>
<h4>Kesalahan umum</h4><p>Langsung menyusun teori baru dari satu bintik aneh tanpa pernah mengecek ulang di area tetangga.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh teknik SEM, EDS, TEM, dan AFM dalam studi kasus teknik dunia nyata.</p>
<details>
<summary><h3>A. Identifikasi Inklusi Non-Logam dalam Baja (<code>MnS</code>, <code>Al₂O₃</code>, <code>TiN</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 17 (Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah): Relevan erat dengan analisis kegagalan Buku 52 dan Buku 56.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan alur <em>cross-check</em> <code>BSE + EDS</code> untuk mengelompokkan inklusi perusak umur kelelahan baja.</p>
<h4>Poin bahasan</h4><p>Inklusi menentukan ketangguhan dan umur lelah baja. Di citra <strong><code>BSE</code></strong> pada sampel poles datar, <strong><code>Al₂O₃</code></strong> tampak hitam gelap dan bersudut tajam (keras/getas), <strong><code>MnS</code></strong> tampak abu-abu gelap memanjang (<em>stringer</em> mengikuti arah rol), dan <strong><code>TiN</code></strong> tampak kubus/persegi cokelat-keemasan di optik (abu-abu gelap di <code>BSE</code> + puncak tajam <code>Ti/N</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi kombinasi: <code>BSE</code> (kontras <code>Z</code> &amp; bentuk) + <code>EDS</code> (puncak <strong><code>Al/O</code></strong>, <strong><code>Mn/S</code></strong>, <strong><code>Ti/N</code></strong>) (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <em>low-mag</em> <code>BSE</code> untuk mencari inklusi gelap secara cepat. 2. Cek <code>SE</code> agar tidak tertukar dengan lubang pori. 3. Ambil <code>EDS Point ID</code> di inti inklusi (<code>10–15 kV</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Di baja poros engkol, inklusi <strong><code>Al₂O₃</code> berukuran <code>15 μm</code></strong> di dekat permukaan memiliki risiko inisiasi retak jauh lebih tinggi dibanding <strong><code>MnS</code></strong> lunak. Konfirmasi <strong><code>EDS</code></strong>: puncak <code>Al (1,49 keV)</code> dan <code>O (0,52 keV)</code> tanpa puncak <code>Fe</code> dominan! Latihan: mengapa <code>EDS</code> inklusi <code>MnS</code> di atas baja tetap sering menampilkan puncak <code>Fe</code>? Jawaban: ukuran inklusi sempit sehingga volume interaksi merembes ke matriks baja di sekitarnya.</p>
<h4>Batas Cakupan</h4><p>Aplikasi langsung Bab 5, 8, dan 9.</p>
<h4>Keterkaitan</h4><p>Relevan erat dengan analisis kegagalan Buku 52 dan Buku 56.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan semua garis hitam memanjang pada penampang baja adalah retak tanpa cek <code>EDS Mn/S</code>.</p>
</details>
<details>
<summary><h3>B. Pengukuran Ketebalan dan Komposisi Lapisan Tipis &amp; Pelapisan</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 17 (Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah): Memakai aturan <em>line scan</em> Bab 8 dan <em>drift correction</em> Bab 9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur tebal lapisan <code>Cr</code>, <code>Zn</code>, <code>TiN</code>, atau <em>coating</em> termal lewat penampang melintang dan <em>line scan</em>.</p>
<h4>Poin bahasan</h4><p>Untuk lapisan <strong><code>&gt; 1 μm</code></strong>, potong sampel tegak lurus (<em>cross-section</em>), poles datar, lalu ukur langsung di <strong><code>SEM-BSE</code></strong> dengan bantuan <strong><code>EDS line scan</code></strong>. Untuk lapisan nano (<strong><code>&lt; 500 nm</code></strong>), gunakan <strong><code>FIB</code> + <code>STEM–EDS</code></strong> atau simulasi <em>Monte Carlo</em> tegangan rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat potong: tegak lurus <code>90°</code> terhadap permukaan (jika miring <code>θ</code>, tebal terukur membesar <code>t_app = t_asli / cos θ</code>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan pemasangan <em>mounting resin</em> berpenopang tepi (<em>edge retention</em>) agar lapisan tipis tidak terbulatkan saat dipoles. 2. Ukur minimal di <code>5</code> titik terpisah untuk nilai rata-rata ± simpangan baku.</p>
<h4>Contoh &amp; latihan</h4><p>Jika lapisan pelindung <code>Ni</code> sebenarnya <code>10 μm</code> tetapi sampel terpotong miring <code>30°</code>, pembacaan di SEM membengkak menjadi <strong><code>10 / cos 30° = 11,5 μm</code></strong> (<code>+15%</code> galat!). Latihan: detektor mana yang paling tegas menampakkan batas lapisan <code>Ni</code> di atas baja <code>Fe</code>? Jawaban: <strong><code>BSE</code> mode <code>COMPO</code></strong> (beda nomor atom <code>Z=28</code> vs <code>Z=26</code>).</p>
<h4>Batas Cakupan</h4><p>Penerapan praktis metrologi industri pelapisan.</p>
<h4>Keterkaitan</h4><p>Memakai aturan <em>line scan</em> Bab 8 dan <em>drift correction</em> Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengukur ketebalan lapisan tipis dari foto tampak atas (<em>top-down</em>) menggunakan <code>EDS</code> <code>20 kV</code>.</p>
</details>
<details>
<summary><h3>C. Pengamatan Topografi Permukaan Patah sebagai Input Buku 52</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 17 (Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah): Menjaga batas peran Buku 51 (instrumen) vs Buku 52 (fraktografi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyiapkan citra <code>SE</code> dan <code>EDS</code> permukaan patah berkualitas tinggi tanpa melanggar batas interpretasi fraktografi.</p>
<h4>Poin bahasan</h4><p>Tugas analis <strong>SEM</strong> pada sampel patah adalah menangkap <strong>morfologi topografi sejernih mungkin</strong> (mulai <em>overview</em> <code>10–20×</code> hingga resolusi tinggi <code>1.000–20.000×</code> di zona inisiasi) sekaligus memetakan <strong>kontaminasi/produk korosi (<code>Cl, S, O, Na</code>)</strong> memakai <strong><code>EDS</code></strong>. Penafsiran lanjut mekanisme patah (<em>cleavage</em>, striasi lelah, <em>SCC</em>) dibahas tuntas di <strong>Buku 52</strong>!</p>
<h4>Definisi &amp; notasi</h4><p>Pengaturan standar permukaan patah logam: <strong><code>SE (ETD)</code></strong>, <code>E₀ = 15–20 kV</code>, <code>WD = 10–15 mm</code> (untuk <em>DOF</em> besar!) (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan secara ringan (hindari asam!). 2. Potret <em>panorama low-mag</em> dulu untuk memetakan area patah. 3. Miringkan <em>stage</em> bila memeriksa lubang curam dengan <code>EDS</code> (cegah <em>shadowing</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Pada baut patah yang diduga korosi tegangan, <strong><code>EDS</code></strong> pada area gelap di dekat inisiasi mengungkap endapan <strong><code>Cl</code> dan <code>O</code></strong> — bukti kimia kuat bagi analis fraktografi Buku 52! Latihan: mengapa <code>WD</code> agak panjang (<code>12–15 mm</code>) sering lebih baik daripada <code>3 mm</code> untuk memotret permukaan patah kasar? Jawaban: menghasilkan <strong>kedalaman fokus (<code>DOF</code>) lebih luas</strong> dan mencegah tabrakan sampel bergerigi ke lensa!</p>
<h4>Batas Cakupan</h4><p>Penghubung operasional langsung menuju Buku 52.</p>
<h4>Keterkaitan</h4><p>Menjaga batas peran Buku 51 (instrumen) vs Buku 52 (fraktografi).</p>
<h4>Kesalahan umum</h4><p>Menyetel <code>WD = 2 mm</code> pada sampel patah baut curam atau mengabaikan <code>shadowing</code> saat <code>EDS</code>.</p>
</details>
<details>
<summary><h3>D. Karakterisasi Katalis dan Nanopartikel (<code>FE-SEM</code> + <code>STEM–HAADF</code> + <code>AFM</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 17 (Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah): Mengintegrasikan Bab 4, 12, dan 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun kombinasi multi-skala untuk mengukur ukuran, dispersi, dan tinggi nanopartikel.</p>
<h4>Poin bahasan</h4><p>Pada nanopartikel <strong><code>&lt; 20 nm</code></strong>, <code>FE-SEM In-Lens</code> memberi gambaran dispersi luas di atas penyangga, <strong><code>STEM–HAADF</code></strong> mengukur ukuran &amp; struktur inti–kulit (<em>core–shell</em>) hingga atomik, dan <strong><code>AFM</code> (Tapping)</strong> memverifikasi tinggi vertikal <code>Z</code> bebas <em>tip broadening</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan pelaporan ukuran: minimal <code>N ≥ 100</code> partikel untuk distribusi rata-rata dan simpangan baku (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan suspensi serbuk terdispersi ultrasonik agar tidak menggumpal sebelum diteteskan ke <em>grid/wafer</em>. 2. Gunakan <strong><code>Z</code>-height</strong> pada <code>AFM</code>, bukan lebar <code>X–Y</code>!</p>
<h4>Contoh &amp; latihan</h4><p>Pada nanopartikel <code>Au</code> di atas <code>TiO₂</code>, <code>HAADF-STEM</code> langsung menyorot titik emas (<code>Z=79</code>) dengan kontras sangat tinggi dibanding substrat <code>TiO₂</code> sehingga distribusi <code>2,4 ± 0,5 nm</code> terukur presisi. Latihan: mengapa <code>FE-SEM</code> standar <code>20 kV</code> sering gagal melihat partikel <code>Pt</code> berukuran <code>2 nm</code>? Jawaban: ukuran berkas dan sinyal <code>SE2</code> menutupi partikel mungil tersebut.</p>
<h4>Batas Cakupan</h4><p>Contoh sintesis lintas instrumen canggih.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4, 12, dan 14.</p>
<h4>Kesalahan umum</h4><p>Melaporkan diameter rata-rata dari hanya <code>3</code> partikel terbesar yang tampak di tengah layar.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan Kegagalan Elektronik dan Sambungan Solder (<code>IMC</code>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 17 (Aplikasi Nyata: Inklusi, Lapisan Tipis, dan Topografi Patah): Menunjukkan kekuatan gabungan <code>BSE</code> + <code>EDS</code> pada komponen miniatur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan <code>BSE</code>, <code>EDS</code>, dan <code>FIB</code> untuk mendeteksi pertumbuhan berlebih lapisan <em>intermetallic</em> (<code>Cu₆Sn₅</code>, <code>Cu₃Sn</code>).</p>
<h4>Poin bahasan</h4><p>Sambungan solder elektronik menua akibat difusi membentuk lapisan <strong><code>IMC</code> (<code>Cu₆Sn₅</code> dan <code>Cu₃Sn</code>)</strong> yang getas di antarmuka tembaga–timah. Di <strong><code>SEM-BSE</code></strong> penampang melintang, lapisan <code>IMC</code> terlihat jelas sebagai pita kerang (<em>scallop</em>) abu-abu menengah di antara <strong><code>Cu</code> gelap</strong> dan <strong><code>Sn</code> terang</strong>. Tebal <code>&gt; 5–8 μm</code> meningkatkan risiko retak kejut.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan kecerahan <code>BSE</code> di sambungan solder: <strong><code>Cu</code> (<code>Z=29</code>, gelap) &lt; <code>Cu₃Sn</code>/<code>Cu₆Sn₅</code> (sedang) &lt; <code>Sn</code> (<code>Z=50</code>, terang)</strong> (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan poles sangat hati-hati (solder <code>Sn</code> lunak mudah menahan pasir abrasif). 2. Cek apakah terdapat rongga <em>Kirkendall voids</em> di batas <code>Cu–Cu₃Sn</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pengujian <em>thermal cycling</em>, <code>SEM-BSE</code> menyingkap deretan <strong>rongga mikro Kirkendall</strong> selebar <code>~200 nm</code> di batas <code>Cu₃Sn</code> yang memicu putusnya koneksi paket <code>BGA</code>. Latihan: mengapa partikel <code>SiC</code> poles sering nyangkut di solder lunak dan menipu sebagai inklusi? Jawaban: periksa di <code>EDS</code> — puncak tajam <strong><code>Si</code></strong> di atas solder hampir selalu berasal dari residu amplas/poles!</p>
<h4>Batas Cakupan</h4><p>Contoh aplikasi industri semikonduktor dan manufaktur elektronik.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kekuatan gabungan <code>BSE</code> + <code>EDS</code> pada komponen miniatur.</p>
<h4>Kesalahan umum</h4><p>Melaporkan kontaminasi <code>Si</code> dari kertas amplas <code>SiC</code> sebagai cacat pabrik solder.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Standar Pelaporan, dan Daftar Periksa Uji</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum standar pelaporan data mikroskopi lanjut agar siap diaudit, dipublikasikan, dan dijadikan dasar keputusan rekayasa.</p>
<details>
<summary><h3>A. Struktur Laporan Karakterisasi Mikroskopi yang Kredibel</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 18 (Sintesis, Standar Pelaporan, dan Daftar Periksa Uji): Meningkatkan mutu handover ke Buku 52 dan Buku 56.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun laporan ringkas namun lengkap yang memuat parameter alat, bukti visual, spektrum, dan kesimpulan terukur.</p>
<h4>Poin bahasan</h4><p>Laporan mikroskopi profesional selalu memuat lima blok: <strong>(1) Tujuan &amp; Identitas Sampel</strong>, <strong>(2) Parameter Alat (<code>kV</code>, <code>WD</code>, detektor, pelapisan, <code>live time</code>, standar <code>ASTM E1508</code>)</strong>, <strong>(3) Citra Berjenjang (overview → detail)</strong>, <strong>(4) Bukti Spektrum/Difraksi Asli</strong>, dan <strong>(5) Kesimpulan Terbatas pada Bukti</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Kelengkapan minimum gambar: <em>scale bar</em>, <em>detektor</em>, <em>tegangan <code>kV</code></em>, <em>WD</em>, dan label panah fitur (ASTM E1508-12a, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lampirkan minimal 1 spektrum penuh (<code>0–20 keV</code>) untuk tiap jenis inklusi/fasa yang dilaporkan. 2. Hindari mencampur fakta observasi dengan opini penyebab akar.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan yang memisahkan kalimat <strong>observasi</strong> (<em>&#x27;ditemukan partikel gelap BSE kaya Al dan O berukuran 12 μm&#x27;</em>) dari <strong>interpretasi</strong> (<em>&#x27;konsisten dengan inklusi oksida Al₂O₃&#x27;</em>) jauh lebih kebal terhadap bantahan teknis! Latihan: mengapa kalimat <code>&#x27;bukti menunjukkan 0% sulfur&#x27;</code> dilarang bila hanya diuji <code>EDS</code>? Jawaban: batas deteksi <code>EDS</code> sekitar <code>0,1–0,5 wt%</code>.</p>
<h4>Batas Cakupan</h4><p>Standar komunikasi hasil laboratorium teknik.</p>
<h4>Keterkaitan</h4><p>Meningkatkan mutu handover ke Buku 52 dan Buku 56.</p>
<h4>Kesalahan umum</h4><p>Menaruh tabel persen berat <code>EDS</code> tanpa gambar posisi titik pengukuran ataupun spektrumnya.</p>
</details>
<details>
<summary><h3>B. Pengelolaan Berkas Data Mentah (<em>TIFF</em>, <em>Hypermap</em>, <em>Curve</em>)</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 18 (Sintesis, Standar Pelaporan, dan Daftar Periksa Uji): Menjamin kesiapan audit ISO/IEC 17025.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin keterlacakan data (<em>traceability</em>) agar dapat diukur ulang bertahun-tahun kemudian.</p>
<h4>Poin bahasan</h4><p>Simpan selalu <strong>data mentah tanpa kompresi merusak</strong>: <strong><code>TIFF</code> 8/16-bit</strong> untuk citra <code>SE/BSE/TEM</code>, <strong>berkas proyek hypermap</strong> untuk <code>EDS/EBSD</code>, dan <strong>data ketinggian <code>Z(x, y)</code> asli</strong> (bukan sekadar <em>screenshot</em> <code>3D</code>) untuk <code>AFM</code>. Gunakan penamaan berkas sistematis: <code>Tanggal_Sampel_Lokasi_Detektor_Mag</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Format arsip dianjurkan: <code>TIFF/OME-TIFF</code> (citra), <code>EMSA/MSA</code> (spektrum), <code>BCF/HDF5</code> (<em>hypermap</em>) (Goldstein et al., 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat cadangan ke <em>cloud</em>/server laboratorium. 2. Jangan menimpa berkas mentah saat menambahkan panah/anotasi presentasi.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 6 bulan kemudian klien menanyakan ukuran partikel <code>TiN</code> atau mencari unsur <strong><code>P</code></strong> yang semula tidak dicentang, berkas <em>hypermap</em> dan <code>TIFF</code> asli memungkinkan jawaban dalam <code>5 menit</code> tanpa mengulang sewa SEM! Latihan: bahaya terbesar menyimpan gambar hanya dalam format <code>JPEG</code>? Jawaban: artefak kompresi merusak ketajaman tepi dan menghapus skala piksel terkalibrasi.</p>
<h4>Batas Cakupan</h4><p>Tata kelola data penelitian dan uji mutu.</p>
<h4>Keterkaitan</h4><p>Menjamin kesiapan audit ISO/IEC 17025.</p>
<h4>Kesalahan umum</h4><p>Menamai berkas <code>IMG_001.jpg</code>, <code>foto_baru_final2.jpg</code> tanpa metadata lokasi.</p>
</details>
<details>
<summary><h3>C. Keselamatan Kerja Ruang Vakum, Bahan Kimia, dan Sinar-X</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 18 (Sintesis, Standar Pelaporan, dan Daftar Periksa Uji): Melengkapi prosedur operasional Bab 6 dan Bab 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bahaya utama di laboratorium mikroskopi elektron dan cara mitigasinya.</p>
<h4>Poin bahasan</h4><p>Meskipun tampak bersih, ruang SEM/TEM mengandung beberapa bahaya: <strong>tegangan tinggi (<code>1–300 kV</code>)</strong>, <strong>kebocoran sinar-X sekunder</strong> (perisai logam &amp; <em>interlock</em>), <strong>nitrogen cair (<code>LN₂</code>, risiko sesak napas/asfiksia &amp; luka beku)</strong>, serta <strong>pelarut mudah terbakar/asam preparasi</strong> (etanol, aseton, asam perklorat).</p>
<h4>Definisi &amp; notasi</h4><p>Tiga lapis kendali: <em>interlock pintu otomatis</em>, <em>monitor radiasi dosimeter</em>, dan <em>ventilasi/sensor <code>O₂</code></em> di ruang <code>LN₂</code> (Williams &amp; Carter, 2009).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan pernah membuka paksa pelindung radiasi atau mem-bypass <em>interlock</em>. 2. Kenakan sarung tangan kriogenik dan kacamata pelindung saat menuang <code>LN₂</code>. 3. Pastikan <em>chamber</em> sudah <em>vent</em> penuh ke tekanan ruang sebelum dibuka.</p>
<h4>Contoh &amp; latihan</h4><p>Pengisian <code>LN₂</code> ke <em>cold trap</em> TEM di ruangan sempit tanpa ventilasi dapat menurunkan kadar oksigen di bawah batas aman <code>19,5%</code> tanpa bau maupun warna! Latihan: mengapa pintu ruang SEM tidak boleh dibuka dengan mencongkel saat indikator vakum masih aktif? Jawaban: perbedaan tekanan atmosfer menahan pintu dengan gaya ratusan kilogram dan dapat merusak <em>O-ring</em> serta komponen kolom.</p>
<h4>Batas Cakupan</h4><p>Kewajiban keselamatan dasar di fasilitas karakterisasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi prosedur operasional Bab 6 dan Bab 12.</p>
<h4>Kesalahan umum</h4><p>Memakai sarung tangan kain biasa saat menuang <code>LN₂</code> sehingga cairan beku menempel di kulit.</p>
</details>
<details>
<summary><h3>D. Latihan Terpadu: Merancang Paket Uji Lengkap untuk Kasus Industri</h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 18 (Sintesis, Standar Pelaporan, dan Daftar Periksa Uji): Menutup keterkaitan ke Buku 52 (analisis retak/peel) dan Buku 56.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan seluruh materi Buku 51 untuk memecahkan satu skenario kegagalan lapisan dan inklusi secara efisien.</p>
<h4>Poin bahasan</h4><p>Sebuah pabrik komponen hidrolik mendapati <strong>batang silinder berlapis krom keras (<code>Cr</code>, target <code>25 μm</code>) mengelupas</strong> setelah uji tekan awal, disertai <strong>bintik gelap</strong> di baja dasarnya. Tugas Anda adalah menyusun paket uji paling ringkas dari hulu ke hilir!</p>
<h4>Definisi &amp; notasi</h4><p>Rangkaian uji terpadu: <em>Makro/Optik</em> → <em>Cross-section <code>SEM-BSE</code></em> → <em><code>EDS line scan</code></em> → <em><code>Point ID</code> bintik gelap</em> → (opsional) <em><code>AFM/TEM</code></em> bila antarmuka <code>&lt; 100 nm</code> (ASM Handbook Vol. 10, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Potong tegak lurus zona pengelupasan (<code>Edge retention mounting</code>). 2. Ukur tebal <code>Cr</code> di <code>5</code> titik pada <code>BSE</code>. 3. Tarik <em>line scan</em> melintasi batas <code>Cr/Fe</code> untuk mengecek keberadaan oksida (<code>O</code>) atau kontaminan (<code>S/Cl</code>). 4. Cek komposisi bintik gelap baja (<code>Al₂O₃</code> vs <code>MnS</code> vs pori).</p>
<h4>Contoh &amp; latihan</h4><p>Hasil simulasi menunjukkan: tebal <strong><code>Cr</code> hanya <code>14,2 ± 1,1 μm</code></strong> (di bawah spek <code>25 μm</code>), <strong><code>EDS line scan</code></strong> menemukan puncak <strong><code>O</code> dan <code>C</code></strong> di antarmuka <code>Cr/Fe</code> (indikasi pembersihan <em>degreasing</em> buruk sebelum <em>plating</em>!), dan bintik gelap teridentifikasi sebagai pori + <strong><code>MnS</code></strong>. Latihan: perlu tidaknya uji <code>TEM</code> pada kasus ini? Jawaban: <strong>tidak perlu</strong> — akar masalah ketebalan dan kontaminasi antarmuka sudah terbukti jelas di <code>SEM/EDS</code>!</p>
<h4>Batas Cakupan</h4><p>Sintesis seluruh alur kerja Buku 51.</p>
<h4>Keterkaitan</h4><p>Menutup keterkaitan ke Buku 52 (analisis retak/peel) dan Buku 56.</p>
<h4>Kesalahan umum</h4><p>Langsung mengajukan <code>FIB-TEM</code> mahal sebelum memeriksa ketebalan lapisan <code>25 μm</code> di optik/SEM.</p>
</details>
<details>
<summary><h3>E. Checklist Akhir Penguasaan <code>SEM</code>, <code>EDS</code>, <code>TEM</code>, dan <code>AFM</code></h3></summary>
<p><strong>Catatan:</strong> Konteks Bab 18 (Sintesis, Standar Pelaporan, dan Daftar Periksa Uji): Bekal langsung memasuki Buku 52 (<em>Fraktografi</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi lima kompetensi inti yang wajib dikuasai pembaca setelah menyelesaikan Buku 51.</p>
<h4>Poin bahasan</h4><p>Lima indikator penguasaan Buku 51: <strong>(1)</strong> mampu menghitung <code>R_KO</code> dan memilih <code>kV</code> aman; <strong>(2)</strong> mampu membedakan kontras <code>SE</code> vs <code>BSE</code> vs <code>ECC</code>; <strong>(3)</strong> mampu mengenali <em>overlap</em> <code>EDS</code> (<code>Mo/S</code>, <code>Ti/Ba</code>, <code>W/Si</code>) dan batas <code>LOD</code>; <strong>(4)</strong> memahami kapan butuh <code>WDS</code>, <code>EBSD</code>, <code>TEM</code>, atau <code>AFM</code>; serta <strong>(5)</strong> mampu mengaudit dan menghindari artefak klasik.</p>
<h4>Definisi &amp; notasi</h4><p>Target kelulusan praktis: mampu memilih instrumen tepat, membaca spektrum tanpa <em>blind Auto-ID</em>, dan menyusun laporan <em>audit-ready</em> (Goldstein et al., 2018; ASTM E1508-12a, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Uji kemampuan pada minimal <code>3</code> sampel nyata berbeda (logam, lapisan, isolator). 2. Lakukan <em>peer review</em> laporan terhadap <em>checklist</em> Bab 16/E dan Bab 18/A.</p>
<h4>Contoh &amp; latihan</h4><p>Jika seorang teknisi diberi citra <code>BSE</code> berbintik hitam + spektrum <code>EDS</code> <code>SS 316L</code> berlabel <em>&#x27;S = 2,4%&#x27;</em>, lulusan Buku 51 langsung mengenali dua jebakan: <strong>(a)</strong> wajib cek <code>SE</code> untuk memisahkan pori vs oksida, dan <strong>(b)</strong> label <code>&#x27;S&#x27;</code> tersebut kemungkinan besar <strong><code>Mo Lα</code> (<code>2,29 keV</code>)</strong>! Latihan: dari empat alat (<code>SEM</code>, <code>EDS</code>, <code>TEM</code>, <code>AFM</code>), mana pasangan paling cepat untuk identifikasi inklusi <code>10 μm</code>? Jawaban: <strong><code>SEM-BSE</code> + <code>EDS</code></strong>.</p>
<h4>Batas Cakupan</h4><p>Rangkuman kompetensi penutup Buku 51.</p>
<h4>Keterkaitan</h4><p>Bekal langsung memasuki Buku 52 (<em>Fraktografi</em>).</p>
<h4>Kesalahan umum</h4><p>Menganggap penguasaan mikroskopi hanya soal menekan tombol <em>Auto-Focus</em> dan <em>Save</em>.</p>
</details>
</details>
