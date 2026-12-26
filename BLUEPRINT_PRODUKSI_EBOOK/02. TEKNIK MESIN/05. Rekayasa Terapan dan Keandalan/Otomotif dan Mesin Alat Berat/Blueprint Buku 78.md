<h1>Perawatan Armada Kendaraan: Dari Jadwal ke Ketersediaan</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Identitas &amp; Kedudukan Buku:</strong> Bidang 02. TEKNIK MESIN › 05. Rekayasa Terapan dan Keandalan › Otomotif dan Mesin Alat Berat › Buku 78. Buku ini berfokus pada manajemen perawatan armada kendaraan jalan raya (truk niaga, bus, dan kendaraan niaga ringan) dari perencanaan jadwal preventif berbasis kilometer/waktu, koordinasi <em>dispatch</em>, pemanfaatan telematika dasar, triase keselamatan, pengendalian biaya per kilometer (<em>cost/km</em>), hingga pencapaian ketersediaan operasional (<em>availability</em>).</p>

<p><strong>Batas Cakupan Seri:</strong> Buku ini secara khusus membahas armada kendaraan jalan raya. Materi mengenai <em>drivetrain</em>/kopling/transmisi mekanik berada di Buku 77; mesin dan pemeliharaan alat berat pekerjaan tanah berada di Buku 79 dan Buku 80; analisis <em>replacement</em> berbasis LCC teoretis mendalam berada di Buku 43; diagnostik DTC/OBD mendalam, pemrograman ECU, dan <em>remapping</em> berada di Buku 22 (Konversi Energi dan Termofluida); sedangkan perawatan prediktif laboratorium (getaran, termografi, tribologi) berada pada rumpun Perawatan Prediktif (Buku 32–41). Buku ini tidak membahas sistem GPS/telematika secara rekayasa perangkat keras maupun manajemen kontrak sewa kendaraan secara hukum.</p>

<h2>Daftar Pustaka Kunci</h2>
<ul>
  <li><strong>FMCSA (U.S. Department of Transportation).</strong> <em>49 CFR Part 396 — Inspection, Repair, and Maintenance</em> (§396.3, §396.7, §396.9, §396.11 DVIR, §396.17 Annual Inspection). Tersedia di: https://www.fmcsa.dot.gov/safety/passenger-safety/inspection-repair-and-maintenance-motor-carriers-passengers-part-396</li>
  <li><strong>Burnham, A., Gohlke, D., Rush, L., Stephens, T., Zhou, Y., Delucchi, M. A., Birky, A., Hunter, C., Lin, Z., Ou, S., Xie, F., Proctor, C., Wiryadinata, S., Liu, N., &amp; Boloor, M. (2021).</strong> <em>Comprehensive Total Cost of Ownership Quantification for Vehicles with Different Size Classes and Powertrains.</em> Argonne National Laboratory (ANL/ESD-21/4), U.S. Department of Energy. Tersedia di: https://publications.anl.gov/anlpubs/2021/05/167399.pdf</li>
  <li><strong>U.S. Department of Energy — Alternative Fuels Data Center (AFDC).</strong> <em>Vehicle Cost Calculator Assumptions and Methodology.</em> Tersedia di: https://afdc.energy.gov/calc/cost_calculator_methodology.html</li>
  <li><strong>ISO 55001:2014.</strong> <em>Asset management — Management systems — Requirements.</em> International Organization for Standardization.</li>
  <li><strong>EN 15341:2019 (NF EN 15341+A1:2022).</strong> <em>Maintenance — Maintenance Key Performance Indicators.</em> European Committee for Standardization (CEN).</li>
  <li><strong>SAE International (2017).</strong> <em>SAE J1455 — Recommended Environmental Practices for Electronic Equipment Design in Heavy-Duty Vehicle Applications.</em> Tersedia di: https://www.sae.org/standards/j1455-recommended-environmental-practices-electronic-equipment-design-heavy-duty-vehicle-applications</li>
  <li><strong>Republik Indonesia.</strong> <em>Undang-Undang Nomor 22 Tahun 2009 tentang Lalu Lintas dan Angkutan Jalan</em> (ketentuan uji berkala/KIR kendaraan bermotor wajib).</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur dan Kedudukan Manajemen Armada Kendaraan Jalan Raya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ruang lingkup perawatan armada kendaraan jalan raya, pemisahan tegas dari alat berat dan sistem kendaraan individual, serta alur nilai dari penjadwalan menuju ketersediaan operasi.</p>
  <details>
  <summary><h3>A. Peta ekosistem armada kendaraan jalan raya vs alat berat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan profil operasi, metrik jarak tempuh, dan struktur regulasi armada jalan raya dibandingkan alat berat tambang/konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan armada berdasarkan basis penggunaan (km vs jam mesin) dan memetakan regulasi inspeksi yang berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik armada angkutan barang (truk kelas sedang/berat), bus penumpang, dan kendaraan niaga ringan (LCV); perbedaan rezim PM berbasis kilometer vs <em>hour-meter</em>; kerangka regulasi FMCSA 49 CFR Part 396 untuk angkutan jalan raya komersial dan uji berkala (KIR) sesuai UU No. 22/2009.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendaraan bermotor komersial (CMV); <em>preventive maintenance</em> (PM) berbasis jarak $d$ (km) vs berbasis jam operasi $t_{\text{hm}}$ (jam); <em>gross vehicle weight rating</em> (GVWR, kg).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi: (1) identifikasi jenis layanan (jalan raya vs <em>off-highway</em>); (2) tentukan pemicu interval utama (km tempuh atau rasio idle tinggi); (3) cocokkan dengan kewajiban inspeksi berkala; (4) tetapkan batas pemisahan CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada distribusi berisi 40 truk boks dengan jarak rata-rata 90.000 km/tahun dan 8% jam idle memakai PM berbasis km (tiap 15.000 km = 6 kali/tahun). Jika truk beton (<em>mixer</em>) bekerja dengan 45% jam idle di proyek, pemicu wajib digeser ke <em>hour-meter</em>. Latihan: Hitung jumlah siklus PM/tahun untuk truk rute jarak jauh 144.000 km/tahun pada interval 18.000 km. Jawaban: $144.000 / 18.000 = 8$ siklus/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi mesin atau pemeliharaan alat berat pekerjaan tanah (milik Buku 79 dan Buku 80), serta tidak mengulas rincian kontrak sewa atau <em>leasing</em> armada.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi klasifikasi aset bagi Bab 2 (strategi PM) dan Bab 4 (dispatch).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jadwal perawatan truk jalan raya dengan alat berat tanpa memperhitungkan porsi jam idle yang mempercepat degradasi oli.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.7, §396.11, §396.17); UU No. 22/2009 tentang LLAJ; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>B. Siklus hidup nilai dari penjadwalan hingga ketersediaan operasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rantai kausal antara akurasi jadwal PM, kesiapan bengkel, dan ketersediaan armada siap jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan lima simpul rantai nilai perawatan armada dan mengukur titik kebocoran ketersediaan.</p>
  <h4>Poin bahasan</h4>
  <p>Lima simpul utama: perencanaan PM → penerbitan <em>work order</em> (WO) → eksekusi & suku cadang → inspeksi pelepasan (<em>release-to-service</em>) → pencatatan umpan balik <em>odometer</em> dan KPI <em>availability</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketersediaan operasional $A_o$ (%); <em>planned downtime</em> $T_p$ (jam); <em>unplanned downtime</em> $T_u$ (jam); <em>work order</em> (WO); <em>mean time to repair</em> (MTTR, jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rantai verifikasi ketersediaan: $A_o = \frac{T_{\text{req}} - (T_p + T_u)}{T_{\text{req}}} \times 100\%$, dengan $T_{\text{req}}$ adalah total jam wajib operasi armada. Identifikasi simpul penyumbang terbesar $T_u$ melalui stratifikasi log WO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah unit dijadwalkan beroperasi $T_{\text{req}} = 600$ jam/bulan, mengalami $T_p = 12$ jam PM dan $T_u = 18$ jam kerusakan mendadak. Ketersediaan operasional: $A_o = \frac{600 - 30}{600} \times 100\% = 95{,}0\%$. Latihan: Jika $T_u$ turun menjadi 6 jam tanpa mengubah $T_p$, berapa $A_o$ baru? Jawaban: $\frac{600 - 18}{600} \times 100\% = 97{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman perangkat lunak ERP/CMMS maupun desain alur bengkel otomotif berskala pabrik perakitan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Bab 13 (KPI ketersediaan) dan Bab 14 (perhitungan <em>downtime</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur <em>uptime</em> dari laporan pengemudi tanpa memasukkan waktu tunggu suku cadang dan waktu administrasi pelepasan unit.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.7, §396.11, §396.17); UU No. 22/2009 tentang LLAJ; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>C. Struktur organisasi armada: peran manajer, dispatcher, mekanik, dan pengemudi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan matriks tanggung jawab (RACI) antara fungsi operasi, pemeliharaan, dan kepatuhan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pembagian kewenangan yang mencegah pelepasan kendaraan cacat keselamatan ke jalan raya.</p>
  <h4>Poin bahasan</h4>
  <p>Peran <em>fleet manager</em>, <em>dispatcher</em>, <em>lead mechanic</em>, pengemudi (<em>pre-trip/post-trip inspection</em>), dan pengawas suku cadang; mekanisme <em>stop-work authority</em> untuk cacat rem, kemudi, dan ban kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RACI (<em>Responsible, Accountable, Consulted, Informed</em>); <em>Driver Vehicle Inspection Report</em> (DVIR) sesuai FMCSA 49 CFR §396.11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eskalasi cacat: (1) pengemudi mencatat temuan DVIR saat <em>post-trip</em>; (2) <em>dispatcher</em> mengunci status unit menjadi <em>Out-of-Service</em> (OOS) bila menyangkut keselamatan kritis; (3) mekanik memperbaiki dan menandatangani sertifikasi; (4) <em>lead mechanic</em> memverifikasi sebelum status kembali <em>Ready</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada armada 30 bus antarkota, 1 unit dilaporkan tekanan udara rem lambat pulih saat <em>post-trip</em>. Sesuai 49 CFR §396.7, unit wajib ditahan sebelum keberangkatan pagi. Latihan: Jika 2 dari 30 unit ditahan OOS pada hari yang sama, berapa persen armada terdampak? Jawaban: $(2/30) \times 100\% = 6{,}67\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur penggajian, hubungan industrial, maupun teknik negosiasi serikat pekerja pengemudi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 4 (koordinasi <em>dispatch</em>) dan Bab 10 (DVIR dan inspeksi keselamatan).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi kewenangan tunggal kepada <em>dispatcher</em> untuk menimpa larangan jalan mekanik demi mengejar ketepatan jadwal pengiriman.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.7, §396.11, §396.17); UU No. 22/2009 tentang LLAJ; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi aset armada dan pengodean komponen standar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur hierarki kode aset agar riwayat perawatan dan biaya per sistem dapat dibandingkan lintas unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hierarki pengodean komponen armada untuk melacak biaya dan kerusakan berulang secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur taksonomi berbasis sistem kendaraan (mesin, kelistrikan, rem, suspensi, ban, bodi/kabin, <em>drivetrain</em>); penggunaan <em>Vehicle Maintenance Reporting Standards</em> (VMRS) kode 9-digit (system-assembly-component); pemetaan nomor VIN, nomor lambung, dan ukuran ban sesuai 49 CFR §396.3(b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>VMRS (<em>Vehicle Maintenance Reporting Standards</em>); VIN (<em>Vehicle Identification Number</em>, 17 karakter); kode kategori kerusakan (<em>reason for repair</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur standardisasi katalog: (1) kunci nomor lambung unik untuk setiap unit; (2) petakan tiap WO minimal ke 3 digit kode sistem VMRS; (3) wajibkan kode <em>cause</em> (keausan normal, kecelakaan, kelalaian PM) pada setiap penutupan WO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada mencatat 120 WO dalam satu kuartal, di mana 36 WO berkode sistem `013` (rem). Proporsi gangguan sistem rem adalah $36/120 = 30{,}0\%$. Latihan: Jika biaya total 36 WO tersebut Rp 54.000.000, berapa biaya rata-rata per WO rem? Jawaban: Rp 54.000.000 / 36 = Rp 1.500.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas katalog komponen internal gearbox/gardan (milik Buku 77) atau prosedur pembongkaran mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kualitas data untuk Bab 11 (biaya per km) dan Bab 15 (analitik Pareto kerusakan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan deskripsi teks bebas tanpa kode sistem baku sehingga biaya rem dan ban tidak dapat diagregasi secara otomatis.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.7, §396.11, §396.17); UU No. 22/2009 tentang LLAJ; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>E. Standar acuan internasional dan nasional untuk kelaikan armada</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar primer yang mengikat praktik pemeliharaan armada, pelaporan KPI, dan keselamatan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih standar acuan yang relevan untuk audit internal pemeliharaan dan kepatuhan regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>FMCSA 49 CFR Part 396 (inspeksi, perbaikan, pemeliharaan, retensi dokumen 12–14 bulan); ISO 55001:2014 (manajemen aset); EN 15341:2019 (indikator KPI pemeliharaan); SAE J1455 (lingkungan kelistrikan kendaraan berat); UU No. 22/2009 tentang LLAJ (uji berkala KIR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retensi arsip inspeksi tahunan $t_{\text{ret,ann}} = 14$ bulan (§396.17); retensi laporan inspeksi jalan raya $t_{\text{ret,rs}} = 12$ bulan (§396.9); masa berlaku uji KIR Indonesia = 6 bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kepatuhan 4 langkah: (1) periksa kelengkapan berkas unit (§396.3(b)); (2) cocokkan masa berlaku inspeksi tahunan dan uji KIR; (3) verifikasi sertifikasi perbaikan temuan DVIR; (4) simpan arsip fisik/digital minimal 14 bulan untuk inspeksi berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 25 truk wajib menjalani uji KIR 2 kali per tahun di Indonesia, sehingga total jadwal uji berkala adalah $25 \times 2 = 50$ pengujian/tahun. Latihan: Jika 1 pengujian rata-rata menghabiskan 4 jam waktu tidak beroperasi, berapa total jam <em>planned downtime</em> uji KIR setahun? Jawaban: $50 \times 4 = 200$ jam/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi hukum sengketa kecelakaan lalu lintas atau sertifikasi manufaktur komponen OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh bab operasional, khususnya Bab 10 (inspeksi) dan Bab 19 (audit sistem manajemen).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus berkas inspeksi lama segera setelah inspeksi baru terbit, padahal regulasi mewajibkan masa retensi historis.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.7, §396.11, §396.17); UU No. 22/2009 tentang LLAJ; ISO 55001:2014.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Strategi Perawatan Preventif Berbasis Jarak, Waktu, dan Kondisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan program PM bertingkat (A/B/C/D) yang diselaraskan dengan siklus tugas kendaraan dan keparahan rute jalan raya.</p>
  <details>
  <summary><h3>A. Matriks PM bertingkat (PM-A, PM-B, PM-C, dan PM-D)</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur paket servis berulang dari inspeksi ringan hingga servis besar sistemik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun paket PM-A hingga PM-D dengan interval bersarang yang tidak tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian lingkup: PM-A (keselamatan, pelumasan sasis, cairan, tekanan ban); PM-B (ganti oli mesin, filter oli/bahan bakar, setel rem); PM-C (filter udara, oli transmisi/gardan, inspeksi suspensi mendalam); PM-D (<em>overhaul</em> minor, pendingin, <em>drivetrain</em> utama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval dasar $I_A$ (km); kelipatan paket $k_B, k_C, k_D$; rasio cakupan PM.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kelipatan bilangan bulat: misal $I_A = 10.000$ km, $I_B = 2 I_A = 20.000$ km, $I_C = 4 I_A = 40.000$ km, $I_D = 12 I_A = 120.000$ km. Pada titik 120.000 km dijalankan paket gabungan tertinggi untuk mencegah bongkar ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk berjarak tempuh 120.000 km/tahun dengan skema $I_A=10.000$, $I_B=20.000$, $I_C=40.000$, $I_D=120.000$ km menjalani: 1 PM-D (120k), 2 PM-C (40k, 80k), 3 PM-B (20k, 60k, 100k), dan 6 PM-A (10k, 30k, 50k, 70k, 90k, 110k). Total kunjungan servis = $1+2+3+6 = 12$ kali/tahun. Latihan: Hitung jumlah kunjungan PM-A murni bila interval $I_A=15.000$ km dan $I_B=30.000$ km dalam 120.000 km/tahun. Jawaban: 4 kali PM-A (15k, 45k, 75k, 105k).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan torsi pengencangan komponen internal transmisi/gardan (milik Buku 77) atau prosedur <em>overhaul</em> mesin alat berat (Buku 79).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi Bab 3 (penjadwalan CMMS) dan Bab 12 (anggaran biaya PM).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan PM-A terpisah di minggu yang sama dengan PM-B sehingga menimbulkan kunjungan bengkel ganda dan <em>downtime</em> ekstra.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
  <details>
  <summary><h3>B. Penentuan interval PM berbasis kilometer vs jam mesin (idle factor)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penyesuaian interval oli dan servis ketika kendaraan mengalami kemacetan perkotaan atau beban <em>idle</em> tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi jam mesin menjadi jarak ekuivalen untuk menentukan pemicu servis yang konservatif dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena keausan termal dan kontaminasi bahan bakar saat <em>idle</em>; aturan praktis konversi 1 jam <em>idle</em> setara beban jarak jalan raya; metode <em>whichever comes first</em> (km atau hari kalender atau jam mesin).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tempuh aktual $d$ (km); jam <em>idle</em> $t_{\text{idle}}$ (jam); faktor ekuivalensi $k_{\text{idle}}$ (km/jam, tipikal 25–40 km/jam untuk truk diesel jalan raya); jarak ekuivalen $d_{\text{eq}}$ (km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak ekuivalen: $d_{\text{eq}} = d + k_{\text{idle}} \cdot t_{\text{idle}}$. Bandingkan $d_{\text{eq}}$ terhadap batas interval PM-B pabrikan; picu servis saat nilai pertama (km, jam, atau bulan) tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk pengiriman kota menempuh $d = 12.000$ km dalam 4 bulan dengan $t_{\text{idle}} = 200$ jam dan $k_{\text{idle}} = 30$ km/jam. Maka $d_{\text{eq}} = 12.000 + (30 \times 200) = 18.000$ km. Jika interval PM-B ditetapkan 15.000 km, servis sudah terlambat 3.000 km ekuivalen. Latihan: Dengan $d = 10.000$ km, $t_{\text{idle}} = 150$ jam, dan $k_{\text{idle}} = 35$ km/jam, berapa $d_{\text{eq}}$? Jawaban: $10.000 + 5.250 = 15.250$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia aditif pelumas atau uji laboratorium tribologi rinci (ranah perawatan prediktif di Buku 32–41).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan Bab 6 (pemanfaatan <em>odometer</em> dan jam mesin dari telematika).</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda penggantian oli hanya karena angka <em>odometer</em> rendah meski mesin beroperasi berjam-jam saat antre bongkar muat.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi keparahan rute dan faktor koreksi interval servis</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan jadwal perawatan berdasarkan kondisi geografis, beban angkut, debu, dan kemiringan rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan faktor koreksi (<em>severity factor</em>) yang terukur untuk sub-armada di rute ekstrem.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kelas siklus tugas (<em>duty cycle</em>): ringan/jalan tol datar, sedang/campuran antar-kota, berat/tanjakan, muatan penuh konstan, debu tinggi, atau suhu ambien ekstrem (>35 °C); dampaknya terhadap filter udara, oli mesin, dan kampas rem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval nominal $I_{\text{nom}}$ (km); faktor keparahan $f_s \in (0{,}5; 1{,}0]$; interval terkoreksi $I_{\text{adj}}$ (km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan koreksi: $I_{\text{adj}} = I_{\text{nom}} \times f_s$. Lakukan validasi ulang setiap 6 bulan berdasarkan tren tingkat kegagalan antar-servis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Interval nominal ganti filter udara truk adalah $I_{\text{nom}} = 40.000$ km. Untuk sub-armada rute quarry/tanah berdebu dengan $f_s = 0{,}60$, interval disesuaikan menjadi $I_{\text{adj}} = 40.000 \times 0{,}60 = 24.000$ km. Latihan: Bila $I_{\text{nom}} = 30.000$ km dan $f_s = 0{,}75$ untuk rute pegunungan, berapa $I_{\text{adj}}$? Jawaban: $22.500$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain struktur rangka jalan raya atau perhitungan traksi tanjakan kendaraan (milik Buku 74–77).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk Bab 3 (penjadwalan <em>staggered</em>) dan Bab 11 (variasi biaya per km antar-rute).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan satu interval seragam untuk armada jalan tol dan armada rute tambang berdebu tanpa koreksi keparahan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
  <details>
  <summary><h3>D. Perawatan berbasis waktu (kalender) untuk komponen berdegradasi usia</h3></summary>
  <p><strong>Catatan:</strong> Menangani komponen armada berutilisasi rendah yang rusak akibat oksidasi, kelembapan, atau penuaan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi komponen kritis yang wajib dijadwalkan berdasarkan kalender meskipun target kilometer belum tercapai.</p>
  <h4>Poin bahasan</h4>
  <p>Degradasi elastomer ban dan selang rem akibat ozon/UV; penyerapan uap air oleh minyak rem DOT-3/DOT-4; penurunan kapasitas baterai 12V/24V saat kendaraan jarang beroperasi; penggantian pengering udara (<em>air dryer</em>) sistem rem angin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kalender $t_{\text{cal}}$ (bulan); <em>minimum mileage threshold</em>; usia simpan maksimum ban komersial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan logika `OR`: picu servis bila `(km_since_last >= I_adj) OR (months_since_last >= t_cal)`. Audit daftar kendaraan <em>low-mileage</em> (<2.000 km/bulan) tiap akhir triwulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk tangki cadangan hanya menempuh 4.800 km/tahun. Bila batas oli mesin adalah 15.000 km atau 6 bulan, maka dalam 1 tahun wajib dilakukan 2 kali penggantian oli berdasarkan waktu, bukan menunggu 3 tahun untuk mencapai 15.000 km. Latihan: Berapa kali penggantian minyak rem dilakukan dalam 6 tahun jika batas kalendernya 24 bulan? Jawaban: $6 \times 12 / 24 = 3$ kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme kimia polimerisasi karet atau korosi logam secara mikroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi logika pemicu di Bab 2.B dan Bab 3 (kalender bengkel).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan truk cadangan tanpa servis selama lebih dari 12 bulan dengan alasan kilometer masih sangat rendah.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan jendela servis (PM window) dan metrik ketepatan PM</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan toleransi batas awal dan akhir pelaksanaan PM agar penjadwalan fleksibel tanpa meningkatkan risiko kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase <em>PM Compliance</em> secara ketat menggunakan jendela toleransi $\pm 10\%$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>PM window</em> (biasanya $\pm 10\%$ dari interval atau $\pm 7$ hari kalender); pemisahan <em>on-time</em>, <em>early</em>, dan <em>overdue</em>; efek <em>overdue PM</em> terhadap validitas garansi pabrikan dan tingkat kerusakan jalan raya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval servis $I$; toleransi bawah $0{,}9 I$; toleransi atas $1{,}1 I$; <em>PM Compliance</em> ($C_{\text{PM}}$, %).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_{\text{PM}} = \frac{N_{\text{on-time}}}{N_{\text{total PM}}} \times 100\%$. Setiap unit yang melebihi $1{,}1 I$ otomatis dikategorikan <em>overdue</em> dan diberi prioritas masuk bengkel pada rotasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk interval PM-B 20.000 km, jendela toleransi $\pm 10\%$ adalah 18.000–22.000 km. Dari 50 WO PM-B bulan ini, 44 diselesaikan di rentang 18.000–22.000 km, 3 dilakukan di bawah 18.000 km, dan 3 melewati 22.000 km. Maka $C_{\text{PM}} = (44/50) \times 100\% = 88{,}0\%$. Latihan: Jika 2 WO yang <em>overdue</em> berhasil ditarik masuk ke jendela tepat waktu, berapa $C_{\text{PM}}$ baru? Jawaban: $(46/50) \times 100\% = 92{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi klaim garansi OEM secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi KPI utama pada dasbor eksekutif Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan servis yang terlambat 5.000 km sebagai "selesai" dalam laporan bulanan sehingga <em>PM Compliance</em> tampak palsu mendekati 100%.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
  <details>
  <summary><h3>F. Transisi dari PM berbasis interval tetap ke penyesuaian berbasis kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan temuan inspeksi visual, uji oli dasar, dan kode peringatan dini untuk menyempurnakan interval PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah suatu interval PM perlu diperpanjang, dipertahankan, atau diperpendek berbasis bukti kegagalan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan PM (<em>time/mileage-based</em>) dan <em>condition-based maintenance</em> (CBM) tingkat operasional armada; penggunaan sampel oli berkala sebagai validasi perpanjangan interval oli; ambang keputusan perubahan interval berbasis data minimal 12 bulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kegagalan antara PM $\lambda_{\text{PM}}$ (kejadian per 100.000 km); <em>PM yield</em> (jumlah cacat ditemukan saat PM vs saat mogok di jalan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lebih dari 20% kerusakan mendadak terjadi pada rentang 75–95% interval PM, perpendek interval sebesar 10–15%. Jika kondisi komponen secara konsisten masih memiliki sisa umur $>40\%$ dengan $\lambda_{\text{PM}} \approx 0$, uji coba perpanjangan 10% pada sampel 10% armada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 1.000.000 km operasi, tercatat 6 kegagalan filter bahan bakar terjadi di antara km 16.000–19.000 pada interval ganti 20.000 km. Tingkat kegagalan $0{,}6$ per 100.000 km mendorong penyesuaian interval menjadi $20.000 \times 0{,}85 = 17.000$ km. Latihan: Bila interval awal 15.000 km diperpendek 10%, berapa interval barunya? Jawaban: $15.000 \times 0{,}90 = 13.500$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode analisis spektrum getaran, termografi inframerah lanjutan, atau tribologi laboratorium (milik rumpun Perawatan Prediktif Buku 32–41).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dengan Bab 8 (penggunaan sinyal peringatan telematika/OBD tingkat armada).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperpanjang interval PM secara sepihak demi penghematan anggaran jangka pendek tanpa validasi tren kegagalan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396 (§396.3(b)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perencanaan Kapasitas Bengkel, Penjadwalan Staggered, dan Backlog</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonversi rencana PM menjadi jadwal kerja mingguan bengkel yang seimbang terhadap kapasitas mekanik, jumlah <em>bay</em>, dan suku cadang.</p>
  <details>
  <summary><h3>A. Perhitungan beban kerja PM tahunan dan kebutuhan jam teknisi (FTE)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total <em>wrench hours</em> tahunan yang diperlukan untuk seluruh armada dan jumlah mekanik efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan jumlah teknisi <em>full-time equivalent</em> (FTE) berdasarkan jarak tempuh tahunan armada dan jam produktif.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi <em>Standard Repair Time</em> (SRT) per paket PM-A/B/C/D; alokasi jam kerja korektif (<em>unscheduled work</em>); perhitungan rasio pemanfaatan mekanik (<em>wrench time</em> efektif, umumnya 70–80% dari jam bayar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jam PM tahunan $H_{\text{PM}}$; porsi jam korektif $p_c$; jam kerja tersedia per FTE/tahun $H_{\text{FTE}}$ (misal 1.600–1.750 jam produktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total beban jam kerja: $H_{\text{tot}} = H_{\text{PM}} / (1 - p_c)$ bila rasio korektif diketahui terhadap total jam. Kebutuhan teknisi: $\text{FTE} = H_{\text{tot}} / H_{\text{FTE}}$, dibulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 50 truk menghasilkan kebutuhan $H_{\text{PM}} = 2.400$ jam/tahun. Dengan porsi kerja korektif $p_c = 0{,}40$ (40% dari total jam), maka $H_{\text{tot}} = 2.400 / 0{,}60 = 4.000$ jam/tahun. Jika $H_{\text{FTE}} = 1.600$ jam produktif/teknisi/tahun, dibutuhkan $\text{FTE} = 4.000 / 1.600 = 2{,}5 \rightarrow 3$ teknisi. Latihan: Bila $p_c$ berhasil ditekan ke 25%, berapa $H_{\text{tot}}$ baru? Jawaban: $2.400 / 0{,}75 = 3.200$ jam/tahun (2 teknisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ergonomi ruang bengkel atau desain konstruksi gedung <em>workshop</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari perencanaan kapasitas <em>bay</em> di Bab 3.B dan penganggaran tenaga kerja di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total jam kerja dengan 2.080 jam bayar kotor per tahun tanpa mengurangi waktu cuti, pelatihan, dan jeda administrasi.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; ISO 55001:2014; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan staggered (pemerataan beban) untuk menghindari puncak antrean</h3></summary>
  <p><strong>Catatan:</strong> Mendistribusikan jatuh tempo PM armada agar tidak menumpuk pada akhir bulan atau awal kuartal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang jadwal <em>staggered</em> mingguan yang menjaga okupansi <em>bay</em> bengkel stabil sepanjang tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah <em>clumping</em> akibat pembelian armada serentak (<em>batch acquisition</em>); teknik pergeseran fase (<em>phase shifting</em>) dengan menarik maju 5–10% jadwal PM pertama; penentuan kapasitas maksimum <em>bay</em> harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah kendaraan $N$; frekuensi PM/tahun $f$; beban rata-rata mingguan $L_w = (N \cdot f) / 52$ (kunjungan/minggu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beban rata-rata mingguan dan tetapkan batas atas mingguan $L_{\text{max}} = \lceil 1{,}2 L_w \rceil$. Bagi armada ke dalam kohort mingguan berdasarkan digit terakhir nomor lambung atau tanggal jatuh tempo digeser maju bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 52 truk masing-masing memerlukan 6 kali PM/tahun ($N \cdot f = 312$ kunjungan/tahun). Beban rata-rata merata adalah $L_w = 312 / 52 = 6$ kunjungan/minggu. Dengan penjadwalan <em>staggered</em>, bengkel cukup menyiapkan kapasitas 1 unit per hari kerja (6 hari/minggu). Latihan: Jika 24 unit dibeli bersamaan pada Januari dengan interval 2 bulan, berapa puncak kunjungan bila tidak digeser? Jawaban: 24 unit serentak setiap 2 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi <em>job-shop scheduling</em> berbasis kecerdasan buatan tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berdampak langsung pada stabilitas kesiapan armada untuk <em>dispatch</em> di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda servis unit untuk mengurai antrean alih-alih menarik maju jadwal unit yang siap lebih awal.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; ISO 55001:2014; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen backlog perawatan dan klasifikasi prioritas WO</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tunggakan kerja terencana yang sehat dari penumpukan WO kritis yang mengancam keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>ready-to-schedule backlog</em> dalam satuan minggu-teknisi dan menetapkan prioritas eksekusi.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi prioritas WO (P1: keselamatan/mogok darurat; P2: risiko <em>downtime</em> <7 hari; P3: korektif terencana <30 hari; P4: kosmetik/peningkatan); perbedaan <em>total backlog</em> dan <em>ready backlog</em> (suku cadang tersedia).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jam <em>ready backlog</em> $H_{\text{bl}}$ (jam); kapasitas bersih mingguan tim $C_w$ (jam/minggu); <em>backlog weeks</em> $B_w = H_{\text{bl}} / C_w$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $B_w = H_{\text{bl}} / C_w$. Rentang sehat manajemen pemeliharaan umumnya 2–4 minggu kerja <em>ready backlog</em>; bila $<1{,}5$ minggu risiko <em>idle</em> mekanik meningkat, bila $>6$ minggu kapasitas kurang atau perencanaan macet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim 4 teknisi menyediakan $C_w = 4 \times 32 = 128$ jam produktif/minggu. Total <em>ready backlog</em> P2–P4 saat ini adalah $H_{\text{bl}} = 384$ jam. Maka $B_w = 384 / 128 = 3{,}0$ minggu (sehat). Latihan: Jika 128 jam dari backlog tersebut ternyata belum tersedia suku cadangnya, berapa <em>ready backlog</em> yang sebenarnya? Jawaban: $(384 - 128) / 128 = 2{,}0$ minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen stok gudang rinci atau rumus EOQ.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan Bab 4 (<em>dispatch</em> unit dengan <em>backlog</em> P3/P4 yang aman).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pekerjaan yang masih menunggu suku cadang impor ke dalam jadwal harian mekanik.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; ISO 55001:2014; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan suku cadang (kitting) untuk meminimalkan waktu servis di bay</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penyiapan paket suku cadang sebelum unit masuk bengkel guna memangkas waktu tunggu di dalam <em>bay</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengkuantifikasi penghematan waktu <em>downtime</em> armada akibat penerapan <em>PM kitting</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>kitting</em> filter/oli/seal 48 jam sebelum jadwal PM; pemisahan <em>fast-moving parts</em> dari suku cadang lambat; pengukuran <em>parts wait time</em> sebagai komponen MTTR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu servis tanpa <em>kitting</em> $t_{\text{no-kit}}$ (jam); waktu tunggu gudang $t_{\text{wait}}$ (jam); waktu servis dengan <em>kitting</em> $t_{\text{kit}}$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan jam <em>bay</em> per siklus: $\Delta t = t_{\text{wait}}$. Kalikan dengan jumlah kunjungan PM tahunan untuk memperoleh jam operasional armada yang dipulihkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata teknisi kehilangan $t_{\text{wait}} = 0{,}75$ jam/WO berjalan bolak-balik ke gudang saat PM. Pada 300 kunjungan PM/tahun, kehilangan mencapai $300 \times 0{,}75 = 225$ jam/tahun. Dengan tarif biaya peluang armada Rp 250.000/jam, nilai pemulihan <em>kitting</em> mencapai Rp 56.250.000/tahun. Latihan: Jika waktu tunggu turun 80% berkat <em>kitting</em>, berapa jam yang masih terpakai untuk urusan gudang? Jawaban: $225 \times 0{,}20 = 45$ jam/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak rak gudang atau sistem pemindaian RFID tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang penurunan MTTR pada Bab 13 dan efisiensi biaya tenaga kerja di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kendaraan di <em>bay</em> hidrolik terlebih dahulu baru memeriksa ketersediaan filter dan seal di gudang.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; ISO 55001:2014; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>E. Kebijakan perawatan internal (in-house) vs bengkel eksternal (outsourcing)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria keputusan teknis dan finansial untuk menentukan pekerjaan yang dikerjakan sendiri atau dialihdayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan biaya <em>in-house</em> dan <em>outsourced</em> per pekerjaan menggunakan titik impas jam tahunan.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor penentu: frekuensi pekerjaan, investasi alat khusus (kalibrasi injektor, <em>wheel alignment</em> berat), jarak tempuh <em>deadhead</em> ke bengkel luar, dan SLA waktu selesai; risiko kontrol mutu pihak ketiga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tetap peralatan tahunan $C_f$ (Rp/tahun); biaya variabel internal per pekerjaan $c_{\text{in}}$; tarif bengkel luar per pekerjaan $c_{\text{out}}$; volume impas $Q_{\text{BE}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung titik impas volume pekerjaan: $Q_{\text{BE}} = \frac{C_f}{c_{\text{out}} - c_{\text{in}}}$ dengan syarat $c_{\text{out}} > c_{\text{in}}$. Pekerjaan dengan volume tahunan $< Q_{\text{BE}}$ lebih ekonomis dialihdayakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi mesin <em>spooring/alignment</em> truk menimbulkan biaya tetap $C_f = \text{Rp } 120.000.000$/tahun. Biaya internal per unit $c_{\text{in}} = \text{Rp } 150.000$ sedangkan tarif bengkel luar $c_{\text{out}} = \text{Rp } 450.000$. Titik impas: $Q_{\text{BE}} = \frac{120.000.000}{450.000 - 150.000} = 400$ pekerjaan/tahun. Latihan: Jika armada hanya memerlukan 220 pekerjaan/tahun, opsi mana yang lebih murah dan berapa selisihnya? Jawaban: <em>Outsource</em> lebih murah. Total <em>outsource</em> Rp 99.000.000 vs <em>in-house</em> Rp 153.000.000 (selisih Rp 54.000.000/tahun).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan klausul hukum kontrak SLA vendor secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis struktur biaya bengkel pada Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya bahan bakar dan jam kerja pengemudi (<em>deadhead cost</em>) saat mengantar truk ke bengkel eksternal.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; ISO 55001:2014; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dispatch dan Koordinasi Operasi dengan Jadwal Perawatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan penugasan rute kendaraan (<em>dispatch</em>) dengan jendela perawatan sehingga target pengiriman dan kelaikan jalan tidak saling berbenturan.</p>
  <details>
  <summary><h3>A. Sinkronisasi window PM dengan siklus dispatch dan jadwal rute</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sistem penugasan harian <em>dispatcher</em> dengan jadwal jatuh tempo PM dari tim pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur <em>handoff</em> 72 jam antara bengkel dan <em>dispatch</em> agar unit tiba di depot sesuai jadwal servis.</p>
  <h4>Poin bahasan</h4>
  <p>Protokol pemberitahuan H-7 (proyeksi jarak), H-3 (kunci rute pendek), dan H-0 (penyerahan kunci ke bengkel); penempatan unit <em>return-to-base</em> sebelum melewati batas atas <em>PM window</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tersisa menuju PM $d_{\text{rem}}$ (km); panjang rute penugasan $d_{\text{trip}}$ (km); batas atas toleransi $d_{\text{max}} = 1{,}1 I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan persetujuan <em>dispatch</em>: izinkan penugasan bila $d_{\text{odo}} + d_{\text{trip}} \le d_{\text{max}}$. Jika terlampaui, alihkan ke rute pendek pulang-pergi depot atau tukar unit cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk berjarak <em>odometer</em> 19.600 km dengan jadwal PM-B di 20.000 km ($d_{\text{max}} = 22.000$ km). Rute A sepanjang 1.800 km menghasilkan $21.400 \le 22.000$ km (diizinkan), sedangkan Rute B sepanjang 2.800 km menghasilkan $22.400 > 22.000$ km (ditolak). Latihan: Berapa sisa margin jarak menuju $d_{\text{max}}$ setelah Rute A selesai? Jawaban: $22.000 - 21.400 = 600$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma <em>Vehicle Routing Problem</em> (VRP) matematis atau optimasi muatan kontainer.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan jendela servis Bab 2.E ke operasi harian Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>dispatcher</em> mengirim unit dengan sisa jarak PM hanya 200 km pada rute lintas pulau 2.500 km.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.7, §396.11); ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan jumlah unit cadangan (spare fleet ratio) terhadap target layanan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran armada cadangan optimal agar perawatan terjadwal dan kerusakan mendadak tidak membatalkan pengiriman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan rasio armada cadangan yang dibutuhkan untuk mempertahankan tingkat pemenuhan pesanan (<em>fill rate</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Komponen kebutuhan armada total: unit aktif operasi, unit dalam PM terjadwal, dan unit penyangga gangguan mendadak; kurva biaya unit menganggur vs penalti keterlambatan pengiriman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan unit aktif harian $N_{\text{act}}$; ketersediaan operasional target $A_o$; jumlah total armada $N_{\text{tot}}$; <em>spare ratio</em> $r_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung armada minimum untuk menjamin $N_{\text{act}}$ unit siap jalan: $N_{\text{tot}} = \lceil N_{\text{act}} / A_o \rceil$, dengan $r_s = \frac{N_{\text{tot}} - N_{\text{act}}}{N_{\text{act}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Operasi membutuhkan $N_{\text{act}} = 38$ truk aktif setiap hari dengan rata-rata ketersediaan $A_o = 0{,}92$. Maka $N_{\text{tot}} = \lceil 38 / 0{,}92 \rceil = \lceil 41{,}30 \rceil = 42$ unit, sehingga dibutuhkan 4 unit cadangan ($r_s = 10{,}5\%$). Latihan: Jika peningkatan PM menaikkan $A_o$ menjadi $0{,}95$, berapa $N_{\text{tot}}$ baru? Jawaban: $\lceil 38 / 0{,}95 \rceil = 40$ unit (hemat 2 unit cadangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan simulasi antrean stokastik Monte Carlo multi-depot.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak finansial langsung dari peningkatan KPI <em>availability</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan rasio cadangan 0% (<em>lean</em> semu) sehingga satu gangguan mendadak langsung menggagalkan kontrak pengiriman.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.7, §396.11); ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>C. Protokol respons gangguan di jalan raya (breakdown triage dan towing)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur alur keputusan cepat saat armada mogok di jalan antara perbaikan di lokasi, <em>service car</em>, atau derek (<em>towing</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi pemulihan jalan raya dengan meminimalkan total biaya henti dan risiko keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Triase keselamatan lokasi (segitiga pengaman, jalur bahu tol); klasifikasi perbaikan ringan (<2 jam di lokasi) vs berat (wajib <em>towing</em>); koordinasi penggantian unit muatan (<em>transloading</em>) untuk kargo sensitif waktu/suhu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya <em>service car</em> $C_{\text{sc}}$; biaya <em>towing</em> $C_{\text{tow}}$; biaya keterlambatan per jam $c_{\text{delay}}$; waktu tempuh pemulihan $t_{\text{rec}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih opsi dengan total ekspektasi biaya terendah $C_{\text{tot}} = C_{\text{rec}} + c_{\text{delay}} \cdot t_{\text{rec}}$ selama memenuhi syarat keselamatan kerja di bahu jalan (bukan di tikungan buta atau malam tanpa rambu memadai).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk mengalami kebocoran selang radiator 40 km dari depot. Opsi 1 (<em>service car</em>): $C_{\text{sc}} = \text{Rp } 800.000$, $t_{\text{rec}} = 3$ jam; Opsi 2 (<em>towing</em>): $C_{\text{tow}} = \text{Rp } 2.200.000$, $t_{\text{rec}} = 2$ jam. Dengan $c_{\text{delay}} = \text{Rp } 400.000$/jam, Opsi 1 bernilai $\text{Rp } 2.000.000$ sedangkan Opsi 2 bernilai $\text{Rp } 3.000.000$ → pilih Opsi 1 bila aman. Latihan: Pada $c_{\text{delay}}$ berapa kedua opsi menjadi impas? Jawaban: $800.000 + 3c = 2.200.000 + 2c \Rightarrow c = \text{Rp } 1.400.000$/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengikatan beban derek atau prosedur mekanis bongkar pasang di jalan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan Bab 14 (klasifikasi <em>roadside breakdown</em> dalam KPI <em>downtime</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa mekanik memperbaiki kopling atau transmisi di bahu jalan tol aktif tanpa perlindungan kendaraan pengawal.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.7, §396.11); ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>D. Rotasi kendaraan untuk menyeimbangkan akumulasi kilometer (fleet leveling)</h3></summary>
  <p><strong>Catatan:</strong> Meratakan distribusi jarak tempuh antar-unit agar nilai sisa dan jatuh tempo penggantian armada tetap terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan kebijakan penukaran rute tinggi-rendah untuk menekan disparitas kilometer tahunan armada.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak ketidakseimbangan kilometer terhadap garansi yang habis dini di unit tertentu; penukaran berkala unit rute jauh dan rute lokal setiap triwulan; pelacakan deviasi standar kilometer armada.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak rata-rata armada $\bar{d}$; batas deviasi toleransi $\pm 15\%$; selisih ekstrem $d_{\text{max}} - d_{\text{min}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap akhir triwulan, urutkan unit berdasarkan kilometer tahunan yang diproyeksikan; pasangkan 10% unit tertinggi dengan 10% unit terendah pada penugasan rute kuartal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima truk baru mulai beroperasi bersamaan. Setelah 6 bulan, Unit A menempuh 60.000 km sementara Unit E baru 24.000 km (rata-rata 42.000 km; rentang ekstrem 36.000 km). Jika keduanya bertukar rute selama 6 bulan ke depan, masing-masing akan berakhir di $60.000 + 24.000 = 84.000$ km/tahun secara seimbang. Latihan: Berapa persen penyimpangan awal Unit A terhadap rata-rata 42.000 km? Jawaban: $(60.000 - 42.000)/42.000 \times 100\% = +42{,}9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan kontrak pengemudi tetap (<em>dedicated driver</em>) yang terikat alasan psikologis.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang Bab 16 (keseragaman umur pakai saat <em>replacement analysis</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menugaskan truk terbaru hanya pada rute terjauh sehingga habis garansi dan <em>overhaul</em> dalam 2 tahun pertama.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.7, §396.11); ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi perubahan status armada waktu nyata (ready/hold/in-shop)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kode status kendaraan tunggal yang menjadi sumber kebenaran bersama (<em>single source of truth</em>) antara bengkel dan <em>dispatch</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun definisi status armada yang menghilangkan miskomunikasi saat jam sibuk pelepasan unit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima status baku: `RDY` (siap jalan), `DIS` (sedang beroperasi), `PM` (perawatan terjadwal), `CM` (perbaikan korektif), `OOS` (ditahan karena cacat keselamatan/tunggu suku cadang); aturan SLA pembaruan status <15 menit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu henti status `OOS` ($T_{\text{OOS}}$); <em>status mismatch rate</em> (persentase unit berstatus `RDY` di sistem tetapi masih di bengkel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan gerbang digital: unit hanya boleh berubah dari `PM`/`CM`/`OOS` ke `RDY` melalui tanda tangan elektronik <em>lead mechanic</em> setelah uji jalan singkat bila relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 120 kali pelepasan unit bulan lalu, 6 kali <em>dispatcher</em> mengira unit sudah `RDY` padahal masih menunggu uji rem. <em>Status mismatch rate</em> adalah $6/120 = 5{,}0\%$. Latihan: Jika tiap kejadian menunda keberangkatan 45 menit, berapa total jam keterlambatan bulanan? Jawaban: $6 \times 0{,}75 = 4{,}5$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan antarmuka perangkat lunak aplikasi seluler.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan akurasi pencatatan jam pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bengkel menyimpan daftar status di papan tulis manual terpisah dari sistem <em>dispatch</em> utama.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.7, §396.11); ISO 55001:2014.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Manajemen Bahan Bakar, Pelumas, dan Ban sebagai Biaya Variabel Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian operasional tiga pos biaya variabel terbesar armada jalan raya di luar biaya tenaga kerja pengemudi.</p>
  <details>
  <summary><h3>A. Pemantauan efisiensi bahan bakar (km/L) dan anomali konsumsi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsumsi bahan bakar spesifik armada serta mengenali indikasi perawatan buruk atau pemborosan operasi dari tren km/L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan penurunan efisiensi akibat faktor teknis (filter kotor, tekanan ban kurang) dari perilaku mengemudi.</p>
  <h4>Poin bahasan</h4>
  <p>Metode <em>full-to-full refueling</em>; pengaruh <em>idle</em> berlebihan, tekanan ban kurang, filter udara tersumbat, dan kelebihan muatan terhadap konsumsi solar; grafik kontrol tren km/L per kelompok tipe kendaraan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi bahan bakar $V_f$ (L); jarak tempuh $d$ (km); rasio efisiensi $E_f = d / V_f$ (km/L); biaya bahan bakar per km $c_f = p_f / E_f$ (Rp/km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E_f = \frac{\text{odo}_{t} - \text{odo}_{t-1}}{V_{f,t}}$ pada setiap pengisian penuh. Tandai unit untuk inspeksi teknis bila $E_f$ turun $>8\%$ di bawah rata-rata sub-armada selama dua pengisian berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk menempuh 1.200 km dan mengisi penuh $V_f = 300$ L solar dengan harga Rp 13.000/L. Maka $E_f = 1.200/300 = 4{,}0$ km/L dan $c_f = 13.000/4{,}0 = \text{Rp } 3.250$/km. Bila terjadi penurunan efisiensi 10% menjadi 3,6 km/L, biaya naik menjadi Rp 3.611/km. Latihan: Berapa penghematan tahunan (100.000 km) jika $E_f$ naik dari 4,0 menjadi 4,2 km/L pada harga solar Rp 13.000/L? Jawaban: $(100.000/4{,}0 - 100.000/4{,}2) \times 13.000 = 1.190{,}48 \times 13.000 \approx \text{Rp } 15.476.190$/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia pembakaran diesel atau desain injektor <em>common rail</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan komponen biaya terbesar bagi struktur biaya per km di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi dari perkiraan jarak tempuh tanpa mengonfirmasi catatan pengisian <em>full-to-full</em>.</p>
  <p><strong>Sumber:</strong> U.S. DOE AFDC Vehicle Cost Calculator Methodology; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>B. Manajemen tekanan, rotasi, dan umur tapak ban komersial</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan keausan ban armada melalui jadwal pengecekan tekanan dingin, rotasi sumbu, dan batas kedalaman alur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya ban per km (<em>CPK ban</em>) dan dampak tekanan ban kurang terhadap umur tapak serta konsumsi bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran tekanan ban saat dingin; pola keausan abnormal (<em>feathering</em>, keausan bahu akibat kurang angin, keausan tengah akibat berlebih angin); rotasi ban kemudi (<em>steer</em>) ke penggerak (<em>drive</em>) dan <em>trailer</em>; kebijakan vulkanisir (<em>retreading</em>) untuk karkas sehat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Harga ban baru $P_{\text{tire}}$; umur pakai $L_{\text{tire}}$ (km); biaya vulkanisir $P_{\text{ret}}$; <em>cost per km</em> ban $\text{CPK}_t$ (Rp/km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{CPK}_t = \frac{P_{\text{tire}} + n_r P_{\text{ret}}}{L_{\text{tire}} + n_r L_{\text{ret}}}$, dengan $n_r$ adalah jumlah siklus vulkanisir. Periksa kedalaman alur minimum (umumnya 1,6–3,0 mm untuk truk berat tergantung posisi sumbu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ban truk berharga Rp 4.500.000 dengan umur karkas pertama 80.000 km. Jika divulkanisir 1 kali seharga Rp 1.500.000 untuk tambahan 60.000 km, maka $\text{CPK}_t = \frac{4.500.000 + 1.500.000}{80.000 + 60.000} = \frac{6.000.000}{140.000} = \text{Rp } 42{,}86$/km (dibandingkan tanpa vulkanisir Rp 56,25/km, hemat 23,8%). Latihan: Jika tekanan kurang mengurangi umur ban pertama sebesar 20% (menjadi 64.000 km) tanpa vulkanisir, berapa $\text{CPK}_t$? Jawaban: $4.500.000 / 64.000 = \text{Rp } 70{,}31$/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia kompon karet atau desain struktur <em>radial steel belt</em> pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan Bab 10 (inspeksi kelaikan ban) dan Bab 11 (biaya variabel CPK).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa tekanan angin ban dalam keadaan panas setelah truk baru tiba dari jalan tol sehingga pembacaan tampak terlalu tinggi.</p>
  <p><strong>Sumber:</strong> U.S. DOE AFDC Vehicle Cost Calculator Methodology; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>C. Konsolidasi jenis pelumas dan kontrol kebocoran cairan armada</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan variasi spesifikasi oli (<em>SKU rationalization</em>) dan memantau tingkat penambahan oli (<em>top-up rate</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio konsumsi oli terhadap bahan bakar untuk mendeteksi kebocoran atau keausan mesin dini.</p>
  <h4>Poin bahasan</h4>
  <p>Konsolidasi spesifikasi API/ACEA/viskositas SAE untuk menekan risiko salah tuang; pencatatan seluruh volume <em>top-up</em> di luar jadwal ganti oli; pemantauan oli mesin, cairan pendingin, dan minyak transmisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume <em>top-up</em> $V_{\text{top}}$ (L); volume bahan bakar $V_f$ (L); rasio konsumsi oli $R_{\text{oil}} = (V_{\text{top}} / V_f) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\text{oil}}$ bulanan per unit. Peringatan investigasi diterbitkan bila $R_{\text{oil}} > 0{,}5\%$ (atau melampaui batas pabrikan mesin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk mengonsumsi $V_f = 3.000$ L solar dalam satu bulan dan memerlukan $V_{\text{top}} = 18$ L penambahan oli mesin di luar PM. Rasio konsumsi: $R_{\text{oil}} = (18 / 3.000) \times 100\% = 0{,}60\%$ → melewati ambang investigasi kebocoran/ring piston. Latihan: Berapa batas maksimum <em>top-up</em> aman pada 3.000 L solar jika ambangnya 0,3%? Jawaban: $3.000 \times 0{,}003 = 9$ L.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses penyulingan oli bekas atau perancangan laboratorium kimia pelumas.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 2.B dan Bab 15 (diagnosis dini kebocoran sebelum mogok).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat oli <em>top-up</em> harian pengemudi dalam WO sehingga pemborosan pelumas dan kerusakan mesin tersembunyi.</p>
  <p><strong>Sumber:</strong> U.S. DOE AFDC Vehicle Cost Calculator Methodology; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan limbah bengkel armada (oli bekas, aki, dan ban afkir)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembuangan dan penyimpanan limbah berbahaya bengkel armada mematuhi kaidah keselamatan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun prosedur pencatatan neraca limbah B3 bengkel yang siap diaudit.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan penampungan oli bekas (<em>secondary containment</em> 110% kapasitas tangki), aki bekas asam-timbal, filter oli bekas (<em>crushed/drained</em>), dan ban afkir; pelacakan manifes pengangkut berizin resmi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume oli keluar PM $V_{\text{out}}$ (L); faktor pemulihan <em>drain</em> (tipikal 85–90% dari kapasitas <em>sump</em>); kapasitas tanggul penampung 110%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Neraca massa bulanan: bandingkan volume oli bekas terkumpul dengan $0{,}85 \times V_{\text{oli baru PM}}$. Selisih >15% mengindikasikan kebocoran lapangan, salah catat, atau kehilangan tak tercatat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel melakukan 20 kali PM-B dengan kapasitas <em>sump</em> 25 L/unit ($V_{\text{baru}} = 500$ L). Volume oli bekas yang seharusnya terkumpul minimal $0{,}85 \times 500 = 425$ L. Jika drum penyimpanan berkapasitas 1.000 L, tanggul <em>secondary containment</em> minimal menampung $1{,}10 \times 1.000 = 1.100$ L. Latihan: Jika terkumpul hanya 360 L dari 500 L oli baru, berapa persen rasio pemulihannya? Jawaban: $(360/500) \times 100\% = 72\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur daur ulang industri atau pengolahan limbah cair terpadu (milik Bidang 09 Ilmu Lingkungan).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kepatuhan regulasi lingkungan pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur cairan pendingin (<em>coolant</em>/glikol) ke dalam drum oli bekas sehingga ditolak pengolah limbah berizin.</p>
  <p><strong>Sumber:</strong> U.S. DOE AFDC Vehicle Cost Calculator Methodology; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian sistem pendingin dan baterai armada (penyebab mogok tertinggi)</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan pencegahan pada dua subsistem penyumbang terbesar kerusakan jalan raya di luar ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol uji beban baterai dan inspeksi sabuk/selang pendingin berkala.</p>
  <h4>Poin bahasan</h4>
  <p>Uji tegangan istirahat dan <em>Cold Cranking Amps</em> (CCA) baterai 12V/24V; pembersihan kisi radiator dan inspeksi <em>viscous fan</em>, <em>thermostat</em>, dan tutup radiator bertekanan; penggantian selang sebelum mengeras/retak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan istirahat aki 12V sehat ($\ge 12{,}6$ V); ambang wajib ganti aki saat CCA terukur $<75\%$ dari rating nominal; suhu kerja normal mesin diesel jalan raya (82–95 °C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji CCA setiap siklus PM-B (terutama sebelum musim hujan/dingin); beri tanda `GANTI TERENCANA` bila CCA $<75\%$ rating meskipun mesin masih bisa distarter pagi hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aki truk memiliki rating 800 CCA. Pengukuran saat PM-B menunjukkan 560 CCA ($560/800 = 70\%$). Karena berada di bawah ambang 75%, aki wajib diganti terencana di bengkel (biaya Rp 2.200.000) ketimbang membiarkan mogok di tol. Latihan: Berapa nilai ambang CCA minimum untuk aki 1.000 CCA? Jawaban: $0{,}75 \times 1.000 = 750$ CCA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain alternator atau regulasi tegangan pengisian secara teoretis (milik Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pencegahan <em>breakdown</em> di Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu aki benar-benar mati total saat mengantar muatan sebelum melakukan penggantian.</p>
  <p><strong>Sumber:</strong> U.S. DOE AFDC Vehicle Cost Calculator Methodology; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Telematika Armada Tingkat Operasional (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memanfaatkan data telematika dasar (<em>odometer</em>, <em>engine hours</em>, GPS dasar, dan peringatan dini) untuk menggerakkan penjadwalan perawatan secara otomatis.</p>
  <details>
  <summary><h3>A. Arsitektur ringkas aliran data kendaraan ke sistem manajemen perawatan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana data <em>odometer</em>, jam mesin, dan kode kerusakan berpindah dari bus kendaraan ke CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan komponen utama rantai data telematika untuk kebutuhan penjadwalan PM.</p>
  <h4>Poin bahasan</h4>
  <p>Pengambilan sinyal dasar dari <em>vehicle bus</em> (misal J1939/CAN pada truk berat atau OBD-II pada LCV); pengiriman paket ringkas ke server <em>fleet</em>; integrasi ke pemicu WO otomatis di CMMS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi pengiriman (<em>polling interval</em>); latensi pembaruan <em>odometer</em>; akurasi selisih jarak GPS vs <em>odometer</em> ECU ($\pm 2\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi integrasi: (1) bandingkan pembacaan <em>odometer</em> telematika vs foto dasbor saat PM tiap bulan; (2) kalibrasi bila selisih $>2\%$; (3) konfigurasikan <em>rule engine</em> CMMS untuk membuat peringatan otomatis saat sisa jarak PM $\le 1.500$ km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah armada 40 unit membutuhkan rata-rata 5 menit/minggu per unit untuk pencatatan <em>odometer</em> manual ($40 \times 5 / 60 = 3{,}33$ jam/minggu atau 173,3 jam/tahun). Integrasi otomatis menghilangkan waktu ini dan memangkas kesalahan ketik angka. Latihan: Jika ada 5% unit yang <em>odometer</em> telematikanya menyimpang dari foto dasbor, berapa unit yang perlu dikalibrasi pada armada 60 unit? Jawaban: $0{,}05 \times 60 = 3$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol jaringan seluler, desain perangkat keras GPS, enkripsi keamanan siber telematika, atau <em>geofencing</em> detail (di luar cakupan seri ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber data otomatis bagi Bab 2.B (PM berbasis km/jam) dan Bab 13 (KPI).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap data jarak GPS selalu identik dengan <em>odometer</em> kendaraan padahal terowongan dan <em>multipath</em> dapat menggeser perhitungan.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>B. Pemanfaatan data jam idle dan perilaku mengemudi untuk perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metrik <em>idle ratio</em>, pengereman keras, dan akselerasi berlebih untuk memprediksi beban perawatan rem dan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi unit berisiko keausan rem dan kopling lebih cepat dari ringkasan data telematika.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>idle ratio</em> (jam <em>idle</em> / total jam mesin); hubungan <em>harsh braking</em> per 100 km terhadap umur kampas rem; korelasi <em>overspeed</em> dan pengereman mendadak dengan konsumsi bahan bakar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>idle</em> $R_{\text{idle}} = (t_{\text{idle}} / t_{\text{tot}}) \times 100\%$; indeks pengereman keras $I_{\text{hb}}$ (kejadian per 100 km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai setiap unit terhadap kuartil atas (persentil ke-75) sub-armada. Prioritaskan inspeksi kampas rem pada unit dengan $I_{\text{hb}} > 2 \times$ median armada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk beroperasi $t_{\text{tot}} = 250$ jam/bulan dengan $t_{\text{idle}} = 65$ jam. Maka $R_{\text{idle}} = (65/250) \times 100\% = 26\%$. Jika konsumsi solar saat <em>idle</em> adalah 2,5 L/jam pada harga Rp 13.000/L, biaya <em>idle</em> bulanan mencapai $65 \times 2{,}5 \times 13.000 = \text{Rp } 2.112.500$/unit. Latihan: Bila $R_{\text{idle}}$ ditekan menjadi 10% (25 jam), berapa penghematan per unit per bulan? Jawaban: $(65 - 25) \times 2{,}5 \times 13.000 = \text{Rp } 1.300.000$/unit/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penilaian bonus pengemudi atau psikologi perilaku berkendara (ranah SDM/Psikologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang koreksi interval servis di Bab 2.B dan efisiensi BBM di Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menindak pengemudi berdasarkan satu kejadian <em>harsh braking</em> akibat menghindari bahaya tanpa melihat pola tren bulanan.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>C. Otomasi pemicu Work Order (WO) dari jarak tempuh dan peringatan dini</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan otomasi yang mengubah peringatan jarak dan kode lampu indikator menjadi draf WO siap dijadwalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang ambang peringatan berjenjang (H-1.500 km, H-500 km, <em>overdue</em>) tanpa memicu <em>alert fatigue</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang peringatan 3 tingkat: kuning (rencana & <em>kitting</em>), oranye (kunci slot bengkel), merah (<em>overdue</em>/prioritas tinggi); mekanisme <em>deduplication</em> agar satu kendaraan tidak mengirim puluhan notifikasi identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak tersisa $d_{\text{rem}}$; batas <em>deduplication</em> $t_{\text{dedup}}$ (misal 24 jam per kode peringatan yang sama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan saringan <em>alert</em>: kirim peringatan kuning sekali ke perencana (<em>planner</em>), oranye ke <em>planner</em> + <em>dispatcher</em>, dan merah ke <em>fleet manager</em>. Wajib tutup peringatan hanya setelah WO PM ditandatangani.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 80 unit menghasilkan 15 peringatan harian rata-rata tanpa penyaringan (450/bulan). Setelah penerapan pengelompokan 24 jam dan batas tingkat urgensi, peringatan yang benar-benar memerlukan tindakan harian turun menjadi 4/hari (turun 73,3%). Latihan: Berapa penghematan waktu peninjauan notifikasi per bulan bila 1 notifikasi memerlukan 3 menit? Jawaban: $(450 - 120) \times 3 / 60 = 16{,}5$ jam/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman API <em>webhook</em> atau arsitektur <em>cloud messaging</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data operasional dengan siklus eksekusi Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim semua peringatan non-kritis ke ponsel <em>fleet manager</em> secara waktu nyata sehingga pesan kritis ikut terabaikan.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>D. Validitas data telematika dan penanganan celah sinyal (data gap)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi hilangnya sinyal GPS/seluler, pergantian modul, dan <em>reset odometer</em> agar tren jarak tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rekonsiliasi <em>odometer</em> sederhana ketika data telematika terputus.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab celah data: unit berada di area tanpa sinyal, baterai utama dilepas saat perbaikan, atau modul rusak; pencatatan <em>manual odometer override</em> saat pemeriksaan bengkel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi celah sinyal $\Delta t_{\text{gap}}$ (hari); rata-rata jarak harian historis $\bar{d}_d$ (km/hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sinyal terputus $>48$ jam, tandai unit `DATA-OFF` dan gunakan estimasi konservatif $d_{\text{est}} = d_{\text{last}} + \bar{d}_d \cdot \Delta t_{\text{gap}}$ sementara, lalu rekonsiliasi segera saat unit masuk depot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk dengan rata-rata jarak harian $\bar{d}_d = 350$ km/hari terputus sinyalnya selama 3 hari dari <em>odometer</em> terakhir 14.200 km. Estimasi sementara: $d_{\text{est}} = 14.200 + (350 \times 3) = 15.250$ km. Saat sinyal pulih terbaca 15.400 km, selisihnya hanya $+150$ km ($0{,}97\%$ deviasi). Latihan: Berapa selisih absolut jika pembacaan aktual ternyata 14.900 km? Jawaban: $15.250 - 14.900 = 350$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan perangkat keras modem seluler atau antena kendaraan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan perhitungan <em>PM Compliance</em> di Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kendaraan berhenti beroperasi selama sinyal hilang sehingga jadwal PM tidak terhitung.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi nilai tambah (ROI) telematika untuk manajemen perawatan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan biaya langganan telematika berdasarkan penurunan biaya pemeliharaan, <em>idle</em>, dan keterlambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung waktu balik modal (<em>payback period</em>) langganan telematika tingkat operasional armada.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya langganan per unit/bulan dan biaya perangkat/instalasi awal; manfaat langsung pada perawatan (penurunan <em>roadside breakdown</em>, penghematan BBM dari kontrol <em>idle</em>, pengurangan kerja administrasi <em>odometer</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perangkat awal $C_{\text{hw}}$; biaya langganan bulanan $c_{\text{sub}}$; penghematan bulanan $s_m$; <em>payback period</em> $T_{\text{pb}}$ (bulan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung arus kas bersih bulanan $s_{\text{net}} = s_m - c_{\text{sub}}$, lalu $T_{\text{pb}} = C_{\text{hw}} / s_{\text{net}}$ (dengan syarat $s_{\text{net}} > 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasangan modul dasar berbiaya $C_{\text{hw}} = \text{Rp } 3.600.000$/unit dengan langganan $c_{\text{sub}} = \text{Rp } 250.000$/bulan. Penghematan <em>idle</em> dan <em>breakdown</em> terukur konservatif sebesar $s_m = \text{Rp } 650.000$/bulan. Arus bersih: $s_{\text{net}} = \text{Rp } 400.000$/bulan, sehingga $T_{\text{pb}} = 3.600.000 / 400.000 = 9{,}0$ bulan. Latihan: Jika $s_m$ hanya Rp 550.000/bulan, berapa $T_{\text{pb}}$? Jawaban: $3.600.000 / (550.000 - 250.000) = 12{,}0$ bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pembiayaan leasing perangkat atau negosiasi lisensi perangkat lunak skala korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis biaya armada di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan klaim penghematan ideal dari brosur vendor tanpa memperhitungkan biaya langganan tahunan berulang.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Diagnostik DTC/OBD Tingkat Triase Armada (Rujukan Ringkas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan diagnostik kode kerusakan (<em>Diagnostic Trouble Codes</em>/DTC) hanya pada triase keputusan operasional armada (lanjut jalan, jadwalkan ke bengkel, atau berhenti darurat), tanpa menggantikan buku diagnostik mesin.</p>
  <details>
  <summary><h3>A. Pengertian triase DTC/OBD dalam keputusan dispatch harian</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas peran kode lampu indikator (<em>MIL/Check Engine</em>) untuk menentukan apakah kendaraan masih aman diberangkatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan respons operasional antara lampu kuning (<em>amber/warning</em>) dan lampu merah (<em>red/stop engine</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep ringkas DTC sebagai penunjuk awal subsistem bermasalah; tiga tingkat triase armada: informasi (<em>log only</em>), peringatan (<em>kembali ke bengkel dalam 1–3 hari</em>), dan kritis (<em>stop immediately</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MIL (<em>Malfunction Indicator Lamp</em>); kode <em>active</em> (sedang terjadi) vs <em>inactive/historic</em> (tercatat sebelumnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan triase: (1) periksa warna lampu & pesan <em>derate</em>; (2) lampu merah / suara ketukan abnormal / tekanan oli rendah = `OOS` seketika; (3) lampu kuning tanpa gejala = konfirmasi <em>scanner</em> ringan dan jadwalkan WO P2; (4) catat riwayat kode <em>inactive</em> untuk pantauan tren.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 peringatan lampu indikator dalam satu bulan, 14 adalah <em>amber</em> tanpa <em>derate</em> (diizinkan menyelesaikan rute pendek menuju bengkel) dan 6 adalah <em>red stop</em> (wajib berhenti aman). Latihan: Berapa persen kejadian yang memerlukan penghentian darurat langsung? Jawaban: $(6/20) \times 100\% = 30\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel pengodean heksadesimal internal ECU, pemrograman <em>firmware</em>, <em>remapping</em>, atau prosedur <em>troubleshooting</em> mendalam (milik Buku 22 Konversi Energi dan Termofluida).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan informasi telematika Bab 6 dengan keputusan <em>dispatch</em> Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus (<em>clear</em>) kode kerusakan agar lampu mati di dasbor tanpa memperbaiki akar penyebab masalah.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); ISO 55001:2014; rujukan diagnostik lanjutan: Buku 22 (Konversi Energi dan Termofluida).</p>
  </details>
  <details>
  <summary><h3>B. Prioritas triase berdasarkan dampak keselamatan dan risiko kerusakan berlanjut</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan gejala dan kode kategori utama berdasarkan potensi kerusakan katastropik mesin atau rem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprioritaskan antrean inspeksi bengkel berdasarkan tingkat risiko kegagalan sistem kendaraan.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori risiko tinggi (ABS/rem, tekanan oli, suhu <em>coolant</em> tinggi, tegangan pengisian rendah); kategori risiko sedang (sensor emisi/DPF/<em>check engine</em> ringan); kategori rendah (lampu kabin, sensor pintu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor prioritas $S_p = \text{Dampak Keselamatan} \times \text{Urgensi Waktu}$; klasifikasi WO P1–P4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan bobot 1–3 untuk dampak keselamatan dan 1–3 untuk risiko kerusakan berlanjut. Skor 9 atau 6 dengan faktor keselamatan $\ge 2$ langsung naik ke P1 (`OOS`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Indikasi gangguan tekanan oli memiliki skor dampak keselamatan 2 dan kerusakan mesin 3 ($S_p = 6$, P1). Gangguan sensor suhu udara luar memiliki skor $1 \times 1 = 1$ (P4, ditangani saat PM berikutnya). Latihan: Jika ada 3 antrean unit masuk bengkel dengan skor $S_p = 2, 9, 4$, urutkan prioritas pengerjaannya. Jawaban: 9 (P1), lalu 4, lalu 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas prosedur perbaikan internal modul ABS atau sistem <em>aftertreatment</em> SCR/DPF (milik Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan triase gangguan dengan prioritas <em>backlog</em> Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan perbaikan berdasarkan urutan kedatangan unit (<em>FIFO</em>) sehingga unit P1 keselamatan menunggu di belakang perbaikan kosmetik.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); ISO 55001:2014; rujukan diagnostik lanjutan: Buku 22 (Konversi Energi dan Termofluida).</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan kode berulang (<em>repeat codes</em>) sebagai indikator perbaikan tidak tuntas</h3></summary>
  <p><strong>Catatan:</strong> Melacak kemunculan ulang kode peringatan yang sama pada unit yang sama dalam waktu singkat setelah WO ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>repeat repair rate</em> armada untuk mengevaluasi mutu pengerjaan bengkel.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi perbaikan ulang (<em>comeback</em>): kerusakan atau kode peringatan identik muncul kembali dalam 30 hari atau 5.000 km setelah servis; pemisahan <em>comeback</em> akibat kesalahan diagnosis dari cacat suku cadang baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah <em>comeback</em> $N_{\text{cb}}$; total WO perbaikan selesai $N_{\text{WO}}$; <em>repeat repair rate</em> $R_{\text{cb}}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\text{cb}} = \frac{N_{\text{cb}}}{N_{\text{WO}}} \times 100\%$. Target praktik baik armada berada di bawah $3\%$; angka $>5\%$ mewajibkan tinjauan proses diagnosis bersama <em>lead mechanic</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel menutup $N_{\text{WO}} = 150$ WO korektif dalam satu bulan, dan 6 unit kembali dengan keluhan serta kode sistem yang sama dalam waktu <30 hari. Maka $R_{\text{cb}} = (6/150) \times 100\% = 4{,}0\%$. Latihan: Berapa batas maksimum <em>comeback</em> yang masih diperbolehkan bila targetnya $R_{\text{cb}} \le 2{,}0\%$ pada 150 WO? Jawaban: $0{,}02 \times 150 = 3$ kejadian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik <em>oscilloscope</em> untuk menguji kebisingan sinyal sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan mutu bengkel dan analisis akar masalah pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka WO baru untuk keluhan berulang tanpa menautkannya ke WO sebelumnya sehingga tingkat <em>comeback</em> tampak nol.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); ISO 55001:2014; rujukan diagnostik lanjutan: Buku 22 (Konversi Energi dan Termofluida).</p>
  </details>
  <details>
  <summary><h3>D. Batas kewenangan bengkel internal vs bengkel spesialis / agen pemegang merek (APM)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik serah ketika gejala elektronik kendaraan melampaui kapabilitas alat diagnosis bengkel armada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat aturan eskalasi objektif agar mekanik internal tidak membuang waktu berhari-hari pada kasus elektronik rumit.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan batas jam diagnosis internal (misal maksimal 2–4 jam); jenis pekerjaan wajib eskalasi (kalibrasi ECU, pembaruan perangkat lunak resmi OEM, garansi mesin); dokumentasi kode <em>snapshot</em> sebelum unit dikirim keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas jam diagnosis $t_{\text{diag,max}}$; biaya jam mekanik internal vs tarif paket diagnosis spesialis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika akar masalah belum teridentifikasi setelah $t_{\text{diag,max}}$ jam atau memerlukan alat <em>proprietary</em> OEM, terbitkan rujukan eskalasi ke spesialis/APM beserta cetakan daftar kode aktif dan riwayat perbaikan terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk modern mengalami <em>derate</em> daya akibat gangguan komunikasi antar-modul. Setelah 3 jam diagnosis awal tanpa hasil konklusif, unit dieskalasi ke bengkel APM (biaya <em>scan</em> Rp 1.500.000) dan selesai dalam 1 hari, dibandingkan menahan unit 4 hari di bengkel sendiri. Latihan: Jika tarif internal Rp 250.000/jam dan biaya berhenti Rp 1.000.000/hari, berapa nilai kerugian total bila menunda eskalasi selama 2 hari (8 jam kerja)? Jawaban: $(8 \times 250.000) + (2 \times 1.000.000) = \text{Rp } 4.000.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik <em>reverse engineering</em> protokol jaringan kendaraan.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan keputusan <em>in-house</em> vs <em>outsource</em> di Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu berminggu-minggu mengganti sensor satu per satu (<em>parts cannon</em>) tanpa alat diagnosis resmi.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); ISO 55001:2014; rujukan diagnostik lanjutan: Buku 22 (Konversi Energi dan Termofluida).</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan ringkasan riwayat kode dalam evaluasi pembelian unit baru</h3></summary>
  <p><strong>Catatan:</strong> Mengagregasi tren gangguan elektronik antar-merek dan tahun pembuatan armada untuk masukan spesifikasi pengadaan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tingkat keandalan subsistem elektronik antar-kelompok model armada secara adil.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi frekuensi peringatan per 100.000 km; pengelompokan per model/tahun produksi; integrasi temuan dengan keputusan <em>replacement</em> dan <em>vendor selection</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kejadian kode per 100.000 km $I_k = \frac{N_k}{D_{\text{tot}} / 100.000}$, dengan $D_{\text{tot}}$ total jarak tempuh kelompok model (km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $I_k$ hanya untuk kelompok kendaraan pada rentang umur dan rute serupa agar tidak bias terhadap armada tua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model X (total 1.500.000 km) mencatat 30 kejadian peringatan sensor emisi, sehingga $I_k = 30 / 15 = 2{,}0$ kejadian/100.000 km. Model Y (total 800.000 km) mencatat 24 kejadian, sehingga $I_k = 24 / 8 = 3{,}0$ kejadian/100.000 km. Model Y 50% lebih sering mengalami peringatan dibandingkan Model X. Latihan: Berapa $I_k$ bila Model Z menempuh 2.000.000 km dengan 25 kejadian? Jawaban: $25 / 20 = 1{,}25$ kejadian/100.000 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian homologasi kendaraan baru di balai uji pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan data historis untuk Bab 16 (penggantian unit).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keandalan berdasarkan jumlah total kejadian mentah tanpa menormalisasi terhadap total jarak tempuh masing-masing merek.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); ISO 55001:2014; rujukan diagnostik lanjutan: Buku 22 (Konversi Energi dan Termofluida).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sistem Rem, Kemudi, Suspensi, dan Kelaikan Jalan (Aspek Perawatan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan program inspeksi dan perawatan berkala pada subsistem keselamatan kritis kendaraan jalan raya sesuai kaidah inspeksi tahunan dan regulasi jalan raya.</p>
  <details>
  <summary><h3>A. Inspeksi dan perawatan berkala sistem rem angin (<em>air brake</em>) dan hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jarak henti dan stabilitas pengereman melalui uji kebocoran udara, pengukuran tebal kampas, dan penyetelan celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan checklist kuantitatif uji sistem rem angin dan mengidentifikasi kondisi wajib tahan operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Uji laju penurunan tekanan udara (<em>applied air loss rate</em>), pengurasan uap air tangki udara harian, pemeriksaan <em>slack adjuster</em> otomatis, dan batas keausan ketebalan kampas rem serta piringan/tromol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tekanan udara maksimum (uji 1 menit setelah tekanan stabil pada sistem rem angin kendaraan tunggal/gandeng); tebal minimum kampas rem $t_{\text{min}}$ (tipikal 6,4 mm / 1/4 inci untuk sepatu rem drum berat atau sesuai OEM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji kebocoran statis: (1) bangun tekanan penuh; (2) matikan mesin & tahan pedal rem; (3) catat penurunan psi per menit (rujukan praktis FMCSA/CDL: maks 3 psi/menit unit tunggal, maks 4 psi/menit kombinasi); (4) tolak rilis unit bila melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji rem angin truk tunggal selama 1 menit, tekanan turun dari 110 psi ke 105 psi ($\Delta P = 5$ psi/menit). Karena melampaui batas 3 psi/menit, unit langsung ditahan `OOS` untuk perbaikan kebocoran katup/selang. Latihan: Bila kampas rem baru setebal 18 mm dan batas ganti $t_{\text{min}} = 6$ mm mengalami keausan rata-rata 0,25 mm per 1.000 km, berapa estimasi umur pakai kampas? Jawaban: $(18 - 6) / 0{,}25 = 48$ ribu km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi desain termodinamika perpindahan panas tromol rem atau perancangan katup ABS.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 10 (inspeksi tahunan) dan Bab 1 (kewenangan <em>stop-work</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel manual <em>automatic slack adjuster</em> yang sudah aus alih-alih menggantinya sehingga celah rem kembali melebar di jalan.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan sistem kemudi, kelonggaran sendi (<em>play</em>), dan kesejajaran roda</h3></summary>
  <p><strong>Catatan:</strong> Mencegah getaran kemudi, keausan ban tidak merata, dan risiko kehilangan kendali di kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan toleransi gerak bebas kemudi (<em>steering lash</em>) dan jadwal inspeksi <em>wheel alignment</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran gerak bebas lingkar kemudi sesuai diameter roda kemudi; pemeriksaan <em>tie-rod end</em>, <em>kingpin</em>, <em>ball joint</em>, dan selang <em>power steering</em>; jadwal <em>alignment</em> pasca-penggantian suspensi atau setiap muncul keausan bahu ban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerak bebas kemudi $\Delta L$ (mm); sudut <em>toe</em>, <em>camber</em>, dan <em>caster</em> (dalam derajat atau mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kelonggaran visual dan torsi pada sambungan kemudi setiap PM-B; lakukan <em>alignment</em> bila terjadi deviasi keausan tapak $>1{,}5$ mm antara sisi dalam dan luar ban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk memiliki keausan ban kemudi 3 mm lebih cepat di sisi dalam dibanding sisi luar pada jarak 25.000 km. Inspeksi menunjukkan <em>toe-out</em> berlebih; koreksi <em>alignment</em> (Rp 450.000) menyelamatkan dua ban kemudi senilai Rp 9.000.000 dari penggantian dini. Latihan: Jika koreksi memperpanjang umur ban depan dari 50.000 km menjadi 80.000 km, berapa persen kenaikan umur pakai? Jawaban: $(80.000 - 50.000)/50.000 \times 100\% = 60\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika stabilitas lateral kendaraan (milik Buku 74–76).</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan manajemen ban pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>alignment</em> roda tanpa terlebih dahulu mengganti <em>tie-rod end</em> atau <em>kingpin</em> yang sudah kocak.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>C. Perawatan pegas daun, suspensi udara, dan peredam kejut</h3></summary>
  <p><strong>Catatan:</strong> Memastikan distribusi beban sumbu tetap simetris dan menjaga keawetan ban serta kenyamanan muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali tanda kelelahan suspensi dan menetapkan kriteria penggantian berpasangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan retak daun pegas (<em>leaf spring</em>), kekencangan baut-U (<em>U-bolt</em>), kebocoran kantung udara (<em>air bag</em>) dan <em>height leveling valve</em>, serta kebocoran oli pada <em>shock absorber</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pengencangan <em>U-bolt</em>; perbedaan ketinggian bodi kiri-kanan $\Delta h$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa visual pegas dan baut-U tiap PM-A/B; lakukan <em>retorque U-bolt</em> pada 1.500–3.000 km pertama setelah pemasangan baru; ganti peredam kejut selalu secara berpasangan kiri-kanan pada satu sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada inspeksi sumbu depan kanan ditemukan <em>shock absorber</em> bocor basah dengan oli. Penggantian berpasangan kiri-kanan membutuhkan Rp 1.800.000 (2 unit), mencegah ketidakseimbangan redaman yang dapat memicu ban mengalami <em>cupping</em> dini. Latihan: Bila tinggi rangka kiri 1.020 mm dan kanan 995 mm, berapa $\Delta h$? Jawaban: $25$ mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kekakuan pegas dan frekuensi pribadi kendaraan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung stabilitas keausan ban Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti satu peredam kejut atau satu sisi pegas daun pada sumbu yang sama sehingga kekakuan kiri dan kanan timpang.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi struktur rangka, baut roda, dan perangkat gandeng (<em>fifth wheel</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kecelakaan katastropik akibat roda lepas atau terputusnya trailer pada truk gandeng/semitrailer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi prosedur <em>retorque</em> baut roda dan celah penguncian <em>fifth wheel</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan indikator penunjuk putaran baut roda (<em>wheel nut indicators</em>); prosedur <em>retorque</em> setelah pelepasan roda; inspeksi keausan <em>kingpin trailer</em>, <em>locking jaw</em>, dan pelumasan pelat <em>fifth wheel</em>; pemeriksaan retak lelah pada las rangka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak <em>retorque</em> baut roda (umumnya 100–200 km pasca-ganti ban); pola pengencangan silang (<em>star pattern</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan wajib: (1) kencangkan baut roda dengan kunci torsi terkalibrasi pola silang; (2) pasang indikator posisi mur; (3) wajibkan pemeriksaan ulang torsi setelah 100–200 km jalan pertama; (4) uji tarik (<em>tug test</em>) setelah pengaitan trailer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada mencatat 120 kali bongkar pasang ban setiap bulan. Dengan waktu <em>retorque</em> terstandar 5 menit per unit setelah 150 km pertama, beban kerja tambahannya hanya $120 \times 5 / 60 = 10$ jam/bulan. Latihan: Jika kunci torsi memiliki toleransi kalibrasi $\pm 4\%$ pada target 600 Nm, berapa rentang torsi yang diterima? Jawaban: $576$–$624$ Nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis elemen hingga (FEA) tegangan rangka sasis.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan protokol keselamatan pelepasan unit Bab 1.C dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut roda menggunakan <em>impact wrench</em> penuh tanpa verifikasi akhir kunci torsi sehingga baut meregang atau patah.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>E. Penerangan, visibilitas, dan kelengkapan keselamatan wajib jalan raya</h3></summary>
  <p><strong>Catatan:</strong> Menjamin fungsi lampu sinyal, <em>wiper</em>, kaca spion, dan perangkat darurat sebelum kendaraan beroperasi malam atau hujan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun pemeriksaan cepat (<em>walk-around</em>) kelengkapan keselamatan yang terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Lampu utama, rem, sein, lampu dimensi samping, klakson, <em>wiper</em>/cairan pembersih, reflektor, segitiga pengaman, dan APAR; integrasi dengan <em>check-list</em> pre-trip DVIR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persyaratan APAR sesuai kelas muatan; daftar item <em>walk-around</em> 10 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan uji keliling 360° searah jarum jam sebelum setiap keberangkatan; lampu rem/utama mati pada jam operasi malam otomatis menahan keberangkatan hingga diganti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada armada 25 truk boks, inspeksi bulanan menemukan 5 lampu rem mati dan 2 APAR melewati masa kedaluwarsa. Seluruh item diselesaikan dalam waktu rata-rata 20 menit per unit (total 2,33 jam). Latihan: Berapa persen unit armada yang memiliki temuan keselamatan minor pada bulan tersebut bila setiap temuan berasal dari unit berbeda? Jawaban: $(7/25) \times 100\% = 28\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan optik lampu LED atau sistem kabel <em>harness</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar periksa DVIR Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji lampu rem dan lampu sein saat pemeriksaan siang hari.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>F. Uji kelaikan emisi gas buang dan perawatan dasar sistem bahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepatuhan baku mutu emisi uji berkala (KIR) serta mencegah penumpukan jelaga yang menurunkan tenaga mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadwalkan pemeriksaan filter udara, <em>fuel-water separator</em>, dan uji opasitas asap menjelang uji KIR.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurasan rutin <em>water separator</em>; penggantian filter bahan bakar sesuai interval; uji opasitas asap (<em>smoke meter</em>) internal pra-KIR untuk mencegah gagal uji resmi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat opasitas asap (%); rasio kegagalan uji emisi pertama (<em>first-pass yield</em>, %).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji opasitas internal 14 hari sebelum tanggal jatuh tempo uji KIR resmi; jika mendekati ambang batas regulasi, bersihkan filter udara dan periksa kebocoran selang <em>intercooler</em>/<em>intake</em> sebelum dikirim ke penguji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 30 truk diesel menjalani uji KIR. Sebelum ada pra-uji internal, 6 unit gagal emisi pertama (<em>first-pass yield</em> 80%) sehingga memerlukan pengujian ulang dan 2 hari <em>downtime</em> ekstra per unit (12 hari-truk hilang). Latihan: Jika pra-uji menaikkan <em>first-pass yield</em> menjadi 96,7% (hanya 1 gagal), berapa hari-truk <em>downtime</em> yang dihemat? Jawaban: $(6 - 1) \times 2 = 10$ hari-truk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reaksi kimia katalis SCR atau regenerasi paksa DPF tingkat ECU (milik Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kepatuhan uji berkala Bab 1.E dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan air menumpuk di <em>fuel-water separator</em> hingga merusak pompa dan injektor bahan bakar bertekanan tinggi.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Manajemen Sistem Kelistrikan Dasar dan Pendinginan Kabin Armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perawatan preventif kelistrikan dasar (baterai, pengisian, starter) dan AC kabin guna menjaga keandalan start pagi serta keselamatan/kebugaran pengemudi.</p>
  <details>
  <summary><h3>A. Pemeliharaan preventif sistem pengisian dan starter kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Memantau tegangan alternator, kekencangan sabuk (<em>belt</em>), dan kondisi terminal untuk mencegah kegagalan start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan gejala kerusakan baterai, alternator lemah, dan kebocoran arus (<em>parasitic draw</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Uji tegangan beban pengisian pada putaran kerja (tipikal 13,8–14,5 V untuk sistem 12V atau 27,6–29,0 V untuk 24V); pemeriksaan keausan sabuk <em>serpentine</em> dan <em>tensioner</em>; pembersihan korosi terminal aki.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan pengisian nominal $V_{\text{chg}}$; arus bocor diam (<em>parasitic draw</em>) maksimum $I_{\text{par}}$ (umumnya $\le 50$ mA untuk kendaraan niaga ringan tanpa perangkat <em>aftermarket</em> aktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pada setiap PM-B: (1) tegangan istirahat; (2) tegangan jatuh saat <em>cranking</em>; (3) tegangan pengisian dengan lampu dan AC menyala; (4) bersihkan dan lapisi terminal dengan pelindung korosi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem 24V terbaca 25,8 V saat mesin menyala dengan beban lampu dan AC aktif. Nilai ini di bawah batas sehat 27,6 V, menandakan alternator gagal mengisi optimal sehingga baterai akan habis di tengah rute malam. Latihan: Jika arus bocor diam terukur 0,25 A (250 mA) pada baterai 100 Ah, berapa lama teoritis hingga kapasitas baterai turun 50% (50 Ah)? Jawaban: $50 / 0{,}25 = 200$ jam ($\approx 8{,}3$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan internal gulungan stator/dioda alternator atau teori rangkaian listrik (milik Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.E dalam menekan gangguan <em>no-start</em> pagi hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti baterai baru berulang kali pada unit yang bermasalah tanpa menguji tegangan pengisian alternator dan arus bocor diam.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); FMCSA 49 CFR Part 396 (§396.3(a)).</p>
  </details>
  <details>
  <summary><h3>B. Perawatan sabuk penggerak (<em>belt</em>), puli, dan tensioner</h3></summary>
  <p><strong>Catatan:</strong> Mencegah putusnya sabuk di jalan raya yang melumpuhkan pengisian baterai, pompa air, dan <em>power steering</em> sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria inspeksi retak dan penggantian preventif sabuk sebelum putus.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan sabuk V dan <em>serpentine/multi-rib</em>; indikasi keausan (<em>glazing</em>, retak alur, tepi berserabut); pemeriksaan kelurusan puli (<em>alignment</em>) dan keausan <em>bearing tensioner</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas jumlah retak melintang per satuan panjang; batas usia/jarak penggantian preventif (misal 80.000–120.000 km sesuai spesifikasi OEM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi visual tiap PM-B menggunakan senter; dengarkan bunyi <em>chirp/squeal</em> saat start dingin; simpan sabuk baru cadangan hanya untuk pemulihan darurat jangka pendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk mengalami putus sabuk <em>serpentine</em> di jarak 95.000 km yang memicu <em>overheating</em> dan biaya derek + perbaikan Rp 6.500.000. Penggantian preventif pada PM-C 80.000 km hanya menelan biaya Rp 650.000. Latihan: Berapa rasio biaya korektif terhadap preventif pada kasus ini? Jawaban: $6.500.000 / 650.000 = 10\times$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan mekanika gesek sabuk atau desain puli industri.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan perawatan sistem pendingin di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sabuk baru terpasang di atas puli <em>tensioner</em> yang sudah miring atau <em>bearing</em>-nya macet.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); FMCSA 49 CFR Part 396 (§396.3(a)).</p>
  </details>
  <details>
  <summary><h3>C. Pemeliharaan AC kabin dan sistem ventilasi untuk keselamatan pengemudi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga suhu kabin dan kejelasan <em>defogger</em> kaca agar fokus pengemudi tidak menurun di iklim tropis/lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perawatan berkala kondensor, filter kabin, dan verifikasi tekanan refrigeran AC.</p>
  <h4>Poin bahasan</h4>
  <p>Pembersihan debu kisi kondensor depan; penggantian filter kabin (<em>cabin air filter</em>); pemeriksaan kebocoran selang refrigeran dan pengering (<em>receiver-drier</em>); hubungan kualitas kabin terhadap kelelahan pengemudi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu hembusan keluar ventilasi (<em>vent temperature</em>) sehat saat beban normal (umumnya 6–10 °C pada kabin sudah stabil); tekanan sisi rendah dan tinggi sesuai grafik suhu ambien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan kondensor dengan semprotan air bertekanan rendah saat PM-B; ganti filter kabin tiap 20.000–30.000 km (lebih cepat di rute berdebu); lakukan <em>leak test</em> sebelum isi ulang refrigeran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 40 pengemudi armada pengiriman tropis, keluhan AC kurang dingin mencapai 12 kejadian di kuartal panas. Inspeksi menunjukkan 9 unit hanya tersumbat debu pada kondensor dan filter kabin (biaya bersih Rp 150.000/unit) bukan kekurangan freon. Latihan: Berapa total biaya pembersihan dibanding pengisian ulang refrigeran penuh Rp 850.000/unit pada 9 unit tersebut? Jawaban: Rp 1.350.000 vs Rp 7.650.000 (hemat Rp 6.300.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain siklus termodinamika refrigerasi atau perancangan kompresor AC.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung aspek ergonomi dan keselamatan pengemudi pada Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah refrigeran terus-menerus pada sistem yang bocor tanpa mencari titik kebocoran dan mengganti <em>O-ring</em>.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); FMCSA 49 CFR Part 396 (§396.3(a)).</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan perangkat kelistrikan terhadap air, getaran, dan korosi jalan</h3></summary>
  <p><strong>Catatan:</strong> Menekan gangguan kelistrikan intermiten akibat kelembapan, pencucian bertekanan tinggi, dan gesekan kabel sasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi titik rawan abrasi <em>wiring harness</em> dan menerapkan standar penyegelan konektor sesuai rujukan SAE J1455.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak getaran jalan, suhu ekstrem, lumpur, dan pencucian uap/bertekanan tinggi pada konektor (<em>environmental factors</em> SAE J1455); pemasangan <em>loom</em>/pelindung kabel dan <em>grommet</em> pada lintasan tajam; penggunaan sambungan kedap air (<em>heat-shrink butt connector</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringkat proteksi debu/air (IP67/IP69K pada konektor eksterior); titik pengikatan kabel maksimum per jarak bentang sasis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit jalur kabel area sasis/trailer setiap PM-C: (1) pastikan tidak ada kabel menggantung atau bergesekan dengan baut/rangka; (2) hindari mengarahkan <em>pressure washer</em> langsung ke konektor sensor dan kotak sekring; (3) ganti selotip hitam biasa dengan <em>heat-shrink</em> berlem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 8 kasus lampu trailer mati mendadak disebabkan sambungan kabel yang hanya dililit selotip listrik dan kemasukan air hujan. Perbaikan ulang dengan konektor kedap air membutuhkan Rp 180.000/trailer namun menghentikan keluhan berulang sepanjang tahun. Latihan: Bila rata-rata gangguan lama menyita 1,5 jam perbaikan per kejadian, berapa jam kerja mekanik yang dihemat dari 8 kejadian tersebut? Jawaban: $8 \times 1{,}5 = 12$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian laboratorium lingkungan SAE J1455 untuk perancang komponen elektronik OEM.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pengurangan <em>repeat codes</em> kelistrikan di Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyemprot langsung bagian alternator, modul ECU, dan kotak relai dengan air bertekanan tinggi saat mencuci ruang mesin.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); FMCSA 49 CFR Part 396 (§396.3(a)).</p>
  </details>
  <details>
  <summary><h3>E. Manajemen sistem kelistrikan aksesoris (<em>aftermarket load</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan penambahan beban listrik tambahan seperti lampu kerja, pendingin makanan, GPS, atau kamera kabin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kecukupan margin kapasitas alternator terhadap total beban aksesoris tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko pembebanan berlebih akibat pemasangan aksesoris tanpa sekring khusus atau <em>relay</em>; perhitungan neraca arus dasar; aturan integrasi kabel tanpa mengupas <em>harness</em> pabrik utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas alternator $I_{\text{alt}}$ (A); beban standar kendaraan $I_{\text{std}}$ (A); beban aksesoris $I_{\text{acc}}$ (A); margin cadangan minimum $\ge 15\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total beban $I_{\text{tot}} = I_{\text{std}} + I_{\text{acc}}$. Pastikan $I_{\text{tot}} \le 0{,}85 \cdot I_{\text{alt}}$. Wajibkan pemasangan sekring terpisah sedekat mungkin dengan sumber daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk memakai alternator $I_{\text{alt}} = 100$ A dengan beban operasi malam standar $I_{\text{std}} = 65$ A. Batas aman beban total adalah $0{,}85 \times 100 = 85$ A, sehingga sisa kapasitas aksesoris maksimal $85 - 65 = 20$ A. Penambahan lampu sorot dan <em>inverter</em> sebesar 28 A akan menyebabkan defisit pengisian. Latihan: Jika tegangan sistem 12 V, berapa daya maksimum (Watt) untuk sisa kapasitas 20 A? Jawaban: $12 \times 20 = 240$ W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain <em>power electronics</em> atau konverter DC-DC kendaraan listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesehatan pengisian pada Bab 9.A dan mencegah korsleting kebakaran armada.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung beban daya tinggi langsung ke jalur kabel lampu rem atau pemantik rokok bawaan kabin.</p>
  <p><strong>Sumber:</strong> SAE J1455 (2017); FMCSA 49 CFR Part 396 (§396.3(a)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Inspeksi Keselamatan, DVIR, dan Kepatuhan Regulasi Jalan Raya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoperasionalkan sistem inspeksi berlapis dari pengemudi (<em>pre-trip/post-trip</em>) hingga inspeksi tahunan resmi serta retensi bukti hukum.</p>
  <details>
  <summary><h3>A. Pelaksanaan Driver Vehicle Inspection Report (DVIR) pre-trip dan post-trip</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan pengemudi sebagai lini deteksi pertama cacat keselamatan sebelum dan sesudah operasi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan siklus DVIR tertutup (catat → nilai → perbaiki → verifikasi) sesuai praktik 49 CFR §396.11.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pemeriksaan <em>pre-trip</em> (memastikan siap jalan) dan <em>post-trip</em> (melaporkan cacat untuk perbaikan malam hari); daftar komponen wajib periksa (rem servis/parkir, kemudi, lampu, ban, <em>coupling</em>, wiper, perlengkapan darurat); tanda tangan mekanik dan pengemudi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DVIR (<em>Driver Vehicle Inspection Report</em>); cacat <em>safety-sensitive</em> (wajib diperbaiki sebelum berangkat) vs non-kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus 4 langkah: (1) pengemudi mengisi DVIR akhir trip; (2) temuan kritis mengunci status `OOS`; (3) mekanik memperbaiki & menandatangani sertifikasi selesai; (4) pengemudi shift berikutnya membaca & memverifikasi perbaikan sebelum jalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu minggu (240 trip), armada mengumpulkan 240 DVIR: 210 bersih (<em>no defect</em>), 22 temuan ringan, dan 8 temuan keselamatan kritis (tingkat temuan kritis $8/240 = 3{,}33\%$). Latihan: Berapa persen kepatuhan pengisian jika hanya 228 dari 240 trip yang menyetor DVIR? Jawaban: $(228/240) \times 100\% = 95{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aplikasi perangkat lunak DVIR komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan peran RACI Bab 1.C dan status unit Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengemudi mencentang seluruh item "Baik" dalam 15 detik tanpa benar-benar turun mengelilingi kendaraan (<em>pencil whipping</em>).</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.9, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur inspeksi tahunan resmi dan uji berkala (KIR)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kalender pengujian kelaikan tahunan/semesteran agar seluruh unit legal beroperasi tanpa jeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa pra-uji dan mengelola masa retensi dokumen inspeksi resmi.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban inspeksi tahunan kendaraan komersial (FMCSA §396.17) dan masa berlaku uji berkala KIR 6 bulan di Indonesia (UU No. 22/2009); penyusunan berkas kendaraan (§396.3(b)); persiapan unit 2 minggu sebelum masa berlaku habis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masa retensi arsip inspeksi tahunan ($14$ bulan sejak tanggal laporan pada §396.17); jadwal pengingat H-30 dan H-14.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalender kepatuhan: (1) tandai tanggal kedaluwarsa tiap unit pada CMMS; (2) kirim peringatan H-30 ke perencana untuk slot pra-inspeksi internal; (3) laksanakan pengujian resmi pada H-7 agar tersedia penyangga perbaikan jika diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 36 unit memiliki uji berkala setiap 6 bulan ($36 \times 2 = 72$ uji/tahun). Jika 3 unit terlewat tanggal berlakunya, unit dilarang beroperasi dengan potensi denda serta kehilangan pendapatan Rp 2.500.000/hari/unit. Latihan: Berapa minimum bulan retensi arsip untuk 1 berkas inspeksi tahunan sesuai 49 CFR §396.17? Jawaban: 14 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur perizinan trayek angkutan penumpang/barang dari dinas perhubungan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan standar kepatuhan Bab 1.E dan pra-uji emisi Bab 8.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu tepat di hari kedaluwarsa untuk mendaftarkan uji berkala sehingga unit menganggur saat ada antrean di balai uji.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.9, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen inspeksi pinggir jalan (<em>roadside inspection</em>) dan koreksi temuan</h3></summary>
  <p><strong>Catatan:</strong> Menangani laporan pemeriksaan otoritas di jalan raya dan menutup sertifikasi perbaikan tepat waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memproses dokumen <em>roadside inspection</em> dan memastikan tenggat sertifikasi 15 hari serta retensi 12 bulan dipenuhi.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi pelanggaran <em>driver</em> vs <em>vehicle maintenance</em>; batas waktu penandatanganan sertifikasi perbaikan dan pengembalian salinan ke instansi (15 hari sesuai 49 CFR §396.9); kewajiban penyimpanan salinan di depot selama 12 bulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tenggat sertifikasi perbaikan $t_{\text{cert}} = 15$ hari; retensi arsip $t_{\text{ret,rs}} = 12$ bulan; <em>out-of-service rate</em> kendaraan (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tanggap cepat: (1) terima foto laporan dari pengemudi pada hari pemeriksaan; (2) jika berstatus `OOS`, perbaiki di tempat sebelum unit bergerak; (3) selesaikan perbaikan non-OOS dalam $<7$ hari; (4) kirim bukti sertifikasi sebelum hari ke-15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 inspeksi pinggir jalan dalam setahun, 2 unit mendapat status `OOS` karena masalah lampu dan kebocoran rem. <em>Vehicle OOS rate</em> adalah $(2/20) \times 100\% = 10\%$. Latihan: Bila 10 unit lain lulus tanpa catatan sama sekali, berapa rasio inspeksi bersih (<em>clean inspection rate</em>)? Jawaban: $(10/20) \times 100\% = 50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembelaan hukum sengketa tilang di pengadilan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan analisis akar masalah temuan berulang di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan lembar inspeksi di laci dasbor truk hingga hilang sehingga perusahaan melewati tenggat pelaporan 15 hari.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.9, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan kerja di bengkel armada (LOTO, dongkrak, dan penyangga)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi mekanik dari cedera serius saat bekerja di bawah kendaraan berat dan sistem bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan protokol penopang mekanis (<em>jack stands</em>) dan penguncian energi sebelum masuk ke kolong kendaraan.</p>
  <h4>Poin bahasan</h4>
  <p>Larangan keras bekerja di bawah kendaraan yang hanya ditopang dongkrak hidrolik; penggunaan <em>wheel chock</em> (ganjal ban); prosedur <em>Lockout-Tagout</em> (LOTO) saat bekerja di area kipas radiator, sabuk, atau suspensi udara; pembuangan tekanan tangki udara sebelum membuka saluran rem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas aman kerja (<em>Working Load Limit</em>/WLL) dongkrak dan <em>jack stand</em>; faktor keamanan penopang $\ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima aturan wajib kolong: (1) parkir di lantai datar & rem parkir aktif; (2) ganjal roda depan/belakang; (3) lepaskan kunci kontak/LOTO; (4) angkat di titik resmi rangka dan pasang <em>jack stand</em> berkekuatan memadai; (5) goyangkan ringan unit untuk uji stabilitas sebelum masuk kolong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk bermuatan kosong memiliki berat sumbu depan 4.500 kg (4,5 ton). Dua buah <em>jack stand</em> masing-masing berkapasitas 6 ton dipasang di bawah sumbu depan (kapasitas gabungan 12 ton), memberikan rasio keamanan $12 / 4{,}5 = 2{,}67$. Latihan: Apakah aman menggunakan 2 buah <em>jack stand</em> masing-masing 2 ton untuk sumbu seberat 4,5 ton? Jawaban: Tidak aman, karena kapasitas gabungan 4 ton < 4,5 ton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem K3 manufaktur pabrik besar (dibahas pada rumpun K3 dan Ergonomi Industri Buku 66–72).</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kesiapan bengkel aman di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Masuk ke kolong truk saat mesin masih hidup untuk mendengarkan bunyi kebocoran udara atau oli.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.9, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>E. Audit dokumentasi dan kesiapan arsip pemeliharaan (maintenance file)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh riwayat perawatan per unit tersusun kronologis dan siap diperiksa regulator atau calon pembeli unit bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit sampel acak kelengkapan berkas pemeliharaan armada.</p>
  <h4>Poin bahasan</h4>
  <p>Isi berkas induk tiap unit: identitas teknis (§396.3(b)), jadwal PM jatuh tempo, riwayat WO perbaikan/PM, laporan inspeksi tahunan & uji KIR, serta catatan recall/kampanye pabrikan; manfaat kelengkapan arsip terhadap nilai jual kembali (<em>resale value</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelengkapan arsip $C_{\text{doc}} = \frac{\text{Dokumen lengkap}}{\text{Total dokumen wajib}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sampel acak 20% armada setiap kuartal (minimal 5 unit); periksa 5 kategori dokumen wajib; terbitkan tindakan perbaikan dalam 7 hari bila skor $<95\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit kuartal memeriksa 10 unit masing-masing 5 dokumen wajib (total 50 dokumen). Ditemukan 3 dokumen WO belum dilampirkan tanda tangan pengesahan dan 1 laporan inspeksi tahunan belum dipindai. Maka $C_{\text{doc}} = (46/50) \times 100\% = 92{,}0\%$. Latihan: Berapa banyak dokumen yang wajib dipenuhi agar mencapai target minimum $96\%$ pada sampel 50 dokumen? Jawaban: $0{,}96 \times 50 = 48$ dokumen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penyimpanan arsip berbasis <em>blockchain</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan penilaian nilai jual kembali di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan faktur perbaikan hanya di folder akuntansi tanpa menautkannya ke nomor lambung unit di berkas pemeliharaan.</p>
  <p><strong>Sumber:</strong> FMCSA 49 CFR Part 396 (§396.3, §396.9, §396.11, §396.17); UU No. 22/2009 tentang LLAJ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pembentukan Biaya per Kilometer (Cost/km) dan Struktur TCO Armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen biaya tetap dan variabel kendaraan jalan raya serta metode penghitungan biaya per kilometer (<em>cost/km</em>) sebagai dasar penetapan tarif dan efisiensi operasi.</p>
  <details>
  <summary><h3>A. Pemisahan biaya tetap (fixed) vs biaya variabel (variable) armada</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh pos pengeluaran armada agar analisis utilisasi dan penetapan harga angkut tidak bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan pos biaya armada ke dalam kelompok tetap per tahun dan variabel per kilometer.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya tetap: depresiasi, asuransi, pajak kendaraan/STNK, uji KIR, bunga modal, gaji tetap pengemudi; biaya variabel: bahan bakar, ban, oli/filter PM, perbaikan korektif, tol; rujukan metodologi TCO Argonne National Laboratory (2021) dan U.S. DOE AFDC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tetap tahunan $C_F$ (Rp/tahun); biaya variabel per km $c_V$ (Rp/km); jarak tempuh tahunan $D$ (km/tahun); total biaya per km $c_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total biaya per km: $c_{\text{tot}} = \frac{C_F}{D} + c_V$. Semakin tinggi utilisasi $D$, semakin kecil beban biaya tetap per kilometer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk memiliki biaya tetap $C_F = \text{Rp } 240.000.000$/tahun dan biaya variabel $c_V = \text{Rp } 4.500$/km. Pada $D = 80.000$ km/tahun: $c_{\text{tot}} = \frac{240.000.000}{80.000} + 4.500 = 3.000 + 4.500 = \text{Rp } 7.500$/km. Latihan: Jika utilisasi naik menjadi $D = 120.000$ km/tahun, berapa $c_{\text{tot}}$ baru? Jawaban: $2.000 + 4.500 = \text{Rp } 6.500$/km (turun Rp 1.000/km).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaporan pajak korporat, skema leasing akuntansi PSAK, atau pemodelan depresiasi fiskal mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan input biaya BBM dan ban dari Bab 5 serta menjadi dasar Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya asuransi dan pajak tahunan sebagai biaya variabel per kilometer sehingga terlihat seolah-olah bisa dihilangkan saat unit diam.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan biaya pemeliharaan dan perbaikan per km (CPK M&R)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi murni tim bengkel dan kesehatan armada melalui biaya pemeliharaan dan perbaikan per km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan CPK pemeliharaan dari bahan bakar dan ban agar kinerja bengkel mudah dibandingkan antar-unit.</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan M&R (<em>Maintenance & Repair</em>): suku cadang PM/CM, oli/cairan, jam kerja mekanik internal, dan faktur bengkel eksternal; normalisasi lintas kelas kendaraan (LCV vs truk sedang vs truk berat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya M&R tahunan $C_{\text{MR}}$ (Rp/tahun); jarak tempuh $D$ (km/tahun); $\text{CPK}_{\text{MR}} = C_{\text{MR}} / D$ (Rp/km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{CPK}_{\text{MR}}$ bulanan dan <em>rolling 12-month</em> untuk meredam lonjakan sesaat akibat penggantian komponen besar (seperti kopling atau ban).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 10 truk berat menempuh total $D = 1.000.000$ km/tahun dengan pengeluaran M&R total $C_{\text{MR}} = \text{Rp } 950.000.000$. Maka $\text{CPK}_{\text{MR}} = \text{Rp } 950$/km. Jika dibandingkan model truk serupa pada <em>benchmark</em> Rp 800/km, terdapat potensi efisiensi Rp 150/km ($\text{Rp } 150.000.000$/tahun). Latihan: Bila satu unit menempuh 90.000 km dengan biaya M&R Rp 108.000.000, berapa $\text{CPK}_{\text{MR}}$ unit tersebut? Jawaban: $\text{Rp } 1.200$/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan tarif angkutan logistik pasar atau margin keuntungan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 13 (KPI biaya) dan Bab 15 (investigasi unit boros biaya).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat biaya suku cadang yang dibeli dari luar tanpa membebankan biaya jam kerja mekanik internal.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>C. Dampak utilisasi rendah terhadap lonjakan biaya per kilometer</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kendaraan jarang dipakai tetap menjadi beban finansial tinggi pada neraca armada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi unit <em>underutilized</em> yang sebaiknya direlokasi atau dilepas (<em>right-sizing</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Kurva hiperbolik $C_F / D$; definisi ambang utilisasi minimum per kelas kendaraan; opsi <em>pooling</em> atau sewa jangka pendek untuk kebutuhan musiman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio utilisasi aktual terhadap target $U = D_{\text{act}} / D_{\text{target}}$; biaya tetap per km pada kondisi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_F / D_{\text{act}}$ setiap akhir semester; tandai unit dengan $U < 60\%$ untuk dievaluasi kemungkinan penggabungan rute atau pelepasan aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua mobil niaga sama-sama memiliki $C_F = \text{Rp } 90.000.000$/tahun. Unit 1 menempuh 60.000 km/tahun ($C_F/D = \text{Rp } 1.500$/km), sedangkan Unit 2 hanya 15.000 km/tahun ($C_F/D = \text{Rp } 6.000$/km, empat kali lebih mahal). Latihan: Berapa kilometer minimum agar beban biaya tetap tidak melebihi Rp 2.000/km? Jawaban: $90.000.000 / 2.000 = 45.000$ km/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi kontrak sewa harian/bulanan pihak ketiga secara hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keputusan <em>spare fleet ratio</em> pada Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan kendaraan cadangan tua berbiaya pajak dan asuransi tinggi hanya karena "suatu saat mungkin dibutuhkan".</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>D. Alokasi biaya tidak langsung (<em>overhead</em>) bengkel armada</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tarif jam kerja mekanik <em>fully loaded</em> agar perbandingan biaya internal dan bengkel luar berlangsung adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tarif per jam bengkel internal (<em>shop labor rate</em>) yang mencakup <em>overhead</em> operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen tarif mekanik: upah dasar + tunjangan/lembur + <em>overhead</em> fasilitas (listrik, sewa, kalibrasi alat, perangkat lunak CMMS) dibagi total jam <em>billable</em> produktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya bengkel tahunan $C_{\text{shop}}$ (tanpa suku cadang); total jam produktif terjual ke WO $H_{\text{bill}}$; tarif jam kerja $r_{\text{lab}} = C_{\text{shop}} / H_{\text{bill}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penyebut memakai jam produktif yang benar-benar dibebankan ke WO (umumnya 70–80% dari jam hadir), bukan jam kerja kotor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bengkel internal memiliki gaji + tunjangan 4 mekanik Rp 480.000.000/tahun serta <em>overhead</em> gedung/alat Rp 240.000.000/tahun ($C_{\text{shop}} = \text{Rp } 720.000.000$). Total jam produktif tercatat $H_{\text{bill}} = 6.000$ jam/tahun. Maka $r_{\text{lab}} = 720.000.000 / 6.000 = \text{Rp } 120.000$/jam. Latihan: Bila satu WO PM-B memakan 3,5 jam mekanik, berapa biaya tenaga kerja yang wajib dibebankan? Jawaban: $3{,}5 \times 120.000 = \text{Rp } 420.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi biaya pabrik manufaktur (<em>activity-based costing</em> lintas departemen).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan akurasi perbandingan <em>in-house</em> vs <em>outsource</em> pada Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tarif bengkel luar (yang sudah mencakup <em>overhead</em> dan laba) hanya dengan gaji pokok mekanik internal.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi biaya WO terhadap buku besar keuangan (GL)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari selisih antara laporan biaya dari tim pemeliharaan (CMMS) dan pembukuan departemen keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjalankan rekonsiliasi bulanan untuk menemukan biaya perawatan yang luput tercatat pada WO.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber selisih umum: pembelian darurat tunai di jalan (<em>petty cash</em>), faktur bengkel luar yang belum dimasukkan ke CMMS, selisih stok gudang (<em>shrinkage</em>), dan beda waktu pencatatan (<em>accrual</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya CMMS $C_{\text{CMMS}}$; total biaya <em>General Ledger</em> $C_{\text{GL}}$; varians rekonsiliasi $V_r = \frac{|C_{\text{GL}} - C_{\text{CMMS}}|}{C_{\text{GL}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Targetkan varians $V_r < 3\%$ setiap tutup buku bulanan; telusuri setiap transaksi GL $> \text{Rp } 1.000.000$ yang belum memiliki nomor WO padanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tutup buku Oktober, $C_{\text{GL}} = \text{Rp } 150.000.000$ sementara $C_{\text{CMMS}} = \text{Rp } 138.000.000$. Varians sebesar $V_r = \frac{12.000.000}{150.000.000} \times 100\% = 8{,}0\%$ (melewati batas 3%). Penelusuran menemukan faktur vulkanisir ban Rp 12.000.000 belum diinput ke CMMS. Latihan: Berapa batas maksimum selisih rupiah yang dapat diterima untuk $V_r < 3\%$ pada $C_{\text{GL}} = \text{Rp } 200.000.000$? Jawaban: $< \text{Rp } 6.000.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit keuangan eksternal atau standar akuntansi internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan angka biaya pada Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat keputusan penggantian armada hanya dari data CMMS parsial tanpa mencocokkannya dengan catatan pengeluaran aktual keuangan.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC Vehicle Cost Calculator Methodology.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penganggaran Pemeliharaan, Pengendalian Suku Cadang, dan Kontrak Vendor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonversi rencana aktivitas PM dan proyeksi umur armada menjadi anggaran tahunan yang realistis serta mengatur pengadaan suku cadang utama.</p>
  <details>
  <summary><h3>A. Penyusunan anggaran pemeliharaan berbasis aktivitas (driver-based budget)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung anggaran tahunan berdasarkan proyeksi kilometer dan umur armada, bukan sekadar menaikkan angka tahun lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun anggaran M&R tahunan yang memisahkan PM terjadwal, korektif terduga, ban, dan <em>major overhaul</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan <em>zero-based/driver-based</em> (jumlah unit × proyeksi km × biaya standar per km + daftar komponen besar jatuh tempo); cadangan kontingensi untuk kerusakan tak terduga (umumnya 5–10% dari pos korektif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran PM $B_{\text{PM}}$; anggaran korektif $B_{\text{CM}}$; anggaran ban $B_T$; cadangan <em>overhaul</em> $B_O$; total anggaran $B_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap pos berdasarkan volume kilometer masing-masing kelompok umur unit (armada baru di bawah garansi vs armada >5 tahun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada 20 truk menempuh 100.000 km/unit/tahun (total 2.000.000 km). Biaya standar: PM Rp 250/km, korektif Rp 350/km, ban Rp 200/km, plus 2 unit dijadwalkan <em>overhaul</em> kopling/suspensi masing-masing Rp 25.000.000. Maka $B_{\text{PM}} = \text{Rp } 500\text{ jt}$, $B_{\text{CM}} = \text{Rp } 700\text{ jt}$, $B_T = \text{Rp } 400\text{ jt}$, $B_O = \text{Rp } 50\text{ jt}$; total $B_{\text{tot}} = \text{Rp } 1.650.000.000$. Latihan: Bila rata-rata jarak tempuh tahun depan naik 10%, berapa anggaran PM baru? Jawaban: $\text{Rp } 550.000.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penganggaran belanja modal (CapEx) pembelian unit baru secara korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur analisis varians bulanan pada Bab 12.B dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggarkan biaya perawatan armada berusia 6 tahun sama persis dengan saat armada masih dalam masa garansi pabrik.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>B. Analisis varians anggaran dan rasio biaya PM terhadap biaya korektif</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah pembengkakan biaya berasal dari lonjakan volume operasi atau penurunan efisiensi perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan varians volume (kilometer) dari varians tarif/efisiensi (Rp/km) serta menghitung rasio PM:CM.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan varians volume vs efisiensi; rasio sehat pengeluaran biaya PM terhadap total M&R (umumnya makin tinggi porsi PM terencana, makin terkendali biaya darurat); pelacakan <em>unplanned repair spend</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengeluaran terencana $R_{\text{plan}} = \frac{C_{\text{PM}}}{C_{\text{PM}} + C_{\text{CM}}} \times 100\%$; varians total $V = C_{\text{act}} - B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila anggaran bulanan terlampaui $>5\%$, hitung terlebih dahulu anggaran fleksibel $B_{\text{flex}} = D_{\text{act}} \times c_{\text{std}}$. Selisih $C_{\text{act}} - B_{\text{flex}}$ menunjukkan varians efisiensi murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Anggaran bulanan ditetapkan Rp 100.000.000 untuk target 100.000 km (tarif standar Rp 1.000/km). Realisasi: 115.000 km dengan biaya Rp 118.000.000. Maka $B_{\text{flex}} = \text{Rp } 115.000.000$. Dari total varians Rp 18.000.000, sebesar Rp 15.000.000 adalah varians volume dan hanya Rp 3.000.000 (2,6%) adalah varians efisiensi murni. Latihan: Jika $C_{\text{PM}} = \text{Rp } 45\text{ jt}$ dan $C_{\text{CM}} = \text{Rp } 55\text{ jt}$, berapa rasio $R_{\text{plan}}$? Jawaban: $45\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis varians laporan laba rugi perusahaan secara makro.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan penyelidikan akar masalah di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memangkas anggaran PM ketika biaya korektif membengkak sehingga memicu kerusakan lebih parah di kuartal berikutnya.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian stok suku cadang kritis dan klasifikasi ABC-VED</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suku cadang apa yang wajib tersedia di gudang depot guna mencegah <em>downtime</em> panjang tanpa menumpuk modal mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan nilai konsumsi (ABC) dengan tingkat kekritisan keselamatan/operasi (VED) dalam penentuan stok.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi ABC (nilai penggunaan tahunan) dan VED (<em>Vital, Essential, Desirable</em>); penetapan <em>reorder point</em> (ROP) sederhana berdasarkan waktu tunggu pemasok (<em>lead time</em>) dan stok pengaman (<em>safety stock</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemakaian harian rata-rata $d_u$ (unit/hari); <em>lead time</em> $L$ (hari); <em>safety stock</em> $SS$; titik pesan ulang $\text{ROP} = d_u \cdot L + SS$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan stok pengaman lebih ketat untuk suku cadang kelas `V` (<em>Vital</em> bagi keselamatan/operasi, misal kampas rem, filter solar, relay utama); terapkan pemesanan <em>on-demand</em> untuk suku cadang kelas `CD` (<em>low value, desirable</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel menggunakan filter oli rata-rata $d_u = 2$ buah/hari, <em>lead time</em> pemasok $L = 5$ hari, dan stok pengaman $SS = 6$ buah. Maka titik pesan ulang $\text{ROP} = (2 \times 5) + 6 = 16$ buah. Latihan: Jika pemasok terlambat sehingga $L$ naik menjadi 8 hari, berapa nilai ROP baru yang aman? Jawaban: $(2 \times 8) + 6 = 22$ buah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan perangkat lunak WMS atau optimasi multi-echelon tingkat rantai pasok nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan <em>kitting</em> pada Bab 3.D dan penurunan MTTR pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran gudang untuk suku cadang mahal yang jarang rusak sementara filter PM harian sering kehabisan stok.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi kinerja vendor suku cadang dan bengkel mitra (SLA)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kepatuhan waktu kirim, ketepatan harga, dan mutu garansi pengerjaan bengkel pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kartu skor (<em>scorecard</em>) vendor suku cadang dan bengkel eksternal berbasis data objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik SLA: <em>On-Time In-Full</em> (OTIF) pemasok suku cadang; <em>turnaround time</em> (TAT) bengkel luar; rasio klaim garansi/<em>rework</em>; perbandingan harga pasar tahunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{OTIF} = \frac{\text{Pesanan tepat waktu \& lengkap}}{\text{Total pesanan}} \times 100\%$; rata-rata waktu selesai bengkel luar (hari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pemasok utama setiap kuartal dengan bobot 40% mutu/garansi, 30% ketepatan waktu (OTIF/TAT), dan 30% harga; alihkan sebagian volume bila skor $<75\%$ selama dua kuartal berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasok A mengirim 40 pesanan suku cadang dalam satu kuartal, di mana 34 tepat waktu dan lengkap ($\text{OTIF} = 85\%$). Pemasok B mengirim 40 pesanan dengan 38 tepat waktu dan lengkap ($\text{OTIF} = 95\%$). Latihan: Berapa selisih jumlah keterlambatan antara Pemasok A dan Pemasok B? Jawaban: $6 - 2 = 4$ pesanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses tender hukum pengadaan publik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan <em>outsource</em> di Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih vendor suku cadang termurah semata tanpa menghitung kerugian <em>downtime</em> akibat keterlambatan kirim atau komponen palsu.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; ISO 55001:2014.</p>
  </details>
  <details>
  <summary><h3>E. Kebijakan suku cadang OEM vs aftermarket berkualitas setara</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan teknis pemilihan suku cadang asli pabrikan versus alternatif <em>aftermarket</em> berdasarkan tingkat risiko sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan sistem kendaraan yang wajib memakai OEM dari komponen yang aman memakai <em>aftermarket</em> terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Zona wajib OEM/Tier-1 (komponen keselamatan rem/kemudi, sensor manajemen mesin kritis, <em>seal</em> internal transmisi); zona <em>aftermarket</em> teruji (filter udara kabin, bohlam, wiper, bodi minor); uji coba terukur (<em>pilot test</em>) sebelum adopsi massal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya per kilometer komponen $c_{\text{part}} = P / L$ (Rp/km), dengan $P$ harga beli dan $L$ umur pakai aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan $c_{\text{part}}$, bukan harga beli satuan $P$. Sebuah suku cadang lebih murah 30% tetapi berumur 50% lebih pendek sebenarnya jauh lebih mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter bahan bakar OEM berharga Rp 300.000 dengan umur aman 20.000 km ($c_{\text{part}} = \text{Rp } 15$/km). Filter murah tanpa merek berharga Rp 180.000 tetapi harus diganti tiap 10.000 km ($c_{\text{part}} = \text{Rp } 18$/km), belum termasuk tambahan jam kerja mekanik dan risiko injektor rusak. Latihan: Berapa biaya per km jika <em>aftermarket</em> Tier-1 berharga Rp 240.000 dan terbukti tahan 20.000 km? Jawaban: $\text{Rp } 12$/km (hemat 20% dibanding OEM).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji metalurgi keaslian suku cadang di laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menekan biaya variabel M&R pada Bab 11.B tanpa mengorbankan keselamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli kampas rem dan selang hidrolik berharga sangat murah tanpa sertifikasi mutu untuk menghemat anggaran bulanan.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; ISO 55001:2014.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: KPI Ketersediaan Armada: Availability, MTBF, dan MTTR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan formula baku, aturan pencatatan jam, dan cara membaca indikator ketersediaan armada sesuai rujukan ISO 55001 dan EN 15341.</p>
  <details>
  <summary><h3>A. Ketersediaan inheren ($A_i$) vs ketersediaan operasional ($A_o$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketersediaan murni peralatan dari ketersediaan nyata yang dialami departemen operasi/pengiriman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan membedakan $A_i$ dan $A_o$ dengan konsisten menggunakan aturan jam yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan mendasar: $A_i$ hanya menghitung perbaikan aktif korektif (mengabaikan PM dan waktu tunggu suku cadang); $A_o$ mencakup seluruh kehilangan waktu (PM, korektif, tunggu suku cadang, administrasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{MTBF}$ (jam); $\text{MTTR}$ (jam perbaikan aktif); $\text{MDT}$ (<em>mean downtime</em> total per kejadian termasuk tunggu); $T_{\text{req}}$ (jam wajib operasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A_i = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%$ dan $A_o = \frac{T_{\text{req}} - T_{\text{down,tot}}}{T_{\text{req}}} \times 100\%$. Laporkan keduanya berdampingan agar terlihat jelas apakah masalah ada di keandalan unit atau di kelambatan logistik bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk dijadwalkan beroperasi $T_{\text{req}} = 600$ jam/bulan, mengalami 2 kali kerusakan mendadak dengan waktu perbaikan aktif masing-masing 3 jam (total 6 jam) serta waktu tunggu suku cadang 12 jam (total korektif 18 jam), ditambah PM terjadwal 6 jam. Waktu operasi nyata: $600 - 24 = 576$ jam. Maka $\text{MTBF} = 576/2 = 288$ jam, $\text{MTTR} = 6/2 = 3$ jam. Diperoleh $A_i = \frac{288}{288 + 3} = 98{,}97\%$, sedangkan $A_o = \frac{576}{600} = 96{,}00\%$. Latihan: Jika waktu tunggu suku cadang dipangkas dari 12 jam menjadi 0 jam, berapa $A_o$ baru? Jawaban: $(600 - 12)/600 = 98{,}00\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model ketersediaan <em>achieved</em> ($A_a$) untuk sistem militer/penerbangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung target armada Bab 1.B dengan ukuran <em>spare fleet</em> Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka $A_i$ kepada manajemen operasi sebagai bukti bahwa armada hampir 99% siap jalan padahal truk sering tertahan menunggu suku cadang.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan MTBF berbasis jam operasi dan jarak antar-kegagalan (MDBF)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keandalan armada jalan raya baik dalam basis jam operasi maupun kilometer tempuh (<em>Mean Distance Between Failures</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MTBF dan MDBF serta memahami aturan pengecualian kejadian kegagalan yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kegagalan yang dihitung (<em>qualifying failure</em>): penghentian tidak terencana yang mengharuskan perbaikan sebelum unit dapat melanjutkan tugas; perbandingan MTBF (jam) vs MDBF (km) untuk truk jarak jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jam operasi aktual $T_{\text{op}}$; total jarak operasi $D_{\text{op}}$ (km); jumlah kegagalan $N_f$; $\text{MTBF} = T_{\text{op}}/N_f$; $\text{MDBF} = D_{\text{op}}/N_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan definisi tunggal <em>qualifying failure</em> sebelum membandingkan antar-bulan; apabila $N_f = 0$, laporkan jam eksposur beserta jumlah kegagalan nol (jangan membagi dengan nol).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sub-armada 10 truk menempuh total $D_{\text{op}} = 100.000$ km ($T_{\text{op}} = 2.000$ jam) dalam satu bulan dan mengalami $N_f = 4$ kerusakan mendadak. Maka $\text{MTBF} = 2.000/4 = 500$ jam dan $\text{MDBF} = 100.000/4 = 25.000$ km. Latihan: Jika jumlah kerusakan turun menjadi 2 pada jarak tempuh sama, berapa MDBF baru? Jawaban: $100.000 / 2 = 50.000$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan probabilistik distribusi Weibull mendalam (ranah Teknik Keandalan Buku 01–10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi tren keandalan di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kecelakaan lalu lintas atau ban tertusuk paku sebagai kegagalan keandalan mekanis saat menilai performa PM.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi MTTR dan Mean Downtime (MDT) untuk menemukan hambatan bengkel</h3></summary>
  <p><strong>Catatan:</strong> Memecah total waktu henti perbaikan menjadi fase diagnosis, tunggu suku cadang, perbaikan aktif, dan uji pelepasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi komponen waktu perbaikan mana yang menyumbang porsi terbesar terhadap keterlambatan rilis unit.</p>
  <h4>Poin bahasan</h4>
  <p>Empat fase pemulihan: <em>diagnostic time</em>, <em>parts/approval wait</em>, <em>active wrench time</em>, dan <em>inspection/release time</em>; selisih antara MTTR (aktif) dan MDT (total).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu henti perbaikan $T_{\text{mdt}}$ (jam); waktu perbaikan aktif $T_{\text{act}}$ (jam); jumlah perbaikan selesai $N_r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{MTTR} = T_{\text{act}} / N_r$ dan $\text{MDT} = T_{\text{mdt}} / N_r$. Bila $\text{MDT} / \text{MTTR} > 2{,}0$, masalah utama ada pada logistik suku cadang atau birokrasi persetujuan, bukan kecepatan tangan mekanik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu truk mogok membutuhkan 1 jam diagnosis, 8 jam tunggu persetujuan PO dan kirim suku cadang, 2,5 jam bongkar-pasang, dan 0,5 jam uji jalan. Maka waktu aktif = $4{,}0$ jam (diagnosis+kerja+uji), sedangkan total <em>downtime</em> = $12{,}0$ jam (rasio $12/4{,}0 = 3{,}0\times$). Latihan: Jika persetujuan PO dipercepat sehingga tunggu turun jadi 2 jam, berapa persen penurunan total <em>downtime</em>? Jawaban: $6 / 12 \times 100\% = 50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas studi waktu-dan-gerak (<em>time-and-motion study</em>) pergerakan mekanik di bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan manfaat <em>kitting</em> di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan mekanik agar bekerja lebih cepat (mengorbankan mutu) saat 70% waktu henti justru habis menunggu tanda tangan pembelian suku cadang.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
  <details>
  <summary><h3>D. Tingkat pemanfaatan (<em>utilization</em>) vs ketersediaan (<em>availability</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan antara unit siap pakai (<em>available</em>) dan unit yang benar-benar digunakan oleh operasi (<em>utilized</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi apakah kekurangan armada disebabkan kinerja bengkel buruk atau penjadwalan rute yang tidak efisien.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks 4 kuadran: tersedia tinggi & utilisasi tinggi (ideal); tersedia tinggi & utilisasi rendah (kelebihan unit/permintaan kurang); tersedia rendah (masalah perawatan); utilisasi melebihi kapasitas aman (risiko PM terlewati).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio utilisasi $U = \frac{T_{\text{used}}}{T_{\text{avail}}} \times 100\%$, dengan $T_{\text{avail}} = T_{\text{req}} - T_{\text{down}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A_o$ dan $U$ secara terpisah agar tim bengkel bertanggung jawab atas $A_o$ sementara tim operasi/komersial bertanggung jawab atas $U$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam sebulan ($T_{\text{req}} = 500$ jam), truk siap pakai selama $T_{\text{avail}} = 460$ jam ($A_o = 92\%$), tetapi hanya ditugaskan beroperasi $T_{\text{used}} = 345$ jam. Maka $U = (345/460) \times 100\% = 75{,}0\%$. Latihan: Jika operasi berhasil menaikkan $T_{\text{used}}$ menjadi 414 jam tanpa mengubah waktu henti bengkel, berapa $U$ baru? Jawaban: $(414/460) \times 100\% = 90{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran komersial untuk mencari muatan balik (<em>backhaul</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis utilisasi rendah pada Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan bengkel atas rendahnya pendapatan armada padahal ketersediaan unit sudah >95% dan truk hanya menganggur menunggu muatan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
  <details>
  <summary><h3>E. Hierarki papan skor KPI (Leading vs Lagging Indicators)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan indikator prediktif harian (<em>leading</em>) dari indikator hasil bulanan (<em>lagging</em>) dalam laporan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dasbor KPI armada berisi kombinasi seimbang antara indikator pemicu dan hasil.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator <em>leading</em>: <em>PM Compliance</em> (%), <em>DVIR submission rate</em> (%), <em>ready backlog</em> (minggu), <em>kitting rate</em> (%); indikator <em>lagging</em>: <em>Availability</em> ($A_o$), <em>Cost/km</em>, <em>roadside breakdowns</em>, <em>vehicle OOS rate</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target <em>benchmark</em> indikatif (<em>leading</em>): $C_{\text{PM}} \ge 95\%$, <em>kitting</em> $\ge 90\%$; (<em>lagging</em>): $A_o \ge 92\%$, <em>comeback</em> $<3\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau indikator <em>leading</em> dalam rapat operasional mingguan untuk koreksi cepat; tinjau indikator <em>lagging</em> dalam evaluasi bulanan bersama direksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat <em>PM Compliance</em> turun dari 95% ke 82% di bulan Januari (<em>leading</em>), <em>roadside breakdown</em> baru melonjak di bulan Maret (<em>lagging</em>). Menindak penurunan indikator <em>leading</em> lebih awal mencegah krisis dua bulan kemudian. Latihan: Kelompokkan metrik berikut ke <em>leading</em> atau <em>lagging</em>: (a) <em>Cost/km</em>, (b) <em>Kepatuhan DVIR</em>, (c) <em>MTTR</em>. Jawaban: (a) <em>lagging</em>, (b) <em>leading</em>, (c) <em>lagging</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan visualisasi <em>Business Intelligence</em> (BI) tingkat pemrograman SQL/DAX.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan KPI dari Bab 2, 3, 7, 10, dan 11 dalam satu kerangka tata kelola.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau <em>availability</em> dan biaya akhir bulan tanpa pernah melacak apakah jadwal PM benar-benar ditepati.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
  <details>
  <summary><h3>F. Normalisasi KPI lintas sub-armada dan pencegahan distorsi metrik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perbandingan tidak adil antara armada baru rute tol dengan armada tua rute ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat perbandingan <em>apples-to-apples</em> menggunakan pengelompokan kohort umur dan siklus tugas.</p>
  <h4>Poin bahasan</h4>
  <p>Segmentasi berdasarkan kelas GVWR, umur kendaraan (0–2, 3–5, >5 tahun), dan keparahan rute; bahaya <em>Goodhart's Law</em> ketika bonus mekanik dikaitkan langsung pada satu angka KPI tanpa penyeimbang mutu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>KPI dinormalisasi per kelompok kohort; pasangan KPI penyeimbang (misal <em>PM Compliance</em> vs <em>Repeat Repair Rate</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan setiap tabel KPI dengan minimal dua dimensi (kohort umur dan kelas kendaraan) serta pasangkan indikator kecepatan dengan indikator kualitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cabang A mengoperasikan truk baru (rata-rata 1,5 tahun) dengan $\text{CPK}_{\text{MR}} = \text{Rp } 550$/km, sedangkan Cabang B mengoperasikan truk tua (rata-rata 6,5 tahun) dengan $\text{CPK}_{\text{MR}} = \text{Rp } 1.050$/km. Menyimpulkan Cabang B buruk tanpa mempertimbangkan umur adalah keliru. Latihan: Sebutkan 1 indikator penyeimbang yang wajib dipasangkan jika teknisi diberi target mempercepat waktu servis PM. Jawaban: <em>Repeat repair rate</em> atau <em>roadside breakdown</em> dalam 30 hari pasca-PM.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain skema bonus SDM berbasis kompensasi eksekutif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka KPI Bab 13 sebelum masuk ke analisis mendalam <em>downtime</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghukum manajer bengkel atas kenaikan biaya per km pada unit yang sudah melewati umur ekonomisnya.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019 (NF EN 15341+A1:2022).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Downtime dan Kerugian Ekonomi Armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi jenis-jenis <em>downtime</em>, metode penghitungan biaya peluang kehilangan pendapatan, dan strategi pemangkasan waktu henti tak terencana.</p>
  <details>
  <summary><h3>A. Taksonomi downtime: terjadwal, tidak terjadwal, tunggu suku cadang, dan kecelakaan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab <em>downtime</em> agar tindakan perbaikan tepat sasaran ke unit penanggung jawab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan setiap jam henti kendaraan ke dalam kategori kode penyebab yang saling lepas (<em>mutually exclusive</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Empat kelompok utama: <em>planned PM/KIR</em>, <em>unplanned mechanical breakdown</em>, <em>parts/approval/bay wait</em>, dan <em>accident/external</em>; aturan tidak menghitung ganda saat PM dikerjakan bersamaan dengan perbaikan korektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total <em>downtime</em> $T_d = T_{\text{plan}} + T_{\text{mech}} + T_{\text{wait}} + T_{\text{ext}}$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat waktu mulai (<em>check-in</em>) hingga waktu selesai (<em>ready-to-dispatch</em>) dengan pemisah status tiap kali unit berpindah dari tunggu suku cadang ke pengerjaan aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu armada mencatat total 400 jam henti dalam sebulan: 120 jam PM terjadwal, 100 jam perbaikan mekanis aktif, 140 jam tunggu suku cadang, dan 40 jam perbaikan kecelakaan. Porsi terbesar justru waktu tunggu ($140/400 = 35\%$). Latihan: Jika waktu tunggu dipangkas separuhnya, berapa persen total <em>downtime</em> armada berkurang? Jawaban: $70 / 400 \times 100\% = 17{,}5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur klaim asuransi tabrakan lalu lintas.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan struktur status armada Bab 4.E dan KPI Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan semua jam kendaraan di bengkel ke dalam satu angka "<em>downtime</em>" tanpa memisahkan PM terjadwal dari kerusakan mendadak.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung biaya langsung vs biaya peluang (opportunity cost) per hari downtime</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak finansial nyata setiap hari truk tidak beroperasi di luar tagihan bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung total kerugian ekonomi harian armada akibat kerusakan mendadak.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya langsung (suku cadang, jasa derek, lembur mekanik, sewa truk pengganti); biaya tidak langsung/peluang (margin kontribusi pengiriman hilang, penalti keterlambatan SLA, biaya tetap harian yang tetap berjalan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tetap harian $c_{F,d} = C_F / 365$; margin hilang harian $m_d$; biaya sewa pengganti $c_{\text{rent}}$; total kerugian harian $L_d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $L_d = c_{F,d} + \min(c_{\text{rent}}, m_d + \text{penalti})$ (pilih biaya sewa pengganti bila truk benar-benar disewa untuk menutup pengiriman, agar tidak menghitung ganda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk memiliki biaya tetap $C_F = \text{Rp } 219.000.000$/tahun ($c_{F,d} = \text{Rp } 600.000$/hari). Untuk mengganti truk yang mogok selama 3 hari, perusahaan menyewa truk luar seharga Rp 1.800.000/hari. Kerugian total <em>downtime</em> 3 hari (di luar biaya bengkel) adalah $3 \times (600.000 + 1.800.000) = \text{Rp } 7.200.000$. Latihan: Jika sewa pengganti Rp 1.500.000/hari dan <em>downtime</em> berlangsung 4 hari, berapa total biaya tetap + sewa? Jawaban: $4 \times (600.000 + 1.500.000) = \text{Rp } 8.400.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas valuasi kerugian reputasi merek jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjustifikasi investasi suku cadang kritis Bab 12.C dan <em>kitting</em> Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap biaya menganggurnya satu truk hanya sebatas nilai faktur suku cadang yang diganti.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>C. Analisis beban kerja bengkel malam (<em>shift 2</em>) untuk menekan downtime siang</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan jadwal PM dan perbaikan ringan ke luar jam puncak pengiriman guna meningkatkan ketersediaan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kelayakan finansial pembukaan <em>shift</em> malam atau akhir pekan dibandingkan kerugian <em>downtime</em> siang.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan premi lembur/<em>shift</em> malam terhadap jam operasi siang yang berhasil diselamatkan; jenis pekerjaan cocok untuk <em>shift</em> malam (PM-A/B, penggantian lampu, ban, inspeksi DVIR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tambahan <em>shift</em> malam per bulan $\Delta C_{\text{shift}}$; nilai jam operasi siang yang dipulihkan $S_{\text{day}}$; rasio manfaat-biaya $\text{BCR} = S_{\text{day}} / \Delta C_{\text{shift}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji coba <em>shift</em> malam bila lebih dari 30% kendaraan kembali ke depot pada pukul 18.00–05.00 dan kerugian <em>downtime</em> siang melampaui biaya premi tenaga kerja malam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membuka 1 tim kecil (2 mekanik) <em>shift</em> malam menambah biaya Rp 12.000.000/bulan. Kebijakan ini memindahkan 20 PM-B per bulan ke malam hari, memulihkan 20 hari-truk produktif (margin Rp 1.500.000/hari = Rp 30.000.000/bulan). Maka $\text{BCR} = 30.000.000 / 12.000.000 = 2{,}5\times$. Latihan: Pada berapa hari-truk yang dipulihkan <em>shift</em> malam tersebut mencapai titik impas? Jawaban: $12.000.000 / 1.500.000 = 8$ hari-truk/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum ketenagakerjaan mengenai batas jam lembur.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan optimalisasi kapasitas Bab 3 untuk meningkatkan $A_o$ Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>shift</em> malam penuh tanpa menyiapkan dukungan <em>kitting</em> suku cadang dan otoritas pengambilan barang gudang.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas pemulihan saat antrean multi-unit (<em>triage bay allocation</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan objektif urutan pengerjaan ketika beberapa truk mengalami gangguan di hari yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat meminimalkan total jam <em>downtime</em> armada menggunakan aturan <em>Shortest Processing Time</em> (SPT) yang dikombinasikan dengan urgensi muatan.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan <em>quick-win</em> (kerjakan perbaikan <1 jam terlebih dahulu untuk segera melepaskan unit ke jalan); prioritas kargo sensitif waktu/dingin (<em>reefer</em>); eskalasi ke bengkel luar bila seluruh <em>bay</em> terisi penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pengerjaan $t_i$ (jam); bobot penalti per jam $w_i$; rasio prioritas $r_i = w_i / t_i$ (WSPT — <em>Weighted Shortest Processing Time</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan pekerjaan dengan nilai $w_i / t_i$ tertinggi terlebih dahulu (setelah seluruh cacat keselamatan darurat P1 ditangani).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga truk menunggu di satu <em>bay</em> tersedia: Truk A ($t=1$ jam, $w=\text{Rp } 500\text{ rb/jam}$, $r=500$), Truk B ($t=4$ jam, $w=\text{Rp } 800\text{ rb/jam}$, $r=200$), Truk C ($t=2$ jam, $w=\text{Rp } 600\text{ rb/jam}$, $r=300$). Urutan optimal adalah **A → C → B** karena melepaskan 2 unit dalam 3 jam pertama. Latihan: Berapa total jam tunggu akumulatif (<em>flow time</em>) untuk urutan A→C→B dibanding B→C→A? Jawaban: A→C→B: $1 + (1+2) + (1+2+4) = 11$ jam vs B→C→A: $4 + 6 + 7 = 17$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori penjadwalan operasional <em>operations research</em> multi-mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat keputusan alokasi kapasitas Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan perbaikan besar 2 hari terlebih dahulu sementara 3 truk dengan kerusakan lampu 30 menit tertahan sepanjang hari.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan catatan downtime dalam negosiasi perpanjangan garansi dan SLA</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bukti log <em>downtime</em> terverifikasi untuk menuntut kompensasi unit pengganti atau percepatan suku cadang dari APM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan kronologi <em>downtime</em> yang kuat saat berhadapan dengan keterlambatan suku cadang pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti timestamp <em>order</em> suku cadang vs tanggal tiba; pemisahan <em>downtime</em> akibat cacat pabrik dari kesalahan operasi; syarat kontrak <em>uptime guarantee</em> pada pengadaan armada baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jam tunggu suku cadang OEM $T_{\text{oem}}$; batas SLA waktu tiba kontrak $t_{\text{sla}}$; keterlambatan bersih $\Delta t = T_{\text{oem}} - t_{\text{sla}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan setiap permintaan suku cadang garansi dengan nomor PO, waktu konfirmasi stok, dan nomor tiket resmi APM agar dapat diaudit pada evaluasi kontrak tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kontrak SLA menjanjikan ketersediaan suku cadang kritis dalam 48 jam. Satu unit menunggu modul transmisi selama 144 jam (terlambat 96 jam = 4 hari). Dengan klausul kompensasi Rp 1.000.000/hari keterlambatan, armada berhak mengklaim Rp 4.000.000. Latihan: Jika ada 3 kasus serupa dengan total keterlambatan 10 hari dalam setahun, berapa total nilai klaim? Jawaban: Rp 10.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas litigasi hukum kontrak dagang internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengelolaan vendor pada Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyampaikan keluhan lisan kepada penjual kendaraan tanpa bukti pencatatan waktu tunggu terverifikasi.</p>
  <p><strong>Sumber:</strong> EN 15341:2019; Burnham et al. (2021), ANL/ESD-21/4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Pareto Kerusakan, Bad Actors, dan Akar Masalah (RCA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah tumpukan riwayat WO menjadi prioritas perbaikan terfokus pada 20% sistem dan unit penyumbang terbesar biaya serta <em>downtime</em>.</p>
  <details>
  <summary><h3>A. Analisis Pareto 80/20 berdasarkan biaya dan frekuensi downtime</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan kode sistem VMRS untuk menemukan sedikit jenis gangguan yang menyebabkan mayoritas kerugian armada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel Pareto sederhana dan memilih 2–3 sistem prioritas perbaikan triwulan berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangunan tabel Pareto ganda (frekuensi kejadian vs total jam <em>downtime</em> vs total biaya); contoh klasik armada jalan raya (ban, rem, sistem pendingin/selang, kelistrikan/aki).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi relatif $p_i = (x_i / \sum x) \times 100\%$; persentase kumulatif $P_k = \sum_{i=1}^k p_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kategori dari nilai terbesar ke terkecil, hitung kumulatifnya, dan fokuskan tim RCA hanya pada kategori pembentuk 70–80% kerugian pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total biaya korektif Rp 200.000.000 terbagi pada: Sistem Rem (Rp 76 jt, 38%), Ban (Rp 54 jt, 27%), Pendingin (Rp 30 jt, 15%), Kelistrikan (Rp 20 jt, 10%), Lain-lain (Rp 20 jt, 10%). Tiga sistem teratas menyumbang $38+27+15 = 80\%$ biaya. Latihan: Jika perbaikan prosedur menurunkan biaya Sistem Rem sebesar 25%, berapa rupiah penghematan total? Jawaban: $0{,}25 \times 76.000.000 = \text{Rp } 19.000.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik analisis data statistik multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pengodean VMRS dari Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan sumber daya perbaikan sama rata ke semua keluhan tanpa mengurutkan dampak biaya atau keselamatan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi unit 'Bad Actors' (lemons) pada populasi armada</h3></summary>
  <p><strong>Catatan:</strong> Menemukan unit-unit spesifik yang menguras biaya dan waktu bengkel jauh di atas rata-rata rekan sekelasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi unit <em>bad actor</em> menggunakan ambang deviasi biaya per km dan frekuensi kunjungan bengkel.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria <em>bad actor</em>: unit dengan $\text{CPK}_{\text{MR}} > 2 \times$ median kohort atau $>3$ kali mogok dalam 90 hari; membedakan unit cacat kronis dari unit yang kebetulan beroperasi di rute sangat berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Median biaya M&R kohort $M_c$ (Rp/km); rasio penyimpangan unit $R_i = c_i / M_c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saring seluruh unit tiap akhir kuartal; setiap unit dengan $R_i \ge 1{,}8$ wajib melalui tinjauan riwayat WO lengkap (apakah layak diperbaiki tuntas, dipindah ke rute ringan, atau dijual lebih awal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kohort 15 truk seumur, median biaya M&R adalah $M_c = \text{Rp } 800$/km. Truk #14 mencatat biaya Rp 1.760/km ($R_{14} = 1.760/800 = 2{,}2\times$) dengan 5 kali kunjungan korektif dalam 3 bulan. Truk #14 resmi masuk daftar <em>bad actor</em>. Latihan: Berapa batas rupiah/km pemicu peninjauan bila $M_c = \text{Rp } 900$/km dan ambang $R_i = 1{,}8$? Jawaban: $1{,}8 \times 900 = \text{Rp } 1.620$/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum perlindungan konsumen terkait pengembalian kendaraan baru (<em>lemon laws</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemicu analisis penggantian dini pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menyuntikkan biaya perbaikan besar ke satu unit bermasalah kronis karena enggan mengakui kerugian nilai sisa.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan 5-Why dan Fishbone untuk kegagalan berulang di bengkel armada</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyebab dasar (<em>root cause</em>) gangguan mekanis atau operasional agar tidak terulang dengan pola yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan analisis <em>5-Why</em> sederhana pada kasus kerusakan jalan raya armada.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan penelusuran berbasis bukti fisik/data WO (bukan menyalahkan manusia); pemisahan faktor manusia, metode, suku cadang, mesin, dan rute (<em>5M</em>); kewajiban tindakan korektif terukur beserta penanggung jawab dan tenggat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga lapis penyebab: gejala langsung, penyebab mekanis/fisik, dan penyebab sistemik/manajemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan sesi <em>5-Why</em> maksimal 45 menit untuk setiap kejadian `OOS` jalan raya atau setiap <em>comeback</em> berulang dalam 30 hari; wajib mutakhirkan <em>checklist</em> PM bila akar masalahnya adalah titik inspeksi yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: Truk berhenti akibat <em>overheat</em>. Why 1: <em>Coolant</em> habis → Why 2: Selang <em>bypass</em> robek → Why 3: Selang bergesekan dengan braket kabel → Why 4: Klem pengikat selang tidak dipasang kembali saat servis sebelumnya → Why 5: Tidak ada poin verifikasi penataan klem dalam <em>checklist</em> pelepasan servis besar. Tindakan: Tambah item verifikasi jalur selang pada formulir PM-C. Latihan: Mengapa "pengemudi kurang hati-hati" bukan jawaban akar masalah yang baik? Jawaban: Karena tidak mengidentifikasi celah sistemik, prosedur, atau komponen yang bisa diperbaiki agar kesalahan serupa tak terulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi investigasi kecelakaan penerbangan atau proses industri kimia (HAZOP/FMEA pabrik).</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan angka <em>repeat repair rate</em> di Bab 7.C dan <em>breakdown</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kesimpulan "suku cadang rusak" lalu langsung mengganti komponen baru tanpa mencari penyebab rusaknya.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>D. Umpan balik RCA ke pembaruan checklist PM dan pelatihan mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus perbaikan berkelanjutan (<em>closed-loop</em>) agar pelajaran dari kegagalan benar-benar mengubah praktik harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat melacak efektivitas perubahan prosedur PM terhadap penurunan kejadian berulang dalam 90 hari.</p>
  <h4>Poin bahasan</h4>
  <p>Versi dokumen <em>checklist</em> PM terkendali; sesi <em>toolbox meeting</em> 15 menit untuk berbagi temuan kasus nyata ke seluruh mekanik; verifikasi penurunan frekuensi kejadian setelah 3 bulan implementasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat keberulangan pra-tindakan $f_{\text{pre}}$ vs pasca-tindakan $f_{\text{post}}$ (kejadian per 100.000 km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau efektivitas setiap tindakan RCA tepat 90 hari setelah diterapkan; jika $f_{\text{post}}$ tidak turun $\ge 50\%$, buka kembali analisis untuk mencari faktor akar yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum penambahan poin cek korosi soket rem ABS di PM-B, terjadi 8 kejadian lampu ABS menyala per 1.000.000 km. Dalam 90 hari (1.000.000 km) pasca-pembaruan, kejadian turun menjadi 2 ($-75\%$). Latihan: Berapa persen penurunan bila $f_{\text{pre}} = 10$ dan $f_{\text{post}} = 4$? Jawaban: $(10 - 4)/10 \times 100\% = 60\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem manajemen mutu ISO 9001 lintas divisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran umpan balik ke matriks PM Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis laporan investigasi yang rapi namun tidak pernah memperbarui lembar <em>checklist</em> yang dipegang mekanik di lapangan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan tren kerusakan musiman untuk perencanaan kesiapan armada</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola lonjakan kerusakan berdasarkan musim hujan atau musim puncak pengiriman untuk persiapan preventif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadwalkan kampanye pra-musim (<em>seasonal prep</em>) sebelum puncak permintaan terjadi.</p>
  <h4>Poin bahasan</h4>
  <p>Pola musiman tropis: musim hujan (wiper, lampu, kebocoran rem angin/listrik, alur ban) vs puncak kemarau/panas (AC kabin, radiator, kipas pendingin, aki); kampanye pra-puncak logistik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio indeks musiman $I_{\text{seas}} = \text{Kejadian musim X} / \text{Rata-rata bulanan setahun}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau riwayat WO 24 bulan terakhir per bulan; jadwalkan kampanye pemeriksaan terfokus 30 hari sebelum bulan dengan $I_{\text{seas}} \ge 1{,}3$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data dua tahun menunjukkan gangguan wiper dan lampu melonjak menjadi rata-rata 18 kasus/bulan saat puncak hujan (rata-rata tahunan 9 kasus/bulan, $I_{\text{seas}} = 2{,}0$). Kampanye penggantian karet wiper dan cek lampu dilakukan satu bulan sebelumnya. Latihan: Bila rata-rata gangguan radiator 4 kasus/bulan dan puncak kemarau 7 kasus/bulan, berapa $I_{\text{seas}}$? Jawaban: $7 / 4 = 1{,}75$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dampak cuaca ekstrem pada konstruksi jalan raya.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang penyusunan stok musiman pada Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru memesan karet wiper dan <em>coolant</em> dalam jumlah besar setelah puncak musim hujan atau gelombang panas dimulai.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengantar Replacement Analysis dan Umur Ekonomis Armada (Rujukan LCC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengambilan keputusan kapan sebuah kendaraan jalan raya sebaiknya dipertahankan atau diganti, dengan merujuk pemodelan <em>Life-Cycle Cost</em> (LCC) teoretis mendalam ke Buku 43.</p>
  <details>
  <summary><h3>A. Konsep sweet spot umur ekonomis: depresiasi vs biaya perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva <em>U-shaped total cost per km</em> yang muncul akibat pertemuan depresiasi yang melandai dan biaya M&R yang menanjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kualitatif dan kuantitatif kapan sebuah unit mendekati titik penggantian optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku biaya kepemilikan sepanjang umur: tahun awal (depresiasi tinggi, M&R rendah terlindungi garansi); tahun pertengahan (titik terendah biaya gabungan); tahun tua (depresiasi rendah tetapi M&R serta <em>downtime</em> melonjak tajam).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Depresiasi tahunan $D_t$; biaya M&R + <em>downtime</em> tahunan $M_t$; <em>Equivalent Annual Cost</em> (EAC) secara ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total biaya tahunan $(D_t + M_t)$ unit lama per km terhadap proyeksi biaya tahunan unit baru. Penggantian dipertimbangkan saat kurva biaya gabungan mulai naik menanjak dua tahun berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu truk menunjukkan rata-rata biaya kepemilikan + M&R per tahun: Tahun 3 = Rp 115 jt, Tahun 4 = Rp 108 jt, Tahun 5 = Rp 110 jt, Tahun 6 = Rp 132 jt, Tahun 7 = Rp 165 jt. Titik <em>sweet spot</em> ekonomis tercapai di sekitar Tahun 4–5. Latihan: Berapa kenaikan persen biaya tahunan dari Tahun 5 ke Tahun 7? Jawaban: $(165 - 110)/110 \times 100\% = +50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kalkulus optimasi NPV/EAC multi-periode atau analisis pajak depresiasi mendalam (merupakan cakupan Buku 43 Rekayasa Terapan dan Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan biaya M&R Bab 11 dan daftar <em>bad actors</em> Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan mempertahankan truk tua hanya karena "sudah lunas cicilan" tanpa memperhitungkan lonjakan biaya perbaikan dan <em>downtime</em>.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC; rujukan LCC lanjutan: Buku 43.</p>
  </details>
  <details>
  <summary><h3>B. Aturan keputusan perbaikan besar (rebuild/overhaul) vs ganti unit</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas ambang nilai perbaikan agar manajemen tidak mengeluarkan biaya melebihi nilai pasar kendaraan bekas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan aturan persentase terhadap nilai pasar (<em>repair-to-value ratio</em>) untuk menyetujui atau menolak perbaikan besar.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi kondisi sasis, kabin, dan umur sisa komponen besar lainnya sebelum menyetujui <em>overhaul</em> mesin; batas praktis <em>rule of thumb</em> 50% (bila biaya perbaikan $>50\%$ nilai pasar unit bekas dan kerusakan lain mengintai, pertimbangkan pensiun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi biaya perbaikan $C_{\text{rep}}$; nilai pasar wajar unit saat ini (<em>fair market value</em>, $V_{\text{mv}}$); rasio $r_{\text{rv}} = C_{\text{rep}} / V_{\text{mv}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $r_{\text{rv}} = (C_{\text{rep}} / V_{\text{mv}}) \times 100\%$. Wajibkan tinjauan <em>replacement</em> apabila $r_{\text{rv}} > 50\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Truk berumur 7 tahun memiliki nilai pasar bekas $V_{\text{mv}} = \text{Rp } 180.000.000$ dan mengalami kerusakan mesin yang membutuhkan biaya <em>overhaul</em> $C_{\text{rep}} = \text{Rp } 110.000.000$. Rasio $r_{\text{rv}} = (110/180) \times 100\% = 61{,}1\%$ (>50%), ditambah transmisi dan kabin sudah mulai aus → rekomendasi jual kondisi apa adanya (<em>as-is</em>) dan ganti unit. Latihan: Berapa batas biaya perbaikan maksimum agar $r_{\text{rv}} \le 50\%$ pada unit bernilai pasar Rp 240.000.000? Jawaban: $\text{Rp } 120.000.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis akuntansi penghapusan buku (<em>write-off</em> aset).</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan kriteria evaluasi <em>bad actor</em> Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui perbaikan besar bertahap ("tanggung sudah terlanjur keluar uang di tahap awal") sehingga total pengeluaran melampaui nilai kendaraan (<em>sunk cost fallacy</em>).</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC; rujukan LCC lanjutan: Buku 43.</p>
  </details>
  <details>
  <summary><h3>C. Dampak riwayat perawatan lengkap terhadap nilai jual kembali (<em>resale value</em>)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan nilai ekonomi dari kerapian dokumentasi PM terhadap harga jual kendaraan bekas di pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan nilai sisa unit bekas yang terdokumentasi dengan baik.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor penentu harga jual bekas: jarak tempuh terverifikasi, kelengkapan arsip servis rutin, kondisi bebas tabrakan rangka, dan reputasi perawatan armada.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Harga jual bekas tanpa arsip lengkap $S_{\text{low}}$; harga jual dengan buku servis lengkap $S_{\text{full}}$; selisih premi $\Delta S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai premi dokumentasi armada $\Delta S = S_{\text{full}} - S_{\text{low}}$ dikalikan jumlah unit yang diremajakan tiap tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah truk bekas berumur 5 tahun dijual seharga Rp 300.000.000 dengan catatan servis lengkap, dibanding Rp 270.000.000 untuk unit sejenis tanpa riwayat jelas ($\Delta S = \text{Rp } 30.000.000$, atau $+11{,}1\%$). Untuk peremajaan 5 unit/tahun, kerapian arsip bernilai Rp 150.000.000/tahun. Latihan: Jika biaya administrasi pengarsipan digital hanya Rp 1.000.000/unit/tahun (Rp 5.000.000 untuk 5 unit selama 1 tahun), berapa kali lipat pengembalian premi tersebut pada tahun pelepasan? Jawaban: $30.000.000 / 5.000.000 = 6\times$ per unit (asumsi 5 tahun = Rp 5 jt/unit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi pemasaran lelang kendaraan bekas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat manfaat audit dokumentasi pada Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan riwayat PM dan hanya menyerahkan faktur seadanya saat menjual unit bekas.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC; rujukan LCC lanjutan: Buku 43.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan rencana peremajaan bertahap (staggered fleet replacement)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari lonjakan arus kas belanja modal (<em>CapEx spike</em>) dan penumpukan masa habis garansi secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang kuota penggantian tahunan rata untuk menjaga umur rata-rata armada stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip penggantian merata (misal 15–20% populasi per tahun untuk umur pakai 5–6 tahun); menjaga umur rata-rata armada konstan; menghindari risiko <em>batch failure</em> di tahun ke-5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran total armada $N$; target umur pakai $L_u$ (tahun); target kuota peremajaan tahunan $n_r = N / L_u$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $n_r = \text{round}(N / L_u)$ dan prioritaskan unit dengan skor kesehatan terburuk (<em>bad actors</em>, jarak tempuh tertinggi, atau biaya M&R tertinggi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada terdiri dari $N = 60$ truk dengan target umur pakai ekonomis $L_u = 6$ tahun. Kuota peremajaan ideal adalah $n_r = 60 / 6 = 10$ unit/tahun sehingga umur rata-rata armada stabil di sekitar 3 tahun. Latihan: Jika target umur pakai diperpendek menjadi 5 tahun, berapa unit per tahun yang harus diremajakan? Jawaban: $60 / 5 = 12$ unit/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pendanaan kredit bank atau emisi obligasi perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Cerminan langsung dari prinsip <em>staggered scheduling</em> PM pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda pembelian baru selama 4 tahun lalu terpaksa mengganti setengah armada sekaligus dalam satu tahun anggaran.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC; rujukan LCC lanjutan: Buku 43.</p>
  </details>
  <details>
  <summary><h3>E. Transisi armada ke powertrain alternatif (EV/Hybrid) dari sisi perawatan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perbedaan profil perawatan armada kendaraan listrik (EV) dan hibrida dibanding diesel konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pos perawatan yang hilang, berubah, dan baru saat merencanakan uji coba armada listrik ringan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan pos perawatan mekanis pada EV (tanpa oli mesin, filter solar, kopling, sabuk mesin; umur kampas rem lebih panjang berkat <em>regenerative braking</em>); pos baru (manajemen termal baterai, pemeriksaan isolasi tegangan tinggi, ban beban lebih berat); rujukan studi Argonne National Laboratory (2021) mengenai biaya M&R per mil lintas <em>powertrain</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan $\text{CPK}_{\text{MR}}$ diesel vs BEV; batas aman tegangan tinggi dan prosedur pelatihan teknisi tersertifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji coba unit EV, pisahkan anggaran M&R dari armada diesel dan wajibkan sertifikasi keselamatan tegangan tinggi sebelum teknisi menyentuh jalur kabel oranye.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi biaya M&R armada ringan menunjukkan kendaraan listrik (BEV) tidak lagi melakukan 6 kali ganti oli mesin dalam 90.000 km. Jika 1 kali ganti oli + filter bernilai Rp 850.000, penghematan langsung item tersebut saja mencapai $6 \times 850.000 = \text{Rp } 5.100.000$ per unit (di luar potensi keausan ban yang sedikit lebih cepat karena bobot baterai). Latihan: Bila 10 unit EV masing-masing menghemat Rp 5.100.000/periode dari penghapusan servis oli, berapa total penghematan armada? Jawaban: Rp 51.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain paket baterai lithium-ion, <em>BMS</em>, atau infrastruktur pengisi daya listrik (milik Bidang 04 Kelistrikan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perspektif masa depan penggantian armada pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan mekanik diesel konvensional membongkar komponen sistem penggerak bertegangan tinggi tanpa pelatihan dan alat pelindung khusus.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; U.S. DOE AFDC; rujukan LCC lanjutan: Buku 43.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Implementasi CMMS dan Digitalisasi Alur Kerja Bengkel Armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan langkah praktis memilih, menyiapkan data induk, dan mengadopsi <em>Computerized Maintenance Management System</em> (CMMS) tanpa terjebak proyek gagal.</p>
  <details>
  <summary><h3>A. Persiapan data induk aset sebelum implementasi CMMS</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kualitas data awal (<em>master data</em>) sehingga sistem baru tidak menghasilkan laporan sampah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar isian data induk wajib per kendaraan sebelum migrasi ke CMMS.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur tabel induk: nomor lambung, VIN, merek/model/tahun, kapasitas GVWR, ukuran ban, tanggal mulai operasi, tanggal kedaluwarsa KIR/inspeksi tahunan, <em>odometer</em> awal, dan template jadwal PM; pembersihan duplikasi kode suku cadang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kelengkapan data induk ($\ge 98\%$ sebelum <em>go-live</em>); kode unik aset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan gerbang migrasi: bersihkan data di <em>spreadsheet</em> standar terlebih dahulu, verifikasi fisik 100% <em>odometer</em> dan nomor lambung di lapangan, baru unggah ke CMMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 unit yang akan dimigrasi, 4 unit memiliki nomor lambung ganda dan 6 unit belum mencatat ukuran ban standar. Sebelum pembersihan, tingkat kesiapan hanya $40/50 = 80\%$ (ditunda <em>go-live</em>). Latihan: Berapa unit yang wajib diselesaikan agar mencapai ambang $\ge 98\%$? Jawaban: minimal 49 dari 50 unit lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur basis data relasional SQL atau kode pemrograman backend CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pengodean VMRS Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan data <em>spreadsheet</em> lama yang berantakan langsung ke sistem baru dengan harapan perangkat lunak otomatis merapikannya.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR §396.3(b).</p>
  </details>
  <details>
  <summary><h3>B. Standarisasi alur Work Order (WO) digital dari pembukaan hingga penutupan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan status alur WO baku agar waktu kerja mekanik, suku cadang, dan <em>downtime</em> terekam akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang status siklus hidup WO dan daftar kolom wajib sebelum status `CLOSED` diizinkan.</p>
  <h4>Poin bahasan</h4>
  <p>Siklus WO: `OPEN` (permintaan/jadwal) → `PLANNED` (suku cadang siap) → `IN PROGRESS` (dikerjakan mekanik) → `COMPLETED` (menunggu verifikasi <em>lead mechanic</em>) → `CLOSED` (biaya & kode VMRS lengkap).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom wajib penutupan WO: kode VMRS, <em>reason for repair</em>, jam kerja mekanik, daftar suku cadang terpakai, pembacaan <em>odometer</em> aktual, tanda tangan pelepasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci tombol `CLOSED` pada CMMS agar tidak dapat diklik bila salah satu kolom wajib masih kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelumnya, 30% dari 200 WO bulanan ditutup tanpa angka <em>odometer</em> dan jam kerja mekanik (60 WO cacat data). Setelah validasi kolom wajib diaktifkan, WO lengkap naik menjadi 100%. Latihan: Berapa banyak WO lengkap pada 200 WO bila tingkat kepatuhan naik dari 70% ke 98%? Jawaban: naik dari 140 menjadi 196 WO (+56 WO).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi UI/UX aplikasi seluler vendor tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan kalkulasi MTTR/MDT (Bab 13) dan rekonsiliasi GL (Bab 11.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan admin menutup seluruh WO di akhir bulan secara massal tanpa memverifikasi jam kerja nyata dan suku cadang.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR §396.3(b).</p>
  </details>
  <details>
  <summary><h3>C. Pelatihan teknisi dan manajemen perubahan di lantai bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi resistensi mekanik senior terhadap pencatatan digital menggunakan tablet atau komputer bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang program adopsi bertahap yang meminimalkan beban ketik mekanik.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan <em>drop-down</em> dan pemindaian <em>barcode</em> alih-alih ketik bebas; penunjukan <em>super-user</em> (mekanik percontohan); evaluasi waktu pengisian WO agar tetap singkat (<3 menit per WO).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu input rata-rata per WO $t_{\text{in}}$ (menit); tingkat adopsi penggunaan harian oleh teknisi (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan percontohan (<em>pilot</em>) pada 1 tim selama 30 hari untuk menyederhanakan tampilan formulir sebelum digulirkan ke seluruh bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu tim berisi 5 mekanik mengerjakan rata-rata 20 WO/hari. Bila desain formulir yang ringkas memangkas waktu input dari 8 menit menjadi 2,5 menit per WO, waktu produktif bengkel yang kembali adalah $20 \times (8 - 2{,}5) / 60 = 1{,}83$ jam/hari ($\approx 44$ jam/bulan). Latihan: Jika ada 3 tim serupa, berapa total jam produktif kembali per bulan? Jawaban: $3 \times 44 = 132$ jam/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi organisasi atau kurikulum vokasi otomotif.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung peningkatan <em>wrench time</em> produktif pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Meluncurkan sistem digital secara mendadak di seluruh cabang dengan pelatihan hanya 1 jam tanpa pendampingan lantai bengkel.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR §396.3(b).</p>
  </details>
  <details>
  <summary><h3>D. Pelaporan otomatis harian dan mingguan untuk ritme manajemen armada</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan ringkasan eksekutif otomatis tanpa menghabiskan waktu staf untuk menyalin ulang data ke <em>spreadsheet</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tiga laporan inti yang benar-benar mendorong keputusan operasional harian dan mingguan.</p>
  <h4>Poin bahasan</h4>
  <p>Laporan harian <em>dispatcher</em> (unit `OOS`, jatuh tempo PM H-3, DVIR kritis); laporan mingguan bengkel (<em>PM Compliance</em>, <em>backlog</em>, tunggu suku cadang); laporan bulanan manajemen (<em>Availability</em>, CPK, Pareto kerusakan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu persiapan laporan terhadap waktu analisis tindakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus laporan yang tidak pernah dibaca atau tidak menghasilkan tindakan nyata selama 30 hari berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Staf administrasi sebelumnya menghabiskan 6 jam setiap Jumat untuk menyusun laporan mingguan manual dari 3 file berbeda. Otomasi dasbor CMMS memangkasnya menjadi 15 menit pemeriksaan akurasi (hemat 5,75 jam/minggu atau ~299 jam/tahun). Latihan: Berapa nilai penghematan tahunan bila biaya staf Rp 50.000/jam? Jawaban: $299 \times 50.000 = \text{Rp } 14.950.000$/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan skrip otomasi ETL atau arsitektur <em>data warehouse</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tinjauan KPI <em>leading</em> dan <em>lagging</em> pada Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk 20 grafik rumit dalam satu halaman laporan sehingga masalah kritis armada justru tenggelam.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR §396.3(b).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kelayakan biaya perangkat lunak CMMS (SaaS vs spreadsheet)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik skala armada di mana penggunaan <em>spreadsheet</em> tidak lagi memadai dan investasi SaaS CMMS terbayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai rasio biaya langganan CMMS terhadap potensi penghematan biaya M&R armada.</p>
  <h4>Poin bahasan</h4>
  <p>Batas aman <em>spreadsheet</em> (umumnya <10 unit); keterbatasan <em>spreadsheet</em> (tidak ada jejak audit, rawan salah rumus, sulit diakses bersamaan dari ponsel/gudang); perhitungan <em>breakeven</em> biaya SaaS per unit per bulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya langganan CMMS per unit/bulan $c_{\text{cmms}}$; anggaran M&R rata-rata per unit/bulan $C_{\text{mr,u}}$; target efisiensi minimum $e_{\text{min}}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $e_{\text{min}} = (c_{\text{cmms}} / C_{\text{mr,u}}) \times 100\%$. Bila efisiensi minimum untuk balik modal $<3\%$, adopsi CMMS sangat layak secara finansial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada memiliki biaya M&R rata-rata Rp 8.000.000/unit/bulan. Langganan CMMS berbiaya Rp 120.000/unit/bulan. Maka persentase penghematan minimum untuk balik modal hanyalah $e_{\text{min}} = (120.000 / 8.000.000) \times 100\% = 1{,}5\%$. Latihan: Jika CMMS terbukti menekan pemborosan M&R sebesar 5% (Rp 400.000/unit/bulan), berapa laba bersih per bulan untuk armada 40 unit? Jawaban: $40 \times (400.000 - 120.000) = \text{Rp } 11.200.000$/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempromosikan merek perangkat lunak SaaS tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aspek digitalisasi dengan pengendalian anggaran Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus bertahan menggunakan puluhan lembar Excel terpisah untuk mengelola armada >30 kendaraan sehingga riwayat kerusakan hilang.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR §396.3(b).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Integrasi: Transformasi Armada dari Reaktif ke Terjadwal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh perangkat analisis dari Bab 1–17 dalam satu studi kasus numerik terpadu armada angkutan barang menengah.</p>
  <details>
  <summary><h3>A. Profil awal armada reaktif dan pemetaan kesenjangan kinerja</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan kondisi dasar (<em>baseline</em>) sebuah armada 30 truk distribusi sebelum program perbaikan dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel <em>baseline</em> komprehensif untuk mengukur keberhasilan transformasi perawatan.</p>
  <h4>Poin bahasan</h4>
  <p>Data <em>baseline</em> 30 truk (umur rata-rata 4,5 tahun, 96.000 km/unit/tahun): <em>PM Compliance</em> 68%, <em>Availability</em> ($A_o$) 86,5%, rasio <em>comeback</em> 7,5%, <em>roadside breakdown</em> 6 kali/bulan, $\text{CPK}_{\text{MR}}$ Rp 1.150/km.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jarak armada $D_{\text{tot}} = 30 \times 96.000 = 2.880.000$ km/tahun; total biaya M&R awal $C_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total pengeluaran awal: $C_0 = D_{\text{tot}} \times \text{CPK}_0$ dan identifikasi 3 akar penghambat utama (jadwal tidak <em>staggered</em>, tidak ada <em>kitting</em>, DVIR formalitas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $D_{\text{tot}} = 2.880.000$ km/tahun dan $\text{CPK}_0 = \text{Rp } 1.150$/km, pengeluaran M&R tahunan awal mencapai $C_0 = \text{Rp } 3.312.000.000$. Pada $A_o = 86{,}5\%$, rata-rata hanya $30 \times 0{,}865 \approx 26$ truk siap beroperasi setiap hari (4 truk tertahan di bengkel). Latihan: Bila biaya peluang armada Rp 1.200.000/truk/hari, berapa kerugian kapasitas 4 truk tidak siap selama 300 hari kerja? Jawaban: $4 \times 300 \times 1.200.000 = \text{Rp } 1.440.000.000$/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim seluruh angka kasus sebagai standar universal semua industri angkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengukuran hasil fase 90 hari hingga 12 bulan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek perbaikan tanpa mencatat angka <em>baseline</em> sehingga keberhasilan program tidak dapat dibuktikan secara objektif.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>B. Fase 1 (Hari 1–90): stabilisasi keselamatan, DVIR, dan penjadwalan staggered</h3></summary>
  <p><strong>Catatan:</strong> Langkah cepat berdampak tinggi untuk menahan penurunan ketersediaan dan risiko keselamatan jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprioritaskan inisiatif 90 hari pertama yang menghasilkan perbaikan terukur tanpa belanja modal besar.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga tindakan utama: aktifkan siklus tertutup DVIR + kewenangan `OOS` mekanik; lakukan <em>staggered phase-shifting</em> untuk meratakan 180 kunjungan PM-B/tahun (3–4 unit/minggu); terapkan <em>kitting</em> filter/oli 48 jam sebelum PM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target fase 90 hari: $C_{\text{PM}} \ge 85\%$, <em>DVIR submission</em> $\ge 95\%$, waktu tunggu gudang turun $\ge 50\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laksanakan rapat koordinasi 15 menit setiap pagi antara <em>lead mechanic</em>, <em>dispatcher</em>, dan petugas gudang untuk menyinkronkan slot `PM` hari itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 90 hari, <em>PM Compliance</em> naik dari 68% ke 88%, dan waktu rata-rata PM di <em>bay</em> turun dari 5,5 jam menjadi 3,8 jam berkat <em>kitting</em> ($-1{,}7$ jam/kunjungan). Latihan: Pada 45 kunjungan PM dalam satu kuartal, berapa total jam <em>bay</em> yang dihemat? Jawaban: $45 \times 1{,}7 = 76{,}5$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembelian truk baru pada fase stabilisasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan protokol Bab 2.E, Bab 3.B, Bab 3.D, dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan CMMS mahal dan analitik prediktif kompleks di bulan pertama sebelum disiplin dasar PM dan DVIR berjalan.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>C. Fase 2 (Bulan 4–9): standarisasi VMRS, Pareto kerusakan, dan kendali ban/BBM</h3></summary>
  <p><strong>Catatan:</strong> Beralih dari stabilisasi jadwal menuju pemangkasan biaya variabel per kilometer dan kegagalan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi penghematan biaya variabel setelah analisis Pareto dan manajemen ban/oli diterapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengodean VMRS wajib pada WO; identifikasi 3 sistem penyumbang 75% gangguan (rem, selang pendingin, ban); penerapan cek tekanan ban dingin mingguan dan vulkanisir terjadwal; penertiban <em>idle ratio</em> via data telematika dasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan $\text{CPK}_{\text{MR}}$ dari Rp 1.150 ke Rp 980/km; kenaikan efisiensi bahan bakar rata-rata dari 3,8 ke 4,0 km/L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit RCA untuk setiap unit <em>comeback</em> dan terapkan rotasi ban konsisten di setiap PM-B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan M&R pada jarak tahunan 2.880.000 km: $(1.150 - 980) \times 2.880.000 = \text{Rp } 489.600.000$/tahun. Tambahan penghematan BBM (harga Rp 13.000/L): $(\frac{2.880.000}{3{,}8} - \frac{2.880.000}{4{,}0}) \times 13.000 = 37.894{,}74 \times 13.000 \approx \text{Rp } 492.631.579$/tahun. Latihan: Berapa total penghematan gabungan M&R dan BBM tersebut? Jawaban: $\approx \text{Rp } 982.231.579$/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi aerodinamika bodi truk atau penggantian jenis mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5.A–B, Bab 6.B, dan Bab 15.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan target penghematan ban tanpa memasang alat ukur tekanan ban terkalibrasi di depot.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>D. Fase 3 (Bulan 10–12): evaluasi KPI akhir tahun dan pengajuan peremajaan unit</h3></summary>
  <p><strong>Catatan:</strong> Menilai pencapaian akhir tahun terhadap <em>baseline</em> serta menggunakan data bersih untuk keputusan penggantian unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan ketersediaan operasional dan menyusun proposal pensiun 2 unit <em>bad actor</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil akhir bulan ke-12: $A_o$ naik dari 86,5% ke 93,5% (+7,0 poin persentase, setara $\approx 2{,}1$ truk ekstra siap jalan tiap hari); <em>roadside breakdown</em> turun dari 6 ke 1,8 kali/bulan; identifikasi 2 unit <em>bad actor</em> berumur 7 tahun dengan rasio biaya perbaikan >1,9× median.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan kapasitas siap jalan $\Delta N_{\text{rdy}} = N \cdot (A_{o,1} - A_{o,0})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya perbaikan proyeksi tahun ke-8 dari 2 unit <em>bad actor</em> terhadap biaya kepemilikan unit baru sebelum menetapkan jadwal pelepasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada armada 30 unit, kenaikan $A_o$ dari 86,5% ke 93,5% menghasilkan $\Delta N_{\text{rdy}} = 30 \times 0{,}07 = 2{,}1$ truk ekstra siap pakai setiap hari tanpa membeli satu truk pun! Latihan: Jika sebelumnya armada membutuhkan 30 truk untuk menutup kebutuhan 26 truk aktif harian, berapa jumlah unit minimum setelah $A_o$ mencapai 93,5%? Jawaban: $\lceil 26 / 0{,}935 \rceil = 28$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail struktur kredit pembelian unit baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak nyata Bab 13 dan Bab 16 dalam satu angka bisnis.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti melakukan tinjauan <em>baseline</em> setelah 3 bulan pertama karena merasa kinerja awal sudah membaik.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran penting dan risiko kemunduran (<em>sustaining the gains</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi faktor-faktor yang sering membuat armada kembali ke pola reaktif setelah proyek perbaikan selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun mekanisme penguncian standar agar pencapaian ketersediaan tidak merosot di tahun kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Risiko umum: pergantian <em>fleet manager</em>/mekanik kunci tanpa SOP tertulis; pemotongan anggaran PM saat pendapatan turun; hilangnya disiplin rapat pagi bengkel-<em>dispatch</em>; mekanisme audit internal semesteran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator peringatan dini kemunduran (<em>drift alerts</em>): <em>PM Compliance</em> turun $<90\%$ selama 2 minggu berturut-turut atau <em>ready backlog</em> melampaui 5 minggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci setiap perubahan alur kerja ke dalam SOP ringkas 1 halaman dan jadwalkan audit silang antar-cabang setiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika <em>PM Compliance</em> kembali turun ke 75% akibat pengabaian selama 2 kuartal, pengalaman studi kasus menunjukkan probabilitas <em>roadside breakdown</em> kembali naik mendekati angka awal dalam waktu 6–9 bulan. Latihan: Sebutkan 2 pemicu tindakan cepat bila <em>backlog</em> melonjak $>5$ minggu. Jawaban: (1) periksa apakah ada keterlambatan suku cadang/PO, (2) alihkan sementara pekerjaan PM/korektif non-kritis ke bengkel mitra.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas program sertifikasi ISO eksternal multi-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke kerangka audit Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan semangat sesaat satu individu pemimpin tanpa membakukan prosedur dan kontrol metrik harian.</p>
  <p><strong>Sumber:</strong> Burnham et al. (2021), ANL/ESD-21/4; EN 15341:2019; FMCSA 49 CFR Part 396.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Sistem Perawatan Armada dan Peningkatan Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan kerangka audit kematangan manajemen perawatan armada mengacu pada prinsip ISO 55001, kepatuhan regulasi, dan peta jalan pengembangan berkelanjutan.</p>
  <details>
  <summary><h3>A. Kerangka audit kematangan perawatan armada (skala 1–5)</h3></summary>
  <p><strong>Catatan:</strong> Menilai posisi kematangan organisasi dari reaktif hingga proaktif berbasis bukti dokumenter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai skor kematangan 6 domain inti perawatan armada secara objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Skala kematangan: Level 1 (Reaktif/perbaiki saat rusak), Level 2 (Dasar/jadwal manual), Level 3 (Terstandar/PM+DVIR+KPI konsisten), Level 4 (Terkelola/CMMS+biaya per km+RCA rutin), Level 5 (Optimal/berbasis kondisi+integrasi TCO/LCC); enam domain audit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor domain $s_j \in [1, 5]$; skor rata-rata armada $\bar{S} = \frac{1}{6} \sum_{j=1}^6 s_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit tahunan menggunakan bukti nyata (sampling WO, berkas KIR, observasi lapangan), bukan pengakuan lisan manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil audit 6 domain menunjukkan: Strategi PM (4), Dispatch & Status (3), Suku Cadang (3), Keselamatan & DVIR (4), Biaya & GL (3), Analitik & RCA (2). Skor rata-rata: $\bar{S} = 19/6 = 3{,}17$ (Terstandar). Prioritas perbaikan tahun depan difokuskan pada Analitik & RCA (skor terendah 2). Latihan: Bila Analitik & RCA naik menjadi 4 pada tahun berikutnya, berapa $\bar{S}$ baru? Jawaban: $21/6 = 3{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi audit formal badan sertifikasi ISO 55001 terakreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh komponen Bab 1–18 dalam satu instrumen ukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi skor tinggi berdasarkan keberadaan dokumen SOP di rak tanpa memeriksa apakah mekanik benar-benar menjalankannya.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396; UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>B. Checklist audit kepatuhan regulasi dan keselamatan bengkel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada celah hukum pada dokumen inspeksi, kelengkapan jalan raya, dan keselamatan kerja kolong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjalankan inspeksi mandiri 10 poin pra-audit regulator untuk mencegah sanksi penghentian armada.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi retensi arsip 14 bulan inspeksi tahunan (§396.17) dan 12 bulan <em>roadside</em> (§396.9); validitas uji KIR 6 bulan; sampel fisik <em>jack stand</em> WLL, LOTO, APAR, dan tanggul <em>secondary containment</em> oli bekas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan $K = (n_{\text{lulus}} / n_{\text{total}}) \times 100\%$; kategori temuan kritis (<em>wajib tutup 24 jam</em>) vs minor (<em>30 hari</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan inspeksi mandiri setiap semester menggunakan tim gabungan operasi, K3, dan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 butir pemeriksaan wajib, 19 lulus dan 1 temuan minor (label drum oli bekas pudar). Maka $K = (19/20) \times 100\% = 95\%$. Bila ditemukan 1 unit beroperasi dengan uji KIR mati (kritis), armada langsung menahan unit hingga lulus uji. Latihan: Berapa butir minimum lulus untuk mencapai target kepatuhan $90\%$ pada daftar 30 butir? Jawaban: $0{,}90 \times 30 = 27$ butir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas investigasi kecelakaan fatal oleh komite nasional keselamatan transportasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci kepatuhan Bab 1.E, Bab 5.D, dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh catatan sudah aman tanpa pernah memverifikasi kondisi fisik alat keselamatan bengkel.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396; UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>C. Uji validitas data CMMS dan integritas pelaporan KPI</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah angka <em>availability</em>, <em>PM Compliance</em>, dan <em>cost/km</em> pada presentasi direksi sesuai dengan kenyataan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mendeteksi anomali pencatatan data seperti <em>pencil whipping</em>, WO menggantung, atau <em>odometer</em> melompat.</p>
  <h4>Poin bahasan</h4>
  <p>Sampling acak 10 unit untuk dicocokkan: <em>odometer</em> fisik vs CMMS; daftar status `RDY` di layar vs posisi parkir fisik; waktu penutupan WO vs riwayat pembelian suku cadang; rekonsiliasi GL bulanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat akurasi data lapangan $A_{\text{data}} = \frac{\text{Catatan cocok}}{\text{Total sampel}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak penggunaan KPI untuk dasar bonus/keputusan besar bila $A_{\text{data}} < 95\%$. Perbaiki proses pencatatan terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji silang 20 unit menemukan 1 unit tercatat `RDY` padahal masih dibongkar remnya dan 1 unit berselisih <em>odometer</em> 3.500 km. Maka $A_{\text{data}} = (18/20) \times 100\% = 90\%$ (perlu tindakan koreksi disiplin input). Latihan: Berapa sampel cocok minimum pada 20 unit untuk mencapai $A_{\text{data}} \ge 95\%$? Jawaban: 19 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik audit keamanan siber pada basis data CMMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan seluruh perhitungan Bab 11, Bab 13, dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima laporan <em>availability</em> 98% begitu saja tanpa pernah berjalan ke lapangan mencocokkan status fisik truk di area parkir.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396; UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>D. Benchmarking eksternal dan penetapan target tahunan realistis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja armada terhadap standar industri sejenis tanpa menetapkan target mustahil atau terlalu longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun target perbaikan bertahap 12 bulan berbasis kesenjangan (<em>gap</em>) aktual terhadap <em>benchmark</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber <em>benchmark</em> wajar (asosiasi angkutan barang, studi TCO DOE/ANL, data antar-cabang internal); penyesuaian perbedaan geografis, keparahan rute, dan umur armada; target realistis perbaikan bertahap (misal 2–5 poin persentase <em>availability</em>/tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kesenjangan $\text{Gap} = T_{\text{bench}} - T_{\text{act}}$; target peningkatan bertahap $\Delta T = 0{,}5 \cdot \text{Gap}$ per tahun pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan target pada tiga angka utama (<em>Availability</em>, <em>PM Compliance</em>, <em>Cost/km M&R</em>) agar tim tetap fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Armada mencatat $A_o = 88\%$ sementara <em>benchmark</em> kohort sekelasnya berada di $94\%$ ($\text{Gap} = 6$ poin). Menetapkan target tahun pertama sebesar $91\%$ (menutup setengah kesenjangan) realistis untuk dicapai sebelum menuju $94\%$ di tahun kedua. Latihan: Jika $\text{CPK}_{\text{MR}}$ saat ini Rp 1.000/km dan target <em>benchmark</em> Rp 850/km, berapa target realistis tahun pertama menggunakan aturan 50% kesenjangan? Jawaban: $1.000 - (0{,}5 \times 150) = \text{Rp } 925$/km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas publikasi survei <em>benchmark</em> komersial berbayar tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil evaluasi dengan penganggaran tahun berikutnya pada Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin target <em>benchmark</em> armada jalan tol negara maju berumur 2 tahun untuk armada lokal berumur 8 tahun di rute pegunungan.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396; UU No. 22/2009 tentang LLAJ.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan pengembangan berkelanjutan dan integrasi lintas disiplin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arah pengembangan perawatan armada menuju keandalan tinggi, keselamatan optimal, dan transisi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan langkah lanjutan yang menghubungkan buku ini dengan disiplin keandalan, prediktif, dan LCC.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga horizon evolusi: penguasaan operasional harian (PM+DVIR+KPI); penguatan analitik dan perawatan prediktif (tribologi, getaran, kode elektronik lanjutan — rujuk Buku 32–41); optimasi strategis aset dan <em>replacement LCC</em> (rujuk Buku 43) serta transisi elektrifikasi armada.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana kerja 3 tahun (Horizon 1, 2, 3); indikator tinjauan manajemen tahunan (<em>management review</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau peta jalan ini setiap akhir tahun dalam rapat pimpinan bersamaan dengan penyusunan anggaran operasional dan rencana peremajaan armada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahun ke-1 armada mengunci $C_{\text{PM}} \ge 92\%$ dan $A_o \ge 92\%$; pada tahun ke-2 mengadopsi uji oli berkala (<em>oil sampling</em>) untuk mengoptimalkan interval PM-B truk rute jauh; pada tahun ke-3 menjalankan <em>pilot</em> armada listrik untuk rute dalam kota. Latihan: Sebutkan buku rujukan lanjutan di seri ini bila pembaca ingin mendalami pemodelan <em>replacement analysis</em> LCC secara matematis penuh. Jawaban: Buku 43 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi teknis mendalam dari rumpun Perawatan Prediktif (Buku 32–41), Mesin Alat Berat (Buku 79–80), atau Diagnostik ECU (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 78 dan mengarahkan pembaca ke buku tetangga sesuai kebutuhan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke program <em>predictive analytics</em> berbasis AI sebelum disiplin dasar pencatatan WO dan PM terpenuhi.</p>
  <p><strong>Sumber:</strong> ISO 55001:2014; EN 15341:2019; FMCSA 49 CFR Part 396; UU No. 22/2009 tentang LLAJ.</p>
  </details>
</details>
