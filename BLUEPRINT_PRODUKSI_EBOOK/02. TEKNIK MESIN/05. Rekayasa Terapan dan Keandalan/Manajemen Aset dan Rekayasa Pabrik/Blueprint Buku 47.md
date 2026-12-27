<h1>Urat Nadi Pabrik: Utilitas Steam, Udara, dan Air</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Batas Cakupan:</strong> Sistem utilitas pabrik sebagai aset: jaringan uap (steam header, steam trap, pengembalian kondensat, dan flash steam), udara tekan (suplai, transmisi, permintaan, kualitas, dan kebocoran), air pendingin (cooling water) dan air dingin (chilled water), air demineralisasi (demin water), nitrogen (N2), serta distribusi bahan bakar cair dan gas; neraca utilitas terpadu (utility balance); pemantauan, EnPI, EnB, dan target efisiensi dalam kerangka ISO 55001:2024 dan ISO 50001:2018. Desain ketel dan HRSG dibahas pada Buku 36 (Konversi Energi dan Termofluida), sedangkan desain termal heat exchanger dibahas pada Buku 42 (Perpindahan Kalor dan Massa). Buku ini TIDAK membahas teknologi komponen utilitas per sistem secara mendalam (steam → Buku 54; udara tekan → Buku 55; efisiensi termal chilled water dan cooling tower → Buku 56; air → Buku 57; motor → Buku 58), tidak membahas desain perpipaan detail (rumpun Gambar Teknik, CAD, dan Simulasi), serta tidak membahas kelistrikan daya (Bidang 04 KELISTRIKAN).</p>

<p><strong>Struktur Standar:</strong> 18 bab, 93 subbab ([5,5,5,5,6,5,5,5,5,5,5,6,5,5,5,6,5,5]), seluruhnya dilengkapi 8 label Brief berurutan (<em>Tujuan, Poin bahasan, Definisi &amp; notasi, Rumus &amp; prosedur, Contoh &amp; latihan, Batas Cakupan, Keterkaitan, Kesalahan umum</em>).</p>

<details>
<summary><h2>Bab 1: Peta Sistem Utilitas Pabrik sebagai Aset Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan jaringan utilitas pabrik (uap, udara tekan, air pendingin/dingin, air demineralisasi, nitrogen, dan bahan bakar) sebagai sistem aset fisik dalam kerangka ISO 55001:2024 dan ISO 50001:2018 tanpa masuk ke perancangan detail ketel atau perpipaan.</p>

  <details>
  <summary><h3>A. Taksonomi Enam Utilitas Inti Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi layanan energi dan fluida proses pada fasilitas manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan enam utilitas pabrik beserta fungsi layanan, parameter tekanan/suhu kerja, dan batas kepemilikan asetnya pada konteks taksonomi enam utilitas inti pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Header uap (steam), udara tekan, air pendingin/chilled water, air demineralisasi (demin), nitrogen (N2), dan bahan bakar cair/gas</li>
    <li>Pembedaan utilitas energi (steam, udara tekan, bahan bakar) dan utilitas fluida proses (demin, N2)</li>
    <li>Pemetaan batas suplai, distribusi, dan pengguna akhir (end-use)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Utilitas pabrik (plant utility) adalah sistem penunjang terpusat yang mengalirkan energi termal, daya pneumatik, fluida pendingin, atau gas inert ke unit proses. Tekanan kerja dinyatakan dalam $\text{bar(g)}$ dan laju alir dalam $\text{t/h}$, $\text{Nm}^3/\text{min}$, atau $\text{m}^3/\text{h}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar induk utilitas (utility asset register): (1) identifikasi kode header/jalur, (2) catat media dan rentang $P, T$, (3) tetapkan satuan laju alir baku, (4) petakan titik serah terima (battery limit) ke unit proses, dan (5) tandai tingkat kekritisan produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebuah pabrik kimia mengoperasikan 6 utilitas: steam MP $10\text{ bar(g)}$, udara instrumen $6{,}5\text{ bar(g)}$, cooling water $30/38\ ^\circ\text{C}$, chilled water $7/12\ ^\circ\text{C}$, air demin konduktivitas $< 1{,}0\ \mu\text{S/cm}$, dan N2 $5\text{ bar(g)}$. Total 6 baris register selesai dengan titik batas jelas. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain ketel/HRSG (Buku 36) maupun desain detail perpipaan (CAD/Piping).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi penentuan kekritisan aset di subbab B dan seluruh neraca utilitas pada Bab 12. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.1, 6.2.1); ISO 50001 (ISO, 2018, EnPI, EnB, SEU).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan udara instrumen dan udara pabrik dalam satu kelas tekanan tanpa membedakan titik embun (dew point).</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan Utilitas dengan ISO 55001:2024 dan SAMP</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan sasaran pabrik menjadi rencana manajemen aset utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaitkan target keandalan dan ketersediaan header utilitas ke dalam Strategic Asset Management Plan (SAMP) sesuai ISO 55001:2024 pada konteks penyelarasan utilitas dengan iso 55001:2024 dan samp.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausul 4.1 konteks organisasi dan Klausul 6.2.1 SAMP</li>
    <li>Keseimbangan biaya, risiko, dan kinerja utilitas sepanjang siklus hidup</li>
    <li>Pengelolaan data dan informasi aset sebagai aset terukur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SAMP}$ adalah dokumen strategis yang mengikat tujuan organisasi dengan sasaran manajemen aset. Ketersediaan operasional ($A_o$) didefinisikan sebagai $A_o = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$ (tanpa dimensi, atau $\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan dampak finansial per jam henti utilitas, (2) hitung $A_o$ historis tiap header, (3) tetapkan sasaran $A_o$ di SAMP berdasarkan risiko produksi, dan (4) susun anggaran pemeliharaan preventif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header steam utama mencatat $\text{MTBF} = 4.350\text{ jam}$ dan $\text{MTTR} = 30\text{ jam}$. Maka $A_o = 4.350 / (4.350 + 30) = 0{,}9932$ ($99{,}32\%$). Jika target SAMP $99{,}50\%$, celah ketersediaan adalah $0{,}18$ poin persen. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menerapkan kerangka ISO 55001:2024 pada tingkat sistem utilitas; tidak membahas audit sertifikasi lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan taksonomi 1A ke kerangka manajemen energi ISO 50001:2018 pada subbab C. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.1, 6.2.1); ISO 50001 (ISO, 2018, EnPI, EnB, SEU).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan target ketersediaan seragam $99{,}9\%$ untuk seluruh jalur tanpa menghitung biaya redundansi.</p>
  </details>

  <details>
  <summary><h3>C. Integrasi ISO 50001:2018: SEU, EnB, dan EnPI</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi pengguna energi signifikan di ruang lingkup utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan Significant Energy Use (SEU), Energy Baseline (EnB), dan Energy Performance Indicator (EnPI) untuk jaringan utilitas pabrik pada konteks integrasi iso 50001:2018: seu, enb, dan enpi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi SEU (misal stasiun kompresor dan distribusi uap)</li>
    <li>Penetapan periode EnB dan variabel relevan (jam produksi, ton output)</li>
    <li>Rumusan EnPI spesifik seperti $\text{kWh/Nm}^3$ atau $\text{GJ/t produk}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EnPI}$ mengukur kinerja energi relatif terhadap keluaran produksi. Untuk utilitas spesifik, $e_{\text{sp}} = E_{\text{in}} / Q_{\text{out}}$ dengan satuan $\text{kWh/m}^3$ atau $\text{MJ/t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kumpulkan konsumsi energi bulanan 12 bulan terakhir, (2) identifikasi sistem dengan pangsa $> 10\%$ konsumsi pabrik sebagai SEU, (3) tetapkan model regresi EnB terhadap volume produksi, dan (4) pantau deviasi EnPI bulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pabrik memproduksi $25.000\text{ t/tahun}$ dengan konsumsi uap $37.500\text{ t/tahun}$ dan udara tekan $1.200\text{ MWh/tahun}$. EnPI uap awal $= 37.500 / 25.000 = 1{,}50\text{ t uap/t produk}$. Target penurunan $5\%$ setara $1{,}425\text{ t uap/t produk}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada indikator utilitas tingkat pabrik, bukan audit listrik panel motor individu (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sasaran ISO 55001:2024 (1B) dengan neraca massa dan energi utilitas di Bab 12. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.1, 6.2.1); ISO 50001 (ISO, 2018, EnPI, EnB, SEU).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan total kWh bulanan secara mentah tanpa menormalisasi terhadap volume produksi.</p>
  </details>

  <details>
  <summary><h3>D. Hierarki Kekritisan Aset Utilitas dan Risiko Henti</h3></summary>
  <p><strong>Catatan:</strong> Penentuan prioritas inspeksi dan suku cadang utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengurutkan aset utilitas berdasarkan matriks konsekuensi kegagalan terhadap keselamatan, lingkungan, dan kehilangan produksi pada konteks hierarki kekritisan aset utilitas dan risiko henti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan utilitas single-point-of-failure (SPOF) dan jalur paralel</li>
    <li>Skor kekritisan berbasis probabilitas dan konsekuensi</li>
    <li>Kaitan kekritisan dengan strategi redundansi $N+1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks risiko sederhana $R = P_{\text{skor}} \times C_{\text{skor}}$, dengan skala $1$–$5$ masing-masing sehingga $R \in [1, 25]$. Kategori Kritis ditetapkan untuk $R \ge 15$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar simpul header, katup PRV, receiver, dan pompa sirkulasi, (2) nilai skor $P$ dari riwayat gangguan, (3) nilai skor $C$ dari biaya henti per jam dan risiko K3, (4) hitung $R$ dan kelompokkan kelas A/B/C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Katup pengurang tekanan (PRV) header MP tanpa bypass memiliki $P = 3$ dan $C = 5$, menghasilkan $R = 15$ (Kelas A, kritis). Jalur udara bengkel cadangan memiliki $P = 2, C = 2, R = 4$ (Kelas C). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis FMEA mendalam tingkat komponen mekanis (rumpun FMEA).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan penempatan instrumentasi pengukur pada subbab E dan prioritas pemeliharaan Bab 15. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.1, 6.2.1); ISO 50001 (ISO, 2018, EnPI, EnB, SEU).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan seluruh utilitas sebagai kelas kritis sehingga anggaran pemeliharaan tersebar tidak fokus.</p>
  </details>

  <details>
  <summary><h3>E. Titik Batas Kepemilikan dan Antarmuka Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan tumpang tindih tanggung jawab antara utilitas dan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan batas antarmuka operasional antara aset utilitas pabrik, peralatan pembangkit, dan unit pengguna proses pada konteks titik batas kepemilikan dan antarmuka buku tetangga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dengan pembangkit uap/HRSG (Buku 36) dan heat exchanger (Buku 42)</li>
    <li>Batas dengan teknologi komponen per sistem (Buku 54–58)</li>
    <li>Batas dengan kelistrikan daya (Bidang 04) dan desain pipa (CAD)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik batas (battery limit, BL) adalah katup isolasi, flensa, atau meter pertama yang memisahkan kepemilikan operasi dan tanggung jawab data kinerja antara pemasok utilitas dan unit proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel antarmuka: tulis nama utilitas, lokasi BL fisik (misal katup isolasi utama blok A), pemilik pemeliharaan, meter pencatat beban, dan rujukan buku terkait untuk pendalaman desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada jalur steam ke reaktor R-101, BL ditetapkan pada flensa hulu katup kontrol masuk reaktor. Header dan steam trap drip-leg di hulu BL menjadi tanggung jawab tim Utilitas; koil reaktor menjadi tanggung jawab tim Proses. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan batas studi Buku 47 untuk seluruh 17 bab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi Bab 2 (jaringan header uap) dan Bab 12 (batas kendali neraca). Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.1, 6.2.1); ISO 50001 (ISO, 2018, EnPI, EnB, SEU).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan trap kondensat pada batas area tidak bertuan sehingga tidak pernah diinspeksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Jaringan Distribusi Uap (Steam Header) dan Pengaturan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur header tekanan tinggi/menengah/rendah, pengendalian kualitas uap kering, pengurangan tekanan (PRV/desuperheating), dan rugi panas isolasi sebagai aset distribusi.</p>

  <details>
  <summary><h3>A. Arsitektur Header Uap Multi-Tekanan (HP, MP, LP)</h3></summary>
  <p><strong>Catatan:</strong> Struktur tulang punggung distribusi uap pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan fungsi header HP, MP, dan LP beserta jalur ekspansi serta katup isolasi utamanya pada konteks arsitektur header uap multi-tekanan (hp, mp, lp).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipologi header radial vs ring-main</li>
    <li>Level tekanan standar industri proses (HP, MP, LP)</li>
    <li>Pengendalian kondensasi awal (warm-up bypass)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Header uap adalah pipa induk bertekanan yang mendistribusikan uap dari sumber ke cabang proses. Rugi tekanan friksi sepanjang pipa lurus mengikuti $\Delta P = f \frac{L}{D} \frac{\rho v^2}{2}$ ($\text{Pa}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi jaringan: (1) petakan P&amp;ID level tekanan HP/MP/LP, (2) verifikasi kecepatan aliran terhadap batas erosi/bising, (3) catat keberadaan drip-leg di setiap perubahan elevasi, dan (4) cek katup bypass pemanasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header MP $10\text{ bar(g)}$ berdiameter dalam $D = 0{,}15\text{ m}$ membawa uap jenuh $\rho = 5{,}6\text{ kg/m}^3$ pada kecepatan $v = 28\text{ m/s}$ sepanjang $L = 120\text{ m}$ dengan $f = 0{,}018$. Rugi friksi $\Delta P = 0{,}018 \times (120/0{,}15) \times (5{,}6 \times 28^2 / 2) = 31.611\text{ Pa} \approx 0{,}316\text{ bar}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung perancangan tebal dinding pipa atau analisis tegangan termal ASME B31.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan batas sistem pada 1E menuju katup PRV pada subbab B. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan uap jenuh melampaui $40\text{ m/s}$ tanpa mengecek erosi dan jatuh tekanan header.</p>
  </details>

  <details>
  <summary><h3>B. Stasiun Penurun Tekanan (PRV) dan Desuperheater</h3></summary>
  <p><strong>Catatan:</strong> Manajemen transfer energi antar-header.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung neraca massa dan entalpi pada stasiun PRV yang dilengkapi injeksi air desuperheater pada konteks stasiun penurun tekanan (prv) dan desuperheater.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep ekspansi isoentalpik pada katup PRV</li>
    <li>Kebutuhan desuperheating saat uap menjadi terlalu panas lanjut</li>
    <li>Pemantauan kestabilan tekanan hilir dan risiko hunting</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PRV tanpa kehilangan panas, $h_1 = h_2$. Bila uap hilir membutuhkan suhu jenuh/terkontrol melalui injeksi air semprot $\dot{m}_w$ berentalpi $h_w$, neraca menjadi $\dot{m}_1 h_1 + \dot{m}_w h_w = (\dot{m}_1 + \dot{m}_w) h_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan kondisi uap masuk $(P_1, h_1)$, (2) tetapkan target tekanan dan entalpi keluar $(P_2, h_2)$, (3) hitung laju injeksi $\dot{m}_w = \dot{m}_1 \frac{h_1 - h_2}{h_2 - h_w}$, dan (4) verifikasi laju keluaran total $\dot{m}_2 = \dot{m}_1 + \dot{m}_w$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Aliran $\dot{m}_1 = 10\text{ t/h}$ uap $h_1 = 2.780\text{ kJ/kg}$ diturunkan tekanannya dan didinginkan ke $h_2 = 2.720\text{ kJ/kg}$ dengan air semprot $h_w = 420\text{ kJ/kg}$. Laju air: $\dot{m}_w = 10 \times (2.780 - 2.720) / (2.720 - 420) = 0{,}261\text{ t/h}$, sehingga $\dot{m}_2 = 10{,}261\text{ t/h}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang geometri nosel semprot internal atau aktuator pneumatik detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan separator dan pengendalian kualitas uap pada subbab C. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penambahan massa air semprot ke dalam neraca uap hilir header LP.</p>
  </details>

  <details>
  <summary><h3>C. Kualitas Uap (Dryness Fraction) dan Separator Kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian fraksi air bawaan dalam header.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung entalpi campuran uap basah dan mengevaluasi manfaat pemasangan separator kelembapan pada konteks kualitas uap (dryness fraction) dan separator kelembapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fraksi kekeringan $x$</li>
    <li>Dampak tetesan air pada erosi katup dan water hammer</li>
    <li>Pemisahan air di titik sebelum pengguna kritis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Entalpi uap basah: $h = h_f + x h_{fg}$ ($\text{kJ/kg}$), dengan $0 \le x \le 1$. Kandungan air cair adalah $(1 - x) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ambil data $h_f$ dan $h_{fg}$ pada tekanan header dari tabel uap, (2) ukur atau estimasi fraksi $x$ dengan kalorimeter/neraca panas, (3) hitung rugi panas laten akibat kebasahan, dan (4) tentukan posisi separator beserta steam trap pembuangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $7\text{ bar(g)}$ ($h_f = 721\text{ kJ/kg}$, $h_{fg} = 2.048\text{ kJ/kg}$), uap dengan $x = 0{,}94$ memiliki $h = 721 + 0{,}94 \times 2.048 = 2.646{,}1\text{ kJ/kg}$. Bila $x$ naik ke $0{,}99$ memakai separator, entalpi naik $102{,}4\text{ kJ/kg}$ ($+5{,}0\%$ panas laten efektif). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanis baffle internal separator.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keandalan steam trap yang dibahas di Bab 3. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua uap di header pabrik selalu kering ($x = 1{,}0$) meski jalur panjang kurang isolasi.</p>
  </details>

  <details>
  <summary><h3>D. Inspeksi Isolasi Termal dan Rugi Panas Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian kehilangan panas sepanjang jalur pipa dan katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penghematan energi tahunan akibat pemasangan atau perbaikan jaket isolasi pada pipa dan flensa uap pada konteks inspeksi isolasi termal dan rugi panas permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi permukaan telanjang (bare pipe, katup, flensa)</li>
    <li>Perbandingan suhu permukaan terukur via kamera termal</li>
    <li>Nilai ekonomi jaket isolasi lepas-pasang (removable blanket)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju rugi panas linear atau total didekati dengan $Q = U A (T_s - T_a)$ ($\text{W}$) atau rugi per meter $q' = \Delta q' \cdot L$. Energi tahunan: $E = Q \cdot t_{\text{op}} / 1000$ ($\text{kWh/tahun}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) survei termografi permukaan header, (2) hitung luas permukaan telanjang $A = \pi D_{\text{luar}} L$, (3) hitung beda rugi panas antara kondisi telanjang dan terisolasi, (4) konversi ke $\text{GJ/tahun}$ atau konsumsi bahan bakar ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Segmen pipa telanjang melepaskan $q'_{\text{bare}} = 650\text{ W/m}$ sepanjang $L = 40\text{ m}$ selama $t_{\text{op}} = 8.000\text{ h/tahun}$. Setelah diisolasi ($q'_{\text{iso}} = 65\text{ W/m}$), penghematan daya $= (650 - 65) \times 40 = 23.400\text{ W} = 23{,}4\text{ kW}$, atau $187.200\text{ kWh/tahun}$ ($673{,}9\text{ GJ/tahun}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan kimiawi material isolasi kriogenik.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan efisiensi boiler tidak langsung dan neraca energi Bab 12. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengisolasi pipa lurus sementara katup dan flensa dibiarkan telanjang.</p>
  </details>

  <details>
  <summary><h3>E. Pencegahan Water Hammer dan Prosedur Start-Up Header</h3></summary>
  <p><strong>Catatan:</strong> Keselamatan operasi jalur uap selama pemanasan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun urutan pemanasan awal (warm-up) header uap untuk mencegah guncangan hidrolik akibat kondensat terperangkap pada konteks pencegahan water hammer dan prosedur start-up header.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme pembentukan kantong kondensat (slug)</li>
    <li>Kecepatan perambatan gelombang kejut uap</li>
    <li>Pembukaan drain bypass dan verifikasi aliran trap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Water hammer termal atau hidrolik terjadi saat uap berkecepatan tinggi mendorong kolom air yang terakumulasi di titik rendah pipa. Prosedur mengutamakan drain terbuka sebelum tekanan naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan start-up: (1) buka penuh seluruh drain bypass dan keran buang kondensat, (2) buka sedikit katup warm-up bypass pada tekanan rendah, (3) tahan hingga suhu pipa naik merata dan hanya uap kering keluar dari drain, (4) tutup bypass drain dan aktifkan steam trap, (5) buka penuh katup isolasi utama secara perlahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada header panjang $150\text{ m}$ bersuhu awal $25\ ^\circ\text{C}$ menuju uap $180\ ^\circ\text{C}$ ($\Delta T = 155\ ^\circ\text{C}$), laju ekspansi baja karbon ($\alpha = 1{,}2 \times 10^{-5}/\ ^\circ\text{C}$) menghasilkan pemanjangan $\Delta L = 1{,}2 \times 10^{-5} \times 150 \times 155 = 0{,}279\text{ m} = 279\text{ mm}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur operasional; tidak menggantikan standar uji hidrostatik pipa baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke pengamanan drainase aktif oleh steam trap di Bab 3. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka katup induk bertekanan langsung dari posisi dingin tanpa membuka jalur drain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Manajemen Steam Trap sebagai Aset Pembuang Kondensat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, inspeksi diagnostik (ultrasonik/termal), pemetaan kerugian uap hidup (live steam loss), dan manajemen siklus hidup populasi steam trap.</p>

  <details>
  <summary><h3>A. Klasifikasi dan Kecocokan Aplikasi Steam Trap</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan prinsip kerja trap terhadap tugas header dan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih tipe steam trap yang tepat untuk drip-leg header, pemanas modulasi, dan jalur heat tracing pada konteks klasifikasi dan kecocokan aplikasi steam trap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trap mekanis (ball float, inverted bucket)</li>
    <li>Trap termostatik (balanced pressure, bimetallic)</li>
    <li>Trap termodinamika (disc)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Steam trap bekerja sebagai katup otomatis yang membuang kondensat dan udara/gas tak terkondensasi sambil menahan uap hidup (live steam). Batas tekanan balik trap termodinamika umumnya $\le 80\%$ tekanan masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan: (1) tentukan tekanan masuk dan tekanan balik maksimum, (2) kenali sifat beban (kontinu vs intermiten), (3) evaluasi kebutuhan pendinginan bawah jenuh (subcooling), dan (4) cek ketahanan terhadap water hammer dan pembekuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada header utama $10\text{ bar(g)}$ menuju pipa balik $2\text{ bar(g)}$, rasio tekanan balik $= 2 / 10 = 0{,}20$ ($20\% < 80\%$). Trap termodinamika atau inverted bucket sesuai; untuk penukar panas modulasi, gunakan ball float trap dengan air vent terintegrasi. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail manufaktur dan pemesinan dudukan katup internal trap.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil pengendalian kelembapan Bab 2C ke tata letak instalasi subbab B. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang trap termostatik pada drip-leg header utama sehingga kondensat menumpuk sebelum keluar.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi Pemasangan, Strainer, dan Pipa Drain</h3></summary>
  <p><strong>Catatan:</strong> Praktik instalasi untuk keandalan operasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengevaluasi susunan pipa drain, strainer Y, katup isolasi, dan titik uji pada stasiun steam trap pada konteks konfigurasi pemasangan, strainer, dan pipa drain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi gravitasi trap di bawah saluran keluar peralatan</li>
    <li>Fungsi saringan kotoran (Y-strainer) di hulu trap</li>
    <li>Katup cek (check valve) di hilir pada header balik bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran kondensat dari peralatan menuju trap mengandalkan gaya gravitasi; tidak boleh terjadi flashing di hulu trap bila ukuran pipa memadai (kecepatan alir rendah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa instalasi: (1) pastikan drip pocket berdiameter cukup pada header, (2) cek keberadaan katup isolasi hulu dan hilir untuk perawatan aman, (3) pastikan orientasi horizontal/vertikal trap sesuai pabrikan, dan (4) pasang katup uji (test tee) di hilir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header DN150 memiliki drip pocket DN100 sepanjang $350\text{ mm}$ dengan pipa drain DN20 menuju Y-strainer dan trap. Posisi trap berada $0{,}4\text{ m}$ di bawah dasar header, memberi head gravitasi bersih sekitar $3{,}73\text{ kPa}$ ($\rho g h = 950 \times 9{,}81 \times 0{,}4 \approx 3.728\text{ Pa}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata letak isometrik lengkap pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur survei diagnostik trap di subbab C. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang trap lebih tinggi dari titik drain header tanpa mekanisme pengangkat tekanan.</p>
  </details>

  <details>
  <summary><h3>C. Metode Diagnostik Steam Trap: Ultrasonik, Termal, dan Visual</h3></summary>
  <p><strong>Catatan:</strong> Deteksi kegagalan gagal-buka (blow-through) dan gagal-tutup (blocked).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menafsirkan kombinasi bacaan suhu dan akustik ultrasonik untuk menetapkan status operasi steam trap pada konteks metode diagnostik steam trap: ultrasonik, termal, dan visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji visual pada saluran buang atmosferik</li>
    <li>Uji suhu inframerah hulu vs hilir trap</li>
    <li>Uji ultrasonik kontak untuk trap di jalur balik tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi normal trap menunjukkan perbedaan suhu hulu-hilir khas (hilang panas akibat ekspansi/flash) dan bunyi siklus buka-tutup atau aliran tenang. Gagal-buka ditandai bunyi desis ultrasonik kontinu beramplitudo tinggi; gagal-tutup ditandai suhu hulu turun tajam mendekati suhu lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur survei: (1) catat tag ID dan tekanan operasi, (2) ukur suhu pipa $15\text{ cm}$ di hulu dan $15\text{ cm}$ di hilir trap, (3) dengarkan pola suara menggunakan probe ultrasonik, (4) klasifikasikan status: Baik, Blow-through, Blocked, atau Bocor Ringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Trap FT-04 di header $8\text{ bar(g)}$ (suhu jenuh $175\ ^\circ\text{C}$) terbaca suhu hulu $172\ ^\circ\text{C}$, hilir $168\ ^\circ\text{C}$, dengan suara ultrasonik desis kontinu tinggi pada sistem balik tertutup bertekanan $0{,}5\text{ bar(g)}$. Diagnosis: gagal-buka (blow-through). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnosis non-destruktif saat beroperasi; tidak menggantikan uji bangku pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan status kegagalan trap dengan kuantifikasi rugi uap di subbab D. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai termometer inframerah pada jalur balik bersama tanpa alat ultrasonik.</p>
  </details>

  <details>
  <summary><h3>D. Kuantifikasi Rugi Uap Hidup (Live Steam Loss) dari Trap Gagal</h3></summary>
  <p><strong>Catatan:</strong> Konversi jumlah trap bocor menjadi kerugian energi dan finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung laju kehilangan uap dan biaya energi tahunan akibat satu atau lebih steam trap yang gagal-buka pada konteks kuantifikasi rugi uap hidup (live steam loss) dari trap gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi laju alir bocor menggunakan persamaan orifis Napier</li>
    <li>Pengaruh faktor beban dan jam operasi pabrik</li>
    <li>Prioritas perbaikan berdasarkan nilai rugi terbesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan empiris laju kebocoran uap kering melalui lubang berdiameter $d$ ($\text{mm}$) dari tekanan absolut $P_1$ ($\text{bar(a)}$) dapat didekati secara ringkas menggunakan koefisien orifis; di sini dipakai data laju bocor teruji $\dot{m}_{\text{loss}}$ ($\text{kg/h}$) dikalikan entalpi spesifik $h_{\text{loss}}$ dan jam operasi $t_{\text{op}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung jumlah trap blow-through per kelas tekanan, (2) tentukan $\dot{m}_{\text{loss}}$ per trap dari kurva orifis/survei, (3) kalikan total laju bocor dengan $t_{\text{op}}$, (4) hitung biaya $= M_{\text{loss}} \times c_{\text{steam}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tiga trap gagal-buka pada header $8\text{ bar(g)}$ masing-masing kehilangan rata-rata $\dot{m}_{\text{loss}} = 14\text{ kg/h}$. Selama $t_{\text{op}} = 8.000\text{ h/tahun}$, total kehilangan $= 3 \times 14 \times 8.000 = 336.000\text{ kg} = 336\text{ t uap/tahun}$. Dengan biaya uap $\text{Rp320.000/t}$, kerugian mencapai $\text{Rp107.520.000/tahun}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi laju bocor konstan selama jam operasi efektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada perhitungan ROI pemeliharaan Bab 15. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan trap gagal-buka berukuran kecil karena dianggap hanya rugi uap tipis.</p>
  </details>

  <details>
  <summary><h3>E. Program Manajemen Populasi Trap dan KPI Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan ratusan trap secara sistematis berbasis CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun indeks tingkat kegagalan populasi steam trap dan jadwal inspeksi tahunan berbasis risiko pada konteks program manajemen populasi trap dan kpi kinerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan tag unik (barcode/RFID) di lapangan</li>
    <li>Perhitungan tingkat kegagalan tahunan (failure rate)</li>
    <li>Target tingkat kegagalan praktik terbaik ($< 5\%$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kegagalan populasi trap $F_r = \frac{N_{\text{gagal}}}{N_{\text{total}}} \times 100\%$. Survei tahunan umumnya menargetkan $F_r < 5\%$ pada fasilitas yang terkelola baik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bangun basis data populasi trap lengkap dengan tag dan lokasi, (2) jadwalkan survei berkala (trap HP tiap 6 bulan, MP/LP tiap 12 bulan), (3) perbaiki trap kritis terlebih dulu, (4) rekam ulang status pasca-perbaikan dalam CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari $N_{\text{total}} = 240$ trap, inspeksi menemukan $24$ gagal-buka dan $6$ gagal-tutup ($N_{\text{gagal}} = 30$). Maka $F_r = (30/240) \times 100\% = 12{,}5\%$. Target tahun depan adalah menekan $N_{\text{gagal}} \le 12$ unit ($5{,}0\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman internal perangkat lunak CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data populasi trap ke strategi pengembalian kondensat di Bab 4. Rujukan utama: DOE Steam Sourcebook (DOE, 2012, DOE/GO-102012-3423); Spirax Sarco (Module 14.1–14.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan reaktif tanpa mencatat ulang riwayat kegagalan per merek/tipe trap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sistem Pengembalian Kondensat dan Pemulihan Flash Steam</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas nilai energi dan air dari kondensat, fraksi flash steam saat tekanan turun, pemilihan tangki pemisah flash, serta pemompaan balik ke boiler feedtank.</p>

  <details>
  <summary><h3>A. Nilai Ekonomi dan Energi Pengembalian Kondensat</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi manfaat panas sensibel dan penghematan air demin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penghematan bahan bakar dan air akibat meningkatkan rasio pengembalian kondensat ke tangki umpan ketel pada konteks nilai ekonomi dan energi pengembalian kondensat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya kondensat hilang: energi, air baku, kimia pengolahan, dan limbah</li>
    <li>Batas suhu pembuangan air limbah ke saluran umum</li>
    <li>Peningkatan kapasitas efektif pembangkit uap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban panas pengganti air rias dingin: $Q = \dot{m} c_p (T_c - T_m)$ ($\text{kW}$ atau $\text{kJ/s}$), dengan $c_p \approx 4{,}19\text{ kJ/(kg}\cdot\text{K)}$ untuk air cair.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ukur laju kondensat saat ini dan suhu baliknya $T_c$, (2) ukur suhu air rias dingin $T_m$, (3) hitung energi yang dihemat per kilogram kondensat, (4) kalikan dengan laju tambahan dan jam operasi, lalu bagi dengan efisiensi ketel untuk nilai bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Setiap $1\text{ kg}$ kondensat $90\ ^\circ\text{C}$ yang kembali menggantikan air rias $20\ ^\circ\text{C}$ menghemat $q = 4{,}19 \times (90 - 20) = 293{,}3\text{ kJ/kg}$. Pada aliran tambahan $4\text{ t/h}$ ($1{,}111\text{ kg/s}$), penghematan panas netto $= 1{,}111 \times 293{,}3 = 325{,}9\text{ kW}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada neraca kondensat di sisi utilitas; efisiensi internal ruang bakar ketel dibahas di Buku 36.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti keluaran kondensat bersih dari populasi trap Bab 3. Rujukan utama: Spirax Sarco (Module 14.1–14.2); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung penghematan air baku tanpa memasukkan biaya panas dan bahan kimia demin.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan Fraksi Flash Steam pada Penurunan Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi pembentukan uap dua fasa pada pipa balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung persentase flash steam yang terbentuk ketika kondensat jenuh bertekanan tinggi diturunkan tekanannya pada konteks perhitungan fraksi flash steam pada penurunan tekanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme isoentalpik saat kondensat melewati steam trap</li>
    <li>Peningkatan volume spesifik drastis pada jalur balik</li>
    <li>Implikasi ukuran pipa balik kondensat dua fasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi massa flash steam: $f_{\text{flash}} = \frac{h_{f1} - h_{f2}}{h_{fg2}}$, dengan $h_{f1}$ entalpi cair jenuh hulu, $h_{f2}$ entalpi cair jenuh hilir, dan $h_{fg2}$ panas laten penguapan pada tekanan hilir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) baca $h_{f1}$ pada tekanan hulu $P_1$, (2) baca $h_{f2}$ dan $h_{fg2}$ pada tekanan hilir $P_2$, (3) hitung $f_{\text{flash}}$ sebagai persen, dan (4) kalikan dengan total aliran kondensat untuk mengetahui massa flash steam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kondensat pada $P_1 = 4\text{ bar(g)}$ ($h_{f1} = 640\text{ kJ/kg}$) dibuang ke tangki atmosferik $P_2 = 0\text{ bar(g)}$ ($h_{f2} = 419\text{ kJ/kg}$, $h_{fg2} = 2.257\text{ kJ/kg}$). Maka $f_{\text{flash}} = (640 - 419) / 2.257 = 0{,}0979$ ($9{,}79\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan proses adiabatik sempurna di sepanjang trap tanpa pendinginan bawah jenuh sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan bejana pemulihan flash steam pada subbab C. Rujukan utama: Spirax Sarco (Module 14.1–14.2); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan ukuran pipa balik kondensat seolah-olah hanya berisi cairan penuh tanpa memperhitungkan volume flash steam.</p>
  </details>

  <details>
  <summary><h3>C. Pemanfaatan Flash Vessel dan Keselarasan Beban LP</h3></summary>
  <p><strong>Catatan:</strong> Pengumpulan uap flash untuk pengguna bertekanan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengevaluasi kelayakan pemanfaatan flash vessel berdasarkan keselarasan waktu suplai dan permintaan uap LP pada konteks pemanfaatan flash vessel dan keselarasan beban lp.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi pemisah vertikal dan drain trap bawah</li>
    <li>Syarat keserentakan beban (coincident demand)</li>
    <li>Koneksi aman ke deaerator atau pemanas proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya panas yang dapat dipulihkan oleh flash vessel: $Q_{\text{flash}} = \dot{m}_c \cdot f_{\text{flash}} \cdot h_{fg2}$ ($\text{kW}$ atau $\text{kJ/h}$). Sistem efektif bila seluruh uap flash terserap tanpa membuang lewat katup pelepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung profil laju kondensat HP/MP per jam, (2) hitung laju flash steam pada tekanan header LP target, (3) bandingkan dengan permintaan minimum header LP pada jam yang sama, dan (4) hitung penghematan uap langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari $5.000\text{ kg/h}$ kondensat $8\text{ bar(g)}$ ($h_{f1} = 743\text{ kJ/kg}$) ke header LP $1\text{ bar(g)}$ ($h_{f2} = 505\text{ kJ/kg}$, $h_{fg2} = 2.202\text{ kJ/kg}$), $f_{\text{flash}} = (743 - 505)/2.202 = 0{,}1081$ ($10{,}81\%$). Uap flash $= 540{,}4\text{ kg/h}$ ($330{,}5\text{ kW}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ketebalan pelat bejana tekan ASME Section VIII.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan hitungan fraksi flash dari subbab B ke neraca uap Bab 12. Rujukan utama: Spirax Sarco (Module 14.1–14.2); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang flash vessel padahal tidak ada beban uap rendah yang aktif bersamaan.</p>
  </details>

  <details>
  <summary><h3>D. Pompa Kondensat Mekanis dan Listrik (NPSH dan Kavitasi)</h3></summary>
  <p><strong>Catatan:</strong> Pengembalian kondensat dari tangki penampung berventilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengevaluasi kebutuhan NPSH atau opsi pompa mekanis bertenaga uap untuk memompa kondensat panas pada konteks pompa kondensat mekanis dan listrik (npsh dan kavitasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko kavitasi pada kondensat mendekati titik didih</li>
    <li>Keunggulan pompa mekanis bertenaga uap (pump-trap)</li>
    <li>Penentuan tinggi elevasi tangki penerima (receiver)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin NPSH: $\text{NPSH}_a = h_s + h_p - h_f - h_{vp}$ ($\text{m}$), dengan $h_s$ head statik isap dan $h_f$ rugi gesekan pipa isap. Pada tangki terbuka jenuh, $h_p = h_{vp}$ sehingga $\text{NPSH}_a = h_s - h_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa tekanan tangki dan suhu kondensat, (2) hitung tinggi statis permukaan cairan terhadap garis tengah pompa, (3) kurangi rugi gesek pipa isap, (4) bandingkan $\text{NPSH}_a$ terhadap $\text{NPSH}_r$ pompa ditambah margin $\ge 0{,}6\text{ m}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tangki penerima terbuka berisi air $95\ ^\circ\text{C}$ memiliki elevasi $h_s = 2{,}5\text{ m}$ dan rugi gesek $h_f = 0{,}4\text{ m}$. Karena air mendekati jenuh ($h_p - h_{vp} \approx 0$), $\text{NPSH}_a = 2{,}5 - 0{,}4 = 2{,}1\text{ m}$. Pompa listrik dengan $\text{NPSH}_r = 1{,}8\text{ m}$ berisiko kavitasi; pompa mekanis lebih aman. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kurva impeler internal pompa sentrifugal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pengawasan kualitas kondensat pada subbab E. Rujukan utama: Spirax Sarco (Module 14.1–14.2); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pompa listrik di atas permukaan tangki kondensat panas.</p>
  </details>

  <details>
  <summary><h3>E. Pemantauan Kontaminasi Kondensat dan Sistem Pembuang Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan ketel dari kebocoran minyak atau kimia proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merancang logika pengalihan (dump valve) kondensat berbasis sensor konduktivitas atau kekeruhan pada konteks pemantauan kontaminasi kondensat dan sistem pembuang otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko kebocoran kumparan pemanas (coil leak) ke sistem uap</li>
    <li>Pengukuran konduktivitas listrik dan deteksi minyak/gula</li>
    <li>Rute pengalihan darurat ke tangki pengolahan limbah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang konduktivitas kondensat kembali ditetapkan berdasarkan syarat air umpan ketel, umumnya $< 10$–$25\ \mu\text{S/cm}$ (bergantung tekanan operasi ketel). Katup tiga arah mengalihkan aliran otomatis saat ambang terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan jalur kondensat berisiko kontaminasi tinggi, (2) pasang sensor konduktivitas/turbiditas dengan alarm, (3) konfigurasi katup pengalih fail-safe menuju drain pendinginan, dan (4) uji respons aktuator setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kondensat normal bernilai $4\ \mu\text{S/cm}$. Saat kebocoran koil terjadi, bacaan melonjak ke $120\ \mu\text{S/cm}$ ($> 20\ \mu\text{S/cm}$ ambang batas). Sistem mengalihkan aliran $3\text{ t/h}$ dalam $5\text{ detik}$ untuk menjaga kualitas air umpan ketel. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Kimia pengolahan air umpan ketel detail masuk ranah Buku 57 dan kimia air.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan jaringan uap sebelum beralih ke udara tekan pada Bab 5. Rujukan utama: Spirax Sarco (Module 14.1–14.2); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan seluruh kondensat dari proses kimia korosif tanpa sensor deteksi kebocoran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Jaringan Udara Tekan sebagai Sistem Aset (Supply, Transmission, Demand)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadopsi kerangka ISO 11011:2014 dan DOE Compressed Air Challenge untuk mengelola udara tekan dari sisi suplai, penyimpanan/distribusi, hingga kualitas dan profil beban.</p>

  <details>
  <summary><h3>A. Pendekatan Tiga Subsistem ISO 11011:2014</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan audit suplai, transmisi, dan permintaan udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membagi fasilitas udara tekan ke dalam tiga subsistem ISO 11011 beserta batas pengukuran utamanya pada konteks pendekatan tiga subsistem iso 11011:2014.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subsistem suplai (kompresor, dryer, filter, kontrol)</li>
    <li>Subsistem transmisi (header, pipa cabang, receiver)</li>
    <li>Subsistem permintaan (mesin produksi, nozel tiup, kebocoran)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai ISO 11011:2014, daya spesifik sisi suplai adalah $P_{\text{sp}} = \frac{P_{\text{total}}}{\dot{V}_{\text{FAD}}}$ dengan satuan $\text{kW}/(\text{m}^3/\text{min})$ pada tekanan acuan yang dinyatakan jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) gambar batas pengukuran listrik sejati ($\text{kW}$), (2) tentukan titik ukur laju alir udara ($\text{Nm}^3/\text{min}$ atau $\text{FAD}$), (3) hitung profil tekanan dari kompresor hingga pengguna terjauh, dan (4) kelompokkan temuan per subsistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Stasiun kompresor mengonsumsi daya sejati $P = 185\text{ kW}$ dan menghasilkan udara terukur $\dot{V} = 30\text{ m}^3/\text{min}$ FAD pada $7{,}0\text{ bar(g)}$. Daya spesifik suplai $P_{\text{sp}} = 185 / 30 = 6{,}17\text{ kW}/(\text{m}^3/\text{min})$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan aerodinamika impeler kompresor (Buku 55).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep ISO 50001:2018 (Bab 1C) dengan audit kebocoran pada subbab E. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur arus listrik (Ampere) tanpa mengukur daya aktif (kW) dan faktor daya.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Tekanan Header dan Efek Tekanan Berlebih (Artificial Demand)</h3></summary>
  <p><strong>Catatan:</strong> Dampak langsung kenaikan $1\text{ bar}$ terhadap daya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penghematan daya kompresor ketika tekanan header diturunkan tanpa mengganggu titik kerja pengguna pada konteks penurunan tekanan header dan efek tekanan berlebih (artificial demand).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis $\sim 7\%$ daya per tambahan $1\text{ bar}$ tekanan</li>
    <li>Fenomena artificial demand pada konsumen tak teregulasi</li>
    <li>Penggunaan pressure/flow controller pada header</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan linier kasar perubahan daya akibat perubahan tekanan $\Delta P$ ($\text{bar}$): $\Delta P_{\text{daya}} \approx 7\% \times \Delta P$ (berlaku pada rentang kerja tipikal $6$–$9\text{ bar(g)}$, di luar efek kenaikan kebocoran).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) catat tekanan minimum absolut yang diperlukan mesin produksi kritis, (2) ukur jatuh tekanan pada filter/dryer/pipa, (3) turunkan setpoint header bertahap $0{,}2\text{ bar}$, dan (4) verifikasi kestabilan tekanan dan daya kW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header diturunkan dari $8{,}0\text{ bar(g)}$ ke $7{,}0\text{ bar(g)}$ ($\Delta P = -1{,}0\text{ bar}$) pada beban rata-rata $200\text{ kW}$ selama $8.000\text{ h/tahun}$. Penghematan konservatif $7\%$ adalah $14\text{ kW}$, atau $112.000\text{ kWh/tahun}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengaturan setpoint header; tidak membahas mekanisme internal katup kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan strategi sizing tangki penerima pada subbab C. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan tekanan seluruh pabrik hanya untuk mengatasi satu titik filter yang tersumbat.</p>
  </details>

  <details>
  <summary><h3>C. Kapasitas Tangki Penerima (Air Receiver) Basah dan Kering</h3></summary>
  <p><strong>Catatan:</strong> Fungsi penyangga fluktuasi tekanan dan pemisah kondensat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung volume tangki receiver untuk meredam siklus load/unload dan kejadian lonjakan sesaat pada konteks kapasitas tangki penerima (air receiver) basah dan kering.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fungsi receiver basah (sebelum dryer) dan kering (sesudah dryer)</li>
    <li>Rumus waktu tahan tekanan saat lonjakan beban</li>
    <li>Pelepasan beban sesaat (peak shaving) pada sistem multi-unit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume tangki receiver: $V = \frac{t \cdot Q \cdot P_{\text{atm}}}{\Delta P}$ ($\text{m}^3$), dengan $t$ waktu ($\text{min}$), $Q$ defisit aliran ($\text{Nm}^3/\text{min}$), $P_{\text{atm}} \approx 1{,}013\text{ bar(a)}$, dan $\Delta P$ penurunan tekanan yang diizinkan ($\text{bar}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi selisih aliran puncak terhadap kapasitas kompresor, (2) tetapkan durasi lonjakan $t$ dan pita tekanan $\Delta P$, (3) hitung $V$ minimum, dan (4) pilih ukuran bejana tekan standar di atas nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Defisit udara sesaat $Q = 6\text{ Nm}^3/\text{min}$ selama $t = 0{,}5\text{ min}$ dengan batas penurunan tekanan $\Delta P = 0{,}5\text{ bar}$. Maka $V = (0{,}5 \times 6 \times 1{,}013) / 0{,}5 = 6{,}08\text{ m}^3$ (dipilih tangki standar $6{,}5$–$7{,}0\text{ m}^3$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan ketebalan pelat dan uji tekan bejana ASME/SNI.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pengendalian kualitas udara dan rugi tekan filter pada subbab D. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang receiver terlalu kecil sehingga kompresor mengalami siklus load/unload berlebihan.</p>
  </details>

  <details>
  <summary><h3>D. Kualitas Udara Tekan, Pengeringan, dan Rugi Tekan Filter</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian titik embun, partikulat, dan kandungan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan kelas kualitas udara tekan (titik embun, partikel, oli) dan menghitung rugi energi akibat filter kotor pada konteks kualitas udara tekan, pengeringan, dan rugi tekan filter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep kelas kemurnian udara instrumen vs udara proses</li>
    <li>Perbandingan beban energi refrigerated dryer vs desiccant dryer</li>
    <li>Jadwal penggantian elemen filter berbasis $\Delta P$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tekanan berlebih pada filter/dryer memaksa kompresor menaikkan tekanan bangkit sebesar $\Delta P_{\text{ekstra}}$. Dengan aturan $7\%/\text{bar}$, tiap tambahan $0{,}3\text{ bar}$ menambah sekitar $2{,}1\%$ konsumsi daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) klasifikasikan kebutuhan udara tiap zona (kering instrumen vs umum), (2) pasang pengukur tekanan diferensial ($\Delta P$) di tiap filter utama, (3) tetapkan ambang ganti elemen (misal $\Delta P = 0{,}5$–$0{,}7\text{ bar}$), dan (4) hindari pemakaian udara desiccant pada jalur yang cukup memakai refrigerated dryer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Filter koalesing yang tersumbat menaikkan jatuh tekanan dari $0{,}1\text{ bar}$ ke $0{,}7\text{ bar}$ ($\Delta P_{\text{ekstra}} = 0{,}6\text{ bar}$). Pada stasiun $150\text{ kW}$, ekstra daya $\approx 0{,}6 \times 0{,}07 \times 150 = 6{,}3\text{ kW}$ ($50.400\text{ kWh/tahun}$ selama $8.000\text{ jam}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke perancangan kimiawi adsorben silika gel/alumina aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pengelolaan sisi permintaan dan kebocoran pada subbab E. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan udara ultra-kering dari desiccant dryer untuk menyemprot pembersihan lantai pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Audit Kebocoran Udara Tekan dan Uji Pengurasan (Pump-Up/Leak Test)</h3></summary>
  <p><strong>Catatan:</strong> Metode kuantifikasi kebocoran pada saat tidak ada produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung laju kebocoran total sistem udara tekan melalui uji durasi load/unload di luar jam produksi pada konteks audit kebocoran udara tekan dan uji pengurasan (pump-up/leak test).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode uji waktu load/unload saat beban nol produksi</li>
    <li>Survei pelabelan kebocoran menggunakan detektor ultrasonik</li>
    <li>Target kebocoran sistem terkelola ($< 10\%$ total kapasitas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju kebocoran: $L_{\text{leak}} = Q_{\text{comp}} \times \frac{T_{\text{load}}}{T_{\text{load}} + T_{\text{unload}}}$ ($\text{Nm}^3/\text{min}$), dengan $T_{\text{load}}$ waktu berbeban dan $T_{\text{unload}}$ waktu tanpa beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hentikan seluruh mesin produksi namun jaga tekanan header normal, (2) jalankan satu kompresor berkapasitas cukup, (3) rekam minimal 3 siklus $T_{\text{load}}$ dan $T_{\text{unload}}$, (4) hitung $L_{\text{leak}}$, lalu (5) hitung biaya listrik tahunan kebocoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kompresor berkapasitas $Q = 20\text{ Nm}^3/\text{min}$ saat beban nol produksi mencatat $T_{\text{load}} = 2{,}4\text{ min}$ dan $T_{\text{unload}} = 7{,}6\text{ min}$. Maka $L_{\text{leak}} = 20 \times 2{,}4 / (2{,}4 + 7{,}6) = 4{,}8\text{ Nm}^3/\text{min}$ ($24\%$ kapasitas). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila kompresor dapat diisolasi pada satu cabang atau seluruh pabrik berhenti.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan data rugi kebocoran ke kontrol distribusi subbab F. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai besarnya kebocoran hanya dari bunyi desis telinga tanpa uji durasi beban.</p>
  </details>

  <details>
  <summary><h3>F. Identifikasi Penggunaan Tidak Tepat dan Pengendalian Pemulihan Panas</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan beban semu dan pemanfaatan panas buang kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan aplikasi udara tekan yang tidak tepat serta potensi pemulihan panas buang dari pendingin oli kompresor pada konteks identifikasi penggunaan tidak tepat dan pengendalian pemulihan panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh penyalahgunaan: pendinginan panel, pembersihan ruang, agitasi cairan</li>
    <li>Potensi penggantian ke blower listrik atau kipas vakum</li>
    <li>Pemanfaatan panas buang kompresor untuk pemanasan awal air umpan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sekitar $70$–$80\%$ daya listrik masuk kompresor udara berubah menjadi panas buang pada sistem pendingin oli/aftercooler yang dapat dipulihkan sebagian untuk pemanasan air atau udara proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) audit semua titik penggunaan terbuka (open blowing), (2) bandingkan biaya udara tekan terhadap alternatif blower/listrik, (3) ukur suhu oli/air pendingin kompresor, dan (4) hitung daya termal potensial $Q_{\text{rec}} = \eta_{\text{rec}} P_{\text{comp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kompresor berdaya $100\text{ kW}$ dengan faktor pemulihan panas realistis $\eta_{\text{rec}} = 0{,}70$ menghasilkan $Q_{\text{rec}} = 70\text{ kW}$ panas termal yang dapat memanaskan air umpan ketel dari $25\ ^\circ\text{C}$ ke $55\ ^\circ\text{C}$ ($\Delta T = 30\ ^\circ\text{C}$), laju $\dot{m} = 70 / (4{,}19 \times 30) = 0{,}557\text{ kg/s}$ ($2{,}0\text{ t/h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang heat exchanger internal pemulihan panas (Buku 42).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan udara tekan dan berpindah ke air pendingin di Bab 6. Rujukan utama: ISO 11011 (ISO, 2014); DOE &amp; Compressed Air Challenge Sourcebook (DOE &amp; CAC, 2016, 3rd ed.).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panas buang kompresor sambil terus membakar bahan bakar untuk air hangat sanitasi/proses.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sistem Air Pendingin (Cooling Water) sebagai Aset Sirkulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas neraca sirkulasi cooling water, rasio siklus konsentrasi (COC), pengendalian make-up dan blowdown, serta pemantauan fouling jaringan pipa distribusi.</p>

  <details>
  <summary><h3>A. Topologi Sirkuit Terbuka, Tertutup, dan Once-Through</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan skema pendinginan berdasarkan risiko kualitas air dan ketersediaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membedakan karakteristik aset sirkuit air pendingin sekali-lewat, resirkulasi terbuka, dan loop tertutup pada konteks topologi sirkuit terbuka, tertutup, dan once-through.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko penguapan, kerak, dan korosi pada sirkuit terbuka</li>
    <li>Keunggulan isolasi kontaminasi pada sirkuit tertutup</li>
    <li>Konsumsi energi pompa dan batas ketersediaan air baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem pendingin, beban panas yang dibuang oleh sirkulasi air memenuhi $Q = \dot{m} c_p (T_{\text{return}} - T_{\text{supply}})$ ($\text{kW}$), dengan $c_p \approx 4{,}186\text{ kJ/(kg}\cdot\text{K)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan jalur supply-return beserta elevasi kepala statik, (2) verifikasi $\Delta T$ desain terhadap aktual, (3) identifikasi pengguna paralel dengan tahanan hidrolik tinggi, dan (4) cek kebutuhan air rias tiap skema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Beban panas total pabrik $Q = 4.186\text{ kW}$ dengan $\Delta T = 38 - 30 = 8\ ^\circ\text{C}$. Laju alir massa sirkulasi $\dot{m} = 4.186 / (4{,}186 \times 8) = 125\text{ kg/s}$ ($450\text{ m}^3/\text{h}$ pada $\rho = 1.000\text{ kg/m}^3$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi termal internal menara pendingin (fill packing, drift eliminator) dibahas di Buku 56.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan siklus konsentrasi (COC) pada subbab B. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aliran air berlebihan dengan $\Delta T$ sangat kecil ($2$–$3\ ^\circ\text{C}$) yang memboroskan daya pompa.</p>
  </details>

  <details>
  <summary><h3>B. Siklus Konsentrasi (COC), Evaporasi, dan Blowdown</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian neraca massa air dan garam terlarut pada sistem terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung laju penguapan, blowdown, dan air rias (make-up) pada berbagai nilai siklus konsentrasi pada konteks siklus konsentrasi (coc), evaporasi, dan blowdown.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $E$, $B$, $D$ (drift), dan $M$ (make-up)</li>
    <li>Pengaruh kenaikan COC terhadap penghematan air baku</li>
    <li>Batas atas COC akibat kejenuhan kalsium/silika</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengabaikan drift kecil, $M = E + B$, dan siklus konsentrasi $\text{COC} = M / B = C_{\text{bd}} / C_{\text{m}}$, sehingga $B = \frac{E}{\text{COC} - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung laju evaporasi $E \approx 0{,}0018 \cdot \dot{V} \cdot \Delta T$ ($\text{m}^3/\text{h}$), (2) ukur rasio konduktivitas atau klorida air sirkulasi terhadap air rias, (3) hitung $B$ dan $M$, dan (4) evaluasi dampak menaikkan COC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sirkulasi $\dot{V} = 450\text{ m}^3/\text{h}$ dengan $\Delta T = 8\ ^\circ\text{C}$ memberi $E = 0{,}0018 \times 450 \times 8 = 6{,}48\text{ m}^3/\text{h}$. Pada $\text{COC} = 3$, $B = 6{,}48 / (3 - 1) = 3{,}24\text{ m}^3/\text{h}$ dan $M = 9{,}72\text{ m}^3/\text{h}$. Jika COC naik ke $5$, $B$ turun ke $1{,}62\text{ m}^3/\text{h}$ (hemat air $1{,}62\text{ m}^3/\text{h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup formulasi kimiawi inhibitor skala atau biosida secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan penentuan parameter hidraulik distribusi pada subbab C. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan katup blowdown terbuka manual konstan tanpa kendali konduktivitas otomatis.</p>
  </details>

  <details>
  <summary><h3>C. Keseimbangan Hidrolik Header dan Pencegahan Aliran Pendek (Short-Circuit)</h3></summary>
  <p><strong>Catatan:</strong> Pemerataan suplai air pendingin ke penukar panas jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendiagnosis ketidakseimbangan aliran dan kebutuhan katup penyeimbang pada jaringan paralel pada konteks keseimbangan hidrolik header dan pencegahan aliran pendek (short-circuit).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran pendek pada cabang dekat pompa</li>
    <li>Gejala kekurangan aliran di ujung header (approach naik)</li>
    <li>Pengukuran tekanan diferensial cabang dan pemakaian balance valve</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekanan cabang mengikuti kuadrat aliran: $\Delta P = K \dot{V}^2$. Menaikkan aliran cabang $20\%$ membutuhkan kenaikan head sekitar $44\%$ ($1{,}2^2 = 1{,}44$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) catat suhu masuk/keluar air pada seluruh penukar panas paralel, (2) tandai cabang dengan $\Delta T$ terlalu rendah (over-flow) dan terlalu tinggi (starved), (3) lakukan throttling bertahap pada cabang over-flow, dan (4) verifikasi ulang suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cabang penukar panas A memiliki $\Delta T = 3\ ^\circ\text{C}$ (aliran berlebih) sedangkan cabang terjauh D memiliki $\Delta T = 14\ ^\circ\text{C}$ (kekurangan aliran). Setelah penyeimbangan katup, seluruh cabang berada di rentang $\Delta T = 7$–$9\ ^\circ\text{C}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang kurva pompa sentrifugal multi-stage.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pemantauan fouling pipa dan penukar panas di subbab D. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah kapasitas pompa baru padahal masalah utamanya hanya ketidakseimbangan katup cabang.</p>
  </details>

  <details>
  <summary><h3>D. Indikator Fouling, Biologi, dan Penurunan Kinerja Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan kondisi aset pipa dan permukaan perpindahan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menafsirkan kenaikan $\Delta P$ dan penurunan $\Delta T$ sebagai indikator fouling kerak atau biofilm pada konteks indikator fouling, biologi, dan penurunan kinerja jaringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor pemicu: kecepatan air terlalu rendah ($< 0{,}8\text{ m/s}$), suhu tinggi, sedimen</li>
    <li>Korelasi penurunan kapasitas pendinginan dengan fouling</li>
    <li>Pencucian sisi air (backflush) dan pemantauan laju korosi kupon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan luas penampang efektif pipa akibat kerak meningkatkan kecepatan aliran dan rugi tekan $\Delta P$, sedangkan kerak di permukaan penukar panas menaikkan tahanan termal $R_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) rekam baseline $\Delta P$ dan suhu keluar saat bersih, (2) pantau tren mingguan saat beban stabil, (3) jadwalkan pembersihan saat $\Delta P$ naik $> 25\%$ atau suhu proses keluar melebihi batas, dan (4) verifikasi pasca-pencucian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jaringan dengan $\Delta P$ bersih $0{,}80\text{ bar}$ naik ke $1{,}08\text{ bar}$ ($+35\%$) pada laju alir yang sama. Ini memicu pembersihan saringan dan pemeriksaan kupon korosi sebelum efisiensi proses turun lebih jauh. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode desain termal heat exchanger dan faktor fouling TEMA dibahas rinci di Buku 42.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke strategi efisiensi pemompaan pada subbab E. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai pipa tersumbat total atau penukar panas bocor baru menjadwalkan pembersihan.</p>
  </details>

  <details>
  <summary><h3>E. Optimasi Daya Pompa Sirkulasi dan Hukum Afinitas</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi VSD pada sistem cooling water berbeban variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung potensi penghematan daya listrik pompa sirkulasi menggunakan hukum afinitas saat beban aliran turun pada konteks optimasi daya pompa sirkulasi dan hukum afinitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan variabel kecepatan (VSD) pada pompa resirkulasi</li>
    <li>Batas kecepatan minimum untuk mencegah pengendapan sedimen</li>
    <li>Analisis risiko kavitasi dan head statik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum afinitas pompa sentrifugal (untuk head statik nol/kecil): $\frac{\dot{V}_2}{\dot{V}_1} = \frac{N_2}{N_1}$ dan $\frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun profil beban aliran harian/musiman, (2) identifikasi jam beban parsial, (3) hitung daya pada laju alir terkurangi, dan (4) verifikasi kecepatan pipa tidak turun di bawah batas pengendapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pompa $75\text{ kW}$ beroperasi di $80\%$ kecepatan putaran ($N_2/N_1 = 0{,}80$) selama $4.000\text{ h/tahun}$. Daya teoritis $= 75 \times 0{,}80^3 = 38{,}4\text{ kW}$, menghemat $36{,}6\text{ kW}$ ($146.400\text{ kWh/tahun}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol penggerak motor listrik VSD secara mendalam dibahas pada Bidang 04 (Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan air pendingin sebelum masuk ke chilled water di Bab 7. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum pangkat tiga langsung pada sistem dengan head statik dominan tanpa koreksi kurva sistem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem Air Dingin (Chilled Water) dan Distribusi Termal Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan loop chilled water sebagai aset distribusi: delta-T syndrome, pemisahan primer-sekunder, integritas isolasi anti-kondensasi, dan target kinerja jaringan.</p>

  <details>
  <summary><h3>A. Konfigurasi Loop Primer-Sekunder vs Variable Primary Flow</h3></summary>
  <p><strong>Catatan:</strong> Tata letak aset distribusi chilled water pada beban fluktuatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membandingkan keuntungan operasional dan risiko keandalan antara sistem primer-sekunder dan aliran primer variabel pada konteks konfigurasi loop primer-sekunder vs variable primary flow.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pipa bypass (decoupler) pada primer-sekunder</li>
    <li>Persyaratan aliran minimum evaporator pada VPF</li>
    <li>Skenario transisi pompa saat beban rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas pendinginan air dingin: $Q = \dot{m} c_p (T_r - T_s)$ ($\text{kW}$ atau $\text{TR}$, di mana $1\text{ TR} \approx 3{,}517\text{ kW}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung rasio beban puncak terhadap minimum, (2) cek batas aliran minimum dari pabrikan chiller, (3) evaluasi biaya investasi pompa tambahan vs kontrol bypass, dan (4) tetapkan arsitektur distribusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Beban pendinginan proses $Q = 1.055\text{ kW}$ ($300\text{ TR}$). Pada rentang $\Delta T = 12 - 7 = 5\ ^\circ\text{C}$, laju alir $\dot{m} = 1.055 / (4{,}186 \times 5) = 50{,}4\text{ kg/s}$ ($181{,}5\text{ m}^3/\text{h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Termodinamika siklus kompresi uap di dalam chiller dibahas di Buku 56.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis sindrom delta-T rendah pada subbab B. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan katup dua arah di pengguna tanpa decoupler atau batas aliran minimum chiller.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis Low Delta-T Syndrome pada Jaringan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Penanganan pemborosan aliran akibat penurunan beda suhu balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung lonjakan daya pemompaan yang dipicu oleh turunnya $\Delta T$ air dingin dari nilai desain pada konteks diagnosis low delta-t syndrome pada jaringan pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum: katup tiga arah, coil kotor, kontrol lambat</li>
    <li>Dampak pada penyalaan chiller tambahan secara tidak perlu</li>
    <li>Langkah audit cabang untuk mengembalikan $\Delta T$ desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk beban $Q$ tetap, laju alir berbanding terbalik terhadap $\Delta T$: $\dot{V} \propto \frac{1}{\Delta T}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bandingkan $\Delta T$ aktual header dengan desain ($5$–$6\ ^\circ\text{C}$), (2) periksa suhu balik tiap blok bangunan/mesin, (3) cari cabang dengan $\Delta T < 3\ ^\circ\text{C}$, dan (4) perbaiki katup kontrol atau koil penukar panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada beban tetap $1.055\text{ kW}$, jika $\Delta T$ merosot dari $5\ ^\circ\text{C}$ ke $3\ ^\circ\text{C}$, aliran yang dibutuhkan melonjak dari $181{,}5\text{ m}^3/\text{h}$ menjadi $302{,}4\text{ m}^3/\text{h}$ ($+66{,}7\%$), menaikkan kebutuhan head dan energi pompa secara drastis. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada gejala tingkat jaringan distribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penentuan setpoint suhu suplai di subbab C. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan chiller kedua saat beban termal belum penuh hanya karena laju alir pompa jenuh.</p>
  </details>

  <details>
  <summary><h3>C. Optimasi Setpoint Suhu Suplai Air Dingin (Reset Schedule)</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan suhu suplai sesuai kebutuhan beban proses/lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memperkirakan penghematan energi pendinginan akibat menaikkan suhu suplai air dingin (chilled water reset) pada konteks optimasi setpoint suhu suplai air dingin (reset schedule).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan suhu suplai dengan kerja kompresor chiller</li>
    <li>Batas kelembapan/titik embun ruang proses</li>
    <li>Strategi reset otomatis berbasis beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai pendekatan industri, setiap kenaikan $1\ ^\circ\text{C}$ pada suhu suplai air dingin (sepanjang batas dehumidifikasi terpenuhi) menurunkan kebutuhan energi spesifik chiller sekitar $1{,}5$–$2{,}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi pengguna yang mensyaratkan suhu terendah mutlak, (2) tentukan apakah beban sedang parsial, (3) terapkan kenaikan bertahap $0{,}5\ ^\circ\text{C}$ sambil memantau suhu/kelembapan proses, dan (4) catat perubahan $\text{kW/TR}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sistem pendingin berdaya rata-rata $300\text{ kW}$ menaikkan setpoint suplai dari $6\ ^\circ\text{C}$ ke $8\ ^\circ\text{C}$ ($+2\ ^\circ\text{C}$). Dengan asumsi konservatif $2\%/\ ^\circ\text{C}$, penghematan daya adalah $4\%$ atau $12\text{ kW}$ ($96.000\text{ kWh/tahun}$ pada $8.000\text{ h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup modifikasi refrigeran internal chiller.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kinerja termal dengan kondisi isolasi anti-kondensasi pada subbab D. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setpoint $5\ ^\circ\text{C}$ sepanjang tahun pada proses yang sebenarnya hanya butuh $10\ ^\circ\text{C}$.</p>
  </details>

  <details>
  <summary><h3>D. Integritas Isolasi Dingin dan Pencegahan Kondensasi (Vapor Barrier)</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan korosi di bawah isolasi (CUI) pada pipa dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memeriksa kegagalan penghalang uap (vapor barrier) dan risiko kondensasi permukaan pipa air dingin pada konteks integritas isolasi dingin dan pencegahan kondensasi (vapor barrier).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran kelembapan dari udara hangat ke permukaan pipa dingin</li>
    <li>Kerusakan isolasi sel tertutup akibat robekan jaket</li>
    <li>Risiko korosi bawah isolasi dan penetesan air ke peralatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondensasi terjadi bila suhu permukaan luar isolasi $T_s \le T_{\text{dp}}$ (titik embun udara sekitar). Ketebalan isolasi harus menjaga $T_s > T_{\text{dp}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ukur suhu dan kelembapan relatif ambien untuk mencari $T_{\text{dp}}$, (2) pindai permukaan isolasi dengan kamera termal, (3) tandai titik dingin lokal (cold bridge) pada dudukan pipa dan flensa, dan (4) pulihkan vapor barrier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada ruang pabrik bersuhu $30\ ^\circ\text{C}$ dan $\text{RH} = 75\%$, titik embun sekitar $25{,}1\ ^\circ\text{C}$. Jika sambungan pipa dingin menunjukkan suhu permukaan jaket $21\ ^\circ\text{C}$, kondensasi pasti terjadi dan jaket harus diperbaiki. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada inspeksi kondisi aset isolasi; bukan produksi busa poliuretan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan kualitas fluida air dingin pada subbab E. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup sambungan pipa air dingin yang lembap memakai isolasi tanpa vapor barrier rapat.</p>
  </details>

  <details>
  <summary><h3>E. Pengolahan Air Loop Tertutup dan Deteksi Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas korosi dan kehilangan fluida pada loop chilled water.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memantau laju penambahan air rias loop tertutup sebagai indikator awal kebocoran tersembunyi pada konteks pengolahan air loop tertutup dan deteksi kebocoran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas pH, inhibitor korosi, dan kebersihan glikol (jika dipakai)</li>
    <li>Pemasangan meter air rias otomatis pada tangki ekspansi</li>
    <li>Uji tekanan diferensial dan pengamatan saringan pompa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada loop tertutup sehat, volume air rias tahunan idealnya $< 1$–$2\%$ volume total sistem. Kenaikan di atas ambang ini menandakan kebocoran katup atau pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pasang meter totalizer pada jalur make-up loop, (2) baca volume harian, (3) bandingkan dengan volume desain jaringan, dan (4) lakukan investigasi kebocoran bila terjadi lonjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Loop chilled water bervolume $120\text{ m}^3$ seharusnya membutuhkan rias $< 2{,}4\text{ m}^3/\text{tahun}$ ($0{,}2\text{ m}^3/\text{bulan}$). Bacaan meter aktual $1{,}8\text{ m}^3/\text{bulan}$ ($9\times$ batas) memicu pencarian kebocoran seal pompa. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup formulasi kimiawi antibeku glikol secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup utilitas pendingin dan beralih ke air demineralisasi pada Bab 8. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan katup make-up otomatis mengisi kebocoran terus-menerus hingga konsentrasi inhibitor habis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sistem Air Demineralisasi (Demin Water) dan Kualitas Air Umpan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengelolaan aset air demineralisasi dari suplai baku, tangki simpan, distribusi anti-kontaminasi, hingga indikator kejenuhan unit pemurnian.</p>

  <details>
  <summary><h3>A. Parameter Mutu Kritis Air Demineralisasi</h3></summary>
  <p><strong>Catatan:</strong> Spesifikasi operasional berdasarkan tujuan pemakaian proses dan ketel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan batas parameter mutu air demin (konduktivitas, silika, pH, oksigen terlarut) sesuai peruntukannya pada konteks parameter mutu kritis air demineralisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan air umpan ketel tekanan menengah vs tinggi</li>
    <li>Bahaya carry-over silika dan pengerakan turbin</li>
    <li>Frekuensi pengambilan sampel dan kalibrasi sensor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas listrik ($\kappa$, satuan $\mu\text{S/cm}$) menjadi indikator utama ion terlarut. Air demin industri umumnya menargetkan $\kappa < 1{,}0\ \mu\text{S/cm}$ (hingga $< 0{,}2\ \mu\text{S/cm}$ untuk ketel tekanan tinggi) dan $\text{SiO}_2 < 0{,}02\text{ mg/L}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan standar kualitas berdasarkan tekanan ketel atau spesifikasi produk, (2) pasang analyzer online pada jalur keluar unit demin dan header distribusi, (3) verifikasi mingguan terhadap sampel laboratorium, dan (4) siapkan alarm penyimpangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pabrik dengan ketel $40\text{ bar(g)}$ menetapkan batas $\kappa \le 0{,}5\ \mu\text{S/cm}$ dan silika $\le 0{,}05\text{ mg/L}$. Kenaikan $\kappa$ dari $0{,}18$ ke $0{,}75\ \mu\text{S/cm}$ mengindikasikan terobosan ion (breakthrough) dan memicu regenerasi. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail kinetika pertukaran ion dan perancangan bejana resin dibahas di Buku 57.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi kapasitas tangki penyangga pada subbab B. Rujukan utama: ISO 55001 (ISO, 2024); DOE Steam Sourcebook (DOE, 2012, Feedwater &amp; Make-up).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hanya nilai pH tanpa memantau konduktivitas dan kebocoran silika.</p>
  </details>

  <details>
  <summary><h3>B. Tangki Simpan Air Demin dan Perlindungan Kontaminasi CO2</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan persediaan penyangga untuk menjaga kontinuitas operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung waktu otonomi tangki simpan air demin serta mengevaluasi proteksi lapisan dalam dan ventilasi pada konteks tangki simpan air demin dan perlindungan kontaminasi co2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan otonomi jam operasi saat unit regenerasi/pemeliharaan</li>
    <li>Dampak penyerapan $\text{CO}_2$ udara yang menurunkan pH dan menaikkan konduktivitas</li>
    <li>Pelapisan tangki baja karbon (rubber/epoxy lining) atau baja tahan karat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu otonomi tangki: $t_{\text{aut}} = \frac{V_{\text{eff}}}{\dot{V}_{\text{net}}}$ ($\text{jam}$), dengan $V_{\text{eff}}$ volume kerja antara level operasi normal dan level rendah alarm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ukur volume efektif di atas level minimum hisap pompa, (2) hitung konsumsi puncak dan laju kehilangan kondensat maksimum, (3) hitung $t_{\text{aut}}$, dan (4) pastikan ada filter pernapasan atau nitrogen blanket bila butuh kemurnian sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tangki demin bervolume total $200\text{ m}^3$ memiliki volume kerja efektif $V_{\text{eff}} = 160\text{ m}^3$. Jika kebutuhan air rias puncak $\dot{V} = 16\text{ m}^3/\text{h}$, waktu otonomi adalah $160 / 16 = 10\text{ jam}$ (cukup untuk satu siklus regenerasi penuh $4$–$6\text{ jam}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang fondasi sipil tangki air.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan mutu tangki ke pemilihan material pipa distribusi pada subbab C. Rujukan utama: ISO 55001 (ISO, 2024); DOE Steam Sourcebook (DOE, 2012, Feedwater &amp; Make-up).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tangki baja karbon tanpa pelapis dalam sehingga air demin bersifat agresif melarutkan besi.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Material dan Higienitas Jaringan Distribusi Demin</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan korosi terlarut dan kontaminasi balik (backflow).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menilai kesesuaian material pipa dan proteksi aliran balik pada jaringan distribusi air demineralisasi pada konteks pemilihan material dan higienitas jaringan distribusi demin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat agresif air demin terhadap baja karbon polos</li>
    <li>Penggunaan stainless steel 304/316L, PVC/CPVC, atau HDPE sesuai tekanan/suhu</li>
    <li>Pencegahan koneksi silang dengan jalur air baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Air demin bebas ion memiliki daya pelarutan logam tinggi; kecepatan aliran ideal di pipa polimer/SS umumnya $1{,}0$–$2{,}0\text{ m/s}$ untuk mencegah zona mati (dead leg) dan pertumbuhan mikroba.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi segmen pipa baja karbon lama yang rawan karat, (2) audit panjang dead leg (idealnya $< 3$–$6\times$ diameter pipa), (3) pasang double check valve atau air gap di titik sambung proses, dan (4) label warna pipa jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cabang distribusi air demin berdiameter $50\text{ mm}$ membawa $3\text{ L/s}$ ($0{,}003\text{ m}^3/\text{s}$). Kecepatan aliran $v = Q / A = 0{,}003 / (\pi \times 0{,}025^2) = 1{,}53\text{ m/s}$, berada dalam rentang aman. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar validasi air farmasi (WFI) USP secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke analisis rugi pemulihan dan efisiensi regenerasi di subbab D. Rujukan utama: ISO 55001 (ISO, 2024); DOE Steam Sourcebook (DOE, 2012, Feedwater &amp; Make-up).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung selang air kota langsung ke header air demin untuk pengisian sementara.</p>
  </details>

  <details>
  <summary><h3>D. Neraca Pemakaian, Pemulihan RO, dan Rasio Air Limbah</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan efisiensi konversi air baku menjadi air demin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung rasio perolehan (recovery rate) dan biaya total per meter kubik air demineralisasi yang diproduksi pada konteks neraca pemakaian, pemulihan ro, dan rasio air limbah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proporsi air umpan yang menjadi permeat vs konsentrat/reject</li>
    <li>Biaya bahan kimia regenerasi (asam/kaustik) dan netralisasi</li>
    <li>Peluang pemanfaatan ulang air buangan RO untuk make-up cooling tower</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio perolehan RO: $R_{\text{RO}} = \frac{\dot{V}_{\text{permeat}}}{\dot{V}_{\text{umpan}}} \times 100\%$. Konsumsi spesifik air baku $= \dot{V}_{\text{umpan}} / \dot{V}_{\text{permeat}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) rekam aliran masuk, permeat, dan reject harian, (2) hitung $R_{\text{RO}}$, (3) catat pemakaian listrik pompa tekanan tinggi dan bahan kimia bulanan, dan (4) evaluasi jalur reuse reject ke non-kritikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Unit RO menerima $20\text{ m}^3/\text{h}$ air baku dan menghasilkan $15\text{ m}^3/\text{h}$ permeat. Maka $R_{\text{RO}} = 75\%$ dan air reject $5\text{ m}^3/\text{h}$. Jika $3\text{ m}^3/\text{h}$ reject dialihkan ke air rias cooling tower (jika mutu sesuai), pembuangan limbah turun $60\%$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tekanan osmotik desain membran RO secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan audit kebocoran internal ke subbab E. Rujukan utama: ISO 55001 (ISO, 2024); DOE Steam Sourcebook (DOE, 2012, Feedwater &amp; Make-up).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan volume air pembilasan regenerasi dalam neraca biaya air demin pabrik.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Meter dan Pengurangan Kehilangan Air Demin</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian selisih produksi vs konsumsi aktual unit proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melakukan rekonsiliasi meter produksi dan konsumsi air demin untuk mendeteksi kebocoran atau penggunaan tak tercatat pada konteks rekonsiliasi meter dan pengurangan kehilangan air demin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ketidakpastian meter aliran (elektromagnetik/ultrasonik)</li>
    <li>Identifikasi titik penggunaan tak perlu (pencucian lantai, pendingin sementara)</li>
    <li>Korelasi pemakaian air demin terhadap rasio pengembalian kondensat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih neraca air demin: $\Delta V_{\text{unaccounted}} = V_{\text{prod}} - \sum V_{\text{use}} - \Delta V_{\text{tank}}$. Ambang investigasi umumnya $> 5\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) baca meter totalizer produksi, level tangki, dan seluruh meter cabang serentak, (2) hitung selisih tak tercatat, (3) periksa kalibrasi meter di bawah aliran rendah, dan (4) sisir titik drain/sampling yang terus menetes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Produksi bulanan $9.000\text{ m}^3$, perubahan level tangki $+200\text{ m}^3$, total konsumsi tercatat $8.100\text{ m}^3$. Maka $\Delta V_{\text{unaccounted}} = 9.000 - 8.100 - 200 = 700\text{ m}^3$ ($7{,}78\% > 5\%$), memicu audit kebocoran jalur. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman SCADA pengumpulan data otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan air demin sebelum beralih ke nitrogen pada Bab 9. Rujukan utama: ISO 55001 (ISO, 2024); DOE Steam Sourcebook (DOE, 2012, Feedwater &amp; Make-up).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan air demin hilang hanya akibat kebocoran pipa tanpa mengecek drain sampling yang terbuka terus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Sistem Gas Nitrogen (N2) sebagai Aset Gas Inert</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelolaan nitrogen untuk inerting, blanketing, dan purging dari aspek suplai (generator PSA/membran vs cair), integritas header anti-bocor, dan keselamatan defisiensi oksigen.</p>

  <details>
  <summary><h3>A. Arsitektur Suplai Nitrogen: On-Site Generator vs Liquid Tank</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan keandalan dan biaya total kepemilikan suplai N2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengevaluasi pilihan suplai nitrogen (tangki cair/cryogenic, generator PSA, atau membran) berdasarkan kemurnian dan profil beban pada konteks arsitektur suplai nitrogen: on-site generator vs liquid tank.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang kemurnian khas ($95$–$99{,}999\%$)</li>
    <li>Kebutuhan energi listrik spesifik generator PSA ($\text{kWh/Nm}^3$)</li>
    <li>Sistem cadangan tangki cair (backup liquid N2) untuk puncak purging</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total suplai N2 mencakup biaya energi listrik + pemeliharaan (on-site) atau harga beli + sewa tangki + evaporasi (cryogenic). Pengukuran laju baku menggunakan $\text{Nm}^3/\text{h}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan profil kebutuhan dasar (blanketing) vs lonjakan (purging turnaround), (2) tetapkan spesifikasi kemurnian maksimum yang benar-benar diperlukan proses, (3) hitung TCO 5 tahun opsi on-site vs beli cair, dan (4) tentukan skema cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pabrik membutuhkan beban dasar $60\text{ Nm}^3/\text{h}$ pada kemurnian $99{,}5\%$. Generator PSA memerlukan udara tekan rasio $\sim 3{,}0$–$3{,}5\text{ Nm}^3/\text{Nm}^3\text{ N}_2$ atau sekitar $0{,}35\text{ kWh/Nm}^3\text{ N}_2$, sehingga daya listrik rata-rata $\approx 21\text{ kW}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan kolom distilasi kriogenik pabrik pemasok gas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis keutuhan jaringan dan kebocoran pada subbab B. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 6.1, 8.1); Praktik Keselamatan Gas Inert.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut kemurnian $99{,}999\%$ di seluruh header padahal blanketing tangki hanya memerlukan $99{,}0$–$99{,}5\%$.</p>
  </details>

  <details>
  <summary><h3>B. Manajemen Header N2, Regulasi Tekanan, dan Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian kerugian gas inert tak terlihat di jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaudit tekanan kerja, sambungan katup, dan kehilangan kebocoran pada sistem distribusi nitrogen pada konteks manajemen header n2, regulasi tekanan, dan kebocoran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesulitan mendeteksi bocor N2 (tidak berbau, tidak berwarna)</li>
    <li>Pemanfaatan detektor ultrasonik dan uji tahan tekanan (pressure decay)</li>
    <li>Pencegahan aliran balik gas hidrokarbon ke header N2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem terisolasi bervolume $V$ ($\text{m}^3$), laju kebocoran rata-rata dari uji peluruhan tekanan: $\dot{V}_{\text{leak}} \approx \frac{V \cdot (P_1 - P_2)}{P_{\text{atm}} \cdot t}$ ($\text{Nm}^3/\text{min}$ pada suhu konstan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hentikan seluruh pengguna N2 dan tutup katup cabang, (2) baca tekanan awal $P_1$, (3) tunggu selang waktu $t$ dan baca $P_2$, (4) hitung laju kebocoran, dan (5) sisir sambungan flensa/ulir dengan cairan uji gelembung atau ultrasonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header N2 bervolume total $V = 12\text{ m}^3$ turun tekanannya dari $6{,}0$ ke $5{,}4\text{ bar(g)}$ ($\Delta P = 0{,}6\text{ bar}$) dalam $t = 60\text{ min}$ pada suhu tetap. Maka $\dot{V}_{\text{leak}} \approx (12 \times 0{,}6) / (1{,}013 \times 60) = 0{,}118\text{ Nm}^3/\text{min}$ ($7{,}1\text{ Nm}^3/\text{h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila katup isolasi proses rapat sempurna tanpa bypass.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur blanketing dan purging aman di subbab C. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 6.1, 8.1); Praktik Keselamatan Gas Inert.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu header N2 tanpa double-block-and-bleed menuju reaktor bertekanan lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi Blanketing Tangki dan Purging Jalur Proses</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan kebutuhan aliran saat operasi normal dan transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung kebutuhan nitrogen untuk blanketing pernapasan tangki serta volume gas purging pengenceran oksigen pada konteks aplikasi blanketing tangki dan purging jalur proses.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh pengosongan tangki dan pendinginan suhu siang-malam</li>
    <li>Konsep volume tukar (volume exchanges) pada displacement dan dilution purging</li>
    <li>Pengendalian regulator blanketing tekanan sangat rendah (mbar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengenceran sempurna (dilution purging), konsentrasi oksigen setelah $n$ kali volume tangki adalah $C_n = C_0 e^{-n}$, atau $n = \ln(C_0 / C_{\text{target}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan konsentrasi awal $C_0$ (udara $= 20{,}9\%$) dan target aman $C_{\text{target}}$, (2) hitung faktor $n$, (3) kalikan dengan volume geometri bejana $V$, dan (4) verifikasi laju alir agar tidak melampaui tekanan buka katup pelepas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bejana $V = 25\text{ m}^3$ perlu diturunkan kadar oksigennya dari $C_0 = 20{,}9\%$ ke $C_{\text{target}} = 2{,}0\%$ melalui dilution purging. Dibutuhkan $n = \ln(20{,}9/2{,}0) = 2{,}347$ kali volume, sehingga total N2 $\approx 2{,}347 \times 25 = 58{,}7\text{ Nm}^3$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian proteksi ledakan penuh (ATEX/HAZOP).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis keselamatan ruang terbatas pada subbab D. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 6.1, 8.1); Praktik Keselamatan Gas Inert.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap purging cukup 1 kali volume bejana untuk menurunkan oksigen ke bawah ambang ledak.</p>
  </details>

  <details>
  <summary><h3>D. Keselamatan Defisiensi Oksigen dan Proteksi Ruang Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mitigasi bahaya asfiksia pada area utilitas nitrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan titik pemantauan oksigen ($\%\text{ O}_2$) dan kontrol ventilasi di ruang generator atau selubung tangki N2 pada konteks keselamatan defisiensi oksigen dan proteksi ruang terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko asfiksia saat kadar $\text{O}_2 < 19{,}5\%$</li>
    <li>Penempatan detektor oksigen tetap di ruang tertutup</li>
    <li>Interlock alarm visual/akustik dan prosedur isolasi sebelum masuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ambang udara pernapasan aman standar umumnya $\ge 19{,}5\%$ dan $\le 23{,}5\%$ volume oksigen. Penurunan volume akibat kebocoran gas inert dalam ruangan $V_r$ dihitung dari rasio fraksi mol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi ruangan tertutup yang dilewati pipa N2 atau unit PSA, (2) pasang sensor $\text{O}_2$ setinggi zona pernapasan, (3) atur alarm tahap 1 ($19{,}5\%$) dan tahap 2 ($18{,}0\%$), dan (4) hubungkan ke exhaust fan darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Ruang generator PSA bervolume $V_r = 100\text{ m}^3$ mengalami kebocoran N2 sebesar $10\text{ Nm}^3$. Dalam asumsi pencampuran penuh tanpa ventilasi, kadar $\text{O}_2$ turun menjadi $20{,}9\% \times (100 - 10)/100 = 18{,}8\%$ (berbahaya, di bawah $19{,}5\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pelatihan izin kerja ruang terbatas (confined space entry).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemantauan keandalan dan konsumsi harian pada subbab E. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 6.1, 8.1); Praktik Keselamatan Gas Inert.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan ruang generator PSA tertutup rapat tanpa ventilasi mekanis dan tanpa sensor oksigen.</p>
  </details>

  <details>
  <summary><h3>E. Pemantauan Kemurnian, Konsumsi, dan Optimasi Setpoint</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian operasi agar suplai sesuai dengan kebutuhan sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggunakan data analyzer $\text{O}_2$ sisa dan totalizer N2 untuk mengidentifikasi lonjakan pemakaian tak wajar pada konteks pemantauan kemurnian, konsumsi, dan optimasi setpoint.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan anomali konsumsi per unit produksi</li>
    <li>Pengaturan waktu siklus katup PSA</li>
    <li>Evaluasi pencampuran atau pergantian filter karbon aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi spesifik nitrogen $n_{\text{sp}} = \frac{V_{\text{N2}}}{M_{\text{produk}}}$ ($\text{Nm}^3/\text{t}$). Tren naik tanpa perubahan produk mengindikasikan kebocoran baru atau purge terlalu lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) catat bacaan meter N2 mingguan per cabang proses, (2) normalkan terhadap ton produksi, (3) bandingkan terhadap baseline, dan (4) periksa jadwal purge berlebih pada pergantian batch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Konsumsi dasar bulan normal adalah $42.000\text{ Nm}^3$ untuk produksi $1.000\text{ t}$ ($42\text{ Nm}^3/\text{t}$). Bulan ini melonjak ke $54.000\text{ Nm}^3$ ($54\text{ Nm}^3/\text{t}$, $+28{,}6\%$) akibat satu katup purge otomatis bocor halus. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain elektronik sensor zirkonia atau sel elektrokimia.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan nitrogen dan berlanjut ke sistem bahan bakar di Bab 10. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 6.1, 8.1); Praktik Keselamatan Gas Inert.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan regulator purge berlebih terbuka konstan sepanjang akhir pekan saat produksi berhenti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Sistem Distribusi Bahan Bakar Cair dan Gas sebagai Aset Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas utilitas penyimpanan dan penyaluran bahan bakar (gas alam/LPG, solar/fuel oil) ke pembakar ketel dan tungku proses dari sisi integritas aset, pengukuran energi, dan keselamatan.</p>

  <details>
  <summary><h3>A. Arsitektur Jaringan Gas Alam dan Sistem Reduksi (PRMS)</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan stasiun pengukur dan pengatur tekanan gas pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan komponen utama stasiun PRMS dan header distribusi gas alam hingga ke katup batas pembakar pada konteks arsitektur jaringan gas alam dan sistem reduksi (prms).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen PRMS: scrubber/filter, heater, regulator aktif/monitor, meter</li>
    <li>Redundansi jalur (duty/standby) untuk pasokan kontinu</li>
    <li>Proteksi tekanan berlebih (slam-shut valve dan relief valve)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi laju alir gas ke energi termal: $Q = \dot{V}_N \cdot \text{HHV}$ (atau $\text{LHV}$), dengan $\text{HHV}$ gas alam tipikal sekitar $37$–$40\text{ MJ/Nm}^3$ ($\approx 10{,}3$–$11{,}1\text{ kWh/Nm}^3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi batas serah terima pemasok gas (custody transfer), (2) periksa tekanan header sebelum dan sesudah PRMS, (3) verifikasi jadwal kalibrasi meter dan korektor tekanan-suhu (EVC), dan (4) uji berkala katup slam-shut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pabrik mengonsumsi $1.200\text{ Nm}^3/\text{h}$ gas alam dengan $\text{LHV} = 35{,}5\text{ MJ/Nm}^3$. Daya termal masuk $= 1.200 \times 35{,}5 / 3{,}6 = 11.833\text{ kW} = 11{,}83\text{ MW}_{\text{th}}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pembakar (burner) atau kimia pembakaran di ruang bakar (Buku 36).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip energi masuk ke penyimpanan bahan bakar cair pada subbab B. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca volume gas aktual di meter tanpa mengoreksi ke tekanan dan suhu standar ($\text{Nm}^3$/$\text{Sm}^3$).</p>
  </details>

  <details>
  <summary><h3>B. Penyimpanan, Pemompaan, dan Sirkulasi Bahan Bakar Cair</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan tangki harian, filtrasi, dan kestabilan viskositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung waktu otonomi stok bahan bakar cair dan menjaga kualitas fluida bebas air dan sedimen pada konteks penyimpanan, pemompaan, dan sirkulasi bahan bakar cair.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tangki induk (bulk storage) vs tangki harian (day tank)</li>
    <li>Kebutuhan pemanasan/tracing pada bahan bakar berat (HFO)</li>
    <li>Sistem penampung tumpahan (bund wall/secondary containment)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu otonomi bahan bakar: $t_{\text{fuel}} = \frac{V_{\text{usable}}}{\dot{V}_{\text{burn}}}$ ($\text{jam}$). Kapasitas tanggul penampung tumpahan standar minimal $110\%$ dari tangki terbesar di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) verifikasi volume stok berguna (di atas pipa hisap dan endapan air), (2) hitung laju konsumsi penuh seluruh pembakar aktif, (3) cek drain air dasar tangki berkala, dan (4) inspeksi integritas tanggul penampung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tangki solar memiliki volume kerja berguna $V_{\text{usable}} = 48.000\text{ L}$. Jika konsumsi pembakar penuh adalah $800\text{ L/h}$, maka waktu otonomi cadangan adalah $48.000 / 800 = 60\text{ jam}$ ($2{,}5\text{ hari}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konstruksi struktural baja pelat tangki API 650.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemantauan kebocoran dan keselamatan gas/cair di subbab C. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menghitung endapan dasar tangki dan dead stock saat melaporkan hari otonomi bahan bakar.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi Kebocoran, Gas Detector, dan Klasifikasi Area Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian risiko kebakaran dan ledakan pada utilitas bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan titik rawan kebocoran gas/uap bahan bakar dan logika respons detektor LEL pada konteks deteksi kebocoran, gas detector, dan klasifikasi area berbahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang batas ledak bawah (LEL) metana/LPG</li>
    <li>Pengujian rutin detektor gas tetap dan ventilasi area PRMS</li>
    <li>Prosedur isolasi darurat (ESD) dan pencetakan peta zona berbahaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi gas dinyatakan dalam $\%\text{ LEL}$. Alarm tahap 1 umumnya disetel pada $10$–$20\%\text{ LEL}$ dan tindakan isolasi/trip otomatis pada $40$–$50\%\text{ LEL}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tinjau peta klasifikasi area berbahaya, (2) periksa kalibrasi sensor gas setiap 6 bulan, (3) pastikan jalur pembuangan katup relief mengarah ke titik aman tinggi, dan (4) lakukan simulasi penutupan katup ESD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sensor gas di ruang PRMS mendeteksi $25\%\text{ LEL}$ metana ($\sim 1{,}25\%$ vol di udara). Sistem mengaktifkan alarm tinggi, menyalakan kipas buang tahan ledakan, dan menyiapkan interlock penutupan katup ESD. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan studi HAZOP atau desain elektrikal explosion-proof (Ex d/Ex e) Bidang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data meter bahan bakar ke akuntansi energi subbab D. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup ruang stasiun regulator gas dengan dinding rapat tanpa kisi ventilasi silang.</p>
  </details>

  <details>
  <summary><h3>D. Rekonsiliasi Tagihan Pemasok dan Rekaman Kalor (HHV/LHV)</h3></summary>
  <p><strong>Catatan:</strong> Validasi akurasi penagihan dan konversi energi bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi tagihan pemasok gas berbasis nilai kalor aktual terhadap konsumsi meter internal pabrik pada konteks rekonsiliasi tagihan pemasok dan rekaman kalor (hhv/lhv).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan basis penagihan HHV (GCV) vs perhitungan efisiensi LHV (NCV)</li>
    <li>Faktor konversi standar HHV ke LHV gas alam ($\approx 0{,}90$)</li>
    <li>Pemisahan konsumsi antar-pembangkit/tungku menggunakan sub-meter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tipikal gas alam: $\text{LHV} \approx 0{,}90 \times \text{HHV}$. Energi tertagih $E = V_{\text{std}} \times \text{HHV}$ ($\text{MMBtu}$ atau $\text{GJ}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ambil sertifikat analisis komposisi gas bulanan dari pemasok, (2) hitung ulang energi dari volume meter standar dikalikan nilai kalor terukur, (3) bandingkan dengan total penagihan, dan (4) selisihkan deviasi $> 1{,}5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Konsumsi standar tercatat $250.000\text{ Sm}^3$ pada $\text{HHV} = 39{,}0\text{ MJ/Sm}^3$. Total energi tertagih $= 250.000 \times 39{,}0 / 1.000 = 9.750\text{ GJ}$ ($\approx 9.241\text{ MMBtu}$). Pada basis LHV ($35{,}1\text{ MJ/Sm}^3$), energi berguna $= 8.775\text{ GJ}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi hukum kontrak jual-beli gas (take-or-pay).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama bagi Bab 12 (Neraca Utilitas Terintegrasi). Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur basis HHV dan LHV sehingga efisiensi ketel tampak meleset $10\%$.</p>
  </details>

  <details>
  <summary><h3>E. Transisi Multi-Bahan Bakar dan Kesiapan Jalur Cadangan</h3></summary>
  <p><strong>Catatan:</strong> Ketahanan suplai saat terjadi gangguan pasokan gas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merencanakan uji kesiapan jalur bahan bakar cadangan secara aman tanpa memutus operasi pabrik pada konteks transisi multi-bahan bakar dan kesiapan jalur cadangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan pompa transfer, pemanas, dan katup pemilih</li>
    <li>Uji alih beban berkala (fuel switchover test)</li>
    <li>Rotasi stok solar agar tidak terdegradasi mikroba</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas cadangan solar menurun jika disimpan terlalu lama tanpa filtrasi/resirkulasi; target rotasi atau pengujian umumnya dilakukan berkala setiap $6$–$12$ bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat daftar periksa kesiapan mekanikal jalur cadangan, (2) lakukan uji sirkulasi dan inspeksi saringan bahan bakar, (3) jalankan simulasi alih bahan bakar saat beban terencana rendah, dan (4) catat waktu alih dan anomali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Stok cadangan solar $48.000\text{ L}$ tidak terpakai selama $18$ bulan. Hasil uji menunjukkan filter penuh lumpur biologis ringan; dilakukan pembersihan, penambahan aditif penstabil, dan penjadwalan uji switchover tiap $6$ bulan. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan ulang rasio udara-bahan bakar di burner mengikuti manual OEM ketel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan 6 utilitas individu dan masuk ke integrasi instrumentasi di Bab 11. Rujukan utama: ISO 50001 (ISO, 2018); ISO 55001 (ISO, 2024, Klausul 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa level tangki cadangan secara visual tanpa pernah menguji pompa dan katup alih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Instrumentasi, Metering, dan Arsitektur Pemantauan Utilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi pengukuran enam utilitas (aliran, tekanan, suhu, kualitas), keakuratan meter, pencegahan bias pembacaan, dan struktur dasbor pemantauan waktu nyata.</p>

  <details>
  <summary><h3>A. Pemilihan Teknologi Flowmeter per Media Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Kesesuaian prinsip ukur untuk uap, gas, air bersih, dan udara tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih tipe flowmeter yang tepat untuk masing-masing media utilitas berdasarkan rentang ukur (turndown) dan jatuh tekanan pada konteks pemilihan teknologi flowmeter per media utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orifice plate/DP, vortex, Coriolis, elektromagnetik, dan termal massa</li>
    <li>Rasio turndown dan sensitivitas terhadap aliran fasa dua</li>
    <li>Batas panjang pipa lurus hulu dan hilir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada flowmeter diferensial (orifice), laju alir sebanding dengan akar tekanan diferensial: $\dot{m} \propto \sqrt{\Delta P}$, sehingga rasio turndown efektif terbatas (sekitar $3:1$–$4:1$). Vortex/elektromagnetik mencapai $10:1$–$20:1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kenali fasa fluida dan rentang laju min/normal/maks, (2) periksa ketersediaan pipa lurus di lokasi, (3) evaluasi jatuh tekanan permanen yang diizinkan, dan (4) tentukan kebutuhan kompensasi $P, T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Header steam memiliki aliran siang $12\text{ t/h}$ dan malam $2\text{ t/h}$ (turndown $6:1$). Flowmeter orifice tunggal kurang akurat di beban malam; flowmeter vortex dengan kompensasi $P, T$ lebih tepat karena mencakup rentang tersebut. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan elektronik pengolah sinyal 4–20 mA.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan ketidakpastian pengukuran di subbab B. Rujukan utama: ISO 50001 (ISO, 2018, Rencana Pengumpulan Data); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang flowmeter elektromagnetik untuk air demin murni berkonduktivitas terlalu rendah ($< 5\ \mu\text{S/cm}$).</p>
  </details>

  <details>
  <summary><h3>B. Kompensasi Tekanan-Suhu dan Ketidakpastian Meter</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan galat sistematik pada pengukuran fluida kompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengoreksi bacaan volume udara/gas/uap akibat perubahan tekanan dan suhu dari kondisi desain meter pada konteks kompensasi tekanan-suhu dan ketidakpastian meter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya galat pada meter uap atau udara tekan tanpa kompensasi</li>
    <li>Konversi aliran aktual ke kondisi standar ($\text{Nm}^3/\text{h}$)</li>
    <li>Penyebaran ketidakpastian dalam penjumlahan neraca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gas ideal, koreksi densitas/aliran standar: $\dot{V}_N = \dot{V}_a \cdot \frac{P_a}{P_N} \cdot \frac{T_N}{T_a}$ ($\text{Nm}^3/\text{h}$), dengan $P, T$ dalam satuan absolut ($\text{bar(a)}$ dan $\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa tekanan dan suhu kalibrasi asli meter, (2) bandingkan dengan kondisi operasi aktual, (3) hitung faktor koreksi massa/volume, dan (4) dokumentasikan ketidakpastian gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Meter udara tekan terkalibrasi pada $7{,}0\text{ bar(g)}$ ($8{,}013\text{ bar(a)}$) dan $25\ ^\circ\text{C}$ ($298{,}15\text{ K}$). Saat beroperasi pada $6{,}0\text{ bar(g)}$ ($7{,}013\text{ bar(a)}$) dan $35\ ^\circ\text{C}$ ($308{,}15\text{ K}$), faktor koreksi aliran standar $= (7{,}013 / 8{,}013) \times (298{,}15 / 308{,}15) = 0{,}8468$ (selisih $-15{,}3\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi gas ideal berlaku memadai untuk udara/N2 pada tekanan menengah pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan sub-metering SEU di subbab C. Rujukan utama: ISO 50001 (ISO, 2018, Rencana Pengumpulan Data); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tekanan gauge (bar g) dan suhu Celsius ke dalam rumus hukum gas ideal.</p>
  </details>

  <details>
  <summary><h3>C. Hirarki Sub-Metering dan Penentuan Titik Ukur Strategis</h3></summary>
  <p><strong>Catatan:</strong> Optimalisasi investasi meter mengikuti prinsip Pareto energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merancang rencana penempatan sub-meter utilitas yang memprioritaskan pengguna terbesar (SEU) pada konteks hirarki sub-metering dan penentuan titik ukur strategis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 1: meter utama pembangkit/custody transfer</li>
    <li>Tingkat 2: header utama cabang dan gedung proses</li>
    <li>Tingkat 3: mesin besar pengguna energi signifikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 80/20 dalam sub-metering: memantau $20\%$ konsumen terbesar umumnya mencakup $70$–$80\%$ total konsumsi energi utilitas pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat neraca estimasi sementara berbasis nameplate, (2) urutkan konsumen dari beban terbesar, (3) tempatkan meter permanen pada Tingkat 1 dan 2, dan (4) gunakan meter portabel (clamp-on ultrasonic) untuk audit titik kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari 40 mesin pengguna uap, 6 penukar panas menyerap $78\%$ total uap. Pemasangan 6 meter permanen ditambah 1 meter induk header sudah memantau lebih dari tiga perempat total biaya uap dengan investasi terkendali. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi ke sistem ERP keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemrosesan data dan alarm pada subbab D. Rujukan utama: ISO 50001 (ISO, 2018, Rencana Pengumpulan Data); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli puluhan meter murah untuk cabang kecil sementara header induk utama tidak bermeter.</p>
  </details>

  <details>
  <summary><h3>D. Validasi Data, Penyaringan Anomali, dan Alarm Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas data kinerja sebelum masuk ke dasbor manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merancang aturan validasi otomatis untuk memisahkan data sensor rusak dari gangguan proses nyata pada konteks validasi data, penyaringan anomali, dan alarm operasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendeteksian sinyal beku (flatline), lonjakan di luar rentang, dan nilai negatif</li>
    <li>Penyelarasan resolusi waktu (interval 1–15 menit)</li>
    <li>Pengaturan batas alarm berjenjang (warning vs critical)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data mentah hanya sah untuk perhitungan EnPI setelah melewati filter rentang fisik ($\dot{V}_{\min} \le \dot{V} \le \dot{V}_{\max}$) dan pemeriksaan kelengkapan minimal (misal $> 95\%$ sampel valid per hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) terapkan uji kelayakan batas bawah/atas pada tiap tag sensor, (2) beri penanda (quality flag) untuk data hilang, (3) bedakan alarm pemeliharaan sensor dari alarm pemborosan energi, dan (4) tinjau ulang alarm palsu bulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sensor aliran udara tekan menunjukkan bacaan konstan $24{,}5\text{ Nm}^3/\text{min}$ selama $18$ jam berturut-turut meskipun pabrik masuk jeda shift. Aturan flatline menandai status 'sensor suspect' sehingga tidak merusak laporan EnPI harian. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur basis data deret waktu (time-series DB).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data tervalidasi bagi pemetaan neraca utilitas di Bab 12. Rujukan utama: ISO 50001 (ISO, 2018, Rencana Pengumpulan Data); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung KPI energi rata-rata bulanan yang masih mengandung angka nol akibat sensor putus koneksi.</p>
  </details>

  <details>
  <summary><h3>E. Desain Tampilan Dasbor KPI Utilitas dan Tata Kelola Tinjauan</h3></summary>
  <p><strong>Catatan:</strong> Transformasi angka mentah menjadi keputusan operasional harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun struktur dasbor pemantauan enam utilitas untuk tinjauan harian operator dan bulanan manajer pabrik pada konteks desain tampilan dasbor kpi utilitas dan tata kelola tinjauan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>KPI operasional waktu nyata (tekanan, $\Delta T$, daya spesifik)</li>
    <li>KPI manajerial bulanan (EnPI, kehilangan tak tercatat, biaya per ton produk)</li>
    <li>Frekuensi dan peserta rapat tinjauan energi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dasbor efektif membatasi indikator inti per utilitas ($3$–$5$ metrik utama) dengan pembanding target/baseline yang terlihat jelas (hijau/kuning/merah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan audiens (operator vs manajer), (2) petakan indikator tindakan langsung untuk operator, (3) agregasi menjadi indeks biaya dan EnPI untuk manajemen, dan (4) jadwalkan tinjauan mingguan berbasis penyimpangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kartu utilitas uap menampilkan: (1) tekanan header MP ($9{,}8\text{ bar(g)}$, target $10{,}0$), (2) rasio kondensat kembali ($74\%$, target $80\%$), (3) konsumsi spesifik ($1{,}46\text{ t/t}$ produk, target $1{,}40$), dan (4) trap gagal-buka aktif ($3$ unit). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman front-end HTML/JavaScript.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar komputasi neraca penuh di Bab 12. Rujukan utama: ISO 50001 (ISO, 2018, Rencana Pengumpulan Data); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memenuhi layar dasbor dengan puluhan grafik tren tanpa nilai ambang target atau pemilik tindakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Neraca Utilitas Terintegrasi (Utility Balance) Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan keenam utilitas dalam satu kerangka neraca massa dan energi tertutup untuk menemukan kerugian tak tercatat dan interaksi silang antar-utilitas.</p>

  <details>
  <summary><h3>A. Prinsip Batas Sistem dan Neraca Massa Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus suplai, distribusi, konversi, dan kehilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun persamaan neraca massa untuk setiap media utilitas dengan identifikasi eksplisit aliran rugi (losses) pada konteks prinsip batas sistem dan neraca massa terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku suplai, penyimpanan ($\Delta S$), penggunaan produktif, pengembalian, dan kehilangan</li>
    <li>Batas ketidakseimbangan yang dapat diterima ($\le 3$–$5\%$)</li>
    <li>Rekonsiliasi antar-meter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Neraca massa kondisi tunak: $\sum \dot{m}_{\text{in}} = \sum \dot{m}_{\text{out}} + \dot{m}_{\text{loss}} + \dot{m}_{\text{unaccounted}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan rentang waktu evaluasi (misal rata-rata 24 jam stabil), (2) kumpulkan data seluruh aliran masuk dan keluar batas sistem, (3) hitung sisa tak tercatat, dan (4) selidiki setiap selisih di atas $5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Suplai uap dari pembangkit $20{,}0\text{ t/h}$. Pengguna terukur $17{,}6\text{ t/h}$, rugi trap &amp; ventilasi terestimasi $0{,}9\text{ t/h}$. Sisa tak tercatat $= 20{,}0 - 17{,}6 - 0{,}9 = 1{,}5\text{ t/h}$ ($7{,}5\%$), memicu pengecekan kalibrasi meter cabang. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada utilitas tingkat pabrik; stoikiometri reaksi kimia unit proses tidak termasuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan data meter tervalidasi dari Bab 11. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih neraca $10$–$15\%$ selalu berasal dari 'kehilangan alami' tanpa rekonsiliasi.</p>
  </details>

  <details>
  <summary><h3>B. Neraca Energi Termo-Listrik dan Diagram Sankey</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi aliran energi dari bahan bakar/listrik hingga layanan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membangun neraca energi gabungan (uap, listrik kompresor, chiller, pompa) dan menghitung efisiensi konversi utilitas pada konteks neraca energi termo-listrik dan diagram sankey.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan seragam ke $\text{GJ/jam}$ atau $\text{MW}$</li>
    <li>Pemetaan porsi energi berguna vs panas buang per subsistem</li>
    <li>Identifikasi simpul kehilangan energi terbesar pada diagram Sankey</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi sistem utilitas total: $\eta_{\text{util}} = \frac{\sum Q_{\text{layanan berguna}}}{\sum E_{\text{bahan bakar}} + \sum E_{\text{listrik}}}$ ($0 < \eta_{\text{util}} < 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) konversi seluruh input (gas alam, solar, listrik) ke basis $\text{GJ/bulan}$, (2) hitung keluaran energi efektif di titik pengguna proses, (3) kelompokkan rugi per utilitas, dan (4) urutkan peluang berdasarkan besaran $\text{GJ}$ hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Input total utilitas: gas alam $32{,}0\text{ GJ/h}$ (LHV) dan listrik stasiun $4{,}0\text{ GJ/h}$ (total $36{,}0\text{ GJ/h}$). Layanan termal dan mekanis berguna yang sampai ke unit proses adalah $26{,}6\text{ GJ/h}$. Efisiensi sistem utilitas $= 26{,}6 / 36{,}0 = 73{,}9\%$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan siklus daya turbin uap penuh (Rankine).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis biaya satuan pada subbab C. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai $\text{kWh}$ listrik dan $\text{GJ}$ termal tanpa konversi faktor satuan yang benar.</p>
  </details>

  <details>
  <summary><h3>C. Interaksi Silang Antar-Utilitas (Cross-Utility Coupling)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana perubahan satu utilitas menggeser beban utilitas lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menganalisis efek berantai antara steam, cooling water, air demin, dan listrik kompresor/pompa pada konteks interaksi silang antar-utilitas (cross-utility coupling).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek penurunan pengembalian kondensat terhadap kebutuhan air demin dan bahan bakar</li>
    <li>Dampak panas buang kompresor terhadap beban cooling water</li>
    <li>Dampak kebocoran steam ke kondensor terhadap beban pendinginan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kilogram uap hilang menaikkan kebutuhan bahan bakar, air demin, dan bahan kimia pengolahan sekaligus: biaya marginal $= c_{\text{fuel}} + c_{\text{demin}} + c_{\text{chem}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan matriks interaksi 6 utilitas, (2) uji skenario perubahan (misal kebocoran trap atau penurunan COC), (3) hitung perubahan beban di utilitas sekunder, dan (4) laporkan dampak finansial gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Penurunan rasio pengembalian kondensat dari $80\%$ ke $60\%$ pada produksi uap $20\text{ t/h}$ menambah kebutuhan air rias demin sebesar $4{,}0\text{ t/h}$ ($+96\text{ m}^3/\text{hari}$) serta tambahan bahan bakar untuk memanaskan air rias dari $25\ ^\circ\text{C}$ ke $90\ ^\circ\text{C}$ sebesar $302{,}6\text{ kW}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterkaitan linier orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung penentuan harga transfer internal pada subbab D. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung manfaat proyek penghematan air dingin tanpa memasukkan penghematan listrik pompa.</p>
  </details>

  <details>
  <summary><h3>D. Alokasi Biaya Utilitas dan Tarif Internal (Transfer Price)</h3></summary>
  <p><strong>Catatan:</strong> Pembebanan biaya utilitas yang adil ke masing-masing lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung tarif satuan tiap utilitas ($\text{Rp/t uap}$, $\text{Rp/Nm}^3$, $\text{Rp/m}^3$) untuk mendorong efisiensi unit pengguna pada konteks alokasi biaya utilitas dan tarif internal (transfer price).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan komponen biaya tetap (depresiasi, pemeliharaan) dan variabel (energi, kimia)</li>
    <li>Penggunaan harga marginal untuk evaluasi proyek penghematan</li>
    <li>Dampak psikologis dan akuntansi pembebanan berbasis meter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya satuan rata-rata: $c_u = \frac{C_{\text{tetap}} + C_{\text{variabel}}}{Q_{\text{delivered}}}$. Untuk mengevaluasi penghematan kecil tanpa mematikan pembangkit, gunakan biaya marginal $c_m = \frac{\Delta C_{\text{variabel}}}{\Delta Q}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kumpulkan seluruh biaya operasional utilitas bulanan, (2) alokasikan biaya listrik dan bahan bakar secara langsung, (3) bagi dengan volume bersih terkirim ke unit proses, dan (4) terbitkan tarif bulanan internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Biaya variabel stasiun udara tekan sebesar $\text{Rp210.000.000/bulan}$ (listrik + filter) menghasilkan $750.000\text{ Nm}^3$ udara bersih. Tarif marginal udara tekan $= 210.000.000 / 750.000 = \text{Rp280/Nm}^3$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode akuntansi biaya aktivitas (ABC) perusahaan secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur analisis beban dasar pada subbab E. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi rata biaya utilitas berdasarkan luas lantai pabrik padahal sebagian lini tidak memakai steam.</p>
  </details>

  <details>
  <summary><h3>E. Analisis Beban Dasar (Baseload) vs Beban Variabel</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi energi yang tetap terpakai saat produksi berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memisahkan komponen konsumsi tetap (baseload) dan variabel memakai regresi linier terhadap keluaran produksi pada konteks analisis beban dasar (baseload) vs beban variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot konsumsi utilitas ($y$) terhadap volume produksi ($x$)</li>
    <li>Makna titik potong sumbu $y$ (intercept) sebagai rugi tetap/bocor</li>
    <li>Target pengurangan baseload saat akhir pekan atau turnaround</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model regresi linier sederhana: $E = a \cdot P_{\text{prod}} + b$, dengan $a$ intensitas spesifik marginal ($\text{satuan energi/ton}$) dan $b$ beban dasar tetap ($\text{satuan energi/periode}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kumpulkan data harian/mingguan selama minimal 3 bulan, (2) hitung garis regresi $E = a P_{\text{prod}} + b$ dan nilai $R^2$, (3) interpretasikan $b$ sebagai rugi panas, kebocoran, dan idle, dan (4) susun program penekanan $b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Data mingguan udara tekan menghasilkan persamaan $E = 45 \cdot P_{\text{prod}} + 8.000$ ($\text{kWh/minggu}$). Beban dasar $8.000\text{ kWh/minggu}$ ($\sim 47{,}6\text{ kW}$ kontinu) mencerminkan kebocoran dan kompresor idle yang harus ditekan. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi sederhana mengasumsikan bauran produk relatif seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke penetapan target efisiensi dan benchmarking di Bab 13. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Memfokuskan efisiensi hanya pada puncak produksi sambil membiarkan baseload akhir pekan tinggi.</p>
  </details>

  <details>
  <summary><h3>F. Prosedur Penutupan Neraca Bulanan dan Audit Energi Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Ritual kerja lintas departemen untuk menjaga akurasi neraca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun daftar periksa penutupan neraca utilitas bulanan antara tim Utilitas, Produksi, dan Akuntansi pada konteks prosedur penutupan neraca bulanan dan audit energi ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinkronisasi waktu baca meter pada akhir bulan</li>
    <li>Penjelasan resmi atas varians $> 5\%$</li>
    <li>Pengarsipan bukti audit untuk ISO 50001:2018</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator penutupan neraca: jumlah selisih tak tercatat (unaccounted loss) seluruh 6 utilitas berada di bawah ambang toleransi serta memiliki catatan akar masalah bila terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tarik snapshot totalizer pukul 00:00 tanggal 1, (2) masukkan koreksi inventaris tangki solar/demin, (3) jalankan lembar kerja neraca terpadu, (4) bahas deviasi dalam rapat energi bulanan, dan (5) arsipkan laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Penutupan bulan November mencatat deviasi: steam $+2{,}1\%$, udara tekan $+3{,}8\%$, demin $+6{,}2\%$ (flagged), cooling water $+1{,}9\%$, N2 $+2{,}5\%$, gas alam $+0{,}8\%$. Hanya air demin yang dibuka tiket investigasi. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit energi eksternal resmi perundang-undangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada penetapan target efisiensi Bab 13. Rujukan utama: ISO 50001 (ISO, 2018, Tinjauan Energi); DOE Steam Sourcebook (DOE, 2012).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca meter listrik pada tanggal 1 tetapi membaca meter produksi pada tanggal 30.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pemantauan Kinerja, EnPI, dan Penetapan Target Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik benchmarking utilitas terhadap praktik terbaik industri, penggunaan bagan CUSUM untuk melacak penghematan nyata, serta penetapan target SMART.</p>

  <details>
  <summary><h3>A. Indikator Kinerja Utama (KPI) Enam Utilitas Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan tolok ukur kuantitatif seragam lintas periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun kamus KPI standar untuk membandingkan kinerja seluruh enam utilitas dari tahun ke tahun pada konteks indikator kinerja utama (kpi) enam utilitas pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Steam: rasio kondensat kembali, kegagalan trap, rugi tak tercatat</li>
    <li>Udara tekan: $\text{kW}/(\text{m}^3/\text{min})$, $\%$ kebocoran, tekanan rata-rata</li>
    <li>Cooling/chilled water: $\Delta T$, $\text{COC}$, $\text{kW/TR}$ jaringan; demin/N2: rasio perolehan &amp; spesifik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap KPI wajib memiliki definisi rumus, satuan baku, batas sistem pengukuran, frekuensi pelaporan, dan nilai target yang disetujui manajemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan 2–3 KPI inti per utilitas, (2) dokumentasikan rumus dalam kamus KPI, (3) pastikan ketersediaan data sensor yang akurat, dan (4) tetapkan nilai baseline 12 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kamus KPI mencantumkan: rasio kondensat kembali $= (\dot{m}_{\text{ret}} / \dot{m}_{\text{gen}}) \times 100\%$ (target $\ge 80\%$); kebocoran udara $= L_{\text{leak}}/Q_{\text{nom}} \times 100\%$ (target $< 10\%$); siklus COC cooling water (target $4{,}0$–$5{,}0$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti indikator keandalan detail pompa/turbin individu.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti neraca Bab 12 untuk benchmarking pada subbab B. Rujukan utama: ISO 50001 (ISO, 2018, EnB &amp; EnPI); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah definisi pembagi KPI di tengah tahun tanpa menghitung ulang baseline.</p>
  </details>

  <details>
  <summary><h3>B. Benchmarking Internal dan Eksternal Praktik Terbaik</h3></summary>
  <p><strong>Catatan:</strong> Penilaian jarak kinerja pabrik terhadap standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membandingkan indikator aktual fasilitas dengan rentang praktik terbaik DOE/ISO untuk memprioritaskan ruang perbaikan pada konteks benchmarking internal dan eksternal praktik terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber tolok ukur: DOE Sourcebooks, ISO 11011, data internal antar-pabrik</li>
    <li>Normalisasi perbedaan iklim, tekanan kerja, dan skala</li>
    <li>Pemetaan kesenjangan teknis vs kesenjangan operasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah efisiensi (efficiency gap): $\Delta \text{KPI} = \text{KPI}_{\text{aktual}} - \text{KPI}_{\text{benchmark}}$. Besar penghematan potensial dihitung dari konversi $\Delta \text{KPI}$ ke konsumsi energi tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kumpulkan KPI aktual tervalidasi, (2) pilih benchmark sebanding berdasarkan industri dan tekanan operasi, (3) hitung celah kinerja, dan (4) kuantifikasi nilai uang dari celah tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Daya spesifik udara tekan aktual $7{,}1\text{ kW}/(\text{m}^3/\text{min})$ pada $7{,}0\text{ bar(g)}$, sedangkan tolok ukur sistem baik berada di $6{,}0\text{ kW}/(\text{m}^3/\text{min})$. Celah $1{,}1\text{ kW}/(\text{m}^3/\text{min})$ pada aliran $25\text{ m}^3/\text{min}$ setara potensi hemat $27{,}5\text{ kW}$ ($220.000\text{ kWh/tahun}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka benchmark bersifat indikatif dan harus disesuaikan dengan kondisi elevasi dan suhu ambien lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemantauan penghematan kumulatif (CUSUM) di subbab C. Rujukan utama: ISO 50001 (ISO, 2018, EnB &amp; EnPI); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan pabrik pada tekanan $10\text{ bar(g)}$ langsung dengan benchmark $6\text{ bar(g)}$ tanpa penyesuaian.</p>
  </details>

  <details>
  <summary><h3>C. Analisis CUSUM untuk Verifikasi Penghematan Energi</h3></summary>
  <p><strong>Catatan:</strong> Pendeteksian dini pergeseran kinerja terhadap garis dasar EnB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuat dan menafsirkan grafik CUSUM (Cumulative Sum of Differences) untuk mengukur efektivitas proyek perbaikan pada konteks analisis cusum untuk verifikasi penghematan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan deviasi energi aktual dikurangi prediksi EnB</li>
    <li>Makna kemiringan (slope) garis CUSUM: turun = hemat, naik = boros</li>
    <li>Deteksi otomatis saat penghematan mulai memudar (drift)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{CUSUM}_k = \sum_{i=1}^{k} (E_{\text{aktual}, i} - E_{\text{prediksi}, i})$, dengan $E_{\text{prediksi}}$ berasal dari persamaan regresi EnB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung nilai prediksi energi tiap bulan memakai EnB, (2) hitung selisih $d_i = E_{\text{aktual}, i} - E_{\text{prediksi}, i}$, (3) jumlahkan secara kumulatif dari bulan ke bulan, dan (4) evaluasi titik belok grafik terhadap tanggal tindakan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tiga bulan pasca perbaikan steam trap menghasilkan deviasi berturut-turut $-45\text{ GJ}$, $-60\text{ GJ}$, dan $-55\text{ GJ}$. Nilai CUSUM berturut-turut adalah $-45$, $-105$, dan $-160\text{ GJ}$ (kemiringan negatif konstan membuktikan penghematan berkelanjutan). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan model EnB dengan $R^2$ yang memadai (lazimnya $> 0{,}75$).</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke perumusan target SMART pada subbab D. Rujukan utama: ISO 50001 (ISO, 2018, EnB &amp; EnPI); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim keberhasilan proyek hanya dengan membandingkan satu bulan setelah perbaikan tanpa normalisasi beban.</p>
  </details>

  <details>
  <summary><h3>D. Penetapan Target Efisiensi SMART dan Peta Jalan Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan celah benchmark ke sasaran operasional terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan target peningkatan efisiensi utilitas yang spesifik, terukur, realistis, relevan, dan berbatas waktu pada konteks penetapan target efisiensi smart dan peta jalan tahunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian target menjadi quick wins (0–6 bulan) dan proyek modal (1–3 tahun)</li>
    <li>Penunjukan pemilik target (owner) per subsistem</li>
    <li>Keterkaitan target energi dengan insentif kinerja tim</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target penurunan energi harus dinyatakan baik dalam persen relatif terhadap EnB maupun dalam satuan absolut ($\text{GJ/tahun}$, $\text{MWh/tahun}$, atau $\text{Rp/tahun}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih 3–5 peluang prioritas terbesar, (2) hitung sumber daya, biaya, dan risiko implementasi, (3) tetapkan tonggak pencapaian per kuartal, dan (4) integrasikan ke rencana kerja tahunan ISO 50001:2018.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Target 2027: 'Menurunkan rasio kegagalan steam trap dari $12{,}5\%$ menjadi $\le 5{,}0\%$ pada Q3 2027 melalui survei ultrasonik penuh dan penggantian 18 unit prioritas, menghemat minimal $300\text{ t uap/tahun}$.' <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur bonus SDM secara administratif.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke manajemen perubahan dan evaluasi biaya pada subbab E. Rujukan utama: ISO 50001 (ISO, 2018, EnB &amp; EnPI); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan target abstrak seperti 'menghemat energi sebesar mungkin tahun ini'.</p>
  </details>

  <details>
  <summary><h3>E. Pengendalian Regresi Kinerja (Holding the Gains)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan kembali muncul setelah audit selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan prosedur operasional baku dan pemicu tindakan korektif untuk mempertahankan efisiensi pada konteks pengendalian regresi kinerja (holding the gains).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena kembali ke kebiasaan lama (setpoint creep)</li>
    <li>Pencatatan setpoint baku yang terkunci di ruang kontrol</li>
    <li>Audit internal ringan setiap semester</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian keberlanjutan mengandalkan selisih ambang batas: bila CUSUM berbalik menanjak selama 2 bulan berturut-turut, tindakan korektif otomatis dibuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kunci standar setpoint tekanan/suhu dalam SOP, (2) masukkan inspeksi trap/kebocoran/isolasi ke jadwal CMMS berulang, (3) tinjau ulang tren CUSUM bulanan, dan (4) perbarui pelatihan operator baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tekanan header udara tekan yang berhasil diturunkan ke $6{,}8\text{ bar(g)}$ naik kembali ke $7{,}6\text{ bar(g)}$ dalam $4$ bulan akibat penyesuaian manual operator. Sistem penguncian akses setpoint dan alarm deviasi mencegah pengulangan. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola teknis utilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan keandalan dan pemeliharaan terencana di Bab 14. Rujukan utama: ISO 50001 (ISO, 2018, EnB &amp; EnPI); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbaikan kebocoran sekali jalan akan bertahan selamanya tanpa program rutin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pemeliharaan Preventif, Inspeksi Kondisi, dan Turnaround Utilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemeliharaan aset utilitas agar tetap andal tanpa membebani produksi, termasuk tugas inspeksi berbasis kondisi (CBM) dan koordinasi turnaround pabrik.</p>

  <details>
  <summary><h3>A. Matriks Pemeliharaan Preventif (PM) Enam Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Penjadwalan tugas rutin berdasarkan kekritisan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun kerangka jadwal PM tahunan untuk jaringan steam, udara tekan, air pendingin, chilled water, demin, dan N2 pada konteks matriks pemeliharaan preventif (pm) enam utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tugas harian/mingguan operator (walkdown, drain, cek $\Delta P$)</li>
    <li>Tugas bulanan/kuartalan (kalibrasi sensor, uji alarm, pembersihan strainer)</li>
    <li>Tugas tahunan (survei trap penuh, uji PRV, inspeksi tangki)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kepatuhan jadwal PM: $C_{\text{PM}} = \frac{N_{\text{PM selesai tepat waktu}}}{N_{\text{PM dijadwalkan}}} \times 100\%$ (target praktik terbaik $\ge 90\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftarkan seluruh aset kelas A/B dari Bab 1D, (2) petakan mode kegagalan dominan tiap aset, (3) tentukan frekuensi tugas inspeksi/servis, dan (4) seimbangkan beban kerja teknisi sepanjang tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari $120$ work order PM utilitas kritis yang dijadwalkan pada kuartal IV, $111$ selesai tepat waktu. Maka $C_{\text{PM}} = (111 / 120) \times 100\% = 92{,}5\%$ (memenuhi target $\ge 90\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis Weibull statistik mendalam tingkat komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi PM dengan inspeksi berbasis kondisi (CBM) pada subbab B. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 8.1, 9.1, 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin frekuensi PM seragam dari buku manual tanpa menyesuaikan dengan jam operasi aktual.</p>
  </details>

  <details>
  <summary><h3>B. Penerapan Teknologi CBM: Termografi, Ultrasonik, dan Vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Deteksi dini degradasi utilitas saat sistem tetap beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih teknik CBM yang sesuai untuk mendeteksi cacat isolasi, kebocoran gas, gangguan trap, dan keausan pompa pada konteks penerapan teknologi cbm: termografi, ultrasonik, dan vibrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Termografi inframerah: isolasi panas/dingin, kebocoran katup, cold bridge</li>
    <li>Ultrasonik: steam trap, kebocoran udara tekan dan nitrogen</li>
    <li>Vibrasi &amp; analisis oli: pompa sirkulasi dan blower/kompresor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efektivitas CBM diukur dari jumlah temuan cacat dini (P-F interval) yang berhasil ditangani secara terencana sebelum berkembang menjadi kegagalan fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan rute inspeksi tetap per area, (2) dokumentasikan kondisi dasar (baseline) tiap titik, (3) bandingkan temuan terhadap batas keparahan standar, dan (4) terbitkan work order perbaikan terencana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Rute ultrasonik menemukan $14$ titik bocor udara tekan baru senilai setara $2{,}8\text{ Nm}^3/\text{min}$. Seluruh titik diberi label fisik dan dijadwalkan perbaikan saat jendela pemeliharaan akhir pekan berikutnya. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan spektrum FFT vibrasi tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data CBM ke perencanaan turnaround pada subbab C. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 8.1, 9.1, 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan data termografi tanpa membandingkan beban operasi saat pengambilan gambar.</p>
  </details>

  <details>
  <summary><h3>C. Koordinasi Turnaround (TAR) dan Pengosongan Sistem Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Pengelolaan jendela henti total untuk perbaikan yang tidak dapat dilakukan online.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun rencana penghentian, pengosongan, inspeksi, dan penyalaan kembali jaringan utilitas pada masa turnaround pada konteks koordinasi turnaround (tar) dan pengosongan sistem utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan shut-down aman (cooling down header uap, purging N2)</li>
    <li>Pekerjaan wajib saat TAR: penggantian katup isolasi induk, pembersihan tangki demin</li>
    <li>Urutan start-up bertahap agar utilitas siap sebelum unit proses</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jadwal jalur kritis turnaround, utilitas adalah fasilitas pertama yang tetap hidup hingga akhir (shutdown terakhir) dan pertama yang harus siap sebelum proses mulai (startup pertama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pisahkan pekerjaan yang bisa dilakukan online dari yang wajib TAR, (2) verifikasi kesiapan suku cadang minimal H-60, (3) susun daftar isolasi energi (LOTO), dan (4) lakukan uji kebocoran dan warm-up bertahap sebelum serah terima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jendela TAR 7 hari mengalokasikan hari 1 untuk pendinginan header uap dan pengurasan tangki cooling water, hari 2–5 untuk penggantian 4 katup induk PRV dan perbaikan 22 trap las, serta hari 6–7 untuk uji tekanan, warm-up, dan komisioning utilitas. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen proyek TAR kilang skala penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pengendalian suku cadang kritis pada subbab D. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 8.1, 9.1, 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyediakan pasokan udara instrumen atau N2 cadangan saat sistem utama sedang dibersihkan.</p>
  </details>

  <details>
  <summary><h3>D. Manajemen Suku Cadang Kritis Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketersediaan komponen waktu tunggu panjang (long-lead items).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menetapkan tingkat stok minimum-maksimum suku cadang utilitas berdasarkan kekritisan aset dan waktu pengadaan pada konteks manajemen suku cadang kritis utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar suku cadang wajib: kit perbaikan PRV, steam trap cadangan, elemen filter, sensor O2</li>
    <li>Evaluasi risiko stok mati vs risiko henti produksi</li>
    <li>Penyimpanan yang melindungi elastomer dan diafragma dari penuaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pemesanan ulang (reorder point): $\text{ROP} = (d \times L) + \text{SS}$, dengan $d$ pemakaian rata-rata per bulan, $L$ waktu tunggu pengadaan (bulan), dan $\text{SS}$ stok pengaman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kaitkan suku cadang ke aset kelas A, (2) kumpulkan data waktu tunggu pemasok aktual, (3) hitung ROP dan jumlah pesan ekonomis, dan (4) inspeksi fisik kondisi penyimpanan tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Steam trap termodinamika tipe standar terpakai rata-rata $d = 2\text{ unit/bulan}$ dengan waktu tunggu $L = 2\text{ bulan}$ dan stok pengaman $\text{SS} = 3\text{ unit}$. Maka $\text{ROP} = (2 \times 2) + 3 = 7\text{ unit}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi persediaan multi-gudang korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke keselamatan kerja pemeliharaan utilitas pada subbab E. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 8.1, 9.1, 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan suku cadang karet diafragma PRV di dekat pipa uap panas sehingga mengeras sebelum dipakai.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan Kerja, LOTO, dan Isolasi Fluida Bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian energi berbahaya pada pemeliharaan utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan protokol isolasi energi (Lockout/Tagout) spesifik untuk uap panas, udara tekan, gas bahan bakar, dan nitrogen pada konteks keselamatan kerja, loto, dan isolasi fluida bertekanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko luka bakar termal, ledakan gas, dan asfiksia</li>
    <li>Metode isolasi positif (blind flange / double block and bleed)</li>
    <li>Verifikasi nol energi (zero energy state) sebelum membuka flensa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi energi positif mewajibkan pelepasan tekanan sisa melalui drain/vent terbuka dan pemastian suhu permukaan aman sebelum pembongkaran mekanis dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi seluruh sumber energi (fluida utama, balik, listrik pompa), (2) tutup katup isolasi dan pasang blind/kunci LOTO, (3) buang tekanan dan kondensat lewat drain aman, (4) verifikasi dengan pengukur tekanan lokal nol dan sensor gas aman, dan (5) mulai kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sebelum mengganti gasket pada cabang steam $10\text{ bar(g)}$, teknisi mengunci katup hulu dan hilir, memasang blind flange, membuka bleed valve ke saluran aman, menunggu suhu pipa turun $< 50\ ^\circ\text{C}$, dan memverifikasi manometer menunjukkan $0{,}0\text{ bar(g)}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan regulasi K3 nasional lengkap atau prosedur izin kerja perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis ekonomi dan prioritas investasi pada Bab 15. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 8.1, 9.1, 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hanya satu katup isolasi yang mungkin rembes saat membuka pipa uap atau gas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Evaluasi Tekno-Ekonomi dan Prioritisasi Proyek Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan proposal bisnis untuk peningkatan aset utilitas menggunakan metrik payback sederhana, NPV, dan IRR serta pengurutan portofolio proyek.</p>

  <details>
  <summary><h3>A. Pengumpulan Data Biaya Modal (CAPEX) dan Penghematan (OPEX)</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan estimasi yang jujur dan tahan uji manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merinci seluruh komponen CAPEX dan OPEX untuk proyek peningkatan jaringan utilitas pabrik pada konteks pengumpulan data biaya modal (capex) dan penghematan (opex).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen CAPEX: peralatan, instalasi, instrumentasi, isolasi, komisioning</li>
    <li>Komponen OPEX: penghematan energi, air, kimia, dikurangi biaya perawatan tambahan</li>
    <li>Pemasukan risiko produksi dan biaya penghentian selama pemasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan kas tahunan bersih: $\Delta \text{CF} = S_{\text{energi}} + S_{\text{air/kimia}} + S_{\text{perawatan}} - \Delta C_{\text{operasi}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) minta minimal 2 penawaran vendor yang sebanding, (2) tambahkan biaya instalasi pipa dan isolasi lapangan ($20$–$40\%$ harga barang), (3) hitung penghematan memakai tarif marginal (Bab 12D), dan (4) beri cadangan kontinjensi ($10$–$15\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Proyek isolasi 40 katup/flensa memiliki harga jaket $\text{Rp80 juta}$, biaya pasang $\text{Rp20 juta}$, kontinjensi $\text{Rp10 juta}$ ($\text{CAPEX} = \text{Rp110 juta}$). Penghematan panas tahunan $\text{Rp92 juta/tahun}$ tanpa tambahan biaya operasi. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan pajak korporasi mendalam atau skema pembiayaan utang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada perhitungan metrik kelayakan subbab B. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.5, 6.2); ISO 50001 (ISO, 2018, M&amp;V).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung harga beli peralatan di katalog tanpa memasukkan biaya instalasi dan instrumentasi.</p>
  </details>

  <details>
  <summary><h3>B. Payback Sederhana, NPV, dan IRR Proyek Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Penilaian nilai waktu uang untuk proyek perbaikan menengah-panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung Simple Payback (SPP) dan Net Present Value (NPV) untuk membandingkan proyek efisiensi utilitas pada konteks payback sederhana, npv, dan irr proyek utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan dan batas Simple Payback untuk quick wins</li>
    <li>Penggunaan NPV pada proyek berumur $> 3$ tahun</li>
    <li>Pemilihan tingkat diskonto ($r$) perusahaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SPP} = \frac{\text{CAPEX}}{\Delta \text{CF}}$ ($\text{tahun}$). Untuk umur proyek $n$ tahun dan diskonto $r$: $\text{NPV} = -\text{CAPEX} + \Delta \text{CF} \cdot \frac{1 - (1+r)^{-n}}{r}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan umur teknis aset $n$ dan tingkat diskonto $r$, (2) hitung SPP untuk penyaringan awal, (3) hitung faktor anuitas dan NPV, dan (4) pilih proyek dengan $\text{NPV} > 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Proyek isolasi katup ($\text{CAPEX} = \text{Rp110 juta}$, $\Delta \text{CF} = \text{Rp92 juta/tahun}$, $n = 5$ tahun, $r = 10\%$): $\text{SPP} = 110/92 = 1{,}20\text{ tahun}$. Faktor anuitas $= (1 - 1{,}1^{-5})/0{,}1 = 3{,}7908$. Maka $\text{NPV} = -110 + (92 \times 3{,}7908) = \text{Rp238,75 juta}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi arus kas tahunan seragam tanpa kenaikan tarif energi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis sensitivitas pada subbab C. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.5, 6.2); ISO 50001 (ISO, 2018, M&amp;V).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Simple Payback saja untuk menolak proyek keandalan pipa berumur 15 tahun.</p>
  </details>

  <details>
  <summary><h3>C. Analisis Sensitivitas terhadap Tarif Energi dan Jam Operasi</h3></summary>
  <p><strong>Catatan:</strong> Uji ketahanan keputusan terhadap ketidakpastian masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menguji perubahan NPV dan SPP ketika harga energi atau jam operasi pabrik naik/turun $\pm 20\%$ pada konteks analisis sensitivitas terhadap tarif energi dan jam operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi variabel paling sensitif (tarif gas/listrik, jam operasi, biaya instalasi)</li>
    <li>Pembuatan tabel skenario pesimistis, dasar, dan optimistis</li>
    <li>Titik impas harga energi proyek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan energi berubah proporsional terhadap faktor skenario $k$ ($0{,}8$ untuk pesimistis, $1{,}0$ dasar, $1{,}2$ optimistis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung ulang $\Delta \text{CF}$ untuk variasi harga energi $\pm 20\%$, (2) hitung ulang NPV pada ketiga skenario, (3) evaluasi apakah proyek tetap layak pada kondisi pesimistis, dan (4) sajikan dalam ringkasan risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada proyek isolasi ($\text{CAPEX} = 110$, anuitas $= 3{,}7908$), jika tarif energi turun $20\%$ ($\Delta \text{CF} = 73{,}6$), $\text{NPV} = -110 + 73{,}6 \times 3{,}7908 = \text{Rp169,00 juta}$ (masih positif). Jika naik $20\%$ ($\Delta \text{CF} = 110{,}4$), $\text{NPV} = \text{Rp308,50 juta}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis skenario satu variabel (one-way sensitivity); bukan simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pengurutan portofolio proyek di subbab D. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.5, 6.2); ISO 50001 (ISO, 2018, M&amp;V).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan satu angka penghematan tunggal yang terlalu optimistis tanpa uji penurunan beban pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Kurva Pengurangan Biaya Marginal dan Prioritisasi Portofolio</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan antrean implementasi berdasarkan dampak biaya dan kemudahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memeringkat beberapa usulan proyek utilitas memakai rasio NPV/CAPEX dan kemudahan eksekusi pada konteks kurva pengurangan biaya marginal dan prioritisasi portofolio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks dampak finansial vs kompleksitas operasional</li>
    <li>Tahapan implementasi: tanpa biaya, biaya rendah, modal besar</li>
    <li>Menghindari double counting penghematan antar-proyek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks profitabilitas: $\text{PI} = \frac{\text{NPV} + \text{CAPEX}}{\text{CAPEX}} = 1 + \frac{\text{NPV}}{\text{CAPEX}}$. Proyek dengan $\text{PI}$ tertinggi dan risiko rendah diprioritaskan lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kelompokkan proyek independen vs saling memengaruhi, (2) koreksi penghematan bila dua proyek berada pada utilitas yang sama (misal perbaikan bocor udara sebelum ukuran kompresor baru), (3) hitung PI tiap proyek, dan (4) urutkan untuk anggaran tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Proyek A (perbaikan bocor udara, $\text{CAPEX} = 30$, $\text{NPV} = 150$, $\text{PI} = 6{,}0$) dan Proyek B (jaket isolasi, $\text{CAPEX} = 110$, $\text{NPV} = 238{,}75$, $\text{PI} = 3{,}17$) dikerjakan mendahului Proyek C (flash vessel baru, $\text{CAPEX} = 800$, $\text{NPV} = 400$, $\text{PI} = 1{,}50$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan modal kerja terbatas dalam satu tahun anggaran.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke proses pengukuran dan verifikasi (M&amp;V) di subbab E. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.5, 6.2); ISO 50001 (ISO, 2018, M&amp;V).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan penghematan penurunan tekanan header dan perbaikan kebocoran secara penuh tanpa menghitung interaksi pengurangannya.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran dan Verifikasi (M&amp;V) Pasca-Proyek</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian nyata penghematan energi kepada manajemen keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun rencana M&amp;V sederhana untuk membandingkan kinerja sesudah proyek terhadap baseline yang disesuaikan pada konteks pengukuran dan verifikasi (m&amp;v) pasca-proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran sebelum dan sesudah pada batas sistem yang sama</li>
    <li>Penyesuaian perubahan cuaca/volume produksi (routine adjustment)</li>
    <li>Pelaporan varians penghematan aktual vs estimasi proposal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan terverifikasi $= (E_{\text{baseline adjusted}} - E_{\text{aktual pasca proyek}})$ pada periode pengamatan representatif (minimal 1–3 bulan stabil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) catat baseline terukur sebelum eksekusi, (2) pastikan lingkup isolasi/perbaikan telah tuntas $100\%$, (3) ukur parameter pasca-proyek dengan meter yang sama, (4) koreksi perbedaan produksi, dan (5) terbitkan laporan M&amp;V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Estimasi proposal perbaikan trap adalah hemat $336\text{ t uap/tahun}$ ($28\text{ t/bulan}$). Pengukuran 2 bulan pasca-perbaikan yang telah dinormalisasi mencatat penurunan konsumsi $26{,}5\text{ t/bulan}$ ($94{,}6\%$ dari estimasi, terverifikasi berhasil). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada M&amp;V internal pabrik, bukan kontrak EPC/ESCO berstandar IPMVP penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan terintegrasi penuh pada Bab 16. Rujukan utama: ISO 55001 (ISO, 2024, Klausul 4.5, 6.2); ISO 50001 (ISO, 2018, M&amp;V).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyimpan data pembacaan sebelum proyek sehingga klaim penghematan tidak dapat dibuktikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Hitung Terintegrasi Sistem Utilitas Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkaian soal terpadu lintas keenam utilitas untuk menguji penguasaan rumus, konsistensi satuan, dan penarikan keputusan teknis-ekonomis.</p>

  <details>
  <summary><h3>A. Latihan 1: Neraca Gabungan Header Uap, PRV, dan Kondensat</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan terpadu aliran massa dan panas pada dua level tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menuntaskan neraca massa dan energi berantai dari header MP, PRV/desuperheater, hingga pengembalian kondensat pada konteks latihan 1: neraca gabungan header uap, prv, dan kondensat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan $\text{t/h}$ ke $\text{kg/s}$ dan $\text{kW}$</li>
    <li>Perhitungan air injeksi desuperheater</li>
    <li>Evaluasi persentase flash steam dan panas yang kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Neraca PRV: $\dot{m}_w = \dot{m}_1 \frac{h_1 - h_2}{h_2 - h_w}$. Fraksi flash: $f = \frac{h_{f1} - h_{f2}}{h_{fg2}}$. Panas kembali: $Q = \dot{m}_c c_p (T_c - T_m)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung air desuperheater dan total uap LP, (2) hitung massa flash steam yang dilepaskan di tangki atmosferik, (3) hitung sisa kondensat cair yang kembali, dan (4) hitung daya panas yang dihemat terhadap air rias dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Aliran $8\text{ t/h}$ uap $h_1 = 2.790\text{ kJ/kg}$ didinginkan ke $h_2 = 2.730\text{ kJ/kg}$ oleh air $h_w = 430\text{ kJ/kg}$: $\dot{m}_w = 8 \times (60/2.300) = 0{,}209\text{ t/h}$, total keluar $= 8{,}209\text{ t/h}$. Dari $5\text{ t/h}$ kondensat $640\text{ kJ/kg}$ ke $0\text{ bar(g)}$ ($h_f=419, h_{fg}=2.257$), flash $= 9{,}79\%$ ($0{,}490\text{ t/h}$), sisa cair $= 4{,}510\text{ t/h}$ ($1{,}253\text{ kg/s}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan kondisi tunak tanpa rugi panas di dinding PRV.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali konsep Bab 2 dan Bab 4 secara serentak. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai laju alir sebelum PRV untuk menghitung kapasitas kondensat hilir.</p>
  </details>

  <details>
  <summary><h3>B. Latihan 2: Audit Daya Spesifik, Kebocoran, dan Tekanan Udara Tekan</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan beberapa tuas penghematan udara tekan dengan interaksi realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penghematan gabungan perbaikan kebocoran dan penurunan tekanan tanpa double counting pada konteks latihan 2: audit daya spesifik, kebocoran, dan tekanan udara tekan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya spesifik suplai awal ($P_{\text{sp}}$)</li>
    <li>Pengurangan aliran akibat penutupan kebocoran</li>
    <li>Koreksi penurunan tekanan $7\%/\text{bar}$ pada beban sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan benar: hitung daya setelah perbaikan kebocoran lebih dulu ($P_1 = P_0 \cdot \frac{Q_{\text{net}}}{Q_0}$), baru terapkan reduksi tekanan $7\%/\text{bar}$ pada $P_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $P_{\text{sp}}$ awal, (2) kurangi laju kebocoran terukur dari beban total, (3) terapkan penghematan tekanan pada daya tersisa, dan (4) hitung selisih energi tahunan terhadap harga listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Stasiun $210\text{ kW}$ memasok $35\text{ Nm}^3/\text{min}$ pada $8\text{ bar(g)}$ ($P_{\text{sp}} = 6{,}00\text{ kW}/(\text{m}^3/\text{min})$). Kebocoran terukur $7\text{ Nm}^3/\text{min}$ ($20\%$). Setelah kebocoran ditutup, beban menjadi $28\text{ Nm}^3/\text{min}$ ($P_1 = 168\text{ kW}$). Turun tekanan ke $7\text{ bar(g)}$ ($-7\%$) memberi $P_2 = 168 \times 0{,}93 = 156{,}24\text{ kW}$. Total hemat $= 53{,}76\text{ kW}$ (bukan $20\% + 7\% = 27\%$ dari $210$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan linier untuk perbaikan bertahap tanpa perubahan karakteristik motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali konsep Bab 5 dan peringatan double counting Bab 15D. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persentase penghematan secara langsung sehingga hasil penghematan terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Latihan 3: Neraca Air Pendingin (COC) dan Penghematan Air Demin</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan terintegrasi dampak kenaikan siklus konsentrasi dan pemulihan RO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penghematan air baku tahunan dari peningkatan COC cooling tower dan pengalihan air reject RO pada konteks latihan 3: neraca air pendingin (coc) dan penghematan air demin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung evaporasi dari beban panas</li>
    <li>Bandingkan blowdown dan make-up di dua nilai COC</li>
    <li>Evaluasi persentase kebutuhan make-up yang dipenuhi oleh reject RO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$E \approx 0{,}0018 \dot{V} \Delta T$, $B = E / (\text{COC}-1)$, $M = E + B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $E$, (2) hitung $M_1$ pada COC lama dan $M_2$ pada COC baru, (3) hitung penghematan air tahunan, dan (4) bandingkan dengan volume reject RO yang layak digunakan ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Sirkulasi $600\text{ m}^3/\text{h}$, $\Delta T = 7\ ^\circ\text{C}$ memberi $E = 0{,}0018 \times 600 \times 7 = 7{,}56\text{ m}^3/\text{h}$. Pada $\text{COC}=3$, $B=3{,}78$, $M=11{,}34\text{ m}^3/\text{h}$. Pada $\text{COC}=5$, $B=1{,}89$, $M=9{,}45\text{ m}^3/\text{h}$ (hemat $1{,}89\text{ m}^3/\text{h}$ atau $15.120\text{ m}^3/\text{tahun}$ selama $8.000\text{ h}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Kualitas reject RO harus memenuhi batas kesadahan/klorida air rias cooling tower.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji konsep Bab 6 dan Bab 8 dalam satu persoalan. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalihkan seluruh reject RO tanpa memeriksa kandungan silika dan klorida.</p>
  </details>

  <details>
  <summary><h3>D. Latihan 4: Perhitungan Chilled Water Low Delta-T dan Daya Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menilai pengaruh penurunan $\Delta T$ terhadap konsumsi energi pompa distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung kenaikan kebutuhan laju alir dan estimasi daya pompa akibat sindrom delta-T rendah pada konteks latihan 4: perhitungan chilled water low delta-t dan daya pompa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju alir pada $\Delta T$ desain vs aktual</li>
    <li>Evaluasi kenaikan daya berbasis hukum kubik (pendekatan gesekan)</li>
    <li>Identifikasi titik koreksi katup cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{V}_2 / \dot{V}_1 = \Delta T_1 / \Delta T_2$. Untuk sistem dominan rugi gesekan, $P_2 / P_1 \approx (\dot{V}_2 / \dot{V}_1)^3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung laju alir desain dari beban termal, (2) hitung laju alir aktual pada $\Delta T$ merosot, (3) bandingkan rasio daya pompa, dan (4) hitung tambahan biaya listrik per tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Beban $700\text{ kW}$ dengan desain $\Delta T = 5\ ^\circ\text{C}$ ($\dot{V}_1 = 120{,}4\text{ m}^3/\text{h}$, daya pompa $18\text{ kW}$). Saat $\Delta T$ turun ke $4\ ^\circ\text{C}$, $\dot{V}_2 = 150{,}5\text{ m}^3/\text{h}$ (rasio $1{,}25$). Estimasi daya gesekan $= 18 \times 1{,}25^3 = 35{,}16\text{ kW}$ (naik $17{,}16\text{ kW}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada loop tertutup tanpa head statik tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang konsep Bab 7B dan Bab 6E. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan aliran $25\%$ hanya menaikkan daya pompa sebesar $25\%$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan 5: Otonomi Gas N2, Kebocoran Header, dan Kalor Gas Alam</h3></summary>
  <p><strong>Catatan:</strong> Pemecahan kasus singkat bahan bakar dan gas inert pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung volume purging N2, waktu otonomi bahan bakar cair, dan daya termal gas alam dengan satuan baku pada konteks latihan 5: otonomi gas n2, kebocoran header, dan kalor gas alam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dilution purging eksponensial</li>
    <li>Konversi laju alir gas standar ke $\text{MW}_{\text{th}}$</li>
    <li>Korelasi volume kerja tangki bahan bakar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\text{N2}} = V \ln(C_0 / C_t)$; $Q = \dot{V}_N \cdot \text{LHV} / 3.600$ ($\text{MW}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung faktor $n$ dan volume N2, (2) hitung daya termal gas alam pada basis LHV, dan (3) hitung jam cadangan solar dari volume berguna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Tangki $40\text{ m}^3$ dipurge dari $20{,}9\%$ ke $1{,}0\%$ $\text{O}_2$: $n = \ln(20{,}9/1{,}0) = 3{,}040$, perlu $V_{\text{N2}} = 121{,}6\text{ Nm}^3$. Gas alam $900\text{ Nm}^3/\text{h}$ ($\text{LHV} = 35{,}0\text{ MJ/Nm}^3$) menghasilkan $Q = 900 \times 35{,}0 / 3{,}6 = 8.750\text{ kW}$ ($8{,}75\text{ MW}_{\text{th}}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek pencampuran tidak sempurna di sudut mati bejana.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang konsep Bab 9 dan Bab 10 secara ringkas. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai HHV dalam perhitungan daya termal efisiensi ketel yang memakai basis LHV.</p>
  </details>

  <details>
  <summary><h3>F. Latihan 6: Evaluasi Finansial dan Prioritisasi 3 Proyek Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Integrasi hasil perhitungan teknis menjadi rekomendasi investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun peringkat investasi tiga proyek utilitas menggunakan SPP, NPV, dan indeks profitabilitas (PI) pada konteks latihan 6: evaluasi finansial dan prioritisasi 3 proyek utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan anuitas seragam</li>
    <li>Perbandingan proyek modal kecil vs modal besar</li>
    <li>Rekomendasi bertahap sesuai pagu anggaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{PVIFA}(r,n) = \frac{1 - (1+r)^{-n}}{r}$; $\text{NPV} = -\text{CAPEX} + \Delta \text{CF} \cdot \text{PVIFA}$; $\text{PI} = 1 + \text{NPV}/\text{CAPEX}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung PVIFA pada $r, n$ yang sama atau spesifik, (2) hitung SPP, NPV, dan PI tiap proyek, (3) urutkan berdasarkan PI, dan (4) beri catatan risiko operasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $r = 10\%$, $n = 5\text{ tahun}$ ($\text{PVIFA} = 3{,}7908$): Proyek X (bocor N2/udara, CAPEX $40$, CF $35$) $\rightarrow \text{NPV}=92{,}68$, $\text{PI}=3{,}32$; Proyek Y (isolasi, CAPEX $110$, CF $92$) $\rightarrow \text{NPV}=238{,}75$, $\text{PI}=3{,}17$; Proyek Z (flash vessel, CAPEX $500$, CF $210$) $\rightarrow \text{NPV}=296{,}07$, $\text{PI}=1{,}59$. Urutan efisiensi modal: X, Y, Z. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan ketiganya independen satu sama lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keseluruhan alur Bab 15 dan menjadi bekal studi kasus Bab 17. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); ISO 11011 (ISO, 2014); Spirax Sarco (Module 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memilih proyek ber-NPV nominal tertinggi tanpa menimbang efisiensi penggunaan modal (PI).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terpadu Audit Utilitas Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesis seluruh enam utilitas dalam dua konteks pabrik nyata (makanan-minuman dan kimia menengah) lengkap dengan temuan lapangan, prioritas perbaikan, dan dampak finansial.</p>

  <details>
  <summary><h3>A. Profil Fasilitas dan Baseline Enam Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Gambaran umum pabrik manufaktur sebagai objek studi terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan karakteristik produksi, beban utilitas, dan masalah utama dari laporan survei awal pabrik pada konteks profil fasilitas dan baseline enam utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data beban produksi dan jam operasi ($7.800\text{ h/tahun}$)</li>
    <li>Ringkasan baseline steam, udara tekan, cooling/chilled water, demin, N2, dan gas alam</li>
    <li>Identifikasi 3 gejala pemborosan utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pabrik contoh mengonsumsi gas alam $1.500\text{ Nm}^3/\text{h}$ dan listrik utilitas $850\text{ kW}$ untuk keluaran produksi $50.000\text{ t/tahun}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun tabel profil 6 utilitas beserta parameter kerja, (2) hitung total biaya utilitas tahunan, (3) tentukan dua SEU terbesar sebagai fokus audit, dan (4) identifikasi titik ukur yang kurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Total tagihan gas alam dan listrik utilitas mencapai $\text{Rp28,5 miliar/tahun}$. Dua SEU terbesar adalah jaringan uap (pangsa biaya $58\%$) dan udara tekan ($22\%$), sementara cooling/chilled water ($14\%$) dan demin/N2 ($6\%$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Skenario gabungan sintetis berbasis parameter tipikal industri Indonesia.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemetaan temuan lapangan pada subbab B. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); DOE &amp; CAC (2016); ISO 50001 (ISO, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan waktu audit merata ke semua utilitas alih-alih fokus pada pangsa biaya terbesar.</p>
  </details>

  <details>
  <summary><h3>B. Temuan Lapangan Sistem Uap dan Kondensat</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman hasil inspeksi ultrasonik, termografi, dan neraca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menafsirkan temuan lapangan uap (trap gagal, pipa telanjang, kondensat dibuang) ke dalam nilai energi hilang pada konteks temuan lapangan sistem uap dan kondensat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Survei populasi 180 steam trap (19 gagal-buka, 5 gagal-tutup)</li>
    <li>Pemetaan 35 katup/flensa telanjang dan 60 m pipa rusak isolasi</li>
    <li>Kondensat bersih yang masih terbuang ke drain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengembalian kondensat aktual terukur $54\%$ (target $80\%$). Kegagalan trap aktual $= 24/180 = 13{,}3\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kuantifikasi rugi uap tiap kategori temuan, (2) susun peringkat nilai penghematan per lokasi, (3) cek kesiapan titik koneksi flash vessel, dan (4) rangkum biaya perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Temuan utama: 19 trap gagal-buka membuang sekitar $2.100\text{ t uap/tahun}$ ($\text{Rp672 juta}$); isolasi hilang melepaskan panas setara $420\text{ t uap/tahun}$ ($\text{Rp134 juta}$); pemulihan kondensat tambahan $26$ poin persen bernilai $\text{Rp540 juta/tahun}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Memanfaatkan tarif marginal uap $\text{Rp320.000/t}$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke temuan udara tekan dan air di subbab C. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); DOE &amp; CAC (2016); ISO 50001 (ISO, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan penggantian ketel baru sebelum memperbaiki kebocoran distribusi dan trap.</p>
  </details>

  <details>
  <summary><h3>C. Temuan Lapangan Udara Tekan, Air Pendingin, dan Gas Inert</h3></summary>
  <p><strong>Catatan:</strong> Sintesis hasil logging tekanan, uji kebocoran, dan pemantauan COC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merangkum temuan lintas utilitas non-uap dan menghitung interaksi penghematannya pada konteks temuan lapangan udara tekan, air pendingin, dan gas inert.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kebocoran udara tekan akhir pekan ($26\%$ kapasitas)</li>
    <li>Peluang turun tekanan header dari $7{,}8$ ke $6{,}8\text{ bar(g)}$</li>
    <li>Kenaikan COC cooling water dari $2{,}8$ ke $4{,}5$ dan perbaikan bocor N2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya rata-rata stasiun udara tekan $240\text{ kW}$ dengan daya spesifik awal $6{,}85\text{ kW}/(\text{m}^3/\text{min})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung penghematan udara tekan secara berurutan (bocor dulu baru tekanan), (2) hitung penghematan air dari COC, (3) verifikasi temuan kebocoran N2 di jalur purging, dan (4) gabungkan nilainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Perbaikan kebocoran udara tekan dari $26\%$ ke $9\%$ ($-17$ poin persen) menghemat $\sim 40{,}8\text{ kW}$, dilanjutkan turun tekanan $1\text{ bar}$ ($-7\%$ pada sisa $199{,}2\text{ kW}$) menghemat $13{,}9\text{ kW}$ (total $54{,}7\text{ kW}$, sekitar $426.660\text{ kWh/tahun}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi beban rata-rata selama $7.800\text{ h/tahun}$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke rencana implementasi bertahap subbab D. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); DOE &amp; CAC (2016); ISO 50001 (ISO, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan penuh listrik tanpa memeriksa adanya tarif beban puncak.</p>
  </details>

  <details>
  <summary><h3>D. Peta Jalan Perbaikan 24 Bulan dan Dampak Finansial</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan tindakan ke dalam tiga gelombang pelaksanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merancang peta jalan 24 bulan yang menyeimbangkan arus kas penghematan cepat terhadap belanja modal pada konteks peta jalan perbaikan 24 bulan dan dampak finansial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang 1 (Bulan 1–6): quick wins perbaikan bocor, trap, dan setpoint</li>
    <li>Gelombang 2 (Bulan 7–15): isolasi penuh, sub-metering, pemulihan kondensat</li>
    <li>Gelombang 3 (Bulan 16–24): VSD pompa dan pemanfaatan flash steam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendanaan mandiri (self-funding): arus kas penghematan Gelombang 1 digunakan untuk memperkuat persetujuan anggaran Gelombang 2 dan 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun jadwal per kuartal beserta pemilik tugas, (2) tetapkan CAPEX tiap gelombang, (3) pantau pencapaian melalui grafik CUSUM bulanan, dan (4) lakukan tinjauan ulang pada akhir bulan ke-12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Gelombang 1 ($\text{CAPEX} = \text{Rp280 juta}$) menghasilkan penghematan $\text{Rp1,15 miliar/tahun}$ ($\text{SPP} \approx 0{,}24\text{ tahun}$). Arus kas tahun pertama mampu membiayai seluruh kebutuhan Gelombang 2 ($\text{CAPEX} = \text{Rp650 juta}$). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi anggaran indikatif sebelum penawaran rinci kontraktor.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju tata kelola pemantauan pasca-proyek pada subbab E. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); DOE &amp; CAC (2016); ISO 50001 (ISO, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda seluruh quick wins sambil menunggu persetujuan satu proyek modal besar.</p>
  </details>

  <details>
  <summary><h3>E. Pelajaran Kunci dan Evaluasi Risiko Kegagalan Proyek</h3></summary>
  <p><strong>Catatan:</strong> Refleksi teknis dan organisasional dari pelaksanaan audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengidentifikasi hambatan operasional utama selama perbaikan utilitas dan strategi mitigasinya pada konteks pelajaran kunci dan evaluasi risiko kegagalan proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko penolakan operator saat menurunkan tekanan header</li>
    <li>Risiko kualitas data hilang saat sub-meter baru dikomisioning</li>
    <li>Pentingnya dukungan sponsor manajemen puncak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan jangka panjang ditentukan oleh kombinasi perangkat keras yang benar, data yang tepercaya, dan kebiasaan operasional baru yang terkunci dalam SOP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) libatkan operator lapangan sejak survei awal, (2) lakukan uji penurunan tekanan secara bertahap bersama tim produksi, (3) kunci hasil pada audit ISO 50001:2018 internal, dan (4) rayakan capaian penghematan terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat tekanan udara diturunkan bertahap $0{,}2\text{ bar}$ per minggu, hanya 1 mesin pengemas lama yang menunjukkan gangguan regulator karena filter kotor. Setelah filter dibersihkan, seluruh pabrik beroperasi lancar di $6{,}8\text{ bar(g)}$. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aspek rekayasa dan manajemen perubahan utilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke bab penutup tata kelola dan daftar periksa siap pakai pada Bab 18. Rujukan utama: DOE Steam Sourcebook (DOE, 2012); DOE &amp; CAC (2016); ISO 50001 (ISO, 2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah setpoint langsung tanpa mengomunikasikan alasan dan batasan ke operator shift malam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Tata Kelola Berkelanjutan, Digitalisasi, dan Daftar Periksa Audit</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum integrasi sistem utilitas ke dalam tata kelola ISO 55001:2024 dan ISO 50001:2018, kesiapan digitalisasi, serta daftar periksa audit mandiri.</p>

  <details>
  <summary><h3>A. Integrasi Utilitas dalam Sistem Manajemen ISO 55001 &amp; ISO 50001</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keandalan aset dan efisiensi energi dalam satu siklus PDCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan titik temu operasional antara tinjauan manajemen aset (ISO 55001:2024) dan tinjauan energi (ISO 50001:2018) pada konteks integrasi utilitas dalam sistem manajemen iso 55001 &amp; iso 50001.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan struktur harmonisasi (Klausul 4–10)</li>
    <li>Penggabungan data EnPI dengan indikator ketersediaan dan biaya siklus hidup</li>
    <li>Efisiensi audit internal terintegrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu siklus Plan-Do-Check-Act (PDCA) gabungan mencegah konflik keputusan antara penghematan energi jangka pendek dan risiko keandalan aset jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) sejajarkan daftar aset kritis dan daftar SEU, (2) satukan rapat tinjauan manajemen triwulanan, (3) simpan bukti M&amp;V dan riwayat PM dalam satu repositori, dan (4) tinjau ulang SAMP dan EnB setiap tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Perbaikan trap gagal-buka sekaligus dicatat sebagai penurunan risiko keselamatan water hammer (ISO 55001:2024 Klausul 6.1) dan peningkatan kinerja energi header steam (ISO 50001:2018 Klausul 6.3). <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan lengkap persiapan sertifikasi pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemetaan kesiapan digitalisasi pada subbab B. Rujukan utama: ISO 55001 (ISO, 2024); ISO 50001 (ISO, 2018); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan tim keandalan dan tim energi hingga masing-masing membuat daftar prioritas yang bertentangan.</p>
  </details>

  <details>
  <summary><h3>B. Peta Jalan Digitalisasi Utilitas (IIoT dan Otomasi Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Penerapan sensor nirkabel dan peringatan otomatis secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih prioritas digitalisasi utilitas yang memberikan nilai balik nyata tanpa kompleksitas berlebihan pada konteks peta jalan digitalisasi utilitas (iiot dan otomasi sederhana).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: meter utama digital dan logging terpusat</li>
    <li>Tahap 2: pemantauan otomatis trap kritis/tekanan/level</li>
    <li>Tahap 3: deteksi anomali dan optimasi multi-header</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Digitalisasi harus mengikuti kesiapan proses: otomatisasi di atas data sensor yang tidak terkalibrasi hanya akan mempercepat kesalahan keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) audit kestabilan instrumentasi dasar, (2) pasang gateway untuk tag kritis (SEU), (3) terapkan notifikasi otomatis saat deviasi tekanan/$\Delta T$/kebocoran melewati ambang, dan (4) ukur pengurangan jam kerja pencatatan manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pemasangan 8 sensor tekanan nirkabel dan 1 totalizer gas otomatis memangkas waktu pencatatan harian dari $2\text{ jam}$ menjadi laporan instan serta menangkap kejadian tekanan header turun malam hari yang sebelumnya tak tercatat. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan arsitektur keamanan siber OT/SCADA mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan daftar periksa audit mandiri pada subbab C. Rujukan utama: ISO 55001 (ISO, 2024); ISO 50001 (ISO, 2018); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli platform analitik AI mahal sebelum memasang flowmeter dasar di header utama.</p>
  </details>

  <details>
  <summary><h3>C. Daftar Periksa Audit Mandiri Enam Utilitas Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Instrumen evaluasi cepat triwulanan oleh tim internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggunakan daftar periksa 24 butir untuk menilai kondisi kesehatan teknis dan tata kelola enam utilitas pada konteks daftar periksa audit mandiri enam utilitas pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>4 butir pemeriksaan inti per utilitas (steam, udara, cooling, chilled, demin, N2/fuel)</li>
    <li>Skoring sederhana 0–2 per butir (Total 48)</li>
    <li>Penentuan area merah yang perlu tindakan segera</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kematangan utilitas: $M_{\%} = \frac{\text{Skor aktual}}{48} \times 100\%$. Kelas: Baik ($\ge 80\%$), Perlu Perbaikan ($60$–$79\%$), Kritis ($< 60\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) jalankan walkdown bersama tim operasi dan pemeliharaan, (2) beri skor berbasis bukti fisik/data meter, (3) tandai seluruh butir bernilai 0 sebagai prioritas 30 hari, dan (4) ulangi penilaian setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hasil evaluasi mandiri kuartal I mencatat skor $34/48$ ($70{,}8\%$, Perlu Perbaikan). Tiga butir bernilai 0 berada pada survei steam trap, sensor $\Delta P$ filter udara tekan, dan meter air rias loop chilled water. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat saringan awal internal; bukan pengganti audit teknis menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke kesiapan kompetensi tim pada subbab D. Rujukan utama: ISO 55001 (ISO, 2024); ISO 50001 (ISO, 2018); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi skor audit dari ruang rapat tanpa turun memeriksa kondisi pipa di lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Pengembangan Kompetensi Operator dan Teknisi Utilitas</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan keterampilan praktis agar standar kinerja terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan matriks pelatihan inti bagi operator dan teknisi pengelola sistem utilitas pabrik pada konteks pengembangan kompetensi operator dan teknisi utilitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemahaman bacaan P&amp;ID, tabel uap dasar, dan kualitas air</li>
    <li>Pengoperasian detektor ultrasonik dan kamera termal</li>
    <li>Keselamatan isolasi energi LOTO dan penanganan gas inert</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan pengoperasian utilitas meningkat seiring pemerataan keterampilan lintas shift (mengurangi ketergantungan pada satu operator senior).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan keterampilan wajib tiap peran, (2) lakukan penilaian kesenjangan per individu, (3) jalankan pelatihan praktik langsung di lapangan (on-the-job), dan (4) verifikasi lewat simulasi kasus gangguan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Program 6 modul singkat melatih 12 operator dan 6 teknisi selama 2 kuartal sehingga 100% shift mampu melakukan uji beban nol kebocoran udara tekan dan prosedur warm-up header uap dengan aman. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi kompetensi resmi pemerintah (BNSP/Kemnaker).</p>
  <h4>Keterkaitan</h4>
  <p>Menuju rangkuman penutup dan transisi ke buku lanjutan di subbab E. Rujukan utama: ISO 55001 (ISO, 2024); ISO 50001 (ISO, 2018); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melatih manajer energi tanpa membekali operator yang menyetel katup setiap hari.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Penutup dan Jalur Pendalaman ke Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Peta lanjutan setelah pembaca menguasai utilitas sebagai aset pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menentukan rujukan buku lanjutan yang tepat sesuai kebutuhan teknis spesifik setelah menyelesaikan Buku 47 pada konteks ringkasan penutup dan jalur pendalaman ke buku tetangga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkitan termal dan ketel/HRSG $\rightarrow$ Buku 36</li>
    <li>Perancangan penukar panas $\rightarrow$ Buku 42</li>
    <li>Teknologi komponen utilitas per sistem $\rightarrow$ Buku 54–58; kelistrikan $\rightarrow$ Bidang 04</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 47 berfungsi sebagai peta sistem terpadu (utility asset management) yang mengikat enam utilitas ke dalam satu neraca, risiko, dan keputusan ekonomi pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks rujukan saat menemui masalah mendalam: (1) masalah pembakaran/ketel $\rightarrow$ Buku 36; (2) ukuran dan fouling HEX $\rightarrow$ Buku 42; (3) optimasi termal cooling tower/chiller $\rightarrow$ Buku 56; (4) audit rinci udara tekan $\rightarrow$ Buku 55.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika hasil neraca Buku 47 menemukan beban gas alam ketel tinggi meski distribusi steam dan trap sudah prima ($F_r < 5\%$, kondensat $> 80\%$), lanjutkan evaluasi efisiensi ruang bakar dan economizer menggunakan panduan Buku 36. <strong>Latihan:</strong> Ulangi perhitungan dengan perubahan satu variabel kunci sebesar $+15\%$ (atau satu tingkat tekanan/suhu berikutnya), tuliskan seluruh langkah konversi satuan secara eksplisit, lalu simpulkan dampaknya terhadap keputusan operasional aset.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas akhir Buku 47 secara konsisten dengan paragraf pembuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab dan 93 subbab Blueprint Buku 47. Rujukan utama: ISO 55001 (ISO, 2024); ISO 50001 (ISO, 2018); ISO 11011 (ISO, 2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan perancangan detail komponen internal ke dalam dokumen pengelolaan utilitas tingkat pabrik.</p>
  </details>

</details>

<h2>Daftar Pustaka dan Standar Acuan</h2>
<ol>
  <li>ISO. (2024). *ISO 55001:2024 Asset management - Asset management system - Requirements* (2nd ed., July 2024). International Organization for Standardization (ISO/TC 251).</li>
  <li>ISO. (2018). *ISO 50001:2018 Energy management systems - Requirements with guidance for use*. International Organization for Standardization.</li>
  <li>ISO. (2014). *ISO 11011:2014 Compressed air - Energy efficiency - Assessment*. International Organization for Standardization.</li>
  <li>U.S. Department of Energy (DOE), Advanced Manufacturing Office. (2012). *Improving Steam System Performance: A Sourcebook for Industry* (2nd ed., revised; Report No. DOE/GO-102012-3423; DOI: 10.2172/1094887). NREL / DOE EERE.</li>
  <li>U.S. Department of Energy (DOE) &amp; Compressed Air Challenge. (2003–2016). *Improving Compressed Air System Performance: A Sourcebook for Industry* (3rd ed.). DOE EERE Advanced Manufacturing Office.</li>
  <li>Spirax Sarco. *Steam Engineering Tutorials: Condensate Recovery &amp; Layout of Condensate Return Lines* (Module 14.1–14.2). https://www.spiraxsarco.com/learn-about-steam/condensate-recovery/introduction-to-condensate-recovery</li>
</ol>
