<h1>VLSI Physical Design: Floorplanning hingga GDSII</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN | Cabang 01. Elektronika, Semikonduktor, dan Mikroelektronika | Rumpun Desain IC Digital, VLSI, dan FPGA | Blueprint Buku 08</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas rekayasa perancangan fisik (<em>physical design</em>) rangkaian terpadu ASIC digital dari netlist pasca-sintesis hingga berkas topeng siap manufaktur (GDSII/OASIS): infrastruktur data fisik (LEF/DEF, Liberty, PDK, techfile), partisi hierarki, <em>floorplanning</em> dan penempatan makro, perencanaan padframe I/O dan ESD, jaringan distribusi daya (PDN), sel standar dan sel bantu fisik, <em>global placement</em>, <em>legalization</em>, dan <em>detailed placement</em>, sintesis pohon <em>clock</em> (CTS), <em>routing</em> global hingga detail serta mitigasi efek antena, ekstraksi parasitik RC, integritas sinyal (<em>crosstalk</em>), analisis <em>IR-drop</em> dan elektromigrasi (EM), penutupan <em>timing</em> sadar-fisik dan ECO, verifikasi fisik DRC/ERC/LVS, <em>Design for Manufacturability</em> (DFM) dan <em>chip finishing</em>, serta pengemasan berkas <em>tapeout</em> GDSII/OASIS. Buku ini TIDAK membahas sintesis logika RTL-ke-gate (dibahas di Buku 05), teori analisis <em>timing</em> statis ASIC tingkat pustaka Liberty NLDM/CCS/POCV (dibahas di Buku 06), arsitektur serta alur desain FPGA Vivado/Quartus (dibahas di Buku 07), maupun proses fabrikasi fisik di <em>foundry</em> (fotolitografi kimia, etsa plasma, implantasi ion, dan pemolesan mekanis CMP fisik).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Kahng, A. B., Lienig, J., Markov, I. L., &amp; Hu, J. (2022). <em>VLSI Physical Design: From Graph Partitioning to Timing Closure</em> (2nd ed.). Springer. DOI: 10.1007/978-3-030-96415-3.</li>
<li>Wang, L.-T., Chang, Y.-W., &amp; Cheng, K.-T. (Eds.). (2009). <em>Electronic Design Automation: Synthesis, Verification, and Test</em>. Morgan Kaufmann.</li>
<li>Sherwani, N. A. (1999). <em>Algorithms for VLSI Physical Design Automation</em> (3rd ed.). Kluwer Academic Publishers.</li>
<li>Weste, N. H. E., &amp; Harris, D. M. (2011). <em>CMOS VLSI Design: A Circuits and Systems Perspective</em> (4th ed.). Addison-Wesley.</li>
<li>Rabaey, J. M., Chandrakasan, A., &amp; Nikolic, B. (2003). <em>Digital Integrated Circuits: A Design Perspective</em> (2nd ed.). Prentice Hall.</li>
<li>Cadence Design Systems (2017). <em>LEF/DEF 5.8 Language Reference</em>.</li>
<li>SEMI (2016). <em>SEMI P39-0416: Specification for OASIS — Open Artwork System Interchange Standard</em>.</li>
<li>Black, J. R. (1969). Electromigration—A brief survey and some recent results. <em>IEEE Transactions on Electron Devices</em>, 16(4), 338–347.</li>
<li>Ajayi, T., et al. (2019). Toward an Open-Source Digital Flow: First Learnings from the OpenROAD Project. <em>Proc. ACM/IEEE Design Automation Conference (DAC)</em>.</li>
<li>Synopsys / Cadence / Siemens EDA (2023–2025). <em>Dokumentasi Teknis Alur Implementasi &amp; Signoff: IC Compiler II / Innovus / Calibre DRC-LVS / StarRC / RedHawk-SC</em>.</li>
</ul>

<h2>Daftar Bab Buku 08</h2>

<details>
<summary><h2>Bab 1: Alur Physical Design ASIC dan Infrastruktur Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan alur kerja implementasi fisik RTL-to-GDSII serta format berkas standar yang menjembatani pustaka sel, netlist logika, kendala desain, dan alat EDA tanpa membahas teori sintesis logika maupun proses kimia foundry.</p>
  <details>
  <summary><h3>A. Posisi Physical Design dalam Alur RTL-to-GDSII</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan titik masuk netlist gate-level dan titik keluar GDSII/OASIS beserta metrik PPA fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tahapan berurutan dari netlist pasca-sintesis hingga signoff tapeout beserta target metrik daya, kinerja, dan luas area (PPA).</p>
  <h4>Poin bahasan</h4><p>Tahap inisialisasi desain, floorplanning, placement, CTS, routing, ekstraksi parasitik, ECO, verifikasi fisik DRC/LVS, dan tapeout; peran metrik WNS, TNS, luas die, kepadatan utilisasi, serta daya total.</p>
  <h4>Definisi &amp; notasi</h4><p>Netlist gate-level (Verilog), SDC (Synopsys Design Constraints), PPA (Power, Performance, Area), utilisasi inti $U = A_{\text{sel}} / A_{\text{inti}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implementasi standar: (1) muat PDK, LEF, Liberty, netlist, dan SDC; (2) periksa konsistensi port/clock/sel; (3) jalankan floorplan dan PDN; (4) placement, CTS, dan routing; (5) ekstraksi RC serta signoff DRC/LVS/STA/IR-drop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok prosesor memiliki luas sel standar $A_{\text{sel}} = 1{,}40\text{ mm}^2$ dan ditempatkan pada inti berukuran $1{,}4\text{ mm} \times 1{,}5\text{ mm}$ ($A_{\text{inti}} = 2{,}10\text{ mm}^2$), sehingga utilisasi awal $U = 1{,}40/2{,}10 = 66{,}7\%$, menyisakan $33{,}3\%$ ruang untuk buffer CTS, ECO, dan routing. Latihan: Hitung luas inti minimum jika $A_{\text{sel}} = 3{,}6\text{ mm}^2$ dan target utilisasi awal dibatasi $60\%$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada gambaran alur fisik ASIC digital; algoritma sintesis logika RTL diserahkan ke Buku 05 dan sintesis FPGA ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung bagi seluruh Bab 2–21 dan mengaitkan keluaran Buku 05 (netlist) serta masukan Buku 06 (STA). (Sumber: Kahng et al. 2022, Bab 1.2; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Menetapkan utilisasi awal di atas 85% tanpa menyisakan ruang untuk buffer CTS dan pengurangan kongesti routing.</p>
  </details>
  <details>
  <summary><h3>B. Struktur PDK, Technology File, dan Lapisan Logam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen Process Design Kit (PDK) yang dibutuhkan alat place-and-route.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi berkas teknologi dalam PDK (stack logam, aturan via, resistansi/kapasitansi per satuan panjang) untuk node proses tertentu.</p>
  <h4>Poin bahasan</h4><p>Tumpukan lapisan poly, contact, M1 hingga logam tebal atas (top metal); resistansi lembar $R_s$, kapasitansi per satuan luas, ketebalan dielektrik, serta aturan pitch dan lebar minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>PDK (Process Design Kit), $R_s$ ($\Omega/\text{sq}$), resistansi kawat $R = R_s \cdot (L/W)$, <em>preferred routing direction</em> (horizontal/vertikal bergantian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi stack logam: (1) periksa urutan lapisan dan arah rute pilihan di techfile/techLEF; (2) petakan lapisan logam tipis untuk sinyal lokal, menengah untuk bus, dan logam tebal untuk PDN serta clock mesh; (3) verifikasi tabel via (single-cut dan multi-cut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan M3 memiliki $R_s = 0{,}25\ \Omega/\text{sq}$ dan lebar minimum $W = 0{,}10\ \mu\text{m}$. Kawat M3 sepanjang $L = 200\ \mu\text{m}$ memiliki $R = 0{,}25 \times (200/0{,}10) = 500\ \Omega$. Latihan: Hitung resistansi kawat M6 sepanjang $200\ \mu\text{m}$ jika $R_s = 0{,}04\ \Omega/\text{sq}$ dan $W = 0{,}40\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika deposisi tembaga atau etsa plasma di pabrik semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi perencanaan PDN (Bab 5), routing (Bab 11–13), dan ekstraksi parasitik (Bab 14). (Sumber: Weste &amp; Harris 2011, Bab 3.3; Cadence LEF/DEF 5.8.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jalur distribusi daya utama pada lapisan logam bawah yang memiliki resistansi lembar tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Format Library Exchange Format (LEF) 5.8</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur abstrak fisik sel dan aturan teknologi dalam berkas ASCII LEF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan memvalidasi bagian Technology LEF (layer, via, spacing) dan Cell/Macro LEF (size, pin, obstruction).</p>
  <h4>Poin bahasan</h4><p>Sintaks <code>UNITS</code>, <code>SITE</code>, <code>LAYER</code>, <code>VIA</code>, <code>VIARULE GENERATE</code>, <code>MACRO</code>, <code>CLASS</code>, <code>PIN</code>, <code>OBS</code> serta perbedaan abstrak LEF dengan geometri penuh GDSII.</p>
  <h4>Definisi &amp; notasi</h4><p>LEF (Library Exchange Format) 5.8; resolusi basis data <code>DATABASE MICRONS</code> (mis. <code>1000</code> atau <code>2000</code> DBU/$\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan berkas LEF sebelum implementasi: (1) pastikan <code>DATABASE MICRONS</code> konsisten antara techLEF dan seluruh macro LEF; (2) verifikasi orientasi pin dan <code>OBS</code> pada SRAM/makro analog; (3) cocokkan nama pin LEF terhadap pustaka Liberty <code>.lib</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan <code>DATABASE MICRONS 2000</code>, jarak $1{,}0\ \mu\text{m}$ direpresentasikan sebagai $2000\text{ DBU}$, sehingga grid manufaktur $0{,}005\ \mu\text{m}$ sama dengan $10\text{ DBU}$. Latihan: Jika suatu sel memiliki dimensi <code>SIZE 2.4 BY 1.2 ;</code> dalam mikron pada <code>DATABASE MICRONS 1000</code>, tentukan lebar dan tingginya dalam DBU.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas representasi abstrak untuk P&amp;R; detail geometri topeng transistor penuh dibahas pada Bab 19 dan 21.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pustaka sel ke tahap placement (Bab 6–8) dan routing (Bab 11–13). (Sumber: Cadence LEF/DEF 5.8 Language Reference.)</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan techLEF beresolusi 2000 DBU/µm dengan macro LEF beresolusi 1000 DBU/µm yang memicu kesalahan skala penempatan.</p>
  </details>
  <details>
  <summary><h3>D. Format Design Exchange Format (DEF) 5.8</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan status fisik rancangan yang berubah di setiap tahap implementasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan seksi utama berkas DEF untuk pertukaran posisi sel, jalur PDN, dan rute sinyal antar-alat EDA.</p>
  <h4>Poin bahasan</h4><p>Seksi <code>DIEAREA</code>, <code>ROW</code>, <code>TRACKS</code>, <code>GCELLGRID</code>, <code>COMPONENTS</code>, <code>PINS</code>, <code>SPECIALNETS</code>, <code>NETS</code>, serta status penempatan (<code>PLACED</code>, <code>FIXED</code>, <code>COVER</code>, <code>UNPLACED</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>DEF (Design Exchange Format) 5.8; status objek <code>FIXED</code> mengunci lokasi komponen agar tidak digeser alat placement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur inspeksi DEF pasca-floorplan: (1) konfirmasi <code>DIEAREA</code> dan baris <code>ROW</code> sel standar; (2) pastikan semua makro dan pad I/O berstatus <code>FIXED</code>; (3) ekspor DEF di setiap milestone (<code>floorplan.def</code>, <code>placed.def</code>, <code>cts.def</code>, <code>routed.def</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada <code>DIEAREA ( 0 0 ) ( 1000000 1000000 )</code> dengan <code>UNITS DISTANCE MICRONS 1000</code>, ukuran die adalah $1000\ \mu\text{m} \times 1000\ \mu\text{m} = 1{,}0\text{ mm}^2$. Latihan: Tentukan luas die dalam $\text{mm}^2$ untuk <code>DIEAREA ( 0 0 ) ( 2400000 1600000 )</code> pada skala $2000\text{ DBU}/\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format topeng biner GDSII/OASIS (dibahas pada Bab 21).</p>
  <h4>Keterkaitan</h4><p>Menjadi format pertukaran utama antara OpenROAD, Innovus, IC Compiler II, dan alat ekstraksi parasitik (Bab 14). (Sumber: Cadence LEF/DEF 5.8 Language Reference.)</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah status makro SRAM menjadi <code>FIXED</code> sebelum global placement sehingga makro tergeser ke tengah area sel standar.</p>
  </details>
  <details>
  <summary><h3>E. Konsistensi Input Multi-Corner Multi-Mode (MCMM) dan Signoff View</h3></summary>
  <p><strong>Catatan:</strong> Menyusun konfigurasi sudut proses-tegangan-suhu (PVT) dan mode operasi yang konsisten pada alat P&amp;R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keterkaitan netlist, Liberty <code>.lib</code>, SDC, dan berkas parasitik RC (<code>CapTable</code>/<code>TluPlus</code>) pada setiap view analisis.</p>
  <h4>Poin bahasan</h4><p>Mode fungsional, <em>scan shift/capture</em>, sudut <em>fast-fast</em> (FF) untuk <em>hold</em>, <em>slow-slow</em> (SS) untuk <em>setup</em>, serta <code>TLUPlus</code>/QRC techfile.</p>
  <h4>Definisi &amp; notasi</h4><p>View timing $V_i = (\text{Mode}_m, \text{Corner}_c, \text{RC\_Corner}_r)$; pemetaan PVT (<em>Process, Voltage, Temperature</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi input sebelum floorplan: (1) jalankan <code>check_timing</code> dan <code>check_design</code> tanpa error <em>missing liberty/SDC</em>; (2) aktifkan minimal satu view setup terburuk (SS/Vmin) dan satu view hold terburuk (FF/Vmax); (3) periksa <em>scaling</em> unit waktu dan kapasitansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kombinasi 2 mode (<code>func</code>, <code>test</code>), 2 sudut PVT (<code>SS_0p72V_125C</code>, <code>FF_0p88V_m40C</code>), dan 2 sudut RC (<code>Cmax</code>, <code>Cmin</code>) menghasilkan maksimal $2 \times 2 \times 2 = 8$ view; dalam optimasi awal umumnya dipilih 4 view kritis agar runtime terkendali. Latihan: Tentukan pasangan mode-PVT-RC terburuk untuk pemeriksaan <em>hold</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori pemodelan tabel NLDM/CCS maupun statistik POCV yang sudah dibahas tuntas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi optimasi sadar-timing di Bab 8, CTS (Bab 9–10), dan ECO (Bab 17). (Sumber: Kahng et al. 2022, Bab 8.1; dokumentasi Synopsys ICC2/Cadence Innovus.)</p>
  <h4>Kesalahan umum</h4><p>Mengoptimasi placement hanya pada sudut nominal (<em>typical</em>) sehingga pelanggaran setup dan hold baru muncul saat signoff akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Partisi Netlist dan Hierarki Fisik Desain Skala Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik membagi netlist ratusan ribu hingga jutaan gerbang menjadi blok-blok fisik terkelola untuk meminimalkan interkoneksi lintas blok dan menyeimbangkan ukuran area.</p>
  <details>
  <summary><h3>A. Pemodelan Netlist sebagai Hypergraph</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi netlist gerbang menjadi representasi matematis hypergraph guna keperluan algoritma partisi dan placement.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan edge graf biasa dari hyperedge multi-pin serta menghitung metrik <em>cut size</em> pada pembagian blok.</p>
  <h4>Poin bahasan</h4><p>Himpunan simpul $V$ (sel/makro), himpunan hyperedge $E$ (net), bobot simpul $w(v)$ (luas/daya), dan fungsi <em>cut</em> lintas partisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hypergraph $H=(V,E)$; <em>cut size</em> $c(P) = |\{e \in E : e \text{ memotong } \ge 2 \text{ partisi}\}|$; keseimbangan luas $(1-\epsilon)W/k \le W(P_i) \le (1+\epsilon)W/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi partisi: (1) bangun daftar hyperedge dari netlist; (2) tetapkan bobot luas tiap simpul; (3) periksa batasan keseimbangan $\epsilon$ (lazim 2%–5%); (4) hitung total net yang terpotong (<em>cut</em>) dan <em>pin count</em> per partisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu net 4-pin terhubung ke sel A dan B di partisi $P_1$ serta sel C dan D di partisi $P_2$. Dalam model hypergraph, net ini dihitung sebagai tepat $1$ <em>cut</em>; dalam model <em>clique</em> ia menghasilkan $2 \times 2 = 4$ <em>edge</em> terpotong. Latihan: Jika suatu blok memiliki total luas $1000\ \mu\text{m}^2$ dibagi menjadi 2 partisi dengan toleransi $\epsilon = 5\%$, tentukan rentang luas sah tiap partisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori graf abstrak umum di luar aplikasi netlist VLSI.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi algoritma Fiduccia-Mattheyses (2.B), multilevel partitioning (2.C), dan global placement (Bab 7). (Sumber: Kahng et al. 2022, Bab 2.1.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot simpul seragam (jumlah instance) padahal blok mengandung SRAM dan sel besar yang mendominasi luas area.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Kernighan-Lin dan Fiduccia-Mattheyses (FM)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan algoritma iteratif penukaran simpul (KL) dan pemindahan sel tunggal berbasis <em>gain</em> (FM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>gain</em> perpindahan sel menggunakan struktur <em>bucket list</em> serta kompleksitas waktu tiap iterasi.</p>
  <h4>Poin bahasan</h4><p><em>Gain</em> $g(v)$, simpul terkunci (<em>locked</em>), <em>bucket list</em>, dan prefix sum maksimum untuk keluar dari minimum lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada FM, $g(v) = FS(v) - TE(v)$ dengan $FS(v)$ jumlah net yang seluruh pin lainnya di partisi tujuan dan $TE(v)$ jumlah net yang seluruh pinnya di partisi asal; kompleksitas $O(|P|)$ per <em>pass</em> dengan $|P|$ total pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah satu <em>pass</em> FM: (1) hitung $g(v)$ semua simpul dan masukkan ke <em>bucket list</em>; (2) pilih simpul bebas dengan $g(v)$ tertinggi yang menjaga keseimbangan area; (3) kunci simpul dan perbarui $g$ tetangganya; (4) simpan urutan perpindahan dengan jumlah <em>gain</em> kumulatif tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simpul $v$ terhubung ke 3 net <em>cut</em> yang menjadi tidak terpotong jika $v$ dipindah ($FS=3$) dan 1 net internal yang akan terpotong ($TE=1$). Maka $g(v) = 3 - 1 = +2$. Latihan: Jika $v$ terhubung ke 2 net internal dan 1 net <em>cut</em> yang masih punya pin lain di kedua sisi, tentukan nilai $g(v)$.</p>
  <h4>Batas Cakupan</h4><p>Implementasi detail struktur data bahasa C++ berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Konsep <em>move gain</em> dipakai kembali pada optimasi <em>detailed placement</em> (Bab 8). (Sumber: Kahng et al. 2022, Bab 2.2–2.3; Sherwani 1999, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menghentikan <em>pass</em> FM segera saat menemukan <em>gain</em> negatif tunggal, padahal langkah negatif sementara dapat membuka <em>gain</em> positif lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Multilevel Partitioning (Coarsening–Initial–Uncoarsening)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi pemecahan masalah partisi untuk netlist jutaan sel dengan pendekatan hierarkis bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus <em>coarsening</em>, partisi awal, dan <em>refinement</em> bertahap (seperti pada hMETIS dan KaHyPar).</p>
  <h4>Poin bahasan</h4><p>Pencocokan <em>heavy-edge matching</em>, klaster simpul, rasio penyusutan (<em>coarsening ratio</em>), dan proyeksi balik solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah simpul tingkat $l+1$: $|V_{l+1}| \approx \alpha |V_l|$ dengan $\alpha \in [0{,}5, 0{,}65]$; penyusutan berhenti saat $|V_L|$ cukup kecil (mis. $&lt; 200$ simpul).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur multilevel: (1) gabungkan pasangan simpul yang berbagi banyak net atau bobot besar secara rekursif; (2) jalankan FM/spectral pada graf paling kasar; (3) proyeksikan hasil ke graf lebih halus dan lakukan <em>FM refinement</em> di tiap tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Netlist dengan $1{,}000{,}000$ sel disusutkan dengan $\alpha = 0{,}55$ per tingkat. Setelah $14$ tingkat, jumlah simpul menjadi $10^6 \times 0{,}55^{14} \approx 232$ simpul yang sangat cepat dipartisi. Latihan: Berapa tingkat yang dibutuhkan agar $500{,}000$ sel menyusut di bawah $500$ sel dengan $\alpha = 0{,}5$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan model <em>graph neural network</em> untuk partisi otomatis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan batas partisi fisik blok untuk tahap <em>hierarchical floorplanning</em> (2.D dan Bab 3). (Sumber: Kahng et al. 2022, Bab 2.5.)</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>coarsening</em> acak tanpa mempertimbangkan bobot net sehingga kualitas <em>cut</em> menurun drastis.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Hierarkis vs. Flat Physical Implementation</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan suatu SoC dikerjakan secara <em>flat</em> dalam satu sesi P&amp;R atau dipecah ke blok fisik hierarkis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan memori komputasi, waktu kompilasi, kualitas PPA lintas batas, dan pengelolaan <em>feedthrough</em>.</p>
  <h4>Poin bahasan</h4><p><em>Flat implementation</em>, <em>hierarchical block abstraction</em>, ILM (<em>Interface Logic Model</em>), <em>budgeting timing</em> antar-blok, dan <em>abutted vs. channeled floorplan</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran waktu batas blok: $T_{\text{req, out}} = T_{\text{clk}} - T_{\text{ext}} - T_{\text{setup}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan arsitektur: (1) gunakan <em>flat</em> untuk desain $&lt; 1$–$2$ juta instance atau bila batas runtime masih memadai; (2) gunakan hierarkis untuk SoC multi-subsistem guna memungkinkan eksekusi paralel dan isolasi perubahan lokal; (3) buat ILM/ETM saat perakitan <em>top-level</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SoC berisi 4 inti CPU identik masing-masing $1{,}5$ juta sel dan subsistem memori $2$ juta sel. Pendekatan hierarkis memungkinkan implementasi 1 inti CPU sekali lalu di-instansiasi 4 kali, menghemat waktu komputasi dan memori $&gt; 50\%$ dibanding <em>flat</em> $8$ juta sel. Latihan: Sebutkan 2 risiko penutupan timing pada <em>abutted floorplan</em> tanpa <em>channel</em>.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan hanya pada pemilihan arsitektur fisik; sintesis logika modul RTL tetap di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Langsung menentukan topologi lantai chip dan penempatan blok pada Bab 3. (Sumber: Kahng et al. 2022, Bab 2.6; dokumentasi Synopsys ICC2 Hierarchical Flow.)</p>
  <h4>Kesalahan umum</h4><p>Membagi batas partisi di tengah jalur <em>critical path</em> berfrekuensi tinggi yang memicu lonjakan penalti <em>delay</em> lintas blok.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi Feedthrough dan Estimasi Koneksi Antar-Blok</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan jalur sinyal lintas blok tanpa mengganggu kepadatan routing di dalam blok yang dilewati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan kanal <em>feedthrough</em>, penempatan <em>repeater/buffer</em> lintas batas, dan pencatatan pin virtual.</p>
  <h4>Poin bahasan</h4><p><em>Feedthrough net</em>, <em>channel width</em>, <em>repeater station</em>, dan aturan <em>over-the-block routing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi lebar kanal: $W_{\text{ch}} = \frac{N_{\text{net}} \cdot p_{\text{track}}}{L_{\text{avail}}}$ dengan $p_{\text{track}}$ <em>pitch</em> jalur logam dan $L_{\text{avail}}$ jumlah lapisan routing tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alokasi <em>feedthrough</em>: (1) ekstrak matriks konektivitas antar-blok dari netlist; (2) identifikasi bus lebar lintas blok non-tetangga; (3) sisipkan <em>port feedthrough</em> terdaftar atau kanal khusus sebelum blok dikunci untuk P&amp;R independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebanyak $N_{\text{net}} = 256$ sinyal bus harus melintas di antara dua blok menggunakan 4 lapisan horizontal ber-<em>pitch</em> $0{,}20\ \mu\text{m}$. Diperlukan lebar jalur bersih minimal $(256 / 4) \times 0{,}20 = 12{,}8\ \mu\text{m}$ (sekitar $20\ \mu\text{m}$ dengan margin <em>shielding</em> dan <em>via</em>). Latihan: Hitung lebar kanal jika $N_{\text{net}} = 128$, 2 lapisan, <em>pitch</em> $0{,}16\ \mu\text{m}$, dan margin $30\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup routing detail interkoneksi intra-blok (Bab 12–13).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan penting saat menggambar dimensi blok di Bab 3 (Floorplanning). (Sumber: Wang et al. 2009, Bab 10; Cadence Innovus Hierarchical User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Melupakan sisipan <em>buffer/repeater</em> pada jalur <em>feedthrough</em> panjang sehingga sinyal mengalami pelanggaran <em>max_transition</em> dan <em>crosstalk</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perencanaan Chip (Floorplanning) dan Penempatan Makro</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan ukuran die/core, aspek rasio, representasi floorplan kombinatorik, serta aturan penempatan makro SRAM/IP keras agar menyisakan area logika yang mulus dan minim kongesti.</p>
  <details>
  <summary><h3>A. Ukuran Die, Core, Aspect Ratio, dan Margin Die-to-Core</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi fisik chip dan rasio lebar-tinggi (<em>aspect ratio</em>) sesuai target paket dan luas sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar ($W$), tinggi ($H$), <em>aspect ratio</em> ($AR$), dan celah <em>core-to-die</em> untuk cincin I/O serta <em>seal ring</em>.</p>
  <h4>Poin bahasan</h4><p>Die area, core area, <em>aspect ratio</em> $AR = H/W$, <em>core utilization</em> $U$, dan jarak <em>core margin</em> ($m_L, m_R, m_T, m_B$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A_{\text{core}} = W \cdot H$ dan $AR = H/W$, maka $W = \sqrt{A_{\text{core}}/AR}$ dan $H = \sqrt{A_{\text{core}} \cdot AR}$; luas die $A_{\text{die}} = (W + m_L + m_R)(H + m_T + m_B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan dimensi: (1) jumlahkan luas sel standar dan seluruh makro keras; (2) bagi dengan target utilisasi awal (umumnya $55\%$–$70\%$); (3) pilih $AR$ mendekati $1{,}0$ atau mengikuti batas <em>pin count</em>/<em>package cavity</em>; (4) tambahkan <em>core margin</em> untuk PDN ring, I/O ring, dan <em>seal ring</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total luas sel standar dan makro adalah $2{,}80\text{ mm}^2$ dengan target utilisasi $U = 0{,}70$, sehingga $A_{\text{core}} = 4{,}00\text{ mm}^2$. Untuk $AR = 1{,}0$, $W = H = 2000\ \mu\text{m}$. Dengan margin $100\ \mu\text{m}$ di keempat sisi, ukuran die menjadi $2200\ \mu\text{m} \times 2200\ \mu\text{m} = 4{,}84\text{ mm}^2$. Latihan: Hitung $W$ dan $H$ inti jika $A_{\text{core}} = 6{,}0\text{ mm}^2$ dan $AR = 1{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan spesifikasi <em>bonding wire</em> dan paket keramik/BGA berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter awal yang ditulis ke seksi <code>DIEAREA</code> dan <code>ROW</code> pada berkas DEF (Bab 1.D). (Sumber: Kahng et al. 2022, Bab 3.1; Weste &amp; Harris 2011.)</p>
  <h4>Kesalahan umum</h4><p>Menetapkan chip terlalu memanjang ($AR &gt; 3$) tanpa alasan paket sehingga jarak sinyal ujung-ke-ujung dan <em>IR-drop</em> meningkat tajam.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Floorplan: Slicing Tree dan Sequence Pair</h3></summary>
  <p><strong>Catatan:</strong> Memahami representasi struktur data untuk optimasi lokasi blok persegi panjang bebas-tumpang-tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan ekspresi Polish ternormalisasi (<em>slicing floorplan</em>) dan <em>Sequence Pair</em> menjadi koordinat blok $(x_i, y_i)$.</p>
  <h4>Poin bahasan</h4><p><em>Slicing floorplan</em>, operator potongan <code>H</code>/<code>V</code>, <em>non-slicing floorplan</em>, <em>Sequence Pair</em> $(\Gamma_+, \Gamma_-)$, dan <em>constraint graph</em> $G_H, G_V$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Sequence Pair: blok $a$ di kiri $b$ jika $a$ mendahului $b$ di kedua $\Gamma_+$ dan $\Gamma_-$; blok $a$ di bawah $b$ jika $a$ mendahului $b$ di $\Gamma_-$ dan mengikuti $b$ di $\Gamma_+$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi Sequence Pair: (1) bangun graf kendala horizontal $G_H$ dan vertikal $G_V$ dari pasangan urutan; (2) jalankan <em>longest path</em> pada DAG $G_H$ untuk memperoleh koordinat $x_i$ dan lebar total $W$; (3) jalankan <em>longest path</em> pada $G_V$ untuk $y_i$ dan tinggi total $H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 3 blok $(A,B,C)$ dengan $\Gamma_+ = (A,B,C)$ dan $\Gamma_- = (C,A,B)$: pasangan $(A,B)$ muncul sama urutan di keduanya ($A$ di kiri $B$); $(C,A)$ terbalik ($C$ di bawah $A$); $(C,B)$ terbalik ($C$ di bawah $B$). Jika ukuran masing-masing $(w,h)=(4,2),(3,2),(5,3)$, maka $W = \max(4+3, 5) = 7$ dan $H = 3+2 = 5$. Latihan: Tentukan hubungan posisi relatif blok $B$ dan $C$ bila $\Gamma_+ = (B,A,C)$ dan $\Gamma_- = (B,C,A)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi penuh <em>simulated annealing</em> dalam bahasa C.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mekanisme di balik <em>floorplanner</em> otomatis sebelum intervensi manual perancang (3.C). (Sumber: Kahng et al. 2022, Bab 3.2–3.4.)</p>
  <h4>Kesalahan umum</h4><p>Membatasi pencarian hanya pada <em>slicing tree</em> sehingga tata letak <em>wheel</em> yang lebih rapat tidak dapat direpresentasikan.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Penempatan Makro (SRAM, PLL, Analog IP)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan blok makro berukuran besar dengan aturan akses pin, pemisahan domain, dan jalur data terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan <em>perimeter placement</em>, orientasi pin menghadap pusat logika, serta kanal antar-makro (<em>macro channel</em>).</p>
  <h4>Poin bahasan</h4><p><em>Hard macro</em>, orientasi <code>N/S/E/W/FN/FS/FE/FW</code>, <em>dataflow flying lines</em>, <em>macro channel</em>, dan <em>narrow channel avoidance</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar kanal antar-makro minimum umumnya memenuhi $W_{\text{ch}} \ge \frac{N_{\text{pin, eff}} \cdot p_{\text{track}}}{N_{\text{layer}}} + 2 d_{\text{halo}}$, atau ditutup blokade total jika terlalu sempit untuk sel standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa penempatan makro: (1) tempatkan makro di tepi inti (<em>perimeter</em>) agar area sel standar tetap satu kesatuan persegi panjang besar; (2) putar orientasi makro agar pin sinyal menghadap ke pusat logika; (3) kelompokkan makro berdasarkan konektivitas <em>flylines</em> dan domain <em>clock</em>/daya; (4) jaga makro analog/PLL di sudut jauh dari logika digital berisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua SRAM masing-masing memiliki 128 pin sinyal menghadap ke kanal bersama dengan 2 lapisan routing horizontal ber-<em>pitch</em> $0{,}2\ \mu\text{m}$. Lebar kanal minimum sinyal adalah $(256 / 2) \times 0{,}2 = 25{,}6\ \mu\text{m}$; jika ditambah ruang untuk 2 baris sel buffer dan halo $5\ \mu\text{m}$ tiap sisi, alokasikan kanal minimal $40\ \mu\text{m}$. Latihan: Tentukan orientasi yang benar bila pin SRAM berada di sisi kiri saat <code>R0</code> namun SRAM diletakkan menempel pada dinding kiri chip.</p>
  <h4>Batas Cakupan</h4><p>Desain internal rangkaian bit-cell SRAM dan PLL analog berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memastikan kelancaran tahap <em>global placement</em> (Bab 7) dan mencegah <em>hot-spot</em> kongesti routing (Bab 12). (Sumber: Kahng et al. 2022, Bab 3.5; dokumentasi Synopsys ICC2/OpenROAD.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan makro di tengah inti sehingga membelah area sel standar menjadi lorong sempit dan memaksa routing memutar panjang (<em>detour</em>).</p>
  </details>
  <details>
  <summary><h3>D. Keepout Margin (Halo), Placement Blockage, dan Routing Blockage</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan ruang kosong di sekeliling makro dan area sensitif untuk mencegah pelanggaran akses pin maupun DRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan <em>placement blockage</em> (<code>hard</code>, <code>soft</code>, <code>partial</code>) dari <em>keepout margin</em> relatif terhadap makro dan <em>routing blockage</em>.</p>
  <h4>Poin bahasan</h4><p><em>Placement halo/keepout margin</em>, <code>hard blockage</code> (melarang semua sel), <code>soft blockage</code> (hanya mengizinkan buffer optimasi/CTS), <code>partial blockage</code> (membatasi kepadatan), dan <em>routing blockage</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan lokal maksimum pada <code>partial blockage</code> bernilai $d_{\text{max}} \in [0, 1]$ (mis. <code>0.5</code> membatasi utilisasi area menjadi $\le 50\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan blokade: (1) berikan <em>halo</em> di sekeliling tiap makro (mis. $2$–$5\ \mu\text{m}$ pada sisi pin dan $1$–$2\ \mu\text{m}$ sisi non-pin); (2) pasang <code>hard blockage</code> di celah sempit antar-makro agar sel logika tidak terjebak; (3) gunakan <code>partial blockage</code> di sekitar sudut makro atau area padat pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Celah di antara dua makro lebarnya $10\ \mu\text{m}$ dan panjangnya $300\ \mu\text{m}$ dengan 120 pin di tiap sisi. Menempatkan sel standar di celah itu menyisakan jalur via/M1 yang tidak cukup, sehingga celah diberi <code>hard blockage</code> sementara <code>soft blockage</code> dipasang selebar $8\ \mu\text{m}$ di depan pin agar buffer penopang tetap bisa disisipkan pasca-placement. Latihan: Kapan <code>partial blockage 40%</code> lebih tepat daripada <code>hard blockage</code>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas blokade khusus <em>foundry metal fill</em> (dibahas di Bab 20).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan <em>macro placement</em> (3.C) dan mengendalikan kepadatan <em>global placement</em> (Bab 7). (Sumber: Cadence Innovus User Guide; OpenROAD Floorplan Docs.)</p>
  <h4>Kesalahan umum</h4><p>Memasang <code>hard blockage</code> di atas <em>macro channel</em> yang justru membutuhkan penyisipan <em>buffer repeater</em> untuk menutup timing.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Wirelength dan Pengukuran Kualitas Floorplan Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kualitas kandidat floorplan secara cepat sebelum menghabiskan waktu jam-jam di tahap routing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>Half-Perimeter Wirelength</em> (HPWL), rasio kanal kosong, dan evaluasi <em>early global route congestion</em>.</p>
  <h4>Poin bahasan</h4><p>HPWL, <em>rectilinear Steiner minimal tree</em> (RSMT), <em>macro pin access</em>, dan <em>flyline bundling</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{HPWL}(e) = (\max_{p \in e} x_p - \min_{p \in e} x_p) + (\max_{p \in e} y_p - \min_{p \in e} y_p)$; total HPWL $= \sum_{e \in E} \text{HPWL}(e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur evaluasi cepat: (1) jalankan <em>fast prototype placement</em> + <em>early timing/congestion check</em>; (2) bandingkan 2–3 variasi tata letak makro berdasarkan total HPWL, WNS awal, dan <em>overflow</em> kanal; (3) kunci floorplan terbaik ke <code>floorplan.def</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu net 3-pin berada pada koordinat $(10, 20)$, $(50, 80)$, dan $(90, 35)$ mikron. Maka $\text{HPWL} = (90-10) + (80-20) = 80 + 60 = 140\ \mu\text{m}$. Jika dibandingkan dengan tata letak makro lain yang menghasilkan $\text{HPWL} = 210\ \mu\text{m}$, tata letak pertama memangkas estimasi panjang kawat $33{,}3\%$. Latihan: Hitung HPWL untuk net 4-pin di $(0,5), (12,40), (30,10), (25,35)$.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti ekstraksi parasitik RC pasca-routing pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas sebelum memasuki perencanaan PDN (Bab 5) dan placement penuh (Bab 7). (Sumber: Kahng et al. 2022, Bab 3.3 &amp; 4.2.)</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan floorplan sudah baik hanya karena terlihat rapi secara visual tanpa memeriksa total HPWL dan <em>congestion map</em>.</p>
  </details>
  <details>
  <summary><h3>F. Floorplanning Multi-Voltage Domain dan Power Switch Region</h3></summary>
  <p><strong>Catatan:</strong> Mengatur penempatan fisik domain tegangan terpisah (<em>power domain</em>) pada chip berdaya rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kotak <em>voltage area</em>, isolasi antar-domain, <em>level shifter</em>, dan baris <em>power gating switch</em> sesuai spesifikasi UPF/CPF.</p>
  <h4>Poin bahasan</h4><p>UPF (<em>Unified Power Format</em>), <em>voltage area</em>, <em>isolation cell</em>, <em>level shifter</em>, <em>retention flip-flop</em>, dan <em>header/footer power switch</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan batas <em>voltage area</em> wajib menjaga jarak aman <em>well spacing</em> ($d_{\text{well}}$) antara dua <em>N-well</em> berpotensi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tata letak multi-VDD: (1) baca spesifikasi UPF untuk daftar <em>power domain</em> dan sinyal lintas domain; (2) tempatkan <em>voltage area</em> yang saling berkomunikasi secara berdekatan dengan bentuk persegi panjang sederhana; (3) sediakan margin untuk <em>isolation cell</em> dan <em>level shifter</em> di perbatasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Domain GPU bertegangan $0{,}75\text{ V}$ yang bisa dimatikan (<em>power-gated</em>) ditempatkan di sudut kanan atas inti dengan baris <em>header switch</em> setiap $40\ \mu\text{m}$ dan <em>always-on isolation cell</em> di sepanjang tepi kiri yang berbatasan dengan domain <em>Always-On</em> $0{,}90\text{ V}$. Latihan: Sebutkan akibat fisik jika sinyal lintas domain $0{,}75\text{ V} \to 0{,}90\text{ V}$ tidak memakai <em>level shifter</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan sintaksis UPF untuk simulasi RTL (ranah verifikasi fungsional).</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan perancangan jala daya PDN terpisah di Bab 5. (Sumber: IEEE Std 1801 UPF; Wang et al. 2009, Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan domain <em>power-gated</em> berbentuk huruf L berlekuk tajam yang menyulitkan jalur <em>power grid</em> dan menyebabkan <em>voltage drop</em> lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arsitektur Cincin I/O, Padframe, ESD, dan Penempatan Pin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan antarmuka fisik antara inti digital dan dunia luar melalui sel I/O, proteksi Electrostatic Discharge (ESD), perencanaan <em>bond pad</em>, dan penempatan pin tingkat blok.</p>
  <details>
  <summary><h3>A. Jenis Sel I/O, Padframe, dan Corner Cell</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen pembentuk cincin I/O (<em>pad ring</em>) pada chip <em>wire-bond</em> maupun <em>flip-chip</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan sel I/O sinyal, daya/ground inti (<code>VDD/VSS</code>), daya I/O (<code>VDDIO/VSSIO</code>), <em>IO filler</em>, dan <em>corner cell</em>.</p>
  <h4>Poin bahasan</h4><p>Bidirectional/Input/Output I/O cell, <em>power/ground pad</em>, <em>corner cell</em> (penyambung bus ESD/daya di sudut), dan <em>pad-limited vs. core-limited</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi <em>pad-limited</em> terjadi jika keliling minimum dari padframe $(N_{\text{pad}} \cdot p_{\text{pad}})$ melebihi keliling yang dibutuhkan inti $(2(W_{\text{core}}+H_{\text{core}}) + 8 m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan <em>padframe</em>: (1) hitung jumlah pad sinyal dan pad daya/ground; (2) periksa apakah desain <em>pad-limited</em> atau <em>core-limited</em>; (3) sisipkan <em>corner cell</em> di keempat sudut dan <em>IO filler</em> di celah antar-pad agar cincin daya I/O tersambung utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu chip memiliki $120$ pad dengan <em>pitch</em> $p_{\text{pad}} = 60\ \mu\text{m}$ (30 pad per sisi). Panjang minimum tiap sisi dari padframe adalah $30 \times 60 = 1800\ \mu\text{m}$ (ditambah lebar <em>corner cell</em> $150\ \mu\text{m}$ di dua ujung $\Rightarrow 2100\ \mu\text{m}$). Jika inti hanya membutuhkan $1400\ \mu\text{m} \times 1400\ \mu\text{m}$, chip bersifat <em>pad-limited</em>. Latihan: Tentukan jumlah pad maksimum per sisi bila ukuran die $3{,}0\text{ mm} \times 3{,}0\text{ mm}$, lebar <em>corner cell</em> $150\ \mu\text{m}$, dan <em>pitch</em> pad $50\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan rangkaian analog internal driver LVDS/PCIe di dalam sel I/O.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke penentuan <code>DIEAREA</code> (Bab 3.A) dan distribusi arus daya luar ke inti (Bab 5). (Sumber: Weste &amp; Harris 2011, Bab 13.6; Kahng et al. 2022, Bab 3.6.)</p>
  <h4>Kesalahan umum</h4><p>Menghapus <em>IO filler</em> sehingga cincin tegangan <em>pad-ring</em> terputus dan proteksi ESD gagal bekerja.</p>
  </details>
  <details>
  <summary><h3>B. Simultaneous Switching Noise (SSN) dan Rasio Pad Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan derau induktif pada jalur daya I/O akibat peralihan serentak banyak driver output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan lonjakan induktif (<em>ground bounce</em>) dan jumlah pad daya/ground minimum yang harus disisipkan di antara pad sinyal.</p>
  <h4>Poin bahasan</h4><p>Induktansi paket/bondwire $L_{\text{pkg}}$, SSN / <em>ground bounce</em> $V_{\text{bounce}}$, dan <em>SSO (Simultaneous Switching Outputs) guideline</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{bounce}} = N_{\text{sw}} \cdot L_{\text{eff}} \cdot \frac{di}{dt}$; untuk menurunkan $L_{\text{eff}}$, sejumlah $k$ pad ground paralel memberi $L_{\text{eff}} \approx L_{\text{bond}} / k$ (abaikan mutual).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penempatan pad daya I/O: (1) periksa panduan SSO dari vendor pustaka I/O; (2) sisipkan satu pasang pad <code>VDDIO/VSSIO</code> tiap $4$–$8$ pad output cepat; (3) kelompokkan pad output berkecepatan tinggi dekat dengan pad <code>VSSIO</code> untuk memperkecil <em>loop area</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $8$ pad output beralih bersamaan dengan $di/dt = 5\text{ mA/ns}$ per pad dan satu bondwire ground memiliki $L_{\text{bond}} = 2\text{ nH}$, maka $V_{\text{bounce}} = 8 \times 2\text{ nH} \times 5\text{ mA/ns} = 80\text{ mV}$. Jika dipecah menggunakan $2$ pad ground paralel (efektif $1\text{ nH}$), lonjakan turun menjadi $40\text{ mV}$. Latihan: Hitung $V_{\text{bounce}}$ bila $16$ output beralih dengan $di/dt = 4\text{ mA/ns}$ dan $L_{\text{eff}} = 1{,}5\text{ nH}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi SPICE paket-PCB penuh (Ranah <em>Signal/Power Integrity</em> papan).</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan pad <code>VDD/VSS</code> yang menjadi titik suplai <em>power grid</em> di Bab 5. (Sumber: Weste &amp; Harris 2011, Bab 13.6; Rabaey et al. 2003, Bab 12.)</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh pad daya di satu sisi chip sementara pad output cepat berjajar di sisi berseberangan tanpa ground return terdekat.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi ESD, Clamp Cell, dan Pencegahan Latch-Up</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tata letak sel I/O dan inti tahan terhadap pelepasan muatan elektrostatik (ESD) serta pemicu <em>latch-up</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan jalur arus <em>ESD clamp</em> antar-rail, resistansi seri jalur ESD, dan jarak <em>guard ring</em> terhadap struktur CMOS aktif.</p>
  <h4>Poin bahasan</h4><p>HBM (<em>Human Body Model</em>), CDM (<em>Charged Device Model</em>), <em>power clamp</em>, <em>dual-diode ESD</em>, <em>guard ring</em>, dan <em>latch-up</em> (struktur parasitik PNPN/SCR).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kualifikasi umum industri: HBM $\ge 2\text{ kV}$ (puncak arus $\approx 1{,}33\text{ A}$ melalui resistor ekivalen $1{,}5\text{ k}\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan fisik ESD/Latch-up: (1) pastikan <em>power clamp</em> terpasang kontinu di sepanjang <em>pad ring</em> dan setiap domain tegangan memiliki <em>ESD diode back-to-back</em> pada rail ground; (2) jaga lebar jalur logam menuju pad sesuai aturan <em>current density</em> ESD; (3) verifikasi keberadaan <em>guard ring</em> $p^+$/$n^+$ mengelilingi I/O dan blok analog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji HBM $2\text{ kV}$, arus puncak mencapai $2000\text{ V} / 1500\ \Omega \approx 1{,}33\text{ A}$ selama sekitar $150\text{ ns}$. Jika resistansi jalur bus ESD antara pad sinyal dan <em>clamp</em> adalah $1{,}5\ \Omega$, jatuh tegangan tambahan adalah $1{,}33 \times 1{,}5 = 2{,}0\text{ V}$, yang harus tetap berada di bawah tegangan rusak <em>gate oxide</em> tipis. Latihan: Mengapa <em>clamp</em> ESD harus ditempatkan lebih rapat jika <em>pad ring</em> sangat panjang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain transistor <em>snapback</em> internal sel ESD di tingkat PDK.</p>
  <h4>Keterkaitan</h4><p>Diverifikasi secara otomatis melalui aturan ERC/ESD pada Bab 18. (Sumber: Weste &amp; Harris 2011, Bab 4.7 &amp; 13.6; standar ANSI/ESDA/JEDEC JS-001.)</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan pin input gerbang logika inti langsung ke <em>bond pad</em> tanpa resistor seri dan dioda <em>clamp</em> ESD.</p>
  </details>
  <details>
  <summary><h3>D. Flip-Chip Bump Array dan Redistribusi (RDL)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan penempatan I/O dan daya antara <em>wire-bond</em> tepi dan <em>flip-chip</em> berbasis <em>bump area array</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan <em>pitch bump</em>, alokasi <em>bump</em> sinyal vs. daya/ground pada permukaan inti, serta pola <em>Redistribution Layer</em> (RDL).</p>
  <h4>Poin bahasan</h4><p>C4 bump, <em>micro-bump</em>, <em>under-bump metallization</em> (UBM), RDL (lapisan logam paling atas), dan <em>area-array I/O</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk array bujur sangkar ber-<em>pitch</em> $p_b$ pada area $W \times H$, kapasitas total bump adalah $N_b \approx \lfloor W/p_b \rfloor \times \lfloor H/p_b \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan <em>flip-chip</em>: (1) petakan grid <em>bump</em> dari tim paket; (2) distribusikan bump <code>VDD/VSS</code> merata di atas inti untuk memangkas jarak <em>IR-drop</em>; (3) tempatkan bump sinyal kecepatan tinggi dekat tepi makro PHY/SerDes; (4) rutekan RDL dari bump ke pin sel I/O di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah die $5\text{ mm} \times 5\text{ mm}$ menggunakan <em>flip-chip bump</em> ber-<em>pitch</em> $150\ \mu\text{m}$. Jumlah bump total adalah $\lfloor 5000/150 \rfloor^2 = 33 \times 33 = 1089$ bump, jauh melampaui batas ~300 pad pada <em>wire-bond</em> perimeter. Latihan: Hitung jumlah bump maksimum pada area $4\text{ mm} \times 3\text{ mm}$ dengan <em>pitch</em> $200\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan mekanis <em>thermal stress</em> solder ball di tingkat paket.</p>
  <h4>Keterkaitan</h4><p>Menyediakan koneksi vertikal padat yang sangat memperbaiki kinerja PDN di Bab 5. (Sumber: Kahng et al. 2022, Bab 3.6–3.7; Wang et al. 2009.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh <em>bump</em> sinyal analog tepat di atas area <em>clock/CPU switching</em> berisik tanpa isolasi <em>shield</em> ground.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Pin Blok (Block Pin Assignment) pada Alur Hierarkis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi, lapisan logam, dan jarak pin pada batas luar blok/makro hierarkis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan pin blok menghadap sumber/tujuan koneksinya sesuai lapisan <em>preferred routing direction</em>.</p>
  <h4>Poin bahasan</h4><p><em>Pin assignment</em>, <em>layer constraint</em>, <em>pin pitch</em>, <em>alignment</em>, dan <em>virtual pin</em> pada DEF.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi horizontal blok (atas/bawah) menggunakan lapisan logam berarah vertikal (mis. M2/M4); sisi vertikal (kiri/kanan) menggunakan lapisan berarah horizontal (mis. M3/M5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur <em>pin assignment</em>: (1) jalankan <em>top-level route</em> kasar atau analisis <em>flyline</em>; (2) tempatkan pin paralel dengan urutan bit bus rapi agar tidak bersilangan (<em>bus crossing</em>); (3) pastikan jarak antar-pin minimal $2 \times$ <em>track pitch</em> agar mudah diakses <em>detailed router</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bus 64-bit keluar dari sisi kanan blok menuju blok tetangga di kanannya. Pin ditempatkan berurutan dari atas ke bawah pada lapisan M3 (horizontal) setiap 2 <em>track</em> ($0{,}40\ \mu\text{m}$), memakan bentang vertikal $64 \times 0{,}40 = 25{,}6\ \mu\text{m}$ tanpa satu pun persilangan jalur. Latihan: Mengapa pin pada sisi atas blok sebaiknya tidak diletakkan di lapisan M3 jika M3 berarah horizontal?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas batas pin blok logika/makro; padframe paket eksternal dibahas di 4.A–4.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum blok hierarkis masuk ke <em>detailed placement</em> (Bab 8) dan routing (Bab 12). (Sumber: Kahng et al. 2022, Bab 3.6; Cadence LEF/DEF 5.8.)</p>
  <h4>Kesalahan umum</h4><p>Menaruh pin tepat di sudut blok atau menumpuk dua pin pada lapisan dan <em>track</em> yang bersebelahan sehingga gagal <em>pin access</em> saat routing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Jaringan Distribusi Daya (PDN) dan Perencanaan Power Grid</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perancangan topologi fisik jala daya (<code>VDD</code>/<code>VSS</code>) dari cincin daya hingga rel sel standar agar memenuhi batas jatuh tegangan statis/dinamis dan batas densitas arus elektromigrasi.</p>
  <details>
  <summary><h3>A. Arsitektur Ring, Stripe, Mesh, dan Follow-Pin Rail</h3></summary>
  <p><strong>Catatan:</strong> Membangun struktur hierarki distribusi daya tiga tingkat di dalam inti chip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lebar dan jarak <em>power ring</em>, <em>power stripe</em> vertikal/horizontal, serta <em>follow-pin rail</em> M1/M2 yang menyuplai setiap baris sel standar.</p>
  <h4>Poin bahasan</h4><p><em>Core ring</em>, <em>macro ring</em>, <em>power stripe</em>, <em>power mesh</em>, <em>follow-pin rail</em> (<code>VDD</code>/<code>VSS</code>), dan <em>staple/via stack</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi segmen stripe: $R_s \cdot L / W$; resistansi satu <em>via stack</em> dari M8 ke M1: $R_{\text{stack}} = \sum_{k=1}^{7} R_{\text{via},k} / n_k$ dengan $n_k$ jumlah <em>via cut</em> paralel di lapisan $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembangunan PDN: (1) bangun <em>core ring</em> pada dua lapisan logam atas; (2) tambahkan <em>macro ring</em> di sekeliling SRAM/IP keras; (3) gelar <em>power stripe</em> vertikal/horizontal berulang sebagai mesh; (4) rutekan <em>follow-pin rail</em> M1/M2 sepanjang baris sel dan hubungkan dengan <em>via stack</em> penuh di tiap persimpangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>Power stripe</em> vertikal M7 memiliki lebar $W = 4\ \mu\text{m}$, panjang $L = 1000\ \mu\text{m}$, dan $R_s = 0{,}04\ \Omega/\text{sq}$, sehingga resistansi ujung-ke-ujung adalah $0{,}04 \times (1000/4) = 10\ \Omega$. Dengan 10 titik suplai <em>bump</em> sepanjang jalur atau <em>mesh</em> rapat, resistansi efektif turun drastis di bawah $1\ \Omega$. Latihan: Jika jarak <em>stripe</em> horizontal M8 adalah $50\ \mu\text{m}$ pada inti setinggi $1000\ \mu\text{m}$, berapa pasang stripe <code>VDD/VSS</code> yang dibutuhkan?</p>
  <h4>Batas Cakupan</h4><p>Analisis transien dinamis <em>switching</em> penuh dan penutupan <em>IR-drop signoff</em> dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan stack logam dari Bab 1.B dan suplai pad/bump dari Bab 4. (Sumber: Kahng et al. 2022, Bab 3.7; Weste &amp; Harris 2011, Bab 13.4.)</p>
  <h4>Kesalahan umum</h4><p>Membuat <em>stripe</em> terlalu lebar dan terlalu rapat sehingga menghabiskan seluruh sumber daya <em>routing track</em> untuk sinyal logika.</p>
  </details>
  <details>
  <summary><h3>B. Perencanaan Anggaran Daya dan Estimasi Arus Inti</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kebutuhan arus rata-rata dan arus puncak inti dari anggaran daya blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus total, arus rata-rata per <em>stripe</em>, serta alokasi <em>overhead</em> routing untuk PDN.</p>
  <h4>Poin bahasan</h4><p>Daya dinamis $P_{\text{dyn}}$, daya statis $P_{\text{leak}}$, arus rata-rata $I_{\text{avg}}$, faktor aktivitas $\alpha$, dan persentase blokade <em>track</em> PDN.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{avg}} = P_{\text{total}} / V_{DD}$; estimasi arus puncak kasar $I_{\text{peak}} \approx \gamma I_{\text{avg}}$ dengan $\gamma$ umumnya $2$–$5$ (atau diambil dari profil simulasi <em>vector-based</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan anggaran arus: (1) kumpulkan daya blok dari laporan sintesis/estimasi awal; (2) bagi dengan $V_{DD}$ nominal (atau $V_{\min}$ untuk kasus terburuk); (3) hitung densitas arus per $\text{mm}^2$; (4) alokasikan persentase lapisan logam PDN (lazim $15\%$–$30\%$ di lapisan atas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu blok berdaya total $P = 1{,}2\text{ W}$ pada $V_{DD} = 0{,}8\text{ V}$ memiliki luas inti $4\text{ mm}^2$. Arus rata-rata adalah $I_{\text{avg}} = 1{,}2/0{,}8 = 1{,}5\text{ A}$, setara densitas arus $0{,}375\text{ A/mm}^2$. Jika dilayani oleh 25 <em>stripe</em> <code>VDD</code> merata, tiap <em>stripe</em> menyuplai rata-rata $60\text{ mA}$. Latihan: Hitung arus rata-rata per <em>stripe</em> bila $P = 0{,}9\text{ W}$, $V_{DD} = 0{,}9\text{ V}$, dan terdapat 20 <em>stripe</em> <code>VDD</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi <em>vectorless/vector-based power</em> pada alat signoff daya.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas lebar minimum <em>stripe</em> dan jumlah <em>via</em> di subbab 5.C–5.D. (Sumber: Rabaey et al. 2003, Bab 5 &amp; 9; Kahng et al. 2022, Bab 3.7.)</p>
  <h4>Kesalahan umum</h4><p>Merancang PDN hanya memakai daya dinamis rata-rata tanpa memasukkan arus <em>leakage</em> maupun faktor puncak <em>switching</em>.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Resistansi PDN vs. Routing Track</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kekuatan jaringan daya terhadap ketersediaan jalur routing sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model <em>effective pitch</em> untuk menghitung penurunan kapasitansi jalur sinyal akibat pemasangan <em>power stripe</em>.</p>
  <h4>Poin bahasan</h4><p><em>Track utilization overhead</em>, <em>IR-drop limit</em> (biasanya $2\%$–$5\%$ dari $V_{DD}$), dan <em>stripe pitch vs. width</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase kehilangan track oleh PDN di satu lapisan: $\eta_{\text{PDN}} = \frac{2(W_{\text{stripe}} + S_{\text{stripe}})}{P_{\text{grid}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi <em>trade-off</em>: (1) hitung $\eta_{\text{PDN}}$ pada lapisan tengah (M4–M6); (2) jaga $\eta_{\text{PDN}} \le 20\%$ pada lapisan sinyal kritis; (3) utamakan memperbanyak <em>stripe</em> sempit-rapat di atas logam atas dibanding sedikit <em>stripe</em> sangat lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lapisan M6 dengan pasangan stripe <code>VDD</code>/<code>VSS</code> masing-masing lebar $W = 1{,}6\ \mu\text{m}$, <em>spacing</em> tepi ke sinyal $S = 0{,}4\ \mu\text{m}$, dan periode pengulangan $P_{\text{grid}} = 40\ \mu\text{m}$, kehilangan jalur sinyal adalah $\eta_{\text{PDN}} = 2(1{,}6+0{,}4)/40 = 10\%$, menyisakan $90\%$ track untuk routing. Latihan: Tentukan $\eta_{\text{PDN}}$ jika $W = 3{,}0\ \mu\text{m}$, $S = 0{,}5\ \mu\text{m}$, dan $P_{\text{grid}} = 35\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan RLC penuh untuk <em>inductive ringing</em> papan.</p>
  <h4>Keterkaitan</h4><p>Langsung memengaruhi keberhasilan <em>global routing</em> pada Bab 12. (Sumber: Kahng et al. 2022, Bab 3.7; dokumentasi OpenROAD <code>pdngen</code>.)</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan <em>power mesh</em> rapat di lapisan M2–M3 sehingga memblokir pin akses sel standar dan memicu ratusan DRC <em>short/spacing</em>.</p>
  </details>
  <details>
  <summary><h3>D. Sambungan Via Stack, Via Pillar, dan Koneksi Makro</h3></summary>
  <p><strong>Catatan:</strong> Memastikan transisi vertikal arus dari logam atas ke pin sel standar dan makro bebas dari hambatan <em>via</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah <em>via cut</em> paralel dan resistansi total tumpukan <em>via</em> pada setiap titik persimpangan <em>power mesh</em>.</p>
  <h4>Poin bahasan</h4><p><em>Via array</em>, <em>cut resistance</em> $R_{\text{cut}}$, <em>multi-cut via</em>, dan <em>power pin connection</em> pada makro.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk array $m \times n$ <em>cut</em> via identik pada lapisan $k$, resistansi efektif $R_{k,\text{eff}} = R_{\text{cut},k} / (m \cdot n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi <em>via stack</em>: (1) pastikan alat <code>pdngen</code>/PG router membuat <em>via array</em> maksimum yang muat di area tumpang-tindih <em>stripe</em>; (2) jangan biarkan <em>single-cut via</em> di jalur daya utama; (3) periksa <em>floating stripe</em> atau pin makro yang belum tersambung (<em>connectivity check</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu <em>cut</em> via V4 memiliki resistansi $R_{\text{cut}} = 4\ \Omega$ dan batas arus EM $0{,}2\text{ mA}$. Jika sebuah titik persimpangan membawa arus $1{,}6\text{ mA}$, diperlukan minimal $1{,}6 / 0{,}2 = 8$ <em>cut</em> (mis. array $3 \times 3 = 9$ cut), sehingga resistansi turun menjadi $4/9 \approx 0{,}44\ \Omega$. Latihan: Hitung resistansi efektif array $2 \times 4$ via jika $R_{\text{cut}} = 3{,}2\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan <em>double-patterning</em> warna topeng pada <em>via</em> sub-7nm.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum menjalankan analisis <em>IR-drop</em> awal maupun <em>signoff</em> (Bab 16). (Sumber: Weste &amp; Harris 2011, Bab 3.3 &amp; 13.4; Cadence Innovus PDN Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menyisakan sambungan M4–M1 berupa satu <em>via cut</em> tunggal pada persimpangan <em>stripe</em> besar yang segera gagal uji EM.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitor Dekopling (Decap) di Dalam Inti</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kapasitor lokal untuk menyangga lonjakan arus transien frekuensi tinggi di sekitar logika aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas <em>decap</em> yang diperlukan guna menekan jatuh tegangan dinamis ($\Delta V$) selama jendela <em>switching</em>.</p>
  <h4>Poin bahasan</h4><p><em>On-chip decap cell</em>, <em>MOScap</em>, <em>MIMcap</em>, <em>charge sharing</em>, dan penempatan <em>decap</em> dekat blok beraktivitas tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = C_{\text{decap}} \cdot \Delta V = I_{\text{peak}} \cdot \Delta t \implies C_{\text{decap}} \ge \frac{I_{\text{peak}} \cdot \Delta t}{\Delta V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alokasi <em>decap</em>: (1) sisipkan <em>decap cell</em> di ruang kosong baris sel standar dan di sekitar makro SRAM; (2) prioritaskan <em>decap</em> dekat <em>clock driver</em> dan jalur data kritis; (3) periksa peningkatan <em>gate leakage</em> dari <em>MOScap</em> terhadap anggaran daya statis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah klaster logika menarik lonjakan arus $I_{\text{peak}} = 50\text{ mA}$ selama $\Delta t = 200\text{ ps}$ dengan batas jatuh tegangan $\Delta V = 50\text{ mV}$. Diperlukan kapasitansi dekopling lokal minimal $C_{\text{decap}} = (0{,}05 \times 200 \times 10^{-12}) / 0{,}05 = 200\text{ pF}$. Latihan: Hitung $C_{\text{decap}}$ jika $I_{\text{peak}} = 80\text{ mA}$, $\Delta t = 150\text{ ps}$, dan $\Delta V = 40\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kapasitor diskrit SMD pada PCB maupun paket interposer.</p>
  <h4>Keterkaitan</h4><p>Bekerja sama dengan pengisian <em>filler cell</em> di Bab 6 dan <em>dynamic IR-drop</em> di Bab 16. (Sumber: Rabaey et al. 2003, Bab 9; Weste &amp; Harris 2011, Bab 13.4.)</p>
  <h4>Kesalahan umum</h4><p>Mengisi seluruh celah inti dengan <em>MOScap</em> oksida tipis sehingga arus bocor (<em>leakage</em>) melonjak melampaui target daya siaga.</p>
  </details>
  <details>
  <summary><h3>F. Power Gating Grid dan Switch Mesh (Header/Footer)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur fisik saklar daya pada blok yang dimatikan saat mode tidur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah sel <em>power switch</em> (MTCMOS) agar <em>IR-drop</em> tambahan saat blok aktif tetap dalam batas spesifikasi.</p>
  <h4>Poin bahasan</h4><p><em>Virtual VDD</em> (<code>VVDD</code>), <em>header switch</em> (PMOS), <em>footer switch</em> (NMOS), <em>daisy-chain enable</em>, dan <em>inrush current</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi total saklar paralel: $R_{\text{sw, total}} = R_{\text{on}} / N_{\text{sw}} \le \Delta V_{\text{sw}} / I_{\text{peak}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur implementasi <em>power switch</em>: (1) pasang <em>power switch</em> secara berkala membentuk kolom atau jala di atas <code>VVDD</code>; (2) batasi jatuh tegangan saklar maksimal $1\%$–$2\%$ dari $V_{DD}$; (3) rangkai sinyal <em>enable</em> secara <em>daisy-chain</em> bertahap (<em>coarse/fine</em>) untuk meredam <em>inrush current</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah domain daya menarik $I = 100\text{ mA}$ dan mengizinkan jatuh tegangan di saklar maksimal $\Delta V_{\text{sw}} = 10\text{ mV}$ ($R_{\text{sw, total}} \le 0{,}1\ \Omega$). Jika tiap <em>header switch</em> memiliki $R_{\text{on}} = 25\ \Omega$, dibutuhkan minimal $N_{\text{sw}} = 25 / 0{,}1 = 250$ sel saklar. Latihan: Jika $R_{\text{on}} = 20\ \Omega$, $I = 160\text{ mA}$, dan $\Delta V_{\text{sw}} = 16\text{ mV}$, hitung $N_{\text{sw}}$ minimum.</p>
  <h4>Batas Cakupan</h4><p>Protokol <em>retention</em> dan verifikasi fungsional mode daya rendah berada di luar cakupan fisik ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata letak <em>voltage area</em> pada Bab 3.F dan diuji ulang di Bab 16. (Sumber: Wang et al. 2009, Bab 8; Weste &amp; Harris 2011, Bab 6.3.)</p>
  <h4>Kesalahan umum</h4><p>Menyalakan seluruh <em>power switch</em> serentak tanpa <em>daisy-chain</em> sehingga <em>inrush current</em> menjatuhkan tegangan domain tetangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sel Standar, Site/Row, Tap Cell, Endcap, dan Sel Khusus Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan struktur fisik pustaka sel standar serta kewajiban menyisipkan sel-sel infrastruktur (tap, endcap, tie, filler, spare) agar tata letak sah secara kelistrikan dan aturan DRC.</p>
  <details>
  <summary><h3>A. Anatomi Fisik Sel Standar, Track Height, dan Site/Row</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan geometri sel standar serta cara baris (<em>row</em>) sel disusun bolak-balik (<em>flipped</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tinggi sel dari jumlah <em>routing track</em> horizontal dan memverifikasi penyelarasan <em>N-well</em>/<em>P-well</em> antar-baris.</p>
  <h4>Poin bahasan</h4><p><em>Site</em>, <em>row</em>, orientasi <code>R0</code>/<code>MX</code>, <em>track height</em> (mis. <code>7T</code>, <code>9T</code>, <code>12T</code>), <em>power rail sharing</em>, dan <em>placement grid</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sel standar: $H_{\text{cell}} = N_{\text{track}} \times p_{M2}$ (untuk konvensi track M2/M1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi baris: (1) pastikan baris ganjil dan genap dipasang <em>flip</em> vertikal (<code>R0</code>/<code>MX</code>) agar rel <code>VDD</code> dan <code>VSS</code> saling berbagi; (2) periksa lebar semua sel merupakan kelipatan bulat lebar <em>site</em> minimum; (3) pastikan orientasi sel seragam saat <em>legalization</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pustaka sel standar <code>9T</code> dengan <em>pitch</em> horizontal $0{,}14\ \mu\text{m}$ memiliki tinggi sel $H_{\text{cell}} = 9 \times 0{,}14 = 1{,}26\ \mu\text{m}$. Jika lebar <em>site</em> minimum adalah $0{,}20\ \mu\text{m}$, sebuah gerbang <code>INV_X1</code> 3-site memiliki luas $3 \times 0{,}20 \times 1{,}26 = 0{,}756\ \mu\text{m}^2$. Latihan: Hitung tinggi dan luas sel 4-site pada pustaka <code>12T</code> dengan <em>pitch</em> $0{,}12\ \mu\text{m}$ dan lebar <em>site</em> $0{,}18\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Perancangan tata letak transistor dalam sel standar tidak menjadi fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan geometris dasar yang mengikat seluruh <em>placement</em> pada Bab 7–8. (Sumber: Weste &amp; Harris 2011, Bab 1.5; Cadence LEF/DEF 5.8.)</p>
  <h4>Kesalahan umum</h4><p>Menyusun dua baris sel berturut-turut tanpa membalik orientasi vertikal sehingga rel <code>VDD</code> dan <code>VSS</code> langsung mengalami <em>short</em>.</p>
  </details>
  <details>
  <summary><h3>B. Well-Tap Cell dan Pencegahan Latch-Up Inti</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap transistor CMOS dalam inti memiliki koneksi substrat (<code>P-well</code>) dan <code>N-well</code> dalam jarak aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>pitch</em> pemasangan <em>tap cell</em> (<em>tap-to-tap distance</em>) sesuai aturan desain <em>latch-up</em> PDK.</p>
  <h4>Poin bahasan</h4><p><em>Tapless standard cell</em>, <em>well-tap cell</em>, <em>substrate tie</em>, <em>checkerboard vs. column placement</em>, dan <em>maximum well-tap distance</em> $d_{\text{tap}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pola <em>checkerboard</em> (zig-zag), jarak maksimum dari titik mana pun di dalam baris ke <em>tap cell</em> terdekat tidak boleh melebihi $d_{\text{tap}}$ (biasanya $15$–$30\ \mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyisipan <em>tap cell</em>: (1) baca aturan $d_{\text{tap}}$ pada DRM PDK; (2) jalankan penyisipan <em>tap cell</em> tepat setelah <em>floorplan</em> dan sebelum <em>global placement</em>; (3) pastikan <em>tap cell</em> juga terpasang ulang di tepi lubang <em>macro blockage</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aturan PDK menetapkan jarak maksimum ke <em>tap cell</em> $d_{\text{tap}} = 20\ \mu\text{m}$ dengan toleransi margin. Jika dipasang pola kolom berulang setiap $P_{\text{tap}} = 38\ \mu\text{m}$, titik terjauh di tengah baris berjarak $19\ \mu\text{m} &lt; 20\ \mu\text{m}$ sehingga aturan <em>latch-up</em> terpenuhi. Latihan: Tentukan jarak <em>pitch</em> maksimum kolom <em>tap</em> jika aturan PDK membatasi $d_{\text{tap}} = 15\ \mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup <em>guard ring</em> khusus I/O berarus tinggi (sudah dibahas di Bab 4.C).</p>
  <h4>Keterkaitan</h4><p>Wajib dilakukan sebelum <em>global placement</em> (Bab 7) dan diperiksa ulang pada DRC Bab 18. (Sumber: Weste &amp; Harris 2011, Bab 4.7; OpenROAD <code>tapcell</code> Docs.)</p>
  <h4>Kesalahan umum</h4><p>Menghapus sel <em>well-tap</em> saat optimasi area atau lupa memasangnya di sekitar potongan baris dekat makro SRAM.</p>
  </details>
  <details>
  <summary><h3>C. Endcap Cell dan Kontinuitas N-Well di Tepi Baris</h3></summary>
  <p><strong>Catatan:</strong> Melindungi tepi baris sel standar dari efek ujung litografi dan menjaga kontinuitas <em>well</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang <em>endcap/boundary cell</em> di kedua ujung setiap baris serta di batas atas/bawah area blok.</p>
  <h4>Poin bahasan</h4><p><em>Endcap cell</em> (kiri/kanan), <em>well-edge boundary cell</em>, <em>STI stress relief</em>, dan <em>boundary check</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar <em>endcap</em> ditambahkan pada kedua ujung tiap baris: $L_{\text{aktif}} = L_{\text{row}} - 2 W_{\text{endcap}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemasangan: (1) tempatkan <em>endcap cell</em> otomatis di ujung kiri dan kanan semua baris, termasuk baris yang terpotong makro; (2) tandai <em>endcap</em> berstatus <code>FIXED</code>; (3) verifikasi tidak ada sel aktif yang melampaui tepi <em>endcap</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah baris sel memiliki panjang total $200\ \mu\text{m}$ dan <em>endcap cell</em> memiliki lebar $1{,}2\ \mu\text{m}$ di masing-masing ujung. Panjang bersih yang tersedia untuk <em>site</em> sel aktif adalah $200 - 2(1{,}2) = 197{,}6\ \mu\text{m}$. Latihan: Berapa sisa panjang baris untuk sel aktif jika $L_{\text{row}} = 150\ \mu\text{m}$ dan lebar <em>endcap</em> kiri/kanan masing-masing $0{,}8\ \mu\text{m}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika <em>shallow trench isolation</em> (STI) di pabrik semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Dipasang berbarengan dengan <em>tap cell</em> (6.B) sebelum <em>placement</em> (Bab 7). (Sumber: Dokumentasi Synopsys ICC2/Cadence Innovus Boundary Cells.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang <em>endcap</em> pada baris yang terpotong oleh <em>hard macro</em>, memicu ratusan error DRC <em>well extension</em>.</p>
  </details>
  <details>
  <summary><h3>D. Tie-High/Tie-Low Cell dan Pembatasan Fanout Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Mengikat pin input yang bernilai logika konstan <code>1</code>/<code>0</code> secara aman tanpa menghubungkannya langsung ke rail daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti koneksi langsung <code>VDD</code>/<code>VSS</code> ke <em>gate</em> transistor dengan sel <em>tie-high</em>/<em>tie-low</em> sesuai batas <em>max fanout</em> dan <em>max distance</em>.</p>
  <h4>Poin bahasan</h4><p><em>Tie-hi/tie-lo cell</em>, proteksi <em>gate oxide</em> terhadap lonjakan rail daya/ESD, dan <code>max_fanout</code>/<code>max_distance</code> tie.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap <em>tie cell</em> melayani paling banyak $F_{\max}$ pin (lazim $8$–$16$) dalam radius jarak $d_{\max}$ (lazim $20$–$50\ \mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyisipan: (1) deteksi seluruh pin input konstan <code>1'b1</code>/<code>1'b0</code> pada netlist pasca-placement; (2) sisipkan <em>tie cell</em> terdekat yang memenuhi batas jarak dan <em>fanout</em>; (3) pastikan tidak ada net <code>VDD</code>/<code>VSS</code> langsung masuk ke pin sinyal logika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah modul memiliki 36 pin <em>tie-low</em> yang tersebar di area $200\ \mu\text{m} \times 200\ \mu\text{m}$. Dengan batas $F_{\max} = 12$ pin per <em>tie cell</em>, diperlukan minimal $\lceil 36/12 \rceil = 3$ sel <em>tie-low</em> (seringkali bertambah menjadi 4–6 sel karena batasan jarak lokal). Latihan: Jika $F_{\max} = 8$, berapa sel <em>tie-high</em> minimum untuk 50 pin konstan <code>1</code>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstan logika saat optimasi sintesis RTL (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Dijalankan pasca-placement dan diverifikasi ulang saat LVS/ERC (Bab 18–19). (Sumber: Kahng et al. 2022; dokumentasi Cadence Innovus <code>addTieHiLo</code>.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan koneksi langsung <code>VDD</code> ke pin input gerbang sehingga <em>gate oxide</em> rentan pecah akibat <em>voltage spike</em> saat pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Filler Cell, Spare Cell, dan Metal-Only ECO Readiness</h3></summary>
  <p><strong>Catatan:</strong> Mengisi seluruh celah kosong baris sel standar serta menyiapkan cadangan gerbang untuk perbaikan pasca-mask.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan <em>spare cell</em> terdistribusi sebelum routing dan menutup sisa celah kosong dengan <em>filler cell</em> bertingkat di tahap akhir.</p>
  <h4>Poin bahasan</h4><p><em>Filler cell</em> (1-site, 2-site, 4-site, dst.), <em>spare cell</em> (<code>NAND</code>, <code>NOR</code>, <code>INV</code>, <code>DFF</code>, <code>MUX</code>), dan <em>metal-only ECO</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Target cakupan baris pasca-pengisian <em>filler</em>: $100\%$ terisi kontinu tanpa satu pun <em>gap</em> (kecuali yang ditutup aturan blokade khusus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemasangan: (1) sisipkan <em>spare cell</em> secara merata di seluruh inti pada akhir <em>placement</em> (dengan input diikat ke <em>tie-low</em> agar tidak mengambang); (2) setelah <em>routing</em> dan <em>signoff timing</em> tuntas, isi seluruh ruang kosong tersisa dari <em>filler</em> terbesar ke terkecil (1-site terakhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Celah kosong selebar $11$ <em>site</em> diisi secara rakus (<em>greedy</em>) dengan pustaka <em>filler</em> <code>{8, 4, 2, 1}</code> menjadi $1 \times$ <code>FILL8</code> $+ 1 \times$ <code>FILL2</code> $+ 1 \times$ <code>FILL1</code> $= 11$ <em>site</em> tepat. Latihan: Tentukan kombinasi <em>filler</em> terbesar-ke-terkecil untuk mengisi celah selebar $15$ <em>site</em>.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme <em>ECO patching</em> dengan <em>spare cell</em> dibahas rinci pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kontinuitas <em>well</em> dan rel daya sebelum <em>chip finishing</em> (Bab 20) serta DRC/LVS (Bab 18–19). (Sumber: Weste &amp; Harris 2011; Kahng et al. 2022, Bab 8.6.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin input <em>spare cell</em> mengambang (<em>floating</em>) sehingga memicu arus bocor <em>short-circuit</em> besar dan kegagalan ERC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Global Placement (Analitik, Quadratic, dan Non-Linear Density)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas algoritma dan rekayasa penempatan global jutaan sel standar secara simultan untuk meminimalkan panjang kawat sekaligus meratakan kepadatan sel sebelum masuk ke tahap legalisasi baris.</p>
  <details>
  <summary><h3>A. Formulasi Masalah Placement dan Fungsi Objektif</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan <em>global placement</em> sebagai masalah optimasi multi-objektif dengan kendala kepadatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komponen fungsi biaya: total panjang kawat (HPWL), penalti kepadatan (<em>density</em>), penalti <em>timing</em>, dan kongesti.</p>
  <h4>Poin bahasan</h4><p>Vektor koordinat $(\mathbf{x}, \mathbf{y})$, densitas sel $D(b)$ pada bin $b$, densitas target $d_{\text{target}}$, dan <em>Lagrangian multiplier</em> $\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi biaya gabungan: $\min_{\mathbf{x},\mathbf{y}} \ \text{WL}(\mathbf{x},\mathbf{y}) + \lambda \sum_{b \in B} \max(0, D_b(\mathbf{x},\mathbf{y}) - d_{\text{target}} A_b)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap inisialisasi: (1) bagi inti menjadi grid <em>bin</em> seragam; (2) tetapkan $d_{\text{target}}$ (lazim $0{,}6$–$0{,}8$); (3) perbarui bobot $\lambda$ naik secara bertahap agar sel menyebar perlahan tanpa menghancurkan kualitas koneksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bin berukuran $20\ \mu\text{m} \times 20\ \mu\text{m}$ ($A_b = 400\ \mu\text{m}^2$) memiliki $d_{\text{target}} = 0{,}70$ (batas luas sel $280\ \mu\text{m}^2$). Jika luas sel di dalamnya mencapai $340\ \mu\text{m}^2$, kelebihan luas adalah $60\ \mu\text{m}^2$ dan memberikan penalti kuadratik $60^2 = 3600$ per unit $\lambda$. Latihan: Hitung penalti jika $\lambda = 0{,}5$ dan luas sel turun menjadi $300\ \mu\text{m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Belum memaksa sel tepat berada di garis <em>row</em> atau bebas tumpang-tindih (ditangani Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menggunakan HPWL dari Bab 3.E sebagai fondasi optimasi. (Sumber: Kahng et al. 2022, Bab 4.1–4.2.)</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\lambda$ awal terlalu besar sehingga sel langsung terpental ke tepi die dan mengabaikan kedekatan koneksi netlist.</p>
  </details>
  <details>
  <summary><h3>B. Model Wirelength Halus (Log-Sum-Exp dan Weighted-Average)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi sifat fungsi HPWL yang tidak dapat didiferensialkan pada metode optimasi berbasis gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aproksimasi halus HPWL menggunakan model <em>Log-Sum-Exp</em> (LSE) dan <em>Weighted-Average</em> (WA).</p>
  <h4>Poin bahasan</h4><p>Parameter kehalusan $\gamma$, fungsi $\text{LSE}(e)$, fungsi $\text{WA}(e)$, dan akurasi aproksimasi terhadap HPWL sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{LSE}_x(e) = \gamma \left(\ln \sum_{v \in e} e^{x_v/\gamma} + \ln \sum_{v \in e} e^{-x_v/\gamma}\right)$; saat $\gamma \to 0$, $\text{LSE}(e) \to \text{HPWL}(e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan gradien: (1) pilih parameter $\gamma$ (umumnya $1\%$–$5\%$ lebar bin); (2) hitung nilai fungsi halus dan turunan parsial $\partial/\partial x_v$ untuk tiap pin; (3) gunakan dalam <em>conjugate gradient</em> atau <em>Nesterov optimizer</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk net 2-pin di $x_1 = 0, x_2 = 10$ dengan $\gamma = 1$, $\ln(e^0 + e^{10}) \approx 10{,}000045$ dan $\ln(e^0 + e^{-10}) \approx 0{,}000045$, sehingga $\text{LSE}_x \approx 10{,}0001$, sangat dekat dengan HPWL sejati $= 10$. Latihan: Jelaskan dampak numerik <em>floating-point overflow</em> jika $x_v/\gamma$ terlalu besar tanpa trik <em>log-sum-exp shift</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian konvergensi teori optimasi konveks tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung oleh <em>nonlinear placement</em> di subbab 7.D. (Sumber: Kahng et al. 2022, Bab 4.3.3; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Memakai $\gamma$ yang terlalu kecil di awal sehingga gradien terlalu tajam dan optimasi menjadi tidak stabil.</p>
  </details>
  <details>
  <summary><h3>C. Quadratic Placement (Force-Directed dan B2B Model)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pendekatan penempatan analitik cepat berbasis penyelesaian sistem persamaan linear jarang (<em>sparse</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun matriks konektivitas <em>Laplacian</em> dari model <em>Clique/Star/Bound-to-Bound</em> (B2B) dan menambahkan <em>anchor/spreading force</em>.</p>
  <h4>Poin bahasan</h4><p>Matriks konduktansi $Q$, vektor pin tetap $\mathbf{d}$, model <em>Bound-to-Bound</em> (B2B), dan <em>anchor pseudo-net</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimasi kuadratik $\Phi(\mathbf{x}) = \frac{1}{2}\mathbf{x}^T Q \mathbf{x} + \mathbf{d}^T \mathbf{x}$ diselesaikan dengan $Q\mathbf{x} = -\mathbf{d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus <em>quadratic force-directed</em>: (1) bentuk model B2B dari koordinat iterasi sebelumnya; (2) selesaikan sistem linear sparse dengan <em>Preconditioned Conjugate Gradient</em> (PCG); (3) hitung gaya penyebaran (<em>spreading force</em>) dari gradien kepadatan dan ulangi hingga sel tersebar merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu sel $x$ terhubung dengan bobot sama $w=1$ ke dua pin tetap di $x_A = 10$ dan $x_B = 50$. Persamaan kesetimbangannya adalah $2x - (10+50) = 0 \implies x = 30$, tepat di titik tengah. Latihan: Tentukan posisi kesetimbangan $x$ bila bobot ke $x_A=10$ adalah $w_A=3$ dan ke $x_B=50$ adalah $w_B=1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani <em>spreading</em> analitik; penyempurnaan legal baris masuk di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif atau titik awal cepat bagi <em>nonlinear placer</em> (7.D). (Sumber: Kahng et al. 2022, Bab 4.3.2; Sherwani 1999.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan <em>quadratic solve</em> tanpa menyisipkan pin tetap atau gaya tolak sehingga seluruh sel menumpuk di satu titik tengah.</p>
  </details>
  <details>
  <summary><h3>D. Nonlinear Electrostatic Placement (ePlace / RePlAce)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas paradigma modern yang memodelkan penyebaran sel seperti muatan listrik yang saling tolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan analogi elektrostatis (persamaan Poisson), perhitungan <em>density gradient</em> dengan FFT, dan metode percepatan Nesterov.</p>
  <h4>Poin bahasan</h4><p>Potensial elektrostatis $\psi(x,y)$, rapat muatan $\rho(x,y)$, gaya listrik $\mathbf{E} = -\nabla \psi$, <em>overflow metric</em>, dan <em>DCT/FFT</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Poisson 2D: $\nabla^2 \psi(x,y) = -\rho(x,y)$ dengan $\rho(x,y) = D(x,y) - d_{\text{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur ePlace/RePlAce (seperti di OpenROAD): (1) hitung densitas sel per bin; (2) selesaikan persamaan Poisson melalui 2D-FFT untuk memperoleh medan gaya tolak $\mathbf{E}$; (3) gabungkan gradien wirelength halus (WA) dan $\lambda \mathbf{E}$ menggunakan pembaruan Nesterov; (4) hentikan saat <em>density overflow</em> turun di bawah $0{,}10$ (10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu bin memiliki kepadatan $0{,}95$ sementara target $0{,}70$, kelebihan rapat muatan $\rho = +0{,}25$ menciptakan potensial positif yang mendorong sel keluar ke bin tetangga bermuatan negatif (kosong). Pada grid $512 \times 512$, FFT menyelesaikan persamaan Poisson dalam kompleksitas $O(B \log B)$ yang jauh lebih cepat dari penyelesaian langsung. Latihan: Mengapa target penghentian <em>overflow</em> biasanya tidak diset ke $0{,}00$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan akselerasi GPU tingkat kode CUDA.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan peta posisi global untuk langsung masuk ke <em>legalization</em> (Bab 8). (Sumber: Ajayi et al. 2019; Kahng et al. 2022, Bab 4.3.3 &amp; 9.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resolusi grid bin terlalu kasar sehingga detail kepadatan di sekitar celah makro gagal terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Timing-Driven Placement (TDP)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kesadaran jalur kritis waktu (<em>timing slack</em>) ke dalam proses penempatan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pembobotan net (<em>net weighting</em>) berbasis <em>slack</em> negatif untuk menarik sel di jalur kritis agar saling mendekat.</p>
  <h4>Poin bahasan</h4><p>WNS (<em>Worst Negative Slack</em>), TNS (<em>Total Negative Slack</em>), <em>slack-based net weight</em>, dan <em>critical path clustering</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh pembobotan net eksponensial sederhana: $w(e) = 1 + \beta \cdot \max\left(0, \frac{-\text{slack}(e)}{|\text{WNS}|}\right)^p$ (atau berbasis <em>criticality</em> $c(e) = 1 - \text{slack}/D_{\max}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur TDP: (1) lakukan <em>global placement</em> awal berbasis wirelength; (2) jalankan estimasi RC kasar (RSMT/FLUTE) dan STA cepat; (3) perbarui bobot net berdasarkan <em>slack</em> negatif; (4) ulangi iterasi <em>placement</em> dengan bobot baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu iterasi dengan <code>WNS = -0.50 ns</code>, net <code>n_crit</code> memiliki <code>slack = -0.40 ns</code> sedangkan <code>n_safe</code> memiliki <code>slack = +0.30 ns</code>. Dengan $\beta = 2$ dan $p = 1$, bobot <code>n_crit</code> naik menjadi $1 + 2(0{,}40/0{,}50) = 2{,}6$, sedangkan <code>n_safe</code> tetap $1{,}0$. Latihan: Hitung bobot <code>n_mid</code> bila <code>slack = -0.25 ns</code> dengan rumus dan parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti optimasi <em>sizing/buffering</em> pasca-placement (Bab 8.D–8.E).</p>
  <h4>Keterkaitan</h4><p>Menggunakan analisis <em>timing</em> yang diuraikan pada Buku 06 untuk mengarahkan placer fisik. (Sumber: Kahng et al. 2022, Bab 8.3.)</p>
  <h4>Kesalahan umum</h4><p>Memberikan bobot ekstrem pada terlalu banyak net sekaligus sehingga semua net menjadi sama berat dan efek prioritas jalur kritis hilang.</p>
  </details>
  <details>
  <summary><h3>F. Congestion-Driven Placement dan Cell Inflation</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penumpukan jalur routing lokal (<em>congestion hotspot</em>) sejak tahap penempatan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbesar luas virtual sel (<em>cell inflation</em>) di area berlebih permintaan routing (<em>overflow</em>).</p>
  <h4>Poin bahasan</h4><p><em>Global routing congestion map</em>, <em>demand vs. capacity</em>, <em>overflow</em>, <em>pin density</em>, dan <em>cell inflation factor</em> $\alpha_{\text{inf}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas efektif sementara sel di bin padat: $A'_{\text{cell}} = \alpha_{\text{inf}} \cdot A_{\text{cell}}$ dengan $\alpha_{\text{inf}} \in [1{,}1, 1{,}5]$ (atau dibatasi kepadatan pin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur <em>congestion-driven</em>: (1) jalankan <em>trial global route</em> cepat pasca-GP; (2) petakan bin GCell yang mengalami <em>overflow</em> $&gt; 0$; (3) tingkatkan luas virtual sel (<em>padding/inflation</em>) di bin tersebut; (4) jalankan ulang <em>spreading/incremental placement</em> dan kembalikan ukuran sel asli sebelum <em>legalization</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu bin memiliki $10$ AOI222 multi-pin (masing-masing 6 input) yang menyebabkan permintaan routing $24$ track dari kapasitas $18$ track (<em>overflow</em> $+6$). Memberikan <em>padding</em> 2-site di kiri-kanan sel tersebut menurunkan kepadatan pin hingga <em>overflow</em> turun menjadi $0$. Latihan: Mengapa sel <em>multi-pin</em> (seperti <code>AOI</code>/<code>OAI</code>/MUX 4:1) lebih rentan memicu kongesti lokal dibanding <code>INV</code>/<code>BUF</code>?</p>
  <h4>Batas Cakupan</h4><p>Solusi pengalihan jalur <em>routing detour</em> dibahas lebih lanjut di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kualitas sebelum memasuki <em>detailed placement</em> (Bab 8) dan <em>global routing</em> (Bab 12). (Sumber: Kahng et al. 2022, Bab 4.3 &amp; 5; dokumentasi Synopsys ICC2/Innovus.)</p>
  <h4>Kesalahan umum</h4><p>Tidak mengembalikan <em>padding</em> sementara setelah spreading selesai sehingga utilisasi area akhir melambung dan gagal legalisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Legalization, Detailed Placement, dan Optimasi Pra-CTS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyelarasan posisi sel ke <em>site/row</em> yang sah tanpa tumpang-tindih, penyempurnaan urutan sel lokal, serta optimasi logika-fisik (<em>buffering</em>, <em>sizing</em>, <em>fanout fixing</em>) sebelum sintesis pohon clock.</p>
  <details>
  <summary><h3>A. Algoritma Legalization (Tetris dan Abacus)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh sel hasil <em>global placement</em> tepat pada <em>site</em> baris tanpa tumpang-tindih (<em>overlap</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kecepatan <em>greedy Tetris</em> terhadap minimasi pergeseran kuadratik oleh algoritma <em>Abacus</em>.</p>
  <h4>Poin bahasan</h4><p><em>Legalization</em>, <em>displacement</em> (jarak geser dari posisi GP), <em>site snapping</em>, <em>cluster merging</em> pada Abacus, dan orientasi <code>R0</code>/<code>MX</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Total <em>displacement</em>: $\Delta_{\text{disp}} = \sum_{i} (|x_i^{\text{leg}} - x_i^{\text{gp}}| + |y_i^{\text{leg}} - y_i^{\text{gp}}|)$ (atau norma kuadratik $\sum (x_i^{\text{leg}} - x_i^{\text{gp}})^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah algoritma Abacus: (1) urutkan seluruh sel dari kiri ke kanan menurut $x_i^{\text{gp}}$; (2) untuk tiap sel, uji baris-baris terdekat dan hitung biaya penempatan di akhir baris; (3) jika tumpang-tindih dengan sel sebelumnya, gabungkan menjadi satu <em>cluster</em> dan geser bersama ke posisi rata-rata optimal; (4) pilih baris dengan kenaikan biaya terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua sel masing-masing selebar $2\ \mu\text{m}$ memiliki posisi GP $x_1^{\text{gp}} = 10\ \mu\text{m}$ dan $x_2^{\text{gp}} = 11\ \mu\text{m}$ (tumpang-tindih $1\ \mu\text{m}$). Abacus menggabungkannya dengan posisi cluster optimal $x_c = \frac{10 + (11-2)}{2} = 9{,}5\ \mu\text{m}$ (disesuaikan ke grid <em>site</em>), sehingga sel 1 di $9{,}5$ dan sel 2 di $11{,}5$ dengan total pergeseran kuadratik hanya $0{,}5^2 + 0{,}5^2 = 0{,}5\ \mu\text{m}^2$, lebih baik daripada <em>Tetris</em> yang menggeser sel 2 ke $12$ ($1{,}0\ \mu\text{m}^2$). Latihan: Hitung total <em>displacement</em> kuadratik jika sel 1 dikunci di $x_1 = 10$ dan sel 2 terpaksa di $x_2 = 12$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyisipan sel baru (buffer/inverter) yang masuk di subbab 8.D.</p>
  <h4>Keterkaitan</h4><p>Wajib menghasilkan keluaran <em>legalized</em> yang bersih dari <em>overlap</em> sebelum optimasi timing pra-CTS. (Sumber: Kahng et al. 2022, Bab 4.4.1; Spindler et al. 2008 Abacus.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <em>max displacement</em> sangat besar akibat utilisasi lokal tinggi sehingga merusak hasil <em>timing-driven global placement</em>.</p>
  </details>
  <details>
  <summary><h3>B. Detailed Placement (Cell Swapping, Window Optimal, Reordering)</h3></summary>
  <p><strong>Catatan:</strong> Menyempurnakan tata letak <em>legalized</em> melalui perpindahan lokal untuk memangkas wirelength dan pelanggaran pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik <em>global swap</em>, <em>local reordering</em> dalam jendela kecil, serta <em>vertical/horizontal whitespace sliding</em>.</p>
  <h4>Poin bahasan</h4><p><em>Detailed placement</em>, <em>single-row reordering</em>, <em>window size</em> $k$, <em>mirroring/flipping</em> sel, dan pemeriksaan DRC <em>spacing/pin-access</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jendela $k$ sel berurutan dalam satu baris, terdapat $k!$ permutasi yang dapat dievaluasi cepat (mis. $k=3 \Rightarrow 6$ permutasi; $k=4 \Rightarrow 24$ permutasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus <em>detailed placement</em>: (1) lakukan <em>global swap</em> untuk sel berukuran sama yang memiliki pengurangan HPWL terbesar; (2) jalankan <em>local reordering</em> per baris dengan jendela 3–4 sel; (3) lakukan <em>row flipping</em> bila memendekkan jarak ke pin net; (4) verifikasi tetap bebas <em>overlap</em> dan sesuai aturan <em>endcap/tap</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga sel $A, B, C$ berlebar sama berurutan $(A,B,C)$ memiliki total HPWL lokal $48\ \mu\text{m}$. Dari 6 permutasi urutan, $(B,A,C)$ menghasilkan HPWL $36\ \mu\text{m}$ (penghematan $25\%$). Latihan: Berapa banyak permutasi yang harus dicek bila ukuran jendela diperbesar dari $k=4$ ke $k=6$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah konektivitas netlist logika (berbeda dari <em>gate sizing/buffering</em> pada 8.D).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan posisi sel standar final sebelum optimasi <em>timing</em> pra-CTS (8.D–8.E). (Sumber: Kahng et al. 2022, Bab 4.4.2; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi <em>cell swap</em> melintasi batas <em>voltage area</em> atau memindahkan <em>fixed tap/endcap cell</em>.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Multi-Bit Flip-Flop (MBFF) dan Bank Register</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa flip-flop 1-bit yang berdekatan secara fisik menjadi satu sel <em>multi-bit</em> untuk menghemat daya dan luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan kapasitansi pin <em>clock</em> dan luas area ketika beralih dari sel <code>DFF_X1</code> tunggal ke <code>MBFF_4</code>.</p>
  <h4>Poin bahasan</h4><p><em>Single-bit FF</em> (SBFF), <em>multi-bit FF</em> (MBFF 2-bit/4-bit/8-bit), <em>banking/debanking</em>, dan dampak <em>clock sink count</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 4 SBFF memiliki kapasitansi pin <em>clock</em> masing-masing $C_{\text{clk},1}$ dan 1 MBFF-4 memiliki $C_{\text{clk},4} \approx 1{,}6 C_{\text{clk},1}$, penghematan beban <em>clock</em> adalah $1 - 1{,}6/4 = 60\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur <em>banking</em>: (1) kelompokkan flip-flop berdomain <em>clock/reset</em> sama dalam radius tertentu (mis. $15$–$30\ \mu\text{m}$); (2) pastikan penggabungan tidak memperburuk <em>setup slack</em> jalur data; (3) lakukan <em>legalization</em> ulang setelah penggantian sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok berisi $4000$ flip-flop 1-bit. Jika $75\%$ ($3000$ FF) digabung menjadi $750$ sel MBFF-4, total <em>clock sink</em> turun dari $4000$ menjadi $1750$ titik ($-56{,}25\%$), secara signifikan menyederhanakan pohon <em>clock</em> dan memangkas daya dinamis <em>clock network</em>. Latihan: Sebutkan satu kondisi kapan MBFF perlu di-<em>debank</em> kembali menjadi SBFF.</p>
  <h4>Batas Cakupan</h4><p>Perubahan rantai <em>scan</em> pasca-MBFF perlu disinkronkan dengan alur DFT.</p>
  <h4>Keterkaitan</h4><p>Langsung meringankan beban <em>sink</em> yang akan dilayani tahap CTS di Bab 9. (Sumber: Kahng et al. 2022, Bab 7.4; dokumentasi Synopsys ICC2/Innovus.)</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan flip-flop dari dua domain <em>reset</em> atau dua jalur kritis berjauhan menjadi satu MBFF sehingga merusak <em>timing</em>.</p>
  </details>
  <details>
  <summary><h3>D. Perbaikan Electrical Rule Violation (DRV): Max Tran, Max Cap, Max Fanout</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pelanggaran aturan elektrikal sinyal sebelum membangun pohon <em>clock</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan <em>buffer repeater</em> pada kawat panjang dan melakukan <em>gate upsizing/cloning</em> pada net ber-<em>fanout</em> tinggi.</p>
  <h4>Poin bahasan</h4><p>DRV (<em>Design Rule Violation</em> elektrikal: <code>max_transition</code>, <code>max_capacitance</code>, <code>max_fanout</code>), <em>buffer insertion</em>, <em>gate sizing</em>, dan <em>fanout splitting</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak maksimum <em>repeater</em> optimal secara kasar untuk kawat RC terdistribusi: $L_{\text{opt}} \approx \sqrt{\frac{2 R_{\text{buf}} C_{\text{buf}}}{r \cdot c}}$ dengan $r, c$ resistansi dan kapasitansi per mikron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbaikan DRV: (1) urutkan pelanggaran berdasarkan tingkat keparahan (<code>max_cap</code> dan <code>max_tran</code>); (2) perbaiki <em>max_tran</em> dengan <em>upsizing</em> pengemudi atau sisipan buffer tiap $L_{\text{opt}}$; (3) lakukan <em>fanout cloning</em> bila satu driver mengemudikan puluhan beban tersebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver dengan $R_{\text{buf}} = 250\ \Omega$ dan $C_{\text{buf}} = 2\text{ fF}$ mengemudikan kawat dengan $r = 0{,}5\ \Omega/\mu\text{m}$ dan $c = 0{,}2\text{ fF}/\mu\text{m}$. Maka jarak sisipan buffer optimal adalah $L_{\text{opt}} \approx \sqrt{(2 \times 250 \times 2)/(0{,}5 \times 0{,}2)} = \sqrt{10000} = 100\ \mu\text{m}$ (pada kawat $400\ \mu\text{m}$ disisipkan 3 buffer). Latihan: Hitung $L_{\text{opt}}$ jika $r$ dan $c$ masing-masing turun setengahnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup DRV geometris topeng logam seperti <em>min width/spacing</em> (dibahas di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menjamin <em>transition time</em> sinyal data masuk ke batas wajar sebelum CTS (Bab 9). (Sumber: Kahng et al. 2022, Bab 8.2–8.4; Weste &amp; Harris 2011.)</p>
  <h4>Kesalahan umum</h4><p>Menambah ukuran sel (<em>upsizing</em>) berulang kali untuk menutup <code>max_cap</code> tanpa memeriksa bahwa kapasitansi input yang membesar justru memperlambat tahap sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Optimasi Timing Pra-CTS (Buffer, Sizing, VT Swap, Pin Swap)</h3></summary>
  <p><strong>Catatan:</strong> Menutup pelanggaran <em>setup timing</em> memakai model <em>ideal clock</em> dan parasitik <em>early route</em> sebelum CTS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan teknik perbaikan non-invasif hingga invasif: <em>VT swap</em>, <em>pin swap</em>, <em>gate sizing</em>, <em>logic restructuring</em>, dan <em>buffering</em>.</p>
  <h4>Poin bahasan</h4><p>LVT/SVT/HVT (<em>Low/Standard/High Threshold Voltage</em>), <em>pin swap</em> (mengubah pin lambat ke input tercepat gerbang), dan <em>ideal clock setup closure</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengorbanan daya bocor: sel <code>LVT</code> lebih cepat $\sim 15\%$–$25\%$ dibanding <code>HVT</code>, tetapi arus bocor (<em>leakage</em>) dapat naik $5\times$–$10\times$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas pra-CTS: (1) perbaiki DRV terlebih dahulu; (2) jalankan <em>pin swap</em> dan <em>gate sizing</em>; (3) gunakan <code>LVT</code> hanya pada jalur berslack negatif (jangan seluruh desain); (4) jalankan <em>incremental legalization</em> dan laporkan WNS/TNS serta persentase <code>LVT</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain memiliki 100.000 sel; jalur kritis <em>setup</em> <code>WNS = -0.18 ns</code> hanya melibatkan 1.800 sel ($1{,}8\%$). Menukar 1.800 sel tersebut dari <code>SVT</code> ke <code>LVT</code> menutup <code>WNS</code> menjadi <code>+0.02 ns</code> sambil hanya menambah daya bocor total sekitar $8\%$, jauh lebih hemat daripada mengganti seluruh chip ke <code>LVT</code>. Latihan: Mengapa perbaikan <em>hold timing</em> TIDAK dilakukan pada tahap pra-CTS?</p>
  <h4>Batas Cakupan</h4><p>Optimasi <em>hold</em> ditunda ke pasca-CTS (Bab 9–10 dan 17) karena <em>clock skew</em> belum riil.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang akhir (<em>pre-CTS signoff</em>) sebelum melangkah ke sintesis pohon clock (Bab 9). (Sumber: Kahng et al. 2022, Bab 8.4 &amp; 8.6; dokumentasi Synopsys ICC2/Innovus.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan <em>hold fixing</em> saat <em>clock</em> masih ideal sehingga menyisipkan ribuan buffer <em>delay</em> yang justru salah setelah CTS selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sintesis Pohon Clock (Clock Tree Synthesis / CTS) dan Optimasi Skew</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan dan konstruksi jaringan distribusi <em>clock</em> fisik yang menyuplai seluruh <em>flip-flop</em> dan makro sinkron dari satu atau beberapa akar (<em>root</em>) dengan <em>skew</em> dan <em>latency</em> terkendali.</p>
  <details>
  <summary><h3>A. Parameter Dasar CTS: Latency, Skew, Transition, dan Insertion Delay</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan besaran kinerja utama yang dinilai pada setiap pohon <em>clock</em> hasil CTS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>insertion delay</em>, <em>global skew</em>, <em>local skew</em>, dan batas <em>clock transition/slew</em>.</p>
  <h4>Poin bahasan</h4><p><em>Source latency</em>, <em>network latency</em> (<em>insertion delay</em>), <em>global skew</em>, <em>local skew</em>, <em>clock sink</em>, dan <em>clock root</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Global Skew} = \max_i(L_i) - \min_j(L_j)$; untuk pasangan register berinteraksi ($i \to j$), $\text{Local Skew}_{ij} = L_j - L_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perumusan target CTS: (1) tetapkan target <em>max skew</em> (lazim $30$–$80\text{ ps}$ tergantung frekuensi); (2) batasi <em>clock max transition</em> lebih ketat dari jalur data (mis. $60$–$100\text{ ps}$); (3) pilih daftar <em>clock buffer/inverter</em> simetris (<code>CKBUF</code>/<code>CKINV</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga flip-flop menerima <em>clock</em> dengan latensi jaringan $L_1 = 420\text{ ps}$, $L_2 = 455\text{ ps}$, dan $L_3 = 480\text{ ps}$. Maka <em>global skew</em> adalah $480 - 420 = 60\text{ ps}$. Jika FF1 hanya mengirim data ke FF2, <em>local skew</em> kritisnya adalah $455 - 420 = 35\text{ ps}$. Latihan: Mengapa sel <code>CKINV</code> simetris sering lebih disukai dibanding <code>CKBUF</code> biasa pada pohon clock?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan persamaan setup/hold SDC dari Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur bagi algoritma pembentukan pohon di 9.B–9.E. (Sumber: Kahng et al. 2022, Bab 7.3–7.4; Weste &amp; Harris 2011, Bab 13.5.)</p>
  <h4>Kesalahan umum</h4><p>Memakai sel logika biasa (<em>non-clock buffer</em>) yang memiliki <em>rise/fall delay</em> tidak simetris sehingga memicu <em>duty cycle distortion</em> (DCD).</p>
  </details>
  <details>
  <summary><h3>B. Topologi H-Tree, Balanced Binary Tree, dan X-Tree</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan geometri dasar distribusi <em>clock</em> simetris untuk menyamakan panjang jalur dari akar ke seluruh cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang segmen simetris tiap tingkat pada topologi <em>H-Tree</em> rekursif di atas area chip.</p>
  <h4>Poin bahasan</h4><p><em>H-Tree</em>, <em>X-Tree</em>, <em>binary tree</em>, <em>method of means and medians</em> (MMM), dan <em>geometric matching</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada H-Tree simetris pada bujur sangkar sisi $D$, panjang jalur dari pusat ke setiap daun tingkat-$k$ adalah $L_H = \frac{D}{2} \sum_{j=0}^{k-1} 2^{-\lfloor j/2 \rfloor}$ (mendekati $D$ untuk $k$ besar pada tiap sumbu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi H-Tree konseptual: (1) tempatkan akar <em>clock</em> dekat pusat massa beban <em>sink</em>; (2) bagi bidang secara bergantian horizontal dan vertikal dengan segmen simetris; (3) sisipkan buffer identik pada tiap titik percabangan untuk menjaga <em>slew</em> seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada die berukuran $D = 2000\ \mu\text{m}$, percabangan H-Tree 2 tingkat pertama memiliki panjang segmen $D/4 = 500\ \mu\text{m}$ ke kanan/kiri lalu $D/4 = 500\ \mu\text{m}$ ke atas/bawah, sehingga seluruh 4 titik kuadran menerima jalur sepanjang tepat $1000\ \mu\text{m}$. Latihan: Berapa panjang total jalur dari pusat ke 16 titik ujung (4 segmen bergantian $D/4, D/4, D/8, D/8$) jika $D = 1600\ \mu\text{m}$?</p>
  <h4>Batas Cakupan</h4><p>Topologi non-pohon seperti <em>clock mesh</em> dan <em>spine</em> dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar geometri untuk algoritma <em>Zero-Skew Tree</em> berbasis Elmore pada subbab 9.C. (Sumber: Kahng et al. 2022, Bab 7.3; Rabaey et al. 2003, Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menerapkan H-Tree geometris murni di atas chip yang kepadatan flip-flopnya sangat tidak merata sehingga beban kapasitif cabang timpang.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma DME (Deferred-Merge Embedding) dan Zero-Skew Tree</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan <em>delay</em> aktual (bukan sekadar panjang kawat) ketika lokasi <em>clock sink</em> tersebar acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik <em>tapping point</em> optimal menggunakan model <em>Elmore delay</em> dan <em>Manhattan merging segment</em>.</p>
  <h4>Poin bahasan</h4><p>ZST (<em>Zero-Skew Tree</em>), BST (<em>Bounded-Skew Tree</em>), <em>merging segment</em>, <em>tapping point</em>, dan <em>Elmore delay</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua cabang dengan <em>delay</em> beban $t_1, t_2$ dan panjang kawat $L = l_1 + l_2$, titik <em>zero-skew</em> memenuhi $r l_1 (c l_1/2 + C_1) + t_1 = r l_2 (c l_2/2 + C_2) + t_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua fase DME: (1) <em>bottom-up</em>: bangun <em>merging segment</em> tiap pasangan simpul berdasarkan jarak Manhattan dan keseimbangan <em>delay</em>; (2) <em>top-down</em>: setelah akar ditemukan, tentukan titik fisik pasti (<em>embedding</em>) tiap simpul internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua cabang dihubungkan kawat panjang total $L = 100\ \mu\text{m}$ dengan $r = 0{,}2\ \Omega/\mu\text{m}$, abaikan $c$ kawat, beban $C_1 = 20\text{ fF}, C_2 = 20\text{ fF}$, dan $t_1 = 0, t_2 = 200\text{ fs}$. Persamaan: $0{,}2 l_1 (20) = 0{,}2 (100 - l_1)(20) + 200 \implies 4 l_1 = 400 - 4 l_1 + 200 \implies l_1 = 75\ \mu\text{m}, l_2 = 25\ \mu\text{m}$. Latihan: Tentukan $l_1$ bila $t_2 = 100\text{ fs}$ dan parameter lainnya tetap.</p>
  <h4>Batas Cakupan</h4><p>Algoritma DME ideal mengabaikan <em>obstacle</em> makro; implementasi nyata di EDA menambahkan <em>obstacle-avoidance</em>.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin inti di balik <em>clock tree builder</em> komersial maupun OpenROAD TritonCTS. (Sumber: Kahng et al. 2022, Bab 7.3.2–7.3.3; Boese &amp; Kahng 1992.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan <em>tapping point</em> di luar rentang $[0, L]$ ketika perbedaan <em>delay</em> terlalu besar (wajib memakai <em>wire snaking</em> atau sisipan buffer).</p>
  </details>
  <details>
  <summary><h3>D. Non-Default Rule (NDR) dan Shielding untuk Clock Routing</h3></summary>
  <p><strong>Catatan:</strong> Melindungi net <em>clock</em> dari <em>crosstalk</em>, menurunkan resistansi, serta menekan variasi <em>delay</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan aturan lebar ganda (<em>double width</em>), spasi ganda (<em>double spacing</em>), dan <em>shielding</em> logam <code>VSS</code> untuk jalur <em>clock</em>.</p>
  <h4>Poin bahasan</h4><p>NDR (<em>Non-Default Rule</em>), <code>2W2S</code> (2× lebar, 2× spasi), <em>preferred clock layers</em> (M4–M6), dan <em>co-planar/sandwich shielding</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Menggandakan lebar ($2W$) menurunkan resistansi $50\%$; menggandakan spasi ($2S$) menurunkan kapasitansi kopling lateral $C_c$ mendekati setengahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi NDR: (1) buat aturan NDR <code>2W2S</code> (dengan <em>double-cut via</em>) khusus untuk <em>trunk</em> dan <em>branch clock</em>; (2) batasi routing <em>clock</em> pada lapisan atas-tengah beresistansi rendah; (3) gunakan <em>1W2S</em> untuk cabang <em>leaf</em> yang rapat pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan M5 memiliki lebar/spasi minimum $0{,}10/0{,}10\ \mu\text{m}$. Aturan NDR <code>2W2S</code> menetapkan lebar $0{,}20\ \mu\text{m}$ dan spasi $0{,}20\ \mu\text{m}$, meningkatkan <em>pitch</em> jalur dari $0{,}20$ menjadi $0{,}40\ \mu\text{m}$, namun memangkas resistansi <em>trunk clock</em> menjadi separuh dan menurunkan sensitivitas <em>crosstalk</em> secara drastis. Latihan: Mengapa <em>shielding</em> <code>VSS</code> tidak harus dipasang di seluruh segmen <em>leaf clock</em>?</p>
  <h4>Batas Cakupan</h4><p>Aturan <em>shielding</em> penuh jalur data analog berada di luar bab ini.</p>
  <h4>Keterkaitan</h4><p>Diterapkan saat <em>clock routing</em> di dalam CTS dan dipertahankan selama <em>signal routing</em> (Bab 12–13). (Sumber: Kahng et al. 2022, Bab 7.4; dokumentasi Cadence Innovus CCOpt.)</p>
  <h4>Kesalahan umum</h4><p>Menerapkan NDR <code>2W2S</code> pada <em>leaf clock</em> tepat di lapisan M1/M2 sehingga menghalangi akses pin sel standar di sekitar flip-flop.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Clock Gating (ICG), Generated Clock, dan Pengecualian CTS</h3></summary>
  <p><strong>Catatan:</strong> Mengonfigurasi alat CTS agar menghormati struktur logika <em>clock</em> kompleks seperti ICG, MUX, dan pembagi frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan <em>stop pin</em>, <em>ignore pin</em>, <em>float pin</em>, dan <em>through pin</em> pada spesifikasi CTS (<em>clock tree exception</em>).</p>
  <h4>Poin bahasan</h4><p>ICG (<em>Integrated Clock Gating</em>), <em>stop pin</em>, <em>ignore pin</em>, <em>through pin</em>, <em>macro clock pin</em>, dan <em>generated clock balancing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <code>CLK_DIV2</code> diturunkan dari <code>CLK_MAIN</code> melalui flip-flop pembagi, <em>delay</em> yang harus diseimbangkan adalah jalur hingga <code>CLK_MAIN</code> di pin <em>flop</em> pembagi + penundaan sel pembagi agar <code>skew</code> lintas domain terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa pengecualian CTS: (1) pastikan <em>clock gating</em> ICG diletakkan lebih awal pada pohon (<em>cloned/placed</em> dekat <em>sink</em>) untuk memaksimalkan penghematan daya; (2) tandai pin <em>clock</em> SRAM sebagai <em>stop pin</em> (dengan <em>internal insertion delay</em> dari Liberty); (3) tandai pin <code>Q</code> dari flip-flop biasa yang masuk ke <em>generated clock</em> dengan hati-hati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu SRAM memiliki <em>internal clock insertion delay</em> $180\text{ ps}$ yang tercantum pada berkas <code>.lib</code>. Jika diberi anotasi <code>float_pin</code> / <em>macro latency</em> $+180\text{ ps}$, CTS sengaja memperpendek jalur kawat luar menuju SRAM sebesar $180\text{ ps}$ agar <em>flip-flop</em> luar dan bit-cell dalam SRAM terpicu serentak. Latihan: Apa akibatnya jika pin <code>CLK</code> sebuah makro analog bertanda <code>ignore_pin</code> padahal makro tersebut berkomunikasi sinkron dengan inti digital?</p>
  <h4>Batas Cakupan</h4><p>Sintesis penyisipan ICG otomatis dari RTL masuk di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi <em>clock tree</em> terhadap kendala SDC yang didefinisikan pada Buku 06. (Sumber: Kahng et al. 2022, Bab 7.4; dokumentasi Synopsys ICC2/CCOpt.)</p>
  <h4>Kesalahan umum</h4><p>Membangun <em>generated clock</em> diabaikan dari penyeimbangan induk sehingga muncul <em>skew</em> ratusan pikodetik pada antarmuka <em>clock</em> induk ke turunan.</p>
  </details>
  <details>
  <summary><h3>F. Optimasi Daya Pohon Clock dan Propagated Clock Verification</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi konsumsi daya jaringan <em>clock</em> dan beralih dari <em>ideal clock</em> ke <em>propagated clock</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laporan daya dinamis <em>clock network</em> serta memverifikasi perubahan <code>WNS/TNS</code> saat <code>set_propagated_clock</code> diaktifkan.</p>
  <h4>Poin bahasan</h4><p><em>Propagated clock</em>, <em>clock power share</em> (sering $25\%$–$45\%$ total daya dinamis), <em>slew target</em>, dan <em>post-CTS timing optimization</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{clk}} = \alpha_{\text{clk}} C_{\text{clk, total}} V_{DD}^2 f_{\text{clk}}$ dengan $\alpha_{\text{clk}} = 1{,}0$ (setiap siklus <em>clock</em> beralih penuh naik dan turun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pasca-CTS: (1) aktifkan <code>set_propagated_clock [all_clocks]</code>; (2) laporkan <em>latency</em>, <em>skew</em>, <em>max tran</em>, jumlah buffer, dan daya <em>clock</em>; (3) jalankan optimasi <em>post-CTS</em> (sekarang boleh memulai <em>hold fixing</em> karena <em>skew</em> sudah riil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu desain berfrekuensi $1\text{ GHz}$ pada $V_{DD} = 0{,}8\text{ V}$ memiliki kapasitansi jaringan clock total $C_{\text{clk}} = 120\text{ pF}$ (kawat + buffer + sink). Daya dinamis pohon clock adalah $P_{\text{clk}} = 120 \times 10^{-12} \times 0{,}8^2 \times 10^9 = 76{,}8\text{ mW}$. Latihan: Hitung persentase penghematan daya jika <em>clock gating</em> menonaktifkan $40\%$ cabang <em>leaf</em> selama rata-rata operasi.</p>
  <h4>Batas Cakupan</h4><p>Topologi canggih <em>clock mesh</em> dan <em>useful skew</em> diulas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup tahap CTS dan pemicu optimasi <em>hold</em> pertama (Bab 10 &amp; 17). (Sumber: Rabaey et al. 2003, Bab 10; Weste &amp; Harris 2011, Bab 13.5.)</p>
  <h4>Kesalahan umum</h4><p>Melupakan perintah <code>set_propagated_clock</code> pasca-CTS sehingga seluruh tahap <em>routing</em> dan <em>signoff</em> masih memakai <em>ideal clock</em> nol-skew.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Useful Skew, H-Tree, Clock Mesh, dan Variasi On-Chip (OCV) pada CTS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas teknik CTS tingkat lanjut untuk chip berkinerja tinggi: pemanfaatan <em>useful skew</em> guna menaikkan frekuensi, arsitektur <em>hybrid clock mesh</em> untuk menekan variasi proses, serta mitigasi OCV/CPPR.</p>
  <details>
  <summary><h3>A. Konsep Useful Skew untuk Penutupan Setup dan Hold</h3></summary>
  <p><strong>Catatan:</strong> Menggeser waktu tiba <em>clock</em> secara terencana guna meminjam waktu antar-tahap <em>pipeline</em> yang bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran latensi optimal $\Delta L_j$ untuk menyeimbangkan <em>slack</em> jalur <em>launch</em> dan <em>capture</em>.</p>
  <h4>Poin bahasan</h4><p><em>Useful skew</em>, <em>time borrowing</em> berbasis register, <em>setup slack margin</em>, dan <em>hold slack safety</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika FF1 $\to$ FF2 melanggar <em>setup</em> sebesar $-s$ dan FF2 $\to$ FF3 memiliki sisa <em>setup</em> $+m$, menunda clock FF2 sebesar $\Delta L_2$ (selama $\Delta L_2 \le m$ dan tidak memicu pelanggaran <em>hold</em> di FF1 $\to$ FF2) memperbaiki <em>setup</em> FF1 $\to$ FF2 menjadi $-s + \Delta L_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur <em>useful skew</em>: (1) identifikasi <em>register endpoint</em> yang memiliki <em>setup slack</em> negatif sementara tahap berikutnya berlebih <em>slack</em>; (2) batasi pergeseran maksimum (lazim $\le 10\%$–$15\%$ periode <em>clock</em>); (3) pastikan tidak ada pelanggaran <em>hold</em> baru pada sisi <em>launch</em> FF2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur FF1 $\to$ FF2 memiliki <em>setup slack</em> $-80\text{ ps}$ dan <em>hold slack</em> $+160\text{ ps}$, sedangkan FF2 $\to$ FF3 memiliki <em>setup slack</em> $+120\text{ ps}$. Menunda clock FF2 sebesar $\Delta L_2 = +80\text{ ps}$ menutup <em>setup</em> FF1 $\to$ FF2 ke $0\text{ ps}$, menjaga <em>setup</em> FF2 $\to$ FF3 di $+40\text{ ps}$, dan <em>hold</em> FF1 $\to$ FF2 di $+80\text{ ps}$ (aman). Latihan: Apa yang terjadi jika $\Delta L_2$ justru dinaikkan ke $+130\text{ ps}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas <em>latch-based time borrowing</em> fungsional (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata ampuh pada <em>physical-aware timing closure</em> (Bab 17). (Sumber: Kahng et al. 2022, Bab 7.4.3 &amp; 8.4.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan <em>useful skew</em> berlebihan untuk mengejar <em>setup</em> di sudut <em>slow</em> yang justru menimbulkan pelanggaran <em>hold</em> tak teratasi di sudut <em>fast</em>.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Hybrid H-Tree + Clock Mesh</h3></summary>
  <p><strong>Catatan:</strong> Menekan sensitivitas <em>clock skew</em> terhadap variasi proses lokal pada prosesor berfrekuensi multi-GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur <em>global H-Tree</em> yang mengemudikan jala logam <em>clock mesh</em> lokal dengan <em>stub</em> pendek menuju flip-flop.</p>
  <h4>Poin bahasan</h4><p><em>Clock mesh</em>, <em>mesh driver</em>, <em>short-circuit current</em> antar-driver, <em>local stub</em>, dan <em>multi-source CTS</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang <em>stub</em> rata-rata dari titik mesh terdekat ke flip-flop pada grid mesh ber-<em>pitch</em> $p_m$ adalah $\le p_m / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembangunan <em>mesh</em>: (1) bangun <em>global H-Tree</em> menuju beberapa <em>mesh driver</em> merata; (2) letakkan grid <em>mesh</em> pada dua lapisan logam atas (mis. M7/M8); (3) sambungkan tiap flip-flop ke titik <em>mesh</em> terdekat menggunakan <em>stub</em> pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inti CPU $2\text{ mm} \times 2\text{ mm}$ memakai <em>clock mesh</em> ber-<em>pitch</em> $100\ \mu\text{m}$ ($20 \times 20$ grid). Jarak maksimum dari persimpangan <em>mesh</em> ke <em>flip-flop</em> hanya $50\ \mu\text{m}$ (tanpa buffer perantara di bawah mesh), memangkas <em>on-chip variation skew</em> secara drastis dibanding pohon murni sedalam 10 tingkat buffer. Latihan: Sebutkan 2 kelemahan utama <em>clock mesh</em> dibandingkan pohon CTS biasa.</p>
  <h4>Batas Cakupan</h4><p>Simulasi elektromagnetik penuh <em>mesh</em> dengan alat SPICE tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ketersediaan lapisan logam atas yang juga digunakan PDN (Bab 5). (Sumber: Kahng et al. 2022, Bab 7.4; Weste &amp; Harris 2011, Bab 13.5.)</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>mesh driver</em> tidak seimbang sehingga terjadi <em>contention current</em> besar di antara driver yang saling bertolak belakang fase.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi On-Chip Variation (OCV) dan Kedalaman Pohon Clock</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi <em>derating penalty</em> akibat perbedaan variasi proses pada jalur <em>launch</em> dan <em>capture</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan jumlah tingkat buffer (<em>tree depth</em>) dan menyeimbangkan <em>common path</em> untuk mengoptimalkan kredit CPPR.</p>
  <h4>Poin bahasan</h4><p>OCV (<em>On-Chip Variation</em>), <em>common path</em>, CPPR (<em>Clock Path Pessimism Removal</em>), dan <em>divergence point</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <em>launch</em> memiliki <em>delay</em> $L_a$ dan <em>capture</em> $L_b$ dengan faktor derating $\pm \delta$, selisih ketidakpastian berkurang bila kedua jalur berbagi bagian pohon panjang (<em>common path</em> $L_c$): penalti hanya mengenai $(L_a - L_c) + (L_b - L_c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi OCV di CTS: (1) usahakan titik percabangan (<em>divergence point</em>) antara dua register yang saling berkomunikasi berada sedekat mungkin dengan <em>sink</em>; (2) batasi variasi panjang/jumlah buffer antara cabang paralel; (3) pastikan penggunaan <em>clock buffer</em> satu tipe untuk <em>common tracking</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur <em>launch</em> dan <em>capture</em> sama-sama memiliki latensi $600\text{ ps}$ dengan <em>derating</em> $\pm 5\%$. Tanpa titik temu (<em>common path</em> $= 0$), pesimisme OCV adalah $600(0{,}05) + 600(0{,}05) = 60\text{ ps}$. Jika keduanya berbagi <em>common trunk</em> sepanjang $450\text{ ps}$, penalti OCV bersih pasca-CPPR turun menjadi $(150 + 150)(0{,}05) = 15\text{ ps}$. Latihan: Hitung pengurangan pesimisme OCV bila <em>common path</em> diperpanjang menjadi $520\text{ ps}$.</p>
  <h4>Batas Cakupan</h4><p>Formulasi statistik AOCV/POCV/LVF dibahas penuh pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisik CTS ke <em>signoff timing</em> di Buku 06 dan Bab 17. (Sumber: Kahng et al. 2022, Bab 7.4 &amp; 8.1.)</p>
  <h4>Kesalahan umum</h4><p>Mencampur tipe sel <code>LVT</code> pada satu cabang dan <code>SVT</code> pada cabang pasangannya sehingga pergeseran PVT merusak keseimbangan <em>skew</em>.</p>
  </details>
  <details>
  <summary><h3>D. Clock Spine, Fishbone, dan Aplikasi pada SoC Heterogen</h3></summary>
  <p><strong>Catatan:</strong> Memilih topologi distribusi alternatif untuk blok memanjang atau chip dengan kepadatan <em>sink</em> berkelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan <em>clock spine/fishbone</em> terhadap <em>H-Tree</em> pada aspek efisiensi kawat dan kontrol <em>skew</em>.</p>
  <h4>Poin bahasan</h4><p><em>Clock spine</em>, <em>fishbone</em>, <em>multi-root CTS</em>, dan <em>power-gated clock domain</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi panjang kawat <em>spine</em> lebih kecil pada blok memanjang ($AR &gt; 2$), dengan <em>branch length</em> $\le W_{\text{short}}/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) untuk blok memanjang $AR \ge 2$, gunakan <em>clock spine</em> sepanjang sumbu panjang dengan <em>rib</em> cabang pendek; (2) tempatkan ICG per klaster di ujung <em>rib</em> agar daya <em>branch</em> dapat dimatikan; (3) pantau <em>skew</em> antar-ujung <em>spine</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pengontrol layar berukuran $4000\ \mu\text{m} \times 600\ \mu\text{m}$ lebih efisien memakai satu <em>clock spine</em> utama di tengah sumbu $4000\ \mu\text{m}$ yang bercabang tegak lurus sejauh $\le 300\ \mu\text{m}$ ke atas/bawah dibanding memaksakan H-Tree simetris. Latihan: Kapan <em>multi-source CTS</em> lebih baik daripada <em>single-root spine</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit pembangkit <em>clock</em> PLL analog.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar pilihan topologi selain H-Tree dan Mesh (Bab 9.B &amp; 10.B). (Sumber: Weste &amp; Harris 2011, Bab 13.5; Kahng et al. 2022, Bab 7.3.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>spine</em> tanpa <em>repeater</em> memadai sepanjang sumbu panjang sehingga ujung terjauh mengalami degradasi <em>slew</em> parah.</p>
  </details>
  <details>
  <summary><h3>E. Audit Kualitas CTS: Skew Group, DCD, dan Crosstalk Sensitivity</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi menyeluruh hasil CTS sebelum menyerahkan berkas ke tahap <em>signal routing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa laporan <em>skew group</em>, <em>max/min latency</em>, <em>duty cycle distortion</em> (DCD), dan <em>early/late slew</em>.</p>
  <h4>Poin bahasan</h4><p><em>Skew group</em>, DCD (<em>Duty Cycle Distortion</em>), <em>half-cycle path</em>, dan <em>clock-data coupling</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jalur <em>half-cycle</em> (mis. posedge $\to$ negedge), anggaran waktu bersih menyusut menjadi $T_{\text{clk}}/2 - \text{DCD} - T_{\text{skew}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa audit CTS: (1) verifikasi tiap <em>skew group</em> mencapai target <em>skew</em> dan <em>max_tran</em>; (2) periksa jalur <em>half-cycle</em> terhadap DCD; (3) kunci sel dan rute <em>clock</em> (<code>set_dont_touch</code> / <code>FIXED</code>) sebelum <em>detail routing</em> sinyal dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada periode $T_{\text{clk}} = 1000\text{ ps}$, jalur <em>half-cycle</em> hanya memiliki waktu $500\text{ ps}$. Jika perbedaan <em>rise/fall delay</em> buffer clock menumpuk menjadi $\text{DCD} = 45\text{ ps}$ dan <em>skew</em> $35\text{ ps}$, anggaran logika tersisa tinggal $420\text{ ps}$. Latihan: Sebutkan 2 pemeriksaan wajib pasca-CTS sebelum perintah <code>route_opt</code> dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Analisis <em>crosstalk</em> mendetail terhadap sinyal tetangga dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang transisi menuju Bab 11 (Dasar Routing). (Sumber: Kahng et al. 2022, Bab 7.4; dokumentasi Cadence CCOpt/Synopsys ICC2.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rute <em>clock</em> tanpa perlindungan sehingga <em>signal router</em> menggeser jalur <em>clock</em> dan merusak keseimbangan <em>skew</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dasar Routing, Routing Grid, Track, Via, dan Pemodelan Kongesti</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi geometris dan algoritmik bagi seluruh proses interkoneksi sinyal digital setelah posisi sel standar dan jaringan clock selesai dikunci.</p>
  <details>
  <summary><h3>A. Routing Grid, GCell, Track, dan Preferred Routing Direction</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ruang interkoneksi tiga dimensi menjadi grid terstruktur bagi alat <em>global</em> dan <em>detailed router</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas <em>track</em> per <em>GCell</em> dan menata arah horizontal/vertikal bergantian antar-lapisan logam.</p>
  <h4>Poin bahasan</h4><p><em>GCell</em> (<em>global routing cell</em>), <em>routing track</em>, <em>pitch</em>, <em>preferred direction</em> (<code>H</code>/<code>V</code>), dan <em>wrong-way routing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas <em>track</em> pada sisi <em>GCell</em> selebar $W_{\text{gcell}}$ di lapisan ber-<em>pitch</em> $p_k$: $C_k = \lfloor W_{\text{gcell}} / p_k \rfloor - O_k$, dengan $O_k$ jumlah <em>track</em> terblokir oleh PDN/macro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi grid: (1) pastikan <code>TRACKS</code> pada DEF selaras dengan <em>grid</em> pin sel standar; (2) periksa <code>GCELLGRID</code> memiliki ukuran seragam (lazim $10$–$20 \times$ tinggi baris sel); (3) periksa arah <em>preferred direction</em> bergantian (M1 H, M2 V, M3 H, dst.).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah <em>GCell</em> berukuran $10\ \mu\text{m} \times 10\ \mu\text{m}$ pada lapisan M3 ber-<em>pitch</em> $0{,}20\ \mu\text{m}$ memiliki kapasitas ideal $\lfloor 10 / 0{,}20 \rfloor = 50$ <em>track</em>. Jika satu <em>power stripe</em> dan spasi memakan $5$ <em>track</em>, kapasitas bersih untuk sinyal tinggal $45$ <em>track</em>. Latihan: Hitung kapasitas bersih <em>GCell</em> $12\ \mu\text{m} \times 12\ \mu\text{m}$ pada M4 ber-<em>pitch</em> $0{,}24\ \mu\text{m}$ bila $15\%$ tertutup PDN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail aturan manufaktur <em>sub-resolution assist feature</em> (SRAF).</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur dasar bagi Bab 12 (<em>Global Routing</em>) dan Bab 13 (<em>Detailed Routing</em>). (Sumber: Kahng et al. 2022, Bab 5.1; Cadence LEF/DEF 5.8.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan terlalu banyak <em>wrong-way routing</em> di lapisan tipis sehingga memotong jalur tegak lurus dan memicu ledakan DRC.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Routing Jalur Tunggal: Lee Maze dan A*</h3></summary>
  <p><strong>Catatan:</strong> Memahami metode pencarian jalur terpendek pada grid dengan kehadiran rintangan (<em>obstacle</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ekspansi gelombang (<em>wave propagation</em>) Lee serta heuristik jarak Manhattan pada algoritma A*.</p>
  <h4>Poin bahasan</h4><p><em>Lee maze routing</em>, <em>wavefront</em>, <em>backtracking</em>, <em>A</em> search<em>, dan </em>heuristic cost* $h(n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya evaluasi simpul A*: $f(n) = g(n) + h(n)$, dengan $g(n)$ biaya dari sumber dan $h(n) = |x_n - x_t| + |y_n - y_t|$ (jarak Manhattan ke target, <em>admissible</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur A<em>: (1) masukkan simpul sumber ke antrean prioritas; (2) ekspansi tetangga bebas rintangan dengan biaya langkah kawat dan penalti </em>via<em> (lebih mahal untuk berpindah lapisan); (3) berhenti saat simpul target keluar dari antrean; (4) lakukan </em>backtracking* membentuk segmen rute.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencari jalur pada grid $100 \times 100$ tanpa halangan: Lee mengeksplorasi area seluas $\sim O(d^2)$ gelombang di sekeliling sumber, sedangkan A* dengan $h(n)$ jarak Manhattan bergerak langsung menuju target sehingga memangkas jumlah simpul yang diekspansi lebih dari $70\%$. Latihan: Apa syarat agar heuristik $h(n)$ menjamin A* tetap menemukan jalur biaya minimum?</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani net 2-pin; net multi-pin dibahas pada subbab 11.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi primitif pencarian lokal pada <em>rip-up and reroute</em> di Bab 13. (Sumber: Kahng et al. 2022, Bab 5.2; Sherwani 1999, Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Memakai bobot heuristik berlebihan ($h(n)$ tidak <em>admissible</em>) sehingga rute menjadi cepat namun memutar tidak optimal.</p>
  </details>
  <details>
  <summary><h3>C. Rectilinear Steiner Minimal Tree (RSMT) untuk Net Multi-Pin</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan net dengan lebih dari dua pin menggunakan titik cabang tambahan (<em>Steiner point</em>) untuk memangkas panjang kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan panjang <em>Minimum Spanning Tree</em> (MST) terhadap <em>Rectilinear Steiner Minimal Tree</em> (RSMT) dan lookup tabel <em>FLUTE</em>.</p>
  <h4>Poin bahasan</h4><p>MST, RSMT, <em>Steiner point</em>, <em>Hanan grid</em>, <em>Hwang's theorem</em>, dan algoritma <em>FLUTE</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Hwang: rasio panjang maksimum antara <em>Rectilinear MST</em> dan <em>RSMT</em> adalah $\frac{L(\text{RMST})}{L(\text{RSMT})} \le \frac{3}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) bangun RMST atau cari entri FLUTE untuk net dengan derajat $p \le 9$; (2) untuk derajat tinggi ($p &gt; 9$), bagi net (<em>net decomposition</em>) menjadi sub-net kecil; (3) gunakan pohon RSMT sebagai panduan <em>global router</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga pin berada di $(0,0)$, $(10,0)$, dan $(0,10)$. MST menghubungkan $(0,0)-(10,0)$ dan $(0,0)-(0,10)$ dengan panjang $20$. Bila ketiga pin di $(0,10), (10,0), (10,20)$, titik Steiner di $(10,10)$ menghasilkan panjang $10+10+10 = 30$, sedangkan MST tanpa titik Steiner membutuhkan $20+20 = 40$ (hemat $25\%$). Latihan: Hitung penghematan panjang RSMT terhadap MST untuk tiga pin $(2,2), (8,2), (5,7)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup <em>timing-driven Steiner tree</em> (Elmore-aware) yang dibahas singkat di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan dekomposisi net multi-pin bagi <em>global router</em> (Bab 12). (Sumber: Kahng et al. 2022, Bab 5.3; Chu &amp; Wong 2008 FLUTE.)</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan net ber-<em>fanout</em> tinggi memakai rantai <em>daisy-chain</em> serial alih-alih pohon Steiner sehingga memicu <em>delay</em> RC kuadratik.</p>
  </details>
  <details>
  <summary><h3>D. Pin Access, Metal Layer Assignment, dan Aturan Via</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap pin sel standar dapat dijangkau <em>router</em> tanpa melanggar spasi minimum tetangganya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi <em>access point</em> pin sel pada lapisan M1/M2 dan menghitung penalti perpindahan lapisan (<em>via cost</em>).</p>
  <h4>Poin bahasan</h4><p><em>Pin access point</em> (AP), <em>track offset</em>, <em>via cut</em>, <em>via pillar</em>, dan <em>blockage/pin-short risk</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu <em>via</em> menambah resistansi $R_v = 5\ \Omega$ setara dengan panjang kawat M2 ($r = 0{,}5\ \Omega/\mu\text{m}$) sebesar $10\ \mu\text{m}$, maka biaya <em>via</em> sebaiknya diberi bobot minimal setara $10\ \mu\text{m}$ kawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan akses pin: (1) pastikan pin sel standar sejajar (<em>on-grid</em>) dengan jalur M2; (2) periksa sel <em>high-pin-density</em> (seperti <code>AOI222</code>) tidak ditempatkan berdampingan rapat; (3) utamakan perpindahan lapisan sesedikit mungkin pada jalur sinyal kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua gerbang 4-input berdekatan hanya memiliki 6 <em>track</em> vertikal M2 yang tersedia untuk melayani 8 pin sinyal. Tanpa <em>cell padding</em> 1–2 site, <em>detailed router</em> terpaksa membuat <em>jog</em> di M1/M3 dan melanggar <em>end-of-line spacing</em>. Latihan: Hitung panjang ekuivalen kawat M3 ($r = 0{,}2\ \Omega/\mu\text{m}$) untuk 2 <em>via</em> seri dengan $R_v = 4\ \Omega$ per <em>via</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup <em>double-patterning color assignment</em> untuk <em>via</em> node sub-7nm.</p>
  <h4>Keterkaitan</h4><p>Menentukan tingkat kemudahan penyelesaian DRC saat <em>detailed routing</em> (Bab 13). (Sumber: Kahng et al. 2022, Bab 6.1–6.2; dokumentasi OpenROAD TritonRoute.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>via resistance</em> dalam fungsi biaya router sehingga jalur sinyal zig-zag naik-turun lapisan dan melambatkan timing.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan Kongesti: Demand, Capacity, Overflow, dan Heatmap</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan menafsirkan peta kongesti (<em>congestion heatmap</em>) hasil <em>global routing</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung <em>overflow</em> lokal, <em>total overflow</em> (TOF), <em>max overflow</em>, serta rasio permintaan terhadap kapasitas ($D/C$).</p>
  <h4>Poin bahasan</h4><p><em>Edge demand</em> ($D$), <em>edge capacity</em> ($C$), <em>overflow</em> ($OF$), <em>routing hotspot</em>, dan <em>horizontal/vertical congestion</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$OF(e) = \max(0, D(e) - C(e))$; total overflow $\text{TOF} = \sum_{e} OF(e)$; rasio kongesti $R_c = D(e)/C(e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosis kongesti: (1) pisahkan peta kongesti horizontal (<code>H</code>) dan vertikal (<code>V</code>); (2) fokuskan perbaikan pada area dengan $R_c &gt; 0{,}95$ atau $OF &gt; 0$; (3) klasifikasikan penyebabnya: <em>macro channel</em> sempit, <em>pin density</em> tinggi, atau <em>PDN blockage</em> berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu tepi <em>GCell</em> horizontal memiliki kapasitas $C = 40$ track dan dilewati $D = 46$ net, sehingga $OF = +6$ ($R_c = 115\%$). Jika <em>hotspot</em> semacam ini mengelompok di 20 tepi sekitar sudut makro SRAM, <em>detailed router</em> dipastikan gagal atau membutuhkan ribuan <em>detour</em>. Latihan: Tentukan apakah lebih baik memperbaiki <em>hotspot</em> <code>TOF = 50</code> terpusat atau <code>TOF = 50</code> tersebar rata di seluruh chip.</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>rip-up and reroute</em> dan <em>layer reassignment</em> dibahas pada Bab 12–13.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator utama sebelum memutuskan apakah perlu kembali ke <em>floorplan/placement</em> (Bab 3/7). (Sumber: Kahng et al. 2022, Bab 5.4; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke <em>detailed routing</em> yang memakan waktu berjam-jam ketika <em>global route overflow</em> masih di atas 1%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Global Routing, Track Assignment, dan Alokasi Sumber Daya Lapisan Logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana koneksi logika dipetakan secara kasar melintasi grid GCell, diseimbangkan antar lapisan logam, dan ditetapkan ke track paralel sebelum memasuki tahap detailed routing.</p>
  <details>
  <summary><h3>A. Algoritma Pencarian Jalur: Lee Maze, Soukup, dan A* Routing</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma pencarian jalur terpendek pada grid routing untuk satu net dua-pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompleksitas memori, waktu eksekusi, dan jaminan optimalitas antara Lee, Soukup, dan A*.</p>
  <h4>Poin bahasan</h4><p>Wave expansion, Manhattan heuristic, guide box, serta fungsi biaya $f(n) = g(n) + h(n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada A*, heuristik jarak Manhattan $h(n) = |x_n - x_t| + |y_n - y_t|$ bersifat admissible untuk routing ortogonal sehingga menjamin jalur terpendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur routing A*: (1) inisialisasi priority queue dari pin sumber; (2) perluas tetangga ortogonal dengan biaya kawat + via + penalti kongesti; (3) berhenti saat pin target dicapai lalu backtrack jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak Manhattan antara $(2,3)$ dan $(12,8)$ adalah $15$ grid. Bila terdapat blockage di tengah, A* hanya memperluas simpul di sekitar blockage dengan $f(n)$ minimum, memangkas area jelajah dibanding Lee Maze. Latihan: Tentukan biaya $g$ dan $h$ di sel $(7,3)$ jika biaya satu langkah horizontal $1$ dan perpindahan lapisan via $3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup routing diagonal X-architecture maupun routing non-Manhattan.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin pencarian dasar bagi global router (Subbab B) dan rip-up/reroute (Bab 13). (Sumber: Kahng et al. 2022, Bab 5.2 &amp; 6.2.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Lee Maze pada seluruh grid chip tanpa bounding box sehingga memori meledak pada net panjang.</p>
  </details>
  <details>
  <summary><h3>B. Pattern Routing (L/Z-Shape), Monotonic Routing, dan Multi-Stage Global Routing</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rute kasar cepat menggunakan pola L dan Z sebelum beralih ke pencarian jalur penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi strategi bertahap dari pattern routing, monotonic routing, hingga maze routing pada net yang gagal.</p>
  <h4>Poin bahasan</h4><p>Pola L-shape, Z-shape, detour, monotonic path, dan congestion-driven edge cost.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi biaya tepi logistik: $c(e) = b(e) + \frac{p(e)}{1 + e^{-k(D(e)/C(e)-1)}}$, dengan $b(e)$ biaya dasar dan $p(e)$ penalti overflow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap global routing: (1) dekomposisi net multi-pin menjadi segmen dua-pin via FLUTE; (2) coba 2 pola L-shape; (3) jika overflow, coba pola Z-shape; (4) untuk sisa net berkongesti, jalankan maze routing sadar-kongesti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah net horizontal-vertikal memiliki 2 pilihan L-shape. Bila salah satu melewati sudut makro SRAM dengan $D/C = 1{,}2$, pattern router memilih L-shape sebaliknya yang melewati kanal terbuka ($D/C = 0{,}65$). Latihan: Jelaskan kapan jalur Z-shape berbelok tiga segmen lebih menguntungkan dibanding L-shape.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail geometris aturan spasi antar kabel pada satu GCell.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan struktur GCell dan kapasitas dari Bab 11 untuk menghasilkan routing guide bagi Bab 13. (Sumber: Kahng et al. 2022, Bab 5.4.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan urutan net tetap tanpa rip-up sehingga net yang dirute belakangan menumpuk seluruh overflow.</p>
  </details>
  <details>
  <summary><h3>C. Rip-Up and Reroute serta Penghilangan Overflow Secara Iteratif</h3></summary>
  <p><strong>Catatan:</strong> Menghapus dan merute ulang net di area padat untuk menekan total overflow mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal iterasi rip-up and reroute (RRR) berbasis bobot historis agar tidak terjadi osilasi.</p>
  <h4>Poin bahasan</h4><p>History cost ($h_e$), negotiated congestion, net ordering, dan convergence criterion (TOF = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan biaya historis ala PathFinder: $h_e^{(t+1)} = h_e^{(t)} + \alpha \cdot \max(0, D(e) - C(e))$, memaksa net fleksibel berpindah dari tepi jenuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur RRR: (1) identifikasi semua tepi dengan $OF(e) &gt; 0$; (2) urutkan net yang melintasinya berdasarkan panjang atau slack; (3) lepas rute lama, naikkan penalti tepi jenuh, lalu rute ulang dengan A*; (4) ulangi hingga TOF = 0 atau batas iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah iterasi 1, TOF turun dari $1.420$ menjadi $380$; pada iterasi 5 dengan kenaikan history cost, TOF mencapai $12$ dan seluruh net kritis tetap di jalur pendek. Latihan: Mengapa net kritis timing sebaiknya diberi prioritas agar tidak digeser ke detour panjang saat RRR?</p>
  <h4>Batas Cakupan</h4><p>Algoritma multicommodity flow kontinyu dibahas hanya sebagai referensi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah desain siap lanjut ke Track Assignment atau harus dikembalikan ke placement. (Sumber: Kahng et al. 2022, Bab 5.4; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Menghapus batas iterasi atau lupa menaikkan biaya historis sehingga dua net terus bertukar jalur tanpa konvergen.</p>
  </details>
  <details>
  <summary><h3>D. Layer Assignment dan Pemanfaatan Lapisan Logam Atas untuk Net Panjang/Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memetakan segmen global 2D ke lapisan logam 3D sesuai resistansi, kapasitansi, dan prioritas timing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan utilisasi lapisan bawah (M2–M4) dan lapisan atas (M5–M8+) dengan mempertimbangkan via stack.</p>
  <h4>Poin bahasan</h4><p>Lapisan tipis (local), lapisan menengah (semi-global), lapisan tebal (global), RC per mikrometer, dan via-pillar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lapisan M7 tebal, resistansi per satuan panjang $r_7$ dapat $5\times$–$10\times$ lebih kecil dari M2 ($r_2$), memangkas tunda RC kuadratik $0{,}5 r C L^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur layer assignment: (1) pindahkan net clock, daya, dan net sinyal panjang (&gt; 100 um) ke lapisan atas; (2) sisakan M2–M3 untuk koneksi lokal antar sel standar; (3) periksa batas kepadatan via di titik naik-turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah net sepanjang $800\ \mu\text{m}$ di M2 ($r = 0{,}5\ \Omega/\mu\text{m}, c = 0{,}2\ \text{fF}/\mu\text{m}$) memiliki komponen tunda kawat $0{,}5(400\ \Omega)(160\ \text{fF}) = 32\ \text{ps}$. Dipindah ke M6 ($r = 0{,}08\ \Omega/\mu\text{m}, c = 0{,}22\ \text{fF}/\mu\text{m}$), tunda kawat turun menjadi $5{,}6\ \text{ps}$ walau ditambah 2 via stack. Latihan: Hitung trade-off antara pengurangan $R$ kawat dan penambahan $R_v$ dari 8 via seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi redistribution layer (RDL) untuk packaging flip-chip.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pemodelan parasitik Bab 14 dan strategi NDR clock di Bab 9. (Sumber: Kahng et al. 2022, Bab 5.5.)</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh net pendek di lapisan atas sehingga via stack memblokir kanal routing dan memboroskan ruang.</p>
  </details>
  <details>
  <summary><h3>E. Track Assignment: Menyelaraskan Segmen Global ke Jalur Fisik Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi panduan rute di dalam GCell menjadi segmen kawat teratur pada track fisik tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konflik tumpang-tindih (overlap) dan menjaga spasi minimum serta panjang kawat saat memilih track.</p>
  <h4>Poin bahasan</h4><p>Routing track, panel, overlap cost, preferred direction, dan blockage avoidance.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu panel berisi $T$ track horizontal/vertikal; tiap segmen $i$ diberi track $t_i$ guna meminimalkan $\sum (w_{\text{ov}} \cdot \text{Overlap}(i,j) + w_{\text{wire}} \cdot \text{Wire}(i))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah track assignment: (1) bagi chip menjadi panel sejajar arah utama lapisan; (2) kumpulkan segmen i-net dan pin di panel; (3) tempatkan segmen terpanjang dulu pada track dengan overlap terkecil; (4) serahkan konflik kecil tersisa ke detailed router.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua segmen net bersebelahan di GCell yang sama memiliki bentang horizontal $[10,50]$ dan $[30,80]$. Jika keduanya ditaruh di track 4, terjadi overlap $20$ unit; track assigner memindahkan segmen kedua ke track 5 agar bebas tumpang-tindih. Latihan: Jelaskan mengapa penempatan pin di tepi panel memengaruhi pilihan track terbaik.</p>
  <h4>Batas Cakupan</h4><p>Optimasi jog kompleks dan DRC pin-escape diselesaikan di tahap detailed routing (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil global routing (Bab 11–12) ke detailed routing (Bab 13). (Sumber: Kahng et al. 2022, Bab 6.1.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panjang segmen saat mengurutkan track assignment sehingga net panjang terpotong-potong menjadi banyak jog.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi Global Routing Guide dan Kendala Routing Khusus (NDR, Shielding)</h3></summary>
  <p><strong>Catatan:</strong> Menyisipkan aturan Non-Default Rule (NDR) dan shielding untuk net sensitif sejak tahap global routing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi kapasitas ekstra akibat double-width, double-spacing, dan kawat perisai VSS.</p>
  <h4>Poin bahasan</h4><p>NDR (2W2S, 1W2S), shielding, route guide, dan reservation factor pada GCell.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu net NDR <code>2W2S</code> (lebar ganda, spasi ganda) membutuhkan kapasitas efektif sekitar $2{,}5\times$–$3\times$ dibanding net default <code>1W1S</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) definisikan aturan NDR di LEF/Tcl; (2) terapkan pada net clock, sinyal analog, atau bus kritis; (3) sisipkan faktor reservasi kapasitas di global router agar tidak timbul overflow pasca-routing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 8 net clock memakai <code>2W2S</code> dengan perisai VSS di kedua sisinya, kanal GCell selebar 40 track kehilangan sekitar $8 \times 4 = 32$ track (80% kapasitas). Global router harus menyebarkan net tersebut ke beberapa GCell. Latihan: Tentukan berapa tambahan track yang dikonsumsi oleh 5 net <code>1W2S</code> tanpa shield.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi noise dan kopling kapasitif pasca-rute dianalisis pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kebijakan CTS (Bab 9–10) dengan jaminan signal integrity (Bab 15). (Sumber: Cadence LEF/DEF 5.8; Kahng et al. 2022, Bab 6.3.)</p>
  <h4>Kesalahan umum</h4><p>Menerapkan NDR pada seluruh net sinyal tanpa alasan kritis sehingga kanal routing cepat jenuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Detailed Routing, Optimasi Via, dan Efek Antena</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada pembentukan geometri kawat dan via yang sah terhadap aturan DRC foundry, optimalisasi jumlah serta keandalan via, dan mitigasi kerusakan oksida gerbang akibat efek antena.</p>
  <details>
  <summary><h3>A. Arsitektur Detailed Router Modern: Switchbox, Gridless, dan Parallel Tile</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana detailed router mengubah guide global menjadi poligon logam bebas DRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan partisi tile paralel, aturan cek DRC inkremental, dan mekanisme penyelesaian bentrok lokal.</p>
  <h4>Poin bahasan</h4><p>Detailed routing tile, switchbox, rip-up window, DRC-clean wire, dan parallel worker thread.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan detailed routing diskalakan dengan membagi die menjadi grid jendela (misal $7 \times 7$ GCell) yang digeser berselang-seling (<em>checkered offset</em>) agar dua thread tidak saling menimpa poligon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap eksekusi: (1) terapkan routing guide ke tiap jendela; (2) hubungkan pin sel ke segmen track; (3) periksa pelanggaran spasi, lebar, dan end-of-line; (4) perluas jendela rip-up untuk memperbaiki sisa DRC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tile pertama, router menyelesaikan 98% net tanpa DRC; 2% sisa berupa short dekat sudut sel AOI diselesaikan pada iterasi kedua dengan menggeser via satu pitch. Latihan: Mengapa jendela paralel tidak boleh saling berbatasan langsung saat penulisan poligon?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata letak khusus sel analog dan custom transistor-level.</p>
  <h4>Keterkaitan</h4><p>Menggunakan output track assignment dari Bab 12 dan menjadi input ekstraksi RC Bab 14. (Sumber: Kahng et al. 2022, Bab 6.2; dokumentasi TritonRoute.)</p>
  <h4>Kesalahan umum</h4><p>Mengeksekusi detailed routing saat kongesti global masih tinggi sehingga iterasi rip-up tak kunjung konvergen.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Aturan DRC Lanjutan saat Routing: End-of-Line, Cut Spacing, dan Min Area</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan geometris node modern yang paling sering memicu pelanggaran saat detailed routing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis pelanggaran end-of-line (EOL), minimum area logam, same-net/diff-net cut spacing, dan wrong-way jog.</p>
  <h4>Poin bahasan</h4><p>EOL spacing, min-area metal rule, parallel run length (PRL), dan corner-to-corner cut spacing.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan minimum area menuntut luas pulau logam $A = w \cdot L \ge A_{\min}$; bila sebuah via pad terlalu kecil, router menambahkan stub (<em>extension</em>) sepanjang $L_{\text{ext}} = A_{\min}/w - L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemecahan DRC lokal: (1) periksa log jenis pelanggaran terbanyak; (2) untuk min-area, perpanjang ujung stub logam; (3) untuk EOL/cut spacing, ganti tipe orientasi via (horizontal vs vertikal) atau geser satu track.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan M2 mensyaratkan $A_{\min} = 0{,}042\ \mu\text{m}^2$ dan lebar kawat $w = 0{,}06\ \mu\text{m}$, sehingga panjang minimum kawat M2 adalah $L_{\min} = 0{,}70\ \mu\text{m}$. Via yang langsung naik ke M3 tanpa stub akan melanggar min-area. Latihan: Hitung panjang minimum stub jika $w = 0{,}05\ \mu\text{m}$ dan $A_{\min} = 0{,}025\ \mu\text{m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi DRC signoff penuh menggunakan Calibre/ICV dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menurunkan beban iterasi DRC pasca-rute (Bab 18) dan meningkatkan yield (Bab 20). (Sumber: Kahng et al. 2022, Bab 6.1 &amp; 9.1.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelanggaran kecil <code>min-area</code> atau <code>cut-spacing</code> hingga akhir alur berharap tim signoff menyelesaikannya.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Via: Redundant Via Insertion (Multi-Cut Via) dan Via Doubling</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan keandalan manufaktur dan menurunkan resistansi kontak dengan mengganti via tunggal menjadi via ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan laju kegagalan akibat open-via serta dampak penambahan kapasitansi/spasi lokal.</p>
  <h4>Poin bahasan</h4><p>Single-cut via, double-cut/redundant via (DVI), yield loss rate, dan via resistance reduction.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika probabilitas gagal satu via adalah $p_v$, maka probabilitas gagal kedua via paralel turun menjadi $p_v^2$ (dengan asumsi kegagalan independen), dan resistansi efektif turun menjadi $R_v / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sisip via ganda: (1) jalankan setelah detailed routing DRC-clean; (2) coba sisipkan multi-cut via di semua posisi tanpa memicu DRC baru; (3) prioritaskan net clock, jalur kritis timing, dan net dengan beban arus tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu desain memiliki $10^6$ via dengan tingkat cacat per via $p_v = 10^{-7}$. Konversi 95% via menjadi via ganda menurunkan perkiraan chip gagal open-via secara signifikan sekaligus memangkas resistansi jalur daya/clock separuh. Latihan: Hitung resistansi ekuivalen jalur dengan 4 via ganda seri jika satu via tunggal $R_v = 6\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata letak via array khusus pada padframe I/O dan power mesh.</p>
  <h4>Keterkaitan</h4><p>Mendukung target keandalan EM (Bab 16) dan DFM yield (Bab 20). (Sumber: Kahng et al. 2022, Bab 9.2.)</p>
  <h4>Kesalahan umum</h4><p>Memaksakan via ganda sebelum routing selesai sehingga menghalangi kanal akses pin sel standar.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Efek Antena (Plasma-Induced Gate Oxide Damage) dan Rasio PAE</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana muatan plasma selama etsa logam dapat merusak oksida gerbang transistor CMOS tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Partial Antenna Ratio (PAR) dan Cumulative Antenna Ratio (CAR) dari geometri logam terhadap luas gerbang.</p>
  <h4>Poin bahasan</h4><p>Plasma charging, gate oxide breakdown, Partial Area Ratio ($PAR$), Cumulative Area Ratio ($CAR$), dan antenna rule foundry.</p>
  <h4>Definisi &amp; notasi</h4><p>$PAR = \frac{A_{\text{metal}}}{A_{\text{gate}}}$ atau versi sidewall $PAR_{\text{side}} = \frac{P_{\text{metal}} \cdot t_{\text{metal}}}{A_{\text{gate}}}$; pelanggaran terjadi bila $PAR &gt; AR_{\max}$ (misal $400$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi pelanggaran: (1) periksa laporan antenna check pasca-rute; (2) bedakan pelanggaran pada satu lapisan (PAR) vs akumulasi antar lapisan (CAR); (3) periksa apakah pin penerima sudah memiliki difusi terhubung (penggerak/dioda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat M3 sepanjang $250\ \mu\text{m}$ lebar $0{,}2\ \mu\text{m}$ ($A_{\text{metal}} = 50\ \mu\text{m}^2$) terhubung ke satu gerbang penerima ($A_{\text{gate}} = 0{,}08\ \mu\text{m}^2$) tanpa difusi. Rasio $PAR = 50 / 0{,}08 = 625 &gt; 400$ sehingga melanggar aturan antena. Latihan: Hitung panjang maksimum kawat M3 yang diizinkan jika $w = 0{,}2\ \mu\text{m}$, $A_{\text{gate}} = 0{,}1\ \mu\text{m}^2$, dan batas $AR_{\max} = 400$.</p>
  <h4>Batas Cakupan</h4><p>Aturan antenna signoff formal lintas-lapisan dicek kembali di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proses finishing rute sebelum ekstraksi parasitik (Bab 14). (Sumber: Weste &amp; Harris 2011; Kahng et al. 2022, Bab 6.3.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas logam hanya dari satu segmen tanpa memasukkan total poligon yang tersambung secara elektrik pada tahap proses yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Teknik Perbaikan Antena: Metal Layer Jumping dan Antenna Diode Insertion</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki pelanggaran efek antena dengan dampak minimal terhadap timing dan kongesti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara memutus kawat lewat metal jumper atau menambahkan sel antenna diode di dekat pin gerbang.</p>
  <h4>Poin bahasan</h4><p>Metal jumping (layer hopping), reverse-biased diode, leakage penalty, dan DRC cleanliness.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memotong kawat M3 yang terlalu panjang menjadi segmen pendek lalu meloncat ke lapisan atas M4 (<em>layer jump</em>), luas M3 yang terhubung langsung ke gerbang pada saat etsa M3 turun drastis di bawah $AR_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi perbaikan: (1) coba metal jumping dulu (nol tambahan area sel dan nol kapasitansi difusi berlebih pada timing sensitif); (2) bila tak ada ruang track di lapisan atas, sisipkan sel antenna diode dekat pin input gerbang yang melanggar; (3) periksa ulang DRC dan STA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat M3 dengan $PAR = 625$ dipecah tepat $20\ \mu\text{m}$ dari gerbang lalu dinaikkan ke M4 untuk sisa panjang $230\ \mu\text{m}$. Pada langkah etsa M3, gerbang hanya melihat luas $20 \times 0{,}2 = 4\ \mu\text{m}^2$, sehingga $PAR = 4 / 0{,}08 = 50 \ll 400$. Latihan: Kapan sisip antenna diode lebih disarankan daripada jumper?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain internal sel ESD padframe yang dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Hasil perbaikan langsung diverifikasi pada ERC/Antenna Signoff (Bab 18). (Sumber: Kahng et al. 2022, Bab 6.3; panduan foundry PDK.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan antenna diode jauh dari pin input gerbang sehingga kawat antara diode dan gerbang masih melanggar rasio antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ekstraksi Parasitik (RC/RLC) dan Pemodelan Interkoneksi Pasca-Rute</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metode konversi geometri logam 3D menjadi model rangkaian resistansi-kapasitansi (RC) dalam format SPEF untuk mendukung analisis timing, noise, dan IR-drop.</p>
  <details>
  <summary><h3>A. Komponen Fisik Resistansi dan Kapasitansi Interkoneksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resistansi lembar, resistansi via, kapasitansi area, fringe, dan kapasitansi kopling lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapasitansi ke ground ($C_g$) dan kapasitansi kopling ke tetangga ($C_c$) dalam tumpukan logam 3D.</p>
  <h4>Poin bahasan</h4><p>Sheet resistance ($R_s$), fringe capacitance, coupling capacitance ($C_c$), thickness ($t$), dan permittivity ($\epsilon = \epsilon_r \epsilon_0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R = R_s \frac{L}{w}$; $C_{\text{plate}} = \epsilon \frac{w L}{h}$; kapasitansi lateral $C_c \approx \epsilon \frac{t L}{s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi manual: (1) ambil nilai $R_s$ dan ketebalan lapisan dari techfile/ITF; (2) hitung $R$ sepanjang segmen plus jumlah via; (3) pisahkan komponen $C_{\text{plate}}$, $C_{\text{fringe}}$, dan $C_c$ terhadap kawat sejajar terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat M3 ($R_s = 0{,}15\ \Omega/\square$, $w = 0{,}1\ \mu\text{m}$, $L = 100\ \mu\text{m}$) memiliki $R = 0{,}15 \times (100/0{,}1) = 150\ \Omega$. Dengan ketebalan dielektrik dan spasi sempit node lanjut, $C_c$ bisa mencapai $&gt; 60\%$ dari total kapasitansi net. Latihan: Apa dampak menyusutnya jarak antar kawat $s$ terhadap dominasi $C_c$?</p>
  <h4>Batas Cakupan</h4><p>Efek induktansi frekuensi tinggi RLC dibahas singkat di Subbab E.</p>
  <h4>Keterkaitan</h4><p>Menyediakan parameter dasar bagi analisis crosstalk (Bab 15) dan STA pasca-rute (Bab 17). (Sumber: Weste &amp; Harris 2011, Bab 6; Kahng et al. 2022, Bab 7.2.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kapasitansi datar (<em>parallel-plate</em>) saja pada node &lt; 45nm sehingga mengabaikan komponen fringe dan kopling.</p>
  </details>
  <details>
  <summary><h3>B. Model Ekstraksi: 2D/2.5D Lookup Table vs 3D Field Solver</h3></summary>
  <p><strong>Catatan:</strong> Memilih tingkat akurasi ekstraksi parasitik antara tahap iterasi cepat dan signoff akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off kecepatan komputasi terhadap akurasi antara pola lookup table dan pemecah persamaan Maxwell 3D.</p>
  <h4>Poin bahasan</h4><p>Interconnect Technology File (ITF/ICT/QRC), pattern-matching 2.5D, BEM/FEM 3D field solver, dan golden correlation.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstraksi 2.5D mengevaluasi penampang lokal terhadap pola prahitung dengan kesalahan lazim $&lt; 3\%$–$5\%$, sedangkan field solver 3D menyelesaikan persamaan Laplace/Poisson secara numerik sebagai referensi <em>golden</em> ($&lt; 1\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan ekstraktor: (1) gunakan ekstraksi internal router (<em>native RC</em>) saat placement/CTS/routing; (2) jalankan ekstraktor signoff 2.5D (StarRC/QRC/xRC) untuk STA dan SI; (3) gunakan solver 3D pada struktur kritis (clock trunk, bus paralel panjang, atau kalibrasi PDK).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekstraksi 2.5D chip 20 juta gerbang selesai dalam 25 menit pada server cluster, sedangkan solver 3D penuh untuk seluruh chip tidak praktis sehingga hanya diaktifkan untuk net terpilih (<em>hybrid 3D extraction</em>). Latihan: Mengapa korelasi RC antara router dan signoff extractor wajib dikalibrasi sejak awal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penurunan rumus elemen hingga (FEM) secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi angka slack antara Bab 12–13 dan Bab 17. (Sumber: dokumentasi Synopsys StarRC / Cadence Quantus.)</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor kalibrasi RC usang dari node berbeda saat mengoptimasi timing di router.</p>
  </details>
  <details>
  <summary><h3>C. Format Data SPEF (IEEE 1481) dan Dekomposisi R/C Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Membaca struktur berkas SPEF dan memahami bagaimana net diwakili sebagai graf RC terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan bagian <code><em>NAME_MAP</code>, <code></em>D_NET</code>, <code><em>CONN</code>, <code></em>CAP</code>, dan <code>*RES</code> beserta perbedaan coupled vs lumped SPEF.</p>
  <h4>Poin bahasan</h4><p>SPEF (Standard Parasitic Exchange Format), lumped-C, Elmore RC tree, coupling cap node, dan Pi-model.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam format <code>*D_NET net_id total_cap</code>, tiap segmen kawat dipecah menjadi pasangan resistansi dan kapasitansi ke ground atau antar dua node berbeda (<code>C_id node1 node2 val</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi SPEF: (1) periksa satuan (<code><em>T_UNIT</code>, <code></em>C_UNIT</code>, <code><em>R_UNIT</code>); (2) pastikan nol net gagal terekstraksi (</em>unmapped/floating net<em>); (3) pastikan mode </em>coupled* (<code>-c</code> / coupling caps) aktif saat menjalankan analisis SI/crosstalk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris <code>*CAP 1 netA:1 netB:4 0.0023</code> menunjukkan kapasitansi kopling $2{,}3\ \text{fF}$ antara node 1 dari <code>netA</code> dan node 4 dari <code>netB</code>. Bila opsi <em>coupling</em> dimatikan, nilai ini dipindahkan ke ground sehingga analisa crosstalk menjadi buta. Latihan: Identifikasi risiko bila STA pasca-rute memakai SPEF tanpa informasi koordinat atau coupling cap.</p>
  <h4>Batas Cakupan</h4><p>Format SPF/DSPF tingkat transistor dibahas pada konteks LVS/simulasi analog.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan berkas utama menuju PrimeTime/Tempus (Buku 06 &amp; Bab 17) serta RedHawk (Bab 16). (Sumber: IEEE Std 1481-2019; dokumentasi EDA.)</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan berkas SPEF dari sudut RC <em>typical</em> dengan liberty timing dari sudut <em>worst-case</em> secara tidak sengaja.</p>
  </details>
  <details>
  <summary><h3>D. Sudut Ekstraksi RC (RC Corners): Cbest, Cworst, RCbest, RCworst, dan Typical</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana variasi ketebalan logam dan dielektrik menghasilkan sudut parasitik ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi sudut RC terhadap sudut PVT sel untuk kasus setup (max) dan hold (min).</p>
  <h4>Poin bahasan</h4><p>Cworst (kapasitansi tinggi, tebal/sempit), RCworst (resistansi kawat tinggi), Cbest, RCbest, dan variasi ketebalan CMP.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sudut <code>RCworst</code>, ketebalan logam minimum dan spasi melebar sedikit sehingga $R$ melonjak (buruk untuk jalur kawat panjang), sedangkan pada <code>Cworst</code>, tinggi logam maksimum dan dielektrik tipis membuat $C$ maksimum (buruk untuk driver kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur signoff corner: (1) gunakan <code>Cworst</code> dan <code>RCworst</code> (plus varian suhu <code>-40C</code> atau <code>125C</code> sesuai inversi suhu) untuk analisis setup; (2) gunakan <code>Cbest</code> dan <code>RCbest</code> untuk analisis hold; (3) periksa <em>wire-dominated</em> vs <em>cell-dominated path</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu jalur panjang di lapisan M6 sangat sensitif terhadap <code>RCworst</code> karena tunda $R_{\text{wire}} C_{\text{load}}$ mendominasi; jalur lokal pendek di M2 justru bisa lebih lambat pada <code>Cworst</code>. Latihan: Tentukan pasangan sudut RC yang paling berisiko memicu pelanggaran hold.</p>
  <h4>Batas Cakupan</h4><p>Teori derating OCV/POCV pada STA sel dibahas lengkap di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar cakupan signoff multi-corner pada Bab 17. (Sumber: Kahng et al. 2022, Bab 7.2; dokumentasi foundry PDK.)</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa satu sudut <code>worst-case</code> tunggal dan melewatkan kasus silang <code>Cworst</code> vs <code>RCworst</code>.</p>
  </details>
  <details>
  <summary><h3>E. Efek Induktansi (RLC), Skin Effect, dan Batas Validitas Model RC</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan efek induktansi dan skin effect mulai tidak dapat diabaikan pada chip digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi frekuensi lutut sinyal dan kriteria panjang kawat kritis untuk menentukan perlu tidaknya ekstraksi RLC.</p>
  <h4>Poin bahasan</h4><p>Induktansi loop ($L$), return path, ringing/overshoot, waktu naik ($t_r$), dan skin depth ($\delta$).</p>
  <h4>Definisi &amp; notasi</h4><p>Efek induktansi signifikan bila $t_r &lt; 2 l \sqrt{LC}$ dan resistansi kawat cukup rendah ($R l &lt; 2 \sqrt{L/C}$); skin depth $\delta = \sqrt{\frac{\rho}{\pi f \mu}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyaringan: (1) hitung rasio $R$ terhadap impedansi karakteristik $\sqrt{L/C}$; (2) periksa jalur clock trunk global lebar dan bus I/O berkecepatan tinggi; (3) pastikan jalur balik ground (return path) bersebelahan dekat guna memperkecil loop area.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat global selebar $3\ \mu\text{m}$ di lapisan atas pada chip 5 GHz ($t_r = 30\ \text{ps}$) memiliki resistansi rendah sehingga berisiko mengalami overshoot bila tidak memiliki jalur balik VSS paralel. Latihan: Mengapa kawat M1/M2 tipis di dalam inti logika hampir selalu cukup dimodelkan sebagai RC murni?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan elektromagnetik penuh S-parameter untuk SerDes dibahas pada buku integritas sinyal tingkat paket.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas validitas pemodelan noise pada Bab 15. (Sumber: Rabaey et al. 2003, Bab 4; Weste &amp; Harris 2011.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jarak return path VSS saat merutekan clock berkecepatan multi-GHz di lapisan atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Crosstalk, Signal Integrity (SI), dan Noise Signoff</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana kopling kapasitif antar kawat paralel menimbulkan gangguan glitch maupun perlambatan/percepatan timing, serta cara memitigasinya secara efektif.</p>
  <details>
  <summary><h3>A. Mekanisme Kopling Kapasitif: Aggressor, Victim, dan Miller Factor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak peralihan tegangan pada kawat tetangga terhadap kapasitansi efektif kawat korban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek Miller (0, 1, atau 2) berdasarkan arah transisi relatif antara aggressor dan victim.</p>
  <h4>Poin bahasan</h4><p>Aggressor net, victim net, capacitive coupling ($C_c$), in-phase switching, dan opposite-phase switching.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{eff}} = C_g + k_M \cdot C_c$, dengan faktor Miller $k_M = 0$ (searah), $k_M = 1$ (aggressor diam), dan $k_M = 2$ (berlawanan arah). Pada kasus ekstrem di mana slew aggressor jauh lebih cepat, faktor efektif bisa melebihi $2$ (hingga $\sim 3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) identifikasi semua pasangan kawat sejajar panjang; (2) periksa rasio $C_c / (C_g + C_c)$; (3) bedakan apakah victim sedang diam (<em>noise glitch</em>) atau sedang berpindah (<em>crosstalk delta delay</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu victim net memiliki $C_g = 20\ \text{fF}$ dan $C_c = 15\ \text{fF}$ ke aggressor tunggal. Saat aggressor beralih berlawanan arah, beban efektif melonjak menjadi $20 + 2(15) = 50\ \text{fF}$ (naik 150% dibanding $C_g$ saja). Latihan: Hitung $C_{\text{eff}}$ saat keduanya berpindah searah.</p>
  <h4>Batas Cakupan</h4><p>Kopling induktif mutual ($M$) diabaikan untuk sinyal inti lokal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi model parasitik SPEF dari Bab 14 untuk analisis SI (Subbab B–E). (Sumber: Kahng et al. 2022, Bab 7.3; Weste &amp; Harris 2011.)</p>
  <h4>Kesalahan umum</h4><p>Menetapkan faktor Miller tetap 1.5 pada seluruh net tanpa memeriksa jendela waktu transisi.</p>
  </details>
  <details>
  <summary><h3>B. Crosstalk Delay (Slowdown dan Speedup) serta Timing Window Overlap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran tunda sinyal akibat crosstalk dan menyaring kasus mustahil menggunakan jendela waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dampak slowdown terhadap setup slack dan speedup terhadap hold slack.</p>
  <h4>Poin bahasan</h4><p>Delta delay ($\Delta d$), timing window (TW), arrival time interval, dan pessimism reduction.</p>
  <h4>Definisi &amp; notasi</h4><p>Crosstalk delay hanya dihitung jika timing window aggressor $[t_{a,\min}, t_{a,\max}]$ tumpang tindih dengan timing window victim $[t_{v,\min}, t_{v,\max}]$ serta kedua net tidak saling eksklusif secara logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis SI-STA: (1) jalankan STA awal untuk memperoleh timing window; (2) hitung $\Delta d$ untuk pasangan yang tumpang tindih; (3) perbarui timing window secara iteratif hingga konvergen; (4) cek setup dan hold baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Victim memiliki setup slack $+35\ \text{ps}$, tetapi mengalami slowdown $+50\ \text{ps}$ karena 2 aggressor berlawanan arah berpindah pada jendela waktu yang sama, mengubah slack menjadi $-15\ \text{ps}$. Latihan: Mengapa speedup negatif ($\Delta d &lt; 0$) dapat memicu pelanggaran hold pada jalur pendek?</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma propagasi jendela waktu CCS/ECSM merujuk ke Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi erat dengan timing closure sadar-fisik di Bab 17. (Sumber: Kahng et al. 2022, Bab 7.3; dokumentasi PrimeTime SI/Tempus SI.)</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan timing window filtering sehingga alat melaporkan ribuan pelanggaran semu dari net yang tak pernah berpindah bersamaan.</p>
  </details>
  <details>
  <summary><h3>C. Crosstalk Noise (Glitch/Bump) dan Kriteria Noise Margin Penerima</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi amplitudo dan lebar pulsa gangguan pada kawat diam agar tidak menyebabkan kesalahan logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tinggi puncak glitch terhadap kurva kekebalan derau (Noise Immunity Curve / DC noise margin) gerbang penerima.</p>
  <h4>Poin bahasan</h4><p>Glitch height ($V_{\text{peak}}$), pulse width ($W_p$), overshoot, undershoot, dan functional failure threshold.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan orde pertama puncak glitch: $V_{\text{peak}} \approx V_{DD} \cdot \frac{C_c}{C_c + C_g} \cdot \frac{R_v}{R_v + R_a}$ (dengan aproksimasi transisi cepat aggressor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi glitch: (1) saring glitch di bawah batas ambang (misal $25\%$–$30\%\ V_{DD}$); (2) periksa sensitivitas sel penerima (clock pin dan async reset sangat sensitif); (3) periksa apakah glitch berpropagasi melewati gerbang berikutnya hingga input D flip-flop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada teknologi $V_{DD} = 0{,}8\ \text{V}$, victim memiliki $C_c = 12\ \text{fF}$, $C_g = 18\ \text{fF}$, dan driver lemah sehingga memicu bump $0{,}28\ \text{V}$ ($35\%\ V_{DD}$) saat aggressor beralih. Bila bump ini menimpa jalur clock atau reset asinkron, risiko salah-picu sangat tinggi. Latihan: Sebutkan dua cara menurunkan rasio impedansi $R_v / R_a$ tanpa merute ulang.</p>
  <h4>Batas Cakupan</h4><p>Analisis noise pada sinyal analog atau SRAM sense-amp berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menentukan prioritas perbaikan layout sebelum signoff DRC/LVS (Bab 18–19). (Sumber: Rabaey et al. 2003, Bab 5; Kahng et al. 2022, Bab 7.3.)</p>
  <h4>Kesalahan umum</h4><p>Memeriksa puncak tegangan glitch saja tanpa memperhatikan apakah lebar pulsa cukup besar untuk lolos ke tahap gerbang berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Mitigasi Crosstalk: Upsizing, Buffering, Spacing, dan Wire Shielding</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknik perbaikan crosstalk paling ekonomis sesuai jenis net dan ruang kosong yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efektivitas upsize driver, sisip repeater, perlebar spasi (NDR), dan shielding VSS/VDD.</p>
  <h4>Poin bahasan</h4><p>Driver upsizing, repeater insertion, layer promotion, net spreading, dan co-planar shielding.</p>
  <h4>Definisi &amp; notasi</h4><p>Memperlebar spasi dari $s$ ke $2s$ umumnya memangkas $C_c$ sebesar $\sim 40\%$–$50\%$, sedangkan menyisipkan shield VSS di kedua sisi meredam hampir $100\%$ kopling langsung dari tetangga sebidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan mitigasi praktis: (1) <em>upsize</em> driver victim untuk menurunkan resistansi penahan $R_v$ (murah); (2) <em>buffer insertion</em> pada victim panjang guna memotong $C_c$ terakumulasi; (3) geser/sebar kawat (<em>spread wires</em>); (4) gunakan shielding khusus untuk clock dan reset sensitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Glitch $0{,}28\ \text{V}$ pada net <code>rst_n</code> diatasi dengan mengganti driver <code>INV_X1</code> menjadi <code>INV_X4</code> sehingga $R_v$ turun hampir 4x dan puncak bump turun menjadi $0{,}11\ \text{V}$ tanpa menggeser satu pun kawat tetangga. Latihan: Mengapa <em>upsizing</em> driver aggressor justru memperburuk glitch pada victim?</p>
  <h4>Batas Cakupan</h4><p>Perubahan layout harus diikuti verifikasi DRC dan STA ulang (Bab 17–18).</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata utama pada siklus perbaikan ECO di Bab 17. (Sumber: Kahng et al. 2022, Bab 7.3 &amp; 8.4.)</p>
  <h4>Kesalahan umum</h4><p>Memasang shielding VSS pada ratusan bus data biasa sehingga kapasitas routing runtuh dan memicu kongesti baru.</p>
  </details>
  <details>
  <summary><h3>E. Cross-Talk pada Jaringan Clock dan Jalur Reset Asinkron</h3></summary>
  <p><strong>Catatan:</strong> Melindungi sinyal global paling kritis dari gangguan noise dan jitter akibat kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan perlindungan fisik seperti NDR <code>2W2S</code>, shielding kontinu, dan penyambungan via shield ke grid VSS.</p>
  <h4>Poin bahasan</h4><p>Clock jitter, spurious pulse, shield stitching via, dan minimum distance to power rail.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk efektivitas shielding maksimal pada frekuensi tinggi, kawat perisai VSS harus di-<em>stitch</em> (dihubungkan lewat via) ke jaringan VSS utama tiap jarak tertentu (lazim setiap $50$–$100\ \mu\text{m}$) agar tidak bertindak sebagai kawat mengambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan clock/reset: (1) pastikan net clock dirute memakai NDR dengan spasi ganda; (2) periksa laporan SI khusus domain clock (batas jitter ketat, misal $&lt; 5$–$10\ \text{ps}$); (3) tambahkan shield ter-stitch bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat clock trunk sepanjang $1{,}2\ \text{mm}$ yang didampingi bus data 32-bit tanpa spasi ekstra mengalami jitter $\pm 18\ \text{ps}$ (memakan hampir 10% siklus clock 5 GHz). Setelah dipindahkan ke lapisan atas dengan NDR + shield ter-stitch, jitter turun di bawah $2\ \text{ps}$. Latihan: Apa bahaya jika kawat shield VSS dibiarkan <em>floating</em> tanpa via ke grid daya?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis jitter acak termal PLL internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas CTS (Bab 9–10) dengan keandalan timing akhir (Bab 17). (Sumber: Kahng et al. 2022, Bab 7.3; dokumentasi Signoff SI.)</p>
  <h4>Kesalahan umum</h4><p>Merutekan bus data paralel kecepatan tinggi menempel langsung di sebelah kawat clock trunk untuk menghemat ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis IR-Drop Statis/Dinamis dan Keandalan Elektromigrasi (EM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi kekuatan jaringan distribusi daya (PDN) agar tegangan suplai tetap stabil selama lonjakan arus dan jalur logam tahan terhadap degradasi elektromigrasi sepanjang umur chip.</p>
  <details>
  <summary><h3>A. Pemodelan Jaringan Daya (PDN Grid) dan Analisis IR-Drop Statis</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penurunan tegangan rata-rata pada grid VDD/VSS menggunakan persamaan hukum Ohm matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan sistem linear $G \cdot V = I$ untuk mengidentifikasi titik lemah (<em>IR-drop hotspot</em>) akibat daya rata-rata.</p>
  <h4>Poin bahasan</h4><p>Static IR-drop, power grid resistance matrix ($G$), switching power rata-rata, dan voltage drop budget.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan tegangan total adalah $\Delta V = \Delta V_{\text{VDD}} + \Delta V_{\text{VSS}}$; budget lazim membatasi static IR-drop di $\le 2\%$–$3\%\ V_{DD}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis statis: (1) ekstrak parasitik RC penuh jaringan PDN (dari bump/pad hingga follow-pin M1); (2) terapkan nilai daya rata-rata tiap sel (dari SAIF/VCD atau aktivitas default); (3) pecahkan matriks konduktansi; (4) periksa peta panas drop tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada chip $V_{DD} = 0{,}8\ \text{V}$, batas static drop 2% adalah $16\ \text{mV}$. Bila suatu area tengah jauh dari bump menunjukkan drop $28\ \text{mV}$ ($18\ \text{mV}$ di VDD dan $10\ \text{mV}$ di VSS), kerapatan stripe vertikal/horizontal perlu diperkuat. Latihan: Jika resistansi efektif jalur ke blok $0{,}25\ \Omega$ dan arus rata-rata $120\ \text{mA}$, berapa IR-drop statisnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis induktansi paket PCB secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kecukupan rancangan PDN dari Bab 5 sebelum tapeout. (Sumber: Kahng et al. 2022, Bab 7.4; dokumentasi Ansys RedHawk / Voltus.)</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil static IR-drop aman sebagai bukti mutlak bebas masalah daya tanpa mengecek dynamic IR-drop.</p>
  </details>
  <details>
  <summary><h3>B. Analisis IR-Drop Dinamis (Vector-Based vs Vectorless) dan Efek L di/dt</h3></summary>
  <p><strong>Catatan:</strong> Menangkap lonjakan penurunan tegangan sesaat saat banyak flip-flop dan gerbang beralih serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan skenario vector-based (VCD) terhadap skenario vectorless (worst-case switching) dan peran decap.</p>
  <h4>Poin bahasan</h4><p>Dynamic IR-drop, peak switching current, $L \frac{di}{dt}$ noise, decoupling capacitor (decap), dan time-step simulation.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan tegangan dinamis mencakup komponen resistif dan induktif: $V_{\text{drop}}(t) = I(t) R + L \frac{dI}{dt}$. Target budget dinamis lazimnya $\le 5\%$–$10\%\ V_{DD}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis dinamis: (1) siapkan model paket (RLC ringkas) dan muatan kapasitansi intrinsik/decap; (2) jalankan simulasi transien memakai VCD siklus tersibuk (mode vector-based) atau pola acak puncak (vectorless); (3) periksa instance mana yang mengalami penurunan tegangan di bawah ambang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat tepi naik clock pada desain AI accelerator, 40% register beralih bersamaan dalam $50\ \text{ps}$, memicu arus puncak $8\ \text{A}$ dan droop sesaat $95\ \text{mV}$ ($11{,}8\%$ dari $0{,}8\ \text{V}$). Penambahan decap di sekitar <em>clock buffer bank</em> memangkas droop ke $52\ \text{mV}$ ($6{,}5\%$). Latihan: Kapan analisis vectorless lebih konservatif dibanding vector-based?</p>
  <h4>Batas Cakupan</h4><p>Model distribusi impedansi frekuensi-penuh tingkat papan PCB berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi sisip decap Bab 6 dengan signoff voltase dinamis. (Sumber: dokumentasi Ansys RedHawk-SC / Cadence Voltus.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan analisis dinamis tanpa mencantumkan sel decap dan kapasitansi parasitik intrinsik sel diam (<em>intrinsic decap</em>).</p>
  </details>
  <details>
  <summary><h3>C. Dampak Penurunan Tegangan (IR-Drop) terhadap Timing dan Voltage-Aware STA</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi perlambatan sel standar dan pohon clock akibat suplai tegangan lokal yang merosot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan profil drop tegangan instance ke dalam analisis timing (IR-aware / DVFS-aware STA).</p>
  <h4>Poin bahasan</h4><p>Voltage sensitivity, clock path skew due to IR-drop, library derating, dan dynamic voltage droop.</p>
  <h4>Definisi &amp; notasi</h4><p>Di sekitar tegangan kerja rendah, setiap penurunan $10\%$ $V_{DD}$ dapat memperlambat tunda gerbang sebesar $\sim 15\%$–$25\%$ (dan bisa lebih ekstrem mendekati <em>near-threshold</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur IR-aware STA: (1) ekspor peta tegangan efektif tiap instance dari alat IR-drop; (2) muat berkas tersebut ke alat STA (PrimeTime/Tempus) bersama pustaka karakterisasi lintas tegangan; (3) periksa pergeseran setup slack dan clock skew.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu jalur kritis 12 tahap gerbang, 6 sel berada di area droop $70\ \text{mV}$ pada $V_{DD} = 0{,}8\ \text{V}$, mengakibatkan tambahan tunda $42\ \text{ps}$ yang menggerus setup slack positif $+30\ \text{ps}$ menjadi $-12\ \text{ps}$. Latihan: Mengapa IR-drop asimetris antara <em>launch clock</em> dan <em>capture clock</em> berbahaya bagi setup maupun hold?</p>
  <h4>Batas Cakupan</h4><p>Algoritma interpolasi kurva CCS multi-tegangan dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proses timing closure sadar-fisik di Bab 17. (Sumber: Kahng et al. 2022, Bab 7.4.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan ideal nominal tanpa margin IR-drop saat melakukan penutupan timing akhir.</p>
  </details>
  <details>
  <summary><h3>D. Fisika Elektromigrasi (EM) dan Persamaan Black</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perpindahan atom logam akibat tumbukan elektron arus tinggi dan dampaknya terhadap void/hillock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Mean Time To Failure (MTTF) jalur logam dan via memakai Persamaan Black serta batas arus DC/AC.</p>
  <h4>Poin bahasan</h4><p>Electromigration (EM), electron wind, void (open), hillock (short), densitas arus ($J$), dan energi aktivasi ($E_a$).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Black (1969): $\text{MTTF} = \frac{A}{J^n} \exp\left(\frac{E_a}{k_B T}\right)$, dengan $n \approx 1\text{--}2$ dan $k_B$ konstanta Boltzmann. Aturan EM memeriksa tiga metrik: arus rata-rata (DC/avg), RMS (pemanasan Joule), dan peak (AC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi EM: (1) tetapkan suhu operasi maksimum (misal $105^\circ\text{C}$) dan target umur chip (misal 10 tahun); (2) periksa arus per lebar logam ($I_{\text{avg}}/w$) dan arus per via terhadap batas foundry; (3) tandai semua segmen daya dan sinyal beraktivitas tinggi yang melanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batas foundry untuk kawat M2 pada $105^\circ\text{C}$ adalah $J_{\max} = 1{,}5\ \text{mA}/\mu\text{m}$ dan satu follow-pin rail selebar $0{,}2\ \mu\text{m}$ mengalirkan $0{,}45\ \text{mA}$, densitas arusnya $2{,}25\ \text{mA}/\mu\text{m}$ (melanggar 150%). Latihan: Jika suhu kerja naik sehingga faktor eksponensial berkurang separuh, apa yang terjadi pada umur MTTF?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fisika difusi batas butir material tembaga/kobalt secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Menentukan ketahanan fisik hasil routing sinyal/clock (Bab 13) dan PDN (Bab 5). (Sumber: Black 1969; Kahng et al. 2022, Bab 7.5.)</p>
  <h4>Kesalahan umum</h4><p>Memeriksa batas EM pada jaringan daya saja dan melupakan EM sinyal (<em>signal EM</em>) pada driver buffer clock besar.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Perbaikan IR-Drop dan Pelanggaran Elektromigrasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perbaikan terarah pada tata letak logam, via, dan penempatan decap untuk menuntaskan signoff daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik perbaikan berbeda untuk static drop, dynamic droop, power EM, dan signal EM.</p>
  <h4>Poin bahasan</h4><p>Stripe widening, via array doubling, decap insertion, clock buffer spreading, dan metal layer upsizing.</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah jumlah via dari $N$ menjadi $2N$ pada persimpangan strap membagi arus per via menjadi separuh ($I/2$) sekaligus memangkas drop resistif lokal $R_v / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist perbaikan: (1) <em>static IR-drop</em>: perlebar stripe, tambah pitch mesh, atau tambah power bump; (2) <em>dynamic IR-drop</em>: tambah decap dekat kluster aktif atau sebar posisi flop/buffer (<em>spread</em>); (3) <em>power/signal EM</em>: naikkan lebar kawat, tambah multi-cut via, atau ganti ke lapisan logam atas yang lebih tebal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelanggaran signal EM pada keluaran driver <code>CLKBUF_X16</code> yang menyuplai beban besar diatasi dengan mempromosikan net keluaran ke lapisan M5 yang lebih tebal dan mengganti via tunggal di pin keluaran menjadi array via $2 \times 2$. Latihan: Kapan <em>cell spreading</em> lebih efektif dibanding menambah decap?</p>
  <h4>Batas Cakupan</h4><p>Solusi permanen di luar chip (memperbesar kapasitor PCB) tidak menggantikan aturan EM on-chip.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan prasyarat keandalan daya sebelum ECO final dan tapeout (Bab 17 &amp; 21). (Sumber: Kahng et al. 2022, Bab 7.4–7.5.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan ribuan sel decap tanpa mengecek lonjakan arus bocor (<em>leakage power</em>) yang dihasilkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Physical-Aware Timing Closure dan Alur Engineering Change Order (ECO)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik penutupan timing tahap akhir yang sadar terhadap tata letak fisik serta mekanisme perbaikan bedah mikro (ECO) tanpa merombak ulang seluruh chip.</p>
  <details>
  <summary><h3>A. Pengenalan Alur Timing ECO vs Logika ECO Pasca-Rute</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perbaikan timing/SI/DRC bertahap dari perubahan fungsional RTL/netlist di menit akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah perubahan masih layak dilakukan melalui ECO lokal atau memaksa pengulangan sintesis/placement.</p>
  <h4>Poin bahasan</h4><p>Functional ECO, Timing ECO, incremental placement, incremental routing, dan spare cell.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis industri: jika jumlah sel yang dimodifikasi $&lt; 0{,}5\%$–$2\%$ dari total instance atau pelanggaran terlokalisasi, ECO lokal lebih cepat dan lebih aman bagi hasil signoff yang sudah lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur standar ECO: (1) bekukan referensi golden signoff; (2) hasilkan skrip perubahan bersih (Verilog/Tcl); (3) terapkan pada database fisik dengan mengunci poligon tak terkait (<em>freeze</em>); (4) jalankan legalisasi dan routing inkremental.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahap akhir proyek, ditemukan 18 pelanggaran setup ringan ($-10$ hingga $-45\ \text{ps}$) dan 1 bug logika satu gerbang. Pelanggaran timing ditutup lewat <em>size-up</em> dan <em>VT swap</em>; bug logika ditutup memakai <em>spare cell</em> yang tersedia tanpa menggeser makro. Latihan: Apa tanda bahwa pelanggaran timing terlalu parah untuk ditangani lewat ECO?</p>
  <h4>Batas Cakupan</h4><p>Algoritma pencocokan kesetaraan logika formal (LEC/Formality) dibahas sebagai verifikasi pendamping.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keluaran STA signoff (Buku 06), ekstraksi RC (Bab 14), dan SI (Bab 15). (Sumber: Kahng et al. 2022, Bab 8.4.)</p>
  <h4>Kesalahan umum</h4><p>Mengulang <em>place_and_route</em> penuh dari awal untuk memperbaiki satu pelanggaran hold kecil $-8\ \text{ps}$.</p>
  </details>
  <details>
  <summary><h3>B. Perbaikan Setup Pasca-Rute: VT Swap, Cell Sizing, dan Restructuring Ringan</h3></summary>
  <p><strong>Catatan:</strong> Menutup pelanggaran setup dengan gangguan fisik sekecil mungkin terhadap kawat yang sudah bersih DRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan teknik perbaikan berdasarkan rasio pengurangan delay per perubahan layout (footprint-compatible vs non-compatible).</p>
  <h4>Poin bahasan</h4><p>VT swapping (HVT ke SVT/LVT/ULVT), footprint-compatible upsizing, pin swapping, dan logic cloning.</p>
  <h4>Definisi &amp; notasi</h4><p>VT swap antara sel berdimensi identik mengubah posisi nol koordinat (<code>0 um</code> displacement), nol tambahan rute, dan nol risiko kongesti baru — namun menaikkan arus bocor statis (<em>leakage</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas setup ECO: (1) VT swap pada jalur kritis (HVT -&gt; SVT -&gt; LVT); (2) <em>pin swap</em> pada gerbang komutatif agar sinyal lambat masuk ke pin tercepat; (3) <em>upsizing</em> ukuran sel se-footprint; (4) <em>buffering</em> atau <em>cloning</em> jika jarak kawat panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu jalur kritis memiliki setup slack $-38\ \text{ps}$. Mengganti 4 sel <code>HVT</code> menjadi <code>LVT</code> (footprint identik) memangkas delay sebesar $55\ \text{ps}$, menghasilkan slack $+17\ \text{ps}$ dengan nol perubahan routing. Latihan: Mengapa kita harus memantau anggaran total daya bocor saat melakukan VT swap massal?</p>
  <h4>Batas Cakupan</h4><p>Restrukturisasi boolean kompleks diserahkan kembali ke sintesis (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menjamin perbaikan tidak memicu pelanggaran hold baru atau EM (Bab 16). (Sumber: Kahng et al. 2022, Bab 8.2–8.4.)</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan ukuran sel ke drive terbesar (<code>X16</code>) yang melebihi ruang kosong sekitar dan memicu perpindahan sel berantai.</p>
  </details>
  <details>
  <summary><h3>C. Perbaikan Hold Pasca-Rute dan Optimasi Multi-Corner (MTTV/Max Cap/Min Period)</h3></summary>
  <p><strong>Catatan:</strong> Menyisipkan penundaan aman pada jalur cepat tanpa merusak jalur setup yang lewat di sel yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan penempatan delay buffer serta memperbaiki pelanggaran transisi maksimum (max_tran) dan kapasitansi (max_cap).</p>
  <h4>Poin bahasan</h4><p>Hold buffer, delay cell, shared path setup-hold conflict, max transition, dan max capacitance.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffer hold hanya boleh disisipkan bila <em>setup slack</em> pada seluruh jalur yang melintasi net tersebut masih lebih besar dari tambahan tunda buffer ($S_{\text{setup}} &gt; d_{\text{hold\_buf}} + m$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hold ECO: (1) saring semua pelanggaran hold di seluruh sudut <em>best/worst</em>; (2) pilih posisi sisip buffer sedekat mungkin ke pin <em>capture D</em> (agar tak mengganggu percabangan ke jalur lain); (3) periksa <em>max_tran</em> dan <em>max_cap</em>; (4) verifikasi ulang STA multi-corner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur dari <code>FF1</code> ke <code>FF2</code> memiliki hold slack $-45\ \text{ps}$ pada sudut <em>fast</em> tetapi setup slack hanya $+20\ \text{ps}$ pada sudut <em>slow</em>. Menyisipkan buffer tunda $50\ \text{ps}$ langsung merusak setup menjadi $-30\ \text{ps}$; solusi yang tepat adalah mencari segmen khusus dekat <code>FF2</code> atau memanfaatkan <em>useful skew</em> kecil pada clock. Latihan: Jelaskan perbedaan <em>delay cell</em> khusus vs dua inverter seri untuk perbaikan hold.</p>
  <h4>Batas Cakupan</h4><p>Analisis OCV/POCV pada margin hold merujuk ke Buku 06.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan konfigurasi <em>useful skew</em> CTS (Bab 10). (Sumber: Kahng et al. 2022, Bab 8.4.)</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki pelanggaran hold memakai buffer ukuran besar di tengah-tengah percabangan net ber-fanout tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi ECO Sadar-Fisik: Mencegah Dislokasi dan Pelanggaran DRC</h3></summary>
  <p><strong>Catatan:</strong> Memastikan skrip ECO dari alat STA (seperti PrimeTime/Tempus) benar-benar memiliki ruang legal di layout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan informasi ruang kosong fisik (<em>whitespace/DEF/physical DB</em>) saat menghasilkan perintah ECO.</p>
  <h4>Poin bahasan</h4><p>Physical-aware ECO (DMSA/PBA), placement blockage check, legalization window, dan incremental route.</p>
  <h4>Definisi &amp; notasi</h4><p>Alat ECO sadar-fisik membaca kepadatan dan koordinat aktual DEF sehingga hanya menyisipkan buffer atau upsize di lokasi dengan ruang kosong memadai tanpa mengganggu makro atau <em>clock spine</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi ECO sadar-fisik: (1) kirim berkas DEF/LEF terbaru ke sesi STA ECO; (2) aktifkan <em>physical-aware mode</em>; (3) periksa bahwa displacement tiap sel hasil legalisasi tetap kecil (lazim $&lt; 5\ \mu\text{m}$); (4) jalankan routing inkremental dan cek ulang DRC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa informasi fisik, alat STA menyarankan 50 buffer hold di celah sempit antar dua SRAM yang sudah 98% penuh. Dalam mode sadar-fisik, buffer diarahkan ke celah terbuka $4\ \mu\text{m}$ di sebelahnya tanpa memicu overflow routing. Latihan: Mengapa disarankan mengunci (<em>fix</em>) sel clock dan makro sebelum menjalankan legalisasi ECO?</p>
  <h4>Batas Cakupan</h4><p>Signoff DRC penuh dilakukan kembali pasca-ECO di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyatukan data dari Bab 13–15 agar iterasi konvergen dalam 1–2 putaran. (Sumber: dokumentasi Synopsys PrimeTime ECO / Cadence Tempus ECO.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan siklus ECO buta berulang kali hingga ukuran displacement merusak seluruh hasil ekstraksi RC sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Keluar (Exit Criteria) dan Pembekuan Netlist Menuju Signoff Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang kuantitatif kapan tahap implementasi fisik dianggap tuntas untuk masuk signoff final.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist konvergensi mencakup WNS/TNS/FEP, max_tran/cap, SI, daya/IR/EM, dan kebersihan DRC awal.</p>
  <h4>Poin bahasan</h4><p>WNS (Worst Negative Slack), TNS (Total Negative Slack), FEP (Failing Endpoints), dan freeze point.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keluar standar sebelum tapeout: <code>WNS &gt;= 0.000 ns</code>, <code>TNS = 0</code>, <code>FEP = 0</code> pada semua skenario fungsional &amp; tes (setup/hold), nol pelanggaran max_tran/cap/SI kritis, dan nol error DRC/LVS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembekuan: (1) hasilkan laporan ringkasan terverifikasi dari seluruh corner; (2) catat pengecualian (<em>waiver</em>) resmi jika ada yang disetujui arsitek; (3) kunci netlist Verilog, DEF, SDC, dan SPEF dengan <em>tag/checksum</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum berpindah ke tim verifikasi akhir, dashboard signoff menampilkan: Setup WNS <code>+4 ps</code>, Hold WNS <code>+12 ps</code>, Max Tran <code>0</code>, SI Glitch <code>0</code>, Static IR <code>1.9%</code>, Dynamic IR <code>5.8%</code>. Seluruh berkas diberi cap waktu dan checksum. Latihan: Mengapa <code>waiver</code> untuk pelanggaran timing <em>hold</em> jauh lebih berbahaya daripada <em>setup</em>?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi fisik formal DRC/LVS dan pengemasan GDSII tuntas di Bab 18–21.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang resmi dari implementasi (Bab 12–17) ke verifikasi signoff (Bab 18–21). (Sumber: Ajayi et al. 2019; standar tapeout industri.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan 1–2 pelanggaran hold kecil dengan asumsi 'nanti diuji dengan menurunkan frekuensi clock' (hold tidak bergantung pada frekuensi clock).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Design Rule Checking (DRC), Electrical Rule Checking (ERC), dan Antenna Signoff</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan verifikasi aturan geometris dan kelistrikan independen pasca-routing memakai alat signoff foundry (rule deck resmi) untuk menjamin chip dapat dicetak dengan aman.</p>
  <details>
  <summary><h3>A. Arsitektur Rule Deck Foundry dan Alat Verifikasi Signoff</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana rule deck resmi (SVRF/PVS/ICV) diterjemahkan menjadi operasi boolean poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengecekan DRC internal router dari DRC signoff penuh yang dijalankan langsung pada GDSII.</p>
  <h4>Poin bahasan</h4><p>DRC signoff, Calibre/ICV/PVS, rule deck (SVRF), derived layers, dan signoff golden run.</p>
  <h4>Definisi &amp; notasi</h4><p>Rule deck foundry mengandung ribuan aturan yang diekspresikan lewat operasi spasial lapisan seperti <code>INT</code> (lebar internal), <code>EXT</code> (spasi eksternal), <code>ENC</code> (enclosure), dan <code>AREA</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksekusi signoff: (1) pastikan berkas GDSII berisi sel standar, makro, I/O, dan fill lengkap; (2) muat rule deck versi resmi PDK terbaru; (3) jalankan DRC pada seluruh die (<em>flat</em> atau <em>hierarchical</em>); (4) buka database hasil (RDB) pada layout viewer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Router internal dapat menyatakan <code>0 DRC</code>, tetapi saat diuji oleh rule deck foundry pada GDSII penuh ditemukan 14 pelanggaran <code>M2.EN.1</code> (kurang <em>enclosure</em> logam di sekitar via) akibat perbedaan abstraksi LEF vs GDSII makro. Latihan: Mengapa aturan DRC signoff tidak boleh dilewati meski router melaporkan bersih?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup cara menulis aturan rule deck SVRF dari nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas geometris pertama pasca-ECO (Bab 17) sebelum metal fill final (Bab 20) dan LVS (Bab 19). (Sumber: dokumentasi Siemens Calibre DRC / Synopsys IC Validator.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan rule deck versi lama yang berbeda dengan revisi PDK aktif yang dipakai foundry.</p>
  </details>
  <details>
  <summary><h3>B. Kategori Aturan DRC Utama: Width, Spacing, Enclosure, Density, dan Patterning</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis pelanggaran DRC yang paling sering ditemui pada chip digital ASIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan akar penyebab dan perbaikan khas untuk tiap kategori pelanggaran geometris.</p>
  <h4>Poin bahasan</h4><p>Min width, min spacing, EOL spacing, enclosure, notch, minimum/maximum metal density, dan multi-patterning coloring.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan enclosure memastikan logam membungkus kotak via minimal $e_{\min}$ di keempat sisi agar ketidaklurusan topeng (<em>overlay error</em>) tidak menyebabkan via mendarat di luar logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan klasifikasi cepat: (1) <em>width/spacing</em>: geser atau lebarkan poligon; (2) <em>enclosure</em>: perluas tutup pad via; (3) <em>notch</em>: isi celah sempit antar dua segmen logam se-net; (4) <em>density</em>: atur metal fill atau slot (Bab 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kawat M4 paralel memiliki jarak $0{,}09\ \mu\text{m}$ untuk panjang sejajar $2\ \mu\text{m}$, padahal aturan PRL mensyaratkan spasi $0{,}12\ \mu\text{m}$ bila panjang sejajar $&gt; 1\ \mu\text{m}$. Perbaikan dilakukan dengan menggeser satu kawat satu track atau memperpendek segmen sejajar. Latihan: Bedakan pelanggaran <em>notch</em> (se-net) dengan pelanggaran <em>spacing</em> (beda-net).</p>
  <h4>Batas Cakupan</h4><p>Aturan fotolitografi EUV stochastic kompleks berada di ranah riset proses foundry.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan tindakan perbaikan menuju <em>chip finishing</em> (Bab 20). (Sumber: Weste &amp; Harris 2011, Bab 1; Kahng et al. 2022, Bab 9.1.)</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki pelanggaran <em>enclosure</em> pada satu lapisan dengan menebalkan kawat sehingga justru memicu <em>spacing</em> ke tetangga.</p>
  </details>
  <details>
  <summary><h3>C. Electrical Rule Checking (ERC): Well Connection, Floating Gate, dan Latch-up Spacing</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi aturan keselamatan kelistrikan pasif pada layout sebelum chip difabrikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri pelanggaran umum ERC: floating gate/bulk, jarak tap-cell (latch-up), missing well, dan short power-ground.</p>
  <h4>Poin bahasan</h4><p>ERC, latch-up rule, tap-to-transistor max distance, floating well/substrate, dan power-domain boundary.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak maksimum dari setiap transistor ke sumur/substrat tap ($d_{\text{tap}}$) dibatasi ketat (misal $\le 20\text{--}30\ \mu\text{m}$) guna menekan resistansi substrat $R_{\text{sub}}$ agar arus parasitik p-n-p-n tidak memicu <em>latch-up</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ERC: (1) periksa seluruh pin gerbang memiliki driver sah atau diikat ke sel <em>tie-high/tie-low</em>; (2) cek kontinuitas sambungan N-well ke VDD dan P-well ke VSS; (3) periksa batas jarak maksimum tap-cell di seluruh baris sel standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah baris sel standar terpotong oleh makro SRAM sehingga bagian ujungnya berada $38\ \mu\text{m}$ dari tap-cell terdekat (melanggar batas $30\ \mu\text{m}$). Solusinya menyisipkan satu kolom tap-cell tambahan di sebelah tepi halo makro. Latihan: Apa bahaya jika input gerbang CMOS dibiarkan <em>floating</em> tanpa tie-cell?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis proteksi ESD tingkat padframe yang dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memastikan syarat kelistrikan dasar bagi keberhasilan LVS (Bab 19). (Sumber: Weste &amp; Harris 2011, Bab 4; panduan ERC PDK.)</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin input yang tidak terpakai langsung ke rel VDD/VSS tanpa sel tie-cell sehingga rentan terhadap lonjakan ESD/noise.</p>
  </details>
  <details>
  <summary><h3>D. Antenna Signoff Lintas-Lapisan dan Penanganan Pelanggaran Makro/IP</h3></summary>
  <p><strong>Catatan:</strong> Melakukan verifikasi ulang efek antena pada seluruh hierarki GDSII termasuk batas blok dan IP pihak ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pelanggaran antena yang sah dari pelanggaran yang dapat diberi <em>waiver</em> karena proteksi internal IP.</p>
  <h4>Poin bahasan</h4><p>Full-chip antenna check, cumulative ratio (CAR), IP internal diode, dan antenna waiver.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan kumulatif menjumlahkan rasio seluruh logam dan via dari M1 hingga lapisan ke-$k$: $CAR_k = \sum_{i=1}^{k} (PAR_{M_i} + PAR_{V_{i-1}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur signoff antena: (1) jalankan modul antenna rule deck pada GDSII final; (2) periksa pelanggaran di batas blok/makro; (3) perbaiki dengan jumper logam atau antenna diode; (4) dokumentasikan <em>waiver</em> tertulis jika vendor IP menjamin adanya diode tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koneksi top-level menuju pin input makro PLL memicu laporan CAR tinggi. Pemeriksaan berkas CDL/dokumentasi makro mengonfirmasi adanya <em>clamping diode</em> internal berkapasitas besar di pin tersebut sehingga pelanggaran disetujui sebagai waiver. Latihan: Mengapa perbaikan antena sebaiknya diselesaikan sebelum <em>metal fill</em> final?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar kerusakan plasma dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan salah satu syarat mutlak penerimaan tapeout foundry (Bab 21). (Sumber: panduan signoff PDK foundry.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelanggaran antena pada lapisan atas (M5–M7) saat kawat top-level menyambung antar beberapa partisi.</p>
  </details>
  <details>
  <summary><h3>E. Alur Debugging DRC/ERC, Hierarki Error, dan Prosedur Waiver Resmi</h3></summary>
  <p><strong>Catatan:</strong> Menangani ribuan pesan error DRC secara sistematis tanpa kehilangan jejak akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan error berulang di dalam sel/makro (<em>systematic error</em>) dan menyusun dokumentasi waiver yang dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Systematic vs random error, error clustering, RDB viewer, dan foundry waiver request.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Pareto pada DRC: 1 kesalahan tata letak di dalam sel <em>fill</em> atau <em>tap</em> yang diinstansiasi 50.000 kali akan menghasilkan 50.000 error yang hilang seketika setelah 1 perbaikan sel master.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja debug: (1) urutkan aturan berdasarkan jumlah error tertinggi; (2) kelompokkan error per tipe sel/blok; (3) perbaiki akar penyebab di tingkat master atau skrip layout; (4) hanya ajukan <em>waiver</em> ke foundry untuk kasus non-fungsional/kosmetik yang terjustifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan DRC menampilkan 82.400 pelanggaran. Inspeksi RDB mengungkap 82.000 di antaranya berasal dari 1 jenis <em>metal fill tile</em> yang terlalu dekat ke tepi blok; 400 sisanya adalah <em>enclosure</em> kecil pada 5 blok. Perbaikan selesai dalam satu putaran. Latihan: Sebutkan 3 komponen wajib dalam dokumen permintaan <em>waiver</em> ke foundry.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan penerimaan waiver bervariasi antar foundry dan node teknologi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan berkas layout bersih menuju LVS (Bab 19). (Sumber: praktik standar verifikasi fisik ASIC.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengedit ribuan poligon satu per satu di GDSII viewer tanpa memperbaiki skrip pembangkit asalnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Layout Versus Schematic (LVS) dan Verifikasi Kesetaraan Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembuktian matematis bahwa rangkaian listrik yang diekstraksi dari tata letak fisik GDSII benar-benar identik dengan netlist skematik/Verilog sumber.</p>
  <details>
  <summary><h3>A. Konsep LVS, Ekstraksi Netlist Layout, dan Konversi Verilog ke CDL/SPICE</h3></summary>
  <p><strong>Catatan:</strong> Memahami alur kerja LVS mulai dari pembentukan perangkat dari poligon hingga perbandingan isomorfisme graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun netlist sumber CDL/SPICE yang konsisten dengan sel standar, makro, dan sambungan daya/ground.</p>
  <h4>Poin bahasan</h4><p>LVS (Layout Versus Schematic), CDL (Circuit Description Language), device extraction, dan graph isomorphism.</p>
  <h4>Definisi &amp; notasi</h4><p>Alat LVS merekonstruksi transistor dari perpotongan poligon (misal <code>POLY</code> $\cap$ <code>DIFF</code> = MOSFET) lalu membentuk graf bipartit <em>(devices, nets)</em> untuk dibandingkan secara isomorfis terhadap graf skematik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan LVS: (1) konversi netlist Verilog pasca-ECO ke CDL/SPICE memakai <code>v2lvs</code>; (2) pastikan semua <em>pin power/ground</em> (<code>VDD</code>, <code>VSS</code>) terhubung eksplisit pada skematik; (3) pastikan sel kosong (filler/decap) dikecualikan atau dipadankan aturan LVS; (4) jalankan komparasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skrip <code>v2lvs</code> lupa menyertakan sel <em>tie-high</em> pada file CDL referensi, mengakibatkan LVS melaporkan ratusan <em>missing instance</em> palsu walau GDSII benar. Penambahan berkas CDL pustaka sel standar menuntaskan selisih tersebut. Latihan: Mengapa netlist Verilog biasa tanpa koneksi eksplisit VDD/VSS harus diperluas sebelum LVS?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup LVS transistor analog kompleks (seperti matching resistor/kapasitor MIM).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi DRC/ERC (Bab 18) sebelum pengemasan tapeout (Bab 21). (Sumber: dokumentasi Siemens Calibre LVS / Synopsys IC Validator LVS.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan LVS menggunakan netlist sintesis awal (pra-CTS) alih-alih netlist pasca-ECO yang sudah menyertakan buffer baru.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Kesalahan LVS: Short, Open, Missing/Extra Instance, dan Property Mismatch</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis arti setiap kelas pelanggaran pada laporan LVS secara cepat dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri penyebab fisik dari short antar net, open net, sel hilang/ekstra, serta perbedaan dimensi $W/L$.</p>
  <h4>Poin bahasan</h4><p>Short circuit, open circuit, discrepancy report, property mismatch, dan floating net.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu <em>short</em> di antara dua net utama (misal <code>VDD</code> dan <code>VSS</code>) dapat memicu ribuan laporan <em>mismatch</em> turunan di seluruh chip; memperbaiki satu titik <em>short</em> tersebut sering menghapus 99% pesan error.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan debug LVS: (1) selalu selesaikan *<em>short</em><em> terlebih dahulu (terutama power/ground short); (2) lanjutkan ke </em><em>open</em><em> net; (3) periksa </em><em>missing/extra instance</em><em> (sel fisik/spare); (4) verifikasi </em><em>property mismatch</em>* ($W/L$, jumlah finger).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan LVS menunjukkan 4.200 net salah dan 1 <em>short</em> antara <code>VDD</code> dan <code>clk_en</code>. Menelusuri <em>short highlighter</em> menemukan satu via M2 salah sambung dekat makro SRAM; setelah dihapus, LVS langsung bersih (*<em>CORRECT</em><em>). Latihan: Jelaskan mengapa </em>open<em> pada rel daya dalam satu baris bisa terlihat sebagai ratusan </em>missing connection*.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis formal boolean RTL-ke-Gate (LEC).</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi konektivitas aktual untuk ekstraksi parasitik (Bab 14). (Sumber: panduan teknis Calibre LVS.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengurai ratusan laporan <em>instance mismatch</em> ketika pesan <em>short</em> di bagian atas laporan masih belum dibersihkan.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi Rangkaian LVS dan Manajemen Sel Fisik (Black-Box, Filler, Decap)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur perlakuan sel non-logika dan makro IP pihak ketiga agar proses komparasi LVS efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fitur reduksi seri/paralel serta <em>black-box</em> (HCELL) dengan bijak.</p>
  <h4>Poin bahasan</h4><p>Series/parallel reduction, LVS black-box, HCELL matching, phantom view, dan ignored physical cells.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua transistor paralel berlebar $W_1$ dan $W_2$ direduksi menjadi satu transistor ekuivalen $W_{\text{eq}} = W_1 + W_2$; namun <em>black-box</em> hanya membandingkan batas pin I/O tanpa memeriksa transistor internal makro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengelolaan sel: (1) buat daftar sel <em>black-box</em> resmi untuk hard macro yang sudah lolos LVS sendiri (misal SRAM, PLL); (2) abaikan sel <em>metal fill</em> dummy yang mengambang; (3) pastikan sel <em>decap</em> atau <em>tap</em> memiliki definisi konsisten di layout dan CDL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menjalankan LVS top-level SoC, 12 instance SRAM dikonfigurasi sebagai <em>HCELL/black-box</em> sehingga waktu LVS turun dari 4 jam menjadi 12 menit tanpa kehilangan akurasi (karena masing-masing SRAM sudah terverifikasi LVS secara mandiri). Latihan: Apa risiko menggunakan <em>black-box</em> pada makro buatan sendiri yang belum lolos LVS?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi integritas internal makro ditangani oleh pemilik IP.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemodelan makro di Bab 3 dan verifikasi tapeout di Bab 21. (Sumber: dokumentasi EDA LVS.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>floating filler</em> yang tidak sengaja menyentuh poligon aktif sinyal di sebelahnya.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Konektivitas Lintas-Domain Daya dan Teks Label (Port Texting)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap label pin top-level dan domain daya terhubung pada lapisan logam yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis <em>texting error</em>, <em>multiple stamped nets</em>, dan sambungan domain daya multi-tegangan (UPF).</p>
  <h4>Poin bahasan</h4><p>Pin text/label, attach layer, soft-check, stamp conflict, dan isolation/level-shifter connectivity.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap domain daya terpisah (misal <code>VDD_CORE</code> dan <code>VDD_IO</code>), label teks harus ditempatkan pada lapisan teks resmi (<code>M1_TXT</code>, <code>TOP_TXT</code>, dst.) sesuai peta lapisan PDK agar tidak memicu <em>soft connection</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist port &amp; daya: (1) pastikan setiap port I/O memiliki label teks tunggal yang menempel pada poligon aktif; (2) periksa <em>soft-check</em> guna mendeteksi dua label berbeda pada satu jaring konduktif; (3) verifikasi <em>power switch</em> dan <em>level shifter</em> tersambung pada domain benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Port <code>VDD_AON</code> diberi label <code>M6_TXT</code> tetapi lupa disambung via ke ring M5 di bawahnya, sehingga alat LVS melihat net <em>floating</em> dan melaporkan <em>open</em>. Penambahan via array memulihkan konektivitas. Latihan: Mengapa label teks huruf kecil/besar (<em>case sensitivity</em>) wajib disesuaikan dengan aturan rule deck LVS?</p>
  <h4>Batas Cakupan</h4><p>Teori perancangan arsitektur UPF dibahas secara ringkas pada konteks daya Bab 5.</p>
  <h4>Keterkaitan</h4><p>Mengamankan konektivitas padframe I/O (Bab 4) hingga tapeout (Bab 21). (Sumber: panduan signoff LVS PDK.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan label teks yang salah lapisan sehingga tidak terbaca oleh ekstraktor konektivitas LVS.</p>
  </details>
  <details>
  <summary><h3>E. Debug LVS Hierarkis vs Flat serta Checklist Konfirmasi LVS Clean</h3></summary>
  <p><strong>Catatan:</strong> Memilih mode LVS sesuai tahap desain dan memastikan hasil akhir siap diserahkan ke foundry.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan kecepatan LVS hierarkis vs ketelitian penuh LVS flat saat mendekati tapeout.</p>
  <h4>Poin bahasan</h4><p>Hierarchical LVS, flat LVS, golden GDSII, LVS clean smiley, dan report archival.</p>
  <h4>Definisi &amp; notasi</h4><p>LVS hierarkis menghemat memori dan waktu saat debugging awal, sedangkan satu putaran *<em>flat LVS</em>* penuh di akhir sebelum tapeout menangkap seluruh interaksi tak terduga akibat tumpang-tindih poligon lintas blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan LVS: (1) selesaikan error per blok menggunakan mode hierarkis; (2) jalankan <em>flat LVS</em> penuh pada berkas GDSII/OASIS kandidat tapeout; (3) arsipkan log laporan bertanda bersih (<code>CORRECT</code>) bersama checksum berkas GDSII.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok ALU lolos LVS secara terpisah, tetapi saat digabung ke chip top-level ditemukan satu kawat M3 lewat batas blok dan memicu short ke pin makro tetangga. Flat LVS langsung menangkap error tersebut. Latihan: Sebutkan 4 berkas input utama yang harus dicatat checksum-nya saat LVS dinyatakan lulus.</p>
  <h4>Batas Cakupan</h4><p>Integrasi berkas GDSII final ke checklist tapeout dibahas di Bab 21.</p>
  <h4>Keterkaitan</h4><p>Bersama DRC (Bab 18), membentuk dua pilar verifikasi fisik wajib menuju tapeout. (Sumber: standar industri ASIC tapeout.)</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi layout setelah lulus LVS untuk perbaikan kosmetik kecil tanpa menjalankan ulang LVS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Design for Manufacturability (DFM), Metal Fill, CMP, dan Chip Finishing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyempurnaan akhir tata letak agar mudah diproduksi dengan yield tinggi, termasuk penyeimbangan kepadatan logam untuk pemolesan CMP, metal slotting, seal ring, dan identifikasi die.</p>
  <details>
  <summary><h3>A. Pengantar Yield Manufaktur, Cacat Acak vs Sistematis, dan Prinsip DFM</h3></summary>
  <p><strong>Catatan:</strong> Memahami faktor penentu persentase chip berfungsi per wafer (yield) serta peran optimasi tata letak fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi yield memakai model Poisson dan Negative Binomial.</p>
  <h4>Poin bahasan</h4><p>Parametric yield, catastrophic yield, defect density ($D_0$), die area ($A$), dan critical area.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Poisson sederhana: $Y = e^{-D_0 A}$; model Negative Binomial (lebih realistis dengan parameter kluster $\alpha$): $Y = \left(1 + \frac{D_0 A}{\alpha}\right)^{-\alpha}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip DFM praktis di physical design: (1) perlebar spasi bila tersedia (<em>wire spreading</em>); (2) gandakan via (<em>redundant via</em>); (3) seragamkan kepadatan logam (<em>CMP dummy fill</em>); (4) hindari pola rawan lithografi (<em>litho hotspots</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah chip berukuran $A = 1{,}0\ \text{cm}^2$ memiliki densitas cacat $D_0 = 0{,}20\text{ cacat/cm}^2$. Berdasarkan model Poisson, $Y = e^{-0{,}20} \approx 81{,}9\%$. Jika area membengkak dua kali lipat menjadi $2{,}0\ \text{cm}^2$, yield merosot menjadi $67{,}0\%$. Latihan: Jelaskan perbedaan dampak pengurangan critical area kawat terhadap cacat acak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model statistik uji wafer di lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan manfaat multi-cut via (Bab 13) dengan persiapan finishing (Subbab B–E). (Sumber: Kahng et al. 2022, Bab 9.1–9.2; Weste &amp; Harris 2011.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh kabel berdekatan pada spasi minimum meski tersedia banyak track kosong di sebelahnya.</p>
  </details>
  <details>
  <summary><h3>B. Penyeimbangan Kepadatan Logam (Metal Fill) dan Efek Chemical Mechanical Polishing (CMP)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kerataan permukaan wafer selama proses CMP dengan menjaga densitas logam dalam jendela kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur penyisipan <em>dummy metal fill</em> (floating vs grounded) dan menghitung dampak kapasitansinya terhadap timing.</p>
  <h4>Poin bahasan</h4><p>CMP dishing, erosion, density window (misal $20\%\text{--}75\%$), floating fill, grounded fill, dan fill keepout.</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas logam di setiap jendela pergeseran ($W \times W$, misal $50\ \mu\text{m} \times 50\ \mu\text{m}$) harus memenuhi $d_{\min} \le \frac{A_{\text{metal}}}{W^2} \le d_{\max}$ untuk menghindari penipisan (<em>dishing</em>) atau pengikisan oksida (<em>erosion</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah metal fill: (1) definisikan area larangan (<em>keepout</em>) dekat sinyal sensitif/induktor/clock; (2) jalankan pembangkit fill berbasis skrip foundry; (3) periksa ulang DRC densitas dan pastikan <em>fill</em> tidak memicu DRC spacing baru; (4) lakukan ekstraksi RC + STA ulang jika memakai fill bermuatan atau dekat clock.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sudut die yang kosong hanya memiliki kepadatan M4 sebesar $9\%$ (di bawah batas $d_{\min} = 20\%$). Penyisipan pola kotak <em>dummy fill</em> teratur menaikkan densitas ke $38\%$. Latihan: Mengapa <em>floating fill</em> yang diputus kecil-kecil lebih kecil pengaruh kopling kapasitansinya dibanding kepingan fill lebar tunggal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kimia slurry pemolesan mekanis di dalam pabrik.</p>
  <h4>Keterkaitan</h4><p>Harus dieksekusi sebelum ekstraksi parasitik/STA final (signoff) agar perubahan $C_c$ terpantau. (Sumber: Kahng et al. 2022, Bab 9.3.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan metal fill <em>setelah</em> timing signoff dan LVS selesai tanpa menguji dampak pertambahan kapasitansi pada jalur clock.</p>
  </details>
  <details>
  <summary><h3>C. Metal Slotting untuk Bus Daya Lebar dan Pencegahan Stres Termal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah keretakan atau pengelupasan logam lebar akibat perbedaan ekspansi termal dan stres mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan celah (<em>slot</em>) teratur pada rel/stripe logam yang melebihi batas lebar maksimum ($w_{\max}$).</p>
  <h4>Poin bahasan</h4><p>Metal slot, maximum metal width rule, current density redistribution, dan stress relief.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika lebar kawat daya melebihi $w_{\max}$ foundry (misal $10\ \mu\text{m}$), disisipkan lubang slot memanjang dengan rasio tetap sehingga setiap segmen logam efektif tetap di bawah $w_{\max}$, namun resistansi efektif naik sebanding luas yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur slotting: (1) identifikasi semua segmen PDN dan pad dengan lebar $&gt; w_{\max}$; (2) sisipkan slot sejajar arah aliran arus (bukan melintang!); (3) verifikasi bahwa sisa lebar jalur masih lulus aturan batas arus EM (Bab 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ring daya M8 selebar $24\ \mu\text{m}$ melanggar $w_{\max} = 12\ \mu\text{m}$. Dengan menyisipkan dua deret slot selebar $2\ \mu\text{m}$ sejajar ring, lebar efektif segmen turun ke $6{,}7\ \mu\text{m}$ dan pengurangan luas arus hanya $16{,}7\%$. Latihan: Mengapa orientasi slot yang tegak lurus terhadap arah arus jauh memperparah IR-drop dan EM?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada lapisan logam tebal dan pad I/O berdimensi besar.</p>
  <h4>Keterkaitan</h4><p>Memastikan kepatuhan aturan PDN (Bab 5) terhadap batas EM (Bab 16) dan DRC (Bab 18). (Sumber: panduan desain PDK foundry.)</p>
  <h4>Kesalahan umum</h4><p>Membuat slot di tepat bawah titik persimpangan via array sehingga memutus jalur arus vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Seal Ring (Guard Ring Tepi Die), Fiducial, dan Alignment Mark</h3></summary>
  <p><strong>Catatan:</strong> Melindungi tepi silikon dari kelembapan dan retakan mekanis saat proses pemotongan wafer (<em>dicing</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang struktur seal ring kontinu dari substrat hingga lapisan logam atas serta penanda penyelarasan.</p>
  <h4>Poin bahasan</h4><p>Chip seal ring, crack stop, moisture barrier, dicing street (scribe lane), dan alignment mark.</p>
  <h4>Definisi &amp; notasi</h4><p>Seal ring umumnya berupa dinding bertingkat selebar $5\text{--}20\ \mu\text{m}$ yang mengelilingi seluruh die di antara batas luar padframe dan garis potong (<em>scribe lane</em>) dengan kontinuitas via memanjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemasangan: (1) sisakan margin kosong dari padframe untuk seal ring; (2) tempatkan sel/struktur seal ring resmi foundry; (3) pastikan tidak ada kawat sinyal atau label melewati seal ring; (4) tambahkan logo proyek atau kode identifikasi di lapisan atas sesuai aturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah chip $3 \times 3\ \text{mm}$ menyediakan tepi seal ring selebar $15\ \mu\text{m}$ di sekeliling luar padframe agar getaran pisau gergaji (<em>dicing blade</em>) tidak menjalar ke sirkuit aktif di dalamnya. Latihan: Apa dampak jika sebuah net logika tidak sengaja melintasi tepi seal ring?</p>
  <h4>Batas Cakupan</h4><p>Pengaturan struktur uji wafer (<em>PCM/TEG</em>) di dalam scribe lane biasanya dikelola bersama foundry.</p>
  <h4>Keterkaitan</h4><p>Melengkapi struktur fisik padframe dari Bab 4 menuju ekspor GDSII (Bab 21). (Sumber: panduan perakitan &amp; foundry PDK.)</p>
  <h4>Kesalahan umum</h4><p>Merancang geometri seal ring sendiri tanpa memakai templat resmi yang tervalidasi dari foundry.</p>
  </details>
  <details>
  <summary><h3>E. Lithography-Friendly Layout (LFL), Smart Via, dan Ringkasan Chip Finishing</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh langkah finishing untuk meminimalkan pola sensitif litografi dan memaksimalkan yield.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan eksekusi chip finishing agar satu langkah tidak merusak hasil langkah lainnya.</p>
  <h4>Poin bahasan</h4><p>Optical Proximity Correction (OPC), Litho hotspot, pattern rounding, smart via, dan finishing flow.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan chip finishing yang aman: (1) DRC/LVS fungsional bersih -&gt; (2) <em>redundant via insertion</em> -&gt; (3) <em>wire spreading</em> (opsional) -&gt; (4) <em>metal slotting</em> -&gt; (5) <em>seal ring &amp; chip ID</em> -&gt; (6) <em>metal/poly/active fill</em> -&gt; (7) verifikasi akhir DRC, LVS, STA, IR/EM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist akhir finishing: (1) pastikan tidak ada sel kosong tak terisi (<em>filler/tap</em>); (2) periksa kembali semua densitas logam di lapisan bawah hingga atas; (3) bekukan GDSII akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggeser <em>wire spreading</em> sebelum <em>metal fill</em> memberi ruang lebih bersih sehingga kepadatan logam lebih merata dan menurunkan kopling kapasitif sinyal kritis hingga 8%. Latihan: Jelaskan mengapa <em>wire spreading</em> tidak boleh mengubah panjang jalur clock yang sudah seimbang.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan topeng OPC fotolitografi sendiri dilakukan di sisi foundry (<em>mask house</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah terakhir sebelum pemaketan dan penyerahan berkas tapeout di Bab 21. (Sumber: Kahng et al. 2022, Bab 9.1–9.4.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan logo logam di atas blok aktif atau area sensitif tanpa mengecek aturan densitas maupun jarak keepout.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Format Stream GDSII/OASIS, Tapeout Checklist, dan Studi Kasus RTL-to-GDSII Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas standar pertukaran berkas manufaktur GDSII dan OASIS, pemeriksaan kelengkapan berkas tapeout, serta studi kasus menyeluruh alur implementasi dari netlist hingga siap pabrik.</p>
  <details>
  <summary><h3>A. Anatomi Format GDSII: Library, Structure, Layer/Datatype, dan Resolusi Grid</h3></summary>
  <p><strong>Catatan:</strong> Memahami representasi biner hierarkis GDSII yang dipakai industri semikonduktor sebagai bahasa topeng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep manufacturing grid, layer map (<code>layer:datatype</code>), dan risiko perbedaan presisi satuan.</p>
  <h4>Poin bahasan</h4><p>GDSII stream format, database unit (DBU), manufacturing grid, <code>layer:datatype</code>, dan cell hierarchy.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi umum: <code>1 database unit (DBU) = 1 nm</code> (atau <code>0.5 nm</code> di node lanjut); setiap titik koordinat poligon harus berupa kelipatan bulat dari <em>manufacturing grid</em> (misal <code>5 nm</code> atau <code>1 nm</code>) untuk mencegah kesalahan pembulatan (<em>off-grid</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ekspor GDSII: (1) muat berkas pemetaan lapisan (<em>layer map</em>) resmi foundry; (2) gabungkan (<em>stream out/merge</em>) GDSII sel standar, makro, I/O, dan top-level; (3) cek peringatan <em>off-grid</em>, <em>unresolved cell</em>, dan duplikasi nama sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sel makro diimpor dengan unit $1\ \text{DBU} = 0{,}01\ \mu\text{m}$ ke chip bertopologi $0{,}001\ \mu\text{m}$ tanpa konversi skala tepat, mengakibatkan ukuran makro menyusut 10x. Verifikasi dimensi fisik <em>bounding box</em> di GDSII viewer langsung mengungkap anomali. Latihan: Apa beda fungsi <code>layer</code> (misal M1) dan <code>datatype</code> (misal drawing vs pin vs label)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur byte endianness biner secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi wadah berkas fisik akhir dari seluruh Bab 1–20. (Sumber: Cadence/SEMI dokumentasi GDSII; Kahng et al. 2022, Bab 1.2.)</p>
  <h4>Kesalahan umum</h4><p>Menyatukan dua berkas GDSII yang memiliki nama sel master berbeda isi (<em>cell name collision</em>) sehingga satu sel menimpa sel lain.</p>
  </details>
  <details>
  <summary><h3>B. Format OASIS (SEMI P39-0416) dan Keunggulan Kompresi pada Node Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa industri modern beralih dari GDSII ke OASIS untuk berkas chip bernilai puluhan gigabyte.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi ukuran berkas, tipe geometri baru (trapezoid/repetition), dan integritas checksum.</p>
  <h4>Poin bahasan</h4><p>OASIS (Open Artwork System Interchange Standard), SEMI P39-0416, delta encoding, repetition record, dan CRC32/checksum.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan <em>modal repetition</em>, <em>delta coordinates</em>, dan primitif <em>rectangle/trapezoid</em>, ukuran berkas OASIS umumnya $5\times$ hingga $20\times$ lebih kecil daripada GDSII untuk desain yang sama (terutama bila penuh <em>metal fill</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi &amp; validasi: (1) hasilkan berkas <code>.oas</code> langsung dari alat PnR/finishing atau konversi tervalidasi; (2) aktifkan pemeriksaan <code>XOR</code> geometris antara <code>.gds</code> dan <code>.oas</code> untuk menjamin kesetaraan bit-demi-bit bentuk poligon; (3) simpan nilai MD5/SHA256.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas GDSII penuh dengan metal fill berukuran <code>42 GB</code> memakan waktu unggah lama; dalam format OASIS, berkas yang identik secara geometris mengecil menjadi <code>3.8 GB</code> (~11x lebih ringan). Latihan: Mengapa pemeriksaan <em>GDS vs OASIS XOR</em> wajib sebelum mengirim <code>.oas</code> ke foundry?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi internal kompresi CBLOCK tingkat lanjut mengacu langsung ke standar SEMI.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelancaran transmisi data ke mask house pada Subbab D. (Sumber: SEMI P39-0416, 2016.)</p>
  <h4>Kesalahan umum</h4><p>Mengirim berkas OASIS hasil konversi tanpa mengecek kesetaraan koordinat dan label teks terhadap berkas GDSII referensi.</p>
  </details>
  <details>
  <summary><h3>C. Pembandingan Lapisan (XOR Check), Off-Grid Check, dan Integritas Merge IP</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada perubahan tak sengaja atau benturan penamaan saat menggabungkan seluruh IP ke top-level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengecekan boolean XOR antar dua revisi GDSII untuk memverifikasi ECO atau pembaruan fill.</p>
  <h4>Poin bahasan</h4><p>Layout XOR check, cell flattening collision, manufacturing grid check, dan bounding-box sanity check.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi <code>XOR(GDS_lama, GDS_baru)</code> menghasilkan poligon kosong (<em>empty</em>) hanya di area yang identik 100%; segala selisih bahkan sebesar 1 nm akan langsung disorot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi merge: (1) jalankan <em>name-collision check</em> sebelum <em>stream merge</em>; (2) jalankan <em>off-grid check</em> pada seluruh koordinat poligon; (3) bila ini adalah <em>respin/ECO</em>, jalankan <code>XOR</code> guna membuktikan hanya area ECO yang berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pembaruan metal fill pada top-level, pengecekan <code>XOR</code> antara GDSII sebelum dan sesudah fill mengonfirmasi nol perubahan pada seluruh lapisan sinyal, clock, dan transistor — perubahan hanya muncul pada layer <em>dummy fill</em>. Latihan: Apa dampak jika dua IP vendor berbeda sama-sama mengandung sel bernama <code>INV_1</code> dengan ukuran berbeda?</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mask-level di foundry menggunakan alur OPC terpisah.</p>
  <h4>Keterkaitan</h4><p>Melindungi keutuhan hasil DRC/LVS (Bab 18–19) saat pengemasan final. (Sumber: dokumentasi Calibre XOR / KLayout.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan <em>duplicate cell definition</em> saat menjalankan <em>stream merge</em>.</p>
  </details>
  <details>
  <summary><h3>D. Tapeout Checklist Komprehensif dan Serah Terima ke Foundry (MPW vs Full-Mask)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa pra-kirim lengkap agar pengajuan manufaktur tidak tertolak atau mengalami cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan persyaratan paket tapeout untuk <em>Multi-Project Wafer</em> (MPW) prototipe dibanding <em>Full-Mask</em> produksi.</p>
  <h4>Poin bahasan</h4><p>Tapeout form, checksum SHA256/MD5, DRC/LVS/Antenna/ERC clean report, wafer frame, dan signoff review.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 7 pilar tapeout: (1) *<em>Fungsional</em><em>: LEC &amp; gate-level sim lulus; (2) </em><em>Timing</em><em>: STA setup/hold/SI semua corner <code>WNS &gt;= 0</code>; (3) </em><em>Daya</em><em>: IR-drop statis/dinamis &amp; EM lulus; (4) </em><em>Fisik</em><em>: DRC, ERC, Antenna, Flat LVS bersih; (5) </em><em>DFM</em><em>: Density &amp; Seal ring sah; (6) </em><em>Berkas</em><em>: GDSII/OASIS + checksum + layer map; (7) </em><em>Legal/Admin</em>*: NDA, waiver disetujui, &amp; koordinat die.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyerahan: (1) lakukan <em>tapeout readiness review</em> lintas tim; (2) unggah berkas terenkripsi bersama nilai checksum; (3) pastikan konfirmasi balasan dari foundry mengenai validitas ukuran berkas dan <em>layer check</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengajuan MPW, ukuran die dibatasi ketat dalam slot tetap (misal $2 \times 2\ \text{mm}$) dan <em>scribe lane</em> disediakan penyelenggara. Pada Full-Mask, tim desain juga ikut meninjau peta <em>reticle</em> dan <em>yield learning plan</em>. Latihan: Mengapa pemeriksaan checksum pasca-unggah ke server foundry wajib dilakukan?</p>
  <h4>Batas Cakupan</h4><p>Negosiasi biaya masker dan kontrak komersial berada di luar cakupan teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional seluruh siklus produksi ASIC. (Sumber: standar industri MPW/Foundry Tapeout.)</p>
  <h4>Kesalahan umum</h4><p>Mengirim berkas GDSII revisi lama karena tidak menggunakan konvensi penamaan versi dan checksum unik.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Terpadu: Perancangan Fisik SoC Digital dari Netlist hingga GDSII</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri alur angka nyata sebuah blok SoC kelas menengah melalui seluruh tonggak implementasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan keputusan awal floorplan, PDN, CTS, dan routing terhadap pencapaian akhir PPA serta signoff.</p>
  <h4>Poin bahasan</h4><p>Blok contoh RISC-V SoC (28nm/65nm ilustratif), kurva konvergensi WNS/TNS/DRC, dan refleksi trade-off.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil ilustratif proyek: node 28nm, frekuensi target $1{,}0\ \text{GHz}$ ($T = 1{,}0\ \text{ns}$), ~350 ribu sel standar + 16 makro SRAM, luas die $2{,}2\ \text{mm} \times 2{,}2\ \text{mm}$, anggaran daya $450\ \text{mW}$, lapisan logam M1–M8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kronologi eksekusi 6 fase: (1) <em>Floorplan &amp; PDN</em>: utilisasi awal 62%, kanal SRAM $35\ \mu\text{m}$, static IR 1.8%; (2) <em>Placement</em>: WNS $-85\ \text{ps}$, kepadatan puncak 78%; (3) <em>CTS</em>: skew global $28\ \text{ps}$, 1.420 buffer clock; (4) <em>Routing</em>: TOF = 0 setelah 3 iterasi, 94% redundant via; (5) <em>ECO &amp; SI</em>: VT swap + hold buffer, WNS <code>+8 ps</code>, SI glitch <code>0</code>; (6) <em>Signoff &amp; Tapeout</em>: Flat LVS <code>CORRECT</code>, DRC <code>0</code>, metal fill selesai, ekspor OASIS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh analisis keputusan: pada fase 2, sudut kiri atas makro SRAM mengalami kongesti (<code>OF = 180</code>). Alih-alih memaksa router, tim memperlebar kanal makro $15\ \mu\text{m}$ dan menempatkan <em>partial blockage</em> kepadatan 50%, memangkas TOF ke 0 dan menaikkan slack setup sebesar $+40\ \text{ps}$. Latihan: Evaluasi langkah mana yang akan diulang pertama jika di fase 5 ternyata muncul dynamic IR-drop $12\%$ di dekat blok SRAM.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus menggunakan angka ilustratif edukasional berbasis proporsi desain ASIC nyata, bukan klaim chip komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Merangkum keterpaduan Bab 1–20 serta tautan buku rumpun (Buku 05 sintesis, Buku 06 STA, Buku 07 FPGA). (Sumber: sintesis Kahng et al. 2022 &amp; Ajayi et al. 2019.)</p>
  <h4>Kesalahan umum</h4><p>Mengejar 100% utilisasi area di awal studi kasus sehingga memicu kegagalan konvergensi routing dan jadwal tapeout molor.</p>
  </details>
</details>
