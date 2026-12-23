<h1>Masa Depan Mesin: Adaptif, Human-Centric, dan Berkelanjutan</h1>

<h2>Daftar Bab Buku 58</h2>

<p><strong>Batas Cakupan:</strong> Arah pengembangan mesin cerdas: mesin adaptif (self-tuning, self-diagnostik tingkat pengantar); human-centric machine design (kolaborasi manusia–mesin; kenyamanan, aksesibilitas, human factors pengantar); keberlanjutan (energi per unit output, materials circularity pengantar); standar dan regulasi mesin cerdas yang berkembang; peran engineer mekatronik ke depan; peta belajar lanjutan setelah seri ini (kontrol, robotika, AI, data). Cobot dan standar keselamatannya ada di Buku 34 (Kontrol Mekatronika dan Robotika); HMI mesin dan ergonomi panel ada di Buku 54 (Kontrol Mekatronika dan Robotika). TIDAK membahas etika AI dan regulasi penuh (di luar cakupan seri ini), tidak membahas standar lingkungan rinci (milik rumpun K3 dan Ergonomi Industri dan bidang 09 ILMU LINGKUNGAN), dan tidak membahas pengembangan produk berkelanjutan metodologi penuh (milik rumpun Metodologi Perancangan Produk di Konstruksi dan Perancangan Mekanikal).</p>

<details>
<summary><h2>Bab 1: Paradigma Industri 5.0 dan Transformasi Mesin Cerdas</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan landasan konseptual pergeseran dari otomasi murni menuju mesin adaptif, berpusat pada manusia, dan berkelanjutan sesuai kerangka Industri 5.0.</p>
  <details>
  <summary><h3>A. Evolusi dari Otomasi Klasik ke Industri 5.0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran tujuan rekayasa mesin dari efisiensi semata menuju ketangguhan, keberlanjutan, dan kesejahteraan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan sasaran desain mesin generasi Industri 4.0 dan Industri 5.0 serta memetakan implikasinya pada arsitektur mekatronika.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga pilar Industri 5.0: human-centric, sustainable, dan resilient sesuai laporan Komisi Eropa (2021).</li><li>Perbedaan nilai pemegang saham (shareholder) versus pemangku kepentingan (stakeholder) dalam spesifikasi mesin.</li><li>Evolusi peran sensor, aktuator, dan perangkat lunak dari kontrol sekuensial ke adaptasi kontekstual.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Industri 5.0 didefinisikan dalam laporan Breque et al. (2021) sebagai pendekatan produksi yang menempatkan kesejahteraan pekerja di pusat proses sekaligus menghormati batas planet (planetary boundaries). Indeks kematangan digambarkan sebagai vektor tiga sumbu: $M = (M_H, M_S, M_R)$ dengan skala 0 hingga 1 untuk masing-masing pilar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan kualitatif dan kuantitatif pada satu lini mesin: (1) identifikasi parameter otomasi eksisting; (2) beri skor $M_H, M_S, M_R \in [0, 1]$ berdasarkan indikator keterlibatan operator, energi per unit output, dan waktu pemulihan gangguan; (3) hitung indeks komposit rata-rata geometrik $M_c = (M_H \cdot M_S \cdot M_R)^{1/3}$; (4) prioritaskan pilar terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin kemas memiliki $M_H = 0,40$, $M_S = 0,50$, dan $M_R = 0,60$, sehingga $M_c = (0,40 \times 0,50 \times 0,60)^{1/3} = 0,12^{1/3} \approx 0,493$. Latihan: Jika peningkatan ergonomi menaikkan $M_H$ ke $0,75$, hitung $M_c$ baru dan selisih persentasenya terhadap nilai awal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada implikasi rekayasa mekatronika tingkat pengantar. Tidak membahas kebijakan ekonomi makro maupun regulasi ketenagakerjaan rinci. Aspek keselamatan kolaborasi robot (cobot) dirujuk ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: arsitektur dasar mekatronika pada Buku 49. Terhubung ke Bab 1B (taksonomi tiga pilar mesin) dan Bab 17A (peran engineer mekatronik). Sumber: Breque et al. (2021); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menganggap Industri 5.0 menggantikan otomasi digital; kenyataannya, ia melengkapi fondasi sensor-kontroler-aktuator dengan orientasi manusia dan keberlanjutan.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Mesin Masa Depan: Adaptif, Human-Centric, dan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria operasional ketiga sifat utama mesin masa depan tanpa tumpang tindih dengan topik buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan fitur mesin nyata ke dalam dimensi adaptif, human-centric, atau berkelanjutan secara tegas.</p>
  <h4>Poin bahasan</h4><ul><li>Ciri mesin adaptif: penyesuaian parameter otomatis dan deteksi kondisi diri (self-diagnostik).</li><li>Ciri mesin human-centric: keterbacaan aksi, kenyamanan tugas, dan kendali akhir di tangan operator.</li><li>Ciri mesin berkelanjutan: rasio energi per unit output rendah dan kemudahan pemulihan material.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi fungsional menggunakan matriks keterlacakan $F_{ij} \in \{0, 1\}$ di mana baris $i$ adalah fitur mesin (misalnya mode siaga otomatis, penyesuaian gain PID) dan kolom $j$ adalah pilar ($A$ adaptif, $H$ human-centric, $B$ berkelanjutan). Sebuah fitur disebut lintas-pilar jika $\sum_j F_{ij} \ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar fitur mesin dalam tabel matriks: (1) tuliskan fungsi fisik; (2) petakan ke pilar primer dan sekunder; (3) pastikan tidak menduplikasi fungsi antarmuka grafis murni milik Buku 54; (4) verifikasi adanya metrik terukur untuk setiap fitur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fitur pemulihan energi pengereman motor servo berkontribusi pada pilar $B$ (primer, menekan kWh/unit) dan $A$ (sekunder, mengatur profil deselerasi terhadap beban). Latihan: Klasifikasikan fitur penyesuaian torsi ulir otomatis dan fitur lampu indikator kontras tinggi untuk operator lanjut usia.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup klasifikasi sistem mesin secara umum. Rincian teknis desain layar HMI dibahas pada Buku 54, sedangkan DFMEA lintas-domain dibahas pada Buku 56.</p>
  <h4>Keterkaitan</h4><p>Mengikuti Bab 1A; menjadi acuan struktur Bab 2 hingga Bab 15. Sumber: Breque et al. (2021); Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan label 'cerdas' untuk semua fitur yang sekadar memiliki layar sentuh tanpa kemampuan adaptasi berbasis umpan balik.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 58 dalam Ekosistem Seri Sistem Mekatronika</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 58 terhadap Buku 49 hingga Buku 57 dan rumpun tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi buku rujukan yang tepat untuk setiap kebutuhan rekayasa mesin cerdas.</p>
  <h4>Poin bahasan</h4><ul><li>Pemetaan progresi dari Buku 49 (integrasi dasar), Buku 51 (loop lengkap), Buku 52 (edge AI), hingga Buku 55 (integrasi MES dan energi).</li><li>Batas tegas terhadap Buku 34 (keselamatan cobot), Buku 54 (HMI), serta rumpun K3 dan Bidang 09 (standar lingkungan rinci).</li><li>Peran Buku 58 sebagai penutup strategis dan jembatan ke pembelajaran lanjutan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi antarbuku dimodelkan sebagai graf berarah asiklik (DAG) $G = (V, E)$, dengan $V$ himpunan buku dan $E$ relasi prasyarat. Indeks kedalaman konsep buku 58 adalah penjumlahan bobot lintas domain yang diringkas pada tingkat pengantar tanpa mengulang derivasi buku prasyarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang proyek mesin baru: (1) periksa apakah kebutuhan ada pada level komponen (Buku 34–48) atau arsitektur sistem (Buku 49–58); (2) gunakan matriks batas cakupan sebelum menyusun spesifikasi teknis; (3) arahkan kajian dampak lingkungan penuh (LCA) ke Bidang 09.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menurunkan konsumsi daya mesin cetak injeksi sambil menjaga kemudahan inspeksi operator, gunakan Bab 11–13 (energi per unit output) dan Bab 7 (prinsip human-centric), sementara detail layout layar alarm merujuk ke Buku 54. Latihan: Tentukan buku rujukan yang tepat untuk tiga kebutuhan: kalibrasi cobot, desain papan tombol darurat, dan audit emisi pabrik penuh.</p>
  <h4>Batas Cakupan</h4><p>Subbab orientasi ruang lingkup; tidak memuat studi kasus teknis mendalam atau perhitungan mekanika.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke seluruh daftar buku rumpun Sistem Mekatronika dan Integrasi Mesin Cerdas serta Bab 18 (peta belajar lanjutan). Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Mengulang penjelasan teknis bus CAN/LIN, kode HMI, atau model regresi edge AI yang sudah dibahas tuntas pada Buku 52–54.</p>
  </details>
  <details>
  <summary><h3>D. Metrik Keseimbangan Teknis: Kinerja, Ketangguhan, dan Beban Operator</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kerangka skor multi-kriteria untuk menilai desain mesin secara seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skor utilitas terbobot suatu alternatif desain mesin dengan melibatkan aspek teknis, manusia, dan energi.</p>
  <h4>Poin bahasan</h4><ul><li>Indikator ketangguhan: waktu pemulihan rata-rata (MTTR) dan ketersediaan operasional.</li><li>Indikator efisiensi energi: konsumsi energi spesifik (SEC) dalam kWh per unit output.</li><li>Indikator beban operator: tingkat intervensi manual per shift.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi utilitas linear terbobot: $U = \sum_{k=1}^{n} w_k \cdot s_k$, dengan kendala $\sum_{k=1}^{n} w_k = 1$ dan skor ternormalisasi $s_k \in [0, 100]$. Bobot $w_k$ mencerminkan prioritas keselamatan, kualitas, energi, dan ergonomi sesuai konteks pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan evaluasi: (1) tetapkan 4–6 kriteria yang tidak saling menduplikasi; (2) lakukan normalisasi min-max terhadap batas sasaran dan ambang minimum; (3) hitung skor total $U$; (4) lakukan uji sensitivitas dengan menggeser bobot $\pm 0,10$ untuk memastikan kestabilan peringkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain X memiliki skor kinerja $80$, energi $60$, ketangguhan $70$, dan beban operator $90$ dengan bobot berturut-turut $0,30; 0,25; 0,25; 0,20$. Maka $U_X = 0,30(80) + 0,25(60) + 0,25(70) + 0,20(90) = 24 + 15 + 17,5 + 18 = 74,5$. Latihan: Jika Desain Y memiliki skor $(85, 45, 75, 65)$ pada bobot yang sama, desain mana yang unggul dan mengapa?</p>
  <h4>Batas Cakupan</h4><p>Metode pembobotan ini tidak menggantikan analisis risiko keselamatan wajib sesuai ISO 12100 yang dibahas di Bab 10. Nilai bobot bersifat kontekstual sesuai kebijakan organisasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Dipakai ulang pada evaluasi studi kasus Bab 19F. Sumber: Breque et al. (2021); ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan risiko keselamatan fatal ke dalam skor rata-rata sehingga berpotensi tertutupi oleh nilai efisiensi energi yang tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Kerangka Transisi Bertahap dari Mesin Konvensional ke Mesin Cerdas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan adopsi bertingkat agar investasi teknologi tetap realistis secara operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan tahap modernisasi mesin dari level pemantauan pasif hingga adaptasi terkendali.</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 0: operasi manual/otomatis tetap tanpa pencatatan kondisi kontinu.</li><li>Tahap 1: akuisisi data terukur dan visibilitas energi per unit output.</li><li>Tahap 2: self-diagnostik pengantar dengan dukungan keputusan bagi operator.</li><li>Tahap 3: adaptasi parameter terbatas (bounded self-tuning) dengan pengawasan manusia.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan transisi dinyatakan dengan rasio cakupan data $R_d = N_{\text{terukur}} / N_{\text{kritis}}$, di mana $N_{\text{kritis}}$ adalah jumlah variabel proses dan energi utama. Tahap 2 hanya layak dimulai bila $R_d \ge 0,80$ dan kualitas sinyal stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) audit sensor terpasang pada mesin; (2) tentukan $N_{\text{kritis}}$; (3) identifikasi celah instrumentasi untuk daya, suhu, getaran, dan status operator; (4) jadwalkan transisi per tahap disertai kriteria kelulusan sebelum mengaktifkan loop adaptif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin frais memiliki 10 variabel kritis (daya spindel, arus sumbu X/Y/Z, suhu bearing, getaran, tekanan pelumas, kecepatan umpan, status pintu, dan jumlah part). Baru 6 variabel tercatat, sehingga $R_d = 6/10 = 0,60$. Latihan: Tentukan minimal berapa variabel tambahan yang wajib dipasang agar syarat masuk Tahap 2 terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis finansial arus kas terdiskonto (NPV/IRR) mendalam atau manajemen proyek TI perusahaan. Fokus hanya pada kesiapan teknis rekayasa mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A–1D. Menjadi jembatan ke Bab 2 (arsitektur mesin adaptif) dan Bab 19 (studi kasus modernisasi). Sumber: Breque et al. (2021); ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerapkan kendali adaptif otomatis di atas mesin yang belum memiliki instrumentasi dasar dan data baseline yang andal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Mesin Adaptif: Pengantar Self-Tuning dan Rekonfigurasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur dasar mesin adaptif pada tingkat pengantar, meliputi hierarki loop umpan balik dan batas pengaman perangkat keras.</p>
  <details>
  <summary><h3>A. Dua Loop dalam Mesin Adaptif: Loop Kontrol dan Loop Adaptasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran loop regulasi cepat dan loop penyesuaian parameter lambat pada mesin cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan menjelaskan interaksi antara loop kontrol primer dan loop adaptasi sekunder beserta syarat pemisahan skala waktunya.</p>
  <h4>Poin bahasan</h4><ul><li>Loop primer (cepat): menjaga variabel fisik seperti kecepatan, posisi, atau tekanan pada setpoint.</li><li>Loop sekunder (lambat): memantau indeks kinerja dan memperbarui parameter pengendali.</li><li>Syarat pemisahan skala waktu agar tidak memicu osilasi lintas-loop.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika konstanta waktu loop kontrol primer adalah $\tau_c$ dan konstanta waktu loop adaptasi adalah $\tau_a$, aturan rekayasa pengantar menuntut pemisahan skala waktu $\tau_a \ge 5\,\tau_c$ hingga $10\,\tau_c$ agar dinamika penyesuaian parameter tidak saling mengganggu stabilitas loop dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) identifikasi bandwidth dan waktu penetapan loop primer; (2) ukur frekuensi gangguan lambat seperti keausan alat atau perubahan viskositas fluida; (3) pilih laju pembaruan parameter adaptif sehingga $\tau_a$ berada di rentang aman; (4) terapkan batas saturasi perubahan parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop kecepatan motor konveyor memiliki $\tau_c = 0,2\text{ s}$. Agar loop adaptasi tidak memicu osilasi, pilih $\tau_a \ge 10 \times 0,2 = 2,0\text{ s}$ (laju pembaruan maksimal $0,5\text{ Hz}$). Latihan: Jika waktu penetapan loop suhu pemanas adalah $12\text{ s}$, tentukan batas bawah interval pembaruan parameter adaptif dengan faktor pemisahan 8 kali.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada arsitektur konseptual tingkat pengantar. Bukti kestabilan Lyapunov non-linear tidak diturunkan di sini dan dirujuk ke studi lanjut Bab 18A.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: loop sensor-kontroler-aktuator Buku 51. Terhubung ke Bab 2B dan Bab 3. Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi sampling adaptasi dengan frekuensi loop kontrol arus/posisi sehingga menyebabkan instabilitas dan keausan aktuator.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Dasar Self-Tuning pada Pengendali Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip estimasi parameter proses sederhana untuk menyetel ulang pengendali secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan alur kerja self-tuning regulator (STR) pengantar dari pengukuran respons hingga pembaruan parameter PID.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga blok inti STR: estimator parameter proses, blok perancangan pengendali, dan pengendali utama.</li><li>Perbedaan antara auto-tuning satu kali (one-shot) dan self-tuning kontinu.</li><li>Kondisi eksitasi sinyal agar estimasi parameter tetap bermakna.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model orde pertama dengan waktu tunda (FOPDT) umum digunakan untuk self-tuning pengantar: $G(s) = \frac{K_p e^{-\theta s}}{\tau s + 1}$, dengan $K_p$ penguatan proses, $\tau$ konstanta waktu (s), dan $\theta$ waktu tunda (s). Perubahan beban menggeser $K_p$ dan $\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur one-shot auto-tuning sederhana (metode kurva reaksi): (1) berikan step input $\Delta u$ saat sistem tunak; (2) catat perubahan keluaran tunak $\Delta y$ untuk memperoleh $K_p = \Delta y / \Delta u$; (3) ukur waktu tunda $\theta$ dan konstanta waktu $\tau$ dari titik belok kurva; (4) hitung parameter PID awal dan verifikasi batas overshoot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemanas cetakan diberi kenaikan daya $\Delta u = 10\%$ dan suhu naik $\Delta y = 25\,^\circ\text{C}$, sehingga $K_p = 2,5\,^\circ\text{C}/\%$. Dengan $\theta = 5\text{ s}$ dan $\tau = 40\text{ s}$, aturan Ziegler-Nichols kurva reaksi memberi $K_{P} = 1,2\,\tau / (K_p \theta) = 1,2(40)/(2,5 \times 5) = 3,84$. Latihan: Hitung $K_P$ baru jika beban material menaikkan $\tau$ menjadi $50\text{ s}$ pada $K_p$ dan $\theta$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas identifikasi orde rendah dan penyetelan PID pengantar. Algoritma recursive least squares berdimensi tinggi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Menjadi landasan Bab 3A dan Bab 3B. Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan self-tuning saat sinyal proses datar (tanpa eksitasi) sehingga estimator menafsirkan derau sensor sebagai perubahan dinamika mesin.</p>
  </details>
  <details>
  <summary><h3>C. Batas Aman Adaptasi (Bounded Adaptation) dan Guardrail Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan koridor parameter dan mekanisme fallback otomatis agar mesin adaptif tidak melampaui batas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas minimum, maksimum, dan laju perubahan maksimum (rate limit) parameter adaptif.</p>
  <h4>Poin bahasan</h4><ul><li>Parameter bounding: penguncian nilai $K_P, K_I, K_D$ pada rentang tervalidasi.</li><li>Laju perubahan maksimum per siklus (slew-rate limit) untuk mencegah lonjakan torsi.</li><li>Mekanisme fallback ke parameter aman (safe default) saat indikator anomali muncul.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan parameter $p_k$ dibatasi oleh operator proyeksi: $p_k = \text{clip}(p_{k-1} + \text{clip}(\Delta p_k, -r_{\max}, r_{\max}), p_{\min}, p_{\max})$, di mana $r_{\max}$ adalah laju perubahan maksimum per siklus dan $[p_{\min}, p_{\max}]$ koridor aman teruji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) uji kestabilan sistem pada sudut-sudut ekstrem beban; (2) tetapkan $[p_{\min}, p_{\max}]$ dengan margin keamanan; (3) aktifkan pembatas laju $r_{\max}$; (4) siapkan flag watchdog yang langsung mengembalikan $p_k = p_{\text{safe}}$ jika galat melebihi ambang selama $N$ siklus berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai $K_P$ aman berada di $[1,5; 5,0]$ dengan $r_{\max} = 0,20$ per siklus. Jika $p_{k-1} = 4,90$ dan estimator meminta $\Delta p_k = +0,35$, laju dipotong menjadi $+0,20$ sehingga menjadi $5,10$, lalu dipotong ke batas atas $p_k = 5,00$. Latihan: Tentukan keluaran jika $p_{k-1} = 1,65$ dan $\Delta p_k = -0,40$ dengan $r_{\max} = 0,20$.</p>
  <h4>Batas Cakupan</h4><p>Guardrail perangkat lunak tidak menggantikan pengaman perangkat keras (hardwired E-stop, thermal cutoff, safety PLC) sesuai ISO 12100.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B. Terhubung erat dengan Bab 10 (keselamatan adaptif). Sumber: ISO 12100:2010; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Memberi kewenangan penuh bagi algoritma adaptif untuk menuliskan nilai parameter tak terbatas langsung ke penggerak motor.</p>
  </details>
  <details>
  <summary><h3>D. Rekonfigurasi Parameter vs Rekonfigurasi Struktural Mesin</h3></summary>
  <p><strong>Catatan:</strong> Membedakan adaptasi perangkat lunak (recipe/parameter) dengan perubahan mekanik modular pada sel produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi rekonfigurasi yang sesuai untuk variasi ukuran produk atau jenis material.</p>
  <h4>Poin bahasan</h4><ul><li>Rekonfigurasi lunak: pergantian profil gerak, torsi, dan suhu melalui recipe manajemen.</li><li>Rekonfigurasi fisik/modular: penggantian gripper, perkakas, atau modul konveyor cepat.</li><li>Evaluasi waktu henti pergantian (changeover time) sebagai KPI utama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio fleksibilitas waktu dinyatakan dengan $R_{co} = T_{co,\text{lama}} / T_{co,\text{baru}}$. Jika produksi memproses $n$ variasi batch per hari, penghematan waktu harian adalah $\Delta T = n (T_{co,\text{lama}} - T_{co,\text{baru}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) petakan rentang variasi dimensi, massa, dan sifat material produk; (2) periksa apakah masih berada di dalam selubung kerja aktuator yang ada; (3) jika ya, gunakan rekonfigurasi lunak; (4) jika tidak, rancang antarmuka mekanik-elektrik modular dengan pengenalan modul otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sel perakit menangani 6 pergantian batch per hari. Waktu changeover turun dari $20\text{ menit}$ menjadi $7\text{ menit}$ berkat recipe adaptif, sehingga $\Delta T = 6 \times 13 = 78\text{ menit/hari}$ dan $R_{co} = 20/7 \approx 2,86$. Latihan: Hitung penghematan waktu per bulan (22 hari kerja) jika pergantian turun menjadi $5\text{ menit}$.</p>
  <h4>Batas Cakupan</h4><p>Rancangan mekanik sambungan cepat (quick-change fixture) rinci berada di rumpun Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Terhubung ke Bab 15 (modularitas dan kemudahan pembongkaran). Sumber: Bolton (2019); ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Memaksa satu aktuator bekerja di luar rentang torsi atau langkahnya hanya dengan mengubah parameter perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Awal dan Mode Bayangan (Shadow Mode) Sebelum Aktivasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tahap pengujian non-intrusif agar perilaku mesin adaptif dapat diaudit sebelum mengendalikan proses nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skenario uji shadow mode dan metrik kelulusan sebelum mengaktifkan fitur adaptasi di lini produksi.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip shadow mode: algoritma adaptif membaca sensor nyata tetapi hanya mencatat rekomendasi parameter tanpa menggerakkan aktuator.</li><li>Perbandingan keluaran rekomendasi terhadap tindakan operator berpengalaman.</li><li>Kriteria kelulusan: nol rekomendasi di luar batas aman dan penurunan galat teoretis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kesesuaian rekomendasi terhadap operasi aman dihitung sebagai $A_s = \frac{N_{\text{aman}}}{N_{\text{total}}} \times 100\%$. Ambang kelulusan pengantar yang lazim digunakan adalah $A_s \ge 99\%$ pada sampel operasi yang mencakup beban ringan, nominal, dan puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) jalankan mesin dengan pengendali lama sembari mencatat rekomendasi loop adaptif; (2) periksa seluruh kejadian rekomendasi mendekati batas $[p_{\min}, p_{\max}]$; (3) klasifikasikan penyimpangan akibat derau sensor versus perubahan proses nyata; (4) izinkan aktivasi terbatas hanya setelah tinjauan tim rekayasa dan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama 2.000 siklus operasi pada shadow mode, terdapat 14 rekomendasi yang melanggar batas laju perubahan atau batas aman. Maka $A_s = (2000 - 14)/2000 \times 100\% = 99,3\%$. Latihan: Jika syarat perusahaan mensyaratkan $A_s \ge 99,5\%$, berapa jumlah maksimal pelanggaran yang diizinkan pada 4.000 siklus?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji penerimaan pabrik (FAT/SAT) maupun pengujian keselamatan fungsional formal. Pembahasan DFMEA rinci dirujuk ke Buku 56.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2C. Terhubung ke Bab 4 (deteksi anomali) dan Bab 10 (verifikasi keselamatan). Sumber: ISO 12100:2010; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan algoritma adaptif baru langsung pada jam produksi penuh tanpa masa observasi shadow mode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Kontrol Adaptif Pengantar: Gain Scheduling dan Model Reference</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua pendekatan adaptasi paling praktis di industri pada tingkat pengantar: gain scheduling dan gambaran konseptual MRAC.</p>
  <details>
  <summary><h3>A. Prinsip Gain Scheduling untuk Mesin dengan Beban Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel parameter teruji berdasarkan variabel jadwal yang terukur secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tabel gain scheduling dan interpolasi linear antar-titik kerja beban mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Variabel penjadwal (scheduling variable): beban, kecepatan, suhu, atau posisi lengan.</li><li>Keunggulan gain scheduling: deterministik, mudah diaudit, dan bebas risiko divergensi estimator.</li><li>Interpolasi linear antar-titik untuk menghindari lonjakan sinyal kontrol (bumpless transfer).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk variabel jadwal $z$ di antara dua titik kalibrasi $z_i \le z \le z_{i+1}$, gain terinterpolasi dihitung dengan: $K(z) = K_i + \frac{z - z_i}{z_{i+1} - z_i}(K_{i+1} - K_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan desain: (1) pilih variabel $z$ yang berubah lambat dan berkorelasi kuat dengan dinamika mesin; (2) bagi rentang kerja menjadi 3–5 titik operasi; (3) setel dan uji gain PID stabil di tiap titik; (4) terapkan interpolasi linear serta batasan laju perubahan antar-titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan pemindah memiliki titik kalibrasi massa $z_1 = 2\text{ kg}$ ($K_1 = 1,20$) dan $z_2 = 10\text{ kg}$ ($K_2 = 2,80$). Pada beban $z = 5\text{ kg}$, $K(5) = 1,20 + \frac{5 - 2}{10 - 2}(2,80 - 1,20) = 1,20 + 0,375 \times 1,60 = 1,80$. Latihan: Hitung nilai $K$ untuk beban $z = 8\text{ kg}$ dan periksa apakah masih berada di antara $K_1$ dan $K_2$.</p>
  <h4>Batas Cakupan</h4><p>Gain scheduling bersifat feed-forward terhadap parameter sehingga tidak otomatis mengompensasi perubahan fisik yang tidak terukur pada variabel jadwal $z$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2B–2C. Terhubung ke Bab 3B (interpolasi mulus dan histeresis). Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Berpindah antar-baris tabel gain secara diskret tanpa interpolasi sehingga menimbulkan sentakan torsi saat melewati batas titik operasi.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan Osilasi Pergantian Tabel dengan Histeresis dan Filter</h3></summary>
  <p><strong>Catatan:</strong> Menangani derau pada variabel penjadwal agar pengendali tidak berpindah mode secara bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan filter low-pass orde satu dan pita histeresis pada variabel penjadwal.</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab chattering mode ketika sinyal jadwal berfluktuasi di sekitar ambang.</li><li>Filter eksponensial sederhana (EMA) untuk menghaluskan sinyal jadwal.</li><li>Pita histeresis naik-turun untuk stabilitas peralihan mode.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Filter rata-rata bergerak eksponensial: $z_f[k] = \alpha\,z[k] + (1 - \alpha)\,z_f[k-1]$ dengan $0 < \alpha \le 1$. Pada peralihan mode dengan ambang tengah $z_0$ dan lebar histeresis $\Delta h$, perpindahan naik terjadi di $z_0 + \Delta h/2$ dan turun di $z_0 - \Delta h/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) ukur simpangan baku derau sensor jadwal pada kondisi tunak; (2) pilih $\Delta h$ minimal 3–5 kali amplitudo derau; (3) terapkan filter EMA dengan konstanta waktu yang tetap memenuhi pemisahan skala waktu; (4) uji respons terhadap kenaikan dan penurunan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ambang peralihan mode beban berat ditetapkan di $z_0 = 50\text{ kg}$ dengan $\Delta h = 6\text{ kg}$. Mode berat aktif saat beban terfilter $\ge 53\text{ kg}$ dan baru kembali ke mode ringan saat beban $\le 47\text{ kg}$. Latihan: Dengan $\alpha = 0,2$, jika $z_f[k-1] = 48,0\text{ kg}$ dan bacaan baru $z[k] = 55,0\text{ kg}$, hitung $z_f[k]$ dan tentukan apakah mode berpindah.</p>
  <h4>Batas Cakupan</h4><p>Pita histeresis yang terlalu lebar dapat menunda respons adaptasi saat beban memang berubah cepat. Gunakan nilai terkecil yang tetap bebas chattering.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Terhubung ke Bab 3C (MRAC pengantar). Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan peralihan mode langsung dari sinyal sensor mentah berderau tanpa penyaringan atau histeresis.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Model Reference Adaptive Control (MRAC) Tingkat Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan menyesuaikan perilaku mesin aktual agar mengikuti model referensi ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan komponen utama MRAC dan menafsirkan galat pelacakan terhadap model referensi.</p>
  <h4>Poin bahasan</h4><ul><li>Model referensi sebagai representasi respons ideal yang diinginkan.</li><li>Plant aktual yang mengalami variasi parameter akibat keausan atau beban.</li><li>Mekanisme penyesuaian yang memperkecil selisih keluaran plant terhadap model.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Galat adaptasi didefinisikan sebagai $e(t) = y(t) - y_m(t)$, dengan $y(t)$ keluaran mesin aktual dan $y_m(t)$ keluaran model referensi orde satu atau dua yang terredam baik. Contoh fungsi alih model referensi orde satu: $M(s) = \frac{1}{\tau_m s + 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perancangan konseptual: (1) tetapkan respons sasaran melalui $\tau_m$ yang realistis sesuai batas daya aktuator; (2) ukur selisih $e(t)$ selama operasi; (3) arahkan perubahan parameter penguatan $\theta$ berlawanan tanda dengan gradien galat kuadrat $\frac{1}{2}e^2$ (prinsip aturan MIT pengantar); (4) verifikasi dengan simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kondisi tunak referensi $r = 1000\text{ rpm}$, model referensi menghasilkan $y_m = 995\text{ rpm}$ sedangkan motor aktual berbeban tinggi hanya mencapai $y = 955\text{ rpm}$. Maka $e = 955 - 995 = -40\text{ rpm}$, menandakan penguatan pengendali perlu ditingkatkan secara terkendali. Latihan: Tentukan tanda koreksi jika $y = 1020\text{ rpm}$ dan $y_m = 995\text{ rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penurunan formal teorema stabilitas Lyapunov maupun pembuktian konvergensi sinyal persisten. Topik tersebut dirujuk ke Bab 18A.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A dan Bab 3A. Terhubung ke Bab 3D (pemilihan strategi adaptif). Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Memilih konstanta waktu model referensi $\tau_m$ jauh lebih cepat dari kemampuan fisik aktuator sehingga memicu saturasi terus-menerus.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Strategi Adaptif: PID Tetap, Gain Scheduling, atau Self-Tuning</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis memilih arsitektur kontrol sesuai tingkat perubahan dinamika mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi kontrol paling sederhana yang tetap memenuhi spesifikasi presisi dan keamanan.</p>
  <h4>Poin bahasan</h4><ul><li>PID tetap memadai untuk variasi beban kecil dan dinamika stabil.</li><li>Gain scheduling optimal bila perubahan dinamika dapat diprediksi dari sensor terukur.</li><li>Self-tuning atau MRAC dipertimbangkan hanya bila perubahan tidak teramati langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila deviasi waktu penetapan $\Delta t_s / t_{s,\text{nom}} \le 15\%$ di seluruh rentang beban, PID tetap biasanya mencukupi. Jika deviasi $> 15\%$ tetapi berkorelasi kuat ($R^2 \ge 0,80$) dengan variabel jadwal terukur, pilih gain scheduling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) uji PID tetap di beban minimum, nominal, dan maksimum; (2) ukur deviasi overshoot dan $t_s$; (3) periksa korelasi deviasi terhadap variabel operasi; (4) pilih arsitektur terendah kompleksitasnya yang memenuhi target agar mudah dirawat teknisi pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin pemotong, waktu penetapan bervariasi dari $0,8\text{ s}$ (beban ringan) ke $1,4\text{ s}$ (beban berat), sehingga deviasi $(1,4 - 0,8)/1,0 = 60\% > 15\%$. Karena beban diukur oleh load cell dengan $R^2 = 0,94$, gain scheduling adalah pilihan tepat. Latihan: Tentukan strategi terbaik jika deviasi hanya $8\%$ pada seluruh variasi produk.</p>
  <h4>Batas Cakupan</h4><p>Keputusan tetap mempertimbangkan kompetensi tim pemeliharaan dan persyaratan audit regulasi mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A–3C. Terhubung ke Bab 3E (pengujian komparatif kinerja). Sumber: Bolton (2019); Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Memilih algoritma adaptif kompleks hanya demi tren teknologi pada proses yang sebenarnya stabil dengan PID standar.</p>
  </details>
  <details>
  <summary><h3>E. Metrik Kinerja dan Energi untuk Mengevaluasi Pengendali Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur objektif untuk membuktikan apakah adaptasi benar-benar meningkatkan mutu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Integral of Absolute Error (IAE) dan usaha kendali (control effort) secara diskret.</p>
  <h4>Poin bahasan</h4><ul><li>Akurasi pelacakan melalui IAE dan overshoot maksimum.</li><li>Efisiensi mekanik dan energi melalui usaha kendali serta jumlah pembalikan arah aktuator.</li><li>Perbandingan adil terhadap baseline PID tetap pada profil beban identik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan diskret dengan periode sampling $\Delta t$: $\text{IAE} = \sum_{k=1}^{N} |e_k|\,\Delta t$, dan indeks usaha kendali relatif $E_u = \sum_{k=1}^{N} (\Delta u_k)^2$, di mana $\Delta u_k = u_k - u_{k-1}$ mengukur kekasaran sinyal ke aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji banding: (1) jalankan profil setpoint dan gangguan identik untuk pengendali baseline dan adaptif; (2) samakan $\Delta t$ dan durasi uji; (3) hitung IAE dan $E_u$; (4) pastikan penurunan IAE tidak disertai lonjakan drastis $E_u$ yang mempercepat keausan katup atau motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 5 sampel dengan $\Delta t = 0,1\text{ s}$ dan $|e_k| = [2,0; 1,5; 0,8; 0,4; 0,2]$, diperoleh $\text{IAE} = (2,0 + 1,5 + 0,8 + 0,4 + 0,2) \times 0,1 = 0,49\text{ satuan}\cdot\text{s}$. Latihan: Hitung persentase penurunan IAE jika pengendali adaptif menghasilkan total jumlah $|e_k| = 3,4$ pada $\Delta t$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian kestabilan frekuensi lanjut (margin fasa MIMO). Untuk evaluasi energi menyeluruh mesin, lihat Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A–3D. Terhubung ke Bab 4 (self-diagnostik mesin). Sumber: Alciatore (2018); ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi pengendali hanya dari kecilnya galat pelacakan tanpa memeriksa lonjakan sinyal aktuator dan panas motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Self-Diagnostik Mesin dan Deteksi Anomali Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kemampuan mesin memantau kesehatannya sendiri secara bertahap dari pemeriksaan kewajaran sinyal hingga deteksi pergeseran kondisi.</p>
  <details>
  <summary><h3>A. Hierarki Self-Diagnostik: Validasi Sensor hingga Diagnosis Komponen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan alat ukur dari kerusakan mekanik mesin agar tidak salah menindaklanjuti alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan pemeriksaan logika diagnostik dari integritas sinyal menuju dugaan gangguan mekanik.</p>
  <h4>Poin bahasan</h4><ul><li>Lapisan 1: validasi kelistrikan dan rentang fisik sensor (wire-break, stuck value, saturasi).</li><li>Lapisan 2: konsistensi antar-sinyal atau redundansi analitik sederhana.</li><li>Lapisan 3: klasifikasi penyimpangan kondisi komponen (bantalan, aktuator, kebocoran).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan sinyal macet (stuck-at check) mendeteksi varians nol dalam jendela $M$ sampel: $\sigma_w^2 = \frac{1}{M}\sum_{k=1}^{M}(x_k - \bar{x})^2 < \epsilon_{\text{min}}$, dengan $\epsilon_{\text{min}}$ sedikit di bawah resolusi derau normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur logika bertingkat: (1) uji sinyal terhadap batas kabel putus dan nilai macet terlebih dahulu; (2) hentikan penalaran diagnosis komponen bila sensor gagal validasi; (3) jika sensor valid, lanjutkan ke indikator kesehatan mekanik; (4) tampilkan kode penyebab yang dapat ditindaklanjuti operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor suhu motor menampilkan nilai tepat $62,0\,^\circ\text{C}$ selama 300 sampel berturut-turut saat motor baru dinyalakan dari dingin, sehingga $\sigma_w^2 = 0 < 0,01$. Sistem menandai kerusakan sensor/ADC, bukan panas berlebih. Latihan: Susun kondisi validasi untuk mendeteksi kabel putus pada sensor loop arus 4–20 mA.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada diagnostik aturan dasar dan statistik ringan. Model jaringan saraf dalam pada edge dibahas di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 51 (rantai sensor). Terhubung ke Bab 4B–4F dan Bab 6 (ISO 17359). Sumber: ISO 17359:2018; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Langsung mematikan lini karena dugaan kerusakan mekanik padahal penyebab utamanya adalah konektor sensor longgar.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan Baseline Operasi Normal per Mode Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pentingnya membandingkan kondisi mesin hanya pada rezim beban dan kecepatan yang sepadan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan segmen kondisi operasi untuk membangun baseline getaran, arus, atau suhu yang akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Pengaruh beban dan putaran terhadap besaran sinyal sehat.</li><li>Pengelompokan (binning) data baseline berdasarkan rezim operasi.</li><li>Pembaruan baseline setelah perawatan besar atau penggantian komponen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai rata-rata dan simpangan baku baseline dihitung per rezim $r$: $\mu_r = \frac{1}{N_r}\sum x_i$ dan $\sigma_r = \sqrt{\frac{1}{N_r - 1}\sum (x_i - \mu_r)^2}$, yang selanjutnya dipakai membentuk skor penyimpangan terstandar $z = (x - \mu_r) / \sigma_r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembentukan baseline: (1) pastikan mesin baru lulus inspeksi sehat; (2) rekam data mewakili setiap rezim kecepatan/beban utama; (3) bersihkan data transien start-stop; (4) simpan pasangan $(\mu_r, \sigma_r)$ per rezim dan kunci agar tidak tercemar oleh degradasi perlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rezim putaran tinggi, arus motor sehat memiliki $\mu_r = 12,0\text{ A}$ dan $\sigma_r = 0,4\text{ A}$. Ketika bacaan mencapai $13,6\text{ A}$, skor penyimpangan adalah $z = (13,6 - 12,0)/0,4 = 4,0$ (anomali kuat). Latihan: Hitung skor $z$ untuk arus $10,8\text{ A}$ pada rezim beban ringan yang memiliki $\mu = 9,5\text{ A}$ dan $\sigma = 0,5\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Baseline tidak boleh terus-menerus dihitung ulang secara otomatis tanpa persetujuan teknisi agar kerusakan perlahan tidak dianggap kondisi normal baru.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A. Terhubung ke Bab 4C (ambang alarm dinamis) dan ISO 17359 klausul 8.10. Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu nilai ambang rata-rata untuk semua kecepatan operasi sehingga sering memicu alarm palsu pada beban puncak.</p>
  </details>
  <details>
  <summary><h3>C. Ambang Alarm Statis, Peringatan Dini, dan Debouncing</h3></summary>
  <p><strong>Catatan:</strong> Membedakan level peringatan dini dari batas trip bahaya serta menekan alarm palsu akibat lonjakan sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai batas peringatan dan menerapkan penghitung konfirmasi waktu (debounce).</p>
  <h4>Poin bahasan</h4><ul><li>Struktur tiga zona kondisi: normal, peringatan (warning), dan bahaya (alarm/trip).</li><li>Hubungan skor $z$ atau persentase kenaikan terhadap baseline.</li><li>Debounce berbasis waktu atau jumlah sampel berturut-turut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan statistik pengantar: ambang peringatan $T_W = \mu_r + 3\sigma_r$ dan ambang bahaya awal $T_A = \mu_r + 5\sigma_r$ (diverifikasi ulang terhadap batas desain mekanik dan spesifikasi pabrikan). Alarm baru aktif bila pelanggaran bertahan selama minimal $k_d$ sampel berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi: (1) tetapkan $T_W$ dan $T_A$ dari baseline serta batas pabrikan; (2) ambil nilai lebih ketat bila batas pabrikan lebih rendah dari $T_A$; (3) terapkan penundaan debounce $t_d$ (misalnya 3–5 detik) agar transien beban sesaat tidak mengganggu operator; (4) catat riwayat kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Getaran RMS spindel memiliki baseline $\mu = 1,2\text{ mm/s}$ dan $\sigma = 0,2\text{ mm/s}$. Maka $T_W = 1,2 + 3(0,2) = 1,8\text{ mm/s}$ dan $T_A = 1,2 + 5(0,2) = 2,2\text{ mm/s}$. Latihan: Jika spesifikasi pabrikan menetapkan batas trip $2,0\text{ mm/s}$, nilai $T_A$ mana yang wajib dipakai dan mengapa?</p>
  <h4>Batas Cakupan</h4><p>Ambang statistik adalah pelengkap, bukan pengganti batas keselamatan absolut yang tercantum dalam standar atau manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B. Terhubung ke Bab 4D (deteksi pergeseran rata-rata). Sumber: ISO 17359:2018; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan debouncing sehingga lonjakan elektromagnetik 50 ms langsung menghentikan seluruh jalur produksi.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Pergeseran Halus dengan Rata-Rata Bergerak dan CUSUM Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi degradasi bertahap yang masih berada di bawah batas alarm sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung statistik akumulasi deviasi (CUSUM satu sisi) untuk mengenali tren kenaikan suhu atau gesekan sejak dini.</p>
  <h4>Poin bahasan</h4><ul><li>Kelemahan ambang sesaat dalam menangkap drift lambat.</li><li>Prinsip rata-rata bergerak sederhana (SMA) untuk menurunkan derau.</li><li>CUSUM satu sisi untuk mengakumulasi penyimpangan kecil yang konsisten.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CUSUM satu sisi atas didefinisikan secara rekursif: $S_k = \max(0, S_{k-1} + (x_k - \mu_0) - k_s)$, dengan $S_0 = 0$, nilai kelonggaran $k_s \approx 0,5\,\sigma$, dan ambang deteksi $H \approx 4\,\sigma$ hingga $5\,\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) tetapkan $\mu_0$ dan $\sigma$ baseline sehat; (2) tentukan $k_s$ untuk meredam fluktuasi normal; (3) perbarui $S_k$ pada setiap pengukuran berkala; (4) terbitkan pemberitahuan inspeksi dini saat $S_k > H$, lalu reset $S_k = 0$ setelah perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu bantalan normal $\mu_0 = 45,0\,^\circ\text{C}$, $\sigma = 1,0\,^\circ\text{C}$, sehingga dipilih $k_s = 0,5\,^\circ\text{C}$ dan $H = 4,0\,^\circ\text{C}$. Jika 4 jam berturut-turut terbaca $46,8\,^\circ\text{C}$, kenaikan tiap jam adalah $46,8 - 45,0 - 0,5 = 1,3$, sehingga $S_1=1,3$, $S_2=2,6$, $S_3=3,9$, dan $S_4=5,2 > 4,0$ (drift terdeteksi!). Latihan: Hitung $S_1$ hingga $S_4$ bila suhu stabil di $46,0\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Metode ini hanya memberi sinyal adanya pergeseran rata-rata; penyebab fisik (pelumas kering, misalignment, atau beban naik) tetap memerlukan verifikasi teknisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4C. Terhubung ke Bab 5 (estimasi sisa umur pakai). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan reset akumulator $S_k$ setelah perawatan sehingga memicu alarm palsu terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Tanda-Tanda Kesehatan Fisik Dasar: Arus, Suhu, dan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan ketiga besaran fisik paling umum dengan mekanisme gangguan mekanik dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kombinasi anomali arus, suhu, dan getaran untuk menyusun hipotesis awal kerusakan.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan arus motor pada beban sama mengindikasikan kenaikan gesekan atau hambatan transmisi.</li><li>Kenaikan suhu bantalan tanpa kenaikan arus sering terkait pelumasan kurang atau preload berlebih.</li><li>Kenaikan getaran RMS menyeluruh menandakan ketidakseimbangan, kelonggaran, atau cacat elemen putar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya input listrik motor tiga fasa diperkirakan dengan $P_{\text{in}} = \sqrt{3}\,V\,I\,\cos\phi$. Kenaikan daya tanpa peningkatan output mekanik menghasilkan kelebihan rugi termal $\Delta P_{\text{loss}} \approx P_{\text{in,baru}} - P_{\text{in,awal}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks triase awal: (1) periksa apakah ketiga sinyal naik bersamaan atau terpisah; (2) cocokkan terhadap tabel gejala fisik mekanik; (3) urutkan hipotesis dari yang paling mudah diperiksa secara aman; (4) dokumentasikan temuan pembongkaran sebagai umpan balik diagnosis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor $380\text{ V}$, $\cos\phi = 0,85$ pada beban konstan mengalami kenaikan arus dari $10,0\text{ A}$ ke $11,5\text{ A}$. Maka $\Delta P_{\text{in}} = \sqrt{3}(380)(1,5)(0,85) \approx 839\text{ W}$ tambahan daya terbuang sebagai gesekan/panas. Latihan: Susun dua hipotesis penyebab bila getaran dan suhu naik tetapi arus motor tetap normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis spektrum FFT frekuensi cacat bantalan (BPFO/BPFI) yang dibahas pada referensi khusus diagnostik getaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A–4D. Terhubung ke Bab 5A dan Bab 6A. Sumber: ISO 17359:2018; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kerusakan berdasarkan satu jenis sensor saja tanpa memeriksa konteks beban dan suhu lingkungan.</p>
  </details>
  <details>
  <summary><h3>F. Mengevaluasi Mutu Deteksi: False Positive, False Negative, dan Alarm Fatigue</h3></summary>
  <p><strong>Catatan:</strong> Menilai kinerja sistem diagnostik agar operator tetap mempercayai peringatan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung precision, recall, dan rasio alarm palsu dari catatan kejadian lapangan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi True Positive (TP), False Positive (FP), False Negative (FN), dan True Negative (TN).</li><li>Dampak kelelahan alarm (alarm fatigue) pada keselamatan dan respons operator.</li><li>Trade-off antara sensitivitas deteksi dini dan gangguan alarm palsu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Metrik evaluasi: $\text{Precision} = \frac{TP}{TP + FP}$, $\text{Recall} = \frac{TP}{TP + FN}$, dan tingkat alarm palsu harian $\text{FAR} = \frac{FP}{T_{\text{hari}}}$. Target awal mesin produksi adalah menjaga recall tinggi pada gangguan kritis sembari menekan FP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi berkala: (1) cocokkan log peringatan sistem dengan hasil inspeksi teknisi (CMMS); (2) hitung $TP, FP, FN$; (3) bila precision rendah ($< 0,70$), periksa ulang baseline rezim dan debounce; (4) bila recall rendah, turunkan ambang peringatan $T_W$ atau aktifkan CUSUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 30 hari, sistem memicu 20 peringatan: 15 benar-benar menunjukkan gangguan awal ($TP = 15$), 5 salah ($FP = 5$), dan 1 gangguan terlewat ($FN = 1$). Maka $\text{Precision} = 15/20 = 75\%$, $\text{Recall} = 15/16 = 93,75\%$, dan $\text{FAR} = 5/30 \approx 0,17\text{ alarm/hari}$. Latihan: Hitung ulang precision dan recall jika penyesuaian debounce mengurangi $FP$ menjadi 2 tetapi $FN$ naik menjadi 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian antarmuka visual alarm yang menjadi cakupan Buku 54.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4C–4E. Terhubung ke Bab 9 (beban kognitif operator). Sumber: ISO 17359:2018; ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk terlalu banyak alarm berprioritas sama sehingga operator mulai mematikan atau mengabaikan seluruh bunyi peringatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prognostik Sederhana dan Estimasi Sisa Umur Pakai (RUL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menerjemahkan tren degradasi menjadi perkiraan sisa umur pakai (Remaining Useful Life) secara jujur beserta ketidakpastiannya.</p>
  <details>
  <summary><h3>A. Perbedaan Diagnostik Kondisi dan Prognostik Sisa Umur Pakai</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas informasi antara mendeteksi keadaan saat ini dan meramalkan waktu kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keluaran diagnostik dan prognostik serta menjelaskan syarat minimum kelayakan prediksi RUL.</p>
  <h4>Poin bahasan</h4><ul><li>Diagnostik menjawab pertanyaan apa yang sedang terjadi dan di mana letak gangguannya.</li><li>Prognostik menjawab berapa lama lagi komponen dapat beroperasi aman sebelum melewati ambang kegagalan.</li><li>Ketidakpastian prediksi wajib disampaikan dalam bentuk rentang, bukan satu angka pasti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sisa umur pakai didefinisikan sebagai $RUL(t) = t_f - t$, dengan $t_f$ adalah waktu pertama indikator kesehatan $h(t)$ diperkirakan melintasi ambang kegagalan $h_{\text{fail}}$. Pernyataan rekayasa harus menyertakan interval kepercayaan, misalnya $[RUL_{\text{low}}, RUL_{\text{high}}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kelayakan: (1) pastikan tren degradasi $h(t)$ bersifat monoton dan dapat dibedakan dari derau; (2) tentukan $h_{\text{fail}}$ dari batas aman komponen; (3) bila jumlah titik tren masih sedikit atau beban sangat fluktuatif, tahan angka RUL dan laporkan hanya sebagai status tren.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Indikator keausan pahat bernilai $0,18\text{ mm}$ dengan ambang ganti $0,30\text{ mm}$ dan laju tumbuh $0,02\text{ mm/jam}$. Estimasi nominal adalah $RUL = (0,30 - 0,18)/0,02 = 6\text{ jam}$, namun dengan variasi beban dilaporkan sebagai rentang aman $4\text{–}7\text{ jam}$. Latihan: Jelaskan mengapa angka RUL tidak layak ditampilkan ketika data baru naik sekali akibat lonjakan beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model deep learning sekuensial (LSTM/Transformer) untuk RUL; pengantar AI tersemat ada di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4D–4E. Terhubung ke Bab 5B–5E dan Bab 6 (ISO 17359). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tren abnormal tunggal secara otomatis menghasilkan estimasi sisa umur pakai yang akurat.</p>
  </details>
  <details>
  <summary><h3>B. Ekstrapolasi Tren Linear dan Eksponensial untuk Degradasi Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model matematis sederhana guna memperkirakan waktu menuju ambang batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung proyeksi RUL menggunakan regresi linear dan model laju pertumbuhan eksponensial sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Model linear cocok untuk keausan seragam seperti kampas rem atau erosi ringan.</li><li>Model eksponensial mencerminkan degradasi yang mempercepat diri seperti kelelahan bantalan.</li><li>Bahaya ekstrapolasi jauh ke depan tanpa validasi rezim beban.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model linear: $h(t) = h_0 + b\,t \Rightarrow RUL = \frac{h_{\text{fail}} - h(t)}{b}$ (dengan $b > 0$). Model eksponensial: $h(t) = h_0 e^{c t} \Rightarrow RUL = \frac{\ln(h_{\text{fail}} / h(t))}{c}$ (dengan $c > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) plot data $h(t)$ terhadap waktu operasi aktual (bukan waktu kalender); (2) bandingkan kecocokan kurva linear vs eksponensial dengan koefisien $R^2$; (3) hitung $RUL$; (4) perbarui estimasi setiap kali batch data baru masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Getaran bantalan saat ini $h(t) = 2,5\text{ mm/s}$, ambang $h_{\text{fail}} = 7,1\text{ mm/s}$. Dengan model eksponensial berlaju $c = 0,04\text{ /hari}$, maka $RUL = \ln(7,1 / 2,5)/0,04 = \ln(2,84)/0,04 \approx 1,0438/0,04 \approx 26,1\text{ hari}$. Latihan: Hitung $RUL$ dengan model linear bila laju kenaikan konstan $b = 0,15\text{ mm/(s}\cdot\text{hari)}$.</p>
  <h4>Batas Cakupan</h4><p>Model hanya berlaku selama profil beban dan kondisi pelumasan tetap serupa dengan periode pengambilan data.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A. Terhubung ke Bab 5C (rentang ketidakpastian). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu kalender padahal mesin hanya beroperasi 1 shift per hari sehingga membiaskan laju degradasi.</p>
  </details>
  <details>
  <summary><h3>C. Menyajikan Ketidakpastian dan Interval Kepercayaan Prediksi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari rasa percaya diri palsu pada jadwal perawatan dengan menampilkan batas konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang RUL bawah dan atas dari variasi laju degradasi.</p>
  <h4>Poin bahasan</h4><ul><li>Sumber ketidakpastian: derau sensor, fluktuasi beban, dan perbedaan antar-komponen.</li><li>Perhitungan batas bawah konservatif (worst-case rate) untuk penjadwalan suku cadang.</li><li>Komunikasi visual rentang RUL kepada perencana pemeliharaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila laju degradasi linear memiliki estimasi rata-rata $\bar{b}$ dan simpangan baku $s_b$, batas konservatif atas laju adalah $b_{\max} = \bar{b} + k\,s_b$ (misalnya $k = 1,96$ atau $2$), sehingga $RUL_{\text{min}} = \frac{h_{\text{fail}} - h(t)}{b_{\max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) hitung variasi laju dari jendela pengamatan sebelumnya; (2) hitung $RUL_{\text{nom}}$ dan $RUL_{\text{min}}$; (3) gunakan $RUL_{\text{min}}$ untuk menentukan batas paling lambat pemesanan suku cadang dan jadwal berhenti mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih menuju batas keausan adalah $h_{\text{fail}} - h(t) = 1,20\text{ mm}$. Laju rata-rata $\bar{b} = 0,040\text{ mm/jam}$ dengan $s_b = 0,005\text{ mm/jam}$. Untuk $k = 2$, $b_{\max} = 0,050\text{ mm/jam}$, maka $RUL_{\text{nom}} = 30,0\text{ jam}$ dan $RUL_{\text{min}} = 24,0\text{ jam}$. Latihan: Hitung $RUL_{\text{max}}$ dengan $b_{\min} = \bar{b} - 2s_b$ dan interpretasikan artinya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan sederhana ini mengasumsikan laju degradasi berdistribusi mendekati simetris; untuk data kecil gunakan faktor pengaman tambahan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5B. Terhubung ke Bab 5D (jendela intervensi). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan pergantian komponen tepat di angka RUL nominal sehingga berisiko rusak mendadak sebelum waktu perawatan tiba.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan RUL dengan Waktu Tunggu Suku Cadang (Lead Time)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan prediksi teknis menjadi keputusan pengadaan dan jendela pemeliharaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah sebuah aset memiliki waktu peringatan cukup untuk perawatan terencana.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan $RUL_{\text{min}}$ terhadap waktu tunggu pemesanan dan penjadwalan (lead time).</li><li>Konsep P-F interval: jarak waktu dari deteksi kegagalan potensial hingga kegagalan fungsional.</li><li>Aturan eskalasi bila margin waktu menipis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Margin keputusan perawatan: $M_t = RUL_{\text{min}} - (T_{\text{lead}} + T_{\text{prep}})$, di mana $T_{\text{lead}}$ adalah waktu tiba suku cadang dan $T_{\text{prep}}$ waktu persiapan teknisi serta jadwal berhenti lini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tindak lanjut: (1) bila $M_t > 0$, jadwalkan perawatan pada slot berhenti terencana terdekat; (2) bila $M_t \le 0$, aktifkan tindakan mitigasi seperti penurunan beban kerja (derating), stok darurat, atau inspeksi lebih rapat; (3) perbarui data $T_{\text{lead}}$ secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi $RUL_{\text{min}} = 18\text{ hari}$, waktu pengiriman bantalan $T_{\text{lead}} = 12\text{ hari}$, dan persiapan jadwal $T_{\text{prep}} = 2\text{ hari}$. Margin $M_t = 18 - (12 + 2) = +4\text{ hari}$ (layak dijadwalkan). Latihan: Jika pemasok mengalami keterlambatan sehingga $T_{\text{lead}} = 17\text{ hari}$, tentukan $M_t$ dan dua tindakan mitigasi yang relevan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi stok multi-gudang atau model biaya persediaan EOQ.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C. Terhubung ke Bab 6B (integrasi perintah kerja). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor mahal pada komponen dengan P-F interval lebih pendek dari waktu respons minimum teknisi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Etis dan Teknis Penggunaan Prediksi pada Keputusan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa prediksi RUL tidak boleh menggantikan batas inspeksi wajib keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen yang boleh dikelola berbasis kondisi dari komponen wajib ganti berbasis standar keselamatan.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen keselamatan kritis (rem darurat, kait angkat, katup pelepas tekanan) wajib mengikuti batas regulasi.</li><li>Prognostik berfungsi sebagai peringatan dini tambahan, bukan izin memperpanjang umur melebihi batas hukum.</li><li>Kewajiban transparansi keterbatasan model kepada pengawas keselamatan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Interval ganti aktual komponen keselamatan dibatasi oleh $T_{\text{aktual}} = \min(T_{\text{regulasi}}, T_{\text{RUL,min}})$, sehingga perangkat lunak tidak pernah memperpanjang batas inspeksi resmi meskipun sensor masih menunjukkan kondisi sehat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tata kelola: (1) klasifikasikan seluruh komponen ke kategori produksi versus keselamatan kritis; (2) kunci batas regulasi pada sistem perencanaan perawatan; (3) gunakan data RUL hanya untuk mempercepat intervensi jika degradasi datang lebih awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel sling derek memiliki batas regulasi inspeksi 12 bulan ($T_{\text{regulasi}}$), sedangkan estimasi tren menunjukkan aman hingga 18 bulan. Maka $T_{\text{aktual}} = \min(12, 18) = 12\text{ bulan}$. Latihan: Jelaskan keputusan yang benar bila tren menunjukkan potensi retak pada bulan ke-8.</p>
  <h4>Batas Cakupan</h4><p>Bukan nasihat hukum keselamatan kerja. Pemeriksaan kepatuhan mengacu pada regulasi nasional dan standar spesifik mesin terkait.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D. Terhubung ke Bab 10 (keselamatan mesin cerdas). Sumber: ISO 12100:2010; ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian komponen keselamatan yang sudah melewati batas umur pabrikan semata karena indikator sensor belum menyala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemeliharaan Berbasis Kondisi Terintegrasi dengan Arsitektur ISO 17359</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tata kelola menyeluruh pemantauan kondisi mesin sesuai pedoman ISO 17359:2018 agar program diagnostik berkelanjutan.</p>
  <details>
  <summary><h3>A. Alur Kerja Pemantauan Kondisi Berdasarkan ISO 17359:2018</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan pemilihan sensor, akuisisi data, diagnosis, dan tindakan korektif dalam satu siklus standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan enam tahap inti kerangka kerja pemantauan kondisi mesin menurut ISO 17359:2018.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis biaya-manfaat dan audit peralatan awal.</li><li>Identifikasi unit aset-mode kegagalan (asset-failure-mode units).</li><li>Desain pengukuran, baseline, diagnosis, prognosis, dan umpan balik perbaikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks prioritas cakupan pemantauan: $C_m = \frac{N_{\text{mode,terpantau}}}{N_{\text{mode,kritis}}} \times 100\%$, di mana $N_{\text{mode,kritis}}$ adalah daftar mode kegagalan dominan dari analisis kekritisan mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan sesuai standar: (1) dokumentasikan fungsi mesin dan konsekuensi kegagalan; (2) pilih teknik ukur yang sesuai mekanisme rusak (bukan sekadar memakai sensor yang tersedia); (3) tetapkan protokol lokasi dan interval ukur; (4) tutup siklus dengan pencatatan hasil perbaikan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kompresor memiliki 8 mode kegagalan kritis; 6 di antaranya sudah dipantau dengan kombinasi getaran, suhu, dan tekanan, sehingga $C_m = 6/8 \times 100\% = 75\%$. Latihan: Untuk 2 mode yang belum terpantau (misalnya kebocoran katup internal), tentukan apakah lebih tepat dipantau kontinu atau berkala.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kerangka metodologis umum ISO 17359:2018; rincian teknik analisis kegagalan DFMEA lintas-domain ada di Buku 56.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4 dan Bab 5. Terhubung ke Bab 6B–6E. Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Memasang pemantauan kontinu pada seluruh bagian mesin tanpa analisis kekritisan dan manfaat ekonomi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Pemantauan Kontinu vs Berkala (Periodic)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan strategi frekuensi pengambilan data berdasarkan laju perkembangan kerusakan dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan suatu komponen memerlukan sensor online kontinu dan kapan cukup inspeksi rute berkala.</p>
  <h4>Poin bahasan</h4><ul><li>ISO 17359 mencakup kedua strategi: kontinu dan berkala.</li><li>Faktor penentu: kecepatan degradasi (P-F interval), aksesibilitas lokasi, dan dampak henti produksi.</li><li>Perbedaan antara interval inspeksi dan laju sampling di dalam satu sesi pengukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis interval inspeksi berkala: $T_{\text{inspeksi}} \le \frac{T_{PF}}{2}$ hingga $\frac{T_{PF}}{3}$, agar kerusakan potensial berpeluang tertangkap sebelum mencapai kegagalan fungsional. Bila $T_{PF}$ hanya hitungan jam atau lokasi berbahaya, wajib pemantauan kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) perkirakan $T_{PF}$ setiap mode kegagalan; (2) nilai risiko keselamatan dan hambatan akses teknisi; (3) bandingkan biaya sensor permanen terhadap kerugian henti satu kali; (4) tetapkan metode dan interval ukur terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keausan sabuk V diperkirakan memiliki $T_{PF} = 6\text{ minggu}$. Dengan pembagi 3, interval inspeksi berkala maksimal adalah $T_{\text{inspeksi}} = 6/3 = 2\text{ minggu}$. Latihan: Tentukan strategi pemantauan untuk bearing spindel berkecepatan tinggi di ruang tertutup yang memiliki $T_{PF} = 10\text{ jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi perangkat keras instrumen portabel secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Terhubung ke Bab 6C (protokol ketertelusuran pengukuran). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju sampling akuisisi sinyal (misalnya 10 kHz) dengan interval kunjungan inspeksi bulanan.</p>
  </details>
  <details>
  <summary><h3>C. Protokol Pengukuran dan Ketertelusuran Data Kondisi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa dua pengukuran pada waktu berbeda benar-benar dapat dibandingkan secara valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar protokol ukur minimum agar data historis tidak terdistorsi oleh perubahan metode.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi titik ukur tetap, orientasi sumbu sensor, dan cara pemasangan.</li><li>Pencatatan konteks operasi (kecepatan, beban, suhu sekitar) saat data diambil.</li><li>Penandaan tanggal kalibrasi sensor dan versi protokol pengolahan sinyal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan protokol diukur sebagai $K_p = \frac{N_{\text{rekaman,lengkap}}}{N_{\text{rekaman,total}}} \times 100\%$, di mana rekaman lengkap wajib memuat minimal 5 atribut: ID titik, waktu, rezim operasi, nilai ukur/satuan SI, dan status kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) beri tanda fisik titik ukur pada bodi mesin; (2) kunci parameter pemrosesan sinyal (filter, jendela, satuan); (3) wajibkan pencatatan status beban saat pengambilan data; (4) tandai rekaman tidak lengkap agar tidak dipakai menghitung baseline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 500 rekaman suhu dan getaran selama satu bulan, 480 memuat seluruh 5 atribut wajib sehingga $K_p = 480/500 \times 100\% = 96\%$. Latihan: Jelaskan bias apa yang muncul jika lokasi penempatan sensor getaran bergeser 15 cm dari rumah bantalan.</p>
  <h4>Batas Cakupan</h4><p>Detail teknis pemasangan mekanik akselerometer (ISO 5348) dirujuk ke buku sensor terkait.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B. Terhubung ke Bab 6D (penutupan siklus umpan balik). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan data getaran yang diambil pada kondisi mesin tanpa beban dengan data saat beban puncak.</p>
  </details>
  <details>
  <summary><h3>D. Penutupan Siklus Umpan Balik: Dari Peringatan ke Work Order</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap diagnosis sistem menghasilkan tindakan nyata dan memperkaya basis pengetahuan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur integrasi peringatan diagnostik ke perintah kerja pemeliharaan dan pelaporan hasil.</p>
  <h4>Poin bahasan</h4><ul><li>Keterkaitan peringatan dengan tiket kerja di CMMS/ERP pabrik.</li><li>Kewajiban verifikasi temuan fisik setelah mesin dibuka (confirmed vs unconfirmed defect).</li><li>Pembaruan ambang alarm dan pelatihan ulang aturan berdasarkan hasil lapangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penutupan siklus: $R_{cl} = \frac{N_{\text{tiket,berumpan\_balik}}}{N_{\text{tiket,diagnostik}}} \times 100\%$, mengukur seberapa disiplin tim melaporkan kembali hasil inspeksi aktual untuk perbaikan berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alur kerja: (1) peringatan terkonfirmasi otomatis membuka tiket inspeksi berprioritas; (2) teknisi memeriksa kondisi fisik dan mengambil foto/pengukuran; (3) teknisi memilih kode temuan baku (benar rusak, salah deteksi, atau aus wajar); (4) tim rekayasa meninjau bulanan untuk menyempurnakan ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 40 tiket diagnostik dalam satu kuartal, 34 dilengkapi laporan verifikasi teknisi sehingga $R_{cl} = 34/40 \times 100\% = 85\%$. Latihan: Identifikasi 2 dampak negatif bila tim pemeliharaan menutup tiket tanpa mengisi kode temuan aktual.</p>
  <h4>Batas Cakupan</h4><p>Topik integrasi data tingkat MES dan perhitungan OEE dibahas khusus pada Buku 55.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C. Terhubung ke Bab 6E (evaluasi manfaat ekonomi). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dasbor diagnostik terpisah total dari alur perintah kerja harian teknisi pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Biaya-Manfaat Ringkas Program Pemantauan Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah investasi sensor dan perangkat lunak diagnostik sebanding dengan pengurangan downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung masa balik modal sederhana (simple payback) program pemantauan kondisi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen biaya: sensor, instalasi, kalibrasi, dan waktu analisis tahunan.</li><li>Komponen manfaat: downtime terhindari, penghematan suku cadang akibat deteksi dini, dan kualitas terjaga.</li><li>Menghindari perhitungan ganda atas produksi yang masih dapat dikejar di shift lain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan tahunan bersih: $S_{\text{net}} = (H_{\text{hindar}} \cdot C_{\text{dt}} + S_{\text{part}}) - C_{\text{op}}$, dengan $H_{\text{hindar}}$ jam downtime terhindari/tahun, $C_{\text{dt}}$ biaya henti per jam, dan $C_{\text{op}}$ biaya operasi program. Masa balik modal: $PB = I_0 / S_{\text{net}}$ (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) gunakan catatan downtime historis realistis; (2) hitung biaya per jam henti untuk mesin leher botol (bottleneck); (3) kurangi biaya kalibrasi dan langganan tahunan; (4) laporkan $PB$ disertai asumsi skenario konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Investasi awal sensor & setup $I_0 = \text{Rp}90\text{ juta}$. Program mencegah $H_{\text{hindar}} = 12\text{ jam/tahun}$ downtime pada mesin dengan $C_{\text{dt}} = \text{Rp}6\text{ juta/jam}$, ditambah penghematan suku cadang $S_{\text{part}} = \text{Rp}18\text{ juta}$, dengan biaya operasi $C_{\text{op}} = \text{Rp}15\text{ juta}$. Maka $S_{\text{net}} = (72 + 18) - 15 = \text{Rp}75\text{ juta/tahun}$ dan $PB = 90/75 = 1,2\text{ tahun}$. Latihan: Hitung $PB$ jika downtime terhindari hanya $8\text{ jam/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Model payback sederhana tidak memperhitungkan nilai waktu uang atau pajak; gunakan hanya sebagai saringan kelayakan awal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A–6D. Menutup bagian adaptif/diagnostik dan berlanjut ke Bab 7 (human-centric design). Sumber: ISO 17359:2018.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi 100% seluruh kerusakan mesin dapat dicegah tanpa memperhitungkan mode gagal yang tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Desain Mesin Berpusat pada Manusia (Human-Centric Design)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan prinsip ISO 9241-210:2019 dalam konteks perancangan fisik dan alur kerja mesin cerdas agar mendukung kemampuan operator.</p>
  <details>
  <summary><h3>A. Prinsip Dasar Human-Centred Design Menurut ISO 9241-210:2019</h3></summary>
  <p><strong>Catatan:</strong> Mengadopsi prinsip desain berpusat pada manusia ke dalam siklus rekayasa mekatronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan dan menerapkan enam prinsip desain berpusat pada manusia saat merancang sistem mesin baru.</p>
  <h4>Poin bahasan</h4><ul><li>Pemahaman eksplisit terhadap pengguna, tugas, dan lingkungan pabrik.</li><li>Pelibatan operator sepanjang perancangan dan evaluasi.</li><li>Iterasi prototipe berdasarkan umpan balik nyata serta tim lintas disiplin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keterlibatan pengguna diukur dalam siklus desain sebagai rasio skenario teruji: $R_u = \frac{N_{\text{skenario,diuji\_operator}}}{N_{\text{skenario,total}}} \times 100\%$, meliputi operasi normal, pergantian produk, pembersihan, dan pemulihan macet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat aktivitas iteratif ISO 9241-210:2019: (1) pahami dan tetapkan konteks penggunaan; (2) susun kebutuhan pengguna dan organisasi; (3) hasilkan solusi rancangan; (4) evaluasi rancangan terhadap kebutuhan dengan melibatkan operator langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin kemas memiliki 12 skenario tugas utama; sebelum produksi massal, 10 skenario telah diuji langsung bersama operator shift pagi dan malam ($R_u = 83,3\%$). Latihan: Sebutkan 2 skenario pemulihan gangguan yang sering dilupakan saat pengujian di laboratorium pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas proses desain tingkat sistem. Spesifikasi visual tombol dan tata letak layar HMI dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Terhubung ke Bab 7B–7F. Sumber: ISO 9241-210:2019; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Hanya melibatkan operator pada hari serah terima akhir ketika perubahan struktur mesin sudah sangat mahal.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Konteks Penggunaan dan Variasi Kemampuan Operator</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kondisi lingkungan kerja nyata serta keragaman fisik dan pengalaman pengguna mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun profil konteks penggunaan yang mencakup pencahayaan, kebisingan, APD, dan variasi postur.</p>
  <h4>Poin bahasan</h4><ul><li>Variasi tinggi badan, jangkauan tangan, dan kekuatan genggam antar-operator.</li><li>Hambatan pemakaian sarung tangan kerja, kacamata pelindung, atau pelindung telinga.</li><li>Perbedaan kebutuhan antara operator pemula, berpengalaman, dan teknisi pemeliharaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jangkauan kontrol fisik aman mengacu pada persentil antropometri populasi kerja ($P_5$ untuk jangkauan terjauh agar dapat diraih operator bertubuh kecil, dan $P_{95}$ untuk ruang gerak bebas kepala/kaki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) observasi langsung di lantai pabrik pada jam kerja nyata; (2) catat suhu, tingkat kebisingan, debu, dan pencahayaan; (3) uji apakah operator dapat mengoperasikan kontrol sambil mengenakan APD lengkap; (4) susun tabel kebutuhan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika jarak tuas pengaman manual dihitung dari operator $P_{50}$ ($680\text{ mm}$), operator $P_5$ ($600\text{ mm}$) harus membungkuk berulang kali. Solusi: tempatkan tuas pada jarak $\le 580\text{ mm}$. Latihan: Identifikasi 2 masalah pengoperasian panel bila operator diwajibkan memakai sarung tangan tahan panas tebal.</p>
  <h4>Batas Cakupan</h4><p>Standar antropometri rinci per negara dan analisis biomekanika lengkap berada pada rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A. Terhubung ke Bab 9 (kenyamanan dan aksesibilitas). Sumber: ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Merancang mesin di ruang kantor ber-AC dengan asumsi semua operator memiliki postur dan keahlian sama seperti perancang.</p>
  </details>
  <details>
  <summary><h3>C. Transparansi Aksi Mesin dan Kemudahan Prediksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator selalu memahami apa yang sedang dilakukan mesin adaptif dan mengapa ia melakukannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang mekanisme umpan balik status yang jelas agar perilaku adaptif mesin tidak mengejutkan operator.</p>
  <h4>Poin bahasan</h4><ul><li>Risiko automation surprise saat mesin mengubah kecepatan atau arah secara otonom.</li><li>Indikasi status niat mesin (status saat ini, mode adaptif aktif, alasan penyesuaian).</li><li>Bahasa pesan status yang ringkas dan operasional.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu pemahaman status (situation awareness lag) $\Delta t_{SA}$ adalah durasi dari berubahnya mode adaptif mesin hingga operator mengenali perubahan tersebut secara tepat saat diuji pada simulasi tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain transparansi: (1) daftarkan semua perubahan perilaku otomatis yang signifikan; (2) rancang penanda visual/auditori yang berbeda dari alarm bahaya; (3) tampilkan alasan singkat perubahan (misalnya 'menurunkan laju 15% karena torsi meningkat'); (4) uji $\Delta t_{SA}$ bersama operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji skenario, penambahan teks alasan perubahan kecepatan menurunkan waktu reaksi pengenalan operator dari $\Delta t_{SA} = 8,5\text{ s}$ menjadi $3,2\text{ s}$ (turun $62,4\%$). Latihan: Tulis satu kalimat notifikasi ringkas saat mesin mengaktifkan mode siaga hemat energi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prinsip desain grafis, palet warna, atau hierarki layar SCADA/HMI secara rinci (rujuk Buku 54).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A dan Bab 7A. Terhubung ke Bab 8 (kolaborasi manusia–mesin). Sumber: ISO 9241-210:2019; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan algoritma adaptif mengubah kecepatan atau torsi secara diam-diam tanpa pemberitahuan yang mudah dimengerti operator.</p>
  </details>
  <details>
  <summary><h3>D. Kendali Akhir di Tangan Manusia (Human-in-the-Loop Override)</h3></summary>
  <p><strong>Catatan:</strong> Merancang mekanisme pengambilalihan kendali manual yang aman dan bebas konflik saat kondisi tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat dan prosedur alih mode dari otomatis-adaptif ke manual atau berhenti terkendali.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip manusia tetap berhak mengintervensi operasi saat menilai situasi tidak aman.</li><li>Bumpless transfer saat berpindah antara mode otomatis dan manual.</li><li>Pencatatan log alasan override untuk pembelajaran sistem.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi intervensi operator dinyatakan dengan $R_{ov} = \frac{N_{\text{override}}}{T_{\text{shift}}}$ (kali per shift). Lonjakan $R_{ov}$ menandakan ketidaksesuaian model adaptif terhadap kondisi lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) sediakan mode alih manual yang terlindungi dari pemicu tak sengaja; (2) samakan posisi/kecepatan perintah saat alih mode agar mesin tidak menyentak; (3) pastikan override tidak pernah mem-bypass rangkaian pengaman keselamatan; (4) tinjau catatan $R_{ov}$ setiap minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rata-rata $R_{ov}$ pada mesin cetak normal adalah $1,5\text{ kali/shift}$. Setelah pergantian pemasok bahan baku, $R_{ov}$ melonjak menjadi $8,0\text{ kali/shift}$ (naik $433\%$), memicu audit ulang batas adaptasi. Latihan: Mengapa operator tetap dilarang mem-bypass interlock pintu saat berada di mode manual?</p>
  <h4>Batas Cakupan</h4><p>Ketentuan rangkaian keselamatan dan mode hold-to-run mengacu pada standar keselamatan mesin terkait (ISO 12100 dan Buku 34).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7C. Terhubung ke Bab 8B dan Bab 10. Sumber: ISO 9241-210:2019; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Menghapus fungsi alih manual karena keyakinan berlebihan bahwa algoritma adaptif tidak pernah keliru.</p>
  </details>
  <details>
  <summary><h3>E. Desain untuk Pemeliharaan yang Manusiawi (Human-Centric Maintainability)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mesin cerdas mudah diperiksa, dibersihkan, dan diservis tanpa postur berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria aksesibilitas fisik dan waktu bongkar-pasang pada titik servis rutin.</p>
  <h4>Poin bahasan</h4><ul><li>Penempatan titik pelumasan, filter, dan konektor sensor di zona jangkauan nyaman.</li><li>Penandaan warna dan penguncian antarmuka (poka-yoke) untuk mencegah salah pasang.</li><li>Pengurangan kebutuhan perkakas khusus pada perawatan harian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi akses servis dapat dinilai dari waktu rata-rata perbaikan (MTTR) komponen rutin dan indeks pengurangan langkah bongkar-pasang: $\Delta S = \frac{S_{\text{lama}} - S_{\text{baru}}}{S_{\text{lama}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi 5 aktivitas servis paling sering; (2) peragakan prosedur dengan perkakas nyata bersama teknisi; (3) hitung jumlah baut, penutup, dan postur membungkuk; (4) ubah penempatan modul hingga aman dan cepat diakses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan filter udara dan port diagnostik dari belakang panel ke pintu servis samping menurunkan langkah kerja dari 14 menjadi 5 langkah ($\Delta S = 64,3\%$) dan memangkas waktu ganti dari $22\text{ menit}$ menjadi $6\text{ menit}$. Latihan: Berikan 2 contoh desain poka-yoke mekanik atau elektrik pada penggantian sensor mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak bengkel pabrik penuh atau manajemen stok suku cadang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7B. Terhubung ke Bab 15 (kemudahan pembongkaran dan sirkularitas). Sumber: ISO 9241-210:2019; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor atau komponen aus di bagian paling dalam mesin tanpa pintu akses inspeksi.</p>
  </details>
  <details>
  <summary><h3>F. Uji Kebergunaan Awal dengan Prototipe Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi alur kerja mesin bersama operator menggunakan simulasi fisik maupun mockup cepat sebelum fabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol uji tugas dan menghitung tingkat keberhasilan tugas (task success rate).</p>
  <h4>Poin bahasan</h4><ul><li>Uji dengan mockup karton, model 3D skala penuh, atau simulasi perangkat lunak.</li><li>Pengukuran efektivitas (tingkat selesai tugas), efisiensi (waktu tugas), dan kepuasan pengguna.</li><li>Siklus perbaikan cepat sebelum pembekuan desain mekanik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keberhasilan tugas: $TSR = \frac{N_{\text{berhasil\_tanpa\_bantuan}}}{N_{\text{percobaan}}} \times 100\%$. Kriteria awal yang baik untuk tugas kritis sebelum rilis adalah $TSR \ge 95\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: (1) siapkan 3–5 skenario tugas nyata (setup, pulih macet, ganti sensor); (2) rekrut 5–8 operator lintas pengalaman; (3) amati tanpa memandu di tengah percobaan; (4) catat titik kebingungan dan perbaiki desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji pergantian cetakan dengan 8 operator dalam 2 percobaan masing-masing ($N = 16$), 13 percobaan selesai tepat tanpa bantuan ($TSR = 13/16 = 81,25\%$). Setelah panduan warna dan pin pemandu ditambahkan, $TSR$ naik ke $16/16 = 100\%$. Latihan: Rancang 2 skenario uji singkat untuk fitur self-diagnostik mesin.</p>
  <h4>Batas Cakupan</h4><p>Metode uji ini bersifat pengantar dan praktis untuk desain mesin. Pengujian psikometri instrumen kuesioner beban kerja dirujuk ke Bidang 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A–7E. Terhubung ke Bab 8 (kolaborasi manusia–mesin). Sumber: ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Meminta perancang sendiri yang mencoba prototipe lalu menyimpulkan mesin sudah mudah digunakan oleh semua orang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kolaborasi Manusia–Mesin dan Alokasi Fungsi yang Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada pembagian tugas komplementer antara manusia dan mesin tanpa mengulang standar keselamatan cobot yang dibahas di Buku 34.</p>
  <details>
  <summary><h3>A. Prinsip Pembagian Tugas Komplementer (Human vs Machine)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fungsi mana yang paling tepat dijalankan oleh sistem otomatis dan mana yang membutuhkan penilaian manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria alokasi fungsi berbasis kekuatan kognitif dan fisik manusia serta keunggulan presisi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan mesin: konsistensi repetitif, presisi tinggi, ketahanan terhadap beban berat dan lingkungan ekstrem.</li><li>Keunggulan manusia: fleksibilitas terhadap situasi tak terduga, penalaran konteks, dan penilaian mutu kompleks.</li><li>Pendekatan kolaboratif saling melengkapi, bukan penggantian membabi buta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alokasi fungsi dievaluasi menggunakan skor kesesuaian $F_k = w_1 P_{\text{presisi}} + w_2 P_{\text{fleksibilitas}} + w_3 P_{\text{beban\_fisik}}$, di mana tugas dengan tuntutan presisi dan beban fisik tinggi diarahkan ke mesin, sedangkan tugas fleksibilitas tinggi tetap melibatkan manusia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alokasi: (1) urai proses menjadi sub-tugas atomik; (2) beri nilai tuntutan gaya, pengulangan, ketelitian, dan pengambilan keputusan; (3) tentukan pelaksana (mesin, manusia, atau berbagi kendali); (4) periksa transisi serah terima antar-pelaksana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perakitan rumah motor, pengencangan 8 baut torsi presisi ($12\text{ N}\cdot\text{m}$) dialokasikan ke mesin, sedangkan pemasangan kabel fleksibel tipis dan pemeriksaan visual cacat warna dialokasikan ke operator. Latihan: Tentukan alokasi fungsi untuk proses pemuatan blok baja 25 kg dan inspeksi permukaan akhir dengan variasi motif.</p>
  <h4>Batas Cakupan</h4><p>Standar gaya, kecepatan, dan pemisahan ruang cobot secara spesifik dibahas pada Buku 34 (Kontrol Mekatronika dan Robotika).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A–7C. Terhubung ke Bab 8B–8E. Sumber: Breque et al. (2021); ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Mengotomatiskan tugas yang penuh pengecualian sekaligus menyisakan tugas repetitif berat bagi operator manusia.</p>
  </details>
  <details>
  <summary><h3>B. Tingkatan Otonomi Mesin dan Transisi Kendali</h3></summary>
  <p><strong>Catatan:</strong> Memetakan spektrum kendali dari bantuan manual hingga operasi adaptif diawasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat otonomi yang sesuai untuk setiap sub-tugas berdasarkan konsekuensi kegagalan.</p>
  <h4>Poin bahasan</h4><ul><li>Tingkat rendah: mesin membantu tenaga fisik, keputusan penuh pada manusia.</li><li>Tingkat menengah: mesin merekomendasikan tindakan atau parameter, manusia mengonfirmasi.</li><li>Tingkat tinggi diawasi: mesin mengeksekusi otomatis di dalam koridor aman, manusia memantau pengecualian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konsekuensi risiko menentukan batas atas tingkat otonomi: semakin tinggi keparahan dampak potensi $S$, semakin wajib titik konfirmasi manusia sebelum eksekusi perubahan besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan: (1) nilai dampak kesalahan pada tiap sub-tugas; (2) tetapkan tingkat otonomi yang seimbang; (3) tentukan kondisi pemicu yang otomatis menurunkan tingkat otonomi (graceful degradation) saat ketidakpastian sensor meningkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyesuaian kecepatan konveyor dalam rentang $\pm 10\%$ beroperasi pada otonomi tinggi diawasi, tetapi perubahan recipe suhu lebih dari $\pm 25\,^\circ\text{C}$ wajib konfirmasi operator. Latihan: Tetapkan tingkat otonomi yang sesuai untuk penghitungan jadwal pelumasan versus pengubahan batas tekanan keselamatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendaraan otonom jalan raya maupun sistem senjata otonom.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8A dan Bab 7D. Terhubung ke Bab 8C (pencegahan degradasi keterampilan). Sumber: Breque et al. (2021); ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Memilih otonomi tertinggi tanpa mendefinisikan prosedur saat sistem meminta bantuan operator.</p>
  </details>
  <details>
  <summary><h3>C. Menjaga Kewaspadaan dan Mencegah Degradasi Keterampilan Operator</h3></summary>
  <p><strong>Catatan:</strong> Menghindari fenomena out-of-the-loop ketika mesin bekerja otomatis dalam waktu lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang interaksi berkala dan simulasi pelatihan agar operator tetap siap menangani keadaan darurat.</p>
  <h4>Poin bahasan</h4><ul><li>Risiko kebosanan dan hilangnya kesadaran situasi akibat otomasi pasif.</li><li>Bias kepercayaan berlebih (over-trust) terhadap keluaran sistem adaptif.</li><li>Pelatihan ulang berkala (refresher drill) untuk mode manual dan pemulihan gangguan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator kesiapsiagaan tim dapat dilacak melalui rasio jam pelatihan simulasi gangguan $R_{\text{drill}} = \frac{T_{\text{simulasi}}}{T_{\text{total,kerja}}} \times 100\%$ dan waktu rata-rata penyelesaian gangguan saat uji coba.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) libatkan operator pada tugas pemeriksaan mutu atau verifikasi kalibrasi berkala; (2) jalankan simulasi pemulihan manual tiap kuartal; (3) tampilkan indikator kepercayaan/ketidakpastian pada setiap rekomendasi adaptif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Operator lini menjalankan simulasi gangguan sensor 1 jam per bulan pada 176 jam kerja ($R_{\text{drill}} \approx 0,57\%$). Hasilnya, waktu pemulihan macet aktual turun dari $14\text{ menit}$ menjadi $6\text{ menit}$. Latihan: Jelaskan mengapa menampilkan angka keyakinan (misalnya 'rekomendasi: 72%') dapat mengurangi over-trust operator.</p>
  <h4>Batas Cakupan</h4><p>Kajian psikologi kognitif mendalam tentang atensi manusia berada pada cakupan Bidang 12 (Psikologi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8B. Terhubung ke Bab 9 (beban kognitif). Sumber: ISO 9241-210:2019; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelatihan operator tidak lagi dibutuhkan setelah mesin memiliki mode adaptif.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Kerja Fisik Bersama dan Sinkronisasi Irama Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kecepatan siklus mesin terhadap irama alami operator yang bekerja berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu siklus seimbang agar kolaborasi tidak memicu kelelahan atau bottleneck.</p>
  <h4>Poin bahasan</h4><ul><li>Masalah machine pacing: mesin memaksa irama terlalu cepat tanpa ruang jeda alami.</li><li>Buffer kecil antar-stasiun untuk menyerap variasi waktu tugas manusia.</li><li>Kesesuaian posisi serah terima benda kerja dengan ergonomi lengan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu siklus efektif sel kolaborasi: $CT_{\text{sel}} = \max(CT_{\text{mesin}}, CT_{\text{manusia}})$ bila serial, atau dengan buffer $B$ unit untuk menyerap simpangan baku waktu tugas manusia $\sigma_h$. Rata-rata beban pemanfaatan operator: $U_h = CT_{\text{manusia}} / CT_{\text{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelarasan: (1) ukur waktu tugas manusia pada beberapa siklus nyata; (2) pastikan $U_h$ berada pada rentang sehat ($0,75\text{–}0,85$) untuk memberi kelonggaran mikro; (3) sediakan mode laju adaptif yang mengikuti sinyal kesiapan operator (operator-paced).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Waktu siklus mesin $CT_{\text{mesin}} = 18\text{ s}$ dan rata-rata waktu tugas operator $CT_{\text{manusia}} = 14\text{ s}$. Beban pemanfaatan $U_h = 14/18 \approx 77,8\%$ (seimbang). Jika mesin dipercepat ke $14,5\text{ s}$, $U_h$ naik ke $96,6\%$ dan meningkatkan risiko kesalahan. Latihan: Hitung $CT_{\text{target}}$ minimum bila ingin menjaga $U_h \le 0,85$ pada $CT_{\text{manusia}} = 17\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis waktu gerakan baku (MTM/MOST) secara penuh maupun keselamatan fisik kontak cobot (rujuk Buku 34).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8A. Terhubung ke Bab 9A (kenyamanan kerja). Sumber: ISO 9241-210:2019; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Menyetel laju mesin tepat pada kecepatan maksimum sesaat operator tanpa memberi ruang pemulihan.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Umpan Balik Dua Arah pada Ruang Kerja Berbagi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan saluran isyarat non-layar (lampu, suara, isyarat gerak) yang cepat dikenali saat manusia berkolaborasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih modalitas isyarat yang tidak berbenturan dengan lingkungan bising atau terang pabrik.</p>
  <h4>Poin bahasan</h4><ul><li>Isyarat visual perimeter (status strip LED) untuk menunjukkan zona aktif mesin.</li><li>Isyarat audio dibedakan dari sirene bahaya dan disesuaikan terhadap kebisingan latar.</li><li>Konfirmasi fisik (tombol tekan/pedal) untuk menandai area sudah aman.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio keterdeteksian audio menuntut tingkat suara isyarat di atas kebisingan latar: $L_{\text{isyarat}} \ge L_{\text{latar}} + 10\text{ dB}$ (namun tidak melampaui batas kenyamanan telinga dan tetap mematuhi standar K3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) ukur $L_{\text{latar}}$ di dekat stasiun kerja; (2) bila $L_{\text{latar}}$ tinggi ($> 80\text{ dB}$), utamakan isyarat visual perimeter atau taktil; (3) uji apakah warna strip LED tidak membingungkan operator dengan buta warna; (4) pisahkan nada peringatan dari bunyi alarm darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang stamping memiliki kebisingan latar $L_{\text{latar}} = 82\text{ dB}$. Alih-alih menambah bel $92\text{ dB}$ yang melelahkan, desain menambahkan strip LED berkode pola gerak (kedip lambat saat siap, solid saat siklus aktif) sebagai penanda utama. Latihan: Tentukan kombinasi dua modalitas isyarat terbaik untuk stasiun pengepakan berdebu dengan operator memakai kacamata pelindung.</p>
  <h4>Batas Cakupan</h4><p>Detail perangkat lunak tampilan layar HMI dibahas pada Buku 54.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8D. Terhubung ke Bab 9 (aksesibilitas dan kenyamanan). Sumber: ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan bunyi bip kecil untuk pemberitahuan penting di ruang produksi yang sangat bising.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kenyamanan, Beban Kognitif, dan Aksesibilitas Operator pada Mesin Cerdas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas faktor manusia tingkat pengantar untuk memastikan mesin adaptif nyaman dioperasikan, rendah beban kognitif, dan inklusif.</p>
  <details>
  <summary><h3>A. Kenyamanan Fisik, Kebisingan, Getaran, dan Panas di Sekitar Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan paparan fisik lingkungan kerja sebagai bagian dari spesifikasi desain mekatronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi sumber kebisingan, getaran pegangan, dan radiasi panas mesin pada tingkat pengantar.</p>
  <h4>Poin bahasan</h4><ul><li>Sumber utama bising mekanik dan pneumatik (katup buang, roda gigi, kipas pendingin).</li><li>Pengurangan energi getaran di sumbernya melalui peredam atau keseimbangan putaran.</li><li>Penempatan saluran buang udara panas menjauh dari zona berdiri operator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi suara menurun terhadap jarak pada ruang bebas: $\Delta L = 20\log_{10}(r_2 / r_1)$ dB. Menggandakan jarak dari sumber titik menurunkan tekanan suara sekitar $6\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) identifikasi sumber bising dan panas utama dengan pengukuran awal; (2) pasang peredam suara (silencer) pada katup pneumatik dan isolasi getaran pada dudukan motor; (3) arahkan ventilasi panas ke atas; (4) verifikasi ulang di posisi telinga dan tangan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup pembuangan menghasilkan $84\text{ dB}$ pada jarak $1\text{ m}$. Jika posisi berdiri operator digeser ke $2\text{ m}$ (tanpa pantulan dinding besar), penurunan teoretis adalah $\Delta L = 20\log_{10}(2/1) \approx 6,0\text{ dB}$, menjadi sekitar $78\text{ dB}$. Latihan: Sebutkan 2 tindakan rekayasa pada sumber getaran untuk menekan kelelahan tangan operator.</p>
  <h4>Batas Cakupan</h4><p>Batas paparan hukum K3 secara rinci mengacu pada regulasi nasional dan rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7B. Terhubung ke Bab 9B–9E. Sumber: ISO 9241-210:2019; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Memasang penutup mesin rapat tanpa memperhitungkan jalur pembuangan panas sehingga justru memicu overheat dan kebisingan kipas.</p>
  </details>
  <details>
  <summary><h3>B. Manajemen Beban Kognitif dari Notifikasi dan Informasi Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kelebihan beban informasi akibat terlalu banyak indikator diagnostik dan rekomendasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prinsip pengungkapan bertingkat (progressive disclosure) untuk menjaga fokus operator.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan informasi ringkasan harian operator dari detail teknis insinyur.</li><li>Batas jumlah item keputusan serentak pada satu situasi darurat.</li><li>Prioritas informasi berbasis urgensi waktu tindak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan beban informasi: $N_{\text{tampil,primer}} \le 5\text{–}7$ indikator inti pada tampilan kerja normal, dengan tingkat detail lanjut tersembunyi di balik satu langkah navigasi untuk teknisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kurasi: (1) urutkan seluruh metrik diagnostik menurut urgensi; (2) tampilkan di lapisan utama hanya metrik yang menuntut aksi operator; (3) sembunyikan tren mentah dan diagnostik lanjutan di lapisan sekunder; (4) uji apakah operator masih mampu mengenali kondisi utama dalam waktu singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin menyiarkan 42 parameter sensor. Melalui pengungkapan bertingkat, operator hanya memantau 5 indikator inti (status siklus, mutu, daya per unit, kesehatan umum, dan peringatan aktif), mengurangi kepadatan tampilan sebesar $(42 - 5)/42 \approx 88,1\%$. Latihan: Dari daftar suhu bearing, tegangan DC bus, tekanan udara, kecepatan siklus, dan versi firmware, pilih 3 yang masuk lapisan primer operator.</p>
  <h4>Batas Cakupan</h4><p>Tata letak layar, kontras teks, dan navigasi panel HMI dibahas lebih rinci di Buku 54.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4F dan Bab 7C. Terhubung ke Bab 9C (aksesibilitas). Sumber: ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan seluruh data mentah rekayasa ke operator lini sehingga menyamarkan indikator bahaya yang paling mendesak.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Aksesibilitas dan Desain Inklusif untuk Keragaman Operator</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mesin dapat dioperasikan dengan aman oleh pekerja dengan variasi usia, tinggi, bahasa, dan ketajaman indra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa aspek aksesibilitas dasar mesin terhadap tiga kendala umum: penglihatan warna, tinggi badan, dan bahasa.</p>
  <h4>Poin bahasan</h4><ul><li>Redundansi bentuk/pola/ikon selain warna untuk mendukung pekerja buta warna.</li><li>Kemudahan penyesuaian ketinggian meja kerja atau pijakan kaki.</li><li>Penggunaan simbol standar internasional untuk mengatasi hambatan literasi bahasa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan aksesibilitas awal diukur dengan persentase butir daftar periksa terpenuhi: $I_a = \frac{N_{\text{terpenuhi}}}{N_{\text{butir}}} \times 100\%$, mencakup kode warna ganda, ketinggian jangkauan, ikon standar, dan pencahayaan lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit singkat: (1) uji semua penanda lampu/tombol dalam simulasi abu-abu (grayscale); (2) periksa tinggi jangkauan tombol sering tekan terhadap rentang ergonomis $900\text{–}1200\text{ mm}$; (3) pastikan petunjuk keselamatan memakai piktogram baku disertai teks sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daftar periksa memiliki 10 butir aksesibilitas; versi awal hanya memenuhi 6 butir ($I_a = 60\%$). Setelah penambahan ikon pada tombol status dan pijakan ketinggian adjustable, 9 butir terpenuhi ($I_a = 90\%$). Latihan: Berikan 1 solusi agar perbedaan status 'Berjalan' dan 'Gangguan' tetap terbaca tanpa bergantung pada warna hijau vs merah.</p>
  <h4>Batas Cakupan</h4><p>Aksesibilitas lanjutan untuk disabilitas spesifik membutuhkan asesmen spesialis ergonomi kerja di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7B dan Bab 9B. Terhubung ke Bab 9D (instruksi kerja digital). Sumber: ISO 9241-210:2019; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perbedaan warna merah dan hijau semata untuk membedakan status aman dan bahaya.</p>
  </details>
  <details>
  <summary><h3>D. Instruksi Kerja Digital yang Jelas dan Dapat Diakses Offline</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip kemudahan pakai dengan kebutuhan akses dokumentasi pada mesin modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang struktur panduan tugas singkat agar mudah diikuti saat operasi maupun gangguan.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah prosedural bernomor pendek dengan verifikasi visual tiap langkah.</li><li>Ketersediaan instruksi luring (offline) saat jaringan pabrik terputus.</li><li>Kesesuaian bahasa teknis sederhana (ringkas, kalimat aktif, satu aksi per kalimat).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kepadatan instruksi dijaga ringkas: maksimal $15\text{–}20$ kata per langkah aksi utama, dengan kode akses cepat (QR/kode mesin) menuju versi resmi terbaru yang selalu sinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan: (1) pecah panduan perbaikan menjadi daftar langkah pendek; (2) tempatkan peringatan keselamatan tepat sebelum langkah berisiko; (3) sediakan format PDF/HTML luring yang dapat diunduh; (4) selaraskan dengan aturan dokumentasi digital di Bab 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah paragraf naratif 95 kata menjadi 5 langkah bernomor masing-masing $\le 16$ kata memangkas waktu baca operator dan menekan risiko terlewatnya langkah penguncian katup. Latihan: Ubah kalimat panjang 'Pastikan daya dimatikan lalu tunggu lima menit dan buka penutup setelah tekanan nol' menjadi 3 langkah aksi bernomor.</p>
  <h4>Batas Cakupan</h4><p>Kewajiban hukum penyediaan instruksi kertas/digital sesuai Regulation (EU) 2023/1230 dibahas lebih mendalam pada Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9C. Terhubung ke Bab 16C. Sumber: ISO 9241-210:2019; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan panduan darurat hanya di tautan cloud tanpa salinan luring saat pabrik mengalami gangguan jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Mengumpulkan Umpan Balik Berkelanjutan dari Operator Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan pengalaman harian operator sebagai sumber perbaikan mesin adaptif setelah beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun kanal pelaporan friksi yang cepat dan mengukur tren perbaikan kenyamanan.</p>
  <h4>Poin bahasan</h4><ul><li>Pencatatan singkat keluhan ergonomi, alarm palsu, atau langkah kerja yang canggung.</li><li>Pemetaan friksi berdasarkan frekuensi dan keparahan.</li><li>Umpan balik kembali ke operator (you said, we did) untuk menjaga partisipasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio tindak lanjut umpan balik: $R_{fb} = \frac{N_{\text{masukan,ditindaklanjuti}}}{N_{\text{masukan,masuk}}} \times 100\%$, dipantau tiap triwulan agar siklus perbaikan tetap aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) sediakan kanal sederhana di dekat stasiun (kotak kartu atau formulir 30 detik); (2) klasifikasikan ke kategori keselamatan, adaptasi, kenyamanan, atau energi; (3) selesaikan perbaikan kecil cepat dalam 2 minggu; (4) umumkan hasilnya di papan tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam satu triwulan masuk 25 masukan operator; 19 di antaranya telah diselesaikan atau dijadwalkan jelas ($R_{fb} = 76\%$). Latihan: Rancang 3 pertanyaan ringkas untuk evaluasi bulanan kenyamanan penggunaan mesin adaptif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metodologi survei statistik populasi besar yang dibahas di Bidang 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7F dan Bab 9A–9D. Menutup tema human-centric dan berlanjut ke Bab 10 (keselamatan adaptif). Sumber: ISO 9241-210:2019.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan keluhan operator secara rutin namun tidak pernah menindaklanjuti atau menginformasikan status penyelesaiannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Keselamatan Adaptif dan Pengurangan Risiko Mesin Cerdas (ISO 12100)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan kerangka pengurangan risiko tiga langkah ISO 12100:2010 pada mesin yang memiliki fungsi adaptif dan perangkat lunak berubah.</p>
  <details>
  <summary><h3>A. Kerangka Tiga Langkah Pengurangan Risiko Menurut ISO 12100:2010</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan urutan wajib mitigasi bahaya dari desain aman inheren hingga informasi penggunaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hierarki tiga langkah pengurangan risiko ISO 12100 pada fitur mesin adaptif.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: desain aman inheren (menghilangkan bahaya atau mengurangi gaya/energi tanpa pelindung tambahan).</li><li>Langkah 2: pengamanan (safeguarding) dan tindakan protektif pelengkap seperti interlock dan tirai cahaya.</li><li>Langkah 3: informasi penggunaan (peringatan, pelatihan, dan prosedur aman).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Risiko merupakan kombinasi keparahan cedera $S$ dan probabilitas terjadinya cedera $P$: $R = f(S, P)$. Pengurangan risiko yang memadai menuntut urutan langkah 1 $\to$ 2 $\to$ 3 dan tidak boleh melompat langsung ke stiker peringatan bila bahaya dapat dieliminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur iteratif ISO 12100: (1) tetapkan batas mesin termasuk penyalahgunaan wajar (reasonably foreseeable misuse); (2) identifikasi seluruh bahaya; (3) estimasi dan evaluasi risiko; (4) terapkan langkah 1, 2, lalu 3 secara berurutan; (5) ulangi penilaian untuk risiko residual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotong otomatis adaptif, membatasi energi pegas/gaya pisau secara mekanik adalah langkah 1; menambah pelindung ber-interlock adalah langkah 2; menempel label 'Jaga Tangan' adalah langkah 3. Latihan: Klasifikasikan tindakan memasang safety relay kategori tinggi dan memberi panduan pelatihan operator ke dalam tiga langkah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip umum ISO 12100. Spesifikasi teknis keselamatan cobot (ISO/TS 15066) dirujuk ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2C dan Bab 8. Terhubung ke Bab 10B–10E. Sumber: ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pelindung fisik dengan sekadar label peringatan atau perangkat lunak non-keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Menilai Bahaya Baru dari Perilaku Adaptif dan Pembaruan Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi skenario gagal spesifik akibat perubahan parameter atau pembaruan logika mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftarkan bahaya yang timbul dari self-tuning, salah baca sensor, dan penyalahgunaan wajar.</p>
  <h4>Poin bahasan</h4><ul><li>Potensi lonjakan kecepatan atau torsi akibat estimator parameter divergen.</li><li>Bahaya perubahan perilaku mesin pasca-pembaruan perangkat lunak (regression).</li><li>Skenario operator memanfaatkan celah mode adaptif untuk mempercepat pekerjaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penilaian risiko menguji dua kondisi: operasi sesuai peruntukan (intended use) dan penyalahgunaan yang dapat diprediksi (reasonably foreseeable misuse). Perubahan yang mengubah fungsi keselamatan dikategorikan sebagai modifikasi substansial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) buat daftar setiap parameter yang dapat berubah secara otonom; (2) tanyakan dampak keselamatan bila parameter tersebut macet di nilai maksimum atau minimum; (3) uji apakah pembaruan perangkat lunak memengaruhi batas kecepatan/gaya; (4) kunci parameter kritis dengan autentikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika parameter kecepatan umpan dapat disetel otomatis di rentang $50\text{–}300\text{ mm/s}$, analisis bahaya harus memastikan pengaman tetap efektif pada skenario terburuk $300\text{ mm/s}$ meskipun operasi normal hanya $120\text{ mm/s}$. Latihan: Identifikasi 2 bahaya baru bila sistem adaptif otomatis menutup penjepit saat sensor mendeteksi benda jatuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian keamanan siber jaringan pabrik secara mendalam (rujuk regulasi di Bab 16B dan literatur OT security).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A. Terhubung ke Bab 10C (pemisahan kanal kontrol dan keselamatan). Sumber: ISO 12100:2010; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai risiko pada kondisi parameter normal dan mengabaikan kondisi gagal terburuk perangkat lunak.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Kanal Kontrol Adaptif dan Kanal Keselamatan (Safety Layer)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa kegagalan algoritma adaptif tidak pernah melumpuhkan fungsi penghentian darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arsitektur independen antara pengendali adaptif standar dan lapisan pengaman keselamatan.</p>
  <h4>Poin bahasan</h4><ul><li>Pengendali standar/adaptif tidak boleh menjadi satu-satunya penentu keselamatan.</li><li>Lapisan keselamatan independen (safety PLC, relay keselamatan, STO perangkat keras).</li><li>Pengawasan silang (monitoring envelope) untuk memutus energi bila batas terlampaui.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada arsitektur terpisah, probabilitas kegagalan sistem gabungan bila kedua kanal independen dinyatakan sebagai $P_{\text{gagal,gab}} = P_{\text{adaptif}} \times P_{\text{safety}}$, sehingga lapisan keselamatan membatasi risiko meskipun algoritma utama mengalami galat logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) letakkan fungsi E-stop, interlock pintu, dan Safe Torque Off (STO) pada perangkat keras keselamatan terpisah; (2) pastikan algoritma adaptif hanya mengirim perintah ke penggerak melalui koridor yang diawasi safety monitor; (3) uji pemutusan daya nyata saat simulasi hang perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Algoritma adaptif memiliki peluang galat konfigurasi $P_{\text{adaptif}} = 10^{-2}$ per tahun, sedangkan pengawas batas independen memiliki $P_{\text{safety}} = 10^{-4}$. Jika benar-benar independen tanpa penyebab gagal bersama, peluang keduanya gagal bersamaan adalah $10^{-6}$ per tahun. Latihan: Jelaskan mengapa catu daya tunggal tanpa proteksi bisa merusak asumsi independensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tingkat kinerja formal (PL/SIL menurut ISO 13849 atau IEC 62061) dilakukan pada studi keselamatan fungsional lanjut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2C dan Bab 10B. Terhubung ke Bab 10D (safe state). Sumber: ISO 12100:2010; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menaruh logika penghentian darurat hanya di dalam skrip Python atau komputer industri yang sama dengan aplikasi adaptif.</p>
  </details>
  <details>
  <summary><h3>D. Definisi Kondisi Aman (Safe State) dan Penghentian Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menentukan perilaku fisik paling aman bagi mesin dan operator ketika anomali berat atau daya hilang terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan safe state yang sesuai untuk mesin berinersia tinggi, berbeban gravitasi, atau bertekanan.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak semua mesin aman dengan sekadar memutus listrik (contoh: beban gantung perlu rem pengunci).</li><li>Perbedaan kategori berhenti: berhenti segera (Category 0) vs berhenti terkendali (Category 1).</li><li>Pelepasan energi tersimpan (pegas, fluida bertekanan, kapasitor).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik tersimpan pada komponen berputar: $E_k = \frac{1}{2} J \omega^2$, sedangkan energi potensial beban angkat: $E_p = m g h$. Waktu henti aman $t_{\text{stop}}$ wajib lebih pendek dari waktu jangkauan operator ke zona bahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan: (1) daftarkan seluruh bentuk energi tersimpan pada mesin; (2) tentukan kondisi aman tiap energi (rem aktif, katup buang terbuka, gerak berhenti); (3) hitung jarak aman pelindung berdasarkan $t_{\text{stop}}$; (4) verifikasi dengan uji pemadaman listrik mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gila memiliki momen inersia $J = 2,0\text{ kg}\cdot\text{m}^2$ dan berputar pada $\omega = 100\text{ rad/s}$. Energi kinetiknya $E_k = 0,5 \times 2,0 \times 100^2 = 10.000\text{ J} = 10\text{ kJ}$, sehingga penghentian aman memerlukan rem atau pengereman regeneratif terukur, bukan sekadar pelepasan daya bebas. Latihan: Hitung energi potensial beban vertikal $m = 80\text{ kg}$ pada ketinggian $h = 2,5\text{ m}$ ($g = 9,81\text{ m/s}^2$).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan rinci jarak aman tirai cahaya mengikuti ISO 13855 dan di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10C. Terhubung ke Bab 10E (manajemen perubahan). Sumber: ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kondisi tanpa listrik selalu aman bagi semua jenis mesin termasuk sumbu vertikal bermuatan.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Perubahan dan Jejak Audit Risiko Pasca-Modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar dokumentasi keselamatan tetap akurat setiap kali parameter atau perangkat lunak mesin dimodifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prosedur kendali perubahan (Management of Change) sebelum pembaruan perangkat lunak dikirim ke mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Pencatatan versi perangkat lunak, parameter batas, dan alasan perubahan.</li><li>Penilaian ulang risiko singkat (delta risk assessment) untuk setiap perubahan.</li><li>Persetujuan lintas fungsi sebelum aktivasi kembali ke produksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan manajemen perubahan diukur dengan $R_{moc} = \frac{N_{\text{perubahan,tercatat\_dan\_teruji}}}{N_{\text{perubahan,total}}} \times 100\%$, dengan sasaran wajib $100\%$ untuk seluruh modifikasi yang menyentuh batas gerak, gaya, atau logika kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur MOC ringkas: (1) ajukan deskripsi perubahan dan batas barunya; (2) periksa dampak pada ISO 12100 dan buku manual; (3) uji kembali fungsi E-stop dan batas aman setelah pembaruan; (4) simpan catatan versi dan tanda tangan persetujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 6 bulan terdapat 8 pembaruan parameter batas kecepatan mesin; semuanya tercatat dengan uji fungsi berhenti dan berkas versi lengkap ($R_{moc} = 100\%$). Latihan: Sebutkan 3 bukti wajib yang harus dilampirkan saat mengajukan pembaruan perangkat lunak pengendali mesin.</p>
  <h4>Batas Cakupan</h4><p>Merupakan pedoman rekayasa internal, bukan pengganti prosedur penilaian kesesuaian hukum resmi (lihat Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A–10D. Menutup bagian keselamatan dan membuka bagian keberlanjutan di Bab 11. Sumber: ISO 12100:2010; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyesuaian parameter langsung di lapangan tanpa pencatatan versi atau pengujian ulang fungsi pengaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efisiensi Energi Mesin: Evaluasi Tahap Penggunaan dan Energi Spesifik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metodologi ISO 14955-1:2017 untuk mengevaluasi suplai energi mesin pada tahap penggunaan (use stage) secara terukur.</p>
  <details>
  <summary><h3>A. Fokus Tahap Penggunaan dalam ISO 14955-1:2017</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas ruang lingkup evaluasi efisiensi energi perkakas dan mesin selama masa operasi aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas sistem evaluasi energi tahap penggunaan mesin sesuai ISO 14955-1:2017.</p>
  <h4>Poin bahasan</h4><ul><li>Alasan fokus pada tahap penggunaan: porsi konsumsi energi sering paling dominan pada mesin aktif jangka panjang.</li><li>Pemisahan antara energi yang disuplai (energy supplied) dan hasil yang dicapai (result achieved).</li><li>Batas standar: tidak mengevaluasi tahap produksi bahan baku atau daur ulang penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi energi tahap penggunaan secara umum dinyatakan sebagai rasio $\eta_E = \frac{\text{Hasil dicapai}}{\text{Energi disuplai}}$, atau kebalikannya sebagai konsumsi energi spesifik $SEC = \frac{E_{\text{sup}}}{Q_{\text{output}}}$ (kWh/unit atau J/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan batas sistem: (1) tetapkan komponen mana yang masuk kotak batas mesin (motor utama, hidrolik, pendingin, panel kontrol); (2) catat seluruh jenis energi masuk (listrik, udara tekan, gas); (3) definisikan metrik output produk yang jelas dan terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin frais menerima $12,0\text{ kWh}$ listrik dan setara $3,0\text{ kWh}$ dari udara tekan untuk menghasilkan 50 blok logam. Maka $E_{\text{sup}} = 15,0\text{ kWh}$ dan $SEC = 15,0/50 = 0,30\text{ kWh/unit}$. Latihan: Hitung $SEC$ dalam satuan $\text{MJ/unit}$ ($1\text{ kWh} = 3,6\text{ MJ}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tahap penggunaan mesin. Analisis siklus hidup penuh (LCA) dari tambang hingga pembuangan dirujuk ke Bidang 09 (Ilmu Lingkungan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan Bab 1D. Terhubung ke Bab 11B–11E dan Bab 12. Sumber: ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur arus listrik motor utama sambil mengabaikan konsumsi besar dari pompa pendingin dan udara tekan.</p>
  </details>
  <details>
  <summary><h3>B. Profil Daya Berdasarkan Mode Operasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memecah konsumsi energi harian ke dalam mode mati, siaga, siap produksi, dan pemrosesan aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung porsi energi beban dasar (base load) dibanding energi pemrosesan nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Mode operasi baku: OFF, Standby, Ready/Idle, Processing.</li><li>Identifikasi daya parasit saat mesin tidak menghasilkan produk.</li><li>Pemanfaatan profil daya untuk menemukan peluang penghematan terbesar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi total selama periode $T$: $E_{\text{tot}} = \sum_{m} P_m \cdot t_m$, dengan $\sum_{m} t_m = T$. Rasio energi produktif dinyatakan sebagai $R_{\text{prod}} = \frac{E_{\text{processing}}}{E_{\text{tot}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit singkat: (1) catat durasi setiap mode selama satu shift penuh; (2) ukur daya rata-rata tiap mode menggunakan power analyzer; (3) hitung energi per mode dan persentasenya; (4) fokuskan perbaikan terlebih dahulu pada mode dengan porsi kWh terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam shift 8 jam, mesin berada di Standby 1,5 jam ($1,2\text{ kW}$), Idle 2,0 jam ($3,0\text{ kW}$), dan Processing 4,5 jam ($8,0\text{ kW}$). Energi total $E_{\text{tot}} = 1,8 + 6,0 + 36,0 = 43,8\text{ kWh}$, dengan $R_{\text{prod}} = 36,0/43,8 \approx 82,2\%$. Latihan: Jika waktu Idle naik menjadi 3,5 jam dan Processing turun menjadi 3,0 jam, hitung $E_{\text{tot}}$ dan $R_{\text{prod}}$ baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit distribusi listrik gardu induk pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11A. Terhubung ke Bab 13 (mode siaga dan optimasi daya). Sumber: ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi mesin hanya dari daya puncak pemrosesan tanpa memperhitungkan berapa lama mesin menganggur dalam kondisi menyala.</p>
  </details>
  <details>
  <summary><h3>C. Energi Terkandung dalam Utilitas Bantu: Udara Tekan dan Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi energi nyata dari sistem pendukung yang sering dianggap gratis di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan ekuivalen daya listrik dari kebocoran atau pemakaian udara tekan.</p>
  <h4>Poin bahasan</h4><ul><li>Efisiensi rendah rantai kompresi udara tekan dibanding penggerak listrik langsung.</li><li>Kerugian akibat tekanan kerja berlebih dan kebocoran pada sambungan pneumatik.</li><li>Peran pompa pendingin berkecepatan tetap vs variabel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi daya listrik setara udara tekan: $P_{\text{eq,air}} \approx Q_{\text{air}} \cdot e_s$, dengan $Q_{\text{air}}$ laju aliran udara ($\text{Nm}^3/\text{min}$) dan $e_s$ energi spesifik kompresor tipikal ($0,10\text{–}0,14\text{ kWh/Nm}^3$ setara $6\text{–}8,4\text{ kW}$ per $\text{Nm}^3/\text{min}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) catat konsumsi udara tekan saat mesin sedang aktif maupun siaga; (2) kalikan dengan faktor energi spesifik kompresor pabrik; (3) periksa kemungkinan mengganti aktuator pneumatik sederhana dengan aktuator listrik presisi; (4) perbaiki kebocoran secara rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah mesin membutuhkan $Q_{\text{air}} = 0,50\text{ Nm}^3/\text{min}$ dengan kompresor $e_s = 7,2\text{ kW}/(\text{Nm}^3/\text{min})$. Daya listrik setara adalah $P_{\text{eq,air}} = 0,50 \times 7,2 = 3,6\text{ kW}$. Latihan: Jika kebocoran selang membuang $0,08\text{ Nm}^3/\text{min}$ selama 4.000 jam/tahun, hitung pemborosan energi tahunannya (kWh).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menggunakan nilai tipikal; untuk akurasi penuh ukur daya kompresor aktual pada tekanan kerja pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B. Terhubung ke Bab 11D. Sumber: ISO 14955-1:2017; ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor listrik dengan efisiensi tinggi tetapi membiarkan kebocoran udara tekan yang jauh lebih boros.</p>
  </details>
  <details>
  <summary><h3>D. Peta Komponen Pengonsumsi Energi Utama (Significant Energy Uses)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi subsistem mesin yang paling layak diintervensi sesuai prinsip Pareto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun peringkat subsistem pemakai energi terbesar (SEU) pada satu mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip ISO 50001 tentang Significant Energy Uses (SEU).</li><li>Pola konsumsi daya tipikal pada mesin produksi (penggerak, pemanas, pompa, pendingin).</li><li>Prioritas intervensi pada 2–3 subsistem penyumbang 70–80% energi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Porsi energi subsistem $i$: $s_i = \frac{E_i}{E_{\text{tot}}} \times 100\%$. Urutkan menurun dan hitung jumlah kumulatif $\sum_{k=1}^{i} s_k$ untuk menetapkan batas SEU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) bagi mesin menjadi 5–8 subsistem listrik/utilitas; (2) ukur konsumsi masing-masing pada satu siklus standar; (3) urutkan dari terbesar ke terkecil; (4) pilih subsistem dengan porsi besar dan potensi penghematan tinggi sebagai prioritas desain ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konsumsi per siklus terdiri atas motor utama $45\%$, pemanas $28\%$, udara tekan $15\%$, pompa hidrolik $8\%$, dan kontrol $4\%$. Dua subsistem teratas (motor utama dan pemanas) sudah mencakup $73\%$ total energi. Latihan: Tentukan prioritas utama bila penggantian panel lampu kontrol hanya mampu menghemat $10\%$ dari porsi kontrol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada level satu mesin; pengelolaan SEU tingkat seluruh pabrik mengikuti ISO 50001 di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Terhubung ke Bab 12 (EnPI dan EnB). Sumber: ISO 50001:2018; ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengoptimalkan konsumsi daya PLC sebesar 5 W sementara pompa hidrolik 5 kW berputar terus tanpa beban.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Perbandingan Efisiensi Antar-Mesin dan Antar-Produk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesimpulan keliru akibat membandingkan kWh/unit tanpa menyamakan syarat kualitas dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan syarat perbandingan yang adil ketika menilai perbaikan efisiensi energi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Pengaruh kekerasan material, toleransi dimensi, dan ukuran batch pada energi per unit.</li><li>Dampak produk cacat (scrap) terhadap pemborosan energi tersembunyi.</li><li>Pentingnya menyertakan catatan ISO 14955-1 tentang batas perbandingan antar-mesin berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi per unit baik (good unit): $SEC_{\text{good}} = \frac{E_{\text{tot}}}{Q_{\text{good}}} = \frac{SEC_{\text{total}}}{Y}$, dengan yield kualitas $Y = Q_{\text{good}} / Q_{\text{total}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan adil: (1) samakan jenis material, spesifikasi kualitas, dan ukuran lot; (2) gunakan satuan energi per unit lolos inspeksi ($SEC_{\text{good}}$); (3) sertakan suhu sekitar bila memengaruhi pendinginan/pemanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin mengonsumsi $100\text{ kWh}$ untuk membuat $200$ unit ($SEC_{\text{total}} = 0,50\text{ kWh/unit}$), namun hanya $180$ unit lolos uji ($Y = 0,90$). Maka $SEC_{\text{good}} = 100/180 \approx 0,556\text{ kWh/unit}$. Latihan: Hitung penghematan energi per unit baik bila yield naik ke $0,98$ pada konsumsi energi sama.</p>
  <h4>Batas Cakupan</h4><p>Sesuai ISO 14955-1:2017, standar tersebut ditujukan untuk metodologi desain efisiensi mesin, bukan pembandingan merek mesin secara langsung tanpa konteks produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11A–11D. Terhubung ke Bab 12A (indikator kinerja energi). Sumber: ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin lebih boros padahal penyebab kenaikan kWh/unit adalah pergantian material yang lebih keras atau ukuran lot yang jauh lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengukuran Energi per Unit Output dan Indikator Kinerja Energi (EnPI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep Energy Performance Indicator (EnPI) dan Energy Baseline (EnB) dari ISO 50001:2018 (SNI ISO 50001:2018) pada mesin produksi.</p>
  <details>
  <summary><h3>A. Konsep Energy Performance Indicator (EnPI) dan Energy Baseline (EnB)</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan metrik energi sebagai acuan evaluasi berkelanjutan yang tahan terhadap perubahan volume produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konsumsi energi mentah dari EnPI serta menetapkan EnB awal yang valid.</p>
  <h4>Poin bahasan</h4><ul><li>EnPI mengukur kinerja energi terhadap variabel relevan seperti jumlah produksi atau jam kerja.</li><li>EnB berperan sebagai tolok ukur historis untuk menghitung perubahan kinerja.</li><li>Integrasi konsep PDCA dari SNI ISO 50001:2018 pada tingkat mesin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perubahan kinerja energi relatif terhadap baseline: $\Delta EnPI = \frac{EnPI_{\text{aktual}} - EnB}{EnB} \times 100\%$. Nilai negatif untuk metrik intensitas (kWh/unit) berarti perbaikan efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan: (1) pilih periode data baseline yang representatif (misalnya 3–6 bulan operasi normal); (2) definisikan metrik EnPI utama; (3) periksa apakah terdapat variabel relevan lain selain volume produksi; (4) dokumentasikan syarat kapan EnB harus disesuaikan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai baseline mesin adalah $EnB = 0,80\text{ kWh/unit}$. Setelah optimasi, kinerja aktual menjadi $EnPI_{\text{aktual}} = 0,72\text{ kWh/unit}$, sehingga $\Delta EnPI = (0,72 - 0,80)/0,80 \times 100\% = -10,0\%$ (penghematan 10%). Latihan: Jika volume produksi turun separuh dan kWh/unit naik menjadi $0,96$, hitung $\Delta EnPI$ dan jelaskan mengapa volume rendah menaikkan intensitas energi.</p>
  <h4>Batas Cakupan</h4><p>Topik integrasi sistem energi dengan MES pabrik secara penuh dibahas di Buku 55.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11E. Terhubung ke Bab 12B–12F. Sumber: ISO 50001:2018 (SNI ISO 50001:2018).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim penghematan energi hanya karena total tagihan kWh bulanan turun padahal volume produksi juga turun drastis.</p>
  </details>
  <details>
  <summary><h3>B. Model Regresi Linear Energi terhadap Volume Produksi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan beban energi tetap (fixed base load) dari energi variabel per unit produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun model linear $E = a + b \cdot Q$ dan menafsirkan makna fisis koefisiennya.</p>
  <h4>Poin bahasan</h4><ul><li>Intersep $a$: energi tetap untuk menjaga mesin menyala (kontrol, pompa, pemanasan awal).</li><li>Kemiringan $b$: energi variabel langsung yang dibutuhkan untuk memproses satu unit produk.</li><li>Pemanfaatan $R^2$ untuk memeriksa kelayakan model baseline.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model konsumsi energi linear: $E_{\text{pred}} = a + b \cdot Q$, di mana $a$ dinyatakan dalam kWh per periode (hari/shift) dan $b$ dalam kWh/unit. Bila $Q$ naik, $SEC = a/Q + b$ menurun secara hiperbolik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) kumpulkan minimal 10–20 pasangan data $(Q_i, E_i)$ per shift/hari; (2) lakukan regresi linear kuadrat terkecil; (3) periksa $R^2$ (ideal $\ge 0,80$); (4) gunakan model untuk memprediksi konsumsi ekspektasi pada volume baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil regresi mesin ekstrusi memberikan $E_{\text{pred}} = 40 + 0,50\,Q$ (kWh/shift). Pada $Q = 100$ unit, $E = 90\text{ kWh}$ ($SEC = 0,90$ kWh/unit). Pada $Q = 400$ unit, $E = 240\text{ kWh}$ ($SEC = 0,60$ kWh/unit). Latihan: Hitung konsumsi ekspektasi dan $SEC$ pada $Q = 250$ unit.</p>
  <h4>Batas Cakupan</h4><p>Model linear hanya valid pada rentang volume operasi data baseline; hindari ekstrapolasi jauh di atas kapasitas nominal mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A. Terhubung ke Bab 12C (perhitungan penghematan ternormalisasi). Sumber: ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh konsumsi energi mesin berbanding lurus dengan jumlah produk tanpa memasukkan beban dasar tetap.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Penghematan Energi Ternormalisasi (Adjusted Baseline)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konsumsi aktual dengan konsumsi yang seharusnya terjadi menurut model baseline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan energi bersih dan jumlah kumulatif CUSUM energi.</p>
  <h4>Poin bahasan</h4><ul><li>Selisih energi: konsumsi aktual dikurangi prediksi baseline pada volume yang sama.</li><li>Normalisasi menghilangkan bias akibat fluktuasi permintaan pasar.</li><li>Pemantauan tren bulanan melalui kurva CUSUM energi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan energi periode $k$: $\Delta E_k = E_{\text{pred},k} - E_{\text{aktual},k}$. Nilai positif menandakan penghematan nyata, sedangkan negatif menandakan pemborosan. Kumulatif: $CUSUM_E = \sum_{i=1}^{k} \Delta E_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) masukkan volume produksi aktual $Q_k$ ke persamaan EnB; (2) kurangi konsumsi terukur $E_{\text{aktual},k}$; (3) jumlahkan lintas bulan untuk melihat konsistensi program efisiensi; (4) selidiki bila muncul penurunan mendadak pada kurva $CUSUM_E$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan model $E_{\text{pred}} = 40 + 0,50\,Q$, pada suatu shift dihasilkan $Q = 300$ unit sehingga $E_{\text{pred}} = 190\text{ kWh}$. Meter aktual mencatat $174\text{ kWh}$. Maka penghematan ternormalisasi adalah $\Delta E = 190 - 174 = +16\text{ kWh}$ ($8,4\%$). Latihan: Hitung total penghematan selama 3 shift bila aktual masing-masing $174$, $182$, dan $169$ kWh pada $Q = 300$ unit.</p>
  <h4>Batas Cakupan</h4><p>Bila terdapat perubahan besar seperti penambahan mesin baru atau perubahan jenis produk permanen, baseline wajib diperbarui secara terdokumentasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12B. Terhubung ke Bab 12D (variabel pengganggu lingkungan). Sumber: ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif saat menghitung selisih sehingga pemborosan dilaporkan sebagai penghematan.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Lingkungan dan Operasional Pengganggu Pengukuran Energi</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan variabel relevan tambahan seperti suhu sekitar atau waktu pemanasan awal (warm-up).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kondisi kapan satu variabel ($Q$) tidak lagi cukup untuk memodelkan energi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Pengaruh suhu sekitar pada chiller, kompresor, dan oven pemanas.</li><li>Pengaruh jumlah pergantian batch (changeover) yang memicu pengulangan warm-up.</li><li>Pencatatan konteks operasi bersama angka meter energi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi model multivariabel sederhana: $E_{\text{pred}} = a + b_1 Q + b_2 N_{\text{start}}$, dengan $N_{\text{start}}$ adalah jumlah siklus pemanasan awal dari dingin selama satu periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) periksa residual $E_{\text{aktual}} - E_{\text{pred}}$; (2) jika residual tinggi pada hari panas atau saat banyak batch kecil, tambahkan variabel tersebut sebagai pencatat pendukung; (3) verifikasi apakah perubahan benar-benar menaikkan $R^2$ secara berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cetak injeksi memerlukan $8\text{ kWh}$ untuk setiap warm-up ($b_2 = 8$) di luar model dasar $E = 30 + 0,40\,Q$. Pada shift dengan $Q = 200$ unit dan $N_{\text{start}} = 2$, $E_{\text{pred}} = 30 + 80 + 16 = 126\text{ kWh}$. Latihan: Hitung kenaikan konsumsi energi per shift bila banyak pesanan kecil memaksa $N_{\text{start}}$ naik dari 1 menjadi 4.</p>
  <h4>Batas Cakupan</h4><p>Hindari memasukkan terlalu banyak variabel tak penting (overfitting) agar model tetap stabil dan mudah dipahami operator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12C. Terhubung ke Bab 12E (desain titik metering). Sumber: ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator karena energi per unit naik padahal penyebabnya adalah frekuensi perubahan jadwal batch dari perencanaan.</p>
  </details>
  <details>
  <summary><h3>E. Kualitas Data Meter Energi dan Arsitektur Sub-Metering Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penempatan meter energi minimum agar data cukup rinci tanpa biaya pemasangan berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung akurasi pengukuran energi dan menyusun prioritas titik sub-metering.</p>
  <h4>Poin bahasan</h4><ul><li>Sub-metering hanya pada SEU utama dan saluran masuk mesin.</li><li>Sinkronisasi stempel waktu antara meter energi dan penghitung produksi.</li><li>Pemeriksaan kelas akurasi CT/meter listrik (misalnya Kelas 0,5S atau Kelas 1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan ketidakpastian gabungan bacaan energi pada pengukuran langsung dinyatakan oleh akar jumlah kuadrat: $u_{\text{meter}} = \sqrt{u_{\text{CT}}^2 + u_{\text{meter}}^2}$. Pembacaan dianggap konsisten bila jumlah sub-meter mendekati meter induk dalam toleransi $\pm 2\text{–}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pasang meter utama per lini atau mesin besar; (2) verifikasi rasio CT dan arah polaritas agar daya tidak terbaca negatif; (3) sinkronkan jam perangkat dengan penghitung output; (4) lakukan uji neraca energi berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah panel memiliki CT dengan akurasi $u_{\text{CT}} = 0,5\%$ dan meter energi $u_{\text{meter}} = 1,0\%$. Ketidakpastian gabungan sekitar $\sqrt{0,5^2 + 1,0^2} = \sqrt{1,25} \approx 1,12\%$. Latihan: Jika meter induk mencatat $500\text{ kWh}$ dan total 3 sub-meter adalah $465\text{ kWh}$, hitung selisih persentasenya dan sebutkan 2 kemungkinan penyebab.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan CT pada panel tegangan rendah wajib mengikuti prosedur isolasi dan keselamatan kelistrikan (lihat Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11D dan Bab 12A. Terhubung ke Bab 12F. Sumber: ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Memasang sub-meter baru dengan rasio CT yang salah konfigurasi sehingga seluruh perhitungan EnPI meleset kelipatan faktor.</p>
  </details>
  <details>
  <summary><h3>F. Translasi Energi per Unit Output ke Estimasi Emisi Karbon Operasional</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi data kWh/unit menjadi indikator jejak karbon sederhana untuk pelaporan keberlanjutan pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung intensitas emisi Scope 2 per unit produk memakai faktor emisi jaringan listrik setempat.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep sederhana emisi tidak langsung dari konsumsi listrik (Scope 2).</li><li>Penggunaan faktor emisi jaringan listrik resmi (kg CO2e/kWh).</li><li>Keterlacakan perubahan energi langsung terhadap penurunan emisi per unit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Intensitas emisi per unit output: $CF_{\text{unit}} = SEC_{\text{good}} \times EF_{\text{grid}}$, dengan $EF_{\text{grid}}$ dalam $\text{kg CO}_2\text{e}/\text{kWh}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) ambil data $SEC_{\text{good}}$ terverifikasi; (2) gunakan faktor emisi grid terbaru dari otoritas energi resmi wilayah terkait; (3) kalikan untuk memperoleh kg CO2e per unit; (4) cantumkan sumber dan tahun faktor emisi agar dapat diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan nilai ilustratif faktor emisi grid $EF_{\text{grid}} = 0,78\text{ kg CO}_2\text{e}/\text{kWh}$ dan $SEC_{\text{good}} = 0,60\text{ kWh/unit}$, maka $CF_{\text{unit}} = 0,60 \times 0,78 = 0,468\text{ kg CO}_2\text{e/unit}$. Latihan: Hitung pengurangan emisi tahunan (ton CO2e) jika produksi 100.000 unit/tahun mengalami penurunan $SEC_{\text{good}}$ sebesar $0,08\text{ kWh/unit}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup estimasi emisi listrik operasional tingkat pengantar. Perhitungan inventarisasi gas rumah kaca pabrik penuh (Scope 1, 2, 3) merujuk ke Bidang 09.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A dan Bab 11E. Terhubung ke Bab 13 dan Bab 14. Sumber: ISO 50001:2018; ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor emisi grid yang sudah kedaluwarsa atau dari negara berbeda tanpa mencantumkan asumsi sumbernya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Optimalisasi Daya, Mode Siaga, dan Regenerasi Energi pada Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi rekayasa praktis untuk menurunkan konsumsi energi mesin selama operasi aktif maupun saat menunggu bahan.</p>
  <details>
  <summary><h3>A. Penggerak Berkecepatan Variabel (VFD) dan Hukum Afinitas Pompa/Kipas</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengurangan putaran pada beban parsial untuk menghemat daya secara kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya teoritis pada pompa dan kipas sentrifugal ketika laju aliran diturunkan menggunakan VFD.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan pengendalian katup/damper dibanding pengaturan frekuensi putaran motor.</li><li>Hukum afinitas untuk debit, tekanan, dan daya pada beban sentrifugal.</li><li>Potensi penghematan besar bahkan dengan penurunan kecepatan kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk pompa dan kipas sentrifugal (abaikan head statis tinggi): $\frac{Q_2}{Q_1} = \frac{N_2}{N_1}$ dan $\frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3$. Menurunkan putaran sebesar $20\%$ ($N_2/N_1 = 0,80$) menurunkan daya teoretis menjadi $0,80^3 = 0,512$ (hemat $48,8\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan profil beban bersifat sentrifugal (bukan torsi konstan seperti konveyor); (2) periksa kebutuhan laju aliran nyata versus kapasitas nominal; (3) hitung potensi penghematan daya setelah memperhitungkan rugi inverter (~2–4%); (4) periksa pendinginan motor pada frekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas pendingin $10\text{ kW}$ dijalankan pada $80\%$ kecepatan nominal selama 4.000 jam/tahun. Daya turun menjadi $10 \times 0,8^3 = 5,12\text{ kW}$ (hemat $4,88\text{ kW}$ atau $19.520\text{ kWh/tahun}$ sebelum rugi VFD). Latihan: Hitung daya baru dan persentase penghematan bila kecepatan diturunkan ke $70\%$.</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat tiga tidak berlaku untuk beban torsi konstan (pengangkat, ekstruder) maupun sistem pompa dengan head statis dominan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11D. Terhubung ke Bab 13B (mode siaga otomatis). Sumber: ISO 14955-1:2017; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus pangkat tiga hukum afinitas pada motor konveyor horizontal yang memiliki hubungan daya linear terhadap kecepatan.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Mode Siaga (Standby) dan Waktu Bangun Aman</h3></summary>
  <p><strong>Catatan:</strong> Mematikan atau meredupkan subsistem non-esensial secara otomatis ketika mesin tidak menerima benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya mode siaga dan waktu tunda aktivasi agar tidak mengganggu kesiapan lini.</p>
  <h4>Poin bahasan</h4><ul><li>Hierarki mode hemat energi: Run, Ready-Light, Standby, Deep-Sleep.</li><li>Trade-off antara penghematan daya dan waktu bangun (wake-up time).</li><li>Syarat keamanan agar perubahan ke mode tidur tidak memicu gerakan tak terduga saat bangun.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan energi harian mode siaga: $\Delta E_{\text{sb}} = (P_{\text{idle}} - P_{\text{sb}}) \cdot t_{\text{sb}}$. Transisi hanya layak bila energi yang dihemat melebihi energi lonjakan saat menghidupkan kembali subsistem ($\Delta E_{\text{sb}} > E_{\text{restart}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) catat distribusi durasi jeda tunggu bahan pada shift nyata; (2) tetapkan ambang waktu tunda $t_{\text{timeout}}$ (misalnya 3–5 menit); (3) matikan pompa hidrolik/kipas/lampu area secara bertahap sambil mempertahankan logika PLC; (4) uji kesiapan bangun tanpa penundaan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin menurunkan daya dari $P_{\text{idle}} = 2,8\text{ kW}$ ke $P_{\text{sb}} = 0,6\text{ kW}$ selama rata-rata $2,5\text{ jam/hari}$. Penghematan harian $\Delta E_{\text{sb}} = (2,8 - 0,6) \times 2,5 = 5,5\text{ kWh/hari}$, atau sekitar $1.650\text{ kWh}$ dalam 300 hari kerja. Latihan: Jika energi restart $E_{\text{restart}} = 0,15\text{ kWh}$, hitung durasi jeda minimum agar masuk mode siaga menguntungkan.</p>
  <h4>Batas Cakupan</h4><p>Subsistem keselamatan dan pemanas proses yang memiliki inersia termal sangat besar tidak boleh dimatikan penuh pada jeda pendek.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B dan Bab 13A. Terhubung ke Bab 13C (regenerasi energi). Sumber: ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Mematikan seluruh pompa atau pemanas pada jeda 30 detik sehingga justru merusak komponen dan menghabiskan energi ekstra saat restart.</p>
  </details>
  <details>
  <summary><h3>C. Regenerasi Energi Pengereman pada Motor Servo dan Sumbu Berat</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan energi kinetik deselerasi ke bus DC bersama alih-alih membuangnya sebagai panas di resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung potensi energi pengereman yang dapat dipulihkan pada siklus berhenti-jalan berulang.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan pengereman disipatif (resistor panas) vs regeneratif (bus DC bersama atau grid).</li><li>Manfaat ganda: penghematan kWh dan penurunan beban panas di dalam panel listrik.</li><li>Kesesuaian untuk mesin pres, robot paletizer, dan sumbu inersia besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik pulih per kejadian pengereman: $E_{\text{regen}} = \eta_{\text{regen}} \cdot \frac{1}{2} J (\omega_1^2 - \omega_2^2)$, dengan $\eta_{\text{regen}}$ efisiensi gabungan motor dan drive (tipikal $0,60\text{–}0,75$). Daya rata-rata pulih: $P_{\text{regen,avg}} = E_{\text{regen}} \cdot f_{\text{siklus}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) identifikasi sumbu yang sering melakukan deselerasi cepat; (2) ukur panas terbuang pada resistor rem saat ini; (3) hitung potensi pemulihan dengan arsitektur common DC bus antar-sumbu; (4) bandingkan biaya modul regeneratif terhadap penghematan listrik dan pendinginan panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumbu berinersia $J = 0,50\text{ kg}\cdot\text{m}^2$ melambat dari $\omega_1 = 150\text{ rad/s}$ ke $0$ sebanyak $600\text{ siklus/jam}$ dengan $\eta_{\text{regen}} = 0,65$. Energi pulih per siklus $E_{\text{regen}} = 0,65 \times 0,5 \times 0,50 \times 150^2 = 3.656,25\text{ J}$. Daya rata-rata pulih $P_{\text{regen,avg}} = 3.656,25 \times (600/3600) \approx 609\text{ W}$. Latihan: Hitung energi listrik (kWh) yang dipulihkan dalam 3.000 jam kerja/tahun.</p>
  <h4>Batas Cakupan</h4><p>Desain proteksi tegangan lebih bus DC dan pemenuhan standar harmonisa jaringan berada di cakupan Bidang 04 (Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10D (energi kinetik) dan Bab 13A. Terhubung ke Bab 13D. Sumber: ISO 14955-1:2017; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa sumbu lain harus sedang menarik daya pada saat bersamaan agar common DC bus bisa menyerap energi tanpa resistor.</p>
  </details>
  <details>
  <summary><h3>D. Profil Gerak Hemat Energi (Smooth Trajectory Optimization)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi lonjakan arus dan kerugian panas tembaga dengan memperhalus profil percepatan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rugi $I^2R$ pada dua profil gerak dengan waktu siklus yang sama.</p>
  <h4>Poin bahasan</h4><ul><li>Lonjakan torsi tajam akibat akselerasi ekstrem menaikkan rugi termal sebanding kuadrat arus.</li><li>Memanfaatkan seluruh kelonggaran waktu siklus yang tersedia untuk menurunkan percepatan.</li><li>Profil trapesium vs kurva S untuk mengurangi getaran dan konsumsi puncak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi tembaga motor proporsional terhadap kuadrat arus/torsi: $P_{\text{cu}} = I^2 R \propto \tau^2$. Untuk waktu tempuh total $T$ dan jarak $\theta$, profil gerak dengan akselerasi lebih landai (porsi waktu konstan lebih kecil) menurunkan nilai RMS torsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi: (1) identifikasi sumbu yang menyelesaikan geraknya terlalu cepat lalu menunggu sumbu lain; (2) perpanjang waktu gerak hingga tepat menyentuh jalur kritis siklus; (3) perhalus transisi akselerasi (jerk limit); (4) verifikasi penurunan suhu motor dan puncak arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sumbu memiliki beban $I_1 = 8,0\text{ A}$ selama $0,5\text{ s}$ dan menunggu $0,5\text{ s}$. Jika waktu gerak diperpanjang menjadi $1,0\text{ s}$ sehingga arus turun ke $I_2 = 5,0\text{ A}$ (dengan $R = 1,0\,\Omega$), energi rugi tembaga turun dari $8^2(1)(0,5) = 32\text{ J}$ menjadi $5^2(1)(1,0) = 25\text{ J}$ (hemat $21,9\%$). Latihan: Hitung persentase penghematan rugi bila $I_2 = 4,5\text{ A}$ selama $1,0\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi tidak boleh memperlambat jalur kritis (critical path) yang menurunkan kapasitas output mesin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13C. Terhubung ke Bab 13E. Sumber: ISO 14955-1:2017; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Menyetel akselerasi setinggi mungkin pada semua sumbu walaupun sumbu tersebut bukan penentu waktu siklus total.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Penghematan dan Pencegahan Efek Rebound Operasional</h3></summary>
  <p><strong>Catatan:</strong> Memastikan modifikasi efisiensi daya benar-benar bertahan dalam operasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan profil daya sebelum dan sesudah optimasi dengan uji verifikasi terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran ulang pada beban dan kualitas produk identik.</li><li>Waspada terhadap efek rebound: menaikkan kecepatan kerja berlebihan setelah hemat energi.</li><li>Pencatatan perubahan ke dalam baseline EnB baru bila stabil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio keberhasilan penghematan: $R_{\text{realisasi}} = \frac{\Delta E_{\text{terukur}}}{\Delta E_{\text{estimasi}}} \times 100\%$. Deviasi di bawah $80\%$ menandakan adanya asumsi jam operasi atau rugi bantu yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) kunci profil uji sebelum perubahan; (2) jalankan uji minimal selama satu minggu operasi normal pasca-perubahan; (3) bandingkan dengan model EnB (Bab 12C); (4) dokumentasikan setelan VFD/timeout agar tidak dikembalikan manual oleh operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Estimasi penghematan mode siaga adalah $1.650\text{ kWh/tahun}$, namun pengukuran 1 bulan menunjukkan laju setara $1.400\text{ kWh/tahun}$. Maka $R_{\text{realisasi}} = 1400/1650 \approx 84,8\%$. Latihan: Sebutkan 2 penyebab mengapa penghematan lapangan sering lebih kecil dari hitungan awal di laboratorium.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi audit energi eksternal penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12C dan Bab 13A–13D. Menutup bagian energi dan membuka bagian sirkularitas material (Bab 14). Sumber: ISO 50001:2018; ISO 14955-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menganggap estimasi teoritis katalog vendor otomatis sama dengan penghematan aktual di lantai pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengantar Sirkularitas Material dan Strategi Retensi Nilai Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kosakata, prinsip, dan hirarki retensi nilai berdasarkan ISO 59004:2024 pada tingkat pengantar untuk sistem mekatronika.</p>
  <details>
  <summary><h3>A. Kosakata dan Prinsip Dasar Ekonomi Sirkular Menurut ISO 59004:2024</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah teknis agar tim desain mesin menggunakan definisi sirkularitas yang baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip sirkularitas utama dan enam pilar panduan ISO 59004:2024 pada konteks mesin industri.</p>
  <h4>Poin bahasan</h4><ul><li>Enam prinsip ISO 59004:2024: berpikir sistem, penciptaan nilai, berbagi nilai, pengelolaan sumber daya, ketertelusuran sumber daya, dan ketangguhan ekosistem.</li><li>Peralihan dari model linear (ambil-buat-buang) menuju retensi nilai.</li><li>Peran ISO 59004:2024 sebagai dokumen fondasi (bukan standar sertifikasi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kandungan sirkular massa sederhana pada rangka atau komponen mesin: $C_m = \frac{m_{\text{daur\_ulang}} + m_{\text{guna\_ulang}}}{m_{\text{total}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan awal: (1) pahami kosakata resmi sebelum melabeli produk sebagai 'hijau'; (2) petakan aliran material kritis pada mesin (baja, aluminium, tembaga, plastik, elektronik); (3) pilih prinsip ISO 59004 yang paling dapat dikendalikan perancang mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin memiliki total massa $800\text{ kg}$, terdiri atas rangka baja $400\text{ kg}$ (kandungan daur ulang $60\%$ = $240\text{ kg}$), modul penggerak rekondisi $120\text{ kg}$, dan komponen baru sisanya. Maka $C_m = (240 + 120)/800 \times 100\% = 45\%$. Latihan: Hitung $C_m$ baru jika penutup aluminium $80\text{ kg}$ diganti dengan aluminium daur ulang $75\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar; metodologi perancangan produk berkelanjutan penuh berada di rumpun Metodologi Perancangan Produk dan standar lingkungan rinci ada di Bidang 09.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B dan Bab 11A. Terhubung ke Bab 14B–14E. Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim mesin sudah 'bersertifikat ISO 59004' padahal ISO 59004:2024 adalah dokumen panduan, bukan standar sertifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Hirarki Strategi Retensi Nilai: Rawat, Guna Ulang, Remanufaktur, Daur Ulang</h3></summary>
  <p><strong>Catatan:</strong> Memilih lingkaran pemulihan paling dalam agar nilai energi dan fungsi mesin tetap terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan prioritas strategi akhir masa pakai komponen mekatronika dari yang paling bernilai.</p>
  <h4>Poin bahasan</h4><ul><li>Lingkaran terdalam: perawatan preventif dan perpanjangan umur pakai (mempertahankan mesin utuh).</li><li>Lingkaran menengah: perbaikan, pembaruan (refurbishment), dan remanufaktur modul inti.</li><li>Lingkaran terluar: daur ulang material (menghancurkan bentuk geometri untuk melebur ulang).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks retensi nilai fungsional sederhana: $V_r = \frac{V_{\text{pulih}}}{V_{\text{baru}}}$, di mana umumnya berlaku urutan $V_{r,\text{rawat/upgrade}} > V_{r,\text{remanufaktur}} > V_{r,\text{daur\_ulang}}$ karena energi manufaktur tersimpan (embodied energy) lebih banyak terjaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa apakah kerusakan hanya pada komponen aus (bantalan, segel); (2) bila struktur utama masih utuh, prioritaskan perbaikan atau retrofit; (3) arahkan modul elektronik/motor bernilai tinggi ke remanufaktur; (4) daur ulang hanya menjadi pilihan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangka besi cor mesin bernilai baru $\text{Rp}50\text{ juta}$. Peleburan ulang sebagai besi tua hanya menghasilkan nilai $\text{Rp}6\text{ juta}$ ($V_r = 0,12$), sedangkan rekondisi permukaan dan retrofit kontrol mempertahankan nilai setara $\text{Rp}38\text{ juta}$ ($V_r = 0,76$). Latihan: Urutkan 4 tindakan untuk motor servo yang bantalannya aus: lebur tembaga, ganti bantalan, buang ke TPS, atau jual sebagai unit bekas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ekonomi mikro pasar sekunder atau logistik terbalik (reverse logistics) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14A. Terhubung ke Bab 15 (desain untuk pembongkaran). Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Langsung melempar seluruh mesin ke proses daur ulang logam padahal sebagian besar strukturnya masih layak dipakai puluhan tahun.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Material Kritis dan Pemisahan Bahan Komposit</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jenis material bernilai tinggi sekaligus potensi hambatan pencampuran bahan pada mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar material (Bill of Materials) sederhana yang menandai kandungan logam kritis dan plastik campuran.</p>
  <h4>Poin bahasan</h4><ul><li>Material bernilai tinggi: tembaga gulungan motor, aluminium rangka, magnet permanen.</li><li>Hambatan daur ulang: sambungan lem permanen atau plastik tanpa penanda jenis.</li><li>Kebutuhan penandaan kode material untuk mempermudah pemilahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konsentrasi massa komponen prioritas: $p_i = \frac{m_i}{m_{\text{total}}} \times 100\%$. Fokus pemulihan diarahkan pada material dengan massa besar atau nilai ekonomi tinggi per kilogram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inventarisasi: (1) petakan material pada 10 subsistem terbesar; (2) tandai sambungan yang sulit dipisahkan (las, perekat epoksi permanen); (3) tandai komponen elektronik (PCB, baterai) agar masuk jalur pemrosesan limbah khusus yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor induksi $40\text{ kg}$ mengandung besi/baja $28\text{ kg}$ ($70\%$), tembaga $6\text{ kg}$ ($15\%$), dan aluminium $6\text{ kg}$ ($15\%$). Meski hanya $15\%$ massa, tembaga sering menyumbang porsi nilai pemulihan terbesar. Latihan: Mengapa baut baja standar lebih disukai daripada paku keling atau lem untuk penutup mesin?</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan limbah bahan berbahaya dan beracun (B3) mengikuti regulasi lingkungan nasional dan Bidang 07/09.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14B. Terhubung ke Bab 14D (ketertelusuran sumber daya). Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Mencampur berbagai jenis plastik dan menyatukannya secara permanen dengan lem sehingga tidak ekonomis untuk dipilah.</p>
  </details>
  <details>
  <summary><h3>D. Ketertelusuran Sumber Daya dan Pengantar Paspor Produk Digital</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana catatan digital komponen mempermudah perawatan, perbaikan, dan pemulihan nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan atribut data minimum yang perlu disimpan untuk mendukung ketertelusuran siklus hidup mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip ketertelusuran sumber daya (resource traceability) pada ISO 59004:2024.</li><li>Pengantar konsep Digital Product Passport (DPP) yang terhubung ke regulasi Eropa mendatang.</li><li>Data minimum: identitas material, nomor seri modul, riwayat perawatan, dan panduan bongkar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat kelengkapan jejak data komponen: $T_{\text{data}} = \frac{N_{\text{modul,terdokumentasi}}}{N_{\text{modul,utama}}} \times 100\%$, sebagai syarat praktis agar modul bekas dapat disertifikasi ulang atau didaur ulang akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan sederhana: (1) beri kode QR atau pelat identifikasi permanen pada modul utama; (2) tautkan ke daftar material dan manual servis; (3) catat setiap penggantian komponen besar selama masa pakai mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin memiliki 12 modul utama (rangka, spindel, 3 drive, PLC, HMI, dsb.); 9 modul sudah memiliki kartu digital berisi spesifikasi material dan riwayat servis ($T_{\text{data}} = 75\%$). Latihan: Sebutkan 3 data penting yang wajib tercantum pada paspor digital sebuah unit motor servo.</p>
  <h4>Batas Cakupan</h4><p>Kewajiban hukum spesifik DPP di Uni Eropa berkembang bertahap mengikuti aturan sektoral; konteks regulasi mesin dibahas pada Bab 16C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14C. Terhubung ke Bab 16C. Sumber: ISO 59004:2024; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan catatan perubahan suku cadang selama retrofit sehingga daftar material digital menjadi usang saat mesin pensiun.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Sederhana Perpanjangan Umur Pakai terhadap Beban Material</h3></summary>
  <p><strong>Catatan:</strong> Menguantifikasi manfaat lingkungan pengantar dari memperpanjang usia mesin melalui perawatan adaptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kebutuhan material tahunan rata-rata antara mesin berumur pendek dan mesin yang diperpanjang usianya.</p>
  <h4>Poin bahasan</h4><ul><li>Laju konsumsi material tahunan yang dihitung dari massa mesin dibagi umur pakai.</li><li>Dampak retrofit kontrol cerdas dalam mencegah pembuangan dini mesin mekanik sehat.</li><li>Keseimbangan antara umur panjang dan efisiensi energi model baru.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Intensitas massa material tahunan: $\dot{m}_{\text{tahunan}} = \frac{m_{\text{mesin}}}{L}$, dengan $L$ umur pakai (tahun). Penghematan massa tahunan akibat perpanjangan umur dari $L_1$ ke $L_2$ adalah $\Delta \dot{m} = m_{\text{mesin}}\left(\frac{1}{L_1} - \frac{1}{L_2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung $\dot{m}_{\text{tahunan}}$ untuk skenario ganti baru vs retrofit; (2) periksa apakah mesin lama yang dipertahankan masih cukup efisien secara energi (Bab 11–12); (3) pilih retrofit bila penurunan massa material jauh lebih bermakna tanpa pemborosan kWh ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin bubut bermassa $1.200\text{ kg}$ memiliki umur pakai awal $L_1 = 10\text{ tahun}$ ($120\text{ kg/tahun}$). Dengan perawatan berbasis kondisi dan retrofit kontrol, umur pakai naik menjadi $L_2 = 15\text{ tahun}$ ($80\text{ kg/tahun}$), menghemat rata-rata $40\text{ kg/tahun}$ beban material. Latihan: Hitung persentase penurunan intensitas material tahunan bila $L$ naik dari 8 tahun menjadi 12 tahun.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini bersifat saringan awal dan tidak menggantikan studi perbandingan LCA lengkap (rujuk Bidang 09).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14A–14D. Terhubung ke Bab 15 (modularitas dan desain pembongkaran). Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan mesin sangat tua yang boros energi ekstrem tanpa mengevaluasi ulang neraca energi operasionalnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Desain untuk Pembongkaran, Modularitas, dan Remanufaktur Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan prinsip sirkularitas menjadi keputusan mekanik dan elektrik praktis di tingkat arsitektur modul mesin.</p>
  <details>
  <summary><h3>A. Prinsip Desain untuk Pembongkaran (Design for Disassembly) Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis pengikat dan urutan perakitan yang mempercepat pelepasan tanpa merusak komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan sambungan (baut, snap-fit, las, lem) berdasarkan kemudahan pembongkaran.</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan pengikat reversibel (baut, mur, konektor cepat) dibanding permanen.</li><li>Penyeragaman ukuran kepala baut untuk mengurangi pergantian perkakas.</li><li>Arah pembongkaran yang mudah diakses dari luar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu pembongkaran total dapat dimodelkan sebagai $T_d = \sum_{i=1}^{n} t_{\text{lepas},i} + \sum_{j=1}^{k} t_{\text{ganti\_alat},j}$. Mengurangi keragaman ukuran pengikat menekan $t_{\text{ganti\_alat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) daftarkan seluruh jenis sambungan pada subsistem utama; (2) beri skor kemudahan lepas (1 sulit/merusak, 5 cepat/reversibel); (3) seragamkan minimal 80% ukuran baut panel dan dudukan sensor; (4) pisahkan kabel dengan konektor plug-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti 4 variasi baut pada penutup servis menjadi 1 ukuran M6 standar menghemat $3$ kali pergantian kunci ($3 \times 20\text{ s} = 60\text{ s}$) dan menurunkan waktu pelepasan dari $210\text{ s}$ menjadi $125\text{ s}$ (hemat $40,5\%$). Latihan: Sebutkan 2 kelemahan sambungan las pada dudukan komponen yang sering diganti atau ditingkatkan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan tarik/geser sambungan baut rinci mengikuti rumpun Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E dan Bab 14C. Terhubung ke Bab 15B–15E. Sumber: ISO 59004:2024; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Menyatukan modul elektronik sensitif ke dalam bodi logam dengan lem epoksi permanen sehingga tidak dapat diservis.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Modular untuk Upgrade dan Perawatan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan subsistem yang cepat usang (kontroler, sensor) dari struktur mekanik yang berumur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang batas modul mesin agar komponen elektronik dapat ditingkatkan tanpa membongkar rangka.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan siklus teknologi: rangka mekanik (15–20 tahun) vs perangkat lunak/elektronik (5–7 tahun).</li><li>Antarmuka mekanik dan kelistrikan standar antar-modul.</li><li>Keuntungan mengurangi downtime lewat konsep swap-and-repair.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio keseragaman antarmuka modul: $R_{\text{std}} = \frac{N_{\text{modul,antarmuka\_standar}}}{N_{\text{modul,total}}} \times 100\%$. Nilai tinggi mempercepat pertukaran suku cadang lintas tipe mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur modularisasi: (1) kelompokkan komponen dengan umur pakai atau laju inovasi serupa; (2) letakkan kontroler dan antarmuka komunikasi dalam kotak modular terpisah; (3) gunakan konektor standar yang dilengkapi penguncian mekanik; (4) siapkan cadangan modul siap pasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin kemas dipisah menjadi 4 modul utama (rangka, aktuator, panel daya, dan unit kontrol cerdas). Ketika prosesor usang setelah 6 tahun, hanya 1 modul ($25\%$ unit) yang diganti tanpa menyentuh rangka baja utama. Latihan: Mengapa memisahkan modul sensor dari modul motor penggerak mempermudah retrofit mesin lama?</p>
  <h4>Batas Cakupan</h4><p>Pendekatan desain arsitektur produk skala penuh dirujuk ke rumpun Metodologi Perancangan Produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2D dan Bab 15A. Terhubung ke Bab 15C (pengantar remanufaktur). Sumber: ISO 59004:2024; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan papan mikrokontroler khusus langsung di dalam badan motor sehingga keduanya harus dibuang bila salah satu rusak.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Remanufaktur Modul Mesin: Standar Kelayakan dan Uji Ulang</h3></summary>
  <p><strong>Catatan:</strong> Memahami proses mengembalikan modul bekas ke kondisi setara baru melalui pengujian terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur dasar remanufaktur modul inti mesin beserta kriteria lulus uji fungsi.</p>
  <h4>Poin bahasan</h4><ul><li>Tahap inti remanufaktur: pembongkaran, pembersihan, inspeksi kelayakan, penggantian bagian aus, perakitan ulang, dan pengujian akhir.</li><li>Perbedaan remanufaktur (setara spesifikasi baru) vs perbaikan darurat (hanya kembali jalan).</li><li>Pentingnya data historis jam operasi untuk menyaring modul inti (core).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat pemulihan inti (core yield): $Y_{\text{core}} = \frac{N_{\text{modul,lulus\_reman}}}{N_{\text{modul,masuk}}} \times 100\%$. Semakin rendah tingkat korosi atau kerusakan mekanik, semakin tinggi $Y_{\text{core}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saringan awal: (1) lakukan inspeksi visual dan uji tahanan isolasi/gerak awal; (2) pisahkan komponen yang retak struktural; (3) ganti semua bagian aus standar (seal, bantalan, kapasitor tua); (4) jalankan uji beban penuh seperti unit baru sebelum memberi label lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 20 motor servo bekas yang masuk proses remanufaktur, 16 memiliki rangka dan lilitan sehat serta lulus uji ulang setelah ganti bantalan dan seal ($Y_{\text{core}} = 16/20 = 80\%$). Latihan: Sebutkan 2 alasan mengapa pengujian akhir remanufaktur wajib sama ketatnya dengan pengujian unit baru.</p>
  <h4>Batas Cakupan</h4><p>Standar sertifikasi remanufaktur sektoral penuh berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14B dan Bab 15B. Terhubung ke Bab 15D (desain tahan aus). Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Menjual kembali modul bekas yang hanya dibersihkan permukaannya dengan label setara baru tanpa penggantian komponen aus.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Daya Tahan Desain dengan Biaya dan Berat</h3></summary>
  <p><strong>Catatan:</strong> Memilih material dan margin keamanan yang cukup untuk mencegah kegagalan dini tanpa pemborosan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua opsi komponen aus berdasarkan total massa dan biaya per tahun operasi.</p>
  <h4>Poin bahasan</h4><ul><li>Over-design berlebihan menambah energi gerak pada komponen bergerak.</li><li>Under-design memicu keausan cepat dan limbah suku cadang berlebih.</li><li>Optimasi difokuskan pada bagian yang mengalami gesekan atau kelelahan siklus tinggi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya dan massa tahunan komponen aus: $C_{\text{th}} = \frac{C_{\text{beli}} + C_{\text{ganti}}}{L}$ dan $m_{\text{th}} = \frac{m}{L}$, dengan $L$ umur pakai komponen dalam tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) hitung umur pakai perkiraan dari beban dan siklus operasi; (2) bandingkan komponen standar vs tugas berat (heavy-duty) memakai $C_{\text{th}}$ dan $m_{\text{th}}$; (3) pastikan kenaikan massa tidak memicu lonjakan inersia dan konsumsi daya motor secara drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bantalan standar ($C = \text{Rp}200\text{ ribu}$, pasang $\text{Rp}300\text{ ribu}$, $m = 0,4\text{ kg}$) bertahan $L = 1\text{ tahun}$ ($C_{\text{th}} = \text{Rp}500\text{ ribu/thn}$). Bantalan keramik/tahan lama ($C = \text{Rp}600\text{ ribu}$, pasang $\text{Rp}300\text{ ribu}$, $m = 0,4\text{ kg}$) bertahan $L = 3\text{ tahun}$ ($C_{\text{th}} = \text{Rp}300\text{ ribu/thn}$, massa tahunan turun $66,7\%$). Latihan: Hitung $C_{\text{th}}$ jika biaya henti mesin saat penggantian sebesar $\text{Rp}1\text{ juta}$ turut diperhitungkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga (FEA) kelelahan struktur yang menjadi materi rumpun Konstruksi dan Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14E dan Bab 15C. Terhubung ke Bab 15E. Sumber: ISO 59004:2024; Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Memilih suku cadang termurah hanya dari harga beli awal tanpa menghitung biaya pemasangan berulang dan downtime.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Ringkas Kesiapan Sirkularitas Desain Mesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aspek pembongkaran, modularitas, dan ketertelusuran ke dalam alat evaluasi satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai rancangan mesin baru memakai skor kesiapan sirkularitas sederhana sebelum rilis produksi.</p>
  <h4>Poin bahasan</h4><ul><li>Enam kriteria inti: sambungan reversibel, keseragaman baut, modularitas kontrol, penandaan material, catatan digital, dan efisiensi energi.</li><li>Pemberian skor 0–2 per kriteria agar cepat digunakan dalam tinjauan desain (design review).</li><li>Identifikasi 2–3 perbaikan bernilai tertinggi sebelum pembekuan gambar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan sirkularitas: $SC = \frac{\sum_{i=1}^{6} s_i}{12} \times 100\%$, dengan $s_i \in \{0, 1, 2\}$ (0 tidak terpenuhi, 1 sebagian, 2 penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan: (1) bahas daftar periksa dalam rapat tinjauan desain lintas disiplin; (2) beri skor berdasarkan bukti gambar/BOM nyata; (3) jika $SC < 60\%$, wajib rumuskan minimal 2 revisi mekanik atau dokumentasi sebelum produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skor 6 kriteria berturut-turut $(2, 1, 2, 1, 1, 2)$ menghasilkan total $9/12$ atau $SC = 75\%$. Latihan: Tentukan 2 kriteria dengan skor 1 yang paling murah ditingkatkan menjadi 2 pada tahap desain.</p>
  <h4>Batas Cakupan</h4><p>Skor ini adalah alat saringan rekayasa internal dan bukan pengganti standar penilaian sirkularitas organisasi formal seperti ISO 59020.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14 dan Bab 15A–15D. Menutup bagian keberlanjutan dan berlanjut ke Bab 16 (regulasi mesin cerdas). Sumber: ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Mengisi daftar periksa setelah mesin selesai dirakit ketika revisi pengikat dan rangka sudah tidak mungkin dilakukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Regulasi Mesin Cerdas yang Berkembang: Regulation (EU) 2023/1230 dan Kepatuhan Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arah regulasi keselamatan mesin modern yang memengaruhi desain produk ekspor dan dokumentasi digital, khususnya Regulation (EU) 2023/1230.</p>
  <details>
  <summary><h3>A. Peralihan dari Machinery Directive 2006/42/EC ke Regulation (EU) 2023/1230</h3></summary>
  <p><strong>Catatan:</strong> Memahami jadwal berlaku dan perubahan bentuk hukum regulasi mesin Uni Eropa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan utama regulasi baru terhadap direktif lama serta tanggal berlakunya secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Status hukum sebagai Regulation (berlaku seragam langsung di seluruh negara anggota UE).</li><li>Mencabut dan menggantikan Machinery Directive 2006/42/EC efektif mulai 20 Januari 2027.</li><li>Cakupan produk termasuk mesin, peralatan yang dapat dipertukarkan, dan komponen keselamatan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang masa berlaku kewajiban utama: pasal notifikasi/lembaga penilaian (Pasal 26–42) sejak 20 Januari 2024, sedangkan penerapan penuh bagi pabrikan efektif 20 Januari 2027. Untuk produk baru, kesesuaian mengacu pada persyaratan esensial kesehatan dan keselamatan (Annex III).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kesiapan pabrikan: (1) periksa apakah mesin atau modul ditujukan untuk pasar UE atau rantai pasok global; (2) cocokkan klasifikasi produk terhadap daftar cakupan Regulation (EU) 2023/1230; (3) susun jadwal penyesuaian dokumen teknis dan label CE sebelum 20 Januari 2027.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah mesin pengemasan cerdas yang akan dikirim ke Jerman setelah 20 Januari 2027 harus mematuhi Regulation (EU) 2023/1230, bukan lagi merujuk semata ke 2006/42/EC. Latihan: Hitung selisih waktu persiapan tersisa jika audit desain internal dilakukan 12 bulan sebelum batas efektif.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini bersifat edukasi rekayasa, bukan nasihat hukum. Untuk pasar non-UE (termasuk Indonesia), periksa regulasi nasional yang berlaku (SNI/Kemenperin/Kemnaker).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10 (keselamatan mesin). Terhubung ke Bab 16B–16E. Sumber: Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Tetap mencantumkan referensi 2006/42/EC pada deklarasi kesesuaian mesin baru yang dipasarkan ke UE setelah 20 Januari 2027.</p>
  </details>
  <details>
  <summary><h3>B. Tuntutan Baru pada Sistem Adaptif, Pembelajaran Otomatis, dan Ketahanan Siber</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti cara regulasi modern menanggapi perilaku perangkat lunak yang berevolusi dan risiko gangguan siber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum implikasi keamanan siber dasar dan modifikasi substansial terhadap sistem kendali mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Perlindungan terhadap korupsi perangkat lunak atau akses tidak sah yang memengaruhi keselamatan.</li><li>Konsep modifikasi substansial (substantial modification) pada mesin yang sedang beroperasi.</li><li>Pemisahan ketat antara pembaruan algoritma adaptif dan komponen keselamatan tersertifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji saringan modifikasi substansial: sebuah perubahan dianggap signifikan bila memenuhi dua syarat: tidak direncanakan pabrikan semula DAN menciptakan bahaya baru atau meningkatkan risiko sehingga menuntut pengamanan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi rekayasa: (1) catat integritas versi perangkat lunak keselamatan; (2) batasi antarmuka pemrograman jarak jauh dengan autentikasi; (3) simpan bukti pengujian setiap perubahan kontrol agar mudah dinilai apakah termasuk modifikasi substansial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah fitur pembacaan sensor daya pasif (hanya baca) ke mesin lama umumnya tidak mengubah perilaku keselamatan. Sebaliknya, menambah gerak otomatis tanpa pengaman baru dapat tergolong modifikasi substansial yang menuntut penilaian risiko ulang. Latihan: Berikan 1 contoh perubahan perangkat lunak yang berisiko mengubah tingkat keamanan mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit penetrasi keamanan siber penuh atau regulasi AI Act secara menyeluruh (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10B dan Bab 16A. Terhubung ke Bab 16C. Sumber: Regulation (EU) 2023/1230; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Membuka port jaringan mesin adaptif langsung ke internet tanpa isolasi atau kontrol akses.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Instruksi Digital dan Ketersediaan Jangka Panjang (Pasal 10 Ayat 7)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat hukum penyediaan panduan penggunaan dalam format digital pada mesin modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal empat persyaratan wajib apabila instruksi penggunaan disediakan secara digital.</p>
  <h4>Poin bahasan</h4><ul><li>Kewajiban menandai pada mesin cara mengakses instruksi digital.</li><li>Format harus dapat dicetak, diunduh, dan disimpan untuk pemakaian luring (offline).</li><li>Ketersediaan daring wajib dipertahankan sepanjang umur pakai mesin dan minimal 10 tahun setelah dipasarkan.</li><li>Hak pengguna meminta salinan kertas gratis serta kewajiban informasi keselamatan esensial dalam kertas untuk pengguna non-profesional.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Durasi minimum ketersediaan daring: $T_{\text{arsip}} \ge \max(L_{\text{mesin}}, 10\text{ tahun})$, dengan $L_{\text{mesin}}$ umur pakai yang diperkirakan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kepatuhan: (1) sediakan pelat atau stiker kode QR tahan lama pada badan mesin; (2) pastikan berkas PDF/HTML luring lengkap tersedia tanpa paywall atau login rumit; (3) jadwalkan pencadangan server dokumen hingga $T_{\text{arsip}}$; (4) siapkan opsi cetak gratis bila diminta pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika mesin produksi dirancang dengan umur pakai $L_{\text{mesin}} = 15\text{ tahun}$, maka instruksi digitalnya wajib tetap dapat diakses daring minimal $T_{\text{arsip}} = 15\text{ tahun}$ sejak ditempatkan di pasar. Latihan: Berapa $T_{\text{arsip}}$ minimum untuk alat bengkel kecil berumur pakai perkiraan 6 tahun?</p>
  <h4>Batas Cakupan</h4><p>Kewajiban detail tiap negara anggota dapat memiliki persyaratan bahasa resmi setempat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9D dan Bab 14D. Terhubung ke Bab 16D. Sumber: Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Menghapus halaman manual daring mesin model lama setelah 3 tahun ketika model baru dirilis.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan Regulasi Mesin dengan Standar Harmonisasi (ISO 12100)</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip presumption of conformity melalui penerapan standar internasional yang diakui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan antara standar Tipe-A, Tipe-B, dan Tipe-C terhadap regulasi keselamatan.</p>
  <h4>Poin bahasan</h4><ul><li>Standar Tipe-A (dasar): ISO 12100 untuk prinsip umum dan penilaian risiko.</li><li>Standar Tipe-B (generik): perangkat pelindung, interlock, jarak aman, dan keselamatan kontrol.</li><li>Standar Tipe-C (spesifik mesin): persyaratan rinci untuk jenis mesin tertentu (robot, mesin pres, mesin CNC).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki penerapan: bila terdapat standar Tipe-C spesifik yang sesuai, ketentuannya mengambil prioritas atas ketentuan umum Tipe-A atau Tipe-B dalam hal detail desain mesin tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) mulai dari ISO 12100 untuk kerangka risiko umum; (2) cari apakah ada standar Tipe-C untuk kategori mesin Anda; (3) gunakan standar Tipe-B untuk mengisi aspek perangkat pelindung dan kendali; (4) catat seluruh standar terpakai dalam berkas teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perancangan mesin frais cerdas, gunakan ISO 12100 (Tipe-A) sebagai induk proses risiko, standar interlock/safety control (Tipe-B), serta standar keselamatan mesin perkakas relevan (Tipe-C). Latihan: Mengapa standar Tipe-A tetap wajib dipakai bila belum ada standar Tipe-C untuk mesin prototipe baru?</p>
  <h4>Batas Cakupan</h4><p>Daftar resmi standar harmonisasi selalu diperbarui; periksa edisi berlaku saat melakukan sertifikasi produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A dan Bab 16A. Terhubung ke Bab 16E. Sumber: ISO 12100:2010; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengutip satu standar umum tanpa memeriksa keberadaan standar Tipe-C spesifik untuk jenis mesinnya.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan Berkas Teknis untuk Audit dan Ekspor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur arsip teknis minimum agar bukti keselamatan, adaptasi, dan efisiensi mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar isi berkas teknis (technical file) yang rapi dan saling tertaut.</p>
  <h4>Poin bahasan</h4><ul><li>Deskripsi umum mesin, gambar mekanik, dan skema rangkaian kelistrikan/kontrol.</li><li>Catatan penilaian risiko ISO 12100 dan hasil pengujian verifikasi batas adaptif.</li><li>Dokumen instruksi penggunaan, hasil uji konsumsi energi (bila relevan), dan deklarasi kesesuaian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan berkas teknis diukur sebagai $R_{\text{doc}} = \frac{N_{\text{dokumen,terverifikasi}}}{N_{\text{dokumen,wajib}}} \times 100\%$, dengan sasaran $100\%$ sebelum pengiriman mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyiapan: (1) gunakan satu struktur folder induk yang konsisten antar-proyek; (2) tautkan ID bahaya di dokumen risiko langsung ke bukti pengujian atau foto pelindung; (3) simpan catatan versi akhir perangkat lunak yang tertanam di mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas teknis mesin mencakup 12 item wajib (deskripsi, skema, BOM, analisis risiko, uji STO, uji batas adaptif, manual, deklarasi, dsb.). Sebelum rilis, seluruh 12 item telah diverifikasi dan ditandatangani ($R_{\text{doc}} = 100\%$). Latihan: Sebutkan 2 dampak penundaan ekspor bila bukti uji batas aman perangkat lunak adaptif belum dilampirkan.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti jasa lembaga sertifikasi resmi (Notified Body) untuk mesin berisiko tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16A–16D. Menutup tema regulasi dan membuka Bab 17 (peran engineer mekatronik). Sumber: Regulation (EU) 2023/1230; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Membuat dokumen teknis baru secara terburu-buru setelah mesin sudah terlanjur dikirim ke pelabuhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Peran Engineer Mekatronik ke Depan dan Kompetensi Lintas-Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan transformasi kompetensi insinyur mekatronik agar mampu memimpin integrasi mesin adaptif, human-centric, dan berkelanjutan.</p>
  <details>
  <summary><h3>A. Profil Kompetensi Berbentuk T dan Sisir (T-Shaped / Comb-Shaped)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keseimbangan antara keahlian teknis mendalam dan keluasan pemahaman lintas disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kekuatan pribadinya pada domain mekanik, elektronik, kontrol, data, dan faktor manusia.</p>
  <h4>Poin bahasan</h4><ul><li>Kedalaman inti: mekanika presisi, aktuasi, instrumentasi, dan logika kontrol waktu-nyata.</li><li>Keluasan horizontal: komunikasi sistem, prinsip ergonomi dasar, efisiensi energi, dan kesadaran regulasi.</li><li>Kemampuan menerjemahkan bahasa teknis antar-tim di pabrik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Profil kompetensi dapat divisualisasikan sebagai vektor skor mandiri $C = (c_{\text{mek}}, c_{\text{elek}}, c_{\text{ktrl}}, c_{\text{data}}, c_{\text{hum}}, c_{\text{sust}})$ dengan skala 1 (pemula) hingga 5 (ahli).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan diri: (1) nilai tiap domain secara jujur berdasarkan proyek nyata yang pernah diselesaikan; (2) pilih 1–2 domain inti untuk dipertahankan pada level 4–5; (3) identifikasi celah domain pendukung terendah untuk dikembangkan dalam 6–12 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang insinyur memiliki profil $(4, 3, 4, 2, 2, 2)$. Prioritas peningkatan terdekat adalah menaikkan literasi data/diagnostik (ke level 3) serta prinsip energi dan ergonomi dasar agar dapat memimpin proyek retrofit penuh. Latihan: Susun vektor skor Anda sendiri beserta 1 target proyek kecil untuk menaikkan domain terendah.</p>
  <h4>Batas Cakupan</h4><p>Penilaian ini bersifat panduan pengembangan karier mandiri, bukan standar sertifikasi profesi resmi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A–1C. Terhubung ke Bab 17B–17E. Sumber: Breque et al. (2021); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Berusaha menjadi ahli level tertinggi di semua domain sekaligus sehingga justru kehilangan kedalaman inti.</p>
  </details>
  <details>
  <summary><h3>B. Kolaborasi Efektif dengan Tim Operator, K3, dan Rekayasa Data</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan teknis perancangan dengan realitas operasional dan analisis data pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kebutuhan lintas-tim dalam format spesifikasi singkat yang mudah disepakati bersama.</p>
  <h4>Poin bahasan</h4><ul><li>Menyusun konteks fisik bersama operator dan tim K3 sebelum mendesain ulang mesin.</li><li>Mendefinisikan arti sinyal, satuan SI, dan laju sampling bersama insinyur data.</li><li>Mengubah keluhan abstrak menjadi indikator terukur yang dapat diuji.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kejelasan serah terima data (data contract) menuntut kelengkapan 4 atribut per variabel: nama sinyal, satuan SI, rentang nilai normal, dan frekuensi sampling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kolaborasi: (1) adakan lokakarya singkat 60 menit bersama operator, teknisi, K3, dan tim data di awal proyek; (2) sepakati daftar KPI mesin (kualitas, kWh/unit, keselamatan); (3) tinjau ulang prototipe bersama setiap tonggak capaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengirim sinyal `temp_b1` tanpa keterangan satuan menyebabkan insinyur data mengira derajat Fahrenheit padahal Celsius. Penambahan kontrak data (`bearing_temp_c`, `°C`, `25–85`, `1 Hz`) meniadakan ambiguitas. Latihan: Tulis kontrak data ringkas untuk sinyal getaran RMS dan sinyal daya aktif mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek perangkat lunak Agile secara rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17A. Terhubung ke Bab 17C (validasi kritis terhadap keluaran AI). Sumber: Breque et al. (2021); Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan data mentah mesin ke tim AI/data tanpa menjelaskan arti fisik, satuan, maupun kondisi transien start-stop.</p>
  </details>
  <details>
  <summary><h3>C. Sikap Kritis dan Verifikasi Fisik terhadap Rekomendasi Otomatis dan AI</h3></summary>
  <p><strong>Catatan:</strong> Menjaga tanggung jawab rekayasa agar tidak meloloskan hasil simulasi atau model yang melanggar hukum fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan tiga uji kewajaran fisika cepat terhadap keluaran algoritma adaptif atau model AI.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan konsistensi dimensi dan satuan SI.</li><li>Pemeriksaan neraca massa dan energi (output tidak melebihi input).</li><li>Pemeriksaan batas fisik aktuator dan tren di kondisi ekstrem.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji efisiensi semu: setiap rekomendasi atau estimasi proses yang menghasilkan $\eta > 100\%$ atau konsumsi energi negatif wajib ditolak sebagai kesalahan model atau kesalahan kalibrasi sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) cek kesesuaian satuan di setiap antarmuka model; (2) bandingkan hasil prediksi terhadap perhitungan tangan orde-besaran (back-of-the-envelope); (3) uji perilaku pada data di luar rentang latih (out-of-distribution); (4) dokumentasikan keputusan penerimaan atau penolakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model prediksi menyarankan penurunan tekanan udara dari 6 bar ke 4 bar akan meningkatkan gaya dorong silinder $20\%$ tanpa mengubah diameter. Secara fisika ($F = P \cdot A$), rekomendasi tersebut mustahil dan wajib ditolak. Latihan: Berikan 1 contoh uji kewajaran cepat untuk memvalidasi hasil estimasi penghematan kWh sebuah perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tanggung jawab rekayasa praktis. Pembahasan etika AI filosofis dan regulasi umum AI berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5E dan Bab 17B. Terhubung ke Bab 17D. Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Memercayai keluaran grafik halus dari sistem berbasis AI tanpa melakukan pengecekan neraca energi atau satuan fisik.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Rekayasa yang Dapat Diaudit dan Portabel</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan mendokumentasikan alasan desain (design rationale) agar mesin mudah dirawat bertahun-tahun kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis catatan keputusan teknis singkat yang memuat opsi, dasar pemilihan, dan batas penerapan.</p>
  <h4>Poin bahasan</h4><ul><li>Architecture Decision Record (ADR) ringkas untuk keputusan mekatronika utama.</li><li>Mencatat asumsi beban, batas keselamatan, dan alasan menolak opsi alternatif.</li><li>Menjamin kemudahan alih pengetahuan ketika anggota tim berganti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format ADR satu halaman memuat tepat 5 blok: Konteks, Keputusan, Alasan & Perhitungan Kunci, Konsekuensi/Batas Aman, dan Rujukan Standar/Sumber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) buat 1 ADR untuk setiap keputusan besar (misalnya memilih gain scheduling dibanding PID tetap, atau memilih VFD dibanding katup); (2) simpan bersama gambar dan kode program di repositori versi; (3) perbarui status jika keputusan diganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ADR untuk pemilihan mode siaga otomatis mencatat alasan memilih timeout $180\text{ s}$ berdasarkan data distribusi jeda bahan dan energi restart motor, sehingga teknisi tahun depan tidak asal menghapus timer tersebut. Latihan: Tulis kerangka 5 blok ADR untuk keputusan memisahkan safety PLC dari komputer adaptif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format dokumentasi khusus industri kedirgantaraan atau medis yang memiliki standar dokumentasi tersendiri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16E dan Bab 17C. Terhubung ke Bab 17E. Sumber: ISO 12100:2010; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyimpan versi akhir gambar atau kode tanpa pernah mencatat alasan teknis di balik batasan yang dipilih.</p>
  </details>
  <details>
  <summary><h3>E. Membangun Portofolio Proyek Mesin Cerdas yang Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pemahaman seluruh buku ke dalam proyek terukur untuk pembuktian kompetensi profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ruang lingkup satu proyek mini yang mencakup aspek adaptasi, kenyamanan operator, dan energi.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan kasus nyata berskala terjangkau (misalnya stasiun uji meja, retrofit pompa, atau sel perakitan kecil).</li><li>Kewajiban mencantumkan angka baseline sebelum dan sesudah perbaikan.</li><li>Dokumentasi jelas mengenai keterbatasan dan langkah selanjutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Komposisi portofolio ideal mencakup minimal 4 bukti terukur: skema sistem/batas aman, hasil verifikasi numerik (kWh atau galat), uji keterpakaian sederhana, dan ringkasan pelajaran yang dipetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: (1) pilih satu masalah nyata berbatas jelas; (2) ukur kondisi awal sebelum mengubah apa pun; (3) terapkan 1 peningkatan terfokus; (4) ukur ulang dan publikasikan laporan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek retrofit kipas pendingin laboratorium dengan VFD dan mode siaga otomatis mencatat penurunan daya dari $1,20\text{ kW}$ ke $0,65\text{ kW}$ (hemat $45,8\%$) serta penurunan kebisingan $5\text{ dB}$ pada jarak operator. Latihan: Rumuskan judul dan 2 indikator keberhasilan terukur untuk proyek portofolio pertama Anda.</p>
  <h4>Batas Cakupan</h4><p>Menjadi persiapan langsung menuju peta belajar lanjutan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17A–17D. Terhubung ke Bab 18 (peta belajar lanjutan). Sumber: Bolton (2019); Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Membangun proyek demonstrasi tanpa mengukur kondisi awal sehingga tidak bisa membuktikan besarnya peningkatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Belajar Lanjutan: Kontrol, Robotika, AI, dan Rekayasa Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup rangkaian seri Sistem Mekatronika dengan menyajikan empat jalur pendalaman pasca-Buku 58 beserta prasyarat dan proyek latihannya.</p>
  <details>
  <summary><h3>A. Jalur 1 — Kontrol Lanjut dan Sistem Adaptif Formal</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca yang ingin mendalami pembuktian kestabilan, kontrol optimal, dan identifikasi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan urutan topik kontrol lanjut setelah memahami gain scheduling dan STR pengantar.</p>
  <h4>Poin bahasan</h4><ul><li>Dasar ruang keadaan (state-space), keterkendalian, dan keteramatan.</li><li>Identifikasi sistem (Recursive Least Squares) dan Model Predictive Control (MPC).</li><li>Teori kestabilan Lyapunov untuk sistem adaptif non-linear dan MRAC formal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat matematika inti: aljabar linear matriks ($\dot{x} = Ax + Bu$), transformasi Laplace/Z, serta kalkulus multivariabel untuk menganalisis nilai eigen $\text{Re}(\lambda_i(A)) < 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belajar terarah: (1) kuasai kontrol ruang keadaan dan LQR; (2) pelajari identifikasi sistem orde rendah; (3) terapkan MPC dengan kendala fisik pada simulasi; (4) perdalam pembuktian kestabilan MRAC dan kontrol tangguh (robust control).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh proyek latihan: Rancang simulasi pengendali LQR untuk bandul terbalik beroda atau MPC sederhana untuk menjaga suhu oven dengan batas daya pemanas maksimum. Latihan: Periksa kestabilan sistem $\dot{x} = -3x + u$ dari nilai eigennya dan jelaskan artinya bagi respons bebas.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyediakan peta kurikulum terstruktur; penurunan teori lengkap dilakukan di literatur kontrol lanjut atau rumpun terkait.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2 dan Bab 3. Terhubung ke Bab 18E (memilih jalur). Sumber: Alciatore (2018); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke kontrol optimal non-linear tanpa memahami kestabilan sistem linear ruang keadaan.</p>
  </details>
  <details>
  <summary><h3>B. Jalur 2 — Robotika Kolaboratif, Kinematika, dan Kontrol Gaya</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca yang ingin mendalami pergerakan multi-sumbu dan interaksi fisik robot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan topik lanjutan utama menuju perancangan sel robotika yang aman.</p>
  <h4>Poin bahasan</h4><ul><li>Kinematika maju/balik dan matriks Jacobian untuk kecepatan dan gaya ujung lengan.</li><li>Perencanaan lintasan bebas tumbukan dan kendali impedansi/admitansi.</li><li>Integrasi penglihatan mesin (vision-guided robotics) dan standar keselamatan cobot (Buku 34).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hubungan gaya ujung lengan $F$ dan torsi sendi $\tau$ dinyatakan lewat transpos Jacobian: $\tau = J^T(q)\,F$, menjadi fondasi penting dalam pengawasan batas gaya kolaboratif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belajar terarah: (1) kuasai transformasi homogen dan kinematika 2-DOF hingga 6-DOF; (2) terapkan Jacobian untuk batas torsi; (3) pelajari simulasi robotika (misalnya ROS/Gazebo); (4) integrasikan dengan aturan keselamatan Buku 34.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh proyek latihan: Hitung kinematika balik dan batas torsi sendi lengan planar 2-DOF sepanjang $L_1 = 0,4\text{ m}$ dan $L_2 = 0,3\text{ m}$ yang memindahkan beban $2\text{ kg}$. Latihan: Tinjau ulang standar keselamatan cobot pada Buku 34 sebelum merancang sel kolaboratif nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penjelasan detail keselamatan cobot dan parameter ISO/TS 15066 (milik Buku 34).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8 dan Buku 34. Terhubung ke Bab 18E. Sumber: Bolton (2019); ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Merancang lintasan robot cepat tanpa menghitung batas torsi puncak sendi dan jarak henti aman.</p>
  </details>
  <details>
  <summary><h3>C. Jalur 3 — Kecerdasan Buatan Tersemat (Edge AI) dan Diagnostik Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah pendalaman dari deteksi anomali statistik menuju pembelajaran mesin ringan di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan topik pembelajaran mesin terapan yang relevan untuk pemantauan kondisi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Pengolahan sinyal spektrum (FFT, envelope analysis) untuk fitur getaran bantalan.</li><li>Klasifikasi kondisi ringan (decision tree, random forest, SVM) dan autoencoder anomali.</li><li>Kuantisasi dan optimasi model untuk berjalan di mikrokontroler atau edge gateway (selaras Buku 52).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan komputasi edge dinyatakan oleh anggaran latensi $t_{\text{inferensi}} < T_{\text{sampling}}$ dan batas memori RAM/Flash perangkat tertanam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belajar terarah: (1) kuasai ekstraksi fitur domain waktu dan frekuensi; (2) latih model sederhana dengan data berlabel nyata; (3) ukur precision/recall dan false alarm; (4) deploy pada perangkat edge dengan pemantauan drift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh proyek latihan: Bandingkan akurasi deteksi ketidakseimbangan kipas antara ambang RMS sederhana (Bab 4C) dan klasifikasi berbasis spektrum FFT pada 3 kecepatan putaran berbeda. Latihan: Mengapa fitur fisik yang tepat sering jauh lebih efektif daripada memperbesar ukuran model AI?</p>
  <h4>Batas Cakupan</h4><p>Penerapan teknis edge AI dasar sudah dibahas di Buku 52; jalur ini berfokus pada pendalaman lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4, Bab 5, dan Buku 52. Terhubung ke Bab 18E. Sumber: ISO 17359:2018; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Melatih model AI kompleks pada dataset kecil tanpa memisahkan pengujian berdasarkan mesin atau hari pengambilan data.</p>
  </details>
  <details>
  <summary><h3>D. Jalur 4 — Rekayasa Data Industri, Digital Twin, dan Analitik Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca yang tertarik pada konektivitas pabrik, integrasi data multi-mesin, dan optimasi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan arsitektur keterampilan data yang dibutuhkan untuk membangun pemantauan skala lini.</p>
  <h4>Poin bahasan</h4><ul><li>Protokol industri (OPC UA, MQTT) dan basis data deret waktu (time-series database).</li><li>Pemodelan digital twin untuk simulasi jadwal hemat energi sebelum dijalankan.</li><li>Integrasi metrik energi, OEE, dan perintah kerja pemeliharaan (selaras Buku 55).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas penyimpanan data kasar tahunan: $D_{\text{thn}} = N_{\text{sinyal}} \times f_s \times B_{\text{sampel}} \times T_{\text{detik/thn}}$ (byte), penting untuk memilih arsitektur edge filtering vs cloud.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan belajar terarah: (1) pahami pemodelan data dan pembersihan time-series; (2) pelajari MQTT/OPC UA untuk pengumpulan data standar; (3) bangun dasbor EnPI otomatis; (4) eksplorasi simulasi what-if jadwal produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan kapasitas: 20 sinyal pada $f_s = 1\text{ Hz}$ dengan $B = 8\text{ byte/sampel}$ menghasilkan $20 \times 1 \times 8 \times 31.536.000 \approx 5,05\text{ GB/tahun}$ sebelum kompresi. Latihan: Hitung ukuran data mentah jika frekuensi sampling naik ke $100\text{ Hz}$ pada jumlah sinyal yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi infrastruktur cloud perusahaan besar atau topik keamanan jaringan penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12 dan Buku 55. Terhubung ke Bab 18E. Sumber: ISO 50001:2018; Breque et al. (2021).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh data mentah berfrekuensi tinggi di cloud tanpa strategi agregasi sehingga membengkakkan biaya penyimpanan.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Jalur Belajar Sesuai Tujuan Karier dan Target Industri</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca menyusun rencana belajar 12 bulan yang realistis dan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu jalur utama dan satu jalur pendukung beserta tonggak proyek triwulanan.</p>
  <h4>Poin bahasan</h4><ul><li>Penyesuaian jalur dengan tipe industri (otomotif, proses kontinu, mesin perkakas, integrator sistem).</li><li>Prinsip satu fokus utama per semester agar pemahaman tuntas dan menghasilkan karya nyata.</li><li>Rencana evaluasi diri tiap 3 bulan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alokasi waktu belajar terarah yang disarankan: 70% praktik proyek/simulasi, 20% diskusi/tinjauan rekan, dan 10% studi teori baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan rencana: (1) pilih 1 jalur utama dari Bab 18A–18D; (2) tetapkan 1 proyek kecil per kuartal; (3) tentukan indikator selesai proyek (kode berjalan, data teruji, dokumentasi ADR); (4) tinjau ulang relevansi tiap akhir tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insinyur perawatan pabrik memilih Jalur 3 (Diagnostik Lanjut) sebagai fokus utama dan Jalur 4 (Analitik Energi) sebagai pendukung dengan target kuartal 1 membangun baseline getaran 3 motor kritis. Latihan: Tulis rencana belajar 3 bulan pertama Anda lengkap dengan 1 target luaran nyata.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembelajaran mandiri terapan pasca-seri Buku 49–58.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17E dan Bab 18A–18D. Menuju studi kasus terpadu penutup pada Bab 19. Sumber: Breque et al. (2021); Bolton (2019).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mempelajari keempat jalur secara bersamaan hingga tidak ada satu pun proyek praktis yang tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Modernisasi Mesin CNC Menuju Adaptif, Human-Centric, dan Hemat Energi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh pilar Buku 58 pada satu proyek modernisasi (retrofit) mesin CNC tiga sumbu eksisting tanpa mengganti rangka utamanya.</p>
  <details>
  <summary><h3>A. Profil Awal Mesin CNC dan Sasaran Modernisasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi dasar mekanik, energi, keselamatan, dan beban operator sebelum proyek dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun lembar data baseline awal mesin sebagai pembanding keberhasilan modernisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Rangka besi cor CNC 3-sumbu sehat berusia 12 tahun (massa $2.400\text{ kg}$).</li><li>Masalah utama: daya siaga tinggi, tidak ada pemantauan getaran bantalan, dan operator sering menyesuaikan laju umpan secara manual.</li><li>Sasaran: adaptasi laju umpan terbatas, peringatan dini kondisi, perbaikan kemudahan akses, dan penghematan energi per unit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Data awal: output rata-rata $Q = 40\text{ unit/shift}$ (8 jam), konsumsi energi $E_{\text{awal}} = 68,0\text{ kWh/shift}$ ($SEC_{\text{awal}} = 1,70\text{ kWh/unit}$), waktu siaga/idle $2,0\text{ jam/shift}$ ($4,0\text{ kW}$), dan tingkat intervensi operator $R_{ov} = 6,0\text{ kali/shift}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit awal: (1) pastikan akurasi mekanik dasar rangka dan pemandu masih layak pakai; (2) ukur daya per mode selama 5 shift berturut-turut; (3) catat frekuensi keluhan operator dan downtime tahun lalu; (4) verifikasi cakupan regulasi keselamatan eksisting.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan awal: Energi mode idle/siaga menyumbang $2,0 \times 4,0 = 8,0\text{ kWh/shift}$ ($11,8\%$ dari total energi shift). Latihan: Hitung intensitas massa material tahunan awal jika mesin awalnya direncanakan pensiun pada umur 12 tahun.</p>
  <h4>Batas Cakupan</h4><p>Angka studi kasus bersifat sintetis-realistis untuk latihan integrasi lintas bab dan bukan data kontrak vendor tertentu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1, Bab 11, dan Bab 14. Terhubung ke Bab 19B–19F. Sumber: ISO 14955-1:2017; ISO 59004:2024.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemasangan perangkat lunak cerdas tanpa memverifikasi terlebih dahulu kondisi kelurusan mekanik dan baseline daya.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Kontrol Adaptif Terbatas dan Self-Diagnostik Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Merancang penyesuaian laju umpan (feed override) terbatas serta pemantauan kesehatan spindel sesuai ISO 17359.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koridor aman adaptasi dan ambang peringatan getaran spindel CNC.</p>
  <h4>Poin bahasan</h4><ul><li>Loop adaptif lambat menyesuaikan laju umpan dalam rentang $80\%\text{–}105\%$ terhadap arus spindel.</li><li>Guardrail perangkat lunak membatasi laju perubahan dan mengembalikan ke $100\%$ bila sinyal sensor gagal.</li><li>Pemantauan getaran RMS bantalan dengan debouncing dan CUSUM ringan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Baseline arus spindel saat potong nominal $I_{\text{nom}} = 14,0\text{ A}$; batas penyesuaian otomatis aktif bila $I > 16,0\text{ A}$ dengan penurunan umpan bertahap hingga lantai $80\%$. Baseline getaran sehat $\mu_v = 1,4\text{ mm/s}$, $\sigma_v = 0,2\text{ mm/s}$ $\Rightarrow T_W = 2,0\text{ mm/s}$ dan $T_A = 2,4\text{ mm/s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) validasi sensor arus dan getaran; (2) jalankan shadow mode selama 2 minggu (target kesesuaian $A_s \ge 99\%$); (3) aktifkan pembatas $[80\%, 105\%]$ dengan pemisahan kanal keselamatan; (4) integrasikan peringatan ke tiket pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan material sedikit lebih keras, arus naik ke $17,2\text{ A}$ sehingga sistem menurunkan laju umpan secara halus ke $90\%$ untuk menjaga beban termal motor tanpa intervensi operator. Latihan: Tentukan berapa ambang bahaya akhir jika batas spesifikasi pabrikan bantalan adalah $2,3\text{ mm/s}$.</p>
  <h4>Batas Cakupan</h4><p>Detail kode PLC atau arsitektur penggerak CNC penuh merujuk ke Buku 51–53.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2, Bab 3, Bab 4, dan Bab 6. Terhubung ke Bab 19C. Sumber: ISO 17359:2018; Alciatore (2018).</p>
  <h4>Kesalahan umum</h4><p>Memberi izin algoritma menurunkan atau menaikkan umpan hingga $0\%$ atau $150\%$ tanpa batas koridor tervalidasi.</p>
  </details>
  <details>
  <summary><h3>C. Peningkatan Aspek Human-Centric dan Keselamatan Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kejelasan status bagi operator, kenyamanan akses servis, dan pemisahan lapisan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan antarmuka kerja dan risiko residual sesuai ISO 12100:2010.</p>
  <h4>Poin bahasan</h4><ul><li>Pengungkapan bertingkat: 5 indikator inti di posisi nyaman plus alasan perubahan umpan otomatis.</li><li>Pemindahan port diagnostik dan filter pendingin ke pintu samping untuk memudahkan servis.</li><li>Pemisahan penuh interlock pintu dan E-stop melalui relay keselamatan perangkat keras independen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran hasil uji coba operator: tingkat keberhasilan tugas pemulihan macet naik dari $TSR = 80\%$ menjadi $100\%$; frekuensi intervensi override manual turun dari $R_{ov} = 6,0$ menjadi $2,0\text{ kali/shift}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) lakukan uji bersama operator dengan sarung tangan kerja lengkap; (2) uji pemutusan daya/E-stop saat modul adaptif sedang bekerja; (3) periksa kebisingan sekitar setelah penggantian kipas dan penambahan peredam pneumatik; (4) catat semua perubahan di ADR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran kebisingan di posisi berdiri operator turun dari $81\text{ dB}$ menjadi $75\text{ dB}$ ($\Delta L = -6\text{ dB}$) setelah pemasangan peredam katup buang dan penggantian kipas pendingin. Latihan: Jelaskan mengapa fungsi E-stop wajib tetap menghentikan spindel meski komputer pemantau adaptif macet (freeze).</p>
  <h4>Batas Cakupan</h4><p>Desain grafis rinci layar HMI merujuk ke Buku 54.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7, Bab 8, Bab 9, dan Bab 10. Terhubung ke Bab 19D. Sumber: ISO 9241-210:2019; ISO 12100:2010.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kabel tambahan untuk sensor retrofit melintang di area pintu akses yang mengganggu keselamatan operator.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi Energi, Mode Siaga, dan Verifikasi EnPI</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penurunan konsumsi energi per unit output setelah penerapan mode siaga dan VFD pompa pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan energi per shift, per tahun, serta estimasi penurunan emisi karbon operasional.</p>
  <h4>Poin bahasan</h4><ul><li>Mode siaga otomatis setelah jeda $5\text{ menit}$ menurunkan daya idle dari $4,0\text{ kW}$ ke $1,2\text{ kW}$.</li><li>Penambahan VFD pada pompa pendingin dan perbaikan kebocoran udara tekan.</li><li>Sub-meter terkalibrasi terhubung ke pemantauan EnPI shift.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan energi idle: $\Delta E_{\text{sb}} = (4,0 - 1,2) \times 2,0 = 5,6\text{ kWh/shift}$. Tambahan penghematan pompa VFD & perbaikan udara tekan selama pemrosesan sebesar $4,4\text{ kWh/shift}$. Total penghematan $\Delta E = 10,0\text{ kWh/shift}$ sehingga $E_{\text{baru}} = 68,0 - 10,0 = 58,0\text{ kWh/shift}$ dan $SEC_{\text{baru}} = 58,0/40 = 1,45\text{ kWh/unit}$ ($-14,7\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan jumlah output dan kekerasan material sama dengan periode baseline; (2) pantau $CUSUM_E$ selama 30 shift; (3) konversi penghematan kWh tahunan ke kg CO2e dengan faktor grid resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 500 shift/tahun (2 shift $\times$ 250 hari), penghematan listrik mencapai $500 \times 10,0 = 5.000\text{ kWh/tahun}$. Dengan faktor emisi ilustratif $0,78\text{ kg CO}_2\text{e/kWh}$, penurunan emisi adalah $3,90\text{ ton CO}_2\text{e/tahun}$. Latihan: Hitung persentase penghematan biaya listrik tahunan jika tarif rata-rata $\text{Rp}1.450/\text{kWh}$.</p>
  <h4>Batas Cakupan</h4><p>Hasil verifikasi tetap perlu dipantau sepanjang tahun untuk mengantisipasi perubahan variasi lot produksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11, Bab 12, dan Bab 13. Terhubung ke Bab 19E. Sumber: ISO 14955-1:2017; ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan energi tanpa memasukkan biaya listrik dari perangkat komputer adaptif baru yang ditambahkan.</p>
  </details>
  <details>
  <summary><h3>E. Retensi Nilai Sirkular dan Kepatuhan Dokumentasi Digital</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan memperpanjang umur pakai rangka CNC dan menata berkas teknis siap audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan beban material tahunan akibat retrofit dan memverifikasi kelengkapan arsip digital.</p>
  <h4>Poin bahasan</h4><ul><li>Rangka besi cor $2.400\text{ kg}$ diperpanjang umur pakainya dari $12\text{ tahun}$ menjadi $18\text{ tahun}$.</li><li>Seluruh sensor dan modul adaptif dipasang dengan konektor cepat serta ukuran baut seragam.</li><li>Panduan operasi dan kode QR luring tersedia pada bodi mesin (selaras praktik Regulation (EU) 2023/1230).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Intensitas massa material tahunan turun dari $\dot{m}_1 = 2400/12 = 200,0\text{ kg/tahun}$ menjadi $\dot{m}_2 = 2400/18 \approx 133,3\text{ kg/tahun}$ (hemat $66,7\text{ kg/tahun}$ atau $-33,3\%$). Skor kesiapan sirkularitas naik dari $5/12$ ($41,7\%$) menjadi $10/12$ ($83,3\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan teknis: (1) perbarui BOM dengan daftar modul tambahan dan materialnya; (2) simpan berkas PDF luring dan penilaian risiko ISO 12100 yang diperbarui; (3) pastikan arsip daring disimpan minimal 10 tahun sesuai praktik regulasi modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan kode QR tahan minyak di samping panel kontrol memberikan akses langsung ke skema listrik baru, prosedur pemulihan macet, dan daftar suku cadang modular. Latihan: Sebutkan 2 alasan mengapa pemisahan modul adaptif ini memudahkan retrofit berikutnya 6 tahun mendatang.</p>
  <h4>Batas Cakupan</h4><p>Untuk ekspor ke UE setelah 20 Januari 2027, tinjau apakah perubahan memenuhi kriteria modifikasi substansial dalam Regulation (EU) 2023/1230.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14, Bab 15, dan Bab 16. Terhubung ke Bab 19F (evaluasi akhir). Sumber: ISO 59004:2024; Regulation (EU) 2023/1230.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembaruan gambar kelistrikan setelah proyek retrofit selesai sehingga menyulitkan teknisi berikutnya.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Akhir Multi-Kriteria dan Rencana Tindak Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh hasil proyek ke dalam satu skor utilitas seimbang seperti yang diperkenalkan pada Bab 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keberhasilan proyek modernisasi secara menyeluruh dan mengidentifikasi peluang perbaikan tahap berikutnya.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan skor sebelum dan sesudah modernisasi pada pilar kinerja, energi, ketangguhan, dan beban operator.</li><li>Tinjauan balik terhadap sasaran awal dan catatan pelajaran penting (lessons learned).</li><li>Penetapan peta jalan replikasi ke mesin lain di lini yang sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Menggunakan bobot Bab 1D ($0,30$ kinerja, $0,25$ energi, $0,25$ ketangguhan, $0,20$ beban operator): skor awal $(72, 52, 60, 55)$ $\Rightarrow U_{\text{awal}} = 60,6$; skor akhir $(82, 76, 80, 84)$ $\Rightarrow U_{\text{akhir}} = 80,4$ (peningkatan $+19,8$ poin atau $+32,7\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi akhir: (1) validasi seluruh data angka dengan tim lintas fungsi; (2) dokumentasikan penghematan energi, penurunan intervensi operator, dan hasil audit risiko; (3) replikasi modul yang terbukti berhasil ke mesin sejenis; (4) jadwalkan tinjauan ulang setiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perhitungan terverifikasi: $U_{\text{awal}} = 0,30(72) + 0,25(52) + 0,25(60) + 0,20(55) = 21,6 + 13,0 + 15,0 + 11,0 = 60,6$. $U_{\text{akhir}} = 0,30(82) + 0,25(76) + 0,25(80) + 0,20(84) = 24,6 + 19,0 + 20,0 + 16,8 = 80,4$. Latihan: Lakukan uji sensitivitas dengan mengubah bobot energi menjadi $0,35$ dan kinerja menjadi $0,20$ lalu periksa besarnya peningkatan skor.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Blueprint Buku 58; replikasi lintas-mesin dapat diperdalam melalui Jalur Belajar pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D dan Bab 19A–19E. Terhubung kembali ke portofolio pribadi pada Bab 17E. Sumber: Breque et al. (2021); ISO 17359:2018; ISO 50001:2018.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keberhasilan proyek dari satu indikator tunggal (misalnya kWh saja) tanpa memeriksa beban operator dan keselamatan.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Alciatore, D. G. (2018). <em>Introduction to Mechatronics and Measurement Systems</em> (Edisi ke-5). McGraw-Hill Education. ISBN 978-1-259-89234-9. https://www.mheducation.com/highered/product/introduction-to-mechatronics-and-measurement-systems-alciatore.html</li>
<li>Bolton, W. (2019). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (Edisi ke-7). Pearson Education Limited. ISBN 978-1-292-25097-7.</li>
<li>Breque, M., De Nul, L., &amp; Petridis, A. (2021). <em>Industry 5.0: Towards a sustainable, human-centric and resilient European industry</em>. Directorate-General for Research and Innovation, European Commission. ISBN 978-92-76-25308-2. DOI: 10.2777/308407. https://op.europa.eu/en/publication-detail/-/publication/468a892a-5097-11eb-b59f-01aa75ed71a1/</li>
<li>ISO 12100:2010. <em>Safety of machinery — General principles for design — Risk assessment and risk reduction</em>. International Organization for Standardization. https://cdn.standards.iteh.ai/samples/51528/510735adf40846879b3a026ecf6956a2/ISO-12100-2010.pdf</li>
<li>ISO 14955-1:2017. <em>Machine tools — Environmental evaluation of machine tools — Part 1: Design methodology for energy-efficient machine tools</em>. International Organization for Standardization. https://cdn.standards.iteh.ai/samples/70035/e0cce97c118d4a3f98bb1da9c4aacef8/ISO-14955-1-2017.pdf</li>
<li>ISO 17359:2018. <em>Condition monitoring and diagnostics of machines — General guidelines</em>. International Organization for Standardization.</li>
<li>ISO 50001:2018 (diadopsi identik sebagai SNI ISO 50001:2018). <em>Energy management systems — Requirements with guidance for use</em>. International Organization for Standardization / Badan Standardisasi Nasional.</li>
<li>ISO 59004:2024. <em>Circular economy — Vocabulary, principles and guidance for implementation</em>. International Organization for Standardization (Mei 2024). https://circulareconomy.europa.eu/platform/en/knowledge/iso-590042024-circular-economy-vocabulary-principles-and-guidance-implementation</li>
<li>ISO 9241-210:2019. <em>Ergonomics of human-system interaction — Part 210: Human-centred design for interactive systems</em>. International Organization for Standardization. https://cdn.standards.iteh.ai/samples/77520/8cac787a9e1549e1a7ffa0171dfa33e0/ISO-9241-210-2019.pdf</li>
<li>Regulation (EU) 2023/1230 of the European Parliament and of the Council of 14 June 2023 on machinery (mencabut Directive 2006/42/EC efektif 20 Januari 2027). EUR-Lex. https://eur-lex.europa.eu/EN/legal-content/summary/machinery-safety-requirements.html</li>
</ol>
