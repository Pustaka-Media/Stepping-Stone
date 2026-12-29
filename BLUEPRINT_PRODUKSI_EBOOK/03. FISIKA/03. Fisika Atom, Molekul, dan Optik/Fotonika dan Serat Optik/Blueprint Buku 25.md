<h1>Fotonik untuk Lidar dan Pengukuran Jarak</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Prinsip <em>time-of-flight</em> (ToF) langsung dan tak langsung, lidar koheren <em>frequency-modulated continuous-wave</em> (FMCW), sumber laser berpulsa dan ter-<em>chirp</em>, mekanisme pemindaian berkas (mekanis, MEMS, <em>flash</em>, OPA), optik penerima, detektor APD dan SPAD, TDC/histogram foton, pemrosesan sinyal jarak dan <em>full-waveform</em>, kalibrasi radiometrik/<em>boresight</em>, serta keselamatan mata laser (IEC 60825-1). <strong>TIDAK</strong> membahas interferometri jarak presisi skala sub-panjang gelombang berbasis rongga optik atau kunci frekuensi (dibahas di cabang Laser dan Optika Kuantum, Buku 26 dst.), teori pandu gelombang serat dasar (Buku 19), sensor serat optik FBG/interferometer/terdistribusi (Buku 24), maupun perancangan mekanik kendaraan otonom (Bidang 02) dan algoritma persepsi pembelajaran mendalam (Bidang 08).</p>

<p><strong>Peta Sumber Primer &amp; Otoritatif:</strong></p>
<ul>
<li><strong>[S-1]</strong> McManamon, P. F. (2019). <em>LiDAR Technologies and Systems</em>. SPIE Press (PM300), Bellingham, WA. ISBN 978-1-5106-2539-6; DOI: <code>10.1117/3.2518254</code>. (Persamaan jarak lidar, SNR, detektor, dan arsitektur sistem.)</li>
<li><strong>[S-2]</strong> McManamon, P. F. (2015). <em>Field Guide to Lidar</em>. SPIE Press (FG36). ISBN 978-1-62841-654-1. (Ringkasan persamaan desain, propagasi atmosfer, BRDF, dan radiometri lidar.)</li>
<li><strong>[S-3]</strong> Shan, J., &amp; Toth, C. K. (Eds.). (2018). <em>Topographic Laser Ranging and Scanning: Principles and Processing</em> (2nd ed.). CRC Press, Taylor &amp; Francis Group. ISBN 978-1-4987-7227-3. (Pemindaian topografi, <em>full-waveform</em>, kalibrasi <em>boresight</em>, dan penyesuaian jalur.)</li>
<li><strong>[S-4]</strong> International Electrotechnical Commission (IEC). (2014). <em>IEC 60825-1:2014 — Safety of laser products — Part 1: Equipment classification and requirements</em> (Ed. 3.0). Geneva: IEC. (Batas emisi dapat diakses, MPE, dan klasifikasi Kelas 1 pada 905 nm vs 1550 nm.)</li>
<li><strong>[S-5]</strong> Piron, F., Morrison, D., Yuce, M. R., &amp; Redoute, J.-M. (2021). A Review of Single-Photon Avalanche Diode Time-of-Flight Imaging Sensor Arrays. <em>IEEE Sensors Journal</em>, 21(11), 12654–12666. DOI: <code>10.1109/JSEN.2020.3039362</code>. (Arsitektur SPAD 3D-<em>stacked</em>, <em>fill factor</em>, TDC, dan supresi latar belakang.)</li>
<li><strong>[S-6]</strong> Liu, Y., &amp; Hu, H. (2025). Integrated Optical Phased Array with 180-Degree Field of View for Solid-State 2D Optical Beam Steering. <em>Journal of Lightwave Technology</em>, 43(13), 6086–6091. DOI: <code>10.1109/JLT.2025.3557369</code>. (OPA terintegrasi SOI, <em>beam steering</em> 2D padat, dan kontrol <em>side lobe</em>.)</li>
<li><strong>[S-7]</strong> Zhang, M., Wang, Y., Zhang, L., Hu, Q., Zhao, S., Liang, L., Chen, Y., &amp; Qin, L. (2023). Phase-modulated continuous-wave coherent ranging method for optical phased array lidar. <em>Optics Express</em>, 31(4), 6514–6528. DOI: <code>10.1364/OE.477952</code>. (Pengukuran jarak koheren PhMCW pada lidar OPA padat.)</li>
<li><strong>[S-8]</strong> Zhang, L., Xie, Q., Na, Q., Zhuang, D., Nie, X., Wang, L., Kim, S., Song, J., &amp; Wang, L. (2025). Time-lens-based optical phased array LiDAR for ranging and accuracy enhancement. <em>APL Photonics</em>, 10, 116102. DOI: <code>10.1063/5.0281723</code>. (Kompresi pulsa optik berbasis lensa waktu untuk peningkatan daya puncak dan presisi jarak OPA lidar.)</li>
</ul>

<p><strong>Konvensi Notasi &amp; Satuan:</strong> Seluruh besaran mengikuti Sistem Internasional (SI): jarak $R$ (m), waktu tempuh $t$ (s), laju cahaya $c = 2{,}99792458\times 10^8\text{ m/s}$, konstanta Planck $h = 6{,}626\times 10^{-34}\text{ J}\cdot\text{s}$, muatan elementer $q = 1{,}602\times 10^{-19}\text{ C}$, panjang gelombang $\lambda$ (nm atau m), daya optik $P$ (W), reflektansi Lambertian $\rho$ (tak berdimensi), dan transmisi atmosfer satu arah $T_a$ (tak berdimensi). Tanda koma digunakan sebagai pemisah desimal dalam teks dan <code>{,}</code> di dalam ekspresi LaTeX.</p>

<details>
<summary><h2>Bab 1: Peta Fotonik Lidar, Geometri Pengukuran, dan Persamaan Jarak Optik</h2></summary>
<p><strong>Catatan:</strong> Membangun kerangka fisis menyeluruh sistem lidar aktif, dari arsitektur pemancar–kanal–penerima hingga persamaan jarak radiometrik untuk target terluas, titik, dan atmosfer [S-1][S-2].</p>
  <details>
  <summary><h3>A. Taksonomi Sistem Lidar dan Posisi terhadap Sensor Optik Lain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arsitektur lidar aktif berdasarkan teknik modulasi, panjang gelombang, mode deteksi, dan platform aplikasi [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Klasifikasi dToF, iToF/AMCW, FMCW, dan PhMCW; perbandingan lidar vs radar gelombang milimeter dan kamera pasif; rentang 905 nm, 1064 nm, dan 1550 nm; taksonomi deteksi langsung vs koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>Lidar (<em>Light Detection and Ranging</em>) memancarkan radiasi optik aktif berpanjang gelombang $\lambda$ dan mengekstrak jarak $R = c\tau/2$ dari tunda pergi-pulang $\tau$, berbeda dari pencitraan pasif yang mengandalkan pencahayaan ambien [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan sistem menurut empat sumbu: (1) sumber ($905\text{ nm}$ Si-kompatibel vs $1550\text{ nm}$ InGaAs); (2) modulasi (pulsa, AMCW, FMCW <em>chirp</em>, kode fase); (3) pemindaian (mekanis, MEMS, <em>flash</em>, OPA); (4) deteksi (langsung APD/SPAD vs koheren heterodin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah lidar otomotif mengukur jarak $R=150\text{ m}$ dengan tunda pergi-pulang $\tau = 2R/c = 1000{,}7\text{ ns}$. Resolusi sudut $0{,}1^\circ$ ($1{,}75\text{ mrad}$) setara dengan lebar berkas $0{,}26\text{ m}$ pada jarak tersebut. Latihan: bandingkan lebar berkas tersebut dengan radar $77\text{ GHz}$ berresolusi sudut $1^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail rancangan perangkat lunak fusi sensor kendaraan otonom (Bidang 08) atau regulasi lalu lintas.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta konseptual bagi Bab 4–7 (teknik pengukuran jarak), Bab 8–11 (pemancar dan pemindaian), serta Bab 12–16 (penerima dan detektor).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua sistem lidar sebagai kamera kedalaman berbasis pulsa, padahal lidar koheren FMCW mengukur pergeseran frekuensi dan kecepatan Doppler secara simultan.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Dasar dan Hubungan Waktu Tempuh terhadap Jarak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan eksak antara jarak radial, tunda waktu pergi-pulang, ketidakpastian waktu, dan ambiguitas jarak maksimum [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Persamaan jarak radial $R$; kecepatan cahaya dalam udara $c/n_g$; ambiguitas jarak $R_{\text{amb}}$ akibat frekuensi pengulangan pulsa (PRF); pengaruh indeks bias atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk indeks bias grup udara $n_g \approx 1{,}00027$ (permukaan laut), laju rambat pulsa adalah $v_g = c/n_g$, jarak $R = v_g \tau/2$, dan jarak tak ambigu pada laju pengulangan $f_r$ adalah $R_{\text{amb}} = v_g/(2f_r)$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\tau$ dari sisi naik atau titik pusat pulsa pantul; 2) Tentukan resolusi jarak dari ketidakpastian waktu $\sigma_R = v_g \sigma_\tau / 2$; 3) Pastikan $R_{\max} < R_{\text{amb}}$ atau gunakan PRF majemuk untuk resolusi ambiguitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk lidar ber-PRF $f_r = 500\text{ kHz}$ di udara ($n_g = 1{,}00027$), $R_{\text{amb}} = (2{,}9971\times 10^8)/(2\times 5\times 10^5) = 299{,}7\text{ m}$. Jika $f_r$ dinaikkan ke $2\text{ MHz}$, $R_{\text{amb}}$ turun menjadi $74{,}9\text{ m}$. Latihan: hitung selisih jarak akibat mengabaikan $n_g = 1{,}00027$ pada jarak $R = 10\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi lintasan lurus homogen; pembelokan refraksi atmosfer lintasan miring panjang dibahas pada Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi analisis ambiguitas pulsa pada dToF (Bab 4) dan iToF (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 2 pada perjalanan pergi-pulang sehingga jarak terbaca dua kali lipat dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Jarak Lidar untuk Target Terluas (Extended Target)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan daya optik terima pada target Lambertian yang lebih besar dari jejak berkas laser [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Asumsi target terluas Lambertian; daya pancar $P_t$; reflektansi difus $\rho$; bukaan penerima $A_r = \pi D^2/4$; efisiensi optik sistem $\eta_{\text{sys}}$; pelemahan atmosfer dua arah $T_a^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Target terluas (<em>extended target</em>) menutupi seluruh penampang berkas. Daya terima mengikuti hukum kuadrat terbalik: $P_r = P_t \frac{\rho}{\pi} \frac{A_r}{R^2} \eta_{\text{sys}} T_a^2 \cos\theta_i$, dengan $\theta_i$ sudut datang normal [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $R\theta_{\text{div}} < d_{\text{target}}$; 2) Substitusi $A_r = \pi D^2/4$; 3) Sederhanakan $\rho A_r/(\pi R^2) = \rho D^2/(4R^2)$; 4) Kalikan $\eta_{\text{sys}}$ dan $T_a^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P_t=100\text{ W}$, $\rho=0{,}10$, $D=5{,}0\text{ cm}$, $R=150\text{ m}$, $\eta_{\text{sys}}=0{,}50$, $T_a=0{,}90$, dan $\theta_i=0^\circ$, daya terima $P_r = 0{,}11\,\mu\text{W}$. Latihan: hitung $P_r$ bila jarak digandakan menjadi $300\text{ m}$ dengan $T_a = 0{,}81$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pantulan difus Lambertian murni; pantulan spekular dan retroreflektor dianalisis pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk perhitungan anggaran tautan pada Bab 4, 8, 12, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum pangkat empat $1/R^4$ milik radar/target titik pada target terluas yang sebenarnya berhukum $1/R^2$.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Jarak Lidar untuk Target Titik dan Target Kawat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketergantungan jarak $1/R^4$ pada target titik dan $1/R^3$ pada target linear sempit seperti kabel listrik [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Target terpecahkan vs tak terpecahkan; penampang hamburan optik $\sigma_{\text{opt}}$; target garis berlebar $w$; implikasi deteksi rintangan tipis untuk UAV.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk target titik kecil dari berkas berdivergensi $\theta_{\text{div}}$, $P_r = P_t \frac{4}{\pi \theta_{\text{div}}^2 R^2} \sigma_{\text{opt}} \frac{A_r}{4\pi R^2} \eta_{\text{sys}} T_a^2 \propto R^{-4}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan ukuran target $d$ dengan diameter berkas $d_b = R\theta_{\text{div}}$; 2) Gunakan $R^{-2}$ jika $d \gg d_b$, $R^{-3}$ jika $d_1 \ll d_b \ll d_2$ (kabel), dan $R^{-4}$ jika $d \ll d_b$; 3) Hitung marjin SNR terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas $\theta_{\text{div}}=1{,}0\text{ mrad}$ pada $R=100\text{ m}$ memiliki diameter $0{,}10\text{ m}$. Kabel berdiameter $w=0{,}01\text{ m}$ hanya mencegat sekitar $w/d_b = 10\%$ daya berkas sehingga penurunan dayanya sebanding dengan $R^{-3}$ alih-alih $R^{-2}$. Latihan: hitung rasio daya terima kabel pada $R=200\text{ m}$ terhadap $R=100\text{ m}$ (abaikan $T_a$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek difraksi Fresnel di tepi kabel atau turbulensi kuat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan deteksi objek kecil pada Bab 3 dan pemrosesan puncak ganda di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi jangkauan deteksi kabel tegangan tinggi menggunakan rumus target terluas sehingga sistem gagal mendeteksi di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Tautan Optik dan Konsep Rasio Sinyal terhadap Derau (SNR)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran daya ujung-ke-ujung dan memetakan sumber derau dominan dalam penerima lidar [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Anggaran tautan dalam dB; efisiensi pemancar, atmosfer, optik penerima, filter sempit, dan kopling detektor; SNR arus dan SNR daya; probabilitas deteksi $P_d$ serta alarm palsu $P_{\text{fa}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada deteksi langsung, $\text{SNR}_{\text{arus}} = \frac{i_s}{\sqrt{\sigma_{\text{shot}}^2 + \sigma_{\text{bg}}^2 + \sigma_{\text{th}}^2 + \sigma_{\text{dark}}^2}}$, sedangkan SNR daya adalah kuadratnya [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversi semua rugi ke dB; 2) Jumlahkan $\eta_{\text{tx}}$, $T_a^2$, $\eta_{\text{rx}}$, dan transmisi filter $\eta_f$; 3) Hitung daya terima $P_r$; 4) Bandingkan $P_r$ terhadap <em>Noise Equivalent Power</em> (NEP) detektor pada lebar pita $B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P_r = 2{,}0\,\mu\text{W}$, responsivitas $\mathcal{R}=0{,}90\text{ A/W}$, dan total arus derau RMS $\sigma_i = 0{,}18\,\mu\text{A}$, maka $i_s = 1{,}80\,\mu\text{A}$, $\text{SNR}_{\text{arus}} = 10{,}0$, dan $\text{SNR}_{\text{daya}} = 20\text{ dB}$. Latihan: hitung kenaikan $P_t$ minimum (dalam dB) agar $\text{SNR}_{\text{arus}}$ naik menjadi $15{,}0$ pada kondisi derau termal dominan.</p>
  <h4>Batas Cakupan</h4><p>Analisis detail derau penguatan berlebih APD dan derau <em>shot</em> koheren masing-masing dibahas pada Bab 13 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi templat evaluasi performa yang digunakan ulang lintas Bab 4–18.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan SNR arus ($10\log_{10}$ vs $20\log_{10}$) ketika membandingkan batas deteksi antar-lembar data produsen.</p>
  </details>
  <details>
  <summary><h3>F. Ruang Lingkup, Standar Industri, dan Peta Jalan Bab</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara prinsip fisika lidar dengan standar keselamatan serta metrik kinerja industri [S-1][S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Metrik inti: jangkauan pada reflektansi $10\%$, resolusi sudut, presisi vs akurasi jarak, <em>frame rate</em>, konsumsi daya; referensi standar IEC 60825-1 dan terminologi topografi [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi (bias) didefinisikan sebagai $|\bar{R} - R_{\text{true}}|$, sedangkan presisi (keterulangan) adalah simpangan baku $\sigma_R$ pada pengukuran berulang target statis [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan spesifikasi target ($R$ pada $\rho = 10\%$, iluminasi latar $100\text{ klux}$); 2) Pilih rezim deteksi (dToF/iToF/FMCW); 3) Verifikasi batas Kelas 1 IEC 60825-1 sebelum menetapkan daya puncak/rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem lidar otomotif menetapkan jangkauan $200\text{ m}$ pada $\rho=10\%$, akurasi $\pm 3\text{ cm}$, presisi $1\sigma \le 2\text{ cm}$, serta emisi Kelas 1 IEC 60825-1:2014. Latihan: identifikasi tiga parameter optik yang harus ditukar (<em>trade-off</em>) untuk meningkatkan jangkauan dari $200\text{ m}$ ke $300\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat analisis biaya produksi massal atau strategi pasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengarahkan pembaca langsung ke fisika kanal atmosfer (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu lidar hanya dari angka jangkauan maksimum tanpa menyebut reflektansi target dan iluminasi matahari latar belakang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Propagasi Cahaya di Atmosfer, Aturan Beer–Lambert, dan Hamburan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pelemahan optik satu arah dan pergi-pulang akibat absorpsi molekuler, hamburan Rayleigh, hamburan Mie (kabut/hujan/debu), dan turbulensi indeks bias [S-1][S-2].</p>
  <details>
  <summary><h3>A. Hukum Beer–Lambert dan Koefisien Ekstingsi Atmosfer</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung transmisi atmosfer dua arah sebagai fungsi jarak dan koefisien ekstingsi total [S-2].</p>
  <h4>Poin bahasan</h4><p>Koefisien ekstingsi $\gamma(\lambda) = \alpha_a + \alpha_m + \beta_a + \beta_m$; transmisi satu arah $T_a = e^{-\gamma R}$ dan dua arah $T_a^2 = e^{-2\gamma R}$; konversi ke dB/km.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Beer–Lambert menyatakan $I(R) = I_0 \exp\!\left(-\int_0^R \gamma(r)\,dr\right)$. Untuk atmosfer homogen, rugi dua arah dalam desibel adalah $L_{\text{atm}} = 8{,}686\,\gamma R\text{ dB}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan komponen absorpsi ($\alpha$) dan hamburan ($\beta$); 2) Evaluasi $\gamma$ pada $\lambda$ kerja; 3) Hitung $T_a^2 = e^{-2\gamma R}$ atau $L_{\text{atm}}\text{ (dB)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\gamma = 0{,}5\text{ km}^{-1}$ dan $R = 200\text{ m}$, transmisi satu arah $T_a = 0{,}9048$ dan pergi-pulang $T_a^2 = 0{,}8187$ (rugi $0{,}87\text{ dB}$). Latihan: hitung rugi pergi-pulang pada $R = 1\text{ km}$ ketika kabut menaikkan $\gamma$ menjadi $5\text{ km}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan hamburan tunggal; hamburan jamak dalam kabut pekat dibahas pada Subbab 2.C.</p>
  <h4>Keterkaitan</h4><p>Menyuplai faktor $T_a^2$ ke persamaan jarak Bab 1.C–1.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transmisi satu arah $T_a$ alih-alih dua arah $T_a^2$ pada perhitungan anggaran tautan lidar.</p>
  </details>
  <details>
  <summary><h3>B. Jendela Transmisi Atmosfer pada 905 nm, 1064 nm, dan 1550 nm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pelemahan absorpsi gas ($\text{H}_2\text{O}$, $\text{CO}_2$, $\text{O}_2$) pada panjang gelombang lidar utama [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Pita serapan uap air dekat 940 nm dan 1380 nm; jendela bersih 905 nm, 1064 nm, dan 1550 nm; efek kelembapan relatif pada hari hujan/lembap tropis.</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisi spektral $T(\lambda) = \exp\!\left[-R\sum_i N_i \sigma_i(\lambda)\right]$, dengan $N_i$ kerapatan molekul gas ke-$i$ dan $\sigma_i(\lambda)$ penampang absorpsi spektral [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hindari garis serapan $\text{H}_2\text{O}$ kuat di sekitar $940\text{ nm}$ dan $1380\text{ nm}$; 2) Periksa stabilitas panjang gelombang laser dioda terhadap suhu ($d\lambda/dT \approx 0{,}3\text{ nm/K}$ pada $905\text{ nm}$); 3) Verifikasi rugi spektral pada suhu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran suhu $40\text{ K}$ menggeser laser $905\text{ nm}$ sebesar $\Delta\lambda \approx 12\text{ nm}$ ke $917\text{ nm}$, mendekati tepi pita serapan $\text{H}_2\text{O}$ sehingga transmisi menurun bila tidak dikompensasi filter/suhu. Latihan: jelaskan mengapa jendela $1550\text{ nm}$ relatif kebal terhadap pergeseran $d\lambda/dT$ dioda serupa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan radiatif baris demi baris (<em>line-by-line</em>) HITRAN penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan panjang gelombang pemancar di Bab 8 dan filter <em>bandpass</em> penerima di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih filter penerima terlalu sempit tanpa memperhitungkan pergeseran termal $\lambda$ dioda laser pemancar.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Rayleigh vs Mie, Kabut, Hujan, dan Jarak Pandang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketergantungan panjang gelombang hamburan Rayleigh ($\lambda^{-4}$) terhadap hamburan Mie (partikel aerosol, kabut, dan hujan) [S-2].</p>
  <h4>Poin bahasan</h4><p>Parameter ukuran Mie $x = 2\pi r/\lambda$; rumus empiris Kruse/Kim yang menghubungkan jarak pandang meteorologis $V$ dengan $\gamma(\lambda)$; efek <em>backscatter</em> palsu dari tetes air.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan Koschmieder pada $\lambda = 550\text{ nm}$ memberi $\gamma_{550} \approx 3{,}912/V$. Untuk hujan lebat (tetes $r \gg \lambda$), $\gamma$ hampir tak bergantung pada $\lambda$ (pendekatan geometris) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $x = 2\pi r/\lambda$; 2) Jika $x \ll 1$, gunakan Rayleigh ($\propto \lambda^{-4}$); 3) Jika $x \gtrsim 1$, gunakan model Mie atau Kruse $\gamma(\lambda) = \frac{3{,}912}{V}(\lambda/550\text{ nm})^{-q_K}$ dengan $q_K$ bergantung $V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kabut sedang $V = 1{,}0\text{ km}$, $\gamma_{550} = 3{,}912\text{ km}^{-1}$. Jika $q_K = 0{,}585\,V^{1/3} = 0{,}585$, maka pada $\lambda = 1550\text{ nm}$ diperoleh $\gamma_{1550} = 3{,}912 \times (1550/550)^{-0{,}585} \approx 2{,}13\text{ km}^{-1}$. Latihan: hitung $\gamma_{905}$ dengan $q_K$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Efek polarisasi hamburan jamak dalam awan tebal berada di luar cakupan lidar jarak permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kemunculan puncak palsu jarak dekat pada pemrosesan <em>full-waveform</em> (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $1550\text{ nm}$ selalu bebas kabut, padahal pada kabut padat ($V < 500\text{ m}$) nilai $q_K \to 0$ sehingga pelemahan di $905\text{ nm}$ dan $1550\text{ nm}$ hampir sama.</p>
  </details>
  <details>
  <summary><h3>D. Turbulensi Atmosfer, Sintilasi, dan Pergeseran Berkas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi dampak fluktuasi indeks bias atmosfer terhadap fluktuasi intensitas dan arah berkas pada jarak jauh [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Parameter struktur indeks bias $C_n^2$; varians Rytov $\sigma_R^2$; <em>beam wander</em> dan <em>beam spreading</em>; kondisi turbulensi lemah vs kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Varians log-amplitudo Rytov untuk gelombang bidang pada jarak $R$ dan bilangan gelombang $k = 2\pi/\lambda$ adalah $\sigma_R^2 = 1{,}23\,C_n^2\,k^{7/6}\,R^{11/6}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi $C_n^2$ ($10^{-16}\text{ m}^{-2/3}$ lemah hingga $10^{-13}\text{ m}^{-2/3}$ kuat dekat aspal panas); 2) Hitung $\sigma_R^2$; 3) Terapkan perataan apertur (<em>aperture averaging</em>) bila $D > \sqrt{\lambda R}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda = 1550\text{ nm}$ ($k = 4{,}05\times 10^6\text{ m}^{-1}$), $C_n^2 = 10^{-14}\text{ m}^{-2/3}$, dan $R = 1\text{ km}$, $\sigma_R^2 = 1{,}23\times 10^{-14}\times (4{,}05\times 10^6)^{7/6}\times (10^3)^{11/6} \approx 0{,}199$. Latihan: bandingkan nilai $\sigma_R^2$ pada $\lambda = 905\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi optik adaptif astronomi.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber ketidakpastian daya terima pada kalibrasi radiometrik jarak jauh (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>scintillation</em> pada lidar pemetaan jarak jauh di atas permukaan berpanas tinggi saat tengah hari.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Balik Latar Belakang dan Iluminasi Matahari</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya latar belakang matahari yang masuk ke bidang pandang penerima pada siang hari [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Iradiansi spektral matahari $E_\lambda$ ($\text{W m}^{-2}\text{ nm}^{-1}$); lebar pita filter optik $\Delta\lambda_f$; sudut ruang pandang penerima $\Omega_{\text{rx}}$; perbandingan radiansi $905\text{ nm}$ vs $1550\text{ nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya latar belakang dari target Lambertian penuh di bawah iradiansi matahari $E_\lambda$ adalah $P_{\text{bg}} = \frac{\rho}{\pi} E_\lambda \Delta\lambda_f \cdot \frac{\pi \theta_{\text{fov}}^2}{4} \cdot \frac{A_r}{1} \eta_{\text{rx}} T_a = \frac{1}{4}\rho E_\lambda \Delta\lambda_f \theta_{\text{fov}}^2 A_r \eta_{\text{rx}} T_a$ (untuk $\theta_{\text{fov}}$ penuh) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil nilai $E_\lambda$ dari spektrum AM1.5 ($E_{905} \approx 0{,}85$, $E_{1550} \approx 0{,}25\text{ W m}^{-2}\text{ nm}^{-1}$); 2) Kalikan $\Delta\lambda_f$, $A_r$, dan sudut ruang $\Omega_{\text{rx}}$; 3) Bandingkan dengan $P_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda=905\text{ nm}$, $\rho=0{,}5$, $E_\lambda=0{,}85\text{ W m}^{-2}\text{ nm}^{-1}$, $\Delta\lambda_f=10\text{ nm}$, $\theta_{\text{fov}}=1\text{ mrad}$, $D=0{,}05\text{ m}$, dan $\eta_{\text{rx}}T_a=0{,}6$, diperoleh $P_{\text{bg}} = 1{,}252\text{ nW}$. Latihan: hitung pengurangan $P_{\text{bg}}$ bila beralih ke $\lambda=1550\text{ nm}$ ($E_\lambda=0{,}25\text{ W m}^{-2}\text{ nm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan hamburan sinar matahari langsung tidak masuk langsung ke sumbu optik penerima.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan filter spektral sempit (Bab 12) dan supresi latar belakang SPAD (Bab 14–15).</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya latar matahari dengan iradiansi total terintegrasi (1000 W/m²) tanpa mengalikan lebar pita filter penerima.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Interaksi Berkas dengan Target, BRDF, dan Derau Bintik (Speckle)</h2></summary>
<p><strong>Catatan:</strong> Memodelkan bagaimana sifat permukaan target nyata — difus, mengilap, retroreflektif, dan miring — memengaruhi daya pantul, bentuk pulsa, serta derau bintik koheren [S-1][S-2].</p>
  <details>
  <summary><h3>A. Fungsi Distribusi Reflektansi Bireksional (BRDF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan BRDF untuk memodelkan pantulan sudut-bergantung dari material nyata di luar asumsi Lambertian [S-2].</p>
  <h4>Poin bahasan</h4><p>Definisi $f_r(\theta_i, \phi_i; \theta_r, \phi_r)$ dalam $\text{sr}^{-1}$; kasus khusus monostatik ($\theta_i=\theta_r$); hubungan $f_r = \rho/\pi$ untuk permukaan Lambertian ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>BRDF didefinisikan sebagai rasio radiansi pantul terhadap iradiansi datang: $f_r = dL_r / dE_i$ ($\text{sr}^{-1}$). Untuk monostatik Lambertian, $f_r = \rho/\pi$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur atau ambil kurva $f_r(\theta)$ material target; 2) Ganti faktor $\rho/\pi$ dalam persamaan jarak Bab 1.C dengan $f_r(\theta_i)$; 3) Perhatikan penguatan <em>opposition effect</em> (pantul balik) pada sudut fase nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aspal basah pada sudut datang miring $\theta_i = 60^\circ$ memiliki $f_r$ monostatik jauh lebih kecil daripada $\rho/\pi$ karena energi terpantul spekular menjauhi penerima. Untuk target Lambertian $\rho=0{,}10$, $f_r = 0{,}10/\pi = 0{,}0318\text{ sr}^{-1}$. Latihan: hitung rasio daya pantul target $\rho=0{,}80$ pada $\theta_i = 60^\circ$ terhadap $\theta_i = 0^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model rendering grafis komputer PBR di luar kepentingan radiometri lidar.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada kalibrasi intensitas awan titik di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai intensitas lidar langsung sama dengan reflektansi target tanpa mengoreksi sudut datang $\cos\theta_i$.</p>
  </details>
  <details>
  <summary><h3>B. Pantulan Spekular, Retroreflektor, dan Saturasi Penerima</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak rambu lalu lintas retroreflektif dan permukaan kaca terhadap rentang dinamis penerima lidar [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan Lambertian vs retroreflektor sudut kubus; efek <em>blooming</em> dan kesalahan jarak (<em>walk error</em>) saat detektor saturasi; strategi rentang dinamis lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Retroreflektor memusatkan daya pantul ke sudut ruang sempit $\Omega_{\text{rr}} \ll \pi$, sehingga penguatan efektif terhadap permukaan Lambertian adalah $G_{\text{rr}} \approx \pi / \Omega_{\text{rr}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi $P_r$ puncak dari retroreflektor ($G_{\text{rr}} \sim 10^2$–$10^4$); 2) Bandingkan dengan ambang saturasi APD/TIA; 3) Terapkan peredam dinamis, gerbang penguatan, atau koreksi <em>walk error</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target rambu jalan retroreflektif ($G_{\text{rr}} = 500$) pada $R=50\text{ m}$ menghasilkan daya pantul setara target $\rho=1{,}0$ pada jarak $50/\sqrt{500} = 2{,}24\text{ m}$, jauh melampaui rentang linear detektor APD biasa. Latihan: hitung rentang dinamis optik (dalam dB) antara target $\rho=0{,}05$ di $200\text{ m}$ dan retroreflektor $G_{\text{rr}}=500$ di $10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain rangkaian penguat logaritmik dibahas dalam Bidang 04 (Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan distorsi bentuk pulsa pada Bab 4 dan saturasi APD/SPAD pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi ambang deteksi hanya dengan target putih laboratorium lalu terkejut ketika rambu lalu lintas memicu titik hantu.</p>
  </details>
  <details>
  <summary><h3>C. Pelebaran Pulsa akibat Kemiringan Target dan Kekasaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pelebaran waktu pulsa pantul ketika berkas mengenai bidang miring atau kanopi bertekstur [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Jejak berkas $d_b = R\theta_{\text{div}}$; pelebaran geometris $\Delta t_{\text{slope}}$; konvolusi lebar pulsa sistem; batas resolusi pemisahan dua permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang datar miring bersudut $\theta_i$ terhadap sumbu berkas berdiameter $d_b$ melebarkan pulsa sebesar $\Delta t_{\text{slope}} = \frac{2 d_b \tan\theta_i}{c}$ (untuk FWHM kira-kira $0{,}85\Delta t_{\text{slope}}$) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $d_b = R\theta_{\text{div}}$; 2) Hitung $\Delta t_{\text{slope}}$; 3) Gabungkan secara kuadratik dengan lebar pulsa laser $\tau_p$ dan respons detektor $\tau_d$: $\tau_{\text{eff}} = \sqrt{\tau_p^2 + \tau_d^2 + \tau_{\text{slope}}^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R=100\text{ m}$, $\theta_{\text{div}}=2\text{ mrad}$ ($d_b=0{,}20\text{ m}$), $\theta_i=60^\circ$, pelebaran $\Delta t_{\text{slope}} = 2(0{,}20)\tan 60^\circ / c = 2{,}31\text{ ns}$ (setara $0{,}35\text{ m}$ rentang dalam satu pulsa). Latihan: hitung $\tau_{\text{eff}}$ bila $\tau_p=3{,}0\text{ ns}$ dan $\tau_d=1{,}0\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan permukaan datar tanpa oklusi parsial.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan dekonvolusi <em>full-waveform</em> pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan lebar pulsa terima selalu sama dengan lebar pulsa pancar sehingga titik tepi bangunan tampak tergeser.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Derau Bintik (Speckle) pada Lidar Koheren dan Langsung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis statistik kontras bintik optik dan jumlah sel bintik $M$ yang diratakan oleh apertur penerima [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Ukuran sel bintik $\lambda R / d_b$; parameter jumlah sel bintik $M$; distribusi eksponensial negatif ($M=1$) vs Gamma ($M>1$); perbedaan dampak pada deteksi koheren vs langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permukaan kasar ($h_{\text{rms}} > \lambda/4$), interferensi acak menghasilkan $M \approx \left(1 + \frac{A_r}{A_{\text{coh}}}\right)$ sel bintik independen dengan deviasi relatif intensitas $\sigma_I/\bar{I} = 1/\sqrt{M}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ukuran sel bintik di bidang penerima $d_s \approx \lambda R/d_b$; 2) Hitung $M \approx (D/d_s)^2$ untuk $D > d_s$; 3) Evaluasi fluktuasi SNR akibat <em>speckle</em> pada deteksi koheren ($M=1$ efektif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda=1550\text{ nm}$, $R=100\text{ m}$, dan $d_b=0{,}10\text{ m}$, ukuran sel bintik $d_s = 1{,}55\text{ mm}$. Untuk apertur deteksi langsung $D=31\text{ mm}$, $M \approx (31/1{,}55)^2 = 400$ sehingga fluktuasi hanya $1/\sqrt{400} = 5\%$. Pada deteksi koheren, $M=1$ sehingga fluktuasi mencapai $100\%$. Latihan: hitung $d_s$ pada $R = 500\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik <em>speckle imaging</em> atau holografi digital.</p>
  <h4>Keterkaitan</h4><p>Menjadi kendala utama pada fluktuasi amplitudo sinyal <em>beat</em> FMCW (Bab 6 dan Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan perataan apertur besar untuk mengurangi <em>speckle</em> pada penerima koheren heterodin padahal mode optik tunggal selalu memiliki $M=1$.</p>
  </details>
  <details>
  <summary><h3>E. Efek Refleksi Jamak dan Transparansi Parsial (Kaca dan Daun)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bagaimana media semi-transparan menghasilkan pantulan ganda yang harus dipisahkan dalam pemrosesan jarak [S-3].</p>
  <h4>Poin bahasan</h4><p>Pantulan permukaan pertama dan terakhir (<em>first/last return</em>); transmisi melalui dedaunan dan kaca; strategi pencatatan <em>multi-echo</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua lapisan berjarak $\Delta R$ yang terpisah melebihi batas Rayleigh waktu ($\Delta t = 2\Delta R/c > \tau_{\text{eff}}$), daya pantul merupakan superposisi $P_r(t) = P_1 s(t - t_1) + P_2 s(t - t_2)$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jarak pisah minimum $\Delta R_{\min} = c\tau_{\text{eff}}/2$; 2) Terapkan klasifikasi <em>first return</em> untuk puncak kanopi dan <em>last return</em> untuk permukaan tanah; 3) Catat hingga 3–5 <em>echo</em> per pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lidar topografi berlebar pulsa efektif $\tau_{\text{eff}} = 4{,}0\text{ ns}$ memiliki jarak pisah minimum dua lapisan $\Delta R_{\min} = c(4{,}0\times 10^{-9})/2 = 0{,}60\text{ m}$. Latihan: hitung lebar pulsa maksimum yang diperlukan untuk memisahkan lapisan kaca depan dan dasbor sejauh $0{,}30\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan berbasis model matematis <em>full-waveform</em> dibahas rinci di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika target (Bab 3) dengan arsitektur pemrosesan pulsa (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membuang semua pantulan sekunder pada aplikasi kehutanan sehingga kontur tanah di bawah kanopi tidak terpetakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengukuran Waktu Tempuh Langsung (Direct Time-of-Flight, dToF)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prinsip fisika, batas presisi Cramér–Rao, kesalahan pergeseran waktu (<em>walk error</em>), dan arsitektur diskriminasi waktu pada sistem lidar berbasis pulsa [S-1][S-5].</p>
  <details>
  <summary><h3>A. Prinsip Pulsa Tunggal dan Batas Resolusi Jarak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara lebar pulsa, lebar pita penerima, resolusi dua target, dan presisi jarak satu target [S-1].</p>
  <h4>Poin bahasan</h4><p>Lebar pulsa FWHM $\tau_p$; lebar pita penerima optimal ($B \approx 0{,}44/\tau_p$ untuk pulsa Gaussian); presisi jarak $\sigma_R$ vs resolusi dua target $\Delta R$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi dua target ditentukan oleh lebar pulsa ($\Delta R \approx c\tau_p/2$), sedangkan presisi penentuan posisi satu target meningkat dengan $\text{SNR}$: $\sigma_R \approx \frac{c\tau_p}{2\,\text{SNR}_{\text{arus}}}$ (untuk pulsa Gaussian teroptimalisasi) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $\tau_p$; 2) Pilih lebar pita penguat sesuai $B \approx 0{,}44/\tau_p$; 3) Hitung $\Delta R$ dan $\sigma_R$ pada SNR minimum yang ditargetkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa Gaussian $\tau_p = 3{,}0\text{ ns}$ membutuhkan $B \approx 147\text{ MHz}$, memberi $\Delta R \approx 0{,}45\text{ m}$, namun pada $\text{SNR}_{\text{arus}} = 20$ presisi satu target mencapai $\sigma_R \approx 2{,}25\text{ cm}$. Latihan: hitung $\sigma_R$ bila $\tau_p$ dipadatkan menjadi $1{,}0\text{ ns}$ pada SNR yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup domain analog sebelum kuantisasi TDC (dibahas di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.B dan 3.C dengan desain sumber laser pulsa (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi dua target ($\Delta R$) dengan presisi jarak satu target ($\sigma_R$).</p>
  </details>
  <details>
  <summary><h3>B. Batas Bawah Cramér–Rao untuk Estimasi Waktu Tempuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas teoretis terbaik presisi pengukuran waktu tempuh terhadap derau aditif [S-1].</p>
  <h4>Poin bahasan</h4><p>Informasi Fisher untuk sinyal waktu; bentuk pulsa Gaussian dan pulsa persegi; peran lebar pita RMS efektif $\beta_{\text{rms}}$; perbandingan terhadap estimator ambang tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah Cramér–Rao (CRLB) bagi ketidakpastian waktu pada derau putih aditif adalah $\sigma_\tau \ge \frac{1}{\beta_{\text{rms}}\,\text{SNR}_{\text{arus}}}$, dengan $\beta_{\text{rms}}$ lebar pita efektif sinyal [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung integral energi turunan pulsa $\beta_{\text{rms}}^2 = \frac{\int (2\pi f)^2 |S(f)|^2\,df}{\int |S(f)|^2\,df}$; 2) Substitusi $\text{SNR}_{\text{arus}}$; 3) Konversi ke $\sigma_R = c\sigma_\tau/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pulsa Gaussian $\tau_p = 2{,}0\text{ ns}$ ($\sigma_t = 0{,}849\text{ ns}$), $\beta_{\text{rms}} = 1/(\sqrt{2}\sigma_t) = 0{,}83\text{ Grad/s}$. Pada $\text{SNR}_{\text{arus}} = 10$, $\sigma_\tau \ge 120{,}1\text{ ps}$ atau $\sigma_R \ge 1{,}80\text{ cm}$. Latihan: bandingkan CRLB jika $\text{SNR}_{\text{arus}}$ turun menjadi $5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bias sistematis akibat <em>walk error</em> atau saturasi (Subbab 4.C).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur performa estimator di Bab 15 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Berharap algoritma pemrosesan digital canggih dapat melampaui CRLB tanpa menambah energi foton atau lebar pita.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Pergeseran Amplitudo (Range Walk Error) dan Kompensasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bias jarak akibat variasi amplitudo pantulan pada detektor ambang tetap dan cara memitigasinya [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Diskriminator ambang tetap (LED); pergeseran waktu picu $\Delta t_{\text{walk}}$ saat amplitudo berubah; <em>Constant Fraction Discriminator</em> (CFD); koreksi kurva kalibrasi berbasis lebar pulsa (<em>time-over-threshold</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tepi naik linear berdurasi $t_r$ dan ambang $V_{\text{th}}$, pergeseran waktu antara pulsa beramplitudo $V_1$ dan $V_2$ adalah $\Delta t_{\text{walk}} = t_r V_{\text{th}}\left(\frac{1}{V_1} - \frac{1}{V_2}\right)$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur waktu naik $t_r$ dan rentang amplitudo pantul $V_{\min}$–$V_{\max}$; 2) Hitung $\Delta R_{\text{walk}} = c\Delta t_{\text{walk}}/2$; 3) Terapkan CFD atau tabel kalibrasi <em>pulse-width vs walk</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $t_r = 2{,}0\text{ ns}$, $V_{\text{th}} = 0{,}2\text{ V}$, $V_1 = 0{,}4\text{ V}$, dan $V_2 = 4{,}0\text{ V}$, maka $\Delta t_{\text{walk}} = 2{,}0(0{,}2)(2{,}5 - 0{,}25) = 0{,}90\text{ ns}$, menghasilkan bias jarak $13{,}5\text{ cm}$. Latihan: hitung ulang bias jika memakai CFD ideal dengan fraksi $f = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bentuk pulsa tetap konstan terhadap jarak; pelebaran akibat kemiringan target dibahas pada Bab 3.C.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kalibrasi radiometrik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil kalibrasi satu target putih bebas bias ketika sistem mengukur target hitam dan retroreflektor secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Multi-Pulse Integration, Pengkodean Pulsa, dan Mitigasi Crosstalk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang teknik integrasi beberapa pulsa dan pengkodean waktu untuk menaikkan SNR dan mencegah interferensi antar-lidar [S-1].</p>
  <h4>Poin bahasan</h4><p>Integrasi koheren vs tak koheren ($\sqrt{N}$); <em>pulse-pair</em> berkode acak; deteksi <em>matched filter</em>; mitigasi <em>crosstalk</em> antar-kendaraan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N$ pulsa independen pada deteksi langsung berderau putih, penjumlahan sinyal menaikkan $\text{SNR}_{\text{arus}}$ sebesar $\sqrt{N}$ (atau $\frac{1}{2}10\log_{10} N = 5\log_{10}N\text{ dB}$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan anggaran waktu pengukuran $T_{\text{meas}}$; 2) Hitung $N = T_{\text{meas}} f_r$; 3) Acak selang waktu antar-pulsa (<em>jittering</em>) untuk mengubah sinyal lidar pengganggu menjadi derau latar tersebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengintegrasikan $N = 100$ pulsa meningkatkan $\text{SNR}_{\text{arus}}$ sebesar $\sqrt{100} = 10\times$ ($10\text{ dB}$ untuk amplitudo atau $20\text{ dB}$ pada daya listrik setelah perataan koheren). Latihan: berapa banyak pulsa yang diperlukan untuk meningkatkan jangkauan sebesar $2\times$ pada target terluas (rugi $4\times$ daya terima)?</p>
  <h4>Batas Cakupan</h4><p>Gerakan target cepat selama jendela integrasi membatasi nilai maksimum $N$.</p>
  <h4>Keterkaitan</h4><p>Diperdalam oleh metode histogram foton pada SPAD (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PRF tetap tanpa pengkodean pada armada lidar padat sehingga muncul titik hantu akibat pulsa tetangga.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Pembacaan Sinyal dToF dan Trade-Off Sumber vs Penerima</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur dToF berdaya puncak tinggi–PRF rendah melawan berdaya puncak rendah–PRF tinggi (<em>micro-pulse</em>) [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Energi per pulsa $E_p = P_{\text{avg}}/f_r$; kompromi daya puncak terhadap batas keselamatan mata dan saturasi; kompatibilitas APD vs SPAD.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rata-rata tetap $P_{\text{avg}} = E_p f_r$ memungkinkan dua rezim: (a) <em>single-shot</em> ($E_p$ besar, $f_r$ rendah, APD linear); (b) <em>photon-counting</em> ($E_p$ kecil, $f_r$ tinggi, SPAD) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $P_{\text{avg}}$ di bawah batas Kelas 1; 2) Pilih $f_r$ sesuai $R_{\text{amb}}$ yang diinginkan; 3) Tentukan $E_p = P_{\text{avg}}/f_r$ dan cek kesesuaian detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P_{\text{avg}} = 10\text{ mW}$, rezim 1 ($f_r = 10\text{ kHz}$) memberi $E_p = 1{,}0\,\mu\text{J}$ ($333\text{ W}$ puncak untuk pulsa $3\text{ ns}$), sedangkan rezim 2 ($f_r = 1\text{ MHz}$) memberi $E_p = 10\text{ nJ}$ ($3{,}3\text{ W}$ puncak). Latihan: hitung $R_{\text{amb}}$ untuk kedua rezim tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan detail keselamatan mata Kelas 1 dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke dToF tak langsung (Bab 5) dan desain pemancar (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $f_r$ tanpa menurunkan $E_p$ sehingga melanggar batas paparan mata termal rata-rata IEC 60825-1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengukuran Waktu Tempuh Tak Langsung (Indirect ToF, iToF) dan AMCW</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik pengukuran jarak berbasis pergeseran fasa modulasi amplitudo gelombang kontinu (AMCW/iToF), batas ambiguitas fasa, frekuensi ganda, serta efek <em>multipath</em> [S-1][S-2].</p>
  <details>
  <summary><h3>A. Prinsip Modulasi Amplitudo (AMCW) dan Ekstraksi Fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan jarak dari pergeseran fasa $\Delta\phi$ antara gelombang sinus termodulasi pancar dan terima [S-1].</p>
  <h4>Poin bahasan</h4><p>Sinyal pancar $1 + m\cos(2\pi f_m t)$; korelasi silang 4-tap ($0^\circ, 90^\circ, 180^\circ, 270^\circ$); rumus $\Delta\phi = \text{atan2}(Q_3 - Q_1, Q_0 - Q_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa sebanding dengan jarak: $\Delta\phi = 2\pi f_m \tau = \frac{4\pi f_m R}{c}$, sehingga $R = \frac{c\,\Delta\phi}{4\pi f_m}$ dengan jarak tak ambigu $R_{\text{amb}} = \frac{c}{2f_m}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sampel empat fasa kuadratur $Q_0, Q_1, Q_2, Q_3$; 2) Hitung $\Delta\phi = \text{atan2}(Q_3 - Q_1, Q_0 - Q_2)$ untuk menolak offset DC ambien; 3) Konversi ke $R$ dalam $[0, R_{\text{amb}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f_m = 20\text{ MHz}$, $R_{\text{amb}} = 7{,}49\text{ m}$. Bila terukur $(Q_0,Q_1,Q_2,Q_3) = (900, 600, 500, 800)$, maka $\Delta\phi = \text{atan2}(200, 400) = 0{,}4636\text{ rad}$, sehingga $R = 0{,}553\text{ m}$. Latihan: hitung $R$ pada $f_m = 50\text{ MHz}$ bila $\Delta\phi = \pi/2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prinsip optik–matematis; arsitektur piksel CMOS iToF elektronik dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dToF (Bab 4) sebagai pembanding sebelum memasuki modulasi frekuensi koheren FMCW (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korelasi 2-tap saja sehingga cahaya ambien DC langsung menggeser nilai jarak.</p>
  </details>
  <details>
  <summary><h3>B. Ambiguitas Fasa dan Teknik Modulasi Frekuensi Ganda</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan batas ambiguitas $R_{\text{amb}}$ melalui dua frekuensi modulasi $f_1, f_2$ yang saling prima [S-1].</p>
  <h4>Poin bahasan</h4><p>Pembungkusan fasa modulo $2\pi$; frekuensi ketukan sintetis $f_{\text{eq}} = |f_2 - f_1|$; perluasan rentang tak ambigu; perambatan derau saat <em>unwrapping</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua frekuensi $f_1, f_2$ menghasilkan jarak tak ambigu gabungan $R_{\text{amb,eq}} = \frac{c}{2|f_2 - f_1|}$ (atau KPK periode bila rasio bulat), sementara presisi tetap mengikuti frekuensi tinggi [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur $\Delta\phi_1$ dan $\Delta\phi_2$; 2) Hitung kandidat jarak $R_1 + k_1 R_{\text{amb},1}$ dan $R_2 + k_2 R_{\text{amb},2}$; 3) Pilih pasangan bilangan bulat $(k_1, k_2)$ dengan selisih jarak terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi $f_1 = 80\text{ MHz}$ ($R_{\text{amb},1} = 1{,}87\text{ m}$) dan $f_2 = 100\text{ MHz}$ ($R_{\text{amb},2} = 1{,}50\text{ m}$) menghasilkan $f_{\text{eq}} = 20\text{ MHz}$ atau $R_{\text{amb,eq}} = 7{,}49\text{ m}$. Latihan: hitung $R_{\text{amb,eq}}$ untuk pasangan $f_1 = 75\text{ MHz}$ dan $f_2 = 90\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Derau besar dapat menyebabkan salah lompatan orde $k$ (<em>phase wrapping error</em>).</p>
  <h4>Keterkaitan</h4><p>Analog dengan ambiguitas multi-PRF pada dToF (Bab 4.D).</p>
  <h4>Kesalahan umum</h4><p>Memilih $f_1$ dan $f_2$ terlalu dekat sehingga derau fasa kecil melompatkan orde $k$ sejauh beberapa meter.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian Jarak dan Peran Kontras Demodulasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan simpangan baku jarak iToF terhadap jumlah elektron sinyal $N_s$, latar belakang $N_b$, dan kontras demodulasi $c_d$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Kedalaman modulasi sumber $m$; kontras demodulasi piksel $c_d$; jumlah elektron foto per <em>tap</em>; perbandingan iToF vs dToF pada latar belakang terang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk korelasi 4-tap pada kondisi derau <em>shot</em> dominan, $\sigma_R \approx \frac{c}{4\pi f_m} \cdot \frac{\sqrt{N_s + 2N_b}}{\sqrt{2}\,c_d m N_s}$ (faktor pendekatan standar sinyal sinus) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur kontras demodulasi $c_d$ (tipikal $0{,}4$–$0{,}8$); 2) Hitung $N_s$ dan $N_b$ selama waktu integrasi; 3) Evaluasi $\sigma_R$ dan bandingkan terhadap target presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $f_m = 20\text{ MHz}$, $c_d = 0{,}7$, $m = 0{,}9$, $N_s = 10^4$, dan $N_b = 5\times 10^3$, diperoleh $\sigma_R = 1{,}89\text{ cm}$. Latihan: hitung ulang $\sigma_R$ jika $N_b$ melonjak menjadi $10^5$ di bawah sinar matahari terik.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan derau baca (<em>read noise</em>) dan non-linearitas ADC.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan iToF di luar ruangan dibanding dToF SPAD (Bab 14) dan FMCW (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan iToF berintegrasi panjang di luar ruangan tanpa filter <em>bandpass</em> sempit sehingga sumur potensial piksel jenuh oleh matahari.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi Lintasan Jamak (Multipath) pada iToF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kesalahan jarak akibat penjumlahan vektor fasor dari pantulan langsung dan pantulan dinding/sudut [S-1].</p>
  <h4>Poin bahasan</h4><p>Representasi fasor sinyal pantul; bias jarak pada sudut ruangan cekung (<em>flying pixels</em>); teknik mitigasi berbasis frekuensi jamak.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pantulan menghasilkan fasor total $A e^{j\phi_{\text{eff}}} = A_1 e^{j\phi_1} + A_2 e^{j\phi_2}$. Bias selalu mengarah ke jarak lebih jauh apabila pantulan sekunder menempuh lintasan lebih panjang [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan komponen riil dan imajiner kedua fasor; 2) Hitung $\phi_{\text{eff}} = \text{atan2}(A_1\sin\phi_1 + A_2\sin\phi_2, A_1\cos\phi_1 + A_2\cos\phi_2)$; 3) Bandingkan dengan $\phi_1$ untuk menentukan galat jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target utama $A_1 = 1{,}0$ di $R_1 = 2{,}0\text{ m}$ ($\phi_1 = 96^\circ$ pada $f_m = 20\text{ MHz}$) bercampur pantulan lantai $A_2 = 0{,}3$ di $R_2 = 3{,}5\text{ m}$ ($\phi_2 = 168^\circ$). Fasor total memiliki sudut $\phi_{\text{eff}} = 110{,}6^\circ$ atau $R_{\text{eff}} = 2{,}30\text{ m}$ (bias $+30{,}3\text{ cm}$). Latihan: mengapa dToF pulsa pendek lebih mudah memisahkan kedua pantulan ini?</p>
  <h4>Batas Cakupan</h4><p>Pemulihan <em>sparse multipath</em> berbasis <em>compressed sensing</em> berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa iToF dominan di jarak pendek dalam ruangan sementara dToF/FMCW dominan di luar ruangan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan iToF satu frekuensi untuk memetakan sudut ruangan mengilap lalu menganggap tonjolan lengkung di sudut sebagai geometri nyata.</p>
  </details>
  <details>
  <summary><h3>E. Artefak Gerakan (Motion Blur) dan Distorsi Harmonik Modulasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak pergerakan target di antara empat sampel fasa dan harmonik sinyal persegi terhadap akurasi jarak [S-1].</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa antar-bingkai saat objek bergerak; kompensasi pembacaan simultan; efek harmonik ganjil pada gelombang persegi (galat siklik / <em>wiggling error</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang persegi mengandung harmonik ke-$3, 5, \dots$ yang terlipat dalam korelasi 4-tap membentuk galat siklik periodik $\Delta R_{\text{wig}}(R)$ sepanjang $R_{\text{amb}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Karakterisasi <em>wiggling error</em> memakai rel linier terkalibrasi; 2) Pasang koreksi LUT atau model Fourier orde rendah; 3) Kurangi waktu jeda antar-kuadran untuk menekan artefak gerakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergerakan target sejauh $2\text{ cm}$ selama akuisisi empat bingkai berurutan menghasilkan selisih intensitas palsu yang dapat menimbulkan bias lebih dari $10\text{ cm}$ di tepi objek bergerak. Latihan: sebutkan dua cara menekan <em>wiggling error</em> tanpa mengganti sensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain filter rekonstruksi video 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pengukuran jarak tak koheren dan membuka bahasan lidar koheren FMCW di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>wiggling error</em> pada kamera iToF ketika mengukur kedalaman dinding datar dengan toleransi sentimeter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Lidar Koheren Modulasi Frekuensi (FMCW): Prinsip Chirp dan Sinyal Beat</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme heterodin optik FMCW, hubungan linier antara frekuensi ketukan (<em>beat</em>) dan jarak, resolusi jarak Fourier, serta dampak lebar garis laser [S-1][S-7].</p>
  <details>
  <summary><h3>A. Mekanisme Interferensi Heterodin Optik dan Sinyal Beat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan frekuensi <em>beat</em> $f_b$ dari pencampuran berkas osilator lokal (LO) dan berkas pantul ter-<em>chirp</em> [S-1].</p>
  <h4>Poin bahasan</h4><p>Sapu frekuensi linier $f(t) = f_0 + \gamma_c t$ dengan $\gamma_c = B/T_c$; tunda pergi-pulang $\tau = 2R/c$; pencampuran kuadratik di fotodioda; kekebalan terhadap cahaya matahari ambien.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan laju <em>chirp</em> $\gamma_c = B/T_c$, frekuensi <em>beat</em> adalah $f_b = \gamma_c \tau = \frac{2B}{cT_c} R$, dan batas resolusi jarak Rayleigh adalah $\Delta R = \frac{c}{2B}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih lebar pita sapuan $B$ dari target $\Delta R = c/(2B)$; 2) Tentukan waktu sapu $T_c$ agar $f_b$ maksimum masih di bawah frekuensi Nyquist ADC; 3) Lakukan FFT dengan jendela Hann untuk mengekstrak puncak $f_b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $B = 1{,}5\text{ GHz}$ dan $T_c = 10\,\mu\text{s}$ ($\gamma_c = 1{,}5\times 10^{14}\text{ Hz/s}$), resolusi jarak $\Delta R = 10{,}0\text{ cm}$. Target di $R = 100\text{ m}$ menghasilkan $f_b = 100{,}1\text{ MHz}$. Latihan: hitung $f_b$ pada $R = 250\text{ m}$ dan tentukan laju sampling Nyquist minimum.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas target diam; pergeseran Doppler akibat gerak target diuraikan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan teknik jarak dari Bab 4–5 menuju sumber laser ter-<em>chirp</em> (Bab 9) dan detektor seimbang (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi jarak FMCW ditentukan oleh lebar pita ADC, padahal resolusi sejati hanya ditentukan oleh lebar pita sapuan optik $B$.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Waktu Sapu, Lebar Pita, dan Jarak Maksimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kompromi antara kecepatan pengukuran titik, jangkauan maksimum, dan lebar pita elektronik penerima [S-1].</p>
  <h4>Poin bahasan</h4><p>Pengaruh rasio $\tau/T_c$ terhadap jendela tumpang tindih sinyal; <em>duty cycle</em> <em>chirp</em>; batas ADC untuk jangkauan $R_{\max}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tumpang tindih sinyal berkurang menjadi $1 - \tau/T_c$; secara praktis dibutuhkan $T_c \gg \tau_{\max} = 2R_{\max}/c$ (umumnya $T_c \ge 5\tau_{\max}$) agar efisiensi energi terjaga [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\tau_{\max} = 2R_{\max}/c$; 2) Pilih $T_c \ge 5\tau_{\max}$; 3) Evaluasi $f_{b,\max} = 2BR_{\max}/(cT_c)$ dan pastikan sesuai lebar pita TIA/ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R_{\max} = 300\text{ m}$, $\tau_{\max} = 2{,}0\,\mu\text{s}$, sehingga dipilih $T_c = 10\,\mu\text{s}$. Dengan $B = 1{,}5\text{ GHz}$, frekuensi ketukan maksimum $f_{b,\max} = 300{,}2\text{ MHz}$. Latihan: jika $T_c$ dinaikkan ke $20\,\mu\text{s}$, berapa turunnya $f_{b,\max}$ dan berapa penurunan <em>point rate</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi paralel multi-kanal WDM.</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi bandwidth penguat seimbang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih $T_c$ lebih pendek dari $\tau_{\max}$ sehingga pulsa pantul tiba saat pemancar sudah melompat ke sapuan berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Panjang Koherensi Laser dan Derau Fasa pada FMCW</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis degradasi kontras sinyal <em>beat</em> ketika jarak target mendekati atau melampaui panjang koherensi laser [S-1][S-7].</p>
  <h4>Poin bahasan</h4><p>Lebar garis Lorentzian $\Delta\nu$; waktu koherensi $\tau_c = 1/(\pi\Delta\nu)$; panjang koherensi $L_c = c\tau_c$; batas daya puncak sinyal <em>beat</em> dan lantai derau fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum daya sinyal <em>beat</em> untuk sumber berlebar garis $\Delta\nu$ mengalami peredaman koheren sebesar $\exp(-\tau/\tau_c) = \exp(-2\pi\Delta\nu R/c)$ disertai pelebaran puncak menjadi lantai derau [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $L_c = c/(\pi\Delta\nu)$; 2) Pastikan $2R_{\max} \ll L_c$ (umumnya $2R_{\max} \le 0{,}2\,L_c$); 3) Verifikasi persyaratan lebar garis laser untuk jangkauan target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser berlebar garis $\Delta\nu = 100\text{ kHz}$ memiliki waktu koherensi $\tau_c = 3{,}18\,\mu\text{s}$ dan panjang koherensi $L_c = 954\text{ m}$ (jangkauan satu arah efektif $R \ll 477\text{ m}$). Latihan: hitung lebar garis maksimum agar $2R_{\max} = 0{,}2\,L_c$ pada $R_{\max} = 250\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik penguncian frekuensi dan linearisasi <em>chirp</em> dijelaskan pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas fundamental FMCW dengan pemilihan laser di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dioda laser multimode atau DFB murah berlebar garis beberapa MHz untuk lidar FMCW jarak $200\text{ m}$.</p>
  </details>
  <details>
  <summary><h3>D. Kekebalan terhadap Cahaya Matahari dan Interferensi Antar-Lidar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan fisis deteksi koheren terhadap iluminasi latar ambien dan <em>crosstalk</em> lidar lain [S-1][S-7].</p>
  <h4>Poin bahasan</h4><p>Penyaringan spasial mode serat/pandu gelombang tunggal; penyaringan frekuensi dalam domain RF; ketidakcocokan polarisasi dan laju <em>chirp</em> lidar pengganggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal matahari tak koheren memiliki daya per mode frekuensi RF yang sangat kecil dalam lebar pita $B_d = 1/T_c$, sehingga SNR dibatasi derau <em>shot</em> LO dan bukan oleh matahari [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio penolakan polarisasi dan sudut pandang mode tunggal; 2) Evaluasi kemungkinan tumpang tindih frekuensi RF dengan lidar lain dalam pita $f_{b,\max}$; 3) Acak parameter $f_0$ atau $\gamma_c$ antar-sapuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam lebar pita integrasi $B_d = 1/T_c = 100\text{ kHz}$ dan panjang gelombang $1550\text{ nm}$, daya latar matahari yang jatuh ke satu mode spasial-spektral berada jauh di bawah tingkat daya LO ($1\text{ mW}$), sehingga penolakan latar mencapai $>40\text{ dB}$ dibanding deteksi langsung tanpa filter ultra-sempit. Latihan: jelaskan mengapa lidar FMCW tetap terpengaruh bila laser pengganggu tepat mengenai sumbu optik pada frekuensi sama.</p>
  <h4>Batas Cakupan</h4><p>Efek kejenuhan fotodioda akibat radiasi matahari terfokus langsung tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung keunggulan SNR FMCW terhadap dToF (Bab 4) dan iToF (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim FMCW 100% kebal terhadap segala gangguan optik tanpa mempertimbangkan kejenuhan penguat oleh pantulan balik internal.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Modulasi Koheren: PhMCW (Phase-Modulated CW)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan pengukuran jarak koheren berbasis modulasi fase biner/kode (PhMCW) sebagai alternatif FMCW pada chip OPA [S-7].</p>
  <h4>Poin bahasan</h4><p>Pengkodean fase PRBS pada fasa optik kontinu; korelasi silang digital untuk ekstraksi tunda; keuntungan stabilitas sumber laser tanpa sapu frekuensi lebar [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam PhMCW, medan pancar dimodulasi fasa $E_{\text{tx}}(t) = E_0 e^{j[2\pi f_0 t + \theta(t)]}$ dengan kode fasa $\theta(t) \in \{0, \pi\}$ berdurasi chip $T_{\text{chip}}$ sehingga resolusi jarak $\Delta R = c T_{\text{chip}}/2$ [S-7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bangkitkan urutan PRBS panjang $N_c$; 2) Modulasi fasa laser berfrekuensi tunggal; 3) Lakukan deteksi koheren I/Q dan korelasi silang digital terhadap kode referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk laju modulasi $5\text{ Gbps}$ ($T_{\text{chip}} = 200\text{ ps}$), resolusi jarak teoritis $\Delta R = c(200\times 10^{-12})/2 = 3{,}0\text{ cm}$. Pada literatur OPA-PhMCW, galat jarak hingga $0{,}1\text{ cm}$ dan presisi orde $3{,}5\text{ cm}$ telah dilaporkan [S-7]. Latihan: hitung panjang kode $N_c$ minimum agar $R_{\text{amb}} = 30\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memperkenalkan konsep PhMCW sebagai pelengkap FMCW; deteksi I/Q rinci berada di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur OPA terintegrasi (Bab 11) dengan skema ranging koheren mutakhir [S-7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap PhMCW meniadakan kebutuhan panjang koherensi laser, padahal deteksi koheren tetap mensyaratkan $L_c \gg 2R$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Deteksi Kecepatan Doppler dan Dekopling Jarak–Kecepatan pada FMCW</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pengukuran kecepatan radial instan melalui efek Doppler optik, pemisahan jarak dan kecepatan dengan sapuan segitiga (<em>up/down chirp</em>), serta perambatan ketidakpastian [S-1].</p>
  <details>
  <summary><h3>A. Pergeseran Frekuensi Doppler Optik pada Lidar Koheren</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara kecepatan radial target $v_r$ dan pergeseran frekuensi ketukan $f_D$ pada panjang gelombang optik [S-1].</p>
  <h4>Poin bahasan</h4><p>Efek Doppler pergi-pulang $f_D = 2v_r/\lambda$; perbandingan sensitivitas $1550\text{ nm}$ terhadap radar $77\text{ GHz}$; konvensi tanda target mendekat vs menjauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pantulan dari target berkecepatan radial $v_r$ mengalami pergeseran Doppler dua arah $f_D = \frac{2v_r}{\lambda}$ (sekitar $1{,}29\text{ MHz}$ per $\text{m/s}$ pada $\lambda = 1550\text{ nm}$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $\lambda$ kerja; 2) Hitung $f_D = 2v_r/\lambda$; 3) Tentukan resolusi kecepatan dari waktu koherensi sapu $T_c$: $\Delta v = \frac{\lambda}{2T_c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target mendekat dengan $v_r = 20\text{ m/s}$ pada $\lambda = 1550\text{ nm}$ menghasilkan $f_D = 25{,}81\text{ MHz}$. Untuk waktu sapu $T_c = 10\,\mu\text{s}$, resolusi kecepatan dasar satu sapuan adalah $\Delta v = 0{,}077\text{ m/s}$. Latihan: hitung $f_D$ pada $\lambda = 905\text{ nm}$ untuk $v_r = 20\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur komponen kecepatan radial sejajar berkas laser; kecepatan tangensial tidak menimbulkan pergeseran Doppler.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan model target diam FMCW dari Bab 6 menuju pemisahan jarak–kecepatan di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $\cos\theta$ saat target melintas miring terhadap sumbu berkas sehingga laju sebenarnya diremehkan.</p>
  </details>
  <details>
  <summary><h3>B. Sapuan Segitiga (Up-Chirp dan Down-Chirp) untuk Dekopling</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan jarak $R$ dan kecepatan radial $v_r$ menggunakan pasangan frekuensi ketukan $f_u$ dan $f_d$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Persamaan $f_u = |f_R - f_D|$ dan $f_d = |f_R + f_D|$ (dengan konvensi tanda $v_r > 0$ mendekat); rezim $f_R > f_D$ vs $f_R < f_D$; pemecahan matriks $2\times 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk target mendekat ($f_D > 0$) pada rezim $f_R > f_D$, diperoleh $f_R = \frac{f_d + f_u}{2}$ dan $f_D = \frac{f_d - f_u}{2}$, sehingga $R = \frac{cT_c}{2B} f_R$ dan $v_r = \frac{\lambda}{2} f_D$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur $f_u$ selama sapuan naik dan $f_d$ selama sapuan turun; 2) Periksa kondisi $f_R > |f_D|$ (atau gunakan deteksi I/Q untuk mempertahankan tanda); 3) Hitung $R$ dan $v_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $B=1{,}5\text{ GHz}$, $T_c=10\,\mu\text{s}$, dan $\lambda=1550\text{ nm}$, target di $R=100\text{ m}$ ($f_R=100{,}07\text{ MHz}$) yang mendekat dengan $v_r=20\text{ m/s}$ ($f_D=25{,}81\text{ MHz}$) menghasilkan $f_u = 74{,}26\text{ MHz}$ dan $f_d = 125{,}88\text{ MHz}$. Latihan: balik perhitungan tersebut untuk memulihkan $R$ dan $v_r$.</p>
  <h4>Batas Cakupan</h4><p>Ambiguitas pemasangan puncak (<em>ghost target</em>) untuk banyak target sekaligus dibahas pada Subbab 7.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma dasar pemrosesan sinyal FMCW pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $f_u$ dan $f_d$ sehingga objek yang mendekat terbaca menjauh dan memicu kesalahan prediksi tabrakan.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Kuadratur I/Q Kompleks untuk Penentuan Tanda Frekuensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan ambiguitas rezim $f_R < |f_D|$ dengan memisahkan frekuensi ketukan positif dan negatif menggunakan <em>optical hybrid</em> $90^\circ$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Sinyal analitik $z(t) = I(t) + jQ(t)$; FFT kompleks dua sisi; keunggulan pada target jarak dekat berkecepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan dua kanal ortogonal $I(t) = A\cos(\phi_b)$ dan $Q(t) = A\sin(\phi_b)$, spektrum FFT memisahkan $f_u = f_R - f_D$ dan $f_d = -f_R - f_D$ tanpa pelipatan (<em>aliasing</em>) tanda di sekitar $f = 0$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagi daya LO dan sinyal melalui <em>90° optical hybrid</em>; 2) Deteksi keduanya dengan pasangan fotodioda seimbang; 3) Lakukan FFT kompleks dan ambil rata-rata bertanda untuk $f_R$ dan $f_D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target sangat dekat di $R = 5\text{ m}$ ($f_R = 5{,}0\text{ MHz}$) mendekat pada $v_r = 25\text{ m/s}$ ($f_D = 32{,}3\text{ MHz}$). Pada deteksi riil biasa terjadi ambiguitas lipatan, tetapi deteksi I/Q langsung membedakan $f_u = -27{,}3\text{ MHz}$ dan $f_d = +37{,}3\text{ MHz}$. Latihan: hitung kembali $f_R$ dan $f_D$ dari kedua nilai bertanda tersebut.</p>
  <h4>Batas Cakupan</h4><p>Rincian fabrikasi <em>90° hybrid</em> fotonika silikon berada pada topik komponen fotonika (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Mengatasi batas rezim $f_R > |f_D|$ dari Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakseimbangan amplitudo/fasa antara kanal I dan Q sehingga muncul puncak bayangan (<em>image rejection</em> buruk).</p>
  </details>
  <details>
  <summary><h3>D. Ambiguitas Multi-Target dan Skema Sapuan Ketiga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah pasangan palsu (<em>ghost targets</em>) ketika $N > 1$ target berada dalam satu sel sudut berkas [S-1].</p>
  <h4>Poin bahasan</h4><p>Jumlah kombinasi $N^2$ dari $N$ puncak naik dan $N$ puncak turun; strategi <em>chirp</em> ketiga berkecepatan sapu berbeda atau segmen CW (tanpa <em>chirp</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat $N$ target terpisah dalam satu berkas, sapuan segitiga dua arah menghasilkan $N$ pasangan benar dan $N(N-1)$ pasangan hantu; penambahan segmen CW memberi $f_D$ langsung tanpa $f_R$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekstrak daftar $\{f_{u,i}\}$ dan $\{f_{d,j}\}$; 2) Uji seluruh kandidat $(R_{ij}, v_{ij})$ terhadap frekuensi pada segmen ketiga $f_{3,k} = f_R \frac{\gamma_3}{\gamma_1} + f_D$; 3) Pertahankan hanya kandidat yang cocok dalam toleransi $\Delta f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $N = 3$ target (misalnya hujan, kaca, dan mobil), sapuan segitiga saja menghasilkan $3^2 = 9$ kandidat (6 target hantu). Penambahan segmen CW ketiga mengeliminasi 6 kandidat palsu dalam satu siklus. Latihan: hitung jumlah target hantu bila $N = 5$ target dalam satu berkas.</p>
  <h4>Batas Cakupan</h4><p>Asumsi percepatan target dapat diabaikan selama durasi tiga segmen sapuan ($\sim 30\,\mu\text{s}$).</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan <em>multi-echo</em> koheren dibanding pemrosesan pulsa dToF (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memakai pasangan indeks urut frekuensi ($f_{u,1}$ dengan $f_{d,1}$) yang langsung salah bila perbedaan kecepatan antar-target membalik urutan puncak.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian Pengukuran Kecepatan dan Perambatan Galat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi simpangan baku estimasi kecepatan $\sigma_v$ dan jarak $\sigma_R$ pada sinyal FMCW berderau [S-1].</p>
  <h4>Poin bahasan</h4><p>CRLB untuk estimasi frekuensi sinus bernilai SNR terbatas; pengaruh jumlah sampel $N_s$ dan jendela FFT; korelasi silang galat $f_u$ dan $f_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada SNR daya tinggi, batas CRLB untuk ketidakpastian frekuensi satu sapuan berdurasi $T_c$ adalah $\sigma_f \ge \frac{\sqrt{3}}{\pi T_c \sqrt{2\,\text{SNR}_{\text{samp}}\,N_s}}$, sehingga $\sigma_v = \frac{\lambda}{2\sqrt{2}}\sigma_f$ (dari dua sapuan) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi SNR total dalam satu sapuan ($T_c \cdot \text{SNR}_{\text{Hz}}$); 2) Hitung $\sigma_f$ untuk sapuan naik dan turun; 3) Propagasikan galat ke $\sigma_R$ dan $\sigma_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 1550\text{ nm}$, jika ketidakpastian frekuensi tiap sapuan $\sigma_f = 20\text{ kHz}$ (setara seperlima bin $1/T_c$ untuk $T_c = 10\,\mu\text{s}$), maka $\sigma_v = \frac{1550\times 10^{-9}}{2\sqrt{2}}(20\times 10^3) = 1{,}10\text{ cm/s}$. Latihan: hitung $\sigma_R$ untuk $B = 1{,}5\text{ GHz}$ dan $T_c = 10\,\mu\text{s}$ pada $\sigma_f = 20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi derau fasa laser residual (dibahas pada Bab 6.C dan Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi performa FMCW sebelum merancang sistem deteksi seimbang (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi Rayleigh $\Delta v = \lambda/(2T_c)$ dengan presisi $\sigma_v$ yang sebenarnya bisa jauh lebih baik pada SNR tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sumber Laser Berpulsa untuk Lidar: 905 nm, 1064 nm, dan 1550 nm</h2></summary>
<p><strong>Catatan:</strong> Membahas fisika, parameter pulsa, serta kelebihan-kekurangan teknologi laser dioda tepi (EEL), VCSEL, serat doped-Er/Yb, dan <em>microchip</em> untuk lidar dToF [S-1][S-2][S-4].</p>
  <details>
  <summary><h3>A. Parameter Utama Pulsa Lidar: Energi, Daya Puncak, dan PRF</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara energi pulsa, lebar pulsa, daya puncak, <em>duty cycle</em>, dan daya rata-rata pemancar [S-1].</p>
  <h4>Poin bahasan</h4><p>Rumus daya puncak $P_{\text{pk}} \approx E_p/\tau_p$ (faktor koreksi $0{,}94$ untuk Gaussian); <em>duty cycle</em> $D_c = \tau_p f_r$; stabilitas <em>timing jitter</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pulsa Gaussian berlebar FWHM $\tau_p$ dan energi $E_p$, daya puncak adalah $P_{\text{pk}} = 0{,}9394\,E_p/\tau_p$, sedangkan daya rata-rata $P_{\text{avg}} = E_p f_r$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $E_p$ dari anggaran tautan (Bab 1.C); 2) Pilih $\tau_p$ dari resolusi jarak $\Delta R$; 3) Verifikasi $P_{\text{avg}} = E_p f_r$ terhadap batas termal dan Kelas 1 IEC 60825-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser berenergi $E_p = 1{,}0\,\mu\text{J}$, $\tau_p = 3{,}0\text{ ns}$, dan $f_r = 100\text{ kHz}$ memiliki daya puncak $P_{\text{pk}} = 0{,}9394\,E_p/\tau_p = 313{,}1\text{ W}$, <em>duty cycle</em> $D_c = 0{,}030\%$, dan $P_{\text{avg}} = 100{,}0\text{ mW}$. Latihan: hitung $P_{\text{pk}}$ bila $\tau_p$ dipersempit menjadi $1{,}0\text{ ns}$ pada $E_p$ sama.</p>
  <h4>Batas Cakupan</h4><p>Topologi rangkaian penggerak FET/GaN berkecepatan tinggi dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran tautan dToF (Bab 4) dengan regulasi keselamatan laser (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesifikasi daya puncak pulsa persegi untuk menghitung energi pulsa Gaussian tanpa faktor bentuk $0{,}94$.</p>
  </details>
  <details>
  <summary><h3>B. Laser Dioda Tepi (EEL) dan VCSEL pada 905 nm dan 940 nm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik optik, kestabilan termal, dan kelayakan integrasi antara EEL dan VCSEL untuk lidar padat [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Divergensi eliptis EEL vs sirkular VCSEL; <em>multi-junction</em> EEL untuk daya puncak tinggi; <em>array</em> VCSEL teralamatkan; pergeseran termal $d\lambda/dT$ (EEL $\approx 0{,}3\text{ nm/K}$, VCSEL $\approx 0{,}07\text{ nm/K}$).</p>
  <h4>Definisi &amp; notasi</h4><p>VCSEL memiliki rongga vertikal pendek sehingga memancarkan berkas melingkar dan laju pergeseran spektral terhadap suhu sekitar empat kali lebih kecil dibandingkan EEL [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi rentang suhu operasi $\Delta T$ (misalnya $-40^\circ\text{C}$ hingga $+85^\circ\text{C}$); 2) Hitung pergeseran panjang gelombang $\Delta\lambda = (d\lambda/dT)\Delta T$; 3) Tentukan lebar pita minimum filter penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\Delta T = 125\text{ K}$, EEL $905\text{ nm}$ ($0{,}30\text{ nm/K}$) bergeser $37{,}5\text{ nm}$, sedangkan VCSEL ($0{,}07\text{ nm/K}$) hanya bergeser $8{,}75\text{ nm}$, memungkinkan filter <em>bandpass</em> jauh lebih sempit untuk menolak cahaya matahari. Latihan: hitung pengurangan daya latar matahari bila lebar pita filter turun dari $40\text{ nm}$ ke $10\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Fisika semikonduktor <em>quantum well</em> dasar tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Menyuplai syarat filter optik penerima pada Bab 12 dan arsitektur <em>flash</em> di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter $10\text{ nm}$ pada lidar EEL tanpa pendingin TEC sehingga sinyal hilang saat suhu lingkungan melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Laser Serat MOPA 1550 nm dan Laser Microchip Q-Switched 1064 nm</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip pembangkitan pulsa berenergi tinggi pada $1550\text{ nm}$ (MOPA serat Er/Yb) dan $1064\text{ nm}$ (Nd:YAG <em>microchip</em>) [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Arsitektur <em>Master Oscillator Power Amplifier</em> (MOPA); kontrol fleksibel PRF dan $\tau_p$ tanpa mengubah kualitas berkas $M^2$; batas non-linearitas SBS/SRS dalam serat; penggunaan $1064\text{ nm}$ pada pemetaan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam MOPA, laser benih (<em>seed</em>) menghasilkan pulsa berdurasi $\tau_p$ dan PRF $f_r$ yang diinginkan, lalu diperkuat bertingkat melalui penguat serat doped-Er/Yb hingga daya puncak kilowatt [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $M^2 \approx 1{,}0$–$1{,}3$ untuk divergensi kecil; 2) Periksa ambang hamburan Brillouin terstimulasi (SBS) dan Raman (SRS) dalam serat penguat; 3) Verifikasi batas Kelas 1 IEC 60825-1 pada $1550\text{ nm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser MOPA $1550\text{ nm}$ berdaya puncak $P_{\text{pk}} = 2{,}0\text{ kW}$ dengan $\tau_p = 2{,}0\text{ ns}$ menghasilkan energi $E_p = 4{,}0\,\mu\text{J}$ pada $f_r = 500\text{ kHz}$ ($P_{\text{avg}} = 2{,}0\text{ W}$ sebelum ekspansi berkas/pemindaian). Latihan: hitung perbandingan batas paparan aman mata (MPE) relatif antara $1550\text{ nm}$ dan $905\text{ nm}$ secara kualitatif merujuk IEC 60825-1 [S-4].</p>
  <h4>Batas Cakupan</h4><p>Persamaan laju penguat EDFA mendalam dibahas di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber utama lidar jarak jauh otomotif dan topografi udara (Bab 18 dan Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Memancarkan daya $2\text{ W}$ rata-rata pada $1550\text{ nm}$ secara statis tanpa ekspansi berkas dengan asumsi 1550 nm selalu aman bagi mata.</p>
  </details>
  <details>
  <summary><h3>D. Kualitas Berkas ($M^2$), Kolimasi, dan Divergensi Far-Field</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter jejak berkas di target dari pinggang berkas $w_0$, faktor kualitas $M^2$, dan panjang fokus lensa kolimator [S-2].</p>
  <h4>Poin bahasan</h4><p>Rumus divergensi penuh $\theta_{\text{div}} = \frac{4M^2\lambda}{\pi D_e}$; ukuran bintik pada jarak $R$; kompromi antara resolusi sudut dan keamanan mata.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk berkas Gaussian multimode berfaktor $M^2 \ge 1$, divergensi sudut penuh ($1/e^2$) adalah $\theta_{\text{div}} = \frac{4M^2\lambda}{\pi D_e}$, dengan $D_e$ diameter berkas pada bukaan keluar [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur $M^2$ sumber; 2) Tentukan $D_e$ yang memenuhi target $\theta_{\text{div}}$; 3) Pastikan apertur optik minimum $\ge 1{,}5\,D_e$ agar meminimalkan difraksi tepi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas $1550\text{ nm}$ dengan $M^2 = 1{,}2$ dan $D_e = 5{,}0\text{ mm}$ memiliki $\theta_{\text{div}} = \frac{4(1{,}2)(1550\times 10^{-9})}{\pi(5\times 10^{-3})} = 0{,}47\text{ mrad}$ (jejak $9{,}5\text{ cm}$ di $200\text{ m}$). Latihan: hitung $D_e$ yang dibutuhkan di $\lambda=905\text{ nm}$ bila $M^2 = 3{,}0$ untuk divergensi sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan lensa asferis toleransi manufaktur detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemancar (Bab 8) dengan ukuran sel bintik (Bab 3.D) dan mekanisme pemindaian (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus batas difraksi Gaussian murni ($M^2 = 1$) pada laser dioda tepi lebar yang sebenarnya memiliki $M^2 > 10$ pada sumbu lambat.</p>
  </details>
  <details>
  <summary><h3>E. Kompresi Pulsa Berbasis Lensa Waktu untuk Lidar Padat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan teknik lensa waktu (<em>time-lens</em>) yang memampatkan pulsa nanodetik menjadi sub-pulsa pikodetik untuk meningkatkan daya puncak dan presisi OPA lidar [S-8].</p>
  <h4>Poin bahasan</h4><p>Dualitas ruang–waktu (<em>space–time duality</em>); modulasi fasa kuadratik dan dispersi kromatik; peningkatan daya puncak dan SNR jarak [S-8].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menggabungkan modulator fasa sebagai lensa waktu berfokus $f_T$ dan serat dispersif, pulsa awal $\tau_0$ dimampatkan menjadi deretan sub-pulsa $\tau_1$ dengan faktor penguatan daya puncak $G_p \approx \tau_0/\tau_1$ [S-8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Modulasi fasa pulsa masukan; 2) Lewatkan melalui medium dispersi sesuai kondisi pencitraan waktu; 3) Arahkan sub-pulsa berdaya puncak tinggi ke pemancar OPA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam literatur sistem TOPAL, pulsa awal $10\text{ ns}$ dikompresi menjadi sub-pulsa $22\text{ ps}$ pada laju $4{,}8\text{ GHz}$ dengan penguatan daya puncak eksperimental $7{,}5\times$ dan peningkatan SNR dari $8{,}76\text{ dB}$ ke $16{,}62\text{ dB}$ [S-8]. Latihan: hitung batas resolusi dua target dari sub-pulsa $22\text{ ps}$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan topik mutakhir fotonika terintegrasi; tidak mensyaratkan implementasi dalam lidar komersial standar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani sumber pulsa (Bab 8) dengan lidar OPA padat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompresi waktu menambah energi rata-rata total, padahal lensa waktu hanya mendistribusikan ulang energi ke puncak yang lebih tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sumber Laser Ter-chirp Berlebar Garis Sempit dan Linearisasi Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Menganalisis persyaratan sumber koheren untuk lidar FMCW: laser DFB/DBR, rongga eksternal, <em>self-injection locking</em>, non-linearitas <em>chirp</em>, serta teknik koreksi interferometer referensi [S-1][S-7].</p>
  <details>
  <summary><h3>A. Persyaratan Lebar Garis dan Derau Frekuensi Sumber FMCW</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan lebar garis intrinsik laser dan kerapatan daya derau frekuensi (FN-PSD) terhadap batas jangkauan koheren [S-1].</p>
  <h4>Poin bahasan</h4><p>Derau putih frekuensi vs derau $1/f$; perbedaan lebar garis sesaat dan terintegrasi; hubungan dengan SNR <em>beat</em> pada jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar garis Lorentzian $\Delta\nu = \pi S_0$ (dengan $S_0$ kerapatan spektral derau frekuensi putih) menentukan lantai derau fasa yang tidak dapat dihilangkan oleh perataan amplitudo [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur FN-PSD laser pada pita frekuensi offset $10\text{ kHz}$–$10\text{ MHz}$; 2) Hitung $\tau_c = 1/(\pi\Delta\nu)$; 3) Pastikan $2R_{\max}/c \ll \tau_c$ untuk menjaga ketajaman puncak FFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk target pada $R = 300\text{ m}$ ($\tau = 2{,}0\,\mu\text{s}$), agar penurunan kontras koheren kurang dari $10\%$ ($\tau/\tau_c \le 0{,}10$), diperlukan $\tau_c \ge 20\,\mu\text{s}$ atau $\Delta\nu \le \frac{1}{\pi(20\times 10^{-6})} = 15{,}9\text{ kHz}$. Latihan: hitung rasio kontras $\exp(-\tau/\tau_c)$ bila memakai laser $\Delta\nu = 200\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Teori kuantum batas Schawlow–Townes dibahas pada cabang Laser dan Optika Kuantum (Buku 26).</p>
  <h4>Keterkaitan</h4><p>Memperdalam pengenalan panjang koherensi di Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lebar garis statis yang diukur dalam milidetik untuk memprediksi performa <em>chirp</em> cepat $10\,\mu\text{s}$.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Laser DFB, External-Cavity, dan Self-Injection Locking</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan teknologi pembangkitan <em>chirp</em> berbasis modulasi arus DFB, rongga eksternal MEMS, dan <em>self-injection locking</em> fotonika silikon [S-1][S-7].</p>
  <h4>Poin bahasan</h4><p>Modulasi arus DFB langsung; modulator IQ pita sisi tunggal (<em>SSB-SC</em>); penguncian injeksi mandiri (<em>SIL</em>) ke microring $Q$-tinggi; kestabilan termal dan integrasi chip.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Self-injection locking</em> mengumpankan balik hamburan Rayleigh dari resonator $Q$-tinggi ke laser dioda sehingga lebar garis menyusut berorde-orde besar secara pasif [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan kebutuhan $B$ ($1$–$5\text{ GHz}$), $T_c$ ($5$–$50\,\mu\text{s}$), dan $\Delta\nu$ ($<100\text{ kHz}$); 2) Pilih arsitektur (DFB + linearisasi, ECTL, atau SIL) sesuai target biaya dan ukuran; 3) Evaluasi rugi penyisipan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laser DFB termodulasi arus mudah mencapai $B = 2\text{ GHz}$ dalam $T_c = 10\,\mu\text{s}$, tetapi memiliki respons termal non-linier dan perubahan amplitudo residu (RAM), sedangkan modulator IQ menghilangkan RAM dengan mengorbankan rugi penyisipan $\sim 6\text{ dB}$. Latihan: sebutkan satu keunggulan utama ECTL dibandingkan DFB langsung.</p>
  <h4>Batas Cakupan</h4><p>Rancangan resonator cincin fotonika silikon dibahas dalam Buku 20.</p>
  <h4>Keterkaitan</h4><p>Mendukung integrasi sumber pada chip FMCW OPA (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan modulasi amplitudo residu (RAM) saat memodulasi arus laser DFB secara agresif.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Non-Linearitas Sapuan Frekuensi terhadap Resolusi Jarak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pelebaran puncak FFT dan hilangnya resolusi jarak akibat penyimpangan frekuensi dari garis lurus ideal [S-1].</p>
  <h4>Poin bahasan</h4><p>Model fasa galat $\delta\phi_e(t)$; pelebaran spektral sebanding dengan $\delta\gamma_c \cdot \tau$; degradasi SNR puncak dan kemunculan <em>side lobe</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila laju sapuan berubah sebesar $\delta\gamma_c$, frekuensi ketukan melebar sebesar $\Delta f_b = \delta\gamma_c \cdot \tau$, sehingga pelebaran jarak sebanding dengan jarak target $\Delta R_{\text{nl}} = R \cdot (\delta\gamma_c/\gamma_c)$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur error non-linearitas relatif $\epsilon = \delta\gamma_c/\gamma_c$; 2) Hitung pelebaran pada $R_{\max}$; 3) Pastikan $\Delta R_{\text{nl}} \ll \Delta R_{\text{ideal}} = c/(2B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk lidar beresolusi ideal $\Delta R = 10\text{ cm}$ ($B=1{,}5\text{ GHz}$) pada $R = 200\text{ m}$, non-linearitas $\epsilon = 1\%$ menyebabkan pelebaran jarak $\Delta R_{\text{nl}} = 2{,}0\text{ m}$ — menghancurkan resolusi sebesar $20\times$. Latihan: hitung toleransi maksimum $\epsilon$ agar $\Delta R_{\text{nl}} \le 5\text{ cm}$ pada $R = 200\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan dinamika pembawa muatan semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Memotivasi metode linearisasi aktif dan pasif pada Subbab 9.D–9.E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan FFT langsung pada sinyal <em>chirp</em> DFB tanpa linearisasi lalu menganggap puncak lebar sebagai objek kabur.</p>
  </details>
  <details>
  <summary><h3>D. Linearisasi Aktif dengan Pre-Distorsi dan Optical Phase-Locked Loop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema kompensasi umpan depan (<em>pre-distortion</em>) dan umpan balik (OPLL) agar sapuan frekuensi tetap linier [S-1].</p>
  <h4>Poin bahasan</h4><p>Karakterisasi respons modulasi arus–frekuensi (AM/FM response); iterasi bentuk gelombang <em>pre-distortion</em>; batas lebar pita kalang OPLL.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pre-distortion</em> membentuk ulang arus penggerak $I(t)$ berdasarkan fungsi alih invers $H_{\text{FM}}^{-1}(f)$ sehingga lintasan frekuensi keluaran memenuhi $\nu(t) = \nu_0 + \gamma_c t$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur lintasan frekuensi awal menggunakan interferometer tunda referensi; 2) Hitung koreksi residu $\delta\nu(t)$; 3) Perbarui tabel <em>Arbitrary Waveform Generator</em> (AWG) secara iteratif hingga galat RMS $< 1\text{ MHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem <em>pre-distortion</em> iteratif mampu menekan galat non-linearitas sapuan $B = 2\text{ GHz}$ dari $5\%$ menjadi $<0{,}05\%$, menurunkan pelebaran jarak di $R=200\text{ m}$ dari $10\text{ m}$ menjadi $<10\text{ cm}$. Latihan: jelaskan keterbatasan <em>pre-distortion</em> bila suhu laser berubah drastis di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Desain filter PID analog OPLL dirujuk ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi komplementer terhadap <em>k-clocking</em> pasif di Subbab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tabel <em>pre-distortion</em> suhu ruang tanpa kompensasi pergeseran termal saat operasi luar ruangan.</p>
  </details>
  <details>
  <summary><h3>E. Linearisasi Pasif dengan Interferometer Referensi (k-Clocking)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan interferometer Mach–Zehnder referensi (<em>auxiliary MZI</em>) untuk mencuplik ulang sinyal target dalam domain frekuensi optik merata [S-1].</p>
  <h4>Poin bahasan</h4><p>Tunda referensi tetap $\tau_{\text{ref}}$; kondisi Nyquist $\tau_{\text{ref}} > \tau_{\max}$ untuk pencuplikan perangkat keras (<em>k-clock</em>); pencuplikan ulang Hilbert/spline di domain perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal MZI referensi berfase $\phi_{\text{ref}}(t) = 2\pi\tau_{\text{ref}}\nu(t)$ sehingga setiap kenaikan fasa $\Delta\phi_{\text{ref}} = 2\pi$ bersesuaian dengan kenaikan frekuensi optik yang konstan $\Delta\nu = 1/\tau_{\text{ref}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bangun MZI referensi serat stabil secara termal dengan $L_{\text{ref}} = c\tau_{\text{ref}}/n_g$; 2) Rekam sinyal referensi dan sinyal target bersamaan; 3) Lakukan <em>resampling</em> sinyal target pada grid seragam fasa $\phi_{\text{ref}}(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jangkauan $R_{\max} = 150\text{ m}$ ($\tau_{\max} = 1{,}0\,\mu\text{s}$), dipilih $\tau_{\text{ref}} = 2{,}0\,\mu\text{s}$ (panjang serat silika $L_{\text{ref}} = c\tau_{\text{ref}}/n_g \approx 408{,}4\text{ m}$). Setiap siklus MZI memberi langkah frekuensi tepat $500\text{ kHz}$. Latihan: hitung panjang serat minimum bila $R_{\max} = 300\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi dispersi serat panjang referensi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam rantai pemrosesan sinyal FMCW pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai serat referensi tidak terisolasi suhu sehingga perubahan panjang $L_{\text{ref}}$ menggeser skala jarak terkalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanisme Pemindaian Berkas: Mekanis, Cermin MEMS, dan Flash</h2></summary>
<p><strong>Catatan:</strong> Membandingkan arsitektur pengarahan berkas optik berdasar kecepatan, bidang pandang (FOV), efisiensi apertur, dan ketahanan getaran [S-1][S-3].</p>
  <details>
  <summary><h3>A. Pemindaian Mekanis: Cermin Berputar, Poligon, dan Risley Prism</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis geometri pemindaian 360° mekanis, hukum refleksi $2\theta$, dan pembelokan refraktif prisma Risley [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Penggandaan sudut cermin ($2\theta_{\text{mirror}}$); kecepatan sudut dan <em>duty cycle</em> cermin poligon; pola bunga (<em>rosette</em>) prisma Risley berputar ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Memutar cermin sebesar $\theta$ membelokkan berkas pantul sebesar $2\theta$. Pada prisma Risley ganda berbaji sudut $\alpha$ dan indeks bias $n$, pembelokan maksimum kira-kira $2(n-1)\alpha$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung sudut pandang vertikal dan horizontal; 2) Tentukan laju putar motor untuk memenuhi <em>frame rate</em> dan resolusi sudut; 3) Periksa kecepatan sudut maksimum agar tidak melampaui <em>motion distortion</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cermin poligon 4 sisi berputar pada $3000\text{ rpm}$ ($50\text{ putaran/s}$) menghasilkan laju sapuan garis $4 \times 50 = 200\text{ garis/s}$ dengan rentang sudut horizontal hingga $180^\circ$ (setelah memperhitungkan efek tepi sisi cermin). Latihan: hitung pembelokan maksimum sepasang prisma Risley berindeks $n=1{,}50$ dan sudut baji $\alpha = 10^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Analisis beban bantalan dan kelelahan mekanis motor dibahas pada Bidang 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kinerja terhadap solusi <em>solid-state</em> MEMS (Subbab 10.B) dan OPA (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menentukan resolusi sudut hanya dari laju PRF tanpa mengoreksi variasi kecepatan sudut pada ujung lintasan pemindaian.</p>
  </details>
  <details>
  <summary><h3>B. Cermin MEMS (Micro-Electro-Mechanical Systems) 1D dan 2D</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme resonansi dan kuasi-statis cermin MEMS serta batasan apertur optiknya [S-1].</p>
  <h4>Poin bahasan</h4><p>Sumbu cepat resonan (sinusoidal) vs sumbu lambat kuasi-statis; rasio bukaan–sudut $\theta D$ (<em>scan product</em>); kompromi ukuran cermin terhadap frekuensi resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk cermin MEMS berdiameter $D$ dan sudut defleksi optik penuh $\theta$, produk ruang-sudut $\theta D$ dibatasi oleh kekuatan pegas torsi dan inersia pelat ($I \propto D^4$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan FOV horizontal dan vertikal; 2) Hitung ukuran minimum cermin $D$ untuk memenuhi divergensi $\theta_{\text{div}}$ (Bab 8.D); 3) Verifikasi ketahanan kejut dan kestabilan fasa resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: agar divergensi $\theta_{\text{div}} = 1{,}0\text{ mrad}$ pada $\lambda = 1550\text{ nm}$ ($M^2=1$), diameter cermin minimal sekitar $D \approx 2{,}0\text{ mm}$ (sedikit di atas $1/\theta$). Pada sudut optik penuh $30^\circ$ ($0{,}524\text{ rad}$), <em>scan product</em> mencapai $\theta D \approx 1{,}05\text{ rad}\cdot\text{mm}$. Latihan: jelaskan mengapa cermin MEMS besar sulit bergetar di atas $1\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik fabrikasi litografi silikon MEMS tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran apertur pemancar dan konfigurasi bikoaksial di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pola waktu pengamatan konstan pada pemindaian resonan sinusoidal sehingga kepadatan titik menumpuk di tepi FOV.</p>
  </details>
  <details>
  <summary><h3>C. Lidar Flash Tanpa Pemindaian dan Anggaran Daya Iluminator</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penalti daya optik pada lidar <em>flash</em> yang menerangi seluruh bidang pandang secara serentak [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Iluminasi difus seluruh FOV sekaligus; perbandingan iradiansi terhadap lidar pemindai titik; kompatibilitas dengan <em>array</em> SPAD 2D [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dibandingkan lidar pemindai yang memusatkan seluruh daya $P_t$ ke satu piksel, lidar <em>flash</em> dengan $N_{\text{px}}$ piksel menurunkan energi per piksel sebesar faktor $1/N_{\text{px}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung sudut ruang total $\Omega_{\text{fov}}$; 2) Bagi daya puncak iluminator ke seluruh area piksel; 3) Tentukan jangkauan maksimum berdasarkan batas Kelas 1 IEC 60825-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lidar <em>flash</em> dengan resolusi $200\times 100$ ($N_{\text{px}} = 2\times 10^4$ piksel) menerangi $60^\circ\times 30^\circ$. Jika daya puncak total $10\text{ kW}$, setiap sudut piksel hanya menerima $0{,}5\text{ W}$ puncak — jauh lebih rendah dari lidar pemindai $100\text{ W}$ satu berkas. Latihan: sebutkan dua keuntungan mekanis lidar <em>flash</em> meskipun jangkauannya lebih pendek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan gambar 2D dari larik sensor.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan arsitektur SPAD <em>array</em> pada Bab 14 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan jangkauan $200\text{ m}$ pada matahari terik dari iluminator <em>flash</em> daya rata-rata kecil.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Arsitektur Pemindaian: Hibrida dan Solid-State</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks kompromi objektif antar-teknologi pemindaian untuk kebutuhan otomotif, robotika, dan pemetaan udara [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Kriteria: FOV, apertur efektif, <em>frame rate</em>, ketahanan getaran/MTBF, efisiensi daya, dan kompatibilitas koheren vs langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembanding utama mencakup produk resolusi sudut ($N_{\text{res}} = \text{FOV}/\theta_{\text{div}}$), kehilangan optik pemindai, dan ukuran apertur terima yang dapat direalisasikan [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $N_{\text{res}}$ dan jarak maksimum; 2) Saring arsitektur berdasarkan syarat getaran/ukuran; 3) Pilih konfigurasi optimum untuk biaya–performa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan $\text{FOV}_H = 120^\circ$ dan resolusi $0{,}1^\circ$ memerlukan $1200$ titik per garis. Pada $100$ garis vertikal dan $10\text{ fps}$, dibutuhkan laju pengukuran $1{,}2\times 10^6\text{ titik/s}$ — melampaui kemampuan satu saluran tunggal tanpa pemindaian paralel atau <em>array</em> detektor. Latihan: tentukan laju pengukuran titik bila $\text{FOV}_H = 90^\circ$, resolusi $0{,}15^\circ$, $64$ baris, dan $20\text{ fps}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat data harga komersial produsen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks pemilihan teknologi bagi OPA dan <em>metasurface</em> pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih arsitektur semata-mata karena label <em>solid-state</em> tanpa memverifikasi apertur penerima yang menentukan SNR.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Gerak (Motion Distortion) dan Sinkronisasi Waktu Pemindaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran geometris awan titik ketika platform bergerak selama satu siklus sapuan bingkai [S-3].</p>
  <h4>Poin bahasan</h4><p>Pergeseran posisi $\Delta x = v \cdot \Delta t_{\text{frame}}$; peran <em>timestamp</em> per titik dan interpolasi IMU/GNSS; kompensasi <em>rolling shutter</em> lidar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk platform berkecepatan $v$ dan durasi pemindaian satu bingkai $\Delta t_{\text{frame}}$, kesalahan geometri maksimum tanpa koreksi gerak adalah $\Delta x_{\max} = v\,\Delta t_{\text{frame}}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Rekam <em>timestamp</em> presisi mikrodetik untuk setiap pulsa; 2) Interpolasi pose kendaraan dari IMU/GNSS ke waktu masing-masing titik; 3) Transformasi seluruh titik ke bingkai koordinat tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kendaraan melaju $v = 30\text{ m/s}$ ($108\text{ km/jam}$) dengan lidar $10\text{ Hz}$ ($\Delta t_{\text{frame}} = 0{,}10\text{ s}$). Titik terakhir dalam satu bingkai tergeser sebesar $\Delta x = 3{,}0\text{ m}$ relatif terhadap titik pertama jika tidak dikoreksi. Latihan: hitung pergeseran bila laju bingkai dinaikkan menjadi $25\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Formulasi filter Kalman IMU/GNSS mendalam berada di luar cakupan buku fotonika ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke proses kalibrasi <em>boresight</em> dan awan titik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memproses satu putaran penuh lidar sebagai <em>snapshot</em> simultan saat platform bergerak cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Optical Phased Array (OPA) dan Metasurface Fotonik Terintegrasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prinsip interferensi kisi antena optik, hukum pengarahan sudut, <em>grating lobes</em>, penyapuan dua dimensi (fase + panjang gelombang), dan <em>metasurface</em> padat [S-6][S-7][S-8].</p>
  <details>
  <summary><h3>A. Prinsip Array Faktor dan Pengarahan Berkas Satu Dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sudut pancar utama OPA dari beda fasa antar-elemen $\Delta\phi$ dan jarak antar-pandu gelombang $d$ [S-6].</p>
  <h4>Poin bahasan</h4><p>Rumus pengarahan sudut $\sin\theta_s = \frac{\lambda\Delta\phi}{2\pi d}$; lebar berkas FWHM $\approx \frac{0{,}886\lambda}{Nd\cos\theta_s}$; penguatan antena array.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N$ elemen pemancar seragam berjarak $d$ dengan pergeseran fasa linear $\Delta\phi$, arah lobus utama memenuhi $\sin\theta_s = \frac{\lambda\,\Delta\phi}{2\pi d}$ dan lebar sudut berkas di $\theta_s=0$ sekitar $\Delta\theta_{\text{FWHM}} \approx \frac{0{,}886\lambda}{Nd}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan target $\Delta\theta_{\text{FWHM}}$ untuk menentukan apertur total $L = Nd$; 2) Pilih $d$ berdasarkan FOV bebas <em>grating lobe</em> (Subbab 11.B); 3) Hitung kebutuhan jumlah kanal $N = L/d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 1550\text{ nm}$, untuk menghasilkan lebar berkas $\Delta\theta_{\text{FWHM}} = 0{,}1^\circ$ ($1{,}745\text{ mrad}$), apertur total yang dibutuhkan adalah $L = \frac{0{,}886(1550\times 10^{-9})}{1{,}745\times 10^{-3}} = 0{,}79\text{ mm}$. Dengan jarak elemen $d = 2{,}0\,\mu\text{m}$, diperlukan $N \approx 393$ kanal. Latihan: hitung lebar berkas untuk array $N = 64$ kanal berjarak $d = 0{,}775\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Detail proses fabrikasi SOI 220 nm dibahas pada buku komponen fotonika terintegrasi (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembanding teknologi pemindaian dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran berkas faktor $1/\cos\theta_s$ ketika mengarahkan berkas ke sudut besar.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Antar-Elemen, Grating Lobes, dan Bidang Pandang 180°</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi batas $d \le \lambda/2$ untuk menekan lobus kisi (<em>grating lobes</em>) dan memaksimalkan bidang pandang bebas interferensi [S-6].</p>
  <h4>Poin bahasan</h4><p>Syarat kemunculan <em>grating lobes</em> $|\sin\theta_s - m\lambda/d| \le 1$; batas aliasing spasial; tantangan <em>crosstalk</em> antar-pandu gelombang pada jarak $\lambda/2$ dan solusi <em>superlattice</em> [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Agar hanya ada satu lobus utama di seluruh rentang $-90^\circ \le \theta \le +90^\circ$, jarak elemen wajib memenuhi $d \le \lambda/2$ (misalnya $\le 775\text{ nm}$ pada $\lambda = 1550\text{ nm}$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung FOV bebas <em>grating lobe</em> untuk jarak $d$: $\text{FOV} = 2\arcsin(\lambda/(2d))$; 2) Jika $d > \lambda/2$, batasi pemindaian di dalam jendela bebas lobus ganda; 3) Gunakan <em>waveguide superlattice</em> untuk menjaga <em>crosstalk</em> di bawah $-30\text{ dB}$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jarak elemen $d = 2{,}0\,\mu\text{m}$ pada $\lambda = 1550\text{ nm}$, bidang pandang bebas <em>grating lobe</em> terbatas pada $\text{FOV} = 2\arcsin(1{,}55/4{,}0) = 45{,}6^\circ$. Dengan desain <em>superlattice</em> berjarak $d = \lambda/2$, penelitian terkini mencapai FOV penuh $180^\circ$ [S-6]. Latihan: hitung FOV bila $d = 1{,}55\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan array tak seragam (<em>sparse array</em>) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas efisiensi daya pada pemancar OPA di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Merancang OPA berjarak $5\,\mu\text{m}$ untuk kemudahan pengkabelan lalu tidak menyadari sebagian besar daya hilang ke <em>grating lobes</em>.</p>
  </details>
  <details>
  <summary><h3>C. Supresi Side Lobe dan Pengaturan Amplitudo (Apodization)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi level lobus samping (<em>side lobe</em>) agar tidak memicu deteksi target palsu di dekat objek reflektif kuat [S-6].</p>
  <h4>Poin bahasan</h4><p>Batas alami distribusi seragam ($-13{,}26\text{ dB}$ dari amplop <em>sinc</em>); fungsi pembobotan Gaussian/Hamming; kompromi pelebaran lobus utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada amplitudo kanal seragam, lobus samping pertama muncul pada level $-13{,}26\text{ dB}$ relatif terhadap lobus utama; <em>apodization</em> Gaussian menurunkannya di bawah $-25\text{ dB}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan rasio supresi lobus samping (SLL) dari rasio reflektansi retroreflektor terhadap target lemah; 2) Terapkan pembagi daya tak seragam (<em>tapered splitter tree</em>); 3) Hitung kenaikan lebar berkas yang ditoleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila SLL hanya $-13{,}26\text{ dB}$ ($21\times$), sebuah rambu retroreflektor ($G_{\text{rr}} = 500$) yang berada di luar sumbu utama tetap memantulkan daya setara target Lambertian $\rho=1{,}0$ langsung di sumbu utama. Latihan: hitung SLL minimum (dalam dB) agar pantulan retroreflektor $100\times$ lebih lemah dari target utama.</p>
  <h4>Batas Cakupan</h4><p>Optimasi algoritma invers untuk bobot array kompleks tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan dinamika target retroreflektif di Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan daya seragam di semua kanal demi penyederhanaan pohon pembagi tanpa mengevaluasi risiko <em>false alarm</em>.</p>
  </details>
  <details>
  <summary><h3>D. Pemindaian 2D: Kombinasi Modulasi Fase dan Tunabilitas Panjang Gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana antena kisi (<em>grating emitter</em>) memindai sumbu kedua melalui penyetelan panjang gelombang laser [S-6][S-8].</p>
  <h4>Poin bahasan</h4><p>Persamaan kisi $\sin\theta_y = n_{\text{eff}} - \lambda/\Lambda$; kopling antara sapuan panjang gelombang dan FMCW; efisiensi pemindaian dua sumbu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran panjang gelombang $\Delta\lambda$ membelokkan berkas dari antena kisi berperiode $\Lambda$ dengan kemiringan $\frac{d\theta_y}{d\lambda} \approx -\frac{1}{\Lambda\cos\theta_y}$ (tipikal $0{,}1$–$0{,}2^\circ\text{/nm}$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $\Lambda$ untuk sudut pancar vertikal nominal; 2) Hitung rentang sapuan $\Delta\lambda$ bagi target $\text{FOV}_y$; 3) Pastikan panjang gelombang laser tetap berada dalam jendela transmisi atmosfer dan pita detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada chip OPA literatur, penyetelan $\lambda$ dari $1540\text{ nm}$ ke $1630\text{ nm}$ ($\Delta\lambda = 90\text{ nm}$) menghasilkan pemindaian vertikal $14{,}4^\circ$ ($0{,}16^\circ\text{/nm}$), sementara pemindaian horizontal $96^\circ$ dicapai via pengaturan fasa [S-8]. Latihan: hitung $\Delta\lambda$ yang diperlukan untuk $\text{FOV}_y = 20^\circ$ pada sensitivitas yang sama.</p>
  <h4>Batas Cakupan</h4><p>Efek dispersi kromatik pada lensa luar chip diabaikan pada analisis tingkat pertama.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pemilihan sumber laser ter-<em>tunable</em> (Bab 9) dengan pemindaian OPA.</p>
  <h4>Kesalahan umum</h4><p>Melakukan sapuan FMCW selebar $5\text{ GHz}$ sambil lupa bahwa di sensitivitas $0{,}16^\circ\text{/nm}$, $\Delta\lambda = 0{,}04\text{ nm}$ ikut menggeser arah berkas sedikit.</p>
  </details>
  <details>
  <summary><h3>E. Optik Datar Metasurface yang Dapat Disetel (Tunable Metasurface)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep pemindai berkas berbasis susunan resonator sub-panjang gelombang (<em>metasurface</em>) untuk lidar padat [S-1].</p>
  <h4>Poin bahasan</h4><p>Kontrol fasa lokal $0$–$2\pi$ per elemen; mekanisme penyetelan (elektro-optik, kristal cair, <em>phase-change material</em>); perbandingan efisiensi dan apertur terhadap OPA.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Metasurface</em> memanfaatkan pergeseran fasa spasial linier $\phi(x) = k_0 x \sin\theta_s$ dari antena nano berperiode sub-$\lambda$ untuk membelokkan muka gelombang pantul atau transmisif secara kompak [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan periode sel satuan $p < \lambda/2$; 2) Bangun peta profil fasa modulo $2\pi$; 3) Evaluasi efisiensi difraksi orde pertama dan kerugian absorpsi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 1550\text{ nm}$, untuk membelokkan berkas sebesar $\theta_s = 30^\circ$, gradien fasa yang diperlukan adalah $\frac{d\phi}{dx} = \frac{2\pi}{1550\text{ nm}}\sin 30^\circ = 2{,}03\text{ rad}/\mu\text{m}$, atau satu siklus penuh $2\pi$ setiap $3{,}10\,\mu\text{m}$. Latihan: hitung periode super-sel $2\pi$ untuk $\theta_s = 15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Rincian fisika plasmonik dan simulasi FDTD sel satuan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pemindaian padat sebelum memasuki desain optik penerima (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi <em>metasurface</em> aktif eksperimental dengan efisiensi $>90\%$ cermin mekanis tanpa mengukur rugi sisipan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Optik Penerima, Koaksial vs Bikoaksial, dan Penyaringan Latar Belakang</h2></summary>
<p><strong>Catatan:</strong> Merancang bagian depan penerima optik lidar: geometri pengumpulan cahaya, fungsi tumpang tindih (<em>overlap function</em>), filter <em>bandpass</em> interferensi, dan batas difraksi [S-1][S-2].</p>
  <details>
  <summary><h3>A. Konfigurasi Koaksial vs Bikoaksial dan Fungsi Tumpang Tindih</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis rugi sinyal jarak dekat (<em>blind zone</em>) akibat pergeseran sumbu pemancar dan penerima pada geometri bikoaksial [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Baseline $b$ antar-sumbu Tx/Rx; jarak tumpang tindih penuh $R_{\text{full}}$; <em>overlap function</em> $O(R)$; keunggulan isolasi hamburan balik internal pada desain bikoaksial.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada desain bikoaksial berjarak sumbu $b$ dengan bukaan penerima $D$ dan setengah sudut $\theta_{\text{rx}}, \theta_{\text{tx}}$, sinyal baru tertangkap penuh di luar $R_{\text{full}} \approx \frac{b + D/2}{\tan\theta_{\text{rx}} - \tan\theta_{\text{tx}}}$ (untuk $\theta_{\text{rx}} > \theta_{\text{tx}}$) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan jarak minimum kerja $R_{\min}$; 2) Hitung <em>overlap function</em> $O(R) \in [0, 1]$; 3) Sisipkan $O(R)$ sebagai faktor pengali dalam persamaan jarak Bab 1.C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $b = 4\text{ cm}$, $D = 4\text{ cm}$, $\theta_{\text{rx}} = 5\text{ mrad}$, dan $\theta_{\text{tx}} = 1\text{ mrad}$, tumpang tindih penuh baru tercapai sekitar $R_{\text{full}} \approx \frac{0{,}06}{0{,}004} = 15{,}0\text{ m}$. Di bawah jarak tersebut, sebagian berkas terpotong (<em>blind zone</em>). Latihan: bagaimana desain koaksial menghindari <em>blind zone</em> tersebut dan apa risiko barunya?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan sinar <em>ray-tracing</em> berurutan penuh diserahkan ke perangkat lunak optik.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi persamaan jarak ideal Bab 1.C pada jarak dekat dan kalibrasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>internal crosstalk</em> pantulan kaca pelindung pada sistem koaksial yang dapat membutakan detektor di beberapa meter pertama.</p>
  </details>
  <details>
  <summary><h3>B. Optik Pengumpul, Etendue, dan Ukuran Detektor Optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum konservasi <em>etendue</em> untuk menentukan diameter minimum detektor dan <em>f-number</em> lensa penerima [S-2].</p>
  <h4>Poin bahasan</h4><p>Definisi <em>etendue</em> $G = A_r \Omega_{\text{rx}} \approx \frac{\pi^2}{16} D^2 \theta_{\text{fov}}^2$; batas $f/\#$ lensa praktis ($f/1{,}0$–$f/2{,}0$); hubungan dengan kapasitansi dan lebar pita detektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Konservasi <em>etendue</em> mensyaratkan $D\,\theta_{\text{fov}} \le d_{\text{det}}\,2\,\text{NA}_{\text{rx}}$, sehingga untuk lensa cepat $f/1{,}0$ ($\text{NA} \approx 0{,}45$), diameter detektor minimum adalah $d_{\text{det}} \approx D\,\theta_{\text{fov}}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $D$ dari anggaran tautan dan $\theta_{\text{fov}}$ dari divergensi berkas; 2) Pilih $f/\#$ lensa; 3) Hitung $d_{\text{det}} = f\,\theta_{\text{fov}}$ dan verifikasi batas lebar pita RC detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $D = 50\text{ mm}$, $\theta_{\text{fov}} = 2\text{ mrad}$, dan lensa $f/1{,}2$ ($f = 60\text{ mm}$), diameter bintik di fokus adalah $d_{\text{det}} = 60\times 0{,}002 = 120\,\mu\text{m}$ (cocok untuk APD $200\,\mu\text{m}$ dengan marjin pergeseran termal). Latihan: hitung $d_{\text{det}}$ jika $\theta_{\text{fov}}$ diperlebar ke $10\text{ mrad}$ dan jelaskan dampaknya pada derau latar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi aberasi sferis/koma tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran bukaan penerima (Bab 1.C) dengan pemilihan APD/SPAD (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Memilih detektor terlalu besar ($>1\text{ mm}$) tanpa memperhitungkan lonjakan kapasitansi sambungan yang memangkas lebar pita sinyal.</p>
  </details>
  <details>
  <summary><h3>C. Filter Spektral Bandpass Interferensi dan Pergeseran Sudut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran panjang gelombang pusat filter interferensi ketika berkas masuk pada sudut miring [S-2].</p>
  <h4>Poin bahasan</h4><p>Hukum pergeseran biru filter tipis $\lambda(\theta) = \lambda_0 \sqrt{1 - (\sin\theta / n_{\text{eff}})^2}$; lebar pita $\Delta\lambda_f$; kompromi sudut penerimaan FOV terhadap penolakan matahari.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk filter interferensi berlapis dielektrik dengan indeks bias efektif $n_{\text{eff}}$, panjang gelombang transmisi bergeser ke biru sebesar $\Delta\lambda \approx -\lambda_0 \frac{\theta^2}{2n_{\text{eff}}^2}$ pada sudut kecil [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan sudut datang maksimum $\theta_{\max}$ pada filter (setelah kolimasi atau sebelum fokus); 2) Hitung pergeseran $\Delta\lambda$; 3) Pastikan $\Delta\lambda_f$ mencakup pergeseran sudut plus pergeseran termal laser (Bab 8.B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter $905\text{ nm}$ dengan $n_{\text{eff}} = 1{,}5$ yang menerima berkas bersudut $\theta = 10^\circ$ ($0{,}1745\text{ rad}$) mengalami pergeseran $\Delta\lambda \approx -905\times \frac{0{,}1745^2}{2(1{,}5)^2} = -6{,}12\text{ nm}$. Latihan: hitung pergeseran bila berkas masuk di sudut $\theta = 20^\circ$ dan jelaskan mengapa filter harus diletakkan pada ruang terkolimasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis desain lapisan tipis multi-kavity.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan mitigasi latar matahari (Bab 2.E) dengan stabilitas laser (Bab 8.B).</p>
  <h4>Kesalahan umum</h4><p>Memasang filter <em>bandpass</em> sempit tepat di depan sensor pada berkas terfokus $f/1{,}0$ sehingga berkas tepi terblokir total.</p>
  </details>
  <details>
  <summary><h3>D. Penyaringan Spasial, Polarisasi, dan Pelindung Jendela Optik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan cahaya ambien dan pantulan internal menggunakan <em>pinhole</em> ruang-fokus, polarisator, dan lapisan anti-refleksi (AR) [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p><em>Field stop</em> di bidang fokus; penyaringan polarisasi untuk menolak setengah cahaya matahari tak terpolarisasi; pengaruh <em>birefringence</em> target; rugi Fresnel jendela.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan AR menekan pantulan tiap permukaan kaca dari $\approx 4\%$ menjadi $<0{,}5\%$, sementara polarisator linier memotong daya latar matahari tak terpolarisasi sebesar $50\%$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tempatkan <em>field stop</em> sesuai $\theta_{\text{fov}}$; 2) Evaluasi rasio depolarisasi target sebelum memasang polarisator; 3) Miringkan jendela pelindung luar beberapa derajat agar pantulan balik tidak masuk ke detektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jendela pelindung tak berlapis memiliki dua permukaan dengan transmisi total $0{,}96^2 = 92{,}2\%$ (rugi pergi-pulang $15\%$!). Dengan lapisan AR $0{,}5\%$ per permukaan, transmisi pergi-pulang naik menjadi $0{,}99^4 = 96{,}1\%$. Latihan: hitung penghematan daya SNR (dalam dB) dari pemasangan AR tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanas anti-embun jendela luar.</p>
  <h4>Keterkaitan</h4><p>Menjaga tingkat latar belakang tetap rendah bagi APD (Bab 13) dan SPAD (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jendela pelindung tegak lurus tepat di depan pemancar sehingga pantulan Fresnel memicu puncak palsu di $R = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Kopling ke Serat Optik untuk Penerima Koheren</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi kopling optik ruang-bebas ke serat mode tunggal (SMF) bagi penerima lidar FMCW [S-1].</p>
  <h4>Poin bahasan</h4><p>Kecocokan ukuran mode Gaussian $w_0$ dan bidang fokal lensa; toleransi pergeseran lateral dan sudut; peran parameter Fried $r_0$ pada turbulensi atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi kopling maksimum dari gelombang bidang terpotong apertur melingkar berdiameter $D$ ke mode Gaussian SMF mencapai $\eta_c \approx 81{,}4\%$ saat $D/(2w_{\text{lens}}) \approx 1{,}12$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan diameter fokus $2w_0 = \frac{4\lambda f}{\pi D}$ dengan MFD serat ($\approx 10{,}4\,\mu\text{m}$ pada $1550\text{ nm}$); 2) Batasi <em>wavefront error</em> $< \lambda/10$; 3) Verifikasi batas $D/r_0 \le 1$ bila ada turbulensi kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk serat SMF ($w_0 = 5{,}2\,\mu\text{m}$) pada $\lambda = 1550\text{ nm}$ dan apertur $D = 25\text{ mm}$, panjang fokus ideal adalah $f \approx \frac{\pi D w_0}{1{,}12\cdot 2\lambda} = 117{,}6\text{ mm}$ ($f/\# = 4{,}7$). Latihan: jelaskan mengapa memperbesar apertur $D$ melampaui $r_0$ tidak lagi menaikkan SNR koheren.</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>photonic lantern</em> multi-mode tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menyuplai nilai $\eta_c$ ke model deteksi koheren seimbang pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lensa kopling $f$-number sembarang lalu mengharapkan efisiensi kopling mendekati $100\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Detektor Avalanche Photodiode (APD) Linear dan Penguatan Pengindraan</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme penggandaan pembawa muatan mode linear pada APD Si dan InGaAs, faktor derau berlebih (<em>excess noise</em>), penguatan optimal, dan penguat transimpedansi (TIA) [S-1][S-2].</p>
  <details>
  <summary><h3>A. Mekanisme Penguatan Longsoran Linear pada APD Si dan InGaAs</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur, rentang spektral, faktor ionisasi $k$, dan tegangan bias operasi APD Si ($905\text{ nm}$) terhadap InGaAs ($1550\text{ nm}$) [S-1].</p>
  <h4>Poin bahasan</h4><p>Ionisasi tumbukan elektron–lubang; penguatan $M$; perbandingan rasio ionisasi $k = \beta/\alpha$ (Si $k \approx 0{,}02$, InGaAs $k \approx 0{,}3$–$0{,}5$); sensitivitas suhu terhadap tegangan <em>breakdown</em> $V_{br}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan APD mode linear mengikuti hubungan empiris Miller $M(V) = \frac{1}{1 - (V/V_{br})^n}$, dengan arus keluaran $i_s = M\mathcal{R}_0 P_r$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih material sesuai $\lambda$ (Si untuk $905\text{ nm}$, InGaAs untuk $1550\text{ nm}$); 2) Tetapkan titik bias di bawah $V_{br}$ untuk memperoleh $M$ optimum; 3) Terapkan kompensasi suhu $dV_{br}/dT$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: APD InGaAs berresponsivitas primer $\mathcal{R}_0 = 0{,}90\text{ A/W}$ pada $M = 15$ memberi responsivitas efektif $13{,}5\text{ A/W}$. Untuk $P_r = 100\text{ nW}$, arus sinyal mencapai $1{,}35\,\mu\text{A}$. Latihan: mengapa APD Si dapat beroperasi stabil pada $M = 100$ sementara APD InGaAs umumnya dibatasi di $M = 10$–$20$?</p>
  <h4>Batas Cakupan</h4><p>Mode Geiger (SPAD) dibahas terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anggaran tautan Bab 1.E dengan batas derau dan pemrosesan sinyal Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan APD pada tegangan bias tetap tanpa kompensasi suhu sehingga penguatan melonjak saat dingin dan jatuh saat panas.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Derau Berlebih McIntyre dan Penentuan Penguatan Optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor derau berlebih $F(M)$ dan nilai penguatan $M_{\text{opt}}$ yang memaksimumkan SNR di tengah derau termal penguat [S-1].</p>
  <h4>Poin bahasan</h4><p>Rumus McIntyre $F(M) = kM + (1-k)(2 - 1/M)$; neraca antara penguatan sinyal $M^2$ dan pertumbuhan derau <em>shot</em> $M^2 F(M)$; kurva $M_{\text{opt}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau daya pada APD adalah $\text{SNR} = \frac{(M\mathcal{R}_0 P_r)^2}{2qB M^2 F(M) (\mathcal{R}_0 P_r + \mathcal{R}_0 P_{\text{bg}} + I_{db}) + \sigma_{\text{th}}^2}$, dengan $\sigma_{\text{th}}^2 = \frac{4k_B T B}{R_L}$ (atau input TIA) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil nilai $k$ dari lembar data APD; 2) Evaluasi $F(M)$ untuk beberapa nilai $M$; 3) Maksimalkan SNR secara numerik untuk memperoleh $M_{\text{opt}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $M = 20$, APD Si ($k = 0{,}02$) memiliki $F = 0{,}02(20) + 0{,}98(1{,}95) = 2{,}31$, sedangkan APD InGaAs ($k = 0{,}4$) memiliki $F = 0{,}4(20) + 0{,}6(1{,}95) = 9{,}17$ ($4\times$ lebih berisik!). Latihan: hitung $F(M)$ untuk APD InGaAs pada $M = 10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek ionisasi non-lokal (<em>dead-space</em>) pada pengali tipis.</p>
  <h4>Keterkaitan</h4><p>Menentukan titik kerja APD untuk simulasi SNR dToF di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Selalu menaikkan penguatan $M$ setinggi mungkin dengan asumsi SNR akan terus naik, padahal di atas $M_{\text{opt}}$ derau $M^2 F(M)$ justru mendominasi.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka Penguat Transimpedansi (TIA) dan Lebar Pita</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kapasitansi sambungan APD, resistansi umpan balik $R_f$, lebar pita $B$, dan kerapatan derau arus masukan TIA [S-1].</p>
  <h4>Poin bahasan</h4><p>Konversi arus ke tegangan $V_{\text{out}} = R_f i_s$; kompromi derau termal $4k_B T/R_f$ terhadap kecepatan $B$; efek <em>peaking</em> kapasitif dan <em>input-referred noise</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Agar respon pulsa $\tau_p$ terjaga, diperlukan $B \ge 0{,}44/\tau_p$; derau arus masukan TIA tipikal dinyatakan sebagai $i_{n,\text{in}}$ ($\text{pA}/\sqrt{\text{Hz}}$) sehingga $\sigma_{\text{th}} = i_{n,\text{in}}\sqrt{B}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $B$ sesuai $\tau_p$ (Bab 4.A); 2) Hitung arus derau total $\sigma_{\text{th}}$ dari spesifikasi TIA; 3) Hitung <em>Noise Equivalent Power</em> (NEP) di keluaran APD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pulsa $\tau_p = 3{,}0\text{ ns}$, dibutuhkan $B = 150\text{ MHz}$. Jika TIA memiliki $i_{n,\text{in}} = 2{,}5\text{ pA}/\sqrt{\text{Hz}}$, maka $\sigma_{\text{th}} = 2{,}5\times 10^{-12}\sqrt{1{,}5\times 10^8} = 30{,}6\text{ nA}$. Dengan $\mathcal{R}_0 = 0{,}9\text{ A/W}$ dan $M = 10$, sensitivitas minimum ($\text{SNR}=1$) berada di sekitar $3{,}40\text{ nW}$. Latihan: hitung kenaikan $\sigma_{\text{th}}$ jika $B$ naik ke $450\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain tata letak PCB dan stabilitas fasa penguat operasional dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menyuplai nilai $\sigma_{\text{th}}$ ke persamaan SNR Bab 1.E dan Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan APD berdiameter besar pada lebar pita ratusan MHz tanpa memperhitungkan lonjakan derau $C_d$ pada masukan TIA.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Pemulihan Saturasi dan Rentang Dinamis APD</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemulihan detektor APD setelah terkena pantulan retroreflektor kuat dan dampaknya terhadap titik tepat di belakang target [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p><em>Overload recovery time</em>; perubahan bentuk tepi turun pulsa; efek <em>ringing</em> dan <em>ghost shadow</em>; rangkaian klem (<em>clamping</em>) dan penguatan adaptif.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika arus foto melampaui arus saturasi TIA ($V_{\text{sat}}/R_f$), waktu pemulihan $t_{\text{rec}}$ menimbulkan zona buta spasial $\Delta R_{\text{blind}} = c\,t_{\text{rec}}/2$ di belakang objek reflektif [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji respons terhadap pulsa $1000\times$ ambang batas; 2) Ukur $t_{\text{rec}}$ hingga sinyal kembali ke $\pm 5\%$ garis dasar; 3) Terapkan peredam atau penyesuaian ambang dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika penguat mengalami saturasi dan butuh $t_{\text{rec}} = 40\text{ ns}$ untuk pulih, muncul zona buta sejauh $\Delta R_{\text{blind}} = c(40\times 10^{-9})/2 = 6{,}0\text{ m}$ tepat di belakang rambu jalan retroreflektif. Latihan: sebutkan dua strategi optik/elektronik untuk memendekkan zona buta ini.</p>
  <h4>Batas Cakupan</h4><p>Topologi rangkaian penguat logaritmik penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti fenomena retroreflektor dari Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengujian waktu pemulihan saturasi saat mengevaluasi prototipe lidar pada jarak dekat.</p>
  </details>
  <details>
  <summary><h3>E. Larik APD (Linear Array) vs Detektor Tunggal Berpindai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi akuisisi dan <em>crosstalk</em> optik/listrik pada larik APD linear multi-kanal [S-1].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi $1\times N$ kanal vertikal; jarak antar-piksel (<em>pitch</em>) dan <em>crosstalk</em>; arsitektur pemindaian 1D paralel; keunggulan laju bingkai dibanding titik tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Larik $N$-kanal menaikkan laju pengumpulan titik sebesar $N\times$ pada laju pengulangan laser yang sama, sekaligus membagi batas daya rata-rata per saluran [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sesuaikan <em>pitch</em> larik dengan sudut pisah vertikal $\Delta\theta_v = \text{pitch}/f$; 2) Periksa isolasi <em>crosstalk</em> optik/listrik ($<-25\text{ dB}$); 3) Verifikasi keseragaman penguatan antar-kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: larik APD $1\times 16$ ber-<em>pitch</em> $150\,\mu\text{m}$ di bidang fokus lensa $f = 60\text{ mm}$ menghasilkan jarak sudut antar-baris $\Delta\theta_v = 0{,}15/60 = 2{,}5\text{ mrad}$ ($0{,}143^\circ$). Latihan: hitung FOV vertikal total dari larik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi <em>chiplet</em> pengemasan 3D semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung sebelum masuk ke larik SPAD padat pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan variasi suhu sepanjang larik panjang sehingga saluran tepi memiliki sensitivitas berbeda dari saluran tengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Single-Photon Avalanche Diode (SPAD) dan Arsitektur Quenching</h2></summary>
<p><strong>Catatan:</strong> Menguraikan operasi mode Geiger di atas tegangan <em>breakdown</em>, <em>photon detection efficiency</em> (PDE), <em>dead time</em>, <em>afterpulsing</em>, <em>fill factor</em>, serta teknologi <em>3D-stacked BSI</em> [S-5].</p>
  <details>
  <summary><h3>A. Operasi Mode Geiger dan Photon Detection Efficiency (PDE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mode Geiger SPAD dari mode linear APD serta menghitung efisiensi deteksi foton total PDE [S-5].</p>
  <h4>Poin bahasan</h4><p>Tegangan lebih (<em>excess bias</em>) $V_E = V_{\text{bias}} - V_{br}$; probabilitas terpicu longsoran $P_T$; efisiensi kuantum eksternal $\text{EQE}$; faktor isi (<em>fill factor</em>) FF; perbandingan PDE Si $905\text{ nm}$ vs InGaAs $1550\text{ nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>SPAD dibias di atas $V_{br}$ sehingga satu pembawa muatan memicu longsoran mandiri (mode Geiger). Efisiensi deteksi adalah $\text{PDE}(\lambda, V_E) = \text{EQE}(\lambda)\cdot P_T(V_E)\cdot \text{FF}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $V_E$ untuk menyeimbangkan $P_T$ dan <em>dark count rate</em> (DCR); 2) Evaluasi penurunan EQE silikon di $905\text{ nm}$ ($\approx 15\%$–$35\%$ dengan lapisan absorpsi tebal); 3) Pastikan faktor isi FF diperhitungkan dalam anggaran tautan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPAD silikon dengan $\text{EQE} = 0{,}35$ pada $905\text{ nm}$, $P_T = 0{,}70$, dan $\text{FF} = 0{,}40$ memiliki $\text{PDE} = 9{,}8\%$. Pada daya pantul $P_r = 1\text{ nW}$, laju foton datang adalah $P_r\lambda/(hc) = 4{,}56\times 10^9\text{ foton/s}$ dan laju deteksi sebelum <em>dead time</em> adalah $446{,}5\text{ Mcount/s}$. Latihan: hitung kenaikan laju deteksi bila FF ditingkatkan ke $0{,}60$.</p>
  <h4>Batas Cakupan</h4><p>Rincian fisika pita energi <em>impact ionization</em> silikon murni dirujuk ke literatur semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan APD linear (Bab 13) menuju histogram foton TDC (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai EQE pabrik tanpa mengalikan <em>fill factor</em> FF sehingga prediksi jangkauan SPAD terlalu optimistis.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Quenching Pasif vs Aktif dan Dead Time</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mekanisme pemadaman longsoran serta dampak waktu mati (<em>dead time</em>) $t_d$ terhadap laju hitung maksimum [S-5].</p>
  <h4>Poin bahasan</h4><p><em>Passive quenching</em> dengan resistor balast $R_q$; <em>active quenching</em> dengan umpan balik MOSFET; waktu mati $t_d$ ($10$–$100\text{ ns}$); model tak-melumpuhkan (<em>non-paralyzable</em>) vs melumpuhkan (<em>paralyzable</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk SPAD <em>non-paralyzable</em> berwaktu mati $t_d$ dan laju foton efektif datang $n_{\text{in}}$, laju hitung terukur memenuhi $n_{\text{meas}} = \frac{n_{\text{in}}}{1 + n_{\text{in}} t_d}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih <em>active quenching</em> bila laju latar matahari tinggi agar $t_d$ pendek ($<15\text{ ns}$); 2) Hitung laju hitung jenuh $1/t_d$; 3) Evaluasi probabilitas SPAD siap sebelum pulsa laser tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPAD berwaktu mati $t_d = 20\text{ ns}$ menerima fluks latar efektif $n_{\text{in}} = 50\text{ Mcount/s}$. Laju terukur turun menjadi $n_{\text{meas}} = \frac{50\times 10^6}{1 + 1{,}0} = 25{,}0\text{ Mcount/s}$ ($50\%$ foton hilang!). Latihan: hitung laju terukur bila $t_d$ diperpendek menjadi $5\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Desain tata letak transistor VLQC tingkat sirkuit dirujuk ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyebab langsung distorsi <em>pile-up</em> pada histogram waktu di Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan SPAD <em>passive quenching</em> berwaktu mati panjang di bawah sinar matahari terik sehingga sensor terbutakan total.</p>
  </details>
  <details>
  <summary><h3>C. Dark Count Rate (DCR), Afterpulsing, dan Optical Crosstalk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi derau internal SPAD dan mekanisme pelepasan perangkap muatan serta emisi foton longsoran sekunder [S-5].</p>
  <h4>Poin bahasan</h4><p>Pembawa termal dan <em>band-to-band tunneling</em> pada DCR; probabilitas <em>afterpulsing</em> $P_{\text{ap}}$ akibat <em>deep-level traps</em>; <em>optical crosstalk</em> antar-piksel tetangga dan parit isolasi (DTI).</p>
  <h4>Definisi &amp; notasi</h4><p>DCR tumbuh secara eksponensial terhadap suhu (kira-kira berlipat ganda tiap kenaikan $8$–$10\text{ K}$), sementara <em>afterpulsing</em> berkurang saat $t_d$ diperpanjang [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur DCR dalam ruang gelap pada suhu operasi tertinggi ($85^\circ\text{C}$); 2) Bandingkan DCR terhadap laju hitung latar matahari $n_{\text{bg}}$; 3) Sisipkan isolasi parit dalam (<em>deep trench isolation</em>) untuk menekan <em>crosstalk</em> $<1\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SPAD silikon dengan $\text{DCR} = 1\text{ kcount/s}$ pada $25^\circ\text{C}$ akan naik sekitar $2^{6} = 64\times$ menjadi $64\text{ kcount/s}$ pada $85^\circ\text{C}$. Namun pada siang hari di luar ruangan, $n_{\text{bg}}$ sering mencapai $1$–$10\text{ Mcount/s}$ sehingga latar matahari tetap mendominasi. Latihan: kapan DCR menjadi faktor pembatas utama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kerusakan radiasi luar angkasa.</p>
  <h4>Keterkaitan</h4><p>Memengaruhi tingkat lantai derau pada ekstraksi puncak histogram Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan SPAD secara berlebihan untuk menekan DCR pada aplikasi luar ruangan yang sebenarnya dibatasi cahaya matahari.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur 3D-Stacked BSI SPAD dan Makropiksel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lompatan teknologi <em>backside illumination</em> (BSI) bertumpuk 3D untuk memaksimalkan <em>fill factor</em> dan mengintegrasikan logika TDC [S-5].</p>
  <h4>Poin bahasan</h4><p>Perbandingan FSI vs 3D-stacked BSI; sambungan <em>through-silicon via</em> (TSV) atau <em>hybrid bonding</em>; makropiksel $N\times N$ SPAD dengan TDC bersama [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menumpuk wafer sensor SPAD di atas wafer CMOS logika, seluruh rangkaian <em>quenching</em> dan TDC dipindahkan ke lapisan bawah sehingga <em>fill factor</em> melonjak dari $<5\%$ menjadi $30\%$–$50\%$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan ukuran makropiksel (misalnya $2\times 2$ atau $4\times 4$ SPAD) agar selaras dengan ukuran bintik lensa; 2) Evaluasi resolusi waktu TDC bersama (tipikal $30$–$100\text{ ps}$); 3) Verifikasi ketebalan lapisan absorpsi untuk $905\text{ nm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam literatur review SPAD dToF, larik BSI bertumpuk 3D $256\times 256$ pada <em>pitch</em> $9{,}18\,\mu\text{m}$ mencapai <em>fill factor</em> $50\%$ dengan TDC bersama berpresisi waktu $38\text{ ps}$ [S-5]. Latihan: konversi presisi waktu $38\text{ ps}$ menjadi ketidakpastian jarak satu foton $\sigma_R$.</p>
  <h4>Batas Cakupan</h4><p>Detail proses kimia <em>hybrid bonding</em> wafer tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran bintik lensa (Bab 12.B) dengan TDC dan koinsidensi foton (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Merancang larik SPAD FSI berresolusi tinggi sambil menaruh seluruh logika TDC di piksel sehingga area peka cahaya tersisa di bawah $5\%$.</p>
  </details>
  <details>
  <summary><h3>E. Timing Jitter SPAD dan Pengaruh terhadap Presisi Jarak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi ketidakpastian waktu intrinsik detektor SPAD (<em>FWHM jitter</em>) dan kontribusinya terhadap sebaran jarak total [S-5].</p>
  <h4>Poin bahasan</h4><p>Difusi pembawa dari daerah netral (<em>diffusion tail</em>); variansi <em>avalanche build-up</em>; penjumlahan kuadratik <em>jitter</em> laser, SPAD, dan TDC.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku waktu total satu foton adalah $\sigma_{t,\text{tot}} = \sqrt{\sigma_{\text{laser}}^2 + \sigma_{\text{SPAD}}^2 + \sigma_{\text{TDC}}^2}$, dan presisi rata-rata setelah $N_s$ foton sinyal turun menjadi $\sigma_{t,\text{tot}}/\sqrt{N_s}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur kurva <em>Instrument Response Function</em> (IRF) dengan pulsa pikodetik; 2) Ekstrak FWHM dan evaluasi ekor difusi lambat; 3) Hitung $\sigma_R = \frac{c\,\sigma_{t,\text{tot}}}{2\sqrt{N_s}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\sigma_{\text{laser}} = 80\text{ ps}$, $\sigma_{\text{SPAD}} = 60\text{ ps}$, dan $\sigma_{\text{TDC}} = 30\text{ ps}$, maka $\sigma_{t,\text{tot}} = 104{,}4\text{ ps}$. Untuk $N_s = 25$ foton sinyal, presisi waktu mencapai $20{,}9\text{ ps}$ atau $\sigma_R = 3{,}13\text{ mm}$. Latihan: berapa foton yang diperlukan agar $\sigma_R \le 1\text{ mm}$?</p>
  <h4>Batas Cakupan</h4><p>Ekor difusi asimetris harus ditangani dengan koreksi bias bentuk IRF pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung dalam analisis resolusi bin TDC di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>diffusion tail</em> saat menghitung sentroid histogram sehingga jarak tampak sedikit mundur pada target lemah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Time-to-Digital Converter (TDC), Histogram Foton, dan Efek Pile-Up</h2></summary>
<p><strong>Catatan:</strong> Membahas konversi waktu ke kode digital (TDC), pembangunan histogram waktu tempuh (TCSPC), distorsi <em>pile-up</em> akibat foton awal, dan supresi latar belakang koinsidensi [S-1][S-5].</p>
  <details>
  <summary><h3>A. Arsitektur TDC, Resolusi Bin, dan DNL/INL</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lebar bin waktu (LSB) TDC, rentang dinamis, dan kontribusi ketidakpastian kuantisasi terhadap presisi jarak [S-5].</p>
  <h4>Poin bahasan</h4><p>Penghitung kasar + interpolasi halus (<em>ring oscillator</em> atau <em>Vernier delay line</em>); <em>Least Significant Bit</em> $\Delta t_{\text{LSB}}$; galat diferensial (DNL) dan integral (INL); derau kuantisasi $\Delta t_{\text{LSB}}/\sqrt{12}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian kuantisasi seragam dari bin selebar $\Delta t_{\text{LSB}}$ adalah $\sigma_{\text{quant}} = \frac{\Delta t_{\text{LSB}}}{\sqrt{12}}$, setara $\sigma_{R,\text{quant}} = \frac{c\,\Delta t_{\text{LSB}}}{2\sqrt{12}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih $\Delta t_{\text{LSB}}$ sekitar $0{,}25$–$0{,}5\times$ dari $\sigma_{t,\text{tot}}$ sistem agar kuantisasi tidak mendominasi; 2) Tentukan jumlah bit $N_b$ agar rentang penuh melebihi $2R_{\max}/c$; 3) Kalibrasi DNL/INL memakai <em>code density test</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TDC beresolusi $\Delta t_{\text{LSB}} = 50\text{ ps}$ memiliki lebar bin jarak $7{,}49\text{ mm}$ dan $\sigma_{R,\text{quant}} = 2{,}16\text{ mm}$. Untuk $R_{\max} = 200\text{ m}$ ($\tau = 1{,}33\,\mu\text{s}$), dibutuhkan minimal $\lceil\log_2(1334/0{,}05)\rceil = 15\text{ bit}$. Latihan: hitung lebar bin dan bit minimum bila $\Delta t_{\text{LSB}} = 100\text{ ps}$ untuk $R_{\max} = 150\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Skema transistor CMOS sirkuit <em>delay line</em> dirujuk ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rantai sinyal dari keluaran SPAD (Bab 14) ke statistik histogram (Subbab 15.B).</p>
  <h4>Kesalahan umum</h4><p>Memakai TDC beresolusi $1\text{ ps}$ bersama laser berlebar pulsa $5\text{ ns}$, yang membuang daya dan memori tanpa memperbaiki presisi nyata.</p>
  </details>
  <details>
  <summary><h3>B. Statistik Poisson dan Pembangunan Histogram TCSPC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan distribusi kedatangan foton dalam bin waktu histogram <em>Time-Correlated Single-Photon Counting</em> (TCSPC) [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Distribusi Poisson $P(k) = \frac{\mu^k e^{-\mu}}{k!}$; probabilitas deteksi per pulsa $1 - e^{-\mu}$; rasio sinyal–latar (SBR) pada histogram; pencapaian puncak signifikan dari rata-rata $N_{\text{cyc}}$ siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam $N_{\text{cyc}}$ siklus laser, rata-rata hitungan sinyal pada bin target adalah $S = N_{\text{cyc}}\,p_s$ dan rata-rata latar per bin adalah $B = N_{\text{cyc}}\,p_b$, sehingga $\text{SNR}_{\text{hist}} = \frac{S}{\sqrt{S + B}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah foton sinyal $\mu_s$ dan latar $\mu_b$ per bin per siklus; 2) Tentukan $N_{\text{cyc}}$ agar $\text{SNR}_{\text{hist}} \ge 5$ (meminimalkan <em>false alarm</em>); 3) Gunakan <em>matched filter</em> selebar $\tau_p$ untuk menyatukan bin puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tiap siklus menghasilkan $\mu_s = 0{,}05$ foton sinyal dan $\mu_b = 0{,}005$ foton latar per bin, maka setelah $N_{\text{cyc}} = 1000$ siklus diperoleh $S = 50$, $B = 5$, dan $\text{SNR}_{\text{hist}} = 50/\sqrt{55} = 6{,}74$. Latihan: hitung $N_{\text{cyc}}$ minimum untuk $\text{SNR}_{\text{hist}} = 5$ bila $\mu_b$ naik menjadi $0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada rezim rendah foton ($\mu \ll 1$); pada rezim tinggi berlaku koreksi <em>pile-up</em> Subbab 15.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar ekstraksi jarak dari data hitungan foton pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menilai keandalan deteksi hanya dari rasio $S/B$ tanpa memperhitungkan fluktuasi Poisson $\sqrt{S+B}$ pada jumlah foton kecil.</p>
  </details>
  <details>
  <summary><h3>C. Efek Pile-Up (Photon First-Bias) dan Mitigasinya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bias maju jarak pada histogram akibat SPAD hanya mencatat foton pertama yang tiba dalam satu siklus laser [S-5].</p>
  <h4>Poin bahasan</h4><p>Rumus statistik kedatangan foton pertama $P_{\text{hist}}(i) = \left[1 - e^{-\mu_i}\right] \prod_{j < i} e^{-\mu_j}$; kebutaan terhadap target di belakang kabut/kaca; aturan praktis $\mu_{\text{tot}} \le 0{,}05$ vs teknik koreksi Coates.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rezim TCSPC klasik satu-kejadian per siklus, probabilitas tercatat di bin $i$ teredam oleh faktor bertahan $\exp\!\left(-\sum_{j<i}\mu_j\right)$, sehingga menggeser puncak ke waktu lebih awal (<em>pile-up bias</em>) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa total laju deteksi per siklus $\sum \mu_j$; 2) Jika $>0{,}1$, terapkan inversi Coates $\hat{\mu}_i = -\ln\!\left(1 - \frac{h_i}{N_{\text{cyc}} - \sum_{j<i} h_j}\right)$; 3) Atau gunakan arsitektur <em>multi-hit TDC</em> dan deteksi koinsidensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kabut tipis di depan target memberi $\mu_{\text{fog}} = 0{,}7$ sebelum target, maka peluang SPAD masih siap saat foton target tiba tinggal $e^{-0{,}7} = 49{,}7\%$. Bila $\mu_{\text{fog}} = 2{,}0$, peluangnya turun menjadi $13{,}5\%$. Latihan: hitung nilai $\mu_{\text{tot}}$ agar peredaman bertahan tidak lebih dari $5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail arsitektur DSP koreksi Coates di FPGA.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan <em>dead time</em> SPAD (Bab 14.B) dan latar belakang matahari (Bab 2.E).</p>
  <h4>Kesalahan umum</h4><p>Memproses histogram mentah dari target retroreflektif atau hujan lebat tanpa koreksi <em>pile-up</em> sehingga jarak bergeser beberapa sentimeter lebih dekat.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Koinsidensi Foton untuk Penolakan Latar Matahari</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan syarat kedatangan simultan $M$ foton dalam jendela koinsidensi sempit $\Delta t_c$ untuk menekan alarm palsu latar belakang [S-5].</p>
  <h4>Poin bahasan</h4><p>Arsitektur <em>M-of-N coincidence</em> dalam makropiksel SPAD; penurunan eksponensial laju alarm palsu $P_{\text{fa}} \propto p_b^M$; kompromi penurunan sensitivitas pada target redup.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N_{\text{spad}}$ detektor independen dengan probabilitas latar $p_b$ per jendela $\Delta t_c$, peluang memicu koinsidensi $M$-foton menurun tajam sebagai $\binom{N_{\text{spad}}}{M} p_b^M$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $p_b = n_{\text{bg}} \Delta t_c$ per SPAD; 2) Pilih ambang $M$ ($M=2$ atau $3$) agar laju pemicu palsu di bawah batas bandwidth TDC; 3) Pastikan $\mu_s$ pada makropiksel cukup tinggi untuk memenuhi koinsidensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu makropiksel memiliki $N_{\text{spad}} = 4$ dan $p_b = 0{,}01$ dalam jendela $\Delta t_c = 2\text{ ns}$, peluang latar acak memicu $M=1$ adalah $4\%$, tetapi untuk koinsidensi $M=2$ turun drastis menjadi $\binom{4}{2}(0{,}01)^2 = 0{,}06\%$ (reduksi $>66\times$). Latihan: hitung peluang untuk $M=3$.</p>
  <h4>Batas Cakupan</h4><p>Ambang koinsidensi adaptif berbasis pencahayaan ambien tidak diuraikan mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan alami bagi arsitektur makropiksel BSI 3D (Bab 14.D).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan ambang koinsidensi terlalu tinggi ($M \ge 4$) secara tetap sehingga target gelap berjarak jauh menghilang total.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Memori Histogram dan Kompresi Data di Chip</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis ukuran memori SRAM yang dibutuhkan oleh larik histogram SPAD 2D dan teknik <em>coarse-to-fine</em> / <em>ROI tracking</em> [S-5].</p>
  <h4>Poin bahasan</h4><p>Ukuran memori $N_{\text{px}} \times N_{\text{bin}} \times b_{\text{cnt}}$; <em>partial histogram</em> dua tahap (kasar lalu halus); penjejakan titik laser (<em>smart ROI</em>) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Histogram penuh dengan $N_{\text{bin}} = 4096$ dan pencacah $b_{\text{cnt}} = 12\text{ bit}$ membutuhkan $6\text{ kB}$ per piksel; untuk larik $256\times 256$ hal ini mencapai hampir $400\text{ MB}$ SRAM on-chip [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kebutuhan memori penuh; 2) Gunakan <em>coarse-to-fine</em> (misalnya 32 bin kasar lalu 64 bin halus di sekitar puncak); 3) Aktifkan <em>TDC sharing</em> pada piksel yang tersorot berkas laser saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan <em>zoom-in</em> 2 tahap ($64$ bin kasar + $64$ bin halus = $128$ bin), kebutuhan memori menyusut $4096/128 = 32\times$ dari $6\text{ kB}$ menjadi hanya $192\text{ B}$ per piksel, memungkinkan integrasi penuh di satu chip CMOS. Latihan: hitung total memori larik $128\times 64$ dengan skema 128 bin dan pencacah 10 bit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kompresi lossless antarmuka Ethernet/MIPI.</p>
  <h4>Keterkaitan</h4><p>Menutup blok deteksi foton tunggal dan beralih ke deteksi koheren seimbang (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan histogram penuh per piksel tanpa menyadari biaya area silikon SRAM mendominasi ukuran chip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Deteksi Koheren Seimbang, Derau Shot, dan Batas Deteksi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menguraikan penguatan heterodin oleh osilator lokal (LO), penolakan derau intensitas relatif (RIN) melalui <em>balanced photodetection</em>, dan batas kuantum SNR pada lidar koheren [S-1].</p>
  <details>
  <summary><h3>A. Penguatan Heterodin dan Balanced Photodetection</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan arus selisih dari pencampur $2\times 2$ dan pasangan fotodioda seimbang pada penerima FMCW [S-1].</p>
  <h4>Poin bahasan</h4><p>Pencampur optik $50/50$; dua keluaran berfase berlawanan ($I_1, I_2$); peniadaan komponen DC dan derau RIN laser LO; penguatan heterodin sebanding dengan $\sqrt{P_{\text{LO}} P_r}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penerima seimbang ideal dengan responsivitas $\mathcal{R}$, arus selisih adalah $i_{\text{diff}}(t) = 2\mathcal{R}\sqrt{P_{\text{LO}} P_r}\cos(2\pi f_b t + \phi_0)$, sedangkan komponen DC dan derau RIN sefase saling meniadakan [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan kedua fotodioda memiliki responsivitas dan panjang jalur RF simetris; 2) Ukur <em>Common-Mode Rejection Ratio</em> (CMRR) minimum $>25\text{ dB}$; 3) Pastikan $P_{\text{LO}}$ cukup besar agar derau <em>shot</em> LO melampaui derau termal TIA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $P_{\text{LO}} = 2{,}0\text{ mW}$ dan $P_r = 1{,}0\text{ pW}$ ($\mathcal{R} = 0{,}90\text{ A/W}$), amplitudo arus AC sinyal mencapai $2(0{,}90)\sqrt{2\times 10^{-3}\cdot 10^{-12}} = 80{,}5\text{ nA}$ — penguatan efektif sekitar $44{,}7\times 10^3$ kali dibanding arus foto sinyal langsung ($0{,}9\text{ pA}$)! Latihan: berapa arus AC bila $P_r = 100\text{ pW}$?</p>
  <h4>Batas Cakupan</h4><p>Ketidakcocokan polarisasi sinyal terhadap LO dibahas pada Subbab 16.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemrosesan sinyal FMCW dari Bab 6–7 dan linearisasi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kesimetrian jalur serat/RF pada kedua lengan fotodioda sehingga CMRR jatuh dan derau RIN mendominasi.</p>
  </details>
  <details>
  <summary><h3>B. Batas Derau Shot Kuantum (SQL) pada Deteksi Koheren</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus SNR terbatas derau <em>shot</em> (<em>shot-noise-limited</em>) dan membuktikan sensitivitas satu foton per mode [S-1].</p>
  <h4>Poin bahasan</h4><p>Varians derau <em>shot</em> LO $\sigma_{\text{shot}}^2 = 2q\mathcal{R} P_{\text{LO}} B$; daya sinyal rata-rata $\langle i_{\text{diff}}^2\rangle = 2\mathcal{R}^2 P_{\text{LO}} P_r$; independensi SNR terhadap $P_{\text{LO}}$ saat derau LO dominan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam rezim derau <em>shot</em> LO dominan, $\text{SNR}_{\text{coh}} = \frac{2\mathcal{R}^2 P_{\text{LO}} P_r}{2q\mathcal{R} P_{\text{LO}} B} = \frac{\eta_q P_r}{h\nu B} = \eta_q N_{\text{ph}}$ (jumlah foton sinyal yang terdeteksi dalam waktu integrasi $1/B$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung syarat daya LO minimum agar $\sigma_{\text{shot}}^2 \ge 10\,\sigma_{\text{th}}^2$; 2) Evaluasi $\text{SNR}_{\text{coh}} = \eta_q P_r/(h\nu B)$; 3) Bandingkan dengan SNR deteksi langsung pada $P_r$ sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 1550\text{ nm}$ ($h\nu = 1{,}282\times 10^{-19}\text{ J}$), $\eta_q = 0{,}72$ ($\mathcal{R}=0{,}90\text{ A/W}$), $B = 100\text{ kHz}$ (setara $T_c = 10\,\mu\text{s}$), dan $P_r = 10\text{ pW}$, diperoleh $\text{SNR}_{\text{coh}} = \frac{0{,}72\times 10^{-11}}{(1{,}28\times 10^{-19})(10^5)} = 561{,}8$ ($+27{,}5\text{ dB}$). Latihan: hitung $P_r$ minimum untuk $\text{SNR}_{\text{coh}} = 10\text{ dB}$ pada $T_c = 10\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Keadaan cahaya terkompresi (<em>squeezed light</em>) untuk melampaui SQL dibahas di cabang Optika Kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kinerja tertinggi lidar FMCW dibanding APD (Bab 13) dan SPAD (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan daya LO melebihi ambang <em>shot-noise-limited</em> dengan anggapan SNR akan naik tak terbatas, padahal $P_{\text{LO}}$ saling meniadakan dalam rasio SNR.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Derau Termal, Ketidakseimbangan CMRR, dan Anggaran Derau</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya LO optimal yang memaksimalkan SNR saat terdapat derau termal penguat dan RIN residual laser [S-1].</p>
  <h4>Poin bahasan</h4><p>Tiga kontribusi derau: termal (konstan), <em>shot</em> ($\propto P_{\text{LO}}$), dan RIN residual ($\propto P_{\text{LO}}^2/\text{CMRR}$); nilai optimal $P_{\text{LO,opt}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total varians derau adalah $\sigma_{\text{tot}}^2 = \sigma_{\text{th}}^2 + 2q\mathcal{R} P_{\text{LO}} B + \frac{\text{RIN}}{\text{CMRR}} (\mathcal{R} P_{\text{LO}})^2 B$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $\sigma_{\text{th}}^2$ dari TIA dan $\text{RIN}$ laser; 2) Evaluasi $\text{SNR}(P_{\text{LO}})$ pada rentang $0{,}1$–$10\text{ mW}$; 3) Pilih $P_{\text{LO}}$ tepat di titik puncak kurva SNR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\text{RIN} = -140\text{ dBc/Hz}$ ($10^{-14}\text{ Hz}^{-1}$), $\text{CMRR} = 30\text{ dB}$ ($10^3$), dan $\sigma_{\text{th}}^2 = 10^{-16}\text{ A}^2$ ($B=10\text{ MHz}$), derau RIN residual akan mulai menyamai derau <em>shot</em> ketika $P_{\text{LO}} \approx \frac{2q\cdot \text{CMRR}}{\mathcal{R}\cdot \text{RIN}} \approx 35{,}6\text{ mW}$, jauh di atas kebutuhan tipikal $1$–$3\text{ mW}$. Latihan: hitung ulang titik silang tersebut bila CMRR memburuk menjadi $10\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan penguat diferensial transimpedansi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas amplitudo sumber (Bab 9) dengan kinerja penerima seimbang.</p>
  <h4>Kesalahan umum</h4><p>Memilih daya LO terlalu besar untuk menenggelamkan derau termal tanpa memeriksa batas saturasi fotodioda dan derau RIN.</p>
  </details>
  <details>
  <summary><h3>D. Keanekaragaman Polarisasi dan Pemulihan Sinyal Depolarisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi kehilangan sinyal koheren akibat rotasi atau depolarisasi acak pantulan target kasar [S-1].</p>
  <h4>Poin bahasan</h4><p>Ketergantungan amplitudo <em>beat</em> pada $\cos\psi$ (sudut polarisasi sinyal vs LO); <em>polarization-diversity receiver</em> (PDR) dengan <em>PBS</em>; penggabungan <em>maximal ratio combining</em> (MRC).</p>
  <h4>Definisi &amp; notasi</h4><p>Pantulan dari target difus kasar sering terdepolarisasi total sehingga komponen polarisasi tunggal rata-rata kehilangan $50\%$ daya ($3\text{ dB}$), dan pada kasus terburuk dapat hilang total [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan sinyal terima ke dua polarisasi ortogonal (TE dan TM) menggunakan <em>Polarizing Beam Splitter</em> (PBS); 2) Campurkan masing-masing dengan LO berpolarisasi sama; 3) Jumlahkan daya spektral $|Z_{\text{TE}}(f)|^2 + |Z_{\text{TM}}(f)|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kanal polarisasi tunggal, target logam berputar dapat menjatuhkan $|\cos\psi|$ hingga nol (<em>polarization fading</em>). Dengan PDR dua kanal, daya gabungan $\cos^2\psi + \sin^2\psi = 1$ menghilangkan risiko <em>fading</em> total (dengan penalti derau $\approx 1{,}5\text{ dB}$ akibat penggabungan non-koheren). Latihan: sebutkan satu jenis target nyata yang sangat mendepolarisasi cahaya $1550\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas polarimetri Stokes penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pantulan target (Bab 3.A) untuk lidar koheren.</p>
  <h4>Kesalahan umum</h4><p>Merancang lidar FMCW mobil dengan polarisasi tunggal tanpa memperhitungkan hilangnya pantulan dari permukaan yang terdepolarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Efek Bintik (Speckle) dan Strategi Perataan Multi-Chirp</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis statistik fluktuasi daya sinyal <em>beat</em> FMCW akibat <em>speckle</em> ($M=1$) dan mitigasi melalui perataan lintasan atau panjang gelombang [S-1].</p>
  <h4>Poin bahasan</h4><p>Distribusi Rayleigh amplitudo / eksponensial daya; probabilitas <em>dropout</em> di bawah ambang deteksi; perataan spasial/spektral antar-sapuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu sel bintik ($M=1$), probabilitas daya pantul jatuh di bawah fraksi $\alpha$ dari rata-ratanya adalah $P(P_r < \alpha\bar{P}_r) = 1 - e^{-\alpha}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung marjin <em>speckle fade</em> yang diperlukan untuk probabilitas deteksi $P_d \ge 90\%$ ($-\ln 0{,}9 \approx 0{,}105$, rugi $\approx 9{,}8\text{ dB}$!); 2) Terapkan perataan multi-sapuan jika target bergerak atau frekuensi digeser; 3) Sesuaikan ambang CFAR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menjaga peluang deteksi $P_d = 95\%$ pada satu sapuan ber-<em>speckle</em> ($M=1$), nilai ambang harus ditempatkan pada fraksi $\alpha = -\ln(0{,}95) = 0{,}051$ dari rata-rata — setara penalti marjin daya $12{,}9\text{ dB}$. Latihan: hitung penalti marjin jika target hanya menuntut $P_d = 80\%$.</p>
  <h4>Batas Cakupan</h4><p>Statistik K-distribution untuk turbulensi kuat di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan derau bintik (Bab 3.D) dengan deteksi puncak CFAR pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merancang anggaran tautan FMCW tanpa memasukkan penalti <em>speckle fade</em> sehingga jangkauan nyata di lapangan meleset jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemrosesan Sinyal Jarak, Full-Waveform, dan Ekstraksi Puncak Ganda</h2></summary>
<p><strong>Catatan:</strong> Membahas konversi sinyal mentah (pulsa analog, histogram SPAD, atau spektrum FFT) menjadi koordinat jarak akurat dengan ketahanan terhadap derau, kabut, dan pantulan ganda [S-1][S-3].</p>
  <details>
  <summary><h3>A. Matched Filtering dan Korelasi Silang Optimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan filter kecocokan (<em>matched filter</em>) untuk memaksimumkan SNR sinyal pulsa sebelum penentuan posisi waktu [S-1].</p>
  <h4>Poin bahasan</h4><p>Respons impuls $h(t) = s^*(-t)$; konvolusi dengan bentuk pulsa referensi IRF; perbandingan <em>matched filter</em> vs perataan bergerak sederhana; peningkatan ketajaman puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut teorema filter kecocokan, untuk derau putih aditif, filter linier yang memaksimumkan SNR puncak adalah replika terbalik waktu dari bentuk pulsa sinyal pancar $h(t) = s(T - t)$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Rekam bentuk pulsa pancar/IRF; 2) Lakukan korelasi silang digital (atau melalui FFT) antara sinyal terima dan IRF; 3) Temukan posisi maksimum puncak keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pulsa Gaussian berlebar $\sigma_t = 1{,}0\text{ ns}$, <em>matched filter</em> berupa Gaussian selebar sama menyaring derau frekuensi tinggi di luar pita sinyal sekaligus menjaga posisi puncak tetap simetris tanpa bias fasa. Latihan: jelaskan mengapa filter rata-rata persegi (<em>boxcar</em>) yang terlalu lebar merusak kemampuan memisahkan dua pantulan berjarak dekat.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sinyal terisolasi pada derau aditif stasioner.</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap pra-pemrosesan sebelum CFAR (Subbab 17.B) dan dekomposisi Gaussian (Subbab 17.C).</p>
  <h4>Kesalahan umum</h4><p>Melakukan pencarian puncak langsung pada sinyal mentah tanpa penyaringan kecocokan sehingga lonjakan derau tunggal memicu titik hantu.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Ambang Adaptif CFAR (Constant False Alarm Rate)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang algoritma CA-CFAR dan OS-CFAR untuk menjaga laju alarm palsu tetap konstan di tengah perubahan latar belakang [S-1].</p>
  <h4>Poin bahasan</h4><p>Sel uji (CUT), sel pelindung (<em>guard cells</em>), dan jendela referensi; perbandingan <em>Cell-Averaging</em> (CA-CFAR) vs <em>Ordered-Statistic</em> (OS-CFAR); faktor skala ambang $T_{\text{cfar}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada CA-CFAR dengan $N_r$ sel referensi derau eksponensial, faktor ambang untuk probabilitas alarm palsu $P_{\text{fa}}$ adalah $\alpha_{\text{cfar}} = N_r \left(P_{\text{fa}}^{-1/N_r} - 1\right)$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $P_{\text{fa}}$ target (misalnya $10^{-6}$ per sel); 2) Pilih jumlah sel referensi $N_r$ dan sel pelindung di sekitar CUT; 3) Hitung ambang lokal $T = \alpha_{\text{cfar}} \cdot \bar{x}_{\text{ref}}$ dan uji $x_{\text{CUT}} > T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $N_r = 16$ dan $P_{\text{fa}} = 10^{-6}$, faktor skala CA-CFAR adalah $\alpha_{\text{cfar}} = 16(10^{6/16} - 1) = 21{,}94$ (sekitar $13{,}4\text{ dB}$ di atas tingkat derau lokal). Latihan: mengapa OS-CFAR lebih unggul saat dua target berdiri berdekatan?</p>
  <h4>Batas Cakupan</h4><p>Optimasi paralel GPU/FPGA untuk CFAR 2D berada pada Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Digunakan baik untuk dToF (Bab 4), histogram SPAD (Bab 15), maupun spektrum FFT FMCW (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ambang tegangan tetap pada lidar luar ruangan sehingga perubahan terik matahari memicu jutaan titik palsu.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi Full-Waveform dan Ekstraksi Multi-Echo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan sinyal pantulan bertumpuk dari kanopi, kaca, atau kabut melalui pencocokan komponen Gaussian jamak [S-3].</p>
  <h4>Poin bahasan</h4><p>Model jumlah Gaussian $y(t) = b_0 + \sum_{k=1}^{K} A_k \exp\!\left[-\frac{(t-\mu_k)^2}{2\sigma_k^2}\right]$; estimasi kuadrat terkecil non-linier (Levenberg–Marquardt); atribut tambahan: lebar pulsa dan energi pantulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi puncak $\mu_k$ memberikan jarak $R_k = c\mu_k/2$, sementara lebar $\sigma_k$ mendeteksi kemiringan atau kekasaran target dan integral $\sqrt{2\pi}A_k\sigma_k$ menyatakan energi pantul terintegrasi [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi jumlah komponen $K$ melalui puncak turunan kedua atau dekonvolusi Richardson–Lucy; 2) Inisialisasi parameter $(A_k, \mu_k, \sigma_k)$; 3) Optimasi non-linier hingga residu mendekati tingkat derau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa pantul kanopi hutan sering menunjukkan dua puncak terpisah $12\text{ ns}$ ($1{,}8\text{ m}$). Dekomposisi Gaussian mengekstrak puncak pertama (daun atas), puncak tengah (dahan), dan puncak terakhir (tanah) secara presisi. Latihan: sebutkan manfaat informasi lebar pulsa $\sigma_k$ dalam membedakan aspal datar dari semak.</p>
  <h4>Batas Cakupan</h4><p>Format file standar industri seperti LAS/LAZ gelombang penuh hanya dirujuk secara ringkas [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjawab tantangan transparansi parsial dan kemiringan dari Bab 3.C dan 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai maksimum global tunggal pada gelombang pantul penuh di area hutan sehingga seluruh elevasi tanah hilang.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Puncak Sub-Bin dengan Interpolasi Parabolik dan Sentroid</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan presisi penentuan lokasi puncak melampaui lebar bin sampling ADC/TDC/FFT [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Interpolasi parabolik 3 titik (pada skala logaritma untuk Gaussian); estimator pusat massa (<em>centroid</em>) berbobot energi; bias kuantisasi akibat pemotongan jendela.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiga sampel di sekitar puncak $(y_{-1}, y_0, y_{+1})$ dalam domain logaritma pulsa Gaussian, pergeseran sub-bin adalah $\delta = \frac{1}{2}\frac{\ln y_{-1} - \ln y_{+1}}{\ln y_{-1} - 2\ln y_0 + \ln y_{+1}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Deteksi indeks bin puncak diskret $k_0$; 2) Ambil nilai tetangga $k_0 - 1$ dan $k_0 + 1$; 3) Hitung $\delta \in (-0{,}5, +0{,}5)$ dan laporkan posisi akhir $(k_0 + \delta)\Delta t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bin ADC selebar $1{,}0\text{ ns}$ ($15\text{ cm}$) mencatat nilai log-amplitudo $(-0{,}35, 0{,}00, -0{,}15)$, maka $\delta = \frac{1}{2}\frac{-0{,}35 - (-0{,}15)}{-0{,}35 - 0 + (-0{,}15)} = 0{,}20$ bin ($+0{,}20\text{ ns}$ atau $+3{,}0\text{ cm}$). Latihan: hitung $\delta$ bila sinyal simetris ($y_{-1} = y_{+1}$).</p>
  <h4>Batas Cakupan</h4><p>Pada SNR sangat rendah, interpolasi parabolik dapat memperbesar varians jika jendela melampaui lebar pulsa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas lebar bin TDC (Bab 15.A) dengan CRLB jarak (Bab 4.B).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan jarak langsung ke indeks bin integer sehingga timbul pola garis undak-undak (<em>staircase quantization</em>) pada dinding rata.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Titik Derau Hujan, Kabut, dan Debu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pantulan partikel atmosfer jarak dekat dari objek padat nyata melalui gabungan ciri intensitas, lebar pulsa, dan konsistensi spasial [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Perilaku intensitas rendah dan lebar pulsa abnormal pada tetes air; pemanfaatan <em>last return</em>; penyaringan statistik tetangga terdekat (SOR).</p>
  <h4>Definisi &amp; notasi</h4><p>Pantulan tetes kabut menghasilkan puncak awal lemah yang diikuti oleh ekor energi terdifusi, berbeda dari objek padat yang memiliki puncak tajam dan reflektansi koheren secara spasial [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan filter rasio intensitas–jarak $I\cdot R^2$ untuk mengisolasi partikel berreflektansi sangat rendah; 2) Periksa konsistensi puncak ganda (jika ada puncak belakang kuat, kemungkinan depan adalah hujan); 3) Gunakan filter radius/tetangga untuk membuang titik terpencil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah tetes hujan di $R = 5\text{ m}$ mungkin memantulkan sinyal setara target $\rho = 0{,}5\%$ yang masih terdeteksi karena $1/R^2$ sangat besar, namun nilai $I\cdot R^2$ jauh di bawah ambang minimum objek jalan ($5\%$). Latihan: jelaskan risiko membuang seluruh titik ber-<em>intensitas</em> rendah tanpa memeriksa jarak dan ukuran objek.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi titik berbasis jaringan saraf tiruan dibahas pada Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan model hamburan Mie (Bab 2.C) dengan kualitas awan titik akhir (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik gelap secara agresif hingga ban karet mobil berwarna hitam atau rambu tertutup lumpur ikut terhapus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kalibrasi Radiometrik, Boresight, dan Ketidakpastian Awan Titik</h2></summary>
<p><strong>Catatan:</strong> Menguraikan prosedur kalibrasi sistematis agar awan titik lidar akurat secara geometris maupun radiometris: sudut <em>boresight</em>, <em>lever arm</em>, normalisasi intensitas, serta anggaran ketidakpastian ISO/GUM [S-3].</p>
  <details>
  <summary><h3>A. Kalibrasi Boresight dan Lever Arm pada Sistem Berpindai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan transformasi koordinat kaku antara sumbu sensor lidar, IMU, dan pusat referensi platform [S-3].</p>
  <h4>Poin bahasan</h4><p>Matriks rotasi <em>boresight</em> ($\Delta\omega, \Delta\phi, \Delta\kappa$); vektor translasi <em>lever arm</em> $(l_x, l_y, l_z)$; efek pergeseran sudut terhadap kesalahan posisi linier $R\Delta\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat titik global memenuhi $\mathbf{X}_g = \mathbf{X}_{\text{GNSS}} + \mathbf{R}_{\text{nav}}\left[\mathbf{l} + \mathbf{R}_{\text{bs}}\mathbf{r}_{\text{lidar}}\right]$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur <em>lever arm</em> secara fisik dengan presisi milimeter; 2) Lakukan pemindaian lintasan silang/berlawanan di atas bidang datar atau target bola referensi; 3) Selesaikan sudut <em>boresight</em> dengan minimisasi residu bidang antar-lintasan (<em>strip adjustment</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan sudut <em>boresight</em> hanya $\Delta\theta = 0{,}05^\circ$ ($0{,}873\text{ mrad}$) menyebabkan pergeseran posisi titik sebesar $R\Delta\theta = 8{,}7\text{ cm}$ pada jarak $100\text{ m}$ dan $0{,}87\text{ m}$ pada pemetaan udara ketinggian $1000\text{ m}$. Latihan: hitung toleransi sudut <em>boresight</em> maksimum agar galat posisi di $R = 500\text{ m}$ tidak melebihi $10\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan navigasi inersia GNSS/INS mendalam dirujuk ke literatur geodesi [S-3].</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kesalahan geometris gerak yang diuraikan di Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>boresight</em> setelah melepas-pasang unit lidar dari dudukan kendaraan atau wahana udara.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Jarak Nol (Range Offset), Skala, dan Walk Error</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkarakterisasi dan menghilangkan bias jarak konstan, galat faktor skala, serta bias amplitudo pada rel optik terkalibrasi [S-3].</p>
  <h4>Poin bahasan</h4><p>Offset internal jalur optik/elektronik $R_0$; penyimpangan indeks bias grup/osilator jam sebagai faktor skala $s_R$; tabel koreksi <em>walk error</em> lintas panel reflektansi ($5\%$–$90\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Model koreksi jarak terukur berbentuk $R_{\text{cal}} = s_R R_{\text{meas}} - R_0 - f_{\text{walk}}(I_{\text{meas}})$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur jarak ke panel referensi tersertifikasi pada minimal 5 posisi sepanjang rentang kerja; 2) Fit regresi linear untuk memperoleh $s_R$ dan $R_0$; 3) Ulangi pada reflektansi $5\%, 20\%, 50\%, 90\%$ untuk memetakan kurva $f_{\text{walk}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila panjang jalur serat internal ditambah keterlambatan TIA memberi tunda total $6{,}0\text{ ns}$, seluruh jarak terbaca meleset $+0{,}90\text{ m}$ sebelum dikurangi $R_0$. Latihan: jelaskan bagaimana pergeseran suhu osilator kristal $50\text{ ppm}$ memengaruhi jarak terukur pada $R = 2\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar sertifikasi laboratorium metrologi nasional.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti bias <em>walk error</em> analog dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi jarak hanya di satu posisi pendek ($3\text{ m}$) sehingga galat skala $s_R$ tidak terdeteksi hingga jarak jauh.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi dan Normalisasi Intensitas Radiometrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah nilai intensitas mentah menjadi reflektansi target terkalibrasi dengan mengoreksi jarak, sudut datang, dan pelemahan atmosfer [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Normalisasi terhadap $R^2$, $1/\cos\theta_i$, dan $e^{2\gamma R}$; fungsi tumpang tindih jarak dekat $O(R)$; koreksi respons non-linier detektor/AGC.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari persamaan jarak target terluas (Bab 1.C), reflektansi terestimasi memenuhi $\hat{\rho} = C_{\text{cal}} \frac{P_r R^2}{O(R) T_a^2 \cos\theta_i}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur konstanta kalibrasi $C_{\text{cal}}$ memakai panel Spectralon berreflektansi diketahui; 2) Estimasi vektor normal permukaan lokal untuk $\cos\theta_i$; 3) Koreksi pelemahan atmosfer $T_a^2$ pada lintasan panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua petak aspal identik ($\rho = 0{,}15$) di $R_1 = 20\text{ m}$ dan $R_2 = 60\text{ m}$ menghasilkan daya pantul mentah berselisih $9\times$ ($9{,}5\text{ dB}$). Setelah dikalikan $R^2$, keduanya memberi nilai reflektansi konsisten $\hat{\rho} \approx 0{,}15$. Latihan: hitung galat reflektansi bila sudut datang $\theta_i = 45^\circ$ diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Koreksi penuh BRDF anisotropik khusus material mengilap berada di luar koreksi standar.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1.C, Bab 2.A, Bab 3.A, dan Bab 12.A ke dalam produk data awan titik.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka intensitas mentah untuk membedakan marka jalan dari aspal tanpa mengoreksi jarak $R^2$.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Ketidakpastian Awan Titik Gabungan (Metode GUM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel anggaran ketidakpastian 3D dari seluruh sumber galat acak dan sistematis sesuai kerangka perambatan galat standar [S-3].</p>
  <h4>Poin bahasan</h4><p>Sumber galat: jarak $\sigma_R$, sudut enkoder $\sigma_\theta, \sigma_\phi$, <em>boresight</em> $\sigma_{\text{bs}}$, dan posisi navigasi $\sigma_{\text{nav}}$; matriks kovarians titik 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian posisi gabungan memenuhi $\sigma_{\text{pos}}^2 = \sigma_{\text{nav}}^2 + \sigma_R^2 + R^2(\sigma_\theta^2 + \sigma_{\text{bs}}^2)$ (untuk komponen radial dan lintas-lintasan yang tak berkorelasi) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar setiap komponen ketidakpastian standar Tipe A (statistik) dan Tipe B (spesifikasi); 2) Evaluasi koefisien sensitivitas parsial; 3) Jumlahkan secara kuadratik untuk memperoleh ketidakpastian gabungan $u_c$ dan diperluas $U = 2u_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $R = 100\text{ m}$, bila $\sigma_R = 2\text{ cm}$, $\sigma_\theta = 0{,}3\text{ mrad}$ ($3\text{ cm}$), $\sigma_{\text{bs}} = 0{,}4\text{ mrad}$ ($4\text{ cm}$), dan $\sigma_{\text{nav}} = 2\text{ cm}$, maka $u_c = \sqrt{2^2 + 3^2 + 4^2 + 2^2} = 5{,}74\text{ cm}$ ($U = 11{,}49\text{ cm}$ pada kepercayaan $\approx 95\%$). Latihan: komponen mana yang mendominasi bila jarak diperpanjang ke $300\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perambatan korelasi antar-titik pada SLAM.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh sumber galat dari Bab 4, 7, 10, 14, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh galat secara linier alih-alih kuadratik sehingga anggaran terlalu pesimistis, atau sebaliknya hanya melaporkan $\sigma_R$.</p>
  </details>
  <details>
  <summary><h3>E. Target Uji Lapangan dan Validasi Kinerja End-to-End</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang protokol pengujian kinerja lidar terukur: jangkauan deteksi $\rho = 10\%$, presisi, akurasi, dan ketahanan kabut/matahari [S-1][S-3].</p>
  <h4>Poin bahasan</h4><p>Target panel Lambertian $10\%, 50\%, 90\%$; pengujian di luar ruangan saat iluminasi $100\text{ klux}$; metrik <em>probability of detection</em> ($P_d$) dan <em>false alarm rate</em> (FAR).</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja sistem dinyatakan valid bila pada target uji $\rho = 10\%$ di jarak nominal $R_{\text{spec}}$, tercapai $P_d \ge 90\%$, $\sigma_R \le \sigma_{\text{spec}}$, dan FAR di bawah batas ambang [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan panel uji datar tegak lurus sumbu berkas di jarak $10\text{ m}$ hingga $R_{\text{spec}}$; 2) Ukur $100$ bingkai per titik; 3) Catat bias rata-rata, simpangan baku $1\sigma$, dan rasio titik hilang (<em>dropout rate</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dari $100$ bingkai pada panel $\rho=10\%$ di $R = 200\text{ m}$ terdapat $94$ deteksi dalam jendela $\pm 10\text{ cm}$ terhadap <em>total station</em> referensi, maka $P_d = 94\%$ dan memenuhi syarat standar minimum. Latihan: sebutkan dua kondisi lingkungan yang wajib dicatat dalam lembar uji lapangan.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kejut getaran mekanis dan IP69K otomotif berada di luar cakupan fisika optik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju verifikasi keselamatan mata di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menguji jangkauan lidar hanya pada dinding putih $\rho=80\%$ di dalam ruangan lalu mengklaim spesifikasi sama untuk jalan aspal siang hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Keselamatan Mata Laser (IEC 60825-1), Kepatuhan, dan Arsitektur Sistem Terpadu</h2></summary>
<p><strong>Catatan:</strong> Membahas klasifikasi keselamatan laser IEC 60825-1:2014, perbandingan MPE pada $905\text{ nm}$ vs $1550\text{ nm}$, perhitungan AEL sistem terpindai, serta studi desain sistem terpadu [S-1][S-2][S-4].</p>
  <details>
  <summary><h3>A. Klasifikasi Kelas Laser IEC 60825-1 dan Konsep MPE / AEL</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas emisi dapat diakses (<em>Accessible Emission Limit</em>, AEL) dan paparan maksimum yang diizinkan (MPE) untuk sertifikasi Kelas 1 [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi Kelas 1, 1M, 2, 3R, 3B, 4 menurut IEC 60825-1:2014; diameter apertur ukur $7\text{ mm}$ (pupil mata gelap); basis waktu paparan (100 s untuk IR); konsep <em>most restrictive condition</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu produk lidar memenuhi <strong>Kelas 1</strong> apabila radiasi yang dapat diakses melalui apertur ukur standar ($7\text{ mm}$ untuk penglihatan langsung pada kondisi dasar) tidak melebihi AEL Kelas 1 dalam kondisi operasi maupun kegagalan tunggal yang wajar [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi rentang panjang gelombang $\lambda$ dan profil pulsa ($t_p, f_r$); 2) Hitung energi atau daya yang masuk ke apertur $7\text{ mm}$ pada jarak evaluasi standar ($100\text{ mm}$ atau paling ketat); 3) Bandingkan terhadap tiga kriteria pulsa IEC 60825-1 (pulsa tunggal, rata-rata, dan reduksi $C_5$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pengoperasian kontinu (CW) sumber kecil pada $\lambda = 1550\text{ nm}$, batas tipikal Kelas 1 IEC 60825-1:2014 berada di sekitar $10\text{ mW}$, jauh lebih tinggi daripada $\approx 0{,}39\text{ mW}$ pada cahaya tampak $500$–$700\text{ nm}$ [S-4]. Latihan: sebutkan mengapa kondisi kegagalan motor pemindai wajib dianalisis pada sertifikasi Kelas 1.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan hukum regional (misalnya FDA 21 CFR 1040.10 di AS atau regulasi UNECE) perlu dirujuk langsung ke teks otoritas setempat.</p>
  <h4>Keterkaitan</h4><p>Mengunci batas daya pemancar yang diperkenalkan di Bab 1.F dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laser berlabel Kelas 1 otomatis aman untuk semua kondisi pembongkaran penutup pelindung.</p>
  </details>
  <details>
  <summary><h3>B. Fisika Keselamatan Retina (905 nm) vs Kornea (1550 nm)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme cedera biologis mata pada pita NIR dekat ($400$–$1400\text{ nm}$) terhadap pita SWIR ($>1400\text{ nm}$) [S-4].</p>
  <h4>Poin bahasan</h4><p>Fokus lensa mata pada retina di $905\text{ nm}$ (penguatan iradiansi $\sim 10^5\times$); absorpsi air kornea dan cairan mata pada $1550\text{ nm}$; risiko luka bakar kornea/katarak bila daya $1550\text{ nm}$ melampaui MPE; keamanan sensor kamera CMOS/CCD.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\lambda = 905\text{ nm}$, cahaya menembus kornea dan difokuskan lensa mata ke bintik retina $\sim 20\,\mu\text{m}$ sehingga energi kecil sudah berbahaya; pada $\lambda = 1550\text{ nm}$, koefisien absorpsi air tinggi menahan energi di kornea sehingga batas Kelas 1 jauh lebih longgar — namun tetap terbatas [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi risiko retina untuk $905$ dan $1064\text{ nm}$ (termasuk koreksi sumber diperluas $C_6$); 2) Evaluasi batas termal kornea untuk $1550\text{ nm}$; 3) Periksa potensi kejenuhan/kerusakan sensor kamera silikon di sekitar lidar $1550\text{ nm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas terkolimasi $905\text{ nm}$ berdiameter $7\text{ mm}$ ($38{,}5\text{ mm}^2$) difokuskan mata menjadi bintik retina $\sim 20\,\mu\text{m}$ ($3{,}1\times 10^{-4}\text{ mm}^2$), meningkatkan kerapatan daya sekitar $1{,}2\times 10^5$ kali lipat! Latihan: mengapa istilah <em>eye-safe</em> pada $1550\text{ nm}$ tidak berarti daya tak terbatas?</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat model histologi atau terapi cedera mata medis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keuntungan strategis $1550\text{ nm}$ bagi jangkauan jauh (Bab 8.C) dan alasan industri tetap memilih $905\text{ nm}$ demi biaya detektor silikon.</p>
  <h4>Kesalahan umum</h4><p>Memakai frasa pemasaran bahwa laser 1550 nm benar-benar bebas bahaya mata pada daya watt berapa pun.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Daya Efektif pada Berkas Terpindai dan Sumber Diperluas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah pulsa yang benar-benar masuk ke pupil $7\text{ mm}$ ketika berkas laser bergerak cepat menyapu bidang pandang [S-4].</p>
  <h4>Poin bahasan</h4><p>Waktu singgah berkas (<em>dwell time</em>) melintasi pupil $7\text{ mm}$; faktor reduksi pulsa jamak $C_5$; fungsi pengaman pemutus laser (<em>interlock</em>) bila pemindai macet; koreksi sudut sumber diperluas $\alpha$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila berkas berdiameter $D_b$ memindai dengan kecepatan sudut $\omega$, waktu singgah melintasi pupil $d_p = 7\text{ mm}$ pada jarak evaluasi $r_{\text{eval}}$ adalah $t_{\text{dwell}} = \frac{d_p + D_b}{\omega r_{\text{eval}}}$, membatasi jumlah pulsa per lintasan $N_p = f_r t_{\text{dwell}}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $t_{\text{dwell}}$ dan $N_p$ pada jarak evaluasi paling ketat; 2) Uji ketiga batas IEC 60825-1 (pulsa tunggal, kelompok $N_p$, dan daya rata-rata); 3) Rancang detektor macet (<em>stall detection</em>) yang mematikan laser dalam milidetik bila pemindai berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas titik berdiameter $D_b = 3\text{ mm}$ memindai horizontal pada kecepatan sudut $\omega = 120^\circ/\text{s} \times 20\text{ baris/s}$ — secara sederhana kecepatan sapu garis $\omega = 2\pi(20) = 125{,}7\text{ rad/s}$. Pada jarak $r = 0{,}10\text{ m}$, $t_{\text{dwell}} = \frac{0{,}010}{125{,}7\times 0{,}10} = 0{,}80\text{ ms}$. Pada PRF $100\text{ kHz}$, sekitar $80$ pulsa masuk dalam satu lintasan. Latihan: hitung $N_p$ jika PRF naik menjadi $500\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi sertifikasi akhir tetap wajib memakai pengukuran laboratorium terakreditasi IEC 60825-1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kecepatan pemindaian Bab 10 dengan batasan daya pemancar Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan efek pemindaian untuk memenuhi Kelas 1 tanpa sirkuit pemutus otomatis saat motor cermin berhenti berputar.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Terpadu: Perbandingan Desain Lidar 905 nm dToF vs 1550 nm FMCW</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh rumus buku untuk membandingkan spesifikasi desain sistem lidar dToF $905\text{ nm}$ (SPAD/APD) dan FMCW $1550\text{ nm}$ (seimbang) pada target $200\text{ m}$ [S-1][S-5].</p>
  <h4>Poin bahasan</h4><p>Perbandingan paralel: panjang gelombang, daya rata-rata aman mata, ukuran apertur, SNR matahari, resolusi kecepatan, kompleksitas komponen, dan keterbatasan utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain optimal dihitung dengan menyeimbangkan anggaran tautan (Bab 1.C), penolakan latar matahari (Bab 2.E / 6.D), batas keselamatan mata (Bab 19.A–C), dan spesifikasi resolusi sudut/jarak [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan spesifikasi bersama ($R=200\text{ m}$, $\rho=10\%$, $\theta_{\text{div}}=1\text{ mrad}$); 2) Hitung anggaran tautan dan SNR masing-masing arsitektur; 3) Bandingkan <em>trade-off</em> ketahanan cuaca, ukuran chip, dan kecepatan Doppler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $R=200\text{ m}$, $\rho=10\%$, $D=50\text{ mm}$, sistem $905\text{ nm}$ dToF unggul dalam ekosistem detektor CMOS/SPAD berbiaya rendah namun memerlukan filter sempit untuk menahan latar $E_{905} = 0{,}85\text{ W m}^{-2}\text{ nm}^{-1}$. Sistem $1550\text{ nm}$ FMCW kebal latar matahari dan langsung memberi kecepatan radial Doppler, namun membutuhkan laser berlebar garis $<100\text{ kHz}$, kompensasi <em>speckle</em> $M=1$, dan fotodioda InGaAs. Latihan: pilih arsitektur terbaik untuk robot gudang dalam ruangan berkecepatan rendah dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat estimasi harga BOM atau proyeksi pangsa pasar.</p>
  <h4>Keterkaitan</h4><p>Mensintesis seluruh Bab 1–18 dalam satu perbandingan kuantitatif utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu teknologi lidar unggul mutlak di semua aplikasi tanpa memetakan kebutuhan lingkungan, jarak, dan biaya.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan Menuju Lidar Fotonik Terintegrasi dan Transisi ke Buku Berikutnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum arah perkembangan lidar generasi berikutnya (OPA, PhMCW, lensa waktu, SPAD 3D-<em>stacked</em>) dan batas transisi menuju cabang Laser dan Optika Kuantum [S-5][S-6][S-7][S-8].</p>
  <h4>Poin bahasan</h4><p>Integrasi penuh sumber–modulator–OPA–penerima pada satu chip SOI/SiN; pemanfaatan deteksi koheren kuantum; perbatasan materi terhadap interferometri jarak presisi skala nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemajuan terbaru memadukan larik antena terintegrasi (<em>superlattice</em> OPA $180^\circ$ [S-6]), pengkodean fase koheren PhMCW [S-7], dan kompresi lensa waktu [S-8] untuk mewujudkan lidar padat tanpa bagian bergerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi kesiapan teknologi (TRL) untuk setiap blok subsistem (pemancar, pemindai, penerima); 2) Rujuk cabang Laser dan Optika Kuantum (Buku 26+) bagi pembaca yang ingin mendalami fisika laser fundamental, rongga Fabry–Perot, dan interferometri presisi; 3) Arsipkan daftar cek kalibrasi dan keselamatan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem lidar terintegrasi masa depan menggabungkan chip OPA Si–SiN 4096 elemen, penggerak CMOS 3D-<em>stacked</em>, dan pemrosesan koheren untuk mencapai sudut sapuan lebar berdaya rendah tanpa motor. Latihan: susun daftar lima parameter kunci yang harus diverifikasi pertama kali ketika mengevaluasi purwarupa lidar fotonik terintegrasi.</p>
  <h4>Batas Cakupan</h4><p>Teori laser fundamental (koefisien Einstein A/B, inversi populasi, rongga Fabry–Perot) diserahkan sepenuhnya ke Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 25 dan mengarahkan pembaca ke cabang berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan lidar pengukuran jarak makroskopik (cm–m) dengan interferometri optik kuantum skala sub-panjang gelombang.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S-1]</strong> McManamon, P. F. (2019). <em>LiDAR Technologies and Systems</em>. SPIE Press (PM300), Bellingham, WA. ISBN 978-1-5106-2539-6; DOI: <code>10.1117/3.2518254</code>.</li>
<li><strong>[S-2]</strong> McManamon, P. F. (2015). <em>Field Guide to Lidar</em>. SPIE Press (FG36), Bellingham, WA. ISBN 978-1-62841-654-1.</li>
<li><strong>[S-3]</strong> Shan, J., &amp; Toth, C. K. (Eds.). (2018). <em>Topographic Laser Ranging and Scanning: Principles and Processing</em> (2nd ed.). CRC Press, Taylor &amp; Francis Group. ISBN 978-1-4987-7227-3.</li>
<li><strong>[S-4]</strong> International Electrotechnical Commission (IEC). (2014). <em>IEC 60825-1:2014 — Safety of laser products — Part 1: Equipment classification and requirements</em> (Ed. 3.0). Geneva: IEC.</li>
<li><strong>[S-5]</strong> Piron, F., Morrison, D., Yuce, M. R., &amp; Redoute, J.-M. (2021). A Review of Single-Photon Avalanche Diode Time-of-Flight Imaging Sensor Arrays. <em>IEEE Sensors Journal</em>, 21(11), 12654–12666. DOI: <code>10.1109/JSEN.2020.3039362</code>.</li>
<li><strong>[S-6]</strong> Liu, Y., &amp; Hu, H. (2025). Integrated Optical Phased Array with 180-Degree Field of View for Solid-State 2D Optical Beam Steering. <em>Journal of Lightwave Technology</em>, 43(13), 6086–6091. DOI: <code>10.1109/JLT.2025.3557369</code>.</li>
<li><strong>[S-7]</strong> Zhang, M., Wang, Y., Zhang, L., Hu, Q., Zhao, S., Liang, L., Chen, Y., &amp; Qin, L. (2023). Phase-modulated continuous-wave coherent ranging method for optical phased array lidar. <em>Optics Express</em>, 31(4), 6514–6528. DOI: <code>10.1364/OE.477952</code>.</li>
<li><strong>[S-8]</strong> Zhang, L., Xie, Q., Na, Q., Zhuang, D., Nie, X., Wang, L., Kim, S., Song, J., &amp; Wang, L. (2025). Time-lens-based optical phased array LiDAR for ranging and accuracy enhancement. <em>APL Photonics</em>, 10, 116102. DOI: <code>10.1063/5.0281723</code>.</li>
</ol>
