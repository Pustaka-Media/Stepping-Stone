<h1>Surge, Stall, dan Getaran: Ketika Rotor Tidak Sehat</h1>

<h2>Daftar Bab Buku 81</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ketidakstabilan dinamis aerodinamis dan dinamika rotor pada turbomachinery industri (kompresor sentrifugal/aksial, turbin gas, turbin uap): fisika siklus <em>surge</em> (histeresis tekanan–aliran), <em>rotating stall</em> (sel tunggal dan multi-sel), frekuensi lewat sudu (<em>blade passing frequency</em>/BPF), getaran subsinkron (<em>oil whirl/whip</em>, <em>steam/gas whirl</em>), pengantar dinamika rotor (kecepatan kritis, <em>unbalance</em>, <em>shaft bow</em>), pengaruh bantalan jurnal dan perapat terhadap stabilitas, pemantauan kondisi (<em>trend</em> dan spektrum dasar), penyeimbangan lapangan (<em>field balancing</em>), serta studi kasus kegagalan nyata kompresor pipa dan turbin gas. Strategi pengendalian anti-<em>surge</em> dan operasi stasiun kompresor aksial dibahas pada Buku 80; teori getaran mekanik umum dan analisis spektrum lanjutan ada pada rumpun Getaran Mekanik; buku ini tidak membahas program <em>predictive maintenance</em> penuh (milik rumpun Perawatan Prediktif dan Condition Monitoring) maupun analisis elemen hingga rotor-bantalan tiga dimensi.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
<li><strong>[S-1]</strong> ISO. (2022). <em>ISO 20816-3:2022 — Mechanical vibration — Measurement and evaluation of machine vibration — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min</em> (menggantikan ISO 10816-3). <a href="https://cdn.standards.iteh.ai/samples/78311/30f79c7c3eca41c1ad7b4321a447bd39/ISO-20816-3-2022.pdf">https://cdn.standards.iteh.ai/samples/78311/30f79c7c3eca41c1ad7b4321a447bd39/ISO-20816-3-2022.pdf</a></li>
<li><strong>[S-2]</strong> ISO. (2016). <em>ISO 21940-11:2016 — Mechanical vibration — Rotor balancing — Part 11: Procedures and tolerances for rotors with rigid behaviour</em> (dengan Amd 1:2022; menggantikan ISO 1940-1:2003). <a href="https://cdn.standards.iteh.ai/samples/54074/7b5d6915d7e74d65818f33e1aadf70cb/ISO-21940-11-2016.pdf">https://cdn.standards.iteh.ai/samples/54074/7b5d6915d7e74d65818f33e1aadf70cb/ISO-21940-11-2016.pdf</a></li>
<li><strong>[S-3]</strong> American Petroleum Institute. (2020/2021). <em>API Standard 670: Machinery Protection Systems</em> (edisi ke-6; ringkasan teknis Emerson). <a href="https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf">https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf</a></li>
<li><strong>[S-4]</strong> American Petroleum Institute. (2005, R2010; ditarik 20 Mei 2025 — rujukan tutorial historis). <em>API Publication 684: API Standard Paragraphs Rotordynamic Tutorial</em>. <a href="https://www.intertekinform.com/en-au/standards/api-684-2005-r2010-97107_saig_api_api_2630340/">https://www.intertekinform.com/en-au/standards/api-684-2005-r2010-97107_saig_api_api_2630340/</a></li>
<li><strong>[S-5]</strong> Dixon, S. L., &amp; Hall, C. A. (2013/2014). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (edisi ke-7). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-415954-9. <a href="https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9">https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9</a></li>
</ul>


<details>
<summary><h2>Bab 1: Peta Ketidakstabilan Dinamis pada Turbomachinery</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ragam gangguan dinamis aerodinamis dan mekanis pada rotor mesin berputar berkecepatan tinggi beserta batas kajian terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Klasifikasi gangguan aerodinamis versus mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gaya eksitasi yang lahir dari aliran fluida dengan gaya dari ketidaksempurnaan massa, poros, atau bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik dasar ketidakstabilan aerodinamis (<em>surge</em>, <em>rotating stall</em>, BPF) dan mekanis (<em>unbalance</em>, <em>bow</em>, <em>oil whirl</em>).</p>
  <h4>Poin bahasan</h4><p>Sumber energi eksitasi: aliran fluida tak tunak (<em>flow-induced</em>) vs energi rotasi poros (<em>self-excited/forced synchronous</em>); perbedaan tanda frekuensi (subsinkron, sinkron 1X, harmonik 2X/3X, frekuensi tinggi BPF). [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>1X: frekuensi putar poros ($f_r = N/60$ Hz); subsinkron: $f \lt f_r$; supersinkron: $f \gt f_r$. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel klasifikasi gejala berdasarkan rasio frekuensi $f/f_r$ dan sensitivitas terhadap beban proses vs kecepatan putar. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 9.000 rpm ($f_r = 150\text{ Hz}$) yang bergetar kuat pada 63 Hz ($0,42\text{X}$) menunjukkan eksitasi subsinkron (kandidat <em>oil whirl</em> atau <em>rotating stall</em>), bukan ketidakseimbangan massa. Latihan: klasifikasikan frekuensi 150 Hz, 300 Hz, dan 2.400 Hz (16 sudu) ke dalam kategori eksitasi masing-masing. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pengendalian katup <em>recycle</em> anti-<em>surge</em> (milik Buku 80).</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka taksonomi untuk seluruh Bab 2–22.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua getaran tinggi sebagai <em>unbalance</em> tanpa memeriksa apakah frekuensi dominannya sinkron atau subsinkron.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi siklus ketidakstabilan: stall, mild surge, deep surge</h3></summary>
  <p><strong>Catatan:</strong> Rentang tingkat keparahan gangguan aliran ketika debit jatuh melewati puncak kurva head–flow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala, skala ruang, dan dampak energi antara <em>rotating stall</em>, <em>mild surge</em>, dan <em>deep surge</em>.</p>
  <h4>Poin bahasan</h4><p><em>Rotating stall</em> bersifat lokal/azimutal (rata-rata aliran tetap maju); <em>mild surge</em> berosilasi aksial kecil tanpa pembalikan aliran total; <em>deep surge</em> membalikkan aliran massa secara penuh dengan dentuman tekanan dan gaya dorong aksial besar. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi <em>surge</em> Helmholtz ($f_H \approx 0,5\text{--}10\text{ Hz}$); frekuensi <em>rotating stall</em> ($\approx 0,2\text{--}0,8\text{X}$). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tingkat keparahan dari amplitudo pulsasi tekanan buang ($\Delta P/P$) dan ada-tidaknya aliran balik melalui sensor suhu isap/tekan. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: osilasi tekanan $\pm 2\%$ tanpa kenaikan suhu isap berarti <em>mild surge</em> atau <em>rotating stall</em>, sedangkan penurunan tekanan buang drastis disertai lonjakan suhu isap menunjukkan <em>deep surge</em>. Latihan: urutkan risiko kerusakan mekanis ketiga fenomena dari paling ringan ke paling fatal. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain katup <em>blow-off</em> atau tuning PID anti-<em>surge</em> (milik Buku 80).</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis detail <em>surge cycle</em> pada Bab 2–3 dan <em>rotating stall</em> pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompresor masih aman selama tekanan buang rata-rata terlihat stabil padahal <em>rotating stall</em> sedang menggetarkan sudu.</p>
  </details>
  <details>
  <summary><h3>C. Peran standar ISO 20816-3, ISO 21940-11, dan API 670</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar industri yang menjadi bahasa bersama untuk tingkat getaran, keseimbangan rotor, dan proteksi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi masing-masing standar internasional dalam menilai kesehatan rotor turbomachinery.</p>
  <h4>Poin bahasan</h4><p>ISO 20816-3:2022 (evaluasi getaran mesin industri >15 kW, 120–30.000 rpm; menggantikan ISO 10816-3); ISO 21940-11:2016 (toleransi penyeimbangan rotor kaku); API 670 edisi ke-6 (proteksi kontinu); API 684 (tutorial historis dinamika rotor, ditarik 20 Mei 2025). [S-1], [S-2], [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Zona evaluasi A, B, C, D pada ISO 20816-3; kelas mutu keseimbangan G (mm/s) pada ISO 21940-11. [S-1], [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih standar rujukan sesuai besaran yang diukur: getaran rumah bantalan (ISO 20816-3), sisa ketidakseimbangan bengkel (ISO 21940-11), atau ambang trip poros (API 670). [S-1], [S-2], [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor sentrifugal 12.000 rpm termasuk dalam cakupan ISO 20816-3:2022 (maks. 30.000 rpm), bukan lagi ISO 10816-3 lama yang berhenti di 15.000 rpm. Latihan: sebutkan perbedaan utama antara evaluasi ISO 20816-3 dan proteksi trip API 670. [S-1], [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan pasal lengkap standar berhak cipta ataupun ISO 20816-2 turbin pembangkit >40 MW.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan angka evaluasi sepanjang Bab 12–21.</p>
  <h4>Kesalahan umum</h4><p>Mengutip API 684 sebagai standar aktif mengikat tanpa menyebut statusnya sebagai rujukan tutorial historis.</p>
  </details>
  <details>
  <summary><h3>D. Dampak ekonomi dan keselamatan ketidakstabilan rotor</h3></summary>
  <p><strong>Catatan:</strong> Mengapa getaran tak terkendali jauh lebih mahal daripada biaya pemantauan dan keseimbangan preventif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai rantai kerusakan mekanis (kelelahan sudu, keausan bantalan, kerusakan perapat) akibat operasi tidak stabil berkepanjangan.</p>
  <h4>Poin bahasan</h4><p>Beban siklik tinggi memicu <em>high-cycle fatigue</em> (HCF) pada akar sudu; <em>deep surge</em> memukul bantalan aksial hingga leleh; kegagalan <em>dry gas seal</em> dapat memicu kebakaran gas hidrokarbon; waktu henti tak terencana (<em>unplanned outage</em>) jutaan dolar. [S-3], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>HCF (<em>high-cycle fatigue</em>): kegagalan lelah akibat jutaan siklus tegangan rendah–menengah dari pulsasi fluida. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi matriks risiko konsekuensi (keselamatan, lingkungan, produksi, biaya perbaikan) saat mesin beroperasi di Zona C atau D ISO 20816-3. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retak lelah pada satu sudu rotor kompresor aksial akibat operasi berkepanjangan di dekat <em>rotating stall</em> dapat menghancurkan seluruh deret sudu dalam hitungan detik. Latihan: identifikasi 3 jalur bahaya keselamatan saat <em>deep surge</em> terjadi pada kompresor gas alam. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi valuasi asuransi pabrik atau manajemen risiko korporat.</p>
  <h4>Keterkaitan</h4><p>Memotivasi disiplin diagnostik kondisi pada Bab 15–17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin terus berjalan di Zona D ISO 20816-3 hingga akhir jadwal produksi tanpa batas waktu penghentian.</p>
  </details>
  <details>
  <summary><h3>E. Posisi buku terhadap Buku 80 dan rumpun getaran mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga garis batas tegas antara fisika ketidakstabilan turbomachinery dengan rekayasa kontrol anti-<em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pembagian bahasan agar pembaca tidak bingung antara peran Buku 80, Buku 81, dan buku getaran umum.</p>
  <h4>Poin bahasan</h4><p>Buku 80 berfokus pada kompresor aksial, kurva SCL/SLL, katup daur ulang, dan operasi stasiun; Buku 81 fokus pada fisika <em>surge cycle</em>, <em>rotating stall</em>, BPF, subsinkron, dinamika rotor, bantalan/perapat, dan <em>field balancing</em>; buku Getaran Mekanik membahas teori umum getaran 1/2/MDOF. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan silang: Buku 80 (strategi kendali) ↔ Buku 81 (fisika ketidakstabilan & dinamika rotor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan panduan navigasi bab untuk memilih bagian yang langsung menjawab masalah teknis di lapangan. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang ingin menghitung kapasitas $C_v$ katup <em>recycle</em> membuka Buku 80, sedangkan yang menganalisis pita samping BPF atau orbit poros berbentuk angka delapan membuka Buku 81. Latihan: petakan 4 kasus teknis ke buku rujukan yang tepat. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kurikulum analisis spektrum getaran mendalam atau manajemen perawatan prediktif penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman struktur seluruh Bab 2–22.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah resonansi kecepatan kritis hanya dengan menyetel ulang margin garis anti-<em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>F. Data minimum untuk investigasi rotor tidak sehat</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan bukti terukur yang tepat sebelum menyimpulkan akar penyebab getaran atau <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar data proses, mekanis, dan getaran wajib untuk mengawali diagnosis kegagalan turbomachinery.</p>
  <h4>Poin bahasan</h4><p>Riwayat perubahan proses ($P_1, P_2, T_1, T_2, \dot{V}, N$); sinyal <em>buffered</em> probe X–Y dan <em>keyphasor</em>; tren suhu pad bantalan dan posisi aksial; catatan perawatan/alignment terakhir; kondisi lingkungan dan komposisi gas. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Buffered output</em>: sinyal mentah tegangan AC+DC dari monitor API 670 yang aman disambungkan ke penganalisis portabel. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa pra-analisis untuk memastikan sampel waktu kejadian direkam pada laju pencuplikan cukup tinggi (minimal 2,56× frekuensi tertinggi yang diamati). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan menyimpan posisi aksial dan tekanan buang secara sinkron dengan sinyal getaran sering membuat tim gagal membedakan antara lonjakan <em>surge</em> dan sentuhan <em>rubbing</em> lokal. Latihan: sebutkan 5 parameter paling penting yang harus dicatat saat kompresor mengalami <em>trip</em> getaran tinggi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data sejarawan pabrik (<em>data historian</em>) berbasis awan.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada analisis kasus nyata di Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan membongkar mesin hanya dari tangkapan layar satu nilai <em>overall</em> RMS tanpa riwayat tren dan konteks proses.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Siklus Surge dan Histeresis Tekanan–Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme sistemik terjadinya <em>surge</em>, mengapa lintasan pemulihannya membentuk lingkaran histeresis, dan peran volume pipa.</p>
  <details>
  <summary><h3>A. Kriteria kemiringan kurva dan ketidakstabilan statis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa operasi di sebelah kiri puncak kurva tekanan–aliran memicu gangguan tumbuh sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara kemiringan positif kurva kompresor ($\partial \Delta P/\partial \dot{m} \gt 0$) dan hilangnya redaman aerodinamis sistem.</p>
  <h4>Poin bahasan</h4><p>Pada sisi kanan puncak ($\partial \Delta P/\partial \dot{m} \lt 0$), gangguan aliran mengecil otomatis (stabil statis); pada sisi kiri puncak ($\partial \Delta P/\partial \dot{m} \gt 0$), penurunan aliran mengurangi tekanan yang dihasilkan sehingga gas hilir mendorong balik lebih kuat (tidak stabil). [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$S_C = \frac{\partial \Delta P_c}{\partial \dot{m}}$: kemiringan kurva kompresor; $S_L = \frac{\partial \Delta P_L}{\partial \dot{m}}$: kemiringan kurva beban/katup. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi syarat stabilitas statis ($S_C \lt S_L$) dan dinamis pada titik kerja di dekat puncak kurva kompresor. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor masih bisa stabil sedikit di kiri puncak jika katup beban hilir sangat curam ($S_L$ lebih positif dari $S_C$), namun ketidakstabilan dinamis segera menyusul bila volume pipa cukup besar. Latihan: gambarkan gangguan $+\delta \dot{m}$ di sisi kanan dan kiri puncak kurva. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kestabilan matriks Jacobian untuk jaringan pipa majemuk.</p>
  <h4>Keterkaitan</h4><p>Fondasi langsung bagi model Greitzer pada Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik batas <em>surge</em> selalu jatuh tepat pada titik kemiringan nol tanpa memperhitungkan sifat dinamis pipa.</p>
  </details>
  <details>
  <summary><h3>B. Siklus histeresis tekanan–aliran pada bidang P–Q</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompresor tidak langsung pulih begitu laju aliran dinaikkan sedikit melewati batas awal <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan empat fase siklus <em>deep surge</em> (penurunan aliran → aliran balik/kolaps tekanan → pemulihan aliran maju → pengisian ulang tekanan).</p>
  <h4>Poin bahasan</h4><p>Lintasan searah/berlawanan jarum jam pada bidang $(\dot{m}, \Pi)$; adanya perbedaan jalur antara saat masuk ke <em>surge</em> dan saat keluar dari <em>surge</em> (<em>hysteresis loop</em>) akibat jeda pengosongan dan pengisian energi elastis gas di <em>plenum</em>. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta Q_{hyst}$: lebar pita histeresis laju aliran antara titik mulai dan titik pulih <em>surge</em>. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri satu siklus penuh di peta $(\dot{m}, \Pi)$ dan tandai di fase mana torsi poros dan gaya dorong aksial mencapai nilai ekstrem. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor mulai mengalami <em>surge</em> pada $Q = 22\text{ m}^3/\text{s}$, jatuh ke aliran balik $-8\text{ m}^3/\text{s}$, kemudian membutuhkan bukaan aliran maju melewati $26\text{ m}^3/\text{s}$ sebelum tekanan stabil kembali—selisih $4\text{ m}^3/\text{s}$ adalah efek histeresis. Latihan: jelaskan mengapa operator harus membuka katup lebih lebar daripada titik awal kejadian untuk keluar dari <em>surge</em>. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gesekan dinding saluran balik tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis energi <em>plenum</em> pada Bab 2C dan dinamika pemulihan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghentikan <em>surge</em> dengan menggeser laju aliran hanya kembali ke tepat 1–2% di atas titik pemicu awal.</p>
  </details>
  <details>
  <summary><h3>C. Model Greitzer dan parameter B tak berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana satu bilangan tak berdimensi memisahkan perilaku <em>rotating stall</em> dari <em>surge</em> penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan parameter Greitzer ($B$) sebagai perbandingan antara gaya inersia aliran dalam kompresor dan kelenturan pegas gas di <em>plenum</em>.</p>
  <h4>Poin bahasan</h4><p>Model <em>lumped-parameter</em> Greitzer terdiri dari saluran kompresor (inersia $\propto L_c/A_c$), volume <em>plenum</em> (kompresibilitas $\propto V_p$), dan katup beban (<em>throttle</em>); nilai $B$ rendah cenderung jatuh ke <em>rotating stall</em> stabil, sedangkan $B$ tinggi memicu <em>surge</em> periodik besar. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$B = \frac{U}{2 \omega_H L_c} = \frac{U}{2 a} \sqrt{\frac{V_p}{A_c L_c}}$; $\omega_H = a \sqrt{\frac{A_c}{V_p L_c}}$: frekuensi sudut Helmholtz. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $B$ dan $f_H = \omega_H/(2\pi)$ dari kecepatan ujung sudu $U$, kecepatan suara $a$, volume pipa keluar $V_p$, luas penampang $A_c$, dan panjang saluran efektif $L_c$. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $U=260\text{ m/s}$, $a=345\text{ m/s}$, $V_p=12\text{ m}^3$, $A_c=0,18\text{ m}^2$, $L_c=1,6\text{ m}$, diperoleh $f_H = 5,32\text{ Hz}$ dan $B = \frac{260}{690}\sqrt{\frac{12}{0,288}} = 2,43$ (jauh di atas ambang tipikal ~0,8, sehingga sistem sangat rentan <em>deep surge</em>). Latihan: hitung ulang $B$ jika $V_p$ dipangkas menjadi $2\text{ m}^3$. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan sistem persamaan diferensial nonlinier Greitzer dengan metode Runge–Kutta.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran pipa hilir dengan frekuensi osilasi <em>surge</em> pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menilai stabilitas kompresor hanya dari geometri rotor tanpa memperhitungkan volume gas terperangkap $V_p$ di sistem perpipaan.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kompresibilitas gas dan suhu terhadap frekuensi surge</h3></summary>
  <p><strong>Catatan:</strong> Mengapa frekuensi dentuman <em>surge</em> berubah ketika berat molekul gas atau suhu berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi Helmholtz $f_H$ terhadap variasi kecepatan suara lokal $a = \sqrt{\gamma Z R_u T / MW}$.</p>
  <h4>Poin bahasan</h4><p>Gas ringan (mis. hidrogen, metana) memiliki $a$ jauh lebih besar sehingga frekuensi $f_H$ lebih tinggi dan parameter $B$ lebih kecil dibanding gas berat (mis. propana, CO₂) pada geometri pipa sama. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$a \propto \sqrt{T / MW}$; $f_H \propto a$; $B \propto U/a$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan parameter $B$ dan $f_H$ antara operasi udara ($MW=29$) dan gas propana ($MW=44$) pada kompresor yang diuji dengan gas substitusi. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $MW$ naik dari 18 ke 36 (lipat dua) pada suhu sama, kecepatan suara turun faktor $1/\sqrt{2} \approx 0,707$, sehingga frekuensi <em>surge</em> melambat tetapi nilai $B$ naik 41%—risiko <em>deep surge</em> membesar tajam! Latihan: evaluasi implikasinya saat menguji kompresor dengan gas inert berat di pabrik. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gas basah dua fasa dengan kecepatan suara campuran.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan efek berat molekul pada peta kompresor di Buku 80.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompresor yang tidak mengalami <em>deep surge</em> saat uji udara ringan otomatis aman pada gas hidrokarbon berat.</p>
  </details>
  <details>
  <summary><h3>E. Peran redaman sistem dan pemicu eksternal menuju surge</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana gangguan kecil di luar kompresor bisa mendorong titik operasi melewati batas stabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pemicu eksternal transien yang memicu masuknya kompresor ke dalam siklus histeresis <em>surge</em>.</p>
  <h4>Poin bahasan</h4><p>Gangguan pemicu: penutupan katup proses mendadak, tersumbatnya <em>demister/filter</em>, lonjakan tekanan jaringan hilir, penurunan rpm mendadak akibat gangguan listrik, atau kegagalan <em>check valve</em>. [S-3], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gangguan lokal melampaui margin stabilitas dinamis sebelum redaman sistem sempat meredamnya. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penelusuran mundur 30 detik sebelum puncak pertama <em>surge</em> untuk menemukan apakah pemicu berasal dari perubahan sisi isap, sisi tekan, atau kecepatan penggerak. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan frekuensi jaringan listrik sesaat atau <em>voltage dip</em> 15% menurunkan torsi motor sehingga rpm merosot dan kompresor melintasi batas <em>surge</em> dalam tempo kurang dari satu detik. Latihan: sebutkan 3 gangguan sisi hilir yang paling sering memicu <em>surge</em>. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain perangkat keras sistem anti-<em>surge</em> (dibahas di Buku 80).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan kerusakan mekanis akibat <em>surge</em> pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan cacat aerodinamis pabrik setiap kali terjadi <em>surge</em> tanpa memeriksa riwayat gangguan listrik dan katup hilir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Beban Dinamis dan Kerusakan Akibat Surge</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi gaya tekanan, gaya dorong aksial, lonjakan termal, dan dampak mekanis yang menghantam rotor saat <em>surge</em> berlangsung.</p>
  <details>
  <summary><h3>A. Pembalikan gaya dorong aksial (axial thrust reversal)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa bantalan tekan (<em>thrust bearing</em>) hampir selalu menjadi korban pertama <em>deep surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kolapsnya beda tekanan lintas rotor membalikkan arah gaya dorong aksial dalam hitungan milidetik.</p>
  <h4>Poin bahasan</h4><p>Pada kondisi normal, gaya gas mendorong rotor ke arah isap (diimbangi <em>balance piston</em>); saat <em>deep surge</em>, tekanan keluar jatuh sementara aliran berbalik sehingga gaya dorong berayun keras antara bantalan aktif dan bantalan inaktif. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{axial}(t) = F_{impeller}(t) - F_{balance}(t)$: dapat melompat melampaui kapasitas desain bantalan tekan. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis rekaman posisi aksial ($\Delta z$) dan suhu pad aktif/inaktif selama kejadian <em>surge</em> untuk mendeteksi terjadinya benturan atau keausan dini bantalan. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 3 siklus <em>deep surge</em>, pergeseran aksial rotor bolak-balik $\pm 0,35\text{ mm}$ sudah cukup menggesek lapisan tipis logam <em>babbitt</em> pada kerah bantalan tekan dan menaikkan suhu pad di atas 120 °C. Latihan: jelaskan mengapa bantalan aksial inaktif juga wajib dipantau dengan RTD. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan hidrostatik ketebalan film minyak pada bantalan aksial.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan bahasan bantalan jurnal dan aksial pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bantalan tekan yang selamat dari satu kali <em>surge</em> pasti tetap utuh tanpa memeriksa celah aksial (<em>axial float</em>).</p>
  </details>
  <details>
  <summary><h3>B. Pulsasi tekanan dan getaran rangka rumah kompresor</h3></summary>
  <p><strong>Catatan:</strong> Efek palu tekanan (<em>pressure hammer</em>) pada flensa pipa, perapat poros, dan baut fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai magnitudo beban kejut siklik yang timbul selama dentuman <em>surge</em> terhadap struktur mekanis kompresor.</p>
  <h4>Poin bahasan</h4><p>Lonjakan $\Delta P$ berosilasi menimbulkan gelombang kejut rendah-frekuensi pada pipa isap/tekan, guncangan torsi pada kopling/gearbox, serta risiko retak lelah pada las pipa cabang kecil (<em>small-bore piping</em>/SBP) seperti tap instrumen. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo tegangan dinamis berbanding lurus dengan pulsa tekanan $\Delta P_{surge}$ dan rasio resonansi struktural pipa. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi visual pipa cabang instrumen kecil (tap $\Delta P$, selang oli, termowell) segera setelah terjadi insiden <em>surge</em> berat. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa transmisi mengalami keretakan pada las <em>vent valve</em> 3/4 inci setelah beberapa kali dentuman <em>surge</em> berfrekuensi 4 Hz yang beresonansi dengan frekuensi alami pipa cabang. Latihan: sebutkan 3 komponen kecil paling rentan patah akibat getaran <em>surge</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan modal elemen hingga (FEA) rangka fondasi beton.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol inspeksi pasca-kejadian pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Fokus memeriksa hanya rotor utama pasca-<em>surge</em> dan melewatkan pemeriksaan keretakan pada pipa cabang kecil.</p>
  </details>
  <details>
  <summary><h3>C. Lonjakan suhu gas buang dan bahaya thermal shock</h3></summary>
  <p><strong>Catatan:</strong> Pemanasan ulang gas yang bolak-balik melintasi impeller atau sudu rotor selama <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung percepatan kenaikan suhu internal akibat aliran bolak-balik yang menguras daya poros tanpa memindahkan gas keluar.</p>
  <h4>Poin bahasan</h4><p>Setiap siklus <em>surge</em> memampatkan kembali gas panas yang sama; suhu gas di dalam <em>casing</em> dapat melonjak puluhan derajat per detik, mengancam sifat mekanis sudu aluminium/baja, O-ring elastomer, serta perapat <em>dry gas seal</em>. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$dT/dt \propto \dot{W}_s / (m_{gas,trap} c_v)$: laju kenaikan suhu adiabatik gas terperangkap. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tren suhu gas isap dan tekan ($T_1, T_2$) dengan resolusi tinggi (1 detik) untuk menilai apakah batas suhu material atau elastomer terlampaui selama kejadian. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan suhu 40 °C di sisi isap dalam beberapa detik menjadi bukti kuat adanya <em>backflow</em> panas dari <em>deep surge</em> yang mengancam <em>dry gas seal</em>. Latihan: jelaskan mengapa O-ring elastomer pada kartrid DGS peka terhadap lonjakan suhu mendadak. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas grafik suhu–tegangan mulur (<em>creep</em>) paduan turbin gas suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan DGS pada Bab 13 dengan kasus kegagalan kompresor Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang batas alarm suhu buang terlalu lambat atau berbasis rata-rata 1 menit sehingga gagal menangkap lonjakan termal <em>surge</em>.</p>
  </details>
  <details>
  <summary><h3>D. Beban kejut torsi pada kopling dan drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Dampak ayunan cepat beban aerodinamis terhadap poros penghubung, kopling diafragma, dan roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kolaps dan pulihnya aliran pada <em>surge</em> menghasilkan torsi kejut yang mengancam integritas <em>drivetrain</em>.</p>
  <h4>Poin bahasan</h4><p>Saat aliran kolaps ke nol/balik, beban torsi kompresor merosot drastis lalu melonjak naik kembali saat aliran pulih—menciptakan pulsa torsi dinamis beberapa kali lipat torsi nominal pada kopling dan <em>gearbox</em>. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_{peak} / \tau_{rated}$: faktor pengali torsi kejut selama transisi aliran balik. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda-tanda kelonggaran baut kopling, jejak selip pada pasak (<em>keyway</em>), atau kelelahan gigi <em>gearbox</em> jika riwayat mencatat beberapa kali <em>deep surge</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut kopling fleksibel kompresor sentrifugal ditemukan retak geser setelah serangkaian kejadian <em>surge</em> di stasiun pipa yang dipicu gangguan katup. Latihan: sebutkan dua komponen <em>drivetrain</em> yang wajib diinspeksi pasca-<em>surge</em> berulang. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis frekuensi pribadi getaran torsional penuh (<em>Campbell diagram torsional</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan mekanisme kegagalan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap torsi berlebih hanya dapat berasal dari korsleting motor listrik, padahal <em>deep surge</em> juga memicu impuls torsi besar.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi inspeksi pasca-surge (return-to-service gate)</h3></summary>
  <p><strong>Catatan:</strong> Aturan keputusan kapan kompresor boleh dinyalakan kembali setelah mengalami <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria lulus-henti pemeriksaan mekanis sebelum mengizinkan <em>restart</em> pasca-insiden <em>deep surge</em>.</p>
  <h4>Poin bahasan</h4><p>Wajib cek: jumlah dan intensitas siklus <em>surge</em>; tren getaran radial/aksial dan tegangan celah probe API 670; suhu & posisi aksial bantalan tekan; aliran <em>primary vent</em> DGS; pemeriksaan visual/boroskop bila durasi panjang atau terdengar bunyi gesekan. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol <em>Return-to-Service</em>: Hijau (cek tren normal) → Kuning (boroskop & cek DGS) → Merah (buka <em>casing</em>/overhaul). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan gerbang keputusan berbasis bukti: larang <em>restart</em> paksa tanpa mengetahui pemicu awal dan memverifikasi tidak adanya peningkatan getaran residu saat <em>slow roll</em>. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila aliran <em>primary vent</em> DGS naik permanen 3 kali lipat seusai insiden <em>surge</em>, mesin berstatus Merah dan wajib diperbaiki kartrid perapatnya sebelum dinyalakan kembali. Latihan: susun daftar periksa 5 poin pasca-<em>surge</em> untuk tim operasi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan laporan investigasi resmi kegagalan material laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda kerusakan (Bab 3) dengan studi kasus nyata (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol <em>reset</em> dan langsung melakukan <em>restart</em> berulang-ulang setelah setiap kali <em>trip surge</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mekanisme Rotating Stall (Sel Tunggal dan Multi-Sel)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ketidakstabilan aliran azimutal lokal di dalam lorong sudu yang sering menjadi pendahulu <em>surge</em> atau pemakan kelelahan sudu.</p>
  <details>
  <summary><h3>A. Pembentukan dan perambatan sel stall di lorong sudu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa zona aliran terpisah (<em>stalled cell</em>) justru berputar mengelilingi rotor lebih lambat dari kecepatan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pergeseran insidensi Emmons yang menyebabkan sel <em>stall</em> merambat dari satu sudu ke sudu sebelahnya.</p>
  <h4>Poin bahasan</h4><p>Saat satu saluran mengalami separasi aliran dan terhambat, fluida dibelokkan ke dua saluran tetangga: saluran di sisi berlawanan arah putar mengalami kenaikan insidensi (ikut <em>stall</em>), sedangkan sisi searah putar turun insidensinya (pulih)—sehingga sel <em>stall</em> tampak bergerak mundur terhadap rotor dan berputar lambat ke arah putar poros pada kerangka diam. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_{cell} \approx (0,2\text{--}0,8)\,\omega_r$: kecepatan sudut perambatan sel <em>stall</em> pada kerangka diam (<em>stationary frame</em>). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan frekuensi eksitasi yang diterima sudu berputar ($f_{blade} = (\omega_r - \omega_{cell})/(2\pi)$) versus sensor diam di dinding <em>casing</em> ($f_{casing} = \omega_{cell}/(2\pi)$). [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rotor berputar $100\text{ Hz}$ dengan sel tunggal berputar pada $45\text{ Hz}$ searah rotor, probe <em>casing</em> membaca $45\text{ Hz}$ ($0,45\text{X}$), sedangkan tiap sudu rotor dihantam pulsa setiap $100 - 45 = 55\text{ Hz}$. Latihan: hitung frekuensi yang dirasakan sudu jika terdapat 3 sel <em>stall</em> merambat pada $30\%$ kecepatan poros. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan simulasi CFD <em>unsteady RANS / LES</em> pembentukan pusaran ujung sudu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk memahami tanda spektrum <em>rotating stall</em> pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi $0,45\text{X}$ pada spektrum <em>casing</em> sama persis dengan frekuensi kelelahan yang dialami sudu rotor.</p>
  </details>
  <details>
  <summary><h3>B. Stall sel tunggal versus multi-sel dan part-span vs full-span</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ukuran dan pengaruh struktural tiap variasi geometri sel <em>stall</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan <em>part-span</em> vs <em>full-span</em> serta <em>single-cell</em> vs <em>multi-cell rotating stall</em> beserta risiko kelelahannya.</p>
  <h4>Poin bahasan</h4><p><em>Part-span stall</em> biasanya hanya meliputi ujung sudu (tip) pada kompresor aksial kecepatan rendah dengan beberapa sel kecil—memicu getaran sudu namun penurunan tekanan kecil; <em>full-span single-cell</em> memblokir seluruh tinggi sudu, menjatuhkan head tajam, dan memicu histeresis lebar. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_{cells}$: jumlah sel <em>stall</em> azimutal; $f_{casing} = m_{cells} \cdot (\omega_{cell}/\omega_r) \cdot f_r$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan keberadaan beberapa puncak subsinkron harmonik rendah untuk memperkirakan apakah gangguan berupa satu sel besar atau beberapa sel kecil. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2 sel <em>stall</em> kecil yang masing-masing berputar di $0,4\text{X}$ terbaca pada sensor diam sebagai puncak di $0,8\text{X}$ (bahkan dapat tampak di atas $1\text{X}$ bila jumlah sel $\ge 3$!). Latihan: buktikan mengapa 4 sel pada $0,35\text{X}$ muncul di frekuensi $1,40\text{X}$ pada sensor <em>casing</em>. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain <em>casing treatment</em> alur penekan <em>tip stall</em>.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keragaman sinyal subsinkron yang sering disalahartikan sebagai <em>oil whirl</em> pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu puncak frekuensi $1,2\text{X}$ pasti bukan <em>rotating stall</em> tanpa memperhitungkan kemungkinan multi-sel.</p>
  </details>
  <details>
  <summary><h3>C. Histeresis pemulihan rotating stall</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sekali kompresor jatuh ke <em>full-span stall</em>, aliran harus dibuka jauh lebih lebar agar pulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat bistabil antara aliran sehat dan aliran <em>rotating stall</em> serta kaitannya dengan kurva head–flow.</p>
  <h4>Poin bahasan</h4><p>Sel <em>full-span</em> menciptakan defisit energi permanen sehingga bahkan pada bukaan katup sama, kompresor tetap terjebak di cabang kurva lebih rendah hingga aliran dinaikkan cukup jauh di atas titik <em>stall inception</em> awal. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stall inception</em> (masuk) vs <em>stall recovery</em> (pulih): kedua ambang laju aliran terpisah oleh pita histeresis. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai jalur penurunan dan kenaikan aliran secara terpisah pada grafik tekanan buang vs posisi VSV/katup agar fenomena penguncian <em>stall</em> terlihat jelas. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat uji kurva kompresor, <em>stall</em> terjadi di $\phi=0,42$, tetapi sesudah itu kompresor tidak pulih hingga $\phi$ dibuka kembali melewati $0,49$. Latihan: jelaskan mengapa <em>rotating stall</em> yang terkunci pada <em>startup</em> sering tidak memicu alarm <em>surge counter</em> standar. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kopling nonlinier <em>Moore–Greitzer PDE</em>.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fisika histeresis global <em>surge</em> (Bab 2B).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan aliran hanya 2% di atas titik masuk <em>stall</em> dan menyangka masalah mekanis terjadi karena getaran tidak kunjung reda.</p>
  </details>
  <details>
  <summary><h3>D. Rotating stall pada impeller dan difusor kompresor sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa tidak hanya kompresor aksial—kompresor sentrifugal berdifusor pun rentan <em>rotating stall</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan <em>inducer stall</em> pada impeller dan <em>vaneless/vaned diffuser stall</em> pada kompresor sentrifugal industri.</p>
  <h4>Poin bahasan</h4><p>Pada kompresor sentrifugal bertekanan tinggi dengan <em>vaneless diffuser</em> lebar, sudut aliran keluar impeller menjadi terlalu tangensial pada aliran rendah sehingga terbentuk pita balik lokal yang berputar (frekuensi khas sangat rendah: $0,05\text{--}0,35\text{X}$); berbeda dari <em>impeller stall</em> yang lazim di $0,5\text{--}0,8\text{X}$. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{diff}$: sudut aliran masuk difusor (diukur dari tangensial); ambang kritis khas $\alpha_{diff} \lt 10^\circ\text{--}15^\circ$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rentang frekuensi subsinkron rendah ($0,05\text{--}0,35\text{X}$) sebagai petunjuk awal untuk memeriksa kemungkinan <em>vaneless diffuser rotating stall</em> pada kompresor sentrifugal. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor reinjeksi gas 10.500 rpm ($175\text{ Hz}$) menunjukkan getaran subsinkron stabil $28\text{ Hz}$ ($0,16\text{X}$) yang muncul hanya saat aliran turun di bawah 78% desain—ciri klasik <em>diffuser rotating stall</em>. Latihan: sebutkan satu cara modifikasi geometri untuk menggeser batas <em>diffuser stall</em> ke kiri (mis. mempersempit lebar difusor/<em>pinching</em>). [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sudut logam bilah <em>vaned diffuser</em> secara CFD.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci diagnosis studi kasus kompresor pipa gas pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira getaran subsinkron $0,15\text{X}$ selalu bersumber dari bantalan jurnal dan mengganti bantalan berulang kali tanpa memeriksa aliran difusor.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketidakseragaman aliran masuk (inlet distortion)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana siku pipa rapat, kotoran filter, atau posisi VSV tidak seragam memicu <em>stall</em> dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak distorsi profil kecepatan dan pusaran masuk terhadap penurunan margin stabilitas rotor.</p>
  <h4>Poin bahasan</h4><p>Distorsi tekanan total atau kecepatan pada setengah sektor lingkaran menurunkan aliran lokal di sektor tersebut hingga memicu <em>spike-type stall inception</em> lebih dini daripada kurva katalog vendor. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>DC(60) atau indikator distorsi tekanan total sektor $\Delta P_{0}/q_{in}$. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa panjang pipa lurus di hulu nosel isap, kondisi pelurus aliran (<em>flow straightener</em>), dan keseragaman sudut setiap sudu VSV bila <em>stall</em> muncul lebih dini dari peta pabrik. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keberadaan siku 90° tepat 1,5 diameter di depan nosel masuk kompresor menciptakan zona kecepatan rendah yang memicu <em>stall</em> 6% lebih awal dari data uji pabrik. Latihan: sebutkan dua pemeriksaan fisik termudah di jalur isap saat margin <em>stall</em> menyusut misterius. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengukuran pemetaan Pitot multi-titik 3D di saluran masuk pesawat/jet.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tata letak perpipaan stasiun (Buku 80) dengan fenomena <em>stall</em> dini (Buku 81).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi pipa isap dan filter saat mencari penyebab mengapa <em>rotating stall</em> muncul lebih cepat setelah proyek modifikasi pipa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Identifikasi Rotating Stall dari Sinyal Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur mengenali tanda <em>rotating stall</em> di spektrum getaran, tekanan dinamis, dan posisi poros sebelum disalahartikan sebagai masalah bantalan.</p>
  <details>
  <summary><h3>A. Ciri spektrum FFT dan peta waterfall saat stall</h3></summary>
  <p><strong>Catatan:</strong> Membedakan puncak subsinkron akibat fluida dari puncak pusaran oli (<em>oil whirl</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tampilan puncak subsinkron pada grafik FFT dan <em>waterfall</em> (kecepatan vs frekuensi) selama gangguan <em>rotating stall</em>.</p>
  <h4>Poin bahasan</h4><p>Munculnya puncak energi diskrit pada $0,1\text{--}0,8\text{X}$ yang sensitif terhadap perubahan debit/beban proses; bila laju aliran dinaikkan sedikit, puncak melemah dan menghilang mendadak; berbeda dari <em>oil whip</em> yang terkunci pada frekuensi kritis rotor pertama ($f_{cr1}$). [S-3], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi $f/f_r$: <em>diffuser stall</em> ($0,05\text{--}0,35\text{X}$), <em>impeller/axial stall</em> ($0,4\text{--}0,8\text{X}$). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji diagnostik aman dengan membuka sedikit katup <em>recycle</em> (menaikkan aliran 5–10%) sambil memantau spektrum subsinkron: bila amplitudo langsung lenyap, sumber hampir pasti aerodinamis. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 8.400 rpm ($140\text{ Hz}$) memiliki puncak tajam $21\text{ Hz}$ ($0,15\text{X}$) yang hilang seketika saat aliran dinaikkan dari $82\%$ ke $90\%$—konfirmasi <em>rotating stall</em> difusor. Latihan: bandingkan respons terhadap kenaikan rpm dan kenaikan aliran antara <em>rotating stall</em> dan <em>oil whip</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma <em>windowing Hanning</em> atau pemrosesan sinyal FFT lanjut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pembandingan terhadap <em>oil whirl/whip</em> pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rentang frekuensi FFT hanya mulai dari $10\text{ Hz}$ ke atas sehingga puncak <em>diffuser stall</em> frekuensi sangat rendah (mis. $5\text{--}8\text{ Hz}$) terpotong tak terlihat.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran tekanan dinamis (casing dynamic pressure)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sensor tekanan piezoelektrik cepat di dinding <em>casing</em> mendeteksi <em>stall</em> jauh lebih jernih dari sensor getaran rumah bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan pemasangan sensor tekanan dinamis berpasangan untuk menghitung jumlah sel dan kecepatan putar <em>stall</em>.</p>
  <h4>Poin bahasan</h4><p>Dua sensor tekanan cepat yang dipasang pada jarak sudut $\Delta \theta$ di sekeliling lingkaran difusor/stator menangkap jeda fase $\Delta \phi$ gelombang tekanan; dari $\Delta \phi$ dan $\Delta \theta$ jumlah sel $m = \Delta\phi/\Delta\theta$ dapat dihitung langsung. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_{cells} = \frac{\Delta \phi}{\Delta \theta}$ (dalam radian atau derajat); arah fase menentukan arah perambatan sel. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis beda fase antara dua sensor tekanan cepat (mis. berjarak $\Delta \theta = 45^\circ$ atau $90^\circ$) pada frekuensi puncak subsinkron untuk menentukan jumlah sel <em>stall</em>. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua sensor tekanan berjarak $90^\circ$ mengukur beda fasa $90^\circ$ pada puncak $32\text{ Hz}$, maka terdapat $m=1$ sel tunggal; jika beda fasa $180^\circ$, terdapat $m=2$ sel. Latihan: hitung beda fasa untuk 3 sel pada jarak sudut $60^\circ$. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain amplifier muatan piezoelektrik suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan diagnostik lapangan untuk memverifikasi teori Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai <em>transmitter</em> tekanan proses lambat untuk mencoba menangkap sinyal <em>rotating stall</em> puluhan Hertz.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku orbit poros dan precession direction</h3></summary>
  <p><strong>Catatan:</strong> Melihat gerak dua dimensi poros di dalam bantalan jurnal saat didorong oleh gaya <em>rotating stall</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arah presesi maju (<em>forward whirl</em>) dan mundur (<em>backward whirl</em>) pada orbit poros tersaring (<em>filtered orbit</em>).</p>
  <h4>Poin bahasan</h4><p><em>Rotating stall</em> berputar searah poros sehingga menghasilkan gaya eksitasi subsinkron berpresesi maju (<em>forward precession</em>); orbit total tampak membentuk pita bergerigi atau kelopak berulang (<em>looping orbit</em>) yang sulit stabil. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Forward precession</em> (arah orbit = arah putar poros) vs <em>backward precession</em> (sering indikasi <em>rubbing</em>). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil rekaman X–Y simultan dengan sinyal <em>keyphasor</em> lalu periksa posisi titik <em>blank-bright spot</em> pada orbit subsinkron tersaring untuk mengonfirmasi arah presesi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: orbit yang menampilkan 2 simpul putaran kecil per satu revolusi <em>keyphasor</em> mengindikasikan komponen subsinkron dekat $0,5\text{X}$ mendominasi getaran. Latihan: sebutkan ciri pembeda orbit <em>rubbing</em> dibanding orbit <em>rotating stall</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan plot <em>full spectrum</em> kompleks untuk pemisahan komponen maju/mundur secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan orbit gangguan mekanis pada Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis orbit poros tanpa tanda acuan <em>keyphasor</em> sehingga arah presesi dan hubungan fase tidak dapat ditentukan.</p>
  </details>
  <details>
  <summary><h3>D. Pembedaan modal-type versus spike-type stall inception</h3></summary>
  <p><strong>Catatan:</strong> Dua jalan berbeda yang dilalui kompresor sebelum jatuh ke <em>rotating stall</em> penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan tanda awal gelombang panjang (<em>modal waves</em>) dan gangguan pendek lokal (<em>spikes</em>) menjelang <em>stall</em>.</p>
  <h4>Poin bahasan</h4><p><em>Modal-type</em> berkembang perlahan puluhan revolusi sebagai gelombang harmonik keliling amplitudo kecil—relatif mudah dideteksi dini; <em>spike-type</em> muncul mendadak dari gangguan ujung sudu dalam 3–5 revolusi—membutuhkan respons cepat. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Warning time</em>: puluhan–ratusan revolusi (modal) vs hanya beberapa revolusi (spike). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati jejak waktu tekanan masuk sesaat sebelum masuk <em>stall</em> untuk mengenali apakah terjadi pertumbuhan sinusoidal bertahap atau lonjakan impuls singkat. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor aksial kecepatan tinggi bertekanan ujung tinggi umumnya mengalami <em>spike-type inception</em> sehingga peringatan 1–2 detik sebelum <em>stall</em> sulit mengandalkan reaksi manual operator. Latihan: jelaskan konsekuensi <em>spike-type</em> bagi penetapan margin kontrol anti-<em>surge</em>. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang algoritma kontrol aktif pencegah <em>stall</em> (<em>active stall control</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar pemahaman keamanan margin operasi.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan alarm operator visual berbasis tren lambat untuk mendeteksi <em>spike-type stall</em>.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemisahan rotating stall versus gangguan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa praktis untuk menghindari salah diagnosis yang berujung pembongkaran mesin tak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan matriks multi-parameter (frekuensi, sensitivitas debit, posisi aksial, suhu, suara) untuk memastikan penyebab subsinkron.</p>
  <h4>Poin bahasan</h4><p>Perbandingan sistematis: <em>rotating stall</em> vs <em>oil whirl</em> vs <em>oil whip</em> vs <em>seal/steam whirl</em> vs <em>rubbing</em>; parameter pembeda utama: apakah frekuensi melacak rpm, apakah hilang saat beban/aliran dinaikkan, dan lokasi fisik sumber getaran. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji sensitivitas <em>flow-change test</em> dan <em>speed-change test</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi minimal 3 kolom matriks secara serempak sebelum menyimpulkan akar masalah untuk manajemen pabrik. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak subsinkron yang tetap terkunci di $58\text{ Hz}$ meskipun rpm dinaikkan dari $8.500$ ke $10.000\text{ rpm}$ dan tidak hilang saat <em>recycle</em> dibuka mengarah ke <em>oil whip</em>/instabilitas rotor, bukan <em>rotating stall</em>. Latihan: susun satu alur uji cepat 10 menit untuk memisahkan keduanya. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi fisik bantalan saat overhaul.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan penutup blok <em>stall</em> (Bab 4–5) sebelum masuk ke BPF (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan hanya dari satu rasio frekuensi $f/f_r$ tanpa melakukan uji korelasi parameter proses.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Blade Passing Frequency (BPF) dan Eksitasi Aerodinamis Harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas getaran frekuensi tinggi akibat interaksi periodik antara baris sudu berputar dan sudu diam/<em>volute tongue</em>.</p>
  <details>
  <summary><h3>A. Perhitungan BPF dan harmoniknya pada rotor-stator</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jumlah sudu rotor ($Z_R$) dan sudu stator/<em>diffuser vane</em> ($Z_S$) melahirkan pola frekuensi sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>Blade Passing Frequency</em> (BPF), harmoniknya (2×BPF, 3×BPF), serta pita samping modulasi ($\text{BPF} \pm 1\text{X}$).</p>
  <h4>Poin bahasan</h4><p>$\text{BPF} = Z_R \cdot f_r$ (Hz) atau $Z_R \cdot N$ (CPM); setiap kali satu sudu melintas di depan halangan diam (stator/lidah volute), muncul pulsa tekanan lokal; harmonik tinggi mengindikasikan celah terlalu rapat atau ketidaksimetrian profil aliran. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_R$: jumlah sudu rotor/impeller; $Z_S$: jumlah sudu stator/<em>diffuser vane</em>; $f_r$: frekuensi putar (Hz). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung BPF dan 2×BPF, lalu periksa apakah terdapat pita samping $\pm 1\text{X}$ atau $\pm 2\text{X}$ yang menandakan eksentrisitas rotor terhadap <em>casing</em>. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor sentrifugal 11.400 rpm ($f_r = 190\text{ Hz}$) dengan 15 sudu impeller menghasilkan $\text{BPF} = 15 \times 190 = 2.850\text{ Hz}$ dan $2\times\text{BPF} = 5.700\text{ Hz}$. Latihan: hitung BPF dan pita samping $\pm 1\text{X}$ untuk kompresor aksial 3.000 rpm dengan 48 sudu tingkat pertama. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akustik perambatan bunyi pipa (<em>aeroacoustics</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemeriksaan sensor frekuensi tinggi (akselerometer) di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>proximity probe</em> poros saja untuk mengukur BPF padahal getaran frekuensi tinggi jauh lebih akurat dibaca akselerometer <em>casing</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pita samping (sidebands) dan interaksi eksentrisitas</h3></summary>
  <p><strong>Catatan:</strong> Membaca pesan tersembunyi dari jarak frekuensi puncak kecil di kiri dan kanan BPF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan munculnya <em>sidebands</em> $\text{BPF} \pm k f_r$ sebagai indikator ketidaksejajaran, kelonggaran, atau aliran tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Jika celah radial impeller–difusor tidak sama kelilingnya (poros melengkung, rotor eksentrik, atau <em>casing</em> terdistorsi), amplitudo pulsa BPF termodulasi setiap putaran poros sehingga menciptakan <em>sidebands</em> berjarak $1\text{X}$ atau $2\text{X}$. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-pita samping $\Delta f = f_{mod}$: bila $\Delta f = f_r$, pemicu berputar bersama poros (1X). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fitur <em>zoom spectrum</em> di sekitar BPF untuk mengukur apakah pita samping simetris dan berapakah rasio amplitudo <em>sideband</em> terhadap puncak utama. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan tajam puncak $2.850 \pm 190\text{ Hz}$ ($2.660$ dan $3.040\text{ Hz}$) pasca-overhaul menandakan pemasangan impeller atau difusor sedikit eksentrik terhadap <em>casing</em>. Latihan: tafsirkan bila pita samping justru berjarak $2\times f_r$. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan deret Fourier modulasi amplitudo-frekuensi (AM/FM) secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis BPF dengan deteksi <em>bow/eccentricity</em> pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pita samping karena fokus hanya melihat tinggi puncak BPF tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh jarak celah radial (vane-to-blade gap) dan resonansi sudu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rasio celah rotor–stator yang terlalu sempit memperbesar pulsa tekanan dan bahaya retak lelah sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kompromi antara efisiensi aerodinamika dan amplitudo gaya eksitasi BPF saat mengatur jarak aksial/radial antar-baris sudu.</p>
  <h4>Poin bahasan</h4><p>Semakin sempit jarak aksial antar-baris rotor–stator (atau radial impeller ke <em>volute tongue</em>), semakin tajam jejak (<em>wake</em>) yang menabrak baris berikutnya; bila BPF bertepatan dengan frekuensi pribadi sudu (<em>blade natural frequency</em>), terjadi resonansi kelelahan cepat. [S-4], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Batas umum celah radial impeller–<em>cutwater</em> pompa/kompresor sentrifugal: ~4–8% dari jari-jari impeller (untuk menekan pulsa BPF). [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah BPF atau 2×BPF mendekati frekuensi pribadi sudu terukur di sepanjang rentang kecepatan operasi stasiun. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan kecil tepi luar impeller (<em>impeller trimming</em>) tanpa sengaja memperlebar celah ke lidah <em>volute</em> biasanya justru menurunkan amplitudo BPF secara signifikan. Latihan: sebutkan mengapa kombinasi $Z_R$ dan $Z_S$ yang memiliki faktor persekutuan besar (mis. 12 dan 12) berbahaya secara akustik. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung distribusi tegangan von Mises pada akar sudu saat resonansi.</p>
  <h4>Keterkaitan</h4><p>Langsung berhubungan dengan diagram Campbell sudu pada subbab 6D.</p>
  <h4>Kesalahan umum</h4><p>Memaksimalkan efisiensi dengan merapatkan celah rotor–stator melampaui rekomendasi OEM tanpa memeriksa risiko eksitasi BPF.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar diagram Campbell untuk eksitasi sudu</h3></summary>
  <p><strong>Catatan:</strong> Peta silang untuk memastikan tidak ada perpotongan berbahaya antara frekuensi alami sudu dan harmonik kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca titik potong kritis (<em>crossing</em>) antara garis eksitasi ($k\text{X}$ atau BPF) dengan kurva frekuensi pribadi sudu yang mengeras akibat gaya sentrifugal.</p>
  <h4>Poin bahasan</h4><p>Sumbu mendatar = kecepatan putar (rpm); sumbu vertikal = frekuensi (Hz); garis miring = <em>engine orders</em> (1X, 2X, $Z_S\text{X}$); kurva melandai naik = frekuensi alami sudu (efek <em>centrifugal stiffening</em>). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$f_n(N) = \sqrt{f_{n,0}^2 + \alpha N^2}$: pendekatan pengakuan efek pengerasan sentrifugal pada sudu. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap titik perpotongan di dalam pita kecepatan operasi kontinu (80–105% rpm) beserta <em>separation margin</em> yang dipersyaratkan. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila stator memiliki 24 sudu ($24\text{X}$) dan frekuensi tekuk pertama sudu rotor melintasi $24 \times (6.000/60) = 2.400\text{ Hz}$ tepat pada $6.000\text{ rpm}$, pengoperasian kontinu pada kecepatan itu akan memicu retak lelah cepat. Latihan: sebutkan dua cara desain untuk menggeser perpotongan berbahaya keluar dari pita operasi. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian <em>ping test / modal hammer</em> penuh pada sudu terpasang.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan adanya zona larangan kecepatan (<em>avoidance band</em>) pada mesin penggerak variabel.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi alami sudu saat diam ($f_{n,0}$) tanpa mengoreksi efek pengerasan sentrifugal pada kecepatan kerja.</p>
  </details>
  <details>
  <summary><h3>E. BPF saat operasi off-design dan mendekati choke/stall</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan sudut insidensi memperlebar jejak aliran (<em>wake</em>) dan menaikkan energi BPF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa amplitudo BPF juga dapat melonjak ketika mesin beroperasi jauh dari BEP menuju <em>stonewall</em> atau <em>stall</em>.</p>
  <h4>Poin bahasan</h4><p>Pada kondisi <em>off-design</em>, lapisan batas menebal atau terpisah lokal di tepi belakang sudu sehingga defisit kecepatan <em>wake</em> membesar; hasilnya, amplitudo BPF dan derau pita lebar (<em>broadband noise</em>) meningkat drastis sebagai petunjuk awal ketidaksesuaian aliran. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan <em>broadband floor</em> di sekitar BPF = tanda turbulensi/kavitasi/separasi intensif. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tinggi lantai derau (<em>noise floor</em>) dan BPF pada titik BEP versus beban sangat rendah/tinggi untuk mengenali batas keausan aerodinamis. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan mendadak lantai derau di rentang $1\text{--}5\text{ kHz}$ disertai naiknya BPF pada kompresor aksial menandakan aliran mendekati batas <em>choke</em> (<em>stonewall</em>) atau terjadi erosi tepi sudu. Latihan: bedakan kenaikan BPF murni (harmonik bersih) dari kenaikan lantai derau lebar. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kebisingan semburan supersonik jet (<em>broadband shock noise</em>).</p>
  <h4>Keterkaitan</h4><p>Menyatukan bahasan BPF (Bab 6) dengan pembacaan tren kondisi dasar (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lonjakan BPF selalu disebabkan kerusakan mekanis bantalan padahal sering dipicu operasi terlalu jauh di luar BEP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengantar Dinamika Rotor: Sistem Jeffcott dan Kecepatan Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan model fisik rotor fleksibel, kecepatan kritis lateral, redaman, dan bagaimana pergeseran fase terjadi saat melintasi resonansi.</p>
  <details>
  <summary><h3>A. Model rotor Jeffcott (Laval) satu derajat kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Model paling sederhana namun ampuh untuk memahami perilaku dasar lenturan poros berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami lateral pertama, amplitudo respons ketidakseimbangan, dan rasio redaman sistem poros–cakram.</p>
  <h4>Poin bahasan</h4><p>Satu massa cakram $m$ di tengah poros tak bermassa dengan kekakuan lentur $k$ dan redaman $c$; eksitasi gaya sentrifugal $m e \omega^2$ dari eksentrisitas massa $e$; rasio frekuensi $r = \omega / \omega_n$. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_n = \sqrt{k/m}$ (rad/s); $\zeta = c / (2\sqrt{km})$; $X/e = \frac{r^2}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung amplitudo relatif $X/e$ pada $r = 0,5, 1,0, 2,0$ untuk $\zeta = 0,05$ dan $\zeta = 0,20$ guna melihat peran krusial redaman saat melintasi resonansi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $r=1,0$ (resonansi), jika $\zeta=0,05$ maka $X/e = 10$ (amplitudo 10× eksentrisitas!), sedangkan bila $\zeta=0,20$ turun menjadi $X/e = 2,5$; saat $r \gg 1$ ($r \to \infty$), titik pusat massa mendekati sumbu putar ($X/e \to 1$). Latihan: hitung $N_{cr1}$ dalam rpm jika $k=4\times 10^7\text{ N/m}$ dan $m=400\text{ kg}$. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model matriks elemen hingga banyak simpul (<em>transfer matrix / FEA</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar bagi bahasan kecepatan kritis (7B), <em>unbalance</em> (9), dan bantalan jurnal (12).</p>
  <h4>Kesalahan umum</h4><p>Mengira rotor kaku sempurna pada seluruh mesin industri padahal banyak kompresor sentrifugal/aksial beroperasi di atas $N_{cr1}$ (<em>supercritical rotor</em>).</p>
  </details>
  <details>
  <summary><h3>B. Rotor kaku (subcritical) versus rotor fleksibel (supercritical)</h3></summary>
  <p><strong>Catatan:</strong> Implikasi operasional dan syarat penyeimbangan ketika kecepatan kerja melampaui kecepatan kritis pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku operasi, kebutuhan melewati resonansi, dan margin pemisahan (<em>separation margin</em>) pada kedua kelas rotor.</p>
  <h4>Poin bahasan</h4><p>Rotor kaku bekerja di bawah ~70–80% dari $N_{cr1}$ sehingga bentuk lendutan tetap relatif konstan; rotor fleksibel melewati $N_{cr1}$ (dan kadang $N_{cr2}$) saat <em>startup</em>, sehingga distribusi massa sepanjang poros sangat peka terhadap bentuk ragam getar (<em>mode shape</em>). [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Separation margin</em> (SM): jarak aman minimum antara rentang kecepatan operasi dengan $N_{cr}$ terdekat (bervariasi terhadap faktor penguatan $Q_{amp}$). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa grafik respons tak seimbang terhadap rpm untuk memastikan seluruh rentang kecepatan kerja kontinu berada di luar pita resonansi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 10.000 rpm dengan $N_{cr1} = 4.800\text{ rpm}$ dan $N_{cr2} = 13.500\text{ rpm}$ beroperasi sebagai rotor fleksibel di antara mode 1 dan mode 2, sehingga wajib melintas cepat melewati 4.800 rpm saat <em>startup</em>. Latihan: sebutkan mengapa ISO 21940-11 tidak cukup untuk menyeimbangkan rotor fleksibel penuh. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur penyeimbangan kecepatan tinggi <em>high-speed bunker balancing</em> ISO 21940-12.</p>
  <h4>Keterkaitan</h4><p>Mendasari strategi akselerasi cepat di Buku 80 Bab 12B dan analisis Bode plot Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas kecepatan kritis tanpa memeriksa faktor penguatan $Q_{amp}$ (makin rendah redaman, makin lebar margin pemisahan wajib).</p>
  </details>
  <details>
  <summary><h3>C. Perubahan sudut fasa (phase lag) saat melintasi resonansi</h3></summary>
  <p><strong>Catatan:</strong> Tanda paling sahih yang membuktikan sebuah puncak getaran benar-benar merupakan kecepatan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran fasa dari hampir $0^\circ$ (di bawah resonansi) melewati $90^\circ$ (tepat di resonansi) menuju $180^\circ$ (di atas resonansi).</p>
  <h4>Poin bahasan</h4><p>Di bawah resonansi ($r \ll 1$), titik berat dan titik puncak getaran (<em>high spot</em>) hampir sefasa ($\phi \approx 0^\circ$); tepat di resonansi ($r=1$), fasa tertinggal $90^\circ$; jauh di atas resonansi ($r \gg 1$), titik berat berada di sisi berlawanan ($\phi \approx 180^\circ$). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\tan\phi = \frac{2\zeta r}{1 - r^2}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengukuran fasa 1X berbasis <em>keyphasor</em> untuk memastikan apakah puncak getaran yang diamati benar-benar resonansi lateral (disertai geseran fasa mendekati $180^\circ$). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan 3.500 rpm, sudut fasa 1X bernilai $25^\circ$, pada 4.800 rpm bergeser ke $90^\circ$ saat amplitudo memuncak, lalu di 6.200 rpm mencapai $155^\circ$—bukti tak terbantahkan bahwa 4.800 rpm adalah $N_{cr1}$. Latihan: hitung $\phi$ pada $r=0,8$ dan $r=1,2$ untuk $\zeta=0,1$. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek ketidakseimbangan peredaman anisotropik yang membuat geseran fasa berbeda di sumbu X dan Y.</p>
  <h4>Keterkaitan</h4><p>Langsung diaplikasikan pada pembacaan <em>Bode &amp; Polar plot</em> (7D) dan <em>field balancing</em> (17–18).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap lonjakan amplitudo 1X saat <em>run-up</em> adalah kecepatan kritis padahal tanpa geseran fasa bisa jadi resonansi struktur lokal atau gangguan beban.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Bode plot dan Polar (Nyquist) plot saat run-up/coast-down</h3></summary>
  <p><strong>Catatan:</strong> Dua grafik wajib dalam rekaman komisioning dan diagnosis rotor berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak lokasi kecepatan kritis, faktor penguatan redaman ($Q_{amp}$), dan vektor <em>slow-roll runout</em> dari plot Bode dan Polar.</p>
  <h4>Poin bahasan</h4><p>Bode plot memplot amplitudo 1X dan sudut fasa 1X secara terpisah terhadap rpm; Polar plot memplot keduanya pada koordinat kutub (lingkaran resonansi); metode <em>half-power bandwidth</em> ($\Delta N$ pada $0,707 A_{max}$) mengukur faktor amplifikasi $Q_{amp} = N_{cr}/\Delta N$. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{amp} = \frac{N_{cr}}{N_2 - N_1}$ pada ketinggian $A_{max}/\sqrt{2}$; $Q_{amp} \approx \frac{1}{2\zeta}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan vektor <em>slow-roll runout</em> (biasanya pada 200–500 rpm) dari data kecepatan kerja sebelum mengevaluasi amplitudo resonansi sejati. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak resonansi di $5.000\text{ rpm}$ memiliki titik $0,707 A_{max}$ di $4.700\text{ rpm}$ dan $5.300\text{ rpm}$ ($\Delta N = 600\text{ rpm}$), sehingga $Q_{amp} = 5.000/600 = 8,33$ (redaman $\zeta \approx 0,06$, tergolong redaman sedang-rendah). Latihan: evaluasi apakah $Q_{amp} = 15$ memerlukan perhatian redaman bantalan. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan analisis <em>root locus</em> nilai eigen kompleks.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam investigasi kegagalan turbin gas Bab 20 dan verifikasi FAT.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Q_{amp}$ dari puncak yang tidak dikoreksi <em>slow-roll runout</em> sehingga rasio redaman tampak keliru.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kekakuan tumpuan bantalan (support stiffness)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kecepatan kritis mesin terpasang di lapangan sering lebih rendah daripada angka uji bengkel kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hukum pegas seri antara kekakuan poros ($k_s$) dan kekakuan bantalan/fondasi ($k_b$) terhadap penurunan $N_{cr}$.</p>
  <h4>Poin bahasan</h4><p>Kekakuan efektif total $1/k_{eff} = 1/k_s + 1/k_b$; fondasi fleksibel, baut penahan kendor, atau <em>grouting</em> retak menurunkan $k_b$ dan menggeser kecepatan kritis ke bawah—bahkan bisa menarik mode tinggi masuk ke rentang operasi kontinu. [S-1], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$k_{eff} = \frac{k_s k_b}{k_s + k_b} \lt \min(k_s, k_b)$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kekakuan poros dan bantalan untuk menentukan apakah sistem termasuk <em>rigid support</em> atau <em>flexible support</em> sesuai definisi ISO 20816-3 (frekuensi fondasi $\ge 25\%$ di atas eksitasi utama). [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $k_s = k_b$, maka $k_{eff} = 0,5 k_s$, sehingga frekuensi alami turun menjadi $1/\sqrt{2} \approx 70,7\%$ dari nilai tumpuan kaku ideal! Latihan: sebutkan dampak pelonggaran baut <em>soleplate</em> terhadap nilai $N_{cr1}$. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan impedansi dinamis tanah-fondasi tiang pancang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan batas evaluasi Zona ISO 20816-3 untuk fondasi kaku vs fleksibel (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan kritis rotor semata-mata properti poros tanpa dipengaruhi kekakuan film oli dan struktur penyangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Getaran Subsinkron: Oil Whirl, Oil Whip, dan Steam/Gas Whirl</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas musuh paling berbahaya bagi rotor berkecepatan tinggi: getaran <em>self-excited</em> yang tidak bisa dihilangkan dengan penyeimbangan massa.</p>
  <details>
  <summary><h3>A. Mekanisme oil whirl pada bantalan jurnal plain sleeve</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kecepatan rata-rata lapisan oli ($\approx 0,42\text{--}0,48\text{X}$) menyeret poros dalam orbit membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal-usul fisik gaya tangensial film oli dan ciri khas frekuensi <em>oil whirl</em> pada bantalan jurnal silindris.</p>
  <h4>Poin bahasan</h4><p>Pusaran hidrodinamis mendorong poros dengan kecepatan sudut rata-rata kira-kira setengah kecepatan poros ($\lambda \approx 0,42\text{--}0,48$); selama poros masih beroperasi di bawah $2 \times N_{cr1}$, pusaran ini mengikuti rpm (<em>tracking speed</em>) sebagai getaran subsinkron. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{whirl} \approx (0,42\text{--}0,48)\,f_r$; $\lambda$: rasio kecepatan rata-rata fluida (<em>fluid circumferential average velocity ratio</em>). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah puncak subsinkron bergerak proporsional terhadap rpm pada plot <em>waterfall</em> dan memiliki presesi maju (<em>forward orbit</em>) melingkar lebar. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin berkecepatan 6.000 rpm ($100\text{ Hz}$) pada bantalan <em>plain sleeve</em> menunjukkan puncak $45\text{ Hz}$ ($0,45\text{X}$) yang naik menjadi $49,5\text{ Hz}$ saat rpm dinaikkan ke 6.600 rpm—ciri klasik <em>oil whirl</em>. Latihan: sebutkan mengapa bantalan dengan beban radial sangat ringan lebih rentan terhadap <em>oil whirl</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan persamaan Reynolds hidrodinamis dua dimensi untuk menghitung koefisien $K_{xy}, K_{yx}$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan transisi fatal ke <em>oil whip</em> (8B) dan keunggulan <em>tilting-pad</em> (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan <em>oil whirl</em> dengan melakukan <em>field balancing</em> (ketidakseimbangan massa tidak menyebabkan gaya tangensial pusaran oli).</p>
  </details>
  <details>
  <summary><h3>B. Transisi ke oil whip yang terkunci di kecepatan kritis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa <em>oil whirl</em> berubah jauh lebih merusak saat kecepatan poros melampaui dua kali $N_{cr1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme <em>lock-in</em> frekuensi <em>oil whip</em> pada kecepatan kritis pertama dan cara mengenalinya pada plot <em>waterfall</em>.</p>
  <h4>Poin bahasan</h4><p>Ketika $f_{whirl} \approx 0,45 f_r$ mendekati $f_{cr1}$ (yaitu saat $N \ge 2 N_{cr1}$), eksitasi film oli langsung beresonansi dengan modus lentur pertama rotor; frekuensi subsinkron terkunci (<em>locked</em>) konstan di $f_{cr1}$ meskipun rpm terus dinaikkan, dan amplitudo dapat merusak bantalan secara cepat. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang transisi: $N \approx (2,0\text{--}2,2)\,N_{cr1}$; $f_{whip} \approx f_{cr1} = \text{konstan}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri garis vertikal konstan pada plot <em>waterfall</em> saat kecepatan poros terus bertambah di atas $2 N_{cr1}$ untuk mengonfirmasi fenomena <em>oil whip</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor dengan $N_{cr1} = 4.200\text{ rpm}$ ($70\text{ Hz}$) berjalan di $10.000\text{ rpm}$ mengalami <em>oil whip</em> terkunci tepat di $70\text{ Hz}$ ($0,42\text{X}$); menaikkan rpm ke $11.000\text{ rpm}$ justru memperparah getaran tanpa menggeser angka $70\text{ Hz}$. Latihan: sebutkan tindakan perbaikan desain bantalan permanen paling efektif untuk menghilangkan <em>oil whip</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai <em>logarithmic decrement</em> ($\delta_{log}$) untuk batas stabilitas rotor API 617.</p>
  <h4>Keterkaitan</h4><p>Langsung mendasari pemilihan bantalan <em>tilting-pad</em> pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan putar berharap bisa 'melewati' <em>oil whip</em> seperti melewati kecepatan kritis biasa (padahal <em>whip</em> justru tak pernah terlewati!).</p>
  </details>
  <details>
  <summary><h3>C. Steam whirl dan gas whirl akibat gaya silang perapat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompresor bertekanan sangat tinggi dan turbin uap dapat mengalami instabilitas subsinkron meski sudah memakai <em>tilting-pad bearing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan timbulnya gaya <em>cross-coupled stiffness</em> ($k_{xy} = -k_{yx}$) dari aliran pusaran gas di celah perapat labirin atau ujung sudu.</p>
  <h4>Poin bahasan</h4><p>Gas berdensitas tinggi yang memasuki celah labirin/<em>balance piston</em> dengan komponen kecepatan tangensial (<em>pre-swirl</em>) menciptakan ketidakseimbangan distribusi tekanan keliling saat poros sedikit tergeser—mendorong poros maju dalam orbit subsinkron terkunci di $f_{cr1}$ (sering sangat sensitif terhadap beban/tekanan gas!). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$F_d = -k_{xy} y + k_{yx} x$: gaya destabilisasi tangensial meningkat terhadap tekanan gas/densitas $\rho$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan <em>gas/steam whirl</em> dari <em>oil whip</em> menggunakan uji beban: bila puncak subsinkron di $f_{cr1}$ hanya muncul ketika rasio tekanan/beban MW melampaui ambang tertentu, sumbernya hampir pasti aerodinamis/perapat. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor injeksi gas alam 300 bar stabil hingga beban 80%, namun begitu tekanan keluar dinaikkan penuh langsung meledak getaran subsinkron $f_{cr1}$—bukti khas <em>seal/gas whirl</em>. Latihan: sebutkan peran <em>swirl brakes</em> pada pintu masuk perapat labirin. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan koefisien dinamis perapat labirin dengan perangkat lunak khusus <em>bulk-flow</em>.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke bahasan <em>swirl brakes</em> dan <em>hole-pattern seal</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira penggunaan <em>tilting-pad bearing</em> otomatis kebal dari semua getaran subsinkron padahal gaya perapat gas bertekanan tinggi tetap mampu menembus redaman bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Subsynchronous rub dan efek kelonggaran mekanis</h3></summary>
  <p><strong>Catatan:</strong> Pecahan frekuensi harmonik ($1/2\text{X}, 1/3\text{X}, 1/4\text{X}$) akibat gesekan berulang atau kelonggaran tumpuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan getaran subsinkron pecahan eksak (<em>subharmonic</em>) akibat <em>rubbing</em> atau <em>looseness</em> dari getaran <em>whirl/whip</em>.</p>
  <h4>Poin bahasan</h4><p>Pada <em>partial rub</em> atau kelonggaran bantalan berat, kekakuan sistem berubah secara periodik setiap putaran, melahirkan puncak pecahan rasional eksak ($0,5\text{X}, 0,33\text{X}, 0,25\text{X}$) lengkap dengan harmonik tinggi ($1,5\text{X}, 2,5\text{X}$); dapat memicu <em>backward whirl</em> merusak. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Exact fraction</em> ($1/2\text{X}, 1/3\text{X}$) = cenderung <em>rub/looseness</em>; <em>non-exact</em> ($0,42\text{--}0,48\text{X}$) = cenderung <em>fluid whirl</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan resolusi frekuensi halus FFT untuk memastikan apakah puncak berada tepat di $0,500\text{X}$ atau sedikit di bawahnya (mis. $0,44\text{X}$). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kemunculan puncak $0,5\text{X}, 1\text{X}, 1,5\text{X}, 2\text{X}, 2,5\text{X}$ secara bersamaan disertai perubahan bentuk orbit menjadi terpotong datar (<em>truncated orbit</em>) menandakan kelonggaran mekanis/<em>rub</em> berat. Latihan: sebutkan perbedaan bentuk orbit <em>rub</em> dengan orbit <em>oil whirl</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis bifurkasi chaos pada benturan rotor-stator.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kerusakan akibat <em>bow/rub</em> di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan pembacaan $0,44\text{X}$ menjadi 'setengah X' sehingga salah mengira <em>oil whirl</em> sebagai <em>looseness</em>.</p>
  </details>
  <details>
  <summary><h3>E. Strategi mitigasi cepat dan permanen getaran subsinkron</h3></summary>
  <p><strong>Catatan:</strong> Apa yang boleh dilakukan sementara di ruang kontrol dan apa solusi rekayasa permanen saat overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan tindakan mitigasi operasional jangka pendek dan desain ulang permanen untuk ketiga jenis getaran subsinkron.</p>
  <h4>Poin bahasan</h4><p>Tindakan sementara: turunkan beban/tekanan gas (untuk <em>gas/steam whirl</em>), ubah sedikit suhu oli masuk (mengubah viskositas untuk <em>oil whirl</em>), atau kurangi rpm di bawah ambang onset. Solusi permanen: ganti ke <em>tilting-pad bearing</em>, pasang <em>swirl brake</em> / <em>shunt injection</em> pada perapat, atau optimalkan celah dan <em>preload</em> bantalan. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Shunt injection</em>: penyuntikan gas berarah melawan putaran poros ke rongga masuk perapat untuk menghilangkan <em>pre-swirl</em>. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan akar penyebab subsinkron yang terverifikasi dengan opsi mitigasi yang benar agar investasi perbaikan tepat sasaran. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan <em>swirl brake</em> pada rongga masuk <em>balance piston</em> kompresor gas tekanan tinggi menurunkan <em>cross-coupled stiffness</em> secara drastis dan menaikkan batas stabilitas beban penuh. Latihan: pilih tindakan darurat paling aman saat <em>oil whip</em> terjadi pada mesin produksi kritis. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung harga pengadaan bantalan <em>tilting-pad</em> kustom OEM.</p>
  <h4>Keterkaitan</h4><p>Menutup blok dinamika subsinkron sebelum masuk ke ketidakseimbangan massa (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu oli secara ekstrem untuk mengubah viskositas tanpa memeriksa batas minimum ketebalan lapisan film pelumas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Unbalance: Sumber, Ciri Getaran, dan Batas Toleransi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyebab getaran sinkron 1X paling umum pada turbomachinery dan cara membedakan jenis-jenis ketidakseimbangan massa.</p>
  <details>
  <summary><h3>A. Jenis unbalance: statis, kopel, dan dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa keseimbangan satu bidang sering tidak cukup untuk rotor panjang seperti kompresor aksial atau turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan distribusi massa dan kebutuhan bidang koreksi pada <em>static unbalance</em>, <em>couple unbalance</em>, dan <em>dynamic unbalance</em>.</p>
  <h4>Poin bahasan</h4><p><em>Static</em>: sumbu inersia bergeser sejajar sumbu poros (bantalan kiri–kanan sefasa, beda $0^\circ$); <em>couple</em>: sumbu inersia memiringkan sumbu poros (bantalan kiri–kanan berlawanan fasa, beda $180^\circ$); <em>dynamic</em>: gabungan keduanya (beda fasa sembarang). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$U = m \cdot r$ (g·mm atau kg·m): besaran ketidakseimbangan; $F_u = U \omega^2$: gaya sentrifugal. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sudut fasa 1X antara bantalan sisi penggerak (DE) dan sisi non-penggerak (NDE) untuk memperkirakan proporsi statis vs kopel. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika getaran 1X di bantalan DE dan NDE hampir sama besar namun sudut fasanya berlawanan ($180^\circ$), koreksi satu bidang di tengah poros justru tidak mampu memadamkan <em>couple unbalance</em>. Latihan: hitung gaya sentrifugal akibat massa $10\text{ g}$ pada jari-jari $150\text{ mm}$ di kecepatan $9.000\text{ rpm}$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakseimbangan termal dinamis yang berubah seiring waktu (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4><p>Dasar mutlak bagi penyeimbangan satu dan dua bidang pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menilai besarnya <em>unbalance</em> hanya dalam satuan gram tanpa menyertakan jari-jari ($r$) dan kecepatan kerja ($\omega$).</p>
  </details>
  <details>
  <summary><h3>B. Ciri spektrum, orbit, dan fasa dari unbalance murni</h3></summary>
  <p><strong>Catatan:</strong> Cara memastikan sebuah puncak 1X benar-benar bersumber dari ketidakseimbangan massa, bukan <em>misalignment</em> atau kelonggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tanda diagnostik <em>unbalance</em> murni pada FFT, arah dominan radial vs aksial, orbit X–Y, dan kestabilan sudut fasa.</p>
  <h4>Poin bahasan</h4><p>Spektrum didominasi tajam oleh 1X (biasanya >80% energi total), harmonik 2X/3X sangat kecil; amplitudo radial jauh lebih besar dibanding aksial; orbit berbentuk lingkaran atau elips mulus; sudut fasa 1X stabil berulang di kecepatan tetap; amplitudo naik sebanding kuadrat kecepatan (di bawah resonansi). [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{radial} \gg A_{axial}$ (kecuali rotor gantung/<em>overhung</em> yang dapat memunculkan aksial kuat). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi 4 syarat <em>unbalance</em> murni: (1) 1X dominan; (2) radial >> aksial; (3) orbit elips halus; (4) fasa stabil &amp; berubah mulus bersama rpm. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila puncak 1X tinggi tetapi amplitudo aksial sama besar dengan radial dan fasa 1X melintasi kopling bergeser $180^\circ$, curigai <em>angular misalignment</em>, bukan <em>unbalance</em>. Latihan: jelaskan mengapa rotor <em>overhung</em> (kipas/impeller menggantung) tetap bisa menunjukkan 1X aksial kuat meski masalahnya adalah <em>unbalance</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagnostik rotor poros retak (<em>cracked shaft</em>) yang juga menaikkan 1X dan 2X.</p>
  <h4>Keterkaitan</h4><p>Memisahkan <em>unbalance</em> dari <em>shaft bow</em> dan <em>misalignment</em> (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang beban koreksi penyeimbangan tanpa mengecek apakah penyebab 1X sebenarnya adalah kelonggaran fondasi atau <em>misalignment</em>.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi keseimbangan rotor kaku ISO 21940-11</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa ketidakseimbangan maksimum yang diizinkan (<em>permissible residual unbalance</em>) sesuai kelas mutu G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $U_{per}$ berdasarkan massa rotor, kelas G (mis. G2,5 atau G1), dan kecepatan layanan maksimum sesuai ISO 21940-11:2016.</p>
  <h4>Poin bahasan</h4><p>ISO 21940-11 menggantikan ISO 1940-1:2003 untuk rotor berperilaku kaku; kelas G menyatakan hasil kali $e_{per} \cdot \omega$ (mm/s); turbomachinery kecepatan tinggi lazim menggunakan G2,5 atau G1,0 (bahkan lebih ketat pada standar API 617). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{per} = \frac{G \times 1000}{\omega}$ ($\mu\text{m}$ atau g·mm/kg); $U_{per} = m \cdot e_{per}$ (g·mm). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $U_{per}$ total, lalu alokasikan ke dua bidang koreksi (biasanya masing-masing 50% bila rotor simetris). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor pompa/kompresor bermassa $500\text{ kg}$, kelas $G2{,}5$, kecepatan maksimum $6.000\text{ rpm}$ ($\omega = 628{,}3\text{ rad/s}$) memiliki $e_{per} = 2.500/628{,}3 = 3{,}98\text{ g·mm/kg}$ dan $U_{per} = 500 \times 3{,}98 = 1.989\text{ g·mm}$ (~$995\text{ g·mm}$ per bidang). Latihan: hitung ulang $U_{per}$ untuk kelas $G1{,}0$ pada $12.000\text{ rpm}$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan toleransi rotor fleksibel penuh ISO 21940-12.</p>
  <h4>Keterkaitan</h4><p>Menjadi target kelulusan pada proses penyeimbangan lapangan Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai standar ISO 1940-1 lama tanpa menyebutkan bahwa standar aktif terkini adalah ISO 21940-11:2016.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh massa deposit, erosi, dan kehilangan komponen</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana <em>unbalance</em> muncul bertahap atau mendadak pada kompresor dan turbin yang sebelumnya seimbang sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri penyebab operasional timbulnya ketidakseimbangan baru selama siklus hidup mesin.</p>
  <h4>Poin bahasan</h4><p>Penumpukan kerak/debu berminyak yang terkelupas tidak merata (<em>spalling</em>); erosi partikel keras di salah satu sisi impeller; patahnya satu ujung sudu atau lepasnya baut pengunci; gesekan lokal yang mengikis material rotor. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan vektor getaran ($\Delta \vec{V}$) = pengurangan vektor baru dikurangi vektor <em>baseline</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih vektor (amplitudo &amp; fasa) untuk membedakan lonjakan mendadak akibat lepasnya serpihan/deposit dari pertumbuhan lambat bertahap. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran 1X melompat dari $12\ \mu\text{m}$ ke $65\ \mu\text{m}$ seketika disertai perubahan fasa sebesar $70^\circ$ mengindikasikan perubahan distribusi massa nyata (seperti terkelupasnya kerak atau patah sebagian kecil sudu). Latihan: sebutkan mengapa pemeriksaan boroskop sangat disarankan sebelum melakukan penyeimbangan ulang pada lompatan 1X mendadak. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia pencegahan kerak pada gas proses.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda <em>fouling</em> Buku 80 dengan diagnosis vektor di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyeimbangan untuk menutupi hilangnya sepotong sudu yang sebenarnya memicu risiko kegagalan berantai.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi vektor respons unbalance terhadap suhu dan beban</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketidakseimbangan massa tetap (<em>true mass unbalance</em>) dari efek termal sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kestabilan vektor 1X seiring pemanasan mesin (<em>cold-to-hot</em>) sebelum memutuskan pemasangan beban koreksi.</p>
  <h4>Poin bahasan</h4><p><em>Unbalance</em> mekanis sejati menghasilkan vektor 1X relatif konstan begitu kecepatan stabil; sebaliknya, perubahan amplitudo dan fasa 1X yang terus merangkak selama 1–2 jam mengikuti suhu gas/bantalan menandakan <em>thermal bow</em> atau <em>piping strain</em>. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kestabilan fasa $< \pm 10^\circ$ pada beban konstan menandakan kestabilan vektor untuk koreksi massa. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat vektor 1X setiap 15 menit selama masa transisi pemanasan penuh hingga mencapai kesetimbangan termal sebelum menjalankan <em>trial weight</em> penyeimbangan lapangan. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika getaran 1X turun dari $55\ \mu\text{m}$ saat <em>cold start</em> menjadi $18\ \mu\text{m}$ setelah 90 menit beroperasi panas, jangan menyeimbangkan rotor pada kondisi dingin! Latihan: sebutkan risiko jika penyeimbangan dilakukan sebelum mesin mencapai suhu operasi normal. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis perpindahan panas transien poros.</p>
  <h4>Keterkaitan</h4><p>Langsung mendasari bahasan <em>shaft bow</em> dan efek termal pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang beban uji penyeimbangan ketika suhu bantalan dan rumah mesin belum stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Shaft Bow, Eksentrisitas, dan Efek Termal Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas poros yang melengkung secara permanen atau sementara akibat pemanasan tidak merata dan bagaimana membedakannya dari ketidakseimbangan massa.</p>
  <details>
  <summary><h3>A. Jenis shaft bow: gravitasi, termal, dan permanen</h3></summary>
  <p><strong>Catatan:</strong> Tiga alasan fisik mengapa garis sumbu geometris poros dapat melenceng menjadi busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat fisik dan perilaku pemulihan dari <em>gravity bow</em>, <em>temporary thermal bow</em>, dan <em>permanent mechanical bow</em>.</p>
  <h4>Poin bahasan</h4><p><em>Gravity bow</em>: melendut karena berat sendiri saat diam lama (pulih dengan <em>slow roll</em>); <em>thermal bow</em>: perbedaan suhu antara sisi atas dan bawah poros atau akibat <em>rub</em> lokal (biasanya dapat kembali lurus bila didinginkan seragam); <em>permanent bow</em>: deformasi plastis permanen akibat <em>rub</em> berat atau <em>surge/water slugging</em>. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Slow-roll runout</em>: pembacaan total getaran mekanis+listrik pada kecepatan sangat rendah (200–500 rpm). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur amplitudo dan sudut fasa pada kecepatan <em>slow roll</em> lalu bandingkan sebelum dan sesudah pemanasan perlahan (<em>warm-up roll</em>). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros turbin uap yang berhenti tanpa <em>turning gear</em> dapat melengkung 0,08 mm akibat udara panas berkumpul di atas rumah (<em>hogging</em>); menjalankan <em>slow roll</em> beberapa jam meluruskannya kembali. Latihan: sebutkan satu pemicu yang dapat mengubah <em>thermal bow</em> menjadi <em>permanent bow</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pelurusan poros panas di bengkel (<em>hot-spotting</em>).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal mula <em>runout</em> pada kompensasi Bode plot Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda <em>slow-roll runout</em> tinggi dan langsung memaksa akselerasi melewati kecepatan kritis.</p>
  </details>
  <details>
  <summary><h3>B. Gejala khas shaft bow pada kurva Bode dan fasa</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana membedakan poros melengkung (<em>bow</em>) dari ketidakseimbangan massa murni pada <em>run-up</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan penurunan amplitudo minimum (<em>vector dip</em>) sebelum resonansi sebagai ciri klasik <em>shaft bow</em>.</p>
  <h4>Poin bahasan</h4><p>Pada <em>unbalance</em> murni, amplitudo 1X selalu mendekati nol di rpm sangat rendah dan naik mulus menuju resonansi; pada <em>shaft bow</em>, amplitudo 1X sudah besar sejak rpm rendah (<em>runout</em>), lalu dapat turun sesaat (bila vektor gaya <em>unbalance</em> melawan arah lengkungan) sebelum memuncak di $N_{cr1}$. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Pembacaan $X_{total}(\omega) = X_{bow} + X_{unb}(\omega)$ (penjumlahan vektor kompleks). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati plot Polar atau Bode selama <em>run-up</em>: adanya offset besar dari titik asal (0,0) pada rpm rendah mengonfirmasi adanya <em>bow</em> atau <em>electrical runout</em>. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bacaan <em>slow roll</em> sebesar $45\ \mu\text{m}$, lalu turun ke $18\ \mu\text{m}$ di 2.500 rpm sebelum melonjak lagi di $N_{cr1}=4.800\text{ rpm}$, rotor jelas melengkung—bukan sekadar <em>unbalance</em>. Latihan: jelaskan mengapa <em>runout</em> listrik (magnetik) harus dipisahkan dari <em>mechanical bow</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik demagnetisasi poros (<em>degaussing</em>) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan pengukuran <em>runout</em> probe API 670 di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyeimbangkan rotor melengkung berat pada satu kecepatan tertentu lalu heran saat getaran justru meledak di kecepatan lain.</p>
  </details>
  <details>
  <summary><h3>C. Morton effect (instabilitas termal sinkron)</h3></summary>
  <p><strong>Catatan:</strong> Fenomena halus ketika geseran oli tidak merata memanaskan satu sisi jurnal bantalan secara terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala spiral termal 1X (<em>Morton effect</em>) yang tumbuh perlahan namun tak terkendali pada rotor <em>overhung</em> berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada beban berat dan kecepatan tinggi, satu titik lokal (<em>hot spot</em>) pada jurnal terus menerima panas gesekan lebih besar → poros melengkung menjauhi/ke arah titik panas → eksentrisitas membesar → pemanasan makin parah; ciri utamanya adalah vektor 1X yang terus berputar membentuk spiral lambat (periode menit–jam) seiring waktu. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Spiral 1X lambat pada plot Polar pada kondisi kecepatan dan beban tetap (tanda khas <em>thermal growth loop</em>). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah vektor 1X membentuk lintasan spiral atau berayun periodik tanpa adanya perubahan beban proses maupun suhu ambient. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor <em>overhung</em> turboexpander beroperasi tenang selama 30 menit, lalu amplitudo 1X merangkak naik dari $15\ \mu\text{m}$ ke $70\ \mu\text{m}$ sementara fasanya berputar pelan $180^\circ$—tanda kuat <em>Morton effect</em>. Latihan: sebutkan dua cara mitigasi desain untuk menekan <em>Morton effect</em> (mis. selubung isolator termal atau perubahan celah bantalan). [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan konduksi panas 3D jurnal dengan kode termohidrodinamika (THD).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum kasus rotor termal sebelum bahasan <em>misalignment</em> (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kenaikan 1X bertahap dengan fasa berputar sebagai tanda kerusakan <em>bearing</em> biasa dan hanya mengganti bantalan dengan tipe sama.</p>
  </details>
  <details>
  <summary><h3>D. Efek rub-induced thermal bow (Newkirk effect)</h3></summary>
  <p><strong>Catatan:</strong> Umpan balik positif ketika gesekan lokal pada ujung sudu atau labirin membengkokkan poros makin kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana gesekan ringan di satu titik keliling poros mempercepat pertumbuhan getaran 1X.</p>
  <h4>Poin bahasan</h4><p>Gesekan menciptakan panas lokal di satu sisi poros → sisi itu memuai dan melengkung ke arah gesekan → gaya kontak meningkat → panas makin tinggi; gejala serupa spiral 1X seperti <em>Morton effect</em> namun jauh lebih cepat dan disertai bunyi gesekan atau lompatan derau tinggi. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan vektor 1X sangat cepat (detik hingga beberapa menit) bertepatan dengan suara metalik ringan. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila vektor 1X merangkak naik cepat dengan fasa bergeser tidak berhenti, kurangi segera beban/kecepatan sebelum lengkungan termal berubah menjadi permanen. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika rotor kompresor mulai menyentuh gigi labirin yang terlalu sempit di kecepatan penuh, amplitudo 1X terus berputar spiral naik hingga memicu <em>trip</em> dalam tempo 3 menit. Latihan: bedakan pemicu fisik antara <em>Morton effect</em> dan <em>Newkirk effect</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kestabilan ambang panas kontak mekanis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemantauan <em>rub</em> di Buku 80 Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin terus berjalan di atas ambang <em>Alert</em> sambil berharap gesekan ringan 'akan habis terkikis sendiri'.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan dan prosedur penanganan thermal bow</h3></summary>
  <p><strong>Catatan:</strong> Langkah operasional untuk menjaga poros tetap lurus selama jeda operasi dan <em>hot restart</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun praktik terbaik <em>turning gear</em>, pemantauan <em>slow-roll</em>, dan pendinginan merata setelah <em>shutdown</em>.</p>
  <h4>Poin bahasan</h4><p>Aktifkan <em>turning gear</em> atau putar poros berkala ($90^\circ$–$180^\circ$) selama pendinginan; pastikan insulasi <em>casing</em> bagian atas dan bawah simetris; jangan menghentikan aliran oli terlalu cepat; selalu verifikasi <em>slow-roll runout</em> sebelum <em>ramp-up</em>. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Batas umum <em>slow-roll runout</em> sebelum <em>startup</em> mengacu pada spesifikasi OEM / API 617 (lazimnya $<25\%$ dari batas getaran operasi). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan urutan <em>warm-up roll</em> bila selisih suhu atas–bawah <em>casing</em> melebihi batas OEM (mis. $>15\text{--}25\text{ °C}$). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin gas/uap yang wajib diputar pada <em>slow roll</em> selama 1–2 jam pasca-<em>trip</em> panas sebelum diizinkan melaju melewati kecepatan kritis. Latihan: sebutkan dua kesalahan operator saat <em>hot restart</em> yang paling sering memicu <em>thermal bow</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pemanas selimut elektrik (<em>heat tracing</em>) rumah turbin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik keandalan operasional di Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Memaksa <em>hot restart</em> instan melompati prosedur <em>slow roll</em> demi menghemat 30 menit waktu henti produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Misalignment, Kelonggaran Mekanis, dan Efek Kopling</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber getaran harmonik 2X/3X dan bagaimana ketidaksejajaran poros maupun fondasi mempercepat kerusakan bantalan.</p>
  <details>
  <summary><h3>A. Misalignment paralel (offset) dan sudut (angular)</h3></summary>
  <p><strong>Catatan:</strong> Dua geometri dasar ketidaksejajaran garis sumbu antara poros penggerak dan poros kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tanda getaran radial dan aksial dari <em>offset misalignment</em> dan <em>angular misalignment</em>.</p>
  <h4>Poin bahasan</h4><p><em>Offset</em> memicu gaya radial dominan terutama pada 2X (dan 1X) dengan selisih fasa radial melintasi kopling mendekati $180^\circ$; <em>angular</em> memicu getaran aksial dominan (1X/2X) dengan selisih fasa aksial melintasi kopling mendekati $180^\circ$. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \phi_{coupling} \approx 180^\circ$ (radial untuk offset, aksial untuk angular). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan spektrum 1X, 2X, 3X radial &amp; aksial di kedua sisi kopling serta periksa beda fasanya untuk memastikan tipe ketidaksejajaran. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak 2X radial dan aksial sebesar 5,5 mm/s dengan fasa aksial kiri–kanan kopling berbeda $172^\circ$ menandakan <em>combined misalignment</em> berat. Latihan: jelaskan mengapa banyak kasus nyata berupa gabungan keduanya (<em>combined</em>). [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur teknis pengoperasian alat <em>laser shaft alignment</em> merek tertentu.</p>
  <h4>Keterkaitan</h4><p>Memisahkan getaran 2X dari 1X <em>unbalance</em> (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyelarasan dingin (<em>cold alignment</em>) sempurna tanpa memasukkan koreksi ekspansi termal (<em>thermal growth</em>).</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan termal (thermal growth) dan target cold alignment</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mesin yang sejajar 0,00 mm saat dingin justru menjadi miring saat mencapai suhu kerja 150 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran tinggi poros akibat pemuaian termal dan menerjemahkannya ke offset target saat penyelarasan dingin.</p>
  <h4>Poin bahasan</h4><p>Kaki penyangga <em>casing</em> dan rumah bantalan memuai ke atas sesuai $\Delta L = \alpha L \Delta T$; kompresor bertekanan tinggi dan turbin uap/gas memuai jauh lebih tinggi dari motor listrik sehingga saat dingin sengaja disetel lebih rendah. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta L = \alpha_{mat} \cdot L_{leg} \cdot (T_{op} - T_{amb})$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi $\Delta L$ untuk penggerak dan kompresor, lalu konfirmasi dengan pengukuran <em>hot alignment</em> (atau <em>laser online</em>) setelah operasi tunak penuh. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinggi kaki turbin uap $L=1,2\text{ m}$, $\alpha = 12\times 10^{-6}\text{/°C}$, kenaikan suhu $\Delta T = 90\text{ °C}$ memberi $\Delta L = 1,30\text{ mm}$—jauh melampaui toleransi kopling (0,05 mm)! Latihan: hitung selisih vertikal yang harus dipasang saat dingin bila motor hanya naik $0,20\text{ mm}$. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi distorsi termal pelat dasar (<em>baseplate warping</em>).</p>
  <h4>Keterkaitan</h4><p>Langsung berhubungan dengan keandalan kopling pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai ekspansi termal katalog dari proyek lain tanpa memverifikasi suhu aktual rumah bantalan di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Beban pipa berlebih (pipe strain) dan soft foot</h3></summary>
  <p><strong>Catatan:</strong> Gaya eksternal diam-diam yang membengkokkan rumah kompresor setelah baut kopling dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan mengukur efek <em>soft foot</em> serta <em>pipe strain</em> terhadap kelonjongan rumah bantalan dan getaran 2X.</p>
  <h4>Poin bahasan</h4><p><em>Soft foot</em>: satu kaki mesin tidak menumpu rata sehingga mengencangkan baut memelintir rumah mesin; <em>pipe strain</em>: flensa pipa yang tidak sejajar menarik nosel kompresor, memicu distorsi <em>casing</em> dan gesekan perapat. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Batas umum <em>soft foot</em>: $< 0,05\text{ mm}$ (2 mil) per kaki sesuai praktik presisi turbomachinery. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan uji <em>dial indicator</em> pada empat kaki mesin dan lepaskan flensa isap/tekan saat <em>overhaul</em> guna memverifikasi tidak ada gaya tarik pipa saat baut dibuka. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin yang baru selesai diselaraskan ulang langsung naik getaran 2X-nya begitu baut pipa tekan dikencangkan—bukti tak terbantahkan adanya <em>pipe strain</em>. Latihan: sebutkan dampak jangka panjang <em>pipe strain</em> terhadap celah ujung sudu. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis tegangan pipa ASME B31.3 penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan <em>casing distortion</em> (Buku 80 Bab 13D).</p>
  <h4>Kesalahan umum</h4><p>Memaksa mengencangkan baut flensa pipa dengan dongkrak atau kunci raksasa ketika lubang baut tidak bertemu.</p>
  </details>
  <details>
  <summary><h3>D. Kelonggaran struktural (looseness) dan harmonik majemuk</h3></summary>
  <p><strong>Catatan:</strong> Mengapa baut fondasi kendor atau celah bantalan longgar melahirkan deretan puncak 1X, 2X, 3X, hingga 10X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tanda kelonggaran struktural eksternal (kaki/<em>baseplate</em>) dari kelonggaran internal (bantalan/impeller).</p>
  <h4>Poin bahasan</h4><p>Kelonggaran struktural menghasilkan harmonik ganda tajam ($1\text{X}, 2\text{X}, 3\text{X}, \dots, 8\text{X}$) yang sangat direksional (vertikal >> horizontal); kelonggaran internal sering juga disertai subharmonik ($0,5\text{X}, 1,5\text{X}, 2,5\text{X}$) akibat benturan berulang. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum <em>harmonic series</em> + peningkatan lantai derau dasar (<em>raised noise floor</em>). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran <em>phase check</em> melintasi sambungan kaki mesin–pelat dasar–fondasi beton: lonjakan amplitudo atau perubahan fasa $>90^\circ$ di sambungan membuktikan adanya retak atau baut kendor. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran vertikal 3,8 mm/s pada kaki mesin sementara hanya 0,9 mm/s di pelat beton di bawahnya menegaskan kegagalan baut angkur atau celah <em>grouting</em>. Latihan: sebutkan 3 lokasi sambungan yang harus diperiksa saat terjadi seri harmonik tinggi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan pengecoran ulang <em>epoxy grouting</em> fondasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis komprehensif data spektrum pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengencangkan baut fondasi hanya berdasarkan perkiraan visual tanpa memeriksa kelonggaran dengan indikator jam.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi kopling fleksibel (disc/diaphragm/gear coupling)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kerusakan kopling meneruskan gaya aksial maupun momen lengkung ke kedua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri masalah kopling gigi yang macet (<em>locked gear coupling</em>) vs retaknya elemen pelat kopling diafragma.</p>
  <h4>Poin bahasan</h4><p>Kopling gigi yang kering/kotor pelumasnya dapat mengunci (<em>lock-up</em>) saat ekspansi termal, menciptakan gaya dorong aksial besar pada bantalan tekan; kopling diafragma/cakram logam kering bebas pelumasan tetapi sensitif terhadap <em>angular misalignment</em> berlebih yang memicu kelelahan lentur. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor <em>misalignment limit</em> sudut kopling kering umumnya $<0,15^\circ\text{--}0,25^\circ$ kontinu. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi stroboskopik atau periksa tanda panas/serbuk karat merah (<em>fretting corrosion</em>) di sekitar cakram kopling selama jeda operasi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan dari kopling gigi berpelumas ke kopling cakram logam kering (<em>dry disc</em>) menghilangkan getaran 2X periodik akibat macetnya alur gigi saat beban berubah. Latihan: jelaskan risiko pemasangan <em>spacer</em> kopling tanpa pemeriksaan paralelisme dua bidang. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung umur lelah logam diafragma dengan rumus kurva S-N.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kajian keandalan <em>drivetrain</em> pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kopling gigi beroperasi terus melampaui jadwal penggantian gemuk sentrifugal khusus (<em>coupling grease</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bantalan Jurnal dan Dinamika Film Pelumas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana geometri bantalan jurnal dan viskositas oli menentukan kekakuan, redaman, serta ketahanan terhadap instabilitas subsinkron.</p>
  <details>
  <summary><h3>A. Prinsip hidrodinamis baji oli dan sudut sikap (attitude angle)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana poros berputar memompa oli ke bawah membentuk lapisan tipis penahan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep eksentrisitas jurnal, ketebalan film minimum ($h_{min}$), dan sudut sikap ($\phi_{att}$) pada bantalan jurnal hidrodinamis.</p>
  <h4>Poin bahasan</h4><p>Saat kecepatan naik, poros bergeser ke samping menciptakan baji konvergen yang membangun tekanan oli; makin besar beban atau makin rendah viskositas/rpm, makin besar rasio eksentrisitas ($\epsilon = e/c_r$) dan makin tipis $h_{min}$. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$c_r$: celah radial bantalan; $\epsilon = e/c_r$: rasio eksentrisitas; $S_{somm}$: bilangan Sommerfeld. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi hubungan beban–kecepatan–viskositas terhadap posisi pusat poros rata-rata (<em>shaft centerline plot</em>) saat <em>run-up</em> dari diam hingga rpm kerja. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bantalan jurnal berbeban sedang, saat rpm naik dari 0 ke 6.000 rpm, poros terangkat dan bergeser sekitar $35^\circ\text{--}50^\circ$ searah putaran dari dasar bantalan—pola normal pada <em>shaft centerline plot</em>. Latihan: jelaskan apa artinya jika poros tidak terangkat saat rpm sudah mencapai 80%. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi numerik persamaan Reynolds 2D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami perbandingan tipe bantalan jurnal pada subbab 12B–12C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan celah radial bantalan melebihi batas OEM tanpa memperhitungkan penurunan tekanan film dan naiknya risiko <em>oil whirl</em>.</p>
  </details>
  <details>
  <summary><h3>B. Bantalan plain sleeve, elliptical, dan pressure dam</h3></summary>
  <p><strong>Catatan:</strong> Evolusi geometri bantalan untuk menaikkan stabilitas rotor tanpa beralih sepenuhnya ke <em>tilting-pad</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan stabilitas, biaya, dan batas kecepatan antara <em>plain cylindrical</em>, <em>elliptical/lemon-bore</em>, dan <em>pressure-dam bearing</em>.</p>
  <h4>Poin bahasan</h4><p><em>Plain cylindrical</em> paling sederhana tetapi rentan <em>oil whirl</em> pada beban ringan/rpm tinggi; <em>elliptical/lemon-bore</em> menekan celah vertikal untuk meningkatkan beban efektif; <em>pressure dam</em> menambah poket pembentuk tekanan penekan ke bawah untuk meningkatkan stabilitas. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_p = 1 - c_b/c_p$: faktor <em>preload</em> geometris bantalan eliptis atau multi-lobus. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konfigurasi bantalan berdasarkan rasio kecepatan kerja terhadap $N_{cr1}$ dan riwayat getaran subsinkron mesin. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti bantalan <em>plain sleeve</em> menjadi <em>pressure dam</em> pada kompresor tua berkecepatan sedang sering mampu menekan <em>oil whirl</em> tanpa harus merombak rumah bantalan. Latihan: sebutkan batas kelemahan <em>pressure-dam bearing</em> bila arah putar mesin dibalik. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi langkah poket <em>pressure dam</em>.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan standar industri <em>tilting-pad</em> pada subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>pressure-dam bearing</em> terbalik sehingga alur pembentuk tekanan justru mengangkat poros dan memperparah instabilitas.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan stabilitas tilting-pad journal bearing (TPJB)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa hampir seluruh kompresor dan turbin berkecepatan tinggi modern memakai bantalan <em>tilting-pad</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa kemampuan pad berayun (<em>pivot</em>) nyaris menghilangkan kekakuan silang (<em>cross-coupled stiffness</em>).</p>
  <h4>Poin bahasan</h4><p>Setiap pad berputar bebas mengikuti posisi poros sehingga resultan tekanan oli selalu mengarah radial menuju pusat poros ($k_{xy} \approx k_{yx} \approx 0$); ini memutus rantai umpan balik pemicu <em>oil whirl/whip</em>; tersedia konfigurasi <em>load-on-pad</em> (LOP) dan <em>load-between-pad</em> (LBP). [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>LOP (beban di atas satu pad) vs LBP (beban dibagi antara dua pad bawah). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pilihan konfigurasi LOP vs LBP dan jumlah pad (umumnya 4 atau 5 pad) untuk menyeimbangkan kekakuan horizontal–vertikal serta redaman puncak resonansi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor sentrifugal 12.000 rpm yang bekerja jauh di atas $2 N_{cr1}$ hampir selalu wajib memakai TPJB 5-pad agar bebas dari <em>oil whip</em>. Latihan: sebutkan satu kerugian kecil TPJB dibandingkan <em>plain sleeve</em> (mis. kompleksitas pivot dan sedikit sensitif terhadap <em>pad flutter</em> saat tak berbeban). [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pemodelan matriks kekakuan–redaman 8 koefisien lengkap TPJB.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan solusi permanen untuk kasus <em>oil whip</em> di Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi sudut rumah bantalan saat pemasangan kembali sehingga konfigurasi LBP berubah tidak sengaja menjadi LOP.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh suhu oli, viskositas, dan pad wear terhadap getaran</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan kekentalan oli atau keausan logam putih (<em>babbitt</em>) menggeser sifat dinamis rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak perubahan suhu masuk oli pelumas (mis. 35 °C vs 55 °C) dan keausan celah terhadap stabilitas rotor.</p>
  <h4>Poin bahasan</h4><p>Suhu oli lebih tinggi menurunkan viskositas, memperkecil $h_{min}$, menaikkan suhu pad, tetapi dalam beberapa kasus bantalan <em>fixed-geometry</em> justru sedikit meningkatkan rasio eksentrisitas ($\epsilon$) sehingga meredam <em>oil whirl</em>; keausan <em>babbitt</em> memperbesar celah sehingga menurunkan kekakuan dan memunculkan harmonik kelonggaran. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas viskositas umum turbomachinery: ISO VG 32 atau ISO VG 46. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau secara bersamaan suhu pasokan oli, suhu pad tertinggi, dan perubahan posisi pusat poros pada <em>shaft centerline plot</em> dari waktu ke waktu. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan bertahap posisi pusat poros sebesar $0,10\text{ mm}$ ke bawah disertai kenaikan getaran 1X–2X dapat mengindikasikan keausan lapisan <em>babbitt</em> bantalan jurnal. Latihan: jelaskan risiko menaikkan suhu oli secara berlebih demi meredam <em>oil whirl</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis laboratorium degradasi aditif oli atau vernis (<em>varnish</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemantauan kesehatan mekanis pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kelas oli ISO VG 32 dengan VG 68 tanpa persetujuan OEM yang berisiko menyebabkan panas berlebih di bantalan kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Bantalan aksial (thrust bearing) dan interaksi beban dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengelola gaya dorong sisa rotor pada kondisi tunak maupun lonjakan beban saat <em>surge</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemantauan kesehatan bantalan tekan <em>tilting-pad</em> (aktif dan inaktif) terhadap perubahan tekanan proses.</p>
  <h4>Poin bahasan</h4><p>Gaya dorong aksial neto diseimbangkan oleh <em>balance piston</em>; kerusakan labirin penyeimbang atau kejadian <em>surge</em> memicu lonjakan suhu pad lokal dan pergeseran posisi aksial; pentingnya RTD yang tertanam di logam pad (bukan di saluran oli buang). [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Axial position</em> ($\Delta z$) dan <em>pad metal temperature</em> ($T_{pad}$). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan lonjakan posisi aksial dengan perubahan rasio tekanan kompresor dan suhu pad aktif/inaktif untuk membedakan kelelahan bantalan dari masalah aerodinamis. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama <em>trip</em> dan <em>surge</em>, bantalan sisi inaktif menerima tumbukan balik singkat; jika suhu pad sisi inaktif melonjak permanen setelah <em>restart</em>, curigai kerusakan permukaan pad atau kerah poros. Latihan: sebutkan batas respons yang aman saat alarm posisi aksial <em>Alert</em> aktif. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain perataan beban hidraulik/mekanis (<em>equalizing leveling links</em>).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 3A (pembalikan gaya aksial saat <em>surge</em>).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas <em>trip</em> suhu bantalan tekan hanya untuk menghindari penghentian saat beban musim panas meningkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perapat Poros (Seal), Swirl Brakes, dan Dampers</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa komponen perapat tipis yang dirancang menahan kebocoran gas justru dapat menjadi sumber ketidakstabilan atau peredam penyelamat rotor.</p>
  <details>
  <summary><h3>A. Labyrinth seal dan mekanisme gaya silang gas</h3></summary>
  <p><strong>Catatan:</strong> Mengapa celah labirin yang sempit memicu gaya tangensial yang dapat mengguncang kompresor tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana aliran pusaran masuk (<em>pre-swirl</em>) di dalam rongga labirin menghasilkan <em>cross-coupled stiffness</em>.</p>
  <h4>Poin bahasan</h4><p>Saat poros tergeser dari pusat rongga, sisi sempit memiliki tekanan statis berbeda dengan sisi lebar; akibat kecepatan keliling gas, puncak tekanan bergeser ke arah yang mendorong poros maju terus-menerus—makin tinggi densitas gas ($\rho$) dan makin besar beda tekanan, makin kuat gaya destabilisasinya. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$k_{xy} \propto \Delta P \cdot \rho \cdot v_{swirl}$ (tren konseptual destabilisasi perapat labirin). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi lokasi perapat dengan beda tekanan tertinggi (biasanya <em>balance piston seal</em> dan <em>eye seal</em> impeller) sebagai kandidat utama pemicu <em>gas whirl</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor reinjeksi gas 250 bar memiliki gaya silang di <em>balance piston</em> yang jauh melampaui gaya silang bantalan jurnal sehingga stabilitas rotor dikendalikan penuh oleh desain perapatnya. Latihan: jelaskan mengapa peningkatan <em>pre-swirl</em> masuk memperparah ketidakstabilan. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model matematika <em>bulk-flow</em> Childs untuk gigi labirin.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan solusi praktis pada subbab 13B–13C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti gigi labirin yang aus dengan celah jauh lebih rapat tanpa mengevaluasi efeknya pada stabilitas <em>cross-coupled stiffness</em>.</p>
  </details>
  <details>
  <summary><h3>B. Swirl brakes dan shunt injection anti-instabilitas</h3></summary>
  <p><strong>Catatan:</strong> Dua teknik rekayasa paling efektif untuk membunuh pusaran gas perusak di pintu masuk perapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cara kerja <em>swirl brakes</em> pasif dan <em>shunt injection</em> aktif dalam meningkatkan stabilitas subsinkron.</p>
  <h4>Poin bahasan</h4><p><em>Swirl brakes</em>: sirip-sirip aksial diam di pintu masuk perapat yang mematahkan komponen kecepatan tangensial gas sehingga <em>pre-swirl</em> mendekati nol; <em>shunt injection</em>: penyuntikan gas tekanan tinggi berlawanan arah putar poros (<em>negative pre-swirl</em>) untuk menciptakan gaya penstabil. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan rasio pusaran $v_{\theta,0} / U \to 0$ (swirl brake) atau $\lt 0$ (shunt injection). [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketersediaan ruang aksial dan laju kebocoran gas saat memilih antara pemasangan <em>swirl brakes</em> sederhana atau sistem pipa <em>shunt injection</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kompresor gas bertekanan tinggi yang terus mengalami getaran subsinkron di atas 85% tekanan keluar, penambahan <em>shunt injection</em> berlawanan putaran menaikkan ambang kestabilan jauh di atas 100% beban desain. Latihan: sebutkan satu risiko utama jika saluran lubang <em>shunt injection</em> tersumbat debu pipa. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ukuran nosel suntik dan rugi efisiensi kebocoran termodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci penyelesaian studi kasus kompresor pipa pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan lubang <em>shunt injection</em> secara radial murni atau searah putaran poros sehingga gagal meniadakan <em>pre-swirl</em>.</p>
  </details>
  <details>
  <summary><h3>C. Honeycomb seal dan hole-pattern damper seal</h3></summary>
  <p><strong>Catatan:</strong> Generasi perapat modern yang mengubah rongga berisiko menjadi sumber redaman langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan redaman efektif (<em>effective damping</em>) perapat <em>honeycomb</em> dan <em>hole-pattern</em> pada kompresor tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Permukaan stator berlubang rapat meningkatkan kekasaran keliling sehingga memperlambat pusaran gas di dalam perapat sekaligus menghasilkan koefisien redaman positif tinggi ($C_{eff} \gt 0$) yang meredam mode kritis pertama rotor. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{eff} = C_{xx} - k_{xy}/\omega_{cr}$: redaman efektif bersih sistem rotor-perapat. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kinerja stabilitas <em>tooth-on-rotor labyrinth</em> standar versus <em>hole-pattern seal</em> pada proyek <em>retrofit</em> kompresor tekanan sangat tinggi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian perapat labirin biasa <em>balance piston</em> dengan <em>hole-pattern seal</em> pada kompresor 200 bar sukses menekan getaran subsinkron dari $60\ \mu\text{m}$ menjadi di bawah $8\ \mu\text{m}$. Latihan: sebutkan salah satu tantangan manufaktur atau kebersihan gas bagi perapat <em>honeycomb</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian laboratorium koefisien rotordinamis perapat.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan modernisasi retrofit kompresor pada Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fenomena <em>hardening/negative stiffness</em> pada <em>hole-pattern seal</em> pada rasio tekanan ekstrem di bawah kondisi desain.</p>
  </details>
  <details>
  <summary><h3>D. Dry gas seal (DGS) dan interaksi getaran poros</h3></summary>
  <p><strong>Catatan:</strong> Mengapa getaran poros berlebihan dapat merusak film gas setipis beberapa mikron pada DGS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas toleransi getaran dan perpindahan aksial yang aman bagi keawetan cincin silikon karbida <em>dry gas seal</em>.</p>
  <h4>Poin bahasan</h4><p>Cincin putar dan diam DGS dipisahkan lapisan gas tipis (~3–5 $\mu\text{m}$); getaran radial berat (<em>unbalance</em>/<em>surge</em>), <em>shaft bow</em>, atau pergeseran aksial mendadak memicu kontak wajah cincin, lonjakan kebocoran <em>primary vent</em>, dan keausan katastropik. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal film gas operasi DGS $\approx 3\text{--}5\ \mu\text{m}$ (lebih tipis dari diameter rambut manusia!). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Korelasikan tren kebocoran <em>primary vent</em> DGS dengan kejadian lonjakan getaran radial/aksial untuk memetakan apakah kegagalan DGS disebabkan oleh kontaminasi atau getaran mekanis. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan getaran 1X saat melintasi kecepatan kritis bertepatan dengan naiknya aliran <em>primary vent</em> dari 15 ke 90 L/menit menunjukkan kontak wajah cincin saat transien. Latihan: sebutkan dua pemicu kegagalan DGS selain getaran rotor. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang alur mikro spiral permukaan cincin silikon karbida.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan operasional DGS pada Buku 80 Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kembali kompresor dengan getaran tinggi setelah mengganti kartrid DGS baru tanpa memperbaiki sumber getarannya.</p>
  </details>
  <details>
  <summary><h3>E. Squeeze film damper (SFD) untuk peredaman ekstra</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan cincin oli tipis bertekanan di luar bantalan untuk memotong amplitudo resonansi pada rotor ringan/fleksibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja <em>squeeze film damper</em> dan kapan ia dibutuhkan pada turbomachinery berkecepatan sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Cincin oli sempit tanpa putaran poros diisi oli pelumas yang 'diperas' oleh getaran radial rumah bantalan, menghasilkan redaman viskos besar saat melintasi kecepatan kritis; lazim di turbin gas aeroderivatif dan kompresor berkecepatan ekstrem. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan sentral (<em>centering spring / squirrel cage</em>) memosisikan jurnal agar SFD tetap simetris. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali gejala kavitasi atau penguncian (<em>bottoming-out</em>) SFD bila celah oli terlalu besar atau tekanan suplai oli tidak mencukupi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin gas aeroderivatif memakai SFD guna memangkas amplitudo puncak $N_{cr1}$ hingga kurang dari setengahnya tanpa mengorbankan ukuran bantalan yang ringkas. Latihan: sebutkan perbedaan mendasar antara film oli bantalan jurnal biasa dengan SFD. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kavitasi film minyak nonlinier (<em>π-film model</em>).</p>
  <h4>Keterkaitan</h4><p>Menutup blok subsistem bantalan–perapat (Bab 12–13) sebelum masuk ke instrumentasi proteksi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan SFD tanpa memantau pasokan tekanan oli dan kondisi O-ring penyegel rongga damper.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Instrumentasi Getaran dan Sistem Proteksi API 670</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras penginderaan yang menerjemahkan gerak poros dan rangka mesin menjadi data diagnosis tepercaya dan sinyal pengaman otomatis.</p>
  <details>
  <summary><h3>A. Eddy-current proximity probe untuk gerak poros relatif</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sensor tanpa kontak menjadi standar wajib untuk memantau bantalan jurnal <em>tilting-pad</em> dan <em>plain sleeve</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja arus eddy, kalibrasi kurva linier, dan pemasangan sepasang probe X–Y ortogonal.</p>
  <h4>Poin bahasan</h4><p>Probe memancarkan medan magnet frekuensi tinggi yang memicu arus eddy di permukaan baja poros; tegangan DC sebanding jarak celah (<em>gap</em>), sedangkan tegangan AC menunjukkan getaran radial; pemasangan X–Y berjarak $90^\circ$ memungkinkan rekonstruksi orbit dua dimensi. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas standar API 670: $7,87\text{ V/mm}$ ($200\text{ mV/mil}$); tegangan <em>gap</em> tengah tipikal $-10\text{ V DC}$. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pembacaan tegangan DC (rentang linier sekitar $-2$ s.d. $-18\text{ V DC}$) dan pastikan kecocokan panjang kabel ekstensi–<em>proximitor</em> (mis. 5 m vs 9 m). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika seorang teknisi memasang probe 8 mm berjarak terlalu dekat ($-3\text{ V DC}$), puncak gelombang getaran akan terpotong (<em>clipping</em>) dan gagal dibaca akurat oleh monitor trip. Latihan: sebutkan alasan mengapa kabel ekstensi probe arus eddy tidak boleh dipotong atau disambung. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian elektronika osilator demodulator di dalam <em>proximitor</em>.</p>
  <h4>Keterkaitan</h4><p>Langsung memasok data bagi seluruh plot orbit, Bode, dan Polar di Bab 5, 7, 10, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang probe menghadap area poros yang memiliki alur pasak, karat dalam, atau bercak magnetik tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Akselerometer dan velocity transducer pada rumah bantalan</h3></summary>
  <p><strong>Catatan:</strong> Kapan sensor getaran <em>casing</em> wajib melengkapi <em>proximity probe</em> poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rentang frekuensi efektif sensor perpindahan (probe), kecepatan (<em>velometer</em>), dan percepatan (akselerometer).</p>
  <h4>Poin bahasan</h4><p><em>Proximity probe</em> unggul di frekuensi rendah–menengah ($0\text{--}1\text{ kHz}$); <em>velometer</em> ideal untuk evaluasi zona ISO 20816-3 ($10\text{--}1.000\text{ Hz}$); akselerometer mampu menangkap frekuensi tinggi ($>1\text{--}20\text{ kHz}$) seperti BPF, harmonik gigi <em>gearbox</em>, dan cacat bantalan gelinding. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi sinusoidal: $v = 2\pi f d$; $a = (2\pi f)^2 d$. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kombinasi sensor yang tepat berdasarkan target cacat: probe X–Y untuk rotor/<em>whirl</em>, akselerometer <em>casing</em> untuk BPF dan suara gesekan tinggi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan 180 Hz (10.800 rpm), cacat BPF $15\text{X} = 2.700\text{ Hz}$ memiliki perpindahan mikron sangat kecil tetapi percepatan (g) besar—hanya terbaca jelas oleh akselerometer terpasang kaku (<em>stud-mounted</em>). Latihan: bandingkan respons frekuensi pemasangan magnet vs baut (<em>stud mount</em>) pada akselerometer. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi shaker laboratorium NIST untuk akselerometer.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengukuran BPF Bab 6 dan penilaian ISO 20816-3 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan basis magnet sementara yang miring untuk mengambil data BPF frekuensi tinggi di atas 2 kHz.</p>
  </details>
  <details>
  <summary><h3>C. Probe keyphasor sebagai acuan kecepatan dan sudut fasa</h3></summary>
  <p><strong>Catatan:</strong> Satu takik atau tonjolan kecil di poros yang menghidupkan seluruh kekuatan diagnostik fasa dan orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran mutlak sinyal pulsa sekali-per-putaran (<em>once-per-turn</em>) untuk pengukuran fasa 1X, urutan polaritas orbit, dan <em>field balancing</em>.</p>
  <h4>Poin bahasan</h4><p>Sensor <em>keyphasor</em> memicu satu pulsa listrik tajam setiap kali takik melewati ujungnya; sudut fasa didefinisikan sebagai jarak sudut (derajat) dari pulsa <em>keyphasor</em> menuju puncak positif gelombang getaran (<em>high spot</em>) berlawanan arah putaran poros. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda <em>keyphasor</em> pada orbit tampak sebagai titik terang–gelap (<em>blank-bright spot</em>). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat lokasi sudut pemasangan probe <em>keyphasor</em> dan orientasi probe X–Y (kiri/kanan dari arah pandang tetap <em>driver-to-driven</em>) agar tanda fasa benar. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua mesin identik yang salah catat arah orientasi probe X–Y akan menghasilkan arah presesi orbit terbalik antara <em>forward</em> dan <em>backward whirl</em>! Latihan: sebutkan 3 fitur analisis yang tidak dapat dikerjakan tanpa <em>keyphasor</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain toleransi lebar/kedalaman alur takik pada poros baja paduan.</p>
  <h4>Keterkaitan</h4><p>Syarat mutlak bagi plot Bode/Polar Bab 7D dan penyeimbangan lapangan Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur fasa <em>field balancing</em> dengan alat optik sementara tanpa menyinkronkan posisi reflektor terhadap tanda sudut mekanis rotor.</p>
  </details>
  <details>
  <summary><h3>D. Mechanical dan electrical runout pada permukaan probe</h3></summary>
  <p><strong>Catatan:</strong> Mengapa goresan kecil atau medan magnet sisa dapat memalsukan sinyal getaran poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan <em>mechanical runout</em> (ketidakbulatan poros) dan <em>electrical runout</em> (variasi sifat magnetik/metalurgi material).</p>
  <h4>Poin bahasan</h4><p>Batas gabungan <em>total indicated runout</em> (TIR) API 617 sangat ketat (umumnya $\le 25\%$ dari batas getaran maksimum atau $\le 6\ \mu\text{m}$ tipikal pada area probe); <em>electrical runout</em> tidak tampak pada dial indikator biasa namun terlihat pada probe arus eddy saat <em>slow roll</em>. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Combined runout</em> = jumlah vektor <em>mechanical</em> + <em>electrical runout</em> pada <em>slow roll</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keutuhan dan tingkat magnetisasi sisa (Gauss) lintasan probe poros sebelum perakitan serta rekam vektor <em>slow-roll</em> untuk kompensasi digital. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah bekas ketukan palu atau bercak magnetik kecil (10 Gauss) di lintasan probe menghasilkan pulsa palsu (<em>glitch</em>) 1X/harmonik setara $25\ \mu\text{m}$ sepanjang umur operasi. Latihan: sebutkan cara menghilangkan <em>electrical runout</em> akibat magnet sisa. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik <em>burnishing</em> permukaan lintasan probe di bengkel bubut.</p>
  <h4>Keterkaitan</h4><p>Menjaga keaslian data diagnosis <em>shaft bow</em> Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembacaan <em>slow-roll</em> $30\ \mu\text{m}$ selalu berarti poros bengkok tanpa mengecek magnet sisa.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan ambang Alert, Danger, voting, dan buffered output</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur logika proteksi mesin yang mencegah kerusakan fatal sekaligus menekan risiko <em>trip</em> palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan praktik API 670 edisi ke-6 untuk level alarm, penundaan waktu, <em>trip multiply</em>, dan pemisahan jaringan diagnostik.</p>
  <h4>Poin bahasan</h4><p>Dua ambang: <em>Alert</em> (peringatan dini untuk analisis &amp; tindakan) dan <em>Danger</em> (perintah trip otomatis); logika <em>voting</em> (mis. <em>2oo2</em> pada X dan Y) menahan trip palsu jika satu sensor rusak; <em>time delay</em> 1–3 detik memfilter lonjakan transien sesaat; <em>trip multiply</em> sementara saat melintasi kecepatan kritis. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Not-OK detection</em>: menonaktifkan kanal yang putus kabel agar tidak memicu <em>false trip</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dokumentasi setelan alarm dan pastikan sistem pemantauan kondisi terhubung melalui <em>buffered output</em> satu arah (<em>read-only</em>) tanpa mengganggu jalur proteksi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengaktifkan fitur <em>trip multiply</em> $2\times$ saat <em>startup</em> memungkinkan rotor melewati puncak $N_{cr1}$ singkat tanpa trip prematur, lalu otomatis kembali ke batas normal di kecepatan kerja. Latihan: jelaskan risiko jika fitur <em>trip multiply</em> lupa dinonaktifkan saat operasi tunak. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi SIL3 IEC 61508 untuk kartu elektronik Trip System.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke evaluasi kondisi rutin pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan penganalisis spektrum langsung ke terminal utama kartu monitor tanpa lewat <em>buffered output</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemantauan Kondisi: Trend, Spektrum, dan ISO 20816-3</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan data getaran harian dan analisis spektrum dasar ke dalam keputusan kondisi kesehatan mesin yang terukur.</p>
  <details>
  <summary><h3>A. Evaluasi zona keparahan ISO 20816-3:2022</h3></summary>
  <p><strong>Catatan:</strong> Standar internasional untuk menilai apakah getaran rumah bantalan masih hijau, kuning, oranye, atau merah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan batas kecepatan RMS (mm/s, 10–1.000 Hz) ISO 20816-3:2022 sesuai grup daya dan kekakuan fondasi mesin.</p>
  <h4>Poin bahasan</h4><p>Empat zona: A (baru/sangat baik), B (layak operasi kontinu jangka panjang), C (tidak memuaskan untuk kontinu—jadwalkan perbaikan), D (cukup parah menyebabkan kerusakan—hentikan/koreksi segera); Grup 1 (>300 kW) vs Grup 2 (15–300 kW); fondasi kaku (<em>rigid</em>) vs fleksibel (<em>flexible</em>). [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>Batas RMS mm/s Grup 1: Rigid (A/B=2,3; B/C=4,5; C/D=7,1); Flexible (A/B=3,5; B/C=7,1; C/D=11,0). [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan daya dan tipe fondasi mesin terlebih dahulu, lalu bandingkan pembacaan kecepatan RMS radial (H, V) dan aksial (khusus bantalan tekan) terhadap tabel zona ISO 20816-3. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor 1.500 kW (Grup 1) di atas fondasi beton masif (<em>rigid</em>) dengan bacaan 5,2 mm/s RMS berada di Zona C (perlu investigasi dan rencana perbaikan). Jika di atas struktur baja fleksibel, angka yang sama masih di Zona B. Latihan: tentukan zona untuk mesin 200 kW fondasi kaku pada 3,1 mm/s RMS. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar ISO 20816-2 turbin pembangkit besar >40 MW atau ISO 20816-8 kompresor piston.</p>
  <h4>Keterkaitan</h4><p>Acuan utama pelaporan kesehatan mesin rutin di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan batas <em>rigid support</em> secara kaku pada kompresor di atas struktur baja lepas pantai (<em>offshore skid</em>) yang termasuk <em>flexible support</em>.</p>
  </details>
  <details>
  <summary><h3>B. Analisis tren waktu (overall &amp; 1X vector trending)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa perubahan mendadak sebesar +50% di dalam Zona B sering lebih berbahaya dari angka stabil tinggi di tepi Zona C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca laju pertumbuhan (<em>rate of change</em>) tren amplitudo dan sudut fasa untuk mendeteksi kegagalan berkembang lebih awal.</p>
  <h4>Poin bahasan</h4><p>Tren datar (stabil sehat); tren menanjak bertahap (<em>fouling</em>, keausan bantalan/labirin); tren bertangga/lompat (lepasnya kerak, patah ujung sudu, kelonggaran baru); pelacakan vektor 1X (perubahan fasa $>30^\circ$ sering menjadi sinyal lebih peka dari kenaikan amplitudo). [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Alarm <em>absolute limit</em> vs alarm <em>rate-of-change / deviation from baseline</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kedua parameter secara paralel bersama beban dan suhu ambient untuk menyingkirkan variasi operasional musiman sebelum menerbitkan tiket perawatan. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran 1X naik dari 1,2 menjadi 2,1 mm/s (masih di Zona A ISO!) namun sudut fasanya melompat $45^\circ$ dalam satu jam—indikasi retak/kerusakan baru yang layak langsung diperiksa lebih lanjut. Latihan: bedakan arti fisik kurva tren menanjak linier vs melompat mendadak. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma deteksi anomali <em>machine learning</em>.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat <em>baseline</em> awal Buku 80 Bab 19E.</p>
  <h4>Kesalahan umum</h4><p>Melihat hanya warna lampu hijau/merah ambang absolut dan mengabaikan kecepatan lonjakan tren.</p>
  </details>
  <details>
  <summary><h3>C. Dasar penyusunan parameter spektrum FFT yang benar</h3></summary>
  <p><strong>Catatan:</strong> Memilih <em>Fmax</em>, jumlah garis resolusi (<em>lines</em>), dan rata-rata (<em>averaging</em>) agar puncak penting tidak menyatu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur akuisisi spektrum FFT terpisah untuk domain frekuensi rendah (<em>whirl/stall</em>), menengah (1X–5X), dan tinggi (BPF).</p>
  <h4>Poin bahasan</h4><p>Satu pengaturan FFT tunggal tidak bisa ideal untuk semua gejala: subsinkron butuh <em>Fmax</em> rendah (mis. 200–500 Hz) dengan resolusi halus (<0,5 Hz/line); BPF dan bantalan butuh <em>Fmax</em> tinggi (5–10 kHz); gunakan <em>averaging</em> (mis. 4–8 rata-rata) untuk meredam derau acak. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi $\Delta f = F_{max} / N_{lines}$. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang 3 preset akuisisi spektrum standar: (1) Subsynchronous zoom; (2) Rotor harmonics 0–10X; (3) High-frequency BPF/casing. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika memakai $F_{max}=10.000\text{ Hz}$ dengan hanya 400 garis resolusi, lebar tiap bin adalah $25\text{ Hz}$—mustahil membedakan $0,45\text{X}$ ($45\text{ Hz}$) dari $0,50\text{X}$ ($50\text{ Hz}$) pada rotor 6.000 rpm! Latihan: hitung resolusi $\Delta f$ untuk $F_{max}=200\text{ Hz}$ dan 800 garis. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori kebocoran spektrum (<em>spectral leakage</em>) dan fungsi jendela Flat-Top/Kaiser.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis pengambilan data diagnostik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu preset bawaan pabrik untuk memburu sekaligus <em>rotating stall</em> dan BPF.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan plot spektrum waktu (time waveform) dan orbit</h3></summary>
  <p><strong>Catatan:</strong> Kapan grafik spektrum FFT saja tidak cukup dan membutuhkan tampilan gelombang waktu asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tanda benturan periodik (<em>impacts</em>), pemotongan puncak (<em>clipping</em>), dan bentuk gelombang asimetris pada <em>time waveform</em>.</p>
  <h4>Poin bahasan</h4><p>FFT sangat baik untuk gelombang sinusoidal tunak, tetapi menyembunyikan impuls tajam sesaat (gesekan <em>rub</em>, kelonggaran, atau gangguan sensor); <em>time waveform</em> memperlihatkan langsung apakah ada pukulan tajam sekali per putaran atau bentuk gelombang kotak akibat <em>gap</em> salah. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Crest factor</em> = nilai puncak (peak) / nilai RMS (sinus murni = 1,414; makin tinggi berarti makin banyak impuls). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sandingkan tampilan spektrum FFT dengan <em>time waveform</em> (panjang minimal 4–8 revolusi poros) saat menyelidiki sinyal aneh atau harmonik tinggi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal sensor yang tampak penuh deretan harmonik 1X–10X di FFT ternyata di <em>time waveform</em> hanya berupa satu lonjakan tajam (<em>glitch</em>) dari goresan lintasan probe. Latihan: sebutkan ciri bentuk <em>time waveform</em> saat terjadi <em>probe clipping</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis demodulasi amplop (<em>envelope analysis</em>) bantalan gelinding.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnostik <em>runout</em> (Bab 14D) dan <em>rub</em> (Bab 10D).</p>
  <h4>Kesalahan umum</h4><p>Melakukan diagnosis kelonggaran mekanis dari harmonik FFT tinggi tanpa mengecek keutuhan <em>time waveform</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan pemantauan berkala (route) vs kontinu (online)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mesin kritis tanpa cadangan tidak cukup diperiksa sebulan sekali dengan alat portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan strategi pemantauan proporsional antara peralatan kritis API 670 kontinu dan mesin bantu berkala.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan bulanan (<em>route-based</em>) memadai untuk mesin cadangan/daya kecil berdinamika lambat, tetapi buta terhadap kejadian cepat seperti <em>surge</em>, <em>oil whip</em> mendadak, atau <em>thermal bow</em> saat <em>startup</em>; mesin kritis tak bercadangan memerlukan pemantauan <em>online</em> kontinu dengan perekaman otomatis saat alarm (<em>transient capture</em>). [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Unspared critical asset</em>: wajib proteksi kontinu + perekaman <em>transient/waterfall</em> otomatis. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan seluruh aset turbomachinery di pabrik berdasarkan kekritisan proses dan waktu henti untuk menentukan tingkat investasi instrumentasi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insiden <em>deep surge</em> yang berlangsung hanya 15 detik tidak akan pernah tertangkap oleh jadwal pemeriksaan portabel bulanan; hanya sistem <em>online</em> ber-<em>trigger</em> yang menyimpan buktinya. Latihan: sebutkan 3 pemicu penyimpanan data otomatis (<em>snapshot trigger</em>) yang ideal. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang program manajemen aset CBM menyeluruh (milik rumpun Perawatan Prediktif).</p>
  <h4>Keterkaitan</h4><p>Menutup blok instrumentasi dan pemantauan sebelum integrasi diagnosis Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menunda pemasangan sistem <em>online</em> pada kompresor tunggal kritis hanya karena biaya sensor dianggap mahal dibanding biaya <em>downtime</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metodologi Diagnosis Terpadu Rotor Tidak Sehat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum alur kerja sistematis dari munculnya gejala awal hingga isolasi akar masalah yang terbukti data.</p>
  <details>
  <summary><h3>A. Pohon keputusan diagnosis berbasis frekuensi dominan</h3></summary>
  <p><strong>Catatan:</strong> Peta cepat menyaring belasan kandidat kerusakan berdasarkan rasio frekuensi utama $f/f_r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan diagram alur diagnosis tingkat pertama dari kelompok subsinkron, sinkron (1X), harmonik rendah (2X–3X), hingga frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Subsinkron ($<1\text{X}$): cek <em>rotating stall</em>, <em>oil whirl/whip</em>, <em>gas whirl</em>, <em>rub</em>. Sinkron ($1\text{X}$): cek <em>unbalance</em>, <em>shaft bow</em>, <em>runout</em>, <em>eccentricity</em>, resonansi. Harmonik ($2\text{X}/3\text{X}$): cek <em>misalignment</em>, <em>looseness</em>, <em>pipe strain</em>. Tinggi: cek BPF, gigi, bantalan gelinding. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan saring: Frekuensi dominan → Arah/orbit/fasa → Sensitivitas proses/rpm. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ketiga tahap penyaringan secara berurutan agar tidak meloncat ke kesimpulan dini sebelum bukti pembanding terkumpul. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak dominan $1\text{X}$ radial berorbit elips mulus dan fasa stabil → saring lanjut apakah muncul sejak <em>slow roll</em> (<em>bow</em>) atau nol saat rpm rendah (<em>unbalance</em>). Latihan: buat peta pohon keputusan 1 halaman untuk 6 gejala utama turbomachinery. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis keahlian kegagalan metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 2–15 ke dalam satu protokol kerja.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada tahap frekuensi dominan tanpa memverifikasi arah getaran dan uji korelasi proses.</p>
  </details>
  <details>
  <summary><h3>B. Uji sensitivitas perubahan beban, tekanan, dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perubahan parameter operasi aman untuk memancing reaksi gejala tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji sensitivitas terkendali guna memisahkan penyebab aerodinamis, termal, dan mekanis.</p>
  <h4>Poin bahasan</h4><p>Uji beban/aliran (buka sedikit <em>recycle</em>): mengidentifikasi <em>surge/stall/gas whirl</em>. Uji suhu oli (geser $\pm 5\text{ °C}$ aman): menguji sensitivitas <em>oil whirl</em>. Uji perubahan rpm kecil ($\pm 3\text{--}5\%$ aman): memisahkan resonansi struktural dan kecepatan kritis dari gaya paksa murni. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan uji wajib didokumentasikan waktu mulai–selesai dan tetap di bawah batas <em>Alert</em>. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan satu perubahan variabel pada satu waktu (<em>single-variable change</em>) selama 10–15 menit lalu amati reaksi spektrum dan fasa. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan bukaan <em>recycle</em> +10% langsung memangkas puncak $0,18\text{X}$ dari $40\ \mu\text{m}$ ke $3\ \mu\text{m}$ dalam hitungan detik—memastikan pemicu aerodinamis di difusor tanpa menghentikan produksi. Latihan: jelaskan mengapa dua variabel tidak boleh diubah bersamaan saat uji diagnosis. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mendorong mesin melewati ambang batas keselamatan API 670.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada penyelidikan kasus nyata Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengubah suhu oli, tekanan keluar, dan rpm serentak sehingga tim tidak bisa tahu variabel mana yang meredam getaran.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi silang antar-sinyal proses, suhu, dan getaran</h3></summary>
  <p><strong>Catatan:</strong> Membangun narasi kausal yang utuh dengan menggabungkan bukti dari DCS dan sistem vibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tanda anomali getaran dengan bukti pendukung pada tekanan, suhu bantalan, posisi aksial, dan arus motor.</p>
  <h4>Poin bahasan</h4><p>Kenaikan <em>unbalance</em> jarang mengubah suhu buang; <em>rubbing</em> menaikkan suhu lokal dan dapat memicu lonjakan derau; <em>gas whirl</em> memuncak tepat saat tekanan buang tinggi; <em>axial thrust overload</em> menaikkan suhu pad tekan bersamaan dengan pergeseran $\Delta z$. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan 3-bukti independen (getaran + parameter proses + gejala termal/mekanis). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat lembar garis waktu (<em>timeline overlay</em>) yang menumpuk grafik getaran, aliran, tekanan, suhu pad, dan posisi aksial dalam satu sumbu waktu kejadian. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan getaran radial 1X yang berlangsung serentak dengan lompatan suhu pad tekan sisi aktif $+18\text{ °C}$ dan penurunan tekanan rongga <em>balance piston</em> menunjuk satu akar masalah bersama. Latihan: susun 3 bukti pendukung untuk mengonfirmasi <em>diffuser rotating stall</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi data otomatis ERP/SAP.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin pembuktian untuk Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan sensor rusak semata hanya karena grafik getaran tampak tidak biasa tanpa mengecek data proses.</p>
  </details>
  <details>
  <summary><h3>D. Kapan perlu analisis getaran atau rotordinamik penuh</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas kompetensi diagnosis lapangan dasar dan kapan harus melibatkan spesialis eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi kompleks yang wajib dirujuk ke studi rotordinamik FEA atau audit spesialis vibrasi lanjut.</p>
  <h4>Poin bahasan</h4><p>Pemicu rujukan penuh: getaran subsinkron persisten tidak mempan mitigasi beban/oli; retak poros yang dicurigai (pertumbuhan 1X/2X progresif saat <em>coast-down</em>); <em>Morton effect</em> berulang; perubahan konfigurasi/<em>re-rate</em> rotor mayor; atau hasil <em>balancing</em> lapangan gagal menurunkan amplitudo. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkup studi spesialis: analisis stabilitas <em>log-dec</em>, <em>forced unbalance response</em>, <em>torsional analysis</em>. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim paket data lengkap (<em>buffered waveforms</em>, plot Bode/Polar, gambar mekanis bantalan/perapat, dan riwayat perawatan) agar spesialis tidak bekerja dari nol. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rencana menaikkan kecepatan operasi kompresor sebesar +12% di luar jangkauan kecepatan uji awal wajib didahului studi ulang rotordinamik lateral dan torsional penuh. Latihan: sebutkan 3 situasi di mana tindakan <em>field balancing</em> harus ditolak sebelum studi lanjut. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melaksanakan perhitungan numerik <em>log-dec</em> FEA.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku terhadap layanan spesialis rotordinamik.</p>
  <h4>Kesalahan umum</h4><p>Terus mencoba memperbaiki rotor bergejala <em>cracked shaft</em> atau <em>oil whip</em> dengan penyeimbangan massa berulang kali.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan temuan teknis untuk keputusan manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan diagnosis kompleks dalam bahasa risiko, opsi mitigasi, dan dampak waktu henti yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan teknis eksekutif yang memisahkan fakta terverifikasi, tingkat kepastian hipotesis, dan rekomendasi terukur.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan: (1) status keparahan saat ini (Zona ISO / margin ke trip); (2) bukti data utama; (3) peringkat kandidat akar masalah; (4) opsi tindakan jangka pendek (pembatasan operasi) dan permanen (perbaikan saat <em>turnaround</em>); (5) risiko jika dibiarkan. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kepastian diagnosis: Terkonfirmasi / Sangat Mungkin / Perlu Verifikasi Tambahan. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari jargon sinyal tanpa arti bisnis: terjemahkan temuan getaran menjadi dampak langsung (mis. batas beban maksimum aman, sisa waktu menuju overhaul). [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih menulis 'puncak 0,44X naik 15 dB', tuliskan 'terdeteksi ketidakstabilan film oli bantalan pada kecepatan penuh (Zona C ISO 20816-3); disarankan membatasi tekanan operasi hingga jadwal overhaul untuk penggantian ke <em>tilting-pad bearing</em>'. Latihan: tulis satu paragraf ringkasan eksekutif untuk kasus <em>rotating stall</em>. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata kelola anggaran belanja modal korporat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke blok <em>field balancing</em> (Bab 17–18).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan ketidakpastian diagnosis di balik klaim mutlak sebelum inspeksi fisik mengonfirmasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penyeimbangan Lapangan (Field Balancing) Satu Bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode praktis mengoreksi ketidakseimbangan statis di lokasi tanpa harus membongkar rotor ke bengkel penyeimbangan.</p>
  <details>
  <summary><h3>A. Syarat kelayakan sebelum melakukan field balancing</h3></summary>
  <p><strong>Catatan:</strong> Checklist wajib agar Anda tidak mencoba menyeimbangkan masalah yang sebenarnya bukan <em>unbalance</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi seluruh prasyarat teknis dan keselamatan sebelum memasang beban uji pada rotor di lapangan.</p>
  <h4>Poin bahasan</h4><p>Puncak 1X harus dominan, stabil amplitudo &amp; fasanya (dalam $\pm 10^\circ$), tidak ada <em>looseness</em>, <em>soft foot</em>, <em>pipe strain</em>, <em>misalignment</em> berat, <em>rubbing</em>, maupun getaran subsinkron; rotor harus sudah pada kesetimbangan termal; pastikan akses aman ke bidang koreksi dan prosedur LOTO (<em>Lockout/Tagout</em>). [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>LOTO</em>: isolasi energi penuh sebelum membuka penutup kopling/akses rotor. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa 7 syarat pra-<em>balancing</em> sebelum mencatat vektor awal ($\vec{O}$); batalkan penyeimbangan jika ada satu gejala mekanis berat yang belum tuntas. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: upaya menyeimbangkan kipas industri yang mengalami <em>soft foot</em> 0,4 mm selalu gagal menghasilkan hasil berulang tiap kali baut dikencangkan ulang. Latihan: sebutkan dua bahaya serius jika memasang beban uji sebelum <em>thermal equilibrium</em> tercapai. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian keselamatan listrik LOTO spesifik pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat diagnosis Bab 9 dan Bab 11 sebelum kalkulasi vektor Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>field balancing</em> sebagai obat sapu jagat untuk segala getaran tinggi di atas batas ISO 20816-3.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran vektor awal (O) dan pemilihan trial weight</h3></summary>
  <p><strong>Catatan:</strong> Menentukan massa uji yang cukup besar untuk menggeser getaran namun cukup aman tidak merusak bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung massa <em>trial weight</em> ($T$) perkiraan dan menentukan sudut penempatannya.</p>
  <h4>Poin bahasan</h4><p>Rumus praktis gaya uji: usahakan gaya sentrifugal <em>trial weight</em> sekitar 5–10% dari berat statis rotor per bidang pendukung ($F_t = m_t r \omega^2 \approx 0,10 W_{rotor}$), agar terjadi perubahan amplitudo minimal 20–30% atau geseran fasa minimal $20^\circ\text{--}30^\circ$. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_t \approx \frac{0,10 \cdot m_r \cdot g}{r \cdot \omega^2}$ (acuan aman awal; sesuaikan dengan batas maksimum vendor). [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam vektor awal $\vec{O}$ (amplitudo &amp; fasa 1X) pada kecepatan kerja stabil, hentikan aman (LOTO), pasang <em>trial weight</em> terkunci kuat di sudut tercatat, lalu jalankan kembali ke kecepatan identik. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk rotor 100 kg berkecepatan 3.000 rpm ($\omega = 314,2\text{ rad/s}$) dengan jari-jari koreksi $r=0,20\text{ m}$, gaya 10% berat = $98,1\text{ N}$, memberi $m_t \approx 98,1 / (0,20 \times 314,2^2) = 5,0\text{ g}$. Latihan: hitung $m_t$ jika kecepatan kerja hanya 1.500 rpm. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan perhitungan koefisien pengaruh awal dari model FEA.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi perhitungan vektor koreksi di subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>trial weight</em> terlalu kecil sehingga perubahannya tenggelam di dalam derau instrumen, atau terlalu besar hingga memicu trip getaran.</p>
  </details>
  <details>
  <summary><h3>C. Metode vektor grafis dan koefisien pengaruh 1-bidang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksak massa dan sudut koreksi akhir dari dua kali putaran ukur ($\vec{O}$ dan $\vec{O+T}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan <em>single-plane influence coefficient</em> secara kompleks (aljabar vektor) dan verifikasi grafis.</p>
  <h4>Poin bahasan</h4><p>Hitung vektor pengaruh beban uji $\vec{T}_{eff} = (\vec{O+T}) - \vec{O}$; koefisien pengaruh $\vec{\alpha} = \vec{T}_{eff} / \vec{T}$; beban koreksi akhir $\vec{C} = -\vec{O} / \vec{\alpha}$ (dibaca sebagai massa baru dan sudut penempatan relatif terhadap lokasi <em>trial weight</em>). [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\vec{C} = -\frac{\vec{O}}{(\vec{O+T}) - \vec{O}} \cdot \vec{T}$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ketiga vektor $\vec{O}$, $\vec{O+T}$, dan $\vec{T}_{eff}$ pada diagram kutub untuk mengecek kewajaran sudut dan mencegah kesalahan konvensi arah putaran (CW vs CCW). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\vec{O} = 50\angle 60^\circ\ \mu\text{m}$, setelah pasang $T = 10\text{ g}\angle 0^\circ$ diperoleh $\vec{O+T} = 40\angle 110^\circ\ \mu\text{m}$. Selisih vektor $\vec{T}_{eff} = 40\angle 110^\circ - 50\angle 60^\circ = 39,1\angle 188,4^\circ\ \mu\text{m}$, maka $|\vec{C}| = (50/39,1)\times 10 = 12,8\text{ g}$. Latihan: tentukan sudut penempatan akhir $\angle C$ secara eksak. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan formulasi statistik <em>least-squares</em> multi-kecepatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar ekspansi ke matriks dua bidang pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melepas <em>trial weight</em> lupa dikompensasi atau membiarkannya terpasang padahal sudutnya tidak cocok dengan $\vec{C}$.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan dan penggabungan beban koreksi (weight splitting)</h3></summary>
  <p><strong>Catatan:</strong> Cara memasang beban koreksi teoretis ketika lokasi sudut eksaknya jatuh di antara dua lubang baut atau sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi satu vektor massa koreksi menjadi dua beban komponen pada lubang baut/sudu terdekat yang mengapit sudut target.</p>
  <h4>Poin bahasan</h4><p>Misalkan sudut target $\theta_C$ diapit dua lubang pada sudut $\theta_1$ dan $\theta_2$; gunakan hukum sinus untuk menghitung massa $m_1$ dan $m_2$ sehingga penjumlahan vektornya persis sama dengan vektor $\vec{C}$. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$m_1 = m_C \frac{\sin(\theta_2 - \theta_C)}{\sin(\theta_2 - \theta_1)}$; $m_2 = m_C \frac{\sin(\theta_C - \theta_1)}{\sin(\theta_2 - \theta_1)}$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi hasil pembagian dengan menjumlahkan kembali komponen kosinus dan sinus dari $m_1$ dan $m_2$ untuk memastikan tidak ada selisih vektor. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila massa koreksi $20\text{ g}$ harus dipasang pada $15^\circ$ sementara lubang hanya tersedia di $0^\circ$ dan $45^\circ$, maka $m_1 = 20\sin(30^\circ)/\sin(45^\circ) = 14,1\text{ g}$ di $0^\circ$ dan $m_2 = 20\sin(15^\circ)/\sin(45^\circ) = 7,3\text{ g}$ di $45^\circ$. Latihan: cek kembali jumlah vektor $m_1$ dan $m_2$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelasan baja penyeimbang permanen sesuai kode pengelasan.</p>
  <h4>Keterkaitan</h4><p>Langkah eksekusi mekanis setelah hitungan subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Membagi beban hanya berdasarkan perbandingan linier jarak sudut (tanpa fungsi sinus) pada jarak antar-lubang yang lebar.</p>
  </details>
  <details>
  <summary><h3>E. Uji verifikasi (trim run) dan kriteria selesai balancing</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan perbaikan benar-benar tercapai dan kapan perlu putaran penyempurnaan (<em>trim run</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keberhasilan penyeimbangan lapangan terhadap target ISO 20816-3 Zona A/B dan mendokumentasikan vektor sisa.</p>
  <h4>Poin bahasan</h4><p>Setelah beban koreksi terpasang (dan <em>trial weight</em> dilepas kecuali diperhitungkan), jalankan mesin pada kecepatan dan suhu identik; bila amplitudo 1X belum mencapai target, hitung ulang koefisien pengaruh terbaru dan lakukan satu <em>trim run</em> kecil; arsipkan laporan akhir lengkap (massa, sudut, jari-jari, getaran awal vs akhir). [S-1], [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan getaran tipikal satu langkah baik: $70\text{--}90\%$ dari amplitudo 1X awal. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pula apakah harmonik lain (2X/3X) tetap rendah dan suhu bantalan stabil setelah penyeimbangan selesai. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika getaran awal $50\ \mu\text{m}$ turun ke $9\ \mu\text{m}$ setelah langkah koreksi pertama (pengurangan 82%) dan stabil di Zona A, penyeimbangan dianggap selesai tanpa perlu membongkar mesin lagi. Latihan: sebutkan dua penyebab mengapa <em>trim run</em> gagal menurunkan getaran meski hitungan vektor benar. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi mutu keseimbangan bengkel.</p>
  <h4>Keterkaitan</h4><p>Menutup metode 1-bidang sebelum masuk ke 2-bidang di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui hasil penyeimbangan ketika getaran turun di satu bantalan namun ternyata melompat naik di bantalan sebelahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penyeimbangan Dua Bidang dan Tantangan Rotor Fleksibel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep vektor ke dua bidang koreksi untuk mengatasi ketidakseimbangan kopel dan interaksi silang (<em>cross-effect</em>) antar-bantalan.</p>
  <details>
  <summary><h3>A. Matriks koefisien pengaruh dua bidang (2×2)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana memasang beban di bidang kiri juga ikut menggeser getaran di bantalan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan matriks 2×2 dari tiga kali putaran ukur ($\vec{O}$, uji bidang 1, uji bidang 2) untuk menghitung dua massa koreksi simultan.</p>
  <h4>Poin bahasan</h4><p>Catat vektor awal $(O_A, O_B)$ di bantalan A &amp; B; pasang beban uji $T_1$ di bidang 1 → catat $(V_{A1}, V_{B1})$; lepas $T_1$, pasang $T_2$ di bidang 2 → catat $(V_{A2}, V_{B2})$; hitung 4 koefisien pengaruh $\alpha_{ij}$ lalu selesaikan sistem linier kompleks untuk mendapatkan $(C_1, C_2)$. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\begin{bmatrix}\alpha_{A1} & \alpha_{A2}\\ \alpha_{B1} & \alpha_{B2}\end{bmatrix} \begin{bmatrix}C_1\\ C_2\end{bmatrix} = -\begin{bmatrix}O_A\\ O_B\end{bmatrix}$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perangkat lunak/kalkulator bilangan kompleks untuk menyelesaikan invers matriks 2×2 dan pastikan determinan matriks tidak mendekati nol (<em>well-conditioned</em>). [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika beban di ujung kopling kiri menggeser bacaan bantalan kiri $30\ \mu\text{m}$ dan bantalan kanan $18\ \mu\text{m}$, efek silang $\alpha_{B1}$ cukup besar sehingga metode 1-bidang pasti gagal; matriks 2×2 menyelesaikannya serentak dalam satu koreksi. Latihan: tuliskan rumus eksplisit elemen $\alpha_{A1}$ dan $\alpha_{B2}$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas algoritma ke <em>least-squares</em> $M$-sensor × $N$-bidang penuh.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung dari konsep dasar 1-bidang Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa melepas beban uji $T_1$ sebelum memasang $T_2$ pada prosedur uji standar sehingga persamaan matriks menjadi kacau.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan komponen in-phase dan out-of-phase (static-couple)</h3></summary>
  <p><strong>Catatan:</strong> Teknik klasik memecahkan keseimbangan dua bidang secara intuitif ketika efek silang antar-bantalan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan getaran kedua bantalan menjadi komponen statis (sefasa) dan komponen kopel (berlawanan fasa).</p>
  <h4>Poin bahasan</h4><p>Pada rotor simetris, $\vec{V}_{static} = (\vec{O}_A + \vec{O}_B)/2$ dikoreksi oleh beban sefasa di kedua bidang; $\vec{V}_{couple} = (\vec{O}_A - \vec{O}_B)/2$ dikoreksi oleh beban berlawanan fasa ($180^\circ$) di kedua bidang. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\vec{O}_A = \vec{V}_{static} + \vec{V}_{couple}$; $\vec{O}_B = \vec{V}_{static} - \vec{V}_{couple}$. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vektor statis dan kopel awal untuk mengetahui jenis ketidakseimbangan mana yang dominan sebelum memilih strategi penyeimbangan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\vec{O}_A = 40\angle 0^\circ$ dan $\vec{O}_B = 40\angle 180^\circ$, maka $\vec{V}_{static} = 0$ dan $\vec{V}_{couple} = 40\angle 0^\circ$—100% ketidakseimbangan kopel murni! Latihan: hitung $\vec{V}_{static}$ dan $\vec{V}_{couple}$ jika $\vec{O}_A = 50\angle 20^\circ$ dan $\vec{O}_B = 30\angle 20^\circ$. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk rotor sangat asimetris atau bertumpuan tidak identik.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali ke klasifikasi <em>unbalance</em> Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pembagian statis–kopel simetris pada rotor gantung (<em>overhung</em>) yang sangat tidak simetris.</p>
  </details>
  <details>
  <summary><h3>C. Penyeimbangan multi-bidang dan pengenalan modal balancing</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rotor turbin/kompresor fleksibel panjang tidak cukup diseimbangkan di satu kecepatan rendah saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep dasar <em>modal balancing</em> yang menargetkan ragam getar pertama, kedua, dan ketiga secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Beban koreksi simetris di tengah poros memengaruhi mode 1 tetapi tidak mengubah mode 2 (titik simpul/<em>node</em> di tengah); sebaliknya, sepasang beban berlawanan fasa di ujung mengoreksi mode 2 tanpa merusak mode 1; <em>balancing</em> lapangan pada rotor fleksibel hanya dilakukan di luar kecepatan kritis dengan pemantauan <em>Bode plot</em> penuh. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Mode 1 (<em>in-phase</em>) → simpul di bantalan; Mode 2 (<em>S-shape/out-of-phase</em>) → simpul di tengah poros. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali apakah masalah 1X terjadi terutama saat melintasi $N_{cr1}$ (kandidat koreksi simetris) atau terus menanjak mendekati $N_{cr2}$ (kandidat koreksi kopel). [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyeimbangkan kompresor fleksibel 10 tingkat hanya di mesin kecepatan rendah bengkel (<em>rigid balance</em>) sering tidak cukup karena lendutan elastis pada 10.000 rpm membangkitkan mode 2. Latihan: gambarkan letak pemasangan beban koreksi yang memadamkan mode 1 tanpa mengganggu mode 2. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur standar ISO 21940-12 <em>flexible rotor balancing</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasan rotor fleksibel Bab 7B dengan batas kompetensi Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Memasang beban koreksi besar di tengah poros hanya untuk meredam mode 2 (usaha sia-sia karena berada di titik simpul).</p>
  </details>
  <details>
  <summary><h3>D. Jebakan umum field balancing: non-linieritas dan repeatabilitas</h3></summary>
  <p><strong>Catatan:</strong> Tanda-tanda yang memaksa Anda berhenti dan membatalkan perhitungan vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi di mana asumsi linieritas koefisien pengaruh dilanggar sehingga solusi matematis menjadi tidak akurat.</p>
  <h4>Poin bahasan</h4><p>Penyebab non-linieritas: kelonggaran mekanis, <em>rubbing</em>, <em>oil whip</em>, <em>thermal bow</em> berubah selama uji, atau resonansi struktur dekat kecepatan kerja; tanda bahaya: perubahan fasa tidak terulang saat pengujian diulang tanpa mengubah beban. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pengulangan: dua pengukuran pada kondisi identik seharusnya berbeda $<10\%$ amplitudo dan $<10^\circ$ fasa. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan proses jika hasil <em>run</em> verifikasi menyimpang jauh dari prediksi linier matriks dan kembali lakukan audit mekanis Bab 11 &amp; 16. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pemasangan beban uji $10\text{ g}$ tidak mengubah getaran, tetapi beban $20\text{ g}$ justru menggesernya $60\ \mu\text{m}$ secara tak proporsional, curigai adanya <em>rub</em> atau kelonggaran tumpuan. Latihan: sebutkan 3 tindakan awal ketika perhitungan matriks 2×2 gagal memberikan penurunan getaran. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik optimasi non-linier iteratif.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin evaluasi lapangan pada Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah putaran <em>trial weight</em> hingga 6–7 kali tanpa memeriksa apakah mesin berperilaku linier.</p>
  </details>
  <details>
  <summary><h3>E. Pengikatan mekanis aman beban koreksi permanen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin beban penyeimbang kecil tidak berubah menjadi peluru berkecepatan ratusan meter per detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria perhitungan gaya sentrifugal dan penguncian mekanis beban koreksi pada turbomachinery kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Beban koreksi 50 gram pada jari-jari 200 mm di 10.000 rpm mengalami gaya sentrifugal lebih dari 1 ton! Gunakan hanya baut kelas mutu tinggi dengan pengunci kimia/mekanis (<em>tab washer / lock-wire / peening</em>) atau pengurangan massa (<em>grinding/drilling</em>) yang diizinkan OEM; catat lokasi dan massa di arsip permanen mesin. [S-2]</p>
  <h4>Definisi &amp; notasi</h4><p>$F_c = m r \omega^2$: naik kuadratik terhadap kecepatan putar. [S-2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya sentrifugal maksimum beban koreksi pada kecepatan <em>overspeed trip</em> (mis. 115% rpm) sebelum mengizinkan mesin dinyalakan. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $m = 0,020\text{ kg}$, $r = 0,20\text{ m}$, $N = 10.000\text{ rpm}$ ($\omega = 1.047\text{ rad/s}$) menghasilkan gaya sentrifugal $F_c = 4.386\text{ N}$ ($\approx 447\text{ kgf}$) hanya pada satu baut kecil! Latihan: hitung gaya sentrifugal ulang saat <em>overspeed</em> 115%. [S-2]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kualifikasi las penyeimbang permanen ASME IX.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keselamatan fisik seluruh bab <em>field balancing</em>.</p>
  <h4>Kesalahan umum</h4><p>Memasang ring/baut biasa non-spesifikasi di bidang kopling berkecepatan tinggi tanpa memperhitungkan gaya sentrifugal saat <em>overspeed</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Kegagalan Nyata 1: Kompresor Pipa Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rekonstruksi kegagalan getaran dan ketidakstabilan nyata pada kompresor sentrifugal stasiun pipa gas beserta langkah koreksinya.</p>
  <details>
  <summary><h3>A. Kasus 1A: Diffuser rotating stall pada tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Gejala getaran subsinkron rendah ($0,18\text{X}$) yang muncul hanya saat aliran pengiriman gas turun di musim sepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri rantai bukti yang membuktikan sumber getaran subsinkron berasal dari <em>vaneless diffuser stall</em>, bukan bantalan jurnal.</p>
  <h4>Poin bahasan</h4><p>Kompresor 9.600 rpm ($160\text{ Hz}$); puncak subsinkron $29\text{ Hz}$ ($0,18\text{X}$) muncul saat debit turun di bawah 75% desain; tidak terkunci di $f_{cr1}$ dan lenyap dalam 5 detik ketika <em>recycle</em> dibuka +12%; solusi jangka pendek: naikkan margin SCL sementara; solusi permanen saat <em>turnaround</em>: penyempitan lebar difusor (<em>diffuser pinch</em>). [S-3], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator utama: $f/f_r = 0,18$ + sensitif tinggi terhadap perubahan laju aliran. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan protokol <em>flow-change test</em> (Bab 16B) untuk mengonfirmasi sumber aerodinamis sebelum mengambil keputusan pembongkaran. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan waktu dan biaya besar tercapai karena tim menolak mengganti bantalan <em>tilting-pad</em> yang sehat dan langsung menargetkan modifikasi lebar difusor. Latihan: sebutkan mengapa getaran ini tidak pernah memicu <em>surge counter</em> standar berbasis fluktuasi aliran besar. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan identitas perusahaan atau lokasi fasilitas rahasia.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung Bab 4D, 5A, dan 16B.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggantian bantalan jurnal berulang kali akibat salah menduga puncak $0,18\text{X}$ sebagai masalah mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 1B: Gas whirl akibat keausan balance piston seal</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana naiknya tekanan kerja dan keausan labirin menembus redaman <em>tilting-pad bearing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perkembangan bertahap getaran subsinkron terkunci $f_{cr1}$ akibat membesarnya gaya silang perapat bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Setelah 3 tahun operasi, getaran subsinkron tepat di $f_{cr1} = 68\text{ Hz}$ mulai muncul saat rasio tekanan mencapai puncak; bersamaan dengan kenaikan tekanan rongga <em>balance piston</em> dan suhu bantalan aksial; solusi permanen: ganti perapat labirin menjadi <em>hole-pattern damper seal</em> ditambah <em>swirl brake</em>. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Pemicu: kepadatan gas tinggi + keausan gigi labirin meningkatkan gaya silang $k_{xy}$. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi korelasi tren antara posisi aksial/suhu pad tekan dan ambang beban munculnya puncak $f_{cr1}$. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modifikasi <em>hole-pattern seal</em> mengembalikan ambang kestabilan jauh melampaui beban maksimum sehingga kompresor kembali berjalan mulus pada 100% tekanan. Latihan: sebutkan peran <em>swirl brake</em> dalam melengkapi <em>hole-pattern seal</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menampilkan perhitungan FEA rotordinamik proprietary.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung dari Bab 8C dan Bab 13A–13C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan putar berharap bisa melampaui frekuensi subsinkron $f_{cr1}$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 1C: Kegagalan dry gas seal pasca-deep surge</h3></summary>
  <p><strong>Catatan:</strong> Rantai peristiwa dari gangguan listrik sesaat menuju kerusakan fatal perapat dan pelepasan gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan sebab-akibat antara lonjakan suhu/gaya aksial <em>deep surge</em> dengan rusaknya film gas DGS.</p>
  <h4>Poin bahasan</h4><p>Gangguan tegangan listrik menurunkan rpm sesaat; katup <em>recycle</em> tua lambat membuka; terjadi 4 siklus <em>deep surge</em> keras disertai lonjakan suhu isap $+45\text{ °C}$ dan hentakan aksial; pasca-kejadian, aliran <em>primary vent</em> DGS melompat 5× lipat dan memicu trip ESD; akar masalah ganda: katup lambat (Buku 80) dan ketiadaan inspeksi gerbang pasca-<em>surge</em> (Bab 3E). [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kritis: laju kenaikan $T_1/T_2$, <em>axial float</em>, dan <em>primary vent flow</em> DGS. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan peninjauan silang rekaman cepat 10 detik seputar momen <em>voltage dip</em> untuk memisahkan urutan kegagalan pertama (<em>first-out</em>). [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penerapan gerbang <em>return-to-service</em> pasca-<em>surge</em> dan penggantian aktuator <em>recycle</em> cepat mencegah terulangnya kerusakan kartrid DGS kedua. Latihan: jelaskan mengapa <em>secondary barrier seal</em> sangat vital saat <em>primary seal</em> gagal. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya klaim asuransi kerusakan DGS.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3A, 3C, 3E, dan 13D bersama Buku 80.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>restart</em> langsung segera seusai trip <em>voltage dip</em> tanpa memeriksa tren <em>primary vent</em> DGS.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 1D: Kerusakan small-bore piping akibat pulsasi surge</h3></summary>
  <p><strong>Catatan:</strong> Bahaya tersembunyi kelelahan akustik dan getaran rendah-frekuensi pada pipa instrumen kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana resonansi pipa cabang instrumen berujung kebocoran gas bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Getaran berulang dari <em>mild/deep surge</em> berfrekuensi $4\text{--}8\text{ Hz}$ bertepatan dengan frekuensi alami pipa tap $\Delta P$ 1/2 inci yang dipasang panjang tanpa penopang kaku; las pangkal retak lelah dan memicu kebocoran gas; tindakan koreksi: perpendek panjang kantilever, pasang penyangga <em>gusset</em> ganda, dan perkuat las. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami pipa kantilever $\propto \sqrt{EI / (m L^3)}$ (sangat turun jika panjang $L$ besar). [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi seluruh sambungan pipa kecil (tap instrumen, drain, vent) di sekitar flensa kompresor untuk menemukan massa menggantung tak ditopang. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan penyangga segitiga kaku (<em>gusset brace</em>) di sepanjang pipa tap tekanan memotong amplitudo getaran ujung pipa hingga di bawah 10% nilai sebelumnya. Latihan: sebutkan mengapa katup berat di ujung pipa kecil memperparah bahaya patah lelah. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar detail las pipa cabang API/ASME.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pipa instrumen panjang bergetar bebas asalkan belum bocor.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran kunci stasiun kompresor pipa gas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip pencegahan berlapis yang dapat langsung diterapkan di seluruh jaringan transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonsolidasikan empat pelajaran operasional utama dari studi kasus kegagalan kompresor pipa gas.</p>
  <h4>Poin bahasan</h4><p>Pelajaran utama: (1) pastikan independensi dan resolusi rekaman subsinkron di bawah 50 Hz; (2) periksa sensitivitas beban/aliran sebelum menyalahkan bantalan; (3) perhatikan kebersihan dan kondisi batas <em>balance piston seal</em>; (4) tegakkan gerbang inspeksi DGS &amp; SBP setiap kali terjadi <em>deep surge</em>. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip <em>defense-in-depth</em>: deteksi dini → kontrol cepat → proteksi → inspeksi pasca-kejadian. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan empat poin ini sebagai tolok ukur audit keselamatan operasional tahunan stasiun kompresor pipa. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun yang menerapkan peninjauan rutin spektrum subsinkron bulanan berhasil menekan <em>unplanned downtime</em> akibat kegagalan perapat dan bantalan secara dramatis. Latihan: pilih satu pelajaran paling relevan dengan kondisi pabrik Anda dan susun rencana verifikasi 1 halaman. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup regulasi keselamatan transmisi gas lintas negara.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju studi kasus turbin gas pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh masalah masa lalu akan hilang otomatis hanya karena unit telah diganti dengan mesin baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Kegagalan Nyata 2: Turbin Gas dan Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kegagalan rotor, ketidakstabilan termal, dan kerusakan sudu akibat <em>rotating stall</em> pada turbin gas dan kompresor aksial industri.</p>
  <details>
  <summary><h3>A. Kasus 2A: High-cycle fatigue sudu kompresor akibat part-span stall</h3></summary>
  <p><strong>Catatan:</strong> Kerusakan senyap yang dimulai dari jam-jam panjang operasi pada beban rendah dan <em>turndown</em> ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri bagaimana operasi lama di zona <em>part-span rotating stall</em> memicu patah lelah sudu tingkat awal.</p>
  <h4>Poin bahasan</h4><p>Kompresor aksial turbin gas beroperasi berbulan-bulan pada 55% beban dengan VSV sedikit menyimpang dari jadwal; frekuensi pulsa <em>stall</em> bertepatan dengan frekuensi tekuk pertama sudu; retak lelah tumbuh dari pangkal sisi isap hingga satu sudu patah dan merusak baris belakang (<em>cascade FOD</em>). Solusi: kalibrasi ulang jadwal VSV dan larang operasi kontinu di zona rendah tak terlindungi. [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>HCF (<em>high-cycle fatigue</em>): patah tanpa deformasi plastis besar, tampak tanda garis pantai (<em>beach marks</em>) halus pada permukaan patahan. [S-5]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit riwayat distribusi beban (histogram jam operasi vs bukaan VSV/aliran) untuk mengidentifikasi eksposur jangka panjang di zona rawan <em>stall</em>. [S-5]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan boroskop berkala dan kalibrasi ulang <em>unison ring</em> VSV dapat mencegah patah sudu bernilai jutaan dolar. Latihan: sebutkan perbedaan tampilan fisik permukaan patah lelah (HCF) vs patah beban berlebih mendadak (<em>overload</em>). [S-5]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian metalografi SEM pada patahan sudu.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4B, 6D, dan Buku 80 Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengira operasi beban rendah selalu lebih 'awet' bagi turbin gas dibanding operasi beban desain penuh.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2B: Thermal bow saat hot restart tanpa slow roll</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana menghemat 45 menit waktu tunggu justru berujung overhaul poros bernilai besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis urutan kejadian <em>hogging</em> rotor, <em>partial rub</em>, dan munculnya <em>permanent bow</em> pada turbin uap/gas.</p>
  <h4>Poin bahasan</h4><p>Setelah trip mendadak saat beban penuh, tim operasi mencoba <em>hot restart</em> tanpa memastikan <em>slow roll</em> dan kesimetrian suhu atas–bawah <em>casing</em> ($\Delta T = 38\text{ °C}$); saat melintasi $N_{cr1}$, rotor menyentuh gigi labirin bawah → panas <em>Newkirk effect</em> melengkungkan poros makin kuat → <em>trip</em> getaran tinggi dengan sisa lengkungan permanen $0,12\text{ mm}$. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter gagal: selisih suhu $\Delta T_{top\text{-}bot} \gt$ batas OEM dan <em>slow-roll runout</em> tak diverifikasi. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan interlock/prosedur operasi ketat: larang akselerasi melewati kecepatan kritis bila <em>slow-roll runout</em> atau $\Delta T_{top\text{-}bot}$ melewati batas izin. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kewajiban <em>slow roll</em> terkendali selama 1 jam untuk meratakan suhu <em>casing</em> memulihkan <em>runout</em> dari $60\ \mu\text{m}$ kembali ke $8\ \mu\text{m}$ sebelum akselerasi. Latihan: jelaskan mengapa <em>rub</em> di satu sisi poros segera memicu pertumbuhan getaran 1X spiral. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik perbaikan pelurusan poros bengkok di bengkel.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 10A, 10D, dan 10E.</p>
  <h4>Kesalahan umum</h4><p>Melewati pemeriksaan <em>slow roll</em> karena tekanan manajemen untuk segera menyalakan kembali pembangkit.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 2C: Morton effect pada rotor overhung berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Misteri getaran 1X yang selalu naik sendiri setelah 40 menit operasi tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala spiral termal <em>Morton effect</em> dari ketidakseimbangan massa biasa pada turboexpander/kompresor <em>overhung</em>.</p>
  <h4>Poin bahasan</h4><p>Rotor 22.000 rpm stabil saat awal <em>start</em>, tetapi setelah 30–45 menit amplitudo 1X merangkak naik sambil sudut fasa berputar perlahan $150^\circ$; berulang setiap hari meskipun telah diseimbangkan berkali-kali; perbaikan: ganti selubung jurnal dengan desain pereduksi gradien termal dan modifikasi celah/suplai oli bantalan <em>tilting-pad</em>. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri khas: <em>thermal spiral</em> berulang di Plot Polar pada kecepatan &amp; beban konstan. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat vektor 1X tiap 5 menit selama 2 jam pertama pasca-<em>startup</em> pada plot Polar untuk mengenali pola lingkaran/spiral termal. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua kali percobaan <em>field balancing</em> hanya menggeser posisi awal vektor tetapi tidak menghentikan lintasan spiralnya—bukti kuat bahwa masalahnya adalah <em>Morton effect</em>. Latihan: jelaskan mengapa rotor <em>overhung</em> sangat rentan terhadap <em>Morton effect</em>. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan simulasi termohidrodinamika (THD) 3D bantalan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Terus memutar sudut beban koreksi setiap minggu untuk mengejar fasa yang terus berputar.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 2D: Resonansi BPF akibat salah pilih jumlah sudu retrofit</h3></summary>
  <p><strong>Catatan:</strong> Ketika perbaikan efisiensi aerodinamika tanpa memeriksa diagram Campbell justru memecahkan sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi risiko eksitasi harmonik BPF setelah proyek penggantian sudu stator/<em>inlet vane</em>.</p>
  <h4>Poin bahasan</h4><p>Proyek <em>upgrade</em> menaikkan jumlah sudu pemandu masuk dari 20 menjadi 24 buah untuk memperhalus aliran; namun harmonik $24\text{X}$ pada kecepatan operasi utama tepat melintasi frekuensi alami tekuk kedua sudu rotor tingkat 1; lonjakan getaran frekuensi tinggi dan retak akar sudu muncul dalam 2 bulan; solusi: kembali ke jumlah sudu tak resonan atau <em>detuning</em> geometri akar sudu. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman resonansi pada diagram Campbell umumnya $\ge \pm 10\%$ dari rentang kecepatan kerja kontinu. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan peninjauan ulang diagram Campbell sudu setiap kali jumlah sudu rotor/stator diubah dalam proyek <em>retrofit</em> atau <em>re-rate</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan sederhana jumlah sudu stator dari bilangan genap berfaktor sama ke bilangan ganjil/prima relatif terhadap sudu rotor kerap menurunkan amplitudo resonansi BPF secara drastis. Latihan: hitung frekuensi eksitasi baru jika jumlah sudu stator diubah dari 20 ke 24 pada 3.000 rpm. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian <em>strain gauge</em> telemetri pada sudu berputar.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6C–6D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penggantian jumlah sudu hanya berdasarkan optimasi CFD tunak tanpa memeriksa eksitasi dinamis Campbell.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 2E: Kegagalan pelonggaran kopling &amp; thermal misalignment</h3></summary>
  <p><strong>Catatan:</strong> Kenaikan getaran 2X dan gaya dorong aksial berlebih setelah <em>overhaul</em> terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kesalahan klasik penyelarasan dingin dan kopling gigi yang macet pasca-<em>turnaround</em>.</p>
  <h4>Poin bahasan</h4><p>Pascaperbaikan, mesin berjalan halus 1 jam lalu getaran 2X aksial melonjak ke Zona D ISO 20816-3 dan suhu bantalan tekan naik $+15\text{ °C}$; pemeriksaan membuktikan target <em>cold alignment</em> keliru (tanda ekspansi termal terbalik) sehingga turbin dan generator menjadi tidak sejajar $+1,8\text{ mm}$ saat panas ditambah kopling gigi mengunci. Koreksi: perbaiki tanda target <em>thermal growth</em> dan bersihkan/ganti kopling menjadi <em>dry disc</em>. [S-1], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri khas: 2X aksial dominan + beda fasa $180^\circ$ melintasi kopling + kenaikan seiring suhu. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kembali tanda (+/−) tabel <em>thermal growth</em> dengan pengukuran <em>hot alignment</em> tepat setelah <em>trip</em> atau <em>laser online</em>. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membalik tanda offset vertikal $0,9\text{ mm}$ saat penyelarasan dingin menggandakan galat ketidaksejajaran saat panas menjadi $1,8\text{ mm}$! Latihan: sebutkan mengapa kopling <em>dry disc</em> menghilangkan risiko <em>lock-up</em> aksial dibanding kopling gigi. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi permesinan flensa poros.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 11A, 11B, dan 11E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyelarasan ulang dalam kondisi dingin tanpa memeriksa tanda arah kenaikan termal penggerak dan kompresor.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis kesalahan berulang dalam investigasi kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola jebakan mental (<em>cognitive bias</em>) yang sering membuat tim salah mendiagnosis rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi 4 bias diagnostik paling mahal agar tim rekayasa selalu bertindak berbasis bukti terukur.</p>
  <h4>Poin bahasan</h4><p>Empat jebakan klasik: (1) menganggap semua getaran = <em>unbalance</em>; (2) menganggap perubahan terbaru di pabrik selalu penyebabnya (<em>recency bias</em>) tanpa memeriksa data proses; (3) mengabaikan efek termal &amp; kecepatan; (4) langsung membongkar mesin sebelum merekam data <em>buffered</em> saat kejadian. [S-3], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin berbasis bukti: hipotesis wajib diuji terhadap minimal 2–3 sinyal independen. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan tinjauan sejawat (<em>peer review</em>) singkat atas bukti tren dan spektrum sebelum menyetujui perbaikan besar berbiaya tinggi. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah tim hampir mengganti seluruh rotor turbin gas baru akibat salah tafsir tanda <em>electrical runout</em> sebagai <em>shaft bow</em>; satu tinjauan silang <em>Gauss meter</em> menyelamatkan biaya jutaan dolar. Latihan: sebutkan satu cara sederhana mencegah <em>anchoring bias</em> saat menangani alarm getaran tinggi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikologi faktor manusia secara mendalam (milik Bidang 12 Psikologi).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan strategi manajemen keandalan di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan akar masalah tunggal dalam rapat pertama tanpa membiarkan data menguji kemungkinan lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Strategi Keandalan, Perbaikan Permanen, dan Modernisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengarahkan hasil diagnosis teknis ke dalam keputusan peningkatan jangka panjang yang terukur dan berkelanjutan.</p>
  <details>
  <summary><h3>A. Upgrade dari bantalan plain ke tilting-pad</h3></summary>
  <p><strong>Catatan:</strong> Kapan biaya modifikasi rumah bantalan terbayar cepat melalui hilangnya getaran subsinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kelayakan teknis dan ekonomi penggantian bantalan <em>fixed-geometry</em> menjadi <em>tilting-pad journal bearing</em>.</p>
  <h4>Poin bahasan</h4><p>Verifikasi ruang aksial/radial rumah bantalan, kebutuhan debit oli tambahan (umumnya lebih besar), orientasi LOP/LBP, serta pergeseran kecepatan kritis lateral baru akibat perubahan kekakuan/redaman bantalan. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>ROI (<em>Return on Investment</em>): biaya modifikasi vs penghematan <em>downtime</em> tahunan. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kajian ulang rotordinamik singkat untuk memastikan pergeseran $N_{cr}$ tetap memiliki margin pemisahan aman dari rentang operasi. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian ke TPJB pada kompresor kilang lama menghapus total gangguan <em>oil whip</em> yang sebelumnya memaksa 3 kali <em>downtime</em> per tahun. Latihan: sebutkan 3 data fisik yang harus diukur dari rumah bantalan lama sebelum memesan TPJB retrofit. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permesinan CNC rumah bantalan baru.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memasang bantalan <em>tilting-pad</em> baru tanpa memeriksa apakah pompa oli pelumas lama cukup memasok tambahan debit pendinginannya.</p>
  </details>
  <details>
  <summary><h3>B. Retrofit perapat labirin ke damper seal dan swirl brakes</h3></summary>
  <p><strong>Catatan:</strong> Mengubah titik kelemahan terbesar kompresor tekanan tinggi menjadi penstabil aktif rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai pilihan peningkatan stabilitas gas perapat (<em>swirl brakes</em>, <em>shunt injection</em>, <em>hole-pattern/honeycomb</em>) pada <em>turnaround</em>.</p>
  <h4>Poin bahasan</h4><p>Solusi bertingkat dari biaya terendah ke tertinggi: penambahan <em>swirl brakes</em> di pintu masuk → pemasangan <em>shunt injection</em> → penggantian kartrid ke <em>hole-pattern/honeycomb damper seal</em>; cocokkan dengan seberapa parah defisit stabilitas subsinkron mesin. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan <em>log-dec</em> efektif rotor akibat pengurangan <em>cross-coupled stiffness</em>. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih opsi retrofit terkecil yang secara teoretis dan empiris masih memberikan margin stabilitas aman pada tekanan desain maksimum. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kompresor gas alam yang hanya mengalami <em>gas whirl</em> ringan di puncak beban, penambahan <em>swirl brakes</em> saja cukup mengembalikan kestabilan penuh tanpa merombak sistem pipa injeksi. Latihan: sebutkan risiko jika perapat <em>honeycomb</em> dipasang pada gas yang membawa partikel debu padat kasar. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian laboratorium kebocoran gas antar-gigi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13 dengan kasus Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti hanya bantalan jurnal padahal akar ketidakstabilan berada pada <em>balance piston seal</em>.</p>
  </details>
  <details>
  <summary><h3>C. Pemutakhiran sistem proteksi getaran ke standar API 670 terbaru</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan mata dan telinga baru bagi mesin tua dengan sistem monitor analog usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan prioritas pembaruan sensor, monitor rak digital, dan tautan pemantauan kondisi kontinu sesuai API 670 edisi ke-6.</p>
  <h4>Poin bahasan</h4><p>Ganti monitor analog renta dengan rak modular digital berfitur <em>2oo2 voting</em>, perekaman <em>transient capture</em> otomatis, dan <em>buffered output</em> terhubung ke perangkat lunak diagnostik spektrum/orbit; integrasikan deteksi <em>surge</em> terpisah dari kontrol anti-<em>surge</em>. [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Predictive diagnostics</em> + <em>SIL-ready trip protection</em> dalam satu arsitektur terpisah. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun peta migrasi bertahap saat <em>turnaround</em> agar pembaruan perangkat keras API 670 tidak memperpanjang jadwal henti pabrik. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti rak analog lama ke API 670 digital memungkinkan tim mendeteksi awal pergeseran posisi aksial dan <em>rotating stall</em> beberapa bulan lebih cepat sebelum kerusakan besar terjadi. Latihan: sebutkan dua keuntungan teknis dari pemisahan jaringan proteksi dan pemantauan kondisi. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol keamanan siber OT/SCADA IEC 62443.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 14E dan 15E.</p>
  <h4>Kesalahan umum</h4><p>Memasang monitor digital modern tetapi tetap mempertahankan kabel ekstensi probe tua yang telah retak isolasi dan berbeda panjang.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi hasil pemantauan ke jadwal pemeliharaan (CBM)</h3></summary>
  <p><strong>Catatan:</strong> Menutup jurang antara laporan insinyur getaran dan perencanaan suku cadang di gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun mekanisme tindak lanjut berbasis kondisi dari klasifikasi ISO 20816-3 langsung ke perintah kerja (<em>work order</em>) CMMS.</p>
  <h4>Poin bahasan</h4><p>Zona A/B stabil: lanjutkan pemantauan rutin. Zona C atau lonjakan tren cepat: terbitkan <em>work order</em> investigasi, amankan suku cadang kritis (bantalan, kopling, kartrid DGS), dan jadwalkan tindakan di jendela henti terdekat. Zona D: protokol pembatasan beban atau penghentian terkendali segera. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keberhasilan CBM: temuan terdeteksi → suku cadang siap → perbaikan selesai sebelum kegagalan fungsional. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Laksanakan rapat tinjauan aset kritis bulanan antara tim operasi, reliabilitas, dan pemeliharaan untuk menyepakati prioritas mitigasi risiko. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tren naiknya 2X dan posisi aksial selama 4 bulan memberi waktu cukup bagi tim pengadaan mendatangkan kopling diafragma baru sehingga penggantian selesai dalam 12 jam jendela berhenti terencana. Latihan: buat matriks respons waktu kerja (SLA) untuk Zona A, B, C, dan D ISO 20816-3. [S-1]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya inventori gudang penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan evaluasi ISO 20816-3 Bab 15A ke dalam tata kelola pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk laporan PDF vibrasi Zona C di surel tanpa pernah diubah menjadi <em>work order</em> resmi di CMMS.</p>
  </details>
  <details>
  <summary><h3>E. Budaya operasi aman dan pencatatan riwayat kesehatan rotor</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dokumentasi rapi sejak komisioning menjadi aset termahal ketika masalah muncul sepuluh tahun kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar arsip riwayat kesehatan rotor (<em>rotor dossier</em>) untuk mendukung diagnostik cepat lintas generasi insinyur.</p>
  <h4>Poin bahasan</h4><p>Isi wajib <em>rotor dossier</em>: data <em>baseline</em> FAT/SAT (Bode, Polar, <em>slow-roll runout</em>), peta toleransi ISO 21940-11 dan log <em>balancing</em>, riwayat kejadian <em>surge/trip</em>, hasil boroskop dan <em>as-found/as-left</em> overhaul, serta daftar perubahan modifikasi bantalan/perapat. [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p><em>Asset health dossier</em>: rekam medis lengkap sepanjang umur pakai mesin. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap akhir proyek <em>turnaround</em> dan <em>field balancing</em> menutup pekerjaan hanya setelah dokumen pembaruan <em>dossier</em> diunggah. [S-2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika rotor tiba-tiba mengalami lonjakan 1X seusai 7 tahun beroperasi, perbandingan terhadap plot Bode <em>baseline</em> langsung membuktikan bahwa frekuensi kritis turun 300 rpm—petunjuk kunci kelonggaran tumpuan atau keretakan. Latihan: sebutkan 5 dokumen paling krusial yang wajib masuk ke <em>rotor dossier</em>. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem perangkat lunak pengelolaan dokumen perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan daftar periksa penutup komprehensif di Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan catatan sudut beban <em>balancing</em> hanya di buku catatan pribadi teknisi yang sudah pensiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Panduan Referensi Cepat dan Audit Kesehatan Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan rangkuman kerja operasional siap pakai: daftar periksa audit, tabel pemisahan gejala, dan panduan penentuan keputusan darurat.</p>
  <details>
  <summary><h3>A. Tabel komprehensif ciri frekuensi dan arah getaran</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar rujukan cepat untuk membedakan 10 sumber getaran turbomachinery utama di ruang kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ringkasan perbandingan frekuensi, arah dominan, bentuk orbit, dan uji konfirmasi untuk mempercepat penapisan awal.</p>
  <h4>Poin bahasan</h4><p>Mencakup: <em>surge</em> ($0,5\text{--}10\text{ Hz}$), <em>diffuser stall</em> ($0,05\text{--}0,35\text{X}$), <em>impeller/axial stall</em> ($0,4\text{--}0,8\text{X}$), <em>oil whirl</em> ($0,42\text{--}0,48\text{X}$ melacak rpm), <em>oil whip</em> (terkunci $f_{cr1}$), <em>gas/steam whirl</em> (terkunci $f_{cr1}$, sensitif beban), <em>unbalance</em> (1X radial), <em>shaft bow</em> (1X sejak <em>slow roll</em>), <em>misalignment</em> (2X/1X aksial-radial), <em>rub/looseness</em> (harmonik + pecahan eksak), dan BPF ($Z_R\text{X}$). [S-3], [S-4], [S-5]</p>
  <h4>Definisi &amp; notasi</h4><p>Empat kolom wajib: Rasio frekuensi | Dominasi arah/orbit | Sensitivitas utama | Tindakan awal. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan gejala nyata dengan tabel ini sambil memastikan tidak ada kesimpulan tunggal tanpa bukti uji sensitivitas proses. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika muncul getaran $0,45\text{X}$ pada mesin bantalan <em>plain sleeve</em>, tabel mengarahkan cek apakah frekuensi mengikuti rpm (<em>oil whirl</em>) atau hilang saat <em>recycle</em> dibuka (<em>rotating stall</em>). Latihan: uji pemahaman Anda dengan mengklasifikasikan 5 skenario gejala tanpa membuka bab sebelumnya. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup frekuensi cacat bantalan gelinding (BPFO/BPFI/BSF/FTF) atau frekuensi listrik motor 2×LF.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 2, 4, 5, 6, 8, 9, 10, dan 11 dalam satu panduan saku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel referensi cepat sebagai satu-satunya dasar diagnosis tanpa memeriksa sinyal <em>time waveform</em> dan konteks proses.</p>
  </details>
  <details>
  <summary><h3>B. Protokol respons cepat ruang kontrol saat getaran melonjak</h3></summary>
  <p><strong>Catatan:</strong> Tindakan berurutan menit-ke-menit ketika indikator getaran melewati batas <em>Alert</em> menuju <em>Danger</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan stabilisasi aman tanpa membahayakan operator maupun menghancurkan rotor.</p>
  <h4>Poin bahasan</h4><p>Menit 0–1: periksa tanda <em>surge/chugging</em> dan posisi katup anti-<em>surge</em>; jika curiga aerodinamis, buka segera <em>recycle/blow-off</em>. Menit 1–5: periksa suhu pad bantalan, posisi aksial, dan aliran <em>primary vent</em> DGS; pastikan alarm bukan akibat kerusakan sensor tunggal (<em>bad quality</em>). Keputusan: stabilkan di beban aman atau lakukan <em>controlled shutdown</em> bila menyentuh Zona D atau terus menanjak cepat. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas tertinggi: Keselamatan jiwa → Integritas gas/api → Keamanan rotor → Kontinuitas produksi. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Latih simulasi skenario <em>tabletop drill</em> minimal setahun sekali agar operator refleks membedakan kenaikan getaran akibat proses vs mekanis. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat getaran melompat dari 2,5 ke 6,8 mm/s disertai suara <em>chugging</em>, membuka <em>recycle</em> 100% langsung menyelamatkan bantalan dalam hitungan detik sebelum mencapai batas trip <em>Danger</em>. Latihan: susun kartu panduan tindakan cepat (1 halaman laminasi) untuk meja operator DCS. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur darurat kebakaran atau evakuasi stasiun.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur ESD pada Buku 80 Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menunda keputusan penurunan beban saat getaran sudah menembus Zona D ISO 20816-3 hanya karena menunggu konfirmasi telepon manajer.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa kesiapan sebelum startup pasca-overhaul</h3></summary>
  <p><strong>Catatan:</strong> Gerbang kualitas terakhir sebelum rotor yang baru diperbaiki diputar kembali ke kecepatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi 6 aspek krusial mekanis dan instrumentasi agar <em>startup</em> perdana berjalan tenang tanpa <em>bow</em> atau <em>rub</em>.</p>
  <h4>Poin bahasan</h4><p>Enam gerbang periksa: (1) catatan <em>alignment</em> dingin telah memuat koreksi <em>thermal growth</em> &amp; <em>soft foot</em> $<0,05\text{ mm}$; (2) bebas <em>pipe strain</em> saat flensa dikencangkan; (3) probe API 670 terkalibrasi (<em>gap</em> $-10\text{ V DC}$, kabel cocok, <em>keyphasor</em> aktif); (4) <em>slow-roll runout</em> tercatat &amp; dalam batas; (5) oli pelumas bersih &amp; suhu memadai, perapat DGS kering &amp; bertekanan; (6) seluruh katup <em>recycle/bleed</em> siap buka penuh. [S-2], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip <em>Go/No-Go</em>: tidak ada jalan pintas bila satu gerbang keselamatan gagal. [S-3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandatangani berita acara verifikasi bersama tim mekanis, instrumen, dan operasi sebelum izin <em>startup</em> dikeluarkan. [S-3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan <em>gap voltage</em> probe pra-<em>start</em> menemukan satu kabel probe X tertukar dengan probe Y; perbaikan 15 menit menyelamatkan seluruh analisis orbit dan <em>balancing</em> selama komisioning. Latihan: tambahkan 2 poin khusus yang relevan bagi kompresor atau turbin di fasilitas Anda. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian elektrik isolasi motor (<em>megger test</em>).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 10E, 11B–C, 14A–E, dan 17A.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan satu sensor getaran nonaktif karena kabel belum sempat dirapikan sebelum penutupan rumah mesin.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa audit kesehatan rotor tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara menyeluruh apakah armada turbomachinery semakin sehat atau diam-diam mendekati kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan instrumen audit tahunan 5 pilar untuk memantau kesehatan dinamis rotor di seluruh pabrik.</p>
  <h4>Poin bahasan</h4><p>Pilar audit: (1) kepatuhan zona ISO 20816-3 dan kelengkapan data tren; (2) tren kesehatan aerodinamis (margin <em>surge</em>, catatan <em>stall</em>, kejadian <em>recycle</em>); (3) stabilitas bantalan/perapat (suhu pad, posisi aksial, kebocoran <em>primary vent</em> DGS); (4) kesiapan &amp; kalibrasi proteksi API 670 (termasuk audit <em>bypass</em>); (5) kelengkapan <em>rotor dossier</em> dan daftar suku cadang kritis. [S-1], [S-3]</p>
  <h4>Definisi &amp; notasi</h4><p>Skor audit per pilar: Optimal / Perlu Perhatian / Kritis. [S-1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan skor audit tahun ini terhadap tahun lalu untuk mengarahkan alokasi anggaran <em>turnaround</em> dan <em>retrofit</em> ke aset paling berisiko. [S-1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit tahunan mengungkap 3 kompresor memiliki <em>bypass</em> sensor aksial lama dan catatan <em>baseline</em> hilang—langsung dijadikan prioritas utama perbaikan sebelum musim puncak produksi. Latihan: jalankan penilaian awal mandiri pada satu unit kompresor atau turbin di tempat kerja Anda. [S-3]</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi hukum bejana tekan atau audit asuransi pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tata kelola CBM pada Bab 21D.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan departemen reliabilitas hanya dari rendahnya biaya perawatan tahunan tanpa melacak tren kesehatan teknis aset.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan belajar lanjut menuju spesialis rotordinamik</h3></summary>
  <p><strong>Catatan:</strong> Langkah terstruktur bagi pembaca yang ingin mendalami pemodelan elemen hingga, stabilitas kompleks, dan perancangan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan peta jalan transisi dari insinyur operasi/reliabilitas praktis (Buku 81) menuju analisis rotordinamik tingkat lanjut.</p>
  <h4>Poin bahasan</h4><p>Tahap lanjutan: (1) pemodelan FEA rotor-bantalan multi-simpul dan perhitungan <em>logarithmic decrement</em>; (2) analisis getaran torsional penuh pada <em>drivetrain</em> multi-mesin; (3) perancangan dan evaluasi <em>bulk-flow</em> koefisien perapat; (4) sertifikasi analisis getaran industri (ISO 18436-2 Kategori III–IV) dan penyeimbangan rotor fleksibel ISO 21940-12. [S-2], [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jenjang kompetensi: Praktisi Diagnostik (Buku 81) → Analis Lanjut (ISO 18436-2 Cat III–IV) → Spesialis Desain Rotordinamik. [S-4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jalur pendalaman sesuai peran harian: operasi/perawatan fokus pada ISO 18436-2 dan <em>field balancing</em>; tim desain/EPC fokus pada FEA lateral/torsional dan standar API 617 terkini. [S-4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang telah menguasai pembacaan plot Bode/Polar, pemisahan <em>stall</em> vs <em>oil whip</em>, dan matriks 2×2 siap mengikuti sertifikasi getaran kategori tinggi atau studi pascasarjana turbomachinery. Latihan: tentukan satu keterampilan praktis dari Buku 81 yang akan Anda terapkan pada proyek minggu depan. [S-4]</p>
  <h4>Batas Cakupan</h4><p>Tidak mempromosikan lembaga pelatihan komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 81 dan mengarahkan pembaca ke Buku 80 (<em>Kompresor Aksial &amp; Anti-Surge</em>) serta Buku 82 (<em>Seleksi dan Retrofit</em>).</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung mengoperasikan perangkat lunak FEA kompleks tanpa memahami fisika dasar rotor Jeffcott dan uji sensitivitas lapangan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li><strong>[S-1]</strong> ISO. (2022). <em>ISO 20816-3:2022 — Mechanical vibration — Measurement and evaluation of machine vibration — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min</em> (menggantikan ISO 10816-3). <a href="https://cdn.standards.iteh.ai/samples/78311/30f79c7c3eca41c1ad7b4321a447bd39/ISO-20816-3-2022.pdf">https://cdn.standards.iteh.ai/samples/78311/30f79c7c3eca41c1ad7b4321a447bd39/ISO-20816-3-2022.pdf</a></li>
<li><strong>[S-2]</strong> ISO. (2016). <em>ISO 21940-11:2016 — Mechanical vibration — Rotor balancing — Part 11: Procedures and tolerances for rotors with rigid behaviour</em> (dengan Amd 1:2022; menggantikan ISO 1940-1:2003). <a href="https://cdn.standards.iteh.ai/samples/54074/7b5d6915d7e74d65818f33e1aadf70cb/ISO-21940-11-2016.pdf">https://cdn.standards.iteh.ai/samples/54074/7b5d6915d7e74d65818f33e1aadf70cb/ISO-21940-11-2016.pdf</a></li>
<li><strong>[S-3]</strong> American Petroleum Institute. (2020/2021). <em>API Standard 670: Machinery Protection Systems</em> (edisi ke-6; ringkasan teknis Emerson). <a href="https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf">https://www.emerson.com/documents/automation/white-paper-api-standard-670-6th-edition-products-en-11951302.pdf</a></li>
<li><strong>[S-4]</strong> American Petroleum Institute. (2005, R2010; ditarik 20 Mei 2025 — rujukan tutorial historis). <em>API Publication 684: API Standard Paragraphs Rotordynamic Tutorial</em>. <a href="https://www.intertekinform.com/en-au/standards/api-684-2005-r2010-97107_saig_api_api_2630340/">https://www.intertekinform.com/en-au/standards/api-684-2005-r2010-97107_saig_api_api_2630340/</a></li>
<li><strong>[S-5]</strong> Dixon, S. L., &amp; Hall, C. A. (2013/2014). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (edisi ke-7). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-415954-9. <a href="https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9">https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9</a></li>
</ol>
