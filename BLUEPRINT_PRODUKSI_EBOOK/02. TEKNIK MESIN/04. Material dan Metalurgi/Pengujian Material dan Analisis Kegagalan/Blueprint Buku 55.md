<h1>Analisis Kimia dan Kristalografi: OES, XRF, dan XRD</h1>
<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) · Rumpun Material dan Metalurgi · Cabang Pengujian Material dan Analisis Kegagalan · Buku 55 · 18 bab (91 subbab)</p>
<p><strong>Batas Cakupan:</strong> Spektrometri emisi optik (OES spark) untuk baja; XRF handheld untuk verifikasi grade di lapangan; pembakaran karbon dan belerang (LECO) pengantar; XRD: identifikasi fasa, regangan sisa, dan tekstur pengantar; pembatasan (sampel larutan, kalibrasi, kuantifikasi kasar versus akurat); pemilihan metode sesuai tujuan. TIDAK membahas EDS dan mikroskopi (milik Buku 51 (Material dan Metalurgi)), dan tidak membahas standar grade dan mill certificate (milik Buku 11 (Material dan Metalurgi)).</p>
<p><strong>Sasaran Pembaca &amp; Prasyarat:</strong> Teknisi dan insinyur laboratorium pengujian material, inspektor verifikasi material positif (PMI), analis metalurgi, dan mahasiswa teknik mesin/material tingkat menengah hingga lanjut. Prasyarat meliputi pemahaman dasar kimia analitik, struktur kristal logam (BCC, FCC, HCP), hukum Bragg, serta pembacaan laporan pengujian material sesuai kerangka kerja laboratorium.</p>
<p><strong>Catatan Penyusunan:</strong> Cetak biru ini disusun sebagai acuan struktur produksi buku teks teknis terapan yang menjembatani prinsip fisika instrumen, standar pengujian internasional (ASTM, API, SAE), kalibrasi dan ketidakpastian pengukuran, hingga alur keputusan pemilihan metode analisis kimia dan kristalografi pada baja dan paduan rekayasa. Seluruh contoh perhitungan kuantitatif menggunakan konstanta fisika dan persamaan standar yang dapat diverifikasi ulang secara mandiri.</p>

<h2>Daftar Bab Buku 55</h2>

<details>
<summary><h2>Bab 1: Peta Analisis Kimia dan Kristalografi Material</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini membedakan informasi komposisi unsur dari informasi fasa kristalografi, memetakan peran OES, XRF, pembakaran LECO, dan XRD, serta menegaskan batas cakupan Buku 55 terhadap Buku 51 dan Buku 11.</p>

  <details>
  <summary><h3>A. Komposisi Kimia versus Struktur Fasa Kristal</h3></summary>
  <p><strong>Catatan:</strong> Dua pertanyaan analitik yang berbeda namun saling melengkapi dalam evaluasi logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan informasi yang dihasilkan oleh pengujian komposisi unsur (OES, XRF, LECO) dari pengujian struktur fasa (XRD).</p>
  <h4>Poin bahasan</h4><p>Mengapa dua baja dengan komposisi kimia identik dapat memiliki sifat mekanik berbeda drastis; peran unsur kimia (C, Cr, Ni, Mo) vs keberadaan fasa kristal (ferit, austenit, martensit, karbida); kebutuhan menggabungkan data kimia dan kristalografi dalam investigasi material.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis kimia kuantitatif mengukur fraksi massa tiap unsur (wt.% atau ppm), sedangkan analisis kristalografi mengidentifikasi susunan periodik atom (tipe kisi, jarak antar bidang d_{hkl}, dan fraksi fasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan kebutuhan uji: tanyakan 'unsur apa dan berapa kadarnya?' (pilih OES/XRF/LECO) atau 'fasa kristal apa, berapa tegangannya, dan bagaimana teksturnya?' (pilih XRD).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja perkakas yang memiliki 0,80 wt.% C dan 1,5 wt.% Cr dapat berbentuk ferit + perlit lunak (190 HV) atau martensit + 15% austenit sisa keras (700 HV); OES melaporkan komposisi sama, namun XRD langsung membedakan kedua kondisi fasa tersebut. Latihan: tentukan metode uji tepat untuk memverifikasi apakah komponen gagal karena salah paduan atau salah perlakuan panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengamatan struktur mikro menggunakan etsa optik (Buku 50) atau pencitraan SEM/EDS (Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual seluruh 18 bab sebelum membahas rincian kapabilitas tiap alat pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil OES atau XRF yang sudah sesuai komposisi untuk menyimpulkan bahwa perlakuan panas baja pasti benar.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>B. Posisi OES Spark, XRF Handheld, LECO, dan XRD di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Pembagian fungsi keempat teknik utama berdasarkan kecepatan, portabilitas, dan destruktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan OES spark, XRF handheld, pembakaran LECO, dan XRD menurut jenis sampel, rentang unsur/fasa, serta tingkat kerusakan spesimen.</p>
  <h4>Poin bahasan</h4><p>OES spark (semi-destruktif, cepat, unggul untuk baja padat termasuk C/P/S); XRF handheld (non-destruktif, portabel untuk PMI lapangan, buta terhadap C/N/B); pembakaran LECO (destruktif, rujukan tertinggi untuk C, S, N, O); XRD (non-destruktif pada permukaan datar, khusus fasa/tegangan/tekstur).</p>
  <h4>Definisi &amp; notasi</h4><p>Semi-destruktif berarti meninggalkan bekas luka bakar percikan berdiameter sekitar 4–8 mm di permukaan yang dapat dihilangkan dengan penggerindaan tipis; destruktif berarti sampel harus dipotong atau dihancurkan menjadi serutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi menggunakan empat sumbu: [Unsur ringan C/S/N/O?] × [Harus di lapangan?] × [Boleh merusak sedikit?] × [Perlu informasi kristalografi?].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa bertekanan aktif di kilang tidak boleh dipotong sehingga penyaringan awal menggunakan XRF handheld (non-destruktif), bukan LECO (destruktif). Latihan: susun urutan pengujian untuk mengaudit baut baru yang datang di gudang penerimaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji mekanik tarik, impak, atau kekerasan (milik Buku 53 dan Buku 54).</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 1.A menuju perbandingan batas deteksi pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengirim sampel serpihan baja tipis ke OES spark yang sebenarnya membutuhkan bidang datar pejal berdiameter minimal 10–13 mm.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018); API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>C. Batas Deteksi, Presisi, dan Akurasi Lintas Metode</h3></summary>
  <p><strong>Catatan:</strong> Mengapa angka 0,000% pada layar alat tidak berarti suatu unsur benar-benar nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan batas deteksi (LOD), batas kuantifikasi (LOQ), dan tingkat akurasi antara OES, XRF handheld, dan pembakaran LECO.</p>
  <h4>Poin bahasan</h4><p>Perbedaan LOD (deteksi kualitatif) dan LOQ (pelaporan angka andal); mengapa XRF handheld memiliki galat relatif lebih besar dibanding OES laboratorium; sensitivitas tinggi pembakaran IR LECO untuk C dan S dalam rentang 0,001–0,01 wt.%.</p>
  <h4>Definisi &amp; notasi</h4><p>LOD = 3 s_b dan LOQ = 10 s_b, dengan s_b simpangan baku dari serangkaian pengukuran blanko atau standar sangat rendah; nilai di bawah LOQ dilaporkan sebagai '&lt; LOQ'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika simpangan baku blanko s_b = 0,0008 wt.%, maka LOD = 3 × 0,0008 = 0,0024 wt.% dan LOQ = 10 × 0,0008 = 0,0080 wt.%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja tahan karat 316L (batas maksimum karbon 0,030 wt.%), ketidakpastian OES spark dapat cukup lebar mendekati ambang batas sehingga verifikasi akhir wajib memakai LECO (ASTM E1019-18). Latihan: hitung nilai LOD dan LOQ bila s_b pengukuran sulfur terukur sebesar 0,0003 wt.%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan statistik uji hipotesis laboratorium secara mendalam (rujuk Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar evaluasi ketidakpastian pada Bab 4.D dan kualifikasi kuantifikasi pada Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka konsentrasi di bawah LOQ sebagai nol mutlak tanpa mencantumkan batas kuantifikasi instrumen.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>D. Alur Kerja PMI Lapangan Menuju Verifikasi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana inspeksi cepat di lapangan terhubung dengan pengujian konfirmatori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang protokol eskalasi dua tahap dari skrining PMI lapangan menggunakan XRF menuju konfirmasi OES/LECO di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan perpustakaan grade XRF terhadap baja karbon-mangan atau pasangan 304 vs 304L; pemicu wajib pengiriman sampel ke laboratorium (hasil ambigu, kandungan C kritis, atau komponen keselamatan tinggi); ketertelusuran identitas sampel sejak lapangan hingga laporan.</p>
  <h4>Definisi &amp; notasi</h4><p>PMI (Positive Material Identification) adalah program pengendalian mutu untuk memastikan komponen terpasang sesuai spesifikasi paduan yang dipersyaratkan (API RP 578, 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eskalasi: PMI XRF lapangan → cocok &amp; unsur non-ringan? (Terima) → ambigu atau perlu C/S/N/O akurat? (Ambil kupon/serutan untuk OES spark atau LECO laboratorium).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pipa 316 dan 316L tercampur di lapangan, XRF handheld membaca Cr/Ni/Mo identik sehingga tidak bisa membedakan keduanya; protokol eskalasi mewajibkan pengambilan sampel serutan seberat 1–2 g untuk uji LECO. Latihan: identifikasi satu skenario di mana XRF saja sudah cukup untuk penerimaan material.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi dokumen Mill Test Certificate (MTC) dan standar grade baja seperti ASTM A36 atau A106 (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 tentang praktik PMI lapangan dan Bab 9 tentang urgensi uji LECO.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil pembacaan XRF handheld sebagai pengganti sertifikat komposisi kimia penuh untuk komponen bejana tekan berisiko tinggi.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan Listrik, Gas Bertekanan, dan Radiasi Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Gambaran umum bahaya fisik utama pada empat instrumen analitik buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahaya utama dan alat pelindung diri wajib saat mengoperasikan OES spark, XRF handheld, LECO, dan difraktometer XRD.</p>
  <h4>Poin bahasan</h4><p>Risiko sengatan listrik tegangan tinggi dan UV percikan pada OES; bahaya sesak napas (asfiksia) akibat kebocoran argon/helium di ruang tertutup dan kebakaran pada aliran oksigen murni LECO; paparan radiasi pengion sinar-X pada XRF dan XRD.</p>
  <h4>Definisi &amp; notasi</h4><p>ALARA (As Low As Reasonably Achievable) adalah prinsip proteksi radiasi yang mengendalikan dosis melalui minimalisasi waktu, maksimalisasi jarak, dan pemasangan perisai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum kuadrat terbalik radiasi: I_2 / I_1 = (r_1 / r_2)²; menggandakan jarak operator dari sumber sinar-X menurunkan laju dosis menjadi 1/4 kali semula.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila operator berpindah dari jarak 0,5 m ke 1,5 m dari berkas hamburan XRF, laju dosis turun dengan faktor (0,5 / 1,5)² = 1/9 (≈ 11% dosis awal). Latihan: sebutkan satu bahaya gas utama pada OES dan satu pada LECO.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan radiasi terinci khusus XRF portabel diperdalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keselamatan operasional sebelum masuk ke Bab 2–16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ventilasi ruang saat menggunakan gas argon murni atau menguji sampel menggunakan XRF tanpa mengarahkan jauh dari tangan operator.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>F. Peta Buku 55 dan Batas Cakupan terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Demarkasi tegas topik yang masuk dan yang diserahkan ke Buku 11, 48, 50, 51, dan 56–59.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan cakupan 18 bab Buku 55 serta memastikan tidak terjadi tumpang tindih dengan mikroskopi EDS maupun standar spesifikasi grade baja.</p>
  <h4>Poin bahasan</h4><p>Buku 55 mencakup OES spark baja, XRF handheld PMI, LECO C/S (dan pengantar N/O), serta XRD (fasa, tegangan sisa, tekstur pengantar); EDS dan mikroskopi elektron tetap milik Buku 51; standar grade baja dan mill certificate tetap milik Buku 11; metode sistematis kegagalan berada di Buku 56.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis bulk (volume makro) pada OES/XRF/LECO berbeda skala dari analisis mikro-area pada EDS (Buku 51) yang hanya membaca volume beberapa mikrometer kubik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa batas cakupan: setiap bab diverifikasi bebas dari instruksi operasi SEM-EDS (Buku 51), pembuatan MTC (Buku 11), dan prosedur penggerindaan etsa metalografi (Buku 50).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika suatu inklusi sulfida mikro perlu diketahui komposisi kimianya secara individual, Buku 55 mengarahkan pembaca ke Buku 51 (EDS) sambil tetap membatasi diri pada kadar sulfur total lewat LECO. Latihan: sebutkan dua topik di Buku 11 dan dua topik di Buku 51 yang tidak boleh diulang di sini.</p>
  <h4>Batas Cakupan</h4><p>Menetapkan kontrak ruang lingkup seluruh 18 bab Buku 55.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan pembaca ke fisika emisi optik OES pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tata cara pembacaan tabel syarat kimia MTC baja komersial yang merupakan domain Buku 11.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018); API RP 578 (2023).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fisika Emisi Optik dan Instrumen OES Spark</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme fisik eksitasi plasma argon pada permukaan logam dan arsitektur optik spektrometer emisi optik modern.</p>

  <details>
  <summary><h3>A. Eksitasi Plasma Argon dan Emisi Garis Karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana loncatan listrik berenergi tinggi mengubah atom logam padat menjadi cahaya spektral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proses ablasi permukaan, atomisasi, eksitasi elektron, dan emisi foton karakteristik pada plasma percikan argon.</p>
  <h4>Poin bahasan</h4><p>Pelepasan muatan listrik antara elektrode tungsten dan sampel konduktif; transisi elektron dari tingkat energi tinggi E_2 ke rendah E_1; keunikan panjang gelombang tiap unsur (seperti C di 193,1 nm atau Cr di 267,7 nm); kebutuhan ruang vakum atau gas argon murni untuk garis ultraviolet jauh (VUV).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi foton ΔE = E_2 - E_1 = h c / λ, dengan h konstanta Planck (6,626 × 10^-34 J·s), c kecepatan cahaya (3,00 × 10^8 m/s), dan λ panjang gelombang emisi (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat energi foton (eV) terhadap panjang gelombang (nm): E (eV) ≈ 1.240 / λ (nm). Radiasi VUV kurang dari 200 nm diserap oksigen udara sehingga wajib melalui optik vakum atau purge argon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis emisi karbon penting di sekitar λ = 193,1 nm memiliki energi foton E ≈ 1.240 / 193,1 ≈ 6,42 eV dan akan teredam kuat oleh oksigen bila ruang optik bocor. Latihan: hitung energi foton garis emisi kromium pada λ = 267,7 nm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kuantum mekanika gelombang spektrum multi-elektron secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kerja komponen optik pada Subbab 2.B dan atmosfer argon pada Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan garis C, P, dan S dapat berlangsung normal apabila segel ruang optik vakum kemasukan udara.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>B. Komponen Utama: Spark Stand, Polikromator, dan Detektor</h3></summary>
  <p><strong>Catatan:</strong> Alur optik dari tempat percikan sampel hingga sinyal digital komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi tiap subsistem spektrometer OES spark: sumber percikan, spark stand, kisi difraksi (grating), dan detektor PMT/CCD.</p>
  <h4>Poin bahasan</h4><p>Peran elektrode tungsten berujung runcing dan pembersihannya; susunan Rowland circle pada polikromator optik; keunggulan detektor CCD/CMOS modern (membaca rentang spektrum penuh untuk fleksibilitas unsur) dibanding PMT (sensitivitas sangat tinggi untuk saluran tetap).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi spektral R = λ / Δλ menentukan kemampuan instrumen memisahkan dua garis emisi yang letaknya sangat berdekatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kisi difraksi: m λ = d_g (sin α + sin β), dengan d_g jarak antar alur kisi dan m orde difraksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memisahkan garis analitik P pada 178,29 nm dari interferensi garis tetangga yang berjarak Δλ = 0,02 nm, instrumen memerlukan resolusi minimum R = 178,29 / 0,02 ≈ 8.915. Latihan: bandingkan satu keunggulan utama sistem detektor PMT terhadap CCD pada analisis baja karbon ultra-rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perakitan atau modifikasi perangkat keras elektronik sumber daya spektrometer.</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika plasma (Subbab 2.A) ke kontrol atmosfer (Subbab 2.C).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kerak kondensasi logam menumpuk pada jendela lensa kuarsa (optics window) sehingga intensitas semua saluran menurun drastis.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>C. Atmosfer Argon Murni dan Deteksi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Kualitas argon sebagai syarat mutlak stabilitas percikan dan presisi karbon/nitrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persyaratan kemurnian gas argon, mendiagnosis gejala kebocoran udara pada spark stand, dan memahami mekanisme luka bakar (burn spot).</p>
  <h4>Poin bahasan</h4><p>Kebutuhan argon berkemurnian tinggi (≥ 99,998%–99,999%, UHP) bebas H2O dan O2; ciri visual burn spot normal (lingkaran abu-abu metalik mengilap dengan halo terang) vs luka bakar bocor udara (noda putih oksida atau tepi gelap tidak merata); laju aliran purge vs aliran analisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Burn spot putih (white burn) menandakan oksidasi agresif akibat sampel tidak menutup rapat lubang spark stand atau adanya kebocoran saluran argon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kebocoran cepat: amati lonjakan intensitas garis internal referensi Fe dan nilai konsentrasi O/N semu pada dua kali tembakan berturut-turut; apabila simpangan relatif RSD melampaui 5%, hentikan analisis dan periksa segel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang keropos mikro pada sampel baja cor tipis menyebabkan udara masuk melalui celah permukaan sehingga membentuk white burn dan menaikkan pembacaan karbon/silikon semu. Latihan: sebutkan tiga penyebab umum munculnya white burn pada OES spark.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem pemipaan sentral gas industri bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kualitas sebelum menjalankan prosedur standar ASTM E415 pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai hasil tembakan white burn untuk mempercepat pelaporan produksi tanpa mengganti posisi atau menggerinda ulang sampel.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>D. Garis Analitik versus Garis Standar Internal (Fe)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana spektrometer menormalkan fluktuasi energi percikan menggunakan unsur matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio intensitas garis analitik terhadap garis standar internal Fe dan menjelaskan alasan penggunaannya dalam kalibrasi OES.</p>
  <h4>Poin bahasan</h4><p>Ketidakstabilan energi tiap denyut percikan listrik; pemilihan garis referensi matriks (Fe pada baja, Al pada paduan aluminium); kompensasi fluktuasi sinyal global dengan pembagian I_analitik / I_Fe; koreksi perubahan kadar matriks Fe bila paduan kaya unsur pemadu (misalnya baja tahan karat).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensitas ter-normalisasi R_I = I_X / I_IS digunakan sebagai sumbu-Y kurva kalibrasi alih-alih intensitas absolut I_X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada koreksi basis besi dalam baja paduan tinggi: c_X = (c_X / c_Fe) × c_Fe, dengan Σ c_i = 100 wt.% sehingga kenaikan kadar Cr/Ni otomatis diperhitungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika energi percikan menurun 10% sehingga I_Cr turun dari 5.000 menjadi 4.500 dan I_Fe turun dari 20.000 menjadi 18.000, rasio I_Cr / I_Fe tetap konstan persis 0,250. Latihan: jelaskan mengapa garis standar internal Fe untuk baja karbon perlu dikalibrasi ulang saat menganalisis baja tahan karat dengan 70% Fe.</p>
  <h4>Batas Cakupan</h4><p>Metode regresi kalibrasi multivariat diperdalam pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menyambung mekanisme emisi Subbab 2.A menuju kurva kalibrasi Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio intensitas absolut yang tidak dinormalkan ketika membandingkan data lintas hari atau lintas tabung argon.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Fisik OES Spark: Konduktivitas dan Sampel Padat</h3></summary>
  <p><strong>Catatan:</strong> Jenis sampel apa yang tidak dapat diuji langsung menggunakan OES spark.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan material yang memenuhi syarat OES spark dari material yang memerlukan peleburan ulang atau metode kimia alternatif.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak sampel bersifat konduktif listrik dan homogen secara makro; ketidakmampuan menganalisis langsung serbuk lepas, serutan tipis, kabel kecil, sampel larutan cair, atau keramik/polimer isolator; risiko segregasi permukaan akibat pelapisan atau dekarburisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman penetrasi tiap percikan OES spark hanya berkisar beberapa puluh mikrometer di bawah permukaan logam, sehingga lapisan oksida atau dekarburisasi tipis langsung mendistorsi hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kelayakan sampel: periksa [konduktif?] → [pejal &amp; datar?] → [menutup lubang spark stand?] → [bebas pelapis/dekarburisasi?]. Jika satu jawaban 'tidak', alihkan ke pemrosesan khusus atau LECO/XRF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja galvanis yang tidak digerinda hingga menembus lapisan seng (Zn) akan menghasilkan pembacaan Zn sangat tinggi dan kegagalan pencocokan matriks Fe. Latihan: jelaskan mengapa sampel air limbah atau larutan asam tidak bisa ditembak pada spark stand OES logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik spektrometri ICP-OES untuk sampel larutan cair secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menjadi acuan evaluasi pembatasan metode pada Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menembak sampel baut berlapis pelat kromium atau seng secara langsung tanpa mengupas lapisan permukaan terlebih dahulu.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Prosedur Pengujian OES Spark untuk Baja (ASTM E415 &amp; E1086)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan praktik pengujian standar industri untuk baja karbon, paduan rendah, dan baja tahan karat austenitik agar hasil presisi dan tertelusur.</p>

  <details>
  <summary><h3>A. Persiapan Permukaan: Penggerindaan, Milling, dan Bebas Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Kualitas permukaan sampel menyumbang porsi besar ketidakpastian OES spark.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jenis media abrasif dan metode permesinan permukaan yang tepat sebelum penembakan OES spark pada baja.</p>
  <h4>Poin bahasan</h4><p>Penggunaan amplas/batu gerinda alumina (Al2O3) vs zirkonia (ZrO2) vs silikon karbida (SiC); bahaya kontaminasi silang Si dan C bila amplas SiC digunakan pada baja karbon rendah; pencegahan panas berlebih yang memicu oksidasi biru; kerataan permukaan untuk menyegel argon.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan siap tembak harus datar sempurna, kering, bebas oli/lemak, bebas goresan dalam, dan bebas bekas panas (temper color).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur persiapan: gerinda kasar (grit 40–60) untuk menghilangkan kerak/dekarburisasi minimal 0,5–1,0 mm → gerinda akhir rata (grit 60–80) dengan pendinginan memadai → bersihkan debu logam tanpa menyentuh dengan tangan telanjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemakaian amplas SiC pada baja tahan karat ultra-rendah karbon dapat menyematkan butiran mikro SiC sehingga menaikkan pembacaan semu silikon dan karbon sebesar puluhan hingga ratusan ppm. Latihan: pilih jenis kertas abrasif yang paling aman untuk menganalisis kadar Al dan C pada baja struktural.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengamplasan dan pemolesan cermin untuk metalografi optik (milik Buku 50).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan permukaan sesuai kebutuhan segel argon Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan permukaan bekas gerinda dengan tisu berminyak atau menyentuhnya langsung dengan jari sehingga lemak kulit menaikkan pembacaan karbon.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>B. Dimensi Spesimen Minimum dan Penutupan Lubang Spark Stand</h3></summary>
  <p><strong>Catatan:</strong> Geometri sampel menentukan keselamatan termal dan keutuhan segel gas argon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi syarat diameter dan ketebalan minimum spesimen menurut ASTM E415 dan ASTM E1086 serta penggunaan adaptor sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Ketentuan praktis ketebalan spesimen 10–38 mm pada ASTM E415-21 untuk mencegah panas berlebih saat percikan; syarat bidang datar minimal 13 mm (0,5 in.) pada ASTM E1086-22; fungsi penjepit/adaptor kawat atau sampel kecil bila spesimen tipis; pencegahan kebocoran samping.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan bore (hole overlap) mensyaratkan permukaan sampel menutupi penuh celah bukaan spark stand (biasanya berdiameter 10–12 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan dimensi: ukur tebal sampel h dan diameter bidang datar d; untuk spesimen tipis di bawah ~2 mm, pastikan gunakan copper backing/pemberat pendingin untuk meredam panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menembak pelat baja tahan karat setebal 0,8 mm tanpa penyerap panas logam di atasnya akan membuat sampel membara kemerahan, merusak presisi dan menggeser rasio emisi Mn/Cr. Latihan: jelaskan risiko ganda apabila sampel terlalu kecil sehingga hanya menutup 85% lubang spark stand.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain adaptor custom untuk sampel industri non-standar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti syarat atmosfer argon Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk potongan sampel kecil berdampingan di atas lubang spark stand agar tampak penuh, yang justru memicu percikan di celah sambungan.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>C. Tahap Pre-Burn, Integrasi, dan Replikasi Tembakan</h3></summary>
  <p><strong>Catatan:</strong> Siklus waktu elektronik di balik satu pembacaan tunggal OES spark.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi fase flush argon, pra-percikan (pre-burn), waktu integrasi sinyal, serta aturan minimal jumlah replikasi tembakan.</p>
  <h4>Poin bahasan</h4><p>Flush argon awal (2–5 detik) untuk membuang sisa udara; pre-burn berenergi tinggi (10–25 detik) untuk melebur mikro-permukaan menjadi kolam beku homogen dan mengikis lapisan tipis oksida; integrasi sinyal stabil (5–15 detik); kewajiban minimal 2–3 tembakan pada titik berbeda untuk menghitung rata-rata dan memeriksa homogenitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pre-burn mengubah struktur mikro kasar sementara (perlit, martensit, atau inklusi halus) di bawah titik percikan menjadi zona cair lokal homogen agar mengurangi efek metalurgi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai pelaporan adalah rata-rata aritmetik x̄ = (x_1 + x_2 + ... + x_k) / k dari minimal k = 2–3 tembakan sah yang bebas white burn dan memenuhi rentang pengulangan (repeatability).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tiga tembakan karbon menghasilkan 0,21%, 0,22%, dan 0,34%, tembakan ketiga dicurigai mengenai segregasi atau inklusi sehingga wajib dilakukan tembakan ke-4 pada posisi baru setelah memeriksa permukaan. Latihan: jelaskan mengapa memangkas waktu pre-burn menjadi 2 detik dapat memperbesar simpangan baku hasil.</p>
  <h4>Batas Cakupan</h4><p>Parameter detik spesifik tiap pabrikan spektrometer harus mengacu ke manual instrumen.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan stabilitas kurva kalibrasi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan satu kali tembakan per sampel dan langsung melaporkan angkanya tanpa memverifikasi pengulangan.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>D. Analisis Baja Karbon dan Paduan Rendah (ASTM E415-21)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan unsur dan rentang kerja resmi untuk pengujian kontrol produksi baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ASTM E415-21 untuk menilai apakah suatu komposisi baja karbon atau paduan rendah berada di dalam rentang kuantitatif metode.</p>
  <h4>Poin bahasan</h4><p>Penentuan simultan hingga 21 unsur pemadu dan residu (Al, B, C, Cr, Cu, Mn, Mo, Nb, Ni, P, S, Si, Ti, V, dll.); contoh rentang kuantitatif praktis (misalnya C: 0,02–1,1%, Mn: 0,03–2,0%, Cr: 0,007–8,14%, Ni: 0,006–5,0%, S: 0,001–0,055% pada E415); kesesuaian kondisi metalurgi sampel cor/rol/tempa dengan bahan referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kuantitatif adalah interval konsentrasi di mana metode terbukti menghasilkan presisi yang teruji antar-laboratorium sesuai ASTM E1601.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek kepatuhan ruang lingkup: cocokkan kadar terukur setiap unsur terhadap tabel rentang berlaku ASTM E415-21; jika kadar unsur utama (misalnya Cr = 12%) melampaui batas ~8,2%, metode E415 tidak lagi berlaku dan harus beralih ke E1086 atau metode lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja paduan 4140 (C ~0,40%, Cr ~1,0%, Mn ~0,85%, Mo ~0,20%) seluruhnya berada tepat di tengah rentang kuantitatif ASTM E415-21 sehingga sangat ideal diuji dengan standar ini. Latihan: periksa apakah baja tahan karat 304 (18% Cr, 8% Ni) boleh dilaporkan memakai lingkup ASTM E415-21.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpretasi grade baja struktural atau batas sifat mekaniknya (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menyandingi prosedur baja tahan karat austenitik pada Subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan program baja karbon E415 untuk membaca baja tahan karat 18Cr-8Ni atau besi cor kelabu 3,5% C.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>E. Analisis Baja Tahan Karat Austenitik (ASTM E1086-22)</h3></summary>
  <p><strong>Catatan:</strong> Adaptasi khusus untuk matriks tinggi kromium dan nikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan persyaratan teknis ASTM E1086-22 dari ASTM E415-21 saat menguji baja tahan karat austenitik.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kadar Cr (17–21%) dan Ni (8–14%) tinggi terhadap perubahan intensitas matriks Fe; pentingnya bahan referensi CRM yang komposisinya sangat mirip dengan sampel uji; kewajiban type standardization untuk mengompensasi efek interferensi dan drift instrumen; penanganan sampel berukuran minimal 13 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E1086-22 mencakup metode baku analisis baja tahan karat austenitik menggunakan spektrometri emisi atom percikan vakum untuk kontrol manufaktur dan inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kesesuaian grade: gunakan CRM tipe 304 untuk mengoreksi pembacaan sampel 304, dan CRM tipe 316 untuk sampel 316 guna meminimalkan galat matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran kadar Mo sebesar 0,2% pada baja 316 akibat drift optik dapat segera terdeteksi dan dikoreksi bila operator menjalankan satu CRM 316 tersertifikasi sebelum seri pengujian produksi. Latihan: jelaskan dua alasan mengapa ASTM memisahkan E1086 dari E415.</p>
  <h4>Batas Cakupan</h4><p>Untuk penentuan akurat karbon ultra-rendah (≤ 0,030% pada 316L/304L), tetap sarankan verifikasi dengan LECO ASTM E1019-18 (Bab 9.B).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka metode kalibrasi mendalam pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kadar nitrogen (N) atau karbon ultra-rendah dari OES standar tanpa verifikasi bahwa lini vakum instrumen terkalibrasi khusus untuk rentang tersebut.</p>
  <p><strong>Sumber:</strong> ASTM E1086-22 (2022); ASTM E1019-18 (2018).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kalibrasi, Type Standardization, dan Pengendalian Mutu OES</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara membangun dan memelihara keandalan angka keluaran OES melalui kalibrasi CRM, koreksi interferensi, kompensasi drift, dan diagram kendali.</p>

  <details>
  <summary><h3>A. Kurva Kalibrasi CRM dan Efek Matriks</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio intensitas spektral terhadap konsentrasi tersertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembangunan kurva kalibrasi menggunakan Certified Reference Materials (CRM) serta mengenali fenomena self-absorption dan efek matriks.</p>
  <h4>Poin bahasan</h4><p>Pemilihan minimal 5–8 titik CRM yang mencakup rentang konsentrasi penuh; kelengkungan kurva pada kadar tinggi akibat penyerapan diri (self-absorption) dalam plasma; pengaruh struktur mikro cor vs tempa (efek metalurgi/matriks) terhadap kemiringan kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>CRM (Certified Reference Material) adalah standar logam homogen dengan konsentrasi tersertifikasi dan nilai ketidakpastian tertelusur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model regresi polinomial kalibrasi: R_I = a_0 + a_1 c_X + a_2 c_X² (untuk mengakomodasi kelengkungan self-absorption pada konsentrasi tinggi), di mana c_X dihitung balik dari R_I terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila seluruh CRM untuk kurva Cr berada di rentang 0,05%–2,5%, memperpanjang kurva tersebut untuk membaca sampel Cr 5,0% secara ekstrapolasi akan menimbulkan bias akibat lengkungan self-absorption. Latihan: sebutkan dua risiko bila kurva kalibrasi hanya memakai dua titik standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik regresi non-linear lanjutan tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung rasio intensitas (Bab 2.D) menuju koreksi interferensi pada Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi hasil konsentrasi jauh di atas nilai CRM tertinggi atau di bawah CRM terendah.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>B. Koreksi Interferensi Spektral Antar Unsur</h3></summary>
  <p><strong>Catatan:</strong> Menangani tumpang tindih panjang gelombang antara garis analitik dan unsur pengganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi interferensi aditif linier sederhana saat unsur pengganggu memengaruhi saluran unsur target.</p>
  <h4>Poin bahasan</h4><p>Perbedaan interferensi aditif (tumpang tindih garis emisi) vs multiplikatif (perubahan temperatur plasma); contoh interferensi klasik pada baja seperti pengaruh Mo atau Cu terhadap garis P atau S, serta Mn/V terhadap garis tertentu; penggunaan koefisien koreksi dari perangkat lunak kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor interferensi k_{X,Z} menyatakan seberapa besar tambahan konsentrasi semu unsur X per 1 wt.% keberadaan unsur pengganggu Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_{X,koreksi} = c_{X,ukur} - k_{X,Z} × c_Z. Nilai k_{X,Z} ditentukan secara empiris dengan mengukur satu standar biner kaya Z yang bebas X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu saluran analitik melaporkan C_ukur = 0,048 wt.% pada sampel yang mengandung 1,5 wt.% Cr, dan faktor interferensi diketahui k_{C,Cr} = 0,006 wt.% C per 1% Cr, maka C_koreksi = 0,048 - (0,006 × 1,5) = 0,039 wt.%. Latihan: hitung galat relatif bila koreksi interferensi ini diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Faktor interferensi spesifik bergantung pada resolusi kisi difraksi tiap model instrumen.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan type standardization pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mematikan faktor koreksi interferensi di perangkat lunak demi mempercepat uji pada baja paduan tinggi.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>C. Drift Instrumen dan Prosedur Type Standardization</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi harian tanpa membangun ulang kurva kalibrasi penuh setiap pagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur drift correction (recalibration) dan type standardization untuk mengompensasi pergeseran sensitivitas instrumen.</p>
  <h4>Poin bahasan</h4><p>Penyebab drift (perubahan temperatur ruang, penuaan elektrode tungsten, pengotoran jendela optik); recalibration dua titik (high-low setting-up samples) setiap shift; type standardization memakai satu standar yang sangat mirip grade sampel (disebutkan eksplisit pada ASTM E1086-22).</p>
  <h4>Definisi &amp; notasi</h4><p>Type standardization adalah koreksi lokal aditif/multiplikatif tepat di sekitar komposisi grade target menggunakan satu CRM sejenis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor koreksi multiplikatif f_TS = c_CRM / c_ukur,CRM, sehingga hasil koreksi sampel adalah c_koreksi = c_ukur,sampel × f_TS (biasanya diterima bila 0,90 ≤ f_TS ≤ 1,10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika CRM 316 bersertifikat 17,00% Cr terbaca 16,60% Cr, maka f_TS = 17,00 / 16,60 = 1,024; sampel uji 316 yang terbaca 16,80% Cr dikoreksi menjadi 16,80 × 1,024 = 17,20% Cr. Latihan: tindakan apa yang harus dilakukan bila faktor koreksi tiba-tiba melonjak menjadi 1,25?</p>
  <h4>Batas Cakupan</h4><p>Type standardization tidak boleh dipakai untuk menutupi kerusakan perangkat keras seperti optik sangat kotor atau kebocoran vakum.</p>
  <h4>Keterkaitan</h4><p>Menyambung ASTM E1086-22 (Bab 3.E) dan memicu diagram kendali pada Subbab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor type standardization dari baja karbon untuk mengoreksi pembacaan baja tahan karat.</p>
  <p><strong>Sumber:</strong> ASTM E1086-22 (2022); ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Ketidakpastian dan Anggaran Galat OES</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengulangan tembakan dari ketidakpastian pengukuran total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun komponen utama anggaran ketidakpastian OES spark dan menghitung simpangan baku relatif (%RSD).</p>
  <h4>Poin bahasan</h4><p>Empat sumber utama ketidakpastian: ketidakpastian CRM kalibrasi, keterulangan tembakan (repeatability s_r), homogenitas sampel, dan drift jangka pendek; pelaporan nilai tengah beserta rentang ± U (ketidakpastian diperluas, k = 2 untuk selang kepercayaan ~95%).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku relatif %RSD = (s / x̄) × 100%, mengukur presisi relatif serangkaian tembakan pada sampel yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidakpastian gabungan u_c = sqrt(u_CRM² + u_rep² + u_hom²), dan ketidakpastian diperluas U = k × u_c (k = 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila u_CRM = 0,004%, u_rep = 0,003%, dan u_hom = 0,002% untuk kadar karbon 0,40%, maka u_c = sqrt(0,004² + 0,003² + 0,002²) ≈ 0,0054% dan U = 2 × 0,0054% ≈ ±0,011%. Latihan: hitung %RSD bila tiga tembakan Mn memberi 1,20%, 1,22%, dan 1,18%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang seluruh kerangka ISO/IEC 17025 manajemen ketidakpastian laboratorium (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menjembatani LOD/LOQ (Bab 1.C) menuju aturan penerimaan diagram kendali (Subbab 4.E).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka desimal keempat (misalnya 0,4023% C) pada hasil OES padahal ketidakpastian U mencapai ±0,01%.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>E. Diagram Kendali Harian dan Audit Hasil Menyimpang</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi penyimpangan sistem sebelum hasil salah sampai ke klien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan tindakan berdasarkan diagram kendali mutu (check sample chart) saat memverifikasi spektrometer OES.</p>
  <h4>Poin bahasan</h4><p>Pengujian check standard independen (berbeda dari standar kalibrasi) di awal dan akhir shift; batas peringatan (±2s) dan batas tindakan (±3s); tindakan korektif (bersihkan spark stand, ganti elektrode, recalibrate, uji ulang seluruh sampel sejak cek valid terakhir).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kendali atas/bawah UCL/LCL = μ ± 3s, di mana s adalah simpangan baku jangka panjang check sample.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: hasil berada dalam ±2s (lanjutkan uji); 2s–3s (waspada &amp; cek ulang); di luar ±3s (hentikan pengujian, periksa fisik instrumen, recalibrate, dan ulangi pengujian).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: check standard Mn memiliki nilai target 1,00% dengan s = 0,010%. Bila suatu pagi terbaca 1,035% (melampaui +3s = 1,030%), semua hasil sampel pasca-verifikasi sebelumnya harus ditahan hingga perbaikan selesai. Latihan: sebutkan dua pemeriksaan fisik pertama saat check standard keluar batas ±3s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendali mutu teknis OES; tata kelola audit akreditasi dibahas di Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menutup blok OES (Bab 2–4) sebelum beralih ke XRF handheld pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka check standard hanya di buku log tanpa memplotnya secara visual untuk mendeteksi tren drift perlahan.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fisika Fluoresensi Sinar-X (XRF) dan Detektor Handheld</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dasar fisika emisi fluoresensi sinar-X karakteristik, hukum Moseley, serta perbedaan arsitektur EDXRF portabel dibandingkan WDXRF laboratorium.</p>

  <details>
  <summary><h3>A. Efek Fotolistrik dan Emisi Sinar-X Karakteristik K/L</h3></summary>
  <p><strong>Catatan:</strong> Interaksi foton primer berenergi tinggi yang melepaskan identitas unik tiap unsur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proses ionisasi elektron kulit dalam, transisi pengisian kekosongan, dan emisi garis fluoresensi Kα, Kβ, serta L.</p>
  <h4>Poin bahasan</h4><p>Foton sinar-X primer dari tabung menumbuk atom sampel dan melempar elektron kulit K/L (efek fotolistrik); elektron kulit lebih luar turun mengisi kekosongan sambil memancarkan foton fluoresensi berenergi khas; persaingan dengan efek Auger yang dominan pada unsur ringan (Z rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluorescence yield ω_K adalah probabilitas kekosongan kulit K menghasilkan foton sinar-X dibanding elektron Auger; nilai ω_K sangat rendah untuk unsur ringan seperti C, N, dan O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi foton fluoresensi E_Kα = E_K - E_L, selalu lebih rendah daripada energi ikat tepi serap K (E_K) sehingga foton primer harus memiliki energi lebih besar dari E_K untuk memicu eksitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengeksitasi garis Fe Kα (~6,40 keV), tabung sinar-X harus beroperasi pada tegangan akselerasi di atas energi tepi serap Fe (7,11 keV); alat handheld umumnya memakai 15–50 kV. Latihan: jelaskan mengapa garis L dipakai untuk identifikasi unsur berat seperti W atau Pb.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mikroanalisis berkas elektron EDS yang memiliki fisika eksitasi elektron berbeda (milik Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar hukum Moseley pada Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan tabung 10 kV sudah cukup untuk memicu garis Kα unsur berat seperti Mo (E_K ≈ 20,0 keV).</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>B. Hukum Moseley dan Identifikasi Unsur dari Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Hubungan kuadratik sederhana antara nomor atom Z dan energi garis Kα.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aproksimasi hukum Moseley untuk memverifikasi identitas unsur logam dari posisi puncak energi dalam spektrum XRF.</p>
  <h4>Poin bahasan</h4><p>Sejarah hukum Moseley sebagai dasar tabel periodik dan spektroskopi sinar-X; pemisahan puncak karakteristik unsur transisi 3d berurutan (Ti, V, Cr, Mn, Fe, Co, Ni, Cu); fenomena tumpang tindih garis Kβ unsur ringan dengan Kα unsur lebih berat (misalnya Cr Kβ vs Mn Kα).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Moseley menyatakan akar kuadrat frekuensi (atau energi) garis karakteristik berbanding lurus dengan (Z - σ), dengan σ konstanta perisai (≈ 1 untuk garis Kα).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi cepat energi garis Kα (eV): E_{Kα} ≈ 10,2 × (Z - 1)² eV. Prosedur identifikasi: baca puncak keV pada spektrum, balik rumus untuk menaksir Z, lalu cocokkan ke tabel referensi garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan aproksimasi Moseley, Cr (Z = 24) berada di sekitar 10,2 × 23² ≈ 5,40 keV, Fe (Z = 26) di 10,2 × 25² ≈ 6,38 keV, dan Ni (Z = 28) di 10,2 × 27² ≈ 7,44 keV — cocok dekat dengan data spektral standar. Latihan: perkirakan energi Kα untuk unsur Ti (Z = 22) dan Mn (Z = 25).</p>
  <h4>Batas Cakupan</h4><p>Rumus 10,2(Z-1)² adalah aproksimasi pengajaran; perangkat lunak XRF memakai tabel energi terukur presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika emisi (Subbab 5.A) ke arsitektur detektor pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tumpang tindih puncak Cr Kβ (~5,95 keV) dengan Mn Kα (~5,90 keV) saat menafsirkan spektrum baja tahan karat secara manual.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>C. Sumber Tabung Sinar-X Miniatur dan Detektor SDD</h3></summary>
  <p><strong>Catatan:</strong> Inovasi perangkat keras yang memungkinkan XRF laboratorium masuk ke genggaman tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran tabung sinar-X anoda Ag/Rh/Au, filter berkas primer, serta keunggulan detektor Silicon Drift Detector (SDD) dibanding Si-PIN.</p>
  <h4>Poin bahasan</h4><p>Pemilihan anoda (Ag atau Rh) agar puncak anoda tidak menimpa garis analitik baja; filter Al/Ti/Cu untuk mengurangi latar belakang bremsstrahlung; keunggulan SDD (resolusi energi ~125–140 eV pada Mn Kα, laju hitung tinggi, sensitivitas baik untuk Mg/Al/Si) dibanding Si-PIN lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi energi detektor diukur sebagai FWHM (Full Width at Half Maximum) dalam eV pada garis standar Mn Kα (5,90 keV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu mati (dead time) detektor meningkat saat laju cacah sangat tinggi; pengoperasian optimal menargetkan dead time wajar (misalnya 20%–50%) agar statistik hitung tetap efisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan detektor SDD modern beresolusi ~135 eV, puncak V Kα (4,95 keV) dan Ti Kβ (4,93 keV) masih tetap menuntut algoritma dekonvolusi otomatis untuk memisahkan kadar V kecil pada paduan Ti. Latihan: sebutkan dua keuntungan teknis SDD dibanding Si-PIN untuk PMI lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perakitan komponen tegangan tinggi detektor atau rangkaian elektronika penguat pulsa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks perbandingan EDXRF vs WDXRF pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh XRF handheld di pasaran mampu mendeteksi Mg, Al, dan Si dengan akurasi setara tanpa memeriksa jenis detektornya.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999); API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>D. EDXRF versus WDXRF: Perbandingan Resolusi dan Kegunaan</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara pemilahan energi elektronik dan pemilahan panjang gelombang kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan EDXRF (termasuk handheld) dan WDXRF laboratorium dalam hal resolusi spektral, kecepatan, sensitivitas unsur ringan, dan biaya.</p>
  <h4>Poin bahasan</h4><p>EDXRF mengukur semua energi foton sekaligus di detektor solid-state (cepat, kompak, portabel, biaya lebih rendah); WDXRF memakai kristal penganalisis untuk memisahkan panjang gelombang berdasarkan hukum Bragg (resolusi jauh lebih tajam, sensitivitas tinggi untuk unsur ringan seperti Na–S, ukuran meja besar dan mahal).</p>
  <h4>Definisi &amp; notasi</h4><p>EDXRF = Energy-Dispersive XRF; WDXRF = Wavelength-Dispersive XRF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio perbandingan resolusi pada 5,9 keV: WDXRF mampu mencapai FWHM sekitar 10–20 eV, sedangkan EDXRF berkisar 125–160 eV (sekitar 8–10 kali lebih lebar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menganalisis kadar P dan S trace (0,01%–0,03%) dalam semen, terak baja, atau pelumas, WDXRF vakum jauh lebih tajam dan bebas tumpang tindih dibanding EDXRF handheld lapangan. Latihan: pilih jenis XRF paling masuk akal untuk tim inspeksi kilang yang harus memeriksa 200 sambungan pipa per hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus buku tetap pada XRF handheld lapangan; WDXRF hanya dibahas sebagai konteks pembanding.</p>
  <h4>Keterkaitan</h4><p>Menyambung dasar SDD Subbab 5.C dan menjelaskan prinsip Bragg sebelum Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kinerja kuantifikasi P dan S dari XRF handheld langsung setara dengan WDXRF laboratorium.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>E. Atenuasi Udara dan Tantangan Unsur Ringan (Mg, Al, Si, P, S)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sinar-X berenergi rendah terserap habis sebelum mencapai jendela detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi transmisi foton sinar-X energi rendah melalui celah udara tipis menggunakan hukum Beer-Lambert.</p>
  <h4>Poin bahasan</h4><p>Penyerapan foton rendah energi (&lt; 3 keV) oleh molekul N2, O2, dan uap air di udara serta film pelindung jendela (Prolene/Kapton); kebutuhan menempelkan hidung alat rapat ke permukaan logam (zero air gap); alasan mengapa unsur di bawah Mg (seperti C, N, O, B, Li) tidak terbaca pada XRF handheld.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum atenuasi Beer-Lambert: I / I_0 = exp(-μ_m ρ x), dengan μ_m koefisien atenuasi massa (cm²/g), ρ densitas medium, dan x tebal jalur (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Meningkatnya jarak udara x sebesar hanya 1–2 mm dapat memangkas intensitas garis Al Kα (1,49 keV) dan Si Kα (1,74 keV) secara drastis karena nilai μ_m yang sangat besar pada energi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila μ_m ρ efektif udara untuk suatu sinar-X lunak adalah 1,5 cm^-1 dan terdapat celah udara x = 0,5 cm akibat alat miring, transmisi turun menjadi exp(-1,5 × 0,5) ≈ 47,2% (lebih dari separuh sinyal hilang!). Latihan: jelaskan dua tindakan praktis agar pembacaan Al dan Si pada XRF handheld tetap akurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tabel koefisien atenuasi massa seluruh unsur periodik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar kehati-hatian geometri lapangan pada Bab 6 dan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Membaca kadar Si atau Al pada baja dengan posisi moncong XRF mengambang beberapa milimeter dari permukaan pipa melengkung.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: XRF Handheld untuk Verifikasi Grade di Lapangan (PMI)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan praktis XRF handheld dalam program verifikasi material lapangan (API RP 578) beserta jebakan identifikasi grade baja.</p>

  <details>
  <summary><h3>A. Kerangka Program Verifikasi Material (API RP 578 Edisi ke-4)</h3></summary>
  <p><strong>Catatan:</strong> Pedoman industri energi dan petrokimia untuk mencegah pemasangan material salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ruang lingkup, tanggung jawab, dan prinsip pengambilan sampel program verifikasi material sesuai API RP 578 Edisi ke-4 (2023).</p>
  <h4>Poin bahasan</h4><p>Latar belakang insiden fatal akibat terpasangnya baja karbon di jalur pipa baja paduan Cr-Mo atau baja tahan karat; verifikasi komponen baru dan aset eksisting; cakupan baut, flange, katup, fitting, dan bahan las (consumables); dokumentasi ketertelusuran.</p>
  <h4>Definisi &amp; notasi</h4><p>MVP (Material Verification Program) adalah sistem terstruktur pemeriksaan kimia lapangan guna memastikan komponen logam paduan sesuai spesifikasi rancangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sampling lot: untuk komponen berisiko tinggi (seperti pipa H2/H2S suhu tinggi) dilakukan pemeriksaan 100% (bukan acak); untuk consumables las, uji dilakukan pada tiap lot elektrode/kawat las.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam sistem perpipaan refinery yang mengalirkan fluida panas, tertukarnya satu elbow baja karbon menggantikan P5 (5Cr-0,5Mo) dapat memicu penipisan korosi sulfidasi cepat dan kebocoran besar. Latihan: sebutkan tiga jenis komponen pipa selain batang pipa lurus yang wajib diverifikasi dalam API RP 578.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kode perancangan tebal dinding pipa ASME B31.3 (di luar cakupan analisis kimia).</p>
  <h4>Keterkaitan</h4><p>Menyambung alur PMI ke laboratorium (Bab 1.D) menuju persiapan permukaan lapangan (Subbab 6.B).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji badan pipa lurus sambil mengabaikan sambungan las, reducer, atau baut pengikat flange.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>B. Persiapan Permukaan Lapangan: Karat, Cat, dan Pelapis</h3></summary>
  <p><strong>Catatan:</strong> Kedalaman penetrasi dangkal XRF membuat lapisan tipis permukaan mendominasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan langkah pembersihan permukaan lapangan agar pembacaan XRF handheld mencerminkan logam induk, bukan kerak atau cat.</p>
  <h4>Poin bahasan</h4><p>Bahaya lapisan cat (mengandung TiO2 putih, Zn, atau Pb), kerak oksida besi, galvanis Zn, atau deplesi permukaan; penggerindaan lokal ringan memakai flap disc bersih hingga tampak logam mengilap; pembersihan debu; perlindungan dari oli dan kelembapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman informasi efektif (sampling depth) XRF untuk garis Fe/Cr/Ni dalam baja umumnya kurang dari 20–50 μm, jauh lebih tipis dari lapisan cat standar 100–250 μm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur persiapan: kupas cat/karat dengan sikat kawat stainless atau flap disc bersih hingga logam cerah → pastikan area datar ≥ diameter jendela ukur (~8–10 mm) → bersihkan serbuk → lakukan pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menembak pipa baja tahan karat 316 yang masih tertutup lapisan cat epoksi primer putih menghasilkan pembacaan Ti dan Zn palsu yang membuat perpustakaan alat menampilkan 'No Match'. Latihan: jelaskan risiko bila menggerinda permukaan baja tahan karat dengan sikat kawat baja karbon biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan cat atau pelapisan ulang anti-korosi pasca-uji.</p>
  <h4>Keterkaitan</h4><p>Menyambung prinsip atenuasi Bab 5.E dan persiapan mekanis Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menguji permukaan pipa berkarat atau bertulis spidol logam tanpa menggosok bersih hingga logam dasar terlihat.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>C. Waktu Uji dan Pengelompokan Perpustakaan Paduan</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara kecepatan inspeksi lapangan dan kepastian statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan durasi tembakan XRF yang memadai dan memahami cara algoritma perangkat mencocokkan komposisi terhadap perpustakaan grade.</p>
  <h4>Poin bahasan</h4><p>Galat hitung statistik Poisson yang menurun seiring akar kuadrat waktu ukur; waktu uji tipikal 3–5 detik (sortir kasar Cr/Ni) vs 15–30 detik (kuantifikasi unsur minor seperti Si/P/S/Nb/V); arti skor kecocokan (match number/sigma) dalam perpustakaan alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku cacah Poisson σ_N = √N, sehingga ketidakpastian relatif adalah 1/√N; menaikkan waktu ukur 4 kali melipatgandakan jumlah cacah dan memotong galat relatif setengahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika laju cacah suatu puncak minor adalah 25 cps, dalam t = 4 detik terkumpul N = 100 cacah (%RSD = 1/√100 = 10%); dalam t = 36 detik terkumpul N = 900 cacah (%RSD = 1/√900 = 3,3%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membedakan baja tahan karat 321 (mengandung Ti minor) dari 304 atau 347 (mengandung Nb minor), waktu uji 2 detik sering gagal menstabilkan hitungan unsur minor sehingga harus diperpanjang hingga 15–30 detik. Latihan: hitung berapa detik waktu ukur minimum untuk menurunkan %RSD cacah dari 10% menjadi 2,5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci spesifikasi batas grade ASTM/AISI (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menyambung mekanisme detektor SDD (Bab 5.C) menuju batasan unsur ringan (Subbab 6.D).</p>
  <h4>Kesalahan umum</h4><p>Memutus tembakan setelah 2 detik pertama pada mode sortir cepat lalu melaporkan angka Si atau Mo sebagai hasil akurat.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999); API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>D. Keterbatasan Kritis: Ketidakmampuan Mengukur C, N, dan B</h3></summary>
  <p><strong>Catatan:</strong> Titik buta paling berbahaya saat pengguna terlalu percaya pada layar XRF handheld.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pasangan grade baja yang tidak dapat dibedakan oleh XRF handheld karena perbedaan utamanya berada pada unsur ringan C, N, atau B.</p>
  <h4>Poin bahasan</h4><p>Energi foton Kα karbon (~0,28 keV), nitrogen (~0,40 keV), dan boron (~0,18 keV) diserap total oleh jendela alat dan udara; pasangan grade yang tampak identik di layar XRF: 304 vs 304L, 316 vs 316L, A105 vs baja karbon rendah lainnya, serta baja struktural beda karbon; solusi wajib menggunakan OES spark atau LECO.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah nomor atom praktis XRF handheld berjendela udara umumnya berada di Mg (Z = 12) atau Al (Z = 13); seluruh unsur Z ≤ 11 tidak terdeteksi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi wajib: jika spesifikasi desain mencantumkan huruf 'L' (low carbon ≤ 0,030%), kadar karbon spesifik, atau kadar N/B, maka XRF handheld secara mutlak dinyatakan tidak memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 304 (maks. 0,08% C) dan 304L (maks. 0,03% C) keduanya memiliki ~18% Cr dan ~8% Ni sehingga XRF handheld menampilkan spektrum identik; membedakannya wajib memakai OES spark atau LECO ASTM E1019-18. Latihan: sebutkan dua pasangan material lain yang tidak bisa dipisahkan oleh XRF.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci metode pembakaran karbon diuraikan di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika atenuasi Bab 5.E dan alur eskalasi Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui laporan PMI XRF handheld bertuliskan '316L PASS' hanya karena alat mencocokkan rasio Cr-Ni-Mo dengan label '316/316L'.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>E. Kasus Lapangan: Baja Karbon versus Baja Paduan Rendah Cr-Mo</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kelas baja tahan panas Cr-Mo (P11, P22, P5, P9) secara cepat dan andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan hasil Cr dan Mo dari XRF handheld untuk memverifikasi komponen pipa baja paduan rendah Cr-Mo di lapangan.</p>
  <h4>Poin bahasan</h4><p>Peran Cr dan Mo sebagai pembeda jelas yang sangat ideal untuk XRF (energi Kα tinggi, menembus udara baik); identifikasi P11 (~1,25Cr-0,5Mo), P22 (~2,25Cr-1Mo), P5 (~5Cr-0,5Mo), dan P9 (~9Cr-1Mo); deteksi kontaminasi 'residual element' pada baja karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>Baja paduan rendah Cr-Mo dikelompokkan berdasarkan rasio nominal Cr dan Mo yang mengendalikan ketahanan terhadap korosi panas dan rangkak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: periksa apakah Cr &gt; 0,5% dan Mo &gt; 0,2% → bandingkan terhadap jendela toleransi tipikal (±10%–15% relatif di XRF lapangan) untuk memisahkan baja karbon dari kelompok P11/P22/P5/P9.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pipa yang dispesifikasikan P22 (nominal 2,25% Cr, 1,0% Mo) terbaca hanya 0,12% Cr dan 0,02% Mo pada XRF, temuan tersebut langsung mengungkap kesalahan material baja karbon (mix-up) secara meyakinkan. Latihan: sebutkan batas waktu tembak yang Anda pilih untuk memastikan perbedaan antara P11 dan P22.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas verifikasi batas maksimum karbon atau nilai ekivalen karbon (CE) pada baja lasan tersebut (butuh OES/LECO).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi dasar studi kasus integrasi pada Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan kadar unsur residu (seperti Cu/Ni/Cr) pada baja karbon untuk menilai kerentanan terhadap korosi HF atau penggetasan.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Keselamatan Radiasi dan Validasi XRF Portabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kontrol proteksi radiasi sinar-X di lapangan serta prosedur verifikasi harian agar pembacaan XRF handheld konsisten dan aman.</p>

  <details>
  <summary><h3>A. Prinsip ALARA: Waktu, Jarak, dan Perisai pada XRF</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian paparan radiasi pengion saat menguji komponen logam berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip ALARA dalam skenario inspeksi XRF lapangan termasuk perhitungan penurunan laju dosis berdasarkan jarak.</p>
  <h4>Poin bahasan</h4><p>Bahaya utama berkas primer di ujung jendela alat vs radiasi hamburan Compton dari sampel; perbedaan hamburan pada baja berat (lebih rendah) dibanding aluminium/plastik ringan (lebih tinggi); larangan mengarahkan alat ke tubuh atau memegang sampel tipis tepat di belakang jendela.</p>
  <h4>Definisi &amp; notasi</h4><p>Radiasi hamburan (backscatter) terjadi ketika foton primer terpantul dari permukaan sampel ke arah sekitar operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dosis kumulatif D = Ḋ × t; gunakan hukum kuadrat terbalik Ḋ_2 = Ḋ_1 (r_1 / r_2)² untuk menetapkan batas jarak aman pekerja non-radiasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila laju dosis hamburan pada jarak 0,3 m terukur 18 μSv/jam, maka pada jarak 1,2 m laju dosis turun menjadi 18 × (0,3 / 1,2)² = 1,125 μSv/jam. Latihan: hitung total dosis yang diterima jika operator terpapar Ḋ = 2 μSv/jam selama 3 jam pengujian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan modul sertifikasi Petugas Proteksi Radiasi (PPR) dari badan pengawas nuklir nasional.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pengantar keselamatan Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Memegang potongan logam kecil dengan jari tangan langsung di depan jendela XRF tanpa penjepit atau meja uji berpelindung.</p>
  <p><strong>Sumber:</strong> Jenkins &amp; Winefordner (1999); API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>B. Pemantauan Dosimeter, Interlock Kontak, dan Zona Aman</h3></summary>
  <p><strong>Catatan:</strong> Pengaman rekayasa dan administratif bawaan pada alat XRF handheld modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi fungsi sensor proximity/interlock kontak, lampu peringatan radiasi, dan pencatatan dosimeter pribadi sebelum kerja.</p>
  <h4>Poin bahasan</h4><p>Sensor tekanan/IR yang memutus otomatis sinar-X saat moncong tidak menempel sampel; pengaman ganda pemicu (dead-man trigger); penggunaan dosimeter TLD/OSL badan dan cincin jari; pembatasan zona kerja bagi orang luar selama penembakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock kontak adalah mekanisme pemutus keselamatan perangkat keras yang mencegah emisi berkas primer ke ruang terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pra-uji: periksa fisik jendela Prolene/Kapton → uji lampu indikator sinar-X menyala saat aktif → pastikan berkas otomatis mati ketika alat diangkat dari sampel uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menguji sampel kawat atau baut kecil di laboratorium, pemasangan XRF di dalam work station tertutup bertimbal (test stand) mengeliminasi kebutuhan memegang sampel dan menjaga dosis operator mendekati nol. Latihan: sebutkan dua langkah yang harus dilakukan jika sensor interlock gagal memutus berkas.</p>
  <h4>Batas Cakupan</h4><p>Regulasi batas dosis tahunan spesifik mengikuti ketentuan otoritas pengawas radiasi di yurisdiksi masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 7.A menuju prosedur verifikasi kalibrasi Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan selotip untuk menonaktifkan paksa sensor proximity demi menembak objek jauh dari jendela.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023).</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi Koin Referensi dan Drift Check Harian</h3></summary>
  <p><strong>Catatan:</strong> Memastikan XRF handheld tidak mengalami pergeseran energi atau resolusi sebelum inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji verifikasi energi (check coin 316) harian dan menafsirkan kriteria lulus/gagalnya.</p>
  <h4>Poin bahasan</h4><p>Penggunaan koin cek paduan baja tahan karat 316 (standar pabrikan); pemeriksaan pergeseran puncak energi pada skala eV (biasanya toleransi ±20 eV) dan nilai pembacaan Cr/Ni/Mo dibandingkan rentang nominal; tindakan saat jendela pelindung sobek atau kotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Energy calibration check memverifikasi bahwa posisi saluran ADC detektor masih selaras dengan energi foton sinar-X sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penyimpangan relatif: Galat_% = [(c_ukur - c_ref) / c_ref] × 100%; nilai lazim diterima apabila berada di dalam toleransi spesifikasi pabrikan/API RP 578 (misalnya ±5%–10% relatif untuk unsur utama Cr/Ni).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika koin referensi 316 bersertifikat 17,0% Cr terbaca 15,1% Cr (galat -11,2%), alat harus dihentikan sementara untuk membersihkan jendela film atau melakukan kalibrasi ulang energi. Latihan: hitung galat relatif bila Ni referensi 12,0% terbaca 12,5%.</p>
  <h4>Batas Cakupan</h4><p>Uji koin cek bukan pengganti kalibrasi penuh pabrikan berkala tahunan.</p>
  <h4>Keterkaitan</h4><p>Setara dengan fungsi diagram kendali check standard pada OES (Bab 4.E).</p>
  <h4>Kesalahan umum</h4><p>Menguji ribuan sambungan pipa lapangan selama seminggu penuh tanpa pernah mencatat satu pun uji koin verifikasi harian.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>D. Efek Geometri Pipa Kecil, Las Cembung, dan Sambungan Sempit</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi distorsi geometri akibat permukaan lengkung atau tidak rata di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kelengkungan pipa berdiameter kecil atau manik las cembung menurunkan akurasi XRF handheld dan cara memitigasinya.</p>
  <h4>Poin bahasan</h4><p>Celah udara tepi pada pipa diameter kecil (&lt; 1 in.); kehilangan intensitas tidak merata yang mendistorsi rasio unsur ringan (Al/Si) dibanding unsur berat (Fe/Mo); penggunaan mode kolimator sempit (spot 3 mm) untuk menguji manik las tanpa mengenai logam induk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolimator adalah celah penutup logam berat yang menyempitkan berkas primer dari ~8–10 mm menjadi ~3 mm agar selektif pada area las tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan luas berkas dari diameter d_1 = 8 mm ke kolimator d_2 = 3 mm menurunkan laju cacah sebesar (3/8)² = 14,1%, sehingga waktu ukur harus diperpanjang sekitar 7 kali untuk menjaga statistik cacah setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat memeriksa root pass sambungan las baja tahan karat pada pipa 3/4 in., memakai kolimator 3 mm dengan waktu ukur 30 detik mencegah sinyal logam induk ikut tercampur ke hasil las. Latihan: jelaskan mengapa XRF handheld tetap berisiko mengalami kebocoran hamburan samping pada pipa berdiameter sangat kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpretasi cacat fisik lasan (porositas/retak) yang merupakan lingkup NDT Buku 49.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5.E tentang atenuasi celah udara dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka pembacaan kadar Si pada pipa 0,5 in. melengkung langsung terhadap spesifikasi pelat datar tanpa kompensasi geometri.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>E. Pengujian Permukaan Panas dan Lingkungan Berisiko</h3></summary>
  <p><strong>Catatan:</strong> Batas termal instrumen dan risiko kerusakan detektor di area pabrik beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas aman suhu permukaan pipa saat pengujian XRF handheld serta penggunaan heat-shield adapter.</p>
  <h4>Poin bahasan</h4><p>Bahaya kerusakan jendela Prolene/Kapton (biasanya meleleh atau terbakar di atas ~100 °C tanpa adapter) dan pemanasan detektor SDD; penggunaan adapter perpanjangan/penahan panas (mampu hingga ~300–450 °C tergantung spesifikasi pabrikan); pencegahan percikan uap hidrokarbon di zona mudah meledak (intrinsic safety).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu permukaan adalah temperatur maksimum benda uji yang boleh bersentuhan langsung dengan jendela film standar tanpa merusak detektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek lapangan: ukur suhu permukaan pipa memakai termometer IR → jika &gt; 60–80 °C, gunakan prosedur pendinginan atau adapter termal khusus dan batasi waktu kontak sesingkat mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan XRF berjendela Kapton biasa ke pipa uap 250 °C akan merobek jendela pelindung dan mengkontaminasi detektor SDD di dalamnya dengan biaya perbaikan besar. Latihan: sebutkan dua bahaya non-radiasi saat melakukan PMI di area kilang aktif.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi peralatan zona berbahaya (ATEX/IECEx) merujuk langsung ke lembar data pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup blok XRF handheld (Bab 5–7) sebelum memasuki analisis pembakaran LECO di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan suhu pipa menggunakan termometer IR sebelum menempelkan jendela XRF.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Analisis Pembakaran Karbon dan Belerang (LECO / ASTM E1019)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja metode rujukan utama untuk menentukan kadar karbon dan belerang dalam baja serta pengantar teknik fusi gas inert untuk nitrogen dan oksigen.</p>

  <details>
  <summary><h3>A. Oksidasi Induksi Frekuensi Tinggi dalam Aliran Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana sampel logam padat diubah sepenuhnya menjadi gas CO2 dan SO2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur reaksi kimia pembakaran sampel baja di dalam tanur induksi frekuensi tinggi sesuai ASTM E1019-18.</p>
  <h4>Poin bahasan</h4><p>Pemanasan sampel logam di dalam aliran gas oksigen murni bertekanan stabil melalui koil induksi frekuensi tinggi; oksidasi sempurna seluruh karbon menjadi CO2 (dan sedikit CO yang dioksidasi lanjut lewat katalis) serta belerang menjadi SO2; pembuangan debu logam dan uap air sebelum masuk sel detektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode pembakaran (combustion analysis) mengonversi seluruh unsur target dalam bentuk fasa padat (larut maupun karbida/sulfida) menjadi senyawa gas oksida yang terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reaksi stoikiometri utama: C + O2 → CO2 dan S + O2 → SO2. Massa gas CO2 yang dihasilkan dari 1,000 g baja berkadar 0,030 wt.% C adalah m_{CO2} = 0,00030 × (44,01 / 12,01) × 1.000 ≈ 1,10 mg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahkan sampel baja berkarbon ultra-rendah (0,030% C) seberat 1 g sudah menghasilkan 1,10 mg gas CO2 yang sangat mudah dideteksi secara akurat oleh sel inframerah. Latihan: hitung massa gas SO2 (M = 64,07 g/mol) yang terbentuk dari pembakaran 1,000 g baja dengan 0,010 wt.% S (M_S = 32,07 g/mol).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan elektronik pembangkit frekuensi tinggi tanur induksi.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kelemahan XRF/OES untuk unsur ringan (Bab 6.D) menuju prinsip deteksi IR (Subbab 8.B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oksigen dengan kemurnian rendah atau mengandung hidrokarbon sisa sehingga meningkatkan nilai blanko karbon secara signifikan.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>B. Deteksi Serapan Inframerah untuk CO2 dan SO2</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi presisi tinggi berdasarkan serapan spektral inframerah khas tiap gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara sel inframerah (IR) mengukur konsentrasi total gas CO2 dan SO2 secara kontinu selama siklus pembakaran.</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang serapan IR spesifik CO2 dan SO2 yang disaring filter optik sempit; perbandingan intensitas energi antara ruang acuan dan ruang ukur; integrasi luas area puncak sinyal serapan terhadap waktu; pemisahan sel IR rentang rendah (ppm) dan tinggi (%).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi area puncak mengubah kurva absorbansi transien A(t) menjadi massa total unsur C atau S yang dilepaskan sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum Beer-Lambert gas: A(t) = log(I_0 / I(t)) = ε b c(t), dan total konsentrasi sampel %C = [k_kal × ∫ A(t) dt - B_blanko] / m_sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila baja paduan tinggi memiliki kadar S sangat rendah (0,002%), instrumen otomatis mengarahkan sinyal ke sel IR low-sulfur berjalur optik panjang agar rasio sinyal terhadap derau tetap tinggi. Latihan: jelaskan mengapa massa sampel m_sampel harus ditimbang hingga ketelitian 0,1 mg atau 1 mg.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode titrasi kimia basah lama untuk karbon.</p>
  <h4>Keterkaitan</h4><p>Menyambung reaksi pembakaran (Subbab 8.A) menuju fungsi akselerator dan krusibel (Subbab 8.C).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti bahan pengering magnesium perklorat (anhydrone) sehingga uap air mengganggu pembacaan sel IR.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>C. Akselerator Tungsten/Timah dan Krusibel Keramik</h3></summary>
  <p><strong>Catatan:</strong> Peran bahan pembantu agar lelehan tercampur cepat, cair penuh, dan bebas kontaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan fungsi akselerator tungsten dan besi serta syarat pra-pemanggangan krusibel keramik menurut ASTM E1019-18.</p>
  <h4>Poin bahasan</h4><p>Krusi keramik sekali pakai yang wajib dipanggang awal (pre-bake) di atas 1.000 °C untuk membakar habis sisa C/S organik; fungsi akselerator tungsten (12–20 mesh, rendah sulfur) dan butiran besi untuk meningkatkan kopling induksi dan menurunkan titik leleh paduan refraktori; bahaya kontaminasi silang dari pinset.</p>
  <h4>Definisi &amp; notasi</h4><p>Akselerator (flux) adalah logam murni rendah C/S yang ditambahkan ke dalam krusibel untuk membantu kopling elektromagnetik dan mempercepat peleburan sempurna sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyiapan standar ASTM E1019-18: krusibel dipanggang → dinginkan dalam desikator → timbang 1,0 g sampel → tambahkan takaran akselerator konstan (misalnya 1,5 g W + 0,5 g Fe) → langsung masukkan ke tanur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ASTM E1019-18, akselerator tungsten disyaratkan memiliki kadar sulfur rendah (≤ 0,001% S) karena 2 g akselerator mengandung S yang sebanding dengan sinyal trace baja bersih bila tidak dikontrol. Latihan: mengapa krusibel baru tidak boleh langsung dipegang dengan jari telanjang sebelum penimbangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formula akselerator khusus untuk batubara atau material organik (fokus buku pada logam/baja).</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 8.A dan menyiapkan kontrol blanko pada Subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah pra-pemanggangan krusibel sehingga kadar karbon terbaca lebih tinggi akibat kontaminasi minyak/kelembapan dari kemasan pabrik.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>D. Penimbangan Presisi, Kalibrasi, dan Koreksi Blanko</h3></summary>
  <p><strong>Catatan:</strong> Kunci akurasi ppm pada analisis pembakaran C dan S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi nilai blanko (krusibel + akselerator) dan memverifikasi kemiringan kalibrasi ASTM E1019-18.</p>
  <h4>Poin bahasan</h4><p>Pengukuran minimal 3–5 kali blanko (krusibel dan akselerator tanpa sampel logam) hingga stabil; kalibrasi multi-titik memakai minimal 3 CRM baja tertelusur (SRM); verifikasi kalibrasi memakai standar cek independen sesudahnya; dampak kesalahan timbangan 1% terhadap hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Blanko sistem adalah kontribusi sinyal C atau S yang berasal dari krusibel, akselerator, dan gas oksigen, bukan dari sampel uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_{X,bersih} = [(S_total - S_blanko) / (m_sampel × k_kal)]. Bila S_blanko sangat tidak stabil, variasi ±5 ppm pada blanko langsung merusak hasil baja rendah sulfur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pengujian sampel 1,000 g menghasilkan sinyal total setara 0,0240 wt.% C dan rata-rata blanko akselerator+krusibel setara 0,0015 wt.% C, maka kadar karbon bersih adalah 0,0225 wt.%. Latihan: hitung galat relatif bila koreksi blanko 0,0015% diabaikan pada baja ultra-rendah karbon 0,015% C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kalibrasi sulfat kalium cair untuk kisaran khusus kecuali sebagai catatan referensi.</p>
  <h4>Keterkaitan</h4><p>Setara dengan pengendalian mutu OES (Bab 4.C–E) untuk ranah destruktif.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan takaran akselerator dengan sendok perkiraan yang berubah-ubah massanya sehingga nilai blanko tidak pernah konsisten.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>E. Pengantar Fusi Gas Inert untuk Nitrogen dan Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Gambaran umum metode kembar pembakaran untuk mengukur unsur gas N dan O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prinsip fusi gas inert (IGF) untuk N dan O dari pembakaran oksigen untuk C dan S dalam ASTM E1019-18.</p>
  <h4>Poin bahasan</h4><p>Penggunaan krusibel grafit sekali pakai dalam aliran gas pembawa inert helium (kemurnian 99,99%); pelepasan N2 dan reaksi O dengan grafit menjadi CO/CO2 pada temperatur ekstrem (&gt; 2.000 °C); deteksi nitrogen memakai konduktivitas termal (TCD) dan oksigen memakai IR; syarat permukaan sampel bebas oksida karat.</p>
  <h4>Definisi &amp; notasi</h4><p>IGF (Inert Gas Fusion) melebur sampel logam dalam atmosfer helium/argon tanpa oksigen agar seluruh N dan O yang terlarut/oksida/nitrida terlepas menjadi gas terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reaksi dasar oksigen dalam krusibel grafit: MeO + C → Me + CO (diubah menjadi CO2 untuk sel IR atau diukur langsung sebagai CO).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kadar nitrogen pada baja tahan karat dupleks atau oksigen dalam baja bantalan (bearing steel) diukur melalui IGF dengan rentang ppm guna mengendalikan ketangguhan dan umur lelah. Latihan: sebutkan perbedaan gas pembawa dan bahan krusibel antara analisis C/S vs analisis O/N pada ASTM E1019-18.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tingkat pengantar; rincian optimasi daya elektrode IGF di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengarahkan perbandingan keunggulan LECO vs OES/XRF pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sampel berkarat permukaan tebal saat mengukur oksigen total melalui IGF.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Mengapa Karbon dan Belerang Memerlukan LECO?</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan kinerja kuantifikasi unsur ringan antara XRF, OES, dan pembakaran LECO serta menetapkan protokol rekonsiliasi saat terjadi selisih hasil.</p>

  <details>
  <summary><h3>A. Perbandingan Sensitivitas C dan S: XRF, OES, dan LECO</h3></summary>
  <p><strong>Catatan:</strong> Kapan metode cepat tidak lagi cukup dan metode rujukan wajib dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kemampuan deteksi, presisi, dan status regulasi XRF handheld, OES spark, serta pembakaran LECO untuk unsur C dan S.</p>
  <h4>Poin bahasan</h4><p>XRF handheld (tidak membaca C, sensitivitas buruk untuk S rendah); OES spark (baik untuk C/S rutin produksi namun rentan efek matriks/porositas/segregasi); LECO ASTM E1019 (rujukan utama/referee method dengan presisi tertinggi hingga ppm rendah, terutama untuk baja karbon tinggi/besi cor dan ultra-rendah karbon).</p>
  <h4>Definisi &amp; notasi</h4><p>Referee method adalah metode uji rujukan yang disepakati sebagai penentu akhir apabila terdapat sengketa nilai komposisi antara pemasok dan pembeli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: kadar C/S rutin cepat (OES spark) → sampel besi cor/karbon tinggi atau sengketa batas 'L' ≤ 0,030% C atau S ultra-rendah ≤ 0,005% (LECO wajib).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 316L dengan syarat maks. 0,030 wt.% C, jika OES spark memberi hasil 0,029% ± 0,005%, keputusan lulus/gagal masih tidak pasti sehingga sampel wajib dikonfirmasi dengan LECO. Latihan: susun tabel singkat 3 metode (XRF, OES, LECO) untuk unsur C, S, Cr, dan Mo.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode kimia basah gravimetri kuno.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6.D dan Bab 8.A–D ke aplikasi praktis pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai hasil OES spark pada sampel besi cor kelabu bersegregasi grafit tinggi alih-alih menggunakan pembakaran LECO.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018); ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus Kritis: Membedakan Baja 316 versus 316L</h3></summary>
  <p><strong>Catatan:</strong> Risiko sensitisasi dan korosi batas butir bila kadar karbon salah terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak ketidakpastian pengukuran karbon terhadap keputusan penerimaan antara grade 316L (≤ 0,030% C) dan 316 (≤ 0,080% C).</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsional huruf 'L' untuk mencegah pengendapan karbida Cr23C6 di batas butir saat pengelasan (sensitisasi); ketidakmampuan XRF membedakan keduanya; zona abu-abu OES spark antara 0,025%–0,035% C; keunggulan penentuan pasti LECO.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona guard band adalah batas keputusan diperketat (batas atas spesifikasi dikurangi ketidakpastian U) guna menghindari risiko penerimaan palsu (false accept).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan guard band penerimaan ketat: c_ukur + U ≤ 0,030 wt.%. Dengan U_OES = ±0,006%, hasil maksimal agar pasti lolos adalah 0,024%; dengan U_LECO = ±0,0015%, hasil hingga 0,0285% masih dapat dinyatakan lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila sampel baja pipa terbaca 0,027% C pada OES (0,027 + 0,006 = 0,033 &gt; 0,030), keputusan ditahan dan dilakukan uji ulang LECO yang mungkin mengonfirmasi 0,0265% ± 0,0015% (0,028 ≤ 0,030, lulus!). Latihan: jelaskan konsekuensi korosi apabila pipa 316 biasa salah dipasang di sistem lasan yang menuntut 316L.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengelasan atau uji korosi intergranular ASTM A262 (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep ketidakpastian (Bab 4.D) dengan kasus integrasi (Bab 18.C).</p>
  <h4>Kesalahan umum</h4><p>Menerima baja bertanda 316L hanya dengan bukti OES 0,030% tanpa memperhitungkan ketidakpastian instrumen.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>C. Dampak Sulfur (S) dan Oksigen (O) terhadap Inklusi dan Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa analisis kadar trace S dan O menentukan umur lelah komponen kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kaitan antara kadar S dan O yang terukur lewat LECO dengan potensi inklusi non-logam MnS dan oksida keras.</p>
  <h4>Poin bahasan</h4><p>Pengaruh S berlebih terhadap pembentukan inklusi MnS memanjang yang menurunkan ketangguhan melintang dan mempercepat retak; bahaya oksigen terhadap inklusi Al2O3/SiO2 getas pada baja bantalan dan pegas; batasan rendah S/O pada baja bersih (clean steel).</p>
  <h4>Definisi &amp; notasi</h4><p>Baja bersih (clean steel) menargetkan kadar S dan O sangat rendah (sering ≤ 0,003–0,005% S dan ≤ 15–20 ppm O) untuk meminimalkan situs inisiasi retak lelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur interpretasi ganda: kadar S/O total dari LECO memberi sinyal potensi massa inklusi, sedangkan bentuk, ukuran, dan sebaran inklusi harus dikonfirmasi dengan mikroskopi (Buku 51 dan Buku 58).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila poros baja 4340 mengalami patah lelah dini dan hasil LECO menunjukkan S = 0,045% (melebihi spesifikasi baja bersih), tingginya sulfur langsung mengarahkan investigasi ke pita inklusi MnS. Latihan: sebutkan perbedaan informasi antara nilai ppm oksigen LECO dan peta inklusi EDS.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang standar rating inklusi ASTM E45 (milik Buku 58) maupun analisis partikel EDS (Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil kimia ke investigasi kegagalan di Buku 56–57.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa baja dengan kadar S rendah otomatis bebas dari seluruh jenis cacat retak atau inklusi oksida.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>D. Rekonsiliasi Selisih Hasil antara OES Spark dan LECO</h3></summary>
  <p><strong>Catatan:</strong> Prosedur investigasi terstruktur saat dua instrumen laboratorium berbeda pendapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penyebab umum selisih kadar karbon atau sulfur antara OES spark dan pembakaran LECO serta menentukan nilai akhir yang sah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan volume sampel (OES membaca lapisan dangkal 20–50 μm pada 1 titik; LECO membakar penuh 0,5–1,0 g volume curah); penyebab umum selisih: dekarburisasi permukaan, kontaminasi oli/gerinda, kebocoran argon OES, blanko LECO tidak stabil, atau segregasi makro baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekarburisasi adalah hilangnya karbon dari lapisan permukaan baja akibat pemanasan pada atmosfer oksidatif sebelum pengujian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur investigasi: periksa selisih |C_OES - C_LECO| → bila melebihi gabungan ketidakpastian (U_OES + U_LECO), uji ulang permukaan yang digerinda lebih dalam (≥ 1 mm) dan periksa CRM masing-masing alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja pegas hasil perlakuan panas memberi C_OES = 0,32% dan C_LECO = 0,55%. Penggerindaan ulang 1,5 mm pada permukaan lalu penembakan ulang OES menghasilkan 0,54%, membuktikan adanya lapisan dekarburisasi permukaan tipis. Latihan: sebutkan dua penyebab mengapa C_LECO justru bisa lebih tinggi dari C_OES.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan kedalaman dekarburisasi mikroskopis (milik Buku 50/58).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3.A dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetik begitu saja dari hasil OES yang jelas bias dekarburisasi dengan hasil LECO.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>E. Persiapan Sampel Serutan dan Pencegahan Kontaminasi Oli</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan kecil pada cairan pendingin pemotongan dapat menggagalkan uji karbon ppm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan prosedur pengambilan dan pencucian serutan logam (turnings/pin) bebas kontaminan organik sebelum pembakaran LECO.</p>
  <h4>Poin bahasan</h4><p>Pengambilan sampel pengeboran/pemotongan kering tanpa cutting fluid/oli; pencucian aseton berkemurnian tinggi (residu evaporasi &lt; 0,0005% sesuai ASTM E1019-18) dalam rendaman dekantasi; pengeringan bebas debu; penanganan dengan pinset bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Aseton residu rendah dipilih untuk melarutkan sisa minyak dan lemak tanpa meninggalkan film karbon setelah menguap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur standar ASTM E1019-18: bor kering (buang lapisan permukaan awal) → cuci serutan 3 kali dalam aseton residu rendah → keringkan sempurna pada suhu ruang/oven rendah → timbang dan bakar segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hanya 0,1 mg sisa oli hidrokarbon (~85% C) pada sampel baja 1,000 g sudah menambah kesalahan positif sekitar 0,0085 wt.% C — cukup untuk membuat baja 316L gagal uji! Latihan: jelaskan mengapa pengeboran dengan kecepatan terlalu tinggi hingga serutan membiru (teroksidasi) merusak uji oksigen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengeboran logam produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menutup blok LECO (Bab 8–9) sebelum beralih ke kristalografi XRD pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh serutan bersih di atas kertas biasa atau plastik berminyak sebelum dimasukkan ke krusibel keramik.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dasar Fisika Difraksi Sinar-X (XRD)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan teori fundamental interaksi sinar-X dengan kisi periodik kristal, hukum Bragg, aturan seleksi kubik, dan geometri difraktometer Bragg-Brentano.</p>

  <details>
  <summary><h3>A. Panjang Gelombang Target (Cu, Co, Cr, Mo) dan Fluoresensi Besi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pemilihan tabung sinar-X yang tepat sangat menentukan kualitas pola difraksi baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih anoda tabung sinar-X yang optimal untuk baja, paduan aluminium, dan pengukuran tegangan sisa berdasarkan panjang gelombang dan efek fluoresensi.</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang karakteristik Kα: Cu (1,5406 Å), Co (1,7890 Å), Cr (2,2897 Å), Mo (0,7093 Å); mengapa anoda Cu memicu fluoresensi kuat pada sampel besi (λ_Cu &lt; λ_{abs,Fe} ≈ 1,743 Å) sehingga latar belakang tinggi; keunggulan Co untuk identifikasi fasa baja dan Cr untuk tegangan sisa (sudut 2θ tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tepi serap (absorption edge) λ_abs adalah batas panjang gelombang di mana sinar-X primer cukup berenergi untuk mengeksitasi elektron kulit K sampel menjadi fluoresensi latar belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan anti-fluoresensi: untuk sampel kaya Fe (Z = 26), hindari anoda dengan Z sedikit lebih besar seperti Cu (Z = 29) kecuali memakai monokromator/filter diskriminasi energi; gunakan Co (Z = 27) atau Cr (Z = 24).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak Fe BCC (110) dengan d = 2,027 Å muncul di 2θ = 44,68° menggunakan Cu-Kα, bergeser ke 52,38° menggunakan Co-Kα, dan mencapai 68,79° menggunakan Cr-Kα. Puncak (211) dengan Cr-Kα mencapai 156,18° yang sangat peka untuk uji tegangan sisa. Latihan: jelaskan mengapa anoda Cr sering dipilih untuk mengukur tegangan sisa baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika pembangkitan elektron filamen di dalam tabung vakum sinar-X.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input λ untuk hukum Bragg pada Subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan sampel baja dengan anoda Cu tanpa filter/monokromator lalu mengira latar belakang tinggi tersebut adalah fasa amorf.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>B. Hukum Bragg dan Hubungan Jarak Antar Bidang (d-Spacing)</h3></summary>
  <p><strong>Catatan:</strong> Persamaan inti yang menghubungkan sudut difraksi terukur dengan geometri atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak antar bidang kristal d_{hkl} dan posisi sudut difraksi 2θ untuk berbagai struktur kubik.</p>
  <h4>Poin bahasan</h4><p>Interferensi konstruktif gelombang sinar-X yang dipantulkan bidang atom sejajar; perbedaan sudut datang θ dan sudut detektor 2θ; rumus jarak antar bidang d_{hkl} untuk sistem kristal kubik; dampak perubahan parameter kisi a akibat larutan padat atau regangan elastis terhadap pergeseran 2θ.</p>
  <h4>Definisi &amp; notasi</h4><p>2 d_{hkl} sin θ = n λ, dengan d_{hkl} jarak antar bidang (hkl) dalam Å, θ sudut Bragg (°), n orde refleksi (lazim 1), dan λ panjang gelombang sinar-X (Å).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem kristal kubik: d_{hkl} = a / sqrt(h² + k² + l²). Posisi 2θ dihitung sebagai 2θ = 2 arcsin[λ / (2 d_{hkl})].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ferit Fe BCC (a = 2,866 Å), bidang (110) memiliki d = 2,866 / √2 = 2,027 Å; dengan radiasi Cu-Kα (1,5406 Å), sin θ = 1,5406 / (2 × 2,027) = 0,3800 sehingga 2θ = 44,68°. Latihan: hitung posisi 2θ puncak (200) Fe BCC dengan Co-Kα (1,7890 Å).</p>
  <h4>Batas Cakupan</h4><p>Rumus kubik sederhana ini tidak berlaku langsung untuk kisi heksagonal atau tetragonal tanpa suku sumbu c.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung indeksasi (Bab 12), kuantifikasi (Bab 13), dan tegangan sisa (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sudut pembacaan 2θ secara langsung ke dalam fungsi sin θ tanpa membaginya dengan dua terlebih dahulu.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>C. Kisi Bravais, Faktor Struktur (F_{hkl}), dan Aturan Seleksi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tidak semua indeks bidang (hkl) menghasilkan puncak pada difraktogram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan seleksi refleksi untuk membedakan puncak kubik sederhana, FCC, dan BCC.</p>
  <h4>Poin bahasan</h4><p>Interferensi destruktif antar bidang atom dalam sel satuan berpusat muka atau berpusat badan; faktor struktur F_{hkl}; aturan pemadaman sistematis (FCC: h, k, l seluruhnya genap atau seluruhnya ganjil; BCC: jumlah h + k + l genap); pengaruh distorsi tetragonal pada martensit BCT (pemecahan puncak).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor struktur F_{hkl} = Σ f_j exp[2πi (h u_j + k v_j + l w_j)] menentukan amplitudo hamburan gabungan seluruh atom di dalam satu sel satuan; puncak hilang bila F_{hkl} = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan nilai (h² + k² + l²) yang diizinkan: BCC = 2, 4, 6, 8, 10, 12, 14...; FCC = 3, 4, 8, 11, 12, 16, 19....</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak (100) dilarang pada baik FCC maupun BCC murni karena interferensi destruktif sempurna; puncak pertama yang muncul adalah (110) untuk BCC dan (111) untuk FCC. Latihan: tentukan apakah bidang (210) dan (220) diizinkan pada kisi FCC austenit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan faktor struktur untuk grup ruang monoklinik atau triklinik kompleks.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat identifikasi fasa kualitatif pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak (110) pada difraktogram baja pasti milik austenit FCC, padahal itu merupakan puncak khas ferit/martensit BCC.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>D. Geometri Bragg-Brentano (θ–2θ) dan Optik Berkas</h3></summary>
  <p><strong>Catatan:</strong> Tata letak fisik tabung, sampel datar, dan detektor pada difraktometer laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja fokus lingkaran difraktometer Bragg-Brentano serta akibat kesalahan tinggi permukaan sampel.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi θ–θ (sampel diam horizontal, tabung dan detektor bergerak) vs θ–2θ (sampel miring θ, detektor 2θ); fungsi celah divergensi (DS), Soller slit, dan celah penerima (RS); pergeseran puncak Δ2θ akibat sampel terlalu tinggi atau terlalu rendah (sample displacement error).</p>
  <h4>Definisi &amp; notasi</h4><p>Sample displacement error s_disp menggeser seluruh posisi puncak difraksi secara sistematis sesuai besarnya jarak permukaan dari sumbu goniometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran sudut akibat salah tinggi sampel: Δ2θ (rad) ≈ -(2 s_disp cos θ) / R_g, dengan R_g jari-jari goniometer (biasanya 200–240 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila permukaan sampel terangkat hanya s_disp = +0,2 mm di atas bidang referensi goniometer (R_g = 200 mm) pada 2θ = 45° (cos 22,5° = 0,924), pergeseran sudut mencapai ~0,11° — cukup besar untuk meniru regangan sisa palsu! Latihan: hitung arah pergeseran 2θ (naik atau turun) bila sampel terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geometri transmisi kapiler atau difraksi sinkrotron.</p>
  <h4>Keterkaitan</h4><p>Menyambung prosedur persiapan dan alignment XRD pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan plastisin pengganjal sampel padat yang miring atau menonjol di atas bibir pemegang sampel (sample holder).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>E. Kedalaman Penetrasi Sinar-X pada Logam Padat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa XRD laboratorium hanya membaca lapisan tipis permukaan komponen logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman penetrasi efektif sinar-X dalam baja dan menafsirkan implikasinya terhadap analisis tegangan sisa maupun lapisan oksida.</p>
  <h4>Poin bahasan</h4><p>Penyerapan kuat foton sinar-X oleh elektron logam berkerapatan tinggi; perbedaan kedalaman penetrasi antara anoda Cr (paling dangkal, beberapa mikrometer), Co, Cu, dan Mo; pentingnya memastikan permukaan bebas lapisan gerinda rusak saat menguji fasa bulk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman penetrasi informasi x_63 (atau x_90) adalah tebal lapisan yang menyumbangkan 63% (atau 90%) total intensitas difraksi terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada geometri Bragg-Brentano simetris: x = [-ln(1 - G_x) × sin θ] / (2 μ_l), dengan G_x fraksi intensitas (misalnya 0,90) dan μ_l koefisien atenuasi linear (cm^-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam baja biasa, sinar-X Cr-Kα umumnya hanya membaca kedalaman kurang lebih 5–15 μm, jauh lebih dangkal dibanding lapisan pengerasan induksi atau karburisasi 0,5–2,0 mm. Latihan: jelaskan mengapa pengukuran profil tegangan sisa ke kedalaman 100 μm menuntut etsa elektrolitik bertahap.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan data lapisan ultra-tipis memerlukan teknik grazing incidence XRD (GIXRD) di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menyiapkan protokol persiapan sampel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil identifikasi fasa XRD dari permukaan pipa berkarat atau bekas gerinda panas mencerminkan fasa inti baja.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); SAE HS-784 (2003).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Akuisisi Data dan Persiapan Sampel XRD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan praktik terbaik penyiapan sampel serbuk dan padat, pengaturan parameter pemindaian goniometer, serta pembersihan sinyal awal sebelum identifikasi fasa.</p>

  <details>
  <summary><h3>A. Persiapan Sampel Serbuk versus Sampel Padat Curah</h3></summary>
  <p><strong>Catatan:</strong> Kualitas permukaan datar menentukan bebas-tidaknya puncak dari pergeseran geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prosedur persiapan sampel serbuk halus dan kupon logam padat untuk difraksi Bragg-Brentano.</p>
  <h4>Poin bahasan</h4><p>Sampel serbuk: penghalusan mortar agate (&lt; 45 μm / 325 mesh), pengisian holder tanpa penekanan berlebih (back-loading untuk menekan tekstur), perataan permukaan kaca; sampel padat: pemotongan sejajar datar, penghilangan lapisan deformasi gerinda memakai amplas halus atau electropolishing.</p>
  <h4>Definisi &amp; notasi</h4><p>Back-loading adalah teknik pengisian serbuk dari sisi belakang pemegang sampel ke permukaan datar buram guna meminimalkan orientasi preferen partikel pipih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek persiapan padat: periksa kerataan (flatness), hilangkan oksida non-target, dan pastikan posisi bidang permukaan tepat rata dengan datum bibir holder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menganalisis austenit sisa pada baja tahan panas (ASTM E975), penggerindaan mekanis kasar di permukaan mengubah austenit sisa menjadi martensit (TRIP) sehingga hasil XRD jauh lebih rendah dari kondisi inti. Latihan: sebutkan dua keuntungan electropolishing sebelum uji XRD austenit sisa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik preparasi irisan tipis TEM atau etsa mikrostruktur (Buku 50/51).</p>
  <h4>Keterkaitan</h4><p>Menyambung fisika penetrasi dangkal (Bab 10.E) menuju pemilihan parameter scan (Subbab 11.B).</p>
  <h4>Kesalahan umum</h4><p>Menekan serbuk kristal berbentuk jarum atau pelat kuat-kuat dari atas dengan kaca sehingga memicu tekstur buatan yang merusak rasio intensitas puncak.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); ASTM E975 (2000).</p>
  </details>

  <details>
  <summary><h3>B. Parameter Pemindaian: Rentang 2θ, Step Size, dan Dwell Time</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kualitas resolusi puncak, rasio sinyal-derau, dan durasi pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai step size dan dwell time yang sesuai untuk pemindaian cepat kualitatif dibanding pemindaian lambat kuantitatif/tegangan sisa.</p>
  <h4>Poin bahasan</h4><p>Pemindaian survei (misalnya 2θ = 20°–90°, step 0,02°–0,05°, cepat); pemindaian resolusi tinggi untuk analisis profil/Rietveld/tegangan sisa (step 0,01°–0,02°, dwell time lama per titik); aturan praktis minimal 8–10 titik data di dalam rentang FWHM puncak paling sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Step size (Δ2θ) adalah jarak sudut antar dua titik ukur berurutan; dwell time (t_s) adalah lama penghitungan foton pada tiap langkah sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi total durasi scan: T_total ≈ [(2θ_akhir - 2θ_awal) / Δ2θ] × t_s. Untuk 20°–100° dengan step 0,02° dan dwell 0,5 s, durasi sekitar 2.000 detik (~33 menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila lebar puncak (FWHM) sebesar 0,10°, penggunaan step size 0,05° hanya menghasilkan 2 titik di dalam puncak sehingga posisi puncak dan luas area menjadi tidak akurat; step size harus diturunkan menjadi ≤ 0,01°–0,012°. Latihan: hitung total waktu pemindaian untuk 30°–90° dengan step 0,015° dan dwell 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Detektor garis (1D/area PSD) modern memangkas durasi scan total secara drastis dibanding detektor titik 0D klasik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kualitas data mentah untuk identifikasi (Bab 12) dan analisis FWHM (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter scan survei kasar ber-step 0,05° untuk menghitung ukuran kristalit Scherrer atau tegangan sisa.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>C. Latar Belakang, Pemisahan Puncak Kα1/Kα2, dan Penghalusan</h3></summary>
  <p><strong>Catatan:</strong> Langkah pra-pemrosesan data difraktogram sebelum pencocokan basis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan puncak Kα1 dan Kα2 pada sudut 2θ tinggi serta menerapkan pemotongan latar belakang (background subtraction) secara hati-hati.</p>
  <h4>Poin bahasan</h4><p>Munculnya doublet Kα1 dan Kα2 (rasio intensitas 2:1) akibat transisi spin-orbit pada target tabung sinar-X; pemisahan puncak semakin lebar pada sudut tinggi; peran algoritma Rachinger untuk stripping Kα2; risiko over-smoothing yang menghilangkan puncak fasa minor.</p>
  <h4>Definisi &amp; notasi</h4><p>Doublet Kα pada target Cu terdiri dari Kα1 (1,54056 Å, intensitas 100%) dan Kα2 (1,54439 Å, intensitas ~50%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih sudut doublet meningkat mengikuti Δ(2θ) ≈ 2 tan θ × (Δλ / λ); oleh sebab itu doublet sering baru terlihat terpisah jelas di 2θ &gt; 60°–80°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja dengan radiasi Cu, puncak tinggi di atas 80° selalu tampak berbayang dua; pengguna pemula tidak boleh mengira bayangan Kα2 tersebut sebagai fasa kedua. Latihan: sebutkan satu risiko utama bila pemotongan background terlalu agresif pada sampel berfasa amorf sebagian.</p>
  <h4>Batas Cakupan</h4><p>Pada penghalusan Rietveld modern, pemodelan latar belakang dilakukan serentak tanpa stripping Kα2.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 11.B menuju pencocokan basis data Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan stripping Kα2 sebelum melakukan fit Rietveld yang sebenarnya membutuhkan profil data mentah utuh.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>D. Pemilihan Celah Divergensi, Penerima, dan Pencegahan Overflow</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ukuran berkas sinar-X terhadap luas permukaan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur bukaan celah divergensi (DS) dan celah penerima (RS) agar berkas tidak tumpah keluar dari permukaan sampel kecil.</p>
  <h4>Poin bahasan</h4><p>Beam footprint (panjang berkas yang menyinari sampel) melebar pada sudut 2θ rendah; risiko mengenai bibir holder logam sehingga muncul puncak palsu; trade-off celah sempit (resolusi tajam, intensitas rendah) vs celah lebar (intensitas tinggi, puncak melebar).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang jejak berkas L_b pada permukaan sampel berbanding terbalik terhadap sin θ: L_b ≈ (R_g × α_div) / sin θ, dengan α_div sudut celah divergensi dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada R_g = 200 mm dan α_div = 1° (0,01745 rad), pada 2θ = 20° (sin 10° = 0,174), panjang berkas L_b ≈ 20,1 mm; bila lebar sampel hanya 10 mm, berkas mengenai holder!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sampel pelat baja berukuran 10 × 10 mm, penggunaan celah divergensi tetap 1° di sudut rendah menyorot pinggiran pemegang sampel aluminium; mengganti ke celah 0,5° atau variable divergence slit mencegah munculnya puncak Al palsu. Latihan: hitung L_b jika sudut naik ke 2θ = 60° dengan parameter sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi optik fokus paralel cermin Göbel secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung geometri Bragg-Brentano Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sampel berukuran 5 mm dengan celah divergensi lebar sehingga 70% sinyal difraksi berasal dari holder.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Alignment Goniometer dan Standar Si / LaB6</h3></summary>
  <p><strong>Catatan:</strong> Memastikan akurasi sudut 2θ dan lebar instrumen sebelum pengukuran resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji verifikasi posisi nol (zero offset) dan pelebaran instrumen menggunakan standar NIST Si atau LaB6.</p>
  <h4>Poin bahasan</h4><p>Penyebab ketidaklurusan mekanis goniometer (zero shift, pergeseran titik fokus); pengukuran serbuk referensi Si (SRM) atau LaB6; evaluasi deviasi posisi puncak Δ2θ (lazim ≤ ±0,01°–0,02° untuk fasa rutin) dan ekstraksi kurva FWHM instrumen B_inst(2θ).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva kalibrasi instrumen memetakan lebar puncak murni alat pada berbagai sudut 2θ tanpa kontribusi regangan mikro atau ukuran kristalit sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Caglioti untuk lebar instrumen: FWHM² = U tan²θ + V tan θ + W, diturunkan dari fitting standar kristal sempurna LaB6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika puncak Si (111) terukur pada 28,49° sementara nilai standar berada di 28,44°, maka instrumen memiliki pergeseran positif +0,05° yang harus dikoreksi sebelum menghitung parameter kisi baja. Latihan: jelaskan mengapa kristal LaB6 lebih disukai daripada serbuk logam biasa untuk mengukur B_inst.</p>
  <h4>Batas Cakupan</h4><p>Standar verifikasi alignment khusus tegangan sisa mengikuti ASTM E915 (diulas di Bab 15.D).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan menyediakan koreksi instrumen untuk Bab 12, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran kristalit Scherrer tanpa pernah mengukur pelebaran instrumen B_inst menggunakan standar referensi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Identifikasi Fasa Kualitatif dengan XRD</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur sistematis pencocokan pola difraksi terhadap basis data kristalografi untuk mengidentifikasi fasa mayor dan minor pada logam serta paduan.</p>

  <details>
  <summary><h3>A. Pencocokan Jarak d-Spacing dan Intensitas Relatif</h3></summary>
  <p><strong>Catatan:</strong> Metode search-match klasik yang tidak bergantung pada panjang gelombang tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan langkah search-match secara sistematis dengan mengonversi posisi 2θ ke d-spacing dan memeringkat tiga puncak terkuat.</p>
  <h4>Poin bahasan</h4><p>Mengapa basis data kristalografi menyimpan nilai d (Å) bukan 2θ (supaya universal lintas anoda Cu/Co/Cr); konsep intensitas relatif I / I_1 (%) terhadap puncak terkuat; pencocokan posisi puncak utama terlebih dahulu diikuti verifikasi puncak sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>Search-match adalah proses penyaringan kartu referensi kristalografi berdasarkan kecocokan d-spacing, intensitas relatif, dan batasan unsur kimia penyusun sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga puncak terkuat (d_1, d_2, d_3) wajib dicocokkan sekaligus; toleransi pergeseran posisi d akibat larutan padat umumnya sekitar ±0,01–0,03 Å.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak kuat di d = 2,027 Å (100%), 1,433 Å (20%), dan 1,170 Å (30%) cocok tepat dengan kartu referensi ferit α-Fe (BCC). Latihan: mengapa seorang analis harus memeriksa juga data unsur kimia dari XRF/OES sebelum menerima kecocokan kartu basis data?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma perangkat lunak komersial tertentu (seperti HighScore/EVA).</p>
  <h4>Keterkaitan</h4><p>Menggunakan d-spacing hasil Bab 10.B menuju basis data PDF/ICDD (Subbab 12.B).</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan hanya satu puncak tunggal terkuat lalu langsung menetapkan identitas fasa tanpa memeriksa puncak ke-2 dan ke-3.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>B. Basis Data PDF/ICDD dan Penyaringan Kimiawi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batasan unsur hasil OES/XRF untuk membuang ribuan kartu yang mustahil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur kartu Powder Diffraction File (PDF/ICDD) dan pentingnya filter unsur kimia untuk mencegah identifikasi palsu.</p>
  <h4>Poin bahasan</h4><p>Informasi kartu PDF (rumus kimia, grup ruang, parameter kisi, kualitas kartu seperti Star/Indexed); penyaringan 'hanya mengandung unsur yang terdeteksi' berdasarkan OES/XRF; perbedaan kartu eksperimen vs kartu terhitung (calculated).</p>
  <h4>Definisi &amp; notasi</h4><p>PDF (Powder Diffraction File) yang dikelola ICDD merupakan referensi baku internasional pola difraksi bahan kristalin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur filter wajib: masukkan unsur utama hasil OES/XRF (misalnya Fe, Cr, Ni, C) → aktifkan filter kualitas tinggi → cocokkan seluruh puncak tersisa (residual peaks) untuk mencari fasa minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa filter kimiawi, pola BCC baja karbon sangat mirip dengan beberapa paduan Nb atau Ta; mengaktifkan filter elemen Fe/Cr/C/Mn langsung mempersempit kandidat dari ribuan menjadi kurang dari 10 kartu relevan. Latihan: mengapa kita tetap perlu menyertakan unsur O bila menguji sampel berkerak tipis di permukaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menyediakan salinan kartu hak cipta ICDD/COD di dalam buku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi langsung antara analisis kimia (Bab 2–9) dan XRD (Bab 10–12).</p>
  <h4>Kesalahan umum</h4><p>Menerima kartu fasa berbasis unsur beracun/langka (seperti uranium atau rhodium) dalam sampel baja konstruksi karena lupa menyalakan filter kimia.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan Puncak Tumpang Tindih pada Paduan Multifasa</h3></summary>
  <p><strong>Catatan:</strong> Strategi mengurai puncak ferit, martensit, austenit, dan karbida yang berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda-tanda puncak tumpang tindih (overlap) dan memisahkan kontribusi fasa penyusunnya pada difraktogram baja.</p>
  <h4>Poin bahasan</h4><p>Kedekatan puncak martensit BCT dengan ferit BCC (asimetri atau pelebaran puncak); tumpang tindih karbida Cr23C6/Fe3C dengan puncak utama matriks; teknik dekonvolusi puncak (fitting fungsi pseudo-Voigt) dan pemilihan puncak terisolasi di sudut 2θ lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak terisolasi (unoverlapped peak) adalah refleksi yang tidak bersinggungan dengan garis fasa lain, misalnya puncak (200) atau (220) austenit γ dalam baja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada martensit BCT, pemisahan pasangan puncak (200)/(002) bergantung pada rasio tetragonalitas c/a ≈ 1 + 0,045 × (%C), yang membesar tajam seiring kenaikan kadar karbon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 0,60% C hasil quench, rasio c/a ≈ 1,027 sehingga puncak (200) terpecah menjadi dua bahu asimetris — petunjuk kuat keberadaan martensit segar dibanding ferit lunak. Latihan: hitung rasio c/a martensit untuk baja 0,20% C dan jelaskan mengapa lebih sulit dipisahkan pada XRD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghalusan Rietveld multi-fasa tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 12.A menuju kuantifikasi fasa Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan puncak asimetris lebar pada baja kuens sebagai satu fasa BCC tunggal tanpa memeriksa kemungkinan BCT/overlap.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); ASTM E975 (2000).</p>
  </details>

  <details>
  <summary><h3>D. Batas Deteksi Fasa Minor (~1–5 wt.%) dan Fasa Amorf</h3></summary>
  <p><strong>Catatan:</strong> Mengapa karbida atau fasa berbahaya berukuran kecil bisa luput dari pengamatan XRD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai batas deteksi tipikal fasa minor pada XRD laboratorium dan mengenali pola hump lebar dari komponen amorf.</p>
  <h4>Poin bahasan</h4><p>Faktor penentu batas deteksi (kesimetrian kisi, perbedaan hamburan atom, lebar puncak, latar belakang); batas deteksi tipikal 1–5 wt.% untuk XRD rutin; ciri fasa amorf/kaca/polimer berupa bukit lebar (broad hump) tanpa puncak tajam; kebutuhan ekstraksi kimia atau TEM/SEM untuk fasa di bawah 1%.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas deteksi fasa adalah fraksi massa terendah di mana puncak terkuat fasa minor masih terangkat melebihi tiga kali simpangan baku derau latar belakang (3σ_bg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio sinyal-terhadap-derau SNR = (I_puncak - I_bg) / √I_bg; puncak dinyatakan terdeteksi secara kualitatif apabila SNR ≥ 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila latar belakang difraktogram memiliki intensitas I_bg = 100 cacah (σ ≈ 10), puncak karbida minor baru bisa dipercaya nyata apabila tingginya melampaui 130 cacah (netto ≥ 30 cacah). Latihan: mengapa fasa karbida batas butir sebanyak 0,3 wt.% pada baja 304 tersensitisasi tidak tampak di XRD rutin?</p>
  <h4>Batas Cakupan</h4><p>Untuk melihat karbida batas butir minor tersebut, arahkan pemeriksaan ke mikroskopi lanjut (Buku 50/51).</p>
  <h4>Keterkaitan</h4><p>Menyambung evaluasi kuantifikasi Bab 13 dan keterbatasan Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'tidak ada karbida sama sekali di dalam baja' semata-mata karena tidak terlihat pada pola XRD laboratorium biasa.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>E. Struktur Dokumentasi Laporan Identifikasi Fasa</h3></summary>
  <p><strong>Catatan:</strong> Standar pelaporan agar pembaca lain dapat memverifikasi dan mengulang identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun isi wajib laporan identifikasi fasa XRD meliputi kondisi instrumen, daftar fasa/kartu PDF, dan batas kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Metadata wajib: jenis anoda tabung &amp; λ, tegangan/arus (kV/mA), step size/dwell time, geometri celah, persiapan permukaan sampel; plot difraktogram dengan label indeks (hkl) tiap fasa; nomor kartu PDF yang dipakai; pernyataan tegas mengenai ketidakpastian deteksi fasa minor.</p>
  <h4>Definisi &amp; notasi</h4><p>Difraktogram teranotasi adalah grafik intensitas terhadap 2θ yang mencantumkan kode fasa, indeks Miller, dan penanda posisi kartu referensi secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa laporan minimum: [Anoda/λ] + [Persiapan permukaan] + [Parameter scan] + [Tabel fasa &amp; nomor PDF] + [Peringatan batas deteksi].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan XRD baja tanpa menyebutkan apakah memakai anoda Cu atau Co membuat pembaca tidak dapat memverifikasi apakah puncak di 52,4° itu ferit BCC (110) atau fasa lain. Latihan: identifikasi tiga item metadata instrumen yang wajib dicantumkan di laporan uji XRD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang format administratif sertifikat ISO 17025 (milik Buku 48).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengarahkan langkah lanjut menuju kuantifikasi fasa di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan tangkapan layar grafik kecil tanpa sumbu 2θ, satuan intensitas, maupun label fasa.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kuantifikasi Fasa: Metode Perbandingan Langsung dan ASTM E975</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan teknik menentukan persentase volume fasa dalam baja dan paduan logam, membedakan perkiraan kasar dari kuantifikasi presisi ASTM E975 serta pengantar Rietveld.</p>

  <details>
  <summary><h3>A. Rasio Intensitas Terintegrasi dan Faktor R_i</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rasio tinggi puncak saja sering salah bila lebar puncak berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode perbandingan langsung (direct comparison method) menggunakan luas area puncak terintegrasi dan faktor refleksi teoretis R_i.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tinggi puncak vs intensitas terintegrasi (luas di bawah kurva); ketergantungan R_i pada faktor struktur F_{hkl}, multiplisitas p, faktor Lorentz-polarisasi, faktor suhu Debye-Waller, dan volume sel satuan; keunggulan metode langsung pada sampel logam padat dua fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>I_{hkl} = (K × R_{hkl} × V_fasa) / (2 μ_l), di mana R_{hkl} adalah faktor refleksi teoretis spesifik untuk bidang (hkl) pada radiasi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk campuran dua fasa α dan γ: V_γ / V_α = (I_γ / R_γ) / (I_α / R_α), dengan kendala V_γ + V_α = 1 (mengabaikan fasa minor seperti karbida).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila luas area puncak austenit I_γ = 300 (R_γ = 150,0) dan ferit/martensit I_α = 1.200 (R_α = 100,0), maka V_γ = 1 / [1 + (1.200/300) × (150/100)] = 1 / 7 ≈ 14,3 vol.%. Latihan: jelaskan mengapa perbandingan tinggi puncak absolut sering meleset saat puncak martensit lebih lebar daripada puncak austenit.</p>
  <h4>Batas Cakupan</h4><p>Rumus dua fasa ini mengasumsikan orientasi butir acak sempurna tanpa tekstur kuat.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 12.C menuju prosedur resmi ASTM E975 pada Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai tinggi maksimum puncak (counts) alih-alih luas terintegrasi untuk menghitung persentase austenit sisa.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); ASTM E975 (2000).</p>
  </details>

  <details>
  <summary><h3>B. Penentuan Austenit Sisa pada Baja (ASTM E975)</h3></summary>
  <p><strong>Catatan:</strong> Standar industri untuk roda gigi, bantalan rol, dan baja perkakas hasil perlakuan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan protokol ASTM E975 untuk menghitung kadar austenit sisa (retained austenite) menggunakan pasangan puncak ferit/martensit dan austenit.</p>
  <h4>Poin bahasan</h4><p>Pasangan refleksi standar untuk radiasi Cr-Kα atau Mo-Kα: α(200), α(211) dan γ(200), γ(220); perataan hasil dari empat kombinasi pasangan puncak untuk meredam variasi statistik; syarat jumlah karbida terpisah bila ada; rentang praktis ~0,5%–30% vol. austenit sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E975 berlaku khusus untuk baja dengan orientasi kristalografi mendekati acak (near random crystallographic orientation).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_γ = [1 / (1 + (I_α / I_γ) × (R_γ / R_α))] × 100%. Rata-rata V_γ dari pasangan γ(200)/α(200), γ(200)/α(211), γ(220)/α(200), dan γ(220)/α(211) menghasilkan angka stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kontrol mutu roda gigi karburisasi, spesifikasi sering membatasi austenit sisa di kisaran 15%–25% agar tetap ulet namun cukup keras; nilai 14,3% pada perhitungan Subbab 13.A menandakan austenit sisa berada sedikit di bawah batas. Latihan: sebutkan dua kesalahan persiapan sampel yang paling sering membuat nilai austenit sisa terbaca palsu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku tanpa koreksi tekstur bila baja telah mengalami pengerolan dingin berat.</p>
  <h4>Keterkaitan</h4><p>Menyambung persiapan electropolishing Bab 11.A dan menjadi studi kasus Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai hanya satu puncak tunggal γ dan satu puncak tunggal α pada baja yang sedikit bertekstur.</p>
  <p><strong>Sumber:</strong> ASTM E975 (2000); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>C. Kuantifikasi Kasar (RIR) versus Kuantifikasi Akurat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan angka skrining cepat perangkat lunak dari laporan tervalidasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan metode Reference Intensity Ratio (RIR) cepat terhadap metode perbandingan langsung/Rietveld tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Asumsi metode RIR berbasis rasio I/I_corundum dari kartu PDF (cepat, semi-kuantitatif, galat sering ±5%–15% absolut); syarat kuantifikasi akurat (persiapan sampel halus, bebas tekstur, koreksi absorpsi mikro, validasi CRM/standar campuran buatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Semi-kuantitatif berarti angka hanya menunjukkan urutan besar proporsi fasa (mayor/minor/trace), bukan fraksi massa presisi kontrak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada metode RIR: W_i = (I_i / RIR_i) / Σ (I_j / RIR_j); sensitivitas tinggi terhadap perbedaan ukuran kristal dan tekstur antara sampel uji dan kartu referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan semi-kuantitatif RIR mungkin menyebut 'Fe 82% / oksida 18%' untuk skrining cepat korosi, sedangkan penentuan austenit sisa kontrak roda gigi wajib memakai ASTM E975 dengan standar verifikasi. Latihan: kapan penggunaan RIR sudah memadai dan kapan dilarang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar akreditasi uji banding antar-laboratorium (Buku 48).</p>
  <h4>Keterkaitan</h4><p>Memperdalam perbandingan kasar vs akurat pada Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka RIR otomatis perangkat lunak hingga dua desimal (misalnya 14,37 wt.%) seolah-olah akurasinya setara analisis kimia.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>D. Gangguan Tekstur dan Ukuran Butir Kasar pada Kuantifikasi</h3></summary>
  <p><strong>Catatan:</strong> Dua penyebab kegagalan terbesar perhitungan fraksi fasa pada logam industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis adanya tekstur kristalografi atau statistik butir buruk (spottiness) sebelum mempercayai hasil kuantifikasi fasa.</p>
  <h4>Poin bahasan</h4><p>Perubahan dramatis rasio intensitas antar puncak satu fasa (misalnya I_{200} &gt;&gt; I_{110}) sebagai tanda orientasi preferen; sampel logam cor berbutir besar (&gt; 50 μm) yang hanya sedikit butirnya memenuhi syarat Bragg; penggunaan rotasi/osilasi sampel selama pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Statistik butir (crystallite statistics) mensyaratkan ribuan butir acak terpapar berkas sinar-X agar intensitas puncak tidak melonjak acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator praktis tekstur: bandingkan rasio I_{200}/I_{110} baja uji terhadap rasio teoretis kartu PDF acak; penyimpangan lebih dari 30%–50% menandakan tekstur signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja hasil pengerolan dingin dapat memperlihatkan puncak (200) jauh lebih tinggi dibanding kondisi acak sehingga pemakaian satu puncak saja bisa memicu kesalahan fraksi fasa lebih dari dua kali lipat. Latihan: sebutkan satu cara perangkat keras (sample spinner/oscillation) untuk memperbaiki statistik butir.</p>
  <h4>Batas Cakupan</h4><p>Analisis peta orientasi kutub tekstur diperdalam pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 13.B dan membuka Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ASTM E975 apa adanya pada kawat baja tarik dingin yang bertekstur serat kuat tanpa memeriksa rasio puncak.</p>
  <p><strong>Sumber:</strong> ASTM E975 (2000); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>E. Pengantar Metode Penghalusan Rietveld</h3></summary>
  <p><strong>Catatan:</strong> Konsep pencocokan kurva profil penuh (whole-pattern fitting) modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan konseptual penghalusan Rietveld dibanding metode puncak tunggal dan parameter kualitas kecocokannya (R_wp, GOF).</p>
  <h4>Poin bahasan</h4><p>Memodelkan seluruh pola difraktogram secara serentak dari struktur kristal (posisi atom, parameter kisi, fraksi fasa, profil instrumen, latar belakang); mengurangi bias puncak tumpang tindih; evaluasi visual kurva selisih (difference plot) serta metrik R_wp dan Goodness of Fit (χ²/GOF).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode Rietveld meminimalkan selisih kuadrat tertimbang antara intensitas terukur Y_obs dan intensitas teoretis Y_calc di seluruh titik 2θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>GOF = R_wp / R_exp, dengan nilai mendekati 1,0–1,5 umumnya menunjukkan kecocokan model memadai (wajib diperiksa bersama plot selisih visual agar bebas bias lokal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sampel kerak korosi pipa yang terdiri dari campuran 4 fasa oksida bertumpang tindih (Fe2O3, Fe3O4, FeOOH, FeS), metode Rietveld jauh lebih andal dibanding integrasi puncak terpisah. Latihan: mengapa nilai GOF = 1,2 saja tidak menjamin model benar tanpa melihat plot selisih?</p>
  <h4>Batas Cakupan</h4><p>Uraian tingkat pengantar; pengoperasian rinci kode GSAS-II/FullProf berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengarahkan analisis lebar profil puncak pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil fraksi fasa Rietveld bernilai negatif atau parameter kisi tak masuk akal hanya demi mengejar nilai R_wp rendah.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pelebaran Puncak, Ukuran Kristalit, dan Regangan Mikro</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara mengekstrak informasi skala sub-mikrometer (ukuran domain koheren dan kepadatan cacat regangan mikro) dari lebar puncak FWHM difraktogram.</p>

  <details>
  <summary><h3>A. Persamaan Scherrer untuk Ukuran Kristalit Koheren</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dimensi domain difraksi koheren dari pelebaran puncak murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran kristalit D menggunakan persamaan Scherrer dan membedakannya secara tegas dari ukuran butir optik/SEM.</p>
  <h4>Poin bahasan</h4><p>Mengapa kristalit berdiameter sangat kecil memperlebar puncak difraksi; perbedaan ukuran kristalit (domain koheren XRD) terhadap ukuran butir metalografi (ASTM E112); syarat wajib memasukkan β dalam satuan radian; faktor bentuk K (~0,9 untuk bola/kubus).</p>
  <h4>Definisi &amp; notasi</h4><p>D = ukuran kristalit koheren rata-rata (nm); β = lebar penuh setengah maksimum (FWHM) neto akibat ukuran (radian); K = konstanta bentuk Scherrer (~0,89–0,94).</p>
  <h4>Rumus &amp; prosedur</h4><p>D = (K λ) / (β cos θ). Pastikan λ dan D dalam satuan seragam (misalnya nm) dan β selalu dikonversi ke radian: β (rad) = β (derajat) × π / 180.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan K = 0,9, λ = 0,15406 nm (Cu-Kα), FWHM neto β = 0,35° (= 0,00611 rad) pada 2θ = 44,67° (θ = 22,34°, cos θ = 0,925), diperoleh D = (0,9 × 0,15406) / (0,00611 × 0,925) ≈ 24,5 nm. Latihan: hitung ulang D jika FWHM neto menyempit menjadi 0,175°.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pengukuran ukuran butir metalografi ASTM E112 (milik Buku 58).</p>
  <h4>Keterkaitan</h4><p>Menggunakan koreksi lebar instrumen dari Bab 11.E dan dilanjutkan ke koreksi Subbab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai β dalam derajat langsung ke persamaan Scherrer tanpa mengonversinya ke radian.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>B. Koreksi Pelebaran Instrumen (Gaussian dan Lorentzian)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lebar asli sampel dari kontribusi celah optik dan ukuran fokus tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar puncak neto β_net dengan mengoreksi lebar terukur β_obs terhadap lebar instrumen β_inst dari standar Si/LaB6.</p>
  <h4>Poin bahasan</h4><p>Pelebaran instrumen dari standar referensi bebas regangan; rumus pengurangan kuadratik untuk profil Gaussian (β_net = √(β_obs² - β_inst²)) vs pengurangan linier untuk profil Lorentzian (β_net = β_obs - β_inst); bahaya galat besar ketika β_obs hampir sama dengan β_inst.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekonvolusi profil memisahkan kontribusi sifat fisik sampel dari batas ketajaman optik goniometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsi profil Gaussian: β_net = sqrt(β_obs² - β_inst²). Jika β_obs = 0,45° dan β_inst = 0,15°, maka β_net = sqrt(0,45² - 0,15²) = 0,424°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila sampel baja teranil sempurna memberi β_obs = 0,16° sedangkan β_inst = 0,15°, maka β_net hanya 0,056° dengan ketidakpastian pengukuran sangat besar sehingga tidak boleh dipercaya sebagai ukuran kristalit presisi. Latihan: hitung β_net dengan asumsi Lorentzian untuk data 0,45° dan 0,15°.</p>
  <h4>Batas Cakupan</h4><p>Profil pseudo-Voigt modern menggabungkan kedua fungsi melalui perangkat lunak fitting profil.</p>
  <h4>Keterkaitan</h4><p>Menggunakan parameter Caglioti dari Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan β_obs mentah tanpa mengurangi β_inst ke dalam persamaan Scherrer sehingga ukuran kristalit tampak jauh lebih kecil dari aslinya.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>C. Plot Williamson-Hall: Memisahkan Ukuran dan Regangan Mikro</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pelebaran puncak yang berasal dari ukuran halus versus dislokasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun plot Williamson-Hall (β cos θ terhadap 4 sin θ) untuk mengekstrak ukuran kristalit D dan regangan mikro ε secara simultan.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan sudut berbeda antara pelebaran ukuran (∝ 1/cos θ) dan pelebaran regangan mikro (∝ tan θ); penggunaan minimal 3–5 puncak refleksi berbeda; interpretasi intersep (Kλ/D) dan kemiringan (ε); batas asumsi isotropi elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan mikro (microstrain, ε) adalah fluktuasi jarak antar bidang lokal akibat dislokasi, cacat titik, atau distorsi larutan padat yang memperlebar puncak tanpa menggeser rata-rata posisinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>β_tot cos θ = (K λ / D) + 4 ε sin θ. Plot y = β_tot cos θ terhadap x = 4 sin θ menghasilkan garis lurus dengan kemiringan = ε dan titik potong sumbu-y = Kλ/D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja hasil pengerolan dingin berat, puncak pada sudut tinggi melebar jauh lebih drastis dibanding sudut rendah sehingga menghasilkan kemiringan plot Williamson-Hall positif besar (regangan mikro/dislokasi tinggi). Latihan: jelaskan arti fisik bila garis plot Williamson-Hall hampir datar mendatar (kemiringan ≈ 0).</p>
  <h4>Batas Cakupan</h4><p>Untuk logam dengan anisotropi elastis kuat (seperti baja dengan banyak dislokasi), model Williamson-Hall termodifikasi memberi hasil lebih presisi.</p>
  <h4>Keterkaitan</h4><p>Memperluas Scherrer (Subbab 14.A) dan membedakan regangan mikro dari tegangan sisa makro pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan Scherrer murni pada sampel logam terdeformasi berat sehingga seluruh pelebaran dislokasi keliru ditafsirkan sebagai ukuran kristalit nano.</p>
  <p><strong>Sumber:</strong> Suryanarayana &amp; Norton (1998); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>D. Batas Keabsahan Scherrer di Atas ~100–200 nm</h3></summary>
  <p><strong>Catatan:</strong> Kapan metode pelebaran puncak XRD kehilangan sensitivitas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas ukuran domain yang masih dapat diukur secara andal oleh persamaan Scherrer.</p>
  <h4>Poin bahasan</h4><p>Mengapa pada kristal berukuran &gt; 100–200 nm kontribusi pelebaran ukuran menjadi lebih kecil daripada pelebaran instrumen standar; sensitivitas ekstrim terhadap galat kecil β_inst; alternatif pengukuran ukuran butir mikroskopis untuk rentang mikrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas resolusi pelebaran terjadi saat nilai β_size mendekati atau lebih kecil dari 10%–20% nilai β_inst.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk D = 200 nm dan Cu-Kα (0,15406 nm) pada cos θ ≈ 0,9, β_size ≈ (0,9 × 0,15406) / (200 × 0,9) = 0,00077 rad ≈ 0,044° — sudah sangat tenggelam dalam lebar instrumen tipikal 0,08°–0,15°.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sampel baja anil memiliki butir aktual 25 μm (25.000 nm); pelebaran puncak XRD tidak mampu membedakan 25 μm dari 2 μm sehingga wajib menggunakan metalografi kuantitatif ASTM E112 (Buku 58). Latihan: hitung besar β_size (derajat) jika D = 500 nm.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran tepat partikel di atas 100 nm menuntut teknik mikroskopi atau difraksi sinkrotron.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 14.A–B dan demarkasi ke Buku 58.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai ukuran kristalit 850 nm dari perhitungan Scherrer XRD laboratorium biasa.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Evaluasi Pengerjaan Dingin dan Pemulihan Anil</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tren pelebaran puncak untuk memantau efektivitas perlakuan panas pelepas tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan penurunan FWHM puncak difraksi sebagai indikator kualitatif pemulihan dislokasi dan rekristalisasi pada baja.</p>
  <h4>Poin bahasan</h4><p>Pelebaran bertahap puncak (211) atau (200) seiring meningkatnya persen reduksi dingin; penyempitan kembali puncak selama proses anil pemulihan (recovery) dan rekristalisasi; aplikasi pemantauan cepat pelunakan atau pengerasan shot peening.</p>
  <h4>Definisi &amp; notasi</h4><p>FWHM sebagai indikator empiris kerapatan dislokasi membantu menilai derajat kerja dingin relatif tanpa memotong sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan relatif: bandingkan nilai FWHM puncak yang sama (misalnya Fe (211)) sebelum dan sesudah perlakuan panas dengan parameter goniometer identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen pegas pasca shot peening memperlihatkan kenaikan signifikan FWHM puncak (211) akibat lapisan dislokasi padat di permukaan; pemanasan berlebih saat servis menurunkan FWHM kembali sebagai tanda pelunakan termal. Latihan: sebutkan dua sifat mekanik yang lazim berubah bersamaan saat FWHM baja turun tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji kekerasan Vickers atau Rockwell standar (milik Buku 53).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka pengukuran pergeseran puncak tegangan sisa makro di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai FWHM dari dua pemindaian berbeda yang memakai bukaan celah divergensi tidak sama.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); SAE HS-784 (2003).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengukuran Regangan Sisa dengan XRD (Metode sin²ψ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teknik non-destruktif standar untuk mengukur tegangan sisa makroskopik di permukaan baja dan komponen mesin berdasarkan pergeseran posisi puncak difraksi.</p>

  <details>
  <summary><h3>A. Dasar Elastisitas dan Pergeseran Puncak Δ2θ</h3></summary>
  <p><strong>Catatan:</strong> Jarak antar bidang kristal d_{hkl} sebagai strain gauge atomik internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana tegangan sisa tarik atau tekan menggeser jarak antar bidang kristal d_{hkl} dan posisi sudut 2θ.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tegangan makro (menggeser posisi puncak) vs regangan mikro (memperlebar puncak); efek rasio Poisson saat permukaan mengalami tegangan tekan (bidang sejajar permukaan memuai); mengapa sudut 2θ tinggi (≥ 130°–155°) memaksimalkan kepekaan pergeseran Δ2θ.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan kisi elastis ε = (d - d_0) / d_0 diukur langsung dari hukum Bragg sebagai Δd / d = -cot θ × Δθ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perubahan regangan Δd/d tetap sebesar 0,001, pergeseran sudut Δ2θ pada 2θ = 156° (tan θ = 4,70) jauh lebih besar dibanding pada 2θ = 45° (tan θ = 0,41).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila suatu permukaan baja mengalami tegangan sisa tekan (compressive residual stress), jarak antar bidang yang sejajar permukaan membesar sementara yang miring menyusut sehingga puncak (211) bergeser seiring kemiringan sudut ψ. Latihan: sebutkan mengapa anoda Cr-Kα (2θ ≈ 156° untuk Fe (211)) sangat disukai untuk pengukuran tegangan sisa baja.</p>
  <h4>Batas Cakupan</h4><p>Metode XRD hanya mengukur tegangan elastis dalam batas luluh, bukan regangan plastis permanen.</p>
  <h4>Keterkaitan</h4><p>Menyambung dasar Bragg Bab 10.B menuju penurunan persamaan sin²ψ pada Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan sisa baja menggunakan puncak (110) di sudut 2θ rendah (~45°) sehingga ketidakpastian sudut melampaui besar sinyal.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); SAE HS-784 (2003).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan dan Perhitungan Metode sin²ψ</h3></summary>
  <p><strong>Catatan:</strong> Metode standar untuk mengukur tegangan sisa permukaan tanpa memerlukan nilai d_0 pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai tegangan sisa σ_φ (tarik atau tekan) dari kemiringan garis plot d terhadap sin²ψ.</p>
  <h4>Poin bahasan</h4><p>Asumsi keadaan tegangan bidang (biaxial plane stress, σ_33 = 0) di lapisan permukaan tipis; pengukuran puncak pada minimal 5–7 sudut kemiringan ψ berbeda; hubungan linier d_ψ vs sin²ψ; tanda positif kemiringan (tegangan tarik) vs negatif (tegangan tekan).</p>
  <h4>Definisi &amp; notasi</h4><p>ψ adalah sudut antara normal permukaan sampel dan normal bidang difraksi (hkl); φ adalah sudut azimuth arah pengukuran tegangan di bidang permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_φ = [E / (1 + ν)] × (1 / d_0) × (∂d_ψ / ∂sin²ψ). Dalam praktik, nilai d_{ψ=0} sering dipakai menggantikan d_0 karena galat relatifnya sangat kecil (&lt; 0,5%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Fe (211) dengan E = 210 GPa (210.000 MPa), ν = 0,29, d_{ψ=0} = 1,1702 Å, dan d_{ψ=45°} = 1,1690 Å (sin²45° = 0,5), maka kemiringan (1,1690 - 1,1702) / (1,1702 × 0,5) = -0,002051; diperoleh σ_φ = [210.000 / 1,29] × (-0,002051) ≈ -334 MPa (tegangan sisa tekan!). Latihan: tafsirkan implikasi umur lelah bila komponen poros memiliki -334 MPa dibanding +334 MPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila terdapat gradien tegangan tajam ekstrem di dalam kedalaman penetrasi atau tekstur kuat (kurva non-linier/ψ-splitting).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Subbab 15.A dan memerlukan konstanta elastis efektif pada Subbab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis lurus paksa pada plot d vs sin²ψ yang melengkung tajam (ψ-splitting akibat tegangan geser permukaan) tanpa investigasi.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); SAE HS-784 (2003).</p>
  </details>

  <details>
  <summary><h3>C. Parameter Elastis Efektif XRD (ASTM E1426)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa modulus elastis kristal spesifik (hkl) berbeda dari modulus bulk tarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perlunya menggunakan X-ray Elastic Constant (XEC) spesifik bidang (hkl) sesuai ASTM E1426 alih-alih modulus Young bulk sembarang.</p>
  <h4>Poin bahasan</h4><p>Anisotropi elastis kristal logam tunggal (misalnya E_{111} vs E_{200} pada baja); prosedur eksperimen uji lentur empat titik (four-point bending) ASTM E1426 untuk menentukan konstanta elastis efektif [(1+ν)/E]_{hkl}; dampak kesalahan konstanta elastis terhadap bias proporsional σ_φ.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta elastis efektif XEC = [(1 + ν) / E]_{hkl} menghubungkan kemiringan kurva regangan bidang tertentu (hkl) terhadap tegangan makro terapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat proporsional σ_φ berbanding lurus dengan galat XEC: jika XEC salah 15%, nilai tegangan sisa σ_φ ikut meleset 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja tahan karat austenitik, penggunaan konstanta elastis bulk biasa pada puncak (220) atau (311) dapat memicu penyimpangan hingga puluhan MPa dibanding nilai hasil kalibrasi ASTM E1426. Latihan: sebutkan mengapa konstanta elastis efektif harus diukur kembali bila kita mengganti puncak dari (211) ke (200).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perhitungan model elastisitas Voigt-Reuss-Kroner secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter E dan ν pada rumus Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai E = 200 GPa dan ν = 0,30 yang sama rata untuk seluruh bidang kristalografi (hkl) pada baja paduan tinggi.</p>
  <p><strong>Sumber:</strong> ASTM E1426; SAE HS-784 (2003).</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Alignment Tegangan Sisa (ASTM E915 &amp; SAE HS-784)</h3></summary>
  <p><strong>Catatan:</strong> Standar uji serbuk besi bebas tegangan untuk membuktikan tidak ada bias mekanis alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji verifikasi nol (zero-stress iron powder test) sesuai ASTM E915 sebelum melaporkan hasil tegangan sisa komponen.</p>
  <h4>Poin bahasan</h4><p>Penggunaan sampel serbuk logam bebas tegangan (misalnya serbuk Fe tersertifikasi); syarat hasil terukur harus berada di dekat nol MPa (biasanya dalam batas ±14 MPa atau ±2 ksi menurut ASTM E915); pedoman praktik lengkap pada buku rujukan SAE HS-784.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ASTM E915 memverifikasi kelurusan mekanis sumbu rotasi ψ terhadap bidang fokus berkas sinar-X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lulus verifikasi: |σ_ukur(serbuk bebas tegangan)| ≤ 14 MPa (sebelum memulai seri pengujian komponen kritis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pengukuran serbuk besi bebas tegangan menghasilkan nilai semu +65 MPa, goniometer mengalami kesalahan alignment sumbu ψ dan seluruh pengukuran komponen di hari itu dinyatakan tidak sah hingga dikalibrasi ulang. Latihan: sebutkan dua gejala mekanis yang bisa menyebabkan pergeseran semu pada uji ASTM E915.</p>
  <h4>Batas Cakupan</h4><p>Uji ini memvalidasi instrumen, bukan menghilangkan kewajiban preparasi permukaan sampel uji.</p>
  <h4>Keterkaitan</h4><p>Setara dengan verifikasi NIST Si/LaB6 (Bab 11.E) khusus untuk tegangan sisa.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pengujian tegangan sisa pada poros industri tanpa pernah melakukan verifikasi ASTM E915 terlebih dahulu.</p>
  <p><strong>Sumber:</strong> ASTM E915; SAE HS-784 (2003).</p>
  </details>

  <details>
  <summary><h3>E. Profil Kedalaman dengan Electropolishing Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap sebaran tegangan tekan/tarik dari permukaan hingga ratusan mikrometer ke dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur pengukuran profil tegangan sisa terhadap kedalaman menggunakan penghilangan lapisan elektrolitik tanpa merusak tegangan asli.</p>
  <h4>Poin bahasan</h4><p>Mengapa penggerindaan mekanis dilarang untuk mengupas lapisan (karena menyuntikkan tegangan tekan baru!); penggunaan electropolishing kimia-listrik untuk melarutkan 20–50 μm per tahap secara dingin; pengukuran tebal terangkat dengan mikrometer; konsep koreksi relaksasi Moore-Evans.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil kedalaman memetakan tegangan sisa σ_φ(z) terhadap jarak z dari permukaan luar (penting pada komponen shot peening, karburisasi, atau lasan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan ketebalan lokal Δz dicatat tiap tahap → ukur ulang σ_φ → terapkan koreksi redistribusi tegangan akibat hilangnya lapisan atas (bila Δz relatif besar dibanding tebal benda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada komponen roda gigi shot peened, permukaan terluar mungkin memiliki -600 MPa, mencapai puncak tekan -800 MPa pada z = 50 μm, lalu melandai mendekati 0 MPa pada z = 250 μm. Latihan: jelaskan mengapa metode pemotongan gergaji atau gerinda tidak boleh dipakai untuk membuat profil kedalaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode mekanis hole-drilling ASTM E837 (di luar lingkup XRD).</p>
  <h4>Keterkaitan</h4><p>Menyambung penetrasi dangkal Cr-Kα Bab 10.E menuju studi kasus roda gigi Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kertas amplas halus untuk mengikis 50 μm lapisan sebelum mengukur tegangan sisa di bawah permukaan.</p>
  <p><strong>Sumber:</strong> SAE HS-784 (2003); Cullity &amp; Stock (2001).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Tekstur Kristalografi Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep orientasi preferen (tekstur) akibat proses manufaktur logam, pembacaan pole figure dasar, serta dampaknya terhadap sifat anisotropik dan uji XRD.</p>

  <details>
  <summary><h3>A. Konsep Orientasi Preferen akibat Pengerolan, Penempaan, dan Cetak</h3></summary>
  <p><strong>Catatan:</strong> Mengapa logam hasil pembentukan industri hampir tidak pernah benar-benar isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan proses terbentuknya tekstur kristalografi selama pembekuan terarah, pengerolan lembaran, penarikan kawat, dan rekristalisasi.</p>
  <h4>Poin bahasan</h4><p>Orientasi acak ideal (serbuk bebas) vs tekstur kuat (arah kristal butir sejajar arah pembentukan); perbedaan sifat mekanik searah pengerolan (RD) vs melintang (TD); tekstur serat pada kawat &lt;111&gt;/&lt;100&gt;; tekstur kolumnar pada cetak aditif 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur kristalografi adalah distribusi orientasi tiga dimensi butir-butir polikristal yang menyimpang secara sistematis dari distribusi acak seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satuan intensitas tekstur dinyatakan dalam MRD (Multiples of Random Distribution); MRD = 1 berarti acak sempurna, sedangkan MRD = 8 berarti kerapatan kutub 8 kali lebih tinggi dari acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat baja karbon tarik dalam (deep drawing) membutuhkan tekstur khusus agar tahan penipisan selama pembentukan bodi mobil tanpa sobek atau membentuk telinga (earing). Latihan: sebutkan satu proses manufaktur yang cenderung menghasilkan tekstur serat simetri aksial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan matematis Orientation Distribution Function (ODF) berbasis harmonik bola.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti gangguan tekstur kuantifikasi fasa pada Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pelat baja hasil pengerolan dingin memiliki distribusi orientasi kristal acak sempurna.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>B. Pengukuran Pole Figure dan Koordinat Tilt–Azimuth (α, β)</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan proyeksi stereografis sebaran satu bidang kristal (hkl) pada seluruh arah sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip akuisisi data pole figure dengan metode refleksi Schulz menggunakan sudut kemiringan α dan rotasi azimuth β.</p>
  <h4>Poin bahasan</h4><p>Mengunci posisi detektor 2θ pada satu puncak fasa (misalnya (110) atau (200)); memutar sampel mengelilingi sumbu β (0°–360°) sambil memiringkan α (0°–70°/80°); batasan defokusasi berkas pada sudut kemiringan α tinggi; koreksi latar belakang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pole figure adalah peta proyeksi stereografis dua dimensi yang memperlihatkan kepadatan normal suatu keluarga bidang {hkl} relatif terhadap sumbu sampel (RD, TD, ND).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan peta: titik pusat peta menyatakan arah normal permukaan (ND, α = 0°); lingkaran tepi luar menyatakan bidang sejajar permukaan (RD/TD).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pole figure (200) baja dengan tekstur kubus ideal {001}&lt;100&gt;, intensitas tinggi (MRD tinggi) tampak tepat di pusat (ND) dan di keempat arah kardinal RD/TD pada tepi peta. Latihan: mengapa metode refleksi Schulz biasanya berhenti di sekitar α = 75°–80°?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pole figure lengkap menggunakan kombinasi transmisi dan refleksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemindaian θ-2θ standar (Bab 10.D) ke domain ruang sudut 3D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan intensitas di tepi luar pole figure (akibat defokusasi) sebagai ketiadaan butir pada arah tersebut.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>C. Interpretasi Tekstur Serat dan Lembaran Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membaca pola cincin konsentris vs bercak lokal pada peta kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola pole figure tekstur acak, tekstur serat (fiber texture), dan tekstur lembaran (sheet texture).</p>
  <h4>Poin bahasan</h4><p>Pola merata seragam (MRD ≈ 1, acak); pola cincin konsentris simetris penuh mengelilingi β (tekstur serat kawat/lapisan tipis PVD); pola bercak/kontur berulang simetri ortotropik (tekstur lembaran rol).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi tekstur lembaran {hkl}&lt;uvw&gt; menyatakan bidang {hkl} sejajar bidang rol (ND) dan arah &lt;uvw&gt; sejajar arah pengerolan (RD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi visual cepat: periksa simetri putar β (penuh = serat; 2-lipat/4-lipat = lembaran) lalu catat nilai MRD maksimum sebagai ukuran kekuatan tekstur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kawat tembaga hasil penarikan dingin, arah &lt;111&gt; cenderung sejajar sumbu kawat sehingga menghasilkan pola cincin konsentris kuat ketika diiris melintang. Latihan: sketsa secara verbal beda penampakan pole figure antara baja anil acak dan kawat tarik dingin.</p>
  <h4>Batas Cakupan</h4><p>Analisis orientasi tiap butir individual berada pada wilayah EBSD di SEM (Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri pole figure (Subbab 16.B) dengan koreksi fasa (Subbab 16.D).</p>
  <h4>Kesalahan umum</h4><p>Membaca peta pole figure tanpa menyertakan label sumbu arah rol (RD) dan arah melintang (TD).</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>D. Koreksi Efek Tekstur dalam Pengujian Fasa XRD</h3></summary>
  <p><strong>Catatan:</strong> Menekan bias orientasi preferen agar kuantifikasi fasa tidak meleset jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan strategi praktis untuk mengurangi kesalahan akibat tekstur saat menghitung fraksi fasa menggunakan XRD.</p>
  <h4>Poin bahasan</h4><p>Menggunakan rata-rata dari banyak pasangan puncak (hkl) seperti dalam ASTM E975; memutar sampel (spinner) selama akuisisi θ–2θ; menggabungkan data dari tiga potongan arah berbeda (RD, TD, ND) jika sampel boleh dipotong; penggunaan model koreksi March-Dollase dalam Rietveld.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aspek anisotropi akibat tekstur yang tidak dikoreksi menjadi salah satu sumber galat terbesar pada pengujian austenit sisa baja lembaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada koreksi perataan arah tiga bidang ortogonal: I_efektif ≈ (I_ND + I_RD + I_TD) / 3 untuk mendekati intensitas serbuk acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pengujian satu permukaan rol baja menghasilkan dugaan 28% austenit sisa namun uji ulang pada irisan melintang TD memberi 11%, ketidakkonsistenan itu membuktikan tekstur kuat sedang merusak pengukuran tunggal. Latihan: sebutkan dua cara non-destruktif untuk mengurangi dampak tekstur selama scan XRD.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi bobot March-Dollase tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran peringatan Bab 13.B dan Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data satu pemindaian θ–2θ pada pelat rol tipis untuk memastikan spesifikasi kontrak austenit sisa tanpa mengecek rasio puncak.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001); ASTM E975 (2000).</p>
  </details>

  <details>
  <summary><h3>E. Penghubung Konseptual: Tekstur Makro XRD versus EBSD</h3></summary>
  <p><strong>Catatan:</strong> Kapan memilih pemetaan XRD dan kapan beralih ke mikroskopi elektron EBSD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan serta batas skala XRD pole figure terhadap EBSD (Buku 51) dalam studi tekstur logam.</p>
  <h4>Poin bahasan</h4><p>XRD pole figure mengukur volume makro jutaan butir (representatif secara statistik untuk lembaran pabrik, cepat, tanpa pemolesan cermin ekstrem); EBSD memetakan orientasi spasial tiap butir individual dan batas butir (resolusi sub-mikrometer, area kecil, persiapan permukaan lebih rumit).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur makro (bulk texture) mencerminkan rata-rata seluruh volume sampel, sedangkan tekstur mikro (microtexture) mengaitkan orientasi ke lokasi batas butir atau pita geser spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: perlu statistik jutaan butir cepat (XRD pole figure) vs perlu melihat orientasi lokal sekitar retak/las/batas kembar (EBSD di Buku 51).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk verifikasi kualitas pelat lembaran baja produksi pabrik seluas beberapa sentimeter, XRD pole figure jauh lebih representatif daripada satu bingkai EBSD seluas 100 × 100 μm². Latihan: pilih metode tekstur paling tepat untuk menganalisis orientasi butir tepat di dekat ujung retak lelah.</p>
  <h4>Batas Cakupan</h4><p>Detail operasi detektor EBSD dan indeksasi pola Kikuchi tetap milik Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menutup blok XRD (Bab 10–16) dengan batas tegas terhadap Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu peta EBSD area sangat kecil untuk mengklaim tekstur makro seluruh batang tempa besar.</p>
  <p><strong>Sumber:</strong> Cullity &amp; Stock (2001).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Keterbatasan, Sumber Galat, dan Kualifikasi Kuantifikasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit secara jujur batas penerapan keempat teknik (sampel larutan, ekstrapolasi kalibrasi, segregasi lokal, serta pembedaan angka skrining kasar vs akurat).</p>

  <details>
  <summary><h3>A. Pembatasan Jenis Sampel: Padat versus Larutan Cair</h3></summary>
  <p><strong>Catatan:</strong> Mengapa OES spark dan XRD standar tidak menerima sampel larutan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis fisik sampel (padat, serbuk, serutan, larutan cair) yang valid atau tidak valid untuk OES spark, XRF handheld, LECO, dan XRD.</p>
  <h4>Poin bahasan</h4><p>OES spark (khusus logam padat konduktif); XRF handheld (padat, serbuk kering dalam cawan khusus, kadang cairan dengan aksesoris khusus mode terbatas); LECO (padat/serutan/serbuk logam kering dalam krusibel); XRD Bragg-Brentano (padat datar atau serbuk kristalin; larutan cair hanya memberi halo amorf air).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi preparasi mungkin diperlukan (misalnya peleburan ulang serutan menjadi kancing padat untuk OES spark) atau pengalihan metode ke ICP-OES/AAS untuk larutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks validasi bentuk fisik: cocokkan [Padat pejal / Serutan / Serbuk / Larutan] sebelum menerbitkan perintah kerja pengujian laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila klien mengirim sampel cairan elektrolit atau pelumas terpakai untuk diuji di OES spark baja, laboratorium wajib menolak dan mengalihkannya ke ICP-OES atau XRF mode cairan khusus. Latihan: tentukan apakah serbuk oksida korosi hasil kerokan pipa dapat diuji menggunakan OES spark.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas operasi instrumen analisis larutan seperti ICP-MS atau AAS.</p>
  <h4>Keterkaitan</h4><p>Merangkum pembatasan sampel dari Bab 2.E, Bab 8.C, dan Bab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sampel oksida non-konduktif atau cairan ke dalam ruang spark stand argon OES logam.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018); Jenkins &amp; Winefordner (1999).</p>
  </details>

  <details>
  <summary><h3>B. Jebakan Kalibrasi di Luar Rentang CRM dan Salah Matriks</h3></summary>
  <p><strong>Catatan:</strong> Sumber galat sistematis terbesar saat instrumen dipakai untuk paduan asing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi risiko bias besar ketika menggunakan kalibrasi suatu matriks (misalnya baja karbon) untuk menguji matriks berbeda (baja paduan tinggi atau non-ferro).</p>
  <h4>Poin bahasan</h4><p>Perbedaan fisika eksitasi plasma dan serapan foton antar matriks (Fe vs Ni vs Al vs Cu); bahaya ekstrapolasi di luar CRM tertinggi/terendah; pentingnya memeriksa flag 'out of range' pada perangkat lunak OES dan XRF.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias matriks adalah penyimpangan konsisten hasil terukur akibat perbedaan interaksi unsur utama antara standar kalibrasi dan sampel uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keselamatan kalibrasi: setiap angka unsur yang dilaporkan wajib memenuhi c_CRM,min ≤ c_ukur ≤ c_CRM,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjalankan program kalibrasi baja karbon (rentang Cr 0–5%) untuk membaca baja tahan karat duplex 22% Cr menghasilkan error sistematis parah dan bisa salah mengklasifikasikan grade. Latihan: jelaskan mengapa XRF handheld tetap harus memakai mode paduan (alloy mode) yang sesuai seperti Fe-base vs Ni-base vs Ti-base.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan CRM primer oleh lembaga metrologi nasional.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3.D–E dan Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda bintang atau peringatan 'out of calibration range' di lembar cetak hasil OES.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>C. Kontaminasi Silang, Segregasi Lokal, dan Salah Sampling</h3></summary>
  <p><strong>Catatan:</strong> Sehebat apa pun instrumennya, sampel yang tidak representatif pasti menghasilkan data salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana posisi pengambilan sampel pada batang/cor-coran dan kontaminasi preparasi memicu perbedaan angka antar uji.</p>
  <h4>Poin bahasan</h4><p>Perbedaan komposisi inti vs tepi ingot baja akibat segregasi solidifikasi; kontaminasi gerinda SiC (menaikkan Si/C), amplas Al2O3 (Al), sikat baja karbon (Fe di stainless), dan oli bor (C di LECO); pengambilan sampel representatif pada area kegagalan vs area induk sehat.</p>
  <h4>Definisi &amp; notasi</h4><p>Representativitas sampling adalah sejauh mana cuplikan uji kecil mewakili sifat kimia atau fasa rata-rata seluruh komponen yang dinilai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan segregasi: ambil minimal 2–3 pembacaan pada radius/lokasi berbeda dan laporkan rentang min–maks bila sebarannya melebihi ketidakpastian instrumen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada analisis kegagalan poros yang dilas ulang, mengambil sampel kimia tepat di zona logam las (weld metal) akan memberi angka jauh berbeda dari logam induk (base metal) karena pengenceran kawat las. Latihan: sebutkan tiga lokasi berbeda yang harus diuji bila menyelidiki sambungan las bermasalah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan statistik sampling acak lot produksi besar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3.A, Bab 6.B, dan Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengebor sampel serutan LECO dari permukaan terluar yang sudah teroksidasi atau terdekarburisasi tanpa membuang lapisan awal.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); ASTM E1019-18 (2018).</p>
  </details>

  <details>
  <summary><h3>D. Kuantifikasi Kasar (Skrining) versus Kuantifikasi Akurat</h3></summary>
  <p><strong>Catatan:</strong> Memberi label tingkat keandalan yang jujur pada setiap angka di laporan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan keluaran uji OES, XRF handheld, LECO, dan XRD ke dalam kategori kualitatif, semi-kuantitatif (skrining), atau kuantitatif tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Contoh skrining kasar: XRF handheld 3 detik tanpa kolimator, XRD RIR otomatis, OES tanpa check sample; contoh kuantitatif akurat: OES terkalibrasi + type standardization + cek ±2s, LECO ASTM E1019 + koreksi blanko, XRD ASTM E975 bebas tekstur; pentingnya tidak mencampur dua tingkat akurasi dalam satu tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi metrologi menuntut laporan secara eksplisit menandai angka indikatif/semi-kuantitatif agar tidak dipakai untuk keputusan keselamatan kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pelaporan: jika hasil bersifat semi-kuantitatif, batasi angka penting (maks. 2 angka signifikan) dan tambahkan catatan 'indikatif — tidak untuk penerimaan batas ketat'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencantumkan 'Kadar S = 0,0124% (XRF handheld)' adalah keliru secara teknis karena sensitivitas S pada XRF portabel tidak mencapai presisi empat desimal; harus ditulis 'S &lt; batas kuantifikasi XRF — konfirmasi LECO'. Latihan: klasifikasikan tiga kasus pengujian nyata ke kategori skrining vs kuantitatif akurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persyaratan legal sertifikasi produk ekspor.</p>
  <h4>Keterkaitan</h4><p>Merangkum evaluasi mutu Bab 1.C, 4.D, 6.C, dan 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembacaan skrining cepat di layar lapangan untuk menolak atau menerima klaim hukum sengketa spesifikasi kontrak.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); ASTM E1019-18 (2018); Suryanarayana &amp; Norton (1998).</p>
  </details>

  <details>
  <summary><h3>E. Panduan Pelaporan Ketidakpastian dan Format Angka Penting</h3></summary>
  <p><strong>Catatan:</strong> Standar komunikasi teknis agar pembaca memahami seberapa tajam sebuah pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil analisis kimia dan kristalografi lengkap dengan angka signifikan wajar, satuan konsisten, dan pernyataan ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Aturan pembulatan ketidakpastian diperluas U (umumnya 1–2 angka penting) dan penyelarasan desimal hasil ukur terhadap U; penggunaan satuan konsisten (wt.% vs ppm, vol.%, MPa); mencantumkan standar uji yang digunakan (misalnya ASTM E415-21).</p>
  <h4>Definisi &amp; notasi</h4><p>1 wt.% setara dengan 10.000 ppm (mg/kg); pencampuran satuan tanpa konversi jelas sering memicu kesalahan tafsir 10.000 kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baku: (nilai tengah ± U) satuan (k = 2, tingkat kepercayaan ~95%). Contoh benar: 0,42 ± 0,01 wt.% C; contoh keliru: 0,42318 ± 0,01 wt.% C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tegangan sisa hasil XRD sebaiknya dilaporkan seperti '-334 ± 25 MPa (arah aksial, Fe (211), Cr-Kα, SAE HS-784)' bukan '-334,18 MPa'. Latihan: rapikan angka hasil '14,28571% ± 1,8% vol. austenit sisa' sesuai kaidah pembulatan metrologi.</p>
  <h4>Batas Cakupan</h4><p>Untuk audit lengkap sistem manajemen mutu dan ketertelusuran sertifikat, rujuk Buku 48.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menyiapkan kerangka pemilihan akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan komputer mencetak 5–6 angka desimal mentah pada laporan akhir tanpa membandingkannya terhadap ketidakpastian alat.</p>
  <p><strong>Sumber:</strong> ASTM E415-21 (2021); SAE HS-784 (2003).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Pemilihan Metode Terpadu dari Tujuan ke Keputusan Uji</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum matriks keputusan lintas metode (OES, XRF, LECO, XRD) melalui tiga studi kasus terapan dan menghubungkannya ke investigasi kegagalan di Buku 56–59.</p>

  <details>
  <summary><h3>A. Matriks Keputusan Pemilihan OES, XRF, LECO, dan XRD</h3></summary>
  <p><strong>Catatan:</strong> Alat bantu praktis satu halaman bagi insinyur laboratorium maupun inspeksi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi instrumen pengujian paling efisien, hemat biaya, dan akurat berdasarkan pertanyaan teknis yang diajukan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lintas 6 kriteria: informasi utama (unsur/gas/fasa/tegangan), portabilitas, tingkat destruktif, akurasi unsur ringan (C/S/N/O), syarat bentuk sampel, dan kecepatan; panduan urutan pengujian (non-destruktif dulu sebelum destruktif).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi pengujian bertahap (tiered testing) mendahulukan metode cepat non-destruktif (XRF/XRD) sebelum memotong spesimen untuk metode destruktif (OES/LECO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan urutan: [1. Inspeksi lapangan XRF] → [2. Pemindaian fasa/tegangan XRD jika perlu] → [3. OES spark pada kupon datar] → [4. LECO pada serutan untuk C/S/N/O kritis].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu kasus patah poros berharga, memotong sampel langsung untuk LECO sebelum melakukan uji non-destruktif XRD tegangan sisa akan menghilangkan bukti tegangan sisa di dekat lokasi patah. Latihan: susun urutan pengujian untuk komponen katup impor yang dicurigai salah grade dan salah perlakuan panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan uji NDT fisik (Buku 49) atau uji mekanik (Buku 53–54).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh isi Bab 1–17 sebelum masuk ke tiga studi kasus (Subbab 18.B–D).</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan seluruh paket uji (OES+XRF+LECO+XRD) tanpa menentukan terlebih dahulu pertanyaan teknik yang ingin dijawab.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); ASTM E415-21 (2021); ASTM E1019-18 (2018); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 1: Verifikasi Campuran Pipa Paduan di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan PMI XRF cepat dengan konfirmasi laboratorium untuk insiden mix-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana inspeksi lapangan dan konfirmasi laboratorium untuk menangani dugaan tertukarnya pipa baja karbon, P22, dan P5.</p>
  <h4>Poin bahasan</h4><p>Latar belakang dugaan mix-up di jalur pipa panas kilang; penggunaan XRF handheld API RP 578 untuk skrining 100% sambungan setelah pengupasan cat; pemisahan cepat baja karbon vs P22 (2,25Cr-1Mo) vs P5 (5Cr-0,5Mo); pengiriman satu sampel curah bermasalah ke OES/LECO guna memastikan nilai karbon dan unsur residu.</p>
  <h4>Definisi &amp; notasi</h4><p>Segregasi lot lapangan memisahkan komponen terkonfirmasi salah agar diberi tanda jelas (karantina) dan tidak terpasang ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: periksa verifikasi koin 316 → bersihkan permukaan → uji XRF 15–30 detik → jika Cr/Mo di luar toleransi grade, tandai merah &amp; kirim kupon untuk konfirmasi ASTM E415-21.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 120 sambungan pipa P22 yang diperiksa, 118 sambungan terbaca ~2,1%–2,4% Cr dan ~0,9%–1,1% Mo (lulus), sementara 2 sambungan terbaca 0,08% Cr dan 0,01% Mo (langsung diisolasi sebagai baja karbon salah pasang). Latihan: sebutkan mengapa karbon ekuivalen (CE) tetap harus diuji di laboratorium sebelum pengelasan pengganti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur perbaikan las atau verifikasi MTC (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh prinsip Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil uji acak 10% pada jalur pipa berisiko tinggi tempat dugaan mix-up sudah muncul.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); ASTM E415-21 (2021).</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 2: Audit Karbon Baja 316L dan Indikasi Korosi Las</h3></summary>
  <p><strong>Catatan:</strong> Sinergi XRF, OES, LECO, dan catatan batas ke mikroskopi untuk masalah korosi batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan investigasi kimia ketika sambungan las pipa yang diklaim 316L mengalami korosi cepat di daerah terpengaruh panas (HAZ).</p>
  <h4>Poin bahasan</h4><p>Mengapa XRF handheld gagal mendeteksi masalah (Cr/Ni/Mo tetap tampak seperti 316L!); pengujian OES spark (ASTM E1086-22) sebagai indikasi awal; uji konfirmasi rujukan LECO (ASTM E1019-18) untuk membuktikan kadar karbon aktual melampaui 0,030% (ternyata 0,062% C — baja 316 biasa!); arah rujukan lanjut ke metalografi/SEM untuk membuktikan presipitasi karbida.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitisasi baja tahan karat austenitik terjadi akibat terbentuknya karbida kromium di batas butir pada rentang suhu las (~500–800 °C) bila kadar karbon tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi guard band: bila C_LECO = 0,062 ± 0,002 wt.% sementara syarat 316L adalah ≤ 0,030 wt.%, penyimpangan melebihi dua kali lipat batas spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi kasus ini memperlihatkan bagaimana ketergantungan pada laporan PMI XRF saja meloloskan pipa 316 ke jalur 316L dan memicu biaya penggantian jauh lebih tinggi daripada biaya satu kali uji LECO. Latihan: sebutkan mengapa sampel serutan LECO harus dicuci aseton tiga kali sebelum pengujian kasus sengketa ini.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian visual karbida batas butir diserahkan ke metalografi (Buku 50) dan SEM-EDS (Buku 51).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh prinsip Bab 3.E, Bab 8, dan Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim pemasok hanya berdasarkan pembacaan Cr/Ni/Mo XRF untuk sengketa kadar karbon 316L.</p>
  <p><strong>Sumber:</strong> ASTM E1019-18 (2018); ASTM E1086-22 (2022).</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 3: Kegagalan Roda Gigi akibat Austenit Sisa dan Tegangan Sisa</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana XRD memecahkan masalah kegagalan ketika seluruh hasil kimia sudah sesuai spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara memadukan XRD kuantifikasi austenit sisa (ASTM E975) dan profil tegangan sisa sin²ψ (SAE HS-784) dalam investigasi roda gigi retak dini.</p>
  <h4>Poin bahasan</h4><p>Komposisi kimia baja karburisasi lolos uji OES dan LECO sepenuhnya; inspeksi XRD pada gigi yang belum retak mengungkap austenit sisa tinggi (38 vol.%) atau tegangan sisa tarik berbahaya (+250 MPa) akibat kesalahan penggerindaan gigi (grinding burn); perbandingan dengan roda gigi normal (18 vol.% austenit sisa, -650 MPa tekan).</p>
  <h4>Definisi &amp; notasi</h4><p>Grinding burn terjadi ketika panas gesek penggerindaan terlalu tinggi sehingga memicu austenitisasi ulang tipis atau pelunakan lokal serta membalik tegangan tekan menjadi tegangan tarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur investigasi: uji OES/LECO (konfirmasi paduan benar) → XRD austenit sisa ASTM E975 (cek kuens/temper) → XRD sin²ψ + profil electropolishing (cek tegangan permukaan vs sub-permukaan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan tegangan sisa dari -650 MPa (tekan) menjadi +250 MPa (tarik) menimbulkan selisih beban rata-rata lokal sebesar 900 MPa yang mempercepat inisiasi retak lelah akar gigi. Latihan: mengapa pengambilan data tegangan sisa harus memakai electropolishing bertahap dan bukan amplas mekanis?</p>
  <h4>Batas Cakupan</h4><p>Analisis morfologi retak patah gigi (beach marks/striations) berada pada ranah fraktografi Buku 52.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh prinsip Bab 13.B dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menutup investigasi kegagalan roda gigi lebih awal dengan kesimpulan 'material sesuai standar' hanya karena komposisi kimia lulus.</p>
  <p><strong>Sumber:</strong> ASTM E975 (2000); SAE HS-784 (2003); Cullity &amp; Stock (2001).</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Akhir Buku 55 dan Transisi ke Buku 56–59</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data kimia dan kristalografi terverifikasi ke dalam keputusan analisis kegagalan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum capaian kompetensi inti Buku 55 dan mengarahkan pembaca menuju metodologi analisis kegagalan sistematis di Buku 56–59.</p>
  <h4>Poin bahasan</h4><p>Lima prinsip emas Buku 55: (1) bedakan pertanyaan unsur kimia vs fasa kristal, (2) pilih alat sesuai batas deteksi dan kondisi fisik sampel, (3) XRF handheld tidak membaca C/N/B sehingga butuh OES/LECO untuk konfirmasi kritis, (4) kuantifikasi XRD peka terhadap tekstur dan persiapan permukaan, (5) selalu laporkan ketidakpastian dan tingkat kualifikasi data. Peta lanjut menuju Buku 56 (<em>Analisis Kegagalan Sistematis</em>), Buku 57 (<em>Studi Kasus Baut, Bantalan, dan Poros</em>), Buku 58 (<em>Metalografi Kuantitatif</em>), dan Buku 59 (<em>Integrasi Laporan Uji ke Keputusan Teknik</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi bukti lintas disiplin menggabungkan kimia (Buku 55), mikroskopi (Buku 50–51), fraktografi (Buku 52), serta uji mekanik (Buku 53–54) dalam satu alur pembuktian akar penyebab (RCA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa penutupan kompetensi: mampu membaca spektrum/difraktogram dasar, memverifikasi rentang ASTM E415/E1086/E1019/E975, menghitung Scherrer dan sin²ψ, serta menyusun alur eskalasi XRF ke laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data lengkap dari Buku 55 ('316 alih-alih 316L', 'austenit sisa 38%', 'tegangan tarik +250 MPa') menjadi bukti objektif inti yang masuk langsung ke diagram sebab-akibat pada Buku 56. Latihan: tuliskan satu paragraf ringkasan rekomendasi pemilihan metode untuk tim kendali mutu pabrik baja baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penyusunan pohon kesalahan (FTA) atau investigasi lapangan skala penuh (milik Buku 56).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 55 dan mengantar ke rangkaian akhir kelompok Pengujian Material dan Analisis Kegagalan (Buku 56–59).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan laporan kimia atau XRD sebagai dokumen terpisah tanpa mengaitkannya dengan mekanisme kegagalan fisik komponen.</p>
  <p><strong>Sumber:</strong> API RP 578 (2023); ASTM E415-21 (2021); ASTM E1019-18 (2018); Cullity &amp; Stock (2001).</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Sumber primer, standar internasional, dan buku teks akademik berikut mendukung uraian teknis, prosedur standar, batas penerapan, dan perhitungan kuantitatif pada seluruh bab cetak biru ini.</p>
<ol>
<li>API RP 578 (Edisi ke-4, 2023). <em>Guidelines for a Material Verification Program (MVP) for New and Existing Assets</em>. American Petroleum Institute.</li>
<li>ASTM E415-21 (2021). <em>Standard Test Method for Analysis of Carbon and Low-Alloy Steel by Spark Atomic Emission Spectrometry</em>. ASTM International.</li>
<li>ASTM E915 (2019). <em>Standard Test Method for Verifying the Alignment of X-Ray Diffraction Instrumentation for Residual Stress Measurement</em>. ASTM International.</li>
<li>ASTM E975 (2000). <em>Standard Practice for X-Ray Determination of Retained Austenite in Steel with Near Random Crystallographic Orientation</em>. ASTM International.</li>
<li>ASTM E1019-18 (2018). <em>Standard Test Methods for Determination of Carbon, Sulfur, Nitrogen, and Oxygen in Steel, Iron, Nickel, and Cobalt Alloys by Various Combustion and Inert Gas Fusion Techniques</em>. ASTM International. DOI: 10.1520/E1019-18.</li>
<li>ASTM E1086-22 (2022). <em>Standard Test Method for Analysis of Austenitic Stainless Steel by Spark Atomic Emission Spectrometry</em>. ASTM International. DOI: 10.1520/E1086-22.</li>
<li>ASTM E1426 (2019). <em>Standard Test Method for Determining the X-Ray Elastic Constants for Use in the Measurement of Residual Stress Using X-Ray Diffraction Techniques</em>. ASTM International.</li>
<li>Cullity, B. D., &amp; Stock, S. R. (2001). <em>Elements of X-Ray Diffraction</em> (Edisi ke-3). Pearson. ISBN: 978-0-201-61091-8.</li>
<li>Jenkins, R., &amp; Winefordner, J. D. (Ed.). (1999). <em>X-Ray Fluorescence Spectrometry</em> (Edisi ke-2). John Wiley &amp; Sons. ISBN: 978-0-471-29942-4.</li>
<li>SAE HS-784 (2003). <em>Residual Stress Measurement by X-Ray Diffraction</em>. SAE International.</li>
<li>Suryanarayana, C., &amp; Norton, M. G. (1998). <em>X-Ray Diffraction: A Practical Approach</em>. Springer Science &amp; Business Media. ISBN: 978-0-306-45744-9.</li>
</ol>
</details>
