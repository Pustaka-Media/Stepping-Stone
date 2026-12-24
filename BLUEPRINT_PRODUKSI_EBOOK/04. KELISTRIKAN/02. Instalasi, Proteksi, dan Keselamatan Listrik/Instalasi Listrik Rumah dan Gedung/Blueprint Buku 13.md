<h1>Instalasi Gedung Bertingkat: Feeder, Sub-Panel, dan Riser</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Feeder dari MDP ke SDP; riser diagram; distribusi 3 fasa seimbang; sub-panel per lantai; standar gedung tinggi. TIDAK membahas elevator design (dibahas di bidang 02 TEKNIK MESIN, rumpun Sistem Produksi dan Penanganan Material). Rincian komponen internal panel seperti busbar tembaga/aluminium, ukuran MCCB/ACB, dan IP rating panel diserahkan ke Buku 14; kabel tegangan rendah ukuran 1,5–16 mm&sup2; ke Buku 11; pemilihan MCB sirkit akhir ke Buku 10; grounding rumah tinggal dan ELCB 30 mA ke Buku 12.</p>

<p><strong>Identitas Teknis:</strong> Bidang 04. KELISTRIKAN &mdash; Cabang 02. Instalasi, Proteksi, dan Keselamatan Listrik &mdash; Rumpun Instalasi Listrik Rumah dan Gedung. Terdiri atas 20 bab dan 106 subbab terstruktur dengan acuan standar nasional dan internasional terkini.</p>

<details>
<summary><h2>Bab 1: Arsitektur Distribusi Vertikal Gedung Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tipologi jaringan distribusi tegangan rendah dari ruang panel utama hingga sub-panel lantai pada bangunan bertingkat, tanpa merinci komponen internal switchgear yang menjadi ranah Buku 14.</p>
  <details>
  <summary><h3>A. Tipologi Radial, Loop, dan Double-Ended</h3></summary>
  <p><strong>Catatan:</strong> Menilai keandalan dan biaya tiga konfigurasi feeder utama untuk bangunan komersial bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tipologi distribusi radial, radial dengan tie-breaker, atau double-ended sesuai kelas kekritisan gedung dan anggaran operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jalur tunggal radial terhadap sistem dua trafo bercabang bus-coupler; toleransi pemadaman saat pemeliharaan riser; dampak konfigurasi pada luas shaft elektrik; rujukan praktik IEEE Std 241-1990 Bab 4. Sumber: IEEE Std 241-1990 (Gray Book), Bab 4; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MDP (Main Distribution Panel), SDP (Sub-Distribution Panel), N+1 (redundansi satu unit), L-L (tegangan antar-fasa 400 V), L-N (tegangan fasa-netral 230 V), f = 50 Hz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan klasifikasi risiko penghentian daya per fungsi lantai. 2) Hitung rasio utilisasi kapasitas cadangan U = P_beban / (n × P_trafo). 3) Pilih skema radial untuk perkantoran standar, double-ended untuk menara Grade-A atau fasilitas perbankan. 4) Tetapkan mekanisme interlock mekanis-elektris antara pemutus suplai dan coupler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara perkantoran 24 lantai memiliki dua trafo 1.600 kVA dengan beban puncak 1.920 kVA (U = 0,60 saat normal; beban 1.200 kVA masih terlayani satu trafo bila beban non-esensial dilepas). Latihan: Bandingkan biaya kehilangan daya dan keandalan antara 1 feeder 2.000 A radial melawan 2 feeder 1.250 A double-ended untuk hotel 18 lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan topologi distribusi vertikal gedung. Desain konstruksi mekanis busbar dan rating pemutus internal MDP berada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual sebelum menghitung profil beban lantai di Bab 2 dan merancang skema diagram riser di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua trafo secara paralel penuh tanpa memverifikasi kenaikan arus hubung singkat di sisi beban.</p>
  </details>

  <details>
  <summary><h3>B. Hierarki MDP, SDP, LP, dan PP per Zona</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas peran dan penamaan berlapis antara panel distribusi utama, sub-panel lantai, panel pencahayaan, dan panel daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pohon hierarki distribusi listrik dari MDP basement sampai LP dan PP di lantai tipikal secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi MDP sebagai titik pencabangan primer; SDP sebagai pengumpul beban satu atau kelompok lantai; pemisahan fungsional LP (Lighting Panel) dan PP (Power Panel); standar penomoran berbasis kode lantai menurut praktik IEEE Std 241-1990. Sumber: IEEE Std 241-1990 (Gray Book), Bab 4; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LV (Low Voltage ≤ 1.000 V AC), MDP, SDP-L05 (Sub-Distribution Panel lantai 5), LP (Lighting Panel), PP (Power Panel), EP (Essential Panel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi titik masuk suplai PLN/trafo di basement atau lantai dasar. 2) Kelompokkan beban tiap lantai ke kategori penerangan (LP), stopkontak/peralatan (PP), dan HVAC/mekanikal. 3) Tetapkan batas arus nominal tiap tingkat agar gradasi selektivitas terjaga (misalnya MDP 2.500 A → SDP 400 A → LP 63 A). 4) Berikan kode unik lokasi lantai-sektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung apartemen 30 lantai membagi 3 zona vertikal; MDP menyuplai SDP-Z1 (Lt. 1–10), SDP-Z2 (Lt. 11–20), SDP-Z3 (Lt. 21–30), masing-masing memecah ke LP-xx dan PP-xx per lantai. Latihan: Susun tabel hierarki 4 tingkat untuk mal 6 lantai ditambah 12 lantai kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup arsitektur dan pembagian peran panel. Tata letak fisik ruang panel lantai didalami pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti tipologi jaringan Bab 1.A dan dipakai sebagai kerangka simbolik diagram riser pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan seluruh beban tata udara, pencahayaan, dan stopkontak tenant ke satu panel cabang tanpa pemisahan fungsi.</p>
  </details>

  <details>
  <summary><h3>C. Penempatan Ruang MDP dan Akses Gardu</h3></summary>
  <p><strong>Catatan:</strong> Meninjau lokasi optimal ruang MDP terhadap pusat beban listrik bangunan tinggi guna menekan panjang feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi lokasi ruang MDP di basement, lantai dasar, atau lantai mekanikal berdasarkan panjang feeder, akses peralatan, dan risiko banjir.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan titik berat beban (load center); mitigasi risiko genangan air pada ruang MDP basement; kebutuhan ventilasi pembuangan panas rugi rugi peralatan; koordinasi rute kabel masuk dari trafo distribusi sesuai SNI 0225-2:2020. Sumber: IEEE Std 241-1990 (Gray Book), Bab 4; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LC (Load Center), X_LC dan Y_LC (koordinat titik berat beban dalam m), P_i (daya lantai ke-i dalam kW), Z_i (elevasi lantai ke-i dalam m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung pusat beban vertikal Z_LC = Σ(P_i × Z_i) / Σ(P_i). 2) Bandingkan biaya instalasi feeder tembaga dari basement terhadap gardu lantai tengah bila Z_LC > 40 m. 3) Pastikan elevasi lantai ruang MDP minimal 0,3 m di atas muka banjir historis dan menyediakan akses angkut trafo. 4) Alokasikan koridor masuk shaft riser langsung di atas ruang MDP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara 40 lantai (tinggi 160 m) memiliki beban lantai 1–20 sebesar 1.400 kW (rata-rata z = 40 m) dan lantai 21–40 sebesar 1.800 kW (rata-rata z = 120 m), sehingga Z_LC = (1.400×40 + 1.800×120)/3.200 = 85 m. Latihan: Tentukan Z_LC untuk gedung RS 14 lantai yang lantai 2 dan 3-nya berisi ruang operasi berdaya tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria lokasi ruang MDP dan pengaruhnya terhadap jalur feeder. Rekayasa sipil struktur dinding ruang gardu bukan lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemilihan topologi Bab 1.A dengan perencanaan zona gedung tinggi di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan ruang MDP di lantai basement terdalam tepat di sebelah tandon air tanpa peninggian plinth maupun pompa drainase otomatis.</p>
  </details>

  <details>
  <summary><h3>D. Strategi Pembagian Zona Vertikal Bangunan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria pengelompokan lantai menjadi zona rendah, menengah, dan tinggi untuk mengendalikan rugi daya dan kapasitas riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah zona distribusi vertikal berdasarkan tinggi bangunan, susut tegangan, dan beban puncak tiap kelompok lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Batas keekonomian satu riser tunggal pada gedung 10–15 lantai; pembagian 2–3 zona untuk bangunan 20–50 lantai; penyeimbangan kapasitas antar-riser; rujukan SNI 0225-5-52:2020 dan IEEE Std 241-1990. Sumber: IEEE Std 241-1990 (Gray Book), Bab 4; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H_b (tinggi bangunan dalam m), n_z (jumlah zona vertikal), ΔU_max (batas susut tegangan persen), I_n (arus nominal riser dalam A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur tinggi total H_b dan jumlah lantai tipikal. 2) Perkirakan panjang jalur feeder paling ujung L_max dari MDP ke SDP tertinggi. 3) Jika L_max menyebabkan ΔU > 3% pada penampang ekonomis, pecah menjadi minimal 2 zona. 4) Alokasikan satu riser independen untuk zona atas yang langsung melompat (express feeder) tanpa beban tap-off di zona bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hotel 28 lantai (tinggi 98 m) memakai 1 express feeder ke SDP Lt. 15 untuk melayani Lt. 15–28, sehingga susut tegangan lantai teratas turun dari 4,8% menjadi 2,6%. Latihan: Rancang pembagian zona untuk gedung hunian 36 lantai dengan beban tipikal 85 kVA per lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip pemisahan zona beban tegangan rendah. Pembahasan distribusi tegangan menengah 20 kV menuju gardu atas diuraikan pada Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis susut tegangan Bab 6 dan konfigurasi busway pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu riser busway seragam 2.000 A dari lantai 1 hingga lantai 35 padahal separuh kapasitas teratas hampir tak terpakai.</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi Antardisiplin Perencanaan Gedung</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan keputusan kelistrikan vertikal dengan arsitektur, struktur, dan tata udara agar tidak terjadi benturan ruang shaft.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan ruang shaft listrik dan data input beban lintas disiplin sejak tahap skematik desain.</p>
  <h4>Poin bahasan</h4>
  <p>Koordinasi dimensi shaft elektrik dengan insinyur struktur (bukaan pelat lantai); jarak aman minimum shaft listrik terhadap pipa air bersih/air kotor; sinkronisasi jadwal beban mekanikal (chiller, pompa, kipas); pengecualian desain lift (ranah Bidang 02 Teknik Mesin). Sumber: IEEE Std 241-1990 (Gray Book), Bab 4; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MEP (Mechanical, Electrical, Plumbing), Riser Shaft (ruang vertikal instalasi), A_shaft (luas penampang bukaan shaft dalam m²), BIM (Building Information Modeling).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan data beban daya akhir dari tim HVAC dan plumbing. 2) Tentukan kebutuhan lebar dan kedalaman shaft berdasarkan lebar busway/rak kabel plus jarak kerja 0,8–1,0 m. 3) Pastikan tidak ada pipa bertekanan air melintas tepat di atas busway atau panel SDP. 4) Dokumentasikan bukaan pelat lantai (slab opening) dan beban tumpuan pada gambar koordinasi struktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 2 riser busway 1.600 A dan 1 rak kabel kontrol 300 mm beserta ruang servis, dimensi bersih shaft minimal 2.200 mm × 1.000 mm. Latihan: Identifikasi potensi benturan pada gambar shaft berukuran 900 mm × 600 mm yang memuat busway 1.250 A dan pipa riser hydrant 150 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan mekanis maupun kontrol kecepatan elevator (diserahkan ke Bidang 02 Teknik Mesin, rumpun Sistem Produksi dan Penanganan Material).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan kerangka koordinasi nyata sebelum masuk ke estimasi beban terpasang di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan ukuran shaft elektrik tanpa menanyakan lebar bukaan pintu ruang panel atau menyisakan ruang manuver teknisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Klasifikasi dan Estimasi Beban Terpasang per Lantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan metode kuantitatif untuk mengubah luas lantai dan fungsi ruangan menjadi profil kebutuhan daya nyata per lantai sesuai standar perencanaan gedung tinggi.</p>
  <details>
  <summary><h3>A. Profil Beban Kantor, Hotel, Hunian, dan Ritel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan karakteristik pemakaian energi harian dan puncak antara empat jenis okupansi utama pada bangunan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan profil beban berdasarkan jam operasi puncak dan rasio beban pencahayaan terhadap stopkontak untuk tiap tipe gedung.</p>
  <h4>Poin bahasan</h4>
  <p>Pola beban siang hari perkantoran; puncak sore-malam hunian dan perhotelan; beban tata udara dominan pada pusat perbelanjaan; perbandingan rasio daya terhadap luas bersih (NLA) berdasarkan IEEE Std 241-1990 Bab 2. Sumber: NFPA 70 (NEC) Article 220; IEEE Std 241-1990 (Gray Book), Bab 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NLA (Net Lettable Area dalam m²), GFA (Gross Floor Area dalam m²), VA/m² (kerapatan daya semu), LF (Load Factor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan GFA menjadi area fungsional (kantor, koridor, parkir, utilitas). 2) Tetapkan jadwal operasi harian untuk tiap zona. 3) Petakan jenis beban dominan (komputer/LED di kantor, pemanas air/AC di hotel, pendingin/pencahayaan display di ritel). 4) Tentukan kurva beban 24 jam agregat untuk melihat jam koinsidensi puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perkantoran 15 lantai (NLA 1.200 m²/lantai) umumnya memiliki puncak daya pukul 10.00–15.00 WIB, sementara area komersial di podium mencapai puncak pukul 17.00–21.00 WIB sehingga tidak saling menumpuk 100%. Latihan: Susun sketsa perbandingan jam puncak untuk gedung mixed-use (mall + hotel + apartemen).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas klasifikasi profil beban untuk sizing feeder dan riser; audit tarif listrik PLN tidak masuk cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hierarki gedung dari Bab 1.B dan memasok parameter masukan untuk perhitungan kerapatan beban di Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh beban puncak bangunan fungsi campuran secara serentak tanpa memperhitungkan perbedaan jam operasi.</p>
  </details>

  <details>
  <summary><h3>B. Kerapatan Beban dan Perhitungan Daya Terpasang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan angka kerapatan daya per satuan luas untuk menyusun estimasi awal beban sebelum seluruh denah peralatan selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban terpasang (VA dan kW) per lantai menggunakan tolok ukur VA/m² dan acuan NEC Pasal 220.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai standar kerapatan daya pencahayaan dan stopkontak; acuan NEC Pasal 220.14 (beban pencahayaan dan 180 VA per stopkontak umum); konversi daya aktif ke daya semu melalui faktor daya estimasi; penyesuaian terhadap efisiensi lampu LED modern. Sumber: NFPA 70 (NEC) Article 220; IEEE Std 241-1990 (Gray Book), Bab 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D_d (kerapatan beban dalam VA/m²), A (luas lantai dalam m²), P_inst (daya terpasang dalam kW), S_inst (daya semu terpasang dalam kVA), cos φ (faktor daya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil luas bersih tiap ruang dari gambar arsitektur. 2) Kalikan luas dengan D_d sesuai kategori ruang (misalnya pencahayaan kantor 10–15 VA/m², stopkontak 25–40 VA/m², HVAC sentral 60–90 VA/m²). 3) Jumlahkan komponen beban terpasang untuk mendapatkan S_inst lantai. 4) Validasi angka terhadap katalog peralatan aktual bila data mekanikal sudah terbit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu lantai kantor seluas 1.000 m² dengan D_d total 115 VA/m² (lampu 12, stopkontak 33, HVAC lokal/FCU 70 VA/m²) menghasilkan S_inst = 115 kVA; pada cos φ = 0,85, daya aktif P_inst = 97,75 kW. Latihan: Hitung daya terpasang satu lantai ritel seluas 1.800 m² dengan pencahayaan 20 VA/m², stopkontak 30 VA/m², dan tata udara 85 VA/m².</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi awal tahap konsep; angka final wajib diverifikasi terhadap daftar peralatan (equipment schedule) saat tahap desain rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kategori okupansi Bab 2.A sebagai masukan untuk penerapan faktor kebutuhan pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan angka kerapatan lampu pijar/fluoresen lama secara langsung sehingga ukuran feeder membengkak jauh di atas kebutuhan nyata.</p>
  </details>

  <details>
  <summary><h3>C. Faktor Kebutuhan dan Faktor Keberagaman</h3></summary>
  <p><strong>Catatan:</strong> Menghindari oversizing feeder dengan menerapkan demand factor di sub-panel dan diversity factor pada riser utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan serta menerapkan faktor kebutuhan (k_d) dan faktor keberagaman (k_s) secara benar dalam agregasi beban vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi demand factor per kelompok sirkuit (pencahayaan, stopkontak, motor); definisi diversity factor antar-lantai pada riser; batas pemakaian menurut IEC 60364 / SNI 0225-2:2020 dan IEEE Std 241-1990; bahaya pemakaian faktor ganda. Sumber: NFPA 70 (NEC) Article 220; IEEE Std 241-1990 (Gray Book), Bab 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_d (demand factor, ≤ 1), k_s (simultaneity/diversity factor, ≤ 1), S_max (beban puncak rencana dalam kVA), S_inst (beban terpasang dalam kVA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di tingkat SDP lantai, hitung beban puncak lantai S_lantai = Σ(k_d,i × S_inst,i). 2) Di tingkat riser yang melayani m lantai, kalikan jumlah beban puncak lantai dengan faktor keberagaman riser k_s: S_riser = k_s × Σ S_lantai. 3) Gunakan nilai k_s tipikal 0,70–0,90 untuk beban campuran dan 1,0 untuk beban kontinu penuh seperti pompa atau pencahayaan koridor darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10 lantai kantor masing-masing memiliki beban terpasang 120 kVA (k_d = 0,85 → S_lantai = 102 kVA). Dengan faktor keberagaman k_s = 0,80 antar-lantai, S_riser = 0,80 × 10 × 102 = 816 kVA (bukan 1.200 kVA). Latihan: Hitung beban rencana riser untuk 8 lantai apartemen bila tiap lantai 6 unit @ 5,5 kVA, k_d per lantai 0,75, dan k_s gedung 0,65.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian pengukuran beban riil pada gedung eksisting. Beban darurat kebakaran tetap memakai k_d = 1,0.</p>
  <h4>Keterkaitan</h4>
  <p>Mengolah daya terpasang Bab 2.B menjadi daya rencana yang siap dipisahkan antara esensial dan non-esensial di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan faktor kebutuhan dua kali berturut-turut di LP dan SDP sehingga kapasitas riser terhitung terlalu kecil (undersized).</p>
  </details>

  <details>
  <summary><h3>D. Pemisahan Beban Esensial dan Non-Esensial</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan beban gedung berdasarkan prioritas kelangsungan operasi saat pasokan listrik utama padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah beban normal, esensial/standby, dan keselamatan jiwa untuk menentukan jalur feeder terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori beban menurut SNI 0225-5-56:2020 dan NFPA 70 Pasal 700/701; daftar beban prioritas (pompa kebakaran, fan tekanan tangga, lampu darurat, pusat kontrol); dampak rasio beban esensial terhadap ukuran feeder genset dan ATS. Sumber: NFPA 70 (NEC) Article 220; IEEE Std 241-1990 (Gray Book), Bab 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_norm (beban non-esensial), P_ess (beban esensial), P_life (beban keselamatan jiwa), ATS (Automatic Transfer Switch).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel klasifikasi seluruh sub-panel lantai ke tiga kolom: Normal, Esensial (operasional bisnis), dan Keselamatan Jiwa (Life Safety). 2) Pastikan tidak ada cabang beban non-esensial menumpang di riser keselamatan jiwa. 3) Jumlahkan beban P_ess dan P_life untuk menetapkan kapasitas feeder dari genset/ATS ke SDP esensial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah rumah sakit 10 lantai memiliki beban total 1.500 kW; beban normal 700 kW (AC kenyamanan, pantry), esensial 500 kW (server, pencahayaan umum koridor), dan keselamatan jiwa 300 kW (ruang operasi, pompa hydrant, sistem alarm). Latihan: Keluarkan 6 jenis beban lantai kantor menjadi kategori normal, esensial, dan keselamatan jiwa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan teknis jalur tahan api dan standar layanan keselamatan didalami secara khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan daftar beban dari Bab 2.C agar diagram riser Bab 3 mampu membedakan warna/garis feeder normal vs darurat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalurkan pencahayaan darurat tangga langsung dari sub-panel penyewa (tenant) yang dapat dimatikan saat unit kosong.</p>
  </details>

  <details>
  <summary><h3>E. Cadangan Pertumbuhan Beban (Spare Capacity)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan margin kapasitas tambahan pada feeder dan sub-panel untuk mengantisipasi penambahan perangkat masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan persentase spare capacity yang proporsional tanpa menyebabkan inefisiensi investasi awal.</p>
  <h4>Poin bahasan</h4>
  <p>Standar cadangan desain 20–25% pada feeder gedung komersial; pemisahan antara cadangan arus (A) dengan cadangan ruang fisik slot pemutus (pole space); dampak ekspansi peralatan TI dan EV charger pada kebutuhan daya jangka panjang. Sumber: NFPA 70 (NEC) Article 220; IEEE Std 241-1990 (Gray Book), Bab 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f_spare (faktor cadangan, misalnya 1,20 untuk 20%), S_design (daya rencana akhir), S_max (beban puncak hasil keberagaman).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil beban puncak S_max dari Bab 2.C. 2) Tetapkan margin f_spare sesuai fleksibilitas tenant (1,15 untuk fasilitas tetap; 1,25 untuk kantor sewa yang mudah berubah). 3) Hitung S_design = f_spare × S_max dan bulatkan ke atas ke rating standar pemutus arus atau busway. 4) Sisakan minimal 20% ruang kosong untuk MCB/MCCB cadangan di sub-panel lantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban puncak riser 816 kVA dengan cadangan 20% menghasilkan S_design = 1,20 × 816 = 979,2 kVA; pada sistem 400 V 3 fasa, arus rencana ≈ 1.413 A sehingga dipilih busway standar 1.600 A. Latihan: Tentukan rating standar berikutnya untuk beban puncak 345 kVA dengan f_spare = 1,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan keekonomian tarif maupun pendanaan modal investasi (CAPEX) gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan nilai daya desain akhir yang langsung menjadi input diagram riser Bab 3 dan sizing feeder Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan margin cadangan 25% secara berulang pada beban terpasang, lalu lagi pada arus nominal, dan lagi pada kapasitas trafo hingga terjadi pemborosan ekstrem.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Diagram Riser dan Diagram Satu Garis Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan struktur distribusi bertingkat dan data beban ke dalam gambar riser diagram yang terbaca lintas disiplin.</p>
  <details>
  <summary><h3>A. Simbologi Riser Vertikal dan Penomoran Panel</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan simbol grafis pemutus arus, busway, kabel, dan kode panel agar dokumen riser bebas ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan notasi grafis riser vertikal yang konsisten sesuai standar IEC 60617 dan praktik dokumen konstruksi Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Simbol standar ACB, MCCB, tap-off unit, transformator, SPD, dan meter energi; konvensi penamaan unik SDP/LP/PP berdasarkan lantai dan fungsi; legenda gambar wajib pada lembar riser. Sumber: IEC 60617; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SLD (Single Line Diagram), IEC 60617 (standar simbol grafis), 4P/3P (jumlah kutub pemutus), kA (kapasitas pemutusan hubung singkat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat legenda simbol di sisi kanan lembar riser. 2) Susun garis horizontal penanda elevasi lantai (B2, B1, GF, L01–L20, Roof). 3) Berikan kode penamaan tetap, misal `SDP-L08-N` untuk panel normal lantai 8 dan `SDP-L08-E` untuk esensial. 4) Cantumkan daya terpasang (kVA) dan arus nominal (A) tepat di samping simbol tiap panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode `LP-L12-A` menunjukkan Lighting Panel lantai 12 sayap A; jalur masuk ditulis `4×1C×185 mm² NYY + 1×95 mm² PE` agar kontraktor langsung mengenali ukuran kabel. Latihan: Rancang sistem pengkodean untuk gedung 2 tower (Tower A dan B) masing-masing 20 lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada simbolik diagram riser gedung bertingkat; simbol rangkaian kendali motor industri atau PLC bukan lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan hierarki panel Bab 1.B dan klasifikasi beban Bab 2.D menjadi bahasa visual standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kode generik `Panel 1`, `Panel 2`, `Panel 3` tanpa informasi lantai atau status beban normal/darurat.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan Elevasi Lantai dan Jalur Shaft</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gambar diagram vertikal abstrak dengan ketinggian aktual tiap lantai dan posisi shaft di gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencantumkan elevasi meter, transisi horizontal-vertikal, serta lokasi bukaan shaft pada riser diagram.</p>
  <h4>Poin bahasan</h4>
  <p>Pencantuman ketinggian lantai-ke-lantai (floor-to-floor height); estimasi panjang total jalur kabel/busway termasuk belokan elbow; penandaan transisi dari basement ke shaft utama; anotasi lintasan lintas zona api. Sumber: IEC 60617; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EL (elevasi dalam m di atas datum GF = +0,00 m), H_ff (tinggi antar lantai), L_route (panjang rute fisik feeder termasuk kelonggaran terminasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil tabel elevasi resmi dari gambar potongan arsitektur. 2) Hitung L_route = jarak horizontal basement + selisih elevasi vertikal + kelonggaran tekukan (umumnya +10%). 3) Tandai batas dinding kompartemen kebakaran (fire barrier) di setiap pelat lantai yang ditembus riser. 4) Verifikasi konsistensi label shaft (misal Shaft E-1, E-2) dengan denah lantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder dari MDP di B1 (EL −4,20 m) menuju SDP di Lt. 12 (EL +46,80 m) dengan lari horizontal 18 m dan kelonggaran terminasi 3 m memiliki L_route = 18 + 51,0 + 3 = 72 m. Latihan: Hitung L_route feeder menuju ruang pompa atap pada EL +84,50 m dengan lari horizontal 14 m di B2 (EL −7,60 m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban angin maupun struktur beton shaft; detail tumpuan mekanis busway ada di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memasok panjang akurat L_route untuk perhitungan susut tegangan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang kabel hanya dari tinggi lantai × jumlah lantai sambil melupakan rute horizontal di basement dan plafon MDP.</p>
  </details>

  <details>
  <summary><h3>C. Anotasi Spesifikasi Feeder, Proteksi, dan Busway</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap garis pada riser memuat informasi teknis minimal yang dibutuhkan untuk pengadaan dan inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan spesifikasi teknis kabel/busway, rating proteksi hulu-hilir, dan kapasitas hubung singkat pada diagram riser.</p>
  <h4>Poin bahasan</h4>
  <p>Format penulisan penampang kabel (jumlah inti, luas mm², jenis isolasi, tegangan pengenal 0,6/1 kV); penulisan spesifikasi busway (ampacity, Cu/Al, 3P+N+PE, IP rating); data setelan MCCB/ACB (In, Ir, Icu/Ics); penulisan faktor daya. Sumber: IEC 60617; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>In (arus pengenal gawai proteksi), Ir (setelan arus termal), Icu (kapasitas pemutusan batas), PVC/XLPE (jenis isolasi), SBB (Sistem Berumbung Busbar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk jalur kabel, tulis lengkap: `[n] × [jenis/penampang] [isolasi] + [penampang N/PE]`. 2) Untuk busway, cantumkan: `[Material] [Arus] A, [Konfigurasi], [IP], Icw [kA] 1 s`. 3) Tuliskan gawai proteksi hulu di pangkal feeder beserta nilai Icu minimum. 4) Pastikan seluruh teks dapat terbaca pada skala cetak kertas A1/A0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anotasi busway: `Busway Cu 1.600 A, 3P+100%N+50%PE, IP54, Icw 50 kA/1 s, Fire Barrier tiap lantai`. Anotasi kabel: `2×(4×1C 240 mm² NYFGbY/XLPE) + 1×120 mm² PE`. Latihan: Lengkapi anotasi yang hilang pada garis riser bertulis `Kabel 4×185`.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian rumus pemilihan penampang dibahas pada Bab 4–5, sedangkan pengujian konstruksi busway diuraikan pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat data kapasitas dari Bab 2.E menjadi instruksi gambar kerja yang dapat diverifikasi saat audit dan komisioning Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan ukuran penghantar netral/PE atau rating kA gawai proteksi sehingga berpotensi memicu kesalahan pengadaan di lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Sinkronisasi Diagram Riser dengan Denah dan Schedule</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesesuaian mutlak antara tiga dokumen inti instalasi: diagram riser, denah lantai, dan panel schedule.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemeriksaan silang (cross-check) antara diagram riser, denah tata letak, dan tabel beban sub-panel.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi ketidakcocokan nama panel, rating pemutus, atau jumlah fasa antar-dokumen; pemeriksaan keseimbangan fasa di tabel schedule terhadap arus feeder di riser; prosedur kontrol revisi gambar konstruksi (IFC). Sumber: IEC 60617; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IFC (Issued For Construction), Panel Schedule (tabel beban per sirkit), R/S/T atau L1/L2/L3 (identitas fasa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil satu kode panel di diagram riser, lalu cari padanannya di denah lantai dan file panel schedule. 2) Cocokkan nilai daya terpasang (kVA), rating MCB/MCCB utama, dan jumlah fasa. 3) Periksa apakah jalur pipa/tray di denah sesuai dengan notasi riser. 4) Catat setiap selisih dalam daftar RFIs (Request for Information) sebelum fabrikasi panel dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit gambar menemukan `SDP-L06` di riser tertulis MCCB 250 A dengan feeder 120 mm², tetapi di panel schedule total beban seimbang membutuhkan 295 A (sehingga perlu revisi ke 315 A/400 A). Latihan: Buat daftar periksa 8 poin untuk sinkronisasi riser–schedule pada proyek gedung 12 lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen proyek konstruksi secara umum atau klaim kontrak kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gambar riser Bab 3.A–C dengan perhitungan teknis Bab 4–6 dan audit keseimbangan fasa Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan revisi panel schedule akibat permintaan tenant tanpa memperbarui diagram riser dan ukuran feeder di shaft.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi As-Built dan Pelacakan Perubahan Beban</h3></summary>
  <p><strong>Catatan:</strong> Menjaga validitas diagram riser setelah bangunan beroperasi agar setiap penambahan beban di masa depan tetap aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur pembaruan dokumen as-built riser dan pencatatan histori perubahan tap-off atau beban.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan gambar IFC dengan as-built; kebutuhan tabel revisi (revision cloud & block) pada lembar riser; pencatatan kapasitas sisa aktual tiap lantai; akses cepat dokumen riser di ruang MDP untuk keadaan darurat. Sumber: IEC 60617; BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>As-Built Drawing (gambar terbangun aktual), Rev (indeks revisi), MOC (Management of Change).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi rute aktual, jenis kabel, dan nomor seri pemutus arus di lapangan setelah komisioning. 2) Pindahkan seluruh perubahan lapangan ke berkas master riser dan beri stempel As-Built beserta tanggal. 3) Laminasi salinan diagram riser utama dan pasang di dinding ruang MDP serta tiap ruang panel lantai. 4) Wajibkan pembaruan dokumen setiap ada modifikasi beban > 10%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tenant lantai 9 menambah server room 25 kVA; tim fasilitas memperbarui `SDP-L09` dari Rev.0 ke Rev.1 serta mencatat pemakaian kapasitas baru pada log riser busway Zona 1. Latihan: Tulis alur persetujuan 4 langkah saat penyewa ingin menambah beban 3 fasa 15 kW pada SDP lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen aset gedung (CMMS) secara rinci; pemeliharaan rutin riser dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan kontrol dokumen jangka panjang dan menjadi referensi langsung saat komisioning pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan gambar riser asli tertinggal tanpa catatan modifikasi selama bertahun-tahun sehingga teknisi salah memprediksi titik isolasi darurat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Perencanaan Feeder dari MDP ke SDP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip perencanaan feeder tegangan rendah dari panel distribusi utama ke sub-panel lantai, termasuk aturan beban kontinu, kabel paralel, dan koreksi pemasangan.</p>
  <details>
  <summary><h3>A. Kriteria Feeder Menurut SNI 0225 dan NEC Pasal 215</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas antara feeder dan sirkit akhir (branch circuit) beserta ketentuan proteksi dasarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan definisi dan persyaratan minimum feeder menurut SNI 0225-2:2020 dan NFPA 70 (NEC) Pasal 215.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi feeder sebagai penghantar di antara dua gawai proteksi arus lebih; batas pemisah dengan sirkit akhir; kewajiban identifikasi konduktor netral dan pembumian; koordinasi proteksi gangguan tanah untuk feeder besar. Sumber: NFPA 70 (NEC) Article 215 & 240; BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Feeder (saluran pengumpan), OCPD (Overcurrent Protective Device), GFP (Ground-Fault Protection), I_B (arus desain beban).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan segmen di antara pemutus keluar MDP dan pemutus masuk SDP. 2) Pastikan gawai proteksi di pangkal feeder memenuhi I_B ≤ I_n ≤ I_z sesuai SNI 0225-4-43. 3) Verifikasi persyaratan identifikasi warna isolasi dan penandaan fasa L1-L2-L3-N-PE. 4) Terapkan ketentuan proteksi gangguan tanah bila rating feeder utama besar sesuai aturan lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel 4×185 mm² dari MCCB 315 A di MDP menuju SDP lantai 4 adalah feeder; sedangkan kabel NYM 3×2,5 mm² dari MCB 16 A di SDP menuju stopkontak meja adalah sirkit akhir. Latihan: Tentukan apakah kabel penghubung dari tap-off busway ke LP lantai 7 termasuk feeder atau sirkit akhir menurut NEC Pasal 215.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pemilihan karakteristik MCB sirkit akhir telah dibahas pada Buku 10; fokus di sini khusus pada segmen feeder hulu.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan spesifikasi riser Bab 3.C ke prinsip desain penghantar pengumpan pada Bab 4.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kebutuhan kabel feeder memakai aturan sirkit akhir sederhana sehingga melupakan persyaratan kapasitas hubung singkat dan proteksi gangguan tanah.</p>
  </details>

  <details>
  <summary><h3>B. Perlakuan Beban Kontinu (125%) dan Non-Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak panas berkepanjangan pada penghantar feeder dan cara menghitung rating gawai proteksi yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran minimum feeder dan gawai proteksi untuk kombinasi beban kontinu dan non-kontinu sesuai NEC Pasal 215.2.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi beban kontinu (beroperasi ≥ 3 jam berturut-turut, seperti pencahayaan kantor dan chiller); faktor pengali 125% pada beban kontinu; pengecualian untuk gawai proteksi yang ber-rating 100% kontinu; implikasi pada pemilihan luas penampang. Sumber: NFPA 70 (NEC) Article 215 & 240; BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_cont (arus beban kontinu), I_non (arus beban non-kontinu), I_min (arus minimum perencanaan feeder dan OCPD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan daftar arus beban feeder menjadi komponen kontinu dan non-kontinu. 2) Hitung arus minimum perencanaan: I_min = 1,25 × I_cont + 1,0 × I_non. 3) Pilih rating OCPD standar terdekat di atas atau sama dengan I_min. 4) Pastikan KHA kabel setelah koreksi (I_z) tidak kurang dari I_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SDP lantai kantor memikul beban pencahayaan/HVAC kontinu 160 A dan stopkontak/peralatan non-kontinu 80 A. Maka I_min = (1,25 × 160) + 80 = 280 A, sehingga dipilih MCCB 300 A atau 315 A. Latihan: Hitung I_min untuk feeder pompa sirkulasi kontinu 95 A ditambah beban intermiten 45 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip 125% mengacu pada praktik NEC; verifikasi kompatibilitas dengan aturan suhu terminasi SNI 0225-5-52 dan katalog pemutus IEC.</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus perhitungan beban puncak Bab 2.C sebelum masuk ke penentuan KHA detail pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat kontinu beban pencahayaan kantor dan chiller saat memilih rating pemutus sehingga pemutus sering nuisance tripping karena panas.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Kabel Tunggal versus Kabel Paralel per Fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi batas kepraktisan penampang kabel besar dan aturan pemasangan beberapa konduktor paralel dalam satu feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang konfigurasi kabel paralel per fasa yang menjamin pembagian arus merata sesuai SNI 0225-5-52.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan teknis pemakaian paralel (kemudahan penarikan di belokan shaft, batas arus > 400 A); syarat wajib identik (panjang, material, penampang, jenis isolasi, rute terminasi); efek saling menginduksi (mutual inductance) dan pengaturan simetris trefoil. Sumber: NFPA 70 (NEC) Article 215 & 240; BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_p (jumlah konduktor paralel per fasa), S_c (penampang satu kabel dalam mm²), I_total (arus total feeder), I_per_kabel = I_total / n_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan arus rencana feeder I_design. 2) Jika ukuran satu kabel tunggal > 240–300 mm² menjadi terlalu kaku untuk shaft, bagi menjadi n_p jalur identik (umumnya 2–4 paralel). 3) Pastikan panjang tiap kabel berbeda tidak lebih dari toleransi ketat agar resistansi sama. 4) Susun kabel inti tunggal dalam formasi trefoil terikat untuk menyeimbangkan impedansi induktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder 650 A memakai 2×(4×1C 185 mm² XLPE) dibanding 1 kabel sangat besar; kedua jalur ditarik berdampingan dengan panjang tepat 48 m dan diterminasi pada busbar yang sama. Latihan: Sebutkan 4 risiko kegagalan bila satu jalur paralel memakai panjang 3 m lebih pendek dari jalur lainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail konstruksi isolasi PVC/XLPE dan ukuran kecil ≤ 16 mm² sudah dibahas di Buku 11; bab ini berfokus pada konfigurasi feeder besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan kapasitas arus Bab 4.B dengan koreksi derating pada Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun kabel inti tunggal paralel dalam konfigurasi datar berkelompok menurut fasa (R-R-R, S-S-S, T-T-T) yang memicu pemanasan tak merata.</p>
  </details>

  <details>
  <summary><h3>D. Faktor Koreksi Pengelompokan dan Suhu Jalur Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan penurunan kemampuan hantar arus akibat tumpukan kabel pada rak vertikal serta udara hangat di dalam shaft tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus izin terkoreksi (I_z) feeder dengan menggabungkan faktor suhu ambien (C_a) dan faktor pengelompokan (C_g).</p>
  <h4>Poin bahasan</h4>
  <p>Tabel koreksi suhu ambien shaft (35–45 °C dibanding basis 30 °C di udara bebas); faktor pengelompokan kabel berdekatan di cable tray/ladder vertikal; pengaruh efek cerobong (stack effect) di shaft gedung tinggi; acuan SNI 0225-5-52. Sumber: NFPA 70 (NEC) Article 215 & 240; BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_t (KHA tabel dasar), I_z (KHA terkoreksi), C_a (faktor koreksi suhu), C_g (faktor koreksi pengelompokan), I_z = I_t × C_a × C_g.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil KHA dasar I_t sesuai metode instalasi (misal Metode E/F di atas rak tangga). 2) Tentukan suhu udara puncak di shaft tertutup untuk memperoleh C_a (misalnya XLPE 90 °C pada 40 °C ≈ 0,91). 3) Hitung jumlah sirkit paralel berdekatan pada tray untuk menetapkan C_g (misalnya 3 sirkit berdampingan ≈ 0,79). 4) Kalikan I_z = I_t × C_a × C_g dan pastikan I_z ≥ I_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel XLPE dengan I_t = 420 A ditarik dalam kelompok 3 sirkit berdampingan (C_g = 0,79) di shaft bersuhu 40 °C (C_a = 0,91). Maka I_z = 420 × 0,91 × 0,79 ≈ 302 A — tidak mencukupi untuk MCCB 315 A. Latihan: Cari I_t minimum yang dibutuhkan bila I_n = 400 A, C_a = 0,87, dan C_g = 0,75.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian termal CFD penuh pada ruang shaft padat; nilai eksak tabel mengikuti katalog pabrikan dan SNI 0225-5-52 terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pengaman wajib sebelum masuk ke verifikasi arus hubung singkat dan terminasi pada Bab 4.E dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran kabel langsung dari kolom KHA udara bebas 30 °C tanpa memberi faktor pengelompokan saat 6 feeder berdempetan di satu ladder.</p>
  </details>

  <details>
  <summary><h3>E. Titik Terminasi dan Antarmuka Feeder ke SDP</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keandalan sambungan fisik kabel feeder atau tap-off saat memasuki ruang sub-panel lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat radius tekukan minimum, sepatu kabel (lug), dan manajemen jarak ruang terminasi di SDP.</p>
  <h4>Poin bahasan</h4>
  <p>Radius tekukan minimum kabel daya (biasanya 12–15 × diameter luar kabel); pemilihan sepatu kabel bimetal bila menghubungkan konduktor aluminium ke busbar tembaga; pencegahan tegangan mekanis pada terminal pemutus; manajemen entri kabel lewat gland dan seal. Sumber: NFPA 70 (NEC) Article 215 & 240; BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_min (radius tekukan minimum dalam mm), D_o (diameter luar kabel), Bimetal Lug (sepatu kabel tembaga-aluminium), Torsi N·m (gaya puntir baut).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur diameter luar kabel D_o dan siapkan ruang belok vertikal-horizontal ≥ R_min di atas atau bawah SDP. 2) Pilih tipe lug sesuai material inti (Cu/Al) dan crimping die pabrikan. 3) Bersihkan permukaan kontak, aplikasikan senyawa oksidasi bila menggunakan Al, dan kencangkan sesuai torsi pabrikan. 4) Pasang penyangga klem (cleat) agar berat kabel vertikal tidak menarik terminal MCCB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel 1C 240 mm² (D_o ≈ 26 mm) dengan syarat R_min = 12 × D_o membutuhkan ruang tekuk minimum 312 mm di dalam kompartemen entri SDP. Latihan: Jelaskan urutan proteksi mekanis bila kabel feeder 4×185 mm² memasuki bagian bawah SDP dari lantai shaft.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail ukuran dan susunan busbar di dalam panel MDP/SDP dibahas lebih mendalam pada Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan jalur feeder Bab 4.A–D dengan perhitungan arus rinci Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sepatu kabel tembaga murni langsung pada konduktor aluminium sehingga timbul korosi galvanis dan hotspot berbahaya.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi Penurunan KHA Akibat Selubung Konduit dan Tray Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pembuangan panas kabel feeder pada rak tangga terbuka terhadap trunking baja tertutup atau konduit tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor metode instalasi (B1/B2/E/F) secara akurat untuk feeder yang melintasi jalur tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan sirkulasi udara konveksi bebas pada cable ladder terbuka (Metode E/F) vs riser tertutup rapat (Metode B1/B2); pengaruh tutup tray solid terhadap kenaikan suhu konduktor; pilihan menaikkan satu ukuran penampang di segmen tertutup pendek. Sumber: BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode E/F (kabel berinti banyak/tunggal di udara bebas pada tray berlubang), Metode B1/B2 (kabel dalam konduit/trunking tertutup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan segmen feeder terbuka di shaft dengan segmen yang melintas di dalam sleeve beton atau trunking tertutup. 2) Cari faktor penurunan KHA untuk segmen terburuk (bottleneck termal). 3) Pastikan panjang segmen tertutup tidak memicu titik panas lokal di sepanjang feeder. 4) Pilih penampang akhir berdasarkan segmen dengan kondisi pembuangan panas terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder Cu/XLPE 185 mm² memiliki I_t lebih tinggi di atas ladder terbuka dibanding di dalam trunking baja tertutup rapat tanpa ventilasi; menambahkan celah udara atau menaikkan ke 240 mm² mencegah degradasi isolasi. Latihan: Identifikasi dua segmen transisi pada rute feeder dari basement menuju ruang panel lantai 3 yang rawan menjadi bottleneck termal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan CFD suhu ruang bawah tanah tertutup; nilai tabel mengacu pada SNI 0225-5-52.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan koreksi suhu dan pengelompokan Bab 4.D pada segmen jalur tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan KHA tabel Metode F (udara bebas) untuk kabel yang sesungguhnya ditarik rapat di dalam pipa konduit baja tertanam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Perhitungan Arus Rencana dan Pemilihan KHA Feeder</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur kuantitatif perhitungan arus saluran tiga fasa pada sistem 380/400 V 50 Hz, termasuk pengaruh faktor daya, suhu shaft, dan ketahanan termal arus hubung singkat.</p>
  <details>
  <summary><h3>A. Arus Desain Sistem 3 Fasa 380/400 V 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi persamaan dasar perhitungan arus saluran tiga fasa dari data daya aktif dan daya semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus beban rencana (I_B) pada feeder tiga fasa dengan presisi tinggi menggunakan daya aktif (kW) maupun daya semu (kVA).</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan daya aktif P, daya semu S, tegangan antar-fasa V_LL (400 V di Indonesia sesuai harmonisasi IEC / SPLN), dan faktor daya cos φ; perbandingan perhitungan pada tegangan nominal 380 V vs 400 V; pengaruh toleransi tegangan. Sumber: BSN (2020), SNI 0225-4-43 & SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_B (arus desain dalam A), P (daya aktif dalam kW), S (daya semu dalam kVA), V_LL (tegangan line-to-line dalam V), √3 ≈ 1,732.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan I_B = S / (√3 × V_LL) bila data dalam VA/kVA. 2) Gunakan I_B = P / (√3 × V_LL × cos φ) bila data dalam W/kW. 3) Untuk arus nominal terkonservasi pada sistem Indonesia lama, bandingkan hasil pada 380 V (menghasilkan arus ~5% lebih tinggi dari 400 V). 4) Simpan hasil minimal dua angka desimal sebelum pembulatan rating proteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban rencana SDP sebesar 220 kW dengan cos φ = 0,85 pada sistem 400 V menghasilkan I_B = 220.000 / (1,732 × 400 × 0,85) = 373,58 A. Jika dihitung pada 380 V, I_B = 393,24 A. Latihan: Hitung I_B untuk beban total 450 kVA pada 400 V dan pada 380 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi gelombang sinusoidal murni dan beban seimbang; pengaruh harmonisa pada arus netral dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerima angka daya desain dari Bab 2.E dan menyiapkan nilai I_B untuk evaluasi faktor daya di Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor √3 atau cos φ saat menghitung arus feeder tiga fasa sehingga penampang kabel meleset jauh.</p>
  </details>

  <details>
  <summary><h3>B. Faktor Daya (cos φ) dan Dampaknya pada KHA</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penurunan faktor daya akibat beban induktif langsung menaikkan arus feeder dan kebutuhan kapasitas kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis sensitivitas arus saluran terhadap variasi cos φ dan menghitung penghematan kapasitas akibat perbaikan faktor daya.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan kW, kVAR, dan kVA dalam segitiga daya; dampak beban motor HVAC dan ballast non-koreksi terhadap kenaikan arus; evaluasi lokasi penempatan kapasitor bank (di MDP vs lokal SDP lantai); target cos φ ≥ 0,90–0,95. Sumber: BSN (2020), SNI 0225-4-43 & SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cos φ (faktor daya), Q (daya reaktif dalam kVAR), ΔI (penurunan arus akibat koreksi faktor daya), Q_c (daya kapasitor koreksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung daya semu awal S_1 = P / cos φ_1 dan arus I_1. 2) Hitung kebutuhan daya reaktif koreksi Q_c = P × (tan φ_1 − tan φ_2). 3) Hitung arus baru I_2 setelah koreksi ke target cos φ_2. 4) Bandingkan pengurangan rugi daya saluran P_loss ∝ I².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban 300 kW dengan cos φ_1 = 0,75 menarik arus 577,4 A (400 V). Bila diperbaiki di SDP menjadi cos φ_2 = 0,95 dengan Q_c = 300 × (0,882 − 0,329) = 165,9 kVAR, arus feeder turun menjadi 455,8 A (rugi daya I²R turun 37,7%). Latihan: Hitung arus baru dan penghematan rugi daya bila cos φ naik dari 0,80 ke 0,92 pada beban 180 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pemilihan filter detuned kapasitor bank terhadap harmonisa dijelaskan lebih lanjut pada konteks kualitas daya Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan arus dasar Bab 5.A sebelum mengecek skenario ketakseimbangan pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor bank hanya di MDP sambil melupakan bahwa feeder dari MDP ke SDP lantai tetap menanggung arus reaktif tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Arus Fasa Tertinggi pada Beban Tak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemilihan feeder yang terlalu kecil saat beban fasa L1, L2, dan L3 tidak identik secara sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arus desain feeder menggunakan arus fasa tertinggi (I_max) alih-alih nilai rata-rata tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan rumus beban seimbang pada SDP lantai yang banyak melayani stopkontak satu fasa; perhitungan arus netral vektor pada beban linear tak seimbang; ambang ketakseimbangan yang masih wajar dalam perancangan. Sumber: BSN (2020), SNI 0225-4-43 & SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_L1, I_L2, I_L3 (arus tiap fasa), I_avg (rata-rata arus tiga fasa), I_max = max(I_L1, I_L2, I_L3), I_N (arus netral).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekapitulasi total daya terpasang tiap fasa dari panel schedule. 2) Hitung arus masing-masing fasa I_Lk = S_Lk / 230 V. 3) Tetapkan arus rencana feeder I_B = I_max (bukan I_avg). 4) Untuk beban linear, hitung estimasi arus netral vektor I_N = √(I_L1² + I_L2² + I_L3² − I_L1·I_L2 − I_L2·I_L3 − I_L3·I_L1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu SDP memiliki arus I_L1 = 185 A, I_L2 = 140 A, dan I_L3 = 125 A (rata-rata 150 A). Pemilihan feeder harus mengacu pada I_max = 185 A dan arus netral vektornya I_N = √(34225+19600+15625−25900−17500−23125) ≈ 54,1 A. Latihan: Hitung I_max dan I_N untuk SDP dengan I_L1 = 210 A, I_L2 = 190 A, dan I_L3 = 160 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan arus netral di atas khusus untuk beban linear sinusoidal; penambahan arus akibat harmonisa triplen diuraikan di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur penyeimbangan fasa pada Bab 9 dan memberi masukan kritis untuk proteksi beban lebih di Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kabel feeder hanya berdasarkan daya total dibagi √3 × 400 V tanpa memeriksa apakah salah satu fasa memikul beban jauh lebih berat.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi KHA Kabel Terhadap Kondisi Suhu Shaft</h3></summary>
  <p><strong>Catatan:</strong> Menguji kecukupan KHA penghantar pada kondisi lingkungan terburuk di dalam shaft gedung bertingkat tropis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih luas penampang kabel akhir yang memenuhi koordinasi I_B ≤ I_n ≤ I_z pada suhu udara aktual shaft Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik iklim tropis (suhu dasar luar 30–35 °C, suhu ruang shaft tertutup tanpa ventilasi dapat mencapai 40–45 °C); perbandingan isolasi PVC (70 °C) vs XLPE (90 °C); keuntungan termal XLPE di gedung bertingkat. Sumber: BSN (2020), SNI 0225-4-43 & SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_amb (suhu ambien shaft), T_c (suhu kerja maksimum konduktor), k_t (faktor koreksi suhu dari tabel SNI 0225-5-52).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur atau proyeksikan suhu puncak ruang shaft T_amb. 2) Pilih isolasi XLPE 90 °C bila T_amb tinggi guna menghindari penampang berlebihan. 3) Verifikasi syarat I_n ≤ I_z = I_t × k_t × k_g. 4) Jika tidak terpenuhi, naikkan penampang kabel satu tingkat atau tambahkan ventilasi mekanis shaft.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel Cu/XLPE 185 mm² memiliki I_t = 408 A (di udara 30 °C). Pada shaft panas 45 °C (k_t ≈ 0,87) tanpa pengelompokan, I_z = 355 A; sementara kabel PVC 185 mm² pada suhu 45 °C (k_t ≈ 0,79) turun jauh di bawah 300 A. Latihan: Bandingkan penampang minimum PVC vs XLPE untuk feeder 250 A pada T_amb = 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban pendinginan mekanis ruang shaft (domain teknik tata udara/mesin).</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan perhitungan arus rencana Bab 5.A–C aman secara termal sebelum diperiksa terhadap gangguan hubung singkat di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel berisolasi PVC 70 °C di dalam shaft gedung tertutup dekat pipa air panas tanpa memperhitungkan penurunan KHA.</p>
  </details>

  <details>
  <summary><h3>E. Ketahanan Termal Hubung Singkat Penghantar (I²t)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa penampang feeder yang dipilih mampu menahan lonjakan energi panas sesaat selama gangguan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penampang minimum penghantar terhadap arus hubung singkat menggunakan rumus adiabatik SNI 0225-4-43.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip batas pemanasan adiabatik selama waktu pemutusan gawai proteksi t ≤ 5 s; nilai konstanta material k (misalnya Cu/XLPE = 143, Cu/PVC = 115, Al/XLPE = 94); perbandingan penampang akibat beban kontinu vs akibat hubung singkat. Sumber: BSN (2020), SNI 0225-4-43 & SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_min (penampang minimum dalam mm²), I_k (arus hubung singkat efektif dalam A), t (waktu pemutusan proteksi dalam detik), k (konstanta material-isolasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dapatkan arus hubung singkat prospektif maksimum I_k di ujung awal feeder dan waktu pemutusan t dari kurva gawai proteksi. 2) Hitung S_min = (I_k × √t) / k. 3) Bandingkan S_min dengan penampang hasil perhitungan KHA dan susut tegangan. 4) Pilih nilai terbesar di antara ketiganya sebagai penampang final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder Cu/XLPE (k = 143) dekat MDP menghadapi I_k = 25 kA yang diputus MCCB dalam waktu t = 0,04 s (2 siklus). Maka S_min = (25.000 × √0,04) / 143 = 5.000 / 143 ≈ 35 mm². Jika waktu tunda proteksi naik menjadi 0,5 s, S_min melonjak ke 123,6 mm². Latihan: Hitung S_min untuk kabel Al/XLPE (k = 94) dengan I_k = 18 kA dan t = 0,1 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk durasi gangguan singkat t ≤ 5 detik dalam pendekatan adiabatik tanpa pelepasan panas ke lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan jaminan keamanan termal gangguan sebelum beralih ke analisis susut tegangan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran feeder hanya dari beban normal sambil melupakan bahwa gawai proteksi tunda-waktu dapat membakar isolasi saat terjadi hubung singkat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Analisis Susut Tegangan pada Feeder dan Riser Panjang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode perhitungan impedansi seri, batas susut tegangan sesuai standar, dan teknik mitigasi pada bangunan bertingkat tinggi dengan jarak jalur yang panjang.</p>
  <details>
  <summary><h3>A. Impedansi Seri Konduktor dan Reaktansi Riser</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen resistansi AC (R) dan reaktansi induktif (X) yang keduanya berperan nyata pada feeder berpenampang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi AC pada suhu operasi dan menentukan nilai reaktansi induktif per meter kabel atau busway.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh suhu kerja terhadap resistivitas tembaga/aluminium; efek kulit (skin effect) pada kabel besar > 120 mm²; dominasi reaktansi X dibanding R pada penampang ≥ 150 mm² dan pada sistem busway; tabel impedansi pabrikan. Sumber: IEC 60364-5-52 (Lampiran G); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R (resistansi AC dalam Ω/km), X (reaktansi induktif dalam Ω/km), Z = √(R² + X²), α (koefisien suhu Cu ≈ 0,00393/°C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai resistansi DC pada 20 °C (R_20) dan koreksi ke suhu operasi maksimum T_op (misal 70–90 °C): R_T = R_20 × [1 + α × (T_op − 20)]. 2) Tambahkan koreksi efek kulit/kedekatan sesuai katalog kabel atau IEC 60287. 3) Ambil nilai reaktansi X per km sesuai susunan kabel (trefoil vs datar). 4) Simpan R dan X terpisah untuk rumus susut tegangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel Cu/XLPE 1C 240 mm² trefoil memiliki R_90 ≈ 0,096 Ω/km dan X ≈ 0,080 Ω/km — terlihat bahwa X hampir menyamai R, sehingga mengabaikan X akan menghasilkan kesalahan besar. Latihan: Koreksi resistansi DC tembaga 0,124 Ω/km (150 mm² pada 20 °C) ke suhu operasi 75 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam mengenai konstanta dielektrik dan rugi-rugi kapasitif tidak signifikan untuk jaringan tegangan rendah 50 Hz gedung.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai penampang hasil Bab 5 untuk menurunkan parameter elektrik yang dibutuhkan dalam rumus susut tegangan Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung susut tegangan kabel feeder 240 mm² hanya memakai resistansi DC 20 °C tanpa suhu kerja dan tanpa reaktansi X.</p>
  </details>

  <details>
  <summary><h3>B. Batas Susut Tegangan 3% Feeder dan 5% Total</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang batas teknis susut tegangan menurut SNI 0225-2:2020, IEC 60364-5-52, dan rekomendasi NEC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesesuaian nilai jatuh tegangan terhitung terhadap batas regulasi bagi beban pencahayaan maupun tenaga.</p>
  <h4>Poin bahasan</h4>
  <p>Ketentuan SNI 0225 (umumnya ≤ 3% untuk pencahayaan dan ≤ 5% untuk daya lain dari titik suplai, sejalan dengan IEC 60364-5-52 Lampiran G); rekomendasi NEC (3% feeder atau sirkit akhir, 5% total gabungan); alokasi anggaran susut tegangan antar-segmen. Sumber: IEC 60364-5-52 (Lampiran G); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔU (susut tegangan dalam V), ΔU% (persentase susut tegangan terhadap V_LL), L (panjang jalur satu arah dalam km), cos φ, sin φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk sistem 3 fasa seimbang, hitung ΔU = √3 × I_B × L × (R cos φ + X sin φ). 2) Konversi ke persen: ΔU% = (ΔU / V_LL) × 100%. 3) Alokasikan anggaran tipikal: feeder MDP–SDP ≤ 2,0–2,5% agar tersisa margin 1,5–2,5% bagi sirkit akhir di lantai. 4) Bandingkan ΔU% kumulatif terhadap batas 3% atau 5%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder 300 A (cos φ = 0,85; sin φ = 0,527) sepanjang 0,12 km memakai kabel R = 0,124 Ω/km dan X = 0,082 Ω/km menghasilkan ΔU = 1,732 × 300 × 0,12 × (0,1054 + 0,0432) = 9,27 V, atau ΔU% = 9,27/400 × 100% = 2,32% (memenuhi anggaran feeder 2,5%). Latihan: Hitung ΔU dan ΔU% bila panjang feeder dinaikkan menjadi 0,18 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku pada keadaan tunak (steady-state); transien penyalaan motor besar dibahas pada Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan parameter R dan X Bab 6.A ke verifikasi standar kinerja instalasi gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 4,5% anggaran susut tegangan untuk feeder saja sehingga lampu paling ujung di lantai tenant hanya menerima tegangan rendah dan berkedip.</p>
  </details>

  <details>
  <summary><h3>C. Mitigasi Susut Tegangan pada Menara Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi teknis saat panjang riser menyebabkan susut tegangan melampaui ambang batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi mitigasi susut tegangan paling efektif antara menaikkan penampang, memasang busway, memparalel feeder, atau memindah gardu.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi biaya-manfaat menaikkan ukuran kabel vs mengganti ke busway impedansi rendah; pemasangan dua jalur paralel untuk membagi impedansi setengahnya; penyesuaian tap transformator (off-load tap changer ±2,5% / ±5%) sebagai kompensasi terbatas; pertimbangan gardu lantai tengah. Sumber: IEC 60364-5-52 (Lampiran G); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z_p = Z / n_p (impedansi efektif paralel), ΔU_tap (kompensasi tegangan tap trafo).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika ΔU% melebihi target, uji kenaikan penampang kabel satu tingkat; catat penurunan R terhadap X yang cenderung stagnan. 2) Bila X mendominasi, ubah ke kabel paralel atau busway sandwich (reaktansi sangat kecil). 3) Periksa apakah menaikkan tap trafo tidak menyebabkan tegangan berlebih (> +5%) di lantai dasar saat beban ringan. 4) Untuk bangunan > 120 m, pertimbangkan distribusi TM ke lantai tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara 32 lantai memakai feeder paralel 2×185 mm² menurunkan ΔU lantai teratas dari 3,8% menjadi 1,9%; sebagai pembanding, busway sandwich 1.000 A menurunkan ΔU hingga sekitar 1,4% pada ruang shaft lebih sempit. Latihan: Evaluasi dua opsi mitigasi untuk feeder 150 m beban 400 A yang memiliki ΔU awal 3,6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan distribusi tegangan menengah ke lantai atas dibahas secara mendalam pada Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan pengambilan keputusan antara desain kabel tradisional dan sistem busway di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan ukuran satu kabel tunggal dari 240 mm² ke 400 mm² untuk menekan susut tegangan, padahal reaktansi X hampir tidak turun.</p>
  </details>

  <details>
  <summary><h3>D. Susut Tegangan Saat Start Beban Induktif Besar</h3></summary>
  <p><strong>Catatan:</strong> Menilai kedip tegangan sesaat ketika motor pompa atau chiller besar dinyalakan melalui feeder panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedip tegangan (voltage dip) saat start motor dan memverifikasi agar tidak mengganggu peralatan elektronik lain di riser yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Arus start DOL (Direct-On-Line) 5–7× I_n pada faktor daya rendah (0,2–0,3); dominasi reaktansi X pada saat start; ambang batas kedip tegangan sesaat (umumnya ≤ 10–15% di terminal motor dan jauh lebih ketat di bus beban sensitif); opsi soft starter / VFD. Sumber: IEC 60364-5-52 (Lampiran G); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_start (arus pengasutan dalam A), cos φ_start ≈ 0,25, ΔU_start% (persentase jatuh tegangan saat start).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi motor terbesar yang disuplai feeder dan metode startnya (DOL, Star-Delta, Soft Starter, atau VFD). 2) Substitusikan I_start dan cos φ_start ke rumus susut tegangan seri (termasuk impedansi sumber/trafo). 3) Evaluasi apakah ΔU_start% masih memungkinkan torsi start cukup dan tidak me-reset PLC/lift/komputer. 4) Jika melampaui batas, terapkan pengurangan arus start atau pisahkan feeder motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Motor pompa 75 kW (I_n ≈ 138 A) dengan start DOL menarik I_start ≈ 828 A (cos φ_start = 0,25; sin φ = 0,968). Melalui feeder 0,08 km (R=0,15 Ω/km, X=0,085 Ω/km), ΔU_feeder = 1,732 × 828 × 0,08 × (0,0375 + 0,0823) = 13,7 V (3,43%), belum termasuk impedansi trafo. Latihan: Bandingkan ΔU_feeder bila motor memakai soft starter yang membatasi arus ke 3× I_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan kendali internal VFD maupun desain panel pusat kendali motor (MCC).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis kondisi tunak Bab 6.B dan menghubungkan kualitas tegangan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa susut tegangan hanya dengan arus nominal kontinu tanpa menguji dampak arus start motor besar terhadap lampu dan perangkat TI.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Profil Tegangan dari Lantai Dasar ke Atap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel profil tegangan kumulatif pada setiap simpul SDP guna membuktikan kepatuhan seluruh lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel dan grafik penurunan tegangan sepanjang riser untuk mengidentifikasi lantai kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Penyusunan spreadsheet profil tegangan bertahap (cumulative voltage drop); perhitungan titik tegangan tertinggi (lantai 1 beban ringan) vs titik terendah (lantai atap beban puncak); penyesuaian regulasi tegangan nominal 230 V +10%/−10% atau standar PLN. Sumber: IEC 60364-5-52 (Lampiran G); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V_node,k (tegangan di SDP lantai ke-k), ΔU_cum (susut tegangan kumulatif dari MDP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan tiap segmen riser dari MDP ke lantai 1, lantai 2, dst., beserta arus beban segmen (yang makin berkurang menuju atas pada busway tap-off). 2) Hitung ΔU per segmen menggunakan arus segmen tersebut. 3) Jumlahkan kumulatif ΔU_cum dari pangkal hingga ujung. 4) Verifikasi V_node di seluruh lantai tetap dalam koridor toleransi peralatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada busway riser beban merata 10 lantai (total 1.000 A), pendekatan beban terdistribusi memberi ΔU total mendekati setengah nilai bila seluruh 1.000 A diletakkan di lantai 10 (faktor distribusi ≈ 0,55). Latihan: Buat tabel 5 baris profil tegangan kumulatif untuk riser 5 segmen dengan beban tap-off 100 A per lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan simulasi aliran daya dinamis software (seperti ETAP/DIgSILENT) untuk jaringan sangat kompleks dengan banyak pembangkit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan verifikasi akhir dan mengantar langsung ke teknologi riser busway Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung susut tegangan riser distribusi busway seolah-olah 100% beban ditarik penuh sampai lantai paling atas sehingga menghasilkan oversizing tak perlu.</p>
  </details>

  <details>
  <summary><h3>F. Pengaruh Temperatur Kerja terhadap Susut Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan selisih nilai jatuh tegangan akibat perbedaan resistansi kabel pada suhu ambien awal dibanding suhu beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan ΔU% pada kondisi beban dingin dan kondisi panas stabil (steady-state).</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan resistansi tembaga ~27% antara suhu 20 °C dan suhu kerja XLPE 90 °C; evaluasi nilai terburuk saat feeder mendekati arus nominal kontinu; pengaruh pemilihan isolasi PVC vs XLPE terhadap suhu kerja maksimum. Sumber: IEC 60364-5-52 & BSN (2020), SNI 0225-5-52.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_20 (resistansi DC 20 °C), R_70 (resistansi pada 70 °C), R_90 (resistansi pada 90 °C), α_Cu = 0,00393/°C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung faktor koreksi suhu f_T = 1 + α × (T_op − 20). 2) Untuk tembaga pada 70 °C f_T = 1,197; pada 90 °C f_T = 1,275. 3) Substitusikan R = R_20 × f_T ke rumus ΔU. 4) Gunakan R_90 pada desain konservatif feeder XLPE beban tinggi agar profil tegangan tetap aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel Cu 120 mm² sepanjang 100 m (beban 220 A, cos φ = 0,85) mengalami kenaikan komponen resistif susut tegangan sekitar 27% bila dihitung pada 90 °C dibanding 20 °C. Latihan: Hitung faktor f_T untuk konduktor aluminium (α_Al ≈ 0,00403/°C) pada suhu operasi 75 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Kenaikan resistansi akibat suhu hanya mengubah komponen R, bukan reaktansi induktif X.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ketelitian parameter impedansi seri Bab 6.A dan batas regulasi Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka R_20 langsung dari brosur kabel untuk menghitung susut tegangan feeder beban penuh yang beroperasi mendekati 85 °C.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem Busbar Trunking (Busway) untuk Riser Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan, arsitektur, pengujian, dan keunggulan sistem berumbung busbar (SBB/busway) sebagai pengganti kabel paralel pada gedung bertingkat modern.</p>
  <details>
  <summary><h3>A. Standar IEC 61439-6 dan SNI IEC 61439-6:2017</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan persyaratan verifikasi desain dan konstruksi busway tegangan rendah sebagai sistem teruji pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cakupan standar IEC 61439-6 dan membedakan parameter verifikasi yang wajib diminta pada dokumen pengadaan.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan SNI 0225-5-513 (Sistem Berumbung Busbar) dan SNI IEC 61439-6:2017; verifikasi kenaikan suhu, ketahanan hubung singkat (Icw/Ipk), ketahanan isolasi, dan kekuatan mekanis; kewajiban kesesuaian sistem utuh dari satu pabrikan (manufacturer assembly). Sumber: BSN (2017), SNI IEC 61439-6:2017; Legrand (High Power Busbar Selection Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BBT (Busbar Trunking), SBB (Sistem Berumbung Busbar), U_e (tegangan operasional hingga 1.000 V AC), U_i (tegangan isolasi), Icw (arus tahan singkat), IP (Ingress Protection).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan spesifikasi tender menyebut verifikasi penuh IEC 61439-1 dan IEC 61439-6. 2) Periksa sertifikat uji tipe (type test) untuk rating arus, suhu lingkungan referensi (umumnya 35–40 °C), dan nilai Icw/Ipk. 3) Hindari mencampur segmen lurus dari merek berbeda karena sambungan dan impedansi tidak teruji bersama. 4) Cocokkan nilai derajat proteksi IP dengan lokasi shaft.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dokumen lelang meminta busway 1.600 A Cu, U_e 690 V, U_i 1.000 V, IP55, Icw 50 kA selama 1 detik dengan sertifikat laboratorium terakreditasi sesuai IEC 61439-6. Latihan: Sebutkan 4 perbedaan utama verifikasi pabrikan busway dibanding penarikan kabel paralel di lokasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas busbar tembaga terbuka/kaku di dalam lemari MDP (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kebutuhan impedansi rendah dari Bab 6.C untuk mengadopsi teknologi riser terintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti blok sambungan busway dengan plat buatan bengkel lokal yang tidak memiliki sertifikat kenaikan suhu maupun uji hubung singkat.</p>
  </details>

  <details>
  <summary><h3>B. Busway Sandwich versus Kabel Paralel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara teknis, spasial, dan operasional antara riser busway tipe sandwich dengan bundle kabel daya paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks keputusan pemilihan busway vs kabel paralel pada proyek gedung bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan luas penampang shaft yang dibutuhkan; impedansi dan susut tegangan; kecepatan instalasi dan risiko human error pada terminasi; fleksibilitas penambahan tap-off di masa depan; perbandingan biaya material vs upah kerja. Sumber: BSN (2017), SNI IEC 61439-6:2017; Legrand (High Power Busbar Selection Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sandwich Busway (konduktor rapat berlapis isolasi tipis tanpa celah udara besar), Air-Insulated Busway (konduktor berjarak udara).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan ruang shaft: busway 1.600 A hanya selebar ±180–250 mm vs beberapa jalur kabel paralel yang memakan lebar > 800 mm. 2) Bandingkan jumlah titik terminasi yang berisiko longgar. 3) Hitung biaya siklus hidup termasuk kecepatan pemasangan dan kemudahan ekspansi tenant. 4) Pilih busway untuk arus ≥ 800 A di riser padat; pertimbangkan kabel untuk beban kecil atau jalur berliku rumit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada menara 25 lantai dengan kebutuhan riser 2.000 A, satu jalur busway sandwich Cu menggantikan hingga 5×(4×1C 240 mm²) kabel paralel dan memangkas waktu instalasi vertikal secara signifikan. Latihan: Buat tabel perbandingan 5 kriteria untuk memilih antara kabel 2×185 mm² dan busway 630 A pada gedung 8 lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini khusus untuk riser distribusi daya tegangan rendah; busway tegangan menengah berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab dilema efisiensi ruang dari Bab 1.E dan penurunan susut tegangan dari Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan harga material per meter antara kabel dan busway tanpa memperhitungkan biaya rak kabel, upah penarikan, luas shaft hilang, dan firestop.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Rating Arus, Material, dan IP Rating</h3></summary>
  <p><strong>Catatan:</strong> Memandu seleksi spesifikasi konduktor tembaga (Cu) atau aluminium (Al) serta derajat proteksi selubung IP pada riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi material konduktor, konfigurasi kutub, dan rating IP busway sesuai kondisi gedung.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang rating arus umum 630 A hingga 6.300 A; perbandingan konduktivitas, berat, dan biaya Cu vs Al (Al lebih ringan 30–50% tetapi lebih besar dimensinya); konfigurasi 3P+N+PE (termasuk 100% atau 200% N) dan rumah aluminium sebagai PE; seleksi IP54/IP55 untuk shaft lembap vs IP65/IP66 untuk area basah/debu. Sumber: BSN (2017), SNI IEC 61439-6:2017; Legrand (High Power Busbar Selection Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cu (tembaga elektrolitik), Al (aluminium paduan), IP54 (tahan debu terbatas & percikan air), IP55 (tahan pancaran air), IP65 (kedap debu & pancaran air).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan arus desain Bab 5 dan cadangan Bab 2.E untuk memilih rating busway standar (800, 1.000, 1.250, 1.600, 2.000, 2.500 A). 2) Evaluasi batas beban struktur shaft untuk memutuskan Cu vs Al. 3) Wajibkan derajat proteksi minimal IP54 (drip-resistant) pada shaft vertikal untuk mencegah tetesan air akibat kebocoran pipa lantai atas atau sprinkler. 4) Tetapkan opsi penghantar netral penuh bila terdapat beban harmonisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panduan produk busway daya tinggi (seperti Legrand XCP) menyediakan rentang 630 A–6.300 A dengan standar IP55 dan opsi IP65 untuk lingkungan berat serta penghalang api terintegrasi. Latihan: Tentukan spesifikasi material dan IP rating untuk busway yang melintasi area parkir semi-terbuka di basement sebelum naik ke shaft lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek proteksi kebakaran eksternal berupa pelapisan fire-rated 2 jam didalami lebih khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman standar Bab 7.A sebelum memasuki komponen pengambilan daya di Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang busway IP30 terbuka di dalam shaft vertikal gedung tanpa perlindungan tetesan air dari aktivitas pemadaman atau pemeliharaan lantai atas.</p>
  </details>

  <details>
  <summary><h3>D. Unit Tap-Off Plug-In dan Koordinasi Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Membahas fungsi, rating, dan batasan pemasangan kotak tap-off untuk menyalurkan daya dari riser busway ke SDP lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih unit tap-off berbasis MCCB atau sekering serta memperhatikan izin ruang akses dan aspek keselamatan plug-in.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi outlet tap-off pada jarak standar (misal tiap 1 m) di sepanjang riser; pemilihan kapasitas tap-off box (umumnya 63 A–630 A); mekanisme interlock pintu terhadap tuas pemutus; aturan bahwa pemasangan/pelepasan box umumnya wajib dilakukan saat beban nol atau terisolasi. Sumber: BSN (2017), SNI IEC 61439-6:2017; Legrand (High Power Busbar Selection Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tap-Off Box (kotak penyadap daya plug-in), Feeder Busway (tanpa outlet penyadap), Plug-In Busway (memiliki outlet penyadap per lantai).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan lokasi outlet tap-off terhadap posisi SDP pada elevasi lantai tertentu (tinggi ergonomis 1,2–1,8 m dari lantai). 2) Pilih tipe MCCB sesuai arus beban lantai dan rating hubung singkat busway. 3) Sisakan ruang bebas (clearance) di depan pintu tap-off agar dapat dibuka penuh untuk inspeksi. 4) Pastikan interlock mekanis mencegah pembukaan pintu saat pemutus posisi ON.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Riser plug-in busway 1.250 A melayani lantai 1–10 dengan kotak tap-off MCCB 160 A di tiap lantai; dua kotak disiapkan sebagai slot cadangan. Latihan: Tentukan urutan tindakan aman saat menambahkan kotak tap-off 100 A baru pada outlet lantai 6 yang sedang beroperasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi sirkuit internal di dalam SDP lantai setelah kabel keluar dari tap-off box dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan jalur vertikal busway dengan panel lantai SDP dan menyambung ke pemasangan mekanis Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tap-off box terlalu dekat dengan dinding atau plafon sehingga tuas MCCB tak dapat dioperasikan maupun diperiksa dengan kamera termografi.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian Penerimaan Pabrik (FAT) dan Dokumentasi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kualitas unit busway sejak dari pabrik sebelum pengiriman massal ke lokasi proyek gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa checklist Factory Acceptance Test (FAT) dan memverifikasi hasil uji rutin sebelum menerima pengiriman barang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian rutin pabrikan (tahanan isolasi, uji tegangan dielektrik, kontinuitas konduktor PE, pemeriksaan torsi dan dimensi); verifikasi laporan FAT berbasis kode seri atau QR; kecocokan konfigurasi fasa dan aksesori (elbow, joint block, flange). Sumber: BSN (2017), SNI IEC 61439-6:2017; Legrand (High Power Busbar Selection Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAT (Factory Acceptance Test), Megger/IR (Insulation Resistance dalam MΩ), Hi-Pot (uji tegangan tinggi dielektrik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tinjau daftar pengepakan (packing list) terhadap gambar shop drawing dan riser. 2) Saksikan atau periksa laporan uji dielektrik dan resistansi isolasi setiap segmen lurus. 3) Periksa urutan fasa (phase inversion) dan label posisi atas-bawah untuk riser vertikal. 4) Dokumentasikan laporan FAT sebagai pembanding baseline saat uji lapangan (SAT) di Bab 19.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan FAT mencatat resistansi isolasi tiap segmen lurus > 1.000 MΩ pada uji 1.000 V DC dan uji dielektrik sesuai IEC 61439-6 tanpa loncatan bunga api. Latihan: Susun 5 poin inspeksi fisik wajib ketika truk pengantar busway tiba di lokasi proyek gedung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian penerimaan lapangan pasca-pemasangan (SAT) dibahas menyeluruh pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan jaminan mutu produk sebelum melangkah ke instalasi struktural di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang segmen busway di dalam shaft tanpa mengecek resistansi isolasi awal maupun kerusakan penyok akibat pengiriman.</p>
  </details>

  <details>
  <summary><h3>F. Koordinasi Aksesori Belokan, Phase Inversion, dan End-Feed</h3></summary>
  <p><strong>Catatan:</strong> Membahas elemen transisi fisik busway dari ruang MDP ke shaft vertikal termasuk perubahan arah dan kotak masuk daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan daftar komponen aksesori (flange, elbow, phase inversion, end-feed box) yang lengkap sebelum pemesanan.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi unit koneksi MDP/trafo (flange/feed unit); elbow datar dan elbow tegak untuk belokan 90° di plafon; unit pembalik fasa (phase inversion) jika orientasi terminal MDP terbalik terhadap tap-off lantai; batas jarak belokan di ruang sempit. Sumber: Legrand (High Power Busbar Selection Guide, IEC 61439-6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>End-Feed Unit (kotak terminasi ujung awal), Elbow/Edgewise (belokan bidang datar/tepi), Phase Inversion Unit (penukar urutan fasa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun gambar isometrik rute dari terminal keluar MDP hingga ujung atas riser. 2) Catat setiap perubahan arah 90° dan orientasi muka busway (flatwise vs edgewise). 3) Pastikan urutan fasa R-S-T-N-PE di ujung MDP cocok dengan sisi pintu tap-off tiap lantai; sisipkan phase inversion unit bila terbalik. 4) Tambahkan toleransi panjang pada joint penyesuaian (length adjuster).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keluaran atas MDP berurutan R-S-T dari kiri ke kanan, namun orientasi ruang shaft lantai memutar busway 180° sehingga kotak tap-off memerlukan unit phase inversion agar tidak membalik urutan fasa lantai. Latihan: Sebutkan 4 aksesori wajib yang tidak ada pada daftar segmen lurus untuk membelokkan busway dari basement ke shaft vertikal.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran dimensi millimeter spesifik elbow dan flange wajib mengikuti katalog pabrikan merek busway terpilih.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pengadaan sistem busway utuh Bab 7.A–D agar terhindar dari keterlambatan perakitan lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan seluruh segmen lurus busway terlebih dahulu tanpa mengukur arah muka elbow sehingga sambungan di sudut plafon tidak bisa terpasang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pemasangan Mekanis, Tumpuan, dan Ekspansi Termal Riser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aspek instalasi mekanis busway dan jalur riser vertikal pada bangunan bertingkat, termasuk distribusi berat, pegas penopang, dan kompensasi pemuaian termal.</p>
  <details>
  <summary><h3>A. Pembebanan Struktural Riser di Shaft Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban mati vertikal segmen busway dan memastikan struktur pelat lantai sanggup menopangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya vertikal total dan gaya per titik tumpuan berdasarkan berat segmen busway dan kotak tap-off.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi berat per meter busway Cu vs Al (tembaga 1.600–2.500 A dapat mencapai puluhan kg/m); kontribusi berat joint block dan kotak tap-off; distribusi beban antara dinding shaft, rangka baja, dan pelat beton; koordinasi angkur ke insinyur struktur. Sumber: Schneider Electric (Canalis KR Installation Guide — Installing a Raising Main).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W_total (beban mati total dalam kg atau kN), w_m (berat segmen per meter), g = 9,81 m/s².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil nilai berat spesifik w_m dari lembar data pabrikan. 2) Hitung berat total riser ditambah berat kotak tap-off dan faktor keamanan dinamis/instalasi. 3) Distribusikan beban menggunakan tumpuan tetap di dasar dan tumpuan pegas per lantai agar tidak seluruh beban bertumpu pada satu pelat lantai. 4) Kirim tabel reaksi tumpuan ke insinyur struktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Riser busway Cu sepanjang 40 m (w_m = 45 kg/m) plus 10 tap-off box @ 18 kg memiliki beban mati 1.980 kg (~19,4 kN). Bila ditopang merata tiap 3 m, beban per lantai berkisar ~160–200 kg. Latihan: Hitung beban total riser Al sepanjang 30 m (w_m = 26 kg/m) dengan 8 tap-off @ 15 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan tulangan beton dan desain angkur baja secara struktural merupakan ranah Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemilihan material Cu vs Al dari Bab 7.C ke konsekuensi beban mekanis pemasangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpu seluruh berat riser setinggi 50 m hanya pada satu klem siku di lantai dasar tanpa tumpuan antara di lantai atas.</p>
  </details>

  <details>
  <summary><h3>B. Tumpuan Tetap, Tumpuan Pegas, dan Pemandu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi tiga jenis braket vertikal berdasarkan panduan instalasi pabrikan busway riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak dan posisi pemasangan fixed support, spring support, dan guide support sesuai tinggi riser.</p>
  <h4>Poin bahasan</h4>
  <p>Acuan praktik instalasi (misal panduan Canalis KR): dua tumpuan tetap di dasar riser; jarak tumpuan rata-rata setiap 1,5 m (maksimum lokal 2 m); kewajiban tumpuan pegas setiap 3 m untuk riser > 6 m; fungsi pemandu (guide) menjaga kelurusan sumbu tanpa mengunci gerak vertikal. Sumber: Schneider Electric (Canalis KR Installation Guide — Installing a Raising Main).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fixed Support (tumpuan tetap/kaku), Spring Support (tumpuan pegas peredam getaran dan beban), Guide Support (pemandu arah lateral).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk riser pendek ≤ 6 m, cukup gunakan fixed support di dasar. 2) Untuk riser 6–12 m, pasang 2 fixed support di dasar, lalu gunakan spring support tiap 3 m dan guide support di antara keduanya. 3) Untuk riser > 12 m, terapkan urutan di atas dan ulangi pasangan fixed support setiap 25 m dengan unit ekspansi di tengahnya. 4) Setel ketegangan pegas agar berat terbagi rata antar lantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada riser vertikal setinggi 36 m, dipasang 2 fixed support di dasar (L0) dan setelah meter ke-25, dilengkapi spring support setiap 3 m dan guide support di tengah rentang sehingga rata-rata jarak penopang ≈ 1,5 m. Latihan: Tentukan jumlah dan jenis tumpuan yang diperlukan untuk riser vertikal setinggi 10 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi model braket spesifik (misal ZA5/ZA6/ZA7) harus mengacu pada merek busway yang terpasang di proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar gerak bebas vertikal yang disempurnakan oleh unit ekspansi termal pada Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci seluruh braket di tiap lantai secara kaku (fixed) sehingga busway melengkung atau retak saat memuai karena panas beban.</p>
  </details>

  <details>
  <summary><h3>C. Kompensasi Ekspansi Termal Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perpanjangan fisik konduktor tembaga atau aluminium akibat kenaikan suhu kerja dan pergerakan struktur gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besarnya pemuaian linier riser dan menetapkan jarak penempatan expansion unit.</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien muai linier tembaga (≈ 16,5 × 10⁻⁶ /°C) dan aluminium (≈ 23 × 10⁻⁶ /°C); selisih suhu antara kondisi mati (25 °C) dan beban penuh (85–95 °C); aturan pemasangan unit ekspansi tiap sekitar 25 m panjang riser lurus; perlindungan terhadap deformasi akibat pergeseran antar-lantai (drift). Sumber: Schneider Electric (Canalis KR Installation Guide — Installing a Raising Main).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔL (pertambahan panjang dalam mm), L_0 (panjang awal dalam m), α_L (koefisien muai linier), ΔT (kenaikan suhu dalam °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ΔL = α_L × L_0 × ΔT × 1.000. 2) Periksa apakah ΔL melampaui kapasitas serap joint block biasa. 3) Sisipkan expansion unit setiap rentang 25 m pada riser lurus > 12 m, tepat di antara dua titik fixed support. 4) Pasang pada suhu ambien terkendali dan sisakan posisi netral sesuai tanda pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Riser busway aluminium sepanjang 25 m yang mengalami ΔT = 60 °C (dari 25 °C ke 85 °C) memuai sebesar ΔL = 23 × 10⁻⁶ × 25 × 60 × 1.000 = 34,5 mm. Untuk tembaga pada kondisi sama, ΔL ≈ 24,8 mm. Latihan: Hitung pemuaian total riser tembaga sepanjang 40 m bila suhu operasi naik 55 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pergerakan bangunan akibat gempa besar dianalisis khusus bersama konsultan struktur; buku ini hanya mencakup pemuaian termal dan toleransi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penempatan braket Bab 8.B agar sistem mampu berekspansi secara terkendali tanpa merusak sambungan baut.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan unit ekspansi pada riser 30 m aluminium sehingga baut sambungan patah dan selubung busway bergeser saat beban puncak siang hari.</p>
  </details>

  <details>
  <summary><h3>D. Isolasi Getaran dan Batas Defleksi Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perambatan getaran struktural bangunan dan dengung elektromagnetik 50/100 Hz ke dalam ruang kerja penghuni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan elemen isolator getaran pada sambungan trafo/MDP dan menjaga kelurusan instalasi riser.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian flexible braided connector antara trafo/MDP dan pangkal busway; pemasangan bantalan karet/elastomer di tumpuan pegas; pencegahan gaya tekuk/puntir pada blok sambungan; toleransi kelurusan vertikal saat perakitan. Sumber: Schneider Electric (Canalis KR Installation Guide — Installing a Raising Main).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flexible Link (penghubung fleksibel tembaga), Defleksi (penyimpangan sumbu mekanis), Dengung 100 Hz (getaran magnetostriksi/elektromagnetik dua kali frekuensi jala).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sisipkan flexible connector pada titik sambung antara sumber getaran (trafo atau genset) dan busway kaku. 2) Pasang pad isolator elastomer pada dudukan spring support yang menempel langsung ke dinding beton ruang kantor. 3) Verifikasi dengan unting-unting atau laser vertikal sebelum mengencangkan baut joint block. 4) Periksa clearance agar selubung tidak menyentuh rangka pipa logam lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sambungan kaku busway 2.500 A langsung ke terminal transformator kering lantai atas sering meneruskan dengung ke dinding hotel; pemasangan flexible braided copper link dan spring isolator meredam transmisi getaran secara drastis. Latihan: Sebutkan 3 titik rawan transmisi getaran sepanjang jalur dari trafo hingga SDP lantai 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekayasa akustik ruang tidur hotel atau studio rekaman memerlukan spesialis akustik di luar lingkup instalasi kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi keandalan baut joint block dan mengurangi stres mekanis sebelum penutupan ruang shaft.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung busway secara paksa menggunakan dongkrak karena lubang flange meleset beberapa milimeter dari sumbu vertikal.</p>
  </details>

  <details>
  <summary><h3>E. Akses Inspeksi, Jarak Kerja, dan Keamanan Shaft</h3></summary>
  <p><strong>Catatan:</strong> Merancang tata ruang di dalam shaft listrik agar teknisi dapat melakukan pemeriksaan, pengukuran, dan perbaikan dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kecukupan bukaan pintu shaft, jarak kerja bebas, pencahayaan darurat, dan platform pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak bebas depan pintu tap-off/panel untuk operasi aman; lantai penutup tahan api (removable floor/catwalk) di setiap lantai shaft guna mencegah bahaya jatuh; kebutuhan pencahayaan kerja dan ventilasi; pelabelan bahaya tegangan listrik. Sumber: Schneider Electric (Canalis KR Installation Guide — Installing a Raising Main).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Clearance (jarak bebas kerja dalam mm), Catwalk/Grating (lantai pijakan servis), Arc Boundary (zona bahaya busur api).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sediakan ruang berdiri minimal 800–1.000 mm di depan wajah tap-off box atau panel SDP dalam ruang elektrik. 2) Pastikan pintu ruang shaft dapat dibuka penuh ≥ 90° dan memiliki kunci akses terbatas hanya bagi petugas berwenang. 3) Pastikan lubang lantai shaft ditutup dengan kompartemenisasi atau grating berpagar sesuai regulasi K3. 4) Pasang lampu servis LED mandiri di tiap lantai shaft.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang elektrik lantai berukuran 1.800 mm × 1.500 mm dengan busway di dinding belakang dan SDP 400 mm di sisi kanan menyisakan ruang kerja > 1.000 mm sehingga inspeksi kamera termografi dapat dilakukan leluasa. Latihan: Evaluasi kesalahan tata letak ruang shaft yang lebarnya 700 mm tetapi menampung dua busway berhadapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran bahaya arc flash dan perhitungan batas PPE mengacu secara rinci pada rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek konstruksi fisik riser Bab 8 dan mempersiapkan pemeriksaan berkala di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat shaft listrik sempit hanya sebesar bodi busway ditambah 10 cm sehingga sambungan baut tak dapat dijangkau kunci torsi maupun diperiksa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Keseimbangan Beban Tiga Fasa pada Distribusi Gedung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode diagnosis, perhitungan deviasi, dan prosedur penyeimbangan arus antar-fasa L1, L2, dan L3 pada riser dan sub-panel gedung bertingkat.</p>
  <details>
  <summary><h3>A. Definisi Ketakseimbangan Fasa dan Indikator Deviasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan metrik standar untuk mengukur seberapa jauh distribusi arus fasa menyimpang dari kondisi ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase ketakseimbangan arus fasa pada MDP dan SDP menggunakan data pengukuran nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep beban seimbang tiga fasa; perbedaan definisi ketakseimbangan arus vs ketakseimbangan tegangan; batas praktis ketakseimbangan arus riser gedung komersial (target ≤ 10–15% di SDP dan ≤ 5–10% di MDP); konsekuensi pada kapasitas terpakai. Sumber: IEEE Std 241-1990 (Gray Book); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_avg = (I_L1 + I_L2 + I_L3)/3, ΔI_max = max(|I_Lk − I_avg|), %UI (persentase current unbalance) = (ΔI_max / I_avg) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur arus RMS sejati pada tiga fasa secara serentak menggunakan clamp meter atau power analyzer. 2) Hitung nilai rata-rata I_avg. 3) Cari selisih absolut terbesar terhadap I_avg. 4) Bagi dengan I_avg × 100% untuk memperoleh %UI dan bandingkan dengan ambang batas target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran SDP lantai 7 mencatat I_L1 = 132 A, I_L2 = 108 A, dan I_L3 = 120 A. Maka I_avg = 120 A, ΔI_max = 12 A, sehingga %UI = (12/120) × 100% = 10,0% (tepat di batas toleransi). Latihan: Hitung %UI untuk pengukuran I_L1 = 215 A, I_L2 = 180 A, I_L3 = 175 A dan nilai statusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Metrik tegangan tak seimbang pada motor tiga fasa (NEMA MG-1) dibahas pada konteks kualitas daya di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis arus maksimum Bab 5.C menjadi indikator pengawasan operasional gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keseimbangan beban hanya dari jumlah lampu/stopkontak terpasang di gambar tanpa mengukur arus aktual saat gedung terisi.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Arus Netral Akibat Beban Linear Tak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fasor mengapa selisih arus fasa memunculkan arus balik di konduktor netral dan rugi daya tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus netral beban linear dengan metode fasor maupun rumus skalar tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan vektor tiga arus berbeda magnitudo bersudut 120°; kondisi ekstrem satu fasa penuh dan dua fasa nol (I_N = I_fasa); kenaikan rugi daya I²R pada penghantar netral; dampak pemanasan pada blok sambungan busway atau kabel. Sumber: IEEE Std 241-1990 (Gray Book); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_N = |I_L1∠0° + I_L2∠−120° + I_L3∠+120°|, P_loss,N = I_N² × R_N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan nilai arus terukur I_L1, I_L2, I_L3. 2) Gunakan rumus skalar I_N = √(I_L1² + I_L2² + I_L3² − I_L1·I_L2 − I_L2·I_L3 − I_L3·I_L1) bila faktor daya tiap fasa hampir sama. 3) Hitung perbandingan I_N terhadap arus fasa terbesar. 4) Evaluasi rugi daya tambahan pada konduktor netral sepanjang riser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika I_L1 = 150 A, I_L2 = 90 A, dan I_L3 = 90 A (faktor daya sama), maka I_N = √(22500+8100+8100−13500−8100−13500) = √3600 = 60 A. Latihan: Buktikan dengan rumus di atas bahwa untuk beban I_L1 = 100 A, I_L2 = 100 A, I_L3 = 0 A menghasilkan I_N = 100 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada beban sinusoidal linear. Pengaruh harmonisa orde ketiga yang memperbesar I_N jauh di atas rumus ini dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan teori ketakseimbangan Bab 9.A dengan implikasi penampang netral di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan arus netral akan selalu nol hanya karena beban gedung disusun dalam sistem tiga fasa empat kawat.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Alokasi Grup Beban 1 Fasa di SDP</h3></summary>
  <p><strong>Catatan:</strong> Memberikan langkah sistematis untuk menyeimbangkan sirkit pencahayaan dan stopkontak tunggal-fasa ke dalam tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel alokasi sirkit 1 fasa di panel schedule sehingga deviasi antar-fasa dapat ditekan di bawah 5%.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan sirkit sejenis secara merata antar fasa (R-S-T); penempatan beban berat tunggal (seperti pemanas air atau mesin fotokopi) di fasa berbeda; penandaan fasa di terminal MCB; iterasi pertukaran sirkit menggunakan optimasi sederhana. Sumber: IEEE Std 241-1990 (Gray Book); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_L1, S_L2, S_L3 (total VA tiap fasa pada panel schedule), Dev% (selisih daya maksimum terhadap rata-rata).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan seluruh sirkit 1 fasa dari daya terbesar ke terkecil (descending). 2) Tugaskan sirkit terbesar ke fasa 1, terbesar kedua ke fasa 2, ketiga ke fasa 3. 3) Untuk sirkit berikutnya, selalu tempatkan pada fasa yang saat itu memiliki akumulasi daya paling kecil (metode greedy balancing). 4) Verifikasi total daya dan arus akhir tiap fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enam sirkit bernilai 4,2 kVA, 3,8 kVA, 3,5 kVA, 2,4 kVA, 2,1 kVA, dan 1,8 kVA dialokasikan: L1=(4,2+1,8=6,0), L2=(3,8+2,1=5,9), L3=(3,5+2,4=5,9) kVA — deviasi hanya 1,1%! Latihan: Distribusikan 9 sirkit (5,0; 4,5; 4,0; 3,2; 3,0; 2,8; 2,2; 1,5; 1,2 kVA) ke L1, L2, dan L3 agar deviasi < 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan memindahkan sirkit yang secara khusus dicadangkan untuk beban darurat ke fasa atau bus berbeda tanpa izin keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan target %UI Bab 9.A pada dokumen panel schedule yang telah disinkronkan di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi seluruh slot baris kiri panel schedule pada fasa L1 saja untuk lampu dan fasa L2 saja untuk stopkontak hingga salah satu fasa selalu terbebani jauh lebih berat.</p>
  </details>

  <details>
  <summary><h3>D. Rotasi Fasa Antar-Lantai pada Riser Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pergantian posisi fasa koneksi SDP antar lantai guna meratakan beban kumulatif pada busway atau feeder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema rotasi fasa (phase rotation/transposition) antar-lantai tanpa membalik urutan putar motor tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan rotasi urutan fasa (R-S-T → S-T-R → T-R-S, mempertahankan arah putar positif) dengan pembalikan fasa (R-T-S yang membalik arah putar motor); manfaat penyeimbangan pada riser apartemen/kantor tipikal; kewajiban label jelas di dalam SDP. Sumber: IEEE Std 241-1990 (Gray Book); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan positif (R-S-T, S-T-R, T-R-S) — arah putar motor tetap sama; Urutan negatif (R-T-S) — arah putar motor berbalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika semua lantai memiliki layout SDP tipikal yang cenderung sedikit berat di L1, hubungkan lantai 1 sebagai R-S-T, lantai 2 sebagai S-T-R, lantai 3 sebagai T-R-S. 2) Ulangi siklus tiap kelipatan 3 lantai sepanjang riser. 3) Wajib verifikasi urutan fasa dengan phase sequence indicator sebelum menyalakan beban motor. 4) Cantumkan skema rotasi secara eksplisit di riser diagram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 9 lantai hunian identik masing-masing memiliki beban (L1=40 A, L2=30 A, L3=30 A). Tanpa rotasi, arus riser (360, 270, 270 A; %UI=20%). Dengan rotasi siklus 3 lantai, arus riser tepat seimbang (300, 300, 300 A; %UI=0%). Latihan: Buktikan apakah urutan S-T-R mengubah arah putar pompa tiga fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efektif bila pola ketakseimbangan lantai bersifat berulang (repetitif). Tidak menggantikan balancing internal di dalam masing-masing SDP.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik alokasi internal Bab 9.C dan terhubung dengan pemeriksaan urutan fasa komisioning Bab 19.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar hanya dua fasa (misal R dan S) secara sembarangan yang menyebabkan seluruh motor pompa dan kipas tiga fasa berputar terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Audit Ulang Keseimbangan Saat Beban Tenant Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan mekanisme pemantauan pasca-hunian agar keseimbangan fasa tidak rusak akibat renovasi ruang sewa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur audit keseimbangan beban dan penjadwalan pemindahan sirkit secara aman.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab pergeseran keseimbangan pasca-operasi (penambahan dispenser, printer, server rack, atau perubahan jam kerja tenant); pencatatan data puncak mingguan melalui logger; prosedur pemadaman singkat terjadwal (LOTO) saat relokasi terminal fasa. Sumber: IEEE Std 241-1990 (Gray Book); BSN (2020), SNI 0225-2:2020.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data Logger (perekam parameter listrik kontinu), LOTO (Lockout/Tagout), Load Shift (pemindahan sirkit antar-fasa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang power analyzer selama minimal 7 hari kerja untuk menangkap profil puncak nyata. 2) Identifikasi fasa terberat dan jam terjadinya. 3) Rencanakan pemindahan sirkit non-kritis dari fasa terberat ke fasa teringan. 4) Laksanakan pemindahan saat jam luar operasi dengan isolasi sumber penuh, perbarui label SDP, dan ukur ulang untuk konfirmasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 3 tahun operasi, renovasi tenant di lantai 11 membuat I_L1 mencapai 180 A sementara I_L3 hanya 105 A; memindahkan 3 sirkit AC split/stopkontak (total 35 A) ke L3 menurunkan %UI dari 29% menjadi di bawah 6%. Latihan: Susun langkah pemantauan 4 tahap untuk memeriksa kembali keseimbangan fasa menjelang musim puncak pendinginan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pelaksanaan prosedur LOTO formal mengacu pada standar K3 Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menjadi bagian rutin audit pemeliharaan tahunan di Bab 20.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan kabel sirkit ke fasa lain saat busbar panel masih bertegangan aktif tanpa menerapkan prosedur penguncian dan pelabelan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Harmonisa Orde Ketiga dan Dimensi Konduktor Netral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan fenomena arus harmonisa triplen pada gedung modern yang dipenuhi beban non-linear serta aturan pemilihan ukuran penghantar netral menurut IEC 60364-5-52 dan IEEE Std 519-2022.</p>
  <details>
  <summary><h3>A. Sumber Beban Non-Linear di Gedung Komersial</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi perangkat elektronik yang menghasilkan distorsi bentuk gelombang arus pada distribusi lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jenis beban non-linear utama pada gedung perkantoran, hotel, dan ritel serta spektrum harmonisa dominannya.</p>
  <h4>Poin bahasan</h4>
  <p>Beban catu daya switching (SMPS) pada komputer dan server; driver lampu LED berdaya besar; penggerak frekuensi variabel (VFD) pada HVAC; perbedaan spektrum harmonisa 1 fasa (dominan orde ke-3) vs 3 fasa (dominan orde ke-5 dan ke-7). Sumber: IEC 60364-5-52 (Klausul 524, Lampiran D/E); IEEE Std 519-2022.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SMPS (Switched-Mode Power Supply), VFD (Variable Frequency Drive), THD_I (Total Harmonic Distortion arus), h_3 (komponen harmonisa orde ke-3 = 150 Hz pada 50 Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inventarisasi proporsi beban elektronik (TI, LED, UPS) terhadap beban total lantai. 2) Identifikasi apakah dominan beban 1 fasa (berpotensi menghasilkan arus netral orde 3 tinggi) atau beban 3 fasa 6-pulsa (orde 5/7). 3) Catat nilai THD_I tipikal dari lembar data peralatan atau pengukuran lapangan. 4) Klasifikasikan tingkat risiko harmonisa lantai (rendah < 15%, sedang 15–33%, tinggi > 33%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu lantai kantor call-center dengan ratusan komputer desktop dan monitor LED dapat menghasilkan arus harmonisa orde ke-3 sebesar 40–60% terhadap fundamental 50 Hz. Latihan: Kelompokkan 5 beban gedung berikut ke penghasil dominan orde 3 atau orde 5/7: komputer PC, chiller VFD, lampu LED koridor, pemanas air resistif, UPS 3 fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan elektronika daya internal SMPS atau VFD (dibahas pada cabang Elektronika Daya).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan penyebab penyimpangan asumsi beban sinusoidal murni dari Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan gedung modern dengan 100% lampu LED dan komputer tetap merupakan beban linear murni seperti gedung dengan lampu pijar masa lalu.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Penjumlahan Harmonisa Triplen di Netral</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa arus harmonisa orde 3, 9, dan 15 tidak saling meniadakan melainkan menjumlah di konduktor netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pergeseran fasa 3×120° = 360° dan menghitung estimasi arus netral total akibat harmonisa orde ke-3.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep kelipatan orde ke-3 (triplen: h = 3, 9, 15, ...); kesamaan sudut fasa gelombang 150 Hz pada ketiga fasa L1, L2, L3; kondisi di mana I_N dapat melampaui I_fasa hingga ≈ 1,73× arus fasa pada kasus ekstrem beban seimbang; risiko panas berlebih pada kabel netral. Sumber: IEC 60364-5-52 (Klausul 524, Lampiran D/E); IEEE Std 519-2022.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_h3 (arus harmonisa orde ke-3 per fasa), I_N,h3 = 3 × I_h3, I_N,RMS = √(I_N,fund² + I_N,h3² + I_N,h9² + ...).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil arus fundamental fasa seimbang I_1 dan persentase harmonisa orde ke-3 (k_3 = I_h3 / I_1). 2) Hitung arus harmonisa total di netral I_N,h3 = 3 × (k_3 × I_1). 3) Jika I_N,fund = 0 (seimbang sempurna), maka I_N ≈ 3 × k_3 × I_1. 4) Bandingkan I_N terhadap arus fasa RMS total I_fasa = √(I_1² + I_h3²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban tiga fasa seimbang sempurna menarik I_1 = 100 A per fasa dengan harmonisa orde ke-3 sebesar 50% (I_h3 = 50 A). Maka arus fasa RMS = √(100² + 50²) = 111,8 A, sedangkan arus netral I_N = 3 × 50 = 150 A — mencapai 134% dari arus fasa! Latihan: Hitung I_fasa RMS dan I_N pada beban seimbang I_1 = 120 A dengan k_3 = 40%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengasumsikan semua fasa memiliki sudut fasa harmonisa orde-3 seragam (kondisi terburuk yang umum terjadi pada beban kantor identik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab secara langsung kegagalan rumus netral linear Bab 9.B saat diterapkan di gedung perkantoran berbeban komputer tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan seimbang (L1=L2=L3) sebagai bukti aman tanpa memeriksa arus aktual pada konduktor netral menggunakan True-RMS clamp meter.</p>
  </details>

  <details>
  <summary><h3>C. Ketentuan IEC 60364-5-52 Klausul 524 dan Lampiran D/E</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan resmi internasional dan adopsi SNI untuk menentukan apakah konduktor netral boleh dikurangi, sama besar, atau diperbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio penampang netral terhadap fasa serta faktor derating kabel berdasarkan persentase harmonisa orde ke-3.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas IEC 60364-5-52 (Lampiran D/E): < 15% (netral dapat direduksi bersyarat), 15%–33% (netral wajib sama dengan fasa dan dihitung sebagai konduktor berbeban dalam derating), 33%–45% dan > 45% (penghitungan ukuran berdasarkan arus netral sehingga dapat menuntut kabel lebih besar); syarat minimum 16 mm² Cu / 25 mm² Al untuk reduksi netral. Sumber: IEC 60364-5-52 (Klausul 524, Lampiran D/E); IEEE Std 519-2022.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_N (luas penampang konduktor netral), S_L (luas penampang fasa), f_h (faktor reduksi KHA kabel untuk arus harmonisa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan persentase kandungan harmonisa orde ke-3 terhadap arus fundamental (k_3%). 2) Bila k_3 ≤ 15% dan beban seimbang, netral boleh direduksi sesuai Klausul 524.3 dengan syarat proteksi arus lebih memadai. 3) Bila 15% < k_3 ≤ 33%, wajib S_N ≥ S_L dan terapkan faktor pengurangan f_h ≈ 0,86 (untuk 4 konduktor berbeban). 4) Bila k_3 > 33%, hitung pemilihan ukuran berdasarkan I_N sebagai arus penentu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder 4-inti menyuplai lantai kantor dengan k_3 = 28% (rentang 15%–33%). Maka ukuran kabel netral wajib sama dengan fasa (tidak boleh separuh) dan KHA kabel dikalikan faktor 0,86 (misal dari I_t = 300 A menjadi 258 A). Latihan: Tentukan aturan pemilihan S_N dan konduktor penentu untuk riser ruang server dengan k_3 = 42%.</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu periksa pembaruan tabel pada edisi nasional SNI 0225-5-52 terbaru yang berlaku pada yurisdiksi proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi faktor koreksi suhu dan pengelompokan Bab 4.D dengan faktor harmonisa spesifik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kabel 3×185 + 1×95 mm² (netral setengah) untuk menyuplai lantai pusat data atau perkantoran padat komputer tanpa memeriksa persentase harmonisa.</p>
  </details>

  <details>
  <summary><h3>D. Pilihan Busway Netral 100% dan Double Neutral (200%)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan spesifikasi busway atau feeder riser memerlukan penghantar netral ganda guna menahan arus balik triplen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi konfigurasi konduktor netral (50%, 100%, atau 200%) pada pengadaan busway atau penarikan kabel inti tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan kabel inti tunggal terpisah dalam memudahkan penambahan netral kedua (double neutral); opsi busway 100% N dan 200% N untuk gedung IT/studio; kebutuhan pemutus arus 4-pole dengan proteksi netral (overcurrent on neutral). Sumber: IEC 60364-5-52 (Klausul 524, Lampiran D/E); IEEE Std 519-2022.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>3P+100%N+50%PE (netral penuh), 3P+200%N+50%PE (netral ganda), MCCB 4P (pemutus empat kutub dengan pemantauan netral).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika estimasi I_N ≤ I_fasa, gunakan konfigurasi 100% N. 2) Jika k_3 > 40% atau analisis beban memprediksi I_N > 1,1 × I_fasa, spesifikasikan double neutral (200% N) pada busway atau tarik 2 konduktor netral paralel identik. 3) Pasang pemutus 4P atau sensor arus netral pada SDP lantai untuk mencegah pemanasan tak terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pusat pengolahan data 6 lantai memilih busway 1.000 A dengan konfigurasi 3P+200%N+PE untuk menjamin kenaikan suhu netral tetap di bawah batas 90 °C saat seluruh rak UPS 1 fasa bekerja pada beban puncak. Latihan: Jelaskan perbedaan konsekuensi penggunaan 1 kabel netral besar vs 2 kabel netral paralel identik pada feeder 300 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain mekanis tumpukan plat konduktor di dalam busbar MDP merupakan cakupan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya kriteria pengadaan busway di Bab 7.C dengan parameter beban non-linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kabel netral kedua dengan ukuran dan rute berbeda dari kabel netral pertama sehingga arus tidak terbagi rata.</p>
  </details>

  <details>
  <summary><h3>E. Mitigasi Harmonisa Tingkat Riser dan IEEE Std 519-2022</h3></summary>
  <p><strong>Catatan:</strong> Membahas pilihan mitigasi sumber serta batas distorsi arus harmonisa di titik sambung bersama menurut standar IEEE mutakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara pembesaran netral, trafo isolasi K-rated/Delta-Star, dan filter harmonisa aktif berdasarkan acuan IEEE Std 519-2022.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan batas TDD/THD arus pada IEEE Std 519-2022 di titik PCC (Point of Common Coupling); fungsi transformator Delta-Star lokal dalam menjebak arus triplen pada lilitan Delta; aplikasi filter harmonisa aktif (AHF) di SDP beban besar. Sumber: IEC 60364-5-52 (Klausul 524, Lampiran D/E); IEEE Std 519-2022.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IEEE Std 519-2022 (standar kontrol harmonisa), PCC (titik sambung bersama), TDD (Total Demand Distortion), AHF (Active Harmonic Filter), K-Factor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur THD_I dan TDD di MDP/SDP menggunakan power quality analyzer. 2) Bandingkan dengan tabel batas IEEE Std 519-2022 sesuai rasio I_sc / I_L. 3) Bila distorsi tinggi, pertimbangkan pemasangan AHF paralel di dekat kelompok beban VFD/IT daripada terus memperbesar ukuran riser. 4) Gunakan trafo K-rated lokal hanya bila beban non-linear sangat terkonsentrasi di satu zona.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gedung kantor dengan I_sc/I_L < 20 di titik PCC wajib menjaga TDD arus ≤ 5% menurut batas IEEE Std 519-2022; pemasangan satu AHF 150 A di bus SDP IT menurunkan arus netral riser dari 140 A menjadi < 25 A. Latihan: Bandingkan kelebihan teknis pemasangan AHF lokal di SDP lantai 8 dibanding mengganti seluruh feeder riser ke ukuran ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail rangkaian elektronika daya internal AHF dan tuning filter pasif bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan mitigasi sistemik dan mempersiapkan topik kualitas daya umum pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan filter pasif LC sederhana tanpa memeriksa risiko resonansi paralel dengan kapasitor bank gedung.</p>
  </details>

  <details>
  <summary><h3>F. Dampak Harmonisa Terhadap Kenaikan Suhu dan Derating Busway</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh arus harmonisa pada rugi-rugi tambahan (eddy & proximity losses) di batang konduktor busway.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perlunya faktor derating arus atau pemilihan penampang netral penuh saat busway melayani beban non-linear.</p>
  <h4>Poin bahasan</h4>
  <p>Efek kulit (skin effect) yang meningkat pada frekuensi 150 Hz, 250 Hz, dan 350 Hz; kenaikan rugi daya aktif AC pada busway beban komputer; penyesuaian kapasitas hantar arus efektif pabrikan bila THD_I > 15–30%; pemantauan suhu casing busway dengan termografi. Sumber: IEEE Std 519-2022 & IEC 61439-6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_AC(h) (resistansi efektif pada orde harmonisa ke-h), Skin Depth δ ∝ 1/√f, THD_I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dapatkan persentase spektrum harmonisa arus tiap lantai dominan (orde 3, 5, 7). 2) Tanyakan kurva derating harmonisa resmi dari pabrikan busway berdasarkan IEC 61439-6. 3) Gunakan netral 100% atau 200% jika arus orde 3 tinggi (Bab 10.D). 4) Validasi kenaikan suhu aktual casing busway setelah gedung beroperasi penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi orde ke-5 (250 Hz), kedalaman penetrasi arus kulit (skin depth) menyusut lebih dari separuh nilai 50 Hz sehingga rugi panas permukaan batang konduktor meningkat nyata dibanding arus sinusoidal murni. Latihan: Mengapa suhu sambungan netral busway kadang lebih panas daripada suhu fasa pada lantai perkantoran modern?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis medan elektromagnetik elemen hingga (FEA) internal batang busway berada pada domain riset manufaktur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan netral kabel Bab 10.C dan pilihan busway 200% N pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira busway tahan terhadap segala tingkat harmonisa hanya karena ukuran batangnya tebal dan berpenampang besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Konfigurasi Sub-Panel per Lantai (SDP, LP, PP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penataan fungsional sub-panel listrik pada masing-masing lantai, pembagian ruang kerja, pelabelan, serta pemisahan beban agar operasi gedung bertingkat tertib dan aman.</p>
  <details>
  <summary><h3>A. Skema Penamaan SDP, LP, dan PP Berdasarkan Lantai</h3></summary>
  <p><strong>Catatan:</strong> Membakukan konvensi identifikasi panel lantai agar memudahkan perawatan dan pelacakan gangguan di menara besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel indeks panel lantai dengan skema kode unik yang mengindikasikan gedung, lantai, sayap, dan kategori daya.</p>
  <h4>Poin bahasan</h4>
  <p>Format kode hierarkis (Tower-Jenis-Lantai-Zona-Sumber); pembedaan sufiks Normal (`-N`), Esensial (`-E`), dan UPS (`-U`); penandaan warna stiker pintu panel berdasarkan kategori sumber; sinkronisasi dengan gambar as-built. Sumber: BSN (2020), SNI 0225-5-51 & SNI 0225-2:2020; IEEE Std 241-1990.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SDP (Sub-Distribution Panel), LP (Lighting Panel), PP (Power Panel), AC/HVAC Panel (panel tata udara), `-N`/`-E`/`-U` (kode sumber).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan format standar, misalnya `[T]-[TIPE]-[LT]-[ZONA]-[SUMBER]`. 2) Terapkan nomor lantai dua digit (`01`, `02`, ..., `35`) agar urutan alfabetis digital tetap rapi. 3) Tambahkan kode huruf `B1`/`B2` untuk basement dan `RF` untuk atap. 4) Cetak pelat nama (nameplate) akrilik berukir tahan panas dan pasang di pintu luar dan bagian dalam panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `T1-SDP-L12-W-N` berarti Tower 1, Sub-Distribution Panel, lantai 12, sayap barat, sumber Normal; `T1-LP-L12-W-E` untuk pencahayaan darurat sayap barat. Latihan: Rancang kode unik untuk 6 panel pada lantai 15 gedung 2 tower yang memiliki area kantor, koridor darurat, dan ruang server UPS.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata letak fisik busbar dan komponen internal pemutus di dalam lemari SDP menjadi bahasan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pengkodean diagram riser Bab 3.A ke level penandaan fisik ruang listrik lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai stiker kertas sementara yang cepat pudar atau nama panel tidak standar seperti `Panel AC Baru` atau `Panel Belakang Lift`.</p>
  </details>

  <details>
  <summary><h3>B. Tata Letak Ruang Panel Lantai dan Jarak Bebas Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dimensi minimum ruang listrik lantai (electrical closet) agar operasional dan evakuasi teknisi terjamin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tata letak ruang panel lantai yang memenuhi jarak bebas depan, tinggi panel, dan keselamatan pintu keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak bebas minimum di depan pintu panel (umumnya ≥ 0,8–1,0 m pada tegangan rendah menurut SNI 0225 / IEC 60364, dan ≥ 1,2 m bila ada dua panel saling berhadapan); pintu ruang membuka ke arah luar dengan panic bar pada ruang besar; larangan menaruh barang gudang/pembersih di ruang panel. Sumber: BSN (2020), SNI 0225-5-51 & SNI 0225-2:2020; IEEE Std 241-1990.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Working Clearance (jarak kerja aman), Egress Path (jalur keluar darurat), IP31/IP42 (derajat proteksi lemari panel dalam ruang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tempatkan panel dengan bukaan pintu ke arah koridor servis yang lapang. 2) Pastikan tinggi tuas pemutus utama berada pada jangkauan ergonomis (1,2–1,8 m dari lantai). 3) Jaga jarak bebas depan panel bebas dari pipa pemadam atau meja kerja. 4) Pasang papan tanda `Ruang Listrik — Dilarang Menyimpan Barang` dan APAR jenis CO2 atau clean agent di luar pintu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang panel lantai berukuran 2,2 m × 1,6 m menempatkan satu SDP (lebar 0,8 m, dalam 0,4 m) dan satu LP (lebar 0,6 m, dalam 0,25 m) berdampingan di dinding 2,2 m, menyisakan ruang kerja depan 1,2 m. Latihan: Audit gambar ruang panel selebar 1,2 m yang menempatkan dua SDP berhadapan masing-masing sedalam 0,35 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi dinding tahan api bangunan (lihat Bab 14) maupun desain proteksi arc flash rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria akses ruang shaft vertikal Bab 8.E dengan tata ruang panel lantai yang terintegrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan ruang electrical closet lantai sebagai gudang penyimpanan tisu, tangga lipat, dan jerigen bahan kimia pembersih.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan Sirkit Pencahayaan, Stopkontak, dan HVAC</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu gangguan kecil pada peralatan plug-in memadamkan seluruh pencahayaan atau pendingin udara lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan beban satu lantai ke dalam sirkit keluar terpisah untuk lampu, stopkontak, dan unit tata udara.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan pemisahan LP, PP, dan panel HVAC (seperti FCUs/AHU); mencegah kegelapan total saat terjadi hubung singkat stopkontak pantry; kemudahan pengukuran energi per kategori penggunaan akhir (end-use); koordinasi dengan kebutuhan beban kontinu. Sumber: BSN (2020), SNI 0225-5-51 & SNI 0225-2:2020; IEEE Std 241-1990.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FCU (Fan Coil Unit), AHU (Air Handling Unit), RCBO (Residual Current Breaker with Overcurrent protection).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi beban lantai ke minimal tiga sub-kelompok: Penerangan (LP), Stopkontak Umum & Pantry (PP), dan Tata Udara/Mekanikal (HVAC-P). 2) Di dalam tiap kelompok, bagi lagi ke beberapa zona arsitektur (utara/selatan) agar area padam terbatas bila satu MCB trip. 3) Cantumkan pemetaan zona secara ringkas pada panel schedule di balik pintu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lantai kantor 1.200 m², pencahayaan dipecah ke 6 MCB 10 A (masing-masing zona ±200 m²), stopkontak ke 12 MCB/RCBO 16 A, dan 8 unit FCU ke sub-panel HVAC tersendiri. Latihan: Rancang pembagian grup beban untuk lantai restoran 500 m² yang memiliki dapur basah, ruang makan, dan area kasir.</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi pemasangan fisik stopkontak 2P+E dan sakelar tangga sudah dibahas pada Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kelanjutan langsung dari penyeimbangan grup fasa di Bab 9.C dan mendukung sub-metering Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan lampu koridor bersama stopkontak dapur pantry dalam satu pemutus sehingga kebocoran air di pantry memadamkan koridor.</p>
  </details>

  <details>
  <summary><h3>D. Kapasitas Cadangan Slot Pemutus dan Terminasi Keluar</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kesiapan sub-panel lantai terhadap ekspansi kecil tenant tanpa harus membongkar seluruh lemari panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jumlah slot cadangan (spare breaker & space) dan kapasitas rel sisir/busbar pada SDP lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio slot terpakai vs cadangan (20–25% ruang kosong); perbedaan istilah `spare` (pemutus sudah terpasang tetapi belum berbeban) dan `space` (ruang kosong siap pasang); manajemen kerapian kabel keluar di ducting/trunking atas SDP. Sumber: BSN (2020), SNI 0225-5-51 & SNI 0225-2:2020; IEEE Std 241-1990.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spare (MCB/MCCB cadangan terpasang), Space (slot kosong berpenutup blanking plate), Blanking Plate (penutup celah aman sentuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah pole/way aktif pada panel schedule. 2) Tambahkan minimal 20% pole sebagai kombinasi spare dan space (bulatkan ke ukuran frame standar, misal 24/36/48 way). 3) Tutup seluruh lubang slot kosong dengan blanking plate terkunci agar jari tidak dapat menyentuh busbar aktif. 4) Sediakan terminal blok bernomor untuk kemudahan penyambungan masa depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LP lantai membutuhkan 19 sirkit 1 fasa aktif; dengan margin 25% (≈24 slot) dipilih panel 30-way yang berisi 19 sirkit aktif, 5 spare MCB terpasang, dan 6 space berpenutup. Latihan: Tentukan ukuran frame standar untuk kebutuhan 28 sirkit aktif bila gedung mewajibkan 20% cadangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail ukuran fisik busbar tembaga internal dan perhitungan kenaikan suhu lemari panel diulas pada Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip spare capacity Bab 2.E pada level fisik panel lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan slot kosong pemutus arus terbuka menganga tanpa penutup blanking plate sehingga mengekspos bagian bertegangan di dalam panel.</p>
  </details>

  <details>
  <summary><h3>E. Pelabelan Jalur Feeder Masuk dan Direktori Sirkit</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan kejelasan visual bagi tim pemeliharaan maupun petugas darurat saat harus mengisolasi sirkit tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun format label feeder masuk, penanda fasa, dan kartu direktori sirkit yang akurat dan tahan lama.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan label sumber hulu (misalnya `DISUPLAI DARI: MDP-B1 / MCCB 315A`); penandaan warna fasa terbaru sesuai SNI 0225:2020 (cokelat/hitam/abu-abu atau praktik lokal dengan legenda tegas); tabel direktori sirkit di dalam kantong pintu panel; kewajiban pembaruan label pasca renovasi. Sumber: BSN (2020), SNI 0225-5-51 & SNI 0225-2:2020; IEEE Std 241-1990.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Label Hulu (source identification label), Direktori Sirkit (circuit directory), SNI 0225:2020 (acuan warna konduktor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang label permanen bertuliskan nama panel sumber dan nomor pemutus hulu tepat di dekat sakelar utama masuk SDP. 2) Tandai setiap kabel keluar menggunakan ferrule bernomor sesuai baris panel schedule. 3) Simpan daftar direktori tercetak berlaminasi di dalam kantong pintu panel. 4) Lakukan verifikasi silang fungsi fisik tiap MCB saat komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pintu SDP-L08 memuat plakat: `SDP-L08-N | 3P+N+PE 400V/50Hz | DISUPLAI DARI: TAP-OFF BUSWAY Z1 L08 (160A)` beserta kartu direktori 24 baris yang menyebut nama ruang spesifik seperti `Stopkontak R. Rapat Timur`. Latihan: Perbaiki 3 deskripsi direktori buruk berikut: `Lampu`, `AC 2`, `Lain-lain`.</p>
  <h4>Batas Cakupan</h4>
  <p>Peraturan kode warna kabel dan terminologi pembumian lengkap dibahas pada PUIL / SNI 0225-5-51 dan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan kesiapan identifikasi operasional sebelum memasuki desain gedung super-tinggi di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kartu direktori cetakan desain awal yang tidak lagi cocok dengan pemetaan ruangan setelah partisi kantor diubah oleh penyewa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Distribusi Zona Gedung Tinggi dan Gardu Antara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan strategi kelistrikan khusus untuk bangunan tinggi dan pencakar langit di mana distribusi tegangan rendah murni dari basement tidak lagi ekonomis akibat rugi daya dan susut tegangan.</p>
  <details>
  <summary><h3>A. Pembagian Zona Low-Rise, Mid-Rise, dan High-Rise</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas tinggi bangunan dan jumlah zona vertikal independen untuk menjaga efisiensi distribusi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi beban menara tinggi menjadi 2 hingga 4 zona vertikal beserta pemilihan titik pasok tiap zona.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik zona bawah (podium, parkir, lobi), zona menengah (kantor tipikal/hotel), dan zona atas (penthouse, utilitas mekanikal atap); pengurangan penampang riser kumulatif dengan express feeder atau gardu antara; koordinasi ruang mekanikal (mechanical floor). Sumber: BSN (2020), SNI 0225-5-523; IEEE Std 241-1990 (Gray Book).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Low-Rise (Lt. 1–12), Mid-Rise (Lt. 13–25), High-Rise (Lt. 26–40+), Express Feeder (saluran langsung tanpa penyadapan antar-lantai).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Analisis distribusi beban terhadap ketinggian bangunan. 2) Identifikasi keberadaan lantai mekanikal/refuge floor yang dapat dimanfaatkan sebagai simpul pembagian zona. 3) Tetapkan batas tinggi satu riser LV (umumnya efektif ≤ 40–60 m per segmen). 4) Rencanakan riser terpisah untuk tiap zona sehingga gangguan di zona bawah tidak memutus zona atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara 45 lantai (tinggi ~175 m) menempatkan zona Low-Rise (B2–L15) dari gardu basement, serta zona Mid-Rise (L16–L30) dan High-Rise (L31–Roof) dari lantai mekanikal L30. Latihan: Usulkan pembagian zona vertikal untuk gedung kantor 30 lantai dengan lantai mekanikal di L16 dan Roof.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sistem mekanikal chiller maupun tekanan air zona vertikal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan prinsip pembagian zona awal Bab 1.D untuk aplikasi gedung bertingkat tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan seluruh daya lantai 1 hingga lantai 50 naik dalam tegangan rendah 400 V dari basement hingga membebani shaft dengan puluhan kabel raksasa.</p>
  </details>

  <details>
  <summary><h3>B. Transmisi Tegangan Menengah (TM) ke Lantai Atas</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan teknis dan ekonomi menyalurkan tegangan menengah (20 kV) ke gardu lantai tengah atau atap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arus saluran, rugi daya I²R, dan dimensi kabel antara transmisi LV 400 V dengan TM 20 kV untuk jarak vertikal > 100 m.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio pengurangan arus sebesar 50× saat menaikkan tegangan dari 400 V ke 20 kV (S = √3·V·I); pengurangan dramatis ukuran dan berat kabel di shaft vertikal; syarat pengamanan ekstra jalur kabel TM 20 kV (armored, selubung logam terbumi, tanda bahaya); koordinasi proteksi relai TM. Sumber: BSN (2020), SNI 0225-5-523; IEEE Std 241-1990 (Gray Book).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MV (Medium Voltage, 20 kV di Indonesia), LV (400 V), ΔP_loss = 3 × I² × R (rugi daya panas konduktor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk blok beban atas P_atas (misal 2.000 kVA) pada tinggi H > 100 m, hitung arus pada 400 V (I_LV ≈ 2.887 A) dibanding pada 20 kV (I_MV ≈ 57,7 A). 2) Bandingkan berat kabel dan ruang shaft antara 6–8 jalur paralel LV vs 1 kabel 3×70 mm² MV. 3) Tambahkan biaya switchgear MV dan transformator jenis kering di lantai atas. 4) Pilih MV riser jika penghematan kabel + rugi daya menutupi biaya gardu antara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan 1.600 kVA ke lantai 32 (tinggi 128 m) pada 20 kV hanya menarik 46,2 A (cukup kabel XLPE/SWA 20 kV 3×35/50 mm²), sedangkan pada 400 V membutuhkan 2.309 A (busway besar atau banyak kabel paralel). Latihan: Hitung arus pada 20 kV dan 400 V untuk beban 1.250 kVA di lantai 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail setting relai proteksi tegangan menengah (OCR/GFR) merupakan ranah rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab batas keekonomian mitigasi susut tegangan LV yang ditemukan pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kabel TM 20 kV dalam satu rak terbuka bersama kabel data atau kabel LV tanpa sekat pelindung mekanis dan identifikasi tegangan.</p>
  </details>

  <details>
  <summary><h3>C. Penempatan Transformator Jenis Kering Lantai Atas</h3></summary>
  <p><strong>Catatan:</strong> Meninjau persyaratan teknis dan keselamatan penempatan gardu transformator di dalam bangunan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan alasan pemilihan transformator jenis kering (dry-type/cast resin) dibanding trafo minyak untuk lantai atas.</p>
  <h4>Poin bahasan</h4>
  <p>Acuan SNI 0225-5-523:2020 (transformator distribusi jenis kering); eliminasi risiko tumpahan dan kebakaran minyak mineral di lantai penghuni; kebutuhan ventilasi pembuangan panas dan kebisingan (dBA); akses hoist/lift barang saat penggantian unit; pembebanan lantai lokal. Sumber: BSN (2020), SNI 0225-5-523; IEEE Std 241-1990 (Gray Book).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cast Resin Transformer (trafo kering cor epoksi), ONAN (pendinginan minyak alami — dihindari di lantai atas), AN/AF (Air Natural / Air Forced), IP20/IP23 enclosure.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan trafo gardu lantai atas memakai tipe kering (cast resin) sesuai SNI 0225-5-523. 2) Hitung kebutuhan aliran udara pendinginan untuk membuang rugi tanpa beban dan rugi beban (sekitar 1–1,5% dari kapasitas kVA). 3) Pasang bantalan anti-getar di bawah roda trafo. 4) Koordinasikan jalur evakuasi/angkat unit trafo dari lantai dasar dengan tim struktur dan arsitek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo kering 1.600 kVA dengan rugi total ~18 kW di ruang gardu lantai 25 membutuhkan ventilasi mekanis terkontrol (suhu ruang < 40 °C) agar kapasitasnya tidak mengalami derating. Latihan: Sebutkan 4 alasan regulasi dan K3 mengapa trafo minyak tidak disarankan dipasang di lantai tengah apartemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan konstruksi pelat beton penahan beban titik trafo ditangani oleh Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi transmisi TM Bab 12.B dengan keamanan peralatan transformasi di dekat pusat beban atas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan ruang trafo kering lantai tengah tanpa bukaan kisi udara pembuangan panas sehingga suhu ruang melonjak > 50 °C.</p>
  </details>

  <details>
  <summary><h3>D. Redundansi Jalur Feeder Antar-Zona</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketersediaan daya bangunan penting melalui penyediaan jalur cadangan antar-gardu dan antar-riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skema interkoneksi darurat antar-zona vertikal tanpa menimbulkan risiko paralel tak terkendali.</p>
  <h4>Poin bahasan</h4>
  <p>Skema inter-tie antar-MDP zona bawah dan atas (menggunakan pemutus kunci interlock/STS); penyediaan jalur ganda MV ring main unit (RMU) di dua shaft terpisah (diversitas rute fisik); pembatasan beban saat mode operasi darurat satu riser. Sumber: BSN (2020), SNI 0225-5-523; IEEE Std 241-1990 (Gray Book).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RMU (Ring Main Unit), Physical Diversity (pemisahan rute fisik shaft), Interlock (penguncian agar dua sumber tak tertutup bersamaan tanpa sinkron).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rencanakan dua shaft elektrik terpisah secara fisik (misal sisi timur dan barat) untuk fasilitas kritis. 2) Salurkan feeder primer dari dua sisi berbeda menuju gardu lantai tengah (skema loop/ring). 3) Pasang interlock mekanis pada bus-tie LV jika dua zona saling membackup. 4) Tandai kapasitas maksimum beban yang wajib dilepas (load shedding) bila salah satu riser gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung pusat keuangan memisahkan riser TM timur dan barat; jika kabel timur terbakar atau rusak, RMU lantai 24 membuka sisi timur dan menutup sisi barat sehingga seluruh lantai tetap beroperasi. Latihan: Gambarkan secara naratif logika perpindahan sakelar pada skema 2 trafo dengan tie-breaker saat Trafo 1 padam.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kestabilan sinkronisasi paralel pembangkit/genset kompleks bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep double-ended Bab 1.A ke skala menara multi-zona.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan kedua kabel feeder redundan (jalur utama dan cadangan) di dalam satu rak kabel yang sama sehingga satu kejadian kebakaran memutus keduanya sekaligus.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Rugi Daya I²R Lintas Zona</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi energi keseluruhan arsitektur distribusi vertikal untuk menekan biaya listrik operasional tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi daya tembaga (I²R) tahunan pada feeder utama dan membandingkannya antar-opsi desain zona.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rugi energi tahunan menggunakan Loss Load Factor (LLF); pengaruh ukuran konduktor dan panjang jalur terhadap biaya energi hilang selama 20–25 tahun; perbandingan efisiensi distribusi LV panjang vs MV + trafo lantai atas (dengan memperhitungkan rugi besi trafo). Sumber: BSN (2020), SNI 0225-5-523; IEEE Std 241-1990 (Gray Book).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_loss = 3 × I² × R, E_loss = P_loss × 8.760 × LLF (kWh/tahun), LLF (Loss Load Factor ≈ 0,15×LF + 0,85×LF² atau estimasi beban).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P_loss tiap segmen feeder utama pada arus beban puncak. 2) Konversi menjadi energi tahunan memakai jam operasi efektif (atau LLF). 3) Untuk opsi MV + trafo lokal, jumlahkan rugi kabel MV yang kecil dengan rugi tanpa beban (core loss) dan rugi beban trafo. 4) Bandingkan total kWh hilang per tahun dan kalikan tarif listrik komersial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder LV 1.000 A sepanjang 100 m dengan R_efektif = 0,04 Ω/km (paralel) membuang P_loss = 3 × 1.000² × 0,004 = 12 kW di beban puncak; dengan faktor beban rugi 0,35, energi hilang mencapai 36.792 kWh/tahun. Latihan: Hitung penghematan rugi daya puncak jika penampang dinaikkan sehingga resistansi turun 25%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis akuntansi pajak maupun perhitungan bunga pinjaman proyek (engineering economy lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan dasar teknis efisiensi energi yang diperluas dengan sub-metering di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua desain riser hanya dari harga beli kabel awal tanpa menghitung biaya energi yang terbuang menjadi panas selama 20 tahun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Feeder Layanan Keselamatan dan Beban Darurat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ketentuan khusus perancangan jalur feeder dan sub-panel bagi sistem keselamatan jiwa gedung tinggi sesuai SNI 0225-5-56:2020 dan NFPA 70 Pasal 700/701.</p>
  <details>
  <summary><h3>A. Klasifikasi Layanan Keselamatan Menurut SNI 0225-5-56</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi beban listrik yang wajib tetap menyala saat terjadi kebakaran atau pemadaman jaringan utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kategori beban layanan keselamatan serta waktu pindah daya maksimum yang dipersyaratkan standar.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi berdasarkan waktu pengalihan (no-break 0 s, very short ≤ 0,15 s, short ≤ 0,5 s, medium ≤ 15 s, long > 15 s) sesuai SNI 0225-5-56:2020; perbedaan beban Life Safety (Pasal 700 NEC) vs Legally Required Standby (Pasal 701) vs Optional Standby (Pasal 702). Sumber: BSN (2020), SNI 0225-5-56; NFPA 70 (NEC) Articles 700 & 701; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Emergency Supply (catu daya darurat), Transfer Time (waktu pindah sumber), Life Safety Branch (jalur keselamatan jiwa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan seluruh peralatan keselamatan jiwa dari konsultan proteksi kebakaran. 2) Tetapkan kelas waktu alih tiap beban (misal lampu tanda keluar baterai internal 0 s, sistem alarm/komunikasi darurat ≤ 15 s, pompa hydrant & kipas tekanan tangga sesuai kode). 3) Pastikan setiap kategori memiliki panel distribusi dan feeder terpisah. 4) Dokumentasikan dalam tabel matriks darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rumah sakit (rujukan paralel SNI 0225-7-710), sistem vital pembedahan dan evakuasi memiliki syarat perpindahan ≤ 15 detik (kelas 15) atau tanpa putus (UPS). Latihan: Kelompokkan 6 beban gedung berikut berdasarkan kebutuhan waktu alih: lampu EXIT, pompa kebakaran, lift pemadam, komputer kasir, fan parkir, dan alarm kebakaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain mekanis pompa hidran dan ventilasi udara asap merupakan domain teknik mesin/proteksi kebakaran.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pemisahan beban esensial yang diperkenalkan secara ringkas pada Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan beban tanda keluar darurat dan chiller kenyamanan dalam satu feeder cadangan dari panel genset utama.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan Fisik Shaft Feeder Normal dan Darurat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan simultan antara jalur listrik utama dan jalur listrik keselamatan saat terjadi gangguan atau kebakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat pemisahan jalur vertikal, kompartemen dinding, dan rak kabel antara feeder normal dan darurat.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip segregasi fisik: feeder layanan keselamatan tidak boleh berbagi selubung, konduit, atau rak yang sama dengan feeder normal; penempatan dalam shaft khusus tahan api (fire-rated shaft) atau terpisah jarak/dinding beton; penandaan jalur berwarna mencolok (oranye/merah). Sumber: BSN (2020), SNI 0225-5-56; NFPA 70 (NEC) Articles 700 & 701; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segregasi Fisik (pemisahan spasial dan penghalang api), FRC (Fire-Resistant Cable), FR Shaft (shaft tahan api).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rencanakan shaft khusus layanan keselamatan (Essential/Fire Shaft) terpisah dari shaft listrik normal. 2) Jika ruang terbatas, pisahkan dengan dinding bata/beton tahan api minimal 2 jam. 3) Hindari melintaskan pipa bahan bakar, gas, atau air tekanan tinggi di dalam shaft listrik darurat. 4) Beri tanda identifikasi kabel darurat tiap interval 3–5 meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara 22 lantai menempatkan riser busway normal di Shaft Listrik A (koridor barat), sementara kabel tahan api untuk pompa hydrant, fan tangga darurat, dan panel darurat naik melalui Shaft B (dekat tangga kebakaran timur). Latihan: Evaluasi pelanggaran standar bila kontraktor menumpuk kabel FRC pompa kebakaran di atas kabel NYY feeder penerangan biasa dalam satu tray.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail material papan tahan api dan bahan penyegel lubang tembus diuraikan khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep diversitas fisik Bab 12.D pada sistem layanan keselamatan gedung tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kabel feeder normal dan kabel feeder darurat berdampingan tanpa sekat di dalam satu shaft sempit sehingga keduanya putus oleh api yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Feeder Pompa Kebakaran, Pressurized Fan, dan Evakuasi</h3></summary>
  <p><strong>Catatan:</strong> Merinci kebutuhan kelistrikan vertikal menuju tiga peralatan keselamatan paling krusial pada bangunan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan karakteristik arus start, proteksi khusus, dan jalur feeder menuju ruang pompa, kipas tekanan tangga, dan lampu darurat.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan proteksi pompa kebakaran (sizing feeder mampu menahan arus rotor terkunci tanpa tripping termal dini saat darurat); jalur menuju kipas tekan tangga (staircase pressurization fan) di atap; pencahayaan evakuasi koridor & lift pemadam kebakaran (catu daya saja, tanpa desain mekanis lift). Sumber: BSN (2020), SNI 0225-5-56; NFPA 70 (NEC) Articles 700 & 701; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LRC (Locked-Rotor Current), SPF (Staircase Pressurization Fan), Fireman's Lift Power Supply (catu daya khusus lift pemadam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi titik penyambungan pompa kebakaran langsung dari hulu pemutus utama (before main switch sesuai regulasi tertentu) atau panel khusus kebakaran. 2) Hitung ukuran kabel feeder kipas atap dengan mempertimbangkan panjang jalur maksimum dan susut tegangan saat start. 3) Pastikan jalur melewati kompartemen tahan api sepanjang lintasan vertikal. 4) Uji pengalihan otomatis ke genset saat pasokan PLN diputus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kipas tekanan tangga darurat 22 kW di lantai atap (EL +92 m) ditarik dengan kabel tahan api 4×25 mm² FRC dari sub-panel darurat di lantai dasar agar tahan suhu api ≥ 2 jam selama proses evakuasi gedung. Latihan: Sebutkan alasan mengapa pemutus beban pompa kebakaran tidak boleh disetel dengan proteksi beban lebih biasa yang mudah trip.</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas desain mekanis, kabin, rel, maupun kontrol kecepatan elevator (ranah Bidang 02 Teknik Mesin, rumpun Sistem Produksi dan Penanganan Material).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan prinsip layanan keselamatan Bab 13.A ke keandalan daya bangunan saat kondisi kebakaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil catu daya kipas tekanan tangga dari panel HVAC lantai paling atas yang otomatis mati ketika terjadi sinyal alarm kebakaran.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Feeder Genset dan ATS ke Sub-Panel Esensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur perpindahan daya otomatis dari jaringan PLN ke generator cadangan menuju riser esensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang koneksi antara MDP Normal, Genset, ATS/AMF, dan MDP/SDP Esensial dengan penguncian aman.</p>
  <h4>Poin bahasan</h4>
  <p>Konfigurasi satu ATS sentral di MDP Esensial vs ATS terdistribusi per lantai; pencegahan umpan balik tegangan (backfeed) ke jaringan PLN; koordinasi start genset berurutan (load sequencing) agar lonjakan arus tidak menjatuhkan tegangan generator. Sumber: BSN (2020), SNI 0225-5-56; NFPA 70 (NEC) Articles 700 & 701; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ATS (Automatic Transfer Switch), AMF (Automatic Main Failure), PKG (Panel Kontrol Genset), Load Sequencing (penyalaan bertahap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan bus normal dan bus esensial di ruang MDP utama. 2) Hubungkan kedua sumber (Normal dan Genset) melalui ATS dengan interlock mekanis dan elektris. 3) Dari sisi keluaran ATS, tarik riser esensial khusus ke SDP-E di lantai-lantai. 4) Rancang urutan waktu penyalaan beban besar (misal pompa kebakaran dulu, lalu fan darurat, lalu lift pemadam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat daya PLN terputus, AMF menghidupkan genset 800 kVA dalam ±10 detik, lalu ATS berpindah ke posisi darurat sehingga riser esensial lantai 1–20 kembali menyala dalam batas ≤ 15 detik. Latihan: Jelaskan perbedaan konsekuensi desain antara memakai 1 ATS 1.000 A di basement vs 5 ATS 200 A di lantai zona.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan kapasitas tangki bahan bakar diesel, sistem knalpot, dan akustik ruang genset merupakan lingkup teknik mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan klasifikasi beban esensial Bab 2.D dengan jalur distribusi vertikal yang telah tersegregasi di Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ATS berada di posisi paralel tanpa sinkronisasi atau membiarkan seluruh motor esensial start bersamaan saat genset baru menyala.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Ketahanan Operasi Darurat Minimal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan verifikasi durasi operasi dan integritas rangkaian feeder saat menghadapi skenario gangguan kebakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan parameter ketahanan api minimum kabel/busway dan jadwal pengujian berkala sistem darurat.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi ketahanan api kabel (IEC 60331 — integritas rangkaian dalam api, misalnya 90–120 menit pada suhu tinggi); opsi busway tahan api (fire-rated 2 jam sesuai standar uji internasional); uji simulasi black-start gedung berkala. Sumber: BSN (2020), SNI 0225-5-56; NFPA 70 (NEC) Articles 700 & 701; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fire Integrity (kemampuan tetap menghantarkan arus saat terbakar), IEC 60331 (standar uji ketahanan api kabel), Fire-Rated Busway.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan durasi evakuasi dan pemadaman minimum sesuai regulasi gedung tinggi lokal (umumnya 120 menit). 2) Pastikan semua kabel di jalur darurat memiliki sertifikat uji ketahanan api (bukan sekadar flame retardant biasa). 3) Pastikan klem penyangga kabel di shaft juga tahan api (bukan klem plastik nilon yang meleleh). 4) Jadwalkan pengujian perpindahan beban ke genset bulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan pengikat kabel nilon (cable ties) pada kabel FRC di langit-langit akan membuat kabel jatuh saat terbakar; oleh sebab itu seluruh klem jalur darurat wajib berbahan logam tahan panas. Latihan: Bedakan makna `flame retardant` (tahan rambat api) dengan `fire resistant` (tetap berfungsi saat terbakar).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail uji sertifikasi laboratorium kabel dan material tahan api diulas lanjut pada konteks proteksi kebakaran Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan kepastian daya darurat dan berlanjut langsung ke proteksi pasif kebakaran shaft di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyama-artikan kabel NYY berlapis pelindung `flame retardant` sebagai kabel tahan api yang boleh dipakai untuk feeder pompa kebakaran.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi Jalur Daya Alternatif untuk Fasilitas Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kriteria pengujian perpindahan sumber dan ketahanan jalur ganda pada gedung rumah sakit, bandara, atau pusat data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang skenario uji simulasi pemadaman total (blackout test) untuk memverifikasi riser layanan keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur uji perpindahan PLN → Genset → PLN (open/closed transition); pengukuran waktu alih aktual menggunakan stopwatch/logger (verifikasi ≤ 15 s sesuai kelas 15 SNI 0225-5-56); konfirmasi seluruh lampu evakuasi, pompa, dan alarm tetap aktif saat simulasi; pencatatan laporan saksi. Sumber: BSN (2020), SNI 0225-5-56.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blackout Test (simulasi padam total), Open Transition (putus dulu baru sambung), Closed Transition (transfer sinkron tanpa kedip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Informasikan jadwal uji simulasi kepada seluruh penghuni dan dinas keamanan. 2) Putus pasokan utama PLN pada pemutus masuk gedung. 3) Catat jeda waktu hingga genset mencapai tegangan/frekuensi stabil dan ATS menutup ke riser esensial. 4) Periksa fisik operasional pompa, fan tangga darurat, dan pencahayaan koridor selama minimal 30 menit uji beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Simulasi blackout di gedung perkantoran 25 lantai membuktikan genset mengambil alih beban keselamatan dalam 11,4 detik — memenuhi target maksimum 15 detik, namun satu damper tekanan tangga gagal membuka karena lupa tersambung ke SDP-E. Latihan: Susun 4 kriteria lulus untuk pengujian simulasi pemadaman total pada gedung rumah sakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji coba tidak boleh mengganggu alat penunjang hidup pasien aktif tanpa backup baterai/UPS dan izin direktur medis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keandalan feeder layanan keselamatan Bab 13.A–E dengan protokol verifikasi akhir Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda simulasi blackout nyata bertahun-tahun karena takut mengganggu kenyamanan tenant hingga kegagalan ATS baru terungkap saat kebakaran asli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Proteksi Kebakaran Shaft Listrik dan Firestopping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencegahan penjalaran api dan asap melalui celah vertikal shaft elektrik sesuai Permen PU No. 26/PRT/M/2008 dan standar internasional sistem firestop.</p>
  <details>
  <summary><h3>A. Ketentuan Permen PU No. 26/PRT/M/2008 untuk Shaft</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan dasar hukum Indonesia terkait kompartemenisasi kebakaran bangunan gedung dan peran vital penyekatan bukaan utilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip kompartemenisasi tahan api vertikal pada desain dan inspeksi ruang shaft listrik.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan lingkup Permen PU No. 26/PRT/M/2008 (diterbitkan 30 Desember 2008) tentang Persyaratan Teknis Sistem Proteksi Kebakaran pada Bangunan Gedung dan Lingkungan; konsep penyekatan bukaan vertikal guna mencegah efek cerobong (chimney/stack effect); koordinasi dengan rating tahan api dinding dan pelat lantai. Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TKA (Tingkat Ketahanan Api dalam jam/menit), Kompartemen Kebakaran (ruang terbatas yang menahan rambat api), Efek Cerobong (tarikan udara panas ke atas di shaft terbuka).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa rating TKA pelat lantai dan dinding shaft pada dokumen proteksi kebakaran proyek (umumnya 120 menit untuk gedung tinggi). 2) Pastikan setiap penetrasi busway, kabel, atau konduit menembus pelat lantai memiliki sistem penyekat dengan TKA setara atau lebih tinggi. 3) Hindari menyisakan celah udara terbuka di sekitar tepi bukaan pelat. 4) Dokumentasikan setiap titik penetrasi pada peta firestop gedung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pelat lantai menara kantor memiliki TKA 2 jam, maka bukaan riser listrik di lantai 1 hingga lantai 25 wajib disegel penuh memakai rakitan firestop beruji TKA minimal 2 jam agar api lantai 4 tidak melompat ke lantai 5–25. Latihan: Jelaskan mengapa efek cerobong pada shaft listrik terbuka jauh lebih cepat menyebarkan asap beracun dibanding api itu sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada integritas proteksi pasif di jalur listrik; perancangan sistem pemadam otomatis sprinkler/gas FM-200 dibahas oleh spesialis proteksi kebakaran.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat persyaratan pemisahan fisik Bab 13.B dengan perlindungan struktur antar-lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan lubang bekas pengecoran pelat lantai di sekeliling kabel feeder terbuka begitu saja setelah kabel selesai ditarik.</p>
  </details>

  <details>
  <summary><h3>B. Fire Barrier Internal Busway dan Penyekat Rak Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan titik pemasangan penghalang api internal maupun eksternal pada lintasan busway dan tray vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi wajib fire barrier di dalam dan di luar selubung busway serta rak kabel.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan penghalang api internal pabrik (internal fire barrier pada bodi busway) dengan penyegel celah eksternal di antara bodi busway dan beton lantai; penggunaan papan wol mineral berlapis mastic di atas bukaan rak kabel; perhatian terhadap derating panas kabel di area tersekat. Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal Fire Barrier (sekat tahan api di dalam selubung busway), F-Rating (ketahanan api struktural), T-Rating (batas kenaikan suhu sisi seberang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pesan segmen lurus busway dengan opsi `internal fire barrier` tepat di segmen yang akan menembus pelat lantai. 2) Pastikan posisi sekat internal sejajar dengan tebal pelat beton lantai. 3) Untuk kabel, segel seluruh rongga antar-kabel dan tepi rak memakai sistem teruji. 4) Evaluasi apakah penyegelan tebal menurunkan pembuangan panas kabel lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panduan busway daya tinggi, aksesori fire barrier internal dipasang pada setiap penembusan kompartemen lantai sehingga nyala api tidak merambat melalui celah udara di dalam casing aluminium busway. Latihan: Identifikasi dua jalur rambat api berbeda pada sebuah shaft yang dilintasi busway vertikal.</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi uji laboratorium material firestop (seperti UL 1479 atau EN 1366-3) harus diverifikasi pada lembar data resmi pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan spesifikasi konstruksi busway Bab 7.C dengan kepatuhan kompartemenisasi Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menutup celah beton di sekeliling bagian luar busway sambil melupakan bahwa rongga di dalam selubung busway tidak diberi sekat api internal.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Bahan Firestop dan Penyekat Asap</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan material firestop standar agar sesuai dengan jenis penetrasi (kabel padat, konduit, atau busway).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis material firestop (sealant intumescent, mortar, pillow, atau collar) sesuai kebutuhan modifikasi masa depan.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik firestop sealant intumescent (mengembang saat terkena panas); firestop mortar untuk bukaan besar permanen; firestop pillow/bag untuk rak kabel yang sering ditambah/dimodifikasi; firestop collar untuk konduit PVC yang meleleh saat terbakar; persyaratan penahan asap dingin (L-rating). Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Intumescent (mengembang saat dipanaskan), Mortar Firestop (semen ringan tahan api), Pillow/Bag (bantal tahan api bongkar-pasang), L-Rating (batas kebocoran asap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi jenis penetrasi: statis (busway/kabel tetap) atau dinamis (rak kabel yang akan sering ditambah kabel). 2) Pilih mortar + board untuk bukaan besar busway, dan pillow/re-enterable putty untuk rak kabel dinamis. 3) Wajibkan pemasangan collar intumescent pada setiap pipa konduit PVC penembus lantai. 4) Verifikasi kecocokan sistem dengan ketebalan pelat dan jarak tepi kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Celah bukaan 800 mm × 400 mm untuk rak kabel feeder yang berpotensi ditambah 2 tahun lagi sebaiknya ditutup dengan firestop board atau firestop pillow agar tidak perlu dibobok saat penarikan kabel baru. Latihan: Tentukan bahan firestop yang paling tepat untuk: (a) 1 busway permanen, (b) 3 pipa konduit PVC 50 mm, (c) tray kabel campuran yang aktif dimodifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mencampur bahan busa poliuretan (PU foam) kuning biasa yang mudah terbakar sebagai pengganti sealant tahan api bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas teknis pelaksanaan dari prinsip kompartemenisasi Bab 14.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan semen cor biasa atau gypsum non-sertifikasi yang retak saat kabel memuai dan tidak mampu menahan asap dingin.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Pemasangan Kabel Tahan Api di Jalur Evakuasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan pemasangan mekanis kabel tahan api (FRC) di luar dan di dalam shaft agar kinerjanya sesuai uji standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keutuhan jalur kabel FRC mulai dari klem, penyangga logam, kotak sambung, hingga radius tekukan.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan sistem terpadu (kabel FRC tidak boleh disambung memakai terminal plastik standar); penggunaan klem/gantungan baja yang teruji tahan panas; pemisahan fisik terhadap pipa lain yang berpotensi jatuh saat kebakaran; inspeksi visual sebelum penutupan plafon. Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FRC (Fire-Resistant Cable), Junction Box Tahan Api (berbahan baja dengan terminal keramik), Clamping Interval (jarak klem baja).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa kabel FRC tidak menggunakan sambungan di tengah jalur jika tidak mutlak perlu. 2) Bila wajib disambung, gunakan kotak sambung tahan api berterminal keramik. 3) Pastikan jarak klem logam di sepanjang jalur horizontal/vertikal mengikuti rekomendasi uji (umumnya ≤ 300–450 mm). 4) Lakukan dokumentasi foto sebelum jalur ditutup gypsum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur kabel FRC 4×16 mm² ke pompa jokey melewati area parkir bawah tanah; seluruh gantungan rak kabel memakai rod baja galvanis terjangkur kuat ke beton dan tidak menempel pada pipa sprinkler plastik. Latihan: Susun daftar periksa 5 poin inspeksi jalur kabel tahan api sebelum dilakukan pengujian komisioning.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kimia bakar kabel di laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kriteria ketahanan operasi darurat Bab 13.E pada tahap inspeksi konstruksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel FRC mahal tetapi menumpunya pada rangka plafon aluminium ringan yang langsung roboh pada menit ke-10 kebakaran.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan Integritas Tahan Api Pasca Modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kualitas penyekatan api shaft tidak bocor setelah bertahun-tahun renovasi dan penambahan kabel tenant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem izin kerja penetrasi (penetration permit) dan label pelacakan firestop di tiap lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko terbesar pada gedung beroperasi: kontraktor TI/internet melubangi firestop untuk menarik kabel UTP/fiber lalu membiarkannya terbuka; pemberian stiker identitas firestop (nomor sistem, tanggal, pemasang); audit tahunan bukaan shaft lantai. Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008; IEC 60331.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penetration Permit (izin kerja melubangi dinding/pelat tahan api), Firestop Log (buku catatan titik sekat api gedung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang stiker identifikasi di samping setiap rakitan firestop di dalam shaft (cantumkan kode sistem dan rating jam). 2) Wajibkan setiap kontraktor luar (telco, CCTV, tenant) mengurus izin kerja sebelum menembus dinding shaft. 3) Wajibkan penutupan ulang dengan material sejenis dalam 1×24 jam setelah penarikan selesai. 4) Lakukan audit visual seluruh lantai minimal setahun sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tim fasilitas menemukan 3 lubang seukuran kepalan tangan di segel firestop lantai 7 akibat penarikan kabel fiber optik penyewa; lubang langsung ditutup dengan sealant intumescent terakreditasi dan dicatat pada Firestop Log. Latihan: Tulis klausul singkat 3 kalimat untuk aturan izin kerja kontraktor tenant terkait bukaan shaft elektrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup aspek proteksi kebakaran pasif; pemeliharaan rutin elektrikal menyeluruh dibahas pada Bab 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan integritas kebakaran Bab 14.A–D dengan disiplin pengelolaan fasilitas Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan vendor telekomunikasi menarik kabel tambahan menembus segel api tanpa mewajibkan penyegelan kembali yang terverifikasi.</p>
  </details>

  <details>
  <summary><h3>F. Pengawasan Mutu dan Pemotretan Bukti Firestop Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar dokumentasi foto sebelum-selama-sesudah pemasangan sekat api agar dapat diverifikasi inspektor keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol QA/QC visual untuk setiap titik penetrasi firestop di dalam shaft vertikal gedung.</p>
  <h4>Poin bahasan</h4>
  <p>Pengambilan foto tiga tahap (kondisi bukaan kosong + kerangka, pemasangan bahan wol mineral/collar, hasil akhir berlabel); pencocokan ketebalan bahan terhadap lembar instalasi UL/EN; pemetaan nomor titik firestop pada denah lantai; penyimpanan bukti untuk pemeriksaan dinas pemadam kebakaran. Sumber: Kementerian PU RI (2008), Permen PU No. 26/PRT/M/2008.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>QA/QC (Quality Assurance / Quality Control), Penetrasi ID (nomor unik tiap lubang tembus lantai), Foto Bukti 3 Tahap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Berikan nomor unik tiap penetrasi shaft (misal `FS-L05-E1-01` untuk Lantai 5, Shaft E1, lubang 1). 2) Foto bukaan sebelum ditutup untuk membuktikan kedalaman dan kebersihan permukaan beton. 3) Foto proses penempatan bahan pengisi serta tebal sealant. 4) Foto hasil akhir setelah stiker identifikasi terpasang dan tautkan ke tabel Firestop Log.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat inspeksi laik fungsi dinas pemadam kebakaran, manajemen gedung langsung menampilkan 120 pasang foto bukti tiga tahap dari 20 lantai sehingga seluruh sistem firestop diterima tanpa pembongkaran ulang. Latihan: Sebutkan 3 informasi wajib yang harus tampak jelas pada foto tahap akhir sebuah titik firestop.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ketahanan bakar aktual (furnace test) hanya dilakukan di laboratorium tersertifikasi, bukan di lapangan proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kepatuhan jangka panjang Permen PU No. 26/PRT/M/2008 dari Bab 14.A dan pemeliharaan Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menutup permukaan firestop dengan pelat penutup kosmetik atau plesteran cat tanpa menyimpan bukti ketebalan material di bawahnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Koordinasi Arus Gangguan dan Selektivitas Riser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perilaku arus hubung singkat sepanjang riser gedung tinggi dan cara menyelaraskan proteksi hulu-hilir agar gangguan di satu lantai tidak memadamkan seluruh bangunan.</p>
  <details>
  <summary><h3>A. Arus Hubung Singkat di SDP Lantai Bawah versus Atas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana impedansi riser secara alami meredam besarnya arus gangguan di lantai-lantai atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus hubung singkat tiga fasa prospektif di lantai dasar (dekat trafo) dan di SDP lantai teratas.</p>
  <h4>Poin bahasan</h4>
  <p>Peran impedansi trafo distribusi sebagai sumber arus hubung singkat maksimum; perhitungan akumulasi impedansi seri kabel/busway pada riser; dampak besarnya I_k terhadap pemilihan rating kA (Icu) pemutus arus di tiap lantai; penghematan rating kA yang rasional di zona atas. Sumber: IEC 60909; IEEE Std 141 (Red Book); BSN (2020), SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I_k3 (arus hubung singkat 3 fasa simetris dalam kA), Z_trafo (impedansi trafo), Z_riser (impedansi jalur feeder), U_0 = V_LL / √3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung impedansi sumber/trafo Z_trafo = (u_k% / 100) × (V_LL² / S_trafo). 2) Tambahkan impedansi riser Z_riser = (R_riser + jX_riser) sampai ke simpul SDP lantai yang ditinjau. 3) Hitung arus hubung singkat I_k3 = (c × V_LL) / (√3 × |Z_total|) dengan faktor tegangan c (umumnya 1,05 untuk perhitungan maksimum IEC 60909). 4) Pastikan Icu pemutus ≥ I_k3 di titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 1.600 kVA (400 V, u_k = 6%) memiliki Z_trafo = 0,06 × 0,1 = 0,006 Ω (I_k3 di MDP ≈ 38,5 kA tanpa impedansi jaringan PLN). Pada SDP lantai 20 yang terhubung melalui busway dengan Z_riser ≈ 0,008 Ω, I_k3 turun menjadi sekitar 16–18 kA. Latihan: Hitung arus hubung singkat 3 fasa di MDP dari trafo 1.000 kVA (400 V, u_k = 5%).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail asimetris dan kontribusi motor induksi besar merujuk penuh pada standar IEC 60909 / IEEE Std 141.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan data R dan X riser dari Bab 6.A untuk analisis keselamatan gangguan hubung singkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB 4,5 kA atau 6 kA di sub-panel lantai dasar yang berada tepat di sebelah MDP dengan arus hubung singkat > 25 kA.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Impedansi pada Busway versus Kabel Panjang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa tinggi arus hubung singkat yang masih bertahan di lantai atas saat memakai busway dibanding kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi trade-off antara susut tegangan rendah pada busway dan konsekuensi rating Icu tap-off box.</p>
  <h4>Poin bahasan</h4>
  <p>Busway sandwich memiliki reaktansi X yang jauh lebih rendah daripada kabel panjang sehingga I_k di lantai atas tetap relatif tinggi; kebutuhan memeriksa rating Icu MCCB di dalam kotak tap-off; risiko salah memilih MCCB murah di lantai atas tanpa perhitungan. Sumber: IEC 60909; IEEE Std 141 (Red Book); BSN (2020), SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Icu (Ultimate Short-Circuit Breaking Capacity), Ics (Service Short-Circuit Breaking Capacity), kA rating.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan data R dan X per meter dari katalog busway dan bandingkan dengan kabel paralel sekelas. 2) Hitung I_k3 di tap-off lantai tengah dan lantai teratas. 3) Pilih rating Icu/Ics pemutus di tap-off box dengan margin aman di atas I_k3. 4) Dokumentasikan nilai I_k3 minimum dan maksimum di diagram riser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gedung 15 lantai, jalur kabel 70 m dapat menurunkan arus gangguan dari 35 kA menjadi 11 kA, sedangkan busway sandwich impedansi rendah mungkin masih menghantarkan 20 kA di lantai 15 sehingga kotak tap-off wajib memakai MCCB minimal 25 kA atau 36 kA. Latihan: Bandingkan risiko pemilihan MCCB 15 kA di lantai 15 untuk kedua teknologi riser tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode cascading/back-up protection antara pemutus hulu-hilir memerlukan tabel resmi teruji dari satu pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keunggulan susut tegangan busway Bab 7.B dengan kebutuhan proteksi hubung singkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan lantai paling atas selalu memiliki arus hubung singkat sangat kecil tanpa memverifikasi impedansi rendah busway.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Selektivitas Kurva Waktu-Arus (TCC)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemutus arus terdekat ke titik gangguan bekerja lebih dulu dibanding pemutus utama riser atau MDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menyelaraskan koordinasi waktu-arus antara pemutus utama MDP, pemutus tap-off, dan pemutus SDP lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep selektivitas total vs parsial; pemisahan setelan L (long-time/overload), S (short-time/delay), dan I (instantaneous) pada MCCB/ACB elektronik; selektivitas berbasis energi (energy selectivity) dan berbasis waktu (time grading); target meminimalkan dampak pemadaman. Sumber: IEC 60909; IEEE Std 141 (Red Book); BSN (2020), SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TCC (Time-Current Characteristic curve), LSI (Long-time, Short-time, Instantaneous), I_s (limit selektivitas dalam kA), Δt (jeda waktu koordinasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun urutan gawai proteksi dari hilir ke hulu (misal MCB 16 A → MCCB SDP 160 A → ACB MDP 1.600 A). 2) Pastikan rasio rating arus nominal cukup untuk beban lebih. 3) Berikan jeda waktu (Δt ≈ 0,1–0,25 s) pada zona short-time agar pemutus hilir sempat memutus gangguan sebelum hulu bereaksi. 4) Plot kurva bersama dan periksa agar tidak ada perpotongan di bawah I_k maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat terjadi hubung singkat 4 kA di salah satu stopkontak lantai 8, MCB lantai 8 trip instan dalam < 20 ms sementara ACB 1.600 A di MDP disetel short-time delay 0,2 s sehingga 19 lantai lain tidak mengalami pemadaman. Latihan: Identifikasi 3 penyebab umum mengapa pemutus utama MDP ikut trip saat terjadi gangguan di lantai cabang.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi kurva relai jaringan tegangan menengah 20 kV masuk pada rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas dasar koordinasi MCB sirkit akhir Buku 10 ke hierarki riser dan MDP.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel fungsi instantaneous (I) terlalu rendah pada ACB utama MDP sehingga setiap gangguan kecil di lantai cabang langsung memadamkan seluruh gedung.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Daya Tahan Hubung Singkat Icw/Ipk Busway</h3></summary>
  <p><strong>Catatan:</strong> Menjamin integritas mekanis dan termal selubung serta batang konduktor busway saat menahan arus gangguan singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kesesuaian nilai Icw dan Ipk busway terhadap arus gangguan maksimum gedung beserta waktu tunda proteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Icw (arus tahan singkat RMS selama umumnya 1 detik) dan Ipk (arus puncak dinamis yang menguji gaya elektromagnetik antar-batang); syarat mutlak Icw ≥ I_k selama waktu pemutusan gawai hulu; risiko busway melengkung akibat gaya tolak-menolak saat gangguan. Sumber: IEC 60909; IEEE Std 141 (Red Book); BSN (2020), SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Icw (rated short-time withstand current, kA / 1 s), Ipk (rated peak withstand current, kA peak), Faktor puncak n (biasanya 2,0–2,2× Icw).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dapatkan nilai I_k3 di pangkal busway (biasanya di dekat MDP) dan arus puncak simetris/asimetrisnya. 2) Periksa durasi tunda waktu (t_delay) pada ACB hulu riser. 3) Pastikan nilai energi termal yang ditahan busway Icw² × 1 s ≥ I_k3² × t_delay. 4) Verifikasi Ipk busway melebihi puncak arus gangguan pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busway 1.600 A memiliki rating Icw = 50 kA selama 1 detik dan Ipk = 110 kA. Bila dipasang pada MDP dengan I_k3 = 42 kA dan waktu tunda ACB 0,3 detik, busway tersebut aman secara termal maupun mekanis. Latihan: Hitung apakah busway Icw = 30 kA/1 s aman menerima gangguan I_k3 = 38 kA dengan pemutusan ACB 0,5 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail mekanisme konstruksi klem pengikat internal busbar berada pada tanggung jawab pabrikan sesuai IEC 61439-6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kriteria pemilihan sertifikasi busway Bab 7.A dengan analisis gangguan riil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pemutus tunda waktu 1 detik di hulu busway kecil yang tidak memiliki rating Icw memadai untuk arus hubung singkat MDP.</p>
  </details>

  <details>
  <summary><h3>E. Pencegahan Tripping Beruntun Antar-Lantai</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi masalah pemadaman massal akibat gangguan tanah atau ketidakcocokan sensitivitas proteksi sepanjang riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan koordinasi waktu dan sensitivitas proteksi arus sisa/gangguan tanah pada SDP dan MDP.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya pemakaian RCCB 30 mA tunggal sebagai sakelar masuk SDP lantai (memicu nuisance tripping karena akumulasi arus bocor peralatan TI); pemakaian tipe S (selektif/tunda) di hulu 300 mA dibanding 30 mA di sirkit akhir; pencatatan riwayat trip. Sumber: IEC 60909; IEEE Std 141 (Red Book); BSN (2020), SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RCCB Tipe S (selektif/time-delayed), I_Δn (sensitivitas arus sisa dalam mA), Earth Leakage Accumulation (akumulasi arus bocor alami).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan RCCB/RCBO 30 mA khusus di tingkat sirkit akhir stopkontak/area basah. 2) Di pangkal SDP lantai, bila proteksi kebocoran tanah diperlukan, gunakan tipe S (tunda waktu) dengan sensitivitas 300 mA atau lebih besar. 3) Hindari memasang dua gawai 30 mA tanpa jeda waktu secara seri. 4) Ukur arus bocor normal lantai saat seluruh komputer hidup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lantai kantor dengan 60 PC menghasilkan arus bocor filter EMI gabungan sekitar 25–40 mA; jika pintu masuk SDP dipasang RCCB 30 mA, panel akan terus trip secara acak meski tidak ada kerusakan kabel. Latihan: Rancang hierarki sensitivitas dan tunda waktu arus sisa dari sirkit stopkontak lantai ke SDP.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail instalasi grounding dan ELCB 30 mA rumah tinggal telah tuntas dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi dasar penataan pembumian riser yang aman di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang perangkat proteksi arus sisa ber-rating 30 mA instan pada feeder utama lantai yang melayani puluhan catu daya elektronik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Sistem Pembumian dan Ikatan Ekuipotensial Riser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan desain jalur konduktor proteksi (PE) sepanjang riser vertikal gedung bertingkat agar tegangan sentuh aman dan gangguan tanah tersalurkan cepat.</p>
  <details>
  <summary><h3>A. Penyaluran Konduktor Proteksi (PE) Sepanjang Riser</h3></summary>
  <p><strong>Catatan:</strong> Menentukan metode penghantaran konduktor pembumian dari terminal pembumian utama basement ke seluruh lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi jalur PE vertikal (kabel inti khusus, batang PE busway, atau casing aluminium teruji) sesuai standar.</p>
  <h4>Poin bahasan</h4>
  <p>Peran jalur PE sebagai jalan balik arus gangguan tanah agar gawai proteksi arus lebih bekerja cepat; perbandingan memakai selubung logam busway (housing as PE sesuai IEC 61439-6) vs menambahkan batang tembaga internal 50% PE; sambungan jembatan pembumian di tiap joint block. Sumber: BSN (2020), SNI 0225-5-54; IEC 60364-5-54.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MET (Main Earthing Terminal), PE (Protective Earth), CPC (Circuit Protective Conductor), TN-S / TN-C-S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kontinuitas elektrik MET di ruang MDP terhubung ke tiap segmen riser tanpa putus. 2) Untuk busway, verifikasi uji kontinuitas dan rating ketahanan termal jalur PE pada sertifikat IEC 61439-6. 3) Untuk kabel feeder, tarik konduktor PE sejajar di dalam selubung atau berdempetan di rak yang sama agar impedansi loop gangguan rendah. 4) Tandai dengan warna kuning-hijau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busway riser 1.600 A dilengkapi batang PE internal 50% (Cu) ditambah casing aluminium yang terhubung melalui baut khusus di tiap joint block, memberikan jalur impedansi sangat rendah ke terminal tanah MDP. Latihan: Jelaskan mengapa memisahkan jalur kabel PE di shaft yang berbeda dari kabel fasa akan menaikkan impedansi gangguan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan tahanan elektroda batang/pelat tanah dan ELCB rumah tinggal telah dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kepastian pemutusan arus gangguan Bab 15 dengan jalur balik gangguan tanah yang andal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kabel feeder fase baru di rak kabel vertikal tanpa menyertakan konduktor PE dan hanya berharap pada sambungan baut rak cat-powder-coat.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan Penampang Konduktor PE pada Feeder Besar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel baku dan metode adiabatik untuk menentukan ukuran konduktor PE sesuai luas penampang kabel fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan luas penampang konduktor PE minimum berdasarkan SNI 0225-5-54:2020.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan baku SNI 0225-5-54 (IEC 60364-5-54): S_fasa ≤ 16 mm² (S_PE = S_fasa); 16 < S_fasa ≤ 35 mm² (S_PE = 16 mm²); S_fasa > 35 mm² (S_PE = S_fasa / 2 bila material sama); penyesuaian faktor konduktivitas bila material PE berbeda dari fasa (misal fasa Al, PE Cu). Sumber: BSN (2020), SNI 0225-5-54; IEC 60364-5-54.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_PE (penampang konduktor proteksi), S_L (penampang konduktor fasa), Tabel 54.2 SNI 0225-5-54.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil luas penampang total fasa per sirkit feeder (termasuk jumlah kabel paralel!). 2) Terapkan aturan praktis Tabel 54.2 bila material sama. 3) Lakukan cek verifikasi adiabatik S_PE ≥ (I_k,EF × √t) / k untuk memastikan PE tidak meleleh sebelum pemutus trip. 4) Bulatkan ke ukuran standar kabel yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Feeder paralel 2×(3×1C 240 mm² Cu XLPE) memiliki luas fasa total 480 mm²; maka ukuran minimum konduktor PE tembaga paralelnya ialah 2×120 mm² = 240 mm² (50% dari total penampang fasa). Latihan: Tentukan ukuran minimum konduktor PE tembaga untuk feeder tunggal Cu 185 mm² dan untuk feeder 3×1C 150 mm² Cu.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus khusus penggabungan konduktor PEN (sistem TN-C) tidak digunakan pada jalur internal setelah MDP gedung modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip ketahanan termal I²t Bab 5.E khusus pada jalur konduktor pembumian riser.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang hanya satu kabel PE 50 mm² untuk menyertai feeder paralel 4×240 mm² (960 mm² total per fasa) sehingga PE jauh di bawah syarat standar.</p>
  </details>

  <details>
  <summary><h3>C. Ikatan Ekuipotensial Tambahan pada Rangka Shaft</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan beda potensial berbahaya antar-bagian logam terbuka di dalam ruang shaft vertikal gedung tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh bagian konduktif asing di dalam ruang listrik lantai yang wajib dihubungkan ke terminal ekuipotensial.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi bagian konduktif eksternal (rak kabel baja, tangga servis, pintu besi ruang shaft, pipa air/sprinkler yang melintas dekat); pemasangan jumper tembaga fleksibel di sambungan rak kabel (cable tray bonding); pencegahan loncatan bunga api saat gangguan tanah atau sambaran petir. Sumber: BSN (2020), SNI 0225-5-54; IEC 60364-5-54.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Supplementary Equipotential Bonding (ikatan ekuipotensial tambahan), EBB (Earthing Bonding Bar), ECP (Extraneous Conductive Part).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang bar ekuipotensial (EBB) di ruang panel/shaft tiap lantai. 2) Hubungkan seluruh segmen rak kabel baja, rangka lemari SDP, dan struktur tangga logam ke EBB memakai kabel kuning-hijau (umumnya ≥ 6–10 mm² Cu untuk ikatan lokal atau sesuai standar). 3) Pasang kabel jumper di setiap sambungan tray yang dicat. 4) Verifikasi tahanan ikatan dengan micro-ohmmeter/continuity tester.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua segmen cable ladder baja yang dicat disambung hanya dengan pelat baut; cat isolasi menghambat kontinuitas sehingga wajib ditambahkan jumper braid tembaga 16 mm² melintasi tiap sambungan. Latihan: Sebutkan 4 benda logam non-listrik di dalam ruang listrik lantai 10 yang harus terikat ke bar pembumian lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan terminasi penangkal petir eksternal dan down conductor diulas pada rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kontinuitas jalur PE Bab 16.A demi keselamatan teknisi yang bekerja di ruang shaft.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan segmen rak kabel dan pintu baja ruang panel terisolasi oleh cat tanpa ikatan tembaga menuju terminal tanah.</p>
  </details>

  <details>
  <summary><h3>D. Eliminasi Arus Sirkulasi pada Selubung Kabel Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemanasan tak terduga dan rugi daya akibat arus induksi pada selubung logam (armor) kabel inti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tata cara pembumian pelindung/armor kabel daya berinti tunggal agar terhindar dari arus pusar.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya pemakaian kabel ber-armor baja (SWA) untuk inti tunggal 1C di arus AC tinggi; pemilihan armor non-magnetik aluminium (AWA) untuk kabel 1C; opsi single-point bonding vs both-end bonding pada jalur paralel; penggunaan gland pelat non-magnetik (aluminium/kuningan) saat masuk SDP. Sumber: BSN (2020), SNI 0225-5-54; IEC 60364-5-54.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>AWA (Aluminium Wire Armour), SWA (Steel Wire Armour), Eddy Current (arus pusar), Gland Plate (pelat masuk kabel di panel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk kabel daya 1C arus besar, pastikan material armor bersifat non-magnetik (AWA) atau tanpa armor di dalam tray tertutup. 2) Gunakan pelat masuk kabel (gland plate) berbahan kuningan/aluminium pada panel besi untuk memotong jalur fluks magnetik. 3) Bila menggunakan single-point bonding untuk memotong arus sirkulasi, verifikasi batas tegangan ujung terbuka agar aman sentuh. 4) Jaga jarak simetri antar-fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel 1C 300 mm² inti tunggal yang masuk ke pelat baja biasa MDP melalui lubang terpisah dapat memanaskan pelat baja hingga > 90 °C akibat arus pusar; mengganti pelat baja dengan aluminium atau memotong slot celah (slotting) menghilangkan panas tersebut. Latihan: Jelaskan mengapa kabel inti tunggal AC 50 Hz dilarang memakai armor kawat baja (SWA).</p>
  <h4>Batas Cakupan</h4>
  <p>Transposisi cross-bonding rumit pada kabel tegangan ekstra tinggi (> 66 kV) tidak menjadi bahasan buku gedung tegangan rendah ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konfigurasi kabel paralel Bab 4.C dengan detail fisik pemutusan kerugian induksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik empat kabel inti tunggal 240 mm² melalui empat lubang bundar terpisah pada pelat dinding panel baja karbon solid.</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi Pembumian Lokal Sub-Panel Lantai</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan aturan pemisahan ketat antara busbar Netral (N) dan busbar Pembumian (PE) di seluruh sub-panel lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa ikatan N-PE hanya terjadi satu kali di hulu (MDP/trafo) dan tidak pernah diulang di SDP.</p>
  <h4>Poin bahasan</h4>
  <p>Konsekuensi bahaya bila N dan PE disatukan kembali di SDP lantai (arus balik beban mengalir melalui rak kabel dan rangka bangunan, menyebabkan gangguan elektromagnetik dan trip acak pada RCD); pengujian kontinuitas dan loop impedance (Zs) di lantai teratas. Sumber: BSN (2020), SNI 0225-5-54; IEC 60364-5-54.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Busbar N (terisolasi dari rangka panel), Busbar PE (terhubung langsung ke bodi panel), Z_s (impedansi loop gangguan tanah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan busbar N di setiap SDP, LP, dan PP berdiri di atas isolator dan tidak menyentuh bodi logam. 2) Pastikan busbar PE terikat mantap ke bodi logam dan terhubung ke riser PE. 3) Periksa dengan multimeter atau clamp meter arus bocor saat komisioning bahwa tidak ada arus beban mengalir di kabel PE riser. 4) Catat nilai Z_s di sub-panel terjauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi renovasi salah menyambungkan kabel netral lampu koridor ke terminal PE di LP lantai 5 sehingga mengakibatkan arus 6 A beredar terus-menerus di rangka gedung dan memicu tripping RCBO. Latihan: Bagaimana cara mendiagnosis secara cepat apakah terminal N dan PE terhubung silang di suatu SDP lantai?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16; prosedur pengukuran pengujian komisioning loop impedance dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat integritas sistem pembumian TN-S sejak MDP sampai ke setiap sub-panel lantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan terminal netral dengan rangka logam SDP menggunakan seutas kabel jumper karena mengira makin banyak titik grounding makin aman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Metering, Sub-Metering Tenant, dan Efisiensi Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan desain sistem pengukuran energi (kWh) terdistribusi per lantai dan penyewa serta penerapannya untuk menekan rugi daya gedung sesuai SNI 0225-8-1:2020.</p>
  <details>
  <summary><h3>A. Arsitektur Sub-Metering per Lantai dan Penyewa</h3></summary>
  <p><strong>Catatan:</strong> Merancang titik pengukuran konsumsi energi yang transparan untuk kebutuhan penagihan penyewa maupun pemantauan utilitas gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan hierarki sub-meter dari MDP, per kategori fungsi (HVAC, penerangan, lift), hingga meter individu tenant.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan meter utilitas bersama (common area) vs ruang sewa (tenant); pemasangan sub-meter langsung di ruang listrik lantai atau kotak tap-off; kepatuhan kelas akurasi meter (misal Kelas 0,5S atau Kelas 1 untuk penagihan internal); integrasi protokol Modbus/BACnet ke BMS. Sumber: BSN (2020), SNI 0225-8-1:2020 (IEC 60364-8-1); IEC 62053-21/22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BMS (Building Management System), PM (Power Meter digital), kWh Meter, Kelas Akurasi 0,5S/1,0 (IEC 62053-21/22).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan seluruh titik batas kepemilikan beban (penyewa vs pengelola gedung). 2) Pasang power meter di tiap SDP lantai dan meter khusus untuk zona beban besar seperti chiller atau pompa. 3) Gunakan kabel komunikasi berpelindung (twisted pair RS-485) yang ditarik terpisah dari kabel daya riser. 4) Tetapkan kode alamat (node ID) unik untuk setiap meter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara kantor 20 lantai memasang 1 power meter utama di MDP, 4 meter beban utilitas sentral, dan 40 sub-meter (2 tenant per lantai) yang terhubung dalam jaringan daisy-chain RS-485 ke server BMS. Latihan: Tentukan berapa banyak sub-meter minimal untuk gedung ritel 4 lantai yang masing-masing punya 1 koridor umum dan 3 tenant besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan kontrak sewa, penentuan tarif komersial, dan sistem peranti lunak billing properti bukan cakupan teknis buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pemisahan fungsi panel Bab 11.C untuk menghasilkan data konsumsi energi yang akurat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kabel komunikasi RS-485 power meter berdampingan tanpa sekat di rak kabel daya tinggi sehingga data pembacaan BMS sering korup/error.</p>
  </details>

  <details>
  <summary><h3>B. Integrasi CT dan Meter Digital di Tap-Off atau SDP</h3></summary>
  <p><strong>Catatan:</strong> Memastikan akurasi pengukuran dengan memasang transformator arus (CT) yang tepat rasio, polaritas, dan kelasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rasio CT yang sesuai terhadap beban lantai serta menerapkan prosedur keselamatan sekunder CT.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan rasio primer CT mendekati arus puncak panel (hindari rasio jauh terlalu besar yang menurunkan akurasi beban ringan); penandaan arah arus P1→P2 (sumber ke beban); kewajiban pemakaian blok uji/shorting block agar sekunder CT tak pernah terbuka saat bertegangan; penggunaan split-core CT untuk retrofit. Sumber: BSN (2020), SNI 0225-8-1:2020 (IEC 60364-8-1); IEC 62053-21/22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CT (Current Transformer), P1–P2 (polaritas primer), S1–S2 (terminal sekunder 5 A atau 1 A), Burden (beban maksimum dalam VA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan arus desain feeder lantai dan pilih rasio CT standar terdekat (misal arus 160 A → CT 200/5 A). 2) Pastikan orientasi pemasangan S1–S2 dan arah P1 menuju sumber (MDP/busway). 3) Hitung panjang kabel sekunder agar impedansi beban tidak melampaui rating burden VA CT. 4) Sediakan test terminal block yang dapat men-short sekunder CT saat kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika SDP berarus 120 A dipasang CT 800/5 A, arus sekunder saat beban rendah (20 A) hanyalah 0,125 A sehingga akurasi pembacaan meter menurun drastis; memilih CT 150/5 A memberi akurasi jauh lebih baik. Latihan: Jelaskan bahaya fatal bila teknisi mencabut kabel S1–S2 dari meter saat CT sedang dialiri arus beban penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian internal proteksi differensial dan CT kelas proteksi (5P20) dibahas dalam rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan instalasi fisik SDP Bab 11 dan tap-off busway Bab 7.D dengan sistem pemantauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang CT terbalik (P2 menghadap sumber) pada salah satu fasa sehingga pembacaan kW dan cos φ menjadi negatif atau kacau.</p>
  </details>

  <details>
  <summary><h3>C. Pemantauan Rugi Daya Feeder dan Profil Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan data sub-meter secara berkala untuk mendeteksi ketidaknormalan beban, rugi saluran, dan potensi pemborosan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis grafik beban 15-menit dari sistem metering guna menemukan jam puncak dan pola anomali energi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemantauan parameter kW, kVA, kVAR, faktor daya, dan THD secara real-time; penentuan puncak beban 15-menit (demand interval); identifikasi beban siluman malam hari (base load) saat gedung kosong; penandaan peringatan dini (alarm) bila arus riser mendekati 85% kapasitas. Sumber: BSN (2020), SNI 0225-8-1:2020 (IEC 60364-8-1); IEC 62053-21/22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Base Load (beban dasar saat jam tutup), Peak Demand (beban puncak rata-rata 15 menit), kWh/m²·tahun (IKT — Intensitas Konsumsi Energi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tarik data kurva beban per 15 menit untuk setiap lantai selama 1 minggu tipikal. 2) Bandingkan rasio beban malam hari terhadap puncak siang hari. 3) Hitung intensitas konsumsi energi lantai (kWh/m²·bulan) dan bandingkan antar-lantai sejenis. 4) Tindak lanjuti lantai dengan base load tinggi atau cos φ < 0,85.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi data sub-meter menunjukkan lantai 14 menarik 45 kW sepanjang malam saat kantor kosong (sementara lantai sejenis hanya 12 kW); investigasi menemukan pengatur waktu (timer) AHU tidak aktif. Latihan: Hitung estimasi penghematan kWh per bulan jika beban malam 33 kW di atas berhasil dipangkas selama 12 jam/hari (22 hari kerja).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tarif denda daya reaktif PLN secara finansial dapat dirujuk pada dokumen kontrak utilitas lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya manfaat investasi metering Bab 17.A untuk efisiensi nyata sesuai Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang puluhan meter digital berfitur canggih tetapi hanya mencatat angka akhir bulanan sekali tanpa pernah memantau kurva puncak hariannya.</p>
  </details>

  <details>
  <summary><h3>D. Prinsip Efisiensi Energi SNI 0225-8-1:2020</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip perancangan instalasi tegangan rendah yang berorientasi pada penurunan konsumsi dan rugi daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kriteria desain riser dan distribusi lantai yang mendukung efisiensi energi sesuai SNI 0225-8-1:2020 (IEC 60364-8-1).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep zona pengukuran energi (meshes) untuk bangunan komersial; pemosisian pusat transformator dan gardu sedekat mungkin dengan pusat beban; penyesuaian ukuran konduktor berdasarkan optimasi biaya siklus hidup (mengurangi rugi I²R); kontrol otomatis beban non-esensial saat tidak ada okupansi. Sumber: BSN (2020), SNI 0225-8-1:2020 (IEC 60364-8-1); IEC 62053-21/22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EEI / Efficiency Class (parameter evaluasi efisiensi instalasi), Mesh (segmen pengukuran zona beban), SNI 0225-8-1:2020.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan lokasi pusat beban sebelum membakukan jalur riser (mengacu Bab 1.C). 2) Pastikan setiap fungsi besar (pencahayaan, HVAC, stopkontak, lift) dapat diukur secara terpisah. 3) Evaluasi apakah menaikkan ukuran kabel satu tingkat memberi pengembalian modal cepat melalui penurunan rugi daya. 4) Lakukan audit efisiensi berkala setiap 1–2 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan penempatan gardu dekat pusat beban, koreksi cos φ ≥ 0,95, serta penyeimbangan fasa ketat menurunkan rugi daya sistem distribusi gedung kantor hingga 2–3% dari total konsumsi tahunan. Latihan: Sebutkan 3 tindakan desain riser langsung yang sesuai dengan tujuan SNI 0225-8-1:2020.</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi bangunan hijau eksternal (seperti Greenship GBCI atau LEED) memiliki persyaratan luas tambahan di luar aspek kelistrikan murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan optimasi rugi daya Bab 12.E dan kualitas metering Bab 17.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan pengukuran hanya pada MDP utama sehingga pengelola gedung sama sekali buta terhadap lokasi lantai pemboros energi.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Data Energi Antara MDP dan Jumlah SDP</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi akurasi jaringan meter serta mengestimasi rugi-rugi internal jaringan vertikal bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung neraca energi bulanan (energy balance) untuk menemukan kehilangan tak tercatat atau gangguan kalibrasi meter.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan rekonsiliasi E_MDP = Σ E_SDP + E_rugi_riser; ambang selisih wajar akibat rugi tembaga dan toleransi kelas meter (umumnya 1%–3% pada gedung sehat); investigasi bila selisih > 5% (kebocoran beban liar/illegal tapping, kesalahan rasio CT, atau meter rusak). Sumber: BSN (2020), SNI 0225-8-1:2020 (IEC 60364-8-1); IEC 62053-21/22.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energy Balance (neraca energi), ΔE% = (E_MDP − Σ E_SDP) / E_MDP × 100%, Unaccounted Energy (energi tak terpetakan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil pembacaan kWh serentak (auto-snapshot pukul 00.00 awal bulan) dari meter MDP dan seluruh SDP cabang. 2) Jumlahkan seluruh konsumsi cabang Σ E_SDP. 3) Hitung selisih energi ΔE dan persentasenya. 4) Bila ΔE% > 3–5%, periksa kemungkinan pemrograman rasio CT salah, cabang utilitas tanpa meter, atau ketidakcocokan fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam sebulan, MDP mencatat 250.000 kWh sedangkan jumlah seluruh sub-meter SDP mencatat 243.500 kWh. Selisih 6.500 kWh (2,6%) masih masuk kategori wajar (rugi feeder riser dan utilitas kecil). Jika mendadak melonjak ke 18.000 kWh (7,2%), segera audit adanya sambungan liar. Latihan: Tentukan nilai ΔE% dan dugaan penyebab bila E_MDP = 180.000 kWh dan Σ E_SDP = 195.000 kWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur hukum atau penindakan pencurian listrik berada di luar ruang lingkup teknis instalasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan verifikasi data operasional yang juga dimanfaatkan dalam audit kapasitas Bab 20.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai pembacaan meter MDP tanggal 1 pagi lalu membandingkannya dengan pembacaan manual SDP yang dilakukan bertahap hingga tanggal 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kualitas Daya dan Mitigasi Gangguan Tegangan pada Riser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gangguan tegangan transien, voltage sag, ketidakseimbangan tegangan, harmonisa, dan koordinasi proteksi surja di simpul-simpul distribusi bertingkat.</p>
  <details>
  <summary><h3>A. Fluktuasi Tegangan, Voltage Sag, dan Swell</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab kedip maupun lonjakan tegangan sesaat pada sistem listrik gedung bertingkat dan dampaknya bagi peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan karakteristik voltage sag, swell, dan interruption sesuai klasifikasi IEEE Std 1159.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab internal voltage sag (penyalaan motor chiller/pompa besar, hubung singkat lantai cabang) dan eksternal (gangguan jaringan utilitas PLN); batas ketahanan peralatan TI berdasarkan kurva ITIC/CBEMA; opsi mitigasi lokal seperti UPS atau DVR untuk beban sensitif. Sumber: IEEE Std 519-2022; IEEE Std 1159; BSN (2020), SNI 0225-4-44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Voltage Sag (penurunan RMS ke 10%–90% selama 0,5 siklus–1 menit), Voltage Swell (kenaikan > 110%), ITIC Curve (toleransi peralatan elektronik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang perekam kualitas daya di bus MDP dan SDP sensitif (server/medis). 2) Kategorikan setiap kejadian gangguan berdasarkan magnitudo tegangan (%) dan durasi (ms/s). 3) Plot kejadian di atas kurva ITIC untuk melihat apakah berada di area trip peralatan. 4) Pisahkan feeder beban motor besar dari feeder peralatan elektronik kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hubung singkat di panel pompa atap menimbulkan sag 65% selama 120 ms di MDP; karena komputer lantai 5 memiliki catu daya yang tahan sag tersebut, operasi TI berlanjut tanpa restart — namun kontaktor lift/AC sempat lepas. Latihan: Tentukan apakah penurunan tegangan ke 75% selama 200 ms termasuk sag, undervoltage, atau interruption menurut IEEE Std 1159.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan sistem kelistrikan internal perangkat UPS atau baterai lithium bukan lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kajian arus start motor Bab 6.D ke spektrum lengkap gangguan tegangan bangunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan gangguan jaringan PLN setiap kali perangkat server mati tanpa memeriksa apakah sumber sag berasal dari start pompa internal gedung sendiri.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Tegangan Tak Seimbang pada Peralatan 3 Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perbedaan kecil tegangan antar-fasa dapat memicu kenaikan arus dan panas berlebih pada motor pompa/HVAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase voltage unbalance dan memverifikasi batas aman operasi peralatan tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi NEMA voltage unbalance; aturan praktis bahwa 1% ketakseimbangan tegangan dapat menyebabkan 6–10% ketakseimbangan arus pada motor induksi; faktor derating motor saat voltage unbalance > 1% hingga batas penghentian operasi pada 5%; kaitan dengan penataan beban 1 fasa di riser. Sumber: IEEE Std 519-2022; IEEE Std 1159; BSN (2020), SNI 0225-4-44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>%VUR = (deviasi tegangan maksimum dari V_avg / V_avg) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur tegangan line-to-line serentak: V_RS, V_ST, V_TR. 2) Hitung tegangan rata-rata V_avg. 3) Cari selisih terbesar terhadap V_avg. 4) Bagi dengan V_avg × 100%; pastikan nilai %VUR ≤ 2% untuk keandalan gedung komersial (ideal ≤ 1%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tegangan di SDP mekanikal atap terbaca V_RS = 402 V, V_ST = 390 V, V_TR = 399 V (rata-rata 397 V). Deviasi terbesar adalah |390 − 397| = 7 V, sehingga %VUR = (7/397)×100% = 1,76% (masih aman namun perlu pemantauan beban 1 fasa di bawahnya). Latihan: Hitung %VUR untuk pengukuran 405 V, 385 V, dan 395 V dan nilai risikonya bagi chiller.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi desain internal gulungan motor induksi dibahas pada cabang Mesin Listrik, Motor, dan Transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ketidakseimbangan arus Bab 9.A dengan dampaknya pada kualitas tegangan simpul atas.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan beban satu fasa berat menumpuk di satu sisi riser hingga menimbulkan ketakseimbangan tegangan di panel chiller lantai atap.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran THD Tegangan dan Arus di Simpul SDP</h3></summary>
  <p><strong>Catatan:</strong> Menentukan metode dan parameter standar untuk mengevaluasi kebersihan bentuk gelombang listrik di berbagai lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil pengukuran THD_V dan THD_I serta mengaitkannya dengan risiko resonansi kapasitor bank.</p>
  <h4>Poin bahasan</h4>
  <p>Batas praktis THD tegangan (umumnya ≤ 5% pada sistem LV menurut IEEE Std 519-2022); perbedaan makna THD_V (kualitas suplai) vs THD_I (distorsi beban); bahaya pemasangan kapasitor bank biasa tanpa detuned reactor pada lingkungan gedung ber-THD tinggi (risiko resonansi paralel). Sumber: IEEE Std 519-2022; IEEE Std 1159; BSN (2020), SNI 0225-4-44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>THD_V (distorsi harmonisa total tegangan), THD_I (distorsi harmonisa total arus), Detuned Reactor (reaktor seri penangkal resonansi, misal 7% / 189 Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan pencatatan spektrum harmonisa orde ke-1 hingga ke-25/50 di MDP dan SDP perwakilan. 2) Periksa apakah THD_V mendekati atau melampaui 5%. 3) Jika gedung memakai kapasitor bank untuk koreksi cos φ (Bab 5.B), wajib periksa frekuensi resonansi sistem dan gunakan detuned reactor (7% atau 14%) bila THD tinggi. 4) Bandingkan distorsi sebelum dan sesudah mitigasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan 30% beban VFD baru pada gedung lama memicu ledakan kapasitor kompensasi di MDP akibat resonansi dekat orde ke-5; mengganti kapasitor standar menjadi tipe detuned 7% menghilangkan lonjakan arus harmonisa tersebut. Latihan: Mengapa nilai THD_I sebesar 40% pada sebuah lantai kecil terkadang belum menyebabkan THD_V di MDP melewati 3%?</p>
  <h4>Batas Cakupan</h4>
  <p>Desain komponen elektronika filter harmonisa aktif sudah dirangkum pada Bab 10.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis harmonisa triplen Bab 10 dengan evaluasi distorsi tegangan di seluruh simpul.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor bank murni tanpa reaktor detuned di ruang MDP yang menyuplai banyak penggerak frekuensi variabel (VFD) dan UPS.</p>
  </details>

  <details>
  <summary><h3>D. Koordinasi Perangkat Proteksi Surja (SPD) di Riser</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan surge protective device secara berjenjang agar lonjakan tegangan petir atau switching tidak merusak peralatan elektronik lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang proteksi surja terkoordinasi (Tipe 1, Tipe 2, Tipe 3) dari MDP hingga sub-panel lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan SPD Tipe 1 (di MDP, menahan arus surja petir parsial bentuk 10/350 µs), Tipe 2 (di SDP lantai/tap-off, bentuk 8/20 µs), dan Tipe 3 (proteksi halus dekat beban sensitif); kewajiban panjang kabel sambung SPD sependek mungkin (≤ 0,5 m total) agar tegangan residu rendah; proteksi pemutus pendamping SPD. Sumber: IEEE Std 519-2022; IEEE Std 1159; BSN (2020), SNI 0225-4-44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPD (Surge Protective Device), U_p (voltage protection level), I_imp (arus impuls Tipe 1), I_n/I_max (arus pelepasan Tipe 2), Lead Length (panjang kabel koneksi SPD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasang SPD Tipe 1+2 di MDP utama gedung (terutama jika gedung memiliki sistem proteksi petir eksternal). 2) Pasang SPD Tipe 2 di SDP lantai dengan jarak dari MDP > 10–15 m atau melayani beban elektronik bernilai tinggi. 3) Jaga total panjang kabel fasa+netral+PE menuju terminal SPD ≤ 0,5 m. 4) Koordinasikan pemutus arus cadangan (backup fuse/MCCB) sesuai instruksi pabrikan SPD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila kabel penghubung SPD ke busbar MDP dibuat melingkar sepanjang 2 m karena pemasangan ceroboh, tegangan jatuh induktif di kabel saja dapat menambah 1.500–2.000 V sehingga peralatan elektronik tetap rusak meski SPD terpasang. Latihan: Susun penempatan berjenjang SPD (Tipe 1, 2, 3) untuk gedung perkantoran 18 lantai dengan server room di lantai 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem penangkal petir eksternal (air terminal dan down conductor) dibahas dalam rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan keselamatan pembumian Bab 16 terhadap lonjakan tegangan transien.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu SPD murah di MDP saja dan membiarkan jarak kabel 30–80 m ke SDP lantai atas tanpa proteksi tambahan Tipe 2.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Interferensi Elektromagnetik Jalur Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah gangguan induksi dari kabel daya riser berarus besar terhadap jaringan data, audio, dan kontrol gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jarak pemisah minimum antara jalur feeder daya riser dengan kabel sinyal/komunikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip kopling induktif dan kapasitif antara kabel arus kuat dan arus lemah; panduan pemisahan jarak paralel (minimal 200–300 mm atau gunakan sekat logam terbumi bila sejajar dalam satu koridor); metode persilangan tegak lurus 90° bila wajib berpotongan; perlindungan terhadap medan magnet busway 2.000 A di dekat dinding ruang server. Sumber: IEEE Std 519-2022; IEEE Std 1159; BSN (2020), SNI 0225-4-44.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EMI (Electromagnetic Interference), Cross-Over 90° (persilangan tegak lurus), Screening (perisai logam terbumi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rencanakan shaft terpisah untuk kelistrikan arus kuat (EL) dan elektronik/telekomunikasi (ELV). 2) Bila harus melintas di koridor plafon yang sama, jaga jarak minimal 200–300 mm atau pasang sekat pembatas baja terbumi. 3) Jika wajib bersilangan, lakukan pada sudut tepat 90° untuk meminimalkan kopling magnetik. 4) Jauhkan rak server atau monitor CRT/analog sensitif dari dinding luar busway arus tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel komunikasi BMS RS-485 yang ditarik menempel sepanjang 40 m di samping kabel feeder VFD chiller mengalami noise tinggi dan putus koneksi; memindahkan ke konduit baja terpisah berjarak 300 mm menghilangkan gangguan komunikasi. Latihan: Sebutkan 3 langkah praktis mencegah interferensi magnetik bila ruang server terletak bersebelahan dengan dinding shaft busway 2.500 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain protokol jaringan komputer maupun topologi fiber optik menjadi bahasan Bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 sebelum beralih ke prosedur pengujian komisioning fisik pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghemat tempat dengan menggabungkan kabel listrik feeder dan kabel data/BMS di dalam satu rak terbuka tanpa sekat pemisah logam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pengujian, Verifikasi, dan Komisioning Distribusi Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan tahapan verifikasi pra-energisasi dan pasca-energisasi seluruh segmen riser dan sub-panel lantai sesuai SNI 0225-6:2020 (Bagian 6: Verifikasi).</p>
  <details>
  <summary><h3>A. Inspeksi Visual Jalur Riser dan Torsi Sambungan Baut</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pemeriksaan fisik menyeluruh terhadap kekencangan mekanis dan keutuhan isolasi sebelum aliran listrik pertama diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun checklist inspeksi visual dan memverifikasi pengencangan baut joint block busway serta sepatu kabel feeder.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan kecocokan kode komponen terhadap dokumen IFC; pengecekan tanda torsi (torque mark / cat penanda garis) pada setiap baut joint block dan terminal MCCB; verifikasi radius tekukan kabel, pembersihan debu konstruksi, dan kelengkapan penghalang api firestop. Sumber: BSN (2020), SNI 0225-6:2020; SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torque Wrench (kunci torsi terkalibrasi), Torque Mark (penanda cat antisipasi kendor), Punch List (daftar temuan cacat instalasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan sistem dalam kondisi mati total dan terisolasi. 2) Periksa torsi setiap baut sambungan sesuai tabel pabrikan (baut patah kepala / shear-head bolt pada busway tertentu wajib putus tepat torsi). 3) Berikan garis cat lurus (torque stripe) melintasi mur dan baut untuk memudahkan inspeksi visual masa depan. 4) Catat seluruh temuan fisik dalam daftar punch list dan tutup sebelum energisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Joint block busway 1.600 A umumnya menggunakan baut M12/M16 dengan torsi standar sekitar 50–80 N·m (cek lembar pabrikan). Satu baut yang tertinggal kendur dapat berubah menjadi titik panas ekstrem (> 120 °C) dalam hitungan jam. Latihan: Mengapa membubuhkan garis torque mark wajib dilakukan segera setelah baut dikencangkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian struktural ketahanan beton dan pengelasan rangka baja merupakan domain inspeksi sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh tahap pemasangan mekanis Bab 8 dan proteksi kebakaran Bab 14 dengan gerbang keselamatan energisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup cover ruang busway dan langsung menyalakan daya hanya karena kontraktor menyatakan secara lisan bahwa seluruh baut sudah dikencangkan.</p>
  </details>

  <details>
  <summary><h3>B. Pengujian Resistansi Isolasi Feeder (Megger)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada cacat isolasi kabel atau busway akibat kesalahan penarikan maupun kelembapan sebelum penyalaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan pengujian insulation resistance (IR) antar-fasa dan fasa-ke-tanah serta menafsirkan ambang lulus standar.</p>
  <h4>Poin bahasan</h4>
  <p>Acuan SNI 0225-6:2020 (uji 500 V DC untuk sirkit hingga 500 V dengan ambang minimum umum ≥ 1,0 MΩ; praktik industri komisioning busway/kabel daya baru biasanya mensyaratkan 1.000 V DC dengan hasil jauh lebih tinggi seperti ≥ 100 MΩ tergantung panjang/kelembapan); kewajiban melepas beban elektronik sensitif & SPD sebelum uji. Sumber: BSN (2020), SNI 0225-6:2020; SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IR (Insulation Resistance dalam MΩ), Polaritas uji (L1-L2, L2-L3, L3-L1, L1-N, L2-N, L3-N, L1/L2/L3/N-PE), Discharging (pengosongan muatan kapasitif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isolasi seluruh sumber, buka pemutus cabang, dan lepaskan kabel SPD atau modul elektronik meter agar tidak rusak oleh tegangan uji DC. 2) Setel insulation tester ke tegangan uji sesuai standar (misal 500 V/1.000 V DC). 3) Ukur selama 1 menit untuk setiap pasangan kombinasi 10 titik (antar-fasa, fasa-N, fasa-PE, N-PE). 4) Lakukan discharge kabel setelah tiap pengukuran dan catat nilai suhu/kelembapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil uji IR pada riser busway 1.250 A sepanjang 35 m pada suhu 28 °C mencatat 850 MΩ antar-fasa dan 620 MΩ ke PE (jauh melampaui batas lulus dasar 1 MΩ SNI 0225-6). Jika mendadak terbaca 0,2 MΩ di salah satu segmen, periksa apakah terdapat uap air atau serbuk logam di dalam joint block. Latihan: Sebutkan 3 komponen di dalam panel SDP yang wajib diputus sebelum menyuntikkan tegangan uji 1.000 V DC.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji tegangan tinggi AC/DC (Hi-Pot destruktif) biasanya khusus di pabrik (FAT) atau untuk kabel tegangan menengah 20 kV.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pengecekan fisik Bab 19.A dan memvalidasi hasil baseline FAT dari Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji resistansi isolasi langsung ke dalam SDP saat perangkat SPD, power meter digital, dan lampu LED masih tersambung aktif.</p>
  </details>

  <details>
  <summary><h3>C. Pengujian Urutan Fasa dan Polaritas di Setiap SDP</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan urutan putar fasa (R-S-T) dan sambungan polaritas N/PE saat daya pertama kali masuk ke lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur pengukuran tegangan dan pengecekan urutan fasa (phase sequence) di seluruh sub-panel lantai.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian bertahap (sequential energization) dari MDP → Riser → Tap-off lantai demi lantai; verifikasi tegangan L-L (~400 V) dan L-N (~230 V) normal di setiap terminal masuk SDP; pemakaian phase sequence indicator untuk memastikan putaran searah jarum jam (positif) guna melindungi motor pompa/kipas; cek polaritas netral. Sumber: BSN (2020), SNI 0225-6:2020; SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase Sequence Indicator (alat uji urutan fasa), CW/Positive Sequence (urutan benar R-S-T), Sequential Energization (penyalakan bertahap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan area kerja bebas personel tak berkepentingan dan APD listrik lengkap dipakai. 2) Energisasi feeder utama dari MDP tanpa beban cabang terlebih dahulu. 3) Di setiap SDP lantai, ukur seluruh kombinasi tegangan L-L, L-N, dan N-PE (pastikan V_N-PE mendekati 0–2 V). 4) Cek urutan fasa di terminal masuk dan verifikasi konsistensi arah putar pada lantai yang menerapkan rotasi fasa (Bab 9.D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pengujian `SDP-L10`, terbaca V_L1-N = 232 V, V_L2-N = 230 V, V_L3-N = 231 V, dan V_N-PE = 0,4 V dengan lampu indikator urutan fasa menunjuk `CW / OK`. Jika V_N-PE terbaca 15 V, segera matikan sistem karena menandakan gangguan netral/pembumian serius. Latihan: Apa dampak bagi sistem tata udara gedung bila satu segmen joint block busway terpasang terbalik antara fasa S dan T?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji arah putar mekanis sesaat pompa/kipas secara individual oleh tim mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara langsung skema rotasi fasa yang direncanakan pada Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan seluruh pompa dan kipas sentral serentak pasca-energisasi sebelum memverifikasi tegangan dan urutan fasa pada tiap SDP.</p>
  </details>

  <details>
  <summary><h3>D. Termografi Inframerah Sambungan pada Beban Penuh</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi potensi titik panas (hotspot) akibat baut longgar, kontak oksidasi, atau beban tak seimbang setelah sistem berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan inspeksi kamera termografi inframerah dan menginterpretasikan selisih suhu (ΔT) sambungan.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat pelaksanaan pada beban nyata (minimal 40–50% kapasitas atau simulasi beban penuh); koreksi emisivitas permukaan logam (tembaga mengkilap vs isolasi hitam); kategori tingkat keparahan ΔT terhadap suhu referensi/fasa sejenis (misal ΔT 1–10 °C pantau, 11–20 °C perbaiki terjadwal, > 20–40 °C tindakan segera); pemindaian joint block, tap-off, dan lug. Sumber: BSN (2020), SNI 0225-6:2020; SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔT (selisih suhu titik panas terhadap fasa pembanding/ambien), Emisivitas ε (nilai koreksi pantulan permukaan termal), Load Bank (beban uji buatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buka penutup pelindung inspeksi dengan tetap menjaga jarak aman arc flash dan memakai APD sesuai. 2) Catat persentase beban arus aktual saat pengambilan foto termal. 3) Pindai setiap sambungan baut joint block, terminal MCCB tap-off, dan sepatu kabel di MDP/SDP. 4) Bandingkan suhu fasa R, S, dan T pada beban simetris serta susun laporan foto berpasangan (visual + termal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foto termal pada kotak tap-off `SDP-L07` menunjukkan fasa R = 48 °C, fasa S = 50 °C, namun fasa T mencapai 89 °C (ΔT ≈ 39–41 °C) pada beban 130 A. Ini mengindikasikan kontak plug-in atau baut lug fasa T longgar dan wajib segera diisolasi untuk diperbaiki. Latihan: Mengapa memotret termografi saat beban panel masih 5% sering gagal menemukan sambungan baut yang longgar?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar batas kenaikan suhu absolut komponen panel mengikuti IEC 61439-1 dan lembar data pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik akhir komisioning dan juga prosedur rutin inspeksi pemeliharaan Bab 20.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengaturan emisivitas kamera saat menembak busbar tembaga/aluminium telanjang yang memantulkan panas sehingga suhu terbaca jauh di bawah kenyataan.</p>
  </details>

  <details>
  <summary><h3>E. Berita Acara Verifikasi SNI 0225-6:2020 dan SLO</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh bukti pengujian ke dalam berkas serah terima resmi yang siap diaudit regulator dan pengelola gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kelengkapan dokumen Berita Acara Verifikasi dan mendukung penerbitan Sertifikat Laik Operasi (SLO).</p>
  <h4>Poin bahasan</h4>
  <p>Komponen berkas verifikasi sesuai SNI 0225-6:2020 (daftar hasil uji IR, kontinuitas PE, uji fungsi RCD/pemutus, uji urutan fasa, termografi, foto firestop, dan gambar as-built); tanda tangan saksi pemilik, konsultan pengawas, dan kontraktor; peran dokumen untuk pengurusan SLO instalasi pemanfaatan tenaga listrik di Indonesia. Sumber: BSN (2020), SNI 0225-6:2020; SNI IEC 61439-6:2017.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BAST (Berita Acara Serah Terima), SLO (Sertifikat Laik Operasi), LIT (Lembaga Inspeksi Teknis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Himpun seluruh lembar data uji mentah beserta foto bukti lapangan dan nomor seri alat ukur terkalibrasi. 2) Lampirkan salinan gambar as-built riser diagram terbaru yang ditandatangani (Bab 3.E). 3) Pastikan seluruh item punch list keselamatan sudah berstatus `Closed`. 4) Serahkan satu salinan cetak di ruang MDP dan satu salinan digital ke manajemen gedung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas komisioning riser Tower B memuat 18 lembar hasil uji IR, 20 lembar laporan torsi/urutan fasa SDP, 45 foto pasangan termografi, sertifikat FAT busway, serta peta firestop yang siap diperiksa inspektor LIT untuk penerbitan SLO. Latihan: Sebutkan 4 hal yang umumnya menyebabkan penundaan penerbitan SLO pada inspeksi instalasi gedung bertingkat baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketentuan administratif tarif dan jadwal pendaftaran lembaga inspeksi teknis mengikuti regulasi Kementerian ESDM terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap konstruksi dan komisioning Bab 19 serta menyerahkan tongkat estafet ke fase operasi Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hanya lembar kesimpulan `LULUS` satu halaman tanpa melampirkan angka pengujian aktual dan nomor seri/tanggal kalibrasi alat ukur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Pengelolaan Operasi, Pemeliharaan, dan Audit Kapasitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan siklus hidup jangka panjang bagi tim teknik gedung untuk memelihara keandalan riser, melakukan modifikasi aman, dan merencanakan audit kapasitas tahunan.</p>
  <details>
  <summary><h3>A. Jadwal Inspeksi Berkala Shaft dan Sub-Panel Lantai</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kalender pemeliharaan preventif tahunan agar kerusakan kecil terdeteksi jauh sebelum menimbulkan pemadaman gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks frekuensi pemeliharaan preventif (bulanan, triwulanan, tahunan) untuk seluruh sistem riser dan SDP.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan bulanan (visual koridor, kebocoran air di dekat shaft, status lampu indikator dan suara dengung tak wajar); triwulanan (pencatatan suhu dan beban puncak fasa, inspeksi fungsi meter digital); tahunan (termografi menyeluruh, uji tombol trip RCD, evaluasi kekencangan baut pada shut-down terjadwal). Sumber: BSN (2020), SNI 0225-6:2020; Schneider Electric (Canalis KR Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PM (Preventive Maintenance), PdM (Predictive Maintenance — termografi/analisis harmonisa), Shut-down (pemadaman terencana).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat inventaris aset lengkap dari MDP hingga seluruh LP/PP dan kotak tap-off. 2) Tetapkan tugas per periode (bulanan/triwulanan/tahunan) dalam formulir checklist baku. 3) Prioritaskan inspeksi lebih ketat pada ruang listrik dekat area basah, dapur, dan lantai mekanikal atas. 4) Simpan seluruh laporan dalam sistem riwayat pemeliharaan gedung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal PM tahunan menetapkan shutdown penuh 1 hari libur per tahun untuk mengencangkan ulang terminal kunci MDP/SDP dan mengecek pegas penopang busway sambil membandingkan hasil termografi tahun ini dengan tahun sebelumnya. Latihan: Susun daftar 5 item inspeksi visual bulanan cepat yang wajib dikerjakan teknisi piket di ruang elektrik lantai.</p>
  <h4>Batas Cakupan</h4>
  <p>Rencana perbaikan komponen elektronik atau penggantian oli trafo gardu luar berada pada panduan pabrikan masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan baseline data komisioning Bab 19 ke dalam rutinitas keandalan operasional gedung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu sampai terdengar bau hangus atau terjadi pemadaman mendadak baru membuka pintu ruang panel listrik lantai untuk pemeriksaan.</p>
  </details>

  <details>
  <summary><h3>B. Pembersihan Debu, Kontrol Kelembapan, dan Segel Api</h3></summary>
  <p><strong>Catatan:</strong> Melindungi isolasi peralatan tegangan rendah di shaft dari penurunan performa akibat debu konduktif, kelembapan, dan hama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan prosedur pembersihan kering yang aman serta memeriksa kondisi lingkungan ruang shaft dan segel firestop.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya kombinasi debu semen/polutan dengan kelembapan tinggi (memicu tracking/flashover pada permukaan isolator busbar); pemakaian vacuum cleaner nosel non-konduktif dan lap kering (hindari meniup udara bertekanan tinggi ke dalam komponen aktif); pemantauan kelembapan relatif (RH) dan pencegahan masuknya tikus lewat celah shaft. Sumber: BSN (2020), SNI 0225-6:2020; Schneider Electric (Canalis KR Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Electrical Tracking (jalur bocor arus di permukaan kotor lembap), RH (Relative Humidity, target ruang listrik umumnya < 70%), Heater anti-kondensasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jadwalkan pembersihan ruang listrik hanya saat kondisi terisolasi aman atau memakai alat berisolasi penuh untuk area luar. 2) Sedot debu dari ventilasi, bagian atas lemari, dan permukaan luar busway menggunakan vacuum cleaner (bukan kompresor tiup). 3) Periksa bercak rembesan air di dinding shaft dan utuhnya segel firestop (Bab 14.E). 4) Tutup celah masuk tikus dengan kawat baja halus atau bahan firestop sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah ruang SDP di dekat area kolam renang lantai podium mengalami kondensasi malam hari hingga memicu korosi terminal; pemasangan strip heater termostat 50 W dan perbaikan sealant pintu panel menekan kelembapan internal di bawah 65%. Latihan: Jelaskan mengapa membersihkan bagian dalam panel listrik dengan kompresor udara justru berisiko merusak komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembersihan kimia cair (contact cleaner) hanya boleh memakai produk dielektrik khusus saat panel padam total dan teruji kering sebelum energisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keberlanjutan performa firestop Bab 14 dan kualitas isolasi yang diuji di Bab 19.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kebocoran pipa air kecil di langit-langit lantai atas menetes langsung mengenai selubung busway IP54 selama berminggu-minggu.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Modifikasi dan Penambahan Tap-Off Aman (LOTO)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur langkah kerja berisiko tinggi saat teknisi harus menambah kotak tap-off baru atau mengganti pemutus di riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan keselamatan Lockout/Tagout (LOTO) dan izin kerja listrik sebelum melakukan modifikasi pada riser.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip dasar pengamanan tegangan: isolasi hulu, penguncian gembok pribadi, pemasangan label peringatan (tag), uji ketiadaan tegangan (test for dead — prove-test-prove), serta grounding pengaman bila relevan; aturan tegas larangan memasang/melepas kotak tap-off beban besar saat busway bertegangan (hot tap) kecuali produk bersertifikat khusus dan SOP arc flash dipenuhi. Sumber: BSN (2020), SNI 0225-6:2020; Schneider Electric (Canalis KR Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (Lockout/Tagout), PTW (Permit to Work), Prove-Test-Prove (uji alat deteksi sebelum dan sesudah pengukuran titik mati).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terbitkan Permit to Work (PTW) listrik dan informasikan jadwal pemadaman kepada seluruh penyewa terdampak. 2) Matikan pemutus hulu feeder riser dan pasang gembok serta tag nama petugas. 3) Gunakan voltage detector terkalibrasi (uji dulu pada sumber hidup dikenal, uji ke titik kerja, lalu uji lagi ke sumber dikenal). 4) Laksanakan pekerjaan, lepas LOTO, uji IR ulang, dan energisasi bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tenant lantai 15 membutuhkan tambahan tap-off 160 A dari busway Zona 2; tim teknik mematikan MCCB utama Zona 2 pada hari Minggu dini hari, mengunci dengan gembok LOTO, memasang kotak tap-off, lalu menguji torsi & IR sebelum menyalakan kembali. Latihan: Susun urutan 6 langkah wajib sebelum menyentuh batang busbar tembaga untuk perbaikan lug yang panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail energi insiden (cal/cm²) dan pemilihan pakaian arc flash mengacu pada rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kedisiplinan keselamatan operasional dengan modifikasi teknis tap-off Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan penambahan kabel cabang atau membuka kotak tap-off secara tergesa-gesa saat riser masih aktif demi menghindari keluhan pemadaman 30 menit.</p>
  </details>

  <details>
  <summary><h3>D. Audit Ulang Keseimbangan Fasa dan Pertumbuhan Beban</h3></summary>
  <p><strong>Catatan:</strong> Menilai sisa margin kapasitas seluruh riser tiap tahun untuk mencegah kelebihan beban diam-diam seiring bertambahnya usia gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan audit kapasitas tahunan guna memproyeksikan kapan gedung membutuhkan penguatan feeder atau redistribusi beban.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi tren kenaikan beban puncak tahunan (kVA dan A) per riser dari data BMS/sub-meter; pemantauan laju penggunaan spare capacity (peringatan kuning pada utilisasi ≥ 75%, peringatan merah pada ≥ 85%); identifikasi efek akumulasi renovasi ruang kantor, penambahan EV charger, atau server lokal; audit keseimbangan fasa (%UI). Sumber: BSN (2020), SNI 0225-6:2020; Schneider Electric (Canalis KR Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi Riser = (I_max,puncak / I_n,riser) × 100%, Laju Pertumbuhan (%/tahun), Margin Sisa = I_n − I_max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekapitulasi arus beban puncak tertinggi dari 12 bulan terakhir pada setiap riser dan MDP. 2) Hitung persentase utilisasi saat ini dan %UI masing-masing fasa. 3) Proyeksikan tahun kejenuhan kapasitas menggunakan asumsi pertumbuhan beban (misal 3–5%/tahun). 4) Jika utilisasi mendekati 85%, rekomendasikan penyeimbangan ulang fasa, efisiensi beban, atau penambahan jalur feeder baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Riser busway Zona 1 (1.250 A) memiliki beban puncak 810 A di tahun ke-1 (64,8%), 940 A di tahun ke-4 (75,2%), dan 1.075 A di tahun ke-6 (86,0%) akibat masuknya beberapa perusahaan IT. Audit merekomendasikan pemindahan sebagian beban lantai atas ke Zona 2 atau pemasangan feeder bantu. Latihan: Jika beban riser 800 A saat ini 600 A dan tumbuh 5% per tahun, berapa tahun lagi hingga mencapai utilisasi 85% (680 A)?</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kelayakan ekonomi ekspansi gardu PLN baru memerlukan koordinasi komersial dengan utilitas setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan data rekonsiliasi energi Bab 17.E dan audit fasa Bab 9.E sebagai bahan pengambilan keputusan jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui izin penambahan peralatan daya besar dari penyewa baru berdasarkan sisa ruang kosong di panel tanpa pernah memeriksa beban puncak aktual riser.</p>
  </details>

  <details>
  <summary><h3>E. Pembaruan Catatan As-Built Riser dan Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keberlanjutan pengetahuan teknis antar-generasi tim pengelola gedung agar catatan kelistrikan tidak hilang saat pergantian personel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan siklus pembaruan dokumen as-built, log modifikasi, dan repositori digital riser untuk jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengarsipan terpusat salinan cetak (ruang MDP/ruang panel) dan cadangan digital (PDF + CAD/BIM) dari diagram riser, panel schedule, laporan termografi, dan firestop log; pencatatan setiap penggantian merek/rating pemutus arus; serah terima dokumentasi resmi saat rotasi Chief Engineer atau vendor pengelola. Sumber: BSN (2020), SNI 0225-6:2020; Schneider Electric (Canalis KR Guide).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Living Document (dokumen hidup yang selalu diperbarui), Revision Log (daftar riwayat perubahan berurutan), CMMS (arsip digital pemeliharaan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap kali proyek modifikasi selesai, jadikan penyerahan gambar as-built revisi terbaru sebagai syarat pelunasan akhir kontraktor. 2) Perbarui label fisik di panel dan kartu direktori agar identik dengan dokumen digital. 3) Simpan daftar riwayat revisi minimal mencakup: tanggal, lokasi lantai, perubahan kVA/ukuran kabel, dan penanggung jawab. 4) Lakukan peninjauan kesesuaian dokumen acak setahun sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pergantian manajemen gedung pada tahun ke-8 berjalan mulus karena seluruh berkas digital dari diagram riser Rev.5, laporan termografi 8 tahun, hingga catatan 12 titik firestop tersimpan rapi di server gedung dan tercetak di lemari ruang MDP. Latihan: Sebutkan 5 dokumen kelistrikan vertikal wajib yang harus selalu ada di lemari dokumen ruang MDP.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan Blueprint Buku 13 dengan kerangka pengelolaan aset berkelanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung penuh kembali ke prinsip pengendalian dokumen Bab 3.E sebagai penutup siklus hidup distribusi gedung bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan gambar riser terbaru hanya di laptop pribadi salah satu staf teknik sehingga seluruh arsip hilang ketika staf tersebut mengundurkan diri.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Acuan</h2></summary>
<p><strong>Catatan:</strong> Seluruh acuan di bawah merupakan standar resmi, peraturan perundang-undangan Indonesia, dan panduan teknis primer yang mendukung materi setiap bab pada Buku 13.</p>
<ul>
  <li>Badan Standardisasi Nasional (BSN). (2020). <em>SNI 0225:2020 — Persyaratan Umum Instalasi Listrik (PUIL) 2020</em>: Bagian 1 (Pendahuluan, prinsip fundamental dan definisi), Bagian 2 (Desain instalasi listrik), Bagian 4-43 (Proteksi terhadap arus lebih), Bagian 4-44 (Proteksi terhadap gangguan voltase dan gangguan elektromagnetik), Bagian 5-51 (Aturan bersama), Bagian 5-52 (Sistem perkawatan), Bagian 5-54 (Susunan pembumian dan konduktor proteksi), Bagian 5-56 (Layanan keselamatan), Bagian 5-513 (Sistem berumbung busbar / SBB), Bagian 5-523 (Transformator distribusi jenis kering), Bagian 6 (Verifikasi), dan Bagian 8-1 (Aspek fungsional — Efisiensi energi). Jakarta: BSN.</li>
  <li>Badan Standardisasi Nasional (BSN). (2017). <em>SNI IEC 61439-6:2017 — Perangkat hubung bagi dan kendali voltase rendah — Bagian 6: Sistem berumbung busbar (busway)</em>. Jakarta: BSN.</li>
  <li>International Electrotechnical Commission (IEC). <em>IEC 60364-5-52 — Low-voltage electrical installations — Part 5-52: Selection and erection of electrical equipment — Wiring systems</em> (Klausul 524 dan Lampiran D/E terkait ukuran konduktor netral terhadap harmonisa orde ke-3).</li>
  <li>International Electrotechnical Commission (IEC). <em>IEC 60364-5-54 — Earthing arrangements and protective conductors</em>.</li>
  <li>International Electrotechnical Commission (IEC). <em>IEC 61439-6 — Low-voltage switchgear and controlgear assemblies — Part 6: Busbar trunking systems (busways)</em>.</li>
  <li>International Electrotechnical Commission (IEC). <em>IEC 60909 — Short-circuit currents in three-phase a.c. systems</em>; <em>IEC 60617 — Graphical symbols for diagrams</em>; <em>IEC 60331 — Tests for electric cables under fire conditions</em>; <em>IEC 62053-21/22 — Electricity metering equipment</em>.</li>
  <li>Institute of Electrical and Electronics Engineers (IEEE). (1990). <em>IEEE Std 241-1990 — Recommended Practice for Electric Power Systems in Commercial Buildings (Gray Book)</em>. New York: IEEE.</li>
  <li>Institute of Electrical and Electronics Engineers (IEEE). (2022). <em>IEEE Std 519-2022 — IEEE Standard for Harmonic Control in Electric Power Systems</em>. New York: IEEE.</li>
  <li>Institute of Electrical and Electronics Engineers (IEEE). <em>IEEE Std 141 — Recommended Practice for Electric Power Distribution for Industrial Plants (Red Book)</em> &amp; <em>IEEE Std 1159 — Monitoring Electric Power Quality</em>.</li>
  <li>National Fire Protection Association (NFPA). <em>NFPA 70: National Electrical Code (NEC)</em> — Article 215 (Feeders), Article 220 (Branch-Circuit, Feeder, and Service Load Calculations), Article 240 (Overcurrent Protection), Article 700 (Emergency Systems), dan Article 701 (Legally Required Standby Systems).</li>
  <li>Kementerian Pekerjaan Umum Republik Indonesia. (2008). <em>Peraturan Menteri Pekerjaan Umum Nomor 26/PRT/M/2008 tentang Persyaratan Teknis Sistem Proteksi Kebakaran pada Bangunan Gedung dan Lingkungan</em> (30 Desember 2008). Jakarta: Kementerian PU.</li>
  <li>Schneider Electric. <em>Canalis KR Installation Guide — Installing a Raising Main</em> &amp; <em>Busway Systems Guide</em> (panduan tumpuan tetap, tumpuan pegas per 3 m untuk riser &gt; 6 m, dan unit ekspansi setiap 25 m untuk riser &gt; 12 m).</li>
  <li>Legrand. <em>High Power Busbar Product Selection Guide (XCP IP55/IP65, IEC 61439-1 &amp; 6)</em>.</li>
</ul>
</details>
