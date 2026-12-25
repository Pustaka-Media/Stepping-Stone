<h1>Studi Kasus Kegagalan: Baut, Bantalan, dan Poros</h1>

<h2>Daftar Bab Buku 57</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 Teknik Mesin | Cabang 04 Material dan Metalurgi | Rumpun Pengujian Material dan Analisis Kegagalan | Nomor Buku 57 | Edisi Blueprint v1 (Terverifikasi Python &amp; Standar Resmi ISO/ASM 2013–2021).</p>

<p><strong>Batas Cakupan:</strong> Kasus nyata: baut utama putus (<em>preload</em> kurang, <em>fatigue</em>, hamburan faktor <em>K</em>, verifikasi ISO 898-1:2013); bantalan terkelupas (<em>flaking</em> akibat kontaminasi partikel keras, klasifikasi ISO 15243:2017, kebersihan oli ISO 4406, rasio filter &beta;<sub>x</sub>, dan pembanding erosi listrik/<em>fretting</em>); poros retak di <em>fillet</em> (konsentrasi tegangan <em>K<sub>t</sub></em> dan <em>K<sub>f</sub></em>, faktor Marin, pembacaan <em>ratchet marks</em> dan <em>beach marks</em>, serta deteksi las perbaikan); analisis langkah demi langkah dan kegagalan berantai antar-komponen; keputusan perbaikan empat dimensi (desain lokal, material, proses, inspeksi); penyusunan laporan forensik yang dapat diaudit; serta pelajaran pencegahan untuk tim pemeliharaan dan pengawas. TIDAK membahas desain ulang geometri detail (milik rumpun Metodologi Perancangan Produk di Konstruksi dan Perancangan Mekanikal), TIDAK membahas implementasi <em>corrective action</em> atau sistem RCM pabrik penuh (milik rumpun Manajemen Perawatan dan RCM di Rekayasa Terapan dan Keandalan), dan TIDAK mengulang metode investigasi umum Buku 56 maupun metalografi kuantitatif ASTM E112/E45 Buku 58.</p>

<p><strong>Peta Sumber Primer &amp; Daftar Pustaka Utama:</strong></p>
<ul>
<li><strong>ASM International. (2021).</strong> <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em> (New Edition). Materials Park, OH: ASM International. ISBN 978-1-62708-293-8. (Rujukan utama metodologi kasus, fraktografi baut, bantalan, dan poros).</li>
<li><strong>ISO. (2017).</strong> <em>ISO 15243:2017 — Rolling bearings — Damage and failures — Terms, characteristics and causes</em> (2nd ed., diterbitkan 10 April 2017; menggantikan ISO 15243:2004). (<a href="https://online.standard.no/en/iso-15243-2017">Standard Norge</a>).</li>
<li><strong>ISO. (2013).</strong> <em>ISO 898-1:2013 — Mechanical properties of fasteners made of carbon steel and alloy steel — Part 1: Bolts, screws and studs with specified property classes</em>. (Rujukan kelas baut 8.8, 10.9, 12.9, <em>proof load</em>, dan batas kekerasan).</li>
<li><strong>Budynas, R. G., &amp; Nisbett, J. K. (2020).</strong> <em>Shigley's Mechanical Engineering Design</em> (11th ed.). New York, NY: McGraw-Hill Education. ISBN 978-0-07-339821-1. (Rujukan Ch. 6–8 dan Ch. 11: kelelahan poros, faktor Marin, sambungan baut, dan umur bantalan L<sub>10</sub>).</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Pembacaan Studi Kasus Kegagalan Mekanikal</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan tiga studi kasus utama Buku 57 (baut utama, bantalan gelinding, dan poros ber-fillet) serta membatasi hubungan Buku 57 terhadap Buku 56 (metode investigasi lapangan-ke-lab) dan Buku 58 (metalografi kuantitatif).</p>
  <details>
  <summary><h3>A. Posisi Buku 57 dalam Rumpun Pengujian Material dan Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fokus terapan tiga komponen berulang di industri tanpa mengulang teori investigasi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan keluaran analisis kasus spesifik pada baut, bantalan, dan poros dari prosedur investigasi umum.</p>
  <h4>Poin bahasan</h4>
  <p>Karakter kegagalan mekanis dominan pada sambungan ulir (*fatigue* akibat *preload* rendah), elemen gelinding (*flaking* akibat kontaminasi), dan elemen transmisi torsi (retak lelah *fillet*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar masalah fisik (*physical root cause*) versus akar masalah sistemik (*latent root cause*); mode kegagalan dominan menurut ASM Handbook Vol. 11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur orientasi kasus: (1) identifikasi komponen dan kelas beban; (2) petakan jejak makroskopis awal; (3) pilih standar klasifikasi (ISO 898-1, ISO 15243, atau Shigley/ASM); (4) pisahkan gejala sekunder dari titik inisiasi primer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baut M20 kelas 10.9 yang patah pada flens turbin dapat menghasilkan pecahan lanjutan pada cincin bantalan akibat getaran; analisis Buku 57 memulai dari identifikasi *beach marks* pada akar ulir pertama sebelum menilai kerusakan sekunder. Latihan: Klasifikasikan mana kerusakan primer dan sekunder pada kasus poros macet lalu bantalan pecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang delapan tahap investigasi lapangan-ke-laboratorium milik Buku 56 maupun prosedur planimetri butir ASTM E112 milik Buku 58.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan metodologi Buku 56 ke penerapan nyata pada tiga komponen inti industri. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis kerusakan sekunder yang paling mencolok dan mengabaikan komponen kecil yang menjadi pemicu awal kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Tiga Komponen Kritis dan Beban Layanan Utamanya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil tegangan kerja antara sambungan baut, kontak Hertz bantalan, dan poros putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun peta lokasi kritis inisiasi retak pada baut, bantalan, dan poros.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga titik panas tegangan: akar ulir pertama yang terhubung mur pada baut; zona beban kontak gelinding bawah permukaan pada bantalan; transisi bahu-*fillet* berdiameter mengecil pada poros.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan tarik nominal $\sigma = F/A_s$ (baut); tekanan kontak Hertz maksimum $p_0$ (bantalan); tegangan lentur bolak-balik $\sigma_a = M c / I$ dan torsi $\tau = T c / J$ (poros).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) gambarkan diagram benda bebas singkat; (2) hitung tegangan nominal di penampang kritis; (3) tandai lokasi perubahan geometri atau kontak paling tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk baut M12×1,75 kelas 10.9 dengan luas tegangan tarik $A_s = 84{,}3\text{ mm}^2$ dan beban tarik aksial $F = 42{,}15\text{ kN}$, tegangan nominal di ulir $\sigma = 42150 / 84{,}3 = 500\text{ MPa}$. Latihan: Hitung tegangan nominal pada baut M20 ($A_s = 245\text{ mm}^2$) yang memikul beban aksial $98\text{ kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan elemen hingga (FEA) 3D rinci yang masuk ranah Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan geometri beban untuk Bab 2–12. Sumber: Budynas & Nisbett (2020), Ch. 8 & Ch. 11; ISO 898-1 (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tegangan baut menggunakan diameter nominal $d=12\text{ mm}$ ($113{,}1\text{ mm}^2$) alih-alih luas tegangan tarik ulir $A_s=84{,}3\text{ mm}^2$.</p>
  </details>
  <details>
  <summary><h3>C. Skala Kerusakan dan Prioritas Pelestarian Bukti Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menekankan aturan pelestarian permukaan patahan sebelum pembongkaran dan pembersihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang urutan dokumentasi cepat untuk baut patah, cincin bantalan terkelupas, dan poros retak.</p>
  <h4>Poin bahasan</h4>
  <p>Foto sebelum dilepas; pengamanan orientasi posisi putar/jam (*clock position*); larangan menyatukan dua permukaan patahan logam; penyimpanan dalam desikator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi jam (*clocking*): referensi sudut `0–360°` terhadap arah beban radial maksimum atau sumbu flens.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) foto konteks mesin utuh; (2) tandai orientasi atas/depan dengan spidol tahan minyak; (3) cuci hanya dengan pelarut non-korosif bila perlu; (4) simpan terpisah dengan bantalan bebas asam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cincin luar bantalan yang ditandai posisi beban pukul 6 membantu membuktikan apakah *flaking* terkonsentrasi di zona beban atau merata 360° akibat *overload* pemasangan. Latihan: Tentukan tiga informasi posisi wajib sebelum mencabut baut M20 patah dari flens kompresor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan protokol rantai bukti (*chain of custody*) hukum pada Buku 56.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin data visual makroskopis yang akurat bagi Bab 3, Bab 6, dan Bab 9. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyikat permukaan patahan baja dengan sikat kawat baja sehingga menghapus *striation* dan *beach marks* penting.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Tanda Awal Kegagalan dari Data Operasi dan Riwayat Rawat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tren getaran, suhu, suara, dan kebocoran oli dengan progres tiga mode kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengorelasikan satu anomali operasi dengan hipotesis kerusakan baut, bantalan, atau poros.</p>
  <h4>Poin bahasan</h4>
  <p>Getaran harmonik 1X/2X pada baut fondasi longgar; frekuensi cacat BPFO/BPFI pada *flaking* bantalan; kenaikan bertahap komponen 1X/2X dan pergeseran fasa pada retak poros.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BPFO (*Ball Pass Frequency Outer race*) dan BPFI (*Ball Pass Frequency Inner race*): indikator getaran spesifik lintasan bantalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah korelasi: (1) kumpulkan log `30–90` hari sebelum kejadian; (2) cocokkan lonjakan RMS getaran/suhu dengan waktu perawatan terakhir; (3) bentuk hipotesis awal sebelum inspeksi destruktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika lonjakan suhu bantalan terjadi `48` jam setelah penggantian oli tanpa pembilasan (*flushing*), kontaminasi partikel keras segera naik menjadi hipotesis utama dibanding kelelahan umur panjang. Latihan: Sebutkan perubahan perawatan rutin yang wajib dicurigai ketika seluruh baut kopling putus serentak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan pemrosesan sinyal FFT tingkat lanjut (milik rumpun *Condition Monitoring*).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyaring hipotesis sebelum memasuki uji lab di Bab 4, 7, dan 10. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan catatan penggantian pelumas atau pengencangan ulang torsi terakhir karena dianggap tidak berkaitan dengan patahan logam.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Perbandingan Gejala Cepat Tiga Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel pembanding visual awal antara putus lelah baut, *flaking* bantalan, dan retak *fillet* poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar cek awal 3 komponen untuk memandu inspeksi cepat di lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan lokasi awal retak, bentuk permukaan patahan, penyebab tersering, dan indikator pencegahan kunci.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode *beach marks* (jejak hentian retak lelah), *spalling/flaking* (pelepasan serpihan logam kontak), *ratchet marks* (tanda banyak titik inisiasi di permukaan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur saring: cocokkan 3 ciri makroskopis temuan lapangan terhadap baris matriks untuk menetapkan jalur pengujian lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kehadiran *ratchet marks* melingkar sepanjang *fillet* poros menandakan banyak titik inisiasi akibat konsentrasi tegangan $K_t$ tinggi dan beban lentur putar, berbeda dari baut yang umumnya memiliki satu atau dua sisi inisiasi di akar ulir. Latihan: Bandingkan ciri permukaan *flaking* kontaminasi terhadap korosi listrik (*fluting*).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail analisis kegagalan roda gigi atau pegas (kasus pegas dibahas pada Buku 35).</p>
  <h4>Keterkaitan</h4>
  <p>Peta navigasi menuju Bab 2–12. Sumber: ASM Handbook Vol. 11 (2021); ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu komponen mengalami 'cacat material pabrik' hanya karena terlihat patahan mengilap tanpa memeriksa geometri dan kondisi operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Studi Kasus 1 (Baut Utama): Mekanika Preload dan Kegagalan Lelah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif mengapa kekurangan gaya pengencangan awal (preload) memperbesar amplitudo tegangan dinamis pada baut hingga memicu kegagalan lelah.</p>
  <details>
  <summary><h3>A. Kronologi Kasus Baut Utama Flens Mesin yang Putus Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skenario rekayasa nyata baut M12 kelas 10.9 yang patah pada flens penutup bertekanan siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi kronologi gejala dan data operasional inti dari kasus baut utama putus.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi sambungan (`M12×1,75`, kelas `10.9` sesuai ISO 898-1), beban luar siklik berdenyut, riwayat pengencangan ulang memakai kunci torsi tak terkalibrasi, dan lokasi patah pada akar ulir pertama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas `10.9`: kekuatan tarik minimum $R_{m,\min} = 1040\text{ MPa}$, *proof stress* $S_p = 830\text{ MPa}$, luas tegangan tarik $A_s = 84{,}3\text{ mm}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rekonstruksi: (1) catat dimensi dan tanda kepala baut (`10.9` + kode pabrik); (2) hitung gaya *proof load* $F_p = S_p A_s$; (3) bandingkan torsi perakitan tercatat terhadap target desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk baut M12×1,75 kelas 10.9, gaya *proof load* $F_p = 830 \times 84{,}3 = 69969\text{ N} \approx 70{,}0\text{ kN}$ dan gaya putus minimum $F_{m,\min} = 1040 \times 84{,}3 = 87672\text{ N} \approx 87{,}7\text{ kN}$. Latihan: Hitung $F_p$ dan $F_{m,\min}$ untuk baut M20 kelas 10.9 ($A_s = 245\text{ mm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang ulang jumlah baut atau ketebalan pelat flens.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data dasar perhitungan Bab 2B–2E dan forensik Bab 3. Sumber: ISO 898-1 (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap baut kelas 10.9 memiliki kekuatan tarik nominal tepat 1000 MPa untuk uji penerimaan, padahal syarat minimum ISO 898-1 adalah 1040 MPa.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Kekakuan Sambungan (C) dan Berbagi Beban Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana kekakuan baut ($k_b$) dan kekakuan jepitan ($k_m$) menentukan porsi beban luar yang dirasakan baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung faktor kekakuan sambungan $C$ dan kenaikan tegangan tarik baut akibat beban luar.</p>
  <h4>Poin bahasan</h4>
  <p>Model pegas paralel baut-flens; arti praktis bahwa sambungan jepit yang kaku ($C$ kecil) melindungi baut dari fluktuasi beban siklik selama flens tidak terpisah (*joint separation*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor kekakuan sambungan: $C = \frac{k_b}{k_b + k_m}$; beban total baut $F_b = C P + F_i$ selama $F_m > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) peroleh $k_b$ dan $k_m$; (2) hitung $C$; (3) periksa apakah gaya jepit sisa $F_m = F_i - (1-C)P$ tetap positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila $k_b = 400\text{ MN/m}$ dan $k_m = 1600\text{ MN/m}$, maka $C = 400/(400+1600) = 0{,}20$. Saat beban luar berosilasi dari $0$ ke $P = 30\text{ kN}$, baut hanya memikul tambahan $C P = 0{,}20 \times 30 = 6{,}0\text{ kN}$ selama flens tetap rapat. Latihan: Hitung $C$ dan tambahan beban baut bila $k_m$ turun menjadi $800\text{ MN/m}$ akibat paking lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus integrasi kerucut Rotscher secara mendalam (milik Perancangan Mekanikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa *preload* cukup penting pada Bab 2C. Sumber: Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh beban kerja $P$ langsung ditambahkan ke gaya *preload* $F_i$, padahal selama flens tidak terbuka hanya fraksi $C P$ yang masuk ke baut.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Mengapa Preload Kurang Memicu Patah Lelah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara numerik lonjakan tegangan amplitudo ($\sigma_a$) saat gaya jepit flens habis dan terjadi separasi sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung ambang beban pemisahan flens (*joint separation*) dan membandingkan amplitudo tegangan pada baut kencang vs kendor.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi flens rapat ($F_i$ tinggi, $\sigma_a$ kecil) dibandingkan kondisi *preload* rendah ($F_i$ di bawah $(1-C)P$, flens membuka, baut memikul 100% beban luar $P$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban pemisahan: $P_0 = \frac{F_i}{1 - C}$. Amplitudo tegangan: $\sigma_a = \frac{F_{\max}-F_{\min}}{2 A_s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) hitung $P_0$; (2) bandingkan dengan beban puncak $P$; (3) jika $P > P_0$, hitung $F_{\max} = P$ dan $F_{\min} = F_i$, lalu hitung $\sigma_a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $C=0{,}20$ dan $P=30\text{ kN}$ siklik ($0\text{–}30\text{ kN}$), jika baut M12 10.9 ($A_s = 84{,}3\text{ mm}^2$) di-*preload* benar ke $F_i = 50\text{ kN}$ ($P_0 = 62{,}5\text{ kN} > 30\text{ kN}$), $\Delta F_b = 6{,}0\text{ kN}$ dan $\sigma_a = 35{,}6\text{ MPa}$ (aman). Jika *preload* merosot ke $F_i = 15\text{ kN}$ ($P_0 = 18{,}75\text{ kN} < 30\text{ kN}$), flens terbuka sehingga baut memikul $15\text{–}30\text{ kN}$ dan $\sigma_a$ melonjak ke $89{,}0\text{ MPa}$ (naik `2,5×`, bahkan lebih tinggi bila kendur total hingga `0–30 kN` yaitu $177{,}9\text{ MPa}$!). Latihan: Hitung $P_0$ bila $F_i = 40\text{ kN}$ dan $C = 0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek kelonggaran getaran melintang (Junker test) yang dirangkum terpisah di Bab 2E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti bukti rekayasa untuk kasus baut utama Bab 3–4. Sumber: Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menurunkan torsi perakitan akan membuat baut 'lebih awet karena bebannya lebih ringan', padahal justru membuat sambungan membuka dan melipatgandakan tegangan bolak-balik.</p>
  </details>
  <details>
  <summary><h3>D. Hamburan Torsi–Gaya Jepit (Faktor K) dan Gesekan Ulir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa torsi yang terlihat 'sesuai spesifikasi' tetap bisa menghasilkan *preload* rendah akibat gesekan kering atau karat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung gaya jepit aktual saat koefisien gesekan ulir dan permukaan bawah kepala baut berubah.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus pendekatan $T = K F_i d$; rentang $K \approx 0{,}20$ (baut kering/kotor), $K \approx 0{,}15$ (berpelumas ringan), hingga $K \approx 0{,}30$ (berkarat atau rusak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan torsi–*preload*: $F_i = \frac{T}{K d}$, dengan $T$ (N·m), $d$ diameter nominal (m), dan $K$ koefisien torsi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) hitung torsi rencana berdasarkan $K$ pelumas desain; (2) evaluasi deviasi $F_i$ bila teknisi memasang baut dalam kondisi kering/berkarat pada angka torsi yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baut M12 ($d=0{,}012\text{ m}$) ditargetkan $F_i = 50\text{ kN}$ dengan pelumas ($K=0{,}15$), sehingga $T = 0{,}15 \times 50000 \times 0{,}012 = 90\text{ N}\cdot\text{m}$. Jika di lapangan baut dipasang kering dan agak berkarat ($K=0{,}28$) dengan torsi yang sama `90 N·m`, maka $F_i$ jatuh menjadi $90 / (0{,}28 \times 0{,}012) = 26{,}8\text{ kN}$ (hilang `46,4%` gaya jepit!). Latihan: Hitung $F_i$ aktual bila baut M20 ditorsi `350 N·m` dengan $K=0{,}22$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas standar alat pengencang hidrolik otomatis secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan karat di ulir (Bab 3) dengan penyebab *preload* kurang (Bab 2C). Sumber: Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu angka torsi tetap untuk baut kering maupun baut yang diolesi pelumas MoS$_2$ tanpa mengoreksi faktor $K$.</p>
  </details>
  <details>
  <summary><h3>E. Kelonggaran Sendiri (Self-Loosening) dan Penurunan Preload Waktu Layan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme hilangnya *preload* tambahan akibat relaksasi permukaan (*embedding*) dan beban geser melintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi tiga mekanisme penyusutan *preload* setelah baut selesai dipasang.</p>
  <h4>Poin bahasan</h4>
  <p>Penanaman kekasaran mikro (*embedding/settling*), mulur paking lunak, dan geser melintang siklik (*transverse slip*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan gaya jepit akibat *embedding*: sebanding dengan kekakuan gabungan $k_{eq} = \frac{k_b k_m}{k_b + k_m}$ dikalikan total penanaman $\Delta\delta_{emb}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit perakitan: (1) periksa kekasaran bidang kontak; (2) cek apakah baut melewati banyak lapisan pelat/ring tipis; (3) tentukan kebutuhan *retorque* atau metode sudut putar (*torque-angle*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baut pendek ber-kekakuan ekivalen $k_{eq} = 320\text{ MN/m}$, penanaman permukaan sebesar $\Delta\delta_{emb} = 0{,}025\text{ mm}$ ($25\,\mu\text{m}$) langsung menghilangkan gaya jepit sebesar $320 \times 10^6 \times 25 \times 10^{-6} = 8000\text{ N}$ (`8,0 kN`). Latihan: Mengapa baut dengan rasio panjang jepit terhadap diameter ($L/d$) sangat kecil lebih cepat kehilangan *preload* akibat *embedding*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mekanisme pengunci ulir baru (seperti Nord-Lock atau perekat anaerobik secara detail).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rantai sebab-akibat kasus baut menuju pemeriksaan fisik di Bab 3. Sumber: Budynas & Nisbett (2020), Ch. 8; ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengecatan tebal pada permukaan flens di bawah kepala baut hanya masalah estetika, padahal lapisan cat yang tertekan akan melumer dan menghilangkan *preload*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Studi Kasus 1 (Baut Utama): Pemeriksaan Fisik dan Bukti Fraktografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca membaca jejak visual dan mikroskopis pada baut patah untuk membedakan patah lelah lentur/aksial akibat preload kurang dari patah tarik statis berlebih.</p>
  <details>
  <summary><h3>A. Pemeriksaan Makroskopis Permukaan Patahan Baut</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pembagian zona pertumbuhan retak lelah (*fatigue zone*) terhadap zona patah akhir (*fast fracture*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan proporsi luas zona lelah terhadap besar tegangan nominal yang dialami baut.</p>
  <h4>Poin bahasan</h4>
  <p>Lokasi patah tersering (akar ulir pertama yang menumpu mur ~65% kasus); pola *beach marks* melengkung dari satu atau beberapa sisi; ukuran zona patah akhir yang lebar (beban nominal tinggi) vs sempit (beban nominal rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas patahan akhir terhadap luas total ($A_f / A_s$) mengindikasikan tingkat tegangan puncak relatif sebelum patah total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) potret tegak lurus dengan pencahayaan miring rendah; (2) gambar batas transisi zona halus (lelah) ke zona kasar (patah akhir); (3) tandai titik pusat asal lengkungan *beach marks*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baut M12 yang mengalami *preload* sangat rendah sehingga membuka lebar, zona lelah halus menutupi sekitar `70%` penampang melintang dan zona patah ulet akhir hanya `30%`, menandakan beban siklik nominal rendah–sedang yang berlangsung lama. Latihan: Apa arti patahan lelah yang memiliki dua zona halus berhadapan di kedua sisi tepi baut?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencitraan EBSD atau pemodelan propagasi retak elemen batas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 2 dengan bukti material nyata sebelum verifikasi lab Bab 4. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan baut 'getas' karena melihat permukaan halus rata pada zona lelah tanpa memeriksa adanya peregangan atau *shear lip* di zona patah akhir.</p>
  </details>
  <details>
  <summary><h3>B. Lokasi Patah Baut: Akar Ulir Pertama, Run-Out, dan Bawah Kepala</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan lokasi patah baut untuk mempersempit penyebab dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan lokasi patah baut sebagai petunjuk langsung penyebab akar masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi tegangan ulir (sekitar sepertiga beban total ditanggung oleh ulir pertama yang bersentuhan dengan mur); retak bawah kepala akibat *fillet* tajam atau *hydrogen embrittlement*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konsentrasi tegangan ulir ($K_{tf}$ sekitar `3,0–3,8` untuk ulir metrik standar ISO yang dirol/dibubut).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis lokasi: (1) ukur jarak patahan dari muka mur atau bawah kepala; (2) cocokkan dengan peta distribusi beban; (3) periksa *radius* bawah kepala dan *thread run-out*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baut yang patah tepat pada ulir pertama di dalam mur mengarah ke kelelahan aksial/lentur normal akibat beban dinamis tinggi atau *preload* rendah; sebaliknya baut yang patah di tengah batang polos mengarah ke cacat lokal atau benturan geser. Latihan: Mengapa baut berulir yang dibentuk dengan *thread rolling* setelah perlakuan panas memiliki umur lelah lebih tinggi dibanding ulir yang dibubut?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain geometris ulir khusus dirgantara (seperti MJ thread).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi petunjuk kunci saat memeriksa baut patah pada kasus Bab 3C–3E. Sumber: Budynas & Nisbett (2020), Ch. 8; ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara ulir rol (*rolled*) dan ulir bubut (*cut*) saat menyelidiki umur lelah baut kelas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Tanda Beban Lentur Sekunder (Flens Tidak Sejajar) pada Baut</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bukti ketidaksejajaran muka flens atau ring yang menambah tegangan lentur pada baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendeteksi apakah kegagalan baut diperparah oleh ketidaksejajaran permukaan tumpu.</p>
  <h4>Poin bahasan</h4>
  <p>Pola lelah asimetris dari satu sisi; jejak kontak mengilap hanya pada sebagian busur di bawah kepala baut atau mur (*witness marks*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksejajaran sudut $\theta$ (derajat) yang membangkitkan tegangan lentur tambahan pada batang baut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah periksa: (1) periksa keausan/goresan melingkar di bawah kepala baut; (2) ukur kerataan dan kesejajaran muka flens; (3) cek adanya *ratchet marks* hanya di satu kuadran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jejak tumpu bawah kepala baut hanya tampak pada busur `120°`, maka muka tumpu tidak tegak lurus terhadap sumbu lubang sehingga baut melengkung setiap kali dikencangkan dan menerima beban siklik. Latihan: Sebutkan dua tindakan korektif lapangan jika ditemukan ketidaksejajaran flens sebesar `2°`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan simulasi kontak elastoplastis flens penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menambahkan faktor lentur ke temuan *preload* kurang dari Bab 2. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengencangkan baut lebih kuat untuk 'menarik rapat' flens yang bengkok, padahal tindakan itu justru langsung melampaui tegangan luluh akibat lentur.</p>
  </details>
  <details>
  <summary><h3>D. Bukti Fraktografi SEM: Striation Lelah vs Dimple Ulet vs Belahan Getas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga fitur mikroskopis penentu mekanisme patahan pada baut baja paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menginterpretasi fitur SEM standar untuk memvalidasi kesimpulan makroskopis.</p>
  <h4>Poin bahasan</h4>
  <p>*Fatigue striations* (garis sejajar kemajuan retak per siklus) pada zona halus; *dimples* (cekungan ulet) pada zona patah akhir; *cleavage* atau *intergranular facets* jika terdapat cacat getas/hidrogen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan *striation* ($da/dN$ mikrometer/siklus) meningkat seiring melebarnya panjang retak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) periksa titik inisiasi pada perbesaran tinggi; (2) telusuri jalur perambatan untuk mencari *striations*; (3) periksa batas transisi menuju patah akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baut M12 kelas 10.9, temuan *striations* halus sejauh `4 mm` dari akar ulir pertama diikuti area *dimple* ulet di `30%` penampang sisa membuktikan patah lelah progresif pada material yang sebenarnya cukup ulet. Latihan: Bagaimana perbedaan penampakan SEM jika baut kelas `12.9` mengalami penggetasan hidrogen akibat pelapisan seng?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan panduan operasional kalibrasi SEM (cakupan laboratorium karakterisasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan verifikasi mutu material di Bab 4. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bagian baut yang tampak berpasir kasar pada mata telanjang pasti mengalami patah getas tanpa memeriksa ada tidaknya *dimples* di SEM.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan Baut Palsu/Salah Kelas dari Kegagalan Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun uji cepat kekerasan dan pemeriksaan kimia agar kasus tidak salah menyalahkan prosedur pengencangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan apakah material baut sesuai standar ISO 898-1 sebelum menyalahkan teknisi perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kekerasan inti penampang baut (`HV` / `HRC`); perbandingan nilai kekerasan terhadap rentang standar ISO 898-1 (kelas `8.8`: `250–320 HV`; kelas `10.9`: `320–380 HV`; kelas `12.9`: `385–435 HV`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas kekerasan mencegah martensit kurang temper yang getas; batas bawah menjamin kekuatan tarik minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) potong melintang di area ulir sehat/batang; (2) uji kekerasan di inti dan dekat permukaan; (3) periksa adanya dekarburisasi ulir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sebuah baut berstempel `10.9` ternyata hanya memiliki kekerasan `245 HV` (~`800 MPa`), maka baut tersebut gagal memenuhi spesifikasi material ISO 898-1 (`320–380 HV`) dan wajib diselidiki rantai pasoknya. Latihan: Apa bahaya jika sebuah baut kelas `10.9` terukur memiliki kekerasan `420 HV`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan metode spektrometri OES atau pengujian dampak Charpy penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fase investigasi kasus baut sebelum menetapkan tindakan perbaikan di Bab 4. Sumber: ISO 898-1 (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa kekerasan hanya di permukaan ulir luar saja, sehingga tidak mendeteksi kesalahan perlakuan panas atau dekarburisasi permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Studi Kasus 1 (Baut Utama): Diagnosis Akar Masalah dan Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup studi kasus baut utama dengan menyintesis seluruh bukti ke diagram pohon sebab-akibat, lalu menetapkan keputusan perbaikan terukur di empat dimensi: desain, material, proses, dan inspeksi.</p>
  <details>
  <summary><h3>A. Verifikasi Metalografi dan Uji Kekerasan Inti–Permukaan Baut</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa struktur mikro martensit temper dan kedalaman dekarburisasi pada akar ulir baut gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan ada tidaknya dekarburisasi atau cacat *lap* pada akar ulir baut.</p>
  <h4>Poin bahasan</h4>
  <p>Mikrostruktur normal baut 10.9 (martensit temper seragam); cacat *decarburization* (lapisan ferit lunak tipis di akar ulir); cacat lipatan *thread rolling lap*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar karbon permukaan dibandingkan inti menentukan kekerasan efektif tepat di lokasi tegangan puncak akar ulir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) buat penampang memanjang sejajar sumbu ulir; (2) etsa dengan Nital 2%; (3) ukur profil kekerasan mikro (*microhardness*) dari kedalaman `0,05 mm` hingga inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila kekerasan di kedalaman `0,05 mm` akar ulir hanya `240 HV` sementara inti `345 HV`, dekarburisasi menurunkan ketahanan lelah lokal secara drastis meskipun sertifikat batang baja asli terlihat normal. Latihan: Jelaskan mengapa cacat *lap* yang sejajar dengan sisi tarik akar ulir jauh lebih berbahaya daripada lipatan dangkal di puncak ulir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan teknik metalografi kuantitatif ASTM E112/E45 (milik Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi standar ISO 898-1 dari Bab 3E. Sumber: ISO 898-1 (2013); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan profil mikro-kekerasan di *akar* ulir dan hanya mengambil data kekerasan dari tengah batang.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Pohon Akar Masalah (5-Why / FTA Ringkas) Kasus Baut</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan bukti beban, gesekan, fraktografi, dan uji material ke satu kesimpulan berbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun rantai 5-Why berbasis data fisik untuk kasus baut flens patah.</p>
  <h4>Poin bahasan</h4>
  <p>Memisahkan penyebab langsung (*preload* kurang memicu pembukaan flens dan lelah ulir) dari penyebab mendasar (pemasangan kering + kunci torsi tak terkalibrasi + tidak ada verifikasi *torque-angle*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti pendukung wajib: tiap cabang `Why` harus didukung minimal satu bukti terukur (angka, foto, atau laporan uji).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sintesis: (1) tulis kejadian puncak; (2) bangun cabang penyebab mekanis, material, dan perakitan; (3) coret cabang yang terbantahkan oleh data lab; (4) kunci akar masalah utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hipotesis 'baut palsu' dicoret setelah uji kekerasan menunjukkan `348 HV` (sesuai 10.9); cabang '*preload* rendah akibat $K$ tinggi dan flens terbuka' dipertahankan karena didukung karat ulir + zona lelah `70%` + kalkulasi $P_0 < P$. Latihan: Tambahkan satu cabang pemeriksaan bila ditemukan ring pegas (*spring washer*) terpasang di bawah kepala baut kelas 10.9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik FTA probabilistik skala pabrik secara penuh (milik Buku 56).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan solusi terarah di Bab 4C–4E. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kesimpulan dangkal 'baut kurang kencang' tanpa mencari alasan mengapa gaya jepitnya hilang (gesekan $K$, kalibrasi, atau *embedding*).</p>
  </details>
  <details>
  <summary><h3>C. Keputusan Perbaikan: Desain, Material, dan Pelapisan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah cukup memperbaiki prosedur perakitan atau perlu menaikkan kelas/pelapisan baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih paket perbaikan proporsional tanpa terjebak *over-engineering* berisiko.</p>
  <h4>Poin bahasan</h4>
  <p>Pilihan menaikkan diameter/kelas vs menjaga kelas `10.9` namun memperbaiki kontrol *preload*; risiko pindah ke kelas `12.9` (lebih rentan terhadap penggetasan hidrogen dan sensitif takik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kekuatan terhadap kerentanan: menaikkan kekuatan tarik di atas `1200 MPa` memperbesar sensitivitas cacat permukaan dan korosi tegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) cek apakah baut `10.9` dengan *preload* benar ($70\text{–}75\%$ $F_p$) sudah memberi faktor aman cukup; (2) perbaiki *fillet* dan kualitas ulir; (3) hindari *electroplating* seng tanpa *baking*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan memperbaiki pelumasan ($K=0{,}15$) sehingga $F_i$ pulih ke `50 kN`, baut M12 10.9 yang sama mengalami penurunan $\sigma_a$ dari `89,0 MPa` menjadi `35,6 MPa` tanpa biaya ganti ukuran flens atau risiko getas kelas `12.9`. Latihan: Kapan peningkatan ukuran dari M12 ke M16 lebih tepat dibanding naik kelas dari `10.9` ke `12.9`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ulang dimensi penuh sambungan flens baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup dimensi keputusan desain/material kasus baut. Sumber: ISO 898-1 (2013); Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti semua baut patah dengan kelas tertinggi (`12.9`) tanpa memperbaiki prosedur pengencangan dan kontrol karat.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Perbaikan: Proses Pengencangan dan Inspeksi Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kontrol pengencangan berbasis bukti untuk menjamin *preload* aktual berada di jendela aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara metode torsi terkontrol, *torque-angle*, dan pengukuran perpanjangan ultrasonik.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan metode *torque-angle* dalam meminimalkan pengaruh hamburan gesekan $K$; penandaan garis cat saksi (*torque stripe*) sebagai inspeksi visual cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran gaya jepit tipikal: torsi biasa `±25–30%`, *torque-angle* `±10–15%`, ultrasonik/tensioner langsung `±5–10%`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standar: (1) bersihkan dan lumasi ulir/muka tumpu dengan jenis pelumas seragam; (2) terapkan *snug torque* lalu putaran sudut terukur; (3) kalibrasi alat torsi berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti kunci torsi kering (`±30%`) ke prosedur pelumasan standar + *torque-angle* (`±12%`) mempersempit batas bawah *preload* baut M12 target `50 kN` dari `35 kN` naik menjadi `44 kN`, menjaga flens jauh di atas ambang pemisahan. Latihan: Mengapa pemberian tanda cat lurus (*torque stripe*) hanya mendeteksi putaran relatif mur dan bukan hilangnya *preload* akibat *embedding*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis SOP perawatan pabrik penuh (ranah Manajemen Perawatan/RCM).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi kasus baut ke pelajaran pencegahan terpadu di Bab 11–12. Sumber: Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan ulang baut bekas yang sudah pernah mengalami deformasi plastis/retak mikro tanpa mengganti unit baru.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kartu Kasus Baut Utama dan Daftar Cek Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh alur kasus baut ke satu kartu referensi teknis siap pakai untuk tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun ringkasan 1 halaman kasus kegagalan baut lengkap dengan batas keberlakuan.</p>
  <h4>Poin bahasan</h4>
  <p>Format kartu kasus: identitas komponen, data beban, temuan makro/SEM, verifikasi ISO 898-1, akar masalah utama, dan 4 kolom kontrol (desain, material, proses, inspeksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan tambahan; fokus pada ketertelusuran data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengarsipan: simpan foto orientasi awal bersama nilai torsi kalibrasi dan sertifikat uji lot baut sebagai basis pembandingan jika muncul kasus serupa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu kasus mencantumkan spesifikasi baku: `M12×1,75 kelas 10.9 (ISO 898-1), pelumas MoS2 K=0,15, target Fi=50 kN (~71% proof load), larangan pemakaian ulang baut patah tetangga`. Latihan: Lengkapi satu baris kartu kasus bila baut yang putus terletak di lingkungan pesisir lembap.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Studi Kasus 1 (Baut Utama) dan siap beralih ke Studi Kasus 2 (Bantalan Gelinding).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat kartu kasus bagi Bab 7 (bantalan) dan Bab 10 (poros). Sumber: ISO 898-1 (2013); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti hanya satu baut yang putus sementara baut tetangganya yang juga sudah terbebani lelah ekstrem dibiarkan tetap terpasang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Studi Kasus 2 (Bantalan Terkelupas): Klasifikasi ISO 15243 dan Kontaminasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai studi kasus kedua tentang bantalan gelinding yang mengalami pengelupasan permukaan (flaking/spalling) akibat kontaminasi partikel keras, dipetakan menurut standar resmi ISO 15243:2017.</p>
  <details>
  <summary><h3>A. Kronologi Kasus Bantalan Terkelupas pada Gearbox Industri</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skenario nyata bantalan bola/rol silinder yang bising dan terkelupas jauh sebelum umur desain $L_{10}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan data operasi kasus bantalan terkelupas terhadap umur pakai katalog.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter operasi (beban ekuivalen dinamis $P$, kapasitas beban dinamis $C$, putaran $n$ rpm); penghentian dini pada beberapa ribu jam jauh di bawah umur $L_{10h}$ teoretis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan umur lelah dasar ISO 281: $L_{10} = (C/P)^p$ (juta putaran), dengan $p=3$ (bola) dan $p=10/3$ (rol); $L_{10h} = \frac{10^6 L_{10}}{60 n}$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal: (1) hitung $L_{10h}$ ideal; (2) bandingkan dengan jam operasi aktual saat gagal; (3) jika rasio gagal jauh di bawah 10%, prioritaskan investigasi kontaminasi, salah pasang, atau kegagalan pelumas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bantalan bola dengan $C = 30\text{ kN}$, $P = 6\text{ kN}$, dan $n = 1500\text{ rpm}$, maka $L_{10} = (30/6)^3 = 125$ juta putaran dan $L_{10h} = 10^6 \times 125 / (60 \times 1500) = 1389\text{ jam}$. Bila bantalan rusak di `280 jam` (`~20%` dari $L_{10h}$), indikasi kuat adanya mekanisme percepatan kerusakan seperti kontaminasi. Latihan: Hitung $L_{10h}$ bila $P$ naik menjadi $7{,}5\text{ kN}$ pada putaran yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktor modifikasi umur $a_{ISO}$ terperinci untuk desain pabrik bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menetapkan patokan umur teoritis sebelum menganalisis bukti kontaminasi Bab 5B–5E. Sumber: ISO 15243 (2017); Budynas & Nisbett (2020), Ch. 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap umur $L_{10}$ adalah jaminan mutlak bahwa 100% bantalan tidak akan rusak sebelum jam tersebut, padahal itu adalah batas keandalan `90%` (10% secara statistik boleh gagal).</p>
  </details>
  <details>
  <summary><h3>B. Enam Mode Kegagalan Utama Menurut ISO 15243:2017</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan taksonomi resmi kerusakan bantalan gelinding agar tim tidak salah melabeli istilah *flaking*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengklasifikasikan gejala bantalan ke dalam enam kategori resmi ISO 15243:2017.</p>
  <h4>Poin bahasan</h4>
  <p>Enam kategori: (1) *Rolling contact fatigue* (RCF — *subsurface* dan *surface-initiated*), (2) *Wear*, (3) *Corrosion*, (4) *Electrical erosion*, (5) *Plastic deformation*, (6) *Fracture and cracking*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah baku: *flaking/spalling* adalah pelepasan serpihan logam dari lintasan akibat RCF; *denting/indentation* akibat kontaminasi masuk kategori deformasi plastis yang memicu *surface-initiated fatigue*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi: (1) amati ciri visual paling awal; (2) cocokkan dengan pohon istilah ISO 15243:2017; (3) pisahkan mode pemicu (misal *indentation*) dari mode akibat (*spalling*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bantalan dengan kawah-kawah kecil bertanda tepi mengilap (*raised shoulder*) lalu diikuti pengelupasan lokal diklasifikasikan sebagai *surface-initiated fatigue* yang dipicu oleh *indentation from solid contaminants* (deformasi plastis partikel padat). Latihan: Bedakan istilah *adhesive wear/smearing* terhadap *abrasive wear* menurut ISO 15243.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menampilkan katalog foto penuh seluruh submode ISO 15243.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa resmi diagnosis sepanjang Bab 5–7. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap kerusakan lintasan bantalan yang kasar sebagai 'aus biasa', sehingga menutupi akar masalah kontaminasi atau arus listrik.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Kontaminasi Partikel Keras Memicu Flaking Prematur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rantai peristiwa dari masuknya partikel pasir/geram ke celah pelumas hingga lepasnya serpihan baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menguraikan tahap pembentukan *dent*, penumpukan tegangan lokal tepi *dent*, retak permukaan, dan pengelupasan.</p>
  <h4>Poin bahasan</h4>
  <p>Partikel padat keras (`> ketebalan film oli h`) terjepit di antara elemen gelinding dan lintasan; membentuk cekungan (*dent*) dengan bibir menonjol; bibir tersebut memecah film pelumas lokal dan memicu retak lelah permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio viskositas $\kappa = \nu / \nu_1$ dan ketebalan film oli elastohidrodinamik (EHL, khas `0,1–1,0 µm`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahapan fisik: (1) partikel keras masuk lewat *seal* rusak/oli kotor; (2) tergilas membentuk *dent* + *raised edges*; (3) kontak berulang memicu *micro-cracks* sudut dangkal; (4) pelumas bertekanan mendorong retak terbuka hingga *flaking*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partikel serbuk silika (kuarsa, kekerasan ~`1000 HV`) berukuran `15 µm` jauh lebih tebal daripada film oli EHL `0,5 µm` dan lebih keras dari baja bantalan AISI 52100 (~`750 HV` / `62 HRC`), sehingga meninggalkan *dent* permanen yang memperpendek umur RCF hingga 10 kali lipat. Latihan: Mengapa partikel logam lunak (seperti serpihan kuningan tipis) kadang membentuk *dent* lebar yang lebih landai dibanding pasir silika?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan pelumasan EHL Dowson–Higginson penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran partikel oli dengan bukti mikroskopis di Bab 6. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap saringan oli standar `25 µm` sudah menjamin lintasan bantalan bebas bahaya, padahal partikel `5–15 µm` masih jauh lebih besar dari ketebalan film EHL.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Flaking Bawah Permukaan vs Permukaan (Kontaminasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membedakan RCF umur panjang normal (*subsurface-initiated*) dari *flaking* akibat kontaminasi (*surface-initiated*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi lokasi asal retak dengan membandingkan bukti visual lintasan.</p>
  <h4>Poin bahasan</h4>
  <p>RCF bawah permukaan: kawah dalam berbentuk seragam tanpa *dent* acak di area sehat, sesuai kedalaman tegangan geser maksimum Hertz; RCF akibat kontaminasi: banyak *dent* kecil tersebar + *spall* dangkal berbentuk kipas/ekor komet di hilir *dent*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman tegangan geser maksimum Hertz ($z_0$) di bawah permukaan kontak umumnya berada pada kisaran puluhan hingga ratusan mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah banding: (1) periksa lintasan yang belum terkelupas; (2) jika penuh *dent* mengilap berbingkai halus, bukti kuat mengarah ke kontaminasi; (3) periksa potongan penampang melintang untuk melihat sudut asal retak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penemuan puluhan *dent* berdiameter `50–150 µm` pada lintasan sehat di sekitar kawah *flaking* langsung mematahkan klaim 'bantalan cacat pabrik' dan membuktikan kontaminasi partikel dari lingkungan/pelumas. Latihan: Di sisi mana dari sebuah *dent* retak *flaking* biasanya mulai memanjang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan tegangan von Mises bawah permukaan berbasis numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengawal keakuratan interpretasi fraktografi pada Bab 6. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan mutu baja bantalan setiap kali melihat kawah pengelupasan di lintasan tanpa mengecek keberadaan *dent* pada sisi yang belum rusak.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Pola Zona Beban pada Cincin Dalam dan Luar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pola jejak lintasan mengilap (*load zone*) untuk memverifikasi kondisi pemasangan dan arah beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan jejak zona beban normal, *misalignment*, dan *preload* berlebih.</p>
  <h4>Poin bahasan</h4>
  <p>Cincin dalam berputar (jejak 360° penuh) vs cincin luar diam (jejak busur `<180°` di zona beban radial); pola diagonal tanda poros miring; dua jalur berlawanan tanda beban aksial berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Busur zona beban radial standar pada kelonggaran internal normal umumnya `~120–150°`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) periksa lebar jalur aus di sekeliling `360°` cincin luar dan dalam; (2) gambar sketsa posisi jam kerusakan; (3) periksa apakah jejak terputus atau menyilang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila jejak pada cincin luar diam membentuk dua busur tajam saling berseberangan (`180°`), maka lubang rumah bantalan (*housing bore*) mengalami lonjong/oval sehingga menjepit bantalan dari dua sisi. Latihan: Gambarkan secara naratif pola jejak lintasan bila sebuah bantalan bola radial dipasang miring `1°` pada porosnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan toleransi *housing* penuh ISO 286.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyaring apakah *flaking* diperparah oleh salah pasang sebelum uji lab Bab 6–7. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bagian yang terkelupas parah lalu membuang bagian cincin sehat yang sebenarnya menyimpan peta jejak zona beban.</p>
  </details>
  <details>
  <summary><h3>F. Menilai Sumber Masuknya Kontaminasi di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri seluruh titik rawan masuknya partikel keras ke dalam sistem pelumas dan ruang bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun peta jalur masuk kontaminasi pada gearbox atau motor industri.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pintu masuk utama: (1) *seal* bibir aus atau pemasangan salah, (2) *breather* tanpa filter udara, (3) prosedur isi ulang oli terbuka/kotor, (4) residu geram pembongkaran/pengelasan, (5) serpihan keausan roda gigi internal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode kebersihan oli ISO 4406 (`a/b/c`) menyatakan skala jumlah partikel `≥4 µm`, `≥6 µm`, dan `≥14 µm` per mL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit jalur: (1) ambil sampel oli saat beroperasi; (2) periksa kondisi fisik *seal* dan *breather*; (3) periksa apakah wadah tuang oli bersih dan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila analisis kimia partikel menemukan dominasi silika (`Si`) dan aluminium (`Al`) dari debu luar, jalur *breather* dan *seal* wajib diperiksa terlebih dahulu; bila dominan baja roda gigi berpaduan Cr–Mo, sumbernya adalah keausan internal *gearbox*. Latihan: Sebutkan dua prosedur sederhana yang sering dilupakan saat menyimpan bantalan cadangan baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan sistem filtrasi oli *offline kidney-loop* terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan jenis uji pelumas yang dibahas pada Bab 6–7. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka bungkus bantalan baru dan meletakkannya di meja kerja berdebu sebelum pemasangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Studi Kasus 2 (Bantalan Terkelupas): Inspeksi Visual, Uji Oli, dan Metalografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bukti laboratorium yang memverifikasi kontaminasi partikel keras, mengecek keutuhan kekerasan baja AISI 52100, serta menyingkirkan faktor salah diagnosis lain.</p>
  <details>
  <summary><h3>A. Analisis Debri Pelumas dan Kebersihan Oli (ISO 4406)</h3></summary>
  <p><strong>Catatan:</strong> Membaca hasil uji sampel oli untuk membuktikan tingkat pencemaran dan asal unsur kimia partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan kode ISO 4406 dan rasio keausan unsur ke keputusan diagnosis.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah partikel pada batas `4 µm`, `6 µm`, dan `14 µm`; spektroskopi unsur (Fe, Cr, Si, Al, Cu, H$_2$O ppm); perbandingan terhadap batas kebersihan target bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kenaikan 1 angka kode ISO 4406 berarti jumlah partikel berlipat sekitar **2 kali** per mL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) cocokkan kode aktual terhadap target `15/13/10` atau `16/14/11`; (2) periksa rasio kenaikan Fe/Cr (dari bantalan 52100) terhadap Si (debu luar); (3) periksa kadar air bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode ISO 4406 aktual `22/20/17` dibandingkan target `16/14/11` menunjukkan selisih 6 tingkat, artinya jumlah partikel keras di dalam oli sekitar $2^6 = 64$ kali lipat batas aman! Latihan: Jika laporan lab menunjukkan kadar `Fe` tinggi, `Cr` rendah, dan `Si` tinggi, komponen apa yang paling mungkin sedang menggerus dan dari mana pemicunya?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas prosedur operasional kalibrasi *laser particle counter*.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan data fisik dari hipotesis jalur kontaminasi Bab 5F. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel oli dari dasar lubang kuras (*drain plug*) yang penuh endapan lama sehingga hasilnya tidak mewakili oli sirkulasi aktif.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Mikroskop Optik/SEM pada Dent dan Kawah Spalling</h3></summary>
  <p><strong>Catatan:</strong> Mengamati geometri tepi *dent* serta keberadaan retak mikro dan *beach marks* kecil di dalam kawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan kawah akibat kontaminasi partikel dari kawah *false brinelling* atau erosi listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri *dent* partikel keras: cekungan tak beraturan dengan bibir terangkat mengilap (*bright rim*); retak mikro berbentuk V (*arrowhead spall*) yang mengarah ke arah gelinding.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi sudut kawah: ujung lancip V mengarah berlawanan dengan arah pergerakan elemen gelinding di atas permukaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inspeksi: (1) bersihkan cincin dengan ultrasonik ringan; (2) amati tepi *dent* pada perbesaran `20–100×`; (3) catat keberadaan serpihan tertanam (*embedded particles*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan SEM–EDS pada partikel yang tertanam di dasar *dent* menemukan spektrum kuat `Si` dan `O`, membuktikan pasir silika masuk ke ruang bantalan sebelum pengelupasan terjadi. Latihan: Apa ciri visual yang membedakan kawah *fluting* akibat arus listrik motor listrik terhadap *spalling* kontaminasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan metode kalibrasi EDS kuantitatif standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi temuan analisis oli Bab 6A langsung pada logam bantalan. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggosok lintasan bantalan dengan amplas agar mengilap sebelum difoto, sehingga menghancurkan bukti *dent* mikro dan partikel tertanam.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Kekerasan dan Struktur Mikro Baja Bantalan (52100)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kegagalan tidak disebabkan oleh baja lunak (*under-hardened*), *over-tempering*, atau cacat panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai apakah sampel cincin bantalan memenuhi rentang kekerasan operasi yang disyaratkan.</p>
  <h4>Poin bahasan</h4>
  <p>Kekerasan standar baja AISI 52100 (`60–65 HRC`); struktur martensit temper halus + karbida sferoid terdispersi; pengecekan *white etching layer* atau penurunan kekerasan akibat panas berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kritis: di bawah `58 HRC`, kapasitas beban dinamis $C$ turun tajam sehingga umur RCF merosot secara eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) ukur kekerasan di lokasi sehat jauh dari *spall*; (2) lakukan uji kekerasan mikro melintang ke bawah permukaan; (3) periksa keseragaman distribusi karbida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika cincin bantalan terukur `63 HRC` di seluruh penampang sehat tanpa jejak *over-tempering* lokal, dugaan cacat perlakuan panas pabrik dapat disingkirkan dan fokus tetap pada kontaminasi pelumas. Latihan: Mengapa suhu operasi `240 °C` selama berjam-jam mampu melunakkan bantalan AISI 52100 standar secara permanen?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang resep anil sferoidisasi dan *double tempering* Buku 35.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cek silang material wajib sebelum menulis keputusan perbaikan Bab 7. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kekerasan tepat di samping kawah *spall* yang mungkin sudah mengalami pengerasan ulang atau pelunakan akibat gesekan parah saat gagal.</p>
  </details>
  <details>
  <summary><h3>D. Menyingkirkan Mode Kegagalan Pembanding: Erosi Listrik & Korosi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada gejala arus poros (*stray current*) atau air bebas yang menyamar sebagai *flaking*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan jejak *electrical pitting/fluting* dan karat lembap dari kontaminasi padat.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri *electrical erosion*: permukaan kusam abu-abu kelabu dengan kawah bundar mikro akibat percikan serta garis gelombang teratur (*fluting*); ciri *moisture corrosion*: noda cokelat–hitam jarak antar bola saat mesin diam (*standstill corrosion*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan poros puncak (`>0,5–1,0 V`) cukup untuk menembus film oli EHL tipis dan memicu busur listrik mikro.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah saring: (1) cari pola garis paralel berjarak sama; (2) periksa spasi noda korosi apakah persis sama dengan jarak antar bola/rol; (3) cek riwayat VFD (*variable frequency drive*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila ditemukan garis-garis bergelombang mengilap berjarak seragam pada motor yang dikendalikan inverter VFD tanpa *grounding brush*, penyebab utamanya adalah erosi listrik, bukan debu silika. Latihan: Mengapa bantalan yang disimpan terlalu lama di lantai lembap bergetar dapat rusak meski belum pernah berputar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian instalasi filter *dV/dt* inverter (milik Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah diagnosis dalam matriks keputusan Bab 7. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat bantalan berwarna gelap di dalam motor VFD lalu langsung menuduh 'oli terbakar', padahal itu oksidasi dari percikan arus poros.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Kelonggaran Pemasangan (Fit) dan Bukti Fretting</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah cincin dalam/luar berputar relatif terhadap poros/rumah akibat toleransi longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tanda *fretting corrosion* dan kerusakan *press-fit* sebagai faktor penyerta.</p>
  <h4>Poin bahasan</h4>
  <p>Serbuk merah–cokelat seperti bubuk kopi (*fretting*) pada lubang dalam cincin atau permukaan luar cincin; jejak goresan selip keliling (*creep*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda *creep*: permukaan mengilap tergerus pada dudukan yang seharusnya diam mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah periksa: (1) amati warna bubuk di permukaan luar/lubang cincin; (2) ukur ulang diameter poros dan rumah memakai mikrometer/bore gauge di tiga bidang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Serbuk cokelat kemerahan di sekeliling diameter luar cincin luar disertai kawah *flaking* menunjukkan dudukan rumah sudah longgar sehingga bantalan bergetar dan memicu partikel aus oksida besi keras yang ikut mencemari ruang oli. Latihan: Mengapa serbuk *fretting* besi oksida ($\alpha$-Fe$_2$O$_3$) sangat merusak apabila masuk ke lintasan bantalan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun tabel toleransi penyesuaian poros ISO penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta bukti fisik sebelum sintesis Bab 7. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoleskan perekat seadanya pada poros yang sudah tergerus `0,2 mm` lalu memasang bantalan baru tanpa memperbaiki ukuran dudukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Studi Kasus 2 (Bantalan Terkelupas): Akar Masalah dan Paket Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup studi kasus bantalan terkelupas dengan menyusun diagnosis akhir berbasis ISO 15243:2017 dan menetapkan perbaikan desain seal, kebersihan pelumas, proses perakitan, serta pemantauan.</p>
  <details>
  <summary><h3>A. Menyintesis Bukti Kontaminasi ke Diagnosis Akhir ISO 15243</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pola *dent*, analisis ISO 4406, EDS partikel, dan uji kekerasan 52100 ke satu kesimpulan sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menulis pernyataan akar masalah bantalan yang dapat dipertanggungjawabkan secara teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Format pernyataan akhir: mode primer (*surface-initiated fatigue* akibat *indentation*), sumber partikel (silika luar melalui *seal*/*breather* aus), dan konfirmasi ketiadaan cacat material (kekerasan `63 HRC`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian bukti: setiap klaim kontaminasi harus terikat minimal dengan dua bukti bebas (misal *dent* SEM + kode ISO 4406).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sintesis: (1) uji semua hipotesis alternatif; (2) dokumentasikan alasan penolakan cacat material pabrik atau erosi listrik; (3) tulis rantai sebab-akibat satu paragraf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diagnosis menyatakan kegagalan pada `280 jam` dipicu kontaminasi silika (`ISO 4406: 22/20/17`, spektrum `Si–O` di dasar *dent*), bukan cacat baja (`63 HRC`, struktur martensit temper normal). Latihan: Sebutkan satu bukti tambahan yang diperlukan bila dicurigai kontaminasi air ikut berperan bersama debu silika.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur klaim garansi hukum vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung paket perbaikan Bab 7B–7D. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan 'kualitas bantalan merek X' semata-mata karena umur aktual lebih pendek dari katalog $L_{10h}$ tanpa menyelidiki kebersihan pelumas.</p>
  </details>
  <details>
  <summary><h3>B. Keputusan Perbaikan: Sistem Segel, Breather, dan Filtrasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan perbaikan pertahanan luar agar partikel keras tidak kembali masuk ke ruang bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih peningkatan sistem penyegelan dan filtrasi sesuai lingkungan operasi berdebu.</p>
  <h4>Poin bahasan</h4>
  <p>Upgrade dari *seal* bibir tunggal ke *labyrinth/double-lip seal*; pemasangan *desiccant breather* pada gearbox; peningkatan rating filter oli ($\beta_x$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio filtrasi $\beta_x = N_{\text{hulu}} / N_{\text{hilir}}$: filter $\beta_{10} = 200$ menyaring `99,5%` partikel `≥10 µm`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: (1) petakan ukuran partikel dominan; (2) perbaiki jalur masuk (*seal* dan *breather*) lebih dulu; (3) sesuaikan rating filter agar mencapai target ISO 4406.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan mengganti filter $\beta_{25} = 2$ (efisiensi `50%`) ke filter $\beta_{10} = 200$ (efisiensi `99,5%`) dan menambah *desiccant breather* `3 µm`, kode oli turun dari `22/20/17` menjadi `16/14/11`, mengurangi jumlah partikel sekitar `64×`. Latihan: Hitung persentase efisiensi penyaringan jika suatu filter memiliki $\beta_6 = 100$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang mekanikal rumah seal penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab langsung sumber kontaminasi Bab 5F dan Bab 6A. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguras oli sekali saat ganti bantalan tanpa memperbaiki *breather* yang rusak, sehingga kontaminasi baru segera terulang.</p>
  </details>
  <details>
  <summary><h3>C. Keputusan Perbaikan: Pembersihan, Penyimpanan, dan Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pemasangan higienis agar bantalan baru tidak tercemar sebelum mesin mulai berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang empat kendali praktis untuk perakitan bantalan yang bersih dan tanpa kerusakan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pembukaan kemasan tepat saat dipasang; pemanas induksi terkontrol (`≤110 °C`) untuk *interference fit* cincin dalam; larangan memukul cincin luar saat memasang poros; pembilasan (*flushing*) rumah gearbox.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu pemanasan pemasangan bantalan bersegel/baja 52100 standar: umumnya `≤110 °C` agar gemuk dan struktur tidak rusak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standar: (1) bersihkan poros/housing bebas geram; (2) panaskan cincin dalam dengan *induction heater*; (3) pastikan gaya dorong selalu lewat cincin yang mengalami *press-fit*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila poros berdiameter `50 mm` dan lubang cincin dalam lebih kecil `0,020 mm`, pemanasan cincin sebesar $\Delta T = 80\text{ K}$ ($\alpha = 11{,}5 \times 10^{-6}\text{ /K}$) memberi ekspansi $\Delta d = 11{,}5 \times 10^{-6} \times 50 \times 80 = 0{,}046\text{ mm}$, cukup untuk masuk bebas tanpa dipalu! Latihan: Mengapa memanaskan bantalan menggunakan obor gas (*oxy-acetylene torch*) sangat dilarang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual pemasangan OEM pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah *brinelling* dan kontaminasi perakitan pada Bab 5C. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan cincin luar dengan palu ketika memasang bantalan ke poros, sehingga seluruh gaya benturan melintasi elemen gelinding dan meninggalkan bekas *brinelling*.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kapan Beralih ke Bantalan Berpelindung atau Pelumas Kental</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertukaran teknis antara perbaikan *seal* eksternal versus mengganti tipe bantalan ke `2RS`/`ZZ`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai keuntungan dan batas pemakaian bantalan *sealed* untuk lingkungan berdebu.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan bantalan `2RS` (segel karet kontak mencegah masuknya pasir halus); keterbatasan batas kecepatan putar dan disipasi panas; opsi *grease barrier* pada celah luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu/kecepatan segel elastomer NBR tipikal lebih rendah dibanding bantalan terbuka berpelumas oli sirkulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) cek apakah putaran $n$ dan suhu kerja masih di bawah rating bantalan `2RS`; (2) bandingkan umur pakai yang diharapkan terhadap biaya modifikasi *housing*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada konveyor tambang putaran lambat (`300 rpm`) berdebu tinggi, pemakaian bantalan `2RS` berlapis *labyrinth shield* jauh lebih efektif menekan *flaking* kontaminasi dibanding membiarkan bantalan terbuka dengan gemuk manual. Latihan: Mengapa bantalan `2RS` standar tidak cocok menggantikan bantalan terbuka di dalam *gearbox* putaran tinggi berpendingin oli sirkulasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci formulasi aditif gemuk sintetis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi solusi desain/material pada kasus bantalan. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang bantalan tertutup rapat (`2RS`) di dalam rendaman oli yang justru mengandalkan aliran oli untuk mendinginkan cincin.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kartu Kasus Bantalan dan Ambang Pemantauan Dini</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu kartu kasus bantalan lengkap beserta indikator pemicu inspeksi dini untuk tim perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan batas peringatan dini berbasis kode oli dan getaran pasca-perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kartu kasus: identitas bantalan, $L_{10h}$ vs umur aktual, kode ISO 15243, kode ISO 4406 sebelum/sesudah, dan jadwal uji ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target pemantauan berkala: verifikasi ISO 4406 setelah `100` jam operasi awal pasca-perbaikan, lalu tren berkala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tutup: arsipkan foto *dent* sebagai referensi latih teknisi agar kasus kontaminasi mudah dikenali tanpa menunggu kerusakan total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target verifikasi pasca-perbaikan ditetapkan: `ISO 4406 ≤ 16/14/11`, suhu bantalan stabil `<70 °C`, dan tren getaran envelope/BPFO tidak menunjukkan kenaikan `>2 dB` selama `1000` jam pertama. Latihan: Sebutkan dua tindakan segera bila uji oli ulang `100` jam menunjukkan kadar `Si` tetap tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Studi Kasus 2 (Bantalan) dan siap berpindah ke Studi Kasus 3 (Poros).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan kartu kasus sejajar dengan Bab 4E dan Bab 10E. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pekerjaan selesai begitu bantalan baru terpasang tanpa menguji apakah kebersihan oli sudah benar-benar membaik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus 3 (Poros Retak di Fillet): Konsentrasi Tegangan dan Lelah Lentur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus ketiga mengenai poros baja yang mengalami retak lelah melingkar tepat di transisi bahu-fillet akibat konsentrasi tegangan tinggi (Kt dan Kf) yang berpadu beban lentur putar.</p>
  <details>
  <summary><h3>A. Kronologi Kasus Poros Transmisi Retak di Bahu-Fillet</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kasus nyata poros bertingkat berdiameter `D = 60 mm` mengecil ke `d = 45 mm` yang patah di pangkal *fillet* dudukan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung tegangan nominal lentur dan torsi awal pada penampang kritis poros bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Geometri bahu poros (`D=60 mm`, `d=45 mm`, jari-jari *fillet* aktual `r=0,8 mm` akibat kesalahan bubut dari rancangan `r=3,0 mm`), beban lentur putar $M$, dan torsi $T$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan lentur nominal: $\sigma = \frac{32 M}{\pi d^3}$; tegangan geser torsi nominal: $\tau = \frac{16 T}{\pi d^3}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) masukkan diameter kecil $d$ penampang kritis; (2) hitung $\sigma$ dan $\tau$ nominal; (3) catat rasio $D/d$ dan $r/d$ untuk mencari $K_t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $d = 45\text{ mm}$ ($0{,}045\text{ m}$) yang memikul momen lentur bolak-balik $M = 1200\text{ N}\cdot\text{m}$ dan torsi konstan $T = 900\text{ N}\cdot\text{m}$, maka $\sigma = \frac{32 \times 1200}{\pi \times 0{,}045^3} = 134{,}1\text{ MPa}$ dan $\tau = \frac{16 \times 900}{\pi \times 0{,}045^3} = 50{,}3\text{ MPa}$. Latihan: Hitung kembali tegangan nominal $\sigma$ bila diameter kecil diturunkan ke `40 mm` dengan momen sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang ulang ukuran penuh poros atau pemilihan sistem bantalan baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan konsentrasi tegangan Bab 8B–8D. Sumber: Budynas & Nisbett (2020), Ch. 6 & Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tegangan menggunakan diameter bahu besar $D=60\text{ mm}$ alih-alih diameter kecil $d=45\text{ mm}$ di tempat retak terbentuk.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Konsentrasi Tegangan Geometris (Kt) pada Fillet Tajam</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif betapa drastisnya lonjakan $K_t$ saat jari-jari *fillet* $r$ dibuat terlalu kecil oleh mesin bubut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca dan membandingkan pengaruh rasio $r/d$ terhadap lonjakan faktor $K_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk aliran garis tegangan (*stress flow lines*) yang memadat di sudut tajam bahu; grafik Peterson/Shigley untuk poros bertingkat lentur ($D/d = 1{,}33$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $r/d$ pada rancangan (`3,0/45 = 0,067`, $K_t \approx 1{,}85$) versus aktual bengkel (`0,8/45 = 0,018`, $K_t \approx 2{,}85$ ilustratif dari kurva poros bertingkat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) ukur $r$ aktual memakai *radius gauge* atau proyektor profil; (2) hitung $r/d$ dan $D/d$; (3) cari $K_t$ lentur dan torsi pada bagan standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesalahan operator membubut *fillet* `r = 0,8 mm` alih-alih `3,0 mm` menaikkan $K_t$ lentur sekitar `54%` (dari `~1,85` ke `~2,85`), sehingga tegangan puncak lokal di tepi *fillet* langsung melonjak tajam! Latihan: Mengapa takik sudut tajam `0,1 mm` (*sharp corner*) akibat pahat patah jauh lebih berbahaya daripada penyusutan diameter poros merata?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan teori elastisitas Airy/Neuber penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat permesinan bengkel dengan faktor lelah $K_f$ di Bab 8C. Sumber: Budynas & Nisbett (2020), Ch. 3 & Ch. 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran *fillet* hanya detail kosmetik bebas di bengkel bubut asalkan diameter dudukan bantalan sesuai toleransi.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Takik (q) dan Faktor Konsentrasi Tegangan Lelah (Kf)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kekuatan baja memengaruhi sensitivitas takik $q$ dan menghasilkan tegangan lelah efektif $K_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung $K_f$ dan membandingkan risiko takik antara baja lunak dan baja paduan keras.</p>
  <h4>Poin bahasan</h4>
  <p>Baja paduan kuat (misal AISI 4140/4340 Q&T) memiliki sensitivitas takik $q$ lebih tinggi dibanding baja karbon rendah lunak, sehingga $K_f$ mendekati $K_t$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Peterson: $K_f = 1 + q (K_t - 1)$, dengan $q = \frac{1}{1 + \sqrt{a}/\sqrt{r}}$ (di mana $\sqrt{a}$ konstanta Neuber baja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) peroleh $q$ dari kekuatan tarik baja dan jari-jari $r$; (2) hitung $K_f$ lentur; (3) kalikan tegangan amplitudo nominal dengan $K_f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk baja poros kuat dengan $q = 0{,}85$, pada *fillet* rancangan ($K_t = 1{,}85$) diperoleh $K_f = 1 + 0{,}85(0{,}85) = 1{,}72$; namun pada *fillet* tajam aktual ($K_t = 2{,}85$), $K_f = 1 + 0{,}85(1{,}85) = 2{,}57$. Maka tegangan lelah efektif $\sigma_{a,\text{eff}} = 2{,}57 \times 134{,}1 = 344{,}6\text{ MPa}$ (melonjak dari `230,7 MPa`!). Latihan: Hitung $K_f$ jika $K_t = 2{,}85$ dan material diganti baja lebih lunak dengan $q = 0{,}65$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan *strain-life* ($\varepsilon-N$) plastik lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan wajib untuk evaluasi faktor keamanan lelah di Bab 8D. Sumber: Budynas & Nisbett (2020), Ch. 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti poros baja sedang dengan baja sangat keras tanpa memperbesar *fillet*, padahal kenaikan $q$ membuat lonjakan $K_f$ justru lebih parah.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Marin dan Estimasi Batas Lelah Poros Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa batas lelah poros aktual ($S_e$) selalu jauh lebih rendah daripada nilai spesimen uji poles laboratorium ($S_e'$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung estimasi batas lelah terkoreksi $S_e$ dan faktor keamanan lelah dinamis.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor pengurang utama: kondisi permukaan ($k_a$), ukuran penampang ($k_b$), pembebanan ($k_c$), suhu ($k_d$), dan keandalan ($k_e$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Marin: $S_e = k_a k_b k_c k_d k_e S_e'$, dengan $S_e' \approx 0{,}5 S_{ut}$ untuk baja $S_{ut} \le 1400\text{ MPa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) hitung $S_e'$; (2) kalikan semua faktor Marin relevan; (3) bandingkan $\sigma_{a,\text{eff}}$ terhadap $S_e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros baja paduan ($S_{ut} = 900\text{ MPa}$, $S_e' = 450\text{ MPa}$) dengan $k_a = 0{,}78$ (bubut halus), $k_b = 0{,}82$ ($d=45\text{ mm}$), $k_c = 1{,}0$, $k_d = 1{,}0$, $k_e = 0{,}814$ (keandalan `99%`) memiliki $S_e = 0{,}78 \times 0{,}82 \times 0{,}814 \times 450 = 234{,}3\text{ MPa}$. Nilai $\sigma_{a,\text{eff}} = 230{,}7\text{ MPa}$ (`r=3 mm`) masih mendekati aman, namun `344,6 MPa` (`r=0,8 mm`) pasti retak lelah! Latihan: Hitung $S_e$ bila permukaan di-*fillet* dipoles halus sehingga $k_a$ naik ke `0,90`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus empiris $k_a$ dan $k_b$ dari data mentah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab secara kuantitatif mengapa poros patah meski beban nominal `134 MPa` tampak jauh di bawah $S_{ut}=900\text{ MPa}$. Sumber: Budynas & Nisbett (2020), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tegangan lentur nominal langsung terhadap kekuatan luluh statis $S_y$ tanpa memperhitungkan $K_f$ dan faktor pengurang Marin.</p>
  </details>
  <details>
  <summary><h3>E. Tanda Beban Gabungan: Lentur Putar vs Torsi dan Alur Pasak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ciri sudut retak akibat dominasi lentur putar dari retak akibat dominasi torsi siklik atau *keyway*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca arah perambatan retak poros untuk menentukan beban paling merusak.</p>
  <h4>Poin bahasan</h4>
  <p>Retak lentur putar: tegak lurus sumbu poros (`90°`) mengelilingi *fillet*; retak torsi: bersudut `45°` spiral/heliks; retak gabungan lentur+torsi: bidang miring di antara `0°` dan `45°`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $\sigma / \tau$ menentukan orientasi tegangan utama maksimum dan sudut bidang awal retak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) potret poros utuh sebelum memotong; (2) ukur sudut kemiringan retak terhadap sumbu poros; (3) periksa apakah retak berawal di ujung alur pasak (*keyway*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros kasus `d=45 mm` yang menunjukkan retak lurus melingkar tepat di pangkal *fillet* (tegak lurus sumbu) mengonfirmasi bahwa tegangan lentur putar ($134{,}1\text{ MPa}$, bolak-balik) lebih dominan sebagai pemicu lelah daripada torsi konstan ($50{,}3\text{ MPa}$). Latihan: Mengapa poros penggerak dengan torsi pulsa tinggi yang patah tanpa lentur justru retak membentuk spiral `45°`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram Goodman/Gerber multi-sumbu penuh (cakupan Perancangan Mekanikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori tegangan Bab 8A–8D ke pembacaan fraktografi Bab 9. Sumber: ASM Handbook Vol. 11 (2021); Budynas & Nisbett (2020), Ch. 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran ketidaksejajaran kopling (*misalignment*) yang menciptakan momen lentur putar tersembunyi pada poros yang semula dianggap hanya memikul torsi murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus 3 (Poros Retak di Fillet): Membaca Jejak Fraktografi Poros</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca menafsirkan ratchet marks, beach marks, dan posisi zona patah akhir pada permukaan patahan poros putar untuk mengonfirmasi tingkat konsentrasi tegangan dan besar beban.</p>
  <details>
  <summary><h3>A. Ratchet Marks sebagai Sidik Jari Konsentrasi Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa banyak titik inisiasi kecil di keliling *fillet* bergabung membentuk tangga *ratchet marks*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai tingkat keparahan konsentrasi tegangan $K_t$ dari jumlah dan kerapatan *ratchet marks*.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan *ratchet marks*: beberapa retak lelah tumbuh pada bidang sedikit berbeda lalu bertemu membentuk garis radial pendek di tepi luar poros.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah baca ASM: makin banyak *ratchet marks* melingkar penuh `360°`, makin tinggi faktor konsentrasi tegangan $K_t$ lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) hitung dan tandai setiap garis radial kecil di tepi luar patahan; (2) periksa apakah tersebar merata `360°` (lentur putar + $K_t$ tinggi) atau hanya satu sisi (lentur satu arah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poros `d=45 mm` dengan *fillet* tajam `0,8 mm`, ditemukan lebih dari `15` *ratchet marks* rapat sepanjang keliling penuh `360°` yang segera menyatu menjadi satu bidang retak rata melingkar. Latihan: Apa perbedaan arti antara patahan poros yang memiliki `1` titik inisiasi jelas versus `16` *ratchet marks* keliling penuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencitraan tomografi sinar-X mikro.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi perhitungan $K_t$ tinggi pada Bab 8B langsung di logam patah. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis radial *ratchet marks* adalah goresan pahat yang tembus ke dalam poros sebelum mesin beroperasi.</p>
  </details>
  <details>
  <summary><h3>B. Posisi Zona Patah Akhir (Final Fracture) untuk Menilai Arah Beban</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ukuran, bentuk, dan lokasi zona kasar patah akhir untuk menyimpulkan apakah poros menerima beban rendah atau tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan pola patah akhir lentur putar simetris, lentur putar beban tinggi, dan lentur satu arah.</p>
  <h4>Poin bahasan</h4>
  <p>Zona patah akhir di pusat (lingkaran konsentris kecil): beban nominal rendah + $K_t$ tinggi; zona patah akhir menggeser keluar tepi: lentur satu arah/dua arah tidak seimbang; zona kasar lebar (`>50%`): beban nominal sangat tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah putaran poros terkadang terindikasi oleh sedikit pembelokan/pelengkungan *beach marks* berlawanan arah putar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) ukur estimasi persentase luas zona kasar akhir; (2) catat jarak titik pusatnya terhadap pusat geometri poros.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus poros `d=45 mm`, zona patah akhir berbentuk hampir melingkar sempurna tepat di tengah poros seluas `~25%` dari total penampang, membuktikan beban lentur putar berulang merata `360°` dengan konsentrasi tegangan *fillet* sangat tinggi. Latihan: Jika sebuah poros putar memiliki zona patah akhir berbentuk bulan sabit sempit di salah satu tepi saja, beban apa yang paling dominan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kurva laju perambatan retak Paris $da/dN$ secara numerik di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan bukti makroskopis dengan mekanika beban Bab 8. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan beban torsi berlebih hanya karena terlihat zona patah akhir bulat tanpa memeriksa kelurusan *beach marks*.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi Cacat Permesinan Mikro dan Goresan Bubut di Fillet</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bagian *fillet* sehat yang tersisa di sekitar patahan menggunakan stereomikroskop dan replika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tanda *tool chatter*, alur pahat melingkar tajam, atau *undercut* yang memicu retak.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan antara goresan pahat melingkar (tegak lurus sumbu lentur, sangat berbahaya) terhadap jejak pengamplasan/gerinda memanjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekasaran permukaan ($R_a$ / $R_z$) pada zona *fillet* memengaruhi faktor Marin $k_a$ secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah periksa: (1) amati permukaan *fillet* tetangga pada perbesaran `20–50×`; (2) ukur jari-jari $r$ dengan replika silikon dan proyektor profil; (3) periksa keberadaan langkah *undercut* tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamatan stereomikroskop `40×` pada sisa *fillet* poros memperlihatkan alur pahat dalam bertanda *tear* akibat pahat bubut tumpul serta *radius* aktual `0,8 mm` (bukan `3,0 mm` sesuai gambar kerja). Latihan: Mengapa satu alur pahat bubut melingkar di pangkal *fillet* jauh lebih berbahaya daripada goresan aksial sejajar sumbu poros?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan modul metrologi kekasaran permukaan ISO 4287 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cacat bengkel ke kenaikan faktor $K_f$ di Bab 8C. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan atau membubut ulang bagian *fillet* patah sebelum pengukuran profil selesai dilakukan.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Adanya Cacat Pengelasan Perbaikan (Weld Repair) Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Mewaspadai praktik las timbun (*build-up welding*) pada dudukan bantalan poros yang memicu retak prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali jejak zona terpengaruh panas (HAZ) dan tegangan sisa tarik dari las perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Etsa makro penampang memanjang poros (Nital 5%–10%) untuk menyingkap garis batas *weld deposit*, porositas, *lack of fusion*, dan martensit tak-ditemper di HAZ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa tarik hasil las yang tak di-*stress relieve* langsung menambah tegangan rata-rata $\sigma_m$ di sekitar *fillet*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah deteksi: (1) potong poros melintang melintasi zona *fillet*/dudukan bantalan; (2) amplas dan etsa makro; (3) ukur kekerasan melintang dari permukaan ke inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila etsa makro memperlihatkan pita gelap HAZ dengan kekerasan melonjak ke `520 HV` (martensit tak-ditemper getas) tepat di bawah *fillet* baja AISI 4140 (`~300 HV` di inti), maka las perbaikan tanpa *preheat* dan *PWHT* menjadi pemicu tambahan retak yang sangat kuat. Latihan: Mengapa pengelasan poros baja paduan sedang untuk mengembalikan diameter aus sering berujung patah lelah dalam beberapa bulan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kualifikasi prosedur las WPS/PQR (milik cabang Pengelasan).</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan tidak ada cacat proses tersembunyi sebelum diagnosis akhir Bab 10. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan poros bekas las timbun tanpa melakukan uji etsa makro atau inspeksi partikel magnetik (MT).</p>
  </details>
  <details>
  <summary><h3>E. Membedakan Patah Lelah dari Retak Korosi atau Fretting Dudukan</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan faktor *fretting fatigue* di bawah bahu bantalan atau korosi air di sekitar *fillet*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan retak akibat geometri *fillet* tajam murni dari retak yang diawali *fretting* atau *pit* korosi.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda *fretting*: bubuk cokelat kemerahan di tepi dudukan bantalan dengan retak miring dangkal pada awalnya; tanda *corrosion fatigue*: lubang *pit* berwarna cokelat tua dan banyak cabang retak halus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor penurunan batas lelah akibat *fretting* dapat memangkas umur lelah baja hingga `50%` meski *fillet* tampak cukup mulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah saring: (1) cek apakah titik awal retak berada tepat di bawah tepi cincin bantalan (curiga *fretting*) atau di lengkungan bebas *fillet* (curiga $K_t$); (2) periksa noda karat di sekitar patahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tidak ada bubuk *fretting* maupun lubang *pit* korosi dan retak lahir seragam di cekungan tersempit *fillet* `r=0,8 mm`, bukti mengunci kelelahan akibat konsentrasi tegangan geometris. Latihan: Sebutkan satu solusi mekanis untuk mengurangi tegangan kontak tepat di tepi dudukan bantalan pada poros.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kimia korosi baja tahan karat secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi filter bukti sebelum penutupan kasus poros di Bab 10. Sumber: ASM Handbook Vol. 11 (2021); ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan semua retak yang berada di dekat dudukan bantalan sebagai 'korosi biasa' tanpa memeriksa jari-jari *fillet*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus 3 (Poros Retak di Fillet): Diagnosis Akhir dan Pencegahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup studi kasus poros dengan merumuskan kesimpulan berbukti, mengevaluasi perbaikan fillet, perlakuan permukaan, pengendalian manufaktur, serta inspeksi NDT berkala.</p>
  <details>
  <summary><h3>A. Verifikasi Spesifikasi Material dan Kekerasan Poros</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kekuatan dan kebersihan baja poros (misal AISI 4140 Q&T) sesuai gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi apakah material poros memenuhi target $S_{ut}$ dan ketangguhan desain.</p>
  <h4>Poin bahasan</h4>
  <p>Uji tarik/kekerasan inti (`270–310 HBW` untuk $S_{ut} \approx 900\text{ MPa}$); pengecekan mikrostruktur martensit temper seragam dan tidak adanya inklusi besar memanjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi pendekatan baja paduan: $S_{ut}\text{ (MPa)} \approx 3{,}45 \times \text{HBW}$ (estimasi cepat, bukan pengganti uji tarik standar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) uji kekerasan di tiga titik radial dari tepi ke inti; (2) cocokkan dengan batas gambar kerja; (3) pastikan tidak ada *banded pearlite* kasar akibat *quench* gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran menunjukkan `265 HBW` merata (`S_ut ≈ 914 MPa`) dengan struktur martensit temper halus sesuai AISI 4140 Q&T. Dengan demikian cacat material pabrik tersingkirkan, menguatkan akar masalah *fillet* tajam `r=0,8 mm`. Latihan: Mengapa baja poros yang kekerasannya jauh lebih rendah dari spesifikasi tetap harus diperiksa meski *fillet* sudah dibuat `3,0 mm`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang standar uji tarik ASTM E8 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi lab kasus poros sebelum paket perbaikan Bab 10B–10E. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kekerasan hanya satu titik di ujung poros yang bisa jadi mengalami pengerasan berbeda dari area *fillet* tengah.</p>
  </details>
  <details>
  <summary><h3>B. Keputusan Perbaikan Desain: Memperbesar Fillet dan Relief Groove</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas pembesaran radius *fillet*, *elliptical fillet*, dan *stress-relief groove*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih modifikasi geometri lokal *fillet* paling praktis agar kompatibel dengan bahu bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala radius maksimum *fillet* oleh *chamfer* cincin bantalan; solusi *undercut/relief groove* saat ruang bahu terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan $K_t$ dari `2,85` ke `1,85` langsung menurunkan $K_f$ sekitar `33%` (dari `2,57` ke `1,72`), seringkali mendorong umur poros dari gagal cepat ke umur tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: (1) cek *chamfer* minimum cincin dalam bantalan; (2) jika ruang mencukupi, wajibkan $r = 3{,}0\text{ mm}$ sesuai gambar; (3) bila bantalan butuh bahu tegak sempit, gunakan *relief groove* melandai terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengembalikan *fillet* ke `r = 3,0 mm` menurunkan tegangan efektif $\sigma_{a,\text{eff}}$ dari `344,6 MPa` menjadi `230,7 MPa` (di bawah $S_e = 234{,}3\text{ MPa}$), dan bila disertai pemolesan halus ($k_a=0{,}90$), $S_e$ naik ke `270,4 MPa` memberi margin aman `+17%`! Latihan: Mengapa *relief groove* berbentuk persegi tajam justru akan memperburuk masalah dibanding *fillet* kecil?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang ulang geometri sistem penggerak poros penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab langsung temuan Bab 8B–8D. Sumber: Budynas & Nisbett (2020), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat *fillet* sangat besar sehingga cincin dalam bantalan tidak bisa duduk rapat rata pada bahu poros.</p>
  </details>
  <details>
  <summary><h3>C. Keputusan Perbaikan Proses: Pemolesan Fillet dan Fillet Rolling</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketahanan lelah lokal melalui penghalusan kekasaran dan pemberian tegangan sisa tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan efek pemolesan halus terhadap *shot peening*/*deep rolling* pada *fillet* poros.</p>
  <h4>Poin bahasan</h4>
  <p>Pemolesan searah aksial menghapus alur pahat melingkar ($k_a$ naik); *deep rolling/fillet rolling* menanam tegangan sisa tekan di serat terluar yang menghambat bukaan retak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa tekan permukaan bekerja mengurangi tegangan tarik rata-rata $\sigma_m$ lokal di akar *fillet*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: (1) pastikan pahat bubut tajam dan tidak *chatter*; (2) lakukan gerinda/pemolesan *fillet* ke $R_a \le 0{,}4\,\mu\text{m}$; (3) terapkan *fillet rolling* bila margin kelelahan masih tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan koreksi `r = 3,0 mm` dengan *polishing* ($k_a = 0{,}90$) mengangkat batas lelah nyata poros `45 mm` dari `234,3 MPa` menjadi `270,4 MPa` tanpa mengganti material AISI 4140. Latihan: Mengapa *fillet rolling* tidak boleh diikuti operasi pemanasan tinggi di atas suhu *stress relief*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain alat rol hidrolik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbaikan geometri Bab 10B untuk margin aman yang lebih lega. Sumber: Budynas & Nisbett (2020), Ch. 6; ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengampelas *fillet* secara memutar melingkar saat poros berputar di bubut dengan amplas kasar sehingga justru meninggalkan takik baru melingkar.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Inspeksi: Verifikasi Radius dan NDT Berkala (MT / UT)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kontrol mutu di bengkel bubut dan pemantauan retak dini pada poros beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih metode NDT yang tepat untuk mendeteksi retak permukaan *fillet* secara berkala.</p>
  <h4>Poin bahasan</h4>
  <p>Inspeksi *Incoming QC*: cek radius *fillet* dengan *radius gauge* / komparator optik sebelum pasang; inspeksi operasional: *Magnetic Particle Testing* (MT) atau *Dye Penetrant* (PT) untuk retak permukaan, serta *Ultrasonic Testing* (UT) dari ujung poros tanpa bongkar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retak lelah *fillet* berawal di permukaan luar sehingga MT/PT ber-sensitivitas tertinggi ketika poros dibongkar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) ukur 100% poros kritis saat diterima dari bengkel; (2) periksa kembali kesejajaran kopling (*alignment*); (3) jadwalkan inspeksi UT/MT pada jendela *overhaul*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan inspeksi *radius gauge* `r = 3,0 mm ± 0,2 mm` di titik penerimaan barang langsung menangkap cacat *fillet* `0,8 mm` sebelum poros pernah dirakit ke dalam mesin. Latihan: Kapan metode UT dari ujung poros lebih dipilih daripada MT?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi level II NDT ASNT/ISO 9712.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai pencegahan poros retak sebelum masuk sintesis Bab 11–12. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa diameter bantalan dengan mikrometer di bengkel dan tidak pernah mengukur jari-jari *fillet* yang tertulis di gambar kerja.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kartu Kasus Poros dan Aturan Larangan Praktik Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh bukti kasus poros dan larangan kritis bengkel ke dalam satu lembar acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun kartu kasus poros retak lengkap dengan parameter wajib kontrol mutu.</p>
  <h4>Poin bahasan</h4>
  <p>Kartu kasus: `d=45 mm / D=60 mm`, `r_aktual=0,8 mm vs r_desain=3,0 mm`, `Kf=2,57 vs 1,72`, `16 ratchet marks`, kekerasan `265 HBW`, paket perbaikan 4 dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga larangan wajib bengkel: (1) dilarang mengubah radius *fillet* tanpa izin desain; (2) dilarang las timbun tanpa prosedur PWHT; (3) dilarang menyisakan alur pahat melingkar kasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sosialisasi: tempelkan kartu kasus ringkas di area QC pemesinan dan *overhaul* poros agar operator langsung memahami alasan teknis di balik spesifikasi gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Checklist pra-pasang poros: `diameter tepat + radius fillet 3,0±0,2 mm + Ra fillet ≤0,4 µm + lolos MT bebas retak + laser alignment kopling`. Latihan: Tuliskan satu klausul tegas pada *purchase order* bubut poros agar kesalahan *fillet* tidak terulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Studi Kasus 3 (Poros Retak di Fillet).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke sintesis komparatif tiga kasus di Bab 11–12. Sumber: Budynas & Nisbett (2020), Ch. 6–7; ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan kegagalan poros hanya di lemari manajer tanpa menginformasikannya kepada operator mesin bubut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sintesis Keputusan Perbaikan Lintas Kasus: Desain, Material, Proses, Inspeksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pelajaran dari ketiga studi kasus menjadi kerangka pengambilan keputusan perbaikan empat dimensi yang proporsional, hemat biaya, dan berbasis bukti fisik.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Tiga Akar Masalah Utama</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan baut, bantalan, dan poros untuk melihat pola kesamaan dan perbedaan pemicu kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan lokasi inisiasi, faktor pendorong dominan, dan bukti penentu di tiga komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Baut (akar ulir pertama, *preload* rendah/gesekan $K$, zona lelah + *striation*); Bantalan (permukaan lintasan, kontaminasi silika, *dent* + ISO 4406); Poros (*fillet* bahu, $K_t$ tinggi/salah bubut, *ratchet marks* `360°`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kesamaan lintas kasus: semuanya dipicu oleh **kondisi batas/perakitan/kontaminasi lokal**, bukan cacat material induk dari pabrik baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: gunakan matriks ini sebagai saringan awal agar tim tidak terlalu cepat menyalahkan mutu baja saat menghadapi kegagalan lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketiga kasus Buku 57, uji kekerasan dan mikrostruktur membuktikan material induk sesuai standar (baut `348 HV` / 10.9, bantalan `63 HRC` / 52100, poros `265 HBW` / 4140); penyebab patah semuanya lahir dari kendali *preload*, kebersihan oli, dan jari-jari *fillet*. Latihan: Tambahkan satu kolom perbandingan untuk komponen pasak (*key*) yang patah terpotong geser.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi bahwa seluruh kegagalan industri selalu bebas dari cacat material pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemikiran Bab 11B–11E. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti pemasok baja setiap kali terjadi kerusakan mekanikal sebelum melakukan verifikasi *preload*, kebersihan oli, atau dimensi geometri.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki Keputusan: Perbaikan Proses vs Ganti Material vs Desain Ulang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan prioritas intervensi agar solusi tepat sasaran dan menghindari biaya berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memeringkat alternatif perbaikan berdasarkan efektivitas penghilangan akar masalah dan risiko sampingan.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan biaya-efektivitas: (1) pemulihan prosedur perakitan/kebersihan/pemesinan sesuai desain awal; (2) perbaikan inspeksi QC; (3) perbaikan desain lokal (*fillet/seal*); (4) penggantian kelas material hanya bila margin desain memang kurang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengurangan risiko terhadap biaya (*cost-benefit*): mencegah satu *downtime* dengan perbaikan prosedur jauh lebih murah daripada mengganti spesifikasi baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pilih: (1) uji apakah desain asli sudah memenuhi syarat bila dibuat dan dipasang benar; (2) jika ya, kunci kontrol proses dan inspeksi; (3) jika tidak, baru naik ke desain lokal atau ganti material.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengembalikan pelumasan baut ($K=0{,}15$) memulihkan margin lelah tanpa biaya modifikasi flens; memperbaiki filter oli $\beta_{10}=200$ menyelamatkan bantalan 52100; mengembalikan `r=3,0 mm` menyelamatkan poros 4140. Latihan: Kapan mengganti material ke paduan lebih tinggi menjadi satu-satunya jalan keluar yang sah?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ekonomi *life-cycle costing* (LCC) rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Memandu tim dalam menyusun rekomendasi teknis di Bab 11C–11E. Sumber: ASM Handbook Vol. 11 (2021); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke solusi termahal (ganti baja eksotis) sementara akar masalah sebenarnya (debu masuk lewat *breather* patah) dibiarkan tetap ada.</p>
  </details>
  <details>
  <summary><h3>C. Jebakan Over-Engineering dan Efek Samping Salah Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kasus di mana 'perbaikan yang tampak lebih kuat' justru memicu kegagalan baru yang lebih fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi minimal satu risiko efek samping saat menaikkan kekuatan atau kekakuan komponen secara sepihak.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko naik baut ke `12.9` (penggetasan hidrogen dan sensitif takik); risiko menambah *preload* terlalu jauh di atas *proof load*; risiko memakai bantalan tertutup `2RS` di sirkulasi oli panas; risiko mengeraskan poros tanpa memperbesar *fillet*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip rekayasa: setiap perubahan parameter harus diperiksa dampak sekundernya pada seluruh pasangan kontak di rakitan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek silang: sebelum menyetujui perubahan, tanyakan 'mode kegagalan baru apa yang muncul akibat solusi ini?'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti poros `4140` (`900 MPa`) menjadi baja sangat keras `1400 MPa` sementara *fillet* tetap `0,8 mm` hanya menaikkan sensitivitas takik $q$ sehingga poros tetap patah mendadak tanpa peringatan deformasi. Latihan: Apa efek samping bila operator mengencangkan baut M12 10.9 hingga `95%` dari kekuatan tariknya untuk memastikan tidak kendor?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit perubahan manajemen (*Management of Change*) skala ISO 9001 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi keputusan perbaikan di Bab 4, 7, dan 10 dari cacat desain baru. Sumber: ISO 898-1 (2013); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui rekomendasi 'pakai bahan yang lebih keras saja' tanpa mengevaluasi ketangguhan retak ($K_{Ic}$) dan sensitivitas takik ($q$).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Keberhasilan Perbaikan dengan Data Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria terukur pasca-perbaikan agar tim bisa memastikan akar masalah benar-benar hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun indikator verifikasi keberhasilan jangka pendek dan menengah untuk tiga kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Baut: pengecekan *torque stripe* dan *audit torque* sampel; Bantalan: uji ISO 4406 pada `100` jam dan tren getaran BPFO/BPFI; Poros: ukur *radius gauge* pra-pasang + *laser alignment* + inspeksi MT saat *overhaul*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip tutup buku: tindakan perbaikan belum dinyatakan efektif sebelum minimal satu siklus verifikasi data lulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pantau: (1) tetapkan nilai batas lulus kuantitatif; (2) jadwalkan tanggal pemeriksaan ulang; (3) catat hasilnya di kartu riwayat mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus bantalan baru dinyatakan tuntas secara teknis setelah dua kali uji oli berturut-turut (`100` dan `500` jam) konsisten mencatat kode `≤16/14/11` tanpa lonjakan unsur `Si` dan `Fe`. Latihan: Tentukan indikator verifikasi paling tepat untuk mengecek keberhasilan perbaikan *fillet* poros `1000` jam pasca-pemasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membangun dasbor digital CMMS penuh (ranah Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil analisis ke operasi pemeliharaan harian di Bab 12. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup tiket investigasi tepat saat mesin kembali menyala tanpa pernah mengecek data kondisi pasca-perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Rekomendasi Teknis Terukur yang Dapat Dijalankan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah temuan analisis panjang menjadi butir tindakan spesifik, terukur, dan memiliki kriteria terima jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengubah saran kabur menjadi kalimat spesifikasi rekayasa operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan redaksi lemah ('kencangkan lebih baik', 'jaga kebersihan oli', 'perhalus *fillet*') terhadap redaksi terukur lengkap dengan angka, standar, dan metode verifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Formula kalimat tindakan: `[Komponen] + [Aksi Spesifik] + [Target Angka/Standar] + [Metode Verifikasi]`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tulis: (1) periksa apakah kalimat memuat angka jelas; (2) cantumkan standar acuan; (3) pastikan teknisi lapangan dapat mengujinya dengan alat yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ganti frasa lemah 'baut harus dikencangkan lebih rapi' menjadi 'baut M12×1,75 kelas 10.9 (ISO 898-1) dilumasi MoS2 ($K=0{,}15$), dikencangkan metode *torque-angle* ke target $F_i = 50\text{ kN}$, verifikasi tanda cat saksi'. Latihan: Ubah saran kabur 'perbaiki kondisi oli gearbox' menjadi dua kalimat tindakan terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis dokumen SOP lengkap departemen perawatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keluaran puncak sintesis menuju pelajaran pencegahan Bab 12. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan rekomendasi generik seperti 'tingkatkan kesadaran operator' yang tidak dapat diukur maupun diaudit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pelajaran Pencegahan untuk Tim Pemeliharaan dan Pengawas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan hasil forensik tiga studi kasus menjadi daftar periksa pencegahan praktis untuk teknisi perakitan, mekanik pemeliharaan, dan pengawas bengkel tanpa masuk ke implementasi RCM pabrik.</p>
  <details>
  <summary><h3>A. Disiplin Perakitan Baut: Pelumasan, Urutan Silang, dan Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan lapangan singkat untuk menjaga akurasi *preload* pada sambungan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan empat aturan kunci perakitan baut kritis yang langsung mencegah kegagalan lelah.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan pelumas sesuai spesifikasi ($K$ terkontrol); urutan pengencangan pola silang bertahap (`30% → 70% → 100%`); kalibrasi berkala kunci torsi; larangan menggunakan ulang baut lelah bekas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kalibrasi alat torsi umum: tiap `6–12` bulan atau setiap `5000` siklus pakai (mana yang lebih dulu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah lapangan: (1) bersihkan ulir bebas karat/cat; (2) lumasi konsisten; (3) kencangkan bertahap pola bintang/silang; (4) berikan *torque stripe*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada flens melingkar 8 baut, mengencangkan searah jarum jam langsung ke 100% torsi menyebabkan flens miring sehingga baut pertama kehilangan *preload* saat baut kelima dikencangkan; pola silang bertahap meratakan kompresi paking. Latihan: Mengapa baut M20 bekas dari flens yang salah satu bautnya putus lelah sebaiknya diganti satu set penuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual sistem manajemen RCM (cakupan Rekayasa Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 2–4 secara langsung ke lantai kerja. Sumber: ISO 898-1 (2013); Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut kritis memakai kunci impak udara (*impact wrench*) tanpa kendali torsi atau verifikasi akhir.</p>
  </details>
  <details>
  <summary><h3>B. Disiplin Penanganan Pelumas dan Bantalan Baru</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan prinsip kebersihan ISO 4406 menjadi kebiasaan harian penyimpanan, pemasangan, dan pengisian oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar cek kebersihan 5 butir untuk mencegah *flaking* akibat kontaminasi.</p>
  <h4>Poin bahasan</h4>
  <p>Penyimpanan bantalan mendatar dalam kemasan tertutup; penggunaan *induction heater* (`≤110 °C`); wadah pengisian oli bersih berpenutup dan disaring (*filtered transfer*); pemeriksaan visual *breather* dan *seal*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Oli baru dari drum segel pabrik sekalipun sering berada di kode ISO `20/18/15`, sehingga tetap perlu disaring sebelum masuk *gearbox* presisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah harian: (1) lap bersih area sekitar tutup pengisian oli sebelum dibuka; (2) gunakan pompa transfer berfilter `≤10 µm`; (3) catat tanggal penggantian *desiccant breather*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kebiasaan menuang oli memakai corong plastik berdebu yang tergeletak di lantai bengkel langsung mendorong kode ISO 4406 oli segar melampaui batas `20/18/15` sebelum mesin mulai berputar. Latihan: Mengapa kemasan bantalan baru baru boleh dibuka tepat satu menit sebelum pemasangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain gudang pelumasan pabrik berskala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 5–7 ke aktivitas pemeliharaan rutin. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap oli baru dari drum langsung bersih sempurna tanpa pernah melakukan penyaringan ulang saat pengisian.</p>
  </details>
  <details>
  <summary><h3>C. Disiplin Kontrol Bengkel untuk Poros dan Komponen Berputar</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan pengawasan cepat saat mengirim atau menerima poros dari bengkel bubut/reparasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memeriksa tiga titik kritis poros hasil permesinan sebelum dipasang kembali ke mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan jari-jari *fillet* (*radius gauge*); pengecekan visual kehalusan *fillet* bebas alur pahat dalam; larangan tegas praktik las timbun tanpa prosedur rekayasa; verifikasi *laser alignment* saat perakitan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar kehalusan *fillet* kritis umumnya $R_a \le 0{,}4\text{–}0{,}8\,\mu\text{m}$ tanpa tanda *chatter* atau *undercut*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah terima barang: (1) ukur diameter dudukan; (2) ukur *fillet* dengan *radius gauge* sesuai gambar; (3) periksa *runout* total poros dengan *dial indicator*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemeriksaan `2` menit menggunakan *radius gauge* di meja terima barang dapat menyelamatkan pabrik dari kerusakan poros `d=45 mm` dan waktu henti produksi berhari-hari akibat *fillet* tajam `0,8 mm`. Latihan: Sebutkan dua pertanyaan wajib yang harus dijawab pengawas saat mekanik mengusulkan 'las timbun saja dudukan bantalan yang aus'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis instruksi kerja permesinan CNC penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 8–10 ke pengendalian kualitas bengkel. Sumber: Budynas & Nisbett (2020); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang poros baru hasil bubut luar hanya dengan melihat sekilas tanpa pernah mencocokkan jari-jari *fillet* ke gambar kerja.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Efektif Temuan Kegagalan ke Tim Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah laporan forensik kaku menjadi pengarahan singkat (*toolbox talk*) `10` menit yang mudah diingat teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang satu sesi *toolbox talk* berbasis foto bukti fisik tanpa budaya saling menyalahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan belajar dari bukti (bukan mencari kambing hitam); memperlihatkan perbandingan nyata benda gagal vs benda benar (misal baut berkarat vs berpelumas, *fillet* `0,8 mm` vs `3,0 mm`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip budaya mutu: koreksi sistem dan prosedur agar siapa pun yang bekerja berikutnya tetap terlindungi dari kesalahan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sesi `10` menit: (1) tunjukkan komponen patah nyata; (2) jelaskan satu mekanisme fisik sederhana; (3) demonstrasikan satu kebiasaan pencegahan wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memperlihatkan dua potong baja ber-radius `0,8 mm` dan `3,0 mm` berdampingan saat *toolbox talk* membuat operator bubut langsung memahami bahaya takik tajam jauh lebih efektif daripada membaca memo teks 5 halaman. Latihan: Susun poin utama `3` kalimat untuk menjelaskan kepada teknisi mengapa baut kelas `10.9` kering lebih cepat putus lelah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi organisasi atau kepemimpinan SDM.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan hasil investigasi benar-benar mengubah kebiasaan kerja. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarsipkan laporan investigasi sebagai dokumen rahasia manajemen sehingga kesalahan perakitan yang sama terulang di *shift* lain.</p>
  </details>
  <details>
  <summary><h3>E. Menangkap Gejala Dini Saat Inspeksi Harian (Ronde Operator)</h3></summary>
  <p><strong>Catatan:</strong> Melatih mata dan telinga operator untuk mengenali tanda awal sebelum kegagalan membesar menjadi patah fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghubungkan tiga gejala indrawi lapangan dengan tindakan eskalasi dini yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Baut: garis *torque stripe* bergeser atau bunyi berderak logam; Bantalan: suara mendesis/gemuruh naik + suhu rumah bantalan meningkat + rembesan oli di *seal*; Poros: getaran abnormal pasca-perbaikan/bongkar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga level respons: catat & pantau (perubahan kecil), jadwalkan inspeksi (tren naik jelas), hentikan aman (suhu/getaran lonjak tajam atau baut putus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inspeksi: (1) periksa secara konsisten pada titik ukur yang sama; (2) bandingkan dengan baseline sehat; (3) eskalasi ke tim keandalan sebelum melewati ambang rusak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator yang melihat rembesan debu bercampur oli di sekitar *seal* *gearbox* dan segera melaporkannya memungkinkan penggantian *seal* murah pada jadwal *shutdown* akhir pekan, mencegah masuknya silika yang menghancurkan bantalan utama. Latihan: Apa tindakan pertama yang tepat jika operator menemukan satu garis *torque stripe* baut flens bergeser `15°`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan strategi pemeliharaan prediktif berbasis sensor otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri bagian pelajaran pencegahan lapangan sebelum masuk Bab 13–15. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuruh mesin terus beroperasi meski terdengar bunyi gemuruh bantalan baru karena mengejar target produksi harian.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Terpadu Pencegahan Tiga Komponen Kritis</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh kendali teknis dari tiga studi kasus dalam satu tabel daftar cek ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan satu halaman daftar cek terpadu untuk audit ringan rakitan mesin berputar.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan 3 blok (Baut Utama, Bantalan Gelinding, Poros Bertingkat) masing-masing 4 titik cek kuantitatif dan tanda lulus/gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang lulus minimum: 100% titik kritis (kelas baut, pelumasan, target ISO 4406, *radius fillet*, *alignment*) wajib terverifikasi sebelum *start-up*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: isi saat *overhaul* selesai, tandatangani pelaksana dan pemeriksa, dan simpan sebagai lampiran riwayat mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris cek poros berbunyi `Jari-jari fillet sesuai gambar kerja (±0,2 mm) — terukur dengan radius gauge sebelum perakitan`; baris baut `Torsi/sudut sesuai kelas 10.9 & pelumas MoS2`. Latihan: Tambahkan satu butir cek wajib untuk motor listrik berpenggerak VFD guna mencegah erosi listrik bantalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit K3 atau izin kerja bertegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat kerja siap pakai bagi tim pemeliharaan dan pengawas. Sumber: ISO 898-1 (2013); ISO 15243 (2017); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui daftar cek secara massal tanpa benar-benar mengukur parameter yang tertulis di kolom verifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kegagalan Berantai: Interaksi Baut, Bantalan, dan Poros</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana satu kegagalan lokal pada satu komponen (misal baut longgar atau bantalan terkelupas) memicu kerusakan berantai pada komponen pasangannya sehingga analis harus berhati-hati menetapkan akar primer.</p>
  <details>
  <summary><h3>A. Rantai Domino: Baut Pondasi Longgar Menuju Kerusakan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana hilangnya *preload* baut fondasi atau rumah bantalan menggeser keselarasan poros dan membebani bantalan secara ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menelusuri apakah *flaking* bantalan sebenarnya dipicu oleh baut penahan yang kendur lebih dulu.</p>
  <h4>Poin bahasan</h4>
  <p>Baut kaki motor/gearbox kendor → peningkatan amplitudo getaran *soft foot* → ketidaksejajaran kopling → beban tepi dan *edge loading* pada rol bantalan → pengelupasan dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah waktu: jejak *fretting* atau keausan lobang baut yang lebih tua menandakan pelonggaran terjadi lebih awal sebelum kawah *spall* terbaru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah urut: (1) periksa seluruh baut penahan dan *baseplate* sebelum memvonis bantalan; (2) cocokkan umur relatif jejak aus; (3) tulis diagram urutan kejadian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila satu sisi kaki *gearbox* menunjukkan celah *soft foot* `0,25 mm` dengan baut kendor berbubuk karat *fretting* merah dan bantalan sisi tersebut mengalami *edge spalling* berat, maka baut/keselarasan kaki adalah pemicu primer sebelum *flaking*. Latihan: Sebutkan satu pengukuran sederhana saat *overhaul* untuk memastikan tidak ada *soft foot* sebelum mengencangkan baut fondasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis dinamika getaran struktur pondasi beton penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan pembaca agar tidak mengisolasi satu komponen seperti silo terpisah. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti bantalan yang rusak berulang setiap enam bulan tanpa pernah mengecek apakah baut dudukan *baseplate* masih kencang dan rata.</p>
  </details>
  <details>
  <summary><h3>B. Rantai Domino: Bantalan Terkelupas Menuju Patah Poros</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana peningkatan panas, getaran, dan tahanan putar akibat bantalan macet mengirim beban kejut ke *fillet* poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan retak poros yang dimulai sebelum bantalan gagal dari retak poros akibat macetnya bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Bantalan *seized* (macet mendadak) → lonjakan torsi pengereman ekstrem → puntiran/patah geser spiral `45°` pada poros atau *slip* cincin dalam yang menggores tajam dudukan *fillet*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Petunjuk urutan: patah akibat bantalan macet mendadak umumnya berupa patah torsi cepat berzona *dimple*/kasar besar, bukan retak lelah perlahan dengan banyak *beach marks*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bedah: (1) cek warna biru panas (*temper tint*) pada cincin bantalan dan dudukan poros; (2) ukur arah sudut patahan poros; (3) periksa rasio luas zona lelah terhadap zona patah akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poros yang menunjukkan pita biru gosong pada dudukan bantalan diikuti patahan kasar spiral `45°` tanpa *beach marks* membuktikan poros dipaksa berhenti mendadak oleh bantalan macet, bukan lelah jangka panjang karena *fillet*. Latihan: Bagaimana jejak visual poros bila skenarionya terbalik (poros retak perlahan dulu lalu getarannya menghancurkan bantalan)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung dinamika momen inersia pengereman transien.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5–7 (bantalan) langsung dengan Bab 8–10 (poros). Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat poros patah dan bantalan hancur lalu langsung menuduh 'baja poros kurang kuat' tanpa memeriksa jejak panas macet dari bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Rantai Domino: Retak Poros Menuju Putus Baut Kopling</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana lenturan poros yang sudah retak menciptakan goyangan eksentrik yang segera memutus baut kopling flens.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali tanda *radial/axial runout* akibat retak poros sebagai pemicu kelelahan baut kopling.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan kekakuan lokal poros akibat retak → defleksi radial besar tiap putaran → beban lentur siklik berlebih pada baut kopling flens → baut putus beruntun sebelum poros terbelah dua.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda khas: baut kopling putus asimetris di satu sisi sudut atau disertai *witness marks* geser pada lubang baut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) putar poros pelan dengan *dial indicator* bila baut kopling putus tanpa alasan jelas; (2) lakukan MT/PT pada bahu *fillet* terdekat sebelum mengganti baut kopling saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika `4` dari `8` baut kopling putus lelah setelah `2` minggu diganti, pemeriksaan MT pada poros mengungkap retak lelah melingkar sedalam `12 mm` di dekat *fillet* dudukan bantalan yang membuat poros melengkung tiap putaran. Latihan: Mengapa pemeriksaan MT pada poros wajib dilakukan setiap kali terjadi kasus putus baut kopling berulang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kekakuan lentur poros retak bernafas (*breathing crack*).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan ketiga komponen dalam satu siklus kegagalan penuh. Sumber: ASM Handbook Vol. 11 (2021); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti baut kopling yang putus tanpa pernah memeriksa kelurusan dan retak tersembunyi pada poros penggeraknya.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Memisahkan Kerusakan Primer dari Kerusakan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode sistematis berbasis usia jejak aus, panas, korosi, dan fraktografi untuk menentukan urutan kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengurutkan minimal tiga bukti fisik dari kejadian paling awal hingga kejadian paling akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator kronologi: derajat oksidasi/karat di permukaan retak (lebih tua = lebih gelap); permukaan *rubbing/smearing* pada patahan lama yang saling bergesekan; ada tidaknya deformasi plastis tajam pada kerusakan akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip 'lapisan jejak': kerusakan sekunder sering menimpa dan menghancurkan sebagian bukti kerusakan primer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah urut: (1) kumpulkan seluruh pecahan tanpa dibuang; (2) kelompokkan berdasarkan tingkat oksidasi dan keausan gesek; (3) susun garis waktu logis sebelum mengambil kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu kegagalan *gearbox*, bagian *fillet* poros memperlihatkan zona lelah tua berkarat gelap, sementara pecahan gigi dan *spall* bantalan tampak mengilap segar; ini membuktikan retak poros mendahului kehancuran bantalan dan roda gigi. Latihan: Mengapa retak lelah yang terendam oli mesin tetap dapat terlihat lebih gelap daripada zona patah akhir yang baru putus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kimia penanggalan oksida XPS.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih nalar kronologi forensik bagi Bab 14–16. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komponen yang paling hancur berkeping-keping selalu merupakan titik awal penyebab kegagalan.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan Bias Konfirmasi dalam Investigasi Multi-Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mewaspadai kecenderungan manusia menyalahkan penyebab favorit sebelum seluruh bukti diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan satu teknik *red-team check* sederhana untuk menguji kesimpulan sementara.</p>
  <h4>Poin bahasan</h4>
  <p>Bias paling sering: bias ketersediaan ('bulan lalu juga baut yang kendor'), bias menyalahkan vendor ('merek baru pasti jelek'), dan bias berhenti dini setelah menemukan satu gejala.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pembuktian silang: hipotesis utama wajib bertahan setelah kita sengaja mencari bukti yang dapat **membantahnya**.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) tulis kesimpulan sementara; (2) tuliskan 2 bukti apa yang *seharusnya* ada jika kesimpulan itu benar; (3) cek apakah bukti itu benar-benar muncul di sampel fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila investigator menduga 'baut patah karena mutu baja jelek', ia harus mencari bukti kekerasan di bawah `320 HV` atau mikrostruktur buruk; jika uji lab justru menghasilkan `348 HV` bersih, ia wajib membuang dugaan awal dan beralih memeriksa *preload*. Latihan: Sebutkan satu bias yang muncul jika analis tidak pernah membaca riwayat perawatan mesin sebelum menulis laporan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori psikologi kognitif secara akademik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga objektivitas ilmiah saat menyusun laporan resmi di Bab 14. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penyebab kerusakan hanya dalam `5` menit di ruang rapat berdasarkan pengalaman kasus lain tanpa memotong dan menguji sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menyusun Laporan Analisis Kegagalan yang Dapat Diaudit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan laporan teknis singkat namun lengkap agar setiap kesimpulan mengenai baut, bantalan, maupun poros dapat ditelusuri kembali ke foto, angka pengujian, dan standar acuan.</p>
  <details>
  <summary><h3>A. Struktur Laporan Satu Hingga Lima Halaman untuk Kasus Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan susunan laporan forensik yang ringkas bagi manajer namun tetap padat bukti bagi insinyur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun kerangka laporan analisis kegagalan berurutan dari ringkasan eksekutif hingga rekomendasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian wajib: (1) Ringkasan eksekutif, (2) Kronologi & data operasi, (3) Pengamatan visual/fraktografi, (4) Hasil uji lab & standar, (5) Analisis akar masalah (termasuk hipotesis yang ditolak), (6) Rekomendasi terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kejelasan: setiap klaim di ringkasan eksekutif harus merujuk nomor foto, tabel data, atau persamaan pada isi laporan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tulis: (1) susun data fakta dan foto terlebih dulu; (2) tarik kesimpulan hanya dari fakta tersebut; (3) tulis ringkasan eksekutif paling akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan kasus baut M12 menempatkan foto zona lelah `70%` di Gambar 3, hasil uji `348 HV` di Tabel 2, perhitungan $P_0 < P$ di Lampiran A, lalu merangkum akar masalah dalam `3` kalimat tegas di halaman pertama. Latihan: Mengapa bagian 'hipotesis yang sudah diperiksa dan ditolak' penting dicantumkan di laporan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format dokumen hukum pengadilan (*litigation report*).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh bukti kasus Buku 57 ke dokumen kerja nyata. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan opini pribadi dan spekulasi tanpa label jelas di dalam bagian data pengamatan faktual.</p>
  </details>
  <details>
  <summary><h3>B. Standar Penyajian Foto Makro, SEM, dan Skala Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan foto bukti dalam laporan selalu tajam, memiliki penggaris/skala jelas, dan mudah ditafsirkan pembaca lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan satu halaman panel foto bukti yang informatif dan dapat diverifikasi ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan wajib foto: skala ukuran (`mm` atau `µm`), panah penunjuk arah retak/titik inisiasi, kode orientasi posisi jam, dan keterangan pencahayaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterangan foto (*caption*) efektif menyebut: apa objeknya, perbesaran/skala, lokasi spesifik, dan satu temuan teknis utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dokumentasi: (1) selalu letakkan penggaris/stiker skala sejajar bidang fokus; (2) tambahkan panah putih/merah kontras; (3) hindari pemotongan ekstrem tanpa foto konteks utuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Caption buruk: 'Bantalan rusak'. Caption baik: 'Cincin dalam bantalan 52100, posisi pukul 6, perbesaran 40× (skala 200 µm): tampak 4 dent kontaminasi berbingkai mengilap (panah kuning) yang memicu kawah spalling dangkal ke arah gelinding'. Latihan: Perbaiki caption buruk 'Baut patah dilihat dari atas' menjadi caption teknis lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teknik penyuntingan gambar ilmiah tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas visual pelaporan untuk ketiga studi kasus Buku 57. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunggah foto kamera ponsel buram tanpa penggaris skala sehingga analis lain tidak bisa memperkirakan ukuran kawah atau *fillet*.</p>
  </details>
  <details>
  <summary><h3>C. Menulis Kalimat Kesimpulan Berbasis Bukti dan Tingkat Kepastian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas antara fakta yang terukur, kesimpulan terkonfirmasi, dan kemungkinan yang belum diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun pernyataan kesimpulan yang jujur tentang batas bukti tanpa menyembunyikan ketidakpastian.</p>
  <h4>Poin bahasan</h4>
  <p>Kata kerja presisi: 'terkonfirmasi' (didukung data lab langsung), 'sangat mungkin' (didukung kuat tapi 1 data operasi hilang), 'belum dapat disingkirkan' (data tidak tersedia).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala bukti: tidak boleh menaikkan status 'diduga' menjadi 'dipastikan' tanpa data pengukuran penunjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sunting: (1) tinjau ulang tiap kalimat sebab-akibat; (2) cek apakah buktinya langsung atau tidak langsung; (3) nyatakan data apa yang masih kurang bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tidak ada sampel oli lama yang tersisa tetapi ratusan *dent* berspektrum `Si–O` ditemukan di dalam lintasan bantalan, kalimat tepat adalah: 'Kontaminasi partikel silika keras terkonfirmasi sebagai pemicu *flaking*; namun titik masuk pastinya (*seal* vs *breather*) perlu diverifikasi ulang pada *housing*'. Latihan: Tandai klaim berlebihan pada kalimat 'Pasti operator lupa melumasi baut sehingga seluruh pabrik berhenti'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis statistik ketidakpastian pengukuran GUM penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertahankan integritas profesional laporan rekayasa. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata mutlak '100% pasti' untuk menyimpulkan kesalahan manusia ketika bukti kunci di lapangan sudah dibuang.</p>
  </details>
  <details>
  <summary><h3>D. Menautkan Rujukan Standar Resmi Secara Akurat di Laporan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap kriteria lulus/gagal dalam laporan merujuk nomor standar, tahun edisi, dan klausul yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memformat sitasi standar ISO 898-1, ISO 15243, dan buku pegangan secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Penulisan lengkap: `ISO 898-1:2013` (bukan sekadar 'standar baut'), `ISO 15243:2017` (bukan 'katalog bantalan'), `ISO 4406` (kode kebersihan oli), dan edisi buku `Budynas & Nisbett (2020)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencantuman tahun edisi mencegah salah baca bila suatu nilai batas diperbarui pada edisi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) pastikan nomor standar sama di seluruh paragraf; (2) pastikan rentang angka (`320–380 HV`, `60–65 HRC`, `260–300 HBW`) persis berasal dari dokumen acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kekerasan inti baut terukur `348 HV` memenuhi rentang kelas `10.9` sesuai ISO 898-1:2013 (`320–380 HV`)'. Latihan: Mengapa merujuk 'ISO 15243:2004' tanpa memeriksa pembaruannya ke `ISO 15243:2017` dapat menimbulkan perbedaan istilah submode kerusakan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjadi panduan legal paten atau kepatuhan regulasi ekspor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketertelusuran standar di seluruh laporan Bab 14–16. Sumber: ISO 898-1 (2013); ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'sesuai standar internasional' tanpa menyebut kode dan tahun standar apa yang digunakan.</p>
  </details>
  <details>
  <summary><h3>E. Menutup Laporan dengan Matriks Tindakan (Who, What, Target, Verify)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah daftar saran menjadi rencana tindak lanjut berpenanggung jawab dan ber-target angka terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengisi satu tabel tindak lanjut 4 kolom untuk memastikan rekomendasi benar-benar ditindaklanjuti.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom wajib: Tindakan Spesifik (Desain/Material/Proses/Inspeksi), Nilai Target Terukur, Metode Verifikasi, dan Batas Waktu/Jendela *Overhaul*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran keberhasilan: setiap baris rekomendasi wajib terhubung ke satu akar masalah di pohon 5-Why.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah susun: (1) urutkan tindakan paling cepat dan berdampak besar di atas; (2) tetapkan ukuran lulus kuantitatif; (3) cantumkan tindak lanjut verifikasi `100–1000` jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris rekomendasi kasus poros: `Perbaiki radius fillet ke 3,0 ± 0,2 mm & poles Ra ≤ 0,4 µm | Verifikasi: radius gauge + uji MT bebas retak sebelum rakit | Jadwal: sebelum start-up unit cadangan`. Latihan: Buat satu baris tabel tindak lanjut untuk temuan kode oli `ISO 4406: 22/20/17`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manajemen jadwal proyek pabrik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keluaran operasional terakhir dari siklus investigasi kasus. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan hanya dengan daftar saran panjang tanpa kejelasan siapa yang memverifikasi dan bagaimana cara mengukurnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Diagnostik Kuantitatif Tiga Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian soal perhitungan terapan lengkap agar pembaca menguasai ulang kalkulasi cepat beban baut, umur bantalan, konsentrasi tegangan poros, dan kebersihan oli di lapangan.</p>
  <details>
  <summary><h3>A. Latihan Hitung Kasus Baut: Preload, Faktor K, dan Separasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca menghitung perubahan $F_i$, $P_0$, dan amplitudo tegangan $\sigma_a$ pada skenario baut M20 kelas 10.9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan perhitungan lengkap beban baut M20 untuk mengecek risiko lelah akibat kurang *preload*.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: baut M20 ($d=0{,}020\text{ m}$, $A_s = 245\text{ mm}^2$), kelas `10.9` ($S_p = 830\text{ MPa}$), $C=0{,}25$, beban luar siklik `0–80 kN`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan utama: $F_p = S_p A_s$; $F_i = T / (K d)$; $P_0 = F_i / (1-C)$; $\sigma_a = \Delta F_b / (2 A_s)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung $F_p$ dan target $70\%$ $F_p$; (2) hitung $F_i$ aktual bila ditorsi kering ($K=0{,}28$) pada torsi yang dirancang untuk $K=0{,}15$; (3) cek apakah flens terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: $F_p = 830 \times 245 = 203{,}4\text{ kN}$; target $F_i = 0{,}70 \times 203{,}4 = 142{,}4\text{ kN}$. Dengan $K=0{,}15$, torsi desain $T = 0{,}15 \times 142400 \times 0{,}020 = 427\text{ N}\cdot\text{m}$. Bila dipasang kering ($K=0{,}28$) pada `427 N·m`, $F_i$ jatuh ke $76{,}3\text{ kN}$! Ambang pemisahan $P_0 = 76{,}3 / 0{,}75 = 101{,}7\text{ kN}$ (masih rapat, namun marginnya tinggal `27%` dibanding `137%` saat terlumasi!). Latihan: Hitung $P_0$ bila torsi turun lagi ke `300 N·m` kering ($K=0{,}28$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek beban geser melintang tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penguasaan persamaan inti Bab 2. Sumber: ISO 898-1 (2013); Budynas & Nisbett (2020), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah diameter $d$ dari `mm` ke `m` saat memakai torsi dalam satuan `N·m`.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Hitung Kasus Bantalan: Umur L10h dan Rasio Kode ISO 4406</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca membandingkan umur katalog terhadap realitas lapangan dan kuantifikasi lonjakan partikel oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung rasio umur pakai aktual bantalan rol/bola serta kelipatan pencemaran oli.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: bantalan rol ($p=10/3$), $C=65\text{ kN}$, $P=13\text{ kN}$, $n=1000\text{ rpm}$, gagal pada `600 jam`; kode oli `21/19/16` vs target `15/13/10`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan: $L_{10h} = \frac{10^6}{60 n} (C/P)^{10/3}$; faktor kelipatan partikel $= 2^{\Delta \text{kode}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung $L_{10}$ juta putaran; (2) ubah ke jam $L_{10h}$; (3) hitung persentase umur aktual terhadap $L_{10h}$ dan rasio lonjakan partikel ISO 4406.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: $(65/13)^{10/3} = 5^{3{,}333} = 213{,}7$ juta putaran; $L_{10h} = 10^6 \times 213{,}7 / 60000 = 3562\text{ jam}$. Gagal di `600 jam` berarti hanya `16,8%` dari umur dasar! Selisih kode ISO 4406 sebesar `6` tingkat berarti jumlah partikel sekitar $2^6 = 64\times$ lipat batas target. Latihan: Hitung $L_{10h}$ baru jika beban $P$ diturunkan ke `10 kN`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup faktor koreksi viskositas $a_{ISO}$ penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penguasaan perhitungan inti Bab 5–6. Sumber: ISO 15243 (2017); Budynas & Nisbett (2020), Ch. 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai eksponen $p=3$ (bola) untuk menghitung umur bantalan rol silinder yang seharusnya memakai $p=10/3$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Hitung Kasus Poros: Tegangan Fillet dan Batas Lelah Marin</h3></summary>
  <p><strong>Catatan:</strong> Menguji evaluasi penuh poros bertingkat saat menerima cacat *fillet* maupun setelah diperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung apakah suatu perubahan jari-jari *fillet* cukup mendorong tegangan lelah efektif di bawah $S_e$.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: poros `d=50 mm`, $M=1500\text{ N}\cdot\text{m}$, baja $S_{ut}=960\text{ MPa}$, $q=0{,}84$, *fillet* tajam ($K_t=2{,}70$) vs *fillet* rancangan ($K_t=1{,}75$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan: $\sigma = \frac{32M}{\pi d^3}$; $K_f = 1 + q(K_t - 1)$; $\sigma_{a,\text{eff}} = K_f \sigma$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung $\sigma$ nominal; (2) hitung $K_f$ untuk kedua kondisi *fillet*; (3) bandingkan $\sigma_{a,\text{eff}}$ terhadap estimasi $S_e$ terkoreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: $\sigma = \frac{32 \times 1500}{\pi \times 0{,}050^3} = 122{,}2\text{ MPa}$. Pada *fillet* tajam: $K_f = 1 + 0{,}84(1{,}70) = 2{,}43$, sehingga $\sigma_{a,\text{eff}} = 2{,}43 \times 122{,}2 = 297{,}0\text{ MPa}$! Pada *fillet* rancangan: $K_f = 1 + 0{,}84(0{,}75) = 1{,}63$, sehingga $\sigma_{a,\text{eff}} = 199{,}2\text{ MPa}$ (turun `32,9%`!). Latihan: Bila $S_e = 240\text{ MPa}$, hitung faktor keamanan lelah $n_f = S_e / \sigma_{a,\text{eff}}$ pada kedua kondisi *fillet* tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kontribusi torsi gabungan kecil dalam latihan lentur dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih perhitungan Bab 8 dan Bab 10. Sumber: Budynas & Nisbett (2020), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter dalam `mm` sementara momen dalam `N·m`, menyebabkan kesalahan skala $10^9$ kali.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Hitung Efisiensi Filter dan Ekspansi Pemasangan Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Melatih dua perhitungan praktis harian bengkel terkait filter $\beta_x$ dan pemanasan induksi bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung efisiensi filtrasi oli dan kenaikan suhu pemanasan minimum untuk *interference fit*.</p>
  <h4>Poin bahasan</h4>
  <p>Data soal: filter $\beta_{10} = 75$; poros `d=60 mm`, interferensi `0,025 mm`, koefisien muai termal baja $\alpha = 11{,}5 \times 10^{-6}\text{ /K}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi: $\eta = (1 - 1/\beta_x) \times 100\%$; ekspansi termal: $\Delta d = \alpha d \Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) hitung $\eta$ filter; (2) hitung $\Delta T$ minimum agar lubang cincin mengembang minimal `0,025 mm` ditambah kelonggaran pasang `0,025 mm` (`total 0,050 mm`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh solusi: $\eta = (1 - 1/75) \times 100\% = 98{,}7\%$. Untuk $\Delta d = 0{,}050\text{ mm}$, dibutuhkan $\Delta T = 0{,}050 / (11{,}5 \times 10^{-6} \times 60) = 72{,}5\text{ K}$ (bila suhu ruang `25 °C`, panaskan bantalan hingga `~98 °C`, masih aman di bawah `110 °C`!). Latihan: Berapa $\eta$ untuk filter $\beta_5 = 200$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan penyusutan sementara pendinginan poros memakai nitrogen cair.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih perhitungan praktis dari Bab 7B–7C. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memanaskan bantalan hingga `160 °C` atau lebih karena tidak menghitung $\Delta T$ minimum terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Kuis Cepat Identifikasi Bukti Makro–Mikro (10 Kasus Singkat)</h3></summary>
  <p><strong>Catatan:</strong> Menguji refleks diagnostik pembaca dalam memilih hipotesis utama dari satu kalimat gejala lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan 10 deskripsi gejala cepat ke mode kegagalan atau uji verifikasi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar 10 skenario pendek mencakup: ulir pertama patah *beach marks*, garis gelombang *fluting*, serbuk cokelat *fretting*, `16 ratchet marks`, *dent* bibir mengilap, HAZ biru di poros, kekerasan `245 HV` pada baut `10.9`, dll.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan penilaian: tiap jawaban wajib menyebut (a) dugaan mode primer dan (b) satu uji verifikasi cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah jawab: kerjakan tanpa melihat kembali Bab 3, 6, dan 9; cocokkan alasan verifikasi setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: 'Bantalan motor VFD bising, lintasan berpola garis paralel bergelombang rapi mengilap.' Jawaban tepat: dugaan *electrical erosion/fluting* (ISO 15243); verifikasi keberadaan *grounding brush* poros dan cek tegangan poros. Latihan: Tentukan dugaan dan uji cepat untuk 'baut flens kelas 10.9 patah di akar ulir pertama dengan karat berat di ulir, terukur `352 HV`'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji diagnosis konseptual awal, bukan sertifikasi kompetensi NDT/forensik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan daya ingat lintas ketiga studi kasus sebelum simulasi Bab 16. Sumber: ISO 898-1 (2013); ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab hanya nama mode kerusakan tanpa menyebutkan bukti uji apa yang dipakai untuk memastikannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Skenario Latihan Keputusan Rekayasa Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan pembaca pada enam situasi dilema nyata di pabrik agar mampu menyeimbangkan bukti teknis, biaya perbaikan, keamanan operasi, dan jadwal produksi.</p>
  <details>
  <summary><h3>A. Skenario A: Flens Kompresor Bocor dan 2 Baut Patah Saat Operasi</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan apakah aman mengencangkan ulang baut tetangga untuk mengejar target produksi atau harus berhenti total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun keputusan *stop/go* dan rencana pemeriksaan darurat berbasis risiko kelelahan baut.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi: kompresor bertekanan tinggi kehilangan 2 dari 12 baut M20 kelas `10.9`; beban pada 10 baut tersisa melonjak `20%` ditambah ketidakseimbangan jepitan lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keselamatan: setelah 2 baut patah lelah pada satu flens, baut tetangga yang mengalami kelebihan beban siklik tidak lagi memiliki umur sisa yang terjamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) hentikan mesin secara aman; (2) periksa seluruh 12 baut dan ganti satu set penuh dengan baut baru berpelumas terkontrol; (3) periksa kerataan muka flens.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti hanya 2 baut yang patah lalu membiarkan 10 baut lama berjalan lagi sering memicu patah beruntun dalam hitungan minggu karena retak mikro sudah lahir di ulir tetangga. Latihan: Sebutkan satu parameter dokumen pengadaan yang wajib diperiksa sebelum memasang 12 baut baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan prosedur keselamatan tekanan pabrik resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pelajaran Bab 2–4 pada keputusan krisis lapangan. Sumber: ISO 898-1 (2013); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan kembali mesin bertekanan tinggi hanya dengan menambah torsi pada 10 baut yang masih utuh.</p>
  </details>
  <details>
  <summary><h3>B. Skenario B: Gearbox Baru Gagal 3 Bulan — Klaim Garansi vs Audit Oli</h3></summary>
  <p><strong>Catatan:</strong> Menentukan langkah verifikasi objektif saat manajemen ingin langsung menyalahkan pemasok bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencegah konflik vendor prematur dengan menempatkan uji bukti *dent* dan kode ISO 4406 lebih dulu.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi: *gearbox* pengangkut debu baru berjalan `1800 jam` (umur desain `>20.000 jam`); bantalan rol mengalami *flaking* parah di cincin luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar keadilan teknis: pisahkan cacat pabrik (inklusi/kekerasan salah) dari kontaminasi lingkungan operasi (debu silika masuk lewat *breather*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tindakan: (1) simpan sampel oli dan cincin bantalan utuh sebelum klaim; (2) cek ISO 4406 dan keberadaan *dent*; (3) uji kekerasan 52100 di area sehat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ditemukan kode oli `22/20/17` dengan kandungan `Si` tinggi dan *dent* merata sementara kekerasan `63 HRC` normal, klaim garansi material akan ditolak dan solusi sebenarnya adalah memperbaiki *desiccant breather* serta filtrasi. Latihan: Bukti lab apa yang justru memperkuat klaim bahwa kegagalan memang cacat pabrik?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul hukum kontrak pembelian.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan integritas bukti Bab 5–7. Sumber: ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim bantalan yang sudah dicuci bersih dengan solar ke pemasok sambil membuang seluruh oli lamanya.</p>
  </details>
  <details>
  <summary><h3>C. Skenario C: Poros Patah di Akhir Pekan — Tawaran Las Timbun Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi risiko tawaran bengkel luar yang menjanjikan 'las timbun & bubut selesai dalam 12 jam' vs membuat poros baru dengan *fillet* benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menolak solusi cepat berisiko fatal menggunakan argumen metalurgi dan perhitungan $K_f$.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi: poros `4140` patah di *fillet* `0,8 mm`; bengkel lokal menawarkan menyambung/menimbun las tanpa *preheat* maupun *PWHT* agar mesin bisa jalan Senin pagi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risiko utama: HAZ martensit getas tak-ditemper + tegangan sisa tarik + porositas las pada lokasi tegangan lentur maksimum ($M$ puncak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) tolak perbaikan las pada zona *fillet* berbeban lentur putar tinggi; (2) pesan/bubut poros baru dari batang baja terverifikasi dengan *fillet* `3,0 mm` dan pemolesan halus; (3) audit bengkel bubut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meski solusi las timbun menghemat `3` hari *downtime* awal, probabilitas patah ulang sangat tinggi dalam hitungan hari/minggu dan membawa risiko kerusakan sekunder pada *gearbox* maupun keselamatan operator. Latihan: Di kondisi komponen statis mana perbaikan las timbun masih bisa dipertimbangkan secara aman?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kualifikasi khusus las perbaikan poros turbin dengan *PWHT* terkontrol ketat.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peringatan Bab 9D dan Bab 10. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui las darurat di zona *fillet* utama hanya karena tekanan jadwal produksi tanpa menimbang risiko patah getas sekunder.</p>
  </details>
  <details>
  <summary><h3>D. Skenario D: Memilih Upgrade Material vs Upgrade Proses pada Anggaran Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih alokasi anggaran perbaikan paling efektif untuk ketiga aset pabrik sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun prioritas belanja teknis berdasarkan pengurangan risiko kegagalan tertinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pilihan anggaran terbatas: (a) beli baut `12.9` mahal tanpa pelumas; (b) beli pelumas MoS$_2$ + kalibrasi kunci torsi + *desiccant breather* + *radius gauge* QC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak sistemik: perbaikan kontrol proses/inspeksi pada tiga kasus sekaligus umumnya memberi penurunan kegagalan jauh lebih besar per rupiah dibanding menaikkan kelas baja satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah alokasi: (1) tutupi seluruh akar masalah proses lebih dulu; (2) sisihkan anggaran tersisa untuk peningkatan desain lokal (*seal*, *fillet*, *filter*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan biaya kecil untuk `desiccant breather`, filter $\beta_{10}$, pelumas MoS$_2$, kalibrasi torsi, dan *radius gauge*, pabrik langsung menekan risiko kegagalan pada **seluruh** baut, bantalan, dan poros secara serentak. Latihan: Jelaskan mengapa opsi (a) justru berpotensi menambah kasus patah getas akibat hidrogen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun angka anggaran keuangan spesifik perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hierarki biaya-efektivitas Bab 11B. Sumber: Budynas & Nisbett (2020); ISO 898-1 (2013); ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran perawatan untuk membeli komponen cadangan berkelas eksotis tanpa menutup jalur masuk debu atau kesalahan bubut.</p>
  </details>
  <details>
  <summary><h3>E. Skenario E: Audit Ulang Unit Identik Sebelum Gagal (Fleet Check)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satu kejadian kegagalan menjadi aksi pencegahan proaktif pada mesin sejenis di seluruh pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang rencana inspeksi armada (*fleet check*) cepat setelah satu kasus terkonfirmasi.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep *horizontal deployment* (*yokoten*): jika satu poros dari batch bubut yang sama memiliki *fillet* `0,8 mm`, semua poros dari pemasok/batch tersebut wajib dianggap berisiko!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas armada: periksa unit paling kritis dan berjam operasi tertinggi lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) lacak semua unit dengan batch baut, *gearbox*, atau bengkel bubut sama; (2) lakukan audit sampel torsi/ISO 4406/radius; (3) perbaiki sebelum patah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menemukan *fillet* `0,8 mm` pada Poros #1, audit *fleet check* di gudang suku cadang langsung menemukan `3` poros cadangan lain dari bengkel yang sama yang juga ber-radius `0,8–1,0 mm` sebelum sempat dipasang. Latihan: Buat satu urutan prioritas `3` langkah untuk memeriksa `10` *gearbox* kembar pasca-temuan kontaminasi silika pada Unit #3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem peramalan reliabilitas Weibull skala pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas dampak positif satu laporan investigasi ke seluruh lini produksi. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperbaiki mesin yang sudah patah dan menunggu mesin kembar lainnya ikut patah sebelum bertindak.</p>
  </details>
  <details>
  <summary><h3>F. Skenario F: Simulasi Rapat Tinjauan Manajemen 15 Menit</h3></summary>
  <p><strong>Catatan:</strong> Melatih insinyur menyampaikan temuan tiga studi kasus secara ringkas, jujur, dan persuasif kepada pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyajikan kesimpulan teknis rumit dalam 5 poin kunci bebas jargon berlebihan.</p>
  <h4>Poin bahasan</h4>
  <p>Pesan inti rapat: (1) Apa yang terjadi & dampaknya; (2) Akar masalah fisik terkonfirmasi (beserta 1 bukti visual utama); (3) Apa yang bukan penyebab (menghindari buang biaya); (4) Paket perbaikan & biaya relatif; (5) Indikator verifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kejujuran teknis: nyatakan dengan tenang mana kesimpulan yang terkonfirmasi lab dan mana yang masih perlu tindak lanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah presentasi: batasi slide utama `3–5` lembar berisi perbandingan visual (misal `0,8 mm` vs `3,0 mm`) dan satu tabel tindak lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembuka efektif: 'Material ketiga komponen sesuai standar. Kegagalan dipicu tiga hal yang bisa langsung kita cegah: kurang *preload* baut akibat pemasangan kering, debu silika lewat *breather*, dan radius *fillet* bubut `0,8 mm` (seharusnya `3,0 mm`).' Latihan: Ringkas temuan kasus bantalan menjadi maksimal `40` kata untuk dibaca pimpinan pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik negosiasi anggaran tingkat korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus keterampilan praktis dari investigasi fisik hingga pengambilan keputusan. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca tabel data kimia mentah baris demi baris di rapat manajemen sehingga poin keputusan inti tenggelam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keterhubungan dengan Rumpun Pengujian, Metalografi, dan RCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperjelas batas kompetensi Buku 57 dan memetakan jalan lanjutan menuju Buku 58 (metalografi kuantitatif), Buku 56 (metode investigasi sistematis), serta rumpun Perancangan dan Manajemen Perawatan.</p>
  <details>
  <summary><h3>A. Jembatan Mundur ke Buku 56 (Metode Investigasi Sistematis)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana delapan tahap investigasi di Buku 56 menghidupkan urutan kerja nyata pada ketiga kasus Buku 57.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menautkan setiap tahap studi kasus baut, bantalan, dan poros kembali ke prosedur umum Buku 56.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan: tahap preservasi bukti → Bab 1C; tahap analisis bukti fisik → Bab 3, 6, 9; tahap pohon sebab-akibat → Bab 4B, 7A; tahap pelaporan → Bab 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan komplementer: Buku 56 menyediakan 'kerangka proses', sedangkan Buku 57 menyediakan 'kedalaman kasus fisik'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjau: bila menghadapi komponen baru di luar baut/bantalan/poros (misal sudu turbin), kembalilah ke kerangka kerja umum Buku 56.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghadapi kasus patahnya pegas daun atau poros pompa yang asing, analis tetap dapat menerapkan alur preservasi, dokumentasi orientasi, serta uji kekerasan inti dari Buku 56 sebelum mencari standar komponen spesifiknya. Latihan: Petakan `4` tahap Buku 56 terhadap urutan kerja kasus baut pada Bab 2–4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang isi bab metode umum Buku 56.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat navigasi internal rumpun Pengujian Material dan Analisis Kegagalan. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan khusus untuk baut (seperti faktor $K$) dapat langsung diterapkan secara mentah pada bantalan gelinding atau poros.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan Maju ke Buku 58 (Metalografi Kuantitatif ASTM E112 & E45)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pemeriksaan visual/kualitatif Buku 57 sudah cukup dan kapan analis wajib naik ke pengukuran kuantitatif Buku 58.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali gejala yang membutuhkan rating inklusi ASTM E45 atau pengukuran ukuran butir ASTM E112.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan butuh Buku 58: bila *flaking* bantalan 52100 terjadi **tanpa** *dent* kontaminasi dan dicurigai inklusi oksida internal; bila poros `4140` patah getas dengan butir sangat kasar akibat panas berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi analisis: dari pemeriksaan kualitatif 'ada/tidak cacat makro' menuju kuantifikasi stereologi 'berapa fraksi volume dan peringkat inklusi'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: (1) pastikan kekerasan inti dan bukti operasi normal; (2) jika kecurigaan mengarah ke kebersihan baja cair atau ukuran butir, kirim sampel ke prosedur Buku 58.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus bantalan tanpa bukti *dent* silika dan ISO 4406 bersih (`15/13/10`), langkah lanjutan yang benar adalah menguji rating inklusi ASTM E45 sesuai Buku 58 untuk memeriksa kebersihan baja 52100. Latihan: Sebutkan satu alasan mengapa rating inklusi ASTM E45 tidak perlu dijalankan di tahap awal bila ratusan *dent* silika sudah terlihat jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan metode planimetri Heyn atau tabel perbandingan E112 (milik Buku 58).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan mulus ke buku lanjutan dalam rumpun yang sama. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung meminta uji laboratorium metalografi mahal setiap kali melihat komponen rusak tanpa memeriksa bukti lapangan sederhana lebih dulu.</p>
  </details>
  <details>
  <summary><h3>C. Batas Ranah terhadap Perancangan Mekanikal (Desain Ulang Geometri)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rekomendasi koreksi lokal (seperti mengembalikan *fillet* ke gambar `3,0 mm`) dari perancangan ulang geometri penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali kapan temuan analisis kegagalan harus diserahkan kepada insinyur perancangan mekanikal.</p>
  <h4>Poin bahasan</h4>
  <p>Tanggung jawab analis kegagalan: membuktikan mengapa komponen gagal dan menyarankan arah perbaikan lokal; tanggung jawab desainer mekanikal: menghitung ulang dimensi poros, ketebalan flens, atau perubahan tipe bantalan beserta FEA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Serah terima teknis: lampirkan profil beban aktual, nilai $K_f$, dan batas ruang *housing* sebagai masukan desain ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah batas: jika komponen gagal **meskipun** sudah dibuat 100% sesuai gambar kerja dan dirawat benar, eskalasikan ke tim desain ulang penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus poros `d=45 mm` yang gagal karena `r=0,8 mm` melenceng dari gambar `r=3,0 mm`, cukup kembalikan ke desain asli. Namun bila poros sudah benar `r=3,0 mm` dan tetap retak lelah karena kapasitas produksi pabrik naik `40%`, serahkan perhitungan ulang diameter ke tim Perancangan Mekanikal. Latihan: Sebutkan satu contoh kasus baut yang wajib diserahkan ke desainer flens penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan tertulis di awal berkas Buku 57.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cabang Material dan Metalurgi dengan Konstruksi dan Perancangan Mekanikal. Sumber: Budynas & Nisbett (2020), Ch. 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah diameter poros atau jumlah baut secara sepihak di bengkel tanpa persetujuan analisis tegangan perancang.</p>
  </details>
  <details>
  <summary><h3>D. Batas Ranah terhadap Manajemen Perawatan dan RCM</h3></summary>
  <p><strong>Catatan:</strong> Membedakan identifikasi pelajaran pencegahan teknis dari penyusunan program pemeliharaan pabrik menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyiapkan keluaran analisis kegagalan agar siap dimasukkan ke sistem RCM oleh tim perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Keluaran Buku 57: mode kegagalan (ISO 15243), interval tanda awal, parameter verifikasi (torsi, ISO 4406, *radius gauge*); keluaran tim RCM: penentuan strategi PM/PdM, penjadwalan CMMS, stok suku cadang, dan anggaran tahunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian format: setiap pelajaran pencegahan Bab 12 diformat agar langsung dapat diterjemahkan menjadi tugas pemeliharaan berbasis kondisi (*task*). </p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah serah terima: bagikan kartu kasus Bab 4E, 7E, dan 10E beserta nilai ambang verifikasinya kepada *reliability engineer*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambang teknis `ISO 4406 ≤ 16/14/11` dan pemeriksaan *desiccant breather* dari Buku 57 diteruskan ke tim RCM untuk ditetapkan jadwal inspeksi bulanan di sistem CMMS pabrik. Latihan: Mengapa insinyur kegagalan harus memberikan *nilai ambang angka* dan bukan sekadar kalimat 'rutin cek oli' kepada tim perawatan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi FMECA/RCM penuh (ranah Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cabang Material dan Metalurgi dengan cabang Rekayasa Terapan dan Keandalan. Sumber: ISO 15243 (2017); ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh rekomendasi teknis gagal berjalan hanya karena analis tidak langsung mengubah jadwal CMMS sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sumber Belajar Lanjutan dan Standar Referensi Utama</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca pada referensi resmi terbaru untuk memperdalam analisis kegagalan komponen mekanikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih standar atau bab buku acuan yang tepat saat menghadapi kasus industri baru.</p>
  <h4>Poin bahasan</h4>
  <p>Rujukan inti: *ASM Handbook Vol. 11: Failure Analysis and Prevention* (2021); *ISO 15243:2017* (bantalan); *ISO 898-1:2013* (baut baja); *Shigley's Mechanical Engineering Design* (Budynas & Nisbett, 2020).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keterbaruan: selalu periksa status revisi terakhir standar ISO/ASTM sebelum dipakai dalam audit resmi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rujukan: gunakan ISO 15243 sebagai kamus resmi bantalan, ISO 898-1 untuk verifikasi sifat mekanis baut, dan ASM Vol. 11 untuk panduan fraktografi lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghadapi kerusakan baut `M20` yang tidak lazim pada suhu tinggi, mulailah dari verifikasi kelas `ISO 898-1:2013` (batas suhu ruang) lalu periksa standar pengencang suhu tinggi relevan serta bab *Fastener Failures* di ASM Vol. 11 (2021). Latihan: Sebutkan satu standar yang harus dicek untuk menentukan apakah sebuah bantalan rusak akibat *electrical erosion*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat daftar pustaka lengkap seluruh disiplin Teknik Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan belajar berkelanjutan sebelum penutup Buku 57. Sumber: ASM Handbook Vol. 11 (2021); ISO 15243 (2017); ISO 898-1 (2013); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan potongan gambar blog internet tanpa label skala dan tanpa verifikasi standar resmi untuk menetapkan kesimpulan teknis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Evaluasi Akhir dan Rencana Proyek Audit Komponen Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum kompetensi inti Buku 57 melalui proyek mini audit kegagalan mandiri dan refleksi profesional tentang peran bukti fisik dalam mencegah kecelakaan dan waktu henti industri.</p>
  <details>
  <summary><h3>A. Daftar Cek Penguasaan Kompetensi Akhir Buku 57</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memeriksa sendiri penguasaan konsep, kalkulasi, dan pembacaan bukti pada tiga kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai kesiapan diri pada enam indikator inti analisis kegagalan baut, bantalan, dan poros.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator: (1) hitung $F_i$, $P_0$, faktor $K$ baut; (2) baca proporsi zona lelah vs patah akhir; (3) klasifikasi ISO 15243 & baca ISO 4406; (4) bedakan *dent* kontaminasi dari erosi listrik; (5) hitung $K_f$, $S_e$ *fillet* poros; (6) susun laporan berbukti & matriks perbaikan 4 dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar penguasaan mandiri: mampu menjelaskan alasan teknis di balik tiap keputusan tanpa menghafal rumus secara buta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tinjau: beri tanda cek jujur pada 6 indikator; ulangi subbab terkait jika masih ada perhitungan atau tanda visual yang ragu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pembaca masih bingung membedakan `16 ratchet marks` pada poros dari *striation* mikroskopis SEM, tinjau kembali Bab 3D dan Bab 9A. Latihan: Pilih satu indikator tersulit bagi Anda dan kerjakan ulang contoh hitungnya dengan angka sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan ujian sertifikasi profesional analisis kegagalan.</p>
  <h4>Keterkaitan</h4>
  <p>Meninjau capaian dari Bab 1 hingga Bab 17. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke proyek lapangan tanpa memverifikasi kemampuan dasar membaca batas cakupan dan standar ISO terkait.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Proyek Mini: Bedah Satu Komponen Bekas di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca mempraktikkan alur pengamatan visual, pengukuran geometri, dan hipotesis pada satu komponen gagal nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun laporan singkat 2 halaman lengkap dengan foto berskala dan daftar perbaikan terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Objek pilihan: satu baut patah bekas, satu bantalan bekas berisik/terkelupas, atau satu poros bekas aus/retak yang aman diambil dari kotak besi tua bengkel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format wajib: foto konteks + foto detail berskala, pengukuran kunci (diameter, *radius*, atau kekerasan bila tersedia), hipotesis utama + satu hipotesis pembanding, dan 3 rekomendasi pencegahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) ambil foto sebelum dibersihkan; (2) ukur dimensi relevan; (3) cocokkan gejala terhadap Bab 3/6/9; (4) tulis kesimpulan hati-hati sesuai batas bukti (Bab 14C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek mini pada bantalan pompa air bekas mendokumentasikan karat jarak antar bola (*standstill corrosion*) di sisi cincin bawah, lalu menyarankan perbaikan *seal* air dan pengeringan ruang simpan. Latihan: Pilih satu komponen bekas yang aman diakses dan lengkapi 4 bagian laporan singkatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan pengujian laboratorium SEM merusak bila alat tidak tersedia; nyatakan batas buktinya secara jujur.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teori buku ke pengamatan nyata sehari-hari. Sumber: ASM Handbook Vol. 11 (2021); ISO 15243 (2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kesimpulan 'pasti cacat pabrik' tanpa melakukan satu pun pengukuran atau foto perbandingan.</p>
  </details>
  <details>
  <summary><h3>C. Rubrik Penilaian Mandiri Laporan Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 kriteria objektif untuk menilai kualitas laporan proyek mini maupun laporan kerja nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi apakah sebuah laporan analisis kegagalan layak diterima untuk rapat teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Lima kriteria (bobot merata): (1) Kualitas foto & skala, (2) Akurasi perhitungan & standar, (3) Pemisahan fakta vs dugaan, (4) Kedalaman penolakan hipotesis alternatif, (5) Ketepatan ukuran rekomendasi 4 dimensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai lulus praktis: tidak ada klaim tanpa bukti dan minimal satu hipotesis alternatif telah diuji secara rasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: minta rekan kerja membaca laporan Anda dan tanyakan 'di bagian mana buktinya paling lemah?'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah laporan mendapat nilai tinggi bila dengan jujur menulis 'kadar `Si` oli tidak tersedia karena sampel lama terbuang, sehingga kesimpulan kontaminasi didasarkan pada *dent* mengilap merata'. Latihan: Nilai satu paragraf kesimpulan laporan lama Anda memakai 5 kriteria rubrik ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit akreditasi laboratorium ISO/IEC 17025 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kualitas keluaran Bab 14 dan proyek Bab 18B. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai bagus sebuah laporan hanya karena tebal dan penuh istilah asing meski kesimpulannya tidak didukung foto atau angka.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Berpikir Klasik yang Wajib Ditinggalkan Analis</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan lima jebakan paling sering ditemukan pada investigasi pemula agar tidak terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali dan mengoreksi lima pola pikir keliru selama menyelidiki kerusakan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Lima jebakan: (1) menganggap komponen termahal/terhancur sebagai pemicu utama; (2) menyalahkan baja sebelum cek *preload*/oli/*fillet*; (3) mencuci bukti sebelum difoto; (4) menaikkan kelas baja secara buta (*over-engineering*); (5) menutup kasus tanpa verifikasi data pasca-perbaikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengingat ringkas: di ketiga kasus Buku 57, **disiplin perakitan, kebersihan, dan pemesinan** adalah benteng pertahanan utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah refleksi: jadikan 5 larangan ini sebagai daftar periksa mental sebelum menandatangani laporan kegagalan apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghentikan kebiasaan menggosok permukaan patahan dengan sikat kawat baja sebelum difoto sudah menyelamatkan lebih banyak informasi forensik daripada menambah perangkat mahal di laboratorium. Latihan: Jebakan mana dari kelima butir tersebut yang paling sering Anda jumpai di tempat kerja atau bengkel praktikum?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian etika profesi insinyur secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum peringatan kesalahan umum dari Bab 1–17. Sumber: ASM Handbook Vol. 11 (2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengalaman bertahun-tahun membuat seorang analis kebal terhadap bias konfirmasi dan lompatan kesimpulan.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi Akhir: Mendengarkan Pesan dari Logam yang Gagal</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 57 dengan sudut pandang rekayasa bahwa setiap patahan dan pengelupasan menyimpan jejak sejarah beban, panas, dan disiplin manusia yang dapat dipelajari untuk mencegah kecelakaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merangkum nilai utama analisis kegagalan sebagai investasi keselamatan, keandalan, dan efisiensi industri.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis tiga komponen: baut mengajari disiplin *preload* dan gesekan; bantalan mengajari disiplin kebersihan dan penyegelan; poros mengajari disiplin geometri detail dan inspeksi bengkel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan tambahan; penutup reflektif yang terikat pada praktik lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penutup: simpan kartu kasus Bab 4E, 7E, 10E, serta daftar cek Bab 12F sebagai buku saku kerja saat mendampingi inspeksi *overhaul*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika satu baut M12 putus, satu bantalan 52100 terkelupas, atau satu poros 4140 retak di *fillet*, tujuan akhir insinyur bukanlah mencari siapa yang disalahkan, melainkan membaca bukti fisiknya secara jujur lalu memperbaiki sistem agar mesin berikutnya beroperasi lebih lama dan lebih aman. Latihan: Tulis satu komitmen praktis yang akan Anda terapkan saat merakit atau memeriksa sambungan baut, bantalan, atau poros berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup secara utuh Buku 57 tanpa membuka materi buku baru.</p>
  <h4>Keterkaitan</h4>
  <p>Akhir resmi Blueprint Buku 57 (Rumpun Pengujian Material dan Analisis Kegagalan, Cabang Material dan Metalurgi, Bidang 02 Teknik Mesin). Sumber: ASM Handbook Vol. 11 (2021); ISO 15243 (2017); ISO 898-1 (2013); Budynas & Nisbett (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan kegagalan komponen hanya sebagai rutinitas 'ganti baru lalu jalan lagi' sehingga peluang perbaikan keandalan hilang selamanya.</p>
  </details>
</details>

