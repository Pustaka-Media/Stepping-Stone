<h1>Tenaga dari Langkah: IMEP, Efisiensi Volumetrik, dan Daya Poros Engkol</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Perhitungan kinerja mesin: IMEP (indicated mean effective pressure) — netto dan gross; BP (brake power), FP (friction power), IP (indicated power); efisiensi mekanik dan volumetrik; BSFC (brake specific fuel consumption) dan panas masuk; torsi dan daya terhadap RPM; pengaruh timing dan rasio kompresi terhadap kinerja; hubungan daya dan BMEP (P = BMEP·V_d·N/(60·k), k = 2 untuk mesin 4-langkah dan 1 untuk mesin 2-langkah, satuan dinyatakan pada penulisannya) dan BMEP = η_m · IMEP; persamaan karakteristik mesin; perbandingan siklus ideal ada di Buku 13 (Konversi Energi dan Termofluida). TIDAK membahas geometri slider-crank dan penyeimbangan (milik rumpun Kinematika dan Dinamika Mesin di Konstruksi dan Perancangan Mekanikal), tidak membahas dinamika torsional poros engkol (milik rumpun Getaran Mekanik di Konstruksi dan Perancangan Mekanikal), dan tidak membahas termodinamika siklus penuh (milik rumpun Termodinamika Teknik).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> Heywood, J. B. (2018), <em>Internal Combustion Engine Fundamentals</em> (ed. ke-2), McGraw-Hill Education, ISBN 978-1-260-11610-6; Pulkrabek, W. W. (2014), <em>Engineering Fundamentals of the Internal Combustion Engine</em> (ed. ke-2), Pearson Education, ISBN 978-1-292-02729-6; Ferguson, C. R., &amp; Kirkpatrick, A. T. (2015), <em>Internal Combustion Engines: Applied Thermosciences</em> (ed. ke-3), John Wiley &amp; Sons, ISBN 978-1-118-53331-4; SAE International (2025), <em>SAE J1349: Engine Power Test Code — Spark Ignition and Compression Ignition — As Installed Net Power and Torque Rating</em> (revisi November 2025).</p>

<details>
<summary><h2>Bab 1: Peta Parameter Kinerja dan Arsitektur Pengukuran Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan seluruh rantai konversi energi dari massa udara dan bahan bakar yang terisap ke dalam silinder hingga torsi dan daya poros engkol.</p>

  <details>
  <summary><h3>A. Rantai konversi energi di dalam motor bakar torak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aliran energi dari panas pembakaran ke kerja indikasi dan daya rem pada poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lokasi fisik pengukuran panas masuk, IP, FP, dan BP.</p>
  <h4>Poin bahasan</h4><p>Input energi kimia ($\dot{m}_f Q_{HV}$); rugi kalor dan gas buang; kerja indikasi di ruang bakar (IP); rugi gesek dan aksesori (FP); daya bersih poros engkol (BP).</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan daya mekanik: $\text{IP} = \text{BP} + \text{FP}$ (Heywood, 2018). Satuan SI daya: $\text{kW}$ atau $\text{W}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi batas kontrol volume mesin -> pisahkan kerugian termal (ke pendingin/knalpot) dari kerugian mekanik (gesek/pompa).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin menghasilkan $\text{IP} = 80\,\text{kW}$ dan rugi gesek total $\text{FP} = 14\,\text{kW}$. Daya rem poros engkol adalah $\text{BP} = 80 - 14 = 66\,\text{kW}$. Latihan: hitung efisiensi mekanik $\eta_m = \text{BP}/\text{IP}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termodinamika siklus ideal Otto/Diesel penuh (milik Buku 13). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta dasar bagi Bab 3–8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rugi panas radiator ke dalam rugi gesek mekanik FP.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi parameter ekstensif versus intensif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan besaran yang bergantung pada ukuran mesin (BP, torsi, $\dot{m}_f$) dari besaran yang independen terhadap ukuran (IMEP, BMEP, BSFC, $\eta_v$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan mesin kecil dan besar secara adil memakai parameter ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Besaran ekstensif ($T, P, V_d$) vs intensif ($\text{IMEP}, \text{BMEP}, \text{BSFC}, \text{daya spesifik}$); mengapa produsen menilai kinerja mesin dari BMEP puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi volume langkah: $\text{BMEP} = \frac{P \cdot n_R}{V_d N_s}$ dengan $n_R = 2$ (4-langkah) dan $1$ (2-langkah), $N_s$ dalam $\text{rev/s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah perbandingan antar-mesin melibatkan kapasitas $V_d$ berbeda -> ubah daya/torsi menjadi BMEP atau daya spesifik $\text{kW/L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $1{,}5\,\text{L}$ menghasilkan $75\,\text{kW}$ ($50\,\text{kW/L}$), sementara mesin $3{,}0\,\text{L}$ menghasilkan $120\,\text{kW}$ ($40\,\text{kW/L}$). Secara intensif mesin pertama lebih padat daya. Latihan: sebutkan dua parameter intensif lain yang bebas dari jumlah silinder.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk perbandingan mesin torak resiprokal; turbin gas tidak memakai MEP. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada Bab 4, Bab 5, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan torsi puncak absolut mesin $4{,}0\,\text{L}$ dengan mesin $1{,}6\,\text{L}$ tanpa membaginya dengan $V_d$.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi notasi putaran mesin dan jumlah langkah (k atau n_R)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi faktor pembagi siklus ($k = 2$ untuk 4-langkah, $k = 1$ untuk 2-langkah) dan satuan putaran (rpm vs rev/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tidak keliru faktor 2 atau faktor 60 dalam seluruh perhitungan daya dan BMEP.</p>
  <h4>Poin bahasan</h4><p>Konversi $N\,[\text{rpm}]$ ke $N_s = N/60\,[\text{rev/s}]$ dan $\omega = 2\pi N/60\,[\text{rad/s}]$; arti fisik satu siklus daya per dua putaran engkol (4-langkah).</p>
  <h4>Definisi &amp; notasi</h4><p>$P = \frac{\text{BMEP} \cdot V_d \cdot N}{60 \cdot k}$, dengan $P\,[\text{W}]$, $\text{BMEP}\,[\text{Pa}]$, $V_d\,[\text{m}^3]$, $N\,[\text{rpm}]$, $k=2$ (4-langkah) dan $k=1$ (2-langkah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi seluruh besaran ke satuan SI pokok ($\text{Pa}, \text{m}^3, \text{rpm}$) -> pilih $k$ sesuai tipe siklus -> hitung $P$ dalam Watt lalu bagi $1{.}000$ untuk $\text{kW}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah ($k=2$), $V_d = 0{,}002\,\text{m}^3$ ($2{,}0\,\text{L}$), $\text{BMEP} = 1{,}0\,\text{MPa} = 10^6\,\text{Pa}$, $N = 3{.}000\,\text{rpm}$: $P = (10^6)(0{,}002)(3{.}000)/(60 \times 2) = 50{.}000\,\text{W} = 50\,\text{kW}$. Latihan: hitung ulang jika mesin bekerja 2-langkah ($k=1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mesin rotari Wankel. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus tulang punggung untuk Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $k = 2$ pada mesin 4-langkah sehingga daya dan BMEP meleset dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan pengukuran bersih (net) versus kotor (gross)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih daya rem yang diukur dengan seluruh aksesori terpasang (SAE J1349) terhadap mesin telanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan angka daya katalog berbeda antar-standar uji.</p>
  <h4>Poin bahasan</h4><p>Beban parasitik (alternator, pompa air, kipas, knalpot penuh, filter udara); definisi <em>net power</em> menurut SAE J1349 (revisi 2025).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih khas: $P_{\text{gross}} > P_{\text{net}}$ karena $P_{\text{parasitik}}$ (sering sekitar $5\%$–$12\%$ bergantung konfigurasi aksesori dan kipas pendingin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa standar uji pada lembar spesifikasi mesin -> identifikasi apakah aksesori terpasang saat pengujian -> hindari mencampur data gross dan net.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daya kotor poros engkol $110\,\text{kW}$ dan kerugian aksesori/knalpot $9\,\text{kW}$, daya bersih terpasang sekitar $101\,\text{kW}$ ($-8{,}2\%$). Latihan: daftar tiga aksesori yang dibebankan pada uji SAE J1349.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi daya; rincian prosedur pengujian emisi berada di luar cakupan buku ini. Rujukan: SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan koreksi ambien pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya <em>wheel</em> (dari <em>chassis dynamometer</em>) seolah-olah sama dengan daya poros engkol (<em>brake power</em>).</p>
  </details>

  <details>
  <summary><h3>E. Alat ukur utama dan ketidakpastian pada bangku uji mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan instrumen ukur inti yang menghasilkan data mentah parameter kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan setiap parameter kinerja ke sensor atau alat ukur yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Dinamometer ($T, N$); sensor tekanan silinder piezoelektrik & <em>crank-angle encoder</em> ($p$-$\theta$); <em>flowmeter</em> udara & timbangan/mass flow bahan bakar ($\dot{m}_a, \dot{m}_f$).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sampling sudut engkol umum: $0{,}1^\circ$–$1{,}0^\circ$ CA; resolusi $\Delta \theta$ menentukan akurasi integrasi $\oint p\,dV$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar parameter target -> pasangkan dengan instrumen -> catat laju sampling dan sumber kalibrasi -> periksa koreksi pergeseran nol (<em>pegging</em>) pada sensor piezoelektrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu putaran engkol pada $6{.}000\,\text{rpm}$ ($100\,\text{rev/s}$) memakan waktu $10\,\text{ms}$. Pengambilan data tiap $0{,}5^\circ$ CA membutuhkan laju sampling $720 \times 100 = 72\,\text{kHz}$. Latihan: hitung laju sampling untuk $N = 3{.}000\,\text{rpm}$ pada resolusi $0{,}2^\circ$ CA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan elektronik pengkondisi sinyal sensor. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Mendasari Bab 3 (diagram indikator) dan Bab 7 (dinamometer).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>pegging</em> tekanan referensi pada sensor piezoelektrik sehingga nilai IMEP bergeser drastis.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan buku terhadap rumpun terkait</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan topik Buku 17 dari mekanika slider-crank, getaran torsional, dan siklus ideal penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui buku rujukan lain untuk topik pendukung di luar perhitungan kinerja mesin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fokus: Buku 17 = kinerja & daya poros engkol; Buku 13 = siklus ideal Otto/Diesel; Kinematika Mesin = geometri slider-crank & <em>balancing</em>; Getaran Mekanik = torsional poros engkol; Termodinamika = siklus umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan prasyarat: geometri $V_d$ dipakai sebagai input skalar pada Buku 17, bukan untuk analisis percepatan/gaya inersia batang torak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika persoalan menuntut optimasi beban dinamis bantalan atau resonansi poros, alihkan ke rumpun Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertanyaan 'berapa $\text{BMEP}$ pada $4{.}000\,\text{rpm}$ jika $T = 180\,\text{N}\cdot\text{m}$?' termasuk Buku 17. Pertanyaan 'berapa frekuensi natural torsional poros engkol?' termasuk Getaran Mekanik. Latihan: klasifikasikan tiga soal terkait mesin torak ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Batas tetap mengacu pada deskripsi resmi katalog seri. Rujukan: Heywood (2018); Pulkrabek (2014).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke Bab 2 (geometri volume langkah).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan analisis <em>counterweight</em> poros engkol ke dalam laporan evaluasi efisiensi volumetrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Geometri Volume Langkah, Rasio Kompresi, dan Kecepatan Piston Rata-rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum hubungan geometrik dasar silinder yang wajib diketahui sebagai masukan skalar bagi perhitungan IMEP, BMEP, dan efisiensi volumetrik.</p>

  <details>
  <summary><h3>A. Diameter silinder (bore), langkah (stroke), dan volume langkah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas volume satu silinder dan kapasitas total mesin multi-silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $V_d$ secara akurat dalam $\text{m}^3$ dan liter.</p>
  <h4>Poin bahasan</h4><p>Definisi bore $B$, stroke $S$, titik mati atas (TMA/TDC), titik mati bawah (TMB/BDC), jumlah silinder $n_c$; rasio $S/B$ (<em>undersquare, square, oversquare</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_d = n_c \frac{\pi}{4} B^2 S$, dengan $1\,\text{L} = 10^{-3}\,\text{m}^3$. Rasio langkah-diameter: $R_{SB} = S/B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $B$ dan $S$ dari mm ke meter -> hitung volume satu silinder -> kalikan dengan jumlah silinder $n_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder dengan $B = 86\,\text{mm} = 0{,}086\,\text{m}$ dan $S = 86\,\text{mm} = 0{,}086\,\text{m}$: $V_d = 4 \cdot \frac{\pi}{4}(0{,}086)^2(0{,}086) = 1{,}998\times 10^{-3}\,\text{m}^3 \approx 2{,}00\,\text{L}$ (<em>square engine</em>). Latihan: hitung $V_d$ mesin 3-silinder dengan $B = 73\,\text{mm}, S = 89{,}5\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika percepatan torak atau gaya samping dinding (milik Kinematika Mesin). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Input langsung untuk Bab 4 (IMEP) dan Bab 5 (BMEP).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari silinder dalam rumus $\frac{\pi}{4} B^2 S$ atau lupa mengalikan dengan $n_c$.</p>
  </details>

  <details>
  <summary><h3>B. Volume ruang bakar (clearance volume) dan rasio kompresi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan volume celah $V_c$ dengan rasio kompresi geometrik $r_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung $V_c$ atau $r_c$ secara eksak dari data ukuran mesin.</p>
  <h4>Poin bahasan</h4><p>Definisi $V_c$ saat piston di TMA; volume total maksimum $V_t = V_d + V_c$; rasio kompresi $r_c = (V_d + V_c)/V_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$r_c = 1 + \frac{V_d}{V_c} \Rightarrow V_c = \frac{V_d}{r_c - 1}$ (untuk satu silinder gunakan $V_{d,1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $V_{d,1}$ -> bagi dengan $(r_c - 1)$ untuk memperoleh $V_c$ -> verifikasi $(V_{d,1} + V_c)/V_c = r_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin 1 silinder $V_{d,1} = 500\,\text{cm}^3$ dan $r_c = 10{,}5$: $V_c = 500/(10{,}5 - 1) = 52{,}63\,\text{cm}^3$. Volume total di TMB: $552{,}63\,\text{cm}^3$. Latihan: berapa $r_c$ baru jika volume ruang bakar berkurang $3\,\text{cm}^3$ akibat <em>skimming</em> kepala silinder?</p>
  <h4>Batas Cakupan</h4><p>Rasio kompresi efektif (memperhitungkan sudut penutupan katup masuk IVC) hanya disinggung pada Bab 14. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 10 (gas sisa) dan Bab 14 (pengaruh rasio kompresi).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $V_c = V_d / r_c$ (lupa pengurangan angka 1 di penyebut).</p>
  </details>

  <details>
  <summary><h3>C. Kecepatan piston rata-rata dan batas desain mekanik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kecepatan piston rata-rata $\bar{S}_p$ sebagai indikator beban inersia dan gesekan antar-mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan batas RPM aman dua mesin berbeda langkah memakai $\bar{S}_p$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\bar{S}_p = 2 S N_s$; nilai tipikal mesin mobil penumpang ($10$–$15\,\text{m/s}$), mesin sport/balap ($20$–$25\,\text{m/s}$), dan diesel putaran rendah ($7$–$10\,\text{m/s}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{S}_p = 2 S N_s = \frac{2 S N}{60}$, dengan $S\,[\text{m}]$, $N\,[\text{rpm}]$, dan $\bar{S}_p\,[\text{m/s}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $S$ ke meter -> kalikan $2 S N$ -> bagi $60$ -> bandingkan dengan batas keandalan tipe mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $S = 90\,\text{mm} = 0{,}09\,\text{m}$ berputar $6{.}000\,\text{rpm}$: $\bar{S}_p = 2(0{,}09)(6{.}000)/60 = 18{,}0\,\text{m/s}$. Jika mesin truk $S = 140\,\text{mm}$ memiliki batas $\bar{S}_p = 14\,\text{m/s}$, RPM maksimumnya hanya $14 \times 60 / (2 \times 0{,}14) = 3{.}000\,\text{rpm}$. Latihan: hitung $\bar{S}_p$ mesin $S = 60\,\text{mm}$ pada $12{.}000\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan piston sesaat dan percepatan puncak tidak dibahas di sini (milik Kinematika Mesin). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kontrol utama pada Bab 10 (aliran gas masuk) dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kecepatan piston rata-rata dengan kecepatan linear maksimum torak (yang bernilai sekitar $1{,}57\times$ lebih besar).</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh rasio langkah terhadap diameter (S/B) pada luas permukaan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan geometrik $S/B$ terhadap rasio luas permukaan/volume ($A/V$) ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami trade-off antara kehilangan kalor dinding vs kapasitas bernapas katup pada desain mesin.</p>
  <h4>Poin bahasan</h4><p>Mesin <em>oversquare</em> ($S/B < 1$): bore lebar memberi ruang katup besar & RPM tinggi; <em>undersquare</em> ($S/B > 1$): ruang bakar lebih kompak sehingga rugi panas dinding turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada TMA, luas permukaan silinder kira-kira $2(\frac{\pi}{4} B^2) + \pi B h_c$. Untuk $V_d$ tetap, $S/B$ besar memperkecil rasio $A/V$ pada ruang bakar datar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $S/B$ -> hubungkan dengan ruang katup yang tersedia di kepala silinder -> catat konsekuensi terhadap $\eta_v$ dan $\bar{S}_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua mesin bervolume $V_{d,1} = 500\,\text{cm}^3$: (a) $B=86\,\text{mm}, S=86\,\text{mm}$ ($S/B=1{,}0$); (b) $B=96\,\text{mm}, S=69\,\text{mm}$ ($S/B=0{,}72$). Pada $6{.}000\,\text{rpm}$, $\bar{S}_p$ mesin (b) hanya $13{,}8\,\text{m/s}$ dibanding $17{,}2\,\text{m/s}$ pada mesin (a). Latihan: hitung luas penampang puncak piston kedua mesin.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada perbandingan tren geometrik kinerja. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan efisiensi volumetrik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin <em>undersquare</em> selalu menghasilkan torsi besar semata-mata karena 'lengan engkol panjang' tanpa melihat $V_d$ dan BMEP.</p>
  </details>

  <details>
  <summary><h3>E. Volume silinder sesaat sebagai fungsi sudut engkol (pengantar skalar)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus volume sesaat $V(\theta)$ yang dibutuhkan khusus untuk integrasi numerik diagram $p$-$\theta$ menjadi IMEP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi data sensor tekanan sudut engkol ke sumbu volume $V$.</p>
  <h4>Poin bahasan</h4><p>Rasio panjang batang torak terhadap radius engkol $R = l/a$ (nilai umum $3{,}0$–$4{,}0$); rumus $V(\theta)/V_c$; batas $V(0) = V_c$ dan $V(180^\circ) = V_c + V_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V(\theta) = V_c + \frac{\pi}{4} B^2 \left[l + a - (a\cos\theta + \sqrt{l^2 - a^2\sin^2\theta})\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $B, S$ ($a = S/2$), $l$, dan array $\theta$ -> hitung $V(\theta)$ untuk setiap titik sudut -> gunakan aturan trapesium pada $\sum p_i \Delta V_i$ di Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a = 43\,\text{mm}, l = 145\,\text{mm}$ ($R = 3{,}37$): pada $\theta = 0^\circ$, jarak $l + a - (a + l) = 0$ sehingga $V = V_c$; pada $\theta = 180^\circ$, jarak $2a = S = 86\,\text{mm}$ sehingga $V = V_c + V_d$. Latihan: hitung fraksi langkah yang sudah ditempuh pada $\theta = 90^\circ$ (bukan tepat $0{,}5$!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan gaya dinamis atau penyeimbangan orde-1/orde-2. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk integrasi diagram indikator pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengaproksimasi $V(\theta)$ sebagai gerak harmonik murni ($l \to \infty$) saat mengintegrasikan tekanan puncak dekat TMA.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Diagram Indikator p-V dan Kerja Indikasi Netto versus Gross</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan interpretasi fisik luas kurva tertutup tekanan–volume ($p$-$V$) untuk memisahkan kerja siklus utama (gross) dari rugi pemompaan (pumping).</p>

  <details>
  <summary><h3>A. Arti fisik kerja batas silinder pada diagram p-V tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral $\oint p\,dV$ dengan kerja yang diterima piston selama satu siklus penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan loop searah jarum jam (kerja positif) dari loop berlawanan arah jarum jam (kerja negatif/rugi).</p>
  <h4>Poin bahasan</h4><p>Kompresi ($dV < 0$, kerja diserap); ekspansi/daya ($dV > 0$, kerja dihasilkan); loop daya atas vs loop pemompaan bawah pada mesin 4-langkah; konversi satuan $\text{bar}\cdot\text{L} = 100\,\text{J}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$W_i = \oint p\,dV$ (satuan SI: $\text{J}$). Pada mesin 4-langkah: $W_{i,n} = W_{i,g} + W_p$, di mana $W_p < 0$ untuk mesin <em>naturally aspirated</em> (isap di bawah tekanan buang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas loop utama (kompresi + ekspansi) sebagai $W_{i,g}$ -> hitung luas loop pertukaran gas (buang + isap) sebagai $W_p$ -> jumlahkan aljabarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu silinder menghasilkan kerja ekspansi-kompresi $W_{i,g} = 620\,\text{J}$ dan loop pemompaan bernilai $W_p = -45\,\text{J}$, maka kerja indikasi netto adalah $W_{i,n} = 575\,\text{J}$. Latihan: konversi $W_{i,n}$ menjadi daya indikasi untuk 4-silinder pada $3{.}000\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis termokimia pembakaran tidak dibahas di sini. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber definisi IMEP pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap loop pemompaan selalu bernilai negatif padahal pada mesin <em>turbocharged</em> tertentu tekanan isap dapat melebihi tekanan buang.</p>
  </details>

  <details>
  <summary><h3>B. Diagram tekanan terhadap sudut engkol (p-theta)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak informasi waktu pembakaran dan tekanan puncak dari grafik $p$-$\theta$ sebagai pelengkap $p$-$V$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tekanan puncak $p_{\max}$, lokasi puncak $\theta_{p,\max}$, dan awal pembakaran.</p>
  <h4>Poin bahasan</h4><p>Mengapa area di sekitar TMA sangat rapat pada diagram $p$-$V$ tetapi terbuka lebar pada $p$-$\theta$; kisaran tipikal $\theta_{p,\max}$ ($10^\circ$–$18^\circ$ sesudah TMA untuk torsi optimal); pembacaan <em>motoring curve</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai pembanding tanpa pembakaran (<em>motoring</em>), tekanan puncak terjadi tepat di TMA ($0^\circ$ CA) dengan nilai bergantung $p_{\text{in}} r_c^n$ ($n \approx 1{,}30$–$1{,}35$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tumpuk kurva <em>fired</em> dan kurva <em>motoring</em> -> identifikasi titik deviasi pembakaran -> catat $p_{\max}$ dan $\theta_{p,\max}$ -> transformasikan sumbu $\theta$ ke $V(\theta)$ untuk integrasi kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rasio kompresi $r_c = 10$, tekanan masuk $p_1 = 95\,\text{kPa}$, dan eksponen politropik $n = 1{,}32$: tekanan <em>motoring</em> puncak $\approx 95 \times 10^{1{,}32} = 1{.}985\,\text{kPa} = 19{,}9\,\text{bar}$. Latihan: hitung ulang bila katup <em>throttle</em> menutup setengah sehingga $p_1 = 50\,\text{kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma analisis laju pelepasan kalor (HRR/Wiebe) mendalam. Rujukan: Ferguson & Kirkpatrick (2015), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E ke Bab 13 (pengaruh <em>timing</em>).</p>
  <h4>Kesalahan umum</h4><p>Mencari luas kerja dengan mengintegralkan kurva $p$-$\theta$ secara langsung (salah karena $dV \neq d\theta$).</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan kerja gross dan kerja pumping pada diagram log p - log V</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan skala logaritmik untuk mendeteksi kebocoran, rugi panas dinding, dan kehilangan katup secara visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi garis lurus kompresi dan ekspansi politropik pada grafik log-log.</p>
  <h4>Poin bahasan</h4><p>Transformasi $\log p$ vs $\log V$; kemiringan garis $= -n$ (eksponen politropik); pembesaran area tekanan rendah untuk melihat langkah isap dan buang secara jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses politropik $p V^n = C \Rightarrow \log p = \log C - n \log V$. Nilai $n_c$ kompresi khas: $1{,}30$–$1{,}35$; $n_e$ ekspansi: $1{,}25$–$1{,}32$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil data $p > 0, V > 0$ -> plot $\ln p$ terhadap $\ln V$ -> ukur kemiringan di tengah langkah kompresi dan ekspansi -> periksa deviasi dari garis lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada langkah kompresi $(V_1=500\,\text{cm}^3, p_1=1{,}0\,\text{bar})$ dan $(V_2=100\,\text{cm}^3, p_2=8{,}3\,\text{bar})$, maka $n_c = \ln(8{,}3/1{,}0)/\ln(500/100) = 2{,}116/1{,}609 = 1{,}315$. Latihan: tafsirkan kondisi ketika $n_c$ turun tidak wajar menjadi $1{,}15$ (petunjuk: kebocoran ring piston).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi perpindahan panas Woschni. Rujukan: Heywood (2018), bab 2 & bab 9.</p>
  <h4>Keterkaitan</h4><p>Mendukung kalibrasi sensor <em>pegging</em> di Subbab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eksponen $n$ konstan sama dengan rasio kalor jenis udara $\gamma = 1{,}4$ sepanjang siklus nyata.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi numerik aturan trapesium pada data p-V diskrit</h3></summary>
  <p><strong>Catatan:</strong> Mengimplementasikan perhitungan numerik kerja per siklus dari pasangan titik tekanan-volume berurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerja indikasi dari berkas CSV hasil pengukuran sensor silinder.</p>
  <h4>Poin bahasan</h4><p>Rumus trapesium siklik; pentingnya urutan sudut tertutup $0^\circ \to 720^\circ$; penanganan tanda $\Delta V = V_{i+1} - V_i$ (positif saat ekspansi, negatif saat kompresi).</p>
  <h4>Definisi &amp; notasi</h4><p>$W_i = \sum_{k=1}^{M} \frac{p_k + p_{k+1}}{2}(V_{k+1} - V_k)$, dengan indeks siklik $M+1 \equiv 1$, $p\,[\text{Pa}]$, dan $V\,[\text{m}^3]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan titik dari $\theta = 0^\circ$ ke $720^\circ$ -> pastikan titik pertama dan terakhir tertutup -> hitung tiap elemen $\bar{p}_k \Delta V_k$ -> jumlahkan seluruh elemen untuk $W_{i,n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji dua langkah ideal: ekspansi $V: 1\to 2\,\text{L}$ pada $p$ rata-rata $5\,\text{bar}$ menghasilkan $+500\,\text{J}$; kompresi balik $V: 2\to 1\,\text{L}$ pada $p$ rata-rata $1\,\text{bar}$ menghasilkan $-100\,\text{J}$. Total $W_i = +400\,\text{J}$. Latihan: hitung $W_i$ untuk 4 titik sudut segitiga tertutup sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemulusan sinyal filter Butterworth. Rujukan: Ferguson & Kirkpatrick (2015), bab 2.</p>
  <h4>Keterkaitan</h4><p>Langsung menghasilkan nilai $W_{i,n}$ untuk rumus IMEP di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai mutlak $|V_{k+1} - V_k|$ sehingga kerja kompresi ikut ditambahkan bukan dikurangkan.</p>
  </details>

  <details>
  <summary><h3>E. Sumber galat utama dalam pengukuran diagram indikator</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan pergeseran fasa sudut engkol (<em>TDC phasing error</em>) yang merusak akurasi IMEP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami seberapa besar kesalahan $1^\circ$ sudut TMA dapat mendistorsi nilai IMEP.</p>
  <h4>Poin bahasan</h4><p>Galat <em>TDC phasing</em> ($\Delta \theta = \pm 0{,}5^\circ$–$1^\circ$); <em>thermal shock</em> pada sensor piezoelektrik; kesalahan <em>pegging</em> tekanan absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>Penelitian eksperimental menunjukkan galat <em>TDC phasing</em> sebesar $1^\circ$ CA dapat menimbulkan kesalahan estimasi IMEP sekitar $5\%$ hingga $10\%$ (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji <em>motoring</em> sebelum pengujian beban -> cek apakah kurva tekanan <em>motoring</em> simetris di sekitar TMA (selisih puncak $< 0{,}5^\circ$) -> sesuaikan <em>offset</em> encoder sebelum mengolah data.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $N = 3{.}000\,\text{rpm}$, bila kerja indikasi sesungguhnya $W_{i,n} = 500\,\text{J}$ tetapi <em>offset</em> encoder $1^\circ$ menyebabkan galat $6\%$, maka IMEP terbaca meleset $\pm 0{,}6\,\text{bar}$ pada $\text{IMEP} = 10\,\text{bar}$. Latihan: jelaskan mengapa galat <em>pegging</em> konstan sebesar $+0{,}2\,\text{bar}$ tidak mengubah hasil $\oint p\,dV$ murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma koreksi perangkat lunak khusus produsen instrumen. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebelum definisi IMEP pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi <em>offset</em> TMA ketika memasang ulang <em>crank-angle encoder</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Tekanan Efektif Rata-rata Indikasi (IMEP Gross, Netto, dan Pumping)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan parameter tekanan rata-rata teoritis yang menghasilkan kerja indikasi yang sama jika bekerja konstan sepanjang satu langkah ekspansi.</p>

  <details>
  <summary><h3>A. Definisi IMEP netto dan gross dari kerja per siklus</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan kerja indikasi per silinder terhadap volume langkah $V_{d,1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung $\text{IMEP}_n$ dan $\text{IMEP}_g$ serta menyatakan keduanya dalam $\text{kPa}$ atau $\text{bar}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{IMEP}_n = W_{i,n}/V_{d,1}$ (seluruh 4 langkah) dan $\text{IMEP}_g = W_{i,g}/V_{d,1}$ (khusus langkah kompresi dan ekspansi).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IMEP}_n = \frac{W_{i,n}}{V_{d,1}}$, $\text{IMEP}_g = \frac{W_{i,g}}{V_{d,1}}$. Konversi: $1\,\text{bar} = 10^5\,\text{Pa} = 100\,\text{kPa}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $W_{i,n}$ atau $W_{i,g}$ dalam Joule -> bagi dengan volume langkah satu silinder $V_{d,1}$ dalam $\text{m}^3$ -> bagi $10^5$ untuk satuan $\text{bar}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder $V_{d,1} = 0{,}0005\,\text{m}^3$ ($0{,}5\,\text{L}$) menghasilkan $W_{i,g} = 600\,\text{J}$ dan $W_{i,n} = 550\,\text{J}$. Maka $\text{IMEP}_g = 600/0{,}0005 = 1{.}200\,\text{kPa} = 12{,}0\,\text{bar}$ dan $\text{IMEP}_n = 550/0{,}0005 = 1{.}100\,\text{kPa} = 11{,}0\,\text{bar}$. Latihan: hitung $\text{IMEP}_n$ jika $W_p$ memburuk menjadi $-90\,\text{J}$.</p>
  <h4>Batas Cakupan</h4><p>Bukan tekanan puncak pembakaran ($p_{\max}$). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 langsung ke hubungan $\text{BMEP} = \eta_m \cdot \text{IMEP}$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi kerja 4-silinder dengan volume 1-silinder sehingga nilai IMEP empat kali terlalu besar.</p>
  </details>

  <details>
  <summary><h3>B. Tekanan efektif rata-rata pemompaan (PMEP)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi rugi kerja pertukaran gas isap dan buang dalam satuan tekanan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan pengaruh beban <em>throttle</em> dari kerugian gesek mekanik murni.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{PMEP} = \text{IMEP}_g - \text{IMEP}_n$ (konvensi positif untuk rugi) atau $W_p/V_{d,1}$ (bertanda); efek penutupan <em>throttle</em> pada mesin bensin beban sebagian.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IMEP}_n = \text{IMEP}_g - \text{PMEP}$ (bila PMEP dinyatakan positif sebagai rugi). Pada <em>naturally aspirated</em> WOT: $\text{PMEP} \approx 0{,}3$–$0{,}6\,\text{bar}$; pada beban rendah ter-throttle: bisa mencapai $0{,}6$–$0{,}8\,\text{bar}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih tekanan buang rata-rata dan tekanan masuk rata-rata -> bandingkan dengan $\text{PMEP} = \text{IMEP}_g - \text{IMEP}_n$ -> pantau kenaikan PMEP saat <em>throttle</em> ditutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban rendah, $\text{IMEP}_g = 3{,}2\,\text{bar}$ dan $\text{IMEP}_n = 2{,}5\,\text{bar}$ sehingga $\text{PMEP} = 0{,}7\,\text{bar}$ ($21{,}9\%$ dari kerja gross hilang hanya untuk memompa udara!). Latihan: jelaskan mengapa mesin diesel tanpa <em>throttle</em> memiliki PMEP jauh lebih rendah pada beban sebagian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan manifold saluran gas dinamik penuh. Rujukan: Pulkrabek (2014), bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 (efisiensi volumetrik) dengan rugi parasitik.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan PMEP ke dalam FMEP dua kali saat menghitung efisiensi mekanik dari $\text{IMEP}_n$.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan IMEP gross/netto terhadap efisiensi mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dua konvensi definisi efisiensi mekanik yang sering berbeda di literatur akademik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca selalu memeriksa apakah suatu referensi mendefinisikan $\eta_m$ berbasis $\text{IMEP}_n$ atau $\text{IMEP}_g$.</p>
  <h4>Poin bahasan</h4><p>Konvensi netto (SAE/Heywood): $\eta_{m,n} = \text{BMEP}/\text{IMEP}_n$ (di mana $\text{FMEP}$ hanya gesek + aksesori); konvensi gross: $\eta_{m,g} = \text{BMEP}/\text{IMEP}_g$ (mencakup PMEP).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IMEP}_g = \text{BMEP} + \text{FMEP}_{\text{mek}} + \text{PMEP}$, dan $\text{IMEP}_n = \text{BMEP} + \text{FMEP}_{\text{mek}}$. Selalu berlaku $\eta_{m,n} > \eta_{m,g}$ bila $\text{PMEP} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa label grafik atau rumus di referensi -> pastikan jenis IMEP yang dipakai -> jangan membandingkan $\eta_{m,n}$ mesin A dengan $\eta_{m,g}$ mesin B.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\text{BMEP} = 8{,}0\,\text{bar}$, $\text{FMEP}_{\text{mek}} = 1{,}5\,\text{bar}$, dan $\text{PMEP} = 0{,}5\,\text{bar}$: $\text{IMEP}_n = 9{,}5\,\text{bar}$ memberi $\eta_{m,n} = 8{,}0/9{,}5 = 84{,}2\%$, sementara $\text{IMEP}_g = 10{,}0\,\text{bar}$ memberi $\eta_{m,g} = 8{,}0/10{,}0 = 80{,}0\%$. Latihan: hitung selisih kedua definisi saat beban turun ($\text{BMEP} = 2{,}0\,\text{bar}$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi definisi kinerja. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerancuan perhitungan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih $4\%$ antara dua laporan uji disebabkan oleh kualitas pelumas padahal berbeda konvensi gross vs netto.</p>
  </details>

  <details>
  <summary><h3>D. Variabilitas siklus-ke-siklus (CoV of IMEP)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kestabilan pembakaran antar-siklus berurutan dari simpangan baku IMEP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas kestabilan operasi mesin (seperti batas campuran kurus) dari $\text{CoV}_{\text{IMEP}}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{CoV}_{\text{IMEP}} = (\sigma_{\text{IMEP}}/\overline{\text{IMEP}})\times 100\%$; jumlah siklus sampel ($100$–$300$ siklus); ambang batas kenyamanan berkendara tipikal $< 3\%$–$5\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{CoV}_{\text{IMEP}} = \frac{\sqrt{\frac{1}{N-1}\sum (\text{IMEP}_i - \overline{\text{IMEP}})^2}}{\overline{\text{IMEP}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan minimal $100$ siklus tunak berturut-turut -> hitung IMEP tiap siklus -> hitung rata-rata dan simpangan baku -> evaluasi persentase CoV.</p>
  <h4>Contoh &amp; latihan</h4><p>Rata-rata $\text{IMEP}_n = 6{,}0\,\text{bar}$ dengan simpangan baku $\sigma = 0{,}15\,\text{bar}$ memberi $\text{CoV}_{\text{IMEP}} = (0{,}15/6{,}0)\times 100\% = 2{,}5\%$ (stabil). Jika campuran diperkurus hingga $\sigma = 0{,}48\,\text{bar}$, $\text{CoV} = 8{,}0\%$ (tidak stabil/tersendat). Latihan: sebutkan dua penyebab fisik naiknya CoV pada putaran <em>idle</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia penyalaan nyala api turbulen. Rujukan: Heywood (2018), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi stabilitas <em>timing</em> di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\text{IMEP}$ hanya dari satu siklus tunggal acak pada mesin pembakaran nyata.</p>
  </details>

  <details>
  <summary><h3>E. Rentang nilai tipikal IMEP dan perbandingannya dengan BMEP</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan orde besaran realistis untuk mendeteksi kesalahan satuan pada perhitungan kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung menandai nilai IMEP yang tidak masuk akal (mis. $0{,}1\,\text{bar}$ atau $500\,\text{bar}$).</p>
  <h4>Poin bahasan</h4><p>Nilai tipikal WOT: mesin SI <em>naturally aspirated</em> ($9$–$13\,\text{bar}$); SI <em>turbocharged</em> ($15$–$28\,\text{bar}$); Diesel industri/komersial <em>turbo</em> ($15$–$25\,\text{bar}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai pemeriksaan cepat: $\text{BMEP} = \eta_m \cdot \text{IMEP}_n$ dengan $\eta_m$ tipikal beban penuh $0{,}80$–$0{,}90$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil hitung IMEP/BMEP Anda dengan rentang tipikal sesuai jenis aspirasi mesin -> bila menyimpang orde besaran, periksa ulang faktor $k=2$, $60$, atau konversi $\text{cm}^3$ ke $\text{m}^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perhitungan mesin mobil bensin <em>naturally aspirated</em> menghasilkan $\text{BMEP} = 21\,\text{bar}$, hampir pasti ada faktor $2$ yang terlewat ($k=1$ alih-alih $k=2$), karena nilai sebenarnya $10{,}5\,\text{bar}$. Latihan: periksa kewajaran $\text{BMEP}$ untuk mesin $1{,}8\,\text{L}$ 4-langkah berdaya $100\,\text{kW}$ pada $6{.}000\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai puncak terus berkembang pada mesin <em>downsizing</em> modern bertekanan boost tinggi. Rujukan: Heywood (2018); Ferguson & Kirkpatrick (2015).</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 4 sebelum menuju daya rem poros engkol pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai IMEP dengan tekanan puncak ruang bakar $p_{\max}$ (yang $5$–$8\times$ lebih besar).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Torsi, Daya Rem (BP), Daya Indikasi (IP), dan Persamaan Daya-BMEP</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara lengkap hubungan matematis antara torsi poros engkol, kecepatan putar, daya rem (BP), daya indikasi (IP), dan BMEP dalam satuan SI yang konsisten.</p>

  <details>
  <summary><h3>A. Hubungan torsi, kecepatan sudut, dan daya rem (BP)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus daya poros engkol dari kerja rotasi per satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung BP dari data dinamometer $(T, N)$ tanpa salah faktor konversi.</p>
  <h4>Poin bahasan</h4><p>Definisi torsi $T\,[\text{N}\cdot\text{m}]$; kecepatan sudut $\omega = 2\pi N / 60\,[\text{rad/s}]$; konversi ke $\text{kW}$ dan $\text{hp}$ ($1\,\text{hp} = 745{,}7\,\text{W}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{BP} = T \cdot \omega = \frac{2\pi N T}{60}$ (dalam $\text{W}$). Dalam $\text{kW}$: $\text{BP}\,[\text{kW}] = \frac{T\,[\text{N}\cdot\text{m}] \cdot N\,[\text{rpm}]}{9{.}549{,}3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $T$ dan $N$ -> masukkan ke rumus $\text{BP} = 2\pi N T / 60$ -> bagi $1{.}000$ untuk $\text{kW}$ -> cek ulang urutan besaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin menghasilkan $T = 200\,\text{N}\cdot\text{m}$ pada $N = 4{.}500\,\text{rpm}$: $\text{BP} = 2\pi(4{.}500)(200)/60 = 94{.}248\,\text{W} = 94{,}25\,\text{kW}$ ($\approx 126{,}4\,\text{hp}$). Latihan: hitung torsi yang diperlukan untuk menghasilkan $150\,\text{kW}$ pada $6{.}000\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerugian transmisi atau diferensial. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk Subbab 5C (daya dan BMEP).</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta imperial $5{.}252$ untuk input torsi bersatuan $\text{N}\cdot\text{m}$.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan daya indikasi (IP) dari IMEP dan jumlah silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerja per siklus satu silinder dengan daya indikasi total mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi nilai $\text{IMEP}$ menjadi daya indikasi dalam $\text{kW}$ dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Rumus $\text{IP} = \frac{\text{IMEP} \cdot V_d \cdot N}{60 \cdot k}$; kesetaraan dengan $n_c W_i N / (60 k)$; perbedaan $\text{IP}_n$ dan $\text{IP}_g$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IP} = \frac{\text{IMEP} \cdot V_d \cdot N}{60 \cdot k}$ ($\text{W}$), dengan $\text{IMEP}\,[\text{Pa}]$, $V_d\,[\text{m}^3]$, $N\,[\text{rpm}]$, $k=2$ (4-langkah) dan $1$ (2-langkah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $V_d$ adalah volume total seluruh silinder -> masukkan IMEP dalam Pascal -> pilih $k$ sesuai siklus -> konversi hasil ke $\text{kW}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder 4-langkah ($k=2$), $V_d = 1{,}6\,\text{L} = 0{,}0016\,\text{m}^3$, $\text{IMEP}_n = 10{,}5\,\text{bar} = 1{,}05\times 10^6\,\text{Pa}$, $N = 4{.}000\,\text{rpm}$: $\text{IP}_n = (1{,}05\times 10^6)(0{,}0016)(4{.}000)/(60 \times 2) = 56{.}000\,\text{W} = 56{,}0\,\text{kW}$. Latihan: hitung $\text{IP}_g$ bila $\text{PMEP} = 0{,}45\,\text{bar}$.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan seluruh silinder menghasilkan IMEP identik (ketidakseimbangan antar-silinder dibahas singkat pada Bab 7). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan persamaan $\text{BMEP}$ pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ulang dengan jumlah silinder $n_c$ padahal $V_d$ sudah merupakan volume total mesin.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan daya dan BMEP beserta satuannya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi persamaan utama $P = \text{BMEP} \cdot V_d \cdot N / (60 \cdot k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung BMEP langsung dari data daya atau dari data torsi.</p>
  <h4>Poin bahasan</h4><p>Dua bentuk ekuivalen: dari daya $\text{BMEP} = \frac{60 k \cdot P}{V_d N}$ dan dari torsi $\text{BMEP} = \frac{2\pi k \cdot T}{V_d}$ (independen terhadap RPM!).</p>
  <h4>Definisi &amp; notasi</h4><p>$P = \frac{\text{BMEP}\cdot V_d\cdot N}{60\cdot k}$ dengan $P\,[\text{W}]$, $\text{BMEP}\,[\text{Pa}]$, $V_d\,[\text{m}^3]$, $N\,[\text{rpm}]$, $k=2$ (4-langkah) dan $1$ (2-langkah). Substitusi $P = 2\pi NT/60$ memberi $\text{BMEP} = \frac{2\pi k T}{V_d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jalur termudah: jika torsi $T$ diketahui, langsung pakai $2\pi k T / V_d$ -> jika daya $P$ dan $N$ diketahui, pakai $60 k P / (V_d N)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah ($k=2$), $V_d = 2{,}0\,\text{L} = 0{,}002\,\text{m}^3$, torsi $T = 180\,\text{N}\cdot\text{m}$: $\text{BMEP} = 2\pi(2)(180)/0{,}002 = 1{,}131\times 10^6\,\text{Pa} = 11{,}31\,\text{bar}$. Pada $3{.}000\,\text{rpm}$ dayanya $P = 56{,}55\,\text{kW}$. Latihan: buktikan kedua rumus menghasilkan nilai $\text{BMEP}$ identik.</p>
  <h4>Batas Cakupan</h4><p>Mengacu langsung pada bentuk rumus resmi Batas Cakupan Buku 17. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama ke $\text{BMEP} = \eta_m \cdot \text{IMEP}$ (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira $\text{BMEP}$ meningkat otomatis secara linear saat RPM naik meskipun torsi tetap.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan langsung torsi puncak dengan BMEP puncak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara matematis bahwa kurva torsi dan kurva BMEP terhadap RPM memiliki bentuk identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung membaca kondisi pengisian dan pembakaran terbaik mesin dari lokasi torsi puncak.</p>
  <h4>Poin bahasan</h4><p>Karena $2\pi k / V_d$ konstan untuk mesin tertentu, $\text{BMEP}(N) \propto T(N)$; mengapa daya puncak selalu terjadi pada RPM lebih tinggi daripada torsi puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat daya puncak: $\frac{dP}{dN} = 0 \Rightarrow \frac{d(TN)}{dN} = T + N\frac{dT}{dN} = 0 \Rightarrow \frac{dT}{dN} = -\frac{T}{N} < 0$. Jadi saat daya mencapai maksimum, torsi sedang menurun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari puncak kurva $T(N)$ untuk lokasi $\text{BMEP}_{\max}$ -> lanjutkan ke RPM lebih tinggi hingga $dP/dN = 0$ untuk daya puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin memiliki torsi puncak $250\,\text{N}\cdot\text{m}$ pada $4{.}000\,\text{rpm}$ ($104{,}7\,\text{kW}$). Pada $5{.}500\,\text{rpm}$ torsi turun menjadi $225\,\text{N}\cdot\text{m}$, tetapi daya justru naik menjadi $2\pi(5{.}500)(225)/60 = 129{,}6\,\text{kW}$. Latihan: hitung laju penurunan $dT/dN$ tepat di titik daya puncak $130\,\text{kW}$ pada $5{.}800\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Transmisi dan kurva traksi kendaraan berada di luar cakupan buku ini. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Diperluas menjadi analisis grafik penuh pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin berhenti menambah daya begitu RPM melewati titik torsi puncak.</p>
  </details>

  <details>
  <summary><h3>E. Rangkaian konversi satuan daya dan MEP lintas standar</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel dan contoh konversi cepat antara $\text{kW}, \text{hp}, \text{PS}, \text{bar}, \text{kPa},$ dan $\text{psi}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membaca spesifikasi mesin Eropa, Amerika, dan Jepang tanpa kesalahan konversi.</p>
  <h4>Poin bahasan</h4><p>Faktor eksak: $1\,\text{hp (mekanik)} = 0{,}7457\,\text{kW}$; $1\,\text{PS (metrik)} = 0{,}7355\,\text{kW}$; $1\,\text{bar} = 100\,\text{kPa} = 14{,}504\,\text{psi}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan SI pokok ($\text{W}, \text{Pa}, \text{m}^3, \text{N}\cdot\text{m}$) selama perhitungan; konversikan hanya pada baris keluaran akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satuan asli di samping setiap data -> konversi ke SI -> selesaikan perhitungan -> ubah ke satuan target bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Daya $150\,\text{PS}$ setara $150 \times 0{,}7355 = 110{,}3\,\text{kW}$ atau $110{,}3/0{,}7457 = 147{,}9\,\text{hp}$. Tekanan $\text{BMEP} = 12\,\text{bar}$ setara $1{,}200\,\text{kPa}$ atau $174{,}0\,\text{psi}$. Latihan: konversikan torsi $180\,\text{lbf}\cdot\text{ft}$ ke $\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas daya fiskal/pajak kendaraan bermotor. Rujukan: Heywood (2018), lampiran satuan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi praktis untuk seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $1\,\text{PS}$ dengan $1\,\text{hp}$ mekanik tanpa memeriksa selisih $1{,}4\%$.</p>
  </details>

  <details>
  <summary><h3>F. Contoh terpadu: dari volume langkah ke daya dan BMEP</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus Bab 2–5 dalam satu kasus perhitungan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguasai alur hitung penuh sebelum menambahkan rugi gesek di Bab 6.</p>
  <h4>Poin bahasan</h4><p>Diketahui $B, S, n_c, k, N, T$; hitung $V_d, \bar{S}_p, \text{BP}, \text{BMEP}$, dan daya spesifik $\text{kW/L}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian verifikasi silang: $\text{BMEP}_1 = 60k\,\text{BP}/(V_d N)$ harus sama dengan $\text{BMEP}_2 = 2\pi k T / V_d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan perhitungan bertahap -> cek konsistensi dua jalur BMEP -> evaluasi kewajaran orde besaran terhadap Subbab 4E.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder 4-langkah ($k=2$), $B = 82\,\text{mm}, S = 88\,\text{mm}$: $V_d = 4\cdot\frac{\pi}{4}(0{,}082)^2(0{,}088) = 1{,}859\,\text{L}$. Pada $N = 5{.}000\,\text{rpm}$ dan $T = 165\,\text{N}\cdot\text{m}$: $\bar{S}_p = 14{,}67\,\text{m/s}$, $\text{BP} = 86{,}39\,\text{kW}$ ($46{,}5\,\text{kW/L}$), dan $\text{BMEP} = 11{,}15\,\text{bar}$. Latihan: hitung ulang BMEP dan daya jika torsi naik $15\%$.</p>
  <h4>Batas Cakupan</h4><p>Kasus mengasumsikan kondisi operasi tunak standar. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fondasi untuk Bab 6 (FP & $\eta_m$).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $V_d$ terlalu dini sebelum menghitung $\text{BMEP}$ sehingga timbul selisih antar-jalur rumus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Daya Gesek (FP), FMEP, dan Efisiensi Mekanik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah rugi mekanik antara ruang bakar dan poros engkol (FP dan FMEP) serta hubungannya dengan efisiensi mekanik dan BMEP = η_m · IMEP.</p>

  <details>
  <summary><h3>A. Komponen utama daya gesek (FP) pada motor bakar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sumber kerugian mekanik internal dan beban aksesori pada mesin torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi penyumbang terbesar rugi gesek saat mendesain atau mengevaluasi mesin.</p>
  <h4>Poin bahasan</h4><p>Kelompok piston–ring–silinder ($\sim 40$–$50\%$ gesek mekanik); bantalan poros engkol & batang torak; mekanisme katup (<em>valvetrain</em>); beban pompa oli, pompa air, dan alternator.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FP} = \text{IP} - \text{BP} = P_{\text{gesek,mek}} + P_{\text{pompa}} + P_{\text{aksesori}}$ (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan rugi mekanik -> catat ketergantungan masing-masing terhadap RPM (gesek batas katup besar di RPM rendah; gesek hidrodinamik & pompa naik cepat di RPM tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\text{IP}_n = 75\,\text{kW}$ dan $\text{BP} = 62\,\text{kW}$, maka $\text{FP} = 13\,\text{kW}$. Jika kontribusi piston-ring $45\%$, maka sekitar $5{,}85\,\text{kW}$ terdisipasi pada dinding silinder. Latihan: jelaskan mengapa rugi <em>valvetrain</em> relatif lebih tinggi persentasenya pada putaran <em>idle</em>.</p>
  <h4>Batas Cakupan</h4><p>Kimia aditif pelumas tidak dibahas di sini (milik Tribologi dan Pelumasan). Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan Subbab 6B (FMEP).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kerugian gesek konstan terhadap kecepatan putar RPM.</p>
  </details>

  <details>
  <summary><h3>B. Tekanan efektif rata-rata gesek (FMEP) dan korelasi Chen-Flynn</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan daya gesek terhadap volume langkah menjadi $\text{FMEP}$ untuk pemodelan lintas putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kenaikan FMEP seiring naiknya kecepatan piston rata-rata.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{FMEP} = \text{IMEP} - \text{BMEP}$; bentuk korelasi empiris kuadratik FMEP terhadap $\bar{S}_p$ (tipe Chen-Flynn).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FMEP} = C_0 + C_1 p_{\max} + C_2 \bar{S}_p + C_3 \bar{S}_p^2$ (korelasi konseptual Chen-Flynn; suku $\bar{S}_p$ mewakili geser hidrodinamik, $\bar{S}_p^2$ mewakili rugi turbulen pompa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\bar{S}_p$ dari $S$ dan $N$ -> evaluasi komponen FMEP -> jumlahkan dengan $\text{BMEP}$ untuk memprediksi kebutuhan $\text{IMEP}_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin bensin sederhana dengan korelasi $\text{FMEP}\,[\text{bar}] = 0{,}6 + 0{,}05\,\bar{S}_p + 0{,}003\,\bar{S}_p^2$: pada $\bar{S}_p = 10\,\text{m/s}$, $\text{FMEP} = 0{,}6 + 0{,}5 + 0{,}3 = 1{,}40\,\text{bar}$. Pada $\bar{S}_p = 20\,\text{m/s}$, $\text{FMEP} = 0{,}6 + 1{,}0 + 1{,}2 = 2{,}80\,\text{bar}$. Latihan: hitung $\text{FP}$ (kW) pada kedua kondisi untuk $V_d = 2{,}0\,\text{L}$ 4-langkah ($S=86\,\text{mm}$).</p>
  <h4>Batas Cakupan</h4><p>Koefisien korelasi bervariasi antar-geometri mesin; selalu kalibrasi dari data uji. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada pemodelan kurva torsi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai FMEP konstan dari RPM rendah hingga garis merah (<em>redline</em>).</p>
  </details>

  <details>
  <summary><h3>C. Efisiensi mekanik dan relasi BMEP = eta_m · IMEP</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memaknai hubungan kunci efisiensi mekanik pada berbagai kondisi beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\eta_m$ dan menjelaskan mengapa efisiensi mekanik jatuh tajam pada beban rendah.</p>
  <h4>Poin bahasan</h4><p>Definisi $\eta_m = \text{BP}/\text{IP} = \text{BMEP}/\text{IMEP}$; hubungan $\text{BMEP} = \eta_m \cdot \text{IMEP}$; perilaku batas $\eta_m = 0$ saat <em>idle</em> ($\text{BP} = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_m = \frac{\text{BP}}{\text{IP}_n} = \frac{\text{BMEP}}{\text{IMEP}_n} = 1 - \frac{\text{FMEP}}{\text{IMEP}_n}$, sehingga $\text{BMEP} = \eta_m \cdot \text{IMEP}_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $\text{FMEP}$ dan $\text{IMEP}_n$ -> hitung $\eta_m = 1 - \text{FMEP}/\text{IMEP}_n$ -> periksa penurunan tajam $\eta_m$ saat beban mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban penuh ($\text{IMEP}_n = 10\,\text{bar}, \text{FMEP} = 1{,}5\,\text{bar}$): $\eta_m = 85\%$. Pada beban ringan ($\text{IMEP}_n = 3{,}0\,\text{bar}, \text{FMEP} = 1{,}3\,\text{bar}$): $\eta_m = 1 - 1{,}3/3{,}0 = 56{,}7\%$. Saat <em>idle</em> ($\text{BMEP} = 0$), $\eta_m = 0\%$ karena seluruh kerja habis untuk gesek. Latihan: hitung $\text{IMEP}_n$ saat <em>idle</em> bila $\text{FMEP} = 1{,}0\,\text{bar}$.</p>
  <h4>Batas Cakupan</h4><p>Tetap gunakan konvensi netto atau gross secara konsisten sesuai Subbab 4C. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Inti hubungan kinerja yang tertulis pada Batas Cakupan Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan efisiensi mekanik tetap $85\%$ saat mesin berjalan tanpa beban.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh temperatur oli terhadap FMEP dan FP</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan daya gesek saat mesin dingin (<em>cold start</em>) akibat viskositas oli yang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan efisiensi mekanik dan konsumsi bahan bakar memburuk selama fase pemanasan.</p>
  <h4>Poin bahasan</h4><p>Hubungan viskositas oli dengan rugi geser hidrodinamik; perbandingan FMEP saat dingin ($20\,{}^\circ\text{C}$) vs suhu kerja normal ($90\,{}^\circ\text{C}$); peran <em>warmup</em> dalam siklus uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rezim hidrodinamik, gaya gesek sebanding dengan $\mu(T) \cdot \bar{S}_p$. Ketika temperatur oli naik, $\mu$ turun tajam sehingga $\text{FMEP}$ menurun hingga mencapai suhu stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat temperatur oli masuk dan pendingin pada setiap uji bangku -> jangan membandingkan dua hasil efisiensi mekanik bila suhu oli berbeda jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat start dingin, jika FMEP meningkat dari $1{,}4\,\text{bar}$ menjadi $2{,}8\,\text{bar}$ pada $\text{IMEP}_n = 5{,}0\,\text{bar}$, maka $\eta_m$ anjlok dari $72\%$ ke $44\%$. Latihan: jelaskan efek memilih oli yang terlalu encer melampaui batas desain bantalan.</p>
  <h4>Batas Cakupan</h4><p>Detail reologi oli dan standar API/SAE dibahas di Buku 18 dan Tribologi. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual menuju Buku 18 (<em>Pendingin, Pelumas, dan Temperatur</em>).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pengujian daya puncak saat temperatur oli mesin masih di bawah $60\,{}^\circ\text{C}$.</p>
  </details>

  <details>
  <summary><h3>E. Rekonstruksi daya indikasi dari uji daya rem dan gesek</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengestimasi IP dan $\eta_m$ pada mesin tanpa akses lubang sensor tekanan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memanfaatkan persamaan $\text{IP} = \text{BP} + \text{FP}$ secara operasional bersama data dinamometer.</p>
  <h4>Poin bahasan</h4><p>Penggabungan BP (ukur langsung) + FP (uji <em>motoring</em> atau <em>Willans line</em> / uji Morse) -> estimasi $\text{IP}$ dan $\eta_m$; catatan bias tiap metode FP.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IP}_{\text{est}} = \text{BP} + \text{FP}_{\text{uji}}$ dan $\eta_{m,\text{est}} = \frac{\text{BP}}{\text{BP} + \text{FP}_{\text{uji}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur BP pada kondisi tunak -> ukur FP pada RPM yang sama dengan metode yang tersedia (Bab 7) -> hitung $\eta_m$ -> sertakan catatan batas akurasi metode FP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $3{.}000\,\text{rpm}$, $\text{BP} = 45{,}0\,\text{kW}$ dan uji Morse menghasilkan $\text{FP} = 11{,}2\,\text{kW}$. Maka $\text{IP}_{\text{est}} = 56{,}2\,\text{kW}$ dan $\eta_m = 45{,}0/56{,}2 = 80{,}1\%$. Latihan: evaluasi persentase error $\eta_m$ jika FP sebenarnya $10{,}0\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Metode paling akurat tetap integrasi langsung kurva $p$-$V$ (Bab 3). Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke Bab 7 (dinamometer & metode uji FP).</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode <em>motoring</em> memberikan nilai FP yang 100% identik dengan kondisi pembakaran beban penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengukuran Daya dengan Dinamometer dan Uji Motor-Out / Morse</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prinsip kerja dinamometer penyerap daya, cara mengukur torsi, serta tiga metode klasik pengukuran daya gesek (FP) pada bangku uji.</p>

  <details>
  <summary><h3>A. Prinsip pengukuran torsi pada dinamometer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan gaya pada lengan torsi (<em>load cell</em>) dengan torsi poros engkol terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung torsi dan daya dari pembacaan gaya dan panjang lengan dinamometer.</p>
  <h4>Poin bahasan</h4><p>Dinamometer <em>eddy-current</em>, hidrolik (<em>water brake</em>), dan AC regeneratif; rumus $T = F \cdot r_L$; pentingnya kalibrasi nol <em>load cell</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$T = F \cdot r_L$ ($\text{N}\cdot\text{m}$), dan $\text{BP} = \frac{2\pi N (F r_L)}{60}$ ($\text{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi <em>load cell</em> dengan beban mati standar -> atur titik operasi stabil -> baca gaya $F$ dan putaran $N$ secara serentak -> hitung $T$ dan BP.</p>
  <h4>Contoh &amp; latihan</h4><p>Dinamometer memiliki lengan $r_L = 0{,}50\,\text{m}$, membaca gaya $F = 360\,\text{N}$ pada $N = 4{.}000\,\text{rpm}$. Torsi $T = 360 \times 0{,}50 = 180\,\text{N}\cdot\text{m}$, daya $\text{BP} = 2\pi(4{.}000)(180)/60 = 75{,}40\,\text{kW}$. Latihan: hitung gaya yang terbaca jika daya naik menjadi $90\,\text{kW}$ pada RPM yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan listrik inverter dinamometer AC. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data BP mentah bagi Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor massa lengan tidak seimbang atau gesekan bantalan <em>trunnion</em> saat kalibrasi nol.</p>
  </details>

  <details>
  <summary><h3>B. Uji motoring untuk estimasi daya gesek</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur memutar mesin tanpa pembakaran memakai dinamometer bermotor untuk membaca FP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan uji <em>motoring</em> dan mengenali sumber biasnya terhadap kondisi <em>fired</em>.</p>
  <h4>Poin bahasan</h4><p>Langkah memutus bahan bakar/pengapian lalu memutar mesin di RPM target; daya listrik/torsi yang diperlukan untuk memutar mesin $= \text{FP}_{\text{mot}}$; alasan selisih beban tekanan gas dan suhu dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FP}_{\text{mot}} \approx \frac{2\pi N T_{\text{mot}}}{60}$. Pada <em>motoring</em>, tidak ada tekanan pembakaran puncak sehingga beban bantalan dan ring lebih rendah dibanding <em>fired</em>, tetapi temperatur oli/dinding bisa sedikit berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panaskan mesin hingga suhu kerja -> matikan pasokan bahan bakar -> pertahankan RPM target dengan dinamometer AC -> catat torsi <em>motoring</em> segera sebelum mesin mendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $3{.}000\,\text{rpm}$ sesaat setelah bahan bakar dimatikan, torsi <em>motoring</em> terbaca $T_{\text{mot}} = 32\,\text{N}\cdot\text{m}$, sehingga $\text{FP}_{\text{mot}} = 2\pi(3{.}000)(32)/60 = 10{,}05\,\text{kW}$. Latihan: jelaskan dua alasan mengapa $\text{FP}_{\text{mot}}$ biasanya sedikit lebih rendah daripada $\text{FP}$ sebenarnya saat beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan dinamometer yang mampu bekerja sebagai motor (4-kuadran). Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6E; dibandingkan dengan uji Morse (7C) dan <em>Willans line</em> (7D).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin berputar terlalu lama dalam mode <em>motoring</em> sehingga oli dingin dan nilai FP melonjak.</p>
  </details>

  <details>
  <summary><h3>C. Uji Morse (pemutusan silinder) pada mesin multi-silinder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik klasik mematikan satu silinder bergantian pada kecepatan konstan untuk mengestimasi IP dan FP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengolah data uji Morse untuk mendapatkan $\text{IP}_i$, total $\text{IP}$, dan $\text{FP}$.</p>
  <h4>Poin bahasan</h4><p>Prosedur menjaga $N$ tetap saat silinder ke-$i$ diputus pengapian/injektornya; penurunan daya $= \text{IP}_i$; syarat mesin multi-silinder; risiko kerusakan katalitik jika bahan bakar tetap masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{IP}_i = \text{BP}_{\text{semua}} - \text{BP}_{-i}$, lalu $\text{IP}_{\text{total}} = \sum_{i=1}^{n_c} \text{IP}_i$, dan $\text{FP} = \text{IP}_{\text{total}} - \text{BP}_{\text{semua}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\text{BP}_{\text{semua}}$ pada beban penuh dan RPM tetap -> putus bahan bakar (bukan hanya busi!) satu silinder -> atur beban dinamometer agar RPM kembali persis sama -> catat $\text{BP}_{-i}$ -> ulangi tiap silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder menghasilkan $\text{BP}_{\text{semua}} = 40{,}0\,\text{kW}$. Saat silinder 1–4 diputus bergantian, daya turun menjadi $27{,}5; 27{,}0; 27{,}2; 27{,}3\,\text{kW}$. Maka $\text{IP}_i = 12{,}5; 13{,}0; 12{,}8; 12{,}7\,\text{kW}$, $\text{IP}_{\text{total}} = 51{,}0\,\text{kW}$, $\text{FP} = 11{,}0\,\text{kW}$, dan $\eta_m = 78{,}4\%$. Latihan: identifikasi silinder yang paling lemah jika $\text{BP}_{-3}$ terbaca $31{,}5\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Peringatan keselamatan: memutus busi tanpa memutus injektor dapat merusak <em>catalytic converter</em>. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Bermanfaat juga untuk mendeteksi ketidakseimbangan silinder (Subbab 5B).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyesuaikan ulang beban dinamometer sehingga RPM ikut turun saat satu silinder dimatikan.</p>
  </details>

  <details>
  <summary><h3>D. Metode garis Willans untuk mesin diesel/beban konstan</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrapolasi laju bahan bakar terhadap daya rem hingga $\dot{m}_f = 0$ untuk menaksir daya gesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan regresi garis lurus sederhana pada daerah beban rendah–menengah mesin diesel.</p>
  <h4>Poin bahasan</h4><p>Hubungan linear laju bahan bakar $\dot{m}_f$ terhadap $\text{BP}$ pada RPM tetap; perpotongan sumbu absis negatif bernilai $-\text{FP}$; batas berlakunya hanya sebelum pengayaan beban penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada efisiensi indikasi konstan: $\dot{m}_f = a + b \cdot \text{BP}$. Saat $\dot{m}_f = 0$, $\text{BP} = -a/b = -\text{FP}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil minimal 4–5 titik beban rendah–menengah pada satu RPM -> plot $\dot{m}_f$ (sumbu-y) terhadap BP (sumbu-x) -> tarik garis lurus -> baca titik potong sumbu-x negatif sebagai FP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2{.}000\,\text{rpm}$ diperoleh data: $(\text{BP}=10\,\text{kW}, \dot{m}_f=4{,}0\,\text{kg/h})$ dan $(\text{BP}=30\,\text{kW}, \dot{m}_f=8{,}0\,\text{kg/h})$. Kemiringan $b = 0{,}20\,\text{kg/(kWh)}$ dan $a = 2{,}0\,\text{kg/h}$. Titik potong: $\text{FP} = a/b = 2{,}0/0{,}20 = 10{,}0\,\text{kW}$. Latihan: tafsirkan mengapa kurva Willans melengkung naik tajam saat mendekati beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Terutama akurat pada mesin diesel (tanpa <em>throttle</em>, $\text{PMEP}$ relatif tetap). Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Alternatif non-intrusif terhadap uji Morse (7C) dan <em>motoring</em> (7B).</p>
  <h4>Kesalahan umum</h4><p>Mengikutsertakan titik beban penuh berasap ke dalam garis lurus Willans.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan akurasi dan batas keempat metode penentuan FP</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis kelebihan dan kekurangan metode $p$-$V$ dikurangi BP, <em>motoring</em>, Morse, dan Willans.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode terbaik sesuai ketersediaan instrumen dan tipe mesin.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan 4 metode: kebutuhan sensor, akurasi terhadap FP <em>fired</em>, pengaruh temperatur, dan keterbatasan jenis mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan akurasi umum pada riset: (1) $(\text{IP}_{pV} - \text{BP})$; (2) <em>Willans line</em> (diesel); (3) <em>motoring</em> panas; (4) <em>Morse test</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah sensor tekanan silinder tersedia -> jika tidak, gunakan <em>Willans</em> untuk diesel atau <em>motoring</em>/Morse untuk bensin -> catat estimasi ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penelitian optimasi cincin piston di laboratorium kampus tanpa dinamometer 4-kuadran, uji Morse pada mesin bensin 4-silinder memberi estimasi awal FP yang cukup cepat meskipun memiliki ketidakpastian perubahan aliran gas (mis. bila uji Morse membaca $\text{FP} = 11{,}0\,\text{kW}$ dengan galat $\pm 8\%$, rentangnya $10{,}1$–$11{,}9\,\text{kW}$). Latihan: pilih metode paling tepat untuk menguji mesin diesel genset $50\,\text{kW}$ pada $1{.}500\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model simulasi gesek triboligis detail. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 menuju analisis konsumsi bahan bakar di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil FP dari uji <em>motoring</em> dingin dengan hasil $(\text{IP}_{pV} - \text{BP})$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Konsumsi Bahan Bakar Spesifik (BSFC, ISFC) dan Efisiensi Konversi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan laju alir bahan bakar terhadap keluaran daya rem maupun daya indikasi, serta menurunkan efisiensi konversi termal rem ($\eta_b$) dan indikasi ($\eta_i$).</p>

  <details>
  <summary><h3>A. Definisi BSFC dan ISFC beserta satuan bakunya</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan laju konsumsi bahan bakar yang dinormalisasi terhadap daya keluaran mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung BSFC dan ISFC dalam $\text{g/(kW}\cdot\text{h)}$ dan $\text{g/(kW}\cdot\text{s)}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{BSFC} = \dot{m}_f / \text{BP}$ dan $\text{ISFC} = \dot{m}_f / \text{IP}$; hubungan $\text{ISFC} = \eta_m \cdot \text{BSFC}$; alasan $\text{g/(kW}\cdot\text{h)}$ lazim di industri.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{BSFC} = \frac{\dot{m}_f}{\text{BP}}$. Konversi: $1\,\text{g/(kW}\cdot\text{h)} = \frac{1}{3{,}6\times 10^6}\,\text{kg/J}$. Relasi: $\text{BSFC} = \frac{\text{ISFC}}{\eta_m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi laju bahan bakar ke $\text{g/h}$ (atau $\text{kg/s}$) -> bagi dengan daya rem dalam $\text{kW}$ -> verifikasi orde nilai tipikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin menghasilkan $\text{BP} = 50\,\text{kW}$ dengan laju bahan bakar $\dot{m}_f = 12{,}5\,\text{kg/h} = 12{.}500\,\text{g/h}$: $\text{BSFC} = 12{.}500/50 = 250\,\text{g/(kW}\cdot\text{h)}$. Jika $\eta_m = 80\%$, maka $\text{ISFC} = 0{,}80 \times 250 = 200\,\text{g/(kW}\cdot\text{h)}$. Latihan: hitung $\dot{m}_f$ dalam $\text{L/h}$ jika massa jenis bensin $0{,}74\,\text{kg/L}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar siklus uji berkendara WLTP/EPA kendaraan. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Langsung dihubungkan dengan efisiensi konversi bahan bakar di Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menukar $\text{BSFC}$ dengan $\text{ISFC}$ sehingga $\text{ISFC}$ tampak lebih besar dari $\text{BSFC}$ (padahal selalu $\text{ISFC} < \text{BSFC}$).</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi konversi termal rem (BTE) dan indikasi (ITE)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan BSFC dengan nilai kalor bawah bahan bakar ($Q_{LHV}$) untuk menghitung efisiensi termal nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase energi kimia bahan bakar yang benar-benar berubah menjadi daya poros.</p>
  <h4>Poin bahasan</h4><p>Definisi $\eta_{f,b} = \frac{\text{BP}}{\dot{m}_f Q_{LHV}} = \frac{1}{\text{BSFC} \cdot Q_{LHV}}$; hubungan $\eta_{f,b} = \eta_m \cdot \eta_{f,i}$; pemakaian LHV dibanding HHV.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{f,b} = \frac{3{.}600}{\text{BSFC}\,[\text{g/(kW}\cdot\text{h)}] \cdot Q_{LHV}\,[\text{MJ/kg}]}$ (langsung dalam pecahan desimal; kalikan $100\%$ untuk persen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $Q_{LHV}$ bahan bakar ($\approx 44{,}0\,\text{MJ/kg}$ bensin, $\approx 42{,}5$–$43{,}0\,\text{MJ/kg}$ diesel) -> substitusi ke rumus -> cek satuan saling menghapus.</p>
  <h4>Contoh &amp; latihan</h4><p>Bensin ($Q_{LHV} = 44{,}0\,\text{MJ/kg}$) dengan $\text{BSFC} = 250\,\text{g/(kW}\cdot\text{h)}$: $\eta_{f,b} = 3{.}600 / (250 \times 44{,}0) = 0{,}3273 = 32{,}7\%$. Diesel ($Q_{LHV} = 42{,}5\,\text{MJ/kg}$) dengan $\text{BSFC} = 200\,\text{g/(kW}\cdot\text{h)}$: $\eta_{f,b} = 3{.}600 / (200 \times 42{,}5) = 0{,}4235 = 42{,}4\%$. Latihan: hitung BSFC minimum teoritis jika $\eta_{f,b} = 45\%$ untuk diesel.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kimia pembakaran lengkap (milik Buku 14). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur utama perbandingan mesin pada Bab 14 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai satuan $\text{kJ/kg}$ pada rumus cepat $3{.}600/(\text{BSFC}\cdot Q_{LHV})$ (sehingga efisiensi meleset $1{.}000\times$).</p>
  </details>

  <details>
  <summary><h3>C. Peta kontur BSFC (shell curve) pada bidang RPM vs BMEP</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca peta <em>island</em> BSFC untuk menemukan titik operasi paling hemat mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi 'pulau efisiensi puncak' dan alasan efisiensi turun di tepi peta.</p>
  <h4>Poin bahasan</h4><p>Bentuk kontur melingkar; titik BSFC minimum umumnya di beban menengah-tinggi ($60$–$85\%$ BMEP puncak) dan RPM menengah; penyebab boros di beban rendah (PMEP & $\eta_m$ turun) dan RPM tinggi (gesek & pengayaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada satu rumus tunggal; peta dibentuk dari interpolasi titik uji $(N, \text{BMEP}, \text{BSFC})$ di seluruh selubung operasi mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan garis torsi maksimum sebagai batas atas -> cari kontur BSFC terkecil -> hindari mengoperasikan mesin terus-menerus pada beban $< 20\%$ jika memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin mobil ber-BSFC minimum $230\,\text{g/(kW}\cdot\text{h)}$ pada $2{.}500\,\text{rpm}$ dan $\text{BMEP} = 8{,}0\,\text{bar}$. Saat berjalan pelan di $2{.}000\,\text{rpm}$ dan $\text{BMEP} = 1{,}5\,\text{bar}$, BSFC melonjak ke $420\,\text{g/(kW}\cdot\text{h)}$ (efisiensi turun hampir separuh!). Latihan: jelaskan dua alasan kenaikan BSFC pada $\text{BMEP}$ maksimum di RPM tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Optimasi pemilihan rasio gigi transmisi berada di luar cakupan buku ini. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva daya–torsi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin selalu paling irit saat beroperasi tepat di titik daya puncak.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh nilai kalor bahan bakar alternatif terhadap BSFC</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa BSFC etanol atau LPG tidak boleh dibandingkan mentah-mentah tanpa konversi efisiensi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan bahan bakar berbeda nilai kalor secara adil menggunakan $\eta_{f,b}$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $Q_{LHV}$: bensin ($\sim 44\,\text{MJ/kg}$), etanol E100 ($\sim 26{,}8\,\text{MJ/kg}$), metanol ($\sim 20\,\text{MJ/kg}$); mengapa etanol butuh massa lebih banyak untuk energi sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada efisiensi termal yang sama ($\eta_{f,b,1} = \eta_{f,b,2}$): $\frac{\text{BSFC}_2}{\text{BSFC}_1} = \frac{Q_{LHV,1}}{Q_{LHV,2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung menilai bahan bakar lebih boros dari angka $\text{g/(kW}\cdot\text{h)}$ -> kalikan dengan $Q_{LHV}$ masing-masing untuk mendapatkan konsumsi energi spesifik ($\text{MJ/(kW}\cdot\text{h)}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin berbahan bakar bensin ($Q_{LHV}=44\,\text{MJ/kg}$) mencatat $\text{BSFC} = 250\,\text{g/(kW}\cdot\text{h)}$ ($\eta_{f,b}=32{,}7\%$) dan beralih ke etanol E100 ($Q_{LHV}=26{,}8\,\text{MJ/kg}$) dengan $\text{BSFC} = 395\,\text{g/(kW}\cdot\text{h)}$, efisiensi termalnya justru naik menjadi $3{.}600/(395\times 26{,}8) = 34{,}0\%$! Latihan: hitung BSFC setara bila mesin memakai metanol pada $\eta_{f,b} = 34{,}0\%$.</p>
  <h4>Batas Cakupan</h4><p>Rincian sifat kimia dan oktan bahan bakar dibahas pada Buku 14. Rujukan: Heywood (2018), bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 ke Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mesin etanol kurang efisien semata-mata karena angka BSFC massanya $58\%$ lebih besar dari bensin.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan panas masuk total dengan daya rem dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju panas masuk $\dot{Q}_{\text{in}}$ yang harus dipasok oleh sistem bahan bakar untuk mencapai target BP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang kapasitas injektor dan sistem pasokan bahan bakar dari target daya dan $\eta_{f,b}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\dot{Q}_{\text{in}} = \dot{m}_f Q_{LHV}$; contoh perkiraan aliran bahan bakar total pada beban penuh; margin keamanan injektor (<em>duty cycle</em> $< 85\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{Q}_{\text{in}} = \frac{\text{BP}}{\eta_{f,b}}$ ($\text{kW}$), sehingga $\dot{m}_f = \frac{\text{BP}}{\eta_{f,b} Q_{LHV}}$ ($\text{kg/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan target BP puncak -> pilih estimasi konservatif $\eta_{f,b}$ pada beban penuh (mis. $28$–$32\%$ untuk bensin) -> hitung $\dot{m}_f$ -> bagi jumlah silinder untuk aliran per injektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Target $\text{BP} = 120\,\text{kW}$ pada mesin bensin 4-silinder ($Q_{LHV} = 44\,\text{MJ/kg}$, $\eta_{f,b} = 0{,}30$): $\dot{Q}_{\text{in}} = 400\,\text{kW}$, $\dot{m}_f = 400\,\text{kJ/s} / 44{.}000\,\text{kJ/kg} = 9{,}09\,\text{g/s}$ ($2{,}27\,\text{g/s}$ per silinder). Latihan: hitung kebutuhan $\dot{m}_f$ mesin diesel $120\,\text{kW}$ dengan $\eta_{f,b} = 0{,}40$.</p>
  <h4>Batas Cakupan</h4><p>Sizing hidraulik pompa bahan bakar bertekanan tinggi di luar cakupan bab ini. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis rasio udara–bahan bakar di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $\eta_{f,b}$ puncak di beban menengah untuk menghitung kapasitas injektor daya maksimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Rasio Udara–Bahan Bakar (AFR), Faktor Ekuivalensi, dan Panas Masuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan massa udara terisap dengan laju bahan bakar melalui AFR dan $\lambda/\phi$, sehingga efisiensi volumetrik dapat langsung dikonversi menjadi daya mesin.</p>

  <details>
  <summary><h3>A. Definisi AFR, FAR, dan stoikiometri</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan perbandingan massa udara terhadap bahan bakar pada operasi aktual dan stoikiometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi AFR, FAR, $\phi$, dan $\lambda$ secara bolak-balik tanpa kebingungan.</p>
  <h4>Poin bahasan</h4><p>$\text{AFR} = \dot{m}_a / \dot{m}_f$; $\text{FAR} = \dot{m}_f / \dot{m}_a$; nilai stoikiometri bensin ($\approx 14{,}7:1$) dan diesel ($\approx 14{,}5:1$); rasio ekuivalensi $\phi = \text{AFR}_s / \text{AFR}$ dan $\lambda = 1/\phi$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi = \frac{(\dot{m}_f/\dot{m}_a)_{\text{aktual}}}{(\dot{m}_f/\dot{m}_a)_s} = \frac{\text{AFR}_s}{\text{AFR}}$. Campuran kaya: $\phi > 1$ ($\lambda < 1$); campuran kurus: $\phi < 1$ ($\lambda > 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $\text{AFR}_s$ bahan bakar -> ukur AFR aktual -> hitung $\phi = \text{AFR}_s/\text{AFR}$ dan $\lambda = 1/\phi$ -> klasifikasikan kaya/stoikiometris/kurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bensin ($\text{AFR}_s = 14{,}7$) beroperasi pada $\text{AFR} = 12{,}8$: $\phi = 14{,}7/12{,}8 = 1{,}148$ (kaya $14{,}8\%$), $\lambda = 0{,}871$. Latihan: hitung $\text{AFR}$ diesel ($\text{AFR}_s = 14{,}5$) ketika beroperasi kurus pada $\phi = 0{,}65$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi kimia kesetimbangan gas buang rinci (milik Buku 14). Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan laju udara Bab 10 dengan daya Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi $\phi$ (<em>fuel-air equivalence ratio</em>) dengan $\lambda$ (<em>excess air factor</em>) yang saling berkebalikan.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan fundamental daya rem dengan aliran udara dan efisiensi volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan persamaan BP, $\eta_{f,b}$, FAR, dan $\eta_v$ menjadi satu persamaan utama kinerja mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami secara kuantitatif bahwa mesin torak adalah 'pompa udara' pembakar bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Derivasi $\text{BP} = \frac{\eta_{f,b} \cdot \eta_v \cdot \rho_{a,i} \cdot V_d \cdot N \cdot (\dot{m}_f/\dot{m}_a) \cdot Q_{LHV}}{60 \cdot k}$; tiga tuas utama penambah daya: $\eta_v \rho_{a,i}$, $V_d N$, dan $\eta_{f,b}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{BMEP} = \eta_{f,b} \cdot \eta_v \cdot \rho_{a,i} \cdot \text{FAR} \cdot Q_{LHV}$. Perhatikan bahwa BMEP sebanding lurus dengan kerapatan udara masuk dan efisiensi volumetrik!</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa udara per siklus dari $\eta_v \rho_{a,i} V_d$ -> kalikan FAR untuk massa bahan bakar -> kalikan $Q_{LHV}$ untuk panas masuk -> kalikan $\eta_{f,b}$ untuk daya rem.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bensin ($\rho_{a,i} = 1{,}18\,\text{kg/m}^3, \text{AFR} = 13{,}5, Q_{LHV} = 44{,}0\,\text{MJ/kg}, \eta_v = 0{,}88, \eta_{f,b} = 0{,}30$): $\text{BMEP} = 0{,}30 \times 0{,}88 \times 1{,}18 \times (1/13{,}5) \times 44\times 10^6 = 1{,}016\,\text{MPa} = 10{,}16\,\text{bar}$. Latihan: hitung kenaikan BMEP bila <em>turbocharger</em> menaikkan $\rho_{a,i}$ menjadi $1{,}90\,\text{kg/m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Untuk mesin diesel, daya dibatasi oleh batas asap sebelum seluruh udara terbakar. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Merangkum keterkaitan Bab 5, 8, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menaikkan daya mesin bensin secara drastis hanya dengan menambah bahan bakar tanpa menambah pasokan udara.</p>
  </details>

  <details>
  <summary><h3>C. Kepadatan energi campuran udara-bahan bakar per satuan volume udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan BMEP maksimum berbagai bahan bakar hidrokarbon ternyata hampir seragam pada $\eta_v$ yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa parameter $Q_{LHV}/\text{AFR}_s$ menentukan energi maksimum per liter udara.</p>
  <h4>Poin bahasan</h4><p>Nilai $Q_{LHV} / \text{AFR}_s$ untuk bensin ($44/14{,}7 \approx 2{,}99\,\text{MJ/kg udara}$), diesel ($42{,}5/14{,}5 \approx 2{,}93\,\text{MJ/kg udara}$), dan etanol ($26{,}8/9{,}0 \approx 2{,}98\,\text{MJ/kg udara}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi panas per kg udara pada stoikiometri: $q_a = \frac{Q_{LHV}}{\text{AFR}_s}$ ($\text{MJ/kg udara}$). Nilai ini sangat dekat $\approx 2{,}9$–$3{,}0\,\text{MJ/kg}$ untuk hampir semua bahan bakar cair hidrokarbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $Q_{LHV}$ dengan $\text{AFR}_s$ masing-masing bahan bakar -> bandingkan potensi BMEP teoretis pada massa udara yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski $Q_{LHV}$ etanol ($26{,}8\,\text{MJ/kg}$) jauh di bawah bensin ($44\,\text{MJ/kg}$), kebutuhan udaranya juga kecil ($\text{AFR}_s = 9{,}0$), sehingga $q_a = 26{,}8/9{,}0 = 2{,}98\,\text{MJ/kg udara}$ — hampir identik dengan bensin ($2{,}99\,\text{MJ/kg}$)! Latihan: hitung $q_a$ untuk metana ($Q_{LHV}=50\,\text{MJ/kg}, \text{AFR}_s=17{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Efek pendinginan penguapan bahan bakar terhadap $\eta_v$ dibahas pada Bab 10. Rujukan: Heywood (2018), bab 3.</p>
  <h4>Keterkaitan</h4><p>Memperjelas kembali hasil Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengira etanol menghasilkan tenaga per liter kapasitas mesin $40\%$ lebih kecil dari bensin.</p>
  </details>

  <details>
  <summary><h3>D. Campuran kaya untuk daya puncak vs kurus untuk efisiensi puncak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran nilai $\phi$ optimal ketika sasaran mesin berubah dari torsi maksimum ke hemat bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin bensin memakai $\phi \approx 1{,}05$–$1{,}15$ pada beban penuh tetapi $\phi = 1{,}0$ atau $< 1$ pada jelajah.</p>
  <h4>Poin bahasan</h4><p>Torsi maksimum (<em>rich best torque</em>): memanfaatkan oksigen sisa sepenuhnya dan mempercepat laju nyala; efisiensi maksimum: pembakaran lengkap tanpa bahan bakar terbuang; batasan katalitik tiga arah (<em>three-way catalyst</em>) wajib $\lambda \approx 1{,}0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada campuran kaya ($\phi > 1$), $\eta_{f,b}$ turun karena pembakaran tak sempurna (CO, HC naik), namun $\text{BMEP}$ bisa naik beberapa persen karena pemanfaatan oksigen lebih merata dan efek pendinginan muatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mode operasi (jelajah vs akselerasi penuh) -> evaluasi kompromi antara BSFC dan BMEP terhadap $\phi$ -> perhatikan batas suhu knalpot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada WOT, memperkaya campuran dari $\text{AFR} = 14{,}7$ ke $12{,}8$ ($\phi = 1{,}15$) dapat menaikkan torsi sekitar $3$–$5\%$ sekaligus menurunkan suhu gas buang, tetapi menaikkan BSFC secara signifikan. Latihan: jelaskan mengapa mesin diesel selalu beroperasi pada $\phi < 1$ bahkan saat daya puncak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian emisi NOx/CO rinci. Rujukan: Heywood (2018), bab 9 & bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis optimasi performa pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap campuran sangat kaya ($\text{AFR} = 10:1$) selalu menghasilkan tenaga yang lebih besar.</p>
  </details>

  <details>
  <summary><h3>E. Pendinginan muatan (charge cooling) pada campuran injeksi langsung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan temperatur udara masuk akibat kalor penguapan bahan bakar ($h_{fg}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bonus kerapatan udara masuk ketika bahan bakar diuapkan di saluran atau dalam silinder.</p>
  <h4>Poin bahasan</h4><p>Kalor laten penguapan bensin ($\sim 0{,}35\,\text{MJ/kg}$) vs etanol ($\sim 0{,}84\,\text{MJ/kg}$); penurunan $\Delta T$ teoritis dan dampaknya terhadap $\rho_{a,i}$ serta $\eta_v$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T \approx \frac{\text{FAR} \cdot h_{fg}}{c_{p,a}}$, dengan $c_{p,a} \approx 1{,}005\,\text{kJ/(kg}\cdot\text{K)}$. Untuk gas ideal pada $p$ konstan, $\rho_2/\rho_1 = T_1/T_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\text{FAR} = 1/\text{AFR}$ -> kalikan dengan $h_{fg}$ -> bagi dengan $c_{p,a}$ -> hitung peningkatan massa udara masuk akibat penurunan temperatur absolut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bensin stoikiometris ($\text{FAR} = 1/14{,}7 = 0{,}068$, $h_{fg} = 350\,\text{kJ/kg}$): $\Delta T = 0{,}068 \times 350 / 1{,}005 = 23{,}7\,\text{K}$. Pada etanol ($\text{FAR} = 1/9{,}0 = 0{,}111$, $h_{fg} = 840\,\text{kJ/kg}$): $\Delta T = 92{,}8\,\text{K}$ (pendinginan muatan sangat kuat!). Latihan: hitung rasio kenaikan kerapatan udara jika $T_1 = 310\,\text{K}$ turun sebesar $20\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai aktual bergantung pada fraksi bahan bakar yang menguap dari udara vs dinding panas. Rujukan: Pulkrabek (2014), bab 5.</p>
  <h4>Keterkaitan</h4><p>Transisi mulus ke Bab 10 (Efisiensi Volumetrik).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan temperatur dalam ${}^\circ\text{C}$ saat menghitung rasio kerapatan $T_1 / T_2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Efisiensi Volumetrik dan Mekanisme Penghambat Pengisian Silinder</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan definisi efisiensi volumetrik ($\eta_v$), perbedaan acuan kerapatan udara referensi, serta faktor-faktor fisik yang membatasi massa udara yang masuk setiap siklus.</p>

  <details>
  <summary><h3>A. Definisi efisiensi volumetrik dan pilihan kerapatan referensi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rasio massa udara aktual terisap terhadap kapasitas teoritis volume langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca selalu memeriksa apakah kerapatan referensi memakai udara ambien atau udara di <em>intake manifold</em>.</p>
  <h4>Poin bahasan</h4><p>Definisi $\eta_v = \frac{k \cdot 60 \cdot \dot{m}_a}{\rho_{a,i} \cdot V_d \cdot N}$; perbedaan $\eta_{v,\text{amb}}$ (mencakup efek boost) vs $\eta_{v,\text{man}}$ (murni efektivitas katup & port).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_v = \frac{m_{a,\text{aktual}}}{\rho_{a,i} V_{d,1}} = \frac{60 k \cdot \dot{m}_a}{\rho_{a,i} V_d N}$, dengan $\dot{m}_a\,[\text{kg/s}]$, $\rho_{a,i}\,[\text{kg/m}^3]$, $V_d\,[\text{m}^3]$, $N\,[\text{rpm}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan tegas lokasi sensor $p, T$ referensi $\rho_{a,i}$ -> hitung laju massa udara teoritis $\rho_{a,i} V_d N / (60 k)$ -> bagi $\dot{m}_a$ aktual dengan nilai teoritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah ($k=2$), $V_d = 2{,}0\,\text{L}$, $N = 3{.}000\,\text{rpm}$, $\rho_{a,i} = 1{,}18\,\text{kg/m}^3$. Aliran udara teoritis: $(1{,}18)(0{,}002)(3{.}000)/120 = 0{,}0590\,\text{kg/s}$. Jika terukur $\dot{m}_a = 0{,}0519\,\text{kg/s}$, maka $\eta_v = 0{,}0519/0{,}0590 = 0{,}880$ ($88{,}0\%$). Latihan: hitung $\eta_{v,\text{amb}}$ jika <em>turbocharger</em> menghasilkan $\dot{m}_a = 0{,}090\,\text{kg/s}$ (bisa $> 100\%$!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mesin torak 4-langkah; pada mesin 2-langkah dipakai <em>delivery ratio</em> dan <em>trapping efficiency</em>. Rujukan: Heywood (2018), bab 2 & bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kunci dalam persamaan BMEP di Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan $\eta_{v,\text{amb}} > 100\%$ mesin <em>turbo</em> dengan klaim bahwa ruang bakar mengembang melebihi volume langkah.</p>
  </details>

  <details>
  <summary><h3>B. Rugi tekanan aliran masuk (filter, throttle, port, dan katup)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak penurunan tekanan di sepanjang saluran isap terhadap massa udara terperangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan katup masuk berdiameter besar dan jalur isap halus meningkatkan $\eta_v$.</p>
  <h4>Poin bahasan</h4><p>Rugi tekanan $\Delta p$ di saringan udara, <em>throttle body</em>, <em>runner</em>, dan celah katup (<em>valve curtain area</em>); peranan koefisien debit $C_d$ katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tekanan silinder saat IVC turun menjadi $p_1 = p_{\text{amb}} - \Delta p_{\text{rugi}}$, maka kerapatan gas ikut turun proporsional terhadap $p_1 / p_{\text{amb}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi urutan hambatan dari saluran udara masuk ke silinder -> identifikasi komponen dengan $\Delta p$ terbesar pada laju alir puncak -> ukur efeknya terhadap $\eta_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban penuh di RPM tinggi, jika penurunan tekanan total sistem isap mencapai $12\,\text{kPa}$ dari $101{,}3\,\text{kPa}$, potensi penurunan massa udara masuk mencapai sekitar $12/101{,}3 = 11{,}8\%$ sebelum efek pemanasan atau dinamika gelombang. Latihan: sebutkan dampak penumpukan kotoran di filter udara terhadap $\eta_v$ dan daya puncak.</p>
  <h4>Batas Cakupan</h4><p>Analisis CFD aliran katup tiga dimensi di luar cakupan buku ini. Rujukan: Pulkrabek (2014), bab 5.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan PMEP di Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kerugian tekanan di <em>throttle</em> hanya berpengaruh pada putaran mesin rendah.</p>
  </details>

  <details>
  <summary><h3>C. Pemanasan udara masuk oleh manifold dan dinding silinder panas</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan kerapatan udara akibat perpindahan panas dari dinding panas ke muatan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dampak kenaikan temperatur udara $20$–$40\,{}^\circ\text{C}$ terhadap $\eta_v$.</p>
  <h4>Poin bahasan</h4><p>Sumber panas: <em>intake manifold</em> aluminium, permukaan katup masuk, dinding silinder, dan gas sisa; hubungan $\eta_v \propto T_{\text{amb}} / T_{\text{masuk}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tekanan tetap, $\frac{\eta_{v,2}}{\eta_{v,1}} \approx \frac{T_1}{T_2}$ (temperatur dalam Kelvin). Lebih akurat secara empiris untuk <em>manifold</em> panas: koreksi akar $\sqrt{T_1/T_2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur temperatur di <em>airbox</em> ($T_1$) dan di dekat katup masuk ($T_2$) -> hitung rasio penurunan kerapatan udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara luar masuk pada $T_1 = 25\,{}^\circ\text{C} = 298{,}15\,\text{K}$, lalu memanas di <em>manifold</em> menjadi $T_2 = 55\,{}^\circ\text{C} = 328{,}15\,\text{K}$. Rasio kerapatan turun menjadi $298{,}15/328{,}15 = 0{,}9086$ (kehilangan $\approx 9{,}1\%$ potensi massa udara!). Latihan: hitung manfaat pemasangan <em>intercooler</em> yang menurunkan suhu udara <em>boost</em> dari $110\,{}^\circ\text{C}$ ke $45\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sirip <em>intercooler</em> rinci (milik Perpindahan Kalor). Rujukan: Ferguson & Kirkpatrick (2015), bab 5.</p>
  <h4>Keterkaitan</h4><p>Saling melengkapi dengan efek <em>charge cooling</em> di Subbab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio penurunan efisiensi volumetrik dengan derajat Celsius ($25/55$).</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh gas sisa (residual gas fraction) dan rasio kompresi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gas buang yang tertinggal di volume celah $V_c$ mengurangi ruang bagi udara segar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami efek tekanan balik knalpot (<em>backpressure</em>) dan $r_c$ terhadap efisiensi volumetrik.</p>
  <h4>Poin bahasan</h4><p>Fraksi gas sisa $f_r = m_r / m_{\text{total}}$; pengaruh rasio tekanan buang terhadap isap ($p_e / p_i$); peran <em>valve overlap</em> pada pembilasan (<em>scavenging</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Formula ideal sederhana: $\eta_{v,\text{ideal}} = 1 - \frac{1}{r_c - 1}\left(\frac{p_e}{p_i} - 1\right)$ (untuk pemuaian isentropik sederhana dengan $\gamma \approx 1$ sebagai ilustrasi batas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio tekanan $p_e / p_i$ -> evaluasi ekspansi gas sisa saat piston turun -> jika $p_e > p_i$, gas sisa mengembang terlebih dahulu sebelum udara segar bisa masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $r_c = 10$, bila beban sebagian menurunkan $p_i = 50\,\text{kPa}$ sementara $p_e = 105\,\text{kPa}$ ($p_e/p_i = 2{,}1$), suku pengurang $(2{,}1 - 1)/9 = 0{,}122$ ($-12{,}2\%$ penurunan ruang udara segar!). Latihan: jelaskan efek knalpot tersumbat ($p_e$ naik ke $140\,\text{kPa}$) terhadap $\eta_v$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan 1D gelombang gas knalpot di luar cakupan bab ini. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan Bab 2B ($V_c, r_c$) dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira saat $p_e$ naik sedikit, efeknya hanya pada langkah buang dan tidak mengurangi udara masuk.</p>
  </details>

  <details>
  <summary><h3>E. Efek aliran balik (backflow) dan waktu penutupan katup masuk (IVC)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan katup masuk selalu ditutup melewati TMB (<em>after bottom dead center</em>, ABDC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami trade-off pemilihan sudut IVC antara torsi putaran rendah dan daya putaran tinggi.</p>
  <h4>Poin bahasan</h4><p>Inersia kolom udara masuk (<em>ram effect</em>) pada RPM tinggi; penutupan IVC lambat ($40^\circ$–$70^\circ$ ABDC); kebocoran balik (<em>backflow</em>) ke <em>manifold</em> pada RPM rendah ketika inersia lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sudut IVC terlalu cepat, pengisian berhenti sebelum silinder penuh di RPM tinggi. Jika terlalu lambat, udara terdorong balik ke <em>manifold</em> saat awal langkah kompresi di RPM rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kecepatan piston rata-rata dengan waktu buka katup -> amati apakah mesin dilengkapi <em>variable valve timing</em> (VVT) untuk menggeser IVC sesuai RPM.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin balap dengan IVC $70^\circ$ ABDC mencapai $\eta_v > 95\%$ pada $8{.}000\,\text{rpm}$, tetapi torsi anjlok di $2{.}000\,\text{rpm}$ akibat <em>backflow</em>. Sebaliknya mesin ekonomi memakai IVC $35^\circ$ ABDC atau VVT yang memajukan IVC di putaran rendah (mis. menaikkan $\eta_v$ di $2{.}000\,\text{rpm}$ dari $0{,}72$ ke $0{,}84$ memberi potensi kenaikan torsi $+16{,}7\%$). Latihan: jelaskan prinsip dasar siklus Atkinson/Miller berbasis IVC sangat lambat.</p>
  <h4>Batas Cakupan</h4><p>Mekanika aktuator hidrolik VVT tidak dibahas secara detail. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke Bab 11 (pengaruh RPM pada $\eta_v$).</p>
  <h4>Kesalahan umum</h4><p>Mengira penutupan katup masuk paling optimal secara mekanis selalu tepat di $0^\circ$ TMB.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengaruh Kecepatan Mesin (RPM) dan Efek Gas Dinamik pada Efisiensi Volumetrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah bentuk melengkung kurva efisiensi volumetrik terhadap RPM serta peran resonansi akustik dan inersia kolom udara di saluran isap.</p>

  <details>
  <summary><h3>A. Bentuk karakteristik kurva efisiensi volumetrik terhadap RPM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab $\eta_v$ rendah di RPM sangat rendah, memuncak di RPM menengah-tinggi, lalu turun di garis merah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan hubungan bentuk kurva $\eta_v(N)$ dengan bentuk kurva torsi mesin.</p>
  <h4>Poin bahasan</h4><p>Area RPM rendah: <em>backflow</em> lewat katup masuk terlambat + pemanasan dinding lama; area puncak: resonansi & <em>ram effect</em> selaras dengan IVC; area RPM tinggi: pencekikan aliran (<em>choking</em>) & rugi gesek $\Delta p \propto V^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva $\eta_v(N)$ umumnya berbentuk parabola terbuka ke bawah, dengan puncak tipikal $85$–$95\%$ pada mesin <em>naturally aspirated</em> modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tiga zona kecepatan pada kurva uji -> kaitkan puncak $\eta_v$ dengan lokasi torsi puncak -> diagnosis penyebab penurunan cepat di zona tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder mencatat $\eta_v = 0{,}74$ ($1{.}500\,\text{rpm}$), puncak $0{,}92$ ($4{.}200\,\text{rpm}$), dan $0{,}81$ ($6{.}500\,\text{rpm}$). Karena $\text{BMEP} \propto \eta_v \eta_{f,b} \eta_m$, torsi puncak terjadi dekat $4{.}200\,\text{rpm}$. Latihan: jelaskan mengapa torsi turun lebih curam dibanding $\eta_v$ di atas $5{.}500\,\text{rpm}$ (petunjuk: $\text{FMEP}$ naik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan profil <em>camshaft</em> secara kinematik. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10E dan mengantar ke Bab 12 (kurva torsi–daya).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin selalu menghisap volume udara lebih banyak per siklus seiring naiknya RPM.</p>
  </details>

  <details>
  <summary><h3>B. Bilangan Mach indeks aliran katup masuk (Z)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan batas pencekikan kecepatan aliran gas melalui celah katup masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah luas katup masuk sudah menjadi penyempitan utama di RPM tinggi.</p>
  <h4>Poin bahasan</h4><p>Definisi indeks Mach katup $Z$ (atau $M_i$); hubungan kecepatan gas melalui tirai katup dengan $\bar{S}_p (B/D_v)^2$; ambang batas penurunan tajam $\eta_v$ sekitar $Z \approx 0{,}5$–$0{,}6$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z = \frac{\bar{S}_p}{a} \cdot \frac{A_p}{A_i \bar{C}_d}$, dengan $A_p = \frac{\pi}{4} B^2$, $A_i$ luas bukaan katup masuk rata-rata, dan $a = \sqrt{\gamma R T}$ kecepatan suara udara masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\bar{S}_p$ pada daya puncak -> hitung rasio luas piston terhadap luas katup -> evaluasi $Z$ -> periksa apakah $Z$ mendekati $0{,}55$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\bar{S}_p = 18\,\text{m/s}$, $a = 345\,\text{m/s}$, dan rasio $A_p/(A_i \bar{C}_d) = 10{,}5$, maka $Z = (18/345)(10{,}5) = 0{,}548$ — aliran katup mulai tercekik sehingga $\eta_v$ turun cepat! Itulah alasan kepala silinder 4-katup mengungguli 2-katup. Latihan: hitung penurunan $Z$ jika luas efektif katup masuk diperbesar $25\%$.</p>
  <h4>Batas Cakupan</h4><p>Model aliran kompresibel transonik 3D melalui celah katup tidak dibahas. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kecepatan piston rata-rata Bab 2C dengan penurunan $\eta_v$.</p>
  <h4>Kesalahan umum</h4><p>Menilai kapasitas aliran katup hanya dari diameter <em>port</em> tanpa memperhitungkan angkat katup (<em>lift</em>) dan koefisien debit $C_d$.</p>
  </details>

  <details>
  <summary><h3>C. Penyelarasan gelombang tekanan (intake tuning dan Helmholtz)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep resonansi akustik saluran isap (<em>runner</em>) untuk meningkatkan tekanan di katup sesaat sebelum IVC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin modern memakai <em>variable length intake manifold</em> (VLIM).</p>
  <h4>Poin bahasan</h4><p>Gelombang negatif saat piston turun -> memantul di <em>plenum</em> sebagai gelombang positif -> tiba tepat sebelum katup masuk menutup; frekuensi resonansi Helmholtz $f_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Helmholtz sederhana: $f_H = \frac{a}{2\pi}\sqrt{\frac{A_r}{L_r V_{\text{eff}}}}$, di mana $L_r, A_r$ panjang dan luas <em>runner</em>, dan $V_{\text{eff}} \approx V_c + V_{d,1}/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan RPM target torsi -> hitung frekuensi isap per silinder ($N/120$ untuk 4-langkah) -> selaraskan panjang <em>runner</em> $L_r$ terhadap harmonik gelombang (biasanya orde 3–4).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mendapatkan resonansi harmonik ke-4 pada $N = 4{.}500\,\text{rpm}$ ($f_{\text{isap}} = 4{.}500/120 = 37{,}5\,\text{Hz}$, target $f_H = 4 \times 37{,}5 = 150\,\text{Hz}$) dengan $a = 345\,\text{m/s}$, $A_r = 1{,}2\times 10^{-3}\,\text{m}^2$, dan $V_{\text{eff}} = 3{,}0\times 10^{-4}\,\text{m}^3$, diperoleh panjang <em>runner</em> $L_r = \frac{A_r}{V_{\text{eff}}}\left(\frac{a}{2\pi f_H}\right)^2 = 4 \times \left(\frac{345}{2\pi \cdot 150}\right)^2 = 0{,}536\,\text{m}$ ($536\,\text{mm}$). Memperpanjang <em>runner</em> menurunkan $f_H$ sehingga puncak torsi bergeser ke RPM lebih rendah. Latihan: jelaskan efek <em>runner</em> $2\times$ lebih panjang terhadap lokasi RPM puncak $f_H$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi akustik 1D gelombang gas tidak dibahas mendalam. Rujukan: Pulkrabek (2014), bab 5.</p>
  <h4>Keterkaitan</h4><p>Memperjelas cara meningkatkan $\eta_v$ tanpa <em>turbocharger</em>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>manifold</em> paling pendek selalu terbaik untuk seluruh rentang RPM mesin harian.</p>
  </details>

  <details>
  <summary><h3>D. Efek supercharging dan turbocharging pada aliran massa udara</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi peningkatan kerapatan udara masuk akibat kompresi eksternal dan batas suhu kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung potensi lonjakan massa udara dan BMEP akibat tekanan <em>boost</em> dan <em>intercooler</em>.</p>
  <h4>Poin bahasan</h4><p>Rasio tekanan $\Pi_c = p_2/p_1$; kenaikan temperatur isentropik kompresor; peran <em>intercooler</em> mengembalikan kerapatan udara; perbedaan $\eta_{v,\text{amb}}$ vs $\eta_{v,\text{man}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{2,s} = T_1 \Pi_c^{(\gamma-1)/\gamma}$, dan aktual $T_2 = T_1 + (T_{2,s} - T_1)/\eta_c$. Kerapatan udara masuk $\rho_2 = p_2 / (R T_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $p_2 = \Pi_c p_1$ -> hitung suhu keluar kompresor $T_2$ -> jika ada <em>intercooler</em>, turunkan $T_2$ ke $T_3$ -> hitung kenaikan $\rho_3/\rho_1$ untuk estimasi potensi kenaikan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara ambien ($p_1 = 100\,\text{kPa}, T_1 = 300\,\text{K}$) dikompresi ke $p_2 = 180\,\text{kPa}$ ($\Pi_c = 1{,}8$, $\gamma=1{,}4, \eta_c=0{,}72$). $T_{2,s} = 300(1{,}8)^{0{,}2857} = 354{,}9\,\text{K}$, $T_2 = 300 + 54{,}9/0{,}72 = 376{,}3\,\text{K}$. Tanpa <em>intercooler</em>, kerapatan naik $1{,}8 \times (300/376{,}3) = 1{,}435\times$. Dengan <em>intercooler</em> ke $T_3 = 315\,\text{K}$, kerapatan naik $1{,}8 \times (300/315) = 1{,}714\times$! Latihan: hitung ulang bila $\Pi_c = 2{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencocokan peta kompresor-turbin (<em>turbo matching</em>) secara rinci. Rujukan: Ferguson & Kirkpatrick (2015), bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung persamaan BMEP di Subbab 9B dengan teknologi <em>boost</em>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan <em>boost</em> $2\,\text{bar}$ absolut otomatis menggandakan daya mesin tanpa mengoreksi kenaikan temperatur $T_2$ dan rasio kompresi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan strategi peningkatan efisiensi volumetrik lintas RPM</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis berbagai opsi rekayasa untuk menaikkan $\eta_v$ sesuai rentang kecepatan target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off biaya, kompleksitas, dan kurva torsi tiap strategi.</p>
  <h4>Poin bahasan</h4><p>Lima strategi: (1) kepala silinder 4-katup; (2) VVT/VVL; (3) VLIM; (4) penurunan suhu & $\Delta p$ jalur masuk; (5) induksi paksa (<em>boost</em> + <em>intercooler</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kenaikan $10\%$ pada $\eta_v \rho_{a,i}$ berpotensi menaikkan torsi dan daya sekitar $10\%$ apabila AFR dan $\eta_{f,b}$ tetap terjaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rentang RPM utama penggunaan mesin (genset konstan vs mobil penumpang) -> pilih strategi paling hemat untuk rentang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin genset yang selalu beroperasi konstan di $1{.}500\,\text{rpm}$, penyetelan panjang <em>runner</em> tetap sudah optimal tanpa perlu mekanisme VVT yang mahal. Sebaliknya mobil penumpang membutuhkan kurva torsi lebar sehingga VVT sangat efektif. Latihan: pilih dua strategi utama untuk meningkatkan torsi putaran menengah mesin $1{,}5\,\text{L}$ <em>naturally aspirated</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis biaya manufaktur komponen. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum membangun kurva torsi dan daya penuh di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan semua modifikasi putaran tinggi sekaligus pada mesin harian sehingga torsi putaran rendah menjadi lemah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kurva Torsi dan Daya terhadap RPM serta Faktor Koreksi Kondisi Ambien</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi dan interpretasi kurva karakteristik penuh torsi, daya, BMEP, dan BSFC terhadap RPM, serta koreksi standar kondisi ambien (SAE J1349).</p>

  <details>
  <summary><h3>A. Karakteristik kurva torsi, daya, dan BMEP beban penuh (WOT)</h3></summary>
  <p><strong>Catatan:</strong> Membangun pembacaan terpadu grafik kinerja penuh mesin dari putaran terendah hingga <em>redline</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi konsistensi antara tabel torsi dan grafik daya suatu spesifikasi mesin.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva torsi datar vs memuncak tajam; posisi torsi puncak ($N_T$) vs daya puncak ($N_P$); keterkaitan langsung $\text{BMEP}(N) = 2\pi k T(N)/V_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan verifikasi: setiap pasangan titik $(N_i, T_i)$ harus memenuhi $\text{BP}_i\,[\text{kW}] = T_i N_i / 9{.}549{,}3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabulasikan data $(N, T)$ -> hitung kolom $\text{BP}$ dan $\text{BMEP}$ -> plot bersama dalam satu grafik bersumbu ganda -> identifikasi $N_T$ dan $N_P$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-langkah $2{,}0\,\text{L}$ mencatat: $2{.}000\,\text{rpm} / 160\,\text{N}\cdot\text{m}$ ($33{,}5\,\text{kW}$); $4{.}000\,\text{rpm} / 195\,\text{N}\cdot\text{m}$ ($81{,}7\,\text{kW}$, puncak torsi, $\text{BMEP}=12{,}25\,\text{bar}$); $6{.}000\,\text{rpm} / 165\,\text{N}\cdot\text{m}$ ($103{,}7\,\text{kW}$, puncak daya). Latihan: hitung rasio elastisitas torsi $T_{\max}/T_{N_P}$ dan rentang RPM ($N_P/N_T$).</p>
  <h4>Batas Cakupan</h4><p>Kurva traksi di roda (<em>chassis dyno</em>) dipengaruhi efisiensi transmisi. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 5, Bab 6, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap grafik torsi dan daya yang saling berpotongan selalu terjadi di $5{.}252\,\text{rpm}$ (hanya benar bila memakai satuan imperial `hp` dan `lbf·ft`!).</p>
  </details>

  <details>
  <summary><h3>B. Indeks elastisitas torsi dan rentang kerja mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi 'kelenturan' kurva torsi mesin menggunakan rasio cadangan torsi dan rentang RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah mesin cocok untuk beban berat/tanjakan atau aplikasi putaran tetap.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>torque rise</em> / cadangan torsi $R_T = (T_{\max} - T_{N_P})/T_{N_P}$; rasio kecepatan $R_N = N_P / N_T$; perbandingan mesin bensin vs diesel.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_T = \frac{T_{\max} - T_{N_P}}{T_{N_P}} \times 100\%$, dan $R_N = \frac{N_P}{N_T}$. Semakin besar $R_T$, semakin tahan mesin terhadap lonjakan beban tanpa segera mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca $T_{\max}$ dan $N_T$ -> baca $T_{N_P}$ pada $N_P$ -> hitung $R_T$ dan $R_N$ -> interpretasikan respons mesin terhadap kenaikan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pada Subbab 12A memiliki $T_{\max} = 195\,\text{N}\cdot\text{m}$ dan $T_{N_P} = 165\,\text{N}\cdot\text{m}$, sehingga cadangan torsi $R_T = (195-165)/165 = 18{,}2\%$ dan $R_N = 6{.}000/4{.}000 = 1{,}50$. Latihan: hitung $R_T$ dan $R_N$ mesin diesel truk ($T_{\max}=1{.}200\,\text{N}\cdot\text{m}$ di $1{.}200\,\text{rpm}$, daya puncak $240\,\text{kW}$ di $2{.}200\,\text{rpm}$).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kemampuan akselerasi kendaraan memerlukan data gigi transmisi. Rujukan: Heywood (2018), bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 12A.</p>
  <h4>Kesalahan umum</h4><p>Memilih mesin hanya dari angka daya puncak kW tertinggi tanpa memeriksa lebar kurva torsi.</p>
  </details>

  <details>
  <summary><h3>C. Dampak ketinggian dan temperatur ambien terhadap kerapatan udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab daya mesin <em>naturally aspirated</em> turun signifikan di dataran tinggi atau hari panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi kehilangan daya akibat perubahan tekanan barometrik dan kelembapan.</p>
  <h4>Poin bahasan</h4><p>Penurunan tekanan udara kering $p_d = p_{\text{amb}} - p_v$; kenaikan temperatur udara masuk $T$; hubungan langsung $\text{IP} \propto p_d / \sqrt{T}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mesin tanpa <em>turbo</em>, tekanan udara kering sekitar ketinggian $2{.}000\,\text{m}$ turun menjadi $\approx 79{,}5\,\text{kPa}$ dibanding $101{,}3\,\text{kPa}$ di permukaan laut (kehilangan $\approx 21{,}5\%$ massa oksigen!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tekanan ambien $p_{\text{amb}}$, temperatur $T$, dan kelembapan relatif (untuk $p_v$) -> hitung tekanan udara kering $p_d = p_{\text{amb}} - p_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p_{\text{amb}} = 100{,}0\,\text{kPa}$ dan udara lembap memiliki tekanan uap air $p_v = 2{,}5\,\text{kPa}$, maka tekanan udara kering efektif hanyalah $p_d = 97{,}5\,\text{kPa}$. Latihan: hitung selisih persentase daya indikasi antara hari sejuk ($15\,{}^\circ\text{C}$) dan hari panas ($40\,{}^\circ\text{C}$) pada $p_d$ sama memakai faktor $\sqrt{T_1/T_2}$.</p>
  <h4>Batas Cakupan</h4><p>Mesin <em>turbocharged</em> modern mampu mengompensasi sebagian ketinggian dengan menaikkan putaran turbin. Rujukan: SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus koreksi standar pada Subbab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tekanan uap air ($p_v$) saat menguji mesin di iklim tropis lembap.</p>
  </details>

  <details>
  <summary><h3>D. Faktor koreksi daya standar (SAE J1349)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor koreksi standar agar hasil uji bangku dari lokasi/cuaca berbeda dapat dibandingkan secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya rem terkoreksi $\text{BP}_c$ dari data uji ambien non-standar.</p>
  <h4>Poin bahasan</h4><p>Kondisi standar referensi SAE J1349 ($T_r = 25\,{}^\circ\text{C} = 298\,\text{K}$, $p_{d,r} = 99{,}0\,\text{kPa}$); rumus faktor koreksi daya indikasi $c_f$ dan daya rem $C_a$ (dengan asumsi $\eta_m = 0{,}85$).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk standar SAE J1349 (SI): $c_f = 1{,}18\left[\left(\frac{99}{p_d}\right)\left(\frac{T}{298}\right)^{1/2}\right] - 0{,}18$, dengan $p_d\,[\text{kPa}]$ dan $T\,[\text{K}]$, sehingga $\text{BP}_{\text{koreksi}} = c_f \cdot \text{BP}_{\text{ukur}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi mesin adalah <em>naturally aspirated</em> -> hitung $p_d$ dan $T\,[\text{K}]$ -> evaluasi $c_f$ -> kalikan dengan $\text{BP}_{\text{ukur}}$ -> pastikan selisih tetap dalam batas validitas standar ($0{,}93 \le c_f \le 1{,}07$).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji bangku di dataran tinggi menghasilkan $\text{BP}_{\text{ukur}} = 90\,\text{kW}$ pada $p_d = 95\,\text{kPa}$ dan $T = 303\,\text{K}$ ($30\,{}^\circ\text{C}$). Faktor: $c_f = 1{,}18[(99/95)\sqrt{303/298}] - 0{,}18 = 1{,}18[1{,}0421 \times 1{,}0084] - 0{,}18 = 1{,}0600$ (masih dalam batas validitas $0{,}93 \le c_f \le 1{,}07$). Daya terkoreksi: $90 \times 1{,}0600 = 95{,}4\,\text{kW}$. Latihan: hitung $c_f$ tepat pada kondisi standar ($p_d = 99, T = 298$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi SAE J1349 di atas berlaku untuk mesin bensin <em>naturally aspirated</em>; mesin diesel/turbo memakai koefisien eksponen berbeda sesuai edisi standar. Rujukan: SAE J1349 (2025); Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali definisi <em>net power</em> pada Subbab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor koreksi $c_f$ mesin bensin <em>naturally aspirated</em> langsung ke mesin <em>turbocharged</em>.</p>
  </details>

  <details>
  <summary><h3>E. Daya spesifik dan perbandingan batas daya lintas RPM</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan daya puncak per liter ($\text{kW/L}$) terhadap $\text{BMEP}_{N_P}$ dan kecepatan piston $\bar{S}_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa hanya dua cara menaikkan $\text{kW/L}$: memperbesar $\text{BMEP}$ atau menaikkan kecepatan putar $N$.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\text{BP}/V_d = \frac{\text{BMEP} \cdot N}{60 k}$; peran $\text{BMEP}$ (lewat $\eta_v$ dan <em>boost</em>) vs peran $\bar{S}_p$ (lewat kapasitas katup & bobot ringan).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\text{BP}}{V_d} = \frac{\text{BMEP} \cdot N}{60 k}$ ($\text{W/m}^3$), atau dalam $\text{kW/L}$: $\frac{\text{BP}}{V_d} = \frac{\text{BMEP}\,[\text{bar}] \cdot N\,[\text{rpm}]}{600 \cdot k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus cepat untuk mengecek target desain: jika target $100\,\text{kW/L}$ pada mesin 4-langkah ($k=2$), tentukan kombinasi $\text{BMEP}$ dan $N$ yang realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai $100\,\text{kW/L}$ ($k=2$): mesin <em>naturally aspirated</em> balap butuh $\text{BMEP} = 12\,\text{bar}$ di $N = 10{.}000\,\text{rpm}$ ($12 \times 10{.}000/1200 = 100$). Mesin <em>turbo</em> harian cukup memakai $\text{BMEP} = 20\,\text{bar}$ di $N = 6{.}000\,\text{rpm}$. Latihan: hitung $\text{kW/L}$ untuk mesin $4$-langkah dengan $\text{BMEP} = 11\,\text{bar}$ di $5{.}500\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelelahan struktural poros engkol pada RPM ekstrem. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung bagi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin dengan $\text{kW/L}$ tinggi otomatis memiliki efisiensi termal ($\eta_{f,b}$) paling tinggi.</p>
  </details>

  <details>
  <summary><h3>F. Contoh verifikasi tabel data kurva daya dan koreksi uji</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan audit angka lengkap atas satu lembar uji dinamometer dari pembacaan mentah hingga daya terkoreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca terampil memeriksa keabsahan laporan uji kinerja mesin.</p>
  <h4>Poin bahasan</h4><p>Input: $(N, F, r_L, p_{\text{amb}}, p_v, T)$; proses: hitung $T_{\text{poros}}, \text{BP}, \text{BMEP}, c_f, \text{BP}_c$, dan periksa konsistensi kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua langkah mengikuti rumus Bab 5C dan Bab 12D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi berurutan -> tandai anomali bila salah satu titik memiliki $c_f$ di luar $0{,}93$–$1{,}07$ atau $\text{BMEP}$ loncat tidak mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $N=4{.}000\,\text{rpm}$, $F=360\,\text{N}, r_L=0{,}50\,\text{m}$ ($V_d=2{,}0\,\text{L}, k=2$), $p_d=97\,\text{kPa}, T=303\,\text{K}$: $T_{\text{poros}}=180\,\text{N}\cdot\text{m}$, $\text{BP}=75{,}40\,\text{kW}$, $\text{BMEP}=11{,}31\,\text{bar}$, $c_f = 1{,}18[(99/97)\sqrt{303/298}] - 0{,}18 = 1{,}034$, sehingga $\text{BP}_c = 78{,}0\,\text{kW}$. Latihan: hitung ulang bila pengujian berlangsung pada $p_d = 99\,\text{kPa}$ dan $T = 288\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada kondisi tunak <em>full-throttle</em>. Rujukan: SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum masuk ke pengaruh <em>timing</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengoreksi daya <em>BP</em> menggunakan $c_f$ tetapi membiarkan kolom <em>BSFC</em> mentah tanpa catatan kondisi ambien.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pengaruh Waktu Pengapian/Injeksi (Timing) terhadap IMEP dan Torsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme optimasi fasa pembakaran (<em>spark timing</em> / <em>injection timing</em>) agar puncak kerja ekspansi menghasilkan IMEP dan torsi maksimum tanpa memicu ketukan.</p>

  <details>
  <summary><h3>A. Konsep MBT (Minimum Advance for Best Torque)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keseimbangan kerja kompresi negatif dan kerja ekspansi positif yang menentukan <em>timing</em> optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan penyalaan busi selalu dilakukan sebelum TMA (<em>before top dead center</em>, BTDC).</p>
  <h4>Poin bahasan</h4><p>Durasi pembakaran berhingga (delay penyalaan + perambatan nyala); akibat penyalaan terlalu maju (<em>over-advanced</em>: tekanan naik kuat sebelum TMA -> rugi kompresi) vs terlalu mundur (<em>retarded</em>: ekspansi terlambat -> kerja hilang ke gas buang).</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi sudut torsi optimum (MBT) umumnya menempatkan lokasi $50\%$ massa terbakar ($\text{CA50}$) sekitar $7^\circ$–$10^\circ$ ATDC dan puncak tekanan ($p_{\max}$) sekitar $12^\circ$–$18^\circ$ ATDC (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan <em>spark sweep</em> pada beban dan RPM tetap -> catat torsi dan $\text{IMEP}_n$ tiap geseran $2^\circ$ -> pilih sudut terendah yang masih memberikan $99$–$100\%$ torsi maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>spark sweep</em> $2{.}500\,\text{rpm}$ beban penuh: $12^\circ$ BTDC memberi $170\,\text{N}\cdot\text{m}$; $20^\circ$ BTDC memberi $182\,\text{N}\cdot\text{m}$; $26^\circ$ BTDC memberi $183\,\text{N}\cdot\text{m}$; $32^\circ$ BTDC turun ke $176\,\text{N}\cdot\text{m}$. Titik MBT efisien berada di sekitar $22^\circ$–$24^\circ$ BTDC (menghindari kenaikan $p_{\max}$ berlebih). Latihan: jelaskan efek <em>over-retarding</em> terhadap temperatur gas buang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali elektronik pemetaan ECU secara algoritma. Rujukan: Heywood (2018), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diagram $p$-$\theta$ (Bab 3B) langsung dengan BMEP.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memajukan <em>timing</em> terus-menerus akan selalu menaikkan torsi mesin.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran timing optimal terhadap RPM dan beban</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa <em>spark advance</em> wajib dinaikkan saat RPM naik atau beban turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah pergeseran sudut pengapian pada berbagai titik peta mesin.</p>
  <h4>Poin bahasan</h4><p>Waktu pembakaran kimia relatif tetap (dalam milidetik) -> pada RPM tinggi sudut engkol berputar lebih jauh dalam ms yang sama -> butuh <em>advance</em> lebih besar; pada beban rendah, kerapatan turun & gas sisa naik -> laju nyala lambat -> butuh <em>advance</em> lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan waktu-sudut: $\Delta \theta = 6 N \cdot \Delta t$ ($\Delta \theta$ dalam derajat, $N$ dalam $\text{rpm}$, $\Delta t$ dalam detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut tempuh engkol untuk durasi bakar $2\,\text{ms}$ pada dua RPM berbeda -> amati perlunya penyesuaian <em>advance</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pembakaran utama membutuhkan $\Delta t = 2{,}0\,\text{ms} = 0{,}002\,\text{s}$: pada $1{.}500\,\text{rpm}$, $\Delta \theta = 6(1{.}500)(0{,}002) = 18^\circ$ CA. Pada $4{.}500\,\text{rpm}$, sudut melebar menjadi $54^\circ$ CA! Karena turbulensi juga naik sedikit di RPM tinggi, <em>advance</em> aktual biasanya naik moderat bukan $3\times$ penuh. Latihan: hitung $\Delta \theta$ untuk $N = 6{.}000\,\text{rpm}$ bila $\Delta t = 1{,}5\,\text{ms}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisis; angka peta pengapian spesifik berbeda antar-mesin. Rujukan: Pulkrabek (2014), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek gas sisa di Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai <em>timing</em> MBT beban rendah untuk beban penuh (langsung memicu ketukan!).</p>
  </details>

  <details>
  <summary><h3>C. Batas ketukan (knock limit) dan penundaan timing (retard)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi antara MBT dan <em>knock-limited spark advance</em> (KLSA) pada mesin bensin beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kerugian torsi dan kenaikan BSFC akibat mundurnya pengapian demi mencegah <em>knock</em>.</p>
  <h4>Poin bahasan</h4><p>Penyalaan spontan (<em>autoignition</em>) gas akhir (<em>end-gas</em>) sebelum dijangkau muka nyala; pengaruh oktan bahan bakar; keharusan memundurkan <em>timing</em> ke KLSA bila KLSA $<$ MBT.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap penundaan <em>timing</em> sebesar beberapa derajat dari MBT mengurangi kerja efektif siklus; pada rentang moderat penalti torsi dapat mencapai $\approx 1\%$–$2\%$ per $3^\circ$–$5^\circ$ keterlambatan (bergantung kurva <em>sweep</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah sinyal <em>knock sensor</em> aktif saat mendekati MBT -> bila ya, mundurkan <em>timing</em> ke KLSA -> catat selisih kehilangan BMEP dan kenaikan suhu knalpot.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika MBT mesin turbo pada beban penuh adalah $18^\circ$ BTDC tetapi bahan bakar beroktan rendah hanya aman hingga KLSA $10^\circ$ BTDC, maka pengapian harus dimundurkan $8^\circ$ sehingga torsi turun dan suhu gas buang meningkat tajam. Latihan: sebutkan dua metode menurunkan risiko <em>knock</em> selain memundurkan <em>timing</em>.</p>
  <h4>Batas Cakupan</h4><p>Kimia kinetika <em>autoignition</em> oktan dibahas di Buku 14. Rujukan: Heywood (2018), bab 9.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk batas rasio kompresi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan <em>timing</em> MBT pada beban penuh saat menggunakan bahan bakar di bawah angka oktan rekomendasi.</p>
  </details>

  <details>
  <summary><h3>D. Waktu injeksi (SOI) pada mesin diesel dan hubungannya dengan IMEP</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan peran <em>start of injection</em> (SOI) pada mesin penyalaan kompresi terhadap <em>spark timing</em> mesin bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami trade-off antara efisiensi/IMEP, kebisingan pembakaran, dan pembentukan NOx.</p>
  <h4>Poin bahasan</h4><p>Jeda penyalaan (<em>ignition delay</em>); SOI terlalu awal: puncak tekanan & NOx melonjak drastis; SOI terlalu lambat: efisiensi turun & asap meningkat; peran injeksi bertahap (<em>pilot + main</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola serupa MBT: terdapat jendela SOI optimum untuk BSFC minimum, namun regulasi emisi NOx sering memaksa SOI sedikit dimundurkan (menukar sedikit BSFC demi NOx lebih rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah optimasi diarahkan ke BSFC minimum atau batas emisi -> evaluasi perubahan $p_{\max}$ dan $\text{IMEP}_n$ terhadap pergeseran SOI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin diesel <em>common-rail</em>, memundurkan SOI sebesar $4^\circ$ CA dapat menurunkan suhu puncak ruang bakar dan emisi NOx secara drastis, meskipun mengorbankan kenaikan BSFC sekitar $2$–$3\%$. Latihan: jelaskan fungsi <em>pilot injection</em> kecil sebelum <em>main injection</em> pada mesin diesel modern.</p>
  <h4>Batas Cakupan</h4><p>Detail kimia pembentukan NOx/jelaga di luar cakupan buku ini. Rujukan: Ferguson & Kirkpatrick (2015), bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan SI vs CI.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh keterlambatan pembakaran pada mesin diesel diatur oleh busi atau mekanisme pengapian eksternal.</p>
  </details>

  <details>
  <summary><h3>E. Dampak kesalahan timing terhadap BSFC dan suhu gas buang</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan erat antara deviasi sudut <em>timing</em> terhadap konsumsi bahan bakar spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis gejala <em>timing</em> terlalu mundur dari peningkatan suhu knalpot dan BSFC.</p>
  <h4>Poin bahasan</h4><p>Kurva parabola BSFC terbalik terhadap kurva torsi pada <em>spark sweep</em>; mengapa pembakaran lambat menaikkan energi terbuang ke knalpot.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daya tetap, jika efisiensi termal $\eta_{f,b}$ turun dari $32\%$ ke $28\%$ akibat <em>timing</em> terlalu mundur, maka $\text{BSFC}$ naik sebesar $32/28 - 1 = +14{,}3\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau suhu gas buang (EGT) dan BSFC bersama torsi saat melakukan <em>timing sweep</em> -> tandai kenaikan EGT abnormal sebagai sinyal pembakaran terlambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin kehilangan efisiensi dari $30\%$ ke $27\%$ pada daya rem $50\,\text{kW}$ ($Q_{LHV} = 44\,\text{MJ/kg}$), laju panas masuk naik dari $166{,}7\,\text{kW}$ menjadi $185{,}2\,\text{kW}$ (tambahan $18{,}5\,\text{kW}$ terbuang sebagian besar ke knalpot!). Latihan: hitung kenaikan $\dot{m}_f$ dalam $\text{kg/h}$ untuk contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan termal <em>turbocharger</em> atau <em>exhaust manifold</em>. Rujukan: Heywood (2018), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka Bab 14 (rasio kompresi).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau daya saat menyetel <em>timing</em> tanpa memeriksa kenaikan suhu gas buang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pengaruh Rasio Kompresi terhadap Kinerja, Efisiensi, dan Batas Ketukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan kenaikan rasio kompresi ($r_c$) terhadap efisiensi indikasi, IMEP, BSFC, serta batas fisik yang menghentikan kenaikan $r_c$ secara terus-menerus.</p>

  <details>
  <summary><h3>A. Tren efisiensi termal terhadap rasio kompresi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan teoretis dan nyata dari peningkatan $r_c$ tanpa mengulang derivasi penuh siklus ideal Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan keuntungan efisiensi mulai melandai (<em>diminishing returns</em>) di atas $r_c \approx 12$–$14$.</p>
  <h4>Poin bahasan</h4><p>Acuan tren siklus Otto $\eta_{th} = 1 - r_c^{1-\gamma}$ sebagai batas atas; efisiensi nyata jauh di bawah ideal karena rugi panas, disosiasi, dan gesek; perbandingan $r_c$ mesin bensin ($9$–$13$) vs diesel ($15$–$22$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $\gamma = 1{,}30$ (pendekatan realistis campuran gas nyata): $r_c = 8 \to \eta = 46{,}4\%$; $r_c = 10 \to 49{,}9\%$; $r_c = 12 \to 52{,}6\%$; $r_c = 14 \to 54{,}7\%$. Tambahan efisiensi per kenaikan 2 unit $r_c$ semakin mengecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai $\gamma$ efektif $\approx 1{,}3$ untuk estimasi tren relatif -> bandingkan peningkatan $\eta$ dengan kenaikan tekanan puncak $p_{\max}$ dan gesek.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan $r_c$ dari $8$ ke $10$ menaikkan efisiensi relatif sekitar $(49{,}9 - 46{,}4)/46{,}4 = +7{,}5\%$. Namun dari $12$ ke $14$ hanya naik $+4{,}0\%$. Latihan: hitung selisih persentase serupa dari $r_c = 14$ ke $16$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi siklus ideal Otto/Diesel/Dual penuh berada pada Buku 13. Rujukan: Heywood (2018), bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi $r_c$ pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\gamma = 1{,}40$ untuk memprediksi efisiensi aktual mesin nyata secara absolut.</p>
  </details>

  <details>
  <summary><h3>B. Efek kenaikan rasio kompresi pada BMEP, FMEP, dan p_max</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks bahwa menaikkan $r_c$ terlalu tinggi bisa justru menurunkan efisiensi rem bersih akibat lonjakan FMEP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan ada nilai $r_c$ optimum praktis bahkan pada mesin diesel.</p>
  <h4>Poin bahasan</h4><p>Kenaikan $r_c$ menaikkan $p_{\max}$ dan beban bantalan/cincin -> FMEP naik (ingat suku $C_1 p_{\max}$ pada korelasi Chen-Flynn Subbab 6B); rugi panas dinding juga naik karena rasio $A/V$ membesar di TMA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kenaikan kecil $r_c$, $\Delta \text{IMEP} > \Delta \text{FMEP}$ sehingga BMEP dan $\eta_{f,b}$ naik; di $r_c$ sangat tinggi, $\Delta \text{FMEP}$ dan rugi panas dapat mendominasi sehingga $\eta_{f,b}$ mencapai puncak lalu mendatar/turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih kenaikan $\text{IMEP}_n$ terhadap kenaikan $\text{FMEP}$ akibat $p_{\max}$ -> periksa apakah struktur blok dan bantalan sanggup menahan $p_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah studi mesin diesel menaikkan $r_c$ dari $18$ ke $22$: efisiensi indikasi sedikit naik, namun $p_{\max}$ dan FMEP meningkat cukup besar sehingga BSFC rem justru sedikit memburuk pada putaran tinggi (mis. jika $\Delta\text{IMEP} = +0{,}25\,\text{bar}$ tetapi $\Delta\text{FMEP} = +0{,}30\,\text{bar}$, maka $\text{BMEP}$ bersih turun $-0{,}05\,\text{bar}$). Latihan: jelaskan pengaruh rasio $A/V$ pada ruang bakar sangat tipis saat $r_c$ dinaikkan ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan mekanik baut kepala silinder berada di luar cakupan buku ini. Rujukan: Ferguson & Kirkpatrick (2015), bab 4.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2D ($A/V$) dan Bab 6B (Chen-Flynn).</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi rem mesin diesel selalu meningkat tanpa batas jika $r_c$ dibuat $30:1$.</p>
  </details>

  <details>
  <summary><h3>C. Interaksi rasio kompresi dengan batas ketukan mesin bensin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa mesin <em>turbocharged</em> memakai $r_c$ lebih rendah daripada mesin <em>naturally aspirated</em> modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off antara $r_c$ statis dan tekanan <em>boost</em> pada temperatur akhir kompresi.</p>
  <h4>Poin bahasan</h4><p>Temperatur akhir kompresi $T_2 = T_1 r_c^{n-1}$; mesin <em>turbo</em> memiliki $T_1$ dan $p_1$ lebih tinggi -> harus menurunkan $r_c$ ($8{,}5$–$10{,}5$) agar tidak <em>knock</em>; pengaruh <em>intercooler</em> dan injeksi langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n = 1{,}32$: menaikkan $r_c$ dari $9{,}5$ ke $11{,}5$ menaikkan temperatur akhir kompresi sebesar $(11{,}5/9{,}5)^{0{,}32} = 1{,}063$ (sekitar $+40\,\text{K}$ pada $T_2$ tinggi!), mendorong campuran mendekati <em>autoignition</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah mesin menggunakan <em>boost</em> atau bahan bakar beroktan tertentu -> sesuaikan $r_c$ agar <em>knock</em> dapat dihindari tanpa terlalu banyak <em>timing retard</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $T_1 = 310\,\text{K}$ dan $n = 1{,}32$: mesin NA dengan $r_c = 11$ mencapai $T_2 = 310 \times 11^{0{,}32} = 667{,}7\,\text{K}$. Mesin <em>turbo</em> dengan udara panas $T_1 = 345\,\text{K}$ pada $r_c = 9{,}5$ sudah mencapai $345 \times 9{,}5^{0{,}32} = 709{,}1\,\text{K}$! Latihan: hitung penurunan $T_2$ bila <em>intercooler</em> menurunkan $T_1$ dari $345\,\text{K}$ ke $315\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia aditif anti-ketukan (MTBE, etanol). Rujukan: Heywood (2018), bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11D (<em>boost</em>) dan Bab 13C (<em>knock</em>).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $r_c$ tinggi sekaligus memasang <em>turbo boost</em> besar dengan bensin beroktan rendah.</p>
  </details>

  <details>
  <summary><h3>D. Rasio kompresi geometrik versus efektif (Atkinson / Miller)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan $r_c$ geometrik (volume total / $V_c$) dari rasio kompresi efektif yang bergantung pada sudut IVC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana mesin modern memadukan $r_c$ ekspansi tinggi dengan risiko <em>knock</em> rendah.</p>
  <h4>Poin bahasan</h4><p>Penutupan katup masuk sangat lambat (IVC $70^\circ$–$90^\circ$ ABDC); sebagian udara dikembalikan ke <em>manifold</em> -> kompresi efektif ($r_{c,\text{eff}}$) kecil, tetapi rasio ekspansi ($r_e$) tetap penuh untuk efisiensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika volume saat katup masuk menutup adalah $V_{IVC} < V_t$, maka $r_{c,\text{eff}} = V_{IVC}/V_c < r_e = V_t/V_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $V(\theta_{IVC})$ memakai rumus Bab 2E -> bagi dengan $V_c$ untuk $r_{c,\text{eff}}$ -> bandingkan dengan $r_e$ geometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin dengan $r_c$ geometrik $13{,}0$ menutup katup masuk lambat saat volume efektif baru $80\%$ volume langkah penuh: $r_{c,\text{eff}} = 1 + 0{,}80(12) = 10{,}6$. Risiko <em>knock</em> setara $10{,}6$, namun ekspansi tetap penuh $13{,}0$! Latihan: sebutkan konsekuensi siklus Miller terhadap torsi maksimum per liter jika tidak dibantu <em>turbo</em> atau motor listrik.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme pengubah rasio kompresi variabel (VCR) hanya disinggung sebagai aplikasi lanjut. Rujukan: Pulkrabek (2014), bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E dan Bab 10E ke Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menilai risiko <em>knock</em> mesin siklus Atkinson hanya dari angka $r_c$ geometrik katalognya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas praktis rasio kompresi per jenis mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan rentang $r_c$ standar beserta pembatas fisiknya masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memetakan angka $r_c$ terhadap jenis bahan bakar dan mekanisme penyalaan.</p>
  <h4>Poin bahasan</h4><p>SI NA bensin RON 92–95 ($10$–$12$); SI <em>turbo</em> ($8{,}5$–$10{,}5$); SI Atkinson/hibrida ($12$–$14$); CI diesel ($15$–$22$, dibatasi kemudahan <em>cold start</em> di bawah dan $p_{\max}$/FMEP di atas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin diesel, $r_c$ minimum $\approx 14$–$15$ umumnya diperlukan agar temperatur akhir kompresi cukup tinggi untuk penyalaan spontan saat <em>cold start</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan target $r_c$ desain dengan tipe siklus, jenis bahan bakar, dan aspirasi udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel berbahan bakar solar menuntut $r_c$ jauh lebih tinggi dari mesin bensin bukan karena ingin efisiensi tinggi semata, melainkan karena mengandalkan suhu kompresi untuk menyalakan bahan bakar tanpa busi. Latihan: pilih rentang $r_c$ yang sesuai untuk mesin bensin <em>naturally aspirated</em> modern dengan injeksi langsung.</p>
  <h4>Batas Cakupan</h4><p>Mesin kompresi khusus HCCI/SPCCI di luar cakupan pengantar ini. Rujukan: Heywood (2018), bab 1 & bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 menuju indeks kinerja spesifik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio kompresi mesin diesel dapat diturunkan ke $9:1$ agar gesekannya lebih kecil tanpa alat bantu penyalaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Indeks Kinerja Spesifik Mesin (Daya Spesifik, BMEP Puncak, dan Densitas Daya)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan berbagai metrik normalisasi yang memungkinkan perbandingan adil antar-mesin dari ukuran sepeda motor hingga genset kapal.</p>

  <details>
  <summary><h3>A. Daya spesifik per volume langkah (kW/L)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio daya rem puncak terhadap kapasitas silinder total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi tingkat pemanfaatan kapasitas silinder lintas mesin.</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{SP} = \text{BP} / V_d$ ($\text{kW/L}$); perbandingan nilai tipikal mesin NA harian ($50$–$70\,\text{kW/L}$), <em>turbo</em> modern ($80$–$120\,\text{kW/L}$), dan diesel komersial ($25$–$55\,\text{kW/L}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SP} = \frac{\text{BP}\,[\text{kW}]}{V_d\,[\text{L}]} = \frac{\text{BMEP}\,[\text{bar}] \cdot N\,[\text{rpm}]}{600 \cdot k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi daya puncak dengan kapasitas dalam liter -> bandingkan dengan acuan kelas mesin -> uraikan apakah keunggulan berasal dari $\text{BMEP}$ tinggi atau RPM tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $1{,}5\,\text{L}$ <em>turbo</em> menghasilkan $135\,\text{kW}$ di $5{.}500\,\text{rpm}$: $\text{SP} = 135/1{,}5 = 90\,\text{kW/L}$, dan $\text{BMEP}_{N_P} = 90 \times 1200 / 5{.}500 = 19{,}6\,\text{bar}$. Latihan: hitung $\text{SP}$ mesin diesel $6{,}7\,\text{L}$ berdaya $220\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengukur keandalan umur pakai mesin. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin dengan $\text{kW/L}$ tertinggi selalu paling hemat bahan bakar atau paling awet.</p>
  </details>

  <details>
  <summary><h3>B. Daya per satuan luas piston (BP / A_p)</h3></summary>
  <p><strong>Catatan:</strong> Menormalisasi daya terhadap luas puncak piston sebagai indikator beban termal dan mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin berdiameter silinder kecil cenderung lebih mudah mencapai $\text{kW/L}$ tinggi.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\text{BP}/A_p = \frac{\text{BMEP} \cdot \bar{S}_p}{2 k}$; kemandirian dari $V_d$; kaitan dengan fluks kalor puncak ke mahkota piston.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\text{BP}}{A_p} = \frac{\text{BMEP} \cdot \bar{S}_p}{2 k}$ ($\text{W/m}^2$), dengan $A_p = n_c \frac{\pi}{4} B^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas total seluruh puncak piston $A_p$ -> bagi $\text{BP}$ dengan $A_p$ -> nyatakan dalam $\text{kW/cm}^2$ atau $\text{MW/m}^2$ untuk membandingkan beban termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 4-silinder 4-langkah ($k=2$), $\text{BMEP} = 12\,\text{bar} = 1{,}2\,\text{MPa}$, dan $\bar{S}_p = 15\,\text{m/s}$: $\text{BP}/A_p = (1{,}2\times 10^6)(15)/4 = 4{,}5\,\text{MW/m}^2 = 0{,}45\,\text{kW/cm}^2$. Latihan: hitung $\text{BP}/A_p$ jika <em>turbocharger</em> menaikkan $\text{BMEP}$ menjadi $20\,\text{bar}$ pada $\bar{S}_p$ sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan termal elemen hingga pada piston. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A dan 2C dengan batas keandalan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $A_p$ hanya untuk satu silinder padahal pembilangnya adalah BP total mesin.</p>
  </details>

  <details>
  <summary><h3>C. Berat spesifik dan volume spesifik mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kekompakan kemasan mesin melalui rasio massa terhadap daya ($\text{kg/kW}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan keunggulan kemasan antara mesin otomotif, sepeda motor, dan mesin stasioner.</p>
  <h4>Poin bahasan</h4><p>Definisi berat spesifik $= m_{\text{mesin}}/\text{BP}$ ($\text{kg/kW}$); rasio daya-terhadap-berat ($\text{kW/kg}$); volume spesifik ($\text{m}^3/\text{kW}$); pengaruh material blok (aluminium vs besi cor).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Berat Spesifik} = \frac{m_{\text{kering}}}{\text{BP}_{\max}}$ ($\text{kg/kW}$). Nilai tipikal mobil penumpang: $1{,}0$–$2{,}0\,\text{kg/kW}$; mesin pesawat torak: $< 1{,}0\,\text{kg/kW}$; genset berat: $> 4\,\text{kg/kW}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan massa kering (<em>dry weight</em>) dan daya puncak memakai basis standar sama -> bagi $m/\text{BP}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $2{,}0\,\text{L}$ bermassa kering $135\,\text{kg}$ menghasilkan $\text{BP}_{\max} = 115\,\text{kW}$: berat spesifik $= 135/115 = 1{,}17\,\text{kg/kW}$ (rasio daya-berat $0{,}85\,\text{kW/kg}$). Latihan: bandingkan dengan mesin truk bermassa $900\,\text{kg}$ berdaya $300\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan berat transmisi, radiator, atau bahan bakar. Rujukan: Pulkrabek (2014), bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi performa Bab 15A–B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan berat basah mesin A (termasuk oli & pendingin) terhadap berat kering mesin B.</p>
  </details>

  <details>
  <summary><h3>D. Analisis skala geometrik: pengaruh ukuran silinder terhadap BMEP dan RPM</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana memperbesar semua dimensi silinder secara proporsional memengaruhi daya dan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami hukum kubik-kuadrat pada perancangan keluarga mesin modular.</p>
  <h4>Poin bahasan</h4><p>Pada $\bar{S}_p$ dan $\text{BMEP}$ konstan: daya $\propto L^2$ (sebanding luas piston!), sedangkan massa dan kapasitas $V_d$ $\propto L^3$, dan RPM $\propto 1/L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh ukuran linear dikali $\lambda$: $V_d' = \lambda^3 V_d$, $A_p' = \lambda^2 A_p$, $N' = N/\lambda$ (agar $\bar{S}_p$ tetap), maka $\text{BP}' = \lambda^2 \text{BP}$ dan berat spesifik $\propto \lambda$ (memburuk saat ukuran membesar!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor skala $\lambda$ -> hitung dampak pada $N$, $V_d$, $\text{BP}$, dan $\text{kW/L} \propto 1/\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika desain silinder diperbesar $2\times$ secara geometrik ($\lambda = 2$) dengan batas $\bar{S}_p$ dan $\text{BMEP}$ sama: kapasitas naik $8\times$, daya hanya naik $4\times$, RPM turun setengahnya, dan $\text{kW/L}$ turun separuhnya! Latihan: jelaskan mengapa mesin berdaya besar lebih memilih memperbanyak jumlah silinder daripada memperbesar satu silinder raksasa.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada asumsi kesamaan batas mekanik $\bar{S}_p$ dan termal. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Koneksi langsung dengan konsep penskalaan teknik mesin.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar diameter dan langkah dua kali lipat akan menaikkan daya maksimum delapan kali lipat.</p>
  </details>

  <details>
  <summary><h3>E. Pemanfaatan indeks kinerja dalam seleksi mesin awal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum matriks keputusan memilih konfigurasi mesin dari lima indeks inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel evaluasi objektif antara dua kandidat mesin berbeda spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Lima kriteria: daya puncak & $\text{kW/L}$, torsi & cadangan $R_T$, $\text{BMEP}_{\max}$, $\text{BSFC}_{\min}$ & $\eta_{f,b}$, serta berat spesifik $\text{kg/kW}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi seluruh kandidat ke satuan SI seragam sebelum membandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan bobot kebutuhan aplikasi (transportasi vs stasioner) -> isi tabel 5 indeks -> pilih konfigurasi dengan keseimbangan terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk genset siaga gedung ($1{.}500\,\text{rpm}$ tetap), bobot terbesar berada pada $\text{BSFC}$ pada $75\%$ beban dan keawetan ($\text{BP}/A_p$ konservatif), bukan $\text{kW/L}$ puncak. Latihan: susun bobot prioritas seleksi untuk mesin sepeda motor sport ringan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi kinerja termomekanik; biaya modal dan perawatan di luar cakupan buku ini. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 menuju perbandingan 4-langkah vs 2-langkah di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih mesin genset berdasarkan angka daya puncak di $4{.}000\,\text{rpm}$ padahal aplikasi hanya membutuhkan $1{.}500\,\text{rpm}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan Mesin 4-Langkah vs 2-Langkah dalam Parameter Kinerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan kinerja mesin 4-langkah ($k=2$) dan 2-langkah ($k=1$) secara kuantitatif menggunakan persamaan daya, BMEP, <em>delivery ratio</em>, dan BSFC.</p>

  <details>
  <summary><h3>A. Pengaruh faktor siklus k=1 vs k=2 terhadap daya dan torsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan mesin 2-langkah secara teoretis mampu menghasilkan daya hingga dua kali lipat pada $V_d$ dan $N$ yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan daya dua tipe mesin tanpa mengabaikan perbedaan nilai BMEP nyatanya.</p>
  <h4>Poin bahasan</h4><p>Mesin 2-langkah: 1 langkah daya per putaran ($k=1$); mesin 4-langkah: 1 langkah daya per 2 putaran ($k=2$); kenyataan praktis rasio daya aktual umumnya $1{,}3$–$1{,}7\times$ bukan $2{,}0\times$ karena rugi pembilasan dan BMEP lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\text{BP}_{2\text{T}}}{\text{BP}_{4\text{T}}} = 2 \cdot \frac{\text{BMEP}_{2\text{T}}}{\text{BMEP}_{4\text{T}}}$ pada $V_d$ dan $N$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti faktor $k$ dari $2$ menjadi $1$ pada rumus daya Bab 5C -> kalikan dengan rasio BMEP aktual masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin 4-langkah memiliki $\text{BMEP} = 10\,\text{bar}$ dan mesin 2-langkah kecil memiliki $\text{BMEP} = 7\,\text{bar}$ pada $V_d$ dan $N$ identik, maka rasio dayanya adalah $2 \times (7/10) = 1{,}40\times$ (bukan $2{,}0\times$!). Latihan: hitung BMEP yang harus dicapai mesin 2-langkah $250\,\text{cm}^3$ untuk menyamai daya mesin 4-langkah $500\,\text{cm}^3$ ber-$\text{BMEP} = 11\,\text{bar}$ pada RPM sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter kinerja, bukan mekanika lubang <em>port</em> rinci. Rujukan: Heywood (2018), bab 1 & bab 6.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali rumus Bab 1C dan Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengklaim mesin 2-langkah pasti tepat dua kali lebih bertenaga daripada mesin 4-langkah.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi pengisian mesin 2-langkah: delivery ratio dan trapping efficiency</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter pengganti $\eta_v$ yang digunakan untuk menilai pembilasan (<em>scavenging</em>) mesin 2-langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa udara yang benar-benar terperangkap di silinder ketika katup masuk dan buang terbuka bersamaan.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>delivery ratio</em> ($\Lambda$), <em>trapping efficiency</em> ($\eta_{tr}$), dan <em>scavenging efficiency</em> ($\eta_{sc}$); fenomena <em>short-circuiting</em> udara segar langsung ke knalpot.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Lambda = \frac{m_{a,\text{masuk}}}{\rho_{a,i} V_{d,1}}$, $\eta_{tr} = \frac{m_{a,\text{terperangkap}}}{m_{a,\text{masuk}}}$, dan efisiensi pengisian efektif adalah $\eta_{ch} = \Lambda \cdot \eta_{tr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur aliran udara masuk total untuk $\Lambda$ -> estimasi fraksi yang lolos ke knalpot untuk mendapat $\eta_{tr}$ -> kalikan keduanya untuk massa udara siap bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mesin 2-langkah memiliki $\Lambda = 1{,}15$ (memasukkan udara berlebih $15\%$) tetapi $\eta_{tr} = 0{,}72$ ($28\%$ terbuang ke knalpot), maka udara yang benar-benar tersedia untuk pembakaran hanya $\eta_{ch} = 1{,}15 \times 0{,}72 = 0{,}828$ ($82{,}8\%$)! Latihan: hitung konsekuensi pemborosan bahan bakar jika bensin ikut tercampur sebelum <em>short-circuiting</em> terjadi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometri saluran bilas <em>loop/uniflow</em> CFD. Rujukan: Heywood (2018), bab 6.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan parameter pengisian terhadap $\eta_v$ mesin 4-langkah (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\Lambda > 1$ sebagai bukti bahwa seluruh udara berlebih tersebut terbakar di ruang bakar.</p>
  </details>

  <details>
  <summary><h3>C. Dampak pembilasan terhadap BSFC dan emisi bahan bakar tak terbakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab BSFC mesin 2-langkah karburator jauh lebih boros daripada mesin 4-langkah maupun 2-langkah injeksi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin 2-langkah modern beralih ke injeksi langsung (<em>direct injection</em>) atau diesel pembilasan udara murni.</p>
  <h4>Poin bahasan</h4><p>Kehilangan campuran bahan bakar segar (<em>short-circuiting</em>) pada 2-langkah karburator; perbaikan drastis ketika hanya udara murni yang dipakai membilas (seperti mesin diesel kapal besar 2-langkah).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila $20\%$ campuran udara-bensin terbuang saat pembilasan, maka konsumsi bahan bakar spesifik naik oleh faktor $1/0{,}80 = 1{,}25$ ($+25\%$ lebih boros!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan apakah bahan bakar masuk bersama udara bilas (karburator) atau disuntikkan sesudah lubang buang tertutup (DI/CI) -> evaluasi BSFC.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin 2-langkah karburator memiliki BSFC sekitar $350$–$450\,\text{g/(kW}\cdot\text{h)}$ ($\eta_{f,b} \approx 20$–$24\%$). Sebaliknya, mesin diesel 2-langkah besar pembilasan <em>uniflow</em> mencapai efisiensi termal $> 50\%$ (BSFC $< 170\,\text{g/(kW}\cdot\text{h)}$!). Latihan: hitung $\eta_{f,b}$ jika BSFC diesel laut $165\,\text{g/(kW}\cdot\text{h)}$ ($Q_{LHV} = 42{,}5\,\text{MJ/kg}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pelumasan campur oli (<em>premix</em>). Rujukan: Pulkrabek (2014), bab 1 & bab 5.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan BSFC Bab 8 dengan arsitektur siklus.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan seluruh mesin 2-langkah sebagai mesin boros berteknologi lama dengan mengabaikan mesin diesel 2-langkah maritim.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan rugi gesek dan efisiensi mekanik 4T vs 2T</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kontribusi <em>valvetrain</em> dan rugi pemompaan kedua konfigurasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami keunggulan efisiensi mekanik mesin 2-langkah akibat ketiadaan mekanisme katup kompleks.</p>
  <h4>Poin bahasan</h4><p>Tidak ada langkah isap/buang khusus piston pada 2-langkah (rugi <em>valvetrain</em> berkurang atau nol pada <em>ported</em>); namun pada mesin kecil ada rugi pompa <em>crankcase</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena daya rem per siklus kerja lebih sering (setiap putaran), pada kapasitas sama rugi gesek bantalan relatif lebih kecil terhadap daya keluar sehingga $\eta_m$ mesin 2-langkah sering cukup kompetitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sumber rugi mekanik (katup & pompa <em>crankcase</em>/blower bilas) -> evaluasi rasio $\text{FMEP}/\text{IMEP}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel 2-langkah dilengkapi <em>blower</em> pembilasan: daya parasitik <em>blower</em> langsung dikurangkan dari IP, bekerja serupa rugi PMEP pada mesin 4-langkah. Latihan: sebutkan dua komponen <em>valvetrain</em> yang tidak ada pada mesin bensin 2-langkah <em>port-scavenged</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail pelumasan dinding berlubang <em>port</em> tidak dibahas. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin 2-langkah tidak memiliki rugi pemompaan sama sekali.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria pemilihan praktis antara 4-langkah dan 2-langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan berbasis parameter kinerja untuk memilih arsitektur siklus sesuai aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan alasan gergaji mesin memakai 2T, mobil memakai 4T, dan kapal kargo raksasa memakai 2T diesel.</p>
  <h4>Poin bahasan</h4><p>Tiga ceruk dominan: (1) alat genggam ultra-ringan (2T bensin: $\text{kW/kg}$ tinggi); (2) transportasi darat/genset menengah (4T: BSFC rendah & emisi bersih); (3) kapal kargo/pembangkit raksasa (2T diesel <em>uniflow</em>: efisiensi puncak & putaran rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan berdasarkan kombinasi $\text{kg/kW}$, $\text{BSFC}$, regulasi emisi, dan kompleksitas pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan rasio daya-berat vs efisiensi bahan bakar vs orientasi kerja (miring/terbalik).</p>
  <h4>Contoh &amp; latihan</h4><p>Gergaji mesin menuntut orientasi kerja $360^\circ$ dan berat sekecil mungkin, sehingga mesin 2T unggul mutlak. Mobil penumpang menuntut emisi rendah dan BSFC hemat di berbagai beban, sehingga mesin 4T unggul. Latihan: tentukan pilihan siklus untuk drone jarak jauh berdaya $2\,\text{kW}$ beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pertimbangan kinerja teknik mesin. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju neraca energi makroskopis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih mesin 2T karburator untuk kendaraan komuter harian tanpa memperhitungkan emisi HC dan BSFC.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Neraca Energi Makroskopis dan Korelasi Kinerja Lintas Beban</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup gambaran fisik dengan neraca energi global mesin ($\dot{Q}_{\text{in}} = \text{BP} + \dot{Q}_{\text{pendingin}} + \dot{Q}_{\text{knalpot}} + \dot{Q}_{\text{lain}}$) untuk memahami ke mana seluruh panas bahan bakar pergi.</p>

  <details>
  <summary><h3>A. Persamaan neraca energi tunak mesin secara menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan hukum pertama termodinamika sistem terbuka pada seluruh batas mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi energi yang menjadi daya rem, panas pendingin, gas buang, dan kerugian tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Input $\dot{m}_f Q_{LHV}$; keluaran berguna BP; kerugian ke cairan pendingin ($\dot{Q}_w$), gas buang ($\dot{Q}_e$), minyak pelumas ($\dot{Q}_{\text{oil}}$), dan radiasi/pembakaran tak sempurna ($\dot{Q}_{\text{misc}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_f Q_{LHV} = \text{BP} + \dot{Q}_w + \dot{Q}_e + \dot{Q}_{\text{oil}} + \dot{Q}_{\text{misc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur seluruh laju alir dan $\Delta T$ (pendingin, oli, gas buang) -> hitung tiap suku dalam $\text{kW}$ -> verifikasi jumlah seluruh suku $= 100\%$ energi masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bensin pada beban menengah ($\dot{Q}_{\text{in}} = 100\,\text{kW}$): $\text{BP} = 30\,\text{kW}$ ($30\%$), $\dot{Q}_w = 25\,\text{kW}$ ($25\%$), $\dot{Q}_e = 35\,\text{kW}$ ($35\%$), $\dot{Q}_{\text{oil + misc}} = 10\,\text{kW}$ ($10\%$). Latihan: hitung laju aliran cairan pendingin ($\text{L/s}$) jika $\Delta T = 8\,{}^\circ\text{C}$ dan $c_p = 3{,}9\,\text{kJ/(kg}\cdot\text{K)}$, $\rho = 1{.}050\,\text{kg/m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan radiator secara detail (cakupan Buku 18 dan Perpindahan Kalor). Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 langsung ke Buku 18 (<em>Pendingin, Pelumas, dan Temperatur</em>).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan sebagian panas gesek (FP) yang akhirnya keluar bersama air pendingin atau oli pelumas (tidak dihitung dua kali!).</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan fraksi neraca energi bensin vs diesel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan distribusi energi tipikal antara mesin SI dan mesin CI pada beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin diesel membutuhkan sistem pendingin yang lebih kompak per kW daya yang dihasilkan.</p>
  <h4>Poin bahasan</h4><p>Bensin tipikal: BP $25$–$35\%$, pendingin $20$–$30\%$, knalpot $30$–$40\%$; Diesel tipikal: BP $35$–$45\%$, pendingin $18$–$25\%$, knalpot $25$–$35\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena efisiensi konversi termal diesel lebih tinggi (akibat $r_c$ besar dan campuran kurus), panas buang per kW daya rem ($\dot{Q}_w / \text{BP}$) lebih kecil dibanding mesin bensin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio $\dot{Q}_w / \text{BP}$ kedua mesin -> tafsirkan dampaknya terhadap beban radiator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada keluaran sama $\text{BP} = 100\,\text{kW}$: mesin bensin ($\eta=30\%, q_w=25\%$) melepas panas pendingin $(25/30)\times 100 = 83{,}3\,\text{kW}$. Mesin diesel ($\eta=40\%, q_w=20\%$) hanya melepas $(20/40)\times 100 = 50{,}0\,\text{kW}$! Latihan: hitung rasio energi gas buang terhadap BP untuk kedua mesin.</p>
  <h4>Batas Cakupan</h4><p>Angka merupakan kisaran tipikal beban penuh dan berubah pada beban rendah. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8B dan 14A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin berdaya sama otomatis membutuhkan kapasitas radiator identik tanpa melihat $\eta_{f,b}$.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran distribusi energi dari beban penuh ke beban rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan drastis persentase kerugian saat mesin berpindah dari WOT ke putaran <em>idle</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa fraksi panas ke pendingin dan gesek membesar secara relatif di beban ringan.</p>
  <h4>Poin bahasan</h4><p>Saat beban turun, $\text{BP} \to 0$ sementara suhu gas & putaran mesin tetap menimbulkan rugi panas dinding dan gesek -> fraksi $\dot{Q}_w/\dot{Q}_{\text{in}}$ melonjak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi <em>idle</em>, $\eta_{f,b} = 0\%$ sehingga $100\%$ energi bahan bakar terbuang menjadi panas ke sistem pendingin, oli, dan knalpot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan neraca energi dalam nilai absolut ($\text{kW}$) sekaligus nilai relatif ($\%$) pada $100\%, 50\%,$ dan $10\%$ beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Di $100\%$ beban ($\dot{Q}_{\text{in}} = 200\,\text{kW}$), $\text{BP} = 64\,\text{kW}$ ($32\%$) dan $\dot{Q}_w = 48\,\text{kW}$ ($24\%$). Di $15\%$ beban ($\dot{Q}_{\text{in}} = 45\,\text{kW}$), $\text{BP} = 9{,}6\,\text{kW}$ ($21\%$) dan $\dot{Q}_w = 18\,\text{kW}$ ($40\%$!). Latihan: tafsirkan mengapa mobil sering sulit cepat panas di cuaca dingin saat hanya <em>idle</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus pemanasan transien. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan perilaku efisiensi mekanik beban rendah pada Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengira persentase kehilangan panas pendingin konstan $25\%$ di seluruh titik peta mesin.</p>
  </details>

  <details>
  <summary><h3>D. Peran daya gesek (FP) dalam neraca energi keseluruhan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghindari penghitungan ganda (<em>double counting</em>) antara FP dan rugi pendingin/oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami ke mana energi mekanik yang hilang akibat gesek akhirnya berubah.</p>
  <h4>Poin bahasan</h4><p>Daya gesek (FP) pada akhirnya berubah seluruhnya menjadi panas di oli pelumas dan dinding silinder (lalu masuk ke $\dot{Q}_w$ atau $\dot{Q}_{\text{oil}}$); karenanya FP <em>tidak</em> ditambahkan lagi ke persamaan neraca energi eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara internal: $\text{IP} = \text{BP} + \text{FP}$. Secara batas luar: panas FP sudah termasuk di dalam $\dot{Q}_w + \dot{Q}_{\text{oil}} + \dot{Q}_{\text{misc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar batas kontrol volume mesin dengan tegas -> jika memakai batas luar (mengukur $\dot{Q}_w, \dot{Q}_{\text{oil}}$), jangan tambahkan FP lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perhitungan amatir menjumlahkan $\text{BP}(30) + \text{FP}(6) + \dot{Q}_w(25) + \dot{Q}_e(35) + \dot{Q}_{\text{misc}}(10) = 106\%$ dan bingung mengapa melampaui $100\%$! Begitu FP yang terhitung ganda dihapus, total tepat $100\%$. Latihan: sebutkan di bagian mana panas gesek bantalan poros engkol keluar dari mesin.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan konsistensi batas kontrol volume termodinamika. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan umum pada neraca energi Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kolom FP sebagai keluaran terpisah di atas panas oli dan air pendingin dalam diagram Sankey.</p>
  </details>

  <details>
  <summary><h3>E. Validasi silang antara parameter kinerja dan neraca energi</h3></summary>
  <p><strong>Catatan:</strong> Membangun prosedur pengecekan kewajaran data uji dengan mencocokkan BSFC, $\eta_v$, AFR, dan neraca panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendeteksi kesalahan sensor laju bahan bakar atau udara dari ketidakcocokan neraca energi.</p>
  <h4>Poin bahasan</h4><p>Pengujian identitas $\dot{m}_a / \dot{m}_f = \text{AFR}$ (cek terhadap sensor <em>wideband lambda</em>); penjumlahan neraca energi harus menutup dalam toleransi $\pm 5\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih penutupan (<em>energy balance residual</em>) $= \frac{\dot{Q}_{\text{in}} - (\text{BP} + \dot{Q}_w + \dot{Q}_e + \dot{Q}_{\text{oil}})}{\dot{Q}_{\text{in}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\dot{m}_f$ dari BSFC dan BP -> bandingkan dengan $\dot{m}_a / \text{AFR}_{\lambda}$ -> cek penutupan neraca energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor aliran udara membaca $\dot{m}_a = 0{,}050\,\text{kg/s}$, sensor lambda membaca $\text{AFR} = 14{,}7$, maka bahan bakar seharusnya $3{,}40\,\text{g/s}$ ($12{,}24\,\text{kg/h}$). Bila sensor bahan bakar membaca $18\,\text{kg/h}$, ada kesalahan kalibrasi sebesar $+47\%$! Latihan: identifikasi penyebab jika penutupan neraca energi bernilai negatif ($-12\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonsiliasi data statistik berbasis kuadrat terkecil. Rujukan: Ferguson & Kirkpatrick (2015), bab 1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur audit pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil hitung efisiensi termal $58\%$ pada mesin bensin tua tanpa melakukan cek silang data sensor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Audit Kinerja Mesin, dan Studi Kasus Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh rumus kinerja Buku 17 ke dalam satu alur kerja perhitungan lengkap, dua studi kasus terpadu, daftar periksa audit 10 butir, dan transisi menuju Buku 18.</p>

  <details>
  <summary><h3>A. Alur kerja terpadu evaluasi kinerja mesin dari data mentah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh rangkaian analisis mulai dari geometri hingga neraca energi dalam tujuh tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengolah satu set data uji bangku secara mandiri hingga menghasilkan laporan kinerja terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: geometri ($V_d, r_c, \bar{S}_p$); 2: daya & torsi (BP, BMEP); 3: indikator & gesek (IMEP, PMEP, FMEP, $\eta_m$); 4: bahan bakar & udara (BSFC, $\eta_{f,b}$, AFR, $\eta_v$); 5: koreksi ambien ($c_f$); 6: evaluasi <em>timing</em> & $r_c$; 7: neraca energi & cek silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran akhir wajib memenuhi identitas: $\text{BMEP} = \eta_m \cdot \text{IMEP}_n$ dan $\eta_{f,b} = \eta_m \cdot \eta_{f,i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan berurutan tahap 1–7 -> simpan presisi tinggi pada perhitungan antara -> lakukan verifikasi silang sebelum menyajikan ringkasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan tujuh tahap memastikan setiap angka dalam laporan (mis. daya puncak $110\,\text{kW}$, $\text{BMEP}=11{,}5\,\text{bar}$, $\text{BSFC}=245\,\text{g/(kW}\cdot\text{h)}$) konsisten secara termodinamika. Latihan: petakan parameter wajib yang hilang jika laporan hanya mencantumkan BP dan $N$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jadwal pengujian durabilitas ratusan jam. Rujukan: Heywood (2018); Pulkrabek (2014).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh isi Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung $\eta_{f,b}$ tanpa memverifikasi satuan $Q_{LHV}$ atau kondisi ambien.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus terpadu I: mesin bensin 4-silinder 2,0 L</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan penuh satu titik beban puncak pada mesin SI <em>naturally aspirated</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melihat angka saling terhubung antar seluruh rumus inti Buku 17.</p>
  <h4>Poin bahasan</h4><p>Input: 4-silinder 4-langkah ($k=2$), $B=86\,\text{mm}, S=86\,\text{mm}$, $N=4{.}500\,\text{rpm}$, $T=190\,\text{N}\cdot\text{m}$, $\text{IMEP}_n=14{,}2\,\text{bar}$, $\dot{m}_a=0{,}078\,\text{kg/s}$, $\rho_{a,i}=1{,}18\,\text{kg/m}^3$, $\text{AFR}=13{,}5$, $Q_{LHV}=44\,\text{MJ/kg}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung: $V_d = 1{,}998\,\text{L}$, $\bar{S}_p = 12{,}90\,\text{m/s}$, $\text{BP} = 89{,}54\,\text{kW}$, $\text{BMEP} = 11{,}95\,\text{bar}$, $\eta_m = 11{,}95/14{,}2 = 84{,}1\%$, $\dot{m}_f = 0{,}078/13{,}5 = 5{,}778\,\text{g/s} = 20{,}80\,\text{kg/h}$, $\text{BSFC} = 232{,}3\,\text{g/(kW}\cdot\text{h)}$, $\eta_{f,b} = 35{,}2\%$, $\eta_v = 88{,}2\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan perhitungan bertahap -> periksa dua jalur $\text{BMEP}$ -> periksa kewajaran $\eta_m$, $\eta_v$, dan $\eta_{f,b}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil lengkap konsisten: $\text{IP}_n = 89{,}54/0{,}8415 = 106{,}4\,\text{kW}$, $\text{FP} = 16{,}86\,\text{kW}$, $\text{FMEP} = 2{,}25\,\text{bar}$, $\text{ISFC} = 195{,}5\,\text{g/(kW}\cdot\text{h)}$, $\eta_{f,i} = 41{,}9\%$. Latihan: hitung ulang daya dan $\text{BSFC}$ jika $\eta_v$ turun menjadi $0{,}80$ pada $\eta_{f,b}$ dan AFR yang sama.</p>
  <h4>Batas Cakupan</h4><p>Nilai input merupakan contoh sintetis rekayasa yang berada dalam rentang realistis mesin modern. Rujukan: Heywood (2018), bab 2.</p>
  <h4>Keterkaitan</h4><p>Integrasi praktis Bab 2, 4, 5, 6, 8, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\text{BMEP}$ dalam $\text{bar}$ langsung dalam rumus $\text{BP}$ tanpa mengalikan $10^5$ ke Pascal.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus terpadu II: mesin diesel 4-silinder 3,0 L turbocharged</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alur hitung yang sama pada mesin CI <em>turbocharged</em> untuk melihat perbedaan khas terhadap mesin SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan secara kuantitatif karakteristik BMEP, AFR, $\eta_{v,\text{amb}}$, dan BSFC diesel.</p>
  <h4>Poin bahasan</h4><p>Input: 4-silinder 4-langkah ($k=2$), $V_d = 3{,}00\,\text{L}$, $N = 2{.}400\,\text{rpm}$, $\text{BP} = 105\,\text{kW}$, $\text{FMEP} = 1{,}80\,\text{bar}$, $\dot{m}_f = 21{,}0\,\text{kg/h}$, $Q_{LHV} = 42{,}5\,\text{MJ/kg}$, $\dot{m}_a = 0{,}140\,\text{kg/s}$, $\rho_{\text{amb}} = 1{,}18\,\text{kg/m}^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung: $\text{BMEP} = 120(105{.}000)/(0{,}003\times 2{.}400) = 1{,}75\,\text{MPa} = 17{,}50\,\text{bar}$, $\text{IMEP}_n = 19{,}30\,\text{bar}$, $\eta_m = 90{,}7\%$, $T = 417{,}8\,\text{N}\cdot\text{m}$, $\text{BSFC} = 200{,}0\,\text{g/(kW}\cdot\text{h)}$, $\eta_{f,b} = 42{,}4\%$, $\text{AFR} = 0{,}140/(21/3600) = 24{,}0$, $\eta_{v,\text{amb}} = 197{,}7\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tingginya $\eta_{v,\text{amb}} > 100\%$ akibat <em>turbocharger</em> serta AFR kurus ($24:1$) dibanding bensin.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski RPM jauh lebih rendah ($2{.}400$ vs $4{.}500$), torsi diesel ($417{,}8\,\text{N}\cdot\text{m}$) lebih dari dua kali lipat mesin bensin kasus I berkat $V_d$ lebih besar dan $\text{BMEP} = 17{,}5\,\text{bar}$ dari induksi paksa! Latihan: hitung $\text{FP}$ (kW) dan $\text{IP}_n$ (kW) mesin diesel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian emisi partikulat (DPF) atau SCR. Rujukan: Ferguson & Kirkpatrick (2015), bab 1 & bab 8.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap Studi Kasus I (Subbab 18B).</p>
  <h4>Kesalahan umum</h4><p>Menyebut angka $\eta_{v,\text{amb}} = 198\%$ sebagai kesalahan perhitungan karena lupa mesin memakai <em>turbocharger</em>.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa 10 butir audit perhitungan kinerja mesin</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen audit cepat sebelum laporan uji atau desain diserahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan cacat faktor 2, satuan, atau ketidakwajaran fisik dalam hitungan detik.</p>
  <h4>Poin bahasan</h4><p>10 butir: (1) nilai $k=2$ atau $k=1$; (2) satuan SI konsisten ($\text{Pa}, \text{m}^3, \text{W}$); (3) konversi $N$ rpm vs rev/s; (4) $V_d$ total vs 1-silinder; (5) basis $\text{IMEP}_n$ vs $\text{IMEP}_g$; (6) basis $\eta_{v,\text{amb}}$ vs $\eta_{v,\text{man}}$; (7) satuan $Q_{LHV}$ MJ/kg vs kJ/kg; (8) rentang realistis $\text{BMEP}, \eta_m, \eta_{f,b}$; (9) koreksi ambien SAE sesuai tipe mesin; (10) neraca energi bebas <em>double counting</em> FP.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap butir diverifikasi dengan status LULUS / PERBAIKI beserta angka bukti singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit butir 1–10 pada setiap lembar hasil -> perbaiki segera jika butir 1, 2, 4, atau 7 gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit cepat pada tugas menemukan $\text{BMEP} = 23{,}9\,\text{bar}$ pada mesin bensin NA harian dan $\text{ISFC} > \text{BSFC}$. Perbaikan butir 1 ($k=2$) dan butir 5 langsung meluruskan seluruh tabel. Latihan: audit salah satu spesifikasi brosur mobil yang tersedia secara daring dengan cek konsistensi $T, N, \text{BP}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit keselamatan ruang uji mesin. Rujukan: Heywood (2018); SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat kendali mutu akhir Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil akhir perhitungan hanya berdasarkan satu rumus tanpa verifikasi silang dua jalur.</p>
  </details>

  <details>
  <summary><h3>E. Peta transisi menuju Buku 18 dan rumpun terkait</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan hubungan Buku 17 dengan buku berikutnya serta batas disiplin yang telah dijaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tahu ke mana melangkah untuk mempelajari sistem pendingin, pelumas, termodinamika siklus, dan dinamika mekanik.</p>
  <h4>Poin bahasan</h4><p>Transisi langsung ke Buku 18 (<em>Mesin Tetap Sehat: Pendingin, Pelumas, dan Temperatur</em>) yang menangani panas $\dot{Q}_w$ dan $\dot{Q}_{\text{oil}}$; rujukan mundur ke Buku 13 (siklus ideal) dan Buku 14 (bahan bakar); rujukan samping ke Kinematika Mesin dan Getaran Mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterkaitan fisik langsung: $\dot{Q}_w$ dan $\dot{Q}_{\text{oil}}$ yang muncul pada Bab 17 Buku 17 menjadi beban desain utama radiator dan sirkuit pelumasan pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar rujukan utama (Heywood 2018; Pulkrabek 2014; Ferguson & Kirkpatrick 2015; SAE J1349 2025) sebagai panduan baca lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji kesiapan masuk ke Buku 18, pastikan Anda dapat menghitung berapa $\text{kW}$ panas yang wajib dibuang oleh sistem pendingin pada beban puncak mesin $100\,\text{kW}$ dari data $\eta_{f,b}$ dan fraksi $\dot{Q}_w/\dot{Q}_{\text{in}}$. Latihan: sebutkan satu dampak kenaikan temperatur pendingin dari $90\,{}^\circ\text{C}$ ke $115\,{}^\circ\text{C}$ terhadap $\eta_v$ dan batas <em>knock</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail perancangan komponen pendingin/pelumas (ranah Buku 18). Rujukan: Heywood (2018); Pulkrabek (2014); Ferguson & Kirkpatrick (2015); SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mencari panduan pemilihan kode viskositas oli SAE/API mendalam atau penyeimbangan <em>counterweight</em> di dalam Buku 17.</p>
  </details>

</details>
