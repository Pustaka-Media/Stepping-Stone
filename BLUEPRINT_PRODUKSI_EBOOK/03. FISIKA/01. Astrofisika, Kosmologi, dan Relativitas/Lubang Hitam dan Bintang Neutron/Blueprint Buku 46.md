<h1>Merger Biner Padat: Gelombang Gravitasi</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> GW150914; inspiral-merger-ringdown; deteksi LIGO/Virgo/KAGRA; bentuk gelombang dan parameter; GW170817 kilonova dan multi-messenger; peran di kosmologi (standard sirens) dan astrofisika; masa depan pengamatan (LISA, Einstein Telescope, Cosmic Explorer). TIDAK membahas relativitas umum teori penuh (milik Buku 48 (Astrofisika, Kosmologi, dan Relativitas) dan Buku 53 (Astrofisika, Kosmologi, dan Relativitas)), tidak membahas pulsar timing arrays (milik Buku 43 (Astrofisika, Kosmologi, dan Relativitas)).</p>

<p><strong>Ringkasan Arsitektur:</strong> Blueprint ini memuat 18 bab dan 96 subbab yang disusun berjenjang mulai dari taksonomi sumber biner padat dan evolusi inspiral-merger-ringdown, studi kasus GW150914, arsitektur detektor serta anggaran derau LIGO/Virgo/KAGRA, pemfilteran cocok, pemodelan gelombang dan inferensi Bayesian, lokalisasi langit multi-detektor, analisis GW170817–AT 2017gfo–GRB 170817A, sirine standar dan kosmologi, populasi katalog GWTC-1 hingga GWTC-4.0/5.0, uji empiris relativitas umum, hingga observatorium generasi ketiga di darat (ET dan CE) dan misi antariksa LISA. Seluruh nilai fisis memakai satuan SI atau satuan astrofisika baku (M☉, Mpc, Hz, s, erg) dan merujuk pada literatur primer yang tercantum pada Daftar Pustaka Utama di akhir berkas.</p>

<details>
<summary><h2>Bab 1: Kedudukan Gelombang Gravitasi dari Biner Padat dan Peta Spektrum Frekuensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan posisi merger biner padat—lubang hitam biner (BBH), bintang neutron biner (BNS), dan sistem campuran lubang hitam–bintang neutron (NSBH)—di dalam spektrum frekuensi gelombang gravitasi tanpa menurunkan ulang persamaan medan Einstein penuh maupun membahas susunan pewaktu pulsar (PTA).</p>

  <details>
  <summary><h3>A. Taksonomi Sumber Biner Padat: BBH, BNS, dan NSBH</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tiga kelas utama sistem biner kompak berdasarkan massa komponen, kekompakan, dan sifat elektromagnetik pasangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan sistem biner padat menjadi BBH, BNS, dan NSBH serta mengaitkan rentang massa masing-masing dengan frekuensi merger karakteristik dan potensi korespondensi elektromagnetik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan batas massa bintang neutron terhadap lubang hitam bermassa bintang; definisi kekompakan benda padat; peran materi barionik pada BNS dan NSBH; implikasi ketiadaan materi tampak pada BBH murni terhadap strategi pengamatan multi-utusan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BBH (Binary Black Hole): pasangan dua lubang hitam; BNS (Binary Neutron Star): pasangan dua bintang neutron bermassa tipikal sekitar 1,1–2,2 massa matahari (M☉); NSBH: satu lubang hitam dan satu bintang neutron; kekompakan C = G·M/(R·c²) tak berdimensi, dengan C = 0,5 untuk horizon lubang hitam Schwarzschild dan C ≈ 0,15–0,25 untuk bintang neutron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala frekuensi orbit saat mendekati pemisahan akhir diperkirakan melalui f_ISCO ≈ 4400 Hz · (M☉ / M_total) untuk batas orbit lingkaran stabil terdalam Schwarzschild (ISCO); nilai massa total lebih besar menghasilkan frekuensi puncak lebih rendah. Prosedur klasifikasi: (1) identifikasi massa komponen sumber m₁ dan m₂; (2) periksa rasio massa q = m₂/m₁; (3) estimasi f_ISCO dan pita sensitivitas detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk BNS bermassa total 2,74 M☉ (serupa GW170817), f_ISCO ≈ 4400/2,74 ≈ 1606 Hz; untuk BBH bermassa total 65 M☉ (serupa GW150914), f_ISCO ≈ 4400/65 ≈ 68 Hz. Latihan: hitung estimasi f_ISCO untuk NSBH bermassa m₁ = 8 M☉ dan m₂ = 1,4 M☉ (M_total = 9,4 M☉) lalu tentukan apakah puncak inspiralnya masuk ke pita optimal interferometer darat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan struktur Tolman–Oppenheimer–Volkoff maupun teori relativitas umum penuh (milik Buku 48 dan Buku 53); pembahasan dibatasi pada sifat observasional biner padat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk perhitungan massa chirp di Bab 2 serta klasifikasi populasi GWTC di Bab 15. <strong>Sumber:</strong> Abbott et al. (2016a, PRL 116, 061102); Abbott et al. (2017a, PRL 119, 161101).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas frekuensi merger dengan massa komponen terbesar saja, padahal frekuensi ISCO dikendalikan oleh massa total M_total = m₁ + m₂.</p>
  </details>

  <details>
  <summary><h3>B. Spektrum Frekuensi Gelombang Gravitasi dan Jendela Observasi</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan pita frekuensi gelombang gravitasi dengan jenis observatorium yang peka terhadapnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pita audio (10 Hz–10 kHz), milihertz (0,1 mHz–1 Hz), dan nanohertz (nHz) terhadap instrumen deteksi serta memisahkan wilayah cakupan LVK, LISA, dan PTA.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang pita audio untuk interferometer darat generasi kedua (LIGO, Virgo, KAGRA) dan generasi ketiga (ET, CE); pita milihertz untuk interferometer antariksa LISA; penempatan singkat pita nanohertz sebagai konteks pembanding tanpa mengulas mekanisme PTA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_GW: frekuensi gelombang gravitasi (Hz), dengan f_GW = 2·f_orb untuk mode kuadrupol dominan orbit melingkar; sensitivitas regangan h tanpa dimensi; pita frekuensi sensitif instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan antara panjang lengan detektor L dan frekuensi resonansi kasar mengikuti skala c/(2L) untuk batas panjang gelombang bebas, meskipun rongga Fabry–Pérot meningkatkan waktu simpan foton. Prosedur pemetaan: tentukan massa total biner → hitung f_GW pada tahap inspiral hingga merger → cocokkan dengan pita 10–1000 Hz (darat) atau 0,1 mHz–0,1 Hz (LISA).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biner lubang hitam bermassa supermasif (M_total = 10⁶ M☉) memiliki f_ISCO ≈ 4,4 mHz, tepat di tengah pita sensitivitas LISA, sedangkan BBH 60 M☉ memiliki f_ISCO ≈ 73 Hz di pita LIGO. Latihan: tentukan jendela frekuensi dominan bagi biner katai putih ZTF J1539+5027 dengan periode orbit 6,91 menit (414,6 s), sehingga f_GW = 2/414,6 ≈ 4,82 mHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pita nanohertz dan metode pewaktuan pulsar (PTA) dikecualikan secara eksplisit (milik Buku 43) dan hanya disebut sebagai patokan batas bawah spektrum.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perbandingan interferometer darat (Bab 5) dengan misi antariksa LISA (Bab 18). <strong>Sumber:</strong> ESA (2024, LISA Factsheet); Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>C. Polarisasi Plus dan Silang sebagai Respons Geometri Detektor</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan efek pasang surut dua polarisasi tensor gelombang gravitasi pada jarak bebas dua pasang cermin ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perubahan panjang relatif lengan interferometer akibat gelombang gravitasi berpolarisasi plus (h_+) dan silang (h_×).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep regangan ruang-waktu tak berdimensi h = ΔL/L; orientasi sumbu polarisasi h_+ dan h_× yang terpisah sudut 45°; respons kuadrupolar lengan L tegak lurus; pengaruh sudut inklinasi biner ι terhadap rasio kedua polarisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Regangan h (tanpa satuan); polarisasi h_+ dan h_×; fungsi pola antena detektor F_+ dan F_× yang bergantung pada posisi langit (θ, φ) dan sudut polarisasi ψ; sudut inklinasi ι antara sumbu momentum sudut orbit dan garis pandang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal regangan terukur pada detektor ditulis sebagai h(t) = F_+(θ, φ, ψ)·h_+(t) + F_×(θ, φ, ψ)·h_×(t). Untuk mode dominan kuadrupol biner melingkar, amplitudo h_+ ∝ (1 + cos²ι)/2 dan h_× ∝ cos ι. Prosedur analisis respons: tentukan (θ, φ, ψ) → hitung F_+, F_× → kombinasikan dengan h_+, h_× berdasarkan sudut ι.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat biner dilihat tepat dari sumbu orbit (face-on, ι = 0°), polarisasi h_+ dan h_× memiliki amplitudo setara (polarisasi melingkar); saat dilihat dari bidang orbit (edge-on, ι = 90°), h_× = 0 sehingga sinyal terpolarisasi linear. Latihan: bandingkan rasio amplitudo h_+/h_× pada ι = 30° dan ι = 60°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tensor metrik linierisasi ataupun identitas Bianchi dari teori relativitas umum penuh (milik Buku 48).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pembahasan pola antena jaringan LVK (Bab 5) dan degenerasi jarak–inklinasi (Bab 9). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2019, PRX 9, 011001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap detektor LIGO dapat langsung melihat polarisasi dari satu arah mana pun dengan sensitivitas sama, padahal titik buta muncul bila F_+ dan F_× keduanya mendekati nol.</p>
  </details>

  <details>
  <summary><h3>D. Energi Radiasi Kuadrupol dan Hukum Kekekalan pada Biner Kompak</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa sistem biner padat mampu memancarkan luminositas gelombang gravitasi melebihi cahaya gabungan bintang di alam semesta teramati saat merger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala luminositas dan kehilangan massa-energi ekuivalen selama penggabungan biner padat memakai pendekatan energi radiasi.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan radiasi monopol dan dipol dalam gravitasi; dominasi radiasi kuadrupol; skala luminositas Planck sebagai batas atas fisik c⁵/G; konversi defisit massa ΔM·c² menjadi energi gelombang gravitasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luminositas gelombang gravitasi L_GW (W atau erg/s); defisit massa ΔM = M_1 + M_2 − M_f (kg atau M☉); kecepatan cahaya c = 2,9979×10⁸ m/s; konstanta gravitasi G = 6,6743×10⁻¹¹ m³·kg⁻¹·s⁻².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus energi teradiasi E_rad = (M_1 + M_2 − M_f)·c²; luminositas skala alami c⁵/G ≈ 3,63×10⁵² W (3,63×10⁵⁹ erg/s), dengan daya puncak BBH bermassa setara berada di orde 10⁻³·c⁵/G. Prosedur: hitung ΔM dari massa komponen dan massa akhir → konversi ke joule memakai M☉·c² ≈ 1,787×10⁴⁷ J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW150914, selisih massa sekitar 3,0 M☉ dikonversi menjadi energi E_rad ≈ 3,0 × 1,787×10⁴⁷ J ≈ 5,36×10⁴⁷ J (5,36×10⁵⁴ erg) dalam pecahan detik. Latihan: bila sebuah BBH simetris memancarkan 5% dari massa total 50 M☉, hitung total energi radiasi dalam joule dan bandingkan dengan energi keluaran Matahari selama 10 miliar tahun (~1,2×10⁴⁴ J).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kuadrupol Einstein dari prinsip aksi maupun pseudo-tensor energi-momentum Landau–Lifshitz.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat dasar gelombang gravitasi dengan hasil pengukuran parameter massa sisa GW150914 (Bab 4). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2016c, PRL 116, 131102).</p>
  </details>

  <details>
  <summary><h3>E. Pergeseran Merah Kosmologis dan Hubungan Kerangka Sumber terhadap Kerangka Detektor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana ekspansi alam semesta meregangkan frekuensi gelombang gravitasi dan menaikkan massa semu yang diukur di Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi massa kerangka detektor menjadi massa kerangka sumber menggunakan pergeseran merah z.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan antara massa kerangka sumber (m_src) dan massa kerangka detektor (m_det); ketidakterpisahan (degenerasi) massa dan z dari sinyal gelombang gravitasi murni; skala jarak luminositas D_L pada amplitudo regangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>z: pergeseran merah kosmologis tak berdimensi; m_det = (1 + z)·m_src; frekuensi teramati f_det = f_src/(1 + z); D_L: jarak luminositas (Mpc atau Gpc).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Transformasi dasar: m_det = (1 + z)·m_src dan M_c,det = (1 + z)·M_c,src, sementara amplitudo h ∝ M_c,det^(5/3)·f_det^(2/3)/D_L. Prosedur: ukur M_c,det dan D_L dari bentuk gelombang → estimasi z dari model kosmologi (atau dari galaksi inang elektromagnetik) → hitung m_src = m_det/(1 + z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW150914, D_L ≈ 410 Mpc bersesuaian dengan z ≈ 0,09; apabila massa chirp kerangka detektor terukur sekitar 30,5 M☉, maka massa chirp kerangka sumber M_c,src ≈ 30,5/1,09 ≈ 28,0 M☉. Latihan: jika sebuah merger BBH terdeteksi pada z = 0,50 dengan m₁,det = 45 M☉ dan m₂,det = 30 M☉, tentukan massa komponen sebenarnya di kerangka sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan metrik Friedmann–Lemaître–Robertson–Walker tidak dibahas di sini; ekspansi diperlakukan sebagai parameter observasional z dan D_L.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib untuk analisis sirine standar (Bab 14) dan populasi BBH berjarak jauh (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2016c, PRL 116, 131102).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Isyarat Inspiral Newtonian dan Massa Chirp sebagai Observabel Utama</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah fase inspiral kuasi-melingkar pada orde Newtonian paling awal (0PN), memperlihatkan bagaimana laju kenaikan frekuensi dan amplitudo mengungkapkan massa chirp lebih presisi daripada massa masing-masing komponen.</p>

  <details>
  <summary><h3>A. Dinamika Inspiral Kuasi-Melingkar dan Evolusi Frekuensi Chirp</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan peluruhan energi orbit gravitasi terhadap percepatan kenaikan frekuensi dan amplitudo isyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan pola chirp (kenaikan serempak frekuensi dan amplitudo menjelang merger) serta menghitung laju perubahan frekuensi df/dt.</p>
  <h4>Poin bahasan</h4>
  <p>Keseimbangan daya radiasi kuadrupol terhadap kehilangan energi orbit Newtonian; evolusi jari-jari orbit r(t) menuju kolaps; profil waktu-ke-coalescence τ = t_c − t.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_GW: frekuensi gelombang gravitasi (Hz); df/dt: laju perubahan frekuensi (Hz/s); M_c: massa chirp (kg atau M☉); t_c: waktu penggabungan (coalescence).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju evolusi frekuensi orde terdepan adalah df/dt = (96/5)·π^(8/3)·(G·M_c/c³)^(5/3)·f^(11/3). Prosedur estimasi: ukur f dan df/dt pada spektrogram waktu–frekuensi → selesaikan untuk M_c menggunakan pangkat 3/5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semakin tinggi M_c, semakin cepat sinyal menyapu pita 30–300 Hz: BBH 60 M☉ bertahan kurang dari 0,3 detik di pita LIGO, sedangkan BNS 2,7 M☉ (GW170817) bertahan sekitar 100 detik. Latihan: bandingkan rasio durasi dalam pita untuk dua biner bermassa chirp 1,188 M☉ dan 28 M☉ pada frekuensi awal yang sama (skala τ ∝ M_c^(−5/3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan koreksi post-Newtonian orde tinggi (1PN, 1,5PN) maupun efek eksentrisitas besar (dibahas pada Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran langsung M_c pada GW150914 (Bab 4) dan GW170817 (Bab 11). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2017a, PRL 119, 161101).</p>
  </details>

  <details>
  <summary><h3>B. Definisi Massa Chirp dan Rasio Massa Simetris</h3></summary>

  <p><strong>Catatan:</strong> Membedah kombinasi massa yang mengendalikan fase gelombang pada orde paling dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa chirp M_c dan rasio massa simetris η dari dua massa komponen m₁ dan m₂ serta menjelaskan sifat degenerasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk aljabar M_c dan η; batas fisik 0 kurang dari η ≤ 0,25 dengan nilai maksimum tercapai pada massa setara m₁ = m₂; alasan pengamatan inspiral awal sulit memisahkan m₁ dan m₂ secara individu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_total = m₁ + m₂; η = m₁·m₂ / (m₁ + m₂)² (rasio massa simetris); q = m₂/m₁ ≤ 1; M_c = (m₁·m₂)^(3/5) / (m₁ + m₂)^(1/5) = M_total·η^(3/5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus bolak-balik: jika M_c dan η diketahui, maka M_total = M_c·η^(−3/5), dan m₁,₂ = (M_total/2)·(1 ± √(1 − 4η)). Prosedur: hitung M_total dan q → hitung η = q/(1+q)² → hitung M_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk GW150914 (m₁ = 36 M☉, m₂ = 29 M☉): M_total = 65 M☉, η = (36×29)/65² ≈ 0,2471, dan M_c ≈ 65 × (0,2471)^(3/5) ≈ 28,1 M☉. Latihan: hitung M_c dan η untuk pasangan bintang neutron simetris m₁ = m₂ = 1,4 M☉.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi spin–orbit yang memisahkan degenerasi m₁–m₂ secara praktis dibahas di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membandingkan sifat populasi biner dalam katalog GWTC-3 dan GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016c, PRL 116, 131102); Abbott et al. (2017a, PRL 119, 161101).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap massa chirp sama dengan rata-rata aritmetika (m₁ + m₂)/2; kenyataannya M_c selalu lebih kecil daripada rata-rata aritmetika dan mendekati ~0,435·M_total pada sistem bermassa setara.</p>
  </details>

  <details>
  <summary><h3>C. Sisa Waktu hingga Penggabungan dan Jumlah Siklus dalam Pita</h3></summary>

  <p><strong>Catatan:</strong> Menghitung berapa lama biner kompak berada di pita sensitivitas detektor dan mengapa sistem bermassa rendah sangat kaya siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tinggal τ(f) dan jumlah siklus gelombang N_cyc dari frekuensi f_min hingga merger.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan τ ∝ M_c^(−5/3)·f^(−8/3); keuntungan sinyal panjang bagi presisi pengukuran fase; perbandingan antara BNS (ratusan hingga ribuan siklus) dan BBH berat (beberapa siklus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ: waktu tersisa hingga merger (s); N_cyc: jumlah siklus gelombang gravitasi tanpa satuan; f_min: frekuensi ambang bawah detektor (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasi df/dt memberikan τ(f) = (5/256)·(π·f)^(−8/3)·(G·M_c/c³)^(−5/3) dan N_cyc = ∫ f·dt ≈ (1/(32·π^(8/3)))·(G·M_c·f_min/c³)^(−5/3). Prosedur: tentukan f_min (misalnya 30 Hz pada LIGO O2 atau 2 Hz pada ET) → hitung τ dan N_cyc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan G·M☉/c³ ≈ 4,9255×10⁻⁶ s, BNS bermassa chirp 1,188 M☉ mulai dari f_min = 24 Hz menghabiskan sekitar 101,3 s (sedangkan dari f_min = 30 Hz sekitar 55,9 s) dan ribuan siklus sebelum merger, yang memungkinkan penentuan M_c GW170817 dengan ketidakpastian di bawah 0,4%. Latihan: hitung peningkatan faktor waktu tinggal τ bila f_min diturunkan dari 20 Hz ke 2 Hz pada Einstein Telescope.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku pada pendekatan Newtonian 0PN tanpa gangguan efek pasang surut materi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi ilmiah penurunan batas frekuensi bawah Einstein Telescope (Bab 17) dan peringatan dini multi-utusan (Bab 10). <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>D. Amplitudo Regangan, Jarak Luminositas, dan Keterbatasan Sumber Tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana amplitudo inspiral memberi ukuran jarak absolut sekaligus memperlihatkan degenerasi terhadap sudut inklinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung orde magnitudo regangan h pada jarak kosmologis dan menjelaskan mengapa jarak D_L berdegenerasi dengan cos ι.</p>
  <h4>Poin bahasan</h4>
  <p>Skala amplitudo h ∝ M_c^(5/3)·f^(2/3)/D_L; kemandirian dari tangga jarak kosmik; hubungan kuat antara h_+, h_× dan sudut inklinasi ι yang memperlebar ketidakpastian D_L.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h: regangan gelombang gravitasi; D_L: jarak luminositas (Mpc); ι: sudut inklinasi (rad atau derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Orde amplitudo: h ≈ (4/D_L)·(G·M_c/c²)^(5/3)·(π·f/c)^(2/3) untuk orientasi optimal face-on. Prosedur: gabungkan pengukuran M_c dari fase dan h dari amplitudo untuk menyelesaikan D_L secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk GW150914 pada D_L ≈ 410 Mpc dan puncak f ≈ 150–250 Hz, amplitudo regangan puncak mencapai h ≈ 1,0×10⁻²¹, setara perubahan panjang lengan 4 km sekitar 4×10⁻¹⁸ m (kira-kira 1/425 diameter proton, dengan diameter proton ≈ 1,7×10⁻¹⁵ m). Latihan: hitung berapa kali lipat amplitudo h bertambah jika jarak suatu biner identik dikurangi dari 400 Mpc menjadi 40 Mpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan solusi pemisahan degenerasi lewat mode harmonik tinggi maupun sinyal elektromagnetik (dibahas pada Bab 9 dan Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi konsep sirine standar (standard sirens) di Bab 14. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2017b, Nature 551, 85).</p>
  </details>

  <details>
  <summary><h3>E. Domain Frekuensi: Pendekatan Fase Stasioner (SPA)</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan sinyal chirp domain waktu ke representasi domain frekuensi yang efisien untuk analisis data dan pemfilteran cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bentuk amplitudo dan fase inspiral di domain frekuensi serta memahami mengapa pendekatan fase stasioner akurat untuk inspiral panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi Fourier dari sinyal chirp; hukum pangkat amplitudo h̃(f) ∝ f^(−7/6); ekspansi fase Ψ(f) sebagai deret pangkat kecepatan orbit v = (π·G·M·f/c³)^(1/3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h̃(f): transformasi Fourier regangan (Hz⁻¹); Ψ(f): fase Fourier (rad); t_c dan φ_c: waktu dan fase penggabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pendekatan SPA 0PN: |h̃(f)| = A·f^(−7/6) dan Ψ(f) = 2π·f·t_c − φ_c − π/4 + (3/128)·(π·G·M_c·f/c³)^(−5/3). Prosedur: evaluasi titik stasioner t(f) saat dφ/dt = 2π·f untuk menghubungkan evolusi waktu dengan frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam spektrum daya karakteristik h_c(f) = 2·f·|h̃(f)|, lereng inspiral mengikuti f^(−1/6) sebelum memuncak di sekitar frekuensi merger. Latihan: turunkan secara singkat mengapa perubahan M_c sebesar 1% lebih mudah terdeteksi pada frekuensi rendah ketika faktor f^(−5/3) sangat besar.</p>
  <h4>Batas Cakupan</h4>
  <p>SPA gagal di sekitar frekuensi merger–ringdown ketika amplitudo berubah cepat dalam satu siklus; model IMR penuh dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk matematis baku dalam perhitungan hasil kali dalam noise-weighted dan matched filtering (Bab 7). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Evolusi Fase Inspiral-Merger-Ringdown dan Transisi Gravitasi Kuat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah tiga babak penuh koalesensi biner padat—inspiral, merger, dan ringdown (IMR)—serta menjelaskan transisi dari orbit kuasi-stabil menuju lubang hitam Kerr tunggal yang bergetar teredam.</p>

  <details>
  <summary><h3>A. Akhir Inspiral: ISCO, Kecepatan Relativistik, dan Runtuhan Plunge</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan pendekatan orbit adiabatik berakhir dan dua objek padat mulai jatuh bebas mendekati satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas validitas orbit stabil terdalam (ISCO) dan menggambarkan mekanisme transisi plunge menuju merger.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ISCO pada r_ISCO = 6·G·M/c² untuk lubang hitam tak berputar; efek spin sejajar (prograde) yang memperkecil r_ISCO versus spin berlawanan (retrograde); pergeseran kecepatan tangensial hingga ~0,4–0,6 c.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_ISCO: jari-jari orbit lingkaran stabil terdalam (m); a* = c·J/(G·M²): spin tak berdimensi lubang hitam Kerr (0 ≤ a* ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk objek tak berputar: r_ISCO = 6·G·M/c² dan v/c ≈ 1/√6 ≈ 0,408. Prosedur identifikasi: evaluasi parameter v = (π·G·M·f/c³)^(1/3); bila v mendekati 0,4, asumsi inspiral adiabatik berakhir dan gerak radial plunge mendominasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW150914 (M ≈ 65 M☉), r_ISCO ≈ 575 km dan saat kedua komponen saling berdekatan sebelum merger kecepatan relatifnya mencapai sekitar separuh kecepatan cahaya. Latihan: bandingkan ukuran r_ISCO sistem 65 M☉ dengan jari-jari Schwarzschild r_s = 2·G·M/c² (~192 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika materi terdeformasi pasang surut saat kontak dua bintang neutron (dibahas pada Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari teori inspiral (Bab 2) menuju simulasi merger relativitas numerik (Bab 8). <strong>Sumber:</strong> Abbott et al. (2016a, PRL 116, 061102); Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>B. Fase Merger: Non-Linearitas Medan Kuat dan Puncak Amplitudo</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan dinamika paling singkat dan paling terang dalam gravitasi saat dua horizon bergabung membentuk satu horizon bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri fisik fase merger pada bentuk gelombang, alasan metode analitik gagal, dan skala luminositas puncaknya.</p>
  <h4>Poin bahasan</h4>
  <p>Terbentuknya horizon tampak bersama (common apparent horizon); puncak amplitudo regangan h(t); peleburan momentum sudut orbit ke dalam spin sisa; ketidakmampuan ekspansi post-Newtonian menangani medan v/c ≈ 0,6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L_peak: luminositas puncak gelombang gravitasi (erg/s atau W); M_f dan a_f: massa akhir dan spin tak berdimensi sisa lubang hitam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skala luminositas puncak biner lubang hitam setara massa memenuhi L_peak ≈ 10⁻³·c⁵/G ≈ 3,6×10⁴⁹ W (3,6×10⁵⁶ erg/s), bergantung lemah pada massa total dan meningkat bila spin kedua lubang hitam sejajar dengan momentum sudut orbit (orbital hang-up effect). Prosedur: ekstraksi puncak amplitudo dan lebar pulsa dari simulasi relativitas numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>GW150914 mencapai luminositas puncak sekitar 3,6×10⁵⁶ erg/s dalam interval kurang dari 20 ms, melampaui keluaran cahaya gabungan seluruh bintang di alam semesta teramati saat kejadian berlangsung. Latihan: jelaskan secara kualitatif mengapa luminositas puncak L_peak BBH tidak bergantung secara langsung pada massa total M_total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan evolusi 3+1 ADM/BSSN untuk integrasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan perlunya templat IMR hibrida dan relativitas numerik (Bab 8). <strong>Sumber:</strong> Abbott et al. (2016a, PRL 116, 061102); Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>C. Fase Ringdown dan Mode Kuasi-Normal (QNM) Lubang Hitam Sisa</h3></summary>

  <p><strong>Catatan:</strong> Membedah getaran peluruhan sinusoidal eksponensial lubang hitam baru sesaat setelah penggabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan frekuensi osilasi f_QNM dan waktu redaman τ_QNM pada ringdown terhadap massa akhir M_f dan spin a_f.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema tanpa-rambut (no-hair theorem) sebagai prediktor spektrum QNM; mode fundamental (l, m, n) = (2, 2, 0) serta overtone (n ≥ 1); pengukuran independen M_f dan a_f untuk uji konsistensi IMR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_QNM: frekuensi osilasi teredam (Hz); τ_QNM: waktu peluruhan amplitudo eksponensial (s); faktor kualitas Q = π·f_QNM·τ_QNM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Profil waktu ringdown ditulis h(t) = A·exp(−(t − t_0)/τ_QNM)·cos(2π·f_QNM·(t − t_0) + φ_0) untuk t ≥ t_0. Frekuensi dan waktu redaman merupakan fungsi unik (M_f, a_f). Prosedur: cocokkan peluruhan eksponensial teredam sesudah puncak amplitudo → inversi ke pasangan (M_f, a_f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sisa GW150914 memiliki M_f ≈ 62 M☉ dan spin a_f ≈ 0,68, dengan mode fundamental (2,2,0) berfrekuensi sekitar 251 Hz dan waktu redaman sekitar 4,0 ms (Q ≈ 3,2). Latihan: hitung berapa kali amplitudo ringdown meluruh setelah 12 ms bila τ_QNM = 4,0 ms (e^(−3) ≈ 0,05 atau tinggal 5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Spektroskopi multi-mode tingkat lanjut pada rasio sinyal-terhadap-derau (SNR) sangat tinggi dikaji dalam konteks uji relativitas umum (Bab 16) dan ET/CE (Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan uji konsistensi inspiral-merger-ringdown pada Bab 16. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2026, arXiv:2603.19019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu redaman τ_QNM sebagai tanda habisnya seluruh sinyal; pada praktiknya overtone pendek dan derau interferometer membatasi identifikasi awal ringdown.</p>
  </details>

  <details>
  <summary><h3>D. Spektrum Daya IMR dan Tiga Rezim Lereng Frekuensi</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan ketiga fase koalesensi dalam satu kurva spektrum domain frekuensi yang mudah dibaca detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas frekuensi transisi inspiral (f_1), merger (f_2), dan ringdown (f_3) pada kurva |h̃(f)|.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum pangkat |h̃(f)| ∝ f^(−7/6) pada inspiral; pendataran lereng f^(−2/3) selama fase merger; peluruhan tajam Lorentzian di atas f_QNM saat ringdown.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_1: frekuensi akhir inspiral; f_2: frekuensi transisi merger–ringdown; f_3: frekuensi potong atas efektif; |h̃(f)|: magnitudo spektrum regangan (Hz⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model analitik sederhana IMRPhenom membagi pita menjadi: f^(−7/6) untuk f ≤ f_1, f^(−2/3) untuk f_1 ≤ f ≤ f_2, dan fungsi Lorentzian teredam untuk f_2 ≤ f ≤ f_3. Prosedur: petakan M_total dan η terhadap parameter fenomenologi (f_1, f_2, f_3) untuk melihat pita detektor mana yang menangkap fase dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk GW150914 (M ≈ 65 M☉), LIGO sensitif menangkap ketiga fase sekaligus antara 35–250 Hz, sedangkan untuk BBH yang lebih berat (di atas 150 M☉) sinyal di pita LIGO didominasi fase merger dan ringdown saja. Latihan: tentukan fase mana yang paling banyak menyumbang SNR pada BNS bermassa total 2,7 M☉ di LIGO.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan potongan lereng ini bersifat ilustratif; model modern seperti IMRPhenomXPHM memakai parameter kalibrasi jauh lebih rinci (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis domain waktu (Subbab A–C) dengan model bentuk gelombang produksi (Bab 8). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>E. Distribusi Momentum Linier dan Tendangan Balik (Recoil Kick) Lubang Hitam Sisa</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa asimetri massa dan orientasi spin menyebabkan lubang hitam baru terpental dari pusat galaksi atau gugus bintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan mekanisme fisik recoil kick dari pancaran momentum gelombang gravitasi yang anisotropis.</p>
  <h4>Poin bahasan</h4>
  <p>Asimetri massa (q kurang dari 1) dan spin tidak sejajar sebagai pemicu emisi momentum tidak simetris; rentang kecepatan recoil ~100–4000 km/s; konsekuensi terhadap retensi lubang hitam dalam gugus bola dan merger hierarkis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_kick: kecepatan tendangan balik sisa lubang hitam (km/s); P_GW: momentum linier total yang dibawa gelombang gravitasi (kg·m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konservasi momentum linier menuntut M_f·v_kick = −P_GW. Untuk biner tak berputar, kecepatan recoil memuncak sekitar 175 km/s pada rasio massa η ≈ 0,195 (q ≈ 0,36). Prosedur evaluasi astrofisika: bandingkan v_kick dengan kecepatan lepas v_esc lingkungan inang (misalnya ~50 km/s untuk gugus bola).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika v_kick melebihi 50 km/s, sisa BBH akan terlempar keluar dari gugus bola sehingga gagal membentuk generasi kedua lubang hitam hierarkis. Latihan: jelaskan mengapa biner lubang hitam identik sempurna (q = 1, spin nol) selalu memiliki v_kick = 0 berdasarkan simetri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran langsung recoil melalui pergeseran Doppler mode ringdown baru relevan pada SNR tinggi di observatorium masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan asal-usul lubang hitam bermassa besar dalam populasi GWTC (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>F. Energi Radiasi, Spin Akhir, dan Peta Remnant BBH</h3></summary>

  <p><strong>Catatan:</strong> Merangkum bagaimana massa dan spin kedua lubang hitam awal memetakan langsung ke sifat lubang hitam tunggal hasil penggabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara fraksi energi teradiasi ΔM/M_total dengan simetri massa serta tren spin akhir a_f dari BBH tak berputar.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi konversi massa menjadi energi (~3–5% untuk BBH tak berputar hingga ~10% untuk spin sejajar tinggi); nilai spin akhir khas a_f ≈ 0,68 bagi BBH bermassa setara tak berputar; efek penguncian momentum sudut orbit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ε_rad = E_rad / (M_total·c²): efisiensi radiasi tak berdimensi; a_f: spin tak berdimensi sisa lubang hitam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada biner tak berputar, massa akhir mengikuti hubungan empiris relativitas numerik M_f/M_total ≈ 1 − (0,057·(4η)) dan spin akhir a_f ≈ 3,464·η − 2,90·η² untuk q mendekati 1. Prosedur: hitung η dari massa komponen → perkirakan nilai dasar M_f dan a_f sebagai pemeriksaan kewajaran terhadap hasil inferensi Bayesian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk GW150914 (η ≈ 0,247), estimasi cepat memberi a_f ≈ 3,464(0,247) − 2,90(0,247)² ≈ 0,679, sangat dekat dengan nilai terukur a_f ≈ 0,68. Latihan: gunakan aproksimasi yang sama untuk memperkirakan spin akhir BBH berputar nol dengan rasio massa q = 0,25 (η = 0,16).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus empiris sederhana tidak berlaku bagi biner bereksentrisitas tinggi maupun BNS yang menghasilkan sisa hipermasif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi cepat pada studi kasus GW150914 (Bab 4) dan uji konsistensi remnant (Bab 16). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Anatomi Peristiwa Historis GW150914 dan Konfirmasi Lubang Hitam Biner</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh deteksi langsung pertama gelombang gravitasi oleh LIGO Hanford (H1) dan Livingston (L1) pada 14 September 2015 pukul 09:50:45 UTC.</p>

  <details>
  <summary><h3>A. Kronologi Deteksi, Jeda Waktu L1–H1, dan Signifikansi Statistik</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri alur penemuan GW150914 dalam data Engineering Run 8 sebelum O1 dimulai secara resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan jeda kedatangan sinyal antara Livingston dan Hanford serta menjelaskan arti rasio sinyal-terhadap-derau (SNR) dan tingkat alarm palsu (FAR).</p>
  <h4>Poin bahasan</h4>
  <p>Urutan kedatangan di L1 lalu 6,9 ms kemudian di H1; jarak garis lurus antar-detektor 3002 km (batas waktu rambat cahaya ~10,0 ms); deteksi oleh pipa pencarian tak bermodel (cWB) dan pemfilteran cocok; signifikansi melebihi 5,1σ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δt_LH: jeda waktu tiba antara L1 dan H1 (ms); SNR (ρ): rasio sinyal-terhadap-derau gabungan jaringan; FAR: tingkat alarm palsu (kejadian/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas geometris jeda waktu antar dua detektor berjarak d adalah |Δt| ≤ d/c. Dengan d = 3002 km, Δt_max ≈ 10,01 ms; nilai terukur 6,9 ms memberi sudut datang cos θ ≈ 6,9/10,0 ≈ 0,69 (membentuk cincin annulus di belahan langit selatan). Prosedur: bandingkan jeda waktu puncak → konfirmasi konsistensi fase gelombang antar-detektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>GW150914 memiliki SNR gabungan jaringan sekitar 24 (dari H1 dan L1) serta laju alarm palsu lebih kecil dari 1 kejadian per 203.000 tahun pengamatan. Latihan: bila jeda waktu tiba antar dua detektor berjarak 3002 km adalah tepat 5,0 ms, hitung sudut θ antara arah datang gelombang dan garis penghubung kedua situs.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam tata cara survei jaringan multi-detektor LVK terkini (dibahas di Bab 5 dan Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi studi kasus perdana bagi pipeline pemfilteran cocok (Bab 7) dan lokalisasi langit (Bab 10). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2016c, PRL 116, 131102).</p>
  </details>

  <details>
  <summary><h3>B. Parameter Sumber GW150914: Massa, Spin, Jarak, dan Ketidakpastian</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan dan menafsirkan parameter fisis utama GW150914 dalam kerangka sumber lengkap dengan selang kredibel 90%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan nilai massa komponen, massa sisa, spin efektif, dan jarak luminositas GW150914 beserta sumber ketidakpastian sistematisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Massa komponen sumber m₁ = 36 (+5, −4) M☉ dan m₂ = 29 (+4, −4) M☉; massa chirp sumber M_c ≈ 28 M☉; massa akhir ~62 M☉; jarak D_L = 410 (+160, −180) Mpc (z ≈ 0,09); batas atas spin komponen dan spin akhir ~0,68.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_eff: parameter spin efektif sejajar momentum sudut orbit; M_f: massa sisa (M☉); selang kredibel 90% (credible interval).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Spin efektif didefinisikan χ_eff = (m₁·χ₁·cos θ₁ + m₂·χ₂·cos θ₂) / (m₁ + m₂), bernilai antara −1 dan +1. Pada GW150914, nilai median χ_eff ≈ −0,06 mengindikasikan spin yang kecil atau tidak sejajar kuat dengan orbit. Prosedur pemeriksaan: bandingkan selang dari dua keluarga model bentuk gelombang berbeda (IMRPhenom dan EOBNR) untuk mengkuantifikasi galat sistematis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa spin akhir (~0,68) jauh lebih presisi daripada spin awal masing-masing lubang hitam? Karena momentum sudut orbit mendominasi spin sisa sehingga ketidakpastian spin awal sebagian besar diredam. Latihan: bila m₁ = 36 M☉, m₂ = 29 M☉, χ₁ = 0,5 (θ₁ = 0°), dan χ₂ = 0,5 (θ₂ = 180°), hitung nilai χ_eff.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai presisi katalog yang diperbarui pada analisis ulang GWTC-1/GWTC-2.1 dapat berbeda sedikit akibat pemodelan baru; angka di sini mengacu pada publikasi primer PRL 116 (2016).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung ketika membandingkan distribusi massa katalog GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2016c, PRL 116, 131102).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketidakpastian jarak D_L yang besar (~40%) disebabkan buruknya kalibrasi H1/L1 saja; penyebab utamanya adalah degenerasi intrinsik jarak–inklinasi.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Sumber GW150914 Pasti Pasangan Lubang Hitam</h3></summary>

  <p><strong>Catatan:</strong> Menyingkirkan hipotesis alternatif seperti bintang neutron biner, katai putih, atau benda eksotis biasa berdasarkan batas ukuran dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan hubungan frekuensi puncak dan jari-jari orbit untuk membuktikan bahwa tidak ada bintang neutron atau objek barionik biasa yang dapat mengorbit serapat sumber GW150914.</p>
  <h4>Poin bahasan</h4>
  <p>Batas massa maksimum bintang neutron (~2–3 M☉); frekuensi puncak GW150914 (~150–250 Hz) yang mengindikasikan separasi ~350 km sesaat sebelum merger; bukti tidak adanya deformasi pasang surut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r_sep: jarak pisah kedua pusat massa (km); R_s = 2·G·M/c²: jari-jari Schwarzschild.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari hukum Kepler ketiga, separasi orbit pada frekuensi gelombang gravitasi f adalah r = (G·M_total / (π·f)²)^(1/3). Prosedur eliminasi: substitusi M_total ≈ 65 M☉ dan f ≈ 150 Hz → bandingkan separasi dengan jumlah jari-jari dua bintang bermassa setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada f = 150 Hz dan M_total = 65 M☉, r ≈ 350 km, hampir sama dengan jumlah jari-jari horizon kedua lubang hitam (~192 km total, masing-masing ~106 km dan ~86 km). Bintang biasa ataupun katai putih (jari-jari ribuan km) akan bertabrakan jauh sebelum mencapai 150 Hz. Latihan: hitung jari-jari orbit r pada f = 100 Hz untuk sistem 65 M☉.</p>
  <h4>Batas Cakupan</h4>
  <p>Diskusi detail mengenai sifat fisika batas atas persamaan keadaan bintang neutron ditempatkan pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi kelas BBH pada penemuan-penemuan berikutnya dalam katalog GWTC (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>D. Implikasi Astrofisika: Pembentukan Lubang Hitam Berat pada Metalisitas Rendah</h3></summary>

  <p><strong>Catatan:</strong> Menelaah kejutan astrofisika karena massa ~30 M☉ jauh lebih besar daripada lubang hitam bermassa bintang yang diamati lewat sinar-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara metalisitas lingkungan bintang, kekuatan angin bintang masif, dan terbentuknya BBH seberat GW150914.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan massa BBH gelombang gravitasi (di atas 25 M☉) terhadap sampel biner sinar-X Galaksi (~5–15 M☉); mekanisme pengurangan kehilangan massa bintang pada Z kurang dari 0,5 Z☉; implikasi terhadap laju merger lokal (16 (+38, −13) Gpc⁻³·yr⁻¹ pada estimasi awal 2016).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z: fraksi massa unsur lebih berat dari helium (metalisitas); R_BBH: laju koalesensi volumetrik (Gpc⁻³·yr⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kehilangan massa angin bintang bergantung pada metalisitas melalui skala Ṁ ∝ Z^α (α ≈ 0,5–0,85). Prosedur interpretasi: hubungkan distribusi massa primer katalog GW dengan skenario evolusi biner terisolasi vs dinamika padat (gugus bola).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lingkungan ber-metalisitas kurang dari setengah metalisitas Matahari (Z ≤ 0,5 Z☉) menekan angin bintang sehingga inti berat mampu runtuh membentuk lubang hitam bermassa ~30 M☉ atau lebih. Latihan: sebutkan satu keunggulan dan satu kesulitan menjelaskan GW150914 melalui kanal biner terisolasi dibanding kanal interaksi dinamis di gugus bintang.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian statistik populasi lintas ratusan peristiwa kini memakai GWTC-3 dan GWTC-4.0 (dibahas penuh di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka evolusi astrofisika yang akan diperluas dengan populasi lengkap di Bab 15. <strong>Sumber:</strong> Abbott et al. (2016c, PRL 116, 131102); Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>E. Signifikansi Pengujian Gravitasi dan Latar Belakang Stokastik Pasca-GW150914</h3></summary>

  <p><strong>Catatan:</strong> Menilai dampak perdana GW150914 terhadap prediksi latar belakang gelombang gravitasi stokastik dari BBH dan pengujian relativitas umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan massa dan laju merger GW150914 dengan prediksi kerapatan energi spektral Ω_GW(f) pada pita sensitivitas detektor darat.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi tak koheren seluruh merger BBH kosmos; bentuk lereng hukum pangkat Ω_GW(f) ∝ f^(2/3) pada pita inspiral; estimasi awal Ω_GW(25 Hz) ≈ 1,1×10⁻⁹; verifikasi awal konsistensi fase inspiral dengan ringdown.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ω_GW(f): kerapatan energi gelombang gravitasi tak berdimensi per interval frekuensi logaritmik terhadap kerapatan kritis alam semesta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di pita inspiral, Ω_GW(f) = (f/ρ_c·c²)·(dρ_GW/df) ∝ f^(2/3), karena dE_GW/df_s ∝ M_c^(5/3)·f_s^(−1/3). Prosedur: integrasikan laju merger R(z) terhadap pergeseran merah dan spektrum energi biner tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Massa tinggi seperti GW150914 menggeser puncak spektrum stokastik BBH ke frekuensi lebih rendah (sekitar 100 Hz) namun menaikkan amplitudo di sekitar 25 Hz dibandingkan estimasi pra-2015 yang memakai BBH ~10 M☉. Latihan: bila Ω_GW(25 Hz) = 1,1×10⁻⁹, perkirakan nilainya pada f = 50 Hz dengan hukum f^(2/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Latar belakang stokastik nanohertz dari SMBBH dikecualikan (milik Buku 43).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar untuk batas latar belakang stokastik O4 dan uji GR terparametrisasi di Bab 16. <strong>Sumber:</strong> Abbott et al. (2016c, PRL 116, 131102).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Instrumen Interferometer Darat LIGO, Virgo, dan KAGRA</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur optik, mekanik, dan jaringan global interferometer laser darat generasi kedua—Advanced LIGO, Advanced Virgo, dan KAGRA—sebagai instrumen pengukur regangan ruang-waktu pada orde 10⁻²¹.</p>

  <details>
  <summary><h3>A. Konfigurasi Michelson dengan Rongga Fabry–Pérot dan Power/Signal Recycling</h3></summary>

  <p><strong>Catatan:</strong> Membedah modifikasi optik kunci yang memperpanjang lintasan cahaya efektif dan memperbesar rasio sinyal-terhadap-derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi rongga lengan Fabry–Pérot, cermin power recycling (PRM), dan cermin signal recycling (SRM) pada interferometer modern.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang lengan fisik 4 km (LIGO) serta 3 km (Virgo dan KAGRA); konsep finesse rongga Fabry–Pérot yang memantulkan foton ratusan kali; peningkatan daya laser sirkulasi menuju ratusan kilowatt; pelebaran pita respons dengan signal recycling.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L: panjang lengan fisik (m); F: finesse rongga optik; P_arm: daya laser tersirkulasi di lengan (kW); λ = 1064 nm: panjang gelombang laser Nd:YAG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang lintasan optik efektif meningkat sebanding dengan (2·F/π)·L; dengan F ≈ 450 pada LIGO, lengan 4 km bertindak setara lintasan efektif ratusan kilometer untuk frekuensi rendah. Prosedur: hitung waktu simpan cahaya τ_s = F·L/(π·c) dan pastikan tidak melampaui separuh periode gelombang frekuensi target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panjang gelombang laser 1064 nm dalam lengan 4 km menuntut sensitivitas deteksi pergeseran fasa optik lebih kecil dari 10⁻¹¹ rad untuk mengamati h ≈ 10⁻²¹. Latihan: hitung panjang lintasan efektif L_eff = (2·F/π)·L untuk Virgo (L = 3 km, F = 450).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas detail teknik kontrol servo analog elektronik di dalam papan sirkuit fotodioda.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari analisis batas derau tembakan kuantum dan termal pada Bab 6. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2017a, PRL 119, 161101).</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan Geometri, Situs, dan Inovasi Khusus LVK</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan spesifikasi teknis ketiga fasilitas dalam jaringan global LIGO–Virgo–KAGRA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan panjang lengan, lokasi geografis, konfigurasi vakum, suspensi, dan suhu operasi antara LIGO, Virgo, dan KAGRA.</p>
  <h4>Poin bahasan</h4>
  <p>Dua situs LIGO (Hanford WA dan Livingston LA, lengan 4 km, jarak ~3002 km); Virgo (Cascina Italia, lengan 3 km, suspensi Superattenuator); KAGRA (Kamioka Jepang, lengan 3 km, di bawah tanah dengan cermin kriogenik safir ~20 K).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BNS inspiral range (Mpc): jarak rata-rata (sudut dan inklinasi dirata-ratakan) tempat merger BNS 1,4+1,4 M☉ mencapai SNR = 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangkauan horizon optimal ≈ 2,26 × BNS range. Prosedur perbandingan: sejajarkan parameter L, λ, suhu cermin, lingkungan seismik, dan panjang waktu aktif (duty factor) ketiga fasilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada paruh pertama O3 (O3a), median BNS range tercatat ~108 Mpc di LIGO Hanford, ~135 Mpc di LIGO Livingston, dan ~45 Mpc di Virgo, lalu meningkat tajam pada O4. Latihan: konversi BNS range 135 Mpc menjadi jarak horizon optimal untuk BNS 1,4+1,4 M☉ yang menghadap tepat ke Bumi.</p>
  <h4>Batas Cakupan</h4>
  <p>Proposal detektor masa depan generasi ketiga (ET dan CE) dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan kinerja jaringan dalam diskusi pengamatan GW170817 (Bab 11) dan katalog GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>C. Sistem Isolasi Seismik dan Suspensi Pendulum Bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana cermin uji seberat puluhan kilogram diisolasi dari getaran tanah, angin, dan aktivitas mikroseismik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip redaman getaran di atas frekuensi resonansi pendulum bertingkat dan perbedaan isolasi aktif–pasif.</p>
  <h4>Poin bahasan</h4>
  <p>Isolasi pasif (pendulum quadruple LIGO, Superattenuator Virgo); isolasi aktif berbasis sensor seismometer dan aktuator umpan balik; peredaman gerak tanah sebesar 10¹⁰–10¹² kali di atas 10 Hz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_0: frekuensi resonansi alami pendulum (Hz); T(f): fungsi transfer transmisi getaran tanah ke cermin uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu tahap pendulum sederhana, di atas f_0 transmisi melemah mengikuti T(f) ≈ (f_0/f)². Untuk rangkaian N tahap terkopel, transmisi di pita pengamatan meluruh tajam mengikuti (f_0/f)^(2N). Prosedur desain: pilih f_0 ≈ 0,5–1 Hz dengan N = 4 sehingga pada f = 10 Hz tercapai redaman orde 10⁸ dari suspensi pasif saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan N = 4 tahap dan f_0 = 1 Hz, redaman pasif pada f = 20 Hz secara teoretis mencapai (1/20)⁸ ≈ 3,9×10⁻¹¹. Latihan: hitung perbandingan redaman pada 10 Hz antara sistem 3 tahap dan 4 tahap jika keduanya memakai f_0 = 1 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis elemen hingga mekanik rangka baja menara vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan dinding seismik dan derau Newtonian di pita frekuensi rendah (Bab 6 dan Bab 17). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>D. Cermin Uji, Tabung Vakum Ultra-Tinggi, dan Teknologi Squeezed Vacuum</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan peran substrat silika fusi, ruang hampa 10⁻⁹ torr, dan pemampatan keadaan kuantum cahaya (squeezing) untuk menekan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan alasan dibutuhkannya vakum ultra-tinggi serta cara kerja penyuntikan squeezed vacuum bergantung frekuensi dalam menekan derau kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Substrat silika fusi bermassa ~40 kg pada LIGO dan safir kriogenik pada KAGRA; kebutuhan tekanan di bawah 10⁻⁸–10⁻⁹ torr guna menghindari fluktuasi indeks bias gas residual; pemanfaatan frequency-dependent squeezing di O4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_vac: tekanan ruang vakum (Pa atau torr); squeezing (dB): pengurangan varians fluktuasi fasa atau amplitudo kuantum di bawah batas vakum standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengurangan derau tembakan sebesar S dB menurunkan kepadatan spektral regangan oleh faktor 10^(−S/20). Prosedur: kompromikan squeezing fasa (frekuensi tinggi) terhadap squeezing amplitudo (frekuensi rendah) memakai filter cavity.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan 4–6 dB squeezing pada pita di atas 100 Hz setara dengan melipatgandakan daya laser sirkulasi beberapa kali tanpa memanaskan cermin uji. Latihan: hitung faktor penurunan amplitudo derau regangan (bukan daya) bila tercapai squeezing efektif 6 dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan formal operator kuadratur optik kuantum tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menganalisis anggaran derau kuantum pada Bab 6. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>E. Geometri Jaringan Global, Titik Buta Antena, dan Triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan tiga atau lebih detektor yang terpisah ribuan kilometer untuk memisahkan polarisasi dan lokasi langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bagaimana orientasi relatif lengan LIGO, Virgo, dan KAGRA menghilangkan titik buta langit serta mempersempit luas lokalisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pola respons kuadrupolar berbentuk kacang; peran Virgo saat mendeteksi GW170817 (berada dekat titik buta Virgo sehingga membantu mengunci lokasi langit di NGC 4993!); penambahan KAGRA dan LIGO-India di masa depan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔΩ_90%: luas daerah langit berpeluang kredibel 90% (derajat persegi, deg²); t_i: waktu kedatangan di detektor ke-i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Triangulasi tiga detektor memotong dua cincin waktu tiba (annulus) menjadi dua daerah irisan yang kemudian dipisahkan melalui rasio amplitudo dan konsistensi fase polarisasi. Prosedur: susun matriks respons antena jaringan A_ij = F_i(θ, φ) untuk menguji daya pisah polarisasi h_+ dan h_×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal GW170817 sangat kuat di H1 dan L1 namun hampir tak terlihat di Virgo karena kebetulan jatuh di dekat titik buta antena Virgo; ketiadaan sinyal itu justru memangkas daerah lokalisasi langit dari ratusan menjadi 28 deg²! Latihan: jelaskan mengapa dua detektor yang sejajar sempurna tidak dapat memisahkan kedua polarisasi gelombang gravitasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi pemetaan langit cepat (BAYESTAR) dibahas khusus pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan perangkat keras LVK menuju analisis lokalisasi langit Bab 10 dan GW170817 Bab 11. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Anggaran Derau, Sensitivitas Regangan, dan Kalibrasi Detektor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sumber-sumber derau fundamental dan teknis yang membatasi sensitivitas interferometer darat serta prosedur kalibrasi agar data regangan terverifikasi akurat.</p>

  <details>
  <summary><h3>A. Kepadatan Spektral Daya Derau (PSD) dan Amplitudo Derau (ASD)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan bahasa statistik standar untuk menggambarkan lantai sensitivitas interferometer di domain frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan kurva sensitivitas ASD dalam satuan Hz^(−1/2) dan menghitung rasio sinyal-terhadap-derau (SNR) terintegrasi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi derau stasioner Gaussian; hubungan antara PSD S_n(f) dan ASD √S_n(f); arti bentuk ember (bucket) kurva sensitivitas LIGO/Virgo sekitar 100–300 Hz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_n(f): kepadatan spektral daya derau satu sisi (Hz⁻¹); √S_n(f): kepadatan spektral amplitudo (Hz^(−1/2)); ρ: SNR optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>SNR terintegrasi mengikuti ρ² = 4·∫_0^∞ (|h̃(f)|² / S_n(f))·df. Prosedur pembacaan grafik: bandingkan spektrum regangan karakteristik 2·√f·|h̃(f)| langsung terhadap √(f·S_n(f)) untuk memperkirakan visibilitas sinyal dengan mata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lantai sensitivitas LIGO di sekitar 150 Hz adalah √S_n ≈ 4×10⁻²⁴ Hz^(−1/2), maka pada pita lebar Δf ≈ 100 Hz, derau rms regangan sekitar 4×10⁻²⁴ × √100 = 4×10⁻²³, jauh di bawah puncak GW150914 (~10⁻²¹). Latihan: hitung derau rms regangan pada pita Δf = 25 Hz bila ASD konstan sebesar 8×10⁻²⁴ Hz^(−1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik estimasi PSD Welch dari deret waktu mentah secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai secara langsung dalam rumus pemfilteran cocok pada Bab 7. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102).</p>
  </details>

  <details>
  <summary><h3>B. Derau Kuantum: Shot Noise, Radiation Pressure, dan Batas Kuantum Standar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keseimbangan mendasar antara ketidakpastian jumlah foton yang tiba dan gaya dorong balik foton pada cermin uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan domain dominasi radiation pressure noise (frekuensi rendah) dan shot noise (frekuensi tinggi) serta menjelaskan cara mengoptimalkan daya laser.</p>
  <h4>Poin bahasan</h4>
  <p>Shot noise sebanding dengan P^(−1/2) (membaik saat daya laser naik); radiation pressure noise sebanding dengan P^(+1/2) (memburuk saat daya laser naik); kemunculan Standard Quantum Limit (SQL) sebagai selubung bawah daya optimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P: daya laser sirkulasi (W); M_mirror: massa cermin uji (kg); SQL: batas kuantum standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Secara skematik S_shot ∝ 1/P sedangkan S_rp ∝ P/(M_mirror²·f⁴). Penjumlahan kedua suku kuadrat meminimumkan total derau pada daya optimal P_opt(f). Prosedur: geser titik minimum dengan menaikkan massa cermin atau memakai squeezing bergantung frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan daya laser meningkatkan presisi di pita 300–1000 Hz (penting untuk merger–ringdown BNS dan BBH kecil), tetapi memperburuk derau di bawah 50 Hz kecuali diimbangi squeezing amplitudo. Latihan: bila daya laser digandakan tanpa squeezing, berapa faktor perubahan amplitudo shot noise dan radiation pressure noise masing-masing?</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi Hamiltonian mekanika kuantum optomekanik berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan desain cermin berat (~100–320 kg) pada ET dan CE (Bab 17). <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>C. Derau Termal Suspensi dan Lapisan Optik Cermin</h3></summary>

  <p><strong>Catatan:</strong> Memetakan batasan sensitivitas di tengah pita (40–200 Hz) akibat gerak termal Brown atom-atom di serat suspensi dan lapisan reflektif cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan prinsip teorema fluktuasi–disipasi dalam memilih material bersudut rugi mekanik rendah (Q tinggi).</p>
  <h4>Poin bahasan</h4>
  <p>Gerak Brown pada serat silika fusi suspensi; derau termal lapisan dielektrik reflektif (coating thermal noise) sebagai pembatas utama di pita 50–150 Hz; strategi pendinginan kriogenik pada KAGRA dan ET.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T: suhu mutlak (K); k_B: konstanta Boltzmann; φ_loss: sudut rugi mekanik (loss angle) material.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut teorema fluktuasi–disipasi, kepadatan spektral derau termal sebanding dengan k_B·T·φ_loss/(f·w²), dengan w adalah ukuran berkas laser di cermin. Prosedur mitigasi: perbesar diameter berkas w, turunkan suhu T (kriogenik), atau gunakan lapisan kristal bermutu tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memperlebar jari-jari berkas laser pada cermin uji dari 5 cm menjadi 10 cm menurunkan kepadatan spektral amplitudo derau termal lapisan cermin hingga setengahnya. Latihan: sebutkan dua alasan mengapa KAGRA mengganti substrat silika fusi dengan safir pada suhu sekitar 20 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kimia deposisi lapisan tipis ion-beam sputtering secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan konfigurasi kriogenik xylophone Einstein Telescope (Bab 17). <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>D. Derau Seismik, Newtonian (Gravity-Gradient), dan Dinding Frekuensi Bawah</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan alasan mengapa interferometer darat sulit menembus pita di bawah 10 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan derau seismik mekanik (dapat diredam suspensi) dari derau Newtonian (tidak dapat disaring secara mekanik).</p>
  <h4>Poin bahasan</h4>
  <p>Getaran tanah dari gempa, ombak samudra (mikroseismik 0,1–0,3 Hz), angin, dan aktivitas manusia; fluktuasi massa udara serta batuan di sekitar cermin yang menarik cermin secara gravitasi langsung (Newtonian noise); alasan pembangunan situs bawah tanah (KAGRA, ET).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NN (Newtonian noise): derau gradien gravitasi lokal; Δρ: fluktuasi kerapatan batuan/atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Derau Newtonian meluruh tajam terhadap frekuensi sebagai f^(−4) hingga f^(−5) di atas 10 Hz, namun menjadi dinding tajam di bawah 10 Hz. Prosedur mitigasi: lokasi bawah tanah (kedalaman 250–300 m pada ET) dan pengurangan aktif berbasis susunan seismometer lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiadaan perlindungan dari derau Newtonian atmosfer dan seismik permukaan membuat LIGO Livingston kehilangan lebih dari dua kali lipat waktu pengamatan dibanding Hanford akibat gempa, mikroseismik, dan angin selama periode pengamatan tertentu. Latihan: jelaskan mengapa suspensi 10 tahap sekalipun tidak mampu menghalangi derau Newtonian.</p>
  <h4>Batas Cakupan</h4>
  <p>Model medan akustik atmosfer terperinci berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan fundamental LISA di luar angkasa yang terbebas dari derau seismik/Newtonian Bumi (Bab 18). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>E. Glitch Non-Gaussian, Garis Spektral, dan Veto Kualitas Data</h3></summary>

  <p><strong>Catatan:</strong> Mengenali gangguan transien pendek non-astrofisika (glitch) serta cara pembersihannya sebelum dan sesudah pencarian sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan beberapa jenis glitch utama (blip, scattered light, whistle) dan menjelaskan metode pemisahan dari sinyal chirp asli.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab glitch lingkungan/instrumental; garis harmonik tetap (60 Hz/50 Hz listrik, mode biola suspensi); peran saluran bantu (auxiliary channels) untuk veto kualitas data; insiden glitch berimpitan tepat pada sinyal GW170817.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Glitch: lonjakan derau non-Gaussian sementara; notch filter: penyaring pita sempit pemotong garis harmonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji veto membandingkan korelasi sinyal di saluran utama regangan h(t) dengan ratusan saluran pemantau seismik, magnetik, dan daya laser. Prosedur pembersihan: (1) tandai waktu aktif gangguan (data quality flags); (2) lakukan gating atau subtraksi berbasis model wavelet bila glitch berimpit dengan sinyal nyata seperti pada GW170817 di L1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 17 Agustus 2017, sebuah glitch keras muncul hanya ~1,1 detik sebelum waktu merger GW170817 di detektor Livingston; pemodelan dan pemotongan terkendali memungkinkan ekstraksi parameter akurat tanpa menghapus sinyal BNS. Latihan: sebutkan mengapa garis frekuensi 60 Hz dan kelipatannya harus dipotong dengan filter sempit sebelum pemfilteran cocok.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma pembelajaran mendalam klasifikasi glitch (seperti Gravity Spy) hanya disinggung sebagai alat bantu.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat menentukan kehandalan pencarian sinyal pendek dan statistik FAR di Bab 7 serta studi kasus GW170817 di Bab 11. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>F. Kalibrasi Photon Calibrator (PCal) dan Anggaran Galat Amplitudo–Fase</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana regangan dalam nanometer/meter diubah menjadi nilai fisis h(t) dengan akurasi persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan cara kerja Photon Calibrator (PCal) dan dampak ketidakpastian kalibrasi terhadap pengukuran jarak luminositas D_L.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan berkas laser bantu terkalibrasi daya yang mendorong cermin uji melalui tekanan radiasi terukur; fungsi respons loop umpan balik detektor R(f); galat tipikal amplitudo ~1–5% dan fase beberapa derajat pada pengamatan O1–O4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PCal: Photon Calibrator; δh/h: ketidakpastian relatif amplitudo regangan; δφ: ketidakpastian fase (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya tekanan radiasi oleh berkas PCal berdaya P_cal pada sudut datang θ adalah F_rad = (2·P_cal·cos θ)/c, menghasilkan perpindahan uji Δx(f) yang diketahui dari hukum Newton cermin bebas. Prosedur kalibrasi: suntikkan sinyal sinus terukur → bandingkan respons terbaca → petakan selang ketidakpastian ke dalam inferensi Bayesian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Galat kalibrasi amplitudo 5% secara langsung memperkenalkan ketidakpastian sistematis minimum ~5% pada pengukuran jarak luminositas D_L dan konstanta Hubble H₀. Latihan: hitung besar gaya radiasi yang diberikan laser PCal berdaya 1 W yang jatuh tegak lurus (cos θ = 1) pada cermin uji reflektif sempurna.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik kalibrasi radioaktif ataupun penggerak gravitasi Newtonian (NCal) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung berdampak pada batas akurasi kosmologi sirine standar (Bab 14) dan pengukuran parameter (Bab 9). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pemfilteran Cocok (Matched Filtering), Bank Templat, dan Deteksi Transien</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan cara memanen sinyal regangan biner padat yang terbenam dalam derau interferometer menggunakan teknik pemfilteran cocok (matched filtering), korelasi silang jaringan, dan penilaian signifikansi statistik.</p>

  <details>
  <summary><h3>A. Hasil Kali Dalam Terbobot Derau dan Filter Optimal Wiener</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan formulasi matematis untuk memaksimalkan SNR saat mencari sinyal berbentuk diketahui dalam derau stasioner Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis hasil kali dalam terbobot derau (a|b) dan menghitung kecocokan antara data dan templat gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi whitened data dalam domain frekuensi; fungsi pembobot 1/S_n(f); korelasi kompleks z(t) untuk memaksimalkan fase koalesensi secara analitik; interpretasi nilai puncak SNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(a|b): hasil kali dalam terbobot derau; s̃(f): transformasi Fourier data regangan; h̃(f): transformasi Fourier templat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil kali dalam didefinisikan (a|b) = 4·Re ∫_0^∞ (ã(f)·b̃*(f) / S_n(f))·df. SNR ternormalisasi untuk templat h diberikan ρ = (s|h) / √(h|h). Prosedur: hitung FFT data → bagi dengan S_n(f) → lakukan IFFT terhadap h̃*(f) untuk memindai seluruh waktu tiba t_c secara efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika amplitudo sinyal cocok tepat dengan templat (s = h), maka ρ = √(h|h), yang merupakan batas atas teorema Cauchy–Schwarz. Latihan: jelaskan mengapa pita frekuensi tempat S_n(f) sangat besar (seperti garis listrik 60 Hz) otomatis menerima bobot mendekati nol dalam filter cocok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik estimasi PSD adaptif secara menyeluruh di luar penggunaan standar LVK.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis untuk likelihood Bayesian di Bab 9. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0 Methods, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>B. Desain Bank Templat, Ruang Parameter, dan Minimal Match</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana ratusan ribu templat gelombang disusun agar tidak ada sinyal biner padat yang terlewat di celah kisi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan konsep minimal match (biasanya 0,97) dan pengaruhnya terhadap kehilangan laju deteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan metrik pada ruang massa chirp–η–χ_eff; jumlah templat yang melonjak tajam untuk massa rendah (BNS); kompromi biaya komputasi terhadap akurasi deteksi; kehilangan volume survei akibat ketidakcocokan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MM (minimal match): nilai kecocokan minimum antar templat berdekatan; mismatch ε = 1 − MM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena volume deteksi sebanding dengan (SNR)³, ketidakcocokan sebesar ε = 0,03 menurunkan jarak jangkauan sebesar 3% dan menurunkan laju deteksi volumetrik sebesar 1 − (0,97)³ ≈ 8,7%. Prosedur: tempatkan kisi templat (geometris atau stokastik) hingga seluruh titik parameter memenuhi kecocokan ≥ 0,97.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bank templat LVK untuk pencarian CBC mencakup orde 10⁵–10⁶ templat yang didominasi oleh wilayah BNS bermassa rendah karena durasi sinyalnya panjang dan fase sangat peka terhadap M_c. Latihan: hitung penurunan persentase laju deteksi bila minimal match diturunkan dari 0,97 menjadi 0,90.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian biner bereksentrisitas ekstrem atau sub-massa matahari memerlukan perluasan bank khusus di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan gelombang (Bab 8) dengan kecepatan deteksi waktu-nyata (Bab 10). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Methods, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>C. Uji Konsistensi Spektral χ² dan Pemisahan dari Glitch</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa nilai SNR tinggi saja tidak cukup untuk mengesahkan deteksi astrofisika bila terdapat lonjakan non-Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan cara kerja uji χ² Allen untuk memisahkan sinyal chirp sejati dari glitch pendek.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian pita frekuensi menjadi p sub-pita berkontribusi SNR setara; distribusi χ² untuk sinyal asli dibanding glitch; pembentukan statistik pemeringkat (re-weighted SNR, ρ̂).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_r²: statistik chi-kuadrat tereduksi; p: jumlah sub-pita frekuensi; ρ̂: SNR berbobot ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Statistik didefinisikan χ_r² = (p / (2p − 2)) · Σ_{i=1}^p |ρ_i − ρ/p|². Untuk sinyal chirp sejati yang cocok dengan templat, χ_r² mendekati 1; untuk glitch impulsif yang terkonsentrasi pada frekuensi tertentu, χ_r² melonjak jauh di atas 1. Prosedur: jika χ_r² melampaui 1, tekan nilai ρ menjadi ρ̂ = ρ · ((1 + (χ_r²)³)/2)^(−1/6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah glitch blip dapat menghasilkan ρ = 15 namun χ_r² = 10 sehingga nilai ρ̂ anjlok drastis dan dibuang dari kandidat teratas. Latihan: hitung nilai ρ̂ untuk sinyal ber-SNR 12 bila χ_r² = 1 versus χ_r² = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji χ² ini tidak menggantikan pemeriksaan veto saluran bantu lingkungan (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan keandalan katalog GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0 Methods, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>D. Estimasi Latar Belakang Melalui Time Slides dan Probabilitas Astrofisika</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kolaborasi LVK menghitung tingkat alarm palsu (FAR) tanpa mengasumsikan derau murni Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan metode pergeseran waktu (time slides) untuk mengukur latar belakang derau koinsiden dan mendefinisikan P_astro.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran data antar-detektor melebihi batas waktu rambat cahaya (~10 ms untuk L1–H1) agar tidak ada sinyal nyata yang berimpitan; akumulasi ribuan hingga jutaan tahun latar belakang buatan; definisi P_astro sebagai peluang kejadian berasal dari astrofisika dibanding derau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAR: laju alarm palsu (yr⁻¹); IFAR = 1/FAR (yr); P_astro: peluang asal astrofisika (0 hingga 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan menggeser waktu data L1 relatif terhadap H1 dalam kelipatan Δt ≥ 100 ms sebanyak N_slide kali selama durasi pengamatan T_obs, waktu latar belakang efektif menjadi T_bg ≈ N_slide · T_obs. Prosedur seleksi katalog: kandidat diterima sebagai peristiwa tegas bila FAR ≤ 10⁻³ yr⁻¹ (untuk uji GR) atau P_astro ≥ 0,5 (untuk katalog CBC).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW170817, laju alarm palsu gabungan diperkirakan kurang dari 1 per 8,0×10⁴ tahun, memberikan keyakinan sangat tinggi jauh sebelum counterpart gamma terdeteksi. Latihan: bila N_slide = 10.000 kali pergeseran dilakukan pada data berdurasi 10 hari, berapa total tahun latar belakang efektif yang terkumpul?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemasukan prior laju populasi untuk menghitung P_astro dibahas lebih rinci pada katalog populasi (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kriteria kelayakan peristiwa untuk pengujian relativitas umum (Bab 16). <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abac et al. (2026, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Pipa Pencarian Bermodel dan Tak Bermodel (Burst)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pipeline pemfilteran cocok (PyCBC, GstLAL, MBTA, SPIIR) dengan metode koheren tak bermodel (cWB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis pipa pencarian yang sesuai berdasarkan massa biner dan potensi deviasi bentuk gelombang (eksentrisitas, mode tinggi, atau sinyal semburan tak terduga).</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan PyCBC/GstLAL pada BNS dan BBH standar bermassa rendah–menengah; peran cWB (coherent WaveBurst) yang menangkap GW150914 paling awal serta peka pada BBH berat dan sinyal eksentrik; keuntungan gabungan banyak pipa dalam GWTC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cWB: coherent WaveBurst berbasis dekomposisi wavelet; GstLAL: pipeline domain waktu berlatensi rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemfilteran cocok optimal secara teoretis untuk sinyal diketahui, sementara cWB memaksimumkan rasio energi koheren jaringan lintas detektor tanpa mengasumsikan bentuk gelombang analitik. Prosedur evaluasi: bandingkan kecocokan kandidat yang ditemukan bersama oleh pipa bermodel dan tak bermodel untuk menyingkirkan bias templat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>GW150914 pertama kali terdeteksi dalam hitungan menit oleh pipa berlatensi rendah cWB karena bentuk gelombangnya pendek dan sangat kuat di pita 50–250 Hz. Latihan: sebutkan satu jenis sumber biner padat yang lebih berisiko terlewat oleh pipa pemfilteran cocok standar dibandingkan cWB.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sinyal supernova runtuh inti dan burst murni non-biner berada di luar batas cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi deteksi dengan sistem peringatan dini multi-utusan di Bab 10. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0 Methods, LIGO-P2400293).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pemodelan Bentuk Gelombang: Post-Newtonian, EOB, Phenomenological, dan Relativitas Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah empat pilar pemodelan teoretis dan komputasional yang menghasilkan templat inspiral–merger–ringdown berakurasi tinggi untuk analisis data LVK.</p>

  <details>
  <summary><h3>A. Ekspansi Post-Newtonian (PN) pada Rezim Inspiral Awal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan deret pendekatan analitik kecepatan rendah (v/c ≪ 1) yang menggambarkan koreksi relativistik terhadap orbit Newtonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali makna orde PN (0PN, 1PN, 1,5PN, 2PN, dst.) serta parameter fisik yang muncul pada setiap orde koreksi fase.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter ekspansi v = (π·G·M·f/c³)^(1/3); ketergantungan fase 0PN hanya pada M_c; munculnya rasio massa simetris η pada 1PN; efek ekor gelombang (tail effect) dan kopling spin–orbit (χ_eff) pada 1,5PN; efek spin–spin pada 2PN.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde nPN berarti koreksi sebesar (v/c)^(2n) relatif terhadap suku terdepan Newtonian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema fase Fourier: Ψ(f) = 2πft_c − φ_c − π/4 + (3/(128·η·v⁵)) · Σ_k (ψ_k + ψ_k^l ln v)·v^k. Prosedur: identifikasi parameter baru yang terukur saat k meningkat (k=0 → M_c; k=2 → η; k=3 → χ_eff dan tail). Catatan: koreksi pasang surut bintang neutron muncul sangat tinggi di 5PN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat BNS berada pada f = 30 Hz, v/c ≈ 0,09 sehingga deret PN konvergen cepat; namun dekat ISCO (v/c ≈ 0,41), pemotongan deret PN menghasilkan kesalahan fase signifikan. Latihan: hitung nilai v/c untuk GW150914 (M = 65 M☉) pada f = 35 Hz dan f = 150 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan koefisien numerik suku 3,5PN ataupun 4PN secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengujian terparametrisasi koefisien PN pada Bab 16. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2026, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan Effective-One-Body (EOB) dan Kalibrasi ke Merger</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana masalah dua benda relativistik direduksi menjadi gerak satu benda efektif di dalam metrik terdeformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan ide dasar pemetaan Hamiltonian EOB dan alasan keluarga SEOBNR menjadi salah satu standar utama LVK.</p>
  <h4>Poin bahasan</h4>
  <p>Reduksi massa μ = m₁m₂/M; metrik Schwarzschild/Kerr efektif terdeformasi oleh η; penyambungan mulus dengan mode kuasi-normal ringdown; keluarga model modern seperti SEOBNRv5PHM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EOB: Effective-One-Body; μ: massa tereduksi; SEOBNR: Spinning EOB yang dikalibrasi Relativitas Numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hamiltonian EOB memetakan dua benda menjadi Hamiltonian efektif H_eff melalui H_EOB = M·c²·√(1 + 2η·(H_eff/(μ·c²) − 1)), yang menjamin keselarasan kembali ke batas partikel uji (η → 0). Prosedur: integrasikan persamaan gerak Hamilton dengan gaya disipasi radiasi → tempelkan QNM pada waktu puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada analisis GW150914, keluarga model EOBNR digunakan berdampingan dengan IMRPhenom untuk mengukur variasi sistematis antar-model pada massa dan spin komponen. Latihan: jelaskan mengapa biaya komputasi penyelesaian ODE domain waktu pada model EOB cenderung lebih tinggi daripada model fenomenologis domain frekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan potensi radial A(u; η) maupun persamaan Lagrange presesi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai pembanding utama terhadap keluarga IMRPhenom pada Bab 9. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>C. Keluarga Model Fenomenologis (IMRPhenom)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan strategi penyusunan rumus tertutup analitik di domain frekuensi untuk inferensi parameter berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan komputasi IMRPhenomXPHM dalam mencocokkan jutaan sampel Bayesian tanpa mengintegrasikan persamaan diferensial orbit.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan hibrida PN+EOB/NR menjadi polinomial rasional di domain frekuensi; pemodelan amplitudo dan fase terpisah; dukungan presesi spin dan mode harmonik tinggi (HM) pada generasi XPHM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IMRPhenom: Inspiral-Merger-Ringdown Phenomenological model; HM: Higher Modes (l, |m| selain 2,2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model domain frekuensi mengevaluasi h̃(f; θ) langsung sebagai fungsi aljabar tertutup dari (M, q, χ_eff, χ_p, f), sehingga waktu evaluasi per bentuk gelombang berada di orde milidetik. Prosedur: kalibrasikan koefisien fenomenologi terhadap basis data ratusan simulasi NR → uji mismatch di seluruh ruang parameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kecepatan evaluasi IMRPhenom menjadikannya andalan untuk analisis populasi ratusan peristiwa dalam GWTC-3 dan GWTC-4.0 serta estimasi cepat pasca-deteksi. Latihan: bandingkan keunggulan utama pendekatan EOBNR dan IMRPhenom saat menghadapi rasio massa ekstrem yang belum banyak disimulasikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan tabel lengkap koefisien polinomial kalibrasi model.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi analisis Bayesian (Bab 9) dan pemodelan populasi (Bab 15). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>D. Relativitas Numerik (NR) dan Model Pengganti (Surrogate)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peran simulasi superkomputer penuh persamaan Einstein sebagai acuan emas fase merger dan dasar model surrogate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan keterbatasan durasi dan biaya komputasi NR serta bagaimana model surrogate (NRSur) mempercepat interpolasi bentuk gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Penyelesaian langsung medan gravitasi non-linear kuat; katalog publik seperti SXS (Simulating eXtreme Spacetimes); biaya jutaan jam-CPU untuk satu simulasi; interpolasi reduksi basis (NRSur7dq4) yang sangat akurat namun terbatas panjang gelombang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NR: Numerical Relativity; SXS: katalog simulasi NR biner lubang hitam; Surrogate model: interpolator data-driven dari simulasi NR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akurasi mismatch model surrogate terhadap NR asli umumnya berada di bawah 10⁻³, jauh lebih akurat daripada batas kesalahan detektor LVK saat ini (meskipun ET/CE masa depan menuntut ketelitian lebih tinggi). Prosedur: pilih simulasi NR sebagai titik jangkar → konstruksi basis tereduksi → interpolasi parameter (q, χ₁, χ₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sinyal pendek ber-SNR tinggi seperti merger BBH bermassa total di atas 60 M☉, NRSur7dq4 menyediakan rujukan presisi tinggi tanpa asumsi penyambungan analitik. Latihan: sebutkan satu alasan mengapa model surrogate NR belum dapat langsung menggantikan PN/EOB untuk seluruh durasi 100 detik BNS di pita LIGO.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian skema diskritisasi spektral/beda hingga dan syarat batas gelombang tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tantangan akurasi besar bagi observatorium generasi ketiga ET dan CE (Bab 17). <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>E. Presesi Spin, Mode Harmonik Tinggi, dan Efek Pasang Surut</h3></summary>

  <p><strong>Catatan:</strong> Membedah fitur fisika halus di luar kuadrupol (2,2) terarah yang memecah degenerasi parameter pada sistem asimetris dan BNS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh spin tak sejajar (presesi, χ_p) dan mode harmonik lebih tinggi ((3,3), (2,1), (4,4)) terhadap modulasi bentuk gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Goyangan bidang orbit akibat komponen spin dalam bidang (χ_p); munculnya mode harmonik ganjil saat q kurang dari 1; pentingnya mode tinggi untuk memisahkan D_L dan ι serta memverifikasi rasio massa pada peristiwa seperti GW190412 dan GW190814.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_p: parameter spin presesi efektif dalam bidang orbit (0 ≤ χ_p ≤ 1); mode (l, m): komponen harmonik bola berbobot spin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sistem asimetris (q ≪ 1), kontribusi amplitudo mode (3,3) meningkat sebanding dengan δ = (m₁ − m₂)/M_total = √(1 − 4η) dan bergantung kuat pada sin ι. Prosedur: sertakan mode (2,2), (3,3), (2,1), dan (4,4) ketika rasio massa jauh dari 1 untuk meruntuhkan degenerasi jarak–inklinasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW190412 (m₁ ≈ 30 M☉, m₂ ≈ 8 M☉, q ≈ 0,28) dan GW190814 (q ≈ 0,11), kehadiran mode harmonik tinggi terbukti tegas dan mempertajam estimasi jarak serta inklinasi. Latihan: mengapa mode (3,3) menghilang secara simetri pada biner bermassa setara tak berputar (q = 1)?</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi rinci koreksi pasang surut bintang neutron dikaji secara khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju pemecahan degenerasi jarak–inklinasi di Bab 9 dan sirine standar di Bab 14. <strong>Sumber:</strong> Abbott et al. (2019, PRX 9, 011001); Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Inferensi Parameter Bayesian, Degenerasi Jarak-Inklinasi, dan Spin Efektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kerangka inferensi statistik Bayesian 15 parameter untuk mengekstraksi sifat fisis sumber biner padat dari data regangan berderau.</p>

  <details>
  <summary><h3>A. Teorema Bayes dan Fungsi Likelihood Gelombang Gravitasi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun hubungan formal antara distribusi posterior parameter sumber, likelihood berbasis derau Gaussian, dan prior astrofisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspresi log-likelihood Whittle domain frekuensi dan menafsirkan makna distribusi posterior ter-marginalisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Vektor 15 parameter BBH standar (8 intrinsik: m₁, m₂, dua vektor spin; 7 ekstrinsik: D_L, ι, RA, Dec, ψ, t_c, φ_c); asumsi derau Gaussian stasioner; peran bukti Bayesian (evidence Z) dalam perbandingan model.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(θ|d): distribusi posterior; p(d|θ): likelihood; p(θ): prior; Z = ∫ p(d|θ)p(θ)dθ: bukti Bayesian; BF = Z₁/Z₂: faktor Bayes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Log-likelihood mengikuti ln L(d|θ) = −½ · (d − h(θ) | d − h(θ)) + konstanta. Prosedur inferensi: pilih prior fisik → evaluasi likelihood di seluruh ruang θ memakai MCMC atau nested sampling → marginalisasi ke distribusi 1D/2D tiap parameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selisih log₁₀ Bayes factor sebesar 2 (BF = 100) mengindikasikan dukungan kuat bagi satu model terhadap model pembanding, seperti saat membandingkan model bermode tinggi terhadap model kuadrupol murni. Latihan: sebutkan perbedaan antara parameter intrinsik dan ekstrinsik sebuah BBH melingkar serta beri masing-masing dua contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan model populasi hierarkis untuk memperbarui prior lintas banyak peristiwa dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh pembacaan selang kredibel 90% pada GW150914 (Bab 4), GW170817 (Bab 11), dan uji GR (Bab 16). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>B. Algoritma Sampling: MCMC, Nested Sampling, dan Percepatan Komputasi</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan teknik numerik eksplorasi ruang parameter berdimensi tinggi agar hasil posterior konvergen dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan Markov Chain Monte Carlo (MCMC) dan Nested Sampling dalam menghasilkan sampel posterior dan menghitung evidence.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep rantai Markov (emcee, LALInference) versus pengirisan kontur likelihood (dynesty, Bilby); masalah korelasi multi-modal pada posisi langit; teknik percepatan seperti relative binning dan reduced order quadrature (ROQ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MCMC: Markov Chain Monte Carlo; ROQ: Reduced Order Quadrature; Bilby: pustaka Python standar inferensi Bayesian GW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nested sampling menghitung integral bukti Z = ∫ L(θ) dX secara adaptif sambil mengumpulkan sampel posterior ber-bobot. Prosedur verifikasi konvergensi: pantau nilai Autocorrelation Time pada MCMC atau ketidakpastian log-evidence pada Nested Sampling, lalu periksa distribusi dengan uji P–P (probability–probability).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan teknik relative binning atau ROQ, waktu inferensi parameter BBH dapat dipangkas dari hitungan hari menjadi hitungan menit tanpa kehilangan akurasi posterior. Latihan: jelaskan mengapa estimasi parameter BNS di pita 20–2048 Hz jauh lebih mahal secara komputasi dibanding BBH berdurasi pendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks kode implementasi pustaka Bilby baris per baris.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pembaruan estimasi parameter berkecepatan tinggi saat peringatan multi-utusan (Bab 10). <strong>Sumber:</strong> Abbott et al. (2019, PRX 9, 011001); Abac et al. (2025, GWTC-4.0 Methods, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>C. Degenerasi Jarak–Inklinasi dan Kurva Pisang Posterior</h3></summary>

  <p><strong>Catatan:</strong> Membedah alasan ketidakpastian jarak luminositas sering melampaui 30–40% hanya dari data gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara geometris mengapa biner face-on jauh menghasilkan amplitudo mirip dengan biner miring yang lebih dekat.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan h_+ ∝ (1 + cos²ι)/(2·D_L) dan h_× ∝ cos ι/D_L; bentuk kontur posterior melengkung (banana shape) di bidang D_L–ι; peran pemecah degenerasi oleh mode harmonik tinggi, presesi spin, dan pengamatan EM (jet GRB/galaksi inang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ι: sudut inklinasi orbit; D_L: jarak luminositas; θ_JN: sudut antara momentum sudut total J dan garis pandang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sudut inklinasi kecil (ι kurang dari 30°), cos ι ≈ 1 − ι²/2 sehingga kedua polarisasi berubah sangat lambat terhadap ι dan mengunci produk efektif cos ι / D_L. Prosedur pemutusan degenerasi: (1) masukkan mode tinggi (3,3) atau (2,1); (2) gabungkan dengan sudut pandang jet astrofisika (misalnya ~20°–30° pada GRB 170817A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW170817, pengukuran murni GW menghasilkan jarak D_L ≈ 40 (+8, −14) Mpc dengan ketidakpastian terutama disumbangkan oleh degenerasi ι; saat jarak NGC 4993 diketahui dari EM, inklinasi langsung terkunci tegas. Latihan: bandingkan rasio amplitudo h_+/h_× pada ι = 0° dan ι = 75° untuk melihat kepekaan polarisasi di dekat sisi samping.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak langsung degenerasi ini pada pengukuran konstanta Hubble H₀ dibedah khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep kunci dalam kosmologi sirine standar (Bab 14). <strong>Sumber:</strong> Abbott et al. (2017b, Nature 551, 85); Abbott et al. (2019, PRX 9, 011001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketidakpastian jarak D_L pada GW170817 sepenuhnya ditentukan oleh rendahnya SNR; kenyataannya GW170817 memiliki SNR sangat tinggi (32,4) namun tetap terdegenerasi pada sudut inklinasi.</p>
  </details>

  <details>
  <summary><h3>D. Degenerasi Rasio Massa–Spin Efektif (q–χ_eff)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana perubahan rasio massa q dapat dikompensasi sebagian oleh spin sejajar χ_eff dalam fase inspiral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan keterkaitan antara q dan χ_eff pada orde 1PN dan 1,5PN serta dampaknya terhadap lebar ketidakpastian massa komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Efek orbital hang-up dari χ_eff positif yang memperpanjang durasi inspiral (mirip efek penurunan η atau q); arah kontur korelasi di bidang (q, χ_eff); alasan χ_eff terukur jauh lebih tajam daripada χ₁ atau χ₂ secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_eff = (m₁χ₁cosθ₁ + m₂χ₂cosθ₂)/M_total; q = m₂/m₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi fase 1PN (sebanding dengan η⁻¹) dan 1,5PN (sebanding dengan χ_eff) menghasilkan korelasi negatif yang kuat antara q dan χ_eff: peningkatan χ_eff menyerupai penurunan q pada pita frekuensi menengah. Prosedur analisis: periksa kontur 2D (q, χ_eff) dan pastikan tidak memotong nilai spin secara semena-mena saat merancang prior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW170817, asumsi spin rendah (|χ| ≤ 0,05, konsisten dengan pulsar biner Galaksi) menyempitkan massa komponen dari 1,00–1,89 M☉ menjadi 1,16–1,60 M☉! Latihan: jelaskan mengapa asumsi spin rendah memutus degenerasi q–χ_eff secara drastis pada BNS.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi populasi χ_eff lintas seluruh katalog dikaji penuh pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan PN (Bab 8) dengan karakterisasi GW170817 (Bab 11). <strong>Sumber:</strong> Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan Prior Fisik dan Bias Pemilihan Inferensi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana asumsi prior pada massa, spin, jarak, dan inklinasi memengaruhi hasil posterior dan cara menghindarinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kepekaan posterior terhadap pilihan prior (misalnya prior spin isotropik vs sejajar, prior volume seragam pada jarak).</p>
  <h4>Poin bahasan</h4>
  <p>Prior jarak p(D_L) ∝ D_L² pada ruang Euclidean lokal (atau seragam dalam volume komoving); prior inklinasi isotropik p(cos ι) seragam di [−1, 1]; dampak prior terhadap massa komponen pada peristiwa SNR rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prior: distribusi probabilitas awal p(θ) sebelum data dianalisis; efek Malmquist: bias seleksi pengamatan terhadap sumber yang lebih terang dan lebih dekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada SNR rendah, posterior mendekati prior sehingga puncak probabilitas jarak tertarik ke D_L besar akibat prior volume D_L². Prosedur validasi: ulangi inferensi dengan dua prior berbeda (misalnya low-spin vs high-spin pada BNS) untuk memisahkan informasi data murni dari asumsi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk BNS GW170817, tim LVK secara konsisten mempublikasikan dua paket hasil sekaligus—low-spin prior (|χ| ≤ 0,05) dan high-spin prior (|χ| ≤ 0,89)—agar pembaca dapat menilai batas model secara transparan. Latihan: sebutkan mengapa prior p(ι) seragam bukan prior isotropik yang benar di ruang tiga dimensi (seharusnya p(cos ι) atau sin ι).</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan koreksi volume ruang-waktu untuk perhitungan laju merger dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir statistik pada studi katalog dan kosmologi (Bab 14–15). <strong>Sumber:</strong> Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>F. Galat Sistematis Antar-Model Bentuk Gelombang dan Marginalisasi Kalibrasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara menggabungkan ketidakpastian kalibrasi detektor dan variasi antar-keluarga templat ke dalam selang kredibel akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan galat statistik (akibat SNR hingga) dari galat sistematis (akibat model gelombang dan kalibrasi instrumen).</p>
  <h4>Poin bahasan</h4>
  <p>Marginalisasi spline atas galat amplitudo dan fase PCal (Bab 6); penggabungan sampel posterior dari minimal dua keluarga templat independen (misalnya IMRPhenom dan EOBNR); situasi ketika galat sistematis melampaui galat statistik pada SNR tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ_stat: ketidakpastian statistik (∝ 1/SNR); σ_sys: ketidakpastian sistematis (tidak turun saat SNR naik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total lebar selang mengikuti aturan kuadrat σ_tot ≈ √(σ_stat² + σ_sys²). Prosedur mitigasi: gabungkan posterior berbobot setara atau berbasis faktor Bayes antar-keluarga model saat menerbitkan parameter katalog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada GW150914, sumber ketidakpastian dominan masih berupa σ_stat akibat SNR ≈ 24, namun pada detektor ET/CE (SNR ratusan hingga ribuan), σ_sys pemodelan gelombang akan mendominasi dan menuntut simulasi NR generasi baru. Latihan: bila σ_stat = 0,04 dan σ_sys = 0,03, hitung total σ_tot serta tentukan berapa perbaikan σ_tot jika SNR digandakan tanpa memperbaiki model.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencampuran posterior berbasis Gaussian process secara matematis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas akurasi model (Bab 8) dengan tuntutan riset instrumen masa depan (Bab 17). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Lokalisasi Langit Multi-Detektor dan Peringatan Dini (Low-Latency Alerts)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas metode pemetaan posisi sumber di bola langit secara cepat dalam hitungan detik hingga menit untuk mengarahkan teleskop elektromagnetik tindak lanjut.</p>

  <details>
  <summary><h3>A. Triangulasi Jeda Waktu Tiba dan Pembentukan Cincin Annulus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan geometri penentuan posisi langit dari perbedaan waktu kedatangan sinyal antar dua, tiga, dan empat detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lebar ketidakpastian sudut cincin annulus Δθ dari ketidakpastian pewaktuan δt dan jarak basis antar-detektor D.</p>
  <h4>Poin bahasan</h4>
  <p>Cincin annulus untuk jaringan dua detektor (H1–L1); dua titik irisan cermin saat Virgo bergabung; pemecahan degenerasi cermin melalui rasio amplitudo dan konsistensi fase; penurunan luas langit dari ~1000 deg² menjadi ~10–30 deg².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D: jarak garis lurus antar-situs (m); δt: ketidakpastian waktu tiba (~1/(2π·ρ·σ_f)); σ_f: lebar pita frekuensi efektif sinyal (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakpastian sudut cincin sekitar Δθ ≈ c·δt / (D·sin θ). Prosedur lokalisasi cepat: ukur t_i dan fase di tiap detektor → potong cincin waktu tiba → bobot probabilitas berdasarkan konsistensi fungsi pola antena F_+, F_×.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sinyal BNS ber-SNR tinggi dengan lebar pita efektif σ_f ≈ 100 Hz, δt berada di orde ~0,1 ms sehingga Δθ dapat mencapai ~1° pada basis 3000 km; GW170817 terkunci pada area 28 deg² (90%). Latihan: hitung batas atas jeda waktu tiba antar LIGO Livingston dan Virgo (jarak ~8000 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek pergeseran orbit detektor ruang angkasa LISA yang melokalisasi jauh sebelum merger dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan operasional pencarian galaksi inang NGC 4993 pada GW170817 (Bab 12). <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>B. Peta Langit 3D dan Integrasi Katalog Galaksi</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana penambahan estimasi jarak D_L pada peta sudut 2D memangkas jumlah galaksi kandidat secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara menggabungkan posterior volume 3D (RA, Dec, D_L) dengan katalog galaksi (seperti GLADE/GLADE+) untuk menentukan prioritas bidikan teleskop.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi HEALPix ber-resolusi variabel (multi-order skymaps); pembobotan luminositas galaksi pita-K/B sebagai proksi massa bintang; penyusutan daftar kandidat dari ribuan menjadi puluhan galaksi di dalam volume GW170817.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HEALPix: Hierarchical Equal Area isoLatitude Pixelization; V_90%: volume komoving kredibel 90% (Mpc³).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Volume ruang terlokalisasi diperkirakan melalui V ≈ (1/3)·ΔΩ·(D_max³ − D_min³). Prosedur prioritas pengamatan: urutkan galaksi di dalam V_90% berdasarkan skor gabungan probabilitas posisi GW × luminositas galaksi → arahkan teleskop berbidang pandang sempit secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kasus GW170817, penggabungan area 28 deg² dengan jarak ~40 Mpc memotong kandidat galaksi hingga tinggal sekitar beberapa puluh galaksi terang—memungkinkan teleskop Swope 1 meter menemukan AT 2017gfo di NGC 4993 hanya dalam 10,87 jam pasca-merger. Latihan: bila ketidakpastian jarak konstan, jelaskan bagaimana penambahan detektor KAGRA mengurangi volume pencarian V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format biner FITS standar secara teknis pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam protokol tindak lanjut multi-utusan (Bab 13). <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>C. Algoritma BAYESTAR dan Inferensi Berlatensi Rendah</h3></summary>

  <p><strong>Catatan:</strong> Membedah arsitektur pembuatan peta langit dalam hitungan detik sebelum inferensi Bayesian penuh selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan peran BAYESTAR (latensi detik) dengan Bilby/LALInference penuh (latensi jam–hari).</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi waktu, fase, dan amplitudo puncak langsung dari pipa pencarian; marginalisasi cepat atas parameter ekstrinsik dengan massa intrinsik tetap; pengiriman pemberitahuan publik melalui GCN/GraceDB selama O3 dan O4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BAYESTAR: Bayesian Triangulation and Rapid Localization; GraceDB: Gravitational-wave Candidate Event Database; GCN: General Coordinates Network.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan menganggap (m₁, m₂) tetap dari templat pemicu terbaik, BAYESTAR menyederhanakan integral likelihood menjadi komputasi grid cepat yang tuntas di bawah 10 detik. Prosedur: terbitkan peringatan awal (Initial Notice) lewat BAYESTAR → perbarui peta langit (Update Notice) sesudah inferensi penuh selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama O4, ratusan peringatan publik berlatensi rendah dikirim melalui GCN/SCiMMA sehingga komunitas astronomi dunia dapat segera mengarahkan teleskop sinar gamma, sinar-X, optik, dan radio. Latihan: sebutkan satu risiko bila peringatan awal terlalu lambat diterbitkan (misalnya 6 jam pasca-merger) terhadap pengamatan emisi kilat kilonova biru.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian protokol API jaringan peringatan dini berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan operasional ke sistem pengamatan gabungan GW170817 (Bab 12–13). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>D. Peringatan Dini Pra-Merger (Early-Warning Alerts)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep mendeteksi BNS beberapa detik hingga jam sebelum kedua bintang neutron bertabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan durasi sinyal BNS di pita frekuensi rendah terhadap peluang pengiriman peringatan pra-merger.</p>
  <h4>Poin bahasan</h4>
  <p>Bank templat terpotong pada frekuensi atas (misalnya 30–60 Hz) untuk memicu alarm saat SNR awal sudah melampaui ambang; keterbatasan peringatan pra-merger pada LVK (detik–puluhan detik) dibanding ET/CE (puluhan menit hingga jam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>t_EW: waktu jeda peringatan sebelum merger (s atau menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mengacu pada rumus τ(f) dari Bab 2, sinyal BNS pada f = 20 Hz masih menyisakan ratusan detik sebelum merger, dan pada f = 2 Hz (ET) menyisakan hingga puluhan jam. Prosedur: jalankan pemfilteran cocok terpotong secara waktu-nyata → terbitkan koordinat awal bila SNR kumulatif memenuhi ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peringatan dini sebelum merger membuka peluang menangkap emisi elektromagnetik prompt (seperti kilatan radio pra-merger atau detik awal GRB pendek) saat peristiwa berlangsung. Latihan: jelaskan mengapa strategi peringatan pra-merger sangat sulit diterapkan pada BBH berat bermassa total 80 M☉ di pita LIGO saat ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian rinci kinerja peringatan dini ET dan CE dibahas kembali di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori durasi inspiral (Bab 2) dengan instrumen masa depan (Bab 17). <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>E. Strategi Pelacakan Teleskop dan Kopling dengan Pemicu GRB</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sinergi antara peta langit gelombang gravitasi dan lokalisasi dari satelit sinar gamma seperti Fermi-GBM dan INTEGRAL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan bagaimana waktu tunda sinyal antar-satelit sinar gamma dan detektor GW saling memverifikasi serta memotong luas daerah pencarian.</p>
  <h4>Poin bahasan</h4>
  <p>Konfirmasi silang GW170817 dengan GRB 170817A (jeda 1,734 ± 0,054 s); pengamatan tiling teleskop survei optik lebar (ZTF, DECam, Rubin) vs teleskop terarah galaksi (Swope); hambatan awan, Matahari, dan bidang Galaksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiling: pemotretan berpetak menutupi daerah ketidakpastian langit; FoV: medan pandang teleskop (deg²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah eksposur yang dibutuhkan untuk memetakan luas ΔΩ_90% adalah N_tile ≈ ΔΩ_90% / FoV. Prosedur: iriskan peta langit GW dengan daerah kesalahan Fermi/INTEGRAL → sesuaikan waktu eksposur terhadap jarak D_L dan batas magnitudo kilonova.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan teleskop bermedan pandang 2 deg², area 28 deg² membutuhkan minimal 14 petak (atau beberapa kali lebih sedikit dengan teknik terarah galaksi), sedangkan area 1000 deg² membutuhkan 500 petak yang sangat berat dikejar sebelum kilonova memudar. Latihan: hitung jumlah petak minimal untuk menyisir area 120 deg² menggunakan teleskop dengan FoV 9,6 deg² (seperti kamera Vera C. Rubin).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam rancangan optik kamera CCD survei langit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis tuntas kolaborasi multi-utusan GW170817 di Bab 12 dan Bab 13. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Galaxies Review (2025, 13(5), 112).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Merger Bintang Neutron Biner GW170817 dan Fisika Materi Padat Pasang Surut</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara mendalam sinyal gelombang gravitasi GW170817—merger bintang neutron biner pertama yang diamati—dan bagaimana deformasi pasang surutnya menguji persamaan keadaan (EoS) materi nuklir.</p>

  <details>
  <summary><h3>A. Kronologi Sinyal GW170817 dan Rekonstruksi di L1, H1, dan Virgo</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri deteksi 17 Agustus 2017 pukul 12:41:04 UTC dengan durasi sinyal sekitar 100 detik dan SNR 32,4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ciri sinyal GW170817, peran kunci Virgo dalam lokalisasi langit, dan pembersihan glitch pada L1.</p>
  <h4>Poin bahasan</h4>
  <p>Kuatnya sinyal SNR gabungan 32,4 (terkuat saat O2); durasi ~100 detik sejak ~24 Hz; pembersihan glitch keras 1,1 detik sebelum merger di L1; fungsi titik buta Virgo dalam memotong luas langit hingga 28 deg².</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAR kurang dari 1 per 8,0×10⁴ tahun; SNR = 32,4; jarak 40 (+8, −14) Mpc (atau ~134 juta tahun cahaya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran langsung durasi dan ribuan siklus di pita 24–1000 Hz menghasilkan penguncian massa chirp kerangka detektor M_c,det ≈ 1,1977 M☉ dan kerangka sumber M_c,src = 1,188 (+0,004, −0,002) M☉ (z ≈ 0,0099). Prosedur: bersihkan glitch domain waktu → jalankan inferensi Bayesian memakai templat pasang surut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketidakpastian massa chirp GW170817 berada di bawah setengah persen—presisi luar biasa dibanding BBH pendek seperti GW150914. Latihan: gunakan z = 0,0099 untuk memeriksa konversi M_c,det ≈ 1,1977 M☉ menjadi M_c,src ≈ 1,186–1,188 M☉.</p>
  <h4>Batas Cakupan</h4>
  <p>Tindak lanjut elektromagnetik GRB 170817A dan kilonova AT 2017gfo dibahas khusus pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan bagi batas deformabilitas pasang surut pada Subbab C–D. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>B. Rentang Massa Komponen: Prior Low-Spin vs High-Spin</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan hasil estimasi massa m₁ dan m₂ di bawah dua asumsi spin astrofisika berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan konsekuensi asumsi low-spin (|χ| ≤ 0,05) terhadap high-spin (|χ| ≤ 0,89) dalam menentukan batas massa bintang neutron GW170817.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil low-spin (konsisten dengan pulsar biner Galaksi): m₁ ∈ [1,36; 1,60] M☉, m₂ ∈ [1,17; 1,36] M☉, massa total 2,73–2,74 M☉; hasil high-spin: rentang melebar menjadi 1,00–1,89 M☉ (analisis revisi 2019) atau 0,86–2,26 M☉ (analisis awal 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prior low-spin: batas |χ₁,₂| ≤ 0,05; prior high-spin: batas |χ₁,₂| ≤ 0,89; M_total: massa total sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena massa chirp M_c terkunci sangat rapat, pelebaran rentang rasio massa q akibat ketidakpastian spin langsung menggeser nilai m₁ ke atas dan m₂ ke bawah secara bersamaan sambil mempertahankan M_c konstan. Prosedur: laporkan selalu kedua himpunan hasil agar pembaca melihat batas kepekaan model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pulsar biner yang diperkirakan bergabung dalam waktu Hubble di Bima Sakti memiliki spin rendah? Karena laju perlambatan rotasi magnetik selama ratusan juta tahun memangkas spin jauh sebelum merger. Latihan: cek apakah M_total ≈ 2,74 M☉ konsisten dengan penjumlahan batas tengah m₁ = 1,46 M☉ dan m₂ = 1,27 M☉.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas mekanisme evolusi pembentukan pulsar biner daur ulang (recycled pulsar) secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan massa ketika memodelkan sisa merger dan ejekta kilonova (Bab 12). <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>C. Deformabilitas Pasang Surut (Tidal Deformability) sebagai Penanda Materi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana gravitasi bintang pasangan meregangkan bentuk bintang neutron menjelang merger dan meninggalkan jejak pada fase gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan parameter deformabilitas pasang surut tak berdimensi Λ dan parameter gabungan Λ̃.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan mendasar BBH (Λ = 0) dengan BNS (Λ lebih dari 0); arti fisik bilangan Love k₂ dan kekompakan C; percepatan laju inspiral karena energi terpakai untuk meregangkan bintang (muncul di koreksi fase 5PN).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Λ = (2/3)·k₂·(c²·R/(G·M))⁵: deformabilitas pasang surut tak berdimensi; k₂: bilangan Love kuadrupol; R: jari-jari bintang neutron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Deformabilitas efektif biner ditulis Λ̃ = (16/13)·[(m₁ + 12m₂)·m₁⁴·Λ₁ + (m₂ + 12m₁)·m₂⁴·Λ₂] / (m₁ + m₂)⁵. Untuk massa setara m₁ = m₂, Λ̃ = Λ₁ = Λ₂. Prosedur pembacaan: semakin kaku persamaan keadaan (EoS), semakin besar jari-jari R, sehingga Λ melonjak drastis karena bergantung pada R⁵.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua bintang neutron memiliki massa sama tetapi jari-jari yang satu 10% lebih besar, deformabilitas pasang surutnya akan lebih besar sekitar (1,10)⁵ ≈ 1,61 kali lipat! Latihan: jelaskan mengapa efek pasang surut hanya teramati jelas pada frekuensi di atas ~300–400 Hz tepat menjelang merger.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan perturbasi statis untuk menghitung bilangan Love k₂ dari struktur dalam bintang.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk membatasi jari-jari bintang neutron dan persamaan keadaan nuklir pada Subbab D. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal GW170817 dapat langsung mengukur jari-jari R secara bebas model tanpa asumsi hubungan antara R, M, dan k₂ melalui persamaan keadaan.</p>
  </details>

  <details>
  <summary><h3>D. Pembatasan Persamaan Keadaan (EoS) Materi Nuklir Padat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana batas atas Λ̃ dari GW170817 menyingkirkan model EoS bintang neutron yang terlalu kaku (jari-jari sangat besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan batas observasional jari-jari bintang neutron bermassa 1,4 M☉ dari GW170817 serta sinerginya dengan pengukuran pulsar masif.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas Λ̃ ≤ 800 (low-spin, PRL 2017) dan penguatan pada Λ̃ ≈ 300 (+420, −230) pada revisi PRX 2019; kecenderungan mendukung EoS lunak hingga menengah (jari-jari tipikal ~11–13 km); konsistensi dengan pengamatan sinar-X NICER.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EoS: Equation of State p(ρ); R_1.4: jari-jari bintang neutron bermassa 1,4 M☉ (km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan antara batas atas Λ̃ dan kekompakan menekan model EoS yang memprediksi R_1.4 lebih besar dari ~13,5–14 km, sementara pulsar bermassa ≥ 2 M☉ menyingkirkan model yang terlalu lunak untuk menahan runtuhan gravitasional. Prosedur: petakan pita (Λ̃, M_c) terhadap kurva prediksi berbagai model nuklir (misalnya SLy, AP4, H4, MS1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran GW170817 menyiratkan tidak ada tanda deformasi pasang surut ekstrem sehingga model sangat kaku (seperti MS1) tersingkir pada selang kredibel 90%. Latihan: jelaskan secara fisik mengapa kombinasi batas bawah massa maksimum (dari pulsar radio ≥ 2 M☉) dan batas atas Λ̃ (dari GW) mengapit rapat wilayah EoS yang diizinkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail fisika inti kuark-gluon atau hiperon di dalam kerak bintang neutron berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan penting terhadap batas massa objek sekunder GW190814 di Bab 15. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Abbott et al. (2019, PRX 9, 011001).</p>
  </details>

  <details>
  <summary><h3>E. Nasib Sisa Merger BNS dan Gelombang Gravitasi Pasca-Merger</h3></summary>

  <p><strong>Catatan:</strong> Mengulas kemungkinan sifat objek sisa GW170817 dan mengapa frekuensi pasca-merger (2–4 kHz) sulit dijangkau LIGO generasi kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan empat jalur evolusi sisa BNS (kolaps langsung ke BH, hypermassive NS, supramassive NS, NS stabil) dan batasan frekuensi detektor saat ini.</p>
  <h4>Poin bahasan</h4>
  <p>Massa total ~2,74 M☉ yang melampaui batas maksimum bintang neutron non-rotasi; potensi dukungan rotasi diferensial singkat pada HMNS; spektrum osilasi pasca-merger 2–4 kHz; ketiadaan sinyal pasca-merger terdeteksi pada GW170817 karena turunnya sensitivitas LIGO di atas 1 kHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HMNS: Hypermassive Neutron Star; SMNS: Supramassive Neutron Star; f_peak,pm: frekuensi dominan osilasi pasca-merger (2–4 kHz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas LIGO menurun di atas 1 kHz akibat shot noise sehingga batas atas regangan pasca-merger GW170817 belum mampu memastikan secara langsung apakah sisa langsung kolaps atau bertahan sebagai HMNS selama ratusan milidetik. Prosedur evaluasi: bandingkan massa sisa dengan batas TOV (M_TOV) dan periksa bukti EM (kilonova biru/merah dan jeda GRB).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk detektor generasi ketiga seperti Cosmic Explorer (khususnya konfigurasi 20 km ter-tune), peningkatan SNR sekitar 30% di pita 2–4 kHz dirancang khusus untuk menangkap osilasi pasca-merger ini secara langsung! Latihan: sebutkan satu tanda elektromagnetik yang mengindikasikan sisa GW170817 tidak kolaps seketika menjadi lubang hitam.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian optik konfigurasi 20 km Cosmic Explorer dan Einstein Telescope diuraikan lebih lanjut di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika sisa merger GW170817 dengan motivasi kilonova Bab 12 dan detektor generasi ketiga Bab 17. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kilonova AT 2017gfo, GRB 170817A, dan Sintesis Unsur Proses-r</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah fenomena elektromagnetik paling spektakuler yang mengiringi merger bintang neutron biner GW170817, dari semburan sinar gamma singkat hingga peluruhan radioaktif unsur berat.</p>

  <details>
  <summary><h3>A. Semburan Sinar Gamma Singkat GRB 170817A dan Keterkaitan dengan Merger BNS</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bukti langsung pertama bahwa merger bintang neutron biner memicu ledakan sinar gamma berdurasi pendek (sGRB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan jeda waktu 1,7 detik antara GW170817 dan GRB 170817A serta menguraikan alasan luminositas gamma-nya tampak lemah.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi independen oleh Fermi-GBM dan INTEGRAL; jeda waktu tiba 1,734 ± 0,054 s pasca-coalescence; peredupan ekstrem akibat jet yang tidak mengarah tepat ke Bumi (off-axis sekitar 20°–30°); struktur jet (structured jet vs cocoon).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sGRB: short Gamma-Ray Burst (durasi kurang dari 2 detik); θ_v: sudut pandang terhadap sumbu jet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi gamma isotropik ekuivalen E_γ,iso ≈ 10⁴⁶ erg, beberapa orde lebih redup daripada sGRB klasik kosmologis (10⁵⁰–10⁵² erg). Prosedur interpretasi: cocokkan penundaan munculnya afterglow sinar-X (Chandra) dan radio (VLA) yang terus menguat berbulan-bulan pasca-merger untuk membedakan jet terstruktur off-axis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan afterglow sinar-X dari GW170817 baru mulai meredup setelah ~260 hari dan masih terdeteksi pada 5σ oleh Chandra setelah 940 hari pasca-merger. Latihan: sebutkan dua penyebab fisis yang menyumbang jeda waktu 1,7 detik antara merger GW dan terbitnya foton gamma GRB 170817A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan mekanisme percepatan partikel kejutan internal maupun eksternal relativistik secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan uji batas kecepatan gravitasi di Bab 13. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>B. Penemuan Transien Optik AT 2017gfo di Galaksi NGC 4993</h3></summary>

  <p><strong>Catatan:</strong> Merekam sejarah penemuan sumber optik pertama pasangan gelombang gravitasi oleh teleskop Swope 10,87 jam pasca-merger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan kronologi penemuan optik/inframerah AT 2017gfo dan karakteristik galaksi inangnya NGC 4993.</p>
  <h4>Poin bahasan</h4>
  <p>Galaksi eliptikal/lentikular NGC 4993 (J2000: RA 13h 09m 48,08s, Dec −23° 22′ 53,3″, z = 0,0099); variasi nama katalog historis (AT 2017gfo, SSS17a, DLT17ck); konfirmasi cepat oleh teleskop di seluruh dunia sebelum terbenam di cakrawala barat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AT 2017gfo: penamaan resmi IAU bagi sumber UV–optik–inframerah GW170817.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak NGC 4993 (~40 Mpc) membuat transien mencapai magnitudo optik puncak sekitar m_r ≈ 17 mag—cukup terang untuk diamati teleskop kelas 1 meter. Prosedur identifikasi: bandingkan citra lapangan baru terhadap citra arsip pra-merger untuk menyingkirkan supernova latar belakang dan asteroid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiadaan laju pembentukan bintang tinggi di galaksi tua NGC 4993 konsisten dengan waktu tunda evolusi biner bintang neutron selama miliaran tahun sebelum akhirnya bergabung akibat radiasi gelombang gravitasi. Latihan: hitung mengapa pengamatan cepat (kurang dari 12 jam) sangat menentukan keberhasilan penangkapan puncak emisi biru kilonova.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik fotometri aperture CCD secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Penentuan pergeseran merah galaksi inang NGC 4993 menjadi kunci pengukuran H₀ di Bab 14. <strong>Sumber:</strong> Abbott et al. (2017b, Nature 551, 85); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>C. Fisika Kilonova: Peluruhan Radioaktif dan Evolusi Warna Biru ke Merah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sumber energi termal kilonova dan alasan spektrumnya bergeser drastis dari biru terang (hari 1) ke merah inframerah (minggu 1–2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan komposisi unsur lantanida dengan opasitas optik κ dan evolusi warna kurva cahaya kilonova.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber energi peluruhan beta isotop berat tak stabil (bukan peluruhan ⁵⁶Ni seperti supernova Tipe Ia); peran ejekta miskin lantanida (fraksi elektron Y_e tinggi → opasitas rendah → kilonova biru cepat); peran ejekta kaya lantanida (Y_e rendah → opasitas tinggi → kilonova merah lambat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>κ: opasitas spesifik materi ejekta (cm²/g); Y_e: fraksi elektron; M_ej: massa ejekta (M☉); v_ej: kecepatan ekspansi (c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu difusi puncak cahaya kilonova mengikuti skala Arnett t_peak ≈ √(2·κ·M_ej / (13,7·c·v_ej)). Prosedur pemodelan dua komponen: pisahkan kurva cahaya menjadi komponen biru (κ ≈ 0,5 cm²/g, cepat, di kutub) dan komponen merah (κ ≈ 10 cm²/g, lambat, di bidang ekuator).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ejekta berkecepatan v_ej ≈ 0,2c dan massa M_ej ≈ 0,03 M☉, lonjakan opasitas dari 0,5 ke 10 cm²/g memperlambat waktu puncak dari sekitar 1 hari menjadi sekitar 4–7 hari serta menggeser puncak radiasi ke inframerah dekat. Latihan: jelaskan secara kualitatif mengapa emisi inframerah AT 2017gfo bertahan jauh lebih lama daripada emisi ultraviolet-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan perpindahan radiatif atomik rinci orbital f lantanida berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat ejekta dengan perkiraan total sintesis emas dan platinum (Subbab D). <strong>Sumber:</strong> Wang et al. (2017, ApJL 851, L18); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>D. Nukleosintesis Proses-r dan Asal-Usul Emas serta Platinum</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan bagaimana kondisi kaya neutron pada ejekta merger BNS membentuk separuh unsur lebih berat dari besi di alam semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan massa unsur berat yang diproduksi pada satu peristiwa kilonova seperti GW170817 dan menilai perannya di skala galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Proses penangkapan neutron cepat (r-process) saat rapat neutron ekstrem; pengenalan garis absorpsi strontium pada spektrum AT 2017gfo; perkiraan total massa ejekta kaya unsur berat ~0,03–0,05 M☉ (~16.000 massa Bumi, termasuk beberapa massa Bumi emas dan platinum).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r-process: rapid neutron-capture process; M_☉ ≈ 333.000 M_⊕ (massa Bumi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total hasil unsur berat per galaksi dapat diestimasi melalui M_r,tot ≈ R_BNS · T_gal · M_ej, dengan R_BNS adalah laju merger per galaksi dan T_gal usia galaksi. Prosedur verifikasi: bandingkan rasio kelimpahan r-process bintang tua galaksi terhadap hasil pengamatan kilonova tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan M_ej ≈ 0,05 M☉ (~16.650 massa Bumi), meski laju merger BNS jauh lebih jarang dibanding supernova, tiap peristiwa menghasilkan begitu banyak unsur berat sehingga mampu menyumbang sebagian besar emas dan platinum kosmos. Latihan: jika satu galaksi Bima Sakti mengalami 1 merger BNS setiap 30.000 tahun selama 10 miliar tahun dengan rata-rata M_ej = 0,04 M☉, hitung total massa unsur proses-r yang dilepaskan.</p>
  <h4>Batas Cakupan</h4>
  <p>Debat tentang kontribusi relatif kolapsar (supernova berputar cepat) dibanding BNS tidak dibahas mendalam di luar catatan batas bukti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu capaian astrofisika terpenting dari katalog multi-utusan (Bab 13). <strong>Sumber:</strong> Wang et al. (2017, ApJL 851, L18); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>E. Afterglow Multi-Panjang Gelombang: Radio, Optik, dan Sinar-X</h3></summary>

  <p><strong>Catatan:</strong> Memantau perkembangan cahaya non-termal dari interaksi jet relativistik off-axis dengan medium antarbintang selama bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kenaikan tertunda afterglow sinar-X/radio GW170817 akibat efek pancaran relativistik (relativistic beaming) yang melebar seiring perlambatan jet.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak terlihatnya afterglow sinar-X/radio pada minggu pertama; kemunculan pertama sinar-X (hari ke-9) dan radio (hari ke-16); puncak luminositas setelah ~150–160 hari; pengukuran gerak semu superluminal radio oleh VLBI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Γ: faktor Lorentz jet; θ_beam ≈ 1/Γ: sudut kerucut pancaran relativistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Radiasi dari jet off-axis tetap tersembunyi selama θ_v lebih besar dari 1/Γ. Ketika jet terperlambat oleh gas medium antarbintang sehingga 1/Γ mendekati θ_v, fluks teramati meningkat tajam hingga mencapai puncak lalu meluruh. Prosedur: cocokkan kurva cahaya radio/sinar-X + pergeseran posisi VLBI untuk mengunci sudut pandang θ_v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi VLBI dan afterglow GW170817 menunjukkan sudut pandang θ_v ≈ 20°–30°, yang sekaligus membantu memecah degenerasi jarak–inklinasi GW170817 dan mempertajam pengukuran H₀! Latihan: jelaskan mengapa kemunculan afterglow sinar-X setelah 9 hari bukan disebabkan kilonova termal biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas dinamika shock synchrotron secara terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk memperbaiki presisi konstanta Hubble sirine standar di Bab 14. <strong>Sumber:</strong> Abbott et al. (2017b, Nature 551, 85); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>F. Mencari Kilonova Berikutnya: Tantangan O3, O4, dan Era Rubin</h3></summary>

  <p><strong>Catatan:</strong> Menelaah mengapa peristiwa kembar seindah GW170817 belum langsung terulang dalam jumlah besar pada O3 dan O4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis faktor jarak, geometri sudut pandang, serta kecerahan intrinsik yang membatasi penemuan kilonova baru.</p>
  <h4>Poin bahasan</h4>
  <p>Peristiwa BNS kedua GW190425 yang berjarak lebih jauh (~159 Mpc) dan hanya terdeteksi satu detektor LIGO (area langit sangat luas); kebutuhan teleskop dalam berbidang lebar seperti Vera C. Rubin Observatory (LSST); masa depan kombinasi GW dan survei inframerah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BNS range: jangkauan deteksi rata-rata BNS; m_lim: batas magnitudo survei optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penambahan jarak sebesar 4× (dari 40 Mpc ke 160 Mpc) meredupkan kecerahan tampak kilonova sebesar 4² = 16 kali (~3 magnitudo lebih redup, dari m ≈ 17 ke m ≈ 20), sementara area langit berpotensi membengkak tajam. Prosedur survei: optimalkan kedalaman eksposur dan kecepatan kunjungan ulang pada 24–48 jam pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu teleskop dapat mengamati hingga magnitudo 21, kilonova mirip AT 2017gfo dapat dijangkau hingga jarak sekitar 250 Mpc dalam dua hari pertama. Latihan: hitung berapa magnitudo lebih redup suatu kilonova bila jaraknya meningkat dari 40 Mpc ke 200 Mpc.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain instrumen LSST tidak dibahas di luar kapasitas tindak lanjut GW.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran GW170817 dengan prospek ET/CE dan kosmologi presisi (Bab 14 dan 17). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082); Galaxies Review (2025, 13(5), 112).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Astronomi Multi-Utusan (Multi-Messenger): Tindak Lanjut Elektromagnetik dan Batas Kecepatan Gravitasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah sinergi antara gelombang gravitasi, spektrum elektromagnetik, serta batas pengamatan neutrino pada merger biner padat dan dampak fundamentalnya pada fisika teoretis.</p>

  <details>
  <summary><h3>A. Uji Langsung Kecepatan Gelombang Gravitasi (v_GW = c)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana jeda 1,7 detik pada perjalanan 134 juta tahun cahaya menguji selisih kecepatan gravitasi dan cahaya dengan presisi 10⁻¹⁵.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas atas dan batas bawah fraksional (v_GW − c)/c dari waktu tunda dan jarak sumber GW170817.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi konservatif jeda emisi intrinsik 0–10 detik; perjalanan melintasi jarak ~40 Mpc (~4,1×10¹⁵ detik cahaya); implikasi gugurnya banyak model gravitasi termodifikasi (seperti sejumlah keluarga Horndeski dan TeVeS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_GW: kecepatan rambat gelombang gravitasi; c: kecepatan cahaya vakum; Δt_obs = 1,734 ± 0,054 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih fraksional mengikuti Δv/c ≈ (c·Δt) / D. Dengan D ≈ 40 Mpc (1,23×10²⁴ m) dan asumsi jeda intrinsik Δt ∈ [−10, +10] s (setelah memperhitungkan delay jet), tercapai batas ketat −3×10⁻¹⁵ ≤ (v_GW − c)/c ≤ +7×10⁻¹⁶. Prosedur: periksa konsistensi tanda batas waktu untuk skenario emisi simultan dan tertunda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seandainya gelombang gravitasi melambat hanya seperseribu triliun saja dibanding cahaya, sinyal GW170817 akan tiba beberapa bulan setelah kilatan gamma—faktanya keduanya tiba berselang hanya 1,7 detik. Latihan: hitung besar batas atas Δv/c jika sebuah merger serupa terdeteksi pada jarak 100 Mpc dengan jeda terukur 2,0 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan Lagrangian teori Horndeski secara penuh (ranah teori gravitasi lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian uji relativitas umum berbasis GW pada Bab 16. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>B. Uji Prinsip Kesetaraan Lemah (Shapiro Time Delay)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan perjalanan bersama gelombang gravitasi dan foton melewati sumur gravitasi Bima Sakti untuk menguji apakah keduanya merasakan kelengkungan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbandingan parameter pasca-Newtonian terparametrisasi (PPN) γ_GW dan γ_EM melalui perbedaan tunda Shapiro.</p>
  <h4>Poin bahasan</h4>
  <p>Perkiraan potensial gravitasi Bima Sakti sepanjang garis pandang ke NGC 4993; besaran tunda Shapiro total ~400 hari bagi cahaya yang melintasi sumur gravitasi Galaksi; kesepakatan antara γ_GW dan γ_EM pada orde 10⁻⁶–10⁻⁷.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>γ_PPN: parameter kelengkungan ruang per satuan massa; Δt_Shapiro: keterlambatan waktu tempuh akibat medan gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika γ_GW ≠ γ_EM, perbedaan waktu tiba terukur memenuhi |Δt_GW − Δt_EM| ≥ |(γ_GW − γ_EM)/2| · Δt_Shapiro. Prosedur: substitusi Δt_Shapiro dan batas jeda 1,7 s untuk memperoleh batas atas |γ_GW − γ_EM|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tunda Shapiro orde ratusan hari (~10⁷ s) di Bima Sakti, ketiadaan selisih lebih dari beberapa detik membuktikan bahwa gelombang gravitasi dan foton jatuh di medan gravitasi dengan kelengkungan yang sama hingga ketelitian kurang dari sepersejuta! Latihan: sebutkan mengapa uji ini memerlukan pengukuran waktu rambat yang sangat jauh sekaligus konfirmasi simultan EM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas PPN di Tata Surya dari pelacakan wahana ruang angkasa.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan uji propagasi gelombang gravitasi pada Bab 16. <strong>Sumber:</strong> Abbott et al. (2017a, PRL 119, 161101).</p>
  </details>

  <details>
  <summary><h3>C. Pencarian Neutrino Energi Tinggi dan Multi-Utusan Non-EM</h3></summary>

  <p><strong>Catatan:</strong> Menelaah upaya deteksi neutrino dari merger biner padat menggunakan IceCube, ANTARES, dan Pierre Auger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tidak ditemukannya neutrino pada GW170817 tetap memberi batasan fisik bermakna bagi model jet off-axis.</p>
  <h4>Poin bahasan</h4>
  <p>Jendela pencarian ±500 detik sekitar merger; ketiadaan deteksi neutrino berenergi GeV–PeV pada GW170817 maupun merger BBH; keselarasan dengan sudut pandang off-axis θ_v ≈ 20°–30° yang menjauhkan berkas neutrino terkolimasi dari Bumi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluens neutrino (GeV·cm⁻²); jendela koinsidensi ±500 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas fluks neutrino dibandingkan terhadap energi isotropik ekuivalen GRB untuk membatasi fraksi energi jet yang dipindahkan ke proton/hadron terakselerasi. Prosedur: petakan peta langit GW terhadap posisi tiba jejak muon di IceCube.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski belum ada neutrino yang cocok secara tegas dengan merger BNS, batas atas pada GW170817 konsisten dengan skenario bahwa jet utamanya tidak mengarah tepat ke Bumi. Latihan: sebutkan satu keunggulan deteksi neutrino dibandingkan foton jika terjadi merger biner padat yang tersembunyi di balik debu galaksi sangat tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas deteksi neutrino dari supernova runtuh inti maupun inti galaksi aktif (AGN).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keluasan konsep astronomi multi-utusan menjelang era detektor generasi ketiga (Bab 17). <strong>Sumber:</strong> Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>D. Korespondensi Elektromagnetik Merger NSBH dan BBH</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi peluang astronomi multi-utusan dari dua kelas biner lain di luar BNS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat fisis munculnya kilonova pada merger NSBH serta mekanisme hipotesis sinyal EM pada BBH di piringan AGN.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat gangguan pasang surut (tidal disruption) bintang neutron di luar horizon lubang hitam pada NSBH (butuh spin lubang hitam prograde tinggi dan massa lubang hitam relatif rendah); hipotesis gesekan gas piringan akresi pada merger BBH di AGN.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_tidal: jari-jari gangguan pasang surut; R_ISCO: jari-jari orbit stabil terdalam lubang hitam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kilonova NSBH hanya mungkin terbentuk bila R_tidal melebihi R_ISCO; jika lubang hitam terlalu masif (lebih dari ~10 M☉) atau berputar lambat/retrograde, bintang neutron ditelan utuh tanpa ejekta (plunge gelap). Prosedur: hitung rasio R_tidal/R_ISCO dari massa, spin BH, dan kekompakan NS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagian besar kandidat NSBH yang terdeteksi hingga O3–O4 (seperti GW200105, GW200115, dan GW230518) tidak menghasilkan kilonova terang yang terdeteksi karena rasio massa atau jaraknya kurang menguntungkan. Latihan: jelaskan secara singkat mengapa menaikkan spin sejajar (prograde) lubang hitam memperbesar peluang terbentuknya kilonova pada sistem NSBH.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan magnetohidrodinamika piringan AGN penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan populasi NSBH dalam katalog GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi Jaringan Global, Kebijakan Data Terbuka, dan Etika Prioritas Pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan ekosistem komunikasi internasional yang memungkinkan ribuan astronom bekerja serentak pada satu transien singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan alur kerja peringatan terbuka LVK, koordinasi arsip GWOSC, serta manajemen prioritas waktu teleskop kelas dunia.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi dari pengamatan tertutup ber-MoU pada O1–O2 menuju peringatan publik waktu-nyata pada O3–O4; portal data terbuka GWOSC (Gravitational Wave Open Science Center); protokol Target-of-Opportunity (ToO) pada teleskop antariksa (HST, JWST, Chandra, Swift).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GWOSC: Gravitational Wave Open Science Center; ToO: Target-of-Opportunity; MoU: nota kesepahaman berbagi data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keputusan pengalihan waktu teleskop besar didasarkan pada ambang probabilitas klasifikasi sumber (p_BNS, p_NSBH, p_BBH), kedalaman jarak D_L, dan luas lokalisasi ΔΩ_90%. Prosedur: terima peringatan GCN → periksa P_astro dan HasRemnant → jalankan penjadwalan otomatis bila lolos ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model data terbuka LVK (mencakup rilis penuh O1 hingga O4a/O4b melalui GWOSC) memungkinkan peneliti independen di seluruh dunia memverifikasi temuan dan mencari sinyal halus baru. Latihan: sebutkan dua informasi terpenting yang wajib ada dalam peringatan publik untuk memudahkan tim teleskop optik memutuskan tindak lanjut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi lisensi perangkat lunak sumber terbuka secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pembahasan multi-utusan sebelum beralih ke aplikasi kosmologi (Bab 14). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293); LSC-Virgo-KAGRA (2026).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Sirine Standar (Standard Sirens), Konstanta Hubble, dan Kosmologi Gelombang Gravitasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana merger biner padat berfungsi sebagai pengukur jarak kosmik absolut yang sepenuhnya bebas dari tangga jarak elektromagnetik untuk menanggapi ketegangan konstanta Hubble (Hubble tension).</p>

  <details>
  <summary><h3>A. Konsep Sirine Standar dan Kemandirian dari Tangga Jarak Kosmik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keunggulan utama gelombang gravitasi dibandingkan supernova Tipe Ia dalam mengukur jarak luminositas D_L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan mengapa biner padat disebut sirine standar (mengukur amplitudo dan fase langsung dari relativitas umum) dan bukan lilin standar empiris.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran D_L langsung tanpa kalibrasi Cepheid maupun paralaks bintang; kebutuhan sumber informasi tambahan untuk pergeseran merah z; potensi menengahi selisih antara nilai H₀ alam semesta awal (Planck CMB) dan lokal (SHoES).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀: konstanta Hubble saat ini (km·s⁻¹·Mpc⁻¹); D_L: jarak luminositas (Mpc); z: pergeseran merah kosmologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada alam semesta lokal (z ≪ 1), hukum Hubble mengikuti v_H ≈ c·z ≈ H₀·D_L, dengan v_H adalah kecepatan resesi kosmologis setelah dikoreksi kecepatan khusus (peculiar velocity) galaksi inang. Prosedur: ukur D_L dari GW → peroleh z dari EM atau statistik katalog → inferensikan posterior H₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kemandirian total sirine standar dari debu antarbintang dan kalibrasi luminositas empiris menjadikannya salah satu jalur paling bersih untuk menguji ketegangan H₀ (~67,4 km/s/Mpc dari Planck vs ~73 km/s/Mpc dari SHoES). Latihan: sebutkan satu besaran fisis yang paling membatasi ketelitian pengukuran H₀ dari satu sirine standar tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas secara mendalam metode kalibrasi tangga jarak supernova Tipe Ia atau analisis CMB Planck.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan degenerasi jarak–inklinasi (Bab 9) langsung ke masalah kosmologi. <strong>Sumber:</strong> Abbott et al. (2017b, Nature 551, 85); Abac et al. (2025, GWTC-4.0 Cosmology).</p>
  </details>

  <details>
  <summary><h3>B. Sirine Terang (Bright Sirens): Pengukuran H₀ dari GW170817</h3></summary>

  <p><strong>Catatan:</strong> Membedah hasil historis penentuan pertama konstanta Hubble memakai GW170817 dan galaksi inang NGC 4993.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai H₀ = 70 (+12, −8) km·s⁻¹·Mpc⁻¹ serta peran koreksi kecepatan khusus NGC 4993 dan sudut pandang jet.</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan resesi NGC 4993 ~3017 ± 166 km/s setelah koreksi aliran lokal; penyempitan ketidakpastian ke H₀ ≈ 70,3 (+5,3, −5,0) km/s/Mpc ketika batasan sudut pandang jet VLBI dimasukkan; konsistensi dengan kedua sisi ketegangan H₀ pada tahap 1 peristiwa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>v_pec: kecepatan khusus lokal galaksi akibat tarikan gugus sekitar (km/s); v_H = v_obs − v_pec.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada satu peristiwa lokal di 40 Mpc, kesalahan kecepatan khusus ~150–200 km/s sudah menyumbang ~5–7% ketidakpastian pada H₀, selain degenerasi jarak–inklinasi. Prosedur: marginalisasi atas posterior (D_L, cos ι) GW dikombinasikan dengan distribusi kecepatan khusus galaksi inang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencapai presisi H₀ di bawah 2% sehingga dapat memutuskan ketegangan Planck vs SHoES secara tegas, diperlukan sekitar 50 sirine terang BNS yang teramati lengkap dengan counterpart EM. Latihan: bila galaksi inang berada pada 40 Mpc dengan v_obs = 3200 km/s dan kecepatan khususnya +400 km/s menjauh dari kita, hitung nilai H₀ hasil koreksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis revisi jangka panjang pasca-O4 terus memperketat batas namun masih didominasi statistik kecil sirine terang.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak nyata pengukuran sudut pandang afterglow (Bab 12) bagi kosmologi presisi. <strong>Sumber:</strong> Abbott et al. (2017b, Nature 551, 85); Galaxies Review (2025, 13(5), 112).</p>
  </details>

  <details>
  <summary><h3>C. Sirine Gelap (Dark Sirens) dan Metode Statistik Katalog Galaksi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana ratusan merger BBH tanpa cahaya elektromagnetik tetap dapat dipakai untuk mengukur H₀ secara statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan metode katalog galaksi (galaxy catalog method) untuk mengekstraksi pergeseran merah rata-rata dari volume lokalisasi BBH.</p>
  <h4>Poin bahasan</h4>
  <p>Penggabungan posterior 3D (RA, Dec, D_L) dari setiap BBH dengan distribusi z galaksi di dalam volume V_90%; penguatan sinyal statistik seiring bertambahnya jumlah peristiwa dalam GWTC-3 dan GWTC-4.0; koreksi ketidaklengkapan katalog galaksi pada jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dark siren: sumber GW tanpa counterpart EM langsung; p_cat(z): distribusi pergeseran merah berbobot galaksi di dalam volume kesalahan GW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap peristiwa gelap menghasilkan puncak probabilitas H₀ yang lemah dan multi-puncak; perkalian likelihood N peristiwa independen saling meniadakan puncak acak sehingga puncak H₀ sejati menguat sebanding dengan ~√N. Prosedur: terapkan koreksi kelengkapan katalog galaksi dan bobot prior massa populasi agar tidak muncul bias sistematis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi sirine gelap GWTC-3 (puluhan BBH) bersama GW170817 sudah mampu mempersempit ketidakpastian H₀ secara bermakna dibanding GW170817 sendirian, meski masih jauh dari presisi 1–2%. Latihan: jelaskan mengapa BBH dengan volume lokalisasi kecil (misalnya GW190814) menyumbang bobot informasi H₀ lebih besar dibanding peristiwa bervolume sangat lebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknis pembuatan katalog fotometrik galaksi langit dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan ukuran sampel dan struktur populasi GWTC-4.0 pada Bab 15. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>D. Sirine Spektral (Spectral Sirens) dari Fitur Distribusi Massa</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan metode pemecahan degenerasi massa–z murni dari bentuk distribusi massa populasi BBH tanpa katalog galaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana puncak atau tepi tajam massa kerangka sumber (seperti puncak ~35 M☉) berfungsi sebagai penggaris pergeseran merah kosmologis.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan fitur distribusi massa intrinsik m_src yang bergeser ke m_det = (1 + z)·m_src; asumsi utama apakah distribusi massa berevolusi terhadap pergeseran merah; penggabungan simultan estimasi H(z) dan parameter populasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spectral siren: metode kosmologi berbasis fitur spektrum massa sumber BBH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika distribusi massa memiliki tepi tajam atau puncak pada M_peak,src, maka puncak teramati di kelompok jarak D_L tertentu berada pada M_peak,det(D_L) = (1 + z(D_L))·M_peak,src, yang langsung memberi kurva D_L(z). Prosedur: cocokkan model populasi massa dan parameter kosmologi (H₀, Ω_m) secara serempak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Risiko bias utama sirine spektral terjadi bila massa tipikal bintang pembentuk lubang hitam ternyata ikut bergeser seiring usia alam semesta akibat perubahan metalisitas. Latihan: sebutkan satu keunggulan sirine spektral dibanding metode katalog galaksi pada jarak sangat jauh (z lebih dari 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Model evolusi metalisitas kosmik terperinci tidak dibahas di luar dampaknya pada ketidakpastian sistematis H₀.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung kurva populasi massa GWTC-4.0 (Bab 15) dengan kosmologi. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293).</p>
  </details>

  <details>
  <summary><h3>E. Uji Propagasi Gelombang Gravitasi Kosmologis dan Jarak d_L^GW</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana perbandingan jarak luminositas gelombang gravitasi terhadap jarak elektromagnetik menguji modifikasi gravitasi pada skala Hubble.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan parameter gesekan propagasi Ξ₀ dan membedakan jarak GW (d_L^GW) dari jarak EM (d_L^EM).</p>
  <h4>Poin bahasan</h4>
  <p>Dampak dimensi ekstra atau redaman amplitudo gravitasi pada skala kosmik; parametrisasi standar d_L^GW(z) / d_L^EM(z) = Ξ₀ + (1 − Ξ₀)/(1 + z)^n; batas GWTC-4.0 terhadap penyimpangan propagasi dari relativitas umum (Ξ₀ = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_L^GW: jarak luminositas yang diukur dari amplitudo gelombang gravitasi; Ξ₀: parameter rasio batas jarak kosmik (Ξ₀ = 1 dalam GR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada skala jarak besar, teori gravitasi termodifikasi tertentu menyebabkan gelombang gravitasi meluruh lebih cepat atau lebih lambat daripada 1/d_L^EM. Prosedur pengujian: batasi rasio Ξ₀ menggunakan gabungan sirine terang, sirine gelap, dan sirine spektral pada katalog GWTC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila Ξ₀ ternyata berbeda tegas dari 1 pada data generasi mendatang (ET/CE dan LISA), hal tersebut akan menjadi bukti kuat adanya fisika gravitasi baru di skala kosmologis (misalnya kebocoran ke dimensi ekstra atau efek energi gelap dinamis). Latihan: pada z = 0, berapa nilai rasio d_L^GW / d_L^EM menurut parametrisasi Ξ₀ di atas, dan mengapa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan perturbasi kosmologi skalar-tensor secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Beririsan erat dengan pengujian relativitas umum skala luas di Bab 16 dan proyeksi LISA di Bab 18. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0 Introduction, LIGO-P2400293); ESA (2024, LISA Factsheet).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Katalog Transien GWTC-1 hingga GWTC-4.0 dan Demografi Populasi Biner Padat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan lonjakan penemuan dari tiga peristiwa di O1 hingga ratusan transien di katalog GWTC-3 dan GWTC-4.0 (O4a), serta mengungkap struktur tersembunyi populasi BBH, BNS, dan NSBH.</p>

  <details>
  <summary><h3>A. Evolusi Katalog GWTC: Dari O1 ke O4 dan GWTC-4.0/5.0</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri pertumbuhan eksponensial jumlah deteksi seiring peningkatan sensitivitas detektor dari 2015 hingga 2026.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pencapaian utama katalog GWTC-1 (O1–O2), GWTC-2/2.1, GWTC-3 (O3), hingga GWTC-4.0 (O4a) dan pembaruan GWTC-5.0 (O4b).</p>
  <h4>Poin bahasan</h4>
  <p>Laju deteksi awal ~1 peristiwa/bulan (O1) → ~1 peristiwa/minggu (O3) → beberapa peristiwa/minggu (O4); rilis GWTC-4.0 (Agustus 2025, arXiv:2508.18082) yang mencakup data hingga akhir O4a serta pembaruan O4b pada GWTC-5.0 (Mei 2026); konsistensi protokol pembersihan dan seleksi kandidat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GWTC: Gravitational-Wave Transient Catalog; O1–O4: Observing Run 1 hingga 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peningkatan jangkauan sensitivitas r sebesar faktor α melipatgandakan volume pengamatan dan laju deteksi kasar sebesar α³. Prosedur pembandingan katalog: periksa selalu ambang seleksi (seperti P_astro ≥ 0,5 atau FAR) sebelum membandingkan jumlah total antar versi katalog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lonjakan sensitivitas dari O1 ke O4 memperluas cakrawala deteksi BBH bermassa menengah hingga beberapa gigaparsec, menggeser astronomi gelombang gravitasi dari studi kasus tunggal menjadi ilmu statistik populasi besar. Latihan: jika jangkauan BNS range ditingkatkan 2 kali lipat dengan waktu pengamatan sama, berapa faktor peningkatan perkiraan jumlah deteksi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci daftar ratusan nama peristiwa individu satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan empiris bagi pemodelan populasi (Subbab B–E) dan pengujian GR gabungan (Bab 16). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082); LSC-Virgo-KAGRA (2026).</p>
  </details>

  <details>
  <summary><h3>B. Struktur Distribusi Massa Lubang Hitam Biner</h3></summary>

  <p><strong>Catatan:</strong> Membedah fitur non-monotonik pada spektrum massa primer BBH yang mengungkap mekanisme evolusi bintang masif dan ketidakstabilan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali puncak utama pada ~10 M☉, puncak kedua pada ~35 M☉, serta menafsirkan asal-usul fitur tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Model Power Law + Peak sebagai representasi dasar populasi massa; tidak adanya tebing tajam absolut di atas ~65 M☉ (kehadiran peristiwa seperti GW190521); korelasi massa dengan rasio massa q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m₁: massa komponen primer kerangka sumber; PISN: Pair-Instability Supernova (celah massa ~50–120 M☉).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Distribusi diferensial p(m₁) dimodelkan melalui superposisi hukum pangkat m₁^(−α) dengan komponen Gaussian sekitar ~35 M☉ (fraksi kecil hingga sedang) ditambah penghalusan tepi bawah. Prosedur: gunakan inferensi hierarkis Bayesian untuk mengoreksi bias seleksi (BBH berat terlihat dari volume jauh lebih besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Puncak sekitar ~35 M☉ semula dikaitkan dengan tumpukan pra-celah supernova ketidakstabilan pasangan (pulsational PISN), namun populasi lanjutan O4 memungkinkan penelaahan lebih halus atas asal evolusi biner dan dinamika padat. Latihan: jelaskan mengapa tanpa koreksi bias seleksi, lubang hitam berat (~40 M☉) tampak jauh lebih umum daripada lubang hitam ringan (~10 M☉) dalam data mentah.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian fisika pembakaran oksigen inti pada simulasi evolusi bintang tunggal tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke fitur sirine spektral untuk kosmologi (Bab 14). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>C. Peristiwa Ekstrem: Celah Massa Bawah dan Atas (GW190814 & GW190521)</h3></summary>

  <p><strong>Catatan:</strong> Menelaah peristiwa outlier yang menantang batas tradisional lubang hitam bermassa bintang dan bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dilema astrofisika objek sekunder 2,5–2,67 M☉ pada GW190814 serta lubang hitam menengah hasil merger GW190521.</p>
  <h4>Poin bahasan</h4>
  <p>GW190814 (m₁ = 22,2–24,3 M☉, m₂ = 2,50–2,67 M☉, q ≈ 0,11) yang jatuh tepat di celah massa bawah antara bintang neutron terberat dan lubang hitam teringan; GW190521 yang menghasilkan lubang hitam bermassa menengah (~142 M☉); potensi merger hierarkis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lower mass gap: rentang ~2,5–5 M☉; IMBH: Intermediate-Mass Black Hole (~10²–10⁵ M☉).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi apakah suatu outlier merupakan lubang hitam ringan atau bintang neutron ekstrem bergantung pada perbandingan massanya terhadap batas atas EoS (~2,2–2,5 M☉ untuk bintang neutron tak berputar). Prosedur: periksa keberadaan jejak deformasi pasang surut dan kecocokan dengan populasi biner sejenis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Objek sekunder GW190814 bermassa sekitar 2,6 M☉ adalah bintang neutron terberat atau lubang hitam teringan yang pernah diamati secara tegas lewat gelombang gravitasi—menguji batas fisika EoS sekaligus model ledakan supernova. Latihan: mengapa sinyal pasang surut GW190814 tidak mampu membedakan apakah objek 2,6 M☉ tersebut adalah NS atau BH?</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian mendetail tentang pembentukan lubang hitam supermasif di atas 10⁶ M☉ masuk wilayah LISA (Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batas populasi massa GWTC-4.0 (Subbab B). <strong>Sumber:</strong> Abbott et al. (2020, ApJL 896, L44); Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>D. Distribusi Spin (χ_eff dan χ_p) sebagai Sidik Jari Kanal Pembentukan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan biner yang lahir dari pasangan bintang terisolasi terhadap biner yang terbentuk lewat tumbukan dinamis di gugus padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan distribusi χ_eff dan kecenderungan kemiringan sudut spin (spin tilt) sebagai uji pembeda kanal evolusi.</p>
  <h4>Poin bahasan</h4>
  <p>Prediksi kanal biner terisolasi (spin cenderung kecil hingga sejajar dengan orbit, χ_eff ≥ 0); prediksi kanal dinamis di gugus bola (orientasi spin isotropik, menghasilkan χ_eff simetris di sekitar nol termasuk nilai negatif tegas); temuan populasi χ_eff kecil positif tetapi memiliki ekor negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>χ_eff: spin efektif sejajar; χ_p: spin presesi efektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rasio fraksi populasi yang memiliki χ_eff kurang dari 0 membantu menentukan berapa persen BBH berasal dari interaksi dinamis banyak benda. Prosedur: fit model campuran (Gaussian + fraksi sejajar/isotropik) secara hierarkis terhadap seluruh posterior peristiwa katalog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keberadaan bukti peristiwa dengan χ_eff negatif signifikan menyiratkan bahwa tidak seluruh BBH terbentuk lewat evolusi biner terisolasi sederhana tanpa tendangan supernova kuat atau interaksi dinamis. Latihan: sebutkan satu cara lingkungan piringan gas AGN juga dapat menghasilkan merger BBH ber-spin besar dan terorientasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan dinamika N-body gugus bola secara numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis langsung antara parameter mikro (Bab 9) dan astrofisika makro. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>E. Evolusi Laju Merger terhadap Pergeseran Merah R(z)</h3></summary>

  <p><strong>Catatan:</strong> Mengukur apakah laju penggabungan biner padat mengikuti sejarah laju pembentukan bintang (SFR) alam semesta dengan waktu tunda tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan parametrisasi hukum pangkat R(z) = R₀·(1 + z)^κ dan memaknai nilai κ terhadap waktu tunda pembentukan biner.</p>
  <h4>Poin bahasan</h4>
  <p>Keterkaitan antara sejarah pembentukan bintang (SFR, memuncak sekitar z ≈ 2) dan distribusi waktu tunda t_delay; pengukuran konsisten bahwa laju BBH lokal meningkat seiring bertambahnya z (κ positif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R₀: laju merger lokal pada z = 0 (Gpc⁻³·yr⁻¹); κ: eksponen evolusi laju pergeseran merah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada z ≤ 1, laju merger dimodelkan R(z) = R₀·(1 + z)^κ. Jika biner bergabung segera setelah bintang lahir di lingkungan normal, κ mendekati lereng SFR (κ ≈ 2,7). Prosedur: bandingkan nilai terukur κ dan ketidakpastiannya terhadap kurva SFR terkoreksi metalisitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan kenaikan laju merger BBH menuju z ≈ 1 menunjukkan konsistensi kuat dengan asal astrofisika bintang dibandingkan distribusi konstan terhadap waktu kosmik. Latihan: sebutkan satu alasan mengapa pengamatan ET/CE hingga z ≈ 10 mampu memisahkan kanal BBH bintang Populasi III dari lubang hitam primordial.</p>
  <h4>Batas Cakupan</h4>
  <p>Diskusi detail mengenai latar belakang stokastik yang terintegrasi dari R(z) hanya disinggung sebagai penghubung ke Bab 4 dan 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan populasi katalog LVK dengan potensi survei kedalaman tinggi ET/CE (Bab 17). <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082).</p>
  </details>

  <details>
  <summary><h3>F. Populasi BNS dan NSBH: Kelangkaan Deteksi dan Pelajaran Astrofisika</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan rendahnya jumlah deteksi BNS dan NSBH terhadap dominasi BBH dalam katalog LVK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa BBH jauh mendominasi jumlah deteksi katalog walau laju volumetrik lokal BNS mungkin lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan volume pengamatan terhadap massa chirp (V ∝ M_c^(5/2)); perbandingan laju volumetrik R_BNS (orde ratusan Gpc⁻³·yr⁻¹) vs R_BBH (orde puluhan Gpc⁻³·yr⁻¹); perkembangan kandidat NSBH penting termasuk GW230518 pada O4a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_det ∝ M_c^(5/2) (pada pita optimal inspiral kasar); R_obs = R_vol · V_det.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio jumlah deteksi kasar antara BBH 30+30 M☉ dan BNS 1,4+1,4 M☉ sebanding dengan (26/1,2)^(5/2) ≈ 2200 kali lipat untuk laju volumetrik setara! Prosedur: gunakan sensitivitas efektif ruang-waktu VT untuk mengubah hitungan deteksi mentah menjadi laju astrofisika sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inilah alasan meski laju penggabungan BNS per volume ruang lebih tinggi daripada BBH, katalog LVK tetap didominasi oleh lebih dari seratus BBH dibandingkan segelintir BNS dan NSBH. Latihan: hitung rasio kasar jangkauan volume V_det antara sistem bermassa chirp 10 M☉ dan 1,2 M☉ memakai hukum M_c^(5/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi potensi sinyal kilonova masa depan dari BNS/NSBH sudah tercakup pada Bab 12 dan 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar statistik sebelum beralih ke pengujian presisi relativitas umum pada Bab 16. <strong>Sumber:</strong> Abac et al. (2025, GWTC-4.0, arXiv:2508.18082); Abac et al. (2026, arXiv:2603.19019).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Uji Empiris Relativitas Umum dalam Rezim Kuat dari Data Merger Biner</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana gabungan data biner padat dalam GWTC-3 hingga GWTC-4.0 menguji kebenaran relativitas umum Einstein di lingkungan paling ekstrem di alam semesta.</p>

  <details>
  <summary><h3>A. Uji Residual dan Uji Konsistensi Inspiral–Merger–Ringdown (IMR)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pengujian tak bermodel terhadap sisa sinyal setelah templat GR terbaik dikurangkan, serta kesesuaian massa/spin awal vs akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan cara kerja uji residual dan uji konsistensi IMR serta arti nilai (ΔM_f/M_f, Δa_f/a_f) = (0, 0).</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan bentuk gelombang GR terbaik dari data untuk memeriksa apakah residual konsisten murni dengan derau Gaussian detektor; pemisahan pita frekuensi rendah (inspiral) dan tinggi (merger–ringdown) untuk memprediksi (M_f, a_f) secara independen; konfirmasi hasil GWTC-4.0 yang konsisten penuh dengan GR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔM_f/M_f dan Δa_f/a_f: deviasi fraksional antara prediksi inspiral dan pengukuran merger–ringdown.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji IMR memeriksa apakah titik (0, 0) berada di dalam kontur kredibel 90% distribusi gabungan (ΔM_f/M_f, Δa_f/a_f). Prosedur: tentukan frekuensi batas potong f_c ≈ f_ISCO → lakukan dua inferensi parameter terpisah → petakan hasil inspiral lewat rumus NR ke (M_f, a_f) → bandingkan langsung dengan nilai ringdown.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada seluruh kumpulan peristiwa ber-SNR memadai hingga GWTC-4.0 (syarat FAR ≤ 10⁻³ yr⁻¹ dan minimal dua detektor), tidak ditemukan deviasi signifikan dari titik (0, 0) relativitas umum. Latihan: sebutkan satu jenis modifikasi fisika (seperti emisi energi ekstra ke bidang skalar) yang dapat membuat ΔM_f/M_f menyimpang dari nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam persamaan perturbasi teori gravitasi alternatif (milik kajian teoritis lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemisahan fase IMR (Bab 3) dengan hasil katalog GWTC-4.0 (Bab 15). <strong>Sumber:</strong> Abac et al. (2026, GWTC-4.0 Tests of GR I, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>B. Uji Terparametrisasi Koefisien Post-Newtonian (TIGER/FTI)</h3></summary>

  <p><strong>Catatan:</strong> Mengukur potensi penyimpangan fraksional δφ_i pada tiap orde PN dari fase inspiral gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan peristiwa bermassa rendah (seperti GW170817 dan NSBH GW230518) dalam mengunci parameter deviasi orde −1PN (radiasi dipol).</p>
  <h4>Poin bahasan</h4>
  <p>Penyisipan parameter deviasi bebas δφ_i ke dalam koefisien fase PN (k = −2 untuk −1PN hingga k = 7 untuk 3,5PN); pembatasan ketat emisi dipol skalar-tensor (−1PN); hasil mencolok GW230518_125908 pada data O4a yang sendirian hampir menyamai batasan gabungan GWTC-4.0 untuk −1PN.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>δφ_k: deviasi relatif pada koefisien fase PN ke-k (δφ_k = 0 dalam GR); −1PN: suku radiasi dipol gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap koefisien fase dimodifikasi menjadi ψ_k → ψ_k · (1 + δφ_k), kecuali orde −1PN (yang nol dalam GR) yang diberi koefisien aditif langsung. Prosedur: jalankan inferensi satu parameter deviasi sekaligus (varying one at a time) lalu gabungkan likelihood seluruh peristiwa ber-SNR tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada analisis GWTC-4.0 (2026), kandidat NSBH GW230518_125908 memberi pembatasan luar biasa pada koefisien −1PN dan sejumlah orde PN tinggi karena sinyalnya panjang dan bermassa relatif kecil. Latihan: mengapa sinyal BBH berat berdurasi 0,2 detik kurang peka menguji koefisien −1PN dibandingkan BNS atau NSBH berdurasi puluhan detik?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan spesifik dari δφ_k menuju parameter konstan kopling Einstein–dilaton–Gauss–Bonnet tidak dijabarkan detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung formulasi fase domain frekuensi Bab 8. <strong>Sumber:</strong> Abac et al. (2026, GWTC-4.0 Tests of GR I, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>C. Uji Modifikasi Dispersi dan Batas Atas Massa Graviton</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa apakah gelombang gravitasi berfrekuensi berbeda merambat pada kecepatan sama selama ratusan juta hingga miliaran tahun perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan dispersi E² = p²c² + m_g²c⁴ dan bagaimana ketiadaan pelebaran pulsa chirp membatasi massa graviton.</p>
  <h4>Poin bahasan</h4>
  <p>Dispersi gelombang akibat massa graviton m_g ≠ 0 atau pelanggaran invariansi Lorentz; pergeseran fasa propagasi yang tumbuh sebanding jarak D_L; batas atas massa graviton terketat orde 10⁻²³ eV/c² dari gabungan GWTC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_g: massa istirahat graviton (eV/c²); λ_g = h/(m_g·c): panjang gelombang Compton graviton (m); A_α: parameter amplitudo dispersi terparametrisasi (satuan eV^(2−α)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan grup graviton bermassa mengikuti v_g/c ≈ 1 − (m_g·c²/(2·E))², sehingga frekuensi rendah merambat sedikit lebih lambat dan memicu perubahan fase proporsional terhadap D_L/(λ_g²·f). Prosedur: batasi parameter dispersi A_α pada setiap peristiwa lalu gabungkan dalam katalog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batas atas panjang gelombang Compton graviton λ_g dari jaringan LVK kini melampaui orde 10¹⁶ m (sekitar beberapa tahun cahaya)—jauh lebih ketat dibandingkan batas statis Tata Surya. Latihan: jelaskan secara kualitatif mengapa sinyal BBH berjarak beberapa gigaparsec jauh lebih peka membatasi massa graviton dibanding peristiwa lokal dekat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas kecepatan v_GW = c terhadap foton sudah dibahas terpisah pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji propagasi kosmologis (Bab 14). <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abac et al. (2026, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>D. Uji Polarisasi Non-Tensorial dan Eksistensi Mode Skalar/Vektor</h3></summary>

  <p><strong>Catatan:</strong> Menguji apakah gelombang gravitasi yang teramati hanya memuat dua polarisasi tensor GR (h_+, h_×) atau menyertakan polarisasi tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat polarisasi ekstra dalam teori metrik umum (2 vektor, 2 skalar) serta peran jaringan ≥ 3 detektor dalam membedakannya.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi enam polarisasi gelombang gravitasi teori metrik (tensor +, ×; vektor x, y; skalar bernapas b dan longitudinal l); kebutuhan minimal tiga detektor (idealnya 4–5 detektor) untuk memisahkan respons polarisasi; hasil faktor Bayes POL GWTC-4.0 yang terus memperkuat dukungan bagi mode tensor murni.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BF_T/V dan BF_T/S: faktor Bayes membandingkan hipotesis polarisasi tensor murni terhadap vektor atau skalar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengujian membandingkan log₁₀ Bayes factor antara sinyal berbasis pola antena tensor murni F_+, F_× terhadap pola antena vektor/skalar. Prosedur: manfaatkan deteksi koinsiden multi-detektor (LIGO–Virgo–KAGRA) agar titik nol respons antena tidak saling tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembaruan dari GWTC-3.0 ke GWTC-4.0 menunjukkan peningkatan konsisten dukungan statistik (perbedaan log₁₀ Bayes factor) bagi hipotesis polarisasi tensor murni relativitas umum. Latihan: mengapa dua detektor yang sejajar hampir tidak mungkin menguji eksistensi polarisasi skalar bernapas?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan dekomposisi komponen Riemann E(2) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan geometri antena jaringan LVK (Bab 5) untuk pengujian fisika fundamental. <strong>Sumber:</strong> Abac et al. (2026, GWTC-4.0 Tests of GR I, arXiv:2603.19019).</p>
  </details>

  <details>
  <summary><h3>E. Spektroskopi Lubang Hitam, Uji No-Hair, dan Gema Pasca-Merger</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa apakah lubang hitam sisa merger benar-benar mematuhi metrik Kerr klasik tanpa struktur kuantum pemantul di permukaan horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep uji no-hair memakai mode fundamental + overtone/harmonik QNM serta pencarian gema (echoes) pasca-merger.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran independen frekuensi dan waktu redaman dua mode QNM berbeda (misalnya (2,2,0) dan overtone (2,2,1) atau (3,3,0)) dengan pyRing; pencarian gema terpantul lambat sebagai indikasi benda kompak eksotis; hasil GWTC-4.0 yang belum menemukan bukti gema atau pelanggaran no-hair.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>QNM: Quasi-Normal Mode; ECO: Exotic Compact Object; pyRing: kerangka analisis ringdown domain waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk objek Kerr murni, pasangan (f_{220}, τ_{220}) menentukan secara unik seluruh (M_f, a_f), sehingga pengukuran mode kedua f_{lmn} tidak lagi bebas dan wajib cocok tepat dengan prediksi GR. Prosedur: potong data mulai puncak merger → cocokkan deret sinusoidal teredam di domain waktu (menghindari kebocoran FFT inspiral).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keterbatasan SNR pada detektor generasi kedua masih membatasi ketepatan spektroskopi multi-mode; pada observatorium generasi ketiga (ET dan CE), satu peristiwa ringdown kuat dapat mencapai SNR di atas 100 dan menguji teorema no-hair hingga presisi sub-persen. Latihan: mengapa analisis ringdown lebih baik dilakukan di domain waktu dibanding transformasi Fourier biasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model gravitasi kuantum pembentuk firewall atau gravastar secara spekulatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani batas pengujian LVK saat ini menuju terobosan ET dan CE (Bab 17). <strong>Sumber:</strong> Abac et al. (2026, GWTC-4.0 Tests of GR I, arXiv:2603.19019); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Observatorium Generasi Berikutnya di Darat: Einstein Telescope dan Cosmic Explorer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah rancangan, lompatan sensitivitas, dan agenda ilmiah detektor gelombang gravitasi darat generasi ketiga (3G) yang menargetkan ratusan ribu merger biner padat per tahun.</p>

  <details>
  <summary><h3>A. Einstein Telescope (ET): Bawah Tanah, Kriogenik, dan Desain Xylophone</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan konsep observatorium Eropa ET untuk menembus dinding derau frekuensi rendah hingga 2–3 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua konfigurasi kandidat ET (segitiga 10 km vs dua detektor bentuk-L 15 km) dan menjelaskan peran strategi xylophone.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangunan bawah tanah sedalam 250–300 m (kandidat situs Sardinia Italia dan Terziet Euregio Meuse–Rhine) guna meredam derau seismik dan Newtonian; peningkatan sensitivitas hingga faktor ~8 di seluruh pita LVK; konfigurasi xylophone yang memisahkan interferometer frekuensi rendah (2–40 Hz, kriogenik) dan tinggi (di atas 40 Hz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ET: Einstein Telescope; 2L: dua detektor bentuk-L 15 km terpisah jauh; xylophone: pasangan interferometer teroptimasi pita terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perluasan pita bawah dari ~20 Hz ke 2–3 Hz meningkatkan jumlah siklus BNS dalam pita lebih dari puluhan kali lipat dan memperpanjang waktu peringatan dini hingga berjam-jam. Prosedur evaluasi situs: ukur kepadatan spektral derau seismik bawah tanah sepanjang tahun untuk memilih lokasi paling tenang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baik konfigurasi segitiga 10 km (tiga pasang interferometer bersudut 60°) maupun konfigurasi dua-L 15 km memiliki capaian ilmiah utama yang sebanding menurut studi perbandingan 2023–2025. Latihan: sebutkan dua keuntungan utama mengoperasikan detektor pita rendah ET secara kriogenik terpisah dari detektor pita tinggi berdaya laser besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis geologi rekayasa terowongan situs kandidat secara mendetail.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan secara langsung mitigasi derau termal dan Newtonian yang diperkenalkan pada Bab 6. <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>B. Cosmic Explorer (CE): Lengan 40 km dan 20 km di Permukaan</h3></summary>

  <p><strong>Catatan:</strong> Membedah rancangan unggulan Amerika Serikat yang mengandalkan perpanjangan masif panjang lengan untuk melipatgandakan sensitivitas regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan alasan kombinasi satu fasilitas lengan 40 km dan satu fasilitas lengan 20 km ter-tune pada pita 2–4 kHz.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang lengan 40 km (10 kali panjang LIGO!) berbasis teknologi laser 1064 nm suhu ruang; fasilitas pendamping 20 km yang dioptimalkan untuk pita frekuensi tinggi 2–4 kHz tempat respons optik lengan 40 km menurun akibat waktu tempuh cahaya; peningkatan sensitivitas orde ~10 kali dibanding Advanced LIGO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CE: Cosmic Explorer; FSR: Free Spectral Range = c/(2L) (~3,75 kHz untuk L = 40 km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena sinyal regangan ΔL = h·L sebanding dengan panjang lengan sementara sebagian derau perpindahan cermin bersifat independen dari L, perpanjangan lengan dari 4 km ke 40 km menaikkan sensitivitas regangan kasar hingga ~10 kali lipat selama FSR tidak memotong pita target. Prosedur: padukan CE-40 km (jangkauan kosmologis) dengan CE-20 km ter-tune (peningkatan SNR ~30% pada pita pasca-merger BNS 2–4 kHz).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu bolak-balik cahaya di lengan 40 km adalah 2L/c ≈ 0,267 ms, sehingga pada frekuensi di atas 2–3 kHz terjadi pelemahan respons optik yang menjelaskan alasan teknis perlunya mitra lengan 20 km. Latihan: hitung nilai Free Spectral Range c/(2L) untuk lengan 40 km dan lengan 20 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas biaya anggaran konstruksi maupun tata ruang lahan pembebasan situs AS.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi solusi masalah pengamatan pasca-merger BNS dari GW170817 (Bab 11). <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>C. Jangkauan Kosmologis Jaringan ET + CE dan Populasi BBH Awal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kemampuan observatorium 3G mengamati hampir seluruh merger BBH bermassa bintang di alam semesta teramati hingga pergeseran merah z ≈ 20–100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tingkat deteksi dan jangkauan z antara jaringan LVK saat ini dan jaringan global ET + CE.</p>
  <h4>Poin bahasan</h4>
  <p>Ratusan ribu deteksi BBH dan BNS per tahun; pengamatan BNS melampaui puncak pembentukan bintang (z ≈ 2–3); penemuan lubang hitam bermassa menengah (IMBH) di pita rendah 2–10 Hz; pemisahan BBH dari bintang Populasi III vs lubang hitam primordial pada z lebih dari 20.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>z_horizon: pergeseran merah maksimum tempat sumber mencapai ambang SNR = 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peningkatan sensitivitas 10× memotong jarak kebisingan sehingga sinyal SNR ≈ 10 pada LVK akan melompat menjadi SNR ≈ 100 pada ET/CE di jarak yang sama. Prosedur seleksi sains: pilah katalog 3G menjadi sub-sampel ber-SNR ekstrem (untuk uji GR presisi) dan sampel masif ber-z tinggi (untuk kosmologi dan evolusi bintang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu deteksi BBH ber-SNR 500 pada era ET/CE akan memberikan akurasi parameter intrinsik dan uji teorema no-hair melampaui gabungan seluruh peristiwa GWTC-4.0! Latihan: sebutkan satu tantangan komputasi analisis data yang muncul ketika sinyal BNS bertahan hingga berjam-jam dan saling tumpang tindih (overlapping signals) dalam satu aliran data.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis detail pemisahan sinyal tumpang tindih (global fit) dibahas dalam konteks LISA di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi riset sejarah alam semesta dini tanpa terhalang kabut optik. <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>D. Peringatan Dini Berjam-jam dan Lokalisasi Langit Berbantuan Rotasi Bumi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan unik sinyal BNS yang berada di pita frekuensi 2–10 Hz selama hingga ~20 jam pada ET/CE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan bagaimana perputaran Bumi selama sinyal berlangsung memungkinkan satu observatorium ET memetakan posisi langit BNS secara akurat sebelum merger.</p>
  <h4>Poin bahasan</h4>
  <p>Durasi BNS mencapai ~20 jam di atas 2 Hz; modulasi fase Doppler dan perubahan pola antena F_+, F_× oleh rotasi Bumi berperan layaknya sintesis apertur; pengiriman peringatan dini beberapa menit hingga jam sebelum merger.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi Doppler Δf/f ≈ v_Earth·cos θ / c (dengan kecepatan rotasi ekuator ~465 m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan orientasi normal lengan detektor akibat rotasi Bumi 360° per 24 jam mengubah amplitudo terukur secara periodik selama BNS menginspirasi, sehingga bahkan satu situs segitiga ET sanggup memutus degenerasi posisi langit. Prosedur: perbarui peta langit secara bertahap seiring waktu tinggal sinyal bertambah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peringatan dini berjam-jam memungkinkan teleskop radio, optik, dan sinar-X diarahkan ke koordinat akurat sebelum kedua bintang neutron bertabrakan, memotret momen kelahiran kilonova dan GRB dari detik nol! Latihan: hitung perbandingan waktu tinggal sinyal BNS antara f_min = 20 Hz dan f_min = 2 Hz memakai skala τ ∝ f^(−8/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur telekomunikasi peringatan global.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerus langsung teknologi peringatan dini O4 pada Bab 10. <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>E. Tantangan Pemodelan Bentuk Gelombang dan Komputasi Era 3G</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi hambatan terbesar yang harus ditaklukkan fisikawan teori dan komputasi sebelum ET dan CE beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa galat sistematis templat saat ini tidak lagi memadai untuk sinyal ber-SNR ratusan hingga ribuan.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan penurunan mismatch model bentuk gelombang lebih dari satu orde magnitudo dibanding batas sekarang; keharusan memasukkan eksentrisitas, presesi penuh, dan mode harmonik lebih tinggi; beban komputasi inferensi untuk ratusan ribu peristiwa per tahun (solusi berbasis AI/machine learning).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indistinguishability criterion: kondisi ketika mismatch ε kurang dari 1/(2·SNR²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agar bias sistematis pemodelan tetap lebih kecil daripada galat statistik, diperlukan mismatch ε ≤ 1/(2·ρ²). Untuk ρ = 10 pada LVK cukup ε ≤ 5×10⁻³, tetapi untuk ρ = 300 pada ET/CE dituntut ε ≤ 5,5×10⁻⁶! Prosedur kesiapan: tingkatkan akurasi katalog simulasi NR dan akselerasi inferensi berbasis normalizing flows.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persyaratan akurasi ε ≤ 10⁻⁵ menjadikan pengembangan model gelombang generasi baru salah satu tantangan paling mendesak bagi komunitas relativitas numerik. Latihan: hitung batas mismatch maksimum yang diizinkan untuk sebuah peristiwa BBH ber-SNR 100 agar tidak mengalami bias sistematis berarti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan perbandingan pustaka machine learning tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan evolusi metode pemodelan (Bab 8) dan Bayesian (Bab 9) di era instrumen mendatang. <strong>Sumber:</strong> Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Detektor Antariksa LISA, Astronomi Multi-Pita, dan Sintesis Masa Depan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengulas misi unggulan antariksa LISA (diadopsi resmi ESA pada 25 Januari 2024 dengan rencana peluncuran ~2035), sinerginya dengan detektor darat melalui astronomi multi-pita, serta peta pertanyaan terbuka masa depan.</p>

  <details>
  <summary><h3>A. Arsitektur Misi LISA: Konstelasi Segitiga 2,5 Juta km</h3></summary>

  <p><strong>Catatan:</strong> Memaparkan spesifikasi misi ruang angkasa detektor gelombang gravitasi pertama yang dipimpin ESA bersama NASA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan struktur orbit, panjang lengan 2,5 juta km, pita frekuensi 0,1 mHz–0,1 Hz, dan status adopsi misi LISA.</p>
  <h4>Poin bahasan</h4>
  <p>Adopsi resmi ESA pada 25 Januari 2024 sebagai misi kelas besar L3 Cosmic Vision dengan target peluncuran ~2035; formasi tiga wahana antariksa dalam orbit heliosentris mengekor Bumi (~50 juta km); tidak memakai rongga Fabry–Pérot sehingga bergantung pada lengan amat panjang dan teknik Time-Delay Interferometry (TDI); keberhasilan perintis LISA Pathfinder (2015–2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LISA: Laser Interferometer Space Antenna; TDI: Time-Delay Interferometry; LISA Pathfinder: demonstrator teknologi jatuh bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena panjang lengan L = 2,5×10⁶ km berfluktuasi akibat dinamika gravitasi orbital, perbedaan lintasan optik tidak batal secara otomatis dan harus dihapus secara perangkat lunak lewat TDI. Prosedur: kombinasi tunda waktu sinyal fase antar enam tautan laser guna membatalkan derau frekuensi laser sebesar lebih dari delapan orde magnitudo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dari LIGO yang tidak dapat mengamati di bawah ~10 Hz akibat derau seismik Bumi, LISA terbebas total dari gangguan tanah dan menargetkan gelombang milihertz dari skala tata surya hingga lubang hitam supermasif. Latihan: hitung waktu tempuh cahaya satu arah melintasi satu lengan LISA sepanjang 2,5 juta km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam desain mekanik teleskop keramik-kaca berlapis emas ataupun sistem propulsi mikronewton.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab batas frekuensi bawah detektor darat yang diulas pada Bab 1 dan Bab 6. <strong>Sumber:</strong> ESA (2024, LISA Factsheet).</p>
  </details>

  <details>
  <summary><h3>B. Sumber Utama LISA: Merger SMBBH, EMRI, dan Biner Galaksi</h3></summary>

  <p><strong>Catatan:</strong> Membedah kekayaan sumber gelombang gravitasi pita milihertz yang sama sekali baru dibandingkan pita LVK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik sinyal dari SMBBH, EMRI, dan jutaan biner katai putih di Bima Sakti.</p>
  <h4>Poin bahasan</h4>
  <p>Merger lubang hitam bermassa supermasif (SMBBH, 10⁴–10⁷ M☉) yang terlihat hingga z ≈ 20 dengan SNR ribuan; Extreme Mass Ratio Inspirals (EMRI) ketika benda padat kecil mengorbit lubang hitam supermasif selama ratusan ribu siklus; jutaan biner katai putih Galaksi (seperti ZTF J1539+5027 berperiode 6,91 menit) yang berperan sebagai sumber verifikasi sekaligus derau kebingungan (confusion foreground).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SMBBH: Supermassive Binary Black Hole; EMRI: Extreme Mass Ratio Inspiral (q ≈ 10⁻⁵–10⁻⁴).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada z ≈ 2, LISA diproyeksikan mampu melokalisasi merger SMBBH dalam area ~100 deg² setidaknya 24 jam sebelum merger terjadi, membuka sinergi luar biasa dengan teleskop sinar-X NewAthena (rencana peluncuran ~2037). Prosedur: kenali derau latar belakang dari biner katai putih tak terpisahkan dan kurangkan ribuan sumber terang lewat analisis Global Fit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biner katai putih ZTF J1539+5027 memancarkan gelombang kontinu pada frekuensi ~4,82 mHz sehingga berfungsi sebagai sinyal verifikasi (verification binary) yang memastikan instrumen LISA terkalibrasi sejak hari pertama operasi. Latihan: hitung mengapa pengamatan ratusan ribu siklus EMRI memungkinkan pemetaan struktur geometri ruang-waktu lubang hitam Kerr dengan akurasi luar biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan laju penangkapan dinamika inti galaksi untuk EMRI secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas taksonomi biner padat bermassa bintang (Bab 1 dan 15) ke skala massa supermasif. <strong>Sumber:</strong> ESA (2024, LISA Factsheet).</p>
  </details>

  <details>
  <summary><h3>C. Astronomi Multi-Pita (Multi-Band): LISA Menuju LIGO/ET/CE</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep melacak satu sistem BBH berat (seperti GW150914) selama bertahun-tahun di LISA sebelum menyala singkat di detektor darat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerangkan alur pengamatan multi-pita dan manfaatnya bagi prediksi waktu merger serta pemisahan parameter presisi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Inspirasi dini BBH ~30+30 M☉ di pita 10–100 mHz yang dipantau LISA berbulan-bulan hingga bertahun-tahun; perkiraan waktu merger akurat dalam hitungan detik dan posisi langit ~1 deg²; transisi menuju merger di pita LIGO/ET/CE; peluang penangkapan potensi counterpart EM tanpa pencarian buta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-band GW astronomy: pengamatan berurutan satu sumber yang sama pada dua pita frekuensi berbeda oleh observatorium berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu tinggal sinyal GW150914 di pita f ≈ 0,016 Hz adalah sekitar beberapa tahun sebelum melintas di atas 10 Hz dan bergabung dalam kurang dari satu detik di detektor darat. Prosedur kolaborasi: keluarkan katalog prediksi dari LISA (t_c, RA, Dec, M_c, e) → jadwalkan pemantauan detektor darat dan teleskop EM tepat pada saat merger.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misi LISA juga dapat mendeteksi eksentrisitas sisa yang masih besar pada pita milihertz—memberikan jawaban definitif apakah suatu BBH seperti GW150914 lahir di lingkungan dinamis gugus padat atau sebagai biner terisolasi. Latihan: sebutkan dua parameter biner yang presisinya meningkat drastis ketika data inspiral LISA digabung dengan data merger–ringdown ET/CE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario misi jembatan desihertz (seperti DECIGO/BBO) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pembahasan LVK (Bab 4–5), ET/CE (Bab 17), dan LISA dalam satu kerangka terpadu. <strong>Sumber:</strong> ESA (2024, LISA Factsheet).</p>
  </details>

  <details>
  <summary><h3>D. Kosmologi LISA, Transisi Fase Awal, dan Sinergi NewAthena</h3></summary>

  <p><strong>Catatan:</strong> Menilai potensi LISA dalam menguji konstanta Hubble, sejarah pembentukan kuasar awal, serta latar belakang stokastik alam semesta purba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan target akurasi H₀ (~2% selama 4 tahun misi) dan jenis latar belakang stokastik purba yang dapat dijangkau LISA.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran H₀ dari SMBBH dan EMRI dengan kesalahan ~2% dalam misi nominal 4 tahun; kolaborasi erat dengan teleskop sinar-X ESA NewAthena (~2037) untuk mengamati piringan akresi dan kuasar sesudah merger; pencarian gelombang stokastik dari transisi fase orde pertama elektrolemah (skala TeV), inflasi, dan dawai kosmik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NewAthena: misi teleskop sinar-X generasi berikutnya ESA; SGWB: Stochastic Gravitational-Wave Background.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengamatan serempak gelombang gravitasi oleh LISA dan kilatan sinar-X/optik oleh NewAthena pada z ≈ 2–6 memberi pasangan sirine terang baru yang menguji hukum ekspansi kosmik dan parameter Ξ₀ pada jarak jauh. Prosedur: susun jendela peringatan dini pra-merger dari LISA → arahkan teleskop sinar-X segera pada saat puncak emisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selain sumber biner, pita milihertz bertepatan dengan skala energi elektrolemah saat alam semesta berusia pikodetik, sehingga LISA mampu mencari jejak transisi fase yang tidak terjangkau oleh percepat partikel darat. Latihan: sebutkan mengapa latar belakang biner katai putih Galaksi menjadi tantangan yang harus dipisahkan sebelum mencari sinyal stokastik purba di LISA.</p>
  <h4>Batas Cakupan</h4>
  <p>Latar belakang stokastik nanohertz yang dipantau PTA tetap berada di luar cakupan buku (milik Buku 43).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup busur pembahasan kosmologi yang dibuka pada Bab 14. <strong>Sumber:</strong> ESA (2024, LISA Factsheet).</p>
  </details>

  <details>
  <summary><h3>E. Analisis Global Fit untuk Sinyal Tumpang Tindih</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan revolusi metodologi analisis data karena LISA mendengarkan puluhan ribu hingga jutaan sumber secara serentak tanpa pernah hening.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan analisis peristiwa terpisah ala LVK dibanding pendekatan Global Fit Bayesian serentak pada LISA.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan segmen derau murni bebas sinyal di LISA; interferensi silang antara jutaan biner katai putih, puluhan SMBBH, dan EMRI; kebutuhan algoritma MCMC trans-dimensi (reversible-jump MCMC) untuk menentukan jumlah sumber sekaligus seluruh parameternya secara serempak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Global Fit: inferensi Bayesian simultan atas populasi sinyal, jumlah sumber, dan karakter derau instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih menghitung L(d|θ_i) untuk satu sumber tunggal, Global Fit mengevaluasi L(d | Σ_k h_k(θ_k), S_n(φ)) secara iteratif hingga residu memenuhi batas derau instrumen. Prosedur: lakukan subtraksi bertahap sumber paling terang terlebih dulu (iterative peeling) sambil memutakhirkan parameter seluruh komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengalaman mengelola tumpang tindih sinyal dan non-stasioneritas derau di LISA sekaligus menyiapkan komunitas untuk menghadapi fenomena serupa saat ET dan CE mendeteksi ratusan ribu merger per tahun. Latihan: sebutkan risiko utama bila seorang analis gagal memodelkan salah satu SMBBH terang saat mencoba mengekstraksi sinyal EMRI yang lebih lemah di waktu yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan implementasi perangkat lunak prototipe LISA Data Challenges secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metodologi inferensi Bayesian Bab 9 ke era masa depan. <strong>Sumber:</strong> ESA (2024, LISA Factsheet); Branchesi et al. (2025, arXiv:2505.11033).</p>
  </details>

  <details>
  <summary><h3>F. Sintesis Pengetahuan dan Pertanyaan Terbuka Gelombang Gravitasi Biner Padat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum capaian satu dekade pertama astronomi gelombang gravitasi dan menyusun peta pertanyaan besar bagi dekade mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyintesis keterkaitan antara teori inspiral–merger–ringdown, deteksi LVK, multi-utusan GW170817, kosmologi, serta pertanyaan riset yang masih terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Rangkuman capaian: konfirmasi BBH, BNS, NSBH; verifikasi v_GW = c dan sintesis proses-r; pertumbuhan GWTC-1 hingga GWTC-4.0/5.0. Pertanyaan terbuka: resolusi tegas Hubble tension; kepastian kanal dominan pembentukan BBH; EoS pasti materi nuklir di dalam bintang neutron; ada atau tidaknya deviasi GR pada SNR ratusan di ET/CE dan LISA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan sintesis lintas seluruh 18 bab buku ini (GW150914 → GWTC-4.0 → ET/CE → LISA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kesinambungan riset: perbaikan presisi kalibrasi dan model gelombang → penurunan batas bawah frekuensi detektor → perluasan jaringan multi-utusan global → pengumpulan sampel sirine terang/gelap yang memadai → jawaban statistik atas ketegangan kosmologi dan sifat gravitasi kuantum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam kurun kurang dari satu dekade sejak GW150914 (2015), astronomi gelombang gravitasi berkembang dari satu peristiwa historis menjadi cabang fisika presisi tinggi dengan ratusan peristiwa terkonfirmasi dan peta jalan resmi menuju observatorium darat 3G serta antariksa LISA. Latihan sintesis: pilih satu pertanyaan terbuka di atas, sebutkan observatorium mana yang paling tepat menjawabnya (LVK O5, ET/CE, atau LISA), dan jelaskan parameter kunci yang harus diukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh pembahasan tetap berada dalam Batas Cakupan Buku 46 (tanpa mengambil alih teori GR penuh Buku 48/53 atau PTA Buku 43).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur belajar dari Bab 1 hingga Bab 18 secara utuh dan terpadu. <strong>Sumber:</strong> Abbott et al. (2016b, PRL 116, 241102); Abbott et al. (2017a, PRL 119, 161101); Abac et al. (2025, GWTC-4.0); Abac et al. (2026, arXiv:2603.19019); Branchesi et al. (2025); ESA (2024).</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>

<p>[1] Abbott, B. P., et al. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2016a). Observation of Gravitational Waves from a Binary Black Hole Merger. Physical Review Letters, 116(6), 061102. https://doi.org/10.1103/PhysRevLett.116.061102</p>
<p>[2] Abbott, B. P., et al. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2016b). Properties of the Binary Black Hole Merger GW150914. Physical Review Letters, 116(24), 241102. https://link.aps.org/doi/10.1103/PhysRevLett.116.241102</p>
<p>[3] Abbott, B. P., et al. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2016c). GW150914: Implications for the Stochastic Gravitational-Wave Background from Binary Black Holes. Physical Review Letters, 116(13), 131102. https://doi.org/10.1103/PhysRevLett.116.131102</p>
<p>[4] Abbott, B. P., et al. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2017a). GW170817: Observation of Gravitational Waves from a Binary Neutron Star Inspiral. Physical Review Letters, 119(16), 161101. https://doi.org/10.1103/PhysRevLett.119.161101</p>
<p>[5] Abbott, B. P., et al. (2017b). A gravitational-wave standard siren measurement of the Hubble constant. Nature, 551, 85–88. https://doi.org/10.1038/nature24471</p>
<p>[6] Abbott, B. P., et al. (LIGO Scientific Collaboration &amp; Virgo Collaboration). (2019). Properties of the Binary Neutron Star Merger GW170817. Physical Review X, 9(1), 011001. https://doi.org/10.1103/PhysRevX.9.011001</p>
<p>[7] Abac, A. G., et al. (LIGO Scientific, Virgo &amp; KAGRA Collaborations). (2025). GWTC-4.0: Updating the Gravitational-Wave Transient Catalog with Observations from the First Part of the Fourth LIGO-Virgo-KAGRA Observing Run. arXiv:2508.18082. https://arxiv.org/abs/2508.18082</p>
<p>[8] Abac, A. G., et al. (LIGO Scientific, Virgo &amp; KAGRA Collaborations). (2025). GWTC-4.0: An Introduction to Version 4.0 of the Gravitational-Wave Transient Catalog. LIGO-P2400293. https://dcc.ligo.org/public/0195/P2400293/013/GWTC-4.0_introduction_v13.pdf</p>
<p>[9] Abac, A. G., et al. (LIGO Scientific, Virgo &amp; KAGRA Collaborations). (2026). GWTC-4.0: Tests of General Relativity. I. Overview and General Tests. arXiv:2603.19019. https://arxiv.org/pdf/2603.19019</p>
<p>[10] LIGO Scientific, Virgo &amp; KAGRA Collaborations. (2026). LSC-Virgo-KAGRA Publications &amp; GWTC-5.0 Summary. https://pnp.ligo.org/ppcomm/Papers.html</p>
<p>[11] Branchesi, M., et al. (2025). Einstein Telescope and Cosmic Explorer: Next Generation Ground-Based Gravitational Wave Detectors. arXiv:2505.11033. https://arxiv.org/html/2505.11033v1</p>
<p>[12] European Space Agency (ESA). (2024). LISA Factsheet (Adopted 25 January 2024, Planned Launch ~2035). https://www.esa.int/articles/about-us/directorates/science/lisa/lisa-factsheet</p>
<p>[13] Wang, H., et al. (2017). GW170817/GRB 170817A/AT2017gfo association: some implications for physics and astrophysics. The Astrophysical Journal Letters, 851(1), L18 (arXiv:1710.05805). https://arxiv.org/abs/1710.05805</p>
<p>[14] Galaxies Review. (2025). GW170817: A Short Review of the First Multimessenger Event in Gravitational Astronomy. Galaxies, 13(5), 112. https://www.researchgate.net/publication/395670877_GW170817_A_Short_Review_of_the_First_Multimessenger_Event_in_Gravitational_Astronomy</p>
</details>
