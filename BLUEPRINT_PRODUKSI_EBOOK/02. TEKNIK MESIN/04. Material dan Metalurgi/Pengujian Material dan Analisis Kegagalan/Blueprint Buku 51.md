<h1>SEM, EDS, dan Mikroskopi Lanjut</h1>

<h2>Daftar Bab Buku 51</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 04. Material dan Metalurgi | Rumpun Pengujian Material dan Analisis Kegagalan | Blueprint Buku 51.md</p>
<p><strong>Batas Cakupan:</strong> Scanning electron microscope (SEM): prinsip, mode SE (topografi) dan BSE (komposisi); EDS: analisis unsur titik, line scan, mapping; TEM pengantar; AFM pengantar; pemilihan instrumen berdasarkan pertanyaan; artefak dan kesalahan interpretasi; contoh aplikasi: inklusi, lapisan, dan topografi permukaan patah (penafsiran morfologi patah ada di Buku 52 (Material dan Metalurgi)). TIDAK membahas metalografi optik (milik Buku 50 (Material dan Metalurgi)), dan tidak membahas analisis kimia dan XRD (milik Buku 55 (Material dan Metalurgi)).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Goldstein, J. I., Newbury, D. E., Michael, J. R., Ritchie, N. W. M., Scott, J. H. J., &amp; Joy, D. C. (2018). <em>Scanning Electron Microscopy and X-Ray Microanalysis</em> (4th ed.). New York, NY: Springer. ISBN <code>978-1-4939-6674-5</code> (eBook <code>978-1-4939-6676-9</code>).</li>
  <li><strong>[S2]</strong> Williams, D. B., &amp; Carter, C. B. (2009). <em>Transmission Electron Microscopy: A Textbook for Materials Science</em> (2nd ed.). New York, NY: Springer. ISBN <code>978-0-387-76500-6</code> (hardcover), <code>978-0-387-76502-0</code> (softcover).</li>
  <li><strong>[S3]</strong> ASTM International. (2019). <em>ASTM E1508-12a(2019): Standard Guide for Quantitative Analysis by Energy-Dispersive Spectroscopy</em>. West Conshohocken, PA: ASTM. DOI <code>10.1520/E1508-12AR19</code>.</li>
  <li><strong>[S4]</strong> Eaton, P., &amp; West, P. (2018). <em>Atomic Force Microscopy</em> (softcover ed.). Oxford: Oxford University Press. ISBN <code>978-0-19-882628-6</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Mikroskopi Lanjut dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Menempatkan SEM, EDS, TEM, dan AFM dalam spektrum karakterisasi material serta menetapkan batas terhadap metalografi optik dan XRD.</p>
  <details>
  <summary><h3>A. Mengapa Mikroskopi Elektron dan Probe Melampaui Optik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas difraksi cahaya tampak terhadap panjang gelombang elektron de Broglie.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang gelombang elektron de Broglie (pendekatan non-relativistik untuk SEM ≤ 30 kV) dan membandingkannya dengan resolusi mikroskop optik.</p>
  <h4>Poin bahasan</h4>
  <p>Batas resolusi difraksi Abbe (~200 nm untuk cahaya hijau 550 nm) membatasi pengamatan fitur submikron seperti presipitat halus, retak awal, atau tekstur lapisan tipis [S1]. Berkas elektron yang dipercepat pada 1–30 kV memiliki panjang gelombang jauh lebih pendek sehingga resolusi lateral SEM mencapai skala nanometer [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang gelombang elektron λ; tegangan pemercepat V_0 (kV); bukaan numerik NA; resolusi Abbe d_min = 0,61·λ / NA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pendekatan non-relativistik untuk SEM (V_0 ≤ 30 kV): λ (nm) ≈ 1,226 / √V_0 (dengan V_0 dalam Volt). Bandingkan hasilnya dengan cahaya tampak (~550 nm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_0 = 20 kV = 20.000 V, λ ≈ 1,226 / √20.000 ≈ 0,00867 nm (8,67 pm) — ribuan kali lebih pendek daripada cahaya tampak 550 nm [S1]. Latihan: hitung λ untuk V_0 = 5 kV = 5.000 V (λ ≈ 0,0173 nm atau 17,3 pm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi lensa kaca atau teknik etsa metalografi optik (Buku 50).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan fisika gelombang untuk seluruh Bab 2–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira resolusi nyata SEM langsung sama dengan panjang gelombang elektron (nyatanya dibatasi aberasi lensa dan volume interaksi).</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Skala Instrumen: Optik, SEM, AFM, dan TEM</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang perbesaran, resolusi lateral/vertikal, dan kedalaman informasi tiap instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih posisi SEM, TEM, dan AFM pada sumbu resolusi ruang dan kebutuhan preparasi sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap mikroskop unggul pada jendela skala tertentu: SEM unggul pada resolusi 1–10 nm dengan depth of field besar untuk permukaan masif [S1]; TEM unggul hingga skala sub-angstrom untuk film tipis transparan elektron (di bawah 100 nm) [S2]; AFM unggul pada resolusi tinggi vertikal sub-nanometer di udara maupun cairan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi lateral (nm); resolusi vertikal (nm); depth of field (DOF); ketebalan sampel t (nm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks perbandingan: (1) ukuran fitur target, (2) kondisi permukaan/ketebalan, (3) kebutuhan komposisi unsur, dan (4) lingkungan operasi (vakum vs atmosfer).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengukur kekasaran permukaan Ra wafer silikon sebesar 0,4 nm, AFM paling tepat karena resolusi vertikalnya sub-nanometer; SEM standar tidak mampu membedakan undulasi sekecil itu secara kuantitatif [S4]. Latihan: tentukan instrumen utama untuk melihat batas butir berukuran 20 nm di dalam foil paduan aluminium (TEM).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas difraksi sinar-X untuk parameter kisi kristal bulk (Buku 55).</p>
  <h4>Keterkaitan</h4>
  <p>Dirujuk kembali secara praktis pada Bab 15 tentang pemilihan instrumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai TEM untuk survei permukaan patah makroskopis yang seharusnya diamati dengan SEM.</p>
  </details>
  <details>
  <summary><h3>C. Peran Standar ASTM E1508 dalam Mikroanalisis Kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan panduan baku analisis EDS kuantitatif pada SEM dan EPMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan ruang lingkup ASTM E1508-12a(2019) dan alasan panduan tersebut mengecualikan TEM-EDS.</p>
  <h4>Poin bahasan</h4>
  <p>ASTM E1508-12a(2019) memberikan panduan resmi untuk analisis unsur kuantitatif menggunakan EDS pada SEM atau EPMA dengan satuan SI [S3]. Standar ini secara tegas menyatakan tidak mencakup EDS pada transmission electron microscope (TEM) karena geometri sampel tipis menghilangkan koreksi matriks bulk yang sama [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EDS (Energy-Dispersive Spectroscopy); EPMA (Electron Probe Microanalyzer); k-ratio; live time; real time; dead time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesesuaian metode: untuk sampel padat datar terpoles pada SEM/EPMA gunakan protokol koreksi matriks ZAF atau φ(ρz) sesuai ASTM E1508; untuk foil tipis TEM gunakan pendekatan Cliff-Lorimer [S2] [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji komposisi baja tahan karat masif terpoles di SEM pada 20 kV, laboratorium wajib mencatat live time dan arus berkas sesuai ASTM E1508 agar k-ratio dapat direproduksi [S3]. Latihan: sebutkan mengapa ASTM E1508 tidak berlaku untuk foil Cu-Zr setebal 60 nm di TEM (interaksi bulk berbeda; tidak berlaku koreksi serapan tebal konvensional).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual pengoperasian instrumen vendor atau standar klasifikasi inklusi penuh (ASTM E2142).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 7–9 tentang akuisisi dan kuantifikasi EDS.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip ASTM E1508 sebagai dasar analisis kuantitatif TEM-EDS.</p>
  </details>
  <details>
  <summary><h3>D. Alur Kerja Investigasi Berbasis Pertanyaan Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menstrukturkan tahapan dari perumusan masalah hingga kesimpulan mikrostruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja lima tahap sebelum membawa spesimen ke ruang vakum SEM.</p>
  <h4>Poin bahasan</h4>
  <p>Investigasi mikroskopi yang efektif dimulai dari pertanyaan rekayasa yang spesifik, bukan langsung memotret pada perbesaran tinggi [S1]. Urutannya: perumusan hipotesis, screening skala rendah, penentuan sinyal (SE/BSE/EDS), pengumpulan bukti kuantitatif, dan verifikasi artefak [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Screening makro-ke-mikro; field of view (FOV); artefak; representativitas sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan 'low mag first': selalu ambil citra konteks pada perbesaran rendah (50×–200×) sebelum memperbesar area lokal (≥ 5.000×) agar lokasi fitur dapat dilacak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada komponen poros patah, teknisi merekam peta makro posisi retak terlebih dahulu, lalu memilih 3 titik representatif untuk SEM SE/BSE sehingga kesimpulan tidak bias pada satu anomali lokal [S1]. Latihan: tuliskan satu risiko utama bila langsung mengambil foto 50.000× tanpa peta lokasi (kehilangan konteks spasial dan risiko menilai kotoran acak sebagai cacat utama).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik fraktografi mendalam untuk penentuan modus beban lelah (Buku 52).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja untuk studi kasus di Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil foto perbesaran sangat tinggi tanpa skala bar yang jelas atau referensi lokasi.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Vakum, Tegangan Tinggi, dan Radiasi Sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Meninjau aspek K3 dasar saat mengoperasikan instrumen berkas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sumber radiasi sinar-X bremsstrahlung dan prinsip perlindungan interlock pada kolom SEM/TEM.</p>
  <h4>Poin bahasan</h4>
  <p>Berkas elektron berenergi tinggi yang menumbuk spesimen atau komponen kolom menghasilkan sinar-X bremsstrahlung (radiasi pengereman) selain sinar-X karakteristik [S1] [S3]. Ruang vakum instrumen dirancang dengan perisai timbal/logam dan interlock pintu sehingga operator terlindungi selama seluruh panel utuh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bremsstrahlung; interlock keselamatan; tekanan vakum (Pa atau mbar); HV (High Voltage).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa status indikator vakum, penutupan rapat pintu chamber, serta log pemeriksaan kebocoran radiasi berkala sebelum mengaktifkan tegangan pemercepat HV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada SEM 30 kV, dinding ruang spesimen baja tebal menyerap foton bremsstrahlung hingga energi maksimum 30 keV; namun pada TEM 200–300 kV, perisai jauh lebih tebal dan pemantauan dosimeter rutin wajib diterapkan [S2]. Latihan: sebutkan batas energi maksimum spektrum bremsstrahlung jika berkas dipercepat pada 15 kV (15 keV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan regulasi keselamatan radiasi nuklir/BAPETEN nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar operasional sebelum Bab 2 tentang arsitektur kolom elektron.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas stiker segel atau memodifikasi jendela kaca ruang vakum tanpa sertifikasi pabrikan.</p>
  </details>
  <details>
  <summary><h3>F. Peta Batas Cakupan: Buku 50, 51, 52, dan 55</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pembagian tanggung jawab materi dengan buku tetangga dalam kelompok Pengujian Material dan Analisis Kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan topik uji ke nomor buku yang tepat tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 51 memfokuskan bahasan pada SEM, EDS, pengantar TEM, pengantar AFM, pemilihan instrumen, dan artefak. Metalografi optik berada di Buku 50, penafsiran morfologi patah (fraktografi) berada di Buku 52, sedangkan analisis kimia bulk dan XRD berada di Buku 55 [S1] [S2] [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Boundary ownership; metalografi optik (Buku 50); fraktografi (Buku 52); XRD/kimia bulk (Buku 55).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan checklist pemilahan: jika topik membahas struktur kristal bulk → Buku 55; jika membahas pola garis pantai kelelahan pada patahan → Buku 52; jika membahas sinyal SE/BSE/EDS/TEM/AFM → Buku 51.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Foto SEM sebuah permukaan patah baja dapat dipakai di Buku 51 untuk menjelaskan kontras topografi SE dan bayangan detektor, sedangkan penafsiran apakah patahan itu ulet atau getas diserahkan ke Buku 52. Latihan: tentukan buku tujuan untuk pengukuran fraksi fase ferit-perlit dengan mikroskop optik terkalibrasi (Buku 50).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rincian eksperimen dari buku tetangga di luar antarmuka input/output.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat konsistensi seluruh Bab 2–18 dalam Buku 51.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan bab panjang prosedur poles-etsa optik atau Rietveld XRD di dalam Buku 51.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Kolom SEM dan Sumber Elektron</h2></summary>
<p><strong>Catatan:</strong> Menguraikan komponen utama SEM mulai dari electron gun, lensa kondensor/objektif, aperture, hingga koil pemindai.</p>
  <details>
  <summary><h3>A. Perbandingan Sumber Elektron: Tungsten, LaB6, dan FEG</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme emisi termionik dan field emission beserta kecerahan dan umur pakainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ukuran sumber, brightness, dan kebutuhan vakum antara filamen W, kristal LaB6, dan Schottky/Cold FEG.</p>
  <h4>Poin bahasan</h4>
  <p>Emisi termionik memanaskan filamen tungsten (W) atau kristal LaB6 hingga elektron melewati fungsi kerja material; sementara FEG (Field Emission Gun) menarik elektron dengan medan listrik sangat kuat dari ujung jarum tungsten tajam [S1]. Kecerahan (brightness) FEG beberapa orde lebih tinggi daripada W sehingga menghasilkan resolusi tinggi pada tegangan rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Brightness β (A·cm⁻²·sr⁻¹); fungsi kerja Φ (eV); virtual source size d_s (nm); vakum UHV (~10⁻⁷–10⁻⁸ Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sumber berdasarkan kebutuhan: W untuk survei rutin ekonomis; LaB6 untuk kontras BSE/EDS lebih stabil; FEG untuk fitur nano (di bawah 5 nm) dan operasi kV rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah FEG memiliki ukuran sumber efektif hanya beberapa nanometer dibandingkan filamen tungsten puluhan mikrometer, sehingga tidak memerlukan pengecilan berkas (demagnification) ekstrem yang menghabiskan arus [S1]. Latihan: sebutkan mengapa Cold FEG menuntut vakum jauh lebih tinggi daripada filamen tungsten (mencegah adsorpsi gas yang mengacaukan arus emisi di ujung tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika terowongan kuantum mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kualitas probe yang masuk ke lensa pada Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan pemercepat maksimal terus-menerus pada filamen LaB6 tanpa menunggu stabilisasi vakum.</p>
  </details>
  <details>
  <summary><h3>B. Lensa Kondensor, Objektif, dan Pengendalian Spot Size</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran medan magnet lensa elektromagnetik dalam memfokuskan berkas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan arus berkas dan diameter probe saat eksitasi lensa kondensor diperbesar.</p>
  <h4>Poin bahasan</h4>
  <p>Lensa elektromagnetik di kolom SEM mengatur dua parameter utama: lensa kondensor mengatur jumlah elektron yang lolos melalui aperture (arus berkas/spot size), sedangkan lensa objektif memfokuskan probe akhir tepat pada permukaan spesimen pada working distance tertentu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus berkas I_b (pA–nA); diameter probe d_p (nm); working distance WD (mm); spot size.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur trade-off: perkecil spot size (eksitasi kondensor kuat) untuk resolusi SE maksimal pada I_b kecil (pA); perbesar spot size (I_b besar dalam nA) saat membutuhkan laju cacah sinar-X tinggi untuk EDS [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat berpindah dari pencitraan SE beresolusi tinggi (I_b ≈ 50 pA) ke pemetaan EDS cepat (I_b ≈ 2 nA), diameter probe membesar dan dead time detektor meningkat sehingga fokus wajib dicek ulang [S1] [S3]. Latihan: sebutkan efek menaikkan eksitasi lensa kondensor terhadap arus berkas di permukaan sampel (arus berkas menurun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan trayektori paraksial lensa magnetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran probe dengan volume interaksi pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil peta EDS menggunakan arus pencitraan SE kecil sehingga waktu akuisisi berjam-jam tanpa cacah memadai.</p>
  </details>
  <details>
  <summary><h3>C. Working Distance, Depth of Field, dan Bukaan Objektif</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan antara WD, ukuran aperture objektif, dan ketajaman fokus vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan depth of field (DOF) dari sudut konvergensi setengah α.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan ikonik SEM dibanding mikroskop optik adalah depth of field (DOF) yang sangat besar karena sudut konvergensi berkas elektron (α) sangat kecil (orde miliradian) [S1]. Memperbesar WD atau memperkecil diameter aperture objektif mengecilkan α sehingga DOF meningkat drastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Working distance WD (mm); diameter aperture D_a (μm); sudut setengah α ≈ D_a / (2·WD); depth of field DOF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung estimasi sudut setengah α = D_a / (2·WD). Untuk permukaan kasar, pilih WD sedang–panjang (10–15 mm) dan aperture kecil (20–30 μm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika aperture D_a = 30 μm dan WD = 10 mm = 10.000 μm, maka α ≈ 30 / 20.000 = 1,5 mrad. Pada perbesaran 1.000×, seluruh puncak dan lembah kekasaran puluhan mikrometer dapat tampak tajam bersamaan [S1]. Latihan: hitung perubahan α apabila WD diperpendek menjadi 5 mm dengan aperture tetap (α naik dua kali menjadi 3,0 mrad sehingga DOF mengecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi aberasi kromatik atau sferis aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan langsung dalam optimasi sudut lepas sinar-X EDS pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai WD terlalu pendek saat memiringkan sampel kasar hingga spesimen berisiko menabrak kutub lensa (pole piece).</p>
  </details>
  <details>
  <summary><h3>D. Koil Pemindai (Scan Coils), Stigmator, dan Resolusi Digital</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rastering membentuk citra piksel dan fungsi koreksi astigmatisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi tanda astigmatisme pada citra dan menentukan ukuran piksel dari FOV.</p>
  <h4>Poin bahasan</h4>
  <p>Koil pemindai menggerakkan berkas dalam pola raster baris-demi-baris di atas spesimen; posisi X-Y sinkron langsung dengan piksel layar [S1]. Stigmator menggunakan medan kuadrupol untuk membulatkan penampang berkas yang lonjong akibat ketidaksempurnaan mekanis kolom atau pengisian muatan lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Field of view FOV (μm); ukuran piksel p = FOV / N_px; dwell time per piksel (μs); astigmatisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek fokus melewati titik optimal (under-focus ke over-focus): jika fitur tampak meregang ke satu arah lalu berputar 90° saat melewati fokus, sesuaikan stigmator X dan Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk citra 1.024 × 768 piksel dengan FOV horizontal 100 μm, ukuran satu piksel adalah 100 / 1.024 ≈ 0,098 μm (98 nm). Fitur lebih kecil daripada 2–3 piksel (kriteria Nyquist) tidak akan tergambar jelas [S1]. Latihan: hitung ukuran piksel jika FOV diperkecil menjadi 20 μm pada resolusi 1.024 piksel (≈ 19,5 nm/piksel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kompresi citra digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pengaturan scanning yang meminimalkan drift pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah perbesaran digital di luar batas ukuran probe efektif sehingga citra hanya tampak buram.</p>
  </details>
  <details>
  <summary><h3>E. Mode Vakum Tinggi, Variable Pressure (VPSEM), dan ESEM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan operasi vakum konvensional terhadap SEM tekanan variabel untuk sampel isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mode vakum yang sesuai untuk sampel logam konduktif, polimer, atau sampel lembap.</p>
  <h4>Poin bahasan</h4>
  <p>Pada SEM vakum tinggi, sampel non-konduktif harus dilapisi tipis logam/karbon agar tidak mengalami charging [S1]. Pada Variable Pressure SEM (VPSEM), sedikit gas (seperti N_2 atau uap air, 10–150 Pa) dimasukkan ke ruang spesimen sehingga ion gas positif menetralkan muatan negatif di permukaan isolator tanpa pelapisan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>High vacuum (HV); variable pressure (VPSEM); skirt effect; tekanan ruang P (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan HV untuk resolusi puncak sampel logam; beralih ke VPSEM hanya jika sampel isolator tidak boleh dilapisi konduktif dan masih menerima sedikit penurunan ketajaman akibat hamburan gas (beam skirt).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis potongan polimer medis tanpa coating dapat dilakukan pada VPSEM pada 50 Pa sehingga tidak menyembunyikan kontras unsur asli di bawah lapisan emas [S1]. Latihan: sebutkan dampak buruk mode VPSEM terhadap analisis EDS lokal titik kecil (sebagian elektron berkas dihamburkan gas membentuk beam skirt yang memicu sinyal sinar-X palsu dari area sekitarnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pompa turbomolekular atau krio-SEM biologis mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan preparasi sampel non-konduktif pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap spektrum EDS pada VPSEM memiliki ketelitian spasial setajam vakum tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Interaksi Berkas Elektron dengan Spesimen</h2></summary>
<p><strong>Catatan:</strong> Menganalisis volume interaksi (interaction volume), kedalaman penetrasi elektron, dan variasi sinyal fisik yang dipancarkan.</p>
  <details>
  <summary><h3>A. Pembentukan Volume Interaksi dan Hukum Kanaya-Okayama</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan seberapa jauh dan lebar elektron primer menembus material berdasarkan kV dan nomor atom Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jangkauan penetrasi elektron R_KO menggunakan rumus Kanaya-Okayama untuk logam berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Elektron primer mengalami hamburan elastis (membelokkan arah) dan inelastis (kehilangan energi) membentuk volume interaksi berbentuk buah pir pada nomor atom Z rendah dan lebih setengah bola pada Z tinggi [S1]. Semakin tinggi tegangan pemercepat E_0, semakin dalam jangkauan elektron; semakin besar densitas ρ, semakin dangkal penetrasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangkauan elektron R_KO (μm); nomor atom Z; massa atom A (g/mol); densitas ρ (g/cm³); energi berkas E_0 (keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan Kanaya-Okayama: R_KO (μm) = (0,0276 · A · E_0^1,67) / (Z^0,89 · ρ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk besi murni (A = 55,85; Z = 26; ρ = 7,87 g/cm³) pada E_0 = 20 keV: E_0^1,67 ≈ 148,7; Z^0,89 ≈ 18,16; sehingga R_KO ≈ (0,0276 × 55,85 × 148,7) / (18,16 × 7,87) ≈ 1,60 μm [S1]. Latihan: perkirakan arah perubahan R_KO jika sampel diganti menjadi aluminium (A = 26,98; Z = 13; ρ = 2,70 g/cm³) pada 20 kV (penetrasi jauh lebih dalam, R_KO ≈ 4,19 μm atau sekitar 4,2 μm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Monte Carlo penuh secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penting untuk memahami resolusi EDS pada Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal sinar-X EDS hanya berasal dari satu titik permukaan berdiameter 2 nm (padahal berasal dari volume mikrometer).</p>
  </details>
  <details>
  <summary><h3>B. Hamburan Elastis vs Inelastis dan Sinyal Turunan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kedalaman asal sinyal Auger, SE, BSE, dan sinar-X karakteristik di dalam volume interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan kedalaman lolos sinyal dari yang paling dangkal hingga paling dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Dari interaksi berkas elektron dengan atom spesimen lahir beberapa sinyal berbeda: elektron Auger (di bawah 5 nm), Secondary Electrons/SE (~5–50 nm), Backscattered Electrons/BSE (ratusan nm), serta sinar-X karakteristik dan bremsstrahlung (~0,5–3 μm pada logam di 20 kV) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman lolos (escape depth); hamburan elastis; hamburan inelastis; sinar-X karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan sinyal dengan pertanyaan: untuk morfologi permukaan terluar pilih SE; untuk variasi komposisi lapisan sub-permukaan pilih BSE; untuk identitas unsur pilih sinar-X EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lapisan oksida tipis setebal 20 nm di atas baja masih dapat terlihat perbedaannya oleh SE atau kV rendah, tetapi pada EDS 20 kV sinyal baja di bawahnya jauh lebih dominan sehingga komposisi oksida tampak terencerkan [S1]. Latihan: urutkan SE, BSE, dan sinar-X dari kedalaman informasi terdangkal ke terdalam (SE, BSE, sinar-X).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi elektron Auger (AES) atau katodoluminesensi (CL) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan detail mode SE di Bab 4 dan BSE di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpretasikan warna gelap pada BSE sebagai kotoran permukaan tanpa mengecek komposisi Z.</p>
  </details>
  <details>
  <summary><h3>C. Efek Tegangan Pemercepat (kV) terhadap Resolusi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menurunkan kV justru menajamkan detail permukaan tipis dan mengurangi charging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi pergeseran kedalaman penetrasi bila tegangan diturunkan dari 20 kV ke 5 kV.</p>
  <h4>Poin bahasan</h4>
  <p>Pada E_0 rendah (1–5 kV), eksponen 1,67 pada hukum Kanaya-Okayama menyebabkan volume interaksi menyusut drastis lebih dari sepuluh kali lipat [S1]. Ini menampakkan detail halus permukaan, mengurangi efek tepi (edge effect) berlebihan, dan menurunkan risiko kerusakan termal sampel polimer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Low-kV imaging (1–5 kV); edge effect; overvoltage.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan kV saat memotret lapisan nano tipis atau polimer sensitif; naikkan kV (15–20 kV) saat memerlukan energi cukup untuk mengeksitasi puncak sinar-X unsur berat di EDS [S1] [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada besi murni, menurunkan E_0 dari 20 kV ke 5 kV menurunkan R_KO dari ~1,60 μm menjadi ~0,16 μm — penyusutan sekitar 10 kali lipat sehingga lapisan pelapis 200 nm dapat diamati tanpa tertembus ke substrat [S1]. Latihan: sebutkan syarat minimum energi berkas bila ingin menganalisis garis Fe Kα pada 6,40 keV (minimal sekitar 10–15 keV agar overvoltage memadai).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik deceleration/beam landing energy khusus vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat relevan pada studi lapisan tipis di Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 30 kV untuk mengamati film karbon ultra-tipis sehingga permukaan tampak transparan.</p>
  </details>
  <details>
  <summary><h3>D. Pengisian Muatan (Charging) pada Spesimen Isolator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan neraca arus masuk dan keluar (SE + BSE) serta munculnya artefak terang-gelap akibat akumulasi muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala charging dan menyebutkan minimal dua cara mitigasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Jika arus elektron masuk I_b tidak sama dengan jumlah arus keluar (I_SE + I_BSE + arus ke ground), spesimen isolator akan mengakumulasi muatan permukaan [S1]. Akumulasi negatif membelokkan berkas dan memicu distorsi citra, pita horizontal terang, atau pergeseran bidang pandang tiba-tiba.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien emisi total σ = δ + η (SE + BSE); titik netral E_1 dan E_2; charging negatif/positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atasi charging dengan: (1) pelapisan tipis Au/Pt/C konduktif, (2) pencarian tegangan E_2 di mana σ ≈ 1 (biasanya 0,5–2 kV), atau (3) beralih ke mode VPSEM [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permukaan kaca kuarsa atau keramik Al_2O_3 murni sering memancarkan garis putih menyilaukan pada 15 kV di vakum tinggi; saat dilapisi karbon 10 nm atau diamati pada ~1 kV, permukaan kembali terbaca jernih [S1]. Latihan: sebutkan mengapa pelapis karbon lebih disukai daripada emas bila sampel akan dilanjutkan ke analisis EDS (karbon memiliki Z rendah dan tidak menutupi puncak unsur berat seperti S atau Au).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail sputtering plasma ion.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar preparasi spesimen isolator di Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan detektor rusak saat melihat pita putih bergeser akibat charging sampel.</p>
  </details>
  <details>
  <summary><h3>E. Kerusakan Berkas dan Kontaminasi Hidrokarbon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana berkas elektron mempolimerisasi uap hidrokarbon menjadi lapisan karbon hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kotak hitam (carbon deposition box) bekas pemindaian dan cara mencegahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam ruang vakum, molekul hidrokarbon sisa (dari oli pompa, lem, atau tangan tanpa sarung tangan) bergerak di permukaan sampel dan terpecah oleh berkas elektron membentuk lapisan karbon padat gelap tepat di area raster [S1]. Fenomena ini menyamarkan detail permukaan dan menambah sinyal C palsu pada EDS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontaminasi hidrokarbon; plasma cleaning; outgassing; radiolysis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani sampel selalu dengan sarung tangan bebas bedak, lakukan pembersihan ultrasonik/plasma sebelum masuk ruang, dan hindari menyorot satu titik kecil terlalu lama pada perbesaran tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika operator berfokus pada kotak 2 × 2 μm selama 3 menit lalu memperkecil perbesaran, akan tampak persegi hitam tajam yang bukan bagian dari cacat material [S1]. Latihan: sebutkan dampak kontaminasi ini terhadap hasil EDS baja karbon (kadar karbon terbaca jauh lebih tinggi daripada nilai asli substrat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerusakan kisi kristalin dosis tinggi di TEM (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 16 tentang artefak interpretasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kotak hitam hasil pemindaian sebelumnya sebagai fasa karbida alami di baja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pencitraan Secondary Electron (SE) untuk Topografi</h2></summary>
<p><strong>Catatan:</strong> Mengupas pembentukan kontras topografi, detektor Everhart-Thornley, dan optimalisasi pencahayaan untuk permukaan 3D.</p>
  <details>
  <summary><h3>A. Mekanisme Emisi dan Kedalaman Lolos SE</h3></summary>
  <p><strong>Catatan:</strong> Membedakan elektron sekunder energi rendah (SE1, SE2, SE3) dan dominasi informasi permukaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan asal sinyal SE1 yang tajam dan SE2 yang sedikit lebih kabur.</p>
  <h4>Poin bahasan</h4>
  <p>Secondary electrons (SE) adalah elektron spesimen yang terlepas akibat tumbukan inelastis dengan energi kinetik umumnya di bawah 50 eV [S1]. SE1 muncul tepat di titik jatuh berkas primer (membawa resolusi tertinggi), sedangkan SE2 dipicu oleh elektron BSE yang keluar agak jauh dari titik jatuh [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SE1, SE2, SE3; energi kinetik E_SE (di bawah 50 eV); koefisien hasil SE δ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sinyal SE1 sebanyak mungkin (tegangan rendah dan detektor in-lens bila tersedia) untuk mengamati partikel nano atau tekstur lapisan tipis dengan ketajaman maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada logam masif ber-Z tinggi pada 20 kV, proporsi SE2 cukup besar sehingga tepi partikel tampak dikelilingi halo lebih lebar dibanding citra detektor in-lens pada 2 kV [S1]. Latihan: sebutkan sumber elektron SE3 (tumbukan elektron BSE terhadap dinding ruang spesimen atau pole piece).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektrum distribusi energi elektron sekunder secara kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman kontras topografi pada Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh sinyal yang diterima detektor SE berasal tepat dari titik 1 nm di bawah berkas.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Detektor Everhart-Thornley (ET)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran sangkar Faraday, sintilator, pipa cahaya, dan photomultiplier tube (PMT).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa memberi bias positif pada sangkar Faraday mengumpulkan SE sementara bias negatif menolaknya.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor Everhart-Thornley (ET) dilengkapi sangkar Faraday bertegangan sekitar +200 hingga +300 V untuk membelokkan dan menarik elektron SE berenergi rendah ke arah sintilator bertegangan ~10 kV [S1]. Percikan cahaya kemudian diteruskan melalui pipa cahaya ke PMT untuk diubah menjadi sinyal listrik citra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sangkar Faraday (+300 V / −50 V); sintilator (+10 kV); PMT; efisiensi pengumpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah bias sangkar menjadi −50 V hanya jika ingin menolak SE dan membiarkan sebagian BSE garis lurus masuk ke detektor ET.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Posisi detektor ET yang miring di satu sisi ruang menciptakan ilusi 'pencahayaan samping' mirip cahaya matahari menyinari lembah dan bukit; sisi yang menghadap detektor tampak terang, sisi sebaliknya berbayang [S1]. Latihan: sebutkan apa yang terjadi jika bias sangkar Faraday diturunkan ke −50 V (SE tertolak dan hanya elektron berenergi tinggi/BSE yang searah garis pandang mencapai sintilator).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian penguat arus PMT secara elektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menafsirkan efek bayangan dan kemiringan pada Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan sisi gelap akibat posisi detektor sebagai cekungan atau pori dalam yang sebenarnya hanya terbayang.</p>
  </details>
  <details>
  <summary><h3>C. Efek Kemiringan (Tilt) dan Efek Tepi (Edge Effect)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa sudut miring dan tepi tajam memancarkan SE jauh lebih terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan relatif emisi SE terhadap sudut kemiringan permukaan θ.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin miring permukaan terhadap berkas elektron, semakin panjang jalur elektron primer yang berada di dalam zona dangkal kedalaman lolos SE, sehingga hasil SE meningkat mengikuti pendekatan hukum sekans δ(θ) ≈ δ_0 / cos(θ) [S1]. Tepi tajam atau bubungan menampakkan garis terang menyolok (edge effect).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kemiringan θ (derajat); δ_0 pada θ = 0°; edge effect.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model pendekatan cosinus untuk mengestimasi sensitivitas topografi: pada θ = 60°, cos(60°) = 0,5 sehingga sinyal SE naik mendekati 2 kali lipat permukaan datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada retakan tajam atau serat berdiameter 1 μm, elektron dapat keluar dari kedua sisi sekaligus sehingga bagian tepi berkilau putih terang pada foto SE [S1]. Latihan: hitung perbandingan δ(45°) terhadap δ_0 (1 / cos 45° ≈ 1,41 kali lebih besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan numerik sudut ganda pada permukaan sangat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk studi kasus permukaan patah pada Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan kontras terlalu agresif hingga tepi terang (edge effect) kehilangan detail (clipping putih).</p>
  </details>
  <details>
  <summary><h3>D. Detektor In-Lens / Through-the-Lens (TTL) untuk Resolusi Nano</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan detektor in-lens di dalam kolom terhadap detektor ET samping untuk sampel beresolusi ultra-tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara detektor ET dan in-lens sesuai target kedalaman bayangan vs detail permukaan nano.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor in-lens berada tepat di atas atau di dalam lensa objektif sehingga sangat efisien menangkap elektron SE1 yang bergerak ke atas secara spiral dalam medan magnet kuat pada WD pendek [S1]. Detektor ini sangat unggul untuk nanopartikel dan film tipis, namun kurang menampilkan efek bayangan 3D makro seperti detektor ET.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>In-lens detector; TTL (Through-the-Lens); WD pendek (2–5 mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan in-lens pada WD pendek (2–5 mm) dan kV rendah (1–5 kV) untuk nanopartikel; kembali ke ET pada WD lebih panjang untuk tampilan topografi makro 3D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan lapisan oksida nano setebal 15 nm pada pelat baja lebih tajam dengan detektor in-lens 2 kV WD 3 mm dibanding ET 20 kV WD 12 mm yang cenderung didominasi SE2 [S1]. Latihan: sebutkan mengapa detektor in-lens kurang cocok untuk spesimen yang masih mengandung magnet kuat tak terbungkus (medan magnet sampel mengganggu lensa imersi dan lintasan elektron).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas merek atau paten lensa spesifik vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi perbandingan terhadap detektor BSE pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai detektor in-lens pada sampel serbuk magnetik (seperti NdFeB) yang dapat tersedot ke dalam lensa.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Kecerahan, Kontras, dan Waktu Pindai Citra SE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan sinyal-ke-derau (SNR), histogram piksel, dan pencegahan clipping saat perekaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur brightness, contrast, dan frame integration agar data kuantitatif citra tidak terpotong.</p>
  <h4>Poin bahasan</h4>
  <p>Citra SE yang baik menempatkan rentang abu-abu di tengah histogram 8-bit (0–255) tanpa menumpuk di hitam pekat (0) atau putih jenuh (255). Meningkatkan dwell time atau rata-rata multi-frame (frame averaging) memperbaiki rasio sinyal-ke-derau (SNR) secara proporsional terhadap akar waktu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Signal-to-noise ratio SNR; dwell time; frame averaging; clipping histogram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peningkatan SNR ideal: menggandakan jumlah frame dari N_1 ke N_2 menaikkan SNR sebesar √(N_2 / N_1). Gunakan kalibrasi bar skala otomatis setiap kali mengganti perbesaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 frame memiliki SNR = 10, melakukan averaging 16 frame menaikkan SNR menjadi 10 × √16 = 40 (dengan asumsi sampel tidak mengalami drift atau charging) [S1]. Latihan: sebutkan tanda utama sampel mengalami drift selama frame averaging lambat (citra tampak berbayang ganda atau garis tepi miring).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengeditan kosmetik citra yang melanggar etika ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan standar kualitas citra sebelum analisis morfologi pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pemrosesan penajaman (sharpening) berlebihan yang memunculkan artefak halo di sekitar partikel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pencitraan Backscattered Electron (BSE) untuk Kontras Komposisi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme hamburan balik elastis, ketergantungan pada nomor atom Z, dan penerapan untuk inklusi serta lapisan.</p>
  <details>
  <summary><h3>A. Fisika Hamburan Balik Elastis dan Koefisien η(Z)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa atom bernomor atom besar (Z tinggi) memantulkan elektron lebih banyak dan tampak terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan urutan tingkat kecerahan fasa berdasarkan nomor atom efektif Z_eff.</p>
  <h4>Poin bahasan</h4>
  <p>Backscattered electrons (BSE) adalah elektron berkas primer yang dipantulkan kembali keluar dari spesimen setelah mengalami satu atau lebih tumbukan elastis besar dengan inti atom [S1]. Koefisien hamburan balik η meningkat monoton terhadap nomor atom Z, sehingga unsur berat tampak terang sedangkan unsur ringan/pori tampak gelap [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien BSE η; nomor atom rata-rata/efektif Z_eff; fraksi massa C_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nomor atom efektif campuran: Z_eff = Σ (C_i · Z_i), di mana C_i adalah fraksi massa unsur ke-i dan Z_i nomor atomnya. Gunakan η(Z) ≈ −0,0254 + 0,016·Z − 1,86×10⁻⁴·Z² + 8,3×10⁻⁷·Z³ untuk estimasi cepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Fe murni (Z = 26), η ≈ 0,28; sedangkan untuk Al murni (Z = 13), η ≈ 0,15; dan untuk W (Z = 74), η ≈ 0,48 [S1]. Oleh sebab itu partikel karbida tungsten (WC) pada matriks baja akan tampak sangat putih terang pada mode BSE. Latihan: urutkan inklusi MnS, Al_2O_3, dan matriks Fe dari paling gelap ke paling terang pada citra BSE (Al_2O_3 paling gelap, MnS sedang-gelap, Fe paling terang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas difraksi BSE (EBSD) yang memerlukan kamera fosfor khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Berperan langsung dalam pemetaan inklusi pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan terang-gelap pada citra BSE pada sampel kasar pasti berasal dari perbedaan komposisi (padahal bisa berasal dari kemiringan topografi).</p>
  </details>
  <details>
  <summary><h3>B. Detektor BSE Annular Solid-State dan Pemisahan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur detektor cincin multi-kuadran di bawah pole piece untuk memisahkan kontras komposisi vs topografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan mode jumlah (A + B) untuk komposisi dan mode selisih (A − B) untuk topografi.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor BSE solid-state dipasang melingkar tepat di bawah lensa objektif sehingga simetris terhadap sumbu berkas [S1]. Dengan membagi permukaan menjadi beberapa segmen/kuadran (A dan B), penjumlahan sinyal (A + B) memperkuat kontras komposisi Z sementara pengurangan sinyal (A − B) menonjolkan kontras kemiringan topografi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Detektor solid-state annular; mode COMPO (A + B); mode TOPO (A − B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode COMPO (A + B) pada permukaan poles datar untuk mengukur perbedaan fasa Z; gunakan mode TOPO (A − B) jika ingin melihat relief mikro tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada antarmuka lapisan seng galvanis di atas baja, mode COMPO membedakan dengan jelas fasa intermetalik Fe-Zn tanpa terlalu terganggu goresan poles tipis; sebaliknya mode TOPO mempertegas alur goresan halus [S1]. Latihan: sebutkan syarat preparasi terpenting agar mode COMPO bebas artefak topografi (permukaan spesimen harus dipoles sangat datar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elektronika penguat silikon solid-state.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama pemisahan lapisan di Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode BSE pada tegangan terlalu rendah (di bawah 3 kV) di mana detektor solid-state tradisional kehilangan sensitivitas.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Kontras ΔZ dan Persyaratan Arus Berkas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontras minimum antara dua fasa berdekatan dan menentukan kebutuhan arus I_b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontras BSE C = |η_2 − η_1| / η_2 dan menilai keterdeteksian dua paduan berdekatan.</p>
  <h4>Poin bahasan</h4>
  <p>Membedakan dua fasa dengan selisih nomor atom efektif ΔZ besar (misal Al_2O_3 dalam baja) sangat mudah; namun membedakan dua fasa dengan ΔZ kecil (misal fasa σ vs austenit) menuntut arus berkas lebih tinggi, dwell time lebih lama, dan permukaan bebas goresan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontras komposisi C = |η_2 − η_1| / η_2; kriteria Rose (SNR ≥ 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai η untuk kedua fasa lalu nilai C. Jika C sangat kecil (di bawah 5%), naikkan arus berkas I_b atau lakukan rata-rata frame agar kriteria Rose terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membedakan besi (Z = 26, η ≈ 0,28) dengan tembaga (Z = 29, η ≈ 0,30) memberi kontras hanya ~6,7%, sedangkan besi dengan oksida aluminium (Z_eff ≈ 10,6, η ≈ 0,12) memberi kontras besar ~57% [S1]. Latihan: sebutkan mengapa partikel Cu sangat sulit langsung dibedakan dari matriks Fe di mode BSE cepat (selisih Z kecil sehingga perlu integrasi sinyal lebih lama atau bantuan EDS).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan segmentasi gambar lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontras BSE dengan survei cepat pra-EDS pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih target titik EDS hanya dari satu perbedaan kecerahan tipis tanpa menguji spektrum kontrol.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Aplikasi Mode SE vs BSE Secara Berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekuatan penggabungan foto SE dan BSE pada koordinat yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pasangan citra SE-BSE untuk membedakan lubang/pori dari inklusi ber-Z rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Pori kosong dan inklusi berunsur ringan (seperti oksida Al_2O_3 atau pengotor karbon) keduanya tampak gelap pada citra BSE. Dengan membandingkan foto SE pada posisi yang persis sama, pori memperlihatkan kedalaman tepi cekung terang (edge effect), sedangkan inklusi datar memperlihatkan pengisi padat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Split-screen SE/BSE; korelasi lokasi sama (co-registered imaging).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu rekam pasangan SE dan BSE pada FOV serta WD identik saat menginspeksi spesimen poles yang mengandung bintik hitam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bintik hitam bulat pada penampang las baja tampak serupa di BSE; di mode SE ternyata satu bintik adalah lubang gas (gas porosity) dengan dinding dalam berbayang, sedangkan bintik lainnya adalah terak silika padat [S1]. Latihan: sebutkan perbedaan tampilan serpihan perak (Z = 47) tipis di atas tembaga (Z = 29) antara mode SE dan BSE (di BSE langsung terlihat terang mencolok meski tipis datar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencampuran saluran warna palsu artistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi praktik baku inspeksi inklusi pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil gambar SE dan BSE pada perbesaran atau fokus sedikit berbeda sehingga gagal dicocokkan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kotoran, Pori, dan Topografi pada Sinyal BSE</h3></summary>
  <p><strong>Catatan:</strong> Mengenali potensi salah tafsir akibat goresan poles atau bayangan partikel tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi artefak bayangan (shadowing) pada citra BSE di sekitar partikel timbul.</p>
  <h4>Poin bahasan</h4>
  <p>Walaupun detektor BSE berada di atas sampel, partikel menonjol yang tinggi dapat menghalangi sebagian elektron pantul dari dasar lembah mencapai cincin detektor (shadowing). Efek ini menciptakan lingkaran gelap di sekitar partikel yang sering disangka zona deplesi unsur [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Shadowing; relief poles; edge darkening.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang setiap area gelap tipis yang melingkari partikel timbul dengan memutar panggung spesimen atau membandingkan foto SE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lapisan keramik semprot termal berpori kasar, cekungan dalam selalu terlihat hitam di BSE meski komposisinya identik dengan dataran di atasnya karena elektron pantul terserap dinding pori [S1]. Latihan: sebutkan cara sederhana membedakan artefak bayangan dari perbedaan komposisi nyata (memverifikasi menggunakan garis pindai/titik EDS atau memutar sampel 180°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi bayangan berbasis tomografi.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut pada katalog artefak menyeluruh di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya korosi batas butir kimia hanya dari garis gelap parit hasil etsa dalam di citra BSE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Preparasi Spesimen untuk SEM, TEM, dan AFM</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik mounting, pelapisan konduktif, pembersihan, serta ringkasan penipisan sampel khusus TEM dan fiksasi AFM.</p>
  <details>
  <summary><h3>A. Penanganan, Pembersihan, dan Mounting Spesimen SEM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur penyiapan sampel agar bebas kontaminasi minyak, stabil mekanis, dan terhubung listrik ke stub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih media perekat konduktif (pita karbon, pasta perak) untuk spesimen padat maupun serbuk.</p>
  <h4>Poin bahasan</h4>
  <p>Spesimen SEM harus bersih dari lemak/air (menggunakan ultrasonik aseton atau etanol diikuti pengeringan udara bersih) serta dipasang kokoh di stub aluminium agar tidak bergeser atau menimbulkan outgassing di ruang vakum [S1]. Jalur konduktif ke stub sangat penting agar muatan elektron dapat mengalir ke ground.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stub aluminium; double-sided carbon tape; silver paste; outgassing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sampel padat kecil, oleskan sedikit pasta perak/karbon di sambungan tepi agar hambatan listrik ke stub serendah mungkin; untuk sampel serbuk, sebar sangat tipis di atas pita karbon dan tiup sisa lepas dengan gas kering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sampel patahan baja yang hanya diletakkan di atas pita karbon berisiko miring atau charging di titik tinggi; menambahkan jembatan cat perak konduktif ke stub menstabilkan citra SE pada 20 kV [S1]. Latihan: sebutkan bahaya utama menyemprot sisa serbuk longgar tidak bersih sebelum masuk SEM (serbuk tersedot pompa vakum atau merusak detektor/aperture).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas resep etsa metalografi kimia optik (Buku 50).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat operasional sebelum Bab 4–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyentuh spesimen SEM dengan tangan telanjang setelah dicuci aseton.</p>
  </details>
  <details>
  <summary><h3>B. Penampang Lintang (Cross-Section) untuk Lapisan dan Inklusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip pemotongan dan pemolesan penampang agar sudut antarmuka lurus tanpa pembulatan tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah efek edge rounding saat menyiapkan spesimen lapisan tipis untuk pengukuran ketebalan SEM/EDS.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran ketebalan lapisan (seperti pelapis nikel atau PVD) menuntut penampang tegak lurus (90°) tanpa pembulatan tepi (edge rounding) atau celah resin [S1]. Pemotongan berkecepatan rendah diikuti resin keras berfiller atau pelapis pelindung membantu mempertahankan tepi tajam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-section; edge rounding; mounting resin konduktif; sudut potong θ_cut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pemotongan menyimpang sebesar sudut φ dari tegak lurus, ketebalan terbaca t_meas = t_true / cos(φ). Pastikan posisi miring tegak lurus saat memotong dan memasang di klip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lapisan tebal sebenarnya 10,0 μm tetapi sampel terpotong miring φ = 30°, ketebalan semu yang terukur di SEM adalah 10,0 / cos(30°) ≈ 11,55 μm — meleset +15,5% [S1]. Latihan: hitung galat ketebalan semu bila deviasi sudut sebesar 10° (1 / cos 10° ≈ 1,015, galat +1,5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail mesin poles otomatis (Buku 50).</p>
  <h4>Keterkaitan</h4>
  <p>Kritis untuk studi kasus lapisan di Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur ketebalan lapisan tanpa memastikan spesimen berdiri tepat tegak lurus terhadap sumbu berkas.</p>
  </details>
  <details>
  <summary><h3>C. Pelapisan Konduktif (Sputter Coating &amp; Carbon Evaporation)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lapisan Au/Pt/Pd terhadap karbon dari sisi ukuran butir dan gangguan puncak EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bahan pelapis konduktif yang tidak menutupi informasi topografi nano maupun puncak sinar-X.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel non-konduktif (keramik, polimer, oksida tebal) memerlukan lapisan konduktif tipis 5–20 nm. Emas (Au) mudah disemprot tetapi memiliki butiran kasar dan puncak EDS Mα (2,12 keV) yang bertumpang tindih dengan unsur P/S/Zr; sementara karbon (C) bebas artefak butiran kasar dan tidak menutupi puncak logam berat [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sputter coating; carbon coater; ketebalan lapisan t_c (nm); interferensi puncak EDS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Au-Pd atau Pt ultra-tipis (2–5 nm) hanya untuk pencitraan SE nano murni; gunakan evaporasi karbon (~10 nm) bila spesimen akan dianalisis komposisinya dengan EDS [S1] [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel keramik sulfat atau baja dengan inklusi MnS, pelapisan emas menyebabkan puncak Au Mα (2,12 keV) menimpa puncak S Kα (2,31 keV) sehingga mengacaukan identifikasi sulfida [S1]. Latihan: sebutkan dampak buruk pelapisan Au terlalu tebal (50 nm) terhadap fitur retak nano selebar 10 nm (retak tertutup oleh lapisan emas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik metallisasi mikroelektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi solusi charging pada Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak Au atau Pt dari proses coating berasal dari komposisi asli paduan sampel.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Preparasi Spesimen TEM: Penipisan Foil &amp; FIB</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran ringkas mengapa spesimen TEM harus transparan elektron (di bawah 100 nm) dan metode pembuatannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga metode penipisan utama spesimen TEM logam dan semikonduktor.</p>
  <h4>Poin bahasan</h4>
  <p>Agar berkas elektron TEM (80–300 kV) dapat menembus spesimen tanpa hamburan ganda berlebih, ketebalan ideal berada di kisaran 20–100 nm (semakin tipis untuk HRTEM) [S2]. Metode penipisan utama meliputi electropolishing (logam), ion milling (keramik/multilapis), serta Focused Ion Beam (FIB) untuk area lokal spesifik [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan transparan elektron (nm); electropolishing; ion milling; FIB lift-out.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode: suspensi nanopartikel diteteskan ke grid Cu berlapis karbon; logam masif memakai twin-jet electropolishing; antarmuka spesifik (misal satu lapisan oksida) diekstrak dengan FIB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengekstrak satu retak mikro selebar 50 nm tepat di bawah permukaan bantalan gagal tidak mungkin dilakukan dengan electropolishing acak; metode FIB lift-out memungkinkan pemotongan lamella TEM tepat di lokasi target [S2]. Latihan: sebutkan satu risiko utama penggunaan ion Ga⁺ pada FIB (penanaman ion galium dan amorfisasi tipis permukaan lamella).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci protokol operasional mesin FIB atau resep elektrolit berbahaya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar praktis untuk pengantar TEM pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasukkan sampel padat masif setebal milimeter langsung ke holder TEM.</p>
  </details>
  <details>
  <summary><h3>E. Preparasi Sampel AFM: Kebersihan dan Kekakuan Dudukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat dasar fiksasi sampel datar untuk pemindaian probe mekanis AFM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan substrat datar yang bebas debu agar ujung tip AFM tidak patah atau menyeret partikel.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari SEM, AFM tidak mewajibkan sampel konduktif maupun vakum; namun sampel wajib terpasang sangat kaku pada puck logam/kaca dan bebas partikel longgar besar karena gaya geser tip dapat menyeret kotoran tersebut melintasi seluruh gambar [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Magnetic puck; mica/silicon wafer substrate; kebersihan partikulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan fiksasi mekanis atau perekat keras tipis pada substrat datar (seperti mika yang baru dikelupas atau wafer Si), lalu tiup debu dengan nitrogen murni sebelum dipasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Partikel debu tunggal berukuran 2 μm di atas wafer silikon datar dapat menempel ke tip silikon berjari-jari 10 nm, langsung merusak ketajaman citra dan menciptakan artefak tip ganda [S4]. Latihan: sebutkan keuntungan besar AFM dibanding SEM untuk sampel polimer lunak basah (tidak perlu pelapisan logam maupun vakum tinggi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsionalisasi kimia ujung tip untuk bio-AFM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar praktis untuk Bab 13 tentang AFM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan sampel tipis memakai pita lunak elastis yang ikut bergetar saat pemindaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Kerja Energy-Dispersive Spectroscopy (EDS)</h2></summary>
<p><strong>Catatan:</strong> Membahas fisika emisi sinar-X karakteristik, detektor Silicon Drift Detector (SDD), resolusi energi, dan optimasi akuisisi.</p>
  <details>
  <summary><h3>A. Emisi Sinar-X Karakteristik (K, L, M) dan Hukum Moseley</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transisi kulit elektron atom yang menghasilkan sidik jari energi khas tiap unsur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kode garis Kα, Lα, dan Mα serta memperkirakan urutan energinya menurut nomor atom Z.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika elektron primer melontarkan elektron kulit dalam (misal kulit K), kekosongan tersebut diisi elektron dari kulit luar (misal L → K menghasilkan sinar-X Kα). Energi foton ini khas untuk setiap nomor atom Z sesuai hukum Moseley: √E ∝ (Z − σ) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis Kα, Kβ, Lα, Mα; energi eksitasi kritis E_c (keV); hukum Moseley.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memunculkan puncak yang akurat, pastikan tegangan berkas E_0 memenuhi rasio overvoltage U = E_0 / E_c ≥ 2 (minimal 1,5–2) agar cacah sinar-X cukup tinggi [S1] [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Besi memiliki energi eksitasi kritis kulit K sebesar E_c = 7,11 keV dengan garis Kα di 6,40 keV. Jika SEM dioperasikan pada 5 kV (U di bawah 1), puncak Fe Kα <strong>tidak akan muncul sama sekali</strong>; hanya Fe Lα di 0,70 keV yang terlihat [S1]. Latihan: hitung tegangan berkas minimum ideal untuk mengeksitasi Ti Kα (E_c ≈ 4,97 keV; ideal E_0 ≥ 10 kV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi WDS (Wavelength-Dispersive Spectroscopy) resolusi ultra-tinggi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar untuk memahami tumpang tindih puncak pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan baja tidak mengandung kromium atau besi hanya karena beroperasi pada tegangan terlalu rendah (5 kV).</p>
  </details>
  <details>
  <summary><h3>B. Detektor Silicon Drift Detector (SDD) dan Resolusi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan keunggulan detektor SDD modern dibanding detektor Si(Li) generasi lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengartikan nilai resolusi energi FWHM pada puncak Mn Kα (5,89 keV).</p>
  <h4>Poin bahasan</h4>
  <p>Silicon Drift Detector (SDD) modern mengumpulkan awan muatan elektron secara cepat menuju anoda sangat kecil, sehingga mampu bekerja tanpa pendingin nitrogen cair (memakai pendingin Peltier) dan menangani laju cacah puluhan hingga ratusan ribu cps [S1]. Resolusi energi diukur dari lebar setengah puncak (FWHM) garis Mn Kα (5,89 keV), lazimnya ~125–135 eV [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SDD; FWHM (Full Width at Half Maximum, eV); cps (counts per second); shaping time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan shaping time lebih panjang untuk resolusi puncak tajam (mengurai tumpang tindih), atau shaping time lebih pendek untuk laju cacah peta cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena FWHM detektor SDD ~130 eV sedangkan perbedaan energi puncak Ti Kα (4,51 keV) dan V Kα (4,95 keV) ~440 eV, keduanya dapat dipisahkan cukup baik; namun S Kα (2,31 keV) dan Mo Lα (2,29 keV) hanya berselisih ~20 eV sehingga bertumpang tindih sempurna di EDS [S1]. Latihan: sebutkan batas fisik utama EDS dibanding WDS (resolusi energi EDS ~130 eV jauh lebih lebar dibanding WDS ~5–10 eV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perakitan kriostat Si(Li) lama.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kemampuan pemisahan puncak pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spektrum EDS standar untuk membedakan pasti dua puncak yang terpisah kurang dari 30 eV tanpa verifikasi tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Geometri Take-Off Angle dan Pengaruh Kekasaran Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sudut lepas sinar-X menuju jendela detektor dan bahaya bayangan permukaan kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan spesimen berada pada WD analitis tepat agar jalur sinar-X tidak terhalang.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap sistem SEM-EDS dirancang dengan working distance (WD) analitis optimal (biasanya 8–15 mm) sehingga berkas jatuh tepat di persilangan sumbu detektor dengan sudut take-off angle ψ baku (~30°–35°) [S1] [S3]. Jika permukaan miring tak terduga atau terlalu kasar, foton berenergi rendah terserap dinding permukaan sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Take-off angle ψ (derajat); analytic WD (mm); X-ray absorption shadowing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu posisikan permukaan sampel pada WD analitis kalibrasi pabrik sebelum menjalankan analisis EDS kuantitatif [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada permukaan patah cekung menghadap menjauh dari detektor EDS, unsur ringan seperti O (0,52 keV) dan C (0,28 keV) terserap hampir habis sehingga komposisi oksida terlihat jauh lebih rendah dari sebenarnya [S1]. Latihan: sebutkan salah satu alasan mengapa permukaan patah kasar tidak cocok untuk analisis kuantitatif persentase berat presisi (lintasan serapan sinar-X tidak diketahui pasti).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma rekonstruksi tomografi sinar-X.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk Bab 17.C tentang analisis permukaan patah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengukuran EDS pada WD 4 mm saat geometri detektor dikalibrasi untuk WD 10 mm.</p>
  </details>
  <details>
  <summary><h3>D. Live Time, Real Time, Dead Time, dan Laju Cacah Optimal</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi waktu aktif pemrosesan sinyal agar tidak terjadi kehilangan cacah atau sum peak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dead time dan mengatur arus berkas agar berada pada rentang kerja optimal detektor.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika foton sinar-X tiba saat prosesor pulsa masih sibuk menghitung foton sebelumnya, sistem mengabaikan foton baru tersebut (dead time) [S3]. Persentase dead time ditentukan oleh DT = (Real Time − Live Time) / Real Time × 100%, dengan rentang kerja lazim SDD ~10–40% (atau mengikuti spesifikasi vendor) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Real time (s); live time (s); dead time DT (%); pile-up / sum peak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung DT = (RT − LT) / RT × 100%. Jika DT melampaui ~50% dan mulai muncul sum peak, turunkan arus berkas atau perpendek shaping time.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika operator merekam spektrum selama Real Time = 100 detik dan sistem mencatat Live Time = 72 detik, maka DT = (100 − 72) / 100 × 100% = 28% (rentang sehat untuk akuisisi cepat dan akurat) [S3]. Latihan: hitung DT bila RT = 60 s dan LT = 30 s (50%, mulai terlalu tinggi — sebaiknya arus berkas diturunkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pulse pile-up rejection elektronik internal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib protokol akuisisi pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur arus berkas maksimal hingga DT mencapai 80–90% dengan anggapan akan mendapat data lebih cepat.</p>
  </details>
  <details>
  <summary><h3>E. Volume Interaksi EDS dan Batas Resolusi Spasial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan resolusi citra SE (~nm) terhadap volume asal sinyal sinar-X (~μm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan ukuran fitur minimum yang masih bebas gangguan sinyal matriks sekitarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Meskipun citra SEM tampak tajam pada skala nanometer, sinar-X karakteristik yang digunakan EDS terpancar dari sebagian besar volume interaksi (biasanya 0,5–2 μm pada 20 kV untuk baja) [S1]. Akibatnya, menembak partikel berdiameter 200 nm di atas matriks baja pada 20 kV akan turut memunculkan puncak besi kuat dari sekitarnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spatial resolution EDS; lateral excitation spread; sinyal matriks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan diameter fitur d_fitur dengan jangkauan R_KO (Bab 3.A): jika d_fitur jauh lebih kecil daripada R_KO, gunakan kV lebih rendah (misal 5–8 kV untuk garis L/K energi rendah) atau konfirmasi dengan TEM-EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menembak presipitat TiC selebar 300 nm di dalam baja tahan karat pada 20 kV menghasilkan spektrum campuran Ti, C, ditambah Fe, Cr, dan Ni yang berasal dari matriks tepat di bawah dan samping partikel [S1]. Latihan: sebutkan strategi paling sederhana di SEM untuk mengurangi proporsi sinyal substrat saat menganalisis inklusi tipis (menurunkan kV hingga cukup sedikit di atas E_c puncak unsur yang dicari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo CASINO langkah demi langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir komposisi inklusi halus pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kadar Fe 70% di dalam inklusi oksida kecil seolah-olah inklusi tersebut kaya besi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi Akuisisi EDS: Titik, Line Scan, dan Mapping</h2></summary>
<p><strong>Catatan:</strong> Mengatur dan menafsirkan tiga mode utama pengumpulan data unsur beserta koreksi tumpang tindih spektrum.</p>
  <details>
  <summary><h3>A. Analisis Titik (Point &amp; Area ID) dan Statistik Cacah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan memakai pemindaian kotak area kecil vs titik tunggal untuk komposisi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan baku Poisson √N untuk menilai keandalan statistik sebuah puncak unsur.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis titik cocok untuk inklusi atau fasa homogen diskret, sedangkan pemindaian area kotak lebih representatif untuk fasa agak heterogen atau mengurangi kontaminasi titik tunggal [S1]. Jumlah cacah foton N mematuhi statistik Poisson sehingga ketidakpastian relatifnya sebesar 1 / √N [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Point ID; area scan; cacah foton N; ketidakpastian relatif √N / N = 1 / √N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memverifikasi unsur minor dengan presisi relatif ≤ 5%, pastikan puncak bersih memiliki cacah cukup: N ≥ (1 / 0,05)² = 400 cacah di atas background.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah puncak nikel hanya mencatat N = 25 cacah bersih, simpangan baku Poissonnya ±5 cacah (ketidakpastian relatif ±20%); jika akuisisi diperpanjang hingga N = 2.500 cacah, ketidakpastian turun tajam menjadi ±2% [S1]. Latihan: hitung ketidakpastian relatif jika puncak hanya berisi 100 cacah bersih (±10%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan batas deteksi trace element tingkat ppm (ranah ICP/EPMA).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari interpretasi kuantitatif pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kesimpulan keberadaan unsur minor hanya dari tonjolan kecil 10–20 cacah di atas derau latar.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Garis (Line Scan) untuk Gradien Difusi dan Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik pemindaian satu dimensi melintasi antarmuka lapisan atau batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah titik, panjang garis, dan dwell time per titik sesuai lebar antarmuka target.</p>
  <h4>Poin bahasan</h4>
  <p>Line scan merekam profil intensitas atau konsentrasi unsur sepanjang satu lintasan garis, sangat efektif untuk memeriksa tebal lapisan, zona difusi, atau korosi batas butir [S1]. Jarak antar titik tidak boleh lebih lebar daripada sepertiga ukuran fitur transisi yang ingin diamati.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Step size Δx (μm); dwell time per titik; profil gradien; konvolusi volume interaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan step size ≤ lebar zona transisi / 3. Ingat bahwa profil tajam ideal akan tampak sedikit miring/landai karena lebar volume interaksi sinar-X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lapisan oksida tajam setebal 2,0 μm di atas baja bila dipindai dengan garis 20 μm dan 100 titik memiliki Δx = 0,2 μm/titik; namun profil O-Fe di tepi tetap tampak sedikit landai selebar ~0,5–1 μm akibat volume interaksi 15 kV [S1]. Latihan: hitung step size bila garis panjang 30 μm dibagi menjadi 60 titik (0,5 μm/titik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan matematis koefisien difusi Fick.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan analisis ketebalan lapisan pada Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan terjadi difusi kimia dalam sebesar 1 μm pada lapisan tajam padahal itu hanya efek pelebaran berkas kV tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Unsur (Elemental Mapping) dan Resiko Derau</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan distribusi spasial dua dimensi unsur dan cara menghindari warna semu dari bremsstrahlung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peta intensitas mentah (raw counts) dari peta terkoreksi latar (net/deconvolved map).</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan EDS menyimpan satu spektrum penuh di tiap piksel (hypermap) sehingga memungkinkan pengolahan pasca-akuisisi [S1]. Peta intensitas mentah (ROI window) sering menyesatkan karena bagian ber-Z tinggi menghasilkan latar bremsstrahlung lebih terang yang tampak seperti 'kehadiran' unsur ringan palsu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hypermap/spectral imaging; ROI raw map vs net/quantified map; matriks piksel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu aktifkan dekonvolusi dan pengurangan latar belakang (background subtraction) sebelum mempresentasikan peta unsur, terutama jika terdapat perbedaan Z tajam antar fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada komposit WC-Co, wilayah butiran tungsten berat memiliki latar bremsstrahlung jauh lebih tinggi sehingga peta ROI mentah unsur oksigen kerap ikut menyala terang padahal sebenarnya tidak ada oksida [S1]. Latihan: sebutkan mengapa peningkatan resolusi peta dari 128×128 ke 512×512 tanpa menambah waktu menyebabkan gambar makin berbintik (jumlah piksel naik 16× sehingga cacah per piksel turun ke 1/16).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik PCA/multivariate statistical analysis otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik visual pada Bab 17.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan peta warna palsu yang diperhalus filter Gaussian tanpa mencantumkan peta SE/BSE pendamping.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi Puncak Tumpang Tindih (Peak Overlap) Umum</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pasangan garis sinar-X yang sering menipu perangkat lunak auto-ID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pasangan tumpang tindih klasik di teknik mesin seperti S-Mo, Ti-Ba, dan Si-W.</p>
  <h4>Poin bahasan</h4>
  <p>Resolusi energi SDD (~130 eV) tidak mampu memisahkan secara visual garis yang berselisih di bawah ~50 eV. Auto-ID perangkat lunak kerap salah memilih unsur yang sebenarnya tidak ada pada material tersebut apabila pengguna tidak memeriksa garis keluarga kedua (seperti Kβ atau Lβ) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peak overlap; auto-ID error; family line check (Kα/Kβ, Lα/Lβ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu seluruh garis keluarga: bila menduga Mo (Lα 2,29 keV), konfirmasi garis Mo Kα di 17,48 keV (bila E_0 cukup) atau konteks sejarah paduan; jika tidak muncul, pertimbangkan S Kα (2,31 keV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada keramik atau lapisan elektronik yang mengandung barium dan titanium, puncak Ti Kα (4,51 keV) dan Ba Lα (4,47 keV) hanya berselisih ~40 eV sehingga bertumpang tindih di EDS standar; konfirmasi garis keluarga lain (misalnya Ti Kβ 4,93 keV atau Ba Lβ 4,83 keV) maupun konteks formulasi material diperlukan [S1]. Latihan: sebutkan pasangan tumpang tindih klasik antara silikon dan tungsten pada baja perkakas atau pelapis (Si Kα 1,74 keV berdekatan dengan W Mα 1,77 keV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tabel lengkap seluruh 100 unsur periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi validasi spektrum pada Bab 9 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai bulat-bulat daftar label unsur auto-ID tanpa memverifikasi kecocokan garis energi kedua.</p>
  </details>
  <details>
  <summary><h3>E. Escape Peak, Sum Peak, dan Batas Deteksi Unsur Ringan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali puncak artefak elektronik detektor dan kendala analisis unsur Z rendah (B, C, N, O).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi posisi energi escape peak (E − 1,74 keV) dan sum peak (2·E).</p>
  <h4>Poin bahasan</h4>
  <p>Sebagian foton sinar-X dapat mengeksitasi atom silikon di dalam kristal SDD sehingga foton yang keluar kehilangan 1,74 keV (Si Kα), memunculkan <strong>escape peak</strong> palsu di posisi E − 1,74 keV [S1]. Selain itu dua foton yang tiba bersamaan menghasilkan <strong>sum peak</strong> pada 2·E (terutama pada laju cacah/dead time tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Escape peak (E − 1,74 keV); sum peak (2·E); unsur ringan (Z ≤ 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika muncul puncak aneh kecil di sebelah kiri puncak utama sangat kuat, hitung selisih energinya: jika ≈ 1,74 keV → escape peak Si; jika berada tepat di 2× energi puncak utama → sum peak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada analisis aluminium atau besi sangat pekat, puncak Fe Kα (6,40 keV) yang kuat dapat memunculkan escape peak di 6,40 − 1,74 = 4,66 keV (sering disalahartikan sebagai Ti Kα di 4,51 keV!) serta sum peak di 12,80 keV [S1]. Latihan: hitung posisi energi sum peak dari puncak Al Kα di 1,49 keV (2,98 keV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi windowless khusus lithium/berilium.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan katalog artefak di Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan adanya unsur titanium jejak pada baja karbon murni akibat tidak mengenali escape peak Fe Kα.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kuantifikasi EDS, Koreksi ZAF, dan Pelaporan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan konsep k-ratio, koreksi matriks ZAF/φ(ρz), analisis standardless vs terstandar, dan keterbatasannya.</p>
  <details>
  <summary><h3>A. Konsep k-Ratio dan Koreksi Matriks ZAF / φ(ρz)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa perbandingan intensitas mentah tidak langsung sama dengan persen berat komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti faktor koreksi Z (nomor atom), A (serapan), dan F (fluoresensi).</p>
  <h4>Poin bahasan</h4>
  <p>Dalam kuantifikasi EDS menurut ASTM E1508, rasio intensitas sampel terhadap standar murni disebut <strong>k-ratio</strong> [S3]. Namun k-ratio tidak langsung sama dengan fraksi massa karena perbedaan daya henti dan hamburan balik elektron (Z), penyerapan foton di dalam spesimen (A), serta fluoresensi sekunder antar unsur (F) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k-ratio = I_unknown / I_std; C_i = k_i · Z · A · F (konsep); koreksi φ(ρz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perangkat lunak kuantifikasi berbasis standar (atau model φ(ρz) modern) yang memperhitungkan tegangan E_0 dan take-off angle ψ yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada paduan Fe-Cr (baja tahan karat), sinar-X Fe Kα (6,40 keV) memiliki energi sedikit di atas tepi serapan Cr K (5,99 keV) sehingga sebagian foton Fe memicu fluoresensi sekunder Cr, menaikkan cacah Cr melampaui proporsi massa aslinya jika tidak dikoreksi faktor F [S1] [S3]. Latihan: sebutkan faktor koreksi yang paling dominan memengaruhi foton energi rendah seperti O Kα (0,52 keV) (faktor A/absorption).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan integral distribusi kedalaman ionisasi φ(ρz).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan ketelitian pelaporan angka pada Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tinggi puncak spektrum langsung sebagai persen berat unsur tanpa koreksi matriks.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Standardless vs Dengan Standar Terkalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan analisis standardless terhadap ketepatan metode standar baku ASTM E1508.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pendekatan standardless atau berbasis standar sesuai tingkat akurasi yang dituntut.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis <em>standardless</em> menghitung intensitas teoretis secara matematis dan langsung menormalisasi total menjadi 100%, sehingga sangat cepat untuk identifikasi kualitatif/semi-kuantitatif [S1] [S3]. Namun normalisasi paksa menyembunyikan galat pengukuran (misal unsur ringan yang terlewat). Pengukuran terstandar menggunakan arus berkas stabil dan standar murni terukur memberi hasil total mentah (analytical total) sebagai uji kualitas [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standardless normalization (100%); analytical total (98–102 wt%); standar internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk verifikasi klaim spesifikasi atau sengketa hukum kegagalan, gunakan analisis terstandar sesuai ASTM E1508 dan laporkan total analitis sebelum normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika spesimen oksida besi (Fe_2O_3) dianalisis <em>standardless</em> dengan menonaktifkan oksigen, sistem akan memaksa total Fe menjadi 100% sehingga tampak seperti baja murni. Pada mode terstandar tak dinormalisasi, total analitis hanya ~70% — langsung memperingatkan analis bahwa ada unsur tak terukur (oksigen) [S3]. Latihan: sebutkan rentang wajar analytical total analisis terstandar yang sehat (sekitar 98–102 wt%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi material acuan CRM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol mutu data di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalisasi hasil EDS sampel berpori atau teroksidasi menjadi 100% lalu menyebut angkanya 'sangat akurat'.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan Kuantifikasi Unsur Ringan (C, N, O)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber galat besar pada oksigen dan karbon akibat serapan tinggi dan kontaminasi permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kadar karbon hasil EDS SEM tidak boleh dipakai menentukan grade baja.</p>
  <h4>Poin bahasan</h4>
  <p>Sinar-X unsur ringan (C Kα 0,28 keV; O Kα 0,52 keV) sangat mudah terserap oleh kontaminasi hidrokarbon permukaan, lapisan oksida alami, dan jendela detektor [S1]. Oleh sebab itu ketidakpastian relatif karbon/oksigen di EDS jauh lebih besar daripada unsur logam transisi, sehingga tidak dapat membedakan baja 0,2% C vs 0,4% C [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mass absorption coefficient; kontaminasi karbon; batas deteksi (MDL ~0,1–0,5 wt% unsur berat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan EDS untuk memverifikasi adanya oksida/karbida secara kualitatif atau rasio kasar; serahkan kuantifikasi kadar C, S, O presisi grade baja kepada metode kimia bulk (Buku 55).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja tahan karat 304L (C ≤ 0,03 wt%) yang terpapar uap hidrokarbon vakum dapat menunjukkan puncak karbon setara 2–5 wt% di EDS SEM — sangat menyesatkan bila dilaporkan sebagai grade baja [S1]. Latihan: sebutkan mengapa perbedaan antara 304L dan 304 tidak dapat ditetapkan memakai SEM-EDS (kadar C jauh di bawah batas keandalan dan tertutup kontaminasi permukaan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode OES/combustion analysis (Buku 55).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara Buku 51 dan Buku 55.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka kadar karbon 0,183 wt% dengan tiga desimal dari spektrum EDS <em>standardless</em>.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Persen Berat (wt%) ke Persen Atom (at%) untuk Stoikiometri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio atom untuk menguji apakah suatu fasa cocok dengan rumus kimia (misal Al_2O_3 atau TiN).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah data wt% menjadi at% dan mengecek rasio stoikiometri inklusi.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk membandingkan temuan EDS dengan rumus kimia senyawa (stoikiometri), persen berat (wt%) wajib dikonversi ke persen atom (at%) dengan membagi terhadap massa atom relatif (Ar) masing-masing unsur [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi atom X_i = (wt%_i / Ar_i) / Σ (wt%_j / Ar_j) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi setiap wt% unsur dengan Ar-nya untuk mendapat mol relatif, jumlahkan seluruh mol relatif, lalu bagi masing-masing terhadap totalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah inklusi menghasilkan EDS 52,9 wt% Al (Ar = 26,98) dan 47,1 wt% O (Ar = 16,00). Mol relatif Al = 52,9 / 26,98 ≈ 1,96; mol relatif O = 47,1 / 16,00 ≈ 2,94. Rasio O/Al = 2,94 / 1,96 = 1,50 → at% Al 40% dan O 60%, tepat sesuai Al_2O_3 [S1]. Latihan: hitung rasio atom kasar untuk senyawa 77,4 wt% Fe (Ar 55,85) dan 22,6 wt% O (Ar 16,00) (Fe ≈ 1,39 mol; O ≈ 1,41 mol → rasio ~1:1, cocok FeO).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi fasa kristal dengan difraksi elektron atau XRD (Buku 55).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur wajib studi kasus identifikasi inklusi di Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung rasio persen berat (53:47) dengan indeks rumus kimia Al_2O_3 (2:3).</p>
  </details>
  <details>
  <summary><h3>E. Angka Penting, Ketidakpastian, dan Standar Pelaporan EDS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tata cara penulisan hasil EDS agar jujur terhadap batas ketelitian fisika instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil EDS lengkap dengan tegangan pemercepat, jumlah desimal wajar, dan kondisi sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Melaporkan hasil EDS dengan terlalu banyak desimal (misal 18,437 wt% Cr) memberikan kesan ketelitian palsu [S3]. Sesuai praktik terbaik ASTM E1508, nyatakan kondisi operasi (kV, WD, metode koreksi, apakah dinormalisasi/standardless, serta ketidakpastian) dan batasi ketelitian umumnya pada satu desimal atau angka bulat untuk unsur minor [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Significant figures; metadata akuisisi; pernyataan metode (standardless vs standard-based).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu 5 elemen metadata pada tabel/laporan EDS: (1) tegangan kV, (2) jenis mode (titik/area/line), (3) metode koreksi/normalisasi, (4) status pelapisan konduktif, dan (5) catatan batas deteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menulis 'Fe: 69,482%, Cr: 18,214%, Ni: 8,304%', laporan yang jujur secara ilmiah menuliskan 'Fe 69,5 ± 0,7 wt%, Cr 18,2 ± 0,4 wt%, Ni 8,3 ± 0,3 wt% (EDS 20 kV, area, standardless, dinormalisasi)' [S3]. Latihan: sebutkan satu item metadata penting bila sampel keramik dilapisi karbon 10 nm (cantumkan bahwa lapisan C berasal dari preparasi sehingga puncak C dieksklusikan dari interpretasi substrat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format pelaporan akreditasi ISO/IEC 17025 secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format baku penyajian laporan akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan tabel persen komposisi EDS tanpa mencantumkan tegangan kV dan lokasi titik uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kalibrasi, Standar Acuan, dan Kontrol Mutu SEM-EDS</h2></summary>
<p><strong>Catatan:</strong> Menjamin keakuratan perbesaran, fokus resolusi, serta kestabilan energi detektor sebelum analisis kritis.</p>
  <details>
  <summary><h3>A. Kalibrasi Perbesaran dan Skala Bar di SEM</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ketepatan pembacaan skala panjang menggunakan kisi standar (calibration grating).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor koreksi skala jika dimensi kisi standar terbaca melenceng dari nilai sertifikat.</p>
  <h4>Poin bahasan</h4>
  <p>Akurasi pengukuran lebar lapisan atau ukuran inklusi sangat bergantung pada kalibrasi perbesaran kolom dan Working Distance [S1]. Pemeriksaan berkala memakai kisi replika standar (misal pitch 0,463 μm atau 10 μm) memastikan penyimpangan tetap dalam batas toleransi laboratorium (lazim ≤ 1–2%) [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pitch standar p_cert (μm); pitch terukur p_meas (μm); faktor koreksi f = p_cert / p_meas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur minimal 10 jarak kisi sejajar sumbu X dan Y secara terpisah untuk mendeteksi distorsi aspek rasio (non-square pixels).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kisi bersertifikat p_cert = 10,00 μm terbaca pada citra sebagai p_meas = 10,25 μm (galat +2,5%), maka seluruh panjang garis sumbu tersebut dikalikan faktor f = 10,00 / 10,25 ≈ 0,976 sebelum kalibrasi ulang teknisi [S1]. Latihan: hitung galat persen jika p_cert = 2,00 μm dan terbaca p_meas = 1,94 μm (−3,0%, di luar toleransi ketat 2%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi metrologi nasional (KAN/NIST).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan validitas pengukuran lapisan pada Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur ketebalan lapisan presisi mikrometer tanpa pernah mengecek akurasi perbesaran pada sumbu X dan Y.</p>
  </details>
  <details>
  <summary><h3>B. Uji Resolusi dan Stigma Memakai Emas di Atas Karbon</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sampel standar Au-on-C atau Sn-on-C untuk menilai performa kolom SEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek keruncingan tepi nanopartikel emas sebagai tolok ukur resolusi harian.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel standar nanopartikel emas atau timah di atas substrat karbon datar memungkinkan evaluasi ketajaman probe dan astigmatisme [S1]. Celah antar partikel nanometer yang masih terpisah jelas menjadi indikator praktis kesiapan alat sebelum memotret sampel berharga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji celah (gap test); standar Au-on-C; ketajaman profil tepi (edge rise 20–80%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan pada perbesaran ≥ 50.000×, optimalkan stigmator X/Y, dan ukur lebar transisi terang-gelap tepi partikel (rise distance).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SEM FEG yang dinyatakan lolos spesifikasi resolusi mampu memisahkan celah di bawah 2 nm antar pulau emas pada 15–20 kV; jika terlihat lonjong satu arah, astigmatisme wajib disetel ulang [S1]. Latihan: sebutkan perbedaan penyebab antara citra kabur seragam segala arah (defokus/getaran/probe terlalu besar) dan citra lonjong memutar 90° saat melewati fokus (astigmatisme).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan Fourier Ring Correlation otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi optimasi fokus pada Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa resolusi SEM memakai permukaan sampel kotor penuh polimer lunak yang cepat mengalami charging.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Energi dan Resolusi Detektor EDS (Cu/Al Standard)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan posisi kanal energi puncak SDD tepat menggunakan sampel acuan tembaga atau aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi zero-offset (strobe peak) dan gain kalibrasi dari puncak Cu Kα dan Cu Lα.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor EDS harus selalu terkalibrasi secara energi agar tidak salah melabeli puncak (misal menggeser Fe ke Co). Puncak acuan standar adalah Cu Kα (8,04 keV) dan Cu Lα (0,93 keV) atau Al Kα (1,49 keV) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero peak (0 eV); gain calibration (eV/channel); Cu Kα (8,040 keV); Cu Lα (0,930 keV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam spektrum tembaga murni terpoles pada 20 kV: cek posisi puncak Cu Kα tepat berada pada 8,04 ± 0,01 keV dan Cu Lα tepat pada 0,93 ± 0,01 keV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pergeseran gain sebesar hanya +1% akan memindahkan puncak Fe Kα (6,40 keV) menjadi ~6,46 keV — cukup dekat untuk mengacaukan dekonvolusi otomatis pada paduan kompleks [S3]. Latihan: sebutkan mengapa kalibrasi dua titik (rendah seperti Cu Lα dan tinggi seperti Cu Kα) jauh lebih aman dibanding satu titik saja (memastikan zero-offset dan kemiringan/gain sama-sama benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur penggantian jendela ultra-thin detektor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutu untuk seluruh akuisisi Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan pergeseran puncak energi lebih dari 30 eV sebelum menjalankan auto-ID.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan Arus Berkas (Beam Current) dengan Faraday Cup</h3></summary>
  <p><strong>Catatan:</strong> Mengukur stabilitas arus berkas absolut menggunakan cawan Faraday sebelum analisis kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi Faraday cup dan pentingnya stabilitas arus pada analisis terstandar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada analisis kuantitatif berbasis standar sesuai ASTM E1508, arus berkas I_b harus diukur tepat sebelum dan sesudah akuisisi sampel menggunakan Faraday cup dan picoammeter [S3]. Perubahan drift arus melebihi ±1–2% akan menghasilkan rasio k-ratio yang melenceng [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faraday cup; picoammeter; drift arus berkas (%/jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan berkas ke lubang Faraday cup, catat arus awal I_1, rekam spektrum standar &amp; sampel, lalu catat arus akhir I_2; hitung drift = |I_2 − I_1| / I_1 × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus berkas awal I_1 = 1,00 nA dan turun menjadi I_2 = 0,94 nA dalam 1 jam (drift −6%), data k-ratio yang didapat wajib dinormalisasi ulang terhadap arus interpolasi atau diulangi [S3]. Latihan: sebutkan jenis sumber elektron yang paling sering mengalami sedikit penurunan arus bertahap dari waktu ke waktu (Cold FEG akibat adsorpsi gas mikro pada tip).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian kalibrasi picoammeter elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin reproduksibilitas standar pada Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan laju cacah detektor sebagai pengganti pengukuran arus berkas absolut.</p>
  </details>
  <details>
  <summary><h3>E. Buku Log Operasional dan Audit Kesiapan Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan riwayat vakum, filament hour, serta sampel terakhir untuk penelusuran masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun checklist pra-operasi yang menghemat waktu sesi SEM dan mencegah kerusakan ruang vakum.</p>
  <h4>Poin bahasan</h4>
  <p>Sesi mikroskopi di laboratorium bersama rentan terhadap kontaminasi silang dari sampel pengguna sebelumnya. Buku log yang mencatat tekanan vakum dasar, jam pakai filamen, jenis sampel terakhir, dan status kalibrasi mempercepat pelacakan gangguan [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Log book instrumen; filament hours; tekanan dasar (Pa); checklist pra-sesi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa 4 item sebelum memasukkan sampel: (1) tekanan ruang normal, (2) status suhu pendingin/Peltier SDD stabil, (3) riwayat sampel sebelumnya bebas bahan korosif/mudah menguap, dan (4) kalibrasi skala terbaru masih berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peningkatan mendadak tekanan vakum ruang dari 1×10⁻⁴ Pa ke 5×10⁻³ Pa setelah sampel polimer baru dimasukkan merupakan indikasi kuat adanya outgassing pelarut yang perlu dikeluarkan sebelum mengaktifkan filamen [S1]. Latihan: sebutkan satu dampak positif mencatat posisi WD kalibrasi terakhir di buku log (mempercepat pengecekan ulang jika muncul galat skala atau EDS).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen aset perangkat lunak LIMS laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian operasional SEM-EDS sebelum masuk ke pengantar TEM di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sampel lembap atau lem belum kering tanpa izin pengelola ruang vakum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengantar Transmission Electron Microscopy (TEM)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan arsitektur optik transmisi, interaksi elektron berenergi tinggi (80–300 kV), dan mode pencitraan dasar.</p>
  <details>
  <summary><h3>A. Perbedaan Mendasar Kolom TEM vs SEM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan berkas paralel transmisi terhadap berkas pemindai permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga perbedaan arsitektur utama antara SEM dan TEM.</p>
  <h4>Poin bahasan</h4>
  <p>Pada TEM, berkas elektron berenergi sangat tinggi (80–300 kV) menembus seluruh ketebalan sampel ultra-tipis (di bawah 100 nm) secara paralel/hampir paralel dan membentuk citra sekaligus melalui sistem lensa proyektor ke layar fosfor atau kamera CMOS [S2]. Ini berbeda dengan SEM yang memindai permukaan sampel masif titik demi titik [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan pemercepat TEM (80–300 kV); ketebalan sampel t (di bawah 100 nm); kamera CMOS/CCD; lensa proyektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan: bila pertanyaan menyangkut struktur dalam nanometer (dislokasi, presipitat koheren, bidang atom) → TEM; bila menyangkut permukaan luas/topografi → SEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_0 = 200 kV dengan koreksi relativistik, panjang gelombang elektron TEM hanya λ ≈ 0,00251 nm (2,51 pm), memungkinkan resolusi kisi kristal atom hingga di bawah 0,1 nm pada instrumen modern [S2]. Latihan: sebutkan alasan utama sampel baja padat 5 mm tidak dapat langsung diamati di dalam TEM (elektron 200 kV diserap habis jauh sebelum menembus ketebalan mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korektor aberasi sferis Cs tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan skala Bab 1.B menuju analisis struktur mikro Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TEM menghasilkan gambar 3D topografi permukaan dengan bayangan samping seperti SE SEM.</p>
  </details>
  <details>
  <summary><h3>B. Kontras Massa-Ketebalan (Mass-Thickness Contrast)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perbedaan Z dan ketebalan lokal memodulasi kecerahan citra TEM bright-field.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi wilayah mana yang tampak gelap atau terang pada citra TEM bright-field (BF).</p>
  <h4>Poin bahasan</h4>
  <p>Pada sampel amorf atau non-kristalin (dan dasar umum BF-TEM), daerah yang <strong>lebih tebal</strong> atau memiliki <strong>nomor atom Z lebih tinggi</strong> menghamburkan elektron lebih kuat ke luar aperture objektif sehingga tampak <strong>lebih gelap</strong> pada citra Bright-Field [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bright-Field (BF); aperture objektif; hamburan elastis sudut besar; kontras massa-ketebalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip praktis BF-TEM: intensitas transmisi menurun eksponensial terhadap produk ketebalan dan kerapatan hamburan: I ≈ I_0 · exp(−t / Λ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Partikel katalis platina (Z = 78) berukuran 5 nm yang tersebar di atas film karbon tipis (Z = 6) langsung tampak sebagai bintik hitam tajam di atas latar abu-abu terang pada citra BF-TEM [S2]. Latihan: jika dua titik sama-sama terbuat dari karbon amorf tetapi titik B dua kali lebih tebal daripada titik A, manakah yang tampak lebih gelap di BF-TEM (titik B).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan penampang lintang hamburan Rutherford diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar interpretasi awal sebelum kontras difraksi pada Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan area gelap pada kristal TEM selalu sebagai unsur berat padahal bisa jadi sekadar orientasi difraksi Bragg atau daerah lebih tebal.</p>
  </details>
  <details>
  <summary><h3>C. Kontras Difraksi: Bright-Field (BF) vs Dark-Field (DF)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemilihan berkas transmisi langsung vs berkas terdefleksi Bragg menggunakan aperture objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tujuan citra BF dan DF untuk memetakan fasa atau cacat kristal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada material kristalin (logam/keramik), elektron terdifraksi mengikuti hukum Bragg (2d·sin θ = nλ). Jika aperture objektif hanya meloloskan berkas langsung pusat, terbentuk citra <strong>Bright-Field (BF)</strong>; jika digeser untuk hanya meloloskan satu berkas terdifraksi tertentu, terbentuk citra <strong>Dark-Field (DF)</strong> di mana hanya kristal pada orientasi itu yang menyala terang [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Bragg 2d·sin θ = nλ; BF vs DF; aperture objektif; bidang orientasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mode DF untuk menyoroti presipitat halus atau sub-butir tertentu dengan kontras tinggi di atas latar belakang gelap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada paduan aluminium pengerasan presipitasi, citra DF dari titik difraksi presipitat langsung membuat seluruh nanopresipitat berorientasi seragam menyala terang seperti bintang di atas latar hitam matriks [S2]. Latihan: sebutkan perbedaan tampilan dislokasi antara BF dan DF (pada kondisi dua berkas yang tepat, garis dislokasi tampak gelap di BF dan terang di DF).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kinematis dan dinamis Bloch wave.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan pola difraksi SAED pada Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh titik gelap pada citra BF baja sebagai inklusi asing tanpa memeriksa dengan tilting atau DF.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar High-Resolution TEM (HRTEM) dan Lattice Fringes</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kontras fasa yang menampilkan baris bidang atom pada perbesaran ratusan ribu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur jarak antar bidang kisi d_hkl dari garis kisi (lattice fringes) citra HRTEM.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika berkas langsung dan beberapa berkas terdifraksi sama-sama diloloskan aperture objektif besar, interferensi fasa gelombang elektron menghasilkan pola garis terang-gelap periodik (<strong>lattice fringes</strong>) yang mencerminkan jarak antar bidang atom kristal d_hkl [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontras fasa; lattice fringes; jarak antar bidang d_hkl (nm atau Å); FFT (Fast Fourier Transform).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur total jarak L melintasi N spasi garis paralel (gunakan profil intensitas atau FFT) lalu hitung d_hkl = L / N untuk mengurangi galat pembacaan satu baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 10 spasi garis kisi pada sebuah kristal silikon terukur sepanjang L = 3,14 nm, maka d_hkl = 3,14 / 10 = 0,314 nm (3,14 Å), sangat cocok dengan jarak bidang Si (111) sebesar 0,3135 nm [S2]. Latihan: hitung d_hkl bila 20 spasi garis terukur 4,18 nm (0,209 nm atau 2,09 Å).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi citra HRTEM multislice.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi karakterisasi struktur nano pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik putih pada citra HRTEM selalu tepat berada di lokasi inti atom (kontras bisa berbalik tergantung defokus dan ketebalan!).</p>
  </details>
  <details>
  <summary><h3>E. Mode STEM dan Detektor HAADF (Z-Contrast)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan penggabungan prinsip pemindaian SEM dengan energi transmisi TEM untuk pemetaan unsur skala atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan detektor HAADF-STEM dalam membedakan atom berat dan ringan secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pada mode Scanning TEM (STEM), berkas difokuskan menjadi probe sangat kecil (bahkan sub-angstrom) lalu dipindai melintasi foil tipis [S2]. Detektor High-Angle Annular Dark-Field (HAADF) menangkap elektron terhambur sudut sangat besar yang intensitasnya kira-kira sebanding dengan Z^1,7 hingga Z^2 — memberikan kontras komposisi Z langsung (atom berat terang) tanpa sensitivitas tinggi pada defokus [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>STEM; HAADF (High-Angle Annular Dark-Field); Z-contrast (~Z^1,7–Z^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan HAADF-STEM saat memetakan batas butir segregasi unsur berat atau partikel inti-kulit (core-shell) bersama pemetaan EDS resolusi nanometer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada katalis bimetal Au-Cu berukuran 10 nm, citra HAADF-STEM langsung menampakkan apakah emas (Z = 79) berada di inti atau melapisi kulit luar tembaga (Z = 29) dari kecerahan sinyal ~Z^2 [S2]. Latihan: sebutkan perbedaan kecerahan Z antara HAADF-STEM dan BF-TEM (pada HAADF atom berat terang di atas latar gelap; pada BF atom berat cenderung gelap di atas latar terang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi aberasi EELS (Electron Energy Loss Spectroscopy) lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke analisis kimia resolusi nano Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira TEM konvensional tidak bisa dipadukan dengan EDS atau mode scanning.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pola Difraksi Elektron (SAED) dan Aplikasi Dasar TEM</h2></summary>
<p><strong>Catatan:</strong> Membahas pembacaan pola titik/cincin SAED, pengantar TEM-EDS, serta keterbatasan kerusakan berkas.</p>
  <details>
  <summary><h3>A. Selected Area Electron Diffraction (SAED): Titik vs Cincin</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pola difraksi kristal tunggal, polikristal nano, dan material amorf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jenis kristalinitas sampel dari bentuk visual pola SAED.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan menempatkan aperture pembatas area terpilih (SAED aperture), TEM dapat menghasilkan pola difraksi dari wilayah hanya ratusan nanometer [S2]. Kristal tunggal menampilkan pola titik teratur, polikristal berbutir sangat halus menampilkan cincin konsentris tajam, sedangkan material amorf hanya menampilkan lingkaran kabur (halo) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SAED; konstanta kamera L·λ (nm·piksel atau Å·mm); jari-jari cincin/titik R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak bidang kristal dari SAED: d_hkl = (L · λ) / R. Selalu kalibrasi nilai L·λ menggunakan standar emas atau aluminium pada tegangan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika konstanta kamera terkalibrasi L·λ = 20,0 mm·Å dan jarak titik difraksi pertama ke berkas pusat terukur R = 8,55 mm, maka d_hkl = 20,0 / 8,55 ≈ 2,34 Å (sesuai dengan bidang Al (111) ≈ 2,338 Å) [S2]. Latihan: hitung R untuk bidang berjarak d = 2,00 Å dengan L·λ = 20,0 mm·Å (R = 10,0 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan identifikasi fase bulk XRD untuk statistik seluruh volume sampel (Buku 55).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman kontras difraksi Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pola SAED dari satu butir 200 nm untuk mengklaim seluruh komponen besar berstatus kristal tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Pengantar TEM-EDS dan Pendekatan Cliff-Lorimer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa analisis unsur di TEM jauh lebih tajam secara spasial dan tidak memakai koreksi ZAF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio konsentrasi dua unsur memakai faktor Cliff-Lorimer k_AB.</p>
  <h4>Poin bahasan</h4>
  <p>Karena foil TEM sangat tipis (di bawah 100 nm), berkas elektron tidak sempat melebar seperti di SEM bulk sehingga resolusi spasial EDS TEM mencapai skala nanometer [S2]. Akibat tipisnya sampel, efek serapan (A) dan fluoresensi (F) biasanya diabaikan (thin-foil approximation) dan kuantifikasi menggunakan rasio Cliff-Lorimer: C_A / C_B = k_AB · (I_A / I_B) [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cliff-Lorimer k-factor (k_AB); thin-foil approximation; intensitas I_A, I_B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat batasan ASTM E1508: standar E1508 khusus SEM/EPMA bulk dan mengecualikan TEM-EDS [S3]. Gunakan k-factor terkalibrasi dari standar tipis instrumen TEM terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada foil Al-Cu tipis dengan k_CuAl = 1,40 dan rasio intensitas terukur I_Cu / I_Al = 0,25, rasio fraksi berat adalah C_Cu / C_Al = 1,40 × 0,25 = 0,35 (artinya sekitar 25,9 wt% Cu dan 74,1 wt% Al) [S2]. Latihan: hitung C_A / C_B bila k_AB = 1,20 dan I_A / I_B = 0,50 (0,60).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi serapan tebal Zeta-factor lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali batas cakupan ASTM E1508 pada Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koreksi matriks bulk ZAF dari SEM untuk menganalisis spektrum foil tipis TEM.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Aplikasi TEM pada Dislokasi dan Presipitat Nano</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan nilai unik TEM dalam melihat cacat kisi yang tidak mungkin terlihat di SEM maupun optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kapan pengamatan dislokasi dan presipitat koheren menuntut penggunaan TEM.</p>
  <h4>Poin bahasan</h4>
  <p>Presipitat pengeras penuaan (misal fasa θ' pada paduan Al-Cu atau γ' halus pada superalloy) dan jaringan dislokasi memiliki ukuran puluhan nanometer atau tebal beberapa lapisan atom [S2]. Hanya TEM/STEM yang mampu memetakan morfologi, kerapatan, dan hubungan koherensi dengan matriksnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan dislokasi ρ_d (m⁻²); antarmuka koheren vs inkoheren; presipitat GP-zone.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi kerapatan dislokasi 2D sederhana pada foil ketebalan diketahui t, gunakan jumlah perpotongan N terhadap panjang garis acak L: ρ_d = 2N / (L·t) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika garis uji total sepanjang L = 4 μm memotong N = 12 garis dislokasi di dalam foil berketebalan t = 0,10 μm, maka ρ_d ≈ (2 × 12) / (4 × 0,10) = 60 μm⁻² = 6,0×10¹³ m⁻² [S2]. Latihan: sebutkan dampak menaikkan kerapatan dislokasi baja dari 10¹¹ menjadi 10¹⁵ m⁻² (pengerasan regangan atau peningkatan kekuatan luluh drastis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pengerasan Orowan/Hall-Petch secara mekanis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur mikroskopis dalam dengan pengujian mekanis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira goresan hasil penipisan ion atau lengkungan kontur (bend contour) selalu merupakan dislokasi.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Khas TEM: Bend Contours, Moiré Fringes, dan Ion Damage</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola kontras semu akibat kelengkungan foil atau tumpang tindih dua kisi kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bend contour yang bergeser saat sampel dimiringkan dari cacat batas butir nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Foil TEM sangat tipis sehingga mudah sedikit melengkung di bawah tegangan internal, menghasilkan pita gelap lebar yang disebut <strong>bend contours</strong> [S2]. Jika sampel dimiringkan (tilt) sedikit saja, bend contour langsung bergerak melintasi gambar sementara cacat struktural sejati tetap berada di tempatnya [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bend contours; thickness fringes; Moiré fringes; radiolysis/knock-on damage.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tilt kecil (±2°–5°): fitur yang bergerak cepat dan berubah bentuk adalah kontras difraksi kelengkungan; fitur yang tetap menempel adalah presipitat, pori, atau retak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pola garis sejajar periodik lebar (Moiré fringes) kerap muncul saat dua lapisan kristal bertumpuk sedikit terputar, sering disalahartikan sebagai jarak kisi raksasa [S2]. Latihan: sebutkan risiko menembak berkas TEM 300 kV terlalu lama ke sampel polimer atau oksida sensitif (degradasi radiolysis dan knock-on atom merusak struktur asli).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan simulasi kerusakan radiasi atom.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan artefak komprehensif di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeklaim pita hitam bend contour sebagai lapisan batas butir berunsur pengotor.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Sampel Kecil dan Bias Representativitas TEM</h3></summary>
  <p><strong>Catatan:</strong> Menekankan risiko generalisasi berlebih akibat luas pengamatan TEM yang sangat sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengamatan TEM wajib didampingi survei SEM/optik yang lebih luas.</p>
  <h4>Poin bahasan</h4>
  <p>Volume yang benar-benar diamati dalam satu sesi TEM biasanya jauh di bawah satu mikrometer kubik — ibarat menilai isi satu kota besar hanya dari satu halaman rumah [S2]. Oleh sebab itu kesimpulan dari TEM selalu harus dikalibrasi terhadap foto konteks SEM atau karakterisasi bulk agar tidak terjebak bias pemilihan area.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Field of view TEM (nm–μm); volume teramati; bias representativitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan hierarki bukti: gunakan optik/SEM untuk memastikan fitur benar-benar tersebar luas (statistik populasi), lalu gunakan TEM hanya untuk menyingkap mekanisme atom/nano pada fitur representatif tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan satu presipitat berfasa aneh di ujung lamella FIB tidak membuktikan seluruh paduan komponen turbin mengandung fasa tersebut dalam porsi besar [S2]. Latihan: sebutkan pasangan instrumen yang paling tepat untuk memverifikasi apakah struktur fasa nano di TEM juga dominan secara rata-rata bulk (XRD di Buku 55).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik spasial tomografi elektron.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat strategi pemilihan instrumen pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis laporan kegagalan hanya bermodal dua foto HRTEM tanpa konteks lokasi SEM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Atomic Force Microscopy (AFM)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme probe mekanis kantilever, mode kontak vs tapping, serta pengukuran kekasaran permukaan kuantitatif.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Kantilever, Tip, dan Umpan Balik Laser</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana defleksi kantilever mikro diubah menjadi peta ketinggian 3D sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan jalur optik laser-fotodioda (PSD) yang mengukur defleksi skala sub-nanometer.</p>
  <h4>Poin bahasan</h4>
  <p>AFM meraba permukaan sampel menggunakan ujung tajam (tip berjari-jari ~2–20 nm) di ujung kantilever lentur sambil digerakkan pemindai piezoelektrik dalam arah X, Y, dan Z [S4]. Sinar laser yang dipantulkan punggung kantilever menuju fotodioda sensitif posisi (PSD) mendeteksi gaya interaksi sangat kecil (pN–nN), lalu loop umpan balik menjaga gaya/amplitudo tetap untuk memetakan ketinggian Z sejati [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kantilever (spring constant k, N/m); jari-jari ujung tip R_tip (nm); PSD (Position-Sensitive Detector); piezo scanner.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah parameter kecepatan pindai dan gain umpan balik hingga kurva <em>trace</em> (maju) dan <em>retrace</em> (mundur) saling berimpit rapat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika garis profil maju (trace) dan mundur (retrace) terpisah jauh pada undakan tajam, hal itu menandakan gain umpan balik terlalu rendah atau kecepatan pindai terlalu cepat sehingga tip 'tertinggal' atau melompat [S4]. Latihan: sebutkan keunggulan AFM dibanding SEM untuk sampel kaca dan polimer (tidak butuh lapisan konduktif dan dapat bekerja di udara atau cairan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fisika gaya Casimir atau desain kontrol PID elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan instrumen skala nano Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu foto 3D AFM tanpa memverifikasi kesesuaian kurva trace dan retrace.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Mode Contact, Tapping (AC), dan Non-Contact</h3></summary>
  <p><strong>Catatan:</strong> Memilih mode operasi AFM yang tepat berdasarkan kekerasan dan kerentanan permukaan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mode AFM untuk wafer silikon keras, film polimer lunak, maupun partikel lepas.</p>
  <h4>Poin bahasan</h4>
  <p>Pada <strong>Contact mode</strong>, tip terus bersentuhan dan terseret di permukaan (memberi resolusi tajam namun gaya geser lateral tinggi dapat menggores sampel lunak atau melepas partikel) [S4]. Pada <strong>Tapping/AC mode</strong>, kantilever digetarkan dekat frekuensi resonansinya dan hanya menyentuh permukaan sesaat di titik terbawah ayunan — menekan gaya geser lateral hampir ke nol [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contact mode; tapping/intermittent-contact mode; frekuensi resonansi f_0 (kHz); setpoint amplitude.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Contact mode untuk bahan keras rata; jadikan Tapping mode sebagai default aman untuk polimer, lapisan organik, dan partikel halus; gunakan Non-Contact mode di vakum untuk permukaan ultra-sensitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur tinggi nanopartikel polimer lunak berdiameter 15 nm dengan Contact mode berisiko menggeser partikel membentuk goresan lurus panjang di gambar; beralih ke Tapping mode menjaga partikel tetap utuh di tempatnya [S4]. Latihan: sebutkan mengapa tip di Contact mode jauh lebih cepat tumpul dibandingkan Tapping mode (adanya gaya gesekan lateral terus-menerus selama pemindaian).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode Force Spectroscopy (kurva F-d) atau Kelvin Probe (KPFM) lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan profil kekuatan adhesi pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan Contact mode dengan gaya tekan besar pada lapisan cat lunak sehingga citra hanya merekam parit buatan.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Ketinggian Z Sejati dan Kekasaran (Ra, Rq, Rz)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter kekasaran permukaan kuantitatif dari matriks data ketinggian AFM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deviasi kekasaran rata-rata (Ra) dan RMS (Rq) dari deretan data ketinggian sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari SE-SEM yang menghasilkan citra bayangan semu, AFM menghasilkan matriks ketinggian fisik Z(x, y) langsung dalam nanometer atau mikrometer [S4]. Parameter utama kekasaran meliputi Ra (rata-rata nilai mutlak simpangan dari garis rata-rata) dan Rq/RMS (akar rata-rata kuadrat simpangan) [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ra = (1/N)·Σ|z_i − z̄|; Rq = √((1/N)·Σ(z_i − z̄)²); bidang scan (μm × μm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan ukuran area scan (misal 2×2 μm atau 10×10 μm) saat melaporkan Ra/Rq, karena nilai kekasaran bergantung kuat pada skala panjang pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lima titik ketinggian terpusat [−2, −1, 0, +1, +2] nm (z̄ = 0), Ra = (2+1+0+1+2)/5 = 1,20 nm, sedangkan Rq = √((4+1+0+1+4)/5) = √2 ≈ 1,41 nm (selalu Rq ≥ Ra untuk permukaan tak seragam) [S4]. Latihan: hitung Ra untuk profil [−1, +1, −1, +1] nm (1,00 nm; Rq juga 1,00 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi kemiringan polinomial tingkat tinggi (plane fit order &gt; 2) yang berlebihan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data pelengkap topografi lapisan tipis Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka Ra dari scan 1×1 μm dengan Ra profilometer stylus 5 mm seolah keduanya setara.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Konvolusi Ujung Tip (Tip Convolution)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa lebar lateral fitur nano selalu terbaca lebih besar dari aslinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan galat lebar lateral akibat jari-jari ujung tip terhadap akurasi tinggi vertikal Z.</p>
  <h4>Poin bahasan</h4>
  <p>Citra AFM adalah hasil konvolusi matematis antara bentuk asli permukaan dengan geometri ujung tip [S4]. Untuk partikel bulat atau tepi curam, sisi kerucut tip menyentuh dinding samping terlebih dahulu sehingga fitur tampak <strong>lebih lebar</strong> secara lateral, sementara ketinggian puncaknya (Z) tetap sangat akurat [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tip convolution; tip radius R_tip (nm); tinggi fitur H; lebar tampak W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan formula pendekatan partikel sferis (jari-jari R_p) dengan tip bulat (jari-jari R_tip): lebar tampak dasar dapat diperkirakan mendekati 2·√(4·R_p·R_tip) pada kontak puncak-alas — selalu ukur tinggi Z untuk memperkirakan diameter partikel sferis yang duduk di substrat datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah nanopartikel bulat berdiameter asli 10 nm (R_p = 5 nm) yang dipindai tip AFM berjari-jari R_tip = 10 nm akan memiliki <strong>tinggi Z akurat 10 nm</strong>, namun lebar lateralnya tampak jauh lebih besar (~28 nm akibat konvolusi) [S4]. Latihan: sebutkan gejala visual pada gambar AFM bila ujung tip sudah rusak terbelah dua (muncul 'double tip', setiap partikel bulat kecil menampilkan bayangan kembar berorientasi sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma rekonstruksi dekonvolusi tip buta.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi katalog artefak lintas instrumen di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan diameter partikel nano dari pengukuran lebar horizontal AFM tanpa memperhitungkan konvolusi tip.</p>
  </details>
  <details>
  <summary><h3>E. Artefak Piezo Drift, Bowing, dan Perataan Citra (Leveling)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lengkungan dasar (scanner bow) dan garis lompat horizontal sebelum menghitung kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih perataan garis/bidang dasar (first-order plane fit) secara etis tanpa memalsukan data.</p>
  <h4>Poin bahasan</h4>
  <p>Pemindai tabung piezoelektrik rentan mengalami efek melengkung (<em>bowing</em>), <em>creep</em>, serta pergeseran termal (<em>thermal drift</em>) selama pemindaian lambat [S4]. Perataan dasar (<em>plane fit</em> orde 1 atau <em>line leveling</em>) diperlukan untuk menghapus kemiringan sampel, namun wajib menyisakan bentuk fisik asli undakan/fitur [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scanner bow; thermal drift; plane fit orde 1; masking fitur tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>mask</em> (pengecualian) pada partikel/undakan tinggi saat melakukan <em>line leveling</em> agar perangkat lunak tidak menarik lembah buatan (artifact shadowing) di kiri-kanan partikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah wafer datar dengan satu pilar tinggi di tengah diratakan baris-demi-baris tanpa <em>masking</em>, baris yang melewati pilar akan terdorong ke bawah membentuk pita gelap palsu di kiri-kanan pilar tersebut [S4]. Latihan: sebutkan indikator utama terjadinya <em>thermal drift</em> vertikal pada gambar AFM (pita kemiringan latar bertahap dari baris bawah ke baris atas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan filter FFT penghapus noise frekuensi listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pengantar AFM sebelum perbandingan instrumen Bab 14–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perataan polinomial orde tinggi secara sembarangan untuk memaksakan permukaan bergelombang terlihat rata sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Karakterisasi Lapisan Tipis dan Nanomekanika Permukaan (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan kemampuan SEM/EDS, TEM, dan AFM untuk mengevaluasi ketebalan, kekasaran, dan kontras fasa permukaan.</p>
  <details>
  <summary><h3>A. Phase Imaging di AFM untuk Membedakan Kekakuan Material</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran fasa osilasi kantilever dalam Tapping mode untuk memetakan sifat viskoelastik lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan peta fasa AFM untuk membedakan daerah lunak dan keras pada komposit polimer.</p>
  <h4>Poin bahasan</h4>
  <p>Saat tip bergetar dalam Tapping mode, perbedaan kekakuan, adhesi, atau disipasi energi pada permukaan menyebabkan pergeseran fasa (phase lag) antara sinyal penggerak piezo dan respons kantilever [S4]. Peta fasa ini menampilkan batas fasa keras vs lunak dengan jelas bahkan ketika permukaannya hampir rata tanpa perbedaan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase imaging (derajat fase); viskoelastisitas; disipasi energi; domain keras vs lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan peta fasa <strong>berdampingan</strong> dengan peta topografi tinggi pada area scan yang sama agar efek lereng tepi tidak disalahartikan sebagai perbedaan kekerasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada campuran polimer kopolimer blok atau pelapis dengan pengisi silika nano, peta tinggi AFM mungkin tampak landai seragam, namun peta fasa langsung mempertegas partikel silika keras di tengah matriks polimer lunak [S4]. Latihan: sebutkan batas utama peta fasa AFM (bersifat kualitatif/komparatif, tidak langsung memberikan angka modulus Young GPa tanpa kalibrasi kurva gaya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kontak JKR/DMT kuantitatif penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi Tapping mode dari Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan sudut fasa AFM langsung sebagai nilai kekerasan Vickers atau modulus elastis absolut.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Gabungan SEM-EDS dan AFM untuk Lapisan Tipis</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kekasaran vertikal AFM dengan ketebalan penampang dan komposisi SEM-EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi peran tiap alat dalam audit kualitas lapisan PVD, CVD, atau electroplating.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada satu mikroskop pun yang memberi seluruh jawaban kualitas lapisan tipis: AFM mengukur kekasaran permukaan nano (Ra/Rq) dan pin-hole dangkal [S4]; SEM penampang mengukur ketebalan total dan kerapatan struktur kolom [S1]; sementara EDS mengonfirmasi keberadaan unsur pelapis atau difusi antarmuka [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur kolumnar; pin-hole; antarmuka substrat-lapisan; kekasaran nano.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari AFM (non-destruktif) pada permukaan atas sebelum sampel dipotong untuk SEM penampang dan EDS line scan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memvalidasi lapisan TiN setebal 2 μm di atas baja perkakas: AFM membuktikan kekasaran awal Ra = 4,2 nm (menjamin gesekan rendah), lalu SEM cross-section mengonfirmasi ketebalan merata 2,0 ± 0,1 μm, dan EDS line scan mengonfirmasi keberadaan Ti &amp; N tanpa kontaminasi oksigen berlebih [S1] [S4]. Latihan: sebutkan mengapa urutan uji sebaiknya AFM dulu sebelum pemotongan SEM (pengukuran AFM non-destruktif menjaga permukaan asli).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji adhesi gores (scratch test) atau XRD tegangan sisa lapisan.</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas dalam studi kasus Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong sampel sebelum pengujian permukaan atas non-destruktif selesai.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Analisis Multiskala Inklusi dan Pengotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi pemindaian luas BSE dengan penargetan fokus TEM/FIB pada inklusi kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan alur kerja cepat dari survei ratusan inklusi hingga analisis struktur skala nano.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam evaluasi baja bersih, BSE-SEM secara otomatis menandai seluruh inklusi ber-Z berbeda di area milimeter persegi [S1], EDS mengukur komposisi unsur utamanya [S3], dan hanya jika dibutuhkan struktur kristal internal atau lapisan reaksi nano di sekitar inklusi, satu potongan lamella diambil memakai FIB untuk diamati di TEM [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Survei populasi otomatis; klasifikasi kimia; lamella lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah melompat ke TEM sebelum memetakan distribusi ukuran dan kelas kimia inklusi di SEM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ratusan bintik inklusi MnS dan Al_2O_3 pada rel baja terpetakan hanya dalam 30 menit melalui survei BSE+EDS otomatis; satu inklusi kompleks dengan lapisan antarmuka aneh kemudian dikirim ke TEM untuk analisis fasa [S1] [S2]. Latihan: sebutkan satu risiko utama jika analis langsung menganalisis inklusi menggunakan TEM tanpa survei SEM (melewatkan kelas inklusi yang paling sering memicu retak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar penghitungan inklusi optik (Buku 50).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan studi kasus inklusi pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai TEM untuk menghitung persentase luas inklusi rata-rata dalam sebuah pelat baja.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Lingkungan Operasi: Vakum vs Udara vs Cairan</h3></summary>
  <p><strong>Catatan:</strong> Menilai sensitivitas sampel terhadap pengeringan vakum tinggi sebelum memilih instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jenis sampel yang berubah struktur bila dipaksa masuk ke ruang vakum tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>SEM dan TEM konvensional menuntut vakum tinggi sehingga sampel berair, gel, atau polimer sangat mudah menguap akan menyusut, retak, atau berubah bentuk [S1] [S2]. AFM bekerja leluasa di udara kamar maupun langsung terendam cairan penyangga; alternatif SEM adalah mode VPSEM bertekanan gas terkendali [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dehidrasi vakum; shrinking crack; pemindaian dalam cairan (liquid AFM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila spesimen sensitif pengeringan, prioritaskan AFM udara/cairan atau VPSEM sebelum mempertimbangkan preparasi beku/krio khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membran filter polimer hidrogel yang mengembang di air akan menciut drastis dan menutup porinya jika dikeringkan untuk SEM vakum tinggi; pencitraan AFM terendam air mempertahankan ukuran pori sejatinya [S4]. Latihan: sebutkan satu alasan sampel biologis basah dapat merusak pompa vakum SEM standar (uap air berlebihan merusak kondisi vakum dan filamen panas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol cryo-EM biologis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi matriks pemilihan instrumen di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap retakan kering akibat vakum pada sampel gel sebagai cacat produksi asli.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Biaya, Waktu Sesi, dan Aksesibilitas Instrumen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi sumber daya laboratorium antara SEM-EDS, AFM, dan TEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen kelayakan teknis dan waktu preparasi saat mengajukan anggaran uji.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu dan biaya per sampel meningkat tajam mengikuti kerumitan preparasi dan vakum: SEM-EDS rutin umumnya membutuhkan preparasi cepat (menit–jam) dengan throughput tinggi; AFM membutuhkan penyetelan probe hati-hati tetapi tanpa vakum; sedangkan TEM dengan penipisan FIB memakan waktu preparasi paling panjang dan biaya sesi tertinggi [S1] [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Throughput; lead time preparasi; biaya per jam instrumen; nilai keputusan teknik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan prinsip eskalasi bertahap: selesaikan pertanyaan pada tingkat instrumen tercepat dan termurah yang masih memadai sebelum naik ke instrumen berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memverifikasi ketebalan lapisan pelapis 15 μm pada jalur produksi harian, SEM-EDS atau mikroskop optik (Buku 50) sangat efisien; mengajukan analisis TEM justru memboroskan waktu dan biaya tanpa menambah informasi relevan [S1] [S2]. Latihan: urutkan SEM-EDS rutin, AFM udara, dan FIB-TEM dari total waktu tunggu (lead time) tersingkat ke terlama pada mayoritas sampel logam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup angka tarif komersial tetap antar vendor laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka kerangka keputusan praktis di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan uji TEM mahal hanya karena alasan prestise laporan padahal data SEM-EDS sudah menjawab tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Matriks Pemilihan Instrumen Berdasarkan Pertanyaan</h2></summary>
<p><strong>Catatan:</strong> Menyusun pohon keputusan operasional untuk mencocokkan jenis cacat, skala ukuran, dan informasi target ke instrumen tepat.</p>
  <details>
  <summary><h3>A. Pohon Keputusan Berdasarkan Skala Fitur Target</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik masuk instrumen dari skala ratusan mikrometer hingga skala sub-nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan instrumen primer berdasarkan ukuran terkecil fitur dan FOV yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan ukuran fitur sebagai saringan pertama: &gt; 10 μm → optik (Buku 50) atau SEM rendah; 50 nm – 10 μm → SEM; 1–50 nm permukaan → FE-SEM atau AFM; di bawah 5 nm struktur dalam/kisi atom → TEM/STEM [S1] [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saringan ukuran d_fitur; rentang FOV; instrumen primer vs konfirmasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pula apakah fitur hanya berada di permukaan bebas atau terpendam di dalam volume padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika retakan rambut selebar 300 nm menjalar sepanjang 2 mm di permukaan roda gigi, SEM paling ideal karena mampu menyusuri panjang 2 mm sekaligus memperbesar tepat di lebar 300 nm tanpa merusak spesimen [S1]. Latihan: pilih instrumen untuk melihat ukuran butir nanokristalin 8 nm di dalam serbuk tipis (TEM/SAED).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian tak merusak ultrasonik/radiografi.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 15.B tentang jenis pertanyaan fisika-kimia.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan luas FOV sehingga memilih instrumen beresolusi tinggi yang tidak sanggup menemukan cacat jarang.</p>
  </details>
  <details>
  <summary><h3>B. Pohon Keputusan Berdasarkan Jenis Informasi Target</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kebutuhan topografi, komposisi unsur, kekasaran vertikal, dan struktur kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan satu pertanyaan rekayasa spesifik dengan sinyal/detektor tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Topografi permukaan 3D → SE-SEM; kontras perbedaan Z → BSE-SEM; identitas unsur lokal → EDS (atau TEM-EDS bila nano); kekasaran vertikal Z sub-nm → AFM; jarak bidang kristal lokal → SAED/HRTEM; struktur fasa bulk → XRD (Buku 55) [S1] [S2] [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jenis informasi (morphological, chemical, topographic, crystallographic).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu masalah butuh dua jenis data (misal lokasi + unsur), pilih kombinasi ko-terdaftar seperti SE+BSE+EDS pada ruang vakum yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim ingin memastikan apakah noda di atas kontak emas merupakan kotoran organik (C/O) atau terkelupasnya lapisan emas hingga menyingkap substrat nikel (Ni). Pasangan BSE + EDS langsung menjawab keduanya dalam hitungan menit [S1] [S3]. Latihan: sebutkan mengapa XRD bulk (Buku 55) bukan instrumen tepat untuk menguji komposisi satu partikel asing 3 μm di atas cetakan (sinyal partikel tertutup total oleh substrat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas XPS atau spektroskopi Raman secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas cakupan terhadap Buku 55.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta analisis EDS ketika pertanyaan sebenarnya adalah apakah baja berfasa austenit atau martensit (komposisi kimianya identik!).</p>
  </details>
  <details>
  <summary><h3>C. Matriks Kasus Khusus: Inklusi, Lapisan, Serbuk, dan Polimer</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan cepat pemilihan mode untuk empat kelas sampel paling lazim di teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rencana sesi uji satu halaman untuk sampel logam atau polimer nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi baja: cross-section poles datar → BSE + EDS point/map [S1] [S3]. Lapisan tipis PVD: AFM permukaan + SEM-EDS cross-section [S1] [S4]. Serbuk logam: pita karbon → SE bentuk + BSE inklusi + EDS lokal [S1]. Polimer isolator: VPSEM kV rendah atau AFM Tapping mode [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana sesi uji; preparasi; sinyal utama; waktu akuisisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan selalu tegangan pemercepat kV, status coating, dan minimal satu citra konteks perbesaran rendah dalam rencana uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat meninjau keluhan lapisan cat otomotif mengelupas, rencana terbaik menggabungkan foto konteks SEM, BSE cross-section untuk melihat ketebalan tiap lapis primer-base-clear coat, dan EDS line scan di batas pengelupasan guna mencari kontaminasi silikon atau garam [S1] [S3]. Latihan: tentukan mode pilihan untuk mengamati retak pada serat karbon dalam komposit epoksi (SE setelah coating tipis karbon atau VPSEM).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji mekanik lelah atau korosi elektrokimia.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi template bagi studi kasus Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun rencana uji SEM tanpa mencantumkan strategi pencegahan charging pada sampel isolator.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Harus Berhenti dan Beralih ke Instrumen Lain?</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sinyal merah bahwa instrumen saat ini sudah mencapai batas fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala mentok teknis sehingga tidak membuang jam sesi alat.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda wajib beralih instrumen: (1) puncak EDS bertumpang tindih sempurna (misal S-Mo) → beralih ke WDS atau konfirmasi garis energi tinggi; (2) fitur di bawah 5 nm pada matriks padat → beralih ke FIB-TEM; (3) butuh membedakan fasa polimorf berkomposisi kimia sama → beralih ke EBSD/SAED/XRD (Buku 55) [S1] [S2] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stop criteria; eskalasi instrumen; batas resolusi/deteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kriteria penghentian sebelum sesi dimulai: bila dua kali optimasi masih gagal memisahkan puncak atau menampilkan fitur, hentikan dan eskalasi metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menganalisis kadar klorin jejak 50 ppm pada baja tahan karat retak korosi tegangan tidak mungkin terdeteksi oleh SEM-EDS rutin (batas deteksi ~1.000 ppm atau 0,1 wt%); analis harus langsung beralih ke teknik sensitivitas trace sesuai kebutuhan [S1]. Latihan: sebutkan batas fisik EDS ketika harus membedakan Fe_2O_3 dari Fe_3O_4 secara pasti (rasio O/Fe sangat dekat dan dipengaruhi serapan; perlu SAED/XRD/Raman).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi alat alternatif yang tidak masuk cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah klaim berlebihan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penaikan perbesaran digital 200.000× di SEM tungsten konvensional untuk mencari kisi atom.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Ringkasan Permintaan Pengujian (Test Request Brief)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan komunikasi teknis efektif antara insinyur lapangan dan operator laboratorium mikroskopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis lembar permintaan uji ringkas yang jelas tujuan, lokasi, dan batas risikonya.</p>
  <h4>Poin bahasan</h4>
  <p>Operator mikroskopi menghasilkan bukti terbaik saat menerima konteks yang jernih: latar belakang masalah, dugaan unsur yang hadir, lokasi area target (ditandai foto optik makro), ukuran fitur kira-kira, apakah sampel tahan vakum, dan apakah boleh dilapisi konduktif/dipotong (destruktif vs non-destruktif) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Test request brief; destruktif vs non-destruktif; area of interest (AOI).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu foto makro dengan panah penanda area of interest (AOI) agar operator tidak menghabiskan waktu mencari lokasi retak di ruang vakum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan kabur seperti 'tolong difoto SEM dan di-EDS' sering berujung pada pengambilan 5 foto acak yang tidak menjawab masalah; permintaan tajam seperti 'konfirmasi ada tidaknya lapisan oksida Cr dan ketebalannya di tepi retak AOI-A, boleh dipotong' langsung menghasilkan data keputusan [S1] [S3]. Latihan: sebutkan satu risiko utama jika tidak menginfokan sampel mengandung bahan magnetik (bisa merusak lensa dan membahayakan detektor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pembelian jasa laboratorium eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman instrumen dengan kualitas analisis Bab 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim sampel utuh berharga tinggi ke laboratorium tanpa memberi tanda apakah boleh dipotong atau dilapisi emas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Katalog Artefak dan Kesalahan Interpretasi</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan artefak visual dan spektral paling sering menjebak analis pada SEM, EDS, TEM, dan AFM.</p>
  <details>
  <summary><h3>A. Artefak Pencitraan SEM: Charging, Drift, dan Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri visual cacat akuisisi citra SEM agar tidak tertukar dengan struktur asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tiga artefak citra SEM klasik dan menghubungkannya dengan penyebab operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala khas: <strong>charging</strong> menampilkan pita terang/gelap melompat atau lengkungan garis; <strong>drift</strong> menyebabkan tepi partikel tampak miring/berbayang saat pemindaian lambat; <strong>kontaminasi hidrokarbon</strong> meninggalkan kotak hitam tepat di bekas area raster perbesaran tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Charging streak; thermal/stage drift; carbon contamination box; astigmation blur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan citra pindai lambat dengan pindai cepat: bila bentuk garis berubah atau bergeser saat diulang, curigai charging atau drift — bukan fitur fisik tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengambil foto deretan serat karbon epoksi, garis horizontal putih tajam yang terputus di tengah foto hampir selalu menandakan pelepasan muatan sesaat (charging flash) bukan retakan serat sejati [S1]. Latihan: sebutkan penyebab kotak hitam kecil yang muncul saat perbesaran diperkecil setelah analisis titik EDS selama 5 menit (dekomposisi hidrokarbon permukaan oleh berkas elektron).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbaikan perangkat keras listrik kolom.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum peringatan praktis dari Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedit garis charging menggunakan software olah gambar alih-alih memperbaiki grounding dan mengambil ulang foto.</p>
  </details>
  <details>
  <summary><h3>B. Artefak Spektral EDS: Overlap, Escape, Sum, dan Artefak Coating</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist diagnostik untuk menyaring puncak palsu di spektrum EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit daftar puncak unsur sebuah spektrum EDS sebelum menulis kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber puncak palsu utama: (1) <strong>peak overlap</strong> (S vs Mo, Au vs S/P), (2) <strong>escape peak</strong> pada E − 1,74 keV, (3) <strong>sum peak</strong> pada 2·E saat dead time tinggi, (4) <strong>puncak dari coating</strong> (Au/Pt/C), dan (5) <strong>puncak lingkungan</strong> seperti Al dari stub atau C dari pita karbon [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist validasi spektrum; stub/tape background; spurious peaks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit 4 langkah pada setiap puncak tak terduga: cek energi escape (E_utama − 1,74 keV), cek sum peak (2·E_utama), cek unsur preparasi/stub, lalu cek garis keluarga kedua (Kβ/Lα).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada analisis serbuk logam tipis yang ditaburkan di atas pita karbon pada stub aluminium, munculnya puncak Al, C, dan O kuat sering berasal dari berkas elektron yang menembus celah antar butiran serbuk hingga mengenai pita/stub [S1]. Latihan: sebutkan cara sederhana menghindari sinyal Al stub saat menganalisis serbuk sangat halus (taburkan di lapisan agak rapat atau gunakan stub berbahan berbeda seperti grafit/tembaga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi internal prosesor sinyal FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkonsolidasikan peringatan EDS dari Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan unsur aluminium dan karbon sebagai pengotor paduan nikel padahal berasal dari stub dan pita perekat.</p>
  </details>
  <details>
  <summary><h3>C. Artefak Efek Geometri: Shadowing, Edge Effect, dan Volume Spread</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bentuk tiga dimensi sampel menyesatkan kontras BSE dan komposisi EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi area terbayang dan kontaminasi sinyal substrat pada fitur kasar.</p>
  <h4>Poin bahasan</h4>
  <p>Efek geometri sering menghasilkan salah tafsir paling fatal: tepi lancip berkilau di SE bukan berarti berbeda komposisi [S1]; bayangan gelap di sekitar butiran tinggi di BSE bukan berarti korosi batas butir [S1]; dan analisis titik EDS pada film tipis di 20 kV justru memunculkan unsur substrat secara dominan [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Geometry shadowing; topography-induced BSE contrast; through-thickness excitation.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konfirmasi selalu perbedaan kecerahan lokal menggunakan pasangan SE + BSE dan cek apakah fitur cukup tebal dibanding jangkauan Kanaya-Okayama R_KO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika menganalisis serpihan cat setebal 1 μm di atas baja dengan EDS 20 kV, sinyal besi yang sangat besar berasal dari penetrasi berkas menembus cat ke pelat baja — bukan karena cat mengandung besi [S1]. Latihan: sebutkan tindakan terbaik bila ingin mengukur hanya lapisan cat 1 μm tersebut dari sisi atas (turunkan kV hingga volume interaksi lebih kecil daripada 1 μm, misal 3–5 kV).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rekonstruksi stereomikroskopi 3D otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk analisis permukaan patah di Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan partikel oksida mengandung Fe tinggi hanya karena ukurannya lebih kecil daripada volume interaksi kV tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Khusus TEM dan AFM dalam Satu Ringkasan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan jebakan interpretasi dari pengantar TEM dan AFM agar pembaca waspada lintas instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bend contour/Moiré (TEM) serta tip convolution/double tip (AFM).</p>
  <h4>Poin bahasan</h4>
  <p>Pada TEM, kelengkungan foil menciptakan <em>bend contour</em> gelap yang bergerak saat tilt, dan tumpang tindih dua kisi menghasilkan <em>Moiré fringes</em> [S2]. Pada AFM, jari-jari ujung tip melebarkan dimensi lateral partikel (<em>tip convolution</em>), tip tumpul/patah menghasilkan <em>double tip</em>, dan <em>leveling</em> tanpa <em>mask</em> menciptakan bayangan palsu [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bend contour; Moiré pattern; tip convolution; double tip.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji konfirmasi cepat: tilt ±2°–5° pada TEM; putar arah pindai 90° atau ganti tip baru pada AFM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila pola segitiga serupa terlihat mengulang pada setiap partikel bulat di gambar AFM, hampir pasti bentuk tersebut adalah <strong>replikasi bentuk tip AFM yang sudah rompal</strong> (tip imaging artifact), bukan bentuk asli partikel! [S4] Latihan: sebutkan cara termudah membuktikan apakah suatu bentuk berulang di AFM adalah artefak tip (memutar sampel 90° secara fisik: artefak tip tidak ikut berputar, fitur asli ikut berputar 90°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencitraan krio-TEM.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan kewaspadaan Bab 12.D dan Bab 13.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan partikel bulat sebagai berbentuk piramida runcing akibat memotret memakai tip AFM yang rusak.</p>
  </details>
  <details>
  <summary><h3>E. Bias Konfirmasi dan Etika Visual dalam Mikroskopi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas ilmiah saat memilih foto representatif dan menyunting kontras citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari praktik cherry-picking area dan manipulasi citra yang menyesatkan.</p>
  <h4>Poin bahasan</h4>
  <p>Di dunia mikroskopi, sangat mudah menemukan satu area kecil anomali yang kebetulan mendukung hipotesis awal (cherry-picking). Praktik ilmiah menuntut pemilihan area acak/sistematis yang representatif, pencatatan jumlah lokasi yang diamati, dan pembatasan olah gambar hanya pada penyesuaian linear kecerahan/kontras seluruh bidang [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cherry-picking; representativitas; penyesuaian linear global; integritas citra.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan lokasi tiap foto di peta konteks makro dan simpan selalu berkas mentah asli (RAW/TIFF tanpa teks) sebagai arsip audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 10 retakan hanya 1 yang menunjukkan jejak sulfur sedikit sementara 9 lainnya bersih, menampilkan hanya 1 foto tersebut sebagai bukti mutlak korosi sulfida adalah bias konfirmasi yang membahayakan keputusan teknik [S1]. Latihan: sebutkan satu perubahan olah gambar yang melanggar integritas data mikroskopi (menghapus bintik debu atau garis charging secara manual di satu area tertentu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum hak cipta publikasi jurnal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar etika untuk laporan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hanya file JPEG beresolusi rendah tanpa metadata skala bar atau berkas mentah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Contoh Aplikasi: Inklusi, Lapisan, dan Topografi Permukaan Patah</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh rangkaian SEM-EDS (serta AFM/TEM bila perlu) pada tiga kelas aplikasi inti sesuai Batas Cakupan.</p>
  <details>
  <summary><h3>A. Karakterisasi Inklusi Non-Logam pada Baja</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan identifikasi morfologi dan rasio stoikiometri oksida/sulfida menggunakan BSE dan EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan inklusi MnS, Al_2O_3, dan Ca-aluminat secara terpadu dari citra BSE + data EDS.</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi non-logam memiliki nomor atom efektif jauh lebih rendah daripada matriks baja sehingga langsung menonjol gelap pada citra BSE sampel poles datar [S1]. Pasangan citra SE memastikan inklusi tersebut padat (bukan lubang pori), lalu titik EDS dan konversi at% mengungkap identitas unsurnya (Mn-S, Al-O, Si-O, atau inklusi kompleks) [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inklusi tipe sulfida vs oksida; BSE COMPO; konversi wt% ke at%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kV sedang (15–20 kV) pada inklusi besar (&gt; 3 μm); untuk inklusi kecil (di bawah 1 μm) turunkan kV atau catat adanya sinyal Fe matriks yang ikut terbaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel poros baja tempa, bintik gelap memanjang di BSE ternyata menampilkan puncak Mn (5,90 keV) dan S (2,31 keV) kuat dengan rasio atom mendekati 1:1 — konsisten dengan MnS memanjang akibat pengerolan; sedangkan kluster bulat keras di dekatnya kaya Al dan O (Al_2O_3) [S1] [S3]. Latihan: sebutkan alasan mengapa inklusi Al_2O_3 keras berbentuk sudut tajam lebih berbahaya bagi umur lelah daripada MnS lunak (menimbulkan konsentrasi tegangan tinggi di matriks).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan indeks kebersihan baja optik JK/ASTM E45 (Buku 50).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 5, Bab 8.A, dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sinyal Fe substrat saat mengklasifikasikan inklusi oksida sangat halus berdiameter 0,5 μm.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Lapisan Tipis dan Antarmuka Pelapis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketebalan lapisan, memeriksa cacat retak/delaminasi, dan melacak gradien unsur dengan line scan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan inspeksi lengkap untuk lapisan galvanis, nikel elektroless, atau PVD.</p>
  <h4>Poin bahasan</h4>
  <p>Penampang lintang lapisan terpoles rapi diamati memakai BSE COMPO agar setiap sub-lapisan intermetalik atau oksida terpisah tajam [S1]. Ketebalan diukur di minimal 5 posisi untuk memperoleh rata-rata dan simpangan baku, diikuti EDS line scan tegak lurus antarmuka guna memeriksa kontinuitas dan difusi [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan lapisan rata-rata t̄ ± s (μm); sub-lapisan intermetalik; EDS line scan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tepi penampang tidak miring/terbulatkan (Bab 6.B) dan gunakan kalibrasi skala terbaru (Bab 10.A). Jika kekasaran permukaan atas skala nano penting, padukan dengan AFM (Bab 13.C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat baja berlapis seng celup panas (hot-dip galvanizing), citra BSE membedakan lapisan luar η (seng murni paling terang) dari sub-lapisan paduan Fe-Zn di bawahnya; line scan EDS menunjukkan penurunan bertahap Zn seiring naiknya Fe ke arah substrat [S1]. Latihan: sebutkan mengapa celah hitam tipis di sepanjang antarmuka lapisan PVD sebaiknya diperiksa ulang di SE (memastikan apakah itu delaminasi udara nyata atau sekadar goresan/relief poles).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian korosi semprot garam atau adhesi mekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 6.B, Bab 8.B, dan Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan ketebalan lapisan hanya dari satu garis ukur tanpa simpangan baku atau pengecekan sudut potong.</p>
  </details>
  <details>
  <summary><h3>C. Topografi Permukaan Patah dalam Perspektif Instrumen SEM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan optimasi WD, tilt, dan sinyal SE untuk merekam relief permukaan patah kasar tanpa mengklaim fraktografi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur SEM untuk memotret permukaan patah secara tajam serta mengetahui batas penyerahan ke Buku 52.</p>
  <h4>Poin bahasan</h4>
  <p>Permukaan patah memiliki relief vertikal besar sehingga memerlukan <strong>depth of field</strong> SEM yang luas (WD sedang 10–15 mm, aperture kecil) serta mode <strong>SE</strong> untuk menampilkan kontras topografi jelas [S1]. Apabila tampak endapan asing atau produk korosi di permukaan patah, EDS titik cepat membantu mendeteksi unsur asing (seperti Cl atau S) meski hasil kuantitatifnya dipengaruhi kekasaran [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DOF permukaan patah; tilting angle; pengamatan SE vs BSE; batas fraktografi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam secara berurutan dari perbesaran rendah (peta makro patahan) ke area mikro terpilih; tandai posisi detektor ET bila ingin menonjolkan kemiringan puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Patahan baut patah yang memiliki kerak korosi di satu sisi diamati di 15 kV WD 12 mm SE untuk ketajaman relief, lalu titik EDS di zona kerak menunjukkan keberadaan Cl dan O kuat — mengindikasikan lingkungan korosif; <strong>sedangkan penafsiran pola morfologi patah (dimple ulet, cleavage getas, beachmark lelah) dilakukan di Buku 52</strong> [S1]. Latihan: sebutkan satu risiko utama saat menjalankan EDS kuantitatif persentase berat pada lembah dalam permukaan patah (serapan sinar-X tidak seragam akibat bayangan geometri).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penafsiran morfologi patah/fraktografi (dimple, striation, cleavage) — seluruhnya milik Buku 52.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas cakupan terhadap Buku 52 (Material dan Metalurgi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan kV terlalu tinggi pada permukaan patah bersih berujung tipis hingga edge effect menyilaukan detail.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Gabungan pada Kegagalan Korosi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur identifikasi produk korosi di dalam celah sempit menggunakan pasangan SE/BSE/EDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jenis unsur pemicu korosi lokal sambil menghindari artefak geometri lubang.</p>
  <h4>Poin bahasan</h4>
  <p>Di dalam sumuran korosi (pitting), produk oksida/garam tampak gelap di BSE dibanding logam dasar di sekitarnya [S1]. EDS titik di beberapa titik dalam dan tepi sumuran dapat mengungkap unsur pengotor agresif seperti klorida (Cl) atau belerang (S) yang sering hilang jika spesimen dicuci terlalu keras sebelum diuji [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk korosi; pitting; retensi endapan; artefak geometri dalam sumuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari pembersihan ultrasonik agresif bila tujuan utama adalah mendeteksi residu garam larut air di dalam retak/sumuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pipa penukar kalor baja tahan karat, pemeriksaan langsung tanpa pencucian pelarut berat menampilkan kristal garam kaya Cl dan Na di dinding sumuran — petunjuk kuat keterlibatan ion klorida [S1] [S3]. Latihan: sebutkan alasan mengapa kadar O dalam sumuran dalam bisa terbaca terlalu rendah di EDS (foton O Kα berenergi rendah terserap dinding sumuran sebelum mencapai detektor).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan laju korosi elektrokimia atau perlindungan katodik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri sumuran dengan catatan artefak Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuci bersih permukaan patah/korosi dengan air sabun sehingga bukti ion klorida hilang sebelum masuk SEM.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Pemetaan Antarmuka Beresolusi Tinggi (Menuju TEM/AFM)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan temuan SEM-EDS pada lapisan/inklusi perlu dikonfirmasi lebih dalam oleh AFM atau TEM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keterbatasan skala SEM dan merumuskan tindak lanjut spesifik untuk TEM atau AFM.</p>
  <h4>Poin bahasan</h4>
  <p>Jika lapisan reaksi antarmuka terlalu tipis (misal 15 nm) untuk dipecahkan oleh volume interaksi EDS SEM, atau bila pertanyaan berfokus pada kekasaran skala sub-nm dari substrat sebelum pelapisan, analis harus mencatat batas tersebut dan menyerahkan tindak lanjut ke FIB-TEM atau AFM [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan reaksi nano; batas resolusi antarmuka; eskalasi spesifik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pertanyaan lanjutan terarah (misal 'ukur tebal lapisan oksida native dan identifikasi kristalinitas via SAED'), bukan sekadar 'perlu dicek TEM'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sambungan solder atau lapisan pasivasi baja tahan karat (ketebalan beberapa nanometer) tidak mungkin diukur langsung dari citra SEM-EDS 15 kV; eskalasi ke STEM-EDS/HRTEM menjadi satu-satunya jalan memperoleh bukti struktural langsung [S2]. Latihan: sebutkan satu keunggulan menambahkan uji AFM pada permukaan substrat sebelum pelapisan PVD (memastikan tidak ada puncak kekasaran mikro yang menembus lapisan tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan lamella FIB langkah demi langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan praktis ke penyusunan laporan akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim tebal lapisan pasivasi 4 nm berhasil diukur akurat memakai garis line scan EDS pada 20 kV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penyusunan Laporan Teknis dan Studi Kasus Terintegrasi</h2></summary>
<p><strong>Catatan:</strong> Merumuskan standar laporan investigasi mikroskopi yang dapat diaudit, transparan, dan terintegrasi lintas buku.</p>
  <details>
  <summary><h3>A. Struktur Laporan Mikroskopi yang Dapat Diaudit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan bagian laporan dari konteks makro hingga kesimpulan bukti berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis laporan SEM-EDS/TEM/AFM yang lengkap dengan parameter akuisisi dan daftar keterbatasan.</p>
  <h4>Poin bahasan</h4>
  <p>Laporan teknis mikroskopi profesional minimal memuat: (1) tujuan &amp; latar belakang masalah, (2) deskripsi sampel &amp; metode preparasi (coating/potong), (3) daftar instrumen &amp; parameter akuisisi (kV, WD, detektor, mode), (4) bukti visual dengan skala bar &amp; peta lokasi, (5) data spektral/tabel EDS lengkap metadata, (6) evaluasi artefak, serta (7) kesimpulan dan rekomendasi batas bukti [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metadata gambar (scale bar, HV, WD, detektor, mag); audit trail; keterbatasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap klaim di bagian kesimpulan memiliki referensi silang langsung ke nomor gambar (misal Gambar 3b) atau nomor spektrum (Spektrum 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan yang menampilkan foto SEM tanpa skala bar atau tanpa menyertakan spektrum asli EDS (hanya tabel angka persen) tidak dapat diaudit ulang oleh insinyur lain untuk memverifikasi kemungkinan <em>peak overlap</em> [S3]. Latihan: sebutkan tiga informasi wajib yang harus terbaca pada infobar bawah setiap foto SEM (skala bar μm/nm, tegangan pemercepat kV, dan jenis detektor SE/BSE).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format sertifikasi laboratorium ISO/IEC 17025 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan standar pelaporan EDS dari Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan foto yang dipotong hingga menghilangkan skala bar dan metadata instrumen.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Bukti Terintegrasi: Foto, Spektrum, dan Tabel</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tata letak visual agar pembaca non-spesialis langsung memahami hubungan lokasi dan komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi label titik spektrum konsisten di atas foto SEM sehingga mudah ditelusuri ke tabel data.</p>
  <h4>Poin bahasan</h4>
  <p>Kejelasan laporan sangat terbantu oleh penandaan nomor titik/kotak langsung pada citra BSE/SE (misal S1, S2, S3) yang cocok 1-ke-1 dengan grafik spektrum dan baris tabel komposisi [S1] [S3]. Jangan memisahkan label angka dari konteks lokasi asalnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penomoran ko-terdaftar (co-registered labeling); spektrum beranotasi; tabel ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan garis energi puncak utama langsung pada spektrum dan beri tanda bintang bila puncak berasal dari lapisan coating (misal Au atau C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu gambar penampang lapisan pelapis nikel cacat, memberi tanda 'Titik 1: matriks baja', 'Titik 2: lapisan Ni', dan 'Titik 3: inklusi gelap di antarmuka' langsung menjelaskan alur pembuktian tanpa paragraf panjang berbelit [S1]. Latihan: sebutkan mengapa menyertakan spektrum mentah (bukan hanya tabel wt%) sangat membantu peninjau sejawat (peninjau dapat langsung memeriksa rasio sinyal-ke-derau dan potensi puncak tumpang tindih).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain grafis penerbitan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung etika transparansi visual dari Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan satu tabel EDS gabungan tanpa keterangan titik mana pada foto yang diwakili setiap baris.</p>
  </details>
  <details>
  <summary><h3>C. Checklist Audit Artefak Sebelum Laporan Ditandatangani</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan daftar periksa terakhir untuk mencegah kesalahan interpretasi lolos ke tangan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau draf laporan rekan menggunakan daftar periksa 8 butir bebas artefak.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum laporan disahkan, periksa ulang: (1) apakah sampel non-konduktif bebas charging? (2) apakah skala bar terkalibrasi? (3) apakah kV cukup untuk seluruh puncak target? (4) apakah DT dalam rentang wajar? (5) apakah tumpang tindih S-Mo/Au-S sudah diperiksa? (6) apakah escape/sum peak tersaring? (7) apakah efek volume interaksi pada fitur kecil dicatat? (8) apakah kesimpulan tetap di dalam batas cakupan bukti [S1] [S3]?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peer-review checklist; validasi pra-terbit; batas bukti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu butir kritis belum terpenuhi (misal puncak S/Mo belum terverifikasi atau sampel miring saat mengukur tebal lapisan), tulis status sebagai <em>indikasi awal</em> dan cantumkan uji lanjutan yang disarankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proses <em>peer review</em> internal berhasil mencegah salah klaim besar ketika peninjau menyadari puncak kecil di 2,98 keV pada paduan aluminium murni saat dead time tinggi bukan 'kontaminasi argon/perak' melainkan sum peak dua foton Al Kα (2 × 1,49 keV) [S1]. Latihan: sebutkan satu butir checklist yang wajib ditambah bila laporan memuat data AFM (memverifikasi kurva trace/retrace serta mengecek tidak adanya artefak double tip).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum penyelesaian sengketa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh pencegahan artefak Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerbitkan laporan otomatis hasil auto-ID perangkat lunak tanpa tinjauan analis manusia.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Terpadu: Investigasi Lapisan Pelindung Gagal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan citra SE/BSE, line scan EDS, kekasaran AFM, dan batas serah-terima lintas buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai satu kesimpulan teknis utuh dari empat jenis bukti berbeda tanpa melompati batas disiplin.</p>
  <h4>Poin bahasan</h4>
  <p>Pada studi kasus komponen katup industri berlapis kromium keras yang mengalami pengelupasan dini: AFM (permukaan utuh) menunjukkan retak mikro dan kekasaran awal; SEM cross-section BSE menampakkan celah delaminasi di antara lapisan Cr dan baja serta inklusi gelap di bawah permukaan; EDS line scan membuktikan tidak adanya oksida tebal kecuali jejak O di rongga celah [S1] [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis multi-modal; bukti konvergen; penyerahan lintas buku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan dengan tegas antara <strong>fakta teramati</strong> (tebal lapisan, unsur terdeteksi, celah), <strong>interpretasi proses</strong> (dugaan adhesi buruk), dan <strong>rujukan lintas buku</strong> (analisis modus patah ke Buku 52; uji fasa/kekerasan bulk ke Buku 55/50).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bukti konvergen dari AFM (permukaan bersih), SEM-BSE (lapisan Cr rata 25 μm namun terlepas tepat di batas inklusi oksida Al_2O_3), dan EDS mengarahkan rekomendasi teknis ke perbaikan persiapan permukaan substrat — bukan mengubah komposisi cairan plating [S1] [S3] [S4]. Latihan: sebutkan instrumen tambahan dari buku tetangga bila tim ingin memverifikasi kadar karbon baja dasar (analisis kimia bulk OES/combustion di Buku 55).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan analisis desain tegangan kontak atau fraktografi penuh (Buku 52).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan seluruh Bab 1–17 dalam satu alur kerja nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penyebab kegagalan mekanis hanya dari satu foto tanpa mengintegrasikan bukti penampang dan komposisi.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Jembatan ke Karakterisasi Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta jalan penguasaan mikroskopi lanjut dan keterkaitan lanjutan dalam seri pengujian material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan hasil Buku 51 ke metalografi optik (Buku 50), fraktografi (Buku 52), dan analisis kimia/XRD (Buku 55).</p>
  <h4>Poin bahasan</h4>
  <p>Buku 51 melengkapi kemampuan karakterisasi material insinyur mesin pada skala mikro hingga atomik. Dengan memahami fisika sinyal, batas resolusi, validasi standar ASTM E1508, dan kewaspadaan terhadap artefak, pembaca siap membaca struktur mikro secara objektif dan berkolaborasi dengan laboratorium mikroskopi modern [S1] [S2] [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi lintas buku; literasi karakterisasi; pembelajaran berlanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali proyek Anda menggunakan pertanyaan kunci: <em>apakah bukti mikroskopi ini mendukung keputusan desain, proses, atau pemeliharaan secara proporsional dan jujur terhadap ketidakpastiannya?</em></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim analisis kegagalan yang matang memulai dengan optik makro/metalografi (Buku 50), melanjutkan SEM-EDS untuk lokasi dan unsur (Buku 51), menafsirkan morfologi patah secara sistematis (Buku 52), serta memvalidasi grade paduan/fasa kristal dengan kimia bulk dan XRD (Buku 55). Latihan: buat peta ringkas satu halaman yang merangkum kapan Anda akan memakai SE, BSE, EDS, TEM, dan AFM pada proyek rekayasa Anda berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan teori dari buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 51 dan menghubungkannya ke seluruh seri Pengujian Material dan Analisis Kegagalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu teknik karakterisasi tunggal untuk menyelesaikan masalah rekayasa multi-skala.</p>
  </details>
</details>
