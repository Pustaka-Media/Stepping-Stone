<h1>Rele Diferensial dan Restricted Earth Fault (REF)</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 02. Instalasi, Proteksi, dan Keselamatan Listrik · Rumpun Sistem Proteksi dan Relai · Buku 44 (<code>Blueprint Buku 44.md</code>).</p>

<p><strong>Tujuan Buku:</strong> Menyediakan cetak biru struktur buku teknis yang komprehensif dan berbasis standar internasional untuk merancang, menghitung setting, memilih CT, menguji injeksi sekunder/primer, dan menganalisis rekaman gangguan rele diferensial (87T/87G/87M) serta Restricted Earth Fault (64REF/87N) pada transformator daya dan generator.</p>

<p><strong>Audiens &amp; Prasyarat:</strong> Mahasiswa teknik elektro, insinyur proteksi gardu induk/pembangkit, dan praktisi komisioning sistem tenaga yang memahami dasar rangkaian arus bolak-balik tiga fasa, grup vektor transformator, dan prinsip kerja trafo arus (CT).</p>

<p><strong>Batas Cakupan:</strong> REF protection; high-impedance vs low-impedance; stability untuk external fault; aplikasi di transformator dan generator. TIDAK membahas differential busbar (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Sumber Acuan Utama:</strong></p>
<ul>
  <li>IEEE Std C37.91-2021, <em>IEEE Guide for Protecting Power Transformers</em>.</li>
  <li>IEC 60255-187-1:2021, <em>Measuring relays and protection equipment — Part 187-1: Functional requirements for differential protection</em>.</li>
  <li>IEEE Std C37.102-2006, <em>IEEE Guide for AC Generator Protection</em>.</li>
  <li>IEEE Std C37.96-2012, <em>IEEE Guide for AC Motor Protection</em>.</li>
  <li>IEEE Std C37.2-2022, <em>IEEE Standard for Electrical Power System Device Function Numbers, Acronyms, and Contact Designations</em>.</li>
  <li>IEEE Std C37.110-2007, <em>IEEE Guide for the Application of Current Transformers Used for Protective Relaying Purposes</em>.</li>
  <li>IEEE Std C37.111-2013, <em>Common Format for Transient Data Exchange (COMTRADE) for Power Systems</em>.</li>
  <li>IEEE Std C57.13-2016, <em>IEEE Standard Requirements for Instrument Transformers</em>.</li>
  <li>IEC 61869-2:2012, <em>Instrument transformers — Part 2: Additional requirements for current transformers</em>.</li>
  <li>IEC 60076-1, <em>Power transformers — Part 1: General</em>.</li>
  <li>IEC 60255-27:2013, <em>Measuring relays and protection equipment — Product safety requirements</em>.</li>
  <li>EN 50216-2:2002, <em>Gas and oil actuated relay for liquid immersed transformers</em>.</li>
  <li>NERC PRC-004, <em>Protection System Misoperation Identification and Correction</em>.</li>
  <li>SPLN T5.002-1 &amp; Praktik Standar Proteksi PLN; PUIL 2020 (Persyaratan Umum Instalasi Listrik).</li>
  <li>Blackburn, J. L. &amp; Domin, T. J. (2014), <em>Protective Relaying: Principles and Applications</em>, Edisi ke-4, CRC Press.</li>
  <li>Ziegler, G. (2011), <em>Numerical Differential Protection: Principles and Applications</em>, Publicis Publishing.</li>
  <li>CIGRE Technical Brochure 463 (2011) &amp; Technical Brochure 771 (2019).</li>
  <li>Tiza Group, <em>Restricted Earth Fault Protection (87N/64REF) Guide</em> (https://tizagrp.com/en/guides/restricted-earth-fault-protection-87n-64ref/).</li>
</ul>

<h2>Daftar Bab Buku 44</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Proteksi Diferensial (ANSI 87) dan Zona Lindung Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prinsip hukum arus Kirchhoff (KCL) sebagai dasar proteksi diferensial serta batas cakupan selektivitas mutlak antara lokasi trafo arus (CT).</p>
  <details>
  <summary><h3>A. Prinsip Hukum Arus Kirchhoff pada Zona Proteksi Diferensial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan arus diferensial dan arus penahan (restraint/bias) dari arus masuk dan keluar suatu zona peralatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proteksi diferensial bekerja berdasarkan Hukum Arus Kirchhoff (KCL): pada kondisi operasi normal atau gangguan di luar zona, jumlah vektor arus masuk dan keluar sama dengan nol (ΣI = 0). (Sumber: IEEE Std C37.91-2021, Klausul 4.2)</li>
    <li>Ketika terjadi gangguan di dalam zona antara batas CT, selisih arus I_diff = |I_1 + I_2| melonjak tajam dan memicu trip instan tanpa perlu koordinasi waktu bertingkat. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Proteksi diferensial termasuk proteksi unit (unit protection) karena selektivitasnya ditentukan secara tegas oleh posisi fisik CT pembatas zona. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_diff = arus diferensial/operasi (A atau p.u.); I_bias / I_rest = arus penahan/bias (A atau p.u.).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_diff = |I_1 + I_2|; I_rest = (|I_1| + |I_2|) / 2 (konvensi polaritas arus menuju zona positif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kondisi beban normal seimbang, arus masuk I_1 = 400∠0° A dan arus keluar I_2 = 400∠180° A (dalam per-unit primer). Maka I_diff = |400 − 400| = 0 A dan I_rest = (400 + 400)/2 = 400 A. Saat gangguan internal dengan suplai dua sisi I_1 = 3.000∠0° A dan I_2 = 1.500∠0° A, I_diff = 4.500 A sehingga rele trip instan. Latihan: Hitung I_diff dan I_rest jika I_1 = 620∠0° A dan I_2 = 595∠180° A akibat kesalahan rasio CT.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep umum diferensial transformator/generator; TIDAK membahas differential busbar (87B) yang belum dialokasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi karakteristik persentase diferensial (87T/87G) dan REF (64REF/87N) sepanjang Buku 44.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konvensi polaritas CT (masuk vs keluar) sehingga rele justru menghasilkan I_diff = 2·I_load pada kondisi beban normal.</p>
  </details>
  <details>
  <summary><h3>B. Keterbatasan Rele Diferensial Sederhana dan Kebutuhan Karakteristik Bias</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan sumber arus selisih palsu (spill current) yang memaksa digunakannya karakteristik persentase bias (percentage differential).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di dunia nyata, ketidaksempurnaan CT (galat rasio, saturasi transien), perbedaan tap OLTC transformator, serta arus magnetisasi menciptakan arus selisih palsu (spill current) meski tanpa gangguan internal. (Sumber: IEEE Std C37.91-2021, Klausul 4.3)</li>
    <li>Jika rele hanya memakai ambang arus tetap (unbiased), setelan harus dinaikkan sangat tinggi sehingga kehilangan kepekaan terhadap gangguan berarus kecil. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Karakteristik bias (percentage differential) menaikkan ambang pickup secara proporsional terhadap besar arus tembus (I_rest) agar rele tetap peka pada beban rendah namun stabil saat gangguan eksternal besar. (Sumber: Ziegler, G., 2011, Numerical Distance Protection / Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spill current = arus selisih palsu pada kondisi normal atau through-fault (A); Slope k = kemiringan kurva bias (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat operasi dasar: I_diff > I_pickup,min DAN I_diff > k · I_rest.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator memiliki rasio CT tidak cocok sebesar 4% dan variasi tap OLTC ±10%. Pada arus tembus eksternal 6 p.u., spill current akibat perbedaan tap dan galat CT dapat mencapai 14% × 6 = 0,84 p.u. Dengan slope k = 30%, ambang operasi pada I_rest = 6 p.u. adalah 0,30 × 6 = 1,80 p.u. sehingga rele aman menahan trip. Latihan: Evaluasi apakah slope 15% cukup aman untuk skenario arus tembus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan kurva multi-slope pabrikan spesifik (dibahas di Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan kemunculan dua jenis REF: high-impedance dan low-impedance pada Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang minimum I_pickup terlampau rendah (< 10% pada 87T) tanpa memperhitungkan rentang tap OLTC transformator.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa 87T Tidak Selalu Peka terhadap Gangguan Tanah Dekat Netral</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penurunan drastis arus gangguan terminal luar ketika hubung singkat fasa-tanah terjadi di dekat titik bintang netral transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada belitan terhubung bintang yang dibumikan melalui impedansi (NGR/NER), tegangan yang mendorong arus gangguan tanah sebanding dengan fraksi posisi gangguan x dari titik netral (V_f = x · V_ph). (Sumber: IEEE Std C37.91-2021, Klausul 4.7)</li>
    <li>Ketika gangguan terjadi di x = 10% dari netral, arus gangguan di dalam belitan turun ke 10% dari nilai penuh, sementara arus yang terlihat di sisi primer HV tereduksi lagi oleh faktor transformasi x menjadi x² = 1%!. (Sumber: Tiza Group, Restricted Earth Fault Protection 87N/64REF Guide)</li>
    <li>Karena arus selisih HV hanya 1% jauh di bawah pickup 87T (umumnya 20%–30%), proteksi REF (64REF/87N) wajib ditambahkan untuk melindungi bagian belitan dekat netral. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x = posisi fraksional gangguan diukur dari titik netral (0 s.d. 1); NGR = Neutral Grounding Resistor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk belitan bintang ber-NGR: arus gangguan sisi sekunder I_f ≈ (x · V_ph) / R_NGR; arus tercermin di sisi primer (dalam p.u.) I_f,pri ≈ x · I_f ≈ x² · (V_ph / R_NGR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator 150/20 kV, 60 MVA memiliki NGR 40 Ω di sisi netral 20 kV (V_ph = 11.547 V, I_NGR,max = 288,7 A). Apabila gangguan tanah terjadi pada x = 10% dari netral, arus netral I_f ≈ 28,9 A, tetapi arus yang tampak di sisi primer HV hanya 0,10 × 28,9 × (20/150) ≈ 0,38 A (sekitar 0,17% arus nominal HV!). Rele 87T tidak mampu melihatnya, sedangkan 64REF sangat peka menangkapnya. Latihan: Hitung persentase belitan yang terlindungi oleh 64REF berambang pickup 10% × I_NGR,max.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas belitan segitiga (delta) yang tidak memiliki titik netral untuk REF tradisional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama seluruh bagian Restricted Earth Fault (Bab 8–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan rele diferensial 87T sendirian pada transformator ber-pentanahan resistansi (NGR) sehingga 40%–60% belitan bawah dekat netral tidak terlindungi.</p>
  </details>
  <details>
  <summary><h3>D. Definisi Standar ANSI/IEC: 87T, 87G, 87N, dan 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penomoran kode perangkat proteksi diferensial dan gangguan tanah terbatas sesuai IEEE C37.2 dan IEC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode ANSI 87T merujuk pada proteksi diferensial transformator daya, sedangkan ANSI 87G merujuk pada proteksi diferensial stator generator. (Sumber: IEEE Std C37.2-2022)</li>
    <li>Proteksi Restricted Earth Fault (REF) dikenal dengan dua kode umum di industri: ANSI 64REF (berbasis tegangan/impedansi tinggi) dan ANSI 87N (diferensial arus netral berimpedansi rendah). (Sumber: Tiza Group Guide 87N/64REF; IEC 60255-187-1:2021)</li>
    <li>Berbeda dari proteksi Standby Earth Fault (51N/51G) yang berwaktu tunda dan tidak selektif batas zona, REF bersifat instan dan hanya aktif untuk gangguan tanah di dalam zona antara CT fasa dan CT netral. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87T = Transformer Differential; 87G = Generator Differential; 64REF/87N = Restricted Earth Fault; 51G = Standby Earth Fault.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan identifikasi zona: jika batas CT hanya melingkupi belitan bintang dan terminal CT netral NGR → kode 64REF/87N; jika melingkupi seluruh trafo HV-LV → kode 87T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel proteksi transformator 150/20 kV memuat satu IED Utama 87T yang turut mengintegrasikan fungsi 87N low-impedance untuk sisi 150 kV dan sisi 20 kV, ditambah rele cadangan 51G berwaktu tunda 1,2 s pada jalur NGR. Latihan: Apa perbedaan waktu operasi utama antara 87N dan 51G saat terjadi flashover di sisi 20 kV dekat bushing trafo?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode 87L (diferensial saluran transmisi) maupun 87B (diferensial busbar).</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan istilah teknis di seluruh bab Buku 44.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua proteksi arus tanah trafo sebagai 'REF' padahal relay 51N/51G tidak memiliki batasan zona CT fasa.</p>
  </details>
  <details>
  <summary><h3>E. Standar Internasional Acuan: IEEE C37.91, C37.102, dan IEC 60255-187</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan dokumen standar primer yang mengatur perancangan, penyetelan, dan pengujian proteksi diferensial serta REF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEEE Std C37.91-2021 menetapkan panduan komprehensif aplikasi rele diferensial transformator, kompensasi vektor, penahanan harmonik inrush, dan REF. (Sumber: IEEE Std C37.91-2021)</li>
    <li>IEEE Std C37.102-2006 mengatur persyaratan khusus proteksi diferensial stator generator (87G) dan karakteristik pembumian impedansi tinggi. (Sumber: IEEE Std C37.102-2006)</li>
    <li>IEC 60255-187-1:2021 menetapkan persyaratan fungsional dan pengujian kinerja akurasi rele diferensial biased untuk motor, generator, dan transformator. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEEE C37.110 = panduan aplikasi CT untuk proteksi diferensial dan REF (mencegah saturasi asimetris).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan standar referensi: trafo daya → IEEE C37.91 & IEC 60255-187-1; generator → IEEE C37.102; kelas CT PX/5P → IEC 61869-2 & IEEE C37.110.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika merancang spesifikasi CT untuk rele REF impedansi tinggi 150 kV, insinyur mengacu pada IEC 61869-2 kelas PX (spesifikasi tegangan jenuh lutut V_k dan resistansi belitan R_ct) serta metode perhitungan kestabilan IEEE C37.91. Latihan: Standar mana yang menjadi acuan utama ketika memverifikasi toleransi kurva slope rele diferensial numerik 87T?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengujian pabrik transformator tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan normatif bagi seluruh perhitungan teknis Bab 2–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kelas CT pengukuran (0,5 / 0,2S) untuk aplikasi proteksi diferensial atau REF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Trafo Arus (CT) untuk Proteksi Diferensial dan REF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan kelas CT, perhitungan tegangan jenuh lutut (knee-point voltage V_k), ketidakcocokan rasio, dan pengaruh beban sekunder terhadap kestabilan through-fault.</p>
  <details>
  <summary><h3>A. Karakteristik Kurva Magnetisasi dan Tegangan Jenuh Lutut (V_k)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan definisi tegangan lutut IEC/IEEE pada kurva eksitasi CT dan pentingnya keseragaman CT pada zona diferensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tegangan lutut (knee-point voltage V_k) menurut IEC 61869-2 adalah tegangan sinusoid pada belitan sekunder saat kenaikan tegangan 10% menyebabkan kenaikan arus eksitasi 50%. (Sumber: IEC 61869-2:2012)</li>
    <li>Untuk aplikasi REF impedansi tinggi (64REF), semua CT fasa dan CT netral wajib memiliki rasio identik, kelas PX/TPX, serta kurva magnetisasi dan R_ct yang seragam. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Ketidaksamaan rasio atau beban kabel sekunder yang jauh berbeda dapat membuat satu CT jenuh lebih awal saat through-fault sehingga menghasilkan arus diferensial palsu. (Sumber: IEEE Std C37.110-2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_k = knee-point voltage (V); I_mag = arus eksitasi magnetisasi CT pada tegangan tertentu (mA atau A); R_ct = resistansi belitan sekunder CT (Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi operasi di bawah V_k, arus eksitasi I_mag sangat kecil sehingga rasio arus primer-sekunder tetap linier akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: CT proteksi REF kelas PX 1.200/1 A memiliki spesifikasi V_k ≥ 450 V, R_ct ≤ 4,2 Ω, dan I_mag ≤ 30 mA pada tegangan 225 V. Arus eksitasi yang sangat rendah ini menjaga sensitivitas deteksi gangguan tanah dekat netral tetap tinggi. Latihan: Apa dampak apabila CT fasa memiliki V_k = 500 V tetapi CT netral hanya memiliki V_k = 180 V pada sistem REF high-impedance?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat teknis aplikasi proteksi diferensial/REF; tidak membahas proses penggulungan inti baja silikon.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat perhitungan resistor penstabil REF pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur CT inti 1 A dan 5 A atau berbeda kelas (misal 5P10 di HV dan 5P20 di LV) pada satu skema REF impedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Tegangan Jenuh CT untuk Kestabilan Through-Fault</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai tegangan sekunder maksimum V_s saat satu CT jenuh penuh pada gangguan eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi konservatif perancangan REF impedansi tinggi adalah ketika gangguan eksternal maksimum terjadi, salah satu CT fasa mengalami saturasi penuh (Z_m = 0) sementara CT lainnya bekerja ideal. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Pada kondisi tersebut, seluruh arus gangguan mengalir melewati loop kabel sekunder menuju CT yang jenuh sehingga menimbulkan tegangan puncak melintasi terminal rele V_s = I_f,sec · (R_ct + 2 · R_lead). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Agar rele stabil dan tidak salah trip saat through-fault, nilai V_k seluruh CT wajib minimal dua kali tegangan setting rele (V_k ≥ 2 · V_set). (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_f,sec = arus gangguan eksternal maksimum dalam nilai sekunder (A); R_lead = resistansi satu arah kabel sekunder dari CT terjauh (Ω); V_s = tegangan stabilisasi (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V_s = I_f,sec · (R_ct + K_w · R_lead), dengan K_w = 2 untuk gangguan fasa-tanah (lintasan bolak-balik fasa & netral) atau K_w = 1 untuk gangguan 3-fasa simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan eksternal maksimum menghasilkan I_f,pri = 12 kA pada CT 1.200/1 A (I_f,sec = 10 A). Jika R_ct = 3,5 Ω dan resistansi kabel satu arah R_lead = 1,2 Ω, maka tegangan stabilisasi untuk gangguan fasa-tanah adalah V_s = 10 × (3,5 + 2 × 1,2) = 59 V. Tegangan lutut CT yang dibutuhkan minimal V_k ≥ 2 × 59 = 118 V (biasanya dipilih ≥ 250–300 V untuk margin komponen DC). Latihan: Hitung V_s jika panjang kabel diperpanjang dua kali sehingga R_lead = 2,4 Ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan tahanan DC murni (resistif) untuk loop sekunder sesuai praktik standar desain proteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan parameter tegangan V_s yang langsung dipakai menentukan nilai resistor penstabil R_stab di Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan R_lead satu arah saja (lupa faktor 2 untuk jalur balik) saat menghitung tegangan stabilisasi gangguan fasa-tanah.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Beban Sekunder (Burden) dan Pemilihan Sekunder 1 A vs 5 A</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rugi daya I²R kabel sekunder pada sistem CT 1 A dan 5 A di gardu induk berjarak jauh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi daya kabel sekunder sebanding dengan kuadrat arus nominal sehingga sistem 5 A menghasilkan rugi kabel 25 kali lebih tinggi dibandingkan sistem 1 A pada penampang kabel sama. (Sumber: IEEE Std C57.13-2016)</li>
    <li>Beban kabel yang tinggi mempercepat saturasi CT saat arus gangguan besar dan menurunkan batas stabilitas rele diferensial maupun REF. (Sumber: IEC 61869-2:2012)</li>
    <li>Pada gardu induk tegangan tinggi (150 kV dan 500 kV) dengan jarak switchyard ke ruang rele 80–200 m, sistem CT sekunder 1 A menjadi standar pilihan utama. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_lead = beban kabel sekunder (VA); ρ = resistivitas tembaga (~0,0178 Ω·mm²/m); L = panjang kabel satu arah (m); A = luas penampang (mm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_lead = (ρ · L) / A; S_lead = I_n² · (2 · R_lead).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel tembaga 4 mm² sepanjang 120 m memiliki R_lead = (0,0178 × 120) / 4 = 0,534 Ω. Untuk sistem 1 A, beban loop = 1² × 1,068 = 1,07 VA. Untuk sistem 5 A, beban loop melonjak menjadi 5² × 1,068 = 26,7 VA (hampir menghabiskan kapasitas CT 30 VA sebelum ditambah beban rele). Latihan: Hitung beban loop VA jika kabel diganti menjadi 2,5 mm² pada jarak 120 m untuk sistem 1 A dan 5 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode perhitungan impedansi impedans CT pada jaringan tegangan rendah 400 V.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan desain gardu dengan syarat tegangan stabilitas Subbab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kabel berpenampang kecil (1,5 mm²) untuk rangkaian CT 5 A pada jarak lebih dari 50 meter.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakcocokan Rasio CT (CT Ratio Mismatch) pada Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor koreksi rasio pada rele diferensial numerik 87T ketika rasio CT HV dan LV tidak persis sesuai rasio tegangan trafo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio CT standar di pasaran (misal 400/1, 600/1, 2.000/1) jarang menghasilkan perbandingan arus sekunder yang persis sama antara sisi HV dan LV transformator. (Sumber: IEEE Std C37.91-2021, Klausul 4.3.1)</li>
    <li>Pada rele diferensial elektromekanis lama, ketidakcocokan ini dikompensasi memakai tap mismatch mekanis atau auxiliary matching CT (interposing CT). (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Rele diferensial numerik modern mengompensasi rasio secara perangkat lunak melalui normalisasi arus terhadap arus nominal transformator I_nom = S_rated / (√3 · V_rated). (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_nom,HV / LV = arus nominal primer sisi HV dan LV (A); Mismatch factor = faktor penyetaraan amplitudo per-unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_pu(sisi) = I_sec(sisi) × (CTR_sisi / I_nom,sisi). Bila CT terpasang dengan rasio berbeda, rele memastikan pada beban normal I_pu,HV = I_pu,LV = 1,0 p.u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 60 MVA, 150/20 kV memiliki I_nom,HV = 60.000 / (√3 × 150) = 230,9 A dan I_nom,LV = 60.000 / (√3 × 20) = 1.732,1 A. Jika terpasang CT HV 300/1 A dan CT LV 2.000/1 A, maka pada beban penuh: I_sec,HV = 230,9/300 = 0,770 A dan I_sec,LV = 1.732,1/2.000 = 0,866 A. Faktor pengali numerik masing-masing adalah 1/0,770 = 1,299 dan 1/0,866 = 1,155 sehingga keduanya bernilai 1,00 p.u. Latihan: Hitung arus sekunder HV dan LV pada beban 50% (30 MVA).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi pergeseran sudut grup vektor (dibahas pada Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat penyetelan parameter dasar rele 87T pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rasio CT yang tidak sebanding di dalam rele diferensial numerik tanpa memasukkan parameter daya pengenal MVA dan tegangan nominal kedua sisi.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Pentanahan Tunggal dan Pemeriksaan Polaritas CT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rangkaian sekunder CT ditanahkan tepat di satu titik serta berpolaritas seragam untuk mencegah arus sirkulasi tanah palsu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian sekunder CT dalam satu grup bintang hanya boleh ditanahkan pada satu titik (single-point earthing), umumnya di panel rele atau marshalling kiosk, untuk mencegah jalur paralel arus tanah. (Sumber: IEEE Std C37.110-2007; PUIL 2020)</li>
    <li>Terminal polaritas CT (P1/S1 atau tanda titik) harus diarahkan konsisten terhadap zona lindung agar penjumlahan arus pada beban normal menghasilkan nol. (Sumber: IEC 61869-2:2012)</li>
    <li>Pada skema REF, kesalahan polaritas CT netral 180° membuat arus gangguan tanah eksternal justru dijumlahkan dua kali lipat dan memicu trip palsu seketika. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Single-point ground = pentanahan tunggal titik bintang S2 rangkaian sekunder CT; P1/S1 = terminal polaritas primer/sekunder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konvensi standar proteksi unit: seluruh terminal P1 (sisi sumber masuk ke zona) mengarah ke dalam peralatan (atau seluruhnya menghadap ke luar peralatan secara simetris).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada komisioning 87T trafo 150/20 kV, arus beban normal terbaca I_HV = 0,50∠0° p.u. dan I_LV = 0,50∠0° p.u. sehingga I_diff = 1,00 p.u. (seharusnya 0,00 p.u.). Pemeriksaan menemukan arah pengawatan S1/S2 di terminal CT LV terpasang terbalik 180°. Latihan: Jelaskan bahaya membuat dua titik pentanahan sekunder CT pada jarak 80 meter antara switchyard dan ruang kontrol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain jaringan grid pentanahan gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik periksa paling kritis pada prosedur komisioning Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik netral rangkaian bintang CT di marshalling kiosk sekaligus di dalam panel rele proteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kompensasi Grup Vektor dan Eliminasi Arus Urutan Nol pada 87T</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pergeseran fasa belitan transformator (seperti YNd5 atau YNd11) serta metode matriks kompensasi numerik untuk menghilangkan arus urutan nol palsu.</p>
  <details>
  <summary><h3>A. Pergeseran Fasa Grup Vektor Transformator (YNd11, YNd5, YNd1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beda sudut fasa antara arus sisi tegangan tinggi (HV) dan sisi tegangan rendah (LV) akibat hubungan bintang-segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformator daya dengan hubungan YNd (bintang-segitiga) menggeser sudut fasa tegangan dan arus sisi LV sebesar kelipatan 30° terhadap sisi HV sesuai angka jam vektor (clock number). (Sumber: IEC 60076-1)</li>
    <li>Pada grup vektor YNd11, arus fasa sisi LV mendahului sisi HV sebesar 30° (+30°); pada YNd5, sisi LV tertinggal 150° (−150°) terhadap sisi HV. (Sumber: IEEE Std C37.91-2021, Klausul 4.3.2)</li>
    <li>Apabila pergeseran sudut ini tidak dikompensasi sebelum penjumlahan diferensial, arus selisih palsu I_diff muncul mencapai 51,8% arus beban pada beda 30°! (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clock number = indeks angka jam beda sudut LV terhadap HV (setiap 1 jam = 30° tertinggal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Besar arus diferensial palsu akibat beda sudut Δθ pada beban normal 1 p.u.: I_diff = 2 · sin(Δθ / 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa kompensasi vektor pada transformator YNd11 (Δθ = 30°), saat beban nominal 1,0 p.u., arus diferensial palsu sebesar I_diff = 2 × sin(15°) = 0,5176 p.u. (51,8% arus nominal) sehingga langsung memicu trip salah 87T. Latihan: Hitung besar I_diff palsu apabila salah memasukkan konfigurasi YNd11 menjadi YNd1 (beda sudut efektif 60°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian grup vektor menggunakan jembatan tegangan di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori sistem tiga fasa dengan algoritma matriks kompensasi Bab 3B–3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang konfigurasi grup vektor terbalik (YNd1 bukan YNd11) di menu setting rele diferensial numerik.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Koneksi CT Konvensional vs Kompensasi Perangkat Lunak Numerik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan praktik lama pengawatan CT segitiga-bintang terhadap pendekatan modern pengawatan CT bintang penuh di kedua sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada rele diferensial elektromekanis/statis lama, CT di sisi belitan bintang (Y) wajib dikawatkan membentuk segitiga (Delta) guna menyamakan sudut fasa sekaligus membuang arus urutan nol. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rele diferensial numerik modern memungkinkan seluruh CT di sisi HV dan LV dikawatkan secara sederhana dalam hubungan bintang (Wye/Star) penuh. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Keunggulan CT bintang penuh pada rele numerik adalah pengawatan jauh lebih ringkas, mudah diuji, dan setiap arus fasa tetap terukur mandiri untuk fungsi proteksi arus lebih maupun perekaman COMTRADE. (Sumber: Ziegler, G., 2011, Numerical Distance/Differential Protection)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Star/Wye CT = hubungan bintang; Delta CT = hubungan segitiga untuk koreksi sudut analog.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pengawatan analog delta, arus sekunder di sisi CT delta harus dibagi faktor √3 agar setara dengan magnitudo arus fasa sisi bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator YNd11 lama memakai CT bintang di sisi Delta (LV) dan CT delta di sisi Bintang (HV). Ketika diganti rele numerik baru, kontraktor wajib memastikan pengaturan 'CT Connection = Wye' sesuai kabel aktual—tidak menggandakan kompensasi delta di kabel sekaligus di perangkat lunak. Latihan: Apa akibat jika CT sisi HV sudah dikawatkan delta tetapi di dalam menu rele numerik masih diaktifkan kompensasi vektor YNd11?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi 87T modern; tidak membahas skema interposing CT tiga fasa khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar eliminasi komponen urutan nol di Subbab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan kompensasi vektor ganda (secara fisik di kawat CT delta dan secara logika di menu perangkat lunak rele numerik).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Arus Urutan Nol (I_0) Wajib Dieliminasi pada Gangguan Tanah Eksternal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis munculnya arus diferensial palsu saat terjadi gangguan fasa-tanah eksternal di sisi belitan bintang berpentanahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan satu fasa ke tanah terjadi di luar zona pada sisi belitan bintang (Y) yang dibumikan, arus urutan nol I_0 mengalir di sisi Y namun terperangkap bersirkulasi di dalam belitan delta (d) dan tidak keluar ke sisi jaringan D. (Sumber: IEEE Std C37.91-2021, Klausul 4.3.3)</li>
    <li>Akibatnya, tanpa eliminasi urutan nol, rele 87T melihat I_0 besar di sisi Y tetapi nol di sisi D sehingga menganggap terjadi gangguan internal dan trip salah! (Sumber: IEC 60255-187-1:2021)</li>
    <li>Rele numerik mengeliminasi arus urutan nol secara matematis dengan mengurangkan rata-rata ketiga fasa I_0 = (I_A + I_B + I_C) / 3 dari masing-masing fasa pada sisi belitan bintang yang dibumikan. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_0 = (I_A + I_B + I_C) / 3; I_A' = I_A − I_0 (arus fasa bebas urutan nol).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Transformasi matriks eliminasi urutan nol (Clark/Fortescue): [I_a', I_b', I_c'] = (1/3) · [[2, −1, −1], [−1, 2, −1], [−1, −1, 2]] · [I_a, I_b, I_c].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan fasa A ke tanah eksternal di sisi 150 kV (Y) menghasilkan I_A = 3.000 A, I_B = 0 A, I_C = 0 A sehingga I_0 = 1.000 A. Setelah dikurangi I_0, arus terkompensasi menjadi I_A' = 2.000 A, I_B' = −1.000 A, dan I_C' = −1.000 A, tepat sebanding dengan arus yang tertransfer ke sisi jaringan delta 20 kV sehingga I_diff = 0. Latihan: Buktikan bahwa jumlah I_A' + I_B' + I_C' selalu sama dengan nol setelah eliminasi urutan nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya diterapkan pada sisi belitan yang memiliki jalur arus urutan nol (bintang ditanahkan atau trafo pentanahan dalam zona).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori komponen simetris dengan logika setting 'Zero Sequence Elimination' Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan fitur eliminasi urutan nol pada sisi bintang berpentanahan sehingga setiap gangguan tanah eksternal di jaringan 150 kV memicu false trip 87T.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi untuk Transformator Tiga Belitan dan Auto-Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas konsep penjumlahan arus diferensial dan eliminasi urutan nol pada unit dengan tiga terminal belitan atau lebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transformator tiga belitan (HV/MV/LV), arus diferensial merupakan penjumlahan vektor dari seluruh terminal aktif: I_diff = |I_HV + I_MV + I_LV|. (Sumber: IEEE Std C37.91-2021, Klausul 4.4)</li>
    <li>Arus penahan (bias) umumnya dihitung sebagai maksimum arus antar-terminal atau setengah jumlah magnitudo seluruh terminal: I_rest = max(|I_HV|, |I_MV|, |I_LV|) atau (|I_HV| + |I_MV| + |I_LV|)/2. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Untuk auto-transformator dengan belitan seri dan common yang menyatu secara elektrik, CT fasa HV, MV, dan CT netral common membentuk zona tunggal yang dapat diperlakukan seperti diferensial murni atau REF tiga ujung. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_HV, I_MV, I_LV = arus per-unit tiga belitan pada basis daya S_base bersama (misal S_base = kapasitas belitan terbesar HV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_diff = |I_HV + I_MV + I_LV| (dalam basis MVA/kV yang telah dinormalisasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auto-trafo 500/150/66 kV berdaya 500/500/100 MVA dinormalisasi pada basis 500 MVA. Saat beban normal dari 500 kV memasok 300 MVA ke 150 kV dan 50 MVA ke 66 kV (tersier): I_HV = +0,70 p.u., I_MV = −0,60 p.u., dan I_LV = −0,10 p.u. sehingga I_diff = |0,70 − 0,60 − 0,10| = 0,00 p.u. Latihan: Jika terjadi gangguan eksternal di sisi tersier 66 kV sebesar 1,2 p.u., berapa nilai arus bias berdasarkan definisi setengah jumlah magnitudo?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail proteksi belitan tersier delta tak berbeban.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur 87T Bab 3A–3C untuk gardu interbus EHV.</p>
  <h4>Kesalahan umum</h4>
  <p>Menormalisasi arus belitan tersier terhadap rating daya tersier (100 MVA) sambil sisi HV dinormalisasi terhadap 500 MVA sehingga perhitungan p.u. tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Keberadaan Trafo Pentanahan (Earthing Transformer) di Dalam Zona 87T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemasangan zig-zag earthing transformer di dalam zona CT 87T memerlukan penanganan eliminasi urutan nol khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apabila earthing transformer (YN atau zig-zag) dipasang di antara terminal LV transformator dan CT proteksi 87T, arus urutan nol gangguan eksternal memiliki jalur balik di dalam zona 87T. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.4)</li>
    <li>Karena arus urutan nol masuk dari gangguan eksternal tetapi keluar melalui netral earthing transformer di dalam zona, rele 87T akan salah trip kecuali fitur eliminasi I_0 sisi LV diaktifkan atau CT netral earthing trafo ikut dimasukkan. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pemasangan CT netral terpisah yang dihubungkan sebagai pengurang I_0 menjaga kestabilan 87T sekaligus menyediakan fungsi REF untuk sisi delta tersebut. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Earthing transformer = trafo bantu pembumian (umumnya koneksi zig-zag Zn) untuk menyediakan titik netral buatan pada sisi belitan delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua solusi standar: (1) tempatkan CT 87T di antara trafo utama dan earthing transformer (keluarkan earthing trafo dari zona 87T), atau (2) aktifkan eliminasi I_0 sisi LV di rele numerik 87T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah trafo 150/20 kV YNd5 memiliki trafo bantu zig-zag 20 kV untuk pentanahan NGR di dalam ruang switchgear sebelum CT LV 87T. Saat gangguan 1 fasa tanah terjadi di penyulang 20 kV, arus 3I_0 = 600 A mengalir keluar ke penyulang melalui zig-zag. Dengan mengaktifkan eliminasi urutan nol pada sisi LV rele 87T, I_diff tetap nol dan hanya penyulang terkait yang trip. Latihan: Mengapa lebih aman menempatkan CT 87T di antara transformator utama dan earthing transformer bila ruang busbar memungkinkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan rating daya dan arus sesaat earthing transformer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting antara zona 87T dan zona 64REF pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan 87T tanpa eliminasi I_0 pada sisi delta yang di dalamnya terdapat earthing transformer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arus Inrush Magnetisasi, Overeksitasi, dan Penahanan Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fenomena transien normal transformator (inrush dan overfluxing) yang menyerupai gangguan internal bagi 87T serta teknik pencegahannya berbasis harmonik ke-2 dan ke-5.</p>
  <details>
  <summary><h3>A. Mekanisme Arus Inrush Magnetisasi saat Energisasi Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penyebab munculnya lonjakan arus magnetisasi asimetris satu sisi sebesar 6–12 kali arus nominal saat penutupan PMT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika transformator dienergisasi, fluks magnetik transien dapat melampaui puncak saturasi inti hingga lebih dari 2 kali nilai normal (bergantung sudut gelombang tegangan saat penutupan dan fluks remanensi). (Sumber: IEEE Std C37.91-2021, Klausul 4.5)</li>
    <li>Karena arus inrush hanya masuk dari sisi sumber energisasi sementara sisi beban masih terbuka, arus tersebut terbaca penuh sebagai arus diferensial I_diff oleh rele 87T. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Gelombang arus inrush berbentuk pulsa asimetris searah yang kaya akan komponen harmonik ke-2 (frekuensi 100 Hz pada sistem 50 Hz) dengan rasio tipikal 15%–60% terhadap fundamental. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_2f / I_1f = rasio magnitudo harmonik ke-2 terhadap fundamental (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi blokir inrush (second harmonic restraint): jika I_2f / I_1f ≥ k_2 (umumnya disetel 15%–20%), maka operasi 87T diblokir sementara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat energisasi trafo 60 MVA, arus fasa A melonjak ke 6,5 p.u. sementara arus sisi LV bernilai 0 p.u. sehingga I_diff = 6,5 p.u. Analisis DFT mendeteksi harmonik ke-2 sebesar I_2f = 1,82 p.u. sehingga rasio I_2f/I_1f = 1,82/6,50 = 28,0% (melebihi ambang 15%). Rele 87T menahan trip hingga inrush meluruh dalam 0,3–1,0 detik. Latihan: Mengapa trafo inti baja silikon modern berugi rendah terkadang memiliki rasio harmonik ke-2 lebih kecil (~12%–15%) saat energisasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik Point-on-Wave (PoW) switching pada PMT untuk meredam inrush.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas gelombang transien ke pengaturan blokir harmonik di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang blokir harmonik ke-2 terlalu rendah (misal 8%) sehingga memperlambat trip ketika gangguan internal mengalami saturasi CT berharmonik.</p>
  </details>
  <details>
  <summary><h3>B. Penahanan Harmonik Independen (Per-Phase) vs Cross-Blocking</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan logika penahanan inrush per fasa dengan cross-blocking antar-ketiga fasa saat energisasi ke arah gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mode per-phase blocking, harmonik ke-2 hanya memblokir fasa yang bersangkutan sehingga gangguan internal pada fasa lain tetap dapat trip cepat. (Sumber: IEEE Std C37.91-2021, Klausul 4.5.2)</li>
    <li>Pada mode cross-blocking, apabila salah satu fasa mendeteksi harmonik ke-2 melampaui ambang, ketiga fasa sekaligus diblokir guna mencegah trip salah akibat inrush yang rendah harmonik di salah satu fasa. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Banyak rele numerik modern menyediakan kompromi '2-out-of-3' atau batas waktu cross-blocking (misal dilepas setelah 100–200 ms) agar energisasi ke gangguan internal tetap cepat diputus. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-blocking = pemblokiran bersama ketiga fasa saat satu fasa memenuhi kriteria harmonik; Per-phase = blokir independen masing-masing fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memutus gangguan internal arus ekstrem tanpa terhambat blokir harmonik, disediakan elemen diferensial instan tak terblokir (unrestrained 87H / I_diff>> umumnya 6–10 p.u.).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat transformator baru dienergisasi sementara klem grounding tertinggal di fasa R, arus gangguan 12 p.u. langsung melampaui batas unrestrained 87H (8 p.u.) dan memutus PMT dalam 15 ms meskipun fasa S dan T mengalami inrush berharmonik tinggi. Latihan: Sebutkan satu keunggulan dan satu risiko dari penggunaan mode cross-blocking permanen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode waveform gap / dwell-time recognition milik pabrikan tertentu secara tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengaturan elemen instan 87H dan blokir inrush di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang unrestrained 87H terlalu rendah (misal 3–4 p.u.) sehingga arus inrush besar langsung memutus PMT setiap kali trafo dinyalakan.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Overeksitasi (Overfluxing / V/f) dan Harmonik ke-5</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan timbulnya arus eksitasi simetris berharmonik ke-5 saat tegangan sistem terlalu tinggi atau frekuensi turun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerapatan fluks magnetik inti transformator berbanding lurus dengan rasio tegangan terhadap frekuensi (B ∝ V / f). (Sumber: IEEE Std C37.91-2021, Klausul 4.6)</li>
    <li>Saat terjadi lonjakan tegangan (load rejection) atau frekuensi rendah (underfrequency), rasio V/f meningkat melampaui 110% sehingga inti masuk saturasi simetris yang memicu arus eksitasi besar berdominasi harmonik ke-5 (250 Hz pada 50 Hz). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Rele 87T menggunakan blokir harmonik ke-5 (umumnya k_5 = 25%–35%) agar tidak salah trip saat overfluxing sementara karena overfluxing seharusnya ditangani oleh rele V/Hz (ANSI 24) berwaktu tunda. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V/f = rasio tegangan terhadap frekuensi dalam p.u.; I_5f / I_1f = rasio harmonik ke-5 terhadap fundamental (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat blokir harmonik ke-5: jika I_5f / I_1f ≥ k_5 (tipikal 30%–35%), operasi elemen biased 87T ditahan sementara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah pelepasan beban besar (load rejection), tegangan sistem melonjak menjadi 115% dan frekuensi turun ke 48,5 Hz. Rasio V/f dalam per-unit menjadi 1,15 / (48,5 / 50) = 1,186 p.u. (118,6%). Arus eksitasi meningkat mengandung 38% harmonik ke-5 sehingga rele 87T menahan trip sementara rele V/Hz (24) mulai menghitung waktu tunda. Latihan: Hitung nilai rasio V/f p.u. jika tegangan 1,10 p.u. pada frekuensi 47,5 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva termal penentuan waktu tunda rele overexcitation ANSI 24.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi harmonik sebelum membahas perancangan kurva slope Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan blokir harmonik ke-5 namun tidak memasang proteksi ANSI 24 (V/Hz) pada transformator GSU yang rawan load rejection.</p>
  </details>
  <details>
  <summary><h3>D. Sympathetic Inrush pada Transformator Paralel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa transformator yang sudah beroperasi normal ikut menarik arus inrush saat transformator tetangga dienergisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika transformator kedua dienergisasi paralel pada busbar yang sama, komponen DC arus inrush trafo kedua menimbulkan jatuh tegangan DC asimetris pada resistansi sistem. (Sumber: IEEE Std C37.91-2021, Klausul 4.5.3)</li>
    <li>Jatuh tegangan DC ini secara perlahan menjenuhkan inti transformator pertama yang sudah berbeban sehingga muncul arus 'sympathetic inrush' kaya harmonik ke-2. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Fitur blokir harmonik ke-2 pada kedua unit transformator mutlak diperlukan agar trafo pertama tidak ikut trip saat manuver paralelisasi. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sympathetic inrush = arus magnetisasi transien imbas pada trafo aktif akibat energisasi trafo paralel di dekatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ciri khas: amplitudo puncak sympathetic inrush lebih kecil daripada inrush primer tetapi dapat berlangsung jauh lebih lama (beberapa detik) hingga komponen DC meluruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gardu induk dua trafo 60 MVA menyalakan Trafo #2 untuk beban puncak. Dalam 0,2 detik arus diferensial Trafo #1 naik perlahan ke 0,8 p.u. dengan harmonik ke-2 sebesar 24%. Karena kedua rele 87T disetel k_2 = 15%, keduanya stabil tanpa trip salah. Latihan: Apa tanda visual utama di rekaman COMTRADE yang membedakan sympathetic inrush dari gangguan internal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi transien elektromagnetik EMTDC penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kebutuhan penahanan harmonik kontinu selama operasi paralel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan blokir harmonik ke-2 pada transformator yang sudah beroperasi dengan alasan 'hanya diperlukan saat energisasi awal'.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Inrush 87T vs Tidak Adanya Inrush Besar pada 87G</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dinamika arus start/energisasi transformator daya dengan generator sinkron.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Generator sinkron berputar mencapai kecepatan nominal sebelum dieksitasi secara halus melalui Automatic Voltage Regulator (AVR) sehingga tidak pernah mengalami lonjakan inrush sebesar transformator. (Sumber: IEEE Std C37.102-2006)</li>
    <li>Oleh karena itu rele diferensial generator (87G) umumnya tidak membutuhkan blokir harmonik ke-2 dan dapat disetel jauh lebih peka (pickup minimum 5%–10% dengan slope rendah 10%–15%). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Kepekaan tinggi pada 87G sangat penting karena gangguan tanah atau antar-fasa awal di belitan stator generator harus diputus secepat mungkin sebelum merusak laminasi inti stator. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87G = Generator Differential; AVR = Automatic Voltage Regulator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan tipikal pickup minimum: 87T = 20%–30% I_n (dengan harmonik ke-2 & ke-5); 87G = 5%–10% I_n (tanpa blokir harmonik inrush).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator 150 MW dipasangi 87G dengan pickup 0,08 p.u. dan slope awal 10%. Apabila terjadi gangguan kecil di stator saat beban 1,0 p.u., ambang trip hanya 0,10 × 1,0 = 0,10 p.u. (jauh lebih sensitif dibandingkan 87T yang biasanya ≥ 0,25–0,30 p.u.). Latihan: Mengapa 87G tetap memerlukan karakteristik bias (slope) walaupun tidak ada tap OLTC maupun inrush?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan karakteristik diferensial; proteksi unit generator lengkap dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori 87T menuju pembahasan khusus 87G di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin setting pickup dan blokir harmonik dari rele 87T ke dalam rele diferensial generator 87G.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perancangan Karakteristik Multi-Slope Rele Diferensial Transformator (87T)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan kuantitatif kurva operasi biased dua atau tiga lereng (dual/triple slope) termasuk pengaruh tap OLTC, error CT, dan elemen tak terblokir.</p>
  <details>
  <summary><h3>A. Anatomi Kurva Biased: Pickup Minimum, Slope 1, Slope 2, dan Unrestrained</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan empat segmen utama karakteristik operasi 87T pada bidang I_diff terhadap I_rest.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen 1 (datar): ambang pickup minimum I_diff,min (umumnya 0,20–0,30 p.u.) untuk menangani arus magnetisasi normal, variasi kecil OLTC, dan ketidakselarasan CT pada beban rendah. (Sumber: IEEE Std C37.91-2021, Klausul 4.3)</li>
    <li>Segmen 2 (Slope 1): kemiringan moderat (umumnya 20%–30%) hingga titik patah (breakpoint ~1,0–2,0 p.u.) guna menjamin stabilitas saat arus beban penuh dengan tap OLTC ekstrem. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Segmen 3 (Slope 2): kemiringan curam (umumnya 50%–70%) di atas arus beban maksimum untuk menjaga keamanan mutlak saat terjadi saturasi CT akibat through-fault besar. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_s1 = pickup minimum (p.u.); k_1 = Slope 1 (%); I_bp = titik patah arus bias (p.u.); k_2 = Slope 2 (%); I_s2 / 87H = ambang unrestrained instan (p.u.).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kurva: (1) I_rest kecil → I_diff > I_s1; (2) I_rest ≤ I_bp → I_diff > k_1 · I_rest; (3) I_rest > I_bp → I_diff > k_1 · I_bp + k_2 · (I_rest − I_bp).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengaturan tipikal 87T: I_s1 = 0,25 p.u., k_1 = 25%, I_bp = 1,5 p.u., k_2 = 60%, dan 87H = 8,0 p.u. Pada beban normal I_rest = 1,0 p.u., batas trip adalah 0,25 p.u. Pada through-fault I_rest = 5,0 p.u., batas trip naik menjadi 0,25×1,5 + 0,60×(5,0−1,5) = 0,375 + 2,10 = 2,475 p.u. Latihan: Hitung batas trip I_diff pada arus bias I_rest = 3,0 p.u. dengan setting yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan matematis umum berlaku lintas pabrikan; definisi sumbu I_rest spesifik wajib diverifikasi pada manual IED.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung penyetelan studi kasus 87T di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan definisi I_rest = |I_1| + |I_2| namun memasukkan angka slope untuk definisi (|I_1| + |I_2|)/2 sehingga sensitivitas meleset dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Batas Minimum Slope 1 dari Tap OLTC dan Error CT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung margin ketidakpastian maksimum pada kondisi beban penuh untuk menetapkan nilai I_s1 dan k_1 secara terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber arus diferensial palsu terbesar pada operasi tunak adalah rentang pengubah sadapan OLTC (umumnya ±10% atau −15% s.d. +5%), kesalahan rasio CT (±5% per sisi), dan kesalahan pengukuran rele (±2%–3%). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Nilai Slope 1 (k_1) harus dipilih di atas penjumlahan error terburuk ditambah margin keamanan sekitar 5%–10%. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Penyetelan I_s1 umumnya tidak kurang dari 0,20 p.u. pada transformator ber-OLTC lebar untuk menghindari trip salah saat beban rendah dengan sadapan ekstrem. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_OLTC = rentang deviasi maksimum tap OLTC dari posisi nominal (%); ε_CT = toleransi kelas CT (misal 5% untuk 5P).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi spill current maksimum: ε_tot = |ε_OLTC| + |ε_CT,HV| + |ε_CT,LV| + |ε_relay|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator memiliki OLTC −10% s.d. +10% (ambil 10%), toleransi CT HV = 3%, CT LV = 3%, dan toleransi rele = 2%. Total spill current potensial pada beban nominal = 10 + 3 + 3 + 2 = 18%. Dengan margin keamanan 7%–12%, dipilih I_s1 = 0,25 p.u. dan Slope 1 k_1 = 25%–30%. Latihan: Tentukan nilai k_1 minimum jika rentang OLTC diperluas menjadi ±15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi CT tidak mengalami saturasi pada arus beban tunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data nameplate OLTC ke setting numerik 87T.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka Slope 1 hanya 10% pada transformator ber-OLTC ±12,5% sehingga unit trip setiap kali beban mendekati nominal pada posisi tap ujung.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Saturasi CT Eksternal dan Pemilihan Slope 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana rele numerik menggunakan pergerakan waktu lintasan I_diff vs I_rest untuk mendeteksi CT jenuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan internal nyata, arus diferensial I_diff dan arus penahan I_rest naik serentak dalam hitungan milidetik di dalam siklus pertama. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Sebaliknya, pada gangguan eksternal dengan CT jenuh, I_rest naik lebih dahulu sementara I_diff tetap nol selama 3–8 ms pertama sebelum akhirnya melompat naik ketika inti CT jenuh. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Algoritma add-on stabilization memanfaatkan jeda awal ini ditambah Slope 2 curam (50%–70%) agar rele tetap stabil meskipun salah satu CT kehilangan sebagian puncak gelombangnya. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Add-on stabilization = blokir stabilitas tambahan saat terdeteksi tanda CT jenuh eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat stabilitas: pada I_rest = 6 p.u. (gangguan eksternal), pastikan batas Slope 2 cukup tinggi menahan distorsi arus akibat saturasi asimetris CT terlemah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat gangguan eksternal 20 kV dengan I_rest = 6,0 p.u., salah satu CT LV mulai jenuh sehingga muncul I_diff palsu sebesar 1,9 p.u. Dengan kurva dual-slope (I_bp = 1,5 p.u., k_1 = 25%, k_2 = 60%), ambang operasi saat itu adalah 0,375 + 0,60 × (6,0 − 1,5) = 3,075 p.u. Rele menahan trip dengan margin keamanan 38%. Latihan: Hitung ambang operasi pada I_rest = 6,0 p.u. bila hanya memakai single slope 25% tanpa Slope 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma internal deteksi saturasi dapat berbeda antar-pabrikan rele numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keandalan 87T terhadap through-fault eksternal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel Slope 2 terlalu tinggi (misal 95%–100%) sehingga gangguan internal berarus besar dari dua sisi gagal melampaui kurva operasi.</p>
  </details>
  <details>
  <summary><h3>D. Elemen Diferensial Tak Terblokir (Unrestrained 87H / I_diff>>)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas arus diferensial tinggi instan yang tidak menunggu filter blokir harmonik untuk mempercepat pemutusan gangguan internal berat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen unrestrained 87H memotong waktu konfirmasi harmonik dan langsung mengirim sinyal trip dalam 10–20 ms ketika I_diff melampaui nilai sangat tinggi (di atas arus inrush puncak dan through-fault jenuh). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Ambang penyetelan tipikal 87H berada di atas arus inrush maksimum yang dirujuk ke basis MVA (umumnya 6–10 p.u., atau sekitar 8–12 × I_nom). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada transformator yang sangat dekat pembangkit besar, nilai 87H harus pula dipastikan di atas I_diff maksimum akibat saturasi CT saat gangguan eksternal. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87H = High-Set Unrestrained Differential element (p.u.).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman: I_87H ≥ 1,25 × max(I_inrush,peak, I_diff,ext_sat_max). Umumnya berada di kisaran 7–10 p.u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator 60 MVA memiliki arus inrush puncak terhitung sekitar 6,5 p.u. dan arus through-fault maksimum 7,2 p.u. (dengan potensi error CT jenuh maksimal 40% → ~2,9 p.u.). Nilai 87H ditetapkan 1,25 × 6,5 = 8,1 p.u. → dipilih 8,5 p.u. sehingga aman dari inrush maupun through-fault namun memutus gangguan internal 12 p.u. tanpa tunda. Latihan: Mengapa elemen 87H tetap vital walaupun blokir harmonik ke-2 hanya disetel 15%?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi arus lebih instan 50/50N eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penentuan seluruh parameter kurva 87T.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai 87H dengan arus nominal trafo × impedansi persen tanpa memperhatikan inrush dan saturasi CT.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Tabel Setting Lengkap 87T Trafo 150/20 kV 60 MVA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun satu set parameter setting lengkap 87T siap dimasukkan ke perangkat lunak IED numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data unit: 60 MVA, 150/20 kV, YNd5, OLTC +5%/−15%, CT HV 300/1 A (5P20), CT LV 2.000/1 A (5P20), kedua CT dikawatkan bintang (Wye). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Seluruh perhitungan arus dinormalisasi terhadap basis daya 60 MVA: I_nom,HV = 230,9 A (0,770 A sec); I_nom,LV = 1.732,1 A (0,866 A sec). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pengaturan kunci meliputi: Vector Group = YNd5, Zero-Seq Elimination HV = ON (LV = OFF), I_s1 = 0,25 p.u., k_1 = 30%, I_bp = 1,5 p.u., k_2 = 60%, k_2f = 15%, k_5f = 30%, 87H = 8,5 p.u. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero-Seq Elimination HV = ON karena sisi 150 kV terhubung bintang dibumikan; LV = OFF karena sisi 20 kV delta (kecuali ada earthing trafo di dalam zona).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi beban normal 60 MVA: I_HV(pu) = 0,770 × (300 / 230,9) = 1,00 p.u.; I_LV(pu) = 0,866 × (2.000 / 1.732,1) = 1,00 p.u. → I_diff = 0,00 p.u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gangguan eksternal 150 kV satu fasa ke tanah berarus I_A = 4.618 A (20 p.u. dari 230,9 A), karena Zero-Seq Elimination HV = ON, komponen urutan nol langsung disaring sehingga I_diff = 0,00 p.u. dan rele 87T tetap stabil. Latihan: Jika sisi LV 20 kV memakai belitan bintang ditanahkan (YNyn0) bukan delta, perubahan setting mana yang wajib segera dilakukan?</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan setting proteksi REF (64REF/87N) yang dibahas pada Bab 8–12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 1–5 menjadi lembar parameter nyata sebelum masuk ke topik khusus 87G (Bab 6) dan REF (Bab 7–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah referensi sudut grup vektor pabrikan didefinisikan dari HV ke LV atau dari LV ke HV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Proteksi Diferensial Stator Generator (ANSI 87G)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi proteksi diferensial untuk generator sinkron, termasuk perbedaan penempatan CT sisi netral dan sisi terminal serta penentuan setting berkepekaan tinggi.</p>
  <details>
  <summary><h3>A. Topologi Zona 87G pada Generator Sinkron Tiga Fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi CT sisi netral generator dan CT sisi terminal keluaran sebelum menuju transformator step-up (GSU).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CT pada kedua sisi zona 87G (sisi netral dan sisi terminal fasa) selalu memiliki rasio identik dan kelas proteksi seragam sehingga tidak memerlukan kompensasi rasio maupun grup vektor. (Sumber: IEEE Std C37.102-2006, Klausul 4.2)</li>
    <li>Karena kedua ujung belitan berada pada fasa dan tegangan yang sama, 87G dapat dibuat menggunakan rele diferensial impedansi rendah (biased) maupun impedansi tinggi (high-impedance). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Gangguan internal fasa-fasa dan tiga fasa di dalam belitan stator segera terdeteksi dan memutus PMT generator, sakelar medan eksitasi (field breaker), serta katup turbin secara bersamaan. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87G = Generator Stator Differential Protection; Field breaker = pemutus arus eksitasi rotor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_diff,G = |I_terminal + I_neutral|; I_rest,G = (|I_terminal| + |I_neutral|) / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator 100 MW, 13,8 kV (cos φ = 0,85, I_nom = 4.922 A) memakai CT 6.000/5 A identik di sisi netral dan sisi terminal. Pada beban penuh seimbang, I_terminal = 4,10∠0° A sec dan I_neutral = 4,10∠180° A sec sehingga I_diff = 0 A. Saat hubung singkat internal fasa-fasa berarus 25 kA, I_diff melonjak ke 20,8 A sec dan memicu trip dalam kurang dari 20 ms. Latihan: Mengapa generator 87G tidak bisa mendeteksi gangguan hubung singkat antar-lilitan pada fasa yang sama?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi hubung singkat rotor (64F) atau gangguan tanah stator 100% berbasis injeksi frekuensi rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip KCL Bab 1 ke aplikasi generator sinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio CT sisi netral dan sisi terminal yang berbeda tipe/kelas sehingga arus bias tidak seimbang saat start sinkronisasi.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Setting Pickup Minimum dan Slope 87G</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung setting pickup dan kemiringan bias 87G agar tetap sangat peka terhadap gangguan stator namun kebal terhadap saturasi CT eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena tidak ada OLTC maupun inrush magnetisasi pada generator, pickup minimum 87G umumnya disetel rendah di kisaran 5%–10% I_nom. (Sumber: IEEE Std C37.102-2006)</li>
    <li>Slope 1 (k_1) tipikal adalah 10%–15% hingga arus beban 1,0–1,2 p.u., sedangkan Slope 2 (k_2) dinaikkan menjadi 40%–60% untuk menjaga stabilitas saat arus through-fault besar. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Sensitivitas tinggi ini sangat krusial untuk membatasi energi busur agar laminasi inti stator tidak meleleh akibat panas hubung singkat. (Sumber: IEEE Std C37.102-2006)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_s1 = 0,05–0,10 p.u.; k_1 = 10%–15%; k_2 = 40%–60%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat stabilitas saat gangguan eksternal dengan X/R generator tinggi (sering > 50–100 ms): verifikasi kurva Slope 2 ditambah algoritma deteksi saturasi CT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah generator memiliki I_s1 = 0,08 p.u., k_1 = 10%, I_bp = 1,2 p.u., k_2 = 50%. Pada beban normal 1,0 p.u., batas trip adalah 0,10 p.u. Pada gangguan eksternal I_rest = 5,0 p.u., batas trip meningkat ke 0,10×1,2 + 0,50×(5,0−1,2) = 2,02 p.u. Latihan: Mengapa konstanta waktu DC (X/R) generator yang jauh lebih besar dari trafo meningkatkan risiko saturasi CT saat gangguan eksternal dekat terminal?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada 87G fasa; proteksi stator tanah 87N dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan 87T vs 87G Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel pickup 87G sebesar 30% I_nom meniru 87T sehingga membuang keunggulan kepekaan proteksi generator.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Diferensial Keseluruhan Unit (Overall Differential 87O)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan zona proteksi tumpang tindih yang mencakup generator sekaligus transformator GSU dalam satu kesatuan (87U/87O).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkit unit (generator-transformer unit) kerap memasang proteksi diferensial keseluruhan (87O/87U) mulai dari CT netral generator hingga CT sisi HV transformator GSU sebagai cadangan cepat kedua bagi 87G dan 87T. (Sumber: IEEE Std C37.102-2006, Klausul 4.4)</li>
    <li>Karena zona 87O mencakup belitan transformator GSU, setting 87O wajib menggunakan kompensasi grup vektor, eliminasi urutan nol, dan blokir harmonik inrush sama seperti 87T. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Apabila terjadi gangguan di busduct tegangan rendah antara generator dan GSU (IPB), kedua proteksi (87O dan 87T atau 87G tergantung penempatan CT) akan memutus unit secara aman. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87O / 87U = Overall / Unit Differential Protection; IPB = Isolated Phase Bus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Zonasi tumpang tindih: 87G (netral gen → terminal gen); 87T (bus HV GSU → LV GSU); 87O (netral gen → sisi HV GSU).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembangkit 300 MW dengan konfigurasi unit memakai GSU 350 MVA YNd11. Pada gangguan di dalam saluran bus IPB di antara terminal generator dan bushing LV GSU, CT terminal generator masuk ke zona tumpang tindih sehingga 87O trip instan 20 ms bersama 87T. Latihan: Mengapa rele 87O tetap memerlukan blokir harmonik ke-2 meskipun generator sendiri tidak memiliki arus inrush besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi trafo pemakaian sendiri (UAT) yang bercabang dari bus IPB.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem pembangkit dengan transformator tenaga Bab 3–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan catu daya DC antara rele 87G/87T dengan rele 87O sehingga kegagalan satu MCB DC menghilangkan kedua proteksi utama sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Hubung Singkat Antar-Lilitan Generator (Split-Phase Differential)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan 87G standar terhadap turn-to-turn fault generator dan penggunaan proteksi split-phase bila belitan memiliki jalur paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada generator dengan satu jalur belitan per fasa, hubung singkat antar-lilitan tidak mengubah selisih arus masuk dan keluar terminal sehingga 87G standar buta terhadap gangguan tersebut. (Sumber: IEEE Std C37.102-2006, Klausul 4.3)</li>
    <li>Untuk generator hidro atau turbo besar dengan dua jalur belitan paralel per fasa, pemasangan CT diferensial antar-jalur (split-phase differential) dapat mendeteksi ketidakseimbangan arus akibat hubung singkat lilitan. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Sebagai alternatif pada generator satu jalur, digunakan rele tegangan urutan nol/negatif (59N/46) atau pengukur pergeseran titik netral. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Split-phase differential = perbandingan arus antara dua jalur belitan paralel dalam satu fasa stator yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_diff,sp = |I_winding1 − I_winding2|. Pada kondisi sehat, kedua jalur identik sehingga I_diff,sp ≈ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah generator hidro 50 MW memiliki 2 jalur paralel per fasa (masing-masing membawa 50% arus fasa). Hubung singkat 2 lilitan pada jalur 1 menurunkan impedansi jalur tersebut sehingga arus terbagi 58% vs 42%, menghasilkan I_diff,sp = 16% dan langsung dideteksi rele split-phase. Latihan: Mengapa rele 87G standar tidak bereaksi pada kasus hubung singkat 2 lilitan tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain konstruksi bar stator generator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan gangguan internal generator Bab 6A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap proteksi 87G menjamin 100% perlindungan seluruh jenis kerusakan belitan stator generator.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Pembumian Impedansi Tinggi Generator terhadap Sensitivitas 87G</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai batas arus gangguan tanah generator ber-NGR tinggi dan alasan perlunya proteksi 59G/64G terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Generator besar umumnya dibumikan melalui transformator distribusi kecil dengan resistor sekunder (high-impedance grounding) yang membatasi arus gangguan tanah maksimum hanya sekitar 5–25 A. (Sumber: IEEE Std C37.102-2006, Klausul 5)</li>
    <li>Karena arus gangguan tanah hanya 10 A pada generator berarus nominal 5.000 A (0,2% I_nom), rele diferensial 87G berambang 5%–10% sama sekali tidak dapat mendeteksi gangguan satu fasa ke tanah di stator. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Oleh sebab itu proteksi gangguan tanah stator menggunakan rele tegangan lebih netral (59G/64G1) dan injeksi frekuensi rendah 100% (64G2), sedangkan 87G tetap fokus pada gangguan antar-fasa dan fasa ganda ke tanah. (Sumber: IEEE Std C37.102-2006)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>High-impedance grounding = pembumian titik netral generator pembatas arus tanah sangat kecil (5–25 A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio arus gangguan tanah terhadap nominal: 10 A / 5.000 A = 0,002 p.u. (0,2% I_nom), jauh di bawah ambang pickup 87G (5%–10%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator 150 MW (I_nom = 6.200 A) dibumikan via NGT yang membatasi arus tanah maksimum pada 12 A. Gangguan tanah di dekat terminal menimbulkan arus 12 A yang hanya 0,19% I_nom (tak terlihat 87G), tetapi tegangan netral NGT naik ke 100% tegangan fasa sehingga rele 59G trip aman. Latihan: Mengapa generator ber-NGR tinggi tetap wajib dipasangi 87G?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ukuran resistor NGT generator secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi transisi tepat menuju pembahasan mendalam Restricted Earth Fault (REF) pada Bab 7–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sensitivitas REF generator ber-NGR tinggi memakai rumus transformator tenaga ber-solid grounding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konsep Dasar Proteksi Restricted Earth Fault (REF: 64REF / 87N)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prinsip kerja pembatasan zona gangguan tanah pada belitan bintang transformator dan generator serta perbandingan dasarnya dengan proteksi SBEF (51N/51G).</p>
  <details>
  <summary><h3>A. Arsitektur Zona Lindung REF antara CT Fasa dan CT Netral</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan arus residual tiga CT fasa terhadap arus CT netral untuk mendeteksi gangguan tanah khusus di dalam belitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proteksi REF membandingkan jumlah vektor arus ketiga fasa (I_res = I_A + I_B + I_C = 3·I_0) terhadap arus yang kembali melalui CT netral (I_N). (Sumber: Tiza Group Guide 87N/64REF; IEEE Std C37.91-2021, Klausul 4.7)</li>
    <li>Pada kondisi beban normal maupun gangguan fasa-fasa, I_res = 0 dan I_N = 0 sehingga tidak ada arus diferensial REF. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada gangguan satu fasa ke tanah di luar zona (external earth fault), seluruh arus tanah kembali melalui titik netral sehingga I_res dan I_N sama besar namun berlawanan arah (I_res + I_N = 0) dan rele menahan trip. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_res = I_A + I_B + I_C (arus residual 3 CT fasa); I_N = arus CT titik netral; I_diff,REF = |I_res + I_N|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat gangguan tanah internal di belitan: arus gangguan masuk dari titik netral dan juga dari sisi luar (jika terhubung paralel) sehingga I_N dan I_res saling menjumlah (atau I_res = 0 saat suplai radial), menghasilkan I_diff,REF > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada transformator 150/20 kV ber-NGR dengan gangguan tanah eksternal di penyulang 20 kV sebesar 280 A: I_res = +280 A dan I_N = −280 A sehingga I_diff,REF = 0 A (stabil). Saat gangguan tanah internal terjadi di dekat bushing 20 kV (suplai balik dari 150 kV), I_N = 250 A sedangkan I_res = 0 A sehingga I_diff,REF = 250 A dan REF trip instan. Latihan: Tentukan nilai I_diff,REF apabila ada sumber paralel sisi 20 kV yang menyumbang I_res = +150 A searah dengan I_N = +250 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk belitan terhubung bintang (Y) yang ditanahkan (solidly atau via NGR/NER).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti bagi dua metode implementasi REF: high-impedance (Bab 8–9) dan low-impedance (Bab 10–11).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang CT netral di sisi ground bar tanpa memastikan rasio CT netral identik dengan CT fasa pada skema REF impedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Fungsional REF (64REF/87N) vs Standby Earth Fault (51N/51G)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan proteksi unit instan berbatas zona tegas dari proteksi arus lebih tanah cadangan berwaktu tunda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>REF (64REF/87N) bersifat instan (15–30 ms) dan hanya bekerja untuk gangguan tanah di dalam batas antara CT fasa dan CT netral. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Standby Earth Fault (51N/51G) hanya mengukur arus dari satu CT netral saja sehingga tidak mampu membedakan gangguan tanah internal maupun eksternal; oleh karena itu wajib diberi tunda waktu panjang (umumnya 0,8–2,0 s). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Keduanya saling melengkapi: REF mengamankan gangguan belitan secara instan, sedangkan 51G bertindak sebagai cadangan terakhir jika gangguan tanah eksternal di busbar/penyulang gagal diputus oleh rele penyulang. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SBEF = Standby Earth Fault (ANSI 51G/51N); Koordinasi waktu tunda SBEF > waktu zona akhir penyulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas operasi: REF = instan & selektif ruang; SBEF = tunda waktu IDMT/DT & tak selektif ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika terjadi gangguan tanah di penyulang 20 kV dan PMT penyulang macet gagal trip, REF tetap diam (karena gangguan di luar zona) sementara rele SBEF 51G akan memutus PMT utama trafo setelah waktu tunda 1,2 s. Sebaliknya, jika gangguan tanah terjadi di dalam tangki trafo dekat netral, REF trip instan dalam 20 ms jauh sebelum SBEF sempat berhitung. Latihan: Mengapa rele 51G tidak boleh disetel instan (0 ms)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kurva IDMT standar IEC 60255-151 untuk penyulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas zona REF dengan koordinasi proteksi gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemasangan rele 51G pada kabel NGR sudah menggantikan kebutuhan proteksi REF 64REF/87N.</p>
  </details>
  <details>
  <summary><h3>C. Cakupan Persentase Belitan yang Terlindungi pada Pembumian Solid vs NGR</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi belitan bintang yang masih terlindungi oleh REF berdasarkan sensitivitas pickup rele dan impedansi pentanahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transformator ber-pentanahan resistansi (NGR) dengan arus batas maksimum I_NGR,max, tegangan pendorong gangguan sebanding linier dengan jarak gangguan x dari titik netral. (Sumber: IEEE Std C37.91-2021, Klausul 4.7)</li>
    <li>Persentase belitan yang terlindungi oleh REF berambang pickup I_set (primer) adalah %Protected = [1 − (I_set / I_NGR,max)] × 100%. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Pada sistem pentanahan langsung (solidly grounded), tegangan pendorong gangguan masih tinggi hingga dekat netral sehingga persentase belitan terlindungi dapat mencapai 85%–95% lebih mudah. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_set = ambang pickup arus primer REF (A); I_NGR,max = arus gangguan tanah penuh di terminal fasa = V_ph / R_NGR (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>%Protected = [1 − (I_set / I_NGR,max)] × 100%. (Makin kecil I_set, makin besar bagian belitan dekat netral yang terlindungi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sisi 20 kV transformator dibumikan melalui NGR 40 Ω sehingga I_NGR,max = 11.547 / 40 = 288,7 A. Jika CT fasa/netral berasio 300/1 A dan REF disetel pickup 10% (30 A primer), maka fraksi belitan terlindungi adalah [1 − (30 / 288,7)] × 100% = 89,6% (hanya 10,4% terbawah dekat netral yang tidak tercover). Jika pickup dinaikkan menjadi 30% (90 A), cakupan turun menjadi 68,8%. Latihan: Tentukan I_set maksimum agar sedikitnya 85% belitan terlindungi pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan reaktansi bocor kecil bagian bawah belitan pada pendekatan linier pembumian NGR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur utama evaluasi sensitivitas desain REF di Bab 9 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang pickup REF terlalu tinggi (misal 40%–50% I_NGR,max) sehingga hampir setengah belitan dekat netral kehilangan proteksi.</p>
  </details>
  <details>
  <summary><h3>D. REF pada Sisi Belitan HV vs Sisi LV Transformator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pertimbangan arus gangguan maksimum, rasio CT, dan metode pembumian pada penempatan REF sisi HV dan LV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi HV 150 kV atau 500 kV umumnya ditanahkan langsung (solidly grounded) sehingga memiliki arus gangguan tanah eksternal sangat besar (bisa 15–40 kA) dan menuntut kestabilan saturasi CT tinggi. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Sisi LV 20 kV distribusi di Indonesia umumnya ditanahkan melalui NGR (12 Ω, 40 Ω, atau 500 Ω) sehingga arus gangguan tanah terbatas namun menuntut sensitivitas pickup sangat rendah. (Sumber: SPLN T5.002-1 / Praktik PLN)</li>
    <li>Oleh sebab itu pada satu transformator tenaga 150/20 kV yang sama, metode dan parameter setting REF sisi HV sering berbeda dari sisi LV. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solidly grounded = pentanahan langsung tanpa resistor; Resistance grounded = pentanahan melalui NGR/NER.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ganda: Sisi HV fokus utama pada stabilitas through-fault (arus besar); Sisi LV ber-NGR fokus utama pada sensitivitas (arus kecil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 60 MVA 150/20 kV, sisi HV 150 kV (solid) memakai arus eksternal desain 20 kA dengan CT 300/1 A (high-impedance V_k tinggi atau low-impedance biased), sedangkan sisi LV 20 kV (NGR 40 Ω, I_max = 289 A) memerlukan pickup sangat peka sekitar 30–60 A primer. Latihan: Mengapa memakai CT LV 2.000/1 A untuk REF NGR 40 Ω justru menurunkan sensitivitas cakupan belitan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem distribusi dengan kompensasi kumparan Petersen (resonant grounding).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung studi kasus desain REF pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan CT fasa berasio 2.000/1 A yang sama untuk perhitungan REF NGR 40 Ω (289 A) tanpa mengecek apakah rele mampu mendeteksi arus sekunder 0,015 A.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan: High-Impedance (64REF) vs Low-Impedance (87N)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan gambaran awal kriteria pemilihan antara kedua arsitektur REF sebelum dibahas rinci pada Bab 8–11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>High-impedance REF (64REF) menggunakan resistor penstabil seri berimpedansi tinggi sehingga sangat stabil terhadap saturasi CT eksternal namun membutuhkan CT khusus identik (kelas PX) khusus untuk fungsi tersebut. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Low-impedance REF (87N) merupakan elemen numerik terintegrasi di dalam IED 87T yang dapat berbagi CT dengan proteksi lain, mendukung rasio CT berbeda, dan menggunakan kurva bias/deteksi saturasi perangkat lunak. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Secara umum, 64REF unggul pada kecepatan dan ketangguhan historis gardu induk dengan CT dedicated, sedangkan 87N lebih ekonomis dan fleksibel untuk retrofit maupun sistem IED modern. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_stab = resistor penstabil eksternal seri (Ω) pada skema high-impedance; Metrosil = varistor pembatas tegangan lebih (NLP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria cepat: CT dedicated identik PX + butuh stabilitas analog mutlak → High-Impedance (64REF); CT dipakai bersama + rasio fasa/netral berbeda → Low-Impedance (87N).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek retrofit gardu induk lama yang hanya memiliki satu inti CT proteksi 5P20 (dibagi dengan 87T dan 51) memilih 87N low-impedance terintegrasi di IED 87T baru, sementara pembangunan gardu baru 500 kV dengan inti CT PX khusus memilih 64REF high-impedance. Latihan: Sebutkan 2 komponen eksternal wajib yang terdapat pada panel 64REF tetapi tidak diperlukan pada 87N.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian rumus kedua metode dibahas masing-masing pada Bab 8–9 dan Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghantar pembaca ke pembahasan mendalam High-Impedance REF di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor penstabil high-impedance eksternal pada terminal input rele numerik yang dikonfigurasi sebagai 87N low-impedance.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Restricted Earth Fault Impedansi Tinggi (High-Impedance 64REF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja, perhitungan resistor penstabil (R_stab), proteksi tegangan lebih Metrosil (NLP), dan verifikasi sensitivitas arus primer pada skema 64REF.</p>
  <details>
  <summary><h3>A. Prinsip Pembatasan Arus pada CT Jenuh Menggunakan Impedansi Tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara rangkaian listrik mengapa penambahan resistor seri R_stab memaksa arus kesalahan mengalir melalui CT yang jenuh bukan melalui rele.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan tanah eksternal menjenuhkan salah satu CT fasa, impedansi cabang rele yang sangat tinggi (R_stab ratusan hingga ribuan ohm) memaksa hampir seluruh arus gangguan melewati impedansi rendah loop CT yang jenuh. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Selama tegangan stabilisasi V_s melintasi cabang rele dijaga di atas tegangan maksimum jatuh di loop CT jenuh, arus yang bocor ke elemen rele tetap di bawah ambang pickup sehingga rele stabil sempurna. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Sebaliknya, saat gangguan tanah internal terjadi, CT tidak ada yang saling meniadakan sehingga tegangan tinggi seketika terbangkitkan melintasi R_stab dan langsung memicu trip dalam kurang dari 15–20 ms. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_stab = resistor penstabil seri (Ω); V_s = tegangan stabilisasi desain (V); I_r = arus setting rele (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_stab = (V_s / I_r) − R_relay, dengan R_relay umumnya sangat kecil dibandingkan R_stab sehingga R_stab ≈ V_s / I_r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berdasarkan perhitungan through-fault Bab 2B diperoleh V_s = 59 V (dipilih aman V_set = 65 V). Jika digunakan rele tegangan/arus REF dengan arus kerja nominal I_r = 0,05 A (50 mA), maka resistor penstabil yang dibutuhkan adalah R_stab = 65 / 0,05 = 1.300 Ω. Daya panas sesaat saat gangguan internal wajib ditahan oleh resistor daya atau dibatasi Metrosil. Latihan: Hitung R_stab jika V_set = 80 V dan I_r = 0,04 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail wiring pengaman relay kontak keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai langsung hasil tegangan V_s Bab 2B untuk menghitung komponen panel 64REF.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor penstabil dengan nilai ohm terlalu kecil sehingga arus spill gangguan eksternal melompat ke rele dan memicu trip palsu.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Tegangan Lebih Nonlinear (Metrosil / Varistor) pada 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan dan batas rating Metrosil untuk memangkas lonjakan tegangan ribuan volt saat gangguan tanah internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika gangguan tanah internal berarus besar terjadi pada skema high-impedance, CT ideal memaksa seluruh arus melewati R_stab yang besar sehingga tegangan puncak dapat melonjak mencapai beberapa kilovolt (merusak isolasi kabel dan rele). (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Resistor nonlinear Metrosil (NLP) dipasang paralel terhadap rangkaian rele + R_stab untuk menjepit (clamp) tegangan puncak aman di bawah ~1,5–3 kV sambil tetap berimpedansi sangat tinggi pada tegangan normal. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Karakteristik Metrosil mengikuti hukum pangkat I = (V / C)^(1/β) atau V = C · I^β (dengan β tipikal 0,25). (Sumber: IEEE Std C37.91-2021; Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V = C · I^β; C = konstanta rating Metrosil (biasanya 450 atau 900); β ≈ 0,25 (eksponen nonlinearitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih konstanta C agar arus bocor Metrosil pada tegangan setting stabilisasi V_set sangat kecil (tidak mengganggu sensitivitas gangguan internal minimum) namun tegangan puncak saat arus gangguan internal maksimum dibatasi di bawah 2–3 kV puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Metrosil dengan C = 450 dan β = 0,25 pada gangguan internal arus puncak I_f,peak = 20 A membatasi tegangan menjadi V_peak = 450 × (20)^0,25 = 450 × 2,115 = 951,6 V puncak (sangat aman bagi isolasi panel 2 kV!). Sementara pada tegangan normal V_set = 65 V, arus bocor Metrosil nyaris nol (~(65/450)^4 ≈ 0,00044 A = 0,44 mA). Latihan: Hitung V_peak pada arus internal puncak 10 A untuk Metrosil C = 450, β = 0,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguraikan karakter elektrik dasar Metrosil; pemilihan SKU pabrikan mengikuti katalog spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi desain panel high-impedance Bab 8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pemasangan Metrosil paralel pada rangkaian 64REF sehingga isolasi panel dan gulungan rele terbakar saat gangguan tanah internal pertama terjadi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Sensitivitas Arus Gangguan Primer Minimum (Effective Setting)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus gangguan primer minimum sesungguhnya dengan memperhitungkan arus eksitasi keempat CT dan arus bocor Metrosil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus primer minimum yang mampu mengoperasikan 64REF lebih besar dari sekadar I_r × CTR karena arus internal turut terserap untuk mengeksitasi tiga CT fasa, satu CT netral, dan Metrosil. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.2)</li>
    <li>Rumus standar IEC/IEEE: I_op,pri = CTR × (I_r + n · I_e + I_m), dengan n = jumlah CT paralel (4 untuk 3 fasa + 1 netral), I_e = arus eksitasi per CT pada V_set, dan I_m = arus bocor Metrosil pada V_set. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Penggunaan CT kelas PX berarus eksitasi kecil (misal I_e ≤ 10–30 mA pada V_set) menjaga nilai I_op,pri tetap sangat rendah sehingga cakupan belitan tetap tinggi. (Sumber: IEC 61869-2:2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n = 4 (jumlah CT yang terhubung paralel: R, S, T, dan N); I_e = arus eksitasi masing-masing CT pada tegangan V_set (A); I_m = arus bocor Metrosil pada V_set (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_op,pri = CTR × (I_r + 4 · I_e + I_m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem memakai 4 CT 300/1 A (PX), I_r = 0,05 A, I_e = 0,015 A pada V_set = 65 V, dan I_m = 0,0005 A. Maka arus operasi primer aktual: I_op,pri = 300 × (0,05 + 4 × 0,015 + 0,0005) = 300 × 0,1105 = 33,15 A primer. Pada trafo ber-NGR 40 Ω (I_max = 288,7 A), persentase belitan terlindungi adalah [1 − (33,15/288,7)] × 100% = 88,5%. Latihan: Hitung I_op,pri jika CT lama yang kurang baik memiliki I_e = 0,06 A per CT.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk rangkaian 4 CT paralel identik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data kurva magnetisasi Bab 2A ke jaminan persentase proteksi Bab 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sensitivitas REF hanya dari nilai dial I_r × CTR tanpa menjumlahkan arus eksitasi keempat CT paralel.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Disipasi Energi Sesaat dan Kontinu Resistor Penstabil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan rating daya watt resistor penstabil (R_stab) mencukupi selama gangguan tanah internal tanpa terbakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat gangguan internal terjadi, tegangan dijepit oleh Metrosil pada V_peak (misal ~950 V puncak ≈ 670 V RMS) sehingga resistor R_stab menyerap daya sesaat sebesar P = V_RMS² / R_stab. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Karena gangguan segera diputus oleh trip 64REF dalam waktu kurang dari 0,1–0,2 detik, resistor tidak perlu berating kontinu penuh melainkan cukup menahan energi termal sesaat (short-time rating ~1–3 detik). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Kegagalan pemutusan atau pemilihan rating watt terlalu kecil dapat membakar resistor penstabil menjadi open-circuit yang melumpuhkan REF. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_fault = V_RMS² / R_stab (W); E_therm = P_fault × t_clear (J).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tegangan gangguan internal V_RMS ≈ 0,707 × V_peak (pendekatan gelombang terjepit): periksa daya P_fault dan pastikan durasi tahan termal pabrikan resistor ≥ 1 detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan R_stab = 1.300 Ω dan tegangan dijepit Metrosil pada 670 V RMS, daya sesaat pada resistor adalah P_fault = 670² / 1.300 = 345 W. Dengan pemutusan instan t = 0,08 s, energi termal yang masuk hanya 345 × 0,08 = 27,6 Joule sehingga resistor wirewound berating kontinu 50 W / singkat 500 W tahan aman. Latihan: Hitung energi termal (J) apabila terjadi kegagalan PMT sehingga gangguan baru padam dalam 0,5 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pendinginan lemari panel proteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup komponen fisik wajib di panel 64REF.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai resistor film karbon 1/4 watt papan elektronik biasa sebagai resistor penstabil R_stab.</p>
  </details>
  <details>
  <summary><h3>E. Supervisi Rangkaian Terbuka (CT Supervision) pada High-Impedance 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami risiko tegangan tinggi terbuka dan metode pemantauan kontinuitas rangkaian CT paralel 64REF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika salah satu kabel sekunder CT terbuka (open circuit) saat beban normal tak seimbang atau gangguan ringan, seluruh arus mengalir ke R_stab dan dapat membangkitkan tegangan tinggi serta trip palsu. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Deteksi CT supervision (CTS) pada skema high-impedance memantau tegangan diferensial rendah di bawah ambang trip (misal 5%–10% V_set) selama waktu tunda 1–3 detik untuk membunyikan alarm. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Skema pengawatan harus memastikan arus pengujian atau pelepasan CT selalu di-shorting terlebih dahulu pada test block. (Sumber: IEEE Std C37.110-2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTS = CT Supervision (pemantau gangguan kawat terbuka pada rangkaian CT); V_CTS = tegangan ambang alarm CTS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Logika CTS sederhana: jika V_diff > V_CTS (di bawah V_set) bertahan > t_CTS (misal 2,0 detik) → kirim alarm 'CT Open / Supervision' ke SCADA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan V_set = 65 V, elemen CTS disetel pada 6,5 V (10%) dengan tunda waktu 2,0 detik. Ketika satu kawat CT fasa putus akibat getaran di marshalling kiosk saat terdapat ketidakseimbangan beban 12 A primer, tegangan naik melampaui 8 V dan membunyikan alarm pemeliharaan sebelum berkembang menjadi gangguan besar. Latihan: Mengapa alarm CTS harus diberi tunda waktu minimal beberapa detik?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas relay pemutus hubung singkat otomatis (CT shorting relay).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keandalan 64REF menuju pembandingan dengan 87N low-impedance pada Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur elemen CTS pada tunda waktu 0 ms sehingga lonjakan gangguan singkat eksternal ikut memicu alarm CT putus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Restricted Earth Fault Impedansi Rendah (Low-Impedance 87N)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja 87N berbasis mikroprosesor numerik, persamaan arus diferensial & penahan, fleksibilitas rasio CT tidak identik, serta keamanan terhadap saturasi.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Numerik dan Fleksibilitas Berbagi CT (Shared CT)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan arsitektur low-impedance 87N yang terintegrasi di dalam IED diferensial 87T tanpa memerlukan resistor penstabil eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Low-impedance REF (87N) memasukkan arus ketiga fasa (I_A, I_B, I_C) dan arus CT netral (I_N) ke terminal input ADC terpisah di dalam rele numerik tanpa menghubungkan keempat CT secara paralel fisik. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Karena tidak diparalel secara fisik, CT fasa dapat berbagi fungsi dengan 87T, 51, atau meteran sekaligus mendukung perbedaan rasio CT antara sisi fasa dan sisi netral melalui koreksi perangkat lunak. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Hal ini secara drastis mengurangi biaya instalasi, kebutuhan jumlah inti CT pada bushing transformator, serta menghilangkan kebutuhan resistor R_stab dan Metrosil eksternal. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87N = Low-Impedance Restricted Earth Fault; I_res = I_A + I_B + I_C (dihitung secara digital di dalam IED).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi perangkat lunak: I_res,pu = (I_A + I_B + I_C) / I_nom,basis; I_N,pu = I_N / I_nom,basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah transformator 60 MVA, 150/20 kV memakai CT fasa sisi 20 kV rasio 2.000/1 A (dipakai bersama 87T) dan CT netral pada jalur NGR rasio 400/1 A. Dengan 87N low-impedance numerik, keduanya langsung masuk ke terminal terpisah dan dinormalisasi oleh perangkat lunak sehingga tidak perlu mengganti CT fasa menjadi 400/1 A. Latihan: Sebutkan 2 keuntungan utama 87N dibandingkan 64REF pada proyek retrofit transformator lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol komunikasi IEC 61850 untuk berbagi nilai arus digital (Sampled Values).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif modern bagi skema high-impedance Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan skema 87N tetap membutuhkan resistor penstabil eksternal R_stab seperti halnya 64REF.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Arus Operasi dan Arus Bias (Penahan) pada 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami dua pendekatan utama perhitungan I_diff dan I_rest pada algoritma 87N numerik pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus operasi (diferensial) 87N selalu didefinisikan sebagai besar penjumlahan vektor arus residual fasa dan arus netral: I_op = |I_res + I_N|. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Untuk arus bias/penahan (restraint), pabrikan menggunakan formula seperti I_rest = (|I_res| + |I_N|)/2 atau I_rest = max(|I_A|, |I_B|, |I_C|, |I_N|) guna menekan risiko salah trip saat saturasi CT fasa akibat gangguan fasa-fasa eksternal besar. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
    <li>Pada gangguan fasa-fasa atau tiga fasa eksternal berarus sangat besar, nilai I_N = 0 namun ketidakseimbangan saturasi CT fasa dapat memunculkan I_res palsu; oleh karena itu penggunaan bias arus fasa maksimum sangat efektif menjaga stabilitas. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_op = |3·I_0 + I_N|; I_rest = arus penahan berbasis jumlah magnitudo atau maksimum arus fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karakteristik tipikal: I_op > I_set,min (umumnya 0,05–0,10 p.u.) DAN I_op > k · I_rest (umumnya slope k = 20%–50%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gangguan eksternal fasa-tanah di sisi 20 kV, I_res = +280 A dan I_N = −280 A (dalam nilai primer) sehingga I_op = 0 A dan I_rest = 280 A. Bila satu CT fasa jenuh menimbulkan galat I_res palsu = 25 A, maka I_op = 25 A sedangkan ambang operasi dengan slope 30% adalah 0,30 × 280 = 84 A sehingga 87N tetap stabil menahan trip. Latihan: Mengapa rele 87N tetap bisa menahan trip pada gangguan 3-fasa eksternal berat meskipun salah satu CT fasa mengalami saturasi parsial?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian formula eksak I_rest wajib selalu diverifikasi pada buku manual IED masing-masing merek.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip kurva bias Bab 5 ke aplikasi proteksi netral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang pickup 87N tanpa memeriksa definisi basis arus (apakah mengacu ke I_nom trafo atau rasio primer CT fasa/netral).</p>
  </details>
  <details>
  <summary><h3>C. Uji Arah Sudut Fasa (Directional Check) pada Algoritma 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara rele 87N modern memakai sudut fasa antara I_res dan I_N sebagai filter keamanan tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan tanah eksternal, arus I_res dan I_N selalu berlawanan fasa (sudut θ ≈ 180°) karena keduanya merupakan arus gangguan yang sama yang masuk dan keluar zona. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada gangguan tanah internal dengan suplai dari dua sisi (paralel), I_res dan I_N berada hampir sefase (sudut θ ≈ 0°). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Algoritma 87N direksional memblokir trip apabila terdeteksi sudut mendekati 180° walaupun terjadi ketidaksamaan magnitudo akibat saturasi CT. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ = sudut fasa antara fasor 3·I_0 (I_res) dan fasor arus netral I_N (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi izin trip direksional: trip diizinkan bila |θ| < ~90°–110° (atau apabila salah satu magnitudo arus hampir nol pada suplai radial murni).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat gangguan tanah eksternal di busbar 150 kV, I_res = 12 kA∠0° dan I_N = 9,2 kA∠175° (akibat saturasi CT fasa). Walaupun selisih magnitudo mencapai 2,8 kA (seolah ada I_op besar), sudut fasa θ = 175° langsung dideteksi sebagai gangguan eksternal sehingga trip diblokir. Latihan: Apa yang terjadi pada logika direksional ini jika terdapat kesalahan pemasangan polaritas CT netral sebesar 180°?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fungsional direksional 87N.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat stabilitas through-fault Subbab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik kabel CT netral tanpa memeriksa sudut fasa saat load/injection test sehingga justru memblokir gangguan internal dan meloloskan gangguan eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Kepekaan 87N terhadap Rasio CT Berbeda Jauh (Mismatch Limit)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi batas praktis perbedaan rasio antara CT fasa dan CT netral pada sistem pembumian NGR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Walaupun 87N numerik mendukung perbedaan rasio CT secara matematis, rasio yang terlampau ekstrem (misal CT fasa 2.000/1 A vs CT netral 200/1 A, rasio 10:1) menurunkan resolusi pembacaan arus gangguan kecil pada input CT fasa. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Banyak pabrikan merekomendasikan rasio perbandingan CT fasa terhadap CT netral sebaiknya tidak melebihi kisaran 4:1 hingga 5:1 agar akurasi ADC dan sudut fasa tetap optimal. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Untuk transformator distribusi dengan arus NGR sangat kecil (misal 40 A maksimum), lebih disarankan memakai Core Balance CT (CBCT) khusus di ketiga kabel fasa keluaran bila memungkinkan. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mismatch ratio = CTR_fasa / CTR_netral; CBCT = Core Balance Current Transformer (CT lingkar tunggal penangkap 3I_0 langsung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika CTR_fasa = 2.000/1 A dan arus gangguan NGR hanya 100 A primer, arus sekunder per fasa hanya 0,05 A (5% I_n), rawan terpengaruh galat kuantisasi/sudut CT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah trafo 60 MVA 150/20 kV dengan NGR 40 Ω (289 A max) awalnya memakai CT fasa 2.000/1 A dan CT netral 300/1 A (mismatch = 6,67:1). Dengan mengganti salah satu inti atau menambah CBCT rasio 300/1 A pada tiga kabel fasa LV, resolusi deteksi meningkat hampir tujuh kali lipat. Latihan: Mengapa Core Balance CT (CBCT) bebas dari kesalahan ketidakseimbangan tiga CT fasa terpisah?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain dimensi mekanis CBCT untuk kabel daya berdiameter besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan rekayasa penting saat menentukan rasio CT di proyek baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resolusi arus sekunder kecil di sisi CT fasa saat memadukan 87N dengan sistem pentanahan NGR berarus rendah.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Perbandingan Lengkap: High-Impedance 64REF vs Low-Impedance 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan perbandingan teknis side-by-side kedua metode REF untuk membantu pengambilan keputusan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>64REF (High-Impedance) unggul pada kecepatan (≤ 15 ms), imunitas analog tinggi terhadap saturasi CT, dan kesederhanaan filosofi tanpa algoritma perangkat lunak kompleks. (Sumber: IEEE Std C37.91-2021)</li>
    <li>87N (Low-Impedance) unggul pada efisiensi biaya, kemampuan berbagi CT (shared CT), toleransi terhadap perbedaan rasio CT, serta ketersediaan perekam gangguan COMTRADE terintegrasi. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Kedua metode memberikan keandalan tinggi apabila diterapkan sesuai prasyarat CT, pengawatan, dan pengujian komisioning masing-masing. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter perbandingan: Kebutuhan CT, Rasio CT, Komponen eksternal, Kecepatan trip, dan Kemampuan berbagi inti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan praktis: Gardu baru 150/500 kV dengan inti CT PX dedicated → 64REF atau 87N keduanya sangat baik; Proyek retrofit dengan keterbatasan inti CT → 87N low-impedance.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ringkasan matriks menunjukkan untuk trafo 30 MVA yang sudah terpasang inti CT 5P20 bersama rele 87T, penggunaan 87N menghemat biaya pemadaman panjang dan pengadaan 4 unit CT baru sekaligus tetap melindungi lebih dari 85% belitan. Latihan: Sebutkan 3 perbedaan utama persyaratan CT antara 64REF dan 87N.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup inti teori komparatif kedua metode REF.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke penerapan praktis komisioning, pengujian, dan studi kasus Bab 10–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan terminologi serta metode perhitungan resistor stabilisasi 64REF ke dalam dokumen setting rele 87N.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penempatan CT dan Zonasi REF pada Konfigurasi Belitan Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemasangan CT dan cakupan REF pada auto-transformator, transformator tiga belitan, transformator dengan OLTC sisi netral, serta trafo paralel.</p>
  <details>
  <summary><h3>A. Zonasi REF pada Auto-Transformator dengan Belitan Common & Seri</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi CT HV, CT MV, dan CT netral pada auto-transformator interbus 500/150 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada auto-transformator, belitan seri dan common terhubung secara galvanis langsung sehingga arus gangguan tanah mengalir lintas kedua sisi tegangan HV dan MV. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.3)</li>
    <li>Oleh karena itu proteksi REF pada auto-transformator harus menjumlahkan ketiga arus: residual CT sisi HV (3I_0,HV), residual CT sisi MV (3I_0,MV), dan arus CT netral bersama (I_N). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada skema high-impedance auto-trafo, rasio seluruh CT HV, MV, dan netral wajib sama persis agar keseimbangan ampere-lilitan terjaga. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_diff,autoREF = |3·I_0,HV + 3·I_0,MV + I_N|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gangguan tanah eksternal di sisi 150 kV maupun 500 kV, jumlah vektor ketiga arus netral/residual tersebut selalu mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auto-trafo 500/150 kV mengalami gangguan tanah eksternal di bus 150 kV dengan arus 3I_0,MV = 12 kA keluar, dipasok 3I_0,HV = −4 kA masuk dari sistem 500 kV dan I_N = −8 kA dari pentanahan netral. Maka jumlah diferensial |−4 + 12 − 8| = 0 kA sehingga REF tetap stabil. Latihan: Mengapa memakai REF sisi 150 kV saja tanpa menyertakan CT sisi 500 kV akan membuat auto-trafo salah trip setiap ada gangguan tanah di 500 kV?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi belitan tersier delta pada auto-transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan arsitektur Bab 3D ke proteksi tanah auto-transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio CT HV berbeda dari CT MV pada skema high-impedance auto-trafo.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan CT pada Transformator dengan Earthing Transformer di Dalam Zona</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun skema penempatan CT yang benar agar gangguan tanah eksternal melalui trafo bantu pembumian tidak memicu trip salah REF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila sisi belitan utama berhubung delta dan ditanahkan melalui zig-zag earthing transformer di luar tangki, CT fasa REF harus ditempatkan sedemikian rupa sehingga mencakup hubungan antara trafo utama dan earthing trafo secara tepat. (Sumber: IEEE Std C37.91-2021, Klausul 4.7.4)</li>
    <li>Salah menempatkan CT fasa di sisi jaringan setelah earthing transformer menyebabkan arus gangguan tanah eksternal tampak seolah terjadi di dalam zona. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Alternatifnya, pasang proteksi REF khusus (87N/64REF) tersendiri untuk unit earthing transformer itu sendiri dengan CT di ketiga fasa masuk dan CT di kaki netral zig-zag. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zig-zag earthing transformer = transformator pembumian tiga fasa berimpedansi urutan nol rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas zona REF terpisah: Zona Trafo Utama (dibatasi CT 87T) dan Zona Earthing Transformer (dibatasi CT fasa masuk zig-zag + CT netral NGR zig-zag).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada trafo 150/20 kV YNd5, sisi delta 20 kV terhubung ke zig-zag earthing transformer 20 kV ber-NGR 40 Ω. Pemasangan CT fasa 300/1 A tepat di leher masuk zig-zag ditambah CT netral 300/1 A di NGR menghasilkan zona REF independen yang sangat peka bagi belitan zig-zag tanpa mengganggu stabilitas 87T utama. Latihan: Apa akibat jika CT netral NGR zig-zag dihubungkan ke 87N sisi 150 kV?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain impedansi urutan nol internal belitan zig-zag.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan Bab 3E khusus dari sudut pandang REF.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kaki netral earthing transformer ke dalam skema REF tanpa menyertakan ketiga CT fasa earthing transformer itu sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi REF pada Transformator yang Diparalelkan dengan Satu NGR Bersama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung masalah pembagian arus balik tanah ketika dua transformator beroperasi paralel dan membagi satu titik netral/NGR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika dua transformator beroperasi paralel dengan dua NGR terpisah, masing-masing unit memiliki arus netral sendiri yang jelas terukur oleh CT netral masing-masing. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Jika dua transformator diparalelkan melalui satu NGR bersama (shared NGR), gangguan tanah internal pada Trafo #1 akan menarik arus balik melalui busbar paralel sehingga pengaturan CT netral wajib ditempatkan sebelum titik penggabungan netral kedua trafo. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Penempatan satu CT tunggal di bawah titik gabung NGR menghancurkan selektivitas karena kedua trafo akan melihat arus netral gabungan yang sama. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shared NGR = satu resistor pentanahan netral yang digunakan bersama oleh dua transformator paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas: CT netral REF wajib dipasang pada koneksi netral MASING-MASING transformator di sisi hulu sebelum bergabung menuju NGR bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo #1 dan Trafo #2 beroperasi paralel menuju satu NGR bersama 20 Ω. Masing-masing trafo dipasangi CT netral 400/1 A tersendiri sebelum titik sambung NGR. Saat gangguan tanah terjadi di dalam Trafo #1, hanya REF Trafo #1 yang melihat arus ketidakseimbangan dan trip selektif, sementara Trafo #2 tetap menyalurkan beban. Latihan: Apa yang terjadi bila CT netral bersama diletakkan di antara titik gabung dan bumi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skema pengoperasian sakelar netral otomatis (neutral earthing switch).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga selektivitas pemadaman N-1 pada gardu induk dua transformator paralel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung dua titik netral trafo ke satu CT tunggal di kaki NGR bersama untuk menghemat satu unit CT.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Pemutus Tenaga Terbuka (Open Breaker) pada Zona REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan proteksi REF tetap bekerja instan ketika PMT sisi fasa terbuka namun titik netral transformator masih terhubung ke sistem atau sumber balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transformator YNyn dengan suplai ganda, ketika PMT LV terbuka akibat gangguan di bus LV, belitan LV masih dapat terinduksi tegangan dan memasok arus gangguan tanah internal jika titik netralnya tetap terhubung bumi. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada kondisi tersebut I_res = 0 sementara I_N ≠ 0 sehingga REF langsung bekerja cepat tanpa memerlukan arus fasa pembanding dari sisi PMT yang terbuka. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Begitu pula saat pengujian energisasi tanpa beban (no-load energization), REF aktif penuh memantau apabila terjadi kegagalan isolasi belitan ke tangki saat PMT sisi beban masih terbuka. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>No-load energization = pemberian tegangan transformator dari sisi sumber saat sisi beban terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi no-load (I_res = 0), setiap gangguan tanah di belitan bintang langsung menghasilkan I_diff,REF = I_N dan memicu trip instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat transformator 150/20 kV baru selesai perbaikan dan dienergisasi dari sisi 150 kV (PMT 20 kV terbuka), terdapat sisa klem isolasi rusak di fasa S sisi 150 kV. Karena PMT 20 kV terbuka, 87T merasakan arus dari 150 kV, sementara REF 150 kV langsung mendeteksi I_N yang besar dan memutus unit dalam 18 ms. Latihan: Mengapa fitur blokir arus beban rendah tidak pernah diterapkan pada REF?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku zona unit REF saat PMT sisi beban terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi keandalan saat energisasi awal Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan sementara proteksi REF selama energisasi tanpa beban hanya karena takut terjadi trip palsu inrush.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan CT di Bushing Turret vs Switchgear Kubikel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan lebar zona lindung ketika CT fasa REF terletak di dalam bushing transformator terhadap di dalam kubikel 20 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CT bushing transformator menempatkan zona REF tepat di ujung tangki transformator, sehingga gangguan pada kabel daya antara trafo dan switchgear 20 kV tidak masuk ke zona REF trafo. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Bila CT fasa REF diletakkan di dalam kubikel incoming 20 kV, kabel daya penghubung sepanjang 10–30 meter turut terlindungi oleh kecepatan instan REF transformator. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Semakin panjang jarak kabel antara trafo dan switchgear, semakin besar pula resistansi kabel kontrol sekunder (R_lead) yang harus diperhitungkan pada kestabilan high-impedance 64REF. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zone overlap = tumpang tindih zona CT agar tidak terdapat titik buta (blind spot) di antara busbar dan transformator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip overlap standar: selalu silangkan batas CT proteksi trafo dan CT proteksi incoming/busbar agar area di atas PMT tercakup oleh setidaknya satu proteksi instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel power 20 kV dari trafo 60 MVA ke kubikel incoming sepanjang 25 meter mengalami tembus isolasi tanah. Karena CT fasa REF berada di kubikel incoming, REF 20 kV trip dalam 20 ms dan membatasi kerusakan busur listrik di ruang kabel bawah tanah. Latihan: Sebutkan satu dampak negatif bila jarak kubikel sangat jauh (misal 150 meter) terhadap kebutuhan V_k CT pada skema 64REF.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar instalasi kabel tegangan menengah 20 kV.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan topologi CT sebelum masuk ke pengujian injeksi sekunder pada Bab 11–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan CT fasa di dalam tangki dan CT incoming di sisi kabel sehingga area terminasi kabel di antara keduanya menjadi titik buta tanpa proteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Stabilitas Gangguan Eksternal (Through-Fault) dan Saturasi CT</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis perilaku rele diferensial dan REF pada gangguan eksternal berarus besar, faktor X/R tinggi, serta mekanisme pemblokiran saturasi.</p>
  <details>
  <summary><h3>A. Pengaruh Komponen DC dan Rasio X/R terhadap Saturasi Asimetris</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor perbesaran kebutuhan inti CT akibat komponen DC meluruh saat hubung singkat eksternal dekat busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus hubung singkat asimetris mengandung komponen DC yang meluruh dengan konstanta waktu τ = X / (ω · R). (Sumber: IEEE Std C37.110-2007, Klausul 5)</li>
    <li>Di sisi sekunder transformator daya maupun terminal generator, rasio X/R sangat tinggi (bisa 20–60) sehingga komponen DC bertahan lama dan mempercepat saturasi asimetris CT. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Ketika hanya satu sisi CT yang jenuh sementara sisi lawan tetap linier, selisih gelombang terpotong langsung membentuk arus diferensial palsu I_diff. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>τ_p = X / (2 · π · f · R) (s); K_td = faktor ukuran transien CT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f = 50 Hz: ω = 314,16 rad/s; τ_p = (X/R) / 314,16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada busbar 150 kV di dekat pembangkit dengan rasio X/R = 25 (f = 50 Hz), konstanta waktu DC adalah τ_p = 25 / 314,16 = 0,0796 s (79,6 ms ≈ 4 siklus). Dengan konstanta waktu sebesar ini, fluks DC di inti CT meningkat hingga melampaui 25 kali fluks nominal AC sebelum meluruh, sehingga risiko maloperasi 87T sangat tinggi bila tidak didukung Slope 2 dan algoritma saturasi. Latihan: Hitung τ_p (ms) untuk generator dengan X/R = 45 pada frekuensi 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan saturasi kurva histeresis Jiles-Atherton penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan latar belakang teknis di balik Slope 2 (Bab 5C) dan tegangan lutut V_k (Bab 2B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio CT tetap akurat penuh hanya karena arus gangguan simetris berada di bawah 20 × I_n tanpa memeriksa faktor X/R.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Kasus CT Saturasi Parsial pada Gangguan Fasa-Fasa Eksternal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mekanisme timbulnya arus residual palsu (false 3I_0) ketika hanya satu dari tiga CT fasa mengalami saturasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan fasa-fasa eksternal murni, jumlah vektor arus ketiga fasa primer bernilai nol (I_A + I_B + I_C = 0) dan arus netral I_N = 0. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Namun apabila CT fasa A jenuh lebih cepat dibandingkan CT fasa B, gelombang arus sekunder fasa A terpotong sehingga menghasilkan I_res = I_A + I_B + I_C ≠ 0! (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada skema 64REF high-impedance, tegangan stabilisasi V_s tetap menahan trip selama V_k CT memadai; pada 87N low-impedance, penahan bias arus fasa maksimum (max(|I_A|,|I_B|,|I_C|)) mencegah trip salah. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>False residual current = arus 3·I_0 semu akibat ketidaksamaan saturasi antar-CT fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gangguan 2-fasa eksternal A-B: I_B,pri = −I_A,pri dan I_N = 0. Jika CT A kehilangan 30% puncak gelombang akibat saturasi, muncul I_res,palsu = 0,30 · |I_A|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan fasa A–B di busbar luar membawa arus 10 kA pada CT 1.000/1 A (10 A sec). Karena remanensi berbeda, CT A jenuh dan hanya terbaca 7 A sedangkan CT B terbaca −10 A. Muncul I_res palsu = 3 A (30% I_fault) padahal I_N = 0 A. Pada 87N ber-bias arus fasa maksimum (I_rest = 10 A) dengan Slope 40%, ambang trip adalah 4,0 A > 3,0 A sehingga rele tetap stabil. Latihan: Apa yang terjadi jika rele 87N tersebut hanya memakai bias |I_N| saja tanpa bias arus fasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dampak saturasi CT fasa terhadap REF; proteksi 87B busbar berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa pemilihan definisi I_rest di Bab 9B sangat krusial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi stabilitas REF hanya pada gangguan satu fasa ke tanah sambil mengabaikan skenario gangguan 2-fasa/3-fasa eksternal berarus sangat besar.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kestabilan Melalui Arus (Through-Fault Stability Testing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keandalan rele 87T dan 87N/64REF agar tidak trip pada arus tembus maksimum saat komisioning.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kestabilan in-service (load check) memastikan arus diferensial mendekati nol pada beban normal, namun uji ini tidak membuktikan perilaku saat saturasi arus gangguan besar. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada rele numerik, injeksi sekunder mensimulasikan gangguan eksternal simetris (I_1 = −I_2 pada sudut 180°) dengan amplitudo 2–6 p.u. untuk membuktikan titik kerja tetap berada di daerah tahan (restraint region). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Untuk memvalidasi ketahanan transien saturasi CT, pengujian dinamis COMTRADE/EMTP dapat diinjeksikan menggunakan alat uji tiga fasa modern. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Restraint region = daerah aman tidak trip di bawah kurva slope pada bidang I_diff vs I_rest.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan uji cepat: (1) injeksikan I_HV = 5 p.u.∠0° dan I_LV = 5 p.u.∠180° → pastikan tidak trip; (2) perbesar sudut beda fasa perlahan atau perbesar I_HV hingga melintasi kurva Slope 2 → catat titik trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguji menyuntikkan through-fault 4,0 p.u. (sudut 180°) ke rele 87T (I_s1 = 0,25, k_1 = 25%, I_bp = 1,5, k_2 = 60%). Nilai I_diff terukur = 0,02 p.u. (stabil). Selanjutnya fasa HV dinaikkan ke 5,8 p.u. (I_diff = 1,8 p.u., I_rest = 4,9 p.u.) dan rele tetap menahan trip hingga I_diff mencapai batas kurva 2,415 p.u. Latihan: Mengapa pengujian pada arus beban kecil saja tidak cukup memverifikasi kebenaran Slope 2?</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian prosedur injeksi sekunder lengkap dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori stabilitas Subbab 11A–11B ke pengujian laboratorium Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji injeksi gangguan tanah eksternal (I_res = −I_N) saat komisioning 87N/64REF.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penanganan Remanensi CT dan Pemilihan Kelas TPY/TPZ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dampak fluks sisa magnetik pada CT inti tertutup (5P/PX) terhadap CT ber-celah udara kecil (TPY).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CT inti tertutup kelas 5P atau PX dapat menyimpan fluks sisa (remanence) hingga 60%–80% setelah memutus arus asimetris besar. (Sumber: IEEE Std C37.110-2007)</li>
    <li>Jika salah satu CT menyimpan remanensi tinggi sementara CT pasangannya tidak, ketimpangan saturasi terjadi seketika pada siklus pertama gangguan eksternal berikutnya. (Sumber: IEC 61869-2:2012)</li>
    <li>Penggunaan CT kelas TPY (anti-remanence dengan celah udara kecil, fluks sisa < 10%) pada saluran tegangan ekstra tinggi meningkatkan stabilitas 87T secara nyata. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TPY = kelas CT proteksi transien ber-celah udara kecil menurut IEC 61869-2 dengan remanensi ≤ 10%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan ruang fluks tersedia saat polaritas offset DC searah remanensi: CT 5P/PX (remanensi 70%) menyisakan 30% ruang; CT TPY (remanensi 10%) menyisakan 90% ruang (3× lipat lebih besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua transformator paralel di gardu 500 kV menggunakan CT kelas TPY pada bay interbusnya. Setelah gangguan eksternal 35 kA berhasil diputus, fluks sisa inti CT berada di bawah 8% sehingga pada penutupan ulang berikutnya tidak terjadi kejenuhan asimetris dini. Latihan: Apa konsekuensi praktis bila CT kelas TPY dicampur dengan CT kelas 5P biasa pada satu skema REF high-impedance?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik demagnetisasi manual inti CT.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan spesifikasi CT Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur CT ber-celah udara (TPY/TPZ) dan CT inti tertutup (PX) pada satu rangkaian paralel high-impedance 64REF.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Batas Keamanan pada Gangguan Internal Rendah Arus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan bahwa peningkatan stabilitas through-fault (Slope tinggi) tidak mengorbankan kemampuan deteksi gangguan internal berarus kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip utama proteksi diferensial adalah menyeimbangkan Security (tidak trip pada gangguan luar) dan Dependability (selalu trip pada gangguan dalam). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada transformator berbeban penuh yang mengalami gangguan tanah kecil dekat netral atau hubung singkat antar-lilitan berkembang, arus diferensial naik sedikit sementara I_rest tetap 1,0 p.u. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Apabila Slope 1 terlalu curam (misal > 45%), gangguan internal ringan di tengah beban puncak gagal terdeteksi oleh 87T sehingga sangat bergantung pada Buchholz dan REF. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Security vs Dependability = keseimbangan antara mencegah trip salah dan memastikan trip saat gangguan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis Slope 1: jaga di rentang 20%–35% pada 87T (cukup untuk OLTC ±15% + error CT), dan serahkan proteksi saturasi ekstrem pada Slope 2 (50%–70%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beban 1,0 p.u., gangguan internal menghasilkan I_diff = 0,32 p.u. Dengan setting I_s1 = 0,25 p.u. dan Slope 1 k_1 = 25%, ambang trip adalah 0,25 p.u. sehingga gangguan langsung terdeteksi (margin 28%). Jika Slope 1 salah disetel 50%, ambang naik menjadi 0,50 p.u. dan gangguan internal tersebut terlewat! Latihan: Mengapa kurva dual-slope jauh lebih unggul daripada single-slope curam 60%?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup evaluasi stabilitas Bab 11 sebelum beralih ke aplikasi generator & motor pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan sinergi antara 87T, REF (Buku 44), dan Buchholz (Buku 43).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan seluruh slope 87T ke 60% semata-mata untuk menghentikan trip palsu tanpa memperbaiki sumber error rasio atau polaritas CT yang sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Proteksi REF dan Diferensial pada Motor Besar dan Generator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas adaptasi 87M/87G/87N pada motor induksi/sinkron tegangan menengah besar serta generator pembangkit berkapasitas sedang dan besar.</p>
  <details>
  <summary><h3>A. Proteksi Diferensial Motor Besar (ANSI 87M)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip proteksi unit 87 pada motor industri tegangan menengah (≥ 2–5 MW) dengan pilihan tipe biased atau self-balancing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor induksi atau sinkron tegangan menengah besar (6,6 kV / 11 kV) dilindungi oleh rele diferensial 87M terhadap hubung singkat fasa-fasa internal stator yang merusak inti laminasi. (Sumber: IEEE Std C37.96-2012)</li>
    <li>Skema self-balancing differential menggunakan tiga CT jendela (core-balance/window CT) di mana konduktor masuk dan keluar masing-masing fasa melewati satu inti CT yang sama sehingga kebal total terhadap saturasi start motor. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
    <li>Bila kedua ujung belitan tidak dapat disatukan ke satu window CT, digunakan dua set CT identik di sisi switchgear dan kotak terminal netral motor dengan kurva bias 87M. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>87M = Motor Differential Protection; Self-balancing = penjumlahan fluks magnetik langsung pada inti CT jendela.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setting tipikal 87M biased: I_s1 = 0,10–0,15 p.u., k_1 = 15%–20%, k_2 = 50% (untuk menahan arus start motor 6–8 × I_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor pompa boiler 5 MW, 6,6 kV (I_nom = 515 A, I_start = 3.100 A) menggunakan tiga window CT 50/1 A metode self-balancing. Saat start 3.100 A, fluks masuk dan keluar fasa saling meniadakan secara magnetis sehingga arus keluaran sekunder ≈ 0 A, memungkinkan setting pickup instan sangat peka 10 A primer. Latihan: Mengapa metode self-balancing CT lebih kebal terhadap saturasi arus start dibandingkan dua set CT terpisah?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi rotor terkunci (48/51LR) atau ketidakseimbangan arus motor (46).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip 87G Bab 6 ke aplikasi mesin berputar industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu set CT fasa dan satu set CT netral motor dengan kelas/beban berbeda tanpa kurva bias saat start motor berat.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi REF (87N/64REF) pada Generator Ber-Pentanahan Impedansi Rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan penerapan REF pada generator pembangkit skala menengah yang dibumikan melalui NGR rendah (bukan NGT impedansi tinggi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada generator skala kecil-menengah (misal 5–50 MW, 11–13,8 kV) yang beroperasi paralel di jaringan pabrik/utilitas dengan pembumian NGR (misal 200–400 A max), REF (87N/64REF) dapat melindungi 85%–95% belitan stator terhadap gangguan tanah internal. (Sumber: IEEE Std C37.102-2006)</li>
    <li>Karena zona REF terbatas hanya di dalam stator generator (di antara CT terminal dan CT netral NGR), gangguan tanah di kabel keluar atau busbar switchgear tidak membuat REF trip salah. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Skema ini biasanya dipadukan dengan rele 51G berwaktu tunda pada kaki NGR sebagai cadangan eksternal. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_NGR,gen = arus batas tanah NGR generator (A); Low-resistance grounding = pembumian impedansi rendah (100–1.000 A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>%Stator Protected = [1 − (I_set,REF / I_NGR,gen)] × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generator 15 MW, 11 kV dibumikan via NGR 25 Ω sehingga I_NGR,gen = 6.351 / 25 = 254 A. Dengan CT terminal dan netral identik 300/1 A dan pickup REF 25 A primer, persentase belitan stator terlindungi adalah [1 − (25 / 254)] × 100% = 90,2%. Latihan: Bandingkan kepekaan REF 90,2% tersebut dengan cakupan 87G biasa berambang 10% arus nominal generator (920 A → 0,10 × 920 = 92 A).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk generator ber-pentanahan NGR rendah; generator besar > 100 MW umumnya memakai high-impedance grounding (Bab 6E).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6E dengan perhitungan cakupan REF Bab 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sensitivitas REF generator menggunakan rasio arus nominal beban penuh bukan arus batas NGR.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi 87G pada Generator-Transformator Unit dengan Dua Sumber Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perilaku arus gangguan dua arah saat generator terhubung paralel ke grid besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika terjadi gangguan fasa internal stator pada generator yang sudah tersinkronisasi dengan sistem tenaga, arus gangguan mengalir dari dua arah: dari GGL internal generator (lewat CT netral) dan dari sistem luar (lewat CT terminal). (Sumber: IEEE Std C37.102-2006)</li>
    <li>Kedua arus ini masuk ke zona 87G dan saling menjumlah (I_diff = |I_sys + I_gen|), menghasilkan kepekaan sangat tinggi dan trip instan. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada saat gangguan terjadi tepat sebelum sinkronisasi (off-line), hanya arus internal generator yang masuk melalui CT netral sehingga I_diff = |I_gen| dan tetap trip seketika. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Infeed dua sisi = suplai arus gangguan baik dari sisi sistem maupun sisi generator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat gangguan internal: I_diff = I_gen + I_sys. Karena arah I_sys berbalik masuk ke zona, rele beroperasi jauh di atas garis Slope.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gangguan fasa-fasa internal generator 100 MW, kontribusi dari generator I_gen = 18 kA dan kontribusi balik dari sistem 150 kV (via GSU) I_sys = 12 kA. Total arus diferensial I_diff = 18 + 12 = 30 kA, mendorong rele 87G trip dalam waktu kurang dari 15 ms. Latihan: Apa pentingnya segera memutus field breaker (pemutus eksitasi rotor) bersama PMT generator saat 87G trip?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan arus subtransien Xd'' generator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi arsitektur proteksi generator Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemutusan PMT generator saja langsung menghentikan arus gangguan internal padahal tegangan rotor masih tetap membangkitkan arus busur ke inti stator.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Harmonika ke-3 pada Gangguan Tanah Stator dan Filter 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kemunculan arus sirkulasi harmonik ke-3 (150 Hz pada 50 Hz) pada rangkaian netral generator dan cara menyaringnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk gelombang tegangan fasa generator secara alami mengandung komponen harmonik ke-3 (150 Hz) yang bersifat urutan nol sehingga saling menjumlah di titik netral. (Sumber: IEEE Std C37.102-2006, Klausul 5)</li>
    <li>Arus sirkulasi harmonik ke-3 dapat mengalir melalui kapasitansi belitan ke tanah dan jalur NGR, memicu arus semu pada CT netral REF apabila tidak difilter. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Rele numerik 87N modern memakai filter DFT fundamental (50 Hz) yang secara otomatis menolak harmonik ke-3 sehingga kebal terhadap arus sirkulasi normal tersebut. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>3rd harmonic = komponen frekuensi 3 × f_nom (150 Hz untuk sistem 50 Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Redaman DFT satu siklus penuh terhadap harmonik ke-3 bersifat teoritis tak hingga (zero gain pada 150 Hz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat beban puncak generator, arus harmonik ke-3 pada kabel NGR terbaca 18 A RMS pada tang ampere biasa (true-RMS). Namun layar rele 87N numerik berbasis filter fundamental 50 Hz membaca I_N = 0,4 A sehingga aman jauh di bawah pickup. Latihan: Mengapa rele elektromekanis lama tanpa filter 50 Hz rawan salah trip saat dipasang pada generator berharmonik ke-3 tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi 100% stator earth fault berbasis tegangan harmonik ke-3 (27TN/59THD).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pentingnya estimasi fasor fundamental pada proteksi netral mesin listrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang trip 87N memakai alat ukur true-RMS yang masih memasukkan harmonik ke-3 tanpa membedakannya dari arus fundamental 50 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi Trip 87M/87G dengan Lockout 86 dan Peralatan Bantu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan trip yang benar untuk mencegah kerusakan lanjutan pada mesin berputar besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi 87G pada pembangkit selalu diarahkan ke lockout relay kelas 86G yang memutus PMT generator, field breaker (eksitasi), katup uap/bahan bakar turbin, serta sistem pemadam CO₂/air otomatis. (Sumber: IEEE Std C37.102-2006)</li>
    <li>Operasi 87M pada motor industri memutus kontaktor/VCB utama secara instan dan mengunci tombol start (lockout) agar operator tidak langsung menyalakan kembali motor yang terbakar. (Sumber: IEEE Std C37.96-2012)</li>
    <li>Sama seperti pada transformator, energisasi ulang pasca-trip 87G atau 87M dilarang keras sebelum dilakukan uji tahanan isolasi (megger) dan inspeksi stator. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>86G = Generator Master Lockout Relay; VCB = Vacuum Circuit Breaker.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan trip 86G: PMT Utama + Field Breaker + Trip Prime Mover (Turbin/Mesin) + Blokir Synchronizer + Alarm SCADA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika rele 87M memutus motor pompa pendingin 5 MW di kilang, kontak pengunci 86M seketika memutus rangkaian start lokal maupun DCS serta mengaktifkan alarm prioritas tinggi agar teknisi listrik memeriksa isolasi stator terlebih dahulu. Latihan: Mengapa katup bahan bakar/uap turbin harus ikut ditutup saat 87G trip?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika urutan shutdown mekanik turbin uap (overspeed protection).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi mesin berputar sebelum masuk ke prosedur pengujian injeksi sekunder pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kontak trip 87M hanya ke tombol stop kontrol PLC tanpa memutus jalur koil trip VCB langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengujian Injeksi Sekunder Rele Diferensial (87T/87G)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur pengujian komisioning dan pemeliharaan untuk memvalidasi kurva bias, kompensasi vektor/urutan nol, blokir harmonik, dan waktu trip 87T/87G.</p>
  <details>
  <summary><h3>A. Persiapan Pengujian, Isolasi Trip, dan Pemetaan Rasio/Vektor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan alat uji injeksi 6-kanal arus serta prosedur keselamatan CT test block sebelum menguji rele 87T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian lengkap rele diferensial 87T memerlukan set injeksi minimal 6 kanal arus independen (3 fasa HV dan 3 fasa LV) yang tersinkronisasi sudut fasa. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Sebelum melepas terminal menuju rele, seluruh jalur CT dari lapangan wajib di-short circuit pada test block dan seluruh jalur trip 86T menuju PMT wajib diisolasi. (Sumber: IEEE Std C37.91-2021; PUIL 2020)</li>
    <li>Nilai arus injeksi pengujian selalu dikonversi dari basis p.u. rele ke ampere sekunder aktual masing-masing sisi menggunakan I_nom,sec = I_nom,pri / CTR. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_inj,HV / LV = arus injeksi uji sekunder pada sisi HV dan LV (A); 6-channel test set = alat uji proteksi enam kanal arus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memodelkan kondisi beban seimbang 1,0 p.u. pada trafo YNd5 (CT HV 300/1 A, I_nom,HV = 230,9 A; CT LV 2.000/1 A, I_nom,LV = 1.732,1 A): injeksikan I_HV = 0,770 A∠0° dan I_LV = 0,866 A∠30° (atau ∠150° sesuai polaritas konvensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 1,0 p.u. diinjeksikan pada kedua sisi dengan sudut sesuai grup vektor YNd5, layar rele 87T wajib menampilkan I_HV = 1,00 p.u., I_LV = 1,00 p.u., dan I_diff ≤ 0,02 p.u. (selisih mendekati nol). Latihan: Hitung arus injeksi sekunder HV dan LV untuk memodelkan beban seimbang 0,5 p.u. pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji injeksi primer (primary injection) transformator daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori normalisasi Bab 2D dan grup vektor Bab 3A ke praktik uji meja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginjeksi arus sama besar (misal 1,0 A di HV dan 1,0 A di LV) tanpa memperhitungkan faktor konversi I_nom/CTR masing-masing sisi.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Karakteristik Biased (Pickup Minimum, Slope 1, dan Slope 2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji titik-titik batas kurva operasi di sepanjang bidang I_diff vs I_rest menggunakan metode ramp/shot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian karakteristik biased memverifikasi minimal satu titik pada segmen datar (I_s1), dua titik pada Slope 1 (k_1), dan dua titik pada Slope 2 (k_2). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Menurut IEC 60255-187-1, toleransi akurasi pickup dan kurva bias rele diferensial numerik umumnya berada dalam kisaran ±5% dari kurva setting. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada setiap titik uji, diukur selisih magnitudo saat kontak trip mulai berubah status (pickup) dan dibandingkan dengan nilai kalkulasi teoretis. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_diff = [(I_diff,meas − I_diff,set) / I_diff,set] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode uji per titik: tetapkan I_LV konstan (misal 1,0 p.u. pada sudut seimbang), lalu naikkan I_HV bertahap (ramp) hingga rele trip; hitung I_diff dan I_rest pada saat trip terjadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian Slope 1 (I_s1 = 0,25, k_1 = 25%) dilakukan dengan I_LV tetap 1,0 p.u.∠180° dan menaikkan I_HV∠0°. Rele trip pada I_HV = 1,32 p.u. Maka I_diff,meas = 0,32 p.u. dan I_rest = (1,32 + 1,0)/2 = 1,16 p.u. Nilai teoretis kurva = 0,25 × 1,16 = 0,29 p.u. (galat +10,3% → perlu diperiksa definisi I_rest di manual pabrikan apakah I_1 + I_2 atau max). Latihan: Tentukan nilai I_HV trip teoretis apabila I_LV = 2,0 p.u. dan k_2 = 60% (I_bp = 1,5 p.u.).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian kurva saturasi transien EMTP.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan matematis Bab 5A–5C pada perangkat fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan konvensi sumbu I_rest antar-pabrikan sehingga seluruh titik uji tampak meleset padahal setting benar.</p>
  </details>
  <details>
  <summary><h3>C. Uji Blokir Harmonik ke-2 (Inrush) dan Harmonik ke-5 (Overfluxing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyuntikkan arus fundamental dicampur harmonik ke-2 (100 Hz) atau ke-5 (250 Hz) untuk memastikan ambang pemblokiran bekerja presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji blokir harmonik ke-2 dilakukan pada satu sisi saja (simulasi energisasi trafo tanpa beban) dengan arus fundamental > I_s1 (misal 1,5 p.u.) dicampur harmonik ke-2 yang diturunkan bertahap dari 30% menuju 0%. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Titik saat rele mulai melepas blokir dan trip dicatat sebagai ambang aktual k_2f (toleransi umum ±2% absolut atau ±5% relatif terhadap setting). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Prosedur identik diulang dengan menyuntikkan harmonik ke-5 (250 Hz pada sistem 50 Hz) guna memverifikasi ambang blokir overfluxing k_5f. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_2f = rasio blokir harmonik ke-2 (%); k_5f = rasio blokir harmonik ke-5 (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh uji: Injeksikan I_1f = 1,0 A (50 Hz) + I_2f = 0,25 A (100 Hz) → rasio 25% > 15% (rele tidak boleh trip). Turunkan I_2f perlahan ke 0,14 A (14% < 15%) → rele harus trip seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengujian rele 87T (setting k_2f = 15%, k_5f = 30%), pelepasan blokir harmonik ke-2 terukur di 14,8% (Lulus) dan harmonik ke-5 terukur di 29,4% (Lulus). Uji cross-blocking turut dilakukan dengan menyuntikkan harmonik ke-2 pada fasa R dan gangguan murni pada fasa S. Latihan: Mengapa pengujian harmonik ke-2 dilakukan hanya pada satu sisi belitan (LV terbuka)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji arus harmonik orde tinggi non-standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi fungsi keandalan Bab 4A–4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengujinya menggunakan sinyal harmonik ke-2 murni tanpa mencampur arus fundamental 50 Hz.</p>
  </details>
  <details>
  <summary><h3>D. Uji Elemen Tak Terblokir (87H) dan Pengukuran Waktu Trip</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan elemen unrestrained 87H bekerja instan pada arus besar meskipun tercampur harmonik ke-2 tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji shot 87H dilakukan pada satu sisi saja dengan arus melebihi ambang setting (misal 105% × 87H) yang dicampur 40% harmonik ke-2 guna membuktikan elemen 87H benar-benar mengabaikan blokir harmonik. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Waktu operasi (trip time) tipikal elemen biased 87T berada di kisaran 20–35 ms, sedangkan elemen 87H bekerja lebih cepat sekitar 12–22 ms. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Titik shot uji 95% × 87H (dengan harmonik ke-2) dipastikan tidak trip instan untuk memvalidasi ketepatan batas ambang. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>t_trip,87H = waktu operasi elemen diferensial tak terblokir (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Shot 1: I_diff = 0,95 × 87H + 40% H2 → harap TIDAK TRIP; Shot 2: I_diff = 1,05 × 87H + 40% H2 → harap TRIP < 25 ms.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk setting 87H = 8,5 p.u., injeksi fasa tunggal 8,08 p.u. + 40% H2 menahan trip (diblokir H2). Ketika arus dinaikkan ke 8,93 p.u. + 40% H2, kontak trip menutup pada t = 16 ms. Latihan: Apa penyebab paling mungkin jika shot 105% × 87H dengan 40% H2 masih tetap terblokir dan tidak trip?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji waktu rele sekunder; waktu buka mekanis PMT diuji terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian karakteristik Bab 5D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji batas 87H pada kondisi arus besar terlalu lama sehingga memanaskan terminal input CT rele (batasi durasi shot maksimal 50–100 ms).</p>
  </details>
  <details>
  <summary><h3>E. Uji Eliminasi Urutan Nol (Zero-Sequence Elimination Verification)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan bahwa arus gangguan satu fasa ke tanah eksternal di sisi bintang tidak memicu trip salah pada rele 87T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji injeksi satu fasa saja (misal I_A = 1,5 p.u.∠0°, I_B = 0, I_C = 0) pada sisi bintang berpentanahan mensimulasikan komponen urutan nol gangguan tanah eksternal. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Ketika fitur Zero-Sequence Elimination ON, rele otomatis mengurangkan I_0 = 0,5 p.u. sehingga arus terkompensasi I_A' = 1,0 p.u., I_B' = −0,5 p.u., I_C' = −0,5 p.u. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Bila pada saat bersamaan di sisi LV (delta) disuntikkan arus seimbang ekivalen tanpa urutan nol, nilai I_diff wajib tetap mendekati nol tanpa trip. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero-Seq Elimination = pengurangan komponen urutan nol digital untuk mencegah false trip gangguan tanah eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: injeksikan I_A = I_B = I_C = 1,0 p.u.∠0° (arus urutan nol murni 3I_0 = 3 p.u.) di sisi bintang berpentanahan → apabila eliminasi aktif benar, layar rele menampilkan I_diff = 0,00 p.u. dan tidak trip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguji menyuntikkan arus urutan nol murni I_A = I_B = I_C = 0,77 A∠0° (1,0 p.u.) pada sisi HV trafo YNd5 tanpa menyuntik sisi LV. Karena Zero-Seq Elimination HV = ON, pembacaan I_diff tetap 0,00 p.u. Ketika fitur sengaja dimatikan sementara untuk pengujian kontrol, rele langsung trip! Latihan: Mengapa uji injeksi tiga arus sefase (∠0° semua) ini sangat cepat dan efektif memvalidasi aktivasi eliminasi urutan nol?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji meja; verifikasi polaritas kabel lapangan tetap wajib melalui load check Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi penuh teori Bab 3C pada perangkat aktual.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengujian injeksi urutan nol karena menganggap centang parameter 'Y-grounded' sudah pasti mengaktifkan eliminasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengujian Injeksi Sekunder dan Komisioning Rele REF (64REF & 87N)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan metode pengujian spesifik untuk memvalidasi kestabilan gangguan eksternal dan kepekaan gangguan internal baik pada 64REF impedansi tinggi maupun 87N impedansi rendah.</p>
  <details>
  <summary><h3>A. Uji Pickup Tegangan dan Arus pada High-Impedance 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi tegangan kerja V_set dan nilai resistor penstabil R_stab menggunakan uji injeksi tegangan/arus sekunder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian dilakukan dengan melepas paralel CT di test block (di-shorting sisi lapangan) dan menyuntikkan tegangan AC 50 Hz perlahan langsung ke cabang seri rele + R_stab (dengan Metrosil tetap dievaluasi terpisah). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Catat tegangan pickup saat kontak trip menutup dan pastikan sesuai dengan nilai desain V_set (toleransi ±5%). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Ukur pula nilai tahanan DC aktual resistor penstabil R_stab dengan multimeter presisi guna memastikan kesesuaian dengan perhitungan desain. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_pickup,meas = tegangan kerja terukur melintasi rangkaian rele + R_stab (V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi konsistensi hukum Ohm: I_pickup,meas = V_pickup,meas / (R_stab + R_relay).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain 64REF memakai V_set = 65 V dan R_stab = 1.300 Ω (I_r = 50 mA). Pengukuran multimeter memastikan R_stab = 1.298 Ω. Uji ramp tegangan sekunder menaikkan tegangan dari 0 V dan mencatat trip tepat pada 64,6 V (−0,6%, Lulus) dengan arus 49,7 mA. Latihan: Apa penyebab paling mungkin jika V_pickup,meas terbaca hanya 3 V padahal V_set = 65 V?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji tegangan impuls pabrik pada Metrosil.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi langsung perhitungan Bab 8A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji tegangan tinggi AC di atas 200 V pada Metrosil yang terus-menerus mengalirkan arus besar hingga membakar resistor.</p>
  </details>
  <details>
  <summary><h3>B. Uji Karakteristik Kurva Magnetisasi dan Arus Eksitasi CT REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kurva eksitasi (knee-point voltage) seluruh keempat CT REF di lapangan untuk mengonfirmasi keseragaman dan keaslian kelas PX.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum pengawatan paralel 64REF disatukan, setiap CT (R, S, T, dan N) diuji kurva eksitasi sekunder menggunakan alat uji CT analyzer guna memperoleh nilai V_k aktual dan I_e pada V_set. (Sumber: IEC 61869-2:2012)</li>
    <li>Penguji wajib memastikan tegangan lutut seluruh CT melampaui 2 × V_set serta resistansi belitan R_ct mendekati nilai data pabrik. (Sumber: IEEE Std C37.110-2007)</li>
    <li>Data I_e aktual pada tegangan V_set dipakai untuk menghitung ulang arus operasi primer efektif I_op,pri = CTR × (I_r + 4·I_e + I_m). (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_k,meas = tegangan lutut hasil uji lapangan (V); I_e@V_set = arus eksitasi aktual pada tegangan kerja REF (mA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat lulus seragam: seluruh 4 CT memiliki V_k,meas ≥ 2 × V_set dan selisih R_ct tidak jauh berbeda (umumnya ≤ 10%–15%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian lapangan 4 CT 300/1 A (PX) menghasilkan V_k masing-masing: R = 480 V, S = 475 V, T = 482 V, dan N = 470 V (seluruhnya jauh di atas 2 × 65 = 130 V), dengan arus eksitasi pada 65 V sekitar 12 mA. Hasil ini sangat sehat untuk sistem 64REF. Latihan: Apa dampak jika satu dari empat CT ternyata memiliki R_ct tiga kali lipat nilai katalog?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi kurva eksitasi untuk REF; tidak membahas uji dielektrik bushing.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi langsung asumsi teoritis Bab 2A dan Bab 8C di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keempat CT secara paralel sebelum menguji polaritas dan rasio masing-masing secara individual.</p>
  </details>
  <details>
  <summary><h3>C. Uji Injeksi Stabilitas dan Operasi pada Low-Impedance 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyuntikkan arus residual dan arus netral dengan beda sudut 180° (eksternal) serta 0° (internal) untuk memvalidasi logika 87N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji stabilitas eksternal menyuntikkan I_A = 1,0 A∠0° (mewakili 3I_0) dan I_N = 1,0 A∠180° (disesuaikan rasio CTR) → rele 87N wajib menahan trip. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Uji gangguan internal menyuntikkan I_A = 1,0 A∠0° dan I_N = 1,0 A∠0° → rele 87N wajib trip instan (sekitar 15–30 ms). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Uji suplai radial satu sisi dilakukan dengan hanya menyuntik I_N saja di atas pickup (I_A = I_B = I_C = 0) → rele wajib trip cepat. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Shot eksternal = sudut 180°; Shot internal paralel = sudut 0°; Shot radial = I_res = 0, I_N > pickup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika CTR_fasa berbeda dari CTR_netral (misal 2.000/1 vs 400/1, rasio 5:1), maka I_N sekunder uji eksternal setara adalah 5 × I_A sekunder pada sudut 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rele 87N (CTR_fasa = 2.000/1 A, CTR_netral = 400/1 A), untuk mensimulasikan gangguan eksternal 200 A primer di sisi 20 kV: injeksikan I_A = 0,10 A∠0° dan I_N = 0,50 A∠180° → I_op = 0 A (tidak trip). Saat sudut I_N dibalik ke 0° → I_op = 400 A primer → trip instan 22 ms! Latihan: Berapa arus sekunder I_A dan I_N yang harus diinjeksikan untuk mensimulasikan gangguan eksternal 400 A?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji injeksi arus primer penuh pada NGR.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi penuh persamaan Bab 9B–9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan arus sekunder sama besar (1 A dan 1 A) saat rasio CT fasa dan netral berbeda 5:1 sehingga rele terlihat gagal stabil.</p>
  </details>
  <details>
  <summary><h3>D. Uji Injeksi Primer (Primary Injection / Polarity Flick Test) pada CT REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kesalahan polaritas fisik S1/S2 antara CT fasa dan CT netral pada instalasi aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji injeksi primer mengalirkan arus rendah (50–200 A AC) langsung melalui konduktor primer satu fasa dan kembali melewati titik netral transformator/NGR sambil membaca nilai I_diff di layar rele. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Karena arus primer mengalir masuk lewat fasa dan keluar lewat netral (meniru gangguan tanah eksternal), rele REF wajib membaca I_diff ≈ 0 jika seluruh polaritas benar. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Sebaliknya, apabila salah satu polaritas CT terbalik, pembacaan I_diff langsung melonjak dua kali lipat arus uji sehingga kesalahan pengawatan segera tertangkap sebelum energisasi. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Primary injection test = injeksi arus uji langsung ke konduktor primer HV/LV (bukan terminal sekunder).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alternatif saat alat uji primer arus tinggi tidak memungkinkan pada 500 kV: gunakan uji flick test baterai DC 12 V (polaritas jarum galvanometer) pada masing-masing CT secara terpisah untuk memastikan keseragaman tanda S1/S2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji injeksi primer 100 A dari bushing fasa R kembali melalui jalur NGR menunjukkan pada rele 87N: I_R = +100 A, I_N = −100 A, dan I_diff = 0 A (Benar). Pengujian diulang untuk fasa S dan T; saat pengujian fasa S ditemukan I_diff = 200 A, langsung mengungkap kawat S1/S2 fasa S tertukar di marshalling kiosk. Latihan: Mengapa uji injeksi primer menjadi 'pengaman terakhir' paling tepercaya sebelum energisasi REF?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ketahanan arus jangka pendek primer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah verifikasi pengawatan fisik yang tidak terjangkau uji injeksi sekunder.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi polaritas CT netral dengan asumsi 'sudah ditandai S1/S2 dari pabrik' padahal bisa tertukar di terminal kabel marshalling kiosk.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pelepasan Komisioning 87T dan 64REF/87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist pelepasan akhir setelah seluruh pengujian injeksi dan load check selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum unit dibebani penuh, lakukan in-service load check (pada beban minimal 5%–10% rating) untuk memverifikasi sudut fasa dan nilai I_diff ≈ 0 pada layar 87T dan 87N/64REF. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pastikan seluruh test block kembali ke posisi normal operasi (tidak ada tuas shorting tertinggal), jumper uji dilepas, dan semua sinyal SCADA/86T normal. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Simpan salinan laporan uji, berkas setting final beserta checksum, serta hasil kurva eksitasi CT sebagai dokumen baseline pemeliharaan. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>In-service load check = pemeriksaan sudut dan magnitudo fasor arus saat transformator mulai dialiri beban nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus load check: I_diff,87T < 0,05 p.u. (5%); I_diff,87N < 0,02 p.u.; sudut selisih antar-sisi 180° ±3° (sesudah kompensasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah trafo 60 MVA dienergisasi dan diberi beban 12 MW (20% rating), layar 87T menunjukkan I_HV = 0,20 p.u., I_LV = 0,20 p.u., I_diff = 0,01 p.u., dan V_diff 64REF = 0,4 V (jauh di bawah V_set = 65 V). Seluruh sistem dinyatakan lulus komisioning. Latihan: Apa tindakan pertama bila saat load check beban 20% tiba-tiba terbaca I_diff = 0,40 p.u.?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur serah terima operasi pusat pengatur beban.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar operasional yang bersih sebelum masuk ke troubleshooting Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui operasi permanen tanpa melakukan pemeriksaan arus diferensial saat transformator pertama kali diberi beban nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Troubleshooting Maloperasi 87T dan REF di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan pemecahan masalah terstruktur untuk kejadian false trip saat energisasi, gangguan tanah eksternal, manuver tap OLTC, maupun kesalahan pengawatan CT.</p>
  <details>
  <summary><h3>A. Trip Salah 87T Saat Energisasi Tanpa Beban (Inrush Analysis)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis akar masalah apabila transformator langsung trip oleh 87T tepat pada penutupan PMT sisi sumber.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trip salah saat energisasi umumnya disebabkan oleh empat faktor: (1) rasio harmonik ke-2 k_2f disetel terlalu tinggi sehingga inrush inti modern lolos, (2) ambang unrestrained 87H disetel terlalu rendah, (3) cross-blocking nonaktif, atau (4) gangguan internal nyata. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemeriksaan wajib pertama selalu melalui rekaman COMTRADE untuk mengukur rasio I_2f/I_1f aktual setiap fasa serta membandingkan amplitudo puncak terhadap setting 87H. (Sumber: IEEE Std C37.111-2013)</li>
    <li>Sebelum dicoba energisasi ulang, pastikan tidak ada indikasi Buchholz maupun gas gangguan pada transformator (uji DGA/IR bila ragu). (Sumber: CIGRE Technical Brochure 771, 2019)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sympathetic / Primary inrush vs close-in internal fault.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah RCA: (1) cek status Buchholz & PRV, (2) unduh COMTRADE 87T, (3) cek elemen mana yang trip (biased 87T atau unrestrained 87H), (4) hitung %H2 aktual per fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 100 MVA trip saat energisasi oleh elemen biased 87T (bukan 87H). Rekaman COMTRADE menunjukkan fasa S memiliki puncak inrush 4,2 p.u. dengan rasio H2 hanya 12,8%, tepat di bawah setting k_2f = 15% sementara Buchholz diam bersih. Penurunan k_2f menjadi 12% atau pengaktifan cross-blocking singkat 150 ms mengatasi masalah tanpa kehilangan keamanan. Latihan: Mengapa pemeriksaan Buchholz wajib dilakukan sebelum memutuskan bahwa trip saat energisasi semata-mata adalah inrush?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnosis sinyal elektrik 87T; penanganan gas internal merujuk ke Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 4A–4B ke kasus nyata lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menurunkan setting k_2f ke 8% atau menaikkan 87H secara ekstrem tanpa memeriksa apakah ada sisa klem grounding di terminal trafo.</p>
  </details>
  <details>
  <summary><h3>B. Trip Salah 87T/87N Saat Gangguan Tanah Eksternal (Through-Fault)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan penyebab ketidakstabilan proteksi unit ketika terjadi gangguan di penyulang 20 kV atau saluran 150 kV luar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trip salah saat gangguan tanah eksternal paling sering dipicu oleh: (1) fitur eliminasi urutan nol belum diaktifkan, (2) polaritas CT netral terbalik 180°, (3) saturasi dini salah satu CT karena beban kabel terlalu besar, atau (4) grup vektor salah. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada rekaman COMTRADE, periksa apakah arus gangguan di sisi HV dan LV memiliki keseimbangan fase (180° sesudah kompensasi) serta apakah muncul puncak arus terpotong khas saturasi CT. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Untuk 87N, periksa sudut fasa antara I_res dan I_N saat gangguan eksternal berlangsung: jika terukur mendekati 0° bukan 180°, dipastikan polaritas CT netral terbalik. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase opposition (180°) = tanda normal through-fault eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist kilat RCA: Zero-seq elim ON? | Vector group cocok? | Polaritas CT netral benar? | Ada gelombang clipping saturasi CT? | Nilai I_rest dan Slope 2 memadai?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap terjadi gangguan tanah di penyulang 20 kV, rele 87N trafo ikut trip instan. Rekaman COMTRADE menunjukkan I_res = 260 A∠15° dan I_N = 260 A∠16° (sudut selisih 1°, seharusnya 180°!). Pembalikan polaritas S1/S2 kabel CT netral langsung menyelesaikan masalah secara permanen. Latihan: Mengapa gangguan tanah eksternal pada sisi bintang tidak membuat 87T trip apabila Zero-Seq Elimination sudah aktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas investigasi titik gangguan penyulang luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3C, Bab 9C, dan Bab 11B dalam audit gangguan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan nilai pickup 87N agar tidak trip saat gangguan eksternal padahal akar masalahnya adalah polaritas CT netral terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Alarm CT Open / Supervision dan Kebisingan Kabel Sekunder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani kasus alarm CTS aktif akibat klem terminal longgar, sekering uji rusak, atau pentanahan ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan pembacaan arus pada satu fasa saja di layar rele (sementara dua fasa lain normal) langsung memunculkan I_diff palsu dan mengaktifkan alarm CT Supervision (CTS). (Sumber: IEC 60255-187-1:2021)</li>
    <li>Kawat CT terbuka sangat berbahaya karena dapat membangkitkan tegangan puncak tinggi yang mengancam keselamatan teknisi dan membakar isolasi terminal blok. (Sumber: IEEE Std C37.110-2007)</li>
    <li>Langkah pertama adalah memeriksa pembacaan arus sekunder per fasa secara online di layar rele, lalu memindahkan tuas test block ke posisi shorting dengan aman bila perbaikan diperlukan. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CTS = CT Supervision (blokir otomatis fungsi diferensial bila kawat CT terdeteksi putus agar tidak false trip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman: Baca arus online → Isolasi jalur trip 86T (bila diperlukan saat pemeliharaan) → Shorting CT pada sisi sumber lapangan di test block → Periksa & kencangkan terminal longgar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban trafo seimbang 0,6 p.u., tetapi layar 87T menampilkan I_R = 0,60 p.u., I_S = 0,02 p.u., dan I_T = 0,60 p.u. Alarm CTS aktif dan memblokir 87T. Pemeriksaan menemukan baut terminal S1 fasa S di marshalling kiosk kendur akibat getaran sehingga kontak terputus. Latihan: Mengapa CTS pada rele 87T modern sering disetel untuk memblokir fungsi biased 87T saat salah satu kabel CT putus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan isolasi internal CT di dalam bushing.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeliharaan rangkaian sekunder Bab 2E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas klem kabel CT yang longgar dengan tangan telanjang saat transformator masih dialiri beban penuh tanpa men-shorting test block terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Trip Salah Saat Perpindahan Tap OLTC Ekstrem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis kenaikan spill current saat beban puncak ketika pengubah sadapan OLTC berada di posisi ujung atas atau bawah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika OLTC berada pada posisi tap maksimum (+10% hingga +15%), rasio tegangan aktual menyimpang jauh dari rasio nominal setting tetap di dalam rele 87T. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pada beban rendah spill current ini masih di bawah pickup I_s1, tetapi saat beban puncak (> 90% rating) nilai I_diff meningkat sebanding arus beban hingga melewati Slope 1. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Solusi terbaik adalah menaikkan Slope 1 sesuai perhitungan error OLTC + CT (Bab 5B), atau mengaktifkan kompensasi tap otomatis bila posisi tap dikirim ke rele numerik. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tap-dependent spill current = arus diferensial palsu proporsional terhadap deviasi posisi tap OLTC dari nominal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tap deviasi −15%, arus diferensial palsu mencapai ≈ 0,15 × I_load + ε_CT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo dengan OLTC −15%/+5% mengalami trip 87T pada beban 105% saat posisi tap berada di langkah 17 (−15%). Rekaman menunjukkan I_diff = 0,21 p.u. tepat menyentuh Slope 1 lama yang disetel 20%. Menaikkan Slope 1 ke 30% memberikan margin keamanan yang memadai. Latihan: Hitung perkiraan I_diff palsu pada beban 0,8 p.u. jika deviasi tap −12,5% dan error CT total 3%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan mekanisme penggerak OLTC.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi langsung peran Slope 1 Bab 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan posisi tap OLTC tidak memengaruhi arus diferensial 87T.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Investigasi Gangguan Nyata vs Maloperasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist keputusan objektif pasca-trip 87T/64REF/87N agar aset tidak dienergisasi ulang secara membabi buta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap trip 87T maupun REF diperlakukan sebagai gangguan internal nyata sampai bukti objektif (COMTRADE + SOE + Buchholz + DGA + IR/TTR) membuktikan sebaliknya. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Bukti kuat maloperasi sekunder mencakup: (1) Buchholz & PRV diam bersih, (2) DGA normal tanpa C₂H₂, (3) IR/TTR/WR normal, dan (4) ditemukan bukti kesalahan CT/polaritas/setting di COMTRADE. (Sumber: CIGRE Technical Brochure 771, 2019)</li>
    <li>Hasil investigasi wajib ditutup dengan perbaikan akar masalah, uji ulang, dan pembaruan dokumen setting agar kejadian tidak berulang. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Default presumption = anggap trip unit protection selalu berasal dari gangguan internal nyata hingga terbukti salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima gerbang pembuktian sebelum re-energize: (1) Visual tangki/PRV/Buchholz, (2) Analisis COMTRADE, (3) DGA minyak cepat, (4) Uji IR/TTR/WR, (5) Koreksi masalah sekunder terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah trip 87N, seluruh 5 gerbang diverifikasi dalam 5 jam: ditemukan kabel CT netral terbalik pada proyek perbaikan sebelumnya, sedangkan Buchholz, DGA, IR, dan TTR normal 100%. Setelah polaritas diperbaiki dan diuji ulang, unit kembali dioperasikan dengan aman. Latihan: Sebutkan satu alasan mengapa tim operasi dilarang mengabaikan gerbang ke-3 (DGA) hanya karena COMTRADE tampak aneh.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bagian troubleshooting sebelum masuk ke integrasi SCADA & studi kasus akhir Bab 16–19.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh ilmu Buku 44 dengan keselamatan aset di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung me-reset lockout 86T dan menutup kembali PMT tanpa menyelesaikan lima gerbang pemeriksaan keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Rekaman COMTRADE, Audit Pasca-Gangguan, dan Pemeliharaan 87T/REF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan berkas gangguan 87T dan 87N/64REF, pemetaan lintasan titik kerja pada kurva slope, serta jadwal pemeliharaan preventif.</p>
  <details>
  <summary><h3>A. Pembacaan Kanal Arus dan Status Biner pada Rekaman COMTRADE 87T/87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kanal analog dan digital terpenting pada rekaman gangguan diferensial transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas COMTRADE (IEEE C37.111) pada rele 87T merekam arus tiga fasa HV/LV mentah, arus netral I_N, arus diferensial I_diff, arus penahan I_rest, serta komponen harmonik ke-2 dan ke-5. (Sumber: IEEE Std C37.111-2013)</li>
    <li>Kanal digital wajib mencakup status pickup/trip 87T biased, trip 87H unrestrained, trip 87N/64REF, status blokir harmonik H2/H5, alarm CTS, dan kontak trip 86T. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Stempel waktu yang disinkronisasi GPS/PTP memungkinkan pencocokan langsung dengan rekaman SOE Buchholz dan rele penyulang luar. (Sumber: IEEE Std C37.91-2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-fault buffer = data beberapa ratus ms sebelum gangguan untuk mengevaluasi keseimbangan beban awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan baca cepat: (1) tandai awal perubahan arus, (2) lihat apakah 87T, 87H, atau 87N yang menyala paling awal, (3) bandingkan arus I_HV vs I_LV setelah koreksi rasio/vektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekaman COMTRADE menampilkan durasi pra-gangguan 200 ms dengan I_diff = 0,01 p.u. Tepat pada t = 0 ms, I_HV naik menjadi 4,2 p.u. dan I_LV turun ke 0,8 p.u. (berbalik sudut), I_diff melompat ke 5,0 p.u. dengan H2 < 3%, dan trip 87T terbit pada t = 23 ms. Ini adalah tanda pasti gangguan internal. Latihan: Sebutkan 3 kanal digital penting untuk membedakan trip inrush dari gangguan internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan skrip parser COMTRADE biner.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber data utama evaluasi gangguan internal maupun maloperasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis rekaman hanya dari arus sekunder mentah tanpa mengonversi rasio CT dan kompensasi vektor terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Memetakan Lintasan I_diff vs I_rest pada Kurva Karakteristik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar ulang pergerakan titik operasi (trajectory) dari kondisi beban menuju titik trip untuk memverifikasi kinerja stabilisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan internal sejati, lintasan I_diff vs I_rest melompat cepat ke atas melewati Slope 1/Slope 2 di dalam 1 siklus pertama. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada gangguan eksternal dengan saturasi CT, lintasan bergerak mendatar terlebih dahulu ke kanan (I_rest naik tajam, I_diff ≈ 0), lalu baru melengkung naik ketika CT mulai jenuh. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pola pergerakan awal 'kanan-dulu baru ke atas' menjadi ciri khas utama yang membuktikan perlunya peningkatan kelas CT atau penyetelan ulang detektor saturasi. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Differential trajectory = kurva waktu titik (I_rest(t), I_diff(t)) pada bidang karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi waktu lintasan: Δt_shift = jeda waktu antara kenaikan I_rest > 2 p.u. dan munculnya I_diff > 0,3 p.u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kejadian trip 87T pada gangguan luar menunjukkan pada t = 2 ms titik bergerak ke (I_rest = 4,5 p.u., I_diff = 0,04 p.u.), lalu pada t = 9 ms melonjak ke (I_rest = 4,2 p.u., I_diff = 1,85 p.u.). Pola 'ke kanan dahulu 7 ms baru ke atas' membuktikan terjadi saturasi CT eksternal. Latihan: Bagaimana bentuk lintasan untuk gangguan internal berarus besar dari dua sisi?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi grafis gangguan nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman teori saturasi CT Bab 5C dan Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan gangguan internal hanya karena titik akhir trajectory berada di daerah trip tanpa melihat jeda waktu awal.</p>
  </details>
  <details>
  <summary><h3>C. Indikator Keandalan dan Audit Kinerja Tahunan 87T/64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung metrik Dependability, Security, dan Correctness Rate dari seluruh kejadian gangguan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kejadian trip oleh 87T, 87G, 64REF, atau 87N wajib dicatat dalam log audit keandalan proteksi unit beserta hasil investigasi akar masalahnya. (Sumber: NERC PRC-004 / IEEE Std C37.91-2021)</li>
    <li>Target kinerja industri untuk proteksi unit transformator adalah Correctness Rate mendekati 100% tanpa satupun kejadian failure-to-trip. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Kejadian unwanted trip pada through-fault berulang menjadi pemicu evaluasi menyeluruh terhadap kesesuaian kelas CT dan setting slope. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Correctness (%) = [N_correct / (N_correct + N_false + N_fail)] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi laporan: Benar (trip gangguan internal / tahan gangguan eksternal) | Maloperasi (trip saat inrush/eksternal) | Gagal Trip (diam saat gangguan internal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 3 tahun operasi pada 20 transformator, tercatat 4 operasi benar 87T/87N (2 gangguan bushing, 2 gangguan kabel 20 kV dalam zona) dan 1 false trip akibat klem CTS/CT longgar. Tingkat correctness = 4 / 5 = 80%, yang segera memicu program inspeksi pengencangan terminal CT tahunan di seluruh gardu. Latihan: Mengapa satu kali kejadian maloperasi pada proteksi unit 87T lebih berdampak besar bagi evaluasi aset dibandingkan maloperasi arus lebih 51?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek pelaporan hukum regulator energi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis COMTRADE dengan peningkatan pemeliharaan aset.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kejadian false trip kecil dari log audit hanya karena transformator berhasil dinyalakan kembali.</p>
  </details>
  <details>
  <summary><h3>D. Jadwal Pemeliharaan Preventif Rele Numerik vs Komponen 64REF Analog</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun siklus inspeksi rutin untuk IED numerik 87T/87N dibandingkan komponen eksternal R_stab/Metrosil pada 64REF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rele diferensial numerik dilengkapi self-supervision (watchdog) sehingga uji injeksi sekunder menyeluruh umumnya dijadwalkan setiap 4–6 tahun dengan verifikasi load check dan log alarm tahunan. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pada panel high-impedance 64REF, inspeksi fisik tambahan wajib mencakup pengukuran nilai tahanan DC R_stab, pemeriksaan visual Metrosil dari retak/gosong, serta kekencangan kabel paralel CT. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Termografi inframerah tahunan pada terminal CT dan resistor R_stab di panel proteksi mendeteksi koneksi longgar atau arus bocor kontinu secara online tanpa pemadaman. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Online thermography = inspeksi suhu permukaan terminal dengan kamera inframerah saat berbeban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwal tipikal: Bulanan (baca I_diff online & cek watchdog) | Tahunan (termografi panel, cek R_stab/Metrosil, uji fungsional 86T saat padam) | 4–6 Tahunan (uji injeksi 6-kanal lengkap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan online bulanan layar 87T menunjukkan nilai I_diff normal stabil 0,01 p.u. dan tegangan DC panel 111,8 V. Termografi tahunan pada panel 64REF menemukan satu baut terminal R_stab bersuhu 68 °C (normal 35 °C) karena kurang kencang sehingga diperbaiki sebelum memicu open-circuit CT. Latihan: Mengapa pemeriksaan visual fisik Metrosil tetap perlu dilakukan walaupun rele 64REF digital memiliki alarm watchdog?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemeliharaan internal mekanis transformator (merujuk ke Buku 43).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan jangka panjang proteksi unit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan baut terminal CT dan resistor penstabil tidak pernah diperiksa torsinya selama lebih dari 10 tahun operasi.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Berkas Setting, Backup, dan Uji Ulang Pasca-Ganti Modul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan perubahan konfigurasi atau penggantian kartu CT tidak mengubah rasio dan grup vektor secara tidak sengaja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap perubahan parameter setting 87T/87N wajib melewati persetujuan teknis (MoC), penyimpanan berkas versi berurutan beserta checksum, dan uji shot verifikasi. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Saat mengganti unit rele cadangan (spare), verifikasi rating input arus nominal (1 A atau 5 A) kartu analog CT dan tegangan DC suplai. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Perubahan tap dasar atau penggantian CT di lapangan (misal uprating dari 1.200/1 A ke 2.000/1 A) wajib segera diikuti pembaruan setting dan uji load check ulang. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MoC = Management of Change; Uprating CT = peningkatan rasio CT seiring naiknya kapasitas beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pasca-penggantian IED: (1) cocokkan tipe kartu I/O & 1A/5A, (2) unggah berkas setting tervalidasi, (3) verifikasi checksum, (4) lakukan uji shot Slope & Eliminasi I_0, (5) load check.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gardu induk melakukan uprating CT sisi 20 kV dari 1.600/1 A menjadi 2.000/1 A. Tim segera memperbarui CTR LV di perangkat lunak 87T dan 87N, memverifikasi ulang titik beban 1,0 p.u., serta melakukan load check sebelum operasi penuh. Latihan: Apa akibat langsung jika CT dinaikkan dari 1.600/1 A menjadi 2.000/1 A namun parameter CTR di dalam rele lupa diubah?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar keamanan siber OT IEC 62443.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek pemeliharaan sebelum beralih ke dua studi kasus komprehensif Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah rasio CT di menu rele langsung dari tombol depan panel tanpa memperbarui dokumen master dan arsip komputer.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi Sinyal Trip dan Alarm 87T/REF dengan SCADA dan Lockout 86T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pemisahan prioritas alarm vs trip pengunci serta kejelasan label SOE bagi operator pusat pengatur beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal trip dari 87T, 87H, 64REF, dan 87N wajib masing-masing menggerakkan kontak input SOE berbeda sebelum bergabung menuju koil master lockout 86T. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemisahan label di SCADA memampukan operator membedakan dalam hitungan detik apakah gangguan terjadi pada zona menyeluruh (87T) atau khusus tanah belitan bintang (64REF/87N). (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Alarm non-trip seperti CTS (CT Open), Watchdog, atau Loss of DC wajib diprogram terpisah agar ditindaklanjuti segera oleh tim pemeliharaan. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SOE = Sequence of Events; 86T = Transformer Lockout Relay.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar titik sinyal minimum: 87T Biased Trip | 87H Instant Trip | 64REF/87N HV Trip | 64REF/87N LV Trip | CTS Alarm | Relay Watchdog | 86T Operated.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika terjadi gangguan tanah dekat titik netral sisi 20 kV, SCADA mencatat '87N LV Trip' dan '86T Operated' secara terpisah tanpa indikasi 87T maupun Buchholz. Tim proteksi segera memfokuskan uji IR dan TTR pada belitan LV 20 kV sehingga lokalisasi gangguan berlangsung sangat cepat. Latihan: Mengapa sinyal '87N Trip' dan '87T Trip' tidak boleh digabung menjadi satu titik indikasi tunggal bernama 'Trafo Diff Trip'?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi pemetaan protokol IEC 61850/DNP3 rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem sekunder dengan operasi harian pusat kontrol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan alarm 'CT Supervision (CTS)' ke kontak trip 86T padahal kehilangan satu kabel CT seharusnya hanya memblokir fungsi diferensial dan memberi alarm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 1: Desain Lengkap 87T dan REF pada Transformator 150/20 kV 60 MVA</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh perhitungan Buku 44 menjadi satu paket desain setting lengkap untuk transformator daya standar gardu induk Indonesia.</p>
  <details>
  <summary><h3>A. Data Spesifikasi Transformator, Sistem Pembumian, dan Rasio CT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun seluruh data masukan primer dan sekunder untuk perancangan proteksi 87T dan REF sisi HV serta LV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit desain: Transformator 60 MVA, 150/20 kV, YNd5, Z = 12,5%, OLTC HV +5% / −15% (17 tap). (Sumber: SPLN T5.002-1 / Praktik PLN; IEEE Std C37.91-2021)</li>
    <li>Pembumian netral: Sisi HV 150 kV dibumikan langsung (solidly grounded, I_f,ext = 15 kA max); sisi LV 20 kV menggunakan belitan delta yang dibumikan melalui trafo bantu zig-zag + NGR 40 Ω (I_NGR,max = 288,7 A). (Sumber: IEEE Std C37.91-2021)</li>
    <li>CT 87T: Sisi HV 300/1 A (5P20, Wye), Sisi LV 2.000/1 A (5P20, Wye). CT khusus REF HV: 4×CT identik kelas PX 300/1 A (R_ct = 3,2 Ω, R_lead = 1,0 Ω, V_k = 450 V, I_e@V_set = 15 mA). (Sumber: IEC 61869-2:2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_nom,HV = 60.000 / (√3 × 150) = 230,9 A; I_nom,LV = 60.000 / (√3 × 20) = 1.732,1 A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi sekunder: I_nom,sec(HV) = 230,9 / 300 = 0,770 A; I_nom,sec(LV) = 1.732,1 / 2.000 = 0,866 A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan arus basis nominal tersebut, daya 60 MVA menghasilkan tepat 1,00 p.u. pada kedua sisi transformator ketika dikalikan faktor koreksi numerik di dalam rele 87T. Karena sisi 20 kV adalah belitan delta dengan zig-zag earthing trafo di luar CT 87T, proteksi REF LV dipasang khusus pada unit zig-zag tersebut. Latihan: Mengapa sisi LV 20 kV dalam studi kasus ini tidak memiliki terminal netral langsung di tangki transformator utama?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada konfigurasi standar gardu induk 150/20 kV tipikal Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan parameter Bab 2, Bab 3, Bab 5, dan Bab 8 ke satu studi kasus terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rasio CT 1.200/1 A dari buku manual gardu lain tanpa mengecek kecocokan dengan daya pengenal 60 MVA unit yang dihitung.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Setting Biased Differential 87T dan Blokir Harmonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lengkap nilai pickup I_s1, Slope 1, Slope 2, breakpoint, harmonik ke-2/ke-5, dan 87H.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Error total potensial pada beban penuh = |OLTC −15%| + |CT HV 3%| + |CT LV 3%| + |Rele 2%| = 23%. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Dengan margin keamanan, ditetapkan I_s1 = 0,25 p.u., Slope 1 k_1 = 30%, Breakpoint I_bp = 1,5 p.u., dan Slope 2 k_2 = 60% untuk melindungi saturasi CT eksternal. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Kompensasi vektor disetel YNd5, Zero-Seq Elimination HV = ON (LV = OFF), blokir harmonik ke-2 k_2f = 15% (cross-block 150 ms), harmonik ke-5 k_5f = 30%, dan unrestrained 87H = 8,5 p.u. (Sumber: Ziegler, G., 2011, Numerical Differential Principles)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva 87T: I_s1 = 0,25 p.u.; k_1 = 30%; I_bp = 1,5 p.u.; k_2 = 60%; 87H = 8,5 p.u.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas trip pada I_rest = 1,0 p.u. (tap ekstrem 15%): I_diff_trip = 0,30 × 1,0 = 0,30 p.u. > spill current 0,23 p.u. (margin aman 30%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada arus through-fault 15 kA di sisi 150 kV (I_rest ≈ 65 p.u., atau dibatasi impedansi trafo Z = 12,5% → maksimum through-fault sisi HV adalah 1 / 0,125 = 8,0 p.u.), batas trip Slope 2 = 0,30 × 1,5 + 0,60 × (8,0 − 1,5) = 0,45 + 3,90 = 4,35 p.u. (aman menahan saturasi parsial CT hingga > 54%). Latihan: Hitung arus through-fault maksimum sisi LV (kA) untuk Z_trafo = 12,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi impedansi sumber sistem tidak terhingga untuk batas atas konservatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan rumus Bab 5A–5D secara nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung arus through-fault 15 kA sebagai arus yang mengalir melewati trafo tanpa membatasi dengan impedansi bocor trafo Z = 12,5%.</p>
  </details>
  <details>
  <summary><h3>C. Desain High-Impedance 64REF Sisi HV 150 kV (R_stab & Metrosil)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tegangan stabilisasi V_s, resistor R_stab, batas Metrosil, dan sensitivitas arus primer efektif sisi 150 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus through-fault maksimum melintasi belitan trafo (dibatasi Z = 12,5%) adalah I_f,max = 230,9 / 0,125 = 1.847 A (dengan faktor sumber luar 150 kV untuk gangguan tanah sisi HV hingga 10 kA = 33,3 A sec pada CT 300/1 A). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Tegangan stabilisasi dihitung secara konservatif pada arus eksternal I_f,sec = 15 A (sekitar 4,5 kA primer atau sesuai arus batas desain CT HV) dengan R_ct = 3,2 Ω dan R_lead = 1,0 Ω: V_s = 15 × (3,2 + 2 × 1,0) = 78 V → dipilih V_set = 85 V. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Dengan arus kerja rele I_r = 0,05 A (50 mA), dibutuhkan resistor penstabil R_stab = 85 / 0,05 = 1.700 Ω ditambah Metrosil C = 450, β = 0,25 paralel. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_set = 85 V; R_stab = 1.700 Ω; Metrosil C = 450, β = 0,25; V_k,min = 2 × 85 = 170 V (aktual 450 V → Aman!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas primer efektif: I_op,pri = 300 × (0,05 + 4 × 0,015 + 0,0013) = 300 × 0,1113 = 33,4 A primer (hanya 14,5% dari I_nom,HV!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan V_k aktual 450 V yang jauh di atas syarat minimum 170 V (margin 2,6×), sistem 64REF 150 kV ini menjamin stabilitas penuh saat gangguan tanah eksternal sekaligus mampu mendeteksi gangguan tanah internal sekecil 33,4 A primer dalam waktu kurang dari 20 ms. Latihan: Evaluasi daya panas sesaat pada resistor R_stab = 1.700 Ω apabila Metrosil menjepit tegangan puncak pada 1.000 V (707 V RMS).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai arus through-fault desain aktual wajib mengikuti hasil studi hubung singkat resmi utilitas setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan utuh seluruh rumus Bab 2B dan Bab 8A–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih V_set di atas V_k / 2 sehingga melanggar syarat stabilitas saturasi CT.</p>
  </details>
  <details>
  <summary><h3>D. Desain Low-Impedance 87N Sisi LV 20 kV (Trafo Zig-Zag + NGR 40 Ω)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun setting 87N pada trafo pembumian zig-zag 20 kV dengan NGR 40 Ω untuk memperoleh cakupan proteksi optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus batas gangguan tanah NGR 40 Ω pada tegangan fasa-netral 20 kV adalah I_NGR,max = 11.547 / 40 = 288,7 A. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Karena dipasang di unit zig-zag terpisah, dipilih CT fasa masuk zig-zag 400/1 A dan CT netral NGR 400/1 A (identik, rasio ideal 1:1). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Setting 87N numerik ditetapkan: pickup minimum I_set = 10% (40 A primer / 0,10 A sec), Slope = 25%, dan cek sudut direksional aktif (izinkan trip bila |θ| < 100°). (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_NGR,max = 288,7 A; I_set,87N = 40 A primer; Slope = 25%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cakupan belitan terlindungi: %Protected = [1 − (40 / 288,7)] × 100% = 86,1%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika terjadi gangguan tanah di penyulang 20 kV (luar zona zig-zag), I_res = 280 A∠0° dan I_N = 280 A∠180° sehingga I_op = 0 A dan cek arah memblokir trip. Saat terjadi gangguan internal di belitan zig-zag pada posisi x = 20% dari netral (I_f ≈ 57,7 A > 40 A), rele 87N trip instan dalam 22 ms. Latihan: Hitung persentase cakupan belitan jika pickup diturunkan menjadi 7,5% (30 A primer).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan termal daya resistor NGR 40 Ω.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi cakupan sistem pembumian sisi LV Studi Kasus 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pickup 87N di angka default 30% basis 400 A (= 120 A) yang hanya melindungi 58% belitan.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Parameter Terpadu Siap Uji Komisioning</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum seluruh angka setting 87T, 64REF HV, dan 87N LV dalam satu lembar kerja terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh parameter dinormalisasi ke basis daya 60 MVA dan diberi satuan eksplisit (p.u., A sekunder, Ω, V, %) agar siap diinput oleh tim komisioning. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Dokumen setting turut menyertakan nilai batas toleransi uji ±5% sesuai IEC 60255-187-1 untuk mempercepat penentuan lulus/gagal di lapangan. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Rangkaian uji wajib akhir mencakup load check 87T/87N serta uji injeksi primer polaritas CT netral sebelum trafo dibebani. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setting Sheet = lembar resmi yang ditandatangani perancang dan pengawas proteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan: (1) 87T: YNd5, ZSE HV=ON, I_s1=0,25, k_1=30%, k_2=60%, H2=15%, H5=30%, 87H=8,5; (2) 64REF HV: V_set=85 V, R_stab=1.700 Ω, I_op=33,4 A pri; (3) 87N LV: I_set=40 A pri (10%), Slope=25%, cakupan 86,1%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang lulus uji ramp pickup ±5% untuk 64REF HV (V_set = 85 V) adalah 80,75 V hingga 89,25 V, sedangkan untuk 87T I_s1 (0,25 p.u.) berada di antara 0,2375 p.u. hingga 0,2625 p.u. Latihan: Tentukan rentang lulus uji ramp ±5% untuk elemen 87N LV (0,10 A sekunder).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk spesifikasi trafo 60 MVA contoh ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Bab 1–16 ke satu hasil kerja nyata siap eksekusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan tabel setting tanpa menyertakan hasil uji rasio/eksitasi CT aktual lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Sinergi Lapis Proteksi 87T + REF + Buchholz + 51G pada Trafo 60 MVA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan skenario kegagalan untuk memastikan tidak ada celah (blind spot) proteksi pada unit transformator 60 MVA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1 (Flashover bushing 150 kV luar): diputus instan oleh 87T (22 ms) dan 64REF HV (18 ms); Buchholz diam. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Skenario 2 (Hubung singkat 2 lilitan dalam tangki): terdeteksi dini oleh alarm Buchholz Stage 1; 87T dan REF belum bereaksi hingga gangguan membesar. (Sumber: EN 50216-2:2002)</li>
    <li>Skenario 3 (Gangguan tanah dekat netral zig-zag): diputus instan oleh 87N LV (22 ms); bila gagal, dibackup oleh 51G (1,2 s). (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defense in depth = strategi proteksi berlapis tanpa titik kegagalan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh keluaran trip 87T, 64REF HV, 87N LV, dan Buchholz Stage 2 diarahkan menuju Master Lockout 86T yang memutus PMT 150 kV dan 20 kV sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggabungan tiga teknologi independen (elektrik diferensial, elektrik netral REF, mekanis gas Buchholz) menjadikan ketersediaan proteksi total melampaui 99,9% terhadap seluruh spektrum kerusakan transformator. Latihan: Pada skenario mana rele 87T dan REF tidak dapat bekerja tetapi rele 51G tetap harus bekerja?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Studi Kasus 1 sebelum beralih ke Studi Kasus 2 (Generator & Auto-Trafo) di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan integrasi penuh antara Buku 43 (Buchholz) dan Buku 44 (Diferensial & REF).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus salah satu proteksi karena menganggap lapisan lain sudah 100% mencakup semua jenis gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 2: Proteksi 87G/87N Generator Pembangkit & Evaluasi Retrofit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan proteksi diferensial stator generator 30 MW ber-NGR rendah serta perencanaan retrofit sistem 64REF lama ke IED numerik 87N.</p>
  <details>
  <summary><h3>A. Data Sistem Generator 30 MW, 11 kV dan Konfigurasi CT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun parameter dasar generator sinkron yang terhubung langsung ke busbar pembangkit dengan pembumian NGR rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit studi kasus: Generator sinkron 30 MW (cos φ = 0,85 → 35,3 MVA), 11 kV, I_nom = 1.852 A, X_d'' = 16%, rasio X/R = 35. (Sumber: IEEE Std C37.102-2006)</li>
    <li>Pembumian netral melalui NGR 16 Ω (I_NGR,max = 6.351 / 16 = 396,9 A) untuk membatasi arus gangguan tanah sambil tetap memungkinkan selektivitas 87N. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>CT sisi terminal dan CT sisi netral 87G identik: 2.500/1 A (5P20, Wye); CT khusus kaki NGR: 500/1 A (5P20) untuk fungsi 87N dan 51G. (Sumber: IEC 61869-2:2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_nom,gen = 35.294 / (√3 × 11) = 1.852 A; I_NGR,max = (11.000 / √3) / 16 = 396,9 A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi arus nominal pada CT 2.500/1 A: I_nom,sec = 1.852 / 2.500 = 0,741 A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena rasio X/R generator tinggi (35 pada 50 Hz → konstanta waktu DC τ = 35 / 314,16 = 111 ms), analisis saturasi CT menjadi perhatian utama pada setting Slope 2 rele 87G. Latihan: Hitung arus hubung singkat simetris maksimum 3-fasa generator jika X_d'' = 16%.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis generator pembangkit industri/IPP skala menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep Bab 6 dan Bab 12B secara utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva saturasi trafo biasa (X/R = 10) saat merancang kestabilan CT generator (X/R = 35–50).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Setting 87G Sensitif Tinggi (Biased Differential)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pickup minimum, Slope 1, Slope 2, dan breakpoint untuk perlindungan inti stator generator 30 MW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena tidak ada OLTC maupun inrush magnetisasi pada generator, pickup minimum ditetapkan peka di angka I_s1 = 0,08 p.u. (148 A primer). (Sumber: IEEE Std C37.102-2006)</li>
    <li>Slope 1 ditetapkan k_1 = 10% hingga breakpoint I_bp = 1,2 p.u., sedangkan Slope 2 dinaikkan menjadi k_2 = 50% untuk menjaga stabilitas saat gangguan eksternal X/R = 35. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Blokir harmonik ke-2 dan ke-5 dinonaktifkan (OFF) karena generator tidak menghasilkan arus inrush magnetisasi saat sinkronisasi normal. (Sumber: Blackburn, J. L. & Domin, T. J., 2014, Protective Relaying, Ed. 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setting 87G: I_s1 = 0,08 p.u.; k_1 = 10%; I_bp = 1,2 p.u.; k_2 = 50%; Harmonik Block = OFF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas trip beban penuh (I_rest = 1,0 p.u.): I_diff_trip = 0,10 × 1,0 = 0,10 p.u. (185 A). Cek gangguan eksternal I_rest = 6,25 p.u. (1 / 0,16): batas trip = 0,12 + 0,50 × (6,25 − 1,2) = 2,645 p.u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila terjadi hubung singkat antar-fasa kecil di slot stator yang menghasilkan I_diff = 220 A (0,12 p.u.) saat generator berbeban setengah (0,5 p.u.), rele 87G langsung memutus PMT dan field breaker dalam waktu kurang dari 18 ms. Latihan: Mengapa setting 87G tidak perlu memasang elemen unrestrained 87H tinggi seperti pada 87T?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada gangguan fasa internal stator; perlindungan rotor dibahas pada buku proteksi generator khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup desain fasa generator sebelum perhitungan 87N stator tanah di Subbab 18C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin aktif blokir harmonik ke-2 dari rele 87T ke 87G sehingga menghambat trip saat gangguan stator ber-saturasi CT.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Setting 87N Stator Generator Ber-NGR 16 Ω</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase belitan stator yang terlindungi oleh 87N low-impedance menggunakan rasio CT terminal 2.500/1 A dan CT netral 500/1 A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio mismatch antara CT terminal (2.500/1 A) dan CT netral (500/1 A) adalah 5:1, masih berada di dalam batas resolusi operasional yang direkomendasikan banyak IED numerik modern. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Pickup 87N ditetapkan pada 10% dari arus batas NGR (≈ 40 A primer, atau 0,08 A sec pada CT 500/1 A dan 0,016 A sec pada CT 2.500/1 A) dengan Slope 30% dan filter fundamental 50 Hz aktif menolak harmonik ke-3. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Persentase belitan stator yang terlindungi mencapai [1 − (40 / 396,9)] × 100% = 89,9% (jauh melampaui kemampuan 87G biasa!). (Sumber: IEEE Std C37.102-2006)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_set,87N = 40 A primer; I_NGR,max = 396,9 A; %Protected = 89,9%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terjadi gangguan tanah pada posisi x = 15% dari titik netral generator: I_f = 0,15 × 396,9 = 59,5 A > 40 A → 87N trip instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada beban puncak saat arus harmonik ke-3 di kabel NGR mencapai 22 A true-RMS, filter DFT 50 Hz pada IED 87N sepenuhnya menyaring komponen 150 Hz tersebut sehingga tidak terjadi false trip. Latihan: Mengapa disarankan mempertimbangkan Core Balance CT (CBCT) rasio 500/1 A pada kabel keluar generator bila tersedia ruang?</p>
  <h4>Batas Cakupan</h4>
  <p>10,1% bagian terbawah stator dekat netral tidak terlindungi oleh 87N dan umumnya ditangani proteksi tegangan lebih harmonik ke-3 (27TN) pada unit besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12B dan Bab 12D dalam satu perhitungan lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arus rating NGR 397 A tanpa memfilter harmonik ke-3 saat mengevaluasi keandalan pickup 40 A.</p>
  </details>
  <details>
  <summary><h3>D. Perencanaan Retrofit 64REF Elektromekanis Lama ke IED Numerik 87N</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tahapan migrasi aman saat mengganti rele high-impedance tua ke platform digital tanpa mengorbankan kontinuitas operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak gardu induk berusia di atas 25 tahun memiliki rele 64REF elektromekanis tua yang suku cadangnya dihentikan (obsolete) dan tidak memiliki perekam COMTRADE. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
    <li>Selama retrofit, bila inti CT PX lama masih sehat (hasil uji V_k & I_e lulus), inti tersebut tetap dapat dipakai untuk IED 87N baru setelah resistor penstabil R_stab dan Metrosil eksternal dilepas! (Sumber: IEEE Std C37.91-2021)</li>
    <li>Alternatifnya, bila ingin tetap memakai arsitektur high-impedance dengan fasilitas perekam modern, dapat dipasang rele numerik tegangan lebih/arus yang tetap memakai R_stab dan Metrosil terverifikasi. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Obsolete = dihentikan produksinya; Parallel drop-in = pemasangan berdampingan sementara saat pengujian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman retrofit ke 87N low-impedance: (1) uji rasio/eksitasi/polaritas seluruh CT lama, (2) lepas paralel CT fasa-netral, (3) lepas R_stab dan Metrosil, (4) hubungkan masing-masing CT ke kanal ADC terpisah IED 87N, (5) uji injeksi sudut 0°/180° & load check.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek retrofit gardu 150 kV mengganti rele 64REF tahun 1995 ke IED 87T/87N terpadu. Resistor R_stab 1.500 Ω dan Metrosil dilepas dari rangkaian, pengawatan 4 CT dipisahkan ke masing-masing terminal ADC, dan diuji stabilitas sudut 180° sebelum energisasi. Latihan: Apa bahaya fatal jika teknisi lupa melepas R_stab 1.500 Ω saat menyambungkannya ke input arus 87N low-impedance?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan anggaran biaya (CAPEX) retrofit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan insinyur lapangan menghadapi peremajaan aset gardu induk.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan keempat CT tetap terhubung paralel ke satu terminal input saja ketika menggunakan algoritma 87N low-impedance.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Jaringan Paralel dan Koordinasi Busbar Sekitarnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada blind spot antara zona proteksi diferensial generator/trafo dengan zona busbar yang belum dibahas di buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas zona akhir 87G/87T harus selalu bersinggungan tumpang tindih (overlap) dengan CT incoming busbar agar setiap jengkal busduct dan pemutus tenaga terlindungi oleh minimal satu proteksi cepat. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Proteksi diferensial busbar (87B) bekerja dengan filosofi KCL serupa namun berada di luar ruang lingkup teknis Buku 44 ini. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Setiap kali terjadi perluasan gardu induk (penambahan bay baru), verifikasi ulang penempatan CT batas zona wajib dilakukan guna menjaga integritas overlap. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Blind spot = titik mati pada busbar/switchgear di antara dua zona CT yang tidak terlindungi proteksi unit mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan overlap: pastikan CT trafo berada di sisi busbar setelah PMT, sementara CT incoming/busbar berada di sisi trafo sebelum PMT.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemutus tenaga 150 kV dengan CT sisi dalam terpisah, overlap di sepanjang ruang pemutus memastikan gangguan di dalam ruang pemutus SF6 tetap diputus cepat oleh salah satu proteksi unit atau keduanya. Latihan: Mengapa penempatan CT hanya pada satu sisi PMT dapat menyisakan titik buta saat gangguan terjadi tepat di bushing PMT sisi lawan?</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas desain dan setting differential busbar (87B) — kandidat buku terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas ruang lingkup resmi Buku 44.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kubikel switchgear sudah aman tanpa memeriksa diagram penempatan fisik CT (CT orientation diagram).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Perbandingan Studi Kasus 1 (Trafo) vs Studi Kasus 2 (Generator)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyandingkan perbedaan kunci parameter 87T vs 87G dan 64REF vs 87N dari kedua studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>87T (Trafo 60 MVA) memakai pickup 0,25 p.u., Slope 1 30%, blokir H2/H5 aktif, serta kompensasi YNd5 dan eliminasi I_0; sedangkan 87G (Generator 30 MW) memakai pickup 0,08 p.u., Slope 1 10%, tanpa blokir harmonik, dan tanpa kompensasi sudut. (Sumber: IEEE Std C37.91-2021; IEEE Std C37.102-2006)</li>
    <li>64REF HV mengandalkan tegangan stabilisasi V_set = 85 V, R_stab = 1.700 Ω, dan CT PX identik; sedangkan 87N LV/Gen memakai bias perangkat lunak dan mendukung rasio CT tidak identik. (Sumber: Tiza Group Guide 87N/64REF)</li>
    <li>Kedua arsitektur menuntut disiplin sama: pengujian polaritas mutlak, kestabilan through-fault, dan larangan energisasi ulang pasca-trip tanpa investigasi. (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel sintesis perbandingan parameter 87T/64REF vs 87G/87N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan inti: Pickup (0,25 vs 0,08 p.u.) | Slope 1 (30% vs 10%) | Harmonik Block (ON vs OFF) | Rasio CT REF (Identik vs Fleksibel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan membandingkan kedua studi kasus ini, pembaca langsung mengenali mengapa parameter tidak boleh disalin mentah dari satu jenis aset listrik ke aset lain. Latihan: Sebutkan 2 alasan mengapa generator 30 MW tidak membutuhkan fitur Zero-Sequence Elimination pada rele 87G-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis dua studi kasus utama dalam Buku 44.</p>
  <h4>Keterkaitan</h4>
  <p>Menghantar pembaca ke bab penutup spesifikasi & daftar periksa audit pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin template setting 87T ke generator 87G atau sebaliknya tanpa menyesuaikan karakteristik fisik masing-masing mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Spesifikasi Pengadaan, Keselamatan Kerja, dan Panduan Lapangan Final</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum parameter spesifikasi pengadaan IED 87T/87N dan paket 64REF, protokol keselamatan kerja CT, serta instrumen audit kesiapan proteksi.</p>
  <details>
  <summary><h3>A. Parameter Spesifikasi Pengadaan IED Diferensial dan Paket 64REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun checklist teknis saat menentukan spesifikasi pengadaan rele proteksi unit baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi IED 87T/87N wajib mencantumkan: standar IEC 60255-187-1, jumlah input arus analog (minimal 2×3 fasa + 1–2 netral), rating input (1 A atau 5 A), kemampuan perekam COMTRADE, dan dukungan IEC 61850/DNP3. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Spesifikasi paket high-impedance 64REF wajib mencantumkan: nilai tegangan stabilisasi V_set, kurva rating daya singkat resistor penstabil R_stab, konstanta C/β Metrosil, serta kurva V_k/R_ct keempat CT kelas PX. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Untuk seluruh sistem proteksi unit kritis, wajib disediakan pemisahan catu daya DC ganda (DC1/DC2) dan rele lockout manual reset 86T/86G. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC 60255-187-1 = standar spesifikasi dan uji kinerja rele diferensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist pengadaan minimum: Tipe (87T/87G/87N/64REF) | Rating 1A/5A | Tegangan DC 110/220V | Kelas CT PX/5P/TPY | Fitur CTS & COMTRADE | Sertifikat uji tipe.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengadaan panel proteksi trafo 150/20 kV mensyaratkan satu IED 87T utama (dengan fungsi 87N LV & harmonik H2/H5 terintegrasi), satu rele 64REF HV terpisah (dilengkapi R_stab & Metrosil), serta dua rele lockout 86T independen. Latihan: Mengapa keberadaan test block shorting-type menjadi syarat wajib pada spesifikasi panel proteksi diferensial?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur lelang komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh persyaratan teknis Bab 1–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan rele diferensial tanpa mencantumkan apakah gardu induk memakai CT sekunder 1 A atau 5 A.</p>
  </details>
  <details>
  <summary><h3>B. Standar Keselamatan Kerja (K3) Rangkaian Sekunder CT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegakkan aturan keselamatan mutlak untuk mencegah bahaya sengatan listrik dan ledakan isolasi akibat rangkaian sekunder CT terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian sekunder CT yang sedang dialiri arus beban primer TIDAK PERNAH boleh dibuka dalam keadaan tidak di-short circuit karena dapat membangkitkan tegangan puncak ribuan volt yang mematikan. (Sumber: IEEE Std C37.110-2007; PUIL 2020)</li>
    <li>Selalu gunakan test block tipe make-before-break (menutup jalur shorting terlebih dahulu sebelum memutus jalur menuju rele) serta gunakan sarung tangan isolasi saat melepas terminal CT. (Sumber: IEC 61869-2:2012)</li>
    <li>Pastikan titik pentanahan sekunder CT (single-point earthing) tidak ikut terputus saat pekerjaan pemeliharaan panel berlangsung. (Sumber: PUIL 2020)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Make-before-break = mekanisme sakelar uji yang menutup jalur pintas sebelum membuka jalur utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan 3 langkah aman CT: (1) Verifikasi izin kerja & APD, (2) Shorting sisi lapangan pada test block, (3) Ukur arus 0 A dengan tang ampere pada kabel menuju rele sebelum melepas baut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum mencabut plug uji rele 87T saat transformator masih berbeban, teknisi memasukkan test plug khusus tipe shorting dan memverifikasi tang ampere pada kawat rele menunjukkan 0,00 A. Latihan: Apa dua bahaya utama (fisik dan peralatan) jika rangkaian sekunder CT terbuka saat arus beban mengalir penuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan SOP keselamatan lokal gardu induk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keselamatan personel saat pengujian Bab 13–14 dan pemeliharaan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas kawat netral pentanahan CT sementara saat sedang melakukan pengukuran tahanan isolasi tanpa melepas sisi beban CT.</p>
  </details>
  <details>
  <summary><h3>C. Kesesuaian Rating Termal dan Kapasitas Pemutus Kontak Trip 86T/86G</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kontak output rele diferensial dan lockout mampu memutus beban induktif koil trip PMT tanpa terbakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koils trip PMT tegangan tinggi bersifat sangat induktif (L/R = 20–40 ms) sehingga kontak rele bantu yang memutusnya rentan mengalami busur listrik DC dan lengket jika ratingnya terlalu kecil. (Sumber: IEC 60255-27:2013)</li>
    <li>Keluaran kontak rele diferensial dan REF sebaiknya memicu koil rele lockout 86T berkapasitas kontak berat (≥ 10 A kontinu, rating break DC tinggi) yang selanjutnya mengendalikan PMT. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Pemeriksaan visual permukaan kontak dan pengukuran jatuh tegangan pada sistem 110/220 VDC saat uji trip aktual mencegah kegagalan operasi tersembunyi. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L/R = konstanta waktu induktif rangkaian koil DC (ms).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi beban: I_coil_PMT = V_DC / R_coil. Pastikan rating pemutusan kontak 86T pada 110 VDC L/R = 40 ms melampaui I_coil_PMT dengan margin ≥ 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah PMT 150 kV memiliki dua koil trip masing-masing berarus 6 A pada 110 VDC. Kontak output mikro rele 87T (rating 0,5 A DC break) dihubungkan ke koil 86T (0,2 A), lalu kontak berat 86T yang telah tersertifikasi memutus beban induktif 10 A menembakkan koil PMT. Latihan: Mengapa rangkaian arus searah (DC) jauh lebih sulit diputus kontaknya dibandingkan arus bolak-balik (AC) pada tegangan sama?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain mekanisme kumparan solenoid PMT.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek integrasi trip Bab 16F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan langsung kontak alarm kecil rele numerik ke koil trip PMT berarus besar.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi As-Built, Single Line Diagram, dan Arsip Proteksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan standar arsip gambar pengawatan, label ferrule, dan perhitungan setting agar pemeliharaan masa depan bebas salah sambung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap panel proteksi 87T/87G/REF wajib dilengkapi gambar Single Line Diagram (SLD) zona CT terbaru, skematik pengawatan DC/CT (as-built drawing), dan lembar setting terakhir. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Penomoran label ferrule pada seluruh kabel CT wajib konsisten (misal A10/B10/C10/N10) di sisi switchyard, marshalling kiosk, dan ruang rele. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Setiap perubahan lapangan pasca-komisioning (red-line markup) wajib diperbarui ke dokumen master digital dalam waktu maksimal 30 hari. (Sumber: CIGRE Technical Brochure 463, 2011)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>As-built drawing = gambar teknik akhir yang mencerminkan kondisi pengawatan fisik aktual di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi folder arsip wajib per aset: (1) Datasheet & kurva eksitasi CT, (2) Studi perhitungan setting 87T/REF, (3) File setting asli IED + PDF, (4) Laporan komisioning & load check, (5) Gambar as-built.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat gangguan kabel kontrol terjadi pukul 03:00 WIB, keberadaan label ferrule konsisten dan gambar as-built di dalam pintu panel memungkinkan teknisi menemukan kawat CT S1 yang putus dalam 15 menit tanpa menebak-nebak. Latihan: Sebutkan 2 risiko utama jika gambar as-built tidak pernah diperbarui pasca-proyek retrofit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen dokumen CAD perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keberlanjutan pengoperasian aman selama 30–40 tahun masa pakai transformator.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan coretan tangan revisi pengawatan hanya ada di satu kertas robek tanpa pernah disalin ke arsip digital gardu.</p>
  </details>
  <details>
  <summary><h3>E. Kartu Referensi Cepat (Quick Reference Card) Operator & Teknisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan satu halaman ringkasan prinsip utama dan aturan larangan mutlak untuk dipasang di ruang kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 1: Trip 87T/87G/64REF/87N = Kunci 86T/86G → DILARANG energisasi ulang → Lakukan 5 gerbang verifikasi (Visual/Buchholz, COMTRADE, DGA, IR/TTR/WR, Sekunder). (Sumber: IEEE Std C37.91-2021)</li>
    <li>Aturan 2: Rangkaian CT = WAJIB shorting sebelum dilepas; pantau pentanahan tunggal (single-point earthing). (Sumber: IEEE Std C37.110-2007)</li>
    <li>Aturan 3: Komisioning akhir = WAJIB load check pada beban ≥ 10% (I_diff < 5%, sudut selisih 180° ±3°). (Sumber: IEC 60255-187-1:2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>QRC = panduan visual cepat ruang kontrol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter referensi cepat: 87T pickup 0,20–0,30 p.u. | 87G pickup 0,05–0,10 p.u. | H2 block 15% | H5 block 30% | 64REF V_k ≥ 2·V_set.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator shift malam yang melihat lampu '87N Trip' menyala langsung merujuk QRC dan segera mengamankan file COMTRADE, memeriksa jendela Buchholz, serta menahan permintaan energisasi ulang dari pusat beban sampai tim ahli selesai menguji. Latihan: Lengkapi kalimat berikut: 'Pada gangguan tanah eksternal dengan polaritas CT netral benar, sudut fasa antara I_res dan I_N harus terbaca ... derajat'.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti buku panduan pabrikan IED spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kaidah kunci Buku 44 dalam format praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyandarkan keputusan darurat hanya pada hafalan tanpa kartu referensi tertulis di panel.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Audit Akhir Kepatuhan Proteksi Diferensial & REF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan lembar evaluasi 10 poin untuk mengaudit kelayakan instalasi 87T/87G dan 64REF/87N di gardu induk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit menyeluruh mencakup empat dimensi: kesesuaian kelas/polaritas CT, keakuratan parameter setting (rasio/vektor/ZSE/harmonik/slope), integritas komponen eksternal (R_stab/Metrosil bila 64REF), dan kesiapan jalur trip 86T/SCADA. (Sumber: IEEE Std C37.91-2021)</li>
    <li>Temuan berstatus kritis (misal polaritas CT terbalik, V_k kurang dari 2×V_set, atau pentanahan ganda CT) wajib langsung diperbaiki sebelum pemadaman berikutnya. (Sumber: IEC 60255-187-1:2021)</li>
    <li>Penerapan audit berkala menjaga tingkat Security dan Dependability proteksi unit tetap tinggi sepanjang masa operasi aset. (Sumber: Tiza Group Guide 87N/64REF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor Audit = (Poin Lulus / 10) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>10 Poin Audit Kritis: (1) Single-point CT ground, (2) Polaritas CT terverifikasi primer/load check, (3) V_k CT ≥ 2·V_set pada 64REF, (4) R_stab & Metrosil sehat, (5) Grup vektor cocok, (6) Zero-Seq Elim ON di sisi Y-tanah, (7) H2/H5 block & 87H teruji, (8) Cakupan belitan REF ≥ 80%–85%, (9) Trip masuk 86T semua sisi, (10) Arsip setting & COMTRADE lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit pada transformator 150/20 kV menunjukkan skor 90% karena satu temuan sedang: belum ada label ferrule lengkap di kotak terminal CT netral NGR. Temuan dijadwalkan perbaikan pada pemeliharaan triwulan terdekat. Latihan: Tentukan poin audit mana yang wajib diberi status DARURAT/KRITIS jika ditemukan ZSE masih OFF pada sisi bintang berpentanahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian 19 bab Blueprint Rele Diferensial dan Restricted Earth Fault (REF).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seri rumpun Sistem Proteksi dan Relai (Buku 42: Rele Jarak, Buku 43: Buchholz, Buku 44: Diferensial & REF).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem proteksi sudah 100% lulus audit hanya karena lampu status rele di depan panel berwarna hijau.</p>
  </details>
</details>
