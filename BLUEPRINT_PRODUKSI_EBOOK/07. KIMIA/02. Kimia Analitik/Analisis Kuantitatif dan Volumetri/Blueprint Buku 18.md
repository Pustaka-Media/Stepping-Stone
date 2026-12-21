<h1>Kimia Analitik Kuantitatif: Akurasi dan Presisi</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Akurasi vs presisi; kesalahan (sistematik, random); signifikansi angka; replikasi; LOD/LOQ; aplikasi validasi metode; aplikasi di laboratorium akreditasi (ISO 17025). TIDAK membahas statistik detail (di bidang 05 KEDOKTERAN DAN ILMU KESEHATAN, rumpun Epidemiologi dan Biostatistika)</p>

<p><strong>Peta Bacaan dan Rujukan Teknis:</strong> Buku ini menyusun fondasi metrologi kimia kuantitatif dari definisi mutu pengukuran (JCGM 200:2012 dan ISO 5725-1:2023), propagasi kesalahan, disiplin angka penting, replikasi, uji signifikansi praktis (t, F, chi-kuadrat, Cochran, Dixon, Grubbs), kalibrasi linear dan penambahan baku, LOD/LOQ, anggaran ketidakpastian GUM (JCGM 100:2008 dan Eurachem/CITAC QUAM Edisi ke-3 2012), evaluasi trueness berbasis CRM dan spike recovery, protokol validasi metode ICH Q2(R2) (efektif 14 Juni 2024), kartu kendali internal, uji profisiensi ISO/IEC 17043:2023 dan ISO 13528:2022, ketertelusuran serta integritas data ALCOA+, hingga akreditasi ISO/IEC 17025:2017.</p>

<details>
<summary><h2>Bab 1: Peta Mutu Pengukuran Kuantitatif: Akurasi, Trueness, dan Presisi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memisahkan definisi metrologi akurasi, trueness, dan presisi menurut JCGM 200:2012 (VIM) serta ISO 5725-1:2023 agar istilah mutu data analitik tidak tertukar sepanjang buku.</p>

  <details>
  <summary><h3>A. Terminologi VIM 2012: nilai benar, nilai acuan, dan measurand</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan konsep measurand, nilai kuantitas benar, dan nilai kuantitas acuan dalam laporan pengujian kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi measurand sebagai besaran spesifik yang hendak diukur, lengkap dengan matriks dan kondisi fisik</li>
    <li>Perbedaan nilai benar konseptual dengan nilai acuan tersertifikasi dari bahan referensi CRM</li>
    <li>Hirarki bukti metrologi dari definisi satuan SI hingga nilai konsensus uji profisiensi</li>
    <li>Cara menuliskan pernyataan measurand yang tidak ambigu pada protokol pengujian air limbah dan pangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Measurand Y adalah besaran yang dituju (misalnya fraksi massa timbal dalam mg/kg basis kering); nilai acuan x_ref adalah hasil pengukuran yang dapat diperlakukan sebagai pembanding dengan ketidakpastian u(x_ref) yang jauh lebih kecil daripada target uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih hasil ukur terhadap nilai acuan: d = x - x_ref, lalu periksa apakah |d| melampaui batas toleransi metode atau gabungan ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan sertifikat CRM tanah dengan x_ref = 42,6 ± 0,8 mg/kg Cu (k = 2). Analis memperoleh rata-rata 41,9 mg/kg. Hitung deviasi absolut d = -0,7 mg/kg dan relatif -1,64%; bandingkan dengan ketidakpastian CRM. Latihan: rumuskan spesifikasi measurand untuk analisis kadar natrium total dalam saus kedelai.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas definisi terminologi metrologi dasar menurut JCGM 200:2012; tidak menurunkan teori estimasi parameter statistik umum atau hukum distribusi probabilitas kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi istilah untuk Bab 2 (klasifikasi kesalahan) dan Bab 14 (evaluasi trueness berbasis CRM). Sumber: JCGM 200:2012 (VIM Edisi ke-3), Bagian 2.3–2.17; Skoog dkk. (2022) Edisi ke-10, Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai terukur laboratorium sendiri sebagai nilai benar mutlak tanpa merujuk pada ketidakpastian nilai acuan tersertifikasi.</p>

  </details>

  <details>
  <summary><h3>B. Trueness versus presisi dalam kerangka ISO 5725-1:2023</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan bahwa akurasi merupakan gabungan kedekatan terhadap nilai acuan (trueness) dan kesepahaman antar-pengulangan (precision).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model aditif pengukuran dasar y = m + B + e menurut ISO 5725-1:2023</li>
    <li>Komponen bias laboratorium B dan komponen kesalahan acak e dalam kondisi pengulangan</li>
    <li>Empat skenario klasik sasaran tembak: akurat-presisi, bias-presisi, tidak bias-tidak presisi, dan bias-tidak presisi</li>
    <li>Kapan perbaikan trueness lebih mendesak daripada penurunan dispersi replikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model ISO 5725-1: y = m + B + e, dengan m = rata-rata umum, B = komponen bias metode atau laboratorium, dan e = kesalahan acak dengan rata-rata nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah masalah mutu didominasi |B| besar (pergeseran lokasi) atau varians e besar (sebaran lebar). Gunakan minimal n = 5 replikasi untuk memisahkan pola bias dari fluktuasi acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode titrasi A menghasilkan 99,8; 99,9; 99,7; 99,8; 99,8% (acuan 99,8%), sedangkan metode B menghasilkan 96,2; 96,3; 96,1; 96,2; 96,2%. Metode B berpresisi tinggi namun memiliki bias -3,6%. Latihan: klasifikasikan dua dataset kadar glukosa yang berbeda rata-rata dan rentangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi mutu pengukuran tunggal dan kelompok kecil dalam kimia analitik; tidak membahas rancangan eksperimen blok faktorial penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1A ke Bab 16 tentang kondisi keterulangan, presisi antara, dan reprodusibilitas. Sumber: ISO 5725-1:2023 Bagian 3–5; Miller &amp; Miller (2018) Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut metode dengan RSD &lt; 0,5% otomatis akurat padahal rata-ratanya meleset 4% akibat faktor pengenceran yang keliru.</p>

  </details>

  <details>
  <summary><h3>C. Tiga tingkatan presisi operasional di laboratorium analitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan perbedaan kondisi keterulangan (repeatability), presisi antara (intermediate precision), dan reprodusibilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kondisi repeatability: analis, instrumen, pereaksi, dan laboratorium sama dalam rentang waktu singkat</li>
    <li>Variabel penyumbang presisi antara: pergantian hari, analis, kolom HPLC, atau lot pereaksi</li>
    <li>Ruang lingkup reprodusibilitas lintas laboratorium sebagai indikator ketangguhan metode</li>
    <li>Hubungan ketidaksamaan umum s_r ≤ s_I ≤ s_R pada data uji kolaboratif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_r menyatakan simpangan baku keterulangan, s_I simpangan baku presisi antara (dalam satu laboratorium), dan s_R simpangan baku reprodusibilitas antar-laboratorium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks desain uji presisi minimum: 6 replikasi satu hari untuk s_r, lalu ulangi oleh analis kedua pada hari berbeda untuk s_I. Hitung rasio s_I / s_r untuk mendeteksi sensitivitas harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kadar kafein pada minuman kopi menghasilkan s_r = 0,8 mg/L dan s_I = 1,9 mg/L (rata-rata 84,0 mg/L). Rasio 2,38 menunjukkan kontribusi hari dan analis mendominasi variasi. Latihan: rancang jadwal pengambilan data untuk memisahkan efek lot pereaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada klasifikasi operasional presisi analitik; tidak mencakup analisis varians multivariat atau komponen ragam model campuran lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kuantifikasi komponen ragam pada Bab 16 dan anggaran ketidakpastian Tipe A di Bab 12. Sumber: ISO 5725-1:2023; ICH Q2(R2) (2024) Bagian 3.3.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai keterulangan dari pengulangan injeksi vial yang sama sebagai presisi metode penuh (padahal mengabaikan variasi preparasi sampel).</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan absolut, kesalahan relatif, dan bias proporsional versus konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan kesalahan absolut maupun relatif serta mengenali pola bias konstan dan bias proporsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kesalahan absolut E_a = x_i - x_t dan kesalahan relatif persen E_r = 100% × (x_i - x_t)/x_t</li>
    <li>Ciri bias konstan yang tetap sama dalam satuan massa atau volume pada seluruh rentang konsentrasi</li>
    <li>Ciri bias proporsional yang besarnya berbanding lurus dengan kadar analit</li>
    <li>Dampak kesalahan relatif pada analit kadar renik dibanding analit mayor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E_a = x_ukur - x_benar; E_r (%) = (E_a / x_benar) × 100. Untuk bias konstan E_a = c; untuk bias proporsional E_a = k·x_benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pada minimal dua level konsentrasi (rendah dan tinggi). Jika E_a konstan saat konsentrasi naik 10 kali lipat, curigai kontaminasi blanko atau kesalahan nol timbangan; jika E_r konstan, curigai salah faktor pengenceran atau kemurnian baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penimbangan endapan 0,1000 g yang kelebihan 0,0005 g memberi E_r = +0,50%, sedangkan kelebihan 0,0005 g pada 0,0100 g memberi E_r = +5,00%. Latihan: identifikasi jenis bias dari pasangan data 5,0→5,4; 25,0→25,4; 50,0→50,4 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan ukuran deviasi dasar untuk interpretasi laboratorium rutin; tidak membahas teori pendugaan bias asimtotik estimator statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis diagnostik bias sebelum masuk ke Bab 2 (sumber kesalahan sistematik) dan Bab 10 (penambahan baku). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 5; Harris &amp; Lucy (2020) Edisi ke-10, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kriteria kesalahan absolut tunggal untuk mengevaluasi metode yang rentang konsentrasinya membentang dua orde besaran.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria penerimaan mutu berbasis tujuan pakai (fitness for purpose)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas keberterimaan akurasi dan presisi berdasarkan kebutuhan keputusan analitik dan matriks sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep fitness for purpose dalam panduan Eurachem dan AOAC</li>
    <li>Perbandingan target presisi kadar mayor (RSD ≤ 1–2%), minor (≤ 5%), dan renik (≤ 10–20%)</li>
    <li>Hubungan toleransi regulasi produk dengan batas kesalahan total yang diizinkan</li>
    <li>Keseimbangan antara biaya replikasi tinggi dan risiko keputusan salah terima atau salah tolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target ketidakpastian u_target ≤ (1/3)·T hingga (1/2)·T, dengan T adalah lebar pita toleransi spesifikasi produk (setengah selisih batas atas dan batas bawah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas spesifikasi regulasi → tetapkan toleransi T → turunkan batas bias dan presisi maksimum → pilih metode analitik dan jumlah replikasi yang memenuhi anggaran tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batas kadar bahan pengawet natrium benzoat adalah 1000 mg/kg ± 50 mg/kg. Agar keputusan lulus sah, target bias ≤ 15 mg/kg dan ketidakpastian gabungan ≤ 16,7 mg/kg. Latihan: tentukan batas presisi untuk analisis kadar emas 99,5% versus residu pestisida 0,02 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan mutu analitik dengan spesifikasi teknis pengujian; tidak membahas ekonomi mikro penetapan harga jasa laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke Bab 15 (target validasi metode) dan Bab 20 (aturan keputusan ISO/IEC 17025:2017). Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012), Bagian 2; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut RSD ≤ 0,5% pada pengukuran logam berat tingkat µg/L sehingga biaya analisis melonjak tanpa manfaat keputusan teknis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kesalahan Acak versus Kesalahan Sistematik dan Propagasi Bias</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sumber kesalahan determinate (sistematik), indeterminate (acak), dan gross error (blunder) beserta cara kuantifikasi propagasinya dalam rangkaian operasi analisis kimia.</p>

  <details>
  <summary><h3>A. Klasifikasi tiga jenis kesalahan: sistematik, acak, dan blunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilah asal-usul kesalahan operasional agar tindakan korektif tepat sasaran pada sumber masalah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan sistematik (instrument, method, personal) yang memiliki arah dan magnitudo terulang</li>
    <li>Kesalahan acak tak terhindarkan yang berdistribusi simetris di sekitar nilai rata-rata</li>
    <li>Kesalahan kasar (blunder) seperti salah baca meniskus, tumpah filtrat, atau salah ketik pengenceran</li>
    <li>Strategi berbeda untuk menangani ketiganya: kalibrasi/koreksi, replikasi, dan pengendalian prosedur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Error total e_tot = e_sys + e_rand + e_gross. Replikasi menurunkan dampak e_rand sebanding 1/√n, tetapi tidak menghilangkan e_sys.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil menyimpang searah secara konsisten, lakukan audit instrumen dan blanko (koreksi e_sys). Jika menyebar simetris, perbaiki stabilitas lingkungan atau tambah n (tekan e_rand). Jika ekstrem tunggal, selidiki catatan laboratorium (e_gross).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titrasi lima ulangan menghasilkan 24,10; 24,12; 24,08; 24,11; dan 29,10 mL. Nilai 29,10 mL selisih tepat +5,00 mL (indikasi salah baca skala buret 5 mL). Latihan: petakan 6 insiden laboratorium nyata ke dalam tiga kategori kesalahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada diagnostik kesalahan pengukuran kimia; tidak membahas protokol forensik atau penyelidikan kelalaian hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan untuk Bab 8 (uji pencilan) dan Bab 14 (verifikasi bias dengan CRM). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 5; Harris &amp; Lucy (2020) Edisi ke-10, Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memperbaiki bias kalibrasi neraca analitik dengan menambah jumlah replikasi dari tiga menjadi sepuluh kali.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan instrumental, metode, dan personal dalam praktik lab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik rawan bias spesifik pada alat gelas, neraca, spektrometer, reaksi kimia, dan perilaku analis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan instrumental: toleransi labu ukur Kelas A, drift detektor, dan ketidakteraturan suhu</li>
    <li>Kesalahan metode: kelarutan endapan, reaksi samping lambat, dan kehilangan volatil saat pengabuan</li>
    <li>Kesalahan personal: bias paralaks, kepekaan warna titik akhir titrasi, dan efek pembulatan dini</li>
    <li>Cara memverifikasi masing-masing sumber lewat uji blanko, CRM, dan perbandingan dua metode independen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi volume kaca terhadap suhu referensi 20 °C: V_20 = V_T × [1 - γ_kaca(T - 20)], dengan koefisien muai volume γ_kaca ≈ 1,0×10^-5 /°C (kaca borosilikat; linear ≈ 3,3×10^-6 /°C) dan koefisien muai air γ ≈ 2,1×10^-4 /°C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar periksa sumber bias untuk alur kerja penimbangan → pelarutan → pengenceran → pengukuran. Kalibrasi ulang alat gelas dengan air deionisasi pada suhu terukur bila selisih suhu ruang melebihi ±3 °C dari 20 °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Larutan berair dipipet tepat 25,00 mL pada 28 °C menggunakan pipet gondok borosilikat yang dikalibrasi 20 °C. Pemuaian air (2,1×10^-4 × 8 = 0,168%) mendominasi pemuaian kaca (0,008%), menurunkan massa air sekitar 0,16%. Latihan: hitung galat paralaks 0,04 mL pada volume titran 10 mL dibanding 40 mL.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan prosedural kimia basah dan instrumen dasar; tidak mencakup kalibrasi elektronik tingkat komponen sirkuit.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 13 (anggaran ketidakpastian neraca dan labu ukur) serta Bab 19 (ketertelusuran kalibrasi). Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 2 &amp; Bab 3; Skoog dkk. (2022) Bab 2 &amp; Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suhu larutan saat menggunakan pipet volumetrik di laboratorium tropis bersuhu 28–30 °C tanpa koreksi densitas air.</p>

  </details>

  <details>
  <summary><h3>C. Propagasi kesalahan acak untuk penjumlahan dan pengurangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketidakpastian gabungan dari operasi penjumlahan dan selisih besaran yang tidak berkorelasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jumlah kuadrat simpangan baku absolut untuk operasi y = a + b - c</li>
    <li>Alasan mengapa kesalahan saling mengkompensasi secara kuadratik bukan penjumlahan linier</li>
    <li>Dominasi kontributor kesalahan absolut terbesar dalam penimbangan selisih (tare + sampel)</li>
    <li>Bahaya kehilangan angka penting akibat selisih dua bilangan besar yang hampir sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y = a + b - c dengan variabel independen: s_y = √(s_a² + s_b² + s_c²). Kontribusi relatif varians besaran a adalah s_a² / s_y².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh besaran ke satuan yang sama → hitung s_y dari akar jumlah kuadrat → periksa apakah satu komponen menyumbang lebih dari 80% varians total → nyatakan hasil dengan pembulatan sesuai posisi desimal s_y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Massa bruto botol + sampel = 24,5682 ± 0,0002 g; massa botol kosong = 24,5520 ± 0,0002 g. Massa bersih = 0,0162 ± √(0,0002² + 0,0002²) = 0,0162 ± 0,0003 g (RSD naik menjadi 1,75%). Latihan: hitung s_y dari selisih dua pembacaan buret V_akhir = 38,42 ± 0,02 mL dan V_awal = 0,14 ± 0,02 mL.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan variabel independen (kovarians nol); tidak membahas propagasi matriks kovarians multivariat penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 2D (perkalian/pembagian) dan Bab 12 (propagasi ketidakpastian GUM). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 6; JCGM 100:2008 Bagian 5.1.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan simpangan baku absolut secara langsung (0,0002 + 0,0002 = 0,0004 g) seolah keduanya adalah batas bias maksimum terburuk.</p>

  </details>

  <details>
  <summary><h3>D. Propagasi kesalahan pada perkalian, pembagian, dan perpangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketidakpastian relatif gabungan dari perhitungan molaritas, pengenceran bertingkat, dan hukum Beer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan jumlah kuadrat simpangan baku relatif (RSD) untuk y = (a × b) / c</li>
    <li>Pengaruh pangkat n pada fungsi y = a^n sehingga RSD_y = |n| × RSD_a</li>
    <li>Identifikasi langkah pembatas presisi (bottleneck) dalam rantai pengenceran serial</li>
    <li>Perbandingan propagasi kesalahan linier diferensial parsial dengan pendekatan sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y = a^p · b^q / c^r (independen): (s_y / y) = √[ (p·s_a/a)² + (q·s_b/b)² + (r·s_c/c)² ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung RSD setiap input → kalikan dengan eksponen absolut → kuadratkan dan jumlahkan → ambil akar untuk RSD_y → kalikan nilai y untuk memperoleh s_y absolut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ketidakpastian konsentrasi c = m / (M_r × V) untuk m = 0,5000 ± 0,0002 g (0,04%), M_r = 58,443 ± 0,002 g/mol (0,003%), V = 100,00 ± 0,08 mL (0,08%). Hasil RSD_c = √(0,04² + 0,003² + 0,08²) = 0,089%. Latihan: hitung RSD untuk pengenceran tiga tahap 10 mL ke 100 mL.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi eksplisit satu variabel output; tidak menurunkan simulasi numerik Monte Carlo (dijelaskan singkat di Bab 12F).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan ketidakpastian volumetri di Bab 13. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 3; Eurachem/CITAC QUAM Edisi ke-3 (2012), Bagian 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simpangan baku absolut sebagai ganti relatif pada rumus perkalian atau melupakan faktor eksponen pada pangkat dua.</p>

  </details>

  <details>
  <summary><h3>E. Analisis koreksi bias dan efek kesalahan gabungan dalam alur kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan bias terukur wajib dikoreksi pada hasil akhir dan bagaimana mendokumentasikan sisa biasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip koreksi bias sistematis yang diketahui secara pasti (contoh: koreksi blanko dan kalibrasi)</li>
    <li>Ketidakpastian yang tetap melekat pada nilai koreksi itu sendiri (ketidakpastian blanko atau CRM)</li>
    <li>Perbedaan antara kesalahan sistematik yang dapat dikoreksi dan yang tidak dapat dikoreksi</li>
    <li>Konsekuensi regulasi bila hasil dilaporkan tanpa keterangan apakah sudah dikoreksi recovery</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil terkoreksi: x_corr = x_raw - b_blank (bias aditif) atau x_corr = x_raw / R (bias multiplikatif), dengan R = recovery.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah koreksi signifikan secara statistik (|d| &gt; 2·u_d) → terapkan koreksi hanya jika sumber kimianya dipahami jelas → propagasikan ketidakpastian faktor koreksi ke u_c(x_corr) → catat status koreksi pada laporan uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel memiliki kadar mentah 10,4 mg/kg dengan blanko metode 0,6 ± 0,1 mg/kg. Nilai terkoreksi adalah 9,8 mg/kg dengan ketidakpastian komponen blanko ikut terhitung. Latihan: evaluasi dua kasus koreksi recovery 88% (tervalidasi) vs 98% (tidak signifikan berbeda dari 100%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menguraikan aturan praktis koreksi dalam kimia analitik; tidak membahas rekayasa balik perumusan hukum pangan antar-negara.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 14 (CRM dan spike recovery) serta Bab 20 (format laporan ISO/IEC 17025:2017). Sumber: JCGM 100:2008 Bagian 3.2.4; Eurachem/CITAC QUAM Edisi ke-3 (2012), Bagian 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi sinyal blanko rata-rata dari hasil sampel tanpa memasukkan simpangan baku blanko ke dalam ketidakpastian akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Angka Penting, Pembulatan, dan Disiplin Satuan Kuantitatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguatkan konsistensi pelaporan numerik agar jumlah digit yang dilaporkan mencerminkan resolusi instrumen dan ketidakpastian analitik yang sebenarnya.</p>

  <details>
  <summary><h3>A. Aturan angka penting pada pengukuran langsung dan bilangan eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah angka penting yang sah dari pembacaan instrumen analog, digital, dan faktor stoikiometri eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status angka nol di depan (leading zeros), nol di tengah (captive zeros), dan nol di akhir (trailing zeros)</li>
    <li>Notasi ilmiah untuk menghilangkan ambiguitas angka nol penutup pada bilangan bulat</li>
    <li>Bilangan eksak (faktor pengenceran hitung, koefisien reaksi, massa molar berbasis definisi) memiliki angka penting tak hingga</li>
    <li>Pembacaan meniskus buret 50 mL dengan skala 0,1 mL wajib diestimasi hingga 0,01 mL</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka penting = seluruh digit yang diketahui pasti ditambah tepat satu digit perkiraan terakhir. Bilangan eksak tidak membatasi angka penting hasil perhitungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah besaran berasal dari pengukuran (terbatas presisi) atau hitungan/definisi eksak → konversi bilangan bulat ambigu ke notasi ilmiah → catat resolusi terkecil alat sebelum menyimpan data mentah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai 0,00450 g memiliki 3 angka penting (4, 5, dan 0 terakhir). Nilai 1200 mg/L ambigu sehingga ditulis 1,20 × 10^3 mg/L untuk menyatakan 3 angka penting. Latihan: tentukan angka penting dari 8 data gravimetri dan pembacaan pH meter.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada disiplin angka penting laboratorium kimia; tidak membahas representasi floating-point IEEE 754 dalam ilmu komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat ketepatan pelaporan hasil pada Bab 3B–3E dan Bab 13. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 3; Skoog dkk. (2022) Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung angka konversi 1000 mL/L sebagai bilangan 1 angka penting sehingga membulatkan hasil akhir secara drastis.</p>

  </details>

  <details>
  <summary><h3>B. Aturan angka penting untuk operasi penjumlahan, pengurangan, perkalian, dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan pembatasan digit secara akurat pada rumus kimia termasuk pH, pKa, dan absorbansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan dan pengurangan ditentukan oleh posisi desimal paling kiri yang paling tidak pasti</li>
    <li>Perkalian dan pembagian ditentukan oleh jumlah angka penting paling sedikit dari faktor pengukur</li>
    <li>Fungsi logaritma (pH = -log[H+]): jumlah angka penting argumen menentukan jumlah digit di belakang koma</li>
    <li>Fungsi antilogaritma ([H+] = 10^-pH): jumlah desimal pH menentukan jumlah angka penting konsentrasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pH = 4,72 (2 digit desimal/mantisa), maka [H+] = 10^-4,72 = 1,9 × 10^-5 M (2 angka penting). Sebaliknya [H+] = 3,25 × 10^-3 M menghasilkan pH = 2,488.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan urutan operasi campuran → catat digit signifikan sementara (tahan minimal 2 digit ekstra) → terapkan batas desimal/angka penting hanya saat pelaporan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung pH dari [H+] = 4,5 × 10^-6 M → pH = 5,34678... → dilaporkan 5,35 (2 digit desimal). Jika dihitung ulang dari pH = 5,35, [H+] = 4,5 × 10^-6 M. Latihan: kerjakan perhitungan campuran (12,45 - 12,10) × 0,1045 / 2,000.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup operasi aritmetika kimia analitik umum; tidak membahas analisis kesalahan pembulatan numerik pada aljabar matriks besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang perhitungan volumetri, pH, dan kurva kalibrasi di Bab 9 dan Bab 13. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 3; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai pH = 7,42 memiliki tiga angka penting sehingga menuliskan [H+] = 3,80 × 10^-8 M (seharusnya 3,8 × 10^-8 M).</p>

  </details>

  <details>
  <summary><h3>C. Strategi penyimpanan digit penjaga dan aturan pembulatan genap (round-to-even)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah akumulasi galat pembulatan bertahap (rounding drift) dengan mempertahankan digit ekstra hingga tahap akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pembulatan setiap langkah antara menimbulkan bias kumulatif pada spreadsheet</li>
    <li>Prinsip round-half-to-even (banker&#x27;s rounding) untuk menghilangkan bias ke atas pada angka tepat 5</li>
    <li>Penyimpanan minimal dua digit ekstra selama kalkulasi berantai pada Python atau Excel</li>
    <li>Perbedaan pembulatan untuk nilai hasil ukur dengan pembulatan untuk ketidakpastian (aturan atas 1–2 digit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika digit yang akan dibuang tepat 5 diikuti nol: bulatkan ke digit genap terdekat (2,345 → 2,34; 2,355 → 2,36).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan seluruh perhitungan pada ketelitian penuh mesin → bulatkan ketidakpastian menjadi 1 atau 2 angka penting terlebih dahulu → samakan posisi desimal nilai rata-rata dengan digit terakhir ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai mentah 14,2648 ± 0,0319 mg/L. Ketidakpastian dibulatkan ke 2 angka penting: 0,032 (3 desimal). Rata-rata disamakan menjadi 14,265 ± 0,032 mg/L. Latihan: bandingkan hasil akhir dua langkah yang dibulatkan dini dengan perhitungan tanpa pembulatan antara.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsistensi pelaporan analitik; tidak mengatur standar pembulatan pajak atau akuntansi keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam laporan akhir ketidakpastian Bab 13 dan aturan keputusan Bab 20. Sumber: JCGM 100:2008 Bagian 7.2.6; Skoog dkk. (2022) Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan rata-rata ke 2 desimal sambil melaporkan ketidakpastian 4 desimal (misalnya 12,45 ± 0,0124 mg/L).</p>

  </details>

  <details>
  <summary><h3>D. Disiplin satuan SI, awalan metrik, dan konversi ppm, ppb, ppt tanpa ambigu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penulisan satuan konsentrasi berbasis massa/massa, massa/volume, dan volume/volume selalu eksplisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan satuan SI murni (mol/m^3, kg/m^3) dan satuan non-SI yang diterima (L, mL, mol/L, mg/kg)</li>
    <li>Bahaya ambiguitas istilah ppm dan ppb tanpa menjelaskan basisnya (b/b, b/v, atau v/v)</li>
    <li>Konversi benar pada larutan berair encer vs matriks kental berkerapatan selain 1,00 g/mL</li>
    <li>Aturan spasi dan penulisan miring/tegak simbol satuan sesuai BIPM SI Brochure</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk larutan berkerapatan ρ: mg/L = (mg/kg) × ρ(kg/L). Istilah 1 ppm (b/b) = 1 mg/kg = 1 µg/g; 1 ppb (b/v) = 1 µg/L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti label ppm/ppb dengan mg/kg, µg/kg, mg/L, atau µg/L → nyatakan basis kering (dry weight) atau basah (as received) → periksa analisis dimensional pada setiap langkah perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Minyak goreng (ρ = 0,91 g/mL) mengandung 1,0 mg/kg antioksidan (b/b). Dalam basis volume (b/v), konsentrasinya 1,0 × 0,91 = 0,91 mg/L, bukan 1,0 mg/L. Latihan: konversi 0,045% b/b menjadi mg/kg, µg/g, dan mg/L untuk larutan etanol 40% (ρ = 0,935 g/mL).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satuan konsentrasi kimia analitik; tidak membahas sistem satuan imperial rekayasa mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan baku CRM (Bab 14) dan sertifikat pengujian ISO/IEC 17025 (Bab 20). Sumber: BIPM SI Brochure Edisi ke-9 (2019); Harvey (2021) Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan &#x27;25 ppm&#x27; pada laporan analisis tanah atau minyak tanpa keterangan basis kering/basah maupun basis massa/volume.</p>

  </details>

  <details>
  <summary><h3>E. Penyelarasan digit laporan hasil terhadap ketidakpastian diperluas U</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan nilai akhir beserta ketidakpastian dalam format metrologi baku yang konsisten dan mudah dibaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi EURACHEM: laporkan U dengan 1 atau maksimal 2 angka penting</li>
    <li>Pemilihan 2 angka penting untuk U ketika digit pertamanya adalah 1 atau 2 (misalnya ±0,14 vs ±0,1)</li>
    <li>Penyelarasan posisi desimal terakhir nilai x terhadap posisi desimal terakhir U</li>
    <li>Penulisan satuan dan faktor cakupan k (biasanya k = 2 untuk kepercayaan ~95%) dalam satu kalimat lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baku: x = (nilai ± U) satuan (k = 2, tingkat kepercayaan sekitar 95%). Jika x = 0,004567 dan U = 0,000231, tulis (4,57 ± 0,23) × 10^-3 atau 0,00457 ± 0,00023.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung U = k·u_c → periksa apakah digit signifikan pertama U bernilai kecil (1–2) → bulatkan ke atas (konservatif) bila berada di batas ambang → paskan desimal x → tambahkan keterangan k dan basis sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata kadar Fe = 15,4100 mg/L dengan u_c = 0,082 mg/L dan k = 2 memberi U = 0,164 mg/L. Dilaporkan sebagai 15,41 ± 0,16 mg/L (k = 2). Latihan: rapikan 5 laporan mentah yang tidak konsisten jumlah desimalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengatur format presentasi angka analitik; tidak mengatur tata letak grafis sertifikat PDF perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus kuantifikasi numerik dan terhubung langsung ke Bab 13 dan Bab 20. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012), Bagian 9; JCGM 100:2008 Bagian 7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan angka ± hanya sebagai simpangan baku replikasi tanpa menyebutkan apakah itu s, SE, atau U (k = 2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Replikasi, Rata-Rata, Median, Simpangan Baku, dan %RSD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan ukuran pemusatan dan penyebaran pada sampel berukuran kecil khas laboratorium kimia (n = 3–10) beserta perbedaan kritis antara simpangan baku dan galat baku rata-rata.</p>

  <details>
  <summary><h3>A. Rata-rata aritmetika versus median pada dataset kecil berpotensi pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ukuran pemusatan yang sesuai antara mean dan median ketika jumlah replikasi terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat rata-rata aritmetika (x̄) yang efisien untuk data simetris namun peka terhadap nilai ekstrem</li>
    <li>Sifat median yang tahan (robust) terhadap satu nilai mencurigakan pada n = 3 atau n = 5</li>
    <li>Perhitungan median untuk jumlah data ganjil dan genap pada sampel kimia</li>
    <li>Penggunaan selisih |x̄ - median| sebagai indikator awal adanya kemencengan data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x̄ = (1/n) ∑ x_i. Untuk n ganjil, median adalah nilai ke-(n+1)/2 setelah diurutkan; untuk n genap, rata-rata nilai ke-n/2 dan ke-(n/2)+1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data dari terkecil ke terbesar → hitung x̄ dan median secara berdampingan → jika keduanya berbeda signifikan dibanding sebaran normal, selidiki potensi pencilan sebelum merata-ratakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima pembacaan kadar timbal: 15,42; 15,38; 15,45; 15,39; 15,41 mg/L memberi x̄ = 15,4100 mg/L dan median = 15,41 mg/L. Jika data kelima salah ketik menjadi 18,41, x̄ melonjak ke 16,01 sementara median tetap 15,42. Latihan: evaluasi dataset nitrat n = 4 dan n = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ringkasan deskriptif replikasi kimia; tidak membahas teori estimator M-Huber tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar sebelum uji pencilan Dixon dan Grubbs pada Bab 8. Sumber: Miller &amp; Miller (2018) Bab 2; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu membuang satu angka yang tampak berbeda tanpa dokumentasi atau hanya menggunakan rata-rata pada dataset terkontaminasi blunder.</p>

  </details>

  <details>
  <summary><h3>B. Simpangan baku sampel (s) dengan koreksi Bessel (n - 1) versus populasi (σ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa analisis laboratorium wajib memakai pembagi n - 1 dan konsep derajat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan parameter populasi σ (n tak hingga) dengan statistik sampel s (n terbatas)</li>
    <li>Alasan matematis derajat bebas (df = n - 1) akibat rata-rata sampel diestimasi dari data yang sama</li>
    <li>Dampak bias underestimate bila secara keliru memakai fungsi STDEV.P pada n = 3</li>
    <li>Hubungan varians sampel s² sebagai besaran aditif dalam penggabungan ragam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s = √[ ∑(x_i - x̄)² / (n - 1) ], sedangkan σ = √[ ∑(x_i - µ)² / N ]. Rasio s/σ_p pada n = 3 adalah √(3/2) ≈ 1,225.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan rumus kalkulator atau Excel menggunakan STDEV.S (bukan STDEV.P) → catat derajat bebas df = n - 1 → gunakan s² (bukan s) ketika menggabungkan variasi dari beberapa sumber independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk [15,42; 15,38; 15,45; 15,39; 15,41] mg/L Fe: jumlah kuadrat deviasi = 0,0030; dengan n - 1 = 4, s = 0,0274 mg/L. Jika salah membagi 5, diperoleh 0,0245 mg/L (terlalu kecil 10,6%). Latihan: hitung galat relatif STDEV.P dibanding STDEV.S untuk n = 2, 3, 5, dan 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Menerapkan rumus deskriptif sampel standar; tidak menurunkan bukti ekspektasi tak bias E[s²] = σ² secara aljabar penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan CI (Bab 5), uji t dan F (Bab 6–7), serta evaluasi Tipe A (Bab 12). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 6; Miller &amp; Miller (2018) Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih tombol σ (STDEV.P) di kalkulator ilmiah untuk 3–5 replikasi laboratorium sehingga ketidakpastian terlalu optimistis.</p>

  </details>

  <details>
  <summary><h3>C. Koefisien variasi atau simpangan baku relatif (%RSD) dan rentang (range)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan %RSD untuk membandingkan presisi lintas orde konsentrasi serta rentang cepat untuk kendali rutin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi RSD = s / |x̄| dan %RSD = 100% × (s / |x̄|)</li>
    <li>Keunggulan %RSD saat membandingkan presisi analit kadar 10% dengan analit kadar 10 mg/kg</li>
    <li>Keterbatasan %RSD ketika rata-rata mendekati nol (misalnya hasil blanko metode)</li>
    <li>Penggunaan rentang w = x_max - x_min dan estimasi cepat s dari faktor d_2 untuk n kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>%RSD = (s / x̄) × 100%. Rentang relatif RPD (%) = 100% × |x_1 - x_2| / [(x_1 + x_2)/2] khusus untuk duplo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2 gunakan RPD; untuk n ≥ 3 gunakan %RSD. Jangan menghitung %RSD untuk konsentrasi mendekati nol atau blanko yang menghasilkan nilai negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset Ca [12,18; 12,24; 12,21; 12,15; 12,27] mg/L memberi x̄ = 12,2100 mg/L, s = 0,0474 mg/L, dan %RSD = 0,39%. Dataset Fe (x̄ = 15,4100; s = 0,0274) memiliki %RSD = 0,18%. Latihan: hitung RPD untuk duplo 84,2 dan 86,0 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan penggunaan praktis %RSD dan RPD di kimia analitik; tidak membahas rasio sebaran nonparametrik lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan evaluasi presisi validasi metode (Bab 15) dan kartu rentang (Bab 17). Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; ISO 5725-1:2023.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan %RSD = 240% pada pengukuran air blanko dekat nol sebagai bukti bahwa metode sangat tidak presisi.</p>

  </details>

  <details>
  <summary><h3>D. Simpangan baku gabungan (pooled standard deviation, s_pooled)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan data replikasi kecil dari beberapa sampel sejenis guna memperbesar derajat bebas estimasi presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sah penggabungan varians: sampel memiliki matriks dan kisaran konsentrasi sejenis (homoskedastisitas)</li>
    <li>Formula s_pooled untuk k set sampel berukuran sama maupun berbeda</li>
    <li>Manfaat peningkatan derajat bebas total df = ∑(n_i - 1) = N - k untuk mempersempit interval kepercayaan</li>
    <li>Kapan dilarang menggabungkan (jika presisi berubah proporsional terhadap konsentrasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_pooled = √[ ∑((n_i - 1)·s_i²) / ∑(n_i - 1) ], dengan derajat bebas gabungan df_p = ∑(n_i - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa varians antar-set sebanding (uji F atau inspeksi %RSD) → jumlahkan kuadrat deviasi tertimbang derajat bebas → bagi dengan df total → tarik akar kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga batch sampel tanah (n = 3 masing-masing) memberi s_1 = 0,42; s_2 = 0,38; s_3 = 0,45 mg/kg. Diperoleh s_pooled = √[(2·0,42² + 2·0,38² + 2·0,45²)/6] = 0,4177 mg/kg dengan df = 6. Latihan: gabungkan 4 set duplo (n = 2) dari satu hari kerja.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penggabungan ragam homogen satu faktor; tidak menguraikan analisis heteroskedastisitas tertimbang (WLS).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari perhitungan presisi keterulangan di Bab 6 (uji t dua sampel) dan Bab 16 (ISO 5725). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 6; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan rata-rata aritmetika simpangan baku secara langsung ((s_1 + s_2)/2) bukannya rata-rata tertimbang varians.</p>

  </details>

  <details>
  <summary><h3>E. Galat baku rata-rata (standard error, s/√n) versus simpangan baku (s)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ukuran variasi tiap pengukuran individu dengan ketidakpastian nilai rata-rata dari n replikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi galat baku rata-rata s_x̄ = s / √n</li>
    <li>Implikasi hukum hasil berkurang lambat: untuk memotong SE menjadi separuh, n harus naik empat kali lipat</li>
    <li>Kapan wajib melaporkan s (untuk menilai presisi metode/proses) vs s/√n (ketidakpastian mean)</li>
    <li>Bahaya menurunkan ketidakpastian secara semu dengan menggunakan s/√n saat bias mendominasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_x̄ = s / √n. Hubungan dengan ketidakpastian baku Tipe A pada GUM: u_A = s / √n (hanya jika replikasi benar-benar independen).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sasaran pernyataan: sebaran sampel individual (laporkan s) atau ketidakpastian rata-rata terukur (laporkan s/√n) → pastikan setiap replikasi mewakili preparasi independen dari awal, bukan pembacaan berulang layar alat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dataset Fe (s = 0,0274 mg/L, n = 5), galat baku rata-rata adalah 0,0274 / √5 = 0,0123 mg/L. Jika ingin SE turun ke 0,0061 mg/L dibutuhkan n = 20 replikasi. Latihan: hitung rasio efisiensi penambahan n dari 3 ke 6 dibanding dari 6 ke 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada replikasi acak independen; tidak membahas korelasi deret waktu (autokorelasi).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjadi input evaluasi Tipe A pada Bab 12 dan lebar interval kepercayaan di Bab 5. Sumber: JCGM 100:2008 Bagian 4.2.3; Miller &amp; Miller (2018) Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan n = 30 pembacaan absorbansi otomatis dari satu kuvet untuk membagi s dengan √30.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Interval Kepercayaan Rata-Rata dan Distribusi Student-t</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu penyusunan rentang keyakinan untuk rata-rata sampel analitik berukuran kecil ketika simpangan baku populasi sebenarnya tidak diketahui.</p>

  <details>
  <summary><h3>A. Penggunaan distribusi normal baku (z) saat σ populasi diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsep teoretis interval kepercayaan ideal menggunakan nilai kritis z sebelum beralih ke distribusi t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti probabilistik interval kepercayaan 95% (bukan peluang µ melompat, melainkan cakupan jangka panjang)</li>
    <li>Nilai kritis z umum: 1,645 (90%), 1,960 (95%), dan 2,576 (99%)</li>
    <li>Mengapa kondisi σ diketahui secara pasti jarang terjadi di luar metode yang sudah sangat terkarakterisasi</li>
    <li>Perbandingan lebar CI dua sisi vs batas satu sisi untuk uji kepatuhan maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI = x̄ ± z_(α/2) · (σ / √n). Pada tingkat kepercayaan 95%, α = 0,05 sehingga z_0,025 = 1,960.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah σ historis tervalidasi (df &gt; 100) tersedia → pilih tingkat kepercayaan (umumnya 95%) → hitung margin kesalahan z·σ/√n → bentuk batas bawah dan atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika σ historis HPLC untuk benzoat adalah 2,0 mg/kg dan rata-rata n = 4 adalah 498,5 mg/kg, maka CI 95% = 498,5 ± 1,96 × (2,0/√4) = 498,5 ± 2,0 mg/kg. Latihan: bandingkan lebar CI 90%, 95%, dan 99% untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep dasar rentang kepercayaan dalam kimia; tidak menurunkan pembuktian integral fungsi kepadatan Gauss.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding konseptual terhadap distribusi Student-t di Bab 5B. Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 7; Miller &amp; Miller (2018) Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor z = 1,96 secara refleks untuk sampel n = 3 atau n = 5 yang hanya diketahui nilai s-nya.</p>

  </details>

  <details>
  <summary><h3>B. Distribusi Student-t dan derajat bebas untuk sampel kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung interval kepercayaan rata-rata yang sah untuk sampel kecil (n = 2–10) dengan simpangan baku sampel s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ekor tebal distribusi t yang memperlebar rentang dibanding distribusi normal pada df kecil</li>
    <li>Tabel nilai kritis t_(α/2, df) dua sisi pada kepercayaan 95%: df=2 (4,303), df=3 (3,182), df=4 (2,776), df=9 (2,262)</li>
    <li>Konvergensi nilai t menuju z = 1,96 ketika derajat bebas meningkat melewati 30</li>
    <li>Pengaruh drastis peningkatan n dari 2 ke 4 dibanding dari 10 ke 20</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CI = x̄ ± t_(α/2, n-1) · (s / √n). Faktor pengali t mencakup ketidakpastian estimasi rata-rata sekaligus ketidakpastian estimasi s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan df = n - 1 → cari t_(0,025, df) pada tabel t dua sisi → hitung margin kesalahan ME = t·s/√n → nyatakan batas rentang dan derajat kepercayaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dataset Fe (n = 5, df = 4, x̄ = 15,4100 mg/L, s = 0,0274 mg/L), t_(0,025, 4) = 2,776. ME = 2,776 × 0,0274 / √5 = 0,0340 mg/L → CI 95% = 15,41 ± 0,03 mg/L (15,38–15,44 mg/L). Latihan: hitung ulang CI bila hanya diambil 3 replikasi pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aplikasi praktis interval t pada kimia analitik; tidak membahas penurunan matematis distribusi rasio chi-kuadrat.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari uji hipotesis t satu sampel pada Bab 6 dan faktor cakupan t pada Bab 12. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; Skoog dkk. (2022) Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kolom t satu sisi untuk menghitung interval kepercayaan dua sisi atau memakai df = n alih-alih n - 1.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan interval kepercayaan dengan jumlah replikasi minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah replikasi n yang dibutuhkan agar lebar margin kesalahan tidak melebihi batas spesifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus iteratif penentuan n menggunakan perkiraan awal σ atau s_pilot</li>
    <li>Alasan mengapa n harus dihitung ulang dengan nilai t yang sesuai setelah estimasi awal dari z</li>
    <li>Titik imbal balik praktis (diminishing returns) antara ketelitian dan waktu analisis laboratorium</li>
    <li>Contoh optimasi jumlah pengulangan dalam protokol analisis komersial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi awal: n ≥ (z_(α/2) · s / E_max)², kemudian verifikasi menggunakan t_(α/2, n-1) hingga n stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas margin kesalahan maksimum E_max → masukkan estimasi s historis → hitung nilai n pertama → uji ulang dengan t pada df = n - 1 → bulatkan ke atas ke bilangan bulat terdekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika s historis = 0,40% dan target ME pada 95% adalah ±0,50%, maka estimasi awal z = 1,96 memberi n = (1,96×0,40/0,50)² = 2,46 → 3. Cek dengan t_(0,025, 2) = 4,303: ME = 0,99% (gagal!). Coba n = 5 (t = 2,776): ME = 0,50% (memenuhi). Latihan: cari n minimum bila target E_max = ±0,30%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas desain ukuran replikasi dasar untuk satu parameter rata-rata; tidak membahas perhitungan statistical power uji klinis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5B dengan perencanaan uji validasi di Bab 15. Sumber: Miller &amp; Miller (2018) Bab 2; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai angka n dari rumus z tanpa memverifikasi ulang menggunakan nilai kritis t yang jauh lebih besar.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan interpretasi CI 95%, interval prediksi, dan interval toleransi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari salah tafsir ketika membandingkan batas rata-rata dengan satu hasil pengukuran tunggal berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CI 95% mengestimasi rentang nilai rata-rata populasi (µ), bukan sebaran tiap data tunggal baru</li>
    <li>Interval prediksi (PI) lebih lebar karena memperhitungkan variasi satu sampel mendatang</li>
    <li>Interval toleransi mencakup proporsi tertentu populasi (misalnya 95% produk) pada tingkat keyakinan tertentu</li>
    <li>Relevansi ketiga interval saat menghadapi komplain pelanggan atas satu botol sampel yang lolos uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PI satu pengamatan baru: x̄ ± t_(α/2, df) · s · √(1 + 1/n), yang selalu lebih lebar daripada CI: x̄ ± t_(α/2, df) · s · √(1/n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pertanyaan pengguna: apakah menilai rata-rata batch (pakai CI) atau memprediksi satu unit sampel acak (pakai PI) → gunakan faktor pengali √(1 + 1/n) untuk PI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika x̄ = 15,41 mg/L, s = 0,0274 mg/L, n = 5 (t = 2,776): CI 95% lebar ±0,034 mg/L, sedangkan PI 95% untuk satu sampel baru lebar ±0,083 mg/L. Latihan: tafsirkan mengapa sampel tunggal di luar CI 95% belum tentu menandakan batch cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Penekanan pada pembedaan konseptual pelaporan kimia; tidak menguraikan tabel faktor toleransi dua sisi ISO 16269.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aturan keputusan kesesuaian di Bab 20 dan interpretasi batas kendali Bab 17. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012); Skoog dkk. (2022) Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan interval kepercayaan rata-rata untuk mengklaim bahwa 95% produk individual di pabrik pasti berada di rentang tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Interval kepercayaan satu sisi untuk batas spesifikasi regulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun batas kepercayaan satu sisi atas atau bawah untuk analit yang hanya diatur oleh batas maksimum atau minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh regulasi batas maksimum residu (BMR) logam berat atau mikotoksin</li>
    <li>Contoh regulasi batas minimum kadar zat aktif dalam sediaan farmasi atau suplemen</li>
    <li>Penggunaan nilai kritis t_(α, df) penuh (bukan α/2) pada kepercayaan 95%</li>
    <li>Perbandingan konservatisme uji satu sisi terhadap uji dua sisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas satu sisi 95%: x̄ + t_(0,05, n-1)·(s/√n). Batas bawah satu sisi 95%: x̄ - t_(0,05, n-1)·(s/√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah risiko ketidakpatuhan hanya di satu arah → gunakan α penuh pada ekor yang relevan → bandingkan batas kepercayaan tersebut terhadap ambang regulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kadar arsenik air minum (maks 10,0 µg/L) dari 4 ulangan memberi x̄ = 9,2 µg/L, s = 0,6 µg/L. Dengan t_(0,05, 3) = 2,353, batas atas satu sisi 95% = 9,2 + 2,353×(0,6/2) = 9,91 µg/L (masih di bawah 10,0). Latihan: uji batas minimum kadar vitamin C ≥ 500 mg/tablet.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penggunaan analitik regulasi; tidak mengulas perdebatan hukum perlindungan konsumen lintas yurisdiksi.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan guard band dan aturan keputusan pada Bab 20. Sumber: Miller &amp; Miller (2018) Bab 3; Eurachem/CITAC Guide Use of Uncertainty Information (2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan uji satu sisi sesudah melihat arah data (post-hoc) demi meloloskan sampel yang gagal pada uji dua sisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Uji Signifikansi Akurasi: t-Test Satu Sampel dan Dua Sampel</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan penerapan praktis uji Student-t untuk membuktikan ada tidaknya bias nyata terhadap CRM maupun perbedaan hasil antara dua metode atau dua analis.</p>

  <details>
  <summary><h3>A. Kerangka uji hipotesis analitik: H0, H1, nilai p, dan kesalahan Tipe I/II</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hipotesis nol dan alternatif secara presisi untuk pertanyaan verifikasi metode kimia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis nol H0 (tidak ada bias atau tidak ada beda nyata) vs alternatif H1</li>
    <li>Arti risiko α (kesalahan Tipe I: menolak metode yang sebenarnya akurat) umumnya 0,05</li>
    <li>Arti risiko β (kesalahan Tipe II: meloloskan metode yang sebenarnya bias) dan daya uji (1 - β)</li>
    <li>Interpretasi nilai p sebagai bukti kompatibilitas data terhadap H0, bukan bukti pasti H0 benar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tolak H0 apabila |t_hitung| &gt; t_kritis(α, df) atau apabila p-value &lt; α. Kesalahan Tipe I = P(Tolak H0 | H0 benar) = α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan hipotesis sebelum mengambil data → pilih taraf nyata α → hitung statistik uji → laporkan p-value aktual beserta beda rata-rata dan interval kepercayaannya (bukan sekadar &#x27;signifikan&#x27; atau &#x27;tidak&#x27;).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah uji bias memberi selisih +0,08% dengan p = 0,042 (tolak H0 pada α = 0,05), padahal toleransi industri adalah ±0,50%. Latihan: bedakan signifikansi statistik dari signifikansi analitik praktis pada 3 skenario pengujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada keputusan pengujian mutu kimia rutin; tidak membahas koreksi multi-pengujian Bonferroni skala genomik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan metodologis untuk Bab 6B–6E dan Bab 7 (uji F). Sumber: Miller &amp; Miller (2018) Bab 3; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan &#x27;metode terbukti 100% bebas bias&#x27; hanya karena uji t menghasilkan p = 0,18 pada sampel kecil n = 3.</p>

  </details>

  <details>
  <summary><h3>B. Uji t satu sampel untuk membandingkan rata-rata dengan nilai CRM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keberadaan kesalahan sistematik dengan membandingkan rata-rata terukur terhadap nilai bersertifikat µ0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formula t_hitung untuk membandingkan x̄ terhadap nilai acuan µ0</li>
    <li>Syarat penting: kapan ketidakpastian CRM u(µ0) dapat diabaikan vs harus digabungkan</li>
    <li>Evaluasi menggunakan pendekatan angka En / ERM Application Note 1 untuk CRM berketidakpastian besar</li>
    <li>Pengambilan kesimpulan perbaikan bila terdeteksi bias signifikan secara statistik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_hitung = |x̄ - µ0| / (s / √n) dengan df = n - 1. Jika u_CRM tidak dapat diabaikan, gunakan u_gab = √(s²/n + u_CRM²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur CRM dengan prosedur rutin (n ≥ 5) → hitung x̄ dan s → hitung t_hitung → bandingkan dengan t_(0,025, n-1) → periksa apakah selisihnya memiliki arti praktis terhadap target spesifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CRM kolesterol bersertifikat µ0 = 200,0 mg/dL diukur 5 kali menghasilkan x̄ = 197,8 mg/dL, s = 1,8 mg/dL. Diperoleh t_hitung = |197,8 - 200,0| / (1,8/√5) = 2,733. Karena t_(0,025, 4) = 2,776, tidak ada bukti bias signifikan pada α = 0,05. Latihan: uji ulang bila n = 6 memberi hasil sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup pengujian rata-rata terhadap satu nilai acuan; tidak membahas analisis tren jangka panjang pada kartu kendali.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Bab 14 (evaluasi trueness dengan CRM) dan Bab 18 (skor Z uji profisiensi). Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 7; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidakpastian sertifikat CRM yang ternyata sebanding dengan simpangan baku pengujian laboratorium.</p>

  </details>

  <details>
  <summary><h3>C. Uji t dua sampel independen dengan varians setara (homoskedastik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rata-rata hasil dua metode analitik independen setelah kesetaraan varians diverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan uji F pendahulu untuk memastikan s_1² dan s_2² homogen</li>
    <li>Penggunaan s_pooled sebagai estimasi varians gabungan yang lebih stabil</li>
    <li>Derajat bebas df = n_1 + n_2 - 2 untuk uji dua sampel bebas</li>
    <li>Penerapan pada validasi metode alternatif terhadap metode referensi baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_hitung = |x̄_1 - x̄_2| / [ s_pooled · √(1/n_1 + 1/n_2) ], dengan s_pooled = √[ ((n_1-1)s_1² + (n_2-1)s_2²) / (n_1 + n_2 - 2) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua dataset independen → jalankan uji F terlebih dahulu → hitung s_pooled → hitung t_hitung → bandingkan dengan t_kritis(α/2, df).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode spektrofotometri (n = 4): x̄_1 = 24,5; s_1 = 0,4. Metode HPLC (n = 5): x̄_2 = 24,9; s_2 = 0,3. Diperoleh s_pooled = 0,346 dan t_hitung = 0,4 / [0,346 × √(0,45)] = 1,72 (df = 7, t_kritis = 2,365) → tidak berbeda nyata. Latihan: uji perbandingan kadar protein dua analis baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan varians homogen dan sampel tidak berpasangan; tidak digunakan untuk sampel yang sama diukur dua kali.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke Bab 7 (uji F) sebelum menjalankan pengujian kesetaraan rata-rata. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji t dua sampel bebas untuk membandingkan data sampel air yang sama yang diukur oleh dua metode (seharusnya uji berpasangan).</p>

  </details>

  <details>
  <summary><h3>D. Uji t Welch untuk dua sampel dengan varians tidak setara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani perbandingan rata-rata dua metode ketika uji F menunjukkan presisi keduanya berbeda nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rumus pooled t menjadi tidak valid saat s_1² jauh berbeda dari s_2²</li>
    <li>Rumus statistik uji Welch tanpa menggabungkan varians</li>
    <li>Aproksimasi derajat bebas Welch-Satterthwaite yang sering menghasilkan angka desimal</li>
    <li>Strategi pembulatan konservatif ke bawah untuk pembacaan tabel t manual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_Welch = |x̄_1 - x̄_2| / √(s_1²/n_1 + s_2²/n_2); df ≈ [ (s_1²/n_1 + s_2²/n_2)² ] / [ (s_1²/n_1)²/(n_1-1) + (s_2²/n_2)²/(n_2-1) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan ketika uji F menolak kesetaraan varians → hitung penyebut dari masing-masing ragam/n → hitung df Welch-Satterthwaite dan bulatkan ke bawah → bandingkan terhadap t_kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode klasik (n = 5): x̄_1 = 50,2; s_1 = 1,5. Metode otomatis (n = 6): x̄_2 = 51,0; s_2 = 0,2. Karena F = 56,25 (sangat signifikan), gunakan Welch: t = 0,8 / √(0,45 + 0,0067) = 1,18 dengan df ≈ 4,1 (pakai df = 4, t_kritis = 2,776). Latihan: hitung ulang perbandingan dua detektor berbeda sensitivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua kelompok tak berpasangan dengan varians timpang; tidak menguraikan uji nonparametrik Mann-Whitney.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur wajib setelah Bab 7 mendeteksi ketidaksetaraan presisi. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; Skoog dkk. (2022) Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan s_pooled meski s_1 sepuluh kali lebih besar dari s_2 sehingga tingkat kesalahan Tipe I melambung.</p>

  </details>

  <details>
  <summary><h3>E. Uji t berpasangan (paired t-test) pada sampel identik lintas konsentrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi perbedaan sistematis antara dua metode menggunakan himpunan sampel yang beragam konsentrasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan uji berpasangan dalam menyingkirkan variasi antar-sampel matriks</li>
    <li>Transformasi pasangan data (x_i, y_i) menjadi vektor selisih tunggal d_i = x_i - y_i</li>
    <li>Uji hipotesis nol H0: µ_d = 0 dengan derajat bebas df = n - 1</li>
    <li>Kapan uji berpasangan lebih tajam dibandingkan regresi Orthogonal atau Bland-Altman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_paired = |d̄| / (s_d / √n), dengan d̄ = rata-rata selisih d_i dan s_d = simpangan baku dari n nilai selisih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun pasangan data pada sampel yang sama → hitung d_i untuk tiap sampel → periksa apakah d_i tampak konstan (bukan membesar proporsional) → hitung d̄, s_d, dan t_paired.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima sampel air dengan kadar Cl- berbeda (10 hingga 120 mg/L) dianalisis dengan Mohr dan ion kromatografi menghasilkan selisih d = [+0,4; +0,6; +0,2; +0,5; +0,3] mg/L. Didapat d̄ = 0,40 mg/L, s_d = 0,158 mg/L, t = 5,66 &gt; t_(0,025, 4) = 2,776 → ada bias positif nyata pada Mohr. Latihan: uji data kadar SO4²- pada 6 sampel sungai.</p>

  <h4>Batas Cakupan</h4>
  <p>Paling tepat untuk mendeteksi bias konstan; untuk bias proporsional kombinasikan dengan regresi linear (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan validasi perbandingan metode di Bab 15. Sumber: Miller &amp; Miller (2018) Bab 3; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji t berpasangan padahal selisih d_i membesar sepuluh kali lipat dari sampel rendah ke tinggi sehingga mengaburkan bias proporsional.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Perbandingan Presisi (F-Test) dan Kesetaraan Varians</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan uji F Fisher untuk membandingkan presisi dua metode, dua analis, atau dua instrumen secara objektif sebelum menggabungkan varians.</p>

  <details>
  <summary><h3>A. Prinsip distribusi F dan rasio dua varians sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami struktur distribusi F yang tidak simetris dan perannya sebagai uji kesetaraan presisi dua dataset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio F = s_1² / s_2² dengan s_1² ≥ s_2² agar nilai F selalu ≥ 1</li>
    <li>Ketergantungan bentuk kurva F pada pasangan derajat bebas pembilang (df_1) dan penyebut (df_2)</li>
    <li>Hipotesis nol H0: σ_1² = σ_2² vs alternatif satu sisi atau dua sisi</li>
    <li>Kepekaan uji F terhadap ketidaknormalan distribusi data kimia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>F_hitung = s_besar² / s_kecil², dengan df_1 = n_besar - 1 dan df_2 = n_kecil - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung varians masing-masing kelompok → tempatkan varians lebih besar sebagai pembilang → tentukan df_1 dan df_2 dengan tepat → baca tabel F sesuai sifat uji (satu sisi vs dua sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua set uji keseragaman menghasilkan s_A = 0,62 (n = 6, df = 5) dan s_B = 0,31 (n = 5, df = 4). Maka F_hitung = 0,62² / 0,31² = 4,00 dengan df_1 = 5, df_2 = 4. Latihan: periksa perbedaan nilai kritis bila df pembilang dan penyebut tertukar.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perbandingan presisi dua kelompok sampel normal; tidak membahas uji kesetaraan ragam banyak kelompok (Bartlett/Levene).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat awal sebelum memilih rumus pooled t atau Welch t di Bab 6. Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 7; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan simpangan baku (s) langsung ke dalam rumus rasio F tanpa menguadratkannya menjadi varians (s²).</p>

  </details>

  <details>
  <summary><h3>B. Uji F satu sisi versus dua sisi dan pembacaan tabel kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal membaca tabel F satu sisi untuk pertanyaan perbandingan dua arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pertanyaan &#x27;apakah metode baru lebih presisi?&#x27; (satu sisi) vs &#x27;apakah presisi keduanya berbeda?&#x27; (dua sisi)</li>
    <li>Penyesuaian taraf nyata: untuk uji dua sisi pada α = 0,05, gunakan tabel F pada α = 0,025</li>
    <li>Risiko menukar posisi kolom df_1 (pembilang) dan baris df_2 (penyebut)</li>
    <li>Penggunaan fungsi spreadsheet F.DIST.RT dan F.INV.RT untuk nilai p eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua sisi α = 0,05: tolak H0 bila F_hitung &gt; F_kritis(0,025; df_1, df_2). Uji satu sisi α = 0,05: tolak H0 bila F_hitung &gt; F_kritis(0,05; df_1, df_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan arah hipotesis sebelum mengolah data → pastikan rasio ≥ 1 → pilih tabel α/2 (dua sisi) atau α (satu sisi) → cocokkan kolom df_1 dan baris df_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perbandingan metode baru vs lama (df_1 = 5, df_2 = 4), F_kritis(0,05; 5,4) = 6,26 (satu sisi) sedangkan F_kritis(0,025; 5,4) = 9,36 (dua sisi). Karena F_hitung = 4,00, keduanya gagal menolak H0. Latihan: hitung p-value eksak dua sisi untuk F = 7,12 (df 4, 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengatur keputusan berbasis tabel F klasik; tidak membahas uji F simultan dalam ANOVA satu arah lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi keseragaman kinerja instrumen baru pada validasi metode (Bab 15). Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; Harvey (2021) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai F_kritis satu sisi (0,05) saat mengevaluasi apakah dua analis memiliki presisi yang berbeda secara umum.</p>

  </details>

  <details>
  <summary><h3>C. Daya uji F yang lemah pada sampel kecil (n = 3–5)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari keterbatasan sensitivitas uji F pada jumlah replikasi kecil sehingga tidak menyimpulkan kesetaraan secara gegabah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Besarnya nilai kritis F pada df kecil (misalnya F_kritis 0,025 untuk df 2,2 adalah 39,0)</li>
    <li>Implikasi bahwa perbedaan presisi hingga faktor 5 kali lipat kerap tidak terdeteksi pada n = 3</li>
    <li>Strategi menggabungkan data historis untuk menaikkan derajat bebas penyebut</li>
    <li>Evaluasi praktis rasio RSD secara bersamaan dengan hasil uji F</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk df_1 = df_2 = 3, F_kritis(0,025) = 15,44; artinya s_1 harus hampir 4 kali lipat s_2 (√15,44 = 3,93) agar dinyatakan berbeda nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan jumlah sampel memadai (ideal n ≥ 8–10) bila tujuan utama studi adalah membandingkan presisi; jika n kecil, catat keterbatasan daya uji F dalam laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis A memperoleh s = 0,80 (n = 3) dan Analis B memperoleh s = 0,25 (n = 3). Rasio F = 10,24 &lt; 39,0 sehingga secara statistik belum signifikan meski secara operasional variasi A 3,2 kali lebih buruk. Latihan: bandingkan F_kritis saat n dinaikkan menjadi 6 dan 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan interpretasi analitik daya uji F; tidak menurunkan kurva operating characteristic non-sentral F.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan penentuan jumlah replikasi Bab 5C dan uji keterulangan Bab 16. Sumber: Miller &amp; Miller (2018) Bab 3; ISO 5725-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim metode baru &#x27;memiliki presisi persis sama dengan metode baku&#x27; berdasarkan tiga ulangan yang memberi F = 8,5.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan varians dengan standar presisi target (uji chi-kuadrat)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan simpangan baku laboratorium dengan batas simpangan baku acuan σ_0 yang ditetapkan metode resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan distribusi χ² saat membandingkan satu varians sampel s² terhadap nilai target σ_0²</li>
    <li>Struktur uji satu sisi untuk membuktikan bahwa s tidak melebihi batas atas presisi</li>
    <li>Penerapan pada verifikasi kinerja metode (method verification) menurut dokumen ISO</li>
    <li>Perbedaan antara membandingkan dua sampel acak (uji F) dan satu sampel terhadap batas tetap (uji χ²)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>χ²_hitung = (n - 1) · s² / σ_0² dengan derajat bebas df = n - 1. Tolak H0: σ ≤ σ_0 bila χ²_hitung &gt; χ²_kritis(α, df).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil batas σ_0 dari metode standar atau spesifikasi pelanggan → jalankan n replikasi independen → hitung χ²_hitung → bandingkan dengan nilai kritis ekor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode resmi menetapkan σ_r = 0,50 mg/L. Laboratorium memperoleh s = 0,68 mg/L dari n = 6 (df = 5). Maka χ² = 5 × 0,68² / 0,50² = 9,248. Nilai χ²_(0,05, 5) = 11,07 sehingga hasil masih dapat diterima. Latihan: hitung nilai s maksimum yang masih lolos untuk n = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas uji chi-kuadrat satu varians; tidak membahas uji kecocokan frekuensi tabel kontingensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang protokol verifikasi metode sebelum laboratorium diakreditasi ISO/IEC 17025 (Bab 20). Sumber: ISO 5725-6; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan s sampel secara langsung terhadap σ_0 tanpa memperhitungkan ketidakpastian sampling melalui uji χ².</p>

  </details>

  <details>
  <summary><h3>E. Alternatif perbandingan presisi lintas laboratorium berbasis uji Cochran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah satu laboratorium atau satu set replikasi memiliki varians yang jauh lebih besar dibanding kelompok lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep statistik uji Cochran C = s_max² / ∑s_i² untuk p laboratorium masing-masing n replikasi</li>
    <li>Peran uji Cochran sebagai penyaring varians pencemar sebelum menghitung s_r dan s_R</li>
    <li>Penggunaan tabel kritis C menurut ISO 5725-2 pada α = 5% (straggler) dan α = 1% (outlier)</li>
    <li>Tindakan penelusuran teknis sebelum menghapus data laboratorium bervarians tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C = s_max² / (s_1² + s_2² + ... + s_p²), berlaku untuk jumlah replikasi n yang sama (atau mendekati sama) di setiap kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung varians dalam tiap laboratorium/hari → urutkan s² terbesar → bagi dengan jumlah seluruh varians → bandingkan dengan tabel Cochran (p, n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima analis (p = 5) masing-masing melakukan 3 ulangan menghasilkan varians: 0,04; 0,05; 0,03; 0,04; dan 0,34. Cochran C = 0,34 / 0,50 = 0,680. Karena C_kritis(α=0,05; p=5, n=3) = 0,684, analis kelima berada di ambang straggler. Latihan: evaluasi dataset p = 6, n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penyaringan varians seragam antar-kelompok paralel; tidak membahas uji Mandel k lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam pemrosesan data presisi Bab 16 dan uji profisiensi Bab 18. Sumber: ISO 5725-2 Bagian 7.3.3; Eurachem PT Guide (2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus data analis dengan s² tertinggi hanya berdasarkan nilai C tanpa mengecek catatan teknis penyebab sebarannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Deteksi dan Penanganan Data Pencilan: Uji Q-Dixon dan Uji Grubbs</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan aturan objektif mengidentifikasi nilai ekstrem yang mencurigakan serta etika ilmiah mengapa data tidak boleh dibuang tanpa alasan statistik dan teknis yang kuat.</p>

  <details>
  <summary><h3>A. Uji Q-Dixon untuk sampel analitik kecil (n = 3 hingga 10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah satu nilai terujung pada kumpulan data kecil menyimpang terlalu jauh untuk dianggap fluktuasi acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan data dan rumus jarak terdekat (gap) terhadap rentang total (range)</li>
    <li>Tabel nilai kritis Q pada kepercayaan 90%, 95%, dan 99% untuk n = 3 sampai 10</li>
    <li>Mengapa uji Q efektif untuk n ≤ 7 tetapi sensitivitasnya menurun di atas n = 10</li>
    <li>Aturan hanya menguji satu kandidat ekstrem dalam satu kali pengujian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Q_hitung = |x_pencilan - x_tetangga| / (x_max - x_min). Tolak data jika Q_hitung &gt; Q_kritis(α, n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh n data → hitung gap ke tetangga terdekat → bagi dengan rentang penuh → bandingkan dengan Q_kritis (umumnya α = 0,05 atau kepercayaan 95%) → catat alasan teknis bila dibuang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat hasil titrasi: 10,12; 10,18; 10,20; 10,55 mL. Q_hitung = |10,55 - 10,20| / (10,55 - 10,12) = 0,35 / 0,43 = 0,814. Karena Q_kritis(95%, n=4) = 0,829, nilai 10,55 TIDAK boleh dibuang pada kepercayaan 95% (meski lolos di 90% = 0,765). Latihan: uji data n = 5 dengan dua kemungkinan titik ekstrem.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk mendeteksi satu pencilan pada sampel kecil normal; tidak digunakan untuk data berdistribusi sangat miring.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan Bab 4 (mean vs median) dan Bab 19 (integritas data ALCOA+). Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 4; Rorabacher (1991) Anal. Chem. 63(2):139–146.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus uji Q pada data yang sama berulang-ulang hingga sisa data menjadi tampak sangat seragam.</p>

  </details>

  <details>
  <summary><h3>B. Uji Grubbs satu sisi dan dua sisi sebagai standar modern ISO/ASTM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan uji Grubbs yang direkomendasikan IUPAC, ISO 5725, dan ASTM E178 untuk identifikasi pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan uji Grubbs dibanding uji Q karena berbasis rata-rata dan simpangan baku seluruh dataset</li>
    <li>Definisi statistik G = |x_i - x̄| / s dengan rata-rata dan s dihitung menyertakan kandidat pencilan</li>
    <li>Nilai kritis G untuk kepercayaan 95% pada n = 3 (1,155), n = 4 (1,481), n = 5 (1,715), n = 6 (1,887), n = 10 (2,290)</li>
    <li>Varian dua sisi bila arah deviasi tidak ditentukan sebelumnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G_hitung = max|x_i - x̄| / s. Tolak jika G_hitung &gt; G_kritis(α, n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x̄ dan s menyertakan seluruh data → identifikasi nilai dengan deviasi absolut terbesar → hitung G_hitung → bandingkan dengan G_kritis (tabel dua sisi α = 0,05).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data [10,12; 10,18; 10,20; 10,55] (n = 4): x̄ = 10,2625; s = 0,1947. G_hitung = |10,55 - 10,2625| / 0,1947 = 1,477. Karena G_kritis(95%, n=4) = 1,481, nilai 10,55 gagal ditolak tepat di perbatasan. Latihan: jalankan uji Grubbs pada set n = 6 kadar Ca.</p>

  <h4>Batas Cakupan</h4>
  <p>Dirancang untuk mendeteksi satu pencilan tunggal; bila dicurigai dua pencilan berdekatan (masking), gunakan metode robust atau Grubbs ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam evaluasi data antar-laboratorium Bab 16 dan Bab 18. Sumber: ISO 5725-2 Bagian 7.3.4; ASTM E178-21; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dan simpangan baku setelah membuang kandidat pencilan sebelum memasukkan ke pembilang dan penyebut rumus G.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena masking dan swamping pada pencilan ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi ketika dua data ekstrem saling menutupi atau membuat data normal tampak menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme masking: dua nilai tinggi menaikkan s sehingga G_hitung keduanya turun di bawah batas kritis</li>
    <li>Mekanisme swamping: satu nilai sangat ekstrem menarik x̄ sehingga data normal di sisi berlawanan ikut tampak jauh</li>
    <li>Mengapa uji Q-Dixon gagal total saat dua data salah terletak berdampingan di ujung yang sama</li>
    <li>Penggunaan median dan MAD sebagai pelindung terhadap masking</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n = 5, dua titik tinggi identik (misalnya 20,0 dan 20,0 di antara 10,0; 10,1; 10,2) membuat gap = 0 sehingga uji Q memberi Q = 0,000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu buat plot titik (dot plot) atau boxplot sederhana sebelum menjalankan uji pencilan numerik → bila terlihat dua titik berkelompok jauh dari mayoritas, gunakan inspeksi robust (median/MAD) bukan Q-test.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset [10,0; 10,1; 10,2; 15,0; 15,1] menghasilkan gap ujung = 0,1 dan rentang = 5,1 sehingga Q = 0,02 (tidak terdeteksi!). Secara visual jelas terjadi pemisahan bimodal. Latihan: identifikasi masking pada dua kasus data spektrometri.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan diagnostik untuk dataset kimia; tidak menurunkan uji Rosner ESD umum untuk banyak pencilan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 8A–8B dengan pendekatan robust Bab 8D. Sumber: Miller &amp; Miller (2018) Bab 3; ISO 5725-2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan data bersih dari pencilan hanya karena uji Q menghasilkan angka mendekati nol tanpa memeriksa grafik sebaran.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan robust: median absolute deviation (MAD) dan uji skor-Z termodifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai estimator kebal pencilan agar deteksi anomali tidak terdistorsi oleh besarnya kesalahan ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MAD = median(|x_i - median(x)|)</li>
    <li>Faktor skala normalisasi 1,4826 agar MAD_e = 1,4826 × MAD sepadan dengan simpangan baku σ</li>
    <li>Rumus modified Z-score M_i = 0,6745 × (x_i - median) / MAD</li>
    <li>Ambang praktis |M_i| &gt; 3,5 sebagai penanda kuat potensi pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M_i = 0,6745 · (x_i - median(x)) / MAD, dengan 0,6745 = 1 / 1,4826 merupakan kuartil atas distribusi normal baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung median seluruh data → hitung deviasi absolut tiap titik terhadap median → tentukan median dari deviasi tersebut (MAD) → hitung M_i untuk tiap titik → tandai |M_i| &gt; 3,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data [10,0; 10,1; 10,2; 10,3; 15,1]: median = 10,2; deviasi absolut = [0,2; 0,1; 0; 0,1; 4,9]; MAD = 0,1. Nilai 15,1 memberi M = 0,6745×4,9/0,1 = 33,0 (sangat ekstrem). Latihan: uji ulang data masking [10,0; 10,1; 10,2; 15,0; 15,1] memakai median/MAD.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat baik bila kurang dari separuh data bermasalah; jika MAD = 0 akibat banyak nilai identik, pendekatan tidak dapat membagi nol.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam statistik robust uji profisiensi ISO 13528 dan Bab 18. Sumber: Miller &amp; Miller (2018) Bab 6; Iglewicz &amp; Hoaglin (1993).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor skala 1,4826 untuk data yang sangat miring (log-normal) tanpa transformasi terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Etika ilmiah, audit trail, dan aturan dokumentasi pembuangan data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap keputusan mempertahankan atau menghapus data mematuhi standar integritas data ALCOA+.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip utama: jangan pernah menghapus data mentah dari berkas asli atau logbook</li>
    <li>Kewajiban membedakan penghapusan berdasar bukti kesalahan teknis (assignable cause) vs statistik semata</li>
    <li>Melaporkan kedua hasil (dengan dan tanpa pencilan) ketika akar masalah teknis tidak ditemukan</li>
    <li>Sanksi akreditasi dan audit regulatory atas praktik &#x27;cherry picking&#x27; hasil yang bagus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus statistik yang membenarkan penyembunyian data; audit trail wajib merekam nilai asli, alasan penolakan, nama peninjau, dan cap waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa logbook preparasi &amp; kromatogram mentah → identifikasi apakah ada bukti fisik (gelembung udara, listrik padam, tumpahan) → bila ada, tandai dan keluarkan dari rata-rata sambil menyimpan berkas asli → bila tidak ada, pertimbangkan pengukuran ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu injeksi HPLC menghasilkan luas puncak separuh dari rata-rata; pemeriksaan log memperlihatkan tekanan pompa turun mendadak saat injeksi tersebut. Ini assignable cause yang sah untuk mengesampingkan data sambil tetap mengarsipkan kromatogramnya. Latihan: susun catatan deviasi standar untuk data mencurigakan tanpa bukti fisik.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola data kimia analitik; tidak membahas aspek hukum pidana pemalsuan dokumen.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke Bab 19 (integritas data ALCOA+) dan Bab 20 (ISO/IEC 17025:2017). Sumber: WHO Technical Report Series No. 996 Annex 5 (Data Integrity); ISO/IEC 17025:2017 Klausul 7.11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus baris gagal di spreadsheet Excel atau menghapus file kromatogram agar RSD akhir terlihat memenuhi syarat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kalibrasi, Regresi Linear Kuadrat Terkecil, dan Analisis Residual</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan kurva kalibrasi yang dapat dipertanggungjawabkan secara statistik, melampaui sekadar membaca nilai koefisien determinasi R².</p>

  <details>
  <summary><h3>A. Prinsip kuadrat terkecil biasa (OLS) untuk kurva kalibrasi y = bx + a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menghitung kemiringan (slope), intersep, serta ketidakpastian masing-masing parameter kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi OLS: kesalahan dominan hanya pada sumbu y, varians konstan (homoskedastik), dan x diketahui akurat</li>
    <li>Rumus S_xx, S_xy, kemiringan b (sensitivitas kalibrasi), dan intersep a</li>
    <li>Arti fisik intersep yang idealnya mendekati nol pada metode bebas gangguan blanko</li>
    <li>Jumlah minimal titik kalibrasi (umumnya 5–6 level di luar blanko) yang tersebar merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b = S_xy / S_xx; a = ȳ - b·x̄, dengan S_xx = ∑(x_i - x̄)² dan S_xy = ∑(x_i - x̄)(y_i - ȳ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan minimal 5 konsentrasi baku merata pada rentang kerja → ukur sinyal → hitung b dan a → hitung s_(y/x) (simpangan baku residual) untuk mengukur seberapa rapat titik menempel pada garis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalibrasi 5 standar [0; 2; 4; 6; 8] mg/L menghasilkan absorbansi [0,002; 0,164; 0,320; 0,482; 0,638]. Didapat b = 0,0795 L/mg, a = 0,0032, s_(y/x) = 0,0019. Latihan: hitung ketidakpastian kemiringan s_b dan intersep s_a.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas regresi linear satu variabel tanpa bobot; tidak mencakup regresi nonlinear polinomial derajat tinggi atau PLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kalibrasi instrumental sebelum Bab 10 (penambahan baku) dan Bab 11 (LOD/LOQ berbasis kurva). Sumber: Miller &amp; Miller (2018) Bab 5; Harvey (2021) Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa kurva regresi melewati titik asal (0,0) tanpa bukti statistik bahwa intersep benar-benar nol.</p>

  </details>

  <details>
  <summary><h3>B. Mitos koefisien korelasi r / R² dan wajibnya analisis plot residual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa R² = 0,999 tidak menjamin linearitas dan bagaimana plot residual membongkar lengkungan kurva.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa nilai R² sangat tinggi tetap dapat muncul pada kurva yang jelas melengkung (contoh deviasi hukum Beer)</li>
    <li>Cara menggambar plot residual e_i = y_i - ŷ_i terhadap konsentrasi x</li>
    <li>Pola acak residual di sekitar nol (tanda linearitas baik) vs pola huruf U/lengkungan (non-linear)</li>
    <li>Pola corong melebar (tanda heteroskedastisitas yang memerlukan pembobotan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residual e_i = y_i - (a + b·x_i). Untuk model linear yang sah, ∑e_i = 0 dan residual tersebar acak di pita ±2·s_(y/x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ŷ_i untuk tiap standar → hitung e_i → plot e_i vs x → periksa pola sistematis (lengkungan, tren, atau pelebaran corong) sebelum menerima model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva melengkung ringan menghasilkan R² = 0,9985, tetapi residualnya bertanda (-, +, +, +, -) yang jelas membentuk parabola akibat keterbatasan polikromatis detektor. Latihan: buat plot residual untuk data absorbansi pada konsentrasi tinggi yang mulai jenuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik visual dan numerik linearitas kalibrasi; tidak membahas uji Lack-of-Fit ANOVA lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji linearitas pada protokol validasi metode ICH Q2(R2) (Bab 15). Sumber: ICH Q2(R2) (2024) Bagian 3.2.1; Eurachem Fitness for Purpose (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan kriteria lulus linearitas hanya dengan kalimat &#x27;R² ≥ 0,995&#x27; tanpa pernah memeriksa plot residual.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakpastian konsentrasi terukur dari interpolasi kalibrasi (s_x0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketidakpastian hasil sampel x_0 yang dibaca dari garis regresi linear beserta pengaruh jumlah pengulangan m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen varians pada prediksi balik x_0: sebaran titik kalibrasi, jarak x_0 dari centroid x̄, dan pengulangan sampel m</li>
    <li>Mengapa ketidakpastian paling kecil terjadi saat sinyal sampel dekat pusat kurva (y_0 ≈ ȳ)</li>
    <li>Bahaya ekstrapolasi di luar rentang standar tertinggi atau terendah</li>
    <li>Dampak menggandakan jumlah standar kalibrasi n dibanding mengulang sampel m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_x0 = (s_(y/x) / b) · √[ 1/m + 1/n + (y_0 - ȳ)² / (b² · S_xx) ], dengan df = n - 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca x_0 = (y_0 - a)/b → hitung s_(y/x) → hitung s_x0 memasukkan m (ulangan sampel) dan n (titik standar) → kalikan t_(α/2, n-2) untuk interval kepercayaan x_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kalibrasi Bab 9A (n = 5, b = 0,0795, s_(y/x) = 0,0019, ȳ = 0,3212, S_xx = 40), sampel tunggal (m = 1) memberi y_0 = 0,320 → x_0 = 3,98 mg/L dan s_x0 = 0,026 mg/L (df = 3, t = 3,182 → CI ±0,08 mg/L). Latihan: bandingkan s_x0 jika sampel diukur dekat ujung atas (y_0 = 0,63).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kalibrasi OLS homoskedastik; untuk rentang konsentrasi lebar beralih ke Bab 9D (WLS).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan komponen penting anggaran ketidakpastian instrumen di Bab 12 dan Bab 13. Sumber: Miller &amp; Miller (2018) Bab 5; Harris &amp; Lucy (2020) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan s/b dari replikasi sampel sambil mengabaikan ketidakpastian kemiringan dan intersep kurva kalibrasi.</p>

  </details>

  <details>
  <summary><h3>D. Regresi linear tertimbang (WLS) untuk mengatasi heteroskedastisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki akurasi konsentrasi rendah ketika simpangan baku sinyal meningkat seiring naiknya kadar analit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kalibrasi rentang lebar (2–3 orde besaran) hampir selalu melanggar asumsi varians konstan</li>
    <li>Pemilihan bobot w_i = 1/x atau w_i = 1/x² pada analisis kromatografi (LC-MS/MS, HPLC)</li>
    <li>Bahaya OLS yang membiarkan titik tertinggi mendominasi kemiringan sehingga titik rendah meleset besar</li>
    <li>Uji akurasi balik (%RE back-calculated) tiap standar sebagai verifikasi bobot terbaik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot umum w_i = 1 / s_i² (atau pendekatan praktis 1/x, 1/x²). Parameter dipilih untuk meminimalkan ∑ w_i·(y_i - a - b·x_i)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur replikasi pada tiap level standar (atau plot residual OLS) → bila sebaran melebar ke kanan, uji bobot 1/x dan 1/x² → hitung %bias balik tiap standar → pilih bobot dengan deviasi relatif paling seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi 1–1000 µg/L, galat relatif titik 1 µg/L dengan OLS bisa mencapai +45%, sedangkan dengan bobot 1/x² turun menjadi di bawah ±5%. Latihan: hitung kembali nilai a dan b menggunakan bobot 1/x² untuk data rentang 1–100.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip pembobotan praktis dalam bioanalisis/kromatografi; tidak membahas algoritma iteratif GLS penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan penetapan rentang kerja dan akurasi LOQ di Bab 11 dan Bab 15. Sumber: Miller &amp; Miller (2018) Bab 5; Almeida dkk. (2002) J. Chromatogr. B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai regresi tak berbobot untuk kalibrasi 5–5000 ppb sehingga hasil sampel di dekat LOQ memiliki bias puluhan persen.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi kalibrasi lintas hari dan pengaruh drift detektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan kurva kalibrasi boleh digunakan kembali dan kapan wajib dilakukan kalibrasi ulang penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan slope historis yang stabil vs detektor yang mengalami penurunan sensitivitas</li>
    <li>Verifikasi lanjutan kalibrasi (CCV: continuing calibration verification) di tengah urutan analisis</li>
    <li>Kriteria batas keberterimaan CCV (umumnya ±5% hingga ±10% tergantung metode)</li>
    <li>Pencegahan efek carryover dari sampel berkadar sangat tinggi terhadap standar berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Drift (%) = 100% × (x_CCV - x_nominal) / x_nominal. Apabila |Drift| melebihi batas kendali metode, sampel setelah CCV terakhir yang lolos wajib diuji ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan blanko dan standar CCV setiap 10 sampel → pantau deviasi respon → jika melampaui ambang, hentikan urutan, bersihkan sumber ion/injektor, dan kalibrasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan 30 sampel menyisipkan CCV 50 mg/L di posisi 10 (50,4 mg/L; +0,8%), posisi 20 (51,2 mg/L; +2,4%), dan posisi 30 (56,8 mg/L; +13,6%). Hanya sampel 1–20 yang sah dilaporkan; sampel 21–30 harus dianalisis ulang setelah kalibrasi baru. Latihan: rancang urutan batch dengan QC blanko, CRM, dan CCV.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kendali drift operasional harian; tidak membahas model deret waktu kalibrasi multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 dengan jaminan mutu internal kartu kendali di Bab 17. Sumber: US EPA Method 8000D; Harvey (2021) Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai satu kurva kalibrasi yang dibuat sebulan sebelumnya tanpa menyisipkan standar verifikasi CCV harian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Metode Penambahan Baku (Standard Addition) dan Baku Internal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan strategi kalibrasi khusus ketika matriks sampel kompleks mengganggu sinyal analit atau ketika volume injeksi instrumen berfluktuasi.</p>

  <details>
  <summary><h3>A. Efek matriks proporsional dan kapan penambahan baku wajib dipilih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan interferensi aditif (dapat dikoreksi blanko) dengan interferensi multiplikatif (perlu standard addition).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri efek matriks: kemiringan kurva standar dalam pelarut murni berbeda nyata dengan kemiringan dalam matriks sampel</li>
    <li>Mengapa blanko pereaksi gagal menghilangkan interferensi yang mengubah sensitivitas detektor (ion suppression/enhancement)</li>
    <li>Uji paralelisme kemiringan untuk membuktikan ada tidaknya efek matriks</li>
    <li>Keterbatasan biaya dan waktu bila penambahan baku dipakai pada ratusan sampel rutin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika b_matriks ≠ b_eksternal secara signifikan (uji t selisih kemiringan), maka kalibrasi eksternal menghasilkan bias proporsional sebesar (b_matriks / b_eksternal - 1) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sinyal larutan baku murni dengan sampel yang di-spike → jika rasio kemiringan meleset lebih dari toleransi (biasanya &gt; ±5–10%), beralihlah ke metode penambahan baku atau matrix-matched calibration.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penentuan natrium dalam air laut menghasilkan b_eksternal = 0,045 dan b_matriks = 0,036 akibat penekanan ionisasi. Jika tetap memakai kurva eksternal, kadar terukur selalu lebih rendah 20%. Latihan: hitung persen bias untuk 3 pasangan kemiringan yang berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik gangguan matriks; tidak membahas preparasi pembersihan matriks seperti SPE secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lanjutan langsung dari kalibrasi eksternal di Bab 9. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 5; Harvey (2021) Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode penambahan baku untuk memperbaiki bias konstan dari kontaminasi blanko yang seharusnya dihilangkan dengan koreksi blanko.</p>

  </details>

  <details>
  <summary><h3>B. Prosedur penambahan baku multi-titik (volume konstan vs variabel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kurva penambahan baku multi-titik dan menghitung konsentrasi asli beserta ketidakpastiannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan varian volume akhir konstan (semua labu diencerkan ke volume total V_t yang sama)</li>
    <li>Penentuan konsentrasi awal c_x melalui perpotongan sumbu x negatif: c_x = a / b</li>
    <li>Rentang penambahan baku ideal: titik spike tertinggi menaikkan sinyal 2 hingga 4 kali sinyal sampel asli</li>
    <li>Rumus ekstrapolasi ketidakpastian s_cx pada sumbu x negatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk volume total konstan: c_x = a / b (atau -x_intercept). Simpangan baku hasil: s_cx = (s_(y/x) / b) · √[ 1/n + ȳ² / (b² · S_xx) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pipet alikuot sampel sama ke 5 labu ukur → tambahkan baku 0, 1×, 2×, 3×, 4× perkiraan kadar → encerkan ke tanda batas → ukur sinyal → regresi sinyal vs konsentrasi baku tambahan → hitung c_x = a / b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima labu (V_t = 50 mL, V_x = 10 mL sampel) ditambah baku Cu menghasilkan konsentrasi tambahan [0; 0,5; 1,0; 1,5; 2,0] mg/L dan sinyal [0,180; 0,315; 0,448; 0,582; 0,715]. Regresi memberi a = 0,1806; b = 0,2674 → c_labu = 0,675 mg/L → c_asli = 0,6754 × (50/10) = 3,38 mg/L. Latihan: hitung ketidakpastian s_cx.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan respon linear sepanjang seluruh rentang penambahan; gagal bila kurva mulai melengkung di konsentrasi atas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9C tentang perbedaan ketidakpastian interpolasi vs ekstrapolasi. Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 8; Miller &amp; Miller (2018) Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan baku terlalu kecil (hanya +10% sinyal) sehingga ketidakpastian ekstrapolasi ke sumbu x negatif membengkak sangat besar.</p>

  </details>

  <details>
  <summary><h3>C. Penambahan baku titik tunggal dan keterbatasan presisinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penggunaan penambahan baku satu titik untuk penyaringan cepat beserta risiko ketiadaan uji linearitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sederhana penambahan baku satu titik c_x = (I_x / (I_(x+s) - I_x)) × c_s</li>
    <li>Risiko tidak terdeteksinya lengkungan kurva karena hanya dua kondisi yang diukur</li>
    <li>Sensitivitas tinggi terhadap galat acak apabila I_(x+s) tidak jauh melampaui I_x</li>
    <li>Kapan diperbolehkan hanya setelah linearitas metode sudah tervalidasi sebelumnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila volume akhir sama: c_x = I_x · c_s / (I_(x+s) - I_x), dengan I_x = sinyal sampel murni dan I_(x+s) = sinyal sampel + spike.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur sampel murni → tambahkan sejumlah baku sehingga sinyal naik mendekati 2 kali lipat → pastikan tidak ada perubahan matriks → hitung c_x dan catat bahwa linearitas diasumsikan dari validasi terdahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal sampel 0,200; setelah spike 2,00 mg/L sinyal menjadi 0,520. Maka c_x = 0,200 × 2,00 / (0,520 - 0,200) = 1,25 mg/L. Latihan: hitung propagasi kesalahan bila setiap absorbansi memiliki s = 0,004 pada spike kecil (sinyal naik 0,200 ke 0,240) vs spike ideal (0,200 ke 0,600).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk estimasi cepat atau sampel bernilai linearitas terjamin; tidak menggantikan standar penambahan multi-titik dalam akreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan propagasi kesalahan selisih dari Bab 2C pada penyebut (I_(x+s) - I_x). Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus satu titik tanpa mengoreksi efek pengenceran volume saat larutan baku ditambahkan langsung ke kuvet sampel.</p>

  </details>

  <details>
  <summary><h3>D. Prinsip baku internal (internal standard) dan faktor respons (F)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengompensasi variasi volume injeksi, kehilangan preparasi, dan drift instrumen dengan menambahkan senyawa pembanding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ideal baku internal: sifat fisikokimia mirip analit, puncak terpisah baik, tidak ada dalam sampel asli</li>
    <li>Penggunaan rasio sinyal (A_analit / A_IS) sebagai variabel dependen pada kurva kalibrasi</li>
    <li>Definisi faktor respons F = (A_x / c_x) / (A_IS / c_IS)</li>
    <li>Keunggulan penambahan IS sejak awal ekstraksi (surrogate/isotop berlabel pada LC-MS/MS)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sinyal: (A_x / c_x) = F · (A_IS / c_IS). Dengan kurva kalibrasi, sumbu y adalah A_x / A_IS dan sumbu x adalah c_x / c_IS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih senyawa baku internal yang kompatibel → tambahkan dalam jumlah tepat sama ke seluruh standar dan sampel sejak langkah paling awal yang rawan kehilangan → bangun kurva dari rasio luas puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Campuran standar 10,0 mg/L etanol dan 10,0 mg/L propanol (IS) memberi rasio luas 0,92 (F = 0,92). Sampel yang diberi 10,0 mg/L IS memberi rasio luas 1,38. Kadar etanol sampel = (1,38 / 0,92) × 10,0 = 15,0 mg/L. Latihan: tunjukkan bagaimana variasi volume injeksi ±15% terhapus oleh rasio ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep kuantifikasi rasio internal standard; tidak membahas sintesis senyawa deuterasi.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan presisi preparasi sampel pada validasi metode Bab 15 dan analisis GC/HPLC. Sumber: Harris &amp; Lucy (2020) Edisi ke-10, Bab 5; Skoog dkk. (2022) Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan baku internal tepat sebelum injeksi ke vial sehingga kehilangan selama proses ekstraksi sampel tidak ikut terkoreksi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan taktis: kalibrasi eksternal, penambahan baku, dan baku internal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih strategi kalibrasi paling tepat berdasarkan profil matriks, variabilitas preparasi, dan beban sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks keputusan berdasarkan keberadaan efek matriks, variasi volume injeksi, dan throughput harian</li>
    <li>Kombinasi hibrida penambahan baku dengan baku internal untuk kasus analisis forensik/klinis ultra-kompleks</li>
    <li>Dampak biaya pereaksi dan waktu instrumen per sampel dari ketiga strategi</li>
    <li>Ringkasan kelebihan dan jebakan kesalahan utama masing-masing teknik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan didasarkan pada dominasi sumber kesalahan: matriks dominan → standard addition; kehilangan/injeksi dominan → internal standard; keduanya minimal → external calibration.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terlebih dahulu linearitas dan efek matriks pada sampel representatif → jika recovery 95–105% dan injeksi stabil, pilih eksternal → jika recovery rendah tapi stabil, pilih matriks cocok/IS → jika kemiringan bervariasi antar-sampel, pilih penambahan baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium menguji 60 sampel air minum/hari (matriks bersih): eksternal + CCV paling efisien. Untuk 3 sampel lumpur limbah berkadar logam berat tak dikenal: penambahan baku multi-titik memberikan akurasi terbaik. Latihan: tentukan strategi terbaik untuk 4 skenario pengujian industri.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum strategi pemilihan kalibrasi analitik; tidak membahas kemometrika multivariat seperti PLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok kalibrasi Bab 9–10 dan menjadi pengantar evaluasi LOD/LOQ di Bab 11. Sumber: Harvey (2021) Bab 5; Eurachem Fitness for Purpose (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kalibrasi eksternal hanya karena lebih cepat padahal efek matriks sampel menyebabkan bias 30%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penetapan Batas Deteksi (LOD) dan Batas Kuantifikasi (LOQ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan batas deteksi instrumen dari batas metode serta menguraikan tiga jalur resmi penentuan LOD/LOQ menurut IUPAC dan ICH Q2(R2) (2024).</p>

  <details>
  <summary><h3>A. Definisi konseptual: LOB, LOD, LOQ, dan perbedaan instrumen vs metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan limit of blank, limit of detection, dan limit of quantification dalam pelaporan kadar renik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi LOB sebagai sinyal tertinggi yang mungkin muncul pada blanko bebas analit</li>
    <li>Definisi LOD (kadar terendah yang dapat dibedakan dari blanko) dan LOQ (kadar terendah yang dapat dikuantifikasi dengan akurasi/presisi tervalidasi)</li>
    <li>Perbedaan IDL/IQL (injeksi standar murni) versus MDL/MQL (melalui preparasi matriks penuh)</li>
    <li>Larangan melaporkan nilai kuantitatif pasti pada sampel di antara LOD dan LOQ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara berurutan: 0 ≤ LOB &lt; LOD &lt; LOQ. Nilai di bawah LOD dilaporkan &#x27;&lt; LOD&#x27;; nilai di antara LOD dan LOQ dilaporkan sebagai terdeteksi namun tidak terkuantifikasi (&#x27;&lt; LOQ&#x27; atau &#x27;trace&#x27;).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah tujuan membutuhkan batas instrumen (uji alat) atau batas metode (uji sampel nyata) → nyatakan selalu apakah angka dihitung dari standar murni atau matriks terspike.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah metode HPLC memberi IDL = 0,05 mg/L, tetapi setelah ekstraksi tanah (recovery 80%, efek matriks), MQL naik menjadi 0,40 mg/kg. Latihan: susun kalimat pelaporan hasil untuk empat sampel: 0,01; 0,08; 0,25; dan 1,20 mg/kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada definisi IUPAC dan ICH Q2(R2); tidak membahas batas deteksi klinis spesifik diagnostik molekuler PCR.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi batas rendah untuk validasi metode Bab 15 dan laporan uji Bab 20. Sumber: ICH Q2(R2) (2024) Bagian 3.2.2; Eurachem Fitness for Purpose (2014) Bagian 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan IDL hasil injeksi larutan standar murni sebagai batas deteksi sampel makanan yang mengalami pengenceran dan ekstraksi rumit.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan LOD dan LOQ berbasis simpangan baku blanko (s_0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung LOD dan LOQ berdasarkan pengukuran replikasi blanko metode atau matriks konsentrasi sangat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus klasik IUPAC: LOD = 3·s_0/b dan LOQ = 10·s_0/b (menggunakan faktor cakupan 3 dan 10)</li>
    <li>Rumus EPA/ICH berbasis t-value untuk n terbatas: MDL = t_(0,01, n-1) × s</li>
    <li>Mengapa blanko murni kadang memberi sinyal tepat nol sehingga s_0 tidak terdefinisi pada instrumen digital</li>
    <li>Solusi menggunakan blanko matriks yang di-spike dekat perkiraan LOD (2–5× LOD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ICH Q2(R2): LOD = 3,3·σ/S; LOQ = 10·σ/S, dengan σ = simpangan baku respon blanko dan S = kemiringan kurva kalibrasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis minimal 7–10 replikasi blanko matriks independen → hitung s_0 (atau σ) → bagi dengan kemiringan kurva kalibrasi → periksa kewajaran fisik apakah hasil dekat dengan konsentrasi spike terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika s_0 = 0,0024 AU dan S = 0,0795 AU/(mg/L), maka LOD = 3,3×0,0024/0,0795 = 0,100 mg/L dan LOQ = 10×0,0024/0,0795 = 0,302 mg/L. Latihan: hitung MDL menurut protokol US EPA dari 7 replikasi spike rendah (t_(0,01, 6) = 3,143).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan distribusi derau blanko mendekati normal; untuk derau diskret (cacah foton) berlaku statistik Poisson.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip regresi kalibrasi dari Bab 9A. Sumber: ICH Q2(R2) (2024) Bagian 3.2.2; US EPA 40 CFR Part 136 Appendix B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu blanko tunggal atau mengulang injeksi satu vial blanko sepuluh kali untuk menghitung LOD metode.</p>

  </details>

  <details>
  <summary><h3>C. Pendekatan rasio sinyal terhadap derau (S/N) pada kromatografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan LOD dan LOQ berbasis perbandingan tinggi puncak analit terhadap fluktuasi garis dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria umum S/N ≈ 3:1 untuk LOD dan S/N ≈ 10:1 untuk LOQ</li>
    <li>Definisi tinggi derau puncak-ke-puncak (H_noise) pada jendela waktu bebas gangguan sekitar puncak analit</li>
    <li>Bahaya pemilihan jendela derau terlalu sempit atau terlalu lebar di perangkat lunak kromatografi</li>
    <li>Kapan pendekatan S/N tidak berlaku (misalnya pada metode titrasi atau gravimetri)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S/N = (2 · H) / h, dengan H = tinggi puncak analit dari titik tengah garis dasar dan h = lebar pita derau maksimum di sekitar waktu retensi puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jendela baseline 5–20× lebar puncak pada setengah tinggi → ukur H dan h → siapkan konsentrasi yang menghasilkan S/N sekitar 3 dan 10 → konfirmasi ulang dengan injeksi aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kromatogram menampilkan puncak kafein setinggi H = 18 mAU dan pita derau h = 3,6 mAU di sekitar waktu retensi. Maka S/N = (2×18)/3,6 = 10,0 → konsentrasi tersebut memenuhi kandidat LOQ. Latihan: estimasi konsentrasi bila H hanya 4,5 mAU pada derau sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk teknik pemisahan berdetektor kontinu (HPLC, GC, IC); tidak cocok untuk sinyal diskret atau tanpa baseline.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pendekatan regresi Bab 11D pada validasi kromatografi Bab 15. Sumber: ICH Q2(R2) (2024) Bagian 3.2.2; Farmakope Indonesia Edisi VI.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan algoritma otomatis pemulusan (smoothing) perangkat lunak yang menyembunyikan derau sehingga S/N tampak melambung palsu.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan residual kurva kalibrasi rentang rendah (s_(y/x) dan s_a)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengestimasi LOD dan LOQ langsung dari ketidakpastian regresi linear yang dibentuk dekat batas bawah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan s_(y/x) atau simpangan baku intersep s_a sebagai estimator σ pada rumus 3,3·σ/S dan 10·σ/S</li>
    <li>Mengapa kurva kalibrasi rentang lebar (1–1000 mg/L) memberi estimasi LOD terlalu tinggi dan tidak realistis</li>
    <li>Kebutuhan membangun sub-kurva kalibrasi khusus di sekitar 1× hingga 10× perkiraan LOQ</li>
    <li>Pengecekan kesesuaian antara nilai LOQ hitungan dan titik standar terendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LOD = 3,3 · s_(y/x) / b; LOQ = 10 · s_(y/x) / b (atau memakai s_a bila intersep mewakili blanko).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat minimal 5 standar di area rendah (misal 0,1–2,0 mg/L) → hitung regresi dan s_(y/x) → hitung LOD dan LOQ → pastikan standar terendah kurva tidak jauh di atas LOQ hasil hitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sub-kurva 0,1–1,0 mg/L memberi s_(y/x) = 0,0012 dan b = 0,080 L/mg. Maka LOD = 0,050 mg/L dan LOQ = 0,150 mg/L (sesuai dengan standar 0,1–0,2 mg/L). Latihan: bandingkan hasil bila dipakai s_a = 0,0009.</p>

  <h4>Batas Cakupan</h4>
  <p>Menuntut kurva linear yang homoskedastik di area rendah; tidak sah bila data rentang lebar memakai OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan parameter regresi langsung dari Bab 9A. Sumber: ICH Q2(R2) (2024) Bagian 3.2.2; Miller &amp; Miller (2018) Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima nilai LOQ hasil perhitungan 0,02 mg/L dari kurva yang standar terendahnya adalah 5,0 mg/L (ekstrapolasi terlalu jauh).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi eksperimental LOQ dan aturan pelaporan hasil tersensor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara nyata bahwa estimasi teoretis LOQ benar-benar memenuhi target akurasi dan presisi di sampel nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban menguji ulang matriks blanko yang di-spike tepat pada level LOQ (n ≥ 6)</li>
    <li>Kriteria keberterimaan umum pada LOQ: recovery 80–120% (atau sesuai matriks) dan %RSD ≤ 10–20%</li>
    <li>Alasan mengapa LOD/LOQ tidak pernah berhenti pada angka rumus teoretis semata</li>
    <li>Penanganan data tersensor (&#x27;&lt; LOQ&#x27;) dalam evaluasi rata-rata lingkungan (substitusi LOQ/2 atau metode Kaplan-Meier)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi dinyatakan lulus bila pada konsentrasi LOQ: R_mean dalam rentang penerimaan (misal 80–115%) dan %RSD ≤ batas target LOQ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kandidat LOQ → lakukan spiking 6 ulangan matriks pada level tersebut → analisis penuh → evaluasi bias dan presisi → jika gagal, naikkan LOQ hingga kriteria tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat LOQ teoretis 0,15 mg/kg diuji 6 kali pada matriks beras, menghasilkan recovery 74% dan %RSD 24% (gagal). Ditingkatkan ke 0,30 mg/kg: recovery 94% dan %RSD 11% (lulus sebagai LOQ resmi). Latihan: tentukan cara melaporkan rata-rata jika 2 dari 5 sampel bernilai &#x27;&lt; 0,30 mg/kg&#x27;.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian empiris LOQ metode; tidak menguraikan pemodelan statistik survival penuh untuk data tersensor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian LOD/LOQ dan menjadi syarat lulus parameter rentang kerja di Bab 15. Sumber: Eurachem Fitness for Purpose (2014) Bagian 6.2; ICH Q2(R2) (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan LOQ dari rumus 10·s/b di sertifikat uji tanpa pernah sekali pun menyuntikkan sampel matriks pada konsentrasi itu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Evaluasi Ketidakpastian Pengukuran Tipe A dan Tipe B (GUM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi 6 subbab yang menguraikan kerangka resmi JCGM 100:2008 (GUM) dalam merumuskan model matematis, menghitung ketidakpastian baku Tipe A dan Tipe B, menggabungkannya, dan memperluasnya dengan faktor cakupan k.</p>

  <details>
  <summary><h3>A. Arsitektur 4 langkah GUM dan perumusan persamaan model measurand</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun model matematis Y = f(X_1, X_2, ..., X_N) dan diagram tulang ikan (Ishikawa) sumber ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat tahap utama Eurachem/GUM: spesifikasi measurand, identifikasi sumber, kuantifikasi komponen, dan penggabungan</li>
    <li>Pemetaan sumber ketidakpastian lewat diagram Ishikawa (massa, volume, kemurnian, kalibrasi, pengulangan)</li>
    <li>Prinsip menghindari penghitungan ganda (double counting) antara pengulangan menyeluruh dan komponen alat</li>
    <li>Penyusunan persamaan model yang memetakan setiap parameter fisik ke hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model umum: Y = f(X_1, X_2, ..., X_N). Setiap besaran input X_i menyumbang ketidakpastian baku u(x_i) pada hasil Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus perhitungan hasil akhir secara eksplisit → gambar diagram Ishikawa → tandai variabel yang sudah tercakup dalam replikasi presisi antara → tetapkan daftar komponen yang akan dihitung terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk larutan baku primer: c = (m × P) / (M_r × V). Diagram Ishikawa mencabangkan empat sumber utama: m (neraca), P (sertifikat kemurnian), M_r (bobot atom IUPAC), dan V (toleransi &amp; suhu labu ukur). Latihan: buat model Y dan diagram Ishikawa untuk analisis kadar air gravimetri.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyusunan model GUM klasik untuk pengukuran kimia; tidak menguraikan ketidakpastian sampling geostatistik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan struktural bagi perhitungan ketidakpastian volumetri/gravimetri di Bab 13. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012) Bagian 4–6; JCGM 100:2008 Bagian 4.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor kemurnian bahan baku (P) dalam persamaan model meski nilainya adalah 0,998 ± 0,002.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi ketidakpastian baku Tipe A dari data replikasi statistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung u_A beserta derajat bebasnya dari serangkaian pengamatan independen berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Tipe A: setiap evaluasi ketidakpastian menggunakan analisis statistik atas serangkaian pengamatan</li>
    <li>Rumus u_A = s / √n ketika hasil yang dilaporkan adalah rata-rata dari n pengulangan</li>
    <li>Kapan memakai u_A = s (bila hasil yang dilaporkan adalah satu pengukuran rutin di hari kemudian)</li>
    <li>Pemisahan antara variasi acak jangka pendek (s_r) dan variasi antar-hari (s_I)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_A = s / √n untuk rata-rata n replikasi independen, dengan derajat bebas ν_i = n - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan replikasi independen (dari penimbangan/preparasi terpisah) → hitung s dengan pembagi n - 1 → tentukan apakah laporan memakai rata-rata (bagi √n) atau nilai tunggal (tanpa bagi √n) → catat ν_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima preparasi independen menghasilkan kadar vitamin B1: 12,4; 12,6; 12,2; 12,5; 12,3 mg/100 g (s = 0,158 mg/100 g). Untuk rata-rata, u_A = 0,158 / √5 = 0,071 mg/100 g (ν = 4). Latihan: jelaskan perbedaan u_A bila hasil rutin harian hanya diukur tunggal (n = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup data pengulangan independen; tidak membahas korelasi deret waktu (autokorelasi).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep galat baku rata-rata Bab 4E ke dalam anggaran ketidakpastian formal. Sumber: JCGM 100:2008 Bagian 4.2; Eurachem/CITAC QUAM Edisi ke-3 (2012) Bagian 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi simpangan baku historis validasi (n = 20) dengan √20 padahal sampel pelanggan rutin hanya dianalisis satu kali.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi ketidakpastian baku Tipe B: distribusi persegi panjang, segitiga, dan normal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah batas toleransi sertifikat, resolusi alat, dan data literatur menjadi ketidakpastian baku setara 1σ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai distribusi normal (u = U_sert / k) untuk sertifikat kalibrasi atau CRM</li>
    <li>Kapan memakai distribusi persegi panjang (u = a / √3) untuk batas toleransi ±a tanpa info kepercayaan</li>
    <li>Kapan memakai distribusi segitiga (u = a / √6) untuk batas toleransi alat gelas Kelas A yang cenderung dekat pusat</li>
    <li>Penggunaan pembagi √12 untuk resolusi pembacaan digital terakhir sebesar d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normal: u = U / k. Persegi panjang (±a): u = a / √3. Segitiga (±a): u = a / √6. Resolusi digital d: u = d / (2√3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi bentuk informasi yang tersedia pada sertifikat atau manual → pilih distribusi yang sesuai → bagi dengan faktor pembagi distribusi → pastikan satuan sama sebelum masuk anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Toleransi labu ukur 100 mL Kelas A adalah ±0,08 mL (segitiga): u = 0,08 / √6 = 0,0327 mL. Ketidakpastian kemurnian 0,998 ± 0,002 (persegi panjang): u = 0,002 / √3 = 0,00115. Sertifikat CRM ±0,6 mg/kg (k = 2): u = 0,3 mg/kg. Latihan: ubah 5 spesifikasi alat menjadi nilai u_B.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada konvensi GUM dan Eurachem; asumsi derajat bebas Tipe B biasanya dianggap tak hingga bila batas toleransi diketahui pasti.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk mengkuantifikasi alat gelas dan neraca pada Bab 13. Sumber: JCGM 100:2008 Bagian 4.3; Eurachem/CITAC QUAM Edisi ke-3 (2012) Bagian 7.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai toleransi pabrik ±a langsung sebagai u(x_i) tanpa membaginya dengan √3 atau √6 sehingga ketidakpastian membengkak hampir dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Hukum propagasi ketidakpastian gabungan u_c dan koefisien sensitivitas c_i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan seluruh komponen Tipe A dan Tipe B menjadi satu ketidakpastian baku gabungan u_c(y).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hukum propagasi ketidakpastian menggunakan turunan parsial c_i = ∂f/∂x_i</li>
    <li>Penyederhanaan bentuk relatif untuk model murni perkalian/pembagian (contoh pembuatan larutan baku)</li>
    <li>Metode numerik diferensial terpusat Kragten di spreadsheet bila turunan parsial rumit</li>
    <li>Penghitungan indeks kontribusi varians persen untuk menentukan komponen paling dominan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_c(y) = √[ ∑ (c_i · u(x_i))² ], dengan c_i = ∂f / ∂x_i. Jika Y = m·P/(M_r·V): u_c(Y)/Y = √[ (u_m/m)² + (u_P/P)² + (u_Mr/M_r)² + (u_V/V)² ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel anggaran (nilai, u_i, c_i, c_i·u_i, (c_i·u_i)²) → jumlahkan kolom kuadrat → tarik akar untuk memperoleh u_c → hitung persen kontribusi tiap komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk larutan baku (m = 0,5000 g, u = 0,000115 g; V = 100 mL, u = 0,0327 mL; P = 0,998, u = 0,00115): u_rel = √[(0,000231)² + (0,000327)² + (0,001157)²] = 0,001224 (0,1224%). Kontribusi kemurnian mendominasi &gt; 89% varians! Latihan: susun tabel kontribusi persen untuk metode Kragten.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan variabel input tidak berkorelasi; bila berkorelasi kuat, tambahkan suku 2·c_i·c_j·u(x_i,x_j).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti perhitungan anggaran ketidakpastian Bab 13. Sumber: JCGM 100:2008 Bagian 5.1; Kragten (1994) Analyst 119:2161–2165.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan simpangan baku dengan penjumlahan biasa (bukan akar jumlah kuadrat) atau melupakan faktor sensitivitas c_i.</p>

  </details>

  <details>
  <summary><h3>E. Ketidakpastian diperluas U, faktor cakupan k, dan rumus Welch-Satterthwaite</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketidakpastian diperluas pada tingkat kepercayaan 95% menggunakan k = 2 atau nilai t dari derajat bebas efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik faktor cakupan k: k = 2 memberi tingkat kepercayaan ≈ 95,45% pada distribusi normal</li>
    <li>Kapan k = 2 cukup vs kapan wajib memakai t_(0,025, ν_eff) akibat komponen Tipe A berderajat bebas kecil mendominasi</li>
    <li>Rumus Welch-Satterthwaite untuk menentukan ν_eff gabungan</li>
    <li>Pembulatan konservatif ν_eff ke bawah untuk menjaga klaim kepercayaan minimal 95%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>U = k · u_c(y). Derajat bebas efektif: ν_eff = u_c⁴ / ∑ [ (c_i·u(x_i))⁴ / ν_i ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung u_c → periksa apakah komponen Tipe A dominan dengan ν kecil → bila ya, hitung ν_eff → ambil k = t_(0,025, ν_eff) → bila ν_eff ≥ 30, gunakan k = 2 → kalikan untuk mendapat U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika u_c = 0,10 mg/L berasal dari dua sumber: u_A = 0,09 mg/L (ν = 4) dan u_B = 0,044 mg/L (ν = ∞), maka ν_eff = 0,10⁴ / (0,09⁴/4) = 6,1 → bulatkan ke ν_eff = 6 → k = t_(0,025, 6) = 2,447 → U = 0,24 mg/L. Latihan: cek kapan ν_eff melampaui 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti aturan GUM standar; tidak membahas faktor cakupan non-normal asimetris.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan pada penyusunan laporan sertifikat ISO/IEC 17025 (Bab 20). Sumber: JCGM 100:2008 Bagian 6 &amp; Annex G; Eurachem/CITAC QUAM Edisi ke-3 (2012) Bagian 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memaksa k = 2 ketika komponen terbesar berasal dari n = 3 replikasi (ν = 2) yang sebenarnya membutuhkan k jauh lebih besar.</p>

  </details>

  <details>
  <summary><h3>F. Pengantar simulasi Monte Carlo (JCGM 101) untuk model nonlinear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi ketika propagasi linier GUM kurang akurat dan memerlukan simulasi distribusi numerik Monte Carlo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan pendekatan deret Taylor orde pertama GUM pada model sangat nonlinear atau distribusi sangat miring</li>
    <li>Prinsip dasar simulasi Monte Carlo: pembangkitan N = 10^5–10^6 sampel acak dari distribusi tiap input</li>
    <li>Perbandingan keluaran: histogram output empiris dan interval cakupan 95% terpendek</li>
    <li>Penggunaan metode Monte Carlo sebagai validasi silang hasil spreadsheet Kragten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap iterasi m = 1,...,M menghitung y^(m) = f(x_1^(m), ..., x_N^(m)). Interval 95% diambil dari kuantil 2,5% hingga 97,5% distribusi empiris y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan fungsi model dan distribusi input → bangkitkan minimal 100.000 set acak (Python/R) → hitung keluaran y → ekstrak rata-rata, simpangan baku, dan interval 95% → bandingkan terhadap U dari GUM linier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perhitungan rasio mendekati nol seperti penambahan baku satu titik I_x/(I_(x+s)-I_x), simulasi Monte Carlo memperlihatkan ekor distribusi kanan yang asimetris, berbeda dari interval simetris GUM. Latihan: rancang langkah simulasi 50.000 iterasi untuk rumus molaritas di Python.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengenalan konseptual dan kriteria penggunaan JCGM 101; tidak membahas optimasi komputasi paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori ketidakpastian Bab 12 sebelum contoh lengkap industri pada Bab 13. Sumber: JCGM 101:2008 (Supplement 1 to the GUM), Bagian 5–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah iterasi terlalu kecil (misalnya M = 100) sehingga kuantil 2,5% dan 97,5% sangat tidak stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Anggaran Ketidakpastian pada Analisis Volumetri dan Gravimetri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan kerangka GUM ke dalam contoh anggaran ketidakpastian lengkap untuk operasi klasik neraca analitik, labu ukur, titrasi asam-basa, dan penentuan gravimetri.</p>

  <details>
  <summary><h3>A. Ketidakpastian penimbangan pada neraca analitik (linearitas, resolusi, drift, dan buoyancy)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun anggaran ketidakpastian penimbangan massa bersih dengan menggabungkan sertifikat kalibrasi dan keterulangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen utama neraca: keterulangan (s_rep), ketidakpastian kalibrasi/linearitas, eksentrisitas, dan resolusi</li>
    <li>Mengapa penimbangan selisih (tare + bruto) menghitung dua kali komponen keterulangan (bila non-otomatis) atau linearitas</li>
    <li>Besarnya koreksi gaya apung udara (air buoyancy) untuk zat berkerapatan rendah vs logam padat</li>
    <li>Alasan praktis penimbangan minimal 0,1 g agar ketidakpastian relatif neraca tetap sangat kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u(m) = √(u_cal² + 2·u_rep²) untuk penimbangan dengan tare terpisah; u_rel naik tajam saat massa sampel mengecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil data sertifikat kalibrasi neraca terbaru → hitung u_B untuk toleransi/linearitas → tambahkan s_rep dari pengecekan harian anak timbang → gabungkan untuk u(m) bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penimbangan NaCl 0,5000 g pada neraca 0,1 mg (s_rep = 0,00010 g, toleransi linearitas ±0,0002 g persegi panjang) memberi u(m) = √[(0,0002/√3)² + 2×(0,00010)²] = 0,00018 g (u_rel = 0,036%). Latihan: hitung u_rel bila sampel yang ditimbang hanya 0,0100 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada neraca analitik umum kelas 0,1 mg; tidak membahas neraca ultra-mikro ruang bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok komponen pertama untuk semua contoh anggaran volumetri dan gravimetri di Bab 13B–13E. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012) Contoh A1–A2; EURAMET Calibration Guide No. 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan resolusi digit terakhir 0,0001 g sebagai ketidakpastian penimbangan sambil mengabaikan kesalahan linearitas dan keterulangan.</p>

  </details>

  <details>
  <summary><h3>B. Ketidakpastian peralatan gelas volumetrik (toleransi Kelas A, pengulangan, dan suhu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi tiga kontributor utama ketidakpastian volume pada labu ukur, pipet gondok, dan buret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen wajib: toleransi kalibrasi pabrik, variasi pengulangan pengisian (meniskus), dan efek suhu ruang</li>
    <li>Dominasi efek suhu pada pelarut organik (contoh etanol γ ≈ 1,1×10^-3 /°C) dibanding air (γ ≈ 2,1×10^-4 /°C)</li>
    <li>Distribusi segitiga untuk toleransi pabrik ±a dan persegi panjang untuk rentang fluktuasi suhu ±ΔT</li>
    <li>Alasan praktis melakukan kalibrasi gravimetri internal bila memakai pelarut non-air</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u(V) = √( u_cal² + u_rep² + u_temp² ), dengan u_temp = (V · γ · ΔT) / √3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan V dan toleransi Kelas A → ambil s_rep dari 6–10 kali kalibrasi penimbangan air → ukur fluktuasi suhu ruang (±ΔT dari 20 °C) → hitung masing-masing u → gabungkan secara kuadratik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Labu ukur 100 mL Kelas A (air, ±0,08 mL, s_rep = 0,02 mL, ΔT = ±4 °C): u_cal = 0,08/√6 = 0,0327 mL; u_rep = 0,020 mL; u_temp = (100×0,00021×4)/√3 = 0,0485 mL. Hasil u(V) = 0,0618 mL (suhu mendominasi!). Latihan: hitung ulang jika pelarutnya adalah aseton (γ = 1,43×10^-3 /°C).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kaca borosilikat standar; tidak menguraikan ketidakpastian mikropipet piston (diatur ISO 8655).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip pemuaian dari Bab 2B ke dalam angka GUM formal. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012) Contoh A1; ISO 1042 / ISO 648.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan komponen suhu ruang ±5 °C di laboratorium tropis ketika menyiapkan larutan baku dalam pelarut organik.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus lengkap: ketidakpastian standardisasi titrasi asam-basa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun anggaran ketidakpastian lengkap untuk penetapan molaritas NaOH menggunakan KHP baku primer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model matematis: c_NaOH = (1000 × m_KHP × P) / (M_KHP × V_NaOH)</li>
    <li>Daftar 5 komponen utama: massa KHP, kemurnian KHP, massa molar KHP, volume buret, dan keterulangan titrasi</li>
    <li>Identifikasi sumber dominan melalui diagram batang kontribusi relatif</li>
    <li>Perbandingan hasil anggaran bawah-ke-atas (bottom-up) dengan data keterulangan nyata (top-down)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>u_c(c)/c = √[ (u_m/m)² + (u_P/P)² + (u_M/M)² + (u_V/V)² + u_rel,rep² ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap u_rel → kuadratkan seluruh komponen → ambil akar untuk u_rel gabungan → kalikan nilai molaritas → gunakan k = 2 untuk U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: m_KHP = 0,4084 g (u_rel 0,04%), P = 0,9995 (u_rel 0,03%), M_KHP = 204,221 g/mol (u_rel 0,004%), V = 20,00 mL (u_rel 0,18%), pengulangan titrasi (u_rel 0,12%). Didapat u_rel gabungan = 0,22% → jika c = 0,1000 M, maka U = 0,0004 M (k = 2). Latihan: temukan cara paling efektif menekan U menjadi 0,0002 M.</p>

  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan titrasi manual dengan indikator visual; tidak membahas evaluasi kurva potensiometri otomatis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 12, Bab 13A, dan Bab 13B ke dalam satu studi kasus lengkap. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012) Contoh A2; Harris &amp; Lucy (2020) Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung dua kali ketidakpastian pengulangan buret: sekali dalam komponen V dan sekali lagi dalam s_rep titrasi penuh.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus lengkap: ketidakpastian penetapan kadar gravimetri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung anggaran ketidakpastian pengendapan, pencucian, pengeringan, dan penimbangan dalam analisis gravimetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model matematis: %analit = [(m_kertas+endapan - m_kertas) × f_g / m_sampel] × 100%</li>
    <li>Faktor gravimetri f_g (rasio massa molar analit terhadap endapan) dan ketidakpastian bobot atomnya</li>
    <li>Komponen khusus gravimetri: kelarutan residu endapan, adsorpsi kelembapan selama penimbangan, dan kehilangan filtrasi</li>
    <li>Penggunaan data validasi bias atau CRM untuk memverifikasi kelengkapan pengendapan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian massa endapan bersih: u(m_end) = √(u_bruto² + u_kosong²), sedangkan u(f_g) dihitung dari ketidakpastian tabel bobot atom IUPAC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan %kadar → kuantifikasi massa sampel, massa krus kosong &amp; isi, serta faktor gravimetri → sertakan komponen kehilangan/presisi metode dari validasi → hitung u_c dan U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gravimetri sulfat (BaSO4), massa endapan bersih = 0,2334 g (u = 0,00022 g; 0,094%), massa sampel = 1,0000 g (u = 0,00020 g; 0,020%), f_g = 0,4116 (u_rel 0,008%), keterulangan metode 0,25%. Presisi proses mendominasi &gt; 85% varians; U ≈ 0,53% relatif (k = 2). Latihan: susun anggaran untuk kadar air gravimetri.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis gravimetri klasik; tidak membahas termogravimetri instrumen TGA.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip kesalahan selisih Bab 2C dengan anggaran ketidakpastian penuh. Sumber: Skoog dkk. (2022) Edisi ke-10, Bab 12; Eurachem/CITAC QUAM Edisi ke-3 (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketidakpastian gravimetri hanya berasal dari resolusi neraca 0,0001 g tanpa memasukkan variasi pengeringan dan pencucian.</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan bottom-up versus top-down (validasi/QC) dalam anggaran ketidakpastian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi dan kelengkapan anggaran GUM komponen tunggal dengan pendekatan berbasis data presisi dan bias validasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri bottom-up (GUM klasik): memodelkan setiap sumber fisik secara terpisah dari bawah ke atas</li>
    <li>Ciri top-down (Nordtest TR 537 / ISO 21748): memanfaatkan s_Rw (presisi antara) dan u_bias (CRM/PT)</li>
    <li>Rumus praktis Nordtest: u_c = √(u_Rw² + u_bias²)</li>
    <li>Kapan masing-masing pendekatan lebih unggul dan diterima oleh asesor akreditasi ISO/IEC 17025</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Nordtest TR 537: u_c = √( u(R_w)² + u(bias)² ), dengan u(bias) = √( RMS_bias² + u(C_ref)² ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan data kartu kendali minimal 6–12 bulan untuk u(R_w) → kumpulkan data bias CRM/uji profisiensi untuk u(bias) → gabungkan → kalikan k = 2 → bandingkan terhadap target ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kartu kendali QC memberi s_Rw = 2,4%, CRM memberi RMS_bias = 1,8% dan u(C_ref) = 0,8%, maka u(bias) = √(1,8² + 0,8²) = 1,97% dan u_c = √(2,4² + 1,97²) = 3,10% → U = 6,2% (k = 2). Latihan: bandingkan hasil ini dengan estimasi bottom-up yang mengabaikan variasi matriks.</p>

  <h4>Batas Cakupan</h4>
  <p>Memaparkan kerangka Nordtest untuk laboratorium pengujian rutin; tidak menggantikan GUM bottom-up untuk kalibrasi metrologi primer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 13 dengan CRM (Bab 14), kartu kendali (Bab 17), dan uji profisiensi (Bab 18). Sumber: Nordtest Report TR 537 (Edisi ke-4, 2017); ISO 21748:2017.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pendekatan top-down dari 3 sampel saja atau hanya mengulang sampel QC satu hari tanpa variasi antar-hari dan analis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Evaluasi Trueness: CRM, Spike Recovery, dan Blanko Metode</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tiga instrumen verifikasi akurasi utama laboratorium analitik ketika metode standar atau modifikasi diterapkan pada sampel nyata.</p>

  <details>
  <summary><h3>A. Pemilihan dan penggunaan Certified Reference Material (CRM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih CRM yang tepat sesuai kesamaan matriks serta mengevaluasi kesesuaian hasil ukur terhadap nilai sertifikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria kecocokan matriks (matrix-matched) dan rentang konsentrasi antara CRM dan sampel uji rutin</li>
    <li>Informasi wajib pada sertifikat CRM: nilai tersertifikasi, U(CRM), faktor k, masa kedaluwarsa, dan kondisi penyimpanan</li>
    <li>Perbedaan RM (Reference Material biasa) dengan CRM (disertai ketertelusuran metrologi dan ketidakpastian)</li>
    <li>Prosedur evaluasi kesesuaian ERM Application Note 1: bandingkan |Δ_m| terhadap 2·u_Δ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_m = |c_m - c_CRM|; u_Δ = √(u_m² + u_CRM²); U_Δ = 2·u_Δ. Dinyatakan tidak ada bias signifikan bila Δ_m ≤ U_Δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih CRM ber-matriks sedekat mungkin → analisis dengan protokol rutin (n ≥ 5) → hitung c_m dan u_m → gabungkan dengan u_CRM → uji rasio Δ_m / U_Δ ≤ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CRM daging ikan memiliki c_CRM = 1,24 ± 0,08 mg/kg Hg (k = 2, sehingga u_CRM = 0,04). Laboratorium memperoleh c_m = 1,18 mg/kg dengan u_m = 0,05. Didapat Δ_m = 0,06; U_Δ = 2×√(0,05² + 0,04²) = 0,128 → tidak ada bias signifikan. Latihan: evaluasi dua CRM lain dengan nilai U_Δ berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada evaluasi trueness berbasis CRM kimia; tidak membahas produksi dan sertifikasi CRM (ISO 17034).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan uji t satu sampel Bab 6B dengan memasukkan ketidakpastian CRM. Sumber: ERM Application Note 1 (2010); ISO 33405 (2024); Eurachem Fitness for Purpose (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli CRM air murni untuk membuktikan tidak adanya bias pada metode ekstraksi sampel tanah atau jaringan biologis.</p>

  </details>

  <details>
  <summary><h3>B. Protokol uji perolehan kembali (spike recovery) dan batas keberterimaan AOAC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang dan menghitung persen recovery ketika CRM yang cocok dengan matriks tidak tersedia di pasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus standar recovery berbasis sampel terspike (C_s), sampel asli (C_0), dan konsentrasi tambahan (C_add)</li>
    <li>Syarat penting agar spike mewakili perilaku analit asli (inkubasi, pelarut, dan kesetimbangan matriks)</li>
    <li>Rentang keberterimaan recovery AOAC berbasis kadar analit (misal 10%: 98–102%; 1 ppm: 80–110%; 10 ppb: 60–115%)</li>
    <li>Mengapa recovery dari spike selalu cenderung lebih optimistis daripada analit terikat alami (native/incurred analyte)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Recovery (%) = 100% × (C_s - C_0) / C_add, dengan C_add adalah kenaikan konsentrasi teoretis akibat penambahan baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Homogenkan sampel → bagi menjadi bagian asli dan bagian spike (umumnya pada 3 level: rendah, sedang, tinggi) → biarkan tercampur cukup waktu → analisis penuh → hitung %R dan bandingkan dengan tabel AOAC/ICH.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel jus mengandung 12,0 mg/L asam sorbat (C_0). Setelah penambahan baku teoretis C_add = 20,0 mg/L, hasil terukur C_s = 30,8 mg/L. Recovery = 100% × (30,8 - 12,0)/20,0 = 94,0%. Latihan: hitung ketidakpastian %R dari dua level spike berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguraikan pengujian perolehan kembali matriks; tidak membahas aturan hukum pelaporan terkoreksi per negara.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 14A (CRM) dan menjadi syarat validasi akurasi Bab 15. Sumber: AOAC Appendix F (Guidelines for Standard Method Performance Requirements); ICH Q2(R2) (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan baku dalam jumlah terlalu kecil dibanding C_0 sehingga selisih (C_s - C_0) didominasi derau acak pengukuran.</p>

  </details>

  <details>
  <summary><h3>C. Kapan hasil uji dikoreksi recovery dan risiko koreksi otomatis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kriteria metrologi sebelum memutuskan apakah hasil rutin boleh dibagi faktor recovery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panduan IUPAC/Eurachem: koreksi bias direkomendasikan bila bias nyata, terkarakterisasi baik, dan konsisten</li>
    <li>Kapan dilarang mengoreksi (jika recovery berubah-ubah antar-batch atau berasal dari 1 titik spike saja)</li>
    <li>Dampak pembagian hasil dengan recovery R terhadap pembesaran ketidakpastian akhir</li>
    <li>Kewajiban mencantumkan kalimat jelas apakah data telah dikoreksi recovery pada laporan pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x_corr = x_raw / R; u_rel(x_corr) = √( u_rel(x_raw)² + u_rel(R)² ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji signifikansi apakah rata-rata recovery berbeda nyata dari 100% (|1 - R| &gt; 2·u(R)) → periksa konsistensi R lintas matriks → jika konsisten, terapkan koreksi dan laporkan statusnya secara transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika x_raw = 8,2 mg/kg (u_rel 3%) dan recovery tervalidasi R = 0,82 ± 0,04 (u_rel 4,9%), maka x_corr = 10,0 mg/kg dan u_rel gabungan naik menjadi √(3² + 4,9²) = 5,7% (U ≈ 1,1 mg/kg). Latihan: bandingkan dua kebijakan pelaporan residu pestisida.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip koreksi metrologi; kebijakan khusus tiap regulasi pangan (seperti SANTE) dapat memiliki aturan sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2E dengan ketentuan pelaporan ISO/IEC 17025 (Bab 20). Sumber: Thompson dkk. (1999) Pure Appl. Chem. 71:337–348; Eurachem/CITAC QUAM Edisi ke-3 (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi hasil sampel dengan nilai recovery harian dari satu buah spike tunggal sehingga fluktuasi acak ikut menular ke seluruh sampel.</p>

  </details>

  <details>
  <summary><h3>D. Blanko metode, blanko pereaksi, blanko lapangan, dan deteksi kontaminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peran masing-masing jenis blanko untuk mengisolasi sumber kontaminasi sebelum menghasilkan bias positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi blanko instrumen (pelarut murni), blanko pereaksi (tanpa matriks), blanko metode (melewati semua tahap), dan blanko lapangan (transportasi)</li>
    <li>Aturan praktis: sinyal blanko idealnya &lt; 1/3 hingga &lt; 1/5 sinyal LOQ</li>
    <li>Mengapa blanko metode tinggi menandakan kontaminasi wadah, udara, atau kemurnian asam/pelarut</li>
    <li>Tindakan penelusuran saat blanko tiba-tiba melonjak di tengah urutan analisis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil terkoreksi blanko: C_bersih = C_sampel - C_blanko. Ketidakpastiannya mengandung u_gab = √(u_sampel² + u_blanko²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan minimal satu blanko metode per batch ekstraksi → pantau tren sinyal blanko dalam buku log → jika blanko melebihi batas kendali, selidiki dan ulang batch (bukan sekadar mengurangkan angka besar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah batch ekstraksi timbal memberikan blanko metode 1,8 µg/L padahal LOQ metode adalah 2,0 µg/L. Pengurangan langsung tidak sah karena variabilitas kontaminasi merusak akurasi seluruh batch. Latihan: rancang pemetaan masalah untuk menemukan asal kontaminasi dari perbandingan blanko instrumen vs pereaksi vs lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup pengendalian kontaminasi kimia analitik umum; tidak membahas validasi ruang bersih ISO Kelas 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi LOD/LOQ Bab 11 dan integritas data batch Bab 17. Sumber: Harvey (2021) Bab 14; Eurachem Fitness for Purpose (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi sinyal blanko yang sangat tinggi dari nilai sampel sambil menganggap data sampel tetap valid secara kuantitatif.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan terhadap metode referensi independen (orthogonal method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi trueness ketika CRM dan bahan spike tidak tersedia melalui uji silang dua prinsip pengukuran berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep metode ortogonal: menggunakan prinsip fisika-kimia berbeda (contoh: titrasi vs IC, AAS vs ICP-MS)</li>
    <li>Keunggulan mendeteksi bias struktural bersama yang tersembunyi bila memakai alat serupa</li>
    <li>Analisis hasil perbandingan dengan uji t berpasangan (Bab 6E) atau regresi Passing-Bablok / Bland-Altman</li>
    <li>Penyusunan rencana eksperimen sampel nyata lintas seluruh rentang kadar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih relatif rata-rata antar-metode: %Bias = 100% × (x̄_baru - x̄_ref) / x̄_ref. Jika plot Bland-Altman memotong nol secara acak, kedua metode sepadan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan minimal 10–20 sampel nyata mewakili variasi matriks → bagi dua homogen → uji dengan metode kandidat dan metode referensi secara buta → evaluasi bias konstan dan proporsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian kadar nitrit dalam daging olahan dengan spektrofotometri Griess vs kromatografi ion pada 12 sampel menghasilkan rata-rata selisih -0,4 mg/kg dengan pita kesepakatan ±2,1 mg/kg, menunjukkan kedua metode konsisten. Latihan: tafsirkan plot Bland-Altman yang membentuk pola corong melebar.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kerangka kerja perbandingan dua metode di laboratorium; tidak menguraikan uji klinis diagnostik.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan uji t berpasangan (Bab 6E) untuk memperkuat kesimpulan akurasi Bab 15. Sumber: Eurachem Fitness for Purpose (2014); Bland &amp; Altman (1986) Lancet.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji kesepakatan metode baru dengan cara membandingkannya terhadap instrumen merek yang sama yang menggunakan prinsip deteksi identik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Validasi Metode Analitik: Selektivitas, Rentang Kerja, dan Robustness</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun peta kerja validasi metode penuh sesuai ICH Q2(R2) (efektif 14 Juni 2024) dan panduan Eurachem, membedakan validasi metode baru dari verifikasi metode baku.</p>

  <details>
  <summary><h3>A. Validasi metode penuh versus verifikasi metode standar (ISO/IEC 17025)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan cakupan parameter uji yang wajib dijalankan berdasarkan status metode yang digunakan laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban validasi penuh: metode dikembangkan sendiri, metode standar di luar cakupan, atau dimodifikasi signifikan</li>
    <li>Kewajiban verifikasi: menerapkan metode baku resmi (SNI, ISO, AOAC, USP) tanpa modifikasi berarti</li>
    <li>Matriks parameter wajib berdasarkan kategori uji (identifikasi, pengotor kuantitatif, kadar utama/assay)</li>
    <li>Penyusunan rencana validasi (Validation Plan) sebelum eksperimen dimulai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kategori uji kadar utama (assay) menurut ICH Q2(R2) mewajibkan: spesifisitas/selektivitas, linearitas, rentang, akurasi, dan presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi status metode → tetapkan tujuan pakai dan kriteria penerimaan numerik di rencana validasi → jalankan eksperimen → terbitkan laporan validasi resmi lengkap dengan tanda tangan persetujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium mengadopsi metode SNI titrasi kekerasan air untuk air minum kemasan: cukup verifikasi (presisi, akurasi/CRM, dan estimasi ketidakpastian). Jika metode tersebut diubah untuk air limbah berkadar besi tinggi, wajib validasi penuh (tambah uji interferensi &amp; selektivitas). Latihan: klasifikasikan 5 skenario laboratorium.</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk pada kerangka ICH Q2(R2) (2024) dan ISO/IEC 17025:2017 Klausul 7.2; tidak membahas validasi metode biologi/imunoassay lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka integrasi seluruh alat uji statistik dari Bab 1–14. Sumber: ICH Q2(R2) (2024) Bagian 2; ISO/IEC 17025:2017 Klausul 7.2.1–7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji validasi terlebih dahulu lalu menulis kriteria keberterimaan sesudah melihat angka hasilnya.</p>

  </details>

  <details>
  <summary><h3>B. Selektivitas dan spesifisitas: membuktikan bebas gangguan matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa sinyal yang terukur benar-benar berasal dari analit target tanpa tumpang tindih senyawa pengganggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan definisi spesifisitas (respon tunggal eksklusif) dan selektivitas (mampu memisahkan komponen dalam campuran)</li>
    <li>Pengujian kromatografi: resolusi puncak R_s ≥ 1,5 (atau ≥ 2,0 untuk metode stabilitas) dan uji kemurnian puncak (PDA/MS)</li>
    <li>Uji degradasi paksa (forced degradation) pada produk farmasi (asam, basa, oksidasi, panas, cahaya)</li>
    <li>Evaluasi persen interferensi pada titrasi dan spektrofotometri menggunakan blanko matriks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi dua puncak kromatografi: R_s = 2·(t_R2 - t_R1) / (w_b1 + w_b2), dengan w_b adalah lebar puncak pada garis dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis blanko matriks, larutan analit, dan campuran analit + pengganggu yang diduga → ukur resolusi/perubahan sinyal → pastikan kontribusi interferensi pada waktu retensi analit &lt; 5% (atau &lt; 20% sinyal LOQ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua puncak isomer memiliki t_R1 = 6,20 menit, t_R2 = 6,55 menit, w_b1 = 0,18 menit, w_b2 = 0,20 menit. Maka R_s = 2×0,35 / 0,38 = 1,84 (terpisah baik, &gt; 1,5). Latihan: uji dampak sinyal matriks 0,012 AU pada sampel yang bernilai 0,400 AU.</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan uji selektivitas analitik instrumen dan kimia basah; tidak membahas pengurutan massa resolusi tinggi (HRMS) penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan efek matriks di Bab 10A dan blanko metode di Bab 14D. Sumber: ICH Q2(R2) (2024) Bagian 3.1; Eurachem Fitness for Purpose (2014) Bagian 6.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode selektif hanya karena kromatogram larutan standar murni menampilkan satu puncak tajam tanpa menguji sampel matriks.</p>

  </details>

  <details>
  <summary><h3>C. Penetapan rentang kerja (working range) dan linearitas terverifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas konsentrasi terendah hingga tertinggi yang memenuhi kriteria akurasi, presisi, dan linearitas sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang kerja wajib mencakup area spesifikasi (misal 80–120% kadar nominal untuk assay farmasi)</li>
    <li>Rentang linier yang didukung oleh akurasi (%recovery), presisi (%RSD), dan plot residual</li>
    <li>Perbedaan rentang kerja analitik terhadap rentang detektor linier murni</li>
    <li>Strategi pengenceran tervalidasi (dilution integrity) bila sampel nyata melebihi batas atas kurva</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kerja yang sah: [x_min, x_max] dengan x_min ≥ LOQ dan seluruh titik di dalamnya memenuhi kriteria linearitas, bias, dan presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan minimal 5 level konsentrasi merata → uji linearitas dan residual → uji akurasi &amp; presisi pada level bawah, tengah, dan atas (n ≥ 3 tiap level) → nyatakan rentang resmi metode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk obat 500 mg, rentang uji assay ditetapkan 80–120% (400–600 mg). Kurva 6 titik (300–700 mg) memberi residual acak, recovery 99,2–100,8%, dan RSD ≤ 0,8%. Rentang resmi validasi adalah 80–120%. Latihan: tentukan rentang kerja untuk uji pengotor dengan batas spesifikasi 0,10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada ICH Q2(R2) untuk rentang kimia; tidak membahas kalibrasi nonlinear eksponensial immunoassay.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan teknik regresi Bab 9 dan verifikasi LOQ Bab 11E. Sumber: ICH Q2(R2) (2024) Bagian 3.2; Eurachem Fitness for Purpose (2014) Bagian 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan rentang kerja dari 0 hingga 100 mg/L meski konsentrasi terendah yang diuji akurasinya adalah 5 mg/L.</p>

  </details>

  <details>
  <summary><h3>D. Uji ketangguhan (robustness) melalui rancangan Plackett-Burman / Youden</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kepekaan metode terhadap perubahan kecil yang disengaja pada parameter operasional rutin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan robustness: mencegah kegagalan metode ketika berpindah laboratorium atau sedikit berbeda kondisi alat</li>
    <li>Parameter khas: variasi pH fase gerak (±0,1–0,2), suhu kolom (±2 °C), laju alir (±5%), dan komposisi pelarut (±2%)</li>
    <li>Efisiensi rancangan faktorial fraksional Youden-Steiner (8 percobaan untuk menguji 7 faktor sekaligus)</li>
    <li>Penetapan batas toleransi kendali alat (precautionary statements) dalam SOP berdasarkan faktor paling sensitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek faktor X = rata-rata hasil pada kondisi tinggi (+) dikurangi rata-rata hasil pada kondisi rendah (-). Bandingkan |efek| terhadap √2 · s_r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 7 parameter operasional yang paling berpotensi berubah → susun matriks Youden 8 baris → jalankan percobaan → hitung efek tiap faktor → tulis peringatan khusus di SOP untuk parameter yang memberi pengaruh besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Youden menunjukkan perubahan pH dapar dari 4,0 ke 4,2 menggeser waktu retensi sebesar -1,2 menit dan menurunkan recovery 4,5%, sedangkan perubahan suhu ±2 °C hanya berdampak 0,3%. SOP wajib mencantumkan toleransi ketat pH 4,00 ± 0,05. Latihan: identifikasi parameter kritis metode titrasi kompleksometri EDTA.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada desain skrining 2-level Youden-Steiner; tidak membahas pemodelan permukaan respons (RSM) optimasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi data presisi antara (Bab 16) sebelum transfer metode. Sumber: Youden &amp; Steiner (1975) Statistical Manual of the AOAC; ICH Q2(R2) (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode tangguh tanpa pernah mengubah satu pun kondisi operasional selama masa validasi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan laporan validasi dan protokol verifikasi berkelanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun dokumen laporan validasi yang audit-ready dan mengaitkannya dengan pengendalian mutu harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur wajib laporan validasi: ruang lingkup, matriks, peralatan, ringkasan data mentah, uji statistik, dan pernyataan lulus/gagal</li>
    <li>Pemisahan antara arsip bukti validasi (tetap) dengan kartu kendali harian (dinamis)</li>
    <li>Pemicu validasi ulang (revalidation): penggantian reagen/kolom utama, pindah lokasi lab, atau perubahan regulasi batas</li>
    <li>Tautan dari hasil presisi dan akurasi validasi langsung ke anggaran ketidakpastian awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klaim kinerja (LOQ, akurasi, presisi, rentang) harus ditelusur balik ke lembar data mentah bertanggal dan perhitungan terverifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan seluruh tabel dan plot residual → susun tabel ringkasan perbandingan hasil vs kriteria penerimaan → nyatakan keterbatasan dan deviasi yang terjadi → arsipkan dalam sistem mutu terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel ringkasan mencantumkan: LOQ terverifikasi = 0,20 mg/kg (syarat ≤ 0,50), recovery = 96,4% (syarat 90–110%), s_r = 2,1%, s_I = 3,8%, rentang 0,20–10,0 mg/kg. Status: memenuhi tujuan pakai. Latihan: tentukan pemicu validasi ulang bila terjadi perubahan pemasok kolom HPLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola laporan validasi teknis; tidak mengatur kerangka dokumen mutu korporat skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok validasi Bab 15 dan menjadi dasar operasi rutin di Bab 16–20. Sumber: Eurachem Fitness for Purpose (2014) Bagian 7; ISO/IEC 17025:2017 Klausul 7.2.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil validasi tanpa menyimpan berkas data mentah atau mencantumkan status &#x27;lulus&#x27; padahal satu parameter tidak memenuhi target.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterulangan, Presisi Antara, dan Reprodusibilitas (ISO 5725)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan perhitungan kuantitatif batas keterulangan (r) dan batas reprodusibilitas (R) menurut seri standar ISO 5725 untuk mengevaluasi konsistensi duplo dan uji antar-laboratorium.</p>

  <details>
  <summary><h3>A. Batas keterulangan (r = 2,8 × s_r) dan uji selisih duplo rutin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan parameter batas keterulangan r dari metode standar untuk memutuskan apakah dua hasil duplo selaras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal angka 2,8: faktor z dua sisi 1,96 dikali √2 untuk selisih dua hasil independen (1,96 × √2 = 2,772 ≈ 2,8)</li>
    <li>Arti praktis: peluang 95% bahwa selisih absolut dua hasil duplo di kondisi keterulangan tidak melebihi r</li>
    <li>Tindakan bila |x_1 - x_2| &gt; r: analisis dianggap mencurigakan dan dilakukan ulangan ketiga sesuai ISO 5725-6</li>
    <li>Cara menggunakan nilai median atau prosedur penolakan terkendali pada kasus 3–4 ulangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r = 2,8 · s_r. Kriteria lulus duplo: |x_1 - x_2| ≤ r (pada tingkat probabilitas 95%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai s_r atau r langsung dari dokumen metode resmi → hitung selisih absolut dua hasil duplo |x_1 - x_2| → bandingkan terhadap r → jika melampaui, ikuti aturan uji ulang ISO 5725-6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Metode ISO untuk kadar lemak memberi r = 0,25% b/b (s_r ≈ 0,089%). Duplo pertama menghasilkan 18,40% dan 18,72% → selisih 0,32% &gt; 0,25% (gagal!). Dua ulangan baru dilakukan sesuai protokol investigasi. Latihan: hitung batas r jika s_r = 1,4 mg/L.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengujian satu laboratorium dalam kondisi keterulangan; tidak menggantikan kendali bias jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menerapkan definisi s_r dari Bab 1C ke keputusan harian. Sumber: ISO 5725-6 Bagian 5.2; ISO 5725-1:2023.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan selisih duplo secara langsung terhadap simpangan baku s_r (bukan 2,8·s_r) sehingga menolak data baik terlalu sering.</p>

  </details>

  <details>
  <summary><h3>B. Analisis varians satu arah (ANOVA) untuk memisahkan s_r dan s_L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung komponen ragam dalam-kelompok (within) dan antar-kelompok (between) untuk studi antar-hari atau antar-lab.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur data ANOVA satu arah: p kelompok (hari/analis/lab) masing-masing n pengulangan</li>
    <li>Hubungan kuadratik: varians reprodusibilitas s_R² = s_r² + s_L² (dengan s_L = komponen antar-lab/antar-hari)</li>
    <li>Pembacaan Mean Square Within (MSW) dan Mean Square Between (MSB) dari tabel ANOVA</li>
    <li>Tindakan ketika MSB &lt; MSW (nilai s_L² negatif ditetapkan menjadi nol)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_r² = MSW; s_L² = max(0, (MSB - MSW) / n); s_R = √(s_r² + s_L²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan desain seimbang p kelompok × n replikasi → periksa pencilan varians (Cochran) dan rata-rata (Grubbs) → hitung tabel ANOVA → ekstrak s_r, s_L, dan s_R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Studi 6 hari × 3 replikasi menghasilkan MSW = 0,040 dan MSB = 0,190. Maka s_r = √0,040 = 0,200; s_L² = (0,190 - 0,040)/3 = 0,050; s_R = √(0,040 + 0,050) = 0,300. Latihan: tafsirkan apa artinya bila s_L jauh lebih besar dibanding s_r.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada desain seimbang satu faktor ISO 5725-2; tidak membahas model campuran bersarang tiga tingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan komponen presisi antara pada Bab 13E dan studi kolaboratif. Sumber: ISO 5725-2 Bagian 7.4; Miller &amp; Miller (2018) Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung simpangan baku gabungan biasa dari seluruh p×n data tanpa memisahkan komponen antar-kelompok.</p>

  </details>

  <details>
  <summary><h3>C. Batas reprodusibilitas (R = 2,8 × s_R) untuk perbandingan antar-lab</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah selisih hasil pengujian antara laboratorium pemasok dan pelanggan masih dalam batas kewajaran metode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi R = 2,8 · s_R sebagai selisih maksimum yang diharapkan pada 95% kasus antara dua lab berbeda</li>
    <li>Perbedaan kritis: selisih kritis (critical difference) saat masing-masing lab melaporkan rata-rata dari n ulangan</li>
    <li>Mengapa sengketa komersial sering timbul ketika dua lab membandingkan hasil tanpa memperhitungkan R</li>
    <li>Penggunaan nilai R dalam kontrak spesifikasi perdagangan komoditas (minyak, mineral, pangan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rata-rata n_1 ulangan di Lab 1 dan n_2 ulangan di Lab 2: CD_95 = 2,8 · √[ s_L² + s_r²·(1/n_1 + 1/n_2)/2 ] (atau sederhana √[R² - r²(1 - 1/n)] bila n_1 = n_2 = n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai r dan R dari standar resmi → hitung batas selisih kritis sesuai jumlah replikasi masing-masing lab → bandingkan |x̄_1 - x̄_2| terhadap CD_95 sebelum mengajukan klaim sengketa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lab pemasok melaporkan rata-rata duplo 42,10% dan lab pembeli melaporkan 42,85% (selisih 0,75%). Jika metode menetapkan r = 0,30% dan R = 0,90%, maka CD_95 = √(0,90² - 0,30²×0,5) = 0,87%. Karena 0,75% ≤ 0,87%, hasil kedua lab sepadan! Latihan: hitung ulang bila keduanya melakukan n = 4 ulangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengatur evaluasi statistik antar-laboratorium; tidak mengatur klausul arbitrase hukum perdagangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data presisi internal dengan sengketa mutu eksternal dan Bab 18. Sumber: ISO 5725-6 Bagian 5.3; Eurachem/CITAC QUAM Edisi ke-3 (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut hasil dari dua laboratorium berbeda di dua negara wajib berselisih kurang dari batas keterulangan r.</p>

  </details>

  <details>
  <summary><h3>D. Model empiris Horwitz dan rasio HorRat untuk evaluasi presisi kolaboratif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kewajaran %RSD metode analitik berdasarkan tingkat konsentrasi analit menurut kurva empiris Horwitz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Horwitz: PRSD_R (%) = 2^(1 - 0,5·log10(C)) ≈ 2·C^(-0,1505), dengan C dalam fraksi massa (g/g)</li>
    <li>Modifikasi Thompson untuk kadar sangat renik (C &lt; 120 ppb): PRSD_R = 22%</li>
    <li>Definisi rasio HorRat_R = RSD_R,teramati / PRSD_R,prediksi</li>
    <li>Kriteria penerimaan umum HorRat: 0,5 ≤ HorRat ≤ 2,0 (atau HorRat_r 0,3–1,3 untuk keterulangan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kadar 1% (C = 0,01): PRSD_R = 2·(0,01)^(-0,1505) = 4,0%. Untuk 1 mg/kg (C = 10^-6): PRSD_R = 16,0%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi konsentrasi analit ke fraksi massa tak bersatuan C → hitung PRSD_R (gunakan 22% bila C &lt; 1,2×10^-7) → bagi RSD hasil uji dengan PRSD_R → evaluasi apakah HorRat berada di rentang 0,5–2,0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah uji kolaboratif logam kadmium pada kadar 0,10 mg/kg (C = 10^-7) memberi RSD_R = 20,5%. Karena C &lt; 120 ppb, PRSD_R = 22% sehingga HorRat = 20,5/22 = 0,93 (sangat baik). Latihan: hitung PRSD_R dan HorRat untuk kadar 10% (C = 0,10) dengan RSD_R = 3,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan patokan empiris rata-rata kimia analitik; tidak menggantikan spesifikasi ketat pada kasus regulasi khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan pembanding objektif bagi fitness for purpose (Bab 1E) dan validasi metode (Bab 15). Sumber: Thompson (2000) Analyst 125:385–386; AOAC Appendix F.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan target presisi 2% untuk residu 10 ppb atau memakai rumus Horwitz dalam satuan mg/L alih-alih fraksi massa g/g.</p>

  </details>

  <details>
  <summary><h3>E. Desain uji banding antar-laboratorium dan penanganan nilai straggler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan protokol ring test kecil dan memisahkan data straggler (1%–5%) dari outlier (&lt; 1%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap uji homogenitas dan stabilitas sampel sebelum dikirim ke laboratorium peserta</li>
    <li>Pemilihan minimal p ≥ 8 laboratorium (ideal 8–15) untuk estimasi s_R yang stabil</li>
    <li>Uji Cochran (varians dalam lab) diikuti uji Grubbs (rata-rata lab)</li>
    <li>Perlakuan ISO 5725: straggler (5% &gt; p ≥ 1%) dipertahankan kecuali ada alasan teknis; outlier (p &lt; 1%) dapat dikeluarkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status uji statistik ISO 5725-2: p ≥ 0,05 (normal), 0,01 ≤ p &lt; 0,05 (straggler *), p &lt; 0,01 (outlier **).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Distribusikan sampel homogen tersandi → kumpulkan hasil mentah beserta rincian metode → jalankan Cochran lalu Grubbs → selidiki setiap tanda * dan ** → hitung ulang s_r dan s_R setelah mengeluarkan outlier sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji kolaboratif 10 laboratorium, Lab 4 menunjukkan nilai rata-rata berstatus outlier (p &lt; 0,01) dan ternyata melaporkan hasil dalam basis basah alih-alih basis kering. Setelah dikoreksi atau dikeluarkan, s_R turun dari 8,4% menjadi 3,2%. Latihan: rancang petunjuk pelaporan hasil agar kesalahan satuan tidak terjadi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyelenggaraan uji kolaboratif kecil untuk metode; uji profisiensi formal dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7E (Cochran) dan Bab 8B (Grubbs) ke alur kerja ISO 5725-2. Sumber: ISO 5725-2 Bagian 6–7; ISO/IEC 17043:2023.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang lebih dari 20% laboratorium peserta secara otomatis demi memperkecil nilai s_R laporan akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Penjaminan Mutu Internal: Kartu Kendali dan Aturan Peringatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pemantauan stabilitas metode jangka panjang menggunakan kartu kendali Shewhart, batas peringatan (±2s), batas tindakan (±3s), dan aturan pola Western Electric.</p>

  <details>
  <summary><h3>A. Konstruksi kartu kendali Shewhart (X-chart dan X̄-chart)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun grafik kendali mutu internal untuk memantau konsistensi sampel kontrol QC dari hari ke hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan garis tengah (CL = x̄ atau nilai acuan), batas peringatan (UWL/LWL = ±2s), dan batas tindakan (UCL/LCL = ±3s)</li>
    <li>Kebutuhan data awal minimal 15–20 titik pengukuran independen lintas beberapa hari sebelum membekukan batas kendali</li>
    <li>Perbedaan kartu kendali berbasis statistik internal (proses aktual) vs target tetap (fitness for purpose)</li>
    <li>Pemilihan sampel kontrol QC yang stabil, homogen, dan sejenis dengan sampel pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CL = x̄_QC; WL = x̄_QC ± 2·s_QC (~95% cakupan); CL/AL = x̄_QC ± 3·s_QC (~99,7% cakupan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis sampel QC pada tiap batch rutin → setelah 20 titik terkumpul tanpa masalah, hitung mean dan s → gambar CL, WL (±2s), dan AL (±3s) → plot titik harian baru secara langsung sebelum merilis data sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel kontrol nitrat (target 25,0 mg/L) selama 20 hari menghasilkan rata-rata 24,9 mg/L dan s = 0,6 mg/L. Garis UWL/LWL berada pada 26,1 / 23,7 mg/L; UCL/LCL berada pada 26,7 / 23,1 mg/L. Latihan: gambar batas kendali untuk sampel QC pH 7,00 dengan s = 0,04.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kartu kendali nilai individu (X-chart) dan rata-rata; tidak membahas kartu atribut p/np industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan sumber data jangka panjang bagi estimasi presisi antara top-down di Bab 13E. Sumber: ISO 7870-2:2023; Nordtest Report TR 569 (Handbook for Internal Quality Control).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai s dari 20 kali injeksi vial yang sama dalam satu jam untuk membangun batas kendali bulanan (batas terlalu sempit).</p>

  </details>

  <details>
  <summary><h3>B. Aturan peringatan Westgard / Western Electric untuk deteksi dini drift</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi pergeseran sistematis halus sebelum titik QC sampai melampaui batas tindakan ±3s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 1_2s (peringatan): 1 titik di luar ±2s — sinyal waspada, periksa kembali</li>
    <li>Aturan 1_3s (tindakan): 1 titik di luar ±3s — hentikan pelaporan, investigasi kesalahan acak/blunder</li>
    <li>Aturan 2_2s (bias): 2 titik berturut-turut di luar ±2s pada sisi yang sama</li>
    <li>Aturan 4_1s dan 10_x (drift bertahap): 4 titik &gt; ±1s sisi sama atau 10 titik berturut-turut di satu sisi garis tengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang palsu (false alarm) alami: 1_2s ≈ 4,6%, sedangkan 1_3s ≈ 0,27% pada proses yang benar-benar stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap titik QC baru terhadap urutan aturan: 1_3s (langsung tahan batch) → 2_2s / 4_1s / 10_x (tanda bias/drift, jadwalkan kalibrasi ulang) → 1_2s (pantau lebih ketat tanpa membuang batch otomatis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tujuh titik QC berturut-turut seluruhnya berada di antara +0,8s dan +1,9s. Meskipun tidak ada yang menyentuh ±2s, pola 4_1s telah dilanggar — indikasi kuat terjadinya pergeseran kalibrasi atau penguapan standar. Latihan: evaluasi 12 titik QC berurutan memakai aturan 1_3s, 2_2s, 4_1s, dan R_4s.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengadaptasi aturan kontrol kualitas analitik kimia/klinis; tidak membahas skema optimasi biaya sampling EWMA penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemantauan drift kalibrasi (CCV) dari Bab 9E. Sumber: Westgard dkk. (1981) Clin. Chem. 27:493–501; Nordtest TR 569.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan dan membuang seluruh batch analisis setiap kali satu titik kebetulan berada sedikit di atas ±2s.</p>

  </details>

  <details>
  <summary><h3>C. Kartu kendali rentang (R-chart) dan duplikasi sampel rutin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantau stabilitas presisi harian dengan mencatat selisih absolut dari pasangan sampel duplo atau QC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan R-chart untuk memantau variabilitas acak terpisah dari pergeseran rata-rata (bias)</li>
    <li>Penggunaan faktor D_4 dan D_3 (untuk n = 2: D_4 = 3,267; D_3 = 0) dalam menghitung batas UCL rentang</li>
    <li>Kartu kendali RPD (%) untuk sampel rutin yang konsentrasinya sangat bervariasi</li>
    <li>Prosedur memilih sampel duplo acak (umumnya 5–10% dari total sampel pelanggan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk duplo (n = 2): R_i = |x_1 - x_2|; R̄ = rata-rata R_i; UWL ≈ 2,51·R̄; UCL = 3,267·R̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil pasangan duplo pada batch rutin → hitung selisih R_i → plot pada R-chart → bila melewati UCL, periksa homogenitas preparasi, pengocokan, atau stabilitas instrumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 pasang duplo kadar protein, rata-rata rentang R̄ = 0,18%. Maka UCL = 3,267 × 0,18% = 0,59% dan UWL = 2,51 × 0,18% = 0,45%. Duplo hari ke-22 berselisih 0,68% (&gt; UCL) menandakan masalah presisi serius. Latihan: bangun R-chart untuk sampel kadar Fe 1–50 mg/L memakai RPD.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus memantau kestabilan presisi jangka pendek; tidak mendeteksi bias lokasi bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas keterulangan r (Bab 16A) ke pemantauan grafis harian. Sumber: ISO 7870-2:2023; Harvey (2021) Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau X-chart rata-rata sehingga lonjakan kesalahan acak tersembunyi selama rata-ratanya masih di dekat garis tengah.</p>

  </details>

  <details>
  <summary><h3>D. Kartu kendali CUSUM untuk deteksi cepat pergeseran bias kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan jumlah kumulatif deviasi guna menangkap bias sistematis kecil (0,5–1,5s) jauh lebih cepat dari Shewhart.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan CUSUM dibanding X-chart dalam mendeteksi pergeseran persisten kecil (misal turun 1,0s)</li>
    <li>Pembentukan grafik kumulatif deviasi terhadap target: S_m = ∑(x_i - T)</li>
    <li>Interpretasi perubahan kemiringan grafik CUSUM (mendatar = stabil, menanjak/menurun tajam = ada bias)</li>
    <li>Penerapan versi tabular (C+ dan C-) untuk otomasi perangkat lunak spreadsheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CUSUM tabular: C+_i = max(0, x_i - (T + K) + C+_(i-1)); C-_i = max(0, (T - K) - x_i + C-_(i-1)), dengan K = 0,5·s dan batas H = 4·s atau 5·s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan nilai target T dan s stabil → hitung K = 0,5·s dan H = 5·s → perbarui C+ dan C- setiap kali data baru masuk → selidiki ketika salah satu melebihi H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu instrumen ICP mengalami penurunan sensitivitas sebesar -1,1s secara konstan. Pada kartu Shewhart belum satu pun titik keluar dari ±2s hingga hari ke-15, tetapi pada CUSUM nilai C- melampaui batas H = 5s pada hari ke-9 (9 × 0,6s = 5,4s). Latihan: hitung nilai C+ dan C- untuk 8 hari data simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penggunaan operasional dasar CUSUM kimia; tidak menurunkan teori average run length (ARL) Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap sensitif bagi aturan Westgard Bab 17B. Sumber: ISO 7870-4:2021; Miller &amp; Miller (2018) Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mereset nilai C+ atau C- ke nol setelah perbaikan kalibrasi selesai dilakukan sehingga sinyal alarm lama terus bertahan.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur tindakan korektif (CAPA) saat status kendali mutu gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah sistematis penahanan hasil, penelusuran akar masalah, dan verifikasi perbaikan sebelum rilis data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tindakan segera: tahan pelaporan seluruh sampel antara QC lulus terakhir dan QC yang gagal</li>
    <li>Pemisahan akar masalah teknis (reagen basi, kolom kotor, salah pipet) vs kesalahan acak satu kali</li>
    <li>Kewajiban analisis ulang minimal 2 ulangan QC segar setelah perbaikan dilakukan</li>
    <li>Pembaruan batas kendali berkala hanya boleh dilakukan bila terjadi perubahan prosedur resmi (bukan menyembunyikan masalah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus CAPA: Tahan → Investigasi → Perbaiki → Verifikasi QC ulang → Rilis/Uji ulang sampel → Dokumentasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda &#x27;hold&#x27; pada sampel terkait → cek urutan kronologis logbook, suhu, dan standar → perbaiki sumber masalah → jalankan QC pembuktian → uji ulang seluruh sampel terdampak jika sumber masalah memengaruhi sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>QC blanko dan kontrol 50 mg/L gagal bersamaan (+18% dari target). Investigasi menunjukkan labu ukur kalibrasi menggunakan larutan stok yang tutupnya kendor dan menguap. Larutan baru dibuat, QC kembali di 49,8 mg/L, dan seluruh 15 sampel hari itu dianalisis ulang. Latihan: susun formulir catatan tindakan korektif singkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penanganan kegagalan QC teknis; tidak membahas manajemen audit korporat ISO 9001 penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin validitas hasil sebelum diterbitkan sebagai laporan ISO/IEC 17025 (Bab 20). Sumber: ISO/IEC 17025:2017 Klausul 7.7 &amp; 8.7; Nordtest TR 569.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengulang sampel QC berulang kali hingga kebetulan masuk rentang tanpa menguji ulang sampel pelanggan yang berada di batch sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Uji Profisiensi Antar-Laboratorium dan Evaluasi Skor Z</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu partisipasi laboratorium dalam skema uji profisiensi (PT) sesuai ISO/IEC 17043:2023 dan ISO 13528:2022 beserta perhitungan dan tafsir skor Z, Z&#x27;, dan En.</p>

  <details>
  <summary><h3>A. Tujuan skema uji profisiensi (PT) menurut ISO/IEC 17043:2023</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fungsi PT sebagai pembuktian kompetensi eksternal independen bagi laboratorium terakreditasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan mendasar PT (evaluasi kinerja lab terhadap nilai acuan) dengan studi kolaboratif metode (evaluasi metode)</li>
    <li>Kewajiban memperlakukan sampel PT persis seperti sampel rutin pelanggan (tidak boleh diperlakukan istimewa)</li>
    <li>Cara menentukan nilai ditetapkan (assigned value, x_pt): CRM, formulasi, atau konsensus peserta robust</li>
    <li>Peran penyedia PT terakreditasi ISO/IEC 17043:2023 dalam menjamin homogenitas dan stabilitas sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema PT mengevaluasi jarak hasil laboratorium x_i terhadap nilai ditetapkan x_pt dalam skala simpangan baku penilaian σ_pt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih skema PT terakreditasi yang sesuai ruang lingkup → jadwalkan sampel PT dalam antrean rutin → laporkan hasil tepat waktu sesuai satuan yang diminta → tinjau laporan akhir segera setelah terbit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laboratorium pengujian air limbah wajib ikut PT minimal satu kali per siklus akreditasi untuk tiap parameter utama (COD, BOD, logam berat). Latihan: sebutkan 3 alasan mengapa memberi 10 ulangan ekstra khusus pada sampel PT justru menyesatkan evaluasi kinerja sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perspektif laboratorium peserta; tidak membahas rincian manajemen internal penyedia PT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan verifikasi eksternal selain CRM (Bab 14) dan QC internal (Bab 17). Sumber: ISO/IEC 17043:2023 Bagian 4–7; ISO 13528:2022.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan sampel PT hanya kepada analis paling senior menggunakan standar yang baru dibuka sambil memperlakukan sampel pelanggan secara biasa.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan dan interpretasi skor Z klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor Z dari laporan PT dan menafsirkan kategori kinerja memuaskan, peringatan, dan tidak memuaskan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus skor Z = (x_i - x_pt) / σ_pt</li>
    <li>Tiga pita evaluasi resmi ISO 13528: |Z| ≤ 2,0 (memuaskan), 2,0 &lt; |Z| &lt; 3,0 (dipertanyakan/peringatan), |Z| ≥ 3,0 (tidak memuaskan)</li>
    <li>Arti tanda positif (+) dan negatif (-) pada skor Z sebagai petunjuk arah bias</li>
    <li>Mengapa σ_pt sebaiknya berbasis fitness for purpose bukan semata simpangan baku peserta yang terlalu sempit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (x_i - x_pt) / σ_pt. Bila |Z| ≥ 3,0 wajib dilakukan investigasi akar masalah dan tindakan korektif terdokumentasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesesuaian satuan dan basis pelaporan → hitung selisih terhadap x_pt → bagi dengan σ_pt → tafsirkan besarnya dan tanda Z → bandingkan tren Z dari beberapa putaran sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan PT timbal menetapkan x_pt = 50,0 µg/L dan σ_pt = 1,2 µg/L. Laboratorium melaporkan x_i = 48,2 µg/L. Skor Z = (48,2 - 50,0) / 1,2 = -1,50 (memuaskan, bias kecil negatif). Jika lab lain melaporkan 46,0 µg/L, Z = -3,33 (tidak memuaskan). Latihan: hitung skor Z untuk 5 peserta dan klasifikasikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku apabila ketidakpastian nilai ditetapkan u(x_pt) cukup kecil (&lt; 0,3·σ_pt).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke skor Z&#x27; dan En di Bab 18C–18D. Sumber: ISO 13528:2022 Bagian 9.4; Eurachem PT Guide (2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap |Z| = 1,9 selalu sempurna meski dalam lima putaran berturut-turut skor selalu berada di +1,7 hingga +1,9 (bias sistematis persisten!).</p>

  </details>

  <details>
  <summary><h3>C. Skor Z&#x27; (z-prime) dan skor En saat ketidakpastian ikut dinilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan skor Z&#x27; dan En apabila ketidakpastian nilai ditetapkan besar atau bila lab juga melaporkan ketidakpastiannya sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan wajib memakai Z&#x27;: saat u(x_pt) ≥ 0,3 · σ_pt agar ketidakpastian nilai acuan tidak menghukum peserta</li>
    <li>Definisi skor En (normalized error) yang menguji konsistensi klaim ketidakpastian laboratorium U(x_i)</li>
    <li>Kriteria evaluasi En: |En| ≤ 1,0 (memuaskan) dan |En| &gt; 1,0 (tidak memuaskan)</li>
    <li>Mengapa laboratorium dengan ketidakpastian U terlalu kecil (overconfident) mudah gagal pada skor En</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Z&#x27; = (x_i - x_pt) / √(σ_pt² + u(x_pt)²); En = (x_i - x_pt) / √(U(x_i)² + U(x_pt)²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio u(x_pt)/σ_pt → jika ≥ 0,3 gunakan Z&#x27; → jika skema meminta penilaian klaim ketidakpastian, hitung En memakai U dengan faktor cakupan k = 2 yang sama untuk kedua pihak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil lab x_i = 48,2 ± 1,8 mg/kg (U_i = 1,8), nilai acuan x_pt = 50,0 ± 0,8 mg/kg (U_pt = 0,8). Maka En = |48,2 - 50,0| / √(1,8² + 0,8²) = 1,8 / 1,97 = 0,91 (memuaskan, ≤ 1,0). Jika lab mengklaim U_i = 0,5 secara tidak realistis, En melonjak ke 1,91 (gagal!). Latihan: bandingkan skor Z vs Z&#x27; saat u(x_pt) = 0,8 dan σ_pt = 1,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan hasil peserta dan nilai acuan independen; bila nilai acuan berasal dari konsensus sedikit peserta, pertimbangkan efek korelasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keabsahan anggaran ketidakpastian U yang disusun di Bab 12–13. Sumber: ISO 13528:2022 Bagian 9.5 &amp; 9.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ketidakpastian baku u (k = 1) di lab sambil membandingkannya dengan U_pt (k = 2) dari sertifikat.</p>

  </details>

  <details>
  <summary><h3>D. Statistik robust ISO 13528 (Algoritma A) untuk konsensus peserta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana penyedia PT menetapkan x_pt dan σ_pt yang kebal terhadap peserta bermasalah tanpa membuang data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan mengapa rata-rata dan simpangan baku klasik gagal jika ada 2 dari 20 peserta salah desimal 10×</li>
    <li>Prinsip winsorizing dalam Algoritma A ISO 13528 untuk menekan pengaruh nilai ekstrem secara iteratif</li>
    <li>Pembandingan cepat menggunakan median dan scaled MAD (1,4826 × MAD)</li>
    <li>Risiko distribusi bimodal bila setengah peserta memakai metode yang berbeda ekstraksinya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahap awal Algoritma A: x* = median(x_i) dan s* = 1,4826 × median(|x_i - x*|), lalu nilai di luar x* ± 1,5·s* dibatasi (winsorized) hingga konvergen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa histogram peserta terlebih dahulu untuk memastikan unimodal → jalankan estimasi awal median &amp; MAD → lakukan iterasi pembatasan hingga perubahan x* dan s* sangat kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua belas peserta menghasilkan hasil mayoritas 10,0–10,5 mg/L namun satu peserta salah ketik 102 mg/L. Mean klasik melompat ke 17,9 mg/L (tidak berguna), sedangkan median/Algoritma A mempertahankan konsensus di 10,2 mg/L. Latihan: identifikasi potensi bimodalitas dari histogram dua puncak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan prinsip statistik robust ISO 13528 untuk peserta PT; implementasi komputasi iteratif penuh dirujuk langsung ke standar ISO.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pendekatan robust MAD dari Bab 8D ke skala antar-laboratorium. Sumber: ISO 13528:2022 Annex C (Algorithm A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap konsensus peserta otomatis benar secara metrologi meski mayoritas peserta memakai metode lama yang memiliki bias sistemik sama.</p>

  </details>

  <details>
  <summary><h3>E. Investigasi kegagalan PT, analisis tren skor Z multi-putaran, dan tindak lanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tindakan korektif terstruktur ketika skor Z berada di pita peringatan atau tidak memuaskan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa investigasi kegagalan PT: kesalahan pengetikan/satuan, pengenceran, kalibrasi, blanko, atau metode ekstraksi</li>
    <li>Analisis grafik deret waktu skor Z (running Z-score plot) dan nilai RSZ (rescaled sum of z-scores)</li>
    <li>Mengapa tren naik/turun perlahan di rentang -2 hingga +2 tetap perlu ditindaklanjuti sebelum gagal</li>
    <li>Verifikasi keberhasilan CAPA melalui analisis CRM atau keikutsertaan PT putaran ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika RSZ = (∑ Z_i) / √n melampaui ±2,0 atau ±3,0 dalam serangkaian putaran, terdapat indikasi kuat bias sistematis jangka panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai audit dari hal sederhana (verifikasi laporan &amp; perhitungan) → cek data mentah &amp; kurva kalibrasi → periksa reagen &amp; alat → terapkan tindakan korektif → verifikasi dengan CRM independen atau PT tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4 putaran PT berturut-turut, lab memperoleh Z = +1,4; +1,6; +1,5; +1,9. Meskipun belum pernah mencapai +2,0, nilai RSZ = 6,4 / √4 = +3,2 (bukti bias positif kronis!). Pemeriksaan menemukan standar stok telah menguap sebagian. Latihan: susun daftar periksa 6 langkah investigasi saat Z = -3,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada tindak lanjut teknis kegagalan PT; tidak membahas sanksi administratif lembaga akreditasi tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus peningkatan mutu berkelanjutan ISO/IEC 17025 (Bab 20). Sumber: Eurachem Guide Selection, Use and Interpretation of PT Schemes (2021); ISO/IEC 17025:2017 Klausul 7.7.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis &#x27;diduga kesalahan acak analis&#x27; sebagai akar masalah kegagalan |Z| ≥ 3 tanpa bukti teknis nyata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Ketertelusuran Metrologi, Kalibrasi, dan Integritas Data (ALCOA+)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menegaskan fondasi fisik (rantai kalibrasi ke SI) dan fondasi dokumentasi digital/kertas (prinsip ALCOA+) agar setiap angka kuantitatif sah secara teknis dan audit.</p>

  <details>
  <summary><h3>A. Rantai ketertelusuran metrologi tak terputus ke satuan SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh hasil pengukuran kimia terhubung ke definisi internasional melalui rantai kalibrasi terdokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi VIM: sifat hasil pengukuran yang dapat dihubungkan ke acuan melalui rantai kalibrasi tak terputus beserta ketidakpastiannya</li>
    <li>Hirarki kalibrasi: standar primer BIPM/NMI → standar kerja/CRM → kalibrasi neraca/buret → hasil sampel rutin</li>
    <li>Mengapa sertifikat tanpa pernyataan ketidakpastian dan rujukan laboratorium terakreditasi memutus rantai ketertelusuran</li>
    <li>Ketertelusuran kimia yang lebih kompleks dibanding fisika karena ketergantungan pada kemurnian dan efek matriks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tautan dalam rantai kalibrasi wajib menyatakan nilai, ketidakpastian U, faktor cakupan k, dan identitas acuan di atasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan alat kritis (neraca, termometer, anak timbang, CRM, labu ukur) → pastikan setiap sertifikat masih berlaku dan diterbitkan lembaga berwenang (KAN/ISO 17025 atau NMI) → simpan jejak dokumen bersama data validasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laboratorium menimbang sampel dengan neraca yang hanya &#x27;dikalibrasi sendiri&#x27; menggunakan uang logam yang tidak diketahui massanya. Rantai ketertelusuran putus total sehingga seluruh hasil analisis tidak sah dalam audit. Latihan: gambar rantai ketertelusuran untuk pengukuran kadar Pb dalam air minum.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketertelusuran kimia analitik rutin; tidak membahas realisasi kuantum kilogram/ampere di NMI.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat struktural bagi klaim akurasi CRM (Bab 14) dan ISO/IEC 17025 (Bab 20). Sumber: JCGM 200:2012 Bagian 2.41; ILAC P10:07/2020.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penanda &#x27;sudah diservis teknisi pabrik&#x27; sebagai bukti ketertelusuran metrologi resmi.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan kalibrasi, verifikasi antara (intermediate check), dan penyesuaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan aktivitas penentuan kesalahan alat secara formal dari pengecekan harian di antara dua jadwal kalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi: menentukan hubungan antara nilai baca alat dan nilai acuan beserta ketidakpastian (tanpa mengubah alat)</li>
    <li>Penyesuaian (adjustment/cal button): tindakan fisik/elektronik agar bacaan alat kembali tepat</li>
    <li>Verifikasi antara (intermediate check): pengecekan cepat mingguan/harian (misal anak timbang cek) untuk menjaga keyakinan</li>
    <li>Evaluasi data sebelum penyesuaian (&#x27;as found&#x27;) guna mengetahui apakah data sebelumnya terdampak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu catat data &#x27;as found&#x27; sebelum adjustment dan &#x27;as left&#x27; sesudah adjustment.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan interval kalibrasi berbasis risiko dan frekuensi pakai → jadwalkan intermediate check di antara kalibrasi → bila check gagal, lakukan evaluasi dampak terhadap sampel sejak check lulus terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah neraca menunjukkan bacaan 9,9982 g pada anak timbang cek 10,0000 g (galat -1,8 mg, melebihi batas ±0,5 mg). Neraca tidak boleh langsung ditekan tombol kalibrasi otomatis sebelum dilakukan evaluasi data &#x27;as found&#x27; pada sampel sebelumnya. Latihan: susun jadwal intermediate check untuk neraca, pH meter, dan spektrofotometer.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada praktik ISO/IEC 17025 Klausul 6.4; tidak membahas prosedur mekanis pembongkaran instrumen.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan komponen ketidakpastian neraca dan labu ukur di Bab 13. Sumber: ISO/IEC 17025:2017 Klausul 6.4; ILAC G24 / OIML D 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan tombol auto-calibrate setiap pagi tanpa mencatat apakah nilai pembacaan sebelumnya menyimpang.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip integritas data ALCOA+ dalam pencatatan laboratorium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sembilan atribut ALCOA+ untuk memastikan data mentah tidak diubah, dipalsukan, atau hilang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ALCOA dasar: Attributable (dapat ditelusur ke orang), Legible (terbaca), Contemporaneous (dicatat saat itu juga), Original (asli), Accurate (akurat)</li>
    <li>Ekstensi +: Complete (lengkap), Consistent (konsisten kronologis), Enduring (tahan lama), Available (tersedia saat audit)</li>
    <li>Larangan praktik mencoret hingga tak terbaca, menulis di kertas buram lalu menyalin, atau berbagi akun login instrumen</li>
    <li>Cara koreksi kesalahan tulis di logbook kertas: coret satu garis, tulis angka benar, paraf, tanggal, dan alasan singkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi sah (single-line strikethrough): nilai salah tetap terbaca jelas disertai identitas pengoreksi, tanggal, dan alasan teknis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan akun pengguna unik untuk tiap analis → catat angka langsung ke logbook/ELN saat pengukuran → aktifkan kunci penghapusan pada folder data mentah → lakukan tinjauan log audit sebelum rilis sertifikat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis keliru menulis berat labu 24,5182 g menjadi 24,5812 g. Tindakan yang benar adalah mencoret satu garis pada 24,5812, menulis 24,5182 di sebelahnya, membubuhkan paraf, tanggal, dan keterangan &#x27;salah transposisi&#x27;. Latihan: identifikasi 5 pelanggaran ALCOA+ dalam skenario catatan lab harian.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada integritas data pengujian kimia; tidak membahas kepatuhan siber jaringan korporat penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aturan dokumentasi penolakan pencilan (Bab 8E) dan audit ISO/IEC 17025. Sumber: WHO TRS No. 996 Annex 5 (2016); MHRA GxP Data Integrity Guidance (2018).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tinta koreksi (tip-ex) di buku log laboratorium atau membiarkan semua analis masuk ke perangkat lunak HPLC menggunakan satu akun &#x27;Admin&#x27;.</p>

  </details>

  <details>
  <summary><h3>D. Validasi spreadsheet dan perangkat lunak pengolahan data analitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rumus Excel, skrip perhitungan, dan macro laboratorium bebas galat formula sebelum dipakai rutin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa spreadsheet tanpa perlindungan sel dan uji verifikasi menjadi sumber kesalahan sistematik terbesar</li>
    <li>Protokol uji kotak hitam (black-box testing): bandingkan output spreadsheet terhadap hitungan tangan/independen</li>
    <li>Penguncian sel rumus, kontrol versi berkas (v1.0, v1.1), dan pencatatan perubahan (change log)</li>
    <li>Uji kasus batas (edge cases): nilai blanko nol, angka negatif, atau sel kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rumus perhitungan wajib teruji minimal pada 3 skenario: kondisi rendah, normal, dan kondisi batas ekstrem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang spreadsheet memisahkan tab input, tab rumus terkunci, dan tab laporan → uji seluruh rumus secara independen → proteksi rumus dengan kata sandi → beri nomor versi dan simpan riwayat perubahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah spreadsheet validasi secara diam-diam memakai rumus STDEV.P alih-alih STDEV.S serta memotong rentang baris hingga baris 15 padahal data mencapai baris 18. Validasi black-box langsung menangkap kedua bug tersebut. Latihan: susun daftar periksa 6 poin verifikasi spreadsheet kurva kalibrasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada verifikasi spreadsheet analitik laboratorium; tidak membahas rekayasa perangkat lunak skala enterprise.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan aritmetika STDEV.P (Bab 4B) dan pembulatan dini (Bab 3C) dalam operasi rutin. Sumber: ISO/IEC 17025:2017 Klausul 7.11; Eurachem/CITAC Guide Validation of Analytical Software.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah rumus di berkas Excel master secara langsung untuk satu sampel aneh tanpa membuat salinan versi terkendali.</p>

  </details>

  <details>
  <summary><h3>E. Manajemen risiko keamanan arsip, backup, dan peninjauan audit trail</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin data elektronik dan rekaman audit tetap utuh, terlindungi dari kehilangan, dan dapat diakses selama masa retensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan strategi pencadangan otomatis (3-2-1 backup) agar data kromatogram/spektrum tidak hilang akibat kerusakan cakram</li>
    <li>Apa yang wajib diperiksa supervisor dalam audit trail: re-integration manual, penghapusan injeksi, dan perubahan waktu sistem</li>
    <li>Pencegahan praktik &#x27;test injection&#x27; (menguji sampel dengan nama samaran sebelum pencatatan resmi)</li>
    <li>Periode retensi rekaman sesuai tuntutan ISO/IEC 17025 dan regulasi sektor terkait</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit trail wajib aktif secara permanen (tidak dapat dimatikan oleh analis biasa) dan ditinjau secara berkala sebelum rilis hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan hak akses analis (input/run) dari administrator sistem (konfigurasi) → jadwalkan backup otomatis harian dan uji pemulihan berkala → periksa catatan integrasi ulang manual pada tiap batch kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat audit internal, ditemukan tiga kali integrasi manual puncak kromatografi tepat pada sampel uji profisiensi tanpa catatan persetujuan supervisor. Temuan ini diklasifikasikan sebagai ketidaksesuaian mayor integritas data. Latihan: rancang daftar periksa tinjauan audit trail untuk satu batch HPLC.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prosedur operasional pengamanan rekaman pengujian; tidak membahas spesifikasi perangkat keras server.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fondasi kepercayaan data sebelum masuk ke sistem akreditasi penuh Bab 20. Sumber: ISO/IEC 17025:2017 Klausul 7.11 &amp; 8.4; FDA 21 CFR Part 11 (referensi industri).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan data mentah instrumen hanya pada satu komputer lokal tua tanpa pernah melakukan backup ke media terpisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Akreditasi ISO/IEC 17025:2017 dan Pelaporan Kepatuhan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup mengintegrasikan seluruh aspek akurasi, presisi, validasi, dan ketidakpastian ke dalam sistem akreditasi ISO/IEC 17025:2017 serta aturan keputusan pernyataan kesesuaian.</p>

  <details>
  <summary><h3>A. Arsitektur Klausul 7 ISO/IEC 17025:2017 terkait mutu hasil uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan bagaimana setiap topik teknis buku ini memenuhi persyaratan teknis inti standar akreditasi laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausul 7.2: pemilihan, verifikasi, dan validasi metode pengujian</li>
    <li>Klausul 7.6: evaluasi ketidakpastian pengukuran (termasuk pengakuan kasus pengecualian jika tidak dapat dihitung ketat)</li>
    <li>Klausul 7.7: penjaminan keabsahan hasil (QC internal, CRM, kartu kendali, dan uji profisiensi eksternal)</li>
    <li>Klausul 7.8: pelaporan hasil yang jujur, lengkap, dan memuat pernyataan kesesuaian bila diminta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan teknis ISO/IEC 17025:2017 menuntut bukti objektif yang terhubung mulus antara Klausul 6.4/6.5 (kalibrasi &amp; ketertelusuran), 7.2 (validasi), 7.6 (ketidakpastian), 7.7 (QC/PT), dan 7.8 (laporan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks kepatuhan silang antara SOP laboratorium dan Klausul 7 → kumpulkan rekaman objektif untuk tiap subklausul → pastikan personel memahami mengapa setiap prosedur dijalankan (bukan sekadar menghafal dokumen).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam asesmen KAN, asesor menelusuri satu laporan uji timbal air minum: memeriksa verifikasi metode (7.2), sertifikat kalibrasi AAS &amp; CRM (6.4/6.5), anggaran ketidakpastian U (7.6), kartu kendali &amp; skor Z PT terakhir (7.7), hingga kejelasan format laporan (7.8). Latihan: petakan celah kesiapan untuk satu metode di lab Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi teknis Klausul 7; tidak menguraikan persyaratan struktur organisasi dan manajemen Klausul 4–5 atau Klausul 8 opsi B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh materi dari Bab 1 hingga Bab 19 ke dalam satu peta akreditasi. Sumber: ISO/IEC 17025:2017 Klausul 6.4, 6.5, 7.2, 7.6, 7.7, 7.8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memiliki tumpukan dokumen SOP tebal yang rapi namun tidak dapat menunjukkan bukti data mentah validasi atau kartu kendali saat asesmen.</p>

  </details>

  <details>
  <summary><h3>B. Aturan keputusan (decision rule) dan guard band menurut ILAC G8:09/2019</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan tegas dalam menyatakan &#x27;lulus&#x27; atau &#x27;tidak lulus&#x27; ketika ketidakpastian pengukuran bertumpang tindih dengan batas spesifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat kategori keputusan: penerimaan sederhana (binary), penerimaan berjaga (guarded acceptance), penolakan berjaga (guarded rejection), dan tidak pasti/inkonklusif</li>
    <li>Definisi guard band w = r·U (biasanya w = U untuk kepastian tinggi ≥ 95% bahwa sampel di bawah batas)</li>
    <li>Kewajiban menyepakati aturan keputusan bersama pelanggan di tahap kaji ulang permintaan (Klausul 7.1.3)</li>
    <li>Dampak perbedaan tingkat risiko konsumen (false accept) dan risiko produsen (false reject)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan guard band w = U (batas atas L): dinyatakan LULUS hanya jika hasil x ≤ L - U; dinyatakan GAGAL bila x &gt; L + U; area di antara L - U dan L + U adalah zona abu-abu/tidak pasti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi batas spesifikasi regulasi → ambil nilai ketidakpastian diperluas U → sepakati tingkat risiko bersama pelanggan (ILAC G8) → tetapkan nilai guard band w → terapkan secara konsisten tanpa mengubah aturan setelah melihat angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batas maksimum Pb dalam mainan adalah 90 mg/kg; hasil uji 86 ± 6 mg/kg (k = 2). Pada binary acceptance (w = 0): LULUS karena 86 ≤ 90. Pada guarded acceptance (w = U = 6, batas 84 mg/kg): TIDAK DAPAT DINYATAKAN LULUS karena ujung atas (92 mg/kg) melewati 90! Latihan: evaluasi dua skenario lain di batas bawah minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aturan keputusan teknis berbasis ketidakpastian ILAC G8; tidak menggantikan aturan spesifik dalam regulasi perundang-undangan tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mengaplikasikan angka U dari Bab 12–13 dan batas satu sisi Bab 5E. Sumber: ILAC G8:09/2019 (Guidelines on Decision Rules and Statements of Conformity); Eurachem (2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerbitkan kata &#x27;LULUS&#x27; pada sertifikat uji ketika hasil berada tepat di 89,8 ± 4,0 mg/kg (batas 90) tanpa menyebutkan aturan keputusan yang dipakai.</p>

  </details>

  <details>
  <summary><h3>C. Format laporan hasil pengujian yang transparan dan anti-ambigu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun isi laporan/sertifikat uji agar memenuhi kewajiban kejelasan metrologi dan kebutuhan pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen teknis wajib: identitas sampel, metode yang dipakai, hasil beserta satuan &amp; basis, U beserta k (bila relevan), dan status koreksi</li>
    <li>Penjelasan tegas bila ada penyimpangan dari metode atau kondisi sampel tidak sesuai (misal suhu tiba di luar batas)</li>
    <li>Pernyataan tegas kapan ketidakpastian wajib dicantumkan (relevan bagi validitas, diminta pelanggan, atau memengaruhi kesesuaian)</li>
    <li>Cara menuliskan hasil di bawah LOD/LOQ secara jelas disertai angka batas numeriknya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan lengkap minimal: &#x27;Kadar X = (nilai ± U) satuan (basis), dengan k = 2 (~95% tingkat kepercayaan). Aturan keputusan: ...&#x27;</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap angka terhadap pembulatan U (Bab 3E) → pastikan satuan &amp; basis tertulis jelas → cantumkan status koreksi recovery/blanko → sertakan catatan aturan keputusan bila menerbitkan opini lulus/gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan contoh yang baik: &#x27;Pb = 12,4 ± 0,8 µg/L (k = 2, tingkat kepercayaan ~95%), metode SNI ...; blanko metode &lt; 0,5 µg/L; tidak dikoreksi recovery (recovery validasi 98%).&#x27; Latihan: perbaiki 3 contoh draf sertifikat uji yang ambigu.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada substansi teknis pelaporan analitik; tidak mengatur tata letak logo atau ketentuan hukum tanda tangan digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup alur disiplin angka dan satuan dari Bab 3. Sumber: ISO/IEC 17025:2017 Klausul 7.8.2–7.8.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan &#x27;tidak terdeteksi (ND)&#x27; tanpa mencantumkan angka numerik LOD/LOQ metodenya sehingga pembaca mengira kadarnya tepat nol.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi audit teknis: menelusuri jejak dari laporan akhir ke data mentah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kesiapan menghadapi pertanyaan tajam asesor dengan melakukan telusur balik (vertical audit) satu sampel nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan penelusuran vertikal: sertifikat akhir → lembar kerja perhitungan → data mentah instrumen → kurva kalibrasi → QC batch → validasi &amp; kalibrasi alat</li>
    <li>Lima pertanyaan kritis yang paling sering muncul mengenai akurasi, presisi, dan ketidakpastian</li>
    <li>Mengidentifikasi ketidaksesuaian umum: rumus salah, CRM kedaluwarsa, ketidakpastian lupa diperbarui, atau skor PT gagal tanpa CAPA</li>
    <li>Sikap profesional saat menghadapi temuan asesmen: berbasis bukti, tenang, dan fokus pada perbaikan akar masalah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target telusur balik: setiap angka akhir harus dapat direkonstruksi ulang 100% hanya dari berkas arsip data mentah dan SOP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih secara acak satu laporan uji terbaru → minta analis merekonstruksi seluruh angka di spreadsheet kosong → periksa seluruh tanda tangan, tanggal sertifikat CRM, dan grafik kendali pada tanggal analisis tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam simulasi internal, terungkap bahwa analis menggunakan faktor pengenceran 10× di kertas namun mengetik 5× di Excel, sementara supervisor tidak meninjau log persiapan. Perbaikan segera dilakukan sebelum asesmen resmi. Latihan: jalankan daftar periksa telusur vertikal 8 tahap untuk satu sampel.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas teknik persiapan audit teknis laboratorium kimia; tidak menguraikan protokol sertifikasi auditor eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keterpaduan seluruh Bab 1–19 dalam kondisi nyata. Sumber: ISO/IEC 17025:2017 Klausul 8.8 (Audit Internal); ISO 19011:2018.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiapkan bukti audit secara tergesa-gesa sehari sebelum asesor datang tanpa membiasakan tinjauan rutin per batch.</p>

  </details>

  <details>
  <summary><h3>E. Peta jalan peningkatan mutu berkelanjutan dan studi kasus lintas sektor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prioritas investasi perbaikan mutu (pelatihan analis, kalibrasi, CRM, atau otomasi) berdasar kontribusi varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan prinsip Pareto dalam anggaran ketidakpastian: perbaiki kontributor terbesar (&gt; 50% varians) terlebih dahulu</li>
    <li>Perbandingan fokus akurasi/presisi di sektor pangan (matriks kompleks/LOQ), farmasi (presisi ketat/ALCOA+), dan lingkungan (ketidakpastian sampling)</li>
    <li>Pemantauan tahunan tren skor Z PT, angka keluhan pelanggan, dan tingkat pengulangan QC sebagai KPI laboratorium</li>
    <li>Menjaga keseimbangan sehat antara kecepatan layanan (turnaround time) dan disiplin mutu metrologi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas investasi mutu ditentukan oleh nilai reduksi varians Δu_c² per satuan biaya perbaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kontributor ketidakpastian terbesar tiap metode → evaluasi tren QC dan PT setahun terakhir → tetapkan 2–3 proyek perbaikan terukur untuk tahun berikutnya → ukur ulang penurunan ketidakpastian setelah implementasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis Pareto menunjukkan 78% ketidakpastian pengujian pestisida berasal dari tahap homogenisasi dan ekstraksi manual (bukan detektor GC-MS). Membeli detektor baru yang lebih mahal hampir tidak memperbaiki hasil, sedangkan otomatisasi ekstraksi memangkas U hingga 40%. Latihan: susun rencana peningkatan mutu 12 bulan untuk laboratorium yang ingin meraih akreditasi pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Merangkum strategi peningkatan mutu teknis laboratorium kimia; tidak membahas perencanaan bisnis pemasaran jasa uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup reflektif dan jembatan menuju buku-buku analisis instrumental serta elektrokimia berikutnya. Sumber: Eurachem/CITAC QUAM Edisi ke-3 (2012); ISO/IEC 17025:2017 Klausul 8.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran besar untuk meningkatkan presisi langkah yang kontribusi variansnya kurang dari 2% sementara mengabaikan sumber bias terbesar.</p>

  </details>

</details>

<h2>Daftar Referensi Utama Terverifikasi</h2>
<ul>
  <li>JCGM 100:2008. Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM). BIPM.</li>
  <li>JCGM 101:2008. Evaluation of measurement data — Supplement 1 to the Guide to the expression of uncertainty in measurement — Propagation of distributions using a Monte Carlo method. BIPM.</li>
  <li>JCGM 200:2012. International vocabulary of metrology — Basic and general concepts and associated terms (VIM), Edisi ke-3. BIPM.</li>
  <li>ISO 5725-1:2023. Accuracy (trueness and precision) of measurement methods and results — Part 1: General principles and definitions.</li>
  <li>ISO 5725-2:2019 &amp; ISO 5725-6:1994. Basic method for determination of repeatability/reproducibility &amp; Use in practice of accuracy values.</li>
  <li>ISO/IEC 17025:2017. General requirements for the competence of testing and calibration laboratories.</li>
  <li>ISO/IEC 17043:2023. Conformity assessment — General requirements for the competence of proficiency testing providers.</li>
  <li>ISO 13528:2022. Statistical methods for use in proficiency testing by interlaboratory comparison.</li>
  <li>Eurachem/CITAC Guide. Quantifying Uncertainty in Analytical Measurement (QUAM), Edisi ke-3 (2012), eds. S. L. R. Ellison &amp; A. Williams, ISBN 978-0-948926-30-3.</li>
  <li>Eurachem Guide. The Fitness for Purpose of Analytical Methods: A Laboratory Guide to Method Validation and Related Topics, Edisi ke-2 (2014).</li>
  <li>ICH Q2(R2). Validation of Analytical Procedures. EMA/CHMP/ICH/82072/2006 (terbit 22 Desember 2023, efektif 14 Juni 2024).</li>
  <li>ILAC G8:09/2019. Guidelines on Decision Rules and Statements of Conformity.</li>
  <li>ILAC P10:07/2020. ILAC Policy on Metrological Traceability of Measurement Results.</li>
  <li>Nordtest Report TR 537 (Edisi ke-4, 2017). Handbook for Calculation of Measurement Uncertainty in Environmental Laboratories.</li>
  <li>Miller, J. N., &amp; Miller, J. C. (2018). Statistics and Chemometrics for Analytical Chemistry. Pearson Education (ISBN 9780131291928).</li>
  <li>Skoog, D. A., West, D. M., Holler, F. J., &amp; Crouch, S. R. (2022). Fundamentals of Analytical Chemistry, Edisi ke-10. Cengage Learning.</li>
  <li>Harris, D. C., &amp; Lucy, C. A. (2020). Quantitative Chemical Analysis, Edisi ke-10. W. H. Freeman.</li>
  <li>Harvey, D. (2021). Analytical Chemistry 2.1. Open Textbook / LibreTexts.</li>
</ul>
