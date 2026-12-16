<h1>FPGA: Arsitektur dan Alur Desain Vivado/Quartus</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN | Cabang 01. Elektronika, Semikonduktor, dan Mikroelektronika | Rumpun Desain IC Digital, VLSI, dan FPGA | Blueprint Buku 07</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas arsitektur internal perangkat Field-Programmable Gate Array (FPGA) modern dan alur desain perangkat keras digital pada AMD/Xilinx Vivado Design Suite serta Intel/Altera Quartus Prime: struktur fabric (LUT, flip-flop, ALM, carry chain, routing), memori tertanam (LUTRAM, BRAM/M20K, UltraRAM), blok DSP, jaringan clock dan PLL/MMCM, antarmuka I/O dan transceiver kecepatan tinggi, metodologi RTL, sintesis dan implementasi fisik FPGA, penyusunan kendala waktu (XDC/SDC) dan penanganan Clock Domain Crossing (CDC), penutupan timing, integrasi IP core dan interkoneksi AXI4, simulasi serta debugging on-chip (ILA/SignalTap), analisis daya dan termal, konfigurasi bitstream dan keamanan perangkat keras, hingga rekonfigurasi parsial dinamis (DFX). Buku ini TIDAK membahas sintesis logika ASIC abstrak (dibahas di Buku 05), teori analisis timing ASIC tingkat transistor/pustaka Liberty NLDM/CCS/OCV/POCV (dibahas di Buku 06), maupun physical design ASIC dan tapeout GDSII (dibahas di Buku 08).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Kuon, I., Tessier, R., &amp; Rose, J. (2008). <em>FPGA Architecture: Survey and Challenges</em>. Foundations and Trends in Electronic Design Automation, 2(2), 135–253.</li>
<li>Betz, V., Rose, J., &amp; Marquardt, A. (1999). <em>Architecture and CAD for Deep-Submicron FPGAs</em>. Springer.</li>
<li>AMD/Xilinx (2026). <em>UltraFast Design Methodology Guide for FPGAs and SoCs (UG949)</em>.</li>
<li>AMD/Xilinx (2022–2026). <em>Vivado Design Suite User Guides: Synthesis (UG901), Using Constraints (UG903), Implementation (UG904), Design Analysis and Closure Techniques (UG906), Programming and Debugging (UG908)</em>.</li>
<li>AMD/Xilinx (2025). <em>UltraScale Architecture User Guides: CLB (UG574), Memory Resources (UG573), DSP Slice (UG579), Clocking Resources (UG572)</em>.</li>
<li>Altera/Intel (2025–2026). <em>Quartus Prime Pro &amp; Standard Edition User Guides: Compiler, Design Recommendations, Timing Analyzer, Platform Designer, Partial Reconfiguration, Debug Tools</em>.</li>
<li>Woods, R., McAllister, J., Lightbody, G., &amp; Yi, Y. (2017). <em>FPGA-based Implementation of Signal Processing Systems</em> (2nd ed.). Wiley.</li>
<li>Hauck, S., &amp; DeHon, A. (Eds.). (2008). <em>Reconfigurable Computing: The Theory and Practice of FPGA-Based Computation</em>. Morgan Kaufmann.</li>
</ul>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Evolusi, Taksonomi, dan Posisi Arsitektur FPGA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi teknologi Field-Programmable Gate Array (FPGA) di antara CPLD dan ASIC, teknologi sel pemrograman, hukum penskalaan interkoneksi, organisasi kolumnar modern, serta gambaran menyeluruh alur desain Vivado dan Quartus.</p>
  <details>
  <summary><h3>A. Teknologi Sel Konfigurasi: SRAM, Flash, dan Antifuse</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme fisik sel konfigurasi FPGA beserta implikasinya terhadap volatilitas, radiasi, dan kepadatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih teknologi sel konfigurasi FPGA berdasarkan kebutuhan volatilitas, waktu boot, dan ketahanan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Struktur sel SRAM 6-transistor pada CRAM (Configuration RAM); sel floating-gate/SONOS pada FPGA berbasis Flash; elemen antifuse dielektrik sekali-program; perbandingan sensitivitas Single-Event Upset (SEU) dan daya statis.</p>
  <h4>Definisi &amp; notasi</h4><p>CRAM adalah memori statis penyimpan bit konfigurasi LUT dan switch routing. $T_{\text{boot}}$ menyatakan waktu konfigurasi awal dari memori eksternal; $\text{FIT}$ (Failure in Time) mengukur laju kesalahan lunak akibat radiasi per $10^9$ jam operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan teknologi: (1) hitung ukuran bitstream total $B_{\text{cfg}}$ (bit) dan kecepatan antarmuka $R_{\text{cfg}}$ (bps) sehingga $T_{\text{boot}} \approx B_{\text{cfg}} / R_{\text{cfg}}$; (2) periksa kebutuhan instant-on (< 10 ms mengarah ke Flash) vs rekonfigurabilitas tak terbatas (SRAM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FPGA SRAM dengan bitstream $120\text{ Mbit}$ dimuat lewat QSPI $100\text{ MHz}$ x4 ($400\text{ Mbps}$) memerlukan $T_{\text{boot}} \approx 0,30\text{ s}$, sedangkan perangkat Flash siap dalam $\sim 5\text{ ms}$. Latihan: Bandingkan kebutuhan proteksi SEU antara satelit LEO menggunakan FPGA SRAM versus FPGA Flash.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas teknologi sel konfigurasi tingkat arsitektur FPGA; tidak membahas fisika semikonduktor transistor gerbang apung secara mendetail (dibahas di rumpun Perangkat Semikonduktor).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk Bab 17 (mitigasi SEU/scrubbing) dan Bab 18 (antarmuka konfigurasi bitstream). (Sumber: Kuon, Tessier, & Rose, 2008, Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh FPGA bersifat non-volatil atau menyamakan konsumsi daya diam FPGA SRAM dengan FPGA berbasis Flash.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Komputasi: CPLD, FPGA, Structured ASIC, dan Standard-Cell ASIC</h3></summary>
  <p><strong>Catatan:</strong> Menelaah trade-off biaya NRE, volume produksi, kecepatan clock, dan konsumsi daya di sepanjang spektrum perangkat keras digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik impas ekonomi dan membandingkan kesenjangan PPA (Power, Performance, Area) antara FPGA dan ASIC.</p>
  <h4>Poin bahasan</h4><p>Arsitektur sum-of-products pada CPLD vs arsitektur berbasis LUT pada FPGA; rasio area, delay, dan daya dinamis FPGA terhadap standard-cell ASIC; analisis biaya Non-Recurring Engineering (NRE) vs unit cost.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penalti FPGA menurut Kuon & Rose (2007/2008): implementasi logika murni pada FPGA rata-rata membutuhkan area $35\times$ lebih besar, delay jalur kritis $3\text{--}4\times$ lebih lambat, dan daya dinamis $14\times$ lebih tinggi dibanding ASIC pada node proses yang sama, yang berkurang drastis bila blok keras (BRAM/DSP) dimanfaatkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik impas volume $N_{\text{BE}}$: $N_{\text{BE}} = \frac{\text{NRE}_{\text{ASIC}} - \text{NRE}_{\text{FPGA}}}{C_{\text{unit,FPGA}} - C_{\text{unit,ASIC}}}$, dengan $\text{NRE}$ dalam USD dan $C_{\text{unit}}$ biaya per keping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\text{NRE}_{\text{ASIC}} = \$1.500.000$, $\text{NRE}_{\text{FPGA}} = \$50.000$, $C_{\text{FPGA}} = \$180$, dan $C_{\text{ASIC}} = \$25$, maka $N_{\text{BE}} = 1.450.000 / 155 \approx 9.355$ unit. Latihan: Hitung ulang $N_{\text{BE}}$ jika harga FPGA turun menjadi $\$95$ untuk volume menengah.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada keputusan arsitektural dan ekonomi di level sistem; tidak membahas alur tapeout GDSII ASIC (dibahas di Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks mengapa blok keras DSP dan BRAM dibahas mendalam pada Bab 4 dan Bab 5. (Sumber: Kuon, Tessier, & Rose, 2008, Bab 1 & 6.)</p>
  <h4>Kesalahan umum</h4><p>Membandingkan FPGA dan ASIC hanya dari frekuensi maksimum tanpa memperhitungkan biaya masker, waktu rilis pasar, dan fleksibilitas pembaruan lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Rent dan Kompleksitas Interkoneksi pada Fabric Terprogram</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan empiris antara jumlah gerbang logika dengan kebutuhan pin I/O serta kapasitas kanal routing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Hukum Rent untuk memperkirakan kebutuhan kanal routing dan risiko kongesti pada FPGA.</p>
  <h4>Poin bahasan</h4><p>Formulasi Hukum Rent $T = k \cdot N^p$; arti eksponen Rent $p$ ($0 < p < 1$) untuk desain datar vs terstruktur; implikasi $p$ terhadap lebar kanal routing $W$ dan distribusi panjang kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>$T$ adalah jumlah terminal eksternal suatu partisi logika, $N$ jumlah blok logika di dalam partisi, $k$ rata-rata jumlah pin per blok, dan $p$ eksponen Rent (umumnya $p \approx 0,5\text{--}0,75$ pada rangkaian logika digital).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan estimasi pertumbuhan interkoneksi: semakin tinggi eksponen $p$, semakin banyak jalur jarak jauh yang melintasi batas wilayah, sehingga probabilitas kongesti meningkat saat utilisasi LUT melampaui $75\text{--}80\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk modul dengan $N = 10.000$ LUT, $k = 4$, dan $p = 0,62$, perkiraan terminal antarmuka partisi adalah $T = 4 \times 10.000^{0,62} \approx 1.208$ sinyal. Latihan: Bandingkan nilai $T$ untuk desain pipeline teratur ($p = 0,48$) versus crossbar switch padat ($p = 0,78$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan Hukum Rent sebagai model perencanaan kapasitas dan kongesti FPGA; derivasi analitik graf VLSI dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembahasan arsitektur switch matrix pada Bab 3 dan analisis kongesti routing pada Bab 10. (Sumber: Betz, Rose, & Marquardt, 1999, Bab 2; Kuon et al., 2008.)</p>
  <h4>Kesalahan umum</h4><p>Mengisi utilisasi logika FPGA hingga $95\%$ dengan asumsi alat Place & Route selalu mampu merutekan selama jumlah LUT mencukupi.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Kolumnar Modern dan Perangkat Heterogen (SoC & Chiplet)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan evolusi tata letak dari array homogen menuju arsitektur kolumnar serta integrasi multi-die (SSI) dan prosesor keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca peta sumber daya kolom dan batas Super Logic Region (SLR) pada perangkat FPGA modern.</p>
  <h4>Poin bahasan</h4><p>Tata letak kolumnar (CLB/ALM, BRAM/M20K, DSP, I/O, transceiver); arsitektur Stacked Silicon Interconnect (SSI) multi-SLR dan penalti lintasan Super Long Line (SLL); integrasi Hard Processor System (ARM Cortex-A) pada Zynq/Agilex SoC.</p>
  <h4>Definisi &amp; notasi</h4><p>SLR (Super Logic Region) adalah satu die FPGA di atas interposer silikon pasif; SLL (Super Long Line) adalah jalur interkoneksi khusus lintas-SLR dengan tambahan delay sekitar $0,8\text{--}1,5\text{ ns}$ dibanding rute intra-SLR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan tata letak: (1) identifikasi jumlah dan posisi kolom DSP/BRAM terhadap bank I/O target; (2) tempatkan logika antarmuka I/O pada SLR yang sama dengan pin fisik; (3) sisipkan register pipeline saat melintasi batas SLR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perangkat dual-SLR, memindahkan modul DMA PCIe ke SLR0 tempat blok hard-IP PCIe berada memangkas delay lintasan SLL dan menghilangkan kegagalan setup $-0,6\text{ ns}$. Latihan: Analisis tata letak kolom perangkat target pada Vivado Device View.</p>
  <h4>Batas Cakupan</h4><p>Membahas implikasi arsitektur kolumnar dan SLR terhadap desain FPGA; detail protokol bus prosesor AMBA AXI4 dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan teknik Pblock/LogicLock pada Bab 10 dan integrasi SoC pada Bab 14. (Sumber: AMD UG949, Bab 2; Altera Agilex/Stratix Overview.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas antar-SLR pada perangkat besar sehingga jalur kritis berulang kali menyeberangi interposer tanpa register.</p>
  </details>
  <details>
  <summary><h3>E. Peta Alur Desain End-to-End pada AMD Vivado dan Intel Quartus Prime</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tahapan kompilasi, berkas proyek, dan titik pemeriksaan utama antara ekosistem Vivado dan Quartus Prime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan padanan tahap sintesis, implementasi, analisis timing, dan pemrograman di antara kedua tool.</p>
  <h4>Poin bahasan</h4><p>Tahapan Vivado (`synth_design`, `opt_design`, `place_design`, `phys_opt_design`, `route_design`, `write_bitstream`) vs tahapan Quartus Prime (`Analysis & Synthesis`, `Fitter: Plan/Place/Route/Retiming`, `Timing Analyzer`, `Assembler`); format proyek `.xpr`/`.dcp` vs `.qpf`/`.qsf`/`.qdb`.</p>
  <h4>Definisi &amp; notasi</h4><p>DCP (Design Checkpoint) adalah berkas snapshot Vivado yang menyimpan netlist, kendala, dan data penempatan/rute; QSF (Quartus Settings File) menyimpan penugasan pin dan konfigurasi proyek Quartus dalam sintaks Tcl.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi bertahap: (1) periksa warning sintesis dan utilisasi awal; (2) jalankan `report_timing_summary` / `report_timing` pasca-sintesis untuk mendeteksi kendala hilang; (3) lanjutkan ke implementasi fisik; (4) validasi bitstream tanpa critical warning.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memadankan perintah `launch_runs impl_1 -to_step write_bitstream` di Vivado dengan alur `quartus_sh --flow compile` di Quartus Prime. Latihan: Buat tabel padanan ekstensi berkas proyek, kendala, dan output biner antara Vivado dan Quartus.</p>
  <h4>Batas Cakupan</h4><p>Merupakan peta pengantar alur tool; detail sintesis dibahas di Bab 9, implementasi di Bab 10, dan kendala di Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi navigasi bagi seluruh bab praktis Vivado/Quartus dari Bab 8 hingga Bab 20. (Sumber: AMD UG901/UG904; Altera Quartus Prime Compiler User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan peringatan sintesis tentang latch atau unconstrained clock sebagai hal sepele hingga tahap pemrograman papan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Logika Terprogram: LUT, CLB/Slice, dan Adaptive Logic Module (ALM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah unit logika dasar FPGA modern: pemetaan fungsi Boolean ke Look-Up Table (LUT), perbedaan arsitektur slice AMD/Xilinx dengan ALM Intel/Altera, rantai carry aritmetika, dan multiplexer lebar.</p>
  <details>
  <summary><h3>A. Look-Up Table (LUT): Struktur SRAM, Kapasitas Fungsi, dan Fracturable LUT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara LUT mengimplementasikan sembarang fungsi Boolean $K$-variabel dan evolusi dari LUT-4 ke LUT-6 bercabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran memori konfigurasi LUT-$K$ dan menentukan efisiensi pemetaan fungsi ke LUT-6 terfraksi.</p>
  <h4>Poin bahasan</h4><p>Implementasi fungsi Boolean via tabel kebenaran $2^K \times 1$ bit; struktur multiplexer pohon $2^K:1$; perbandingan LUT-4 klasik dengan LUT-6 dual-output (`O5` dan `O6`) pada AMD serta fracturable 6-LUT pada Intel ALM.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu LUT-$K$ menyimpan $2^K$ bit konfigurasi dan merealisasikan $2^{2^K}$ fungsi Boolean berbeda. Pada LUT-6 dual-output (Xilinx/AMD), dua fungsi $f_1, f_2$ dapat berbagi satu LUT-6 jika total input unik $\le 5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penggabungan (LUT combining): periksa himpunan input $I_1$ dan $I_2$; jika $|I_1 \cup I_2| \le 5$, dua fungsi dapat dipetakan ke keluaran `O5` dan `O6` satu LUT-6 dengan mengikat pin `A6` ke logika `1`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi `y1 = a & b & c` dan `y2 = a | d | e` memiliki gabungan input $\{a,b,c,d,e\}$ berukuran $5 \le 5$, sehingga muat dalam 1 LUT-6. Latihan: Hitung penghematan LUT ketika menggabungkan dua gerbang 3-input yang berbagi 2 sinyal kontrol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur LUT logika kombinasional; penggunaan LUT sebagai memori terdistribusi dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1 dan menjadi dasar untuk Bab 9 (technology mapping & LUT combining). (Sumber: AMD UG574, Bab 1; Kuon et al., 2008, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua fungsi 4-input acak selalu dapat digabung ke satu LUT-6 tanpa memeriksa jumlah sinyal input bersama.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur CLB dan Slice pada AMD/Xilinx (7-Series vs UltraScale/UltraScale+)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan organisasi internal slice pada FPGA AMD generasi 7-Series dan UltraScale/UltraScale+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber daya SLICEL dan SLICEM serta memetakan register, latch, dan sinyal kontrol slice.</p>
  <h4>Poin bahasan</h4><p>Struktur 7-Series (2 slice per CLB, 4 LUT-6 + 8 FF per slice) vs UltraScale/UltraScale+ (1 slice per CLB, 8 LUT-6 + 16 FF berlabel A–H); perbedaan SLICEL (Logic) vs SLICEM (Memory/SRL); kontrol bersama `CLK`, `SR`, dan `CE` dalam satu slice/half-slice.</p>
  <h4>Definisi &amp; notasi</h4><p>Control Set adalah kombinasi unik sinyal `(Clock, Clock Enable, Set/Reset)` yang mengendalikan sekelompok flip-flop. Pada UltraScale, 16 FF dibagi menjadi dua kelompok 8 FF (A–D dan E–H) dengan batas jumlah control set ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit packing register: (1) kelompokkan register berdasarkan kesamaan control set; (2) hindari set/reset asinkron yang tidak perlu agar FF bebas masuk ke slice yang sama; (3) manfaatkan flip-flop ganda (`FF` dan `FF2`) per LUT untuk pipelining.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain dengan 1.000 register yang masing-masing memakai sinyal reset unik berbeda hanya mampu mencapai kepadatan packing rendah karena kendala control set slice. Latihan: Analisis laporan `report_control_sets` di Vivado untuk mengidentifikasi kandidat penyederhanaan reset.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur CLB/slice AMD; struktur ALM Intel dibahas pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan aturan gaya pengodean reset dan enable pada Bab 8. (Sumber: AMD UG574, Bab 1–2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kombinasi sinyal reset lokal dan clock enable berbeda-beda pada setiap modul kecil sehingga utilisasi slice membengkak.</p>
  </details>
  <details>
  <summary><h3>C. Adaptive Logic Module (ALM) dan Logic Array Block (LAB) pada Intel/Altera</h3></summary>
  <p><strong>Catatan:</strong> Membedah arsitektur ALM yang dapat difraksionalkan beserta dua dedicated adder dan empat register per modul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi logika dan aritmetika ke dalam struktur ALM dan LAB pada keluarga Stratix, Arria, Cyclone, dan Agilex.</p>
  <h4>Poin bahasan</h4><p>Anatomi ALM (8 input, LUT terfraksi menjadi dua 4-LUT, 5-LUT+3-LUT, atau satu 6-LUT); dua dedicated full adder per ALM; empat flip-flop keluaran; organisasi 10 ALM dalam satu Logic Array Block (LAB) dan MLAB.</p>
  <h4>Definisi &amp; notasi</h4><p>ALM (Adaptive Logic Module) adalah blok logika inti FPGA Intel yang mendukung dua fungsi independen hingga 4-input atau dua fungsi 5-input yang berbagi input, dilengkapi jalur carry dedikasi di antara 10 ALM dalam satu LAB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan aritmetika ke ALM: gunakan mode aritmetika ALM di mana sepasang 4-LUT menghasilkan sinyal `sum` dan `carry-generate/propagate` ke dua dedicated full adder untuk membentuk 2 bit penjumlahan per ALM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjumlah 32-bit membutuhkan $32 / 2 = 16$ ALM, yang muat dalam 2 LAB ($16 / 10 = 1,6$) dengan rantai carry lokal berkecepatan tinggi. Latihan: Bandingkan jumlah register maksimum per blok logika antara 1 CLB UltraScale (16 FF) dan 1 LAB Intel (40 FF).</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur ALM dan LAB secara struktural; fitur register Hyperflex pada routing dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2.B untuk perbandingan lintas vendor menuju Bab 9 dan 10. (Sumber: Altera Cyclone V to Agilex 5 Migration Guide; Stratix 10 Device Overview.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kapasitas 10 ALM per LAB saat menyusun rantai aritmetika panjang tanpa pipelining.</p>
  </details>
  <details>
  <summary><h3>D. Rantai Carry Khusus (CARRY4/CARRY8) dan Pemetaan Aritmetika Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme perangkat keras carry-lookahead/ripple cepat untuk penjumlahan, pengurangan, dan komparator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung delay rantai carry dan menentukan titik pemecahan pipeline untuk operasi bit lebar.</p>
  <h4>Poin bahasan</h4><p>Struktur `CARRY4` (7-Series) dan `CARRY8` (UltraScale) dengan input `S` (propagate) dan `DI` (generate); rute carry vertikal khusus antar-CLB tanpa melewati switch matrix umum; aplikasi pada adder, subtractor, counter, dan komparator lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan carry pada setiap bit $i$: $C_{i+1} = ((A_i \oplus B_i) \land C_i) \lor (A_i \land B_i)$, dengan LUT membentuk sinyal propagate $S_i = A_i \oplus B_i$ sebelum masuk ke rantai `CARRY8`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas lebar adder per siklus clock: $t_{\text{add}}(N) = t_{\text{LUT}} + \lceil N/8 \rceil \cdot t_{\text{CARRY8}} + t_{\text{CO-FF}}$; jika $t_{\text{add}}(N) > T_{\text{clk}} - t_{\text{setup}}$, pecah penjumlah menjadi pipeline $k$ tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjumlah 64-bit memakai 8 blok `CARRY8` berurutan. Jika 1 blok `CARRY8` menambah delay $\sim 85\text{ ps}$ plus $t_{\text{LUT}} \approx 150\text{ ps}$, maka total jalur data sekitar $830\text{ ps}$—aman pada $500\text{ MHz}$, namun berisiko jika digabung logika lain. Latihan: Rancang arsitektur adder 128-bit 2-stage pipeline.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rantai carry di fabric logika; perkalian dan MAC kompleks dibahas pada DSP slice di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke optimasi jalur kritis pada Bab 13. (Sumber: AMD UG574, Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Menulis komparator atau counter >64-bit pada frekuensi $>400\text{ MHz}$ tanpa memecah rantai carry.</p>
  </details>
  <details>
  <summary><h3>E. Multiplexer Lebar Terdedikasi (MUXF7/F8/F9) dan Dampak pada Routing</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fungsi multiplexer internal slice untuk menyatukan keluaran LUT tanpa memakai sumber daya routing luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan penggunaan `MUXF7`/`MUXF8` menguntungkan dan kapan justru memicu kongesti lokal.</p>
  <h4>Poin bahasan</h4><p>Hirarki `MUXF7` (menggabungkan 2 LUT-6 menjadi 16:1 MUX), `MUXF8` (4 LUT-6 menjadi 32:1 MUX), dan `MUXF9` (8 LUT-6 menjadi 64:1 MUX pada UltraScale); trade-off kepadatan packing vs fleksibilitas placement.</p>
  <h4>Definisi &amp; notasi</h4><p>`MUXF7`/`MUXF8`/`MUXF9` adalah multiplexer keras di dalam satu slice yang mengombinasikan keluaran beberapa LUT-6 dengan delay sub-100 ps, tetapi mengunci seluruh LUT terkait di dalam satu slice fisik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pemakaian MUX lebar: (1) aktifkan `MUXF` untuk bus selector 16:1/32:1 yang statis atau berkecepatan sedang; (2) bila terjadi kongesti pin slice tinggi di sekitar MUX lebar, nonaktifkan atau batasi pemetaan `MUXF` via `opt_design` / strategi sintesis agar placer bebas menyebar LUT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu slice UltraScale dengan 8 LUT-6 dan `MUXF7`/`MUXF8`/`MUXF9` dapat mengimplementasikan multiplexer 32:1 dalam satu level logika, tetapi menuntut $\sim 37$ sinyal input masuk ke satu CLB. Latihan: Analisis dampak opsi `-no_lc` atau pengurangan `MUXF` pada laporan kongesti Vivado.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada multiplexer internal slice; jaringan crossbar/AXI interconnect berskala sistem dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjembatani struktur slice (Bab 2) dengan persoalan kongesti routing (Bab 3 dan Bab 13). (Sumber: AMD UG574, Bab 1; AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Memaksa multiplexer 64:1 ber-bus lebar dipadatkan ke dalam satu atau dua slice pada area yang sudah padat sinyal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Interkoneksi Terprogram, Switch Matrix, dan Arsitektur Routing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komponen penentu utama delay dan daya pada FPGA—jaringan interkoneksi terprogram—mencakup topologi island-style, panjang segmen kabel, switch block, hierarki routing UltraScale dan Stratix/Agilex, serta register Hyperflex.</p>
  <details>
  <summary><h3>A. Topologi Island-Style, Connection Block, dan Switch Block (Disjoint vs Wilton)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur dasar kanal routing dua dimensi di sekitar blok logika FPGA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi Connection Block dan Switch Block serta membedakan sifat konektivitas Disjoint dan Wilton.</p>
  <h4>Poin bahasan</h4><p>Model island-style 2D (CLB dikelilingi kanal horizontal dan vertikal); Connection Block ($F_c$) yang menghubungkan pin CLB ke trek kanal; Switch Block ($F_s$) pada persimpangan kanal; perbedaan topologi Disjoint (domain trek terisolasi) vs Wilton (rotasi indeks trek).</p>
  <h4>Definisi &amp; notasi</h4><p>$W$ adalah lebar kanal (jumlah trek kabel paralel); $F_c$ menyatakan fraksi trek dalam kanal yang terhubung ke satu pin logika; $F_s$ menyatakan jumlah koneksi keluar dari satu segmen kabel pada switch block (umumnya $F_s = 3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis konektivitas: pada topologi Disjoint, kabel pada trek $i$ hanya terhubung ke trek $i$ di arah lain sehingga membatasi pilihan belokan; pada Wilton, pergeseran indeks $(i \pm 1) \bmod W$ menghilangkan domain terisolasi dan menurunkan kebutuhan $W$ minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $W = 60$ trek, penurunan fleksibilitas $F_c$ dari $1{,}0$ menjadi $0{,}25$ memangkas transistor switch hingga $75\%$ dengan penalti routability minimal selama switch block memakai pola Wilton/Imran. Latihan: Gambarkan jalur belok $90^\circ$ dari trek #2 pada switch block Disjoint versus Wilton.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada model arsitektur routing FPGA; algoritma graf Pathfinder yang menjalankannya dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa interkoneksi menyumbang porsi delay terbesar pada FPGA. (Sumber: Betz, Rose, & Marquardt, 1999, Bab 3 & 6; Kuon et al., 2008, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap kabel routing di FPGA memiliki konektivitas penuh seperti PCB atau metal ASIC kustom.</p>
  </details>
  <details>
  <summary><h3>B. Segmen Panjang Kabel (Single, Double, Quad, Long) dan Switch Buffered</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi panjang segmen kabel dan keunggulan switch tri-state/multiplexer ter-buffer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komposisi segmen kabel optimal dan menjelaskan mengapa switch ter-buffer menggantikan pass-transistor.</p>
  <h4>Poin bahasan</h4><p>Panjang segmen $L = 1$ (Single), $L = 2$ (Double), $L = 4/6$ (Quad/Hex), dan Long lines melintasi banyak CLB; model delay Elmore kuadratik pada pass-transistor berantai vs pertumbuhan linear pada directional buffered switches; arah tunggal (unidirectional) vs dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $n$ pass-transistor seri, delay tumbuh sebanding kuadratik $t_{\text{pass}} \propto n^2 R_{\text{on}} C_{\text{wire}}$, sedangkan dengan buffer arah-tunggal pada setiap switch block, delay tumbuh linear $t_{\text{buf}} \propto n (t_{\text{buf0}} + R_{\text{buf}} C_{\text{seg}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan segmen oleh router: (1) gunakan segmen pendek ($L=1, 2$) untuk koneksi lokal antar-CLB bertetangga; (2) gunakan segmen menengah ($L=4, 6$) dan Long lines untuk bus jarak jauh agar jumlah switch seri ($n$) minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menempuh jarak 12 CLB memakai 12 segmen $L=1$ melewati 12 switch, sedangkan memakai 2 segmen $L=6$ hanya melewati 2 switch sehingga memangkas delay dan kapasitansi parasitik secara signifikan. Latihan: Hitung perbandingan delay model Elmore vs buffered untuk $n=8$ segmen.</p>
  <h4>Batas Cakupan</h4><p>Membahas komponen fisik segmen kabel; sintaksis laporan rute Vivado/Quartus dibahas di Bab 10 dan 13.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan struktur di balik laporan `Net Delay` pada analisis timing Bab 13. (Sumber: Betz, Rose, & Marquardt, 1999, Bab 6; Kuon et al., 2008, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jumlah hop (switch traversal) saat mendiagnosis net delay tinggi pada jalur kritis.</p>
  </details>
  <details>
  <summary><h3>C. Hierarki Interkoneksi pada AMD UltraScale dan Intel Stratix/Agilex</h3></summary>
  <p><strong>Catatan:</strong> Memetakan klasifikasi sumber daya routing nyata yang dilaporkan oleh Vivado dan Quartus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan nama-nama node routing pada laporan timing Vivado dan Quartus Chip Planner.</p>
  <h4>Poin bahasan</h4><p>Penamaan segmen Vivado (`SINGLE`, `DOUBLE`, `QUAD`, `LONG`, `BOUNCE`, `HROUTE`/`VROUTE`); penamaan kanal Intel (`R4`, `R24`, `C4`, `C16`); fungsi intra-site routing dan switch box lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Node routing `LONG` / `R24` menghubungkan jarak jauh lintas kolom/baris; `BOUNCE` memfasilitasi umpan balik cepat dari keluaran FF/LUT kembali ke input slice di sekitarnya tanpa keluar jauh ke kanal utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi laporan rute: buka properti jalur kritis di Vivado (`report_timing -path_type full_clock_expanded`) atau Quartus Chip Planner, lalu identifikasi rasio hop `LONG`/`QUAD` terhadap `SINGLE`/`BOUNCE` untuk mendeteksi detour akibat kongesti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur dengan jarak Manhattan 4 CLB namun melewati 18 node `SINGLE`/`DOUBLE` menandakan router memutar menghindari zona kongesti. Latihan: Identifikasi arti kode node `EE2_E_BEG0`, `WW4_W_BEG1`, dan `VL12` pada Device View.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi arsitektur node routing; teknik perbaikan kongesti dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat membaca laporan rute pada Bab 10 dan Bab 13. (Sumber: AMD UG574/UG906; Altera Device Routing Overview.)</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan delay LUT ketika sebenarnya $80\%$ delay jalur kritis berasal dari detour routing.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Register Hyperflex pada Intel Stratix 10 dan Agilex</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan inovasi penyisipan register (Hyper-Registers) di sepanjang segmen routing dan blok I/O/memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan Hyper-Retiming dan Hyper-Pipelining untuk mendongkrak frekuensi clock tanpa menambah ALM.</p>
  <h4>Poin bahasan</h4><p>Penempatan Hyper-Register di setiap persimpangan segmen routing, input ALM, serta batas M20K/DSP; konsep Hyper-Retiming (menggeser register melewati logika dan kabel), Hyper-Pipelining (menambah stage latency), dan Hyper-Optimization.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada arsitektur Hyperflex, setiap segmen routing dilengkapi *bypassable flip-flop* tanpa reset sinkron/asinkron, sehingga delay segmen kabel panjang dapat dipecah menjadi beberapa siklus clock berkecepatan hingga $>800\text{ MHz}$–$1\text{ GHz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kesiapan Hyperflex: (1) hilangkan sinyal reset dari jalur datapath dan register pipeline; (2) hindari feedback loop sempit dengan satu siklus latency; (3) gunakan compiler directive `Fast Forward` di Quartus untuk memandu penambahan pipeline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan 3 tahap register `no-reset` di keluaran blok pengali memungkinkan Fitter mendorong register ke dalam Hyper-Register sepanjang rute menuju M20K, menaikkan $f_{\max}$ dari $420\text{ MHz}$ menjadi $680\text{ MHz}$. Latihan: Evaluasi kode RTL yang memblokir retiming akibat `if (rst)` pada seluruh stage pipeline.</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas fitur arsitektur routing Hyperflex Intel/Altera; retiming umum dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman perbedaan arsitektur routing AMD UltraScale dan Intel Agilex/Stratix. (Sumber: Altera Quartus Prime Design Optimization User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menulis reset asinkron pada seluruh register datapath sehingga Hyper-Register di routing tidak dapat digunakan oleh Fitter.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas Fanout, Kongesti Routing, dan Biaya Daya Interkoneksi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kontribusi kapasitansi interkoneksi terhadap daya dinamis dan batas fanout sinyal kontrol/data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengendalikan sinyal ber-fanout tinggi dan memprediksi dampaknya terhadap daya serta timing.</p>
  <h4>Poin bahasan</h4><p>Proporsi kapasitansi kabel ($60\text{--}75\%$ total kapasitansi dinamis FPGA); dampak fanout tinggi pada sinyal reset, enable, dan valid; batas metrik kongesti horizontal/vertical pada peta panas routing.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya dinamis satu net: $P_{\text{net}} = \alpha \cdot C_{\text{wire+pin}} \cdot V_{\text{dd}}^2 \cdot f_{\text{clk}}$, dengan $\alpha$ faktor aktivitas (switching activity) dan $C_{\text{wire+pin}}$ kapasitansi total rute beserta beban pin tujuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penanganan fanout tinggi: (1) kenali net dengan `fanout > 500` yang bukan clock; (2) terapkan `MAX_FANOUT` atau replikasi register berbasis fisik (`phys_opt_design`); (3) arahkan sinyal kontrol ber-fanout ribuan ke global/regional clock buffer jika memenuhi syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal `ce_global` dengan fanout $12.000$ yang dirutekan melalui fabric biasa menciptakan delay $> 2,5\text{ ns}$ dan hotspot kongesti; mereplikasinya menjadi 16 register lokal memangkas delay menjadi $0,45\text{ ns}$. Latihan: Hitung penghematan daya dinamis jika aktivitas sinyal bus 64-bit berkapasitas $5\text{ pF}$ diturunkan dari $\alpha=0,5$ menjadi $\alpha=0,1$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada hubungan arsitektur routing dengan fanout dan daya; analisis daya lengkap TCF/SAIF dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur fisik routing ke teknik optimasi fisik Bab 10 dan manajemen daya Bab 17. (Sumber: Kuon et al., 2008, Bab 4; AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal reset sinkron ber-fanout puluhan ribu tersebar ke seluruh die tanpa replikasi register.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Memori Tertanam: Distributed RAM, Block RAM (BRAM/M20K), dan UltraRAM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hierarki memori internal FPGA: Distributed RAM/MLAB berbasis LUT, Block RAM (BRAM 18K/36K pada AMD dan M20K pada Intel), UltraRAM (URAM 288K), mode akses dan ECC, serta teknik inferensi HDL yang akurat.</p>
  <details>
  <summary><h3>A. Distributed RAM (LUTRAM / MLAB) dan Shift Register Logic (SRL)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sel LUT pada SLICEM atau MLAB sebagai memori kecil berlatensi nol-siklus pada pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kapan harus memakai Distributed RAM atau SRL dibanding Block RAM.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi SLICEM menjadi `RAM32X1S`, `RAM64X1D`, atau dual-port LUTRAM; MLAB ($32 \times 20$ bit) pada Intel; fitur `SRL16E`/`SRLC32E` untuk jalur tunda dan FIFO dangkal; perbedaan pembacaan asinkron (combinational read) pada LUTRAM vs sinkron pada BRAM.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu LUT-6 pada SLICEM menyimpan $64 \times 1$ bit memori atau berfungsi sebagai shift register hingga 32 bit (`SRLC32E`) dengan alamat dinamis 5-bit. Pembacaan LUTRAM bersifat asinkron (tidak memerlukan tepi clock) kecuali diregister di FF keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan memori kecil: gunakan LUTRAM/MLAB untuk array $< 1\text{--}2\text{ Kbit}$ atau yang butuh pembacaan asinkron dalam siklus yang sama; gunakan `SRL` untuk delay line tanpa sinyal reset (karena `SRL` tidak mendukung reset).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buffer FIFO $16 \times 32$-bit hanya memakai 16 SLICEM LUT (`RAM32M`), menghemat 1 unit BRAM 18K penuh. Latihan: Jelaskan mengapa menambahkan `if (rst) sr <= 0;` pada shift register mencegah Vivado menginferensi `SRLC32E`.</p>
  <h4>Batas Cakupan</h4><p>Membahas memori kecil di dalam fabric logika; memori blok besar dibahas pada Subbab 4.B dan 4.C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur SLICEM/MLAB dari Bab 2 dengan kebutuhan buffer datapath. (Sumber: AMD UG574, Bab 2; AMD UG949, Bab 3; Altera Stratix 10 Overview.)</p>
  <h4>Kesalahan umum</h4><p>Menginferensi memori 16-word ke dalam Block RAM sehingga memboroskan sumber daya BRAM, atau sebaliknya memaksa array 64 Kbit masuk ke LUTRAM hingga menghabiskan slice.</p>
  </details>
  <details>
  <summary><h3>B. Block RAM (BRAM 18K/36K AMD & M20K Intel): Konfigurasi Port dan Rasio Aspek</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan organisasi fisik blok memori SRAM keras tertanam, rasio lebar-kedalaman, dan konfigurasi dual-port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan blok BRAM/M20K berdasarkan kedalaman dan lebar data serta menghindari pemborosan kapasitas.</p>
  <h4>Poin bahasan</h4><p>Anatomi `RAMB18E2` (18 Kb) dan `RAMB36E2` (36 Kb, dapat dipecah dua 18 Kb) pada AMD; `M20K` (20 Kb) pada Intel; rasio aspek ($32\text{K}\times 1$ hingga $512\times 72$); perbedaan Simple Dual-Port (SDP: 1W + 1R) vs True Dual-Port (TDP: 2RW); pin `DOA_REG`/`DOB_REG`.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah blok fisik minimum untuk memori $D \times W$ dengan kapasitas efektif blok $C_{\text{blk}}$ dan lebar port maksimum $W_{\text{max}}$ ditentukan oleh kelipatan konfigurasi lebar $\lceil W / W_{\text{cfg}} \rceil \times \lceil D / D_{\text{cfg}} \rceil$, bukan sekadar $\lceil (D \cdot W)/C_{\text{blk}} \rceil$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi BRAM: (1) pilih rasio aspek yang meminimalkan jumlah blok; (2) aktifkan register keluaran internal (`OREG` / `DOA_REG=1`) untuk meningkatkan $f_{\max}$ dari $\sim 350\text{ MHz}$ menjadi $>550\text{ MHz}$ (menambah 1 siklus latensi baca); (3) gunakan SDP untuk lebar data $72$-bit pada satu `RAMB36E2`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memori $2048 \times 36$-bit membutuhkan $2048 \times 36 = 73.728\text{ bit} \rightarrow$ tepat 2 buah `RAMB36E2` ($1024 \times 36$ ditumpuk kedalaman, atau $2048 \times 18$ disusun paralel). Latihan: Hitung jumlah `M20K` yang terpakai untuk FIFO $1024 \times 40$-bit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada BRAM dan M20K; UltraRAM dan antarmuka DDR eksternal dibahas pada Subbab 4.C dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat desain FIFO CDC pada Bab 12 dan buffer ILA/SignalTap pada Bab 16. (Sumber: AMD UG573, Bab 1; Altera Embedded Memory User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan register keluaran internal BRAM tidak aktif sehingga jalur dari keluaran SRAM ke LUT menjadi jalur kritis desain.</p>
  </details>
  <details>
  <summary><h3>C. UltraRAM (URAM 288K) dan Teknik Cascading Memori Kapasitas Besar</h3></summary>
  <p><strong>Catatan:</strong> Membahas blok memori densitas tinggi untuk buffer frame video, tabel routing jaringan, dan bobot akselerator AI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang array memori multi-megabit dengan UltraRAM dan pipeline cascading tanpa menjatuhkan frekuensi clock.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi `URAM288` ($4096 \times 72$ bit = 288 Kb, single-clock dual-port) pada UltraScale+; perbedaan dengan BRAM (tidak mendukung inisialisasi bitstream awal pada generasi UltraScale+, tidak mendukung dua clock asinkron); fitur dedicated cascade routing vertikal (`CAS_IN`/`CAS_OUT`) dan `IREG`/`OREG`.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu kolom `URAM288` mendukung kaskade perangkat keras antar-blok berdekatan dengan sinyal alamat/kontrol ber-pipeline, menghasilkan kapasitas hingga puluhan megabit tanpa memakai routing LUT umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain URAM besar: (1) pastikan kedua port memakai clock yang sama (sinkron); (2) atur atribut `CASCADE_HEIGHT` dan sisipkan `AUTOPIPELINE` / register kaskade setiap 2–4 blok URAM agar timing terjaga; (3) inisialisasi isi URAM dilakukan saat runtime karena tidak ada nilai `.coe` di bitstream.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buffer paket jaringan $32\text{K} \times 72$-bit membutuhkan $32768 / 4096 = 8$ blok `URAM288` bertingkat kaskade; dengan `OREG_CAS=1` setiap 2 blok, frekuensi operasi tetap di atas $450\text{ MHz}$. Latihan: Jelaskan mengapa FIFO asinkron antar dua domain clock tidak dapat langsung memakai `URAM288`.</p>
  <h4>Batas Cakupan</h4><p>Membahas UltraRAM sebagai sumber daya memori besar di dalam chip; memori HBM/DDR4 eksternal dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.B dalam peta hierarki memori internal FPGA. (Sumber: AMD UG573, Bab 2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan UltraRAM dapat diinisialisasi lewat bitstream seperti BRAM atau dipakai langsung sebagai FIFO dual-clock asinkron.</p>
  </details>
  <details>
  <summary><h3>D. Mode Operasi Memori (WRITE_FIRST, READ_FIRST, NO_CHANGE) dan ECC Keras</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku tabrakan alamat baca-tulis serta mekanisme Error Correction Code perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode operasi port yang aman terhadap konflik alamat dan mengaktifkan proteksi ECC 64+8 bit.</p>
  <h4>Poin bahasan</h4><p>Perbandingan perilaku ketika menulis dan membaca alamat yang sama pada satu port atau dual-port: `WRITE_FIRST` (transparan), `READ_FIRST` (data lama keluar dulu), `NO_CHANGE` (keluaran ditahan, daya paling rendah); proteksi SECDED (Single-Error Correct, Double-Error Detect) dengan kode Hamming pada port 72-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode Hamming SECDED menambah $8$ bit paritas untuk setiap $64$ bit data ($64 + 8 = 72$ bit), mampu mengoreksi $1$ kesalahan bit tunggal dan mendeteksi $2$ kesalahan bit ganda melalui sinyal status `SBITERR` dan `DBITERR`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan mode dan ECC: (1) pilih `NO_CHANGE` bila tidak membaca dan menulis alamat sama bersamaan untuk menghemat daya dinamis BRAM; (2) hindari menulis dan membaca alamat sama secara bersamaan pada dua port berbeda (TDP) dengan `WRITE_FIRST` karena menimbulkan hasil tak terdefinisi; (3) aktifkan `EN_ECC_WRITE`/`EN_ECC_READ` pada buffer kritis atau gunakan `XPM_MEMORY`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada True Dual-Port BRAM dengan `clkA` menulis alamat `0x10` dan `clkB` membaca alamat `0x10` secara bersamaan pada mode `WRITE_FIRST`, keluaran port B tidak dijamin stabil. Latihan: Tentukan mode BRAM yang paling hemat daya untuk buffer ping-pong.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku port memori internal dan ECC keras; mekanisme scrubbing CRAM dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan strategi pengurangan daya di Bab 17 dan keandalan sistem. (Sumber: AMD UG573, Bab 1; AMD UG901.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `WRITE_FIRST` secara default pada seluruh BRAM padahal aplikasi tidak membutuhkannya, sehingga konsumsi daya dinamis meningkat.</p>
  </details>
  <details>
  <summary><h3>E. Inferensi Memori dari Verilog/VHDL versus Instansiasi Makro (XPM / IP Catalog)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan portabilitas kode RTL berbasis inferensi standar dengan kepastian fitur melalui makro parameterik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis pola RTL yang terinferensi bersih menjadi BRAM/URAM dan memilih makro XPM/Altera IP saat dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Pola coding RTL sinkron yang dikenali synthesizer (`always_ff` untuk alamat baca terdaftar); atribut `(* ram_style = "block" | "ultra" | "distributed" *)` dan `(* ramstyle = "M20K" *)`; penggunaan Xilinx Parameterized Macros (`xpm_memory_sdpram`, `xpm_fifo_async`) dan Intel IP Catalog RAM.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat mutlak inferensi BRAM: alamat baca (atau data baca) harus terdaftar secara sinkron terhadap tepi clock; sinyal reset tidak boleh mereset seluruh isi array memori (reset hanya boleh pada register keluaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit inferensi memori: (1) tulis array 2D tanpa reset array; (2) pastikan bacaan terdaftar; (3) periksa log sintesis (`RAMB36E2` / `M20K` / `URAM288` terdeteksi, bukan ribuan LUT/FF); (4) beralih ke `XPM_MEMORY` bila memerlukan ECC keras, inisialisasi campuran, atau konfigurasi port asimetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan `for (i=0; i<1024; i=i+1) mem[i] <= 0;` pada blok `if (rst)` memaksa Vivado/Quartus mensintesis 32.768 flip-flop individual alih-alih 1 blok `RAMB36E2`. Latihan: Perbaiki contoh kode Verilog memori asinkron agar terinferensi menjadi `RAMB18E2` dengan `OREG` aktif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada teknik inferensi dan makro memori; sintesis logika umum dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi penulisan RTL pada Bab 8 dan Bab 9. (Sumber: AMD UG901, Bab 4; Altera Quartus Prime Design Recommendations.)</p>
  <h4>Kesalahan umum</h4><p>Menaruh reset pada isi array RAM atau membaca array secara kombinasional sambil mengharapkan tool menginferensi Block RAM.</p>
  </details>
  <details>
  <summary><h3>F. FIFO Keras Tertanam (FIFO18E2/FIFO36E2) dan Flag Programmable</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan logika pengendali FIFO keras di dalam blok BRAM untuk menghemat slice fabric.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi primitif `FIFO18E2`/`FIFO36E2` dan menghitung batas `ALMOST_FULL`/`ALMOST_EMPTY`.</p>
  <h4>Poin bahasan</h4><p>Logika pointer dan komparator keras bawaan `FIFO18E2`/`FIFO36E2` (`FIRST_WORD_FALL_THROUGH` [FWFT] vs Standard Read); dukungan operasi sinkron dan asinkron (`RDCLK`/`WRCLK` terpisah); flag `PROG_FULL`/`PROG_EMPTY` untuk backpressure AXI4-Stream.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode *First-Word Fall-Through* (FWFT), kata data pertama muncul langsung di port `DOUT` segera setelah FIFO tidak kosong tanpa menunggu pulsa `RDEN`, sehingga selaras dengan sinyal `TVALID` pada AXI4-Stream.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengaturan offset aman: tetapkan `PROG_FULL_THRESH` di bawah kapasitas total dikurangi latensi pipeline pengirim ($D_{\text{FIFO}} - L_{\text{pipe}} - 4$) agar tidak terjadi overflow saat sinyal backpressure merambat mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `FIFO36E2` mode 512x72 FWFT yang mengumpani pengirim berlatensi pipeline 6 siklus disetel `PROG_FULL_THRESH = 500`, menyisakan ruang 12 kata untuk menyerap data in-flight. Latihan: Bandingkan pemakaian LUT antara FIFO berbasis `FIFO36E2` keras vs `xpm_fifo_async` berbasis `RAMB36E2`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fitur FIFO keras BRAM AMD; makro `DCFIFO` Intel memiliki prinsip FWFT (`show-ahead`) yang setara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.B dan menjadi alternatif efisien untuk buffer CDC di Bab 12. (Sumber: AMD UG573, Bab 1.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `ALMOST_FULL` untuk menghentikan pengirim yang memiliki pipeline 5 tahap tanpa jarak pengaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Blok Aritmetika dan DSP Slice (DSP48E2 dan Variable-Precision DSP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur unit pemrosesan sinyal digital keras pada FPGA: DSP48E2 (AMD) dan Variable-Precision DSP (Intel), pipelining register internal, struktur filter FIR sistolik, mode SIMD, serta batas presisi dan overflow.</p>
  <details>
  <summary><h3>A. Anatomi DSP48E2 (AMD) dan Variable-Precision DSP Block (Intel)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jalur data internal blok DSP keras dari pre-adder, pengali, hingga ALU dan detektor pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan operasi aritmetika kompleks ke elemen internal DSP slice tanpa memakai LUT tambahan.</p>
  <h4>Poin bahasan</h4><p>Struktur AMD `DSP48E2`: pre-adder 27-bit (`D+A`), pengali bertanda $27 \times 18$-bit, multiplexer X/Y/Z, ALU/akumulator 48-bit (`P`), dan pattern detector; struktur Intel Variable-Precision DSP: mode $18 \times 19$ ganda atau $27 \times 27$ tunggal dengan pre-adder dan accumulator 64-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas komputasi satu DSP48E2 per siklus clock adalah satu operasi $P = (D \pm A) \times B + C$ (atau akumulasi $P + (D \pm A) \times B$) dengan lebar akumulator 48-bit sehingga mampu mengakumulasi ribuan produk tanpa overflow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan ke blok DSP: (1) pastikan lebar operan tidak melebihi batas pengali tunggal ($27 \times 18$ atau $27 \times 27$); (2) manfaatkan pre-adder internal untuk filter simetris $(x[n] + x[N-1-n]) \cdot h[n]$ guna memangkas setengah jumlah pengali; (3) aktifkan `USE_PATTERN_DETECT` untuk pembulatan konvergen atau saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter FIR simetris 32-tap pada AMD UltraScale cukup memakai $32 / 2 = 16$ buah `DSP48E2` berkat pre-adder 27-bit di depan pengali $27 \times 18$. Latihan: Tentukan jumlah `DSP48E2` yang dibutuhkan untuk pengali kompleks $(a+jb)(c+jd)$ selebar 18-bit.</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur blok DSP keras; perkalian berbasis LUT/CARRY hanya dipakai bila DSP habis atau lebar bit kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 dan Bab 4 sebagai pilar sumber daya keras FPGA. (Sumber: AMD UG579, Bab 1–2; Woods et al., 2017, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengali $19 \times 19$ pada DSP48E2 ($27 \times 18$) tanpa menyadari bahwa 1 bit tambahan menggandakan pemakaian DSP menjadi 2 slice.</p>
  </details>
  <details>
  <summary><h3>B. Register Pipeline Internal DSP (AREG, BREG, DREG, MREG, PREG) untuk Kecepatan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pentingnya mengaktifkan seluruh register internal DSP guna mencapai frekuensi operasi $>500\text{ MHz}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi jumlah tahap pipeline (`AREG`/`BREG`/`MREG`/`PREG`) dan memahami dampaknya pada latensi serta $f_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Peran setiap register internal pada `DSP48E2`: `AREG`/`BREG` (0, 1, atau 2 tingkat), `DREG`, `ADREG` (pasca-pre-adder), `MREG` (pasca-pengali, sangat krusial), dan `PREG` (keluaran ALU); struktur register input/output pada Intel DSP.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengaktifkan `MREG = 1` dan `PREG = 1` memisahkan jalur kritis antara array pengali ($t_{\text{mult}}$) dan blok ALU/akumulator ($t_{\text{ALU}}$), memungkinkan frekuensi operasi mencapai $>600\text{--}741\text{ MHz}$ tergantung speed grade perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inferensi pipeline DSP: (1) tulis minimal 3 tahap register di sekitar operator `*` dan `+` dalam RTL; (2) hindari sinyal reset asinkron pada register tengah (`MREG`) karena register internal DSP hanya mendukung reset sinkron; (3) verifikasi melalui laporan sintesis bahwa `AREG=2, MREG=1, PREG=1` terpakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika `MREG` tidak terinferensi (tetap `0`), delay gabungan pengali + adder di dalam satu DSP membatasi $f_{\max}$ di kisaran $\sim 280\text{ MHz}$ alih-alih $600\text{ MHz}$. Latihan: Analisis laporan properti sel DSP di Vivado untuk mengecek status `MREG` dan `PREG`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pipelining internal blok DSP; teknik pipelining umum RTL dibahas di Bab 8 dan 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci pencapaian timing closure pada desain DSP berkecepatan tinggi di Bab 13. (Sumber: AMD UG579, Bab 2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan reset asinkron pada register hasil perkalian di RTL sehingga `MREG` gagal dipack ke dalam DSP dan keluar ke fabric.</p>
  </details>
  <details>
  <summary><h3>C. Jalur Kaskade Dedikasi (PCIN/PCOUT, ACIN/ACOUT) dan Filter FIR Sistolik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rute kaskade keras antar-DSP bersebelahan untuk membangun rantai penjumlahan tanpa menyentuh routing fabric.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang filter FIR transpose dan sistolik yang memanfaatkan jalur `ACOUT->ACIN` dan `PCOUT->PCIN`.</p>
  <h4>Poin bahasan</h4><p>Jalur kaskade vertikal antar-DSP dalam satu kolom (`ACIN`/`ACOUT`, `BCIN`/`BCOUT`, `PCIN`/`PCOUT`); perbandingan arsitektur FIR Direct-Form (pohon adder lambat), Transposed-Form (fanout data input tinggi), dan Systolic-Form (semua koneksi lokal tetangga-ke-tetangga).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada struktur FIR sistolik, setiap tap ke-$k$ memakai register input berjenjang (`AREG=2`) dan meneruskan hasil parsial melalui jalur keras `PCOUT` ke `PCIN` DSP di atasnya, sehingga $f_{\max}$ tidak bergantung pada jumlah tap $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang FIR sistolik: (1) susun tap berurutan dengan $2$ register penunda pada aliran sampel data ($A$); (2) teruskan akumulator parsial ke DSP berikutnya via `PCOUT -> PCIN` dengan `PREG=1`; (3) batasi panjang rantai kaskade dalam satu kolom SLR atau tinggi kolom DSP perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter FIR 64-tap sistolik berjalan stabil pada $500\text{ MHz}$ memakai 64 `DSP48E2` dalam 1 kolom tanpa memakai satu pun LUT untuk adder pohon. Latihan: Gambarkan diagram waktu aliran data $x[n]$ dan hasil parsial $P_k$ untuk 4-tap sistolik.</p>
  <h4>Batas Cakupan</h4><p>Membahas implementasi kaskade DSP di FPGA; teori transformasi-Z dan perancangan koefisien filter digital dibahas pada rumpun Pengolahan Sinyal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur kolumnar (Bab 1) dengan teknik optimasi jalur aritmetika (Bab 13). (Sumber: AMD UG579, Bab 3; Woods et al., 2017, Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Membangun FIR 64-tap dengan menjumlahkan seluruh hasil kali ke dalam satu pohon adder kombinasional di luar DSP.</p>
  </details>
  <details>
  <summary><h3>D. Mode SIMD, Operasi Floating-Point Keras, dan Deteksi Pola</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan kapasitas DSP untuk vektor lebar sempit (SIMD), aritmetika floating-point IEEE-754, serta pembulatan/saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaktifkan mode SIMD pada ALU DSP dan mengevaluasi dukungan hardened floating-point pada Intel Arria 10/Stratix 10/Agilex.</p>
  <h4>Poin bahasan</h4><p>Mode SIMD pada `DSP48E2`: `TWO24` (dua adder 24-bit paralel) dan `FOUR12` (empat adder 12-bit paralel) dengan pemutusan carry internal; blok DSP hardened IEEE-754 single-precision (`FP32`) pada Intel vs implementasi FP berbasis DSP+LUT pada AMD; fitur `PATTERN_DETECT` untuk convergent rounding & saturation.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode SIMD `FOUR12`, satu blok `DSP48E2` mengeksekusi $4$ penjumlahan 12-bit independen secara bersamaan pada satu siklus clock (pengali dinonaktifkan saat mode SIMD aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan mode khusus: (1) aktifkan `USE_SIMD = "FOUR12"` saat butuh penjumlahan vektor paralel 8–12 bit (misalnya akselerasi kuantisasi jaringan saraf); (2) gunakan `PATTERN_DETECT` pada `DSP48E2` untuk mendeteksi overflow tanpa logika komparator luar; (3) manfaatkan mode `FP32` keras bila menargetkan Intel Arria 10/Stratix 10/Agilex.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjumlahan 4 kanal piksel 12-bit sekaligus hanya memerlukan 1 `DSP48E2` dalam mode `FOUR12` dengan 0 LUT tambahan. Latihan: Hitung penghematan sumber daya LUT saat beralih dari soft-FP32 ke hardened FP32 DSP pada arsitektur Intel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fitur arsitektur blok DSP; desain akselerator AI tingkat sistem berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kapabilitas blok DSP sebelum memasuki subsistem clock dan I/O pada Bab 6–7. (Sumber: AMD UG579, Bab 2; Altera Variable-Precision DSP User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode SIMD sambil mencoba tetap menggunakan pengali $27 \times 18$ secara bersamaan dalam satu DSP48E2.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Overflow, Pembulatan, dan Atribut Inferensi DSP (`USE_DSP`)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan akurasi numerik fixed-point di dalam akumulator DSP serta mengendalikan penempatan operator oleh synthesizer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bit guard pada akumulator fixed-point dan mengatur atribut `USE_DSP` / `DSP_STYLE`.</p>
  <h4>Poin bahasan</h4><p>Perhitungan bit guard $\lceil \log_2 N \rceil$ untuk penjumlahan $N$ produk; perbedaan truncation vs round-to-nearest-even dan saturasi simetris; atribut sintesis `(* use_dsp = "yes" | "no" *)` di Vivado dan `multstyle` di Quartus.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk akumulasi $N$ suku perkalian bertanda $W_A \times W_B$, lebar minimum akumulator bebas overflow adalah $W_{\text{acc}} = W_A + W_B + \lceil \log_2 N \rceil$ bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian DSP: (1) hitung $W_{\text{acc}}$ dan pastikan $\le 48$ bit (atau 64 bit pada Intel); (2) tambahkan konstanta pembulatan melalui port `C` sebelum pemotongan bit; (3) gunakan `(* use_dsp = "no" *)` untuk penjumlahan kecil agar DSP berharga tidak terbuang oleh adder 12-bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengakumulasi $256$ produk $16 \times 16$-bit membutuhkan $16 + 16 + \log_2(256) = 40$ bit $\le 48$ bit, sehingga cukup 1 `DSP48E2` tanpa overflow. Latihan: Tulis ekspresi Verilog pembulatan simetris dengan mengisi nilai bias `0.5 LSB` ke input `C` DSP.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada numerik fixed-point dalam blok DSP dan kontrol sintesis; analisis kuantisasi filter IIR lanjutan dibahas di buku DSP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol numerik dengan strategi sintesis pada Bab 9. (Sumber: AMD UG901, Bab 2 & 4; Woods et al., 2017, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan seluruh DSP slice untuk penjumlah/counter sederhana akibat pengaturan `use_dsp` global yang terlalu agresif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jaringan Distribusi Clock, PLL/MMCM, dan Manajemen Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas infrastruktur distribusi clock FPGA (global, regional, dan horizontal spine), sintesis frekuensi dan pergeseran fasa dengan MMCM/PLL, pembagian clock bebas-glitch, serta aturan routing clock yang aman.</p>
  <details>
  <summary><h3>A. Hierarki Jaringan Clock: Global (BUFG), Regional (BUFR), dan Horizontal Spine (HCS)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur distribusi clock rendah-skew dari jaringan routing logika biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buffer clock yang tepat untuk domain clock seluruh chip, regional I/O, dan clock region UltraScale.</p>
  <h4>Poin bahasan</h4><p>Fungsi `BUFG`/`BUFGCTRL` (global) dan `BUFR`/`BUFIO` (regional I/O) pada AMD 7-Series; arsitektur Clock Region (CR) dan Horizontal Clock Spine (HCS) dengan `BUFGCE`, `BUFGCE_DIV`, dan `BUFG_GT` pada UltraScale; jaringan Global/Periphery Clock pada Intel.</p>
  <h4>Definisi &amp; notasi</h4><p>Clock skew $\Delta t_{\text{skew}}$ pada jaringan global terdedikasi umumnya dijaga di bawah $50\text{--}150\text{ ps}$ di dalam satu die melalui pohon seimbang (H-tree / leaf clock buffers), jauh lebih rendah daripada routing fabric biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penentuan buffer clock: (1) tempatkan clock utama dan keluaran MMCM/PLL ke `BUFGCE`; (2) gunakan `BUFGCE_DIV` alih-alih pembagi flip-flop fabric untuk clock turunan berfaktor bulat agar tetap sejajar fasa (phase-aligned) dan rendah skew; (3) batasi jumlah domain clock per Clock Region sesuai kapasitas jalur (mis. 24 trek global pada UltraScale).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membagi clock $200\text{ MHz}$ menjadi $100\text{ MHz}$ memakai `BUFGCE_DIV` dengan atribut `BUFGCE_DIVIDE = 2` menghasilkan dua clock sejajar fasa pada tulang punggung clock yang sama tanpa skew tambahan. Latihan: Periksa pesan `report_clock_utilization` untuk melihat pemakaian trek per Clock Region.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur distribusi clock FPGA; sintesis Clock Tree Synthesis (CTS) ASIC dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi penulisan kendala `create_clock` dan `create_generated_clock` pada Bab 11. (Sumber: AMD UG572, Bab 1–2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan keluaran flip-flop fabric (`always_ff @(posedge clk) div_clk <= ~div_clk;`) langsung sebagai sinyal clock untuk modul lain (local/gated clock di fabric).</p>
  </details>
  <details>
  <summary><h3>B. Sintesis Frekuensi dan Fasa: MMCM (AMD) dan Fractional PLL (Intel)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prinsip kerja Phase-Locked Loop (PLL) dan Mixed-Mode Clock Manager (MMCM) untuk perkalian, pembagian, dan pergeseran fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter $M$, $D$, dan $O$ sesuai rentang VCO datasheet serta merancang pergeseran fasa dinamis.</p>
  <h4>Poin bahasan</h4><p>Blok PFD (Phase-Frequency Detector), Charge Pump, Loop Filter, dan VCO; persamaan frekuensi VCO dan keluaran; perbedaan PLL vs MMCM (fine phase shift, fractional divide pada `CLKOUT0`, dan dynamic reconfiguration port DRP); Fractional PLL (fPLL) dan IOPLL pada Intel.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan sintesis MMCM/PLL: $f_{\text{VCO}} = f_{\text{in}} \cdot \frac{M}{D}$, dan frekuensi setiap keluaran ke-$k$ adalah $f_{\text{out},k} = \frac{f_{\text{VCO}}}{O_k}$, dengan syarat wajib $f_{\text{VCO,min}} \le f_{\text{VCO}} \le f_{\text{VCO,max}}$ (misalnya $800\text{--}1600\text{ MHz}$ pada UltraScale+).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi MMCM/PLL: (1) pastikan $f_{\text{in}}/D$ berada dalam rentang PFD; (2) pilih $M$ dan $D$ agar $f_{\text{VCO}}$ mendekati bagian tengah/atas rentang VCO demi jitter terendah; (3) pilih pembagi keluaran $O_k$ (fraksional bila perlu pada `CLKOUT0`); (4) sambungkan sinyal `LOCKED` ke logika reset sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari masukan $f_{\text{in}} = 100\text{ MHz}$ untuk menghasilkan $150\text{ MHz}$ dan $250\text{ MHz}$: pilih $D = 1$, $M = 15$ sehingga $f_{\text{VCO}} = 1500\text{ MHz}$ (valid), lalu $O_0 = 10$ ($150\text{ MHz}$) dan $O_1 = 6$ ($250\text{ MHz}$). Latihan: Hitung $(M, D, O_0)$ untuk membangkitkan clock video $148{,}5\text{ MHz}$ dari osilator $100\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas penggunaan blok keras MMCM/PLL FPGA; perancangan rangkaian loop filter PLL analog tingkat transistor dibahas di cabang Elektronika Analog.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pengurangan clock uncertainty di Bab 13 dan antarmuka I/O source-synchronous di Bab 7 dan 12. (Sumber: AMD UG572, Bab 3; Altera IOPLL User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sistem hilir sebelum sinyal `LOCKED` dari MMCM/PLL bernilai tinggi, atau mengumpankan clock tidak stabil ke MMCM tanpa reset saat input pulih.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Clock Enable (BUFGCE) dan Clock Multiplexing Bebas-Glitch (BUFGMUX)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mematikan atau menukar sumber clock secara aman tanpa menimbulkan pulsa sempit (glitch).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan clock gating perangkat keras dan pergantian sumber clock aktif secara aman.</p>
  <h4>Poin bahasan</h4><p>Perbedaan logic clock gating (berbahaya di FPGA) vs `BUFGCE` clock enable di jalur clock; cara kerja `BUFGMUX` / `BUFGCTRL` (`IGNORE0`, `IGNORE1`, `S0`, `S1`); konsep `CLK_ENABLE` pada Intel `ALTCLKCTRL`.</p>
  <h4>Definisi &amp; notasi</h4><p>`BUFGMUX` menjamin perpindahan dari `I0` ke `I1` hanya terjadi setelah `I0` berada pada kondisi rendah/tinggi sinkron dan menunggu tepi aktif `I1`, sehingga bebas dari *runt pulse* (pulsa terpotong).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pergantian dan gating clock: (1) jangan pernah menulis `assign clk_gated = clk & en;` di fabric; gunakan `BUFGCE` dengan pin `CE` atau gunakan sinyal `CE` pada flip-flop slice; (2) gunakan `BUFGMUX` dengan `CLK_SEL_TYPE = "SYNC"` saat kedua clock berjalan aktif, atau `"ASYNC"` hanya bila salah satu clock bisa mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem komunikasi berpindah dari clock cadangan $25\text{ MHz}$ ke clock pulih $125\text{ MHz}$ melalui `BUFGMUX`; di XDC wajib ditambahkan `set_clock_groups -physically_exclusive` pada kedua keluaran mux. Latihan: Gambarkan diagram waktu sinyal `S` dan keluaran `O` pada `BUFGMUX` sinkron saat `I0` masih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada switching clock perangkat keras FPGA; kendala XDC untuk `BUFGMUX` dibahas lebih rinci di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan penghematan daya dinamis pada Bab 17 dan kendala `physically_exclusive` pada Bab 11. (Sumber: AMD UG572, Bab 2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Melakukan gating clock dengan gerbang AND di LUT, yang memecah pohon clock, merusak hold time akibat skew besar, dan memicu DRC error.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Penempatan Pin Clock, `CLOCK_DEDICATED_ROUTE`, dan Jitter Attenuation</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak memilih pin non-clock untuk masukan clock serta cara menata struktur buffer agar jitter tetap rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan pin masukan clock pada pin SRCC/MRCC/GC dan menghindari penyalahgunaan `CLOCK_DEDICATED_ROUTE = FALSE`.</p>
  <h4>Poin bahasan</h4><p>Pin khusus masukan clock: SRCC (Single-Region Clock Capable), MRCC (Multi-Region), GC (Global Clock) pada AMD, dan Dedicated Clock Input Pins pada Intel; mekanisme routing khusus dari pin GC ke MMCM/BUFG; bahaya menurunkan aturan `CLOCK_DEDICATED_ROUTE`.</p>
  <h4>Definisi &amp; notasi</h4><p>`CLOCK_DEDICATED_ROUTE = FALSE` adalah *override* darurat yang memaksa clock melewati routing fabric sebelum masuk ke MMCM/BUFG, yang menambah delay tak terkendali hingga $>2\text{ ns}$ dan merusak keakuratan fasa antar-IO serta MMCM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist papan & pinout: (1) pastikan semua clock osilator eksternal masuk ke pin GC/MRCC pada bank I/O yang tepat; (2) gunakan `CLOCK_DEDICATED_ROUTE = BACKBONE` hanya bila pin clock berada di bank tetangga dalam kolom I/O yang sama; (3) jangan pernah merilis produk akhir dengan `CLOCK_DEDICATED_ROUTE = FALSE`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pin masukan clock $125\text{ MHz}$ tersambung ke pin GPIO biasa di PCB sehingga `place_design` gagal dengan error `Place 30-574`; solusi jangka panjang adalah revisi PCB ke pin GC, bukan menambal permanen dengan `FALSE`. Latihan: Identifikasi perbedaan `BACKBONE` vs `SAME_CMT_COLUMN` pada AMD UltraScale.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aturan fisik masukan clock ke dalam FPGA; perancangan osilator kristal PCB berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kritis sebelum penentuan pin I/O pada Bab 7 dan Bab 11. (Sumber: AMD UG572, Bab 2; AMD UG949, Bab 3 & 4.)</p>
  <h4>Kesalahan umum</h4><p>Menekan error penempatan pin clock dengan menambahkan `set_property CLOCK_DEDICATED_ROUTE FALSE` di XDC lalu menganggap sistem aman untuk produksi.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Clock Uncertainty, Jitter, dan Pemetaan Clock Domain</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan komponen ketidakpastian clock di FPGA dan cara menjaga integritas sinyal clock di seluruh desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total clock uncertainty dan menyusun arsitektur clock yang meminimalkan jumlah domain tak sinkron.</p>
  <h4>Poin bahasan</h4><p>Sumber clock uncertainty: Input Jitter (`set_input_jitter`), System Jitter (`set_system_jitter`), Discrete Jitter dari MMCM/PLL, serta Phase Error; pengaruh penyetelan `BANDWIDTH` MMCM terhadap jitter filtering; strategi konsolidasi domain clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Total ketidakpastian clock pada timing analysis FPGA: $t_{\text{unc}} = \frac{\sqrt{t_{\text{TSJ}}^2 + t_{\text{TIJ}}^2 + t_{\text{DJ}}^2}}{2} + t_{\text{phase\_err}}$ (tergantung apakah jalur intra-clock atau inter-clock).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian jitter dan domain: (1) ukur jitter riil osilator PCB dan masukkan ke `set_input_jitter`; (2) hindari kaskade MMCM/PLL seri kecuali mutlak diperlukan (karena jitter terakumulasi); (3) pilih `BANDWIDTH = LOW` pada MMCM bila ingin meredam jitter masukan tinggi; (4) jaga agar seluruh modul berdekatan memakai sumber MMCM yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengkaskade dua MMCM berturut-turut meningkatkan discrete jitter sehingga total `Clock Uncertainty` naik dari $65\text{ ps}$ menjadi $180\text{ ps}$, menyusutkan anggaran waktu sebesar $115\text{ ps}$. Latihan: Hitung pengurangan margin waktu jika osilator memiliki peak-to-peak jitter $120\text{ ps}$ dibanding $30\text{ ps}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan jitter dan ketidakpastian dalam lingkup FPGA Vivado/Quartus; analisis OCV/POCV ASIC telah dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan timing pada Bab 11 dan teknik reduksi uncertainty pada Bab 13. (Sumber: AMD UG906, Bab 5; AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai `set_input_jitter` default sehingga laporan timing terlihat lolos padahal osilator papan memiliki noise tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Dynamic Reconfiguration Port (DRP) dan Pergeseran Fasa Halus MMCM</h3></summary>
  <p><strong>Catatan:</strong> Mengubah frekuensi keluaran atau menggeser fasa clock secara dinamis saat runtime tanpa mengkompilasi ulang bitstream.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan port DRP (`DADDR`, `DI`, `DO`, `DWE`, `DEN`) serta kontrol `PSINCDEC` pada MMCM/PLL.</p>
  <h4>Poin bahasan</h4><p>Antarmuka register internal **Dynamic Reconfiguration Port (DRP)** pada MMCM (`MMCME4_ADV`); fitur *Fine Phase Shift* dalam langkah $\frac{1}{56} T_{\text{VCO}}$ melalui `PSCLK`/`PSEN`/`PSINCDEC`; alur *Reset-Reconfigure-Lock* saat mengganti pembagi frekuensi `CLKOUT` di tengah operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi pergeseran fasa halus MMCM adalah $\Delta \phi = \frac{1}{56 \cdot f_{\text{VCO}}}$ detik; pada $f_{\text{VCO}} = 1200\text{ MHz}$, satu pulsa `PSEN` menggeser fasa sebesar $\approx 14{,}88\text{ ps}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi ulang DRP: (1) tahan modul hilir dalam kondisi reset sebelum mengubah register MMCM; (2) tulis nilai baru parameter $M/D/O$ lewat bus DRP sambil `RST` MMCM ditahan tinggi; (3) lepaskan `RST` dan tunggu `LOCKED == 1` sebelum mengaktifkan kembali modul hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka video HDMI multi-resolusi beralih dari $74{,}25\text{ MHz}$ ($720\text{p}$) ke $148{,}5\text{ MHz}$ ($1080\text{p}$) saat runtime dengan memrogram register `CLKOUT0` MMCM melalui DRP yang dikendalikan AXI4-Lite. Latihan: Hitung resolusi langkah pergeseran fasa (ps) jika $f_{\text{VCO}} = 1000\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka DRP MMCM/PLL FPGA; perancangan loop filter PLL analog berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6.B dan berguna untuk kalibrasi mata sinyal I/O pada Bab 7. (Sumber: AMD UG572, Bab 3; AMD XAPP888.)</p>
  <h4>Kesalahan umum</h4><p>Mengubah register pembagi frekuensi DRP saat MMCM sedang aktif tanpa mereset MMCM dan tanpa menunggu `LOCKED`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur I/O, Standar Tegangan, dan Transceiver Kecepatan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas antarmuka fisik antara fabric FPGA dan dunia luar: organisasi bank I/O dan kompatibilitas tegangan $V_{\text{CCO}}$, terminasi on-die, blok serdes paralel-ke-serial (ISERDES/OSERDES), serta transceiver multi-gigabit (GTY/GTH/E-Tile).</p>
  <details>
  <summary><h3>A. Bank I/O (HP, HR, HD), Standar Tegangan ($V_{\text{CCO}}$/$V_{\text{REF}}$), dan Keselamatan Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengelompokan pin I/O ke dalam bank dan aturan keselamatan tegangan agar perangkat tidak rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kompatibilitas standar I/O (LVCMOS, LVDS, SSTL) dalam satu bank dan mencegah kerusakan over-voltage.</p>
  <h4>Poin bahasan</h4><p>Perbedaan bank HP (High-Performance, maks $1{,}8\text{ V}$ pada UltraScale+), HD (High-Density, hingga $3{,}3\text{ V}$), dan HR (High-Range, hingga $3{,}3\text{ V}$ pada 7-Series); syarat tunggal $V_{\text{CCO}}$ per bank untuk output; kebutuhan $V_{\text{REF}}$ untuk standar single-ended ber-referensi (SSTL/HSTL); batas Absolute Maximum Ratings dan proteksi ESD.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh pin output dan pin input dengan terminasi diferensial/internal di dalam satu Bank I/O wajib memiliki kesamaan tegangan suplai $V_{\text{CCO}}$. Pemberian sinyal $3{,}3\text{ V}$ langsung ke pin Bank HP ($V_{\text{CCO,max}} = 1{,}8\text{ V}$) menyebabkan konduksi dioda clamp dan kerusakan permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist validasi Bank I/O: (1) petakan seluruh antarmuka PCB ke bank HP/HD/HR sesuai tegangan; (2) periksa di Vivado I/O Planning / Quartus Pin Planner agar tidak ada konflik `IOSTANDARD` dalam satu bank; (3) pastikan resistor `VRP` dan `VREF` terpasang bila menggunakan DCI atau SSTL; (4) terapkan level shifter eksternal untuk antarmuka $3{,}3\text{ V}$ pada bank HP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan UART $3{,}3\text{ V}$ ke Bank HP UltraScale+ ($1{,}8\text{ V}$) tanpa level shifter akan memicu error DRC `NSTD-1` atau merusak silikon; solusi benar adalah memindahkannya ke Bank HD $3{,}3\text{ V}$ atau memakai translator tegangan. Latihan: Tentukan apakah `LVCMOS18` input dan `LVDS` output dapat berbagi Bank HP bertegangan $V_{\text{CCO}} = 1{,}8\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas aturan elektrik dan logis Bank I/O FPGA; desain skematik catu daya PCB berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penetapan kendala fisik `PACKAGE_PIN` dan `IOSTANDARD` pada Bab 11. (Sumber: AMD UG571 SelectIO User Guide; AMD UG949, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin bertipe `DEFAULT` tanpa menetapkan `IOSTANDARD` secara eksplisit di XDC/QSF sebelum menghasilkan bitstream.</p>
  </details>
  <details>
  <summary><h3>B. Terminasi On-Die (DCI/OCT), Slew Rate, dan Drive Strength untuk Integritas Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan pantulan sinyal pada jalur PCB melalui fitur terminasi dan kekuatan penggerak di dalam IOB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai drive strength, slew rate, serta mengaktifkan terminasi seri/paralel on-die (DCI / On-Chip Termination).</p>
  <h4>Poin bahasan</h4><p>Masalah pantulan saluran transmisi ($Z_0 = 50\,\Omega$ single-ended atau $100\,\Omega$ diferensial); pengaturan `DRIVE` ($4\text{--}16\text{ mA}$) dan `SLEW` (`SLOW`/`FAST`); fitur Digitally Controlled Impedance (DCI) pada AMD dan On-Chip Termination (OCT) dengan kalibrasi resistor eksternal `RZQ`.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pantulan pada ujung saluran: $\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}$. Dengan mencocokkan impedansi driver/terminasi $Z_L = Z_0$ lewat DCI/OCT, maka $\Gamma_L \approx 0$ dan overshoot/ringing teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyetelan IOB untuk integritas sinyal: (1) gunakan `SLEW = SLOW` dan `DRIVE` rendah ($4\text{--}8\text{ mA}$) untuk sinyal lambat guna menekan EMI dan *Simultaneous Switching Noise* (SSN); (2) gunakan `DIFF_TERM_ADV = TERM_100` pada masukan LVDS; (3) aktifkan `DCI`/`OCT` terkalibrasi untuk bus DDR4 berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka SPI $50\text{ MHz}$ dengan `DRIVE = 16 mA` dan `SLEW = FAST` pada jalur PCB panjang menimbulkan overshoot $+0{,}7\text{ V}$; menurunkannya ke `8 mA` dan `SLOW` atau memakai terminasi seri $33\,\Omega$ menghilangkan ringing. Latihan: Hitung koefisien pantulan jika driver $25\,\Omega$ terhubung ke jalur $50\,\Omega$ tanpa terminasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada opsi konfigurasi IOB di dalam FPGA; simulasi IBIS/SPICE PCB penuh hanya disinggung sebagai verifikasi eksternal.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan sinyal untuk antarmuka I/O pada Bab 12 dan Bab 14. (Sumber: AMD UG571; Altera I/O User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengatur seluruh pin ke `DRIVE` maksimum dan `SLEW = FAST` sehingga memicu ground bounce dan kesalahan bit pada antarmuka tetangga.</p>
  </details>
  <details>
  <summary><h3>C. Primitif IOB, IDELAY/ODELAY, dan Antarmuka Serdes (ISERDES/OSERDES)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan register khusus di dalam blok I/O serta elemen tunda terkalibrasi untuk menangkap data sumber-sinkron ratusan Mbps hingga >1 Gbps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan register IOB (`IOB = TRUE`), elemen `IDELAYE3`, dan blok `ISERDES`/`OSERDES` untuk antarmuka berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Manfaat menempatkan FF langsung di IOB (`set_property IOB TRUE`) agar $t_{\text{CO}}$ dan $t_{\text{SU}}$ pin stabil tanpa variasi routing; kalibrasi delay halus `IDELAYCTRL` / `IDELAYE3` (~2,5–5 ps per tap hingga 512 tap); konversi rasio 1:4, 1:8, atau 1:10 lewat `ISERDESE3`/`OSERDESE3` dan `ALTLVDS_RX/TX`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode DDR 1:8, `ISERDES` menerima clock bit berkecepatan tinggi $f_{\text{bit}}$ (`CLK`) dan clock terbagi $f_{\text{div}} = f_{\text{bit}} / 4$ (`CLKDIV`), lalu menyajikan data paralel 8-bit ke fabric pada frekuensi rendah yang mudah ditutup timing-nya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain I/O kecepatan tinggi: (1) paksa register antarmuka lambat masuk ke IOB; (2) untuk bus DDR $> 400\text{ Mbps}$, pakai `ISERDES`/`OSERDES` berpasangan dengan `IDELAY` guna melakukan *dynamic phase alignment* (bitslip & eye centering); (3) tempatkan clock penangkap pada `BUFIO`/`BITSLICE` di bank yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor kamera LVDS 10-bit serial pada $800\text{ Mbps}$ per jalur dikonversi oleh `ISERDES` (rasio 1:10 DDR) menjadi kata 10-bit paralel pada $80\text{ MHz}$ di dalam fabric, ditambah `BITSLIP` untuk menyelaraskan batas frame. Latihan: Hitung jumlah siklus `CLKDIV` dan ukuran jendela mata (UI) untuk antarmuka $1{,}2\text{ Gbps}$ DDR.</p>
  <h4>Batas Cakupan</h4><p>Membahas primitif I/O dan serdes sumber-sinkron; protokol PCIe/Ethernet PHY dibahas pada Subbab 7.D.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke kendala `set_input_delay`/`set_output_delay` pada Bab 12. (Sumber: AMD UG571; AMD UG949, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba menangkap data $800\text{ Mbps}$ langsung dengan flip-flop slice fabric biasa alih-alih memakai `ISERDES` dan `IDELAY`.</p>
  </details>
  <details>
  <summary><h3>D. Transceiver Multi-Gigabit (GTH/GTY/GTYP & Intel H-Tile/E-Tile): PMA dan PCS</h3></summary>
  <p><strong>Catatan:</strong> Membedah arsitektur transceiver serial berkecepatan tinggi (3 Gbps hingga 58+ Gbps PAM4) untuk PCIe, 100G Ethernet, dan JESD204B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi lapisan PMA dan PCS serta mengonfigurasi clock referensi dan pengkodean jalur pada transceiver.</p>
  <h4>Poin bahasan</h4><p>Lapisan Physical Media Attachment (PMA): CDR (Clock Data Recovery), TX pre-emphasis/post-emphasis, RX CTLE & DFE equalizer; lapisan Physical Coding Sublayer (PCS): pengkodean 8b/10b vs 64b/66b, elastic buffer, channel bonding, dan gearbox; arsitektur Quad (QPLL/CPLL) dan pin referensi `MGTREFCLK`.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead pengkodean jalur: 8b/10b menambah overhead $25\%$ (efisiensi $80\%$, butuh $12{,}5\text{ Gbps}$ line rate untuk $10\text{ Gbps}$ data), sedangkan 64b/66b hanya memiliki overhead $3{,}125\%$ (efisiensi $96{,}9\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur desain transceiver: (1) gunakan Transceiver Wizard (Vivado GT Wizard / Intel PHY IP) sesuai protokol standar; (2) pilih `QPLL` untuk line rate tinggi atau `CPLL` untuk kanal independen; (3) hubungkan osilator diferensial rendah-jitter langsung ke pin `MGTREFCLK`; (4) jalankan `TX/RX Reset FSM` secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tautan 10GBASE-R Ethernet memakai pengkodean 64b/66b pada line rate $10{,}3125\text{ Gbps}$ dengan clock referensi $156{,}25\text{ MHz}$ ($\times 66$ bit). Latihan: Hitung line rate yang dibutuhkan untuk mengirim payload $6{,}4\text{ Gbps}$ menggunakan pengkodean 8b/10b.</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur internal transceiver FPGA; detail protokol lapisan atas PCIe Gen4/5 atau MAC Ethernet dibahas melalui IP core di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi debugging eye scan pada Bab 16 dan penggunaan IP konektivitas pada Bab 14. (Sumber: AMD UG578 UltraScale GTY Transceivers; Altera Transceiver PHY User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memberikan sinyal clock dari MMCM fabric biasa sebagai `MGTREFCLK` utama transceiver tanpa memakai pin referensi dedicated ber-jitter ultra-rendah.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kualitas Sinyal: Eye Diagram, IBIS, dan Batas Keamanan Termal I/O</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi margin bukaan mata sinyal serial/paralel serta mengantisipasi rugi daya dan panas pada bank I/O berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan parameter eye height, eye width, dan bathtub curve serta memverifikasi integritas I/O dengan model IBIS.</p>
  <h4>Poin bahasan</h4><p>Parameter eye diagram (UI, eye height, eye width, deterministic vs random jitter); kurva bathtub pada target $\text{BER} = 10^{-12}$ atau $10^{-15}$; ekspor model IBIS / IBIS-AMI dari Vivado/Quartus; disipasi daya pada driver terminasi eksternal dan impedansi saluran.</p>
  <h4>Definisi &amp; notasi</h4><p>Total jitter pada $\text{BER} = 10^{-12}$ diperkirakan oleh $\text{TJ} = \text{DJ} + 14{,}069 \cdot \sigma_{\text{RJ}}$, dengan $\sigma_{\text{RJ}}$ adalah standar deviasi jitter acak Gaussian dan $\text{DJ}$ jitter deterministik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi I/O: (1) ekspor model IBIS khusus pinout proyek (`write_ibis` di Vivado) sebelum manufaktur PCB; (2) pastikan bukaan mata pada penerima memenuhi sensitivitas datasheet; (3) setelah perangkat keras jadi, jalankan on-chip Eye Scan (IBERT / Transceiver Toolkit) untuk menyetel parameter TX swing dan RX DFE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tautan $10\text{ Gbps}$ ($1\text{ UI} = 100\text{ ps}$), jika $\text{DJ} = 22\text{ ps}$ dan $\sigma_{\text{RJ}} = 2{,}0\text{ ps}$, maka $\text{TJ}_{10^{-12}} \approx 22 + 28{,}1 = 50{,}1\text{ ps}$, menyisakan margin bukaan mata horizontal $\sim 50\%$. Latihan: Tentukan tindakan korektif bila hasil Eye Scan menunjukkan mata tertutup secara vertikal akibat redaman frekuensi tinggi PCB.</p>
  <h4>Batas Cakupan</h4><p>Membahas evaluasi kualitas sinyal pada antarmuka FPGA; teori elektromagnetik saluran transmisi penuh dibahas pada cabang Rangkaian dan Elektromagnetik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain I/O fisik (Bab 7) ke alat uji IBERT/Transceiver Toolkit pada Bab 16. (Sumber: AMD UG908; Altera Transceiver Toolkit User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan simulasi IBIS sebelum mencetak PCB multi-layer berkecepatan tinggi dan baru menyadari kegagalan integritas sinyal saat pengujian papan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Alur Proyek dan Metodologi RTL untuk FPGA (Vivado & Quartus)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan praktik terbaik rekayasa proyek dan penulisan kode RTL (SystemVerilog/Verilog/VHDL) agar optimal di Vivado dan Quartus: mode proyek vs non-proyek Tcl, manajemen hierarki, gaya reset/enable, serta penghindaran latch.</p>
  <details>
  <summary><h3>A. Mode Proyek (IDE/XPR & QPF) versus Mode Non-Proyek (Tcl Batch) untuk Reproduksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengelolaan desain berbasis GUI proyek dengan skrip Tcl deterministik yang ramah sistem kontrol versi (Git).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menyusun skrip Tcl Non-Project Mode di Vivado maupun `quartus_sh` di Quartus untuk CI/CD.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Vivado Project Mode (`.xpr`, manajemen run otomatis, mudah untuk eksplorasi) vs Non-Project Mode (`read_verilog`, `read_xdc`, `synth_design`, `write_checkpoint` berbasis RAM, bersih untuk Git & CI); alur skrip `quartus_map`, `quartus_fit`, `quartus_sta`, `quartus_asm` pada Quartus.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam Non-Project Mode, seluruh desain tetap berada di memori selama eksekusi skrip Tcl dan pengguna mengendalikan secara eksplisit kapan checkpoint `.dcp` disimpan, sehingga tidak ada berkas sampah tersembunyi di repositori.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan skrip reproduksibel: (1) simpan hanya berkas sumber RTL, XDC/SDC, XCI/IP, dan skrip pembangun `.tcl` di Git; (2) hindari menyimpan folder `.runs/` atau `db/` biner besar; (3) di Vivado gunakan `write_project_tcl` untuk mengekspor proyek IDE menjadi skrip bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skrip CI menjalankan `vivado -mode batch -source build.tcl` yang membaca sumber, menjalankan `synth_design`, menyimpan `post_synth.dcp`, dan mengekspor laporan timing otomatis. Latihan: Ubah daftar perintah GUI Vivado menjadi skrip Non-Project Mode 15 baris.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada manajemen proyek dan otomatisasi Tcl; detail perintah analisis timing dibahas di Bab 11–13.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja proyek bagi seluruh bab implementasi (Bab 9–19). (Sumber: AMD UG892 Design Flows Overview; Altera Quartus Prime Scripting Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh direktori biner `.runs/` dan `.cache/` berukuran ratusan megabyte ke Git hingga memicu konflik merge terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Hierarki RTL, Batas Register, dan Pemisahan Domain Clock</h3></summary>
  <p><strong>Catatan:</strong> Menata organisasi modul RTL agar selaras dengan batas fisik FPGA, mudah dioptimasi, dan bersih saat integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang hierarki modul dengan register di batas port dan satu domain clock per modul fungsional.</p>
  <h4>Poin bahasan</h4><p>Prinsip registrasi keluaran modul (registered outputs) agar jalur kritis tidak melintasi batas hierarki; isolasi modul berdasarkan domain clock (satu modul utama per clock, modul CDC terpisah); penempatan komponen I/O dan clocking di level puncak (top-level wrapper).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan *Registered Outputs*: setiap blok fungsional mendaftarkan seluruh sinyal keluarannya sebelum meninggalkan modul, sehingga delay antar-modul tidak terakumulasi oleh logika kombinasional berantai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist arsitektur RTL: (1) letakkan seluruh `IBUFDS`/`IOBUF`, `MMCM/PLL`, dan `BUFG` di modul top-level; (2) pisahkan modul sinkronizer CDC menjadi berkas tersendiri dengan penamaan eksplisit; (3) jaga agar setiap modul anak bekerja hanya pada satu clock tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul `uart_tx` dan `spi_master` dipisahkan dari modul `cdc_sync_pulse` sehingga file XDC dapat menargetkan seluruh sel di dalam `*cdc_sync*` secara seragam tanpa pengecualian bocor. Latihan: Refaktor modul top-level yang mencampur logika FSM dan instansiasi PLL agar bersih terpisah.</p>
  <h4>Batas Cakupan</h4><p>Membahas struktur organisasi RTL untuk FPGA; aturan penulisan FSM dan reset dibahas pada Subbab 8.C dan 8.D.</p>
  <h4>Keterkaitan</h4><p>Mendukung penerapan kendala XDC hierarkis pada Bab 11–12 dan rekonfigurasi parsial pada Bab 19. (Sumber: AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Mencampur logika dari tiga domain clock berbeda di dalam satu modul tunggal tanpa penandaan batas CDC.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Reset FPGA: Sinkron vs Asinkron, Polaritas, dan Tanpa Reset pada Datapath</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak jenis reset terhadap utilisasi slice, kecepatan clock, dan kemampuan inferensi blok keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan register mana yang memerlukan reset sinkron dan mana yang sebaiknya tanpa reset.</p>
  <h4>Poin bahasan</h4><p>Keunggulan arsitektur reset bawaan CRAM saat konfigurasi (GSR - Global Set/Reset); penalti reset asinkron terhadap packing control set dan pemakaian Hyperflex/SRL/DSP; masalah *Active-Low* vs *Active-High* (FPGA AMD mendukung active-high secara native pada slice); teknik reset bridge sinkronisasi pelepasan (*async assert, sync deassert*).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada FPGA AMD, port `SR` pada flip-flop slice bersifat **active-high** secara native. Penggunaan reset *active-low* (`rst_n`) memaksa inverter tambahan atau LUT pengubah logika jika tidak diinversi terpusat di top-level.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebijakan reset UltraFast: (1) batasi reset hanya pada *control path* (FSM, valid flags, pointer, register konfigurasi AXI); (2) hilangkan reset pada jalur datapath lebar (pipeline data, buffer SRL, register DSP `MREG`/`PREG`); (3) gunakan reset sinkron active-high untuk FPGA AMD, serta sinkronkan pelepasan reset eksternal melalui reset bridge 2-FF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghapus `if (rst)` dari pipeline video 64-bit 8-stage membebaskan ribuan flip-flop dari kendala control set dan memungkinkan inferensi `SRLC32E` yang hemat area. Latihan: Tulis modul `reset_bridge` dalam SystemVerilog yang menerima tombol reset eksternal asinkron active-low dan menghasilkan `sys_rst` sinkron active-high.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi reset di dalam FPGA; desain rangkaian power-on reset IC di PCB berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan packing slice (Bab 2), inferensi BRAM/DSP (Bab 4–5), dan Hyperflex (Bab 3). (Sumber: AMD UG949, Bab 3; Altera Design Recommendations.)</p>
  <h4>Kesalahan umum</h4><p>Menulis `if (!rst_n)` pada setiap `always_ff` di seluruh proyek termasuk jalur data, pipeline DSP, dan array memori.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Sinyal Kontrol (Reset vs Clock Enable) dan Penghindaran Latch</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan LUT akibat konflik prioritas kontrol dan menghilangkan latch tak disengaja dari blok kombinasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis blok `always_comb`/`always_ff` yang bebas latch dan sesuai urutan prioritas perangkat keras slice.</p>
  <h4>Poin bahasan</h4><p>Urutan prioritas keras di dalam slice/ALM (`SR` memiliki prioritas lebih tinggi daripada `CE` pada mayoritas FF); akibat jika RTL menulis `if (ce) if (rst)` terbalik (alat menyisipkan LUT mux di pin data `D`); penyebab munculnya latch pada `always @(*)` (cabang `if`/`case` tidak lengkap) dan bahaya timing loop-nya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika di RTL ditulis `if (ce) begin if (rst) q <= 0; else q <= d; end`, padahal perangkat keras slice mendahulukan `SR` atas `CE`, synthesizer harus membentuk logika `D_in = rst ? 0 : d` di sebuah LUT tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pengodean bersih: (1) selalu tempatkan pengecekan `rst` di cabang terluar `always_ff` sebelum `ce`; (2) gunakan `always_comb` di SystemVerilog dan beri nilai default di awal blok untuk seluruh sinyal keluaran agar tidak pernah terbentuk `LDCE` latch; (3) jalankan `report_methodology` / `Check Design` untuk memastikan nol latch tak terduga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok `case (state)` tanpa `default:` dan tanpa penugasan awal `next_out = 0;` menghasilkan peringatan `Synth 8-327: inferring latch for variable 'next_out'`. Latihan: Perbaiki potongan kode Verilog dengan prioritas `ce` di atas `rst` agar tidak memakan LUT ekstra.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada gaya pengodean RTL yang dapat disintesis untuk FPGA; fitur verifikasi testbench SystemVerilog dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug yang sering memicu error pada tahap timing dan DRC Bab 11–13. (Sumber: AMD UG901, Bab 4; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan `inferring latch` di log sintesis karena mengira perilaku simulasi behavioral sama dengan perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Pengodean Finite State Machine (FSM) dan Penanganan State Ilegal</h3></summary>
  <p><strong>Catatan:</strong> Memilih skema pengodean state yang tepat untuk jumlah state serta memastikan FSM aman dari kondisi macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan One-Hot, Binary, dan Gray encoding serta menerapkan atribut `FSM_ENCODING` dan `FSM_SAFE_STATE`.</p>
  <h4>Poin bahasan</h4><p>Kelebihan One-Hot (1 FF per state, logika next-state sederhana & cepat di fabric kaya-FF FPGA) untuk FSM $\le 32$ state; Binary/Sequential untuk FSM besar atau hemat FF; Gray untuk transisi berurutan atau lintas clock; proteksi terhadap bit-flip (SEU/CDC) dengan `FSM_SAFE_STATE` (Vivado) dan `safe_state_machine` (Quartus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengodean One-Hot untuk $N$ state, dibutuhkan $N$ flip-flop, tetapi logika dekode state saat ini cukup menguji 1 bit tunggal (fan-in kecil ke LUT), sedangkan Binary memakai $\lceil \log_2 N \rceil$ flip-flop dengan dekode $\lceil \log_2 N \rceil$ input.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain FSM aman: (1) gunakan `typedef enum logic` pada SystemVerilog agar terbaca jelas di waveform dan laporan sintesis; (2) biarkan synthesizer memilih `auto` atau paksa `(* fsm_encoding = "one_hot" *)` pada jalur cepat; (3) pada antarmuka kritis/eksternal, aktifkan `(* fsm_safe_state = "reset_state" *)` agar state ilegal otomatis pulih ke `IDLE`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FSM protokol AXI dengan 8 state dikodekan `one_hot` hanya memerlukan 1 LUT per bit kondisi cabang sehingga memenuhi timing $400\text{ MHz}$, jauh lebih cepat dari dekode binary 3-bit bertingkat. Latihan: Tulis enum SystemVerilog 5-state beserta atribut `fsm_safe_state` untuk kontroler memori.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada implementasi FSM di perangkat keras FPGA; teori automata formal dibahas pada mata kuliah sistem digital dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya pengodean RTL (Bab 8) ke kontrol sintesis (Bab 9). (Sumber: AMD UG901, Bab 2 & 4; Altera Design Recommendations.)</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan `default: state <= IDLE;` saja dengan harapan synthesizer otomatis melindungi state ilegal, padahal optimizer akan menghapus logika state tak terjangkau kecuali `safe_state` diaktifkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sintesis Logika FPGA: Inferensi Sumber Daya dan Strategi Optimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proses transformasi RTL menjadi netlist primitif FPGA di Vivado Synthesis dan Quartus Analysis & Synthesis: pemetaan teknologi, atribut kendali sintesis, retiming, duplikasi register, dan pemilihan strategi kompilasi.</p>
  <details>
  <summary><h3>A. Alur Internal Sintesis: Elaborasi, Optimasi RTL, dan Technology Mapping ke Primitif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tahapan yang dilalui kode RTL hingga menjadi jaring LUT, FF, CARRY, BRAM, dan DSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca log sintesis untuk melacak mengapa suatu struktur RTL dipetakan atau dioptimasi hilang.</p>
  <h4>Poin bahasan</h4><p>Tahap Parsing & Elaboration (resolusi parameter/generate); RTL Optimization (constant propagation, dead-code elimination, resource sharing); Technology Mapping ke primitif target (`LUT1..LUT6`, `FDRE`, `RAMB36E2`, `DSP48E2`); pemeriksaan laporan utilisasi pasca-sintesis.</p>
  <h4>Definisi &amp; notasi</h4><p>Technology Mapping (K-LUT mapping) mempartisi graf gerbang Boolean menjadi himpunan sub-graf masing-masing ber-input $\le K$ (mis. $K=6$) untuk meminimalkan jumlah LUT atau kedalaman level logika (*logic depth*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit log sintesis wajib: (1) periksa pesan `unconnected` atau `constant` yang berpotensi menghapus logika secara tidak sengaja akibat salah sambung port; (2) periksa `Info: Found ... RAM` dan `DSP` untuk memastikan inferensi blok keras berhasil; (3) bandingkan estimasi level logika terhadap target periode clock.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan ketik lebar port `data_in[7:0]` tersambung ke `data_in[0]` menyebabkan 7 bit atas terpotong oleh *dead-code elimination* saat sintesis. Latihan: Baca cuplikan log Vivado `Synth 8-3331` / `Synth 8-3332` dan temukan akar penyebab register yang terhapus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sintesis khusus arsitektur FPGA; algoritma dasar Boolean AIG/BDD pada sintesis ASIC telah dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8 dan mempersiapkan netlist untuk tahap implementasi Bab 10. (Sumber: AMD UG901, Bab 1–2; Altera Quartus Prime Compiler User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah membaca file log `runme.log` pasca-sintesis dan langsung melaju ke implementasi.</p>
  </details>
  <details>
  <summary><h3>B. Atribut Kendali Sintesis: `KEEP`, `DONT_TOUCH`, `MAX_FANOUT`, dan `MARK_DEBUG`</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan atribut RTL dan XDC/QSF untuk melindungi sinyal tertentu dari penghapusan atau penggabungan oleh optimizer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara tepat kapan memakai `KEEP`, `DONT_TOUCH`, `MAX_FANOUT`, dan `MARK_DEBUG` tanpa merusak kualitas optimasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan `KEEP` (menahan sinyal tetap ada melewati sintesis, boleh dioptimasi implementasi) vs `DONT_TOUCH` (mengunci sel/net melewati sintesis DAN implementasi, wajib untuk CDC/ring oscillator/anti-optimasi) vs `PRESERVE`/`NOREG` di Quartus; `MAX_FANOUT` untuk memaksa replikasi; `MARK_DEBUG` untuk ILA.</p>
  <h4>Definisi &amp; notasi</h4><p>`DONT_TOUCH` mencegah penggabungan maupun penghapusan selama seluruh alur sintesis dan `opt_design`, sehingga wajib dipasang pada register sinkronizer CDC agar tidak digabung dengan register lain atau diubah menjadi SRL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemakaian atribut: (1) gunakan `(* ASYNC_REG = "TRUE" *)` dan `DONT_TOUCH` hanya pada rantai register CDC; (2) terapkan `(* max_fanout = 64 *)` pada sinyal kontrol yang tidak boleh terlambat; (3) hindari menaruh `DONT_TOUCH` di level modul besar karena menghentikan seluruh optimasi lintas batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa `ASYNC_REG = "TRUE"`, Vivado `opt_design` dapat memadatkan dua flip-flop sinkronizer beruntun tanpa reset menjadi satu elemen `SRL16E`, yang menghancurkan proteksi metastabilitas. Latihan: Tulis deklarasi register sinkronizer 2-FF lengkap dengan atribut untuk Vivado dan Quartus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada atribut kendali netlist; konfigurasi lengkap modul ILA/SignalTap dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Kritis bagi keandalan CDC di Bab 12 dan penyisipan debug di Bab 16. (Sumber: AMD UG901, Bab 2; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Memasang `DONT_TOUCH` secara sembarangan pada modul besar sehingga optimasi logika mati dan frekuensi maksimum anjlok.</p>
  </details>
  <details>
  <summary><h3>C. Retiming, Register Duplication, dan Cross-Boundary Optimization</h3></summary>
  <p><strong>Catatan:</strong> Menggeser posisi register melewati logika kombinasional untuk menyeimbangkan delay antar-tahap pipeline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaktifkan retiming di Vivado/Quartus serta mengevaluasi kapan batas hierarki perlu dibuka atau dipertahankan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme forward & backward retiming; syarat agar register dapat di-retime (tidak terhubung `DONT_TOUCH`, reset seragam/tanpa reset); duplikasi register otomatis untuk mengurangi fanout dan panjang kabel; `-flatten_hierarchy` (`none`, `rebuilt`, `full`) di Vivado.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah pipeline memiliki dua tahap dengan delay $t_1 = 3{,}2\text{ ns}$ dan $t_2 = 0{,}8\text{ ns}$ pada target $T_{\text{clk}} = 2{,}0\text{ ns}$, retiming menggeser register pemisah ke arah tahap pertama sehingga menjadi $t_1' \approx 2{,}0\text{ ns}$ dan $t_2' \approx 2{,}0\text{ ns}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengaturan retiming & hierarki: (1) gunakan `-flatten_hierarchy rebuilt` sebagai default Vivado agar optimasi lintas-modul berjalan namun struktur hierarki dipulihkan untuk kemudahan debug dan penulisan XDC; (2) aktifkan `-retiming` (atau `Perform Register Retiming` di Quartus) pada desain DSP/pipelined yang timpang; (3) matikan cross-boundary optimization sementara hanya jika suatu modul sudah memenuhi timing dan perlu diisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaktifkan opsi `-retiming` pada blok enkripsi AES 10-round yang menumpuk logika S-Box di satu stage berhasil memangkas WNS dari $-0{,}45\text{ ns}$ menjadi $+0{,}12\text{ ns}$. Latihan: Jelaskan perbedaan efek `-flatten_hierarchy full` vs `rebuilt` terhadap penulisan path `get_cells` di file XDC.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada retiming dan hierarki di tahap sintesis; `phys_opt_design` pasca-placement dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip pipelining (Bab 8) dengan penutupan timing (Bab 13). (Sumber: AMD UG901, Bab 1; Altera Design Optimization User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memakai `-flatten_hierarchy full` lalu bingung mengapa seluruh nama instance hierarkis dalam skrip XDC tidak ditemukan.</p>
  </details>
  <details>
  <summary><h3>D. Resource Sharing vs Duplikasi untuk Kecepatan dan Area</h3></summary>
  <p><strong>Catatan:</strong> Mengatur trade-off antara berbagi operator mahal (pengali/pembagi) dengan menduplikasi logika untuk mengurangi routing detour.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengendalikan resource sharing dan mengevaluasi kapan duplikasi logika lebih menguntungkan daripada penghematan LUT.</p>
  <h4>Poin bahasan</h4><p>Cara kerja resource sharing (menggabungkan dua cabang `if/else` yang memakai pengali atau adder besar ke satu unit dengan multiplexer di input); biaya tambahan multiplexer di FPGA (sering kali lebih lambat daripada 2 adder terpisah); opsi `-resource_sharing` (`auto`, `on`, `off`).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada FPGA, sebuah LUT-6 sudah cukup murah sehingga menambahkan multiplexer 2:1 di depan adder kecil sering menambah 1 level logika tanpa menghemat area slice secara berarti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengambilan keputusan: (1) biarkan resource sharing aktif untuk blok besar seperti pembagi atau pengali bila DSP terbatas; (2) matikan resource sharing (`-resource_sharing off`) pada jalur berkecepatan tinggi bila multiplexer masukan menambah level logika kritis; (3) lakukan duplikasi blok jika satu sumber mengumpani dua sisi berjauhan di die.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada cabang `if (sel) y = a * b; else y = c * d;` di frekuensi $450\text{ MHz}$, berbagi 1 DSP memaksa multiplexer 18-bit di luar DSP yang gagal timing; menonaktifkan sharing memakai 2 DSP paralel dan lulus timing. Latihan: Analisis biaya LUT dari mux 32-bit vs 2 adder 32-bit terpisah.</p>
  <h4>Batas Cakupan</h4><p>Membahas optimasi tingkat RTL-sintesis; duplikasi berbasis lokasi fisik dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi optimasi jalur kritis pada Bab 13. (Sumber: AMD UG901, Bab 1; AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan resource sharing secara paksa pada jalur kritis dengan asumsi penghematan adder selalu mempercepat rangkaian.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Strategi dan Directive Sintesis pada Vivado dan Quartus Prime</h3></summary>
  <p><strong>Catatan:</strong> Memetakan direktif sintesis bawaan untuk skenario desain padat area, frekuensi tinggi, atau waktu kompilasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi sintesis yang sesuai kondisi proyek serta memahami mode sintesis Out-of-Context (OOC).</p>
  <h4>Poin bahasan</h4><p>Strategi Vivado (`Vivado Synthesis Defaults`, `Flow_PerfOptimized_high`, `Flow_AreaOptimized_high`, `Flow_RuntimeOptimized`); sintesis Out-of-Context (OOC) per IP untuk mempercepat kompilasi ulang; mode Quartus Optimization Technique (`Balanced`, `Speed`, `Area`).</p>
  <h4>Definisi &amp; notasi</h4><p>Mode **Out-of-Context (OOC)** mensintesis setiap IP core secara terpisah tanpa menyisipkan buffer I/O, lalu menyimpan hasilnya dalam `.dcp` sehingga IP yang tidak berubah tidak perlu disintesis ulang saat RTL pengguna dimodifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan strategi sintesis: (1) mulai dari `Default`/`Balanced` untuk baseline; (2) aktifkan OOC untuk seluruh IP besar (MIG, PCIe, Ethernet); (3) beralih ke `Flow_PerfOptimized_high` (mematikan `resource_sharing`, mengaktifkan `retiming`, membatasi `fsm_extraction` ke `one_hot`) hanya jika desain kekurangan margin timing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek dengan 4 IP AXI besar yang memakan waktu sintesis 25 menit terpangkas menjadi 4 menit per iterasi setelah mengaktifkan alur OOC pada IP Catalog. Latihan: Bandingkan pengaturan opsi `-directive` dan `-fanout_limit` antara `Flow_PerfOptimized_high` dan `Flow_AreaOptimized_high`.</p>
  <h4>Batas Cakupan</h4><p>Membahas strategi pada tahap sintesis; strategi implementasi/Fitter dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju implementasi fisik di Bab 10. (Sumber: AMD UG901, Bab 1; Altera Compiler User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu berjam-jam mensintesis ulang seluruh IP vendor setiap kali mengubah satu baris kode RTL pengguna karena tidak memakai OOC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Implementasi Fisik: Logic Optimization, Placement, dan Routing</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tahap implementasi fisik yang memetakan netlist ter-sintesis ke koordinat silikon spesifik FPGA: optimasi netlist pasca-sintesis, algoritma placement analitik, floorplanning terarah (Pblock/LogicLock), optimasi fisik, dan routing Pathfinder.</p>
  <details>
  <summary><h3>A. Optimasi Netlist dan Packing (`opt_design` / Quartus Fitter Plan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyederhanaan logika lintas-IP dan pengelompokan LUT+FF ke dalam slice/ALM sebelum penempatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengendalikan tahapan `opt_design` (sweep, propconst, remap, muxf_remap) untuk memperbaiki kepadatan netlist.</p>
  <h4>Poin bahasan</h4><p>Sub-fase `opt_design`: `sweep` (hapus sel tak terhubung), `propconst`, `bram_power_opt`, `remap` (gabung LUT seri), dan `ExploreWithRemap`; penutupan batas packing ke CLB/LAB; pentingnya melihat DRC sebelum placement.</p>
  <h4>Definisi &amp; notasi</h4><p>`opt_design` bekerja pada netlist gabungan lengkap (RTL + IP OOC), sehingga mampu menemukan redundansi dan penggabungan LUT lintas batas IP yang tidak terlihat saat sintesis OOC terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemeriksaan `opt_design`: (1) jalankan `opt_design` setelah membaca netlist dan XDC; (2) periksa jika ada peringatan DRC kritis tentang clock atau pin; (3) gunakan direktif `ExploreWithRemap` bila utilisasi LUT mendekati batas atau level logika berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah menggabungkan 3 IP AXI, `opt_design` memangkas 1.400 LUT redundant dari sinyal alamat konstan yang sebelumnya terkunci di dalam batas OOC masing-masing IP. Latihan: Jelaskan mengapa `opt_design` tidak boleh dilewati pada alur Non-Project Mode.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada optimasi netlist pra-placement di FPGA; optimasi sintesis RTL dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran sintesis (Bab 9) ke proses placement (Subbab 10.B). (Sumber: AMD UG904, Bab 2; Altera Compiler User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan `opt_design` menghapus register debug atau sinkronizer yang lupa diberi atribut `MARK_DEBUG` atau `DONT_TOUCH`.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Placement Analitik dan Penanganan Kongesti Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana placer FPGA menempatkan ratusan ribu sel sambil menyeimbangkan panjang kabel, timing, dan kepadatan pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca peta kongesti pasca-placement dan menyetel direktif `place_design` untuk menghindari bottleneck.</p>
  <h4>Poin bahasan</h4><p>Prinsip placement analitik berbasis gaya/kuadratik dan legalisasi ke situs CLB/BRAM/DSP; fungsi biaya berbasis slack timing dan perkiraan wirelength (HPWL); direktif Vivado (`Explore`, `ExtraNetDelay_high`, `AltSpreadLogic_high`, `SSI_SpreadLogic_high`) dan Quartus Fitter Effort.</p>
  <h4>Definisi &amp; notasi</h4><p>Half-Perimeter Wirelength (HPWL) untuk satu net dengan himpunan koordinat pin $\{(x_i, y_i)\}$ dirumuskan sebagai $\text{HPWL} = (\max x_i - \min x_i) + (\max y_i - \min y_i)$ dan menjadi proksi utama biaya routing saat placement.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyetelan placement saat kongesti muncul: (1) jalankan `report_design_analysis -congestion` pasca-placement; (2) jika Level Kongesti $\ge 5$ (hotspot merah), beralih ke direktif `AltSpreadLogic_high` untuk menyebarkan sel keluar dari area padat; (3) pada perangkat multi-SLR, aktifkan `SSI_SpreadLogic_high`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul crossbar switch 32-port memicu kongesti Level 6 di tengah die; mengganti direktif `place_design` ke `AltSpreadLogic_high` menyebarkan logika mux ke kolom tetangga sehingga router berhasil menuntaskan rute tanpa error. Latihan: Identifikasi arti nilai Level Kongesti 4 vs 6 pada laporan Vivado.</p>
  <h4>Batas Cakupan</h4><p>Membahas placement di atas grid tetap FPGA; placement standard-cell bebas di ASIC dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi optimasi fisik (Subbab 10.D) dan debugging kongesti (Bab 13). (Sumber: AMD UG904, Bab 3; AMD UG906, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan floorplanning manual ketat di seluruh desain sejak awal sehingga mengikat tangan placer analitik.</p>
  </details>
  <details>
  <summary><h3>C. Floorplanning Terarah: Pblock (Vivado) dan LogicLock Region (Quartus)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan floorplanning manual dibutuhkan (khususnya multi-SLR, DFX, atau isolasi IP I/O) dan cara menentukannya secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar wilayah Pblock/LogicLock dengan margin sumber daya memadai tanpa menciptakan kongesti buatan.</p>
  <h4>Poin bahasan</h4><p>Aturan dasar UG949: hindari floorplanning kecuali untuk (1) partisi SLR pada perangkat SSI, (2) modul DFX/Partial Reconfiguration, atau (3) mengisolasi logika cepat di dekat blok I/O/PCIe tertentu; metrik rasio utilisasi Pblock (maks $\sim 70\%$ LUT/FF); fitur `LogicLock` pada Quartus.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu Pblock yang baik harus mencakup kolom lengkap (CLB, BRAM, DSP) secara proporsional sehingga rasio kebutuhan sel terhadap kapasitas wilayah $U_{\text{Pblock}} \le 0{,}70$ guna memberi ruang router.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuatan Pblock aman: (1) cek kebutuhan LUT, FF, BRAM, DSP modul target; (2) gambar Pblock mencakup area dengan minimal $30\%$ kelonggaran sumber daya; (3) biarkan properti `SOFT` aktif kecuali untuk DFX atau batas SLR keras; (4) verifikasi tidak ada `clock` atau `reset` terjebak lintas batas buruk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memaksa modul berkebutuhan 40 BRAM masuk ke Pblock yang hanya memiliki 38 BRAM menyebabkan placement gagal langsung. Dengan melebarkan Pblock ke satu kolom BRAM tambahan ($60$ BRAM tersedia, utilisasi $67\%$), placement berhasil bersih. Latihan: Hitung dimensi minimal Pblock untuk modul 12.000 LUT dan 24 DSP pada kolom UltraScale.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada floorplanning terarah di FPGA; floorplanning makro/power grid ASIC dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan arsitektur SLR (Bab 1) dan kewajiban partisi DFX (Bab 19). (Sumber: AMD UG949, Bab 3 & 5; Altera Block-Based Design User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Membuat puluhan Pblock kecil rapat untuk setiap modul dengan keyakinan bahwa hal itu membantu tool, padahal justru memperburuk WNS dan kongesti.</p>
  </details>
  <details>
  <summary><h3>D. Physical Optimization (`phys_opt_design` & Quartus Fitter Retiming)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan transformasi fisik pasca-placement yang memanfaatkan koordinat nyata dan delay routing terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan iterasi `phys_opt_design` (fanout opt, placement opt, critical cell replication) untuk menutup slack negatif kecil.</p>
  <h4>Poin bahasan</h4><p>Perbedaan optimasi pra-placement (estimasi) vs `phys_opt_design` (berbasis koordinat nyata); transformasi utama: *high-fanout register replication* berbasis jarak fisik, *critical-cell placement optimization*, *register retiming* fisik, *BRAM/DSP register pulling*, dan *hold-fix*; opsi `AggressiveExplore` dan `phys_opt_design` pasca-routing.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasca-placement, tool mengetahui jarak fisik nyata antar pin. Jika satu register mengumpani dua kelompok sel terpisah sejauh 80 CLB, `phys_opt_design` mereplikasi register tersebut ke dua lokasi berdekatan untuk memangkas setengah delay kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerapan `phys_opt_design`: (1) selalu jalankan `phys_opt_design` setelah `place_design` bila WNS $< 0$ atau mendekati $0$; (2) jika setelah `route_design` masih tersisa pelanggaran kecil ($-0{,}15\text{ ns} < \text{WNS} < 0$), jalankan `phys_opt_design` pasca-routing; (3) evaluasi laporan perubahan WNS per sub-fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur dari register kontrol `valid_r` ke 180 sel di kuadran kiri dan kanan die memiliki WNS $-0{,}28\text{ ns}$; `phys_opt_design -directive AggressiveExplore` mereplikasi `valid_r` menjadi 4 salinan lokal dan mengubah WNS menjadi $+0{,}06\text{ ns}$. Latihan: Bandingkan efek `phys_opt_design` sebelum dan sesudah `route_design`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada optimasi fisik FPGA; ECO pasca-signoff ASIC dibahas di Buku 06 dan 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu senjata utama penutupan timing di Bab 13. (Sumber: AMD UG904, Bab 4; AMD UG906, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan `route_design` langsung setelah `place_design` yang memiliki banyak pelanggaran fanout tinggi tanpa menjalankan `phys_opt_design`.</p>
  </details>
  <details>
  <summary><h3>E. Algoritma Routing FPGA (Pathfinder) dan Perbaikan Hold Time Pasca-Rute</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara router FPGA menyelesaikan perebutan trek routing sekaligus memperbaiki pelanggaran hold time melalui penyisipan delay kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami iterasi *negotiated congestion* Pathfinder dan membedakan strategi routing setup vs hold.</p>
  <h4>Poin bahasan</h4><p>Algoritma **Pathfinder** (*Negotiated Congestion*): iterasi penalti biaya trek yang dipakai bersama hingga seluruh net memiliki jalur unik; perbaikan pelanggaran *hold time* otomatis oleh router dengan memanjangkan rute (*detour*) pada jalur cepat; direktif `route_design` (`Explore`, `NoTimingRelaxation`, `AggressiveExplore`).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya penggunaan simpul routing $n$ pada iterasi Pathfinder ke-$k$: $c_n = (b_n + h_n) \cdot p_n$, dengan $b_n$ biaya dasar (panjang/delay), $h_n$ penalti riwayat kongesti (*history cost*), dan $p_n$ penalti pemakaian bersama (*present congestion*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemantauan `route_design`: (1) cek jumlah iterasi konvergensi routing dan adanya *unrouted nets* atau *routing overlaps*; (2) jika router menghabiskan terlalu banyak waktu memperbaiki hold time (indikasi skew clock besar), perbaiki struktur clock sebelum menyalahkan router; (3) gunakan `Explore` jika WNS pasca-rute sedikit negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur antar dua register bertetangga pada clock berbeda memiliki hold violation $-0{,}12\text{ ns}$; router sengaja membelokkan sinyal melewati dua segmen `DOUBLE` tambahan untuk menambah delay data $+0{,}18\text{ ns}$ sehingga WHS menjadi $+0{,}06\text{ ns}$. Latihan: Jelaskan mengapa kegagalan `route_design` tidak konvergen hampir selalu berakar pada kongesti placement atau terlalu banyak clock domain di satu region.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme routing FPGA; detail routing metal layer ASIC dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian alur implementasi fisik sebelum memasuki bahasa kendala XDC/SDC pada Bab 11–12. (Sumber: Betz, Rose, & Marquardt, 1999, Bab 4; AMD UG904, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pesan `Hold fixing took excessive runtime` yang sebenarnya menandakan adanya skew clock tak terkendali akibat gated clock.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kendala Waktu FPGA (XDC dan SDC): Clock Utama dan Turunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan kendala waktu (Synopsys Design Constraints / Xilinx Design Constraints) khusus alur Vivado dan Quartus Prime: urutan pembacaan file kendala, pendefinisian primary clock, generated clock, clock groups, serta audit kelengkapan kendala.</p>
  <details>
  <summary><h3>A. Sintaks XDC dan SDC, Objek Netlist, dan Urutan Pembacaan Berkas Kendala</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara Vivado dan Quartus menafsirkan skrip Tcl kendala serta urutan prioritas eksekusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis perintah kueri objek (`get_ports`, `get_pins`, `get_clocks`, `get_cells`) yang tahan terhadap replikasi sintesis dan menata file XDC.</p>
  <h4>Poin bahasan</h4><p>Hubungan SDC standar dengan XDC (SDC + properti fisik Vivado seperti `PACKAGE_PIN`, `IOSTANDARD`); perbedaan urutan eksekusi `PROCESSING_ORDER` (`EARLY`, `NORMAL`, `LATE`) pada XDC vs pembacaan berurutan pada `.sdc` Quartus; penggunaan `set_property` dan `USED_IN` (`synthesis`, `implementation`).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam XDC/SDC, perintah kendala dievaluasi secara berurutan sebagai skrip Tcl; jika dua kendala menargetkan pasangan jalur yang sama, kendala dengan prioritas lebih spesifik atau dieksekusi lebih akhir akan menimpa sebelumnya. Penggunaan `-include_replicated_objects` pada `get_cells`/`get_pins` (Vivado UG903) menjaga sel hasil replikasi tetap tercakup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tata kelola berkas kendala: (1) pisahkan file `timing.xdc` (clock & exceptions) dari `physical.xdc` (pinout & I/O); (2) beri properti `PROCESSING_ORDER = LATE` pada XDC top-level yang merujuk ke clock yang dihasilkan oleh IP (seperti MMCM/PCIe) agar IP XDC `EARLY` berjalan lebih dulu; (3) hindari mencampur `create_clock` berulang di beberapa file.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perintah `set_false_path -from [get_cells -hierarchical *rx_reg -include_replicated_objects]` memastikan register yang direplikasi saat sintesis tetap masuk dalam pengecualian (UG903). Latihan: Urutkan eksekusi XDC antara IP Clocking Wizard (`EARLY`), `timing.xdc` (`NORMAL`), dan `cdc_waivers.xdc` (`LATE`).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme XDC Vivado dan SDC Quartus; dasar teori SDC generik dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sintaksis bagi Subbab 11.B–E dan seluruh Bab 12. (Sumber: AMD UG903, Bab 1–2; Altera Quartus Prime Timing Analyzer User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menulis `get_nets` untuk target clock atau pengecualian timing alih-alih `get_pins` atau `get_ports`, sehingga kendala gagal diterapkan setelah optimasi netlist.</p>
  </details>
  <details>
  <summary><h3>B. Mendefinisikan Primary Clock (`create_clock`) dan Virtual Clock</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik masuk clock eksternal dan clock referensi abstrak untuk antarmuka I/O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis perintah `create_clock` dan virtual clock dengan periode, duty cycle, serta jitter yang akurat.</p>
  <h4>Poin bahasan</h4><p>Sintaks `create_clock -period <T> -name <nama> -waveform {rise fall} [get_ports <port>]`; penggunaan `derive_clocks` (hanya sementara di Quartus, tidak dianjurkan untuk signoff) vs definisi manual; definisi virtual clock (`create_clock` tanpa objek fisik) untuk memodelkan osilator eksternal pada perangkat lawan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk clock dengan duty cycle $50\%$ dan periode $T$ (ns), `-waveform {0 T/2}` bersifat opsional; untuk clock tak simetris atau terinversi di luar FPGA, argumen `-waveform` wajib diisi eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan primary clock: (1) identifikasi seluruh pin masukan osilator/clock pada port top-level; (2) definisikan `create_clock` tepat pada port masukan fisik (atau pin masukan GT transceiver); (3) tambahkan `set_input_jitter` sesuai spesifikasi osilator; (4) hindari menaruh `create_clock` pada net internal kecuali untuk kasus sangat khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Masukan osilator diferensial `sys_clk_p` $200\text{ MHz}$ ($T = 5{,}000\text{ ns}$) dengan jitter peak-to-peak $50\text{ ps}$ dikendala dengan `create_clock -period 5.000 -name sys_clk [get_ports sys_clk_p]` dan `set_input_jitter sys_clk 0.050`. Latihan: Tulis `create_clock` untuk clock $125\text{ MHz}$ dengan duty cycle $40\%$.</p>
  <h4>Batas Cakupan</h4><p>Membahas primary clock dan virtual clock untuk Vivado/Quartus; kendala I/O yang memakai virtual clock dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal bagi seluruh pohon generated clock pada Subbab 11.C. (Sumber: AMD UG903, Bab 3; AMD UG949, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Membuat `create_clock` baru di keluaran MMCM/PLL yang menimpa hubungan fasa dengan clock sumbernya.</p>
  </details>
  <details>
  <summary><h3>C. Generated Clock (`create_generated_clock`) pada Pembagi dan MMCM/PLL</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan clock turunan yang dihasilkan secara internal oleh pembagi register, `BUFGCE_DIV`, atau MMCM/PLL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan generated clock otomatis dari IP (MMCM/PLL) dengan manual (`create_generated_clock`) pada pembagi logika atau clock forwarding.</p>
  <h4>Poin bahasan</h4><p>Peran `derive_pll_clocks` (Quartus) dan auto-generated clock dari IP Clocking Wizard (Vivado); sintaks `create_generated_clock -source <pin_sumber> -divide_by <N> -multiply_by <M> -invert <pin_tujuan>`; pemodelan clock forwarding (`ODDR`) ke pin output FPGA.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan `create_clock`, `create_generated_clock` mewarisi *latency* propagasi dan *jitter* dari clock induknya (`-source`), sehingga alat timing mampu menghitung skew antar-clock induk dan turunan secara akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan generated clock: (1) jangan membuat ulang `create_clock` pada keluaran MMCM/PLL—biarkan auto-generated clock IP bekerja; (2) bila membagi clock lewat flip-flop fabric atau meneruskan clock keluar lewat `ODDR`, wajib tambahkan `create_generated_clock` pada pin `Q` atau port output; (3) tentukan `-master_clock` bila beberapa clock melewati jalur yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembagi clock oleh 2 di flip-flop `div2_reg/Q` yang diumpankan dari `sys_clk` pada `div2_reg/C` dikendala dengan `create_generated_clock -name clk_div2 -source [get_pins div2_reg/C] -divide_by 2 [get_pins div2_reg/Q]`. Latihan: Tulis `create_generated_clock` untuk clock output `rgmii_txc` yang diteruskan oleh `ODDR` terinversi $180^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada generated clock di lingkungan Vivado dan Quartus; detail penutupan timing I/O source-synchronous dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur MMCM/BUFGCE_DIV (Bab 6) dengan graf timing (Bab 13). (Sumber: AMD UG903, Bab 3; Altera Timing Analyzer User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Lupa mendefinisikan `create_generated_clock` pada pin `Q` pembagi clock lokal sehingga seluruh logika hilir dilaporkan sebagai `no_clock`.</p>
  </details>
  <details>
  <summary><h3>D. Pengelompokan Clock (`set_clock_groups`): Asynchronous vs Physically/Logically Exclusive</h3></summary>
  <p><strong>Catatan:</strong> Memutus analisis jalur waktu antar-clock yang memang tidak memiliki hubungan fasa tetap atau tidak pernah aktif bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penggunaan `-asynchronous`, `-physically_exclusive`, dan `-logically_exclusive` secara aman tanpa menyembunyikan bug CDC.</p>
  <h4>Poin bahasan</h4><p>Dampak langsung `set_clock_groups -asynchronous` (mematikan pemeriksaan setup/hold antar dua grup clock di seluruh desain); bahaya menggunakannya secara global jika jalur CDC belum memiliki sinkronizer yang benar; penggunaan `-physically_exclusive` pada `BUFGMUX` (`I0` vs `I1`) dan `-logically_exclusive` pada clock yang tidak pernah berinteraksi.</p>
  <h4>Definisi &amp; notasi</h4><p>`set_clock_groups -asynchronous -group {clkA} -group {clkB}` setara dengan memasang `set_false_path` dua arah antara seluruh jalur dari `clkA` ke `clkB` dan sebaliknya, kecuali jalur yang memakai `set_max_delay -datapath_only` bila ditimpa dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman aman UG949: (1) **jangan** langsung menulis `set_clock_groups -asynchronous` secara global sebelum seluruh lintasan CDC terverifikasi memiliki sinkronizer atau FIFO; (2) lebih baik gunakan `set_max_delay -datapath_only` per modul CDC (dibahas di Bab 12) agar lintasan liar tanpa sinkronizer langsung ketahuan sebagai pelanggaran timing; (3) gunakan `-physically_exclusive` pada keluaran mux `BUFGMUX`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua clock `clk_100` dan `clk_125` masuk ke `BUFGMUX` `u_mux`; karena tidak mungkin kedua clock keluar bersamaan di pin `O`, berikan `set_clock_groups -physically_exclusive -group [get_clocks -of_objects [get_pins u_mux/I0]] -group [get_clocks -of_objects [get_pins u_mux/I1]]`. Latihan: Jelaskan risiko memasang `set_clock_groups -asynchronous` pada desain yang memiliki sinyal data 32-bit menyeberang tanpa FIFO.</p>
  <h4>Batas Cakupan</h4><p>Membahas perintah `set_clock_groups` dan implikasinya pada verifikasi CDC; desain rangkaian sinkronizer CDC dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang pengaman sebelum menulis pengecualian jalur CDC di Bab 12. (Sumber: AMD UG949, Bab 4; AMD UG903, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menjadikan `set_clock_groups -asynchronous` sebagai jalan pintas membersihkan seluruh pelanggaran timing inter-clock tanpa memeriksa apakah ada sinkronizer di RTL.</p>
  </details>
  <details>
  <summary><h3>E. Audit Kelengkapan Kendala (`check_timing`, `report_clock_interaction`, `report_methodology`)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi sebelum implementasi bahwa tidak ada endpoint tak terkendala, clock tanpa induk, atau konflik kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menuntaskan temuan `no_clock`, `unconstrained_internal_endpoints`, `no_input_delay`, dan `TIMING-*` DRC.</p>
  <h4>Poin bahasan</h4><p>Makna kategori `check_timing` di Vivado (`no_clock`, `constant_clock`, `unconstrained_internal_endpoints`, `no_input_delay`, `no_output_delay`, `multiple_clock`, `loops`); matriks `report_clock_interaction` (hijau/kuning/merah/oranye); pemeriksaan `report_methodology` (`TIMING-1` hingga `TIMING-24`, `XDCV-1`) serta `Report Unconstrained Paths` di Quartus.</p>
  <h4>Definisi &amp; notasi</h4><p>Status `no_clock = 0` dan `unconstrained_internal_endpoints = 0` pada `check_timing` merupakan syarat minimum agar analisis timing statis mewakili seluruh logika internal FPGA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baselining kendala (4 langkah UG949): (1) jalankan `check_timing` pasca-sintesis; (2) selesaikan semua `no_clock` dan `loops` terlebih dahulu; (3) periksa `report_clock_interaction` untuk memverifikasi setiap pasangan clock berstatus `Timed (Same Primary)` atau `User Ignored/Max Delay`; (4) audit `report_methodology` sebelum masuk ke placement.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `report_clock_interaction` menampilkan sel berwarna merah (`Timed (Unsafe)`) antara `clk_50` dan `clk_66`—menandakan kedua clock berasal dari osilator berbeda tanpa hubungan fasa integer dan tanpa pengecualian/CDC. Latihan: Klasifikasikan tindakan untuk temuan `TIMING-6` (No common primary clock) dan `TIMING-14` (LUT on clock tree).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit kendala di Vivado dan Quartus; teknik penutupan slack WNS/TNS dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebagai gerbang wajib sebelum melangkah ke kendala I/O & CDC di Bab 12. (Sumber: AMD UG949, Bab 4; AMD UG906, Bab 2–3.)</p>
  <h4>Kesalahan umum</h4><p>Langsung mengejar optimasi placement saat `check_timing` masih melaporkan ratusan endpoint tanpa clock atau tanpa input/output delay.</p>
  </details>
  <details>
  <summary><h3>F. Kendala XDC Terikat IP (`SCOPED_TO_REF`) dan Prioritas Penimpaan Antar-Berkas</h3></summary>
  <p><strong>Catatan:</strong> Mengelola interaksi antara berkas XDC bawaan vendor IP (seperti MIG, PCIe, Ethernet) dengan berkas kendala pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak sumber setiap kendala melalui `write_xdc` dan menimpa kendala IP secara aman tanpa memodifikasi berkas IP.</p>
  <h4>Poin bahasan</h4><p>Mekanisme `SCOPED_TO_REF` dan `SCOPED_TO_CELLS` pada IP XDC; cara melihat urutan evaluasi kendala aktual lewat `report_compile_order -constraints`; perintah `write_xdc -force merged.xdc` untuk mendebug urutan akhir seluruh kendala yang aktif di memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala berlabel `PROCESSING_ORDER = EARLY` dari IP dijalankan lebih dulu sebelum `NORMAL` (milik pengguna), sedangkan `LATE` berjalan paling akhir untuk menimpa atau melengkapi target yang bergantung pada objek bentukan IP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit bentrokan XDC IP vs Pengguna: (1) jalankan `report_compile_order -constraints` untuk melihat daftar seluruh XDC aktif; (2) jangan pernah mengedit file `.xdc` di dalam folder `.gen/` IP; (3) buat file `override.xdc` dengan `PROCESSING_ORDER = LATE` jika perlu menyesuaikan jitter atau grup clock IP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengguna ingin menggabungkan clock keluaran `clk_out1` dari IP Clocking Wizard (`EARLY`) ke `CLOCK_DELAY_GROUP` bersama clock lain; perintah ditempatkan di `late.xdc` (`PROCESSING_ORDER = LATE`) agar net `clk_out1` sudah terbentuk. Latihan: Jalankan `write_xdc` pada proyek uji dan identifikasi baris kendala yang berasal dari IP vs pengguna.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada manajemen prioritas XDC IP di Vivado dan SDC IP di Quartus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 11.A dan menjadi fondasi integrasi IP pada Bab 14. (Sumber: AMD UG903, Bab 2; AMD UG896.)</p>
  <h4>Kesalahan umum</h4><p>Mengedit langsung file XDC di dalam direktori IP hasil generasi yang akan hilang saat IP di-upgrade atau di-reset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kendala I/O, Pengecualian Timing, dan Clock Domain Crossing (CDC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kendala antarmuka pin eksternal (`set_input_delay` dan `set_output_delay`), pengecualian jalur (`set_multicycle_path`, `set_false_path`, `set_max_delay -datapath_only`), serta desain dan verifikasi sinkronizer Clock Domain Crossing (CDC).</p>
  <details>
  <summary><h3>A. Kendala Input/Output (`set_input_delay` & `set_output_delay`) System-Synchronous</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan delay perangkat eksternal dan jalur PCB relatif terhadap clock referensi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai `-max` dan `-min` untuk `set_input_delay` dan `set_output_delay` dari datasheet IC eksternal dan panjang jejak PCB.</p>
  <h4>Poin bahasan</h4><p>Topologi System-Synchronous (satu osilator PCB mengumpani FPGA dan IC eksternal secara bersamaan); parameter komponen eksternal ($t_{\text{CO,max/min}}$, $t_{\text{SU}}$, $t_{\text{H}}$) serta skew PCB ($t_{\text{board,data}}$, $t_{\text{board,clk}}$); penggunaan virtual clock sebagai clock peluncur/penangkap eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus kendala input: $\text{input\_delay}_{\max} = t_{\text{CO,max}} + t_{\text{board,data,max}} - t_{\text{board,clk,min}}$ dan $\text{input\_delay}_{\min} = t_{\text{CO,min}} + t_{\text{board,data,min}} - t_{\text{board,clk,max}}$. Rumus output: $\text{output\_delay}_{\max} = t_{\text{SU}} + t_{\text{board,data,max}} - t_{\text{board,clk,min}}$ dan $\text{output\_delay}_{\min} = -t_{\text{H}} + t_{\text{board,data,min}} - t_{\text{board,clk,max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendala I/O System-Synchronous: (1) definisikan virtual clock `vclk_ext` dengan periode sama dengan clock PCB; (2) hitung empat nilai ekstrem dari datasheet IC lawan dan estimasi PCB ($\pm 65\text{ ps/cm}$ pada FR4); (3) terapkan `set_input_delay` / `set_output_delay` terhadap `vclk_ext`; (4) untuk tombol/LED asinkron lambat, gunakan `set_false_path` dengan hati-hati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IC ADC memiliki $t_{\text{CO,max}} = 4{,}5\text{ ns}$, $t_{\text{CO,min}} = 1{,}5\text{ ns}$, skew jalur PCB $\pm 0{,}2\text{ ns}$; maka `set_input_delay -clock vclk -max 4.7 [get_ports adc_d*]` dan `-min 1.3`. Latihan: Hitung `set_output_delay -max` dan `-min` untuk DAC dengan $t_{\text{SU}} = 2{,}0\text{ ns}$, $t_{\text{H}} = 0{,}5\text{ ns}$, dan skew PCB nol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka SDR system-synchronous; antarmuka DDR dan source-synchronous dibahas pada Subbab 12.B.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan register IOB (Bab 7) dan virtual clock (Bab 11) secara langsung. (Sumber: AMD UG903, Bab 4; AMD UG949, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka positif untuk `set_output_delay -min` padahal rumus membutuhkan $-t_H$, sehingga kendala hold menjadi terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Antarmuka Source-Synchronous dan DDR (Center-Aligned vs Edge-Aligned)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kendala timing yang tepat ketika clock dikirim bersama data pada kabel paralel (seperti RGMII, LVDS ADC, atau QSPI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kendala `set_input_delay`/`set_output_delay` dengan opsi `-clock_fall` dan `-add_delay` untuk sinyal DDR.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Source-Synchronous (clock ikut berjalan bersama data dari pengirim) vs System-Synchronous; skema Edge-Aligned (clock berubah bersamaan data, butuh pergeseran $90^\circ$ via MMCM/IDELAY) vs Center-Aligned (clock berada di tengah jendela valid data); penggunaan `-clock_fall -add_delay` untuk tepi naik & turun DDR.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada antarmuka DDR, dalam satu periode clock $T$ terdapat 2 UI data masing-masing selebar $T/2$. Kendala wajib mendefinisikan keempat kasus: tepi naik (max/min) dan tepi turun (`-clock_fall -add_delay` max/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendala DDR Source-Synchronous: (1) definisikan `create_clock` pada port clock masukan (atau `create_generated_clock` pada port clock keluaran); (2) tentukan jendela ketidakpastian data (`DV_bre`, `DV_are`) dari datasheet; (3) terapkan `set_input_delay` untuk `rise` lalu tambahkan `fall` dengan `-clock_fall -add_delay`; (4) bila edge-aligned, geser fasa clock penangkap di MMCM sebesar $90^\circ$ atau tunda data lewat `IDELAY`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka RGMII RX $125\text{ MHz}$ ($T = 8\text{ ns}$, UI = $4\text{ ns}$) dengan data valid $1{,}2\text{ ns}$ sebelum dan $1{,}2\text{ ns}$ sesudah tepi clock center-aligned memiliki `-max 2.8` dan `-min 1.2` pada kedua tepi naik dan turun. Latihan: Tulis lengkap 4 baris perintah `set_input_delay` untuk bus DDR 4-bit edge-aligned dengan skew $\pm 0{,}3\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendala timing XDC/SDC antarmuka source-synchronous; kalibrasi dinamis per-bit dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 12.A dan terhubung ke analisis hold/setup DDR di Bab 13. (Sumber: AMD UG903, Bab 4; Altera Source-Synchronous Timing User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan opsi `-add_delay` pada perintah kedua (`-clock_fall`), sehingga kendala tepi naik tertimpa habis oleh tepi turun.</p>
  </details>
  <details>
  <summary><h3>C. Pengecualian Timing: `set_multicycle_path` (Setup & Hold) dan `set_false_path`</h3></summary>
  <p><strong>Catatan:</strong> Memberi kelonggaran waktu pada jalur yang secara arsitektural membutuhkan lebih dari 1 siklus clock atau tidak pernah disampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pasangan `-setup N` dan `-hold N-1` pada `set_multicycle_path` serta menghindari jebakan hold shift.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pergeseran tepi launch/capture saat `set_multicycle_path -setup N` diterapkan (secara default tepi hold ikut bergeser ke $N-1$, yang hampir selalu keliru!); aturan pasangan wajib `-hold (N-1)` untuk clock sama; perbedaan `set_false_path` untuk konfigurasi statis vs CDC.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua register pada clock yang sama dengan periode $T$ dan sinyal enable aktif setiap $N$ siklus: wajib menulis `set_multicycle_path N -setup -from ... -to ...` **dan** `set_multicycle_path [expr N-1] -hold -from ... -to ...` agar pemeriksaan hold tetap berada pada siklus ke-$0$ (bukan siklus ke-$(N-1)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman multicycle path: (1) pastikan logika RTL benar-benar menjamin data stabil selama $N$ siklus (ada clock enable pada tujuan); (2) selalu pasangkan perintah `-setup` dan `-hold`; (3) periksa `report_timing` untuk setup DAN hold setelah menerapkan multicycle guna memastikan tepi launch/capture sesuai niat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengali 3-siklus dari `regA` ke `regB` diberi `-setup 3` tanpa `-hold 2` memaksa router menyisipkan delay hampir $2T$ pada jalur data agar lolos hold pada siklus ke-2! Menambahkan `-hold 2` mengembalikan syarat hold ke $0\text{ ns}$. Latihan: Tentukan nilai `-hold` yang benar jika jalur melintasi dua clock rasio 1:3 (`clk_fast` $300\text{ MHz}$ ke `clk_slow` $100\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengecualian jalur sinkron (`multicycle`, `false_path`); pengecualian khusus CDC dibahas pada Subbab 12.D–E.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan analisis slack di Bab 13. (Sumber: AMD UG903, Bab 5; AMD UG949, Bab 4.)</p>
  <h4>Kesalahan umum</h4><p>Menulis `set_multicycle_path -setup 2` tanpa pasangan `-hold 1`, lalu heran melihat router gagal atau membuang ribuan resource untuk memperbaiki hold violation.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur Sinkronizer CDC: 2-FF/3-FF, Pulse Synchronizer, dan Perhitungan MTBF</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian sinkronizer yang andal untuk sinyal kontrol 1-bit yang melintasi batas clock asinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Mean Time Between Failures (MTBF) metastabilitas dan memilih topologi sinkronizer 1-bit yang tepat.</p>
  <h4>Poin bahasan</h4><p>Fenomena metastabilitas flip-flop saat melanggar jendela setup/hold; model eksponensial MTBF; sinkronizer level 2-FF dan 3-FF (untuk frekuensi tinggi $>300\text{ MHz}$); toggle/handshake pulse synchronizer untuk sinyal pulsa singkat lintas domain cepat-ke-lambat; atribut `ASYNC_REG = "TRUE"`.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan MTBF metastabilitas: $\text{MTBF} = \frac{e^{t_{\text{res}} / \tau}}{f_{\text{clk}} \cdot f_{\text{data}} \cdot T_0}$, dengan $t_{\text{res}}$ waktu resolusi yang tersisa di antara FF1 dan FF2, $\tau$ konstanta waktu resolusi FF silikon, dan $T_0$ lebar jendela metastabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas desain CDC 1-bit: (1) **selalu** registrasi sinyal di domain pengirim sebelum menyeberang (hindari kombinasi logika sebelum sinkronizer agar glitch tidak disampel); (2) pasang `(* ASYNC_REG = "TRUE" *)` pada rantai FF penerima agar placer meletakkannya di slice yang sama sehingga $t_{\text{res}}$ maksimal; (3) gunakan `xpm_cdc_single` / `xpm_cdc_pulse` bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada domain penerima $400\text{ MHz}$ ($T = 2{,}5\text{ ns}$), memakai 2-FF saja mungkin memberi $t_{\text{res}}$ terbatas jika routing ke FF2 panjang; memakai `ASYNC_REG = "TRUE"` dan 3-FF menaikkan MTBF hingga $> 10^{12}$ tahun. Latihan: Jelaskan mengapa mengirim bus 8-bit paralel melalui 8 buah sinkronizer 2-FF independen menyebabkan korupsi data (data coherency failure).</p>
  <h4>Batas Cakupan</h4><p>Membahas sinkronizer 1-bit dan dasar MTBF; transfer data multi-bit dibahas pada Subbab 12.E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan atribut `ASYNC_REG`/`DONT_TOUCH` dari Bab 9 menuju kendala `set_max_delay` pada Subbab 12.E. (Sumber: AMD UG949, Bab 3 & 4; AMD XPM CDC Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menyilangkan keluaran gerbang kombinasional langsung ke domain clock lain tanpa register peluncur terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Transfer Data Multi-Bit (FIFO Asinkron Gray-Code, Handshake) dan `set_max_delay -datapath_only`</h3></summary>
  <p><strong>Catatan:</strong> Menangani transfer bus data antar-domain clock asinkron secara aman beserta kendala XDC/SDC yang mengikatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang transfer multi-bit bebas korupsi data dan mengikatnya dengan `set_max_delay -datapath_only`.</p>
  <h4>Poin bahasan</h4><p>Mengapa kode biner gagal pada pointer FIFO asinkron (banyak bit berubah serentak) vs Gray-code (hanya 1 bit berubah per inkremen); sinkronisasi pointer baca/tulis 2-FF; protokol handshake `req`/`ack` (mux synchronizer); penggunaan `set_max_delay -datapath_only` atau `set_net_delay` (Quartus) untuk membatasi skew jalur Gray-code.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bus Gray-code atau jalur data yang disampel oleh handshake, batas maksimum delay jalur data tidak boleh melebihi 1 periode clock tercepat/pengirim: $t_{\text{datapath}} \le \min(T_{\text{src}}, T_{\text{dst}})$ (atau $T_{\text{src}}$ untuk Gray-code), dikendala dengan `set_max_delay -datapath_only <T_limit>`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi CDC multi-bit: (1) gunakan IP/makro terverifikasi (`xpm_fifo_async` / `DCFIFO` Quartus) untuk aliran data kontinu; (2) untuk bus statis/lambat, gunakan handshake `req/ack` atau `xpm_cdc_handshake`; (3) batasi seluruh jalur antar-domain di dalam modul CDC dengan `set_max_delay -datapath_only` (yang mengabaikan clock skew, aman untuk asinkron) serta `set_bus_skew` bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pointer Gray 10-bit pada FIFO asinkron antara $100\text{ MHz}$ dan $156{,}25\text{ MHz}$ dikendala dengan `set_max_delay -datapath_only 6.4 -from [get_cells *wr_ptr_gray_reg*] -to [get_cells *sync_wr_ptr_reg[0]*]` dan `set_bus_skew 6.4`. Latihan: Hitung mengapa tanpa `set_bus_skew` / `set_max_delay`, dua bit pointer Gray bisa tiba pada siklus berbeda dan terbaca salah.</p>
  <h4>Batas Cakupan</h4><p>Membahas teknik CDC multi-bit dan kendalanya di Vivado/Quartus; verifikasi formal CDC eksternal (seperti Questa CDC/SpyGlass) hanya disinggung sebagai alat bantu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11 dan 12 sebelum masuk ke analisis timing menyeluruh pada Bab 13. (Sumber: AMD UG903, Bab 5; AMD UG949, Bab 4; Altera Timing Analyzer User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memasang `set_false_path` pada pointer Gray-code FIFO asinkron sehingga router bebas memberi delay $25\text{ ns}$ pada satu bit dan $2\text{ ns}$ pada bit lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis Timing dan Teknik Penutupan Timing (Timing Closure)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metodologi sistematis mendiagnosis dan menutup pelanggaran timing pada FPGA melalui laporan Vivado Timing Summary dan Quartus Timing Analyzer: pembacaan metrik slack, dekomposisi delay, resolusi high fanout & kongesti, baselining, dan incremental implementation.</p>
  <details>
  <summary><h3>A. Membaca Laporan Timing Summary: WNS, TNS, WHS, THS, dan Pulse Width</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan metrik kesehatan timing utama serta membedah anatomi satu jalur kritis di Vivado dan Quartus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca `report_timing_summary` dan membedakan masalah setup, hold, recovery/removal, serta pulse width.</p>
  <h4>Poin bahasan</h4><p>Definisi Worst Negative Slack (WNS), Total Negative Slack (TNS), Number of Failing Endpoints (TNS Failing Endpoints), Worst Hold Slack (WHS), Total Hold Slack (THS), dan Worst Pulse Width Slack (WPWS); perbedaan jalur intra-clock vs inter-clock; pemeriksaan `Minimum Period` / `Max Skew` pada BRAM/DSP/MMCM.</p>
  <h4>Definisi &amp; notasi</h4><p>Slack Setup: $\text{Slack}_{\text{setup}} = \text{Required Time} - \text{Arrival Time} = (T_{\text{clk}} - t_{\text{unc}} - t_{\text{setup}} + t_{\text{skew}}) - (t_{\text{co}} + t_{\text{logic}} + t_{\text{net}})$. Desain dinyatakan lulus timing hanya jika $\text{WNS} \ge 0$, $\text{WHS} \ge 0$, dan $\text{WPWS} \ge 0$ di semua corner.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah triase laporan timing: (1) periksa `WPWS` dan `Pulse Width` terlebih dahulu (sering menandakan frekuensi melebihi batas datasheet BRAM/DSP); (2) periksa `WHS` pasca-routing (jika negatif, cek ketidakseimbangan clock); (3) urutkan domain clock dengan `WNS` terburuk dan fokus memperbaiki **WNS** tiap domain terlebih dahulu (UG949).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan menunjukkan `WNS = -0.340 ns`, `TNS = -42.5 ns`, `Failing Endpoints = 185`, dan `WPWS = +0.120 ns`; hampir seluruh 185 endpoint tersebut berasal dari satu jalur `control_fsm_reg` ber-fanout tinggi. Latihan: Bedah komponen `Logic Delay` vs `Net Delay` dari sebuah contoh laporan `report_timing`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi laporan timing Vivado dan Quartus; teori dasar DAG STA dan pustaka NLDM/CCS ASIC dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah diagnostik awal sebelum menerapkan teknik perbaikan pada Subbab 13.B–E. (Sumber: AMD UG906, Bab 3–4; AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Mengejar ratusan failing endpoints satu per satu tanpa menyadari bahwa 1 register sumber atau 1 constraint salah menyebabkan seluruh TNS tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi Jalur Kritis: Logic Levels, Net Delay, dan Optimasi RTL</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur kritis yang didominasi kedalaman logika dari jalur yang didominasi jarak routing fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan perbaikan spesifik berdasarkan rasio `Logic Delay` terhadap `Net Delay` dan jumlah `Logic Levels`.</p>
  <h4>Poin bahasan</h4><p>Panduan rasio sehat UG949: pada desain yang sehat, `Logic Delay` $\approx 40\text{--}50\%$ dan `Net Delay` $\approx 50\text{--}60\%$; batas wajar `Logic Levels` pada frekuensi target (mis. $\le 6\text{--}8$ level LUT pada $300\text{ MHz}$ UltraScale+); penggunaan `report_design_analysis -logic_level_distribution`.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika jumlah level logika $L_{\text{logic}}$ melampaui anggaran $\lfloor \frac{T_{\text{clk}} - t_{\text{margin}}}{t_{\text{LUT}} + t_{\text{net,avg}}} \rfloor$, maka tidak ada direktif place-and-route yang mampu menutup timing tanpa mengubah RTL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan berdasarkan akar masalah: (1) jika `Logic Levels` terlalu tinggi $\rightarrow$ pecah logika dengan pipelining di RTL, sederhanakan `if-else` bertingkat menjadi `case` paralel, atau pindahkan operasi aritmetika ke DSP/BRAM dengan `OREG`/`PREG`; (2) jika `Logic Levels` rendah (mis. 2) tetapi `Net Delay` $> 75\%$ $\rightarrow$ periksa jarak penempatan antar-SLR/BRAM, high fanout, atau kongesti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur dengan 14 level LUT pada target $333\text{ MHz}$ ($T = 3{,}0\text{ ns}$) memiliki `Logic Delay = 1.9 ns` dan `Net Delay = 2.4 ns` ($\text{WNS} = -1{,}3\text{ ns}$); memecahnya menjadi 2 tahap pipeline di RTL menurunkan level menjadi 7 per tahap dan menghasilkan $\text{WNS} = +0{,}25\text{ ns}$. Latihan: Tentukan diagnosis dari jalur dengan `Logic Levels = 1`, `Logic Delay = 0.18 ns`, dan `Net Delay = 2.85 ns`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis dan perbaikan RTL/mikroarsitektur; trik direktif tool dibahas pada Subbab 13.C dan 13.E.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pengetahuan arsitektur LUT/BRAM/DSP (Bab 2–5) dan metodologi RTL (Bab 8). (Sumber: AMD UG949, Bab 5; AMD UG906, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Mengulang-ulang `Explore` pada `place_design`/`route_design` selama berhari-hari ketika jalur kritis jelas memiliki 18 level logika LUT yang hanya bisa diselesaikan di RTL.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi High Fanout, Kongesti Routing, dan Skew Clock Antar-Region</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan hambatan fisik yang timbul akibat beban sinyal besar, kemacetan kanal routing, atau perbedaan kedatangan clock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan `CLOCK_DELAY_GROUP`, `USER_CLOCK_ROOT`, replikasi register, dan pengurangan `MUXF` untuk memulihkan slack.</p>
  <h4>Poin bahasan</h4><p>Teknik meredam net delay fisik: replikasi register manual/otomatis (`MAX_FANOUT`); menurunkan kongesti dengan menonaktifkan LUT combining (`-no_lc`) atau `MUXF` mapping; teknik menekan clock skew antar-clock turunan MMCM (`CLOCK_DELAY_GROUP` agar `BUFGCE` dan `BUFGCE_DIV` sejajar, `USER_CLOCK_ROOT` untuk memindahkan akar pohon clock ke tengah area beban).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada perangkat UltraScale+, dua clock turunan dari satu MMCM (`clk_1x` dan `clk_2x`) dapat memiliki *clock skew* hingga $300\text{--}500\text{ ps}$ jika `Clock Root`-nya ditempatkan di Clock Region berbeda; `CLOCK_DELAY_GROUP` menyamakan panjang jalur distribusinya hingga skew $< 60\text{ ps}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi fisik: (1) periksa `Clock Skew` pada jalur inter-clock di `report_timing`; bila $> 200\text{ ps}$ pada MMCM sama, kelompokkan net clock dengan `set_property CLOCK_DELAY_GROUP grp1 [get_nets ...]`; (2) bila `report_design_analysis` menunjukkan kongesti lokal $\ge 5$, nonaktifkan LUT combining sementara pada modul padat atau gunakan `AltSpreadLogic_high`; (3) replikasi register sumber ber-fanout tinggi yang terhubung ke Pblock/SLR berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur lintas `clk_125` ke `clk_250` dari MMCM yang sama gagal timing $-0{,}22\text{ ns}$ akibat `Clock Skew = 0.41 ns`; menambahkan `CLOCK_DELAY_GROUP` menurunkan skew menjadi $0{,}04\text{ ns}$ dan menghasilkan WNS $+0{,}15\text{ ns}$. Latihan: Analisis kapan `USER_CLOCK_ROOT` lebih efektif daripada membiarkan Vivado memilih akar clock otomatis.</p>
  <h4>Batas Cakupan</h4><p>Membahas teknik khusus arsitektur FPGA untuk skew dan kongesti; sintesis CTS ASIC berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep Horizontal Clock Spine (Bab 6) dan `phys_opt_design` (Bab 10). (Sumber: AMD UG949, Bab 5.)</p>
  <h4>Kesalahan umum</h4><p>Menghapus `set_clock_groups` pada clock sinkron yang seharusnya bisa ditutup timing-nya dengan `CLOCK_DELAY_GROUP`.</p>
  </details>
  <details>
  <summary><h3>D. Metodologi Baselining dan Evaluasi Bertahap di Sepanjang Alur Desain</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan disiplin pemeriksaan WNS sejak tahap sintesis agar masalah fundamental tidak terbawa hingga akhir routing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur baselining UG949 untuk mengisolasi apakah kegagalan berasal dari RTL, kendala, atau placer/router.</p>
  <h4>Poin bahasan</h4><p>Alur pemeriksaan WNS bertahap: Post-Synthesis (`synth_design`) $\rightarrow$ Post-Opt (`opt_design`) $\rightarrow$ Post-Place (`place_design`) $\rightarrow$ Post-PhysOpt (`phys_opt_design`) $\rightarrow$ Post-Route (`route_design`); ambang toleransi WNS per tahap (mis. pasca-sintesis tidak boleh lebih buruk dari $-15\%$ periode clock); menghindari *over-constraining* permanen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika WNS pasca-sintesis (yang memakai estimasi wireload ideal) sudah jauh negatif (misalnya $< -0{,}5\text{ ns}$ pada target $3\text{ ns}$), maka peluang place-and-route untuk menutup timing sangat kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baselining: (1) uji terlebih dahulu dengan kendala clock & MMCM murni tanpa floorplanning atau over-constraint; (2) perbaiki seluruh kegagalan > $15\%$ periode pada tahap sintesis di RTL; (3) hanya gunakan *over-constraining* sementara (`set_clock_uncertainty -setup 0.15`) saat `place_design` lalu kembalikan ke normal sebelum `route_design` jika perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tim desain menghabiskan waktu dengan `phys_opt_design`, padahal laporan `post_synth.dcp` sudah menunjukkan `WNS = -1.8 ns` akibat RAM tanpa `OREG`; perbaikan `OREG=1` di RTL langsung meluluskan sintesis dan implementasi. Latihan: Susun skrip Tcl yang mencetak tabel ringkasan WNS/TNS setelah setiap langkah kompilasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi manajemen alur kompilasi; penulisan skrip Tcl proyek dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyatukan evaluasi seluruh tahap dari Bab 9 hingga Bab 13. (Sumber: AMD UG949, Bab 4–5.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *over-constraint* tetap aktif hingga tahap signoff `route_design` sehingga memaksa router bekerja terlalu keras untuk margin palsu.</p>
  </details>
  <details>
  <summary><h3>E. Incremental Implementation dan QoR Suggestions (`report_qor_suggestions`)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat konvergensi iterasi akhir dan mempertahankan hasil routing yang hampir lulus pada desain besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan `read_checkpoint -incremental` (Vivado) dan Incremental Compilation (Quartus) serta mengekstrak saran QoR otomatis.</p>
  <h4>Poin bahasan</h4><p>Cara kerja Incremental Implementation (`High Reuse` vs `Timing Closure` mode): menggunakan kembali placement & routing dari checkpoint referensi berkualitas tinggi (`WNS >= -0.25 ns`) saat hanya ada perubahan kecil; fitur `report_qor_suggestions` (Vivado) dan *Design Space Explorer* / *Fast Forward* (Quartus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode Incremental `High Reuse`, bila $> 85\text{--}95\%$ sel tidak berubah, waktu implementasi turun hingga $2\text{--}4\times$ dan fluktuasi acak (*seed noise*) pada blok yang sudah lulus timing dapat ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi inkremental: (1) pilih checkpoint referensi dengan WNS terbaik (mendekati $0$ atau positif); (2) pastikan perubahan RTL/XDC bersifat minor; (3) jalankan `read_checkpoint -incremental ref_routed.dcp` sebelum `place_design`; (4) jalankan `report_qor_suggestions` untuk meninjau saran otomatis seperti penambahan `CLOCK_DELAY_GROUP` atau strategi direktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah desain 600K LUT mencapai WNS $-0{,}04\text{ ns}$ dalam 3 jam kompilasi, tim memperbaiki 1 jalur di RTL lalu menjalankan incremental flow dari checkpoint tersebut dan lulus timing dalam 35 menit. Latihan: Jelaskan mengapa checkpoint dengan `WNS = -1.5 ns` tidak layak dijadikan referensi incremental implementation.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fitur inkremental dan QoR advisor di Vivado/Quartus; partisi DFX dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian penutupan timing sebelum memasuki integrasi sistem IP & AXI pada Bab 14. (Sumber: AMD UG904, Bab 6; AMD UG949, Bab 5; Altera Compiler User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan incremental flow setelah melakukan perubahan besar pada top-level atau pinout sehingga hampir tidak ada sel yang bisa dipakai ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Integrasi IP Core, AXI4 Interconnect, dan Sistem Berbasis Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan sistem tingkat blok pada FPGA: Vivado IP Integrator dan Quartus Platform Designer, protokol bus AMBA AXI4/AXI4-Lite/AXI4-Stream, pengemasan custom IP, pengontrol memori DDR4 (MIG/EMIF), serta arsitektur SoC FPGA (PS–PL).</p>
  <details>
  <summary><h3>A. Vivado IP Integrator (Block Design) dan Quartus Platform Designer (Qsys)</h3></summary>
  <p><strong>Catatan:</strong> Mengotomatiskan penyambungan puluhan IP core, sinkronisasi clock/reset, dan pemetaan alamat memori melalui antarmuka grafis maupun Tcl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merakit sistem berbasis Block Design / Platform Designer dan mengekspornya secara bersih ke Git via skrip Tcl.</p>
  <h4>Poin bahasan</h4><p>Konsep antarmuka terbungkus (Bus Interface) vs sinyal kabel individual; propagasi otomatis parameter `FREQ_HZ`, `CLK_DOMAIN`, dan `PHASE` di IP Integrator; `Address Editor` untuk peta alamat memori; perintah `write_bd_tcl` (Vivado) dan `.qsys` (Quartus) untuk kontrol versi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan skematik Block Design (`.bd`) sebaiknya direkonstruksi lewat `write_bd_tcl` menjadi skrip `.tcl` ringan, bukan mengandalkan penyimpanan seluruh file biner hasil generasi `.bd`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perakitan sistem blok: (1) tambahkan IP sumber clock (`Clocking Wizard`/`IOPLL`) dan `Processor System Reset` terlebih dahulu; (2) hubungkan antarmuka AXI dengan `AXI SmartConnect` atau `Platform Designer Interconnect` untuk menangani perbedaan lebar data dan clock domain secara otomatis; (3) jalankan `Validate Design` (F6) untuk mengecek kesesuaian `FREQ_HZ` dan peta alamat; (4) hasilkan HDL Wrapper top-level.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `Validate Design` mendeteksi ketidakcocokan `FREQ_HZ` ($100\text{ MHz}$ vs $125\text{ MHz}$) antara blok DMA dan `SmartConnect`, mencegah kesalahan timing tersembunyi sebelum sintesis dimulai. Latihan: Bangun sistem Block Design minimal berisi `JTAG-to-AXI Master`, `AXI SmartConnect`, dan `AXI BRAM Controller` lalu ekspor dengan `write_bd_tcl`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada alat integrasi IP FPGA; perancangan protokol bus AXI4 dibahas pada Subbab 14.B.</p>
  <h4>Keterkaitan</h4><p>Menjadi wadah utama pengintegrasian IP kustom, DDR4, dan prosesor SoC pada Subbab 14.C–E. (Sumber: AMD UG994 Designing IP Subsystems Using IP Integrator; Altera Platform Designer User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengedit berkas RTL hasil generasi IP secara langsung di dalam folder `.gen/` yang akan tertimpa setiap kali IP di-generate ulang.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Bus AMBA AXI4, AXI4-Lite, dan AXI4-Stream pada FPGA</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga varian protokol AXI4 standar industri beserta aturan handshaking `VALID/READY` untuk menghindari deadlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih varian AXI4 yang tepat dan menulis logika handshaking `VALID`/`READY` yang mematuhi spesifikasi ARM AMBA.</p>
  <h4>Poin bahasan</h4><p>Lima kanal independen AXI4 Full (AW, W, B, AR, R) dengan *burst transfer* hingga 256 beat; AXI4-Lite (single-beat, untuk register kontrol/status); AXI4-Stream (`TDATA`, `TVALID`, `TREADY`, `TLAST`, `TKEEP`, tanpa alamat, untuk streaming video/DSP/jaringan); aturan dependensi `VALID` tidak boleh menunggu `READY`.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas handshaking AXI: sumber (`Master`) tidak boleh menunggu `READY` dari penerima sebelum menaikkan `VALID` (mencegah deadlock sirkular); transfer terjadi tepat pada tepi clock ketika `VALID && READY == 1`, dan `Master` dilarang menurunkan `VALID` atau mengubah payload sebelum transfer terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan varian & desain antarmuka: (1) gunakan AXI4-Lite untuk register CSR perangkat lunak ($32$-bit); (2) gunakan AXI4-Stream dengan `TLAST` untuk pipa pemrosesan DSP/kamera tanpa overhead alamat; (3) gunakan AXI4 Full + `AXI DMA` untuk memindahkan blok data besar ke DDR/HBM; (4) sisipkan `AXI Register Slice` bila jalur AXI melintasi batas SLR atau ber-fanout tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul akselerator FIR menerima sampel dari ADC via `AXI4-Stream` ($32$-bit, $250\text{ MHz}$), dikendalikan lewat `AXI4-Lite` ($50\text{ MHz}$), dan mengirim hasil ke `AXI DMA` untuk ditulis ke DDR4 lewat `AXI4 Full` ($128$-bit). Latihan: Gambarkan diagram waktu transfer burst 4-beat pada kanal Write (`AW`, `W`, `B`) ketika `WREADY` turun selama 1 siklus.</p>
  <h4>Batas Cakupan</h4><p>Membahas penggunaan protokol AXI4 pada desain IP FPGA; spesifikasi formal verifikasi UVVM/VIP AXI dibahas singkat di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem IP Integrator (Subbab 14.A) dengan pengemasan IP kustom (Subbab 14.C). (Sumber: ARM AMBA AXI4 Specification; AMD UG1037 AXI Reference Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menulis logika `assign m_axis_tvalid = m_axis_tready & data_available;` yang langsung memicu deadlock permanen ketika penerima menunggu `tvalid`.</p>
  </details>
  <details>
  <summary><h3>C. Pengemasan Custom IP (IP Packager / IP-XACT) dan Portabilitas</h3></summary>
  <p><strong>Catatan:</strong> Membungkus modul RTL kustom menjadi IP core berparameter lengkap dengan antarmuka bus, berkas XDC terikat, dan skrip GUI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengemas modul RTL menjadi IP reusable (`component.xml` / `_hw.tcl`) yang siap dipakai di Block Design/Platform Designer.</p>
  <h4>Poin bahasan</h4><p>Struktur berkas IP-XACT (`component.xml`) di Vivado dan `_hw.tcl` di Quartus; pengelompokan port menjadi Bus Interface (`AXI4`, `Clock`, `Reset`); penambahan parameter kustomisasi GUI; penyertaan berkas XDC khusus IP (`SCOPED_TO_REF`) untuk kendala CDC internal IP.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala XDC yang dikemas di dalam IP menggunakan properti `SCOPED_TO_REF` sehingga perintah `get_cells` di dalamnya otomatis berlaku relatif terhadap tiap instance IP tanpa bentrok nama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur Create and Package New IP: (1) pastikan modul top-level IP memakai penamaan port standar (`s_axi_*`, `m_axis_*`, `aclk`, `aresetn`); (2) jalankan IP Packager dan verifikasi pemetaan otomatis antarmuka bus; (3) tambahkan XDC `SCOPED_TO_REF` bila IP mengandung CDC internal; (4) uji IP dengan mensintesis dalam mode OOC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengemas filter FIR parametrik (lebar tap `NUM_TAPS` dapat diubah di GUI) dengan antarmuka `S_AXIS_DATA`, `M_AXIS_DATA`, dan `S_AXI_CTRL`, sehingga anggota tim lain cukup drag-and-drop di IP Integrator. Latihan: Tulis aturan `SCOPED_TO_REF` pada berkas XDC di dalam paket IP sinkronizer.</p>
  <h4>Batas Cakupan</h4><p>Membahas pengemasan IP lokal/tim; distribusi komersial IP terenkripsi IEEE 1735 hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Memudahkan integrasi desain modular yang dibahas di Bab 19 dan pengujian di Bab 15. (Sumber: AMD UG1118 Creating and Packaging Custom IP; Altera Platform Designer Component Creation.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai parameter `FREQ_HZ` tetap secara manual atau lupa mengasosiasikan port clock dengan antarmuka `S_AXI` saat mengemas IP.</p>
  </details>
  <details>
  <summary><h3>D. Pengontrol Memori Eksternal: MIG (AMD) dan EMIF (Intel) untuk DDR4/LPDDR4</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan IP pengontrol memori eksternal berkecepatan tinggi beserta aturan penempatan bank I/O dan kalibrasi PHY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bandwidth efektif DDR4, memetakan pinout byte-lane ke bank I/O, dan menghubungkan antarmuka user/AXI.</p>
  <h4>Poin bahasan</h4><p>Arsitektur MIG (Memory Interface Generator) dan EMIF (External Memory Interfaces): lapisan Controller + PHY keras (`XPIO`/`IOSSM`); aturan alokasi byte-group (DQ, DQS, DM/DBI, Address/Command) pada bank HP/I/O yang sama; proses kalibrasi write-leveling & read-leveling saat startup; efisiensi bandwidth akibat overhead refresh dan row-miss.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandwidth puncak teoretis DDR4: $BW_{\text{peak}} = f_{\text{data}} \times \frac{W_{\text{bus}}}{8}$ (byte/s), dengan $f_{\text{data}} = 2 \times f_{\text{mem\_clk}}$ (MT/s). Bandwidth efektif nyata berkisar $60\text{--}85\%$ bergantung pola akses berurutan vs acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist integrasi MIG/EMIF: (1) ikuti aturan penempatan byte-lane vendor secara ketat sebelum merancang PCB (gunakan Pin Planner / MIG Pinout Tool); (2) pastikan clock referensi sistem masuk ke pin GC di bank DDR4 yang sama; (3) tunggu sinyal `init_calib_complete` tinggi sebelum mengirim transaksi AXI; (4) optimalkan panjang burst AXI untuk meminimalkan row-conflict.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus DDR4-2400 lebar 64-bit memiliki $BW_{\text{peak}} = 2400\text{ MT/s} \times 8\text{ B} = 19{,}2\text{ GB/s}$; pada clock fabric $300\text{ MHz}$ dan lebar antarmuka AXI $512$-bit, laju transfer cocok sempurna ($300\text{ MHz} \times 64\text{ B} = 19{,}2\text{ GB/s}$). Latihan: Hitung lebar antarmuka AXI yang dibutuhkan pada $250\text{ MHz}$ untuk mengimbangi DDR4-2666 lebar 32-bit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi IP MIG/EMIF FPGA; detail protokol JEDEC DDR4 tingkat elektrika PCB dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan Bank I/O (Bab 7) dan AXI4 Full (Subbab 14.B). (Sumber: AMD PG150 UltraScale Architecture FPGAs Memory IP; Altera EMIF User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memencarkan pin DQ dan DQS dari satu byte-group ke dua Bank I/O berbeda di PCB, yang menyebabkan MIG gagal kompilasi secara total.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur SoC FPGA: Integrasi Processing System (PS) dan Programmable Logic (PL)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan subsistem prosesor ARM keras (Zynq-7000/UltraScale+ MPSoC atau Intel Agilex/Cyclone V SoC) dengan akselerator di fabric PL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih port AXI PS–PL yang sesuai (`GP`, `HP`, `ACP`, `HPC`) dan mengoordinasikan koherensi cache serta boot.</p>
  <h4>Poin bahasan</h4><p>Perbedaan jalur antarmuka PS–PL: `M_AXI_HPM` (PS mengendalikan register PL), `S_AXI_HP` (PL akses langsung ke DDR melalui memory controller), `S_AXI_HPC` / `ACP` (koherensi cache I/O dengan L2/CCI prosesor); interupsi `IRQ_F2P` dan reset `pl_resetn`; alur ekspor XSA (Vivado) ke Vitis/PetaLinux.</p>
  <h4>Definisi &amp; notasi</h4><p>Port `S_AXI_HP` (High-Performance) memberikan throughput tinggi langsung ke pengendali DDR4 tanpa membebani cache CPU (butuh *cache flush/invalidate* di software), sedangkan `S_AXI_HPC`/`ACP` menjaga koherensi cache otomatis dengan kapasitas bandwidth lebih terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain PS–PL: (1) aktifkan periferal dan konfigurasi clock/DDR PS pada Block Design; (2) pilih `HPM` untuk kontrol CSR akselerator dan `HP` atau `HPC` untuk DMA streaming; (3) ekspor Hardware Platform (`.xsa` di Vivado / `.sof`+handoff di Quartus); (4) pastikan logika PL tidak mengakses PS sebelum bitstream PL selesai dimuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akselerator konvolusi gambar di PL membaca frame $1080\text{p}$ lewat `AXI DMA` yang terhubung ke port `S_AXI_HP0` ($128$-bit) pada Zynq UltraScale+, sementara CPU Cortex-A53 mengatur parameter kernel lewat `M_AXI_HPM0_LPD`. Latihan: Bandingkan keuntungan dan overhead penggunaan `S_AXI_HP` vs `S_AXI_HPC` untuk transfer paket kecil berlatensi rendah.</p>
  <h4>Batas Cakupan</h4><p>Membahas antarmuka perangkat keras PS–PL di sisi FPGA; pemrograman driver kernel Linux atau bare-metal C di Vitis berada di luar cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum menguji sistem secara menyeluruh melalui simulasi (Bab 15) dan on-chip debug (Bab 16). (Sumber: AMD UG1085 Zynq UltraScale+ TRM; Altera SoC FPGA Overview.)</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan `Xil_DCacheInvalidateRange` di perangkat lunak saat memakai port non-koheren `S_AXI_HP`, sehingga CPU membaca data lama dari cache.</p>
  </details>
  <details>
  <summary><h3>F. Jaringan NoC (Network-on-Chip) dan Memori Bandwidth Tinggi (HBM) pada FPGA Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengenali arsitektur Network-on-Chip keras dan memori bertumpuk HBM2/HBM2E untuk mengatasi bottleneck routing AXI pada FPGA berkapasitas besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan harus memakai Hard NoC / HBM dibandingkan `AXI SmartConnect` dan DDR4 konvensional.</p>
  <h4>Poin bahasan</h4><p>Arsitektur Hard **AXI NoC** pada AMD Versal (menghubungkan PS, PL, DDR4/LPDDR5, dan PCIe lintas SLR berkecepatan $>1\text{ GHz}$ tanpa memakai LUT routing); integrasi **HBM2/HBM2E** (tumpukan 16–32 kanal pseudo-channel AXI dengan bandwidth agregat $>400\text{ GB/s}$) pada UltraScale+ HBM dan Intel Stratix 10 MX/Agilex.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandwidth agregat HBM2 8-Hi dengan 32 kanal pseudo-channel $64$-bit (2 tumpukan HBM2) pada $1800\text{ MT/s}$ mencapai $460{,}8\text{ GB/s}$—lebih dari $20\times$ lipat bandwidth 1 kanal DDR4-2400 tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip desain HBM/NoC: (1) seimbangkan akses baca/tulis ke banyak pseudo-channel secara paralel alih-alih menumpuk lalu lintas pada satu port; (2) manfaatkan *hardened switch* di dalam blok HBM bila beberapa master PL perlu mengakses bank berbeda; (3) gunakan NoC Compiler / Platform Designer untuk mengoptimalkan QoS jalur antar-SLR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akselerator grafis/AI berbasis sparse matrix yang terbatas oleh bandwidth memori DDR4 ($19\text{ GB/s}$) dipindahkan ke perangkat HBM dengan 8 master AXI paralel pada $400\text{ MHz}$, meningkatkan throughput efektif menjadi $160\text{ GB/s}$. Latihan: Hitung bandwidth per pseudo-channel pada konfigurasi HBM 32-port.</p>
  <h4>Batas Cakupan</h4><p>Membahas pengenalan arsitektur NoC dan HBM tingkat sistem FPGA; perancangan fisik interposer HBM berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 14.D tentang pengontrol memori DDR4 eksternal. (Sumber: AMD PG276 AXI High Bandwidth Memory Controller; AMD PG313 Versal NoC.)</p>
  <h4>Kesalahan umum</h4><p>Mengakses seluruh 8 GB ruang HBM hanya melalui 1 port AXI tunggal sehingga hanya memanfaatkan $1/16$ atau $1/32$ dari total bandwidth HBM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Simulasi Fungsional, Simulasi Timing, dan Verifikasi RTL-to-Gate</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi pra-implementasi dan pasca-implementasi menggunakan simulator Vivado XSIM, QuestaSim/ModelSim, atau Verilator: testbench self-checking SystemVerilog, simulasi IP/VIP AXI, simulasi timing SDF, serta analisis cakupan.</p>
  <details>
  <summary><h3>A. Testbench SystemVerilog Self-Checking dan Generator Stimulus Terkendala</h3></summary>
  <p><strong>Catatan:</strong> Membangun lingkungan simulasi otomatis yang memverifikasi kebenaran fungsional tanpa inspeksi gelombang manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis testbench SystemVerilog dengan scoreboard otomatis, assertion (`assert`), dan pemuatan berkas vektor uji.</p>
  <h4>Poin bahasan</h4><p>Struktur testbench modular (DUT, pembangkit clock/reset, driver stimulus, monitor keluaran, dan *golden reference scoreboard*); perbedaan `initial`/`forever` non-synthesizable vs RTL; penggunaan `$readmemh`/`$fopen` dan SystemVerilog Assertions (`assert property`) untuk mengecek protokol handshaking.</p>
  <h4>Definisi &amp; notasi</h4><p>Testbench *self-checking* membandingkan setiap keluaran DUT $y_{\text{DUT}}(t)$ terhadap model referensi emas $y_{\text{ref}}(t)$ dan secara otomatis melaporkan `PASS` atau `FAIL` beserta selisih waktu dan nilai, sehingga dapat dijalankan dalam regresi otomatis (CI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan testbench: (1) bangkitkan clock dan reset yang meniru urutan startup nyata (termasuk menunggu `LOCKED`); (2) buat task/prosedur pengirim transaksi acak dan kasus batas (overflow, backpressure `TREADY=0`, paket 1-beat); (3) tambahkan assertion pada protokol AXI/FIFO (mis. `full` tidak pernah ditulis); (4) jalankan simulasi batch via Tcl (`xsim` / `vsim -c`).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Testbench filter FIR membaca 10.000 sampel impuls dan chirp dari berkas teks, membandingkan hasil DUT fixed-point terhadap referensi Python/MATLAB dengan toleransi $\pm 1\text{ LSB}$, dan memicu `$fatal` jika selisih melampaui batas. Latihan: Tulis assertion SystemVerilog SVA yang memastikan `m_axis_tdata` tetap stabil saat `m_axis_tvalid && !m_axis_tready`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi fungsional modul FPGA dengan SystemVerilog; metodologi UVM skala penuh berada di luar cakupan utama.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang verifikasi pertama sebelum sintesis dan pemakaian VIP pada Subbab 15.B–C. (Sumber: AMD UG900 Logic Simulation User Guide; Altera Third-Party Simulation User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap desain benar hanya karena melihat 20 siklus pertama pada waveform GUI tanpa menguji kondisi backpressure atau skenario sudut.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi Behavioral vs Post-Synthesis Functional vs Post-Implementation Timing (SDF)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga tingkat akurasi simulasi dan memahami kapan simulasi beranotasi delay (SDF) diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan simulasi `post-synthesis` dan `post-implementation timing` di Vivado/Quartus untuk menangkap bug sintesis atau CDC.</p>
  <h4>Poin bahasan</h4><p>Perbandingan *Behavioral Simulation* (cepat, murni RTL), *Post-Synthesis Functional* (netlist primitif UNISIM tanpa delay, menguji kesalahan optimasi sintesis/`X`-propagation), dan *Post-Implementation Timing Simulation* (netlist ter-rute + berkas SDF *Standard Delay Format* beranotasi delay fisik per wire/LUT).</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas **SDF** (*Standard Delay Format*) menyisipkan delay riil minimum/tipikal/maksimum ($t_{\text{IOPATH}}$, $t_{\text{INTERCONNECT}}$) serta pemeriksaan `$setup`/`$hold` ke dalam primitif simulasi gate-level.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapan memakai simulasi tingkat lanjut: (1) gunakan Behavioral untuk 95% iterasi pengembangan harian; (2) jalankan Post-Synthesis Functional bila curiga ada *synthesis mismatch* (mis. inisialisasi atau `full_case` salah); (3) jalankan Post-Implementation Timing secara terarah pada modul antarmuka I/O kritis atau sinkronizer asinkron untuk memverifikasi perilaku metastabilitas/glitch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi behavioral berjalan mulus, tetapi Post-Synthesis Functional gagal dengan `X` di seluruh pipeline karena register datapath tidak diberi inisialisasi dan `GSR` simulasi selama $100\text{ ns}$ awal dilewati oleh testbench. Latihan: Jelaskan mengapa simulasi timing SDF untuk desain 500K LUT sangat lambat dan alternatif apa yang lebih efisien (STA + ILA).</p>
  <h4>Batas Cakupan</h4><p>Membahas alur simulasi bertingkat di Vivado (UG900) dan Quartus; detail pembuatan file SDF dari STA ASIC dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjembatani verifikasi RTL (Subbab 15.A) dengan hasil implementasi fisik (Bab 10 & 13). (Sumber: AMD UG900, Bab 2 & 5.)</p>
  <h4>Kesalahan umum</h4><p>Memulai simulasi gate-level FPGA pada $t = 0\text{ ns}$ tanpa menunggu pulsa *Global Set/Reset* (GSR) $100\text{ ns}$ pertama selesai.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi IP Core, Block Design, dan AXI Verification IP (VIP)</h3></summary>
  <p><strong>Catatan:</strong> Menguji subsistem berbasis Block Design dan IP vendor secara terpadu dengan BFM/VIP standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan pustaka simulasi IP (`compile_simlib`) dan memakai AXI VIP untuk mensimulasikan transaksi master/slave.</p>
  <h4>Poin bahasan</h4><p>Kompilasi pustaka primitif (`UNISIM`, `XPM`, `SECUREIP`) untuk simulator eksternal (Questa/ModelSim/VCS) via `compile_simlib`; alur simulasi Block Design (`generate_target simulation`); penggunaan **AXI Verification IP (VIP)** sebagai Master, Slave, atau Passthrough monitor dengan pengecekan protokol otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>AXI VIP bertindak sebagai *Bus Functional Model* (BFM) yang mampu membangkitkan transaksi burst acak, backpressure `READY` acak, sekaligus menjalankan ratusan aturan kepatuhan protokol AMBA AXI4 secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur simulasi sistem IP: (1) jika memakai simulator pihak ketiga, jalankan `compile_simlib` satu kali per versi Vivado/Quartus; (2) sisipkan `axi_vip` pada Block Design uji atau instansiasi di testbench; (3) impor paket VIP SystemVerilog dan jalankan API `start_master()`/`wr_burst()`; (4) periksa laporan pelanggaran protokol dari VIP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji kontroler DMA kustom dengan menghubungkan port `M_AXI` DUT ke `axi_vip` dalam mode Slave Memory Model, yang segera menangkap bug `WLAST` terlambat 1 siklus pada burst 16-beat. Latihan: Susun langkah menghubungkan `Zynq UltraScale+ VIP` untuk mensimulasikan transaksi akses register PL dari CPU.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penggunaan VIP bawaan vendor FPGA; pengembangan agen UVM dari nol berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi langsung sistem Block Design yang dirakit di Bab 14. (Sumber: AMD PG267 AXI Verification IP; AMD UG900, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba mensimulasikan IP terenkripsi atau transceiver GT tanpa menyertakan pustaka `SECUREIP` yang terkompilasi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Cakupan Kode (Code Coverage), Waveform, dan Pelacakan `X`-Propagation</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa menyeluruh testbench menguji setiap cabang RTL dan mencegah bug tersembunyi akibat nilai tak terdefinisi (`X`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaktifkan laporan code coverage di simulator serta mengidentifikasi sumber `X`-optimism atau `X`-pessimism.</p>
  <h4>Poin bahasan</h4><p>Metrik cakupan: Line/Statement coverage, Branch coverage, Condition coverage, Toggle coverage, dan FSM State/Transition coverage; bahaya `X`-optimism di Verilog (`if (sel)` saat `sel === 1'bx` masuk ke cabang `else` secara diam-diam di simulasi, padahal di silikon bisa ke `1` atau `0`); ekspor/analisis VCD/WDB.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan 100% baris (line coverage) tidak menjamin kebenaran fungsi bila *condition* atau *FSM transition coverage* masih rendah, atau bila testbench tidak memverifikasi keluaran (tidak ada scoreboard).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur peningkatan mutu verifikasi: (1) aktifkan opsi `-coverage` pada simulator atau gunakan Verilator/Questa untuk melacak cabang/state FSM yang tak pernah tersentuh; (2) gunakan `unique case` atau assertion `assert (!$isunknown(sel))` untuk membongkar `X`-optimism; (3) fokuskan kasus uji tambahan pada cabang error dan transisi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan FSM transition coverage menunjukkan transisi `ERROR -> RECOVER` bernilai $0\%$; setelah ditambahkan stimulus injeksi CRC error, ditemukan bahwa sinyal `done` lupa diturunkan saat pemulihan. Latihan: Tunjukkan bagaimana `if (en) q <= d;` menyembunyikan nilai `en = 1'bx` di simulasi Verilog standar.</p>
  <h4>Batas Cakupan</h4><p>Membahas cakupan kode dan `X`-propagation dalam konteks simulasi modul FPGA.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas testbench dari Subbab 15.A sebelum uji perangkat keras di Bab 16. (Sumber: AMD UG900; Sutherland, 2013/SystemVerilog X-optimism.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sinyal berwarna merah (`X`) pada waveform di tengah simulasi dengan alasan "nanti juga tertimpa di siklus berikutnya".</p>
  </details>
  <details>
  <summary><h3>E. Co-Simulation Perangkat Keras (HLS/MATLAB) dan Validasi Cepat dengan Verilator</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat verifikasi desain komputasi berat (DSP, pengolahan citra, akselerator) dengan simulator kompilasi C++ dan co-simulation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi penggunaan Verilator untuk regresi cepat RTL sintetis serta alur co-simulation C/C++ ke RTL.</p>
  <h4>Poin bahasan</h4><p>Mekanisme Verilator (mengompilasi RTL sintetis Verilog/SystemVerilog menjadi model C++ cycle-accurate berkecepatan $10\text{--}100\times$ lebih cepat dari event-driven simulator); alur C/RTL Co-Simulation pada Vitis HLS / Simulink HDL Coder untuk membandingkan model algoritmik dengan netlist RTL.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena Verilator bersifat *cycle-accurate* dan *2-state* (secara default tidak memodelkan `X`/`Z` maupun delay gate), ia sangat unggul untuk memverifikasi jutaan siklus pemrosesan citra/paket, namun tidak menggantikan simulasi 4-state atau timing SDF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur verifikasi cepat: (1) pisahkan modul RTL murni sintetis dari primitif vendor jika ingin diuji cepat di Verilator bersama testbench C++; (2) untuk desain berbasis HLS, jalankan `cosim_design` guna membandingkan keluaran RTL hasil generasi terhadap testbench C++ asli; (3) lanjutkan verifikasi akhir sistem penuh di XSIM/Questa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memverifikasi dekoder video $1080\text{p}$ selama 30 frame penuh ($> 60$ juta piksel) memakan waktu 4 jam di simulator event-driven biasa, tetapi selesai dalam 4 menit di Verilator C++. Latihan: Sebutkan jenis bug yang dapat lolos di Verilator 2-state namun tertangkap di simulator 4-state.</p>
  <h4>Batas Cakupan</h4><p>Membahas peran Verilator dan co-simulation dalam alur verifikasi FPGA; tutorial penulisan kode C++ Vitis HLS berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani verifikasi simulasi perangkat lunak (Bab 15) menuju pengamatan sinyal nyata di atas silikon FPGA (Bab 16). (Sumber: Verilator Documentation; AMD UG1399 Vitis HLS User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan Verilator 2-state saja tanpa menguji inisialisasi reset 4-state pada modul yang memakai IP vendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Debugging On-Chip: ILA, VIO, SignalTap, dan System Console</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik inspeksi sinyal internal secara real-time di atas perangkat keras FPGA melalui JTAG: Integrated Logic Analyzer (ILA), Virtual I/O (VIO), Quartus SignalTap II, penyisipan debug pasca-sintesis, serta Transceiver Toolkit / IBERT.</p>
  <details>
  <summary><h3>A. Arsitektur ILA (Vivado) dan SignalTap Logic Analyzer (Quartus)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara probe internal merekam sinyal pada kecepatan penuh sistem ke dalam memori BRAM/M20K sebelum dikirim melalui JTAG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan BRAM/M20K untuk buffer sampel ILA/SignalTap dan memilih lebar probe serta kedalaman rekaman yang efisien.</p>
  <h4>Poin bahasan</h4><p>Komponen internal ILA/SignalTap: *Debug Hub* (BSCAN JTAG), komparator trigger per probe, buffer melingkar (circular buffer) di BRAM/M20K, dan penanda *trigger position*; syarat mutlak: clock sampel ILA harus **free-running** (selalu aktif) saat JTAG berkomunikasi; berkas `.ltx` (Vivado) dan `.stp` (Quartus).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan memori buffer debug dalam bit: $M_{\text{dbg}} = W_{\text{probe}} \times D_{\text{sample}}$, sehingga jumlah blok `RAMB36E2` yang terpakai minimal $\approx \lceil W_{\text{probe}} / 72 \rceil \times \lceil D_{\text{sample}} / 512 \rceil$ (bergantung rasio aspek dan overhead kompresi RLE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan ILA/SignalTap yang aman: (1) pastikan clock yang disambungkan ke `clk` ILA tidak pernah berhenti atau di-gate (jika clock mati, Vivado Hardware Manager gagal mendeteksi core debug); (2) batasi lebar probe hanya pada sinyal kunci dan gunakan kedalaman $1024\text{--}4096$ sampel agar tidak menguras BRAM dan merusak timing; (3) aktifkan *Storage Qualification* untuk hanya merekam saat `valid == 1`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Merekam bus AXI4 $144$-bit selama $4.096$ siklus membutuhkan $144 \times 4096 = 589.824\text{ bit} \rightarrow 16$ blok `RAMB36E2`; dengan mengaktifkan *Storage Qualification* pada sinyal `tvalid && tready`, kedalaman $1.024$ sudah cukup menangkap 1.024 transfer bersih (hemat $75\%$ BRAM). Latihan: Hitung penghematan M20K jika lebar probe dikurangi dari 128 bit menjadi 64 bit pada kedalaman 8.192 sampel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada debugging sinyal digital internal di fabric FPGA; osiloskop eksternal dan logic analyzer PCB hanya sebagai pelengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemakaian BRAM (Bab 4) dengan validasi sistem nyata (Bab 20). (Sumber: AMD UG908 Programming and Debugging; Altera Quartus Prime Debug Tools User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan `clk` ILA ke clock keluaran transceiver atau clock yang baru menyala setelah perintah software, sehingga `Debug Hub` macet dan tidak muncul di Hardware Manager.</p>
  </details>
  <details>
  <summary><h3>B. Penyisipan Debug Pasca-Sintesis (`MARK_DEBUG`) dan `Set Up Debug` Wizard</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan probe ILA/SignalTap tanpa mengubah koneksi port modul atau mengulang desain RTL berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai atribut `(* mark_debug = "true" *)` di RTL serta skrip Tcl `create_debug_core` untuk menyisipkan ILA pasca-sintesis.</p>
  <h4>Poin bahasan</h4><p>Alur `MARK_DEBUG`: menandai net di RTL agar terlindungi selama sintesis, lalu membuka Synthesized Design dan menjalankan *Set Up Debug* Wizard untuk memilih domain clock dan membuat core `u_ila_0` di XDC (`connect_debug_port`); padanan Quartus *SignalTap Post-Fitting Node Finder* / Incremental ECO.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dengan instansiasi ILA langsung di RTL, alur `MARK_DEBUG` menjaga kode RTL tetap bersih untuk simulasi dan memungkinkan penambahan/pengurangan probe langsung di level netlist pasca-sintesis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyisipan pasca-sintesis: (1) pasang `(* mark_debug = "true" *)` pada sinyal yang ingin dipantau di RTL; (2) jalankan sintesis; (3) buka Synthesized Design $\rightarrow$ `Set Up Debug`, kelompokkan net berdasarkan clock domain yang sama (satu ILA per domain clock!); (4) simpan perubahan ke file `debug.xdc` terpisah sebelum implementasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh 1 sinyal dari `clk_100` dan 1 sinyal dari `clk_250` ke dalam satu ILA yang sama memicu kesalahan CDC dan pelanggaran timing parah; pemisahan otomatis oleh `Set Up Debug` membuat `u_ila_0` (`clk_100`) dan `u_ila_1` (`clk_250`). Latihan: Tulis skrip Tcl untuk menyisipkan `ila` ke net bertanda `MARK_DEBUG` tanpa GUI.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyisipan probe pasca-sintesis; debug pada desain DFX memerlukan konfigurasi `Debug Bridge` yang disinggung di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan atribut sintesis (Bab 9) dan pemisahan domain clock (Bab 11–12). (Sumber: AMD UG908, Bab 9–10; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Menaruh sinyal dari dua domain clock asinkron ke dalam satu core ILA tunggal, sehingga merusak timing closure seluruh proyek.</p>
  </details>
  <details>
  <summary><h3>C. Trigger Bertingkat, Cross-Triggering, dan Pengambilan Data Kondisi Anomali</h3></summary>
  <p><strong>Catatan:</strong> Menangkap bug intermiten yang hanya muncul setelah jutaan siklus atau saat kombinasi kejadian berurutan terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang *Trigger State Machine* di ILA/SignalTap dan menyinkronkan pemicu antar-core (`Cross-Trigger`).</p>
  <h4>Poin bahasan</h4><p>Konsep *Basic Trigger* (komparasi nilai/edge) vs *Advanced Trigger State Machine* (TSM) di Vivado dan *Power-Up Trigger* di SignalTap; pengaturan *Trigger Position* (mis. 10% sebelum trigger, 90% sesudah); mekanisme *Cross-Trigger* antara prosesor ARM PS (CoreSight) dan ILA di PL pada SoC FPGA.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan TSM 3-state, ILA dapat menunggu syarat bertingkat (misalnya `State 0: awvalid==1` $\rightarrow$ `State 1: tunggu 1024 siklus tanpa bvalid` $\rightarrow$ `Trigger`), sehingga bug *timeout* langka tertangkap tanpa membuang kapasitas memori.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur investigasi bug intermiten: (1) atur *Trigger Position* ke 50% untuk melihat kejadian sebelum dan sesudah error; (2) tulis skrip TSM untuk menangkap pola anomali (seperti `fifo_full && wr_en`); (3) pada SoC, hubungkan `TRIG_OUT` ILA ke interrupt/halt CPU agar state memori DDR tidak tertimpa saat bug terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket Ethernet korup sekali setiap 2 jam; dengan TSM yang memicu tepat saat `rx_crc_err == 1` dan merekam $512$ siklus *sebelum* trigger, ditemukan bahwa `rx_fifo` mengalami *underflow* 4 siklus sebelum akhir frame. Latihan: Tulis skrip TSM 2-state untuk memicu ILA hanya ketika `req` naik namun `ack` tidak turun dalam 32 siklus.</p>
  <h4>Batas Cakupan</h4><p>Membahas teknik pemicuan on-chip; pemrosesan offline file CSV hasil tangkapan ILA berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 16.A–B untuk penyelesaian masalah nyata di perangkat keras. (Sumber: AMD UG908, Bab 11; Altera SignalTap User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menaruh *Trigger Position* di indeks `0` sehingga seluruh kejadian penyebab error sebelum trigger tidak ikut terekam.</p>
  </details>
  <details>
  <summary><h3>D. Virtual I/O (VIO), JTAG-to-AXI Master, dan In-System Sources/Probes</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan sinyal kontrol, menyuntikkan reset, dan membaca/menulis register memori secara interaktif melalui JTAG tanpa menyentuh pin fisik papan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan VIO/ISSP dan JTAG-to-AXI untuk menguji subsistem secara terisolasi di atas papan sebelum driver software selesai.</p>
  <h4>Poin bahasan</h4><p>Fungsi Virtual Input/Output (`VIO` Vivado) dan *In-System Sources and Probes* (ISSP Quartus) untuk memaksa sinyal kontrol (`probe_out`) dan memantau status (`probe_in`); kekuatan **JTAG-to-AXI Master** (Vivado) dan **System Console** (Quartus) untuk melakukan read/write alamat AXI/Avalon langsung lewat Tcl.</p>
  <h4>Definisi &amp; notasi</h4><p>JTAG-to-AXI Master bertindak sebagai bus master AXI4/AXI4-Lite penuh yang dikendalikan dari Tcl Console (`create_hw_axi_txn`, `run_hw_axi`), memungkinkan pengujian IP memori atau register PL bahkan pada FPGA non-SoC tanpa prosesor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bring-up papan bertahap: (1) tempatkan `VIO` pada sinyal `reset_req` dan status `mmcm_locked` / `init_calib_complete`; (2) gunakan `JTAG-to-AXI` + `AXI SmartConnect` untuk menulis pola uji `0xDEADBEEF` ke register CSR dan DDR4 melalui skrip Tcl; (3) baca balik dan verifikasi sebelum menjalankan firmware CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat membawa papan baru, insinyur menjalankan perintah Tcl `create_hw_axi_txn rd_txn [get_hw_axis hw_axi_1] -address 40000000 -type read` via JTAG-to-AXI untuk memastikan jalur DDR4 MIG berfungsi tanpa menunggu image Linux boot. Latihan: Rancang skenario uji loop-back register memakai VIO + ILA.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendali dan injeksi stimulus via JTAG; pemrograman antarmuka UART/Ethernet pengguna berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi langsung bagi sistem AXI4 yang dibangun pada Bab 14. (Sumber: AMD UG908; Altera System Console User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan `VIO` terpasang di desain produksi akhir tanpa alasan, padahal VIO memakan sumber daya fabric dan dapat membuka celah kontrol JTAG.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Link Kecepatan Tinggi: IBERT (Eye Scan) dan Transceiver Toolkit</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesehatan tautan multi-gigabit (GTY/GTH/E-Tile) langsung di perangkat keras dengan PRBS dan pemindaian diagram mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan tes PRBS-31 dan membaca plot 2D Eye Scan untuk menyetel parameter equalizer PMA.</p>
  <h4>Poin bahasan</h4><p>Arsitektur IBERT (*Integrated Bit Error Ratio Tester*) di Vivado dan *Transceiver Toolkit* di Quartus; pembangkit dan pemeriksa pola PRBS-7/15/23/31; pemindaian 2D Eye Scan oleh sampler offset internal PMA (tanpa osiloskop mahal); penyetelan `TXDIFFSWING`, `TXPOSTCURSOR`, `TXPRECURSOR`, dan mode RX `LPM` vs `DFE`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mode *Decision Feedback Equalizer* (DFE), penerima membatalkan *Inter-Symbol Interference* (ISI) pasca-kursor secara adaptif pada saluran PCB berredaman tinggi (> 12–15 dB pada frekuensi Nyquist), sedangkan *Linear Power Mode* (LPM) lebih hemat daya untuk saluran pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kualifikasi link serial: (1) jalankan proyek IBERT/Transceiver Toolkit pada PCB baru sebelum mengintegrasikan IP protokol berat; (2) ukur BER dengan pola `PRBS-31` minimal selama beberapa menit ($>10^{12}$ bit tanpa error); (3) jalankan 2D Eye Scan dan lakukan sweep `TXPOSTCURSOR` serta `TXDIFFSWING` untuk memaksimalkan area mata terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tautan SFP+ $10{,}3125\text{ Gbps}$ menunjukkan error PRBS-31 sesekali dan Eye Scan menyempit secara vertikal; menaikkan `TXPOSTCURSOR` sebesar $3{,}5\text{ dB}$ dan mengaktifkan RX `DFE` melebarkan bukaan mata dari $0{,}28\text{ UI}$ menjadi $0{,}56\text{ UI}$ dengan BER $= 0$. Latihan: Jelaskan mengapa `PRBS-31` lebih berat menguji jalur PCB dan CDR daripada `PRBS-7`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengujian lapisan fisik transceiver menggunakan alat vendor FPGA; kepatuhan sertifikasi standar PCI-SIG/IEEE eksternal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan arsitektur PMA transceiver (Bab 7) ke pengukuran nyata di papan. (Sumber: AMD UG908, Bab 12–13; Altera Transceiver Toolkit User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menguji tautan $10\text{--}25\text{ Gbps}$ hanya dengan pola `PRBS-7` singkat lalu mengira saluran aman untuk lalu lintas data acak panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Daya, Manajemen Termal, dan Keandalan Perangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas estimasi dan optimasi konsumsi daya FPGA, desain anggaran termal agar suhu junction $T_J$ aman, serta mitigasi keandalan fisik terhadap Single-Event Upset (SEU) dan penuaan silikon.</p>
  <details>
  <summary><h3>A. Komponen Daya FPGA: Statis, Dinamis Fabric, Clock, I/O, dan Transceiver</h3></summary>
  <p><strong>Catatan:</strong> Memecah sumber konsumsi daya total FPGA agar optimasi tepat sasaran pada penyumbang terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi daya statis dan dinamis per subsistem serta memahami sensitivitas tegangan dan suhu.</p>
  <h4>Poin bahasan</h4><p>Daya Statis ($P_{\text{stat}}$, arus bocor sub-threshold yang naik eksponensial terhadap suhu $T_J$); Daya Dinamis ($P_{\text{din}} = \sum \alpha_i C_i V_{\text{int}}^2 f_i$) di fabric LUT/routing, jaringan clock, BRAM/DSP, I/O ($V_{\text{CCO}}$), dan transceiver MGT; peran *toggle rate* dan *static probability*.</p>
  <h4>Definisi &amp; notasi</h4><p>Total daya termal perangkat: $P_{\text{total}} = P_{\text{stat}}(T_J, V_{\text{int}}) + P_{\text{din,logic}} + P_{\text{din,clock}} + P_{\text{din,BRAM/DSP}} + P_{\text{din,IO}} + P_{\text{din,MGT}}$. Kenaikan suhu $T_J$ memicu umpan balik positif pada $P_{\text{stat}}$ (*thermal runaway* bila pendinginan gagal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit komponen daya: (1) identifikasi tiga blok penyumbang watt terbesar pada laporan daya; (2) periksa apakah jaringan clock dan transceiver mendominasi daya statis/dinamis; (3) pastikan regulator VRM papan mampu menyuplai arus puncak startup (*inrush/power-on current*) sekaligus beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain dengan 16 kanal GTY $25\text{ Gbps}$ mengonsumsi $11\text{ W}$ hanya di blok transceiver dan $4{,}5\text{ W}$ daya statis pada $T_J = 85^\circ\text{C}$, sementara logika 100K LUT hanya memakai $2{,}2\text{ W}$. Latihan: Hitung persentase perubahan daya dinamis inti jika $V_{\text{CCINT}}$ diturunkan dari $0{,}85\text{ V}$ ke $0{,}72\text{ V}$ (perangkat versi `-L` low-power).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemodelan daya di dalam FPGA; desain topologi regulator DC-DC buck converter PCB berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi teknik estimasi XPE/SAIF (Subbab 17.B) dan optimasi daya (Subbab 17.C). (Sumber: AMD UG907 Power Analysis and Optimization; Altera Power Analysis User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Merancang catu daya PCB hanya berdasarkan daya dinamis logika tanpa menghitung daya statis maksimum pada $T_J = 85\text{--}100^\circ\text{C}$ dan daya transceiver.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Pra-Implementasi (XPE/PTC) vs Analisis Pasca-Rute Berbasis SAIF/VCD</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan perkiraan daya yang akurat sebelum PCB dicetak dan memvalidasinya dengan aktivitas switching simulasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Xilinx Power Estimator (XPE) / Intel Power and Thermal Calculator (PTC) serta mengimpor berkas SAIF ke `report_power`.</p>
  <h4>Poin bahasan</h4><p>Penggunaan XPE/PTC pada tahap arsitektur (sebelum RTL selesai) dengan mengisi estimasi LUT, FF, BRAM, DSP, frekuensi, dan toggle rate; perbedaan analisis *vectorless* (default toggle rate $12{,}5\%$) vs simulasi bervektor (*Switching Activity Interchange Format* / `.saif` atau `.vcd`) pada `report_power` Vivado / `Power Analyzer` Quartus.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat keyakinan (*Confidence Level*) `report_power` hanya mencapai `High` apabila kendala fisik, frekuensi clock, dan aktivitas switching sinyal kunci terverifikasi melalui berkas `.saif` pasca-sintesis/implementasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis daya akurat: (1) isi XPE/PTC saat merancang anggaran VRM & heatsink PCB; (2) setelah implementasi, jalankan simulasi fungsional/timing dengan kasus beban terberat dan ekspor berkas `.saif`; (3) baca `.saif` lewat `read_saif` lalu jalankan `report_power`; (4) setel kondisi lingkungan (`Ambient Temp`, `Airflow`, `Heatsink Theta-JA`) sesuai casing aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Default *vectorless* $12{,}5\%$ melaporkan daya inti $3{,}8\text{ W}$, tetapi setelah memuat `.saif` beban pemrosesan citra aktual di mana bus DSP berganti tiap siklus ($\alpha \approx 45\%$), `report_power` terkoreksi menjadi $6{,}4\text{ W}$. Latihan: Jelaskan kapan `Static Probability = 0.5` dan `Toggle Rate = 100%` terjadi pada sinyal clock vs sinyal data acak.</p>
  <h4>Batas Cakupan</h4><p>Membahas alur estimasi dan analisis daya tool Vivado dan Quartus.</p>
  <h4>Keterkaitan</h4><p>Menggunakan simulasi Bab 15 untuk memproduksi berkas SAIF/VCD yang akurat. (Sumber: AMD UG907, Bab 2–3; AMD UG949, Bab 5; Altera PTC User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan angka *Confidence Level: Low* dengan asumsi toggle rate default $12{,}5\%$ untuk merancang sistem pendingin produk industri.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Optimasi Daya: `power_opt_design`, BRAM `NO_CHANGE`, dan Clock Gating</h3></summary>
  <p><strong>Catatan:</strong> Menekan disipasi daya dinamis tanpa mengorbankan performa timing pada modul yang tidak aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan optimasi daya otomatis (`power_opt_design`) dan modifikasi arsitektur RTL hemat daya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme `power_opt_design` (menyisipkan clock-enable otomatis pada register dan mematikan port BRAM yang tidak membaca/menulis); penggunaan `BUFGCE` untuk mematikan seluruh subsistem yang sedang idle; pemilihan `NO_CHANGE` dan `EN` gating pada BRAM/URAM; pemecahan memori dalam untuk menyeimbangkan daya vs frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengaktifkan sinyal `EN` (enable) pada BRAM hanya pada siklus baca/tulis nyata (alih-alih mengikat `EN = 1'b1` permanen) dapat memangkas konsumsi daya dinamis blok memori hingga $50\%\text{--}80\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penghematan daya: (1) ikat pin `EN` BRAM/URAM ke sinyal `valid_req` alih-alih konstan `1`; (2) gunakan mode `NO_CHANGE` pada BRAM bila data keluaran tidak perlu diperbarui saat menulis; (3) gunakan `BUFGCE` pada cabang modul besar yang memiliki mode tidur lama; (4) jalankan `power_opt_design` (atau `set_power_opt`) pada modul yang tidak kritis timing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pipeline radar dengan duty cycle aktif $20\%$, mematikan clock modul pemroses hilir menggunakan `BUFGCE` selama jeda $80\%$ memangkas daya inti sebesar $2{,}9\text{ W}$ dan menurunkan suhu die sebesar $11^\circ\text{C}$. Latihan: Analisis mengapa mengikat `EN = 1` pada 64 blok `URAM288` menyebabkan pemborosan daya signifikan meski alamat tidak berubah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada optimasi daya tingkat arsitektur dan implementasi FPGA.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kontrol `BUFGCE` (Bab 6) dan mode BRAM (Bab 4). (Sumber: AMD UG907, Bab 4; AMD UG949, Bab 3 & 5.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan `power_opt_design` secara agresif pada jalur berkecepatan tinggi yang margin WNS-nya sudah tipis tanpa mengecek ulang timing.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Termal, Impedansi Termal ($\theta_{JA}$, $\theta_{JC}$), dan Sistem Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu sambungan silikon ($T_J$) dari daya total dan karakteristik heatsink untuk mencegah pelanggaran batas operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi termal maksimum yang diizinkan dari heatsink dan aliran udara (LFM) agar $T_J \le T_{J,\max}$.</p>
  <h4>Poin bahasan</h4><p>Model jaringan resistansi termal: suhu lingkungan $T_A$, suhu kasus/top-package $T_C$, suhu junction $T_J$; parameter $\theta_{JA}$ (Junction-to-Ambient), $\theta_{JC}$ (Junction-to-Case), dan $\Psi_{JT}$; batas $T_{J,\max}$ Commercial ($85^\circ\text{C}$), Extended ($100^\circ\text{C}$), Industrial ($100^\circ\text{C}$), dan Military ($125^\circ\text{C}$); pemantauan on-chip via **SYSMON / XADC**.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan anggaran termal: $T_J = T_A + P_{\text{total}} \cdot \theta_{JA} = T_A + P_{\text{total}} \cdot (\theta_{JC} + \theta_{CS} + \theta_{SA})$, dengan $\theta_{CS}$ resistansi TIM (*thermal interface material*) dan $\theta_{SA}$ resistansi heatsink-ke-udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain termal: (1) tentukan $T_{A,\max}$ lingkungan operasi terburuk dan $T_{J,\max}$ sesuai speed/temp grade; (2) hitung $\theta_{JA,\text{req}} = (T_{J,\max} - T_{A,\max}) / P_{\text{total}}$; (3) pilih kombinasi heatsink + aliran udara (CFM/LFM) yang menghasilkan $\theta_{JA} < \theta_{JA,\text{req}}$ dengan margin keamanan $\ge 10^\circ\text{C}$; (4) aktifkan alarm over-temperature pada IP `SYSMON` (mematikan output/clock saat $T_J > 95^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FPGA Industrial ($T_{J,\max} = 100^\circ\text{C}$) bekerja pada $T_{A,\max} = 55^\circ\text{C}$ dengan $P_{\text{total}} = 15\text{ W}$ membutuhkan $\theta_{JA,\text{req}} = (100 - 55) / 15 = 3{,}0^\circ\text{C/W}$; dengan heatsink pasif biasa ($\theta_{JA} = 5{,}5^\circ\text{C/W}$), suhu naik ke $137{,}5^\circ\text{C}$ (gagal/rusak!), sehingga wajib memakai kipas atau heatsink berprofil lebih besar. Latihan: Hitung daya maksimum yang boleh didisipasikan jika $\theta_{JA} = 2{,}4^\circ\text{C/W}$, $T_A = 45^\circ\text{C}$, dan batas desain $T_J \le 85^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas perhitungan termal tingkat komponen FPGA dan pemantauan SYSMON; simulasi CFD mekanikal penuh berada di rumpun Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil analisis daya (Subbab 17.B) dengan keandalan fisik perangkat. (Sumber: AMD UG907; AMD UG580 UltraScale System Monitor.)</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu permukaan luar paket plastik/heatsink dengan termometer inframerah lalu menganggapnya sama dengan suhu junction silikon $T_J$.</p>
  </details>
  <details>
  <summary><h3>E. Keandalan Silikon: Mitigasi SEU pada CRAM, Scrubbing, dan Triple Modular Redundancy (TMR)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi FPGA berbasis SRAM dari pembalikan bit tak terduga (Single-Event Upset) akibat radiasi kosmik di ketinggian atau aplikasi misi-kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan SEU pada CRAM vs user FF/BRAM serta menerapkan mekanisme SEM IP scrubbing dan TMR.</p>
  <h4>Poin bahasan</h4><p>Dampak SEU pada bit konfigurasi CRAM (mengubah fungsi LUT atau mengacak koneksi routing secara permanen hingga dikonfigurasi ulang!) vs SEU pada flip-flop data; mekanisme deteksi CRC/ECC latar belakang pada frame konfigurasi; IP **Soft Error Mitigation (SEM)** untuk scrubbing & koreksi otomatis; arsitektur **Triple Modular Redundancy (TMR)** + voter.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada TMR penuh, satu modul logika digandakan menjadi 3 salinan independen $(A, B, C)$ dan digabungkan oleh *majority voter*: $Y = (A \land B) \lor (B \land C) \lor (A \land C)$, sehingga kegagalan tunggal di satu modul tidak merusak keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi keandalan misi-kritis: (1) aktifkan `POST_CRC` / *Readback CRC* untuk memantau integritas CRAM secara kontinu; (2) integrasikan IP `SEM` (AMD) atau *Fault Injection/EDAC* (Intel) untuk memperbaiki kesalahan bit tunggal CRAM tanpa menghentikan operasi; (3) terapkan TMR (disertai atribut `DONT_TOUCH` agar tidak dihapus optimizer!) pada FSM kritis dan register kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa `DONT_TOUCH` atau pembatasan sintesis, Vivado akan menganggap 3 salinan modul TMR sebagai logika identik dan menggabungkannya kembali menjadi 1 modul tunggal saat `opt_design`! Latihan: Hitung peningkatan utilisasi LUT/FF untuk modul kontrol yang dilindungi TMR penuh beserta *triplicated voter*.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada teknik mitigasi SEU dan reliabilitas di dalam FPGA; pengujian berkas radiasi akselerator (heavy-ion/proton) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat sel SRAM CRAM (Bab 1) dan fitur ECC/konfigurasi (Bab 18). (Sumber: AMD PG036 Soft Error Mitigation Controller; Kuon et al., 2008.)</p>
  <h4>Kesalahan umum</h4><p>Menulis rangkaian TMR di RTL tanpa memasang atribut `DONT_TOUCH`/`PRESERVE`, sehingga optimizer menghapus seluruh redundansi saat sintesis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Konfigurasi Perangkat, Bitstream, dan Keamanan Perangkat Keras</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tahap akhir kompilasi dan pemuatan perangkat lunak ke silikon: format berkas pemrograman, antarmuka konfigurasi papan (JTAG, QSPI, SelectMAP), enkripsi dan otentikasi bitstream, serta skema fallback multiboot.</p>
  <details>
  <summary><h3>A. Pembangkitan dan Format Berkas Konfigurasi (`.bit`, `.bin`, `.mcs` vs `.sof`, `.pof`, `.rbf`)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan fungsi tiap ekstensi berkas keluaran Vivado `write_bitstream` dan Quartus Assembler/Convert Programming Files.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan format berkas yang tepat untuk pemrograman volatil via JTAG maupun pemrograman Flash non-volatil.</p>
  <h4>Poin bahasan</h4><p>Format AMD Vivado: `.bit` (berisi header metadata + bitstream mentah untuk JTAG), `.bin` (biner mentah tanpa header, untuk pemuatan prosesor/ICAP/SPI), `.mcs` / `.prm` (Intel HEX untuk memprogram memori QSPI/BPI Flash); Format Intel Quartus: `.sof` (SRAM Object File), `.pof` (Programmer Object File untuk Flash), `.rbf` (Raw Binary File), `.jic` (JTAG Indirect Configuration).</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas `.mcs` menyertakan alamat memori dan checksum ASCII heksadesimal (ukuran $\sim 2{,}8\times$ lebih besar dari `.bin`), sedangkan `.bin`/`.rbf` merupakan aliran byte mentah yang dapat langsung dikirm ke pengontrol ICAP/SelectMAP atau QSPI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembangkitan file konfigurasi: (1) pastikan tidak ada pin tak terkendala (atau atur properti `BITSTREAM.GENERAL.COMPRESS TRUE` untuk mempercepat boot dan menghemat ruang Flash); (2) gunakan `write_bitstream` untuk `.bit`/`.bin`; (3) jalankan `write_cfgmem -format mcs -interface spix4` (Vivado) atau `Convert Programming Files` (Quartus) untuk membuat gambar Flash.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bitstream asli berukuran $18\text{ MB}$ untuk Kintex UltraScale+ menyusut menjadi $6{,}4\text{ MB}$ setelah mengaktifkan `BITSTREAM.GENERAL.COMPRESS TRUE`, sehingga muat dalam chip QSPI Flash $64\text{ Mbit}$ ($8\text{ MB}$) yang lebih murah. Latihan: Tulis perintah Tcl `write_cfgmem` untuk membuat file `.mcs` QSPI x4 berukuran $16\text{ MB}$ dari file `.bit`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada format dan kompresi bitstream Vivado/Quartus; struktur protokol JTAG IEEE 1149.1 tingkat bit dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi keluaran langsung setelah desain lulus timing pada Bab 13. (Sumber: AMD UG908, Bab 2–4; Altera Quartus Prime Programmer User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyalin file `.bit` mentah langsung ke memori QSPI Flash tanpa mengonversi byte-order/format ke `.mcs` atau `.bin`.</p>
  </details>
  <details>
  <summary><h3>B. Antarmuka Konfigurasi: JTAG, Master/Slave QSPI Flash, BPI, dan SelectMAP</h3></summary>
  <p><strong>Catatan:</strong> Memilih skema perangkat keras pemuatan bitstream dari memori non-volatil atau mikrokontroler eksternal ke FPGA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu boot pada berbagai lebar bus konfigurasi dan menetapkan pengaturan pin `MODE[2:0]`/`MSEL`.</p>
  <h4>Poin bahasan</h4><p>Mode *Master* (FPGA membangkitkan clock `CCLK` untuk membaca QSPI Flash x1/x4/x8 atau BPI paralel) vs *Slave* (mikrokontroler/CPU luar mendorong bitstream ke FPGA melalui Slave Serial atau SelectMAP 8/16/32-bit); mode JTAG untuk debugging; penyesuaian frekuensi `CONFIGRATE` dan `SPI_BUSWIDTH`.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu konfigurasi pendekatan: $T_{\text{cfg}} = \frac{\text{Ukuran Bitstream (bit)}}{f_{\text{CCLK}} \times W_{\text{bus}}}$, contohnya pada SelectMAP 32-bit di $100\text{ MHz}$ mencapai $3{,}2\text{ Gbps}$, ideal untuk memenuhi tenggat enumerasi PCIe ($\le 100\text{ ms}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist konfigurasi papan: (1) periksa pin `M[2:0]` (AMD) atau `MSEL` (Intel) sesuai skema boot PCB; (2) tambahkan properti XDC `BITSTREAM.CONFIG.SPI_BUSWIDTH 4` dan `BITSTREAM.CONFIG.CONFIGRATE 66` agar sesuai kemampuan chip QSPI Flash dan integritas sinyal PCB; (3) pastikan `CONFIG_VOLTAGE` dan `CFGBVS` disetel benar (1,8 V vs 2,5/3,3 V) guna menghindari kerusakan pin bank 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perangkat PCIe wajib siap dalam $< 100\text{ ms}$ setelah power-good agar terdeteksi BIOS host. Jika bitstream terkompresi $80\text{ Mbit}$ dimuat lewat QSPI x1 pada $3\text{ MHz}$ default ($26{,}6\text{ s}$), enumerasi gagal! Mengaktifkan QSPI x4 pada $85\text{ MHz}$ ($340\text{ Mbps}$) menurunkan waktu boot menjadi $\sim 235\text{ ms}$ (atau butuh Tandem Configuration / PCIe BPI x16). Latihan: Hitung `CONFIGRATE` dan lebar bus minimum untuk memuat $48\text{ Mbit}$ dalam $< 120\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas antarmuka konfigurasi FPGA; skema boot Linux U-Boot/FSBL pada SoC PS hanya disinggung sebagai integrasi sistem.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemilihan Flash pada Bab 1 dengan keandalan startup perangkat. (Sumber: AMD UG570 UltraScale Architecture Configuration; Altera Configuration User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Lupa mengatur `BITSTREAM.CONFIG.SPI_BUSWIDTH 4` di XDC sehingga FPGA melakukan boot sangat lambat dalam mode x1 meskipun PCB sudah memasang jalur x4.</p>
  </details>
  <details>
  <summary><h3>C. Keamanan Bitstream: Enkripsi AES-256, Otentikasi RSA/ECDSA, dan eFUSE/BBRAM</h3></summary>
  <p><strong>Catatan:</strong> Melindungi kekayaan intelektual (IP) desain dari penyalinan kloning, rekayasa balik, dan injeksi bitstream berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyimpanan kunci AES di BBRAM vs eFUSE serta memahami alur penandatanganan digital RSA/ECDSA.</p>
  <h4>Poin bahasan</h4><p>Ancaman keamanan FPGA (kloning Flash, manipulasi bitstream, serangan *side-channel* DPA); mekanisme enkripsi simetris **AES-256-GCM** (menjamin kerahasiaan DAN integritas terhadap modifikasi); otentikasi asimetris **RSA-2048 / ECDSA** (memastikan bitstream berasal dari vendor sah sebelum didekripsi); perbandingan penyimpanan kunci **eFUSE** (permanen sekali bakar) vs **BBRAM** (SRAM ber-baterai koin, mendukung zeroization).</p>
  <h4>Definisi &amp; notasi</h4><p>AES-256-GCM menggabungkan enkripsi aliran dengan *Authentication Tag*, sehingga setiap perubahan 1 bit di Flash eksternal otomatis menggagalkan verifikasi tag dan menggugurkan konfigurasi FPGA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengamanan produksi: (1) bangkitkan kunci AES `.nky` menggunakan generator acak sejati (TRNG); (2) uji bitstream terenkripsi terlebih dahulu memakai BBRAM pada unit prototipe sebelum membakar eFUSE permanen (karena kesalahan membakar eFUSE tidak dapat dibatalkan!); (3) aktifkan proteksi `JTAG_DISABLE` atau kunci baca-balik (`READBACK_DISABLE`) pada eFUSE kontrol untuk produksi massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembakaran kunci AES ke eFUSE tanpa menguji kompatibilitas endianness atau pembaruan kunci RSA terlebih dahulu dapat membuat chip FPGA tidak pernah bisa boot dengan bitstream baru (*bricked*). Latihan: Bandingkan skenario penggunaan BBRAM (pertahanan/militer butuh hapus-cepat saat tamper) vs eFUSE (elektronik komersial tanpa baterai).</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme keamanan bitstream perangkat keras FPGA; kriptografi jaringan tingkat aplikasi dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 18.A–B untuk kesiapan produksi komersial. (Sumber: AMD UG570; AMD XAPP1267 Using Encryption and Authentication; Altera Security User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan enkripsi AES saja tanpa otentikasi atau membiarkan port JTAG tetap terbuka penuh untuk readback konfigurasi.</p>
  </details>
  <details>
  <summary><h3>D. Skema Pembaruan Lapangan: Multiboot dan Fallback Golden Image</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perangkat FPGA tetap dapat melakukan boot dengan aman meskipun pembaruan firmware Flash di lapangan terputus di tengah jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tata letak memori Flash dua-partisi (Golden Image + Update Image) dengan mekanisme *Watchdog Fallback*.</p>
  <h4>Poin bahasan</h4><p>Konsep *Golden Image* (berada di alamat `0x0`, berisi header perintah `WBSTAR` / *Warm Boot Start Address* yang menunjuk ke alamat *Update Image*); mekanisme *Watchdog Timer* internal konfigurasi; alur *Fallback*: jika Update Image korup (gagal CRC atau timeout), FPGA otomatis kembali memuat Golden Image dari alamat `0x0`.</p>
  <h4>Definisi &amp; notasi</h4><p>Properti utama multiboot pada Vivado: `BITSTREAM.CONFIG.NEXT_CONFIG_ADDR` (alamat `WBSTAR` gambar pembaruan) dan `BITSTREAM.CONFIG.CONFIGFALLBACK ENABLE` (mengaktifkan lompatan kembali ke `0x0` saat gagal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi Multiboot aman: (1) tempatkan Golden Image yang sudah teruji penuh (termasuk pengontrol update QSPI via `STARTUPE3`) pada sektor `0x00000000` Flash dan proteksi sektor tersebut dari penulisan ulang; (2) tempatkan Update Image pada alamat atas (mis. `0x01000000`); (3) uji simulasi kegagalan dengan sengaja menghapus bagian tengah Update Image di Flash dan verifikasi FPGA kembali ke Golden Image.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat proses update jarak jauh via Ethernet terputus akibat mati listrik di 60% penulisan Flash, reboot berikutnya mendeteksi CRC mismatch pada alamat `0x01000000`, memicu `Fallback` ke `0x00000000`, sehingga perangkat tetap online dan siap menerima pengiriman ulang. Latihan: Hitung alamat offset sektor Flash untuk Golden dan Update Image pada bitstream $12\text{ MB}$ dengan ukuran sektor erase $64\text{ KB}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme Multiboot/Remote System Upgrade FPGA; protokol jaringan pengirim file pembaruan (TFTP/HTTP) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan antarmuka QSPI Flash (Subbab 18.B) dengan keandalan produk di lapangan. (Sumber: AMD UG570; AMD XAPP1247 MultiBoot with QSPI Flash; Altera Remote System Upgrade User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menimpa langsung sektor `0x0` Golden Image saat melakukan pembaruan firmware jarak jauh, sehingga gangguan listrik tunggal membuat papan mati total.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Konfigurasi, Startup Sequence, dan Pemecahan Masalah Boot Gagal</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kegagalan pemuatan bitstream di perangkat keras melalui sinyal pin status khusus (`DONE`, `INIT_B`, `CONF_DONE`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca register status `BOOT_STATUS` / `CONFIG_STATUS` via JTAG untuk mendiagnosis penyebab FPGA gagal `DONE`.</p>
  <h4>Poin bahasan</h4><p>Urutan pin startup FPGA AMD (`PROGRAM_B` $\rightarrow$ `INIT_B` low-to-high clear CRAM $\rightarrow$ transfer data $\rightarrow$ CRC check $\rightarrow$ `DONE` high $\rightarrow$ pelepasan GWE & GTS); padanan Intel (`nCONFIG`, `nSTATUS`, `CONF_DONE`, `INIT_DONE`); pembacaan register `STAT` dan `BOOTSTS` di Vivado Hardware Manager.</p>
  <h4>Definisi &amp; notasi</h4><p>Bit kesalahan spesifik pada register `STATUS` (seperti `CRC_ERROR`, `IDCODE_ERROR`, `HMAC_ERROR`, `WRAP_ERROR`) langsung menunjukkan apakah masalah berasal dari salah tipe chip, gangguan sinyal SPI, atau kunci enkripsi tidak cocok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur triase kegagalan boot Flash: (1) uji terlebih dahulu pemuatan `.bit` langsung via JTAG untuk memastikan perangkat lunak dan power rail inti sehat; (2) periksa `DONE` LED dan pin `INIT_B` (jika `INIT_B` tetap rendah setelah konfigurasi, terjadi CRC error); (3) baca `REGISTER.CONFIG_STATUS` melalui JTAG Hardware Manager; (4) turunkan `CONFIGRATE` sementara ke $3\text{ MHz}$ untuk menguji apakah sinyal `CCLK`/data SPI mengalami integritas buruk di PCB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FPGA gagal boot dari QSPI pada papan baru; JTAG `CONFIG_STATUS` menunjukkan `CRC_ERROR = 1` pada `CONFIGRATE = 66 MHz`, namun boot sukses saat diturunkan ke `33 MHz`—membuktikan jalur `CCLK` di PCB memiliki pantulan akibat ketiadaan resistor seri $33\,\Omega$. Latihan: Petakan arti kondisi `INIT_B = 1` dan `DONE = 0` pada akhir urutan konfigurasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnostik startup dan register status konfigurasi FPGA.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 sebelum memasuki fitur lanjut Rekonfigurasi Parsial Dinamis (Bab 19). (Sumber: AMD UG570, Bab 5–6; AMD UG908.)</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti chip FPGA atau QSPI Flash saat `DONE` gagal menyala tanpa membaca register `CONFIG_STATUS` melalui JTAG.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Rekonfigurasi Parsial Dinamis (DFX / Partial Reconfiguration) dan Desain Modular</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik mengubah sebagian fungsi logika di dalam FPGA secara dinamis sementara bagian lain tetap beroperasi tanpa henti: Dynamic Function eXchange (DFX) Vivado, Partial Reconfiguration Quartus, isolasi antarmuka, dan desain modular hierarkis.</p>
  <details>
  <summary><h3>A. Konsep Dasar DFX / Partial Reconfiguration: Partisi Statis vs Reconfigurable Partition (RP)</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur pemisahan desain menjadi bagian permanen (Static) dan wilayah yang dapat ditukar-tukar saat runtime (RP / Persona).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kasus penggunaan yang tepat untuk DFX dan memetakan hierarki modul Static vs Reconfigurable Module (RM).</p>
  <h4>Poin bahasan</h4><p>Terminologi AMD DFX (*Reconfigurable Partition* [RP], *Reconfigurable Module* [RM], *Static Logic*, *Partial Bitstream*) dan Intel PR (*PR Region*, *Persona*); keuntungan DFX (berbagi satu FPGA untuk banyak akselerator bergantian, mempercepat waktu boot PCIe dengan Tandem/DFX, pembaruan modul live tanpa memutus link jaringan).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu muat *Partial Bitstream* sebanding dengan proporsi frame konfigurasi wilayah RP: $T_{\text{partial}} \approx \frac{A_{\text{RP}}}{A_{\text{total}}} \cdot T_{\text{full}}$, sehingga modul RP berukuran $10\%$ die dapat ditukar dalam hitungan milidetik melalui ICAP/PCAP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perencanaan arsitektur DFX: (1) pastikan jumlah port antarmuka antara Static dan RP seminimal mungkin (idealnya dibungkus bus standar seperti `AXI4` atau `AXI4-Stream`); (2) letakkan seluruh MMCM, I/O pin, dan kontroler DDR4 di wilayah Static; (3) definisikan seluruh varian RM memiliki daftar port top-level yang 100% identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akselerator pemrosesan video menukar modul deteksi tepi (RM1) dengan modul enkripsi/kompresi (RM2) di dalam satu wilayah RP berukuran $25\%$ chip lewat `ICAPE3` dalam $18\text{ ms}$, sementara antarmuka PCIe dan pengontrol DDR4 di Static tetap terhubung ke host tanpa putus. Latihan: Tentukan blok mana yang harus masuk Static vs RP pada sistem SDR multi-standar (WiFi/5G).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsep dan arsitektur DFX/PR; perintah floorplanning Pblock dan isolasi dibahas pada Subbab 19.B–C.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemahaman bitstream (Bab 18) dan floorplanning Pblock (Bab 10). (Sumber: AMD UG909 Dynamic Function eXchange; Altera Partial Reconfiguration User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pin I/O fisik eksternal atau blok MMCM utama ke dalam *Reconfigurable Partition* sehingga seluruh papan terganggu saat rekonfigurasi.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Floorplanning Pblock DFX, Routing Containment, dan SNAPPING_MODE</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas fisik Pblock yang selaras dengan granuleritas frame konfigurasi silikon agar tidak merusak logika tetangga saat pemuatan bitstream parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar Pblock DFX dengan `SNAPPING_MODE = ON`, `RESET_AFTER_RECONFIG`, dan memverifikasi aturan DRC `HDPR`.</p>
  <h4>Poin bahasan</h4><p>Hubungan batas Pblock terhadap tinggi frame konfigurasi (1 Clock Region pada UltraScale+); properti wajib `SNAPPING_MODE = ON` (otomatis merapikan koordinat Pblock agar pas dengan batas frame fisik); `RESET_AFTER_RECONFIG = TRUE` (menginisialisasi ulang FF di RP setelah muat parsial); aturan `CONTAIN_ROUTING` untuk mencegah kabel Static dan RP saling melanggar wilayah terlarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada FPGA UltraScale/UltraScale+, satu *configuration frame* mencakup tinggi penuh 1 Clock Region (60 CLB). Jika Pblock DFX tidak sejajar batas frame, pemuatan bitstream parsial akan menimpa bit konfigurasi logika Static di sebelahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan Pblock DFX: (1) tandai modul RP dengan properti `HD.RECONFIGURABLE = TRUE`; (2) buat Pblock mencakup kebutuhan sumber daya RM terbesar ditambah margin $25\text{--}30\%$; (3) aktifkan `SNAPPING_MODE = ON` dan `RESET_AFTER_RECONFIG = TRUE`; (4) jalankan `report_drc -checks [get_drc_checks HDPR*]` sebelum implementasi konfigurasi kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuat Pblock DFX di tengah Clock Region setinggi hanya 30 CLB tanpa `SNAPPING_MODE = ON` memicu error DRC `HDPR-29`; mengaktifkan `SNAPPING_MODE` memperluasnya otomatis ke 60 CLB penuh dan meluluskan verifikasi frame. Latihan: Jelaskan fungsi `RESET_AFTER_RECONFIG` terhadap nilai awal register di dalam RM baru.</p>
  <h4>Batas Cakupan</h4><p>Membahas aturan fisik khusus Pblock DFX/PR di Vivado dan Quartus.</p>
  <h4>Keterkaitan</h4><p>Merupakan penerapan ketat dari teknik Pblock pada Bab 10. (Sumber: AMD UG909, Bab 3; Altera Partial Reconfiguration User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan logika Static yang sangat padat di sepanjang batas pinggir Pblock DFX hingga menghalangi jalur keluar-masuk *partition pins*.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Antarmuka, Decoupling Logic (`AXI Shutdown`/`DFX Decoupler`), dan Grayboxing</h3></summary>
  <p><strong>Catatan:</strong> Mencegah sinyal liar (glitch) dari wilayah yang sedang direkonfigurasi merusak status bus AXI4 atau FSM di wilayah Static.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang IP `DFX Decoupler` dan menjalankan prosedur rekonfigurasi aman (Quiesce $\rightarrow$ Decouple $\rightarrow$ Load $\rightarrow$ Reset $\rightarrow$ Couple).</p>
  <h4>Poin bahasan</h4><p>Bahaya transien elektrik dan sinyal mengambang di antarmuka RP saat frame konfigurasi sedang ditulis; fungsi IP **DFX Decoupler** (mengikat sinyal keluar ke nilai aman konstan seperti `TVALID = 0`, `AWVALID = 0` dan memutus masukan); penggunaan `AXI Shutdown Manager` agar transaksi AXI aktif selesai rapi sebelum isolasi; konsep *Graybox* (modul kosong minimal).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan 5 langkah wajib runtime DFX: (1) **Quiesce** (hentikan transaksi aktif & tunggu respons selesai); (2) **Decouple** (aktifkan isolasi gerbang antarmuka); (3) **Reconfigure** (kirim partial bitstream ke `ICAPE3`/PCAP/MCAP); (4) **Assert Reset** pada RM baru; (5) **Couple & Release Reset**.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi isolasi: (1) sisipkan `DFX Decoupler` di antara Static dan setiap antarmuka RP; (2) pastikan seluruh nilai default decoupled menjamin kondisi idle protokol (`valid=0`, `ready=0`); (3) kompilasi satu konfigurasi *Graybox* untuk memastikan wilayah RP bersih tanpa error sebelum menguji RM fungsional lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa `DFX Decoupler`, saat partial bitstream sedang dikirim lewat ICAP, pin `m_axis_tvalid` dari RP bergetar acak dan membuat `AXI DMA` di Static menulis data sampah ke DDR4 hingga sistem hang. Latihan: Tentukan nilai aman saat decoupled untuk sinyal `s_axi_arready`, `m_axi_awvalid`, dan `irq`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada isolasi antarmuka saat rekonfigurasi parsial dinamis; keamanan isolasi kriptografi *Isolation Design Flow* (IDF) disinggung sebagai perluasan konsep.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas protokol AXI4 (Bab 14) selama proses pembaruan bitstream (Bab 18). (Sumber: AMD UG909, Bab 2 & 5; AMD PG375 DFX Decoupler.)</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis partial bitstream ke ICAP saat transaksi AXI DMA ke wilayah RP masih berlangsung tanpa mengaktifkan *decoupler*.</p>
  </details>
  <details>
  <summary><h3>D. Alur Multi-Konfigurasi, Penguncian Static (`lock_design`), dan Verifikasi Timing Lintas-RM</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi dan mengunci hasil placement & routing bagian Static sehingga seluruh variasi Reconfigurable Module kompatibel secara biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur Tcl DFX (Konfigurasi 1 $\rightarrow$ `lock_design -level routing` $\rightarrow$ `pr_verify` $\rightarrow$ `write_bitstream -cell`).</p>
  <h4>Poin bahasan</h4><p>Alur implementasi berurutan DFX: mengimplementasikan Konfigurasi Awal (Static + RM1 terberat), menghapus sel RM1 (`update_design -cell ... -black_box`), mengunci seluruh Static (`lock_design -level routing`), memuat RM2 (`read_checkpoint -cell ...`), lalu menjalankan `opt_design`/`place_design`/`route_design` hanya di dalam Pblock RP; verifikasi akhir wajib dengan `pr_verify`.</p>
  <h4>Definisi &amp; notasi</h4><p>Perintah `pr_verify config1.dcp config2.dcp ...` memastikan bahwa seluruh placement, routing, dan posisi *partition pins* pada wilayah Static identik 100% di setiap berkas konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur Tcl kompilasi DFX: (1) pilih RM dengan utilisasi dan kerumitan timing tertinggi sebagai RM1 pada implementasi awal; (2) simpan `static_routed.dcp` setelah mengunci Static dengan `lock_design -level routing`; (3) terapkan skrip kompilasi untuk RM2, RM3, dst. di atas `static_routed.dcp`; (4) jalankan `pr_verify` sebelum menghasilkan partial bitstream.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilih RM kosong/kecil sebagai RM1 menyebabkan router menempatkan *partition pins* di sisi yang tidak optimal untuk RM2 yang besar; membangun RM2 terlebih dahulu sebagai referensi Static meluluskan timing seluruh RM. Latihan: Tuliskan urutan perintah Tcl dari `static_routed.dcp` hingga menghasilkan `rm2_partial.bit`.</p>
  <h4>Batas Cakupan</h4><p>Membahas alur kompilasi multi-konfigurasi Vivado DFX dan padanan Quartus PR Revisions.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep Non-Project Tcl Mode (Bab 8) dan Incremental Flow (Bab 13). (Sumber: AMD UG909, Bab 4; Altera Partial Reconfiguration User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menjalankan `pr_verify` sebelum menggabungkan partial bitstream dari dua sesi kompilasi berbeda, yang berisiko menyebabkan korsleting logika internal (contention).</p>
  </details>
  <details>
  <summary><h3>E. Desain Modular Hierarkis (Block-Based Design / Abstract Shell) untuk Tim Besar</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat waktu kompilasi tim paralel dengan memisahkan pembangunan blok statis dari pengembangan modul fungsional melalui Abstract Shell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan alur Block-Based / Abstract Shell untuk kolaborasi tim dan mempercepat iterasi desain multi-juta LUT.</p>
  <h4>Poin bahasan</h4><p>Konsep **Abstract Shell** di Vivado (menyimpan hanya antarmuka Static di sekitar Pblock RP tanpa seluruh isi proyek, memangkas ukuran checkpoint dan waktu kompilasi RM hingga $5\text{--}10\times$); *Block-Based Design* & *Design Partition* di Quartus Prime Pro untuk mempertahankan hasil timing per blok antar anggota tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada alur Abstract Shell, pengembang modul akselerator cukup menerima 1 berkas checkpoint kecil berisikan cangkang batas RP dan dapat mengompilasi serta menutup timing modulnya secara mandiri tanpa akses ke kode sumber Static penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerapan desain modular tim: (1) bekukan spesifikasi antarmuka top-level dan peta alamat terlebih dahulu; (2) bangun infrastruktur Static (PCIe/DDR4/Ethernet) dan hasilkan Abstract Shell untuk setiap slot akselerator; (3) masing-masing anggota tim menutup timing modulnya di dalam Abstract Shell; (4) integrasikan dan validasi dengan `pr_verify`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada FPGA Versal/UltraScale+ 2 juta LUT dengan waktu kompilasi penuh 6 jam, memakai Abstract Shell memungkinkan tim akselerator mengompilasi perubahan RTL dan menghasilkan partial bitstream dalam 18 menit. Latihan: Sebutkan syarat batas antarmuka agar sebuah modul layak dijadikan Design Partition terpisah.</p>
  <h4>Batas Cakupan</h4><p>Membahas alur desain modular dan Abstract Shell pada Vivado/Quartus; manajemen repositori Git dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian materi arsitektur & alur lanjut sebelum studi kasus terpadu di Bab 20. (Sumber: AMD UG909; Altera Block-Based Design User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengubah definisi port pada modul partisi secara sepihak tanpa menyinkronkan ulang Abstract Shell dengan tim Static.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Pipeline Desain FPGA End-to-End pada Vivado dan Quartus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Bab 1–19 ke dalam satu proyek nyata berkecepatan tinggi: sistem akuisisi sinyal ADC LVDS, pemrosesan filter FIR DSP, dan transfer DMA AXI4-Stream ke DDR4/Host.</p>
  <details>
  <summary><h3>A. Spesifikasi Sistem, Anggaran Sumber Daya, dan Pemilihan Perangkat Target</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kebutuhan fungsional, throughput data, dan memetakan sumber daya perangkat keras sebelum menulis satu baris kode pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun anggaran sumber daya (LUT, FF, BRAM, DSP, I/O Bank, Daya) dari spesifikasi sistem akuisisi dan pemrosesan sinyal.</p>
  <h4>Poin bahasan</h4><p>Studi kasus terpadu: Sistem Akuisisi & Filter Digital 4-Kanal ($f_s = 250\text{ MSPS}$ per kanal, data 16-bit DDR LVDS, total bandwidth masuk $2\text{ GB/s}$), filter FIR simetris 64-tap per kanal pada $250\text{ MHz}$, pengemasan paket AXI4-Stream ke buffer DDR4 ($19{,}2\text{ GB/s}$) dengan kendali CSR AXI4-Lite.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kebutuhan DSP untuk 4 kanal FIR simetris 64-tap: $4 \times (64/2) = 128$ buah `DSP48E2` (beroperasi penuh pada $250\text{ MHz}$, jauh di bawah batas $600\text{ MHz}$ sehingga aman); total daya perkiraan XPE/PTC menjadi acuan pemilihan package dan heatsink.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perencanaan awal: (1) hitung kebutuhan DSP, BRAM (FIFO + koefisien), dan jumlah pin LVDS + DDR4; (2) verifikasi ketersediaan Bank HP untuk LVDS ($1{,}8\text{ V}$) dan DDR4 dalam satu SLR yang sama; (3) tetapkan arsitektur domain clock (`clk_adc_250` dari pin MRCC/GC, `clk_ddr_300` dari MIG, `clk_ctrl_100` dari MMCM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari perhitungan $128$ DSP dan $32$ pasang pin LVDS + $64$-bit DDR4, dipilih perangkat UltraScale+ kelas menengah (mis. XCKU5P/XCZU7EV) dengan margin sumber daya DSP $>40\%$ dan pinout Bank HP mencukupi. Latihan: Hitung jumlah total blok `RAMB36E2` yang dibutuhkan jika setiap kanal menyertakan buffer FIFO 4.096 sampel 16-bit.</p>
  <h4>Batas Cakupan</h4><p>Merupakan studi kasus integratif tingkat blueprint; implementasi PCB detail tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan arsitektur Bab 1–7 menjadi spesifikasi proyek terpadu. (Sumber: AMD UG949, Bab 2; Woods et al., 2017.)</p>
  <h4>Kesalahan umum</h4><p>Memilih perangkat FPGA berkapasitas pas-pasan ($95\%$ DSP/LUT terpakai) sejak awal tanpa menyisakan ruang untuk logika debug ILA dan routing.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur RTL, Integrasi IP Block Design, dan Penanganan CDC Multi-Domain</h3></summary>
  <p><strong>Catatan:</strong> Merakit subsistem akuisisi ISERDES, blok FIR sistolik, FIFO CDC, dan IP Integrator/Platform Designer menjadi arsitektur bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi sistem ke dalam modul RTL terstruktur dan mengisolasi seluruh lintasan antar-domain clock.</p>
  <h4>Poin bahasan</h4><p>Alur data end-to-end: Pin LVDS $\rightarrow$ `IDELAYE3` + `ISERDESE3` (1:4 DDR di domain `clk_adc_250`) $\rightarrow$ 4x `fir_systolic_64tap` (pipeline `MREG`/`PREG`, no-reset di datapath) $\rightarrow$ `xpm_fifo_async` (menyeberang dari `clk_adc_250` ke `clk_ddr_300`) $\rightarrow$ `AXI DMA` $\rightarrow$ `AXI SmartConnect` $\rightarrow$ `MIG DDR4`; kontrol register via `AXI4-Lite` (`clk_ctrl_100`) melalui `xpm_cdc_array_single`.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perpindahan domain clock (`250 MHz -> 300 MHz` untuk data streaming dan `100 MHz -> 250 MHz` untuk register koefisien) terisolasi mutlak di dalam makro `XPM_FIFO_ASYNC` dan `XPM_CDC`, sehingga nol sinyal liar melintasi batas domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perakitan: (1) tulis modul RTL `adc_lvds_rx` dan `fir_systolic_64tap` tanpa reset di datapath; (2) kemas sebagai Custom IP (`S_AXIS`/`M_AXIS`/`S_AXI_CTRL`) lewat IP Packager; (3) rakit bersama `AXI DMA`, `MIG DDR4`, dan `JTAG-to-AXI` di Block Design; (4) jalankan `Validate Design` dan `write_bd_tcl`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan `AXI Register Slice` di antara `AXI DMA` dan `MIG DDR4` memisahkan domain timing antarmuka fisik DDR4 dari logika pengemasan paket, menjaga jalur tetap pendek. Latihan: Gambarkan diagram blok lengkap yang menandai warna berbeda untuk ketiga domain clock (`clk_adc_250`, `clk_ddr_300`, `clk_ctrl_100`).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan integrasi arsitektur studi kasus; sintaks kode lengkap ribuan baris bukan keluaran blueprint.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4, 5, 7, 8, dan 14 secara kohesif. (Sumber: AMD UG994; AMD UG949, Bab 3.)</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan langsung register konfigurasi `clk_ctrl_100` ke koefisien FIR di `clk_adc_250` tanpa sinkronisasi atau handshake.</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan Berkas Kendala XDC/SDC Lengkap dan Verifikasi Simulasi Pre-Build</h3></summary>
  <p><strong>Catatan:</strong> Menulis file kendala clock, I/O DDR source-synchronous, serta CDC, lalu memverifikasi fungsionalitasnya di simulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun berkas `pinout.xdc` dan `timing.xdc` yang lengkap serta menguji sistem dengan testbench self-checking + AXI VIP.</p>
  <h4>Poin bahasan</h4><p>Isi `timing.xdc`: `create_clock` untuk osilator `250 MHz` ADC dan `200 MHz` sistem, `set_input_jitter`, `set_input_delay` dengan `-clock_fall -add_delay` pada bus LVDS DDR, serta pemeriksaan cakupan XDC bawaan `XPM_FIFO_ASYNC`; uji simulasi RTL dengan stimulus sinyal sinus + noise dan `AXI VIP` DDR4 memory model.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala I/O pada $250\text{ MHz}$ DDR ($1\text{ UI} = 2{,}0\text{ ns}$) harus menyertakan ketidakpastian skew ADC + PCB pada kedua tepi naik dan turun agar `report_timing` mencerminkan margin penangkapan `ISERDES` secara realistis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi pra-implementasi: (1) jalankan simulasi testbench dengan pola chirp 4-kanal dan verifikasi keluaran FIR melalui scoreboard Python/SV; (2) jalankan `synth_design` lalu eksekusi `check_timing` dan `report_clock_interaction`; (3) pastikan nol `no_clock`, nol `unconstrained_internal_endpoints`, dan seluruh interaksi lintas-clock hanya ada pada modul XPM CDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `report_clock_interaction` menunjukkan hanya 2 pasangan inter-clock yang ditangani oleh `set_max_delay -datapath_only` dari file XDC internal `xpm_fifo_async` dan `xpm_cdc`, sedangkan seluruh jalur intra-clock berstatus hijau (`Timed`). Latihan: Tuliskan baris perintah `set_input_delay` untuk bus LVDS DDR 250 MHz dengan jendela valid $\pm 0{,}35\text{ ns}$ di sekitar tepi clock.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi kendala dan simulasi studi kasus sebelum tahap Place & Route.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11, 12, dan 15 secara langsung. (Sumber: AMD UG903; AMD UG900.)</p>
  <h4>Kesalahan umum</h4><p>Melupakan `set_input_delay -clock_fall -add_delay` pada antarmuka ADC DDR sehingga separuh siklus data tidak pernah dianalisis timing-nya.</p>
  </details>
  <details>
  <summary><h3>D. Eksekusi Implementasi, Penutupan Timing, dan Pengujian On-Chip (ILA / JTAG-to-AXI)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan implementasi fisik, menutup sisa pelanggaran timing, serta memverifikasi tangkapan data riil di papan menggunakan ILA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membawa proyek hingga `WNS >= 0, WHS >= 0, WPWS >= 0`, menyisipkan ILA pada keluaran FIR, dan memverifikasi tangkapan data di Hardware Manager.</p>
  <h4>Poin bahasan</h4><p>Alur eksekusi: `opt_design` $\rightarrow$ `place_design` $\rightarrow$ `phys_opt_design` $\rightarrow$ `route_design`; pemeriksaan `report_timing_summary` dan `report_design_analysis`; penyisipan `ILA` pada port `M_AXIS` FIR (`MARK_DEBUG`) dan `JTAG-to-AXI` untuk memicu DMA ke DDR4; pemeriksaan `report_power` berbasis `.saif` dan suhu `SYSMON`.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kelulusan implementasi studi kasus: `WNS >= 0.000 ns`, `WHS >= 0.000 ns`, `WPWS >= 0.000 ns`, nol DRC kritis pada `report_methodology`, dan margin termal $T_J < 85^\circ\text{C}$ pada `report_power`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur implementasi hingga bring-up: (1) jalankan alur kompilasi Non-Project Tcl dan verifikasi `WNS >= 0` pasca-rute (jika negatif kecil di jalur kontrol AXI, aktifkan `phys_opt_design -directive Explore`); (2) hasilkan `.bit` dan `.ltx`; (3) program FPGA lewat JTAG, baca suhu `SYSMON`, aktifkan transfer DMA lewat `JTAG-to-AXI`, dan tangkap spektrum/gelombang FIR dengan trigger ILA pada `tlast`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada iterasi pertama pasca-place, jalur fanout tinggi sinyal `dma_start` ke 4 kanal memiliki `WNS = -0.18 ns`; `phys_opt_design` mereplikasi register tersebut dan menutup `route_design` pada `WNS = +0.14 ns`, `WHS = +0.04 ns`, dengan daya total terukur $7{,}2\text{ W}$ dan $T_J = 61^\circ\text{C}$ di SYSMON. Latihan: Susun skrip Tcl kompilasi lengkap dari `read_verilog` hingga `write_bitstream` untuk studi kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Membahas eksekusi implementasi dan verifikasi hardware studi kasus.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10, 13, 16, dan 17 ke dalam satu alur kerja utuh. (Sumber: AMD UG904; AMD UG906; AMD UG908.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal `MARK_DEBUG` aktif di dalam desain produksi setelah proses validasi ILA selesai tanpa membersihkannya.</p>
  </details>
  <details>
  <summary><h3>E. Pembuatan Berkas Flash Produksi, Pengujian Multiboot, dan Checklist Signoff Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan gambar QSPI Flash terkompresi/terenkripsi dengan mekanisme fallback dan menyusun daftar periksa signoff sebelum rilis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan `.mcs` multiboot, memverifikasi boot mandiri dari Flash, dan menandatangani checklist signoff produksi FPGA.</p>
  <h4>Poin bahasan</h4><p>Pembangkitan file `.mcs` QSPI x4 terkompresi (`CONFIGRATE 66`, `FALLBACK ENABLE`); pengujian pemuatan Flash mandiri (*power-cycle test*) tanpa kabel JTAG terpasang; audit akhir *Signoff Checklist*: (1) RTL bersih dari latch/CDC liar; (2) 0 error `check_timing` & `report_methodology`; (3) timing lulus di semua corner; (4) daya & termal aman; (5) boot Flash & multiboot teruji.</p>
  <h4>Definisi &amp; notasi</h4><p>Signoff produksi FPGA hanya sah bila seluruh item **Design Methodology DRC**, **Static Timing (WNS/WHS/WPWS $\ge 0$)**, **Power/Thermal Margin**, dan **Hardware Power-Cycle Boot Test** tercatat lulus secara terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan proyek: (1) nonaktifkan core debug ILA/VIO untuk rilis produksi; (2) jalankan kompilasi bersih terakhir dari skrip Tcl di repositori Git dan arsipkan `routed.dcp`, laporan timing/utilisasi/daya, `.bit`, serta `.mcs`; (3) program QSPI Flash, lepas kabel JTAG, lakukan siklus daya (*power-cycle*) berulang dan pastikan pin `DONE` menyala serta sistem beroperasi otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah menonaktifkan ILA, build rilis bersih menghasilkan `WNS = +0.21 ns`, daya berkurang $0{,}4\text{ W}$, file `.mcs` diprogram ke QSPI Flash `MT25QU256`, dan sistem langsung melakukan akuisisi $250\text{ MSPS}$ dalam $180\text{ ms}$ setelah daya dinyalakan. Latihan: Buatlah daftar periksa 10 poin audit akhir sebelum menyerahkan bitstream ke tim manufaktur.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus terpadu dan keseluruhan cakupan buku FPGA Vivado/Quartus; tahap fabrikasi ASIC atau produksi massal PCB berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–20 ke dalam satu alur rekayasa FPGA yang siap produksi. (Sumber: AMD UG949, Bab 1 & 6; AMD UG908; Altera Compiler & Programmer User Guides.)</p>
  <h4>Kesalahan umum</h4><p>Merilis bitstream hasil kompilasi lokal yang belum diuji boot mandiri dari QSPI Flash setelah kabel JTAG dicabut.</p>
  </details>
</details>
