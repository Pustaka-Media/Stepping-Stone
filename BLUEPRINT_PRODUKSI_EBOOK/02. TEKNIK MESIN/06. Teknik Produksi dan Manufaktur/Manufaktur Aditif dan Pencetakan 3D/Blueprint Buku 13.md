<h1>Resin Cair dan Cahaya: SLA dan DLP</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Stereolithography (SLA) dan digital light processing (DLP): prinsip photopolymerization; jenis resin (standar, tough, castable, dental/biocompatible sekilas); parameter proses (layer thickness, exposure time, orientation); post-cure; masalah umum (cup, peeling failure); aplikasi (perhiasan, dental, prototype detail). TIDAK membahas kimia fotopolimer mendalam (milik rumpun Polimer, Keramik, dan Komposit di Material dan Metalurgi), tidak membahas sertifikasi perangkat medis (di luar cakupan seri ini), dan tidak membahas proses berbasis cahaya lainnya (milik Buku 16 (Teknik Produksi dan Manufaktur)).</p>


<details>
<summary><h2>Bab 1: Kedudukan Vat Photopolymerization dalam Manufaktur Aditif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi stereolithography (SLA) dan digital light processing (DLP) dalam tujuh kategori proses ISO/ASTM 52900:2021 serta membandingkannya dengan proses berbasis filamen.</p>
  <details>
  <summary><h3>A. Klasifikasi Vat Photopolymerization Menurut ISO/ASTM 52900:2021</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi resmi vat photopolymerization (VPP) dan pembedaannya dari enam kategori manufaktur aditif lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan SLA dan DLP secara tepat dalam taksonomi ISO/ASTM 52900:2021 beserta karakteristik proses single-step.</p>
  <h4>Poin bahasan</h4><p>Definisi resmi VPP menurut ISO/ASTM 52900:2021 [S1]; tujuh kategori proses AM (BJT, DED, MEX, MJT, PBF, SHL, VPP); pembedaan pengerasan cairan fotopolimer selektif terhadap ekstrusi termoplastik (MEX); subkategori berbasis laser dan proyeksi masker.</p>
  <h4>Definisi &amp; notasi</h4><p>VPP (Vat Photopolymerization); SLA (Stereolithography); DLP (Digital Light Processing); MEX (Material Extrusion); single-step AM process.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis proses AM dengan matriks 3 kolom: (1) wujud bahan baku (resin cair vs filamen), (2) sumber energi (UV terarah/proyeksi vs panas nosel), (3) mekanisme konsolidasi (fotopolimerisasi vs pendinginan lelehan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetak model gigi presisi beresolusi 50 mikrometer diklasifikasikan sebagai VPP [S1]. Latihan: kelompokkan 6 mesin industri (Form 3+, Prusa MK4, Carbon M2, Markforged Mark Two, EOS P396, HP MJF 5200) ke kategori ISO/ASTM 52900:2021.</p>
  <h4>Batas Cakupan</h4><p>Membahas taksonomi proses VPP tingkat sistem; tidak membahas kimia monomer mendalam atau proses MJT/PBF (milik Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual untuk seluruh bab teknis VPP serta prasyarat Bab 2 (kurva kerja Jacobs).</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua printer resin desktop sebagai 'laser SLA' padahal sebagian besar memakai layar LCD/mask-LED.</p>
  </details>
  <details>
  <summary><h3>B. Evolusi Sejarah dan Arsitektur Top-Down vs Bottom-Up</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konfigurasi tangki top-down industri dengan bottom-up (inverted) desktop dan dampaknya pada gaya mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur top-down dan bottom-up dari aspek volume resin, presisi Z, dan kebutuhan film pelepas.</p>
  <h4>Poin bahasan</h4><p>Prinsip SLA top-down (platform turun ke dalam tangki, recoater meratakan lapisan); prinsip bottom-up (platform naik dari film FEP/nFEP); keunggulan volume resin kecil pada bottom-up; tantangan peel force pada inverted VPP [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Top-down VPP; Bottom-up (inverted) VPP; FEP (Fluorinated Ethylene Propylene); recoater blade; peel force $F_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan arsitektur: (1) volume cetak besar & komponen berat tanpa peel force → top-down; (2) laboratorium/desktop & resin biaya tinggi dengan volume tangki minimal → bottom-up.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin industri besar (volume 500 mm kubik) memakai top-down agar bagian 8 kg tidak terlepas akibat gravitasi. Latihan: evaluasi 3 keuntungan dan 2 risiko mekanis arsitektur bottom-up pada komponen berdinding tipis 1,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak mekanis mesin VPP; analisis gaya pelepasan kuantitatif dibahas rinci di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk Bab 3 (SLA laser), Bab 4 (DLP/MSLA), dan Bab 10 (mekanika peel force).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan film FEP pada sistem bottom-up bersifat kaku sempurna sehingga tidak memengaruhi ketebalan lapisan awal.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kinerja VPP terhadap FFF/FDM dan PBF</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi trade-off resolusi, kekasaran permukaan, sifat mekanik isotropik, dan biaya total per bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih VPP atau proses pembanding berdasarkan toleransi dimensi, kehalusan permukaan, dan beban mekanik.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan ($R_a$) VPP 0,5–2 mikrometer vs FFF 10–30 mikrometer [S2]; isotropi ikatan kimia antar-lapisan VPP; keterbatasan ketahanan UV/termal resin standar; perbandingan biaya resin vs filamen.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_a$ (kekasaran permukaan rata-rata, $\mu$m); derajat isotropi; HDT (Heat Deflection Temperature, °C); biaya unit per $\text{cm}^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan multi-kriteria terbobot: skor = $\sum w_i s_i$ dengan bobot contoh $w_{\text{detail}}=0,35$, $w_{\text{kekuatan}}=0,25$, $w_{\text{biaya}}=0,20$, $w_{\text{kecepatan}}=0,20$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing optik berdetail 0,15 mm memperoleh skor VPP lebih tinggi dibanding FFF meskipun biaya bahan 2,5 kali lipat. Latihan: hitung skor terbobot untuk braket beban statis luar ruang berhadapan dengan paparan matahari.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas detail parameter slicing FFF atau sintering serbuk PBF.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan pemilihan proses Bab 1 dengan pemilihan jenis resin di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih SLA/DLP untuk aplikasi luar ruang jangka panjang tanpa mempertimbangkan degradasi UV dan penuaan termal resin.</p>
  </details>
  <details>
  <summary><h3>D. Alur Kerja Ujung-ke-Ujung Produksi VPP</h3></summary>
  <p><strong>Catatan:</strong> Merinci rantai nilai dari model CAD, slicing, pencetakan, pencucian, post-curing, hingga inspeksi mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh tahap kerja VPP beserta titik kontrol mutu dan estimasi alokasi waktu tiap tahap.</p>
  <h4>Poin bahasan</h4><p>Tujuh tahap baku: CAD/STL → slicing & support → persiapan tangki/resin → cetak → drain & washing (IPA/pelarut) → pelepasan support & post-curing UV → inspeksi dimensi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Green state (komponen pasca-cetak belum full-cure); fully cured state; bottleneck waktu pasca-pemrosesan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan waktu siklus total: $T_{\text{total}} = T_{\text{prep}} + T_{\text{cetak}} + T_{\text{cuci}} + T_{\text{cure}} + T_{\text{finish}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan setinggi 30 mm (600 lapisan) memerlukan 89,5 menit cetak plus 10 menit cuci, 30 menit post-cure, dan 15 menit prep/finish = 144,5 menit total. Latihan: identifikasi tahap bottleneck jika ukuran batch naik menjadi 12 komponen identik.</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum alur kerja; rincian washing dibahas di Bab 13 dan post-curing di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta jalan navigasi untuk Bab 6 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas produksi hanya dari durasi cetak mesin dan mengabaikan waktu cuci, kering, dan post-cure.</p>
  </details>
  <details>
  <summary><h3>E. Terminologi Industri, Standar Uji, dan Batas Seri</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan konvensi istilah VPP, standar acuan ISO/ASTM, serta memetakan batas cakupan terhadap buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan spesifikasi teknis lembar data resin dan batas cakupan seri dengan akurat.</p>
  <h4>Poin bahasan</h4><p>Istilah kunci VPP dalam ISO/ASTM 52900:2021 [S1]; peran ASTM D638-22 untuk uji tarik plastik/resin [S5]; kajian antar-laboratorium NIST untuk kurva kerja [S4]; batas tegas terhadap kimia polimer dan sertifikasi medis.</p>
  <h4>Definisi &amp; notasi</h4><p>TDS (Technical Data Sheet); SDS (Safety Data Sheet); $D_p$ (penetration depth); $E_c$ (critical exposure); ISO/ASTM 52900:2021.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa verifikasi TDS: (1) pastikan nilai modulus/tensile mencantumkan kondisi green vs post-cured, (2) cek metode uji (ASTM D638 Tipe I/IV atau ISO 527), (3) cek panjang gelombang cure (385 nm atau 405 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TDS resin tough menyatakan kekuatan tarik 55 MPa hanya setelah post-cure 60 menit pada 60 °C [S5]. Latihan: bandingkan dua TDS resin berbeda untuk menemukan parameter uji yang tidak sepadan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas regulasi FDA/MDR sertifikasi perangkat medis atau sintesis resin fotopolimer.</p>
  <h4>Keterkaitan</h4><p>Menjadi kamus kerja bersama untuk seluruh Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka kekuatan tarik dari dua vendor berbeda tanpa mengecek apakah satu nilai diukur pada kondisi green dan satu lagi post-cured.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Cahaya, Fotopolimerisasi, dan Kurva Kerja Jacobs</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas interaksi foton UV dengan resin fotopolimer cair serta menurunkan dan menerapkan kurva kerja Jacobs sebagai fondasi seluruh kalibrasi SLA/DLP.</p>
  <details>
  <summary><h3>A. Spektrum UV, Irradiance, dan Dosis Energi Paparan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan besaran radiometrik utama (panjang gelombang, irradiance, energi paparan) pada sistem 355 nm, 385 nm, dan 405 nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dosis energi cahaya (mJ/cm²) dari nilai irradiance dan durasi paparan dengan satuan konsisten.</p>
  <h4>Poin bahasan</h4><p>Spektrum UV-A/visible-violet (355 nm SLA laser, 385/405 nm DLP/MSLA); perbedaan daya optik (mW), irradiance ($I$, mW/cm²), dan dosis eksposur ($E_0$, mJ/cm²) [S2, S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda$ (nm); $P$ (mW); $I = P/A$ ($\text{mW/cm}^2$); $E_0 = I \cdot t$ ($\text{mJ/cm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi eksposur: $E_0 = I \times t_{\text{exp}}$. Untuk mendapatkan waktu paparan target dari dosis yang dibutuhkan: $t_{\text{exp}} = E_0 / I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada DLP dengan $I = 4,2\text{ mW/cm}^2$, dosis target $E_0 = 20,97\text{ mJ/cm}^2$ memerlukan $t_{\text{exp}} = 20,97 / 4,2 = 4,99\text{ s}$. Latihan: hitung ulang waktu paparan bila lampu LED terdegradasi 20% menjadi $3,36\text{ mW/cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada radiometri optik praktis; tidak membahas teori kuantum transisi elektronik fotoinisiator.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan kurva kerja Jacobs pada Subbab 2.C dan kalibrasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan mW/mm² dengan mW/cm² sehingga terjadi kesalahan faktor 100 kali pada waktu eksposur.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Fotopolimerisasi dan Inhibisi Oksigen (Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep operasional penyerapan foton oleh fotoinisiator, ikatan silang (crosslinking), dan penghambatan oksigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh inhibisi oksigen terhadap permukaan cetak dan ketahanan film pelepas bottom-up.</p>
  <h4>Poin bahasan</h4><p>Tahap operasional inisiasi–propagasi–terminasi secara konseptual [S2]; efek inhibisi oksigen membentuk lapisan tipis tak mengeras (dead zone) di atas jendela permeabel oksigen (prinsip CLIP/DLS); perbedaan resin radikal bebas vs kationik.</p>
  <h4>Definisi &amp; notasi</h4><p>Crosslinking; dead zone ($h_{\text{dead}}$); free-radical photopolymerization; cationic resin; shrinkage volumetrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model ketebalan dead zone konseptual: oksigen berdifusi melalui membran permeabel memutus radikal bebas sehingga polimerisasi tertunda hingga fluks foton melampaui laju inhibisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehadiran oksigen di udara bebas pada sistem top-down dapat membuat permukaan teratas terasa sedikit lengket sebelum post-cure nitrogen/terendam air. Latihan: jelaskan mengapa jendela permeabel oksigen mengurangi gaya tarik pelepasan lapisan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kimia dibatasi pada tingkat fungsional rekayasa; kinetika radikal bebas mendalam berada di rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perilaku sticky surface di Bab 12 dan manfaat media perendaman saat post-cure di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira permukaan lengket pasca-cetak selalu akibat resin kedaluwarsa, padahal bisa disebabkan inhibisi oksigen atau eksposur kurang.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan dan Aplikasi Kurva Kerja Jacobs (Beer-Lambert)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kurva kerja Jacobs dari hukum atenuasi Beer-Lambert dan menjelaskan makna fisik $D_p$ dan $E_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman pengerasan ($C_d$) maupun dosis eksposur ($E_0$) menggunakan persamaan Jacobs.</p>
  <h4>Poin bahasan</h4><p>Atenuasi intensitas eksponensial Beer-Lambert $E(z) = E_0 e^{-z/D_p}$ [S3]; definisi titik gelasi kritis $E(C_d)=E_c$; kemiringan semi-log ($D_p$) dan perpotongan sumbu-x ($E_c$); temuan studi antar-laboratorium NIST 2023 tentang variabilitas pengukuran $D_p$ dan $E_c$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_d$ (mm atau $\mu$m); $D_p$ (depth of penetration, mm); $E_c$ (critical exposure, $\text{mJ/cm}^2$); $E_0$ (incident exposure, $\text{mJ/cm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Jacobs: $C_d = D_p \ln\left(\frac{E_0}{E_c}\right)$, kebalikannya $E_0 = E_c \exp\left(\frac{C_d}{D_p}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk resin dengan $D_p = 0,140\text{ mm}$ dan $E_c = 8,9\text{ mJ/cm}^2$, target $C_d = 0,120\text{ mm}$ memerlukan $E_0 = 8,9 e^{0,120/0,140} = 20,97\text{ mJ/cm}^2$. Latihan: hitung $C_d$ bila eksposur dinaikkan menjadi $30,0\text{ mJ/cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan Beer-Lambert linier ideal tanpa hamburan partikel pengisi (filler/keramik) berat.</p>
  <h4>Keterkaitan</h4><p>Persamaan inti yang dipakai di Bab 3 (eksposur laser), Bab 7 (slicing), dan Bab 8 (pengukuran windowpane).</p>
  <h4>Kesalahan umum</h4><p>Memakai kurva kerja dari datasheet 405 nm untuk mesin berpanjang gelombang 385 nm tanpa kalibrasi ulang.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Overcure (Print-Through) dan Ikatan Antar-Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan kedalaman pengerasan ($C_d$) terhadap ketebalan lapisan ($t_{\text{layer}}$) untuk ikatan kuat vs presisi Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan mengoptimalkan rasio overcure agar tercapai ikatan Z kokoh tanpa menutup rongga mikro.</p>
  <h4>Poin bahasan</h4><p>Overcure ($OC$) = $C_d / t_{\text{layer}}$ [S3]; nilai praktis 1,5–2,5 untuk resin standar; trade-off delaminasi (jika $OC &lt; 1,2$) versus penyumbatan saluran mikro (print-through jika $OC > 3,0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$OC = C_d / t_{\text{layer}}$ (tak berdimensi); $t_{\text{layer}}$ (mm); $\Delta z_{\text{excess}} = C_d - t_{\text{layer}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: tetapkan $t_{\text{layer}}$ (mis. 0,050 mm), tentukan target $C_d = OC \cdot t_{\text{layer}}$ (mis. 0,120 mm untuk $OC = 2,40\times$), lalu hitung $E_0$ lewat Jacobs.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $C_d = 0,120\text{ mm}$ pada $t_{\text{layer}} = 0,050\text{ mm}$, $OC = 2,40\times$ dan penetrasi berlebih ke lapisan bawah sebesar $70\,\mu\text{m}$. Latihan: evaluasi risiko saluran fluida tinggi $100\,\mu\text{m}$ yang menghadap sumbu Z saat $OC = 2,40\times$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas optimasi overcure ekstrem untuk burn-in/bottom layers (dibahas di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada penentuan bottom exposure dan normal exposure di Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan exposure time drastis untuk mengatasi delaminasi tanpa sadar sedang menutup seluruh detail lubang kecil akibat Z-bleed.</p>
  </details>
  <details>
  <summary><h3>E. Efek Termal, Hamburan Cahaya, dan Variabilitas Antar-Lab</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyimpangan kurva kerja nyata akibat suhu resin, partikel pigmen/filler, dan dispersi hasil ukur antar-laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengantisipasi efek viskositas/suhu dan hamburan optik lateral terhadap akurasi fitur mikro.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu resin (20 °C vs 30 °C) pada viskositas dan reaktivitas; hamburan Rayleigh/Mie oleh pigmen putih/keramik menyebabkan pelebaran cure (blooming/bleed); simpangan baku antar-laboratorium pada studi NIST [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu(T)$ (viskositas, mPa·s); $w_{\text{bleed}}$ (pelebaran lateral, $\mu$m); CV (koefisien variasi antar-lab).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kontrol: (1) catat suhu resin saat kalibrasi, (2) laporkan minimal 3 titik eksposur pada plot semi-log, (3) evaluasi $R^2$ regresi linear $\ln E_0$ vs $C_d$ (target $R^2 > 0,98$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi NIST menunjukkan pengukuran $D_p$ dan $E_c$ antar-laboratorium memiliki variasi signifikan akibat perbedaan metode pengukuran tebal film dan keseragaman irradiance [S4]. Latihan: rancang protokol pencatatan suhu dan waktu diam tangki sebelum mencetak batch kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas koreksi optik-proses tingkat pengguna; tidak mengulas simulasi Monte Carlo hamburan foton.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan diagnosis blooming dan kegagalan suhu dingin di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka $D_p$ dan $E_c$ pada satu mesin selalu identik hingga desimal ketiga pada mesin lain dengan merek resin yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Stereolithography (SLA) Berbasis Laser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen optomekanik SLA berbasis pemindaian laser, dinamika kecepatan scan, dan strategi pengisian garis (hatch/contour).</p>
  <details>
  <summary><h3>A. Sumber Laser UV, Galvanometer, dan Lensa F-Theta</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lintasan optik SLA dari dioda laser hingga fokus di permukaan bidang cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi galvanometer, cermin pemindai, dan lensa f-theta dalam menjaga bentuk titik laser.</p>
  <h4>Poin bahasan</h4><p>Laser dioda 405 nm (desktop) vs laser solid-state 355 nm (industri) [S2]; pasangan cermin galvo sumbu X-Y; koreksi distorsi barrel/pincushion oleh lensa f-theta; stabilitas optik dan pencegahan debu.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{laser}}$ (mW); $w_0$ (beam waist radius, $\mu$m); panjang fokus $f$; ukuran spot $d_s = 2 w_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi lintasan optik: periksa kebersihan jendela optik, konfirmasi daya laser aktual dengan sensor UV terkalibrasi, dan evaluasi kebulatan spot di pusat vs sudut bidang cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser $405\text{ nm}$ dengan diameter spot $85\,\mu\text{m}$ memiliki radius pinggang $w_0 = 42,5\,\mu\text{m}$ ($0,0425\text{ mm}$). Latihan: jelaskan mengapa tanpa koreksi f-theta, garis lurus di tepi area cetak akan tampak melengkung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan lensa optik atau elektronika penggerak galvanometer.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan eksposur puncak laser pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menyeka cermin galvanometer dengan tisu kasar atau pelarut agresif sehingga merusak lapisan reflektif UV.</p>
  </details>
  <details>
  <summary><h3>B. Profil Sinar Gaussian dan Eksposur Puncak Pemindaian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dosis energi efektif di pusat lintasan laser Gaussian yang bergerak dengan kecepatan $v_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $E_{\max}$ dari daya laser $P$, radius sinar $w_0$, dan kecepatan pemindaian $v_s$.</p>
  <h4>Poin bahasan</h4><p>Distribusi intensitas Gaussian $I(r) = I_0 e^{-2r^2/w_0^2}$ [S3]; integrasi lintasan sinar bergerak menghasilkan eksposur garis puncak $E_{\max}$ [S3]; hubungan linier terhadap daya dan berbanding terbalik terhadap kecepatan scan.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\max}$ ($\text{mJ/cm}^2$); $P$ (mW); $w_0$ (mm); $v_s$ (mm/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eksposur garis Jacobs: $E_{\max} = \sqrt{\frac{2}{\pi}} \frac{P}{w_0 v_s} \times 100$ (faktor 100 mengonversi $\text{mJ/mm}^2$ ke $\text{mJ/cm}^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P = 250\text{ mW}$, $w_0 = 0,0425\text{ mm}$, $v_s = 500\text{ mm/s}$ menghasilkan $E_{\max} = 0,7979 \times \frac{250}{0,0425 \times 500} \times 100 = 938,69\text{ mJ/cm}^2$ (untuk $P = 25\text{ mW}$ pada $w_0 = 0,0425\text{ mm}$ dan $v_s = 500\text{ mm/s}$, nilai $E_{\max} = 93,87\text{ mJ/cm}^2$). Latihan: verifikasi dimensi satuan $P/(w_0 v_s)$ menggunakan analisis dimensional.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan satuan $E_{\max}$ berlaku untuk berkas laser Gaussian kontinu; tidak memodelkan modulasi pulsa PWM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter mesin SLA dengan kurva kerja Jacobs di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Salah mengonversi mm² ke cm² (faktor 100) sehingga salah memperkirakan daya laser satu sampai dua orde besaran.</p>
  </details>
  <details>
  <summary><h3>C. Hatch Spacing, Border Contour, dan Kedalaman Lebar Garis</h3></summary>
  <p><strong>Catatan:</strong> Mengatur jarak antar-garis scan (hatch spacing) dan kontur tepi agar bagian padat merata tanpa celah cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih hatch spacing berdasarkan lebar garis cured ($L_w$) untuk mencapai konsolidasi merata.</p>
  <h4>Poin bahasan</h4><p>Persamaan lebar garis Jacobs $L_w = w_0 \sqrt{2 C_d / D_p}$ [S3]; perbedaan contour/border pass (presisi tepi) vs hatch fill (area dalam); efek tumpang tindih (overlap) 10–30% antar-garis scan.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_w$ (cure width, $\mu$m); $h_s$ (hatch spacing, $\mu$m); faktor overlap $O_h = 1 - h_s/L_w$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: pilih $h_s \approx 0,75 L_w$ hingga $0,90 L_w$ agar energi kumulatif merata tanpa menimbulkan tegangan susut berlebih akibat pemindaian ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $w_0 = 42,5\,\mu\text{m}$, $C_d = 0,120\text{ mm}$, $D_p = 0,140\text{ mm}$, maka $L_w = 42,5\sqrt{2\times0,120/0,140} = 55,6\,\mu\text{m}$; gunakan $h_s \approx 45\,\mu\text{m}$. Latihan: prediksi cacat permukaan jika $h_s = 1,2 L_w$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan hatch 2D; pola weave/staggered tingkat lanjut dibahas ringkas sebagai referensi.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi penyusutan internal dan presisi dimensi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan hatch spacing terlalu rapat sehingga panas eksotermik terakumulasi dan melengkungkan komponen tipis.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Beam Offset dan Kecepatan Akselerasi Cermin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koreksi offset setengah lebar garis pada kontur luar/lubang serta kompensasi perlambatan di sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perlunya kompensasi beam radius untuk menjaga toleransi lubang dan poros.</p>
  <h4>Poin bahasan</h4><p>Perbedaan radius sinar nominal vs setengah lebar garis cured ($L_w/2$); penumpukan dosis di sudut tajam saat cermin melambat (over-exposure corner); strategi ramp daya/laser delay [S2, S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta_{\text{offset}} = L_w/2$ ($\mu$m); corner dwell time; diameter nominal vs aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompensasi kontur: geser lintasan laser ke dalam sejauh $L_w/2$ pada dinding luar dan ke luar sejauh $L_w/2$ pada lubang dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa beam offset $28\,\mu\text{m}$, lubang nominal 2,000 mm akan menyempit menjadi sekitar 1,944 mm. Latihan: hitung dimensi aktual balok 10,00 mm jika beam offset diabaikan pada kedua sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tuning PID pengontrol galvanometer.</p>
  <h4>Keterkaitan</h4><p>Langsung berdampak pada fit Perakitan di Bab 16 dan toleransi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai scaling X-Y global untuk memperbaiki lubang yang sempit, padahal masalah sebenarnya adalah beam offset konstan.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Optik Berkala dan Peningkatan Produktivitas SLA</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh luas penampang terhadap waktu cetak SLA serta rutinitas perawatan jendela optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan waktu cetak SLA berdasarkan panjang lintasan total dan menguji degradasi daya laser.</p>
  <h4>Poin bahasan</h4><p>SLA bersifat vektor (waktu cetak sebanding dengan total panjang garis/luas area penampang tiap lapisan); perbandingan skala batch 1 vs 10 komponen; perawatan optical window dan debu [S2, S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{path}}$ (mm); $t_{\text{layer,SLA}} = L_{\text{path}}/v_s + t_{\text{recoat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi daya: lakukan uji grid/spot di 5 titik (tengah dan 4 sudut) tiap 100 jam operasi; bersihkan jendela optik sesuai SOP produsen dengan IPA murni dan kain bebas serat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencetak 10 komponen identik pada SLA membutuhkan waktu paparan mendekati 10 kali lipat dibandingkan 1 komponen (berbeda dengan DLP). Latihan: hitung titik impas jumlah komponen per batch antara SLA laser dan DLP untuk luas penampang $400\text{ mm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada produktivitas dan perawatan optik SLA; perbandingan menyeluruh dengan DLP ada di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 (SLA) dengan Bab 4 (DLP/MSLA) untuk pemilihan mesin.</p>
  <h4>Kesalahan umum</h4><p>Memakai printer SLA laser untuk batch massal komponen kecil yang menutupi seluruh bidang cetak ketika DLP jauh lebih cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Digital Light Processing (DLP) dan Varian Mask-LED</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi gambar penuh per lapisan pada sistem DLP (DMD) dan Mask-SLA (MSLA/LCD), mencakup resolusi piksel, distorsi optik, dan anti-aliasing.</p>
  <details>
  <summary><h3>A. Arsitektur DMD, Proyektor UV, dan Perbandingan dengan MSLA</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme cermin mikro DMD (DLP) dari layar LCD masker (MSLA/mSLA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan umur pakai, kontras optik, keseragaman cahaya, dan biaya komponen antara DLP dan MSLA.</p>
  <h4>Poin bahasan</h4><p>Digital Micromirror Device (DMD) pada DLP (pantulan UV 385/405 nm melalui susunan lensa) [S2]; layar monokrom LCD pada MSLA (transmisi LED array kolimasi); efisiensi optik, ketahanan panas, dan umur layar LCD (~2.000 jam).</p>
  <h4>Definisi &amp; notasi</h4><p>DMD (Digital Micromirror Device); MSLA (Masked SLA); rasio kontras optik; lifetime LCD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perbandingan: (1) presisi & stabilitas industri berjam-jam → DLP lensa kaca; (2) volume cetak besar & biaya investasi rendah → MSLA LCD monokrom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: layar LCD monokrom menurunkan waktu paparan 3–4 kali lipat dibanding LCD RGB lama karena transmisi UV jauh lebih tinggi. Latihan: pilih DLP atau MSLA untuk laboratorium dental dengan target 8 jam cetak/hari selama 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas fabrikasi semikonduktor DMD atau LCD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur optik setelah Bab 3 (SLA laser).</p>
  <h4>Kesalahan umum</h4><p>Mengira resolusi 4K/8K di layar LCD otomatis lebih tajam dibanding DLP 1080p tanpa memperhitungkan lebar fisik bidang cetak (pixel pitch).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Pixel Pitch, Ukuran Voxel, dan Resolusi Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran fisik piksel (pixel pitch) pada sumbu X-Y serta kaitannya dengan ukuran area cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pixel pitch dan menilai kelayakan mesin untuk mencetak fitur mikro tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi pixel pitch $p_x = W_{\text{build}}/N_x$, $p_y = D_{\text{build}}/N_y$; dimensi voxel $p_x \times p_y \times t_{\text{layer}}$; dampak zoom optik proyektor DLP [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_x, p_y$ ($\mu$m); $W_{\text{build}}, D_{\text{build}}$ (mm); $N_x, N_y$ (piksel); voxel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $p_x = \frac{W_{\text{build}} \times 1000}{N_x}$ ($\mu$m). Agar dinding vertikal tajam dapat tercetak konsisten, lebar fitur minimal idealnya $\ge 3\text{–}4$ piksel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DLP $1920\times1080$ pada area cetak $96\times54\text{ mm}$ menghasilkan $p_x = 96000/1920 = 50,0\,\mu\text{m}$ dan $p_y = 54000/1080 = 50,0\,\mu\text{m}$. Latihan: hitung pixel pitch MSLA 12K ($11520\times5120$) pada layar $218\times123\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri voxel nominal; efek hamburan lateral dibahas di Bab 2.E dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas toleransi detail CAD di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka '8K' vs '4K' hanya dari jumlah piksel tanpa membagi dengan lebar layar cetak fisik.</p>
  </details>
  <details>
  <summary><h3>C. Keseragaman Irradiance dan Kalibrasi Cahaya Bidang Penuh</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dan mengoreksi ketidakseragaman intensitas cahaya (vignetting/hotspot) di seluruh bidang proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan distribusi irradiance UV menggunakan radiometer di grid 9 titik dan menerapkan masker koreksi.</p>
  <h4>Poin bahasan</h4><p>Ketidakseragaman lensa proyektor (vignetting di tepi) dan susunan LED lensa Fresnel; efek terhadap kegagalan cetak di sudut platform; prosedur flat-field correction / software mask [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\min}, I_{\max}, \bar{I}$ ($\text{mW/cm}^2$); keseragaman $U = 1 - \frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}$ (atau $I_{\min}/I_{\max}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $I$ pada grid $3\times3$ dengan radiometer 405/385 nm; target industri $I_{\min}/I_{\max} \ge 0,85$ agar eksposur tepi dan tengah seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pusat terukur $4,5\text{ mW/cm}^2$ dan sudut $3,6\text{ mW/cm}^2$, rasio $I_{\min}/I_{\max} = 0,80$ sehingga komponen di sudut berisiko under-cured. Latihan: hitung selisih waktu paparan ideal antara pusat dan sudut untuk $E_0 = 20,97\text{ mJ/cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi tingkat sistem; tidak mencakup penggantian rangkaian driver LED internal.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan pelepasan lapisan dan uji kalibrasi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengalibrasi eksposur hanya dengan satu cetakan uji di tengah platform, lalu heran mengapa 4 komponen di sudut gagal menempel.</p>
  </details>
  <details>
  <summary><h3>D. Anti-Aliasing, Image Blur, dan Reduksi Artefak Tangga (Voxels)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan nilai abu-abu (grayscale) piksel tepi untuk menghaluskan efek stair-stepping horizontal pada DLP/MSLA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat anti-aliasing dan blur tanpa mengaburkan tepi tajam mekanis.</p>
  <h4>Poin bahasan</h4><p>Efek tangga akibat diskritisasi piksel kotak; prinsip modulasi intensitas grayscale 8-bit (0–255) pada anti-aliasing; peran image blur (1–2 px) dalam meredam tepi tajam antar-piksel; risiko hilangnya ketajaman huruf mikro [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>AA level (2, 4, 8); grayscale level (0–255); image blur radius (piksel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman praktis: aktifkan AA level 4 + blur 1–2 px untuk bentuk organik (figur, dental), namun matikan atau pakai AA minimal untuk gear/ulir presisi tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva silinder miring 15° dengan pixel pitch $50\,\mu\text{m}$ memperlihatkan garis grid halus tanpa AA; AA level 4 menghaluskan transisi batas. Latihan: jelaskan efek over-exposure pada piksel abu-abu rendah bila resin memiliki $E_c$ sangat rendah.</p>
  <h4>Batas Cakupan</h4><p>Tergantung dukungan format file slicer (.ctb, .goo, .sl1); tidak membahas algoritma grafis shader.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengaturan slicing Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan image blur tinggi (mis. level 6) untuk seluruh geometri termasuk teks timbul 0,3 mm sehingga detail meleleh/kabur.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan Cetak Paralel DLP/MSLA vs Luas Penampang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa waktu cetak DLP/MSLA bergantung pada tinggi Z dan jumlah lapisan, bukan jumlah objek per batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoptimalkan kepadatan nesting di bidang X-Y untuk memaksimalkan keluaran per jam.</p>
  <h4>Poin bahasan</h4><p>Eksposur paralel seluruh lapisan pada DLP/MSLA; waktu total ditentukan oleh tinggi $Z_{\max}$, $t_{\text{layer}}$, waktu paparan, dan durasi angkat-turun; dampak luas penampang terhadap peel force (bukan waktu eksposur) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{build}} = N_{\text{layer}} (t_{\text{exp}} + t_{\text{mech}})$; packing density (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus estimasi: $N_{\text{layer}} = Z_{\max}/t_{\text{layer}}$, lalu $t_{\text{build}} = N_{\text{layer}}(t_{\text{exp}} + t_{\text{lift}} + t_{\text{retract}} + t_{\text{rest}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 600 lapisan ($H=30\text{ mm}$, $t_{\text{layer}}=0,050\text{ mm}$) dengan $t_{\text{exp}}=4,99\text{ s}$ dan $t_{\text{mech}}=3,96\text{ s}$ selesai dalam $89,5\text{ menit}$ baik untuk 1 maupun 15 komponen di platform. Latihan: hitung penghematan waktu per unit bila kapasitas platform meningkat dari 2 menjadi 10 komponen.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh luas penampang total terhadap gaya peel dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup komparasi SLA/DLP dan mengarah ke pemilihan resin di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memenuhi platform rapat-rapat tanpa memeriksa kenaikan peel force total dan aliran drainase resin antar-komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Karakteristik dan Pemilihan Resin Fotopolimer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan kategori resin VPP komersial (standar, tough, durable, castable, dental/biokompatibel sekilas, high-temp, elastis) berdasarkan sifat mekanik dan termalnya.</p>
  <details>
  <summary><h3>A. Resin Standar: Profil Mekanik, Visual, dan Batas Getas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis karakteristik resin standar untuk prototipe visual, maket arsitektur, dan evaluasi bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan resin standar mencukupi dan kapan sifat getasnya menyebabkan kegagalan fungsi.</p>
  <h4>Poin bahasan</h4><p>Kekuatan tarik 40–65 MPa, modulus 2,0–2,8 GPa, elongasi putus rendah 2–6% [S2]; resolusi detail tinggi & stabilitas warna; sensitivitas terhadap benturan dan kelelahan tekuk; referensi uji tarik ASTM D638-22 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_u$ (MPa); $E$ (GPa); $\varepsilon_b$ (elongasi putus, %); HDT (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan resin standar: cocok jika (1) beban mekanik rendah/statis, (2) suhu kerja $&lt; 45\,^{\circ}\text{C}$, (3) tidak ada snap-fit berulang atau ulir bongkar-pasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prototipe casing ponsel estetis dengan dinding 1,5 mm ideal dicetak dengan resin standar abu-abu matte untuk menonjolkan kontur. Latihan: bandingkan risiko patah rapuh pada klip snap-fit berdefleksi 5% jika memakai resin standar ($\varepsilon_b = 3\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada performa rekayasa resin komersial; formulasi kimia monomer tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Acuan pembanding dasar untuk resin rekayasa di Subbab 5.B–5.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai resin standar untuk engsel hidup (living hinge) atau klip perakitan berulang.</p>
  </details>
  <details>
  <summary><h3>B. Resin Tough, Durable, dan Engineering (Pengganti ABS/PP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan resin tough (mirip ABS) dan durable (mirip PP) dari segi ketangguhan impak, elongasi, dan kekakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan resin tough dan durable untuk memilih material casing fungsional, jig, atau snap-fit.</p>
  <h4>Poin bahasan</h4><p>Resin tough: modulus ~1,8–2,5 GPa, elongasi 15–40%, ketahanan impak lebih tinggi; resin durable: modulus rendah ~1,0–1,3 GPa, elongasi 40–60%, koefisien gesek rendah untuk bantalan/snap-fit [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Izod notched impact (J/m); flexural modulus (GPa); elongasi luluh vs putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan fungsional: butuh kekakuan struktural + tahan jatuh → tough; butuh fleksibilitas tekuk berulang + keausan rendah → durable.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jig perakitan pabrik dengan klem tekan membutuhkan resin tough agar tidak retak saat terjatuh dari meja 1 meter. Latihan: evaluasi dua kandidat resin untuk membuat penutup botol dengan ulir dan klip tekan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup komposit serat karbon atau resin pengisi keramik struktural berat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengaturan support lebih kokoh (Bab 9) dan uji tarik (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kecenderungan rayapan (creep) pada resin durable yang menahan beban lentur konstan jangka panjang.</p>
  </details>
  <details>
  <summary><h3>C. Resin Castable (Perhiasan & Pengecoran Logam Investasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat burnout bersih bebas abu (ash-free) pada resin castable untuk proses investment casting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengevaluasi resin castable berdasarkan kadar abu residu dan ekspansi termal [S2].</p>
  <h4>Poin bahasan</h4><p>Resin berbasis lilin (wax-filled) vs resin polimer bersih untuk perhiasan & mahkota logam; kurva pemanasan tungku (burnout ramp); kadar residu abu ($&lt;0,1\%$); masalah retaknya gips investasi akibat ekspansi termal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ash content (%); burnout schedule (°C/menit); thermal expansion; porosity.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi proses cetak-tuang: pastikan jadwal burnout produsen diikuti bertahap (tahan suhu 150–300 °C untuk pelepasan gas, puncak 730–750 °C untuk oksidasi karbon).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cincin filigree dengan ketebalan cakar 0,6 mm dicetak pada lapisan $25\,\mu\text{m}$ menggunakan resin castable agar tidak muncul garis lapisan pada hasil cor emas. Latihan: identifikasi penyebab permukaan cor logam berpori akibat jadwal burnout terlalu cepat.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau aspek cetak dan kompatibilitas resin; metalurgi pengecoran dibahas di bidang Material.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus perhiasan di Bab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Mencampur resin standar atau tough ke dalam tungku investment casting sehingga menghasilkan residu abu tebal dan cacat cor berat.</p>
  </details>
  <details>
  <summary><h3>D. Resin Dental, Biokompatibel (Sekilas), dan High-Temp/Elastis</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran tingkat tinggi mengenai resin dental/model, resin tahan suhu tinggi, dan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali prinsip penggunaan resin khusus serta batas regulasi biokompatibilitas dan suhu kerja.</p>
  <h4>Poin bahasan</h4><p>Sekilas resin model dental (akurasi tinggi, matte) vs resin biokompatibel (membutuhkan alur cuci & cure tervalidasi ketat sesuai IFU produsen); resin high-temp (HDT > 200 °C untuk uji aliran panas/cetakan injeksi kecil); elastomer (Shore A 50–80) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>IFU (Instructions for Use); HDT (@0,45 MPa dan @1,8 MPa); kekerasan Shore A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah keselamatan: setiap resin khusus biokompatibel wajib menggunakan tangki, alat cuci, dan siklus post-cure terpisah sesuai IFU tervalidasi agar tidak terjadi kontaminasi silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan uji injeksi plastik volume pendek (50 tembakan) memerlukan resin high-temp dengan HDT $> 200\,^{\circ}\text{C}$. Latihan: sebutkan 3 perbedaan alur kerja resin model dental biasa dibandingkan resin surgical guide.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas sertifikasi perangkat medis (FDA 510(k)/ISO 10993/MDR) secara mendalam sesuai batas cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk studi kasus dental di Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim komponen tercetak dari resin 'dental model' aman dipakai di dalam rongga mulut pasien tanpa sertifikasi biokompatibilitas.</p>
  </details>
  <details>
  <summary><h3>E. Viskositas, Umur Simpan, dan Penyimpanan Resin</h3></summary>
  <p><strong>Catatan:</strong> Mengelola penyimpanan, pencampuran, dan filtrasi resin agar kualitas cetak konsisten dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan SOP penyimpanan dan pengkondisian resin sebelum pencetakan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh viskositas (mPa·s) terhadap waktu mengalir ulang lapisan; sedimentasi pigmen/filler saat diam; batas umur simpan (12–24 bulan) dan paparan cahaya ruang; penyaringan residu cured menggunakan saringan cat 125–190 mikrometer [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Viskositas dinamik $\eta$ (mPa·s atau cP); mesh filter ($\mu$m); shelf life (bulan).</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP pra-cetak: (1) kocok botol perlahan 1–2 menit lalu diamkan 10–15 menit agar gelembung naik, (2) saring resin bekas gagal cetak melalui saringan $190\,\mu\text{m}$, (3) simpan di wadah kedap UV pada 15–25 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resin high-temp berkadar pengisi keramik tinggi dapat memisah dalam 2 hari di tangki sehingga lapisan awal menjadi lebih lunak jika tidak diaduk. Latihan: susun daftar periksa harian untuk 4 botol resin berbeda di laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Aspek pembuangan limbah kimia dibahas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pelaksanaan cetak stabil pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengocok botol terlalu keras tepat sebelum menuang ke tangki sehingga ribuan gelembung mikro terjebak pada lapisan dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persiapan Model CAD dan Rekayasa Mesh untuk VPP</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan desain khusus VPP: dinding tipis, lubang drainase, pelepasan udara, konversi STL/3MF manifold, dan celah perakitan.</p>
  <details>
  <summary><h3>A. Aturan Ketebalan Dinding Minimum dan Fitur Detail</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas tebal dinding yang didukung maupun tidak didukung (cantilever) pada resin SLA/DLP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi geometri CAD agar tidak melengkung atau patah saat gaya pelepasan lapisan bekerja.</p>
  <h4>Poin bahasan</h4><p>Tebal dinding minimum supported (0,4–0,6 mm) vs unsupported (0,8–1,2 mm) [S2]; diameter pin/tiang minimum; kedalaman teks timbul/tenggelam ($\ge 0,25\text{–}0,4\text{ mm}$); pengaruh panjang bentang terhadap lendutan.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_w$ (ketebalan dinding, mm); rasio aspek kelangsingan $H/d$; radius fillet $r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan desain: tambahkan fillet pada transisi dinding-ke-alas ($r \ge 0,5\text{ mm}$) untuk mengurangi konsentrasi tegangan saat pelepasan lapisan maupun post-curing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding silinder berlubang tebal 0,5 mm sepanjang 40 mm tanpa support cenderung beriak akibat gaya geser resin dan peel force. Latihan: audit model CAD rumah sensor agar semua dinding penahan berketebalan $\ge 1,2\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aturan DFM untuk injeksi plastik atau CNC.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan pixel pitch DLP (Bab 4.B) dan strategi support (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Membuat dinding sangat tipis 0,25 mm pada model arsitektur hanya karena pixel pitch mesin bernilai 50 mikrometer.</p>
  </details>
  <details>
  <summary><h3>B. Pengosongan Model (Hollowing) dan Pengisian Kisi Internal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pengosongan bagian pejal (hollowing) untuk menghemat resin, mengurangi gaya peel, dan meminimalkan eksotermis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketebalan kulit cangkang optimal saat mengosongkan komponen besar.</p>
  <h4>Poin bahasan</h4><p>Keuntungan hollowing: penghematan resin 40–75%, pengurangan luas penampang peel, dan penurunan penyusutan termal [S2]; tebal kulit tipikal 1,5–3,0 mm; perbandingan rongga kosong total vs kisi (infill) internal.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{shell}}$ (mm); volume penghematan $\Delta V / V_0$; drainage volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penghematan: untuk kubus 50 mm ($V_0 = 125\text{ cm}^3$), shell tebal 2,5 mm memiliki volume dalam $45^3 = 91,1\text{ cm}^3$, sehingga menghemat 72,9% resin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: patung miniatur bervolume 140 ml di-hollow dengan dinding 2,0 mm hanya memakai ~45 ml resin. Latihan: tentukan apakah rongga tertutup memerlukan infill internal untuk menopang langit-langit datar.</p>
  <h4>Batas Cakupan</h4><p>Rincian lubang drainase dibahas terpisah pada Subbab 6.C.</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko gagal lepas akibat gaya hisap di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan model dengan software tanpa menambahkan lubang drainase sehingga resin cair terperangkap dan memecahkan dinding beberapa bulan kemudian.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan Lubang Drainase (Drain Holes) dan Ventilasi</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan minimal dua lubang drainase/ventilasi untuk mencegah efek hisap vakum dan memungkinkan pembilasan dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah, ukuran, dan posisi lubang ventilasi paling efektif pada komponen berongga.</p>
  <h4>Poin bahasan</h4><p>Prinsip tekanan hidrostatik dan vakum (minimal 1 lubang dekat platform sebagai ventilasi udara, 1 lubang dekat ujung cetak untuk pembuangan); diameter minimal 2,5–4,0 mm; desain sumbat (plug) cetak terpisah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{drain}}$ (mm); tekanan vakum diferensial $\Delta P$; posisi sumbu Z lubang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penempatan: letakkan minimal dua lubang pada sisi tersembunyi/non-fungsional; pastikan saluran dalam saling terhubung bebas hambatan agar IPA dapat mengalir keluar masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen silinder berongga dengan satu lubang tunggal di atas tetap membentuk suction cup hingga lubang itu tercapai di lapisan ke-400. Latihan: gambar rencana penempatan 3 lubang drainase pada model kotak tertutup bercabang.</p>
  <h4>Batas Cakupan</h4><p>Fisika gaya hisap suction cup dibahas mendalam di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada pencegahan cacat pecah (cracking) akibat resin terperangkap di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya membuat lubang berdiameter 1,0 mm yang tersumbat tegangan permukaan resin kental sehingga cairan gagal keluar saat dicuci.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Perakitan, Celah (Clearance), dan Kompensasi Ulir</h3></summary>
  <p><strong>Catatan:</strong> Merancang celah gerak (clearance) dan profil ulir cetak-langsung yang sesuai dengan penyusutan pasca-cure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan celah antar-komponen pasak/engsel untuk press-fit, slip-fit, dan print-in-place.</p>
  <h4>Poin bahasan</h4><p>Pengaruh penyusutan linier resin (~0,5–2,0%) serta pelebaran cahaya (blooming) pada lubang; nilai awal clearance radial: press-fit 0,05–0,10 mm, slip-fit 0,15–0,25 mm, print-in-place 0,30–0,50 mm [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\text{rad}}$ (celah radial, mm); susut linier $S_L = \frac{L_0 - L_1}{L_0}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kompensasi susut: jika uji balok $L_0 = 50,00\text{ mm}$ menyusut menjadi $L_1 = 49,41\text{ mm}$, maka $S_L = 1,18\%$; faktor skala kompensasi $k = 1 / (1 - 0,0118) = 1,0119$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang poros 6,00 mm untuk bantalan slip-fit diberi kelonggaran nominal $+0,20\text{ mm}$ menjadi 6,20 mm sebelum kalibrasi fine-tuning. Latihan: rancang celah radial engsel print-in-place pada DLP pixel pitch $50\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas standar ulir logam permesinan CNC; hanya penyesuaian geometri cetak resin.</p>
  <h4>Keterkaitan</h4><p>Diuji dan diverifikasi pada Bab 15 (pengukuran toleransi dimensi).</p>
  <h4>Kesalahan umum</h4><p>Merancang dua bagian pasak-lubang dengan dimensi identik 10,00 mm/10,00 mm di CAD dan berharap bisa masuk tanpa amplas.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Mesh STL/3MF: Manifold, Normal, dan Ketelitian Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model mesh bebas lubang (watertight), tanpa normal terbalik, dan memiliki kepadatan segitiga sesuai resolusi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis dan memperbaiki kesalahan mesh sebelum diimpor ke slicer VPP.</p>
  <h4>Poin bahasan</h4><p>Kriteria watertight/manifold; normal segitiga menghadap keluar; batas toleransi chordal deviation (0,01–0,02 mm untuk kurva halus); keunggulan format 3MF dibandingkan STL biner [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Chordal deviation ($\delta$, mm); non-manifold edge; inverted normal; jumlah segitiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist perbaikan mesh: (1) periksa closed shell, (2) satukan/boolean komponen bertumpuk agar tidak terjadi over-cure ganda di area iris, (3) ekspor dengan deviasi tali busur $0,015\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola berdiameter 20 mm yang diekspor kasar dengan chordal deviation 0,2 mm akan memperlihatkan faset poligonal jelas pada resin mengilap. Latihan: perbaiki model STL dengan dua dinding saling memotong (self-intersecting) menggunakan operasi boolean union.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integritas mesh untuk VPP; tidak membahas teknik pemodelan NURBS tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung sebelum parameter slicing Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengimpor file STL hasil pemodelan seni yang berisi banyak cangkang tak tertutup sehingga slicer menghilangkan separuh lapisan secara acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Parameter Proses Slicing pada SLA dan DLP</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci seluruh parameter slicing kritis pada VPP: ketebalan lapisan, burn-in/bottom layers, eksposur normal, lift speed/height, dan waktu diam (rest time).</p>
  <details>
  <summary><h3>A. Pemilihan Ketebalan Lapisan (Layer Thickness) dan Efek Z-Resolution</h3></summary>
  <p><strong>Catatan:</strong> Menilai keseimbangan antara kehalusan permukaan Z, waktu cetak total, dan risiko delaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih layer thickness (25, 50, atau 100 mikrometer) sesuai kebutuhan visual dan efisiensi waktu.</p>
  <h4>Poin bahasan</h4><p>Layer thickness standar: $25\,\mu\text{m}$ (perhiasan/dental detail ultra), $50\,\mu\text{m}$ (seimbang umum), $100\,\mu\text{m}$ (prototipe cepat); hubungan terbalik dengan jumlah lapisan $N$ dan waktu cetak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{layer}}$ ($\mu$m atau mm); $N = H/t_{\text{layer}}$; tinggi puncak-lembah cusp $h_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi waktu relatif: menurunkan $t_{\text{layer}}$ dari $50\,\mu\text{m}$ ke $25\,\mu\text{m}$ menggandakan jumlah lapisan dan menambah waktu cetak sekitar 1,7–1,9 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen setinggi 30 mm memerlukan 1.200 lapisan pada $25\,\mu\text{m}$, 600 lapisan pada $50\,\mu\text{m}$, dan 300 lapisan pada $100\,\mu\text{m}$. Latihan: tentukan pilihan $t_{\text{layer}}$ terbaik untuk prototipe wadah baterai berpermukaan datar vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas variable/adaptive layer height khusus slicer eksperimental.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi dengan $C_d$ dan $OC$ pada kurva Jacobs di Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai layer thickness $25\,\mu\text{m}$ untuk kotak balok lurus vertikal padahal tidak memberikan perbedaan visual dibanding $50\,\mu\text{m}$.</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Bawah (Bottom/Burn-in Layers) dan Lapisan Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur eksposur tinggi lapisan awal untuk daya rekat platform yang andal tanpa merusak alas komponen (elephant's foot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah bottom layer, bottom exposure time, dan transition layers secara terukur.</p>
  <h4>Poin bahasan</h4><p>Tujuan burn-in layers (menembus ketidakrataan level platform dan menempel kuat); rasio eksposur bawah umumnya 6–12 kali normal exposure; fungsi transition layers untuk penurunan eksposur bertahap mencegah delaminasi di perbatasan [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{\text{bot}}$ (umumnya 4–6 lapisan); $t_{\text{bot}}$ (s); $N_{\text{trans}}$ (4–10 lapisan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi linier: mis. $t_{\text{bot}} = 30\text{ s}$, $t_{\text{norm}} = 3,0\text{ s}$, $N_{\text{trans}} = 6$, maka setiap lapisan transisi menurunkan eksposur $\approx 3,86\text{ s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa lapisan transisi, lompatan mendadak dari $30\text{ s}$ ke $3\text{ s}$ menciptakan bidang tegangan geser dan menyebabkan model terlepas tepat di atas raft. Latihan: hitung pengurangan lebar elephant's foot bila bottom exposure diturunkan dari 40 s ke 24 s.</p>
  <h4>Batas Cakupan</h4><p>Penanganan komponen menempel langsung di plat dibahas terpadu dengan desain chamfer kaki di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menentukan keberhasilan adhesi di menit pertama pencetakan (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memasang bottom exposure terlalu tinggi (mis. 90 s) sehingga bagian cetak patah saat dilepas dengan scraper.</p>
  </details>
  <details>
  <summary><h3>C. Eksposur Lapisan Normal dan Margin Keamanan Overcure</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan waktu eksposur normal untuk menyeimbangkan kekuatan support, presisi dimensi, dan pencegahan gagal cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan waktu eksposur normal berdasarkan perubahan ketebalan lapisan atau jenis resin.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan non-linier $t_{\text{norm}}$ terhadap $t_{\text{layer}}$ melalui persamaan Jacobs [S3]; margin keamanan overcure terhadap variasi suhu dan viskositas; dampak under-exposure vs over-exposure pada ujung support tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{norm}}$ (s); $E_0 = I \cdot t_{\text{norm}}$ ($\text{mJ/cm}^2$); margin keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyesuaian dari $t_{\text{layer,1}}$ ke $t_{\text{layer,2}}$: hitung rasio $\exp\left(\frac{OC(t_2 - t_1)}{D_p}\right)$ daripada mengalikan linier dengan $t_2/t_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $D_p = 0,140\text{ mm}$ dan $OC = 2,40$, menggandakan ketebalan dari $0,050\text{ mm}$ ke $0,100\text{ mm}$ menaikkan dosis sebesar $e^{0,120/0,140} = 2,36\times$, bukan sekadar $2,0\times$. Latihan: hitung penyesuaian dosis jika $t_{\text{layer}}$ diturunkan dari $50\,\mu\text{m}$ ke $25\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi empiris dengan print uji kalibrasi diuraikan lengkap di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 2 dengan tabel profil resin di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengubah layer thickness dari 50 menjadi 100 mikrometer tanpa menaikkan eksposur sehingga seluruh lapisan atas tidak menempel.</p>
  </details>
  <details>
  <summary><h3>D. Lift Height, Lift Speed, dan Strategi Dua-Tahap (TSMC)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur jarak dan kecepatan angkat platform agar film pelepas terlepas mulus tanpa memutus tiang support halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi profil angkat dua tahap (Two-Stage Motion Control/TSMC) untuk kecepatan sekaligus keamanan.</p>
  <h4>Poin bahasan</h4><p>Jarak angkat total (lift height 5–8 mm untuk melenturkan dan melepas FEP di tengah tangki); kecepatan tahap pertama lambat (30–60 mm/menit) untuk pelepasan lembut; kecepatan tahap kedua cepat (150–240 mm/menit) untuk menghemat waktu [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{\text{lift,1}}, h_{\text{lift,2}}$ (mm); $v_{\text{lift,1}}, v_{\text{lift,2}}$ (mm/min); $v_{\text{retract}}$ (mm/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan jarak angkat minimum: $h_{\text{lift}} \ge \delta_{\text{FEP,max}} + 2,5\text{ mm}$ (tangki lebih lebar membutuhkan jarak angkat lebih tinggi karena defleksi film lebih besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konfigurasi TSMC ($h_1 = 3\text{ mm}$ @ $45\text{ mm/min}$, $h_2 = 3\text{ mm}$ @ $180\text{ mm/min}$) menurunkan gaya puncak pelepasan sekaligus memangkas waktu gerak 35% dibanding gerak lambat tunggal. Latihan: prediksi risiko jika $h_{\text{lift}}$ diatur hanya 2,5 mm pada tangki lebar 220 mm.</p>
  <h4>Batas Cakupan</h4><p>Mekanika tegangan defleksi film pelepas dibahas kuantitatif di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan waktu siklus keseluruhan pada Bab 4.E dan mencegah putusnya support di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan angkat ke 240 mm/menit langsung dari dasar tangki sehingga semua model tercabut dari ujung support.</p>
  </details>
  <details>
  <summary><h3>E. Waktu Diam (Rest Time / Light-Off Delay) dan Perilaku Viskos</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran waktu tunggu setelah turun (rest time before print) agar resin kental berhenti mengalir sebelum lampu UV menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur waktu diam yang tepat guna mencegah cacat garis lapisan (blooming) pada lapisan awal dan area luas.</p>
  <h4>Poin bahasan</h4><p>Aliran balik resin (squeeze-out) ketika platform turun mendekati film; efek blooming jika UV menyala saat resin masih bergerak; perbedaan waktu rest after lift, after retract (paling penting), dan before cure [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{rest}}$ (s); tekanan squeeze-out film tipis; blooming artefact.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman pengaturan: beri <em>rest after retract</em> 0,5–1,5 s untuk resin encer ($&lt; 250\text{ mPa·s}$) dan 2,0–4,0 s untuk resin kental/keramik atau area penampang luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencetak alas silinder pejal berdiameter 60 mm dengan resin high-temp kental memerlukan <em>rest after retract</em> 3,0 s agar permukaan dinding tidak berserat/berkabut. Latihan: bedakan gejala visual blooming akibat rest time kurang dengan garis Z-wobble mekanis.</p>
  <h4>Batas Cakupan</h4><p>Analisis hidrostatik aliran squeeze-out disajikan secara kualitatif-operasional tanpa menurunkan persamaan Reynolds lengkap.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai mendiagnosis cacat blooming di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>light-off delay</em> total yang terlalu pendek sehingga lampu UV menyala saat motor sumbu Z masih bergetar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kalibrasi Eksposur dan Karakterisasi Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur empiris untuk mengukur kurva kerja resin, menyetel eksposur menggunakan model uji standar, serta mengevaluasi ketepatan dimensi X-Y dan Z.</p>
  <details>
  <summary><h3>A. Leveling Platform Cetak dan Kompensasi Z-Zero</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metode perataan platform cetak agar lapisan awal merata di seluruh luas bidang dan terbebas dari celah miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan leveling platform dengan kertas uji atau langsung di atas film tangki serta menyetel Z-offset dengan presisi.</p>
  <h4>Poin bahasan</h4><p>Metode leveling 4 baut bola-sendi vs pegas; pengujian daya jepit kertas sama rata di 4 sudut; efek Z-offset terlalu rendah (layar retak/elephant's foot) vs terlalu tinggi (delaminasi lapisan pertama) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Z-zero offset (mm); torsi pengencangan baut leveling; kerataan bidang $\Delta z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP leveling: (1) bersihkan tangki atau pakai kertas seragam $0,10\text{ mm}$, (2) kendurkan baut, (3) turunkan platform ke Home, (4) tekan merata di tengah lalu kencangkan baut bersilang, (5) simpan Z=0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan celah $0,15\text{ mm}$ antara sisi kiri dan kanan platform dapat menyebabkan sisi kanan gagal menempel pada ketebalan lapisan $0,050\text{ mm}$. Latihan: susun daftar periksa verifikasi kerataan plat setelah mengganti film FEP baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan kalibrasi sumbu Z mekanis (leadscrew backlash) tingkat pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung sebelum mencetak spesimen uji kalibrasi Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan satu baut pengunci penuh sebelum baut lain disentuh sehingga platform terpelintir miring.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Eksperimental Kurva Kerja (Windowpane Method)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketebalan lapisan resin yang mengeras ($C_d$) pada beberapa variasi dosis eksposur untuk menentukan $D_p$ dan $E_c$ secara nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel data $E_0$–$C_d$, melakukan regresi linear semi-log, dan memvalidasi koefisien determinasi $R^2$.</p>
  <h4>Poin bahasan</h4><p>Prosedur windowpane Jacobs [S3] dan penyempurnaan metrologi dari studi antar-laboratorium NIST 2023 [S4]; penggunaan mikrometer digital dengan gaya sentuh rendah; plot semi-log $C_d$ terhadap $\ln(E_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Slope = $D_p$ (mm); x-intercept = $\ln(E_c)$; koefisien determinasi $R^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Regresi linear: dengan $y_i = C_{d,i}$ dan $x_i = \ln(E_{0,i})$, maka $y = m x + b \Rightarrow D_p = m$ dan $E_c = \exp(-b/m)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari titik uji ($E_0 = 15, 21, 30, 45\text{ mJ/cm}^2$), ukur $C_d$ tiga kali di titik berbeda lalu ambil rata-rata untuk meminimalkan galat mikrometer [S4]. Latihan: hitung $D_p$ dan $E_c$ jika pada $E_0 = 20,97\text{ mJ/cm}^2$ didapat $C_d = 0,120\text{ mm}$ dan pada $41,94\text{ mJ/cm}^2$ didapat $C_d = 0,217\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat fotokolorimetri atau reometer curing real-time (photo-DSC).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi parameter teoretis Bab 2.C menggunakan kondisi resin dan mesin aktual.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tebal film resin tipis yang masih lunak dengan rahang kaliper logam tajam sehingga angka $C_d$ terbaca lebih tipis dari sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kalibrasi Cepat: Exposure Validation Matrix & Cones</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan model uji standar (Validation Matrix, AmeraLabs Town, Cones of Calibration) untuk menentukan eksposur normal praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca indikator visual under-cure dan over-cure pada model uji kalibrasi untuk menetapkan waktu paparan optimal.</p>
  <h4>Poin bahasan</h4><p>Kriteria visual: keseimbangan jumlah pin vs lubang pada Validation Matrix, ketajaman garis tipis AmeraLabs Town, serta keberhasilan/kegagalan kerucut sisi sukses dan sisi gagal pada Cones of Calibration [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pin-to-hole parity; dimensi celah minimum; kekuatan tarik support tip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur iteratif: mulai dari rekomendasi vendor, cetak uji tipis (10–15 menit), lalu ubah waktu eksposur $\pm 0,2\text{ s}$ hingga jumlah pin = jumlah lubang dan support tipis terlepas bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Validation Matrix menunjukkan 12 pin utuh tetapi hanya 9 lubang terbuka, kondisi mesin mengalami over-exposure sehingga eksposur perlu diturunkan sekitar 10%. Latihan: tentukan tindakan koreksi bila kerucut di sisi gagal tetap tersambung sempurna.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi matriks berfokus pada akurasi X-Y cepat; kekuatan mekanik penuh wajib diuji dengan spesimen tarik Bab 15.</p>
  <h4>Keterkaitan</h4><p>Langsung menghasilkan parameter kerja harian untuk Bab 7.C dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menilai eksposur sudah sempurna hanya karena teks timbul terbaca, tanpa memeriksa kesesuaian pin dan lubang mikro.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Skala Dimensi X-Y dan Kompensasi Elephant's Foot</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penyimpangan dimensi sumbu X-Y akibat penyusutan curing dan kompensasi pelebaran dasar akibat burn-in layers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi skala X-Y serta nilai tolerance compensation agar lubang dan poros sesuai CAD.</p>
  <h4>Poin bahasan</h4><p>Uji blok tangga (stepped gauge) di berbagai orientasi; pemisahan galat proporsional (susut linier % pada skala) dari galat konstan (pixel blooming & elephant's foot); fitur bottom tolerance compensation pada slicer [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala $k_x, k_y$; kompensasi offset kontur $\Delta_r$ (mm); Z-compression.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan galat: ukur dua fitur berukuran berbeda ($L_a = 10\text{ mm}$, $L_b = 50\text{ mm}$). Kemiringan regresi memberi faktor skala susut, sedangkan perpotongan sumbu memberi galat offset/blooming.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila balok 50,00 mm tercetak 49,41 mm ($S_L = 1,18\%$), terapkan skala kompensasi $k = 1,0119$ sebelum melakukan offset lubang akhir. Latihan: bedakan gejala elephant's foot dengan Z-compression akibat Z=0 terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran presisi menggunakan CMM/mikrometer dijelaskan di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti rancangan celah perakitan Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel faktor skala X-Y untuk memperbaiki celah 0,2 mm yang hilang akibat elephant's foot di lima lapisan terbawah.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Profil Resin dan Kontrol Drift Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kartu profil resin terstandar dan jadwal rekalibrasi berkala untuk mengantisipasi penuaan lampu UV/layar LCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat log kalibrasi mesin yang melacak drift waktu eksposur akibat degradasi daya optik.</p>
  <h4>Poin bahasan</h4><p>Parameter wajib kartu profil: merek/lot resin, panjang gelombang, suhu ruang, tanggal kalibrasi, $t_{\text{bot}}$, $t_{\text{norm}}$, $t_{\text{lift}}$, $t_{\text{rest}}$, serta catatan film FEP; penurunan daya LED/transmisi LCD seiring jam operasi [S2, S3, S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Lot number; jam operasi layar LCD; faktor kompensasi drift (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP perawatan profil: cetak ulang matriks uji setiap penggantian batch resin baru, penggantian film FEP/nFEP, atau setiap 250 jam operasi layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 1.200 jam pemakaian LCD monokrom, penurunan transmisi UV sebesar 15% mengharuskan kenaikan $t_{\text{norm}}$ dari 2,6 s menjadi 3,05 s. Latihan: rancang format tabel kartu profil resin untuk 3 mesin berbeda di satu ruang produksi.</p>
  <h4>Batas Cakupan</h4><p>Aspek pergantian komponen keras/optik dijelaskan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjamin pengulangan mutu antar-batch pada Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan satu parameter eksposur tunggal 'untuk semua resin' tanpa mencatat perbedaan warna pigmen dan tanggal kedaluwarsa botol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Orientasi Cetak, Strategi Penyangga (Support), dan Raft</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan penentuan sudut orientasi optimal, pemetaan pulau terisolasi (islands), penempatan tiang penyangga (light/medium/heavy), dan desain raft pelepas.</p>
  <details>
  <summary><h3>A. Penentuan Sudut Orientasi Optimal (Fungsi Pixel Pitch & Layer)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut kemiringan ideal untuk meminimalkan artefak garis lapisan (stair-stepping) pada permukaan datar maupun melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut orientasi miring $\theta = \arctan(t_{\text{layer}} / p_x)$ untuk permukaan datar DLP/MSLA.</p>
  <h4>Poin bahasan</h4><p>Hubungan geometri pixel pitch X-Y dan ketebalan lapisan Z dalam membentuk tangga piksel; penurunan luas penampang melintang sesaat (mengurangi peel force); trade-off orientasi vertikal vs miring terhadap waktu cetak dan jumlah bekas support [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_{\text{opt}} = \arctan(t_{\text{layer}}/p_x)$ (derajat); area penampang puncak $A_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus sudut ideal permukaan datar pada DLP/MSLA: $\theta = \arctan\left(\frac{t_{\text{layer}}}{p_x}\right)$. Bila $t_{\text{layer}} = p_x$, maka $\theta = 45^{\circ}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk DLP dengan $p_x = 50\,\mu\text{m}$ dan $t_{\text{layer}} = 50\,\mu\text{m}$, sudut optimal adalah $\arctan(50/50) = 45,0^{\circ}$; bila memakai $t_{\text{layer}} = 25\,\mu\text{m}$, sudut ideal turun menjadi $\arctan(25/50) = 26,6^{\circ}$. Latihan: hitung sudut miring optimal untuk MSLA pixel pitch $35\,\mu\text{m}$ pada lapisan $50\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi orientasi otomatis berbasis kecerdasan buatan.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi secara langsung besar gaya peel di Bab 10 dan waktu cetak Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Mencetak bidang datar lebar sejajar langsung dengan platform cetak (0°) sehingga muncul garis delaminasi dan gaya tarik raksasa.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Pulau Terisolasi (Islands) dan Overhang Kritis</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi setiap titik baru yang muncul di udara (islands) serta batas sudut overhang tanpa penyangga pada VPP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau hasil iris lapisan demi lapisan untuk memastikan tidak ada satu pun pulau tak tertopang.</p>
  <h4>Poin bahasan</h4><p>Definisi island (piksel yang terpolimerisasi tanpa terhubung ke tubuh utama pada lapisan di bawahnya); efek 'pancake' menempel di film FEP saat island terlepas; batas sudut overhang aman VPP (~45° terhadap horizontal) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Island pixel count; overhang angle $\alpha$; pancake failure.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) aktifkan deteksi pulau slicer, (2) inspeksi irisan dari Z=0 ke atas dengan slider lapisan, (3) pastikan tiap minimum lokal memiliki minimal 1–2 support jangkar awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada patung figur dengan jubah menggantung, satu titik bawah jubah berukuran 4 piksel yang terlewat akan menempel di FEP dan melubangi lapisan selanjutnya. Latihan: identifikasi seluruh pulau minimum lokal pada geometri jembatan melengkung.</p>
  <h4>Batas Cakupan</h4><p>Analisis dukungan sisi dalam rongga tertutup mengacu ke aturan drainase Bab 6.C.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 12 (diagnosis noda resin mengeras di tangki).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tombol 'auto-support' slicer tanpa pernah meninjau lapisan demi lapisan untuk mencari pulau kecil tersembunyi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Ukuran Ujung (Tip), Kepadatan, dan Bracing Support</h3></summary>
  <p><strong>Catatan:</strong> Merancang ukuran titik kontak (tip diameter), penetrasi, dan rangka silang (cross-bracing) penyangga sesuai beban komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengombinasikan support heavy (jangkar), medium (penopang tepi), dan light (detail halus) secara tepat.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi diameter ujung support: light (0,2–0,3 mm), medium (0,4–0,5 mm), heavy (0,6–0,8 mm); kedalaman penetrasi tip (0,1–0,3 mm); fungsi cross-bracing mencegah tiang tipis melengkung saat pelepasan lapisan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{tip}}$ (mm); tip penetration (mm); jarak spasi support; bracing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi hybrid support: pasang 2–4 support heavy di titik terendah (anchor points) untuk menahan gaya peel awal, isi tepi sepanjang kontur dengan medium, dan topang detail wajah/ukiran dengan light.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen mekanik 120 g dari resin tough memerlukan anchor heavy $0,65\text{ mm}$ di sudut dasar agar tidak tercabut saat tarikan awal, sementara tepi estetis cukup memakai light $0,25\text{ mm}$. Latihan: susun strategi support untuk cincin perhiasan bertatahkan cakar mikro.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada desain support VPP; tidak membahas tree support FFF.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi kemudahan pelepasan dan bekas noda di Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai support light di seluruh dasar komponen berat sehingga cetakan langsung lepas dari support di lapisan ke-30.</p>
  </details>
  <details>
  <summary><h3>D. Desain Raft, Skate, dan Kemudahan Pelepasan dari Platform</h3></summary>
  <p><strong>Catatan:</strong> Memilih bentuk alas cetak (skate/beveled raft) agar menempel kuat namun mudah diangkat dengan spatula tanpa merusak komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketebalan raft dan sudut bevel tepi sesuai ukuran beban cetak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan print-on-plate vs raft bertingkat; keuntungan tepi miring 45° (skate/bevel) sebagai tempat masuk spatula; ketebalan raft ideal 0,8–1,5 mm (melampaui jumlah bottom layer); risiko melengkung (warping) raft terlalu tebal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{raft}}$ (mm); sudut bevel $\beta$; offset pelebaran raft.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cetak: buat ketebalan dasar raft $\ge N_{\text{bot}} \times t_{\text{layer}} + 0,5\text{ mm}$ agar sisa ketegangan burn-in layers terserap di dalam raft sebelum tiang support dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 6 bottom layers $\times 0,050\text{ mm} = 0,30\text{ mm}$, gunakan raft setebal $1,0\text{ mm}$ bertepi miring $45^{\circ}$ agar spatula dapat menyelip mulus tanpa mencungkil paksa. Latihan: rancang strategi pelepasan untuk komponen mekanis yang dicetak langsung di atas build plate tanpa raft.</p>
  <h4>Batas Cakupan</h4><p>Untuk resin fleksibel/elastis, penggunaan build plate magnetik fleksibel direkomendasikan sebagai opsi.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengaturan bottom layers Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain tepi raft tegak lurus 90° sehingga ujung spatula selalu selip dan menggores tangan operator atau permukaan platform.</p>
  </details>
  <details>
  <summary><h3>E. Minimisasi Bekas Support pada Permukaan Estetis dan Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan sisi support di permukaan tersembunyi serta mengoptimalkan teknik pemotongan pra-curing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur arah hadap fitur kritis (wajah, ulir, permukaan segel) agar bebas dari bekas kontak support.</p>
  <h4>Poin bahasan</h4><p>Pemisahan permukaan A-side (tampak/fungsional) dan B-side (tersembunyi/tempat support); teknik pelepasan air hangat (40–50 °C) sebelum post-cure untuk melunakkan ujung support; penyisakan tiang kecil untuk diampelas rata [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>A-side vs B-side; suhu perendaman air hangat (°C); witness marks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pelepasan rapi: (1) cuci IPA hingga bersih, (2) rendam komponen green 1–2 menit di air hangat ~45 °C, (3) tarik/potong support dengan flush cutter sebelum post-cure UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan patung dengan wajah menghadap ke atas menjauh dari platform membuat seluruh bekas support berada di punggung/tumit kaki. Latihan: evaluasi dua orientasi berbeda untuk komponen katup segel berpermukaan halus di satu sisi.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengamplasan dan pelapisan lanjutan dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan orientasi Bab 9 dengan proses finishing Bab 13 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Memotong support setelah komponen selesai di-post-cure UV penuh ketika resin sudah getas sehingga mencabik lubang kawah di permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanika Pelepasan Lapisan (Peel Force) dan Suction Cup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis gaya fisik yang terjadi pada proses pemisahan lapisan bottom-up: adhesi film FEP/nFEP/ACF, efek vakum suction cup, dan strategi mitigasi struktural.</p>
  <details>
  <summary><h3>A. Fisika Gaya Adhesi dan Pelepasan pada Film FEP, nFEP, dan ACF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme pelepasan mekanis serta energi permukaan tiga jenis film pelepas modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih film tangki berdasarkan trade-off gaya peel, ketahanan sobek, dan kejernihan optik.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pelepasan progressive peel (film melentur dari tepi ke tengah seperti mengupas stiker); perbandingan energi permukaan FEP, nFEP/PFA (lebih licin, adhesi lebih rendah), dan ACF (paling rendah gaya peel namun sedikit menurunkan ketajaman mikro karena difusi) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_p$ (N); tegangan permukaan $\gamma$ ($\text{mJ/m}^2$); tegangan film (Hz atau N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan film: pilih nFEP/PFA untuk keseimbangan ketajaman dan gaya peel rendah; pilih ACF hanya untuk pencetakan berkecepatan sangat tinggi dengan resin tangguh; selalu verifikasi ketegangan film (sekitar 300–350 Hz pada uji ketuk tangki menengah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti film FEP standar ke nFEP/PFA pada komponen seluas $20\text{ cm}^2$ mengurangi kecenderungan tarikan lapisan tipis tanpa mengorbankan detail huruf 0,3 mm. Latihan: jelaskan mengapa film tangki yang terlalu kendur menyebabkan bagian tengah gagal terlepas pada jarak angkat normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kimia manufaktur fluoropolimer atau membran permeabel oksigen paten tertutup.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perilaku defleksi film yang terkait langsung dengan $h_{\text{lift}}$ di Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai film tangki yang sudah berkabut, tergores dalam, atau kendur lalu menaikkan waktu eksposur untuk menutupi kegagalan cetak.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Gaya Hisap Vakum (Suction Cup Effect)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar gaya vakum tambahan akibat rongga tertutup yang menekan ke film pelepas saat platform diangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan gaya hisap puncak $F_{\text{cup}}$ dan memverifikasi risikonya terhadap kekuatan platform dan support.</p>
  <h4>Poin bahasan</h4><p>Terbentuknya ruang tertutup kedap antara dinding komponen, film FEP, dan genangan resin; timbulnya tekanan vakum diferensial saat tarikan Z naik; gejala khas lapisan bergaris (layer shift/delaminasi) tepat pada tinggi rongga [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{cup}} = \Delta P \cdot A_{\text{cup}}$ (N); $\Delta P$ (MPa atau Pa); $A_{\text{cup}}$ ($\text{mm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi gaya puncak: dengan asumsi tekanan diferensial konservatif $\Delta P = 0,06\text{ MPa}$ ($60\text{ kPa}$) dan luas mulut rongga $A = 360\text{ mm}^2$, maka $F_{\text{cup}} = 0,06 \times 360 = 21,6\text{ N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cangkir silinder diameter dalam $21,4\text{ mm}$ ($A \approx 360\text{ mm}^2$) menghasilkan gaya hisap tambahan $21,6\text{ N}$ (~2,2 kgf) di luar adhesi film. Latihan: hitung kenaikan $F_{\text{cup}}$ jika diameter dalam cangkir digandakan menjadi $42,8\text{ mm}$ (luas menjadi $4\times$).</p>
  <h4>Batas Cakupan</h4><p>Nilai $\Delta P$ riil bergantung kecepatan angkat dan viskositas; model di atas adalah estimasi rekayasa batas atas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kewajiban lubang ventilasi Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira lubang ventilasi di puncak atas model sudah cukup menghilangkan efek hisap pada lapisan-lapisan bagian bawah.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Luas Penampang dan Kecepatan Tarik terhadap Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan korelasi antara geometri irisan tiap lapisan, laju regangan tarik, dan kegagalan delaminasi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meratakan puncak luas penampang cetak menggunakan orientasi miring atau pengosongan (hollowing).</p>
  <h4>Poin bahasan</h4><p>Variasi gaya peel dinamis terhadap luas kontak aktif $A(z)$; sifat viskoelastik resin green-state (kecepatan angkat lebih tinggi menaikkan modulus sesaat sekaligus gaya hidrodinamik Stefan); fenomena lonjakan tegangan pada transisi penampang sempit ke lebar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$A(z)$ ($\text{mm}^2$); tegangan tarik lapisan $\sigma = F_p / A_{\text{support}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keamanan: periksa grafik luas penampang per lapisan di slicer; jika terjadi lonjakan tajam ($>2\times$) secara mendadak, miringkan model 15–30° atau tambah support penahan tepat sebelum area pelebaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alas balok $40\times40\text{ mm}$ ($1.600\text{ mm}^2$) yang muncul mendadak di atas 4 support tipis akan menciptakan tegangan geser-tarik tinggi dan mematahkan tiang. Latihan: bandingkan luas penampang maksimum sebuah kubus padat $40\text{ mm}$ pada posisi datar ($0^{\circ}$) vs miring ($35^{\circ}, 35^{\circ}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemodelan elemen hingga (FEA) non-linier film FEP.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan penjadwalan TSMC (Bab 7.D) dan orientasi (Bab 9.A).</p>
  <h4>Kesalahan umum</h4><p>Menjejerkan 10 bagian lebar rapat-rapat dalam satu baris tengah sehingga gaya tarikan terpusat menghambat kelenturan alami film.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Tangki Tilting, Sliding, dan Pelepasan Aktif</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur alternatif pengurang gaya peel selain tarikan vertikal lurus (Z-lift).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan mekanis gerakan miring (vat tilt) dan geser samping (peel slider) pada mesin modern.</p>
  <h4>Poin bahasan</h4><p>Gerakan tilt-vat (memulai pelepasan dari satu sisi untuk menurunkan gaya puncak drastis dan mempercepat siklus); sliding-peel mekanik; perbandingan keausan motor/bantalan vs kecepatan cetak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut tilt $\phi$; lengan momen pelepasan; kecepatan siklus lapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis kualitatif: pada pelepasan vertikal, seluruh luas penampang memikul beban serentak; pada peel miring, garis retak pelepasan merambat progresif sehingga gaya sesaat turun signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin industri dan desktop generasi baru memakai vat tilt sehingga waktu siklus antar-lapisan turun dari ~4 detik menjadi ~1,5 detik. Latihan: jelaskan keterbatasan pemeliharaan mekanisme vat tilt jika resin tumpah ke engsel bawah.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan tingkat arsitektur; pemeliharaan aktuator mekanik spesifik merujuk manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan top-down vs bottom-up Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira mekanisme tilt-vat menghilangkan kebutuhan lubang drainase pada model berongga tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Mitigasi Praktis dan Analisis Kegagalan Ujung Support</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah preventif terpadu untuk mengatasi tarikan film dan membedakan putus support dari gagal adhesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis apakah kegagalan cetak berasal dari suction cup, support terlalu tipis, atau film aus.</p>
  <h4>Poin bahasan</h4><p>Tanda kegagalan fisik: (1) pancake nempel di FEP → gagal adhesi awal/island; (2) support tercetak utuh tetapi kosong di atas → tip support terlalu kecil atau peel force berlebih; (3) robekan dinding tepat di tinggi rongga → suction cup [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Root-cause tree; tip diameter safety margin; film tension check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur mitigasi berjenjang: (1) cek & tambahkan lubang ventilasi suction cup, (2) miringkan objek untuk memperkecil $A(z)$, (3) perlambat $v_{\text{lift,1}}$ menjadi 30–40 mm/min, (4) perbesar anchor support heavy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila tepat pada lapisan ke-250 muncul garis bergeser lalu sisi kiri robek, periksa slicer untuk melihat apakah terdapat rongga tertutup atau pelebaran mendadak pada lapisan tersebut. Latihan: buat pohon keputusan 3 langkah untuk mendiagnosis cetakan yang hanya menyisakan raft menempel di plat.</p>
  <h4>Batas Cakupan</h4><p>Katalog gejala dan solusi lengkap dibahas terstruktur di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup mekanika cetak dan mengarah ke pelaksanaan harian di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menangani semua jenis kegagalan cetak dengan satu cara yang sama: menaikkan normal exposure time secara drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Eksekusi Cetak, Pemantauan Lingkungan, dan Manajemen Tangki</h2></summary>
<p><strong>Catatan:</strong> Bab ini mencakup persiapan pra-cetak, pengendalian suhu dan cahaya sekitar, pemantauan selama cetak berlangsung, serta pembersihan tangki pasca-gagal.</p>
  <details>
  <summary><h3>A. Checklist Pra-Cetak dan Verifikasi Kondisi Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pemeriksaan singkat namun menyeluruh sebelum memulai pencetakan untuk menekan laju kegagalan dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan SOP pra-cetak 7 poin guna memastikan kebersihan film, level plat, dan homogenitas resin.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan residu padat dengan spatula silikon lembut; uji kejernihan layar UV (exposure test); konfirmasi penguncian baut tangki dan platform; kecukupan volume resin dibanding estimasi slicer (+20% margin) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume resin margin (+20%); exposure LCD test; spatula silikon (bukan logam!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 7 poin: (1) uji layar UV, (2) cek film FEP bersih/tanpa lubang, (3) aduk resin homogen, (4) cek volume +20%, (5) plat bersih & terkunci, (6) tutup UV dipasang, (7) suhu ruang tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu butir serpihan cured 0,5 mm yang tertinggal di dasar tangki dapat ditekan platform saat lapisan pertama sehingga meretakkan layar LCD seharga ratusan dolar. Latihan: hitung total volume resin minimum untuk batch 4 komponen masing-masing 35 ml dengan margin 20% dan dasar tangki minimal 60 ml.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah resin bekas dibahas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil kalibrasi Bab 8 ke produksi aktual.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spatula baja tajam untuk meraba/mengikis dasar tangki FEP sehingga langsung melubangi film dan menumpahkan resin ke layar LCD.</p>
  </details>
  <details>
  <summary><h3>B. Kendali Suhu Ruang, Viskositas Resin, dan Pengaruh Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kestabilan suhu resin di rentang ideal (22–28 °C) untuk kelancaran aliran dan konsistensi eksposur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dampak suhu dingin terhadap kegagalan lapisan awal dan memilih strategi pemanasan aman [S2].</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu rendah ($&lt;18\,^{\circ}\text{C}$) yang menaikkan viskositas resin secara eksponensial, memperlambat pengisian ulang celah, dan menghambat kinetika fotopolimerisasi; peran heater chamber internal vs penutup ruang; bahaya kelembapan ekstrem pada resin higroskopis [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu kerja $T_{\text{op}}$ (22–28 °C); viskositas $\eta(T)$; kelembapan relatif RH.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP pra-hangat: bila suhu ruang 16 °C, hangatkan ruangan atau botol tertutup hingga 25 °C sebelum memulai; tambah <em>rest after retract</em> 1–2 s bila resin terasa lebih kental dari biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resin standar yang lancar pada 25 °C sering mengalami delaminasi lapisan ke-10 sampai ke-30 saat dicetak malam hari di suhu 15 °C. Latihan: evaluasi dua cara aman menghangatkan botol resin (chamber printer vs water bath hangat tertutup) dari sisi keselamatan kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas desain sirkuit pemanas PID modifikasi sendiri.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan variasi viskositas Bab 5.E dan blooming Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mencetak di garasi dingin tanpa pemanas lalu menyalahkan kualitas resin atau file STL.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Cetak Dini dan Protokol Jeda (Pause Inspection)</h3></summary>
  <p><strong>Catatan:</strong> Mengecek keberhasilan perekatan pada lapisan kritis tanpa menimbulkan garis cacat permanen di bagian tengah komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan melakukan pause inspection dan meminimalkan risiko garis batas jeda (pause line).</p>
  <h4>Poin bahasan</h4><p>Titik kritis awal (setelah bottom layers + 10–20 lapisan awal); bunyi 'pop' pelepasan film sebagai indikator audio normal; konsekuensi termal/viskositas jeda terlalu lama (membentuk garis cincin horizontal terlihat) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pause line; acoustic peel cue; Z-clearance saat jeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pause: hanya lakukan jeda bila menduga kegagalan; batasi durasi jeda sesingkat mungkin ($&lt;2$ menit); hindari membuka penutup UV terlalu lama agar cahaya ruang tidak mengeraskan permukaan resin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengecek tinggi Z=15 mm memastikan raft menempel kokoh di platform sebelum meninggalkan mesin berjalan 8 jam semalaman. Latihan: jelaskan mengapa jeda panjang 15 menit saat mencetak resin berwarna abu-abu cenderung meninggalkan garis cincin jelas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengoperasian harian; perawatan sensor level otomatis merujuk manual mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan respons cepat kegagalan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin mencetak 10 jam penuh tanpa mengecek apakah cetakan bahkan menempel pada platform di 20 menit pertama.</p>
  </details>
  <details>
  <summary><h3>D. Pembersihan Tangki (Tank Clean) dan Penyaringan Pasca-Gagal</h3></summary>
  <p><strong>Catatan:</strong> Menangani sisa resin mengeras di dasar film FEP secara aman tanpa menggores film atau mengontaminasi resin bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur eksposur 'tank clean' untuk mengangkat seluruh serpihan cured sebagai satu lembar utuh.</p>
  <h4>Poin bahasan</h4><p>Fungsi built-in 'Tank Clean' (menyalakan seluruh layar UV 10–20 detik untuk mengeraskan satu lembar tipis yang mengikat serpihan lepas); teknik meletakkan potongan support bekas di sudut sebagai pegangan tarik; penyaringan resin sisa via funnel $190\,\mu\text{m}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi tank clean (10–20 s); saringan cat $125\text{–}190\,\mu\text{m}$; lembar residu cured.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP pembersihan gagal cetak: (1) tuang resin tersisa melewati saringan ke botol sementara, (2) atau letakkan sisa support di pojok tangki lalu jalankan tank clean 15 s, (3) tarik lembar cured perlahan, (4) periksa kejernihan FEP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai metode tank clean 15 detik menghemat waktu hingga 20 menit dan mencegah goresan spatula dibandingkan mengorek serpihan satu per satu. Latihan: sebutkan syarat pembuangan aman lembaran resin cured sebelum masuk tempat sampah biasa (harus di-post-cure UV penuh!).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah pelarut dan botol resin kosong dibahas tuntas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan setiap kali terjadi pancake failure di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menuang kembali resin dari tangki bekas gagal cetak tanpa disaring sehingga serpihan mikro menyelinap ke cetak berikutnya dan merusak layar.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Paparan Cahaya Ambient dan Rotasi Stok FIFO</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pengerasan prematur resin di dalam tangki akibat sinar matahari langsung dan mengelola usia stok botol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata ruang cetak VPP agar bebas radiasi UV tak sengaja dan menjaga keteraturan stok.</p>
  <h4>Poin bahasan</h4><p>Radiasi UV melalui jendela kaca (masih membawa UV-A 320–400 nm) dan lampu neon tertentu; prinsip penutup tangki kedap UV bila resin didiamkan beberapa hari; rotasi stok FIFO (First-In, First-Out) dan pelabelan tanggal buka [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>UV-A ambient; FIFO; tanggal buka botol (open date).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ruang kerja: jauhkan mesin dari sinar matahari langsung; tutup tangki dengan penutup gelap jika tidak dipakai $>24$ jam; tuang kembali ke botol setelah disaring jika tidak dipakai $>7$ hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki resin yang dibiarkan terbuka di dekat jendela menghadap timur selama 2 hari dapat membentuk selaput gel tipis di permukaan yang merusak detail cetakan berikutnya. Latihan: susun label standar tanggal buka dan kondisi resin untuk rak penyimpanan 6 botol.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi pencahayaan ruang bersih industri.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap eksekusi dan mengantar ke diagnosis cacat Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira kaca jendela ruangan memblokir seluruh gelombang 405 nm sehingga meletakkan printer resin tepat di samping jendela terang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Diagnosis dan Pemecahan Masalah Cacat Cetak SLA/DLP</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan katalog terstruktur cacat khas VPP beserta akar penyebab fisik dan tindakan perbaikan berurutan yang dapat langsung diuji.</p>
  <details>
  <summary><h3>A. Gagal Adhesi Platform dan Delaminasi Lapisan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa cetakan tidak menempel di plat atau lepas tepat di perbatasan raft dengan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyebab adhesi platform (leveling, bottom exposure) dari delaminasi transisi.</p>
  <h4>Poin bahasan</h4><p>Empat penyebab utama: (1) plat belum di-level/baut kendor, (2) bottom exposure kurang atau terlalu pendek, (3) suhu resin terlalu dingin, (4) tidak adanya transition layers sehingga terjadi lonjakan tegangan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Adhesi plat-ke-resin; delaminasi lapisan transisi; kontaminasi minyak jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi berurutan: bersihkan plat dengan IPA (hindari minyak tangan) → cek ulang Z=0/leveling → pastikan suhu $\ge 22\,^{\circ}\text{C}$ → naikkan $t_{\text{bot}}$ bertahap +5 s dan aktifkan 6 lapisan transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebagian kiri menempel namun sisi kanan lepas menjadi pancake di FEP, masalah hampir pasti leveling miring atau ketidakseragaman lampu UV di tepi (Bab 4.C). Latihan: diagnosis kasus di mana raft menempel kuat di plat, namun semua tiang support patah tepat di tinggi 2 mm.</p>
  <h4>Batas Cakupan</h4><p>Cacat akibat tarikan film/suction cup dibahas terpisah pada Subbab 12.C.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan data kalibrasi Bab 8 dan parameter Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan bottom exposure hingga 80 detik terus-menerus tanpa memeriksa apakah plat sudah bersih dari lapisan resin licin atau sudah di-level.</p>
  </details>
  <details>
  <summary><h3>B. Blooming, Bleed, dan Permukaan Lengket atau Berserat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gejala pengerasan kabur di tepi dinding serta residu kulit berkilau akibat aliran resin belum tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan blooming (hidrodinamik rest time) dari blooming optik (over-exposure/hamburan pigmen).</p>
  <h4>Poin bahasan</h4><p>Ciri visual blooming: lapisan berawan tipis/serat menempel di sisi dinding terutama dekat alas dan di permukaan luas [S2]; akar penyebab: UV menyala saat resin masih mengalir akibat squeeze-out (rest time kurang), atau resin kental dingin; ciri bleed: lubang sempit menyempit/menggelembung.</p>
  <h4>Definisi &amp; notasi</h4><p>Blooming; optical bleed; squeeze-out delay.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi cepat: (1) naikkan <em>rest after retract</em> menjadi 2,0–3,5 s pada lapisan besar/bawah, (2) hangatkan resin ke 25 °C, (3) evaluasi penurunan eksposur 5–10% bila teks tampak melebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alas tabung padat 50 mm menunjukkan cincin serat kasar hingga ketinggian 8 mm lalu mulus kembali setelah bagian berongga dimulai; menambah <em>rest after retract</em> dari 0,5 s ke 3,0 s langsung menghilangkannya. Latihan: bedakan gejala permukaan lengket setelah cuci karena kurang bilas IPA vs kurang eksposur UV.</p>
  <h4>Batas Cakupan</h4><p>Kualitas pencucian dibahas mendalam di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke Bab 7.E (rest time) dan Bab 2.E (hamburan).</p>
  <h4>Kesalahan umum</h4><p>Mengira serat tipis blooming adalah cacat LCD rusak dan langsung mengganti layar.</p>
  </details>
  <details>
  <summary><h3>C. Layer Shift, Garis Z-Banding, dan Retak Rongga (Suction)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis garis pergeseran horizontal, pola gelombang periodik sumbu Z, serta retakan dinding akibat rongga vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan gangguan mekanis (leadscrew wobble/baut kendor) dari gangguan proses (suction cup/lonjakan luas).</p>
  <h4>Poin bahasan</h4><p>Tiga kelas cacat: (1) <em>layer shift</em> acak satu garis akibat baut tangki/plat kurang kencang atau gaya peel kejut; (2) <em>Z-banding</em> periodik akibat leadscrew bengkok/pelumas kering; (3) garis robek/lubang tepat di area cekungan tertutup akibat suction cup [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Layer shift; Z-banding periodik; backlash Z-axis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon diagnosis: ukur jarak antar-garis cacat. Jika berulang tiap 2 mm atau 4 mm (sesuai pitch ulir), periksa leadscrew/coupler; jika muncul tepat di transisi rongga tertutup, tambahkan lubang ventilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis melingkar tipis yang muncul tepat 1 kali pada ketinggian 18,4 mm di 3 objek berbeda mengindikasikan suction cup atau jeda pause, bukan kerusakan leadscrew. Latihan: susun daftar periksa mekanis sumbu Z ketika garis periodik muncul setiap 4,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penggantian motor stepper atau kalibrasi driver mikrostep.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan analisis gaya hisap Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memotong seluruh pengaturan slicer padahal garis periodik disebabkan baut pengunci lengan plat yang sedikit longgar.</p>
  </details>
  <details>
  <summary><h3>D. Warping (Melengkung), Shrinkage, dan Patah Pasca-Cetak</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lengkungan pada alas tipis panjang serta retakan spontan beberapa hari hingga minggu pasca-cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan warping saat cetak (tarikan support/eksotermis) dari retak tunda (resin terperangkap/over-cure).</p>
  <h4>Poin bahasan</h4><p>Warping saat cetak akibat orientasi datar panjang atau kurang support di tepi; warping pasca-cure akibat pemanasan/UV satu sisi tidak merata; retak meledak akibat uap/resin cair terjebak di dalam rongga tanpa drainase [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Warping deflection (mm); internal residual stress; delayed cracking.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi: (1) miringkan bagian memanjang $25\text{–}45^{\circ}$, (2) beri support rapat di tepi awal, (3) pastikan pengeringan menyeluruh dan post-cure merata dari semua sisi, (4) wajib bilas dalam rongga hingga kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding dasar kotak panjang 100 mm yang dicetak mendatar melengkung naik 1,2 mm di kedua ujung akibat tegangan tarik susut; memiringkannya 30° menghilangkan lengkungan tersebut. Latihan: jelaskan mengapa komponen hollow tanpa lubang ventilasi bisa retak membelah diri 3 bulan setelah dipajang.</p>
  <h4>Batas Cakupan</h4><p>Aspek post-curing bertahap dijelaskan terperinci di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.C (drain holes) dengan Bab 14 (post-cure).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan lampu post-cure UV daya besar hanya dari sisi atas untuk plat tipis sehingga sisi atas menyusut lebih cepat dan melengkungkan komponen.</p>
  </details>
  <details>
  <summary><h3>E. Ragging (Serpihan Mengambang) dan Matriks Diagnosis Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menangani serpihan film tipis melayang di tangki akibat piksel mati, gangguan file slicer, atau daya laser/LED turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan matriks gejala–penyebab–solusi untuk mempercepat pemulihan produksi VPP.</p>
  <h4>Poin bahasan</h4><p>Ciri ragging: lembaran plastik tipis tak berbentuk menempel di berbagai sisi model; penyebab: LCD dead pixel/flickering, USB flash drive rusak menyebabkan file korup, atau resin tercemar serpihan lama [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ragging; corrupt slice file; dead pixel mask.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks diagnosis cepat 4 langkah: (1) uji layar UV tanpa tangki (cari area hitam/berkedip), (2) ganti media USB ke kualitas baik, (3) saring resin 190 $\mu$m, (4) cek ulang ketegangan film FEP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang silinder tak terduga yang menembus lurus dari Z=0 sampai atas di lokasi sama pada dua cetakan berbeda menandakan titik piksel mati pada layar LCD. Latihan: lakukan diagnosis cepat pada cetakan yang memunculkan dinding tirai tipis melintang di seluruh platform.</p>
  <h4>Batas Cakupan</h4><p>Kerusakan perangkat keras layar/driver merujuk panduan garansi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus diagnosis cetak dan beralih ke pasca-pemrosesan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Terus mengulang cetak yang gagal dengan flash drive murah yang sama tanpa mencurigai korupsi data irisan (.ctb/.sl1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pencucian dan Pembersihan Pasca-Cetak (Washing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pembersihan resin cair sisa dari permukaan komponen green-state menggunakan isopropil alkohol (IPA) atau pelarut alternatif secara aman dan efisien.</p>
  <details>
  <summary><h3>A. Karakteristik Pelarut: IPA 91–99%, Etanol, dan Resin Water-Washable</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas pelarutan, keamanan mudah terbakar, dan kompatibilitas resin dari tiga kelompok media cuci utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih media pencuci paling tepat berdasarkan jenis resin, kualitas hasil permukaan, dan aspek keselamatan ruang.</p>
  <h4>Poin bahasan</h4><p>Isopropil alkohol (IPA) 91–99% (standar industri, cepat menguap, titik nyala rendah 12 °C); etanol terdenaturasi / TPM / DPM (titik nyala lebih tinggi untuk tangki industri); resin <em>water-washable</em> (air bilas tetap wajib diolah sebagai limbah kimia, bukan dibuang ke saluran air!) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>IPA (Isopropyl Alcohol); flash point (°C); TPM (Tripropylene Glycol Monomethyl Ether).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: untuk kualitas permukaan terbaik dan ketepatan detail mikro gunakan IPA 95–99%; untuk ruang kerja berventilasi terbatas gunakan pelarut titik nyala tinggi seperti TPM; patuhi SDS tiap pelarut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dicuci dengan IPA 70% sering menyisakan lapisan putih buram akibat kandungan air tinggi berinteraksi dengan resin hidrofobik. Latihan: sebutkan mengapa air bekas mencuci resin <em>water-washable</em> tetap dilarang langsung dituang ke wastafel rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah pelarut dan keselamatan kebakaran diulas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Tahap lanjutan langsung setelah pelepasan plat pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai IPA kadar 70% untuk pencucian akhir dan mengira bercak putih berasal dari kegagalan lampu UV.</p>
  </details>
  <details>
  <summary><h3>B. Metode Pencucian Dua-Tahap (Dirty Wash + Clean Wash)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sistem dua wadah bertingkat guna memperpanjang umur pakai pelarut sekaligus menjaga permukaan bebas residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoperasikan sistem pre-wash dan final-wash secara sistematis untuk hasil bersih tanpa rasa lengket.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 (&lt;em>dirty/pre-wash</em>): mengangkat 85–90% resin cair kental dari permukaan dan dukungan; Tahap 2 (&lt;em>clean/final-wash</em>): pembilasan akhir singkat dalam IPA bersih untuk mencegah lapisan resin tipis mengering di atas komponen [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Two-stage washing; kontaminasi jenuh pelarut (%); residu permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP rotasi pelarut: bila wadah 1 terlalu jenuh (keruh kental), kirim wadah 1 ke proses pengendapan/daur ulang, geser wadah 2 menjadi wadah 1, dan isi wadah 2 dengan IPA segar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dua tahap memangkas konsumsi IPA segar hingga 50–60% dibandingkan mencuci langsung di satu wadah tunggal. Latihan: hitung penghematan bulanan bila lab mencetak 40 komponen/minggu menggunakan sistem dua wadah dibanding satu wadah.</p>
  <h4>Batas Cakupan</h4><p>Rincian regenerasi IPA (sedimentasi UV dan filtrasi) ada pada Subbab 13.E.</p>
  <h4>Keterkaitan</h4><p>Mencegah munculnya kerak putih di tahap post-cure Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencuci komponen di dalam satu wadah IPA yang sudah sangat keruh sehingga komponen keluar dalam keadaan terlapisi film resin tipis.</p>
  </details>
  <details>
  <summary><h3>C. Durasi Cuci Optimal, Agitasi, dan Pencegahan Pembengkakan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas waktu pencucian ideal agar resin terlarut tuntas tanpa merusak/melunakkan komponen akibat over-washing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan durasi cuci mekanis (wash & cure station) berdasarkan ukuran dan jenis resin.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembengkakan polimer green-state jika terendam pelarut terlalu lama (terutama dinding tipis dan resin fleksibel/durable); rentang waktu optimal 2–6 menit pada pengaduk magnetik; bahaya perendaman IPA semalaman (retak dan melengkung) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Swelling (pembengkakan); batas waktu rendam $t_{\text{wash}}$ (menit); kecepatan agitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman waktu: resin standar/detail 2–4 menit per tahap; resin tough/durable 3–6 menit (batas atas ketat agar tidak melemah); resin elastis maksimal 2 menit agar tidak robek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen berdinding 0,8 mm yang lupa ditinggal di dalam tangki IPA selama 2 jam akan melunak seperti karet dan pecah retak begitu mengering. Latihan: rancang parameter waktu cuci dua tahap untuk model mahkota gigi berdinding tipis.</p>
  <h4>Batas Cakupan</h4><p>Untuk pembersihan ultrasonik dengan pelarut mudah terbakar, wajib memakai wadah tertutup dan unit explosion-proof (peringatan keselamatan).</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan sifat fisik resin di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan langsung wadah terbuka berisi IPA murni ke dalam ultrasonic cleaner biasa tanpa kontrol suhu/percikan api.</p>
  </details>
  <details>
  <summary><h3>D. Pembilasan Rongga Dalam, Pelepasan Support, dan Pengeringan Total</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh saluran mikro dan bagian dalam komponen berongga bebas dari sisa IPA cair sebelum penyinaran UV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeringkan komponen dengan aliran udara bertekanan rendah dan waktu diam agar bebas noda putih.</p>
  <h4>Poin bahasan</h4><p>Pembilasan paksa saluran dalam menggunakan botol semprot IPA (syringe); pelepasan support saat masih agak hangat/sebelum cure; pengeringan menyeluruh menggunakan udara bertekanan rendah (airbrush/blower dingin) + waktu diam 20–60 menit [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>White frosting/residue; drying dwell time; air-blast pressure.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kering: permukaan komponen sebelum masuk unit UV wajib tampak seragam <em>matte</em> (doff), bukan mengilap basah. Noda putih muncul bila IPA yang masih tercampur resin mengeras di bawah UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengarahkan semprotan udara dari atas ke lubang drainase membuat sisa IPA keluar dari lubang bawah hingga rongga benar-benar kering dalam 30 menit. Latihan: diagnosis penyebab munculnya lapisan tepung putih hanya di sudut-sudut cekung dalam komponen.</p>
  <h4>Batas Cakupan</h4><p>Teknik pelepasan support mekanis mengacu pada Bab 9.E.</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib sebelum masuk Bab 14 (Post-Curing UV).</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan komponen yang masih basah mengilap oleh IPA ke dalam curing chamber sehingga terbentuk noda putih permanen yang tidak bisa dicuci lagi.</p>
  </details>
  <details>
  <summary><h3>E. Daur Ulang Pelarut (Sedimentasi UV) dan Indikator Pergantian</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang usia pakai IPA kotor secara aman melalui paparan UV terkendali dan penyaringan endapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan resin tersuspensi dari IPA kotor tanpa menyebabkan penggumpalan gel yang gagal disaring.</p>
  <h4>Poin bahasan</h4><p>Tahap regenerasi: diamkan wadah tertutup gelap 24–48 jam agar partikel resin berat mengendap, atau beri paparan UV sinar matahari singkat terkendali (waspada gelasi berlebih!), lalu saring memakai filter kertas/kopi bertahap [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Decanting; filtrasi bertingkat; kadar jenuh pelarut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) pindahkan IPA bening atas ke wadah baru, (2) paparkan sisa lumpur bawah ke sinar UV hingga padat agar aman dibuang sebagai sampah padat, (3) jangan pernah menyaring IPA kotor di ruang tanpa ventilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengendapkan 5 liter IPA kotor selama 2 hari memungkinkan pemulihan sekitar 3,5 liter IPA bening untuk digunakan kembali sebagai <em>pre-wash</em> tahap pertama. Latihan: jelaskan mengapa terlalu lama menjemur IPA yang sangat jenuh di bawah terik matahari malah mengubah seluruh cairan menjadi agar-agar putih lengket.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan pembuangan akhir pelarut mengacu regulasi B3 lokal pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efisiensi operasional Bab 13 dengan kepatuhan K3 Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuang IPA jenuh resin langsung ke saluran air pembuangan kota (berbahaya bagi ekosistem air dan melanggar hukum lingkungan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Post-Curing UV dan Termal untuk Sifat Mekanik Optimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyempurnaan derajat konversi ikatan silang (crosslinking) setelah cetak melalui penyinaran UV terkontrol dan pemanasan termal.</p>
  <details>
  <summary><h3>A. Tujuan Post-Curing: Derajat Konversi dan Kekuatan Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan sifat mekanik (kuat tarik, modulus, HDT) dari kondisi green-state ke fully cured.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa komponen green-state belum mencapai spesifikasi TDS sebelum post-cure.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat green vs post-cured (kekuatan tarik dan HDT sering naik 30–100% setelah post-cure karena peningkatan ikatan silang) [S2, S5]; pengurangan monomer bebas yang bersifat iritan kulit; risiko penguningan (yellowing) akibat over-cure.</p>
  <h4>Definisi &amp; notasi</h4><p>Degree of conversion (DC, %); HDT (°C); yellowing index; green-state vs post-cured.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi mutu: selalu cocokan durasi, panjang gelombang, dan suhu post-cure dengan lembar data produsen (mis. 60 menit @ 60 °C pada 405 nm untuk resin rekayasa).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah resin rekayasa dapat memiliki kekuatan tarik ~30 MPa saat green-state dan meningkat mendekati 55 MPa setelah siklus UV+termal terkalibrasi penuh [S5]. Latihan: sebutkan 2 kerugian jika komponen resin transparan di-post-cure 3 kali lebih lama dari anjuran.</p>
  <h4>Batas Cakupan</h4><p>Pengujian mekanik resmi ASTM D638-22 dijelaskan di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengeringan total Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap post-cure untuk komponen struktural sehingga komponen melentur seiring waktu di bawah beban ringan.</p>
  </details>
  <details>
  <summary><h3>B. Kesesuaian Panjang Gelombang, Irradiance, dan Distribusi Chamber</h3></summary>
  <p><strong>Catatan:</strong> Memastikan unit curing chamber memancarkan spektrum UV yang cocok dengan fotoinisiator resin secara merata dari segala sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi efektivitas meja putar, dinding reflektif, dan panjang gelombang (385 vs 405 nm) pada chamber.</p>
  <h4>Poin bahasan</h4><p>Pencocokan spektrum (resin 405 nm membutuhkan LED 405 nm; resin dental khusus sering membutuhkan 385 nm atau lampu pita lebar); distribusi intensitas dengan meja putar (turntable) dan reflektor aluminium; kedalaman penetrasi UV terbatas pada resin hitam/gelap [S2, S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang puncak $\lambda_{\text{peak}}$ (nm); dosis post-cure ($\text{J/cm}^2$); keseragaman 360°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: putar komponen terbalik pada separuh durasi cure untuk memastikan permukaan alas yang menempel di meja putar ikut menerima radiasi merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resin warna hitam pekat hanya mengeras hingga beberapa ratus mikrometer di permukaan selama post-cure; bagian dalam sangat mengandalkan eksposur cetak penuh dan panas chamber. Latihan: evaluasi risiko memakai kotak UV kuku murah tanpa informasi panjang gelombang untuk komponen teknik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kelistrikan LED daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan radiometri Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan komponen datar di dasar chamber tanpa membaliknya sehingga sisi bawah tetap lengket dan melengkungkan bagian atas.</p>
  </details>
  <details>
  <summary><h3>C. Peran Suhu (Thermal Assisted Post-Curing) untuk Resin Teknik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi energi UV dan panas terkendali untuk meningkatkan mobilitas rantai polimer selama ikatan silang akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur suhu pemanasan aman (umumnya 40–80 °C) sesuai jenis resin tanpa melebihi suhu transisi gelas awalnya.</p>
  <h4>Poin bahasan</h4><p>Prinsip kenaikan mobilitas molekuler oleh panas memampukan radikal sisa bereaksi membentuk jaringan lebih padat [S2]; jadwal bertahap (ramp) agar komponen tidak melengkung sebelum kaku; contoh resin high-temp butuh tahap thermal baking pasca-UV (hingga 160 °C sesuai TDS).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{cure}}$ (°C); $T_g$ (glass transition temperature, °C); thermal ramp (°C/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP pemanasan: pastikan komponen dipanaskan merata sambil disinari; hindari menaruh beban mekanis apa pun di atas komponen saat suhu mendekati $T_g$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resin tough tertentu memerlukan suhu 60 °C selama 60 menit di dalam curing station agar mencapai elongasi dan kekuatan bentur puncaknya. Latihan: jelaskan risiko memasukkan komponen green-state yang masih sangat tipis langsung ke oven 120 °C tanpa UV cure awal.</p>
  <h4>Batas Cakupan</h4><p>Kinerja suhu tinggi ekstrem tetap merujuk protokol TDS masing-masing resin.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi secara langsung hasil uji HDT di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu makin tinggi selalu makin baik lalu memanaskan resin standar di 100 °C hingga meleleh dan melengkung parah.</p>
  </details>
  <details>
  <summary><h3>D. Post-Curing dalam Media Bebas Oksigen (Water Immersion / Nitrogen)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan permukaan lengket (tacky surface) akibat inhibisi oksigen dengan cara merendam komponen dalam air atau atmosfer nitrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode water-immersion post-cure untuk komponen yang sulit kering sempurna di udara bebas.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pencegahan masuknya oksigen ke permukaan saat UV menyala [S2]; opsi praktis water-immersion (rendam dalam wadah bening berisi air bersih) untuk resin elastomer dan beberapa resin standar; opsi industri <em>nitrogen purge</em> untuk hasil kelas medis/dental.</p>
  <h4>Definisi &amp; notasi</h4><p>Inhibisi oksigen; water-immersion cure; nitrogen atmosphere.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah water-immersion: pastikan komponen sudah dicuci IPA dan kering dahulu → masukkan ke gelas bening/kaca tipis berisi air bersih → sinari UV sesuai durasi normal → angkat dan keringkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resin elastomer/fleksibel yang tetap terasa lengket setelah 30 menit curing di udara sering menjadi halus kering tidak lengket hanya dengan 10 menit curing terendam air. Latihan: jelaskan mengapa wadah plastik tebal berwarna buram tidak boleh digunakan untuk metode perendaman air.</p>
  <h4>Batas Cakupan</h4><p>Untuk resin biokompatibel, ikuti IFU produsen (tidak semua boleh direndam air saat post-cure).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip fisika inhibisi oksigen dari Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Merendam komponen yang masih basah oleh IPA ke dalam air untuk curing sehingga langsung menimbulkan endapan putih buram di seluruh permukaan.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Deformasi, Yellowing, dan Jadwal Stabilisasi</h3></summary>
  <p><strong>Catatan:</strong> Menekan risiko pelengkungan, warna menguning, dan kerapuhan berlebih selama penyimpanan komponen pasca-cure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur waktu tunggu pendinginan dan metode perlindungan UV pasca-cure untuk ketahanan jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Mekanisme photo-oxidation menyebabkan resin bening/putih menguning akibat paparan UV berlebih; efek over-curing pada penurunan elongasi (resin menjadi makin getas); penyimpanan atau pelapisan clear-coat anti-UV setelah cure [S2, S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Over-curing brittleness; UV clear coat; thermal cooldown.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist anti-deformasi: (1) biarkan dukungan tetap terpasang untuk bagian sangat tipis saat cure bila rentan melengkung, (2) dinginkan perlahan di dalam chamber tertutup sebelum disentuh, (3) simpan resin bening di kotak gelap atau beri semprotan clear coat UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa prototipe transparan yang di-post-cure 15 menit lalu diberi 2 lapis tipis vernis bening UV bertahan jernih jauh lebih lama dibanding di-post-cure 90 menit tanpa pelapis. Latihan: susun protokol pendinginan untuk jig datar berukuran $120\times40\times3\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik pelapisan dan pengecatan detail dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap pemrosesan utama menuju kontrol mutu Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan komponen menumpuk di bawah sinar matahari langsung di tepi jendela selama berhari-hari dengan alasan 'sekalian post-cure gratis'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kontrol Mutu, Pengujian Mekanik, dan Toleransi Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prosedur inspeksi dimensi, pengujian sifat mekanik standar ASTM D638-22, serta evaluasi kekasaran permukaan dan konsistensi antar-batch.</p>
  <details>
  <summary><h3>A. Metrologi Dimensi dan Pengukuran Fitur Kritis SLA/DLP</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penyimpangan linier, kebulatan lubang, dan kerataan bidang menggunakan instrumen ukur terkalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih alat ukur yang tepat (kaliper, mikrometer, pin gauge) dan menghitung deviasi terhadap CAD.</p>
  <h4>Poin bahasan</h4><p>Toleransi tipikal VPP desktop ($\pm 0,10\text{–}0,20\text{ mm}$ atau $\pm 0,2\%$ untuk komponen kecil) vs industri [S2]; perbedaan pengukuran dimensi luar vs dalam lubang; pengamatan distorsi akibat tegangan pasca-cure.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi $\Delta L = L_{\text{ukur}} - L_{\text{CAD}}$; toleransi bilateral; repeatability.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ukur: ukur tiap dimensi kritis sebanyak 3 kali di lokasi berbeda (suhu ruang ~23 °C), hitung rata-rata $\bar{x}$ dan simpangan baku $s$, lalu bandingkan dengan batas spesifikasi atas/bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang bantalan 6,20 mm diukur dengan pin gauge masuk bersih di 6,05 mm (sesuai target slip-fit 6,00 mm), sehingga deviasi efektif $+0,05\text{ mm}$. Latihan: evaluasi apakah selisih 0,12 mm pada panjang 80 mm masih memenuhi toleransi $\pm 0,2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas inspeksi CMM atau pemindaian CT industri secara mendalam (milik rumpun Metrologi).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi desain celah Bab 6.D dan kalibrasi Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur lubang sempit hanya memakai rahang dalam kaliper biasa tanpa memperhitungkan pembulatan sudut dalam.</p>
  </details>
  <details>
  <summary><h3>B. Persiapan Spesimen dan Pengujian Tarik ASTM D638-22</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan persiapan spesimen dog-bone (Tipe I atau Tipe IV), orientasi cetak, dan pengujian tarik sesuai ASTM D638-22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji banding sifat mekanik antar-resin atau antar-siklus post-cure secara terstandar.</p>
  <h4>Poin bahasan</h4><p>Standar ASTM D638-22 [S5]: bentuk spesimen Tipe I (umum) dan Tipe IV (material tipis/fleksibel); efek arah orientasi lapisan (X-Y datar vs Z vertikal); kecepatan tarik crosshead standar; kurva tegangan–regangan.</p>
  <h4>Definisi &amp; notasi</h4><p>UTS ($\sigma_u$, MPa); Modulus Young ($E$, GPa); Elongasi putus ($\varepsilon_b$, %); ASTM D638-22 Tipe IV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur uji tarik: cetak minimal 5 spesimen identik → cuci & post-cure seragam → kondisikan di suhu 23 °C / RH 50% selama minimal 40 jam → ukur tebal/lebar penampang → tarik hingga putus dan catat rata-rata serta simpangan baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesimen Tipe IV yang diuji pasca-cure 60 menit mencapai UTS ~55 MPa, sedangkan spesimen green-state hanya ~30 MPa [S5]. Latihan: sebutkan mengapa spesimen cetak vertikal (Z) sering memiliki elongasi putus lebih kecil dari cetak datar (X-Y).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas uji fatik siklik berjuta siklus atau mekanika retak (fracture toughness).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi klaim lembar data TDS pada Bab 5 dan efektivitas post-cure Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya 1 spesimen tunggal lalu mengklaim nilainya sebagai sifat mekanik resmi suatu resin.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Kekerasan Shore, Impak, dan Ketahanan Termal (HDT)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan pengujian tambahan untuk resin elastomer, tough, dan high-temp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih uji pendukung yang paling relevan dengan fungsi komponen (kekerasan, bentur, atau suhu).</p>
  <h4>Poin bahasan</h4><p>Skala kekerasan Shore A (resin elastis) vs Shore D (resin kaku); uji impak Izod bertakik untuk memvalidasi klaim resin 'tough'; pengertian HDT (@0,45 MPa vs @1,8 MPa) sebagai batas atas suhu beban ringan [S2, S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Shore A/D; Izod notched impact (J/m); HDT (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pencocokan: untuk gasket/segel uji Shore A; untuk klip/bantalan jatuh uji Izod; untuk rumah motor atau uji aliran panas uji HDT pada beban sesuai aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gasket cetak berbahan resin elastis spesifikasi Shore A 60 dapat terbaca Shore A 72 jika over-cured berlebih. Latihan: bedakan makna operasional HDT 1,8 MPa dan HDT 0,45 MPa bagi braket pipa panas.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau prinsip pemilihan dan pembacaan hasil uji, bukan perancangan alat uji laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi sifat mekanik Subbab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai HDT adalah titik leleh resin, padahal pada HDT resin sudah melunak dan melentur di bawah beban uji.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kekasaran Permukaan dan Efek Orientasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur serta mendokumentasikan kualitas permukaan (Ra/Rz) pada sisi atas, miring, dan sisi bekas support.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan sudut orientasi dan ketebalan lapisan dengan kekasaran permukaan akhir.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan khas VPP ($R_a$ 0,5–2 $\mu$m pada dinding vertikal halus, meningkat pada permukaan melandai akibat stair-stepping) [S2]; perbedaan area A-side dan B-side support.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_a$ ($\mu$m); $R_z$ ($\mu$m); profilometer kontak vs optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: pisahkan pengukuran searah garis lapisan (melintang Z) vs sejajar garis lapisan (sumbu X-Y); gunakan alat ukur yang sama untuk membandingkan efek $25\,\mu\text{m}$ vs $50\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan lengkung yang dicetak pada lapisan $25\,\mu\text{m}$ dengan anti-aliasing level 4 menghasilkan $R_a$ lebih rendah dibanding lapisan $50\,\mu\text{m}$ tanpa AA. Latihan: tentukan zona permukaan mana yang wajib diinspeksi ketat pada casing lensa optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur kalibrasi profilometer optik interferometri.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan Bab 4.D (anti-aliasing) dan Bab 9.A (sudut orientasi).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya satu angka $R_a$ di dinding vertikal datar lalu mengklaim seluruh permukaan organik sama halusnya.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Mutu Batch dan Pencatatan Ketertelusuran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rencana inspeksi sampling sederhana (pass/fail) serta pencatatan lot resin dan jam mesin untuk produksi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan lembar catatan mutu (QC sheet) untuk melacak akar masalah bila terjadi penyimpangan batch.</p>
  <h4>Poin bahasan</h4><p>Elemen lembar QC: tanggal, nomor mesin, lot resin, file slicer/versi, parameter eksposur, hasil ukur dimensi kunci, pemeriksaan visual (bebas retak/frosting/warp), dan status LULUS/TOLAK [S2, S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Batch ID; pass/reject rate (%); defect Pareto.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP rilis batch: periksa 100% secara visual untuk retak/sisa support, serta ukur dimensi kritis pada sampel minimal 3 unit (atau 20% batch untuk produksi 15–50 unit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan tingkat penolakan (reject rate) dari 3% ke 15% dalam seminggu langsung tertelusur ke satu lot resin baru yang belum dikalibrasi ulang. Latihan: buat templat tabel QC 8 kolom untuk produksi 20 unit model gigi per hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen mutu ISO 9001 korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap kendali mutu dan mengarah ke finishing Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencetak ulang komponen gagal tanpa mencatat parameter mana yang diubah sehingga masalah yang sama berulang bulan berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Finishing Sekunder, Perakitan, dan Aplikasi Pelapisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik penyelesaian akhir permukaan pasca-cure: pengamplasan basah, pemolesan transparan, pelapisan cat/UV coat, dan metode penyambungan mekanis.</p>
  <details>
  <summary><h3>A. Pengamplasan Basah Bertahap (Wet Sanding) dan Debu Aman</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan bekas kontak support dan garis lapisan halus menggunakan amplas air secara bertahap sambil mencegah debu resin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan grit amplas basah dari kasar ke halus untuk menyiapkan permukaan sebelum pengecatan atau pemolesan.</p>
  <h4>Poin bahasan</h4><p>Wajib pengamplasan basah (&lt;em>wet sanding</em>) untuk mengikat debu halus resin agar tidak terhirup; urutan grit tipikal: 400 → 600 → 800 → 1200 → 2000 (atau hingga 3000 untuk resin bening); penggunaan masker partikulat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Grit amplas (P400–P3000); wet sanding; PPE pernapasan (P95/N95).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bertahap: celupkan amplas & komponen ke air bersih, gosok perlahan memutar tanpa tekanan berlebih, bersihkan lumpur debu antar-perpindahan grit, dan keringkan sempurna sebelum pelapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meratakan bekas titik support medium di bidang datar cukup dimulai dari P400 lalu P800 dan P1200 untuk hasil siap primer cat. Latihan: susun alasan K3 mengapa pengamplasan kering dengan rotary tool berkecepatan tinggi sangat berisiko bagi paru-paru.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan air bekas amplas resin dibahas selaras prinsip limbah Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil pelepasan support Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengamplas kering resin fotopolimer di ruang tertutup tanpa masker karena mengira resin sudah sepenuhnya aman setelah post-cure.</p>
  </details>
  <details>
  <summary><h3>B. Pemolesan Kejernihan Optik pada Resin Transparan (Clear)</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan kejernihan optik seperti kaca pada komponen resin bening melalui kombinasi amplas halus, poles, dan clear coat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode paling efektif (amplas + clear coat vs dipping resin tipis vs vapor/buffer polish).</p>
  <h4>Poin bahasan</h4><p>Mengapa permukaan cetakan bening tampak buram pasca-cuci (mikro-kekasaran menghamburkan cahaya); teknik 1: wet sanding hingga grit 2000–3000 + buffing compound; teknik 2: semprotan 2 lapis clear coat UV gloss; teknik 3: olesan resin bening sangat tipis lalu post-cure [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi optik; indeks bias; clear coat gloss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat jernih: bersihkan permukaan dari debu/lemak → semprot lapisan kabut tipis clear coat akrilik tahan UV dari jarak 20–25 cm → biarkan kering debu → ulangi 1 lapis penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa panduan cahaya (light pipe) yang awalnya buram setelah dicuci IPA berubah nyaris bening sempurna setelah disemprot dua lapis tipis clear coat gloss. Latihan: bandingkan keunggulan dan risiko distorsi dimensi antara melapisi dengan resin cair vs clear coat semprot.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemolesan lensa presisi optik kelas astronomi/laser.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pencegahan yellowing Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot clear coat terlalu tebal sekaligus sehingga cairan mengalir membentuk tetesan buram di sudut bawah.</p>
  </details>
  <details>
  <summary><h3>C. Priming, Pengecatan, dan Pelapisan Pelindung UV</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan daya lekat cat serta melindungi komponen VPP dari degradasi cahaya matahari di lingkungan luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih primer dan cat yang kompatibel dengan permukaan resin akrilat/metakrilat.</p>
  <h4>Poin bahasan</h4><p>Pembersihan minyak/residu sebelum primer; penggunaan <em>filler primer</em> untuk menutup mikro-garis lapisan; pilihan cat akrilik vs lacquer ringan; peran lapisan akhir anti-UV untuk menghambat kerapuhan dan perubahan warna [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Adhesi cat; filler primer; UV blocker topcoat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan pengecatan: (1) cuci sabun ringan & keringkan, (2) semprot 2 lapis tipis filler primer, (3) amplas halus P1000 jika perlu, (4) cat warna, (5) tutup dengan topcoat matte/satin/gloss tahan UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen prototipe putih yang akan dipajang di ruang pamer selama 1 tahun tetap cerah setelah dilapisi topcoat UV satin. Latihan: diagnosis penyebab cat mengelupas membentuk kulit jeruk di atas komponen resin baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik electroplating industri berbahan kimia berat (hanya disebut sebagai opsi sekunder).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketahanan jangka panjang resin standar Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyemprot cat kilap pada permukaan komponen tanpa primer sehingga goresan halus dari support terlihat makin menonjol.</p>
  </details>
  <details>
  <summary><h3>D. Perakitan Mekanis: Threaded Insert, Baut, dan Ulir Cetak</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode penyambungan bongkar-pasang yang kuat pada material resin yang relatif getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan menggunakan ulir cetak langsung, mur tertanam (captive nut), atau lem epoxy.</p>
  <h4>Poin bahasan</h4><p>Kelemahan heat-set insert pada resin thermoset (resin fotopolimer tidak meleleh seperti ABS/PLA sehingga heat-set justru meretakkan atau membakar dinding!); alternatif tepat: <em>captive hex nut</em>, ulir cetak $\ge \text{M4}$ dengan pelumas tipis, atau <em>self-tapping screw</em> dengan pilot hole pas [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Thermoset vs termoplastik; captive nut pocket; pilot hole diameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan desain sambungan: untuk baut M3 bongkar-pasang berulang, rancang slot captive nut heksagonal atau gunakan <em>thread-forming insert</em> tekan dingin dengan lem cyanoacrylate/epoxy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan solder panas untuk menekan brass heat-set insert ke dalam casing resin standar menyebabkan dinding retak radial seketika. Latihan: rancang alternatif lubang pengikat M4 tahan 50 kali buka-tutup pada casing resin tough.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi celah radial mengacu pada Bab 6.D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan toleransi perakitan yang telah diverifikasi di Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang heat-set threaded insert khas cetakan FDM/PLA ke dalam komponen SLA/DLP thermoset.</p>
  </details>
  <details>
  <summary><h3>E. Perekatan Antar-Bagian (Bonding) dan Perawatan Retak Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyambung komponen cetak multi-bagian menggunakan resin cair+lampu UV senter atau perekat struktural dua komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode penyambungan paling kokoh berdasarkan beban mekanik dan kejernihan visual.</p>
  <h4>Poin bahasan</h4><p>Tiga metode bonding: (1) olesan tipis resin cair yang sama + senter UV 405 nm (sambungan hampir tak terlihat, ideal menambal lubang pin kecil), (2) <em>cyanoacrylate</em> (super glue) untuk ikatan cepat statis, (3) <em>two-part epoxy</em> untuk beban geser/benturan tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Senter UV 405 nm; cyanoacrylate; epoxy 2K; shear strength.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP perekatan kuat: amplas ringan kedua permukaan sambung (P400) untuk menambah daya cengkeram mekanis → bersihkan dengan IPA → aplikasikan perekat tipis → jepit (clamp) hingga mengeras penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyambung dua belahan casing besar bervolume melebihi platform dengan lem epoxy 2K menghasilkan kekuatan tarik sambungan lebih merata dibanding olesan resin cair tipis yang tidak ditembus sinar UV ke bagian dalam. Latihan: jelaskan mengapa metode 'lem resin cair + senter UV' gagal mengeras di bagian tengah sambungan resin berwarna hitam.</p>
  <h4>Batas Cakupan</h4><p>Peringatan: pastikan area perekatan resin cair berada di ruang berventilasi dan memakai sarung tangan nitril.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti perancangan sumbat (plug) lubang drainase Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai lem resin cair terlalu tebal di sela komponen gelap lalu mengira bagian dalam sudah mengeras sempurna hanya karena tepi luar sudah kering.</p>
  </details>
  <details>
  <summary><h3>F. Sealing Permukaan dan Persiapan Komponen untuk Uji Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Menutup porositas permukaan dan memeriksa kesiapan akhir komponen sebelum diserahkan ke pengguna atau dirakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan pemeriksaan akhir (final sign-off) pada aspek fungsional, visual, dan keselamatan sentuh.</p>
  <h4>Poin bahasan</h4><p>Kesiapan kontak kulit (komponen harus <em>fully cured</em> dan bebas bau monomer tajam); pelapisan sealant untuk ketahanan air/oli ringan pada jig pabrik; pengecekan ulang fungsi engsel/baut pasca-pengecatan (ketebalan lapisan cat 0,05–0,10 mm memengaruhi celah!) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan film cat; sealant tahan kimia; final acceptance test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist final: (1) tidak ada area lengket/berminyak, (2) seluruh support bersih rata, (3) celah gerak tetap lancar pasca-pelapisan, (4) catatan batch QC Bab 15.E terlampir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: engsel print-in-place dengan celah 0,25 mm macet total setelah disemprot tiga lapis primer+cat setebal total 0,15 mm di masing-masing dinding. Latihan: hitung ulang celah CAD minimal jika diketahui dua sisi akan dilapisi cat total 0,08 mm per sisi.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi medis/kontak makanan tetap berada di luar cakupan sertifikasi buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian pemrosesan komponen sebelum pembahasan K3 Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan ketebalan lapisan primer dan cat pada permukaan pasangan slip-fit presisi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keselamatan Kerja, Penanganan Limbah Resin, dan Perawatan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan protokol K3 wajib saat menangani resin fotopolimer dan pelarut mudah terbakar, pengelolaan limbah sesuai aturan, serta jadwal perawatan mesin.</p>
  <details>
  <summary><h3>A. Bahaya Kesehatan Resin Fotopolimer dan APD Wajib</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi risiko sensitisasi kulit (dermatitis kontak alergi), iritasi mata, dan uap VOC dari resin cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan alat pelindung diri (APD) yang tepat saat menuang, mencuci, dan melepas cetakan resin.</p>
  <h4>Poin bahasan</h4><p>Karakteristik bahaya berdasarkan SDS (Safety Data Sheet): sensitizer kulit kuat (reaksi alergi kumulatif yang tidak dapat disembuhkan), iritan mata serius, dan emisi senyawa organik volatil (VOC) [S2]; APD wajib: sarung tangan <strong>nitril</strong> (bukan lateks tipis yang ditembus monomer!), kacamata keselamatan (splash goggles), respirator cartridge organik bila ruang terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>SDS/MSDS; dermatitis kontak alergi; sarung tangan nitril (tebal 4–6 mil); VOC.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP kontak darurat: bila resin terkena kulit, segera cuci dengan air mengalir dan sabun selama beberapa menit (jangan memakai IPA untuk mencuci kulit karena justru membantu monomer menyerap ke pori!). Bila terkena mata, bilas 15 menit dan segera cari bantuan medis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator yang terbiasa menyentuh resin tanpa sarung tangan selama 6 bulan bisa tiba-tiba mengalami ruam melepuh parah seumur hidup akibat sensitisasi kumulatif. Latihan: jelaskan mengapa sarung tangan lateks dapur tidak layak digunakan untuk menangani resin fotopolimer.</p>
  <h4>Batas Cakupan</h4><p>Rujukan hukum tetap mengacu pada SDS resmi produsen resin masing-masing.</p>
  <h4>Keterkaitan</h4><p>Berlaku lintas seluruh proses Bab 5 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membilas kulit yang terkena tumpahan resin memakai isopropil alkohol (IPA) alih-alih sabun dan air mengalir.</p>
  </details>
  <details>
  <summary><h3>B. Ventilasi Ruang Kerja, Filtrasi Karbon, dan Keamanan Pelarut</h3></summary>
  <p><strong>Catatan:</strong> Merancang sirkulasi udara aman dan pengendalian risiko kebakaran saat menyimpan atau menggunakan isopropil alkohol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata ventilasi lokal (exhaust) dan titik penyimpanan pelarut sesuai kaidah keselamatan kebakaran.</p>
  <h4>Poin bahasan</h4><p>Perbedaan filtrasi sirkulasi ulang (karbon aktif mini di dalam printer) vs pembuangan udara keluar (&lt;em>external ducting/exhaust</em>); sifat mudah terbakar IPA (titik nyala 12 °C, uap lebih berat dari udara); larangan sumber percikan api/pemanas terbuka di dekat wadah cuci terbuka [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ACH (Air Changes per Hour); karbon aktif; titik nyala (flash point); kabinet bahan mudah terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman penataan ruang: (1) pastikan wadah IPA selalu tertutup rapat saat tidak dipakai, (2) pasang saluran buang ke luar ruang bila operasional harian tinggi, (3) sediakan alat pemadam api ringan (APAR) kelas B/CO₂ di dekat area cuci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meninggalkan bak cuci IPA 5 liter terbuka di ruang tertutup berukuran $3\times3\text{ m}$ bersama stopkontak longgar menciptakan risiko uap mudah terbakar sekaligus pusing bagi operator. Latihan: evaluasi kelemahan mengandalkan filter karbon mini internal tanpa mengganti butiran karbonnya selama 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit K3 gedung atau sertifikasi NFPA/local fire code resmi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur cuci aman pada Bab 13.A–13.C.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan printer dan bak IPA terbuka di kamar tidur atau ruangan tanpa pertukaran udara.</p>
  </details>
  <details>
  <summary><h3>C. Pengelolaan dan Pembuangan Limbah Resin, Tisu, dan Pelarut</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh limbah terkontaminasi resin (cair, sarung tangan, tisu, dukungan, air bilas) ditangani secara bertanggung jawab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan limbah resin cair/B3 dari limbah padat resin yang telah di-cure penuh.</p>
  <h4>Poin bahasan</h4><p>Prinsip utama: resin cair, lumpur resin, dan pelarut kotor beracun bagi kehidupan akuatik dan <strong>dilarang keras</strong> dibuang ke saluran air/wastafel [S2]; tisu, sarung tangan, dan saringan bekas resin wajib dijemur UV/post-cure penuh hingga mengeras kering sebelum dibuang sesuai peraturan sampah lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fully cured solid waste; limbah B3 cair; penguapan/penyerahan ke pengolah berizin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur limbah 4 kategori: (1) <em>Support & gagal cetak</em>: cure UV penuh → limbah padat; (2) <em>Tisu/sarung tangan</em>: letakkan di nampan bening → sinari UV hingga tak lengket → buang; (3) <em>Botol resin kosong</em>: tiriskan, buka & cure sisa tipis di dalam; (4) <em>IPA kotor/air resin water-washable</em>: endapkan & saring atau serahkan ke fasilitas limbah kimia berizin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sarung tangan nitril bernoda resin cair yang langsung dilempar ke tong sampah biasa dapat mengontaminasi pekerja pengangkut sampah. Latihan: susun poster SOP 4 kotak pemilahan limbah untuk ruang cetak bersama.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum pembuangan akhir mengikuti regulasi lingkungan hidup daerah/nasional setempat.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan daur ulang IPA Bab 13.E dan peringatan water-washable Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menuang sisa botol resin atau air bilas <em>water-washable</em> ke kloset/wastafel dengan alasan jumlahnya hanya sedikit.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Tumpahan Resin (Spill Response) pada Layar & Meja</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan langkah pemulihan cepat saat terjadi kebocoran film FEP atau botol tumpah agar mesin tetap selamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membersihkan tumpahan resin cair dari meja maupun permukaan layar LCD tanpa menggores lapisan optik.</p>
  <h4>Poin bahasan</h4><p>Tumpahan kecil di meja (lap dengan tisu, bersihkan akhir dengan IPA, sinari UV sisa mikro); tumpahan pada layar LCD akibat film bocor (cabut listrik segera, serap hati-hati dengan tisu tanpa menggosok keras, bersihkan sisa cairan, untuk resin terlanjur mengeras gunakan kain hangat/IPA dan scraper plastik lembut) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Spill kit; plastic razor blade; screen protector LCD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan terbaik: pasang <em>screen protector</em> pelindung transparan tipis di atas layar LCD MSLA; taruh mesin di dalam baki silikon tahan tumpahan (&lt;em>silicone drip mat</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelindung layar tipis seharga beberapa dolar menyelamatkan panel LCD ratusan dolar saat film FEP robek dan menumpahkan 80 ml resin di tengah malam. Latihan: urutkan 5 langkah darurat saat melihat genangan resin di sekitar dasar tangki ketika cetak baru selesai.</p>
  <h4>Batas Cakupan</h4><p>Pembongkaran komponen internal terkena resin cair wajib merujuk dukungan teknis pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan keras yang dibahas di Bab 11.A dan Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Mengikis resin yang mengeras di permukaan layar kaca LCD menggunakan silet logam tajam bersudut curam sehingga menggores lapisan polarisator.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Perawatan Preventif Mesin dan Penggantian Film FEP</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kalender perawatan berkala untuk sumbu Z, kipas pendingin, layar LCD, serta prosedur penggantian film tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan inspeksi bulanan dan mengganti film FEP/nFEP dengan ketegangan merata.</p>
  <h4>Poin bahasan</h4><p>Komponen aus utama: film FEP/nFEP/ACF (ganti bila berlubang, tergores dalam, keruh parah, atau kendur kehilangan tegangan); pelumasan berkala leadscrew sumbu Z dengan gemuk PTFE/litium putih; pembersihan debu kisi kipas LED/pendingin [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Maintenance interval (mingguan/bulanan/500 jam); ketegangan film; PTFE grease.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ganti FEP: (1) bersihkan bingkai baut, (2) pasang film baru dengan pelindung plastik dilepas kedua sisi, (3) beri spacer kecil (tutup botol/busa) bila disyaratkan pabrikan agar film sedikit lentur, (4) kencangkan baut secara silang/bintang bertahap, (5) uji kebocoran dengan air atau IPA sebelum menuang resin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji kebocoran selama 10 menit di atas tisu putih kering setelah mengganti film tangki memastikan tidak ada tetesan mikro yang merusak layar LCD saat cetak pertama. Latihan: susun jadwal perawatan preventif 3 kolom (harian, bulanan, per 500 jam) untuk satu unit printer DLP.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup servis rangkaian daya tegangan tinggi proyektor DLP.</p>
  <h4>Keterkaitan</h4><p>Menjamin kestabilan hasil kalibrasi Bab 8 dan mencegah cacat mekanis Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Melepas film FEP baru tanpa mencabut lapisan plastik pelindung tipis di kedua permukaannya sehingga hasil cetak kabur total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Aplikasi: Perhiasan, Dental, dan Prototipe Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis seluruh alur kerja SLA/DLP ke dalam tiga studi kasus industri utama: perhiasan (castable), dental (model & panduan ringkas), dan prototipe teknik presisi.</p>
  <details>
  <summary><h3>A. Studi Kasus Perhiasan: Cincin Filigree dengan Resin Castable</h3></summary>
  <p><strong>Catatan:</strong> Merancang alur cetak-tuang cincin berdetail sangat halus dari pemilihan mesin hingga evaluasi hasil cor logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai pilihan resolusi, resin, orientasi, support, dan syarat burnout untuk perhiasan.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan detail: cakar (&lt;em>prong</em>) 0,5–0,7 mm dan ukiran mikro; pilihan DLP pixel pitch $\le 35\,\mu\text{m}$ atau SLA presisi tinggi pada lapisan $25\,\mu\text{m}$; pemakaian resin <em>castable</em> bebas abu (Subbab 5.C); orientasi batang cincin miring dengan support di sisi dalam lingkar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prong thickness; shrinkage loss factor; burnout curve; investment casting.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur terpadu: kompensasi susut total (resin + pengecoran logam) → cetak $25\,\mu\text{m}$ → cuci IPA bersih 2 tahap → keringkan tanpa residu → post-cure sesuai panduan resin castable (beberapa wax-resin perlu cure singkat/khusus!) → burnout tungku bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meletakkan support light ($0,20\text{ mm}$) di lingkar dalam dan alas bawah batu menjaga wajah atas dan ukiran filigree tetap sempurna tanpa perlu pengamplasan agresif. Latihan: rancang orientasi cetak batch 12 cincin sekaligus pada bidang DLP $96\times54\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Proses metalurgi peleburan emas/perak tidak dibahas rinci (ranah teknik pengecoran).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.B, 5.C, 7.A, dan 9.C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan post-cure terlalu lama dan bersuhu tinggi pada resin castable berbasis lilin sehingga pola retak saat dimasukkan ke gips investasi.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus Dental: Model Lengkung Gigi dan Alur Lab (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip VPP pada pembuatan model studi/kerja gigi dengan akurasi tinggi dan konsistensi antar-batch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan alur produksi model gigi berongga (hollow), kalibrasi dimensi, dan batas regulasi klinis.</p>
  <h4>Poin bahasan</h4><p>Prioritas utama: keakuratan oklusi dan tepi preparasi ($\pm 0,05\text{–}0,10\text{ mm}$); pemakaian resin <em>dental model</em> matte kontras tinggi; pencetakan langsung di platform (&lt;em>flat on plate</em>) atau miring 15–20° dengan drainase bawah; catatan tegas batas regulasi untuk perangkat medis dalam mulut [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Oklusi; dental model matte; hollow base + drain hole; IFU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja: impor scan intraoral (STL bersih) → hollowing 2,5 mm + lubang drainase → slicing $50\,\mu\text{m}$ (atau $25\,\mu\text{m}$ untuk die/mahkota) → cuci 2 tahap → kering total → post-cure terkalibrasi → uji fitting cetakan vacuum-form.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempatkan 6 model lengkung gigi mendatar di atas build plate dengan alas berongga memungkinkan seluruh batch selesai dalam ~55 menit di printer DLP/MSLA berkecepatan tinggi. Latihan: sebutkan perbedaan kritis antara dokumentasi lote untuk model pajangan vs alat pandu bedah (hanya tingkat prinsip).</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas sertifikasi FDA/CE/ISO 10993 atau protokol klinis kedokteran gigi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.E, 5.D, 6.B, dan 15.E.</p>
  <h4>Kesalahan umum</h4><p>Mencetak model gigi padat penuh tanpa hollowing sehingga boros resin, memicu warping alas, dan menyulitkan pelepasan dari plat.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Prototipe Teknik: Rumah Optik & Saluran Mikro</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan parameter SLA/DLP untuk prototipe fungsional yang membutuhkan kerapatan dinding, lubang baut, dan saluran cairan halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan trade-off antara overcure kuat dan keterbukaan saluran mikro internal.</p>
  <h4>Poin bahasan</h4><p>Geometri kritis: rongga saluran berdiameter 0,8–1,2 mm, dinding 1,5 mm, dudukan lensa, dan lubang baut; pemilihan resin tough atau high-temp/clear; risiko print-through (Z-bleed) yang menyumbat saluran horizontal; pentingnya pembilasan IPA paksa dengan syringe [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Micro-channel print-through; flushing syringe; sealing gasket fit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi cetak: orientasikan sumbu saluran mendekati vertikal (atau miring 60–75°) agar atap saluran tidak menyempit karena print-through; turunkan sedikit overcure sambil menjaga $OC \ge 1,6$; wajib bilas saluran dengan semprotan IPA segera setelah cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saluran pendingin internal berdiameter 1,0 mm yang dicetak mendatar ($0^{\circ}$) menyempit menjadi 0,65 mm akibat overcure Z; memiringkannya $45^{\circ}$ menjaganya tetap bersih di $0,96\text{ mm}$. Latihan: hitung dimensi kompensasi lubang jika susut linier terukur 1,18%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada cetak prototipe teknik; pengujian tekanan fluida bertekanan tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2.D (overcure), Bab 6.D (clearance), dan Bab 13.D (bilas dalam).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan model saluran mikro mengering semalaman sebelum dibilas sehingga sisa resin kental terperangkap permanen dan menyumbat jalur.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya Total per Komponen (Unit Economics VPP)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya produksi nyata satu komponen SLA/DLP termasuk resin terbuang/support, penyusutan mesin, IPA, listrik, dan tenaga kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kalkulator biaya sederhana untuk membandingkan produksi internal VPP dengan jasa cetak luar.</p>
  <h4>Poin bahasan</h4><p>Komponen biaya: (1) bahan resin (volume komponen + support + faktor gagal cetak 10%), (2) bahan habis pakai (IPA, film FEP, layar LCD per jam), (3) depresiasi mesin & listrik, (4) waktu operator (setup, cuci, lepas support, finish) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Cost per part; scrap factor (%); amortized consumables.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus ringkas: $C_{\text{unit}} = \frac{V_{\text{res}} \cdot P_{\text{res}}(1 + f_{\text{fail}}) + C_{\text{habis}} + C_{\text{dep}} + C_{\text{op}}}{N_{\text{batch}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen 25 ml (termasuk 6 ml support) dari resin Rp600.000/L ($600\text{ Rp/ml}$) dengan faktor gagal 10% memiliki biaya bahan Rp16.500, namun jika ditambah waktu cuci/finish operator 15 menit dan depresiasi, biaya total nyata bisa 2–3 kali lipat biaya resin saja. Latihan: bandingkan biaya per unit jika kapasitas nesting naik dari 1 menjadi 8 komponen dalam satu kali cetak DLP.</p>
  <h4>Batas Cakupan</h4><p>Angka harga bahan hanya ilustrasi perhitungan; sesuaikan dengan kurs dan pemasok aktual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan optimasi nesting DLP Bab 4.E dan efisiensi IPA Bab 13.B ke keputusan bisnis.</p>
  <h4>Kesalahan umum</h4><p>Menghitung harga jual jasa cetak hanya dari 'volume ml × harga resin' tanpa memasukkan biaya support, gagal cetak, layar LCD, dan tenaga kerja.</p>
  </details>
  <details>
  <summary><h3>E. Keputusan Make-vs-Buy dan Skala Produksi Batch Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas ekonomi antara memiliki printer desktop/industri sendiri vs menggunakan biro jasa cetak atau beralih ke injeksi plastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan titik impas (break-even) jumlah unit saat membandingkan VPP internal terhadap proses lain.</p>
  <h4>Poin bahasan</h4><p>Titik impas investasi mesin vs outsourcing; batas praktis VPP untuk produksi batch kecil (1–200 unit) sebelum biaya tenaga kerja pasca-pemrosesan membuat cetakan injeksi/silikon molding lebih efisien; keunggulan waktu tunggu (lead time) cepat pada iterasi desain [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Break-even volume; lead time; tooling cost vs unit cost.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis cepat: hitung $N_{\text{BEP}} = \frac{C_{\text{alat/mesin}}}{C_{\text{luar}} - C_{\text{internal}}}$. Evaluasi juga kapasitas jam operator untuk pencucian dan finishing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satu unit jasa cetak Rp150.000, biaya internal Rp50.000, dan investasi sistem cuci+cetak+APD Rp12.000.000, titik impas tercapai pada $12.000.000 / 100.000 = 120$ unit. Latihan: identifikasi skenario ketika beralih ke cetakan vakum silikon lebih ekonomis dibanding mencetak 100 unit resin langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas strategi pemasaran atau pembiayaan modal usaha.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis pengambilan keputusan manajerial dari seluruh studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin industri mahal hanya karena volume cetak puncak sesekali tanpa memperhitungkan biaya tetap perawatan dan bahan kadaluarsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Evaluasi Terpadu, Batasan Teknologi, dan Arah Pengembangan VPP</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum batasan mendasar SLA/DLP, arah inovasi industri modern (pencetakan kecepatan tinggi, resin rekayasa), proyek akhir pembaca, serta daftar pustaka terverifikasi.</p>
  <details>
  <summary><h3>A. Batasan Fundamental SLA dan DLP di Dunia Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keterbatasan intrinsik fotopolimerisasi bak terhadap ketahanan cuaca, penuaan UV, rayapan mekanik, dan skala ukuran besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi aplikasi yang sebaiknya dialihkan ke proses manufaktur lain.</p>
  <h4>Poin bahasan</h4><p>Batasan utama: (1) sensitivitas degradasi UV/penuaan jangka panjang, (2) rayapan (&lt;em>creep</em>) di bawah beban statis terus-menerus, (3) keterbatasan volume cetak besar ekonomis dibanding FFF/PBF/CNC, (4) kebutuhan wajib pasca-pemrosesan basah dan limbah kimia [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>UV aging; mechanical creep; scalability ceiling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar saring kelayakan akhir: hindari VPP untuk (a) komponen beban struktural luar ruang tanpa pelapis/penggantian berkala, (b) kontak langsung pangan/medis tanpa sertifikasi penuh, (c) produksi jutaan unit seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klip pengunci panel atap surya luar ruang lebih aman dibuat dari termoplastik tahan UV (ASA injeksi) dibanding resin standar SLA. Latihan: petakan 3 keterbatasan VPP terhadap 3 alternatif proses penggantinya.</p>
  <h4>Batas Cakupan</h4><p>Merupakan evaluasi jujur batas disiplin sesuai kaidah kendali mutu.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus perbandingan proses yang dibuka di Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pencetakan 3D resin dapat menggantikan seluruh proses permesinan CNC dan cetak injeksi untuk segala kondisi beban.</p>
  </details>
  <details>
  <summary><h3>B. Inovasi Modern: Pencetakan Kecepatan Tinggi dan Jendela Oksigen</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan arah perkembangan teknologi modern seperti pelepasan bebas gaya hisap, pencetakan berkelanjutan, dan sistem volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan teknologi komersial mapan (SLA/DLP/MSLA) dari inovasi lanjutan yang masih berkembang.</p>
  <h4>Poin bahasan</h4><p>Konsep pencetakan berkelanjutan (&lt;em>continuous photopolymerization</em> memanfaatkan <em>dead zone</em> oksigen seperti CLIP/DLS); pemanasan resin terintegrasi; tangki pelepasan aktif cepat; perkenalan singkat <em>volumetric AM</em> tingkat konseptual [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Continuous VPP; dead zone; volumetric printing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis tren: evaluasi setiap klaim pemasaran '10× lebih cepat' terhadap syarat resin khusus, batas ukuran penampang, dan biaya total bahan habis pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanfaatan jendela permeabel oksigen meningkatkan kecepatan Z secara drastis pada komponen kecil berpori, namun tetap dibatasi oleh aliran pengisian ulang resin kental. Latihan: bandingkan keunggulan utama DLS/CLIP terhadap MSLA standar untuk produksi komponen elastomer.</p>
  <h4>Batas Cakupan</h4><p>Hanya tinjauan konseptual masa depan; proses berbasis cahaya lain milik Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kembali konsep inhibisi oksigen Bab 2.B ke tren industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka kecepatan cetak laboratorium maksimum berlaku untuk semua bentuk geometri padat dan resin viskositas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Peta Jalan Kompetensi Pembaca dan Proyek Akhir Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Merancang proyek akhir ujung-ke-ujung untuk membuktikan penguasaan seluruh prinsip dari CAD hingga laporan QC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan satu siklus produksi VPP terkalibrasi lengkap dengan dokumentasi teknik.</p>
  <h4>Poin bahasan</h4><p>Tahapan proyek akhir: (1) desain komponen fungsional dengan dinding $\ge 1,2\text{ mm}$, drainase & celah perakitan, (2) kalibrasi eksposur & verifikasi kurva Jacobs, (3) orientasi/support/slicing, (4) cetak–cuci 2 tahap–post-cure, (5) inspeksi dimensi & laporan evaluasi cacat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Deliverable proyek akhir; rubrik penilaian 5 aspek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik kelulusan mandiri: desain manifold (20%), dokumentasi kalibrasi & parameter (20%), efisiensi support & bebas suction cup (20%), akurasi dimensi $\pm 0,15\text{ mm}$ (20%), kepatuhan K3 & pengelolaan limbah (20%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek penutup sensor tahan percikan berengsel dengan dua bagian rakitan dan sumbat ventilasi. Latihan: susun jadwal eksekusi proyek akhir dalam 1 hari kerja (termasuk waktu cetak, cuci, kering, dan cure).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penilaian akademik formal institusi tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh keterampilan Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke pencetakan proyek kompleks tanpa menyimpan catatan parameter kalibrasi dan rencana inspeksi.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Terpadu dan Pemetaan Keterkaitan Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum istilah inti VPP beserta rujukan silang ke rumpun atau buku lain di dalam seri Stepping-Stone.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi batas ilmu antara buku ini dengan buku tetangga dalam rumpun Manufaktur Aditif dan Material.</p>
  <h4>Poin bahasan</h4><p>Glosarium ringkas (VPP, SLA, DLP, MSLA, $C_d$, $D_p$, $E_c$, $OC$, FEP/nFEP/ACF, blooming, suction cup, green-state, post-cure, HDT); peta rujukan ke Buku 16 (proses berbasis cahaya lain/PolyJet/MJF) serta rumpun Polimer & Metalurgi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan lintas buku; glosarium standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi batas seri: bila kebutuhan pembaca menyentuh sintesis monomer → rumpun Polimer; sertifikasi medis → di luar cakupan seri; multi-material jetting → Buku 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang membutuhkan cetak penuh warna multi-material diarahkan langsung dari buku ini ke Buku 16. Latihan: petakan 5 istilah kunci VPP yang sering salah kaprah dipakai di forum komunitas.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat istilah yang sudah dibahas dalam Bab 1–18.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi terminologi seri Blueprint Produksi Ebook.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah 'cure depth' dengan 'layer height' saat mendokumentasikan profil resin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Ketertelusuran Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan seluruh sumber primer dan standar resmi yang diverifikasi dan dirujuk di sepanjang blueprint ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri setiap persamaan, standar uji, dan temuan empiris langsung ke dokumen sumber resminya.</p>
  <h4>Poin bahasan</h4><p>[S1] ISO/ASTM 52900:2021, <em>Additive manufacturing — General principles — Fundamentals and vocabulary</em>, https://cdn.standards.iteh.ai/samples/74514/57d795b6267a427899d7b351598bece2/ISO-ASTM-52900-2021.pdf (Bab 1). [S2] Gibson, I., Rosen, D., Stucker, B., &amp; Khorasani, M. (2021), <em>Additive Manufacturing Technologies</em> (3rd ed., Springer, ISBN 978-3-030-56126-0), https://www.researchgate.net/publication/345215562_Additive_Manufacturing_Technologies (Bab 1–19). [S3] Jacobs, P. F. (1992), <em>Rapid Prototyping &amp; Manufacturing: Fundamentals of Stereolithography</em> (SME, ISBN 978-0-87263-425-1), https://books.google.com/books/about/Rapid_Prototyping_Manufacturing.html?id=HvcN0w1VyxwC (Bab 2–3, 7–8). [S4] NIST/OSTI (2023), <em>Results of an Interlaboratory Study on the Working Curve in Vat Photopolymerization</em>, https://www.osti.gov/servlets/purl/2473631 (Bab 2, 8). [S5] ASTM D638-22, <em>Standard Test Method for Tensile Properties of Plastics</em>, https://storethinghiem.vn/uploads/files/D%20638%20-%2022.pdf (Bab 1, 5, 14–15).</p>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi [S1]–[S5] terpetakan langsung ke bab yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tautan dan kesesuaian klaim: setiap rumus utama ($C_d$, $E_{\max}$, $L_w$) merujuk [S3], taksonomi resmi merujuk [S1], variabilitas pengukuran merujuk [S4], dan uji tarik merujuk [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin memverifikasi asal persamaan $C_d = D_p \ln(E_0/E_c)$ dapat langsung merujuk ke [S3] dan mempelajari variabilitas hasil ukur antar-laboratorium pada [S4]. Latihan: petakan setiap klaim numerik kunci pada proyek akhir Anda ke satu sumber primer terverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat sumber primer dan standar yang benar-benar diverifikasi selama penyusunan blueprint; tidak memuat referensi spekulatif atau sumber fiktif.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketertelusuran bibliografis menyeluruh sesuai standar kendali mutu seri Blueprint Produksi Ebook.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka parameter teknis atau standar pengujian tanpa mencantumkan tahun/edisi sehingga menyulitkan reproduksi oleh pembaca.</p>
  </details>
</details>
