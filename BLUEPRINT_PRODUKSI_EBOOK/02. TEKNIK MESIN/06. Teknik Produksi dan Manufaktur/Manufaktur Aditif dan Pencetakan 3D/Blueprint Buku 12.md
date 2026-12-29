<h1>FDM dan Filamen Termoplastik: Pencetak 3D Sehari-hari</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membedah teknologi <em>Fused Deposition Modeling</em> (FDM) atau <em>Fused Filament Fabrication</em> (FFF) / <em>Material Extrusion</em> (MEX) secara praktis dan kuantitatif: klasifikasi ISO/ASTM 52900:2021, arsitektur gerak (Kartesian, CoreXY, Delta), ekstruder <em>direct-drive</em> versus Bowden, hotend dan nosel, alur CAD/STL/3MF hingga G-code, karakteristik dan parameter lima filamen utama (PLA, ABS/ASA, PETG, Nilon/PA, dan TPU), parameter slicing (<em>layer height, line width, walls, speed, volumetric flow rate, cooling</em>), struktur internal (infill), overhang/bridging/support, orientasi kekuatan anisotropik dan toleransi lubang, diagnosis cacat umum (<em>warping, stringing, delamination, under-extrusion, layer shift</em>), pascaproses (termasuk <em>heat-set insert</em>), serta studi kasus terpadu braket sensor industri. Buku ini tidak membahas kimia polimer mendalam (rumpun Polimer, Keramik, dan Komposit), desain cetakan injeksi (Buku 40), maupun teknologi pencetak 3D non-filamen seperti SLA/DLP, SLS, dan logam SLM (Buku 13 sampai Buku 16).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>Chua, C. K., &amp; Leong, K. F. (2017). <em>3D Printing and Additive Manufacturing: Principles and Applications</em> (ed. ke-5). Singapore: World Scientific. ISBN 978-981-3146-75-4.</li>
  <li>Gibson, I., Rosen, D., Stucker, B., &amp; Khorasani, M. (2021). <em>Additive Manufacturing Technologies</em> (ed. ke-3). Cham, Switzerland: Springer. ISBN 978-3-030-56126-0.</li>
  <li>Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (ed. ke-5). New York, NY: Pearson Education.</li>
  <li>ISO/ASTM International. (2021). <em>ISO/ASTM 52900:2021: Additive manufacturing: General principles: Fundamentals and vocabulary</em> (ed. ke-2). Geneva: ISO/ASTM.</li>
</ul>

<ol>
  <li>Bab 1: Kedudukan FDM/FFF dalam Manufaktur Aditif (6 subbab)</li>
  <li>Bab 2: Arsitektur Mekanik dan Sistem Gerak Printer FDM (5 subbab)</li>
  <li>Bab 3: Alur Data Digital: Dari CAD, STL/3MF, hingga G-code (5 subbab)</li>
  <li>Bab 4: Filamen PLA: Karakteristik, Parameter, dan Aplikasi (5 subbab)</li>
  <li>Bab 5: Filamen ABS dan ASA: Ketahanan Panas dan Tantangan Warping (5 subbab)</li>
  <li>Bab 6: Filamen PETG: Keseimbangan Kekuatan, Suhu, dan Kemudahan (5 subbab)</li>
  <li>Bab 7: Filamen Nilon (PA) dan TPU: Rekayasa Teknik dan Fleksibilitas (5 subbab)</li>
  <li>Bab 8: Parameter Dasar Slicing: Tinggi Lapisan dan Lebar Garis (5 subbab)</li>
  <li>Bab 9: Kecepatan, Suhu, Pendinginan, dan Laju Alir Volumetrik (5 subbab)</li>
  <li>Bab 10: Struktur Internal (Infill): Persentase dan Pola Geometri (5 subbab)</li>
  <li>Bab 11: Overhang, Bridging, dan Struktur Support (5 subbab)</li>
  <li>Bab 12: Orientasi Cetak, Anisotropi Kekuatan, dan Toleransi Dimensi (5 subbab)</li>
  <li>Bab 13: Diagnosis Masalah Lapisan Pertama, Adhesi, dan Warping (5 subbab)</li>
  <li>Bab 14: Diagnosis Stringing, Oozing, Blobs, dan Zits (5 subbab)</li>
  <li>Bab 15: Diagnosis Layer Delamination, Under-Extrusion, dan Cacat Mekanik (5 subbab)</li>
  <li>Bab 16: Pascaproses, Perakitan, dan Penyempurnaan Permukaan (5 subbab)</li>
  <li>Bab 17: Studi Kasus Terpadu: Mencetak Braket Sensor Industri (5 subbab)</li>
  <li>Bab 18: Rangkuman Parameter, Daftar Periksa Mutu, dan Jembatan Seri AM (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Kedudukan FDM/FFF dalam Manufaktur Aditif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memposisikan Fused Deposition Modeling (FDM) atau Fused Filament Fabrication (FFF) dalam klasifikasi resmi ISO/ASTM 52900:2021 sebagai proses ekstrusi material termoplastik, serta memetakan batas cakupan Buku 12 terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Definisi Manufaktur Aditif dan Klasifikasi Material Extrusion</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A membahas definisi manufaktur aditif dan klasifikasi material extrusion secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep pembentukan benda lapis demi lapis dari model 3D digital dan posisi FDM/FFF sebagai kategori ekstrusi material (ISO/ASTM 52900, 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan mendasar manufaktur aditif (penambahan) versus subtraktif (pemotongan) dan formatif (cetakan).</li><li>Istilah resmi ISO/ASTM 52900: Material Extrusion (MEX).</li><li>Mengapa FDM adalah merek dagang terdaftar Stratasys sementara FFF adalah istilah umum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Volume benda hasil cetak secara sederhana mendekati $V_{\text{benda}} = \sum_{k=1}^{L} A_k \cdot h$, dengan $A_k$ luas penampang lapisan ke-$k$ dan $h$ tinggi lapisan (layer height).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Siapkan model 3D CAD padat (solid) dan ekspor ke berkas jaring segitiga (STL/3MF). (2) Potong model secara digital (slicing) menjadi irisan lapisan setebal $h$. (3) Konversi lintasan irisan menjadi perintah gerak G-code.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kubus setinggi $H = 20$ mm dicetak dengan tinggi lapisan $h = 0,2$ mm sehingga membutuhkan $L = 20 / 0,2 = 100$ lapisan. Jika $h$ diubah menjadi $0,1$ mm, jumlah lapisan naik dua kali menjadi $200$ lapisan. Latihan: hitung jumlah lapisan untuk objek setinggi $36$ mm pada $h = 0,15$ mm (jawaban: $240$ lapisan).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dasar ekstrusi filamen polimer. Teknologi resin (SLA/DLP), serbuk (SLS), dan logam berada di Buku 13 sampai Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi keseluruhan arsitektur mesin Bab 2 dan parameter proses Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut seluruh jenis pencetakan 3D sebagai 'FDM' padahal mesin resin bekerja lewat fotopolimerisasi cair, bukan ekstrusi filamen.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Singkat FDM dari Paten Awal hingga Ekosistem Desktop</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B membahas sejarah singkat fdm dari paten awal hingga ekosistem desktop secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri evolusi FDM sejak akhir 1980-an hingga berakhirnya paten inti yang memicu ledakan printer 3D desktop terjangkau (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Pengembangan awal FDM oleh Scott Crump untuk prototipe cepat industri.</li><li>Gerakan sumber terbuka RepRap dan demokratisasi desain mekanik/firmware.</li><li>Peralihan fungsi modern dari sekadar prototipe visual menuju perkakas bantu (jig/fixture) dan suku cadang fungsional.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; pemetaan kronologis tonggak perkembangan teknologi ekstrusi filamen.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bedakan kelas printer desktop hobi, kelas prosumer tertutup (enclosed), dan kelas industri bersuhu ruang tinggi. (2) Cocokkan jenis kebutuhan rekayasa dengan kelas mesin yang memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel teknik memakai printer desktop terbuka untuk membuat dudukan cek cepat (fixture) berbahan PLA dalam $3$ jam dibanding menunggu pemesinan luar $5$ hari. Latihan: mengapa printer beruang cetak tertutup diperlukan ketika beralih dari prototipe PLA ke komponen ABS (jawaban: menjaga suhu lingkungan hangat agar komponen tidak melengkung atau retak akibat susut termal)?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan historis ringkas relevan dengan FDM/FFF.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca memahami ragam konstruksi rangka mesin pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan akurasi dan ketahanan suhu printer terbuka murah setara mesin industri beruang cetak berinsulasi.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan, Keterbatasan, dan Batas Ekonomi FDM/FFF</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C membahas keunggulan, keterbatasan, dan batas ekonomi fdm/fff secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi secara jujur kapan FDM/FFF unggul dibandingkan pemesinan CNC atau cetak injeksi (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan: biaya alat dan bahan rendah, bebas cetakan mahal untuk volume kecil, mudah membuat rongga dalam.</li><li>Keterbatasan: sifat mekanis anisotropik (lebih lemah antar-lapisan), tekstur bergaris tangga (stair-stepping), dan kecepatan produksi rendah untuk volume ribuan.</li><li>Penentuan titik impas sederhana antara cetak 3D dan cetak injeksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya per unit cetak injeksi mendekati $C_{\text{inj}}(Q) = \frac{C_{\text{cetakan}}}{Q} + c_v$, sementara FDM relatif tetap $C_{\text{FDM}} \approx c_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Estimasikan biaya pembuatan cetakan injeksi ($C_{\text{cetakan}}$) dan biaya variabel ($c_v$). (2) Bandingkan dengan biaya satu unit cetak FDM ($c_f$). (3) Cari jumlah titik impas $Q^* = \frac{C_{\text{cetakan}}}{c_f - c_v}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetak injeksi butuh cetakan Rp30 juta dengan biaya bahan Rp10.000/unit, sedangkan FDM berbiaya Rp60.000/unit tanpa cetakan. Titik impasnya adalah $Q^* = 30.000.000 / (60.000 - 10.000) = 600$ unit. Di bawah $600$ unit, FDM lebih hemat; di atasnya, cetak injeksi lebih murah. Latihan: hitung $Q^*$ jika biaya cetakan Rp20 juta, $c_v =$ Rp10.000, dan $c_f =$ Rp50.000 (jawaban: $500$ unit).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan biaya produksi tingkat dasar. Perancangan cetakan injeksi penuh dibahas di cabang Pengecoran dan Pembentukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman pemilihan proses sebelum mendalami bahan filamen di Bab 4–7.</p>
  <h4>Kesalahan umum</h4><p>Mencetak $5.000$ buah casing plastik identik menggunakan printer FDM tunggal sehingga biaya dan waktu menjadi tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan Buku 12 dalam Rumpun Manufaktur Aditif</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D membahas batas cakupan buku 12 dalam rumpun manufaktur aditif secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan lingkup bahasan Buku 12 dan memisahkannya dari kimia polimer mendalam serta proses AM non-filamen (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Buku 12 fokus pada prinsip kerja FDM/FFF, filamen umum (PLA, ABS, PETG, nylon, TPU), parameter slicing, infill/support, dan perbaikan cacat cetak.</li><li>Kimia sintesis polimer mendalam berada di rumpun Polimer, Keramik, dan Komposit.</li><li>Teknologi AM lain (SLA, SLS, SLM/DMLS) berada di Buku 13 sampai Buku 16.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan batasan disiplin menjaga kedalaman teknis tanpa pengulangan antar-buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rujuk Buku 12 saat menyetel printer filamen atau memilih antara PLA, PETG, ABS, nilon, dan TPU. (2) Rujuk rumpun material bila perlu menganalisis struktur molekul rantai polimer.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika insinyur ingin mengetahui suhu nosel aman untuk mencetak TPU dan cara menghilangkan stringing, ia merujuk Buku 12 Bab 6 dan Bab 14. Latihan: sebutkan rumpun rujukan jika dibutuhkan analisis kimia polimerisasi asam laktat pembentuk PLA (jawaban: rumpun Polimer, Keramik, dan Komposit).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan navigasi cakupan seri buku.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Buku 12 sebagai pintu masuk utama Manufaktur Aditif sebelum Buku 13–16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengaplikasikan aturan support dan pencucian resin cair SLA ke printer filamen FDM.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Ujung-ke-Ujung dari CAD hingga Komponen Siap Pakai</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E membahas alur kerja ujung-ke-ujung dari cad hingga komponen siap pakai secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan enam tahap baku proses cetak FDM dari berkas digital sampai pascaproses ringan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 1: pemodelan 3D CAD atau pemindaian digital.</li><li>Tahap 2: ekspor format jaring (STL/3MF) dan pemeriksaan keutuhan (manifold/watertight).</li><li>Tahap 3: slicing (orientasi, tinggi lapisan, infill, support, suhu, kecepatan).</li><li>Tahap 4–6: persiapan alas cetak, eksekusi cetak lapis demi lapis, serta pelepasan support dan pascaproses.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total waktu produksi aktual: $T_{\text{total}} = t_{\text{slice}} + t_{\text{panas}} + t_{\text{cetak}} + t_{\text{dingin}} + t_{\text{pasca}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan model 3D tidak memiliki lubang permukaan atau dinding terbalik. (2) Lakukan pratinjau lapisan demi lapisan di slicer untuk menangkap bagian melayang. (3) Pastikan alas bersih dan rata sebelum memulai pemanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu komponen mekanis butuh $t_{\text{slice}} = 5$ menit, $t_{\text{panas}} = 6$ menit, $t_{\text{cetak}} = 140$ menit, $t_{\text{dingin}} = 15$ menit, dan $t_{\text{pasca}} = 14$ menit. Total waktu pengerjaan nyata adalah $5 + 6 + 140 + 15 + 14 = 180$ menit ($3$ jam), bukan hanya $140$ menit waktu mesin. Latihan: hitung total waktu jika waktu cetak $90$ menit dan seluruh tahap lain tetap ($30$ menit) (jawaban: $120$ menit atau $2$ jam).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan alur proses keseluruhan; detail parameter slicing dan pascaproses diuraikan di Bab 8 hingga Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja praktis seluruh bab dalam Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat estimasi durasi slicer di komputer tanpa menambahkan waktu pemanasan, pendinginan alas, dan pembersihan support.</p>
  </details>
  <details>
  <summary><h3>F. Keselamatan Dasar Ruangan Cetak 3D (Suhu, Asap, dan Listrik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.F membahas keselamatan dasar ruangan cetak 3d (suhu, asap, dan listrik) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kaidah keamanan kerja dasar saat mengoperasikan printer filamen yang menggunakan pemanas listrik bersuhu tinggi dan termoplastik meleleh (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Risiko luka bakar dari nosel ($190$–$300\,^\circ\text{C}$) dan alas panas ($50$–$110\,^\circ\text{C}$).</li><li>Risiko emisi partikel halus (UFP) dan senyawa organik volatil (VOC) terutama dari ABS dan nilon.</li><li>Keamanan kelistrikan: pastikan daya cukup, kabel rapi, dan tersedia detektor asap di ruang kerja.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas jarak aman tangan dari ujung nosel aktif dan ventilasi ruang kerja dijaga terus-menerus selama proses cetak berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempatkan printer di ruang berventilasi baik atau gunakan ruang cetak tertutup dengan saringan HEPA/karbon aktif. (2) Jangan pernah menyentuh nosel atau alas sebelum suhu turun aman. (3) Periksa konektor daya pemanas secara berkala agar bebas tanda gosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mencetak ABS pada suhu nosel $245\,^\circ\text{C}$ di ruang kecil tertutup tanpa saringan udara, pekerja melaporkan bau tajam menyengat. Solusi wajib adalah memindahkan printer ke enclosure dengan exhaust udara ke luar atau filter karbon aktif-HEPA. Latihan: mengapa detektor asap dan APAR ringan penting di dekat area deretan printer 3D (jawaban: mesin memiliki elemen pemanas daya tinggi yang berjalan berjam-jam tanpa pengawasan langsung)?</p>
  <h4>Batas Cakupan</h4><p>Keselamatan operasional dasar tingkat laboratorium/bengkel. Standar emisi industri resmi merujuk regulasi K3 lingkungan.</p>
  <h4>Keterkaitan</h4><p>Wajib dipahami sebelum mengoperasikan perangkat keras Bab 2 dan bahan bersuhu tinggi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan deretan printer ABS di ruang tidur tertutup tanpa ventilasi pembuangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Mekanik dan Sistem Gerak Printer FDM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah komponen utama mesin FDM/FFF (rangka, sistem gerak Kartesian/CoreXY/Delta, ekstruder direct-drive vs Bowden, hotend, alas cetak, dan sensor perataan) beserta pengaruhnya terhadap mutu cetak.</p>
  <details>
  <summary><h3>A. Kinematika Gerak: Kartesian, CoreXY, dan Delta</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A membahas kinematika gerak: kartesian, corexy, dan delta secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga arsitektur gerak utama printer 3D desktop dari sisi kecepatan, ketelitian, dan kemudahan perawatan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Kartesian (bed-slinger): mudah dipahami dan murah, namun alas bergerak maju-mundur membatasi kecepatan untuk benda tinggi.</li><li>CoreXY: sabuk berpotongan meminimalkan massa gerak kepala cetak sehingga sangat cepat dan kaku.</li><li>Delta: tiga lengan vertikal cocok untuk benda tinggi silindris dengan akselerasi cepat, namun kalibrasi lebih rumit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya inersia alas cetak atau kepala cetak proporsional terhadap $F = m \cdot a$; pengurangan massa bergerak $m$ memungkinkan percepatan $a$ lebih tinggi tanpa getaran (ringing).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa tinggi dan kecepatan target benda yang paling sering dicetak. (2) Pilih Kartesian untuk kemudahan belajar/biaya hemat, CoreXY untuk kecepatan dan enclosure mudah, atau Delta untuk komponen tinggi ramping.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah komponen menara ramping setinggi $220$ mm sering bergoyang saat dicetak cepat di printer Kartesian tipe alas gerak. Pindah ke printer CoreXY (alas hanya turun perlahan di sumbu Z) langsung menghilangkan goyangan tersebut. Latihan: mengapa printer CoreXY jauh lebih mudah ditutup dengan dinding enclosure rapat (jawaban: rangka berbentuk kubus penuh dengan dinding rata di keempat sisi)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kinematika gerak. Perhitungan desain motor stepper dan kontrol PID merujuk Bidang 04 dan cabang Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas kecepatan cetak realistis pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mendorong printer alas gerak mencetak sangat cepat pada model tinggi ramping sehingga mutu permukaan bergelombang parah.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Ekstruder: Direct-Drive versus Bowden</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B membahas sistem ekstruder: direct-drive versus bowden secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan posisi motor pendorong filamen langsung di kepala cetak (direct-drive) versus terpisah lewat selang PTFE (Bowden) (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Direct-drive: kendali dorong-tarik filamen sangat presisi dan unggul untuk filamen lentur (TPU), namun kepala cetak lebih berat.</li><li>Bowden: kepala cetak ringan sehingga gerak X-Y lincah, namun jarak selang panjang menuntut retraction lebih besar dan sulit mencetak filamen sangat lentur.</li><li>Peran roda gigi ganda (dual-gear) untuk mencegah filamen selip.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak retraction tipikal: direct-drive sekitar $0,5$–$2,0$ mm; Bowden sekitar $4,0$–$7,0$ mm (tergantung panjang selang PTFE).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan direct-drive bila sering mencetak TPU atau menuntut detail retraction cepat. (2) Gunakan Bowden pada printer ringan jika fokus pada kecepatan gerak PLA/PETG kaku. (3) Periksa tegangan pegas penjepit filamen secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mencoba mencetak gasket lunak TPU 95A menggunakan sistem Bowden sepanjang $45$ cm, filamen malah tertekuk melilit di dalam roda gigi karena gesekan di selang terlalu tinggi. Beralih ke direct-drive dengan jalur pendek langsung berhasil mulus. Latihan: mengapa jarak retraction pada sistem Bowden jauh lebih panjang dibanding direct-drive (jawaban: untuk menyerap celah gerak bebas dan kelenturan filamen di dalam selang PTFE yang panjang)?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mekanis dasar sistem pengumpan filamen.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi langsung pengaturan anti-stringing pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai retraction $6$ mm pada ekstruder direct-drive sehingga filamen tertarik keluar zona dingin dan menyumbat hotend.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi Hotend, Heat Break, dan Pemilihan Ukuran Nosel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C membahas anatomi hotend, heat break, dan pemilihan ukuran nosel secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan struktur pemanas ujung ekstrusi (heatsink, heat break, blok pemanas, termistor, dan nosel) serta pengaruh diameter nosel terhadap detail dan kecepatan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi heat break: menjaga batas tegas antara zona dingin (padat) dan zona panas (leleh) untuk mencegah penyumbatan (heat creep).</li><li>Perbedaan heat break berlapis PTFE (aman di bawah sekitar $240$–$250\,^\circ\text{C}$) versus all-metal (tahan di atas $260\,^\circ\text{C}$).</li><li>Material nosel: kuningan (konduktivitas tinggi untuk filamen biasa) versus baja keras (tahan aus untuk filamen isi serat karbon).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Luas penampang keluarnya lelehan kira-kira sebanding dengan kuadrat diameter nosel $d_n^2$; pindah dari $0,4$ mm ke $0,6$ mm menaikkan laju volume teoritis hingga $(0,6/0,4)^2 = 2,25$ kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih nosel $0,4$ mm untuk keseimbangan umum detail dan kecepatan. (2) Pilih nosel $0,6$–$0,8$ mm untuk komponen struktur besar agar waktu cetak jauh lebih singkat. (3) Wajib ganti ke nosel baja keras bila mencetak filamen abrasif (serat karbon/kaca).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak pelindung dicetak dalam $10$ jam dengan nosel $0,4$ mm (lebar garis $0,4$ mm, tinggi $0,2$ mm). Beralih ke nosel $0,8$ mm (lebar garis $0,8$ mm, tinggi $0,4$ mm) memperbesar penampang ekstrusi empat kali lipat sehingga durasi cetak turun menjadi sekitar $3$ jam. Latihan: berapa kali lebih besar rasio luas penampang lingkaran nosel $0,8$ mm dibanding $0,4$ mm (jawaban: $(0,8/0,4)^2 = 4$ kali)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi komponen hotend standar. Desain elemen pemanas dan kontrol suhu merujuk cabang Mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan lebar garis dan laju alir volumetrik pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencetak filamen isi serat karbon memakai nosel kuningan biasa sehingga lubang nosel cepat membesar dan rusak hanya dalam satu gulungan.</p>
  </details>
  <details>
  <summary><h3>D. Alas Cetak (Build Plate), Pemanas, dan Permukaan Perekat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D membahas alas cetak (build plate), pemanas, dan permukaan perekat secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jenis alas cetak (PEI bertekstur/halus, kaca borosilikat, BuildTak) dan fungsi pemanas alas untuk menjaga daya rekat lapisan pertama (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>PEI fleksibel bermagnet: mudah melepas benda setelah dingin dengan cara melengkungkan pelat.</li><li>Kaca datar: permukaan bawah sangat halus dan rata untuk bidang presisi, namun butuh lem/semprotan khusus untuk beberapa bahan.</li><li>Pengaruh suhu alas di sekitar suhu transisi gelas ($T_g$) bahan dalam menekan warping.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemuaian dan susut termal linier alas/komponen mengikuti $\Delta L = \alpha \cdot L_0 \cdot \Delta T$, dengan $\alpha$ koefisien muai termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan permukaan alas dari minyak sidik jari memakai alkohol isopropil (IPA) atau sabun cuci piring ringan. (2) Atur suhu alas sesuai jenis filamen (Bab 4–6). (3) Tunggu alas mendingin sebelum mencungkil benda agar lapisan PEI tidak sobek.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencetak PETG langsung di atas kaca polos tanpa lapisan pemisah sering membuat ikatan terlalu kuat hingga mencabut serpihan kaca saat dilepas. Menggunakan pelat PEI bertekstur atau lapisan tipis lem stik sebagai pemisah mencegah kerusakan. Latihan: mengapa minyak sidik jari di atas alas cetak menyebabkan sudut cetakan terlepas (jawaban: membentuk lapisan tipis antilengket yang menghalangi ikatan polimer lapisan pertama)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan dan perawatan alas cetak sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan warping dan adhesi lapisan pertama pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencungkil benda panas berbahan PETG atau nilon menggunakan spatula logam tajam sehingga merusak permukaan alas.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Mekanik Dasar: Perataan Alas dan Z-Offset</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E membahas kalibrasi mekanik dasar: perataan alas dan z-offset secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pentingnya jarak tepat antara ujung nosel dan permukaan alas pada lapisan pertama serta cara kerja sensor auto-bed leveling (ABL) (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan perataan manual (skrup 4 sudut + kertas) dan kompensasi digital mesh (probe induktif/sentuh/load-cell).</li><li>Makna Z-offset: selisih vertikal akurat antara titik picu sensor dan ujung fisik nosel.</li><li>Ciri lapisan pertama ideal: garis saling menyatu rata tanpa celah tipis maupun permukaan kasar berlebih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi celah awal lapisan pertama ideal umumnya sekitar $70\%$–$90\%$ dari tinggi lapisan nominal agar sedikit tergencet menempel kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Panaskan alas ke suhu cetak target sebelum melakukan pengukuran karena pelat memuai saat panas. (2) Jalankan perataan manual atau mesh ABL. (3) Lakukan cetak uji satu lapisan tipis (first-layer patch) sambil menyetel Z-offset halus hingga permukaan halus seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nosel terlalu tinggi $0,15$ mm, garis filamen jatuh bulat terpisah seperti benang dan mudah copot. Jika terlalu rendah $0,15$ mm, nosel menggesek alas dan menahan aliran plastik hingga muncul bunyi klik di ekstruder. Latihan: mengapa pemanasan alas sebaiknya dilakukan sebelum menjalankan mesh auto-leveling (jawaban: agar sensor mengukur bentuk kelengkungan permukaan alas dalam kondisi panas kerja yang sebenarnya)?</p>
  <h4>Batas Cakupan</h4><p>Prosedur kalibrasi mekanik rutin pengguna printer FDM.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum mulai mencetak seluruh eksperimen filamen di Bab 4 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor auto-bed leveling menghilangkan sama sekali kebutuhan menyetel Z-offset manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Alur Data Digital: Dari CAD, STL/3MF, hingga G-code</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana geometri 3D berubah menjadi instruksi gerak dan ekstrusi yang dimengerti printer: format jaring STL vs 3MF, konsep resolusi jaring, perangkat lunak slicer, dan pembacaan baris G-code dasar.</p>
  <details>
  <summary><h3>A. Format Berkas Geometri: Perbandingan STL, OBJ, AMF, dan 3MF</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A membahas format berkas geometri: perbandingan stl, obj, amf, dan 3mf secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan format berkas standar untuk memindahkan model CAD ke slicer beserta kelebihan modern 3MF dibanding STL lama (ISO/ASTM 52900, 2021).</p>
  <h4>Poin bahasan</h4><ul><li>STL: format klasik berbasis kumpulan segitiga permukaan tanpa informasi satuan, warna, atau metadata.</li><li>AMF dan 3MF: format modern yang mendukung informasi satuan milimeter, warna, multi-material, dan kompresi ukuran berkas.</li><li>Kesalahan umum STL: satuan inci tertukar menjadi milimeter atau permukaan terbuka (non-manifold).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada jaring tertutup valid (manifold), setiap sisi segitiga selalu dimiliki bersama oleh tepat $2$ segitiga bersebelahan tanpa celah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ekspor model dari CAD memakai format 3MF bila didukung slicer, atau STL dengan resolusi sudut sedang. (2) Periksa dimensi panjang-lebar-tinggi di slicer segera setelah berkas diimpor. (3) Perbaiki jaring rusak memakai fitur repair sebelum slicing.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu model baut berukuran $10$ mm yang diekspor dengan satuan inci terbaca sebagai $0,39$ unit di STL tanpa satuan sehingga muncul sangat kecil di slicer. Dengan 3MF, satuan `mm` tersimpan langsung di berkas sehingga dimensi tetap $10$ mm akurat. Latihan: sebutkan satu kelemahan utama format STL dibanding 3MF (jawaban: tidak menyimpan informasi satuan, warna, atau parameter multi-material)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format berkas operasional cetak 3D. Pengembangan pustaka parser grafis 3D berada di Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Meneruskan definisi format AMF/STL dari ISO/ASTM 52900:2021 pada Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resolusi segitiga terlalu kasar sehingga lingkaran silinder terlihat bersudut segi banyak saat dicetak.</p>
  </details>
  <details>
  <summary><h3>B. Cara Kerja Perangkat Lunak Slicer dalam Memotong Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B membahas cara kerja perangkat lunak slicer dalam memotong lapisan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tugas inti slicer: memotong jaring 3D dengan bidang horizontal pada tiap kelipatan tinggi lapisan $h$, lalu menghasilkan jalur dinding, isi, dan support (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan area per lapisan menjadi dinding luar/dalam (perimeters/walls), pengisi (infill), dan lantai/atap padat (top/bottom).</li><li>Algoritma penentuan titik pindah nosel (seam) untuk menyembunyikan bekas sambungan lapisan.</li><li>Pemeriksaan pratinjau lintasan (layer preview) untuk mendeteksi anomali sebelum cetak dimulai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika tinggi lapisan diubah dari $h_1$ ke $h_2$, perkiraan perubahan waktu cetak secara kasar berbanding terbalik terhadap rasio tinggi lapisan $\frac{h_1}{h_2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Atur orientasi model di atas alas virtual. (2) Jalankan tombol slice dan geser bilah pratinjau vertikal dari lapisan ke-1 sampai puncak. (3) Periksa apakah terdapat pulau melayang (floating islands) tanpa support di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup kotak yang semula dicetak dengan $h_1 = 0,2$ mm butuh waktu $120$ menit. Bila diturunkan ke $h_2 = 0,1$ mm untuk tampilan lebih halus, jumlah lapisan berlipat dua sehingga perkiraan durasi naik mendekati $240$ menit (belum termasuk gerak non-cetak). Latihan: mengapa memeriksa bilah pratinjau lapisan wajib dilakukan sebelum menekan tombol cetak (jawaban: untuk memastikan tidak ada dinding terlalu tipis yang hilang atau bagian melayang tanpa penyangga)?</p>
  <h4>Batas Cakupan</h4><p>Konsep kerja slicer secara umum tanpa mengunci merek perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk mengatur parameter detail di Bab 8 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim perintah cetak tanpa membuka tab pratinjau hasil slicing.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal Perintah G-code Dasar yang Paling Penting</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C membahas mengenal perintah g-code dasar yang paling penting secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca perintah G-code utama untuk memahami instruksi posisi, suhu, kipas, dan laju ekstrusi yang dikirim ke printer (Groover, 2019).</p>
  <h4>Poin bahasan</h4><ul><li>Gerak: `G0` / `G1` (gerak linear dengan koordinat `X, Y, Z`, ekstrusi `E`, kecepatan `F`).</li><li>Suhu & kalibrasi: `M104`/`M109` (suhu nosel), `M140`/`M190` (suhu alas), `G28` (homing).</li><li>Kipas pendingin: `M106 S255` (kipas $100\%$) dan `M107` (matikan kipas).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai parameter kipas `S` berkisar dari $0$ (mati) hingga $255$ ($100\%$ daya), sehingga daya $50\%$ ditulis sekitar `S127` atau `S128`.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buka berkas G-code di editor teks untuk membaca bagian awal (start G-code) dan akhir (end G-code). (2) Pastikan urutan pemanasan aman (mis. panaskan alas sebelum homing akhir). (3) Jangan mengubah baris koordinat secara manual kecuali paham batas mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris perintah `G1 X50 Y20 E3.2 F1800` memerintahkan nosel bergerak lurus ke koordinat `X=50 mm, Y=20 mm` sambil mendorong filamen hingga nilai `E=3,2 mm` pada kecepatan `1800 mm/menit` ($30$ mm/detik). Latihan: berapa mm/detik kecepatan gerak pada perintah `F3600` (jawaban: $3600 / 60 = 60$ mm/detik)?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman dasar G-code untuk troubleshooting. Pemrograman CNC logam penuh berada di cabang Teknologi Pemesinan dan CNC.</p>
  <h4>Keterkaitan</h4><p>Menjembatani berkas digital slicer dengan kontrol gerak mekanik Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyalin perintah start G-code dari printer lain tanpa memeriksa batas ukuran alas dan sensornya.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Kebutuhan Panjang dan Berat Filamen dari Estimasi Volume</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D membahas menghitung kebutuhan panjang dan berat filamen dari estimasi volume secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan volume filamen yang diekstrusi dengan panjang gulungan dan berat gram untuk memperkirakan kebutuhan bahan serta biaya cetak (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Diameter filamen standar: umumnya $1,75$ mm (dan $2,85$ mm pada beberapa mesin).</li><li>Massa jenis (densitas) khas: PLA $\approx 1,24\text{ g/cm}^3$, ABS $\approx 1,04\text{ g/cm}^3$, PETG $\approx 1,27\text{ g/cm}^3$.</li><li>Pengecekan sisa gulungan sebelum memulai cetak panjang semalaman.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$m = \rho \cdot V, \qquad L_{\text{fil}} = \frac{V}{\pi (d_f/2)^2}$$ dengan $m$ massa (g), $\rho$ densitas ($\text{g/cm}^3$), $V$ volume ($\text{cm}^3$), dan $d_f$ diameter filamen.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca perkiraan volume atau berat dari slicer. (2) Timbang sisa gulungan filamen lalu kurangi berat spul kosong (umumnya $200$–$250$ g). (3) Pastikan sisa filamen bersih lebih besar dari kebutuhan cetak ditambah cadangan $10\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah komponen PLA membutuhkan volume $V = 50\text{ cm}^3$ ($50.000\text{ mm}^3$). Dengan densitas $\rho = 1,24\text{ g/cm}^3$, massanya adalah $50 \times 1,24 = 62$ gram. Untuk filamen $d_f = 1,75$ mm (luas penampang $\pi \times 0,875^2 \approx 2,405\text{ mm}^2$), panjang filamen yang terpakai adalah $50.000 / 2,405 \approx 20.790$ mm ($\approx 20,8$ m). Latihan: hitung massa komponen ABS ($\rho = 1,04\text{ g/cm}^3$) bila volumenya $100\text{ cm}^3$ (jawaban: $104$ gram)?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan estimasi kebutuhan bahan standar.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk manajemen biaya cetak dan perbandingan antar-material Bab 4–7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menimbang berat spul plastik kosong sehingga mengira gulungan masih berisi cukup filamen padahal hampir habis.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi E-Steps (Extrusion Steps) dan Flow Rate</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E membahas kalibrasi e-steps (extrusion steps) dan flow rate secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap perintah dorong $100$ mm filamen di G-code benar-benar menarik tepat $100$ mm filamen fisik guna menghindari under- atau over-extrusion (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan E-steps (mekanik roda gigi motor) dan Flow Rate/Extrusion Multiplier (sifat kental dan diameter filamen).</li><li>Metode uji standar: tandai $120$ mm filamen di atas ekstruder, perintahkan tarik $100$ mm, ukur sisanya.</li><li>Pentingnya kalibrasi aliran ulang tiap kali berganti jenis filamen berbeda (mis. PLA ke TPU).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$E_{\text{baru}} = E_{\text{lama}} \times \frac{100}{L_{\text{aktual}}}$$ dengan $L_{\text{aktual}} = 120 - L_{\text{sisa}}$ (dalam mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri tanda spidol pada jarak $120$ mm dari titik masuk ekstruder. (2) Panaskan nosel lalu jalankan perintah ekstrusi lambat $100$ mm. (3) Ukur sisa jarak dari titik masuk ke tanda spidol; bila tidak tepat $20$ mm, hitung dan perbarui nilai $E_{\text{baru}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan nilai awal $E_{\text{lama}} = 400$ langkah/mm, setelah ekstrusi $100$ mm ternyata sisa jarak masih $25$ mm ($L_{\text{aktual}} = 120 - 25 = 95$ mm). Maka nilai baru yang benar adalah $E_{\text{baru}} = 400 \times (100 / 95) \approx 421,1$ langkah/mm. Latihan: hitung $E_{\text{baru}}$ jika $E_{\text{lama}} = 400$ dan sisa jarak hanya $15$ mm ($L_{\text{aktual}} = 105$ mm) (jawaban: $400 \times 100/105 \approx 381,0$ langkah/mm)?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi mekanik ekstruder dasar tingkat pengguna.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum mendiagnosis cacat under-extrusion di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai E-steps mekanik setiap kali mengganti warna filamen padahal yang perlu diubah adalah Flow Rate di slicer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Filamen PLA: Karakteristik, Parameter, dan Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah PLA (Polylactic Acid) sebagai filamen paling ramah pemula dan serbaguna: sifat mekanis dan termal ringkas, rentang suhu standar, varian PLA+/matte/wood, serta batasan penggunaannya.</p>
  <details>
  <summary><h3>A. Sifat Mekanis, Termal, dan Kemudahan Cetak PLA</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A membahas sifat mekanis, termal, dan kemudahan cetak pla secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan kekakuan tinggi, susut termal sangat rendah, dan alasan PLA menjadi pilihan awal terbaik pada FDM (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Berbahan dasar sumber nabati terbarukan (seperti pati jagung atau tebu) dengan bau ringan saat dilelehkan.</li><li>Kaku dan kuat pada suhu ruang, namun cenderung getas (brittle) saat menerima benturan mendadak.</li><li>Kelemahan utama: suhu transisi gelas ($T_g$) rendah sekitar $55$–$60\,^\circ\text{C}$ sehingga mudah melunak di dalam mobil panas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter cetak khas PLA: nosel $190$–$220\,^\circ\text{C}$, alas $50$–$65\,^\circ\text{C}$, kipas pendingin lapisan $100\%$ setelah lapisan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan PLA untuk prototipe bentuk, wadah meja, maket arsitektur, dan jig kerja suhu ruang. (2) Hindari PLA untuk komponen yang terkena sinar matahari langsung atau dekat mesin panas. (3) Aktifkan kipas pendingin penuh untuk ketajaman detail dan jembatan (bridging).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dudukan ponsel berbahan PLA yang ditinggalkan di dasbor mobil siang hari ($65$–$75\,^\circ\text{C}$) langsung melengkung lembek karena melewati $T_g \approx 60\,^\circ\text{C}$. Solusinya: ganti ke PETG ($T_g \approx 80\,^\circ\text{C}$) atau ABS ($T_g \approx 105\,^\circ\text{C}$). Latihan: sebutkan satu keunggulan utama PLA saat mencetak komponen besar di printer rangka terbuka (jawaban: susut termal sangat rendah sehingga jarang melengkung atau warping)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan karakteristik praktis PLA; kimia sintesis asam laktat di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perbandingan bagi ABS (Bab 5), PETG (Bab 6), dan nilon/TPU (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Memakai PLA untuk komponen penahan beban di dalam ruang mesin atau luar ruangan terik matahari.</p>
  </details>
  <details>
  <summary><h3>B. Menyetel Suhu Nosel, Alas, dan Pendinginan untuk PLA</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B membahas menyetel suhu nosel, alas, dan pendinginan untuk pla secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi suhu dan daya kipas ideal agar lapisan PLA menyatu kuat tanpa stringing atau penurunan sudut menjorok (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Uji menara suhu (temperature tower) untuk menemukan titik manis tiap merek gulungan.</li><li>Pengaturan kipas: mati ($0\%$) pada lapisan pertama untuk daya rekat, lalu naik ke $100\%$ pada lapisan ke-2 atau ke-3.</li><li>Bahaya suhu terlalu rendah (lapisan mudah lepas) versus terlalu tinggi (meleleh dan berserabut).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu optimal spesifik tiap merek ditentukan lewat menara suhu bertahap (mis. $220$ turun ke $190\,^\circ\text{C}$ per selang $5\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai cetak pada suhu tengah rekomendasi kemasan (umumnya $205\,^\circ\text{C}$ nosel, $60\,^\circ\text{C}$ alas). (2) Amati tampilan permukaan, kualitas overhang, dan kekuatan patah jembatan. (3) Kunci profil suhu tersebut untuk merek dan warna filamen yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua gulungan PLA berbeda menunjukkan hasil terbaik berbeda: PLA hitam pekat halus di $200\,^\circ\text{C}$, sedangkan PLA putih matte butuh $210\,^\circ\text{C}$ agar ikatan antar-lapisan tidak lemah. Latihan: mengapa kipas pendingin dimatikan pada lapisan pertama PLA (jawaban: agar lelehan polimer tetap lentur menempel sempurna pada alas cetak dan tidak langsung mengeras menyusut)?</p>
  <h4>Batas Cakupan</h4><p>Panduan penyetelan praktis PLA sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik troubleshooting stringing Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencetak semua merek PLA dengan satu suhu baku tinggi ($225\,^\circ\text{C}$) yang memicu benang tipis dan overhang berantakan.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal Varian Populer: PLA+, Matte, Silk, dan Wood/CF</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C membahas mengenal varian populer: pla+, matte, silk, dan wood/cf secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan modifikasi bahan PLA komersial untuk memilih varian yang tepat bagi tujuan estetika maupun mekanis ringan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>PLA+ / Tough PLA: ditambahkan pengubah ketangguhan agar tidak mudah pecah getas dibanding PLA standar.</li><li>PLA Silk / Matte: mengutamakan tampilan visual kilap atau tanpa garis lapisan, namun daya ikat antar-lapisan sering sedikit lebih lemah.</li><li>PLA isi serat kayu/karbon (composite PLA): kaku dan menarik secara visual, tetapi bersifat abrasif sehingga butuh nosel baja keras.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan varian mempertimbangkan trade-off antara kekuatan mekanis, tampilan permukaan, dan keausan nosel.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan PLA+ untuk komponen klip pegas ringan yang butuh sedikit kelenturan. (2) Gunakan PLA Silk hanya untuk benda hias (hindari beban struktural). (3) Ganti ke nosel baja keras dan ukuran $0,6$ mm untuk PLA berisi serat agar tidak mudah tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket snap-fit PLA biasa patah pada tekukan kedua. Mengganti bahan ke PLA+ menaikkan kelenturan impak ringan sehingga klip dapat dipasang-lepas berulang kali. Latihan: jenis nosel apa yang wajib dipasang jika mencetak PLA berisi serbuk kayu atau serat karbon (jawaban: nosel baja keras atau bahan tahan aus sejenis)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan varian filamen PLA komersial.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan filamen teknik di Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Memakai PLA Silk untuk dudukan pengunci beban karena mengira tampilannya yang mengilap berarti lebih kuat.</p>
  </details>
  <details>
  <summary><h3>D. Penyimpanan PLA dan Sensitivitas Kelembapan Ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D membahas penyimpanan pla dan sensitivitas kelembapan ringan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa walau PLA tidak sehigroskopis nilon, paparan udara lembap berbulan-bulan membuatnya rapuh mudah patah di dalam selang (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Tanda filamen PLA lembap: terdengar bunyi letupan kecil (popping) di nosel, permukaan bergelembung kasar, dan filamen mudah patah saat ditekuk.</li><li>Penyimpanan baik: kantong kedap udara atau kotak kering (dry box) dengan kantong silika gel.</li><li>Suhu pengeringan aman PLA: rendah sekitar $45$–$50\,^\circ\text{C}$ agar filamen di spul tidak saling menempel akibat melampaui $T_g$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu pengering PLA wajib dijaga di bawah $T_g$ ($55$–$60\,^\circ\text{C}$), idealnya $45$–$50\,^\circ\text{C}$ selama $4$–$6$ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan gulungan PLA yang tidak terpakai dalam kantong ziplock bersama silika gel. (2) Uji patah ujung filamen sebelum mencetak; bila sangat getas, keringkan lebih dulu. (3) Gunakan pengering filamen terkendali suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Seseorang mencoba mengeringkan PLA di oven dapur bersuhu $80\,^\circ\text{C}$. Seluruh gulungan langsung melunak melekat menyatu menjadi gumpalan plastik karena jauh melampaui $T_g \approx 60\,^\circ\text{C}$. Latihan: berapa rentang suhu pengeringan yang aman untuk PLA (jawaban: sekitar $45$–$50\,^\circ\text{C}$)?</p>
  <h4>Batas Cakupan</h4><p>Panduan penyimpanan filamen PLA tingkat rumah/bengkel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan penyerapan air lebih parah pada PETG (Bab 6) dan nilon (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan gulungan PLA terbuka di ruang lembap selama setahun lalu menyalahkan printer ketika hasil cetakan penuh bintik dan stringing.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Aplikasi Ideal PLA versus Kapan Harus Pindah Bahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E membahas contoh aplikasi ideal pla versus kapan harus pindah bahan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar keputusan praktis apakah sebuah rancangan komponen cukup memakai PLA atau wajib beralih ke bahan lain (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Ideal PLA: prototipe dimensi, alat bantu perakitan dalam ruang, model edukasi, kotak penyimpanan ringan.</li><li>Pindah bahan ke PETG/ABS: terkena sinar matahari luar ruang, beban gesek/suhu di atas $50\,^\circ\text{C}$, atau butuh ketahanan kimia.</li><li>Pindah ke TPU: membutuhkan penyerap getaran atau bahan elastis seperti ban dan gasket.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas suhu pakai praktis PLA: $T_{\text{operasi}} \le 45\,^\circ\text{C}$ untuk komponen tanpa beban berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa suhu lingkungan kerja maksimum komponen. (2) Evaluasi jenis beban (statis ringan vs benturan/getaran/lentur). (3) Pilih bahan paling mudah dicetak yang tetap aman memenuhi seluruh syarat fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk casing sensor suhu dalam ruangan ber-AC ($25\,^\circ\text{C}$), PLA sangat ideal karena murah, tajam detailnya, dan cepat dicetak. Untuk dudukan lampu luar ruang yang terjemur matahari siang, wajib pindah ke ASA atau PETG. Latihan: mengapa seorang insinyur sering membuat prototipe pertama berbahan PLA meski produk akhirnya kelak berbahan nilon (jawaban: untuk memverifikasi bentuk dan dimensi secara cepat dan murah sebelum mengeluarkan biaya nilon yang jauh lebih mahal)?</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan aplikasi praktis tingkat pengguna.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan PLA dan mengantarkan pembaca ke ABS pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai filamen teknik mahal untuk uji bentuk awal yang sebenarnya cukup memakai PLA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Filamen ABS dan ASA: Ketahanan Panas dan Tantangan Warping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah ABS dan saudaranya ASA yang tahan sinar UV sebagai filamen teknik tahan panas: keuntungan mekanis, syarat ruang cetak tertutup, bahaya emisi asap, serta strategi menekan pelengkungan (warping).</p>
  <details>
  <summary><h3>A. Karakteristik ABS dan Perbedaannya dari ASA</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A membahas karakteristik abs dan perbedaannya dari asa secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketangguhan, ketahanan panas, dan stabilitas cuaca luar ruang antara ABS dan ASA (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>ABS (Acrylonitrile Butadiene Styrene): tahan benturan lebih baik dari PLA, tidak mudah getas, tahan panas hingga $T_g \approx 105\,^\circ\text{C}$.</li><li>Kelemahan ABS: rentan menguning dan rapuh bila terkena sinar UV matahari langsung jangka panjang.</li><li>ASA (Acrylonitrile Styrene Acrylate): sifat mekanis dan suhu serupa ABS tetapi tahan UV dan cuaca luar ruang jauh lebih baik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang parameter cetak khas ABS/ASA: nosel $230$–$260\,^\circ\text{C}$, alas $95$–$110\,^\circ\text{C}$, ruang cetak hangat $40$–$60\,^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih ABS untuk komponen mekanis dalam ruang yang butuh tahan panas dan ketangguhan (mis. casing elektronik panas, braket dalam mobil). (2) Pilih ASA untuk penggunaan luar ruang seperti kotak sensor taman atau komponen eksterior kendaraan. (3) Pastikan printer memiliki enclosure sebelum mulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup kotak sensor luar ruangan berbahan ABS menjadi kusam rapuh setelah $6$ bulan terkena terik matahari. Menggantinya ke ASA dengan ketebalan dinding sama mempertahankan warna dan kekuatan jauh lebih lama. Latihan: sebutkan perbedaan utama antara ABS dan ASA dari sisi lingkungan pemakaian (jawaban: ASA tahan sinar UV dan cuaca luar ruang, sedangkan ABS lebih cocok untuk dalam ruang)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan sifat teknik dasar ABS dan ASA.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan filamen dari Bab 4 (PLA) menuju Bab 6 (PETG).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ABS putih untuk braket eksterior mobil atau atap tanpa perlindungan sinar UV.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Susut Termal Penyebab Warping dan Layer Splitting</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B membahas mekanisme susut termal penyebab warping dan layer splitting secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa benda ABS besar sering melengkung lepas di sudut atau retak membelah antar-lapisan saat dicetak di ruangan terbuka (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Saat plastik panas mendingin terlalu cepat, bagian atas menyusut menarik bagian bawah yang sudah dingin.</li><li>Gaya tarik susut ini mengangkat sudut cetakan dari alas (warping) atau membelah ikatan antar-lapisan (delamination).</li><li>Pentingnya ruang cetak tertutup (enclosure) untuk menjaga suhu merata sehingga pendinginan berlangsung lambat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan termal susut naik tajam mengikuti selisih suhu antara lapisan baru dan udara sekitar: $\Delta T = T_{\text{cetak}} - T_{\text{ruang}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tutup seluruh sisi printer dan biarkan alas panas menghangatkan udara di dalam ruang selama $15$–$30$ menit sebelum mencetak. (2) Matikan atau tekan kipas pendingin lapisan serendah mungkin ($0\%$–$20\%$). (3) Tambahkan brim lebar di sekeliling alas benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak ABS sepanjang $180$ mm di printer terbuka (suhu ruang $25\,^\circ\text{C}$) langsung terangkat $4$ mm di keempat sudutnya. Ketika dipindah ke printer tertutup (suhu ruang $50\,^\circ\text{C}$) dengan brim $8$ mm dan kipas mati, kotak selesai datar sempurna. Latihan: mengapa mematikan kipas pendingin lapisan justru memperkuat ikatan antar-lapisan ABS (jawaban: lapisan di bawah tetap hangat lebih lama sehingga plastik baru melebur menyatu lebih baik)?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme fisika kualitatif susut termal pada FDM.</p>
  <h4>Keterkaitan</h4><p>Mendasari prosedur pencegahan warping menyeluruh pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencetak ABS dengan kipas pendingin menyala $100\%$ di dekat angin AC sehingga benda langsung retak di tengah jalan.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Emisi Asap, Bau, dan Ventilasi Wajib</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C membahas mengelola emisi asap, bau, dan ventilasi wajib secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko kesehatan dari uap stirena/VOC dan partikel ultra-halus (UFP) yang dilepas ABS dan ASA saat dipanaskan serta cara mengendalikannya (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Bau tajam khas ABS saat dicetak menandakan pelepasan uap senyawa organik volatil.</li><li>Filter HEPA menyaring partikel halus padat, sedangkan filter karbon aktif menyerap bau dan gas VOC.</li><li>Penggabungan ruang cetak tertutup + exhaust ke luar ruang atau sirkulasi filter ganda di dalam ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; kepatuhan berbasis ketersediaan sistem filtrasi udara aktif atau pembuangan udara luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hindari duduk berlama-lama di dekat printer ABS terbuka tanpa saringan. (2) Pastikan ruang cetak tertutup memiliki aliran udara keluar melalui filter karbon aktif-HEPA. (3) Ganti pelet karbon aktif secara berkala saat bau mulai tercium kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu laboratorium kampus memasang penutup akrilik pada $4$ printer ABS dan menghubungkan seluruhnya ke kipas exhaust kecil menuju jendela luar, berhasil menghilangkan bau tajam di ruang kerja mahasiswa. Latihan: mengapa filter HEPA saja tidak cukup untuk mengatasi uap kimia ABS (jawaban: HEPA hanya menangkap partikel padat, sedangkan gas VOC butuh karbon aktif atau pembuangan udara keluar)?</p>
  <h4>Batas Cakupan</h4><p>Keselamatan udara ruang kerja skala bengkel/lab. Pengukuran standar kualitas udara kerja merujuk regulasi K3 resmi.</p>
  <h4>Keterkaitan</h4><p>Memperdalam kaidah keselamatan Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Hanya menutup printer dengan kotak plastik tanpa menyaring udara lalu menghirup langsung seluruh uap saat membuka pintu setelah cetak selesai.</p>
  </details>
  <details>
  <summary><h3>D. Pascaproses Penghalusan Uap Aseton untuk ABS/ASA</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D membahas pascaproses penghalusan uap aseton untuk abs/asa secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan prinsip penghalusan permukaan kimiawi ABS menggunakan uap aseton secara aman untuk menghilangkan garis lapisan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Aseton mampu melarutkan permukaan luar ABS/ASA secara tipis dan meratakannya menjadi kilap halus.</li><li>Kelebihan: permukaan halus kedap air ringan dan tampak mirip produk cetak injeksi.</li><li>Bahaya kritis: aseton sangat mudah terbakar dan uapnya berisiko bagi pernapasan; wajib di luar ruang/ruang asam tanpa sumber api.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu paparan singkat menjaga agar sudut tajam dan toleransi dimensi lubang kecil tidak ikut meleleh kabur.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan tidak ada api, percikan listrik, atau pemanas aktif di dekat area. (2) Gunakan sarung tangan tahan bahan kimia dan ventilasi terbuka. (3) Gantung benda di atas kertas tisu basah aseton dalam wadah tertutup rapat selama beberapa menit sambil terus dipantau, lalu angin-anginkan hingga benar-benar kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup prototipe ABS yang dihaluskan uap aseton selama $10$ menit berubah dari permukaan kasar bergaris menjadi licin mengilap. Namun bila dibiarkan $2$ jam, ulir sekrup halus pada tutup ikut meleleh kehilangan bentuk. Latihan: mengapa PLA tidak dapat dihaluskan dengan uap aseton biasa (jawaban: PLA tidak larut dalam aseton sehingga memerlukan pengamplasan mekanis atau pelarut khusus lain)?</p>
  <h4>Batas Cakupan</h4><p>Pengantar teknik pascaproses khusus ABS/ASA; aspek penanganan bahan kimia berbahaya wajib mengikuti lembar keselamatan SDS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi pascaproses umum di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan aseton cair di dekat kompor atau di dalam wadah tertutup rapat dekat peralatan listrik.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Aplikasi Rekayasa ABS dan ASA</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E membahas contoh aplikasi rekayasa abs dan asa secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan contoh komponen fungsional di mana ketahanan panas dan ketangguhan ABS/ASA benar-benar dibutuhkan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>ABS: casing adaptor daya, dudukan kabel dekat motor hangat, perkakas perakitan ringan yang butuh dibor/diulir.</li><li>ASA: rumah kamera/sensor cuaca luar ruang, komponen pelindung otomotif eksterior, penutup antena.</li><li>Kapan beralih dari ABS ke nilon atau PETG (bila butuh ketahanan lelah atau cetak tanpa asap tajam).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas suhu pakai praktis aman untuk ABS/ASA tanpa beban ekstrem biasanya sekitar $80$–$95\,^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa suhu puncak lingkungan kerja dan paparan sinar UV. (2) Pilih ASA bila terkena matahari langsung. (3) Rancang ketebalan dinding sedikit lebih tebal untuk benda berbeban agar sambungan antar-lapisan tetap kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen pengatur aliran udara di dekat knalpot bersuhu $85\,^\circ\text{C}$ diuji memakai ABS dan tetap mempertahankan bentuknya, berbeda dari PLA yang meleleh. Latihan: pilih bahan yang lebih tepat untuk dudukan panel surya kecil di atap gedung (jawaban: ASA karena tahan panas dan tahan radiasi sinar UV)?</p>
  <h4>Batas Cakupan</h4><p>Panduan penerapan bahan teknik praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan ABS/ASA dan membuka bahasan PETG di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan ABS di printer terbuka murah padahal aplikasi yang dibutuhkan sebenarnya cukup menggunakan PETG yang jauh lebih mudah dicetak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Filamen PETG: Keseimbangan Kekuatan, Suhu, dan Kemudahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah PETG (Polyethylene Terephthalate Glycol-modified) sebagai jembatan ideal antara kemudahan cetak PLA dan ketangguhan ABS, termasuk sifat lengketnya, kerentanan terhadap kelembapan, dan trik mengurangi stringing.</p>
  <details>
  <summary><h3>A. Mengapa PETG Sering Dipilih sebagai Pengganti ABS</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A membahas mengapa petg sering dipilih sebagai pengganti abs secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gabungan sifat unggul PETG: kuat, agak lentur tahan bentur, tahan air dan kimia ringan, tahan panas moderat ($T_g \approx 80\,^\circ\text{C}$), serta minim warping tanpa bau menyengat (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Daya rekat antar-lapisan PETG umumnya sangat kuat.</li><li>Susut termal jauh lebih rendah dari ABS sehingga masih bisa dicetak di printer terbuka tanpa enclosure.</li><li>Kurang kaku dibanding PLA tetapi tidak mudah patah getas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter khas PETG: nosel $225$–$250\,^\circ\text{C}$, alas $70$–$85\,^\circ\text{C}$, kipas pendingin lapisan rendah–sedang ($20\%$–$50\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih PETG untuk komponen fungsional sehari-hari seperti braket rak, casing alat luar ruang ringan, atau bagian printer 3D pengganti. (2) Gunakan printer terbuka atau tertutup dengan suhu ruang normal. (3) Jaga kecepatan cetak sedikit lebih rendah dari PLA agar lapisan menyatu bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah klip penahan pipa air taman berbahan PLA patah setelah sebulan, sedangkan cetakan ABS gagal karena warping di printer terbuka. Menggantinya ke PETG menghasilkan komponen tahan air, lentur ringan, dan selesai cetak rata tanpa enclosure. Latihan: sebutkan batas suhu transisi gelas kira-kira bagi PETG dibanding PLA dan ABS (jawaban: PETG sekitar $80\,^\circ\text{C}$, di atas PLA $60\,^\circ\text{C}$ dan di bawah ABS $105\,^\circ\text{C}$)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan sifat praktis PETG sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan PLA (Bab 4) dan ABS (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira PETG sekaku PLA untuk penyangga panjang tipis padahal PETG lebih mudah melengkung lentur di bawah beban.</p>
  </details>
  <details>
  <summary><h3>B. Mengendalikan Sifat Lengket PETG pada Nosel dan Alas Cetak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B membahas mengendalikan sifat lengket petg pada nosel dan alas cetak secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan trik menghindari lelehan PETG menggumpal di ujung nosel (blobbing) atau menempel terlalu kuat hingga merusak alas kaca/PEI halus (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Ujung nosel sering mengumpulkan serpihan PETG lengket lalu menjatuhkannya sebagai bintik gosong pada permukaan cetak.</li><li>Z-offset PETG sedikit lebih tinggi dibanding PLA agar tidak terlalu tergencet menempel ke nosel maupun alas.</li><li>Penggunaan pelapis pemisah tipis (seperti lem stik atau pelat PEI bertekstur) pada alas kaca atau PEI halus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi Z-offset khas PETG: naikkan sekitar $+0,02$ sampai $+0,05$ mm dibanding pengaturan rapat PLA.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang kaus silikon (silicone sock) di blok pemanas dan bersihkan ujung nosel sebelum cetak dimulai. (2) Oleskan lapisan tipis lem stik pada kaca atau PEI halus sebagai pelindung pelepasan. (3) Atur Z-offset sedikit lebih lega agar garis pertama jatuh mulus tanpa meluap di samping nosel.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan PETG pertama pada pelat PEI halus sangat sulit dilepas hingga merobek sebagian lapisan pelat. Setelah beralih ke pelat PEI bertekstur dan menaikkan Z-offset $+0,03$ mm, komponen lepas sendiri begitu suhu alas turun di bawah $35\,^\circ\text{C}$. Latihan: mengapa melapis kaca dengan lem stik justru membantu melepas PETG dengan aman (jawaban: lem bertindak sebagai lapisan pemisah tipis agar plastik tidak menyatu langsung ke permukaan kaca)?</p>
  <h4>Batas Cakupan</h4><p>Praktik pencegahan kerusakan alas cetak khusus PETG.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kalibrasi Z-offset dari Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menekan Z-offset serapat mungkin seperti PLA pada pelat kaca polos tanpa pelindung.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Stringing dan Oozing Khas PETG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C membahas mengatasi stringing dan oozing khas petg secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur bertahap untuk menekan benang halus (stringing) yang sangat umum muncul pada cetakan PETG (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab utama stringing PETG: filamen lembap, suhu nosel terlalu panas, retraction kurang tepat, dan kecepatan travel lambat.</li><li>Pentingnya mengeringkan filamen terlebih dahulu sebelum menyalahkan pengaturan retraction.</li><li>Menggunakan kecepatan pindah kosong (travel speed) lebih cepat untuk memutus benang lelehan seketika.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu pengeringan aman PETG berada pada sekitar $60$–$65\,^\circ\text{C}$ selama $4$–$6$ jam (di bawah $T_g \approx 80\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Keringkan gulungan PETG bila terlihat berbusa atau berserabut lebat. (2) Turunkan suhu nosel bertahap per $5\,^\circ\text{C}$ memakai menara suhu sampai kekuatan lapisan tetap baik namun benang berkurang. (3) Naikkan kecepatan travel dan setel jarak retraction sesuai ekstruder (direct-drive vs Bowden).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua menara uji PETG dicetak pada $245\,^\circ\text{C}$ dan $230\,^\circ\text{C}$ sesudah dikeringkan $5$ jam pada $60\,^\circ\text{C}$. Pada $230\,^\circ\text{C}$, benang halus turun hampir nol sambil tetap menjaga daya rekat lapisan yang kuat. Latihan: sebutkan langkah pertama sebelum mengutak-atik angka retraction berjam-jam pada PETG berserabut (jawaban: pastikan filamen sudah kering tidak lembap)?</p>
  <h4>Batas Cakupan</h4><p>Penyetelan praktis khusus PETG; panduan stringing lintas bahan dirinci di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengelolaan kelembapan Bab 4.D ke troubleshooting Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan jarak retraction secara ekstrem pada PETG di hotend direct-drive sehingga memicu penyumbatan.</p>
  </details>
  <details>
  <summary><h3>D. Kekuatan Ikatan Lapisan dan Risiko Pelepasan Support PETG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D membahas kekuatan ikatan lapisan dan risiko pelepasan support petg secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak kuatnya daya rekat antar-lapisan PETG yang membuatnya sangat tangguh tetapi sulit saat melepas struktur support (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>PETG menyatu sangat kuat pada sesamanya sehingga support dengan jarak celah terlalu rapat bisa menyatu permanen dengan model.</li><li>Solusi: perbesar jarak vertikal Z support (top Z distance) dan aktifkan pendinginan kipas lokal di area support.</li><li>Alternatif desain: hindari overhang tajam pada desain model PETG bila memungkinkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak Z atas support (top Z distance) untuk PETG sering dinaikkan menjadi sekitar $0,20$–$0,28$ mm (lebih besar dari tinggi lapisan tipis).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rancang sudut model agar miring mandiri ($\le 45^\circ$) guna meminimalkan support. (2) Jika support wajib dipakai, perlebar jarak celah vertikal dan pilih pola support jarang (tree/organic support). (3) Uji coba pada potongan kecil terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tinggi lapisan $0,2$ mm, support PETG dengan jarak Z $0,15$ mm menempel keras hingga merusak permukaan saat dicungkil tang. Menaikkan jarak Z menjadi $0,25$ mm dan menambah kipas lokal membuat support lepas bersih. Latihan: mengapa support PETG jauh lebih sulit dilepas dibanding PLA (jawaban: ikatan antar-lapisan PETG sangat lengket dan kuat dibanding PLA)?</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan support spesifik bahan PETG.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan support umum di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai profil jarak support PLA langsung pada cetakan PETG besar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Cepat: PLA vs ABS vs PETG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E membahas ringkasan perbandingan cepat: pla vs abs vs petg secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan perbandingan langsung tiga filamen harian paling populer dari sisi suhu, kekuatan, kemudahan cetak, bau, dan biaya (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>PLA: paling mudah, paling detail, suhu ruang rendah ($T_g \approx 60\,^\circ\text{C}$), kaku namun getas.</li><li>ABS: paling tahan panas ($T_g \approx 105\,^\circ\text{C}$), tangguh, tetapi butuh enclosure, rawan warping, dan berbau tajam.</li><li>PETG: titik tengah seimbang ($T_g \approx 80\,^\circ\text{C}$), kuat tahan air, minim warping, namun rawan stringing dan lembap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan bahan didasarkan pada pemenuhan suhu operasi, beban mekanis, dan kemampuan enclosure printer.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan dulu apakah printer memiliki enclosure. (2) Cek apakah suhu lingkungan pakai melebihi $50\,^\circ\text{C}$ atau di luar ruangan. (3) Gunakan PLA bila cukup, PETG untuk fungsional tanpa enclosure, dan ABS/ASA untuk suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencetak dudukan alat pengukur di dalam bengkel terbuka yang sesekali terkena percikan oli ringan (suhu ruang $32\,^\circ\text{C}$), PETG unggul dibanding PLA (kurang tahan kimia) dan lebih praktis dari ABS (tidak perlu enclosure). Latihan: jika komponen hanya untuk maket pajangan meja ruang ber-AC dengan detail rumit, bahan mana paling efisien (jawaban: PLA)?</p>
  <h4>Batas Cakupan</h4><p>Tabel sintesis keputusan tiga bahan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan filamen kaku harian sebelum beralih ke nilon dan TPU di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membeli bahan paling mahal untuk semua proyek tanpa menyesuaikan kebutuhan lingkungan kerja nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Filamen Nilon (PA) dan TPU: Rekayasa Teknik dan Fleksibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua filamen berkebutuhan khusus: nilon (poliamida/PA) untuk ketahanan gesek dan beban teknik tinggi dengan sifat sangat higroskopis, serta TPU (Thermoplastic Polyurethane) untuk komponen elastis penyerap getaran.</p>
  <details>
  <summary><h3>A. Karakteristik Nilon (PA6, PA12) dan Masalah Kelembapan Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A membahas karakteristik nilon (pa6, pa12) dan masalah kelembapan ekstrem secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan ketahanan aus, lentur lelah, dan gesekan rendah nilon serta kewajiban pengeringan ketat sebelum cetak (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Nilon tahan benturan dan gesekan sehingga sangat cocok untuk roda gigi, bantalan geser, dan engsel hidup.</li><li>Kelemahan utama: sangat menyerap uap air dari udara dalam hitungan jam (sangat higroskopis).</li><li>Akibat nilon lembap: bunyi letupan keras di nosel, permukaan bersisik putih keruh, dan kekuatan patah anjlok.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter khas nilon: nosel $250$–$280\,^\circ\text{C}$ (wajib hotend all-metal), alas $70$–$100\,^\circ\text{C}$ (dengan lem PVA/khusus), pengeringan awal $70$–$80\,^\circ\text{C}$ selama $8$–$12$ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Keringkan nilon secara menyeluruh dan cetak langsung dari dalam kotak pengering aktif (dry box feeder). (2) Gunakan hotend all-metal agar selang PTFE tidak meleleh rusak di atas $250\,^\circ\text{C}$. (3) Oleskan lem perekat khusus alas karena nilon sangat sulit menempel pada PEI polos.</p>
  <h4>Contoh &amp; latihan</h4><p>Gulungan nilon yang dibiarkan terbuka $2$ hari di ruangan lembap langsung menghasilkan cetakan berbusa rapuh saat diuji tekuk. Setelah dikeringkan $10$ jam pada $75\,^\circ\text{C}$ dan diumpankan lewat kotak kering tertutup, kekuatan komponen kembali pulih penuh. Latihan: jenis hotend apa yang wajib dipakai saat mencetak nilon pada $270\,^\circ\text{C}$ (jawaban: hotend all-metal tanpa selang PTFE menyentuh zona leleh)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan praktik cetak nilon (PA). Sifat kimia poliamida mendalam merujuk rumpun Polimer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum bahan dari PLA/ABS/PETG (Bab 4–6) menuju komponen fungsional tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mencetak nilon memakai hotend berlapis PTFE murah pada $270\,^\circ\text{C}$ sehingga selang terdegradasi melepas asap berbahaya.</p>
  </details>
  <details>
  <summary><h3>B. Menekan Warping dan Meningkatkan Adhesi Alas pada Nilon</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B membahas menekan warping dan meningkatkan adhesi alas pada nilon secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah khusus mencegah sudut komponen nilon terangkat lepas akibat susut termal tinggi (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Nilon memiliki laju susut tinggi mirip atau melebihi ABS sehingga rawan melengkung.</li><li>Penggunaan permukaan lem PVA/khusus nilon atau alas Garolite (FR4/G10) untuk daya rekat mantap.</li><li>Enclosure hangat ($40$–$55\,^\circ\text{C}$), kipas lapisan mati, dan brim lebar $10$–$15$ mm.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar brim efektif untuk nilon berukuran besar umumnya $10$–$15$ mm dengan kecepatan lapisan pertama sangat pelan ($15$–$25$ mm/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Oleskan lem perekat khusus secara rata tipis di atas alas bersih. (2) Tambahkan brim lebar di slicer dan turunkan kecepatan cetak lapisan pertama. (3) Jaga agar pintu enclosure tetap tertutup sampai benda selesai dan mendingin perlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah roda gigi nilon diameter $80$ mm terus lepas dari pelat PEI polos pada lapisan ke-10. Setelah berpindah ke pelat G10/Garolite beroles lem tipis dengan brim $12$ mm, cetak selesai rata tanpa terangkat sedikit pun. Latihan: mengapa kecepatan lapisan pertama harus diperlambat saat mencetak nilon (jawaban: memberi waktu lelehan menyebar menempel sempurna ke permukaan lem alas)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan warping khusus nilon.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan prinsip susut termal dari Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mencetak nilon pada alas kaca polos bersih tanpa perekat khusus.</p>
  </details>
  <details>
  <summary><h3>C. Filamen Fleksibel TPU: Skala Kekerasan Shore A</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C membahas filamen fleksibel tpu: skala kekerasan shore a secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep kekerasan elastomer Shore A pada TPU (mis. 95A vs 85A) dan kecocokannya untuk penyerap getaran serta gasket (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Semakin rendah angka Shore A, semakin lunak dan lentur filamen (85A jauh lebih lembut dari 95A).</li><li>TPU tahan abrasi, minyak ringan, dan tekukan berulang tanpa patah.</li><li>Kesesuaian jenis ekstruder: direct-drive sangat disarankan; Bowden hanya layak untuk TPU yang lebih keras (95A ke atas) dengan kecepatan sangat pelan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter khas TPU 95A: nosel $215$–$235\,^\circ\text{C}$, alas $40$–$60\,^\circ\text{C}$, kecepatan cetak pelan $20$–$40$ mm/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai belajar TPU dengan kekerasan 95A karena paling mudah diumpankan roda gigi ekstruder. (2) Gunakan kecepatan cetak konstan rendah agar tekanan lelehan di dalam nosel tetap stabil. (3) Hindari retraction terlalu jauh atau matikan sementara bila sering selip.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gasket peredam getaran mesin yang harus lentur merapat memilih TPU 95A dengan infill gyroid $20\%$. Saat ditekan, gasket memantul kembali tanpa retak, berbeda dari PLA atau PETG yang kaku. Latihan: di antara TPU 85A dan TPU 95A, mana yang lebih mudah dicetak pada printer FDM biasa (jawaban: TPU 95A karena lebih kaku sehingga tidak mudah tertekuk di roda gigi ekstruder)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan praktik cetak elastomer TPU.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keunggulan ekstruder direct-drive dari Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencetak TPU lunak pada kecepatan tinggi $150$ mm/s seperti PLA sehingga filamen langsung menggulung macet di ekstruder.</p>
  </details>
  <details>
  <summary><h3>D. Mengendalikan Kecepatan dan Stringing pada TPU</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D membahas mengendalikan kecepatan dan stringing pada tpu secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun teknik pengaturan laju cetak rendah seragam dan pengeringan awal agar permukaan TPU bersih tanpa benang lebat (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Tekanan di dalam hotend TPU naik cepat bila kecepatan gerak berubah tajam (antara dinding dalam dan luar).</li><li>Pengeringan ringan TPU ($50$–$55\,^\circ\text{C}$ selama $4$–$6$ jam) langsung menurunkan stringing secara drastis.</li><li>Penggunaan fitur 'avoid crossing curled perimeters' atau 'avoid crossing walls' di slicer untuk menekan benang melintang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Target kecepatan volumetrik aman TPU 95A pada ekstruder desktop umumnya sekitar $2$–$4\text{ mm}^3/\text{s}$ (jauh lebih rendah dari PLA $12$–$18\text{ mm}^3/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Keringkan TPU sebelum dicetak. (2) Samakan kecepatan dinding, infill, dan lapisan atas pada angka rendah konstan (mis. $30$ mm/s). (3) Aktifkan penghindaran lintasan dinding di slicer agar nosel tidak melintasi ruang kosong terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan bumper pelindung TPU berkecepatan $60$ mm/s penuh benang kasar dan berongga tipis. Setelah dikeringkan $5$ jam pada $50\,^\circ\text{C}$ dan kecepatan diseragamkan pada $25$ mm/s ($2,0\text{ mm}^3/\text{s}$), hasilnya mulus rapi lentur. Latihan: berapa laju volumetrik kira-kira untuk lebar garis $0,4$ mm, tinggi lapisan $0,2$ mm, dan kecepatan $30$ mm/s (jawaban: $0,4 \times 0,2 \times 30 = 2,4\text{ mm}^3/\text{s}$)?</p>
  <h4>Batas Cakupan</h4><p>Penyetelan praktis khusus filamen elastis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus laju volumetrik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengatur kecepatan dinding $25$ mm/s namun membiarkan kecepatan infill $100$ mm/s sehingga tekanan lelehan langsung melonjak kacau.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Lengkap Pemilihan 5 Filamen Utama (PLA, ABS, PETG, PA, TPU)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E membahas matriks lengkap pemilihan 5 filamen utama (pla, abs, petg, pa, tpu) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan kelima bahan inti Buku 12 ke dalam satu panduan keputusan praktis berbasis suhu, kekuatan, fleksibilitas, dan syarat mesin (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>PLA: prototipe cepat, suhu rendah, printer terbuka.</li><li>PETG: fungsional luar/dalam ringan, tahan air, tanpa enclosure.</li><li>ABS/ASA: panas tinggi ($80$–$95\,^\circ\text{C}$) dan tahan UV (ASA), wajib enclosure.</li><li>Nilon (PA): beban gesek/roda gigi tinggi, wajib kering & all-metal; TPU: lentur/peredam getaran, direct-drive.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keputusan pemilihan berbasis penyaringan syarat: (1) elastis atau kaku, (2) suhu pakai, (3) paparan UV/kimia, (4) kesiapan printer.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jawab keempat pertanyaan penyaringan fungsi komponen. (2) Cocokkan dengan kemampuan perangkat keras printer yang tersedia. (3) Pilih bahan paling mudah dan hemat yang memenuhi seluruh syarat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuat bantalan geser ringan yang sering bergesekan dengan poros baja pada suhu $60\,^\circ\text{C}$, kandidat terbaik adalah nilon (PA) karena gesekan rendah dan tahan aus. Untuk penyangga kaki karet anti-selip, kandidat terbaik adalah TPU. Latihan: sebutkan dua bahan yang paling membutuhkan printer dengan enclosure hangat (jawaban: ABS/ASA dan nilon)?</p>
  <h4>Batas Cakupan</h4><p>Sintesis seluruh bab bahan Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian filamen (Bab 4–7) sebelum masuk ke parameter proses slicing (Bab 8–12).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilon yang sulit dicetak hanya karena namanya terdengar 'kuat', padahal komponen tersebut tidak menerima gesekan maupun panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Parameter Dasar Slicing: Tinggi Lapisan dan Lebar Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pengaturan geometris paling mendasar di slicer, tinggi lapisan (layer height), lebar garis (line width), jumlah dinding (walls), dan tebal lantai/atap, beserta dampak langsungnya terhadap kekuatan mekanis dan waktu cetak.</p>
  <details>
  <summary><h3>A. Tinggi Lapisan (Layer Height) dan Aturan 75% Diameter Nosel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A membahas tinggi lapisan (layer height) dan aturan 75% diameter nosel secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas aman tinggi lapisan agar untaian lelehan plastik tetap tergencet rata menyatu kuat dengan lapisan di bawahnya (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Tinggi lapisan tipis ($0,08$–$0,12$ mm): detail tinggi dan sudut miring halus, tetapi waktu cetak sangat lama.</li><li>Tinggi lapisan standar ($0,20$ mm untuk nosel $0,4$ mm): titik manis kecepatan dan mutu.</li><li>Batas atas aman sekitar $75\%$–$80\%$ dari diameter nosel ($0,30$–$0,32$ mm pada nosel $0,4$ mm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$h_{\max} \approx 0,75 \times d_n$$ dengan $h_{\max}$ tinggi lapisan maksimum aman dan $d_n$ diameter lubang nosel (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa diameter nosel terpasang ($d_n$). (2) Pilih tinggi lapisan sesuai kebutuhan detail vs kecepatan tanpa melampaui $0,75 \cdot d_n$. (3) Pertimbangkan tinggi lapisan adaptif (adaptive layer height) untuk memperhalus puncak kubah saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nosel $0,4$ mm, batas aman atas adalah $0,75 \times 0,4 = 0,30$ mm. Jika dipaksa memakai $h = 0,40$ mm, garis ekstrusi menjadi bundar seperti pipa tanpa area tekan sehingga mudah lepas antar-lapisan. Latihan: hitung $h_{\max}$ aman untuk nosel $0,6$ mm (jawaban: $0,75 \times 0,6 = 0,45$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Aturan geometri dasar ekstrusi FDM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ukuran nosel Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mencetak seluruh benda kotak rata memakai tinggi lapisan super tipis $0,08$ mm padahal tidak ada detail lengkung sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Efek Anak Tangga (Stair-Stepping) pada Permukaan Miring</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B membahas efek anak tangga (stair-stepping) pada permukaan miring secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara geometris mengapa permukaan miring atau kubah melengkung menampilkan garis berundak dan cara menguranginya (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Semakin landai sudut permukaan terhadap horizontal, semakin lebar jarak antar-garis undakan.</li><li>Menurunkan tinggi lapisan $h$ atau memutar orientasi komponen secara efektif menyamarkan undakan.</li><li>Peran adaptive layer height untuk mempercepat bagian dinding tegak sambil menghaluskan atap lengkung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi simpangan permukaan (cusp error) pada bidang miring bersudut $\theta$ terhadap horizontal adalah $e_c = h \cdot \cos(\theta)$ (di mana $0^\circ$ adalah mendatar dan $90^\circ$ tegak vertikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi permukaan kosmetik terpenting pada model. (2) Usahakan memposisikannya tegak vertikal bila sesuai kekuatan struktur, atau turunkan tinggi lapisan di area kubah. (3) Gunakan fitur pratinjau slicer untuk mengecek kepadatan undakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang miring bersudut $\theta = 30^\circ$ ($\cos 30^\circ \approx 0,866$) dicetak dengan $h = 0,2$ mm memiliki simpangan $e_c = 0,2 \times 0,866 \approx 0,173$ mm. Pada dinding tegak $\theta = 90^\circ$, simpangan mendatar menjadi $0$ mm. Latihan: berapa simpangan cusp jika $h$ diturunkan menjadi $0,1$ mm pada sudut $30^\circ$ (jawaban: $0,087$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Analisis geometri kualitas permukaan FDM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan orientasi cetak di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencetak kubah besar dalam posisi datar horizontal dengan tinggi lapisan tebal sehingga puncak atasnya tampak bergelombang kasar.</p>
  </details>
  <details>
  <summary><h3>C. Lebar Garis Ekstrusi (Line Width) dan Kekuatan Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C membahas lebar garis ekstrusi (line width) dan kekuatan lapisan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi pengaturan lebar garis (umumnya $100\%$–$125\%$ dari diameter nosel) dalam meningkatkan area kontak antar-lapisan dan kecepatan cetak (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Lebar garis sedikit lebih besar dari $d_n$ (mis. $0,42$–$0,45$ mm pada nosel $0,4$ mm) memperluas bidang tekan.</li><li>Penggunaan lebar garis lebih tebal pada dinding dalam/infill dapat memangkas waktu cetak tanpa mengorbankan ketajaman luar.</li><li>Batas atas praktis agar ujung nosel tetap datar meratakan lelehan (biasanya di bawah $150\%$ dari $d_n$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Luas kontak efektif antara dua lapisan berurutan meningkat proporsional dengan lebar garis $w$ sehingga memperkuat ketahanan delaminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setel lebar garis dinding luar sekitar $100\%$–$105\%$ diameter nosel untuk ketajaman dimensi. (2) Setel lebar garis dinding dalam dan infill sedikit lebih lebar ($110\%$–$120\%$) untuk kekuatan ikatan ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nosel $0,4$ mm, mengubah lebar garis dari $0,40$ mm menjadi $0,45$ mm menambah lebar bidang rekat antar-lapisan sebesar $12,5\%$ tanpa mengganti nosel fisik. Latihan: berapa rentang lebar garis standar ($100\%$–$120\%$) untuk nosel $0,6$ mm (jawaban: $0,60$–$0,72$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan ekstrusi horizontal di slicer.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan tinggi lapisan pada perhitungan laju alir volumetrik Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan lebar garis lebih kecil dari diameter lubang nosel sehingga aliran plastik tidak stabil dan dinding berongga.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah Dinding (Walls/Perimeters) versus Infill untuk Kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D membahas jumlah dinding (walls/perimeters) versus infill untuk kekuatan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa menambah jumlah keliling dinding jauh lebih efektif meningkatkan kekuatan tekuk benda dibandingkan menaikkan persentase infill semata (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip mekanika bahan dasar: tegangan tekuk maksimum berada di serat terluar penampang komponen.</li><li>Menambah dinding dari $2$ menjadi $4$ memberikan kenaikan kekakuan dan kekuatan jauh lebih besar dengan tambahan filamen relatif sedikit.</li><li>Pengaruh dinding tipis terhadap kebocoran air (wadah kedap butuh minimal $3$–$4$ dinding).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tebal kulit dinding total adalah $t_{\text{dinding}} = n_w \times w$, dengan $n_w$ jumlah garis keliling dan $w$ lebar garis.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk model pajangan ringan, cukup gunakan $2$ dinding dan infill $10\%$–$15\%$. (2) Untuk komponen mekanis fungsional, utamakan $4$–$5$ dinding terlebih dahulu sebelum menaikkan infill ke atas $25\%$. (3) Pastikan $t_{\text{dinding}}$ seragam di seluruh keliling luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket dengan lebar garis $0,4$ mm diubah dari $2$ dinding ($0,8$ mm) + infill $50\%$ menjadi $4$ dinding ($1,6$ mm) + infill $20\%$. Hasilnya lebih kuat menahan lenturan sekaligus menghemat berat filamen dan waktu cetak. Latihan: hitung ketebalan dinding total jika memakai $5$ dinding pada lebar garis $0,45$ mm (jawaban: $2,25$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Pedoman praktis rekayasa kekuatan cetak 3D. Analisis elemen hingga (FEA) komponen anisotropik berada di cabang Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan pola infill di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai hanya $1$–$2$ dinding tipis dengan infill $80\%$ sehingga permukaan luar tetap mudah penyok dan retak.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah Lapisan Atas dan Bawah (Top/Bottom Solid Layers)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E membahas jumlah lapisan atas dan bawah (top/bottom solid layers) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ketebalan kulit padat horizontal agar permukaan atap tidak berlubang cekung (pillowing) di atas rongga infill (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Total ketebalan lantai/atap ideal umumnya berkisar minimal $0,8$–$1,2$ mm.</li><li>Jika tinggi lapisan $h$ makin tipis, jumlah lapisan atas/bawah wajib ditambah agar ketebalan milimeternya tetap sama.</li><li>Pencegahan efek bantal (pillowing): lapisan atap cukup tebal disertai kipas pendingin baik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$n_{\text{lapis}} = \left\lceil \frac{t_{\text{target}}}{h} \right\rceil$$ dengan $t_{\text{target}}$ ketebalan kulit horizontal yang diinginkan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan target ketebalan atap/alas (mis. $1,0$ mm). (2) Bagi dengan tinggi lapisan aktif $h$. (3) Bulatkan ke atas; tambahkan $1$–$2$ lapisan bila infill di bawahnya sangat jarang ($\le 10\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target tebal atap $1,0$ mm: pada $h = 0,20$ mm cukup $5$ lapisan padat, tetapi pada $h = 0,10$ mm dibutuhkan $10$ lapisan padat agar ketebalan tetap $1,0$ mm dan tidak berlubang. Latihan: berapa lapisan atap dibutuhkan untuk target $1,2$ mm pada $h = 0,15$ mm (jawaban: $8$ lapisan)?</p>
  <h4>Batas Cakupan</h4><p>Konversi ketebalan milimeter ke jumlah lapisan slicer.</p>
  <h4>Keterkaitan</h4><p>Menutup parameter geometri dasar sebelum membahas kecepatan dan suhu di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tinggi lapisan dari $0,2$ mm ke $0,08$ mm namun membiarkan jumlah lapisan atas tetap $3$ ($0,24$ mm) sehingga atap langsung robek berlubang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kecepatan, Suhu, Pendinginan, dan Laju Alir Volumetrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hubungan antara kecepatan gerak linier kepala cetak, laju alir volumetrik maksimum hotend, pengaturan suhu dinamis, dan kipas pendingin lapisan agar cetakan cepat tetap kuat dan presisi.</p>
  <details>
  <summary><h3>A. Membedakan Kecepatan Dinding Luar, Dalam, Infill, dan Travel</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A membahas membedakan kecepatan dinding luar, dalam, infill, dan travel secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi mengatur kecepatan berbeda untuk tiap bagian lintasan guna menjaga mutu visual tetap tinggi tanpa memperlama total waktu cetak (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Lapisan pertama dan dinding luar dicetak lebih lambat untuk daya rekat alas dan permukaan mulus.</li><li>Dinding dalam dan infill dapat dicetak lebih cepat karena tertutup dari pandangan.</li><li>Kecepatan travel (pindah kosong tanpa ekstrusi) disetel tinggi untuk memutus benang dan menghemat waktu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu lintas satu segmen sepanjang $s$ mm pada kecepatan $v$ mm/s (mengabaikan akselerasi) adalah $t = \frac{s}{v}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Turunkan kecepatan lapisan pertama menjadi sekitar $25$–$50$ mm/s. (2) Jaga kecepatan dinding luar moderat agar bebas gelombang getaran (ringing). (3) Naikkan kecepatan infill dan travel sesuai batas kekakuan rangka printer.</p>
  <h4>Contoh &amp; latihan</h4><p>Meningkatkan kecepatan infill dan travel dua kali lipat sambil menjaga dinding luar tetap lambat dapat memangkas waktu cetak hingga $25\%$–$35\%$ tanpa menurunkan kehalusan permukaan luar. Latihan: berapa lama gerak lurus sepanjang $300$ mm pada kecepatan $60$ mm/s tanpa akselerasi (jawaban: $5$ detik)?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan kecepatan linier di slicer.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan batas kecepatan dengan jenis kinematika Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan seluruh jenis kecepatan menjadi sangat tinggi sehingga permukaan dinding luar bergetar bergelombang.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Laju Alir Volumetrik (Volumetric Flow Rate)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B membahas menghitung laju alir volumetrik (volumetric flow rate) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas fisik terbesar kecepatan cetak yaitu seberapa cepat hotend sanggup melelehkan volume plastik per detik tanpa mengalami under-extrusion (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Setiap kombinasi hotend, nosel, dan filamen memiliki batas maksimum laju alir volumetrik ($Q_{\max}$).</li><li>Melebihi $Q_{\max}$ membuat roda gigi ekstruder selip berbunyi klik dan dinding cetak berongga rapuh.</li><li>Penggunaan batas 'max volumetric speed' di slicer otomatis mengerem kecepatan linier pada garis lebar/tebal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$Q_v = v \times w \times h$$ dengan $Q_v$ laju alir volumetrik ($\text{mm}^3/\text{s}$), $v$ kecepatan linier (mm/s), $w$ lebar garis (mm), dan $h$ tinggi lapisan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan kecepatan cetak, lebar garis, dan tinggi lapisan untuk mendapatkan $Q_v$. (2) Bandingkan dengan kemampuan leleh hotend Anda (hotend standar umumnya $10$–$15\text{ mm}^3/\text{s}$ untuk PLA). (3) Jika melampaui batas, turunkan kecepatan $v$ atau naikkan sedikit suhu nosel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan nosel $0,4$ mm ($w = 0,45$ mm), $h = 0,20$ mm, dan $v = 100$ mm/s, laju alir volumetrik adalah $Q_v = 100 \times 0,45 \times 0,20 = 9,0\text{ mm}^3/\text{s}$ (aman untuk hotend standar). Jika diganti ke nosel $0,8$ mm ($w = 0,85$ mm, $h = 0,40$ mm) pada kecepatan sama $100$ mm/s, $Q_v$ melonjak ke $34,0\text{ mm}^3/\text{s}$ (melampaui batas hotend biasa!). Latihan: berapa kecepatan maksimum $v$ agar $Q_v \le 12\text{ mm}^3/\text{s}$ untuk $w = 0,6$ mm dan $h = 0,3$ mm (jawaban: $12 / 0,18 \approx 66,7$ mm/s)?</p>
  <h4>Batas Cakupan</h4><p>Batas termal praktis ekstrusi filamen.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjelas utama mengapa nosel besar tidak otomatis bisa memakai angka kecepatan linier setinggi nosel kecil.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan menjadi $200$ mm/s pada nosel besar $0,8$ mm lalu heran mengapa cetakan penuh celah berongga.</p>
  </details>
  <details>
  <summary><h3>C. Akselerasi, Jerk/Square Corner Velocity, dan Getaran (Ringing)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C membahas akselerasi, jerk/square corner velocity, dan getaran (ringing) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana perubahan arah tajam pada kecepatan tinggi menimbulkan bayangan bergelombang (ghosting/ringing) di sudut benda (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Akselerasi terlalu tinggi menggetarkan rangka meja atau alas gerak sehingga tercetak riak di dinding.</li><li>Akselerasi dinding luar disetel lebih rendah daripada akselerasi travel untuk menjaga ketajaman sudut.</li><li>Dampak meja kerja goyang terhadap kualitas getaran permukaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentak pada rangka sebanding dengan massa bergerak dikali akselerasi ($F = m \cdot a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan printer diletakkan di atas meja kokoh stabil. (2) Kencangkan seluruh baut rangka dan tegangan sabuk. (3) Turunkan akselerasi khusus dinding luar bila tampak pola gelombang berulang setelah sudut tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Bayangan riak halus yang muncul di sebelah huruf timbul menghilang setelah akselerasi dinding luar diturunkan dari $5.000\text{ mm/s}^2$ menjadi $1.500\text{ mm/s}^2$ sambil membiarkan travel tetap cepat. Latihan: sebutkan dampak membiarkan sabuk X/Y kendur pada kualitas sudut dan lingkaran (jawaban: lingkaran menjadi lonjong dan sudut tampak meleset atau bergelombang)?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan dinamika gerak dasar pengguna.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemilihan rangka kaku CoreXY dari Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai akselerasi setinggi mungkin di slicer pada printer rangka aluminium tipis di atas meja lipat goyang.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Suhu Nosel dengan Kecepatan Cetak Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D membahas menyeimbangkan suhu nosel dengan kecepatan cetak tinggi secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mencetak cepat menuntut sedikit kenaikan suhu nosel agar filamen cukup encer meleleh penuh dalam waktu singkat di zona panas (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Waktu tinggal (residence time) plastik di dalam blok pemanas memendek drastis saat $Q_v$ naik.</li><li>Tampilan mengilap merata versus buram kasar sebagai indikator visual suhu leleh memadai.</li><li>Kewajiban tidak melampaui batas suhu degradasi polimer agar tidak gosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu tipikal saat menggandakan kecepatan cetak berada pada kisaran $+5$ sampai $+15\,^\circ\text{C}$ (tetap di dalam batas aman filamen).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji tampilan permukaan hasil cetak cepat: bila menjadi buram pucat dan rapuh saat ditekuk, naikkan suhu nosel bertahap per $5\,^\circ\text{C}$. (2) Pastikan pendinginan kipas tetap sanggup membekukan lapisan dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>PLA yang tampak sempurna mengilap pada $200\,^\circ\text{C}$ di kecepatan $50$ mm/s berubah buram mudah patah saat dicetak pada $180$ mm/s. Menaikkan suhu nosel ke $215\,^\circ\text{C}$ mengembalikan kilap dan kekuatan antar-lapisannya. Latihan: mengapa filamen yang bergerak cepat di dalam hotend membutuhkan suhu blok lebih tinggi (jawaban: karena waktu kontak panasnya lebih singkat sehingga butuh gradien suhu lebih besar untuk meleleh sempurna)?</p>
  <h4>Batas Cakupan</h4><p>Hubungan praktis termal-kecepatan pada hotend desktop.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan menara suhu dari Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu nosel saat menaikkan kecepatan cetak demi mengurangi stringing sehingga lapisan gagal menyatu.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Kipas Pendingin Lapisan untuk Detail, Bridge, dan Kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E membahas strategi kipas pendingin lapisan untuk detail, bridge, dan kekuatan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur daya kipas pendingin berdasarkan jenis bahan serta fitur lokal seperti overhang, jembatan (bridge), dan waktu lapisan minimum (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>PLA: butuh pendinginan kuat ($80\%$–$100\%$); ABS/Nilon: butuh pendinginan minimal ($0\%$–$20\%$); PETG: sedang ($20\%$–$50\%$).</li><li>Aturan waktu lapisan minimum (minimum layer time): memperlambat gerak pada ujung menara kecil agar lapisan bawah sempat mengeras.</li><li>Kipas dinaikkan sementara tepat saat mencetak jembatan melintang (bridging).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk menara kecil berdurasi lapisan $t_{\text{lap}}$ lebih pendek dari ambang $t_{\min}$ (mis. $6$–$10$ detik), slicer otomatis menurunkan kecepatan cetak lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Matikan kipas selama $1$–$3$ lapisan pertama pada seluruh bahan demi daya rekat alas. (2) Atur daya kipas normal sesuai jenis filamen. (3) Aktifkan aturan kenaikan kipas otomatis pada area jembatan dan overhang tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Ujung antena kecil setinggi $10$ mm menjadi lembek bengkok saat dicetak beruntun $1,5$ detik/lapisan. Mengaktifkan waktu lapisan minimum $8$ detik memberi kesempatan kipas mendinginkan tiap lapisan hingga tajam lurus sempurna. Latihan: mengapa bagian jembatan (bridging) membutuhkan daya kipas lebih tinggi daripada dinding biasa (jawaban: agar untaian plastik yang melayang segera membeku kaku tanpa melorot turun)?</p>
  <h4>Batas Cakupan</h4><p>Kontrol pendinginan dinamis di perangkat lunak slicer.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan kecepatan/suhu sebelum masuk ke desain infill Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kipas pendingin mati total saat mencetak overhang tajam pada PLA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Struktur Internal (Infill): Persentase dan Pola Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah peran struktur pengisi bagian dalam (infill) untuk menghemat bahan dan waktu sekaligus menopang atap serta beban mekanis, dengan membandingkan pola klasik (grid, rectilinear) hingga pola isotropik (gyroid, cubic).</p>
  <details>
  <summary><h3>A. Fungsi Utama Infill dan Mitos 'Infill 100% Selalu Terbaik'</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A membahas fungsi utama infill dan mitos 'infill 100% selalu terbaik' secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keseimbangan kekuatan, berat, waktu, dan biaya pada rentang densitas infill dari $0\%$ hingga $100\%$ (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Infill $0\%$ (vase mode) untuk wadah hias tipis; $10\%$–$15\%$ untuk prototipe dan penopang atap ringan.</li><li>Infill $20\%$–$40\%$ mencukupi sebagian besar komponen teknik fungsional (dipadukan dengan $4$–$5$ dinding).</li><li>Infill $100\%$ jarang dibutuhkan karena menaikkan risiko warping, biaya tinggi, dan waktu cetak sangat lama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan persentase infill dari $20\%$ ke $80\%$ melambungkan massa plastik dalam rongga hingga $4$ kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari infill $15\%$ untuk model non-beban dan $25\%$–$30\%$ untuk komponen fungsional. (2) Tambahkan jumlah dinding terlebih dahulu bila butuh kekuatan ekstra (Bab 8.D). (3) Gunakan fitur modifier lokal untuk memadatkan hanya area sekitar lubang baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Daripada mencetak seluruh braket seberat $150$ g dengan infill $80\%$, insinyur memakai infill umum $20\%$ namun menambahkan modifier lokal $60\%$ hanya di sekitar empat lubang baut, sehingga total berat turun menjadi $75$ g (hemat $50\%$ bahan dan waktu). Latihan: kapan infill $100\%$ benar-benar masuk akal dipakai (jawaban: hanya pada bagian sangat tipis/kecil yang membutuhkan kekuatan maksimum atau kerapatan penuh)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada efisiensi densitas struktur pengisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi trade-off dinding versus infill Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengatur infill $100\%$ untuk benda hias besar yang tidak pernah menahan beban mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Pola 2D Cepat: Rectilinear, Grid, dan Lines</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B membahas pola 2d cepat: rectilinear, grid, dan lines secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pola infill klasik yang berkecepatan tinggi namun memiliki risiko persilangan nosel dan arah kekuatan tertentu (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Lines / Rectilinear: garis berselang-seling per lapisan tanpa saling menabrak di satu lapisan yang sama.</li><li>Grid: garis bersilangan tegak lurus di lapisan yang sama: cepat tetapi nosel sering menabrak sambungan silang (rawan bunyi klak).</li><li>Cocok untuk prototipe cepat yang tidak menerima beban dari berbagai arah sekaligus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada pola grid, titik perpotongan di satu lapisan menerima penumpukan ganda plastik setinggi tipis di atas lapisan normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih rectilinear atau lines untuk cetak cepat bebas tabrakan nosel. (2) Hindari grid pada benda tinggi ramping berkecepatan tinggi agar nosel tidak menyenggol lepas cetakan dari alas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah menara ramping cetak cepat lepas dari alas pada lapisan ke-40 akibat ujung nosel terus menggesek persilangan keras infill Grid. Beralih ke pola Lines atau Gyroid langsung menyelesaikan masalah tersebut. Latihan: mengapa pola Rectilinear lebih aman dari tabrakan nosel dibanding Grid (jawaban: garis sumbu X dan Y dicetak bergantian pada lapisan berbeda sehingga tidak saling memotong di satu bidang)?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan pola 2D konvensional.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding pola 3D di Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai pola Grid pada filamen kaku cepat tanpa menyadari bunyi gesekan ujung nosel.</p>
  </details>
  <details>
  <summary><h3>C. Pola 3D Kuat Segala Arah: Gyroid, Cubic, dan Adaptive Cubic</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C membahas pola 3d kuat segala arah: gyroid, cubic, dan adaptive cubic secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan pola tiga dimensi yang membagikan kekuatan merata ke sumbu X, Y, dan Z tanpa tabrakan garis nosel (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Gyroid: struktur gelombang kontinu halus bebas perpotongan, sangat baik untuk distribusi beban segala arah dan komponen lentur TPU.</li><li>Cubic: susunan kubus miring $3D$ yang kuat menahan tekan dan tekuk dari segala sudut.</li><li>Adaptive Cubic: kerapatan bertambah otomatis di dekat dinding dan atap, jarang di tengah rongga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pola Gyroid bersifat hampir isotropik di ruang 3D dan mudah mengalirkan udara/cairan bila diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Gyroid untuk komponen mekanis fungsional atau gasket lentur TPU. (2) Gunakan Adaptive Cubic untuk komponen besar guna memangkas bahan di inti tengah. (3) Perhatikan beban getaran sedikit lebih tinggi saat printer membentuk lengkung Gyroid cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu komponen penyerap getaran TPU memakai infill Gyroid $15\%$ sehingga terasa empuk merata saat ditekan dari atas maupun samping, berbeda dari Grid yang keras dari atas namun mudah penyok dari samping. Latihan: sebutkan satu keunggulan pola Adaptive Cubic dibanding Cubic biasa pada objek besar (jawaban: menghemat bahan dan waktu dengan menjarangkan rongga di bagian tengah yang jauh dari permukaan)?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan praktis pemilihan pola infill 3D.</p>
  <h4>Keterkaitan</h4><p>Mendukung desain komponen TPU Bab 7.C dan aplikasi teknik.</p>
  <h4>Kesalahan umum</h4><p>Memakai Gyroid pada dinding terlalu rapat ($80\%$) sehingga printer bergetar keras membentuk gelombang mikro cepat.</p>
  </details>
  <details>
  <summary><h3>D. Pola Honeycomb dan Lightning untuk Kebutuhan Khusus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D membahas pola honeycomb dan lightning untuk kebutuhan khusus secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua pola ekstrem khusus: Honeycomb untuk kekuatan tekan bidang dan Lightning untuk penghematan bahan maksimal pada pajangan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Honeycomb (sarang lebah): kuat menahan gaya tekan vertikal namun lambat dicetak karena banyak belokan pendek.</li><li>Lightning: tumbuh seperti cabang pohon hanya untuk menopang langit-langit atap, menghemat hingga $70\%$ bahan infill.</li><li>Larangan memakai Lightning pada komponen yang menahan beban tekan atau benturan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lightning mengisi hampir mendekati $0\%$ di bagian bawah dan bercabang tepat sebelum lapisan atap dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Honeycomb bila mengutamakan kekakuan terhadap beban tekan arah Z tanpa terburu waktu. (2) Gunakan Lightning hanya untuk model patung atau maket visual yang tidak ditekan tangan. (3) Jangan gunakan Lightning untuk braket teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah patung pajangan setinggi $180$ mm memakan $120$ g dengan infill Grid $15\%$. Beralih ke Lightning memangkas pemakaian bahan menjadi $65$ g (hemat hampir separuh) dengan tampilan luar identik. Latihan: bolehkah pola Lightning dipakai pada ganjal kaki meja penahan beban $50$ kg (jawaban: tidak boleh, karena bagian dalamnya hampir kosong tanpa penyangga struktur)?</p>
  <h4>Batas Cakupan</h4><p>Pemilahan pola khusus pajangan versus tekan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan efisiensi bahan dan biaya Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mencetak braket mekanis dengan infill Lightning hanya demi memangkas durasi cetak.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Infill terhadap Ketepatan Atap dan Waktu Cetak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E membahas pengaruh infill terhadap ketepatan atap dan waktu cetak secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jarak antar-dinding infill dengan kemampuan lapisan atap membentang mulus tanpa melorot turun (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Semakin jarang infill (mis. $5\%$), semakin panjang bentang jembatan plastik saat lapisan atap pertama dicetak.</li><li>Pada densitas rendah, tambahkan jumlah lapisan atap (top layers) agar permukaan atas kembali rata sempurna.</li><li>Gunakan pratinjau slicer untuk memeriksa bentang terjauh di bawah area atap lebar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-garis infill secara kasar berbanding terbalik dengan persentase infill ($s \propto 1/\text{infill}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bila mencetak atap lebar rata dengan infill $10\%$, setel minimal $5$–$6$ lapisan atap padat. (2) Jika masih tampak cekung (pillowing), naikkan infill ke $15\%$–$20\%$ atau nyalakan kipas lebih kuat pada lapisan atap.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak tutup dengan infill $8\%$ dan $3$ lapisan atap menunjukkan cekungan halus tepat di tengah rongga kotak. Menaikkan infill ke $15\%$ dan atap ke $5$ lapisan menghasilkan permukaan atas rata mulus. Latihan: sebutkan dua cara memperbaiki permukaan atap yang berlubang cekung di atas infill jarang (jawaban: menambah persentase infill dan/atau menambah jumlah lapisan atap padat)?</p>
  <h4>Batas Cakupan</h4><p>Interaksi parameter infill dan top layers.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali jumlah lapisan atap Bab 8.E menuju support Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan infill ke $5\%$ sekaligus mengurangi lapisan atap untuk mengejar waktu cetak cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Overhang, Bridging, dan Struktur Support</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah aturan batas sudut overhang ($45^\circ$), cara mencetak jembatan melintang (bridging), pemilihan support normal versus tree/organic, serta penyetelan jarak Z agar support mudah dilepas bersih.</p>
  <details>
  <summary><h3>A. Aturan Sudut Overhang 45 Derajat dan Faktor Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A membahas aturan sudut overhang 45 derajat dan faktor pendinginan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas kemiringan permukaan yang dapat dicetak tanpa penyangga berdasarkan tumpangan antar-lapisan berurutan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Pada sudut $45^\circ$, setiap lapisan baru masih menumpu sekitar separuh lebarnya pada lapisan bawah.</li><li>Di atas sudut $50$–$60^\circ$ dari vertikal, pinggiran plastik mulai melorot melengkung ke atas (curling).</li><li>Faktor yang membantu overhang lebih curam: pendinginan kipas kuat, tinggi lapisan lebih tipis, dan kecepatan cetak melambat lokal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran mendatar antar-lapisan untuk sudut overhang $\theta$ terhadap vertikal adalah $\Delta x = h \cdot \tan(\theta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat mendesain di CAD, gunakan chamfer $45^\circ$ daripada fillet bawah mendatar yang curam. (2) Evaluasi bagian miring lebih dari $45$–$50^\circ$ di slicer sebagai kandidat penerima support. (3) Aktifkan kipas pendingin $100\%$ (untuk PLA) pada overhang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tinggi lapisan $h = 0,20$ mm, sudut $\theta = 45^\circ$ ($\tan 45^\circ = 1$) menggeser dinding sebesar $0,20$ mm per lapisan (setengah dari lebar garis $0,40$ mm, masih tertopang baik). Pada sudut $\theta = 65^\circ$ ($\tan 65^\circ \approx 2,14$), pergeseran melonjak ke $0,43$ mm (melayang tanpa tumpuan!). Latihan: hitung pergeseran mendatar $\Delta x$ untuk $h = 0,10$ mm pada sudut $45^\circ$ (jawaban: $0,10$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Analisis geometri overhang dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar rancangan minim support pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mendesain sudut bawah berbentuk lengkung radius besar menempel alas yang selalu keriting kasar tanpa support.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Jembatan Udara (Bridging) tanpa Support</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B membahas prinsip jembatan udara (bridging) tanpa support secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana printer sanggup menarik benang lurus melintasi celah kosong antar-dua tiang tanpa penyangga selama pendek dan didinginkan cepat (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Jembatan hanya berhasil untuk bentang lurus antara dua tumpuan tetap (bukan ujung melayang bebas).</li><li>Parameter kunci bridge: kipas pendingin penuh ($100\%$), kecepatan lebih pelan ($20$–$35$ mm/s), dan laju aliran sedikit dikurangi ($90\%$–$95\%$).</li><li>Bentang bridge PLA yang masih rapi umumnya hingga $20$–$40$ mm tergantung kinerja kipas nosel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tunggal; keberhasilan ditentukan oleh keseimbangan rasio tarikan tegangan permukaan lelehan dan laju pembekuan udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan arah lintasan bridge memotong jarak terpendek celah di pratinjau slicer. (2) Aktifkan kipas penuh dan turunkan kecepatan khusus bridge. (3) Untuk lubang baut melayang di atas ruang kosong, gunakan desain tangga pengorbanan tipis (sacrificial bridge layer) setebal $1$ lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah celah persegi panjang lebar $25$ mm dan panjang $80$ mm dapat dicetak rapi tanpa support jika arah garis bridge ditarik melintang selebar $25$ mm dengan kipas $100\%$ dan kecepatan $25$ mm/s. Latihan: mengapa lubang melingkar horizontal yang langsung melayang di tengah udara memerlukan teknik pengorbanan tipis atau support (jawaban: karena untaian melengkung tidak bisa ditarik lurus di udara bebas seperti jembatan lurus)?</p>
  <h4>Batas Cakupan</h4><p>Teknik optimalisasi bridge tanpa penyangga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi kipas Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan garis bridge bergerak memanjang mengikuti sisi terpanjang celah sehingga seluruh benang melorot jatuh.</p>
  </details>
  <details>
  <summary><h3>C. Support Normal (Grid/Snug) versus Tree/Organic Support</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C membahas support normal (grid/snug) versus tree/organic support secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua keluarga struktur penyangga dari sisi pemakaian filamen, bekas permukaan, dan kemudahan pelepasan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Support normal (grid/rectilinear): kolom tegak lurus di bawah permukaan menjorok; sangat kokoh untuk area datar lebar.</li><li>Tree / Organic support: tumbuh seperti ranting pohon berongga dari alas cetak memutari badan model; sangat hemat bahan dan mudah dipatahkan bersih.</li><li>Penggunaan opsi 'touching buildplate only' agar support tidak meninggalkan bekas di atas bagian visual model.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan tipe support mempertimbangkan luas permukaan bawah mendatar (normal lebih rata) versus patung/detail organik bercabang (tree lebih hemat).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan tree/organic support untuk sebagian besar bentuk organik, lengan melayang, atau bagian atas yang sulit dijangkau. (2) Gunakan snug/normal support untuk lantai datar gantung yang lebar. (3) Selalu periksa hasil pratinjau apakah ujung cabang support benar-benar menyentuh titik terendah overhang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencetak miniatur rangka kendaraan memakai support normal menghabiskan $40$ g bahan dan $2$ jam ekstra. Beralih ke tree support hanya menghabiskan $15$ g dan lepas utuh dalam hitungan detik. Latihan: opsi penempatan support mana yang dipilih bila ingin menghindari penyangga berdiri di atas permukaan halus produk itu sendiri (jawaban: support hanya dari alas cetak atau 'touching buildplate only')?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan jenis struktur penyangga di slicer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pengaturan pelepasan bersih di Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang support padat di dalam lubang pipa sempit yang mustahil dijangkau tang saat pelepasan.</p>
  </details>
  <details>
  <summary><h3>D. Menyetel Jarak Celah Support (Top Z Distance & Interface Layer)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D membahas menyetel jarak celah support (top z distance & interface layer) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur jarak vertikal antara atap support dan dasar model agar menopang cukup kuat namun tetap mudah dilepas dengan tangan atau tang ringan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Top Z distance terlalu kecil ($0,05$–$0,10$ mm): support menyatu permanen dan merobek permukaan model.</li><li>Top Z distance terlalu besar ($0,40$ mm ke atas): lapisan pertama di atas support melorot berantakan.</li><li>Support interface layer: lapisan agak rapat di ujung atas support agar alas model lebih rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan awal praktis Top Z distance: sekitar $1 \times h$ (untuk PLA bersih) hingga $1,25 \times h$ (untuk PETG lengket), contoh $0,20$–$0,25$ mm pada tinggi lapisan $0,20$ mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari Top Z distance sama dengan tinggi lapisan $h$. (2) Tambahkan $2$ lapisan interface dengan kepadatan sekitar $70\%$–$80\%$. (3) Uji coba pada potongan kecil overhang sebelum mencetak model berukuran besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model PLA dengan $h = 0,20$ mm, support default jarak Z $0,10$ mm menempel keras. Mengubah Top Z distance ke $0,20$ mm dengan $2$ lapisan interface membuat support terkelupas utuh menyisakan permukaan bawah jauh lebih rapi. Latihan: jika menggunakan PETG yang sangat lengket pada $h = 0,20$ mm, berapa kisaran Top Z distance awal yang lebih aman (jawaban: sekitar $0,22$–$0,28$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi pelepasan support satu ekstruder.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti catatan support PETG pada Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus celah Z menjadi nol pada printer satu ekstruder non-larut sehingga model dan support melebur jadi satu.</p>
  </details>
  <details>
  <summary><h3>E. Teknik Mendesain Ulang (Design for AM) untuk Menghapus Support</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E membahas teknik mendesain ulang (design for am) untuk menghapus support secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan modifikasi geometri kecil di CAD seperti lubang tetesan air (teardrop), chamfer $45^\circ$, dan pemecahan model menjadi dua bagian guna menghilangkan support sepenuhnya (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Mengganti lubang melingkar horizontal dengan bentuk teardrop pada puncak atasnya agar bebas melorot.</li><li>Memotong model kompleks menjadi dua bagian datar lalu menyatukannya memakai lem atau baut setelah cetak.</li><li>Keuntungan ganda: waktu cetak turun, nol sampah support, dan seluruh permukaan mulus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut atap bentuk teardrop dibuat $45^\circ$ ke atas sehingga memenuhi syarat overhang mandiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat mendesain sendiri di CAD, hindari bagian melayang datar besar bila bisa dimiringkan atau dibagi dua. (2) Tambahkan pin penentu posisi sederhana agar dua bagian terbelah terpasang presisi. (3) Cek berapa jam waktu cetak yang dihemat tanpa support.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah housing bulat memerlukan support masif selama $6$ jam bila dicetak utuh. Dengan membelahnya di tengah menjadi dua cangkang datar lalu menyambungnya memakai $4$ sekrup, seluruh cetakan tuntas tanpa support dalam $3$ jam. Latihan: bentuk geometri lubang horizontal apa yang tidak membutuhkan support pada puncak atasnya (jawaban: bentuk teardrop atau atap meruncing $45^\circ$)?</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar Design for Additive Manufacturing (DfAM) khusus FDM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan orientasi cetak di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap model wajib dicetak utuh dalam satu kali jalan meski harus membuang separuh filamen untuk support.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Orientasi Cetak, Anisotropi Kekuatan, dan Toleransi Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dampak arah peletakan model di atas alas terhadap kekuatan mekanis anisotropik (sumbu X-Y jauh lebih kuat dari sumbu Z), kompensasi toleransi lubang, dan penataan banyak objek sekaligus.</p>
  <details>
  <summary><h3>A. Memahami Sifat Anisotropik: Mengapa Sumbu Z Lebih Lemah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A membahas memahami sifat anisotropik: mengapa sumbu z lebih lemah secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa ikatan di sepanjang untaian filamen kontinu (X-Y) jauh lebih kuat daripada ikatan lebur antar-lapisan vertikal (Z) (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Di bidang X-Y, beban ditarik oleh rantai polimer kontinu yang utuh.</li><li>Di sumbu Z, beban berusaha memisahkan garis sambungan antar-lapisan yang rentan retak getas.</li><li>Oleh sebab itu, selalu posisikan arah gaya tarik utama sejajar bidang alas (X-Y), bukan tegak lurus (Z).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan kekuatan tarik arah Z ($\sigma_Z$) sering kali hanya berkisar sekitar $40\%$–$70\%$ dari kekuatan tarik arah bidang alas ($\sigma_{XY}$), bergantung bahan dan suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi arah gaya tarik atau tekuk terbesar yang akan diterima komponen saat dipakai. (2) Putar model di slicer sehingga garis lapisan berjalan sejajar arah beban utama (seperti arah serat kayu). (3) Jangan meletakkan kait tipis atau pengait pegas berdiri tegak melawan sumbu Z.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gantungan berbentuk huruf L yang dicetak berdiri langsung patah rapi tepat pada garis lapisan di sudut tekuknya saat diberi beban $2$ kg. Setelah direbahkan tidur $90^\circ$ agar untaian X-Y mengelilingi penuh bentuk L, gantungan sanggup menahan lebih dari $10$ kg tanpa patah. Latihan: pada arah sumbu mana bagian cetak FDM biasanya paling mudah terbelah retak (jawaban: sumbu Z atau sepanjang batas antar-lapisan)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip rekayasa orientasi beban. Pengujian tarik standar ASTM D638 dibahas dalam rumpun pengujian material.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kekuatan dinding Bab 8.D dengan keputusan penempatan model.</p>
  <h4>Kesalahan umum</h4><p>Mencetak braket penahan beban berat secara berdiri tegak hanya supaya sedikit lebih mudah tanpa support.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Orientasi Terbaik antara Kekuatan, Support, dan Estetika</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B membahas menentukan orientasi terbaik antara kekuatan, support, dan estetika secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan prioritas orientasi cetak ketika syarat kekuatan, minim support, dan kehalusan permukaan saling bertentangan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Prioritas 1 (komponen fungsional): arah kekuatan beban harus aman terlebih dahulu.</li><li>Prioritas 2: luas menempel alas cukup besar agar stabil dan tidak lepas.</li><li>Prioritas 3: minimalkan support pada sisi visual penting dan hindari undakan tangga kasar pada wajah utama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi skor kualitatif sederhana dari tiga faktor: kekuatan arah beban, jumlah support terpakai, dan kemudahan cetak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji $2$–$3$ sudut putaran model di slicer (mis. $0^\circ, 45^\circ, 90^\circ$). (2) Bandingkan waktu cetak, gram support, dan posisi garis lapisan. (3) Pilih orientasi yang memberi kompromi terbaik bagi fungsi produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket sudut sering kali paling kuat dan paling mudah dicetak saat dimiringkan $45^\circ$ di atas support kecil atau direbahkan penuh agar seluruh profil lubang dan sudut menerima untaian X-Y kontinu. Latihan: untuk produk pajangan tanpa beban mekanis, faktor mana yang biasanya naik menjadi prioritas utama (jawaban: kehalusan permukaan wajah depan dan minim bekas support)?</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis keputusan orientasi di slicer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi minim support Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Selalu membiarkan orientasi bawaan berkas STL dari internet tanpa mengecek apakah arahnya sudah benar.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Dimensi, Celah Pas (Clearance), dan Penyusutan Lubang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C membahas toleransi dimensi, celah pas (clearance), dan penyusutan lubang secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa lubang silinder hasil cetak FDM cenderung sedikit lebih kecil dari ukuran CAD dan berapa celah bebas (clearance) yang harus dirancang untuk sambungan pas (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab lubang menyempit: tarikan melingkar garis lelehan panas ke arah pusat dan pembulatan sudut jaring STL.</li><li>Panduan celah awal FDM standar: pas rapat (press fit) $\approx 0,10$–$0,15$ mm, pas geser lancar $\approx 0,20$–$0,30$ mm, pas longgar/engsel $\approx 0,40$–$0,50$ mm.</li><li>Penggunaan fitur 'X-Y Hole Compensation' di slicer untuk mengoreksi ukuran lubang tanpa mengubah CAD.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter lubang rencana $= d_{\text{poros}} + 2 \cdot c$, dengan $c$ nilai celah radial (mm) yang disesuaikan dengan printer masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak balok uji toleransi lubang berukuran kecil ($3$–$10$ mm) memakai printer Anda. (2) Ukur hasil nyata menggunakan jangka sorong (kaliper). (3) Terapkan selisih ukuran tersebut sebagai standar celah desain CAD atau kompensasi slicer.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah baut berdiameter $d = 5,0$ mm tidak muat masuk ke lubang cetakan desain $5,0$ mm karena hasil cetaknya menyusut menjadi $4,7$ mm. Dengan merancang celah $0,25$ mm per sisi (diameter lubang desain $5,5$ mm), baut masuk lurus pas lancar tanpa perlu dibor ulang. Latihan: berapa diameter lubang desain untuk poros $10,0$ mm jika dibutuhkan celah radial $0,20$ mm per sisi (jawaban: $10,4$ mm)?</p>
  <h4>Batas Cakupan</h4><p>Toleransi praktis FDM desktop. Sistem toleransi geometris GD&T presisi tinggi berada di cabang Metrologi dan Inspeksi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran nosel dan kalibrasi aliran Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Merancang dua bagian kotak tutup dengan ukuran luar-dalam persis sama $0,0$ mm celah lalu heran tidak bisa ditutup.</p>
  </details>
  <details>
  <summary><h3>D. Menata Banyak Objek di Satu Alas: Print-by-Layer vs Print-by-Object</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D membahas menata banyak objek di satu alas: print-by-layer vs print-by-object secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pencetakan serentak lapis demi lapis versus selesai satu objek penuh sebelum pindah ke objek berikutnya (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Print-by-layer (normal): satu kegagalan pada satu benda bisa merusak seluruh alas, namun tidak terbatas jarak tabrak kepala cetak.</li><li>Print-by-object (sequential): setiap objek selesai utuh satu per satu (hampir nol stringing antar-objek), tetapi butuh jarak aman lebar agar kepala cetak tidak menabrak benda yang sudah selesai.</li><li>Batas tinggi benda untuk mode Print-by-object agar batang sumbu X tidak menyenggol objek sebelumnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak pemisah minimum antar-objek pada mode berurutan wajib lebih besar dari radius terluar rakitan kipas/kepala cetak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan mode Print-by-layer untuk produksi banyak komponen tinggi atau padat di alas. (2) Gunakan mode Print-by-object untuk komponen kecil rendah ketika ingin menghemat stringing dan meminimalkan risiko gagal total. (3) Selalu periksa batas jarak tabrak otomatis di slicer.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencetak $8$ tutup botol kecil berurutan (Print-by-object) menghilangkan seluruh benang halus yang biasanya terentang di antara tutup saat nosel berpindah-pindah. Latihan: sebutkan bahaya terbesar jika jarak antar-objek terlalu rapat saat memakai mode Print-by-object (jawaban: kepala cetak atau batang gantry menabrak objek yang sudah lebih dulu selesai dicetak)?</p>
  <h4>Batas Cakupan</h4><p>Strategi penataan alas cetak banyak komponen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan efisiensi produksi batch kecil di FDM.</p>
  <h4>Kesalahan umum</h4><p>Mengisi penuh alas cetak $20$ komponen tinggi sekaligus pada printer yang belum terkalibrasi baik sehingga satu lepas memicu kegagalan massal.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Jahitan Sambungan Lapisan (Z-Seam)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E membahas penempatan jahitan sambungan lapisan (z-seam) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola letak titik awal-akhir keliling dinding luar agar bekas sambungan vertikal terlihat rapi atau tersembunyi di sudut tajam (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Aligned/Sharpest corner: menyembunyikan garis jahitan tepat di sudut dalam/luar benda agar tidak terlihat di bidang datar.</li><li>Random: menyebar titik sambungan acak; menghilangkan garis vertikal tetapi memunculkan bintik halus di seluruh permukaan.</li><li>Fungsi fitur 'Scarf Seam' modern untuk memadukan ujung garis secara landai nyaris tak terlihat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan posisi Z-seam menyesuaikan bentuk benda: sudut tajam untuk kotak, belakang tersembunyi untuk silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa posisi titik putih penanda seam di pratinjau slicer. (2) Geser ke sudut belakang atau bagian tidak terlihat memakai fitur seam painting. (3) Pastikan nilai retraction dan pressure advance sudah bersih agar bintik seam minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah tabung silinder mulus, opsi Random meninggalkan puluhan bintik kasar seperti jerawat. Mengubahnya ke Aligned di sisi belakang tabung membuat seluruh tampak depan silinder halus mulus sempurna. Latihan: di mana lokasi paling ideal meletakkan Z-seam pada sebuah kotak persegi (jawaban: tepat di salah satu sudut dalam atau sudut tajam belakang)?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan estetika permukaan tingkat slicer.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian parameter proses sebelum beralih ke troubleshooting cacat (Bab 13–15).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kebocoran filamen pada bintik teratur vertikal padahal sebenarnya itu adalah posisi Z-seam di tengah bidang depan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Diagnosis Masalah Lapisan Pertama, Adhesi, dan Warping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah akar penyebab dan solusi cepat untuk kegagalan paling umum di menit-menit awal pencetakan: lapisan pertama gagal menempel, efek kaki gajah (elephant foot), dan pelengkungan sudut (warping).</p>
  <details>
  <summary><h3>A. Mendiagnosis Gejala Lapisan Pertama: Terlalu Tinggi vs Terlalu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A membahas mendiagnosis gejala lapisan pertama: terlalu tinggi vs terlalu rendah secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri visual tiga kondisi Z-offset pada lembaran uji satu lapisan tipis agar penyetelan akurat dalam satu percobaan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Terlalu tinggi: garis terpisah membentuk celah, bulat seperti kawat, dan mudah terseret lepas nosel.</li><li>Terlalu rendah: permukaan tampak kasar bergelombang bergerigi, transparan terlalu tipis, dan ekstruder berbunyi klik.</li><li>Ideal: seluruh garis menyatu rapat membentuk lembaran rata halus yang tidak robek saat digosok jari.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi celah ideal lapisan pertama umumnya $0,15$–$0,18$ mm untuk tinggi lapisan nominal $0,20$ mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak pola persegi tipis setebal $1$ lapisan di tengah dan empat sudut alas. (2) Sesuaikan Z-offset bertahap per $0,02$ mm sambil meraba kehalusan garis. (3) Simpan nilai offset final ke memori printer.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lembaran uji terkelupas menjadi untaian-untaian terpisah seperti mi, itu tanda pasti nosel terlalu tinggi. Menurunkan Z-offset sebesar $-0,06$ mm menyatukan seluruh garis menjadi lembaran padat halus. Latihan: sebutkan ciri bunyi khas bila nosel terlalu dekat menempel ke permukaan alas (jawaban: bunyi klik dari roda gigi ekstruder karena plastik tertahan tidak bisa keluar)?</p>
  <h4>Batas Cakupan</h4><p>Panduan visual diagnostik lapisan pertama.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kalibrasi mekanik Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menambah lem berulang kali di alas padahal penyebab utamanya adalah Z-offset meleset terlalu tinggi $0,2$ mm.</p>
  </details>
  <details>
  <summary><h3>B. Memperkuat Daya Rekat Alas: Skirt, Brim, dan Raft</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B membahas memperkuat daya rekat alas: skirt, brim, dan raft secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat bantu adhesi tepat guna di slicer untuk benda berukuran alas kecil, tinggi ramping, atau bahan ber-susut besar (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Skirt: garis melingkar terpisah di luar benda (tidak menyentuh model), hanya untuk membersihkan nosel dan cek rata alas.</li><li>Brim: pinggiran datar menyatu mengelilingi alas benda untuk memperluas area kontak tanpa memboroskan bahan.</li><li>Raft: landasan tebal penuh di bawah seluruh benda; boros bahan dan meninggalkan alas kasar, hanya dipakai jika alas fisik sangat tidak rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar brim standar: $4$–$6$ mm untuk PLA kecil, $8$–$12$ mm untuk ABS/Nilon bersudut tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan skirt untuk sebagian besar cetak PLA berbidang alas lebar. (2) Aktifkan brim (termasuk mouse-ear brim di tiap sudut lancip) untuk mencegah sudut terangkat. (3) Gunakan raft hanya sebagai jalan terakhir pada benda kecil berkaki tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder tinggi berdiameter alas hanya $15$ mm terus roboh di tengah proses cetak. Menambahkan brim selebar $6$ mm memperbesar diameter kontak alas menjadi $27$ mm (luas kontak naik dari $177$ ke $573\text{ mm}^2$, lebih dari $3$ kali lipat!). Latihan: berapa kali lebih besar luas lingkaran alas bila diameter kontak bertambah dari $20$ mm menjadi $40$ mm (jawaban: $(40/20)^2 = 4$ kali)?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan fitur adhesi slicer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan warping ABS/Nilon Bab 5.B dan Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skirt dengan harapan menahan sudut warping padahal skirt sama sekali tidak menyentuh badan model.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Warping Sudut pada Benda Persegi Besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C membahas mengatasi warping sudut pada benda persegi besar secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan tindakan teknis berjenjang untuk menghilangkan terangkatnya sudut tajam cetakan dari alas cetak (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab fisik: sudut lancip menerima konsentrasi tegangan tarik susut termal dari dua sisi tegak lurus sekaligus.</li><li>Solusi mekanis: bersihkan alas bebas minyak, tambah brim/mouse-ear, dan perhalus sudut tajam di CAD dengan fillet kecil.</li><li>Solusi termal: matikan angin kipas ruang/AC, tutup enclosure, dan turunkan kipas pendingin lapisan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Menurunkan selisih suhu lingkungan $\Delta T$ secara langsung memangkas gaya tarik susut pada sudut bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan tidak ada hembusan angin AC langsung menyentuh alas cetak. (2) Bersihkan alas dengan sabun hangat atau alkohol IPA. (3) Tambahkan brim atau mouse-ear di sudut tajam serta naikkan suhu alas sedikit ($+5\,^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Baki kotak sepanjang $200$ mm melengkung di keempat sudut saat dicetak di bawah kipas angin plafon. Mematikan hembusan angin langsung dan menambahkan mouse-ear brim berdiameter $15$ mm di tiap sudut membuat seluruh alas rata sempurna. Latihan: mengapa sudut lancip $90^\circ$ jauh lebih mudah mengalami warping dibanding tepi bulat melingkar (jawaban: tegangan tarik susut termal berkumpul memusat di ujung sudut lancip)?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting warping lintas bahan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan mekanisme termal Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan suhu alas melewati batas $T_g$ bahan sehingga dasar benda malah meleleh menggelembung (kaki gajah).</p>
  </details>
  <details>
  <summary><h3>D. Menghilangkan Efek Kaki Gajah (Elephant Foot)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D membahas menghilangkan efek kaki gajah (elephant foot) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi pelebaran tipis pada $1$–$3$ lapisan paling bawah yang mengganggu ketepatan pemasangan komponen presisi (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab: Z-offset terlalu rendah menekan lelehan keluar samping, atau suhu alas terlalu panas melunakkan lapisan dasar di bawah berat badan model.</li><li>Solusi desain CAD: tambahkan chamfer kecil $0,4$–$0,6$ mm di tepi alas bawah.</li><li>Solusi slicer: aktifkan kompensasi 'Elephant Foot Compensation' sebesar $0,1$–$0,2$ mm pada lapisan pertama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai kompensasi awal praktis: $0,15$ mm untuk nosel $0,4$ mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa terlebih dahulu apakah Z-offset sudah tidak terlalu rapat. (2) Turunkan suhu alas $5\,^\circ\text{C}$ bila melebihi $T_g$ bahan (mis. PLA di atas $65\,^\circ\text{C}$). (3) Aktifkan kompensasi kaki gajah di slicer agar ukuran bawah kembali persis sama dengan badan atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua keping kotak snap-fit sulit dirapatkan karena tepi bawahnya melebar $0,3$ mm melebihi dinding atas. Mengaktifkan Elephant Foot Compensation $0,2$ mm dan menurunkan suhu alas PLA dari $65\,^\circ\text{C}$ ke $58\,^\circ\text{C}$ menghasilkan tepi bawah lurus tajam. Latihan: sebutkan satu cara desain di CAD untuk mencegah kaki gajah mengganggu perakitan sudut bawah (jawaban: menambahkan chamfer kecil sekitar $0,5$ mm pada tepi bawah model)?</p>
  <h4>Batas Cakupan</h4><p>Koreksi dimensi lapisan dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi toleransi dimensi Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengamplas kasar setiap tepi bawah puluhan komponen secara manual daripada mengaktifkan kompensasi $0,2$ mm di slicer.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Cepat Sebelum Meninggalkan Printer Berjalan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E membahas daftar periksa cepat sebelum meninggalkan printer berjalan secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pemantauan visual pada lapisan pertama ($5$–$10$ menit awal) guna menangkap sebagian besar kegagalan cetak lebih dini (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Amati minimal sampai lapisan ke-1 dan garis pinggir brim tertempel kokoh tanpa ujung melengkung.</li><li>Pastikan tidak ada gumpalan plastik menempel di sekitar ujung nosel.</li><li>Periksa jalur filamen dari spul ke ekstruder bebas simpul kusut (tangle).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persentase kegagalan cetak fatal yang dapat dicegah sejak 10 menit pertama umumnya sangat besar dibanding total durasi cetak berjam-jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jangan langsung meninggalkan ruangan tepat setelah menekan tombol cetak. (2) Tunggu hingga lapisan pertama selesai mulus. (3) Pastikan ruang gerak kabel dan sisa filamen aman sebelum meninggalkan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang operator meninggalkan cetak $14$ jam tepat setelah tombol Start ditekan; paginya seluruh hotend terbungkus bola plastik raksasa ('blob of death') karena lapisan pertama gagal menempel sejak menit ke-3. Pemantauan $5$ menit awal mencegah kerugian bahan dan kerusakan mesin tersebut. Latihan: sebutkan dua tanda di gulungan filamen yang harus dicek sebelum memulai cetak panjang (jawaban: sisa berat filamen mencukupi dan ujung filamen tidak terselip kusut di bawah gulungan)?</p>
  <h4>Batas Cakupan</h4><p>Disiplin operasional pencegahan kegagalan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian lapisan pertama sebelum beralih ke stringing dan blobbing di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan cetak semalaman berjalan tanpa mengecek lapisan pertama maupun ketersediaan sisa gulungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Diagnosis Stringing, Oozing, Blobs, dan Zits</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah teknik membersihkan benang halus sarang laba-laba (stringing), tetesan bocor saat travel (oozing), serta bintik benjolan permukaan (blobs/zits) secara terurut dari kelembapan hingga retraction.</p>
  <details>
  <summary><h3>A. Mekanisme Terjadinya Stringing dan Oozing</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A membahas mekanisme terjadinya stringing dan oozing secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa lelehan plastik tetap merembes keluar dari lubang nosel saat kepala cetak melompat kosong melintasi celah antar-menara (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Tiga pemicu utama: tekanan sisa di dalam nosel, viskositas plastik terlalu encer (suhu terlalu panas), dan uap air yang mendidih mendorong plastik keluar (filamen lembap).</li><li>Perbedaan stringing tipis seperti jaring laba-laba versus branching/cabang tebal miring akibat oozing berat.</li><li>Peran gerakan travel cepat dalam memutus ikatan benang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi suhu nosel, semakin rendah kekentalan lelehan sehingga laju oozing gravitasi meningkat tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan jenis bahan dan kondisi kelembapan gulungan terlebih dahulu. (2) Amati apakah benang hanya muncul halus atau disertai bercak gumpalan tebal di tepi masuk menara. (3) Jalankan perbaikan berurutan: keringkan filamen, turunkan suhu, setel retraction, naikkan travel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua menara uji menunjukkan benang tebal disertai bunyi letupan kecil. Pengukuran membuktikan filamen belum dikeringkan selama $6$ bulan; setelah dikeringkan $5$ jam, $80\%$ benang langsung lenyap bahkan sebelum mengubah angka retraction. Latihan: mengapa mengeringkan filamen selalu menjadi langkah pertama sebelum menyetel retraction (jawaban: karena uap air mendidih mendorong lelehan keluar terus-menerus sehingga retraction tidak akan pernah efektif)?</p>
  <h4>Batas Cakupan</h4><p>Urutan diagnosis akar masalah stringing.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pengendalian kelembapan Bab 4.D dan Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan jarak retraction setinggi mungkin tanpa pernah memeriksa suhu nosel atau kelembapan filamen.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Jarak dan Kecepatan Retraction</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B membahas kalibrasi jarak dan kecepatan retraction secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang tarik balik (retraction length) dan kecepatannya melalui uji menara retraction bertahap sesuai jenis ekstruder (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi retraction: menarik mundur filamen sedikit saat gerak travel untuk menurunkan tekanan di ujung nosel.</li><li>Rentang aman awal: direct-drive $0,5$–$2,0$ mm (kecepatan $25$–$45$ mm/s); Bowden $4,0$–$7,0$ mm (kecepatan $35$–$60$ mm/s).</li><li>Bahaya retraction terlalu panjang: menarik lelehan plastik ke zona dingin heat break dan memicu penyumbatan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji menara bertahap (mis. `0,5 menuju 1,0 menuju 1,5 menuju 2,0` mm untuk direct-drive) memungkinkan pemilihan angka terkecil yang sudah bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih rentang uji yang cocok dengan tipe ekstruder Anda (Bab 2.B). (2) Cetak dua menara kecil tanpa mengubah suhu. (3) Pilih nilai retraction terpendek yang menghasilkan celah bersih tanpa benang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada printer direct-drive, menara uji dengan retraction $0,4$ mm masih berserabut, $0,8$ mm bersih total, dan $1,2$ mm juga bersih. Pilihan terbaik adalah $0,8$ mm (terpendek yang efektif) agar cetak lebih cepat dan aman dari penyumbatan. Latihan: mengapa kita memilih jarak retraction terkecil yang sudah efektif dibanding jarak jauh (jawaban: menghemat waktu cetak dan mencegah plastik cair tertarik naik ke zona dingin yang menyumbat hotend)?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi retraction standar printer FDM.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan arsitektur ekstruder Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel retraction $6$ mm pada hotend direct-drive all-metal sehingga nosel terus tersumbat di tengah cetak.</p>
  </details>
  <details>
  <summary><h3>C. Fitur Pendukung Slicer: Z-Hop, Wipe, dan Combing</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C membahas fitur pendukung slicer: z-hop, wipe, dan combing secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fitur gerak pintar di slicer untuk menyembunyikan bekas lelehan tanpa memperbesar retraction secara berlebihan (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Combing / Avoid crossing walls: mengarahkan travel melintas di dalam rongga infill sehingga benang tersembunyi di dalam badan benda.</li><li>Wipe while retracting: menggeser ujung nosel mundur tipis di atas dinding sebelum melompat agar sisa tetesan tersapu bersih.</li><li>Z-hop: mengangkat kepala cetak sedikit saat melompat (bagus untuk mencegah tabrakan, tetapi berisiko menambah stringing halus bila dipakai berlebih).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai Z-hop aman bila dibutuhkan berkisar $0,2$–$0,4$ mm (setara $1$–$2$ tinggi lapisan).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Aktifkan Combing (di dalam infill saja) agar travel jarang melompati ruang luar kosong. (2) Aktifkan Wipe while retracting untuk permukaan luar yang bersih. (3) Matikan Z-hop kecuali nosel terbukti sering menyenggol cetakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengaktifkan fitur Avoid Crossing Walls membuat nosel selalu memutar lewat dalam keliling dinding saat berpindah dari satu pilar ke pilar lain, menghapus seluruh benang melintang di bagian muka benda. Latihan: kapan Z-hop justru tidak disarankan untuk diaktifkan terus-menerus (jawaban: saat berhadapan dengan stringing halus karena mengangkat nosel vertikal memicu tarikan benang vertikal tipis)?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan perjalanan pintar tingkat slicer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi cetak bersih pada TPU Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan Z-hop tinggi $2$ mm di setiap perpindahan yang justru memperlambat cetak dan memperparah benang.</p>
  </details>
  <details>
  <summary><h3>D. Menghilangkan Bintik Permukaan (Blobs dan Zits)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D membahas menghilangkan bintik permukaan (blobs dan zits) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab bintik menonjol di dinding luar, antara posisi Z-seam, tekanan berlebih saat berhenti, atau jeda pemrosesan kartu memori lambat (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Bintik teratur lurus vertikal: kemungkinan besar adalah posisi Z-seam (atur di sudut belakang, Bab 12.E).</li><li>Bintik acak tidak beraturan disertai bunyi jeda mikro: fitur Power Loss Recovery atau kartu SD lambat yang membuat kepala cetak berhenti sekejap sambil bocor.</li><li>Solusi: gunakan kartu SD kelas baik, rapikan resolusi STL yang terlalu padat, dan aktifkan kalibrasi Linear/Pressure Advance.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Semakin padat titik sudut melengkung pada STL kecil, semakin banyak perintah G-code per detik yang harus dibaca papan kendali printer.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa pola bintik: lurus teratur (seam) vs acak berantakan (jeda data atau retraction). (2) Jika acak di permukaan melengkung halus, uji matikan sementara fitur Power Loss Recovery atau kurangi resolusi jaring berlebihan. (3) Lakukan kalibrasi Pressure Advance bila firmware mendukung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder penuh bintik acak pada printer desktop biasa langsung mulus sempurna setelah fitur Power Loss Recovery dimatikan (mengurangi jeda penulisan kartu SD di setiap lapisan). Latihan: jika seluruh bintik tersusun rapi membentuk satu garis lurus dari bawah ke atas, pengaturan slicer apa yang perlu diperiksa (jawaban: lokasi penempatan Z-seam)?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis dua penyebab utama bintik permukaan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengaturan Z-seam Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Mengutak-atik angka retraction berkali-kali pada masalah bintik acak yang nyatanya berasal dari jeda baca kartu SD lambat.</p>
  </details>
  <details>
  <summary><h3>E. Membersihkan Sisa Benang Halus Secara Aman Pasca-Cetak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E membahas membersihkan sisa benang halus secara aman pasca-cetak secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara cepat menghilangkan sisa benang rambut tipis yang masih tersisa setelah pencetakan tanpa melelehkan detail produk (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Sapuan cepat udara hangat dari heat gun atau korek gas kecil (gerakan menyapu cepat, tidak berhenti di satu titik).</li><li>Pembersihan tepi tajam memakai pisau deburring atau gunting potong presisi (flush cutter).</li><li>Bahaya memanaskan terlalu lama pada PLA karena $T_g$ rendah mudah melengkungkan dinding tipis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Paparan sapuan panas cukup sepersekian detik karena benang tipis meleleh jauh lebih cepat daripada badan dinding tebal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Letakkan komponen di alas tahan panas. (2) Sapukan heat gun secara cepat dari jarak aman hingga benang rambut mengerut hilang. (3) Potong sisa bintik besar dengan flush cutter tanpa mencungkil permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Beberapa benang rambut PLA yang hampir tak terlihat di antara pilar menara langsung menghilang bersih setelah disapu heat gun selama $2$ detik dari jarak $15$ cm. Latihan: mengapa nyala api atau heat gun tidak boleh diarahkan diam lama pada satu titik dinding tipis (jawaban: akan melunakkan dan melengkungkan dinding model karena melampaui $T_g$)?</p>
  <h4>Batas Cakupan</h4><p>Pembersihan permukaan ringan pasca-cetak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pascaproses lengkap di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pisau tajam mengarah ke tubuh saat memotong sisa gumpalan plastik keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Diagnosis Layer Delamination, Under-Extrusion, dan Cacat Mekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kegagalan struktural dan mekanis printer FDM: pemisahan antar-lapisan (delamination), kekurangan aliran plastik (under-extrusion/clog), pergeseran lapisan (layer shift), dan perawatan preventif.</p>
  <details>
  <summary><h3>A. Mendiagnosis Layer Delamination (Lapisan Retak Terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A membahas mendiagnosis layer delamination (lapisan retak terpisah) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab lemahnya ikatan antar-lapisan dan cara mengatasinya agar komponen fungsional tetap utuh menerima beban (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Tiga penyebab utama: suhu nosel terlalu rendah, kipas pendingin terlalu kuat, atau angin dingin ruang kerja (terutama pada ABS/Nilon).</li><li>Penyebab keempat: tinggi lapisan terlalu tebal melampaui aturan $75\%$ diameter nosel (Bab 8.A).</li><li>Tindakan perbaikan cepat: naikkan suhu nosel $+5$–$10\,^\circ\text{C}$, kurangi kipas, dan pastikan ruang cetak hangat stabil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan sambungan antar-lapisan bergantung pada difusi termal rantai polimer sebelum suhu turun di bawah $T_g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa suhu cetak dan daya kipas terhadap jenis bahan. (2) Cek apakah ada celah under-extrusion yang ikut melemahkan kontak lapisan. (3) Uji patah contoh balok kecil setelah menaikkan suhu $+10\,^\circ\text{C}$ untuk memastikan perbaikan berhasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen ABS retak rapi di tengah ketinggian selama pencetakan berlangsung karena suhu ruang terlalu dingin ($22\,^\circ\text{C}$). Memasang penutup enclosure dan menurunkan kipas ke $0\%$ menghilangkan retak tersebut sepenuhnya. Latihan: sebutkan dua parameter slicer pertama yang diperiksa saat lapisan PLA mudah terkelupas terpisah (jawaban: suhu nosel terlalu rendah dan tinggi lapisan terlalu besar atau kipas berlebih)?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis retak antar-lapisan struktural.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan suhu Bab 9.D dan tinggi lapisan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menutup retak delamination hanya dengan lem dari luar tanpa memperbaiki lemahnya ikatan panas saat dicetak.</p>
  </details>
  <details>
  <summary><h3>B. Mendiagnosis Under-Extrusion dan Penyumbatan Nosel (Clog)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B membahas mendiagnosis under-extrusion dan penyumbatan nosel (clog) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola dinding berongga tipis seperti spons akibat kurangnya pasokan filamen serta membedakan penyebab mekanis dari sumbatan panas (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab mekanis: roda gigi ekstruder aus/kotor, pegas penjepit kendur, atau gulungan filamen macet tersangkut.</li><li>Penyebab termal: suhu terlalu rendah, kecepatan volumetrik melebihi $Q_{\max}$ (Bab 9.B), atau heat creep di heat break.</li><li>Penyebab sumbatan: debu menempel pada filamen atau sisa partikel karbon/kayu mengganjal lubang nosel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika aliran fisik turun di bawah kebutuhan $Q_v$, ketebalan dinding aktual lebih tipis dari nilai desain sehingga bagian cetak rapuh diremas jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah spul berputar lancar tanpa tersangkut. (2) Bersihkan serbuk plastik di gigi ekstruder dan cek kekencangan pegas. (3) Lakukan pembersihan jarum nosel atau metode cold pull (tarik dingin) bila terindikasi sumbatan sebagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu printer tiba-tiba mencetak dinding luar tipis berlubang seperti sarang laba-laba setelah $20$ jam cetak. Pemeriksaan menemukan baut pegas ekstruder kendur sehingga roda gigi selip tidak menggigit filamen; mengencangkannya langsung memulihkan aliran normal. Latihan: apa yang dimaksud teknik 'cold pull' saat membersihkan nosel (jawaban: memanaskan filamen lalu mendinginkannya ke suhu hangat agar kotoran ikut menempel dan tertarik keluar bersama filamen dari dalam nosel)?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting aliran kurang dan penyumbatan dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti batas laju alir volumetrik Bab 9.B dan kalibrasi E-steps Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan angka Flow Rate ke $130\%$ untuk menutupi sumbatan sebagian di dalam nosel.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Over-Extrusion dan Permukaan Kasar Bergelombang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C membahas mengatasi over-extrusion dan permukaan kasar bergelombang secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda kelebihan plastik yang membuat ukuran luar membesar, sudut tumpul menggelembung, dan permukaan atas berkerut kasar akibat gesekan nosel (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Ciri visual: tepi dinding luar lebih lebar dari CAD, lubang baut mengecil parah, dan bunyi nosel menyeret lapisan atas.</li><li>Penyebab: diameter filamen aktual lebih besar dari $1,75$ mm (mis. $1,80$ mm), E-steps berlebih, atau Flow Rate terlalu tinggi.</li><li>Solusi: ukur diameter filamen di $3$ titik memakai kaliper, periksa E-steps, lalu turunkan Flow Rate per $2\%$–$3\%$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi laju aliran sederhana: $F_{\text{baru}} = F_{\text{lama}} \times \frac{w_{\text{target}}}{w_{\text{ukur}}}$ (dari uji dinding tunggal).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur ketebalan dinding kotak uji kalibrasi ber-dinding tunggal/ganda dengan jangka sorong. (2) Bandingkan terhadap lebar garis target di slicer. (3) Sesuaikan nilai Flow Rate agar tebal dinding aktual tepat cocok dengan rancangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target lebar garis ganda adalah $0,90$ mm namun hasil ukur menunjukkan $0,99$ mm pada $F_{\text{lama}} = 100\%$, maka aliran baru adalah $100\% \times (0,90 / 0,99) \approx 90,9\%$ ($\approx 91\%$). Latihan: hitung $F_{\text{baru}}$ bila tebal terukur $0,84$ mm untuk target $0,80$ mm pada aliran awal $100\%$ (jawaban: $100 \times 0,80/0,84 \approx 95,2\%$)?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi kelebihan aliran berbasis pengukuran fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketepatan dimensi Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Flow Rate $100\%$ pada gulungan filamen yang diameternya membengkak menjadi $1,82$ mm.</p>
  </details>
  <details>
  <summary><h3>D. Mendiagnosis Pergeseran Lapisan (Layer Shift)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D membahas mendiagnosis pergeseran lapisan (layer shift) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan penyebab loncatnya seluruh sisa lapisan ke satu arah mendatar di tengah pencetakan dan mencegahnya terulang (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab mekanis: sabuk X/Y terlalu kendur, sekrup puli motor (grub screw) longgar, atau rel kotor seret.</li><li>Penyebab tabrakan: nosel menyangkut pada pinggiran overhang keriting atau infill Grid yang menonjol.</li><li>Penyebab elektrik/kecepatan: akselerasi terlalu tinggi atau motor stepper overheat sehingga kehilangan langkah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Satu gigi loncat pada sabuk GT2 ($2$ mm pitch) atau puli longgar langsung memicu geseran permanen di seluruh lapisan di atasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati arah pergeseran (sumbu X saja atau Y saja) untuk mempersempit pemeriksaan. (2) Periksa tegangan sabuk dan pastikan grub screw puli mengunci tepat di sisi datar poros motor. (3) Bersihkan rel dan lumasi ringan bila terasa seret.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap kali mencetak tinggi di atas $50$ mm, seluruh objek bergeser $4$ mm ke arah sumbu X. Pemeriksaan menemukan sekrup pengunci puli X agak kendur sehingga selip saat gerakan travel cepat. Mengencangkannya dengan sedikit perekat ulir (threadlocker) menyelesaikan masalah tuntas. Latihan: sebutkan satu pemicu layer shift yang berasal dari parameter slicer, bukan sabuk kendur (jawaban: akselerasi atau kecepatan travel terlalu tinggi sehingga motor kehilangan langkah, atau tabrakan pada infill Grid)?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting kegagalan gerak sumbu X/Y.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas akselerasi Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menegangkan sabuk sekeras kawat gitar hingga merusak bantalan motor tanpa memeriksa kekencangan grub screw.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal Perawatan Preventif Rutin Printer FDM</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E membahas jadwal perawatan preventif rutin printer fdm secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist perawatan sederhana mingguan dan bulanan agar mesin tetap akurat dan jarang gagal cetak (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Harian/tiap cetak: bersihkan alas dengan IPA/sabun dan cek ujung nosel dari kerak plastik.</li><li>Mingguan/bulanan: bersihkan debu rel/batang ulir Z, cek tegangan sabuk, periksa gigi ekstruder, dan cek tanda aus konektor daya.</li><li>Kwartalan: kalibrasi ulang Z-offset, periksa keausan lubang nosel (ganti bila membesar tumpul).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; pemeliharaan dilakukan berbasis interval jam cetak (mis. tiap $100$–$200$ jam operasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tempel lembar log perawatan singkat di samping mesin. (2) Berikan pelumas kering/gemuk ringan khusus batang ulir Z (hindari pelumas lengket pada sabuk karet). (3) Ganti nosel kuningan secara berkala setelah beberapa kilogram filamen.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah $6$ bulan pemakaian berat, cetak mulai kurang tajam dan permukaan ber-stringing. Penggantian nosel kuningan $0,4$ mm yang sudah aus tumpul langsung mengembalikan ketajaman awal dengan biaya sangat murah. Latihan: mengapa sabuk karet X/Y tidak boleh dilumasi oli atau gemuk (jawaban: pelumas merusak karet dan membuat debu menempel sehingga sabuk mudah selip)?</p>
  <h4>Batas Cakupan</h4><p>Perawatan rutin tingkat pengguna printer desktop.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian diagnosis masalah sebelum masuk ke pascaproses dan aplikasi Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Menunggu printer macet total atau kabel terbakar baru melakukan pemeriksaan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pascaproses, Perakitan, dan Penyempurnaan Permukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah langkah praktis setelah komponen keluar dari printer: pelepasan support aman, pengamplasan bertahap, pengecatan dasar, pemasangan sisipan ulir kuningan (heat-set insert), dan penyambungan bagian terpisah.</p>
  <details>
  <summary><h3>A. Teknik Pelepasan Support dan Perapian Tepi Aman</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A membahas teknik pelepasan support dan perapian tepi aman secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan alat dan teknik memotong brim serta melepas struktur support tanpa merusak detail halus atau melukai tangan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan flush cutter, tang lancip, dan pisau deburring (hindari menarik paksa support tipis dekat lengan rapuh).</li><li>Arah pisau selalu menjauhi jari dan badan.</li><li>Melepas support saat benda sudah benar-benar dingin agar tidak melengkung berubah bentuk.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; prosedur keselamatan kerja manual di meja pascaproses.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tunggu benda dingin sebelum dilepas dari alas. (2) Kelupas brim memakai pisau deburring satu tarikan halus. (3) Potong jembatan penghubung support besar terlebih dahulu lalu bersihkan sisanya perlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencabut paksa support dari engsel tipis cetak 3D langsung mematahkan poros engselnya. Memotong batang support menjadi potongan pendek memakai flush cutter terlebih dahulu memungkinkan pelepasan bersih tanpa gaya tekuk pada engsel. Latihan: mengapa benda harus dibiarkan dingin dulu sebelum mencabut brim atau support keras (jawaban: saat masih hangat mendekati $T_g$, plastik masih lunak sehingga mudah tertarik melengkung permanen)?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pelepasan support manual.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti penyetelan jarak Z support Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai gunting besar atau obeng minus tumpul mencongkel support langsung ke arah telapak tangan.</p>
  </details>
  <details>
  <summary><h3>B. Pengamplasan Bertahap, Dempul, dan Pengecatan Dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B membahas pengamplasan bertahap, dempul, dan pengecatan dasar secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tahapan mekanis meratakan garis lapisan untuk mendapatkan tampilan akhir halus seperti komponen cetak injeksi (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Pengamplasan basah (wet sanding) bertahap dari grit kasar (`120`–`220`) menuju halus (`400`–`800`–`1200`).</li><li>Mengapa pengamplasan basah penting khusus PLA: mencegah panas gesek melunakkan plastik dan menahan debu plastik agar tidak terhirup.</li><li>Penggunaan semprotan filler primer untuk menutup goresan mikro sebelum cat warna akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan nomor grit dilakukan bertahap (sekitar dua kali lipat grit sebelumnya) agar goresan tahap lama terhapus sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan permukaan dan ampelas basah memakai grit `220` untuk menghilangkan garis kasar. (2) Semprot lapisan tipis filler primer lalu biarkan kering. (3) Ampelas halus ulang memakai grit `400`–`600` dan akhiri dengan cat warna tipis berlapis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup prototipe casing sensor diamplas kering cepat memakai mesin gerinda sehingga permukaan PLA malah meleleh bergumpal akibat panas gesek. Beralih ke amplas basah manual grit `220 menuju 400 menuju 800` dengan satu lapis filler primer menghasilkan permukaan licin siap cat. Latihan: sebutkan dua manfaat membasahi kertas amplas dengan air saat menghaluskan PLA (jawaban: mendinginkan permukaan agar plastik tidak meleleh dan mengikat debu halus agar tidak beterbangan terhirup)?</p>
  <h4>Batas Cakupan</h4><p>Teknik penghalusan permukaan mekanis umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penghalusan kimia uap aseton khusus ABS di Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyemprot cat mengilap pada permukaan FDM mentah sehingga seluruh garis lapisan justru makin menonjol terlihat.</p>
  </details>
  <details>
  <summary><h3>C. Memasang Sisipan Ulir Kuningan (Heat-Set Inserts)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C membahas memasang sisipan ulir kuningan (heat-set inserts) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membuat sambungan baut kuat tahan bongkar-pasang berulang pada komponen plastik cetak 3D memakai mur sisipan kuningan panas (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa ulir langsung di dalam plastik cepat aus bila baut dibuka-tutup lebih dari beberapa kali.</li><li>Ukuran lubang desain mengikuti spesifikasi pabrikan sisipan kuningan (biasanya sedikit lebih kecil dari diameter luar bergerigi insert).</li><li>Pemasangan lurus tegak memakai mata solder bersuhu terkontrol sedikit di atas suhu cetak filamen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tebal dinding di sekitar lubang sisipan dijaga cukup memadai (umumnya minimal $3$–$4$ perimeter atau $1,5$–$2,0$ mm) agar plastik mampu mengalir mengisi alur pengunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak lubang sesuai panduan diameter sisipan (mis. lubang sekitar $4,0$–$4,2$ mm untuk insert M3 umum). (2) Letakkan insert di atas lubang dan tekan lurus ke bawah memakai mata solder khusus secara perlahan. (3) Berhenti rata dengan permukaan dan biarkan dingin sebelum mengencangkan baut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada casing robot yang sering dibuka untuk ganti baterai, baut M3 langsung di plastik aus setelah $4$ kali buka. Setelah memasang heat-set insert kuningan M3, baut dapat dibuka-tutup puluhan kali tetap kencang sempurna. Latihan: mengapa mata solder tidak boleh ditekan miring saat mendorong insert ke dalam lubang plastik (jawaban: akan membuat sumbu ulir miring sehingga baut nantinya tidak lurus dan sulit mengunci bagian tutup)?</p>
  <h4>Batas Cakupan</h4><p>Teknik penguatan sambungan mekanis standar pada komponen fungsional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi toleransi lubang Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai lubang dengan hanya $1$–$2$ dinding tipis sehingga insert panas menembus rongga infill kosong tanpa cengkeraman kuat.</p>
  </details>
  <details>
  <summary><h3>D. Menyambung Dua Bagian Cetak: Lem, Pin, dan Sambungan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D membahas menyambung dua bagian cetak: lem, pin, dan sambungan mekanis secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi penyatuan komponen yang melebihi ukuran alas printer menggunakan perekat yang tepat, pin penentu posisi, atau baut (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Lem cyanoacrylate (lem instan) cocok untuk penyambungan cepat PLA/PETG; lem epoksi dua komponen untuk beban lebih tinggi.</li><li>Fungsi pin/dowel pemandu atau sambungan lidah-alur (dovetail) untuk memastikan dua keping sejajar akurat saat direkatkan.</li><li>Pengelasan gesek ringan memakai sisa filamen untuk menutup celah sambungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penambahan pin penyelarasan kecil dengan celah pas $0,15$–$0,20$ mm mencegah kedua sisi bergeser saat lem belum kering.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Potong model besar di slicer dengan fitur Cut + Connectors (dowel/dovetail). (2) Amplas tipis bidang kontak sambungan agar lem menggigit lebih kuat. (3) Jepit rapat kedua bagian selama waktu pengeringan lem.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pelindung kabel panjang $420$ mm melebihi alas cetak $250$ mm sehingga dibagi menjadi $2$ bagian @ $210$ mm dengan dua lubang pin pemandu. Setelah disambung lem epoksi dan pin, kedua bagian lurus rapat hampir tak terlihat sambungannya. Latihan: sebutkan satu keuntungan menambahkan sambungan lidah-alur atau pin sebelum mengelem dua potongan cetak (jawaban: menjamin posisi kedua bagian tetap sejajar presisi dan menambah luas bidang ikat lem)?</p>
  <h4>Batas Cakupan</h4><p>Penyambungan praktis komponen multi-bagian.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti strategi pemotongan model minim support Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Mengelem dua permukaan licin rata tanpa pin pemandu sehingga sambungan miring dan lemah menahan beban tekuk.</p>
  </details>
  <details>
  <summary><h3>E. Annealing Termal Sederhana untuk Meningkatkan Ketahanan Panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E membahas annealing termal sederhana untuk meningkatkan ketahanan panas secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan konsep pemanasan terkendali pasca-cetak (annealing) untuk menaikkan derajat kristalinitas dan ketahanan suhu filamen semi-kristalin seperti PLA tertentu atau nilon (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Tujuan annealing: melepas tegangan dalam sisa cetak dan menaikkan ketahanan panas permukaan.</li><li>Risiko utama: benda dapat sedikit menyusut di bidang X-Y dan memuai tipis di sumbu Z atau melengkung bila tidak ditopang.</li><li>Kebutuhan uji coba penyusutan awal sebelum memanaskan komponen berdimensi kritis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perubahan dimensi susut setelah annealing biasanya diukur secara empiris per merek bahan (dapat mencapai $1\%$–$3\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan varian filamen mendukung proses annealing (mis. HTPLA atau nilon). (2) Gunakan oven suhu akurat terkendali, bukan pemanas tak stabil. (3) Topang komponen di atas bed pasir halus atau dudukan tahan panas bila bentuknya mudah melengkung.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sampel bracket uji PLA khusus annealing mengalami penyusutan panjang $1,5\%$ setelah dipanaskan. Maka untuk mencetak komponen akurat pasca-annealing, model diskalakan sekitar $101,5\%$ sebelum dicetak. Latihan: sebutkan satu risiko dimensi terbesar bila melakukan annealing pada komponen presisi tanpa uji sampel terlebih dahulu (jawaban: lubang dan ukuran keseluruhan meleset akibat susut atau melengkung tidak merata)?</p>
  <h4>Batas Cakupan</h4><p>Pengantar pascaproses termal opsional. Studi metalurgi/kristalinitas polimer lanjut berada di rumpun Material.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pascaproses sebelum masuk ke studi kasus terpadu Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan komponen ABS atau PLA biasa ke oven terlalu panas hingga meleleh kehilangan bentuk sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Mencetak Braket Sensor Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh keputusan Buku 12, pemilihan bahan, orientasi beban, parameter slicing, batas laju alir volumetrik, estimasi berat/biaya, serta mitigasi cacat, dalam satu studi kasus lengkap pembuatan braket sensor dudukan bengkel.</p>
  <details>
  <summary><h3>A. Spesifikasi Fungsi dan Pemilihan Filamen Braket Sensor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A membahas spesifikasi fungsi dan pemilihan filamen braket sensor secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan filamen paling tepat dari lima kandidat utama berdasarkan suhu ruang kerja, paparan minyak ringan, beban mekanis, dan ketersediaan printer terbuka (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat lingkungan: suhu maksimum sekitar $55$–$60\,^\circ\text{C}$ di dekat motor listrik, sesekali terkena percikan oli.</li><li>Kendala alat: hanya tersedia printer Kartesian terbuka tanpa enclosure.</li><li>Keputusan bahan: PLA gagal karena $T_g \approx 60\,^\circ\text{C}$, ABS rawan warping tanpa enclosure, maka **PETG** ($T_g \approx 80\,^\circ\text{C}$) dipilih sebagai solusi terbaik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan bahan mengikuti saringan syarat suhu: $T_{\text{operasi}} + \text{margin} \le T_g$ ($60\,^\circ\text{C} + 15\,^\circ\text{C} \le 80\,^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat suhu puncak, paparan kimia/UV, dan beban benturan. (2) Coret bahan yang melanggar batas suhu atau butuh enclosure bila tidak tersedia. (3) Pilih bahan paling mudah dan hemat dari kandidat yang lolos (PETG).</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan PETG memenuhi batas suhu $60\,^\circ\text{C}$ sekaligus tahan percikan oli ringan tanpa perlu membeli printer tertutup. Latihan: bila kelak braket dipindah ke lingkungan panas $90\,^\circ\text{C}$ di dalam ruang mesin, bahan mana yang harus dipilih (jawaban: ABS/ASA atau nilon menggunakan printer tertutup enclosure)?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus sintetis terpadu khusus Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan matriks keputusan bahan Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai PLA biasa pada lingkungan $60\,^\circ\text{C}$ sehingga braket melengkung turun dalam satu hari kerja.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Orientasi Beban, Dinding, dan Infill Braket</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B membahas penentuan orientasi beban, dinding, dan infill braket secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih orientasi tidur menyamping agar gaya tekuk lengan braket sejajar untaian kontinu X-Y serta mengatur kombinasi dinding dan infill efisien (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Beban utama berupa gaya tekuk ke bawah pada ujung lengan sensor berbentuk L.</li><li>Orientasi tidur menyamping menempatkan seluruh kontur huruf L berada pada bidang X-Y kontinu (bebas retak antar-lapisan Z).</li><li>Kombinasi struktur: $4$ dinding ($w = 0,45$ mm $\to 1,8$ mm) + $25\%$ infill Gyroid + $5$ lapisan atas/bawah ($1,0$ mm).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tebal dinding $t_w = 4 \times 0,45 = 1,8$ mm dan tebal kulit atas/bawah $t_t = 5 \times 0,20 = 1,0$ mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Putar model huruf L tidur rata pada sisi sampingnya di slicer. (2) Pastikan seluruh lubang baut sejajar rapi dengan tambahan celah pas $+0,25$ mm per sisi. (3) Terapkan $4$ dinding dan Gyroid $25\%$ tanpa support.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan orientasi menyamping, braket tidak memerlukan support sama sekali sekaligus menaikkan kekuatan tekuk hingga jauh melampaui posisi berdiri. Latihan: jika tersedia sisipan kuningan M4, mengapa $4$ dinding ($1,8$ mm) lebih aman dibanding $2$ dinding ($0,9$ mm) (jawaban: memberikan massa plastik lebih tebal agar ulir pengunci insert mencengkeram kuat)?</p>
  <h4>Batas Cakupan</h4><p>Integrasi desain kekuatan orientasi dan dinding.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8.D–E, Bab 10.C, dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mencetak braket L secara berdiri tegak demi menghemat sedikit luas alas.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Parameter Kecepatan, Laju Alir, dan Suhu PETG</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C membahas verifikasi parameter kecepatan, laju alir, dan suhu petg secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah pengaturan kecepatan cetak PETG aman di bawah batas kemampuan leleh hotend standar ($Q_{\max} = 10\text{ mm}^3/\text{s}$ untuk PETG) (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Parameter terpilih: nosel $0,4$ mm ($w = 0,45$ mm), $h = 0,20$ mm, suhu nosel $235\,^\circ\text{C}$, alas $75\,^\circ\text{C}$ (pelat PEI bertekstur), kipas $30\%$.</li><li>Kecepatan dinding luar $45$ mm/s; kecepatan infill $80$ mm/s; travel $180$ mm/s.</li><li>Uji laju alir volumetrik maksimum pada segmen tercepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$Q_v = v_{\max} \times w \times h = 80 \times 0,45 \times 0,20$$</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $Q_v$ pada kecepatan dinding luar ($45$ mm/s). (2) Hitung $Q_v$ pada kecepatan infill ($80$ mm/s). (3) Verifikasi keduanya berada nyaman di bawah $Q_{\max} = 10\text{ mm}^3/\text{s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dinding luar: $Q_v = 45 \times 0,45 \times 0,20 = 4,05\text{ mm}^3/\text{s}$. Pada infill tercepat: $Q_v = 80 \times 0,45 \times 0,20 = 7,20\text{ mm}^3/\text{s}$ (aman di bawah batas $10\text{ mm}^3/\text{s}$). Latihan: berapa $Q_v$ bila kecepatan dinaikkan ke $120$ mm/s dengan $w = 0,45$ mm dan $h = 0,20$ mm (jawaban: $10,8\text{ mm}^3/\text{s}$, melewati batas $10$ sehingga berisiko under-extrusion)?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi termal-mekanis sebelum mulai mencetak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6.A–B dan Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kecepatan infill $150$ mm/s pada PETG tanpa memeriksa batas kemampuan leleh hotend.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Massa, Panjang Filamen, dan Biaya Bahan Braket</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D membahas estimasi massa, panjang filamen, dan biaya bahan braket secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan massa PETG ($\rho = 1,27\text{ g/cm}^3$) dan biaya produksi langsung untuk satu batch kecil $10$ braket (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Volume total satu braket dari slicer: $V = 28\text{ cm}^3$ ($28.000\text{ mm}^3$).</li><li>Harga gulungan PETG Rp200.000 per $1.000$ gram (Rp200/gram).</li><li>Tambahan cadangan kegagalan/brim sebesar $10\%$ untuk perencanaan pengadaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$$m_{\text{unit}} = \rho \cdot V, \qquad C_{\text{bahan}} = m_{\text{total}} \times c_g$$</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung massa satu braket ($1,27 \times 28$). (2) Kalikan dengan $10$ unit dan tambahkan cadangan $10\%$. (3) Kalikan dengan harga per gram untuk biaya bahan total.</p>
  <h4>Contoh &amp; latihan</h4><p>Massa satu braket adalah $1,27 \times 28 = 35,56$ gram. Untuk $10$ unit, massa bersih $= 355,6$ g; ditambah cadangan $10\%$ menjadi $391,2$ g. Biaya bahan total adalah $391,2 \times \text{Rp200} =$ Rp78.240 (sekitar Rp7.824 per braket). Satu gulungan baru ($1.000$ g) cukup untuk mencetak lebih dari $25$ braket. Latihan: berapa panjang filamen $1,75$ mm (luas penampang $2,405\text{ mm}^2$) untuk satu braket volume $28.000\text{ mm}^3$ (jawaban: $28.000 / 2,405 \approx 11.642$ mm atau $11,6$ m)?</p>
  <h4>Batas Cakupan</h4><p>Estimasi biaya bahan langsung (belum termasuk listrik dan depresiasi mesin).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3.D dan Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung cadangan brim dan potensi satu unit gagal saat membeli filamen pas-pasan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Cetak, Uji Pasang, dan Evaluasi Akhir Kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E membahas daftar periksa cetak, uji pasang, dan evaluasi akhir kasus secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan verifikasi sebelum mencetak batch $10$ unit serta pemeriksaan mutu setelah komponen terpasang (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Cetak $1$ unit prototipe pertama terlebih dahulu untuk menguji lubang baut, posisi sensor, dan kekakuan.</li><li>Pastikan filamen PETG sudah dikeringkan $5$ jam pada $60\,^\circ\text{C}$ dan pelat PEI bertekstur bersih.</li><li>Uji coba pemasangan heat-set insert kuningan M4 lalu jalankan pencetakan $9$ unit sisanya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio sukses batch $= \frac{\text{Unit Lolos Uji Dimensi & Fungsi}}{\text{Total Unit Dicetak}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak $1$ unit uji, periksa celah lubang dengan kaliper, dan uji pasang pada sensor nyata. (2) Bila seluruh ukuran pas, cetak sisa $9$ unit (mode Print-by-object atau batch kecil 3–4 unit per alas). (3) Dokumentasikan profil slicer akhir sebagai standar cetak ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $10$ braket dicetak, seluruh $10$ lolos uji pasang dan bebas retak lapisan ($100\%$ sukses). Profil slicer disimpan dengan nama `PETG_BraketSensor_v1.3mf` agar siapa pun dapat mencetak ulang dengan hasil konsisten bulan depan. Latihan: mengapa mencetak $1$ unit uji wajib dilakukan sebelum langsung mengisi alas dengan $10$ braket sekaligus (jawaban: menghindari kerugian besar bahan dan waktu bila ternyata ada kesalahan celah lubang atau dimensi CAD)?</p>
  <h4>Batas Cakupan</h4><p>Penutupan alur kerja terpadu kasus industri ringan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh bab Buku 12 dalam satu alur produksi utuh.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak seluruh batch $10$ unit bersamaan tanpa menguji kesesuaian lubang baut pada satu sampel pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rangkuman Parameter, Daftar Periksa Mutu, dan Jembatan Seri AM</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengumpulkan lembar rujukan cepat lima filamen utama, panduan perawatan dan keselamatan, checklist pra-cetak, serta peta keterkaitan Buku 12 menuju teknologi AM lainnya (Buku 13 sampai Buku 16).</p>
  <details>
  <summary><h3>A. Kartu Referensi Cepat Parameter 5 Filamen Utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A membahas kartu referensi cepat parameter 5 filamen utama secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan rentang suhu nosel, suhu alas, kipas, enclosure, dan pengeringan untuk PLA, ABS/ASA, PETG, Nilon, dan TPU dalam satu acuan ringkas (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>PLA: nosel $190$–$220\,^\circ\text{C}$, alas $50$–$65\,^\circ\text{C}$, kipas $100\%$, kering $45$–$50\,^\circ\text{C}$.</li><li>PETG: nosel $225$–$250\,^\circ\text{C}$, alas $70$–$85\,^\circ\text{C}$, kipas $20$–$50\%$, kering $60$–$65\,^\circ\text{C}$.</li><li>ABS/ASA: nosel $230$–$260\,^\circ\text{C}$, alas $95$–$110\,^\circ\text{C}$, kipas $0$–$20\%$, enclosure wajib.</li><li>Nilon: nosel $250$–$280\,^\circ\text{C}$ (all-metal), alas $70$–$100\,^\circ\text{C}$ + lem, kering $70$–$80\,^\circ\text{C}$; TPU 95A: nosel $215$–$235\,^\circ\text{C}$, pelan $20$–$40$ mm/s.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selalu jadikan label rentang suhu pabrikan gulungan sebagai titik awal sebelum penyetelan halus menara suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cetak kartu referensi ini dan tempelkan di samping meja printer. (2) Tandai profil khusus yang sudah terbukti berhasil per merek filamen. (3) Periksa selalu syarat enclosure dan jenis hotend sebelum memuat bahan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pengguna baru ingin beralih dari PLA ke PETG dan langsung melihat di kartu: alas harus naik ke $75\,^\circ\text{C}$, kipas turun ke $30\%$, dan Z-offset dinaikkan tipis $+0,03$ mm. Latihan: sebutkan dua parameter paling berbeda drastis saat berpindah dari PLA ke ABS (jawaban: suhu alas naik tinggi ke $100\,^\circ\text{C}$ dan kipas dimatikan disertai kewajiban ruang cetak tertutup)?</p>
  <h4>Batas Cakupan</h4><p>Lembar acuan ringkas; rincian perilaku tiap bahan tetap merujuk Bab 4–7.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti data Bab 4 sampai Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan profil cetak PLA untuk seluruh filamen teknik yang berbeda karakter termalnya.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Alur Cepat Troubleshooting 5 Masalah Paling Umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B membahas diagram alur cepat troubleshooting 5 masalah paling umum secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rute pencarian cepat dari gejala cacat menuju pemeriksaan penyebab nomor satu tanpa menebak-nebak acak (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Gagal nempel alas: cek kebersihan alas, Z-offset, suhu alas, lalu tambah brim.</li><li>Warping sudut: cek angin/AC, enclosure, kipas lapisan, lalu tambah mouse-ear brim.</li><li>Stringing lebat: keringkan filamen, turunkan suhu, kalibrasi retraction, naikkan travel.</li><li>Dinding berongga rapuh: cek spul macet, gigi ekstruder, sumbatan nosel, lalu batas $Q_v$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip diagnostik satu variabel: ubah hanya satu parameter setiap uji agar penyebab perbaikan pasti diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi gejala utama dari foto atau benda cacat. (2) Mulai dari langkah paling murah dan paling sering terjadi (mis. bersihkan alas atau keringkan filamen). (3) Catat perubahan yang berhasil dalam log cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat muncul lubang-lubang tipis di dinding cetak, tim mengecek urutan: spul lancar? ya; gigi ekstruder kotor? tidak; batas $Q_v$ terlampaui? ya ($14\text{ mm}^3/\text{s}$ pada hotend $10$). Menurunkan kecepatan menyelesaikan masalah seketika. Latihan: mengapa mengubah lima parameter slicer sekaligus saat troubleshooting justru menghambat pembelajaran (jawaban: kita tidak pernah tahu parameter mana yang sebenarnya memperbaiki atau memperburuk hasil)?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan alur pemecahan masalah Bab 13–15.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh bab diagnosis Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar seluruh hotend sebelum mengecek apakah gulungan filamen hanya tersangkut kusut.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kualitas Pra-Cetak (10 Poin Wajib)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C membahas daftar periksa kualitas pra-cetak (10 poin wajib) secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist satu halaman yang diperiksa sebelum menekan tombol cetak pada komponen penting maupun produksi batch kecil (Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Model valid (manifold), satuan milimeter tepat, orientasi beban sumbu X-Y aman.</li><li>Support hanya bila perlu, Top Z distance sesuai bahan, Z-seam tersembunyi.</li><li>Pratinjau lapisan sudah dicek, sisa berat filamen cukup + $10\%$, alas bersih, Z-offset terverifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan cetak = jumlah butir lulus dari $10$ poin wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lakukan pemeriksaan digital $5$ poin di slicer (model, orientasi, dinding/infill, support, pratinjau). (2) Lakukan pemeriksaan fisik $5$ poin di mesin (bahan kering & cukup, nosel sesuai, alas bersih, ventilasi aman, pantau lapisan pertama).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan 10 poin menangkap dua masalah sekaligus sebelum mulai: tinggi lapisan lupa diubah dari $0,4$ mm (untuk nosel $0,6$) padahal nosel terpasang masih $0,4$ mm, dan sisa gulungan tinggal $30$ g sementara kebutuhan $45$ g. Latihan: mengapa pemeriksaan sisa berat filamen selalu harus dikurangi berat spul plastik kosong (jawaban: berat spul kosong bisa $200$–$250$ gram sehingga menyesatkan estimasi sisa plastik nyata)?</p>
  <h4>Batas Cakupan</h4><p>Prosedur kontrol mutu operasional harian.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin pencegahan gagal cetak Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan keberuntungan tanpa mengecek pratinjau lapisan dan sisa bahan.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kelayakan FDM untuk Produk Komersial Skala Kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D membahas menilai kelayakan fdm untuk produk komersial skala kecil secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat dasar bila pemilik printer desktop ingin menjual komponen cetak 3D secara konsisten kepada pelanggan (Chua & Leong, 2017).</p>
  <h4>Poin bahasan</h4><ul><li>Konsistensi dimensi antar-unit dan pengulangan batch menggunakan profil slicer terkunci.</li><li>Dokumentasi suhu pakai maksimum, batas beban mekanis, dan peringatan pemakaian kepada pelanggan.</li><li>Pencatatan biaya realistis: bahan + listrik + waktu operator + penyusutan mesin + cadangan gagal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Harga pokok produksi sederhana: $HPP = C_{\text{bahan}} + C_{\text{listrik}} + C_{\text{mesin}} + C_{\text{pasca}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur waktu total dan biaya nyata dari $5$ unit pertama (termasuk waktu pascaproses). (2) Terapkan pemeriksaan ukuran kritis memakai jangka sorong pada tiap batch. (3) Cantumkan batas suhu aman (mis. jangan ditinggal di mobil panas untuk PLA) pada label produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu unit braket membutuhkan bahan Rp8.000, listrik Rp1.500, penyusutan mesin Rp4.500, dan tenaga pascaproses Rp6.000, sehingga $HPP =$ Rp20.000/unit (bukan hanya Rp8.000 harga plastiknya saja!). Latihan: mengapa biaya bahan saja tidak boleh dipakai sebagai dasar penentuan harga jual cetak 3D (jawaban: mengabaikan listrik, keausan mesin, waktu pascaproses, dan risiko gagal cetak)?</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan bisnis operasional skala mikro. Aspek legalitas sertifikasi produk massal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis titik impas Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menjual produk berbahan PLA untuk penggunaan luar ruang panas tanpa mencantumkan batas suhunya.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 13–16: Teknologi Manufaktur Aditif Lainnya</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E membahas jembatan menuju buku 13–16: teknologi manufaktur aditif lainnya secara terukur dan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi FDM/FFF terhadap teknologi resin (SLA/DLP), serbuk polimer (SLS), dan logam (SLM/DMLS) yang dibahas pada buku berikutnya (ISO/ASTM 52900, 2021; Gibson dkk., 2021).</p>
  <h4>Poin bahasan</h4><ul><li>Jika butuh kehalusan permukaan luar biasa dan detail mikro tanpa garis lapisan: lanjut ke Vat Photopolymerization (SLA/DLP) di Buku 13.</li><li>Jika butuh komponen nilon kompleks tanpa struktur support sama sekali: lanjut ke Powder Bed Fusion polimer (SLS).</li><li>Jika butuh suku cadang logam penuh berkekuatan tinggi: lanjut ke SLM/DMLS dan teknologi logam lanjutan di buku berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; navigasi kompetensi lintas kategori ISO/ASTM 52900:2021.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan FDM/FFF (Buku 12) bila kebutuhan mengutamakan biaya murah, variasi bahan aman rumah/bengkel, dan ukuran komponen sedang-besar. (2) Beralih ke buku teknologi AM berikutnya ketika batas resolusi atau kekuatan logam dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel membuat prototipe ergonomis gagang bor memakai FDM (Buku 12), lalu membuat master cetakan perhiasan super halus memakai resin SLA (Buku 13), dan akhirnya mencetak nosel titanium pesawat memakai logam SLM. Latihan: kategori ISO/ASTM 52900:2021 mana yang menaungi teknologi printer FDM/FFF (jawaban: Material Extrusion atau MEX)?</p>
  <h4>Batas Cakupan</h4><p>Penutup navigasi seri Manufaktur Aditif dan Pencetakan 3D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 12 dengan roadmap teknologi AM lanjut Buku 13–16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan printer filamen FDM $0,4$ mm mencetak detail perhiasan mikro $0,05$ mm yang seharusnya dikerjakan printer resin.</p>
  </details>
</details>
