<h1>Desain PCB: Layout, Ground Plane, dan EMI</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Aturan layout PCB (<em>PCB layout rules</em>) dan penempatan komponen; perhitungan lebar jalur tembaga (<em>trace width</em>) menurut IPC-2221; jarak isolasi konduktor (<em>clearance</em> &amp; <em>creepage</em>) IPC-2221 Tabel 6-1; desain <em>ground plane</em> dan jalur arus balik (<em>return current</em>); penempatan kapasitor <em>decoupling</em> &amp; <em>bypass</em>; serta pertimbangan EMI/EMC tingkat papan hingga pengujian <em>pre-compliance</em> (FCC Part 15 Subpart B). <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas <em>high-speed PCB</em> (&gt;100 MHz) lebih jauh (dibahas di Buku 27 Simulasi PCB, rumpun Simulasi Rangkaian dan Komputasi Elektromagnetik).</p>

<p><strong>Rujukan Utama:</strong> IPC-2221B/C, <em>Generic Standard on Printed Board Design</em> (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">kalkulator lebar jalur IPC-2221 DigiKey</a>; <a href="https://www.protoflow.ai/tools/trace-width-calculator">Protoflow Trace Width Calculator</a>; <a href="https://resources.altium.com/p/using-an-ipc-2221-calculator-for-high-voltage-design">Altium High-Voltage IPC-2221</a>; <a href="https://indipcb.com/blog/ipc-2221-clearance-spacing">IndiPCB Clearance &amp; Spacing</a>; <a href="https://pcbeditor.com/tools/pcb-trace-spacing-calculator">PCBEditor Trace Spacing Calculator</a>); FCC 47 CFR Part 15 Subpart B (<a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B">eCFR resmi FCC Part 15 Subpart B § 15.107 &amp; § 15.109</a>); panduan praktis <em>decoupling</em> dan DFM (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay Decoupling Capacitor Placement</a>; <a href="https://thespoollist.com/tools/pcb-tools">TheSpoolList PCB Tools</a>).</p>

<details>
<summary><h2>Bab 1: Peta Desain PCB, Alur Kerja, dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan alur perancangan papan sirkuit tercetak (PCB) dari skematik hingga berkas manufaktur, sekaligus menegaskan fokus pada papan sinyal rendah hingga menengah (di bawah 100 MHz).</p>


  <details>
  <summary><h3>A. Dari Skematik ke Berkas Gerber dan BOM Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Dari Skematik ke Berkas Gerber dan BOM Produksi</em> pada konteks Bab 1 (Peta Desain PCB, Alur Kerja, dan Batas Cakupan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tahapan baku perancangan PCB mulai dari penangkapan skematik, penetapan aturan desain, penempatan komponen, perutean, hingga ekspor Gerber dan Bill of Materials (BOM).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Penangkapan skematik (netlist, nilai komponen, anotasi referensi R/C/U).</li>
    <li>Tahap 2: Pemilihan footprint akurat serta penetapan design rules (lebar jalur, <em>clearance</em>, via).</li>
    <li>Tahap 3: Penentuan outline mekanik, lubang baut, penempatan konektor dan komponen kritis.</li>
    <li>Tahap 4: Perutean jalur daya, <em>ground plane</em>, dan sinyal, lalu Design Rule Check (DRC).</li>
    <li>Tahap 5: Ekspor berkas Gerber RS-274X, drill file Excellon, BOM, dan pick-and-place.</li>
    <li>Sumber: Standar industri IPC-2221 dan praktik alur kerja CAD PCB modern (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerber adalah format vektor standar yang menggambarkan setiap lapisan tembaga, <em>solder mask</em>, dan <em>silkscreen</em> ke pabrik PCB; DRC memeriksa pelanggaran jarak dan lebar jalur secara otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Dari Skematik ke Berkas Gerber dan BOM Produksi</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Peta Desain PCB, Alur Kerja, dan Batas Cakupan</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan kontrol motor 24 V memiliki 45 komponen; setelah netlist lolos Electrical Rule Check (ERC), designer membuat outline 80×60 mm, membagi zona daya dan logika, lalu mengekspor 7 berkas Gerber + 1 berkas bor sebelum memesan prototipe. Latihan: (1) Apa perbedaan ERC dan DRC? [Jawaban: ERC mengecek logika sambungan pada skematik; DRC mengecek geometri fisik pada layout PCB]. (2) Sebutkan 3 berkas wajib saat memesan fabrikasi PCB polos [Jawaban: Gerber tembaga/mask/<em>silkscreen</em>, file outline/edge cuts, dan file bor Excellon].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengoperasian tombol spesifik satu perangkat lunak CAD (konsep berlaku lintas alat seperti KiCad, Altium, atau Eagle).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kompas alur kerja seluruh buku dari Bab 2 hingga Bab 18. Menuju pemilihan susunan lapisan dan material papan pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung merutekan jalur sebelum mengunci footprint fisik dan batas mekanik casing.</p>

  </details>

  <details>
  <summary><h3>B. Batas Frekuensi dan Pembedaan Desain PCB &lt;100 MHz vs High-Speed</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Batas Frekuensi dan Pembedaan Desain PCB &lt;100 MHz vs High-Speed</em> pada konteks Bab 1 (Peta Desain PCB, Alur Kerja, dan Batas Cakupan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas cakupan buku pada papan analog/digital hingga 100 MHz dan mengapa aturan <em>high-speed</em> (&gt;100 MHz) tetap memerlukan simulasi khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria praktis jalur pendek vs jalur transmisi: perbandingan panjang jalur terhadap waktu naik (<em>rise time</em>) sinyal.</li>
    <li>Pada sinyal digital di bawah 100 MHz dengan <em>rise time</em> lambat (&gt;3–5 ns), fokus utama adalah arus balik, <em>ground plane</em>, dan EMI.</li>
    <li>Topik yang TIDAK dibahas mendalam: simulasi differential pair GHz, length matching DDR, dan full-wave 3D EM solver.</li>
    <li>Mengapa kenaikan frekuensi harmonisa dari tepi sinyal tajam tetap bisa memicu radiasi EMI di atas 100 MHz.</li>
    <li>Sumber: Batas cakupan Buku 35 dan rujukan lanjutan Buku 27 (Simulasi PCB) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukan hanya frekuensi clock fundamental yang menentukan EMI, melainkan waktu naik (<em>rise time</em>, tr) sinyal; perkiraan bandwidth lutut sekitar f_knee ≈ 0,5 / tr.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Batas Frekuensi dan Pembedaan Desain PCB &lt;100 MHz vs High-Speed</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Peta Desain PCB, Alur Kerja, dan Batas Cakupan</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal clock mikrokontroler hanya 16 MHz, namun bila tepi naiknya tr = 2 ns, harmonisa signifikan dapat mencapai ~0,5 / 2 ns = 250 MHz sehingga berisiko melanggar batas radiasi FCC 30–960 MHz. Latihan: (1) Hitung f_knee untuk sinyal dengan tr = 5 ns [Jawaban: 0,5 / 5 ns = 100 MHz]. (2) Mengapa sinyal 10 MHz tetap butuh <em>ground plane</em> rapi? [Jawaban: karena tepi sinyal tajam mengandung harmonisa berfrekuensi jauh lebih tinggi].</p>

  <h4>Batas Cakupan</h4>
  <p><em>High-speed</em> PCB (&gt;100 MHz) tidak dibahas lebih jauh di sini dan dirujuk ke Buku 27 (Simulasi PCB).</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas antara Buku 35 ini dengan buku simulasi elektromagnetik lanjut. Menyiapkan pemilihan stackup dasar pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal clock 1 MHz aman dari masalah EMI hanya karena angka frekuensinya tampak rendah.</p>

  </details>

  <details>
  <summary><h3>C. Membaca Spesifikasi Dasar Pabrik PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Membaca Spesifikasi Dasar Pabrik PCB</em> pada konteks Bab 1 (Peta Desain PCB, Alur Kerja, dan Batas Cakupan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kemampuan minimum pabrik PCB (trace/space, ukuran via, bobot tembaga) menjadi parameter aturan desain yang realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter umum prototipe ekonomis: lebar/jarak jalur minimum 5–6 mil (0,127–0,15 mm) untuk papan 2 lapis 1 oz.</li>
    <li>Ukuran lubang bor minimum via mekanik standar (0,2–0,3 mm) dan lebar cincin tembaga (<em>annular ring</em>).</li>
    <li>Toleransi registrasi <em>solder mask</em>, ketebalan papan standar 1,6 mm, dan jenis finishing permukaan (HASL, ENIG).</li>
    <li>Cara memilih batas desain yang aman (mis. 0,2 mm bila fab mendukung 0,15 mm) untuk menaikkan yield.</li>
    <li>Sumber: Dokumentasi kapabilitas standar manufaktur rigid PCB (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trace/space adalah lebar minimum jalur tembaga dan celah minimum di antara dua jalur yang mampu dietsa pabrik tanpa putus atau hubung singkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Membaca Spesifikasi Dasar Pabrik PCB</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Peta Desain PCB, Alur Kerja, dan Batas Cakupan</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pabrik menetapkan batas minimum 0,15 mm/0,15 mm (6 mil/6 mil) untuk 1 oz, menggunakan jalur sinyal 0,25 mm dan celah 0,20 mm memberi margin aman terhadap variasi etsa tanpa menambah biaya. Latihan: (1) Konversi 10 mil ke milimeter [Jawaban: 0,254 mm]. (2) Mengapa papan 2 oz biasanya menuntut celah jalur lebih lebar dari 1 oz? [Jawaban: tembaga lebih tebal lebih sulit dietsa lurus tanpa undercut].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas rigid FR-4 standar; flex PCB dan rigid-flex berada di luar fokus utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan teori Bab 1 dengan realitas manufaktur. Berlanjut ke keputusan arsitektur stackup pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang jalur 0,08 mm untuk proyek biasa padahal menimbulkan biaya tambahan fabrikasi kelas presisi.</p>

  </details>

  <details>
  <summary><h3>D. Keseimbangan Kinerja Listrik, Termal, Mekanik, dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Keseimbangan Kinerja Listrik, Termal, Mekanik, dan Biaya</em> pada konteks Bab 1 (Peta Desain PCB, Alur Kerja, dan Batas Cakupan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan empat kendala utama agar desain PCB bekerja andal, mudah dirakit, dingin, dan tetap ekonomis diproduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off biaya 2 lapis vs 4 lapis: papan 4 lapis lebih mahal namun sering memangkas ukuran board dan lolos uji EMI lebih cepat.</li>
    <li>Pertimbangan suhu: disipasi komponen daya dan kapasitas arus tembaga (IPC-2221).</li>
    <li>Kendala mekanik: posisi port eksternal, tombol, layar, dan jarak aman komponen ke tepi papan.</li>
    <li>Kemudahan perakitan dan perbaikan (test point, <em>silkscreen</em> polaritas, jarak pin).</li>
    <li>Sumber: Prinsip DFM/DFT (Design for Manufacturing and Testing) IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DFM memastikan papan mudah diproduksi dengan sedikit cacat; DFT memastikan titik uji (test point) mudah dijangkau probe saat inspeksi dan debugging.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Keseimbangan Kinerja Listrik, Termal, Mekanik, dan Biaya</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Peta Desain PCB, Alur Kerja, dan Batas Cakupan</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proyek produk konsumen dengan mikrokontroler dan radio, beralih dari 2 lapis sempit ke 4 lapis dengan <em>ground plane</em> utuh memang menaikkan biaya papan polos sedikit, tetapi menghemat berminggu-minggu revisi akibat gagal uji emisi EMI. Latihan: (1) Sebutkan 2 manfaat menambah test point pada jalur daya utama [Jawaban: memudahkan pengukuran tegangan saat produksi dan mempercepat pelacakan gangguan]. (2) Mengapa komponen berat tidak boleh diletakkan terlalu dekat tepi papan tipis? [Jawaban: rentan retak solder saat papan melentur].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk produk hobi serius hingga produk komersial skala kecil-menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi kerangka keputusan sebelum masuk ke aturan detail Bab 3–18. Menutup peta awal menuju bahasan lapisan papan di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memikirkan harga PCB polos termurah tanpa menghitung biaya gagal uji EMI atau sulitnya debugging.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Kesalahan Klasik Pemula pada Desain PCB Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Daftar Kesalahan Klasik Pemula pada Desain PCB Pertama</em> pada konteks Bab 1 (Peta Desain PCB, Alur Kerja, dan Batas Cakupan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi lima kesalahan layout paling sering muncul agar pembaca langsung mewaspadainya sejak bab pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur daya dan ground dibuat sama tipisnya dengan jalur sinyal (0,25 mm) untuk arus &gt;1 A.</li>
    <li><em>Ground plane</em> terpotong-potong menjadi pulau-pulau sempit tanpa penghubung via.</li>
    <li>Kapasitor <em>decoupling</em> diletakkan jauh di sudut papan, bukan tepat di dekat pin VCC IC.</li>
    <li>Tidak memberi ruang jarak aman tegangan tinggi sesuai IPC-2221 (terutama pada input AC 230 V).</li>
    <li>Label <em>silkscreen</em> menimpa pad solder atau terpotong tepi komponen setelah disolder.</li>
    <li>Sumber: Ringkasan prinsip dasar IPC-2221 dan kontrol EMI (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kegagalan prototipe PCB pertama berasal dari tata letak daya, arus balik ground, atau kesalahan footprint mekanik—bukan kesalahan teori skematik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Daftar Kesalahan Klasik Pemula pada Desain PCB Pertama</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Peta Desain PCB, Alur Kerja, dan Batas Cakupan</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan Arduino kustom sering mengalami reset acak ketika relay menyala karena jalur ground relay menyatu tipis dengan ground mikrokontroler. Solusi langsungnya adalah memperlebar jalur arus besar dan memakai bidang ground terpadu. Latihan: (1) Mengapa <em>silkscreen</em> di atas pad tembaga terbuka berbahaya? [Jawaban: cat silkscreen menghambat pembasahan timah saat penyolderan]. (2) Sebutkan gejala khas <em>decoupling</em> yang terlalu jauh [Jawaban: noise catu daya meningkat atau IC reset mendadak saat beban beralih].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku sebagai pengantar umum sebelum uraian mendalam tiap topik.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai jangkar pencegahan sebelum mempelajari rincian teknis di bab-bab berikutnya. Memasuki pembahasan teknis struktur lapisan papan di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan fitur autorouter tanpa menyusun aturan lebar jalur dan penempatan zona terlebih dahulu.</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Susunan Lapisan (Stackup) dan Material FR-4</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemilihan konfigurasi papan 2 lapis vs 4 lapis, karakteristik substrat FR-4, serta ketebalan tembaga standar untuk kinerja sinyal dan EMI yang stabil.</p>


  <details>
  <summary><h3>A. Karakteristik Material FR-4, Konstanta Dielektrik, dan Tg</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Karakteristik Material FR-4, Konstanta Dielektrik, dan Tg</em> pada konteks Bab 2 (Susunan Lapisan (Stackup) dan Material FR-4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sifat dasar laminat FR-4 (ketebalan, permitivitas εr, dan suhu transisi kaca Tg) agar pilihan material sesuai lingkungan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FR-4 adalah komposit serat kaca tenun dengan resin epoksi tahan api.</li>
    <li>Konstanta dielektrik (Dk/εr) tipikal berkisar 4,2–4,7 pada frekuensi rendah hingga menengah.</li>
    <li>Suhu transisi kaca (Tg): FR-4 standar (~130–140 °C) vs high-Tg (~170 °C) untuk suhu kerja atau solder tinggi.</li>
    <li>Ketebalan papan jadi paling umum: 1,6 mm (opsi lain 0,8 mm, 1,0 mm, 2,0 mm).</li>
    <li>Sumber: Klasifikasi material rigid laminate IPC-4101 dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tg (Glass Transition Temperature) adalah suhu saat resin epoksi mulai melunak dari keadaan kaku menuju kenyal, memicu ekspansi sumbu-Z yang dapat merusak barrel via.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Karakteristik Material FR-4, Konstanta Dielektrik, dan Tg</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Susunan Lapisan (Stackup) dan Material FR-4</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan kontrol lampu LED ruangan biasa cukup memakai FR-4 standar 1,6 mm Tg 135 °C. Papan penggerak motor di dekat mesin bersuhu tinggi lebih aman memakai high-Tg 170 °C. Latihan: (1) Apa arti angka 1,6 mm pada spesifikasi papan? [Jawaban: ketebalan total jadi papan PCB]. (2) Mengapa FR-4 memiliki ketahanan api? [Jawaban: FR berarti Flame Retardant].</p>

  <h4>Batas Cakupan</h4>
  <p>Substrat keramik, Rogers frekuensi gelombang mikro, dan IMS aluminium tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi perhitungan termal dan jarak isolasi pada Bab 4–5. Dilanjutkan ke perbandingan arsitektur 2 lapis vs 4 lapis.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih papan terlalu tipis (0,8 mm) untuk kartu besar dengan banyak konektor tekan sehingga papan mudah melengkung.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur PCB 2 Lapis: Keunggulan, Keterbatasan, dan Strategi Ground</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Arsitektur PCB 2 Lapis: Keunggulan, Keterbatasan, dan Strategi Ground</em> pada konteks Bab 2 (Susunan Lapisan (Stackup) dan Material FR-4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang papan 2 lapis agar tetap memiliki referensi ground sebaik mungkin ketika anggaran membatasi jumlah lapisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi utama 2 lapis: lapisan atas (Top) untuk komponen & sinyal, lapisan bawah (Bottom) dipertahankan seutuh mungkin sebagai <em>ground plane</em>.</li>
    <li>Batasi jumper pendek di lapisan bawah agar tidak membelah jalur arus balik menjadi celah panjang.</li>
    <li>Gunakan copper <em>pour</em> di area kosong lapisan atas yang dihubungkan ke <em>ground plane</em> bawah melalui <em>stitching via</em>.</li>
    <li>Keterbatasan utama: ruang sempit pada IC padat mudah memaksa terlalu banyak pemotongan ground.</li>
    <li>Sumber: Pedoman desain PCB 2 lapis untuk minimasi loop EMI (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Stitching via</em> adalah lubang tembaga kecil yang menyambungkan bidang ground di lapisan atas dan bawah untuk menyamakan potensial dan memperkecil loop arus balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Arsitektur PCB 2 Lapis: Keunggulan, Keterbatasan, dan Strategi Ground</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Susunan Lapisan (Stackup) dan Material FR-4</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika satu jalur sinyal terpaksa turun ke lapisan bawah sepanjang 15 mm untuk melompati jalur lain, usahakan melewati area yang tidak berada di bawah sinyal clock utama dan segera kembali ke atas. Latihan: (1) Pada PCB 2 lapis, lapisan mana sebaiknya diprioritaskan menjadi <em>ground plane</em>? [Jawaban: satu lapisan penuh, umumnya lapisan bawah]. (2) Mengapa celah panjang pada ground plane merugikan? [Jawaban: memaksa arus balik memutar sehingga memperbesar luas loop dan radiasi EMI].</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk rangkaian sederhana, sensor analog kecepatan rendah, dan prototipe biaya hemat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi solusi praktis sebelum memilih naik ke 4 lapis pada subbab berikutnya. Dibandingkan langsung dengan keunggulan stackup 4 lapis.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua sisi papan 2 lapis sama rata untuk jalur sinyal acak tanpa bidang ground yang menyambung.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur PCB 4 Lapis: Konfigurasi SIG–GND–PWR–SIG</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Arsitektur PCB 4 Lapis: Konfigurasi SIG–GND–PWR–SIG</em> pada konteks Bab 2 (Susunan Lapisan (Stackup) dan Material FR-4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan papan 4 lapis dengan lapisan ground utuh jauh lebih unggul untuk meredam EMI dan memudahkan perutean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan klasik: L1 (Signal/Component), L2 (<em>Ground Plane</em> utuh), L3 (Power Plane/Routing), L4 (Signal).</li>
    <li>Jarak dielektrik tipis antara L1 dan L2 (umumnya ~0,1–0,2 mm) mengunci medan elektromagnetik erat ke ground.</li>
    <li>Keuntungan EMI: pengurangan radiasi umum secara drastis dibanding papan 2 lapis dengan layout serupa.</li>
    <li>Keuntungan kapasitansi antar-bidang (interplane capacitance) kecil antara L2 GND dan L3 PWR.</li>
    <li>Sumber: Praktik stackup EMC industri untuk papan 4 lapis (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi bidang (interplane capacitance) terbentuk alami di antara dua bidang tembaga sejajar (GND dan VCC) yang dipisahkan prepreg tipis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Arsitektur PCB 4 Lapis: Konfigurasi SIG–GND–PWR–SIG</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Susunan Lapisan (Stackup) dan Material FR-4</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada stackup 4 lapis dengan prepreg 0,2 mm antara L1 dan L2, setiap sinyal di L1 langsung menemukan arus baliknya tepat di bawah jalur pada L2, menghasilkan luas loop yang sangat kecil. Latihan: (1) Lapisan mana yang paling penting dipertahankan utuh tanpa potongan pada stackup SIG–GND–PWR–SIG? [Jawaban: lapisan L2 <em>Ground Plane</em>]. (2) Mengapa L1 dan L2 sengaja dipisahkan prepreg tipis? [Jawaban: mempererat kopling elektromagnetik dan menekan radiasi/crosstalk].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada 4 lapis klasik; stackup 6–12 lapis untuk CPU/FPGA dibahas hanya sepintas sebagai gambaran.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas opsi stackup dari 2 lapis untuk papan mikrokontroler dan catu daya switching. Menuju pembahasan bobot tembaga pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan L1 dan L4 sebagai dua bidang sinyal sementara L2 dan L3 dipakai merutekan jalur acak tanpa bidang referensi utuh.</p>

  </details>

  <details>
  <summary><h3>D. Bobot dan Ketebalan Tembaga: 0,5 oz, 1 oz, dan 2 oz</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Bobot dan Ketebalan Tembaga: 0,5 oz, 1 oz, dan 2 oz</em> pada konteks Bab 2 (Susunan Lapisan (Stackup) dan Material FR-4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi satuan oz/ft² menjadi ketebalan mikrometer/mil serta memahami dampaknya terhadap kapasitas arus dan lebar jalur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1 oz/ft² tembaga setara kira-kira 35 µm (1,38 mil) tebal.</li>
    <li>0,5 oz ≈ 17,5 µm (0,69 mil); 2 oz ≈ 70 µm (2,76 mil).</li>
    <li>Menambah ketebalan dari 1 oz ke 2 oz menggandakan luas penampang sehingga lebar jalur untuk arus dan ΔT yang sama dapat dibagi dua.</li>
    <li>Catatan produksi: tembaga lapisan luar umumnya mulai dari foil 0,5 oz lalu dilapisi plating hingga total ~1 oz.</li>
    <li>Sumber: DigiKey / ProtoFlow / IPC-2221 konversi ketebalan tembaga (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan oz (ons per kaki persegi) menyatakan massa tembaga yang diratakan seragam di atas area 1 ft²; nilai 1 oz menghasilkan tebal nominal ≈ 35 µm (1,378 mil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Bobot dan Ketebalan Tembaga: 0,5 oz, 1 oz, dan 2 oz</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Susunan Lapisan (Stackup) dan Material FR-4</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur catu daya 5 A di lapisan luar pada ΔT 10 °C membutuhkan sekitar 2,77 mm jika memakai 1 oz. Bila beralih ke 2 oz, lebar minimumnya turun menjadi sekitar 1,39 mm. Latihan: (1) Berapa ketebalan tembaga 2 oz dalam mil dan mikrometer? [Jawaban: ≈ 2,76 mil atau 70 µm]. (2) Mengapa papan 2 oz lebih mahal? [Jawaban: butuh bahan tembaga lebih banyak dan waktu etsa lebih lama].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk arus ekstrem (&gt;20–30 A), biasanya dikombinasikan copper <em>pour</em> lebar, papan 2–3 oz, atau penguatan busbar/timah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan wajib untuk rumus IPC-2221 pada Bab 4. Berlanjut ke pemeriksaan prepreg vs core pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angka 1 oz selalu menjamin tebal akhir tepat 35 µm setelah proses etsa dan variasi toleransi pabrik.</p>

  </details>

  <details>
  <summary><h3>E. Perbedaan Core dan Prepreg serta Simetri Stackup</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perbedaan Core dan Prepreg serta Simetri Stackup</em> pada konteks Bab 2 (Susunan Lapisan (Stackup) dan Material FR-4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fungsi core kaku dan lapisan perekat prepreg agar papan tidak melengkung (warping) saat proses solder reflow atau pemanasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Core adalah laminat FR-4 yang sudah mengeras lengkap dengan lapisan tembaga di kedua sisinya.</li>
    <li>Prepreg (pre-impregnated) adalah serat kaca berresin setengah jadi yang meleleh dan merekatkan lapisan saat pengepresan panas.</li>
    <li>Prinsip simetri: ketebalan tembaga dan dielektrik atas-bawah harus seimbang (L1≈L4, L2≈L3) guna mencegah papan melengkung.</li>
    <li>Penggunaan copper thieving (pola titik tembaga kosong) pada sisi yang terlalu jarang tembaganya.</li>
    <li>Sumber: Pedoman konstruksi papan multilayer IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stackup seimbang memastikan koefisien muai termal atas dan bawah papan setara saat melewati suhu solder &gt;200 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perbedaan Core dan Prepreg serta Simetri Stackup</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Susunan Lapisan (Stackup) dan Material FR-4</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan 4 lapis 1,6 mm umumnya memakai satu core tengah tebal ~1,0–1,2 mm (antara L2 dan L3) serta dua lapisan prepreg tipis (~0,2 mm) di sisi atas dan bawahnya. Latihan: (1) Apa risiko menaruh tembaga penuh hanya di L1 sementara L4 hampir kosong? [Jawaban: papan melengkung/bowing saat dipanaskan]. (2) Mana yang lebih tipis pada stackup 4 lapis standar, prepreg luar atau core tengah? [Jawaban: prepreg luar lebih tipis].</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail impedansi terkendali memerlukan kalkulator stackup dari pabrik PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman struktur fisik papan 4 lapis. Menutup Bab 2 dan masuk ke aturan layout serta penempatan komponen pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keseimbangan persentase tembaga antar lapisan luar papan besar.</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Aturan Layout PCB dan Penempatan Komponen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan metode penempatan komponen secara logis (floorplanning), pembagian zona fungsional, serta orientasi komponen agar jalur pendek, rapi, dan minim interferensi.</p>


  <details>
  <summary><h3>A. Floorplanning dan Partisi Zona Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Floorplanning dan Partisi Zona Fungsional</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi papan ke dalam zona terpisah untuk catu daya, logika digital, analog sensitif, dan konektor I/O eksternal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan blok berdasarkan fungsi: catu daya/switching, mikrokontroler digital, front-end analog, dan antarmuka luar.</li>
    <li>Jauhkan node switching arus tinggi (induktor buck, MOSFET, dioda) dari penguat analog atau sensor mikrovolt.</li>
    <li>Letakkan konektor eksternal di tepi papan sesuai posisi lubang casing.</li>
    <li>Posisikan komponen pembangkit panas di area berventilasi atau dekat tepi pendinginan.</li>
    <li>Sumber: Praktik lantai desain PCB (floorplanning) dan kontrol EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Floorplanning adalah pemetaan awal posisi blok rangkaian pada outline papan sebelum perutean untuk memperpendek jalur kritis dan memisahkan sumber bising dari sirkuit sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Floorplanning dan Partisi Zona Fungsional</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan pemantau suhu industri, regulator buck 24 V→5 V diletakkan di kiri atas dekat jack daya; mikrokontroler berada di tengah; penguat RTD sensitif ditempatkan di kanan jauh dari induktor switching. Latihan: (1) Mengapa konektor eksternal diletakkan di tepi papan? [Jawaban: memudahkan akses kabel dan menjaga panjang jalur I/O berpotensi noise tetap pendek]. (2) Komponen mana yang sebaiknya diberi jarak paling jauh dari sensor analog? [Jawaban: induktor switching, relay, atau driver motor].</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi dasar sebelum aturan rute daya dan <em>ground plane</em> pada Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah terpenting sebelum satu jalur pun mulai dirutekan. Dilanjutkan ke tata urutan prioritas penempatan komponen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan komponen berdasarkan kerapian visual kotak-kotak semata tanpa mempertimbangkan aliran arus dan medan magnet.</p>

  </details>

  <details>
  <summary><h3>B. Urutan Prioritas Penempatan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Urutan Prioritas Penempatan Komponen</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan komponen mana yang wajib dikunci lebih dulu agar layout selesai lebih cepat dan bebas tumpang tindih mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan 1: Konektor mekanik, lubang baut, layar, LED indikator, dan sakelar.</li>
    <li>Urutan 2: IC utama (MCU/prosesor/op-amp) di pusat aliran sinyal.</li>
    <li>Urutan 3: Komponen kritis frekuensi/arus (kapasitor <em>decoupling</em>, kristal osilator, induktor/dioda buck).</li>
    <li>Urutan 4: Komponen pasif pendukung (resistor pull-up, filter RC, divider).</li>
    <li>Sumber: Alur kerja standar perancang PCB profesional (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Locking komponen mekanik memastikan bagian yang berinteraksi dengan pengguna atau casing tidak bergeser saat perutean padat berlangsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Urutan Prioritas Penempatan Komponen</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kunci terlebih dahulu port USB-C dan empat lubang baut M3. Setelah itu taruh MCU dengan orientasi pin menghadap arah konektor, lalu langsung tempelkan kapasitor 100 nF tepat di samping setiap pin VDD. Latihan: (1) Mengapa kristal osilator masuk prioritas tinggi sebelum resistor pull-up? [Jawaban: jalurnya harus sangat pendek dan bebas gangguan untuk mencegah kegagalan osilasi/EMI]. (2) Kapan waktu terbaik menempatkan kapasitor <em>decoupling</em>? [Jawaban: langsung setelah IC utamanya diletakkan, sebelum merutekan sinyal].</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk papan manual maupun kolaborasi mekanik-elektrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan floorplanning subbab A menjadi urutan kerja praktis. Menuju pengelolaan ruang fisik antar komponen di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Merutekan puluhan jalur sinyal terlebih dahulu baru mencari sisa tempat untuk kapasitor <em>decoupling</em>.</p>

  </details>

  <details>
  <summary><h3>C. Jarak Bersih Komponen, Silkscreen, dan Zona Keep-Out</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Jarak Bersih Komponen, Silkscreen, dan Zona Keep-Out</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga jarak aman antar komponen, tepi papan, serta kepala sekrup agar papan mudah disolder dan bebas korsleting mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona keep-out sekitar lubang baut (umumnya radius ≥ kepala baut + washer + margin 0,5–1 mm).</li>
    <li>Jarak tepi papan (board edge <em>clearance</em>) ≥ 0,5–1 mm untuk jalur tembaga dan ≥ 2–3 mm bila papan melalui rail conveyor perakitan.</li>
    <li>Penempatan <em>silkscreen</em> polaritas dioda, elektrolit, dan tanda pin 1 IC agar tetap terbaca setelah komponen terpasang.</li>
    <li>Menyediakan celah bagi ujung besi solder atau pinset di sekitar komponen tinggi seperti kapasitor elektrolit.</li>
    <li>Sumber: IPC-2221 dan praktik perakitan IPC-A-610 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Courtyard adalah garis batas mekanik terbesar di sekeliling komponen (termasuk badan dan ruang gerak alat) agar dua komponen tidak saling bertabrakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Jarak Bersih Komponen, Silkscreen, dan Zona Keep-Out</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baut M3 memiliki diameter kepala ~5,5 mm; membuat lingkaran keep-out tembaga dan komponen berdiameter minimal 6,5 mm mencegah baut menggores <em>solder mask</em> dan memicu hubung singkat ke jalur bawahnya. Latihan: (1) Apa akibat meletakkan jalur tembaga tipis hanya 0,1 mm dari tepi potongan V-score? [Jawaban: tembaga rentan terkelupas atau putus saat panel dipatahkan]. (2) Mengapa tanda pin 1 sebaiknya berada di luar bodi IC? [Jawaban: agar tetap terlihat jelas saat inspeksi setelah IC tersolder].</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran tepi khusus panelisasi pabrik dapat lebih besar (mis. 5 mm breakaway tab).</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi proses perakitan solder tangan maupun mesin reflow dari cacat fisik. Berlanjut ke manajemen komponen penghasil panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda polaritas kapasitor karena merasa ruang papan sempit, sehingga teknisi mudah memasang terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi Komponen, Aliran Sinyal Lurus, dan Kemudahan Debugging</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Orientasi Komponen, Aliran Sinyal Lurus, dan Kemudahan Debugging</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelaraskan orientasi komponen pasif dan IC agar jalur tidak saling menyilang serta mudah diperiksa di meja kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan satu orientasi seragam untuk resistor/kapasitor SMD sejajar (mempercepat inspeksi dan solder).</li>
    <li>Putar IC agar mayoritas jalur dari sumber ke tujuan mengalir lurus tanpa menyeberang.</li>
    <li>Tempatkan test point sinyal penting (VCC, GND, TX/RX, SW, CLK) di sisi mudah dijangkau probe.</li>
    <li>Pisahkan jalur yang dapat mengganggu saat pengamatan osiloskop dengan jarak aman.</li>
    <li>Sumber: Praktik DFM/DFT perakitan dan pengujian papan (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ratsnest (garis udara sementara di CAD) membantu mengevaluasi kualitas penempatan: semakin sedikit garis menyilang, semakin bersih perutean nantinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Orientasi Komponen, Aliran Sinyal Lurus, dan Kemudahan Debugging</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat memutar MCU 45° atau 90° di CAD, jumlah persilangan ratsnest ke konektor LCD bisa turun separuh, menghilangkan belasan via yang tidak perlu. Latihan: (1) Indikator visual cepat bahwa penempatan komponen sudah cukup rapi di layar CAD? [Jawaban: garis ratsnest tampak pendek dan sedikit bersilangan]. (2) Sebutkan 3 test point minimal untuk board mikrokontroler [Jawaban: GND clip point, rel daya 3,3 V/5 V, dan pin komunikasi debug/UART].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan orientasi seragam bila memaksa jalur kritis (mis. loop <em>decoupling</em>/kristal) menjadi jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi jumlah via dan panjang jalur sejak awal. Dilanjutkan ke aturan teknis jalur arus tinggi di subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh komponen berbaris estetis layaknya grid militer namun mengorbankan panjang jalur kritis.</p>

  </details>

  <details>
  <summary><h3>E. Penempatan Kristal Osilator dan Komponen Sensitif Waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Penempatan Kristal Osilator dan Komponen Sensitif Waktu</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan kristal, kapasitor beban, dan rangkaian reset sangat dekat ke pin IC guna menjaga stabilitas frekuensi dan menekan radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak ideal kristal ke pin OSC_IN/OSC_OUT IC sependek mungkin (praktis &lt;5–10 mm).</li>
    <li>Kapasitor beban (C1, C2) diletakkan langsung antara pin kristal dan <em>ground plane</em> lokal yang tenang.</li>
    <li>Hindari menjalankan jalur sinyal switching, I2C, atau daya bising melintas tepat di bawah kristal.</li>
    <li>Pertahankan <em>ground plane</em> utuh di lapisan tepat bawah rangkaian kristal.</li>
    <li>Sumber: Catatan aplikasi EMC mikrokontroler dan desain osilator kristal (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kristal merupakan simpul berimpedansi tinggi yang sangat peka terhadap kapasitansi parasitik dan mudah bertindak sebagai antena kecil bila terlalu panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Penempatan Kristal Osilator dan Komponen Sensitif Waktu</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh kristal 8 MHz berjarak 3 cm dari MCU menambah kapasitansi liar beberapa pikofarad dan membentuk antena loop 3 cm; memindahkannya menjadi 4 mm langsung dari pin menghilangkan derau harmonisa clock yang terdeteksi di dekat board. Latihan: (1) Mengapa tidak boleh merutekan jalur PWM tepat di bawah bodi kristal? [Jawaban: kopling kapasitif/induktif menyuntikkan jitter dan noise ke clock sistem]. (2) Ke mana kapasitor beban kristal terhubung? [Jawaban: langsung ke <em>ground plane</em> tenang di dekat pin ground IC].</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai kapasitor beban dihitung terpisah berdasarkan spesifikasi CL kristal dan kapasitansi pin IC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju bahasan EMI di Bab 11–14. Mengarah ke tata letak jalur penghubung berarus dan tegangan di subbab F.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelilingi kristal dengan jalur putus-putus atau menaruhnya di sisi jauh papan karena ruang di dekat MCU sudah penuh.</p>

  </details>

  <details>
  <summary><h3>F. Pembagian Jalur Daya, Sinyal Analog, dan Sinyal Digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Pembagian Jalur Daya, Sinyal Analog, dan Sinyal Digital</em> pada konteks Bab 3 (Aturan Layout PCB dan Penempatan Komponen).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur jalur lintas zona agar sinyal digital bertepi tajam tidak menyuntikkan noise ke pengukuran analog.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan jalur daya tebal lebih awal sebelum sinyal logika memadati ruang.</li>
    <li>Berikan ruang kosong tambahan (prinsip 3W) antara jalur clock/switching dengan jalur analog berimpedansi tinggi.</li>
    <li>Hindari perutean paralel panjang antara kabel input sensor dan output relay/motor.</li>
    <li>Gunakan sudut belok 45° atau melengkung halus daripada sudut 90° tajam yang tidak perlu.</li>
    <li>Sumber: Pedoman perutean EMC dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 3W menyarankan jarak pusat-ke-pusat antar dua jalur paralel sensitif minimal tiga kali lebar jalur (celah kosong ≥ 2W) untuk menekan crosstalk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Pembagian Jalur Daya, Sinyal Analog, dan Sinyal Digital</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Aturan Layout PCB dan Penempatan Komponen</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila lebar jalur sinyal 0,25 mm, menjaga jarak tepi-ke-tepi minimal 0,5 mm (pusat-ke-pusat 0,75 mm) dari jalur SPI/PWM ke jalur input ADC secara nyata menurunkan derau kopling silang. Latihan: (1) Pada aturan 3W dengan jalur selebar 0,3 mm, berapa jarak minimum pusat-ke-pusat? [Jawaban: 0,9 mm]. (2) Mengapa sudut 45° lebih disukai dari 90° dalam tata letak umum? [Jawaban: lebih rapi secara manufaktur/etsa dan menghindari sudut tajam penumpuk asam etsa].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk frekuensi &lt;100 MHz, sudut 90° tidak menyebabkan masalah refleksi besar, tetapi 45° tetap jadi kebiasaan rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan disiplin lantai Bab 3 sebelum menghitung ukuran jalur pada Bab 4. Berlanjut ke perhitungan kuantitatif lebar jalur IPC-2221 pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Merutekan seluruh jalur analog sejajar rapat sepanjang 5 cm persis di sebelah bus SPI berkecepatan beberapa MHz.</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas rumus empiris IPC-2221 untuk menentukan lebar jalur tembaga minimum berdasarkan arus, kenaikan suhu yang diizinkan (ΔT), dan ketebalan tembaga lapisan dalam maupun luar.</p>


  <details>
  <summary><h3>A. Persamaan Dasar IPC-2221: Hubungan Arus, ΔT, dan Luas Penampang</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Persamaan Dasar IPC-2221: Hubungan Arus, ΔT, dan Luas Penampang</em> pada konteks Bab 4 (Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dan menggunakan rumus resmi IPC-2221 untuk menghitung luas penampang dan lebar jalur tembaga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: I = k × ΔT^0,44 × A^0,725 (I dalam Ampere, ΔT dalam °C, A dalam mil²).</li>
    <li>Konstanta kurva IPC-2221: k = 0,048 untuk lapisan luar (external), k = 0,024 untuk lapisan dalam (internal).</li>
    <li>Langkah balik mencari penampang: A = [ I / (k × ΔT^0,44) ]^(1/0,725).</li>
    <li>Lebar jalur (mil): W = A / ketebalan tembaga (mil), dengan 1 oz ≈ 1,378 mil.</li>
    <li>Sumber: DigiKey PCB <em>Trace Width</em> Calculator & rumus IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔT adalah kenaikan suhu jalur di atas suhu lingkungan sekitar (bukan suhu akhir absolut). Suhu akhir jalur = T_amb + ΔT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Persamaan Dasar IPC-2221: Hubungan Arus, ΔT, dan Luas Penampang</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 1 A pada lapisan luar (k = 0,048), ΔT = 10 °C, dan tembaga 1 oz (1,38 mil): A = (1 / (0,048 × 10^0,44))^(1/0,725) ≈ 16,3 mil², sehingga lebar W ≈ 16,3 / 1,38 ≈ 11,8 mil (0,30 mm). Latihan: (1) Hitung suhu akhir jalur jika T_amb = 45 °C dan ΔT = 20 °C [Jawaban: 65 °C]. (2) Berapa konstanta k untuk lapisan dalam? [Jawaban: 0,024].</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus IPC-2221 berlaku praktis untuk rentang ~0,5–3 oz, arus hingga ~35 A, dan ΔT 10–100 °C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kuantitatif utama desain jalur daya pada papan PCB. Dilanjutkan ke perbandingan lapisan dalam vs luar di subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta lapisan luar (k = 0,048) untuk menghitung lebar jalur daya yang dikubur di lapisan dalam.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Jalur Lapisan Dalam Harus ~2,6× Lebih Lebar</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengapa Jalur Lapisan Dalam Harus ~2,6× Lebih Lebar</em> pada konteks Bab 4 (Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan fisika di balik perbedaan drastis kapasitas arus konduktor luar vs konduktor terkubur FR-4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur luar dapat membuang panas lewat konveksi udara sekitar dan radiasi langsung.</li>
    <li>Jalur dalam terbungkus laminat FR-4 yang bersifat isolator termal buruk (~0,3 W/m·K).</li>
    <li>Rasio konstanta k (0,048 / 0,024 = 2) dipangkatkan 1/0,725 menghasilkan sekitar 2,6× luas penampang.</li>
    <li>Contoh angka 1 A, 1 oz, ΔT 10 °C: luar ≈ 0,30 mm (11,8 mil), dalam ≈ 0,78 mm (30,8 mil).</li>
    <li>Sumber: Analisis IPC-2221 (ProtoFlow / The Spool List) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor 2,6× muncul langsung dari sifat aljabar eksponen 0,725 pada persamaan empiris IPC-2221: 2^(1/0,725) ≈ 2,60.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengapa Jalur Lapisan Dalam Harus ~2,6× Lebih Lebar</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur daya 2 A di lapisan dalam pada 1 oz dan ΔT 10 °C membutuhkan lebar sekitar 2,03 mm (80 mil), jauh lebih lebar daripada jalur luar yang hanya membutuhkan sekitar 0,78 mm (31 mil). Latihan: (1) Hitung kira-kira lebar jalur dalam bila jalur luar untuk beban yang sama adalah 1,0 mm [Jawaban: ≈ 2,6 mm]. (2) Mengapa tembaga lapisan dalam membuang panas lebih lambat? [Jawaban: terbungkus isolator resin FR-4 tanpa kontak udara bebas].</p>

  <h4>Batas Cakupan</h4>
  <p>Standar lebih baru IPC-2152 memperhitungkan pengaruh <em>ground plane</em> di dekat jalur untuk hasil termal yang lebih presisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak konstanta k = 0,024 vs 0,048 dari subbab A. Menuju tabel praktis dan batas aman kenaikan suhu pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Merutekan rel arus tinggi 3 A melalui jalur dalam selebar 0,5 mm hanya karena mengira sama aman dengan sisi luar.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Praktis Lebar Jalur vs Arus (1 oz, ΔT 10 °C dan 20 °C)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Tabel Praktis Lebar Jalur vs Arus (1 oz, ΔT 10 °C dan 20 °C)</em> pada konteks Bab 4 (Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan acuan cepat arus vs lebar jalur tanpa salah menaksir kebutuhan ruang pada layout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas arus lapisan luar 1 oz (ΔT = 10 °C): 15 mil (0,38 mm) ≈ 1,19 A; 20 mil (0,51 mm) ≈ 1,46 A; 25 mil (0,64 mm) ≈ 1,72 A; 30 mil (0,76 mm) ≈ 1,96 A.</li>
    <li>Kebutuhan lebar untuk 5 A pada 1 oz luar (ΔT 10 °C) ≈ 2,77 mm; untuk 10 A ≈ 7,19 mm.</li>
    <li>Memilih ΔT 10 °C sebagai patokan konservatif untuk papan dalam casing tertutup.</li>
    <li>Dampak menaikkan toleransi ΔT: dari 5 °C ke 20 °C memangkas lebar jalur secara nyata namun menaikkan suhu operasi.</li>
    <li>Sumber: Nilai terverifikasi rumus IPC-2221 (ProtoFlow / The Spool List) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konservatif ΔT = 10 °C menjaga umur laminat FR-4 serta mencegah panas lokal memanaskan komponen analog atau sensor suhu di dekat jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Tabel Praktis Lebar Jalur vs Arus (1 oz, ΔT 10 °C dan 20 °C)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur suplai 5 V arus 1,5 A pada 1 oz luar cukup dengan lebar 0,51 mm secara teori, namun perancang biasanya membulatkan ke 0,8–1,0 mm bila ruang mencukupi guna menurunkan rugi tegangan (IR drop). Latihan: (1) Kira-kira berapa arus maksimum jalur 20 mil (0,51 mm) di lapisan luar 1 oz pada ΔT 10 °C? [Jawaban: ≈ 1,46 A]. (2) Berapa kapasitas jalur yang sama jika berada di lapisan dalam? [Jawaban: ≈ 0,73 A].</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai tabel adalah batas minimum termal; bukan batas penurunan tegangan (IR drop).</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan rumus subbab A menjadi angka kerja cepat. Berlanjut ke perhitungan resistansi, IR drop, dan daya rugi pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas lebar minimum IPC-2221 untuk jalur panjang 15 cm tanpa mengecek drop tegangan.</p>

  </details>

  <details>
  <summary><h3>D. Resistansi Jalur, Penurunan Tegangan (IR Drop), dan Disipasi Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Resistansi Jalur, Penurunan Tegangan (IR Drop), dan Disipasi Daya</em> pada konteks Bab 4 (Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hambatan tembaga jalur panjang agar tegangan suplai tidak merosot di ujung papan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus hambatan: R = ρ × (L / A), dengan resistivitas tembaga ρ ≈ 1,72×10⁻⁸ Ω·m pada 20 °C (naik sekitar 0,39%/°C).</li>
    <li>Penurunan tegangan: V_drop = I × R (pastikan tetap dalam toleransi suplai IC, mis. &lt;2–5%).</li>
    <li>Disipasi daya jalur: P_loss = I² × R.</li>
    <li>Solusi menurunkan IR drop: perpendek jalur, perlebar tembaga, atau gunakan copper <em>pour</em>/plane utuh.</li>
    <li>Sumber: Prinsip dasar kelistrikan tembaga dan desain rel daya PCB (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur daya dapat lolos syarat suhu IPC-2221 namun tetap gagal bekerja bila panjangnya terlalu jauh sehingga tegangan di kaki IC jatuh di bawah ambang operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Resistansi Jalur, Penurunan Tegangan (IR Drop), dan Disipasi Daya</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur tembaga 1 oz (35 µm) selebar 0,5 mm dan panjang 100 mm memiliki luas A = 1,75×10⁻⁸ m², sehingga R ≈ 1,72×10⁻⁸ × (0,1 / 1,75×10⁻⁸) ≈ 0,098 Ω. Pada arus 1,5 A, V_drop ≈ 0,147 V (hampir 3% dari rel 5 V) dan pulang-pergi menjadi 0,29 V. Latihan: (1) Hitung daya panas pada jalur R = 0,1 Ω saat arus 2 A [Jawaban: P = 2² × 0,1 = 0,4 W]. (2) Bagaimana cara memangkas R sebesar separuh tanpa memperpendek jalur? [Jawaban: gandakan lebar atau tebal tembaga].</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan sederhana mengabaikan sedikit kenaikan resistansi karena suhu operasi (tambahkan margin ~10–15% pada suhu panas).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas termal subbab A–C dengan batas elektrik tegangan. Dilanjutkan ke penggunaan copper <em>pour</em> dan batas IPC-2152.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung IR drop hanya untuk jalur positif VCC dan lupa menambahkan hambatan jalur kembali ground.</p>

  </details>

  <details>
  <summary><h3>E. Copper Pour, Penguatan Jalur, dan Gambaran Singkat IPC-2152</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Copper Pour, Penguatan Jalur, dan Gambaran Singkat IPC-2152</em> pada konteks Bab 4 (Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan bidang tembaga (polygon <em>pour</em>) untuk arus besar serta memahami posisi standar lanjutan IPC-2152.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk arus ≥ 3–5 A, polygon <em>pour</em> jauh lebih efektif daripada jalur garis tipis karena hambatan dan induktansi lebih rendah.</li>
    <li>Jaga kesinambungan lebar di leher penyempitan (bottleneck) dekat pad konektor atau deretan via.</li>
    <li>Pemakaian beberapa via paralel saat memindahkan arus besar antar lapisan (mis. 0,3 mm via umum ≈ 0,5–1 A per via konservatif).</li>
    <li>Sekilas IPC-2152: memperhitungkan ketebalan papan, jarak ke <em>ground plane</em>, dan konveksi udara sehingga lebih akurat dari kurva IPC-2221 lama.</li>
    <li>Sumber: Perbandingan IPC-2221 dan IPC-2152 (Altium / industri PCB) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bottleneck termal adalah titik sempit sesaat pada jalur lebar yang berubah menjadi titik panas lokal layaknya sekering bila arus berlebih melintas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Copper Pour, Penguatan Jalur, dan Gambaran Singkat IPC-2152</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Lebar Jalur Tembaga dan Kapasitas Arus (IPC-2221)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur baterai 4 A pindah dari L1 ke L4; menempatkan hanya 1 via tunggal 0,3 mm menciptakan titik panas. Menggunakan susunan 4–6 via paralel membagi arus merata dan menurunkan induktansi perpindahan. Latihan: (1) Apa kerugian membuat leher jalur sempit saat mendekati pin resistor shunt? [Jawaban: menimbulkan panas lokal dan error resistansi tambahan]. (2) Mengapa IPC-2221 masih banyak dipakai? [Jawaban: rumusnya sederhana dan cenderung memberi hasil konservatif yang aman].</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanasan ekstrem &gt;10 A jangka panjang sebaiknya diuji langsung dengan kamera termal saat prototipe.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan praktik nyata menangani arus tinggi. Berlanjut ke aturan jarak aman konduktor (<em>clearance</em> & <em>creepage</em>) pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat jalur lebar 5 mm lalu menyambungkannya antar lapisan hanya memakai satu buah via kecil.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Jarak Isolasi Konduktor (Clearance & Creepage)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas Tabel 6-1 IPC-2221 untuk jarak aman antar jalur berdasarkan tegangan puncak, perbedaan <em>clearance</em> dan <em>creepage</em>, serta cara merancang slot isolasi pada rangkaian tegangan tinggi.</p>


  <details>
  <summary><h3>A. Perbedaan Mendasar Clearance dan Creepage</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perbedaan Mendasar Clearance dan Creepage</em> pada konteks Bab 5 (Jarak Isolasi Konduktor (Clearance & Creepage)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan jarak tembus udara (<em>clearance</em>) dengan jarak rambat permukaan (<em>creepage</em>) guna mencegah busur api dan kegagalan isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Clearance</em>: jarak terpendek melalui udara bebas di antara dua konduktor berbeda tegangan.</li>
    <li><em>Creepage</em>: jarak terpendek mengikuti kontur permukaan bahan isolator (FR-4) di antara dua konduktor.</li>
    <li>Pada papan datar polos tanpa celah, <em>clearance</em> dan <em>creepage</em> bernilai sama.</li>
    <li>Memotong celah udara (routed slot) memperpanjang jalur <em>creepage</em> secara drastis tanpa menggeser komponen jauh.</li>
    <li>Sumber: Penjelasan IPC-2221B/C dan standar keselamatan listrik (INDiPCB / Altium) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Busur listrik udara dipicu tegangan puncak (<em>clearance</em>), sedangkan pelacakan arus bocor permukaan dipicu debu, lembap, dan kontaminasi seiring waktu (<em>creepage</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perbedaan Mendasar Clearance dan Creepage</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Jarak Isolasi Konduktor (Clearance & Creepage)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada catu daya AC-DC terisolasi, sisi primer 230 V AC dipisahkan dari sisi sekunder 5 V DC menggunakan slot berongga 2 mm; udara lurus tidak banyak berubah namun jalur permukaan memutar jauh mengelilingi slot tersebut. Latihan: (1) Mana yang diperpanjang oleh pembuatan slot isolasi FR-4? [Jawaban: jarak <em>creepage</em>/rambat permukaan]. (2) Apa risiko debu lembap pada jarak creepage sempit? [Jawaban: memicu karbonisasi/tracking yang akhirnya menimbulkan hubung singkat].</p>

  <h4>Batas Cakupan</h4>
  <p>IPC-2221 menetapkan acuan jarak minimum umum; sertifikasi produk listrik jala-jala wajib mengikuti standar keselamatan seperti IEC 62368-1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi wajib sebelum membaca Tabel 6-1 IPC-2221. Dilanjutkan ke pembacaan Tabel 6-1 IPC-2221 pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>solder mask</em> tipis otomatis menggantikan jarak aman udara pada produk listrik AC 230 V.</p>

  </details>

  <details>
  <summary><h3>B. Membaca Tabel 6-1 IPC-2221 Berdasarkan Tegangan Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Membaca Tabel 6-1 IPC-2221 Berdasarkan Tegangan Puncak</em> pada konteks Bab 5 (Jarak Isolasi Konduktor (Clearance & Creepage)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kolom B1 (internal), B2 (eksternal tanpa lapisan), dan B4 (eksternal berpelapis) sesuai tegangan DC atau puncak AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>0–15 V & 16–30 V: B1 = 0,05 mm; B2 = 0,10 mm; B4 = 0,05 mm.</li>
    <li>31–50 V & 51–100 V: B1 = 0,10 mm; B2 = 0,60 mm; B4 = 0,13 mm.</li>
    <li>101–150 V: B1 = 0,20 mm; B2 = 0,60 mm; B4 = 0,40 mm.</li>
    <li>151–300 V: B1 = 0,20 mm; B2 = 1,25 mm; B4 = 0,40 mm.</li>
    <li>301–500 V: B1 = 0,25 mm; B2 = 2,50 mm; B4 = 0,80 mm. Di atas 500 V: +0,0025 mm/V (B1), +0,005 mm/V (B2), +0,00305 mm/V (B4).</li>
    <li>Sumber: IPC-2221B/C Table 6-1 (https://indipcb.com/blog/ipc-2221-<em>clearance</em>-spacing) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan selalu beda tegangan PUNCAK antar dua jalur yang berdampingan — bukan tegangan RMS dan bukan selalu tegangan tertinggi terhadap ground.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Membaca Tabel 6-1 IPC-2221 Berdasarkan Tegangan Puncak</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Jarak Isolasi Konduktor (Clearance & Creepage)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tegangan listrik 230 V AC RMS memiliki puncak 230 × √2 ≈ 325 V, sehingga masuk baris 301–500 V dan menuntut 2,50 mm untuk tembaga luar terbuka (B2). Untuk 1.000 V DC pada B2: 2,50 + (500 × 0,005) = 5,00 mm. Latihan: (1) Berapa jarak B2 minimum untuk 48 V DC? [Jawaban: 0,60 mm (baris 31–50 V)]. (2) Mengapa dua jalur di tegangan 240 V dan 235 V tidak membutuhkan jarak 1,25 mm satu sama lain? [Jawaban: beda potensial di antara keduanya hanya 5 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai di bawah 30 V umumnya kalah besar oleh batas kemampuan etsa pabrik (~0,15 mm).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tabel referensi numerik utama Bab 5. Menuju pembahasan fungsi lapisan pelindung <em>solder mask</em> vs conformal coating.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 230 V RMS langsung ke tabel sehingga memilih baris 1,25 mm padahal puncaknya 325 V menuntut 2,50 mm.</p>

  </details>

  <details>
  <summary><h3>C. Batas Efektivitas Solder Mask vs Conformal Coating</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Batas Efektivitas Solder Mask vs Conformal Coating</em> pada konteks Bab 5 (Jarak Isolasi Konduktor (Clearance & Creepage)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan kolom B4 boleh dipakai dan mengapa perancang berhati-hati menggunakan <em>solder mask</em> sebagai isolator tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Solder mask</em> tipis dirancang untuk mencegah jembatan timah saat penyolderan, bukan isolator keselamatan utama.</li>
    <li>Lubang pad, via yang tidak tertutup penuh, atau goresan mekanik langsung menurunkan celah kembali ke kelas B2 terbuka.</li>
    <li>Kolom B4 pada panduan ketat umumnya berlaku untuk lapisan polimer permanen terkualifikasi (conformal coating) merata.</li>
    <li>Pada titik sambungan kaki komponen yang terbuka ke udara, selalu pakai kolom B2 atau standar keselamatan produk.</li>
    <li>Sumber: Interpretasi kolom B2/B4 IPC-2221 (PCBEditor / Altium) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Conformal coating adalah lapisan pelindung dielektrik tipis (akrilik, silikon, atau uretana) yang disemprotkan setelah seluruh komponen tersolder untuk melindungi dari lembap dan debu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Batas Efektivitas Solder Mask vs Conformal Coating</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Jarak Isolasi Konduktor (Clearance & Creepage)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tegangan 300 V, jarak B4 adalah 0,40 mm sedangkan B2 terbuka adalah 1,25 mm (selisih &gt;3×). Untuk menjaga keandalan di lingkungan bengkel berdebu, tetap gunakan B2 ≥ 1,25 mm meski papan memakai <em>solder mask</em> hijau. Latihan: (1) Apa yang terjadi bila satu via di dekat jalur 300 V tergores maskernya? [Jawaban: isolasi kembali ke kelas udara terbuka B2 sehingga rentan loncatan api]. (2) Mengapa lapisan dalam (B1) boleh jauh lebih rapat dari B2? [Jawaban: terenkapsulasi penuh dalam resin FR-4 bebas debu/udara].</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan sertifikasi tetap mengacu ke uji hipot (hi-pot) dan standar keselamatan resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah pilih kolom B2 vs B4 pada Tabel 6-1. Dilanjutkan ke perancangan slot isolasi fisik pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan <em>solder mask</em> untuk merapatkan jalur fase dan netral listrik AC hingga 0,4 mm.</p>

  </details>

  <details>
  <summary><h3>D. Merancang Slot Isolasi (Air Gap) dan Penghalang Primer–Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Merancang Slot Isolasi (Air Gap) dan Penghalang Primer–Sekunder</em> pada konteks Bab 5 (Jarak Isolasi Konduktor (Clearance & Creepage)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan celah potong pada papan FR-4 untuk memisahkan sisi tegangan berbahaya dari sirkuit pengguna yang dapat disentuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar praktis slot milling standar pabrik umumnya 1,5–2,5 mm.</li>
    <li>Ujung slot harus diberi kelengkungan melingkar sesuai diameter mata bor router CNC.</li>
    <li>Jaga tidak ada jalur tembaga, <em>silkscreen</em> konduktif, atau <em>ground plane</em> menyelinap melintasi jembatan isolasi di lapisan mana pun.</li>
    <li>Komponen pelintas batas (optocoupler, trafo isolasi, kapasitor Y) menjadi satu-satunya jembatan sah.</li>
    <li>Sumber: Praktik desain catu daya terisolasi dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas isolasi galvanik adalah koridor bebas tembaga melintang papan yang memisahkan potensial berbahaya (primer AC) dari potensial aman disentuh (sekunder SELV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Merancang Slot Isolasi (Air Gap) dan Penghalang Primer–Sekunder</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Jarak Isolasi Konduktor (Clearance & Creepage)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah optocoupler DIP-4 pada papan sakelar AC 230 V, perancang memotong slot selebar 2 mm memanjang di antara deretan kaki primer dan sekunder, memaksa jarak rambat permukaan memutar di luar tepi komponen. Latihan: (1) Sebutkan 2 komponen yang lazim menjembatani celah isolasi primer-sekunder [Jawaban: optocoupler dan transformator/kapasitor kelas Y1]. (2) Mengapa dilarang meletakkan <em>ground plane</em> sekunder meluas di bawah komponen sisi primer? [Jawaban: menghancurkan isolasi galvanik dan berisiko menyetrum pengguna].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk standar IEC 62368-1, jarak isolasi diperkuat (reinforced) bisa mencapai 6–8 mm tergantung derajat polusi.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan konsep <em>creepage</em> subbab A ke bentuk geometri CAD nyata. Menutup Bab 5 dengan pemeriksaan aturan jarak pada desain tegangan campuran.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat slot isolasi tepat di bawah trafo tetapi membiarkan satu jalur baut grounding menyatukan kedua sisi.</p>

  </details>

  <details>
  <summary><h3>E. Audit Jarak Aman pada Papan Tegangan Campuran (Low + High Voltage)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Audit Jarak Aman pada Papan Tegangan Campuran (Low + High Voltage)</em> pada konteks Bab 5 (Jarak Isolasi Konduktor (Clearance & Creepage)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aturan net class terpisah di CAD agar DRC secara otomatis mengawal celah tegangan tinggi tanpa mengorbankan kepadatan logika 3,3 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buat Net Class terpisah di CAD: mis. LV_Logic (<em>clearance</em> 0,2 mm), Power_48V (0,6 mm), HV_Mains (≥ 2,5–4,0 mm).</li>
    <li>Definisikan matriks aturan (<em>Clearance</em> Matrix) antar kelas: HV_Mains ke LV_Logic wajib jarak terbesar.</li>
    <li>Tambahkan pengecekan visual pada setiap pin konektor terminal blok dan sekering input.</li>
    <li>Pastikan tidak ada poligon <em>pour</em> tanah/ground mengalir otomatis mendekati kaki jalur tegangan tinggi.</li>
    <li>Sumber: Fitur DRC Net Class CAD modern dan IPC-2221 Table 6-1 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Net Class adalah pengelompokan jalur di perangkat lunak CAD berdasarkan fungsi atau tegangan sehingga aturan lebar dan <em>clearance</em> diterapkan otomatis per kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Audit Jarak Aman pada Papan Tegangan Campuran (Low + High Voltage)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Jarak Isolasi Konduktor (Clearance & Creepage)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengendali motor 48 V DC dengan MCU 3,3 V, membuat Net Class `Motor_48V` dengan jarak minimum 0,6 mm memungkinkan jalur digital di sekitar MCU tetap rapat 0,2 mm, sementara jalur motor otomatis dijauhkan oleh DRC. Latihan: (1) Keuntungan utama Net Class dibandingkan mengatur seluruh papan pada <em>clearance</em> 2,5 mm? [Jawaban: jalur tegangan rendah tetap ringkas/padat sementara jalur berbahaya tetap terproteksi aman]. (2) Area mana pada input AC yang paling sering terlewat dari aturan jarak? [Jawaban: celah di sekitar sekering atau kaki trafo].</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa ulang setiap peringatan (warning) dan pengecualian DRC secara manual sebelum memesan pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan aturan Tabel 6-1 otomatis terverifikasi sebelum ekspor Gerber. Melangkah ke aturan via, pad, dan DFM di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan puluhan tanda DRC dengan menekan tombol 'Accept All' demi mempercepat ekspor Gerber.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pemilihan geometri via, keandalan <em>annular ring</em>, <em>thermal relief</em>, serta verifikasi footprint agar papan lolos pabrikasi dan mudah disolder.</p>


  <details>
  <summary><h3>A. Anatomi Via: Ukuran Bor, Annular Ring, dan Aspect Ratio</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Anatomi Via: Ukuran Bor, Annular Ring, dan Aspect Ratio</em> pada konteks Bab 6 (Via, Pad, Footprint, dan Aturan Manufaktur (DFM)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dimensi via standar yang tahan terhadap proses pengeboran, pelapisan tembaga (plating), dan siklus pemanasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran via sinyal serbaguna standar: diameter lubang bor 0,3 mm, diameter pad luar 0,6 mm (<em>annular ring</em> 0,15 mm).</li>
    <li><em>Annular ring</em> = (Diameter pad luar − Diameter lubang bor) / 2.</li>
    <li><em>Aspect ratio</em> = Ketebalan papan / Diameter lubang bor (idealnya ≤ 8:1 untuk plating ekonomis).</li>
    <li>Bandingkan via tembus (through-hole via) vs blind/buried via (jauh lebih mahal, umumnya dihindari di papan &lt;100 MHz).</li>
    <li>Sumber: Standar keandalan koneksi lubang berlapis IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Annular ring</em> adalah cincin tembaga yang tersisa mengelilingi lubang bor; bila terlalu tipis, sedikit pergeseran bor CNC (drill wander) dapat memutus koneksi tembaga ke jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Anatomi Via: Ukuran Bor, Annular Ring, dan Aspect Ratio</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan tebal 1,6 mm dengan lubang via 0,3 mm, <em>aspect ratio</em> adalah 1,6 / 0,3 ≈ 5,3:1 (sangat aman untuk plating standar). Bila memakai lubang 0,15 mm, rasio melonjak ke 10,7:1 dan menuntut proses khusus mahal. Latihan: (1) Hitung <em>annular ring</em> via berpad 0,6 mm dan bor 0,3 mm [Jawaban: (0,6 − 0,3)/2 = 0,15 mm]. (2) Mengapa blind/buried via jarang diperlukan untuk PCB &lt;100 MHz? [Jawaban: menaikkan biaya fabrikasi signifikan sementara papan 4 lapis biasa sudah memadai].</p>

  <h4>Batas Cakupan</h4>
  <p>Pabrik kelas ekonomis dapat memiliki minimum <em>annular ring</em> 0,125–0,15 mm.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembuatan koneksi vertikal antar lapisan papan. Dilanjutkan ke sambungan <em>thermal relief</em> pada pad daya.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan via terlalu rapat di atas pad SMD (via-in-pad) tanpa proses pengisian resin sehingga timah tersedot masuk lubang saat solder.</p>

  </details>

  <details>
  <summary><h3>B. Thermal Relief vs Sambungan Solid pada Pad Plane</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Thermal Relief vs Sambungan Solid pada Pad Plane</em> pada konteks Bab 6 (Via, Pad, Footprint, dan Aturan Manufaktur (DFM)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan pad komponen terhubung ke bidang tembaga memakai jari-jari tipis (<em>thermal relief</em>) dan kapan tersambung solid penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Thermal relief</em> memakai 4 jari tembaga tipis (spoke) yang membatasi laju kaburnya panas saat penyolderan.</li>
    <li>Wajib diterapkan pada pad through-hole maupun pad SMD besar yang disambung ke <em>ground plane</em> agar mudah disolder dan diperbaiki.</li>
    <li>Sambungan solid penuh dipakai pada via stitching dan pad komponen arus sangat tinggi yang disolder oven dengan profil termal terkalibrasi.</li>
    <li>Periksa lebar total jari thermal agar tetap mampu membawa arus yang mengalir masuk/keluar pin.</li>
    <li>Sumber: Praktik DFM perakitan dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Thermal relief</em> (panas lepas terkendali) memisahkan panas soldering iron dari kapasitas serap panas masif <em>ground plane</em> tanpa meningkatkan hambatan listrik secara signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Thermal Relief vs Sambungan Solid pada Pad Plane</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyolder kaki ground kapasitor elektrolit pada bidang tembaga 2 oz bersambungan solid sering gagal meleleh sempurna walau tip dipanaskan ke 350 °C. Mengaktifkan 4 spoke selebar 0,4 mm membuat timah mengalir mulus dalam 3 detik. Latihan: (1) Mengapa via stitching sebaiknya memakai sambungan solid? [Jawaban: via tidak disolder secara manual sehingga koneksi solid memaksimalkan konduktivitas dan pembuangan panas]. (2) Apa risiko memakai spoke terlalu tipis pada pin ground catu daya 3 A? [Jawaban: spoke bisa memanas atau putus layaknya sekering].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan spoke otomatis tersedia pada properti polygon <em>pour</em> di hampir semua CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan cold solder joint saat menyolder papan ber-<em>ground plane</em> luas. Menuju ketepatan verifikasi footprint 1:1 di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan <em>thermal relief</em> di seluruh papan hanya demi menurunkan resistansi beberapa miliohm pada pin sinyal kecil.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi Footprint 1:1 dan Pemetaan Pinout</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Verifikasi Footprint 1:1 dan Pemetaan Pinout</em> pada konteks Bab 6 (Via, Pad, Footprint, dan Aturan Manufaktur (DFM)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan paling fatal dalam desain PCB: komponen fisik tidak cocok dengan lubang atau susunan pin terbalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cek ulang ukuran pitch (jarak pusat antar kaki), ukuran pad, dan nomor pin langsung terhadap datasheet produsen.</li>
    <li>Hati-hati pada komponen dengan banyak varian bodi (mis. SOIC-8 vs MSOP-8 vs TSSOP-8; SOT-23 pinout 1-2-3).</li>
    <li>Cetak layout 1:1 di atas kertas biasa lalu tempelkan komponen asli di atasnya untuk memastikan kesesuaian fisik.</li>
    <li>Periksa ukuran lubang bor through-hole agar sedikit lebih besar dari kaki komponen (umumnya +0,2–0,3 mm).</li>
    <li>Sumber: Panduan pola land IPC-7351 untuk perakitan permukaan (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Footprint (land pattern) adalah kumpulan pad tembaga, lubang bor, dan tanda orientasi pada PCB yang menjadi tempat melekatnya satu komponen fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Verifikasi Footprint 1:1 dan Pemetaan Pinout</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua regulator LDO sama-sama berbungkus SOT-223 tetapi pabrikan berbeda dapat menukar posisi pin IN/OUT/GND; memeriksa tabel pinout datasheet secara eksplisit sebelum mengunci Gerber mencegah revisi papan penuh. Latihan: (1) Bagaimana cara murah memverifikasi footprint konektor asing sebelum pesan pabrik? [Jawaban: cetak skala 1:1 di kertas dan cocokkan komponen asli secara fisik]. (2) Mengapa lubang bor through-hole dibuat lebih besar ~0,2 mm dari diameter kaki? [Jawaban: memberi celah masuk komponen dan ruang aliran timah kapiler].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengandalkan 100% pustaka komunitas daring tanpa verifikasi datasheet resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gambar skematik dengan bentuk fisik komponen di dunia nyata. Berlanjut ke manajemen <em>solder mask</em> dan pasta solder.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjiplak footprint regulator tegangan atau konektor USB dari pustaka bebas tanpa memeriksa dimensi aktualnya.</p>

  </details>

  <details>
  <summary><h3>D. Solder Mask, Solder Mask Dam, dan Paste Stencil</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Solder Mask, Solder Mask Dam, dan Paste Stencil</em> pada konteks Bab 6 (Via, Pad, Footprint, dan Aturan Manufaktur (DFM)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukaan masker hijau dan jendela pasta solder agar tidak terjadi jembatan timah pada kaki IC berjarak rapat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Solder mask</em> expansion: sedikit jarak bukaan masker di sekitar pad tembaga (umumnya 0,05 mm).</li>
    <li><em>Solder mask</em> dam (sliver): jembatan tipis masker di antara dua pad IC rapat agar timah tidak mudah menyatu.</li>
    <li>Via tenting: menutup permukaan luar via dengan <em>solder mask</em> agar tidak menempel timah liar atau korslet ke bodi komponen.</li>
    <li>Paste layer (stenciling): bukaan lubang stencil untuk mengoleskan krim solder pada pad SMD (bukan untuk lubang through-hole).</li>
    <li>Sumber: Praktik perakitan SMT dan kapabilitas pabrik PCB (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Solder mask</em> dam minimal membutuhkan lebar sekitar 0,08–0,10 mm (3–4 mil) agar cat masker dapat menempel kokoh di antara dua kaki IC tanpa terkelupas saat proses etsa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Solder Mask, Solder Mask Dam, dan Paste Stencil</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC QFP pitch 0,5 mm dengan lebar pad 0,25 mm, sisa celah antar pad adalah 0,25 mm; jika <em>solder mask</em> expansion disetel terlalu besar (0,08 mm per sisi), masker di tengah tinggal 0,09 mm atau habis sehingga risiko bridging timah melonjak. Latihan: (1) Apa keuntungan via tenting di dekat area solder? [Jawaban: mencegah timah liar dan korsleting tidak sengaja pada lubang via]. (2) Apakah via biasanya diberi bukaan paste layer? [Jawaban: tidak, hanya pad komponen SMD].</p>

  <h4>Batas Cakupan</h4>
  <p>Komponen BGA sangat rapat memiliki aturan via/mask khusus di luar bahasan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas penyolderan komponen SMD seperti QFP dan SOIC. Menutup Bab 6 dengan pemeriksaan Gerber pra-produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup pad tes (test point) dengan <em>solder mask</em> sehingga tidak dapat disentuh probe multimeter.</p>

  </details>

  <details>
  <summary><h3>E. Inspeksi Berkas Gerber dan Checklist DFM Sebelum Pemesanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Inspeksi Berkas Gerber dan Checklist DFM Sebelum Pemesanan</em> pada konteks Bab 6 (Via, Pad, Footprint, dan Aturan Manufaktur (DFM)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan peninjauan akhir visual berkas Gerber menggunakan Gerber viewer terpisah sebelum mengirim ke pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buka seluruh berkas Gerber + file bor menggunakan viewer independen (bukan hanya melihat layar desain CAD).</li>
    <li>Periksa kesesuaian layer edge cuts (outline tertutup rapat tanpa celah atau garis ganda).</li>
    <li>Periksa polaritas negatif/positif, pergeseran lubang bor terhadap pad, dan <em>silkscreen</em> terpotong.</li>
    <li>Pastikan nama file jelas dan mengikuti konvensi penamaan pabrik.</li>
    <li>Sumber: Prosedur kendali mutu ekspor CAM/Gerber standar (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerber viewer independen membaca berkas persis sebagaimana mesin fotoplotter pabrik membacanya, menangkap kesalahan ekspor seperti lapisan yang lupa dicentang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Inspeksi Berkas Gerber dan Checklist DFM Sebelum Pemesanan</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Via, Pad, Footprint, dan Aturan Manufaktur (DFM)</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Designer menyadari tepat waktu saat membuka Gerber viewer bahwa layer teks bawah ikut tercetak terbalik dan file bor lupa menyertakan lubang baut M3 — menghemat waktu tunggu pengiriman 1 minggu dan biaya ulang. Latihan: (1) Mengapa tidak cukup mengecek layout hanya di dalam jendela editor CAD? [Jawaban: kesalahan opsi ekspor seperti mirror/skala/lapisan hilang hanya terlihat di file Gerber hasil ekspor]. (2) Apa akibat outline board memiliki satu celah garis terbuka? [Jawaban: sistem CAM pabrik gagal mengenali batas luar papan].</p>

  <h4>Batas Cakupan</h4>
  <p>Memeriksa Gerber hanya memakan 10 menit tetapi menghemat berminggu-minggu revisi fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kontrol kualitas terakhir sebelum keluar biaya fabrikasi. Memasuki blok inti integritas sinyal & referensi: <em>Ground Plane</em> pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengunggah file ZIP Gerber ke situs pabrik tanpa pernah membuka dan melihat isinya.</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Ground Plane: Bidang Referensi dan Ground Bounce</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas peran utama <em>ground plane</em> sebagai referensi potensial bersama yang berimpedansi rendah, pencegahan <em>ground bounce</em>, serta perbedaan desain star ground dan solid ground plane.</p>


  <details>
  <summary><h3>A. Fungsi Ganda Ground Plane: Referensi Tegangan dan Perisai Medan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Fungsi Ganda Ground Plane: Referensi Tegangan dan Perisai Medan</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa <em>ground plane</em> bukan sekadar kabel pulang arus, melainkan bidang penyatu potensial dan peredam medan elektromagnetik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran 1: Menyediakan jalur resistansi dan induktansi serendah mungkin untuk arus balik seluruh rangkaian.</li>
    <li>Peran 2: Menjadi bidang referensi tegangan 0 V yang seragam di seluruh permukaan papan.</li>
    <li>Peran 3: Menekan kopling medan magnetik (crosstalk) antar jalur sinyal yang melintas di atasnya.</li>
    <li>Peran 4: Membantu penyebaran panas (heat spreader) dari regulator dan IC daya.</li>
    <li>Sumber: Prinsip dasar integritas sinyal dan EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ground plane</em> bekerja efektif karena arus frekuensi menengah-tinggi dapat tersebar rapat tepat di bawah jalur sinyalnya sehingga menurunkan induktansi loop secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Fungsi Ganda Ground Plane: Referensi Tegangan dan Perisai Medan</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebatang jalur ground sepanjang 50 mm selebar 0,5 mm memiliki induktansi sekitar puluhan nanohenry; menggantinya dengan bidang tembaga utuh memangkas impedansi jalur balik berkali-kali lipat terutama pada frekuensi MHz. Latihan: (1) Sebutkan 3 manfaat utama memakai <em>ground plane</em> utuh [Jawaban: impedansi/induktansi rendah, referensi tegangan seragam, serta peredam EMI/crosstalk]. (2) Mengapa hambatan DC saja tidak cukup menjelaskan kualitas ground digital? [Jawaban: pada tepi sinyal cepat, reaktansi induktif ωL jauh lebih dominan daripada resistansi R].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua rangkaian analog audio ultra-presisi murni memakai strategi yang persis sama tanpa partisi arus; dibahas pada subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti konseptual dari blok <em>Ground Plane</em> (Bab 7–8). Dilanjutkan ke bahaya <em>ground bounce</em> pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh titik ground di papan otomatis bertegangan persis 0,000 V tanpa beda potensial lokal.</p>

  </details>

  <details>
  <summary><h3>B. Ground Bounce dan Induktansi Bersama (Common Impedance Coupling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Ground Bounce dan Induktansi Bersama (Common Impedance Coupling)</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis timbulnya lonjakan tegangan lokal V = L·(di/dt) ketika banyak output digital atau beban arus beralih serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tegangan induktansi: V_bounce = L_gnd × (di/dt).</li>
    <li>Arus transient besar dari switching output digital (mis. 8 pin bus beralih bersamaan) mengalir melalui induktansi ground bersama.</li>
    <li>Akibatnya, potensial ground IC lain ikut bergeser sesaat, berisiko terbaca sebagai perubahan logika palsu atau masuk ke input analog.</li>
    <li>Pencegahan: perpendek koneksi ke plane, perbanyak via ground, dan pisahkan zona arus besar dari sensor sensitif.</li>
    <li>Sumber: Prinsip dasar common impedance coupling dan desain EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Common impedance coupling terjadi saat dua rangkaian berbagi satu jalur balik yang sama; perubahan arus pada rangkaian bising langsung memicu jatuh tegangan di rangkaian sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Ground Bounce dan Induktansi Bersama (Common Impedance Coupling)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pin ground sebuah driver menarik ΔI = 200 mA dalam waktu Δt = 4 ns melalui jalur induktansi L = 10 nH, maka lonjakan sesaat V = 10×10⁻⁹ × (0,2 / 4×10⁻⁹) = 0,5 V — cukup tinggi untuk mengganggu referensi logika 1,8 V atau 3,3 V! Latihan: (1) Hitung V_bounce bila L = 5 nH, ΔI = 100 mA, dan Δt = 2 ns [Jawaban: 0,25 V]. (2) Langkah fisik paling ampuh memangkas L_gnd? [Jawaban: langsung hubungkan ke bidang <em>ground plane</em> utuh via lubang pendek].</p>

  <h4>Batas Cakupan</h4>
  <p>Model perhitungan mengasumsikan pulsa linier untuk memberikan intuisi besaran gangguan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan penyebab gangguan reset acak dan noise analog pada papan tanpa bidang ground baik. Menuju perbandingan star ground vs solid plane.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan kaki ground penguat sensor mikrovolt di jalur yang sama dengan ground keluaran motor PWM.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Solid Ground Plane vs Star Ground</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perbandingan Solid Ground Plane vs Star Ground</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan menggunakan bidang ground tunggal terpadu (solid plane) dan kapan memakai skema titik bintang (star ground).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solid <em>ground plane</em> tunggal yang dipartisi lewat PENEMPATAN komponen adalah pilihan terbaik untuk sebagian besar PCB modern.</li>
    <li>Star ground (satu titik temu) efektif pada frekuensi audio/rendah (&lt;100 kHz), tetapi sulit bekerja di frekuensi MHz karena kabel panjang menambah induktansi.</li>
    <li>Jangan memotong <em>ground plane</em> menjadi pulau AGND dan DGND terpisah kecuali benar-benar paham cara mengatur arus balik melintasi jembatan tunggal.</li>
    <li>Kunci sukses mixed-signal: satu plane utuh + kelompokkan komponen analog di satu sisi papan dan digital di sisi lain.</li>
    <li>Sumber: Rekomendasi desain mixed-signal ADC/DAC dan pengendalian EMI (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi fisik menempatkan komponen analog di zona A dan digital di zona D di atas satu bidang ground utuh, sehingga arus balik masing-masing mengalir terpisah tanpa perlu memotong tembaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perbandingan Solid Ground Plane vs Star Ground</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada board dengan mikrokontroler dan ADC 16-bit, meletakkan ADC di perbatasan zona analog-digital di atas satu <em>ground plane</em> utuh menghasilkan noise lantai lebih rendah daripada memotong papan menjadi dua pulau ground yang dihubungkan kabel tipis. Latihan: (1) Mengapa memotong ground plane menjadi dua pulau terpisah berisiko menaikkan EMI? [Jawaban: jalur sinyal yang melintasi celah terpaksa membuat loop arus balik besar]. (2) Bagaimana cara memisahkan arus bising digital dari analog tanpa memotong plane? [Jawaban: dengan memisahkan posisi penempatan blok komponen].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada aplikasi medis atau isolasi tegangan tinggi, isolasi galvanik penuh tetap memakai ground terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghilangkan kebingungan umum saat merancang papan sinyal campuran (mixed-signal). Berlanjut ke manajemen pulau tembaga yatim (<em>dead copper</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin saran forum lama untuk membelah <em>ground plane</em> menjadi AGND dan DGND lalu merutekan puluhan jalur data melintasi celahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghilangkan Dead Copper (Pulau Tembaga Mengambang)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Menghilangkan Dead Copper (Pulau Tembaga Mengambang)</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan menghapus atau men-ground-kan potongan copper <em>pour</em> terisolasi yang dapat bertindak sebagai antena liar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Copper <em>pour</em> sering terpecah meninggalkan potongan pulau kecil tanpa sambungan net (floating copper).</li>
    <li>Pulau logam mengambang dapat menerima energi RF dan memancarkannya kembali sebagai derau EMI.</li>
    <li>Tindakan 1: Hapus potongan pulau kecil yang tidak perlu (opsi 'Remove Islands' di CAD).</li>
    <li>Tindakan 2: Jika pulau cukup besar, ikat ke <em>ground plane</em> sisi berlawanan menggunakan <em>stitching via</em>.</li>
    <li>Sumber: Praktik kontrol EMI pada pengisian polygon <em>pour</em> (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Dead copper</em> adalah area tembaga hasil copper <em>pour</em> yang terputus total dari seluruh jaringan kelistrikan karena terhalang jalur sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Menghilangkan Dead Copper (Pulau Tembaga Mengambang)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di antara empat jalur sejajar dan konektor tepi, tersisa segitiga tembaga sepanjang 12 mm yang tidak terhubung ke mana pun; menghapus segitiga tersebut menghilangkan potensi kapasitansi liar dan resonansi parasitik. Latihan: (1) Apa dua pilihan benar saat melihat potongan tembaga mengambang? [Jawaban: hapus seluruhnya atau sambungkan ke ground memakai via]. (2) Mengapa tembaga mengambang tidak baik untuk EMI? [Jawaban: bertindak seperti elemen antena parasitik yang tidak ter-ground].</p>

  <h4>Batas Cakupan</h4>
  <p>Hampir semua software CAD memiliki pengaturan otomatis untuk menghapus island di bawah ukuran tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Merapikan kualitas copper <em>pour</em> sebelum tahap perutean akhir. Menuju pemasangan <em>stitching via</em> terukur pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan floating island agar papan tampak penuh warna tembaga.</p>

  </details>

  <details>
  <summary><h3>E. Stitching Via dan Pagar Via (Via Fence)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Stitching Via dan Pagar Via (Via Fence)</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kerapatan pemasangan <em>stitching via</em> guna menyatukan <em>ground plane</em> antar lapisan serta menekan kebocoran medan tepi papan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Stitching via</em> menyatukan potensial bidang ground atas dan bawah agar bekerja sebagai satu kesatuan.</li>
    <li>Setiap kali jalur sinyal berpindah lapisan via sebuah signal via, sediakan ground <em>stitching via</em> di dekatnya (biasanya 1–3 mm).</li>
    <li>Pagar via (<em>via fence</em>) di sekeliling tepi papan membantu meredam radiasi tepi papan (edge radiation) pada proyek radio/digital padat.</li>
    <li>Jarak praktis pagar via untuk aplikasi hingga ratusan MHz: umumnya ≤ λ/20 atau setiap 5–10 mm pada desain umum.</li>
    <li>Sumber: Pedoman desain <em>stitching via</em> dan perisai EMI (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Via stitching berfungsi sebagai jembatan vertikal berimpedansi rendah yang mencegah beda tegangan antara sisi atas dan bawah bidang referensi ground.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Stitching Via dan Pagar Via (Via Fence)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menekan potensi harmonisa 300 MHz di dalam FR-4 (εr ≈ 4,4, kecepatan rambat ≈ c/√4,4 ≈ 143 mm/ns, λ ≈ 476 mm), jarak λ/20 ≈ 24 mm — memasang via tepi setiap 10 mm sudah memberikan perlindungan sangat lega. Latihan: (1) Mengapa sebaiknya menaruh ground via dekat signal via saat jalur berpindah dari L1 ke L4? [Jawaban: memberi jalur balik terdekat antar bidang referensi agar loop tidak melebar]. (2) Apa akibat tidak memberi <em>stitching via</em> pada copper <em>pour</em> atas papan 2 lapis? [Jawaban: pour atas menjadi tambalan panjang yang kurang efektif meredam noise].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menumpuk terlalu banyak via di area sempit hingga memutus kekuatan mekanik papan FR-4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teknis fisik <em>ground plane</em> sebelum masuk ke teori arus balik Bab 8. Dilanjutkan ke bahasan mendalam lintasan arus balik pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh jalur sinyal turun ke lapisan dalam tanpa menyediakan satu pun ground return via di sekitarnya.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Umum Penataan Ground Plane pada Papan 2 Lapis dan 4 Lapis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Kesalahan Umum Penataan Ground Plane pada Papan 2 Lapis dan 4 Lapis</em> pada konteks Bab 7 (Ground Plane: Bidang Referensi dan Ground Bounce).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kesalahan praktis pada <em>ground plane</em> agar mudah diperiksa cepat saat proses tinjauan desain (design review).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur terlalu rapat memakan seluruh tembaga ground di antara pin konektor atau kaki IC (starvation).</li>
    <li>Menghubungkan seluruh beban berat lewat satu leher sempit selebar 0,5 mm menuju <em>ground plane</em> utama.</li>
    <li>Memotong <em>ground plane</em> tepat di bawah kristal, ADC, atau jalur clock utama.</li>
    <li>Menyambung sasis logam ke ground sinyal secara acak tanpa mempertimbangkan ESD/loop arus.</li>
    <li>Sumber: Daftar periksa review layout EMC industri (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plane starvation terjadi ketika deretan lubang via atau pad through-hole terlalu berdempetan sehingga memutus kesinambungan tembaga ground seperti garis sobekan kertas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Kesalahan Umum Penataan Ground Plane pada Papan 2 Lapis dan 4 Lapis</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Ground Plane: Bidang Referensi dan Ground Bounce</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deretan 12 pin konektor header berjarak 2,54 mm dengan pad berdiameter 1,8 mm menyisakan celah tembaga sangat tipis di antaranya; merapatkan ulang letak via atau memperkecil sedikit pad mengembalikan jalur lebar <em>ground plane</em>. Latihan: (1) Apa gejala fisik dari plane starvation? [Jawaban: deretan lubang via membentuk garis putus yang menyempitkan bidang tembaga]. (2) Mengapa leher ground sempit berbahaya untuk arus besar? [Jawaban: menaikkan impedansi dan memicu <em>ground bounce</em>].</p>

  <h4>Batas Cakupan</h4>
  <p>Terapkan inspeksi visual khusus hanya dengan menampilkan layer ground saja di CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan Bab 7 sebagai daftar periksa pra-Bab 8. Berlanjut ke konsep krusial Arus Balik (<em>Return Current</em>) pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa layout dalam tampilan gabungan semua lapisan (semua warna tumpang tindih) sehingga potongan ground tersembunyi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Arus Balik (Return Current) dan Jalur Induktansi Minimum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hukum fisika di balik rute arus balik sinyal DC vs AC, bahaya memotong bidang referensi (split plane), serta manajemen perpindahan lapisan yang aman.</p>


  <details>
  <summary><h3>A. Jalur Hambatan Terkecil (DC) vs Jalur Induktansi Terkecil (AC/Digital)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Jalur Hambatan Terkecil (DC) vs Jalur Induktansi Terkecil (AC/Digital)</em> pada konteks Bab 8 (Arus Balik (Return Current) dan Jalur Induktansi Minimum).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa arus frekuensi menengah-tinggi tidak kembali lewat garis lurus terpendek, melainkan mengikuti jalur tepat di bawah sinyal asalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada DC dan frekuensi sangat rendah (&lt; beberapa kHz), arus memilih lintasan dengan resistansi R terendah (garis terpendek).</li>
    <li>Pada frekuensi tinggi dan tepi naik sinyal digital cepat, arus memilih lintasan dengan induktansi loop L terkecil.</li>
    <li>Lintasan induktansi terkecil terletak tepat di bawah jalur sinyal pada <em>ground plane</em> terdekat.</li>
    <li>Semakin dekat jarak dielektrik antara sinyal dan plane, semakin rapat kepadatan arus balik mengumpul di bawah jalur.</li>
    <li>Sumber: Teori elektromagnetik arus balik dan literatur EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus dan arus balik selalu membentuk lintasan tertutup (loop); semakin kecil luas area loop A, semakin kecil induktansi dan semakin rendah emisi radiasi magnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Jalur Hambatan Terkecil (DC) vs Jalur Induktansi Terkecil (AC/Digital)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Arus Balik (Return Current) dan Jalur Induktansi Minimum</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal jam 10 MHz berbentuk persegi melintasi rute berbelok bentuk huruf U di L1; komponen DC arus kembali lurus melintasi papan, tetapi komponen harmonisa tepi naik mengalir berbelok bentuk huruf U persis di bawah jalur tersebut pada L2. Latihan: (1) Di mana letak arus balik sinyal digital pada papan 4 lapis SIG–GND–PWR–SIG? [Jawaban: tepat di bawah jalur sinyal pada lapisan L2 <em>Ground Plane</em>]. (2) Mengapa arus frekuensi tinggi memilih berada di bawah jalur asalnya? [Jawaban: meminimalkan luas loop dan induktansi total].</p>

  <h4>Batas Cakupan</h4>
  <p>Pemahaman ini berlaku mulai dari puluhan kHz hingga ratusan MHz dan seterusnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aturan emas yang menjelaskan mengapa split plane sangat berbahaya. Menuju konsekuensi fatal memotong lintasan balik pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena tembaga <em>ground plane</em> sangat luas, arus digital otomatis tersebar merata di seluruh papan.</p>

  </details>

  <details>
  <summary><h3>B. Bahaya Sinyal Melintasi Celah Ground Plane (Slot Crossing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Bahaya Sinyal Melintasi Celah Ground Plane (Slot Crossing)</em> pada konteks Bab 8 (Arus Balik (Return Current) dan Jalur Induktansi Minimum).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis lonjakan induktansi, distorsi tepi sinyal, dan emisi radiasi yang terjadi saat jalur sinyal menyeberangi celah di bidang ground.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat sinyal melintasi celah/slot di <em>ground plane</em>, arus balik terhadang dan dipaksa memutar ke ujung celah.</li>
    <li>Perputaran arus membentuk antena loop besar yang sangat efisien memancarkan energi elektromagnetik.</li>
    <li>Radiasi loop berbanding lurus dengan luas loop (E ∝ f² × I × A).</li>
    <li>Crosstalk meningkat tajam bila beberapa jalur paralel sama-sama memutar lewat ujung celah sempit yang sama.</li>
    <li>Sumber: Analisis emisi slot crossing pada pedoman EMC industri (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah sekecil 0,2 mm yang memotong panjang 30 mm di bawah jalur sinyal sudah cukup menghancurkan kontinuitas arus balik karena arus tidak bisa melompati celah dielektrik udara/FR-4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Bahaya Sinyal Melintasi Celah Ground Plane (Slot Crossing)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Arus Balik (Return Current) dan Jalur Induktansi Minimum</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal clock 25 MHz melewati potongan jalur daya selebar 1 mm yang membelah <em>ground plane</em> sejauh 40 mm. Arus balik memutar 40 mm membentuk antena loop raksasa dan sering mendorong lonjakan emisi melewati batas FCC Part 15 Class B pada rentang 30–216 MHz. Latihan: (1) Sebutkan 2 akibat negatif sinyal melintasi celah ground plane [Jawaban: lonjakan radiasi EMI dan naiknya induktansi/crosstalk]. (2) Apa solusi terbaik jika tidak sengaja ada jalur menyeberangi slot? [Jawaban: hilangkan slotnya atau pindahkan rute jalur agar tidak melewati celah].</p>

  <h4>Batas Cakupan</h4>
  <p>Pada papan tegangan terisolasi, tidak boleh ada jalur sinyal tembaga langsung yang melintas slot isolasi (harus memakai optocoupler/trafo).</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara praktis mengapa split plane sering gagal saat uji EMC. Dilanjutkan ke aturan transisi arus balik antar lapisan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghemat 1 lapis papan dengan memotong-motong <em>ground plane</em> menggunakan puluhan jalur panjang.</p>

  </details>

  <details>
  <summary><h3>C. Transisi Arus Balik Saat Jalur Berpindah Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Transisi Arus Balik Saat Jalur Berpindah Lapisan</em> pada konteks Bab 8 (Arus Balik (Return Current) dan Jalur Induktansi Minimum).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan arus balik ikut berpindah bidang referensi dengan mulus ketika sebuah sinyal turun memakai via dari L1 ke L4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika sinyal berpindah dari L1 (berreferensi L2 GND) ke L4 (berreferensi L3 PWR), arus balik juga harus melompat dari L2 ke L3.</li>
    <li>Jika L2 dan L3 keduanya GND: taruh ground <em>stitching via</em> tepat di sebelah signal via.</li>
    <li>Jika L2 adalah GND dan L3 adalah PWR: pasang kapasitor <em>decoupling</em> kecil (mis. 10–100 nF) di dekat via perpindahan agar arus AC berpindah mulus antar bidang.</li>
    <li>Jaga jarak antara signal via dan return via sesingkat mungkin agar loop vertikal tetap rapat.</li>
    <li>Sumber: Pedoman transisi lapisan PCB 4 lapis untuk minimasi EMI (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergantian bidang referensi tanpa jalur balik vertikal memaksa arus balik mencari kapasitansi parasitik atau kapasitor <em>decoupling</em> terjauh di papan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Transisi Arus Balik Saat Jalur Berpindah Lapisan</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Arus Balik (Return Current) dan Jalur Induktansi Minimum</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat bus data penting pindah dari L1 ke L4 pada papan SIG–GND–PWR–SIG, menempatkan satu kapasitor 100 nF antara L2 (GND) dan L3 (PWR) di dekat gugus via tersebut menyempitkan lompatan arus balik secara drastis. Latihan: (1) Komponen apa yang menjembatani arus balik AC saat sinyal melompat antara bidang referensi GND dan VCC? [Jawaban: kapasitor <em>decoupling</em> yang dipasang dekat via transisi]. (2) Mengapa lebih mudah jika L1 dan L4 sama-sama bersebelahan dengan bidang GND? [Jawaban: cukup memakai <em>stitching via</em> biasa tanpa kapasitor tambahan].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sinyal lambat/DC murni (mis. sinyal LED indikator/tombol tekan), kebutuhan ini sangat longgar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan via stitching Bab 7 dengan teori arus balik Bab 8. Berlanjut ke aturan perlindungan zona arus tinggi switching.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan jalur sinyal penting antar lapisan secara bebas tanpa pernah meninjau bidang referensi di sisi atas dan bawahnya.</p>

  </details>

  <details>
  <summary><h3>D. Isolasi Loop Arus Tinggi pada Rangkaian Switching (Buck/Boost)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Isolasi Loop Arus Tinggi pada Rangkaian Switching (Buck/Boost)</em> pada konteks Bab 8 (Arus Balik (Return Current) dan Jalur Induktansi Minimum).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan mengecilkan '<em>hot loop</em>' pada catu daya switching agar gangguan elektromagnetiknya tidak mencemari seluruh papan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Hot loop</em> pada buck converter: kapasitor input → MOSFET atas → MOSFET bawah/dioda → kembali ke ground kapasitor input.</li>
    <li>Perubahan arus (di/dt) di <em>hot loop</em> sangat besar karena arus berpindah dari 0 ke arus puncak dalam hitungan nanodetik.</li>
    <li>Rapatkan seluruh komponen <em>hot loop</em> pada satu sisi papan dengan jalur lebar pendek di atas <em>ground plane</em> utuh.</li>
    <li>Node SW (switch node antara MOSFET dan induktor) dijaga sekecil dan sesingkat mungkin (cukup lebar untuk arus, tidak terlalu luas agar tidak menjadi antena medan listrik).</li>
    <li>Sumber: Catatan aplikasi tata letak SMPS buck converter (praktik EMC industri) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Hot loop</em> adalah lintasan arus pulsa dengan laju perubahan arus di/dt tertinggi di dalam konverter switching; luasnya harus ditekan sekecil mungkin untuk lulus uji EMI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Isolasi Loop Arus Tinggi pada Rangkaian Switching (Buck/Boost)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Arus Balik (Return Current) dan Jalur Induktansi Minimum</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memisahkan kapasitor input C_in sejauh 2 cm dari pin VIN dan GND IC buck membuat loop switching membesar 5× sehingga menimbulkan lonjakan tegangan ringing &gt;10 V dan memancarkan emisi di pita FM (88–108 MHz). Menempelkannya berjarak 2 mm langsung meredam masalah tersebut. Latihan: (1) Apa yang terjadi bila bidang tembaga node SW dibuat sangat luas? [Jawaban: bertindak sebagai antena medan listrik/kapasitif yang memancarkan EMI]. (2) Komponen mana yang paling wajib menempel rapat di pin VIN/GND IC buck? [Jawaban: kapasitor keramik input C_in].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan detail loop umpan balik kompensasi juga dijaga jauh dari medan magnet induktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi studi kasus paling penting penerapan arus balik di dunia nyata. Menutup Bab 8 dengan daftar audit jalur balik sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan jalur sinyal umpan balik (feedback) melintas tepat di bawah inti induktor daya switching.</p>

  </details>

  <details>
  <summary><h3>E. Cara Memeriksa Kontinuitas Arus Balik Secara Visual di CAD</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Cara Memeriksa Kontinuitas Arus Balik Secara Visual di CAD</em> pada konteks Bab 8 (Arus Balik (Return Current) dan Jalur Induktansi Minimum).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan prosedur cepat 5 menit untuk menelusuri lintasan arus balik jalur kritis sebelum papan diproduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Identifikasi 5–10 jalur paling kritis (clock, SW node, USB/UART cepat, output PWM, input sensor sensitif).</li>
    <li>Langkah 2: Tampilkan hanya layer jalur kritis tersebut dan layer referensi tepat di bawahnya.</li>
    <li>Langkah 3: Telusuri dari ujung sumber ke beban; pastikan tidak ada satu pun celah, slot, atau via besar yang memotong di bawahnya.</li>
    <li>Langkah 4: Pastikan tersedia return via/<em>decoupling</em> jika jalur kritis pindah lapisan.</li>
    <li>Sumber: Daftar periksa review EMC pra-produksi (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan siluet (overlay hanya 2 layer) langsung memperlihatkan adanya slot crossing yang nyaris mustahil terlihat saat semua 8–10 lapisan dinyalakan serentak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Cara Memeriksa Kontinuitas Arus Balik Secara Visual di CAD</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Arus Balik (Return Current) dan Jalur Induktansi Minimum</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 3 menit memeriksa overlay L1+L2, perancang menemukan jalur clock 16 MHz menumpang di atas satu garis kosong tempat jalur reset memotong L2; menggeser jalur reset ke atas atau memindahkannya 3 mm langsung menutup celah tersebut. Latihan: (1) Layer apa saja yang wajib ditampilkan saat mengecek arus balik sinyal di L1? [Jawaban: L1 dan lapisan referensi terdekat tepat di bawahnya, mis. L2 GND]. (2) Sebutkan 3 kategori jalur yang wajib masuk pemeriksaan prioritas [Jawaban: clock/osilator, switch node SMPS, dan sinyal komunikasi cepat/analog peka].</p>

  <h4>Batas Cakupan</h4>
  <p>Lakukan pemeriksaan ini setiap kali selesai memodifikasi tata letak jalur daya atau ground.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan teori Bab 8 langsung dapat dipraktikkan oleh pembaca. Memasuki komponen peredam derau suplai daya: Kapasitor <em>Decoupling</em> pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lulus DRC otomatis berarti bebas dari masalah slot crossing arus balik.</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Kapasitor Decoupling dan Bypass</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas fisika kapasitor <em>decoupling</em> sebagai penyimpan muatan lokal IC, pengaruh induktansi loop dan ESL terhadap frekuensi resonansi mandiri (SRF), serta aturan penempatan tepat di dekat pin daya.</p>


  <details>
  <summary><h3>A. Fungsi Kapasitor Decoupling: Sumber Arus Seketika untuk IC</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Fungsi Kapasitor Decoupling: Sumber Arus Seketika untuk IC</em> pada konteks Bab 9 (Kapasitor Decoupling dan Bypass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan IC digital dan analog membutuhkan kapasitor lokal di samping pin daya meski catu daya utama sudah teregulasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat transistor internal IC beralih logika, IC menyedot pulsa arus cepat dalam hitungan nanodetik.</li>
    <li>Jalur panjang dari regulator jauh memiliki induktansi parasitik yang menghalangi pasokan arus mendadak.</li>
    <li>Kapasitor <em>decoupling</em> bertindak sebagai tangki energi lokal yang langsung memasok muatan sesaat dan menjaga tegangan pin stabil.</li>
    <li>Tanpa <em>decoupling</em> baik, terjadi voltage droop, <em>ground bounce</em>, serta naiknya emisi pada jalur daya.</li>
    <li>Sumber: Analisis penempatan <em>decoupling</em> dan induktansi loop (PCBWay, 2026) (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Decoupling</em> memisahkan (decouple) lonjakan arus frekuensi tinggi IC dari jaringan distribusi daya utama papan agar noise tidak menyebar ke IC lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Fungsi Kapasitor Decoupling: Sumber Arus Seketika untuk IC</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Kapasitor Decoupling dan Bypass</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mikrokontroler 3,3 V saat menukar kondisi 16 pin I/O serentak membutuhkan lonjakan arus seketika; kapasitor 100 nF berjarak 2 mm memasok pulsa tersebut secara lokal tanpa menjatuhkan tegangan rel daya papan utama. Latihan: (1) Apa perbedaan istilah umum bulk capacitor vs <em>bypass</em>/<em>decoupling</em> capacitor? [Jawaban: bulk (10–100 µF) menopang perubahan beban lambat; decoupling (10–100 nF) memasok pulsa transien cepat dekat pin IC]. (2) Apa gejala utama kekurangan decoupling dekat pin IC digital? [Jawaban: ripple catu daya tinggi, jitter, atau reset mendadak].</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh IC aktif dari op-amp hingga mikrokontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara intuitif peran <em>decoupling</em> sebelum masuk ke parameter parasitik. Dilanjutkan ke model nyata RLC kapasitor (ESR, ESL, dan SRF).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh kapasitor 100 nF berbaris rapi di sudut papan dekat regulator alih-alih di samping pin masing-masing IC.</p>

  </details>

  <details>
  <summary><h3>B. Model Nyata Kapasitor: ESR, ESL, dan Frekuensi Resonansi Mandiri (SRF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Model Nyata Kapasitor: ESR, ESL, dan Frekuensi Resonansi Mandiri (SRF)</em> pada konteks Bab 9 (Kapasitor Decoupling dan Bypass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kapasitor ideal tidak ada dan bagaimana induktansi parasitik mengubah kapasitor menjadi induktor di frekuensi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model kapasitor nyata: C seri dengan ESR (Equivalent Series Resistance) dan ESL (Equivalent Series Inductance).</li>
    <li>Impedansi mencapai titik minimum (Z = ESR) tepat pada Frekuensi Resonansi Mandiri (SRF = 1 / (2π√(L·C))).</li>
    <li>Di bawah SRF: berperilaku sebagai kapasitor; di atas SRF: berperilaku sebagai induktor sehingga efektivitas <em>bypass</em> menurun drastis.</li>
    <li>Paket SMD lebih kecil (0402/0603) dan jalur pendek menekan ESL serta menaikkan SRF.</li>
    <li>Sumber: Model parasitik RLC kapasitor dan analisis loop <em>decoupling</em> (PCBWay, 2026) (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ESL terdiri dari induktansi internal badan kapasitor ditambah induktansi jalur/pad/via tempat kapasitor dipasang (induktansi loop total = ESL + L_trace + L_via).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Model Nyata Kapasitor: ESR, ESL, dan Frekuensi Resonansi Mandiri (SRF)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Kapasitor Decoupling dan Bypass</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor 100 nF dengan total induktansi loop 2 nH memiliki SRF = 1 / (2π√(2×10⁻⁹ × 100×10⁻⁹)) ≈ 11,25 MHz. Jika jalur pemasangan panjang menambah L menjadi 8 nH, SRF langsung jatuh separuhnya menjadi ≈ 5,6 MHz sehingga gagal meredam harmonisa puluhan MHz. Latihan: (1) Hitung SRF jika C = 10 nF dan L_total = 2,5 nH [Jawaban: ≈ 31,8 MHz]. (2) Apa sifat impedansi kapasitor jauh di atas nilai SRF-nya? [Jawaban: bersifat induktif, impedansi naik seiring frekuensi].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk papan &lt;100 MHz, paket 0603 atau 0402 sudah sangat baik; 0201 jarang perlu bila tidak sangat sempit.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi dasar kuantitatif mengapa ukuran paket kecil dan jalur pendek sangat menentukan. Menuju aturan geometri penempatan kapasitor <em>decoupling</em> di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan satu kapasitor elektrolit 100 µF besar untuk menyaring noise digital MHz.</p>

  </details>

  <details>
  <summary><h3>C. Aturan Penempatan Fisik: Dekat Pin IC dan Induktansi Loop Minimal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Aturan Penempatan Fisik: Dekat Pin IC dan Induktansi Loop Minimal</em> pada konteks Bab 9 (Kapasitor Decoupling dan Bypass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan urutan sambungan jalur dari plane → kapasitor → pin IC dengan panjang loop sekecil mungkin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Letakkan kapasitor sedekat mungkin ke pasangan pin VCC dan GND setiap IC.</li>
    <li>Gunakan urutan rute ideal: jalur dari power plane/rail masuk ke pad kapasitor DULU, lalu langsung keluar pendek ke pin IC.</li>
    <li>Hubungkan sisi ground kapasitor langsung ke <em>ground plane</em> dengan via pendek di samping pad (jangan melewati jalur tipis panjang).</li>
    <li>Gunakan jalur lebar (atau polygon kecil) antara pad kapasitor dan pin IC untuk menekan L_wire.</li>
    <li>Sumber: Pedoman penempatan kapasitor <em>decoupling</em> (PCBWay, 2026) (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_wire (induktansi jalur) antara kapasitor dan IC langsung ditambahkan ke ESL kapasitor; setiap milimeter jalur tambahan melemahkan kinerja <em>decoupling</em> pada frekuensi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Aturan Penempatan Fisik: Dekat Pin IC dan Induktansi Loop Minimal</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Kapasitor Decoupling dan Bypass</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan kapasitor 100 nF dari jarak 15 mm menjadi 2 mm dari pin VDD MCU dengan satu via ground pendek langsung memangkas sebagian besar induktansi loop seri dan menekan lonjakan ripple suplai. Latihan: (1) Mengapa jalur daya sebaiknya melewati pad kapasitor terlebih dahulu sebelum menuju pin IC? [Jawaban: agar lonjakan arus disaring oleh kapasitor terlebih dahulu]. (2) Di mana lokasi terbaik menaruh via ground kapasitor <em>decoupling</em>? [Jawaban: tepat bersebelahan dengan pad ground kapasitor dengan jalur selebar dan sependek mungkin].</p>

  <h4>Batas Cakupan</h4>
  <p>Bila komponen padat di sisi atas, kapasitor <em>decoupling</em> dapat diletakkan di sisi bawah papan tepat di belakang pin IC.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan temuan model subbab B langsung ke layar layout. Dilanjutkan ke strategi kombinasi kapasitor paralel (bulk + <em>decoupling</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dua jalur tipis panjang berbentuk huruf L untuk menyambungkan kaki kapasitor ke ground dan VCC.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Kombinasi Kapasitor: Bulk, Decoupling, dan Anti-Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Strategi Kombinasi Kapasitor: Bulk, Decoupling, dan Anti-Resonansi</em> pada konteks Bab 9 (Kapasitor Decoupling dan Bypass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan kapasitor besar (bulk) dan keramik kecil (<em>decoupling</em>) secara cerdas tanpa terjebak puncak impedansi paralel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola standar papan: 1 bulk (10–47 µF) per blok/papan + 1 keramik 100 nF per pasangan pin VCC/GND IC.</li>
    <li>Kapasitor paralel berbeda nilai (mis. 10 µF + 100 nF) dapat menciptakan puncak anti-resonansi paralel pada frekuensi di antara kedua SRF.</li>
    <li>Penggunaan satu nilai keramik konsisten (mis. beberapa 100 nF paket sama) + bulk bertipe ESR sedikit tinggi (tantalum/elektrolit) membantu meredam puncak resonansi.</li>
    <li>Perhatikan DC bias effect pada keramik X5R/X7R (kapasitansi aktual turun saat diberi tegangan kerja).</li>
    <li>Sumber: Prinsip jaringan distribusi daya (PDN) PCB praktis (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anti-resonansi paralel muncul saat kapasitor bernilai besar sudah bersifat induktif sedangkan kapasitor kecil masih bersifat kapasitif, membentuk rangkaian tangki LC paralel berimpedansi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Strategi Kombinasi Kapasitor: Bulk, Decoupling, dan Anti-Resonansi</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Kapasitor Decoupling dan Bypass</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang 4 buah kapasitor 100 nF 0603 identik pada 4 sisi MCU jauh lebih mudah dikelola dan sering bekerja lebih mulus daripada mencampur nilai acak 100 nF + 10 nF + 1 nF tanpa simulasi kurva impedansi. Latihan: (1) Mengapa kapasitor keramik kelas X5R/X7R dapat memiliki kapasitansi nyata lebih kecil dari labelnya? [Jawaban: pengaruh DC bias saat diberi tegangan kerja]. (2) Apa manfaat ESR sedikit tinggi pada bulk elektrolit di dekat keramik? [Jawaban: meredam puncak resonansi paralel].</p>

  <h4>Batas Cakupan</h4>
  <p>Kapasitor keramik kelas 1 (C0G/NP0) bebas efek DC bias namun biasanya hanya tersedia hingga puluhan nanofarad.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemilihan nilai kapasitor agar merata dari kHz hingga puluhan MHz. Menutup Bab 9 dengan perhitungan sederhana ukuran <em>decoupling</em> per papan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk sembarang variasi nilai kapasitor (1 µF, 100 nF, 10 nF, 1 nF) secara acak dengan keyakinan 'semakin banyak nilai semakin baik'.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Cepat Decoupling untuk Proyek Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Daftar Periksa Cepat Decoupling untuk Proyek Mikrokontroler</em> pada konteks Bab 9 (Kapasitor Decoupling dan Bypass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun acuan praktis jumlah dan penempatan kapasitor <em>decoupling</em> bagi board sehari-hari agar tidak ada pin daya terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pasangan pin VDD/VSS digital: minimal 1× 100 nF X7R dekat pin.</li>
    <li>Pin daya analog khusus (VDDA/VREF): 1× 100 nF + 1× 1–10 µF (opsional filter bead ferit).</li>
    <li>Input/output regulator linear (LDO): ikuti kapasitor minimal dan batas ESR dari datasheet (menghindari osilasi).</li>
    <li>Verifikasi visual akhir: tidak ada kapasitor <em>decoupling</em> yang jarak jalurnya &gt;5–8 mm dari pin IC bila ruang memungkinkan.</li>
    <li>Sumber: Datasheet mikrokontroler/LDO dan pedoman penempatan <em>decoupling</em> (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist pin-demi-pin mencegah kasus klasik satu pin VDD di sudut IC yang tidak mendapat kapasitor lokal saat semua pin lainnya sudah lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Daftar Periksa Cepat Decoupling untuk Proyek Mikrokontroler</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Kapasitor Decoupling dan Bypass</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MCU paket LQFP-48 dengan 3 pasang VDD/VSS dan 1 pasang VDDA/VSSA, perancang langsung menyiapkan 3× 100 nF + (1× 100 nF & 1× 1 µF untuk VDDA) + 1× 10 µF bulk di dekat jalur masuk daya IC. Latihan: (1) Mengapa pin VDDA sering ditambah filter ferit bead kecil? [Jawaban: meredam derau frekuensi tinggi dari rel digital sebelum masuk ke ADC]. (2) Hal wajib apa yang harus dicek di datasheet saat memilih kapasitor keluaran LDO? [Jawaban: rentang kapasitansi dan batas ESR untuk kestabilan loop regulator].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu dahulukan panduan tata letak resmi di datasheet IC jika terdapat angka jarak/nilai spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kaidah Bab 9 menjadi checklist verifikasi cepat. Berlanjut ke manajemen crosstalk, rute sinyal, dan pengendalian EMI pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan 1 buah kapasitor 100 nF tunggal untuk menyuplai ketiga sisi pin VDD sebuah MCU paket besar.</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas mekanisme kebocoran sinyal antar jalur paralel (crosstalk) baik kapasitif maupun induktif, serta teknik tata letak sederhana untuk menekannya.</p>


  <details>
  <summary><h3>A. Mekanisme Crosstalk: Medan Listrik (Kapasitif) dan Medan Magnet (Induktif)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mekanisme Crosstalk: Medan Listrik (Kapasitif) dan Medan Magnet (Induktif)</em> pada konteks Bab 10 (Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab kopling silang antar jalur paralel agar strategi pencegahan tepat sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kopling kapasitif (medan listrik): sebanding dengan tegangan dan laju dv/dt jalur agresor melalui kapasitansi timbal-balik C_m.</li>
    <li>Kopling induktif (medan magnet): sebanding dengan arus dan laju di/dt melalui induktansi timbal-balik L_m.</li>
    <li>Jalur agresor (aggressor): jalur switching/clock bertepi tajam; jalur korban (victim): jalur analog atau sinyal reset berimpedansi tinggi.</li>
    <li>Crosstalk meningkat tajam seiring panjang bentang paralel dan menyempitnya celah antar jalur.</li>
    <li>Sumber: Teori integritas sinyal dan pengendalian crosstalk PCB (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crosstalk adalah perpindahan energi sinyal yang tidak diinginkan dari satu jalur (agresor) ke jalur tetangga (korban) tanpa adanya sambungan listrik langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mekanisme Crosstalk: Medan Listrik (Kapasitif) dan Medan Magnet (Induktif)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur PWM 5 V motor berjalan sejajar rapat (jarak 0,15 mm) sepanjang 60 mm dengan jalur keluaran sensor suhu termistor berimpedansi 10 kΩ. Saat PWM beralih, lonjakan paku (glitch) langsung muncul di pembacaan ADC. Latihan: (1) Apa faktor geometri utama yang menaikkan crosstalk? [Jawaban: celah sempit, bentang paralel panjang, dan jauhnya jarak ke <em>ground plane</em>]. (2) Mengapa jalur berimpedansi tinggi lebih rentan menjadi korban crosstalk? [Jawaban: arus kopling kecil sudah menimbulkan tegangan gangguan V = I·Z yang besar].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada peredaman geometris &lt;100 MHz tanpa persamaan matriks transmisi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani bahasan <em>Return Current</em> Bab 8 menuju strategi EMI Bab 11–14. Dilanjutkan ke penerapan praktis aturan 3W dan jarak plane.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selama dua jalur tidak bersentuhan tembaga, keduanya tidak akan saling mengganggu.</p>

  </details>

  <details>
  <summary><h3>B. Aturan 3W dan Peran Kedekatan Ground Plane</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Aturan 3W dan Peran Kedekatan Ground Plane</em> pada konteks Bab 10 (Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan jarak pusat-ke-pusat 3× lebar jalur (3W) dan memperkecil tinggi dielektrik H ke <em>ground plane</em> guna memangkas crosstalk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 3W: jarak pusat-ke-pusat antar dua jalur paralel ≥ 3× lebar jalur W (celah kosong ≥ 2W).</li>
    <li>Menurunkan tinggi dielektrik H antara jalur dan <em>ground plane</em> (mis. dari 1,6 mm pada 2 lapis ke 0,2 mm pada 4 lapis) langsung menekan medan menyebar ke jalur tetangga.</li>
    <li>Untuk sinyal sangat peka (analog mikrovolt atau clock utama), naikkan jarak ke 5W bila ruang tersedia.</li>
    <li>Perpendek panjang segmen yang berjalan sejajar atau silangkan di lapisan berbeda secara tegak lurus (90°).</li>
    <li>Sumber: Pedoman perutean EMC dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Ground plane</em> yang dekat bertindak sebagai 'penyedot' medan listrik dan magnet, mengunci sebagian besar garis medan langsung ke bawah jalur agresor alih-alih menyebar ke samping.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Aturan 3W dan Peran Kedekatan Ground Plane</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan desain dari papan 2 lapis (H ≈ 1,5 mm) ke papan 4 lapis dengan prepreg 0,2 mm menurunkan kopling silang secara drastis pada jarak tepi-ke-tepi yang sama. Latihan: (1) Bila lebar jalur 0,2 mm, berapa celah tepi-ke-tepi sesuai aturan 3W? [Jawaban: 0,4 mm (pusat-ke-pusat 0,6 mm)]. (2) Mengapa menyilangkan jalur di dua lapisan berbeda secara tegak lurus lebih aman? [Jawaban: meminimalkan luas kopling paralel].</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan 3W adalah heuristik praktis; untuk jarak sangat ketat tetap perlu verifikasi margin atau simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aturan desain terukur untuk mengurangi C_m dan L_m subbab A. Menuju efektivitas guard trace dan guard ring.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memisahkan jalur sejauh 1× lebar jalur untuk jalur paralel panjang berisi sinyal SPI/PWM dan analog.</p>

  </details>

  <details>
  <summary><h3>C. Guard Trace dan Guard Ring: Kapan Efektif dan Kapan Merugikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Guard Trace dan Guard Ring: Kapan Efektif dan Kapan Merugikan</em> pada konteks Bab 10 (Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui cara memasang jalur pelindung ter-ground di sekeliling node analog impedansi tinggi tanpa menjadikannya antena parasitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Guard ring efektif untuk memblokir arus bocor permukaan DC (leakage current) di sekitar pin input op-amp berimpedansi megaohm/gigaohm.</li>
    <li>Pada guard trace AC/RF: wajib dihubungkan ke <em>ground plane</em> memakai banyak via stitching sepanjang jalurnya.</li>
    <li>Peringatan: guard trace yang hanya di-ground di satu ujung (atau tidak di-via) dapat beresonansi dan memperparah crosstalk/EMI.</li>
    <li>Bila papan sudah 4 lapis dengan <em>ground plane</em> dekat, memberi jarak 3W–5W biasanya lebih sederhana dan aman daripada guard trace tipis.</li>
    <li>Sumber: Catatan aplikasi desain analog presisi dan EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Guard ring untuk arus bocor DC justru dapat didorong ke tegangan yang sama dengan input op-amp (bootstrap guard), bukan selalu ke ground.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Guard Trace dan Guard Ring: Kapan Efektif dan Kapan Merugikan</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sensor pH berimpedansi sangat tinggi, cincin tembaga tanpa <em>solder mask</em> mengelilingi pin input memotong jalur arus bocor lembap di permukaan FR-4 sebelum mencapai pin penguat. Latihan: (1) Apa syarat wajib bila memasang jalur guard trace ground untuk meredam sinyal AC? [Jawaban: wajib ditancapkan ke <em>ground plane</em> melalui banyak via berkala]. (2) Apa bahaya memasang guard trace mengambang? [Jawaban: dapat menyalurkan/meradiasikan ulang gangguan ke jalur sebelah].</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan guard trace hanya disarankan bila jarak ruang benar-benar terbatas atau untuk input arus bocor ultra-rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi solusi khusus bagi input op-amp/sensor presisi dan kristal. Dilanjutkan ke pengendalian noise pada jalur reset dan interrupt.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan jalur tembaga tipis panjang di antara dua sinyal cepat tanpa satu pun via ground.</p>

  </details>

  <details>
  <summary><h3>D. Perlindungan Jalur Reset, Interrupt, dan Input Tombol</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perlindungan Jalur Reset, Interrupt, dan Input Tombol</em> pada konteks Bab 10 (Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi pin kontrol sensitif agar transien ESD atau noise switching tidak memicu reset palsu pada mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur RESET dan interrupt eksternal bersifat sensitif terhadap pulsa glitch berdurasi nanodetik.</li>
    <li>Tambahkan filter RC kecil (mis. 1–10 kΩ + 100 nF) dekat pin IC untuk memperlambat tepi gangguan.</li>
    <li>Jangan membiarkan kabel panjang tombol/sakelar masuk langsung ke pin GPIO tanpa resistor seri atau dioda TVS/ESD.</li>
    <li>Jauhkan perutean jalur RESET dari kumparan relay, driver motor, dan induktor SMPS.</li>
    <li>Sumber: Pedoman ketahanan gangguan (EMS) papan mikrokontroler (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur eksternal bertindak seperti antena penerima saat terkena medan gangguan; memberi resistor seri dan kapasitor ke ground langsung memangkas energi pulsa liar sebelum masuk ke die IC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perlindungan Jalur Reset, Interrupt, dan Input Tombol</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan mesin kopi sering me-reset dirinya saat kompresor/pemanas dimatikan; menambahkan kapasitor 100 nF langsung di pin RESET dan menjauhkan jalurnya dari relay langsung menghentikan gejala reset palsu. Latihan: (1) Mengapa kapasitor filter RC tombol harus diletakkan dekat pin MCU atau konektor? [Jawaban: agar noise masuk segera dibuang ke <em>ground plane</em> di titik masuk/dekat pin IC]. (2) Apa fungsi resistor seri 100–330 Ω pada jalur output SPI/I2C cepat? [Jawaban: meredam ringing tepi sinyal dan menurunkan laju dv/dt sumber EMI].</p>

  <h4>Batas Cakupan</h4>
  <p>Resistor seri (source termination) jangan terlalu besar hingga merusak ambang waktu naik yang dibutuhkan protokol.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pencegahan crosstalk dengan ketahanan operasi di lapangan. Menutup Bab 10 dengan daftar audit kopling silang.</p>

  <h4>Kesalahan umum</h4>
  <p>Merutekan jalur RESET panjang mengelilingi tepi papan persis di sebelah rel daya 24 V.</p>

  </details>

  <details>
  <summary><h3>E. Slew Rate Control dan Resistor Seri Redaman (Source Damping)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Slew Rate Control dan Resistor Seri Redaman (Source Damping)</em> pada konteks Bab 10 (Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekan potensi sumber crosstalk dan EMI langsung dari akarnya dengan memperlambat tepi naik sinyal yang tidak perlu terlalu cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak sinyal digital (UART 9600 bps, sinyal kontrol LED, relay) tidak membutuhkan tepi naik 1 ns.</li>
    <li>Resistor seri kecil (22–100 Ω) tepat di dekat pin keluaran pengirim membentuk filter RC dengan kapasitansi beban, melunakkan tepi naik.</li>
    <li>Tepi naik yang lebih landai menurunkan konten harmonisa frekuensi tinggi, menekan baik crosstalk maupun radiasi EMI.</li>
    <li>Beberapa mikrokontroler menyediakan opsi perangkat lunak pengaturan drive strength (Low/Medium/High) per pin.</li>
    <li>Sumber: Prinsip dasar pengurangan EMI di sumbernya (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Source damping memotong osilasi ringing dan membatasi energi harmonisa f_knee ≈ 0,5 / tr langsung di kaki pin driver sebelum gelombang merambat ke jalur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Slew Rate Control dan Resistor Seri Redaman (Source Damping)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Crosstalk, Coupling Kapasitif/Induktif, dan Pencegahan Sinyal Silang</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal clock SPI 8 MHz di jalur sepanjang 8 cm mengalami overshoot +1,2 V; menyisipkan resistor seri 33 Ω tepat di pin SCK pengirim langsung meredam overshoot dan menurunkan emisi harmonisa pada spektrum MHz. Latihan: (1) Di ujung mana resistor seri redaman (source damping) paling tepat dipasang? [Jawaban: sedekat mungkin dengan pin keluaran driver/pengirim]. (2) Pengaturan software apa pada MCU modern yang membantu menekan EMI pin I/O? [Jawaban: menurunkan slew rate / drive strength pin].</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan resistor terlalu besar hanya bila yakin periode bit masih memiliki margin timing lega.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju pembahasan lengkap EMI/EMC pada Bab 11. Memasuki blok terakhir buku: Dasar-Dasar EMI dan EMC pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor seri redaman di ujung penerima jauh alih-alih di pin keluaran pengirim.</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Dasar-Dasar EMI dan EMC untuk Desain PCB</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep Electromagnetic Interference (EMI), Electromagnetic Compatibility (EMC), dua jalur rambat gangguan (conducted & radiated), serta batas standar uji FCC Part 15 Class B.</p>


  <details>
  <summary><h3>A. Tiga Unsur EMI: Sumber, Jalur Kopling, dan Korban</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Tiga Unsur EMI: Sumber, Jalur Kopling, dan Korban</em> pada konteks Bab 11 (Dasar-Dasar EMI dan EMC untuk Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurai setiap masalah gangguan elektromagnetik ke dalam tiga elemen sehingga perbaikan selalu terarah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber (Source): tepi naik sinyal digital cepat, switching MOSFET/SMPS, busur kontak relay, motor sikat.</li>
    <li>Jalur Kopling (Coupling Path): konduksi lewat kabel daya/data, radiasi medan listrik/magnet di udara, atau kopling impedansi bersama.</li>
    <li>Korban (Victim): penerima radio, sensor analog, layar sentuh, atau produk elektronik lain di sekitar.</li>
    <li>EMC tercapai bila produk tidak memancarkan gangguan berlebih (Emission) sekaligus kebal terhadap gangguan luar (Immunity/Susceptibility).</li>
    <li>Sumber: Konsep klasik segitiga EMC dalam rekayasa elektronika (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EMI adalah energi listrik tak diinginkan yang mengganggu perangkat; EMC adalah kemampuan perangkat bekerja berdampingan dengan aman tanpa saling mengganggu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Tiga Unsur EMI: Sumber, Jalur Kopling, dan Korban</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Dasar-Dasar EMI dan EMC untuk Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat regulator buck mengganggu sinyal radio FM terdekat, sumbernya adalah tepi switching MOSFET, jalur koplingnya adalah kabel adaptor yang bertindak seperti antena, dan korbannya adalah tuner FM. Memutus salah satu dari tiga unsur sudah cukup menyelesaikan masalah. Latihan: (1) Sebutkan 2 sisi utama standar EMC [Jawaban: Emisi (tidak mengganggu alat lain) dan Imunitas (tahan terhadap gangguan luar)]. (2) Sebutkan 3 contoh sumber EMI umum di papan PCB [Jawaban: clock digital tajam, konverter SMPS, dan kumparan/relay].</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi dasar sebelum membahas batas regulasi FCC Part 15 Class B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka pikir utama seluruh blok EMC (Bab 11–14). Dilanjutkan ke perbedaan emisi konduksi dan emisi radiasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengobati masalah emisi hanya dengan membungkus kotak aluminium tanpa membenahi jalur sumber di PCB.</p>

  </details>

  <details>
  <summary><h3>B. Emisi Konduksi (Conducted) vs Emisi Radiasi (Radiated)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Emisi Konduksi (Conducted) vs Emisi Radiasi (Radiated)</em> pada konteks Bab 11 (Dasar-Dasar EMI dan EMC untuk Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rentang frekuensi, mekanisme perambatan, dan jenis filter untuk gangguan lewat kabel vs lewat udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Emisi konduksi: gangguan listrik berfrekuensi relatif rendah (umumnya 150 kHz – 30 MHz pada FCC § 15.107) yang merambat keluar lewat kabel daya AC/DC.</li>
    <li>Emisi radiasi: gelombang elektromagnetik di udara (umumnya 30 MHz – 960 MHz dan di atasnya pada FCC § 15.109).</li>
    <li>Catatan penting: kabel eksternal panjang sering menerima noise internal lalu bertindak sebagai antena utama pemancar radiasi 30–300 MHz.</li>
    <li>Differential-mode noise vs common-mode noise: arus common-mode sekecil mikroampere pun dapat memicu gagal uji radiasi!</li>
    <li>Sumber: 47 CFR Part 15 Subpart B — eCFR (https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus common-mode mengalir searah pada kedua kawat kabel (daya dan ground bersama) lalu kembali lewat kapasitansi liar lingkungan, menciptakan loop antena raksasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Emisi Konduksi (Conducted) vs Emisi Radiasi (Radiated)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Dasar-Dasar EMI dan EMC untuk Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adaptor dinding sering gagal uji konduksi 150 kHz–5 MHz akibat switching SMPS tanpa filter EMI, sedangkan papan Mikrokontroler+USB sering gagal radiasi di 60–240 MHz akibat kabel USB memancarkan arus common-mode. Latihan: (1) Rentang frekuensi standar uji emisi konduksi FCC Part 15 [Jawaban: 0,15 MHz (150 kHz) sampai 30 MHz]. (2) Mengapa arus common-mode jauh lebih berbahaya bagi uji radiasi daripada differential-mode? [Jawaban: medan magnet kedua kawat saling menguatkan bukannya saling meniadakan].</p>

  <h4>Batas Cakupan</h4>
  <p>Rentang uji atas (di atas 960 MHz) bertambah tergantung frekuensi clock tertinggi di dalam produk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa uji sertifikasi selalu menguji dua kategori terpisah ini. Menuju angka batas standar FCC Part 15 Class B pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira PCB kecil tanpa antena Wi-Fi tidak dapat memancarkan radiasi RF ke lingkungan.</p>

  </details>

  <details>
  <summary><h3>C. Batas Standar FCC Part 15 Subpart B (Class B vs Class A)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Batas Standar FCC Part 15 Subpart B (Class B vs Class A)</em> pada konteks Bab 11 (Dasar-Dasar EMI dan EMC untuk Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca ambang batas numerik emisi konduksi dan radiasi perangkat rumah tangga (Class B) agar desain memiliki target terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Class B (lingkungan rumah/konsumen): lebih ketat daripada Class A (lingkungan komersial/industri).</li>
    <li>Batas Konduksi Class B (§ 15.107): 0,15–0,5 MHz = 66→56 dBμV (QP) / 56→46 dBμV (Avg); 0,5–5 MHz = 56 (QP) / 46 (Avg); 5–30 MHz = 60 (QP) / 50 (Avg).</li>
    <li>Batas Radiasi Class B pada jarak 3 meter (§ 15.109): 30–88 MHz = 100 μV/m (40 dBμV/m); 88–216 MHz = 150 μV/m (≈43,5 dBμV/m); 216–960 MHz = 200 μV/m (≈46,0 dBμV/m); &gt;960 MHz = 500 μV/m (≈54,0 dBμV/m).</li>
    <li>Pengukuran dilakukan oleh laboratorium terakreditasi menggunakan LISN (konduksi) dan anechoic chamber/OATS (radiasi).</li>
    <li>Sumber: 47 CFR Part 15 Subpart B § 15.107 & § 15.109 (eCFR) (<a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B">FCC 47 CFR Part 15 Subpart B (§15.107 &amp; §15.109)</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan dBμV adalah skala logaritmik tegangan terhadap 1 mikrovolt: dBμV = 20·log10(V / 1 μV). Batas Quasi-Peak (QP) sedikit lebih longgar dari Average (Avg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Batas Standar FCC Part 15 Subpart B (Class B vs Class A)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Dasar-Dasar EMI dan EMC untuk Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pita 0,5–5 MHz batas konduksi Quasi-Peak FCC Class B adalah 56 dBμV; pada uji radiasi 3 m di frekuensi 100 MHz (pita 88–216 MHz), kuat medan harus ≤ 150 μV/m. Latihan: (1) Mana yang memiliki batas emisi lebih ketat, Class A atau Class B? [Jawaban: Class B untuk lingkungan hunian/konsumen]. (2) Berapa batas radiasi 3 meter Class B pada rentang 30–88 MHz? [Jawaban: 100 μV/m].</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan: Tabel § 15.109 memiliki nilai berbeda untuk jarak 10 m Class A (90/150/210/300 μV/m) vs jarak 3 m Class B (100/150/200/500 μV/m). Verifikasi langsung pada teks resmi eCFR.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi acuan angka resmi regulasi bagi perancang produk komersial. Dilanjutkan ke mekanisme antena loop dan antena monopol pada PCB.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang perangkat konsumen hanya dengan menargetkan kelonggaran batas Class A.</p>

  </details>

  <details>
  <summary><h3>D. Dua Model Antena Tak Sengaja di PCB: Loop dan Monopol</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Dua Model Antena Tak Sengaja di PCB: Loop dan Monopol</em> pada konteks Bab 11 (Dasar-Dasar EMI dan EMC untuk Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bagian papan mana yang paling mudah bertindak sebagai pemancar medan magnet (loop) atau medan listrik (monopol).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antena Loop (Differential-mode): terbentuk dari jalur sinyal/daya + jalur baliknya. Kuat medan E ∝ f² × I × A (luas loop).</li>
    <li>Antena Monopol/Dipol (Common-mode): terbentuk dari kabel eksternal panjang atau tepi papan saat terdorong noise ground.</li>
    <li>Pengurangan paling ampuh untuk loop: perkecil luas area A (<em>ground plane</em> dekat + <em>decoupling</em> rapat + jangan crossing slot).</li>
    <li>Pengurangan paling ampuh untuk kabel common-mode: common-mode choke, ferit bead, dan ground bersih di dekat konektor.</li>
    <li>Sumber: Model analitik emisi radiasi PCB dan kontrol EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memotong luas area loop separuh langsung menurunkan emisi magnetiknya sekitar 6 dB — penghematan besar tanpa menambah satu komponen filter pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Dua Model Antena Tak Sengaja di PCB: Loop dan Monopol</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Dasar-Dasar EMI dan EMC untuk Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika regulator buck dan kapasitor input diletakkan terpisah membentuk loop 4 cm², merapatkannya menjadi 0,5 cm² menurunkan luas loop 8× (kira-kira −18 dB radiasi dari loop tersebut). Latihan: (1) Sebutkan 3 variabel penentu radiasi antena loop kecil [Jawaban: kuadrat frekuensi f², arus I, dan luas area loop A]. (2) Bagian mana dari produk elektronik yang biasanya paling kuat memancarkan radiasi common-mode? [Jawaban: kabel daya dan kabel data eksternal].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk pendekatan akurat tetap diperlukan pengujian <em>pre-compliance</em> di lab atau near-field probe.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri fisik papan dengan angka kuat medan EMI. Menutup Bab 11 dengan gambaran singkat imunitas ESD dan EFT.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan luas loop pada jalur daya switching karena mengira arus AC kecil.</p>

  </details>

  <details>
  <summary><h3>E. Sekilas Imunitas: ESD, EFT, dan Surge pada Papan Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Sekilas Imunitas: ESD, EFT, dan Surge pada Papan Antarmuka</em> pada konteks Bab 11 (Dasar-Dasar EMI dan EMC untuk Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami jenis gangguan eksternal paling sering menyerang papan lewat tangan pengguna dan jalur listrik agar desain siap di dunia nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ESD (Electrostatic Discharge): lonjakan pulsa kilovolt berdurasi nanodetik dari sentuhan tangan pengguna ke konektor/tombol.</li>
    <li>EFT (Electrical Fast Transient): rentetan pulsa cepat yang masuk lewat kabel listrik akibat beban induktif sakelar/relay di gedung.</li>
    <li>Surge: lonjakan energi tinggi berdurasi mikrodetik akibat petir jauh atau pensaklaran jaringan listrik.</li>
    <li>Garis pertahanan utama: dioda TVS tepat di kaki konektor luar, jalur ground pendek ke plane/sasis, dan jarak aman memadai.</li>
    <li>Sumber: Standar dasar imunitas IEC 61000-4-2 (ESD), 4-4 (EFT), dan 4-5 (Surge) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kunci sukses perlindungan TVS ESD adalah menempatkan dioda TVS persis di titik masuk konektor sebelum sinyal masuk ke IC — bukan di sisi jauh dekat IC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Sekilas Imunitas: ESD, EFT, dan Surge pada Papan Antarmuka</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Dasar-Dasar EMI dan EMC untuk Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Port USB-C dilingkupi array dioda TVS berkapasitansi rendah tepat di belakang konektor dengan jalur ground sangat pendek ke bidang ground utama, membuang lonjakan statik tangan sebelum menyentuh IC USB. Latihan: (1) Di mana posisi ideal pemasangan dioda TVS pelindung port eksternal? [Jawaban: langsung di titik masuk konektor eksternal dengan jalur pendek ke ground]. (2) Apa arti kepanjangan ESD? [Jawaban: Electrostatic Discharge].</p>

  <h4>Batas Cakupan</h4>
  <p>Perlindungan surge energi tinggi memerlukan varistor (MOV) atau GDT khusus di luar fokus PCB sinyal kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sisi imunitas EMC setelah emisi pada subbab B–D. Melangkah ke teknik praktis penyaringan EMI pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan dioda TVS sejauh 4 cm di belakang konektor sehingga pulsa ESD melompat lewat crosstalk ke jalur sebelah terlebih dahulu.</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas komponen pasif penyaring EMI pada jalur daya dan sinyal — cara memilih ferit bead, common-mode choke, kapasitor filter, dan tata letak agar filter bekerja optimal.</p>


  <details>
  <summary><h3>A. Ferit Bead: Impedansi Frekuensi Tinggi dan Batas Arus DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Ferit Bead: Impedansi Frekuensi Tinggi dan Batas Arus DC</em> pada konteks Bab 12 (Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ferit bead dengan benar menggunakan kurva Z-vs-frekuensi dan mencegah saturasi akibat arus DC berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ferit bead berperilaku seperti resistor rendah pada DC, tetapi bersifat resistif-lossy (membuang energi sebagai panas kecil) di pita puluhan–ratusan MHz.</li>
    <li>Jangan hanya melihat angka '600 Ω @ 100 MHz'; periksa kurva R, X, dan Z terhadap frekuensi.</li>
    <li>Perhatikan DC bias derating: impedansi ferit bead turun drastis saat dialiri arus mendekati rating maksimumnya.</li>
    <li>Aturan praktis: pilih arus rating ferit bead minimal 2–3× arus DC kerja normal.</li>
    <li>Sumber: Datasheet komponen ferit bead dan panduan filter EMI (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen lossy seperti ferit bead lebih aman daripada induktor murni karena cenderung meredam energi noise ketimbang beresonansi memantulkannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Ferit Bead: Impedansi Frekuensi Tinggi dan Batas Arus DC</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur suplai VDDA analog menarik arus 40 mA; memilih ferit bead berating 500 mA (bukan 100 mA) menjaga impedansi peredaman pada 100 MHz tetap mendekati nilai katalognya. Latihan: (1) Mengapa ferit bead disebut 'lossy' pada frekuensi tinggi? [Jawaban: komponen resistifnya mengubah energi RF menjadi panas sangat kecil sehingga tidak mudah beresonansi]. (2) Apa risiko memakai ferit bead 100 mA untuk beban 90 mA? [Jawaban: inti ferit jenuh (saturasi) sehingga kemampuannya menyaring noise hilang].</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari memasang ferit bead tanpa kapasitor <em>bypass</em> di sisi hilirnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penyaring termudah untuk jalur suplai daya digital-ke-analog. Dilanjutkan ke tata letak common-mode choke pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai performa ferit bead semata-mata dari satu angka impedansi 100 MHz tanpa memeriksa arus rating DC-nya.</p>

  </details>

  <details>
  <summary><h3>B. Common-Mode Choke (CMC) pada Jalur Daya dan Data</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Common-Mode Choke (CMC) pada Jalur Daya dan Data</em> pada konteks Bab 12 (Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan CMC di titik masuk kabel daya atau pasangan diferensial USB/Ethernet untuk memblokir arus common-mode tanpa mengganggu sinyal utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CMC terdiri dari dua lilitan pada satu inti magnetik: arus differential saling meniadakan fluks sehingga lewat mulus.</li>
    <li>Arus common-mode saling menguatkan fluks magnetik sehingga menghadapi impedansi sangat tinggi dan terblokir.</li>
    <li>Wajib diletakkan dekat konektor eksternal tanpa jalur ground atau sinyal lain melintas tepat di bawah badannya.</li>
    <li>Menjaga celah bebas tembaga (keep-out) kecil di bawah CMC mencegah kapasitansi parasitik membypass filter.</li>
    <li>Sumber: Pedoman aplikasi filter common-mode choke EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu jalur ground yang tidak sengaja lewat tepat di bawah CMC membuat kapasitansi liar yang menjadi jalan pintas bagi noise frekuensi tinggi melompati choke.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Common-Mode Choke (CMC) pada Jalur Daya dan Data</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada port daya DC 12 V yang masuk ke panel kontrol berisik, memasang CMC tepat di samping jack DC diikuti kapasitor keramik ke ground secara nyata memangkas emisi radiasi 30–150 MHz di sepanjang kabel adaptor. Latihan: (1) Mengapa sinyal diferensial USB tetap dapat melewati CMC dengan aman? [Jawaban: medan magnet arus maju dan pulang saling meniadakan di dalam inti]. (2) Mengapa sebaiknya tidak menarik jalur sinyal lain melintas tepat di bawah CMC? [Jawaban: mencegah kopling kapasitif memintas/membypass fungsi filter].</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan impedansi dan rating arus CMC cocok dengan kecepatan antarmuka (mis. CMC USB khusus data).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi senjata utama menekan radiasi kabel eksternal dari Bab 11. Menuju rancangan filter LC/Pi untuk suplai switching.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang CMC di tengah papan jauh dari konektor sehingga noise tetap sempat menempel di jalur belakang konektor.</p>

  </details>

  <details>
  <summary><h3>C. Filter Pi (C–L–C) untuk Menekan Ripple Konverter Switching</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Filter Pi (C–L–C) untuk Menekan Ripple Konverter Switching</em> pada konteks Bab 12 (Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun filter C–L/ferit–C guna meredam ripple tegangan serta emisi konduksi pada input maupun output SMPS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi filter Pi: kapasitor C1 ke ground → ferit bead/induktor seri → kapasitor C2 ke ground.</li>
    <li>Pisahkan secara fisik area input kotor (sebelum choke/ferit) dari area bersih (sesudah filter).</li>
    <li>Periksa potensi resonansi antara induktansi filter dan kapasitor input SMPS; sediakan redaman (kapasitor elektrolit ber-ESR sedang atau snubber).</li>
    <li>Susun komponen sejajar membentuk satu garis tegas dari konektor menuju rangkaian internal.</li>
    <li>Sumber: Panduan desain filter input konduksi SMPS (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi fisik 'kotor vs bersih' sangat krusial: bila komponen keluaran bersih diletakkan berdempetan dengan input kotor, radiasi langsung melompat di udara melintasi filter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Filter Pi (C–L–C) untuk Menekan Ripple Konverter Switching</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator buck 24 V memiliki filter Pi di inputnya (4,7 µF + ferit/induktor 4,7 µH + 4,7 µF); menaruh kapasitor input kotor jauh dari induktor filter dan mengarahkannya lurus dari terminal blok menjaga pelemahan &gt;20 dB tetap tercapai. Latihan: (1) Mengapa tata letak sejajar lebih baik daripada melingkar untuk filter Pi? [Jawaban: mencegah kopling langsung antara sisi kotor dan sisi bersih]. (2) Risiko resonansi apa yang perlu diwaspadai pada filter LC input SMPS? [Jawaban: osilasi tegangan bila filter tidak memiliki redaman ESR cukup].</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari memakai nilai induktansi berlebih tanpa cek jatuh tegangan IR drop.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi konduksi di pita 150 kHz – 30 MHz. Dilanjutkan ke tata letak kapasitor filter dan grounding konektor.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan kaki input dan output filter Pi saling berdampingan membentuk huruf U rapat.</p>

  </details>

  <details>
  <summary><h3>D. Kapasitor X dan Y pada Input Catu Daya AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Kapasitor X dan Y pada Input Catu Daya AC</em> pada konteks Bab 12 (Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami fungsi keamanan kapasitor kelas X (antar fase-netral) dan kelas Y (fase/netral ke bumi/sasis) pada papan input AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitor X dipasang melintasi Line ke Neutral untuk meredam gangguan differential-mode.</li>
    <li>Kapasitor Y dipasang antara Line/Neutral ke Protective Earth (PE) untuk meredam gangguan common-mode.</li>
    <li>Kapasitor kelas X/Y dirancang khusus agar gagal secara aman (Y tidak boleh hubung singkat ke sasis yang disentuh manusia).</li>
    <li>Wajib memakai resistor bleed pada kapasitor X besar agar steker tidak menyetrum saat dicabut.</li>
    <li>Sumber: Standar keselamatan kapasitor IEC 60384-14 dan regulasi catu daya (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangan pernah mengganti kapasitor kelas X atau Y dengan kapasitor keramik/film biasa bertegangan kerja seadanya karena membahayakan keselamatan pengguna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Kapasitor X dan Y pada Input Catu Daya AC</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada modul input AC 230 V, satu kapasitor X2 100 nF 275 VAC dipasang melintasi L–N bersama resistor pelepasan muatan 1 MΩ, serta dua kapasitor Y2 2,2 nF menghubungkan L/N menuju titik PE sasis. Latihan: (1) Mana yang dipasang antara fase dan bumi/sasis, kapasitor X atau Y? [Jawaban: kapasitor kelas Y]. (2) Mengapa kapasitor X besar butuh resistor bleed paralel? [Jawaban: membuang muatan tegangan sisa di steker setelah kabel dicabut].</p>

  <h4>Batas Cakupan</h4>
  <p>Desain produk listrik AC jala-jala penuh tetap wajib diuji sesuai standar keselamatan listrik resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi wawasan dasar keselamatan saat berhadapan dengan filter daya jala-jala. Menutup Bab 12 dengan aturan pemasangan filter tepat di titik masuk.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti kapasitor Y2 di papan input AC menggunakan kapasitor keramik tegangan DC biasa.</p>

  </details>

  <details>
  <summary><h3>E. Prinsip Zonasi Filter: Semua Filter di Gerbang Masuk (Connector Boundary)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Prinsip Zonasi Filter: Semua Filter di Gerbang Masuk (Connector Boundary)</em> pada konteks Bab 12 (Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan aturan Bab 12 dalam satu kaidah emas: bersihkan sinyal sebelum ia menyebar ke dalam PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua kabel keluar-masuk (daya, USB, tombol, sensor jauh) adalah pintu dua arah bagi EMI (keluar sebagai emisi, masuk sebagai imunitas).</li>
    <li>Urutan ideal dari konektor ke dalam papan: Konektor → Proteksi ESD/TVS → Filter EMI (CMC/ferit/RC) → IC Internal.</li>
    <li>Pastikan arus buangan ESD langsung mengarah ke <em>ground plane</em> kokoh atau titik sasis tanpa melewati area sensitif.</li>
    <li>Jaga jalur antara konektor dan komponen filter sependek mungkin.</li>
    <li>Sumber: Prinsip gerbang batas (I/O zoning) dalam perancangan PCB EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasang filter di batas konektor menciptakan 'pulau tenang' di bagian dalam PCB sehingga sisa rangkaian tidak perlu dilindungi satu per satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Prinsip Zonasi Filter: Semua Filter di Gerbang Masuk (Connector Boundary)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Penyaringan EMI: Ferit Bead, Common-Mode Choke, dan Filter Pi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel sensor sepanjang 2 meter masuk ke board kontrol; di belakang terminal blok diletakkan langsung dioda TVS lalu filter RC 100 Ω + 10 nF ke <em>ground plane</em>, mencegah noise industri masuk ke pin ADC MCU. Latihan: (1) Sebutkan urutan ideal komponen perlindungan di belakang konektor eksternal [Jawaban: Konektor → TVS/ESD → Filter EMI → IC]. (2) Mengapa tidak boleh menaruh filter jauh di tengah papan? [Jawaban: jalur panjang dari konektor ke filter akan memancarkan atau menangkap noise lebih dulu].</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan tata letak serupa pada semua konektor berpotensi keluar dari casing.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum strategi proteksi port I/O dan daya sebelum masuk ke teknik perisai Bab 13. Berlanjut ke perisai (<em>shielding</em>), grounding sasis, dan lubang baut pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jalur konektor melintas panjang melewati seluruh papan sebelum bertemu kapasitor filter pertamanya.</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Shielding, Grounding Sasis, dan Manajemen Kabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan antara ground sinyal PCB dengan sasis logam (chassis ground), penataan lubang baut, serta prinsip perisai RF lokal (shield can) dan manajemen kabel.</p>


  <details>
  <summary><h3>A. Perbedaan Signal Ground, Earth Ground, dan Chassis Ground</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perbedaan Signal Ground, Earth Ground, dan Chassis Ground</em> pada konteks Bab 13 (Shielding, Grounding Sasis, dan Manajemen Kabel).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga konsep ground yang sering tertukar agar desain konektor dan lubang baut tidak menimbulkan loop arus liar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Signal Ground (GND): referensi potensial 0 V bagi rangkaian di dalam PCB.</li>
    <li>Chassis Ground: rangka/kotak logam pelindung luar peralatan.</li>
    <li>Protective Earth (PE): koneksi keselamatan ke bumi melalui pin ketiga colokan listrik.</li>
    <li>Tidak selalu aman menyatukan ketiganya secara sembarangan tanpa memahami jalur arus bocor dan ESD.</li>
    <li>Sumber: Standar pengkabelan dan konsep grounding EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Signal ground tidak sama dengan earth ground; mencampur keduanya secara acak dapat memicu ground loop dengung 50/60 Hz atau lonjakan tegangan lintas perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perbedaan Signal Ground, Earth Ground, dan Chassis Ground</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Shielding, Grounding Sasis, dan Manajemen Kabel</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan catu daya AC-DC terisolasi memiliki PE pada kotak logamnya, sedangkan sisi sekunder 5 V memiliki GND mengambang yang tidak tersambung langsung ke PE untuk menghindari loop audio. Latihan: (1) Mana yang berfungsi utama melindungi pengguna dari setruman ketika isolasi kabel dalam bocor ke kotak logam? [Jawaban: Protective Earth (PE)]. (2) Apa risiko menyambung GND sinyal kedua perangkat audio berbeda lewat kabel tanah terpisah? [Jawaban: ground loop memicu dengung 50/60 Hz].</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan PE sangat terikat standar keselamatan listrik nasional/internasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan strategi penyambungan sasis di subbab B. Dilanjutkan ke strategi koneksi lubang baut ke sasis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol segitiga ground yang sama di skematik untuk GND sinyal, chassis, dan PE.</p>

  </details>

  <details>
  <summary><h3>B. Koneksi Lubang Baut: Hard Connection, Kapasitif, atau Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Koneksi Lubang Baut: Hard Connection, Kapasitif, atau Terisolasi</em> pada konteks Bab 13 (Shielding, Grounding Sasis, dan Manajemen Kabel).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan lubang baut logam (mounting hole) sebaiknya tersambung langsung ke <em>ground plane</em>, lewat kapasitor Y/RC, atau dibiarkan terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi 1 (Terisolasi/Non-plated): cocok bila tidak ingin arus luar mengalir lewat PCB atau saat memakai casing plastik.</li>
    <li>Opsi 2 (Hard connection/Plated via ring): menyatukan PCB ke sasis logam pada 1 titik dekat I/O (atau banyak titik untuk produk frekuensi tinggi).</li>
    <li>Opsi 3 (Koneksi RC/kapasitif paralel): memblokir arus DC/50 Hz pemicu dengung sekaligus memberi jalan pintas ke sasis bagi gangguan RF/ESD MHz.</li>
    <li>Gunakan pad lubang baut bertabur via melingkar agar tahan terhadap tekanan kepala sekrup dan korosi.</li>
    <li>Sumber: Praktik grounding sasis produk elektronik EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koneksi RC paralel (mis. 1 MΩ paralel dengan 1 nF–10 nF tegangan tinggi) sering menjadi jalan tengah praktis untuk menekan emisi RF sasis sambil mencegah ground loop DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Koneksi Lubang Baut: Hard Connection, Kapasitif, atau Terisolasi</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Shielding, Grounding Sasis, dan Manajemen Kabel</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada board audio/kontrol di dalam boks aluminium, lubang baut di sudut konektor I/O dihubungkan langsung ke area sasis ground yang menerima shield kabel, sementara 3 sudut lainnya diisolasi atau lewat kapasitor 1 nF/2 kV. Latihan: (1) Apa manfaat menempatkan kapasitor paralel 1 nF pada koneksi GND-ke-sasis? [Jawaban: menyediakan jalur impedansi rendah bagi RF/ESD sembari memutus loop DC/50 Hz]. (2) Kapan lubang baut cukup memakai opsi terisolasi tanpa tembaga? [Jawaban: pada kotak plastik atau titik yang sengaja diputus dari sasis].</p>

  <h4>Batas Cakupan</h4>
  <p>Pilihan terbaik selalu diuji ulang saat evaluasi <em>pre-compliance</em> EMC karena bergantung pada struktur mekanik casing.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan teori tiga ground subbab A menjadi geometri pad lubang baut. Menuju penggunaan perisai kaleng RF (shield can) di PCB.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat semua 4 lubang baut tersambung solid tanpa memahami apakah ada jalur arus besar mengalir melintasi papan.</p>

  </details>

  <details>
  <summary><h3>C. Penggunaan Shield Can (Kaleng Perisai RF) di Atas PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Penggunaan Shield Can (Kaleng Perisai RF) di Atas PCB</em> pada konteks Bab 13 (Shielding, Grounding Sasis, dan Manajemen Kabel).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui cara memasang sangkar logam pelindung di atas modul radio atau rangkaian switching berisik agar tidak mengganggu area lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Shield can menyelimuti bagian bising (SMPS/oscillator/radio) atau blok sensitif (LNA/RF front-end).</li>
    <li>Sambungkan tepi shield can ke <em>ground plane</em> utuh melalui pad rangka melingkar bertabur via stitching rapat.</li>
    <li>Bila jalur sinyal harus keluar dari bawah shield can, gunakan lapisan dalam (L3/L4) yang diapit bidang ground — jangan keluar telanjang di L1.</li>
    <li>Perhatikan ruang udara minimum di atas komponen tinggi di dalam kaleng agar tidak terjadi hubung singkat.</li>
    <li>Sumber: Panduan pemasangan RF shield can standar industri (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas shield can turun tajam bila ada celah panjang di bawah tepinya atau bila tidak menempel rapat pada <em>ground plane</em> utuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Penggunaan Shield Can (Kaleng Perisai RF) di Atas PCB</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Shielding, Grounding Sasis, dan Manajemen Kabel</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul Wi-Fi/BLE terpasang di sudut papan dengan kotak logam shield can ter-solder di sekeliling bingkai ground yang dipenuhi via setiap 3–4 mm, menjaga harmonisa lokal tetap terkurung. Latihan: (1) Lapisan mana sebaiknya dipakai jalur sinyal untuk keluar dari bawah dinding shield can? [Jawaban: lapisan dalam yang terlindung di bawah bidang ground]. (2) Apa akibat memasang shield can hanya disolder pada 2 sudut saja? [Jawaban: tepi terbuka membentuk celah panjang yang membocorkan radiasi RF].</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangkan kemudahan perbaikan/akses dengan memilih tipe shield can 2-bagian (frame + snap-on lid) saat fase prototipe.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan tata letak saat ruangan sangat sempit. Dilanjutkan ke manajemen kabel internal dan ferrit clamp.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat jalur sinyal keluar tepat di celah potongan solder bingkai shield can.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Kabel Internal, Twisted Pair, dan Kabel Pita</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Manajemen Kabel Internal, Twisted Pair, dan Kabel Pita</em> pada konteks Bab 13 (Shielding, Grounding Sasis, dan Manajemen Kabel).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi emisi dan kerentanan kabel yang menghubungkan antar modul di dalam casing dengan teknik lilitan sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lilitan twisted pair (mis. daya + ground, atau sinyal + ground) saling meniadakan medan magnet loop secara efektif.</li>
    <li>Jaga panjang kabel internal sependek mungkin dan tempelkan dekat permukaan bidang logam sasis (mengurangi tinggi loop).</li>
    <li>Pada kabel pita (ribbon cable), selipkan kawat ground di antara jalur sinyal cepat (pola G–S–G–S).</li>
    <li>Hindari menyatukan bundel kabel motor/relay daya bersama bundel kabel sensor analog lemah.</li>
    <li>Sumber: Praktik pengkabelan EMC internal perangkat (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu pasang kabel berpilin (twisted pair) memecah satu loop besar menjadi puluhan loop kecil berpolaritas bolak-balik yang saling membatalkan medan magnet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Manajemen Kabel Internal, Twisted Pair, dan Kabel Pita</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Shielding, Grounding Sasis, dan Manajemen Kabel</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel daya 12 V sepanjang 30 cm ke kipas DC awalnya dibentangkan terpisah 2 cm dari kabel ground-nya; memilin keduanya menjadi twisted pair langsung menurunkan gangguan magnetik pada sensor terdekat. Latihan: (1) Bagaimana susunan pin ideal pada kabel pita datar untuk menekan crosstalk? [Jawaban: menyisipkan jalur ground di antara jalur sinyal (G–S–G–S)]. (2) Mengapa kabel sensor tidak boleh diikat sejajar satu bundel dengan kabel AC motor? [Jawaban: kopling induktif/kapasitif menyuntikkan lonjakan switching ke sensor].</p>

  <h4>Batas Cakupan</h4>
  <p>Pemakaian kabel berpelindung (shielded cable) memerlukan terminasi 360° yang benar pada konektor untuk frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menangani antena tak sengaja terbesar di dalam banyak perangkat. Menutup Bab 13 dengan pencegahan kebocoran di celah casing.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gulungan kabel ekstra menggantung bebas seperti antena di tengah ruang kosong casing.</p>

  </details>

  <details>
  <summary><h3>E. Celah Casing (Aperture) dan Implikasi Penempatan Konektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Celah Casing (Aperture) dan Implikasi Penempatan Konektor</em> pada konteks Bab 13 (Shielding, Grounding Sasis, dan Manajemen Kabel).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pengaruh panjang celah ventilasi atau lubang layar pada kotak logam terhadap kebocoran gelombang RF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukan luas total lubang ventilasi yang menentukan kebocoran utama, melainkan PANJANG maksimum celah tunggal (<em>aperture</em>).</li>
    <li>Deretan lubang bulat kecil (perforasi sarang lebah) memiliki perisai jauh lebih baik dibanding satu celah memanjang dengan luas sama.</li>
    <li>Kelompokkan semua konektor eksternal pada satu sisi papan untuk memperkecil tegangan beda potensial antar ujung ground (mencegah kabel berperan sebagai dipol).</li>
    <li>Sumber: Prinsip slot <em>aperture</em> pada teori perisai elektromagnetik (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah panjang mulai membocorkan energi elektromagnetik secara efisien saat panjangnya mendekati λ/20 atau lebih dari frekuensi harmonisa gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Celah Casing (Aperture) dan Implikasi Penempatan Konektor</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Shielding, Grounding Sasis, dan Manajemen Kabel</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu celah panjang 10 cm di kotak logam mudah membocorkan harmonisa di atas ~150 MHz (c/f = 3×10^8 / 1,5×10^8 = 2 m sehingga λ/20 = 2/20 = 0,1 m = 10 cm); menggantinya dengan sepuluh lubang kecil berdiameter 1 cm tetap melewatkan udara pendingin namun jauh menahan kebocoran RF. Latihan: (1) Mengapa menempatkan semua konektor eksternal di satu sisi PCB menguntungkan EMC? [Jawaban: menekan beda tegangan ground antar konektor yang mendorong arus common-mode ke kabel]. (2) Mana lebih baik untuk pendinginan kotak logam ber-EMI tinggi: 1 celah 8 cm atau beberapa lubang bulat kecil 8 mm? [Jawaban: beberapa lubang bulat kecil].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk casing plastik penuh tanpa lapisan logam, seluruh beban kepatuhan EMI sepenuhnya bertumpu pada kualitas layout PCB dan filter konektor.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman interaksi PCB dan wadah mekaniknya. Berlanjut ke pemeriksaan <em>pre-compliance</em> dan debugging EMI pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang konektor daya di ujung kiri dan konektor USB di ujung kanan papan sambil memotong <em>ground plane</em> di tengahnya.</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Pengujian Pre-Compliance dan Pelacakan Sumber EMI</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menemukan sumber radiasi di meja kerja memakai probe near-field dan spektrum analyzer sebelum mengeluarkan biaya besar untuk uji sertifikasi laboratorium.</p>


  <details>
  <summary><h3>A. Mengapa Pre-Compliance Menghemat Biaya dan Waktu Revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengapa Pre-Compliance Menghemat Biaya dan Waktu Revisi</em> pada konteks Bab 14 (Pengujian Pre-Compliance dan Pelacakan Sumber EMI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran uji awal di meja kerja untuk menangkap lonjakan EMI utama jauh sebelum jadwal uji laboratorium resmi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya sewa ruang anechoic lab resmi mahal dan biasanya dihitung per jam/hari.</li>
    <li>Uji <em>pre-compliance</em> bertujuan mencari tren puncak frekuensi bermasalah dan membandingkan 'sebelum vs sesudah' perbaikan.</li>
    <li>Tidak perlu alat bersertifikat penuh untuk melacak posisi fisik sumber noise di atas PCB.</li>
    <li>Mendeteksi lebih awal harmonisa clock, SMPS, dan kabel bocor.</li>
    <li>Sumber: Panduan debugging EMC <em>pre-compliance</em> praktis (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian <em>pre-compliance</em> bersifat relatif (membandingkan perbaikan A terhadap B) untuk mendapatkan margin aman sebelum uji kepatuhan mutlak (compliance).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengapa Pre-Compliance Menghemat Biaya dan Waktu Revisi</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Pengujian Pre-Compliance dan Pelacakan Sumber EMI</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah memindai papan dengan probe near-field sederhana, teknisi menemukan lonjakan tajam di 120 MHz tepat di dekat pin keluaran SMPS; menambah resistor snubber dan memperpendek jalur sebelum pergi ke lab menghemat biaya uji ulang jutaan rupiah. Latihan: (1) Apa perbedaan tujuan utama <em>pre-compliance</em> vs uji sertifikasi resmi? [Jawaban: pre-compliance untuk mencari sumber & memverifikasi perbaikan; sertifikasi resmi untuk kelulusan hukum absolut]. (2) Mengapa perbandingan sebelum-sesudah sangat berguna? [Jawaban: langsung membuktikan apakah suatu komponen filter benar-benar menurunkan noise].</p>

  <h4>Batas Cakupan</h4>
  <p>Probe near-field buatan sendiri (DIY coax loop) sudah cukup untuk pelacakan lokasi relatif di bengkel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori desain Bab 11–13 dengan langkah pembuktian praktis. Dilanjutkan ke penggunaan near-field probe H dan E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mendaftar uji sertifikasi resmi FCC/CE pada prototipe pertama tanpa pernah memeriksa spektrum noise-nya.</p>

  </details>

  <details>
  <summary><h3>B. Probe Near-Field: Medan Magnet (H-Field) vs Medan Listrik (E-Field)</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Probe Near-Field: Medan Magnet (H-Field) vs Medan Listrik (E-Field)</em> pada konteks Bab 14 (Pengujian Pre-Compliance dan Pelacakan Sumber EMI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan cara memakai loop probe magnetik dan ujung probe listrik untuk melokalisir jalur atau komponen sumber EMI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H-field probe (berbentuk loop kawat): peka terhadap arus berubah cepat (di/dt) seperti <em>hot loop</em> SMPS, induktor, atau arus balik melompati slot.</li>
    <li>E-field probe (berbentuk ujung kawat/jarum terbuka): peka terhadap tegangan berubah cepat (dv/dt) seperti node SW, pin kristal, atau antena jalur terbuka.</li>
    <li>Posisikan probe sangat dekat (1–5 mm) di atas papan dan geser perlahan sambil mengamati puncak spektrum.</li>
    <li>Perhatikan orientasi loop H-field: sinyal tertinggi muncul saat bidang loop sejajar dengan jalur arus sumber.</li>
    <li>Sumber: Catatan aplikasi pemindaian near-field probe EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>H-field probe memetakan di mana ARUS bising mengalir; E-field probe memetakan di mana TEGANGAN bising terkumpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Probe Near-Field: Medan Magnet (H-Field) vs Medan Listrik (E-Field)</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Pengujian Pre-Compliance dan Pelacakan Sumber EMI</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat memindai IC buck dengan H-field probe, lonjakan 80 MHz tertinggi muncul tepat di antara kapasitor input dan pin VIN/GND IC, menandakan area <em>hot loop</em> yang perlu dirapatkan. Latihan: (1) Jenis probe near-field apa yang paling tepat untuk menemukan jalur arus balik melintasi celah <em>ground plane</em>? [Jawaban: H-field (loop magnetik) probe]. (2) Jenis probe apa untuk mendeteksi node tegangan tinggi dv/dt terbuka? [Jawaban: E-field probe].</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan ujung probe terisolasi selongsong tipis agar tidak menyebabkan hubung singkat saat menyentuh papan hidup.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi teknik deteksi spesifik pada meja kerja. Menuju pelacakan arus common-mode pada kabel eksternal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuhkan logam terbuka ujung probe langsung ke pin tegangan papan yang sedang menyala.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur Arus Common-Mode Kabel dengan Current Probe</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengukur Arus Common-Mode Kabel dengan Current Probe</em> pada konteks Bab 14 (Pengujian Pre-Compliance dan Pelacakan Sumber EMI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui peran klip ferit dan current probe untuk memastikan kabel luar bukan pemancar utama saat uji radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus common-mode kecil (puluhan mikroampere) di kabel 1 meter sudah mampu melanggar batas radiasi 30–200 MHz.</li>
    <li>Metode uji cepat di meja: jepitkan clamp ferit sementara di kabel USB/daya dan amati apakah puncak spektrum turun drastis.</li>
    <li>Jika puncak langsung turun 10–15 dB, maka sumber radiasi dominannya berasal dari kabel eksternal tersebut.</li>
    <li>Solusi permanen di PCB: perbaiki grounding konektor, tambahkan CMC atau ferit bead di titik masuk.</li>
    <li>Sumber: Panduan diagnostik radiasi kabel common-mode EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klip ferit sementara adalah alat diagnosa kilat yang tidak memerlukan perubahan solder apa pun untuk membuktikan kontribusi kabel terhadap radiasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengukur Arus Common-Mode Kabel dengan Current Probe</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Pengujian Pre-Compliance dan Pelacakan Sumber EMI</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menguji prototipe papan sensor, puncak 144 MHz turun 12 dB begitu satu ferit snap-on dijepitkan tepat di ujung kabel adaptor 12 V dekat jack papan. Itu petunjuk pasti untuk menambah filter common-mode di input DC revisi berikutnya. Latihan: (1) Apa arti bila menjepit ferit pada kabel tidak mengubah puncak EMI sedikit pun? [Jawaban: radiasi berasal langsung dari papan/jalur lain atau kabel berbeda]. (2) Di ujung mana ferit snap-on paling efektif dijepitkan? [Jawaban: sedekat mungkin dengan konektor masuk PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Pilih material ferit yang sesuai pita frekuensi bermasalah (mis. pita 30–300 MHz).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji cepat terpenting bila papan tampak tenang namun hasil radiasi tetap tinggi. Dilanjutkan ke langkah praktis perbaikan cepat tanpa ubah PCB (band-aid fixes).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan seluruh jalur clock di PCB tanpa pernah mengecek kabel eksternal yang terhubung.</p>

  </details>

  <details>
  <summary><h3>D. Pola Perbaikan Cepat di Meja Kerja untuk Revisi Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Pola Perbaikan Cepat di Meja Kerja untuk Revisi Berikutnya</em> pada konteks Bab 14 (Pengujian Pre-Compliance dan Pelacakan Sumber EMI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan modifikasi sementara (resistor seri, snubber RC, kapasitor tambahan, foil tembaga) guna memvalidasi hipotesis perbaikan sebelum memesan PCB baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat nilai puncak awal (baseline) pada setiap frekuensi bermasalah sebelum menyentuh papan.</li>
    <li>Ubah SATU hal per percobaan (mis. tambah resistor 33 Ω di clock, lalu ukur ulang).</li>
    <li>Gunakan copper tape tipis untuk menambal celah <em>ground plane</em> secara sementara dan buktikan penurunannya.</li>
    <li>Dokumentasikan seluruh perubahan sukses beserta foto guna disalin tepat ke skematik dan layout revisi berikutnya.</li>
    <li>Sumber: Metodologi debugging sistematis laboratorium EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah tiga komponen sekaligus memang bisa menurunkan noise, tetapi Anda tidak akan pernah tahu komponen mana yang sebenarnya bekerja dan mana yang sia-sia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Pola Perbaikan Cepat di Meja Kerja untuk Revisi Berikutnya</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Pengujian Pre-Compliance dan Pelacakan Sumber EMI</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk meredam dering di node SW konverter buck, teknisi menempelkan snubber RC (2,2 Ω + 1 nF) langsung di atas kaki dioda/MOSFET lalu mengukur ulang dengan H-field probe; penurunan 8 dB langsung dicatat sebagai syarat wajib pada revisi PCB v1.1. Latihan: (1) Mengapa sangat penting hanya menguji satu modifikasi tiap kali pengukuran ulang? [Jawaban: agar dampak pasti tiap perbaikan dapat diisolasi dan diketahui]. (2) Bagaimana cara cepat menguji dugaan celah <em>ground plane</em> tanpa memesan PCB baru? [Jawaban: tempelkan jembatan pita tembaga pendek melintasi celah dan ukur ulang].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan lupa memeriksa suhu komponen saat menambah resistor seri atau snubber RC baru.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan revisi PCB kedua langsung lolos tanpa menebak-nebak. Menutup Bab 14 dan masuk ke integrasi simulasi, desain PCB 2 lapis & 4 lapis praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memperbaiki gejala lewat banyak komponen tambahan tanpa mencari akar masalah layoutnya.</p>

  </details>

  <details>
  <summary><h3>E. Mengenali Sumber Harmonisa Frekuensi dari Papan Digital</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengenali Sumber Harmonisa Frekuensi dari Papan Digital</em> pada konteks Bab 14 (Pengujian Pre-Compliance dan Pelacakan Sumber EMI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kelipatan ganjil/genap frekuensi clock agar sumber lonjakan tajam di spektrum langsung dapat diidentifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang persegi ideal mengandung harmonisa ganjil kuat: 1×f, 3×f, 5×f, 7×f, dst.</li>
    <li>Bila duty cycle tidak tepat 50%, harmonisa genap (2×f, 4×f, dst.) juga muncul nyata.</li>
    <li>Jarak antar puncak 'sisir' di spektrum analyzer langsung menunjukkan frekuensi fundamental sumber (mis. jarak 16 MHz → berasal dari kristal/clock 16 MHz).</li>
    <li>Puncak lebar/bergerak-gerak (broadband) biasanya berasal dari motor sikat, busur relay, atau SMPS mode frekuensi variabel.</li>
    <li>Sumber: Analisis Fourier praktis pada sinyal digital EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum berbentuk sisir teratur (narrowband) menandakan clock digital; spektrum lebar bergelombang (broadband) menandakan transien switching cepat atau busur mekanik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengenali Sumber Harmonisa Frekuensi dari Papan Digital</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Pengujian Pre-Compliance dan Pelacakan Sumber EMI</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terlihat puncak kuat berulang di 24 MHz, 48 MHz, 72 MHz, 96 MHz, dan 120 MHz. Selisih antar puncak tepat 24 MHz sehingga tersangka utamanya adalah osilator atau bus USB/clock 24 MHz. Latihan: (1) Jika spektrum menampilkan deretan puncak di 50 MHz, 100 MHz, 150 MHz, dan 200 MHz, berapa frekuensi fundamental sumbernya? [Jawaban: 50 MHz (atau 25 MHz dengan harmonisa genap kuat)]. (2) Apa ciri khas spektrum yang ditimbulkan oleh percikan relay/motor sikat? [Jawaban: noise pita lebar / broadband].</p>

  <h4>Batas Cakupan</h4>
  <p>Spread-spectrum clocking (SSC) pada beberapa IC dapat meratakan puncak narrowband beberapa dB.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menerjemahkan grafik spektrum ke komponen spesifik di skematik. Memasuki bagian terapan proyek nyata pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak asal puncak emisi 120 MHz dari modul yang berbeda tanpa menghitung selisih harmonisa frekuensi clock.</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu langkah demi langkah merancang papan 2 lapis ekonomis lengkap dengan mikrokontroler, regulator linear/switching kecil, dan konektor sensor agar rapi dan minim noise.</p>


  <details>
  <summary><h3>A. Spesifikasi Proyek dan Penetapan Design Rules</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Spesifikasi Proyek dan Penetapan Design Rules</em> pada konteks Bab 15 (Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan ukuran papan, bobot tembaga 1 oz, serta batas lebar jalur dan jarak untuk proyek pengendali sensor 5 V/3,3 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Outline papan: 70×50 mm, FR-4 1,6 mm, 2 lapis, tembaga 1 oz (35 µm).</li>
    <li>Net class `Signal`: lebar 0,25 mm, <em>clearance</em> 0,20 mm.</li>
    <li>Net class `Power`: lebar 0,60–0,80 mm (cukup untuk ~1,5–2 A pada ΔT 10 °C sesuai IPC-2221).</li>
    <li>Via standar: bor 0,3 mm, pad 0,6 mm. Keep-out lubang baut M3: diameter 6,5 mm.</li>
    <li>Sumber: IPC-2221 dan kapabilitas standar fab PCB 2 lapis (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengunci Net Class sejak awal memastikan setiap jalur daya dan sinyal langsung tergambar pada ukuran benarnya tanpa perlu dipertebal manual di akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Spesifikasi Proyek dan Penetapan Design Rules</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan memiliki rel masukan 12 V (arus maks. 0,8 A) menuju regulator 3,3 V. Menggunakan lebar 0,8 mm pada lapisan luar 1 oz memberikan margin lebih dari 2× terhadap batas IPC-2221 dan menjaga IR drop tetap rendah. Latihan: (1) Mengapa <em>clearance</em> 0,20 mm dipilih alih-alih batas minimum fab 0,127 mm? [Jawaban: memberi margin aman etsa sehingga yield produksi tinggi]. (2) Berapa ukuran via serbaguna yang dipakai? [Jawaban: bor 0,3 mm, pad 0,6 mm].</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk papan 2 lapis berkecepatan rendah hingga sedang (&lt;20 MHz).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan aturan Bab 1–6 dalam satu studi kasus nyata. Dilanjutkan ke floorplanning dan partisi zona.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar semua jalur menggunakan lebar bawaan 0,15 mm.</p>

  </details>

  <details>
  <summary><h3>B. Floorplanning 3 Zona: Daya, Digital, dan Analog</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Floorplanning 3 Zona: Daya, Digital, dan Analog</em> pada konteks Bab 15 (Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi papan 70×50 mm menjadi tiga ruang jelas tanpa saling mengintervensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona kiri: konektor daya DC + proteksi TVS + regulator 3,3 V beserta kapasitor input/output.</li>
    <li>Zona tengah: MCU, kristal 16 MHz, header debug, dan kapasitor <em>decoupling</em> 100 nF per pin VDD.</li>
    <li>Zona kanan: konektor sensor analog + penguat/filter RC masukan ADC.</li>
    <li>Semua konektor kabel luar disejajarkan pada tepi papan yang sama atau berdekatan untuk menekan common-mode.</li>
    <li>Sumber: Praktik zonasi EMC papan mixed-signal (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian kiri–tengah–kanan secara alami menjaga arus tinggi regulator tidak pernah melintasi area tanah senyap di bawah sensor analog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Floorplanning 3 Zona: Daya, Digital, dan Analog</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus masuk 12 V berputar lokal di sisi kiri papan lalu kembali ke konektor daya; sinyal sensor analog lemah di sisi kanan langsung masuk ke pin ADC di sisi kanan MCU dengan jalur &lt;12 mm. Latihan: (1) Mengapa regulator diletakkan di kiri jauh dari konektor sensor di kanan? [Jawaban: mencegah medan magnet dan ripple arus regulator mencemari jalur analog]. (2) Ke mana arah arus balik analog bergerak? [Jawaban: lokal di sisi kanan <em>ground plane</em> tanpa tercampur pulsa arus daya].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan pemotongan celah <em>ground plane</em> bila zonasi sudah rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 3 pada proyek nyata. Menuju strategi perutean lapisan atas dan <em>ground plane</em> bawah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sensor analog tepat di sebelah induktor step-down demi menghemat ruang 5 mm.</p>

  </details>

  <details>
  <summary><h3>C. Perutean Lapisan Atas dan Menjaga Ground Plane Bawah Utuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Perutean Lapisan Atas dan Menjaga Ground Plane Bawah Utuh</em> pada konteks Bab 15 (Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan mayoritas jalur sinyal di sisi atas (Top) agar lapisan bawah (Bottom) tetap menjadi <em>ground plane</em> kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokuskan ≥90% panjang jalur sinyal dan daya di lapisan Top.</li>
    <li>Jika terpaksa turun ke lapisan Bottom untuk menyeberangi jalur lain, batasi panjang jumper pendek (&lt;5–8 mm) dan segera kembali ke Top.</li>
    <li>Jangan memotong lapisan Bottom dengan jalur panjang sejajar di bawah kristal atau bus SPI.</li>
    <li>Isi area kosong Top dengan polygon ground <em>pour</em> yang dijahit <em>stitching via</em> ke Bottom.</li>
    <li>Sumber: Strategi optimalisasi referensi ground PCB 2 lapis (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin sedikit jumper memotong sisi Bottom, semakin dekat kinerja papan 2 lapis terhadap ketenangan papan 4 lapis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Perutean Lapisan Atas dan Menjaga Ground Plane Bawah Utuh</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat bus UART dan I2C saling bersilangan, jalur I2C yang lebih lambat dibuat menyelam 3 mm di bawah jalur UART sehingga celah pada <em>ground plane</em> bawah hanya berdimensi 3 mm dan tidak menghalangi sinyal cepat. Latihan: (1) Berapa persentase ideal jalur yang berada di Top pada papan 2 lapis? [Jawaban: mayoritas penuh, sekitar ≥90%]. (2) Mengapa jumper di Bottom sebaiknya dibuat sependek mungkin? [Jawaban: menghindari pembentukan celah panjang pemotong arus balik].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika kerumitan jalur membuat terlalu banyak celah di Bottom (&gt;20–30%), beralihlah ke stackup 4 lapis (Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan teori Bab 2, 7, dan 8 dalam praktik nyata 2 lapis. Dilanjutkan ke pemeriksaan akhir <em>decoupling</em> dan EMI.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi rute 50% horizontal di Top dan 50% vertikal di Bottom hingga <em>ground plane</em> tercabik-cabik.</p>

  </details>

  <details>
  <summary><h3>D. Penempatan Decoupling, Kristal, dan Perlindungan Port</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Penempatan Decoupling, Kristal, dan Perlindungan Port</em> pada konteks Bab 15 (Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan detail kritis: jarak kapasitor 100 nF, tata letak osilator, dan filter masukan konektor sensor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pin VDD MCU ditempeli kapasitor 100 nF 0603 berjarak ≤3 mm dengan via ground tepat di sebelah pad.</li>
    <li>Kristal 16 MHz + 2× kapasitor beban 18 pF diletakkan rapat di sisi pin OSC dengan area ground tenang tepat di bawahnya.</li>
    <li>Konektor sensor luar dilengkapi resistor seri 100 Ω + kapasitor 10 nF ke ground + TVS ESD.</li>
    <li>Pin VDDA diberi filter ferit bead + kapasitor 1 µF paralel 100 nF.</li>
    <li>Sumber: Rangkuman aturan praktis <em>decoupling</em> dan I/O protection (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga area kecil (<em>decoupling</em>, kristal, konektor I/O) biasanya menyumbang lebih dari 80% keberhasilan atau kegagalan noise pada papan mikrokontroler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Penempatan Decoupling, Kristal, dan Perlindungan Port</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan menempatkan seluruh komponen perlindungan input sensor dalam area 10×10 mm tepat di belakang konektor kanan, jalur menuju pin ADC tetap bersih tanpa membutuhkan perisai kaleng. Latihan: (1) Berapa jarak praktis ideal kapasitor 100 nF ke pin VDD? [Jawaban: sedekat mungkin, umumnya ≤3 mm]. (2) Mengapa ferit bead dipasang khusus sebelum pin VDDA? [Jawaban: menyaring noise switching digital sebelum masuk ke rangkaian analog internal].</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuaikan nilai kapasitor beban kristal dengan spesifikasi CL di datasheet kristal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan aturan Bab 3, 9, dan 12 pada studi kasus 1. Menutup Bab 15 dengan audit DRC dan Gerber.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memberi grounding pendek pada kedua kapasitor beban kristal.</p>

  </details>

  <details>
  <summary><h3>E. Audit DRC, Hapus Dead Copper, dan Verifikasi Gerber Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Audit DRC, Hapus Dead Copper, dan Verifikasi Gerber Akhir</em> pada konteks Bab 15 (Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan menyeluruh DRC, penghapusan pulau tembaga mengambang, dan tinjauan Gerber viewer sebelum produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan DRC menghasilkan 0 error (dan tinjau manual setiap warning).</li>
    <li>Aktifkan opsi remove floating islands pada copper <em>pour</em> Top dan Bottom.</li>
    <li>Periksa siluet lapisan Top+Bottom untuk memastikan tidak ada jalur clock/daya memotong celah Bottom.</li>
    <li>Buka ZIP Gerber di viewer eksternal: cek outline, lubang bor, polaritas <em>silkscreen</em>, dan nama pin.</li>
    <li>Sumber: Prosedur rilis manufaktur PCB standar (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist pra-rilis 15 menit menghilangkan hampir semua kesalahan memalukan yang sering membuat prototipe pertama tidak dapat dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Audit DRC, Hapus Dead Copper, dan Verifikasi Gerber Akhir</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 1: Desain PCB 2 Lapis Mikrokontroler dan Sensor</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan visual lapisan <em>silkscreen</em> di viewer menangkap label `+` dan `-` pada terminal daya 12 V terbalik posisi — diperbaiki dalam 1 menit sebelum upload ke pabrik. Latihan: (1) Hal apa yang wajib diperiksa dengan mematikan semua layer kecuali Top dan Bottom GND? [Jawaban: kontinuitas arus balik di bawah jalur kritis]. (2) Mengapa menghapus <em>dead copper</em> penting sebelum ekspor? [Jawaban: menghindari elemen tembaga mengambang berpotensi antena parasitik].</p>

  <h4>Batas Cakupan</h4>
  <p>Simpan salinan file Gerber terverifikasi bersama nomor versi revisi (mis. `v1.0`).</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan gerbang kontrol kualitas Bab 6 dan Bab 8 pada proyek 2 lapis. Berlanjut ke studi kasus lebih kompleks: PCB 4 lapis pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim revisi baru dengan nama file sama persis tanpa penanda versi revisi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan contoh perancangan papan 4 lapis SIG–GND–PWR–SIG yang menggabungkan mikrokontroler dan regulator switching buck 24 V→5 V agar memenuhi target emisi EMI ketat.</p>


  <details>
  <summary><h3>A. Menentukan Stackup 4 Lapis SIG–GND–PWR–SIG</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Menentukan Stackup 4 Lapis SIG–GND–PWR–SIG</em> pada konteks Bab 16 (Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur ketebalan dielektrik tipis antara L1–L2 dan L3–L4 guna memaksimalkan peredaman medan dan kemudahan distribusi daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L1 (Top): komponen utama, jalur sinyal kritis, dan <em>hot loop</em> buck converter.</li>
    <li>L2 (Inner 1): <em>Ground Plane</em> solid 100% utuh tanpa satu pun potongan jalur.</li>
    <li>L3 (Inner 2): Power Plane terbagi rapi (24 V, 5 V, 3,3 V) dan rute minor non-kritis.</li>
    <li>L4 (Bottom): komponen pasif pendukung, test point, dan jalur sinyal sekunder.</li>
    <li>Sumber: Stackup EMC standar industri 4 lapis (prepreg tipis ~0,2 mm) (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga L2 seratus persen utuh memberi garansi bahwa seluruh komponen di L1 selalu memiliki jalur balik terdekat berimpedansi minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Menentukan Stackup 4 Lapis SIG–GND–PWR–SIG</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tebal papan 1,6 mm dengan prepreg 0,2 mm antara L1–L2 dan core 1,1 mm antara L2–L3, seluruh sinyal L1 terikat erat ke L2 sementara power plane L3 bebas didistribusikan ke setiap area beban tanpa bertabrakan. Latihan: (1) Lapisan mana yang dilarang keras dipotong jalur sinyal pada contoh stackup ini? [Jawaban: L2 <em>Ground Plane</em>]. (2) Keuntungan menempatkan 24 V, 5 V, dan 3,3 V sebagai bidang tembaga di L3? [Jawaban: menurunkan resistansi IR drop dan menyederhanakan rute daya ke banyak IC].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika banyak jalur berpindah ke L4, pertimbangkan menempatkan kapasitor <em>decoupling</em> dekat via perpindahan antar L2–L3.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teori stackup Bab 2 pada papan industri modern. Dilanjutkan ke layout super-rapat <em>hot loop</em> buck converter.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai L2 untuk merutekan jalur SPI panjang hanya karena ruang di L1 terasa agak penuh.</p>

  </details>

  <details>
  <summary><h3>B. Tata Letak Hot Loop Buck Converter 24 V → 5 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Tata Letak Hot Loop Buck Converter 24 V → 5 V</em> pada konteks Bab 16 (Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang area switcher 500 kHz–2 MHz dengan loop arus input sekecil mungkin dan node SW kompak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitor keramik input C_in (10 µF + 100 nF) ditempel tepat di antara pin VIN dan PGND IC buck di L1.</li>
    <li>Induktor daya diletakkan sedekat mungkin ke pin SW dengan area tembaga SW selebar arus namun sesingkat mungkin.</li>
    <li>Dioda Schottky (bila nonsynchronous) atau grounding MOSFET bawah terhubung pendek ke PGND.</li>
    <li>Gunakan susunan banyak via paralel (4–8 via 0,3 mm) untuk menghubungkan PGND IC dan kapasitor input ke L2.</li>
    <li>Sumber: Pedoman layout SMPS EMC produsen IC daya (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konverter buck, jalur balik berfrekuensi tinggi mengalir tajam di dalam area input (C_in → MOSFET → PGND → C_in), bukan di induktor keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Tata Letak Hot Loop Buck Converter 24 V → 5 V</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh C_in 100 nF berjarak 1,5 mm dari pin VIN/PGND serta menjatuhkan 6 via ground langsung di samping pad PGND membentuk luas <em>hot loop</em> di bawah 20 mm², sangat menekan ringing dan emisi harmonisa. Latihan: (1) Mengapa node SW tidak boleh dibuat melebar luas ke seluruh sudut papan? [Jawaban: menjadi antena medan listrik pemancar EMI]. (2) Mengapa pin PGND dihubungkan ke L2 memakai beberapa via paralel? [Jawaban: menurunkan induktansi perpindahan dan membuang panas IC].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan lupa menjaga jalur ground feedback (FB) tetap tenang dan jauh dari medan induktor.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan ilmu Bab 8 pada konverter daya switching nyata. Menuju pengelolaan <em>return current</em> pada jalur yang turun ke L4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan jalur sensor feedback melintas tepat di bawah inti magnetik induktor.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur Jalur Feedback, Analog, dan Return Via ke L4</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengatur Jalur Feedback, Analog, dan Return Via ke L4</em> pada konteks Bab 16 (Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan sinyal feedback sensitif terisolasi dari noise switching serta jalur L1→L4 memiliki jembatan arus balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil sinyal feedback tegangan keluaran SETELAH kapasitor output (di titik beban bersih), bukan dari kaki induktor.</li>
    <li>Letakkan resistor pembagi feedback tepat di samping pin FB IC (menjaga jalur impedansi tinggi FB sangat pendek).</li>
    <li>Bila sinyal digital cepat harus turun dari L1 ke L4, tempatkan 1 kapasitor 100 nF atau <em>stitching via</em> di dekat via transisi.</li>
    <li>Tinjau lebar jalur output daya 5 V/3 A menggunakan IPC-2221 (≈ 1,4 mm untuk 1 oz ΔT 10 °C luar, lebih lega bila <em>pour</em>).</li>
    <li>Sumber: Praktik tata letak SMPS dan integritas sinyal 4 lapis (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor pembagi FB diletakkan dekat pin IC memastikan jalur yang panjang justru adalah jalur keluaran DC berimpedansi rendah, bukan node input FB berimpedansi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengatur Jalur Feedback, Analog, dan Return Via ke L4</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil jejak sensing tegangan 5 V tepat dari terminal keluaran melewati L4 di bawah L3 menuju resistor divider di samping pin FB IC buck menghindari error regulasi akibat drop tegangan maupun gangguan medan SW. Latihan: (1) Di mana letak terbaik memasang resistor divider pin FB? [Jawaban: tepat di dekat pin FB IC buck]. (2) Mengapa sensing FB sebaiknya diambil sesudah kapasitor output? [Jawaban: mendapat sinyal tegangan lebih tenang dan akurat sesuai tegangan beban].</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa batas isolasi tegangan bila input melebihi 30 V sesuai Tabel 6-1 IPC-2221 (0,60 mm untuk 31–50 V B2).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan Bab 8–10 pada studi kasus 4 lapis. Dilanjutkan ke manajemen termal dan copper <em>pour</em> pembuang panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh resistor pembagi tegangan jauh dekat konektor keluaran lalu menarik jalur FB berimpedansi tinggi melintasi IC switcher.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Termal IC Daya dan Via Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Manajemen Termal IC Daya dan Via Termal</em> pada konteks Bab 16 (Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan exposed pad (EP) di bawah bodi IC regulator dan larik via termal ke <em>ground plane</em> untuk menurunkan suhu kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Exposed thermal pad di bawah IC QFN/HTSSOP disolder ke area tembaga luas yang terhubung ke L2 GND.</li>
    <li>Pasang larik via termal (thermal via array) berdiameter bor 0,25–0,3 mm dengan jarak pusat ~1,0–1,2 mm tepat di bawah EP.</li>
    <li>Tutup sisi bawah (L4) atau isi resin bila khawatir timah tersedot keluar saat oven reflow (tenting/mask plug sesuai saran fab).</li>
    <li>Tambahkan bidang tembaga tambahan di L1/L4 untuk membuang panas lewat konveksi udara.</li>
    <li>Sumber: Panduan desain thermal pad IC daya dan IPC-2221 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tembaga 1 oz tipis di atas papan hanya mampu menyebarkan panas terbatas jika tidak diberi 'tiang' via termal vertikal menuju lapisan <em>ground plane</em> dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Manajemen Termal IC Daya dan Via Termal</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 5 V/2 A pada efisiensi 88% membuang panas sekitar 1,36 W; array 9 buah via termal (3×3) ke L2 GND dan bidang tembaga 2 cm² di L4 membantu menjaga suhu junction jauh di bawah batas 125 °C. Latihan: (1) Apa fungsi utama array via termal di bawah exposed pad IC? [Jawaban: menyalurkan panas vertikal ke bidang tembaga lapisan dalam dan bawah]. (2) Risiko perakitan apa yang harus diwaspadai bila menaruh via terbuka tepat di pad pasta solder? [Jawaban: solder wicking (timah tersedot masuk lubang)].</p>

  <h4>Batas Cakupan</h4>
  <p>Hitung estimasi disipasi daya IC terlebih dahulu sebelum menentukan luas tembaga pendingin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan jangka panjang selain kelulusan EMI. Menutup Bab 16 dengan pemeriksaan pra-produksi khusus 4 lapis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder exposed pad IC daya tanpa satu pun via termal menuju bidang ground bawah.</p>

  </details>

  <details>
  <summary><h3>E. Pagar Via Tepi dan Review Akhir Papan 4 Lapis</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Pagar Via Tepi dan Review Akhir Papan 4 Lapis</em> pada konteks Bab 16 (Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan desain 4 lapis dengan <em>via fence</em> tepi papan, penghapusan <em>dead copper</em>, serta pengecekan keselarasan 4 berkas Gerber tembaga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan via stitching di sekeliling tepi papan setiap 8–10 mm yang mengikat tepi <em>ground plane</em>.</li>
    <li>Periksa apakah seluruh 4 berkas Gerber tembaga (L1, L2, L3, L4) sesuai urutan stackup pabrik.</li>
    <li>Pastikan tidak ada jalur L1/L4 melebihi tepi atau mengganggu <em>clearance</em> ke lubang baut.</li>
    <li>Sertakan label teks nomor revisi, tanggal, dan urutan lapisan di area tepi papan (fab drawing/notes).</li>
    <li>Sumber: Daftar periksa rilis manufaktur PCB 4 lapis EMC (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan urutan lapisan di berkas fab drawing mencegah pabrik salah menukar posisi lapisan dalam L2 dan L3 saat proses laminasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Pagar Via Tepi dan Review Akhir Papan 4 Lapis</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Studi Kasus 2: Desain PCB 4 Lapis dengan Buck Converter</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh angka `1`, `2`, `3`, `4` kecil berurutan di sudut tepi tiap lapisan tembaga memudahkan pemeriksaan visual cepat bahwa urutan tumpukan L1–L2–L3–L4 pada papan jadi sesuai rancangan. Latihan: (1) Apa guna angka penanda kecil 1–2–3–4 di sudut tepi tiap layer tembaga? [Jawaban: memastikan pabrik melaminasi urutan lapisan dalam secara benar]. (2) Seberapa rapat kira-kira jarak <em>via fence</em> tepi papan untuk aplikasi umum? [Jawaban: sekitar 5–10 mm].</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan kode warna kontras pada dokumen fab drawing agar mudah dibaca insinyur CAM pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan papan siap uji <em>pre-compliance</em> EMI. Berlanjut ke metode tinjauan desain sistematis (Design Review) pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan instruksi urutan lapisan saat mengekspor proyek 4 lapis ke pabrik baru.</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Daftar Periksa (Checklist) Tinjauan Desain PCB</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur tinjauan desain sistematis sebelum merilis Gerber — dibagi per kategori kelistrikan, termal, mekanik, DFM, dan EMI agar tidak ada cacat mahal lolos.</p>


  <details>
  <summary><h3>A. Checklist Kelistrikan, Skematik, dan Footprint</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Checklist Kelistrikan, Skematik, dan Footprint</em> pada konteks Bab 17 (Daftar Periksa (Checklist) Tinjauan Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kebenaran logika koneksi, kecocokan footprint 1:1, dan aturan polaritas sebelum memeriksa estetika jalur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan ERC skematik: 0 error, semua pin daya tersambung, tidak ada input mengambang.</li>
    <li>Cocokkan pinout seluruh IC, transistor, konektor, dan dioda terhadap datasheet produsen.</li>
    <li>Pastikan nilai kapasitor <em>decoupling</em> dan rating tegangan memiliki margin (umumnya ≥ 1,5–2× tegangan kerja).</li>
    <li>Cetak layout 1:1 untuk mengecek fisik komponen langka atau konektor mekanik.</li>
    <li>Sumber: Prosedur peer-review desain PCB standar industri (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan footprint atau pinout terbalik adalah kesalahan paling mahal karena papan tidak dapat dihidupkan sama sekali tanpa memotong jalur fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Checklist Kelistrikan, Skematik, dan Footprint</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Daftar Periksa (Checklist) Tinjauan Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengecekan silang daftar BOM dengan rating tegangan menemukan kapasitor filter 16 V terpasang pada rel 15 V (margin terlalu tipis); diganti ke 25 V atau 35 V sebelum produksi. Latihan: (1) Berapa margin praktis tegangan kerja kapasitor elektrolit/keramik yang aman? [Jawaban: minimal 1,5–2× tegangan kerja normal]. (2) Langkah fisik cepat memverifikasi konektor USB/jack? [Jawaban: tempelkan komponen asli di atas hasil cetak kertas 1:1].</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu libatkan rekan kedua (jika ada) untuk meninjau skematik secara segar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan fungsional total saat papan pertama menyala. Dilanjutkan ke checklist termal dan jarak aman IPC-2221.</p>

  <h4>Kesalahan umum</h4>
  <p>Terburu-buru mengekspor Gerber di malam hari tanpa tidur dan tanpa cek ulang daftar polaritas.</p>

  </details>

  <details>
  <summary><h3>B. Checklist Lebar Jalur, Arus, dan Jarak Aman IPC-2221</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Checklist Lebar Jalur, Arus, dan Jarak Aman IPC-2221</em> pada konteks Bab 17 (Daftar Periksa (Checklist) Tinjauan Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali bahwa seluruh jalur daya mematuhi batas arus/ΔT dan jalur tegangan tinggi memenuhi Tabel 6-1 IPC-2221.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ulang lebar jalur arus ≥ 0,5 A memakai rumus IPC-2221 (bedakan k luar 0,048 vs k dalam 0,024).</li>
    <li>Periksa IR drop pada jalur panjang daya utama serta kecukupan jumlah via daya paralel.</li>
    <li>Cek jarak aman tegangan puncak (khususnya input AC 230 V → puncak 325 V → B2 ≥ 2,50 mm atau lebih sesuai standar produk).</li>
    <li>Pastikan slot isolasi bebas tembaga, <em>silkscreen</em>, atau sekrup penghubung di seluruh lapisan.</li>
    <li>Sumber: IPC-2221 rumus lebar jalur dan Table 6-1 (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinjauan tegangan puncak dan batas arus tidak boleh disamaratakan; selalu pisahkan Net Class daya dan tegangan tinggi agar DRC membantu pengawasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Checklist Lebar Jalur, Arus, dan Jarak Aman IPC-2221</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Daftar Periksa (Checklist) Tinjauan Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada audit akhir papan 24 V/4 A, ditemukan satu segmen jalur keluar konektor yang menyempit menjadi 0,4 mm sepanjang 6 mm karena menghindari lubang baut — langsung diperlebar menjadi 2,2 mm untuk menghilangkan titik panas. Latihan: (1) Mengapa segmen sempit sepanjang 5 mm pada jalur 4 A tetap berbahaya? [Jawaban: menciptakan bottleneck panas lokal]. (2) Angka berapa yang dipakai di Tabel 6-1 untuk tegangan 230 V AC? [Jawaban: puncak ≈ 325 V, bukan 230 V RMS].</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk alat medis atau tersambung listrik jala-jala, lanjutkan tinjauan terhadap standar keselamatan resmi terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah bahaya terbakar, panas berlebih, dan busur api listrik. Menuju checklist EMI, <em>ground plane</em>, dan arus balik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan jalur dalam karena merasa lapisan luar sudah terlihat tebal.</p>

  </details>

  <details>
  <summary><h3>C. Checklist EMI, Ground Plane, dan Decoupling</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Checklist EMI, Ground Plane, dan Decoupling</em> pada konteks Bab 17 (Daftar Periksa (Checklist) Tinjauan Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kesiapan tata letak menghadapi gangguan elektromagnetik sebelum papan naik ke pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Ground plane</em> kontinu dan bebas dari <em>dead copper</em>/pulau mengambang.</li>
    <li>Tidak ada sinyal cepat, clock, atau SW node melintasi celah/slot di <em>ground plane</em>.</li>
    <li>Setiap IC aktif memiliki kapasitor <em>decoupling</em> 100 nF tepat di samping pasangan pin daya-ground.</li>
    <li>Konektor eksternal telah dilengkapi perlindungan ESD/TVS dan filter EMI di gerbang masuk.</li>
    <li>Semua jalur clock dan osilator pendek dengan ground tenang tepat di bawahnya.</li>
    <li>Sumber: Checklist review EMC papan sirkuit tercetak (<a href="https://www.pcbway.com/blog/PCB_Design_Layout/Why_Should_a_Decoupling_Capacitor_Be_Placed_Close_to_the_IC_c7de9a08.html">PCBWay <em>Decoupling</em> Capacitor Placement</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika lima butir di atas terpenuhi penuh, peluang papan lolos uji EMI atau mudah di-debug pada percobaan pertama meningkat sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Checklist EMI, Ground Plane, dan Decoupling</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Daftar Periksa (Checklist) Tinjauan Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Review 10 menit menangkap dua jalur PWM motor memotong celah tanah di bawah MCU dan satu kapasitor <em>decoupling</em> tertinggal di sisi bawah tanpa via ground — diperbaiki seketika sebelum pemesanan. Latihan: (1) Sebutkan 2 tanda bahaya EMI paling mudah dilihat di tampilan 2-layer? [Jawaban: sinyal melintasi celah <em>ground plane</em> dan kapasitor decoupling jauh dari IC]. (2) Mengapa semua filter port luar diletakkan di tepi konektor? [Jawaban: menghalau noise keluar/masuk sebelum menyebar ke papan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kebutuhan uji fisik di laboratorium bagi produk komersial bersertifikat.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kaidah inti Bab 7–14 dalam 5 butir tinjauan cepat. Dilanjutkan ke checklist DFM, <em>silkscreen</em>, dan berkas ekspor.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tampilan PCB yang rapi dan lurus sudah pasti rendah EMI.</p>

  </details>

  <details>
  <summary><h3>D. Checklist DFM, Silkscreen, dan Kelengkapan Berkas Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Checklist DFM, Silkscreen, dan Kelengkapan Berkas Manufaktur</em> pada konteks Bab 17 (Daftar Periksa (Checklist) Tinjauan Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan paket berkas ZIP manufaktur lengkap, bersih, dan siap diproses pabrik tanpa pertanyaan tertunda (engineering query).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek DRC 0 error, <em>solder mask</em> dam cukup di antara kaki IC rapat, tidak ada <em>silkscreen</em> menimpa pad terbuka.</li>
    <li>Buka seluruh file Gerber + Excellon drill file di Gerber viewer terpisah.</li>
    <li>Pastikan file outline tertutup rapat, ada label revisi/versi papan, tanda pin 1, dan polaritas dioda/kapasitor.</li>
    <li>Sertakan file BOM akurat (MPN/manufacturer part number) dan file centroid/pick-and-place bila memesan perakitan SMT.</li>
    <li>Sumber: Prosedur rilis berkas CAM/DFM manufaktur (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu engineering query dari pabrik PCB akibat celah outline terbuka atau format bor hilang dapat menunda pengiriman hingga berhari-hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Checklist DFM, Silkscreen, dan Kelengkapan Berkas Manufaktur</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Daftar Periksa (Checklist) Tinjauan Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket ZIP `PapanKontrol_v1.0_Gerber.zip` berisi tepat 8 berkas (GTL, GBL, GTS, GBS, GTO, GBO, GKO, DRL) yang semuanya sudah dibuka dan diverifikasi sejajar di viewer independen. Latihan: (1) Mengapa sebaiknya menyertakan kode MPN pada file BOM perakitan? [Jawaban: menghindari salah pasang varian komponen berbeda spesifikasi/pinout]. (2) Apa akibat <em>silkscreen</em> melintasi pad SMD? [Jawaban: mengganggu daya rekat timah solder].</p>

  <h4>Batas Cakupan</h4>
  <p>Periksa konvensi ekstensi file yang diminta pabrik pilihan Anda (beberapa fab memakai `.GBR`, yang lain `.GTL/.GBL`).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah penundaan produksi akibat kesalahan teknis ekspor file. Menutup buku dengan panduan pemecahan masalah dan alur revisi di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim paket file proyek CAD mentah ke pabrik alih-alih berkas Gerber terverifikasi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Metrik Evaluasi Kualitas Desain PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Ringkasan Metrik Evaluasi Kualitas Desain PCB</em> pada konteks Bab 17 (Daftar Periksa (Checklist) Tinjauan Desain PCB).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan cepat membandingkan kualitas desain v1.0 dan revisi v1.1 secara objektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur metrik desain: jumlah pelanggaran DRC (target: 0), jumlah via total, dan panjang rata-rata jalur kritis.</li>
    <li>Lacak persentase keutuhan <em>ground plane</em> (ideal mendekati 100% di L2 papan 4 lapis).</li>
    <li>Dokumentasikan jarak maksimum kapasitor <em>decoupling</em> ke pin VDD IC (target: &lt;3–5 mm).</li>
    <li>Simpan catatan hasil uji suhu/ripple/EMI prototipe untuk jadi pembanding di revisi berikutnya.</li>
    <li>Sumber: Praktik peningkatan berkelanjutan rekayasa perangkat keras (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik numerik membantu tim menghindari perdebatan selera pribadi saat menilai apakah tata letak baru benar-benar lebih baik dari tata letak lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Ringkasan Metrik Evaluasi Kualitas Desain PCB</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Daftar Periksa (Checklist) Tinjauan Desain PCB</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Revisi v1.1 memangkas jarak <em>decoupling</em> terjauh dari 11 mm ke 2,8 mm, menurunkan jumlah slot crossing dari 3 ke 0, dan mengurangi jumlah via 18%. Latihan: (1) Sebutkan 3 metrik sederhana yang bisa dibandingkan antara dua revisi layout [Jawaban: jarak decoupling terjauh, jumlah slot crossing ground, dan jumlah error DRC/via]. (2) Mengapa mencatat hasil pengujian v1.0 sangat penting? [Jawaban: menjadi tolok ukur objektif perbaikan revisi v1.1].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengejar pengurangan jumlah via berlebihan bila justru mengorbankan return via atau stitching ground.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi penutup terukur bagi proses review Bab 17. Menuju bab penutup: Pengujian Papan Pertama dan Iterasi Revisi (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan revisi besar tanpa mencatat alasan mengapa versi sebelumnya diperbaiki.</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menguraikan langkah aman menghidupkan prototipe PCB pertama (smoke test), teknik perbaikan cepat di meja kerja (<em>bodge wire</em>), serta penyusunan rencana revisi menuju produksi massal.</p>


  <details>
  <summary><h3>A. Inspeksi Visual dan Uji Hubung Singkat Sebelum Diberi Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Inspeksi Visual dan Uji Hubung Singkat Sebelum Diberi Daya</em> pada konteks Bab 18 (Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan awal tanpa listrik untuk mencegah kerusakan komponen akibat korsleting jembatan solder atau salah pasang polaritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa visual di bawah kaca pembesar/mikroskop: jembatan timah antar kaki IC, polaritas dioda/kapasitor, dan tanda pin 1.</li>
    <li>Ukur resistansi antara setiap rel daya (VCC/3,3 V/5 V/12 V) terhadap GND memakai multimeter mode ohm/kontinuitas.</li>
    <li>Pastikan tidak ada nilai mendekati 0 Ω (hubung singkat langsung) sebelum menyambung power supply.</li>
    <li>Bersihkan sisa flux berlebih bila berpotensi mengganggu inspeksi atau arus bocor tinggi.</li>
    <li>Sumber: Prosedur standar bring-up prototipe perangkat keras (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa hubung singkat dengan ohmmeter selama 60 detik dapat menyelamatkan seluruh IC mahal dari terbakar seketika pada detik pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Inspeksi Visual dan Uji Hubung Singkat Sebelum Diberi Daya</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum memberi daya 24 V pada prototipe baru, ohmmeter menunjukkan 0,4 Ω antara rel 3,3 V dan GND; inspeksi cepat menemukan satu jembatan timah kecil di kaki 11–12 MCU yang langsung dibersihkan dalam 30 detik. Latihan: (1) Apa arti pembacaan ohmmeter yang sempat rendah lalu merangkak naik saat mengukur rel daya ke GND? [Jawaban: proses pengisian kapasitor bulk/<em>decoupling</em> — normal bukan hubung singkat]. (2) Komponen apa yang paling wajib diperiksa arahnya sebelum power-on? [Jawaban: IC pin 1, dioda, dan kapasitor elektrolit/tantalum].</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa rel inti prosesor berdaya besar memiliki resistansi alami sangat rendah (beberapa ohm), jadi bandingkan terhadap catatan datasheet.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur keselamatan wajib sebelum menyalakan PCB baru. Dilanjutkan ke prosedur penyalaan berbatas arus.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencolok adaptor daya berarus besar 5 A tanpa memeriksa kontinuitas dan tanpa pembatas arus.</p>

  </details>

  <details>
  <summary><h3>B. Penyalaan Pertama Menggunakan Power Supply Pembatas Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Penyalaan Pertama Menggunakan Power Supply Pembatas Arus</em> pada konteks Bab 18 (Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghidupkan papan baru secara bertahap dengan lab bench power supply ber-current limit guna mendeteksi masalah panas lebih dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Atur tegangan sesuai desain, lalu setel pembatas arus (current limit) rendah sedikit di atas arus diam perkiraan (mis. 50–150 mA).</li>
    <li>Nyalakan daya sambil memantau arus: bila langsung mentok di batas arus dan tegangan drop, segera matikan dan cari sumber panas.</li>
    <li>Periksa tegangan semua rel daya (12 V, 5 V, 3,3 V, VREF) satu per satu dan ukur ripple kasar dengan osiloskop.</li>
    <li>Raba singkat atau pindai dengan kamera termal apakah ada komponen panas tidak wajar.</li>
    <li>Sumber: Praktik aman bring-up papan elektronika (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembatas arus bekerja sebagai sekering elektronik cepat yang mencegah jalur tembaga terbakar atau IC meletup saat ada cacat perakitan tak terduga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Penyalaan Pertama Menggunakan Power Supply Pembatas Arus</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat papan dinyalakan di 5 V dengan batas 100 mA, arus tertahan di 100 mA dan tegangan turun ke 1,2 V; kamera termal langsung menyorot satu kapasitor tantalum yang terpasang terbalik. Latihan: (1) Mengapa tidak disarankan langsung memakai baterai Li-Ion penuh untuk uji pertama? [Jawaban: baterai mampu memasok arus hubung singkat puluhan ampere seketika]. (2) Apa tanda positif saat uji tegangan rel daya pertama? [Jawaban: arus diam sesuai perkiraan dan seluruh tegangan rel stabil pada nilai nominalnya].</p>

  <h4>Batas Cakupan</h4>
  <p>Naikkan batas arus bertahap saat mulai menguji beban penuh seperti motor atau pemancar radio.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi langkah aman subbab A saat arus mulai mengalir. Menuju teknik modifikasi cepat di papan prototipe.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas arus power supply karena merasa 'papan tidak mau menyala' tanpa mencari tahu ke mana arus berlebih mengalir.</p>

  </details>

  <details>
  <summary><h3>C. Teknik Modifikasi Darurat: Potong Jalur dan Bodge Wire</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Teknik Modifikasi Darurat: Potong Jalur dan Bodge Wire</em> pada konteks Bab 18 (Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan perbaikan sementara yang rapi pada PCB fisik bila ditemukan kekeliruan sambungan atau kebutuhan uji filter baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potong jalur salah dengan pisau presisi tajam, lalu pastikan terputus total dengan ohmmeter.</li>
    <li>Gunakan kawat enamel tipis (30–34 AWG) untuk menjembatani koneksi baru (<em>bodge wire</em>) dengan rute sependek mungkin.</li>
    <li>Tempel dan amankan kawat dengan sedikit lem UV/kapton tape agar tidak tertarik dan merobek pad tembaga.</li>
    <li>Segera catat dan tandai setiap kawat modifikasi di berkas skematik revisi berikutnya.</li>
    <li>Sumber: Praktik rework prototipe perangkat keras (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Bodge wire</em> yang rapi memungkinkan pengujian fitur perangkat lunak dan sertifikasi awal terus maju sambil menunggu pabrik mencetak PCB revisi berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Teknik Modifikasi Darurat: Potong Jalur dan Bodge Wire</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pin TX dan RX konektor UART tidak sengaja tertukar; dua sayatan kecil diikuti dua kawat enamel 30 AWG sepanjang 8 mm yang direkatkan pita kapton memungkinkan firmware langsung diuji penuh hari itu juga. Latihan: (1) Jenis pita apa yang cocok menahan <em>bodge wire</em> agar tidak lepas atau tergores? [Jawaban: pita kapton tahan panas]. (2) Langkah wajib setelah memotong jalur tembaga dengan pisau? [Jawaban: verifikasi terputus total memakai ohmmeter].</p>

  <h4>Batas Cakupan</h4>
  <p>Modifikasi <em>bodge wire</em> panjang tidak disarankan dipakai untuk jalur clock berkecepatan tinggi atau arus daya besar tanpa penguatan khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat waktu agar pengujian fungsional tetap berjalan sebelum mencetak revisi baru. Dilanjutkan ke penyusunan daftar perbaikan revisi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>bodge wire</em> menjuntai tanpa perekat hingga tersenggol probe dan mencabut pad kaki IC.</p>

  </details>

  <details>
  <summary><h3>D. Mengelola Log Bug Perangkat Keras dan Rencana Revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Mengelola Log Bug Perangkat Keras dan Rencana Revisi</em> pada konteks Bab 18 (Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat seluruh temuan uji fisik dalam satu daftar terprioritas (kritis, penting, kosmetik) untuk eksekusi revisi berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan temuan: Kritis (mengganggu fungsi/keselamatan/EMI), Penting (mempermudah perakitan/suhu), Kosmetik (<em>silkscreen</em>).</li>
    <li>Tautkan setiap item log dengan foto bukti, lokasi komponen (mis. R12, U3), dan solusi pasti.</li>
    <li>Perbarui skematik terlebih dahulu, baru sinkronkan ke PCB (hindari mengubah layout diam-diam tanpa mengubah skematik).</li>
    <li>Naikkan nomor versi revisi (v1.0 → v1.1) di nama file maupun teks tembaga/<em>silkscreen</em> papan.</li>
    <li>Sumber: Manajemen konfigurasi siklus hidup produk perangkat keras (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C Generic Standard on Printed Board Design</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga skematik dan PCB selalu sinkron (forward/backward annotation) mencegah kesalahan lama muncul kembali di proyek turunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Mengelola Log Bug Perangkat Keras dan Rencana Revisi</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 9 temuan di v1.0 (2 kritis seperti pertukaran pin TX/RX dan filter input EMI, 4 penting, 3 kosmetik), seluruh 9 item diselesaikan sekaligus dalam satu siklus revisi v1.1 agar hemat biaya pemesanan ulang. Latihan: (1) Mengapa tidak boleh mengubah koneksi di layout PCB tanpa memperbarui skematik? [Jawaban: menyebabkan ketidaksinkronan dan memunculkan bug baru pada update berikutnya]. (2) Di mana saja nomor versi revisi sebaiknya diperbarui? [Jawaban: nama file proyek/Gerber, skematik, dan teks <em>silkscreen</em> pada PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Tunggu seluruh pengujian utama v1.0 selesai sebelum memesan papan v1.1 agar tidak keluar biaya kirim berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin tidak ada satu pun masalah v1.0 yang terlewat saat mendesain v1.1. Menutup Buku 35 dengan transisi ke tahap produksi dan topik lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memesan revisi papan baru setiap kali menemukan satu bug kecil sebelum menyelesaikan uji blok lainnya.</p>

  </details>

  <details>
  <summary><h3>E. Menuju Produksi Massal dan Jembatan ke Topik Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus bahasan subbab ini mencakup penerapan teknis <em>Menuju Produksi Massal dan Jembatan ke Topik Lanjutan</em> pada konteks Bab 18 (Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan pencapaian pembaca di seluruh buku serta mengarahkan langkah belajar lanjutan ke simulasi <em>high-speed</em> PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkuman perjalanan belajar: stackup & DFM → lebar jalur & <em>clearance</em> IPC-2221 → <em>ground plane</em> & arus balik → <em>decoupling</em> → EMI/EMC → bring-up.</li>
    <li>Langkah menuju produksi massal: pembuatan panelisasi V-score/mouse-bites, test jig pogo-pin, dan dokumen inspeksi QA.</li>
    <li>Batas lanjutan: saat desain mulai melewati 100 MHz (DDR, PCIe, USB 3.x, RF GHz), gunakan simulasi impedansi terkendali dan field solver 3D.</li>
    <li>Rujukan lanjutan: Buku 27 (Simulasi PCB, rumpun Simulasi Rangkaian dan Komputasi Elektromagnetik).</li>
    <li>Sumber: IPC-2221, FCC Part 15 Subpart B, dan praktik manufaktur skala produksi (<a href="https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-pcb-trace-width">IPC-2221B/C §6.2 &amp; Kalkulator Lebar Jalur DigiKey</a>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain PCB yang baik menyatukan logika rangkaian, fisika medan elektromagnetik, dan kenyamanan manufaktur ke dalam satu papan yang tenang, dingin, dan andal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan parameter masukan dan batas desain yang berlaku pada <em>Menuju Produksi Massal dan Jembatan ke Topik Lanjutan</em> (rujuk nilai serta notasi utama pada bagian Definisi &amp; notasi).</li><li>Lakukan perhitungan atau peninjauan tata letak terhadap geometri kritis di papan pada konteks <em>Bring-Up Papan Pertama, Troubleshooting, dan Iterasi Revisi</em>, termasuk toleransi manufaktur dan kondisi beban terburuk.</li><li>Terapkan aturan desain pada <em>design rule check</em> (DRC) alat CAD PCB dan periksa jalur arus balik serta jarak isolasi terhadap simpul sensitif di sekitarnya.</li><li>Verifikasi kewajaran angka akhir dengan mencocokkan terhadap contoh kasus kerja di bawah dan pastikan tidak ada pelanggaran batas standar sebelum mengunci berkas Gerber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan yang lolos seluruh prinsip buku ini pada versi v1.1 siap dipanelisasi 4×4 untuk perakitan SMT otomatis tanpa perlu mengubah jalur inti daya maupun tata letak EMI-nya. Latihan: (1) Sebutkan 2 kebutuhan tambahan saat beralih dari prototipe tunggal ke produksi massal ratusan unit [Jawaban: panelisasi papan dan test fixture/pogo-pin pengujian]. (2) Ke buku mana pembaca sebaiknya melangkah bila mulai merancang sinyal di atas 100 MHz? [Jawaban: Buku 27 Simulasi PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Topik simulasi full-wave 3D dan <em>high-speed</em> &gt;100 MHz dibahas mendalam pada Buku 27.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup komprehensif Buku 35 sesuai Batas Cakupan awal. Buku 35 tuntas — siap diproduksi menjadi naskah e-book lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menangani desain frekuensi GHz hanya dengan menebak lebar jalur tanpa simulasi impedansi terkendali dan stackup terukur.</p>

  </details>

</details>

