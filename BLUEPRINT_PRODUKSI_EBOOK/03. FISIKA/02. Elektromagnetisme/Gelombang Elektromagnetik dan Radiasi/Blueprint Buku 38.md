<h1>Blueprint Produksi Ebook — Buku 38: Aplikasi Radiasi: Radar, GPS, dan Remote Sensing</h1>

<details open>
<summary><h2>Identitas &amp; Ruang Lingkup Buku</h2></summary>
<ul>
<li><strong>Kode Bidang:</strong> 03 — Fisika</li>
<li><strong>Cabang:</strong> Elektromagnetisme</li>
<li><strong>Rumpun:</strong> Gelombang Elektromagnetik dan Radiasi</li>
<li><strong>Identitas Berkas:</strong> <code>BLUEPRINT_PRODUKSI_EBOOK/03. FISIKA/02. Elektromagnetisme/Gelombang Elektromagnetik dan Radiasi/Blueprint Buku 38.md</code></li>
<li><strong>Nomor Urut Tab 03:</strong> No. 93 (Baris 100)</li>
<li><strong>Judul Buku:</strong> <em>Aplikasi Radiasi: Radar, GPS, dan Remote Sensing</em></li>
<li><strong>Level Pembaca:</strong> Mahasiswa sains/teknik tingkat sarjana awal, praktisi penginderaan jauh, serta pembaca umum berlatar fisika dasar dan kalkulus elementer.</li>
<li><strong>Tujuan Utama:</strong> Menyajikan jembatan terstruktur dari teori gelombang elektromagnetik menuju tiga aplikasi utama radiasi radio dan gelombang mikro—radar (jarak, Doppler, cuaca, lalu lintas), navigasi satelit GPS/GNSS, dan penginderaan jauh gelombang mikro (radiometri pasif, SAR, InSAR)—lengkap dengan anggaran daya, ketidakpastian propagasi, dan keselamatan paparan RF.</li>
<li><strong>Batas Cakupan:</strong> Radar: prinsip Doppler dan jarak, kompresi pulsa, aplikasi cuaca dan lalu lintas, serta SAR/InSAR. GPS: prinsip timing presisi, trilaterasi pseudorange, koreksi atmosfer, dan orde magnitudo koreksi relativistik (~+38,5 &mu;s/hari) sebagai konteks operasional. Remote sensing: radiometri pasif, pencitraan gelombang mikro, serta aplikasi kebencanaan/maritim/pertanian. Keselamatan dan regulasi paparan RF non-pengion (ICNIRP 2020 &amp; IEEE Std C95.1-2019). <strong>TIDAK</strong> membahas penurunan formal relativitas khusus dan relativitas umum pada GPS secara detail (milik Buku 52 di cabang <em>Astrofisika, Kosmologi, dan Relativitas</em>), serta <strong>TIDAK</strong> membahas perancangan atau konstruksi perangkat keras pemancar radar (di luar bidang 03: bidang 04 KELISTRIKAN).</li>
<li><strong>Struktur:</strong> 19 bab, 99 subbab (distribusi bervariasi: 5–6 subbab per bab).</li>
</ul>
</details>

<details>
<summary><h2>Peta Sumber Primer &amp; Otoritatif</h2></summary>
<ol>
<li><strong>[S-1]</strong> Skolnik, M. I. (2001). <em>Introduction to Radar Systems</em> (3rd ed.). Boston: McGraw-Hill. ISBN <code>978-0-07-288138-0</code> (<code>0072881380</code>). Rujukan utama untuk persamaan jangkauan radar, PRF, dilema Doppler, RCS, MTI, dan radar cuaca/lalu lintas.</li>
<li><strong>[S-2]</strong> Richards, M. A. (2014). <em>Fundamentals of Radar Signal Processing</em> (2nd ed.). New York: McGraw-Hill Education. ISBN <code>978-0-07-179832-7</code>. Rujukan utama untuk struktur <em>fast time/slow time</em>, filter cocok, kompresi pulsa LFM/Barker, fungsi ambiguitas, pembobotan jendela, dan pemrosesan FMCW.</li>
<li><strong>[S-3]</strong> Misra, P., &amp; Enge, P. (2012). <em>Global Positioning System: Signals, Measurements, and Performance</em> (Revised 2nd ed.). Lincoln, MA: Ganga-Jamuna Press (1st ed. 2001, ISBN <code>978-0-9709544-0-4</code>). Rujukan utama untuk arsitektur GNSS, timing presisi, kode CDMA/PRN, pseudorange, linearisasi least-squares, koreksi ionosfer/troposfer, DOP, DGPS, dan RTK.</li>
<li><strong>[S-4]</strong> Ulaby, F. T., &amp; Long, D. G. (2014). <em>Microwave Radar and Radiometric Remote Sensing</em>. Ann Arbor: University of Michigan Press. ISBN <code>978-0-472-11935-6</code>. Rujukan utama untuk jendela atmosfer, hamburan permukaan/volume, polarimetri, radar cuaca $Z\text{--}R$, radiometri pasif Rayleigh–Jeans, InSAR, dan aplikasi penginderaan jauh.</li>
<li><strong>[S-5]</strong> Cumming, I. G., &amp; Wong, F. H. (2005). <em>Digital Processing of Synthetic Aperture Radar Data: Algorithms and Implementation</em>. Boston: Artech House. ISBN <code>978-1-58053-058-3</code>. Rujukan utama untuk geometri RAR vs SAR, resolusi azimut $L/2$, resolusi jarak miring/tanah, dan pemrosesan <em>multi-look</em>.</li>
<li><strong>[S-6]</strong> International Commission on Non-Ionizing Radiation Protection [ICNIRP]. (2020). Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz). <em>Health Physics</em>, 118(5), 483–524. DOI: <code>10.1097/HP.0000000000001210</code> (<a href="https://www.icnirp.org/cms/upload/publications/ICNIRPrfgdl2020.pdf">PDF Resmi ICNIRP 2020</a>); dilengkapi standar pendamping IEEE Std C95.1-2019 (<a href="https://standards.ieee.org/standard/C95_1-2019.html">IEEE SA</a>).</li>
</ol>
</details>

<h2>Daftar Bab Buku 38</h2>

<details>
<summary><h2>Bab 1: Spektrum Gelombang Radio dan Gelombang Mikro dalam Penginderaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan alokasi pita frekuensi IEEE/ITU untuk radar, GNSS, dan penginderaan jauh gelombang mikro serta alasan fisis pemilihan panjang gelombang pada kondisi atmosfer berbeda.</p>
  <details>
  <summary><h3>A. Pita frekuensi radar dan penamaan standar IEEE</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pita frekuensi L, S, C, X, Ku, K, Ka, hingga W dengan panjang gelombang dan fungsi penginderaan utama [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan frekuensi kerja radar ke panjang gelombang SI serta memilih pita yang sesuai untuk deteksi jarak jauh, cuaca, atau pencitraan resolusi tinggi.</p>
  <h4>Poin bahasan</h4><p>Pembagian pita radar IEEE; hubungan frekuensi terhadap panjang gelombang ruang hampa; kompromi antara redaman atmosfer, ukuran antena, dan ketelitian sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>$f$ frekuensi (Hz), $\lambda = c/f$ panjang gelombang (m), $c = 299{.}792{.}458\text{ m/s}$ kelajuan cahaya dalam vakum; pita S ($2\text{--}4\text{ GHz}$), C ($4\text{--}8\text{ GHz}$), X ($8\text{--}12\text{ GHz}$), K ($18\text{--}27\text{ GHz}$), Ka ($27\text{--}40\text{ GHz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang gelombang dengan $\lambda = c / f$. Estimasi lebar berkas kasar antena beraperture $D$ memakai $\theta_{3\text{dB}} \approx \lambda / D$ (rad) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada radar cuaca pita S ($f = 2{,}8\text{ GHz}$), $\lambda = 10{,}71\text{ cm}$. Latihan: hitung $\lambda$ radar otomotif $77\text{ GHz}$ dan bandingkan ukuran antena yang dibutuhkan untuk $\theta_{3\text{dB}} = 2^\circ$ terhadap pita S.</p>
  <h4>Batas Cakupan</h4><p>Membahas klasifikasi spektrum dan pemilihan fisis pita saja; tidak membahas perancangan rangkaian osilator RF atau penguat daya (bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: spektrum gelombang elektromagnetik pada buku gelombang EM sebelumnya. Mengantar ke Subbab 1.B tentang jendela atmosfer.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua frekuensi tinggi selalu lebih unggul untuk radar jarak jauh tanpa memperhitungkan redaman hujan dan ukuran berkas.</p>
  </details>
  <details>
  <summary><h3>B. Jendela transmisi atmosfer untuk penginderaan jarak jauh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan serapan molekuler uap air dan oksigen yang membentuk jendela transmisi gelombang mikro [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pita serapan utama $\text{H}_2\text{O}$ dan $\text{O}_2$ serta menjelaskan mengapa satelit penginderaan jauh bekerja di jendela frekuensi tertentu.</p>
  <h4>Poin bahasan</h4><p>Spektrum serapan atmosfer $1\text{--}300\text{ GHz}$; resonansi uap air ($22{,}235\text{ GHz}$ dan $183\text{ GHz}$); resonansi oksigen ($60\text{ GHz}$ dan $118\text{ GHz}$); jendela L, C, X, dan Ka.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_a(f)$ koefisien serapan atmosfer ($\text{Np/m}$ atau $\text{dB/km}$); ketebalan optik $\tau_{\text{atm}} = \int \kappa_a\,ds$; transmitansi $T = e^{-\tau_{\text{atm}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum Beer-Lambert sepanjang lintasan miring $s = H / \cos\theta_z$ untuk menghitung rugi dua arah $L_{\text{atm}} = 2\,\kappa_a\,s$ (dB) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jelaskan mengapa pita K dekat $22{,}2\text{ GHz}$ dihindari untuk komunikasi satelit jarak jauh namun dimanfaatkan radiometer uap air atmosfer; untuk ilustrasi numerik pada lapisan uap air setebal $H = 5{,}0\text{ km}$ dengan sudut zenit $\theta_z = 60^\circ$ ($s = 5{,}0/\cos 60^\circ = 10{,}0\text{ km}$) dan koefisien $\kappa_a = 0{,}015\text{ dB/km}$, rugi atmosfer dua arahnya adalah $L_{\text{atm}} = 2(0{,}015)(10{,}0) = 0{,}30\text{ dB}$. Latihan: bandingkan redaman lintasan pada sudut elevasi $90^\circ$ dan $15^\circ$ untuk $\tau_0 = 0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada tren fisis spektrum gelombang mikro; perhitungan transfer radiasi atmosfer penuh dibahas di Bab 15 dan bidang meteorologi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1.A tentang pita IEEE; menjadi dasar Bab 10 (propagasi radar) dan Bab 15 (radiometri).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara redaman gas jernih dan hamburan partikel hujan cair.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum sinyal GNSS pada pita L</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pemilihan pita L untuk GPS ($L_1, L_2, L_5$) berdasarkan sifat penetrasi atmosfer dan lebar pita navigasi [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan frekuensi pembawa GPS $L_1$, $L_2$, dan $L_5$ beserta panjang gelombang dan ketahanannya terhadap hujan serta ionosfer.</p>
  <h4>Poin bahasan</h4><p>Frekuensi pembawa GPS $L_1 = 1575{,}42\text{ MHz}$, $L_2 = 1227{,}60\text{ MHz}$, dan $L_5 = 1176{,}45\text{ MHz}$; alasan historis dan fisis penggunaan pita L; kompromi dengan tunda ionosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{L1}=1575{,}42\text{ MHz}$ ($\lambda_{L1}=19{,}029\text{ cm}$), $f_{L2}=1227{,}60\text{ MHz}$ ($\lambda_{L2}=24{,}421\text{ cm}$), $f_{L5}=1176{,}45\text{ MHz}$ ($\lambda_{L5}=25{,}483\text{ cm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang gelombang dengan $\lambda = c/f$ dan bandingkan sensitivitas tunda ionosfer yang berbanding terbalik dengan $f^2$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L_1$, satu siklus fase pembawa setara $19{,}03\text{ cm}$. Latihan: hitung perbandingan rasio tunda ionosfer $(f_{L1}/f_{L2})^2$ dan jelaskan manfaat penerima dwifrekuensi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter frekuensi fisis pembawa GPS; tidak membahas struktur kode biner PRN secara mendetail hingga Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pita L pada Subbab 1.A dengan sistem navigasi satelit di Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Menyangka sinyal GPS dihentikan oleh awan tebal atau hujan deras seperti cahaya tampak.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan penginderaan aktif dan pasif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme fisik sistem aktif (radar, SAR, GNSS) terhadap sistem pasif (radiometer gelombang mikro) [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan instrumen penginderaan jauh berdasarkan sumber energinya, ketergantungan pada pencahayaan matahari, serta besaran fisis terukur.</p>
  <h4>Poin bahasan</h4><p>Sumber energi eksternal vs internal; koherensi fasa; besaran terukur berupa koefisien hamburan balik $\sigma^0$ (aktif) vs suhu kecerahan $T_B$ (pasif); ketersediaan siang-malam dan segala cuaca.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma^0$ koefisien hamburan balik ternormalisasi ($\text{m}^2/\text{m}^2$ atau dB); $T_B$ suhu kecerahan radiometrik (K); emisivitas permukaan $\varepsilon$ (tanpa dimensi, $0 \le \varepsilon \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem aktif gunakan perbandingan daya pantul terhadap daya pancar ($P_r/P_t$); untuk pasif gunakan pendekatan Rayleigh-Jeans $T_B = \varepsilon T_{\text{fis}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan pemetaan banjir siang-malam memakai SAR pita C (aktif) versus radiometer pasif pita K untuk kelembapan tanah global; secara kuantitatif, tanah kering dengan $\varepsilon = 0{,}90$ pada $T_{\text{fis}} = 300\text{ K}$ menghasilkan suhu kecerahan pasif $T_B = \varepsilon T_{\text{fis}} = 270\text{ K}$, sedangkan pada radar aktif penggandaan jarak sasaran $R \to 2R$ menurunkan daya terima sebesar $(1/2)^4 = 1/16$ ($-12{,}04\text{ dB}$). Latihan: hitung $T_B$ permukaan air dengan $\varepsilon = 0{,}35$ pada $T_{\text{fis}} = 300\text{ K}$, lalu susun tabel perbandingan resolusi spasial, daya, dan ketergantungan cuaca untuk tiga instrumen nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor optik/inframerah termal secara kuantitatif; fokus pada rezim gelombang mikro dan radio.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka pembanding bagi Bab 2–10 (aktif) dan Bab 15 (pasif).</p>
  <h4>Kesalahan umum</h4><p>Mengira radiometer pasif mengukur suhu termodinamika permukaan secara langsung tanpa memperhitungkan emisivitas.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi spektrum dan regulasi gangguan frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran koordinasi spektrum internasional ITU-R untuk mencegah interferensi antara radar, komunikasi, dan GNSS [S-4][S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pita penginderaan pasif dilindungi ketat dan bagaimana koeksistensi radar dengan telekomunikasi diatur.</p>
  <h4>Poin bahasan</h4><p>Pembagian spektrum primer dan sekunder; zona larang pancar (*quiet bands*) bagi radiometri pasif; interferensi frekuensi radio (RFI) dari pemancar darat terhadap radar cuaca dan satelit.</p>
  <h4>Definisi &amp; notasi</h4><p>RFI (*radio-frequency interference*); EIRP (*equivalent isotropically radiated power*, W atau dBW); kepadatan fluks daya PFD ($\text{W/m}^2$ per Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko RFI dengan membandingkan daya gangguan terterima terhadap ambang derau termal sistem $N = k_B T_0 B$ (W) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lebar pita $B = 1\text{ MHz}$ dan $T_0 = 290\text{ K}$, lantai derau termal $N = 4{,}00 \times 10^{-15}\text{ W}$ ($-114{,}0\text{ dBm}$). Latihan: hitung penurunan SNR jika masuk RFI sebesar $-110\text{ dBm}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip fisis interferensi dan kerangka regulasi tingkat konseptual; tidak membahas hukum telekomunikasi negara tertentu secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan berelasi dengan Bab 19 tentang regulasi dan keselamatan radiasi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan lebar pita radar dapat diperlebar tanpa batas tanpa memperhatikan alokasi frekuensi dan risiko RFI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Dasar Pengukuran Jarak dan Waktu Tempuh Pulsa Radar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan kinematika antara tunda waktu bolak-balik pulsa elektromagnetik, jarak sasaran, resolusi jarak, dan batas jangkauan tak ambigu.</p>
  <details>
  <summary><h3>A. Kinematika tunda waktu bolak-balik pulsa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan dasar jarak radar dari kecepatan rambat cahaya dan tunda gema [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak sasaran $R$ dari selisih waktu tunda $\Delta t$ serta menghitung ketidakpastian jarak akibat galat pengukuran waktu.</p>
  <h4>Poin bahasan</h4><p>Konsep pulsa pancar dan gema pantul; faktor dua pada lintasan bolak-balik monostatik; perambatan dalam udara kering vs vakum; keterbatasan jam pengukur waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>$R$ jarak miring sasaran (m); $t_d$ waktu tunda bolak-balik (s); $c = 299{.}792{.}458\text{ m/s}$; indeks bias udara $n \approx 1{,}0003$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R = \frac{c\,t_d}{2}$ untuk ruang hampa, atau $R = \frac{c\,t_d}{2n}$ dengan koreksi indeks bias atmosfer. Sensitivitas galat $\delta R = \frac{c}{2}\,\delta t_d$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk radar pengatur lalu lintas udara, $t_d = 1000{,}0\,\mu\text{s}$ memberi $R = 149{,}896\text{ km}$. Untuk $t_d = 400{,}0\,\mu\text{s}$ (radar cuaca), $R = 59{,}958\text{ km}$. Latihan: hitung $t_d$ untuk target pada $R = 10{,}000\text{ km}$ ($66{,}7128\,\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk konfigurasi radar monostatik (pemancar dan penerima di lokasi yang sama); radar bistatik menggunakan elips iso-jarak.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konstanta $c$ dari Bab 1; menjadi dasar persamaan jangkauan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi hasil perkalian $c\,t_d$ dengan faktor $2$ sehingga jarak terbaca dua kali terlalu jauh.</p>
  </details>
  <details>
  <summary><h3>B. Lebar pulsa dan resolusi jarak dasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat dua sasaran pada arah pandang sama agar terpisah sebagai dua gema berbeda [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi jarak $\Delta R$ dari lebar pulsa $\tau$ dan mengidentifikasi keterbatasan memperpendek pulsa tanpa kompresi.</p>
  <h4>Poin bahasan</h4><p>Definisi resolusi jarak miring; tumpang tindih gema dua sasaran berdekatan; hubungan lebar pita sinyal $B \approx 1/\tau$; konsekuensi penurunan energi pulsa saat $\tau$ diperkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau$ lebar pulsa efektif (s); $\Delta R$ resolusi jarak minimum (m); $B$ lebar pita spektral sinyal (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta R = \frac{c\,\tau}{2} = \frac{c}{2B}$ untuk pulsa segiempat tak termodulasi [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pulsa $\tau = 1{,}0\,\mu\text{s}$ menghasilkan $\Delta R = 149{,}90\text{ m}$; pulsa $\tau = 0{,}5\,\mu\text{s}$ menghasilkan $\Delta R = 74{,}95\text{ m}$; pulsa $\tau = 0{,}1\,\mu\text{s}$ menghasilkan $\Delta R = 14{,}99\text{ m}$. Latihan: tentukan $\tau$ maksimum untuk memisahkan dua pesawat berjarak $30\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pulsa polos; peningkatan resolusi memakai modulasi frekuensi (*chirp*) dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.A; berelasi langsung dengan kompresi pulsa di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi jarak sama dengan ketelitian pengukuran posisi satu target tunggal yang sebenarnya bergantung pula pada SNR.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi pengulangan pulsa (PRF) dan jarak tak ambigu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas jarak terjauh yang dapat diukur tanpa tercampur gema pulsa sebelumnya (*range folding*) [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode pulsa $T_r$, jarak tak ambigu $R_u$, dan mendeteksi munculnya gema putaran kedua (*second-time-around echo*).</p>
  <h4>Poin bahasan</h4><p>Siklus kerja (*duty cycle*) pemancar; hubungan $PRF = 1/T_r$; fenomena *range ambiguity* saat $t_d &gt; T_r$; dampak *duty cycle* terhadap daya rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>$PRF$ frekuensi pengulangan pulsa (Hz); $T_r = 1/PRF$ periode pengulangan pulsa (s); $R_u$ jarak tak ambigu maksimum (m); $D = \tau / T_r$ siklus kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_u = \frac{c\,T_r}{2} = \frac{c}{2\,PRF}$; jarak semu gema ke-$k$ memenuhi $R_{\text{tampak}} = R_{\text{nyata}} - (k-1)R_u$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $PRF = 300\text{ Hz}$, $T_r = 3{,}333\text{ ms}$ dan $R_u = 499{,}65\text{ km}$. Pada $PRF = 1000\text{ Hz}$, $R_u = 149{,}90\text{ km}$. Pada $PRF = 1500\text{ Hz}$, $R_u = 99{,}93\text{ km}$. Latihan: tentukan jarak nyata jika target *second-time-around* muncul di $25\text{ km}$ saat $PRF = 1000\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan kecepatan tak ambigu Doppler secara rinci (diselesaikan pada Bab 6).</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep dilema Doppler pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa menaikkan PRF selalu memperbaiki kinerja radar tanpa memedulikan penyusutan $R_u$.</p>
  </details>
  <details>
  <summary><h3>D. Resolusi sudut dan sel resolusi ruang</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan resolusi jarak miring dan lebar berkas antena menjadi volume sel resolusi radar [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran lintas-berkas (*cross-range*) dan volume sel resolusi pada jarak tertentu untuk target titik maupun terdistribusi.</p>
  <h4>Poin bahasan</h4><p>Geometri berkas utama antena pada jarak $R$; pelebaran resolusi lintas-berkas linier terhadap $R$; definisi volume pulsa untuk radar cuaca.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_a, \theta_e$ lebar berkas azimut dan elevasi (rad); $\Delta S = R\,\theta$ resolusi lintas-berkas (m); $V_p$ volume sel resolusi ($\text{m}^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta S = R\,\theta_{3\text{dB}}$; aproksimasi volume sel resolusi cuaca $V_p \approx \frac{\pi}{4}(R\theta_a)(R\theta_e)\frac{c\tau}{2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $R = 60\text{ km}$, $\theta_a = \theta_e = 1^\circ$ ($0{,}01745\text{ rad}$), dan $\tau = 1\,\mu\text{s}$, lebar berkas mencapai $\sim 1{,}05\text{ km}$. Latihan: hitung volume sel resolusi pada $R = 100\text{ km}$ dan jelaskan dampaknya pada deteksi badai sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pencitraan sintetis untuk mengatasi pelebaran lintas-berkas (dibahas di Bab 16 tentang SAR).</p>
  <h4>Keterkaitan</h4><p>Berelasi langsung dengan radar cuaca Bab 8 dan motivasi SAR di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira resolusi spasial radar konvensional tetap konstan terhadap jarak seperti resolusi jarak miring $\Delta R$.</p>
  </details>
  <details>
  <summary><h3>E. Diagram waktu akuisisi: *fast time* dan *slow time*</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan struktur matriks data radar berpulsa sebagai landasan pemrosesan sinyal modern [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun data sampel pulsa radar dalam sumbu waktu cepat (*fast time*) dan waktu lambat (*slow time*) serta membedakan informasi yang dikandung masing-masing sumbu.</p>
  <h4>Poin bahasan</h4><p>Sampling ADC di dalam satu periode pulsa (*range bin*); pengumpulan $M$ pulsa berurutan dalam satu interval pemrosesan koheren (CPI); susunan *datacube* radar.</p>
  <h4>Definisi &amp; notasi</h4><p>$t$ waktu cepat (s) sepanjang jarak $R$; $m T_r$ waktu lambat (s) antar-pulsa; $CPI = M T_r$ durasi interval pemrosesan koheren (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju pencuplikan waktu cepat harus memenuhi $f_s \ge B$; resolusi frekuensi Doppler dari CPI adalah $\Delta f_d = 1 / (M T_r)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar dengan $PRF = 1000\text{ Hz}$ yang mengintegrasikan $M = 64$ pulsa memiliki $CPI = 64\text{ ms}$ dan $\Delta f_d = 15{,}625\text{ Hz}$. Latihan: hitung jumlah *range bin* untuk jendela perekaman $R = 15\text{ km}$ hingga $120\text{ km}$ jika $\Delta R = 150\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada organisasi waktu sinyal diskret; tidak membahas perancangan perangkat keras ADC atau FPGA.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 4 (filter cocok) dan Bab 5–6 (pemrosesan Doppler).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan laju pencuplikan ADC (*fast time*) dengan $PRF$ (*slow time*).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Jangkauan Radar dan Anggaran Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan jangkauan radar klasik untuk target titik dan memperkenalkan faktor derau termal, rugi sistem, serta penskalaan daya pangkat empat.</p>
  <details>
  <summary><h3>A. Penurunan persamaan jangkauan radar target titik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rapat daya pancar, hamburan target, dan luas efektif antena penerima ke dalam hukum $R^{-4}$ [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan jangkauan radar monostatik dari konservasi fluks energi serta menjelaskan konsekuensi fisis peluruhan pangkat empat.</p>
  <h4>Poin bahasan</h4><p>Kerapatan daya pancar isotropik terarah; daya terhambur oleh penampang radar $\sigma$; luas efektif antena $A_e = G\lambda^2/(4\pi)$; substitusi $A_e$ ke daya terima $P_r$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_t$ daya pancar puncak (W); $G$ penguatan antena linier (tanpa dimensi); $\sigma$ RCS ($\text{m}^2$); $\lambda$ panjang gelombang (m); $P_r$ daya terima (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4}$. Jangkauan maksimum $R_{\max} = \left(\frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 P_{r,\min}}\right)^{1/4}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P_t = 100\text{ kW}$, $G = 30\text{ dBi}$ ($1000$), $f = 3\text{ GHz}$ ($\lambda = 9{,}993\text{ cm}$), $\sigma = 1\text{ m}^2$, dan $R = 50\text{ km}$, diperoleh $P_r = 8{,}052 \times 10^{-14}\text{ W}$ ($-100{,}94\text{ dBm}$). Latihan: berapa kali $P_t$ harus dinaikkan agar $R_{\max}$ berlipat dua? (16 kali).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk ruang bebas tanpa halangan bumi maupun redaman hujan; bentuk untuk target hujan terdistribusi dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menggunakan jarak $R$ dari Bab 2; menjadi landasan anggaran daya Bab 3.B–3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan jarak hanya melemahkan daya pantul sebesar 4 kali ($R^{-2}$) alih-alih 16 kali ($R^{-4}$).</p>
  </details>
  <details>
  <summary><h3>B. Derau termal penerima dan rasio sinyal terhadap derau (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan daya derau Johnson-Nyquist dengan ambang deteksi sinyal minimum pada penerima radar [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lantai derau termal penerima, mengonversi ke dBm, serta menentukan nilai SNR terhadap daya gema terima.</p>
  <h4>Poin bahasan</h4><p>Derau termal $k_B T_0 B$; angka derau penerima (*noise figure*, $NF$); suhu derau sistem; definisi $SNR = P_r / N$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_B = 1{,}380649 \times 10^{-23}\text{ J/K}$; $T_0 = 290\text{ K}$ (suhu acuan IEEE); $B$ lebar pita derau penerima (Hz); $NF$ angka derau linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = k_B T_0 B\,NF$; dalam satuan dB: $SNR_{\text{dB}} = P_{r,\text{dBm}} - N_{\text{dBm}}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $B = 1\text{ MHz}$ dan $NF = 4\text{ dB}$ ($2{,}512$), diperoleh $N = 1{,}006 \times 10^{-14}\text{ W}$ ($-109{,}98\text{ dBm}$). Bersama $P_r = -100{,}94\text{ dBm}$ (Subbab 3.A), didapat $SNR = 9{,}03\text{ dB}$. Untuk $SNR_{\min} = 13\text{ dB}$, $R_{\max} = 39{,}79\text{ km}$. Latihan: hitung $R_{\max}$ baru bila $NF$ diturunkan menjadi $2\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan derau dominan adalah derau termal putih Gaussian (AWGN), belum memasukkan *clutter* tanah atau laut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 3.A; menjadi input analisis deteksi di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lebar pita $B$ dalam MHz langsung ke rumus $k_B T_0 B$ tanpa mengubahnya ke Hz.</p>
  </details>
  <details>
  <summary><h3>C. Probabilitas deteksi ($P_d$), alarm palsu ($P_{fa}$), dan integrasi pulsa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hakikat statistik keputusan deteksi target di tengah derau acak [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kompromi antara probabilitas deteksi dan laju alarm palsu serta manfaat integrasi koheren maupun non-koheren.</p>
  <h4>Poin bahasan</h4><p>Ambang keputusan penerima; kurva karakteristik operasi penerima (ROC); kenaikan SNR sebesar $M$ pada integrasi koheren vs sekitar $M^{0{,}5}$–$M^{0{,}8}$ pada non-koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_d$ probabilitas deteksi; $P_{fa}$ probabilitas alarm palsu; $M$ jumlah pulsa terintegrasi; $G_{\text{int}}$ penguatan integrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada derau Rayleigh (deteksi selubung), $P_{fa} = \exp(-V_T^2 / (2\sigma_n^2))$. Integrasi koheren memberikan $G_{\text{int}} = 10\log_{10}M\text{ dB}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $M = 16$ pulsa koheren, penguatan SNR adalah $12{,}04\text{ dB}$, sehingga target pada $50\text{ km}$ (Subbab 3.B, $SNR = 9{,}03\text{ dB}$) melonjak menjadi $21{,}07\text{ dB}$. Latihan: hitung tegangan ambang relatif $V_T/\sigma_n$ yang diperlukan untuk $P_{fa} = 10^{-6}$ ($5{,}26$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada target non-fluktuasi (Swerling 0); model fluktuasi Swerling 1–4 dibahas ringkas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menggunakan $SNR$ dari Subbab 3.B dan struktur CPI dari Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan ambang deteksi agar semua target terlihat tanpa memedulikan lonjakan eksponensial alarm palsu.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran rugi sistem dan faktor lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan rugi saluran transmisi, rugi pemrosesan, serta faktor propagasi nyata dalam persamaan jangkauan [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun anggaran daya radar lengkap dalam bentuk logaritmik (dB) untuk membedakan prediksi ideal dan jangkauan operasional.</p>
  <h4>Poin bahasan</h4><p>Rugi pemandu gelombang pancar/terima ($L_t, L_r$); rugi pola berkas (*beam-shape loss*); rugi straddle filter; rugi atmosfer dua arah $L_{\text{atm}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{tot}}$ total faktor rugi linier ($&gt;1$); dalam dB dijumlahkan sebagai pengurang margin SNR.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4 L_{\text{tot}}}$; setiap rugi $12\text{ dB}$ memangkas jangkauan maksimum menjadi setengahnya [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika total rugi sistem $L_{\text{tot}} = 6\text{ dB}$ ($3{,}981$), $R_{\max}$ pada contoh Subbab 3.B turun dari $39{,}79\text{ km}$ menjadi $28{,}17\text{ km}$. Latihan: buat tabel anggaran daya dalam dB untuk radar pengawas pantai pada $R = 30\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci konstruksi pemandu gelombang atau sirkulator duplekser (bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Memperhalus model ideal Subbab 3.A agar sesuai dengan pengujian lapangan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan spesifikasi jangkauan brosur pabrikan tanpa memverifikasi asumsi nilai $\sigma$ dan $L_{\text{tot}}$.</p>
  </details>
  <details>
  <summary><h3>E. Bentuk persamaan radar untuk radar bistatik dan *clutter*</h3></summary>
  <p><strong>Catatan:</strong> Memperluas persamaan jangkauan pada konfigurasi pemancar-penerima terpisah serta rasio sinyal terhadap *clutter* [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodifikasi hukum jangkauan untuk lintasan tak simetris $R_t R_r$ serta mengevaluasi kondisi keterbatasan *clutter* permukaan.</p>
  <h4>Poin bahasan</h4><p>Peran jarak pemancar-target $R_t$ dan target-penerima $R_r$; penampang radar bistatik $\sigma_b$; rasio sinyal terhadap *clutter* (SCR) saat gema permukaan lebih kuat dari derau termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_t, R_r$ jarak lintasan datang dan pantul (m); $A_c$ luas sel *clutter* ($\text{m}^2$); $\sigma^0$ koefisien hamburan permukaan ($\text{m}^2/\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_r = \frac{P_t G_t G_r \lambda^2 \sigma_b}{(4\pi)^3 R_t^2 R_r^2}$; untuk permukaan: $SCR = \frac{\sigma}{\sigma^0 A_c}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kapal kecil $\sigma = 10\text{ m}^2$ pada laut berombak dengan $\sigma^0 = -30\text{ dB}$ ($10^{-3}$) dan sel *clutter* $A_c = 10^4\text{ m}^2$ menghasilkan $SCR = 1{,}0$ ($0\text{ dB}$). Latihan: hitung pengurangan lebar pulsa yang diperlukan agar $SCR$ naik $10\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau prinsip anggaran daya bistatik dan *clutter* sederhana; teknik supresi *clutter* MTI dibahas di Bab 5–6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menyiapkan pemahaman mengenai gema permukaan untuk Bab 7 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kinerja radar laut hanya memakai lantai derau termal padahal sistem dibatasi oleh *clutter* gelombang laut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Modulasi Pulsa, Kompresi Pulsa, dan Filter Cocok (Matched Filter)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara memisahkan kebutuhan energi pulsa tinggi dari resolusi jarak halus menggunakan pemrosesan filter cocok dan modulasi frekuensi linier (LFM).</p>
  <details>
  <summary><h3>A. Konflik energi pulsa dan resolusi jarak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pulsa polos tidak dapat sekaligus memberikan jangkauan jauh dan resolusi tajam [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan energi pulsa $E = P_t\tau$ dan menjelaskan bagaimana perluasan spektrum melalui modulasi mematahkan batas $\Delta R = c\tau/2$.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan daya puncak pemancar; kebergantungan SNR keluaran pada energi total pulsa bukan daya puncak semata; konsep rasio kompresi pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_p = P_t\,\tau$ energi pulsa (J); $B$ lebar pita modulasi (Hz); $PCR = \tau B$ rasio kompresi pulsa (*time-bandwidth product*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi terjaga saat $P_t\tau$ tetap; resolusi pasca-kompresi menjadi $\Delta R = \frac{c}{2B}$ tanpa memendekkan durasi fisik pulsa $\tau$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa $\tau = 100\,\mu\text{s}$ polos memiliki $\Delta R = 14{,}99\text{ km}$. Dengan modulasi lebar pita $B = 50\text{ MHz}$, $PCR = 5000$ ($36{,}99\text{ dB}$) dan $\Delta R$ menyusut tajam menjadi $3{,}00\text{ m}$. Latihan: hitung $B$ minimum agar $\Delta R = 1{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisis energi-bandwidth; implementasi digital FFT dibahas pada referensi lanjutan pemrosesan sinyal.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari Bab 2.B dan menjadi fondasi seluruh Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperpanjang pulsa termodulasi akan memperburuk resolusi jarak seperti pada pulsa polos.</p>
  </details>
  <details>
  <summary><h3>B. Teori filter cocok (*matched filter*)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respons impuls penerima yang memaksimalkan rasio sinyal terhadap derau pada satu saat cuplik [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan respons impuls $h(t)$ filter cocok dan menunjukkan bahwa SNR keluaran maksimum bergantung pada rasio energi sinyal terhadap kerapatan derau.</p>
  <h4>Poin bahasan</h4><p>Fungsi autokorelasi sinyal; respons impuls cermin-waktu $h(t) = s^*(T_0 - t)$; keluaran puncak $SNR_{\text{out}} = 2E_p / N_0$ pada derau putih.</p>
  <h4>Definisi &amp; notasi</h4><p>$s(t)$ bentuk gelombang pancar kompleks; $h(t)$ respons impuls filter cocok; $N_0 = k_B T_0 NF$ rapat spektral daya derau (W/Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$h(t) = s^*(T_0 - t)$ dan $SNR_{\max} = \frac{2 E_p}{N_0}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa diterima dengan $P_r = 10^{-13}\text{ W}$ dan $\tau = 10\,\mu\text{s}$ ($E_p = 10^{-18}\text{ J}$) pada $N_0 = 10^{-20}\text{ W/Hz}$ menghasilkan $SNR_{\max} = 200$ ($23{,}01\text{ dB}$). Latihan: gambarkan keluaran filter cocok segitiga untuk pulsa segiempat polos.</p>
  <h4>Batas Cakupan</h4><p>Optimalitas berlaku untuk derau putih Gaussian aditif; jika didominasi *clutter* berkorelasi, diperlukan *whitening filter*.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4.A dan dipakai pada LFM di Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka filter cocok melestarikan bentuk asli pulsa segiempat pancar.</p>
  </details>
  <details>
  <summary><h3>C. Modulasi frekuensi linier (LFM / *chirp*)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sinyal *chirp* yang frekuensi sesaatnya disapu linier terhadap waktu [S-2][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fase kuadratik LFM, laju sapuan (*chirp rate*), dan lebar puncak utama keluaran korelasi berupa fungsi $\text{sinc}$.</p>
  <h4>Poin bahasan</h4><p>Fase sesaat $\phi(t) = \pi K t^2$; frekuensi sesaat $f(t) = Kt$; spektrum mendekati persegi selebar $B = K\tau$; selubung keluaran filter cocok berbentuk $|\text{sinc}(Bt)|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$K = B/\tau$ laju *chirp* (Hz/s); $B$ lebar pita sapuan (Hz); $\tau$ durasi pulsa (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$s(t) = \text{rect}(t/\tau)\exp(j\pi K t^2)$; puncak utama keluaran memiliki lebar $-3\text{ dB}$ sekitar $0{,}89/B$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $B = 50\text{ MHz}$ dan $\tau = 100\,\mu\text{s}$, laju sapuan $K = 5{,}0 \times 10^{11}\text{ Hz/s}$. Pita samping pertama fungsi sinc berada pada $-13{,}2\text{ dB}$. Latihan: hitung beda frekuensi antara awal dan akhir pulsa LFM $10\,\mu\text{s}$ dengan $K = 2\text{ MHz}/\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada LFM ideal; kopling jarak-Doppler dianalisis di Subbab 4.D.</p>
  <h4>Keterkaitan</h4><p>Merupakan gelombang utama untuk radar FMCW (Bab 9) dan SAR (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju sapuan frekuensi $K$ dan frekuensi pembawa $f_0$ adalah besaran yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi ambiguitas dan kopling jarak-Doppler</h3></summary>
  <p><strong>Catatan:</strong> Memetakan respons filter cocok pada bidang tunda waktu versus pergeseran frekuensi Doppler [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kontur fungsi ambiguitas pulsa polos dan LFM serta menghitung pergeseran jarak semu akibat efek Doppler.</p>
  <h4>Poin bahasan</h4><p>Definisi $|\chi(\tau_d, f_d)|^2$; prinsip konservasi volume fungsi ambiguitas; puncak punggungan miring pada LFM (*range-Doppler coupling*).</p>
  <h4>Definisi &amp; notasi</h4><p>$\chi(\tau_d, f_d)$ fungsi ambiguitas kompleks; $\tau_d$ selisih waktu tunda (s); $f_d$ pergeseran frekuensi Doppler (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran waktu puncak LFM akibat Doppler adalah $\Delta t_d = -f_d / K$, sehingga galat jarak semu $\Delta R_{\text{err}} = -\frac{c\,f_d}{2K}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $K = 5\times 10^{11}\text{ Hz/s}$ dan target ber-Doppler $f_d = 10\text{ kHz}$, tunda bergeser $20\text{ ns}$ ($\Delta R_{\text{err}} = -3{,}0\text{ m}$). Latihan: hitung apakah galat ini melampaui $\Delta R$ pada Subbab 4.C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis kode polifase Costas; berfokus pada efek fisis LFM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan efek Doppler di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek kemiringan *range-Doppler* saat melacak target hipersonik atau satelit orbit rendah.</p>
  </details>
  <details>
  <summary><h3>E. Pengkodean fase biner (kode Barker dan PRN)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif kompresi pulsa menggunakan lompatan fase diskret $0$ dan $\pi$ [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan kode fase Barker dan urutan *pseudorandom noise* (PRN) dalam kompresi sinyal radar dan navigasi GPS.</p>
  <h4>Poin bahasan</h4><p>Panjang kode Barker (hingga 13 bit); tingkat *sidelobe* puncak $-22{,}3\text{ dB}$ untuk Barker-13; kaitan langsung dengan kode modulasi C/A pada GPS.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_c$ jumlah chip per pulsa; $t_c = \tau/N_c$ durasi satu chip (s); $PSL$ rasio *peak sidelobe* (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi jarak ditentukan durasi chip: $\Delta R = c\,t_c / 2$; penguatan puncak koheren $20\log_{10}(N_c)$ dB terhadap satu chip [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kode Barker-13 dengan $t_c = 0{,}2\,\mu\text{s}$ ($\tau = 2{,}6\,\mu\text{s}$) memberi $\Delta R = 30\text{ m}$ dan $PSL = -22{,}3\text{ dB}$. Latihan: hitung panjang chip GPS C/A ($1{,}023\text{ Mchip/s}$) dalam satuan meter ($293{,}05\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip fisis korelasi fase; tidak menurunkan aljabar polinom generator LFSR secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung konseptual ke sinyal navigasi GPS pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka kode Barker memiliki panjang tak terbatas; secara matematis kode Barker biner hanya terbukti sampai panjang 13.</p>
  </details>
  <details>
  <summary><h3>F. Pengendalian *range sidelobe* dengan pembobotan jendela</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi antara pelebaran puncak utama dan penekanan pita samping palsu pada keluaran kompresi pulsa [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih fungsi jendela (*Hamming*, *Hanning*, atau *Kaiser*) untuk menekan *sidelobe* tanpa mengorbankan resolusi jarak secara berlebihan.</p>
  <h4>Poin bahasan</h4><p>Asal pita samping $-13{,}2\text{ dB}$ pada spektrum persegi; fungsi jendela frekuensi; rugi SNR (*processing loss*) akibat pembobotan tak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>$w(f)$ fungsi pembobot jendela; $PSL$ tingkat *peak sidelobe* (dB); $\alpha_w$ faktor pelebaran berkas utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran tertimbang dihitung dari $\text{IFFT}\{W(f)\,S(f)\,S^*(f)\}$. Jendela *Hamming* menekan *sidelobe* hingga sekitar $-42{,}7\text{ dB}$ dengan pelebaran puncak utama $\sim 1{,}47\times$ dan rugi SNR $\sim 1{,}3\text{ dB}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pesawat kecil ber-RCS $1\text{ m}^2$ berada di sebelah kapal besar ber-RCS $1000\text{ m}^2$ ($+30\text{ dB}$), tanpa jendela ia tertutupi *sidelobe* $-13{,}2\text{ dB}$ milik kapal. Latihan: pilih jendela yang menjamin target kecil tetap terlihat di atas *sidelobe*.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi kompromi spektral; penurunan numerik koefisien filter digital diserahkan ke buku pemrosesan sinyal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4 dan menjadi bekal pemrosesan citra SAR di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih jendela tanpa memperhatikan pelebaran puncak utama yang dapat menggabungkan dua target rapat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Efek Doppler pada Sistem Radar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan pergeseran frekuensi dua arah pada pantulan gelombang elektromagnetik dari benda bergerak beserta aplikasi radar gelombang kontinu (CW) dan filter MTI.</p>
  <details>
  <summary><h3>A. Penurunan pergeseran frekuensi Doppler dua arah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pergeseran frekuensi radar bernilai dua kali pergeseran satu arah sumber suara/cahaya [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $f_d = 2 v_r f_0 / c$ pada aproksimasi non-relativistik dan menentukan tanda positif/negatif sesuai arah gerak target.</p>
  <h4>Poin bahasan</h4><p>Gerak target terhadap pemancar diam (pergeseran pertama) dan sebagai sumber pantul terhadap penerima (pergeseran kedua); komponen kecepatan radial $v_r = v\cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_0$ frekuensi pancar (Hz); $f_d$ pergeseran frekuensi Doppler (Hz); $v_r$ kecepatan radial mendekat (m/s); $\lambda = c/f_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_d = \frac{2\,v_r\,f_0}{c} = \frac{2\,v_r}{\lambda}$ (bernilai positif bila mendekat, negatif bila menjauh; berlaku untuk $v_r \ll c$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar lalu lintas pita K ($24{,}150\text{ GHz}$) mengukur mobil $v = 108\text{ km/jam}$ ($30{,}0\text{ m/s}$) lurus mendekat, memberi $f_d = 4833{,}34\text{ Hz}$. Pada pita X ($10{,}525\text{ GHz}$) didapat $2106{,}46\text{ Hz}$, dan pada pita Ka ($34{,}700\text{ GHz}$) didapat $6944{,}80\text{ Hz}$. Latihan: hitung $f_d$ untuk tetes hujan $v_r = 25\text{ m/s}$ pada radar S-band $2{,}8\text{ GHz}$ ($466{,}99\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan non-relativistik akurat untuk semua kendaraan, pesawat, dan cuaca ($v/c &lt; 10^{-5}$); efek relativistik kecepatan tinggi tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar radar lalu lintas (Bab 9) dan radar cuaca Doppler (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 karena memakai rumus Doppler satu arah akustik.</p>
  </details>
  <details>
  <summary><h3>B. Radar gelombang kontinu (CW) dan heterodin</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme pencampuran sinyal pancar dan gema untuk mengekstrak frekuensi audio Doppler [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip deteksi heterodin pada radar CW sederhana dan menunjukkan mengapa CW polos tidak mampu mengukur jarak.</p>
  <h4>Poin bahasan</h4><p>Konsep pemancar dan penerima simultan; pencampur (*mixer*) menghasilkan frekuensi selisih $|f_r - f_0| = |f_d|$; keterbatasan ketiadaan penanda waktu untuk jarak.</p>
  <h4>Definisi &amp; notasi</h4><p>$s_t(t) = A\cos(2\pi f_0 t)$; $s_r(t) = B\cos(2\pi(f_0 + f_d)t + \phi)$; frekuensi detak (*beat*) $f_b = |f_d|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran *mixer* setelah filter lolos rendah sebanding dengan $\cos(2\pi f_d t + \phi)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar kecepatan olahraga pita X ($10{,}5\text{ GHz}$) menghasilkan sinyal detak $1{,}4\text{ kHz}$ yang berarti kecepatan bola $v_r = 20{,}0\text{ m/s}$. Latihan: jelaskan mengapa radar CW biasa tidak dapat membedakan dua mobil pada jarak berbeda bila keduanya melaju $80\text{ km/jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain penguat *mixer* dioda atau isolasi sirkulator perangkat keras (bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5.A dan menjadi fondasi modulasi FMCW di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira radar CW dapat mendeteksi arah mendekat atau menjauh hanya dari satu saluran nyata tanpa pengolahan I/Q.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi kuadratur I/Q dan pemisahan tanda kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana saluran *in-phase* ($I$) dan *quadrature* ($Q$) membedakan target mendekat dan menjauh [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan sinyal kompleks baseband $I(t) + jQ(t)$ dan menentukan arah gerak target dari tanda beda fasa antar-saluran.</p>
  <h4>Poin bahasan</h4><p>Pencampuran dengan $\cos(2\pi f_0 t)$ dan $-\sin(2\pi f_0 t)$; rotasi fasor searah vs berlawanan jarum jam; spektrum Doppler dua sisi ($-f_d$ hingga $+f_d$).</p>
  <h4>Definisi &amp; notasi</h4><p>$I(t) = A\cos(2\pi f_d t + \phi_0)$; $Q(t) = A\sin(2\pi f_d t + \phi_0)$; sinyal analitik $x(t) = I(t) + jQ(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju perubahan fase $\frac{d\phi}{dt} = 2\pi f_d$ positif untuk target mendekat dan negatif untuk menjauh [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pesawat melaju sama cepat ($v = 100\text{ m/s}$), satu mendekat dan satu menjauh terhadap radar pita S ($f_0 = 3{,}0\text{ GHz}$); geseran Doppler-nya adalah $\pm f_d = \pm\frac{2(100)(3{,}0\times 10^9)}{299{.}792{.}458} \approx \pm 2001{,}4\text{ Hz}$ dengan laju perubahan fase $d\phi/dt = 2\pi f_d \approx \pm 12{.}575\text{ rad/s}$. Di spektrum FFT I/Q, keduanya muncul sebagai puncak terpisah di $+2001{,}4\text{ Hz}$ dan $-2001{,}4\text{ Hz}$. Latihan: tentukan apakah target mendekat atau menjauh jika $Q$ tertinggal $90^\circ$ di belakang $I$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan keseimbangan amplitudo dan fasa $I/Q$ ideal; teknik kalibrasi ketidakseimbangan dibahas ringkas di referensi DSP radar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5.B dan penting bagi radar cuaca Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan saluran $Q$ saat ingin memetakan sirkulasi angin masuk dan keluar pada tornado.</p>
  </details>
  <details>
  <summary><h3>D. Indikator target bergerak (*Moving Target Indication*, MTI)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan pergeseran fase antar-pulsa untuk menekan *clutter* tanah yang diam [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis pengurangan dua pulsa berurutan (*two-pulse canceller*) dan menemukan lokasi kecepatan buta (*blind speeds*).</p>
  <h4>Poin bahasan</h4><p>Prinsip pembatalan sinyal stasioner; respons frekuensi $H(f_d) = 2j\sin(\pi f_d T_r)$; munculnya nol periodik pada kelipatan $PRF$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y[m] = x[m] - x[m-1]$; $v_{\text{blind}}$ kecepatan radial saat target terlihat diam akibat alias fasa $2\pi$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$|H(f_d)| = 2|\sin(\pi f_d / PRF)|$; kecepatan buta memenuhi $v_{\text{blind},k} = k\frac{\lambda\,PRF}{2}$ untuk $k = 1,2,3,\dots$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar S-band ($\lambda = 10{,}71\text{ cm}$) dengan $PRF = 1000\text{ Hz}$ memiliki kecepatan buta pertama $53{,}55\text{ m/s}$ ($192{,}8\text{ km/jam}$). Latihan: hitung $v_{\text{blind},1}$ jika frekuensi naik ke pita X ($\lambda = 3{,}0\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau *canceller* dua dan tiga pulsa dasar; adaptasi filter ruang-waktu (STAP) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis ambiguitas Doppler pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *clutter* pohon tertiup angin terhapus sempurna oleh pembatal dua pulsa.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum Doppler dan pelebaran spektral (*spectrum width*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan informasi tambahan yang muncul saat target berupa kumpulan hamburan acak seperti hujan atau baling-baling [S-1][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan lebar spektrum Doppler $\sigma_v$ sebagai indikator turbulensi atmosfer atau gerak rotasi internal target.</p>
  <h4>Poin bahasan</h4><p>Momen spektral Doppler (ke-$0$: daya, ke-$1$: kecepatan rata-rata, ke-$2$: lebar spektrum); kontribusi *wind shear*, turbulensi, dan gerak jatuh berbeda ukuran tetes.</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{v}$ kecepatan radial rata-rata (m/s); $\sigma_v$ lebar spektrum Doppler (m/s); $S(v)$ kerapatan daya spektral Doppler.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\bar{v} = \frac{\int v S(v)\,dv}{\int S(v)\,dv}$ dan $\sigma_v^2 = \frac{\int (v-\bar{v})^2 S(v)\,dv}{\int S(v)\,dv}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar cuaca mendeteksi awan hujan berlapis (*stratiform*) dengan $\sigma_v \approx 1\text{ m/s}$ dibandingkan awan konvektif bergolak dengan $\sigma_v &gt; 6\text{ m/s}$. Latihan: jelaskan mengapa *velocity folding* juga mengganggu estimasi $\bar{v}$ dan $\sigma_v$.</p>
  <h4>Batas Cakupan</h4><p>Penafsiran meteorologis lanjutan mengenai pola mesosiklon disajikan lebih fokus di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan Bab 8 tentang radar cuaca.</p>
  <h4>Kesalahan umum</h4><p>Mengira lebar spektrum Doppler yang besar selalu disebabkan galat instrumen radar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Dilema Doppler dan Resolusi Ambiguitas Jarak-Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan keterbatasan fundamental pencuplikan pulsa radar yang mempertentangkan jangkauan tak ambigu dan kecepatan tak ambigu secara serentak.</p>
  <details>
  <summary><h3>A. Kecepatan tak ambigu Doppler (batas Nyquist waktu lambat)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas kecepatan radial tanpa pelipatan spektrum (*aliasing*) akibat laju cuplik $PRF$ [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas kecepatan Nyquist $v_u = \pm\lambda\,PRF/4$ dan mengenali kecepatan terlipat pada pengamatan.</p>
  <h4>Poin bahasan</h4><p>Teorema Nyquist pada *slow time* ($f_{d,\max} = \pm PRF/2$); konversi ke kecepatan radial; visualisasi *velocity aliasing* pada peta cuaca.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_u$ kecepatan tak ambigu (Nyquist, m/s); $f_{d,\text{alias}}$ frekuensi terlipat (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_u = \frac{\lambda\,PRF}{4}$. Jika kecepatan nyata melampaui $+v_u$, nilai terbaca melompat ke $v_{\text{ukur}} = v_{\text{nyata}} - 2v_u$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk radar cuaca S-band ($2{,}8\text{ GHz}$, $\lambda = 10{,}71\text{ cm}$), $PRF = 300\text{ Hz}$ memberi $v_u = \pm 8{,}03\text{ m/s}$; $PRF = 1000\text{ Hz}$ memberi $\pm 26{,}77\text{ m/s}$; $PRF = 1200\text{ Hz}$ memberi $\pm 32{,}12\text{ m/s}$. Latihan: jika angin bertiup $+35\text{ m/s}$ pada $PRF = 1000\text{ Hz}$, berapa nilai kecepatan yang ditampilkan radar? ($-18{,}54\text{ m/s}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada radar berpulsa dengan PRF seragam; teknik PRF berganda dibahas pada Subbab 6.C.</p>
  <h4>Keterkaitan</h4><p>Menggunakan $f_d$ dari Bab 5.A dan $PRF$ dari Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pelipatan kecepatan dapat dihilangkan dengan menaikkan daya pancar $P_t$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan dilema Doppler</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan batas $R_u$ dan $v_u$ menjadi produk tetap yang hanya bergantung pada panjang gelombang [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan $R_u\,v_u = c\lambda/8$ dan mengevaluasi trade-off antara pemilihan PRF rendah, sedang, dan tinggi.</p>
  <h4>Poin bahasan</h4><p>Perkalian $R_u = c/(2PRF)$ dengan $v_u = \lambda\,PRF/4$; konsekuensi tidak mungkin memaksimalkan keduanya sekaligus dengan PRF tunggal; perbandingan rezim *Low/Medium/High PRF*.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_u$ (m), $v_u$ (m/s), konstanta dilema $c\lambda/8$ ($\text{m}^2/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_u\,v_u = \frac{c\,\lambda}{8}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada radar cuaca S-band ($2{,}8\text{ GHz}$, $\lambda = 10{,}71\text{ cm}$), diperoleh $R_u\,v_u = 4{,}012\times 10^6\text{ m}^2/\text{s}$. Jika dikehendaki $R_u = 400\text{ km}$, maka $v_u$ terpaksa menyusut hingga $\pm 10{,}0\text{ m/s}$. Latihan: hitung produk $R_u v_u$ untuk radar pita X ($9{,}4\text{ GHz}$).</p>
  <h4>Batas Cakupan</h4><p>Dilema ini berlaku bagi sistem radar pulsa Doppler monostatik dengan PRF konstan; radar CW murni tidak dibatasi $R_u$.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2.C dan Bab 6.A ke dalam satu kendala desain fundamental.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar diameter antena dapat meningkatkan nilai produk $R_u\,v_u$.</p>
  </details>
  <details>
  <summary><h3>C. Teknik *staggered PRF* dan *dual-PRF*</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana selang-seling dua atau lebih PRF memperluas rentang pengukuran jarak dan kecepatan tak ambigu [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang kecepatan tak ambigu gabungan dari pasangan rasio bilangan bulat PRF menggunakan teorema sisa Tiongkok (*Chinese Remainder Theorem*).</p>
  <h4>Poin bahasan</h4><p>Pola pergantian PRF antar-CPI (*batch*) atau antar-pulsa (*staggered*); perluasan $v_{u,\text{eff}}$; sensitivitas terhadap derau estimasi kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$PRF_1, PRF_2$ pasangan PRF dengan rasio $m:n$ saling prima; $v_{u1}, v_{u2}$ batas Nyquist masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk *dual-PRF* rasio $PRF_1/PRF_2 = (n+1)/n$ atau $m/n$, kecepatan tak ambigu efektif adalah $v_{u,\text{eff}} = \frac{\lambda}{4}\,\text{KPK}(PRF_1, PRF_2)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rasio $PRF_1 = 900\text{ Hz}$ dan $PRF_2 = 1200\text{ Hz}$ (rasio $3:4$) memiliki KPK efektif $3600\text{ Hz}$ sehingga pada $\lambda = 10{,}71\text{ cm}$, $v_{u,\text{eff}} = \pm 96{,}4\text{ m/s}$. Latihan: verifikasi apakah nilai kecepatan $+40\text{ m/s}$ konsisten pada kedua PRF.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci algoritma *dealiasing* 2D citra cuaca kompleks; berfokus pada prinsip fisik PRF berganda.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis atas dilema Doppler Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua PRF yang sangat berdekatan sehingga selisih fase terukur mudah terganggu oleh derau.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi *Pulse-Doppler* dan klasifikasi PRF rendah, sedang, tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi operasional radar pengawas udara, tempur, dan cuaca dalam menangani *clutter* dan ambiguitas [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan aplikasi ke pilihan *Low PRF*, *Medium PRF*, atau *High PRF* beserta konsekuensi zona buta (*blind zone*).</p>
  <h4>Poin bahasan</h4><p>Low PRF (bebas ambigu jarak, tinggi ambigu Doppler); High PRF (bebas ambigu Doppler, banyak lipatan jarak); Medium PRF (kompromi dengan pelipatan ganda dan *burst* beragam).</p>
  <h4>Definisi &amp; notasi</h4><p>*Eclipsing* (kebutaan saat pemancar aktif menyala); *notch* filter *clutter* kecepatan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persentase *eclipsing* sebanding dengan siklus kerja $D = \tau / T_r$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar pelacak *High PRF* ($100\text{ kHz}$) memiliki $R_u = 1{,}5\text{ km}$ namun mampu mengukur pesawat jet hingga $&gt;500\text{ m/s}$ tanpa pelipatan Doppler. Latihan: pilih rezim PRF untuk radar cuaca berjarak $250\text{ km}$ dan jelaskan komprominya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisis pengoperasian; tidak membahas prosedur taktis militer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan aplikasi radar cuaca (Bab 8) dan radar lalu lintas (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter *clutter* utama terlalu lebar pada Low PRF sehingga target pesawat tangensial ikut terhapus.</p>
  </details>
  <details>
  <summary><h3>E. Resolusi Doppler dan integrasi spektral koheren</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pemisahan minimum kecepatan dua target pada jarak yang sama menggunakan FFT sepanjang CPI [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi kecepatan $\Delta v$ dari durasi pengamatan koheren $T_{\text{CPI}}$ dan memahami pengaruh pembobotan jendela spektral.</p>
  <h4>Poin bahasan</h4><p>Lebar bin frekuensi FFT $\Delta f_d = 1/T_{\text{CPI}}$; hubungan $\Delta v = \lambda/(2 T_{\text{CPI}})$; efek kebocoran spektral (*spectral leakage*).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{CPI}} = M T_r$ waktu tinggal koheren (s); $\Delta v$ resolusi kecepatan radial (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta v = \frac{\lambda}{2\,T_{\text{CPI}}} = \frac{\lambda\,PRF}{2M}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar S-band ($\lambda = 10{,}71\text{ cm}$) dengan $PRF = 1000\text{ Hz}$ dan $M = 128$ pulsa ($T_{\text{CPI}} = 0{,}128\text{ s}$) memberi $\Delta v = 0{,}42\text{ m/s}$. Latihan: hitung $M$ minimum untuk memisahkan dua target berselisih $0{,}2\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan target tetap berada dalam satu *range bin* selama $T_{\text{CPI}}$ (belum terjadi *range cell migration*).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan analisis *Doppler centroid* pada SAR di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira *zero-padding* pada FFT meningkatkan resolusi kecepatan fisis yang sebenarnya hanya ditentukan oleh $T_{\text{CPI}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penampang Radar (Radar Cross Section, RCS) dan Hamburan Target</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana geometri, ukuran relatif terhadap panjang gelombang, sifat dielektrik, dan fluktuasi orientasi menentukan besar gema pantul suatu sasaran.</p>
  <details>
  <summary><h3>A. Definisi fisis RCS dan rezim hamburan Rayleigh–Mie–Optik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga rezim hamburan gelombang elektromagnetik berdasarkan rasio keliling sasaran terhadap panjang gelombang [S-1][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung RCS bola logam sederhana pada rezim Rayleigh dan optik serta menjelaskan osilasi resonansi Mie.</p>
  <h4>Poin bahasan</h4><p>Definisi batas tak hingga $\sigma = \lim_{R\to\infty} 4\pi R^2 |E_s/E_i|^2$; rezim Rayleigh ($ka \ll 1$, hukum $\lambda^{-4}$); resonansi Mie ($ka \sim 1$); batas optik ($ka \gg 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$k = 2\pi/\lambda$ bilangan gelombang ($\text{rad/m}$); $a$ jari-jari bola (m); $\sigma$ RCS ($\text{m}^2$ atau dBsm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bola konduktor sempurna: Rayleigh $\sigma \approx 9\pi k^4 a^6$; optik $\sigma = \pi a^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola logam $a = 0{,}5\text{ m}$ pada pita S ($\lambda = 10\text{ cm}$, $ka = 31{,}4$) berada di rezim optik dengan $\sigma = \pi(0{,}5)^2 = 0{,}785\text{ m}^2$ ($-1{,}05\text{ dBsm}$). Latihan: mengapa tetes hujan ($a = 1\text{ mm}$) pada $f = 2{,}8\text{ GHz}$ mengikuti hukum Rayleigh $\sigma \propto D^6/\lambda^4$?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri bola ideal sebagai tolok ukur kalibrasi radar; objek kompleks diuraikan pada Subbab 7.B.</p>
  <h4>Keterkaitan</h4><p>Meneruskan parameter $\sigma$ dari persamaan jangkauan Bab 3.A ke dasar fisika hamburan radar cuaca (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai RCS dengan luas penampang geometris fisik benda pada semua frekuensi dan bentuk.</p>
  </details>
  <details>
  <summary><h3>B. Hamburan spekular, reflektor sudut (*corner reflector*), dan bentuk siluman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa orientasi bidang pantul dan sudut siku-siku mendominasi kekuatan gema jauh melebihi ukuran fisik benda [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung RCS puncak pelat datar dan reflektor trihedral serta menjelaskan strategi pengurangan RCS.</p>
  <h4>Poin bahasan</h4><p>Hamburan cermin (spekular) pada pelat datar; pemantulan balik tiga kali pada reflektor trihedral sudut siku; pembentukan faset miring dan penyerap gelombang (RAM).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_p$ luas pelat datar ($\text{m}^2$); $L_c$ panjang rusuk reflektor trihedral (m); $\sigma_{\max}$ RCS maksimum ($\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelat datar tegak lurus: $\sigma_{\max} = \frac{4\pi A_p^2}{\lambda^2}$; trihedral segitiga: $\sigma_{\max} = \frac{4\pi L_c^4}{3\lambda^2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reflektor trihedral logam berukuran kecil $L_c = 0{,}5\text{ m}$ pada pita X ($\lambda = 3\text{ cm}$) menghasilkan $\sigma_{\max} = 290{,}9\text{ m}^2$ ($24{,}6\text{ dBsm}$), setara pantulan kapal besar! Latihan: bandingkan dengan RCS pelat datar $0{,}5\times 0{,}5\text{ m}$ tepat tegak lurus.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip fisis geometri hamburan; tidak membahas teknologi manufaktur material siluman militer rahasia.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 7.A dan dipakai pada kalibrasi citra SAR (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira reflektor sudut hanya memantulkan gelombang jika ditempatkan tepat tegak lurus satu arah seperti cermin datar.</p>
  </details>
  <details>
  <summary><h3>C. Fluktuasi RCS dan model statistik Swerling</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan variasi amplitudo pantulan akibat perubahan sudut pandang pesawat atau kapal di lapangan [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kasus Swerling 0, 1–2 (banyak pemantul acak setara), dan 3–4 (satu pemantul dominan ditambah banyak pemantul kecil).</p>
  <h4>Poin bahasan</h4><p>Pola interferensi konstruktif-destruktif antar-titik pantul; distribusi eksponensial (Swerling 1/2) vs chi-kuadrat 4 derajat bebas (Swerling 3/4); beda fluktuasi *scan-to-scan* vs *pulse-to-pulse*.</p>
  <h4>Definisi &amp; notasi</h4><p>$p(\sigma)$ fungsi rapat peluang RCS; $\bar{\sigma}$ nilai RCS rata-rata ($\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Swerling 1/2: $p(\sigma) = \frac{1}{\bar{\sigma}}\exp(-\sigma/\bar{\sigma})$. Swerling 3/4: $p(\sigma) = \frac{4\sigma}{\bar{\sigma}^2}\exp(-2\sigma/\bar{\sigma})$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pesawat jet yang bergoyang $0{,}5^\circ$ pada pita X dapat mengalami jatuh sinyal $&gt;15\text{ dB}$ akibat interferensi destruktif antar-mesin dan sayap. Latihan: jelaskan mengapa *pulse-to-pulse* (Swerling 2/4) membantu integrasi pada $P_d$ tinggi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup ringkasan statistik Swerling standar; simulasi elektromagnetik penuh (MoM/PO) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis deteksi $P_d$ dan $P_{fa}$ dari Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai RCS konstan Swerling 0 untuk target nyata kompleks tanpa menyediakan margin SNR tambahan.</p>
  </details>
  <details>
  <summary><h3>D. Polarisasi gelombang dan matriks hamburan (*scattering matrix*)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perbedaan pantulan polarisasi linear $HH$, $VV$, $HV$, dan $VH$ mengungkap bentuk dan orientasi target [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca elemen matriks hamburan Sinclair $2\times 2$ dan membedakan hamburan tunggal (permukaan), ganda (*double-bounce*), dan volume.</p>
  <h4>Poin bahasan</h4><p>Definisi ko-polarisasi ($HH, VV$) dan polarisasi silang ($HV, VH$); simetri resiprositas monostatik ($S_{HV}=S_{VH}$); kepekaan polarisasi terhadap batang vertikal dan kanopi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{S} = \begin{bmatrix} S_{HH} &amp; S_{HV} \\ S_{VH} &amp; S_{VV} \end{bmatrix}$ matriks hamburan kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya terhambur pada saluran $pq$ memenuhi $\sigma_{pq} = 4\pi |S_{pq}|^2$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gedung kota menghasilkan pantulan *double-bounce* kuat ($HH$ dan $VV$ berbeda fasa $180^\circ$), sedangkan hutan lebat memicu polarisasi silang $HV$ tinggi akibat hamburan berulang ranting; untuk ilustrasi kuantitatif dari matriks hamburan, jika $|S_{VV}| = 0{,}5\text{ m}$ maka penampang hamburan radarnya adalah $\sigma_{VV} = 4\pi|S_{VV}|^2 = 4\pi(0{,}25) = \pi \approx 3{,}14\text{ m}^2$ ($4{,}97\text{ dBsm}$). Latihan: hitung $\sigma_{HV}$ dalam $\text{m}^2$ dan $\text{dBsm}$ jika $|S_{HV}| = 0{,}2\text{ m}$, lalu identifikasi mekanisme hamburan dominan pada permukaan danau tenang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan dekomposisi polarimetri penuh (Freeman-Durden/Cloude-Pottier); fokus pada fisika dasar $HH/VV/HV$.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan polarimetri radar cuaca (Bab 8) dan SAR polarimetrik (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira refleksi bola logam sempurna mengubah polarisasi linear horizontal menjadi vertikal pada hamburan balik monostatik.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan permukaan kasar dan hamburan volume (*clutter*)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekasaran permukaan tanah atau laut relatif terhadap panjang gelombang dengan kuat hamburan balik $\sigma^0$ [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria kekasaran Rayleigh untuk menilai apakah permukaan tampak mulus (gelap di radar) atau kasar (terang).</p>
  <h4>Poin bahasan</h4><p>Kriteria Rayleigh; pergeseran dari pantulan spekular menjauh ke hamburan difus balik; konstanta dielektrik air vs tanah kering; peran vegetasi sebagai medium volume. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{\text{rms}}$ simpangan baku tinggi kekasaran permukaan (m); $\theta_i$ sudut datang terhadap normal permukaan (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Permukaan dianggap halus jika $h_{\text{rms}} &lt; \frac{\lambda}{8\cos\theta_i}$ (kriteria Rayleigh) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanah dengan $h_{\text{rms}} = 2\text{ cm}$ pada $\theta_i = 30^\circ$ tampak kasar bagi pita X ($\lambda = 3\text{ cm}$, batas $4{,}3\text{ mm}$), namun jauh lebih halus bagi pita L ($\lambda = 24\text{ cm}$, batas $3{,}46\text{ cm}$). Latihan: jelaskan mengapa tumpahan minyak di laut tampak gelap pada citra SAR.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi fisis kriteria Rayleigh; model integral IEM/Oh tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan langsung dengan remote sensing Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Menilai kekasaran permukaan hanya dari skala visual mata manusia tanpa membandingkannya dengan $\lambda$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Radar Cuaca: Reflektivitas Z, Hubungan Z-R, dan Polarimetri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan fisika hamburan Rayleigh dan efek Doppler pada hidrometeor atmosfer untuk mengestimasi intensitas curah hujan, angin, dan fase presipitasi.</p>
  <details>
  <summary><h3>A. Persamaan radar untuk target cuaca terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan persamaan jangkauan radar target titik ketika seluruh volume berkas dipenuhi jutaan tetes hujan [S-1][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa daya terima radar cuaca meluruh sebagai $R^{-2}$ alih-alih $R^{-4}$ dan mendefinisikan faktor reflektivitas radar $Z$.</p>
  <h4>Poin bahasan</h4><p>Pengisian penuh volume pulsa $V_p \propto R^2\tau$; perkalian $V_p$ dengan $R^{-4}$ menghasilkan $R^{-2}$; definisi faktor dielektrik $|K_w|^2$ air cair vs es.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z = \sum D_i^6 / V_p$ faktor reflektivitas ($\text{mm}^6/\text{m}^3$); $\text{dBZ} = 10\log_{10} Z$; $|K_w|^2 \approx 0{,}93$ untuk air cair (pita S/C), $\approx 0{,}197$ untuk es.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_r = \frac{\pi^3 P_t G^2 \theta_a \theta_e c\tau |K_w|^2}{1024 \ln 2\,\lambda^2 R^2} Z$ (asumsi berkas penuh dan hamburan Rayleigh) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena $|K_w|^2$ air $\sim 4{,}7\times$ es, es yang mulai mencair di lapisan beku tampak sangat terang (*bright band*, lonjakan $\sim +6{,}7\text{ dB}$). Latihan: hitung nilai $Z$ linier untuk gema $40\text{ dBZ}$ ($10{.}000\text{ mm}^6/\text{m}^3$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim Rayleigh ($D \ll \lambda$); hujan es raksasa pada pita C/X memasuki rezim Mie.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.D (volume sel), Bab 3.A (persamaan radar), dan Bab 7.A (Rayleigh).</p>
  <h4>Kesalahan umum</h4><p>Mengira daya pantul radar cuaca meluruh dengan hukum $R^{-4}$ sama seperti pesawat tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Konversi dBZ ke laju curah hujan (hubungan $Z\text{--}R$)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan reflektivitas radar dengan intensitas hujan di permukaan memakai hukum pangkat empiris Marshall–Palmer [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi nilai $\text{dBZ}$ ke laju hujan $R_{\text{hujan}}$ (mm/jam) serta memahami ketidakpastian akibat variasi distribusi ukuran tetes (DSD).</p>
  <h4>Poin bahasan</h4><p>Rumus klasik $Z = a R_{\text{hujan}}^b$; parameter Marshall–Palmer ($a=200, b=1{,}6$) untuk hujan stratiform; variasi untuk hujan konvektif tropis; keterbatasan *bright band*.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z$ reflektivitas ($\text{mm}^6/\text{m}^3$); $R_{\text{hujan}}$ laju curah hujan (mm/jam); koefisien empiris $a, b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z = 200\,R_{\text{hujan}}^{1{,}6} \implies R_{\text{hujan}} = (Z / 200)^{1/1{,}6}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel terverifikasi Marshall–Palmer: $20\text{ dBZ} \to 0{,}65\text{ mm/jam}$; $30\text{ dBZ} \to 2{,}73\text{ mm/jam}$; $40\text{ dBZ} \to 11{,}53\text{ mm/jam}$; $50\text{ dBZ} \to 48{,}62\text{ mm/jam}$; $60\text{ dBZ} \to 205{,}05\text{ mm/jam}$. Latihan: hitung galat relatif bila memakai $a=200$ padahal hujan tropis mengikuti $a=250, b=1{,}2$ pada $40\text{ dBZ}$.</p>
  <h4>Batas Cakupan</h4><p>Hubungan $Z\text{--}R$ bersifat empiris dan membutuhkan kalibrasi penakar hujan (*rain gauge*) lokal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8.A; menjadi dasar aplikasi hidrometeorologi dan peringatan dini banjir.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi $60\text{ dBZ}$ langsung menjadi $205\text{ mm/jam}$ tanpa mengecek keberadaan hujan es (*hail contamination*).</p>
  </details>
  <details>
  <summary><h3>C. Pemindaian PPI, RHI, dan geometri kelengkungan bumi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mode sapuan antena radar cuaca serta mengapa tinggi berkas meningkat tajam terhadap jarak [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketinggian pusat berkas radar di atas permukaan bumi menggunakan aproksimasi jari-jari bumi efektif $4/3$.</p>
  <h4>Poin bahasan</h4><p>Mode PPI (*Plan Position Indicator*), RHI (*Range Height Indicator*), dan pemindaian volume; efek refraksi atmosfer standar; istilah *radar horizon* dan *overshooting*.</p>
  <h4>Definisi &amp; notasi</h4><p>$h$ tinggi berkas di atas permukaan (m); $R$ jarak miring (m); $\theta_e$ sudut elevasi (rad); $R_e' = \frac{4}{3} R_e \approx 8495\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$h \approx \sqrt{R^2 + R_e'^2 + 2 R R_e' \sin\theta_e} - R_e' + h_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\theta_e = 0{,}5^\circ$ dan $R = 200\text{ km}$ ($h_0 = 50\text{ m}$), pusat berkas sudah berada sekitar $4{,}1\text{ km}$ di atas tanah sehingga hujan dangkal di bawahnya tidak terdeteksi. Latihan: hitung jarak cakrawala radar untuk $h_0 = 100\text{ m}$ pada $\theta_e = 0^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Model $4/3$ berlaku pada atmosfer standar; fenomena *ducting* dan *super-refraction* dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan cakupan vertikal radar cuaca di daerah pegunungan dan jarak jauh.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gelombang radar selalu merambat lurus di atas bidang datar bumi.</p>
  </details>
  <details>
  <summary><h3>D. Radar polarimetrik ganda (*dual-polarization*)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pulsa horizontal dan vertikal sekaligus untuk membedakan hujan cair, salju, hujan es, dan serpihan non-cuaca [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan parameter $Z_{DR}$, $K_{DP}$, dan $\rho_{HV}$ untuk klasifikasi hidrometeor modern.</p>
  <h4>Poin bahasan</h4><p>Bentuk pipih tetes hujan besar saat jatuh; reflektivitas diferensial $Z_{DR}$; pergeseran fasa diferensial spesifik $K_{DP}$; koefisien korelasi ko-polar $\rho_{HV}$. [S-4]</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{DR} = 10\log_{10}(Z_H/Z_V)$ (dB); $\rho_{HV}$ korelasi H–V ($0\text{--}1$); $K_{DP}$ ($^\circ/\text{km}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetes hujan besar pipih: $Z_{DR} &gt; +1\text{ dB}$, $\rho_{HV} &gt; 0{,}97$. Hujan es berputar: $Z_{DR} \approx 0\text{ dB}$. Serpihan tornado/burung: $\rho_{HV} &lt; 0{,}85$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gema $60\text{ dBZ}$ dengan $Z_{DR} \approx 0\text{ dB}$ dan $\rho_{HV} \approx 0{,}90$ mengindikasikan hujan es besar, bukan semata hujan air deras. Latihan: susun kunci klasifikasi sederhana untuk membedakan hujan deras, *bright band*, dan kawanan serangga.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan lanjutan *differential attenuation correction* pada pita C/X tidak diturunkan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan matriks hamburan Bab 7.D pada pengamatan meteorologi operasional.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan $Z$ tinggi tanpa melihat $Z_{DR}$ dan $\rho_{HV}$ saat mendeteksi hujan es.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi pola angin berbahaya dengan radar cuaca Doppler</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi rotasi mesosiklon, *microburst*, dan *wind shear* dari citra kecepatan radial Doppler [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda kutub-ganda (*velocity couplet*) pada peta Doppler untuk mengenali potensi tornado dan geser angin bandara.</p>
  <h4>Poin bahasan</h4><p>Definisi angin menuju (negatif) dan menjauh (positif) pada konvensi meteorologi; pola divergen *microburst* di dekat landasan pacu; kebutuhan *dealiasing* saat angin melebihi $v_u$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta v_r$ selisih puncak kecepatan masuk-keluar (m/s); $D_c$ diameter inti rotasi (m); *shear* radial $\Delta v_r / D_c$ ($\text{s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser angin terdeteksi saat pasangan hijau-merah tajam memenuhi $|\Delta v_r| / D_c$ melampaui ambang peringatan operasional cuaca [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan kecepatan $-28\text{ m/s}$ dan $+26\text{ m/s}$ terpisah sejauh $2{,}0\text{ km}$ memberi *shear* $0{,}027\text{ s}^{-1}$, menandakan rotasi kuat di dalam awan badai. Latihan: jelaskan mengapa *velocity aliasing* (Bab 6.A) dapat menyerupai *couplet* palsu jika tidak diperiksa kontinuitas spasialnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika pengamatan Doppler; analisis dinamika termodinamika badai penuh berada di bidang ilmu atmosfer.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan memanfaatkan seluruh konsep Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Membaca kecepatan radial Doppler seolah-olah selalu merupakan kecepatan dan arah angin total sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Radar Lalu Lintas, Otomotif FMCW, dan Pemantauan Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan radar kompak pada pita X, K, Ka, dan W (77 GHz) untuk pengukuran kecepatan kendaraan dan sistem bantuan pengemudi otomatis (ADAS).</p>
  <details>
  <summary><h3>A. Radar kecepatan polisi pita X, K, dan Ka</h3></summary>
  <p><strong>Catatan:</strong> Meninjau prinsip operasi alat ukur kecepatan Doppler genggam maupun terpasang di tiang jalan [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran frekuensi Doppler kendaraan pada tiga pita resmi radar lalu lintas serta sumber kesalahan kalibrasi lapangan.</p>
  <h4>Poin bahasan</h4><p>Pita kerja umum $10{,}525\text{ GHz}$ (X), $24{,}150\text{ GHz}$ (K), dan $34{,}700\text{ GHz}$ (Ka); kalibrasi garpu tala; ketergantungan pada RCS kendaraan terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_d = 2 v\cos\theta / \lambda$; $\theta$ sudut antara arah lintasan kendaraan dan sumbu berkas radar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi langsung: $v = \frac{c\,f_d}{2 f_0 \cos\theta}$ (m/s) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sedan melaju $v = 90\text{ km/jam}$ ($25{,}0\text{ m/s}$) membentuk sudut kemiringan $\theta = 10^\circ$ terhadap berkas radar pita Ka ($f_0 = 34{,}700\text{ GHz}$), sehingga frekuensi Doppler terukur turun karena efek kosinus menjadi $f_d = \frac{2(25{,}0)(34{,}700\times 10^9)\cos 10^\circ}{299{.}792{.}458} \approx 5699{,}4\text{ Hz}$ (dibandingkan $5787{,}3\text{ Hz}$ saat lurus $\theta = 0^\circ$). Latihan: berapa frekuensi audio jika truk melaju $72\text{ km/jam}$ ($20{,}0\text{ m/s}$) pada sudut $\theta = 15^\circ$ pada pita Ka?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum tilang lalu lintas yurisdiksi tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5.A pada skala transportasi darat.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan radar selalu mengunci mobil terdekat alih-alih kendaraan ber-RCS paling besar di dalam berkas.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip radar *Frequency-Modulated Continuous Wave* (FMCW)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana gelombang kontinu tersapu linier mampu mengukur jarak dan kecepatan sekaligus dengan daya rendah [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan frekuensi detak (*beat frequency*) $f_b$ dari selisih waktu tunda gema dan menghubungkannya dengan jarak target.</p>
  <h4>Poin bahasan</h4><p>Sapuan frekuensi segitiga/gigi gergaji; pencampuran sinyal pancar dan gema; selisih frekuensi $f_b = K t_d$ sebanding dengan jarak $R$.</p>
  <h4>Definisi &amp; notasi</h4><p>$B$ lebar pita sapuan (Hz); $T_c$ durasi *chirp* (s); $K = B/T_c$ laju sapuan (Hz/s); $f_b$ frekuensi detak (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_b = K\,\frac{2R}{c} \implies R = \frac{c\,T_c\,f_b}{2B}$ (untuk target diam) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar otomotif $77\text{ GHz}$ dengan $B = 1{,}0\text{ GHz}$ dan $T_c = 50\,\mu\text{s}$ ($K = 2\times 10^{13}\text{ Hz/s}$) menghasilkan $f_b = 6{,}67\text{ MHz}$ untuk mobil pada $R = 50\text{ m}$. Latihan: hitung resolusi jarak $\Delta R = c/(2B)$ ($0{,}15\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pada tingkat fisis sinyal; perancangan MMIC CMOS/SiGe $77\text{ GHz}$ berada di bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan LFM (Bab 4.C) dan heterodin CW (Bab 5.B).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan resolusi jarak FMCW (yang ditentukan oleh $B$) dengan jangkauan maksimum (yang dibatasi laju cuplik ADC).</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan jarak dan kecepatan pada FMCW (*fast chirp* 2D-FFT)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengolahan urutan *chirp* cepat untuk membangun peta *Range-Doppler* pada kendaraan modern [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran frekuensi dalam satu *chirp* (jarak) dan perubahan fase antar-*chirp* (Doppler) tanpa ambiguitas *ghost target*.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *triangle FMCW* klasik vs *fast-chirp ramp sequence*; matriks sampel *fast time* vs *slow time*; ekstraksi puncak 2D-FFT.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_c$ jumlah *chirp* per bingkai; $T_r$ interval pengulangan *chirp* (s); $\Delta \phi = 4\pi v T_r / \lambda$ beda fasa antar-*chirp*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_u = \pm\frac{\lambda}{4 T_r}$ dan $\Delta v = \frac{\lambda}{2 N_c T_r}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $77\text{ GHz}$ ($\lambda = 3{,}89\text{ mm}$) dengan $T_r = 25\,\mu\text{s}$ dan $N_c = 128$, didapat $v_u = \pm 38{,}9\text{ m/s}$ ($140\text{ km/jam}$) dan $\Delta v = 0{,}61\text{ m/s}$. Latihan: tentukan $N_c$ agar resolusi kecepatan mencapai $0{,}3\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisis pemisahan dua dimensi; teknik pelacakan Kalman dibahas ringkas pada referensi ADAS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.E dan Bab 6.E ke sensor kendaraan modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran Doppler pada *fast chirp* dapat diabaikan untuk sasaran berkecepatan tol tanpa pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi sudut datang (DoA) dengan larik antena MIMO</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana beberapa pemancar dan penerima kompak menghasilkan sudut azimut mobil di depan kendaraan [S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda lintasan dan beda fase antar-elemen antena penerima serta resolusi sudut larik linear seragam.</p>
  <h4>Poin bahasan</h4><p>Beda fase spasial $\Delta\psi = \frac{2\pi d}{\lambda}\sin\theta$; prinsip apertur virtual MIMO ($N_t \times N_r$ kanal); keterbatasan *grating lobes* bila $d &gt; \lambda/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d$ jarak antar-elemen penerima (m); $\theta$ sudut azimut target terhadap sumbu normal larik (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut datang dari beda fasa: $\theta = \arcsin\left(\frac{\lambda\,\Delta\psi}{2\pi d}\right)$; resolusi sudut $\Delta\theta \approx \frac{\lambda}{N_{\text{virt}} d\cos\theta}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar $77\text{ GHz}$ dengan $d = \lambda/2 = 1{,}95\text{ mm}$ dan $3$ pemancar $\times$ $4$ penerima membentuk $12$ kanal virtual dengan resolusi sudut di pusat sekitar $9{,}5^\circ$. Latihan: hitung beda fasa untuk target pada $\theta = 30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci algoritma super-resolusi MUSIC/ESPRIT; fokus pada hubungan fisis fase spasial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan 3D (jarak, kecepatan, sudut) radar otomotif.</p>
  <h4>Kesalahan umum</h4><p>Memasang elemen larik dengan jarak $d &gt; \lambda/2$ pada pemindaian sudut lebar sehingga muncul bayangan sudut palsu.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi ADAS: *Adaptive Cruise Control* dan pengereman darurat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kebutuhan jangkauan dan sudut pandang radar jarak pendek, menengah, dan jauh pada kendaraan otonom [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan spesifikasi radar ($24\text{ GHz}$ vs $77\text{ GHz}$) dengan skenario deteksi titik buta, parkir, dan pengereman darurat otomatis.</p>
  <h4>Poin bahasan</h4><p>Kombinasi SRR (jarak pendek, sudut lebar), MRR (menengah), dan LRR (jauh hingga $200\text{--}250\text{ m}$); keunggulan radar di kabut dan hujan dibandingkan kamera/LiDAR.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{TTC}} = R / |v_{\text{rel}}|$ waktu menuju tabrakan (*time to collision*, s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keselamatan: jarak henti total $d_{\text{stop}} = v t_{\text{reaksi}} + \frac{v^2}{2a_{\text{rem}}}$ harus selalu lebih kecil dari jangkauan deteksi efektif [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mobil melaju $30\text{ m/s}$ ($108\text{ km/jam}$) dengan perlambatan $6\text{ m/s}^2$ dan waktu reaksi sistem $0{,}3\text{ s}$ membutuhkan jarak henti $84\text{ m}$. Latihan: bandingkan keunggulan radar dan kamera saat jarak pandang optik turun menjadi $20\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur komputer otonom atau standar keselamatan fungsional ISO 26262 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori radar FMCW ke aplikasi keselamatan transportasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan radar otomotif sendirian untuk membaca warna lampu lalu lintas atau marka jalan tipis.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh sudut kosinus dan interferensi antar-radar kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua sumber galat operasional utama pada radar lalu lintas: efek kosinus dan gangguan lintas-kendaraan [S-1][S-2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bias kecepatan akibat kemiringan sudut pandang $\theta$ dan menjelaskan mitigasi interferensi pada kepadatan lalu lintas tinggi.</p>
  <h4>Poin bahasan</h4><p>Rumus $v_{\text{ukur}} = v\cos\theta$ selalu mengecilkan kecepatan terukur untuk radar diam; peningkatan probabilitas tabrakan *chirp* saat banyak mobil ber-radar saling berhadapan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_{\cos} = 1 - \cos\theta$ galat relatif sudut kosinus; $SIR$ rasio sinyal terhadap interferensi antar-radar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sudut kecil, galat relatif kira-kira $\varepsilon_{\cos} \approx \theta^2 / 2$ (rad) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\theta = 15^\circ$, $\cos 15^\circ = 0{,}9659$, sehingga mobil $100\text{ km/jam}$ terbaca $96{,}6\text{ km/jam}$ (underestimasi $3{,}4\%$). Pada $\theta = 30^\circ$, error membengkak menjadi $13{,}4\%$. Latihan: tentukan sudut maksimum agar error kosinus di bawah $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prinsip mitigasi fisis seperti pengacakan waktu *chirp* dan pemilihan polarisasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9 dan menegaskan keterbatasan pengukuran Doppler lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek kosinus pada radar diam dapat menyebabkan pembacaan kecepatan lebih tinggi dari kecepatan sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Propagasi Atmosfer, Refraksi, dan Redaman Hujan pada Radar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana variasi suhu, tekanan, kelembapan, dan presipitasi membelokkan serta melemahkan berkas gelombang mikro sepanjang lintasan dekat permukaan bumi.</p>
  <details>
  <summary><h3>A. Indeks bias atmosfer dan refraktivitas $N$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan ketergantungan indeks bias radio udara terhadap tekanan, suhu, dan tekanan uap air [S-1][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung refraktivitas atmosfer $N = (n-1)\times 10^6$ dan mengidentifikasi pengaruh lapisan inversi suhu maupun kelembapan.</p>
  <h4>Poin bahasan</h4><p>Definisi refraktivitas kering dan basah; penurunan gradien $dN/dh$ terhadap ketinggian; perbandingan refraksi gelombang mikro terhadap cahaya tampak.</p>
  <h4>Definisi &amp; notasi</h4><p>$P$ tekanan atmosfer total (hPa); $T$ suhu mutlak (K); $e$ tekanan parsial uap air (hPa); $N$ refraktivitas (unit N).</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = \frac{77{,}6}{T}\left(P + \frac{4810\,e}{T}\right)$ (aproksimasi Smith–Weintraub untuk gelombang radio) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada permukaan laut standar ($P = 1013{,}25\text{ hPa}, T = 288{,}15\text{ K}, e = 10{,}0\text{ hPa}$), diperoleh $N \approx 318$. Latihan: hitung kenaikan $N$ jika kelembapan melonjak sehingga $e = 30{,}0\text{ hPa}$ di daerah pantai tropis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas plasma ionosfer pada frekuensi HF di bawah $30\text{ MHz}$ (dibahas di Bab 13 khusus GPS).</p>
  <h4>Keterkaitan</h4><p>Memperhalus asumsi ruang bebas Bab 2–3 dan mendasari model $4/3$ di Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam Celsius langsung ke persamaan refraktivitas tanpa mengubahnya ke Kelvin.</p>
  </details>
  <details>
  <summary><h3>B. Pembelokan berkas: *sub-refraction*, standar $4/3$, dan *ducting*</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan kondisi pembelokan lintasan radar berdasarkan gradien vertikal refraktivitas yang dimodifikasi $dM/dh$ [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kondisi atmosfer mana yang memperjauh cakrawala radar (*super-refraction/ducting*) atau memperpendeknya (*sub-refraction*).</p>
  <h4>Poin bahasan</h4><p>Definisi refraktivitas modifikasi $M(h) = N(h) + 157 h_{\text{km}}$; ambang gradien standar $-40\text{ N/km}$; jebakan gelombang pada saluran penguapan laut (*evaporation duct*). [S-1]</p>
  <h4>Definisi &amp; notasi</h4><p>$dN/dh$ gradien refraktivitas (N/km); $k_e = \frac{1}{1 + R_e (dn/dh)}$ faktor jari-jari bumi efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar: $dN/dh \approx -40\text{ N/km}$ memberi $k_e \approx 4/3$. *Ducting* terjadi saat $dN/dh &lt; -157\text{ N/km}$ ($dM/dh &lt; 0$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat malam cerah di atas laut hangat dengan gradien refraktivitas tajam $dN/dh = -180\text{ N/km}$ ($R_e = 6370\text{ km}$), diperoleh $dM/dh = -180 + 157 = -23\text{ M/km} &lt; 0$ dan faktor jari-jari bumi efektif $k_e = \frac{1}{1 + 6370(-180\times 10^{-6})} \approx -6{,}82$ (negatif menandakan pembengkokan melebihi kelengkungan Bumi/*ducting*), sehingga kapal dapat terdeteksi jauh melampaui cakrawala geometris namun memicu *skip zone* di atas saluran. Latihan: hitung $k_e$ ketika $dN/dh = -100\text{ N/km}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif persamaan parabolik propagasi di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali *anomalous propagation* (*AP clutter*) yang kerap muncul di radar cuaca Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyangka gema tanah jauh saat malam hari yang sangat lembap selalu merupakan awan hujan.</p>
  </details>
  <details>
  <summary><h3>C. Redaman gas atmosfer dan presipitasi (hukum spesifik ITU-R)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan sinyal dua arah akibat serapan gas jernih dan hujan lebat pada berbagai pita radar [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi redaman spesifik hujan $\gamma_R = a R_{\text{hujan}}^b$ (dB/km) dan memilih pita radar yang tahan hujan.</p>
  <h4>Poin bahasan</h4><p>Model empiris $\gamma_R$ terhadap intensitas hujan; perbandingan drastis redaman pita S, C, X, dan Ka; dampak redaman dua arah $2\gamma_R L$ pada jangkauan radar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma_R$ redaman spesifik hujan (dB/km); $L$ panjang sel hujan yang ditembus (km); $R_{\text{hujan}}$ laju hujan (mm/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total redaman dua arah pada lintasan hujan homogen: $L_{\text{hujan}} = 2\,\gamma_R\,L$ (dB) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada hujan deras $50\text{ mm/jam}$ sepanjang $L = 10{,}0\text{ km}$, dengan nilai ilustratif $\gamma_R = 0{,}015\text{ dB/km}$ (pita S), $0{,}12\text{ dB/km}$ (pita C), dan $1{,}2\text{ dB/km}$ (pita X), total redaman dua arah $L_{\text{hujan}} = 2\gamma_R L$ berturut-turut adalah $0{,}30\text{ dB}$, $2{,}40\text{ dB}$, dan $24{,}0\text{ dB}$ sehingga sel hujan di belakang tampak melemah drastis pada pita X. Latihan: jelaskan mengapa radar cuaca tropis nasional mengutamakan pita S atau C.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengilustrasikan tren koefisien empiris per pita; tabel lengkap koefisien ITU-R P.838 dapat dirujuk secara eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anggaran rugi Bab 3.D dan jendela atmosfer Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung redaman satu arah saat memasukkan rugi hujan ke dalam persamaan jangkauan radar.</p>
  </details>
  <details>
  <summary><h3>D. Multipath permukaan dan pola interferensi *lobing*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya puncak dan lembah penguatan vertikal saat gelombang langsung berinterferensi dengan pantulan permukaan bumi/laut [S-1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut elevasi *null* pertama akibat beda lintasan dua berkas di atas permukaan reflektif datar.</p>
  <h4>Poin bahasan</h4><p>Geometri pantulan bumi datar; koefisien refleksi Fresnel mendekati $-1$ pada sudut mendatar (*grazing angle*); penguatan maksimum $+6\text{ dB}$ daya ($+12\text{ dB}$ radar dua arah).</p>
  <h4>Definisi &amp; notasi</h4><p>$h_a$ tinggi antena radar (m); $h_t$ tinggi target (m); $F^4$ faktor pola propagasi radar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beda lintasan $\Delta R \approx \frac{2 h_a h_t}{R}$; kondisi *null* pertama muncul bila $\frac{2 h_a h_t}{R} = \lambda$ (dengan pembalikan fasa $\pi$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar pantai di $h_a = 20\text{ m}$ ($\lambda = 3\text{ cm}$) melacak perahu kecil pada $h_t = 3\text{ m}$ akan mengalami interferensi destruktif kuat dekat $R \approx 4{,}0\text{ km}$. Latihan: hitung posisi *lobe* maksimum pertama di jarak lebih dekat.</p>
  <h4>Batas Cakupan</h4><p>Model bumi datar berlaku untuk jarak menengah dan sudut rendah; di luar itu perlu koreksi kelengkungan dan difraksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan interferensi EM dasar dengan celah deteksi target terbang rendah.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan tinggi antena selalu menghilangkan seluruh *null* multipath tanpa menggeser lokasinya.</p>
  </details>
  <details>
  <summary><h3>E. Scintillation atmosfer dan dampak propagasi pada akurasi sudut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fluktuasi cepat amplitudo dan fasa akibat turbulensi indeks bias di sepanjang lintasan pandang [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan efek redaman lambat akibat hujan terhadap fluktuasi acak cepat (*scintillation*) yang menurunkan kestabilan pelacakan sudut.</p>
  <h4>Poin bahasan</h4><p>Pusaran turbulensi troposfer; pelebaran dan getaran sudut datang (*angle-of-arrival jitter*); penurunan koherensi pada pencitraan SAR dan interferometri.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_\chi$ simpangan baku log-amplitudo; $\sigma_\phi$ simpangan baku fasa (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat sudut akibat gradien refraksi lokal diperkirakan dari perubahan lintasan optik melintasi lebar apertur antena [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pagi/siang hari yang panas dengan konveksi kuat, sinyal radar elevasi rendah berfluktuasi beberapa dB per detik meskipun cuaca cerah. Latihan: kaitkan hal ini dengan artefak atmosfer pada InSAR (Bab 17).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model spektral turbulensi Kolmogorov secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian radar (Bab 2–10) sebelum berpindah ke sistem navigasi satelit GPS (Bab 11–14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap udara cerah bebas awan tidak menimbulkan fluktuasi fasa atau amplitudo sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Arsitektur Fisik dan Timing Presisi Sistem GPS/GNSS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip pengukuran waktu satu arah pada navigasi satelit GPS, struktur sinyal pembawa dan kode PRN, serta syarat ketelitian jam atom.</p>
  <details>
  <summary><h3>A. Konstelasi satelit dan tiga segmen operasional GPS</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur orbit MEO satelit GPS serta interaksi antara segmen angkasa, kontrol, dan pengguna [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan parameter orbit dasar GPS (ketinggian, periode, inklinasi) dan fungsi stasiun pemantau kontrol.</p>
  <h4>Poin bahasan</h4><p>Orbit menengah (MEO) ketinggian $\sim 20{.}200\text{ km}$; 6 bidang orbit berinklinasi $55^\circ$; periode orbit setengah hari sideris ($\sim 11\text{ jam }58\text{ menit}$); segmen kontrol untuk pembaruan efemeris dan koreksi jam.</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{\text{GPS}} \approx 20{.}200\text{ km}$; $R_e \approx 6{.}371\text{ km}$; $r_{\text{GPS}} \approx 26{.}571\text{ km}$; $v_{\text{GPS}} \approx 3{,}87\text{ km/s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan orbit melingkar dihitung dari $v = \sqrt{GM_e / r_{\text{GPS}}}$, dengan $GM_e = 3{,}986004418 \times 10^{14}\text{ m}^3/\text{s}^2$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $r_{\text{GPS}} = 26{.}571\text{ km}$, diperoleh $v_{\text{GPS}} = 3873{,}2\text{ m/s}$ dan waktu tempuh sinyal vertikal minimum $h_{\text{GPS}}/c = 67{,}38\text{ ms}$. Latihan: hitung selisih waktu tempuh antara satelit tepat di zenit dan di cakrawala ($\sim 18\text{ ms}$ lebih lama).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur GPS; konstelasi GNSS lain (Galileo, GLONASS, BeiDou) dibahas ringkas sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjadi awal bagian GPS/GNSS (Bab 11–14) dengan parameter $L_1/L_2/L_5$ dari Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira satelit GPS bersifat geostasioner (diam di atas satu titik khatulistiwa).</p>
  </details>
  <details>
  <summary><h3>B. Konversi waktu ke jarak dan kebutuhan jam atom</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa sensitifnya penentuan posisi GPS terhadap galat sinkronisasi waktu berskala nanodetik [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat jarak yang ditimbulkan oleh simpangan jam $\delta t$ dari skala nanodetik hingga milidetik.</p>
  <h4>Poin bahasan</h4><p>Perambatan gelombang cahaya satu arah; perbedaan ketelitian osilator kuarsa penerima vs jam atom rubidium/cesium di satelit; alasan mengapa penerima membutuhkan satelit keempat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta t$ galat sinkronisasi jam (s); $\delta \rho = c\,\delta t$ galat jarak semu (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\delta \rho = c\,\delta t$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: $1\text{ ns} \to 0{,}2998\text{ m}$ ($29{,}98\text{ cm}$); $1\,\mu\text{s} \to 299{,}79\text{ m}$; $1\text{ ms} \to 299{,}79\text{ km}$. Latihan: jika penerima menginginkan akurasi $3\text{ m}$ tanpa koreksi jam, seberapa akurat jamnya harus disinkronkan? ($10\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya pada anggaran waktu pengukuran; mekanisme internal fisika jam atom cesium tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan 4 satelit pada trilaterasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka jam ponsel berosilator kuarsa mampu berdiri sendiri menyinkronkan waktu GPS hingga nanodetik.</p>
  </details>
  <details>
  <summary><h3>C. Struktur sinyal spektrum sebar (CDMA) dan kode PRN</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana semua satelit GPS dapat memancar pada frekuensi $L_1$ yang sama tanpa saling bertabrakan [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan frekuensi pembawa, kode jarak C/A (*Coarse/Acquisition*), dan pesan navigasi $50\text{ bps}$ serta menghitung penguatan pemrosesan (*processing gain*).</p>
  <h4>Poin bahasan</h4><p>Kode Gold PRN ortogonal unik per satelit; laju chip C/A $1{,}023\text{ Mchip/s}$ ($1023$ chip per $1\text{ ms}$); daya sinyal di permukaan tanah sangat lemah (di bawah derau termal).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{chip}} = 1{,}023\text{ MHz}$; $t_c = 977{,}5\text{ ns}$; $R_b = 50\text{ bps}$; *processing gain* $G_p = f_{\text{chip}} / R_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$G_p = 10\log_{10}(f_{\text{chip}}/R_b)$ (dB); panjang gelombang spasial satu chip $c\,t_c \approx 293{,}05\text{ m}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal GPS $L_1$ tiba di bumi pada sekitar $-130\text{ dBm}$ (jauh di bawah lantai derau termal selebar $2\text{ MHz}$ sekitar $-111\text{ dBm}$), namun berhasil diangkat ke atas derau oleh korelasi kode PRN. Latihan: hitung $G_p$ untuk laju data $50\text{ bps}$ dan chip $1{,}023\text{ MHz}$ ($43{,}1\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan aljabar pergeseran bit LFSR kode Gold secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kode fase biner PRN yang diperkenalkan pada Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal GPS mudah dilihat langsung pada penganalisis spektrum biasa tanpa proses *despreading*.</p>
  </details>
  <details>
  <summary><h3>D. Akuisisi dan pelacakan sinyal (DLL dan PLL)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana penerima mengunci sekaligus tunda kode (jarak) dan pergeseran Doppler (kecepatan satelit) [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pencarian dua dimensi (fase kode vs Doppler) dan peran *Delay-Locked Loop* (DLL) serta *Phase-Locked Loop* (PLL).</p>
  <h4>Poin bahasan</h4><p>Gerak radial satelit GPS ($\pm 800\text{ m/s}$) menghasilkan Doppler $\sim \pm 4{,}2\text{ kHz}$ pada $L_1$; pencarian sel *code-Doppler*; korelator *Early-Prompt-Late*.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{d,\text{sat}} = \pm v_{\text{rel}} f_{L1} / c$ (Hz); galat fase kode $\tau_e$ (chip).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $L_1 = 1575{,}42\text{ MHz}$, setiap $1\text{ m/s}$ kecepatan relatif memberi $f_d = 5{,}255\text{ Hz}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satelit yang naik mendekat dengan $v_{\text{rel}} = 800\text{ m/s}$ teramati di $f_d = +4{,}204\text{ kHz}$. Latihan: hitung resolusi *bin* Doppler jika integrasi koheren berlangsung selama $1\text{ ms}$ ($1\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis loop filter orde dua atau kode penerima perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep Doppler Bab 5.A untuk operasi penerima GNSS.</p>
  <h4>Kesalahan umum</h4><p>Mengira penerima hanya perlu mencari kode PRN tanpa menyapu frekuensi Doppler.</p>
  </details>
  <details>
  <summary><h3>E. Orde magnitudo efek relativistik pada jam satelit GPS</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan besaran operasional koreksi jam relativistik tanpa menurunkan teori relativitas umum secara mendalam [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan orde magnitudo perlambatan waktu akibat gerak orbit (relativitas khusus) dan percepatan waktu akibat gravitasi lebih lemah (relativitas umum) serta dampak jaraknya per hari.</p>
  <h4>Poin bahasan</h4><p>Kontribusi relativitas khusus ($\sim -7{,}2\,\mu\text{s/hari}$); kontribusi relativitas umum ($\sim +45{,}7\,\mu\text{s/hari}$); efek bersih $\sim +38{,}5\,\mu\text{s/hari}$; penyetelan awal frekuensi jam satelit sebelum peluncuran.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t_{\text{SR}}$ perlambatan kinetik; $\Delta t_{\text{GR}}$ percepatan potensial gravitasi; laju drift total $\approx +38{,}51\,\mu\text{s/hari}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa koreksi, drift bersih $\Delta t \approx +38{,}51\,\mu\text{s/hari}$ akan menimbulkan galat jarak $\Delta\rho = c\,\Delta t \approx 11{,}5\text{ km/hari}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah hanya $1$ jam tanpa koreksi relativistik, akurasi navigasi GPS akan melenceng hampir $480\text{ m}$. Latihan: hitung pergeseran frekuensi fraksional yang disetel pabrik pada jam $10{,}23\text{ MHz}$ agar selaras dengan permukaan bumi ($\sim -4{,}46\times 10^{-10}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menampilkan **orde magnitudo dan dampak operasional** pada timing GPS. Penurunan formal relativitas khusus dan relativitas umum dibahas lengkap di Buku 52 (*cabang Astrofisika, Kosmologi, dan Relativitas*).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.B tentang anggaran waktu presisi GPS dan merujuk ke Buku 52 untuk teori relativitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira koreksi relativistik hanya berefek kecil dan baru terasa setelah beberapa tahun pemakaian GPS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Trilaterasi Pseudorange dan Penentuan Posisi Tiga Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan konversi pengukuran waktu tiba dari minimal empat satelit menjadi koordinat posisi tiga dimensi dan bias jam penerima.</p>
  <details>
  <summary><h3>A. Konsep trilaterasi geometris vs triangulasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penentuan posisi berdasarkan perpotongan bola jarak (GPS) dari pengukuran sudut pandang (triangulasi optik) [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara geometris mengapa 3 satelit menentukan dua titik perpotongan bola jarak dan bagaimana kendala bumi serta satelit ke-4 memastikan posisi unik.</p>
  <h4>Poin bahasan</h4><p>Persamaan bola jarak ke masing-masing satelit; eliminasi solusi fiktif di angkasa luar; perbedaan mendasar antara jarak sejati ($r$) dan *pseudorange* ($\rho$).</p>
  <h4>Definisi &amp; notasi</h4><p>$(x, y, z)$ posisi penerima (m); $(x_i, y_i, z_i)$ posisi satelit ke-$i$ (m); $r_i$ jarak geometris sejati (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$r_i = \sqrt{(x - x_i)^2 + (y - y_i)^2 + (z - z_i)^2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua bola jarak berpotongan membentuk lingkaran; bola ketiga memangkas lingkaran menjadi dua titik (satu di permukaan bumi, satu jauh di angkasa). Latihan: jelaskan mengapa dalam praktik 3 satelit saja tidak cukup untuk penerima ponsel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri dasar Euclidean dalam kerangka ECEF; transformasi ke Lintang/Bujur/Tinggi dibahas di Subbab 12.D.</p>
  <h4>Keterkaitan</h4><p>Meneruskan prinsip timing Bab 11 ke aljabar koordinat.</p>
  <h4>Kesalahan umum</h4><p>Menyebut metode GPS sebagai triangulasi padahal GPS mengukur jarak waktu tempuh, bukan sudut arah.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan *pseudorange* dan empat variabel tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan bias jam penerima $\delta t_u$ ke dalam sistem persamaan non-linier sehingga wajib ada minimal empat satelit [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem persamaan *pseudorange* untuk $N \ge 4$ satelit dan menjelaskan mengapa bias jam penerima dapat dipecahkan secara simultan.</p>
  <h4>Poin bahasan</h4><p>Definisi $\rho_i = c(t_{rx} - t_{tx,i})$; bias jam penerima yang identik pada seluruh satelit dalam satu *epoch*; galat tersisa ($\varepsilon_i$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_i$ *pseudorange* terukur (m); $b = c\,\delta t_u$ bias jam penerima dalam satuan meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_i = \sqrt{(x - x_i)^2 + (y - y_i)^2 + (z - z_i)^2} + b + \varepsilon_i$ untuk $i = 1,2,\dots,N$ ($N \ge 4$) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika jam penerima terlalu cepat $1\,\mu\text{s}$, seluruh *pseudorange* akan memanjang seragam sebesar $+299{,}79\text{ m}$, yang dipecahkan sebagai $b = +299{,}79\text{ m}$. Latihan: identifikasi apakah 4 satelit tetap diperlukan bila penerima dilengkapi jam atom eksternal tersinkronisasi.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kesalahan propagasi telah dikoreksi (dibahas detail di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Inti matematis Bab 12 dan menjadi input linearisasi Subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira jam penerima yang murah merusak pengukuran satelit secara acak sehingga tidak bisa dimodelkan sebagai satu variabel $b$.</p>
  </details>
  <details>
  <summary><h3>C. Linearisasi deret Taylor dan solusi *least squares*</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penerima modern menyelesaikan sistem persamaan bola non-linier secara iteratif [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk matriks geometri baris-pandang $\mathbf{G}$ dan menjalankan langkah iterasi Gauss–Newton sederhana.</p>
  <h4>Poin bahasan</h4><p>Tebakan posisi awal $(x_0, y_0, z_0)$; vektor satuan arah satelit $\mathbf{u}_i$; solusi kuadrat terkecil ketika $N &gt; 4$ satelit tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{G}$ matriks desain ($N \times 4$) berisi vektor arah negatif dan kolom 1; $\Delta\mathbf{x} = [\Delta x, \Delta y, \Delta z, \Delta b]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta\mathbf{x} = (\mathbf{G}^T\mathbf{G})^{-1}\mathbf{G}^T\,\Delta\boldsymbol{\rho}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam 3 hingga 4 iterasi dari pusat bumi $(0,0,0)$ atau lokasi kasar terakhir, perubahan posisi menyusut dari ribuan kilometer hingga di bawah milimeter. Latihan: tuliskan satu baris matriks $\mathbf{G}$ untuk satelit tepat di atas kepala pengamat dalam koordinat ENU lokal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter Kalman terpadu dengan sensor IMU; fokus pada solusi titik tunggal (*single-point epoch*).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 12.B dan menjadi fondasi matriks DOP pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung invers $(\mathbf{G}^T\mathbf{G})^{-1}$ tanpa memeriksa apakah semua satelit menumpuk di satu arah langit (matriks hampir singular).</p>
  </details>
  <details>
  <summary><h3>D. Sistem koordinat ECEF, WGS-84, dan ENU lokal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan koordinat Kartesian pusat bumi dengan lintang, bujur, dan ketinggian peta harian [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kerangka *Earth-Centered, Earth-Fixed* (ECEF), ellipsoid referensi WGS-84, dan koordinat navigasi *East-North-Up* (ENU).</p>
  <h4>Poin bahasan</h4><p>Sumbu $X, Y, Z$ ECEF yang ikut berotasi bersama bumi; parameter ellipsoid WGS-84 ($a = 6378137\text{ m}$); perbedaan tinggi elipsoidal ($h$) terhadap tinggi ortometrik di atas permukaan laut rata-rata (geoid).</p>
  <h4>Definisi &amp; notasi</h4><p>$(\phi, \lambda, h)$ lintang, bujur, tinggi elipsoidal; $N_{\text{geoid}}$ undulasi geoid (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinggi ortometrik $H_{\text{MSL}} \approx h - N_{\text{geoid}}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di suatu lokasi dengan undulasi geoid $N_{\text{geoid}} = +30\text{ m}$, pembacaan tinggi elipsoidal GPS $h = 45\text{ m}$ sebenarnya hanya $15\text{ m}$ di atas permukaan laut. Latihan: jelaskan mengapa perbedaan ini krusial untuk survei drainase dan penerbangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi datum peta nasional secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluaran posisi Kartesian Subbab 12.C agar bermakna secara geografis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tinggi elipsoidal GPS mentah sebagai ketinggian di atas permukaan laut rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan kecepatan penerima dari pergeseran Doppler GPS</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pengukuran laju perubahan jarak (*pseudorange rate*) menghasilkan vektor kecepatan pengguna yang sangat halus [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hubungan antara pergeseran Doppler sinyal GPS dan kecepatan relatif pengguna terhadap satelit.</p>
  <h4>Poin bahasan</h4><p>Persamaan linier $\dot{\rho}_i = (\mathbf{v}_i - \mathbf{v}_u)\cdot\mathbf{u}_i + \dot{b}$; keakuratan kecepatan Doppler ($\sim 0{,}05\text{ m/s}$) dibanding diferensiasi posisi mentah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{\rho}_i$ laju *pseudorange* (m/s); $\dot{b}$ laju drift jam penerima (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\dot{\rho}_i = -\lambda_{L1}\,f_{d,i}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: galat acak posisi sebesar $3\text{ m}$ antar-detik bila didiferensialkan langsung menghasilkan lonjakan kecepatan palsu $3\text{ m/s}$, sedangkan pengukuran Doppler memberi presisi orde cm/s. Latihan: jelaskan mengapa pesawat lebih mengandalkan Doppler/carrier-phase untuk mengukur kecepatan tanah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekstraksi kecepatan dari satu *epoch* Doppler; integrasi INS/GNSS di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengaitkan kembali dengan efek Doppler di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kecepatan pengguna hanya dengan membagi selisih dua koordinat GPS berturutan yang berderau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Koreksi Propagasi Ionosfer, Troposfer, dan Jam pada GPS</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci sumber bias sistematis terbesar dalam pengukuran pseudorange GPS dan metode fisis untuk meminimalkan pengaruhnya.</p>
  <details>
  <summary><h3>A. Tunda ionosfer dan sifat dispersif plasma atas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pelambatan kelompok gelombang radio oleh elektron bebas di ionosfer yang berbanding terbalik dengan kuadrat frekuensi [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar tunda jarak ionosfer dari *Total Electron Content* (TEC) dan membedakan tunda kelompok terhadap kemajuan fasa.</p>
  <h4>Poin bahasan</h4><p>Lapisan ionosfer ($60\text{--}1000\text{ km}$); variasi siang-malam dan aktivitas matahari; divergensi tanda (*code delay* positif vs *carrier advance* negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>$TEC$ kepadatan elektron kolom ($\text{el/m}^2$, dengan $1\text{ TECU} = 10^{16}\text{ el/m}^2$); $\Delta I$ tunda jarak ionosfer (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta I(f) = \frac{40{,}3\,TEC}{f^2}$ (m) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk $10\text{ TECU}$ ($10^{17}\text{ el/m}^2$): pada $L_1$ ($1575{,}42\text{ MHz}$) tunda $= 1{,}624\text{ m}$, sedangkan pada $L_2$ ($1227{,}60\text{ MHz}$) tunda $= 2{,}674\text{ m}$. Latihan: hitung tunda pada siang hari di khatulistiwa saat $TEC = 60\text{ TECU}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas orde pertama ($f^{-2}$); suku magnetoplasma orde tinggi ($f^{-3}$) di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1.C mengenai frekuensi pita L dan menjadi masalah utama yang diselesaikan Subbab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tunda ionosfer memiliki besar yang sama pada semua frekuensi GNSS.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi bebas-ionosfer dwifrekuensi ($L_1/L_2$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penerima dwifrekuensi mengeliminasi lebih dari 99% tunda ionosfer secara analitis [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan kombinasi bebas-ionosfer ($IF$) dari $\rho_{L1}$ dan $\rho_{L2}$ serta memahami penguatan derau pengukurannya.</p>
  <h4>Poin bahasan</h4><p>Eliminasi $40{,}3\,TEC$ memakai perbandingan $f_1^2$ dan $f_2^2$; konsekuensi kenaikan simpangan baku derau gabungan; alternatif model Klobuchar untuk penerima satu frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma = (f_1/f_2)^2 = (1575{,}42/1227{,}60)^2 \approx 1{,}6469$; $\rho_{IF}$ *pseudorange* bebas-ionosfer (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{IF} = \frac{f_1^2\,\rho_1 - f_2^2\,\rho_2}{f_1^2 - f_2^2} = \frac{\gamma\,\rho_1 - \rho_2}{\gamma - 1}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\gamma = 1{,}6469$, bobot $\rho_1$ adalah $+2{,}546$ dan bobot $\rho_2$ adalah $-1{,}546$. Tunda $1{,}624\text{ m}$ ($L_1$) dan $2{,}674\text{ m}$ ($L_2$) terhapus tepat menjadi $0\text{ m}$! Latihan: hitung faktor pembesaran derau $\sqrt{2{,}546^2 + 1{,}546^2} \approx 2{,}98$.</p>
  <h4>Batas Cakupan</h4><p>Kombinasi ini menghilangkan ionosfer orde pertama namun tidak menghilangkan tunda troposfer (non-dispersif).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung persamaan tunda Subbab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kombinasi $IF$ sambil berharap tunda troposfer ikut tereliminasi.</p>
  </details>
  <details>
  <summary><h3>C. Tunda troposfer (komponen kering dan basah)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pelambatan non-dispersif atmosfer bawah yang bergantung pada sudut elevasi satelit [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan komponen hidrostatik kering (terprediksi baik) dan komponen basah uap air (sulit dimodelkan) beserta fungsi pemetaan miring.</p>
  <h4>Poin bahasan</h4><p>Komponen hidrostatik zenit ($\sim 2{,}3\text{ m}$ di permukaan laut); komponen basah ($0{,}1\text{--}0{,}4\text{ m}$ sangat berubah-ubah); faktor $1/\sin(E)$ pada elevasi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$ZTD = ZHD + ZWD$ tunda troposfer zenit total (m); $E$ sudut elevasi satelit (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta T(E) \approx \frac{ZTD}{\sin E}$ (aproksimasi elevasi $E &gt; 15^\circ$) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $ZTD = 2{,}4\text{ m}$, satelit di zenit ($E = 90^\circ$) tertunda $2{,}4\text{ m}$, namun satelit di $E = 10^\circ$ ($\sin 10^\circ = 0{,}1736$) tertunda hingga $13{,}8\text{ m}$. Latihan: jelaskan mengapa penerima GNSS menerapkan *elevation mask* $10^\circ\text{--}15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci fungsi pemetaan VMF/GMF presisi geodetik; berfokus pada hukum geometris dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan refraktivitas udara lembap Bab 10.A dengan navigasi satelit.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan besar tunda troposfer dengan alasan GPS bekerja pada pita L yang tahan hujan.</p>
  </details>
  <details>
  <summary><h3>D. Galat efemeris (orbit) dan koreksi jam satelit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih antara orbit prediksi siaran (*broadcast ephemeris*) dan lintasan fisik nyata satelit GPS [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan besaran kontribusi kesalahan orbit dan drift jam satelit terhadap total *User Equivalent Range Error* (UERE).</p>
  <h4>Poin bahasan</h4><p>Parameter orbit Keplerian yang disiarkan setiap 2 jam; produk orbit presisi pasca-olah (IGS) untuk geodetik; efek sisa koreksi jam atom satelit.</p>
  <h4>Definisi &amp; notasi</h4><p>$URE$ galat jarak ekuivalen ruang angkasa (m); *broadcast* vs *precise ephemeris*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran galat gabungan diasumsikan saling bebas: $UERE = \sqrt{\sigma_{\text{eph}}^2 + \sigma_{\text{clk}}^2 + \sigma_{\text{iono}}^2 + \sigma_{\text{tropo}}^2 + \sigma_{\text{mp}}^2 + \sigma_{\text{rx}}^2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika enam sumber galat memiliki simpangan baku masing-masing $1{,}0\text{ m}$, maka $UERE = \sqrt{6} = 2{,}45\text{ m}$. Latihan: hitung penurunan $UERE$ jika $\sigma_{\text{iono}}$ yang semula $4{,}0\text{ m}$ dipangkas menjadi $0{,}2\text{ m}$ dengan dwifrekuensi.</p>
  <h4>Batas Cakupan</h4><p>Angka ilustratif mengacu anggaran error tipikal GPS modern; tidak membahas model gangguan tekanan radiasi matahari secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi akurasi akhir bersama DOP pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh komponen galat secara linier alih-alih akar jumlah kuadrat (RSS).</p>
  </details>
  <details>
  <summary><h3>E. Scintillation ionosfer di wilayah khatulistiwa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gangguan fasa dan *fading* amplitudo mendalam akibat ketidakseragaman plasma ionosfer malam hari [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa wilayah lintang rendah (termasuk Indonesia) rentan terhadap *cycle slip* dan kehilangan kunci sinyal GPS.</p>
  <h4>Poin bahasan</h4><p>Fenomena *equatorial plasma bubble*; indeks scintillation $S_4$ (amplitudo) dan $\sigma_\phi$ (fasa); kerentanan meningkat di dekat puncak siklus matahari 11 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_4 = \frac{\sqrt{\langle I^2\rangle - \langle I\rangle^2}}{\langle I\rangle}$ indeks *scintillation* amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gangguan berat umumnya diklasifikasikan ketika $S_4 &gt; 0{,}6$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat malam hari sesudah matahari terbenam di sekitar khatulistiwa, penerima presisi RTK dapat kehilangan penguncian fase beberapa detik akibat penurunan tajam $C/N_0$. Latihan: jelaskan mengapa *scintillation* juga berdampak pada penginderaan jauh SAR pita L.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau dampak operasional navigasi; fisika ketidakstabilan Rayleigh–Taylor ionosfer berada di bidang fisika plasma.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan memberi konteks geografis khusus untuk pengguna di daerah tropis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hilangnya sinyal GPS di lapangan terbuka malam hari selalu disebabkan kerusakan antena atau gedung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan Geometri Satelit (DOP), Multipath, dan GPS Diferensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji faktor geometri penyebaran satelit di langit, gangguan pantulan lokal (*multipath*), dan teknik koreksi diferensial untuk mencapai ketelitian desimeter hingga sentimeter.</p>
  <details>
  <summary><h3>A. Faktor pengali geometri satelit (*Dilution of Precision*, DOP)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sebaran sudut satelit di langit melipatgandakan galat pengukuran jarak menjadi galat posisi [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menafsirkan HDOP, VDOP, PDOP, TDOP, dan GDOP dari matriks kovarians $(\mathbf{G}^T\mathbf{G})^{-1}$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan geometri satelit tersebar luas vs menumpuk di satu sisi langit; mengapa VDOP umumnya lebih besar dari HDOP (satelit hanya ada di atas cakrawala); batas HDOP operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{H} = (\mathbf{G}^T\mathbf{G})^{-1}$; $GDOP = \sqrt{\text{tr}(\mathbf{H})}$; $PDOP = \sqrt{H_{11}+H_{22}+H_{33}}$; $HDOP = \sqrt{H_{11}+H_{22}}$; $VDOP = \sqrt{H_{33}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi simpangan baku posisi: $\sigma_{\text{posisi}} \approx PDOP \times UERE$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $UERE = 2{,}45\text{ m}$ (Subbab 13.D) dan $PDOP = 2{,}0$, didapat $\sigma_{\text{posisi}} \approx 4{,}9\text{ m}$. Bila gedung menghalangi separuh langit sehingga $PDOP = 8{,}0$, galat melonjak menjadi $19{,}6\text{ m}$. Latihan: jelaskan mengapa akurasi ketinggian GPS selalu lebih buruk daripada posisi lintang-bujur.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kerangka linierisasi satu *epoch* koordinat ENU.</p>
  <h4>Keterkaitan</h4><p>Menggunakan matriks desain $\mathbf{G}$ dari Bab 12.C dan $UERE$ dari Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira memiliki 6 satelit sekaligus otomatis menjamin DOP kecil meski seluruhnya mengelompok di satu kuadran.</p>
  </details>
  <details>
  <summary><h3>B. Gangguan pantulan lokal (*multipath*) di lingkungan perkotaan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemanjangan jarak semu ketika sinyal GPS memantul dari dinding kaca gedung atau permukaan tanah sebelum tiba di antena [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa *multipath* selalu memanjangkan *pseudorange* kode C/A dan tidak dapat dihapus dengan koreksi diferensial antar-stasiun.</p>
  <h4>Poin bahasan</h4><p>Beda lintasan langsung vs pantul; sifat pembalikan polarisasi gelombang melingkar RHCP menjadi LHCP saat memantul; peran antena *choke-ring*.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \rho_{\text{mp}}$ galat jarak *multipath* (m); $RHCP$ (*Right-Hand Circular Polarization*); $LHCP$ (*Left-Hand Circular Polarization*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat kode maksimum kira-kira setengah panjang chip ($\sim 150\text{ m}$ pada C/A untuk pantulan kuat), sementara galat fase pembawa dibatasi seperempat panjang gelombang ($\sim 4{,}8\text{ cm}$ pada $L_1$) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lembah gedung pencakar langit (*urban canyon*), sinyal langsung terhalang sehingga ponsel hanya menerima pantulan kaca dan melenceng $20\text{--}50\text{ m}$ ke dalam bangunan. Latihan: mengapa sinyal pantul pertama dari dinding logam cenderung ditolak antena RHCP murni?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi *ray-tracing* 3D lingkungan kota; fokus pada fisika polarisasi dan tunda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan multipath radar (Bab 10.D) dengan galat lokal GPS.</p>
  <h4>Kesalahan umum</h4><p>Mengira stasiun acuan DGPS di lokasi terbuka dapat menghapus galat *multipath* di sekitar kendaraan pengguna.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip *Differential GPS* (DGPS) berbasis koreksi kode</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana stasiun acuan berkoordinat pasti memangkas galat orbit, jam satelit, ionosfer, dan troposfer secara waktu nyata [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi *pseudorange* diferensial dan memahami batas jarak dasar (*baseline*) korelasi spasial.</p>
  <h4>Poin bahasan</h4><p>Perhitungan koreksi $PRC_i = \rho_{i,\text{benar}} - \rho_{i,\text{ukur}}$; siaran koreksi radio/internet (RTCM); de-korelasi ionosfer saat jarak melebihi puluhan hingga ratusan kilometer.</p>
  <h4>Definisi &amp; notasi</h4><p>$PRC_i$ koreksi *pseudorange* (m); $d_{\text{base}}$ panjang garis dasar antara stasiun *base* dan *rover* (km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah koreksi DGPS: $\rho_{i,\text{koreksi}} = \rho_{i,\text{rover}} + PRC_i$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika stasiun referensi DGPS pelabuhan ($d_{\text{base}} &lt; 50\text{ km}$) mengetahui jarak geometris benar $\rho_{i,\text{benar}} = 20{.}200{.}100{,}0\text{ m}$ sementara ukuran *pseudorange* stasiun referensi adalah $\rho_{i,\text{ukur}} = 20{.}200{.}104{,}5\text{ m}$, maka koreksinya $PRC_i = 20{.}200{.}100{,}0 - 20{.}200{.}104{,}5 = -4{,}5\text{ m}$; ketika kapal *rover* mengukur $\rho_{i,\text{rover}} = 20{.}205{.}312{,}8\text{ m}$, jarak terkoreksinya menjadi $\rho_{i,\text{koreksi}} = 20{.}205{.}312{,}8 - 4{,}5 = 20{.}205{.}308{,}3\text{ m}$, menekan galat posisi dari $\sim 5\text{ m}$ menjadi $0{,}5\text{--}1{,}0\text{ m}$. Latihan: tentukan sumber galat apa yang *tidak* berkurang oleh DGPS.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip DGPS kode; sistem augmentasi berbasis satelit (SBAS) disinggung ringkas di Subbab 14.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anggaran galat Bab 13 dengan metode reduksi fisik.</p>
  <h4>Kesalahan umum</h4><p>Memakai koreksi dari stasiun acuan sejauh $1000\text{ km}$ dengan harapan akurasi sub-meter tetap terjaga.</p>
  </details>
  <details>
  <summary><h3>D. Sistem augmentasi satelit (SBAS) dan integritas navigasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan layanan koreksi regional (WAAS, EGNOS, MSAS) dan peringatan batas keamanan posisi penerbangan [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketelitian (*accuracy*) dari integritas (*integrity*) dan menjelaskan fungsi pemantauan mandiri penerima (RAIM).</p>
  <h4>Poin bahasan</h4><p>Transmisi koreksi vektor via satelit geostasioner; batas proteksi horizontal/vertikal (HPL/VPL); konsep *Receiver Autonomous Integrity Monitoring* (RAIM) memakai minimal 5–6 satelit.</p>
  <h4>Definisi &amp; notasi</h4><p>$HPL$ *Horizontal Protection Level* (m); $HAL$ *Horizontal Alert Limit* (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keselamatan pendaratan: $HPL \le HAL$ dan $VPL \le VAL$; deteksi kegagalan satu satelit membutuhkan $N \ge 5$ satelit (identifikasi membutuhkan $N \ge 6$) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pesawat melakukan pendekatan instrumen tidak boleh memakai solusi GPS jika stasiun monitor mendeteksi satelit dengan galat jam melompat dalam waktu $&lt;6\text{ s}$. Latihan: jelaskan perbedaan antara akurasi tinggi dan integritas tinggi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika pengukuran dan ketersediaan; tidak membahas sertifikasi penerbangan ICAO secara hukum.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan DGPS Subbab 14.C ke aplikasi keselamatan kritis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap posisi GPS selalu akurat jika penerima melaporkan $HDOP$ kecil tanpa memeriksa konsistensi residu antar-satelit.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar multi-konstelasi GNSS (Galileo, GLONASS, BeiDou)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keuntungan menggabungkan empat konstelasi global dalam menurunkan DOP dan menaikkan ketersediaan di area terhalang [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tambahan variabel bias waktu antar-sistem ketika menggabungkan dua atau lebih konstelasi GNSS.</p>
  <h4>Poin bahasan</h4><p>Perbedaan bidang orbit, metode akses sinyal (FDMA pada GLONASS lama vs CDMA), dan frekuensi kerja; jumlah satelit tampak gabungan ($&gt;25\text{--}30$ satelit); penurunan drastis PDOP di kota.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta t_{\text{sys}}$ selisih skala waktu antar-sistem (mis. GPS vs Galileo, ns atau m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap konstelasi tambahan menambah satu variabel waktu tak diketahui pada vektor solusi: $N_{\min} = 3 + K_{\text{konst}}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan GPS + Galileo di jalan berderet pohon meningkatkan jumlah satelit tampak dari 6 menjadi 14 sehingga $PDOP$ turun dari $4{,}2$ ke $1{,}6$. Latihan: berapa jumlah satelit minimum yang wajib terkunci jika menggunakan GPS, GLONASS, dan Galileo bersamaan? (6 satelit).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan perbandingan konstelasi; tidak merinci struktur pesan navigasi Galileo/BeiDou bit demi bit.</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan Bab 11–14 dari GPS tunggal ke GNSS modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira jam sistem Galileo, GLONASS, dan GPS bernilai nol persis satu sama lain tanpa estimasi bias waktu.</p>
  </details>
  <details>
  <summary><h3>F. Pengantar *Real-Time Kinematic* (RTK) berbasis fase pembawa</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana pengukuran fase gelombang pembawa ($\lambda = 19\text{ cm}$) mengangkat presisi GNSS hingga tingkat sentimeter [S-3].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep ambiguitas bilangan bulat (*integer ambiguity*) $N_i$ dan mengapa metode *double-differencing* menghilangkan jam satelit serta penerima.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ketelitian kode C/A ($\sim 0{,}3\text{--}3\text{ m}$) vs fase pembawa ($\sim 1\text{--}3\text{ mm}$); persamaan observasi fase pembawa; kebutuhan resolusi bilangan bulat *Fixed* vs *Float*.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Phi_i$ fase pembawa terukur (siklus); $N_i$ ambiguitas bilangan bulat siklus; $\lambda_{L1} = 19{,}029\text{ cm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda\,\Phi_i = r_i + b - \Delta I_i + \Delta T_i + \lambda N_i + \varepsilon_{\Phi,i}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukur tanah memakai stasiun acuan RTK pada garis dasar $10\text{ km}$ mampu mencapai ketelitian horizontal $1\text{--}2\text{ cm}$ secara waktu nyata setelah status *RTK Fixed* tercapai. Latihan: hitung berapa meter kesalahan posisi bila ambiguitas $N_i$ keliru sebesar $1$ siklus pada $L_1$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar prinsip fisis fase pembawa; algoritma pencarian bilangan bulat LAMBDA tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian GPS/GNSS (Bab 11–14) dan menyiapkan konteks presisi geodetik pembanding InSAR (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyangka larutan *RTK Float* selalu sudah seakurat *RTK Fixed*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Penginderaan Jauh Pasif dan Radiometri Gelombang Mikro</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana sensor satelit pasif mengukur emisi termal gelombang mikro alami bumi untuk memetakan suhu laut, kelembapan tanah, dan uap air atmosfer.</p>
  <details>
  <summary><h3>A. Hukum Planck dan aproksimasi Rayleigh–Jeans pada gelombang mikro</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan linier antara intensitas radiasi termal gelombang mikro dan suhu fisik benda hitam [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan berlakunya syarat $hf \ll k_B T$ pada frekuensi gelombang mikro dan mendefinisikan suhu kecerahan $T_B$.</p>
  <h4>Poin bahasan</h4><p>Distribusi spektral benda hitam Planck; limit frekuensi rendah Rayleigh–Jeans; keuntungan linieritas radiometri gelombang mikro dibanding inframerah termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$h = 6{,}626\times 10^{-34}\text{ J}\cdot\text{s}$; $k_B = 1{,}381\times 10^{-23}\text{ J/K}$; $T$ suhu fisik (K); $B_f$ kecerahan spektral ($\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}\cdot\text{Hz}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $hf \ll k_B T$: $B_f(T) \approx \frac{2 k_B T f^2}{c^2} = \frac{2 k_B T}{\lambda^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $f = 37\text{ GHz}$ dan $T = 300\text{ K}$, rasio $hf/(k_B T) = 0{,}0059 \ll 1$, sehingga galat aproksimasi Rayleigh–Jeans hanya $\sim 0{,}3\%$. Latihan: hitung suhu kecerahan benda hitam pada $10\text{ GHz}$ dan $T = 280\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim gelombang mikro dan millimeter hingga $300\text{ GHz}$ pada suhu bumi normal.</p>
  <h4>Keterkaitan</h4><p>Memulai bagian penginderaan jauh (Bab 15–18) dengan kerangka aktif-pasif dari Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Rayleigh–Jeans untuk sensor inframerah tengah atau cahaya tampak di mana $hf \gtrsim k_B T$.</p>
  </details>
  <details>
  <summary><h3>B. Emisivitas permukaan, reflektivitas, dan suhu kecerahan $T_B$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa air laut yang hangat dapat tampak jauh lebih dingin daripada tanah kering pada citra radiometer [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum Kirchhoff ($\varepsilon = 1 - \Gamma$) untuk menghitung $T_B$ berbagai permukaan alam.</p>
  <h4>Poin bahasan</h4><p>Emisivitas permukaan datar dari koefisien refleksi Fresnel; kontras dielektrik air ($\varepsilon_r \approx 80$) vs tanah kering ($\varepsilon_r \approx 3\text{--}5$); ketergantungan polarisasi $H$ dan $V$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon$ emisivitas ($0\text{--}1$); $\Gamma = |R_F|^2$ reflektivitas daya Fresnel; $T_B$ suhu kecerahan (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>$T_B = \varepsilon\,T_{\text{fis}}$ (tanpa memperhitungkan hamburan langit pantul) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi pada $T_{\text{fis}} = 300\text{ K}$: laut tenang ($37\text{ GHz}$, $\varepsilon = 0{,}45$) $\to T_B = 135{,}0\text{ K}$; tanah basah ($\varepsilon = 0{,}60$) $\to 180{,}0\text{ K}$; tanah kering ($\varepsilon = 0{,}90$) $\to 270{,}0\text{ K}$; kanopi vegetasi ($\varepsilon = 0{,}95$) $\to 285{,}0\text{ K}$. Latihan: hitung penurunan $T_B$ jika kelembapan tanah naik sehingga $\varepsilon$ turun dari $0{,}90$ ke $0{,}70$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi radiasi langit turun ($T_{dn}$) yang terpantul dari permukaan bereflektivitas tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dasar fisik pengukuran kelembapan tanah dan salinitas laut dari orbit.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $T_B = 135\text{ K}$ berarti suhu air laut benar-benar $-138^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas radiometrik ($\Delta T$) dan resolusi spasial pasif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trade-off fundamental antara ketelitian suhu, waktu integrasi, dan ukuran antena satelit pasif [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas *Noise-Equivalent Delta Temperature* ($NE\Delta T$) dan lebar tapak kaki (*footprint*) radiometer orbit rendah.</p>
  <h4>Poin bahasan</h4><p>Fluktuasi daya radiometer total; hubungan $NE\Delta T$ dengan lebar pita $B$ dan waktu integrasi $\tau_{\text{int}}$; keterbatasan apertur nyata yang menyebabkan resolusi spasial kasar ($10\text{--}50\text{ km}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{sys}} = T_A + T_{\text{rx}}$ suhu derau sistem total (K); $B$ lebar pita (Hz); $\tau_{\text{int}}$ waktu integrasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta T_{\min} = \frac{T_{\text{sys}}}{\sqrt{B\,\tau_{\text{int}}}}$ (radiometer daya total ideal) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $T_{\text{sys}} = 400\text{ K}$, $B = 100\text{ MHz}$, dan $\tau_{\text{int}} = 10\text{ ms}$, diperoleh $\Delta T_{\min} = 0{,}40\text{ K}$. Di ketinggian $700\text{ km}$ pada pita L ($\lambda = 21\text{ cm}$) dengan antena $D = 6\text{ m}$, tapak kaki sebesar $\sim 25\text{ km}$. Latihan: hitung $NE\Delta T$ bila lebar pita dinaikkan $4\times$.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci arsitektur *Dicke radiometer* secara elektronik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa penginderaan jauh resolusi tinggi membutuhkan metode sintetis aktif (SAR, Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira radiometer pasif dapat mencapai resolusi beberapa meter dari orbit rendah dengan antena berukuran kecil.</p>
  </details>
  <details>
  <summary><h3>D. Penginderaan atmosfer: profil suhu dan kandungan uap air</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kanal multi-frekuensi di dekat garis serapan $\text{O}_2$ ($60\text{ GHz}$) dan $\text{H}_2\text{O}$ ($22/183\text{ GHz}$) memetakan atmosfer vertikal [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep fungsi bobot ketinggian (*weighting function*) pada kanal *sounding* atmosfer.</p>
  <h4>Poin bahasan</h4><p>Pengukuran optik tebal vs jendela transparan; pemisahan uap air kolom (*total precipitable water*) dari air awan cair; peran data radiometer pada model prakiraan cuaca numerik (NWP).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_{\text{atm}}(h)$ ketebalan optik dari ketinggian $h$ ke puncak atmosfer; $W(h)$ fungsi bobot ketinggian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan transfer radiasi satu dimensi: $T_B = T_s e^{-\tau_0} + \int_0^\infty T(h)\,\kappa_a(h)\,e^{-\tau(h)}\,dh$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kanal tepat di puncak serapan $\text{O}_2$ ($60\text{ GHz}$) hanya "melihat" stratosfer atas, sementara kanal di sayap garis serapan menembus hingga troposfer bawah. Latihan: kaitkan pemilihan kanal ini dengan spektrum jendela atmosfer Bab 1.B.</p>
  <h4>Batas Cakupan</h4><p>Inversi profil suhu matematis (Tikhonov/optimal estimation) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.B dan Bab 15.B ke meteorologi satelit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kanal radiometer $60\text{ GHz}$ mengukur suhu permukaan tanah.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi radiometer dan tantangan RFI pita pasif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kalibrasi dua titik (sasaran hangat *blackbody* dan ruang angkasa dingin) serta dampak gangguan pemancar buatan [S-4][S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan garis kalibrasi linier radiometer dan mengidentifikasi lonjakan $T_B$ tak wajar akibat RFI.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi internal beban termal $300\text{ K}$ dan reflektor ruang angkasa $2{,}7\text{ K}$ (CMB); identifikasi RFI di atas batas fisik ($T_B &gt; 330\text{ K}$); perlindungan pita spektrum pasif $1{,}4\text{ GHz}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{hot}}, V_{\text{cold}}$ tegangan keluaran kalibrasi; $T_{\text{hot}}, T_{\text{cold}}$ suhu kecerahan acuan (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>$T_B = T_{\text{cold}} + \frac{T_{\text{hot}} - T_{\text{cold}}}{V_{\text{hot}} - V_{\text{cold}}}(V - V_{\text{cold}})$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satelit kelembapan tanah pita L ($1{,}41\text{ GHz}$) kerap mendeteksi nilai $T_B$ melonjak hingga $&gt;500\text{ K}$ dekat kota besar akibat kebocoran pemancar radar ilegal di pita terlindungi. Latihan: jelaskan mengapa suhu latar belakang kosmik $2{,}7\text{ K}$ sangat ideal sebagai acuan dingin.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisika kalibrasi radiometrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan berelasi dengan koordinasi spektrum Bab 1.E dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data citra radiometer mentah tanpa penyaringan RFI di kawasan padat penduduk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Radar Apertur Sintetis (SAR): Geometri dan Resolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip fisika di balik kemampuan satelit radar menghasilkan citra permukaan bumi beresolusi meter siang-malam menembus awan.</p>
  <details>
  <summary><h3>A. Keterbatasan *Real Aperture Radar* (RAR) dari orbit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa radar pandang samping konvensional membutuhkan antena ratusan meter hingga kilometer untuk mencapai resolusi tajam dari luar angkasa [S-4][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi azimut RAR satelit orbit rendah dan memahami urgensi konsep apertur sintetis.</p>
  <h4>Poin bahasan</h4><p>Rumus $\rho_{az,\text{RAR}} = \lambda R / L$; ketergantungan linier terhadap jarak miring $R \sim 700\text{--}800\text{ km}$; keterbatasan struktural peluncuran roket.</p>
  <h4>Definisi &amp; notasi</h4><p>$L$ panjang antena fisik sepanjang arah terbang (m); $R$ jarak miring ke target (m); $\rho_{az,\text{RAR}}$ resolusi azimut (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{az,\text{RAR}} = \frac{\lambda\,R}{L}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk satelit pita C ($5{,}405\text{ GHz}$, $\lambda = 5{,}55\text{ cm}$) pada $H = 700\text{ km}$, sudut datang $30^\circ$ ($R = 808{,}3\text{ km}$), dan $L = 12{,}3\text{ m}$: $\rho_{az,\text{RAR}} = 3{,}64\text{ km}$! Latihan: hitung panjang antena fisik yang dibutuhkan agar RAR mencapai resolusi $6\text{ m}$ ($\sim 7{,}5\text{ km}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk radar pandang samping non-sintetis; solusi sintetis diuraikan di Subbab 16.B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelebaran berkas Bab 2.D dengan tantangan orbit satelit.</p>
  <h4>Kesalahan umum</h4><p>Mengira resolusi azimut RAR sama tajamnya dengan resolusi jarak miring hasil kompresi pulsa.</p>
  </details>
  <details>
  <summary><h3>B. Konsep apertur sintetis dan resolusi azimut independen jarak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hasil paling terkenal dalam fisika SAR bahwa resolusi azimut menyamai setengah panjang antena fisik, tak peduli seberapa jauh orbit satelit [S-4][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\rho_{az,\text{SAR}} = L/2$ dari lebar jejak berkas sintetis dan pergeseran Doppler akibat gerak platform.</p>
  <h4>Poin bahasan</h4><p>Perekaman koheren amplitudo dan fasa sepanjang lintasan terbang; panjang apertur sintetis $L_{\text{syn}} = \lambda R / L$; faktor 2 dari lintasan bolak-balik radar.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{syn}}$ panjang apertur sintetis efektif (m); $\rho_{az,\text{SAR}}$ resolusi azimut SAR *stripmap* (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{az,\text{SAR}} = \frac{\lambda\,R}{2\,L_{\text{syn}}} = \frac{L}{2}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk satelit pita C dengan $L = 12{,}3\text{ m}$ (Subbab 16.A), pemrosesan SAR memangkas resolusi azimut dari $3{,}64\text{ km}$ menjadi tepat $6{,}15\text{ m}$! Latihan: mengapa memperpendek antena fisik $L$ justru mempertajam resolusi azimut SAR, dan apa batas bawah $L$ yang masih aman?</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk mode *stripmap*; mode *spotlight* dapat mempertajam resolusi lebih jauh lagi.</p>
  <h4>Keterkaitan</h4><p>Inti konseptual Bab 16 dan memanfaatkan pemrosesan koheren Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka satelit SAR yang lebih tinggi orbitnya akan menghasilkan resolusi azimut yang lebih buram.</p>
  </details>
  <details>
  <summary><h3>C. Resolusi jarak miring (*slant range*) dan jarak tanah (*ground range*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proyeksi geometris resolusi kompresi pulsa miring ke atas permukaan bumi mendatar [S-4][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi jarak miring dan jarak tanah serta memahami mengapa sudut datang yang terlalu curam memperburuk resolusi tanah.</p>
  <h4>Poin bahasan</h4><p>Konversi $\rho_{\text{ground}} = \rho_{\text{slant}} / \sin\theta_i$; peran lebar pita *chirp* $B$; kebutuhan sudut pandang samping (*side-looking*) untuk menghindari ambiguitas kiri-kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_i$ sudut datang (*incidence angle*, rad); $\rho_{\text{slant}}$ resolusi jarak miring (m); $\rho_{\text{ground}}$ resolusi tanah (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{\text{slant}} = \frac{c}{2B}$ dan $\rho_{\text{ground}} = \frac{c}{2B\sin\theta_i}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk $B = 100\text{ MHz}$ dan $\theta_i = 30^\circ$: $\rho_{\text{slant}} = 1{,}50\text{ m}$ dan $\rho_{\text{ground}} = 3{,}00\text{ m}$. Jika $\theta_i = 60^\circ$, $\rho_{\text{ground}}$ membaik menjadi $1{,}73\text{ m}$. Latihan: mengapa radar pencitra tidak boleh memandang lurus ke bawah (nadir, $\theta_i = 0^\circ$)?</p>
  <h4>Batas Cakupan</h4><p>Asumsi permukaan bumi datar lokal; distorsi topografi curam dibahas pada Subbab 16.D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kompresi pulsa Bab 4.C ke geometri pengamatan satelit.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka resolusi *slant range* dengan resolusi piksel di atas peta tanah.</p>
  </details>
  <details>
  <summary><h3>D. Distorsi geometris citra SAR: *foreshortening*, *layover*, dan *shadow*</h3></summary>
  <p><strong>Catatan:</strong> Memetakan efek topografi gunung curam terhadap urutan waktu tiba gema pada citra pandang samping [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah lereng bukit mengalami pemampatan (*foreshortening*), terbalik (*layover*), atau bayangan hitam (*shadow*).</p>
  <h4>Poin bahasan</h4><p>Geometri miring terhadap kemiringan lereng $\alpha$; *layover* ketika $\alpha &gt; \theta_i$ (puncak gunung tiba lebih dulu daripada kaki gunung); *shadow* di lereng belakang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha$ kemiringan lereng menghadap radar (rad); $\theta_i$ sudut datang radar lokal (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi *foreshortening*: $\alpha &lt; \theta_i$; kondisi *layover*: $\alpha &gt; \theta_i$; kondisi *shadow*: sudut belakang melebihi $90^\circ - \theta_i$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satelit dengan $\theta_i = 30^\circ$ memotret tebing gunung berlereng $45^\circ$ menghadap radar sehingga puncak tebing tampak mendahului dasarnya (*layover*). Latihan: jelaskan mengapa mengombinasikan lintasan *ascending* dan *descending* sangat penting di daerah pegunungan.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan geometri dasar; algoritma koreksi ortorektifikasi DEM (*Terrain Correction*) dibahas pada panduan GIS/SNAP.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal wajib sebelum menafsirkan citra kebencanaan Bab 18 dan fase InSAR Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membaca citra SAR mentah di wilayah pegunungan seolah-olah mengikuti geometri proyeksi ortogonal foto udara.</p>
  </details>
  <details>
  <summary><h3>E. *Speckle noise* dan pemrosesan *multi-looking*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bintik garam-merica koheren pada citra radar dan cara meredamnya dengan mengorbankan sebagian resolusi [S-4][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal fisika *speckle* sebagai interferensi acak antar-hamburan sub-piksel serta menghitung penurunan varians dari $N_L$ tampilan (*looks*).</p>
  <h4>Poin bahasan</h4><p>Beda sifat *speckle* (derau multiplikatif koheren) vs derau termal aditif; perataan non-koheren intensitas beberapa sub-apertur; filter spasial adaptif (Lee, Frost).</p>
  <h4>Definisi &amp; notasi</h4><p>$N_L$ jumlah *looks* independen; $ENL$ *Equivalent Number of Looks*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada intensitas *multi-look*, simpangan baku relatif menurun sebanding dengan $1/\sqrt{N_L}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan $N_L = 4$ *looks* memangkas variasi *speckle* hingga separuh ($\sigma/\mu = 0{,}5$) sekaligus memperhalus tampilan ladang homogen, dengan kompensasi resolusi membesar. Latihan: mengapa *speckle* tidak dapat dihilangkan dengan menaikkan daya pancar satelit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma filter *speckle* berbasis *deep learning*.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyiapkan pemahaman kualitas fasa untuk Bab 17 (InSAR).</p>
  <h4>Kesalahan umum</h4><p>Menganggap *speckle* sebagai cacat elektronik kamera yang seharusnya dihilangkan dengan memperpanjang pulsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Interferometri SAR (InSAR) dan Pemetaan Deformasi Permukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengeksploitasi perbedaan fasa gelombang mikro antar-dua akuisisi SAR koheren untuk mengukur topografi dan pergeseran tanah berskala milimeter.</p>
  <details>
  <summary><h3>A. Pembentukan interferogram dan selisih fasa dua lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perkalian konjugat dua citra SAR kompleks (*Single Look Complex*, SLC) mengekstrak beda lintasan sub-sentimeter [S-4][S-5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan komponen fasa interferometrik total (topografi, deformasi, atmosfer, derau) dan menjelaskan syarat koherensi fasa.</p>
  <h4>Poin bahasan</h4><p>Definisi interferogram $I = S_1 S_2^*$; kontribusi fasa $\phi_{\text{flat}}, \phi_{\text{topo}}, \phi_{\text{defo}}, \phi_{\text{atm}}, \phi_{\text{noise}}$; batas siklus $2\pi$ (*wrapped phase*).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi$ selisih fasa interferometrik (rad); $\lambda$ panjang gelombang radar (m); $\Delta R$ selisih jarak miring (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk deformasi sepanjang garis pandang (*line-of-sight*, LOS): $\Delta\phi_{\text{defo}} = \frac{4\pi}{\lambda}\,\Delta R_{\text{LOS}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada satelit pita C ($\lambda = 5{,}55\text{ cm}$), satu siklus frinji penuh ($2\pi$) tepat setara dengan pergeseran tanah sebesar $\lambda/2 = 2{,}775\text{ cm}$ sepanjang arah pandang! Latihan: hitung besar pergeseran per frinji untuk satelit pita L ($\lambda = 23{,}6\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau prinsip fisis interferogram; tidak membahas kode pemrosesan SBAS/PSI secara operasional.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fasa kompleks Bab 16 ke pengukuran deformasi bumi.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 (lintasan bolak-balik radar) sehingga mengira 1 frinji setara pergeseran sebesar $\lambda$, bukan $\lambda/2$.</p>
  </details>
  <details>
  <summary><h3>B. Garis dasar (*baseline*), tinggi ambiguitas, dan pembuatan DEM</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak pemisah tegak lurus antar-dua lintasan satelit ($B_\perp$) dengan sensitivitas tinggi topografi [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tinggi ambiguitas $h_{2\pi}$ dan membedakan strategi *baseline* panjang (untuk DEM) vs pendek (untuk deformasi).</p>
  <h4>Poin bahasan</h4><p>Geometri *baseline* tegak lurus $B_\perp$; *critical baseline* saat koherensi jatuh ke nol; prinsip misi pemetaan global SRTM dan TanDEM-X.</p>
  <h4>Definisi &amp; notasi</h4><p>$B_\perp$ *perpendicular baseline* (m); $h_{2\pi}$ perubahan tinggi per satu frinji $2\pi$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$h_{2\pi} = \frac{\lambda\,R\sin\theta_i}{2\,B_\perp}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $R = 800\text{ km}$, $\theta_i = 30^\circ$, $\lambda = 5{,}55\text{ cm}$, dan $B_\perp = 150\text{ m}$, diperoleh $h_{2\pi} \approx 74{,}0\text{ m}$ per siklus frinji. Jika $B_\perp$ mengecil menjadi $15\text{ m}$, $h_{2\pi}$ melonjak ke $740\text{ m}$ (tidak sensitif topografi namun ideal untuk deformasi). Latihan: tentukan efek $B_\perp$ terhadap pemisahan sinyal gempa bumi.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada geometri orbit sejajar mendekati ideal.</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep DInSAR pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira *baseline* sebesar mungkin selalu memperbaiki kualitas DEM tanpa memperhitungkan batas *critical baseline*.</p>
  </details>
  <details>
  <summary><h3>C. Interferometri diferensial (DInSAR) untuk gempa dan penurunan tanah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengurangkan model elevasi digital (DEM) referensi agar frinji yang tersisa murni mencerminkan deformasi permukaan [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan peta frinji ko-seismik gempa bumi dan penurunan muka tanah perkotaan (*subsidence*).</p>
  <h4>Poin bahasan</h4><p>Penghapusan $\phi_{\text{flat}}$ dan $\phi_{\text{topo}}$ memakai DEM eksternal; konversi frinji menjadi laju amblesan (cm/tahun); keterbatasan hanya mengukur komponen LOS 1D.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{LOS}}$ perpindahan sepanjang garis pandang satelit (m); $u_v, u_h$ komponen vertikal dan horizontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$d_{\text{LOS}} = -\frac{\lambda}{4\pi}\,\Delta\phi_{\text{unw}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kota pesisir turun $5{,}5\text{ cm}$ secara vertikal dan dipotret pita C ($\lambda = 5{,}55\text{ cm}$, $\theta_i = 30^\circ$), komponen LOS sebesar $5{,}5\cos 30^\circ = 4{,}76\text{ cm}$ menghasilkan sekitar $1{,}7$ frinji. Latihan: mengapa dua lintasan (*ascending* dan *descending*) diperlukan untuk memisahkan gerak vertikal dan timur-barat?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika ekstraksi perpindahan; interpretasi tektonik patahan gempa dirujuk ke geofisika.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan DInSAR bersama titik kontrol RTK-GNSS dari Bab 14.F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh nilai perpindahan LOS sebagai pergerakan vertikal murni padahal ada komponen horizontal.</p>
  </details>
  <details>
  <summary><h3>D. Koherensi interferometrik dan sumber dekorrelasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dua citra SAR kehilangan kesesuaian fasa sehingga peta deformasi menjadi acak dan tidak dapat dibaca [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi empat penyebab dekorrelasi: temporal (vegetasi tumbuh/angin), geometris ($B_\perp$), volumetrik, dan termal (SNR rendah).</p>
  <h4>Poin bahasan</h4><p>Definisi besaran koherensi $|\gamma| \in [0, 1]$; keunggulan penetrasi kanopi pita L dibanding pita C/X di hutan tropis; penggunaan koherensi rendah untuk deteksi kerusakan bangunan pasca-gempa.</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma = \frac{\langle S_1 S_2^* \rangle}{\sqrt{\langle |S_1|^2 \rangle \langle |S_2|^2 \rangle}}$ koherensi kompleks ($0 \le |\gamma| \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi koherensi termal: $\gamma_{\text{SNR}} = \frac{1}{1 + SNR^{-1}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: area perkotaan berbeton mempertahankan koherensi tinggi ($|\gamma| &gt; 0{,}7$) selama bertahun-tahun, sementara sawah atau hutan tropis turun ke $|\gamma| &lt; 0{,}2$ dalam beberapa hari pada pita C. Latihan: jelaskan mengapa *loss of coherence* justru berguna untuk memetakan area bangunan roboh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode *Persistent Scatterer InSAR* (PS-InSAR) secara matematis rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat hamburan volume Bab 7.E dengan keterbatasan pengamatan InSAR.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan citra pita C berjarak waktu satu tahun untuk mengukur penurunan tanah di tengah kebun kelapa sawit lebat.</p>
  </details>
  <details>
  <summary><h3>E. *Phase unwrapping* dan koreksi tunda atmosfer InSAR</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah mengubah fasa melingkar $[-\pi, \pi]$ menjadi perpindahan kontinu serta menyaring artefak uap air troposfer [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa tunda troposfer lokal (Bab 13.C) tampak seperti deformasi semu di InSAR dan bagaimana memverifikasinya memakai GNSS.</p>
  <h4>Poin bahasan</h4><p>Konsep pembukaan gulungan fasa (*phase unwrapping*); lompatan integer $2\pi$ akibat gradien curam atau koherensi rendah; kontaminasi uap air gunung berapi yang berkorelasi dengan topografi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi_{\text{unw}} = \Delta\phi_{\text{wrap}} + 2\pi k$ ($k \in \mathbb{Z}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan tunda uap air troposfer sebesar $2{,}8\text{ cm}$ meniru satu frinji deformasi penuh pada pita C [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: awan lembap di puncak gunung berapi dapat menimbulkan 2 frinji palsu yang tampak seperti penggelembungan magma. Perbandingan lintas tanggal akuisisi dan stasiun GNSS lokal memastikan apakah sinyal tersebut atmosferik atau deformasi nyata. Latihan: jelaskan mengapa *phase unwrapping* gagal di tepi tebing yang sangat curam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan algoritma *branch-cut* atau MCF (*Minimum Cost Flow*).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menghubungkan langsung tunda troposfer Bab 13.C ke penginderaan jauh.</p>
  <h4>Kesalahan umum</h4><p>Langsung menafsirkan frinji tunggal pada satu pasangan citra gunung berapi sebagai tanda erupsi tanpa cek atmosfer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Penginderaan Jauh untuk Kebencanaan, Maritim, dan Pertanian</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan radar cuaca, SAR, InSAR, radiometer pasif, dan GPS ke dalam studi kasus pemantauan bumi operasional.</p>
  <details>
  <summary><h3>A. Pemetaan banjir dan tanah longsor menembus awan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kontras pantulan spekular air tenang dan penurunan koherensi SAR saat bencana hidrometeorologi berlangsung [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur deteksi cepat genangan banjir dari perubahan nilai $\sigma^0$ sebelum dan sesudah bencana.</p>
  <h4>Poin bahasan</h4><p>Gelapnya genangan air terbuka pada citra SAR (pantulan spekular menjauh); tantangan deteksi banjir di bawah kanopi hutan atau di permukiman (*double-bounce* meningkat); identifikasi longsor.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \sigma^0 = \sigma^0_{\text{pasca}} - \sigma^0_{\text{pra}}$ (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang deteksi awal banjir terbuka umumnya berada pada penurunan $\sigma^0$ di bawah $-15$ hingga $-20\text{ dB}$ (tergantung polarisasi dan angin) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat badai besar menutupi suatu lembah dengan awan tebal selama 5 hari, satelit optik lumpuh, namun SAR pita C tetap dapat memetakan batas genangan pada malam hari. Latihan: mengapa angin kencang yang mengombak air banjir dapat menyebabkan air tersebut tidak tampak hitam pekat di citra SAR?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika deteksi perubahan hamburan; distribusi logistik kebencanaan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan hamburan permukaan Bab 7.E dan pencitraan SAR Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ambang $\sigma^0$ tunggal tanpa membedakan air tenang dengan bayangan radar lereng gunung (*shadow*).</p>
  </details>
  <details>
  <summary><h3>B. Pengawasan maritim: deteksi kapal dan tumpahan minyak</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kontras tinggi target logam terhadap laut serta peredaman gelombang kapiler laut oleh lapisan minyak [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tanda fisis kapal logam (*bright point*) dari tumpahan minyak (*dark slick*) beserta *look-alike* alami seperti area angin tenang.</p>
  <h4>Poin bahasan</h4><p>Pantulan *double-bounce* kapal (RCS besar); mekanisme peredaman gelombang Bragg kapiler oleh minyak; konfirmasi identitas memakai data AIS (*Automatic Identification System*).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang Bragg permukaan laut $\lambda_B = \frac{\lambda}{2\sin\theta_i}$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kontras kapal-ke-laut ditentukan oleh $SCR = \sigma_{\text{kapal}} / (\sigma^0_{\text{laut}} A_c)$ [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pita C ($\lambda = 5{,}55\text{ cm}$) pada $\theta_i = 35^\circ$, hamburan balik laut didominasi gelombang riak sepanjang $\lambda_B = 4{,}84\text{ cm}$. Lapisan minyak meredam riak tersebut sehingga tampak gelap kontras. Latihan: jelaskan mengapa tumpahan minyak sulit dibedakan dari laut saat kecepatan angin $&lt; 2\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penegakan hukum laut atau patroli udara operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio $SCR$ Bab 3.E dengan pencitraan SAR maritim.</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua bercak hitam di permukaan laut pada citra SAR pasti sebagai tumpahan minyak.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan pertanian, biomassa hutan, dan kelembapan tanah</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kepekaan dielektrik air dan penetrasi gelombang mikro panjang untuk memantau siklus tanam dan stok karbon [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan pita C (pertanian musiman/padi) vs pita L (biomassa hutan dan tanah di bawah kanopi).</p>
  <h4>Poin bahasan</h4><p>Korelasi kuat konstanta dielektrik tanah dengan kadar air; sinyal *double-bounce* khas pada sawah tergenang saat fase awal tanam padi; saturasi hamburan balik pita C pada hutan lebat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r$ permitivitas relatif tanah; indeks polarisasi silang $HV/VV$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penetrasi gelombang dalam kanopi meningkat seiring bertambahnya panjang gelombang $\lambda$ (pita P &gt; L &gt; C &gt; X) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lahan sawah, $\sigma^0_{VV}$ mulanya rendah saat lahan tergenang, lalu naik drastis saat batang padi tumbuh tegak (pantulan *double-bounce* air-batang), sehingga fase tanam terdeteksi jelas meski musim hujan berawan. Latihan: pilih pita terbaik untuk memantau biomassa hutan hujan tropis.</p>
  <h4>Batas Cakupan</h4><p>Model alometrik biomassa spesifik spesies kayu berada di bidang kehutanan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan polarisasi Bab 7.D dan emisi dielektrik Bab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira citra SAR pita X dapat menembus kanopi hutan hujan tropis hingga ke permukaan tanah.</p>
  </details>
  <details>
  <summary><h3>D. Pemantauan gunung berapi dan infrastruktur kritis dengan InSAR + GNSS</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pemetaan spasial luas InSAR dengan ketepatan temporal menerus stasiun GNSS lokal [S-3][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sinergi kedua teknik untuk memantau inflasi gunung berapi, pergeseran bendungan, dan amblesan jalan tol.</p>
  <h4>Poin bahasan</h4><p>InSAR menawarkan kepadatan titik pengamatan luar biasa (ribuan piksel/$\text{km}^2$) namun hanya 1D LOS tiap beberapa hari; GNSS memberi posisi 3D menerus (detik) pada titik terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor 3D $(u_E, u_N, u_U)$ dari GNSS vs komponen 1D $d_{\text{LOS}}$ dari InSAR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi silang: $d_{\text{LOS}}^{\text{GNSS}} = \mathbf{u}_{\text{LOS}} \cdot \mathbf{d}_{\text{GNSS}}$ dibandingkan dengan nilai InSAR di lokasi stasiun [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stasiun RTK-GNSS di lereng gunung berapi mencatat vektor perpindahan kumulatif $\mathbf{d}_{\text{GNSS}} = (20{,}0;\, 10{,}0;\, 30{,}0)\text{ mm}$ (timur, utara, atas); jika vektor satuan arah pandang satelit adalah $\mathbf{u}_{\text{LOS}} = (-0{,}60;\, 0{,}15;\, 0{,}786)$, maka proyeksi ke garis pandang InSAR adalah $d_{\text{LOS}}^{\text{GNSS}} = (-0{,}60)(20{,}0) + (0{,}15)(10{,}0) + (0{,}786)(30{,}0) = 13{,}08\text{ mm}$ untuk dibandingkan langsung dengan peta deformasi elips InSAR beradius $8\text{ km}$. Latihan: jelaskan keterbatasan memakai GNSS saja tanpa InSAR pada pemetaan patahan baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode peringatan dini bencana atau manajemen evakuasi sipil.</p>
  <h4>Keterkaitan</h4><p>Mempertemukan bagian GPS (Bab 14.F) dan InSAR (Bab 17.C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua teknik saling menggantikan sepenuhnya alih-alih saling melengkapi.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan atmosfer, curah hujan global, dan oseanografi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peran gabungan radar altimetri, *scatterometer* angin laut, dan radiometer pasif dalam sains iklim bumi [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan instrumen gelombang mikro utama ke besaran oseanografi dan atmosfer yang diukurnya (tinggi muka laut, angin permukaan, salinitas).</p>
  <h4>Poin bahasan</h4><p>Radar altimeter untuk tinggi muka laut (presisi cm) dan gelombang; *scatterometer* untuk kecepatan/arah angin laut; radiometer untuk suhu permukaan laut (SST) menembus awan.</p>
  <h4>Definisi &amp; notasi</h4><p>$SSH$ tinggi muka laut (*Sea Surface Height*); $SWH$ tinggi gelombang signifikan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Altimetri dasar: $SSH = H_{\text{orbit}} - R_{\text{alt}} - \Delta_{\text{koreksi}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satelit altimeter berada pada ketinggian orbit $H_{\text{orbit}} = 1{.}336{.}000{,}00\text{ m}$, jarak ukur altimeter mentah $R_{\text{alt}} = 1{.}335{.}996{,}45\text{ m}$, dan total koreksi atmosfer/pasut $\Delta_{\text{koreksi}} = 2{,}35\text{ m}$, maka tinggi muka lautnya adalah $SSH = 1{.}336{.}000{,}00 - 1{.}335{.}996{,}45 - 2{,}35 = 1{,}20\text{ m}$ (derajat ketelitian sentimeter yang diperlukan sebelum dirata-ratakan demi tren global $3\text{--}4\text{ mm/tahun}$). Latihan: kaitkan komponen koreksi ini kembali ke Bab 13.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengikhtisarkan prinsip instrumen gelombang mikro; analisis sirkulasi laut global berada di oseanografi.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan seluruh konsep radiasi, radar, GPS, dan radiometri.</p>
  <h4>Kesalahan umum</h4><p>Mengira radar altimeter dapat mengukur tinggi muka laut hingga sentimeter tanpa mengoreksi posisi orbit dan atmosfer.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi data multi-sensor optik, SAR, dan GPS</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prinsip fusi data antara citra optik multispektral, hamburan balik radar SAR, dan kontrol lapangan GPS [S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kekuatan dan batas masing-masing sensor dalam satu kerangka pemantauan lingkungan terpadu.</p>
  <h4>Poin bahasan</h4><p>Informasi komposisi kimia/klorofil (optik) vs struktur/kekasaran/kadar air (SAR) vs koordinat absolut 3D (GPS); pentingnya koregistrasi geometris akurat dan validasi *ground truth*.</p>
  <h4>Definisi &amp; notasi</h4><p>Koregistrasi geospasial; *Ground Control Points* (GCP) berbasis GNSS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akurasi lokasi gabungan minimal dibatasi oleh akar jumlah kuadrat galat registrasi: $\sigma_{\text{reg}} = \sqrt{\sigma_{\text{opt}}^2 + \sigma_{\text{SAR}}^2 + \sigma_{\text{GCP}}^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan deforestasi tahunan di wilayah tropis memadukan deteksi cepat perubahan mingguan memakai SAR (menembus awan) diikuti verifikasi jenis tutupan lahan saat langit cerah dengan optik. Latihan: buat matriks keputusan pemilihan sensor untuk 3 studi kasus lingkungan lokal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerangka *machine learning* fusi citra tingkat piksel secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan menghubungkan seluruh buku ke praktik penginderaan jauh modern.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung indeks vegetasi optik (NDVI) dengan $\sigma^0$ radar tanpa menyamakan proyeksi geometris dan resolusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Keselamatan Radiasi Frekuensi Radio, Regulasi Spektrum, dan Etika Aplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas batas paparan radiasi non-pengion radar dan antena pemancar sesuai pedoman internasional ICNIRP 2020 dan IEEE Std C95.1-2019 serta aspek privasi.</p>
  <details>
  <summary><h3>A. Radiasi non-pengion vs pengion dan mekanisme efek termal</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan energi foton gelombang radio/mikro terhadap sinar-X atau sinar gamma serta mekanisme utama penyerapan energi pada jaringan biologis [S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi foton $E = hf$ pada pita radar dan menjelaskan mengapa efek kesehatan mapan utama pada $100\text{ kHz}\text{--}300\text{ GHz}$ bersifat termal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan energi foton eV vs ambang ionisasi ($\sim 10\text{ eV}$); pemanasan jaringan dielektrik; besaran *Specific Absorption Rate* ($SAR$, W/kg) dan kerapatan daya ($S$, $\text{W/m}^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$E = hf$ energi foton (J atau eV); $SAR$ laju absorpsi spesifik (W/kg); $S$ rapat daya gelombang bidang ($\text{W/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $f = 3\text{ GHz}$, $E = hf = 1{,}99\times 10^{-24}\text{ J} = 1{,}24\times 10^{-5}\text{ eV}$ — hampir sejuta kali lebih lemah daripada ambang ionisasi [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahkan pada radar pita W ($100\text{ GHz}$), energi foton baru mencapai $0{,}41\text{ meV}$, sehingga risiko utamanya adalah pemanasan permukaan jaringan jika rapat daya sangat tinggi. Latihan: bandingkan energi foton sinyal GPS $L_1$ terhadap cahaya tampak hijau.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas efek biologis mapan sesuai konsensus ilmiah internasional; tidak memberikan saran atau diagnosis medis individu.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan spektrum Bab 1 dengan keselamatan manusia di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua gelombang berlabel "radiasi" mampu merusak ikatan DNA secara langsung seperti sinar-X.</p>
  </details>
  <details>
  <summary><h3>B. Standar batas paparan internasional ICNIRP 2020 dan IEEE Std C95.1-2019</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tingkat acuan (*reference levels*) paparan medan elektromagnetik publik dan pekerja untuk frekuensi $2\text{--}300\text{ GHz}$ [S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan batas paparan masyarakat umum dan pekerja terlatih serta menerapkan waktu rata-rata paparan.</p>
  <h4>Poin bahasan</h4><p>Revisi terbaru pedoman ICNIRP (2020) dan IEEE Std C95.1-2019; pembagian zona tak terbatas (publik) vs terbatas (pekerja); perbedaan kerapatan daya insiden rata-rata $30$ menit.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{ref}}$ tingkat acuan kerapatan daya insiden ($\text{W/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rentang $2\text{--}300\text{ GHz}$ (rata-rata seluruh tubuh): ICNIRP 2020 menetapkan $10\text{ W/m}^2$ (masyarakat umum) dan $50\text{ W/m}^2$ (pekerja) [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: antena radar berdaya rata-rata kecil atau bersiklus kerja rendah dievaluasi berdasarkan daya rata-rata selama selang waktu acuan (30 menit), bukan hanya daya puncak pulsa semata. Latihan: hitung perbandingan batas publik dan pekerja dalam satuan dB ($7\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Regulasi nasional tiap negara dapat mengadopsi angka lebih ketat; pembaca wajib memverifikasi aturan otoritas lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan jarak aman pada Subbab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas paparan pekerja ($50\text{ W/m}^2$) untuk area permukiman atau tempat umum.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan jarak aman berkas utama radar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung radius zona larang masuk di depan antena radar daya tinggi menggunakan hukum kuadrat terbalik medan jauh [S-1][S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak aman publik dan pekerja pada sumbu utama berkas radar serta memahami peran *duty cycle* dan pergerakan pemindaian antena.</p>
  <h4>Poin bahasan</h4><p>Rapat daya medan jauh $S = P_{\text{avg}} G / (4\pi R^2)$; perbandingan skenario berkas diam vs berputar; batas aman konservatif apabila berkas berhenti menghadap pekerja.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{avg}} = P_t\cdot D$ daya pancar rata-rata (W); $G$ penguatan antena linier; $R_{\text{aman}}$ jarak aman (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{aman}} = \sqrt{\frac{P_{\text{avg}}\,G}{4\pi\,S_{\text{ref}}}}$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk pancaran $100\text{ kW}$ kontinu (atau skenario terburuk berkas diam tanpa pengurangan siklus kerja), $G = 30\text{ dBi}$ ($1000$): pada $R = 100\text{ m}$, $S = 795{,}77\text{ W/m}^2$; pada $R = 500\text{ m}$, $S = 31{,}83\text{ W/m}^2$; pada $R = 1000\text{ m}$, $S = 7{,}96\text{ W/m}^2$. Jarak aman ICNIRP 2020: publik ($10\text{ W/m}^2$) $= 892{,}1\text{ m}$ dan pekerja ($50\text{ W/m}^2$) $= 398{,}9\text{ m}$. Latihan: hitung ulang jarak aman jika radar beroperasi dengan siklus kerja $D = 0{,}01$ ($P_{\text{avg}} = 1\text{ kW}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan medan jauh berlaku untuk $R &gt; 2D^2/\lambda$; zona medan dekat memerlukan simulasi/pengukuran probe langsung.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan anggaran daya Bab 3 ke evaluasi keselamatan kerja fisik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jarak aman medan jauh memakai daya puncak pulsa tanpa mempertimbangkan siklus kerja maupun potensi berkas macet.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan perangkat navigasi, interferensi medis, dan operasi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau langkah pencegahan praktis di sekitar radar bandara, radar kapal, dan menara pemancar [S-6].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko bahaya RF terhadap bahan bakar/peledak listrik, perangkat medis implan, serta prosedur *lockout/tagout* pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Pagar pembatas dan rambu peringatan RF; larangan menatap langsung tanduk pandu gelombang (*waveguide horn*); bahaya *spark ignition* dekat pengisian bahan bakar; penghentian pancaran sebelum teknisi memanjat menara.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO (*Lockout/Tagout*); zona *keep-out*; HERO (*Hazards of Electromagnetic Radiation to Ordnance*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keselamatan standar: matikan dan kunci sumber daya RF $\to$ verifikasi dengan *RF field meter* terkalibrasi $\to$ baru lakukan inspeksi fisik [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar navigasi kapal berputar dimatikan sebelum kru naik ke tiang mast untuk mengecat atau memeriksa antena VHF agar tidak terkena paparan medan dekat berdensitas tinggi. Latihan: susun daftar periksa 4 poin sebelum memasuki kubah radar cuaca.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi sirkuit pemancar maupun prosedur medis darurat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 19.C dengan prosedur operasional nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan jarak aman perhitungan di atas kertas tanpa memasang mekanisme penguncian fisik pemancar.</p>
  </details>
  <details>
  <summary><h3>E. Etika data penginderaan jauh, pelacakan GPS, dan kedaulatan spektrum</h3></summary>
  <p><strong>Catatan:</strong> Merefleksikan tanggung jawab sosial atas penggunaan teknologi pengawasan lokasi presisi tinggi dan citra satelit resolusi meter [S-3][S-4].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi isu privasi pelacakan GPS, keamanan informasi infrastruktur kritis, dan keterbukaan data iklim untuk kepentingan publik.</p>
  <h4>Poin bahasan</h4><p>Privasi lokasi individu dari sinyal GNSS/ponsel; bahaya penyalahgunaan *jamming* dan *spoofing* terhadap navigasi maritim/penerbangan; etika berbagi data citra kebencanaan secara terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>*Jamming* (pengacakan daya tinggi); *spoofing* (pemalsuan sinyal navigasi); tata kelola data geospasial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko etis menggunakan tiga pertanyaan: siapa yang memiliki izin akses data lokasi, apa dampak jika sinyal dipalsukan, dan bagaimana data dimanfaatkan secara adil saat bencana [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *spoofing* GPS di sekitar pelabuhan dapat menggeser posisi kapal di peta elektronik ratusan meter meski radar tetap menunjukkan garis pantai yang sebenarnya. Latihan: rancang alasan mengapa navigasi keselamatan harus mengombinasikan GNSS, radar, dan pengamatan visual.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan kerangka refleksi etis dan keamanan teknis tingkat pengantar; bukan nasihat hukum privasi.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Buku 38 dengan menyatukan aspek fisika, aplikasi, keselamatan, dan tanggung jawab sosial.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data lokasi GPS bersifat mustahil dipalsukan atau aman tanpa verifikasi silang dari sensor independen.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ol>
<li>Cumming, I. G., &amp; Wong, F. H. (2005). <em>Digital Processing of Synthetic Aperture Radar Data: Algorithms and Implementation</em>. Artech House. ISBN 978-1-58053-058-3.</li>
<li>IEEE International Committee on Electromagnetic Safety. (2019). <em>IEEE Std C95.1-2019: IEEE Standard for Safety Levels with Respect to Human Exposure to Electric, Magnetic, and Electromagnetic Fields, 0 Hz to 300 GHz</em>. IEEE Standards Association. https://standards.ieee.org/standard/C95_1-2019.html</li>
<li>International Commission on Non-Ionizing Radiation Protection. (2020). Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz). <em>Health Physics</em>, 118(5), 483–524. https://doi.org/10.1097/HP.0000000000001210</li>
<li>Misra, P., &amp; Enge, P. (2012). <em>Global Positioning System: Signals, Measurements, and Performance</em> (Revised 2nd ed.). Ganga-Jamuna Press. (1st ed. 2001, ISBN 978-0-9709544-0-4).</li>
<li>Richards, M. A. (2014). <em>Fundamentals of Radar Signal Processing</em> (2nd ed.). McGraw-Hill Education. ISBN 978-0-07-179832-7.</li>
<li>Skolnik, M. I. (2001). <em>Introduction to Radar Systems</em> (3rd ed.). McGraw-Hill. ISBN 978-0-07-288138-0.</li>
<li>Ulaby, F. T., &amp; Long, D. G. (2014). <em>Microwave Radar and Radiometric Remote Sensing</em>. University of Michigan Press. ISBN 978-0-472-11935-6.</li>
</ol>
</details>
