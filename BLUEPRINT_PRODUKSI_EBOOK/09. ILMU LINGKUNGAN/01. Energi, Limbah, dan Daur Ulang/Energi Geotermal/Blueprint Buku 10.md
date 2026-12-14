<h1>PLTP: Pembangkit Listrik Tenaga Panas Bumi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku 10 mengupas rekayasa permukaan, peralatan utama dan bantu, sistem kelistrikan serta integrasi jaringan PLN/IPP, pengendalian scaling dan korosi peralatan, otomasi DCS/SCADA, prosedur operasi dan overhaul, hingga studi kasus armada PLTP di Indonesia. Buku ini tidak mengulang pengantar energi geotermal umum (Buku 07), teori termodinamika siklus umum (Buku 08), eksplorasi 3G bawah permukaan (Buku 09), maupun kerangka hukum UU No. 21/2014 dan AMDAL (Buku 11).</p>

<details>
<summary><h2>Bab 1: Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan arsitektur pembangkit listrik tenaga panas bumi (PLTP) dari kepala sumur hingga gardu induk PLN/IPP dan menegaskan batas cakupan rekayasa permukaan agar tidak tumpang tindih dengan eksplorasi 3G maupun regulasi.</p>

<details>
<summary><h3>A. Anatomi Unit Pembangkit Panas Bumi dari Kepala Sumur ke Switchyard</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas anatomi unit pembangkit panas bumi dari kepala sumur ke switchyard pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memetakan alur energi fluida geothermal menjadi daya listrik sinkron pada unit PLTP komersial. (Sumber: DiPippo, Geothermal Power Plants: Principles, Applications, Case Studies and Environmental Impact, Ed. 4, Elsevier (2016), Bab 5 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Peta blok sistem pengumpulan uap (steam gathering system), pemisah mekanis, turbin, kondensor, sistem ekstraksi NCG, menara pendingin, serta generator dan transformator step-up.</li><li>Perbandingan tata letak unit dry steam (Kamojang/Darajat), single-flash (Ulubelu), double-flash (Salak/Sarulla), dan binary ORC (Sarulla/Sorik Marapi).</li><li>Pemisahan batas baterai (battery limit) antara tim lapangan uap (steamfield) dan tim operasi pembangkit (power plant).</li></ul>

<h4>Definisi & notasi</h4>
<p>P_bruto (MW): daya terminal generator; P_parasit (MW): konsumsi pompa sirkulasi, kipas menara pendingin, dan pompa vakum; P_neto (MW): daya terkirim ke jaringan; CF (%): faktor kapasitas tahunan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya neto dan produksi energi tahunan: P_neto = P_bruto - P_parasit; E_tahunan = P_neto * 8.760 * CF. Evaluasi efisiensi konversi permukaan relatif terhadap entalpi uap masuk katup kontrol utama.</p>

<h4>Contoh & latihan</h4>
<p>Unit PLTP berkapasitas P_bruto = 55,0 MW menanggung beban parasit P_parasit = 4,2 MW dengan CF = 92%. Diperoleh P_neto = 55,0 - 4,2 = 50,8 MW dan E_tahunan = 50,8 * 8.760 * 0,92 = 409.407,36 MWh/tahun. Latihan: hitung ulang jika beban kipas naik 0,6 MW saat suhu bola basah musim kemarau meningkat.</p>

<h4>Batas Cakupan</h4>
<p>Hanya memetakan arsitektur permukaan PLTP dan batas baterai operasi; tidak mengulang geologi reservoir maupun hukum termodinamika dasar.</p>

<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi seluruh bab peralatan mekanikal-elektrikal (Bab 2–17) dan studi armada Indonesia (Bab 18).</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kapasitas terpasang bruto sama dengan daya jual neto ke jaringan tanpa mengurangkan beban parasit unit.</p>

</details>

<details>
<summary><h3>B. Klasifikasi PLTP Berdasarkan Fase Fluida dan Tekanan Operasi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas klasifikasi pltp berdasarkan fase fluida dan tekanan operasi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan spesifikasi teknis unit dry steam, flash steam, backpressure, dan binary ORC di lapangan nyata. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5–8; Gupta & Roy, Geothermal Energy, Elsevier (2007), Bab 6.)</p>

<h4>Poin bahasan</h4>
<ul><li>Kriteria pemilihan teknologi berdasarkan entalpi fluida, fraksi kekeringan uap kepala sumur, serta kadar gas non-kondensabel (NCG).</li><li>Karakteristik unit backpressure (wellhead unit) berkapasitas 2–10 MW untuk percepatan monetisasi uap awal sebelum unit kondensasi penuh beroperasi.</li><li>Keunggulan fleksibilitas unit modular ORC pada brine bertemperatur sedang (130–175 derajat C).</li></ul>

<h4>Definisi & notasi</h4>
<p>h_0 (kJ/kg): entalpi spesifik fluida kepala sumur; x_wh (fraksi): kualitas uap di kepala sumur; SSC (kg/kWh atau ton/MWh): Specific Steam Consumption pada turbin kondensasi maupun backpressure.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan SSC: SSC = (m_uap * 3,6) / P_neto (ton/MWh). Unit kondensasi umumnya membutuhkan 6,5–8,5 ton/MWh, sedangkan unit backpressure membutuhkan 12–16 ton/MWh karena tekanan buang atmosferik.</p>

<h4>Contoh & latihan</h4>
<p>Jika sebuah unit kondensasi 55,0 MW bruto (50,8 MW neto) menyerap laju uap 100,0 kg/s (= 360 ton/jam), maka SSC_neto = 360 / 50,8 = 7,09 ton/MWh. Latihan: bandingkan SSC jika tekanan buang naik ke 1,05 bar abs (mode backpressure).</p>

<h4>Batas Cakupan</h4>
<p>Berfokus pada pemilihan konfigurasi mesin permukaan; tidak membahas metode pengeboran sumur produksi.</p>

<h4>Keterkaitan</h4>
<p>Menentukan pilihan turbin pada Bab 4 serta penukar kalor ORC pada Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memakai nilai SSC unit kondensasi untuk memproyeksikan kebutuhan uap unit wellhead backpressure.</p>

</details>

<details>
<summary><h3>C. Peran PLTP sebagai Pembangkit Beban Dasar dalam Sistem Kelistrikan</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas peran pltp sebagai pembangkit beban dasar dalam sistem kelistrikan pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan keunggulan keandalan PLTP sebagai pemikul beban dasar (baseload) dengan faktor ketersediaan tinggi. (Sumber: RUPTL PT PLN (Persero) & DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Karakteristik pembangkit beban dasar berbiaya marjinal bahan bakar nol dengan ketersediaan operasional di atas 90% per tahun.</li><li>Perbedaan respons dinamika beban antara PLTP (dibatasi gradien termal rotor turbin dan kestabilan kepala sumur) dan PLTG atau PLTA.</li><li>Kontribusi inersia putar generator sinkron PLTP dalam menjaga kestabilan frekuensi sistem Jawa-Bali dan Sumatra.</li></ul>

<h4>Definisi & notasi</h4>
<p>AF (%): Availability Factor; CF (%): Capacity Factor; H (kWs/kVA): konstanta inersia generator-turbin; R (%): droop governor.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi rasio beban dasar: AF = (T_operasi + T_standby) / 8.760 * 100%; CF = E_aktual / (P_rated * 8.760) * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Unit PLTP beroperasi 8.120 jam/tahun dengan keluaran rata-rata 52,0 MW pada rating 55,0 MW. AF = 8.120 / 8.760 * 100% = 92,69% dan CF = (52,0 * 8.120) / (55,0 * 8.760) * 100% = 87,64%. Latihan: hitung jam pemeliharaan maksimal agar AF tetap di atas 94%.</p>

<h4>Batas Cakupan</h4>
<p>Membahas profil operasi sistem tenaga listrik; tidak membahas tarif PPA dan regulasi panas bumi.</p>

<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan Bab 13 (sinkronisasi jaringan) dan Bab 14 (neraca daya neto).</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan Availability Factor dengan Capacity Factor tanpa memperhitungkan pembatasan keluaran (derating) musiman.</p>

</details>

<details>
<summary><h3>D. Batas Baterai Lapangan Uap (Steamfield) dan Pabrik Pembangkit (Power Plant)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas batas baterai lapangan uap (steamfield) dan pabrik pembangkit (power plant) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mendefinisikan titik serah terima fluida, tanggung jawab mutu uap, dan koordinasi kendali antara pengelola hulu dan hilir. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7; ASME PTC 12.2 / Praktik Operasi Steamfield.)</p>

<h4>Poin bahasan</h4>
<ul><li>Titik antarmuka fisik pada katup isolasi utama (Main Steam Isolation Valve/MSIV) atau header uap sebelum scrubber pembangkit.</li><li>Parameter serah terima kontrak pasokan uap (Steam Supply Agreement): tekanan, temperatur, superheat/dryness >= 99,9%, kadar NCG, dan batas silika/klorida.</li><li>Koordinasi katup pelepas (vent valve / rock muffler) saat terjadi trip turbin mendadak agar sumur produksi tidak perlu ditutup total.</li></ul>

<h4>Definisi & notasi</h4>
<p>p_interface (bar abs): tekanan serah terima di header pembangkit; TDS_uap (ppm): padatan terlarut terbawa tetesan air; Cl_max (ppm): batas klorida mencegah korosi retak tegang sudu.</p>

<h4>Rumus & prosedur</h4>
<p>Verifikasi batas mutu serah terima: dryness x >= 0,9995, kadar Na+K < 0,1 ppm, dan Cl- < 1,0 ppm di hilir scrubber sebelum masuk katup stop turbin (ESV).</p>

<h4>Contoh & latihan</h4>
<p>Pada tekanan serah terima 8,5 bar abs dengan laju uap 110 kg/s, kebocoran kelembaban 0,1% membawa 0,11 kg/s air brine. Jika brine mengandung 1.500 ppm klorida, beban klorida ke turbin mencapai 0,165 g/s (14,26 kg/hari). Latihan: hitung penurunan beban klorida jika scrubber memperbaiki dryness ke 99,98%.</p>

<h4>Batas Cakupan</h4>
<p>Membahas antarmuka operasional dan spesifikasi mutu fluida di permukaan; tidak membahas aspek hukum kontrak jual beli uap.</p>

<h4>Keterkaitan</h4>
<p>Menjadi acuan desain scrubber di Bab 3 serta kendali trip di Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan lonjakan kadar klorida akibat carryover brine sesaat ketika sumur baru dibuka ke header.</p>

</details>

<details>
<summary><h3>E. Standar Rekayasa, Kode Uji Kinerja, dan Keselamatan Instalasi PLTP</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas standar rekayasa, kode uji kinerja, dan keselamatan instalasi pltp pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenalkan rujukan kode internasional dan standar nasional yang mengatur perancangan serta uji terima peralatan PLTP. (Sumber: CTI Publication ATC-105, Acceptance Test Code for Water Cooling Towers (2019); ASME PTC 12.2 (1998/2010); IEEE Std C37.102.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penerapan ASME PTC 6 untuk uji kinerja turbin uap, ASME PTC 12.2 dan HEI Standards untuk kondensor permukaan, serta CTI ATC-105 untuk uji terima menara pendingin.</li><li>Standar kelistrikan IEEE Std C37.102 untuk proteksi generator sinkron dan SPLN/Grid Code PLN untuk interkoneksi tegangan tinggi.</li><li>Kode pipa tekan ASME B31.1 (Power Piping) dan bejana tekan ASME Section VIII Div. 1 untuk separator serta flasher.</li></ul>

<h4>Definisi & notasi</h4>
<p>ASME PTC: Performance Test Code; HEI: Heat Exchange Institute; CTI ATC-105: Cooling Technology Institute Acceptance Test Code.</p>

<h4>Rumus & prosedur</h4>
<p>Prosedur uji terima mengoreksi daya ukur terhadap kurva koreksi tekanan kondensor, suhu bola basah desain, dan kadar NCG aktual sesuai kontrak EPC.</p>

<h4>Contoh & latihan</h4>
<p>Pada uji CTI ATC-105, menara pendingin diuji dalam batas deviasi suhu bola basah +/- 8,5 derajat C, range +/- 20%, dan laju aliran sirkulasi +/- 10% dari titik desain untuk menghitung persentase kapabilitas termal menara. Latihan: periksa apakah uji dengan deviasi aliran 12% sah menurut kode.</p>

<h4>Batas Cakupan</h4>
<p>Membahas kode rekayasa peralatan dan pengujian fisik; tidak membahas audit perizinan lingkungan AMDAL.</p>

<h4>Keterkaitan</h4>
<p>Menjadi rujukan verifikasi desain pada Bab 3, 7, 9, 12, dan 17.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan uji terima menara pendingin saat beban kalor masih di bawah 80% atau suhu bola basah di luar batas toleransi kode.</p>

</details>

<details>
<summary><h3>F. Peta Alur Materi dan Keterkaitan Lintas Bab Buku 10</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 1 (Kerangka PLTP, Posisi dalam Sistem Tenaga, dan Batas Cakupan), membahas peta alur materi dan keterkaitan lintas bab buku 10 pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun peta jalan pembelajaran rekayasa PLTP dari hulu perpipaan permukaan hingga integrasi jaringan dan studi armada nasional. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 1, 5–10 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Kelompok I (Bab 2–3): pengumpulan fluida dua-fasa, pemisahan siklon, flasher, dan pemurnian uap.</li><li>Kelompok II (Bab 4–10): konversi energi pada turbin uap, kondensor, sistem vakum NCG, menara pendingin, serta siklus biner ORC.</li><li>Kelompok III (Bab 11–18): pengendalian scaling/korosi, sistem kelistrikan dan jaringan PLN/IPP, beban parasit, DCS/SCADA, operasi-overhaul, dan studi kasus PLTP Indonesia.</li></ul>

<h4>Definisi & notasi</h4>
<p>Notasi konsisten: p (bar abs), T (derajat C), h (kJ/kg), s (kJ/kg.K), m_dot (kg/s), W_dot (MW atau kW), Q_dot (kW atau MWth).</p>

<h4>Rumus & prosedur</h4>
<p>Ikuti urutan neraca massa dan energi berantai: massa uap dari Bab 2–3 menentukan daya turbin Bab 4–5, beban kalor kondensor Bab 7, laju ekstraksi NCG Bab 8, serta kebutuhan sirkulasi Bab 9.</p>

<h4>Contoh & latihan</h4>
<p>Sebagai ilustrasi integrasi: penurunan tekanan kondensor dari 0,14 bar ke 0,10 bar menaikkan daya turbin 4,5% (Bab 5), namun menuntut peningkatan kapasitas LRVP (Bab 8) dan aliran air pendingin (Bab 9). Latihan: telusuri dampak kenaikan NCG sebesar 0,5% terhadap ketiga sub-sistem tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Hanya memetakan struktur Buku 10; materi Buku 07–09 dan Buku 11 dirujuk sebatas antarmuka.</p>

<h4>Keterkaitan</h4>
<p>Mengikat keseluruhan 18 bab dalam satu benang merah neraca massa, energi, dan kelistrikan PLTP.</p>

<h4>Kesalahan umum</h4>
<p>Merancang subsistem secara terpisah tanpa menghitung umpan balik beban parasit terhadap daya neto pembangkit.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas rekayasa perpipaan permukaan dari kepala sumur produksi hingga header pembangkit, termasuk hidrodinamika aliran dua-fasa, ekspansi termal, dan isolasi termal.</p>

<details>
<summary><h3>A. Konfigurasi Jaringan Pipa Kepala Sumur ke Stasiun Separator</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 2 (Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur), membahas konfigurasi jaringan pipa kepala sumur ke stasiun separator pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan topologi pipa dua-fasa terpusat dan pemisahan terdesentralisasi di dekat klaster sumur. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5; Gupta & Roy, Geothermal Energy, Elsevier (2007), Bab 6.)</p>

<h4>Poin bahasan</h4>
<ul><li>Tata letak Wellhead Separator (pemisahan di pad sumur lalu pengiriman uap dan brine terpisah) versus Central Separator (pipa dua-fasa menuju pembangkit).</li><li>Pertimbangan topografi pegunungan vulkanik Indonesia terhadap kehilangan tekanan, slugging, dan biaya investasi pipa.</li><li>Penggunaan pipa cabang (branch line), manifold pengumpul, serta katup isolasi ganda di kepala sumur.</li></ul>

<h4>Definisi & notasi</h4>
<p>x (fraksi): kualitas uap; L_pipa (m): panjang jalur pipa; Delta_p (bar): rugi tekanan gesek dan elevasi.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi pemilihan topologi berdasarkan kecepatan superfisial uap dan risiko slug flow pada tanjakan curam; pemisahan di klaster dipilih bila jarak ke pembangkit melebihi 1,2–1,5 km.</p>

<h4>Contoh & latihan</h4>
<p>Pada sumur dengan laju total m_tot = 120,0 kg/s dan kualitas uap x = 0,25, laju massa uap m_uap = 120,0 * 0,25 = 30,0 kg/s dan brine 90,0 kg/s. Jika volume spesifik uap v_g = 0,24 m3/kg, debit volumetrik uap Q_v = 30,0 * 0,24 = 7,20 m3/s. Pada pipa berdiameter dalam D = 0,50 m (luas A = 0,1963 m2), kecepatan superfisial uap V_sg = 7,20 / 0,1963 = 36,67 m/s. Latihan: hitung ulang V_sg jika diameter pipa diperbesar menjadi 0,60 m.</p>

<h4>Batas Cakupan</h4>
<p>Membahas tata letak pipa permukaan dari master valve ke pembangkit; tidak membahas desain casing bawah permukaan.</p>

<h4>Keterkaitan</h4>
<p>Menjadi masukan tekanan masuk separator pada Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menyalurkan aliran dua-fasa mendaki lereng curam tanpa pemisah di klaster sehingga memicu getaran slugging hebat.</p>

</details>

<details>
<summary><h3>B. Hidrodinamika Aliran Dua-Fasa dan Pengendalian Slugging di Pipa</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 2 (Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur), membahas hidrodinamika aliran dua-fasa dan pengendalian slugging di pipa pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis rezim aliran dua-fasa (annular, stratified, slug) dan menghitung penurunan tekanan sepanjang jalur pipa uap-brine. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5; Bergman et al., Fundamentals of Heat and Mass Transfer, Ed. 8, Wiley (2017).)</p>

<h4>Poin bahasan</h4>
<ul><li>Peta rezim aliran Baker dan Taitel-Dukler untuk pipa horizontal serta miring pada fluida panas bumi.</li><li>Metode korelasi Lockhart-Martinelli dan Friedel dalam mengestimasi gradien tekanan friksi dua-fasa.</li><li>Pemasangan drip pot, peredam getaran (pipe dampener), dan pengaturan kemiringan pipa minimum untuk mencegah akumulasi kondensat.</li></ul>

<h4>Definisi & notasi</h4>
<p>X_LM: parameter Lockhart-Martinelli; Phi_L^2: pengali friksi dua-fasa; Re_g, Re_l: bilangan Reynolds fase gas dan cair.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung gradien tekanan dua-fasa: (dp/dz)_2f = Phi_L^2 * (dp/dz)_L, dengan (dp/dz)_L = f_L * (G_L^2) / (2 * D * rho_L).</p>

<h4>Contoh & latihan</h4>
<p>Jika gradien tekanan cairan tunggal (dp/dz)_L = 120 Pa/m dan pengali Lockhart-Martinelli Phi_L^2 = 18,5, maka gradien friksi dua-fasa mencapai 120 * 18,5 = 2.220 Pa/m (= 0,0222 bar/m) atau 2,22 bar per 100 m pipa. Latihan: hitung rugi tekanan total untuk jalur sepanjang 450 m.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada hidrodinamika pipa permukaan; tidak membahas aliran multifasa di dalam lubang sumur.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan desain drainase kondensat jalur uap pada Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan rumus Darcy-Weisbach fase tunggal untuk aliran dua-fasa sehingga meremehkan rugi tekanan hingga 5–10 kali lipat.</p>

</details>

<details>
<summary><h3>C. Desain Kompensasi Ekspansi Termal, Penyangga Pipa, dan Water Hammer</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 2 (Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur), membahas desain kompensasi ekspansi termal, penyangga pipa, dan water hammer pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang fleksibilitas mekanis pipa uap panas bumi terhadap pemuaian termal dan lonjakan tekanan transien. (Sumber: ASME B31.1 Power Piping; DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perhitungan pemuaian aksial pipa baja karbon ASTM A106 Gr. B saat dipanaskan dari suhu ambien 25 derajat C ke suhu uap 190 derajat C.</li><li>Pemilihan expansion loop (bentuk U/Z), expansion joint tipe bellows/hinged, serta tata letak anchor dan sliding shoe.</li><li>Mitigasi steam/water hammer melalui prosedur pemanasan pipa bertahap (warming-up) dan perangkap uap (steam trap) tipe termodinamik atau inverted bucket.</li></ul>

<h4>Definisi & notasi</h4>
<p>Delta_L (mm): pemuaian panjang; alpha_T (1/K): koefisien muai termal baja (~1,2e-5 /K); E_s (GPa): modulus elastisitas; sigma_th (MPa): tegangan termal tertahan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung pemuaian bebas: Delta_L = alpha_T * L * (T_op - T_amb). Untuk mencegah tegangan berlebih, pasang expansion loop setiap interval 80–120 m.</p>

<h4>Contoh & latihan</h4>
<p>Pipa sepanjang L = 100 m dipanaskan dari 25 derajat C ke 185 derajat C (Delta_T = 160 K) dengan alpha_T = 1,2e-5 /K. Pemuaian bebas Delta_L = 1,2e-5 * 100 * 160 = 0,192 m = 192 mm. Latihan: hitung tegangan tekan jika pipa ditahan kaku sepenuhnya dengan E_s = 200 GPa.</p>

<h4>Batas Cakupan</h4>
<p>Membahas mekanika struktur pipa permukaan sesuai ASME B31.1; tidak membahas desain fondasi sipil geoteknik.</p>

<h4>Keterkaitan</h4>
<p>Menjadi prasyarat prosedur warm-up jalur uap pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Membuka katup induk uap dengan cepat saat jalur pipa dingin masih terisi genangan air kondensat sehingga memicu water hammer destruktif.</p>

</details>

<details>
<summary><h3>D. Isolasi Termal Pipa Uap dan Pengendalian Kehilangan Panas serta Kondensasi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 2 (Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur), membahas isolasi termal pipa uap dan pengendalian kehilangan panas serta kondensasi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan ketebalan optimum isolasi kalsium silikat atau rockwool beserta pelindung aluminium jacketing untuk menekan kondensasi jalur. (Sumber: Bergman, Lavine, Incropera & DeWitt, Fundamentals of Heat and Mass Transfer, Ed. 8, Wiley (2017), Bab 3.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perhitungan laju kehilangan kalor konduksi-konveksi pada silinder berisolasi dan penentuan jari-jari kritis isolasi.</li><li>Dampak kehilangan kalor sepanjang pipa uap terhadap penurunan kualitas uap (wetness) dan pembentukan kondensat korosif.</li><li>Perlindungan weatherproofing jacketing aluminium/stainless steel terhadap curah hujan tinggi di daerah pegunungan tropis.</li></ul>

<h4>Definisi & notasi</h4>
<p>q_loss (W/m): rugi kalor per meter pipa; k_ins (W/m.K): konduktivitas termal isolasi; r_1, r_2 (m): jari-jari dalam dan luar isolasi; h_fg (kJ/kg): kalor laten penguapan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung rugi kalor silinder: q_loss = (2 * pi * (T_uap - T_amb)) / (ln(r_2/r_1)/k_ins + 1/(h_luar * r_2)); laju kondensasi m_kond = (q_loss * L) / (h_fg * 1.000).</p>

<h4>Contoh & latihan</h4>
<p>Pipa D_luar = 0,508 m (r_1 = 0,254 m) dilapisi isolasi tebal 75 mm (r_2 = 0,329 m, k_ins = 0,055 W/m.K) pada T_uap = 180 derajat C, T_amb = 22 derajat C, dan h_luar = 15 W/m2.K. Tahanan total = ln(0,329/0,254)/0,055 + 1/(15*0,329) = 4,705 + 0,203 = 4,908 m.K/W. Maka q_loss = 2 * pi * 158 / 4,908 = 202,27 W/m. Untuk pipa 500 m (h_fg = 2.015 kJ/kg), kondensasi m_kond = (202,27 * 500) / 2.015.000 = 0,0502 kg/s. Latihan: hitung penghematan uap jika tebal isolasi dinaikkan menjadi 100 mm.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada isolasi termal jalur uap pembangkit; tidak membahas isolasi akustik ruang turbin.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan beban kerja steam trap menuju scrubber Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan jacketing aluminium bocor sehingga rockwool basah oleh air hujan dan kehilangan daya isolasinya hingga 5 kali lipat.</p>

</details>

<details>
<summary><h3>E. Peralatan Kepala Sumur, Silencer (Rock Muffler), dan Katup Pelepas Darurat</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 2 (Sistem Pengumpulan Uap (Steam Gathering System), Pipa Dua-Fasa, dan Kepala Sumur), membahas peralatan kepala sumur, silencer (rock muffler), dan katup pelepas darurat pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguraikan fungsi perlengkapan keselamatan kepala sumur dan peredam bising pelepasan uap saat start-up atau trip unit. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7; ASME Section VIII Div. 1.)</p>

<h4>Poin bahasan</h4>
<ul><li>Susunan X-mas tree panas bumi: master valve, wing valve, kill valve, spool piece, dan orifice plate pengukur laju alir.</li><li>Konstruksi silencer (vertical twin-cyclone muffler / rock muffler) untuk memisahkan brine dan meredam kebisingan pelepasan uap di bawah 85 dBA.</li><li>Katup pengaman pegas (Safety Relief Valve) dan rupture disc sebagai proteksi tekanan berlebih pada header uap.</li></ul>

<h4>Definisi & notasi</h4>
<p>SPL (dBA): Sound Pressure Level; P_set (bar g): tekanan buka katup pengaman; MAWP (bar g): Maximum Allowable Working Pressure.</p>

<h4>Rumus & prosedur</h4>
<p>Tetapkan tekanan set SRV <= MAWP jalur pipa (umumnya 10–15% di atas tekanan operasi normal) dengan kapasitas buang minimal 100% aliran penuh klaster.</p>

<h4>Contoh & latihan</h4>
<p>Header bertekanan operasi 8,5 bar g memiliki MAWP 11,0 bar g. Katup kontrol bypass membuka bertahap pada 9,2 bar g, sedangkan SRV mekanis diset pada 10,8 bar g agar tidak terjadi lifting prematur. Latihan: tentukan diameter orifice aliran kritis jika kapasitas buang 60 kg/s pada 10,8 bar g.</p>

<h4>Batas Cakupan</h4>
<p>Membahas perangkat kepala sumur di atas master valve dan peredam bising; tidak membahas uji sumur (well testing) eksplorasi.</p>

<h4>Keterkaitan</h4>
<p>Menjadi pelindung awal sebelum aliran masuk ke separator dan scrubber di Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Membuang uap langsung ke atmosfer tanpa rock muffler berair sehingga memicu polusi suara >115 dBA dan semburan brine berkerak.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merinci peralatan pemisahan fasa uap-cair bertekanan, pencucian uap untuk menekan carryover silika/klorida, serta pembuangan brine ke sistem reinjeksi.</p>

<details>
<summary><h3>A. Prinsip Kerja dan Dimensi Separator Siklon Vertikal Webre</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 3 (Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)), membahas prinsip kerja dan dimensi separator siklon vertikal webre pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang bejana pemisah siklon vertikal untuk memisahkan tetesan brine dari aliran uap dua-fasa dengan efisiensi di atas 99,9%. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5, Seksi Cyclone Separators.)</p>

<h4>Poin bahasan</h4>
<ul><li>Geometri separator siklon vertikal tipe Webre: nosel masuk tangensial, silinder pemisah, pipa tegak keluaran uap (steam exit pipe), dan dasar keluaran brine.</li><li>Kecepatan masuk optimum (25–40 m/s) untuk menghasilkan gaya sentrifugal tinggi tanpa memicu re-entrainment film cair di dinding bejana.</li><li>Penentuan waktu tinggal cairan di bagian bawah bejana untuk menjaga level stabil sebelum katup kontrol level (LCV).</li></ul>

<h4>Definisi & notasi</h4>
<p>a_c (m/s2): percepatan sentrifugal; v_in (m/s): kecepatan masuk tangensial; R_sep (m): jari-jari bejana siklon; d_p (mikrometer): diameter tetesan cair.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung percepatan sentrifugal a_c = v_in^2 / R_sep dan kecepatan pengendapan terminal tetesan (hukum Stokes termodifikasi): v_t = ((rho_l - rho_g) * d_p^2 * a_c) / (18 * mu_g).</p>

<h4>Contoh & latihan</h4>
<p>Separator berdiameter D_sep = 1,8 m (R_sep = 0,9 m) menerima aliran pada v_in = 32,0 m/s. Percepatan sentrifugal a_c = 32,0^2 / 0,9 = 1.137,78 m/s2 (sekitar 116 kali gravitasi). Untuk tetesan d_p = 50 mikrometer (5e-5 m), rho_l = 880 kg/m3, rho_g = 3,8 kg/m3, mu_g = 1,5e-5 Pa.s, kecepatan migrasi v_t = ((880 - 3,8) * (5e-5)^2 * 1.137,78) / (18 * 1,5e-5) = 9,2307 m/s. Latihan: hitung ulang v_t bila ukuran tetesan mengecil menjadi 20 mikrometer.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada perancangan mekanis dan aerodinamika internal separator; tidak membahas kimia silika secara mendalam.</p>

<h4>Keterkaitan</h4>
<p>Hasil pemisahan uap berlanjut ke scrubber (Subbab C) dan brine ke flasher (Subbab B) atau reinjeksi.</p>

<h4>Kesalahan umum</h4>
<p>Menaikkan kecepatan nosel masuk melampaui 50 m/s dengan harapan pemisahan membaik, padahal justru merobek lapisan film air menjadi kabut halus.</p>

</details>

<details>
<summary><h3>B. Flasher Tekanan Rendah pada Konfigurasi Double-Flash dan Pengendalian Level</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 3 (Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)), membahas flasher tekanan rendah pada konfigurasi double-flash dan pengendalian level pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan desain bejana flasher tahap kedua untuk mengekstrak tambahan uap dari brine keluaran separator primer. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mekanisme penurunan tekanan isentalpik melintasi katup kontrol atau pelat orifice menuju bejana flasher bertekanan lebih rendah (misalnya 2,0–3,0 bar abs).</li><li>Pengaturan level brine menggunakan Level Control Valve (LCV) dan pengaman level tinggi-tinggi (High-High Level Trip) mencegah air masuk ke jalur uap.</li><li>Perimbangan antara tambahan daya turbin LP dan risiko polimerisasi silika akibat penurunan suhu brine di flasher.</li></ul>

<h4>Definisi & notasi</h4>
<p>h_f1 (kJ/kg): entalpi brine masuk flasher; h_f2, h_g2 (kJ/kg): entalpi cair dan uap jenuh pada tekanan flasher; x_2: fraksi uap hasil flash kedua.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung fraksi uap flash kedua melalui kesetimbangan entalpi isentalpik: x_2 = (h_f1 - h_f2) / (h_g2 - h_f2).</p>

<h4>Contoh & latihan</h4>
<p>Brine jenuh dari separator primer pada 8,0 bar abs (T = 170,4 derajat C, h_f1 = 720,9 kJ/kg) dengan laju 90,0 kg/s diekspansikan ke flasher 2,0 bar abs (h_f2 = 504,7 kJ/kg, h_fg2 = 2.201,6 kJ/kg). Fraksi uap x_2 = (720,9 - 504,7) / 2.201,6 = 0,0982 (9,82%), menghasilkan tambahan uap LP sebesar 90,0 * 0,0982 = 8,84 kg/s. Latihan: hitung tambahan uap jika tekanan flasher diturunkan ke 1,5 bar abs.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain dan kendali bejana flasher; tidak membahas siklus termodinamika teoretis umum.</p>

<h4>Keterkaitan</h4>
<p>Uap LP dari flasher masuk ke turbin LP pada Bab 4, sementara risiko silika dibahas di Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Mengoperasikan flasher pada tekanan terlalu rendah sehingga suhu brine anjlok di bawah batas kelarutan silika amorf.</p>

</details>

<details>
<summary><h3>C. Scrubber, Demister (Wire Mesh / Vane Pack), dan Pemurnian Uap</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 3 (Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)), membahas scrubber, demister (wire mesh / vane pack), dan pemurnian uap pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang tahap pemolesan uap akhir sebelum turbin untuk menyingkirkan kabut air dan pengotor korosif. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbedaan mekanisme tangkap tetesan pada demister anyaman kawat (wire mesh pad) dan pengarah sirip (chevron vane pack).</li><li>Sistem pencucian uap (steam washing) dengan injeksi air kondensat murni di hulu scrubber pada lapangan yang memiliki carryover klorida atau boron.</li><li>Pemantauan beda tekanan (Delta_p) melintasi demister sebagai indikator penyumbatan kerak.</li></ul>

<h4>Definisi & notasi</h4>
<p>K_s (m/s): konstanta Souders-Brown; V_max (m/s): kecepatan uap maksimum di penampang demister; Delta_p_demister (mbar): rugi tekan demister.</p>

<h4>Rumus & prosedur</h4>
<p>Tentukan kecepatan uap kritis Souders-Brown: V_max = K_s * sqrt((rho_l - rho_g) / rho_g), dengan K_s berkisar 0,07–0,10 m/s untuk wire mesh vertikal.</p>

<h4>Contoh & latihan</h4>
<p>Pada tekanan uap 7,5 bar abs (rho_l = 899 kg/m3, rho_g = 3,91 kg/m3) dan K_s = 0,085 m/s, kecepatan desain maksimum V_max = 0,085 * sqrt((899 - 3,91) / 3,91) = 1,286 m/s. Untuk laju uap 95 kg/s (debit 24,30 m3/s), luas penampang scrubber minimum = 24,30 / 1,286 = 18,90 m2 (diameter ~4,91 m). Latihan: hitung ulang diameter jika memakai vane pack dengan K_s = 0,14 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Membahas pemurnian uap mekanis di hilir separator; tidak membahas kimia inhibitor korosi.</p>

<h4>Keterkaitan</h4>
<p>Melindungi katup dan sudu turbin pada Bab 4–6 dari erosi dan stress corrosion cracking.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan kecepatan aliran melampaui batas Souders-Brown sehingga tetesan air tertiup kembali (re-entrainment) menuju turbin.</p>

</details>

<details>
<summary><h3>D. Perangkap Uap (Steam Trap) dan Sistem Drainase Kondensat Jalur Uap</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 3 (Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)), membahas perangkap uap (steam trap) dan sistem drainase kondensat jalur uap pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengelola pembuangan kondensat kontinu di sepanjang header uap agar kualitas uap tetap di atas 99,95%. (Sumber: ASME B31.1 & Spirax Sarco Steam Engineering Principles (Drainage of Steam Mains).)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemilihan jenis steam trap berkapasitas tinggi untuk tekanan panas bumi: float-and-thermostatic dan inverted bucket.</li><li>Penempatan drip leg berukuran tepat pada titik terendah jalur pipa dan tepat di hulu Main Steam Stop Valve.</li><li>Pengaliran kondensat drainase menuju kolam penampungan atau jalur reinjeksi panas agar tidak memicu flash steam berlebih.</li></ul>

<h4>Definisi & notasi</h4>
<p>SF (faktor pengali): safety factor kapasitas steam trap (umumnya 2–3 kali beban kondensasi tunak); p_diff (bar): beda tekan melintasi trap.</p>

<h4>Rumus & prosedur</h4>
<p>Kapasitas desain trap Q_trap = SF * m_kond_start-up; pastikan p_back tidak melebihi batas buka katup apung.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah jalur uap berisolasi menghasilkan kondensat tunak 0,05 kg/s (180 kg/jam), namun saat pemanasan awal (warm-up) beban melonjak 4 kali menjadi 720 kg/jam. Dengan faktor aman 2,0, dipilih steam trap berkapasitas minimal 1.440 kg/jam pada beda tekan 6,0 bar. Latihan: hitung diameter pipa drip leg jika kecepatan air dibatasi 0,5 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Membahas perangkap kondensat di jalur pipa uap utama; tidak membahas drainase selubung turbin.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi isolasi pipa Bab 2 dan prosedur start-up Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Memasang pipa drip leg berdiameter terlalu kecil (misalnya 1 inci pada header 24 inci) sehingga kondensat berkecepatan tinggi melompati lubang drainase.</p>

</details>

<details>
<summary><h3>E. Kolam Penampungan Brine (Brine Pond), Pompa Reinjeksi, dan Keselamatan Tekanan</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 3 (Separator Siklon, Flasher, dan Pengendali Mutu Uap (Scrubber & Demister)), membahas kolam penampungan brine (brine pond), pompa reinjeksi, dan keselamatan tekanan pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengelola pembuangan brine hasil pemisahan secara aman ke sumur reinjeksi bertekanan maupun gravitasi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbandingan sistem reinjeksi panas bertekanan langsung (hot pressurized reinjection) untuk menahan silika tetap di atas batas jenuh vs reinjeksi dingin melalui kolam.</li><li>Pengaturan level separator menggunakan dual control valve (normal + dump valve ke brine pond darurat).</li><li>Spesifikasi pompa sentrifugal multistage untuk reinjeksi brine bertemperatur 140–170 derajat C dengan perhatian pada NPSH available.</li></ul>

<h4>Definisi & notasi</h4>
<p>NPSHa (m): Net Positive Suction Head Available; p_v (bar abs): tekanan uap jenuh brine; z_s (m): elevasi bejana di atas sumbu pompa.</p>

<h4>Rumus & prosedur</h4>
<p>Pastikan NPSHa > NPSHr + 1,5 m, dengan NPSHa = (p_sep - p_v)/(rho_l * g) + z_s - h_f_suction. Karena brine di separator berada pada kondisi jenuh (p_sep = p_v), maka NPSHa sepenuhnya berasal dari tinggi statis z_s dikurangi rugi gesek hisap.</p>

<h4>Contoh & latihan</h4>
<p>Separator beroperasi pada kondisi jenuh sehingga p_sep - p_v = 0. Jika elevasi level air terendah separator berada z_s = 6,5 m di atas sumbu pompa dan rugi gesek pipa hisap h_f = 1,2 m, maka NPSHa = 0 + 6,5 - 1,2 = 5,3 m. Bila pompa membutuhkan NPSHr = 3,5 m, margin aman terpenuhi (5,3 > 5,0 m). Latihan: hitung elevasi minimum bila suhu brine sedikit subcooled sebesar 2 derajat C.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan brine permukaan hingga flens pompa reinjeksi; tidak membahas hidrolika reservoir injeksi.</p>

<h4>Keterkaitan</h4>
<p>Terhubung dengan pengendalian kerak silika pada Bab 11 dan manajemen lingkungan Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Memasang pompa reinjeksi terlalu tinggi atau dengan pipa hisap panjang berbelok-belok sehingga terjadi kavitasi berat.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas arsitektur mekanis turbin uap panas bumi, perbedaan konstruksi dengan turbin pembangkit fosil, serta konfigurasi multi-tekanan.</p>

<details>
<summary><h3>A. Karakteristik Khusus Turbin Uap Panas Bumi Dibandingkan Turbin Fosil</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 4 (Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure), membahas karakteristik khusus turbin uap panas bumi dibandingkan turbin fosil pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan adaptasi desain material, celah sudu, dan tekanan masuk rendah pada turbin panas bumi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7; Dixon & Hall, Fluid Mechanics and Thermodynamics of Turbomachinery, Ed. 7 (2014).)</p>

<h4>Poin bahasan</h4>
<ul><li>Operasi pada tekanan masuk rendah (5–10 bar abs) dan suhu rendah (155–185 derajat C) yang menuntut volume aliran uap sangat besar per MW dibandingkan PLTU batubara.</li><li>Konfigurasi aliran ganda (double-flow) untuk menyeimbangkan gaya aksial dan menampung luas annulus buang yang besar.</li><li>Pemilihan material rotor dan casing tahan H2S, CO2, dan klorida (baja paduan Cr-Mo-V rendah kekuatan luluh untuk mencegah Sulfide Stress Cracking).</li></ul>

<h4>Definisi & notasi</h4>
<p>v_exhaust (m3/kg): volume spesifik uap keluar turbin; A_annulus (m2): luas sapuan sudu tingkat akhir; HRC: skala kekerasan Rockwell C (dibatasi <= 22 HRC pada lingkungan H2S).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung luas annulus tingkat akhir: A_annulus = (m_uap * x_out * v_g_out) / V_axial_out, dengan kecepatan aksial keluar umumnya dijaga 180–240 m/s untuk membatasi rugi energi kinetik buang (leaving loss).</p>

<h4>Contoh & latihan</h4>
<p>Turbin 55 MW melewatkan m_uap = 100 kg/s ke kondensor 0,10 bar abs (v_g = 14,67 m3/kg, kualitas uap keluar x_out = 0,88). Debit volumetrik keluar = 100 * 0,88 * 14,67 = 1.290,96 m3/s. Dengan kecepatan aksial 210 m/s, luas annulus total = 1.290,96 / 210 = 6,15 m2 (atau 3,075 m2 per sisi pada turbin double-flow). Latihan: hitung panjang sudu akhir jika diameter rata-rata rotor 1,35 m.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada spesifikasi mekanis turbin panas bumi; tidak membahas turbin uap superkritikal PLTU.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan aerodinamika sudu pada Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan baja berkekuatan sangat tinggi (>24 HRC) pada rotor atau baut turbin yang memicu retak getas akibat paparan H2S.</p>

</details>

<details>
<summary><h3>B. Konfigurasi Turbin Single-Flash dan Dry Steam</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 4 (Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure), membahas konfigurasi turbin single-flash dan dry steam pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis kinerja dan tata letak mekanis turbin single-admission pada lapangan uap kering dan dominasi air satu tahap. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7.)</p>

<h4>Poin bahasan</h4>
<ul><li>Kesamaan struktur internal turbin dry steam (Kamojang/Darajat) dan single-flash (Ulubelu) sebagai mesin kondensasi satu tekanan masuk.</li><li>Susunan tingkat tekanan (impulse-reaction atau full reaction) dan pengurangan jumlah tingkat (umumnya 5–8 tingkat per aliran) akibat penurunan entalpi yang kecil.</li><li>Desain rumah katup masuk ganda (kiri-kanan) untuk meminimalkan kehilangan tekanan di saluran masuk.</li></ul>

<h4>Definisi & notasi</h4>
<p>dh_is (kJ/kg): penurunan entalpi isentropik total; eta_t: efisiensi internal turbin; W_turbin (MW): daya poros turbin.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya poros turbin: W_turbin = m_uap * dh_is * eta_t / 1.000 (MW).</p>

<h4>Contoh & latihan</h4>
<p>Turbin single-flash menerima m_uap = 80,0 kg/s dengan dh_is = 520,0 kJ/kg dan efisiensi internal eta_t = 0,83. Daya poros W_turbin = 80,0 * 520,0 * 0,83 / 1.000 = 34,53 MW. Latihan: hitung perubahan daya jika tekanan masuk turun sehingga dh_is menjadi 485 kJ/kg.</p>

<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi mesin satu tekanan masuk; tidak membahas ulang perhitungan flasher di Bab 3.</p>

<h4>Keterkaitan</h4>
<p>Dibandingkan langsung dengan turbin dual-admission pada Subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan rugi tekanan pada katup penghenti dan katup pengatur (throttling loss) saat menghitung entalpi masuk tingkat pertama.</p>

</details>

<details>
<summary><h3>C. Konfigurasi Turbin Double-Flash (Dual-Admission / Dual-Pressure)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 4 (Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure), membahas konfigurasi turbin double-flash (dual-admission / dual-pressure) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguraikan mekanisme pencampuran uap tekanan tinggi (HP) dan tekanan rendah (LP) di dalam satu selubung turbin. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 6.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemasukan uap HP di tingkat pertama dan pemasukan uap LP melalui nosel pencampur di tingkat menengah setelah tekanan uap HP turun menyamai tekanan LP.</li><li>Perbandingan turbin satu poros dual-admission (seperti Salak/Sarulla) versus dua turbin HP dan LP terpisah yang menggerakkan satu generator (tandem compound).</li><li>Pengendalian katup LP agar tidak terjadi aliran balik atau gangguan profil tekanan pada sudu tingkat HP akhir.</li></ul>

<h4>Definisi & notasi</h4>
<p>m_HP, m_LP (kg/s): laju uap tekanan tinggi dan rendah; dh_is1, dh_is2 (kJ/kg): penurunan entalpi masing-masing segmen; W_tot (MW): daya total.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya gabungan: W_tot = (m_HP * dh_is_HP * eta_HP + m_LP * dh_is_LP * eta_LP) / 1.000, atau dipisah antara tingkat sebelum dan sesudah titik pencampuran LP.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah unit double-flash menghasilkan W_HP = 80,0 * 520,0 * 0,83 / 1.000 = 34,53 MW pada jalur HP dan menerima uap LP sebesar 18,0 kg/s dengan dh_is_LP = 340,0 kJ/kg dan eta_LP = 0,81 sehingga W_LP = 18,0 * 340,0 * 0,81 / 1.000 = 4,96 MW. Daya total poros mencapai 34,53 + 4,96 = 39,49 MW. Latihan: hitung persentase kenaikan daya akibat penambahan jalur LP.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur dual-admission pada turbin uap; tidak membahas sistem hybrid flash-binary.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan keluaran uap LP dari flasher pada Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan tekanan katup LP secara kaku tanpa kompensasi penurunan tekanan tahap HP saat beban parsial.</p>

</details>

<details>
<summary><h3>D. Turbin Backpressure (Non-Condensing / Wellhead Unit)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 4 (Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure), membahas turbin backpressure (non-condensing / wellhead unit) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi peran, konstruksi ringkas, dan batasan efisiensi turbin tanpa kondensor di kepala sumur. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14; Gupta & Roy (2007).)</p>

<h4>Poin bahasan</h4>
<ul><li>Konstruksi turbin satu atau dua tingkat (Curtis wheel / Rateau stage) yang membuang uap langsung ke atmosfer melalui peredam suara.</li><li>Keunggulan biaya modal rendah, waktu konstruksi cepat (6–12 bulan), dan tidak memerlukan menara pendingin maupun pasokan air make-up.</li><li>Pemanfaatan pada sumur ber-NCG sangat tinggi (>5–10%) di mana sistem ekstraksi gas kondensor menjadi tidak ekonomis.</li></ul>

<h4>Definisi & notasi</h4>
<p>p_exh (bar abs): tekanan buang atmosferik lokal (~0,85–1,01 bar abs sesuai ketinggian gunung); m_spesifik (kg/s per MW): kebutuhan uap per MW.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi penurunan entalpi terbatas pada rasio tekanan p_in / p_exh; tanpa vakum kondensor, daya per kg uap turun sekitar 40–50% dibanding unit kondensasi.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah lapangan di ketinggian 1.600 m mdpl memiliki tekanan atmosfer 0,84 bar abs. Unit backpressure menerima uap 8,0 bar abs (h_in = 2.769 kJ/kg) dan membuang ke 0,90 bar abs dengan dh_is = 370 kJ/kg serta eta_t = 0,72. Untuk menghasilkan 5,0 MW poros, dibutuhkan uap m_uap = 5.000 / (370 * 0,72) = 18,77 kg/s (SSC = 13,51 ton/MWh). Latihan: hitung kebutuhan uap jika unit menggunakan kondensor 0,10 bar abs.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain dan kelayakan teknis unit backpressure; tidak membahas proyeksi finansial investasi.</p>

<h4>Keterkaitan</h4>
<p>Terhubung dengan Bab 8 mengenai batas ekonomis ekstraksi NCG tinggi.</p>

<h4>Kesalahan umum</h4>
<p>Membuang uap buang turbin backpressure tanpa sistem pemantauan H2S ambien di sekitar kepala sumur.</p>

</details>

<details>
<summary><h3>E. Sistem Pelumasan, Segel Labirin (Gland Seal), dan Bantalan Turbin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 4 (Turbin Uap Panas Bumi: Konfigurasi Single-Flash, Double-Flash, Dry Steam, dan Backpressure), membahas sistem pelumasan, segel labirin (gland seal), dan bantalan turbin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merinci subsistem pendukung mekanis yang menjaga keandalan putaran rotor turbin pada 3.000 atau 3.600 rpm. (Sumber: Dixon & Hall, Fluid Mechanics and Thermodynamics of Turbomachinery, Ed. 7 (2014); Praktik Operasi Turbin Uap.)</p>

<h4>Poin bahasan</h4>
<ul><li>Bantalan jurnal (tilting-pad journal bearing) dan bantalan aksial (thrust bearing) untuk menahan gaya dorong uap pada poros.</li><li>Sistem segel labirin (labyrinth gland seal) dengan suplai uap perapat (gland steam) bertekanan sedikit di atas atmosfer untuk mencegah kebocoran udara masuk ke sisi vakum dan uap H2S keluar ke ruang turbin.</li><li>Sistem oli pelumas utama (Main Oil Pump, Auxiliary Oil Pump, DC Emergency Oil Pump, dan pendingin oli).</li></ul>

<h4>Definisi & notasi</h4>
<p>p_gland (bar g): tekanan header uap perapat (~0,15–0,25 bar g); T_bearing_max (derajat C): batas alarm suhu logam bantalan (umumnya 105–115 derajat C).</p>

<h4>Rumus & prosedur</h4>
<p>Kendalikan tekanan header gland steam secara otomatis oleh regulator agar selisih tekanan positif terjaga pada sisi atmosfer maupun sisi vakum kondensor selama start-up hingga beban penuh.</p>

<h4>Contoh & latihan</h4>
<p>Jika pompa oli utama mengalami kegagalan dan tekanan header oli turun di bawah 1,2 bar g, Auxiliary Oil Pump AC aktif seketika; bila daya AC padam (blackout), DC Emergency Oil Pump bertenaga baterai 110 V DC otomatis berjalan selama coast-down rotor (~25 menit) agar bantalan tidak rusak. Latihan: hitung volume tangki penampungan oli minimal untuk waktu tinggal 5 menit pada aliran 250 L/menit.</p>

<h4>Batas Cakupan</h4>
<p>Membahas subsistem mekanis bantalan dan perapat poros; tidak membahas pelumasan gearbox ORC (Bab 10).</p>

<h4>Keterkaitan</h4>
<p>Menjadi bagian penting dalam urutan start-up dan proteksi trip pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan uap perapat tanpa memutar rotor terlebih dahulu (tanpa turning gear) sehingga poros melengkung akibat pemanasan tidak merata (thermal bow).</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis konversi energi di dalam sudu tetap dan sudu gerak turbin uap basah, penurunan efisiensi akibat kondensasi di dalam turbin, serta proteksi erosi tetesan air.</p>

<details>
<summary><h3>A. Segitiga Kecepatan, Derajat Reaksi, dan Kerja Spesifik Tingkat Turbin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 5 (Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin), membahas segitiga kecepatan, derajat reaksi, dan kerja spesifik tingkat turbin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan persamaan Euler turbomesin pada segitiga kecepatan masuk dan keluar sudu gerak turbin. (Sumber: Dixon & Hall, Fluid Mechanics and Thermodynamics of Turbomachinery, Ed. 7, Butterworth-Heinemann (2014), Bab 4.)</p>

<h4>Poin bahasan</h4>
<ul><li>Hubungan kecepatan keliling sudu U, kecepatan absolut uap C, dan kecepatan relatif W pada tingkat impuls (R = 0) versus reaksi 50% (R = 0,5).</li><li>Optimasi rasio kecepatan sudu-terhadap-uap (U/C_1) untuk mencapai efisiensi diagram maksimum.</li><li>Distribusi penurunan entalpi antar-tingkat agar kerja terbagi merata dari tingkat pertama hingga tingkat akhir.</li></ul>

<h4>Definisi & notasi</h4>
<p>U (m/s): kecepatan tangensial sudu; C_1, C_2 (m/s): kecepatan absolut masuk dan keluar sudu gerak; C_u1, C_u2 (m/s): komponen tangensial C; R: derajat reaksi.</p>

<h4>Rumus & prosedur</h4>
<p>Persamaan kerja spesifik Euler: w_stage = U * (C_u1 - C_u2) / 1.000 (kJ/kg, perhatikan konvensi tanda berlawanan untuk C_u2); efisiensi diagram maksimum tercapai saat U/C_1 ~ 0,5*cos(alpha_1) pada impuls dan cos(alpha_1) pada reaksi 50%.</p>

<h4>Contoh & latihan</h4>
<p>Pada tingkat turbin berputar 3.000 rpm dengan diameter rata-rata 1,10 m, kecepatan keliling U = pi * 1,10 * 3.000 / 60 = 172,79 m/s. Jika C_u1 = 340 m/s dan C_u2 = -20 m/s (arah berlawanan), kerja spesifik w_stage = 172,79 * (340 - (-20)) / 1.000 = 62,20 kJ/kg. Latihan: hitung jumlah tingkat yang dibutuhkan untuk total dh = 490 kJ/kg jika beban per tingkat seragam.</p>

<h4>Batas Cakupan</h4>
<p>Membahas aerodinamika satu tingkat turbin; tidak membahas dinamika rotor getaran lateral.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar pemahaman rugi kebasahan pada Subbab B.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan perubahan besar tinggi sudu antara tingkat awal dan tingkat akhir sehingga kecepatan aksial melonjak tidak terkendali.</p>

</details>

<details>
<summary><h3>B. Aturan Baumann dan Penurunan Efisiensi Akibat Kebasahan Uap (Wetness Loss)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 5 (Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin), membahas aturan baumann dan penurunan efisiensi akibat kebasahan uap (wetness loss) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung penalti efisiensi isentropik turbin akibat pembentukan tetesan air selama ekspansi di daerah dua-fasa. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5; Dixon & Hall (2014), Bab 4.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mekanisme rugi pengereman (braking loss) akibat tetesan air bergerak lebih lambat daripada uap dan menumbuk punggung sudu gerak.</li><li>Formulasi klasik Aturan Baumann: penurunan efisiensi isentropik sekitar 1% untuk setiap 1% rata-rata kadar air (kebasahan) di dalam tingkat turbin.</li><li>Perhitungan kualitas uap rata-rata pada tingkat masuk kering hingga tingkat keluar basah (umumnya x_out 0,86–0,90).</li></ul>

<h4>Definisi & notasi</h4>
<p>eta_dry: efisiensi tingkat kondisi kering; eta_wet: efisiensi terkoreksi basah; y_avg: fraksi kebasahan rata-rata ((y_in + y_out)/2); alpha_B: koefisien Baumann (~1,0).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung efisiensi basah: eta_wet = eta_dry * (1 - alpha_B * y_avg).</p>

<h4>Contoh & latihan</h4>
<p>Tingkat turbin memiliki efisiensi kering eta_dry = 0,86. Uap masuk dalam kondisi jenuh kering (y_in = 0,00) dan keluar dengan kebasahan y_out = 0,12 (x_out = 0,88). Kebasahan rata-rata y_avg = (0,00 + 0,12) / 2 = 0,06 (6%). Dengan alpha_B = 1,0, efisiensi terkoreksi Baumann adalah eta_wet = 0,86 * (1 - 1,0 * 0,06) = 0,8084 atau 80,84%. Latihan: hitung efisiensi jika uap masuk sudah memiliki kebasahan 1% akibat kegagalan scrubber.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada koreksi kebasahan Aturan Baumann pada turbin basah; tidak membahas siklus pemanasan ulang (reheat).</p>

<h4>Keterkaitan</h4>
<p>Menentukan batas aman kualitas uap keluar serta desain drainase internal pada Subbab C.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan efisiensi kering katalog turbin untuk memprediksi keluaran daya PLTP tanpa menerapkan koreksi Baumann.</p>

</details>

<details>
<summary><h3>C. Erosi Tetesan Air (Water Droplet Erosion), Perisai Stellite, dan Drainase Antar-Tingkat</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 5 (Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin), membahas erosi tetesan air (water droplet erosion), perisai stellite, dan drainase antar-tingkat pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang perlindungan mekanis sudu tingkat akhir terhadap erosi tumbukan tetesan air berkecepatan tinggi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mekanisme water droplet erosion pada tepi depan (leading edge) sudu akhir yang memiliki kecepatan ujung (tip speed) 350–450 m/s.</li><li>Pemasangan perisai pengeras paduan kobalt-kromium (Stellite) atau pengerasan induksi/laser pada tepi depan sudu tingkat terakhir.</li><li>Alur pembuangan air (moisture removal grooves / extraction slots) pada selubung di antara tingkat turbin akhir untuk menyedot air terkumpul menuju kondensor.</li></ul>

<h4>Definisi & notasi</h4>
<p>V_tip (m/s): kecepatan keliling ujung sudu; y_max: batas kebasahan keluar desain (umumnya <= 13–14%); HRC_stellite: kekerasan lapisan pelindung.</p>

<h4>Rumus & prosedur</h4>
<p>Batasi kecepatan ujung sudu tingkat akhir di bawah 420 m/s bila kebasahan keluar mencapai 12–13%, serta pasang alur drainase pada 2 tingkat terakhir.</p>

<h4>Contoh & latihan</h4>
<p>Sudu tingkat akhir berdiameter ujung D_tip = 2,15 m berputar pada 3.000 rpm memiliki V_tip = pi * 2,15 * 3.000 / 60 = 337,72 m/s. Karena masih di bawah batas kritis 400 m/s dan dilengkapi pelindung Stellite, laju erosi tetap terkendali selama kebasahan keluar tidak melampaui 13%. Latihan: hitung V_tip jika panjang sudu ditambah 15 cm.</p>

<h4>Batas Cakupan</h4>
<p>Membahas perlindungan mekanis erosi tetesan air murni; tidak membahas erosi partikel padat silika (Bab 11).</p>

<h4>Keterkaitan</h4>
<p>Menentukan cakupan inspeksi NDT sudu saat overhaul di Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Menurunkan tekanan kondensor secara ekstrem tanpa mengecek kenaikan kebasahan keluar dan batas V_tip sudu akhir.</p>

</details>

<details>
<summary><h3>D. Kebocoran Ujung Sudu (Tip Leakage), Rugi Celah, dan Rugi Buang (Leaving Loss)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 5 (Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin), membahas kebocoran ujung sudu (tip leakage), rugi celah, dan rugi buang (leaving loss) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkuantifikasi rugi aerodinamika sekunder dan energi kinetik sisa pada saluran keluar turbin. (Sumber: Dixon & Hall, Fluid Mechanics and Thermodynamics of Turbomachinery, Ed. 7 (2014), Bab 4.)</p>

<h4>Poin bahasan</h4>
<ul><li>Rugi kebocoran melalui celah radial antara ujung sudu gerak dan selubung serta penggunaan strip penyegel (shroud seal).</li><li>Energi kinetik buang (leaving loss = C_ax^2 / 2) yang hilang ke kondensor tanpa dapat dikonversi menjadi kerja poros.</li><li>Kompromi desain antara luas annulus keluar yang mahal versus penurunan leaving loss.</li></ul>

<h4>Definisi & notasi</h4>
<p>delta_tip (mm): celah ujung sudu; L_blade (mm): tinggi sudu; Delta_h_leave (kJ/kg): rugi kinetik keluar.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung rugi kinetik keluar: Delta_h_leave = C_ax^2 / 2.000 (kJ/kg); jaga rasio celah ujung delta_tip / L_blade < 0,01 pada tingkat akhir.</p>

<h4>Contoh & latihan</h4>
<p>Jika kecepatan aksial uap keluar menuju kondensor C_ax = 210 m/s, maka energi kinetik terbuang Delta_h_leave = 210^2 / 2.000 = 22,05 kJ/kg. Bila total dh_is turbin 520 kJ/kg, leaving loss menyumbang 22,05 / 520 = 4,24% dari energi tersedia. Latihan: hitung penghematan persentase energi jika kecepatan aksial diturunkan ke 175 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Membahas rugi aerodinamika internal turbin; tidak membahas rugi transmisi pipa uap.</p>

<h4>Keterkaitan</h4>
<p>Menjadi parameter evaluasi kinerja saat uji pasca-overhaul di Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Memperbesar celah ujung sudu secara berlebihan saat perakitan ulang overhaul sehingga menurunkan efisiensi turbin 1–2%.</p>

</details>

<details>
<summary><h3>E. Kurva Kinerja Off-Design dan Koreksi Tekanan Masuk serta Tekanan Kondensor</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 5 (Aerodinamika Sudu, Aturan Baumann (Kebasahan), dan Efisiensi Turbin), membahas kurva kinerja off-design dan koreksi tekanan masuk serta tekanan kondensor pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memprediksi perilaku turbin saat tekanan kepala sumur menurun atau tekanan kondensor naik dari kondisi desain. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5; Dixon & Hall (2014).)</p>

<h4>Poin bahasan</h4>
<ul><li>Persamaan Elips Stodola (Law of Cones) yang menghubungkan laju aliran massa uap dengan tekanan masuk dan tekanan keluar tingkat turbin.</li><li>Dampak penurunan tekanan sumur seiring penuaan reservoir terhadap daya keluaran dan strategi operasi sliding pressure.</li><li>Kurva koreksi tekanan balik kondensor (backpressure correction curve) untuk memantau degradasi kinerja pembangkit.</li></ul>

<h4>Definisi & notasi</h4>
<p>m_dot / m_dot0: rasio laju massa uap; p_1, p_0 (bar abs): tekanan masuk aktual dan desain; T_1, T_0 (K): temperatur absolut uap masuk.</p>

<h4>Rumus & prosedur</h4>
<p>Persamaan Stodola pada aliran tercekik (choked) di tingkat akhir: m_dot / m_dot0 = (p_1 / p_0) * sqrt(T_0 / T_1).</p>

<h4>Contoh & latihan</h4>
<p>Turbin dirancang untuk 100 kg/s pada p_0 = 8,0 bar abs (T_0 = 443,6 K). Jika tekanan header turun ke p_1 = 7,2 bar abs (T_1 = 439,3 K) dengan katup terbuka penuh, laju uap yang mampu lewat adalah m_dot = 100 * (7,2 / 8,0) * sqrt(443,6 / 439,3) = 90,44 kg/s. Latihan: estimasi daya turbin baru jika dh_is ikut turun 3%.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada pemodelan off-design turbin; tidak membahas pemodelan reservoir sumur.</p>

<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan sistem kendali katup governor pada Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Memaksakan laju massa uap desain pada tekanan masuk yang lebih rendah tanpa memperbesar bukaan nosel atau menurunkan tekanan header.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur kendali kecepatan dan beban turbin uap panas bumi, katup penghenti darurat, serta mekanisme proteksi putaran lebih.</p>

<details>
<summary><h3>A. Katup Penghenti Utama (MSV / ESV) dan Katup Pengatur (Governor Valve)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 6 (Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed), membahas katup penghenti utama (msv / esv) dan katup pengatur (governor valve) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan fungsi keselamatan penghentian cepat dan modulasi aliran uap pada rangkaian katup masuk turbin. (Sumber: ASME TDP-1 & Praktik Kendali Turbin Uap Panas Bumi; DiPippo (2016), Bab 5.)</p>

<h4>Poin bahasan</h4>
<ul><li>Emergency Stop Valve (ESV / Main Stop Valve): katup buka-tutup cepat (< 0,2–0,3 detik) yang digerakkan pegas dan dilepas hidrolik saat trip.</li><li>Governor Control Valve (GCV): beberapa katup kendali paralel (throttle atau nozzle-group governing) untuk mengatur laju aliran uap masuk sesuai permintaan beban/tekanan.</li><li>Pemasangan saringan kasa halus (steam strainer) permanen di dalam rumah katup untuk menahan serpihan kerak pipa agar tidak mengganjal dudukan katup.</li></ul>

<h4>Definisi & notasi</h4>
<p>t_close (s): waktu tutup penuh ESV saat trip; Delta_p_valve (bar): rugi tekan desain melintasi GCV terbuka penuh (umumnya 3–5% dari tekanan header).</p>

<h4>Rumus & prosedur</h4>
<p>Uji langkah katup (valve stroke test) berkala pada ESV dilakukan parsial (partial stroke) saat unit beroperasi untuk memastikan batang katup tidak macet oleh kerak silika atau besi sulfida.</p>

<h4>Contoh & latihan</h4>
<p>Pada header bertekanan 8,5 bar abs, rugi tekan GCV saat terbuka penuh dijaga 0,35 bar (tekanan masuk mangkuk nosel = 8,15 bar abs). Bila pengendapan kerak mempersempit celah dudukan katup dan menaikkan rugi tekan menjadi 0,90 bar, penurunan tekanan efektif akan memangkas daya turbin sekitar 3–4%. Latihan: hitung selisih entalpi tersedia jika tekanan mangkuk turun 0,55 bar.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada katup mekanikal-hidrolik di flens masuk turbin; tidak membahas katup sumur di lapangan.</p>

<h4>Keterkaitan</h4>
<p>Menjadi eksekutor akhir dari sistem kendali DEH pada Subbab B dan proteksi Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Menunda uji langkah katup ESV bertahun-tahun sehingga katup macet akibat kerak dan gagal menutup saat terjadi lepas beban.</p>

</details>

<details>
<summary><h3>B. Digital Electro-Hydraulic (DEH) Control dan Mode Kendali Tekanan vs Beban</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 6 (Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed), membahas digital electro-hydraulic (deh) control dan mode kendali tekanan vs beban pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan arsitektur sistem kendali elektro-hidrolik digital dan mode operasi tekanan konstan pada PLTP. (Sumber: IEEE Std C37.102 & Woodward / Siemens DEH Control Philosophy for Geothermal Steam Turbines.)</p>

<h4>Poin bahasan</h4>
<ul><li>Arsitektur DEH: sensor kecepatan magnetik (MPU), pengendali PID digital, konverter elektro-hidrolik (servo valve), serta sistem hidrolik bertekanan tinggi (EH fluid 110–160 bar).</li><li>Mode Pressure Control (Initial Pressure Control / IPC): mempertahankan tekanan header uap konstan dengan memodulasi bukaan GCV mengikuti pasokan sumur.</li><li>Mode Load Control dan Frequency Droop: respons pembangkit terhadap perubahan frekuensi jaringan.</li></ul>

<h4>Definisi & notasi</h4>
<p>R (%): persentase droop kecepatan; f_nom (Hz): frekuensi nominal jaringan (50 Hz di Indonesia); P_nom (MW): daya nominal unit.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung perubahan daya akibat penyimpangan frekuensi pada mode droop: Delta_P = - (Delta_f / f_nom) / R * P_nom.</p>

<h4>Contoh & latihan</h4>
<p>Unit PLTP P_nom = 60,0 MW beroperasi dengan droop R = 5% (0,05) pada jaringan f_nom = 50,0 Hz. Jika frekuensi jaringan anjlok sebesar Delta_f = -0,50 Hz (menjadi 49,50 Hz), maka kenaikan daya perintah governor adalah Delta_P = -(-0,50 / 50,0) / 0,05 * 60,0 = +12,0 MW (selama kapasitas uap dan batas katup mencukupi). Latihan: hitung respons daya jika frekuensi naik ke 50,25 Hz.</p>

<h4>Batas Cakupan</h4>
<p>Membahas logika kendali turbin di tingkat unit; tidak membahas skema proteksi busbar gardu induk.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan sinkronisasi jaringan pada Bab 13 dan arsitektur DCS pada Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Mengaktifkan mode load control kaku tanpa cadangan tekanan header sehingga sumur tercekik atau membuka katup pelepas secara sia-sia.</p>

</details>

<details>
<summary><h3>C. Proteksi Overspeed Mekanis-Elektronik dan Uji Lepas Beban (Load Rejection)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 6 (Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed), membahas proteksi overspeed mekanis-elektronik dan uji lepas beban (load rejection) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem pengaman berlapis untuk mencegah putaran lebih katastropik saat pemutus tenaga generator terbuka mendadak. (Sumber: ASME TDP-1; API 612 / Praktik Proteksi Overspeed Turbin Uap.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perhitungan percepatan sudut rotor saat kehilangan beban penuh seketika (full load rejection) akibat energi uap terperangkap di dalam casing dan pipa.</li><li>Sistem trip overspeed redundan: 2-out-of-3 electronic overspeed trip (pada 110% rpm) dan baut eksentrik mekanis cadangan (pada 111–112% rpm).</li><li>Kriteria keberhasilan uji lepas beban: putaran puncak sementara tidak melampaui 108–109% rpm sebelum turun terkendali.</li></ul>

<h4>Definisi & notasi</h4>
<p>N_nom (rpm): putaran nominal (3.000 rpm); N_trip (rpm): ambang trip overspeed (3.300 rpm); J_tot (kg.m2): momen inersia gabungan turbin-generator.</p>

<h4>Rumus & prosedur</h4>
<p>Laju percepatan sudut awal saat beban lepas penuh: d(omega)/dt = T_poros / J_tot = P_poros / (J_tot * omega_nom).</p>

<h4>Contoh & latihan</h4>
<p>Turbin-generator 55 MW (omega_nom = 314,16 rad/s) memiliki momen inersia gabungan J_tot = 4.200 kg.m2. Pada saat trip pemutus tenaga, torsi penggerak awal T = 55.000.000 / 314,16 = 175.070 N.m, menghasilkan percepatan sudut 175.070 / 4.200 = 41,68 rad/s2 (setara +398 rpm per detik!). Karena itu katup ESV wajib menutup dalam <0,25 detik. Latihan: hitung kenaikan rpm dalam 0,25 detik pertama jika torsi tetap konstan.</p>

<h4>Batas Cakupan</h4>
<p>Membahas proteksi putaran lebih mekanis-elektronik; tidak membahas proteksi gangguan listrik internal generator (Bab 12).</p>

<h4>Keterkaitan</h4>
<p>Menjadi gerbang keselamatan wajib sebelum sinkronisasi di Bab 13 dan komisioning Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan pelumas hidrolik yang kotor atau terdegradasi sehingga servo valve tersendat dan memperlambat penutupan ESV saat load rejection.</p>

</details>

<details>
<summary><h3>D. Sistem Bypass Uap dan Pengendalian Tekanan Header Saat Trip Turbin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 6 (Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed), membahas sistem bypass uap dan pengendalian tekanan header saat trip turbin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkoordinasikan katup bypass / vent valve agar trip pembangkit tidak memaksa penutupan mendadak sumur panas bumi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Alasan teknis mengapa sumur panas bumi sensitif terhadap penutupan mendadak (thermal shock pada casing dan keruntuhan kolom uap).</li><li>Katup bypass pneumatik/hidrolik menuju rock muffler yang membuka proporsional dalam hitungan detik saat ESV menutup.</li><li>Strategi pembuangan bertahap selama persiapan restart agar tekanan kepala sumur tetap stabil.</li></ul>

<h4>Definisi & notasi</h4>
<p>t_open_bypass (s): waktu buka katup bypass (umumnya 2–4 detik); C_v: koefisien aliran katup kontrol bypass.</p>

<h4>Rumus & prosedur</h4>
<p>Kapasitas gabungan katup bypass harus mampu melewatkan 100% aliran uap nominal pada kenaikan tekanan header maksimal +10%.</p>

<h4>Contoh & latihan</h4>
<p>Header berkapasitas 100 kg/s mengalami trip turbin mendadak. Dalam 3 detik, dua katup bypass paralel masing-masing berkapasitas 55 kg/s membuka penuh ke rock muffler sehingga tekanan header hanya memuncak sementara dari 8,5 bar g ke 9,1 bar g tanpa memicu lifting SRV mekanis. Latihan: hitung total aliran ke rock muffler jika hanya 1 katup bypass yang bekerja.</p>

<h4>Batas Cakupan</h4>
<p>Membahas pengendalian tekanan header uap saat transien; tidak membahas desain struktur rock muffler (Bab 2).</p>

<h4>Keterkaitan</h4>
<p>Menjaga kontinuitas pasokan uap antara Bab 2 dan prosedur restart Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menutup sumur produksi secara agresif saat gangguan singkat jaringan (< 2 jam) yang justru memperlama proses pemanasan dan restart pembangkit.</p>

</details>

<details>
<summary><h3>E. Pemantauan Getaran Poros, Eksentrisitas, dan Ekspansi Diferensial Rotor</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 6 (Sistem Kendali Turbin, Katup Pengatur (Governor), dan Proteksi Overspeed), membahas pemantauan getaran poros, eksentrisitas, dan ekspansi diferensial rotor pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan sensor proteksi kondisi mekanis rotor untuk mendeteksi gesekan, ketidakseimbangan, dan pelengkungan poros. (Sumber: ISO 7919-2 / API 670 Machinery Protection Systems.)</p>

<h4>Poin bahasan</h4>
<ul><li>Sensor Eddy-Current Proximity Probe (X-Y) untuk mengukur getaran relatif poros pada setiap bantalan serta Keyphasor untuk sudut fasa.</li><li>Pengukuran ekspansi diferensial (differential expansion) antara pemuaian rotor dan casing saat pemanasan maupun pendinginan.</li><li>Ambang batas alarm dan trip getaran sesuai standar ISO 7919 / API 670.</li></ul>

<h4>Definisi & notasi</h4>
<p>Vib_pp (mikrometer peak-to-peak): amplitudo getaran poros; Delta_exp (mm): selisih pemuaian aksial rotor terhadap casing.</p>

<h4>Rumus & prosedur</h4>
<p>Terapkan logika trip otomatis (umumnya 2-out-of-2 atau 2-out-of-3 pada sensor redundan) bila getaran poros melampaui batas trip (misalnya > 125–150 mikrometer pp pada 3.000 rpm).</p>

<h4>Contoh & latihan</h4>
<p>Turbin 3.000 rpm memiliki batas alarm getaran 75 mikrometer pp dan trip 125 mikrometer pp. Jika deposit silika menempel tidak merata pada sudu tingkat awal dan menggeser pusat massa rotor sehingga getaran naik dari 32 ke 82 mikrometer pp dalam 2 minggu, sistem memicu alarm untuk penjadwalan pencucian uap (steam washing) atau pembersihan. Latihan: identifikasi parameter fasa untuk membedakan unbalance dari misalignment.</p>

<h4>Batas Cakupan</h4>
<p>Membahas instrumentasi proteksi mekanis turbin; tidak membahas SCADA tingkat gardu induk (Bab 15).</p>

<h4>Keterkaitan</h4>
<p>Menjadi indikator kesehatan mesin sebelum penjadwalan overhaul pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Mem-bypass sinyal trip getaran tinggi saat start-up tanpa memverifikasi penyebabnya (misalnya water induction atau gesekan segel).</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan dua teknologi kondensor utama pada PLTP, perhitungan perpindahan kalor serta tekanan vakum, dan penanganan aliran kondensat ber-NCG.</p>

<details>
<summary><h3>A. Kondensor Kontak Langsung (Barometric Spray & Tray Condenser)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 7 (Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan), membahas kondensor kontak langsung (barometric spray & tray condenser) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang kondensor kontak langsung yang mencampurkan air pendingin dingin langsung dengan uap buang turbin di ruang vakum. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 7; ASME PTC 12.2.)</p>

<h4>Poin bahasan</h4>
<ul><li>Konstruksi internal: zona semprot (spray nozzles) atau baki bertingkat (perforated trays) serta zona pendingin gas (gas cooling section) sebelum saluran hisap NCG.</li><li>Keunggulan biaya investasi rendah, tanpa tabung penukar kalor yang rawan kerak, dan terminal temperature difference (TTD) sangat kecil (1,5–3 derajat C).</li><li>Konfigurasi kaki barometrik (barometric leg) setinggi >= 10,5 m menuju hotwell agar air mengalir keluar secara gravitasi melawan vakum tanpa pompa vakum air.</li></ul>

<h4>Definisi & notasi</h4>
<p>TTD (derajat C): Terminal Temperature Difference (T_sat_cond - T_hotwell); L_baro (m): tinggi kolom air barometrik; R_cw (kg_air / kg_uap): rasio air pendingin.</p>

<h4>Rumus & prosedur</h4>
<p>Kesetimbangan energi kontak langsung: m_uap * (h_exh - h_hotwell) = m_cw * c_p * (T_hotwell - T_cw_in); tinggi kolom air barometrik minimum L_baro > (p_atm - p_cond) / (rho_w * g) + margin gesek.</p>

<h4>Contoh & latihan</h4>
<p>Kondensor kontak langsung beroperasi pada p_cond = 0,10 bar abs (T_sat = 45,8 derajat C) dengan p_atm = 1,013 bar abs. Tinggi kolom air statis yang dibutuhkan = (101.300 - 10.000) / (992 * 9,81) = 9,38 m; dengan margin aman dan rugi gesek, kaki barometrik dirancang setinggi 11,0 m. Latihan: hitung rasio air pendingin jika T_cw_in = 28 derajat C dan T_hotwell = 43 derajat C.</p>

<h4>Batas Cakupan</h4>
<p>Membahas kondensor kontak langsung; tidak membahas sistem pompa vakum NCG di hilirnya (Bab 8).</p>

<h4>Keterkaitan</h4>
<p>Terhubung dengan siklus air pendingin menara pendingin terbuka pada Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Memakai kondensor kontak langsung tanpa menghitung pencemaran H2S terlarut ke dalam air menara pendingin (yang memicu korosi dan emisi bau).</p>

</details>

<details>
<summary><h3>B. Kondensor Permukaan (Shell-and-Tube) dan Perhitungan LMTD</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 7 (Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan), membahas kondensor permukaan (shell-and-tube) dan perhitungan lmtd pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang kondensor permukaan tipe shell-and-tube untuk menjaga air pendingin terpisah dari kondensat uap panas bumi. (Sumber: HEI Standards for Steam Surface Condensers; Bergman et al., Fundamentals of Heat and Mass Transfer, Ed. 8, Wiley (2017), Bab 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Alasan penggunaan kondensor permukaan: mencegah H2S dan padatan terlarut mencemari air sirkulasi menara pendingin serta memudahkan penangkapan NCG pekat.</li><li>Pemilihan material tabung tahan korosi H2S/NH3/klorida: Stainless Steel 316L, Duplex, atau Titanium Grade 2.</li><li>Perhitungan luas permukaan perpindahan kalor menggunakan metode Log Mean Temperature Difference (LMTD) sesuai standar HEI.</li></ul>

<h4>Definisi & notasi</h4>
<p>Q_cond (kW): beban kalor kondensor; U (kW/m2.K): koefisien perpindahan kalor menyeluruh; LMTD (derajat C); A_cond (m2): luas total tabung.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung LMTD = (Delta_T1 - Delta_T2) / ln(Delta_T1 / Delta_T2), dengan Delta_T1 = T_sat - T_cw_in dan Delta_T2 = T_sat - T_cw_out; luas tabung A_cond = Q_cond / (U * LMTD).</p>

<h4>Contoh & latihan</h4>
<p>Kondensor permukaan membuang kalor Q_cond = 140.000 kW pada T_sat = 45,0 derajat C. Air pendingin masuk pada 28,0 derajat C (Delta_T1 = 17,0 K) dan keluar pada 38,0 derajat C (Delta_T2 = 7,0 K). Maka LMTD = (17,0 - 7,0) / ln(17,0 / 7,0) = 11,27 K. Dengan U = 2,80 kW/m2.K, luas tabung A_cond = 140.000 / (2,80 * 11,27) = 4.436,5 m2, serta laju air pendingin m_cw = 140.000 / (4,18 * 10,0) = 3.349,28 kg/s. Latihan: hitung ulang luas tabung jika fouling menurunkan U menjadi 2,20 kW/m2.K.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada desain termal kondensor permukaan; tidak membahas menara pendingin (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Menjadi acuan pemilihan jenis kondensor saat merancang sistem abasi H2S pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan efek selimut gas NCG (gas blanketing) yang dapat menurunkan koefisien U efektif kondensor permukaan secara drastis.</p>

</details>

<details>
<summary><h3>C. Kondensor Berpendingin Udara (Air-Cooled Condenser / ACC) untuk Wilayah Kering</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 7 (Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan), membahas kondensor berpendingin udara (air-cooled condenser / acc) untuk wilayah kering pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi desain dan keterbatasan kondensor berpendingin udara pada PLTP di daerah minim pasokan air atau pembangkit ORC. (Sumber: ASME PTC 30.1 Air-Cooled Steam Condensers; DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8.)</p>

<h4>Poin bahasan</h4>
<ul><li>Struktur bundel tabung bersirip (finned-tube) berbentuk A-frame dengan kipas aksial berdiameter besar di bawahnya.</li><li>Sensitivitas tinggi tekanan vakum ACC terhadap fluktuasi suhu bola kering (dry-bulb temperature) siang dan malam.</li><li>Penggunaan ACC pada hampir seluruh pembangkit binary ORC modern karena tanpa konsumsi air pendingin sama sekali (zero water consumption).</li></ul>

<h4>Definisi & notasi</h4>
<p>T_db (derajat C): suhu bola kering udara ambien; ITD (K): Initial Temperature Difference (T_sat - T_db); P_fan_ACC (MW): daya kipas ACC.</p>

<h4>Rumus & prosedur</h4>
<p>Tekanan kondensasi mengikuti T_db + ITD; pada siang hari terik, kenaikan T_db sebesar 10 K langsung menggeser tekanan balik turbin ke atas dan menurunkan daya keluaran.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah ACC pada unit ORC dirancang dengan ITD = 22 K pada suhu bola kering 25 derajat C (T_kond = 47 derajat C). Saat suhu siang hari melonjak ke 34 derajat C, suhu kondensasi naik ke 56 derajat C yang menaikkan tekanan buang turbin dan memangkas daya neto unit sebesar 12–16%. Latihan: bandingkan daya kipas ACC terhadap daya kipas menara pendingin basah untuk beban kalor yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Membahas prinsip kondensor udara pada PLTP uap maupun biner; tidak membahas desain menara pendingin basah (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Menjadi opsi utama komponen pembuang kalor pada siklus ORC Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Merancang ACC menggunakan suhu bola kering rata-rata tahunan tanpa memperhitungkan suhu puncak siang hari musim kemarau.</p>

</details>

<details>
<summary><h3>D. Dampak Konsentrasi NCG Terhadap Penurunan Tekanan Parsial Uap dan Performa Kondensor</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 7 (Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan), membahas dampak konsentrasi ncg terhadap penurunan tekanan parsial uap dan performa kondensor pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis bagaimana akumulasi gas CO2 dan H2S menurunkan koefisien perpindahan kalor serta menaikkan tekanan total kondensor. (Sumber: ASME PTC 12.2 Detail: Geothermal Surface Condensers; DiPippo (2016), Bab 5.)</p>

<h4>Poin bahasan</h4>
<ul><li>Hukum Dalton di dalam ruang kondensor: tekanan total merupakan penjumlahan tekanan parsial uap air dan tekanan parsial gas NCG.</li><li>Pembentukan lapisan difusi gas non-kondensabel di sekitar tabung dingin yang menghalangi kondensasi uap (mass-transfer resistance).</li><li>Desain penyekat zona pendingin udara/gas (air cooler baffle) untuk mendinginkan campuran gas jenuh sebelum diisap oleh sistem vakum.</li></ul>

<h4>Definisi & notasi</h4>
<p>p_tot (bar abs): tekanan total kondensor; p_v: tekanan parsial uap; p_ncg: tekanan parsial NCG; y_ncg: fraksi mol NCG.</p>

<h4>Rumus & prosedur</h4>
<p>p_tot = p_v(T_sat) + p_ncg. Bila suhu zona hisap gas didinginkan 4–6 K di bawah T_sat, tekanan parsial uap ikut turun sehingga volume gas yang diisap pompa vakum menyusut drastis.</p>

<h4>Contoh & latihan</h4>
<p>Pada suhu kondensat 45,0 derajat C, tekanan jenuh uap murni p_v = 0,0959 bar abs. Jika sistem ekstraksi NCG gagal mengimbangi laju masuk gas sehingga tekanan parsial NCG mencapai p_ncg = 0,035 bar, tekanan total kondensor naik menjadi 0,0959 + 0,0350 = 0,1309 bar abs yang memangkas daya turbin sekitar 6–8%. Latihan: hitung fraksi mol uap yang ikut terbawa keluar pada suhu hisap 40 derajat C vs 35 derajat C.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada termodinamika campuran uap-NCG di dalam kondensor; tidak membahas desain ejektor/pompa di Bab 8.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar penetapan kondisi hisap (suction condition) sistem ekstraksi NCG pada Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengukur suhu kondensat dan mengasumsikan tekanan kondensor sama dengan tekanan jenuh uap murni tanpa memperhitungkan tekanan parsial NCG.</p>

</details>

<details>
<summary><h3>E. Hotwell, Pompa Kondensat (Condensate Pump), dan Kendali Level Kondensor</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 7 (Kondensor Kontak Langsung (Direct-Contact) dan Kondensor Permukaan), membahas hotwell, pompa kondensat (condensate pump), dan kendali level kondensor pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem pemompaan kondensat dari ruang vakum menuju menara pendingin atau jalur reinjeksi. (Sumber: HEI Standards for Steam Surface Condensers; Karassik et al., Pump Handbook.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perhitungan NPSHa pompa kondensat pada kondisi fluida jenuh di ruang vakum (memerlukan sumuran hotwell dan submergence memadai).</li><li>Penggunaan pipa penyeimbang tekanan (equalizing line) dari sisi hisap pompa ke ruang vakum kondensor agar kantung uap tidak mengunci impeler (vapor lock).</li><li>Pengendalian level hotwell dengan resirkulasi aliran minimum untuk melindungi pompa saat beban turbin rendah.</li></ul>

<h4>Definisi & notasi</h4>
<p>h_sub (m): tinggi permukaan air di atas sumbu impeler pompa kondensat; Q_min_recirc (m3/h): laju alir minimum resirkulasi pompa.</p>

<h4>Rumus & prosedur</h4>
<p>NPSHa = h_sub - h_f_suction (karena p_hotwell = p_v pada cairan jenuh); wajib tersedia equalizing line dari bagian atas rumah pompa kembali ke selubung kondensor.</p>

<h4>Contoh & latihan</h4>
<p>Hotwell berada pada tekanan vakum jenuh 0,10 bar abs. Jika permukaan air minimum berada 2,8 m di atas garis sumbu pompa kondensat vertikal dan rugi gesek hisap 0,3 m, maka NPSHa = 2,8 - 0,3 = 2,5 m. Pompa kondensat dipilih dengan NPSHr <= 1,8 m pada aliran penuh. Latihan: jelaskan mengapa kavitasi langsung terjadi jika ketinggian hotwell turun 1,0 m.</p>

<h4>Batas Cakupan</h4>
<p>Membahas pemompaan kondensat di bawah kondensor; tidak membahas pompa air sirkulasi utama (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan neraca air pendingin dan reinjeksi pada Bab 9 dan Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Memasang katup satu arah atau lupa membuka pipa penyeimbang vakum saat mengoperasikan pompa kondensat cadangan.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perancangan sistem penghisap gas NCG (CO2, H2S, N2, CH4) dari ruang vakum kondensor serta perbandingan konsumsi uap dan daya listrik antar-teknologi.</p>

<details>
<summary><h3>A. Komposisi NCG Panas Bumi, Kebocoran Udara (Air In-Leakage), dan Beban Isap Vakum</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 8 (Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump), membahas komposisi ncg panas bumi, kebocoran udara (air in-leakage), dan beban isap vakum pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkuantifikasi laju massa campuran NCG, kebocoran udara atmosfer, dan uap air jenuh yang harus diekstraksi terus-menerus. (Sumber: Nuryadin et al., Proceedings World Geothermal Congress (2020), Paper 26011; HEI Standards for Steam Surface Condensers.)</p>

<h4>Poin bahasan</h4>
<ul><li>Komposisi tipikal NCG lapangan Indonesia (80–95% CO2, 1–5% H2S, sisanya N2, CH4, H2, Ar) dengan fraksi massa berkisar 0,3% hingga >3% dari aliran uap (misal Kamojang ~1,7%).</li><li>Penambahan beban kebocoran udara (air in-leakage) melalui flens vakum dan segel poros sesuai pedoman HEI.</li><li>Perhitungan massa uap air jenuh yang ikut terbawa campuran gas berdasarkan rasio tekanan parsial pada suhu gas cooler.</li></ul>

<h4>Definisi & notasi</h4>
<p>m_ncg (kg/s): laju massa NCG kering; m_air (kg/s): laju kebocoran udara; m_wv (kg/s): uap air jenuh terikut; M_mix (kg/kmol): berat molekul rata-rata campuran.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung laju uap air jenuh terikut: m_wv = m_gas_kering * (p_v / (p_tot - p_v)) * (18,015 / M_gas_kering).</p>

<h4>Contoh & latihan</h4>
<p>Aliran uap turbin 100,0 kg/s membawa fraksi NCG 1,5% massa sehingga m_ncg = 100,0 * 0,015 = 1,50 kg/s (= 5.400 kg/jam). Jika suhu zona hisap gas 38 derajat C (p_v = 0,0663 bar) pada tekanan total 0,095 bar, maka p_gas = 0,0287 bar. Dengan M_gas ~ 43 kg/kmol, uap air terikut m_wv = 1,50 * (0,0663 / 0,0287) * (18,015 / 43) = 1,45 kg/s. Total beban hisap menjadi 2,95 kg/s. Latihan: hitung pengurangan beban uap terikut jika suhu gas cooler diturunkan ke 32 derajat C.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada perhitungan beban isap sistem vakum; tidak membahas abasi kimia H2S di hilir (Bab 17).</p>

<h4>Keterkaitan</h4>
<p>Menjadi input langsung penentuan ukuran SJE dan LRVP pada Subbab B–D.</p>

<h4>Kesalahan umum</h4>
<p>Merancang pompa vakum hanya berdasarkan laju NCG kering tanpa memperhitungkan uap air jenuh yang hampir menggandakan beban massa hisap.</p>

</details>

<details>
<summary><h3>B. Steam Jet Ejector (SJE) Dua Tahap dan Intercondenser / Aftercondenser</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 8 (Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump), membahas steam jet ejector (sje) dua tahap dan intercondenser / aftercondenser pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem ejektor uap bertingkat lengkap dengan kondensor antara untuk membuang NCG ke tekanan atmosfer. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5; Nuryadin et al. (WGC 2020).)</p>

<h4>Poin bahasan</h4>
<ul><li>Prinsip kerja nosel konvergen-divergen supersonik, ruang pencampur, dan difusor pada Steam Jet Ejector.</li><li>Konfigurasi dua tahap: Ejector Tahap 1 mengompresi dari tekanan kondensor (~0,09 bar) ke intercondenser (~0,32 bar), lalu Ejector Tahap 2 ke aftercondenser atmosferik (~1,05 bar).</li><li>Peran intercondenser untuk mengembunkan uap motif tahap 1 dan uap terikut sebelum masuk tahap 2 guna menghemat uap motif secara drastis.</li></ul>

<h4>Definisi & notasi</h4>
<p>CR: Compression Ratio per tahap (umumnya 3–4); m_motif (kg/s): laju uap penggerak ejektor; R_entrain: rasio massa gas terhisap terhadap uap motif.</p>

<h4>Rumus & prosedur</h4>
<p>Total konsumsi uap motif SJE dua tahap berkisar 5–8 kg uap motif per kg gas kering terhisap pada rasio kompresi total ~11.</p>

<h4>Contoh & latihan</h4>
<p>Untuk mengekstraksi m_ncg = 1,50 kg/s dengan rasio konsumsi uap motif 7,0 kg uap/kg NCG, sistem SJE dua tahap membutuhkan uap motif sebesar m_motif = 1,50 * 7,0 = 10,50 kg/s (setara 10,5% dari total aliran uap turbin 100 kg/s!). Latihan: hitung potensi kehilangan daya turbin akibat pengalihan 10,50 kg/s uap motif tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain dan konsumsi uap SJE; tidak membahas perawatan korosi pipa buang NCG (Bab 11).</p>

<h4>Keterkaitan</h4>
<p>Dibandingkan dengan efisiensi energi LRVP dan sistem hibrida pada Subbab C dan D.</p>

<h4>Kesalahan umum</h4>
<p>Mengoperasikan SJE dengan tekanan uap motif di bawah desain atau uap motif basah sehingga ejektor gagal mempertahankan kondisi kritis (breaking) dan vakum kondensor jatuh.</p>

</details>

<details>
<summary><h3>C. Liquid-Ring Vacuum Pump (LRVP) dan Mekanisme Kompresi Isotermal</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 8 (Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump), membahas liquid-ring vacuum pump (lrvp) dan mekanisme kompresi isotermal pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan prinsip kerja pompa vakum cincin cair, konsumsi daya listriknya, serta batas kavitasi. (Sumber: Nuryadin et al. (WGC 2020), Paper 26011; HEI Standards for Liquid Ring Vacuum Pumps.)</p>

<h4>Poin bahasan</h4>
<ul><li>Prinsip impeler eksentrik yang memutar cincin air seal (seal water) untuk mengisap dan mengompresi gas secara hampir isotermal.</li><li>Keunggulan LRVP dalam menghemat uap panas bumi saat kadar NCG tinggi (>1,5–2%), serta keandalan terhadap tetesan kondensat terikut.</li><li>Sistem pendinginan dan pemisahan air perapat (seal water cooler & separator tank) serta proteksi kavitasi menggunakan udara/air pendingin.</li></ul>

<h4>Definisi & notasi</h4>
<p>W_LRVP (kW): daya poros pompa vakum; Q_seal (m3/h): laju air perapat LRVP; T_seal (derajat C): suhu air perapat yang membatasi tekanan hisap minimum.</p>

<h4>Rumus & prosedur</h4>
<p>Tekanan hisap minimum LRVP dibatasi oleh tekanan uap jenuh air perapat (p_v(T_seal)); daya spesifik LRVP berkisar 100–130 kW per kg/s NCG pada kondisi desain hibrida.</p>

<h4>Contoh & latihan</h4>
<p>Jika sebuah unit memakai LRVP dengan air perapat bersuhu 30 derajat C (p_v = 0,0424 bar abs), pompa tidak mungkin mengisap di bawah 0,05 bar abs karena air perapat akan mendidih (kavitasi). Untuk mengekstraksi 1,50 kg/s NCG pada tahap kedua (0,32 bar ke 1,05 bar), kebutuhan daya listrik LRVP sekitar 1,50 * 110 = 165 kW, jauh lebih hemat energi dibanding uap motif 10,5 kg/s yang setara >4.000 kW daya turbin. Latihan: hitung efisiensi relatif bila suhu air perapat naik ke 38 derajat C.</p>

<h4>Batas Cakupan</h4>
<p>Membahas prinsip mekanis dan batasan operasi LRVP; tidak membahas pompa air pendingin utama (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Dipadukan dengan SJE dalam konfigurasi hibrida pada Subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan suhu air perapat LRVP naik melampaui 35–40 derajat C akibat kerak pada seal water cooler sehingga memicu kavitasi parah pada impeler.</p>

</details>

<details>
<summary><h3>D. Sistem Hibrida SJE + LRVP dan Kriteria Optimasi Konsumsi Uap vs Listrik</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 8 (Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump), membahas sistem hibrida sje + lrvp dan kriteria optimasi konsumsi uap vs listrik pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memilih konfigurasi hibrida optimum yang memadukan SJE pada tahap pertama (vakum tinggi) dan LRVP pada tahap kedua (kompresi atmosferik). (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14; Nuryadin et al. (WGC 2020).)</p>

<h4>Poin bahasan</h4>
<ul><li>Alasan teknis hibrida: SJE unggul pada volume spesifik gas sangat besar di tekanan rendah (< 0,3 bar), sedangkan LRVP jauh lebih efisien pada rasio kompresi menuju atmosfer.</li><li>Penggunaan SJE paralel ganda (2x100% atau 3x50%) sebagai cadangan saat pemeliharaan LRVP atau lonjakan NCG awal.</li><li>Analisis titik impas (breakeven) antara biaya kehilangan daya uap motif SJE dan beban parasit listrik LRVP.</li></ul>

<h4>Definisi & notasi</h4>
<p>P_eq_SJE (MW): daya listrik ekuivalen yang hilang akibat pemakaian uap motif SJE; P_LRVP (MW): daya motor listrik LRVP.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan penalti daya total: Delta_P_hibrida = P_eq_SJE_tahap1 + P_LRVP_tahap2 terhadap Delta_P_full_SJE.</p>

<h4>Contoh & latihan</h4>
<p>Pada kadar NCG 1,5% (1,50 kg/s), sistem full SJE 2 tahap mengonsumsi 10,50 kg/s uap motif (kehilangan daya turbin ~4,4 MW). Sistem hibrida (SJE tahap 1 butuh 3,5 kg/s uap = ~1,47 MW, ditambah LRVP tahap 2 butuh 0,25 MW listrik) hanya mengorbankan 1,72 MW ekuivalen—menghemat 2,68 MW daya jual neto. Latihan: tentukan teknologi yang lebih menguntungkan jika kadar NCG turun drastis menjadi 0,2%.</p>

<h4>Batas Cakupan</h4>
<p>Membahas optimasi termodinamika-energi sistem ekstraksi NCG; tidak membahas perhitungan finansial IRR.</p>

<h4>Keterkaitan</h4>
<p>Masuk langsung ke dalam neraca beban parasit pembangkit pada Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Memasang full SJE pada lapangan berkadar NCG >1,5% yang menggerus lebih dari 8–10% potensi daya listrik pembangkit.</p>

</details>

<details>
<summary><h3>E. Penyaluran Gas Buang NCG ke Menara Pendingin vs Sistem Abasi H2S</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 8 (Sistem Ekstraksi Gas Non-Kondensabel (NCG): Steam Jet Ejector dan Liquid-Ring Vacuum Pump), membahas penyaluran gas buang ncg ke menara pendingin vs sistem abasi h2s pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengatur pembuangan akhir gas NCG dari aftercondenser atau separator LRVP secara aman sesuai baku mutu lingkungan. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 11 & 14; ACGIH / Kemenaker Nilai Ambang Batas H2S.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pencampuran gas NCG ke dalam plenum cerobong kipas menara pendingin (fan stack dispersion) untuk pengenceran alami.</li><li>Pencegahan akumulasi gas berat (CO2 dan H2S lebih berat dari udara) di area rendah sekitar unit pembangkit.</li><li>Integrasi ke unit abasi H2S (Stretford, LO-CAT, atau Bio-desulfurisasi) apabila baku mutu emisi tidak terpenuhi hanya dengan dispersi.</li></ul>

<h4>Definisi & notasi</h4>
<p>M_CO2 = 44,01 kg/kmol; M_H2S = 34,08 kg/kmol; M_udara = 28,97 kg/kmol; TLV-TWA H2S: batas paparan kerja (1–10 ppm tergantung regulasi).</p>

<h4>Rumus & prosedur</h4>
<p>Pastikan konsentrasi H2S pada batas pagar pembangkit tetap di bawah baku mutu udara ambien melalui perhitungan dispersi dan pemantauan sensor gas tetap.</p>

<h4>Contoh & latihan</h4>
<p>Jika NCG mengandung 3% volume H2S dari total aliran NCG 1,50 kg/s, laju emisi H2S mencapai ~0,035 kg/s (= 126 kg/jam). Dengan menginjeksikannya ke aliran udara keluar menara pendingin sebesar 2.500 kg/s, konsentrasi terencerkan langsung di mulut cerobong menjadi ~14 ppm massa sebelum terdispersi atmosfer. Latihan: hitung kebutuhan laju pengenceran udara jika batas mulut cerobong dibatasi 10 ppm.</p>

<h4>Batas Cakupan</h4>
<p>Membahas penyaluran dan pengenceran gas buang NCG dari sistem vakum; tidak membahas proses kimia detail pabrik abasi sulfur (Bab 17).</p>

<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan desain plenum menara pendingin di Bab 9 dan manajemen lingkungan di Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Membuang gas NCG pada ketinggian rendah di dekat lantai kerja operator sehingga menimbulkan risiko keracunan H2S fatal.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas perancangan menara pendingin basah aliran tarik mekanis yang membuang kalor kondensor PLTP melalui penguapan sebagian kondensat, psikrometri udara lembab, serta kimia air sirkulasi.</p>

<details>
<summary><h3>A. Konfigurasi Induced-Draft Counterflow vs Crossflow pada PLTP</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 9 (Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan), membahas konfigurasi induced-draft counterflow vs crossflow pada pltp pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan dua desain mekanis menara pendingin basah yang umum digunakan pada pembangkit panas bumi. (Sumber: Hensley (Ed.), Cooling Tower Fundamentals, Ed. 2, SPX Cooling Technologies (2009), Bab 1 & 2.)</p>

<h4>Poin bahasan</h4>
<ul><li>Struktur sel menara pendingin aliran berlawanan arah (counterflow) dengan nosel semprot bertekanan vs aliran silang (crossflow) dengan bak distribusi gravitasi.</li><li>Penggunaan material tahan korosi (FRP / Fiberglass Reinforced Plastic, kayu olahan CCA, atau beton tahan asam) akibat adanya H2S terlarut dan bakteri pengoksidasi sulfur.</li><li>Susunan kipas aksial, gearbox, drive shaft, motor listrik, dan drift eliminator di bagian atas sel.</li></ul>

<h4>Definisi & notasi</h4>
<p>L/G: rasio laju massa air sirkulasi terhadap laju massa udara kering; N_cell: jumlah sel menara pendingin.</p>

<h4>Rumus & prosedur</h4>
<p>Menara counterflow menghasilkan efisiensi transfer kalor per volume fill lebih tinggi dan jejak lahan lebih ringkas, sedangkan crossflow unggul dalam kemudahan pembersihan distribusi air berkadar padatan tinggi.</p>

<h4>Contoh & latihan</h4>
<p>Untuk beban aliran air sirkulasi 3.350 kg/s (12.060 m3/jam), menara pendingin dirancang dengan 6 sel paralel masing-masing berkapasitas ~2.010 m3/jam agar satu sel dapat diisolasi untuk pembersihan fill tanpa mematikan pembangkit. Latihan: hitung persentase kenaikan beban aliran per sel aktif saat 1 dari 6 sel diisolasi.</p>

<h4>Batas Cakupan</h4>
<p>Membahas anatomi mekanis menara pendingin basah; tidak membahas kondensor udara kering (Bab 7).</p>

<h4>Keterkaitan</h4>
<p>Menerima aliran air hangat dari kondensor Bab 7 dan menyuplai air dingin kembali ke pompa sirkulasi.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan baja karbon biasa tanpa pelapisan epoksi atau FRP pada struktur internal menara sehingga cepat keropos oleh asam sulfat biologis.</p>

</details>

<details>
<summary><h3>B. Range, Approach, Suhu Bola Basah (Wet-Bulb), dan Efisiensi Menara Pendingin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 9 (Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan), membahas range, approach, suhu bola basah (wet-bulb), dan efisiensi menara pendingin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung kinerja termal menara pendingin menggunakan parameter psikrometri udara ambien setempat. (Sumber: Hensley, Cooling Tower Fundamentals, Ed. 2, SPX (2009), Bab 3; CTI ATC-105 (2019).)</p>

<h4>Poin bahasan</h4>
<ul><li>Definisi Range (selisih suhu air masuk dan keluar menara) yang ditentukan oleh beban kalor kondensor dan laju air sirkulasi.</li><li>Definisi Approach (selisih suhu air dingin keluar menara terhadap suhu bola basah udara ambien) sebagai indikator utama kesehatan dan ukuran menara.</li><li>Pengaruh ketinggian lokasi PLTP di pegunungan Indonesia terhadap penurunan tekanan barometrik dan densitas udara.</li></ul>

<h4>Definisi & notasi</h4>
<p>Range = T_hw - T_cw (derajat C); Approach = T_cw - T_wb (derajat C); eta_CT (%): efektivitas termal menara pendingin.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung efektivitas termal menara: eta_CT = Range / (Range + Approach) * 100% = (T_hw - T_cw) / (T_hw - T_wb) * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Air hangat masuk menara pada T_hw = 38,0 derajat C dan didinginkan keluar pada T_cw = 28,0 derajat C ketika suhu bola basah lingkungan T_wb = 22,0 derajat C. Diperoleh Range = 38,0 - 28,0 = 10,0 derajat C, Approach = 28,0 - 22,0 = 6,0 derajat C, dan efektivitas menara eta_CT = 10,0 / (10,0 + 6,0) * 100% = 62,5%. Latihan: hitung kenaikan T_cw jika T_wb naik ke 25,0 derajat C dengan Range dan efektivitas tetap.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada parameter kinerja termal menara; tidak membahas detail psikrometri grafik penuh.</p>

<h4>Keterkaitan</h4>
<p>Menentukan suhu masuk kondensor pada Bab 7 dan daya kipas pada Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Merancang ukuran menara pendingin berdasarkan suhu bola kering alih-alih suhu bola basah 1% tahunan lokasi proyek.</p>

</details>

<details>
<summary><h3>C. Persamaan Merkel, Karakteristik Fill (KaV/L), dan Uji Kinerja CTI ATC-105</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 9 (Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan), membahas persamaan merkel, karakteristik fill (kav/l), dan uji kinerja cti atc-105 pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menerapkan metode integrasi Merkel untuk mengevaluasi kapabilitas perpindahan massa-kalor isian (fill) menara pendingin. (Sumber: CTI ATC-105 (2019); Hensley, Cooling Tower Fundamentals, Ed. 2, SPX (2009), Bab 4.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penurunan persamaan Merkel yang menggabungkan perpindahan kalor sensibel dan laten menjadi satu beda potensial entalpi udara jenuh terhadap entalpi udara ambien.</li><li>Kurva karakteristik fill (KaV/L vs L/G) dan metode evaluasi uji terima CTI ATC-105.</li><li>Masalah penyumbatan (fouling/biofouling) pada film fill vs splash fill pada air sirkulasi PLTP yang mengandung residu sulfur dan silika.</li></ul>

<h4>Definisi & notasi</h4>
<p>KaV/L: angka karakteristik menara (Merkel number); h_w (kJ/kg): entalpi udara jenuh pada suhu air lokal; h_a (kJ/kg): entalpi udara lembab lokal.</p>

<h4>Rumus & prosedur</h4>
<p>Persamaan Merkel: KaV/L = integral dari T_cw hingga T_hw dari [c_p_w / (h_w - h_a)] dT; kapabilitas menara = (L/G_uji_terkoreksi / L/G_desain) * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Pada suatu uji CTI ATC-105, menara memiliki desain L/G = 1,047 dan KaV/L = 2,603 pada approach desain. Dari integrasi data uji diperoleh L/G teruji yang berpotongan pada nilai ekuivalen L/G_kapabilitas = 0,95, sehingga kapabilitas aktual menara adalah (0,95 / 1,047) * 100% = 90,7% (memerlukan pembersihan fill atau penyesuaian sudut bilah kipas). Latihan: sebutkan mengapa film fill kerapatan tinggi jarang dipakai pada PLTP dengan kondensor kontak langsung.</p>

<h4>Batas Cakupan</h4>
<p>Membahas teori Merkel dan evaluasi uji CTI ATC-105; tidak membahas uji kondensor (Bab 7).</p>

<h4>Keterkaitan</h4>
<p>Menjadi standar verifikasi garansi kontraktor EPC dan audit berkala Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Memasang film fill berjarak sempit (12 mm) pada sistem PLTP berair kotor sehingga tersumbat lumpur biologis dalam hitungan bulan.</p>

</details>

<details>
<summary><h3>D. Neraca Air: Evaporasi, Drift Loss, Blowdown, dan Cycles of Concentration (CoC)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 9 (Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan), membahas neraca air: evaporasi, drift loss, blowdown, dan cycles of concentration (coc) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung kehilangan air melalui penguapan serta kebutuhan blowdown untuk menjaga kimia air sirkulasi. (Sumber: Hensley, Cooling Tower Fundamentals, Ed. 2, SPX (2009), Bab 3; DiPippo (2016), Bab 5 & 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Keunikan PLTP uap: kondensat turbin menjadi sumber air make-up alami sehingga PLTP umumnya mengalami surplus air (excess condensate) alih-alih membutuhkan air sungai.</li><li>Perhitungan laju evaporasi (~70% dari uap kondensor), drift loss (<0,005% dengan drift eliminator), dan blowdown menuju sumur reinjeksi.</li><li>Pengendalian Cycles of Concentration (CoC) dan penambahan biosida / pengatur pH untuk menekan korosi dan pertumbuhan lumut/bakteri.</li></ul>

<h4>Definisi & notasi</h4>
<p>E_evap (kg/s): laju evaporasi; B_blow (kg/s): laju blowdown; D_drift (kg/s): kehilangan tetesan terbawa angin; CoC: siklus konsentrasi.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung evaporasi: E_evap ~ 0,00153 * Range (derajat C) * m_cw; blowdown: B_blow = E_evap / (CoC - 1) (jika drift diabaikan); total air pengisi M_makeup = E_evap + B_blow.</p>

<h4>Contoh & latihan</h4>
<p>Dengan aliran sirkulasi m_cw = 3.349,28 kg/s dan Range = 10,0 derajat C, laju penguapan E_evap = 0,00153 * 10,0 * 3.349,28 = 51,24 kg/s. Untuk menjaga CoC = 4,0, laju blowdown B_blow = 51,24 / (4,0 - 1) = 17,08 kg/s, sehingga total make-up = 51,24 + 17,08 = 68,33 kg/s. Karena kondensat dari turbin 100 kg/s melebihi 68,33 kg/s, kelebihan ~31,67 kg/s dikirim ke sumur reinjeksi. Latihan: hitung perubahan laju blowdown jika CoC diturunkan ke 3,0.</p>

<h4>Batas Cakupan</h4>
<p>Membahas neraca massa air menara pendingin; tidak membahas kimia silika brine di separator (Bab 11).</p>

<h4>Keterkaitan</h4>
<p>Menentukan laju aliran pompa blowdown/reinjeksi kondensat pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Membuang blowdown ke badan air permukaan tanpa menguji kadar boron, arsen, atau H2S yang terlarut di dalam kondensat.</p>

</details>

<details>
<summary><h3>E. Circulating Water Pump (CWP), Kolam Air Dingin, dan Pengendalian Resirkulasi Angin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 9 (Menara Pendingin (Induced-Draft Wet Cooling Tower) dan Psikrometri Pendinginan), membahas circulating water pump (cwp), kolam air dingin, dan pengendalian resirkulasi angin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem pemompaan air dingin dari basin menara kembali ke kondensor dan mitigasi gangguan angin. (Sumber: Hensley, Cooling Tower Fundamentals, Ed. 2, SPX (2009), Bab 5 & 7.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemilihan pompa vertikal mixed-flow / turbine pump di basin air dingin (cold water basin) untuk mengalirkan debit besar pada head rendah-menengah (15–30 m).</li><li>Tata letak orientasi menara terhadap arah angin dominan guna mencegah resirkulasi udara buang lembab kembali ke kisi udara masuk (louver).</li><li>Penggunaan Variable Frequency Drive (VFD) atau motor dua kecepatan pada kipas menara untuk menghemat beban parasit saat malam hari yang dingin.</li></ul>

<h4>Definisi & notasi</h4>
<p>H_CWP (m): total dynamic head pompa sirkulasi; P_CWP (MW): daya listrik pompa CWP; eta_p: efisiensi pompa dan motor.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya hidrolik dan listrik CWP: P_CWP = (rho_w * g * Q_cw * H_CWP) / (eta_p * 10^6) (MW).</p>

<h4>Contoh & latihan</h4>
<p>Pompa CWP mengalirkan Q_cw = 3,35 m3/s pada total head H_CWP = 24,0 m dengan efisiensi gabungan pompa-motor eta_p = 0,82. Daya listrik terserap P_CWP = (995 * 9,81 * 3,35 * 24,0) / (0,82 * 10^6) = 0,957 MW (957 kW) per jalur total. Latihan: hitung penghematan daya tahunan jika head friksi kondensor berkurang 2,5 m.</p>

<h4>Batas Cakupan</h4>
<p>Membahas pompa sirkulasi dan aerodinamika eksternal menara; tidak membahas kontrol SCADA terpusat (Bab 15).</p>

<h4>Keterkaitan</h4>
<p>Menjadi penyumbang beban parasit terbesar dalam neraca daya Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan bangunan pembangkit tinggi tepat di sebelah louver menara pendingin sehingga memicu resirkulasi udara panas dan menaikkan T_wb masuk.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan rekayasa peralatan pembangkit siklus biner Organic Rankine Cycle (ORC) untuk brine bertemperatur sedang (130–175 derajat C) atau sebagai bottoming unit di PLTP flash.</p>

<details>
<summary><h3>A. Arsitektur Siklus Biner ORC: Preheater, Vaporizer, dan Recuperator</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 10 (Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan), membahas arsitektur siklus biner orc: preheater, vaporizer, dan recuperator pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang rangkaian penukar kalor shell-and-tube yang memindahkan panas brine tanpa mencampurkan fluida geotermal ke turbin. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8 & 9.)</p>

<h4>Poin bahasan</h4>
<ul><li>Susunan preheater (pemanasan cair), vaporizer/evaporator (penguapan fluida organik), dan recuperator internal untuk memanfaatkan panas sisa buangan turbin organik.</li><li>Keunggulan sistem loop tertutup (closed-loop): tidak ada pelepasan NCG/H2S ke atmosfer selama operasi normal dan brine tetap bertekanan di atas titik didih.</li><li>Penerapan unit ORC sebagai bottoming cycle pada brine buangan separator flash (seperti di Sarulla dan Sorik Marapi).</li></ul>

<h4>Definisi & notasi</h4>
<p>Q_in (kW): kalor terserap dari brine; T_pinch (derajat C): beda suhu minimum di vaporizer (pinch point, umumnya 5–8 K); eta_ORC (%): efisiensi termal neto ORC.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung kalor masuk dan daya neto ORC: Q_in = m_brine * c_p_brine * (T_b_in - T_b_out); W_neto = Q_in * eta_ORC - W_pompa_umpan.</p>

<h4>Contoh & latihan</h4>
<p>Brine bersuhu T_b_in = 165,0 derajat C dengan laju m_brine = 180,0 kg/s (c_p = 4,22 kJ/kg.K) didinginkan hingga T_b_out = 95,0 derajat C dalam preheater-vaporizer ORC. Kalor terserap Q_in = 180,0 * 4,22 * 70,0 = 53.172,0 kW. Dengan efisiensi siklus bruto 12,5%, daya turbin bruto = 6.646,5 kW; dikurangi daya pompa umpan 480,0 kW, daya neto ORC mencapai 6.166,5 kW (6,17 MW). Latihan: hitung kenaikan daya jika suhu keluar brine diturunkan ke 85,0 derajat C dan cek batas silika.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada perancangan komponen permukaan ORC; tidak membahas termodinamika teoretis umum siklus Rankine (Buku 08).</p>

<h4>Keterkaitan</h4>
<p>Terhubung dengan batasan suhu reinjeksi silika pada Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Menurunkan suhu keluar brine secara agresif di bawah batas SSI = 1,0 sehingga tabung preheater tersumbat kerak silika amorf.</p>

</details>

<details>
<summary><h3>B. Pemilihan Fluida Kerja Organik (n-Pentana, Isopentana, R245fa, dan HFO)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 10 (Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan), membahas pemilihan fluida kerja organik (n-pentana, isopentana, r245fa, dan hfo) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi kriteria termodinamika, keselamatan kebakaran, dan lingkungan dalam memilih fluida kerja ORC. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8; ASHRAE Standard 34.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbandingan kurva kejenuhan fluida kering (dry fluid: n-pentana, isopentana, R245fa) yang menjamin ekspansi turbin tetap di daerah uap superheated tanpa tetesan air.</li><li>Pertimbangan tekanan operasi, rasio ekspansi volumetrik, GWP (Global Warming Potential), ODP, dan klasifikasi mudah terbakar (ASHRAE A3 untuk hidrokarbon).</li><li>Sistem deteksi kebocoran gas hidrokarbon, pemutus darurat (ESD), serta jarak aman (hazardous area classification Zone 1/2) di sekitar unit ORC.</li></ul>

<h4>Definisi & notasi</h4>
<p>T_crit (derajat C): temperatur kritis fluida; P_crit (bar): tekanan kritis; GWP: Global Warming Potential; LEL (%): Lower Explosive Limit.</p>

<h4>Rumus & prosedur</h4>
<p>Pilih fluida kerja dengan T_crit sedikit di atas suhu sumber panas untuk pendekatan kurva pemanasan yang rapat (minim rugi eksergi), sambil menjaga tekanan kondensor > 1,05 bar abs agar udara luar tidak bocor masuk.</p>

<h4>Contoh & latihan</h4>
<p>Isopentana (T_crit = 187,2 derajat C, p_vap pada 45 derajat C = 1,78 bar abs) selalu menjaga sisi kondensor di atas tekanan atmosfer sehingga meniadakan kebutuhan pompa vakum NCG, namun membutuhkan sistem proteksi ledakan Zone 1 karena termasuk fluida mudah terbakar (LEL 1,4% vol). Latihan: bandingkan tekanan kondensor R245fa pada 45 derajat C dengan isopentana.</p>

<h4>Batas Cakupan</h4>
<p>Membahas seleksi fluida kerja dan aspek keselamatan peralatan ORC; tidak membahas manajemen limbah B3.</p>

<h4>Keterkaitan</h4>
<p>Menentukan spesifikasi segel mekanis turbin dan pompa pada Subbab C dan D.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan fluida basah (wet fluid) pada siklus ORC bertekanan rendah sehingga menyebabkan kondensasi di dalam turbin organik.</p>

</details>

<details>
<summary><h3>C. Turbin Organik (Radial Inflow vs Aksial), Segel Mekanis, dan Gearbox</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 10 (Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan), membahas turbin organik (radial inflow vs aksial), segel mekanis, dan gearbox pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merinci konstruksi turbin ekspander fluida organik berkecepatan tinggi beserta segel penahan kebocoran hidrokarbon. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbedaan turbin radial inflow (umum untuk kapasitas 1–5 MW) dan turbin aksial bertingkat sedikit (umum untuk 5–20 MW pada unit Ormat).</li><li>Rasio entalpi rendah pada fluida organik yang memungkinkan jumlah tingkat hanya 1–3 tingkat, namun dengan laju aliran massa jauh lebih besar per MW dibanding uap air.</li><li>Sistem perapat poros ganda (double mechanical seal dengan barrier fluid bertekanan) untuk memastikan nol kebocoran pentana ke atmosfer.</li></ul>

<h4>Definisi & notasi</h4>
<p>N_turbin (rpm): putaran turbin organik (bisa 3.000 rpm langsung atau > 10.000 rpm melalui gearbox); dh_org (kJ/kg): penurunan entalpi fluida organik.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung laju aliran massa fluida organik: m_org = W_bruto / (dh_is_org * eta_t_org).</p>

<h4>Contoh & latihan</h4>
<p>Sebuah turbin ORC menghasilkan 6.646,5 kW dengan penurunan entalpi isentropik isopentana hanya dh_is_org = 78,0 kJ/kg dan eta_t = 0,85. Laju massa isopentana yang bersirkulasi mencapai m_org = 6.646,5 / (78,0 * 0,85) = 100,25 kg/s (hampir 5 kali lipat massa uap air untuk daya yang sama). Latihan: hitung rasio luas aliran jika volume spesifik keluar isopentana 0,21 m3/kg.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain mekanis turbin organik; tidak membahas turbin uap air (Bab 4–5).</p>

<h4>Keterkaitan</h4>
<p>Berhubungan langsung dengan efisiensi pompa umpan organik pada Subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pemantauan kebocoran oli penghalang (barrier fluid) pada segel mekanis ganda yang menjadi indikator awal kerusakan seal.</p>

</details>

<details>
<summary><h3>D. Pompa Umpan Fluida Organik (Feed Pump) dan Back Work Ratio (BWR)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 10 (Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan), membahas pompa umpan fluida organik (feed pump) dan back work ratio (bwr) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis konsumsi daya pompa siklus ORC yang jauh lebih besar proporsinya dibandingkan pompa kondensat PLTP uap. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 8; Karassik et al., Pump Handbook.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mengapa pompa umpan cairan organik bertekanan 15–30 bar menyerap 8–15% dari daya bruto turbin organik (Back Work Ratio tinggi).</li><li>Penggunaan pompa sentrifugal multistage dengan penggerak VFD dan kontrol resirkulasi aliran minimum untuk mencegah kavitasi cairan organik jenuh.</li><li>Perhitungan margin NPSHa pada hotwell kondensor ORC.</li></ul>

<h4>Definisi & notasi</h4>
<p>BWR (%): Back Work Ratio (W_pompa / W_turbin_bruto * 100%); Delta_p_pump (bar): kenaikan tekanan pompa umpan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya pompa umpan: W_pompa = (m_org * Delta_p_pump) / (rho_org * eta_pump * eta_motor) (kW); evaluasi BWR = W_pompa / W_turbin_bruto * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Pada sirkulasi m_org = 100,25 kg/s isopentana cair (rho_org = 605 kg/m3), pompa menaikkan tekanan sebesar Delta_p = 20,0 bar (2.000 kPa) dengan efisiensi gabungan 0,69. Daya pompa W_pompa = (100,25 * 2.000) / (605 * 0,69) = 480,3 kW, menghasilkan BWR = 480,3 / 6.646,5 * 100% = 7,23%. Latihan: hitung ulang BWR jika tekanan evaporator dinaikkan ke 26 bar.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada pompa umpan fluida kerja ORC; tidak membahas pompa air pendingin (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Menjelaskan komponen beban parasit khusus pada Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan BWR tinggi fluida organik dalam studi kelayakan awal sehingga mengoverestimasi daya neto unit ORC.</p>

</details>

<details>
<summary><h3>E. Penukar Kalor Brine-to-Organik: Desain Tabung, Pembersihan, dan Bypass</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 10 (Pembangkit Siklus Biner (ORC): Penukar Kalor, Fluida Kerja, Turbin Organik, dan Pompa Umpan), membahas penukar kalor brine-to-organik: desain tabung, pembersihan, dan bypass pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang penukar kalor shell-and-tube yang tahan pengotoran brine dan mudah dibersihkan secara berkala. (Sumber: Bergman et al., Fundamentals of Heat and Mass Transfer, Ed. 8, Wiley (2017); TEMA Standards.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penempatan brine panas di sisi dalam tabung (tube side) agar endapan kerak silika atau kalsit mudah dibersihkan secara mekanis (hydro-blasting / bullet cleaning), sementara fluida organik berada di sisi selubung (shell side).</li><li>Pemilihan material tabung (baja karbon, SS 316L, atau paduan nikel) sesuai pH dan kadar klorida brine.</li><li>Desain katup bypass brine otomatis saat unit ORC trip agar sumur produksi dan sistem reinjeksi tetap mengalir lancar.</li></ul>

<h4>Definisi & notasi</h4>
<p>R_f (m2.K/W): faktor pengotoran (fouling factor) sisi brine; U_dirty (W/m2.K): koefisien pindah kalor terkoreksi fouling.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung penurunan kinerja akibat fouling: 1/U_dirty = 1/U_clean + R_f_brine; rancang luas penukar kalor dengan margin fouling minimal 20–30%.</p>

<h4>Contoh & latihan</h4>
<p>Penukar kalor bersih memiliki U_clean = 1.400 W/m2.K (tahanan 0,000714 m2.K/W). Bila kerak silika tipis menambah R_f = 0,00035 m2.K/W, maka U_dirty turun menjadi 1 / (0,000714 + 0,00035) = 939,8 W/m2.K (turun 32,9%), menuntut penjadwalan pembersihan tabung. Latihan: hitung penambahan luas penukar kalor yang dibutuhkan untuk mengantisipasi fouling tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain mekanis penukar kalor ORC; tidak membahas kimia inhibitor silika (Bab 11).</p>

<h4>Keterkaitan</h4>
<p>Menjadi bagian dari rencana pemeliharaan berkala pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Meletakkan brine kotor di sisi shell yang mustahil dibersihkan secara mekanis saat terjadi pengerakan berat.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas mekanisme pengendapan kerak mineral dan serangan korosi kimia pada peralatan permukaan PLTP serta metode mitigasi kimia-mekanisnya.</p>

<details>
<summary><h3>A. Pengkerakan Silika Amorf, Silica Saturation Index (SSI), dan Titik Jenuh Brine</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 11 (Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP), membahas pengkerakan silika amorf, silica saturation index (ssi), dan titik jenuh brine pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung ambang kejenuhan silika pasca-flashing dan mencegah penyumbatan jalur pipa brine, flasher, dan pompa reinjeksi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 11; Gupta & Roy (2007).)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbedaan kelarutan kuarsa di reservoir dan silika amorf di permukaan sebagai pengontrol utama laju polimerisasi dan pengendapan kerak.</li><li>Peningkatan konsentrasi silika terlarut akibat penguapan (flashing) fraksi air menjadi uap di separator.</li><li>Metode pengendalian: pembatasan tekanan pemisahan (menjaga suhu brine di atas suhu jenuh silika amorf), modifikasi pH (pengasaman asam sulfat pH 5,0–5,5), dan injeksi inhibitor polimer organik.</li></ul>

<h4>Definisi & notasi</h4>
<p>SSI: Silica Saturation Index (C_SiO2_aktual / S_amorf(T)); C_0 (ppm): kadar silika awal brine; x_flash: fraksi uap terpisahkan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung kadar silika pasca-flash dan SSI: C_flash = C_0 / (1 - x_flash); SSI = C_flash / S_amorf(T_flash). Jaga SSI <= 1,0–1,1 atau perlambat kinetika polimerisasi dengan pengasaman.</p>

<h4>Contoh & latihan</h4>
<p>Brine reservoir mengandung C_0 = 620 ppm SiO2 pada 180 derajat C. Setelah mengalami flashing dengan fraksi uap x_flash = 0,13 menuju suhu 115 derajat C, kadar silika pekat menjadi C_flash = 620 / (1 - 0,13) = 712,64 ppm. Karena kelarutan silika amorf pada 115 derajat C sekitar 445 ppm, maka SSI = 712,64 / 445 = 1,60 (> 1,0), menandakan risiko kerak silika berat bila tidak diberi inhibitor atau dinaikkan tekanan pemisahannya. Latihan: hitung fraksi flash maksimum agar SSI tidak melebihi 1,10 pada 140 derajat C (S_amorf ~ 570 ppm).</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada kimia pengendapan silika di peralatan permukaan; tidak membahas geokimia geotermometer kuarsa (Buku 09).</p>

<h4>Keterkaitan</h4>
<p>Menentukan batas suhu keluar brine pada flasher (Bab 3) dan preheater ORC (Bab 10).</p>

<h4>Kesalahan umum</h4>
<p>Mendinginkan brine di kolam terbuka sebelum reinjeksi sehingga memicu polimerisasi silika cepat yang menyumbat pompa dan sumur injeksi.</p>

</details>

<details>
<summary><h3>B. Pengendapan Kalsit (CaCO3) di Katup Kontrol dan Metode Injeksi Inhibitor</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 11 (Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP), membahas pengendapan kalsit (caco3) di katup kontrol dan metode injeksi inhibitor pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengendalikan pembentukan kerak kalsium karbonat akibat pelepasan gas CO2 saat penurunan tekanan mendadak. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mekanisme kimia kesetimbangan karbonat: pelepasan gas CO2 saat flashing menggeser pH ke arah basa dan menurunkan kelarutan CaCO3 secara tajam (kelarutan retrograd terhadap suhu).</li><li>Lokasi rawan kerak kalsit: tepat di hilir katup pengatur tekanan kepala sumur, pelat orifice, dan katup kontrol separator.</li><li>Penggunaan sistem injeksi inhibitor fosfonat/poliakrilat secara kontinu melalui tabung kapiler ke dalam sumur atau hulu katup kontrol.</li></ul>

<h4>Definisi & notasi</h4>
<p>SI_calcite: Langelier / Calcite Saturation Index; D_inh (ppm): dosis inhibitor kimia (umumnya 2–10 ppm berdasarkan laju massa brine).</p>

<h4>Rumus & prosedur</h4>
<p>Laju pompa dosing inhibitor: Q_inh (L/jam) = (m_brine * 3.600 * D_inh) / (10^6 * rho_inh * C_aktif).</p>

<h4>Contoh & latihan</h4>
<p>Sumur menghasilkan brine 85,0 kg/s (= 306.000 kg/jam) dengan kebutuhan dosis inhibitor kalsit murni 5,0 ppm menggunakan larutan komersial konsentrasi aktif 25% (densitas 1,10 kg/L). Laju injeksi larutan Q_inh = (306.000 * 5,0) / (10^6 * 1,10 * 0,25) = 5,56 L/jam. Latihan: hitung volume tangki stok inhibitor untuk operasi 30 hari tanpa pengisian ulang.</p>

<h4>Batas Cakupan</h4>
<p>Membahas mitigasi kalsit di fasilitas permukaan dan katup kepala sumur; tidak membahas stimulasi asam matriks reservoir.</p>

<h4>Keterkaitan</h4>
<p>Melindungi fungsi katup kontrol level separator Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menghentikan pompa dosing inhibitor selama beberapa hari tanpa pengawasan sehingga katup kontrol level separator terkunci penuh kerak kalsit.</p>

</details>

<details>
<summary><h3>C. Kerak Sulfida Logam Berat (PbS, ZnS, FeS) dan Erosi Partikel Padat</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 11 (Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP), membahas kerak sulfida logam berat (pbs, zns, fes) dan erosi partikel padat pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali kerak sulfida logam berat serta keausan abrasif pada nosel turbin dan katup pengendali. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 11 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pembentukan kerak galena (PbS), sfalerit (ZnS), dan pirit/pirotit (FeS) pada lapangan brine bersalinitas tinggi dan bertemperatur tinggi (seperti Dieng).</li><li>Serpihan kerak FeS yang terlepas dari dinding pipa karbon saat start-up dan mengikis tepi depan sudu tingkat pertama turbin (solid particle erosion).</li><li>Pemilihan pelapisan keras (tungsten carbide / stellite) pada dudukan katup kontrol serta pembersihan saringan uap secara terjadwal.</li></ul>

<h4>Definisi & notasi</h4>
<p>Delta_p_strainer (bar): beda tekan melintasi saringan uap masuk turbin; L_erosi (mm/tahun): laju pengikisan logam.</p>

<h4>Rumus & prosedur</h4>
<p>Pantau tren kenaikan beda tekan steam strainer sebelum katup ESV; bila melampaui 0,25–0,35 bar, jadwalkan pembersihan saringan untuk mencegah keruntuhan kasa akibat tekanan diferensial.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah unit mengalami kenaikan beda tekan strainer masuk turbin dari 0,05 bar menjadi 0,32 bar dalam 4 bulan setelah perbaikan pipa uap. Inspeksi menemukan serpihan kerak FeS tertahan di kasa, menyelamatkan nosel tingkat pertama dari hantaman partikel keras berkecepatan >300 m/s. Latihan: sebutkan dampak jika kasa strainer robek akibat beda tekan ekstrem.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada penanganan kerak sulfida dan partikel padat di permukaan; tidak membahas erosi tetesan air (Bab 5).</p>

<h4>Keterkaitan</h4>
<p>Menjadi pertimbangan desain strainer pada Bab 6 dan prosedur inspeksi Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pembilasan (blowing) jalur pipa baru setelah perbaikan pengelasan sehingga terak las dan kerak FeS menghantam sudu turbin.</p>

</details>

<details>
<summary><h3>D. Korosi Asam (H2S, CO2, HCl), Sulfide Stress Cracking, dan Seleksi Material</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 11 (Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP), membahas korosi asam (h2s, co2, hcl), sulfide stress cracking, dan seleksi material pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memilih paduan logam dan pelapisan non-logam untuk melawan serangan kimia khas fluida panas bumi. (Sumber: NACE MR0175 / ISO 15156; DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mekanisme korosi seragam oleh kondensat asam karbonat (CO2 terlarut) dan asam sulfat hasil oksidasi H2S di menara pendingin.</li><li>Mekanisme korosi sumuran (pitting) dan retak tegang (Stress Corrosion Cracking/SCC) oleh ion klorida pada baja tahan karat seri 304/316 di atas 60 derajat C.</li><li>Aturan NACE MR0175 / ISO 15156: pembatasan kekerasan logam <= 22 HRC untuk mencegah Sulfide Stress Cracking (SSC) pada komponen bertegangan tarik tinggi di lingkungan H2S.</li></ul>

<h4>Definisi & notasi</h4>
<p>CR (mm/tahun): Corrosion Rate; PREN: Pitting Resistance Equivalent Number (%Cr + 3,3*%Mo + 16*%N); HRC_max: batas kekerasan 22 HRC.</p>

<h4>Rumus & prosedur</h4>
<p>Gunakan paduan ber-PREN > 32–35 (seperti Duplex 2205) atau Titanium pada tabung kondensor berklorida tinggi serta batasi kekerasan baut/rotor di bawah 22 HRC.</p>

<h4>Contoh & latihan</h4>
<p>Air kondensat mengandung 180 ppm klorida pada suhu 50 derajat C. Baja tahan karat 304L (PREN ~19) berisiko mengalami pitting dalam hitungan bulan, sedangkan Duplex 2205 (22% Cr, 3% Mo, 0,16% N -> PREN = 22 + 3,3*3 + 16*0,16 = 34,46) dan Titanium Grade 2 tahan terhadap serangan klorida maupun H2S. Latihan: hitung nilai PREN baja SS 316L (17% Cr, 2,2% Mo, 0,05% N).</p>

<h4>Batas Cakupan</h4>
<p>Membahas korosi material peralatan pembangkit; tidak membahas korosi casing sumur produksi.</p>

<h4>Keterkaitan</h4>
<p>Menentukan pilihan material tabung kondensor (Bab 7), sudu turbin (Bab 4), dan menara pendingin (Bab 9).</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan baja tahan karat 304 biasa untuk perpipaan kondensat panas berklorida tanpa mengevaluasi risiko retak tegang klorida.</p>

</details>

<details>
<summary><h3>E. Sistem Injeksi Soda Kaustik (NaOH) untuk Netralisasi Uap Asam Klorida</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 11 (Penanggulangan Pengkerakan (Scaling: Silika, Kalsit, Sulfida) dan Korosi Material PLTP), membahas sistem injeksi soda kaustik (naoh) untuk netralisasi uap asam klorida pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem pengondisian uap (steam scrubbing / caustic injection) untuk menetralkan gas HCl volatil pada lapangan bertemperatur sangat tinggi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 7 & 11.)</p>

<h4>Poin bahasan</h4>
<ul><li>Sumber gas HCl pada uap superheated/kering bersuhu tinggi yang langsung membentuk asam klorida pekat saat titik embun pertama tercapai di tingkat akhir turbin.</li><li>Injeksi larutan encer NaOH atau NH3 di hulu scrubber untuk mengubah HCl menjadi garam NaCl yang langsung tertangkap bersama tetesan air di demister.</li><li>Pengendalian ketat rasio injeksi agar tidak terjadi kelebihan NaOH yang justru memicu caustic stress corrosion cracking pada rotor turbin.</li></ul>

<h4>Definisi & notasi</h4>
<p>pH_kondensat: target pH kondensat aman (6,5–7,5); Cl_residual (ppm): sisa klorida di hilir scrubber (< 1,0 ppm).</p>

<h4>Rumus & prosedur</h4>
<p>Hitung kebutuhan stoikiometri NaOH (M = 40 g/mol) terhadap HCl (M = 36,46 g/mol): m_NaOH = m_HCl * (40 / 36,46), diikuti pencucian air kondensat di scrubber.</p>

<h4>Contoh & latihan</h4>
<p>Aliran uap 90 kg/s membawa 15 ppm HCl (= 1,35 g/s = 4,86 kg/jam). Kebutuhan stoikiometri NaOH murni adalah 4,86 * (40 / 36,46) = 5,33 kg/jam. Pencucian dengan air semprot di scrubber menurunkan kadar klorida uap dari 15 ppm menjadi < 0,5 ppm sebelum masuk turbin. Latihan: jelaskan bahaya jika injeksi NaOH dilakukan tanpa scrubber/demister yang memadai di hilirnya.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada rekayasa injeksi penetral uap permukaan; tidak membahas geokimia pembentukan HCl magmatik.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi fungsi pemurnian uap scrubber di Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menginjeksikan NaOH pekat terlalu dekat dengan katup masuk turbin tanpa jarak pencampuran dan pemisahan tetesan di scrubber.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas peralatan konversi mekanis-ke-listrik pada PLTP, sistem pendinginan generator di lingkungan bergas H2S, trafo penaik tegangan, serta perlengkapan proteksi switchgear.</p>

<details>
<summary><h3>A. Konstruksi Generator Sinkron PLTP, Pendinginan Udara-Air (TEWAC), dan Proteksi H2S</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 12 (Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear), membahas konstruksi generator sinkron pltp, pendinginan udara-air (tewac), dan proteksi h2s pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan spesifikasi generator sinkron 2-kutub (3.000 rpm pada 50 Hz) dan perlindungannya terhadap gas korosif panas bumi. (Sumber: IEEE Std C50.13 & DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Konfigurasi generator 3-fasa bertegangan terminal 11–13,8 kV dengan faktor daya nominal 0,85 lagging dan pendinginan Totally Enclosed Water-to-Air Cooled (TEWAC) bertekanan positif.</li><li>Masalah utama lingkungan PLTP: gas H2S yang merembes dapat menyerang kumparan tembaga, slip ring, dan sambungan perak sehingga memicu korosi sulfida hitam (copper sulfide).</li><li>Solusi proteksi: ruang generator bertekanan positif menggunakan udara terfilter karbon aktif/kalium permanganat (chemical scrubber HVAC) serta pelapisan konformal atau emas/timah pada kontak kritis.</li></ul>

<h4>Definisi & notasi</h4>
<p>S (MVA): daya semu generator; P (MW): daya aktif; cos(phi): faktor daya; I_L (A): arus line terminal; V_L (kV): tegangan line-to-line.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung daya semu dan arus nominal: S = P / cos(phi); I_L = (S * 1.000) / (sqrt(3) * V_L).</p>

<h4>Contoh & latihan</h4>
<p>Generator berkapasitas P = 55,0 MW dengan faktor daya 0,85 pada tegangan V_L = 11,8 kV memiliki daya semu S = 55,0 / 0,85 = 64,71 MVA. Arus nominal stator I_L = (64,71 * 1.000) / (1,73205 * 11,8) = 3.165,93 A. Latihan: hitung kapasitas daya reaktif maksimum (MVAR) yang dapat disuplai generator pada beban penuh.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi generator sinkron PLTP dan proteksi lingkungannya; tidak membahas sinkronisasi jaringan (Bab 13).</p>

<h4>Keterkaitan</h4>
<p>Menjadi sumber daya bagi transformator step-up pada Subbab C dan switchgear Subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Mengambil udara pendingin langsung dari luar ruangan tanpa filtrasi kimia H2S sehingga isolasi stator dan kontak relai rusak dalam 1–2 tahun.</p>

</details>

<details>
<summary><h3>B. Sistem Eksitasi Brushless vs Statik dan Automatic Voltage Regulator (AVR)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 12 (Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear), membahas sistem eksitasi brushless vs statik dan automatic voltage regulator (avr) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem eksitasi medan rotor untuk menjaga kestabilan tegangan terminal dan menyuplai daya reaktif jaringan. (Sumber: IEEE Std 421.5 Recommended Practice for Excitation System Models; IEEE Std C37.102.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbandingan sistem eksitasi tanpa sikat (brushless exciter dengan dioda putar) yang sangat disukai di PLTP karena meniadakan sikat karbon-kolektor yang rentan korosi H2S, vs eksitasi statik thyristor.</li><li>Fungsi Automatic Voltage Regulator (AVR) dalam mengatur arus medan eksiter untuk menjaga tegangan terminal +/- 0,5% serta Power System Stabilizer (PSS) untuk meredam osilasi jaringan.</li><li>Pembatas eksitasi kurang (UEL) dan eksitasi lebih (OEL) sesuai kurva kapabilitas generator.</li></ul>

<h4>Definisi & notasi</h4>
<p>V_f (V): tegangan eksitasi; I_f (A): arus medan; K_AVR: penguatan loop AVR; Q_gen (MVAR): daya reaktif keluaran.</p>

<h4>Rumus & prosedur</h4>
<p>Pengaturan tegangan mengikuti kurva kapabilitas: Q_max dibatasi oleh pemanasan rotor (I_f_max) di sisi lagging dan pemanasan inti ujung stator di sisi leading.</p>

<h4>Contoh & latihan</h4>
<p>Saat tegangan busbar 150 kV turun 3% akibat gangguan eksternal, AVR segera menaikkan arus eksitasi untuk menyuntikkan daya reaktif tambahan (hingga batas +39,5 MVAR pada generator 64,71 MVA) guna menopang profil tegangan sistem. Latihan: jelaskan mengapa eksiter brushless lebih unggul daripada sistem slip-ring di area uap H2S.</p>

<h4>Batas Cakupan</h4>
<p>Membahas sistem eksitasi dan AVR generator; tidak membahas kendali frekuensi governor turbin (Bab 6).</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan pengaturan faktor daya saat sinkronisasi di Bab 13.</p>

<h4>Kesalahan umum</h4>
<p>Mengoperasikan generator terlalu jauh di daerah leading (under-excited) tanpa pembatas UEL sehingga ujung inti stator mengalami pemanasan berlebih.</p>

</details>

<details>
<summary><h3>C. Transformator Step-Up Utama (GSU) dan Transformator Pemakaian Sendiri (UAT)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 12 (Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear), membahas transformator step-up utama (gsu) dan transformator pemakaian sendiri (uat) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung rating, rasio belitan, dan sistem pendinginan transformator penaik tegangan ke jaringan transmisi 150 kV atau 275 kV. (Sumber: IEEE Std C57.12.00; IEC 60076 Power Transformers.)</p>

<h4>Poin bahasan</h4>
<ul><li>Generator Step-Up Transformer (GSU) hubungan YNd11 atau YNd5 untuk menaikkan tegangan 11,8 kV ke 150 kV (atau 275 kV di Sumatra) beserta On-Load Tap Changer (OLTC).</li><li>Unit Auxiliary Transformer (UAT) yang menyadap daya dari busbar generator untuk menyuplai motor CWP, kipas menara pendingin, dan LRVP.</li><li>Pendinginan ONAF/ONAN, pemantauan gas terlarut (DGA), serta sistem proteksi Buchholz dan tangki pemadam api.</li></ul>

<h4>Definisi & notasi</h4>
<p>S_GSU (MVA): kapasitas trafo utama; Z_pu (%): impedansi hubung singkat trafo (~10–12%); I_HV (A): arus sisi tegangan tinggi.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung arus sisi tegangan tinggi: I_HV = (S_GSU * 1.000) / (sqrt(3) * V_HV); pilih rating GSU >= S_gen pada kondisi pendinginan paksa (ONAF).</p>

<h4>Contoh & latihan</h4>
<p>Trafo GSU berkapasitas S = 64,71 MVA menaikkan tegangan dari 11,8 kV ke 150,0 kV. Arus nominal sisi tegangan tinggi I_HV = (64,71 * 1.000) / (1,73205 * 150,0) = 249,05 A. Untuk keperluan beban parasit 4,5 MW, UAT berkapasitas 7,5 MVA menurunkan tegangan dari 11,8 kV ke 6,3 kV dan 400 V. Latihan: hitung arus hubung singkat simetris maksimum di sisi 150 kV jika impedansi trafo 11%.</p>

<h4>Batas Cakupan</h4>
<p>Membahas trafo daya utama dan pemakaian sendiri di pembangkit; tidak membahas jaringan transmisi eksternal (Bab 13).</p>

<h4>Keterkaitan</h4>
<p>Menjadi penghubung antara generator (Subbab A) dan gardu induk (Bab 13).</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan rating arus sesaat akibat arus pengasutan (starting current) motor CWP berdaya besar saat menentukan kapasitas UAT.</p>

</details>

<details>
<summary><h3>D. Switchgear Tegangan Menengah, Generator Circuit Breaker (GCB), dan Sistem DC</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 12 (Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear), membahas switchgear tegangan menengah, generator circuit breaker (gcb), dan sistem dc pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang panel distribusi tegangan menengah 6,3 kV / 400 V, pemutus tenaga generator, dan pasokan daya cadangan DC/UPS. (Sumber: IEEE Std C37.013 (Generator Circuit Breakers); IEC 62271 Switchgear.)</p>

<h4>Poin bahasan</h4>
<ul><li>Peran Generator Circuit Breaker (GCB) di antara generator dan trafo GSU: memungkinkan daya pemakaian sendiri tetap dipasok dari jaringan melalui GSU-UAT saat start-up tanpa trafo start-up terpisah.</li><li>Switchgear tegangan menengah (6,3 kV tipe Vacuum atau SF6) untuk motor besar (CWP, LRVP) dan Motor Control Center (MCC) 400 V.</li><li>Sistem baterai 110 V DC dan UPS untuk menjamin suplai relai proteksi, DCS, dan pompa oli darurat saat unit blackout.</li></ul>

<h4>Definisi & notasi</h4>
<p>I_sc (kA): kapasitas pemutusan hubung singkat (breaking capacity); V_DC (V): tegangan bus DC proteksi (110 V DC); t_autonomy (jam): waktu cadangan baterai.</p>

<h4>Rumus & prosedur</h4>
<p>Kapasitas baterai: C_Ah = (I_beban_DC * t_cadangan) / (DoD * faktor_suhu), dengan cadangan minimum 2–4 jam termasuk beban pompa oli darurat selama coast-down.</p>

<h4>Contoh & latihan</h4>
<p>Jika beban kontinu sistem proteksi dan DCS sebesar 35 A dan pompa oli darurat menarik 120 A selama 0,5 jam saat coast-down, total energi DC yang dibutuhkan selama 2 jam adalah (35 * 2) + (120 * 0,5) = 130 Ah. Dengan faktor aman dan batas kedalaman pengosongan (DoD = 0,8), dipilih bank baterai 110 V DC berkapasitas minimal 200 Ah. Latihan: hitung keunggulan operasi start-up menggunakan GSU+GCB dibanding skema unit tanpa GCB.</p>

<h4>Batas Cakupan</h4>
<p>Membahas switchgear internal pembangkit dan sistem DC; tidak membahas desain menara SUTT.</p>

<h4>Keterkaitan</h4>
<p>Menjamin keandalan pasokan listrik bagi sistem otomasi Bab 15 dan prosedur trip Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan panel switchgear listrik tepat di sebelah katup pelepas uap atau jalur NCG tanpa penyegelan ruangan bertekanan positif.</p>

</details>

<details>
<summary><h3>E. Relai Proteksi Generator-Transformator dan Sistem Pentanahan</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 12 (Generator Sinkron, Sistem Eksitasi, Transformator Step-Up, dan Switchgear), membahas relai proteksi generator-transformator dan sistem pentanahan pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengonfigurasi skema proteksi elektrikal terkoordinasi untuk melindungi aset pembangkit berharga tinggi dari gangguan internal maupun eksternal. (Sumber: IEEE Std C37.102 Guide for AC Generator Protection.)</p>

<h4>Poin bahasan</h4>
<ul><li>Proteksi diferensial generator (87G) dan trafo (87T) sebagai proteksi utama cepat terhadap hubung singkat fasa-ke-fasa di dalam zona belitan.</li><li>Proteksi gangguan bumi stator 95–100% (64G), daya balik (32R/Reverse Power) saat turbin trip agar generator tidak menjadi motor, serta kehilangan eksitasi (40).</li><li>Pentanahan titik netral generator melalui High-Resistance Grounding (HRG / NGR dengan trafo distribusi) untuk membatasi arus gangguan tanah di bawah 5–15 A.</li></ul>

<h4>Definisi & notasi</h4>
<p>ANSI 87G/87T: proteksi diferensial; ANSI 32R: reverse power; ANSI 64G: stator earth fault; I_g_max (A): batas arus gangguan tanah stator.</p>

<h4>Rumus & prosedur</h4>
<p>Setel relai reverse power (32R) pada ambang ~0,5–2% daya nominal (dengan tunda waktu 5–10 detik) untuk memicu trip pemutus tenaga ketika pasokan uap terhenti.</p>

<h4>Contoh & latihan</h4>
<p>Generator 55 MW (S = 64,71 MVA) ditanahkan melalui skema High-Resistance Grounding yang membatasi arus gangguan tanah satu fasa pada terminal 11,8 kV hingga maksimum 10 A, mencegah kerusakan laminasi inti besi stator yang mahal diperbaiki. Relai 32R diset pada -0,5 MW (daya balik) dengan tunda 5 detik sebagai pengaman akhir urutan trip turbin. Latihan: mengapa gangguan tanah stator pada generator harus dibatasi arusnya sekecil mungkin?</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada proteksi elektrikal generator dan trafo unit; tidak membahas proteksi jarak saluran transmisi (Bab 13).</p>

<h4>Keterkaitan</h4>
<p>Berkoordinasi dengan logika trip mekanis turbin pada Bab 6 dan Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan relai reverse power membuka pemutus tenaga lebih dulu sebelum katup ESV dipastikan tertutup penuh, yang memicu overspeed berat.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur sinkronisasi generator ke jaringan transmisi, analisis rugi dan jatuh tegangan saluran evakuasi daya di daerah pegunungan, serta kepatuhan Grid Code PLN.</p>

<details>
<summary><h3>A. Syarat dan Prosedur Sinkronisasi Generator PLTP ke Jaringan Transmisi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 13 (Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP), membahas syarat dan prosedur sinkronisasi generator pltp ke jaringan transmisi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjalankan prosedur penyambungan paralel generator dengan jaringan tanpa menimbulkan lonjakan arus maupun torsi kejut. (Sumber: IEEE Std C37.102; Grid Code Sistem Jawa-Madura-Bali / Sumatra PT PLN (Persero).)</p>

<h4>Poin bahasan</h4>
<ul><li>Empat syarat mutlak sinkronisasi: kesamaan urutan fasa, selisih magnitudo tegangan (Delta_V <= 2%), selisih frekuensi (Delta_f <= 0,1 Hz), dan selisih sudut fasa (Delta_theta <= 5–10 derajat).</li><li>Peran Auto-Synchronizer dan Synchrocheck Relay (ANSI 25) yang menghitung waktu tutup pemutus tenaga (breaker closing time ~60–80 ms) agar kontak menutup tepat pada sudut 0 derajat.</li><li>Penerapan beban awal minimum (minimum forward load ~5–10% rating) segera setelah sinkronisasi agar relai daya balik (32R) tidak aktif.</li></ul>

<h4>Definisi & notasi</h4>
<p>Delta_V (%): selisih tegangan; Delta_f (Hz): selisih frekuensi; Delta_theta (derajat): selisih sudut fasa; ANSI 25: synchrocheck.</p>

<h4>Rumus & prosedur</h4>
<p>Atur putaran turbin sedikit di atas frekuensi jaringan (misal +0,05 Hz atau 50,05 Hz) saat mendekati sudut nol agar saat pemutus tenaga menutup, generator langsung mengirim daya positif ke jaringan.</p>

<h4>Contoh & latihan</h4>
<p>Jika jaringan berada pada 50,00 Hz dan generator diputar pada 50,05 Hz (slip 0,05 Hz = 18 derajat/detik), dengan waktu tutup pemutus tenaga 70 ms, Auto-Synchronizer mengirim sinyal tutup pada sudut mendahului 18 * 0,070 = 1,26 derajat sebelum nol sehingga kontak bertemu tepat di sudut 0 derajat. Latihan: hitung torsi kejut berbahaya jika sinkronisasi keliru dilakukan pada sudut fasa 120 derajat.</p>

<h4>Batas Cakupan</h4>
<p>Membahas teknik sinkronisasi di gardu pembangkit; tidak membahas desain proteksi internal trafo (Bab 12).</p>

<h4>Keterkaitan</h4>
<p>Menjadi tahapan krusial pada prosedur start-up unit di Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan sinkronisasi pada frekuensi generator lebih rendah dari jaringan sehingga daya langsung mengalir balik ke generator dan memicu trip reverse power.</p>

</details>

<details>
<summary><h3>B. Konfigurasi Gardu Induk (Switchyard) dan Saluran Evakuasi Daya (SUTT 150 kV / 275 kV)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 13 (Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP), membahas konfigurasi gardu induk (switchyard) dan saluran evakuasi daya (sutt 150 kv / 275 kv) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang tata letak gardu induk pembangkit dan menghitung rugi daya pada saluran transmisi menuju titik interkoneksi PLN. (Sumber: SPLN / Grid Code PT PLN (Persero); Glover, Sarma & Overbye, Power System Analysis and Design.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pilihan konfigurasi busbar gardu induk: Single Busbar untuk unit tunggal kecil, Double Busbar atau One-and-a-Half Breaker (1,5 PMT) untuk klaster PLTP berkapasitas besar (>150 MW).</li><li>Perhitungan rugi daya aktif (3 * I^2 * R) dan jatuh tegangan pada saluran udara tegangan tinggi (SUTT) konduktor ACSR/ACCC dari lokasi gunung menuju gardu induk PLN.</li><li>Pemasangan proteksi jarak (Distance Relay ANSI 21), Line Differential (87L), dan Lightning Arrester di daerah rawan petir pegunungan.</li></ul>

<h4>Definisi & notasi</h4>
<p>R_line (ohm/km): resistansi konduktor per km; L_trans (km): panjang saluran transmisi; P_loss (MW): rugi daya saluran 3-fasa.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung rugi daya saluran 3-fasa: P_loss = 3 * I_HV^2 * (R_line * L_trans) / 10^6 (MW).</p>

<h4>Contoh & latihan</h4>
<p>Daya 55 MW (I_HV = 249,05 A pada 150 kV) dievakuasi melalui saluran SUTT sepanjang L_trans = 18,0 km dengan resistansi R_line = 0,12 ohm/km (R_tot = 2,16 ohm). Rugi daya saluran adalah P_loss = 3 * (249,05)^2 * 2,16 / 10^6 = 0,402 MW, atau hanya 0,73% dari daya terkirim. Latihan: hitung kenaikan persentase rugi daya jika proyek menggunakan saluran 70 kV alih-alih 150 kV pada jarak yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Membahas gardu induk pembangkit dan saluran evakuasi hingga titik transaksi; tidak membahas jaringan distribusi tegangan menengah 20 kV.</p>

<h4>Keterkaitan</h4>
<p>Terhubung dengan penempatan titik ukur transaksi energi pada Subbab D.</p>

<h4>Kesalahan umum</h4>
<p>Merancang saluran evakuasi daya di punggung bukit vulkanik tanpa perhitungan keraunic level (hari guruh) dan tahanan pentanahan menara yang memadai.</p>

</details>

<details>
<summary><h3>C. Kepatuhan Grid Code PLN: Ride-Through Gangguan (LVRT), Pengaturan Tegangan, dan Frekuensi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 13 (Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP), membahas kepatuhan grid code pln: ride-through gangguan (lvrt), pengaturan tegangan, dan frekuensi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memastikan PLTP memenuhi persyaratan teknis penyambungan (Grid Code) selama gangguan transien di sistem transmisi. (Sumber: Peraturan Menteri ESDM tentang Aturan Jaringan Sistem Tenaga Listrik (Grid Code PLN).)</p>

<h4>Poin bahasan</h4>
<ul><li>Persyaratan Low Voltage Ride-Through (LVRT): kemampuan unit PLTP tetap tersambung selama beberapa ratus milidetik ketika tegangan jaringan anjlok akibat gangguan eksternal.</li><li>Rentang operasi frekuensi kontinu (misal 49,0–51,0 Hz) dan operasi terbatas (47,5–52,0 Hz) sesuai Aturan Jaringan Tenaga Listrik.</li><li>Koordinasi kemampuan pasokan daya reaktif (cos phi 0,85 lagging hingga 0,95 leading) untuk mendukung profil tegangan gardu induk daerah terpencil.</li></ul>

<h4>Definisi & notasi</h4>
<p>LVRT: Low Voltage Ride-Through; f_min, f_max (Hz): batas frekuensi operasi; Q_support (MVAR): kontribusi daya reaktif.</p>

<h4>Rumus & prosedur</h4>
<p>Pastikan relai under-voltage motor bantu (CWP/LRVP) memiliki tunda waktu lebih lama daripada kurva LVRT agar pembangkit tidak trip hanya karena penurunan tegangan sesaat di transmisi.</p>

<h4>Contoh & latihan</h4>
<p>Saat terjadi hubung singkat 1 fasa di saluran 150 kV sejauh 40 km selama 150 ms, tegangan bus turun sementara menjadi 40% nominal. Jika kontaktor motor CWP tidak dilengkapi under-voltage ride-through (atau DC latching), motor akan lepas dan memaksa turbin trip meski gangguan transmisi sudah pulih dalam 150 ms. Latihan: sebutkan dua langkah proteksi agar motor bantu tetap bertahan melewati kedip tegangan 200 ms.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada kepatuhan teknis Grid Code; tidak membahas aspek komersial denda kontrak.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan kendali governor Bab 6 dan AVR Bab 12.</p>

<h4>Kesalahan umum</h4>
<p>Menyetel relai frekuensi atau tegangan generator lebih ketat daripada syarat Grid Code sehingga PLTP justru terputus duluan saat jaringan membutuhkannya.</p>

</details>

<details>
<summary><h3>D. Titik Transaksi Energi (Metering PPA), Kualitas Daya, dan Penalti Daya Reaktif</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 13 (Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP), membahas titik transaksi energi (metering ppa), kualitas daya, dan penalti daya reaktif pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguraikan sistem pengukuran energi listrik presisi tinggi antara pengembang IPP/anak usaha dan PT PLN. (Sumber: SPLN D3.004 / IEC 62053-22 (Class 0.2S Static Meters); Praktik Transaksi IPP-PLN.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penempatan meter transaksi utama dan pembanding (Main & Check Energy Meter kelas akurasi 0,2S) beserta Current Transformer (CT) dan Potential Transformer (PT) terkalibrasi.</li><li>Konsep titik transaksi energi (delivery point): apakah di sisi tegangan tinggi trafo GSU di pembangkit atau di gardu induk PLN (yang memengaruhi siapa menanggung rugi saluran).</li><li>Pemantauan harmonisa (THD), flicker, dan faktor daya sesuai batas mutu daya jaringan.</li></ul>

<h4>Definisi & notasi</h4>
<p>kWh_neto: energi aktif terkirim di titik transaksi; kVARh: energi reaktif; CT/PT kelas 0,2S: kelas akurasi pengukuran transaksi.</p>

<h4>Rumus & prosedur</h4>
<p>Energi tertagih mengikuti pembacaan meter di titik serah terima: E_tagih = E_gen_bruto - E_parasit - Rugi_GSU (- Rugi_SUTT bila titik serah di gardu induk PLN).</p>

<h4>Contoh & latihan</h4>
<p>Sebuah PLTP IPP menghasilkan 55,0 MW di terminal generator dengan beban parasit 4,4 MW. Jika rugi trafo GSU 0,30 MW dan titik serah di sisi 150 kV gardu induk pembangkit, daya tertagih mencapai 55,0 - 4,4 - 0,30 = 50,30 MW. Apabila titik serah berada di gardu induk PLN dengan rugi saluran 0,40 MW, daya tertagih turun menjadi 49,90 MW. Latihan: hitung selisih pendapatan energi tahunan (CF 92%) akibat pergeseran titik serah tersebut pada asumsi tarif tertentu.</p>

<h4>Batas Cakupan</h4>
<p>Membahas arsitektur teknis metering dan kualitas daya; tidak membahas negosiasi hukum PPA.</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar verifikasi neraca daya neto pada Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Memakai CT/PT kelas proteksi (5P20) untuk meter transaksi kWh yang menyebabkan kesalahan ukur signifikan.</p>

</details>

<details>
<summary><h3>E. Operasi Islanding dan Pemulihan Sistem (Black-Start) pada Klaster PLTP Terisolasi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 13 (Sinkronisasi Jaringan Listrik, Kualitas Daya, dan Skema Koneksi PLN serta IPP), membahas operasi islanding dan pemulihan sistem (black-start) pada klaster pltp terisolasi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi skenario operasi pulau terpisah (islanding) di sistem kecil seperti Sulawesi Utara atau Nusa Tenggara Timur. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14; IEEE Std 1547 / Praktik Sistem Terisolasi.)</p>

<h4>Poin bahasan</h4>
<ul><li>Tantangan menjaga kestabilan frekuensi ketika satu unit PLTP menjadi penopang utama sistem kelistrikan pulau kecil (isolated grid) tanpa interkoneksi besar.</li><li>Mengapa PLTP standar bukan pembangkit black-start murni (memerlukan daya listrik awal ~3–5 MW untuk memutar CWP, pompa vakum LRVP, dan pompa pelumas sebelum turbin bisa diputar).</li><li>Peran genset diesel black-start di lokasi PLTP untuk menghidupkan unit secara mandiri saat jaringan lokal padam total.</li></ul>

<h4>Definisi & notasi</h4>
<p>P_blackstart (MW): kapasitas genset diesel darurat; P_start_aux (MW): beban bantu minimal saat start-up sebelum sinkronisasi.</p>

<h4>Rumus & prosedur</h4>
<p>Kapasitas genset black-start harus melampaui total beban bantu esensial (1 unit CWP, 1 jalur vakum, pompa oli, dan penerangan/DCS) ditambah lonjakan arus pengasutan motor terbesar.</p>

<h4>Contoh & latihan</h4>
<p>Untuk menghidupkan unit PLTP 55 MW dalam kondisi jaringan padam total, dibutuhkan 1 pompa CWP (0,95 MW), 1 pompa LRVP/pendingin (0,35 MW), dan bantu lainnya (0,40 MW), sehingga beban awal sekitar 1,70 MW. Dengan faktor lonjakan pengasutan motor CWP, disediakan dua genset diesel sinkron 2 x 1,5 MVA. Latihan: jelaskan mengapa unit backpressure lebih mudah melakukan black-start dibanding unit kondensasi.</p>

<h4>Batas Cakupan</h4>
<p>Membahas rekayasa sistem kelistrikan darurat dan islanding PLTP; tidak membahas operasi jaringan distribusi PLN.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi prosedur pemulihan pasca-gangguan pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengasumsikan PLTP otomatis dapat menyala sendiri setelah blackout regional tanpa menyiapkan genset diesel berkapasitas cukup untuk mengasut CWP.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif seluruh beban pemakaian sendiri (parasitic load) di PLTP, sensitivitasnya terhadap teknologi NCG dan iklim, serta strategi optimasi daya jual neto.</p>

<details>
<summary><h3>A. Pemetaan Komponen Beban Parasit pada Unit Dry Steam, Flash, dan ORC</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 14 (Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP), membahas pemetaan komponen beban parasit pada unit dry steam, flash, dan orc pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguraikan proporsi konsumsi daya internal masing-masing sub-sistem PLTP dari total daya bruto generator. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5, 8 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Struktur tipikal beban parasit PLTP kondensasi uap (5–9% dari daya bruto): Pompa Air Sirkulasi (CWP) ~35–45%, Kipas Menara Pendingin ~20–30%, Sistem Vakum LRVP ~10–25%, Pompa Kondensat & Reinjeksi ~10–15%, dan HVAC/DCS/Penerangan ~5%.</li><li>Perbandingan dengan beban parasit unit ORC berpendingin udara (ACC) yang dapat mencapai 12–20% dari daya bruto akibat gabungan daya pompa umpan organik dan kipas ACC.</li><li>Beban parasit sangat rendah (<2%) pada unit backpressure karena tidak memiliki kondensor, menara pendingin, maupun pompa vakum.</li></ul>

<h4>Definisi & notasi</h4>
<p>P_par_tot (MW): total beban parasit; f_par (%): rasio beban parasit terhadap daya bruto (P_par_tot / P_bruto * 100%).</p>

<h4>Rumus & prosedur</h4>
<p>Susun neraca daya neto: P_neto = P_bruto - (P_CWP + P_fan + P_NCG + P_kondensat + P_reinj + P_aux).</p>

<h4>Contoh & latihan</h4>
<p>Sebuah unit single-flash menghasilkan P_bruto = 60,0 MW. Konsumsi internal terdiri atas CWP = 1,85 MW, kipas menara pendingin = 1,10 MW, pompa vakum LRVP = 0,65 MW, serta pompa kondensat, reinjeksi, dan bantu = 0,80 MW. Total beban parasit P_par_tot = 1,85 + 1,10 + 0,65 + 0,80 = 4,40 MW (7,33% dari bruto), menyisakan daya neto P_neto = 60,0 - 4,40 = 55,60 MW. Latihan: hitung rasio beban parasit jika kadar NCG naik dua kali lipat sehingga daya LRVP naik ke 1,30 MW.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada audit beban listrik internal pembangkit; tidak membahas rugi saluran transmisi eksternal (Bab 13).</p>

<h4>Keterkaitan</h4>
<p>Mengintegrasikan keluaran daya motor dari Bab 7, 8, 9, dan 10 ke dalam satu neraca daya unit.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan angka asumsi rata-rata beban parasit 5% dari buku teks pembangkit batubara untuk PLTP berkadar NCG tinggi atau ORC berpendingin udara.</p>

</details>

<details>
<summary><h3>B. Sensitivitas Beban Parasit terhadap Kadar NCG dan Suhu Bola Basah</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 14 (Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP), membahas sensitivitas beban parasit terhadap kadar ncg dan suhu bola basah pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis perubahan neraca daya neto ketika kondisi lingkungan atau kimia sumur bergeser dari titik desain. (Sumber: Hensley, Cooling Tower Fundamentals, Ed. 2, SPX (2009); DiPippo (2016), Bab 5.)</p>

<h4>Poin bahasan</h4>
<ul><li>Kenaikan suhu bola basah pada musim kemarau memaksa kipas menara pendingin berputar pada beban penuh sekaligus menaikkan tekanan kondensor.</li><li>Lonjakan kadar NCG seiring perubahan sumur produksi yang memperberat beban daya LRVP atau memakan lebih banyak uap motif SJE.</li><li>Trade-off operasi: kapan menambah jumlah kipas menara pendingin yang menyala masih menghasilkan kenaikan daya turbin lebih besar daripada tambahan daya motor kipas.</li></ul>

<h4>Definisi & notasi</h4>
<p>Delta_P_turbin (kW): kenaikan daya turbin akibat turunnya tekanan kondensor; Delta_P_fan (kW): tambahan konsumsi listrik kipas.</p>

<h4>Rumus & prosedur</h4>
<p>Kriteria optimasi jumlah kipas/CWP aktif: tambah kecepatan kipas hanya jika dP_turbin / dP_fan > 1 (manfaat daya bruto melebihi penalti daya parasit).</p>

<h4>Contoh & latihan</h4>
<p>Pada malam hari yang sejuk (T_wb = 17 derajat C), mematikan atau menurunkan kecepatan VFD pada 2 dari 6 kipas menara pendingin menghemat daya kipas sebesar 340 kW, sementara tekanan kondensor hanya naik sedikit dan memangkas daya turbin sebesar 190 kW. Hasil bersihnya adalah kenaikan daya neto sebesar +150 kW! Latihan: tentukan kondisi di mana seluruh kipas wajib beroperasi pada putaran 100%.</p>

<h4>Batas Cakupan</h4>
<p>Membahas optimasi operasional beban parasit terhadap kondisi ambien dan NCG; tidak membahas desain awal menara (Bab 9).</p>

<h4>Keterkaitan</h4>
<p>Menjadi strategi operasi harian operator pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan seluruh pompa CWP dan kipas menara pada 100% putaran sepanjang malam dingin secara membuta sehingga memboroskan daya parasit.</p>

</details>

<details>
<summary><h3>C. Teknologi Penghematan Daya Bantu: VFD pada Kipas Menara, CWP, dan Pompa Reinjeksi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 14 (Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP), membahas teknologi penghematan daya bantu: vfd pada kipas menara, cwp, dan pompa reinjeksi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkuantifikasi penghematan energi pemakaian sendiri menggunakan penggerak frekuensi variabel (Variable Frequency Drive) berlandaskan hukum afinitas pompa/kipas. (Sumber: ASHRAE HVAC Systems and Equipment / Karassik et al., Pump Handbook.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penerapan Hukum Afinitas (Affinity Laws): daya poros kipas atau pompa tanpa head statis dominan sebanding dengan pangkat tiga rasio putaran.</li><li>Mengapa VFD sangat efektif pada kipas menara pendingin (head statis nol), namun memiliki batas bawah pada pompa reinjeksi yang melawan tekanan sumur atau elevasi statis tinggi.</li><li>Mitigasi harmonisa arus listrik dari VFD berdaya besar menggunakan filter harmonisa aktif atau penyearah 12/18-pulsa.</li></ul>

<h4>Definisi & notasi</h4>
<p>N_1, N_2 (rpm): putaran awal dan putaran diturunkan; P_1, P_2 (kW): daya motor; THD_I (%): Total Harmonic Distortion arus.</p>

<h4>Rumus & prosedur</h4>
<p>Hukum Afinitas (untuk beban murni friksi/aerodinamika seperti kipas): P_2 = P_1 * (N_2 / N_1)^3.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah motor kipas menara pendingin berdaya 180 kW pada putaran 100% diturunkan kecepatannya menjadi 80% menggunakan VFD saat beban kalor parsial atau malam hari. Daya terserap turun menjadi P_2 = 180 * (0,80)^3 = 180 * 0,512 = 92,16 kW—menghemat hampir setengah konsumsi daya kipas (48,8%). Latihan: jelaskan mengapa hukum pangkat tiga ini tidak berlaku langsung pada pompa reinjeksi dengan head statis 40 m.</p>

<h4>Batas Cakupan</h4>
<p>Membahas efisiensi motor bantu menggunakan VFD; tidak membahas desain switchgear utama (Bab 12).</p>

<h4>Keterkaitan</h4>
<p>Mendukung optimasi daya neto pada Subbab A dan B.</p>

<h4>Kesalahan umum</h4>
<p>Memasang VFD pada pompa bertekanan statis tinggi lalu menurunkan putaran terlalu rendah hingga aliran berhenti total (dead-heading).</p>

</details>

<details>
<summary><h3>D. Neraca Energi Menyeluruh, Efisiensi Termal Bruto/Neto, dan Efisiensi Eksergi PLTP</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 14 (Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP), membahas neraca energi menyeluruh, efisiensi termal bruto/neto, dan efisiensi eksergi pltp pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung efisiensi konversi energi pertama (termal) dan efisiensi hukum kedua (eksergi) sebagai tolok ukur performa termodinamika PLTP. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 10.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mengapa efisiensi termal PLTP (10–22%) tampak rendah secara angka dibanding PLTU, namun tidak bisa dibandingkan langsung karena sumber kalornya bertemperatur rendah dan gratis secara bahan bakar.</li><li>Keunggulan efisiensi pemanfaatan eksergi (utilization efficiency / second-law efficiency) yang mencapai 35–60% pada unit modern (misal double-flash atau flash-binary).</li><li>Pemetaan rugi eksergi terbesar di PLTP: proses flashing (throttling), beda suhu penukar kalor, dan buangan panas kondensor.</li></ul>

<h4>Definisi & notasi</h4>
<p>eta_th_neto (%): P_neto / Q_in_fluida; eta_ex (%): P_neto / E_x_masuk; e_0 (kJ/kg): eksergi spesifik fluida kepala sumur.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung efisiensi eksergi neto: eta_ex = (P_neto * 1.000) / (m_tot * [(h_0 - h_0_ref) - T_0_ref * (s_0 - s_0_ref)]).</p>

<h4>Contoh & latihan</h4>
<p>Sebuah lapangan mengalirkan total fluida 200 kg/s dengan eksergi spesifik kepala sumur e_0 = 520 kJ/kg (total laju eksergi masuk = 104,0 MW). Jika pembangkit menghasilkan daya neto P_neto = 48,0 MW, maka efisiensi eksergi pemanfaatannya adalah eta_ex = 48,0 / 104,0 * 100% = 46,15%. Latihan: identifikasi tiga komponen penyumbang destruksi eksergi terbesar pada siklus single-flash.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi kinerja termodinamika menyeluruh PLTP nyata; tidak mengulang penurunan rumus eksergi dasar (Buku 08).</p>

<h4>Keterkaitan</h4>
<p>Menjadi indikator pembanding teknologi antar-lapangan pada studi kasus Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membandingkan efisiensi termal PLTP 15% secara langsung terhadap PLTU 40% untuk menyimpulkan PLTP boros energi.</p>

</details>

<details>
<summary><h3>E. Faktor Kapasitas, Faktor Ketersediaan, dan Analisis Kehilangan Produksi (Lost Generation)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 14 (Beban Parasit (Parasitic Load), Neraca Daya Neto, dan Faktor Kapasitas PLTP), membahas faktor kapasitas, faktor ketersediaan, dan analisis kehilangan produksi (lost generation) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengkategorikan penyebab turunnya produksi listrik aktual PLTP sepanjang tahun dan menyusun target keandalan. (Sumber: IEEE Std 762 (Definitions for Use in Reporting Electric Generating Unit Reliability); DiPippo (2016), Bab 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Perbedaan Availability Factor (AF), Capacity Factor (CF), dan Forced Outage Rate (FOR) pada armada PLTP kelas dunia (CF tipikal 88–95%, FOR < 2%).</li><li>Klasifikasi kehilangan produksi: Planned Outage (overhaul), Unplanned/Forced Outage (trip), dan Derating (penurunan pasokan sumur, fouling kondensor, atau suhu bola basah tinggi).</li><li>Metode pelacakan akar masalah kehilangan MWh (Lost Generation Pareto) untuk memprioritaskan proyek perbaikan.</li></ul>

<h4>Definisi & notasi</h4>
<p>FOR (%): Forced Outage Rate; EFOR (%): Equivalent Forced Outage Rate; MWh_loss: energi tak terjual akibat derating/outage.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung FOR = T_forced_outage / (T_operasi + T_forced_outage) * 100% dan identifikasi kontributor MWh_loss terbesar setiap bulan.</p>

<h4>Contoh & latihan</h4>
<p>Unit 55 MW neto mengalami 15 hari overhaul terencana (360 jam), 36 jam trip tak terduga (FOR = 36 / (8.364 + 36) = 0,43%), dan derating rata-rata 1,8 MW selama 2.000 jam musim kemarau akibat penyumbatan fill menara. Kehilangan produksi berturut-turut: overhaul = 19.800 MWh, forced = 1.980 MWh, dan derating fill = 3.600 MWh. Pembersihan fill memberikan pengembalian tercepat di luar jadwal overhaul. Latihan: hitung CF tahunan unit tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Membahas metrik keandalan produksi tahunan; tidak membahas jadwal kerja overhaul rinci (Bab 17).</p>

<h4>Keterkaitan</h4>
<p>Menjadi dasar evaluasi performa armada PLTP Indonesia pada Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Hanya fokus mengejar gangguan trip singkat tanpa menyadari bahwa derating kronis 2 MW selama setahun menghilangkan energi setara 15 hari mati total.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur otomasi Distributed Control System (DCS), sistem SCADA lapangan uap, kalibrasi instrumentasi proses, serta Safety Instrumented System (SIS).</p>

<details>
<summary><h3>A. Arsitektur Distributed Control System (DCS) dan Jaringan SCADA Lapangan Uap</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 15 (Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP), membahas arsitektur distributed control system (dcs) dan jaringan scada lapangan uap pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang hierarki kendali terintegrasi antara ruang kendali utama (Central Control Room / CCR) dan klaster sumur jarak jauh. (Sumber: ISA-95 / IEC 62443 Industrial Communication Networks; Praktik Otomasi PLTP.)</p>

<h4>Poin bahasan</h4>
<ul><li>Struktur DCS pembangkit: Field I/O Marshalling, Controller Redundan (hot-standby), Server Historian, serta Operator Workstation di CCR.</li><li>Integrasi SCADA steamfield berbasis Remote Terminal Unit (RTU) / PLC di setiap pad sumur melalui jaringan serat optik cincin ganda (redundant fiber ring) atau radio nirkabel industri.</li><li>Protokol komunikasi industri standar di PLTP: Modbus TCP/RTU, OPC UA, HART, dan IEC 61850 untuk integrasi switchgear gardu induk.</li></ul>

<h4>Definisi & notasi</h4>
<p>RTU: Remote Terminal Unit; HMI: Human-Machine Interface; Scan_time (ms): siklus pembacaan loop kontrol (umumnya 50–250 ms untuk DCS, 5–20 ms untuk DEH).</p>

<h4>Rumus & prosedur</h4>
<p>Pisahkan secara fisik atau VLAN terenkripsi antara jaringan kendali proses (OT/DCS) dengan jaringan korporat (IT) menggunakan DMZ dan firewall industri.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah lapangan PLTP memiliki 5 klaster sumur berjarak 1–3 km dari CCR. Setiap pad dilengkapi RTU yang membaca tekanan kepala sumur, posisi katup motorik (MOV), dan level separator lokal, lalu mengirimkannya via kabel serat optik single-mode cincin ganda ke server SCADA di CCR dengan waktu tunda < 100 ms. Latihan: mengapa sinyal trip ESV turbin tidak boleh melewati jaringan SCADA nirkabel?</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur otomasi OT/DCS/SCADA PLTP; tidak membahas perangkat lunak bisnis ERP.</p>

<h4>Keterkaitan</h4>
<p>Menjadi tulang punggung pelaksanaan prosedur start-up dan trip otomatis pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menggabungkan jaringan server kantor korporat langsung dengan switch DCS turbin tanpa firewall industri sehingga rentan gangguan siber.</p>

</details>

<details>
<summary><h3>B. Instrumentasi Proses Kritis: Laju Alir Uap-Brine, Tekanan, Level, dan Suhu</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 15 (Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP), membahas instrumentasi proses kritis: laju alir uap-brine, tekanan, level, dan suhu pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memilih dan mengkalibrasi sensor lapangan yang tahan suhu tinggi, getaran aliran dua-fasa, serta endapan kerak. (Sumber: ISA-5.1 Instrumentation Symbols; DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pengukuran laju alir uap bersih menggunakan Orifice Plate / Venturi dengan pemancar beda tekanan (DP Transmitter) bersegel diafragma, dan aliran dua-fasa menggunakan metode Tracer Dilution (TFT) atau James lip-pressure.</li><li>Pengukuran level bejana separator/flasher menggunakan pemancar beda tekanan dengan kaki basah (wet-leg) dan radar gelombang terpandu (Guided Wave Radar / GWR).</li><li>Konversi sinyal analog standar 4–20 mA beserta diagnostik digital HART untuk memantau kesehatan sensor.</li></ul>

<h4>Definisi & notasi</h4>
<p>I_mA (mA): arus sinyal 4–20 mA; LRV, URV: Lower dan Upper Range Value; DP (kPa): beda tekanan.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung nilai terukur dari sinyal arus standar: X = LRV + ((I_mA - 4,0) / 16,0) * (URV - LRV).</p>

<h4>Contoh & latihan</h4>
<p>Pemancar beda tekanan separator memiliki rentang kalibrasi 0–250,0 kPa. Saat beroperasi, ruang kendali membaca sinyal arus 13,60 mA. Tekanan diferensial aktual adalah DP = ((13,60 - 4,0) / 16,0) * 250,0 = 150,0 kPa. Bila sinyal terbaca < 3,6 mA atau > 21,0 mA, DCS otomatis memicu alarm kegagalan kabel atau sensor (NAMUR NE43). Latihan: hitung arus mA yang terbaca jika beda tekanan turun ke 87,5 kPa.</p>

<h4>Batas Cakupan</h4>
<p>Membahas prinsip dan kalibrasi sensor lapangan permukaan; tidak membahas alat logging lubang sumur.</p>

<h4>Keterkaitan</h4>
<p>Menyediakan sinyal masukan bagi logika kendali separator (Bab 3) dan beban parasit (Bab 14).</p>

<h4>Kesalahan umum</h4>
<p>Memasang impulse tube pemancar tekanan tanpa pot kondensat atau isolasi katup blok sehingga tabung tersumbat kerak silika dalam hitungan minggu.</p>

</details>

<details>
<summary><h3>C. Safety Instrumented System (SIS), Voting Logic (2oo3), dan Batas SIL</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 15 (Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP), membahas safety instrumented system (sis), voting logic (2oo3), dan batas sil pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merancang sistem keselamatan independen (Emergency Shutdown / ESD) yang bekerja terpisah dari pengendali proses normal DCS. (Sumber: IEC 61511 Functional Safety - Safety Instrumented Systems for the Process Industry Sector.)</p>

<h4>Poin bahasan</h4>
<ul><li>Prinsip pemisahan total (independence) antara Basic Process Control System (BPCS/DCS) dan Safety Instrumented System (SIS) sesuai IEC 61511.</li><li>Penerapan logika pemungutan suara 2-out-of-3 (2oo3) pada sensor kritis (tekanan kondensor tinggi, level separator tinggi-tinggi, kecepatan turbin lebih) untuk menyeimbangkan keamanan dan keandalan anti-spurious trip.</li><li>Penentuan Safety Integrity Level (SIL 1–3) untuk rangkaian proteksi bejana tekan, turbin, dan deteksi kebocoran pentana pada unit ORC.</li></ul>

<h4>Definisi & notasi</h4>
<p>SIL: Safety Integrity Level; PFDavg: Probability of Failure on Demand average; 2oo3: voting 2 dari 3 pemancar aktif.</p>

<h4>Rumus & prosedur</h4>
<p>Pada voting 2oo3, satu sensor yang rusak (palsu) hanya membunyikan alarm diagnostik tanpa mematikan pembangkit, sementara dua sensor melampaui batas langsung memicu trip aman.</p>

<h4>Contoh & latihan</h4>
<p>Separator utama dilengkapi 3 pemancar level independen dalam konfigurasi 2oo3 yang terhubung ke SIS berperingkat SIL-2. Jika salah satu pemancar tersumbat kerak dan membaca level 95% palsu, unit tetap beroperasi normal sambil memicu alarm deviasi; jika 2 dari 3 pemancar benar-benar membaca > 85%, SIS langsung menutup katup uap dan membuka katup buang darurat. Latihan: bandingkan ketersediaan (availability) logika 1oo2 dengan 2oo3.</p>

<h4>Batas Cakupan</h4>
<p>Membahas desain sistem keselamatan terinstrumentasi (SIS); tidak membahas skema proteksi relai listrik (Bab 12).</p>

<h4>Keterkaitan</h4>
<p>Menjadi pengawal eksekusi sekuens trip darurat pada Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan satu sensor yang sama untuk mengontrol katup LCV di DCS sekaligus sebagai pemicu trip SIS tanpa redundansi.</p>

</details>

<details>
<summary><h3>D. Sistem Deteksi Gas Beracun (H2S) dan Kebakaran Khusus Area PLTP</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 15 (Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP), membahas sistem deteksi gas beracun (h2s) dan kebakaran khusus area pltp pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menempatkan jaringan sensor gas H2S, detektor hidrokarbon ORC, dan pemadam otomatis pada titik-titik rawan kebocoran. (Sumber: IEC 60079-29-1 (Gas Detectors); NIOSH / ACGIH H2S Safety Guidelines.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemasangan detektor H2S elektrokimia atau semikonduktor di area rendah (sumuran hotwell kondensor, ruang pompa kondensat, terowongan kabel, dan di bawah menara pendingin) karena H2S lebih berat dari udara.</li><li>Penetapan dua tingkat alarm: Low Alarm (10 ppm) untuk peringatan evakuasi dan High-High Alarm (20–50 ppm) untuk pengaktifan sirine darurat serta ventilasi paksa.</li><li>Detektor gas mudah terbakar (LEL infrared) dan sistem semprot air deluge otomatis di sekitar tangki penyimpanan dan penukar kalor isopentana pada PLTP ORC.</li></ul>

<h4>Definisi & notasi</h4>
<p>TWA (ppm): Time-Weighted Average; IDLH (ppm): Immediately Dangerous to Life or Health (100 ppm untuk H2S); LEL (%): Lower Explosive Limit.</p>

<h4>Rumus & prosedur</h4>
<p>Lakukan uji bump-test dan kalibrasi gas standar pada seluruh detektor tetap setiap 30–90 hari karena racun kimia dapat menurunkan sensitivitas sel elektrokimia.</p>

<h4>Contoh & latihan</h4>
<p>Di dalam ruang pompa bawah tanah kondensor yang berventilasi buruk, kebocoran kecil segel pompa memicu kenaikan H2S dari 0 ke 12 ppm dalam 4 menit. Detektor lantai bawah menyalakan lampu strobo amber dan kipas exhaust darurat 100% secara otomatis sebelum kadar mencapai ambang bahaya 50 ppm. Latihan: mengapa detektor H2S wajib dipasang pada ketinggian 30–50 cm di atas lantai, bukan di langit-langit?</p>

<h4>Batas Cakupan</h4>
<p>Membahas sistem instrumentasi deteksi bahaya gas dan kebakaran di area pabrik; tidak membahas prosedur K3 tanggap darurat medis.</p>

<h4>Keterkaitan</h4>
<p>Berhubungan dengan penanganan gas NCG pada Bab 8 dan keselamatan fluida kerja ORC pada Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Memasang detektor H2S terlalu tinggi di plafon gedung turbin sehingga akumulasi gas di lantai kerja tidak terdeteksi tepat waktu.</p>

</details>

<details>
<summary><h3>E. Manajemen Alarm, Historian Data, dan Pemeliharaan Prediktif Berbasis Kondisi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 15 (Sistem Instrumentasi, SCADA, DCS, dan Otomasi Keselamatan PLTP), membahas manajemen alarm, historian data, dan pemeliharaan prediktif berbasis kondisi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengurangi kebanjiran alarm (alarm flooding) di ruang kendali dan memanfaatkan data historis untuk mendeteksi degradasi peralatan lebih dini. (Sumber: ANSI/ISA-18.2 Management of Alarm Systems for the Process Industries; EEMUA Publication 191.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penerapan standar ISA-18.2 / EEMUA 191 untuk rasionalisasi alarm: menjaga laju alarm normal di bawah 1–2 alarm per 10 menit per operator.</li><li>Penggunaan PI/Historian beresolusi 1 detik untuk merekonstruksi urutan kejadian (Sequence of Events / SOE) beresolusi milidetik saat terjadi trip.</li><li>Pemantauan tren jangka panjang (beda tekan strainer, TTD kondensor, approach menara pendingin, dan spektrum getaran bantalan) untuk Condition-Based Maintenance (CBM).</li></ul>

<h4>Definisi & notasi</h4>
<p>SOE (ms): Sequence of Events Recorder; TTD (derajat C): Terminal Temperature Difference kondensor; CBM: Condition-Based Maintenance.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan tren deviasi aktual terhadap garis dasar bersih (baseline pasca-overhaul) setiap minggu untuk menjadwalkan pembersihan tanpa menunggu gangguan.</p>

<h4>Contoh & latihan</h4>
<p>Rekaman Historian menunjukkan TTD kondensor permukaan merangkak naik dari 3,0 K menjadi 6,5 K selama 5 bulan sementara aliran air pendingin tetap sama, sedangkan kadar NCG stabil. Tren ini memastikan terjadinya fouling biologis/kerak di sisi dalam tabung kondensor sehingga pembersihan bola karet (online tube cleaning) atau pembersihan saat jadwal pemeliharaan singkat dapat segera disiapkan. Latihan: identifikasi parameter historian untuk membedakan fouling tabung kondensor dari kegagalan ejektor NCG.</p>

<h4>Batas Cakupan</h4>
<p>Membahas manajemen alarm dan analitik data operasi PLTP; tidak membahas perangkat lunak akuntansi aset.</p>

<h4>Keterkaitan</h4>
<p>Menjadi alat bantu utama perencanaan jadwal overhaul pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan ratusan alarm gangguan minor menyala terus-menerus (standing alarms) di layar CCR sehingga operator melewatkan alarm trip kritis yang sesungguhnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur standar operasional (SOP) menjalankan PLTP dari kondisi dingin hingga sinkron penuh, pengelolaan beban parsial, respons terhadap gangguan trip, serta penghentian aman.</p>

<details>
<summary><h3>A. Persiapan Pra-Start, Purging, dan Pemanasan Bertahap (Warm-Up) Jalur Uap</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 16 (Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown), membahas persiapan pra-start, purging, dan pemanasan bertahap (warm-up) jalur uap pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjalankan urutan persiapan mekanis dan termal sebelum memasukkan uap ke dalam turbin agar tidak terjadi kejutan termal atau water hammer. (Sumber: Praktik Operasi Standar Turbin Uap Panas Bumi; DiPippo (2016), Bab 5 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan prasyarat (permissive checklist): sistem oli pelumas dan turning gear beroperasi (2–5 rpm untuk meluruskan poros), air pendingin CWP mengalir, dan seluruh drainase jalur uap terbuka.</li><li>Pembukaan katup warm-up bypass kecil untuk memanaskan pipa induk uap secara perlahan (gradien suhu < 2–3 derajat C/menit) sambil membuang seluruh kondensat melalui steam trap dan drain valve.</li><li>Menyalakan sistem gland steam seal dan menarik vakum kondensor menggunakan SJE/LRVP hingga mencapai tekanan vakum izin start (umumnya < 0,25 bar abs).</li></ul>

<h4>Definisi & notasi</h4>
<p>dT/dt_max (derajat C/menit): batas laju pemanasan logam casing turbin; p_vac_start (bar abs): tekanan vakum minimum sebelum rolling turbin.</p>

<h4>Rumus & prosedur</h4>
<p>Jangan pernah membuka katup masuk turbin sebelum seluruh kondensat di hulu ESV bersih dan suhu casing serta header seimbang di atas titik jenuh setempat.</p>

<h4>Contoh & latihan</h4>
<p>Pipa uap sepanjang 300 m dipanaskan dari 25 derajat C ke 175 derajat C dengan batas laju pemanasan maksimum 2,5 derajat C/menit. Waktu warm-up minimal yang diperlukan sebelum katup utama dibuka penuh adalah (175 - 25) / 2,5 = 60,0 menit. Latihan: jelaskan mengapa turning gear wajib berputar saat gland steam pertama kali dimasukkan ke segel labirin.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada prosedur persiapan dan warm-up start-up PLTP; tidak membahas komisioning awal konstruksi proyek.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan peralatan drainase Bab 2–3 dan sistem pelumasan Bab 4.</p>

<h4>Kesalahan umum</h4>
<p>Mempercepat proses warm-up pada start-up dingin sehingga terjadi pelengkungan rotor (thermal bow) dan gesekan sudu pada selubung.</p>

</details>

<details>
<summary><h3>B. Rolling Turbin, Heat Soaking, Sinkronisasi, dan Pembebanan Bertahap (Ramping)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 16 (Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown), membahas rolling turbin, heat soaking, sinkronisasi, dan pembebanan bertahap (ramping) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengendalikan akselerasi putaran turbin menuju 3.000 rpm, sinkronisasi, hingga pembebanan penuh sesuai kurva batas stres termal rotor. (Sumber: ASME TDP-1; Siemens / Mitsubishi / Fuji Geothermal Turbine Operation Manuals.)</p>

<h4>Poin bahasan</h4>
<ul><li>Rolling awal dari 0 ke putaran tahan menengah (heat soak speed ~600–1.000 rpm) untuk menyamakan suhu rotor-casing dan memeriksa getaran bantalan.</li><li>Percepatan cepat melewati zona kecepatan kritis (critical speed band, misal 1.400–1.900 rpm) agar amplitudo resonansi tidak sempat membesar.</li><li>Penutupan pemutus tenaga saat sinkronisasi (langsung memuat 5–10% beban awal) diikuti penaikan beban (ramp rate 1–2 MW/menit) menuju beban penuh.</li></ul>

<h4>Definisi & notasi</h4>
<p>N_crit (rpm): kecepatan kritis lentur rotor; Ramp_rate (MW/menit): laju kenaikan beban aktif setelah sinkron.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung waktu pencapaian beban penuh: t_ramp = (P_target - P_awal) / Ramp_rate.</p>

<h4>Contoh & latihan</h4>
<p>Setelah sinkronisasi pada beban awal P_awal = 5,0 MW, unit 55,0 MW dinaikkan bebannya dengan laju aman Ramp_rate = 1,50 MW/menit (sekitar 2,7% rating per menit). Waktu yang diperlukan untuk mencapai beban penuh 55,0 MW adalah t_ramp = (55,0 - 5,0) / 1,50 = 33,33 menit. Latihan: hitung tambahan waktu total bila turbin harus ditahan 20 menit pada tahap heat soak 800 rpm sebelum melintasi kecepatan kritis.</p>

<h4>Batas Cakupan</h4>
<p>Membahas sekuens rolling hingga beban penuh; tidak membahas syarat sinkronisasi listrik terperinci (Bab 13).</p>

<h4>Keterkaitan</h4>
<p>Berkoordinasi dengan kurva stres termal dari DEH pada Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Menahan putaran turbin terlalu lama tepat di dalam rentang kecepatan kritis rotor sehingga memicu getaran tinggi dan trip prematur.</p>

</details>

<details>
<summary><h3>C. Operasi Beban Parsial (Load Following) dan Koordinasi Lapangan Uap</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 16 (Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown), membahas operasi beban parsial (load following) dan koordinasi lapangan uap pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengelola operasi pembangkit saat dispatcher PLN meminta penurunan beban sementara atau saat salah satu sumur harus diisolasi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14.)</p>

<h4>Poin bahasan</h4>
<ul><li>Mengapa PLTP lebih disukai beroperasi penuh (baseload), namun tetap harus mampu menurunkan beban hingga 60–70% apabila sistem transmisi mengalami kelebihan pasokan (misal saat liburan panjang).</li><li>Perbandingan dua cara menurunkan beban: mencekik katup GCV di turbin (meningkatkan rugi throttling namun menjaga sumur siap naik cepat) versus menutup sebagian sumur atau membuang sementara ke rock muffler (untuk pengurangan jangka panjang).</li><li>Batasan minimum aliran uap turbin untuk mencegah pemanasan angin (windage heating) pada sudu tingkat akhir.</li></ul>

<h4>Definisi & notasi</h4>
<p>P_min_turbin (%): beban minimum aman kontinu (umumnya 30–40% rating); Delta_p_throttle (bar): rugi tekanan akibat pencekikan GCV.</p>

<h4>Rumus & prosedur</h4>
<p>Bila penurunan beban diminta lebih dari 6–12 jam, koordinasikan dengan tim steamfield untuk menutup bertahap sumur bertekanan terendah atau ber-NCG tertinggi alih-alih membuang uap ke rock muffler.</p>

<h4>Contoh & latihan</h4>
<p>PLN meminta penurunan beban unit 55 MW menjadi 40 MW selama 48 jam pada akhir pekan. Alih-alih membuang ~27 kg/s uap ke rock muffler secara sia-sia, operator steamfield menutup 2 sumur bertahap sehingga tekanan header tetap 8,5 bar abs dengan laju uap tepat 73 kg/s, menghemat cadangan entalpi reservoir sekaligus menekan kebisingan dan emisi H2S. Latihan: sebutkan risiko jika turbin dipaksa beroperasi pada beban 10% secara terus-menerus.</p>

<h4>Batas Cakupan</h4>
<p>Membahas operasi beban parsial harian; tidak membahas perjanjian kompensasi take-or-pay PPA.</p>

<h4>Keterkaitan</h4>
<p>Memanfaatkan katup bypass Bab 6 dan optimasi daya bantu VFD Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Membuang uap ke rock muffler berhari-hari saat pembatasan beban PLN padahal sumur produksi dapat diturunkan bertahap dengan aman.</p>

</details>

<details>
<summary><h3>D. Penanganan Gangguan Trip Mendadak (Forced Outage) dan Coast-Down Aman</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 16 (Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown), membahas penanganan gangguan trip mendadak (forced outage) dan coast-down aman pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Melaksanakan prosedur respons cepat saat terjadi trip turbin, trip generator, atau hilangnya suplai air pendingin. (Sumber: IEEE Std C37.102; Praktik Keselamatan Operasi PLTP.)</p>

<h4>Poin bahasan</h4>
<ul><li>Urutan kejadian otomatis saat trip (0–5 detik): ESV menutup penuh (< 0,25 s), katup bypass steamfield membuka ke rock muffler, dan pemutus tenaga generator terbuka setelah relai reverse power atau trip elektrikal terkonfirmasi.</li><li>Pemantauan kurva pelambatan putaran (coast-down curve): memastikan pompa oli darurat bekerja, vakum diturunkan perlahan (atau dipecah dengan vacuum breaker bila ada getaran berat), dan turning gear otomatis masuk saat putaran mendekati 0 rpm.</li><li>Pelacakan akar penyebab (First-Out Alarm / SOE) sebelum melakukan percobaan reset dan restart.</li></ul>

<h4>Definisi & notasi</h4>
<p>t_coastdown (menit): waktu rotor melambat dari 3.000 rpm ke 0 rpm (umumnya 20–35 menit tanpa pemecahan vakum, atau 10–15 menit bila vacuum breaker dibuka).</p>

<h4>Rumus & prosedur</h4>
<p>Dilarang keras melakukan reset trip dan restart sebelum First-Out Alarm terbaca dan penyebab fisik gangguan (misalnya kebocoran uap, gangguan oli, atau trip proteksi listrik) dinyatakan aman.</p>

<h4>Contoh & latihan</h4>
<p>Saat unit 55 MW mengalami trip akibat gangguan getaran bantalan #2 (135 mikrometer pp), operator langsung membuka katup pemecah vakum (vacuum breaker) sehingga hambatan angin di kondensor mempercepat coast-down dari 28 menit menjadi 13 menit, mencegah kerusakan lebih lanjut saat rotor melintasi kecepatan kritis turun. Latihan: mengapa pompa oli DC wajib menyala selama seluruh durasi coast-down?</p>

<h4>Batas Cakupan</h4>
<p>Membahas respons operasional saat trip unit; tidak membahas investigasi kegagalan metalurgi jangka panjang.</p>

<h4>Keterkaitan</h4>
<p>Menguji kesiapan sistem DC/UPS Bab 12 dan SIS Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Langsung menekan tombol restart (hot restart) setelah trip tanpa memeriksa apakah trip dipicu oleh gangguan listrik internal generator atau masalah mekanis.</p>

</details>

<details>
<summary><h3>E. Prosedur Planned Shutdown dan Pengawetan (Lay-Up) Selama Pemeliharaan</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 16 (Operasi Harian PLTP: Start-Up, Load Following, Trip, dan Shutdown), membahas prosedur planned shutdown dan pengawetan (lay-up) selama pemeliharaan pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjalankan penghentian terencana dan melindungi peralatan logam turbin-kondensor dari korosi saat unit berhenti beroperasi. (Sumber: ASME TDP-1; Praktik Lay-Up dan LOTO Pembangkit Listrik.)</p>

<h4>Poin bahasan</h4>
<ul><li>Penurunan beban terkendali hingga beban minimum, pelepasan sinkronisasi, penutupan ESV, dan pendinginan alami di atas turning gear hingga suhu logam casing < 100–120 derajat C.</li><li>Pengeringan total sisi uap dan kondensor menggunakan udara kering hangat (dehumidified air lay-up) untuk mencegah kondensasi asam H2S/CO2 yang memicu korosi sumuran (pitting) saat mesin diam.</li><li>Isolasi Lock-Out Tag-Out (LOTO) energi mekanis, hidrolik, uap bertekanan, dan listrik sebelum tim pemeliharaan membuka penutup bejana atau turbin.</li></ul>

<h4>Definisi & notasi</h4>
<p>RH_layup (%): kelembaban relatif udara pengawet di dalam selubung turbin selama berhenti (dijaga < 40%); LOTO: Lock-Out Tag-Out.</p>

<h4>Rumus & prosedur</h4>
<p>Segera alirkan udara kering (RH < 40%) ke dalam selubung turbin dan kondensor setelah unit dingin dan dikeringkan bila unit berhenti lebih dari 48–72 jam.</p>

<h4>Contoh & latihan</h4>
<p>Selama penghentian terencana 21 hari untuk overhaul, pengembunan uap sisa bercampur residu H2S di lingkungan tropis lembab (RH 85%) dapat memicu korosi pitting parah pada poros rotor baja dalam 1 minggu. Dengan meniupkan udara ber-dehumidifier hingga RH < 35%, permukaan logam tetap kering dan bebas karat sepanjang overhaul. Latihan: sebutkan empat titik isolasi LOTO wajib sebelum membuka manhole separator.</p>

<h4>Batas Cakupan</h4>
<p>Membahas prosedur penghentian terencana dan pengawetan mesin; tidak membahas tahapan pekerjaan bongkar-pasang overhaul (Bab 17).</p>

<h4>Keterkaitan</h4>
<p>Menjadi gerbang pembuka yang aman bagi pekerjaan pemeliharaan pada Bab 17.</p>

<h4>Kesalahan umum</h4>
<p>Mematikan turning gear terlalu cepat saat suhu casing masih > 180 derajat C sehingga poros rotor melengkung permanen akibat gradien konveksi panas ke atas.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas strategi pemeliharaan preventif, inspeksi besar (major overhaul) turbin panas bumi, abasi gas H2S, serta pengelolaan reinjeksi kondensat berlebih.</p>

<details>
<summary><h3>A. Strategi Pemeliharaan Preventif, Minor Inspection, dan Major Overhaul Turbin</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 17 (Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional), membahas strategi pemeliharaan preventif, minor inspection, dan major overhaul turbin pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Merencanakan siklus pemeliharaan tahunan dan 4–5 tahunan untuk menjaga keandalan pembangkit di atas 92%. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 14; Praktik Overhaul Turbin Uap.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pembagian cakupan: Annual Maintenance (7–14 hari: pembersihan kondensor, kalibrasi instrumen, inspeksi katup ESV/GCV, pembersihan fill menara pendingin) vs Major Overhaul (21–35 hari setiap 4–5 tahun: pembukaan casing atas turbin dan pengangkatan rotor).</li><li>Teknik pembersihan kerak silika/sulfida pada sudu dan diafragma turbin menggunakan dry-ice blasting atau aluminum oxide grit blasting terkontrol.</li><li>Uji Non-Destructive Testing (NDT): Magnetic Particle Inspection (MPI), Dye Penetrant (PT), dan Ultrasonic Testing (UT) pada akar sudu (blade root) dan poros rotor.</li></ul>

<h4>Definisi & notasi</h4>
<p>Availability (%): tingkat ketersediaan tahunan; T_overhaul (hari): durasi henti pemeliharaan; MTBF (jam): Mean Time Between Failures.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung ketersediaan tahunan akibat pemeliharaan: Availability = ((365 - T_overhaul_hari) / 365) * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Sebuah unit PLTP menjalani major overhaul selama 21 hari dalam setahun tanpa gangguan paksa lain. Tingkat ketersediaan waktunya adalah Availability = ((365 - 21) / 365) * 100% = 94,25%. Jika pembersihan kerak pada sudu tingkat 1–3 mengembalikan daya unit yang sempat turun 2,5 MW, pemulihan produksi pada 344 hari sisanya mencapai 2,5 * 344 * 24 = 20.640 MWh—jauh melampaui kehilangan produksi selama 21 hari overhaul jika dipicu efisiensi jangka panjang. Latihan: sebutkan mengapa grit blasting terlalu kasar berisiko merusak profil aerodinamika sudu.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada perencanaan dan eksekusi pemeliharaan peralatan PLTP; tidak membahas manajemen suku cadang gudang secara akuntansi.</p>

<h4>Keterkaitan</h4>
<p>Memanfaatkan data pemantauan kondisi Bab 15 dan prosedur LOTO Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menunda pembukaan casing melampaui 6–7 tahun pada lapangan berkerak hingga baut selubung macet dan erosi perisai Stellite menembus logam dasar sudu.</p>

</details>

<details>
<summary><h3>B. Pembersihan Kondensor, Menara Pendingin, dan Bejana Separator Saat Turnaround</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 17 (Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional), membahas pembersihan kondensor, menara pendingin, dan bejana separator saat turnaround pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengelola pembersihan kerak, lumpur sulfur, dan biofouling pada aset perpindahan kalor serta bejana tekan. (Sumber: API 510 Pressure Vessel Inspection Code; TEMA / Praktik Pemeliharaan Kondensor.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pembersihan tabung kondensor permukaan menggunakan hydro-jetting bertekanan tinggi atau penembakan sikat/proyektil (bullet cleaning) serta eddy-current testing (ECT) untuk mendeteksi penipisan dinding tabung.</li><li>Pembersihan endapan lumpur sulfur dan lumut di kolam air dingin menara pendingin (cold water basin) serta penggantian blok fill yang runtuh atau tersumbat.</li><li>Inspeksi ketebalan dinding (thickness gauging) dan sambungan las internal separator siklon serta demister.</li></ul>

<h4>Definisi & notasi</h4>
<p>WT_min (mm): ketebalan minimum diizinkan bejana tekan (minimum required wall thickness); ECT: Eddy-Current Testing.</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan ketebalan aktual hasil UT terhadap WT_min ASME Section VIII untuk menghitung sisa umur korosi (remaining corrosion life).</p>

<h4>Contoh & latihan</h4>
<p>Sebuah bejana separator memiliki ketebalan awal 18,0 mm dengan batas minimum izin tekan WT_min = 12,5 mm. Setelah 8 tahun operasi, pengukuran UT menunjukkan ketebalan terendah 16,2 mm (laju korosi (18,0 - 16,2) / 8 = 0,225 mm/tahun). Sisa umur korosi aman = (16,2 - 12,5) / 0,225 = 16,44 tahun lagi. Latihan: hitung ulang sisa umur jika laju korosi melonjak menjadi 0,45 mm/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Membahas inspeksi mekanis dan pembersihan aset stasioner; tidak membahas perbaikan reservoir.</p>

<h4>Keterkaitan</h4>
<p>Mengembalikan performa perpindahan kalor Bab 7 dan Bab 9 ke kondisi baseline.</p>

<h4>Kesalahan umum</h4>
<p>Memasuki ruang terbatas (confined space) separator atau hotwell kondensor tanpa uji gas H2S/O2 berlanjut dan izin masuk ruang terbatas.</p>

</details>

<details>
<summary><h3>C. Teknologi Abasi Gas H2S Operasional (Stretford, LO-CAT, dan Bio-Desulfurisasi)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 17 (Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional), membahas teknologi abasi gas h2s operasional (stretford, lo-cat, dan bio-desulfurisasi) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguraikan proses kimia dan biologis untuk menangkap gas H2S dari aliran buang sistem vakum sebelum dilepas ke atmosfer. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 11 & 14; Gupta & Roy (2007).)</p>

<h4>Poin bahasan</h4>
<ul><li>Kapan unit abasi H2S wajib dipasang: ketika laju emisi H2S melampaui baku mutu udara ambien atau berdekatan dengan permukiman/kawasan wisata.</li><li>Perbandingan proses redoks cair (Stretford berbasis vanadium dan LO-CAT berbasis besi terkelat) yang mengoksidasi H2S menjadi sulfur elemental padat (S8).</li><li>Teknologi alternatif seperti pembakaran termal (incineration + scrubbing) atau bio-desulfurisasi (bakteri Thiobacillus) serta reinjeksi NCG bertekanan (NCG reinjection).</li></ul>

<h4>Definisi & notasi</h4>
<p>eta_H2S (%): efisiensi penangkapan H2S (umumnya > 95–99%); m_S (kg/hari): produksi kue sulfur (sulfur cake) hasil reaksi.</p>

<h4>Rumus & prosedur</h4>
<p>Reaksi stoikiometri oksidasi parsial: H2S + 0,5 O2 -> S (padat) + H2O; setiap 34,08 kg H2S yang tertangkap menghasilkan 32,06 kg sulfur elemental.</p>

<h4>Contoh & latihan</h4>
<p>Jika aliran NCG membawa 0,035 kg/s H2S (= 3.024 kg/hari) dan unit abasi LO-CAT beroperasi dengan efisiensi 98%, massa H2S yang tertangkap adalah 2.963,5 kg/hari, menghasilkan kue sulfur murni sebesar 2.963,5 * (32,06 / 34,08) = 2.787,9 kg/hari (sekitar 2,79 ton/hari) dan emisi sisa hanya 60,5 kg/hari. Latihan: hitung konsumsi bahan kimia katalis atau oksigen teoretis per hari untuk reaksi tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada proses rekayasa unit abasi H2S di permukaan; tidak membahas hukum izin emisi AMDAL (Buku 11).</p>

<h4>Keterkaitan</h4>
<p>Mengolah gas buang dari sistem ekstraksi NCG Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengoperasikan kondensor kontak langsung pada lapangan berkadar H2S tinggi lalu kesulitan menangkap H2S karena sebagian besar sudah terlarut dan menguap menyebar di seluruh sel menara pendingin.</p>

</details>

<details>
<summary><h3>D. Neraca Reinjeksi Kondensat Berlebih dan Pengendalian Kualitas Air Limbah</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 17 (Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional), membahas neraca reinjeksi kondensat berlebih dan pengendalian kualitas air limbah pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengelola kelebihan air kondensat dan blowdown menara pendingin secara tertutup kembali ke dalam formasi bumi. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 5 & 11; Nuryadin et al. (WGC 2020).)</p>

<h4>Poin bahasan</h4>
<ul><li>Perhitungan surplus air kondensat pada unit kondensasi basah (umumnya 20–35% dari total aliran uap turbin tersisa setelah mengimbangi evaporasi menara pendingin).</li><li>Alasan mengapa kondensat berlebih diinjeksikan kembali ke sumur reinjeksi (menjaga tekanan reservoir dan mencegah pembuangan unsur renik seperti boron, arsen, atau amonia ke sungai).</li><li>Penggunaan saringan cartridge/pasir sebelum pompa reinjeksi kondensat agar lumpur biologis menara pendingin tidak menyumbat pori batuan sumur injeksi.</li></ul>

<h4>Definisi & notasi</h4>
<p>m_kond_tot (kg/s): total uap terkondensasi; E_evap (kg/s): evaporasi menara; m_reinj_kond (kg/s): laju kondensat menuju sumur reinjeksi.</p>

<h4>Rumus & prosedur</h4>
<p>Hitung surplus reinjeksi: m_reinj_kond = m_kond_tot - E_evap - D_drift; persentase reinjeksi = (m_reinj_kond / m_kond_tot) * 100%.</p>

<h4>Contoh & latihan</h4>
<p>Pada unit 55 MW dengan total aliran uap 110,0 kg/s, kondensat terkumpul mencapai 110,0 kg/s. Menara pendingin menguapkan E_evap = 74,0 kg/s (sekitar 67,3%). Sisa air sebesar m_reinj_kond = 110,0 - 74,0 = 36,0 kg/s (32,73% dari aliran uap) dipompa ke sumur reinjeksi kondensat setelah disaring hingga ukuran partikel < 10–25 mikrometer. Latihan: bagaimana perubahan musim hujan (suhu bola basah lebih rendah) memengaruhi rasio evaporasi vs reinjeksi?</p>

<h4>Batas Cakupan</h4>
<p>Membahas pengelolaan fisik kondensat dan blowdown permukaan; tidak membahas desain hidrogeologi sumur injeksi.</p>

<h4>Keterkaitan</h4>
<p>Menutup siklus neraca air dari kondensor Bab 7 dan menara pendingin Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Memompa langsung air blowdown menara pendingin yang penuh serpihan lumut dan sulfur ke sumur reinjeksi tanpa filtrasi mekanis.</p>

</details>

<details>
<summary><h3>E. Pemantauan Kebisingan, Stabilitas Lereng Area Pabrik, dan Keberlanjutan Aset</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 17 (Pemeliharaan Terjadwal, Overhaul Turbin, dan Manajemen Lingkungan Operasional), membahas pemantauan kebisingan, stabilitas lereng area pabrik, dan keberlanjutan aset pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjaga dampak fisik operasional PLTP di kawasan hutan/pegunungan agar aman bagi pekerja dan lingkungan sekitar. (Sumber: IFC / World Bank Environmental, Health, and Safety (EHS) Guidelines for Geothermal Power Generation.)</p>

<h4>Poin bahasan</h4>
<ul><li>Pemantauan kebisingan ambien di batas pagar (perhatian khusus pada cerobong kipas menara pendingin, rumah turbin, dan rock muffler saat bypass terbuka).</li><li>Pengelolaan drainase air hujan permukaan di pad pembangkit untuk mencegah erosi lereng vulkanik dan menjaga pemisahan jalur air hujan bersih dari saluran oil-water separator.</li><li>Perpanjangan umur aset pembangkit (life extension 25–30 tahun) melalui perbaikan pelapisan pipa, penggantian modul DCS tua, dan peremajaan rotor turbin.</li></ul>

<h4>Definisi & notasi</h4>
<p>SPL_pagar (dBA): tingkat tekanan suara di batas lokasi; OWS: Oil-Water Separator.</p>

<h4>Rumus & prosedur</h4>
<p>Pastikan seluruh saluran drainase di area trafo utama dan tangki oli pelumas melewati Oil-Water Separator dengan kapasitas tampung minyak minimal 110% volume tangki terbesar (bund wall).</p>

<h4>Contoh & latihan</h4>
<p>Area trafo GSU berisi 32.000 L minyak isolasi dielektrik dilengkapi bak penampung darurat (oil containment pit) berkapasitas 36.000 L (> 112%) yang terhubung ke OWS, menjamin nol kontaminasi minyak ke sungai pegunungan bila terjadi kebocoran tangki trafo. Latihan: identifikasi tiga sumber kebisingan utama pada operasi tunak PLTP dan langkah peredamannya.</p>

<h4>Batas Cakupan</h4>
<p>Membahas pemeliharaan lingkungan fisik area pabrik; tidak membahas regulasi kehutanan dan tata ruang (Buku 11).</p>

<h4>Keterkaitan</h4>
<p>Menjaga keberlanjutan operasi jangka panjang untuk armada PLTP Indonesia pada Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengalirkan air hujan dari bund wall trafo langsung ke parit umum tanpa katup isolasi manual atau pemisah minyak.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menganalisis penerapan nyata seluruh teknologi PLTP pada armada pembangkit panas bumi utama di Indonesia beserta tantangan teknis spesifik masing-masing lapangan.</p>

<details>
<summary><h3>A. Lapangan Uap Kering (Dry Steam) Jawa Barat: Kamojang dan Darajat</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 18 (Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)), membahas lapangan uap kering (dry steam) jawa barat: kamojang dan darajat pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengevaluasi desain pembangkit dan catatan operasi historis pada dua lapangan uap kering tertua dan paling andal di Indonesia. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14 (Geothermal Power Plants of Indonesia); Nuryadin et al. (WGC 2020).)</p>

<h4>Poin bahasan</h4>
<ul><li>PLTP Kamojang (235 MW total: Unit 1–3 PLN/Indonesia Power 140 MW, Unit 4 60 MW, Unit 5 35 MW oleh PGE): sejarah PLTP komersial pertama Indonesia (1983), sistem kondensor kontak langsung/permukaan, kadar NCG ~1,7% (~85% CO2), dan kinerja faktor kapasitas >90%.</li><li>PLTP Darajat (270 MW total: Unit 1 55 MW, Unit 2 95 MW, Unit 3 120 MW oleh Star Energy): salah satu turbin dry steam unit tunggal terbesar di Asia Tenggara pada Unit 3 (120 MW), tantangan erosi/korosi uap kering dan manajemen tekanan reservoir.</li><li>Pelajaran rekayasa utama: mengapa turbin uap kering tetap membutuhkan scrubber efisien dan pemantauan NCG berkala.</li></ul>

<h4>Definisi & notasi</h4>
<p>Dry Steam Field: lapangan dominasi uap; NCG_Kamojang (~1,7% massa uap); P_Darajat_U3 (120 MW single-cylinder/double-flow).</p>

<h4>Rumus & prosedur</h4>
<p>Bandingkan kebutuhan uap spesifik unit dry steam (~6,8–7,4 kg/s per MW pada tekanan masuk 6–7 bar abs) dengan tekanan kondensor lokal di dataran tinggi Garut (~1.500 m mdpl).</p>

<h4>Contoh & latihan</h4>
<p>Pada total kapasitas terpasang 8 lapangan utama Indonesia (Salak 377 MW + Sarulla 330 MW + Darajat 270 MW + Kamojang 235 MW + Wayang Windu 227 MW + Ulubelu 220 MW + Sorik Marapi 200 MW + Lahendong 120,5 MW), jumlah kapasitas 8 klaster besar ini mencapai 1.979,5 MW. Kamojang (235 MW) dan Darajat (270 MW) sendiri menyumbang 505 MW murni dari teknologi dry steam. Latihan: hitung porsi persentase armada dry steam terhadap 1.979,5 MW tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Membahas spesifikasi teknis permukaan PLTP Kamojang dan Darajat; tidak membahas sejarah izin konsesi lahan.</p>

<h4>Keterkaitan</h4>
<p>Mengaplikasikan desain turbin single-admission Bab 4 dan sistem NCG Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap lapangan uap kering bebas dari kebutuhan scrubber dan pemantauan korosi klorida atau erosi partikel.</p>

</details>

<details>
<summary><h3>B. Lapangan Dominasi Air Kapasitas Besar di Jawa: Gunung Salak, Wayang Windu, Dieng, dan Patuha</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 18 (Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)), membahas lapangan dominasi air kapasitas besar di jawa: gunung salak, wayang windu, dieng, dan patuha pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membandingkan arsitektur single-flash, double-flash, serta tantangan scaling berat pada PLTP di Pulau Jawa. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14; RUPTL PT PLN (Persero).)</p>

<h4>Poin bahasan</h4>
<ul><li>PLTP Gunung Salak / Awibengkok (377 MW, Star Energy): 6 unit pembangkit (3x60 MW PLN + 3x65,6 MW IPP), lapangan dominasi air terbesar di Indonesia dengan pemanfaatan uap flash dan efisiensi operasi tinggi.</li><li>PLTP Wayang Windu (227 MW: Unit 1 110 MW dan Unit 2 117 MW, Star Energy): unik karena beroperasi pada zona transisi uap-air menggunakan turbin single-flash berkapasitas unit tunggal sangat besar (110–117 MW).</li><li>PLTP Dieng (60 MW, Geo Dipa Energi) & Patuha (55 MW): studi kasus tantangan berat pengendapan kerak silika dan logam sulfida (PbS/ZnS/FeS) di pipa brine serta modifikasi scrubber di Dieng.</li></ul>

<h4>Definisi & notasi</h4>
<p>Salak (377 MW); Wayang Windu (227 MW); Dieng (60 MW); Patuha (55 MW); Scaling_index: SSI > 1 pada brine Dieng.</p>

<h4>Rumus & prosedur</h4>
<p>Evaluasi pemilihan konfigurasi turbin unit tunggal >110 MW (Wayang Windu) yang menekan biaya spesifik per MW namun menuntut keandalan jalur uap dan gardu induk 150 kV ganda.</p>

<h4>Contoh & latihan</h4>
<p>Jika sebuah unit 110 MW di Wayang Windu beroperasi dengan faktor kapasitas 93%, produksi energinya mencapai 110 * 8.760 * 0,93 = 896.148 MWh/tahun—setara dua unit 55 MW namun dengan satu rangkaian menara pendingin dan sistem GSU terpusat. Sebaliknya, di Dieng, pengendalian suhu flasher dan pembersihan berkala kerak silika-sulfida menjadi kunci menjaga ketersediaan di atas 85–90%. Latihan: jelaskan trade-off antara membangun 1x110 MW vs 2x55 MW terhadap keandalan sistem Jawa-Bali.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada profil rekayasa pembangkit Jawa; tidak membahas detail proyeksi pengembangan unit baru di luar data terpasang.</p>

<h4>Keterkaitan</h4>
<p>Mengaplikasikan mitigasi silika/sulfida Bab 11 dan sinkronisasi jaringan 150 kV Bab 13.</p>

<h4>Kesalahan umum</h4>
<p>Menyamakan profil kimia brine netral Gunung Salak dengan brine bertemperatur tinggi kaya silika dan logam berat di Dieng.</p>

</details>

<details>
<summary><h3>C. Klaster PLTP Sumatra: Ulubelu, Sarulla (Hybrid Flash-ORC), Muara Laboh, dan Sorik Marapi</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 18 (Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)), membahas klaster pltp sumatra: ulubelu, sarulla (hybrid flash-orc), muara laboh, dan sorik marapi pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menganalisis inovasi teknologi kombinasi flash-binary ORC berskala besar yang mendominasi pengembangan panas bumi di Pulau Sumatra. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 9 & 14; RUPTL PT PLN (Persero).)</p>

<h4>Poin bahasan</h4>
<ul><li>PLTP Ulubelu, Lampung (220 MW: 4x55 MW, PGE & PLN): tulang punggung listrik Sumatra Bagian Selatan dengan skema single-flash terstandarisasi 55 MW.</li><li>PLTP Sarulla, Sumatra Utara (330 MW: 3x110 MW, SOL): salah satu PLTP hybrid Geothermal Combined Cycle Unit (GCCU) terbesar di dunia yang memadukan turbin uap flash dengan bottoming unit ORC Ormat untuk mengekstrak panas uap kondensat dan brine.</li><li>PLTP Muara Laboh (85 MW, Supreme Energy) & Sorik Marapi (200 MW bertahap, KS Orka): penerapan unit double-flash modern dan ekspansi modular ORC berpendingin air/udara untuk monetisasi bertahap.</li></ul>

<h4>Definisi & notasi</h4>
<p>GCCU: Geothermal Combined Cycle Unit (Flash + ORC); Sarulla (3x110 MW = 330 MW); Ulubelu (4x55 MW = 220 MW).</p>

<h4>Rumus & prosedur</h4>
<p>Pada skema GCCU Sarulla, uap tekanan tinggi menggerakkan turbin backpressure uap, lalu panas laten uap buang serta panas sensibel brine dimanfaatkan oleh unit ORC tertutup sehingga menaikkan pemanfaatan eksergi dan menghilangkan masalah emisi NCG bebas.</p>

<h4>Contoh & latihan</h4>
<p>Di Sarulla, setiap blok 110 MW menggabungkan turbin uap dan beberapa unit bottoming ORC secara terintegrasi, mengekstrak energi hingga suhu brine mendekati batas aman silika sebelum reinjeksi penuh 100% tanpa menara pendingin berlebih. Sementara di Ulubelu, standardisasi 4 unit identik x 55 MW mempermudah penyediaan suku cadang rotor dan pompa antar-unit. Latihan: sebutkan dua keuntungan teknis standardisasi blok 55 MW dibanding desain unit berbeda-beda.</p>

<h4>Batas Cakupan</h4>
<p>Membahas konfigurasi teknis pembangkit Sumatra; tidak membahas struktur konsorsium pemegang saham.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan konsep turbin uap Bab 4, ORC Bab 10, dan efisiensi eksergi Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap semua lapangan di Sumatra hanya memakai siklus single-flash konvensional tanpa memanfaatkan bottoming ORC.</p>

</details>

<details>
<summary><h3>D. PLTP Kawasan Timur Indonesia: Lahendong dan Pembangkit Skala Kecil (Ulumbu, Sokoria, Mataloko)</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 18 (Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)), membahas pltp kawasan timur indonesia: lahendong dan pembangkit skala kecil (ulumbu, sokoria, mataloko) pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menelaah tantangan teknis pengoperasian PLTP pada sistem kelistrikan terisolasi (isolated/small grid) di Sulawesi Utara dan Nusa Tenggara Timur. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14; RUPTL PT PLN (Persero).)</p>

<h4>Poin bahasan</h4>
<ul><li>PLTP Lahendong, Sulawesi Utara (120,5 MW: 6x20 MW + 0,5 MW ORC): menjadi tulang punggung sistem Minahasa-Sulutgo; tantangan historis berupa fluida asam pH rendah di beberapa klaster sumur yang menuntut material paduan tahan korosi dan injeksi penetral.</li><li>PLTP Ulumbu (10 MW), Sokoria (5 MW), dan Mataloko (2,5 MW) di Flores, NTT: pembangkit skala kecil untuk melistriki jaringan pulau berdaya rendah, menekan biaya BBM pembangkit diesel PLN setempat.</li><li>Tantangan operasi pada jaringan kecil: fluktuasi frekuensi tajam saat beban berubah atau unit lain trip menuntut koordinasi governor droop dan sistem proteksi islanding yang tangguh.</li></ul>

<h4>Definisi & notasi</h4>
<p>Lahendong (120,5 MW); Ulumbu (10 MW); Sokoria (5 MW); Mataloko (2,5 MW); Isolated Grid: jaringan kelistrikan pulau kecil.</p>

<h4>Rumus & prosedur</h4>
<p>Pada jaringan kecil berkapasitas total < 100 MW, satu unit PLTP 20 MW menyumbang >20% pasokan sehingga trip mendadak unit tersebut dapat memicu pelepasan beban otomatis (Under-Frequency Load Shedding / UFLS) di PLN.</p>

<h4>Contoh & latihan</h4>
<p>Di sistem Flores yang dipasok PLTP Ulumbu (10 MW) bersama PLTD lokal, kehilangan 1 unit PLTP 2,5 MW secara mendadak saat beban malam 35 MW langsung memicu defisit daya 7,1%, sehingga PLTD dan skema UFLS harus merespons dalam hitungan detik agar sistem tidak padam total. Latihan: jelaskan mengapa unit ORC modular atau wellhead kecil sangat cocok untuk pulau terpencil di Indonesia Timur.</p>

<h4>Batas Cakupan</h4>
<p>Membahas aspek rekayasa pembangkit dan integrasi jaringan kecil di Indonesia Timur; tidak membahas proyeksi tarif listrik daerah.</p>

<h4>Keterkaitan</h4>
<p>Menerapkan teori islanding Bab 13 dan pengendalian korosi asam Bab 11.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan setelan governor dan relai frekuensi yang terlalu lambat atau tidak terkoordinasi dengan UFLS PLN pada jaringan pulau kecil.</p>

</details>

<details>
<summary><h3>E. Sintesis Pelajaran Rekayasa Armada PLTP Indonesia dan Jembatan ke Buku 11</h3></summary>

<p><em>Konteks bab:</em> Bagian dari Bab 18 (Studi Kasus PLTP PLN dan IPP di Indonesia (Kamojang, Salak, Darajat, Wayang Windu, Ulubelu, Sarulla, Lahendong, Dieng, Muara Laboh)), membahas sintesis pelajaran rekayasa armada pltp indonesia dan jembatan ke buku 11 pada sistem permukaan PLTP.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyimpulkan pelajaran teknis terbaik dari operasi PLTP di Indonesia serta mengarahkan kelanjutan studi ke aspek regulasi dan lingkungan pada Buku 11. (Sumber: DiPippo, Geothermal Power Plants, Ed. 4, Elsevier (2016), Bab 14; RUPTL PT PLN (Persero).)</p>

<h4>Poin bahasan</h4>
<ul><li>Lima kunci sukses rekayasa PLTP Indonesia: (1) pemurnian uap dan kontrol NCG sejak awal desain, (2) pemilihan sistem vakum hibrida pada NCG >1,5%, (3) proteksi H2S pada generator, switchgear, dan ruang pompa, (4) reinjeksi panas/tertutup mencegah scaling silika, dan (5) kepatuhan Grid Code serta standardisasi pemeliharaan.</li><li>Tren masa depan teknis permukaan PLTP Indonesia: penambahan bottoming ORC pada unit flash eksisting (brine heat recovery) serta pengembangan wellhead unit modular.</li><li>Jembatan ke Buku 11: seluruh rekayasa pembangkit permukaan ini beroperasi di bawah kerangka UU No. 21 Tahun 2014 tentang Panas Bumi, perizinan kehutanan/lingkungan (AMDAL), serta kebijakan transisi energi nasional.</li></ul>

<h4>Definisi & notasi</h4>
<p>Brine Heat Recovery: pemanfaatan panas sisa brine eksisting dengan ORC; Life Extension: perpanjangan umur aset >25 tahun.</p>

<h4>Rumus & prosedur</h4>
<p>Audit berkala terhadap neraca energi, SSI reinjeksi, dan beban parasit setiap unit menjadi dasar rekomendasi proyek retrofitting bottoming ORC tanpa perlu mengebor sumur produksi baru.</p>

<h4>Contoh & latihan</h4>
<p>Penambahan unit bottoming ORC berkapasitas 6–10 MW pada brine buangan bersuhu 160 derajat C di sebuah PLTP single-flash eksisting 55 MW mampu menambah kapasitas pembangkit 11–18% dengan jejak lingkungan tambahan yang minimal karena memanfaatkan sumur dan jalur reinjeksi yang sudah ada. Latihan: rangkum tiga prioritas audit teknis sebelum memutuskan pemasangan bottoming ORC di PLTP lama.</p>

<h4>Batas Cakupan</h4>
<p>Menutup kajian rekayasa permukaan PLTP Buku 10 dan membuka pintu ke Buku 11; tidak membahas pasal-pasal hukum UU 21/2014 secara rinci.</p>

<h4>Keterkaitan</h4>
<p>Mengikat seluruh Bab 1–18 sekaligus menjadi pengantar logis menuju Blueprint Buku 11.</p>

<h4>Kesalahan umum</h4>
<p>Memandang proyek retrofit bottoming ORC sebagai plug-and-play tanpa mengecek ulang batas kejenuhan silika (SSI) pada jalur pipa reinjeksi eksisting.</p>

</details>

</details>
