<h1>Memilih Penggerak: Motor Listrik versus Pneumatik versus Hidrolik</h1>

<h2>Daftar Bab Buku 47</h2>

<p><strong>Posisi dalam seri:</strong> Bidang 02 (Teknik Mesin) &rsaquo; Cabang 02 (Kontrol Mekatronika dan Robotika) &rsaquo; Rumpun Sensor dan Aktuator &rsaquo; Buku 47.</p>
<p><strong>Batas Cakupan:</strong> Matriks pemilihan aktuator lintas teknologi: kriteria gaya/torsi, kecepatan, <em>stroke</em>, akurasi posisi, <em>duty cycle</em>, efisiensi, keamanan, lingkungan (ledakan/basah/panas/korosif/getaran), utilitas yang tersedia (listrik/udara/oli), biaya investasi dan operasi; kapan motor listrik, kapan pneumatik, kapan hidrolik; penggerak hibrida (elektro-hidrolik EHA, pompa inverter, elektro-pneumatik proporsional, hidropneumatik); studi kasus keputusan pada mesin penekan (<em>press</em>), <em>clamp</em>, <em>conveyor</em>, dan <em>gripper</em>; pertimbangan energi dan keborosan pneumatik tingkat mesin; serta <em>Total Cost of Ownership</em> (TCO) tingkat pengantar dan analisis sensitivitasnya. Pemilihan di dalam satu keluarga komponen tetap berada di Buku 03, 06, 45, dan 46. Tidak membahas audit utilitas energi pabrik penuh, K3 industri detail, maupun perhitungan efisiensi motor listrik penuh (Bidang 04 Kelistrikan).</p>
<p><strong>Struktur Blueprint:</strong> 18 bab, 93 subbab (5–6 subbab/bab). Seluruh perhitungan contoh telah diverifikasi secara numerik dengan skrip Python. Seluruh judul dan Brief disusun dalam struktur HTML berjenjang dengan toggle lipat yang konsisten.</p>

<h2>Daftar Pustaka dan Standar Rujukan</h2>
<ul>
<li><strong>[S1]</strong> Esposito, A. (2009). <em>Fluid Power with Applications</em> (ed. ke-7). Pearson Prentice Hall. ISBN 978-0-13-513690-4.</li>
<li><strong>[S2]</strong> Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (ed. ke-3). Butterworth-Heinemann. ISBN 978-0-08-096674-8.</li>
<li><strong>[S3]</strong> Bolton, W. (2015). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (ed. ke-6). Pearson. ISBN 978-1-292-07668-3.</li>
<li><strong>[S4]</strong> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives: Fundamentals, Types and Applications</em> (ed. ke-5). Newnes. ISBN 978-0-08-102615-1.</li>
<li><strong>[S5]</strong> U.S. Department of Energy (2016). <em>Improving Compressed Air System Performance: A Sourcebook for Industry</em> (ed. ke-3). DOE/GO-102016-4813.</li>
<li><strong>[S6]</strong> ISO 4413:2010. <em>Hydraulic fluid power — General rules and safety requirements for systems and their components</em>. International Organization for Standardization.</li>
<li><strong>[S7]</strong> ISO 4414:2010. <em>Pneumatic fluid power — General rules and safety requirements for systems and their components</em>. International Organization for Standardization.</li>
<li><strong>[S8]</strong> Beater, P. (2007). <em>Pneumatic Drives: System Design, Modelling and Control</em>. Springer. ISBN 978-3-540-69470-0.</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Peta Pemilihan Penggerak Industri</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan tiga keluarga penggerak utama—motor listrik, pneumatik, dan hidrolik—serta alur eliminasi awal sebelum masuk ke analisis angka.</p>
  <details>
  <summary><h3>A. Tiga keluarga penggerak utama: elektrik, pneumatik, dan hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan media transmisi daya, sumber energi, dan bentuk keluaran gerak pada ketiga teknologi penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan rantai konversi energi dari sumber daya pabrik hingga gerakan mekanis ujung efektor pada tiap teknologi.</p>
  <h4>Poin bahasan</h4><p>Rantai konversi motor listrik–driver–transmisi mekanis; kompresor–FRL–katup–silinder pneumatik; dan motor–pompa–katup–silinder hidrolik [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Media kerja: arus listrik ($V, I$), udara bertekanan ($p_{\text{abs}}, Q_v$), dan oli mineral/sintetis ($p, Q$); keluaran berupa gaya $F$ (N) atau torsi $T$ (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan awal: (1) identifikasi gerak (linear vs rotasi); (2) catat media daya yang sudah tersedia di lini produksi; (3) periksa batas kebocoran dan kebersihan ruang kerja [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengemasan pangan bersih meminimalkan risiko kontaminasi oli sehingga memprioritaskan penggerak elektrik atau pneumatik bebas pelumas dibanding hidrolik. Latihan: sebutkan dua komponen wajib rantai energi hidrolik yang tidak diperlukan pada aktuator motor servo.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas detail perancangan internal komponen tiap keluarga (tetap di Buku 03, 06, 45, dan 46).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi seluruh perbandingan parameter kuantitatif pada Bab 2–7.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih teknologi penggerak karena kebiasaan pabrik lama tanpa memetakan kendala proses baru.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria inti matriks pemilihan lintas teknologi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan daftar parameter wajib yang harus ditetapkan di awal proyek agar perbandingan ketiga teknologi bersifat setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan lembar spesifikasi kebutuhan penggerak yang lengkap dan terukur sebelum menghubungi pemasok.</p>
  <h4>Poin bahasan</h4><p>Sepuluh kriteria inti: gaya/torsi, kecepatan, <em>stroke</em>, akurasi posisi, <em>duty cycle</em>, efisiensi, keamanan, lingkungan, utilitas tersedia, dan biaya investasi/operasi [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kebutuhan beban: $(F_{\max}, v_{\max}, s, \delta_x, DC, T_{\text{amb}}, \text{IP})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan bobot: pisahkan syarat mutlak (<em>pass/fail</em>, misalnya area ledakan atau bebas oli) dari kriteria optimasi berbobot (efisiensi, TCO, akurasi) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika proses perakitan menuntut akurasi posisi antara $\pm 0{,}05$ mm di tiga titik berhenti berbeda, pneumatik standar langsung gugur pada tahap <em>pass/fail</em>. Latihan: susun tiga syarat mutlak dan tiga kriteria berbobot untuk pintu penutup tungku bersuhu $120^\circ$C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengadaan kontrak tender vendor mesin industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh Bab 2–15 ke dalam matriks keputusan akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi kabur seperti gerak cepat dan tenaga besar tanpa angka gaya, kecepatan, atau toleransi posisi.</p>
  </details>
  <details>
  <summary><h3>C. Alur eliminasi cepat sebelum perhitungan terperinci</h3></summary>
  <p><strong>Catatan:</strong> Memberikan penyaring praktis 4-langkah agar insinyur tidak membuang waktu menghitung opsi yang jelas tidak layak secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring tiga kandidat teknologi menjadi 1–2 opsi unggulan dalam waktu singkat berdasarkan batas fisik dasar.</p>
  <h4>Poin bahasan</h4><p>Ambang praktis kasar untuk gaya besar (&gt; 50 kN), kecepatan sangat tinggi siklus pendek, presisi multi-titik, dan ketersediaan ruang pasang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penyaringan cepat: pneumatik umumnya $p \le 10$ bar ($F$ rendah–menengah); hidrolik $p = 70\text{–}350$ bar ($F$ sangat besar); elektrik unggul pada presisi terprogram dan efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan saring: (1) cek kebutuhan gaya puncak vs ruang fisik; (2) cek tuntutan posisi multi-titik/interpolasi; (3) cek risiko lingkungan/kebocoran; (4) bawa kandidat tersisa ke uji TCO Bab 15 [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres pelat 150 kN dengan langkah 200 mm dalam ruang kepala sempit langsung memprioritaskan hidrolik atau elektro-hidrolik dibanding aktuator elektrik ber-<em>ball screw</em> besar. Latihan: teknologi mana yang tersaring keluar paling awal untuk tugas <em>pick-and-place</em> beban 0,5 kg dengan laju 90 siklus/menit di ruangan bersih?</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis ini hanya penyaring awal dan tidak menggantikan verifikasi beban dinamis penuh.</p>
  <h4>Keterkaitan</h4><p>Diperjelas secara kuantitatif pada Bab 2 (gaya/densitas energi) dan Bab 4 (akurasi).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan perbandingan TCO panjang pada teknologi yang sejak awal gagal memenuhi akurasi atau ruang pasang.</p>
  </details>
  <details>
  <summary><h3>D. Kapan motor listrik, pneumatik, dan hidrolik masing-masing tak tergantikan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum wilayah keunggulan mutlak setiap penggerak sehingga pembaca mengenali batas substitusi yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal dua aplikasi khas tempat masing-masing teknologi menjadi pilihan teknis paling rasional.</p>
  <h4>Poin bahasan</h4><p>Keunggulan khas elektrik (profil gerak terprogram &amp; regenerasi), pneumatik (murah, ringan, tahan hentakan mekanis, aman area ledakan), dan hidrolik (densitas gaya tertinggi) [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembeda kualitatif–kuantitatif: densitas gaya (kN/kg), jumlah titik berhenti ($n \ge 3$), dan ketahanan <em>stall</em> tanpa panas berlebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan tugas terhadap keunggulan inti: pilih pneumatik untuk aksi 2-posisi sederhana murah; elektrik untuk gerak terkoordinasi dan efisiensi tinggi; hidrolik untuk gaya raksasa kompak [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penjepit sederhana 2-posisi pada lini kayu memakai pneumatik; sumbu pemotong CNC memakai servo elektrik; lengan ekskavator 20 ton memakai hidrolik. Latihan: jelaskan mengapa aktuator elektrik belum sepenuhnya menggantikan hidrolik pada alat berat konstruksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aktuator mikro khusus seperti piezoelektrik, SMA, atau suara (<em>voice coil</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan lintas bab pada studi kasus Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggantian seluruh silinder pneumatik pabrik menjadi elektrik tanpa menghitung nilai tambah efisiensi atau kontrolnya.</p>
  </details>
  <details>
  <summary><h3>E. Posisi buku ini terhadap Buku 03, 06, 45, dan 46 serta disiplin tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan seri agar tidak mengulang teori desain detail pompa, katup, silinder, atau perhitungan efisiensi motor listrik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan buku rujukan lanjutan yang tepat apabila telah memutuskan satu keluarga penggerak.</p>
  <h4>Poin bahasan</h4><p>Peran Buku 47 sebagai pembanding lintas teknologi dibanding pendalaman internal komponen pada Buku 03, 06, 45, dan 46, serta pemisahan dari Bidang 04 Kelistrikan dan K3 industri [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta rujukan: perbandingan lintas teknologi (Buku 47) → desain internal keluarga terpilih (Buku 03/06/45/46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alur dua tahap: tetapkan keluarga penggerak dengan Buku 47 terlebih dahulu, baru buka buku detail komponen untuk menghitung ukuran <em>manifold</em>, <em>seal</em>, atau kurva torsi–RPM motor [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan antara press hidrolik 20 ton dan servo-press elektrik dibahas di buku ini, sedangkan ukuran katup pengarah NG10 dan akumulasi panas tangki oli diperdalam pada buku hidrolik terkait. Latihan: klasifikasikan topik perancangan belitan stator motor BLDC ke cabang yang tepat (kunci: Bidang 04 Kelistrikan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang audit utilitas pabrik penuh maupun regulasi K3 rinci di luar pengaruh pemilihan penggerak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke perbandingan gaya serta densitas energi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan analisis pemilihan sistem dengan perhitungan manufaktur internal komponen sejak awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Profil Gaya, Torsi, Daya, dan Densitas Energi</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kapasitas gaya linier dan kebutuhan ukuran fisik ketiga penggerak pada tekanan serta tegangan kerja standar industri.</p>
  <details>
  <summary><h3>A. Gaya dorong silinder hidrolik versus pneumatik pada diameter yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar skala gaya akibat perbedaan tekanan kerja standar udara (~6 bar) dan oli hidrolik (100–350 bar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya dorong teoretis dan efektif silinder hidrolik serta pneumatik untuk diameter bore yang sama.</p>
  <h4>Poin bahasan</h4><p>Tekanan kerja umum pabrik, luas efektif piston langkah maju ($A = \pi D^2/4$), dan faktor rugi gesekan serta beban dinamis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$F = p \cdot A \cdot \eta_f = p \cdot \frac{\pi D^2}{4} \cdot \eta_f$, dengan $p$ dalam Pa dan $D$ dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penentuan ukuran awal pneumatik, batasi beban efektif maksimum pada ~70–80% gaya teoretis (atau faktor gesekan 0,90 untuk beban statis); pada hidrolik perhitungkan penurunan tekanan katup [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk diameter bore $D = 100$ mm, silinder hidrolik pada $p = 210$ bar menghasilkan gaya teoretis $164{,}9$ kN, sedangkan silinder pneumatik pada $p = 6$ bar hanya $4{,}71$ kN teoretis ($4{,}24$ kN pada faktor 0,90). Latihan: hitung gaya langkah maju teoretis silinder pneumatik $D = 63$ mm pada $p = 6$ bar (kunci: $1{,}87$ kN).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan pengurangan luas penampang batang piston pada langkah tarik (dibahas di Buku 03/06).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan ukuran aktuator pada studi kasus press Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan kompresor 8 bar di ruang mesin sebagai angka desain, padahal tekanan jatuh di ujung pipa hanya 5,5–6 bar.</p>
  </details>
  <details>
  <summary><h3>B. Konversi torsi motor listrik menjadi gaya linier (ball screw &amp; belt)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemampuan torsi motor listrik ke gaya linier yang setara dengan silinder fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya linier aktuator elektromekanis dari torsi motor, rasio reduksi gigi, dan kisar (<em>lead</em>) ulir bola.</p>
  <h4>Poin bahasan</h4><p>Efisiensi mekanis <em>ball screw</em> (~85–95%) dibandingkan ulir trapesium/acme (~30–50%) serta peran sabuk bergigi untuk langkah cepat [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$F = \frac{2\pi\,\eta\,N\,T_m}{p_L}$, dengan $T_m$ torsi motor (N·m), $N$ rasio gearbox, $\eta$ efisiensi transmisi, dan $p_L$ kisar ulir (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kapasitas beban dinamis ulir ($C_a$) dan batas kecepatan kritis poros ulir diperiksa bersama nilai gaya puncak [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor dengan torsi $T_m = 8{,}0$ N·m langsung memutar <em>ball screw</em> ber-kisar $p_L = 10$ mm ($0{,}010$ m) pada efisiensi $\eta = 0{,}90$, menghasilkan gaya linier $F = 4{,}52$ kN. Latihan: berapa torsi motor minimum untuk mendorong $9{,}04$ kN dengan kisar 10 mm dan $\eta = 0{,}90$ tanpa gearbox (kunci: $16{,}0$ N·m)?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tekuk (<em>buckling</em>) batang ulir panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan langsung aktuator elektrik vs pneumatik pada Bab 8 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efisiensi ulir trapesium yang rendah sehingga gaya aktual hanya setengah dari perhitungan ideal.</p>
  </details>
  <details>
  <summary><h3>C. Daya mekanis keluaran dan kebutuhan daya puncak versus kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan besar gaya sesaat dari daya aktual yang wajib dipasok oleh unit tenaga penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya mekanis keluaran dan memahami mengapa gaya tinggi pada kecepatan sangat lambat membutuhkan daya kecil.</p>
  <h4>Poin bahasan</h4><p>Hubungan $P = F \cdot v$ untuk gerak linier dan $P = T \cdot \omega$ untuk gerak rotasi; perbedaan daya puncak singkat vs daya kontinu [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{mech}} = F \cdot v$ (W) atau $P_{\text{mech}} = \frac{T \cdot n}{9550}$ (kW, dengan $n$ dalam RPM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung profil daya terhadap waktu untuk satu siklus lengkap: daya puncak menentukan ukuran driver/pompa, sedangkan daya RMS menentukan kapasitas termal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menekan gaya $10.000$ N pada kecepatan lambat $0{,}25$ m/s hanya memerlukan daya mekanis $2{,}5$ kW, namun jika kecepatan dinaikkan ke $1{,}0$ m/s daya melonjak menjadi $10$ kW. Latihan: hitung daya mekanis rotasi untuk torsi $50$ N·m pada $1.910$ RPM (kunci: $10{,}0$ kW).</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan efisiensi internal penggerak (dibahas terpisah pada Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke pemilihan profil kecepatan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kapasitas motor atau unit hidrolik dari gaya maksimum dikalikan kecepatan maksimum padahal keduanya tidak terjadi bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Densitas daya dan gaya terhadap massa serta volume aktuator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa aktuator hidrolik tetap unggul pada ruang pasang sangat sempit dengan tuntutan gaya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rasio gaya terhadap volume (kN/L) dan massa (kN/kg) pada ujung efektor yang bergerak.</p>
  <h4>Poin bahasan</h4><p>Pemisahan massa yang bergerak di ujung lengan robot (silinder vs motor+gearbox) dari massa unit daya stasioner (pompa/kompresor) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas gaya aktuator: $\rho_F = F_{\max} / m_{\text{akt}}$ (kN/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keduanya: catat massa di lokasi beban bergerak (penting untuk inersia lengan robot) sekaligus total ruang lantai untuk lemari kontrol, tangki oli, atau kompresor [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah silinder hidrolik 100 kN dapat berdiameter luar ~120 mm dan bermassa puluhan kg, sedangkan aktuator <em>ball screw</em> elektrik 100 kN membutuhkan motor servo, gearbox, dan poros ulir jauh lebih besar dan berat. Latihan: sebutkan dampak positif massa aktuator pneumatik yang ringan pada ujung lengan robot <em>pick-and-place</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung harga struktur dudukan penopang berat aktuator secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan krusial pada desain gripper dan press Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya ukuran silinder hidrolik tanpa menghitung ruang lantai yang dibutuhkan oleh <em>Hydraulic Power Unit</em> (HPU).</p>
  </details>
  <details>
  <summary><h3>E. Kurva kemampuan torsi–kecepatan dan batasan aliran tekanan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas operasi kerja motor listrik (daerah torsi konstan vs daya konstan) terhadap batas tekanan–aliran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva amplop kerja motor, silinder pneumatik, dan hidrolik untuk memastikan titik operasi berada di area aman.</p>
  <h4>Poin bahasan</h4><p>Amplop kerja servo ($T$ konstan di bawah kecepatan dasar, $P$ konstan di atasnya) vs kurva batas katup/pompa ($p_{\max}$ dan $Q_{\max}$) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk aktuator fluida: $F_{\max} \le p_{\max} A$ dan $v_{\max} \le Q_{\max} / A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik beban puncak dan kontinu siklus mesin langsung di atas grafik amplop kerja katalog pabrikan; sisakan margin desain 15–25% [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor servo yang mampu menghasilkan torsi puncak 30 N·m pada 1.500 RPM belum tentu mampu mempertahankan torsi 15 N·m secara kontinu pada 4.500 RPM karena batas tegangan suplai dan panas. Latihan: jelaskan efek penurunan tekanan pasokan dari 6 bar ke 4,5 bar terhadap titik kerja maksimum silinder pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kurva induktansi d-q motor sinkron magnet permanen (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan analisis dinamika kecepatan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira torsi puncak motor listrik (yang hanya bertahan 1–3 detik) boleh digunakan sebagai beban kerja terus-menerus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kecepatan, Stroke, dan Dinamika Respon</h2></summary>
<p><strong>Catatan:</strong> Menganalisis rentang kecepatan kerja, pengaruh panjang langkah (stroke), kompresibilitas fluida, dan kemampuan profil gerak.</p>
  <details>
  <summary><h3>A. Rentang kecepatan linier dan pengaruh kompresibilitas media</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perbedaan kekakuan fluida (udara sangat kompresibel vs oli hampir tak kompresibel vs baja pada ulir) memengaruhi stabilitas gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi risiko gerak tersendat (<em>stick-slip</em>) dan osilasi posisi ketika kecepatan sangat lambat.</p>
  <h4>Poin bahasan</h4><p>Modulus bulk udara (~0,1–1 MPa pada 6 bar isotermal/adiabatik), oli hidrolik (~1,4–1,8 GPa), dan baja (~210 GPa) [S1][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami pegas fluida (pendekatan kolom tunggal): $\omega_n = \sqrt{\frac{k_{\text{eff}}}{m}}$ dengan $k_{\text{eff}} \propto \frac{\beta A}{L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kecepatan sangat lambat dan beban berubah-ubah, hindari pneumatik tanpa kontrol khusus atau peredam hidrokinetik; pilih aktuator elektrik atau hidrolik dengan katup kompensasi aliran [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena modulus bulk oli ribuan kali lebih tinggi dari udara, silinder hidrolik dapat bergerak stabil pada kecepatan 2 mm/s saat memotong logam, sementara silinder pneumatik standar cenderung melompat-lompat akibat efek pegas udara. Latihan: urutkan kekakuan kolom transmisi dari terendah ke tertinggi antara udara 6 bar, oli hidrolik, dan <em>ball screw</em> baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model dinamika non-linier gesekan Stribeck secara penuh.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada akurasi posisi Bab 4 dan kontrol clamp Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan silinder pneumatik biasa untuk mengatur kecepatan maju mata bor secara halus tanpa unit <em>hydro-check</em>.</p>
  </details>
  <details>
  <summary><h3>B. Panjang stroke maksimum dan batasan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh panjang langkah ($s$) terhadap risiko tekuk batang, kendur ulir, volume fluida, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas panjang langkah praktis untuk <em>ball screw</em>, sabuk elektrik, silinder pneumatik, dan hidrolik.</p>
  <h4>Poin bahasan</h4><p>Tekuk Euler batang piston panjang, kecepatan kritis getaran <em>ball screw</em> panjang, serta keunggulan biaya aktuator sabuk/rodless untuk stroke panjang [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tekuk kritis Euler: $F_{cr} = \frac{\pi^2 E I}{(K L)^2}$ (dengan faktor panjang efektif $K$ bergantung tumpuan ujung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk stroke &gt; 1,5 m dengan beban ringan–menengah, pertimbangkan aktuator sabuk elektrik atau silinder <em>rodless</em>; untuk gaya tinggi langkah panjang, periksa rasio kelangsingan batang piston [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan panjang stroke bebas silinder dari 0,5 m ke 1,0 m menurunkan batas gaya tekuk kritis Euler hingga seperempatnya ($1/2^2$). Latihan: sebutkan satu keunggulan silinder pneumatik tanpa batang (<em>rodless</em>) pada mesin penggeser sepanjang 2 meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail tabel ukuran bantalan ujung ulir (lihat Buku 45/46).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemilihan arsitektur conveyor dan pemindah barang pada Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang batang piston tipis tanpa menaikkan diameter batang atau menambah pemandu linier eksternal.</p>
  </details>
  <details>
  <summary><h3>C. Waktu akselerasi, deselerasi, dan peredaman benturan akhir langkah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelenturan profil gerak elektrik terhadap benturan mekanis di ujung langkah silinder fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mekanisme pengereman akhir langkah (profil S-curve elektrik vs <em>cushioning</em>/peredam kejut fluida) sesuai waktu siklus.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik massa bergerak ($E_k = \frac{1}{2}mv^2$), profil kecepatan trapesium/S-curve motor servo, dan <em>cushioning</em> internal pneumatik/hidrolik [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_k = \frac{1}{2} m v^2$ (J); gaya pengereman rata-rata $F_{\text{stop}} = E_k / s_{\text{rem}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada siklus cepat berbeban besar, gunakan profil deselerasi halus (elektrik) atau pasang <em>hydraulic shock absorber</em> eksternal agar hentakan tidak merusak rangka mesin [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: massa 20 kg yang melaju 1,2 m/s menyimpan energi kinetik $14{,}4$ J; menghentikannya dalam jarak bantalan 15 mm membutuhkan gaya deselerasi rata-rata $960$ N. Latihan: berapa kali lipat energi kinetik meningkat jika kecepatan gerak digandakan dari 0,6 m/s menjadi 1,2 m/s (kunci: 4 kali)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus penurunan viskositas oli peredam terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aspek keselamatan dan keausan mesin pada Bab 14 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan baut stopper kaku untuk menahan beban berkecepatan tinggi pada silinder pneumatik tanpa peredam kejut.</p>
  </details>
  <details>
  <summary><h3>D. Waktu tunda (latency) sistem dan laju siklus maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan respons sinyal elektrik dalam milidetik terhadap keterlambatan pengisian tekanan pada selang udara panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi kontribusi waktu tunda katup, selang, dan kompresor terhadap total waktu siklus mesin.</p>
  <h4>Poin bahasan</h4><p>Waktu respon sakelar driver servo (&lt; 1 ms), waktu buka katup solenoid pneumatik (10–30 ms), dan tunda propagasi tekanan sepanjang selang [S1][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu gerak per langkah: $T_{\text{step}} = t_{\text{cmd}} + t_{\text{valve/delay}} + t_{\text{travel}} + t_{\text{settle}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mempercepat respons pneumatik, pendekkan jarak selang antara katup solenoid dan silinder (pasang <em>valve terminal</em> dekat aktuator) serta perbesar diameter dalam selang [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin <em>sorting</em> 120 siklus/menit (periode total 500 ms), tunda katup dan selang total 60 ms sudah memakan 12% anggaran waktu siklus sebelum aktuator selesai bergerak. Latihan: sebutkan satu cara memperkecil <em>settle time</em> pada aktuator elektrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model propagasi gelombang tekanan akustik penuh pada pipa panjang.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada pemilihan gripper cepat di Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Memasang lemari katup solenoid 10 meter dari silinder cepat sehingga gerak terlambat dan tidak sinkron dengan konveyor.</p>
  </details>
  <details>
  <summary><h3>E. Kemampuan pengendalian profil kecepatan variabel secara daring</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemudahan mengubah kecepatan gerak dari satu produk ke produk lain tanpa modifikasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai nilai tambah profil kecepatan terprogram pada lini manufaktur multi-produk (<em>high-mix</em>).</p>
  <h4>Poin bahasan</h4><p>Perubahan parameter digital pada servo drive dibandingkan penyetelan manual <em>flow control valve</em> pneumatik atau penggunaan katup proporsional mahal [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio fleksibilitas gerak: jumlah profil kecepatan/gaya unik yang dapat dipanggil ulang tanpa penyetelan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika mesin sering berganti resep produk harian, perhitungkan penghematan waktu <em>changeover</em> dari aktuator elektrik sebagai pengurang biaya operasi dalam analisis TCO Bab 15 [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergantian botol ukuran 250 mL ke 1 L pada penggerak elektrik cukup memanggil resep posisi dan kecepatan baru via PLC dalam 2 detik, sementara penggerak pneumatik memerlukan penyetelan ulang sensor dan throttle. Latihan: kapan penyetelan manual katup kecepatan pneumatik tetap lebih masuk akal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa pemrograman PLC motion control (IEC 61131-3).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan akurasi multi-titik pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup proporsional hidrolik atau servo-pneumatik mahal padahal proses hanya memiliki satu kecepatan kerja tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Akurasi Posisi, Repeatability, dan Kekakuan Sistem</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kemampuan penempatan posisi ujung-ke-ujung versus multi-titik serta sensitivitas posisi terhadap perubahan beban luar.</p>
  <details>
  <summary><h3>A. Penggerak dua posisi (end-stop) versus posisi antara (multi-point)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan mendasar kemudahan penempatan posisi di ujung mekanis dibanding berhenti presisi di tengah langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan apakah tugas mesin cukup memakai silinder dua posisi atau wajib memakai aktuator multi-titik.</p>
  <h4>Poin bahasan</h4><p>Keandalan <em>end-stop</em> pneumatik sederhana (&plusmn;0,05–0,5 mm bila membentur stopper mekanis) vs kesulitan menahan posisi tengah akibat kompresibilitas udara [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah posisi target diskret $n_p$: bila $n_p = 2$, penggerak biner memadai; bila $n_p \ge 3$ atau interpolasi kontinu, prioritaskan elektrik/hidrolik proporsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebutuhan resep mesin: hitung jumlah posisi berhenti unik per siklus dan apakah posisi tersebut perlu berubah mengikuti variasi ukuran produk [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendorong kotak keluar jalur (<em>diverter</em>) hanya butuh posisi masuk dan keluar ($n_p = 2$) sehingga pneumatik ideal; sedangkan mesin <em>pick-and-place</em> tiga tingkat rak butuh multi-titik sehingga elektrik lebih tepat. Latihan: mengapa menahan silinder pneumatik standar tepat di tengah stroke dengan katup 5/3 tertutup sulit akurat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pengontrol PID/state-space servo-pneumatik tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan studi kasus gripper dan clamp pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Membeli sistem pneumatik biasa lalu mencoba menghentikannya di tengah langkah menggunakan pewaktu (<em>timer</em>) PLC.</p>
  </details>
  <details>
  <summary><h3>B. Akurasi absolut versus repeatability (keterulangan)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketepatan mencapai koordinat target teoritis dari kemampuan kembali ke titik yang sama secara konsisten ribuan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca spesifikasi akurasi dan <em>repeatability</em> lembar data aktuator tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Pengaruh <em>backlash</em>, kisar ulir, ekspansi termal, dan umpan balik encoder pada akurasi vs keterulangan [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat sistematis $e_s = \bar{x} - x_{\text{target}}$ (akurasi); sebaran acak $\pm 3\sigma$ (repeatability).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila proses hanya mengajar titik posisi (<em>teach-in</em>), utamakan <em>repeatability</em>; bila posisi dihitung langsung dari model CAD/kamera, wajib perhatikan akurasi absolut [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aktuator <em>ball screw</em> kelas industri memiliki <em>repeatability</em> $\pm 0{,}01$ mm tetapi akurasi absolut sepanjang 500 mm bisa $\pm 0{,}05$ mm akibat toleransi kisar ulir. Latihan: sebutkan satu faktor mekanis yang paling cepat merusak <em>repeatability</em> pada aktuator rotasi ber-gearbox murah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan metode uji laser interferometer ISO 230-2 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kriteria evaluasi di matriks pemilihan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka <em>repeatability</em> $\pm 0{,}01$ mm menjamin posisi aktual selalu meleset maksimal 0,01 mm dari angka gambar CAD.</p>
  </details>
  <details>
  <summary><h3>C. Kekakuan sistem terhadap perubahan beban mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis seberapa jauh posisi ujung efektor meleset (<em>deflection</em>) ketika gaya luar bekerja tiba-tiba saat aktuator sedang diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketahanan posisi terhadap gangguan gaya pada silinder pneumatik, hidrolik, dan <em>ball screw</em> elektrik.</p>
  <h4>Poin bahasan</h4><p>Efek pegas kolom udara, sedikitnya kompresi oli terperangkap, serta kekakuan aksial poros ulir baja [S1][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran statis akibat beban gangguan: $\Delta x = \frac{\Delta F}{k_{\text{eff}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada proses pemotongan atau pengepresan bertahap, hindari penahan posisi berbasis udara saja; gunakan pengunci mekanis (<em>wedge/toggle clamp</em>), hidrolik terkunci, atau ulir dengan rem [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gaya dorong luar $500$ N bekerja pada aktuator pneumatik ber-kekakuan efektif $50$ N/mm, ujung silinder bergeser $10$ mm; pada sistem hidrolik atau baja dengan $k = 50.000$ N/mm, pergeserannya hanya $0{,}01$ mm. Latihan: jelaskan mengapa klem pneumatik sering memakai mekanisme <em>toggle over-center</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung lenturan elastis rangka besi mesin secara elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti pertimbangan pemilihan clamp presisi di Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan silinder pneumatik tanpa pengunci mekanis sebagai penahan benda saat mesin frais melakukan pemotongan berat.</p>
  </details>
  <details>
  <summary><h3>D. Umpan balik posisi dan kompleksitas sistem kendali tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kesederhanaan sensor reed switch/induktif biner pada pneumatik dengan loop tertutup encoder pada elektrik dan hidrolik servo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan perangkat keras sensor dan pengontrol yang menyertai setiap tingkat akurasi.</p>
  <h4>Poin bahasan</h4><p>Sakelar batas magnetik/induktif, LVDT/linear potentiometers pada hidrolik proporsional, serta encoder absolut pada motor servo [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan lapisan sistem: pneumatik <em>open-loop</em> (katup + reed switch) vs elektrik <em>closed-loop</em> (driver + encoder) vs elektro-hidrolik (LVDT + katup servo).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan lupa menambahkan biaya sensor posisi eksternal, kabel umpan balik, dan modul kontrol analog/fieldbus saat membandingkan biaya sistem hidrolik presisi [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan akurasi silinder hidrolik biasa ke $\pm 0{,}1$ mm memaksa penambahan sensor LVDT internal, katup proporsional, dan kartu kendali PID yang dapat menggandakan biaya awalnya. Latihan: sebutkan satu keunggulan bawaan motor servo elektrik dibanding silinder fluida untuk kendali loop tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tuning parameter PID maupun filter kompensasi fasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen biaya investasi pada analisis TCO Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga silinder hidrolik telanjang tanpa katup proporsional/sensor terhadap harga paket servo elektrik lengkap.</p>
  </details>
  <details>
  <summary><h3>E. Dampak suhu dan viskositas fluida terhadap konsistensi posisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemanasan oli saat operasi panjang atau pendinginan udara malam hari menggeser kecepatan dan posisi henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber drift termal tiap teknologi dan merancang kompensasi awal sederhana.</p>
  <h4>Poin bahasan</h4><p>Perubahan viskositas oli hidrolik terhadap suhu, kebocoran internal silinder saat oli encer, dan pemuaian poros ulir baja panjang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemuaian linier baja: $\Delta L = \alpha_L \cdot L_0 \cdot \Delta T$, dengan $\alpha_L \approx 11{,}5 \times 10^{-6}\text{ /}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin presisi tinggi, lakukan siklus pemanasan (<em>warm-up</em>) hidrolik atau kompensasi suhu; pilih oli dengan indeks viskositas (VI) sesuai rentang suhu lokasi kerja [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros <em>ball screw</em> sepanjang $1{,}0$ m yang suhunya naik $\Delta T = 15^\circ$C memuai sekitar $0{,}17$ mm — cukup signifikan bila toleransi perakitan $\pm 0{,}05$ mm. Latihan: hitung pemuaian poros baja sepanjang 2,0 m bila suhu naik $10^\circ$C (kunci: $0{,}23$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model perpindahan panas transient oli di dalam tangki hidrolik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka evaluasi siklus kerja serta beban panas pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi titik nol mesin hidrolik pada pagi hari saat oli dingin lalu heran ketika ukuran produk berubah di siang hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Duty Cycle, Beban Tahan Statis, dan Manajemen Panas</h2></summary>
<p><strong>Catatan:</strong> Membahas ketahanan penggerak terhadap operasi kontinu 24/7, beban tahan diam (holding), dan risiko panas berlebih.</p>
  <details>
  <summary><h3>A. Definisi duty cycle (S1–S8) dan siklus kerja beban intermiten</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa waktu aktif vs waktu istirahat saat menentukan ukuran penggerak untuk operasi singkat maupun terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor <em>duty cycle</em> (%) dan membedakan beban kontinu S1 dari beban intermiten S3.</p>
  <h4>Poin bahasan</h4><p>Rasio waktu jalan terhadap total waktu siklus, pengaruh jeda pendinginan terhadap ukuran motor listrik, dan kemampuan fluida bekerja kontinu [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$DC = \frac{t_{\text{on}}}{t_{\text{on}} + t_{\text{off}}} \times 100\%$; torsi ekuivalen termal $T_{\text{RMS}} = \sqrt{\frac{\sum T_i^2 t_i}{\sum t_i}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $T_{\text{RMS}}$ untuk siklus penuh termasuk waktu diam; pastikan $T_{\text{RMS}} \le T_{\text{rated}}$ kontinu motor atau tambahkan pendingin paksa [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika aktuator mendorong torsi 20 N·m selama 2 detik lalu diam tanpa beban selama 6 detik ($DC = 25\%$), maka $T_{\text{RMS}} = \sqrt{(20^2 \cdot 2) / 8} = 10$ N·m. Latihan: hitung $T_{\text{RMS}}$ bila waktu dorong 4 detik dan waktu diam 4 detik dengan torsi sama 20 N·m (kunci: $14{,}14$ N·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas standar IEC 60034-1 kelas isolasi belitan motor secara mendalam (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu apakah motor servo perlu diperbesar ukurannya pada studi kasus Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berdasarkan torsi rata-rata aritmetika alih-alih nilai kuadratik $T_{\text{RMS}}$ sehingga motor terbakar akibat panas $I^2 R$.</p>
  </details>
  <details>
  <summary><h3>B. Beban tahan statis (holding load) dan efisiensi saat diam</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya energi dan panas yang timbul ketika penggerak harus menahan beban berat tanpa bergerak dalam waktu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mekanisme pengunci posisi yang hemat energi saat siklus mesin didominasi fase menahan (<em>clamping/holding</em>).</p>
  <h4>Poin bahasan</h4><p>Kerugian panas $I^2 R$ motor servo saat menahan tanpa rem, energi pompa hidrolik yang dibuang lewat <em>relief valve</em>, dan kebocoran kecil silinder [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya hilang hidrolik saat aliran <em>bleed</em> $Q$ dibuang pada tekanan $p$: $P_{\text{waste}} = p \cdot Q$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rem mekanis elektromagnetik atau ulir <em>self-locking</em> untuk elektrik; gunakan <em>pilot-operated check valve</em> atau akumulator pada hidrolik; gunakan <em>toggle clamp</em> pada pneumatik [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit hidrolik yang terus membuang aliran 3 L/menit melalui katup pelepas pada tekanan 150 bar membuang daya panas sebesar $0{,}75$ kW secara terus-menerus saat diam. Latihan: sebutkan satu cara mencegah motor listrik cepat panas saat menahan beban vertikal selama 30 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian rem parkir fail-safe elektronik.</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan keputusan biaya operasi pada mesin penjepit Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan motor servo terus menarik arus penuh melawan gravitasi saat menahan benda diam tanpa mengaktifkan rem mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen panas: motor listrik, oli hidrolik, dan kelembapan udara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara masing-masing teknologi membuang rugi energi menjadi panas dan gejala kerusakannya saat terlalu panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ambang panas kritis dan kebutuhan pendinginan tambahan (kipas, <em>heat exchanger</em>, pengering udara).</p>
  <h4>Poin bahasan</h4><p>Pemanasan gulungan motor listrik, oksidasi oli hidrolik di atas ~60–65 °C, dan pendinginan cepat udara berekspansi yang memicu embun beku [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban panas yang harus dibuang sistem hidrolik kira-kira setara dengan total daya rugi mekanis–volumetrik $Q_{\text{heat}} \approx P_{\text{in}}(1 - \eta_{\text{sys}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau suhu rumah motor dan suhu tangki oli secara berkala; bila daya input HPU besar pada siklus padat, rencanakan <em>oil cooler</em> udara/air sejak tahap desain awal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem hidrolik 10 kW ber-efisiensi total 60% membuang sekitar $4$ kW langsung sebagai panas ke dalam oli dan udara sekitar. Latihan: mengapa saluran pembuangan (<em>exhaust</em>) silinder pneumatik cepat dapat terasa sangat dingin bahkan berembun?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan luas permukaan sirip <em>heat exchanger</em> secara termodinamika.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan ketahanan lingkungan panas di Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan unit daya hidrolik berdaya besar di dalam lemari tertutup tanpa ventilasi sehingga oli mendidih dan seal cepat getas.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan terhadap kondisi stall dan beban kejut mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan alami aktuator fluida dalam menahan kondisi macet total (<em>stall</em>) dibanding motor listrik tanpa pembatas arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang proteksi beban lebih mekanis maupun elektrikal yang sesuai saat mesin berpotensi macet oleh benda asing.</p>
  <h4>Poin bahasan</h4><p>Sifat aman-stall silinder pneumatik (tekanan berhenti di batas regulator), katup <em>relief</em> hidrolik, versus arus puncak dan bahaya terbakar motor listrik [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas gaya aman: $F_{\text{stall}} = p_{\text{set}} A$ (fluida) vs batas arus driver $I_{\lim}$ dan <em>torque limiter</em> mekanis (elektrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aplikasi yang sering mengalami henti mendadak melawan benda keras (misalnya penjepit benda bervariasi), utamakan pneumatik/hidrolik atau pastikan driver elektrik memiliki mode batas torsi cepat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah batu masuk ke pemecah hidrolik, katup pelepas membuka pada 250 bar dan mencegah kerusakan motor listrik pompa; sedangkan penggerak ulir kaku tanpa kopling slip bisa mematahkan poros. Latihan: jelaskan risiko utama jika motor induksi biasa dibiarkan macet penuh tanpa rele termal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kopling selip mekanis rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan keselamatan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mematikan proteksi batas arus servo drive supaya gerak tidak sering gagal saat pengujian beban berat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu ruang tinggi dan dingin terhadap keandalan komponen</h3></summary>
  <p><strong>Catatan:</strong> Menilai degradasi seal, pelumas, dan isolasi saat penggerak bekerja di luar suhu ruang standar (20–30 °C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih teknologi dan modifikasi material dasar untuk ruang pendingin ($-20^\circ$C) maupun dekat tungku (&gt; $80^\circ$C).</p>
  <h4>Poin bahasan</h4><p>Penuaan elastomer seal NBR vs Viton (FKM), pengentalan oli di ruang beku, dan penurunan kapasitas arus (<em>derating</em>) motor/elektronik di suhu tinggi [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas kerja efektif: $I_{\text{max}}(T) = k_T \cdot I_{\text{rated}}$ (turun di atas suhu acuan $40^\circ$C untuk banyak motor/driver industri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di atas $60^\circ$C dekat tungku, jauhkan komponen elektronik sensitif (driver servo) dari bodi aktuator atau pilih pneumatik/hidrolik bersuhu tinggi dengan seal Viton [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder pneumatik tanpa pelumas elektronik ber-seal Viton dapat bekerja dekat cetakan panas $120^\circ$C, sedangkan motor servo standar beserta encoder optiknya akan cepat rusak pada suhu tersebut. Latihan: sebutkan satu masalah udara bertekanan saat bekerja di gudang beku $-15^\circ$C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas standar uji lingkungan militer atau ruang hampa udara.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan lingkungan ekstrem terpadu pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang driver motor listrik di dekat sumber panas radiasi tinggi tanpa memindahkan kotak panel ke area sejuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efisiensi Energi dan Kerugian Konversi Lintas Teknologi</h2></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi rantai konversi energi dari listrik dinding (wire-to-work) pada elektrik, hidrolik, dan pneumatik.</p>
  <details>
  <summary><h3>A. Rantai efisiensi wire-to-work penggerak elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efisiensi gabungan dari sumber listrik melalui driver, motor, dan transmisi mekanis hingga beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan efisiensi total aktuator elektromekanis dari lembar data tiap komponen.</p>
  <h4>Poin bahasan</h4><p>Efisiensi VFD/servo drive (~95%), motor listrik (~88–94%), serta transmisi <em>ball screw</em> (~90%) atau gearbox planet (~90–95%) [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{elec}} = \eta_{\text{drive}} \cdot \eta_{\text{motor}} \cdot \eta_{\text{mech}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perkalian seluruh efisiensi berurutan; hindari memakai gearbox cacing (<em>worm gear</em>) ber-efisiensi rendah bila target efisiensi tinggi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi motor 90%, driver 95%, dan transmisi <em>ball screw</em>/gearbox 90% menghasilkan efisiensi total $\eta_{\text{elec}} = 77{,}0\%$ — jauh di atas fluida. Latihan: hitung ulang efisiensi jika <em>ball screw</em> diganti ulir trapesium ber-efisiensi 40% (kunci: $34{,}2\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil efisiensi penuh motor listrik pada berbagai titik beban (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama bagi hidrolik (6B) dan pneumatik (6C).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengutip efisiensi motor katalog 93% tanpa mengalikan rugi driver dan rugi transmisi mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Rantai efisiensi sistem hidrolik konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan di mana sebagian besar energi terbuang pada sistem hidrolik pompa putaran tetap dan katup pelambatan (<em>throttle valve</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi efisiensi total sistem hidrolik dan membedakan rugi pompa, katup, serta kebocoran dalam.</p>
  <h4>Poin bahasan</h4><p>Efisiensi motor pompa (~92%), efisiensi pompa (~85%), rugi katup/pipa (~80%), dan efisiensi mekanis silinder (~95%) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{hyd}} = \eta_{\text{motor}} \cdot \eta_{\text{pump}} \cdot \eta_{\text{valve/pipe}} \cdot \eta_{\text{cyl}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah sistem bekerja dengan pompa tetap + <em>relief valve</em> (banyak energi hilang saat diam) atau pompa variabel <em>load-sensing</em> yang jauh lebih hemat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rantai hidrolik standar menghasilkan $\eta_{\text{hyd}} = 0{,}92 \times 0{,}85 \times 0{,}80 \times 0{,}95 = 59{,}4\%$ pada beban puncak, dan bisa turun di bawah 30% bila sering menahan tekanan lewat katup pelepas. Latihan: sebutkan dua komponen utama penyumbang rugi energi di sistem hidrolik katup proporsional.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan kehilangan gesekan Darcy–Weisbach penuh sepanjang jaringan pipa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan penggerak hibrida elektro-hidrolik Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi sistem hidrolik selalu tinggi pada beban parsial.</p>
  </details>
  <details>
  <summary><h3>C. Rantai efisiensi sistem udara bertekanan (pneumatik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jujur mengapa udara bertekanan sering disebut utilitas pabrik paling mahal per kilowatt kerja mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mengapa efisiensi ujung-ke-ujung (<em>wire-to-work</em>) pneumatik tipikal hanya sekitar 10–15%.</p>
  <h4>Poin bahasan</h4><p>Panas kompresi yang terbuang ke udara sekitar, rugi pengering &amp; filter, penurunan tekanan pipa, kebocoran jaringan, dan ketidakefisienan ekspansi silinder [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{pneu}} = \frac{P_{\text{mekanis, silinder}}}{P_{\text{listrik, kompresor}}} \approx 0{,}10\text{–}0{,}15$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memakai pneumatik untuk tugas kontinu berdaya besar, hitung kebutuhan listrik kompresor aktual dengan mengalikan daya mekanis terhadap faktor ~7–9× [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memproduksi daya mekanis rata-rata 1 kW secara kontinu melalui udara bertekanan ber-efisiensi 12%, kompresor harus menarik sekitar $8{,}3$ kW listrik dari jaringan. Latihan: sebutkan penyebab fisik terbesar mengapa kompresi udara membuang begitu banyak energi sebagai panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit menyeluruh ruang kompresor pabrik (milik rumpun Manajemen Energi).</p>
  <h4>Keterkaitan</h4><p>Diperdalam dari sisi keborosan spesifik mesin pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melihat biaya komponen silinder pneumatik yang murah lalu lupa bahwa biaya listrik kompresor selama 5 tahun dapat jauh melampauinya.</p>
  </details>
  <details>
  <summary><h3>D. Konsumsi energi spesifik per siklus kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengalihkan fokus evaluasi dari angka efisiensi sesaat ke total energi listrik (Wh atau kJ) yang benar-benar dikonsumsi per 1 siklus produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pemakaian energi harian antara aktuator elektrik dan pneumatik untuk satu tugas yang sama.</p>
  <h4>Poin bahasan</h4><p>Integrasi daya input sepanjang satu siklus: $E_{\text{cycle}} = \int P_{\text{in}}(t)\,dt$ dan peran konsumsi udara bebas (<em>NL/siklus</em>) pada pneumatik [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume udara bebas per siklus ganda (maju+mundur): $V_{\text{free}} = (A_{\text{ext}} + A_{\text{ret}})\,s\,\frac{p_{\text{abs}}}{p_{\text{atm}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi per siklus dalam satuan seragam (kWh/1.000 siklus) menggunakan data laju aliran spesifik kompresor (tipikal ~0,11–0,13 kWh/m³ udara bebas pada 7 bar) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder ganda $D = 63$ mm, batang $d = 20$ mm, langkah $s = 200$ mm pada tekanan kerja 6 bar ($p_{\text{abs}} = 7$ bar) menghabiskan $8{,}29$ L udara bebas tiap siklus penuh. Latihan: berapa meter kubik udara bebas terpakai per 10.000 siklus kerja (kunci: $82{,}9$ m³)?</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi volume mati selang panjang (dibahas pada Bab 7B).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung perhitungan biaya energi tahunan TCO pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan volume langkah maju saja tanpa menambahkan langkah mundur saat menghitung pemakaian udara silinder kerja ganda.</p>
  </details>
  <details>
  <summary><h3>E. Peluang pengereman regeneratif pada penggerak elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti keunggulan unik aktuator listrik yang dapat memulihkan sebagian energi kinetik dan potensial kembali ke bus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali aplikasi siklus tinggi atau gerak vertikal tempat pengereman regeneratif memberi penghematan berarti.</p>
  <h4>Poin bahasan</h4><p>Konversi balik energi kinetik/potensial saat deselerasi atau menurunkan beban, pemakaian kapasitor/bus DC bersama (<em>common DC bus</em>), versus pembuangan panas pada resistor rem [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi regeneratif potensial bersih: $E_{\text{reg}} = \eta_{\text{gen}} \cdot \frac{1}{2} m v^2$ (atau $mgh$ untuk turun vertikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan <em>common DC bus</em> pada mesin multi-sumbu yang memiliki sumbu berakselerasi dan berdeselerasi bergantian agar energi tidak terbuang di resistor rem [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lift barang elektrik atau sumbu Z robot paletisasi cepat yang turun ribuan kali sehari dapat memangkas sebagian konsumsi listrik bersih dibandingkan sistem fluida yang membuang energi tersebut sebagai panas. Latihan: mengapa sistem pneumatik standar tidak dapat memulihkan energi dari langkah buang udaranya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian inverter empat kuadran secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis efisiensi penuh lintas siklus Bab 6F.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua energi deselerasi motor otomatis kembali ke tagihan PLN padahal driver standar sering membuangnya ke resistor pengereman.</p>
  </details>
  <details>
  <summary><h3>F. Audit efisiensi siklus penuh: dari idling hingga beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Mengukur konsumsi energi tidak hanya pada saat gerak aktif, tetapi juga selama mesin menunggu (<em>standby/idle</em>) antar siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan porsi energi aktif versus energi diam pada mesin industri untuk menemukan penghematan tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan konsumsi <em>idle</em> servo elektrik (sangat kecil bila diam tanpa beban/dengan rem), hidrolik pompa tetap (tinggi), dan pneumatik (kebocoran jaringan selalu mengalir) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Total energi shift: $E_{\text{shift}} = E_{\text{aktif}} + P_{\text{idle}} \cdot t_{\text{idle}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur daya listrik saat mesin berhenti berproduksi tetapi utilitas tetap menyala; bila porsi <em>idle</em> melebihi 30%, prioritaskan penggerak <em>on-demand</em> (elektrik atau HPU inverter) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin press dengan jeda pemuatan operator 60% dari waktu kerja, pompa hidrolik tetap bisa menyedot lebih banyak energi selama waktu tunggu dibanding saat pengepresan itu sendiri. Latihan: sebutkan satu cara menekan energi <em>idle</em> pada unit hidrolik yang sudah terpasang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit energi ISO 50002 seluruh fasilitas pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan langsung menyambung ke keborosan spesifik pneumatik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji pemakaian listrik saat siklus gerak penuh 100% tanpa menghitung jam tunggu harian mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keborosan Energi Pneumatik dan Mitigasi Tingkat Mesin</h2></summary>
<p><strong>Catatan:</strong> Membahas secara tajam penyebab keborosan energi pada mesin berbasis udara bertekanan serta langkah mitigasi cepat sebelum mengganti teknologi.</p>
  <details>
  <summary><h3>A. Dampak kebocoran udara pada sambungan dan seal mesin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya nyata tahunan dari satu kebocoran kecil yang sering dianggap sepele karena tidak berbahaya seperti tumpahan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kebocoran lubang kecil pada fitting/seal menjadi kerugian daya kompresor dan biaya rupiah tahunan.</p>
  <h4>Poin bahasan</h4><p>Aliran keluar orifis bocor pada tekanan 6–7 bar, kesulitan deteksi visual kebocoran udara, dan peran inspeksi ultrasonik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya tahunan kebocoran: $C_{\text{leak}} = P_{\text{leak}} \cdot H_{\text{yr}} \cdot c_{\text{kWh}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit kebocoran rutin memakai detektor ultrasonik saat jam mesin berhenti namun jaringan bertekanan; beri label merah tiap sambungan bocor untuk diganti saat perawatan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu lubang bocor setara diameter ~3 mm pada tekanan 7 bar yang menyerap daya kompresor sekitar $1{,}1$ kW selama 6.000 jam/tahun (tarif Rp 1.500/kWh) membuang biaya Rp 9.900.000 per tahun. Latihan: hitung kerugian tahunan jika sebuah lini perakitan memiliki 10 titik kebocoran serupa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit kebocoran pipa induk seluruh pabrik (milik Manajemen Energi).</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen utama biaya operasi pneumatik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bunyi desisan udara halus di dekat fitting silinder karena merasa udara gratis.</p>
  </details>
  <details>
  <summary><h3>B. Volume mati (dead volume) pada selang panjang antara katup dan silinder</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana selang udara panjang ikut terisi dan terbuang setiap siklus sehingga menggandakan konsumsi udara tanpa menambah gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase udara terbuang akibat penempatan katup jauh dari silinder dan merancang ulang tata letaknya.</p>
  <h4>Poin bahasan</h4><p>Volume ruang selang antara port katup dan ruang piston, pembuangan penuh ke atmosfer setiap langkah balik, dan manfaat <em>valve-on-actuator</em> [S5][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume mati selang: $V_{\text{dead}} = \frac{\pi d_{\text{in}}^2}{4} L_{\text{hose}}$; fraksi terbuang $= V_{\text{dead}} / (V_{\text{cyl}} + V_{\text{dead}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan katup solenoid sedekat mungkin dengan port silinder untuk memangkas panjang selang; jangan memakai diameter dalam selang jauh melebihi ukuran port yang diperlukan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selang berdiameter dalam 8 mm sepanjang 3 m menampung volume ~0,15 L per langkah; bila dipakai pada silinder kecil bervolume 0,10 L, lebih dari setengah udara bertekanan hanya mengisi selang bolak-balik. Latihan: sebutkan dua keuntungan memendekkan selang katup–silinder dari 4 m menjadi 0,3 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rugi gesekan aliran Darcy kompleks di dalam fitting siku.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pengurangan waktu tunda sinyal Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan seluruh katup solenoid di satu panel terpusat jauh dari mesin demi kerapian visual tanpa memikirkan pemborosan udara.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan berlebih (artificial demand) dan optimasi regulator tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa memasok tekanan 7 bar ke silinder yang sebenarnya cukup 4 bar meningkatkan konsumsi energi dan mempercepat kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pemisahan regulator tekanan (tekanan lebih rendah untuk langkah kembali/beban ringan) sesuai kebutuhan gaya aktual.</p>
  <h4>Poin bahasan</h4><p>Hubungan linier kenaikan laju kebocoran dan konsumsi udara terhadap kenaikan tekanan absolut (<em>artificial demand</em>) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis DOE: penurunan tekanan kerja sebesar 0,14 bar (2 psi) memangkas konsumsi listrik kompresor sekitar ~1% (bila kompresor mengikuti kebutuhan) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang regulator sekunder lokal khusus langkah tarik yang hanya mengembalikan piston kosong; setel tekanan kerja serendah mungkin yang masih mempertahankan margin gaya aman 20% [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan tekanan kerja jaringan pneumatik yang sebelumnya terlalu tinggi dari 7,5 bar ke 6,0 bar mengurangi beban energi kompresor dan laju bocor secara serentak tanpa mengubah silinder. Latihan: mengapa penggunaan dua regulator berbeda (langkah dorong 6 bar, langkah kembali kosong 3 bar) menghemat udara signifikan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kontrol <em>unload/VSD</em> ruang kompresor utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi opsi hemat biaya pada perbandingan TCO Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetel semua regulator di lini produksi ke posisi putar maksimum supaya gerakan terlihat kencang.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan semprotan udara (air blow) yang tidak terkontrol</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti pemakaian nozel terbuka untuk membersihkan serpihan atau mengeringkan benda sebagai penyumbang beban udara terbesar di banyak pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi substitusi hemat energi seperti <em>air knife</em> ber-penguat aliran atau kipas/blower bertekanan rendah.</p>
  <h4>Poin bahasan</h4><p>Konsumsi udara besar pada pipa terbuka tanpa nozel penghemat, pemakaian katup otomatis berjendela waktu singkat, dan substitusi blower listrik [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan berasal dari pengurangan laju aliran ($Q$) dan durasi buka ($t_{\text{open}}$) agar tidak mengalir terus-menerus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang katup solenoid ter-sinkron sensor keberadaan produk (tidak menyemprot saat konveyor kosong) dan ganti pipa terbuka dengan nozel <em>Venturi/air-amplifying</em> [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti pipa terbuka pembersih debu yang menyala terus 1 shift dengan nozel efisiensi tinggi ber-sensor memotong pemakaian udara bertekanan lebih dari separuhnya. Latihan: sebutkan satu alternatif non-pneumatik untuk pengeringan ringan botol pada konveyor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain fluida internal nozel supersonik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar audit cepat efisiensi lini sebelum migrasi ke elektrik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan udara kompresor 7 bar hanya untuk pendinginan panel listrik yang jauh lebih murah memakai kipas biasa.</p>
  </details>
  <details>
  <summary><h3>E. Kapan keborosan pneumatik sudah membenarkan migrasi ke aktuator elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ambang keputusan praktis kapan perbaikan kebocoran cukup vs kapan mengganti teknologi menjadi jauh lebih ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu balik modal (<em>payback period</em>) sederhana dari migrasi satu silinder pneumatik berbeban berat ke aktuator elektrik.</p>
  <h4>Poin bahasan</h4><p>Kriteria migrasi: siklus tinggi, ukuran bore besar (&ge; 63–80 mm), stroke panjang, operasi 2–3 shift, dan tidak terhalang kondisi area ledakan [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Payback} = \frac{\text{CAPEX}_{\text{elec}} - \text{CAPEX}_{\text{pneu}}}{\Delta C_{\text{energi/thn}} + \Delta C_{\text{perawatan/thn}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit terlebih dahulu pada aktuator terbesar dan paling sering bergerak; jangan memprioritaskan migrasi silinder mini yang jarang bekerja [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti silinder ber-bore 100 mm yang bekerja 20 siklus/menit selama 3 shift sering mencapai balik modal dalam 1–2 tahun dari penghematan listrik kompresor saja. Latihan: jelaskan mengapa silinder kecil bore 16 mm yang hanya aktif 5 kali per jam jarang layak dimigrasikan ke motor servo semata demi penghematan listrik.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan finansial lengkap NPV/TCO diperdalam pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi pengantar untuk pembahasan mendalam tiap keluarga penggerak pada Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh silinder pneumatik pabrik harus diganti serentak tanpa mengurutkan prioritas penghematan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Karakteristik Kritis Motor Listrik dan Aktuator Elektromekanis</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kelebihan, keterbatasan, dan variasi utama penggerak listrik (induksi, BLDC/servo, stepper) dari sudut pandang pemilih sistem.</p>
  <details>
  <summary><h3>A. Pilihan utama: motor induksi VFD, servo AC/BLDC, dan motor stepper</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi biaya–kinerja ketiga jenis motor paling umum ketika dibandingkan terhadap silinder fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih varian motor listrik yang paling seimbang antara biaya awal, torsi kecepatan rendah, dan kebutuhan presisi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik motor induksi + VFD (kokoh, ekonomis untuk gerak kontinu), servo (presisi &amp; dinamis tinggi), dan stepper (ekonomis untuk beban ringan/kecepatan rendah) [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan–torsi kerja, kebutuhan umpan balik (<em>open-loop</em> stepper vs <em>closed-loop</em> servo), serta risiko <em>lost steps</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan induksi + VFD untuk konveyor/pompa; servo untuk mesin cepat/presisi/multi-titik dinamis; stepper untuk penentuan posisi berbiaya rendah beban ringan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotong lembaran berkecepatan tinggi membutuhkan akselerasi tajam dan sinkronisasi presisi sehingga memilih servo AC dibanding motor induksi VFD. Latihan: sebutkan satu risiko operasional motor stepper <em>open-loop</em> saat menghadapi beban kejut mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas desain magnet permanen rotor maupun kontrol vektor FOC rinci (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan terhadap pneumatik (Bab 9) dan hidrolik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memasang motor stepper berbiaya murah pada sumbu vertikal berat tanpa proteksi kehilangan langkah.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur transmisi gerak linier elektrik: ball screw, lead screw, belt, dan motor linier</h3></summary>
  <p><strong>Catatan:</strong> Menilai perbedaan efisiensi, kecepatan maksimum, biaya, dan akurasi empat cara mengubah putaran motor menjadi gerak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis transmisi linier elektrik berdasarkan kombinasi kecepatan, gaya, stroke, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Efisiensi &amp; kekakuan <em>ball screw</em>, sifat <em>self-locking</em> <em>lead screw</em>, kecepatan/stroke panjang <em>belt</em>, serta ketiadaan keausan mekanis motor linier [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan tipikal: <em>ball screw</em> (gaya tinggi, presisi tinggi), <em>belt</em> (kecepatan tinggi, stroke &gt; 2 m, presisi sedang), <em>linear motor</em> (sangat cepat &amp; mahal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lingkungan berdebu memiliki penutup/bellow pelindung pada poros <em>ball screw</em> maupun jalur magnet motor linier agar partikel abrasif tidak masuk [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemindah kardus sepanjang 2,5 m berkecepatan 2 m/s memakai aktuator <em>belt</em>, sedangkan mesin press 20 kN langkah 150 mm memakai <em>roller/ball screw</em>. Latihan: mengapa motor linier langsung memerlukan pendinginan ekstra dan penutup besi yang ketat di bengkel gerinda logam?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus umur pakai bantalan lelah $L_{10}$ secara rinci (Buku 45/46).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan mekanisme transmisi pada studi kasus Bab 16A dan 17A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan poros <em>ball screw</em> terbuka tanpa penutup di lingkungan serbuk kayu atau percikan las.</p>
  </details>
  <details>
  <summary><h3>C. Pengkabelan, lemari driver, dan sensitivitas terhadap EMI</h3></summary>
  <p><strong>Catatan:</strong> Mengingat kebutuhan infrastruktur panel kontrol yang sering tidak terlihat dalam katalog harga aktuator elektrik tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan biaya driver, kabel daya berpelindung, resistor rem, dan manajemen gangguan elektromagnetik ke evaluasi proyek.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan satu driver per sumbu servo, kabel berpelindung (<em>shielded</em>), grounding panel yang benar, dan ruang pendingin lemari listrik [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Luas jejak panel listrik (<em>cabinet footprint</em>) bertambah proporsional terhadap jumlah sumbu aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan jalur kabel daya PWM motor dari kabel sinyal sensor analog/encoder; gunakan <em>choke</em> atau filter EMI bila driver berdaya besar dipasang dekat instrumen sensitif [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti 8 silinder pneumatik sederhana menjadi 8 sumbu servo membutuhkan lemari listrik baru yang cukup besar lengkap dengan kipas filter dan suplai daya teratur. Latihan: sebutkan dua masalah yang dapat muncul bila kabel encoder ditarik sejajar tanpa jarak di dalam saluran yang sama dengan kabel daya motor servo.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rancangan skematik pengaman MCC atau standar IEC 60204-1 lengkap.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan aspek infrastruktur pabrik Bab 13 dan biaya TCO Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga batang aktuator elektrik tanpa memasukkan harga servo drive dan lemari kontrolnya.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan diagnosa digital dan pemeliharaan prediktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai tambah data arus, torsi, suhu, dan posisi waktu-nyata yang langsung tersedia dari driver elektrik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan tren arus/torsi motor untuk mendeteksi keausan bantalan atau macet awal sebelum mesin berhenti total.</p>
  <h4>Poin bahasan</h4><p>Telemetri bawaan driver (arus $I_q$, suhu MOSFET/motor, <em>following error</em>) dibandingkan kebutuhan sensor tambahan eksternal pada penggerak fluida [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator peringatan dini: kenaikan arus rata-rata $\Delta I / I_0$ melebihi ambang 15–20% pada siklus gerak yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau tren torsi puncak per siklus; kenaikan bertahap umumnya menandakan gesekan rel linier meningkat atau pelumasan mulai kering [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: servo-press elektrik dapat sekaligus memvalidasi kualitas perakitan lewat kurva gaya–posisi setiap produk tanpa memerlukan sensor sel beban terpisah yang mahal. Latihan: sebutkan dua parameter telemetri driver yang berguna untuk pemeliharaan prediktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur platform analitik cloud IIoT skala pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi faktor pembeda kualitatif dalam matriks keputusan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan data arus dan error bawaan driver lalu memasang sensor pengawas terpisah yang sebenarnya sudah terukur.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan utama motor listrik dibanding penggerak fluida</h3></summary>
  <p><strong>Catatan:</strong> Memberikan penilaian berimbang mengenai kondisi tempat penggerak listrik menjadi tidak praktis atau terlalu mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi batas teknis penggerak listrik pada gaya ekstrem, ruang ledakan, dan paparan air/panas langsung.</p>
  <h4>Poin bahasan</h4><p>Tingginya biaya untuk gaya &gt; 50–100 kN pada ruang sempit, mahalnya sertifikasi motor tahan ledakan (Ex d/Ex e), serta kerentanan elektronik terhadap panas dan pencucian tekanan tinggi [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator batas: kombinasi gaya sangat besar + tahan hentakan stall + harga ketat umumnya kembali menguntungkan hidrolik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memaksakan solusi <em>all-electric</em>, periksa apakah harga paket servo + gearbox besar + sertifikasi Ex masih masuk akal secara finansial [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengaduk tangki bahan pelarut mudah meledak atau mesin press tempa 500 ton umumnya tetap lebih ekonomis dan ringkas memakai pneumatik atau hidrolik. Latihan: sebutkan dua keterbatasan fisik penggerak elektrik dibanding silinder pneumatik pada lini pengisian bahan kimia korosif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motor khusus bawah laut bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Membuka perbandingan seimbang ke Bab 9 (pneumatik) dan Bab 10 (hidrolik).</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi listrik otomatis paling unggul di seluruh kondisi lingkungan industri tanpa pengecualian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Karakteristik Kritis Sistem Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Mengulas keunggulan praktis, batas tekanan, persiapan udara (FRL), dan kelemahan operasional penggerak udara bertekanan.</p>
  <details>
  <summary><h3>A. Kesederhanaan, kebersihan ruang kerja, dan harga komponen awal rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pneumatik tetap menjadi penggerak favorit bagi jutaan mesin pengemasan, makanan, dan perakitan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan kondisi operasional di mana biaya awal dan kemudahan pemasangan pneumatik mengungguli elektrik.</p>
  <h4>Poin bahasan</h4><p>Bobot ringan, ketersediaan cepat komponen standar ISO, bebas risiko tumpahan oli (bila memakai tipe bebas pelumas), dan instalasi selang cepat [S2][S7][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan operasi tipikal pabrik: 4–8 bar (maksimum standar umumnya 10 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pneumatik terutama saat kompresor pabrik sudah tersedia dengan kapasitas cadangan memadai dan proses hanya menuntut gerakan dua posisi berdaya kecil [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan satu silinder pendorong botol baru pada lini yang sudah memiliki jalur udara bertekanan hanya memakan waktu pemasangan singkat dengan biaya perangkat keras sangat rendah. Latihan: sebutkan dua keunggulan kebersihan pneumatik dibanding hidrolik untuk industri farmasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar higienis stainless steel washdown IP69K tingkat material.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan analisis keborosan energi Bab 7 agar evaluasi tetap berimbang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap biaya awal silinder yang murah otomatis berarti biaya total kepemilikan terendah.</p>
  </details>
  <details>
  <summary><h3>B. Persiapan kualitas udara: filter, regulator, lubricator (FRL), dan pengeringan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kegagalan silinder dan katup pneumatik sebagian besar berawal dari udara lembap, kotor, atau berkarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan komponen dasar pengolahan udara yang wajib ada di hulu mesin pneumatik agar umur komponen panjang.</p>
  <h4>Poin bahasan</h4><p>Peran filter partikel &amp; pemisah air, regulator tekanan, pemisah oli/<em>coalescing filter</em>, dan pengering (<em>refrigerant/desiccant dryer</em>) sesuai ISO 8573-1 [S2][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi tekanan melintasi unit FRL dijaga kecil (tipikal $\Delta p \le 0{,}2\text{–}0{,}3$ bar pada laju aliran nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rutin buang kondensat di mangkuk filter; pastikan komponen modern bebas pelumas tidak diberi oli kabut secara sembarangan karena oli justru membilas gemuk pabrik asli [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara lembap dari kompresor tanpa pengering membawa air ke dalam katup solenoid dan menyebabkan spul macet berkarat dalam hitungan bulan. Latihan: sebutkan urutan pemasangan benar antara Filter, Regulator, dan Lubricator dari arah masuk udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan <em>pressure dew point</em> sistem pengering ruang kompresor utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan infrastruktur pabrik pada Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder presisi tanpa filter halus sehingga partikel karat pipa menggores dinding dalam tabung.</p>
  </details>
  <details>
  <summary><h3>C. Kebisingan buangan udara dan paparan kabut oli di area operator</h3></summary>
  <p><strong>Catatan:</strong> Menilai dampak akustik dan kualitas udara ruang kerja akibat pelepasan gas bertekanan tinggi ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih peredam suara (<em>silencer/muffler</em>) dan pipa buang terpusat untuk menjaga kebisingan mesin tetap nyaman.</p>
  <h4>Poin bahasan</h4><p>Kebisingan lonjakan <em>exhaust</em> katup, risiko hambatan balik bila silencer kotor/tersumbat, dan pembuangan terpusat di ruang steril [S2][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang suara nyaman pabrik: jaga kontribusi buangan mesin tidak melampaui batas kebisingan area kerja (umumnya &lt; 80–85 dBA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang <em>silencer</em> pada seluruh port buangan katup dan bersihkan secara berkala; bila mesin memakai pelumas kabut di ruang tertutup, alirkan buangan ke luar ruangan [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah mesin berkecepatan tinggi dengan 20 silinder tanpa peredam suara dapat menghasilkan bising tajam melebihi 90 dBA yang mengganggu pendengaran operator. Latihan: apa akibatnya pada kecepatan balik silinder jika <em>silencer</em> pada port buangan tersumbat debu pekat?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas detail pengukuran kebisingan K3 industri secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aspek keselamatan dan kenyamanan kerja Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih <em>silencer</em> terlalu kecil sehingga menahan aliran buangan dan memperlambat waktu siklus mesin.</p>
  </details>
  <details>
  <summary><h3>D. Batas beban gaya, kompresibilitas, dan keterbatasan posisi tengah</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas fisik alami udara yang membuat pneumatik tidak cocok untuk gaya raksasa maupun gerak presisi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran bore minimum pada tekanan tertentu dan mengenali kapan ukuran silinder menjadi tidak realistis.</p>
  <h4>Poin bahasan</h4><p>Diameter bore besar (&gt; 160–200 mm) membutuhkan volume udara sangat besar dan memperlambat pengisian, ditambah sifat elastis udara [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gaya dorong $F$ pada $p = 6$ bar, bore minimum $D = \sqrt{\frac{4F}{\pi p \eta_f}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila perhitungan menghasilkan diameter bore &gt; 160 mm hanya untuk satu titik kerja, segera pertimbangkan hidrolik atau penggerak mekanis elektrik berdaya lebih kecil [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mendapatkan gaya dorong $50$ kN hanya dengan udara 6 bar ($\eta_f = 0{,}9$), dibutuhkan bore sekitar $D = 343{,}4$ mm yang sangat besar, berat, dan boros udara luar biasa. Latihan: hitung perkiraan bore teoretis untuk gaya $10$ kN pada tekanan 6 bar ($\eta_f = 1{,}0$) (kunci: $145{,}7$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguat tekanan udara (<em>booster</em>) multi-tahap secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas langsung sebelum membahas sistem hidrolik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua silinder pneumatik raksasa sejajar untuk menekan gaya besar padahal satu silinder hidrolik kecil jauh lebih ringkas dan hemat.</p>
  </details>
  <details>
  <summary><h3>E. Keamanan bawaan di area mudah meledak (ATEX/hazardous)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan unik pneumatik yang tidak memicu percikan listrik di zona gas atau debu mudah terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa penggerak pneumatik sering tetap dipilih meski kurang efisien pada industri kimia, pengecatan, dan pertambangan.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan belitan berarus listrik di zona bahaya (bila katup solenoid ditempatkan di zona aman atau bersertifikasi Ex), serta sifat tidak mudah terbakar udara [S2][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep isolasi zona: hanya selang udara dan silinder mekanis (tanpa listrik) yang masuk ke area Zona 1/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh bagian logam di area mudah meledak terhubung <em>grounding</em> agar tidak terjadi pelepasan listrik statis akibat aliran udara kering cepat [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang penyemprotan cat pelarut otomotif memakai aktuator pneumatik dan kontrol logika udara untuk memangkas risiko ledakan akibat percikan listrik. Latihan: mengapa sensor batas magnetik listrik biasa pada bodi silinder tetap harus dipilih tipe bersertifikasi Ex bila dipasang di zona gas mudah meledak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur lengkap klasifikasi zona ledakan ATEX/IECEx.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pembahasan lingkungan kerja ekstrem pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder pneumatik non-percikan namun lalai memakai katup solenoid standar non-Ex tepat di dalam zona uap mudah terbakar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Karakteristik Kritis Sistem Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kekuatan utama hidrolik pada beban berat, tuntutan kualitas oli, risiko kebocoran, dan kebutuhan unit daya HPU.</p>
  <details>
  <summary><h3>A. Densitas gaya tertinggi untuk mesin berat dan pengepresan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hidrolik mendominasi beban mulai puluhan hingga ribuan kilonewton pada ruang silinder kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya input pompa dan ukuran silinder dasar untuk aplikasi beban tinggi.</p>
  <h4>Poin bahasan</h4><p>Tekanan operasi industri 100–350 bar, perbandingan kekakuan fluida, serta hubungan tekanan–aliran–daya pompa [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya poros pompa: $P_{\text{pump}} = \frac{p \cdot Q}{\eta_{\text{pump}}}$ (dengan $p$ dalam Pa, $Q$ dalam m³/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan efisiensi total pompa (~0,80–0,90) dan pilih ukuran motor listrik sedikit di atas daya puncak kontinyu yang dibutuhkan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa berkapasitas $Q = 30$ L/menit ($5 \times 10^{-4}\text{ m}^3$/s) pada tekanan $p = 180$ bar dan efisiensi $\eta = 0{,}85$ membutuhkan daya penggerak motor $P_{\text{pump}} = 10{,}59$ kW. Latihan: berapa daya motor hidrolik bila tekanan diturunkan menjadi 90 bar pada aliran sama (kunci: $5{,}29$ kW)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus ukuran tangki oli dan pipa hisap secara rinci (tetap di Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung servo-press elektrik pada Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka aliran tanpa memeriksa rugi tekanan melintasi katup pengarah dan filter balik.</p>
  </details>
  <details>
  <summary><h3>B. Kebersihan oli, filtrasi, dan keausan komponen presisi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa lebih dari separuh kegagalan dini hidrolik dipicu oleh kontaminasi partikel atau air di dalam oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami makna praktis kode kebersihan oli (ISO 4406) dan jadwal perawatan filter dasar.</p>
  <h4>Poin bahasan</h4><p>Partikel abrasif mikro, kontaminasi air/emulsi, filtrasi sisi balik vs tekanan tinggi, dan biaya penggantian oli berkala [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka kode ISO 4406 (contoh: 18/16/13) mewakili batas jumlah partikel berukuran &gt; 4, &gt; 6, dan &gt; 14 $\mu$m per mL oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan biaya rutin penggantian filter, uji sampel oli, dan pengelolaan limbah oli bekas dalam komponen OPEX pada analisis TCO Bab 15 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup proporsional ber-celah spul beberapa mikrometer akan cepat macet jika hanya dilindungi filter kasa kasar 100 $\mu$m alih-alih filter halus 5–10 $\mu$m. Latihan: sebutkan satu dampak masuknya air kondensasi ke dalam oli hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sirkuit <em>kidney-loop</em> filtrasi khusus.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan aspek kemudahan perawatan pabrik pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan oli baru dari drum terbuka menggunakan corong berdebu ke dalam tangki hidrolik.</p>
  </details>
  <details>
  <summary><h3>C. Risiko kebocoran oli, kontaminasi produk, dan bahaya kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Menilai batasan lingkungan hidrolik di industri pangan, farmasi, ruang bersih elektronik, dan area bertemperatur tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan risiko kebocoran oli langsung mendiskualifikasi hidrolik konvensional dari lini produksi.</p>
  <h4>Poin bahasan</h4><p>Kebocoran sambungan/seal batang, bahaya tergelincir lantai, bahaya semburan halus bertekanan (<em>pinhole injection</em>), dan opsi oli tahan api (HFC/HFD) [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Oli mineral standar memiliki titik nyala (<em>flash point</em>) sekitar $180\text{–}220^\circ$C — berisiko terbakar bila menyembur ke permukaan baja panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di dekat tungku atau las, wajib gunakan cairan hidrolik tahan api (<em>fire-resistant fluid</em>) beserta seal yang kompatibel, atau beralih ke penggerak elektrik [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pengemasan makanan siap saji menolak silinder hidrolik di atas area produk terbuka karena setetes kebocoran oli dapat memicu penarikan seluruh batch produksi. Latihan: sebutkan bahaya cedera kulit serius akibat mencoba menutup kebocoran selang hidrolik 200 bar dengan jari.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas standar sertifikasi oli <em>food-grade</em> H1 secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pembahasan keselamatan operasional Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selang oli lama yang mulai retak dekat permukaan bersuhu tinggi tanpa jadwal penggantian preventif.</p>
  </details>
  <details>
  <summary><h3>D. Unit daya terpusat (HPU), kebisingan, dan ruang lantai</h3></summary>
  <p><strong>Catatan:</strong> Mengingat jejak fisik, bunyi pompa, dan pekerjaan perpipaan yang menyertai sistem hidrolik dibanding aktuator elektrik modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan kebutuhan ruang HPU, peredam getaran, dan jalur pipa balik dalam evaluasi tata letak mesin.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan tangki oli bervolume 3–5× laju aliran pompa per menit (L/min), tingkat kebisingan 70–85 dBA, dan kesulitan memindahkan mesin setelah pipa terpasang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas tangki konvensional: $V_{\text{tank}} \approx (3\text{–}5) \times Q_{\text{pump}}$ (dalam liter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila mesin hanya butuh satu silinder gaya besar di lokasi terpencil tanpa HPU eksisting, bandingkan hidrolik konvensional terhadap unit elektro-hidrolik kompak (EHA) Bab 11A [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 30 L/menit umumnya disertai tangki oli 90–150 L yang memakan ruang lantai signifikan dan memerlukan <em>bund/spill tray</em> penampung tumpahan. Latihan: sebutkan dua keuntungan memisahkan ruang HPU dari area operator mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perancangan struktur meja/rangka dudukan HPU.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi infrastruktur pabrik pada Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas bak penampung tumpahan oli (<em>containment</em>) saat merencanakan ruang pemasangan unit hidrolik baru.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan kontrol presisi hidrolik proporsional versus biayanya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan hidrolik servo/proporsional secara realistis terhadap servo elektrik pada kelas gaya menengah–tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali titik persilangan biaya antara sistem hidrolik proporsional dan aktuator servo elektrik ber-gaya besar.</p>
  <h4>Poin bahasan</h4><p>Katup proporsional/servo, sensor LVDT, kebutuhan kebersihan oli sangat ketat, dan efisiensi beban parsial yang tetap lebih rendah dari elektrik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva biaya silang: di bawah ~20–50 kN, servo elektrik sering lebih murah secara total; di atas ~100–200 kN, hidrolik proporsional kembali unggul biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan paket lengkap siap kendali (bukan hanya silinder): sertakan HPU, katup proporsional, filter presisi, kartu kendali, dan sensor posisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulator gerak pesawat atau mesin uji kelelahan material 250 kN frekuensi tinggi masih mengandalkan hidrolik servo karena kapasitas gaya–kecepatannya sulit ditandingi elektrik pada ruang kompak. Latihan: sebutkan dua biaya tambahan ketika menaikkan sistem hidrolik ON/OFF menjadi hidrolik servo.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sirkuit loop tertutup katup servo dua tahap (<em>flapper-nozzle</em>).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka bahasan penggerak hibrida pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup proporsional hidrolik mudah disetel tanpa memperhatikan kualitas filtrasi oli ultra-halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penggerak Hibrida: Elektro-Hidrolik (EHA) dan Elektro-Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Membahas penggabungan kelebihan efisiensi/kontrol motor listrik dengan densitas gaya atau kesederhanaan fluida dalam satu unit.</p>
  <details>
  <summary><h3>A. Aktuator Elektro-Hidrostatik (EHA): konsep dan arsitektur tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sistem hidrolik tanpa katup pelambatan yang mengendalikan posisi dan gaya silinder langsung dari putaran motor servo pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa EHA jauh lebih hemat energi daripada sistem hidrolik konvensional ber-katup pelepas.</p>
  <h4>Poin bahasan</h4><p>Kombinasi motor servo + pompa dua arah + silinder + akumulator mini dalam satu modul tertutup tanpa pipa panjang ke HPU [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip daya sesuai permintaan (<em>power-on-demand</em>): saat silinder diam, motor berhenti sehingga hampir tidak ada energi terbuang menjadi panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih EHA bila aplikasi membutuhkan gaya besar khas hidrolik (&gt; 50–100 kN) tetapi tidak tersedia ruang HPU atau menuntut efisiensi tinggi dan bebas pipa panjang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres pelat dan penggerak permukaan kendali pesawat modern memakai EHA untuk membuang tangki oli besar serta menekan panas buangan selama fase tunggu. Latihan: sebutkan dua komponen sistem hidrolik konvensional yang dihilangkan pada arsitektur EHA.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan kompensasi perbedaan volume batang piston asimetris.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi alternatif penting pada studi kasus mesin press Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan EHA memiliki biaya awal semurah silinder hidrolik ON/OFF biasa tanpa menghitung motor servo dan pompanya.</p>
  </details>
  <details>
  <summary><h3>B. Sistem hidrolik berpenggerak inverter (Variable Speed Pump Drive)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalan tengah ekonomis untuk meningkatkan efisiensi unit hidrolik multi-sumbu yang sudah ada di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi keuntungan pemasangan VFD/servo pada pompa hidrolik pada mesin dengan fase tunggu panjang.</p>
  <h4>Poin bahasan</h4><p>Penyesuaian putaran pompa mengikuti kebutuhan tekanan–aliran aktual (bukan memutar konstan 1.500 RPM) sehingga panas oli dan kebisingan turun tajam [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum afinitas/daya pompa: daya listrik berkurang proporsional terhadap penurunan kecepatan saat beban tekanan tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocok untuk retrofit mesin cetak injeksi plastik atau mesin press lama yang sebagian besar waktunya berada pada fase pendinginan/tunggu [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin cetak injeksi hidrolik yang memodifikasi motor pompa putaran tetap menjadi pompa servo-inverter dapat memangkas konsumsi listrik idle serta menurunkan kebisingan ruang kerja. Latihan: kapan sistem pompa inverter kurang efektif dibanding hidrolik biasa?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tuning kurva PID tekanan–aliran internal controller pompa servo.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi penghematan energi Bab 6F.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan RPM pompa tetap jauh di bawah kecepatan minimum pelumasan bantalan pabrikan sehingga pompa cepat aus.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi elektro-pneumatik proporsional untuk kontrol gaya</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan regulator tekanan proporsional elektronik untuk mengendalikan gaya tekan silinder pneumatik secara dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan regulator proporsional pada aplikasi pemolesan ringan, penegangan web, dan penjepitan benda rapuh.</p>
  <h4>Poin bahasan</h4><p>Pengaturan tekanan keluaran analog/fieldbus (0–10 V / 4–20 mA) dengan loop tekanan internal tertutup [S2][S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya keluaran terkendali: $F_{\text{target}} \approx p_{\text{cmd}} \cdot A_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan solusi ini bila beban membutuhkan gaya tekan berubah-ubah dengan kepatuhan elastis alami tetapi toleransi posisinya longgar (misalnya menekan gulungan kertas) [S8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan pemoles kaca memakai regulator elektro-pneumatik agar tekanan tekan tetap konstan 25 N meskipun permukaan sedikit bergelombang, sekaligus lebih murah dari sensor F/T 6-sumbu penuh. Latihan: sebutkan satu keunggulan alami udara bertekanan dibanding motor servo saat menjaga gaya tekan kontak permukaan kasar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma servo-pneumatik pengontrol posisi akurat milimeter.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan gripper adaptif Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengaturan tekanan proporsional otomatis menjamin akurasi posisi langkah silinder tetap ketat.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi penggerak udara–oli (air-over-oil / hydropneumatic)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kecepatan dan ketersediaan udara bertekanan pabrik dengan gaya dorong tinggi serta kestabilan gerak oli lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan silinder hidropneumatik tepat dipakai pada mesin press ringan/sedang berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Prinsip intensifier/penguat tekanan udara ke oli dalam satu unit kompak: langkah cepat memakai udara, langkah tekan akhir memakai oli bertekanan tinggi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penguatan tekanan sesuai rasio luas piston udara terhadap luas batang pendorong oli: $p_{\text{oli}} = p_{\text{udara}} \cdot \frac{A_{\text{udara}}}{A_{\text{pendorong}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ideal untuk mesin pelubang/<em>clinching</em> cepat ber-stroke pendek yang hanya butuh gaya besar pada 5–15 mm terakhir langkah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder hidropneumatik ber-rasio penguatan 30:1 mengubah suplai udara pabrik 6 bar menjadi tekanan oli lokal 180 bar tepat saat ujung cetakan menyentuh pelat. Latihan: sebutkan satu kekurangan unit hidropneumatik dibandingkan press hidrolik murni untuk stroke tekan panjang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail rancangan katup pergantian fase internal silinder intensifier.</p>
  <h4>Keterkaitan</h4><p>Menjadi kandidat ketiga dalam perbandingan mesin press Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memakai unit hidropneumatik pada aplikasi gaya tekan tinggi sepanjang keseluruhan langkah 300 mm.</p>
  </details>
  <details>
  <summary><h3>E. Matriks perbandingan: hibrida versus murni elektrik/hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum posisi strategis tiga varian hibrida agar tidak salah dipilih karena alasan tren semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah kompleksitas tambahan penggerak hibrida sepadan dengan penghematan energi, ruang, atau biaya yang diperoleh.</p>
  <h4>Poin bahasan</h4><p>Trade-off antara biaya komponen, ketersediaan teknisi perawatan, ketersediaan suku cadang lokal, serta efisiensi siklus [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan: pilih hibrida hanya bila teknologi murni (elektrik, pneumatik, hidrolik) menemui kebuntuan teknis atau biaya yang jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesiapan tim pemeliharaan pabrik: sistem hibrida unik menuntut pemahaman lintas disiplin (mekanik fluida sekaligus elektronika daya) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk satu mesin press 100 kN di bengkel yang belum memiliki teknisi hidrolik penuh, EHA bisa menjadi pilihan bersih dan efisien dibanding membangun HPU besar. Latihan: sebutkan satu alasan mengapa penggerak murni tetap lebih aman dipilih bila ketersediaan suku cadang darurat menjadi prioritas tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem aktuasi mikro hibrida elektrostatik/piezo.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka evaluasi lingkungan ekstrem Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih arsitektur hibrida rumit padahal silinder hidrolik atau motor servo standar sudah memenuhi seluruh spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Lingkungan Kerja Ekstrem: Basah, Panas, Korosif, dan Area Ledakan</h2></summary>
<p><strong>Catatan:</strong> Menguji kelayakan masing-masing teknologi terhadap paparan air bertekanan, panas tinggi, zat kimia, debu abrasif, dan atmosfer eksplosif.</p>
  <details>
  <summary><h3>A. Lingkungan basah, pencucian tekanan tinggi (washdown), dan kode IP</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kerentanan korosi dan kebocoran air pada motor listrik beserta konektornya versus silinder fluida baja tahan karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode proteksi IP65/IP67/IP69K dan menentukan perlindungan tambahan yang wajib pada lini makanan/minuman.</p>
  <h4>Poin bahasan</h4><p>Ketahanan semprotan air panas bertekanan (IP69K), bahaya kondensasi di dalam rumah motor, serta pilihan material stainless steel 304/316 [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode IP: digit pertama (debu, 6 = kedap debu), digit kedua (air, 7 = rendam sementara, 9K = semprotan tekanan/suhu tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk zona pencucian kimia harian, jauhkan panel driver ke ruang kering; gunakan motor washdown stainless IP69K atau silinder pneumatik stainless ber-seal tahan bahan pembersih [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor servo standar IP54 yang terpasang tepat di jalur cuci botol air mineral akan mengalami korsleting konektor encoder dalam hitungan minggu. Latihan: sebutkan perbedaan praktis antara peringkat IP67 dan IP69K.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar pengujian laboratorium IEC 60529 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan lingkungan di matriks keputusan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek rating IP bodi motor tetapi melupakan rating IP konektor kabel daya dan encoder.</p>
  </details>
  <details>
  <summary><h3>B. Lingkungan debu abrasif, serbuk kayu, dan percikan las</h3></summary>
  <p><strong>Catatan:</strong> Menilai risiko keausan cepat pada poros ulir, seal batang piston, serta kipas pendingin motor listrik akibat partikel keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang proteksi mekanis dasar (bellow, wiper seal, penutup logam) sesuai jenis kontaminan pabrik.</p>
  <h4>Poin bahasan</h4><p>Bahaya serbuk gerinda menempel pada magnet motor, kerentanan <em>ball screw</em> terbuka terhadap debu abrasif, dan peran <em>heavy-duty wiper seal</em> pada silinder [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi proteksi bertingkat: eliminasi jalur masuk debu + pemilihan pendinginan tanpa kipas (<em>IC410</em>) bila ruang sangat berdebu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di area pengelasan dan pengecoran, gunakan silinder hidrolik/pneumatik dengan pelindung batang tahan panas atau bungkus <em>ball screw</em> memakai bellow tahan percikan api [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk semen yang masuk ke poros <em>ball screw</em> tanpa penutup bekerja seperti pasta gerinda yang menghancurkan gotri dalam waktu singkat. Latihan: mengapa kipas pendingin motor biasa cepat tersumbat di pabrik penggergajian kayu?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem penyedot debu industri (<em>dust collector</em>).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan perawatan preventif Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Memasang bellow karet tipis di dekat percikan api gerinda hingga terbakar dan menyisakan lubang masuk debu.</p>
  </details>
  <details>
  <summary><h3>C. Area berbahaya mudah meledak (gas/debu eksplosif)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak langsung regulasi zona ledakan terhadap lonjakan harga motor listrik tahan ledakan dibandingkan kesederhanaan pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan opsi kepatuhan area ledakan (Ex d <em>flameproof</em>, Ex e, atau isolasi mekanis pneumatik/hidrolik).</p>
  <h4>Poin bahasan</h4><p>Klasifikasi singkat Zona 0/1/2 (gas) dan 20/21/22 (debu), kebutuhan menghindari sumber percikan listrik dan permukaan terlalu panas [S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan biaya: motor listrik bersertifikasi Ex sering kali 2–4× lebih mahal dibanding motor standar seukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan unit daya (HPU, driver, atau katup solenoid) di luar zona bahaya bila tata letak memungkinkan; alirkan hanya selang fluida dan aktuator mekanis ter-grounding ke dalam zona [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pabrik pengolahan pelarut kimia, menempatkan panel kontrol dan HPU di ruang bertekanan positif (<em>safe area</em>) serta hanya membawa silinder hidrolik/pneumatik ke ruang produksi memangkas biaya sertifikasi secara besar. Latihan: mengapa suhu permukaan luar motor juga dibatasi (kelas T1–T6) di area ledakan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian rekayasa keselamatan ATEX/IECEx berlisensi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keunggulan keamanan intrinsik pneumatik dari Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sensor magnetik standar pada silinder pneumatik di zona gas mudah terbakar tanpa sertifikasi penghalang energi (<em>intrinsic safety barrier</em>).</p>
  </details>
  <details>
  <summary><h3>D. Paparan bahan kimia korosif dan uap asam/basa</h3></summary>
  <p><strong>Catatan:</strong> Memilih kompatibilitas material bodi, batang, selang, dan elastomer seal agar tidak cepat rapuh atau berkarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan material dan seal yang aman terhadap uap asam, basa, atau pelarut organik ringan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ketahanan aluminium anodisasi vs baja tahan karat 316L; kecocokan elastomer NBR, EPDM, dan FKM (Viton) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kecocokan: selalu verifikasi tabel kompatibilitas kimia pabrikan untuk cairan pembersih maupun uap proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila lingkungan sangat korosif (pabrik pupuk/elektroplating), lindungi kotak sambungan listrik dengan resin/kandang fiberglass dan gunakan komponen fluida berlapis anti-korosi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap pelarut keton dapat membuat seal NBR standar mengembang dan macet, sehingga perlu diganti seal kompatibel seperti EPDM atau PTFE sesuai rekomendasi kimia. Latihan: mengapa aluminium anodisasi standar sering terkelupas saat terkena pencucian alkali kuat (caustic)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel korosi metalurgi lengkap seluruh senyawa industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar periksa spesifikasi Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tahan karat pada tabung luar silinder namun melupakan baut pengikat dan fitting selang dari baja karbon biasa.</p>
  </details>
  <details>
  <summary><h3>E. Getaran tinggi, guncangan mekanis, dan lingkungan mobile</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan daya tahan mekanis ketiga penggerak saat dipasang di kendaraan bergerak, mesin pres tempa, atau alat penghancur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengantisipasi kerusakan konektor listrik, bantalan ulir, dan kelonggaran fitting akibat getaran kontinu.</p>
  <h4>Poin bahasan</h4><p>Keunggulan redaman alami dan kekokohan silinder hidrolik di alat berat mobile vs risiko <em>false brinelling</em> pada gotri <em>ball screw</em> diam bergetar [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga titik rawan getaran: konektor encoder listrik, fitting selang kaku tanpa peredam, dan dudukan poros ulir presisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin bergetar berat, gunakan pengkabelan fleksibel berpengunci sekrup, dudukan anti-getar untuk driver, dan selang hidrolik fleksibel pada titik transisi rangka [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pemadat aspal dan lengan ekskavator mengandalkan hidrolik karena getaran dan benturan batu berulang cepat merusak encoder optik presisi serta gotri ulir elektrik. Latihan: sebutkan satu cara mencegah retak lelah pada pipa baja hidrolik di rangka mesin yang bergetar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung spektrum kelelahan getaran acak PSD (milik analisis struktur).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka pembahasan utilitas pabrik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang lemari driver elektronik langsung menempel pada rangka besi mesin press yang memukul ratusan kali per menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Utilitas Pabrik, Infrastruktur Pendukung, dan Kemudahan Perawatan</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi kesiapan fasilitas eksisting (listrik, kompresor, oli), keterampilan teknisi, dan ketersediaan suku cadang lokal.</p>
  <details>
  <summary><h3>A. Pengaruh utilitas eksisting pabrik terhadap biaya awal proyek</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pabrik yang sudah memiliki jaringan kompresor besar sering memilih pneumatik untuk perluasan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan biaya marjinal (menambah 1 aktuator ke utilitas ada) dari biaya pembangunan utilitas baru dari nol.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan panel listrik 3-fasa, jaringan header udara bertekanan, dan kapasitas cadangan kompresor/HPU [S2][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya infrastruktur tersembunyi: $\text{CAPEX}_{\text{total}} = \text{Harga Aktuator} + \text{Biaya Utilitas Baru} + \text{Instalasi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ekspansi hanya butuh 1–2 silinder kecil dan kompresor sudah tersedia, sambungkan ke jaringan eksisting; bila proyek berupa lini pabrik baru, pertimbangkan menghindari pembangunan kompresor raksasa jika memungkinkan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengemas portabel untuk usaha kecil sering lebih mudah dibuat <em>all-electric</em> karena cukup colok listrik 220 V tanpa harus membeli kompresor udara terpisah dan bising. Latihan: sebutkan dua biaya tersembunyi saat menambahkan unit HPU besar ke bengkel tanpa sistem pendinginan ruang memadai.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan gardu listrik tegangan menengah pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi input krusial analisis CAPEX Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Membangun sistem udara bertekanan penuh hanya untuk menggerakkan dua buah klem ringan di gudang.</p>
  </details>
  <details>
  <summary><h3>B. Keterampilan teknisi lokal, MTTR, dan ketersediaan suku cadang</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa teknologi paling canggih tetap bisa merugikan bila waktu henti produksi (<em>downtime</em>) panjang akibat teknisi tidak siap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasukkan faktor <em>Mean Time To Repair</em> (MTTR) dan kemudahan diagnosis kesalahan ke keputusan pemilihan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan waktu pelatihan &amp; diagnosis: silinder pneumatik sederhana vs pemecahan kode kesalahan servo drive vs deteksi masalah tekanan hidrolik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerugian waktu henti: $C_{\text{downtime}} = \text{MTTR} \times \text{Biaya produksi hilang per jam}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selaraskan pilihan penggerak dengan kompetensi tim pemeliharaan setempat; standar-isasikan merek dan seri komponen agar stok suku cadang tetap ramping [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kerusakan silinder pneumatik standar ISO dapat diganti dalam 30 menit memakai stok lokal, sedangkan kerusakan motor servo khusus tanpa unit cadangan bisa menghentikan lini berhari-hari. Latihan: sebutkan satu cara menekan MTTR untuk sistem penggerak elektrik di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perangkat lunak CMMS manajemen perawatan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke komponen biaya perawatan TCO Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi eksotis ber-vendor tunggal yang suku cadangnya harus diimpor berminggu-minggu.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan tata letak pipa, selang, kabel, dan portabilitas mesin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemudahan memodifikasi atau memindahkan posisi mesin di lantai produksi antar ketiga teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai fleksibilitas tata letak modul mesin pada lini produksi yang sering disusun ulang (<em>reconfigurable</em>).</p>
  <h4>Poin bahasan</h4><p>Kelebihan kabel listrik modular yang mudah dipindahkan dibanding jaringan pipa baja hidrolik kaku atau pipa udara induk bertekanan [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria fleksibilitas: waktu instalasi ulang saat mesin digeser ke area lini lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konektor cepat (<em>quick-disconnect</em>) pada kabel daya dan saluran udara bila mesin dirancang untuk sering dibongkar pasang saat pergantian produk [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun perakitan modular beroda lebih praktis memakai aktuator elektrik 24 V/220 V karena hanya perlu mencolok satu kabel daya saat berpindah posisi. Latihan: sebutkan risiko kebocoran bila sambungan cepat hidrolik terlalu sering dibongkar-pasang di lantai berdebu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak kabel ducting pabrik skala gedung.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar periksa proyek Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa hidrolik baja permanen melewati jalur utama forklift sehingga menyulitkan pemeliharaan dan modifikasi lini.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan jangka panjang, kebisingan, dan ergonomi ruang kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak harian suara pompa, desisan buangan udara, dan bau oli terhadap kenyamanan operator sekitar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun perbandingan kualitatif ergonomi lingkungan kerja di antara ketiga penggerak.</p>
  <h4>Poin bahasan</h4><p>Tingkat kebisingan tipikal (elektrik paling senyap ~40–60 dBA, pneumatik ber-silencer ~65–80 dBA, hidrolik HPU ~70–85 dBA) serta kebersihan lantai [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak tidak langsung: kelelahan operator, kemudahan komunikasi lisan, dan beban pembersihan lantai harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk stasiun kerja manual yang selalu didampingi operator dalam jarak dekat, beri bobot lebih tinggi pada penggerak elektrik yang tenang dan bersih [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti mesin keling pneumatik berbunyi keras di samping operator dengan servo-press elektrik secara nyata menurunkan kebisingan stasiun kerja dan meningkatkan kenyamanan shift malam. Latihan: mengapa bau uap oli hidrolik panas tetap tidak disukai pada bengkel presisi ber-AC?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas standar batas ambang paparan bising hukum K3 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan aspek keselamatan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keluhan kebisingan dan panas buangan sampai mesin selesai terpasang di dekat meja kerja operator.</p>
  </details>
  <details>
  <summary><h3>E. Dampak limbah dan keberlanjutan (sustainability) lintas teknologi</h3></summary>
  <p><strong>Catatan:</strong> Menimbang jejak emisi karbon tidak langsung dari pemborosan energi listrik serta kewajiban pengelolaan limbah oli bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum faktor lingkungan dari pemakaian energi kontinu, kebocoran oli tanah, dan limbah filter.</p>
  <h4>Poin bahasan</h4><p>Rugi energi listrik pneumatik sebagai pendorong jejak karbon operasi, serta kewajiban pembuangan limbah B3 oli hidrolik bekas dan kain majun berminyak [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi emisi karbon tahunan: $\text{CO}_2 = E_{\text{tahunan}}\text{ (kWh)} \times EF_{\text{grid}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat perusahaan memiliki target efisiensi energi atau sertifikasi ISO 14001/50001, prioritaskan evaluasi elektrik dan perbaikan keborosan pneumatik Bab 7 [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengurangan kebocoran udara dan migrasi press besar ke EHA sekaligus menekan tagihan listrik dan menurunkan emisi karbon tidak langsung pabrik. Latihan: sebutkan satu jenis limbah B3 utama dari perawatan sistem hidrolik yang tidak ada pada penggerak elektrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis daur hidup (LCA) penuh pembuatan magnet tanah jarang motor listrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka perbandingan keselamatan operasional Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem fluida selalu ramah lingkungan hanya karena tidak memakai baterai atau elektronik daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aspek Keselamatan Operasional Lintas Teknologi Penggerak</h2></summary>
<p><strong>Catatan:</strong> Membandingkan perilaku penggerak saat listrik padam, risiko energi tersimpan, dan mekanisme henti aman tanpa mengulang regulasi K3 rinci.</p>
  <details>
  <summary><h3>A. Perilaku fail-safe saat listrik padam atau selang putus</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah beban akan jatuh, melesat keluar, atau terkunci diam ketika sumber energi utama tiba-tiba hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pengaman penahan beban vertikal yang wajib ada pada masing-masing teknologi penggerak.</p>
  <h4>Poin bahasan</h4><p>Rem mekanis <em>spring-applied</em> (normal tertutup) pada motor listrik vertikal, <em>pilot-operated check valve</em> pada hidrolik, serta bahaya kehilangan tekanan tiba-tiba pada pneumatik [S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip utama: kegagalan daya harus membawa mesin ke kondisi energi minimum aman (<em>safe state</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengandalkan katup solenoid penahan semata untuk beban gantung di atas manusia; pasang pengunci mekanis atau rem <em>spring-applied</em> [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumbu Z beban 50 kg pada mesin elektrik tanpa rem mekanis akan jatuh menghantam meja saat MCB putus; sementara silinder hidrolik ber-katup penahan beban akan tetap terkunci di posisi aman. Latihan: apa yang terjadi pada klem pneumatik tanpa pengunci <em>toggle</em> saat selang suplai utama terlepas?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian keselamatan fungsional penuh ISO 13849-1 (PL/SIL).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan desain clamp vertikal pada Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rem penahan motor listrik sebagai rem pengereman darurat berkecepatan tinggi yang mempercepat keausan kampas.</p>
  </details>
  <details>
  <summary><h3>B. Energi tersimpan (stored energy) dan prosedur pelepasan aman (LOTO)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti bahaya tersembunyi setelah sakelar utama dimatikan akibat sisa tekanan udara, akumulator hidrolik, atau kapasitor bus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan titik energi tersimpan yang wajib dikosongkan sebelum teknisi memperbaiki masing-masing jenis penggerak.</p>
  <h4>Poin bahasan</h4><p>Sisa tekanan tabung/selang udara (ISO 4414), tekanan akumulator oli (ISO 4413), tegangan sisa kapasitor inverter, dan beban gravitasi menggantung [S4][S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur isolasi: putus suplai → kunci (LOTO) → buang sisa tekanan/muatan (<em>dump valve/bleed-down</em>) → verifikasi nol energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan katup <em>soft-start / dump valve</em> pneumatik dan katup buang akumulator hidrolik sejak tahap skematik awal agar teknisi mudah mengosongkan tekanan [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski listrik panel sudah mati, silinder pneumatik dapat tiba-tiba bergerak melesat bila sensor tersenggol saat sisa udara 6 bar masih terperangkap di dalam tabung. Latihan: sebutkan dua bentuk energi tersimpan yang wajib diwaspadai setelah mesin press hidrolik dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan buku pedoman LOTO seluruh fasilitas pabrik.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan aspek keandalan dan keamanan perawatan Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Memasang penutup pengaman tanpa memberi katup pembuang tekanan yang mudah diakses operator.</p>
  </details>
  <details>
  <summary><h3>C. Risiko mekanis khusus: semburan oli, gerakan cepat, dan sengatan listrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bahaya fisik unik tiap teknologi agar tindakan pencegahan sesuai dengan jenis risikonya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan masing-masing keluarga penggerak terhadap potensi bahaya spesifik dan alat pelindung rekayasanya.</p>
  <h4>Poin bahasan</h4><p>Cedera injeksi oli bertekanan tinggi (&gt; 100 bar), bahaya hantaman gerak cepat pneumatik tanpa <em>slow-start</em>, serta bahaya tegangan tinggi bus DC elektrik [S4][S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tekanan semburan berbahaya: bahkan kebocoran jarum pada 100–200 bar mampu menembus kulit dan sarung tangan kerja biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selubung pelindung selang hidrolik di dekat area operator, pasang <em>soft-start valve</em> pneumatik agar silinder tidak menghentak saat udara pertama masuk, dan beri penutup jari-aman (IP2X) pada terminal bus DC [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat daya udara dinyalakan ulang pagi hari, katup <em>soft-start</em> menaikkan tekanan bertahap sehingga silinder yang posisinya tidak di ujung pulang kembali perlahan tanpa menjepit tangan teknisi. Latihan: mengapa papan karton lebih aman digunakan dibanding tangan telanjang untuk memeriksa lokasi kebocoran selang hidrolik halus?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar tegangan keselamatan listrik IEC 61140 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi keamanan di matriks Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan terminal tegangan tinggi servo drive terbuka di dalam panel yang sering dibuka untuk menekan tombol reset.</p>
  </details>
  <details>
  <summary><h3>D. Penghentian aman (STO) dan batasan gaya pada zona kolaboratif</h3></summary>
  <p><strong>Catatan:</strong> Menilai kemudahan mengintegrasikan fungsi berhenti aman elektronik seperti <em>Safe Torque Off</em> (STO) pada penggerak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kemudahan pengamanan elektronik STO pada servo terhadap pemutusan suplai udara/oli lewat katup keselamatan ganda.</p>
  <h4>Poin bahasan</h4><p>Fitur bawaan STO pada VFD/servo drive (tanpa memutus kontaktor daya besar) vs katup buang ganda termonitor pada pneumatik/hidrolik [S4][S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>STO memutus suplai pulsa switching ke transistor daya sehingga motor tidak lagi dapat membangkitkan torsi aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin kolaboratif ringan, penggerak elektrik ber-pembatas torsi dan STO terintegrasi biasanya paling mudah memenuhi persyaratan kecepatan respons berhenti aman [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan STO, driver servo tetap menyala untuk membaca encoder posisi saat pintu pengaman dibuka, sehingga mesin langsung siap melanjutkan kerja begitu pintu ditutup kembali tanpa <em>homing</em> ulang. Latihan: sebutkan mengapa STO saja tidak cukup untuk mengamankan beban vertikal tanpa rem mekanis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan <em>Performance Level</em> (PLd/PLe) rinci.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan pengamanan pada studi kasus press Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menekan tombol berhenti lunak di layar HMI memiliki keandalan yang sama dengan rangkaian STO atau E-stop perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan profil keselamatan ketiga teknologi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan gambaran cepat risiko utama dan strategi mitigasi standar untuk mendampingi matriks pemilihan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum satu risiko keselamatan utama beserta mitigasinya untuk masing-masing teknologi penggerak.</p>
  <h4>Poin bahasan</h4><p>Perbandingan terpadu: bahaya listrik/inersia (elektrik), gerakan mengejut/energi sisa udara/kebisingan (pneumatik), dan injeksi/kebakaran oli/gaya besar (hidrolik) [S4][S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor keselamatan tidak bersifat mutlak melainkan bergantung pada kualitas rancangan mitigasi tiap aplikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan penilaian risiko formal sebelum memilih penggerak final pada mesin yang berinteraksi langsung dengan operator manusia [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketiga teknologi dapat dirancang aman apabila standar mitigasinya dipenuhi—elektrik dengan STO+rem, pneumatik dengan <em>soft-start+dump valve</em>, dan hidrolik dengan pelindung selang+kunci mekanis. Latihan: pilih satu risiko paling dominan untuk mesin press hidrolik 200 ton dan satu mitigasinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen penilaian risiko mesin resmi ISO 12100.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan langsung masuk ke analisis finansial TCO pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menilai satu teknologi otomatis 100% aman tanpa merancang pengaman energi sisa dan batas gerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Total Cost of Ownership (TCO) Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Mengubah perbandingan teknis menjadi keputusan bisnis menyeluruh dengan menggabungkan investasi awal, energi, perawatan, dan waktu henti.</p>
  <details>
  <summary><h3>A. Struktur komponen TCO: CAPEX versus OPEX selama 5 tahun</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan umum memilih penggerak hanya dari harga beli katalog termurah tanpa melihat biaya kepemilikan bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah total biaya kepemilikan satu sistem penggerak ke dalam pos CAPEX, energi, perawatan, dan waktu henti.</p>
  <h4>Poin bahasan</h4><p>Pos CAPEX (aktuator, driver/katup, infrastruktur, instalasi) dan pos OPEX (listrik, udara bocor, oli/filter, suku cadang, <em>downtime</em>) [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TCO}_N = \text{CAPEX} + \sum_{t=1}^{N} (C_{\text{energi}, t} + C_{\text{maint}, t} + C_{\text{downtime}, t})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan batas sistem setara: bila membandingkan servo elektrik lengkap dengan driver, sertakan pula katup, regulator, selang, dan porsi beban kompresor pada sisi pneumatik [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder pneumatik besar tampak jauh lebih murah di awal (CAPEX Rp 35 juta dibanding elektrik Rp 95 juta), namun bila biaya listrik+bocornya mencapai Rp 42 juta/tahun dibanding Rp 10 juta/tahun, total 5 tahun justru berbalik drastis. Latihan: sebutkan dua pos biaya instalasi yang sering terlupakan pada perhitungan CAPEX awal hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup penyusutan pajak, nilai sisa akhir (<em>salvage value</em>), atau perhitungan suku bunga diskonto NPV mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus inti perbandingan numerik Bab 15B dan 15F.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga aktuator elektrik lengkap terhadap harga silinder fluida telanjang tanpa katup maupun pipa.</p>
  </details>
  <details>
  <summary><h3>B. Contoh terhitung TCO 5 tahun: pneumatik besar vs aktuator elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan simulasi angka konkret untuk memperlihatkan bagaimana biaya energi mendominasi total biaya pada operasi multi-shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung TCO 5 tahun dan titik impas (<em>payback period</em>) dari dua kandidat penggerak dengan asumsi transparan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan ilustratif satu sumbu berbeban berat yang beroperasi 6.000 jam/tahun (3 shift), membandingkan CAPEX, biaya energi tahunan, dan biaya perawatan tahunan [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Payback} = \frac{\Delta\text{CAPEX}}{\Delta C_{\text{OPEX/thn}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap asumsi secara eksplisit (jam kerja/tahun, tarif listrik/kWh, siklus/menit, tingkat kebocoran) agar angka dapat diaudit dan diubah ulang ketika kondisi pabrik berubah [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan asumsi ilustratif 3 shift (6.000 jam/thn), opsi pneumatik (CAPEX Rp 35 jt, energi Rp 42 jt/thn, rawat Rp 5 jt/thn) menghasilkan TCO 5 tahun = Rp 270 juta; opsi elektrik (CAPEX Rp 95 jt, energi Rp 10 jt/thn, rawat Rp 3 jt/thn) menghasilkan TCO 5 tahun = Rp 160 juta, dengan titik impas $1{,}76$ tahun. Latihan: hitung ulang TCO 3 tahun untuk kedua opsi tersebut (kunci: pneumatik Rp 176 jt, elektrik Rp 134 jt).</p>
  <h4>Batas Cakupan</h4><p>Angka rupiah bersifat ilustratif tingkat pengantar; proyek nyata wajib memakai penawaran vendor dan tarif PLN terbaru.</p>
  <h4>Keterkaitan</h4><p>Diperluas menjadi uji sensitivitas jam kerja pada Bab 15F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil balik modal dari mesin 3 shift untuk membenarkan proyek serupa pada mesin yang hanya berjalan 1 jam sehari.</p>
  </details>
  <details>
  <summary><h3>C. Memperhitungkan biaya waktu henti (downtime) dan stok suku cadang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu jam mesin berhenti di lini bottleneck dapat menghapus penghematan listrik selama berbulan-bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung risiko ekspektasi biaya <em>downtime</em> tahunan dari perbedaan MTTR antar vendor/teknologi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh ketersediaan suku cadang lokal, kemudahan diagnosa, dan nilai output lini produksi per jam [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{downtime/thn}} = f_{\text{gagal}} \times \text{MTTR} \times c_{\text{jam}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada lini produksi bernilai tinggi tanpa cadangan paralel, beri bobot tegas pada teknologi atau merek yang memiliki dukungan suku cadang cepat di dalam negeri [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu jam berhenti pada lini pengemasan menelan kerugian Rp 5 juta, dua kali gangguan kecil masing-masing 4 jam dalam setahun sudah menambah beban Rp 40 juta ke OPEX. Latihan: sebutkan satu cara menekan risiko waktu henti saat mengadopsi penggerak servo elektrik baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis statistik distribusi kegagalan Weibull (milik rumpun Keandalan).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan aspek keterampilan teknisi Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketersediaan stok lokal demi menghemat 10% harga pembelian awal.</p>
  </details>
  <details>
  <summary><h3>D. Nilai tambah kualitas produk dan penurunan scrap rate</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa kemampuan penggerak elektrik mengendalikan kurva gaya–posisi sering menghemat biaya bahan baku buangan (<em>scrap</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan dampak finansial penurunan cacat perakitan ketika beralih dari penggerak biner ke penggerak terukur.</p>
  <h4>Poin bahasan</h4><p>Validasi 100% proses perakitan secara otomatis lewat pemantauan gaya–langkah, pengurangan produk rusak, dan waktu <em>changeover</em> lebih singkat [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan scrap tahunan: $\Delta C_{\text{scrap}} = N_{\text{produk/thn}} \times (r_{\text{lama}} - r_{\text{baru}}) \times c_{\text{unit}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila nilai unit produk mahal atau memiliki standar cacat nol (otomotif/medis), masukkan penghematan cacat dan inspeksi ke dalam model TCO [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pres bantalan elektrik mendeteksi posisi tidak duduk sebelum produk lanjut ke stasiun berikutnya, menurunkan laju cacat dari 1,0% menjadi 0,2% pada volume 100.000 unit/tahun. Latihan: mengapa kemampuan menyimpan resep produk secara digital mempercepat pergantian batch pada lini <em>high-mix</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan biaya garansi purna jual konsumen.</p>
  <h4>Keterkaitan</h4><p>Menjadi faktor penguat keputusan servo-press pada studi kasus Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi mesin perakitan presisi tinggi hanya dari penghematan listrik tanpa menilai dampaknya terhadap tingkat cacat produk.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan umum dalam penyusunan model TCO penggerak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa jebakan perhitungan agar rekomendasi investasi di hadapan manajemen tetap objektif dan kredibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit proposal perbandingan penggerak dari pemasok untuk menemukan asumsi biaya yang bias atau tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Jebakan umum: mengabaikan biaya listrik kompresor, melupakan pendinginan oli/panel, mengasumsikan siklus beban 100% padahal hanya 20%, serta membandingkan merek kelas berbeda [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kewajaran (<em>sanity check</em>): bandingkan porsi CAPEX terhadap OPEX 5 tahun—pada operasi berat, OPEX energi biasanya mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mintalah rincian perhitungan konsumsi energi (kWh/1.000 siklus) dan daftar suku cadang habis pakai 5 tahun dari setiap pemasok dengan profil beban yang persis sama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok hidrolik kadang tidak mencantumkan biaya penggantian oli dan filter selama 5 tahun, sementara pemasok elektrik kadang lupa mencantumkan harga kabel dan pendingin panel. Latihan: sebutkan dua pertanyaan kunci yang wajib diajukan saat vendor mengklaim penghematan energi 70%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar akuntansi modal perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis sensitivitas kuantitatif pada Bab 15F.</p>
  <h4>Kesalahan umum</h4><p>Menerima brosur hitung balik modal dari satu vendor begitu saja tanpa memverifikasi jam kerja nyata pabrik.</p>
  </details>
  <details>
  <summary><h3>F. Analisis sensitivitas tarif listrik dan jam operasi tahunan pada TCO</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan titik balik tempat peringkat pemenang TCO dapat berbalik ketika jam operasi turun dari 3 shift menjadi 1 shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketahanan rekomendasi TCO terhadap perubahan jam operasi ($H_{\text{yr}}$) dan variasi tarif listrik.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas linier biaya energi tahunan terhadap jam operasi, serta konsep titik potong jam kerja (<em>break-even hours</em>) [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Saat jam kerja turun menjadi sepertiga (6.000 → 2.000 jam/thn), selisih biaya energi menyempit drastis sementara selisih CAPEX tetap konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sajikan tabel perbandingan minimum 2 skenario (1 shift vs 3 shift) dalam laporan investasi agar manajemen melihat risiko bila utilisasi lini melambat [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai data Bab 15B tetapi jam operasi hanya 1 shift (2.000 jam/thn, biaya energi turun menjadi 1/3), TCO 5 tahun pneumatik menjadi Rp 130 juta sedangkan elektrik menjadi Rp 126,7 juta — hampir imbang sehingga keunggulan finansial elektrik hampir menghilang. Latihan: jelaskan mengapa penggerak ber-CAPEX rendah lebih aman untuk mesin cadangan yang jarang menyala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi Monte Carlo probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori &amp; ekonomi (Bab 1–15) sebelum masuk ke studi kasus keputusan nyata Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemenang TCO pada pabrik 3 shift otomatis selalu menjadi pilihan terbaik untuk bengkel kecil 1 shift.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Keputusan 1: Mesin Penekan (Press) dan Clamp Penjepit</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh kriteria Bab 1–15 untuk memutuskan penggerak paling tepat pada dua aplikasi gaya linier klasik industri.</p>
  <details>
  <summary><h3>A. Kasus mesin penekan kecil–menengah (5–30 kN): servo-press vs hidropneumatik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan perakitan bantalan/pin presisi terhadap pelubangan pelat sederhana pada kelas gaya menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara servo-press elektrik dan press hidropneumatik berdasarkan tuntutan kendali kurva gaya–posisi dan volume cacat.</p>
  <h4>Poin bahasan</h4><p>Persyaratan gaya puncak, akurasi kedalaman tekan, pemantauan kualitas 100%, waktu siklus, serta kebisingan area operator [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keputusan: tuntutan kontrol kedalaman &lt; 0,05 mm &amp; rekaman kurva → servo-press; tugas pelubangan sederhana cepat → hidropneumatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel perbandingan 4 kolom (servo elektrik, hidropneumatik, hidrolik, pneumatik murni) mencakup gaya, stroke tekan, akurasi, kebersihan, dan TCO 5 tahun [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perakitan bantalan roda otomotif 20 kN yang menuntut pencatatan grafik gaya–jarak setiap unit memilih servo-press elektrik, sedangkan pelubangan lubang ventilasi pelat tipis memakai hidropneumatik hemat biaya. Latihan: mengapa pneumatik murni tidak direkomendasikan untuk press 25 kN?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kekuatan rangka C-frame atau H-frame mesin press.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip efisiensi Bab 6, hibrida Bab 11D, dan TCO Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih press hidrolik besar lengkap dengan HPU terpisah untuk tugas penyisipan pin presisi hanya 10 kN di ruang bersih.</p>
  </details>
  <details>
  <summary><h3>B. Kasus mesin penekan berat (100–500 kN): hidrolik vs EHA vs elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan titik batas ukuran tempat hidrolik konvensional dan EHA tetap mendominasi atas aktuator elektrik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran silinder dasar pada tekanan 200 bar dan menimbang trade-off HPU versus EHA.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan bore kompak hidrolik, panas buangan pada jeda tunggu panjang, kebutuhan pendingin oli, serta biaya tinggi <em>roller screw</em> raksasa [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter bore untuk $F = 200$ kN pada $p = 200$ bar: $D = \sqrt{\frac{4F}{\pi p}} \approx 112{,}8$ mm (dipilih standar terdekat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah mesin menekan lama (<em>dwell time</em>): jika ya, gunakan pompa inverter/akumulator atau EHA agar energi dan panas tidak terbuang percuma di katup pelepas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin press pencetak pelat 200 kN dengan silinder bore ~115 mm jauh lebih ringkas dan murah memakai hidrolik/EHA dibandingkan aktuator ulir elektrik 200 kN raksasa. Latihan: sebutkan satu kondisi lingkungan yang bisa mendorong pabrik tetap melirik EHA atau elektrik meski biayanya lebih tinggi untuk gaya 150 kN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengaman tirai cahaya atau tombol dua tangan rinci.</p>
  <h4>Keterkaitan</h4><p>Menyatukan bahasan Bab 2A, 5B, 10A, dan 11A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya sistem pendingin oli saat menghitung kapasitas daya mesin press berat 24/7.</p>
  </details>
  <details>
  <summary><h3>C. Kasus klem penjepit (clamp) 2-posisi sederhana pada fixture las</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi alasan mengapa penjepit benda kerja murah dan cepat pada meja las masih dikuasai pneumatik ber-pengunci mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi silinder pneumatik + mekanisme <em>toggle over-center</em> dibanding penjepit elektrik mahal.</p>
  <h4>Poin bahasan</h4><p>Kelebihan mekanisme <em>over-center</em> (tetap mengunci meski tekanan udara hilang), ketahanan terhadap percikan las, serta biaya rendah per titik [S2][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria dominan: jumlah posisi $n_p = 2$, ketahanan percikan panas, dan keamanan lepas-udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan klem pneumatik ber-toggle untuk puluhan titik jepit tetap; pastikan sensor posisi tertutup/terbuka tahan medan magnet las [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu jig pengelasan bodi mobil membutuhkan 24 klem penjepit serentak; memakai 24 aktuator servo akan melambungkan biaya panel dan kabel secara tidak proporsional dibanding klem pneumatik toggle. Latihan: jelaskan mengapa mekanisme pengunci <em>toggle</em> tetap aman bila selang udara putus saat proses pengelasan berlangsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya reaksi las terhadap pin pivot klem.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep kekakuan Bab 4C dan fail-safe Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan motor servo dengan encoder optik tepat di samping zona percikan las tanpa pelindung.</p>
  </details>
  <details>
  <summary><h3>D. Kasus klem presisi gaya tinggi dan penahan beban lama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penjepit hidrolik ber-katup penahan terhadap penjepit elektrik ber-rem untuk benda kerja mesin CNC berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pengunci posisi yang sanggup menahan getaran pemotongan berat tanpa boros energi selama siklus panjang.</p>
  <h4>Poin bahasan</h4><p>Kekakuan jepit tinggi melawan gaya potong, kebutuhan bebas drift saat siklus pemesinan 15 menit, dan pencegahan kebocoran oli ke cairan pendingin CNC [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Target desain: gaya jepit stabil tanpa konsumsi daya berlebih selama fase tahan statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan klem hidrolik kompak dengan <em>pilot-operated check valve</em> untuk gaya sangat besar di ruang sempit; gunakan klem elektromekanis ber-ulir pengunci bila bebas oli diutamakan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja pencekam blok mesin pada pusat pemesinan CNC memanfaatkan klem hidrolik ringkas yang langsung terkunci mekanis/katup sehingga tidak membuang energi pompa selama proses potong panjang. Latihan: sebutkan dampak jika silinder pneumatik biasa dipakai langsung untuk menjepit benda kerja saat proses frais baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan jalur oli bor-dalam di pelat fixture CNC.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan beban tahan statis Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit pompa hidrolik tetap bertekanan penuh ke katup pelepas selama seluruh proses pemesinan berlangsung.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pelajaran pemilihan dari keluarga press dan clamp</h3></summary>
  <p><strong>Catatan:</strong> Menarik pola umum yang dapat langsung diulang pada aplikasi gerak tekan dan jepit lainnya di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kombinasi gaya–presisi–keamanan untuk menentukan kandidat utama dalam hitungan menit.</p>
  <h4>Poin bahasan</h4><p>Matriks mini press/clamp: pneumatik (ringan/2-posisi/ Murah) vs elektrik (terkendali/presisi/bersih) vs hidrolik/EHA (gaya besar kompak) [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: pisahkan kebutuhan <em>gaya puncak singkat</em> dari <em>kebutuhan kontrol profil</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah selalu dari gaya maksimum dan kekakuan tahan beban; setelah itu baru saring dengan kriteria kebersihan dan TCO [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu lini perakitan yang sama, sangat wajar jika klem penahan fixture memakai pneumatik, press pin presisi memakai servo elektrik, dan press rangka besar memakai hidrolik. Latihan: sebutkan kombinasi penggerak paling seimbang untuk mesin pengepres karton daur ulang berkapasitas besar di gudang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan desain mekanis detail jig/press.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka studi kasus conveyor dan gripper pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan satu teknologi tunggal dipakai seragam di seluruh stasiun mesin padahal tiap stasiun memiliki tuntutan fisik berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Keputusan 2: Conveyor dan Gripper Manufaktur</h2></summary>
<p><strong>Catatan:</strong> Menerapkan metodologi pemilihan penggerak pada aplikasi gerak rotasi kontinu (conveyor) dan manipulasi objek cepat (gripper).</p>
  <details>
  <summary><h3>A. Kasus conveyor utama: motor induksi VFD versus motor BLDC/servo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gerak rotasi kontinu hampir selalu dimenangkan penggerak listrik, sekaligus membedakan kapan cukup induksi VFD vs perlu servo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara motor induksi + VFD dan motor servo untuk berbagai kebutuhan kecepatan dan sinkronisasi conveyor.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya motor induksi 3-fasa yang sangat kokoh vs kemampuan <em>electronic gearing/camming</em> presisi pada servo [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kunci: kebutuhan sinkronisasi posisi absolut terhadap mesin pemotong/pengisi (<em>indexing</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan induksi + VFD untuk transfer kontinu biasa; naikkan ke servo bila conveyor harus berhenti tepat di bawah kamera/nozel pengisian dengan toleransi &lt; 1 mm atau bergerak selaras pisau putar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sabuk pengangkut kardus di gudang logistik cukup memakai motor induksi VFD berbiaya rendah, sedangkan conveyor pengumpan botol ke mesin pelabel kecepatan tinggi memilih servo. Latihan: sebutkan satu alasan mengapa penggerak hidrolik atau pneumatik jarang sekali dipilih untuk conveyor pabrik dalam ruang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perhitungan daya tarik sabuk conveyor dan faktor gesekan roller penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan klasifikasi motor listrik Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor servo mahal untuk conveyor transfer sederhana yang hanya berjalan pada satu kecepatan tetap sepanjang hari.</p>
  </details>
  <details>
  <summary><h3>B. Kasus pengalih jalur (diverter/pusher) pada conveyor cepat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi, kecepatan dorong, dan keandalan pendorong pneumatik versus elektrik pada lini penyortiran kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan silinder pneumatik cepat tetap unggul versus kapan pendorong elektrik lebih ekonomis.</p>
  <h4>Poin bahasan</h4><p>Frekuensi dorong (siklus/menit), variasi posisi jatuh produk, laju konsumsi udara, serta kebutuhan pengurangan kerusakan produk rapuh [S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi dua kasus: buang produk cacat sesekali (jarang aktif → pneumatik) vs penyortiran kontinu 3 shift cepat (sering aktif → elektrik/motor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju siklus rata-rata dan kebutuhan mengontrol profil perlambatan agar produk tidak penyok saat terdorong keluar jalur [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendorong penolak botol cacat yang hanya aktif 20 kali per jam tetap sangat ekonomis memakai pneumatik sederhana, sementara pemindah paket otomatis yang bekerja 60 kali per menit 24/7 lebih hemat energi memakai lengan elektrik. Latihan: mengapa akselerasi awal pendorong pneumatik berkecepatan tinggi dapat merusak kotak berisi botol kaca?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor pembaca barcode atau kamera pengambil keputusan sortir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis payback keborosan pneumatik Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menilai pemilihan pendorong hanya dari kecepatan sesaat tanpa menghitung kebisingan dan biaya udara saat beroperasi 3 shift.</p>
  </details>
  <details>
  <summary><h3>C. Kasus gripper biner sederhana (2-jari) pada mesin pick-and-place</h3></summary>
  <p><strong>Catatan:</strong> Menilai dominasi gripper pneumatik ringan pada ujung lengan robot berkecepatan tinggi terhadap alternatif gripper elektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan massa ujung lengan, gaya jepit, kesederhanaan kontrol, dan biaya antara gripper pneumatik dan elektrik.</p>
  <h4>Poin bahasan</h4><p>Pengaruh massa gripper terhadap inersia akselerasi lengan robot, kebutuhan deteksi benda terjepit, serta ketahanan terhadap benturan ringan [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan bobot ringan: penurunan massa ujung lengan memungkinkan akselerasi robot lebih tinggi atau motor lengan lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih gripper pneumatik bila seluruh produk memiliki ukuran seragam, udara bersih sudah tersedia, dan bobot ujung lengan sangat menentukan waktu siklus [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pengemasan kapsul blister berkecepatan tinggi memilih gripper pneumatik mini seberat 150 g untuk menjaga beban inersia lengan delta tetap sangat rendah. Latihan: sebutkan satu kerugian utama gripper pneumatik standar bila robot harus menjepit 5 ukuran botol berbeda secara bergantian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain jari gripper khusus atau cengkeraman vakum (<em>vacuum cup</em>).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan rasio densitas daya Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Memasang gripper elektrik berat pada ujung lengan robot kecil berkapasitas beban terbatas tanpa memeriksa momen inersianya.</p>
  </details>
  <details>
  <summary><h3>D. Kasus gripper adaptif multi-ukuran untuk objek bervariasi/rapuh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan gripper elektrik terkontrol posisi–gaya ketika lini harus menangani banyak variasi SKU produk tanpa ganti jari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan nilai tambah fleksibilitas gripper elektrik melampaui selisih harga awalnya.</p>
  <h4>Poin bahasan</h4><p>Pengaturan lebar bukaan terprogram, pembatasan gaya jepit halus untuk benda rapuh (telur/kue/PCB), dan penghapusan waktu ganti fixture manual [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan operasional: 1 gripper elektrik dapat menggantikan beberapa set gripper atau perubahan stopper mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total biaya 1 gripper elektrik fleksibel terhadap biaya pembelian dan waktu henti pergantian beberapa gripper pneumatik berbeda di lini <em>high-mix</em> [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sel robot kolaboratif yang mengemas 8 ukuran kotak berbeda memakai gripper elektrik dengan perintah bukaan dan batas gaya berbeda per resep tanpa menghentikan lini. Latihan: sebutkan dua kelebihan kontrol gaya gripper elektrik saat menangani komponen elektronik rapuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor taktil matriks atau pemrosesan visi lokasi jepit (cakupan Buku 32).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan analisis fleksibilitas Bab 3E dan pengurangan <em>changeover</em> Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan pneumatik penuh untuk menjepit produk plastik tipis yang langsung penyok.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pelajaran pemilihan pada conveyor dan gripper</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pola keputusan aplikasi gerak kontinu dan manipulasi ringan menjadi pedoman ringkas siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan teknis di balik dominasi listrik pada conveyor dan persaingan seimbang listrik vs pneumatik pada gripper.</p>
  <h4>Poin bahasan</h4><p>Peta keputusan ringkas berbasis siklus, variasi ukuran produk, bobot lengan, dan kebutuhan sinkronisasi [S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman cepat: rotasi kontinu → elektrik; ujung lengan seragam cepat → pneumatik; ujung lengan multi-SKU/halus → elektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu evaluasi dampak pemilihan gripper terhadap kapasitas beban dan kabel yang harus ditarik sepanjang lengan robot bergerak [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sel robot paletisasi, conveyor pengumpan memakai induksi VFD, gripper penjepit kardus multi-ukuran memakai elektrik (atau vakum), dan stopper pembatas mekanis memakai pneumatik sederhana. Latihan: sebutkan satu faktor lingkungan yang membuat gripper pneumatik tetap dipilih pada robot pengecatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman lintasan kinematika lengan robot.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka matriks keputusan final Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengaruh berat selang atau kabel daya yang ikut bergerak bolak-balik di atas lengan robot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Matriks Keputusan Akhir, Daftar Periksa Spesifikasi, dan Batas Seri</h2></summary>
<p><strong>Catatan:</strong> Menyediakan alat keputusan akhir yang terstruktur, daftar periksa pra-pembelian, serta peta jembatan ke buku komponen rinci.</p>
  <details>
  <summary><h3>A. Menyusun matriks keputusan terbobot lintas kriteria</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sepuluh kriteria teknis dan ekonomis dari seluruh buku menjadi satu tabel skor objektif yang transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skor akhir terbobot untuk elektrik, pneumatik, dan hidrolik serta menghindari bias preferensi pribadi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan gerbang wajib (<em>pass/fail</em>) dari skor numerik 1–5 dikalikan bobot kriteria ($\sum w_i = 100\%$) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>$S_j = \sum_{i=1}^{n} w_i \cdot r_{ij}$, dengan $w_i$ bobot kriteria dan $r_{ij} \in \{1..5\}$ skor teknologi $j$ pada kriteria $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan langkah berikut bersama tim lintas disiplin (mekanik, listrik, produksi, perawatan) agar bobot mencerminkan prioritas pabrik sesungguhnya, bukan satu orang saja [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika efisiensi dan akurasi multi-titik diberi bobot total 50% sedangkan area bukan zona ledakan, aktuator elektrik hampir pasti memimpin skor; sebaliknya jika gaya 300 kN di ruang sempit diberi bobot dominan, hidrolik/EHA memimpin. Latihan: mengapa kriteria wajib seperti sertifikasi area ledakan harus menjadi filter <em>pass/fail</em> alih-alih sekadar bobot nilai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode keputusan multikriteria akademik kompleks seperti AHP penuh.</p>
  <h4>Keterkaitan</h4><p>Mensintesis seluruh isi Bab 1–17 ke dalam satu prosedur akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang bobot secara diam-diam di akhir agar pemenang tabel cocok dengan merek yang sudah disukai sejak awal.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa spesifikasi sebelum meminta penawaran vendor</h3></summary>
  <p><strong>Catatan:</strong> Menjamin seluruh informasi kritis dikirimkan lengkap sejak permintaan penawaran (RFQ) pertama agar harga antar vendor dapat dibandingkan setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi lembar data kebutuhan penggerak tanpa melewatkan parameter lingkungan, utilitas, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Data beban puncak &amp; RMS, stroke &amp; arah pemasangan (horizontal/vertikal), kecepatan/waktu siklus, akurasi, suhu &amp; IP rating, utilitas tersedia, dan syarat keselamatan [S1][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Format baku RFQ: pastikan semua pemasok mengutip ruang lingkup paket yang identik (aktuator + pengontrol + kabel/katup + sensor batas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mintalah juga data waktu tunggu pengiriman (<em>lead time</em>), ketersediaan suku cadang lokal, serta estimasi konsumsi energi per siklus untuk kebutuhan audit TCO Bab 15 [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencantumkan orientasi pemasangan vertikal sejak awal mencegah pemasok menawarkan aktuator <em>ball screw</em> tanpa rem penahan beban jatuh. Latihan: tambahkan dua parameter lingkungan wajib pada RFQ bila aktuator akan dipasang di dekat jalur pencucian pabrik pengolahan ikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klausa hukum kontrak pembelian dan garansi komersial.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan templat keputusan akhir pada Bab 18F.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan permintaan harga hanya berisi gaya dorong dan panjang langkah tanpa menyebutkan <em>duty cycle</em> maupun lingkungan kerja.</p>
  </details>
  <details>
  <summary><h3>C. Validasi prototipe dan audit pasca-implementasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus pemilihan dengan memastikan kinerja fisik, energi, dan kebisingan di lapangan sesuai dengan proyeksi saat desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji penerimaan sederhana (<em>Factory/Site Acceptance Test</em>) pada mesin yang baru dirakit.</p>
  <h4>Poin bahasan</h4><p>Pengukuran waktu siklus aktual, suhu operasi stabil setelah 2 jam kerja, arus/konsumsi udara nyata, tingkat kebisingan, dan uji perilaku saat daya dimatikan [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator lulus: metrik aktual berada dalam margin toleransi desain (misalnya waktu siklus $\le$ target, suhu oli &lt; $60^\circ$C, tidak ada bocor udara/oli).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil pengukuran awal (<em>baseline</em>) untuk dijadikan pembanding saat audit perawatan preventif bulan-bulan berikutnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila daya listrik nyata saat pengujian beban kontinu tercatat 25% lebih tinggi dari estimasi, segera periksa adanya gesekan pemandu mekanis yang tidak sejajar sebelum mesin diserahkan ke produksi. Latihan: sebutkan dua uji keselamatan dasar yang wajib dilakukan sebelum tombol kecepatan penuh produksi diaktifkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas dokumen standar sertifikasi CE/ISO lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan pemilihan dengan keberhasilan operasi jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani serah terima mesin hanya setelah uji jalan 5 menit tanpa beban.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan ke Buku 03, 06, 45, dan 46 serta disiplin tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan navigasi akhir menuju buku detail komponen di dalam rumpun Kontrol Mekatronika dan Robotika serta bidang terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melangkah tepat ke buku teknis berikutnya setelah keputusan teknologi penggerak ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Peta lanjutan: hidrolik detail (Buku 03), pneumatik detail (Buku 06), pemilihan komponen dalam satu keluarga elektrik/aktuator (Buku 45 &amp; 46), efisiensi motor penuh (Bidang 04), audit utilitas pabrik, dan K3 rinci [S1][S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur berjenjang seri: Buku 47 (lintas teknologi) → buku spesialis komponen sesuai teknologi pemenang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka awal gaya, kecepatan, stroke, dan efisiensi dari lembar kerja Buku 47 sebagai data masukan utama saat menghitung detail komponen di buku lanjutan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah memutuskan memakai hidrolik pada mesin press 200 ton di buku ini, lanjutkan perancangan sirkuit katup pengarah, ukuran pipa, dan pendingin tangki oli pada buku hidrolik terkait. Latihan: arahkan kebutuhan audit kebocoran pipa induk seluruh pabrik ke rumpun yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ulang silabus rinci masing-masing buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan batas cakupan lintas buku di Bidang 02 Teknik Mesin.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus penyaring awal buku ini untuk menggantikan verifikasi katalog dan perhitungan rinci perancangan komponen.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan eksekutif pola pemilihan cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis akhir satu halaman yang merangkum hubungan langsung antara karakteristik tugas dan rekomendasi penggerak utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi kewajaran keputusan penggerak apa pun hanya dengan membandingkannya terhadap lima aturan emas lintas teknologi.</p>
  <h4>Poin bahasan</h4><p>Lima pola utama: presisi &amp; multi-titik → elektrik; gaya raksasa kompak → hidrolik; 2-posisi murah/ringan/Ex → pneumatik; gaya besar hemat energi tanpa HPU → EHA; operasi 3-shift boros udara → pertimbangkan migrasi elektrik [S1][S2][S3][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keseimbangan: keputusan terbaik selalu meminimalkan TCO sekaligus memenuhi seluruh batas wajib teknis, lingkungan, dan keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ringkasan ini sebagai uji cepat (<em>sanity check</em>) sebelum menyajikan rekomendasi final ke tim manajemen proyek [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah proposal mengusulkan silinder pneumatik bore 160 mm yang bekerja 24 jam sehari untuk menahan posisi tengah presisi, aturan emas langsung memberi sinyal merah untuk mengkaji ulang opsi elektrik atau hidrolik. Latihan: tuliskan satu rekomendasi awal beserta alasan utamanya untuk mesin pemindah botol 2-posisi di ruangan bersih.</p>
  <h4>Batas Cakupan</h4><p>Aturan ringkas ini bersifat indikatif dan tetap harus diverifikasi dengan perhitungan angka lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke templat lembar keputusan pada Bab 18F.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan aturan praktis sebagai kebenaran mutlak tanpa memeriksa kondisi lokal pabrik.</p>
  </details>
  <details>
  <summary><h3>F. Templat lembar keputusan pemilihan penggerak siap audit</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 47 dengan struktur dokumen standar yang memudahkan peninjauan ulang oleh tim rekayasa dan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan alasan teknis, asumsi finansial, dan risiko residual dari pilihan penggerak dalam satu berkas rapi.</p>
  <h4>Poin bahasan</h4><p>Tujuh blok lembar keputusan: (1) deskripsi tugas &amp; vektor beban; (2) hasil saring <em>pass/fail</em>; (3) kalkulasi gaya/daya/efisiensi; (4) matriks skor terbobot; (5) ringkasan TCO 1-shift &amp; 3-shift; (6) mitigasi keselamatan/LOTO; (7) rencana validasi SAT [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keterlacakan: setiap keputusan wajib mencantumkan asumsi terhitung (jam kerja, tekanan aktual, tarif listrik) dan tanggal tinjauan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan lembar keputusan bersama gambar CAD dan RFQ vendor agar keputusan dapat dievaluasi kembali bila kebutuhan kapasitas produksi berubah di masa depan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu lembar keputusan yang mencatat asumsi 1 shift (2.000 jam/thn) langsung membantu manajemen memahami alasan pilihan pneumatik awal dan kapan perlu ditinjau ulang bila pabrik naik ke 3 shift. Latihan: lengkapi blok mitigasi keselamatan untuk pilihan penggerak elektrik pada sumbu vertikal beban 80 kg.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format pengajuan belanja modal (CAPEX approval) internal perusahaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan struktur 18 bab dan 93 subbab Blueprint Buku 47.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan teknologi penggerak hanya lewat diskusi lisan tanpa mencatat asumsi dasar sehingga sulit dievaluasi saat terjadi masalah produksi.</p>
  </details>
</details>
