<h1>Mekanisme Intermiten: Roda Geneva, Ratchet, dan Mekanisme Pengindeks</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin — Cabang 01. Konstruksi dan Perancangan Mekanikal — Rumpun Kinematika dan Dinamika Mesin — Blueprint Buku 51 (20 bab, 104 subbab).</p>

<p><strong>Batas Cakupan:</strong> Mekanisme intermiten: ratchet dan pawl (gigi searah), roda Geneva (eksternal dan internal) dan mekanisme maltese; mekanisme pengindeks dan star wheel; mekanisme one-way (sprag dan overrunning clutch tingkat pengantar); aplikasi pada indexing rotary table, film projector, dan pengumpan otomatis. TIDAK membahas kontrol servo untuk indexing presisi (milik rumpun PLC, SCADA, dan Otomasi Pabrik), desain pengindeks presisi tinggi (di luar cakupan seri ini), dan tidak membahas sistem otomasi mesin cetak lengkap (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Mabie, H. H., &amp; Reinholtz, C. F. (1987). <em>Mechanisms and Dynamics of Machinery</em> (Ed. 4). Wiley.</li>
<li>Norton, R. L. (2020). <em>Design of Machinery</em> (Ed. 6). McGraw-Hill.</li>
<li>Rattan, S. S. (2014). <em>Theory of Machines</em> (Ed. 4). McGraw-Hill Education.</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (Ed. 5). Oxford University Press.</li>
</ul>

<h2>Daftar Bab Buku 51</h2>

<details>
<summary><h2>Bab 1: Gigi Searah (Ratchet) dan Kait Pengunci (Pawl) pada Gerak Berputar Bertahap</h2></summary>
<p><strong>Catatan:</strong> Pengantar gerak intermiten satu arah melalui geometri gigi ratchet, pawl penggerak, dan pawl penahan.</p>
  <details>
  <summary><h3>A. Anatomi roda ratchet dan pasangan pawl</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan fungsi roda bergigi asimetris, pawl pendorong, dan pawl penahan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi roda bergigi asimetris, pawl pendorong, dan pawl penahan balik.</p>
  <h4>Poin bahasan</h4><p>Profil gigi miring-tegak, sudut dorong, pegas penekan, titik tumpu pawl.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme ratchet dan pawl mengubah gerak osilasi tuas menjadi putaran bertahap searah dengan menahan gerak balik pada setiap akhir langkah (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi urutan: tuas ayun → pawl pendorong mengait gigi → roda maju Δθ = 360°/z → pawl penahan mengunci saat tuas kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda ratchet berjumlah z = 24 gigi menghasilkan langkah nominal Δθ = 360°/24 = 15° per ayunan penuh. Latihan: Tentukan jumlah gigi minimum z bila dibutuhkan langkah indeks tepat 9°.</p>
  <h4>Batas Cakupan</h4><p>Hanya ratchet mekanis penggerak manual atau osilasi engkol; kontrol elektronik dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengumpan otomatis Bab 9 dan ratchet pengaman Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyamaartikan fungsi pawl pendorong dengan pawl penahan sehingga menganggap satu pawl selalu cukup.</p>
  </details>
  <details>
  <summary><h3>B. Syarat geometri penguncian sendiri pawl</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan sudut kemiringan punggung gigi dan arah garis gaya agar pawl tidak melompat keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut kemiringan punggung gigi dan arah garis gaya agar pawl tidak melompat keluar.</p>
  <h4>Poin bahasan</h4><p>Sudut tekan pawl φ, koefisien gesek μ, syarat self-locking tan φ ≤ μ.</p>
  <h4>Definisi &amp; notasi</h4><p>Agar pawl tetap terkunci tanpa tergelincir keluar dari takik gigi, garis kerja gaya kontak terhadap poros pawl harus menciptakan momen penutup yang melawan komponen geser (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur sudut bidang kontak gigi β terhadap radial, cek β terhadap sudut gesek tan⁻¹(μ), dan pastikan pusat ayun pawl berada di sisi luar garis singgung pengunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja kering μ = 0,20, sudut gesek adalah atan(0,20) = 11,3°; gigi dengan kemiringan muka dorong 6° berada di zona aman penguncian. Latihan: Hitung batas sudut muka dorong untuk baja terlumasi μ = 0,10.</p>
  <h4>Batas Cakupan</h4><p>Analisis statika 2D sederhana tanpa lenturan elastis ujung pawl.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi bunyi hentakan dan aus ujung pawl pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membuat muka dorong gigi terlalu miring keluar sehingga pawl terlempar saat beban torsi melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan sudut ayun tuas dengan jumlah gigi terlewati</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung langkah maju per siklus ketika tuas mendorong k gigi sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langkah maju per siklus ketika tuas mendorong k gigi sekaligus.</p>
  <h4>Poin bahasan</h4><p>Langkah busur s = r·ψ, jarak pitch p = 2πr/z, jumlah gigi maju k = floor(ψ·z/360°).</p>
  <h4>Definisi &amp; notasi</h4><p>Tuas ayun harus menempuh sudut sedikit melebihi k kali sudut pitch gigi (k·360°/z) agar pawl sempat jatuh penuh ke lembah gigi berikutnya (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ψ_min = k·(360°/z) + δ_drop, dengan kelonggaran jatuh δ_drop tipikal 2°–4° guna mengkompensasi kelonggaran mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 20 (pitch 18°) dan target maju k = 2 gigi, sudut ayun minimum tuas adalah ψ_min = 2×18° + 3° = 39°. Latihan: Hitung sudut ayun tuas bila z = 30 dan target maju k = 3 gigi dengan δ_drop = 2°.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinamika pantulan pegas pada frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada desain ratchet halus berpegas ganda Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan ψ tepat sama dengan k·360°/z sehingga pawl kadang gagal jatuh ke lembah gigi.</p>
  </details>
  <details>
  <summary><h3>D. Gaya kontak dan tegangan lentur akar gigi ratchet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung gaya tangensial pada gigi dari torsi kerja untuk memastikan kekuatan akar gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya tangensial pada gigi dari torsi kerja untuk memastikan kekuatan akar gigi.</p>
  <h4>Poin bahasan</h4><p>Torsi T, radius pitch r, gaya tangensial F_t = T/r, tegangan lentur Lewis σ = F_t/(b·m·Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan roda ratchet ditentukan oleh beban kejut tangensial pada satu gigi aktif yang memikul seluruh torsi selama langkah dorong (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F_t = T/r, lalu estimasi tebal akar gigi t dan lebar muka b memakai pendekatan balok kantilever σ_b = 6·F_t·h_g / (b·t²).</p>
  <h4>Contoh &amp; latihan</h4><p>Torsi T = 45 N·m pada radius pitch r = 0,06 m menghasilkan F_t = 45/0,06 = 750 N; dengan lengan gigi h_g = 6 mm, lebar b = 15 mm, dan tebal akar t = 8 mm, diperoleh σ_b = 6×750×6/(15×64) = 28,1 MPa. Latihan: Hitung σ_b jika T naik menjadi 60 N·m.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan aproksimasi statik dengan faktor kejut konservatif; analisis FEA di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan beban kejut meja indeks Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membagi beban torsi ke banyak gigi padahal hanya satu pawl yang mendorong.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan dan keterbatasan ratchet dibanding pengindeks lain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang kapan ratchet layak dipakai dibandingkan Geneva atau star wheel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang kapan ratchet layak dipakai dibandingkan Geneva atau star wheel.</p>
  <h4>Poin bahasan</h4><p>Langkah fleksibel, gerak balik nol, kecepatan rendah, kebisingan hentakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ratchet unggul karena biaya rendah dan kemampuan mengubah langkah lewat panjang ayun tuas, tetapi terbatas oleh getaran dan ketelitian posisi (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga parameter: variasi langkah (menang: ratchet), kehalusan percepatan (menang: Geneva/cam), serta ketahanan beban tinggi frekuensi cepat (menang: pengindeks cam).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pengumpan pita kertas berkecepatan 40 langkah/menit dengan variasi langkah 1–3 gigi cocok memakai ratchet 36 gigi dibanding membuat 3 roda Geneva terpisah. Latihan: Pilih antara ratchet atau Geneva untuk meja perakitan 120 siklus/menit berakurasi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual mekanis; tanpa servo motor.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan beban berat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih ratchet untuk aplikasi indeks kecepatan tinggi dengan tuntutan suara halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Roda Geneva (Maltese) Eksternal dan Jumlah Slot terhadap Sudut Indeksnya</h2></summary>
<p><strong>Catatan:</strong> Analisis geometri, rasio gerak-diam, dan hubungan sudut slot pada roda Geneva eksternal.</p>
  <details>
  <summary><h3>A. Geometri dasar roda Geneva eksternal dan syarat pusat sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan jarak sumbu C dan jari-jari roda r_w dari jari-jari pin engkol penggerak R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak sumbu C dan jari-jari roda r_w dari jari-jari pin engkol penggerak R.</p>
  <h4>Poin bahasan</h4><p>Jumlah slot n ≥ 3, sudut setengah langkah β = 180°/n, jarak sumbu C = R / sin(π/n).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada roda Geneva eksternal, pin penggerak harus masuk dan keluar slot secara tangensial terhadap sumbu slot agar tidak terjadi benturan kecepatan awal yang tak terhingga (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan n → hitung β = 180°/n → hitung C = R/sin β → tetapkan jari-jari luar roda r_w = C·cos β (sebelum pemotongan kelonggaran pin).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6 slot dan jari-jari pin R = 40 mm: β = 30°, sin 30° = 0,500, maka jarak sumbu C = 40/0,5 = 80 mm dan r_w = 80×0,866 = 69,3 mm. Latihan: Hitung C dan r_w untuk n = 4 slot dengan R = 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Profil slot diasumsikan lurus radial tanpa koreksi keausan pin.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan Geneva internal pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus C = R + r_w yang salah karena sumbu pin tidak pernah membentuk segitiga siku-siku dengan jari-jari roda.</p>
  </details>
  <details>
  <summary><h3>B. Sudut gerak dan sudut diam penggerak pada Geneva eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan proporsi waktu gerak dan waktu diam untuk satu putaran penuh penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan proporsi waktu gerak dan waktu diam untuk satu putaran penuh penggerak.</p>
  <h4>Poin bahasan</h4><p>Sudut gerak α_gerak = 180°(n−2)/n, sudut diam α_diam = 180°(n+2)/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap putaran engkol 360°, roda Geneva eksternal selalu diam lebih lama daripada bergerak karena nilai (n+2) selalu lebih besar dari (n−2) (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi gerak f_m = (n−2)/(2n) dan fraksi diam f_d = (n+2)/(2n), lalu cek jumlah f_m + f_d = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 slot: α_gerak = 180°(2)/4 = 90° (25% siklus) dan α_diam = 180°(6)/4 = 270° (75% siklus). Latihan: Hitung α_gerak, α_diam, dan fraksi waktu diam untuk n = 5 dan n = 8 slot.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan sudut poros engkol penggerak diasumsikan konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan waktu siklus absolut pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira makin banyak slot n membuat fraksi waktu diam makin besar, padahal justru turun mendekati 50%.</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman slot minimum dan jari-jari cakram pengunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung panjang slot yang dibutuhkan agar pin tidak menabrak dasar slot saat posisi terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang slot yang dibutuhkan agar pin tidak menabrak dasar slot saat posisi terdekat.</p>
  <h4>Poin bahasan</h4><p>Jarak minimum pin ke pusat roda d_min = C − R, panjang slot S = r_w − (C − R) + d_pin/2 + kelonggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika engkol sejajar dengan garis pusat kedua poros, pin berada paling dalam di dalam slot pada jarak C − R dari pusat roda Geneva (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_min = C − R, lalu pastikan kedalaman slot dari tepi luar melebihi r_w − d_min ditambah setengah diameter pin dan ruang bebas 1–2 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva n = 6, R = 40 mm, C = 80 mm, r_w = 69,3 mm, d_pin = 10 mm: d_min = 40 mm → kedalaman slot S ≥ 69,3 − 40 + 5 + 1 = 35,3 mm (pilih 36 mm). Latihan: Tentukan panjang slot minimum untuk n = 4, R = 50 mm, d_pin = 12 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan lengkung cekung cakram pengunci secara CNC.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan fungsi pengunci posisi selama diam pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penambahan jari-jari pin d_pin/2 sehingga ujung pin menekan dasar slot.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan sudut maksimum roda Geneva eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung puncak kecepatan sudut roda saat pin tepat melintasi garis pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung puncak kecepatan sudut roda saat pin tepat melintasi garis pusat.</p>
  <h4>Poin bahasan</h4><p>Rasio kecepatan sudut puncak (ω_w/ω_d)_max = R / (C − R) = sin(π/n) / (1 − sin(π/n)).</p>
  <h4>Definisi &amp; notasi</h4><p>Roda Geneva mencapai kecepatan sudut tertinggi tepat ketika jarak radial pin ke pusat roda bernilai minimum yaitu C − R (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ρ_v = sin(π/n) / (1 − sin(π/n)), lalu kalikan dengan ω_d (rad/s) untuk memperoleh ω_w,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 slot (sin 45° = 0,7071): rasio puncak = 0,7071 / 0,2929 = 2,414; bila penggerak berputar 60 rpm (6,28 rad/s), maka ω_w,max = 15,17 rad/s (144,8 rpm). Latihan: Hitung ω_w,max untuk n = 6 slot pada ω_d = 60 rpm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan pin di dalam dinding slot.</p>
  <h4>Keterkaitan</h4><p>Mendahului analisis percepatan puncak dan beban kejut Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kecepatan sudut roda selalu lebih kecil dari kecepatan sudut penggerak.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh jumlah slot terhadap kehalusan indeksasi eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan trade-off antara n = 3, 4, 6, 8, dan 12 slot pada ruang mesin dan dinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara n = 3, 4, 6, 8, dan 12 slot pada ruang mesin dan dinamika.</p>
  <h4>Poin bahasan</h4><p>n = 3 mengalami percepatan sangat tinggi; n = 6–8 lebih halus namun diameter lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Roda Geneva dengan n = 3 slot praktis jarang dipakai karena puncak kecepatan dan kejutnya terlalu berat, sedangkan n = 6 hingga 8 menjadi kompromi populer di industri (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan n = 3, 4, 6, 8 mencakup sudut indeks, fraksi diam, dan rasio ω_max/ω_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio ω_max/ω_d turun drastis dari 6,46 (n = 3) menjadi 2,41 (n = 4), 1,00 (n = 6), dan 0,62 (n = 8)! Latihan: Jelaskan mengapa n = 6 sering dipilih untuk penggerak ringan dibanding n = 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri eksternal; versi internal dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke latihan desain 8 kedudukan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih n = 3 hanya demi menghemat satu langkah sudut besar tanpa mengecek puncak ω_w.</p>
  </details>
  <details>
  <summary><h3>F. Profil cekungan pengunci dan radius ujung slot roda Geneva</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bentuk busur cekung pengunci dan ujung slot tidak mengganggu pergerakan pin maupun cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bentuk busur cekung pengunci dan ujung slot tidak mengganggu pergerakan pin maupun cakram.</p>
  <h4>Poin bahasan</h4><p>Jari-jari cakram pengunci r_L, kelonggaran 0,05–0,10 mm, radius mulut slot.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri busur cekung di antara dua slot Geneva eksternal harus berimpit dengan lingkaran luar cakram pengunci engkol agar roda tidak bergetar selama fase diam (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jari-jari maksimum cakram pengunci r_L = √(C² − r_w²) − d_pin/2 − kelonggaran (disederhanakan terhadap clearance pin masuk).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 6, R = 40 mm, C = 80 mm, r_w = 69,3 mm: nilai √(C² − r_w²) tepat sama dengan R = 40 mm; dengan d_pin = 10 mm dan jarak aman 2 mm, jari-jari cakram pengunci r_L ≈ 33 mm! Latihan: Taksir r_L bila diameter pin diperbesar menjadi 14 mm.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi geometri slot Bab 2.C.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada pembahasan penguncian Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter cakram pengunci melebihi ruang bebas hingga menabrak mulut slot saat pin masuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Roda Geneva (Maltese) Internal dan Perbandingan Waktu Diamnya terhadap Eksternal</h2></summary>
<p><strong>Catatan:</strong> Analisis roda Geneva internal di mana pin berada di dalam lingkaran roda sehingga rasio gerak-diam berbalik.</p>
  <details>
  <summary><h3>A. Geometri roda Geneva internal dan posisi poros sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan jarak sumbu C dan posisi engkol pada konstruksi Geneva internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak sumbu C dan posisi engkol pada konstruksi Geneva internal.</p>
  <h4>Poin bahasan</h4><p>Poros engkol berada di dalam lingkaran roda, C = R / sin(π/n), sudut gerak α_gerak = 180°(n+2)/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada roda Geneva internal, pin penggerak berputar mengitari sisi dalam slot sehingga sudut gerak engkol selalu lebih besar dari 180° (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan segitiga yang sama untuk C = R/sin(π/n), namun tukar rumus sudut gerak dan diam terhadap versi eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 slot internal: α_gerak = 180°(6)/4 = 270° (75% siklus) dan α_diam = 180°(2)/4 = 90° (25% siklus). Latihan: Hitung sudut gerak dan sudut diam Geneva internal n = 6 slot.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan ruang dalam roda cukup untuk lengan engkol dan bantalan.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung dengan hasil Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai rumus fraksi diam eksternal (n+2)/(2n) untuk menghitung Geneva internal.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan langsung rasio waktu diam internal vs eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi selisih waktu diam antara kedua konfigurasi untuk nilai n yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi selisih waktu diam antara kedua konfigurasi untuk nilai n yang sama.</p>
  <h4>Poin bahasan</h4><p>f_d,eks = (n+2)/(2n) lebih dari 0,5; f_d,int = (n−2)/(2n) kurang dari 0,5; selisih Δf_d = 2/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih fraksi waktu diam antara Geneva eksternal dan internal untuk jumlah slot n yang sama tepat sebesar 2/n siklus (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_d,eks dan f_d,int untuk n yang sama, lalu cek bahwa keduanya berjumlah 1,0 dan berselisih 2/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4 slot: f_d,eks = 75% dan f_d,int = 25%, berselisih 50% (2/4 = 0,50)! Pada n = 8 slot: f_d,eks = 62,5% dan f_d,int = 37,5%, berselisih 25% (2/8). Latihan: Verifikasi Δf_d = 2/n untuk n = 5 slot.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk engkol penggerak berputar seragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar koreksi kesalahan penilaian waktu diam pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua tipe Geneva memberikan waktu diam sama bila jumlah slotnya sama.</p>
  </details>
  <details>
  <summary><h3>C. Rasio kecepatan sudut dan kehalusan gerak Geneva internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan mengapa Geneva internal menghasilkan kecepatan puncak jauh lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa Geneva internal menghasilkan kecepatan puncak jauh lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Jarak minimum berubah menjadi maksimum relatif: (ω_w/ω_d)_max = R / (C + R) = sin(π/n) / (1 + sin(π/n)).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena saat melintasi garis sumbu posisi pin berada di sisi terjauh C + R dari pusat roda, kecepatan sudut puncak Geneva internal selalu lebih kecil dari 0,5 ω_d (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan sin(π/n) ke dalam ρ_v,int = sin(π/n)/(1 + sin(π/n)) lalu bandingkan dengan versi eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 slot internal: ρ_v,int = 0,7071 / 1,7071 = 0,414 (jauh lebih halus daripada 2,414 pada eksternal!). Latihan: Hitung ρ_v,int untuk n = 6 slot dan bandingkan dengan n = 6 eksternal.</p>
  <h4>Batas Cakupan</h4><p>Tanpa mempertimbangkan lenturan poros kantilever roda internal.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan evaluasi beban kejut dan akselerasi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda minus pada penyebut (1 − sin) untuk konfigurasi internal.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan ruang perakitan dan bantalan Geneva internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kendala konstruksi fisik saat memasang roda internal dan pengunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kendala konstruksi fisik saat memasang roda internal dan pengunci.</p>
  <h4>Poin bahasan</h4><p>Penggerak tidak dapat menembus sisi roda, pemasangan kantilever, diameter luar besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun dinamika Geneva internal lebih halus, desainnya membutuhkan dudukan kantilever karena poros roda dan poros penggerak berbagi sisi ruang kerja yang sama (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa panjang poros kantilever, defleksi akibat gaya kontak pin, serta akses pelumasan di sisi dalam mangkuk roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika poros keluaran berdiameter 25 mm harus terhubung ke meja putar di atasnya, roda internal wajib digantung sebagai cincin luar berdiameter lebih dari 180 mm. Latihan: Sebutkan 2 alasan mekanis mengapa Geneva eksternal lebih umum dipakai di meja indeks sederhana.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konseptual konstruksi; desain bantalan lengkap ada di buku Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pemilihan sistem penggerak meja indeks Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Merancang Geneva internal tanpa menyisakan ruang bebas untuk rumah bantalan penggerak.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memilih Geneva internal pada mesin industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan profil siklus kerja yang tepat bagi konfigurasi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan profil siklus kerja yang tepat bagi konfigurasi internal.</p>
  <h4>Poin bahasan</h4><p>Waktu kerja diam singkat, waktu perpindahan panjang dan halus, beban inersia besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Geneva internal ideal untuk mekanisme yang membutuhkan proporsi waktu gerak lebih lama guna meredam inersia beban besar dengan waktu diam pendek (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria keputusan: butuh waktu diam lebih dari 50% → eksternal; butuh waktu diam kurang dari 50% dan gerak sangat lembut → internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pemindah botol cepat yang hanya berhenti 30% siklus untuk penandaan laser cocok memakai Geneva internal n = 5 slot (f_d = 3/10 = 30%). Latihan: Tentukan jumlah slot Geneva internal untuk target waktu diam sekitar 33,3%.</p>
  <h4>Batas Cakupan</h4><p>Di luar kendali servo elektronik.</p>
  <h4>Keterkaitan</h4><p>Menutup pasangan konsep eksternal-internal sebelum beralih ke star wheel Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih Geneva internal untuk stasiun perakitan yang memerlukan 70% waktu diam kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mekanisme Bintang (Star Wheel) dan Pengindeks Cam Globoid Sekilas</h2></summary>
<p><strong>Catatan:</strong> Pengantar alternatif pengindeksan mekanis yang memberikan profil gerak lebih halus dari roda Geneva standar.</p>
  <details>
  <summary><h3>A. Prinsip kerja roda bintang (star wheel) eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana star wheel mengendalikan transisi masuk-keluar pin dengan lebih mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana star wheel mengendalikan transisi masuk-keluar pin dengan lebih mulus.</p>
  <h4>Poin bahasan</h4><p>Cakram bintang, pin akselerasi masuk, busur kecepatan konstan, pin deselerasi keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari Geneva yang percepatannya melompat saat pin masuk slot, star wheel menambahkan profil kurva percepatan di ujung slot agar benturan berkurang (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah satu siklus indeks star wheel menjadi 3 fase: akselerasi bertahap → bagian tengah hampir konstan → deselerasi bertahap hingga diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada star wheel 4 stasiun, lonjakan percepatan awal dapat ditekan lebih dari 40% dibanding Geneva 4 slot eksternal standar (sudut gerak 90°) ketika star wheel dirancang memiliki sudut gerak 180°. Latihan: Jelaskan perbedaan jalur pin saat awal kontak pada star wheel vs Geneva.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar konseptual tanpa penurunan persamaan parametrik profil kurva lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari Geneva Bab 2–3 ke pengindeks cam globoid.</p>
  <h4>Kesalahan umum</h4><p>Menganggap star wheel hanya roda Geneva yang sudut slotnya diperbanyak.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan waktu gerak dan diam pada star wheel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan fleksibilitas pembagian rasio gerak-diam pada star wheel dibanding Geneva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fleksibilitas pembagian rasio gerak-diam pada star wheel dibanding Geneva.</p>
  <h4>Poin bahasan</h4><p>Geneva kaku terhadap n; star wheel dapat mengatur sudut gerak lewat panjang busur penggerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Roda bintang memungkinkan desainer menentukan fraksi waktu indeks secara lebih bebas karena jumlah stasiun keluaran tidak mengunci kaku sudut gerak engkol (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sudut indeks keluaran θ_i = 360°/n, lalu pilih sudut gerak penggerak α_m sesuai batas percepatan izin sebelum menghitung jarak sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mesin butuh 6 stasiun (θ_i = 60°) tetapi hanya memiliki ruang gerak penggerak 150° (bukan 120° seperti Geneva eksternal), star wheel dapat menampung α_m = 150° tersebut. Latihan: Mengapa Geneva eksternal n = 6 tidak bisa diubah agar memiliki α_m = 150°?</p>
  <h4>Batas Cakupan</h4><p>Tanpa perancangan profil CAD kurva transisi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan waktu siklus pengindeksan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksa rumus α_m = 180°(n−2)/n diterapkan pada star wheel.</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan pengindeks cam globoid (roller gear drive) sekilas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan mekanisme roller turret dengan rusuk cam hiperboloid untuk kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan mekanisme roller turret dengan rusuk cam hiperboloid untuk kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Poros masukan berusuk globoid, cakram turret ber-roller, preload tanpa backlash.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengindeks cam globoid memasangkan cam tiga dimensi berbentuk jam pasir dengan turret ber-roller radial sehingga menghasilkan gerak indeks presisi tinggi tanpa kelonggaran balik (Norton, 2020, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati sumbu masukan dan keluaran yang bersilangan tegak lurus 90°: profil heliks bagian lurus menghasilkan waktu diam nol-gerak, sedangkan bagian melengkung mendorong roller maju satu stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengindeks globoid industri mampu bekerja di atas 600 indeks/menit dengan ketelitian pengulangan sudut ±0,01° pada beban meja sedang. Latihan: Sebutkan 2 keunggulan mekanis cam globoid dibandingkan roda Geneva untuk mesin kemas cepat.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan prinsip kerja sekilas; manufaktur CNC cam globoid di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengindeks cam barrel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamaartikan cam globoid dengan roda gigi cacing yang berputar kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Kurva gerak cam pengindeks untuk mencegah sentakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan hukum gerak halus (sikloidal/polinomial) dari Buku 50 ke pengindeks cam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan hukum gerak halus (sikloidal/polinomial) dari Buku 50 ke pengindeks cam.</p>
  <h4>Poin bahasan</h4><p>Percepatan awal nol, jerk berhingga, reduksi getaran meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan utama pengindeks berbasis cam (globoid maupun barrel) adalah kemampuannya menanamkan kurva gerak bebas kejut seperti sikloidal atau 3-4-5 polinomial langsung pada profil rusuknya (Uicker et al., 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva percepatan di t = 0 dan t = T: Geneva (melompat tak nol) vs cam globoid (bermula dari 0 dan kembali ke 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada waktu gerak T = 0,2 s untuk langkah 90° (1,571 rad), percepatan puncak sikloidal adalah 2π·Δθ/T² = 246,7 rad/s² tanpa lonjakan instan di tepi waktu diam. Latihan: Bandingkan sifat percepatan t = 0 antara Geneva dan pengindeks cam sikloidal.</p>
  <h4>Batas Cakupan</h4><p>Merujuk silang ke hukum gerak Buku 50 tanpa mengulang derivasi penuh.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol getaran dan beban kejut Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pengindeks cam hanya menggunakan gerak harmonik sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi star wheel dan globoid di peta pengindeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan kedua mekanisme pada tangga biaya, kecepatan, dan ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan kedua mekanisme pada tangga biaya, kecepatan, dan ketelitian.</p>
  <h4>Poin bahasan</h4><p>Ratchet → Geneva → Star Wheel → Cam Barrel/Globoid → Servo.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan keluarga pengindeks mengikuti kompromi antara biaya awal, kecepatan siklus, ketelitian posisi, serta kemudahan perawatan pelumasan (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan setiap keluarga pada skala 2 sumbu: biaya investasi vs kecepatan/kehalusan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 20 siklus/menit berbiaya rendah pilih ratchet atau Geneva; untuk 300 siklus/menit dengan masa pakai panjang pilih pengindeks cam globoid dalam rumah oli tertutup. Latihan: Pilih keluarga pengindeks untuk lini pengisian botol 240 siklus/menit berbeban sedang.</p>
  <h4>Batas Cakupan</h4><p>Tanpa analisis pengembalian investasi (ROI) finansial.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan Bab 17 dan batas servo Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membeli pengindeks cam globoid mahal untuk meja putar manual berkecepatan 5 indeks/menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kopling Satu Arah Sprag dan Overrunning Clutch Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Pengenalan mekanisme searah bebas gigi yang menyalurkan torsi kontinu melalui gesekan penguncian baji.</p>
  <details>
  <summary><h3>A. Prinsip penguncian baji pada kopling satu arah (overrunning clutch)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara kerja mode mengunci (engage) dan mode meluncur bebas (overrun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja mode mengunci (engage) dan mode meluncur bebas (overrun).</p>
  <h4>Poin bahasan</h4><p>Cincin dalam, cincin luar, elemen pengunci asimetris, aksi baji gesek.</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling satu arah atau overrunning clutch meneruskan torsi ketika salah satu cincin berputar mendahului cincin lainnya dalam arah kerja, tetapi terlepas bebas saat arah relatifnya berbalik (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan dua keadaan relatif (ω_dalam − ω_luar): bila bertanda pengunci → elemen terjepit dan menyalurkan torsi; bila berlawanan → elemen terlepas sehingga selip tanpa hambatan berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada starter motor atau sepeda, saat mesin menyala lebih cepat dari penggerak awal (ω_keluar = 1200 rpm lebih besar dari ω_masuk = 300 rpm), kopling langsung meluncur bebas melindungi penggerak. Latihan: Identifikasi kondisi engage vs overrun pada hub roda belakang sepeda.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; analisis tegangan kontak Hertz detail ada di buku Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai penggerak langkah halus pengganti ratchet pada Bab 9 &amp; 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira kopling satu arah bekerja dengan mencocokkan gigi seperti kopling cakar.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi dan kerja elemen sprag</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan bentuk asimetris elemen sprag dengan dua jari-jari kelengkungan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan bentuk asimetris elemen sprag dengan dua jari-jari kelengkungan berbeda.</p>
  <h4>Poin bahasan</h4><p>Jari-jari diagonal panjang L_1 dan pendek L_2, cincin luar-dalam konsentris.</p>
  <h4>Definisi &amp; notasi</h4><p>Sprag clutch menempatkan deretan elemen berbentuk mirip angka delapan miring di antara dua cincin silindris konsentris; saat berputar ke arah kunci, diagonal panjang sprag terjepit sehingga torsi terkirim (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati perubahan jarak radial efektif saat sprag miring sedikit: arah kunci memperbesar jarak sehingga menjepit; arah bebas memperkecil jarak sehingga berputar ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sprag clutch berukuran diameter luar 70 mm dapat meneruskan torsi hingga ratusan N·m karena seluruh deretan sprag memikul beban bersama tanpa celah gigi. Latihan: Sebutkan 1 keunggulan sprag dibanding ratchet dalam hal backlash.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi pengerasan permukaan cincin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke aplikasi indeks tanpa bunyi detak pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sprag hanya cocok untuk torsi kecil karena tidak mempunyai gigi.</p>
  </details>
  <details>
  <summary><h3>C. Kopling rol (roller ramp clutch) sebagai pembanding sprag</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan jalur miring (ramp) ber-rol dengan sprag ber-cincin konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jalur miring (ramp) ber-rol dengan sprag ber-cincin konsentris.</p>
  <h4>Poin bahasan</h4><p>Lintasan ramp baji pada cincin dalam, rol silinder, pegas dorong kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling rol satu arah menggunakan bidang miring internal dan rol silinder yang terdorong ke bagian sempit celah ketika torsi bekerja searah penguncian (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: roller clutch mudah dibuat dan tahan kejut dengan sudut baji tetap, sedangkan sprag clutch menampung lebih banyak titik kontak dalam diameter yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kapasitas diameter sama, sprag biasanya mampu memuat elemen pengunci lebih rapat sehingga kepadatan torsinya bisa melampaui tipe roller ramp. Latihan: Sebutkan alasan mengapa roller ramp masih sering dipakai untuk pompa ringan.</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan prinsip konstruksi tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis bebas backlash pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai pelumas terlalu kental yang memperlambat reaksi pegas pendorong rol.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan kopling satu arah sebagai pengindeks tanpa gigi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan cara mengubah gerak osilasi tuas menjadi putaran bertahap halus lewat sprag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara mengubah gerak osilasi tuas menjadi putaran bertahap halus lewat sprag.</p>
  <h4>Poin bahasan</h4><p>Pengumpan pita kontinyu langkah bebas, tanpa pitch tetap, tanpa suara klik gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika dipasangkan dengan tuas ayun atau engkol eksentrik, kopling satu arah menghasilkan gerak indeks bertahap yang panjang langkahnya dapat diatur mulus tanpa terikat pembagian gigi z (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkai mekanisme: tuas ayun maju (engage → poros maju sudut ψ) → tuas kembali (overrun → sprag bebas sementara poros diam ditahan rem/clutch balik).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tuas ayun bervariasi ψ = 12° hingga 37°, satu poros pengumpan lembaran logam dapat mengatur panjang potong 20 mm hingga 61,7 mm tanpa mengganti roda ratchet! Latihan: Mengapa tetap dibutuhkan sprag penahan balik (backstop) pada poros keluaran?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup keausan gesek selip suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke pengumpan otomatis Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang backstop sehingga gesekan balik kecil ikut menyeret poros mundur saat langkah kembali.</p>
  </details>
  <details>
  <summary><h3>E. Batas kerja: selip, panas, dan pelumasan wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kondisi kegagalan umum kopling satu arah akibat suhu atau salah pilih arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi kegagalan umum kopling satu arah akibat suhu atau salah pilih arah.</p>
  <h4>Poin bahasan</h4><p>Overrunning drag torque, pelumasan oli bersih, batas kecepatan relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kecepatan overrun tinggi, panas gesek selip dan gaya sentrifugal pada elemen sprag atau rol dapat mengganggu penguncian apabila pelumasan tidak sesuai spesifikasi (Rattan, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga batasan dari katalog: torsi kunci maksimum, kecepatan overrun maksimum (rpm), dan viskositas pelumas tanpa aditif pelicin ekstrem (non-EP).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin menghentikan penggerak mendadak, torsi inersia puncak dapat melampaui 2 kali torsi kerja nominal sehingga faktor keamanan ≥ 2,0 lazim dipilih. Latihan: Jelaskan mengapa pelumas EP berlebih dapat menyebabkan sprag selip saat beban kejut.</p>
  <h4>Batas Cakupan</h4><p>Pedoman seleksi katalog dasar; bukan manual perawatan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan keluarga searah sebelum perhitungan siklus Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang kopling satu arah terbalik arah panah sehingga poros terkunci justru pada arah kerja bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Waktu Gerak dan Waktu Diam dalam Satu Siklus Pengindeksan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan sudut gerak dan sudut diam penggerak ke dalam detik nyata untuk merencanakan laju produksi.</p>
  <details>
  <summary><h3>A. Konversi kecepatan putar penggerak ke waktu siklus total</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung periode satu siklus pengindeksan T_s dari putaran poros penggerak N (rpm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode satu siklus pengindeksan T_s dari putaran poros penggerak N (rpm).</p>
  <h4>Poin bahasan</h4><p>T_s = 60 / N (detik/siklus), frekuensi indeks f = N / 60 (Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mekanisme pengindeks mekanis yang diputar satu engkol per stasiun, satu siklus kerja penuh (gerak + diam) selesai dalam tepat satu putaran poros penggerak (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satuan rpm ke detik per siklus memakai T_s = 60/N; jika ada r pin penggerak pada satu cakram, bagi kembali T_s dengan r.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros penggerak berputar N = 90 rpm menghasilkan T_s = 60/90 = 0,667 s per siklus penuh (1,5 indeks/detik). Latihan: Hitung T_s dan laju produksi per jam untuk N = 120 rpm.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan poros engkol penggerak berputar konstan tanpa fluktuasi besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung penghitungan percepatan Bab 7 dan stasiun perakitan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan N langsung dalam satuan rpm ke dalam rumus percepatan sudut rad/s².</p>
  </details>
  <details>
  <summary><h3>B. Pembagian waktu gerak t_m dan waktu diam t_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung durasi absolut gerak dan diam berdasarkan sudut α_m dan α_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi absolut gerak dan diam berdasarkan sudut α_m dan α_d.</p>
  <h4>Poin bahasan</h4><p>t_m = (α_m / 360°)·T_s, t_d = (α_d / 360°)·T_s, t_m + t_d = T_s.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi waktu gerak dan waktu diam sebanding lurus dengan perbandingan sudut putar penggerak terhadap 360° apabila kecepatan sudut penggerak tetap (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T_s → tentukan α_m dan α_d → kalikan fraksinya dengan T_s → periksa kecukupan t_d terhadap durasi operasi stasiun kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva eksternal n = 4 (α_m = 90°, α_d = 270°) berkecepatan N = 60 rpm (T_s = 1,0 s): t_m = 0,25 s dan t_d = 0,75 s. Latihan: Hitung t_m dan t_d pada Geneva eksternal n = 6, N = 80 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tanpa waktu tunda pengereman pneumatik eksternal.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menentukan kecepatan maksimum meja perakitan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa waktu diam t_d harus menampung gerak turun-naik alat kerja plus margin keamanan.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan batas kecepatan maksimum dari waktu proses stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membalik persamaan untuk mencari rpm maksimum penggerak agar operasi selesai selama diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membalik persamaan untuk mencari rpm maksimum penggerak agar operasi selesai selama diam.</p>
  <h4>Poin bahasan</h4><p>Syarat proses: t_d ≥ t_proses + t_margin → N_max = 60·(α_d/360°) / (t_proses + t_margin).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju produksi meja pengindeks tidak hanya dibatasi kekuatan mekanis, melainkan terutama oleh durasi proses stasiun paling lambat selama waktu diam (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi stasiun terlama (bottleneck) → tambahkan margin masuk-keluar perkakas → selesaikan N_max dari t_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah mesin penekan butuh t_proses = 0,40 s dan t_margin = 0,10 s (total 0,50 s), pada Geneva eksternal n = 6 (α_d = 240°, f_d = 2/3): T_s,min = 0,50 / (2/3) = 0,75 s → N_max = 60/0,75 = 80 rpm. Latihan: Hitung N_max bila jumlah slot diubah ke n = 4.</p>
  <h4>Batas Cakupan</h4><p>Analisis stasiun tunggal; optimasi lini penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung ke lini pengemas bertahap Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengambil total waktu siklus T_s = t_proses tanpa menyisakan durasi perpindahan t_m.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan multi-pin penggerak untuk memperpendek siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami efek memasang dua pin berjarak 180° pada satu cakram penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami efek memasang dua pin berjarak 180° pada satu cakram penggerak.</p>
  <h4>Poin bahasan</h4><p>Jumlah pin p: frekuensi indeks menjadi p kali, waktu diam terpangkas sebanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Memasang lebih dari satu pin penggerak pada roda Geneva hanya dimungkinkan apabila α_m kurang dari 360°/p sehingga kedua pin tidak memasuki slot secara bersamaan (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek syarat geometris p·α_m lebih kecil dari 360°; jika terpenuhi, sudut diam antar-pin menjadi (360°/p) − α_m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva eksternal n = 4 (α_m = 90°), dua pin (p = 2) memenuhi 2×90° = 180° kurang dari 360° sehingga menghasilkan dua indeks per putaran dengan 90° gerak dan 90° diam tiap indeks! Latihan: Cek apakah p = 3 pin mungkin dipasang pada Geneva eksternal n = 4.</p>
  <h4>Batas Cakupan</h4><p>Membahas syarat sudut; desain cakram pengunci dua busur disederhanakan.</p>
  <h4>Keterkaitan</h4><p>Mengevaluasi kembali kesalahan sudut diam pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua pin pada Geneva eksternal n = 6 (α_m = 120°) tanpa memperhatikan bahwa sudut diam berkurang drastis dari 240° menjadi hanya 180° − 120° = 60° (berisiko benturan pengunci).</p>
  </details>
  <details>
  <summary><h3>E. Diagram waktu (timing chart) mekanisme pengindeks multi-stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan sinkronisasi gerak meja dengan aktuator stasiun pada satu garis 0°–360°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sinkronisasi gerak meja dengan aktuator stasiun pada satu garis 0°–360°.</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal sudut poros 0°–360°, pita hitam-putih status gerak meja dan perkakas.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram waktu menyatukan jadwal gerak pengindeks dengan semua perkakas stasiun agar tidak terjadi tabrakan ketika meja mulai bergerak (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan baris &#x27;Meja Indeks&#x27; terlebih dahulu (gerak 0°–α_m, diam α_m–360°), lalu posisikan jendela kerja alat di dalam pita diam dengan kelonggaran 10°–15° di kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Geneva n = 4 (gerak 0°–90°, diam 90°–360°), aktuator bor aman turun pada 105°–225° dan kembali naik pada 225°–345°, menyisakan margin 15° sebelum dan sesudah gerak! Latihan: Susun pita sudut aman bagi stasiun penekuk pada Geneva eksternal n = 6.</p>
  <h4>Batas Cakupan</h4><p>Diagram kinematik konseptual; tanpa pemrograman PLC.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol pengunci meja pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memulai gerakan alat pada tepat sudut 90° saat meja baru mulai melambat dan belum terkunci penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Percepatan Puncak Meja Indeks dan Beban Kejut saat Berhenti</h2></summary>
<p><strong>Catatan:</strong> Menghitung percepatan sudut awal dan puncak roda Geneva serta torsi inersia kejut yang dialami pin dan poros.</p>
  <details>
  <summary><h3>A. Lonjakan percepatan awal (α_0) pada roda Geneva eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung percepatan sudut instan tepat saat pin memasuki slot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung percepatan sudut instan tepat saat pin memasuki slot.</p>
  <h4>Poin bahasan</h4><p>α_w(0) = ω_d² · tan(π/n) = ω_d² · R / √(C² − R²).</p>
  <h4>Definisi &amp; notasi</h4><p>Walaupun kecepatan awal roda Geneva bernilai nol saat pin memasuki slot, percepatan sudutnya langsung melompat dari nol ke nilai berhingga α_w(0) = ω_d²·tan(π/n) sehingga menghasilkan kejut (jerk) tak terhingga (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah N (rpm) ke ω_d = 2πN/60 (rad/s), hitung tan(π/n), lalu kalikan ω_d²·tan(π/n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva eksternal n = 4 (tan 45° = 1) dengan N = 60 rpm (ω_d = 6,283 rad/s): percepatan awal langsung melompat ke α_w(0) = 6,283²×1 = 39,5 rad/s²! Latihan: Hitung α_w(0) untuk n = 6 slot pada N = 90 rpm.</p>
  <h4>Batas Cakupan</h4><p>Poros engkol penggerak dianggap kaku berkecepatan sudut konstan.</p>
  <h4>Keterkaitan</h4><p>Membandingkan lonjakan benturan dengan keausan slot Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan percepatan awal bernilai nol karena kecepatan awal roda nol.</p>
  </details>
  <details>
  <summary><h3>B. Percepatan sudut puncak di tengah lintasan dan sudutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa percepatan maksimum terjadi sebelum pin mencapai garis sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa percepatan maksimum terjadi sebelum pin mencapai garis sumbu.</p>
  <h4>Poin bahasan</h4><p>Pada n = 4: α_max ≈ 5,41·ω_d²; n = 6: α_max ≈ 1,35·ω_d²; n = 8: α_max ≈ 0,68·ω_d².</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan sudut roda Geneva terus meningkat setelah masuk slot, mencapai puncak pada sudut engkol tertentu sebelum garis pusat, lalu berbalik tanda menjadi perlambatan (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor pengali standar α_max/ω_d² dari literatur kinematika (5,41 untuk n = 4; 1,35 untuk n = 6; 0,68 untuk n = 8) lalu kalikan ω_d².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 4 pada ω_d = 6,283 rad/s (60 rpm), α_max ≈ 5,41×39,48 = 213,6 rad/s² — lebih dari lima kali lipat lonjakan awalnya! Latihan: Hitung α_max untuk n = 6 dan n = 8 pada ω_d = 6,283 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Faktor pengali berdasarkan geometri Geneva eksternal standar tanpa modifikasi slot.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung hitungan torsi inersia Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai α_w(0) sebagai percepatan maksimum saat menghitung ukuran pin dan poros.</p>
  </details>
  <details>
  <summary><h3>C. Torsi inersia dan gaya kontak pin akibat meja bermassa besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung beban dinamis pada pin engkol saat mengakselerasi dan mengerem meja putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban dinamis pada pin engkol saat mengakselerasi dan mengerem meja putar.</p>
  <h4>Poin bahasan</h4><p>T_i = I_meja · α_max, gaya pin F_p = T_i / r_efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Meja putar berdiameter besar memiliki momen inersia polar I ≈ ½ m r² sehingga kenaikan kecepatan sudut ω_d menaikkan torsi kejut secara kuadratik (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung inersia meja + benda kerja I_total = ½ m_meja R_m² + Σ m_k r_k² → kalikan dengan α_max → bagi dengan jarak pin efektif ke pusat roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja 20 kg berjari-jari 0,25 m memiliki I = 0,5×20×0,0625 = 0,625 kg·m²; jika α_max = 53 rad/s² (n = 6, 60 rpm), T_i = 33,1 N·m. Pada lengan efektif 0,045 m, gaya pin mencapai F_p = 736 N! Latihan: Hitung ulang T_i jika N dinaikkan dua kali menjadi 120 rpm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan torsi gesek bantalan dan selip kopling pembatas torsi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke keputusan Geneva vs ratchet/cam untuk beban berat Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan rpm penggerak dua kali dan mengira gaya pin hanya naik dua kali, padahal naik empat kali (kuadratik).</p>
  </details>
  <details>
  <summary><h3>D. Cara meredam beban kejut berhenti di akhir indeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyebutkan strategi mekanis mengurangi benturan inersia tanpa mengubah sistem jadi servo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan strategi mekanis mengurangi benturan inersia tanpa mengubah sistem jadi servo.</p>
  <h4>Poin bahasan</h4><p>Pengecilan diameter meja, menambah jumlah slot n, memperlembut penggerak, memasang peredam kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik puncak meja sebanding dengan I·ω_w,max², sehingga cara paling efektif menekan beban kejut adalah menurunkan massa rim luar meja dan menambah jumlah slot n (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi empat tuas perbaikan: (1) pakai pelat aluminium tipis berlubang; (2) ubah n dari 4 ke 6–8; (3) perpanjang waktu gerak; (4) pasang shock absorber atau torque limiter.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti bahan meja baja 20 kg menjadi aluminium 7 kg memangkas momen inersia dan torsi puncak sebesar 65% pada putaran yang sama! Latihan: Jelaskan mengapa memindahkan massa dekat poros jauh lebih efektif daripada menipiskan bagian tengah pelat.</p>
  <h4>Batas Cakupan</h4><p>Strategi desain mekanis dasar; peredaman getaran aktif tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis batas ketepatan mekanisme Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menambah pegas kaku di ujung slot dengan harapan otomatis menghilangkan inersia meja.</p>
  </details>
  <details>
  <summary><h3>E. Efek backlash slot terhadap benturan balik saat berhenti</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis bagaimana celah antara pin dan dinding slot menimbulkan benturan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana celah antara pin dan dinding slot menimbulkan benturan kedua.</p>
  <h4>Poin bahasan</h4><p>Pergeseran beban torsi dari dorong (akselerasi) ke rem (deselerasi) melewati celah c.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pertengahan langkah indeks, percepatan berubah tanda sehingga pin terlepas dari dinding dorong depan dan menghantam dinding rem belakang melintasi celah clearance (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi titik crossover percepatan (α = 0 di θ = 0°); pastikan kelonggaran pin-slot sekecil mungkin (misalnya H7/g6 atau roller berpegas) tanpa menyebabkan pin macet akibat ekspansi panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pin berdiameter 12 mm memiliki celah 0,25 mm di radius 60 mm, kelonggaran sudut total 0,25/60 = 0,00417 rad (0,24°), yang setara dengan goyang total 1,46 mm (atau ±0,73 mm) di tepi meja berjari-jari 350 mm! Latihan: Hitung simpangan tepi meja pada radius 400 mm akibat celah pin 0,15 mm di radius 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan deformasi elastis dinding slot.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan evaluasi keausan dan bunyi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah kecil pin-slot karena dianggap tidak berpengaruh pada tepi meja lebar.</p>
  </details>
  <details>
  <summary><h3>F. Penaksiran daya motor penggerak dari torsi inersia puncak meja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya minimum motor penggerak agar engkol sanggup mengatasi torsi akselerasi dan gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya minimum motor penggerak agar engkol sanggup mengatasi torsi akselerasi dan gesekan.</p>
  <h4>Poin bahasan</h4><p>Daya puncak P_puncak = T_d · ω_d; T_d ≈ T_i · (ω_w/ω_d) + T_gesek.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi yang dirasakan poros engkol penggerak tidak sama dengan torsi inersia roda Geneva karena terdapat rasio kecepatan sesaat ω_w/ω_d yang ikut mengalikan beban mekanis (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai maksimum hasil kali |T_i·(ω_w/ω_d)| sepanjang fase gerak, tambahkan rugi gesek, lalu kalikan faktor keamanan motor 1,25–1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila torsi meja puncak 33 N·m terjadi saat rasio kecepatan ω_w/ω_d = 0,85 pada ω_d = 6,28 rad/s, daya mekanis sesaatnya P = 33×0,85×6,28 = 176 W; dengan efisiensi 0,70 dan margin 1,5, motor 0,37 kW (0,5 HP) sudah memadai! Latihan: Hitung P jika N dinaikkan dua kali menjadi 120 rpm.</p>
  <h4>Batas Cakupan</h4><p>Estimasi daya motor awal tanpa kurva torsi motor listrik lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis beban kejut Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan T_i meja langsung dengan ω_d tanpa memperhitungkan rasio kecepatan sesaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Aplikasi Meja Putar Pengindeks pada Mesin Perakitan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Studi penerapan mekanisme pengindeks pada meja putar multi-stasiun untuk perakitan komponen kecil.</p>
  <details>
  <summary><h3>A. Arsitektur stasiun kerja melingkar pada meja perakitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan tata letak stasiun muat, pasang, tekan, periksa, dan keluar pada meja 6–8 stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tata letak stasiun muat, pasang, tekan, periksa, dan keluar pada meja 6–8 stasiun.</p>
  <h4>Poin bahasan</h4><p>Alur searah jarum jam, satu operasi paralel per stasiun, waktu siklus ditentukan stasiun terlambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Meja putar pengindeks membagi proses perakitan menjadi beberapa operasi singkat yang berlangsung serentak selama waktu diam sehingga satu produk jadi keluar di setiap siklus (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan urutan stasiun: (1) pemuatan komponen dasar; (2) pemasangan pegas; (3) pemasangan tutup; (4) penekanan/keling; (5) inspeksi; (6) pengeluaran produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja 6 stasiun berwaktu siklus 1,2 s menyelesaikan 6 operasi paralel dan menghasilkan 3.000 unit/jam meski satu produk sendiri mengalami total 7,2 s di atas meja. Latihan: Tentukan laju keluaran per jam jika meja 8 stasiun bekerja pada t_s = 1,5 s.</p>
  <h4>Batas Cakupan</h4><p>Tata letak mekanis tingkat pengantar; tanpa sistem visi atau kontrol PLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan pengumpan kemas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Merancang satu stasiun 3 kali lebih lambat dari stasiun lain tanpa memecahnya menjadi dua stasiun.</p>
  </details>
  <details>
  <summary><h3>B. Persyaratan ketepatan pengulangan posisi jig di stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung toleransi posisi pada tepi luar meja akibat deviasi sudut pengindeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi posisi pada tepi luar meja akibat deviasi sudut pengindeks.</p>
  <h4>Poin bahasan</h4><p>Deviasi busur Δs = R_stasiun · Δθ (dalam radian).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan sudut sekecil sepersepuluh derajat pada poros tengah akan membesar sebanding dengan radius tempat dudukan jig berada (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan jari-jari lingkaran jig R_stasiun dengan deviasi sudut Δθ (konversi dari derajat ke radian: π/180).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_stasiun = 300 mm, deviasi sudut pengindeks ±0,05° (±0,000873 rad) menghasilkan simpangan posisi jig ±0,26 mm — cukup bagi pin penuntun miring, namun terlalu longgar bagi perakitan jarum presisi! Latihan: Berapa batas deviasi sudut maksimum bila simpangan tepi R = 250 mm harus ≤ 0,10 mm?</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan kesalahan pemesinan pelat jig sendiri.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan batas ketepatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menilai ketelitian pengindeks hanya dalam satuan derajat tanpa mengonversi ke mm di tepi kerja.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan pin penuntun (shot-pin) tambahan pada stasiun tekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa meja indeks beban sedang sering memakai pin pengunci eksternal di bawah stasiun tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa meja indeks beban sedang sering memakai pin pengunci eksternal di bawah stasiun tekan.</p>
  <h4>Poin bahasan</h4><p>Pin konus di bawah pelat, pengalihan beban geser tekan dari roda Geneva ke rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Roda Geneva maupun ratchet tidak dirancang menahan gaya samping berat dari mesin pres atau obeng torsi tinggi di stasiun kerja sehingga pin penuntun eksternal sering ditambahkan selama waktu diam (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pin pengunci masuk setelah roda pengindeks menyelesaikan perpindahan penuh dan ditarik keluar sebelum siklus indeks berikutnya dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus waktu diam 0,60 s, shot-pin masuk pada t = 0,02–0,07 s, stasiun pres menekan selama t = 0,10–0,48 s, lalu shot-pin ditarik keluar t = 0,52–0,57 s sebelum meja kembali bergerak pada t = 0,60 s. Latihan: Mengapa ujung shot-pin biasanya berbentuk tirus (chamfer)?</p>
  <h4>Batas Cakupan</h4><p>Prinsip penempatan mekanis; mekanisme penggerak pneumatik shot-pin di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada sistem penguncian meja Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan meja menahan beban tekan perakitan hanya dengan cakram pengunci poros tengah.</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan penopang beban vertikal dan bantalan cincin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari perlunya bantalan pendukung di tepi meja agar poros indeks tidak melendut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari perlunya bantalan pendukung di tepi meja agar poros indeks tidak melendut.</p>
  <h4>Poin bahasan</h4><p>Gaya tekan vertikal di pinggir meja menciptakan momen guling pada poros tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban press di tepi luar meja menghasilkan momen guling besar sehingga meja berdiameter besar wajib ditopang bantalan putar cincin (slewing bearing) atau landasan luncur di perimeter bawahnya (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rasio diameter meja terhadap bentang bantalan poros tengah; jika gaya tekan vertikal bekerja jauh di luar radius bantalan, tambahkan penopang tepi tepat di bawah stasiun tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya tekan 1.500 N pada radius 320 mm menimbulkan momen guling 480 N·m pada poros tengah bila tidak ditopang landasan anvil di bawah stasiun. Latihan: Mengapa anvil baja keras sering dipasang di bawah titik tekan stasiun perakitan?</p>
  <h4>Batas Cakupan</h4><p>Gambaran konsep penopang beban; hitungan umur bantalan L10 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian sekilas perakitan sebelum beralih ke mesin kemas Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan bantalan dalam gearbox pengindeks untuk menahan beban tumbukan press vertikal.</p>
  </details>
  <details>
  <summary><h3>E. Kapan meja putar perakitan beralih ke indeks terprogram</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan tanda-tanda lini perakitan sudah melampaui batas kenyamanan mekanisme mekanis murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tanda-tanda lini perakitan sudah melampaui batas kenyamanan mekanisme mekanis murni.</p>
  <h4>Poin bahasan</h4><p>Ganti produk terlalu sering, butuh jumlah stasiun berubah-ubah, kecepatan dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme intermiten mekanis sangat ekonomis untuk satu jenis produk bervolume tinggi, tetapi kehilangan fleksibilitas bila jadwal produksi menuntut perubahan jumlah stasiun atau waktu diam secara cepat (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau 3 indikator: frekuensi ganti varian (changeover), kebutuhan berhenti selektif di stasiun tertentu, dan kecepatan target.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu lini merakit 5 ukuran berbeda setiap hari dengan jarak henti tak seragam, penggantian roda Geneva memakan waktu berjam-jam sehingga pengindeks terprogram layak dipertimbangkan. Latihan: Sebutkan satu situasi di mana meja Geneva tetap menang atas servo.</p>
  <h4>Batas Cakupan</h4><p>Hanya batasan strategis; arsitektur kontrol servo milik rumpun otomasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke batas ruang lingkup Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti roda Geneva andal pada mesin tunggal bervolume jutaan unit hanya karena alasan tren.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi Pengumpan Otomatis Bertahap pada Mesin Kemas Sekilas</h2></summary>
<p><strong>Catatan:</strong> Contoh penggunaan ratchet, kopling satu arah, dan roda Geneva pada pengumpan film, karton, dan strip kemasan.</p>
  <details>
  <summary><h3>A. Pengumpan gulungan film (roll feed) dengan kopling satu arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami penarikan panjang film kemasan secara bertahap lewat pasangan rol penjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penarikan panjang film kemasan secara bertahap lewat pasangan rol penjepit.</p>
  <h4>Poin bahasan</h4><p>Rol pengumpan berdiameter d, sudut putar θ, panjang umpan L = (d/2)·θ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengumpan rol menggunakan gerak osilasi engkol yang disearahkan kopling satu arah agar setiap langkah mendorong lembaran sepanjang L lalu diam selama rahang penyegel panas bekerja (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang umpan L = π·d·(θ/360°); untuk mengubah panjang kemasan, ubah sudut ayun engkol tanpa perlu mengganti rol.</p>
  <h4>Contoh &amp; latihan</h4><p>Rol karet berdiameter d = 60 mm (keliling 188,5 mm) yang diputar bertahap sebesar θ = 120° mengumpan film sepanjang L = 188,5×(120/360) = 62,8 mm per siklus! Latihan: Berapa sudut putar θ yang diperlukan bila panjang kemasan diubah menjadi 94,2 mm?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan selip mikro antara film plastik dan rol karet.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kopling satu arah dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menarik film terus-menerus menggunakan motor tanpa rem sehingga regangan film merusak cetak logo.</p>
  </details>
  <details>
  <summary><h3>B. Pengumpan konveyor saku (pocket conveyor) berbasis Geneva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan rantai pengumpan bertahap untuk membawa botol atau kotak ke titik pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan rantai pengumpan bertahap untuk membawa botol atau kotak ke titik pengisian.</p>
  <h4>Poin bahasan</h4><p>Sproket penggerak dipasang pada poros keluaran roda Geneva, jarak antar saku tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin kemas kardus atau pengisian botol, roda Geneva menggerakkan sproket secara bertahap sehingga setiap saku berhenti persis di bawah nozel pengisi selama waktu diam (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan jarak antar saku p_saku dengan jumlah gigi sproket dan sudut indeks Geneva sehingga satu langkah indeks memindahkan tepat satu saku.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sproket 12 gigi (pitch rantai 25,4 mm, keliling 304,8 mm) digerakkan Geneva 6 slot (indeks 60°), setiap langkah memajukan rantai tepat 2 mata rantai (50,8 mm). Latihan: Berapa mm gerak rantai per indeks bila memakai Geneva 4 slot pada sproket 16 gigi pitch 19,05 mm?</p>
  <h4>Batas Cakupan</h4><p>Tanpa hitungan kekenduran dan mulur rantai jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan waktu diam Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih kombinasi jumlah gigi sproket dan slot Geneva yang menghasilkan pecahan mata rantai non-bulat.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme ratchet pada pengumpan label dan pita cetak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan efisiensi ratchet sederhana untuk menarik pita ringan berdaya kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan efisiensi ratchet sederhana untuk menarik pita ringan berdaya kecil.</p>
  <h4>Poin bahasan</h4><p>Pita berlubang, beban inersia kecil, kecepatan sedang, koreksi langkah lewat baut penyetel.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk umpan pita kertas, label, atau pita tinta yang bobotnya sangat ringan, ratchet dan pawl memberikan solusi paling ringkas dengan risiko beban kejut rendah (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pegas penahan menjaga tegangan pita konstan agar pita tidak melorot selama pawl kembali mengambil gigi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Torsi penarik pita label hanya 0,3 N·m pada radius rol 25 mm (gaya 12 N), sehingga ratchet plastik nilon z = 20 gigi cukup kuat dan hemat biaya. Latihan: Mengapa tegangan rem ringan diperlukan pada gulungan sumber label?</p>
  <h4>Batas Cakupan</h4><p>Tanpa sistem sensor registrasi optik penangkap tanda cetak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali dasar ratchet Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan gulungan sumber bebas berputar sehingga inersia gulungan melepas pita berlebih saat berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi rahang potong dan penyegel selama waktu diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga agar proses potong/segel selalu selesai sebelum pengumpan kembali menarik bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar proses potong/segel selalu selesai sebelum pengumpan kembali menarik bahan.</p>
  <h4>Poin bahasan</h4><p>Durasi diam t_d ≥ t_tutup + t_panas + t_buka.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan mesin kemas bertahap sangat bergantung pada keselarasan antara akhir gerakan pengumpan dan saat rahang penyegel panas mulai menjepit film (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan jendela sudut diam α_d menjadi tiga ruas: rahang menutup, penekanan panas (dwell time), dan rahang membuka dengan margin bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila siklus total 1,0 s dengan waktu diam t_d = 0,65 s, proses tutup 0,12 s + segel panas 0,38 s + buka 0,10 s menyisakan margin 0,05 s sebelum film kembali ditarik. Latihan: Apa yang terjadi jika mesin dipercepat 15% tanpa mengecek waktu segel panas?</p>
  <h4>Batas Cakupan</h4><p>Analisis waktu mekanis; kendali suhu PID penyegel di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan timing chart Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan rpm mesin kemas demi target output hingga rahang menyegel saat film sudah mulai bergerak.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan selip dan registrasi ulang pada pengumpan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa panjang umpan mekanis murni dapat meleset akumulatif setelah ratusan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa panjang umpan mekanis murni dapat meleset akumulatif setelah ratusan siklus.</p>
  <h4>Poin bahasan</h4><p>Selip 0,2% per langkah berakumulasi menjadi 20 mm setelah 100 kemasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengumpan berbasis gesekan (kopling satu arah + rol) rentan mengalami pergeseran posisi kumulatif (drift) apabila terjadi sedikit selip di setiap langkah tanpa mekanisme pengunci lubang atau penyesuaian (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pin registrasi berlubang (sprocket feed) untuk bahan yang berlubang pinggir, atau sediakan tuas koreksi kecil saat kesalahan akumulatif mendekati batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada panjang potong 100 mm, selip 0,3% (0,3 mm/langkah) menyebabkan garis potong meleset sejauh 15 mm hanya dalam 50 siklus! Latihan: Mengapa ratchet bergigi tetap tidak mengalami drift seperti kopling satu arah gesek?</p>
  <h4>Batas Cakupan</h4><p>Hanya konsep kesalahan kumulatif mekanis tanpa loop sensor servo.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan batas ketepatan mekanis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan 0,2 mm per kemasan selalu acak dan akan saling meniadakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengunci Posisi (Locking) Meja Indeks selama Waktu Diam Kerja</h2></summary>
<p><strong>Catatan:</strong> Memahami mekanisme pengunci mekanis yang mencegah roda atau meja berputar sendiri saat diam akibat getaran atau beban luar.</p>
  <details>
  <summary><h3>A. Cakram pengunci bulan sabit pada roda Geneva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan geometri busur cekung roda Geneva yang dipeluk cakram pengunci engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri busur cekung roda Geneva yang dipeluk cakram pengunci engkol.</p>
  <h4>Poin bahasan</h4><p>Busur cekung pada setiap sela slot, cakram pengunci seporos dengan engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat pin tidak berada di dalam slot, cakram pengunci cembung pada poros engkol meluncur rapat pada permukaan cekung roda Geneva sehingga roda terkunci secara geometris selama seluruh waktu diam (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jari-jari busur cekung roda Geneva cocok dengan jari-jari cakram pengunci ditambah kelonggaran tipis (misalnya 0,05–0,10 mm) serta diberi lekukan keluar agar engkol bebas berputar saat fase gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva n = 4 slot, cakram pengunci memeluk busur cekung selama 270° penuh putaran engkol sebelum berpotongan pada sudut ±45° dari garis sumbu. Latihan: Mengapa bagian cakram pengunci di dekat posisi pin harus dibuang (dicoak)?</p>
  <h4>Batas Cakupan</h4><p>Prinsip geometri penguncian dasar; toleransi penggerindaan CNC tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri slot Bab 2 dengan keamanan kerja Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuat coakan bebas pada cakram pengunci sehingga menabrak ujung lengan slot roda Geneva.</p>
  </details>
  <details>
  <summary><h3>B. Pawl penahan balik dan pegas anti-lompat pada ratchet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan roda ratchet tidak mundur maupun terlempar maju akibat getaran atau inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan roda ratchet tidak mundur maupun terlempar maju akibat getaran atau inersia.</p>
  <h4>Poin bahasan</h4><p>Pawl penahan, stopper maju, pegas tekan memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kecepatan menengah, roda ratchet memerlukan pawl penahan untuk mencegah putaran balik sekaligus rem gesek ringan guna mencegah roda terus meluncur melampaui satu gigi (overshoot) akibat inersia (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang pawl penahan berseberangan dengan pawl pendorong dan atur gaya pegasnya agar cukup cepat mengunci gigi sebelum akhir langkah ayun.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu langkah balik hanya 0,15 s, pawl bermassa 40 g harus memiliki percepatan jatuh pegas minimal agar mampu menempuh kedalaman gigi 5 mm dalam waktu kurang dari setengah durasi langkah tersebut. Latihan: Apa dampak bila gaya pegas pawl dibuat terlalu keras?</p>
  <h4>Batas Cakupan</h4><p>Tanpa pemodelan getaran pegas orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan desain ratchet ganda Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan gaya berat pawl saja tanpa pegas pada mekanisme berkecepatan tinggi atau berorientasi miring.</p>
  </details>
  <details>
  <summary><h3>C. Penguncian diri (self-locking) pada cam pengindeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa rusuk cam lurus pada fase diam mampu menahan torsi balik dengan sangat kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rusuk cam lurus pada fase diam mampu menahan torsi balik dengan sangat kaku.</p>
  <h4>Poin bahasan</h4><p>Sudut tekan 0° pada zona diam, beban diteruskan tegak lurus ke bantalan poros masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama fase diam pengindeks cam globoid maupun barrel, alur rusuknya dibuat benar-benar tegak lurus terhadap arah gerak turret sehingga torsi luar pada meja langsung terhalang oleh reaksi bantalan tanpa cenderung memutar poros penggerak (Uicker et al., 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa sudut kemiringan heliks β_h = 0° di sepanjang pita diam α_d sehingga rasio transmisi gerak balik tak terhingga (mengunci total).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sudut kemiringan 0°, torsi gangguan 50 N·m dari stasiun pengeboran hanya membebani dinding alur cam secara aksial tanpa menghasilkan komponen torsi pemutar pada poros motor. Latihan: Bandingkan kekakuan penguncian zona diam cam globoid terhadap rem gesek biasa.</p>
  <h4>Batas Cakupan</h4><p>Konsep kinematik penguncian diri; deformasi kontak elastis diabaikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengindeks cam barrel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan celah preload pada roller pengindeks secara paksa hingga menghambat putaran motor.</p>
  </details>
  <details>
  <summary><h3>D. Indeks meja dengan shot-pin mekanis sinkron</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan pin pengunci langsung pada lingkar luar meja untuk meningkatkan kekakuan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan pin pengunci langsung pada lingkar luar meja untuk meningkatkan kekakuan sudut.</p>
  <h4>Poin bahasan</h4><p>Lengan rasio besar di radius luar, torsi pengunci = F_pin × R_luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Menempatkan pin pengunci di tepi luar meja jauh lebih kaku dibandingkan mengunci di poros tengah karena lengan momennya jauh lebih panjang dan kelonggaran poros dieliminasi (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gaya yang dibutuhkan untuk menahan torsi gangguan T_g: pada radius poros r = 40 mm vs radius meja luar R = 300 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menahan torsi gangguan 60 N·m, pengunci di radius 40 mm harus memikul gaya geser 1.500 N, sedangkan shot-pin di radius 300 mm hanya memikul 200 N (7,5 kali lebih ringan)! Latihan: Hitung penghematan gaya geser jika shot-pin pindah dari radius 50 mm ke 250 mm.</p>
  <h4>Batas Cakupan</h4><p>Prinsip penempatan pengunci luar.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pembahasan perakitan Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan shot-pin sebelum roda pengindeks menyelesaikan deselerasi penuh.</p>
  </details>
  <details>
  <summary><h3>E. Rem tahan dan interlock pengaman terhadap gangguan torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi kebutuhan rem tambahan pada kopling satu arah atau beban eksentris vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kebutuhan rem tambahan pada kopling satu arah atau beban eksentris vertikal.</p>
  <h4>Poin bahasan</h4><p>Kopling backstop, rem gesek pegas (fail-safe), sensor konfirmasi posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme pengindeks satu arah tidak mampu menahan beban torsi yang mendorong maju searah putaran kerja (overhauling load), sehingga rem pengimbang wajib dipasang pada beban turun gravitasi (Rattan, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah beban meja cenderung berbalik arah atau justru mendorong searah maju; jika mendorong maju, tambahkan rem penahan atau beralih ke pengunci positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan indeks yang membawa benda berat ke bawah memiliki torsi gravitasi searah maju sehingga kopling satu arah akan meluncur bebas bila tidak dibarengi rem tahan! Latihan: Mengapa mekanisme Geneva tetap aman terhadap torsi searah maju selama fase diam?</p>
  <h4>Batas Cakupan</h4><p>Prinsip keselamatan mekanis dasar; sirkuit relay interlock tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke penggunaan ratchet pengaman dongkrak Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu kopling satu arah untuk menahan beban yang dapat mendorong searah putaran kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Menilai Waktu Diam hanya dari Sudut Slot Geneva</h2></summary>
<p><strong>Catatan:</strong> Meluruskan kekeliruan umum yang menyamakan sudut antar-slot (360°/n) dengan waktu diam penggerak.</p>
  <details>
  <summary><h3>A. Membedakan sudut indeks keluaran (θ_i) dari sudut gerak masukan (α_m)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memisahkan parameter milik roda yang digerakkan dengan parameter milik poros penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan parameter milik roda yang digerakkan dengan parameter milik poros penggerak.</p>
  <h4>Poin bahasan</h4><p>θ_i = 360°/n (keluaran) ≠ α_m = 180°(n−2)/n (masukan eksternal).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu diam terjadi selama engkol penggerak berputar di luar zona slot, sehingga proporsi waktu diam selalu ditentukan oleh sudut masukan α_d, bukan sudut antar-slot θ_i (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan dua kolom terpisah: Kolom Keluaran (θ_i = 360°/n) dan Kolom Masukan (α_m dan α_d dengan α_m + α_d = 360°).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva eksternal n = 4, sudut antar-slot θ_i = 90° memang kebetulan sama dengan α_m = 90°! Kebetulan unik inilah yang sering menjebak desainer mengira keduanya selalu sama. Latihan: Tunjukkan bahwa untuk n = 6, θ_i = 60° sangat berbeda dari α_m = 120°.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk Geneva standar satu pin.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi salah tafsir pada rumus dasar Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu diam Geneva n = 6 sebagai (360°−60°)/360° = 83,3%, padahal nilai benarnya 66,7%.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan n = 4 sebagai kasus kebetulan geometris</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuktikan secara aljabar mengapa hanya n = 4 yang memiliki θ_i = α_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar mengapa hanya n = 4 yang memiliki θ_i = α_m.</p>
  <h4>Poin bahasan</h4><p>360°/n = 180°(n−2)/n → 2 = n − 2 → n = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan sudut indeks keluaran sama dengan sudut gerak masukan hanya memiliki satu solusi bilangan bulat positif yaitu n = 4 slot (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan 360/n = 180(n−2)/n untuk membuktikan secara langsung mengapa n = 3, 5, 6, 8 tidak pernah memenuhi kesamaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6: θ_i = 60° sedangkan α_m = 120° (dua kali lebih besar!). Untuk n = 8: θ_i = 45° sedangkan α_m = 135° (tiga kali lebih besar!). Latihan: Hitung selisih α_m − θ_i untuk n = 5 dan n = 10.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian aljabar sederhana untuk Geneva eksternal.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan dengan kesalahan perhitungan n = 8 pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi sifat unik Geneva 4 slot ke semua jumlah slot lainnya.</p>
  </details>
  <details>
  <summary><h3>C. Dampak salah hitung waktu diam terhadap kegagalan proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kekurangan waktu operasi nyata akibat memakai rumus sudut slot yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kekurangan waktu operasi nyata akibat memakai rumus sudut slot yang keliru.</p>
  <h4>Poin bahasan</h4><p>Kelebihan estimasi waktu diam palsu Δf_d = (360°−360°/n)/360° − (n+2)/(2n) = (n−4)/(2n).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan memakai θ_i sebagai sudut gerak selalu melebih-lebihkan waktu diam untuk setiap n lebih dari 4, yang dapat menyebabkan perkakas stasiun masih bekerja saat meja mulai berputar (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_d,keliru = (n−1)/n, bandingkan dengan f_d,benar = (n+2)/(2n), lalu periksa selisihnya dalam milidetik pada rpm kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva eksternal n = 8 dan N = 60 rpm (T_s = 1,0 s): nilai keliru menebak t_d = 875 ms, padahal waktu diam aslinya hanya 625 ms — selisih fatal 250 ms! Latihan: Hitung berapa ms selisih waktu diam palsu pada n = 10 dan N = 120 rpm.</p>
  <h4>Batas Cakupan</h4><p>Studi dampak waktu tanpa kerusakan perkakas detail.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pentingnya timing chart Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Memesan motor dan gearbox tanpa memeriksa waktu diam riil roda Geneva.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa menambah slot justru menurunkan waktu diam eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Meluruskan intuisi keliru yang menganggap slot lebih banyak berarti waktu istirahat makin panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan intuisi keliru yang menganggap slot lebih banyak berarti waktu istirahat makin panjang.</p>
  <h4>Poin bahasan</h4><p>Limit n → ∞ pada f_d = (n+2)/(2n) = 0,5 + 1/n → turun menuju 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Seiring bertambahnya jumlah slot n, jarak engkol relatif makin jauh sehingga sudut tangensial gerak makin mendekati 180° dan waktu diam menyusut menuju batas minimum 50% siklus (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot atau tabulasikan f_d = 0,5 + 1/n untuk n = 3, 4, 6, 8, 12, 20 untuk melihat kecenderungan monoton menurun.</p>
  <h4>Contoh &amp; latihan</h4><p>Fraksi diam Geneva eksternal turun dari 83,3% (n = 3) → 75% (n = 4) → 66,7% (n = 6) → 62,5% (n = 8) → 55% (n = 20)! Latihan: Tentukan jumlah slot maksimum bila sebuah mesin wajib memiliki f_d ≥ 60%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk Geneva eksternal satu pin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke batas fisik waktu gerak Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambah slot dari 6 ke 12 berharap memperpanjang waktu diam proses perakitan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa cepat sebelum mengesahkan desain Geneva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan 4 langkah verifikasi wajib untuk mencegah salah hitung sudut dan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 4 langkah verifikasi wajib untuk mencegah salah hitung sudut dan waktu.</p>
  <h4>Poin bahasan</h4><p>Cek tipe (eks/int), cek n dan p pin, cek α_m + α_d = 360°, cek t_d ≥ t_proses + margin.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi terpisah antara sudut keluaran dan sudut masukan dalam satu lembar periksa mencegah kesalahan fatal sebelum gambar manufaktur dirilis (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan 4 pertanyaan: (1) Eksternal atau internal? (2) Sudah pakai (n+2)/(2n) atau (n−2)/(2n)? (3) Sudah kalikan T_s = 60/N? (4) Apakah t_d masih menyisakan margin 15%?</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Geneva internal n = 6, daftar periksa langsung menangkap kesalahan bila seseorang menulis t_d = 0,67·T_s karena nilai benarnya adalah 0,33·T_s. Latihan: Terapkan daftar periksa 4 langkah pada Geneva eksternal n = 5, N = 75 rpm, t_proses = 0,48 s.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa konseptual tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Menutup bab klarifikasi sebelum meninjau batas servo Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan t_d karena merasa sudah aman dari grafik percepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hubungan Mekanisme Intermiten Mekanis dengan Pengindeks Servo di Luar Buku Ini</h2></summary>
<p><strong>Catatan:</strong> Memetakan posisi mekanisme mekanis murni dibandingkan meja indeks servo yang dikendalikan PLC/motion controller.</p>
  <details>
  <summary><h3>A. Perbedaan mendasar filosofi gerak mekanis vs terprogram</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan profil yang dikunci bentuk logam dengan profil yang ditentukan perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan profil yang dikunci bentuk logam dengan profil yang ditentukan perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Mekanis: bentuk fisik → gerak; Servo: kurva digital → arus motor → gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme intermiten mekanis mematri hukum gerak dan waktu diam di dalam geometri komponen keras, sedangkan pengindeks servo mengubah parameter gerak lewat pemrograman motor dan umpan balik encoder (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga aspek inti: sumber ketelitian (geometri aus-rendah vs resolusi encoder), kemudahan ubah langkah (ganti part vs ubah angka HMI), dan perawatan (pelumas vs kelistrikan/tuning).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah meja 6 stasiun menjadi 8 stasiun pada Geneva membutuhkan roda baru, sedangkan pada meja servo cukup mengubah target langkah dari 60° menjadi 45° di layar kontrol. Latihan: Sebutkan 2 kelemahan meja servo bila lingkungan kerja penuh debu air bertekanan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan sistemik pengantar; pemrograman PLC/servo berada di rumpun otomasi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas cakupan yang dinyatakan di awal buku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap servo selalu bebas dari batas inersia mekanis dan beban kejut.</p>
  </details>
  <details>
  <summary><h3>B. Peran hukum kinematika Buku 50–51 sebagai masukan profil servo</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan bahwa insinyur otomasi tetap memakai konsep sudut gerak, dwell, dan kurva percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa insinyur otomasi tetap memakai konsep sudut gerak, dwell, dan kurva percepatan.</p>
  <h4>Poin bahasan</h4><p>Profil s-v-a sikloidal/polinomial dipakai ulang di dalam drive servo elektronik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemajuan motor servo tidak menghapus relevansi kinematika intermiten; sebaliknya, kurva cam dan waktu diam mekanis menjadi referensi langsung untuk merancang profil gerakan elektronik (electronic camming) (Uicker et al., 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin parameter T_s, t_m, t_d, dan α_max dari rancangan Geneva atau cam sebagai nilai awal saat menyusun tabel profil gerakan pada kontroler.</p>
  <h4>Contoh &amp; latihan</h4><p>Servo dengan meja 0,6 kg·m² yang diminta memutar 60° dalam t_m = 0,25 s memakai profil trapesium atau S-curve untuk menjaga torsi puncak di bawah kapasitas drive. Latihan: Mengapa profil S-curve pada servo mirip dengan tujuan cam sikloidal?</p>
  <h4>Batas Cakupan</h4><p>Hanya penghubung konseptual; tanpa kode PLC atau tuning PID.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Buku 50–51 ke rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor servo tanpa membentuk kurva akselerasi sehingga rangka mesin tetap bergetar hebat.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan total biaya kepemilikan dan kesederhanaan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menimbang investasi awal, keandalan 24 jam, dan kemudahan perbaikan oleh teknisi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang investasi awal, keandalan 24 jam, dan kemudahan perbaikan oleh teknisi umum.</p>
  <h4>Poin bahasan</h4><p>Komponen mekanis tahan lama, tanpa firmware; servo fleksibel namun butuh teknisi listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mesin tunggal yang bekerja monoton jutaan siklus per tahun dengan laju tinggi, pengindeks mekanis berbasis cam atau Geneva kerap memberikan biaya siklus hidup yang lebih kompetitif (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi 4 faktor biaya: pembelian awal, suku cadang, waktu henti perbaikan, dan energi listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin penutup botol berkecepatan tetap 100 siklus/menit yang berjalan 10 tahun tanpa ganti ukuran cukup memakai Geneva atau pengindeks cam mekanis tanpa risiko kerusakan firmware. Latihan: Pada kondisi pabrik seperti apa investasi servo justru lebih menguntungkan?</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan rekayasa kualitatif; bukan analisis akuntansi NPV.</p>
  <h4>Keterkaitan</h4><p>Menopang pengambilan keputusan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan biaya perawatan sistem mekanis selalu nol dan lupa mengganti oli serta pin aus.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan hibrida: penggerak motor kecepatan tetap + pengindeks mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan konfigurasi industri umum yang menggabungkan keandalan mekanis dengan kemudahan kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan konfigurasi industri umum yang menggabungkan keandalan mekanis dengan kemudahan kontrol.</p>
  <h4>Poin bahasan</h4><p>Motor AC standar + inverter (VFD) + reducer + pengindeks Geneva/cam.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak lini pengemasan modern memakai pengindeks mekanis yang diputar motor induksi berkecepatan diatur inverter sehingga laju produksi mudah disetel tanpa kehilangan kekakuan penguncian diam (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur frekuensi inverter untuk mengubah rpm N sesuai target shift, sambil membiarkan pengindeks mekanis menjaga ketelitian posisi tiap stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan VFD, satu mesin Geneva 6 slot dapat diturunkan halus dari 90 rpm (awal latihan operator) ke 60 rpm atau dinaikkan ke 110 rpm dengan tombol putar sederhana. Latihan: Mengapa VFD saja tanpa pengindeks mekanis tidak dapat menciptakan waktu diam kaku?</p>
  <h4>Batas Cakupan</h4><p>Konsep gabungan mekanis-listrik tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis ke pabrik nyata.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan kecepatan VFD terlalu ekstrem di bawah batas pendinginan motor tanpa kipas tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Kapan topik melampaui Buku 51 ke rumpun lain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan batas rapi agar pembaca tahu ke mana harus melanjutkan studi lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas rapi agar pembaca tahu ke mana harus melanjutkan studi lanjutan.</p>
  <h4>Poin bahasan</h4><p>Otomasi servo/PLC → rumpun Otomasi; grinding cam presisi → rumpun CNC.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku ini berfokus penuh pada prinsip gerak bertahap mekanis, geometri Geneva dan ratchet, serta evaluasi dinamis dasar sebelum masuk ke kontrol elektronik tertutup atau manufaktur presisi tinggi (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta rujukan: butuh desain pengunci dan hitungan inersia → tetap di Buku 51; butuh diagram tangga PLC atau motor stepper/servo → lanjut ke rumpun Otomasi Pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Perancangan meja presisi ±0,002 mm dengan pemetaan encoder ganda sudah berada di luar cakupan pengindeks mekanis pengantar buku ini. Latihan: Identifikasi rumpun rujukan yang tepat bila ingin mempelajari penggerindaan profil cam globoid.</p>
  <h4>Batas Cakupan</h4><p>Klarifikasi batas cakupan seri Stepping-Stone.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama teori sebelum studi penutup Bab 13 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang sistem kendali servo loop tertutup hanya memakai rumus statis Geneva.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Proyektor Film dan Meja Indeks Perakitan dari Satu Prinsip Gerak Bertahap</h2></summary>
<p><strong>Catatan:</strong> Sintesis kasus nyata dua mesin berbeda skala yang sama-sama bertumpu pada hukum gerak diam-gerak roda Geneva.</p>
  <details>
  <summary><h3>A. Mengapa proyektor film membutuhkan mekanisme Geneva 4 slot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan kebutuhan menahan bingkai film tetap diam saat rana terbuka lalu menggantinya secepat kilat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kebutuhan menahan bingkai film tetap diam saat rana terbuka lalu menggantinya secepat kilat.</p>
  <h4>Poin bahasan</h4><p>24 bingkai per detik, rana berputar menutupi saat film ditarik (pull-down).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada proyektor film klasik, roda Geneva eksternal 4 slot menarik pita film melintas satu bingkai dalam 25% siklus (saat rana gelap) dan menahannya diam selama 75% siklus (saat cahaya memproyeksikan gambar) (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinkronkan cakram rana (shutter) pada poros engkol penggerak: buka cahaya pada 270° diam, tutup cahaya selama 90° perpindahan film.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 24 bingkai/detik (T_s = 41,7 ms), Geneva 4 slot memindahkan film hanya dalam t_m = 10,4 ms dan memamerkannya diam selama t_d = 31,3 ms! Latihan: Mengapa Geneva internal tidak cocok untuk proyektor film?</p>
  <h4>Batas Cakupan</h4><p>Studi sejarah mekanis konseptual; tanpa optik lensa atau audio film.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori fraksi diam Bab 2.B ke aplikasi ikonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira proyektor film menarik pita film secara kontinu tanpa pernah berhenti.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan skala gaya antara proyektor film dan meja perakitan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperlihatkan lonjakan inersia saat prinsip Geneva yang sama diperbesar ke meja pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan lonjakan inersia saat prinsip Geneva yang sama diperbesar ke meja pabrik.</p>
  <h4>Poin bahasan</h4><p>Proyektor: massa gram, N = 1.440 rpm; Meja: massa puluhan kg, N = 60 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>Roda Geneva proyektor mampu bekerja di 1.440 rpm karena momen inersia pita film dan sproketnya sangat kecil, sedangkan meja perakitan berdiameter besar dibatasi jauh di bawah 100 rpm akibat torsi inersia (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai I·ω_d² kedua mesin untuk melihat kesetaraan torsi kejut meskipun kecepatan putarnya berbeda 24 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika proyektor memiliki I = 0,00001 kg·m² pada ω_d = 150,8 rad/s, torsi puncak 5,41·I·ω_d² = 1,23 N·m. Meja 0,6 kg·m² pada ω_d = 6,28 rad/s (24× lebih lambat) justru menanggung torsi puncak 128 N·m — lebih dari 100 kali lipat! Latihan: Hitung kecepatan maksimum meja jika torsi pin dibatasi 50 N·m.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan skala inersia orde besar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus beban kejut Bab 7.C pada dua kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyalin putaran tinggi proyektor film ke desain meja putar logam berat.</p>
  </details>
  <details>
  <summary><h3>C. Penyesuaian jumlah slot untuk dua tuntutan proses berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan mengapa proyektor memilih n = 4 sementara meja perakitan sering memilih n = 6 atau 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa proyektor memilih n = 4 sementara meja perakitan sering memilih n = 6 atau 8.</p>
  <h4>Poin bahasan</h4><p>n = 4 memaksimalkan waktu terang proyeksi (75%); n = 6–8 menekan kejut inersia meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan jumlah slot Geneva mencerminkan kompromi antara memaksimalkan durasi diam proses dan meminimalkan puncak percepatan meja (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai kedua kandidat pada fungsi objektif masing-masing: proyektor menargetkan f_d tinggi dan bobot nol; meja berat menargetkan α_max rendah dan umur pin panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Berpindah dari n = 4 ke n = 6 memangkas faktor percepatan puncak α_max/ω_d² dari 5,41 menjadi 1,35 (turun 75%!), sementara waktu diam masih cukup besar yakni 66,7%. Latihan: Jelaskan mengapa perubahan ke n = 6 sangat menguntungkan pada meja perakitan berbobot 30 kg.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan n; tanpa perhitungan kelelahan logam.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke latihan penuh n = 8 di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan n = 4 pada meja berat hanya demi mengejar waktu diam 75% tanpa menghitung torsi pin.</p>
  </details>
  <details>
  <summary><h3>D. Persyaratan pelumasan dan keausan pada kedua ekstrem kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kebutuhan perawatan pin Geneva kecepatan tinggi beban ringan vs kecepatan rendah beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan perawatan pin Geneva kecepatan tinggi beban ringan vs kecepatan rendah beban berat.</p>
  <h4>Poin bahasan</h4><p>Proyektor: minyak tipis kontinu; Meja: gemuk/oli kental penahan tekanan kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada frekuensi sangat tinggi seperti proyektor film, roda Geneva dan engkolnya harus terendam oli ringan dalam bak tertutup untuk membuang panas dan mencegah keausan cepat (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan kekentalan pelumas: beban kecil kecepatan tinggi → oli viskositas rendah untuk pendinginan; beban berat kecepatan rendah → oli viskositas lebih tinggi atau gemuk EP untuk film pelumas tebal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pemutaran film 2 jam, proyektor 24 fps menjalankan pin masuk-keluar slot sebanyak 2×3600×24 = 172.800 kali! Latihan: Mengapa bak oli tertutup wajib pada Geneva yang berputar di atas beberapa ratus rpm?</p>
  <h4>Batas Cakupan</h4><p>Prinsip perawatan umum tanpa pemilihan kode oli merek tertentu.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan analisis keausan pin Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Geneva 1.000 rpm secara kering tanpa pelumasan karena menganggap bebannya ringan.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran rekayasa lintas skala dari satu prinsip mekanis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum benang merah kinematika yang berlaku dari skala jam tangan hingga mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum benang merah kinematika yang berlaku dari skala jam tangan hingga mesin industri.</p>
  <h4>Poin bahasan</h4><p>Geometri murni bebas skala, tetapi dinamika inersia membesar seiring massa dan dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri gerak seperti sudut α_m dan fraksi diam f_d bersifat tak berdimensi sehingga identik di semua ukuran mesin, sedangkan percepatan, gaya pin, dan panas gesek sangat peka terhadap skala ukuran dan kecepatan (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan selalu analisis ke dua tahap: (1) kinematika tak berdimensi (n, α_m, f_d, rasio ω); (2) dinamika berdimensi nyata (I, ω_d², gaya pin, pelumasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada geometri n = 4, rasio kecepatan puncak tetap 2,414 baik pada proyektor seukuran telapak tangan maupun meja sebesar 1 meter, namun energi kinetik (½ I ω²) berbeda jutaan kali lipat. Latihan: Sebutkan 2 besaran yang berubah drastis saat ukuran linier meja diperbesar 2 kali dengan bahan dan rpm sama.</p>
  <h4>Batas Cakupan</h4><p>Sintesis konseptual menutup bagian studi kasus utama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan hitungan penuh pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira desain skala kecil yang sukses selalu bisa diperbesar langsung (scale-up) tanpa revisi dinamis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Menghitung Jumlah Slot Geneva untuk Delapan Kedudukan Indeks</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu lengkap merancang parameter geometri dan waktu siklus untuk Geneva eksternal n = 8 slot.</p>
  <details>
  <summary><h3>A. Penentuan sudut indeks, jarak sumbu, dan diameter roda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung semua dimensi dasar Geneva 8 kedudukan dari jari-jari pin penggerak R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung semua dimensi dasar Geneva 8 kedudukan dari jari-jari pin penggerak R.</p>
  <h4>Poin bahasan</h4><p>n = 8 → θ_i = 45°, β = 22,5°, C = R/sin 22,5°, r_w = C·cos 22,5°.</p>
  <h4>Definisi &amp; notasi</h4><p>Delapan kedudukan indeks merata pada satu lingkaran menetapkan jumlah slot n = 8 dengan sudut setengah langkah β = 180°/8 = 22,5° (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sin 22,5° = 0,3827 dan cos 22,5° = 0,9239, lalu hitung C dan r_w secara berurutan dari R yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jari-jari engkol pin R = 50 mm: C = 50 / 0,3827 = 130,65 mm (bulatkan 130,7 mm) dan r_w = 130,65 × 0,9239 = 120,7 mm. Latihan: Hitung ulang C dan r_w bila jari-jari pin R diubah menjadi 40 mm.</p>
  <h4>Batas Cakupan</h4><p>Hitungan geometri nominal sebelum toleransi pemesinan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus dasar Bab 2.A secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut penuh θ_i = 45° ke dalam rumus C = R/sin θ_i alih-alih setengah sudut β = 22,5°.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan sudut gerak, sudut diam, dan waktu siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan durasi nyata perpindahan dan waktu diam pada putaran kerja tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan durasi nyata perpindahan dan waktu diam pada putaran kerja tertentu.</p>
  <h4>Poin bahasan</h4><p>α_m = 180°(6)/8 = 135°, α_d = 180°(10)/8 = 225°, f_m = 37,5%, f_d = 62,5%.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Geneva eksternal 8 slot, engkol bergerak mendorong roda selama 135° dan mengunci roda selama 225° di setiap putaran penuh 360° (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah kecepatan putar N ke T_s = 60/N, lalu kalikan dengan 0,375 untuk t_m dan 0,625 untuk t_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N = 45 rpm (T_s = 1,333 s): waktu gerak t_m = 0,375×1,333 = 0,500 s dan waktu diam t_d = 0,625×1,333 = 0,833 s. Latihan: Hitung N maksimum bila proses stasiun membutuhkan t_d ≥ 0,60 s.</p>
  <h4>Batas Cakupan</h4><p>Untuk konfigurasi satu pin penggerak.</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan salah hitung sudut diam Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis sudut diam sebagai 360° − 45° = 315° (keliru fatal).</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman slot dan pemeriksaan kelonggaran cakram pengunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung panjang minimum slot serta memastikan pin tidak membentur dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang minimum slot serta memastikan pin tidak membentur dasar.</p>
  <h4>Poin bahasan</h4><p>d_min = C − R, S_min = r_w − d_min + d_pin/2 + kelonggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak terdekat pin terhadap pusat roda terjadi pada θ = 0°, sehingga kedalaman slot minimal ditentukan oleh selisih jari-jari roda terhadap jarak d_min tersebut (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d_min = C − R, kurangkan dari r_w, lalu tambahkan jari-jari pin dan margin bebas 2 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan R = 50 mm, C = 130,65 mm, r_w = 120,7 mm, dan d_pin = 14 mm: d_min = 80,65 mm → S_min = 120,7 − 80,65 + 7 + 2 = 49,1 mm (pilih 50 mm). Latihan: Hitung S_min bila diameter pin diperbesar menjadi 18 mm.</p>
  <h4>Batas Cakupan</h4><p>Belum termasuk profil radius dasar slot untuk mengurangi konsentrasi tegangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang slot hanya cukup sebesar jari-jari engkol R.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan sudut maksimum dan lonjakan percepatan awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur tingkat dinamika Geneva 8 slot pada kecepatan operasi yang direncanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tingkat dinamika Geneva 8 slot pada kecepatan operasi yang direncanakan.</p>
  <h4>Poin bahasan</h4><p>ρ_v = sin 22,5°/(1−sin 22,5°) = 0,620; α_0 = ω_d²·tan 22,5° = 0,414·ω_d².</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah slot n = 8 menekan kecepatan sudut maksimum roda hingga berada di bawah kecepatan sudut engkol penggeraknya sendiri sehingga gerak tampak jauh lebih halus dibanding n = 4 (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah N = 45 rpm ke ω_d = 4,712 rad/s, lalu hitung ω_w,max = 0,620·ω_d, α_0 = 0,414·ω_d², dan α_max ≈ 0,68·ω_d².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ω_d = 4,712 rad/s (ω_d² = 22,2 rad/s²): ω_w,max = 2,92 rad/s (27,9 rpm), α_0 = 9,2 rad/s², dan α_max ≈ 15,1 rad/s². Latihan: Hitung ulang ketiga besaran tersebut jika putaran dinaikkan menjadi 90 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan nilai α_max standar tanpa gesekan slot.</p>
  <h4>Keterkaitan</h4><p>Mengecek keamanan inersia Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan ω_d saat menghitung percepatan sudut awal maupun puncak.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan torsi inersia dan rekomendasi akhir desain n = 8</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai apakah Geneva 8 slot rancangan sudah aman bagi beban meja putar nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah Geneva 8 slot rancangan sudah aman bagi beban meja putar nyata.</p>
  <h4>Poin bahasan</h4><p>T_i = I·α_max, gaya pin F_p = T_i / d_min.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi inersia puncak menentukan gaya kontak maksimum pada pin penggerak tepat di dekat posisi masuk dan melintasi pusat sebelum beralih ke fase deselerasi (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan inersia meja total dengan α_max, bagi dengan lengan efektif d_min untuk memperoleh estimasi beban pin, lalu periksa kecukupan ruang meja.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I_meja = 0,80 kg·m² dan α_max = 15,1 rad/s², torsi puncak hanya T_i = 12,1 N·m dengan gaya pin di d_min = 0,08065 m sekitar F_p = 150 N (sangat ringan bagi pin Ø14 mm!). Latihan: Evaluasi ulang kelayakan desain bila I_meja melonjak menjadi 3,2 kg·m² pada 90 rpm.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi statik-dinamik dasar tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Menutup paket latihan hitung penuh Geneva.</p>
  <h4>Kesalahan umum</h4><p>Memilih roda 8 slot terlalu kecil tanpa memeriksa apakah 8 stasiun kerja muat secara fisik di atas meja.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan interferensi ukuran stasiun kerja di atas meja 8 kedudukan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan delapan stasiun kerja fisik benar-benar muat di keliling luar meja tanpa saling bersenggolan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan delapan stasiun kerja fisik benar-benar muat di keliling luar meja tanpa saling bersenggolan.</p>
  <h4>Poin bahasan</h4><p>Jarak busur antar pusat jig s = 2π·R_stasiun / 8 = 0,785·R_stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>Selain dimensi kinematika roda Geneva n = 8, diameter meja putar wajib dirancang cukup besar agar jarak busur antar pusat stasiun melampaui lebar maksimum rumah perkakas atau jig (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung s = 2π·R_stasiun/n dan pastikan s ≥ lebar_jig + celah_aman_20_mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada radius stasiun R = 250 mm (diameter lingkaran jig 500 mm), jarak antar pusat jig adalah 2π×250/8 = 196,3 mm; jika lebar setiap jig 160 mm, tersisa celah bersih 36,3 mm! Latihan: Berapa radius stasiun minimum agar 8 jig selebar 180 mm memiliki celah bersih minimal 25 mm?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tata letak ruang fisik sebelum gambar manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan paket latihan desain Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat meja terlalu kecil mengikuti diameter roda Geneva sehingga 8 alat kerja saling bertabrakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Ratchet Halus Berpegas Ganda untuk Umpan Kecil Bertahap Sekilas</h2></summary>
<p><strong>Catatan:</strong> Cara meningkatkan resolusi langkah ratchet melampaui batas kerapatan gigi fisik melalui pawl bertingkat.</p>
  <details>
  <summary><h3>A. Keterbatasan kerapatan gigi tunggal pada ratchet kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengerti mengapa memperbanyak jumlah gigi pada roda kecil membuat gigi menjadi rapuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerti mengapa memperbanyak jumlah gigi pada roda kecil membuat gigi menjadi rapuh.</p>
  <h4>Poin bahasan</h4><p>Pitch gigi p = π·d/z; z terlalu besar → akar gigi terlalu tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memperoleh langkah umpan sangat kecil pada roda ratchet berdiameter terbatas, menambah jumlah gigi secara ekstrem akan mengecilkan akar gigi hingga mudah patah (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pitch melingkar p = π·d/z; bila nilai p sudah terlalu sempit untuk menampung ketebalan ujung pawl yang kuat, pertimbangkan sistem multi-pawl bertingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda ratchet Ø50 mm (keliling 157 mm) dengan z = 60 gigi memiliki pitch hanya 2,6 mm (tebal gigi ±1,3 mm), sehingga sangat rentan aus dan patah pada beban kejut sedang. Latihan: Hitung pitch gigi untuk Ø60 mm bila z = 30 vs z = 72.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar konseptual tanpa hitungan kelelahan lentur kompleks.</p>
  <h4>Keterkaitan</h4><p>Pengembangan dari ratchet dasar Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memaksa membuat gigi ratchet super halus dari bahan lunak tanpa mengecek lebar akar.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip pembagian langkah dengan dua pawl setengah pitch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bagaimana dua pawl berbeda panjang menghasilkan resolusi 2 kali lebih halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana dua pawl berbeda panjang menghasilkan resolusi 2 kali lebih halus.</p>
  <h4>Poin bahasan</h4><p>Pawl A dan pawl B bergeser sebesar 0,5 pitch (180°/z).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memasang dua pawl penggerak yang selisih posisinya tepat setengah jarak pitch gigi, roda ratchet dapat dikunci setiap setengah langkah gigi sehingga resolusi efektif menjadi dua kali lipat (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beda panjang efektif pawl = p/2; pada setiap dorongan setengah langkah, pawl pertama menahan sementara pawl kedua bergerak menuju takik berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda ratchet kuat z = 24 gigi (pitch 15°) yang dilengkapi dua pawl berselisih setengah pitch (7,5°) bekerja setara roda 48 gigi namun tetap memiliki akar gigi dua kali lebih tebal! Latihan: Berapa resolusi sudut efektif jika roda z = 20 gigi dilengkapi 3 pawl berbeda panjang sebesar 1/3 pitch?</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban terbagi bergantian, bukan serentak pada satu gigi.</p>
  <h4>Keterkaitan</h4><p>Menerangkan alternatif non-gesek dari kopling satu arah Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang kedua pawl pada panjang identik dengan harapan memperkuat daya dorong padahal salah satu sering tidak mengait.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi pegas ganda untuk kepastian jatuh pawl</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali peran pegas terpisah pada tiap pawl agar tidak saling mengganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran pegas terpisah pada tiap pawl agar tidak saling mengganggu.</p>
  <h4>Poin bahasan</h4><p>Satu pegas independen per pawl, gaya tekan konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pawl pada ratchet ganda wajib memiliki pegas tekan sendiri agar saat salah satu pawl bertumpu di punggung gigi, pawl lainnya tetap terdorong kuat masuk ke lembah gigi aktif (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pegas cukup ringan agar tidak cepat menggerus punggung gigi selama langkah kembali, namun cukup cepat mendorong pawl turun pada frekuensi kerja maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan satu pegas daun terhubung untuk dua pawl sekaligus berisiko mengangkat kedua pawl bila salah satunya membentur puncak gigi. Latihan: Sebutkan gejala kegagalan bila salah satu pegas pawl melemah.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi pegas dasar; perhitungan konstanta pegas k tidak diperdalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pembahasan pengunci Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai pegas terlalu kaku hingga menambah gaya gesek balik secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan ratchet bertingkat pada pengumpan kecil dan kunci torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat aplikasi praktis ratchet multi-pawl pada perkakas sempit dan pengumpan halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat aplikasi praktis ratchet multi-pawl pada perkakas sempit dan pengumpan halus.</p>
  <h4>Poin bahasan</h4><p>Sudut ayun ruang sempit, umpan halus tanpa kopling gesek.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci socket presisi maupun pengumpan jarum halus memanfaatkan prinsip pawl ganda guna memperkecil sudut ayun mati (return arc) di ruang kerja yang sempit (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut ayun mati minimum α_dead = 360°/(z·k_pawl) dengan k_pawl jumlah pawl bertingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda 36 gigi dengan 2 pawl bertingkat, sudut ayun mati turun dari 10° menjadi hanya 5° sehingga tuas dapat bekerja nyaman di celah sempit! Latihan: Hitung sudut ayun mati untuk z = 30 gigi dengan 3 pawl bertingkat.</p>
  <h4>Batas Cakupan</h4><p>Contoh terapan umum.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pengumpan otomatis Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut ayun mati kecil otomatis memperbesar torsi maksimum yang mampu dipikul pawl.</p>
  </details>
  <details>
  <summary><h3>E. Kapan beralih ke kopling satu arah daripada ratchet ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas ekonomis penggunaan ratchet bertingkat terhadap sprag clutch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas ekonomis penggunaan ratchet bertingkat terhadap sprag clutch.</p>
  <h4>Poin bahasan</h4><p>Langkah kontinu tak terbatas dan operasi hening → kopling satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila tuntutan resolusi sudut terus mengecil atau kebisingan detak gigi menjadi masalah, kopling satu arah sprag menawarkan resolusi tak terbatas dan gerak senyap dibandingkan ratchet multi-pawl (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga faktor: jumlah komponen pegas (ratchet ganda lebih rumit), toleransi balik (sprag hampir nol), dan risiko selip oli (ratchet kebal oli).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi kerja berminyak sangat kotor dengan suhu bervariasi dan kebutuhan henti positif, ratchet ganda tetap lebih mudah diperiksa dan diandalkan dibanding sprag. Latihan: Pilih antara ratchet ganda vs sprag untuk pengumpan pita cetak di ruang kantor hening.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual singkat.</p>
  <h4>Keterkaitan</h4><p>Menutup bab selingan ratchet halus sebelum masuk ke masalah keausan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menambah terlalu banyak pawl bertingkat hingga ongkos pemesinan jauh melampaui kopling satu arah standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keausan Pin Penggerak Geneva dan Bunyi Benturan Masuk Slot</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis sumber keausan, deformasi kontak, dan kebisingan benturan pada roda Geneva maupun ratchet.</p>
  <details>
  <summary><h3>A. Mekanisme keausan pada pin dan mulut slot roda Geneva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi titik paling rentan aus akibat lonjakan percepatan awal dan geser radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik paling rentan aus akibat lonjakan percepatan awal dan geser radial.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi beban di mulut slot saat masuk/keluar, gerak geser bolak-balik pin di dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak berulang antara pin penggerak dan mulut slot disertai geseran radial sepanjang langkah indeks menimbulkan tekanan kontak tinggi yang memicu keausan lokal dan pelebaran mulut slot (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi paling cepat aus: (1) tepi masuk-keluar slot; (2) sisi pin bagian tengah; (3) busur cekung pengunci terhadap cakram.</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu mulut slot melebar sebesar 0,3 mm akibat aus, lonjakan benturan awal langsung naik karena pin tidak lagi masuk secara tangensial mulus ke dinding slot. Latihan: Mengapa roller berputar (needle bearing) pada pin sangat efektif mengurangi keausan dinding slot?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis mekanis kualitatif; tidak menurunkan persamaan laju aus Archard.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan dampak celah backlash Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh panjang dinding slot mengalami laju keausan seragam.</p>
  </details>
  <details>
  <summary><h3>B. Penyebab bunyi klik dan dentuman saat pin memasuki slot</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan suara benturan mekanis ke lonjakan percepatan, kelonggaran, dan ketidaklurusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan suara benturan mekanis ke lonjakan percepatan, kelonggaran, dan ketidaklurusan.</p>
  <h4>Poin bahasan</h4><p>Impact noise saat t = 0, crossover suara saat α = 0, bunyi gesek cakram pengunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Bunyi benturan pada Geneva lahir dari kombinasi tiga hal: kelonggaran awal antara pin dan slot, lonjakan percepatan instan α_0, serta ketidaklurusan jarak sumbu C akibat kesalahan perakitan (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan suara menurut fasenya: dentuman tepat awal gerak → clearance/misalignment sumbu; klik di tengah jalan → backlash pembalikan percepatan; decit saat diam → cakram pengunci terlalu rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan jarak sumbu C sebesar +0,5 mm membuat sudut masuk pin tidak lagi tepat 90° terhadap dinding slot sehingga menabrak tepi mulut slot pada setiap siklus! Latihan: Mengapa roda Geneva sering dibuat dari baja keras yang digerinda sementara pin memakai roller berlapis?</p>
  <h4>Batas Cakupan</h4><p>Analisis akustik sederhana tanpa pengukuran dB spektral.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan lonjakan percepatan Bab 7.A ke gejala suara nyata.</p>
  <h4>Kesalahan umum</h4><p>Menutup mesin dengan peredam suara tanpa memperbaiki jarak sumbu C yang meleset.</p>
  </details>
  <details>
  <summary><h3>C. Dampak keausan ujung gigi dan pawl pada ratchet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali pola aus miring yang membuat pawl mulai gagal mengunci atau tergelincir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola aus miring yang membuat pawl mulai gagal mengunci atau tergelincir.</p>
  <h4>Poin bahasan</h4><p>Pembulatan tepi muka dorong, penipisan sudut tajam pawl, risiko slip beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan membulat pada ujung pawl atau muka dorong gigi ratchet mengubah arah garis gaya kontak keluar dari zona penguncian sendiri sehingga berbahaya memicu loncatan gigi tiba-tiba (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi visual berkala: bila tepi atas gigi mulai mengilap bulat atau muncul bunyi detak ganda, segera ganti atau balik posisi kerja komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda ratchet pengaman yang sudut muka dorongnya terkikis dari 5° menjadi lebih dari 14° tidak lagi terkunci sendiri pada koefisien gesek baja μ = 0,20 (sudut gesek 11,3°). Latihan: Mengapa kekerasan ujung pawl biasanya sedikit dibedakan dari roda ratchet?</p>
  <h4>Batas Cakupan</h4><p>Kewaspadaan perawatan dasar.</p>
  <h4>Keterkaitan</h4><p>Meneruskan syarat penguncian Bab 1.B ke masalah keselamatan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ratchet terus bekerja meski sudah terdengar kadang melompat satu gigi.</p>
  </details>
  <details>
  <summary><h3>D. Strategi perawatan: pengerasan, roller pin, dan pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum langkah praktis memperpanjang umur kerja pengindeks mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum langkah praktis memperpanjang umur kerja pengindeks mekanis.</p>
  <h4>Poin bahasan</h4><p>Case hardening baja, roller bearing pin, jarak sumbu akurat, oli/gemuk bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Memasang bantalan rol kecil pada pin Geneva mengubah gesekan luncur menjadi gesekan gelinding sehingga keausan slot turun drastis dan suhu kerja jauh lebih stabil (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan 4 tindakan standar: (1) pastikan C akurat; (2) pakai roller pin terlumasi; (3) keraskan permukaan slot; (4) jadwalkan pembersihan debu abrasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti pin padat polos dengan pin ber-roller mampu menurunkan koefisien gesek kontak slot dari ~0,15 menjadi ~0,01–0,02 serta menurunkan keausan drastis! Latihan: Mengapa debu logam dan pasir sangat cepat menghancurkan roda Geneva terbuka?</p>
  <h4>Batas Cakupan</h4><p>Panduan perawatan umum tanpa jadwal pabrikan spesifik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pelajaran pelumasan proyektor Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambah gemuk tebal di atas permukaan aus penuh geram logam tanpa membersihkannya dulu.</p>
  </details>
  <details>
  <summary><h3>E. Indikator penggantian komponen sebelum kegagalan total</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan batas toleransi kelonggaran dan tanda visual kapan mekanisme harus diservis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas toleransi kelonggaran dan tanda visual kapan mekanisme harus diservis.</p>
  <h4>Poin bahasan</h4><p>Pelebaran slot, goyang sudut meja melebihi toleransi produk, suara berubah nada.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerusakan mendadak pin patah atau loncatan posisi biasanya didahului kenaikan goyang sudut (backlash) meja yang dapat diukur dengan indikator jarum (dial indicator) secara rutin (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur gerak bebas bolak-balik tepi meja selama fase diam; bila sudah melewati 50%–70% batas toleransi stasiun perakitan, jadwalkan overhaul pada jeda produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila toleransi jig stasiun adalah ±0,25 mm dan gerak bebas akibat aus pin sudah mencapai ±0,20 mm di tepi meja, jadwal penggantian pin dan penyetelan slot harus segera dibuat. Latihan: Sebutkan 2 tanda peringatan dini bahwa pin Geneva perlu diganti.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan prediktif sederhana berbasis ukur mekanis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan batas ketepatan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menunggu hingga pin patah di tengah jam kerja produksi penuh sebelum memeriksa keausan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemilihan Geneva versus Ratchet untuk Beban Indeks Berat</h2></summary>
<p><strong>Catatan:</strong> Kerangka keputusan terukur untuk memilih antara roda Geneva, ratchet berat, atau pengindeks cam pada beban inersia besar.</p>
  <details>
  <summary><h3>A. Perbandingan kemampuan menahan beban kejut dan torsi diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan jalur penyaluran beban saat mulai bergerak maupun saat berhenti penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jalur penyaluran beban saat mulai bergerak maupun saat berhenti penuh.</p>
  <h4>Poin bahasan</h4><p>Geneva: cakram pengunci lebar; Ratchet: satu titik gigi + pawl.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada beban indeks berat, mekanisme Geneva maupun pengindeks cam jauh lebih tahan dibanding ratchet karena mampu mengendalikan percepatan dan perlambatan secara kontinu tanpa benturan bebas di ujung langkah (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau 2 fase beban berat: (1) akselerasi awal (siapa yang mendorong?); (2) pengereman akhir (siapa yang menahan inersia agar meja tidak overshoot?).</p>
  <h4>Contoh &amp; latihan</h4><p>Meja 80 kg yang hanya ditahan pawl tunggal rawan mematahkan gigi atau memantul mundur saat berhenti, sedangkan roda Geneva mengunci meja lewat cakram busur lebar dan dinding slot. Latihan: Mengapa ratchet tidak mampu mengerem inersia meja secara halus?</p>
  <h4>Batas Cakupan</h4><p>Kerangka evaluasi mekanis; analisis tegangan fatik penuh ada di buku Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis torsi inersia Bab 7.C dengan jenis mekanisme.</p>
  <h4>Kesalahan umum</h4><p>Memilih ratchet hanya karena gambarnya lebih sederhana padahal beban inersianya besar.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh kecepatan siklus terhadap batas kelayakan ratchet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan ambang kecepatan ketika pawl mulai melompat (bounce) akibat keterbatasan pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ambang kecepatan ketika pawl mulai melompat (bounce) akibat keterbatasan pegas.</p>
  <h4>Poin bahasan</h4><p>Ratchet ideal di bawah ~30–60 langkah/menit; Geneva mampu lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ratchet menghadapi batas kecepatan fisik akibat fenomena lompatan pawl saat menabrak gigi dan kebutuhan waktu jatuh pawl kembali ke lembah gigi berikutnya (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek laju indeks target (cpm): bila tinggi dan beban berat, coret ratchet dari daftar kandidat dan fokus pada Geneva n ≥ 6 atau pengindeks cam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju 120 indeks/menit (0,5 s per siklus) dengan meja bermassa sedang, ratchet hampir pasti berisik keras dan rawan gagal mengait gigi dibandingkan Geneva 6 slot atau cam barrel. Latihan: Sebutkan kapan ratchet masih lebih disukai daripada Geneva pada beban cukup berat.</p>
  <h4>Batas Cakupan</h4><p>Angka ambang bersifat panduan rekayasa tipikal, bergantung massa pawl dan kekakuan pegas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria beban berat Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mempercepat motor ratchet tanpa memantau apakah pawl sempat jatuh penuh.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan fleksibilitas langkah ratchet pada aplikasi lambat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengakui situasi di mana ratchet tetap unggul meski torsinya tidak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakui situasi di mana ratchet tetap unggul meski torsinya tidak kecil.</p>
  <h4>Poin bahasan</h4><p>Gerak lambat sekali, torsi besar, langkah berubah-ubah (misal derek tangan/penarik pelat).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gerakan intermiten sangat lambat dengan variasi langkah dan tanpa tuntutan pengereman halus, ratchet berprofil gigi besar dan tebal sangat ekonomis dan tahan lama (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga syarat: kecepatan sangat rendah, berhenti positif tanpa inersia lari, dan kebutuhan variasi sudut langkah tanpa ganti roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah penarik gulungan kawat baja berkecepatan 10 langkah/menit dengan langkah dapat disetel 1–4 gigi jauh lebih tepat memakai ratchet berat daripada roda Geneva tetap. Latihan: Jelaskan mengapa torsi statis tinggi belum tentu menyingkirkan ratchet selama kecepatannya rendah.</p>
  <h4>Batas Cakupan</h4><p>Kajian aplikasi mekanis umum.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan ratchet pengaman beban Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menolak semua ratchet pada beban berat padahal aplikasinya hanya berkecepatan sangat lambat.</p>
  </details>
  <details>
  <summary><h3>D. Matriks perbandingan Geneva vs Ratchet vs Pengindeks Cam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tabel pemilihan cepat berdasarkan 5 kriteria rekayasa utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel pemilihan cepat berdasarkan 5 kriteria rekayasa utama.</p>
  <h4>Poin bahasan</h4><p>Biaya, torsi kejut, waktu diam terkontrol, ketepatan posisi, laju siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan keputusan pemilihan pengindeks paling objektif dilakukan dengan membandingkan setiap kandidat terhadap bobot kebutuhan proyek secara eksplisit (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri skor sederhana (rendah/sedang/tinggi) pada 5 kolom: biaya, kehalusan akselerasi, ketahanan beban berat, ketepatan posisi, dan fleksibilitas langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban berat &amp; 150 siklus/menit: ratchet gugur di kehalusan/kecepatan, Geneva n = 6 di ambang batas kejut, sedangkan pengindeks cam barrel/globoid unggul penuh meski biaya awalnya paling tinggi. Latihan: Tentukan pilihan terbaik dari matriks untuk beban ringan 20 cpm dengan variasi langkah.</p>
  <h4>Batas Cakupan</h4><p>Alat bantu keputusan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke pembahasan cam barrel Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih kandidat termurah tanpa memberi bobot pada biaya kerusakan dan waktu henti produksi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kesalahan seleksi dan checklist keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup perbandingan dengan aturan praktis tiga langkah sebelum mengunci konsep mekanisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup perbandingan dengan aturan praktis tiga langkah sebelum mengunci konsep mekanisme.</p>
  <h4>Poin bahasan</h4><p>Cek laju cpm → cek I·α_max → cek kebutuhan presisi &amp; variasi langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan yang terburu-buru pada tahap pemilihan mekanisme pengindeks adalah penyebab paling mahal dari revisi mesin di akhir perakitan (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan saring: (1) butuh langkah bervariasi lambat → ratchet; (2) butuh indeks tetap murah sedang → Geneva n ≥ 6; (3) butuh beban berat &amp; cepat tanpa kejut → cam barrel/globoid.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mesin pengisi ember cat 20 kg harus berhenti 6 stasiun di 40 siklus/menit, Geneva 6 slot atau cam barrel langsung lolos saring, sedangkan ratchet disingkirkan sejak awal. Latihan: Terapkan saring 3 langkah untuk pengumpan kawat baja 15 cpm.</p>
  <h4>Batas Cakupan</h4><p>Panduan seleksi awal desain.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan cam barrel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar detail poros sebelum mengunci keluarga pengindeks yang paling sesuai.</p>
  </details>
  <details>
  <summary><h3>F. Contoh perhitungan perbandingan torsi dan beban pin Geneva 4 vs 6 slot</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan angka mengapa perpindahan dari n = 4 ke n = 6 sangat menguntungkan pada meja berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan angka mengapa perpindahan dari n = 4 ke n = 6 sangat menguntungkan pada meja berat.</p>
  <h4>Poin bahasan</h4><p>I = 1,0 kg·m², N = 60 rpm (ω_d = 6,283 rad/s), R = 0,05 m.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan numerik langsung antara dua kandidat jumlah slot pada beban inersia sama memudahkan pengambilan keputusan rekayasa secara objektif (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung α_max dan T_i = I·α_max untuk n = 4 (faktor 5,41) dan n = 6 (faktor 1,35), lalu hitung gaya pin pada jarak terdekat d_min = C − R.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 4: α_max = 213,6 rad/s², T_i = 213,6 N·m, d_min = 0,0207 m → gaya pin ekstrem 10.319 N! Pada n = 6: α_max = 53,3 rad/s², T_i = 53,3 N·m, d_min = 0,050 m → gaya pin turun drastis jadi 1.066 N (hampir 10× lebih ringan!). Latihan: Hitung gaya pin pada n = 8 (α_max ≈ 0,68·ω_d², d_min = 0,0806 m).</p>
  <h4>Batas Cakupan</h4><p>Contoh kuantitatif perbandingan kandidat beban berat.</p>
  <h4>Keterkaitan</h4><p>Memperkuat matriks pemilihan Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Menilai dua jumlah slot Geneva hanya dari selisih waktu diam tanpa menghitung gaya pin yang turun hampir sepuluh kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengindeks Cam Barrel untuk Gerak Bertahap Beban Sedang Sekilas</h2></summary>
<p><strong>Catatan:</strong> Pengenalan pengindeks cam drum/barrel dengan alur silinder dan turret sejajar untuk beban sedang dan operasi rapi.</p>
  <details>
  <summary><h3>A. Geometri dasar pengindeks cam barrel (drum cam indexer)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami susunan poros sejajar atau bersilangan pada cam berbentuk silinder beralur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami susunan poros sejajar atau bersilangan pada cam berbentuk silinder beralur.</p>
  <h4>Poin bahasan</h4><p>Silinder cam dengan alur heliks-lurus, cakram pengikut ber-roller di sisi turret.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengindeks cam barrel menempatkan alur gerak pada permukaan silinder yang memutar cakram ber-roller secara presisi, memadukan kehalusan hukum gerak cam dengan kekompakan wadah kotak tertutup (Norton, 2020, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur satu putaran silinder 360°: bagian melingkar tegak lurus sumbu menahan roller diam (dwell), sedangkan bagian miring heliks memindahkan roller maju satu stasiun.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu putaran cam 360°, bagian lurus 210° menghasilkan waktu diam 58,3%, sedangkan transisi heliks 150° mendorong meja berpindah mulus satu stasiun tanpa benturan masuk slot. Latihan: Berapa fraksi waktu diam bila bagian lurus alur meliputi 240°?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan prinsip kerja; pemesinan alur heliks 3D di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengindeks cam globoid Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamaartikan cam barrel pengindeks dengan cam drum biasa yang hanya menggerakkan tuas bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan cam barrel terhadap roda Geneva</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan keunggulan profil alur cam yang dapat dipilih bebas (sikloidal/polinomial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keunggulan profil alur cam yang dapat dipilih bebas (sikloidal/polinomial).</p>
  <h4>Poin bahasan</h4><p>Profil bebas kejut, beban lebih stabil, umur panjang dalam rendaman oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan roda Geneva yang selalu mengalami lompatan percepatan awal, pengindeks cam barrel dapat dipahat mengikuti kurva gerak bebas sentakan seperti sikloidal sehingga getaran dan kebisingan jauh lebih rendah (Uicker et al., 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga faktor: percepatan awal t = 0 (Geneva: melompat ≠ 0; Cam barrel: 0), rasio gerak-diam (Geneva: kaku pada n; Cam barrel: bebas dipilih), dan biaya (Geneva: lebih murah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada waktu indeks 0,3 s dan sudut meja 60°, cam barrel berprofil sikloidal menekan jerk puncak drastis dibanding Geneva 6 slot yang hentakannya langsung terasa di rangka. Latihan: Mengapa cam barrel tetap bekerja senyap pada laju di atas 120 siklus/menit?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual mekanis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan matriks seleksi Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cam barrel tidak dapat disesuaikan jumlah stasiunnya kecuali dibuat sangat besar.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi barrel sejajar (parallel shaft) vs barrel tegak lurus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenalkan perbedaan tata letak poros masukan dan keluaran di dalam rumah pengindeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan perbedaan tata letak poros masukan dan keluaran di dalam rumah pengindeks.</p>
  <h4>Poin bahasan</h4><p>Poros sejajar untuk beban ringkas datar; poros tegak lurus untuk meja putar vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Orientasi poros masukan-keluaran pada pengindeks cam menentukan kemudahan integrasi motor penggerak dan penataan konveyor di sekitar mesin produksi (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih orientasi berdasarkan ruang: jika motor dan meja harus rendah datar berdampingan, gunakan tipe sejajar; jika motor perlu di samping meja putar horizontal, gunakan tipe tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin perakitan meja datar, poros motor horizontal disambungkan langsung ke cam barrel bersumbu silang 90° dengan poros meja vertikal di atasnya sehingga menghemat tinggi mesin. Latihan: Sebutkan 1 keuntungan perawatan dari kotak pengindeks cam tertutup oli.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan tata letak mekanis tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aplikasi konveyor kemas Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang kotak pengindeks cam barrel miring tanpa memindahkan posisi lubang pernapasan oli (breather).</p>
  </details>
  <details>
  <summary><h3>D. Peran preload roller untuk menghilangkan backlash posisi diam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara kerja pasangan roller menjepit dinding alur agar meja benar-benar tanpa goyang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja pasangan roller menjepit dinding alur agar meja benar-benar tanpa goyang.</p>
  <h4>Poin bahasan</h4><p>Kontak dua sisi alur tanpa kelonggaran bebas, kekakuan sudut tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menyetel jarak sumbu atau menggunakan pasangan roller preloaded pada alur lurus diam, pengindeks cam barrel meniadakan celah bolak-balik (zero backlash) saat meja berhenti (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa beban operasi tidak melebihi kapasitas preload; bila gaya luar lebih kecil dari preload, meja tetap kaku sempurna di posisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada radius meja 250 mm, menghilangkan backlash 0,04° langsung menghilangkan goyang tepi sebesar 0,17 mm tanpa memerlukan pin pengunci eksternal pada beban ringan! Latihan: Apa akibat bila preload roller disetel terlalu ketat?</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar zero-backlash; prosedur penyetelan pabrikan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke penguncian meja Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Memutar poros keluaran secara paksa menggunakan kunci pipa saat roller sedang terkunci di pita diam.</p>
  </details>
  <details>
  <summary><h3>E. Pedoman ringkas pemilihan cam barrel beban sedang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum informasi inti yang wajib disiapkan saat membaca katalog pengindeks cam barrel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum informasi inti yang wajib disiapkan saat membaca katalog pengindeks cam barrel.</p>
  <h4>Poin bahasan</h4><p>Jumlah stasiun, sudut gerak α_m, torsi inersia puncak, laju siklus maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan pengindeks cam barrel dari katalog pabrikan memerlukan empat data kunci yang semuanya telah dipelajari dalam buku ini: jumlah stasiun, rasio gerak-diam, momen inersia beban, dan rpm penggerak (Norton, 2020, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan lembar data 4 baris sebelum memilih ukuran housing katalog dan tambahkan faktor keamanan torsi terhadap start/stop mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja 8 stasiun berinersia 1,2 kg·m² pada 60 cpm dengan sudut gerak 150° (t_m = 0,417 s) langsung menghasilkan torsi inersia dasar untuk dicocokkan ke tabel kapasitas katalog. Latihan: Sebutkan satu alasan mengapa kopling pembatas torsi (torque limiter) lazim dipasang di poros keluaran cam barrel.</p>
  <h4>Batas Cakupan</h4><p>Panduan persiapan spesifikasi dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian pengindeks cam sebelum contoh pengaman ratchet Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran cam barrel hanya dari diameter luar meja tanpa menghitung momen inersia benda kerja di atasnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Ratchet pada Dongkrak dan Katrol Tangan sebagai Pengaman Beban Sekilas</h2></summary>
<p><strong>Catatan:</strong> Melihat sisi lain mekanisme ratchet: bukan penggerak indeks cepat, melainkan penahan beban gravitasi demi keselamatan.</p>
  <details>
  <summary><h3>A. Fungsi pawl penahan beban (hold-back) pada katrol tangan dan winch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa mekanisme angkat manual tidak boleh hanya mengandalkan tenaga operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa mekanisme angkat manual tidak boleh hanya mengandalkan tenaga operator.</p>
  <h4>Poin bahasan</h4><p>Torsi angkat searah maju; gravitasi mendorong balik → ditahan pawl secara otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada katrol tangan dan derek kabel (winch), roda ratchet dan pawl bertindak sebagai rem pengaman mekanis searah yang langsung mengunci beban seketika bila operator melepas engkol (Mabie dan Reinholtz, 1987, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan orientasi gigi mengizinkan putaran naik tanpa hambatan (pawl melompati punggung gigi) dan langsung mengunci penuh saat putaran cenderung turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika engkol winch menanggung beban tarik 2.500 N pada drum berjari-jari 0,08 m (torsi 200 N·m) dan radius ratchet 0,10 m, maka satu gigi pawl memikul gaya tahan F = 200/0,10 = 2.000 N! Latihan: Hitung gaya pada gigi pawl jika radius ratchet diperbesar menjadi 0,16 m.</p>
  <h4>Batas Cakupan</h4><p>Prinsip keamanan dasar mekanis; sertifikasi alat angkat resmi di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan syarat penguncian Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang roda ratchet terbalik sehingga engkol berputar bebas turun dan hanya mengunci saat diangkat.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan ratchet pada dongkrak mekanis (ratchet jack)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan gerak naik-turun tuas pendek untuk mengangkat beban berat secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gerak naik-turun tuas pendek untuk mengangkat beban berat secara bertahap.</p>
  <h4>Poin bahasan</h4><p>Tuas pengungkit panjang, ratchet menumpuk energi sedikit demi sedikit per langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dongkrak ratchet memadukan keuntungan mekanis tuas panjang dengan kunci langkah searah sehingga beban ratusan kilogram dapat dinaikkan bertahap menggunakan ruang ayun terbatas (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan siklus satu ayunan: angkat tuas (pawl dorong mengait naik) → tekan tuas turun (beban naik satu gigi dan langsung terkunci pawl penahan).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila satu langkah tuas mengangkat beban 4.000 N setinggi 6 mm dengan gaya tangan 200 N pada ayun efektif 150 mm, keuntungan mekanis ideal mencapai 150/6 = 25× (gaya nyata sedikit di atas 200 N karena gesekan). Latihan: Mengapa tuas dongkrak terasa tidak langsung jatuh saat tangan dilepas di tengah langkah?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kerja pengantar tanpa perhitungan ulir pengangkat terpisah.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan aplikasi beban lambat Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Melepas tuas sambil membuka kunci pawl penahan tanpa memegang beban dengan stabil.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme pelepasan beban terkendali (lowering) pada ratchet pengaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengerti mengapa beban tidak boleh diturunkan dengan hanya mencabut pawl tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerti mengapa beban tidak boleh diturunkan dengan hanya mencabut pawl tiba-tiba.</p>
  <h4>Poin bahasan</h4><p>Rem gesek otomatis (load brake), pelepasan gigi satu per satu, atau tuas pembalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada katrol tangan berat, menurunkan beban dengan mencabut pawl pengaman secara langsung akan membuat beban jatuh bebas dan engkol berputar sangat berbahaya, sehingga rem beban gesek selalu menyertainya (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mekanisme rem penekan pelat (Weston load brake) yang membuat operator harus memutar engkol mundur sedikit agar beban turun terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 500 kg yang jatuh bebas setinggi 1 meter memiliki energi kinetik 4.905 J — jauh melampaui kemampuan tangan manusia untuk menahan engkol yang berputar! Latihan: Mengapa dongkrak ratchet kecil sering dilengkapi tombol pembalik untuk menurunkan satu gigi per langkah?</p>
  <h4>Batas Cakupan</h4><p>Konsep keselamatan dasar alat angkat manual.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan kebutuhan rem overhauling Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Mencongkel pawl penahan menggunakan obeng saat katrol sedang menggantung beban berat.</p>
  </details>
  <details>
  <summary><h3>D. Faktor keamanan dan inspeksi wajib ratchet pengaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan standar kehati-hatian ekstra pada komponen penahan beban manusia atau barang berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar kehati-hatian ekstra pada komponen penahan beban manusia atau barang berat.</p>
  <h4>Poin bahasan</h4><p>Faktor keamanan tinggi (≥ 4 pada alat angkat tipikal), inspeksi pegas dan ujung gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan ratchet pengumpan kertas ringan, kegagalan satu gigi atau satu pegas pawl pada katrol pengaman berpotensi menyebabkan kecelakaan fatal sehingga faktor keamanan dan inspeksi rutin jauh lebih ketat (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa empat titik sebelum pemakaian: (1) ketajaman sudut gigi ratchet; (2) tidak ada retak akar gigi; (3) kekuatan pegas pawl; (4) kekokohan baut/pin tumpu pawl.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban nominal 2.000 N, rancangan penahan ratchet keselamatan umumnya diuji tahan terhadap gaya statis minimal 8.000 N (faktor keamanan 4×) tanpa deformasi permanen. Latihan: Sebutkan bahaya utama bila pegas pawl katrol patah di tengah pekerjaan pengangkatan.</p>
  <h4>Batas Cakupan</h4><p>Pedoman keselamatan umum tingkat ajar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pola aus ujung gigi Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Mengelas sambungan gigi ratchet yang retak sembarangan tanpa perlakuan panas dan uji beban ulang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan peran ganda ratchet di dunia rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan dua wajah mekanisme ratchet: penggerak indeks dan pengaman searah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan dua wajah mekanisme ratchet: penggerak indeks dan pengaman searah.</p>
  <h4>Poin bahasan</h4><p>Penggerak bertahap (umpan/jam) vs pengaman beban (winch/dongkrak/konveyor miring).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu prinsip geometri sederhana gigi asimetris dan pawl mampu melayani dua fungsi vital yang sangat berbeda: mengubah ayunan menjadi gerak maju bertahap serta mencegah putaran balik berbahaya (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan keduanya saat merancang: ratchet penggerak mengutamakan kelancaran langkah dan keausan rendah, sedangkan ratchet pengaman mengutamakan kekuatan puncak dan keandalan penguncian 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor batu bara miring menggunakan ratchet penahan balik (backstop) di poros atas agar seluruh muatan tidak meluncur mundur saat listrik padam mendadak. Latihan: Berikan 1 contoh penggunaan ratchet pengaman lain pada kehidupan sehari-hari.</p>
  <h4>Batas Cakupan</h4><p>Penutup pembahasan aplikasi ratchet.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan akhir batas ketepatan mekanis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai desain pegas ringan milik pengumpan kertas pada sistem backstop beban berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Batas Ketepatan Kedudukan Mekanisme Intermiten Mekanis</h2></summary>
<p><strong>Catatan:</strong> Evaluasi akhir seluruh sumber kesalahan posisi, pengulangan (repeatability), dan batas fisik mekanisme intermiten mekanis.</p>
  <details>
  <summary><h3>A. Membedakan akurasi (accuracy) dan ketepatan ulang (repeatability)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami dua metrik posisi yang sering tertukar dalam spesifikasi mesin pengindeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua metrik posisi yang sering tertukar dalam spesifikasi mesin pengindeks.</p>
  <h4>Poin bahasan</h4><p>Akurasi = dekat ke sudut target nominal; Repeatability = sebaran antar siklus di titik sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin perakitan otomatis, ketepatan pengulangan (repeatability) sering kali lebih penting daripada akurasi absolut karena perkakas stasiun dapat dikalibrasi sekali mengikuti posisi henti aktual meja (Norton, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur posisi henti selama 20 siklus berurutan: selisih rata-rata terhadap sudut ideal adalah kesalahan akurasi, sedangkan rentang sebaran maksimum-minimum adalah repeatability.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja yang selalu berhenti di 60,12° ± 0,01° memiliki kesalahan akurasi +0,12° namun repeatability sangat baik (±0,01°); stasiun bor cukup digeser 0,12° sekali saja saat penyetelan awal. Latihan: Mana yang lebih sulit diperbaiki di pabrik: kesalahan akurasi konstan atau repeatability buruk?</p>
  <h4>Batas Cakupan</h4><p>Definisi metrologi dasar untuk pengindeks meja.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan toleransi jig Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menyebut dua angka tersebut sama padahal menyangkut masalah mekanis yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Sumber kesalahan geometris dan toleransi pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan lima sumber utama penyimpangan sudut pada roda Geneva, ratchet, dan cam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima sumber utama penyimpangan sudut pada roda Geneva, ratchet, dan cam.</p>
  <h4>Poin bahasan</h4><p>Pembagian sudut slot, eksentrisitas poros, jarak sumbu C, celah pin-slot, defleksi elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kesalahan kedudukan mekanisme intermiten merupakan akumulasi dari ketelitian pemesinan sudut indeks, kelurusan jarak antar-poros, serta kelonggaran pasangan pengunci dan bantalan (Uicker et al., 2017, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri rantai kesalahan dari motor ke benda kerja: poros engkol → celah pin-slot → pembagian sudut slot → bantalan meja → dudukan jig di tepi luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan pembagian sudut slot 0,03° ditambah kelonggaran pengunci 0,02° dan defleksi meja 0,01° dapat menumpuk hingga ±0,06° (±0,31 mm pada radius meja 300 mm). Latihan: Sebutkan 2 sumber kesalahan yang membesar seiring lama pemakaian mesin.</p>
  <h4>Batas Cakupan</h4><p>Analisis tumpukan toleransi tingkat pengantar tanpa simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan aus pin Bab 16.E.</p>
  <h4>Kesalahan umum</h4><p>Menuntut presisi jig ±0,05 mm memakai komponen yang toleransi slotnya sendiri sudah setara ±0,15 mm.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh ekspansi termal dan keausan jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung pergeseran kecil ukuran meja dan jarak sumbu saat mesin bekerja panas terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran kecil ukuran meja dan jarak sumbu saat mesin bekerja panas terus-menerus.</p>
  <h4>Poin bahasan</h4><p>ΔL = α_termal · L · ΔT (baja ≈ 11,5×10⁻⁶ /°C; aluminium ≈ 23×10⁻⁶ /°C).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanasan oli kotak pengindeks dan gesekan ruang kerja selama berjam-jam menyebabkan pemuaian meja maupun rangka sehingga menggeser posisi stasiun relatif terhadap perkakas luar (Mabie dan Reinholtz, 1987, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pemuaian radial meja ΔR = α_termal·R·ΔT dari suhu ruang ke suhu operasi stabil, lalu bandingkan dengan kelonggaran pin penuntun.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja aluminium berjari-jari 300 mm yang memanas ΔT = 20 °C memuai sebesar ΔR = 23×10⁻⁶×300×20 = 0,14 mm — cukup untuk membuat lubang jig terasa seret pada pin penuntun yang terlalu rapat! Latihan: Hitung pemuaian yang sama jika bahan meja diganti baja.</p>
  <h4>Batas Cakupan</h4><p>Hitungan linier sederhana tanpa distribusi suhu tidak seragam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas kerja termal dan keausan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi presisi tertinggi mesin tepat saat masih dingin tanpa memperhitungkan pemuaian suhu operasi.</p>
  </details>
  <details>
  <summary><h3>D. Tipikal angka ketepatan keluarga mekanisme intermiten</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan acuan realistis orde ketepatan dari ratchet hingga cam globoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan realistis orde ketepatan dari ratchet hingga cam globoid.</p>
  <h4>Poin bahasan</h4><p>Ratchet: kasar (±0,2°–1°); Geneva: sedang (±0,05°–0,15°); Cam globoid/barrel: tinggi (±0,005°–0,02°).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap keluarga pengindeks memiliki plafon ketepatan posisi alami yang sangat dipengaruhi oleh cara penguncian diam serta adanya preload atau shot-pin tambahan (Rattan, 2014, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan toleransi produk pada radius stasiun terhadap plafon sudut tipikal keluarga mekanisme sebelum merinci desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja radius 250 mm, Geneva dengan ketepatan tipikal ±0,08° (±0,35 mm) memenuhi perakitan komponen besar, sedangkan perakitan elektronik mikro (±0,05 mm) menuntut cam presisi atau shot-pin luar. Latihan: Tentukan batas toleransi linear pada R = 200 mm untuk cam berketepatan ±0,01°.</p>
  <h4>Batas Cakupan</h4><p>Angka orde panduan rekayasa umum; nilai aktual merujuk ke spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali perbandingan seluruh keluarga Bab 4, 17, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang roda Geneva pemotongan laser biasa untuk aplikasi yang membutuhkan ketepatan ±0,01 mm.</p>
  </details>
  <details>
  <summary><h3>E. Latihan rangkuman akhir dan jembatan ke Buku 52</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum kompetensi penuh Buku 51 sekaligus membuka jembatan ke topik fluktuasi energi poros Buku 52.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kompetensi penuh Buku 51 sekaligus membuka jembatan ke topik fluktuasi energi poros Buku 52.</p>
  <h4>Poin bahasan</h4><p>Integrasi ratchet, Geneva eks/int, star wheel, sprag, pengunci, serta batas ketepatan → Buku 52.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah menguasai mekanisme pembentuk gerak bertahap pada Buku 51, langkah berikutnya adalah menganalisis mesin yang berdenyut dan meratakan fluktuasi momen puntir menggunakan roda gila pada Buku 52 (Norton, 2020, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan evaluasi ringkas: (1) hitung f_d Geneva eks n = 6; (2) sebutkan syarat penguncian ratchet; (3) cantumkan transisi ke diagram momen puntir Buku 52.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Geneva eksternal n = 6, f_d = (6+2)/12 = 66,7% dan rasio puncak ω = 1,00; pada R = 300 mm, deviasi ±0,05° = ±0,26 mm. Jembatan ke Buku 52: seluruh mekanisme intermiten yang menyerap energi secara terputus-putus membuat torsi poros penggerak berdenyut, dan cara meratakannya memakai roda gila dibahas tuntas di Buku 52! Latihan: Mengapa mekanisme pengindeks berbeban kejut berat sering dipasang bersama roda gila pada poros penggeraknya?</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 51 langsung ke Buku 52 (Mesin yang Berdenyut &amp; Roda Gila).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke Buku 52 tanpa menyadari kaitan antara beban kerja intermiten dan fluktuasi energi poros engkol.</p>
  </details>
</details>
