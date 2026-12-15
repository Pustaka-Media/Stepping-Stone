<h1>Analisis Timing: Setup, Hold, dan Static Timing</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN | Cabang 01. Elektronika, Semikonduktor, dan Mikroelektronika | Rumpun Desain IC Digital, VLSI, dan FPGA | Blueprint Buku 06</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas secara menyeluruh teori, pemodelan, kendala, dan praktik industri Static Timing Analysis (STA) untuk desain ASIC dan SoC digital: perbandingan STA vs simulasi dinamis, parameter sekuensial (setup, hold, clock-to-Q, metastabilitas), formulasi AT/RAT/slack/WNS/TNS, pemodelan graf timing DAG dan propagasi inkremental, pustaka Liberty (NLDM, CCS, ECSM, LVF), parasitik interkoneksi (SPEF, Elmore, AWE/PRIMA), jaringan distribusi clock (latency, skew, jitter, uncertainty, pulse width), kendala dan pengecualian SDC, analisis multi-clock dan latch time borrowing, pemeriksaan recovery/removal dan clock gating, Graph-Based Analysis (GBA) vs Path-Based Analysis (PBA), variasi intra-die (OCV, CRPR, AOCV, POCV), signoff Multi-Mode Multi-Corner (MMMC) termasuk multi-voltage dan IR-drop, Signal Integrity (crosstalk delta-delay dan glitch), antarmuka I/O (system-synchronous, source-synchronous, DDR), eksekusi Synopsys PrimeTime dan OpenSTA, serta strategi penutupan timing (ECO timing). <strong>TIDAK membahas:</strong> aljabar Boolean dan minimisasi dua tingkat (Buku 01); fisika semikonduktor dan desain gerbang CMOS tingkat transistor (Buku 02); perancangan RTL, FSM, dan arsitektur CDC (Buku 03 dan 04); algoritma sintesis logika dan technology mapping (Buku 05); arsitektur LUT/DSP dan alur desain FPGA Vivado/Quartus (Buku 07); serta floorplanning, placement, CTS fisik, routing, dan verifikasi GDSII DRC/LVS (Buku 08).</p>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Bhasker, J., &amp; Chadha, R. (2009).</strong> <em>Static Timing Analysis for Nanometer Designs: A Practical Approach</em>. Springer Science+Business Media, LLC. ISBN 978-0-387-93819-6, DOI: 10.1007/978-0-387-93820-2.</li>
  <li><strong>Bhatnagar, H. (2002).</strong> <em>Advanced ASIC Chip Synthesis: Using Synopsys Design Compiler, Physical Compiler and PrimeTime</em> (2nd ed.). Kluwer Academic Publishers. ISBN 0-7923-7644-7.</li>
  <li><strong>Weste, N. H. E., &amp; Harris, D. M. (2011).</strong> <em>CMOS VLSI Design: A Circuits and Systems Perspective</em> (4th ed.). Pearson Education / Addison-Wesley.</li>
  <li><strong>Rabaey, J. M., Chandrakasan, A., &amp; Nikolic, B. (2003).</strong> <em>Digital Integrated Circuits: A Design Perspective</em> (2nd ed.). Prentice Hall / Pearson Education.</li>
  <li><strong>Synopsys, Inc. (2023).</strong> <em>PrimeTime User Guide, Synopsys Design Constraints (SDC), and Liberty Reference Manual</em>. Synopsys Documentation.</li>
  <li><strong>Cherry, J. / Parallax Software, Inc. &amp; The OpenROAD Project (2024).</strong> <em>OpenSTA: Gate-Level Static Timing Analyzer Documentation</em>. GPL-3.0, OpenROAD.</li>
  <li><strong>IEEE Standards Association (2001).</strong> <em>IEEE Std 1497-2001: IEEE Standard for Standard Delay Format (SDF) for the Electronic Design Process</em> &amp; <em>IEEE Std 1481-1999: IC Delay and Power Calculation System</em>.</li>
</ol>

<h2>Daftar Bab Buku 06</h2>
<ul>
  <li><strong>Bab 1: Pengantar Analisis Timing Statis (STA) vs Simulasi Dinamis</strong> (5 subbab)</li>
  <li><strong>Bab 2: Parameter Timing Elemen Sekuensial: Setup, Hold, dan Clock-to-Q</strong> (5 subbab)</li>
  <li><strong>Bab 3: Formulasi Slack, Arrival Time, Required Time, WNS, dan TNS</strong> (6 subbab)</li>
  <li><strong>Bab 4: Pemodelan Graf Timing (Timing Graph) dan Algoritma Penelusuran</strong> (5 subbab)</li>
  <li><strong>Bab 5: Pemodelan Sel Standar untuk STA: Liberty, NLDM, CCS, dan ECSM</strong> (5 subbab)</li>
  <li><strong>Bab 6: Pemodelan Interkoneksi Parasitik: SPEF, Elmore, dan Reduksi Orde Model</strong> (5 subbab)</li>
  <li><strong>Bab 7: Karakteristik Jaringan Clock: Latency, Skew, Jitter, dan Uncertainty</strong> (6 subbab)</li>
  <li><strong>Bab 8: Kendala Waktu Utama SDC: Clock, Generated Clock, dan I/O Delay</strong> (5 subbab)</li>
  <li><strong>Bab 9: Pengecualian Timing (Timing Exceptions): False Path, Multicycle, dan Max/Min Delay</strong> (5 subbab)</li>
  <li><strong>Bab 10: Analisis Domain Clock Ganda dan Interaksi Fase</strong> (5 subbab)</li>
  <li><strong>Bab 11: Analisis Timing Berbasis Latch dan Time Borrowing</strong> (5 subbab)</li>
  <li><strong>Bab 12: Pemeriksaan Recovery, Removal, dan Clock Gating Timing</strong> (5 subbab)</li>
  <li><strong>Bab 13: Graph-Based Analysis (GBA) vs Path-Based Analysis (PBA)</strong> (5 subbab)</li>
  <li><strong>Bab 14: On-Chip Variation (OCV) dan Common Path Pessimism Removal (CRPR)</strong> (6 subbab)</li>
  <li><strong>Bab 15: Advanced OCV (AOCV) dan Parametric OCV (POCV / LVF)</strong> (5 subbab)</li>
  <li><strong>Bab 16: Analisis Multi-Mode Multi-Corner (MMMC) dan PVT Signoff</strong> (5 subbab)</li>
  <li><strong>Bab 17: Signal Integrity (SI), Crosstalk Delta-Delay, dan Glitch</strong> (5 subbab)</li>
  <li><strong>Bab 18: Analisis Timing Antarmuka I/O: System-Synchronous, Source-Synchronous, dan DDR</strong> (5 subbab)</li>
  <li><strong>Bab 19: Alur Kerja Praktis Synopsys PrimeTime dan OpenSTA</strong> (5 subbab)</li>
  <li><strong>Bab 20: Strategi Timing Closure, ECO Timing, dan Studi Kasus Signoff</strong> (6 subbab)</li>
</ul>


<details>
<summary><h2>Bab 1: Pengantar Analisis Timing Statis (STA) vs Simulasi Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan landasan konseptual mengenai mengapa Static Timing Analysis (STA) menjadi metode verifikasi waktu standar industri ASIC/SoC dibandingkan simulasi dinamis berbasis vektor uji, serta memetakan posisi STA di seluruh alur implementasi chip.</p>
  <details>
  <summary><h3>A. Keterbatasan Simulasi Dinamis dan Kelahiran STA</h3></summary>
  <p><strong>Catatan:</strong> Mengapa simulasi gerbang berbasis vektor tidak mampu menjamin cakupan 100% jalur timing pada desain jutaan gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme verifikasi waktu dinamis dan statis serta menjelaskan alasan kompleksitas kombinatorial mendorong adopsi STA sebagai standar signoff.</p>
  <h4>Poin bahasan</h4><p>Ledakan ruang vektor uji (2^N kombinasi input); ketergantungan sensitivitas jalur pada vektor; sifat statis dan deterministik STA tanpa vektor; peran verifikasi fungsional yang tetap harus dilakukan terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Simulasi Dinamis: verifikasi fungsional dan waktu menggunakan stimulus vektor uji terhadap netlist atau RTL. Static Timing Analysis (STA): evaluasi waktu deterministik atas seluruh jalur sinyal tanpa memerlukan vektor uji. N = jumlah input primer dan elemen memori.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung batas atas ruang keadaan input kombinasional: $2^N$ untuk $N$ bit masukan dan register. 2. Bandingkan kompleksitas cakupan jalur STA yang berbanding lurus dengan jumlah busur graf $O(|V| + |E|)$ terhadap kompleksitas simulasi penuh $O(2^N)$. 3. Tetapkan pemisahan tugas: simulasi/formal untuk kebenaran fungsi logika, STA untuk batas waktu propagasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok ALU 64-bit memiliki dua operan 64-bit dan 4 bit kontrol ($N = 132$). Ruang kombinasi inputnya $2^{132} \approx 5{,}44 \times 10^{39}$ vektor; pada kecepatan 1 juta vektor/detik, pengujian menyeluruh memerlukan $> 10^{26}$ tahun. STA memeriksa seluruh jalur pada graf yang sama dalam hitungan detik. Latihan: Jika suatu blok memiliki 32 flip-flop dan 16 port input primer, hitung orde ruang keadaan inputnya dan jelaskan mengapa 10.000 vektor acak berisiko melewatkan jalur kritis.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perbandingan metodologis verifikasi waktu statis vs dinamis; tidak membahas teknik penulisan testbench SystemVerilog/UVM (Buku 04) maupun simulasi SPICE tingkat transistor (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik tolak bagi seluruh bab berikutnya; pemahaman ketiadaan vektor ini menjelaskan perlunya konsep false path pada Bab 9. (Rujukan utama: Bhasker & Chadha (2009), Bab 1; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap STA sudah memverifikasi kebenaran fungsi logika rangkaian, padahal STA hanya memeriksa batasan waktu.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Empat Jenis Jalur Timing pada Desain Sinkron</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi seluruh jalur sinyal dalam desain digital menjadi empat kategori titik awal (startpoint) dan titik akhir (endpoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi startpoint dan endpoint setiap jalur timing serta mengelompokkannya ke dalam empat kelompok jalur standar STA.</p>
  <h4>Poin bahasan</h4><p>Definisi startpoint (port input primer atau pin clock flip-flop/latch); definisi endpoint (pin data D flip-flop/latch atau port output primer); empat kategori: Reg2Reg, In2Reg, Reg2Out, dan In2Out.</p>
  <h4>Definisi &amp; notasi</h4><p>Startpoint: titik peluncuran sinyal (clock pin FF atau primary input port). Endpoint: titik penangkapan sinyal (D pin FF atau primary output port). Reg2Reg: register ke register; In2Reg: input ke register; Reg2Out: register ke output; In2Out: jalur kombinasional murni input ke output.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri setiap jalur dari titik peluncuran ke titik penangkapan tanpa melewati pin D-ke-Q register lain. 2. Klasifikasikan: (a) FF/CLK -> FF/D = Reg2Reg; (b) Input Port -> FF/D = In2Reg; (c) FF/CLK -> Output Port = Reg2Out; (d) Input Port -> Output Port = In2Out. 3. Cocokkan masing-masing dengan kendala SDC yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada modul dengan port `in_a`, flip-flop `FF1` dan `FF2`, serta port `out_z`: jalur `FF1/CK -> FF1/Q -> U1/Y -> FF2/D` adalah Reg2Reg; `in_a -> U2/Y -> FF1/D` adalah In2Reg; `FF2/CK -> FF2/Q -> out_z` adalah Reg2Out; `in_a -> U3/Y -> out_z` adalah In2Out. Latihan: Tentukan klasifikasi jalur yang bermula dari `FF1/Q` menuju gerbang keluaran `out_valid` melalui 3 buah buffer.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada topologi jalur tunggal pada sistem sinkron; jalur dengan sinyal reset asinkron dibahas di Bab 12 dan jalur latch dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menentukan struktur pelaporan pada PrimeTime/OpenSTA (Bab 19) serta pemetaan kendala I/O (Bab 8). (Rujukan utama: Bhasker & Chadha (2009), Bab 1; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Mengira pin Q register adalah startpoint, padahal secara standar STA (Bhasker & Chadha, 2009) startpoint jalur internal adalah pin clock (CK/CP) register peluncur.</p>
  </details>
  <details>
  <summary><h3>C. Peran STA pada Tahap Pre-Layout, Post-CTS, dan Post-Route Signoff</h3></summary>
  <p><strong>Catatan:</strong> Evolusi model delay dan akurasi analisis timing sepanjang alur implementasi ASIC dari pasca-sintesis hingga signoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan asumsi model kawat, kondisi clock, dan margin ketidakpastian pada tiap fase implementasi IC.</p>
  <h4>Poin bahasan</h4><p>STA pre-layout (wire-load model atau estimasi virtual, clock ideal); STA post-placement; STA post-CTS (clock propagated, skew nyata); STA post-route signoff (ekstraksi SPEF, OCV/POCV, crosstalk SI).</p>
  <h4>Definisi &amp; notasi</h4><p>Ideal Clock: clock tanpa insertion delay dan tanpa skew fisik. Propagated Clock: clock yang tundanya dihitung melalui jaringan buffer CTS nyata. WLM: Wire Load Model. SPEF: Standard Parasitic Exchange Format.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pre-layout: aktifkan `ideal_clock`, gunakan `set_clock_uncertainty` untuk mencadangkan estimasi skew + jitter, dan estimasikan parasitik dari WLM atau placement awal. 2. Post-CTS: hapus status ideal clock (`set_propagated_clock`), kurangi uncertainty menjadi jitter + margin saja. 3. Post-route: anotasi file SPEF terperinci, aktifkan CRPR, AOCV/POCV, dan analisis crosstalk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahap pre-layout blok 500 MHz ($T = 2{,}0\text{ ns}$), desainer menetapkan `set_clock_uncertainty -setup 0.25` (mencakup estimasi skew 150 ps dan jitter 100 ps). Setelah CTS selesai dengan skew terukur 45 ps dan clock propagated aktif, uncertainty diturunkan menjadi 100 ps (hanya jitter + margin OCV). Latihan: Mengapa pemeriksaan hold time umumnya baru bersifat final setelah tahap CTS selesai?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perubahan model dan asumsi STA antar-tahap; detail algoritma placement dan CTS fisik berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemodelan kawat (Bab 6), parameter clock (Bab 7), dan alur MMMC signoff (Bab 16). (Rujukan utama: Bhasker & Chadha (2009), Bab 1; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh `clock_uncertainty` setelah CTS, padahal komponen jitter PLL dan margin variasi tetap ada.</p>
  </details>
  <details>
  <summary><h3>D. Asumsi Dasar STA Konservatif dan Batasan Analisis</h3></summary>
  <p><strong>Catatan:</strong> Memahami sifat pesimistis terburuk (worst-case bounding) pada STA dan kapan STA dapat memberikan hasil yang terlalu konservatif atau luput.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi batasan STA terkait ketergantungan fungsional (false path), kondisi multi-cycle, dan perilaku asinkron.</p>
  <h4>Poin bahasan</h4><p>Analisis late/max vs early/min; sifat pesimistis independen-logika (logical correlation diabaikan); keterbatasan terhadap sirkuit asinkron penuh; kebutuhan panduan kendala oleh desainer.</p>
  <h4>Definisi &amp; notasi</h4><p>Conservatism (Pesimisme): pengambilan batas waktu terburuk pada setiap percabangan tanpa memeriksa apakah kombinasi sinyal tersebut mungkin terjadi secara fungsional. False Path: jalur struktural yang tidak pernah aktif secara fungsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi titik rekonvergen logika di mana jalur yang sama dapat dilewati sinyal komplementer. 2. Evaluasi apakah STA mengasumsikan transisi terburuk yang saling bertentangan secara fungsional. 3. Dokumentasikan jalur non-fungsional atau asinkron untuk ditangani oleh kendala SDC atau verifikasi CDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah multiplexer 2:1 memilih antara jalur lambat (ketika `sel=1`) dan jalur cepat, sementara logika sebelumnya memastikan saat `sel=1` data berasal dari jalur cepat. STA standar tetap memeriksa jalur lambat dengan `sel=1` kecuali diberi kendala khusus, menghasilkan pelanggaran palsu sebesar $-0{,}35\text{ ns}$. Latihan: Jelaskan mengapa STA tidak dapat memverifikasi metastabilitas antar dua domain clock asinkron secara otomatis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan konseptual STA; sintaks lengkap SDC exceptions dibahas di Bab 9 dan analisis domain ganda di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perlunya GBA vs PBA (Bab 13) dan CRPR (Bab 14) untuk memangkas pesimisme berlebih. (Rujukan utama: Bhasker & Chadha (2009), Bab 1; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ratusan pelanggaran palsu tidak dikendala atau sebaliknya menutup jalur kritis nyata dengan `set_false_path` secara sembarangan.</p>
  </details>
  <details>
  <summary><h3>E. Ekosistem Standar Berkas STA: Netlist, Liberty, SPEF, SDF, dan SDC</h3></summary>
  <p><strong>Catatan:</strong> Peta masukan dan keluaran ekosistem berkas standar industri pada mesin Static Timing Analysis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi setiap format berkas standar EDA (Verilog netlist, .lib, .spef, .sdf, .sdc) dalam proses kalkulasi timing.</p>
  <h4>Poin bahasan</h4><p>Gate-level Verilog netlist sebagai topologi; Liberty (.lib) sebagai model tunda dan kendala sel; SPEF sebagai parasitik RC interkoneksi; SDC sebagai kendala waktu desain; SDF sebagai anotasi tunda untuk simulasi gate-level.</p>
  <h4>Definisi &amp; notasi</h4><p>Netlist: deskripsi konektivitas gerbang (`.v`). Liberty (`.lib`): berkas karakterisasi sel standar. SPEF (IEEE 1481/1497): deskripsi resistansi dan kapasitansi parasitik kawat. SDC: Synopsys Design Constraints. SDF (IEEE 1497): Standard Delay Format.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Muat pustaka sel (`.lib` / `.db`) untuk mendefinisikan tabel delay dan setup/hold. 2. Baca gate-level netlist (`.v`) dan lakukan `link_design`. 3. Baca parasitik (`.spef`) dan kendala (`.sdc`). 4. Jalankan kalkulasi timing dan hasilkan laporan atau ekspor `.sdf` untuk verifikasi pasca-layout.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam aliran OpenSTA, urutan perintah baku adalah `read_liberty sky130_tt.lib`, `read_verilog top_routed.v`, `link_design top`, `read_spef top.spef`, `read_sdc top.sdc`, lalu `report_checks`. Jika `read_spef` dilewati pada netlist pasca-routing, tunda kawat bernilai 0 dan hasil analisis tidak valid. Latihan: Jelaskan perbedaan peran antara berkas `.spef` (masukan STA) dan `.sdf` (keluaran STA/input simulasi).</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum ekosistem berkas; anatomi internal `.lib` dibahas di Bab 5, struktur `.spef` di Bab 6, dan perintah `.sdc` di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja praktis bagi alur eksekusi PrimeTime dan OpenSTA di Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 1; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara fungsi SPEF (model RC parasitik untuk dihitung mesin delay STA) dan SDF (angka delay terhitung untuk simulasi dinamis).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Parameter Timing Elemen Sekuensial: Setup, Hold, dan Clock-to-Q</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perilaku waktu internal flip-flop dan elemen memori sekuensial pada tingkat antarmuka pin, mencakup mekanisme setup, hold, aperture metastabilitas, serta ketergantungan delay clock-to-Q terhadap kondisi input.</p>
  <details>
  <summary><h3>A. Mekanisme Internal Master-Slave Flip-Flop dan Asal-Usul Setup Time</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan fisis dan rangkaian mengapa data harus stabil sebelum tepi aktif clock pada flip-flop tipe-D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara struktur master-slave transmission gate flip-flop dengan parameter setup time ($t_{\text{setup}}$).</p>
  <h4>Poin bahasan</h4><p>Struktur latch master (transparan saat clock rendah) dan latch slave (transparan saat clock tinggi); jalur propagasi dari pin D melewati inverter dan transmission gate ke node internal master; definisi waktu minimum stabil sebelum tepi clock.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{setup}}$ ($T_{\text{su}}$): interval waktu minimum sebelum tepi aktif clock di mana sinyal data D harus sudah stabil agar dapat ditangkap dengan benar oleh latch master.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri waktu perambatan sinyal D menuju titik umpan balik latch master ($t_{\text{D->master}}$). 2. Kurangi dengan keterlambatan relatif sinyal clock internal menuju saklar master ($t_{\text{CK->switch}}$). 3. Peroleh $t_{\text{setup}} \approx t_{\text{D->master}} - t_{\text{CK->switch}}$ ditambah margin stabilisasi loop regeneratif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tunda propagasi inverter masukan D dan transmission gate master adalah $45\text{ ps}$, waktu stabilisasi loop latch master $25\text{ ps}$, dan tunda buffer clock internal ke saklar master $15\text{ ps}$, maka $t_{\text{setup}} \approx 45 + 25 - 15 = 55\text{ ps}$. Latihan: Jelaskan mengapa penambahan buffer pada jalur data internal di dalam sel flip-flop memperbesar $t_{\text{setup}}$ sekaligus dapat memperkecil $t_{\text{hold}}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme tingkat blok latch untuk menjelaskan parameter timing; tidak membahas ukuran W/L transistor CMOS secara mendetail (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi perumusan persamaan kendala setup pada Bab 3. (Rujukan utama: Weste & Harris (2011), Bab 10; Rabaey et al. (2003), Bab 7; Bhasker & Chadha (2009), Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $t_{\text{setup}}$ selalu bernilai positif mutlak; pada sel dengan clock internal tertunda, $t_{\text{setup}}$ bahkan bisa bernilai kecil atau negatif (diimbangi $t_{\text{hold}}$ yang lebih besar).</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Hold Time dan Ketergantungan pada Jalur Clock Internal</h3></summary>
  <p><strong>Catatan:</strong> Analisis mengapa data harus tetap stabil sesaat setelah tepi aktif clock agar tidak merusak isi latch master.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan konsep hold time ($t_{\text{hold}}$) dari waktu penutupan saklar masukan dan keterlambatan inverter clock internal.</p>
  <h4>Poin bahasan</h4><p>Konsep penutupan gerbang transmisi master setelah tepi clock; waktu mati akibat inverter pembangkit sinyal `clkb`; kondisi race antara perubahan D baru dan penutupan gerbang master; kemungkinan nilai hold negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{hold}}$ ($T_h$): interval waktu minimum setelah tepi aktif clock di mana sinyal data D harus tetap bertahan stabil hingga saklar masukan tertutup sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung waktu yang dibutuhkan tepi aktif clock untuk mematikan saklar masukan master ($t_{\text{CK->close}}$). 2. Bandingkan dengan waktu propagasi tercepat sinyal D ke node penangkapan ($t_{\text{D->node,min}}$). 3. $t_{\text{hold}} \approx t_{\text{CK->close}} - t_{\text{D->node,min}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika inverter pembangkit `clkb` memerlukan $32\text{ ps}$ untuk menutup transmission gate master, sedangkan sinyal D hanya memerlukan $14\text{ ps}$ untuk mencapai node internal master, maka $t_{\text{hold}} \ge 32 - 14 = 18\text{ ps}$. Jika pada sisi masukan D ditambahkan buffer tunda $25\text{ ps}$ di dalam sel, maka $t_{\text{hold}}$ berubah menjadi $32 - (14 + 25) = -7\text{ ps}$. Latihan: Mengapa sel flip-flop modern sering dirancang memiliki $t_{\text{hold}} \le 0$?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada D-flip-flop tepi positif/negatif; perilaku level-sensitive latch dibahas terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi persamaan hold check pada Bab 3. (Rujukan utama: Weste & Harris (2011), Bab 10; Rabaey et al. (2003), Bab 7; Bhasker & Chadha (2009), Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap hold time bergantung pada periode clock $T_{\text{clk}}$; pada sistem tepi tunggal, hold check sepenuhnya independen dari frekuensi clock.</p>
  </details>
  <details>
  <summary><h3>C. Propagation Delay Clock-to-Q ($t_{\text{cq}}$) dan Contamination Delay ($t_{\text{ccq}}$)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara waktu tunda maksimum ($t_{\text{cq}}$) untuk analisis setup dan waktu tunda minimum ($t_{\text{ccq}}$) untuk analisis hold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan $t_{\text{cq}}$ (maximum clock-to-Q) dan $t_{\text{ccq}}$ (contamination clock-to-Q) serta penggunaannya masing-masing.</p>
  <h4>Poin bahasan</h4><p>Definisi $t_{\text{cq}}$ sebagai batas atas kestabilan output baru; definisi $t_{\text{ccq}}$ sebagai waktu tercepat output mulai berubah; asimetri transisi naik ($t_{\text{PLH}}$) dan turun ($t_{\text{PHL}}$); pengaruh beban kapasitif dan slew clock.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{cq}}$ ($t_{\text{pcq}}$): waktu propagasi maksimum dari tepi aktif clock hingga pin Q mencapai nilai valid akhir. $t_{\text{ccq}}$: waktu kontaminasi minimum dari tepi aktif clock hingga pin Q mulai meninggalkan nilai lamanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk analisis setup (late path), ambil $\max(t_{\text{cq,rise}}, t_{\text{cq,fall}})$ sesuai polaritas jalur. 2. Untuk analisis hold (early path), ambil $\min(t_{\text{ccq,rise}}, t_{\text{ccq,fall}})$. 3. Evaluasi kedua nilai sebagai fungsi $(S_{\text{ck}}, C_{\text{load}})$ pada tabel Liberty.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu DFF memiliki $t_{\text{cq,rise}} = 95\text{ ps}$, $t_{\text{cq,fall}} = 82\text{ ps}$, $t_{\text{ccq,rise}} = 58\text{ ps}$, dan $t_{\text{ccq,fall}} = 51\text{ ps}$ pada beban standar. Dalam pemeriksaan setup untuk transisi naik di Q, STA memakai $95\text{ ps}$, sedangkan pada pemeriksaan hold terburuk dipakai $51\text{ ps}$. Latihan: Apa akibatnya jika analis secara keliru memakai nilai $t_{\text{cq}}$ maksimum saat menghitung kelonggaran hold?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas parameter output pin Q pada satu register; tidak membahas kombinasi dengan gerbang logika kombinasional (Bab 3).</p>
  <h4>Keterkaitan</h4><p>Nilai $t_{\text{cq}}$ dan $t_{\text{ccq}}$ menjadi suku pertama pada jalur peluncuran data di Bab 3 dan Bab 5. (Rujukan utama: Weste & Harris (2011), Bab 10; Rabaey et al. (2003), Bab 7; Bhasker & Chadha (2009), Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka tunggal $t_{\text{cq}}$ untuk baik setup maupun hold tanpa membedakan sudut early/late atau rise/fall.</p>
  </details>
  <details>
  <summary><h3>D. Efek Degradasi Clock-to-Q Saat Data Mendekati Batas Setup (Setup-Pushout)</h3></summary>
  <p><strong>Catatan:</strong> Fenomena non-linier di mana tunda $t_{\text{cq}}$ meningkat tajam ketika kedatangan data mendekati batas metastabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva $t_{\text{cq}}$ terhadap waktu kedatangan data relatif ke clock ($t_{\text{D-CK}}$) dan konsep setup-pushout dalam karakterisasi Liberty.</p>
  <h4>Poin bahasan</h4><p>Kurva datar $t_{\text{cq}}$ pada daerah aman; kenaikan eksponensial $t_{\text{cq}}$ mendekati $t_{\text{setup}}$; definisi kriteria karakterisasi 10% atau 5% degradasi $t_{\text{cq}}$ di industri; implikasi terhadap akurasi STA.</p>
  <h4>Definisi &amp; notasi</h4><p>Setup-Pushout: pertambahan nilai $t_{\text{cq}}$ ketika waktu kedatangan sinyal D mendekati batas $t_{\text{setup}}$. Aperture Window: jendela waktu total $t_{\text{setup}} + t_{\text{hold}}$ di sekitar tepi clock.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur $t_{\text{cq},0}$ saat data datang jauh sebelum tepi clock. 2. Geser waktu kedatangan D mendekati tepi clock hingga $t_{\text{cq}}$ naik sebesar $\Delta$ (misal 10% dari $t_{\text{cq},0}$). 3. Titik pergeseran tersebut ditetapkan sebagai $t_{\text{setup}}$ terkarakterisasi, dan nilai $t_{\text{cq}}$ yang meningkat harus diperhitungkan dalam margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $t_{\text{cq},0} = 80\text{ ps}$ saat data datang $200\text{ ps}$ sebelum clock, dan pada $45\text{ ps}$ sebelum clock nilai $t_{\text{cq}}$ naik menjadi $88\text{ ps}$ (degradasi 10%), maka vendor pustaka menetapkan $t_{\text{setup}} = 45\text{ ps}$. Bila desainer tetap mengoperasikan D tepat pada $45\text{ ps}$ sebelum clock, tahap berikutnya menerima penalti pushout $8\text{ ps}$. Latihan: Mengapa karakterisasi sel standar tidak mendefinisikan $t_{\text{setup}}$ pada titik tepat sebelum flip-flop gagal total menangkap data?</p>
  <h4>Batas Cakupan</h4><p>Membahas interpretasi kurva pushout pada STA dan Liberty; simulasi Monte Carlo/SPICE karakterisasi sel bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perilaku fisik register dengan tabel `setup_rising` dan `hold_rising` pada Bab 5. (Rujukan utama: Weste & Harris (2011), Bab 10; Rabaey et al. (2003), Bab 7; Bhasker & Chadha (2009), Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap $t_{\text{cq}}$ tetap konstan tepat hingga batas $t_{\text{setup}}$ dan langsung gagal seperti fungsi tangga.</p>
  </details>
  <details>
  <summary><h3>E. Jendela Metastabilitas, MTBF, dan Batas Kemampuan STA</h3></summary>
  <p><strong>Catatan:</strong> Memahami apa yang terjadi ketika setup atau hold dilanggar dan mengapa STA hanya dapat menjamin pencegahan pada domain sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena metastabilitas akibat pelanggaran aperture dan menghitung Mean Time Between Failures (MTBF) pada sinkronizer.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan metastabil pada node latch regeneratif; eksponensial waktu resolusi; rumus MTBF ($\frac{e^{t_{\text{res}}/\tau}}{T_0 f_{\text{clk}} f_{\text{data}}}$); mengapa STA memastikan nol pelanggaran pada domain sinkron dan menyerahkan domain asinkron ke desain CDC.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau$: konstanta waktu regenerasi latch. $T_0$: parameter lebar jendela metastabilitas efektif. $t_{\text{res}}$: waktu resolusi yang tersedia. $f_{\text{clk}}, f_{\text{data}}$: frekuensi clock penerima dan laju transisi data asinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan waktu resolusi $t_{\text{res}} = T_{\text{clk}} - t_{\text{setup}} - t_{\text{margin}}$. 2. Hitung $\text{MTBF} = \frac{\exp(t_{\text{res}} / \tau)}{T_0 \cdot f_{\text{clk}} \cdot f_{\text{data}}}$. 3. Pada jalur sinkron, jaga slack $\ge 0$ agar probabilitas masuk ke jendela metastabilitas bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sinkronizer 2-tahap beroperasi pada $f_{\text{clk}} = 500\text{ MHz}$ ($T_{\text{clk}} = 2\text{ ns}$), $f_{\text{data}} = 10\text{ MHz}$, $\tau = 25\text{ ps}$, $T_0 = 100\text{ ps}$, dan $t_{\text{res}} = 1{,}8\text{ ns}$. Maka $\frac{t_{\text{res}}}{\tau} = 72$, sehingga $\text{MTBF} = \frac{e^{72}}{10^{-10} \times 5\times 10^8 \times 10^7} = \frac{1{,}859 \times 10^{31}}{5 \times 10^5} \approx 3{,}7 \times 10^{25}\text{ detik}$ ($> 10^{18}$ tahun). Latihan: Hitung perubahan MTBF jika $t_{\text{res}}$ menyusut menjadi $1{,}2\text{ ns}$ akibat beban jalur antar-tahap sinkronizer yang terlalu panjang.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada analisis waktu resolusi dan MTBF dari sudut pandang timing; arsitektur FIFO asinkron dan protokol jabat tangan CDC dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan mengapa Bab 10 memisahkan domain clock asinkron menggunakan `set_clock_groups -asynchronous`. (Rujukan utama: Weste & Harris (2011), Bab 10; Rabaey et al. (2003), Bab 7; Bhasker & Chadha (2009), Bab 2.)</p>
  <h4>Kesalahan umum</h4><p>Mengira menjalankan STA dengan `false_path` pada sinyal asinkron berarti sinyal tersebut bebas metastabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Formulasi Slack, Arrival Time, Required Time, WNS, dan TNS</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan persamaan matematis inti yang digunakan oleh seluruh mesin Static Timing Analysis untuk mengevaluasi kecukupan waktu pada setiap titik akhir jalur.</p>
  <details>
  <summary><h3>A. Konsep Launch Edge, Capture Edge, dan Hubungan Siklus Clock</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tepi clock peluncur dan tepi clock penangkap untuk pemeriksaan setup dan hold pada sistem tepi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pasangan waktu launch edge ($t_{\text{launch}}$) dan capture edge ($t_{\text{capture}}$) yang tepat untuk skenario setup dan hold.</p>
  <h4>Poin bahasan</h4><p>Launch edge pada $t = 0$; capture edge untuk setup pada $t = T_{\text{clk}}$ (siklus berikutnya); capture edge untuk hold pada $t = 0$ (siklus yang sama untuk mencegah overwrite dini); ilustrasi diagram gelombang sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{launch}}$: waktu tepi clock pada register peluncur. $t_{\text{capture}}$: waktu tepi clock pada register penangkap. $T_{\text{clk}}$: periode clock.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tepi peluncuran data pada $t_{\text{launch}} = 0$. 2. Untuk Setup Check: data harus tiba sebelum tepi penangkapan berikutnya, sehingga $t_{\text{capture,setup}} = T_{\text{clk}}$. 3. Untuk Hold Check: data baru tidak boleh menimpa data lama yang sedang ditangkap pada tepi yang sama, sehingga $t_{\text{capture,hold}} = 0$ (atau tepi tepat sebelum peluncuran data berikutnya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada clock dengan frekuensi $250\text{ MHz}$ ($T_{\text{clk}} = 4{,}0\text{ ns}$), data diluncurkan dari `FF1` pada $t = 0\text{ ns}$. Pemeriksaan setup mengevaluasi apakah data tersebut tiba di `FF2` sebelum $t = 4{,}0\text{ ns}$, sedangkan pemeriksaan hold mengevaluasi apakah data baru dari $t = 0\text{ ns}$ tidak mendahului penangkapan data lama oleh `FF2` pada $t = 0\text{ ns}$. Latihan: Gambarkan diagram waktu untuk clock $1\text{ GHz}$ ($T = 1\text{ ns}$) dan tandai pasangan launch-capture untuk setup serta hold.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain clock tunggal dengan tepi pemicu yang sama; kasus tepi berlawanan (rising-to-falling) dan rasio frekuensi berbeda dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan utama untuk menurunkan rumus Arrival Time dan Required Time di subbab B dan C. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Mengira pemeriksaan hold membandingkan data pada $t=0$ terhadap tepi clock $t=T_{\text{clk}}$, padahal hold memeriksa pelanggaran terhadap tepi $t=0$ itu sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Arrival Time, Required Time, dan Setup Slack</h3></summary>
  <p><strong>Catatan:</strong> Penurunan lengkap pertidaksamaan setup time serta definisi Arrival Time (AT), Required Arrival Time (RAT), dan Setup Slack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung Setup Slack secara eksak dari komponen launch path, data path, capture path, $t_{\text{setup}}$, dan clock uncertainty.</p>
  <h4>Poin bahasan</h4><p>Komponen Data Arrival Time ($AT_{\text{max}}$); komponen Data Required Time ($RAT_{\text{max}}$); definisi $Slack_{\text{setup}} = RAT_{\text{max}} - AT_{\text{max}}$; efek skew positif dan negatif terhadap setup slack.</p>
  <h4>Definisi &amp; notasi</h4><p>$AT_{\text{max}} = t_{\text{launch}} + T_{\text{ck,launch,max}} + t_{\text{cq,max}} + T_{\text{comb,max}}$. $RAT_{\text{max}} = t_{\text{capture}} + T_{\text{ck,capture,min}} - t_{\text{setup}} - U_{\text{setup}}$. $Slack_{\text{setup}} = RAT_{\text{max}} - AT_{\text{max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $AT_{\text{max}}$ di pin D penangkap menggunakan tunda maksimum (late) pada jalur clock peluncur dan jalur data. 2. Hitung $RAT_{\text{max}}$ menggunakan tunda minimum (early) pada jalur clock penangkap dikurangi $t_{\text{setup}}$ dan uncertainty $U_{\text{setup}}$. 3. Hitung $Slack_{\text{setup}} = RAT_{\text{max}} - AT_{\text{max}}$; syarat lulus adalah $Slack_{\text{setup}} \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui $T_{\text{clk}} = 2{,}00\text{ ns}$, $T_{\text{ck,launch,max}} = 0{,}45\text{ ns}$, $t_{\text{cq,max}} = 0{,}12\text{ ns}$, $T_{\text{comb,max}} = 1{,}55\text{ ns}$, $T_{\text{ck,capture,min}} = 0{,}40\text{ ns}$, $t_{\text{setup}} = 0{,}08\text{ ns}$, dan $U_{\text{setup}} = 0{,}05\text{ ns}$. Maka $AT_{\text{max}} = 0 + 0{,}45 + 0{,}12 + 1{,}55 = 2{,}12\text{ ns}$, $RAT_{\text{max}} = 2{,}00 + 0{,}40 - 0{,}08 - 0{,}05 = 2{,}27\text{ ns}$, dan $Slack_{\text{setup}} = 2{,}27 - 2{,}12 = +0{,}15\text{ ns}$ (LULUS). Latihan: Jika $T_{\text{comb,max}}$ bertambah menjadi $1{,}75\text{ ns}$, hitung setup slack barunya dan tentukan frekuensi maksimum ($f_{\text{max}}$) yang masih aman.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan parameter skalar tetap; variasi spasial OCV/CRPR ditambahkan pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi penentuan periode clock minimum $T_{\text{min}}$ dan analisis jalur kritis. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $t_{\text{setup}}$ ke $RAT$ alih-alih menguranginya, atau menggunakan tunda maksimum pada capture clock path saat memeriksa setup.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Hold Check, Contamination Delay, dan Hold Slack</h3></summary>
  <p><strong>Catatan:</strong> Penurunan lengkap pertidaksamaan hold time menggunakan tunda minimum (early) jalur data dan tunda maksimum (late) jalur clock penangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Hold Slack secara akurat serta mengidentifikasi mengapa jalur pendek dengan skew positif rentan gagal hold.</p>
  <h4>Poin bahasan</h4><p>Komponen Data Arrival Time minimum ($AT_{\text{min}}$); komponen Data Required Time minimum ($RAT_{\text{min}}$); definisi $Slack_{\text{hold}} = AT_{\text{min}} - RAT_{\text{min}}$; dampak skew positif ($T_{\text{ck,cap}} > T_{\text{ck,launch}}$) yang memperburuk hold.</p>
  <h4>Definisi &amp; notasi</h4><p>$AT_{\text{min}} = t_{\text{launch}} + T_{\text{ck,launch,min}} + t_{\text{ccq,min}} + T_{\text{comb,min}}$. $RAT_{\text{min}} = t_{\text{capture,hold}} + T_{\text{ck,capture,max}} + t_{\text{hold}} + U_{\text{hold}}$. $Slack_{\text{hold}} = AT_{\text{min}} - RAT_{\text{min}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $AT_{\text{min}}$ dengan tunda tercepat (early) dari clock peluncur, $t_{\text{ccq,min}}$, dan logika kombinasional. 2. Hitung $RAT_{\text{min}}$ dengan tunda terlambat (late) clock penangkap ditambah $t_{\text{hold}}$ dan $U_{\text{hold}}$. 3. Hitung $Slack_{\text{hold}} = AT_{\text{min}} - RAT_{\text{min}}$; syarat lulus adalah $Slack_{\text{hold}} \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada shift-register tanpa logika kombinasional ($T_{\text{comb,min}} = 0{,}02\text{ ns}$), diketahui $T_{\text{ck,launch,min}} = 0{,}35\text{ ns}$, $t_{\text{ccq,min}} = 0{,}06\text{ ns}$, $T_{\text{ck,capture,max}} = 0{,}48\text{ ns}$, $t_{\text{hold}} = 0{,}04\text{ ns}$, $U_{\text{hold}} = 0{,}03\text{ ns}$. Maka $AT_{\text{min}} = 0{,}35 + 0{,}06 + 0{,}02 = 0{,}43\text{ ns}$, $RAT_{\text{min}} = 0 + 0{,}48 + 0{,}04 + 0{,}03 = 0{,}55\text{ ns}$, dan $Slack_{\text{hold}} = 0{,}43 - 0{,}55 = -0{,}12\text{ ns}$ (GAGAL HOLD). Latihan: Berapa tunda buffer minimum yang harus disisipkan pada jalur data agar hold slack menjadi $+0{,}03\text{ ns}$?</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk register pemicu tepi yang sama; hold check pada kondisi half-cycle atau multicycle dibahas pada Bab 9 dan 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konflik fundamental antara perbaikan setup dan hold pada Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan frekuensi clock akan memperbaiki pelanggaran hold pada jalur Reg2Reg tepi yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Metrik Kualitas Agregat: WNS, TNS, NVP, dan Histogram Slack</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara membaca kesehatan timing seluruh chip melalui metrik agregat dan distribusi pelanggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Worst Negative Slack (WNS), Total Negative Slack (TNS), dan Number of Violating Paths (NVP) dari himpunan endpoint.</p>
  <h4>Poin bahasan</h4><p>Definisi WNS ($\min_i(0, Slack_i)$); definisi TNS ($\sum_{Slack_i < 0} Slack_i$); perbedaan WNS vs TNS dalam menilai tingkat kesulitan timing closure; keterbatasan NVP pada desain dengan banyak endpoint paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>WNS: Worst Negative Slack (nilai slack negatif paling besar). TNS: Total Negative Slack (jumlah seluruh slack negatif pada endpoint unik). NVP: Number of Violating Paths/Endpoints.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan nilai slack terburuk pada masing-masing endpoint $e_1, e_2, \dots, e_k$. 2. Saring hanya endpoint dengan $Slack(e_i) < 0$. 3. Hitung $\text{WNS} = \min(0, \min_i Slack(e_i))$ dan $\text{TNS} = \sum_{i: Slack(e_i) < 0} Slack(e_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok memiliki 5 endpoint dengan slack berturut-turut: $-0{,}24\text{ ns}, -0{,}11\text{ ns}, -0{,}05\text{ ns}, +0{,}02\text{ ns}, +0{,}19\text{ ns}$. Maka $\text{WNS} = -0{,}24\text{ ns}$, $\text{TNS} = -0{,}24 + (-0{,}11) + (-0{,}05) = -0{,}40\text{ ns}$, dan $\text{NVP (endpoint)} = 3$. Latihan: Bandingkan dua hasil iterasi P&R: Iterasi A (WNS = $-0{,}30\text{ ns}$, TNS = $-1{,}20\text{ ns}$) vs Iterasi B (WNS = $-0{,}18\text{ ns}$, TNS = $-45{,}0\text{ ns}$); manakah yang mengindikasikan masalah sistemik global?</p>
  <h4>Batas Cakupan</h4><p>Membahas kalkulasi metrik pada level pelaporan endpoint; teknik pemecahan masalahnya dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat membaca `report_qor` dan `report_constraints` pada Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan slack positif ke dalam perhitungan TNS, atau menyamakan TNS berdasarkan path tanpa deduplikasi per endpoint.</p>
  </details>
  <details>
  <summary><h3>E. Design Rule Constraints (DRC) Timing: Max Transition, Max Capacitance, dan Max Fanout</h3></summary>
  <p><strong>Catatan:</strong> Kendala kelistrikan lokal per-pin dan per-net yang wajib dipenuhi bersama dengan setup dan hold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh pelanggaran `max_transition`, `max_capacitance`, dan `max_fanout` terhadap validitas tabel delay dan keandalan sinyal.</p>
  <h4>Poin bahasan</h4><p>Batas kemiringan sinyal (`max_transition`); batas beban kapasitif output (`max_capacitance`); batas percabangan logis (`max_fanout`); bahaya ekstrapolasi di luar batas tabel Liberty saat DRC dilanggar.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{max}}$: batas maksimum slew transisi (misal 10%–90% atau 20%–80%). $C_{\text{max}}$: batas kapasitansi total maksimum yang boleh didorong suatu pin output. Fanout: jumlah beban input yang terhubung ke satu driver.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekstrak nilai slew pada setiap pin dan kapasitansi total setiap net ($C_{\text{wire}} + \sum C_{\text{pin}}$). 2. Bandingkan terhadap batas dari pustaka `.lib` atau kendala SDC (`set_max_transition`, `set_max_capacitance`). 3. Hitung slack DRC: $Slack_{\text{DRC}} = \text{Limit} - \text{Actual}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah buffer `BUF_X2` memiliki `max_capacitance = 0.080 pF` di Liberty. Jika ia mendorong kawat sepanjang $300\,\mu\text{m}$ ($C_{\text{wire}} = 0{,}054\text{ pF}$) dan 6 pin gerbang masing-masing $0{,}006\text{ pF}$ ($C_{\text{pins}} = 0{,}036\text{ pF}$), maka $C_{\text{total}} = 0{,}090\text{ pF}$ sehingga terjadi pelanggaran $0{,}010\text{ pF}$ dan slew keluar dari rentang akurat tabel NLDM. Latihan: Mengapa menaikkan ukuran driver (`BUF_X2` -> `BUF_X4`) dapat memperbaiki pelanggaran `max_capacitance` sekaligus `max_transition`?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas DRC timing pada STA; aturan DRC geometri layout (spacing/width/via) dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan akurasi interpolasi tabel Liberty di Bab 5 dan strategi perbaikan ECO di Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelanggaran `max_transition` hanya karena setup dan hold slack sudah positif, padahal angka delay di luar tabel sudah hasil ekstrapolasi tak akurat.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Polaritas Rise vs Fall dan Asimetri Timing Path</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana STA melacak transisi naik (rising) dan turun (falling) secara terpisah sepanjang gerbang pembalik dan non-pembalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak rantai polaritas sinyal (unateness) dari startpoint ke endpoint serta menentukan kombinasi rise/fall terburuk.</p>
  <h4>Poin bahasan</h4><p>Sifat positive unate (buffer, AND, OR), negative unate (inverter, NAND, NOR), dan non-unate (XOR, XNOR); pelacakan terpisah `AT_rise` dan `AT_fall`; asimetri $t_{\text{setup,rise}}$ vs $t_{\text{setup,fall}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Positive Unate: transisi naik di input menghasilkan transisi naik di output. Negative Unate: transisi naik di input memicu transisi turun di output. Non-Unate: arah transisi output bergantung pada keadaan pin input lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan dua pasang nilai arrival time di setiap pin: $(AT_{\text{rise}}, AT_{\text{fall}})$. 2. Pada busur positive unate, rambatkan $AT_{\text{rise}} \to AT_{\text{rise}}$ dan $AT_{\text{fall}} \to AT_{\text{fall}}$. 3. Pada busur negative unate, silangkan $AT_{\text{rise}} \to AT_{\text{fall}}$ dan $AT_{\text{fall}} \to AT_{\text{rise}}$. 4. Pada non-unate (XOR), evaluasi kedua kemungkinan untuk mencari nilai min/max terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal naik dari `FF1/Q` ($AT_{\text{rise}} = 0{,}10\text{ ns}$) melewati gerbang NAND2 ($d_{\text{fall}} = 0{,}04\text{ ns}$, $d_{\text{rise}} = 0{,}06\text{ ns}$) lalu NOR2 ($d_{\text{rise}} = 0{,}07\text{ ns}$, $d_{\text{fall}} = 0{,}05\text{ ns}$). Karena keduanya negative unate, jalur naik di `FF1/Q` menjadi turun di keluaran NAND2 ($0{,}10 + 0{,}04 = 0{,}14\text{ ns}$) lalu naik kembali di keluaran NOR2 ($0{,}14 + 0{,}07 = 0{,}21\text{ ns}$). Latihan: Hitung $AT_{\text{fall}}$ di keluaran NOR2 untuk transisi awal `fall` di `FF1/Q` dengan $AT_{\text{fall}} = 0{,}12\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas pelacakan polaritas sinyal data pada graf timing; polaritas clock dibahas pada Bab 7 dan 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme inti algoritma propagasi graf pada Bab 4. (Rujukan utama: Bhasker & Chadha (2009), Bab 2 & Bab 8; Bhatnagar (2002), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan tunda maksimum rise/fall tanpa memperhatikan pembalikan polaritas pada gerbang NAND/NOR/INV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemodelan Graf Timing (Timing Graph) dan Algoritma Penelusuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana netlist digital diubah menjadi Directed Acyclic Graph (DAG) serta bagaimana algoritma topologis menghitung AT, RAT, dan slack pada jutaan node dalam kompleksitas linier.</p>
  <details>
  <summary><h3>A. Konstruksi Directed Acyclic Graph (DAG) dari Netlist Digital</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan pin sel, timing arc internal, dan net interkoneksi menjadi simpul (vertex) dan sisi berarah (directed edge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun graf timing berarah dari suatu netlist gerbang logika dan memetakan cell arc serta net arc.</p>
  <h4>Poin bahasan</h4><p>Pin sebagai simpul graf ($V$); cell timing arc dan net timing arc sebagai sisi berarah ($E$); pemutusan loop pada pin D register sehingga graf logika kombinasional berbentuk DAG; atribut bobot early/late dan rise/fall pada setiap edge.</p>
  <h4>Definisi &amp; notasi</h4><p>Timing Graph $G = (V, E)$: graf berarah asiklik dengan $V$ himpunan pin dan $E$ himpunan timing arc. Cell Arc: busur dari pin input ke pin output sel. Net Arc: busur dari pin driver ke pin sink melalui kawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat simpul untuk setiap port dan pin sel. 2. Tambahkan net arc berarah dari setiap driver ke setiap sink pada net yang sama. 3. Tambahkan cell arc sesuai definisi `timing()` di Liberty (abaikan arc D->Q pada flip-flop agar hanya ada hubungan sekuensial CK->Q dan check di D). 4. Verifikasi bahwa $G$ bersifat asiklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian terdiri atas `FF1 -> INV1 -> NAND2 -> FF2`. Graf kombinasionalnya memiliki simpul `{FF1/CK, FF1/Q, INV1/A, INV1/Y, NAND2/A, NAND2/Y, FF2/D}` dengan 6 busur berarah: `FF1/CK->FF1/Q` (cell), `FF1/Q->INV1/A` (net), `INV1/A->INV1/Y` (cell), `INV1/Y->NAND2/A` (net), `NAND2/A->NAND2/Y` (cell), `NAND2/Y->FF2/D` (net). Latihan: Berapa jumlah vertex dan edge pada graf yang dibangun dari sebuah full-adder berbasis 5 gerbang 2-input?</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada struktur graf statis; penanganan loop kombinasional dibahas pada subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur data dasar bagi algoritma propagasi maju dan mundur di subbab B dan C. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Cherry / OpenROAD (2024).)</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin D ke pin Q secara langsung di dalam graf timing flip-flop, yang akan merusak sifat asiklik pada register umpan balik.</p>
  </details>
  <details>
  <summary><h3>B. Propagasi Maju (Forward Propagation) untuk Arrival Time</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan pengurutan topologis (topological sort) untuk menghitung $AT_{\text{max}}$ dan $AT_{\text{min}}$ secara satu kali lintas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan algoritma propagasi maju pada DAG untuk memperoleh Arrival Time terburuk dan tercepat di setiap simpul.</p>
  <h4>Poin bahasan</h4><p>Pengurutan topologis (Kahn's algorithm / DFS post-order); inisialisasi startpoint; relasi rekurensi $AT_{\text{max}}(v) = \max_{(u,v)\in E}(AT_{\text{max}}(u) + d_{\text{max}}(u,v))$ dan $AT_{\text{min}}(v) = \min_{(u,v)\in E}(AT_{\text{min}}(u) + d_{\text{min}}(u,v))$; kompleksitas $O(|V| + |E|)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$AT_{\text{max}}(v)$: waktu kedatangan terlambat pada simpul $v$. $AT_{\text{min}}(v)$: waktu kedatangan tercepat pada simpul $v$. $d_{\text{max}}(u,v), d_{\text{min}}(u,v)$: bobot tunda late dan early pada busur $(u,v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan topological sort pada graf $G$. 2. Inisialisasi $AT$ pada seluruh startpoint. 3. Iterasikan simpul $v$ sesuai urutan topologis: hitung $AT_{\text{max}}(v) = \max_{u \in \text{pred}(v)}(AT_{\text{max}}(u) + d_{\text{max}}(u,v))$ dan $AT_{\text{min}}(v) = \min_{u \in \text{pred}(v)}(AT_{\text{min}}(u) + d_{\text{min}}(u,v))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simpul `N3` menerima masukan dari `N1` ($AT_{\text{max}}=0{,}80\text{ ns}, d_{\text{max}}=0{,}15\text{ ns}$) dan `N2` ($AT_{\text{max}}=0{,}72\text{ ns}, d_{\text{max}}=0{,}26\text{ ns}$). Propagasi maju menghasilkan $AT_{\text{max}}(N3) = \max(0{,}80+0{,}15,\; 0{,}72+0{,}26) = \max(0{,}95,\; 0{,}98) = 0{,}98\text{ ns}$. Latihan: Hitung $AT_{\text{min}}(N3)$ jika $AT_{\text{min}}(N1)=0{,}55\text{ ns}, d_{\text{min}}(N1,N3)=0{,}10\text{ ns}$ dan $AT_{\text{min}}(N2)=0{,}50\text{ ns}, d_{\text{min}}(N2,N3)=0{,}18\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bobot edge sudah terhitung sebelum propagasi; penghitungan bobot sel dan net dibahas di Bab 5 dan 6.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan propagasi mundur di subbab C untuk menentukan slack setiap pin. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Cherry / OpenROAD (2024).)</p>
  <h4>Kesalahan umum</h4><p>Melakukan traversal rekursif per jalur tanpa memoization/topological sort, yang menyebabkan ledakan waktu eksponensial pada rangkaian konvergen.</p>
  </details>
  <details>
  <summary><h3>C. Propagasi Mundur (Backward Propagation) untuk Required Time dan Pin Slack</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Required Arrival Time (RAT) dari endpoint mundur ke startpoint guna menemukan slack pada setiap simpul internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $RAT_{\text{max}}$, $RAT_{\text{min}}$, dan slack di setiap simpul graf untuk mengekstrak jalur kritis.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi $RAT$ pada seluruh endpoint; urutan topologis terbalik; relasi rekurensi $RAT_{\text{max}}(u) = \min_{(u,v)\in E}(RAT_{\text{max}}(v) - d_{\text{max}}(u,v))$; definisi $Slack(v) = RAT(v) - AT(v)$; identifikasi jalur kritis lewat simpul berslack minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>$RAT_{\text{max}}(u)$: batas waktu maksimum sinyal boleh tiba di simpul $u$ agar tidak melanggar setup di endpoint mana pun. $Slack_{\text{setup}}(u) = RAT_{\text{max}}(u) - AT_{\text{max}}(u)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan $RAT$ di semua endpoint. 2. Iterasikan simpul $u$ dalam urutan topologis terbalik: $RAT_{\text{max}}(u) = \min_{v \in \text{succ}(u)}(RAT_{\text{max}}(v) - d_{\text{max}}(u,v))$ dan $RAT_{\text{min}}(u) = \max_{v \in \text{succ}(u)}(RAT_{\text{min}}(v) - d_{\text{min}}(u,v))$. 3. Hitung $Slack_{\text{setup}}(u) = RAT_{\text{max}}(u) - AT_{\text{max}}(u)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simpul `U1/Y` bercabang ke `U2/A` ($RAT_{\text{max}}=1{,}40\text{ ns}, d_{\text{max}}=0{,}20\text{ ns}$) dan `U3/A` ($RAT_{\text{max}}=1{,}25\text{ ns}, d_{\text{max}}=0{,}15\text{ ns}$). Maka $RAT_{\text{max}}(U1/Y) = \min(1{,}40-0{,}20,\; 1{,}25-0{,}15) = \min(1{,}20,\; 1{,}10) = 1{,}10\text{ ns}$. Jika $AT_{\text{max}}(U1/Y) = 1{,}18\text{ ns}$, maka $Slack_{\text{setup}}(U1/Y) = -0{,}08\text{ ns}$. Latihan: Tentukan rumus $RAT_{\text{min}}(u)$ untuk hold pada percabangan dua jalur dan hitung contohnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas propagasi graf skalar; penelusuran ulang $k$-jalur terburuk (path-based) dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan alat optimasi sintesis dan ECO menemukan node bottleneck di tengah sirkuit. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Cherry / OpenROAD (2024).)</p>
  <h4>Kesalahan umum</h4><p>Mengambil operasi $\max$ alih-alih $\min$ saat merambatkan $RAT_{\text{max}}$ mundur di percabangan fanout.</p>
  </details>
  <details>
  <summary><h3>D. Incremental Timing Analysis untuk Optimasi Fisik dan ECO</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana mesin STA memperbarui graf secara lokal tanpa menghitung ulang seluruh chip saat satu gerbang diubah ukurannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip cone-of-influence dan levelized dirty-flag propagation pada pembaruan timing inkremental.</p>
  <h4>Poin bahasan</h4><p>Dampak perubahan ukuran gerbang (gate sizing) pada kapasitas pin input dan slew output; penandaan dirty node ke hilir (fanout cone) dan ke hulu (fanin cone untuk RAT); efisiensi iterasi placement/ECO.</p>
  <h4>Definisi &amp; notasi</h4><p>Dirty Node: simpul pada graf timing yang nilai $AT$, $RAT$, atau $slew$-nya berpotensi berubah akibat modifikasi netlist. Cone of Influence: himpunan simpul yang dapat dicapai dari titik modifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai simpul yang dimodifikasi beserta driver-nya sebagai `dirty_delay` karena kapasitas beban input berubah. 2. Rambat-ulang $slew$ dan $AT$ hanya ke fanout cone hingga nilai konvergen. 3. Rambat-ulang $RAT$ hanya ke fanin cone dari endpoint yang terdampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada desain dengan 2 juta simpul, mengubah ukuran satu inverter `U_inv` (fanin=1, fanout=2) hanya memengaruhi beban pada 1 net di hulu dan merambatkan pembaruan $AT$ pada 420 simpul di fanout cone hingga ke 8 endpoint. Analisis inkremental selesai dalam $< 1\text{ ms}$ dibandingkan beberapa menit untuk pembaruan penuh. Latihan: Mengapa perubahan ukuran gerbang pada satu jalur juga memerlukan pembaruan tunda pada net tepat di belakang gerbang tersebut?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme graf inkremental STA; algoritma pemilihan kandidat sizing/buffering dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin inti di balik fitur `fix_eco_timing` dan integrasi OpenSTA di dalam OpenROAD. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Cherry / OpenROAD (2024).)</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan sel hanya memengaruhi jalur di depannya, padahal perubahan `pin_capacitance` memengaruhi tunda dan slew gerbang pengemudinya di belakang.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Loop Kombinasional dan Pemecahan Siklus Graf</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dan memutus siklus kombinasional (combinational loops) agar graf tetap dapat diproses sebagai DAG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab terjadinya loop kombinasional pada netlist dan cara STA mendeteksi serta memutus busur siklus secara terkendali.</p>
  <h4>Poin bahasan</h4><p>Deteksi strongly connected components (SCC) atau DFS back-edge; kasus loop palsu pada struktur mux silang (cross-coupled mux) atau ring oscillator; perintah `set_disable_timing`; bahaya pemutusan jalur otomatis yang tidak deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Combinational Loop: lintasan tertutup pada graf timing yang tidak melewati elemen sekuensial. `set_disable_timing`: perintah SDC untuk menonaktifkan satu timing arc guna memutus siklus secara terarah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan DFS untuk mendeteksi back-edge pada graf timing. 2. Periksa apakah siklus bersifat fungsional (misal ring oscillator) atau palsu (mux yang saling eksklusif). 3. Gunakan `set_disable_timing -from A -to Y [get_cells U_mux]` pada arc yang tidak aktif secara bersamaan, alih-alih membiarkan alat memutus acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua buah 2:1 mux `M1` dan `M2` terhubung saling silang sehingga secara struktural membentuk loop `M1/A -> M1/Y -> M2/B -> M2/Y -> M1/A`, padahal sinyal `sel` memastikan hanya satu arah yang aktif. STA menandai peringatan `OPT-150 / TIM-050` dan memutus satu busur acak; desainer wajib memutus busur yang tepat per mode dengan `set_case_analysis` atau `set_disable_timing`. Latihan: Apa risiko jika alat STA memutus busur loop pada posisi yang salah terhadap analisis jalur kritis?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemutusan siklus pada graf timing; desain rangkaian asinkron/arbiter bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perintah `check_timing` dan `report_loops` pada alur PrimeTime/OpenSTA di Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Cherry / OpenROAD (2024).)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan warning loop kombinasional tetap ada pada laporan STA signoff tanpa memeriksa di mana alat memutus busurnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemodelan Sel Standar untuk STA: Liberty, NLDM, CCS, dan ECSM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam bagaimana karakteristik fisik sel standar dikarakterisasi ke dalam berkas Liberty (.lib) dan dihitung oleh mesin kalkulasi tunda STA.</p>
  <details>
  <summary><h3>A. Anatomi Berkas Liberty (.lib): Operating Conditions, Pin Cap, dan Timing Arcs</h3></summary>
  <p><strong>Catatan:</strong> Struktur hierarki data di dalam berkas Liberty yang dibaca oleh setiap mesin STA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menafsirkan atribut kunci berkas Liberty meliputi unit, operating conditions, kapasitansi pin, serta blok `timing()` dan `timing_sense`.</p>
  <h4>Poin bahasan</h4><p>Header pustaka (satuan waktu, tegangan, kapasitansi, ambang batas slew 10-90 vs 20-80/30-70); definisi `operating_conditions` (PVT); atribut `capacitance`, `rise_capacitance`, `fall_capacitance` pada pin; jenis `timing_type` (combinational, rising_edge, setup_rising, hold_rising).</p>
  <h4>Definisi &amp; notasi</h4><p>Slew Thresholds: titik persentase tegangan ($V_{DD}$) untuk mengukur waktu transisi dan titik tengah propagasi (misal 50% $V_{DD}$ untuk delay, 20%-80% untuk slew). `timing_sense`: `positive_unate`, `negative_unate`, `non_unate`.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa unit pustaka (`time_unit`, `capacitive_load_unit`) sebelum menginterpretasikan angka tabel. 2. Cocokkan `slew_lower_threshold_pct_rise` dan `slew_upper_threshold_pct_rise` antar-pustaka bila menggabungkan IP pihak ketiga. 3. Ekstrak tabel `cell_rise`, `cell_fall`, `rise_transition`, `fall_transition` pada setiap `timing()` arc.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pustaka A mendefinisikan slew pada 10%-90% $V_{DD}$ dan IP makro B mendefinisikan slew pada 30%-70% $V_{DD}$, nilai `slew_derate_from_library` sebesar $0{,}5$ wajib diterapkan agar transisi antar-blok tidak salah hitung dua kali lipat. Latihan: Identifikasi empat nilai ambang batas (threshold) yang harus diperiksa saat menggabungkan pustaka sel standar dari dua vendor berbeda.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada parameter timing di dalam `.lib`; atribut kebocoran daya (leakage power) dan switching power berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar interpretasi tabel NLDM pada subbab B dan model arus pada subbab D. (Rujukan utama: Bhasker & Chadha (2009), Bab 3; Synopsys (2023), Liberty Reference Manual.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua berkas Liberty memakai unit `1ns` dan `1pF` tanpa mengecek header pustaka (banyak pustaka node lanjut memakai `1ps` dan `1ff`).</p>
  </details>
  <details>
  <summary><h3>B. Non-Linear Delay Model (NLDM) dan Interpolasi Bilinear 2-Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme kalkulasi cell delay dan output transition menggunakan tabel 2D (input slew vs total output capacitance).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cell delay dan output slew secara manual melalui interpolasi bilinear 2D dari tabel lookup NLDM.</p>
  <h4>Poin bahasan</h4><p>Variabel indeks 1 (`input_net_transition`) dan indeks 2 (`total_output_net_capacitance`); algoritma pencarian interval grid; rumus interpolasi bilinear pada empat titik pojok; bahaya ekstrapolasi di luar batas tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>NLDM: Non-Linear Delay Model. $S_{\text{in}}$: input slew. $C_{\text{load}}$: total kapasitansi beban efektif. $D(S_{\text{in}}, C_{\text{load}})$: nilai tunda hasil interpolasi pada titik $(S_{\text{in}}, C_{\text{load}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari indeks $x_1 \le S_{\text{in}} \le x_2$ dan $y_1 \le C_{\text{load}} \le y_2$. 2. Hitung bobot normalisasi $u = \frac{S_{\text{in}} - x_1}{x_2 - x_1}$ dan $v = \frac{C_{\text{load}} - y_1}{y_2 - y_1}$. 3. Hitung $D = (1-u)(1-v)D_{11} + u(1-v)D_{21} + (1-u)v D_{12} + uv D_{22}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Grid NLDM memiliki $x_1=0{,}04\text{ ns}, x_2=0{,}08\text{ ns}$ dan $y_1=0{,}01\text{ pF}, y_2=0{,}05\text{ pF}$ dengan nilai $(D_{11}, D_{21}, D_{12}, D_{22}) = (22, 34, 46, 62)\text{ ps}$. Untuk $S_{\text{in}}=0{,}05\text{ ns}$ ($u=0{,}25$) dan $C_{\text{load}}=0{,}03\text{ pF}$ ($v=0{,}50$): $D = 0{,}75(0{,}5)(22) + 0{,}25(0{,}5)(34) + 0{,}75(0{,}5)(46) + 0{,}25(0{,}5)(62) = 8{,}25 + 4{,}25 + 17{,}25 + 7{,}75 = 37{,}5\text{ ps}$. Latihan: Hitung nilai tunda untuk $S_{\text{in}}=0{,}07\text{ ns}$ dan $C_{\text{load}}=0{,}02\text{ pF}$ pada grid yang sama.</p>
  <h4>Batas Cakupan</h4><p>Membahas tabel 2D untuk cell delay; tabel 3D `constraint` (setup/hold) dibahas pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Output `rise_transition`/`fall_transition` dari tahap ini menjadi `input_net_transition` bagi gerbang hilir setelah ditambah degradasi kawat (Bab 6). (Rujukan utama: Bhasker & Chadha (2009), Bab 3; Synopsys (2023), Liberty Reference Manual.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hubungan delay terhadap $S_{\text{in}}$ dan $C_{\text{load}}$ tetap linier ketika $C_{\text{load}}$ jauh melampaui titik grid maksimum tabel.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Constraint Setup dan Hold: Ketergantungan Data Slew dan Clock Slew</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana nilai $t_{\text{setup}}$ dan $t_{\text{hold}}$ diinterpolasi dari tabel 2D berbasis `related_pin_transition` dan `constrained_pin_transition`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $t_{\text{setup}}$ dan $t_{\text{hold}}$ aktual dari tabel Liberty serta menjelaskan mengapa nilai keduanya dapat bertanda negatif atau berubah drastis oleh slew.</p>
  <h4>Poin bahasan</h4><p>Variabel `constrained_pin_transition` (slew data D) dan `related_pin_transition` (slew clock CK); dampak data slew lambat yang memperbesar $t_{\text{setup}}$; dampak clock slew lambat yang memperbesar $t_{\text{hold}}$; penjumlahan aman nilai negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{data}}$: slew sinyal pada pin D (`constrained_pin`). $S_{\text{ck}}$: slew sinyal pada pin clock (`related_pin`). Constraint Table: tabel 2D $f(S_{\text{data}}, S_{\text{ck}})$ di dalam blok `timing()` register.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan $S_{\text{data}}$ di pin D (early untuk hold, late untuk setup) dan $S_{\text{ck}}$ di pin CK (early untuk setup, late untuk hold). 2. Lakukan interpolasi bilinear pada tabel `setup_rising` atau `hold_rising`. 3. Verifikasi bahwa $t_{\text{setup}} + t_{\text{hold}} > 0$ agar lebar jendela aperture fisik tetap positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel `hold_rising` memberi nilai $(S_{\text{data}}=20\text{ ps}, S_{\text{ck}}=20\text{ ps}) \to -5\text{ ps}$ dan $(S_{\text{data}}=20\text{ ps}, S_{\text{ck}}=100\text{ ps}) \to +25\text{ ps}$. Bila clock mengalami degradasi slew menjadi $80\text{ ps}$ pada $S_{\text{data}}=20\text{ ps}$, interpolasi linier memberi $t_{\text{hold}} = -5 + \frac{80-20}{100-20}(25 - (-5)) = -5 + 22{,}5 = +17{,}5\text{ ps}$. Latihan: Jelaskan mengapa peningkatan clock slew ($S_{\text{ck}}$ lambat) cenderung memperbesar $t_{\text{hold}}$ tetapi dapat memperkecil $t_{\text{setup}}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tabel constraint setup/hold; efek receiver capacitance bervariasi selama transisi dibahas pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Menentukan sudut slew yang harus dipilih pada persamaan $RAT_{\text{max}}$ dan $RAT_{\text{min}}$ di Bab 3. (Rujukan utama: Bhasker & Chadha (2009), Bab 3; Synopsys (2023), Liberty Reference Manual.)</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai $S_{\text{data}}$ dan $S_{\text{ck}}$ terburuk secara bersamaan tanpa memperhatikan arah early/late pada setup vs hold.</p>
  </details>
  <details>
  <summary><h3>D. Model Arus Lanjut: CCS (Composite Current Source) dan ECSM</h3></summary>
  <p><strong>Catatan:</strong> Mengapa NLDM gagal pada node nanometer lanjut (< 45 nm) akibat resistansi kawat dominan dan bagaimana model sumber arus mengatasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan NLDM berbasis sumber tegangan terhadap CCS dan ECSM berbasis sumber arus serta menjelaskan konsep Effective Capacitance ($C_{\text{eff}}$).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan NLDM pada beban RC terdistribusi (shielding effect resistansi kawat); representasi CCS sebagai sumber arus dependen-waktu $I(t, V)$ dan `receiver_capacitance` dua-segmen; representasi ECSM berbasis tabel tegangan terukur; korelasi dengan SPICE hingga 1-2%.</p>
  <h4>Definisi &amp; notasi</h4><p>CCS: Composite Current Source (Synopsys). ECSM: Effective Current Source Model (Cadence/Si2). $C_{\text{eff}}$: kapasitansi efektif sesaat yang dirasakan driver saat sebagian kapasitansi hilir terhalang oleh resistansi kawat ($R_{\text{wire}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat $R_{\text{wire}}$ sebanding dengan resistansi driver $R_{\text{drv}}$, kapasitansi ujung jauh ($C_2$) tidak langsung terisi di awal transisi (resistive shielding). 2. Pada NLDM, lakukan iterasi $C_{\text{eff}}$ antara driver dan beban $\pi$-model. 3. Pada CCS/ECSM, integrasikan arus keluaran $I_{\text{out}}(V, t)$ langsung terhadap jaringan RC penuh untuk memperoleh bentuk gelombang tegangan presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah driver kecil dengan $R_{\text{drv}} = 400\,\Omega$ mendorong beban $\pi$ dengan $C_1 = 5\text{ fF}$, $R_{\text{wire}} = 1.500\,\Omega$, $C_2 = 45\text{ fF}$. Karena $R_{\text{wire}} \gg R_{\text{drv}}$, total kapasitansi DC adalah $50\text{ fF}$, namun kapasitansi efektif yang dirasakan driver di awal transisi jauh lebih kecil ($C_{\text{eff}} \approx 18\text{ fF}$). NLDM dengan $C_{\text{total}}=50\text{ fF}$ akan terlalu pesimistis pada sel driver, sedangkan CCS memodelkan gelombang riil dengan akurat. Latihan: Sebutkan tiga jenis variasi tambahan (seperti CCS Noise dan CCS Timing LVF) yang didukung model CCS.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip pemodelan CCS/ECSM pada STA; tidak membahas sintaks biner atau cara karakterisasi SPICE menggunakan SiliconSmart/Liberate.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemodelan jaringan RC kawat di Bab 6 dan analisis crosstalk di Bab 17. (Rujukan utama: Bhasker & Chadha (2009), Bab 3; Synopsys (2023), Liberty Reference Manual.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap CCS hanya mengganti tabel angka delay, padahal CCS memodelkan kurva arus kontinu dan kapasitansi penerima dinamis.</p>
  </details>
  <details>
  <summary><h3>E. Efek Multiple-Input Switching (MIS) dan Ketergantungan State (State-Dependent)</h3></summary>
  <p><strong>Catatan:</strong> Variasi delay ketika beberapa pin masukan gerbang multi-input beralih secara bersamaan atau bergantung pada keadaan logika pin samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh *Simultaneous Input Switching* dan atribut `when` (state-dependent arcs) terhadap akurasi STA.</p>
  <h4>Poin bahasan</h4><p>Perbedaan delay ketika 1 input NAND2 beralih vs 2 input beralih bersamaan (transistor seri vs paralel); atribut `when` pada tabel Liberty untuk arc spesifik kondisi; bagaimana STA standar mengasumsikan *Single-Input Switching* (SIS) beserta margin MIS.</p>
  <h4>Definisi &amp; notasi</h4><p>SIS: Single-Input Switching (asumsi standar Liberty). MIS: Multiple-Input Switching. `when`: kondisi logika pada pin lain yang memilih tabel delay spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah sel memiliki beberapa tabel `timing()` dengan atribut `when` yang berbeda (misal pada gerbang AOI/OAI atau XOR). 2. Dalam GBA standar, pilih kondisi terburuk di antara nilai `when`. 3. Untuk node kritis (< 16 nm), aktifkan analisis atau derate MIS bila beberapa input konvergen tiba dalam jendela waktu yang sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gerbang NOR2, jika dua input (`A` dan `B`) turun bersamaan (transistor PMOS seri), atau pada NAND2 jika dua input naik bersamaan (transistor NMOS seri), arus pengisian/pengosongan berbeda dari kondisi satu input beralih. Pada NAND2, jika `A` dan `B` turun bersamaan, dua transistor PMOS paralel aktif sehingga transisi naik di Y bisa hingga 35% lebih cepat (berpotensi memicu hold violation tersembunyi). Latihan: Mengapa transisi bersamaan pada transistor paralel mempercepat delay (kritis untuk hold), sedangkan pada transistor seri tanpa pengisian awal dapat memperlambat delay?</p>
  <h4>Batas Cakupan</h4><p>Membahas dampak MIS dan `when` pada kalkulasi delay STA; tidak membahas desain skema transistor.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan kepatuhan pesimisme GBA/PBA (Bab 13) dan variasi lokal POCV (Bab 15). (Rujukan utama: Bhasker & Chadha (2009), Bab 3; Synopsys (2023), Liberty Reference Manual.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap delay gerbang 2-input selalu konstan tidak peduli apakah satu atau kedua inputnya beralih pada waktu yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemodelan Interkoneksi Parasitik: SPEF, Elmore, dan Reduksi Orde Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana resistansi dan kapasitansi interkoneksi logam diwakili dalam berkas SPEF dan dihitung menjadi wire delay serta slew degradation oleh mesin STA.</p>
  <details>
  <summary><h3>A. Struktur Berkas SPEF (Standard Parasitic Exchange Format)</h3></summary>
  <p><strong>Catatan:</strong> Anatomi berkas SPEF (IEEE 1481/1497) yang menghubungkan node fisik jaringan R-C dengan netlist logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menafsirkan bagian header, `*NAME_MAP`, `*D_NET`, `*CONN`, `*CAP`, dan `*RES` pada berkas SPEF.</p>
  <h4>Poin bahasan</h4><p>Pemetaan nama panjang net melalui `*NAME_MAP`; bagian `*CONN` (pin eksternal `*P` dan pin internal `*I` beserta koordinat); daftar kapasitansi tanah vs kapasitansi kopling (`*CAP`); daftar resistor segmen (`*RES`).</p>
  <h4>Definisi &amp; notasi</h4><p>SPEF: Standard Parasitic Exchange Format. `*D_NET <net_id> <total_cap>`: blok jaringan RC terdistribusi dengan total kapasitansi lumped. `*CAP` segmen 3-argumen = kapasitansi ke ground; 4-argumen = kapasitansi kopling antar-dua net.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi satuan pada header (`*T_UNIT`, `*C_UNIT`, `*R_UNIT`). 2. Cocokkan jumlah semua kapasitansi pada `*CAP` terhadap nilai `<total_cap>` di `*D_NET`. 3. Identifikasi pasangan kapasitansi kopling untuk analisis Signal Integrity (Bab 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baris `*D_NET *142 0.032` dengan `*C_UNIT 1 PF` dan `*R_UNIT 1 OHM`, bagian `*CAP` berisi `1 *142:1 0.012` dan `2 *142:2 0.020` (jumlah $0{,}032\text{ pF}$), serta `*RES` berisi `1 *142:1 *142:2 45.5`. Ini merepresentasikan model $\pi$ dengan $C_1=12\text{ fF}$, $C_2=20\text{ fF}$, dan $R=45{,}5\,\Omega$. Latihan: Jika `*CAP` memuat entri `3 *142:2 *205:1 0.008`, jelaskan arti fisik entri tersebut dalam analisis STA.</p>
  <h4>Batas Cakupan</h4><p>Membahas format dan interpretasi SPEF untuk STA; cara kerja ekstraktor RC medan 3D/2.5D berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan Elmore dan reduksi orde model di subbab B–D. (Rujukan utama: Bhasker & Chadha (2009), Bab 4 & Bab 5; IEEE Std 1481-1999.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan `*C_UNIT` (PF vs FF) atau `*R_UNIT` (OHM vs KOHM) saat menginspeksi berkas SPEF secara manual.</p>
  </details>
  <details>
  <summary><h3>B. Model Tunda Elmore pada Pohon RC Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Rumus analitis tunda Elmore sebagai momen pertama respons impuls pada jaringan pohon RC tanpa induktansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tunda interkoneksi dari sumber ke setiap titik sink menggunakan teorema Elmore pada pohon RC bercabang.</p>
  <h4>Poin bahasan</h4><p>Representasi pohon RC berakar di driver; konsep resistansi jalur bersama $R_{ik}$ antara simpul $i$ dan $k$; rumus $T_{\text{Elmore},i} = \sum_k R_{ik} C_k$; ketelitian dan keterbatasan Elmore sebagai batas atas untuk sinyal step.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{ik}$: total resistansi segmen yang dilalui bersama oleh jalur dari akar (driver) ke simpul $i$ dan dari akar ke simpul $k$. $C_k$: kapasitansi ke ground pada simpul $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar pohon RC dengan driver sebagai akar. 2. Untuk sink target $i$, identifikasi setiap simpul $k$ dalam pohon. 3. Tentukan $R_{ik}$ (resistansi bagian jalur akar->$i$ yang beririsan dengan jalur akar->$k$). 4. Jumlahkan $T_{\text{Elmore},i} = \sum_k R_{ik} C_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver mendorong cabang utama $R_1 = 100\,\Omega$ ke node `N1` ($C_1 = 20\text{ fF}$), lalu bercabang ke `SinkA` melalui $R_A = 150\,\Omega$ ($C_A = 10\text{ fF}$) dan ke `SinkB` melalui $R_B = 50\,\Omega$ ($C_B = 30\text{ fF}$). Untuk `SinkA`: $R_{A,1}=100\,\Omega$, $R_{A,A}=100+150=250\,\Omega$, $R_{A,B}=100\,\Omega$ (hanya segmen bersama). Jadi $T_{\text{Elmore},A} = 100(20\text{ fF}) + 250(10\text{ fF}) + 100(30\text{ fF}) = 2{,}0 + 2{,}5 + 3{,}0 = 7{,}5\text{ ps}$. Latihan: Hitung $T_{\text{Elmore},B}$ untuk `SinkB` pada topologi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk jaringan pohon RC murni (tanpa loop resistif atau induktansi); metode pencocokan momen orde tinggi dibahas pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada tahap pre-route/placement karena cepat, sebelum diganti AWE/Arnoldi pada signoff. (Rujukan utama: Bhasker & Chadha (2009), Bab 4 & Bab 5; IEEE Std 1481-1999.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan kontribusi kapasitansi cabang lain ($C_B$) yang berbagi resistansi hulu ($R_1$) saat menghitung tunda menuju `SinkA`.</p>
  </details>
  <details>
  <summary><h3>C. Asymptotic Waveform Evaluation (AWE) dan Reduksi Orde Model (PRIMA/Arnoldi)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa Elmore kurang akurat untuk kawat panjang di node lanjut dan bagaimana mesin STA modern memakai pencocokan momen orde tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip reduksi orde model RC (AWE dan Krylov/Arnoldi) untuk menghitung delay dan slew interkoneksi secara akurat.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan 1-momen Elmore (mengabaikan bentuk gelombang non-eksponensial dan resistive shielding); pencocokan momen Padé pada AWE; stabilitas pasif algoritma PRIMA/Arnoldi pada net dengan ribuan segmen R-C dan kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>AWE: Asymptotic Waveform Evaluation. Moment Matching: menyamakan koefisien deret Taylor fungsi alih $H(s)$ pada $s=0$ hingga orde-$2q-1$ untuk memperoleh $q$ kutub dominan. PRIMA: Passive Reduced-order Interconnect Macromodeling Algorithm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan jaringan RC linear dengan matriks konduktansi $G$ dan kapasitansi $C$: $(G + sC)V(s) = B u(s)$. 2. Hitung momen rekursif $m_0 = G^{-1}B$, $m_k = -G^{-1}C m_{k-1}$. 3. Proyeksi ruang sub-Krylov (Arnoldi/PRIMA) menghasilkan makromodel pasif berorde rendah ($q \approx 3\text{--}5$) untuk dievaluasi cepat bersama driver CCS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu net clock atau bus global panjang memiliki 4.500 resistor dan 4.500 kapasitor dalam SPEF. Evaluasi langsung memerlukan matriks $4500\times 4500$, tetapi reduksi Arnoldi orde-4 meringkasnya menjadi 4 kutub dan 4 residu dengan galat $< 0{,}5\%$ terhadap simulasi SPICE penuh, mempercepat kalkulasi STA ratusan kali lipat. Latihan: Jelaskan mengapa model 1-kutub (Elmore) cenderung melebih-lebihkan tunda pada ujung dekat (*near-end sink*) sebuah net panjang.</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep reduksi orde model dalam mesin delay calculator STA; penurunan aljabar linear lanjut berada di ranah EDA/matematika numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data SPEF (subbab A) dengan driver model CCS/NLDM (Bab 5). (Rujukan utama: Bhasker & Chadha (2009), Bab 4 & Bab 5; IEEE Std 1481-1999.)</p>
  <h4>Kesalahan umum</h4><p>Mengira semua net pada signoff PrimeTime dihitung dengan rumus Elmore sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi Slew Kawat dan Efek Resistive Shielding</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana kawat RC memperlambat waktu transisi (slew) sinyal dari pin output driver ke pin input penerima serta memengaruhi delay sel berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung output slew di ujung penerima kawat dan menjelaskan efek berantai slew terhadap delay gerbang hilir.</p>
  <h4>Poin bahasan</h4><p>Perambatan slew ($S_{\text{sink}} = \sqrt{S_{\text{drv,out}}^2 + S_{\text{wire}}^2}$ atau metrik Peri/Bakoglu); perbedaan slew di dekat driver vs ujung jauh kawat panjang; hubungan slew lambat dengan kenaikan cell delay gerbang penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{drv,out}}$: slew pada pin output driver. $S_{\text{wire}}$: degradasi transisi intrinsik kawat (sekitar $2{,}2 \times \tau_{\text{Elmore}}$ untuk metrik 10-90%). $S_{\text{sink}}$: slew efektif di pin input gerbang penerima.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $S_{\text{drv,out}}$ menggunakan $C_{\text{eff}}$. 2. Hitung degradasi slew kawat $S_{\text{wire}}$ dari konstanta waktu jaringan RC menuju sink. 3. Gabungkan secara kuadratik $S_{\text{sink}} \approx \sqrt{S_{\text{drv,out}}^2 + S_{\text{wire}}^2}$ dan umpankan $S_{\text{sink}}$ sebagai $S_{\text{in}}$ ke tabel NLDM/CCS gerbang penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver menghasilkan $S_{\text{drv,out}} = 30\text{ ps}$ di pangkal kawat. Kawat panjang menuju `Sink1` memiliki tunda Elmore $25\text{ ps}$, menghasilkan $S_{\text{wire}} \approx 2{,}2 \times 25 = 55\text{ ps}$. Slew di pin `Sink1` menjadi $\sqrt{30^2 + 55^2} = \sqrt{900 + 3025} \approx 62{,}65\text{ ps}$, lebih dari dua kali lipat slew awal! Latihan: Jika sebuah repeater (buffer) disisipkan di tengah kawat tersebut sehingga $T_{\text{Elmore}}$ tiap segmen turun menjadi seperempatnya ($6{,}25\text{ ps}$), hitung slew baru di tiap segmen.</p>
  <h4>Batas Cakupan</h4><p>Membahas perambatan slew pada interkoneksi RC pasif; efek injeksi noise crosstalk pada slew dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa penyisipan buffer (Bab 20) dapat mempercepat jalur panjang meskipun menambah cell delay buffer itu sendiri. (Rujukan utama: Bhasker & Chadha (2009), Bab 4 & Bab 5; IEEE Std 1481-1999.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai slew output driver secara langsung sebagai input slew gerbang penerima tanpa menambahkan degradasi kawat.</p>
  </details>
  <details>
  <summary><h3>E. Wire Load Model (WLM) vs Ekstraksi Fisik dan Penanganan Multi-Driver/Loop RC</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan estimasi parasitik pra-layout dengan data fisik pasca-layout serta kasus khusus jaring RC non-pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan keterbatasan Wire Load Model pada tahap sintesis terhadap SPEF hasil routing fisik serta memahami penanganan jaringan RC ber-loop.</p>
  <h4>Poin bahasan</h4><p>Tabel WLM berdasarkan fanout dan luas blok; ketidakakuratan WLM pada teknologi sub-65 nm; alternatif Physical-Aware Synthesis (PLE/topographical); net dengan multi-tap/mesh clock yang membentuk loop resistor dalam SPEF.</p>
  <h4>Definisi &amp; notasi</h4><p>WLM: Wire Load Model (estimasi statistik R dan C kawat berbasis fanout). Clock Mesh: jaringan distribusi clock berbentuk kisi yang memiliki banyak lintasan paralel (non-tree RC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada pra-layout tanpa koordinat, STA mengestimasi $R_{\text{wire}}$ dan $C_{\text{wire}}$ dari tabel `wire_load` berdasarkan fanout. 2. Pada post-route, nonaktifkan WLM dan baca SPEF terperinci. 3. Untuk jaringan dengan loop RC (seperti clock mesh atau power-gated rails), pastikan mesin STA mendukung solver matriks SPICE/PRIMA (bukan Elmore).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada blok 100k gerbang, WLM memprediksi kawat fanout-1 memiliki $C=4\text{ fF}, R=20\,\Omega$, namun hasil placement aktual menempatkan dua sel di ujung berlawanan blok ($800\,\mu\text{m}$) sehingga $C_{\text{aktual}}=140\text{ fF}, R_{\text{aktual}}=640\,\Omega$ (selisih tunda $> 200\text{ ps}$). Latihan: Mengapa WLM tidak lagi dapat diandalkan untuk memprediksi hold violation sebelum placement?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak pilihan model parasitik terhadap hasil STA; detail teknik sintesis topografis ada di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman evolusi alur STA dari Bab 1 Subbab C hingga MMMC Bab 16. (Rujukan utama: Bhasker & Chadha (2009), Bab 4 & Bab 5; IEEE Std 1481-1999.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil STA pasca-sintesis dengan WLM sudah cukup akurat untuk menjamin penutupan timing di chip akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Karakteristik Jaringan Clock: Latency, Skew, Jitter, dan Uncertainty</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan seluruh parameter non-idealitas jaringan distribusi clock dan bagaimana setiap komponen dimodelkan pada tahap pre-CTS maupun post-CTS.</p>
  <details>
  <summary><h3>A. Source Latency vs Network Latency (Insertion Delay)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keterlambatan clock di luar blok/chip (source latency) dan di dalam pohon clock internal (network latency).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total clock arrival time di pin clock register dari komponen source latency dan network latency.</p>
  <h4>Poin bahasan</h4><p>Definisi source latency (dari osilator/PLL eksternal ke port clock desain); definisi network latency (dari port clock ke pin CK register); perbedaan saat clock ideal (`set_clock_latency`) vs propagated (`set_propagated_clock`).</p>
  <h4>Definisi &amp; notasi</h4><p>Source Latency: waktu tempuh clock dari sumber asal ke titik definisi `create_clock`. Network Latency (Insertion Delay): waktu tempuh dari titik `create_clock` ke pin CK flip-flop.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebelum CTS, tentukan estimasi insertion delay dengan `set_clock_latency <val> [get_clocks clk]` dan source latency dengan `set_clock_latency -source <val>`. 2. Setelah CTS, aktifkan `set_propagated_clock [get_clocks clk]` sehingga network latency dihitung langsung dari buffer CTS dan SPEF, sementara `-source` tetap dipertahankan untuk jalur eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PLL di luar blok memiliki jalur ke port `clk_in` dengan `source_latency = 0.35 ns`. Di dalam blok, pohon CTS menuju `FF1/CK` memiliki `network_latency = 0.62 ns`. Total waktu tiba clock di `FF1/CK` adalah $0{,}35 + 0{,}62 = 0{,}97\text{ ns}$. Jika `set_propagated_clock` diaktifkan, nilai $0{,}62\text{ ns}$ digantikan oleh tunda aktual jalur buffer CTS. Latihan: Mengapa pada jalur internal Reg2Reg nilai `source_latency` yang seragam tidak mengubah selisih skew, tetapi tetap krusial pada jalur In2Reg dan Reg2Out?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan latensi clock pada STA; perancangan topologi H-tree/spine CTS fisik berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen $T_{\text{ck,launch}}$ dan $T_{\text{ck,capture}}$ pada rumus slack di Bab 3. (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan `-source` saat mengeset latensi eksternal sehingga tergantikan oleh `set_propagated_clock`.</p>
  </details>
  <details>
  <summary><h3>B. Clock Skew: Global, Local, Positif, Negatif, dan Useful Skew</h3></summary>
  <p><strong>Catatan:</strong> Analisis lengkap perbedaan waktu tiba clock antar-register dan pemanfaatan skew terarah untuk memperbaiki slack.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan positive skew vs negative skew serta menghitung dampak keduanya pada setup slack dan hold slack.</p>
  <h4>Poin bahasan</h4><p>Definisi $T_{\text{skew}} = T_{\text{ck,capture}} - T_{\text{ck,launch}}$; pengaruh positive skew (membantu setup, memperburuk hold); pengaruh negative skew (memperburuk setup, membantu hold); konsep global vs local skew; teknik useful skew untuk meminjam waktu dari tahap longgar ke tahap kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{skew}} = T_{\text{ck,capture}} - T_{\text{ck,launch}}$. Positive Skew: $T_{\text{ck,capture}} > T_{\text{ck,launch}}$. Negative Skew: $T_{\text{ck,capture}} < T_{\text{ck,launch}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $T_{\text{skew}} = T_{\text{ck,capture}} - T_{\text{ck,launch}}$. 2. Evaluasi dampak pada setup: $\Delta Slack_{\text{setup}} = +T_{\text{skew}}$. 3. Evaluasi dampak pada hold: $\Delta Slack_{\text{hold}} = -T_{\text{skew}}$. 4. Untuk useful skew pada `FF_mid`, geser clock `FF_mid` maju/mundur selama kedua sisi (jalur masuk dan keluar `FF_mid`) tetap memiliki margin aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `FF1 -> FF2 -> FF3` beroperasi pada $T=1{,}00\text{ ns}$. Jalur `FF1->FF2` memiliki slack setup $-0{,}12\text{ ns}$, sedangkan jalur `FF2->FF3` memiliki slack setup $+0{,}30\text{ ns}$ dan `FF1->FF2` memiliki slack hold $+0{,}25\text{ ns}$. Dengan menunda clock `FF2` sebesar $+0{,}15\text{ ns}$ (positive skew relatif terhadap `FF1`, negative relatif terhadap `FF3`), slack setup `FF1->FF2` naik menjadi $+0{,}03\text{ ns}$, slack hold `FF1->FF2` turun menjadi $+0{,}10\text{ ns}$, dan slack setup `FF2->FF3` turun menjadi $+0{,}15\text{ ns}$ (semua lulus!). Latihan: Apa batas maksimum penundaan clock `FF2` sebelum jalur `FF1->FF2` gagal hold?</p>
  <h4>Batas Cakupan</h4><p>Membahas efek dan perhitungan useful skew pada STA; implementasi delay buffer di CTS dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar strategi optimasi setup-hold balance di Bab 20. (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap positive skew selalu buruk; positive skew justru membantu setup selama hold margin mencukupi.</p>
  </details>
  <details>
  <summary><h3>C. Clock Jitter: Period Jitter, Cycle-to-Cycle Jitter, dan Duty-Cycle Distortion</h3></summary>
  <p><strong>Catatan:</strong> Variasi temporal acak dan deterministik pada tepi clock serta cara pemetaannya ke analisis setup, hold, dan half-cycle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jenis-jenis clock jitter dan menentukan jenis jitter mana yang memengaruhi setup, half-cycle, dan hold check.</p>
  <h4>Poin bahasan</h4><p>Period jitter (deviasi periode dari nilai nominal); cycle-to-cycle jitter; long-term/accumulated jitter; duty-cycle distortion (DCD) akibat asimetri rise/fall buffer clock; mengapa period jitter memengaruhi setup (antar-tepi $t=0$ dan $t=T$) sedangkan hold (tepi yang sama $t=0$) bebas dari period jitter PLL.</p>
  <h4>Definisi &amp; notasi</h4><p>Period Jitter ($J_p$): deviasi maksimum durasi satu siklus clock dari periode ideal $T$. Cycle-to-Cycle Jitter ($J_{cc}$): selisih durasi antara dua siklus berurutan. DCD: penyimpangan rasio high-time terhadap 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk Setup Check satu siklus penuh (launch di tepi $n$, capture di tepi $n+1$): kurangkan margin $J_p$ puncak-ke-puncak (atau setengah puncak tergantung spesifikasi) pada `clock_uncertainty -setup`. 2. Untuk Hold Check pada tepi clock yang sama ($t=0$): jitter sumber PLL tidak mengubah selisih waktu tepi yang sama, sehingga `uncertainty -hold` tidak perlu memasukkan period jitter PLL (hanya margin OCV/noise lokal). 3. Untuk jalur half-cycle (rising ke falling): tambahkan kontribusi DCD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah PLL 1 GHz ($T=1{,}00\text{ ns}$) memiliki period jitter $\pm 35\text{ ps}$ dan duty-cycle distortion $\pm 20\text{ ps}$ (lebar pulsa high terpendek $480\text{ ps}$). Pada jalur Reg2Reg rising-to-rising, rugi waktu terburuk akibat jitter adalah $35\text{ ps}$ (memperpendek satu siklus menjadi $965\text{ ps}$). Pada jalur rising-to-falling (half-cycle), waktu efektif menyusut dari $500\text{ ps}$ menjadi $480 - 35 = 445\text{ ps}$ (atau $465\text{ ps}$ tergantung korelasi DCD). Latihan: Mengapa hold check antar-register dari PLL yang sama pada tepi yang sama tidak dikenai penalti period jitter PLL?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan jitter di dalam kendala STA; teknik perancangan PLL/VCO rendah jitter dibahas pada cabang Elektronika Analog.</p>
  <h4>Keterkaitan</h4><p>Menentukan nilai parameter `set_clock_uncertainty` pada Bab 8 dan margin half-cycle pada Bab 10. (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai period jitter PLL yang besar ke dalam `set_clock_uncertainty -hold`, yang memicu penyisipan buffer hold berlebihan secara tidak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Clock Uncertainty: Komposisi Pre-CTS vs Post-CTS</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran margin ketidakpastian clock secara sistematis sesuai fase desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan nilai `set_clock_uncertainty -setup` dan `-hold` pada tahap sintesis, placement, CTS, dan signoff.</p>
  <h4>Poin bahasan</h4><p>Komponen pre-CTS (estimasi skew + jitter + margin OCV + margin P&R); komponen post-CTS (jitter + margin signoff + non-idealitas tak termodelkan); perbedaan nilai uncertainty setup dan hold; inter-clock uncertainty.</p>
  <h4>Definisi &amp; notasi</h4><p>$U_{\text{setup}} = T_{\text{skew,est}} + J_{\text{setup}} + M_{\text{margin}}$ (Pre-CTS), atau $J_{\text{setup}} + M_{\text{signoff}}$ (Post-CTS dengan OCV aktif). $U_{\text{hold}}$: margin khusus hold (estimasi skew pre-CTS + margin lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pre-CTS: tetapkan `set_clock_uncertainty -setup` mencakup estimasi skew CTS + jitter + margin. 2. Post-CTS dengan `set_propagated_clock`: hapus porsi estimasi skew karena skew riil sudah dihitung dari pohon CTS. 3. Jika OCV/POCV belum diaktifkan penuh, sisakan margin OCV dalam uncertainty; jika OCV+CRPR aktif, sisakan hanya jitter dan margin korelasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada desain 28 nm, anggaran pre-CTS ditetapkan: estimasi skew = $80\text{ ps}$, jitter = $40\text{ ps}$, margin = $30\text{ ps}$ -> `set_clock_uncertainty -setup 0.150` dan `set_clock_uncertainty -hold 0.110` (tanpa jitter PLL). Saat signoff post-route dengan POCV+CRPR dan propagated clock aktif, `uncertainty -setup` diturunkan menjadi $0{,}050\text{ ns}$ (jitter $40\text{ ps}$ + margin $10\text{ ps}$) dan `uncertainty -hold` menjadi $0{,}020\text{ ns}$. Latihan: Apa yang terjadi jika insinyur lupa menurunkan `clock_uncertainty` setelah mengaktifkan `set_propagated_clock` dan POCV?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyusunan anggaran margin uncertainty; sintaks perintah lengkap SDC dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemisahan OCV dan CRPR pada Bab 14. (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung ganda (double-counting) skew fisik dengan tetap memakai `clock_uncertainty` pra-CTS setelah `set_propagated_clock` aktif.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Sinyal Clock, Pulse Width Checks, dan Clock Degradation</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan integritas bentuk gelombang clock di sepanjang pohon distribusi hingga ke pin CK register.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemeriksaan `min_pulse_width` pada pin clock serta dampak asimetri slew terhadap penutupan pulsa clock.</p>
  <h4>Poin bahasan</h4><p>Degradasi pulse width akibat perbedaan delay rise ($t_{\text{PLH}}$) dan fall ($t_{\text{PHL}}$) pada buffer clock non-simetris; definisi `min_pulse_width` high dan low di Liberty; risiko pulsa clock menghilang (*pulse swallowing*) pada rantai buffer panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulse Width ($PW_{\text{high}}$): durasi antara tepi naik dan tepi turun clock di pin CK. Minimum Pulse Width ($MPW$): batas lebar pulsa terpendek dalam Liberty agar flip-flop dapat memicu dengan andal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $PW_{\text{high}} = t_{\text{fall,CK}} - t_{\text{rise,CK}} = PW_{\text{ideal}} + (d_{\text{fall,tree}} - d_{\text{rise,tree}}) - J_{\text{DCD}}$. 2. Bandingkan $PW_{\text{high}}$ terhadap `min_pulse_width_high` pada `.lib`. 3. Pastikan $Slack_{\text{MPW}} = PW_{\text{actual}} - MPW_{\text{req}} \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah clock $1{,}25\text{ GHz}$ ($T=800\text{ ps}$, ideal $PW_{\text{high}}=400\text{ ps}$) melewati 12 tingkat buffer clock yang masing-masing memiliki asimetri $d_{\text{rise}} - d_{\text{fall}} = +8\text{ ps}$ (naik lebih lambat $8\text{ ps}$ dari turun). Setelah 12 tingkat, lebar pulsa high menyusut sebesar $12 \times 8 = 96\text{ ps}$ menjadi $304\text{ ps}$. Jika ditambah DCD $25\text{ ps}$ dan OCV, lebar pulsa bisa turun di bawah batas `min_pulse_width_high = 280 ps`. Latihan: Mengapa penggunaan sel *clock inverter* berpasangan lebih tahan terhadap penyusutan pulse width dibanding rantai *non-inverting clock buffer*?</p>
  <h4>Batas Cakupan</h4><p>Membahas analisis MPW pada STA; perancangan sel clock inverter simetris dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Merupakan bagian dari pemeriksaan `report_min_pulse_width` di PrimeTime/OpenSTA (Bab 19). (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa `setup` dan `hold` tanpa menjalankan pemeriksaan `min_pulse_width` pada frekuensi tinggi (> 1 GHz).</p>
  </details>
  <details>
  <summary><h3>F. Efek Common-Path Sharing vs Rekonvergensi Jalur Clock</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jalur clock bersama (common clock path) antara register peluncur dan penangkap sebagai pengantar mekanisme CRPR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik cabang bersama (common point / divergence point) pada pohon clock dua register dan pengaruhnya terhadap skew riil.</p>
  <h4>Poin bahasan</h4><p>Anatomi jalur clock bersama dari sumber PLL hingga titik percabangan terakhir; jalur unik launch (`L_unique`) dan jalur unik capture (`C_unique`); mengapa variasi pada common path selalu dialami bersamaan oleh kedua register pada siklus hold.</p>
  <h4>Definisi &amp; notasi</h4><p>Common Point (Divergence Point): gerbang atau net terakhir pada pohon clock yang dilewati bersama oleh jalur clock menuju launch FF dan capture FF.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Telusuri jalur clock dari port/PLL ke `FF_launch/CK` dan `FF_capture/CK`. 2. Temukan simpul terakhir yang sama pada kedua lintasan (`Common_Pin`). 3. Pisahkan total clock latency menjadi $T_{\text{common}} + T_{\text{unique,launch}}$ dan $T_{\text{common}} + T_{\text{unique,capture}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pohon clock memiliki 5 tingkat buffer (`B1 -> B2 -> B3 -> B4 -> B5`) ke `FF1` dan bercabang di keluaran `B3` menuju `B4b -> B5b -> FF2`. Simpul `B3/Y` adalah *common point*; tunda melalui `B1, B2, B3` adalah *common path* ($300\text{ ps}$), sedangkan `B4, B5` ($140\text{ ps}$) dan `B4b, B5b` ($160\text{ ps}$) adalah jalur unik. Dalam satu tepi clock fisik, tidak mungkin `B1` sekaligus cepat dan lambat secara bersamaan. Latihan: Jika dua register berdekatan berbagi 95% pohon clock yang sama, jelaskan mengapa mengasumsikan tunda `B1..B3` berbeda 10% antara launch dan capture akan menghasilkan pelanggaran hold palsu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada topologi pembagian jalur pohon clock; algoritma penghapusan pesimisme CRPR dibahas tuntas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi Bab 14 (OCV dan CRPR). (Rujukan utama: Rabaey et al. (2003), Bab 10; Bhasker & Chadha (2009), Bab 6 & Bab 8.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pada saat hold check, satu buffer di common path dapat mengalami kondisi slow untuk capture dan fast untuk launch pada tepi clock yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kendala Waktu Utama SDC: Clock, Generated Clock, dan I/O Delay</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sintaks, semantik, dan validasi kendala utama Synopsys Design Constraints (SDC) yang mendefinisikan lingkungan waktu desain sebelum STA dapat dijalankan.</p>
  <details>
  <summary><h3>A. Definisi Primary Clock dan Virtual Clock (`create_clock`)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan bentuk gelombang clock nyata pada port/pin serta clock virtual untuk memodelkan antarmuka I/O eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis perintah `create_clock` dengan parameter `-period`, `-waveform`, `-name`, dan `-add` serta membedakan primary clock dari virtual clock.</p>
  <h4>Poin bahasan</h4><p>Sintaks `create_clock -name ... -period ... -waveform {rise fall} [get_ports ...]`; definisi duty cycle non-50% dan inverted clock; konsep Virtual Clock (tanpa target port/pin) untuk antarmuka eksternal dengan latensi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Primary Clock: sumber clock fisik yang menempel pada port input atau pin output PLL/oscillator. Virtual Clock: objek clock logis tanpa objek jaringan fisik di dalam netlist, dipakai sebagai referensi `set_input_delay`/`set_output_delay`.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan frekuensi target dan hitung periode $T = 1/f$. 2. Tetapkan `-waveform {t_rise t_fall}` jika duty cycle bukan 50% atau tepi awal jatuh. 3. Jika beberapa clock berbagi satu port fisik (misal mode fungsional vs mode scan), gunakan flag `-add` agar definisi lama tidak tertimpa. 4. Buat virtual clock dengan menghilangkan argumen `[get_ports ...]`, lalu sesuaikan latensinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk clock 400 MHz ($T = 2{,}5\text{ ns}$) dengan duty cycle 40% high: `create_clock -name clk_core -period 2.5 -waveform {0 1.0} [get_ports clk_i]`. Untuk antarmuka eksternal tanpa port fisik: `create_clock -name vclk_ext -period 2.5`. Jika ada clock kedua pada pin yang sama untuk mode tes 50 MHz: `create_clock -name clk_scan -period 20.0 [get_ports clk_i] -add`. Latihan: Apa akibatnya jika flag `-add` lupa ditulis pada definisi `clk_scan` di pin yang sama?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas definisi clock primer dan virtual pada SDC; pembagian/turunan clock dibahas di subbab B.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib sebelum mendefinisikan `create_generated_clock` dan kendala I/O. (Rujukan utama: Synopsys (2023), SDC Reference; Bhasker & Chadha (2009), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Mendefinisikan `create_clock` baru pada keluaran pembagi frekuensi (divider FF/Q) alih-alih menggunakan `create_generated_clock`, yang memutus hubungan latensi pohon clock induknya.</p>
  </details>
  <details>
  <summary><h3>B. Clock Turunan (`create_generated_clock`): Divider, Multiplier, Gated, dan Muxed Clock</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan clock yang dihasilkan secara internal dari clock induk agar keterkaitan fase dan insertion delay tetap terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi `create_generated_clock` menggunakan `-divide_by`, `-multiply_by`, `-edges`, `-edge_shift`, `-invert`, dan `-combinational`.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kritis `create_clock` vs `create_generated_clock` (pelacakan source latency dari master clock); penggunaan `-source` (pin referensi induk); kasus clock mux dengan `-master_clock` dan `-add`; kasus clock gating / inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Master Clock: clock induk sumber sinyal. `-source`: pin fisik asal sinyal master (bukan objek clock, kecuali dispesifikasikan dengan `-master_clock`). `-edges {e1 e2 e3}`: nomor urut tepi master clock yang membentuk tepi naik, turun, dan naik berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi pin asal master clock (`-source`) dan pin keluaran rangkaian pembangkit (`[get_pins div_reg/Q]`). 2. Gunakan `-divide_by N` atau `-multiply_by M` untuk rasio bulat. 3. Untuk pergeseran fasa/pembagi ganjil, gunakan `-edges` dan `-edge_shift`. 4. Jika lebih dari satu master clock melewati satu mux, buat dua generated clock pada output mux dengan `-master_clock` dan `-add`, lalu pisahkan dengan `set_clock_groups -physically_exclusive`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah flip-flop `u_div/Q` membagi `clk_core` (periode 2 ns, di `u_div/CK`) menjadi setengah frekuensi: `create_generated_clock -name clk_div2 -source [get_pins u_div/CK] -divide_by 2 [get_pins u_div/Q]`. Untuk pembagi 2 dengan tepi aktif terbalik: tambahkan `-invert`. Untuk mux yang memilih antara `clk_a` (di pin `u_mux/I0`) dan `clk_b` (di `u_mux/I1`): definisikan `gclk_a` dan `gclk_b` di `u_mux/Y` dengan `-add` dan `-master_clock`. Latihan: Tuliskan perintah `-edges` untuk menghasilkan clock divide-by-3 dengan duty cycle 33,3% dari clock induk.</p>
  <h4>Batas Cakupan</h4><p>Membahas penulisan kendala SDC untuk clock turunan; desain sirkuit pembagi clock bebas glitch dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi latensi CTS antar-domain induk dan turunan pada Bab 10. (Rujukan utama: Synopsys (2023), SDC Reference; Bhasker & Chadha (2009), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Menempatkan `create_clock` di output PLL/divider tanpa `-source`, sehingga alat STA gagal menghitung skew jalur bersama antara domain induk dan domain turunan.</p>
  </details>
  <details>
  <summary><h3>C. Kendala Antarmuka Masukan dan Keluaran (`set_input_delay` & `set_output_delay`)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan keterlambatan logika eksternal (di luar batas blok/chip) terhadap port input dan output desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai `-max` dan `-min` untuk `set_input_delay` dan `set_output_delay` dari spesifikasi chip eksternal dan jejak PCB.</p>
  <h4>Poin bahasan</h4><p>Model rangkaian eksternal (launch FF di luar -> port IN; port OUT -> capture FF di luar); rumus `input_delay_max` dan `input_delay_min`; rumus `output_delay_max` dan `output_delay_min`; pentingnya penggunaan `-clock` dan `-add_delay`.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{in,max}} = t_{\text{cq,ext,max}} + t_{\text{pcb,max}} + \Delta t_{\text{skew,ext}}$. $t_{\text{out,max}} = t_{\text{pcb,max}} + t_{\text{setup,ext}} - \Delta t_{\text{skew,ext}}$. $t_{\text{out,min}} = t_{\text{pcb,min}} - t_{\text{hold,ext}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk Port Input: hitung tunda terlama dan tercepat sinyal tiba di pin chip relatif terhadap tepi clock referensi, lalu terapkan `set_input_delay -clock vclk -max` dan `-min`. 2. Untuk Port Output: hitung syarat waktu yang dibutuhkan chip penerima eksternal (termasuk $t_{\text{setup,ext}}$ sebagai nilai positif pada `-max`, dan $-t_{\text{hold,ext}}$ pada `-min`). 3. Terapkan `set_driving_cell` pada input dan `set_load` pada output.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chip eksternal meluncurkan data ke port `din` dengan $t_{\text{cq,ext}} \in [0{,}4,\; 1{,}1]\text{ ns}$ dan jalur PCB $t_{\text{pcb}} \in [0{,}2,\; 0{,}5]\text{ ns}$ (skew diabaikan). Maka `set_input_delay -clock vclk -max 1.6 [get_ports din]` dan `-min 0.6`. Untuk port `dout` yang menuju chip eksternal dengan $t_{\text{pcb}} \in [0{,}3,\; 0{,}6]\text{ ns}$, $t_{\text{setup,ext}} = 0{,}5\text{ ns}$, dan $t_{\text{hold,ext}} = 0{,}2\text{ ns}$: maka `-max` = $0{,}6 + 0{,}5 = 1{,}1\text{ ns}$ dan `-min` = $0{,}3 - 0{,}2 = +0{,}1\text{ ns}$. Latihan: Hitung `set_output_delay -min` jika $t_{\text{pcb,min}} = 0{,}15\text{ ns}$ dan $t_{\text{hold,ext}} = 0{,}35\text{ ns}$ (jelaskan arti tanda negatifnya!).</p>
  <h4>Batas Cakupan</h4><p>Membahas antarmuka system-synchronous dasar; antarmuka source-synchronous dan DDR dibahas khusus pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menentukan nilai $AT$ awal pada jalur In2Reg dan $RAT$ akhir pada jalur Reg2Out (Bab 1 dan 3). (Rujukan utama: Synopsys (2023), SDC Reference; Bhasker & Chadha (2009), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai `+t_hold_ext` alih-alih `-t_hold_ext` ke dalam `set_output_delay -min`, yang membalik arah margin hold eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Model Lingkungan Port: `set_driving_cell`, `set_input_transition`, dan `set_load`</h3></summary>
  <p><strong>Catatan:</strong> Menentukan karakteristik pengemudi (driver) di port input dan beban kapasitif di port output agar kalkulasi delay I/O realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi kekuatan penggerak input dan beban keluaran port dalam SDC sehingga mesin STA tidak menganggap slew input nol atau beban output nol.</p>
  <h4>Poin bahasan</h4><p>Perbedaan `set_input_transition` (slew tetap) vs `set_driving_cell` (model sel nyata yang sensitif terhadap beban port); definisi `set_load` dan `set_fanout_load`; penggunaan nilai min/max untuk sudut early/late.</p>
  <h4>Definisi &amp; notasi</h4><p>`set_driving_cell`: mengaitkan pin output sel pustaka tertentu ke port input blok agar tunda segmen pertama dan slew dihitung secara realistis berdasarkan beban internal port. `set_load`: menetapkan kapasitansi eksternal pada port output.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada blok tingkat atas chip (top-level), gunakan `set_driving_cell` dengan sel I/O pad atau slew terkarakterisasi dari datasheet eksternal (`set_input_transition`). 2. Pada sub-blok hierarkis, ambil `set_driving_cell` dari sel output blok tetangga. 3. Pasangkan `set_load -max` (sudut lambat) dan `set_load -min` (sudut cepat) pada semua port output.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa `set_load` pada port `dout`, sel buffer terakhir di dalam blok melihat beban $C=0\text{ pF}$ (kecuali parasitik internal kecil), menghasilkan tunda optimis $18\text{ ps}$. Dengan `set_load -max 5.0 [get_ports dout]` (satuan pF atau sesuai `.lib`), buffer output yang terlalu kecil (`BUF_X1`) langsung melaporkan pelanggaran `max_capacitance` dan tunda naik menjadi $420\text{ ps}$. Latihan: Mengapa `set_driving_cell` lebih akurat daripada `set_input_transition` saat menganalisis port input yang memiliki beban fanout internal sangat besar?</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kendala lingkungan port pada SDC; desain rangkaian I/O pad ESD dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kondisi batas $S_{\text{in}}$ dan $C_{\text{load}}$ bagi kalkulasi tabel Liberty (Bab 5). (Rujukan utama: Synopsys (2023), SDC Reference; Bhasker & Chadha (2009), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan port output tanpa `set_load` dan port input tanpa `set_driving_cell`, yang menyembunyikan pelanggaran waktu pada jalur I/O.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Modus Operasi dengan `set_case_analysis` dan Validasi `check_timing`</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai logika konstan pada pin kontrol mode (scan_en, test_mode, mux_sel) dan memverifikasi kelengkapan SDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan `set_case_analysis` untuk memisahkan mode fungsional dan mode uji serta mengaudit kelengkapan kendala lewat `check_timing`.</p>
  <h4>Poin bahasan</h4><p>Fungsi `set_case_analysis 0/1` untuk memangkas jalur mode yang tidak aktif; dampak pada scan-enable dan clock mux; kategori pemeriksaan `check_timing` (unconstrained_endpoints, no_clock, no_input_delay, loops, multiple_clock).</p>
  <h4>Definisi &amp; notasi</h4><p>`set_case_analysis`: perintah SDC yang mengikat suatu port/pin ke nilai logika konstan (`0`, `1`, `rising`, `falling`) selama satu sesi STA untuk merepresentasikan satu mode operasi spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dalam mode fungsional (`func_mode`), atur `set_case_analysis 0 [get_ports scan_enable]` dan `test_mode`. 2. Dalam mode shift/capture DFT, buat berkas SDC terpisah dengan nilai `case_analysis` yang sesuai. 3. Jalankan `check_timing -verbose` dan pastikan nol `no_clock` dan nol `unconstrained_endpoints` sebelum memercayai hasil `report_qor`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain memiliki 10.000 flip-flop dengan pin scan-in `SI` dan `SE`. Jika `scan_enable` tidak diikat ke `0` pada mode fungsional, STA akan memeriksa jalur scan-chain pada frekuensi fungsional 1 GHz dan melaporkan ribuan pelanggaran palsu, atau sebaliknya jika `clock` tidak terhubung ke beberapa register akibat mux tak terkendala, `check_timing` melaporkan `no_clock` dan menyembunyikan seluruh jalur dari register tersebut. Latihan: Sebutkan 4 jenis peringatan dari `check_timing` yang wajib diselesaikan sebelum signoff.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemisahan mode melalui `case_analysis`; integrasi paralel banyak mode dalam satu sesi MMMC dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang sanitasi awal sebelum menjalankan perintah pelaporan di Bab 19. (Rujukan utama: Synopsys (2023), SDC Reference; Bhasker & Chadha (2009), Bab 7.)</p>
  <h4>Kesalahan umum</h4><p>Merasa lega melihat `WNS = 0.00 ns` pada `report_qor` padahal setengah dari register desain ternyata berstatus `unconstrained` akibat `no_clock`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengecualian Timing (Timing Exceptions): False Path, Multicycle, dan Max/Min Delay</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara ketat kapan dan bagaimana mengecualikan jalur dari pemeriksaan siklus tunggal standar tanpa menciptakan lubang verifikasi (blind spots) yang berbahaya di silikon.</p>
  <details>
  <summary><h3>A. False Path (`set_false_path`): Kriteria Sah dan Bahaya Penyalahgunaan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur yang benar-benar tidak dapat dieksitasi secara fungsional dan risiko menyembunyikan bug nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan `set_false_path` dengan selektor `-from`, `-through`, dan `-to` secara presisi serta melakukan audit risiko terhadap setiap false path.</p>
  <h4>Poin bahasan</h4><p>Kandidat sah false path (konfigurasi register statis CSR, jalur logika saling eksklusif secara fungsional, reset sinkron tertentu, atau jembatan CDC yang sudah terlindungi); perbedaan `-from [get_pins ...]` vs `[get_clocks ...]`; mengapa `-through` berlebihan memperlambat mesin STA.</p>
  <h4>Definisi &amp; notasi</h4><p>`set_false_path`: kendala pengecualian yang memerintahkan STA untuk tidak memeriksa setup maupun hold pada jalur yang cocok dengan pola `-from/-through/-to`.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan secara fungsional/formal bahwa jalur target tidak akan pernah mentransisikan data yang ditangkap secara sinkron. 2. Gunakan objek spesifik (`get_cells`, `get_pins`, atau `get_clocks`) pada `-from` dan `-to`. 3. Hindari wildcard lebar seperti `-from *reg*` tanpa verifikasi formal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Register konfigurasi `cfg_mode_reg` hanya ditulis sekali saat boot oleh CPU sebelum blok akselerator diaktifkan. Jalur dari `cfg_mode_reg/CK` menuju datapath berkecepatan 1 GHz boleh diberi `set_false_path -from [get_cells cfg_mode_reg] -to [get_clocks clk_fast]`, asalkan perangkat lunak menjamin `cfg_mode` tidak berubah saat akselerator berjalan. Latihan: Mengapa menuliskan `set_false_path -from [get_clocks clk_a] -to [get_clocks clk_b]` berbahaya bila ada sinyal reset atau kontrol sinkron yang sebenarnya diizinkan menyeberang?</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme SDC false path; verifikasi fungsional formal atas false path menggunakan alat formal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemilihan jalur pada Bab 10 (CDC) dan validasi pengecualian pada Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Bhatnagar (2002), Bab 7; Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menghapus pelanggaran setup yang sulit ditutup pada jalur fungsional dengan menandainya sebagai `false_path`.</p>
  </details>
  <details>
  <summary><h3>B. Multicycle Path (`set_multicycle_path`): Setup Multiplier dan Hold Multiplier</h3></summary>
  <p><strong>Catatan:</strong> Mengatur jalur komputasi yang secara arsitektural diizinkan memakan waktu $N$ siklus clock ($N \ge 2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran tepi capture untuk setup dan hold ketika menerapkan `set_multicycle_path` secara tepat.</p>
  <h4>Poin bahasan</h4><p>Perilaku default alat saat hanya `-setup N` ditulis (hold ikut bergeser ke siklus $N-1$, menyebabkan kegagalan hold!); rumus standar pasangan: `set_multicycle_path N -setup` berpasangan dengan `set_multicycle_path (N-1) -hold`; kasus `-start` vs `-end` untuk rasio frekuensi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Setup Multiplier $N$: menggeser capture edge setup maju menjadi $N \times T_{\text{clk}}$. Hold Multiplier $M$: menggeser capture edge hold mundur $M$ siklus dari posisi referensi baru (sehingga $M = N - 1$ mengembalikan hold check ke $t = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan arsitektur RTL (misal sinyal `enable` setiap $N$ siklus) menjamin register penangkap hanya membaca data pada siklus ke-$N$ dan data input tetap stabil selama $N$ siklus. 2. Terapkan `set_multicycle_path N -setup -from A -to B`. 3. Terapkan `set_multicycle_path [expr N - 1] -hold -from A -to B` (pada domain clock sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pengali 32-bit diberi 2 siklus clock ($T = 1{,}0\text{ ns}$, total anggaran $2{,}0\text{ ns}$). Jika hanya menulis `set_multicycle_path 2 -setup`, setup diperiksa di $t=2{,}0\text{ ns}$, tetapi default STA menggeser hold ke $t=1{,}0\text{ ns}$ (mewajibkan data lambat tiba $> 1{,}0\text{ ns}$!). Dengan menambahkan `set_multicycle_path 1 -hold`, hold dikembalikan ke $t=0\text{ ns}$ dan setup diperiksa di $t=2{,}0\text{ ns}$. Latihan: Untuk multicycle 4 siklus pada clock 500 MHz, tuliskan sepasang perintah SDC lengkapnya dan sebutkan posisi waktu launch/capture untuk setup dan hold.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada domain clock tunggal (`-end` default); kasus multicycle antar-domain clock berbeda frekuensi dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memerlukan disiplin RTL enable (Buku 03) dan memengaruhi prioritas optimasi datapath di Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Bhatnagar (2002), Bab 7; Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menulis `set_multicycle_path N -setup` tanpa menyertakan `set_multicycle_path (N-1) -hold`, yang memicu kegagalan hold ratusan pikodetik atau ribuan buffer hold sia-sia.</p>
  </details>
  <details>
  <summary><h3>C. Kendala Jalur Eksplisit: `set_max_delay` dan `set_min_delay`</h3></summary>
  <p><strong>Catatan:</strong> Membatasi tunda absolut jalur (terutama jalur kombinasional In2Out atau jalur lintas domain asinkron seperti bus Gray-code FIFO).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan `set_max_delay` dan `set_min_delay` (termasuk opsi `-datapath_only` pada PrimeTime) untuk jalur tanpa referensi siklus clock standar.</p>
  <h4>Poin bahasan</h4><p>Kendala jalur In2Out kombinasional murni; membatasi skew jalur bus CDC (misal pointer Gray code FIFO asinkron agar tidak melampaui 1 siklus clock penerima); fungsi `-datapath_only` untuk mengabaikan clock insertion delay; interaksi dengan `set_false_path`.</p>
  <h4>Definisi &amp; notasi</h4><p>`set_max_delay`: menetapkan batas atas absolut tunda jalur. `-datapath_only`: opsi khusus yang mengabaikan clock launch/capture latency saat menghitung tunda jalur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk jalur In2Out tanpa clock, tentukan anggaran tunda maksimum sistem dan terapkan `set_max_delay <val> -from [get_ports in] -to [get_ports out]`. 2. Untuk sinkronizer Gray-code lintas domain asinkron `clkA -> clkB`, terapkan `set_max_delay <T_min> -datapath_only -from ... -to ...` agar skew antar-bit bus tidak melampaui 1 periode clock. 3. Gunakan `set_min_delay` untuk mencegah race pada jalur khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pointer 5-bit Gray-code berpindah dari domain `clkA` ($T=2{,}0\text{ ns}$) ke `clkB` ($T=1{,}25\text{ ns}$). Meskipun kedua clock asinkron, seluruh bit pointer harus tiba dengan selisih waktu maksimal kurang dari periode clock tercepat ($1{,}25\text{ ns}$) agar tidak ada dua bit berubah dalam satu jendela tangkap. Perintahnya: `set_max_delay 1.25 -datapath_only -from [get_cells ptr_gray_reg*] -to [get_cells sync1_reg*]`. Latihan: Mengapa perintah `set_false_path -from clkA -to clkB` tidak boleh menimpa `set_max_delay -datapath_only` pada bus Gray-code?</p>
  <h4>Batas Cakupan</h4><p>Membahas penerapan SDC `max_delay`/`min_delay`; teori pengkodean Gray dan desain FIFO dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi praktis pada Bab 10 untuk sinyal kontrol/data CDC tertentu. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Bhatnagar (2002), Bab 7; Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `set_max_delay` tanpa `-datapath_only` pada domain asinkron, sehingga tunda pohon clock ikut masuk dan membuat batas menjadi tidak realistis.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Pengecualian SDC (Exception Precedence) dan Konflik Kendala</h3></summary>
  <p><strong>Catatan:</strong> Aturan deterministik bagaimana mesin STA menyelesaikan konflik ketika beberapa pengecualian mengenai jalur yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pengecualian mana yang menang apabila `set_false_path`, `set_multicycle_path`, dan `set_max_delay` saling bertumpuk.</p>
  <h4>Poin bahasan</h4><p>Hierarki prioritas jenis pengecualian (`set_false_path` > `set_max_delay`/`set_min_delay` > `set_multicycle_path`); hierarki spesifisitas objek (`pin/port` > `cell` > `clock`); aturan kombinasi `-from`, `-through`, `-to` (3 titik > 2 titik > 1 titik); pemeriksaan `report_exceptions -ignored`.</p>
  <h4>Definisi &amp; notasi</h4><p>Exception Precedence: aturan peringkat SDC untuk menentukan pengecualian aktif saat dua atau lebih aturan berlaku pada jalur yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan jenis: `false_path` mengalahkan `max/min_delay`, dan keduanya mengalahkan `multicycle_path`. 2. Pada jenis yang sama, argumen yang lebih lengkap (`-from -through -to`) menang atas `-from -to`, dan objek pin lebih tinggi daripada objek clock. 3. Jalankan `report_exceptions -ignored` untuk mendeteksi kendala yang tertimpa tanpa disengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika SDC memuat (1) `set_false_path -from [get_clocks clkA] -to [get_clocks clkB]` dan (2) `set_max_delay 1.25 -datapath_only -from [get_pins ptr_reg*/Q] -to [get_pins sync_reg*/D]`, aturan (1) yang bertipe `false_path` memiliki prioritas jenis lebih tinggi dari `max_delay` sehingga aturan (2) akan **diabaikan**! Solusinya, gunakan `set_clock_groups -asynchronous` (yang di PrimeTime tidak menimpa `max_delay` spesifik atau gunakan pengecualian selektif). Latihan: Antara `set_multicycle_path 2 -from [get_clocks clk1] -to [get_clocks clk1]` dan `set_multicycle_path 3 -from [get_cells u_alu/a_reg]`, manakah yang berlaku pada jalur dari `u_alu/a_reg`?</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada semantik resmi SDC/PrimeTime; variasi kecil pada sintesis alat lain perlu diverifikasi lewat `report_exceptions`.</p>
  <h4>Keterkaitan</h4><p>Sangat penting saat mengaudit berkas SDC pada Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Bhatnagar (2002), Bab 7; Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menulis aturan spesifik di bawah aturan umum dan berasumsi urutan baris dalam berkas `.sdc` selalu menentukan siapa yang menang.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Pengecualian: Coverage, Ignored Exceptions, dan Over-Constraining</h3></summary>
  <p><strong>Catatan:</strong> Teknik mengaudit berkas pengecualian SDC agar bersih, cepat dievaluasi, dan bebas dari celah keamanan timing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perintah laporan pengecualian untuk membersihkan kendala yatim (orphaned), duplikat, atau yang memperberat waktu komputasi STA.</p>
  <h4>Poin bahasan</h4><p>Dampak ledakan runtime akibat ratusan `set_false_path -through`; deteksi pengecualian yang tidak mengenai jalur mana pun; risiko `set_max_delay` yang terlalu ketat (*over-constraining*) sehingga P&R membuang daya dan area.</p>
  <h4>Definisi &amp; notasi</h4><p>Ignored/Overridden Exception: pengecualian SDC yang tidak aktif karena tidak ada jalur cocok atau tertimpa pengecualian berprioritas lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan `report_exceptions -ignored` dan `report_exceptions -verbose`. 2. Hapus atau perbaiki pengecualian dengan 0 jalur terpengaruh (biasanya akibat perubahan nama sel pasca-sintesis). 3. Konsolidasikan `-through` yang panjang menjadi objek startpoint/endpoint langsung jika memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada desain SoC 5 juta gerbang, keberadaan 1.200 baris `set_false_path -through [get_pins u_mux/*/Y]` menaikkan waktu proses `update_timing` dari 12 menit menjadi 2,5 jam karena mesin graf harus memelihara *tag* pengecualian terpisah di setiap simpul. Menggantinya dengan `set_case_analysis` atau `-from/-to` pada register kontrol memangkas waktu proses kembali ke 14 menit. Latihan: Mengapa pengubahan nama instansi selama sintesis sering membuat pengecualian `-through [get_pins n_1234]` menjadi tidak berlaku?</p>
  <h4>Batas Cakupan</h4><p>Membahas praktik terbaik pemeliharaan berkas SDC untuk STA; tidak membahas penulisan skrip Tcl tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar periksa pra-signoff di Bab 19 dan 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 8; Bhatnagar (2002), Bab 7; Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ribuan baris pengecualian warisan (*legacy SDC*) yang tidak lagi cocok dengan netlist terbaru tetap berada di skrip signoff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisis Domain Clock Ganda dan Interaksi Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis seluruh skenario lintasan sinyal antar-register yang dipicu oleh dua clock berbeda atau tepi clock yang berbeda.</p>
  <details>
  <summary><h3>A. Jalur Half-Cycle (Rising-to-Falling dan Falling-to-Rising)</h3></summary>
  <p><strong>Catatan:</strong> Analisis setup dan hold pada jalur yang diluncurkan oleh tepi naik dan ditangkap oleh tepi turun (atau sebaliknya) dalam satu clock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung setup slack dan hold slack untuk jalur half-cycle serta memahami pengaruh duty-cycle distortion.</p>
  <h4>Poin bahasan</h4><p>Launch pada $t=0$ dan capture setup pada $t=T/2$; pergeseran capture hold ke $t=0$ (berarti margin hold bertambah atau berkurang? Analisis ketat tepi terdekat sebelumnya $t=-T/2$!); sensitivitas terhadap duty-cycle distortion (DCD) dan clock jitter.</p>
  <h4>Definisi &amp; notasi</h4><p>Half-Cycle Path: jalur sinkron di mana register peluncur dan penangkap dipicu oleh polaritas tepi clock yang berlawanan (posedge ke negedge atau negedge ke posedge).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk posedge-to-negedge (duty cycle 50%), tetapkan $t_{\text{launch}}=0$ dan $t_{\text{capture,setup}} = 0{,}5 T$. 2. Untuk hold, tepi penangkap yang tidak boleh ditimpa berada pada $t_{\text{capture,hold}} = -0{,}5 T$ (sehingga jalur memiliki kelonggaran hold alami sebesar $+0{,}5 T$!). 3. Kurangkan margin DCD pada $0{,}5 T$ jika lebar pulsa high menyusut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada clock $500\text{ MHz}$ ($T=2{,}00\text{ ns}$, duty cycle 45%/55% sehingga tepi turun di $t=0{,}90\text{ ns}$), jalur dari posedge `FF1` ke negedge `FF2` memiliki $t_{\text{capture,setup}} = 0{,}90\text{ ns}$. Jika $AT_{\text{max}} = 0{,}82\text{ ns}$ dan $t_{\text{setup}}+U = 0{,}10\text{ ns}$, maka $Slack_{\text{setup}} = 0{,}90 - 0{,}10 - 0{,}82 = -0{,}02\text{ ns}$ (GAGAL), sedangkan pada hold ($t_{\text{capture,hold}} = -1{,}10\text{ ns}$) tersedia kelonggaran sangat besar ($> 1{,}0\text{ ns}$). Latihan: Hitung waktu capture setup dan hold jika arah jalur dibalik menjadi negedge `FF2` (t=0,90 ns) ke posedge `FF3` (t=2,00 ns).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk jalur half-cycle dalam satu sumber clock; jalur antar-dua clock berbeda dibahas di subbab B–D.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa Bab 7 Subbab E membahas pemeriksaan duty-cycle dan minimum pulse width. (Rujukan utama: Bhasker & Chadha (2009), Bab 8 & Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengira jalur half-cycle lebih rentan terhadap hold violation, padahal jalur half-cycle justru ketat pada setup dan sangat longgar pada hold.</p>
  </details>
  <details>
  <summary><h3>B. Domain Clock Sinkron dengan Rasio Kelipatan (Integer Multiple Clocks)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pasangan tepi launch-capture terburuk ketika sinyal melintas antar-clock seperti $f$ dan $2f$ atau $3f$ yang berasal dari PLL yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung periode efektif untuk setup dan hold pada persilangan domain clock sinkron berkelipatan bulat.</p>
  <h4>Poin bahasan</h4><p>Konsep Least Common Multiple (LCM) atau *base period* dua bentuk gelombang; cara STA menemukan pasangan tepi terdekat yang paling ketat untuk setup; kasus lambat-ke-cepat ($f \to 2f$) vs cepat-ke-lambat ($2f \to f$); pengaturan multicycle khusus bila RTL memakai pulse enable.</p>
  <h4>Definisi &amp; notasi</h4><p>Base Period: kelipatan persekutuan terkecil (LCM) dari periode dua clock sinkron yang berinteraksi. Closest Launch-Capture Pair: pasangan $(t_L, t_C)$ dengan selisih $t_C - t_L > 0$ terkecil untuk setup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rentangkan bentuk gelombang `clk_slow` dan `clk_fast` sepanjang satu Base Period $T_{\text{base}} = \text{LCM}(T_1, T_2)$. 2. Cari semua kemungkinan tepi peluncuran $t_L$ dan tepi penangkapan terdekat setelahnya $t_C > t_L$; nilai $\min(t_C - t_L)$ menjadi syarat setup terketat. 3. Untuk hold, periksa tepi penangkapan tepat sebelum/bersamaan $t_C \le t_L$ agar $\max(t_C - t_L)$ tidak dilanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `clk_100` ($T=10\text{ ns}$) meluncurkan data ke `clk_300` ($T=3{,}33\text{ ns}$), keduanya sefase di $t=0$. Pada $t_L=0$, capture terdekat di `clk_300` adalah $t_C=3{,}33\text{ ns}$ (setup window = $3{,}33\text{ ns}$), dan hold check di $t_C=0$ (hold window = $0\text{ ns}$). Namun jika data dari `clk_300` menuju `clk_100`, pada $t_L=6{,}67\text{ ns}$, capture berikutnya adalah $t_C=10\text{ ns}$ (setup window juga $3{,}33\text{ ns}$!). Bila RTL hanya mengizinkan transfer di tepi $t=0$ dan $t=10$, gunakan `set_multicycle_path 3 -setup -end` dan `-hold 2` dari `clk_100` ke `clk_300`. Latihan: Gambarkan pasangan tepi terketat untuk `clk_A` ($T=4\text{ ns}$) ke `clk_B` ($T=6\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk clock yang memiliki hubungan fase tetap (synchronous); clock non-sinkron dibahas di subbab D.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan penggunaan `-start` dan `-end` pada `set_multicycle_path` (Bab 9). (Rujukan utama: Bhasker & Chadha (2009), Bab 8 & Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengira transfer dari clock lambat ke clock cepat selalu memiliki waktu setup sebesar periode clock lambat.</p>
  </details>
  <details>
  <summary><h3>C. Domain Clock Non-Integer Ratio dan Phase-Shifted Clocks</h3></summary>
  <p><strong>Catatan:</strong> Analisis persilangan sinyal antar-clock berfrekuensi non-kelipatan (misal 200 MHz ke 300 MHz) atau clock bergeser fase (90°, 180°).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas waktu terketat menggunakan LCM pada rasio rasional ($T_1/T_2 = p/q$) dan mengevaluasi kelayakan penutupan timing-nya.</p>
  <h4>Poin bahasan</h4><p>Perhitungan LCM untuk periode $3{,}33\text{ ns}$ dan $5{,}0\text{ ns}$ ($T_{\text{base}}=10\text{ ns}$); jarak antar-tepi yang sangat sempit (misal $1{,}67\text{ ns}$ atau bahkan $0{,}2\text{ ns}$ pada frekuensi tak sebanding); penggunaan pergeseran fase terarah pada antarmuka memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Phase-Shifted Clock: clock dengan frekuensi sama tetapi `-waveform` bergeser sebesar $\Delta \phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan periode dalam satuan bulat (ps) dan hitung $T_{\text{base}} = \text{LCM}(T_A, T_B)$. 2. Evaluasi selisih $t_C - t_L$ untuk seluruh pasangan tepi di dalam $[0, T_{\text{base}}]$. 3. Jika $\min(t_C - t_L)$ terlalu kecil untuk ditutup secara fisik (misal $< 0{,}5\text{ ns}$), nyatakan kedua domain sebagai asinkron dan gunakan CDC FIFO/handshake.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `clk_200` ($T=5{,}0\text{ ns}$) dan `clk_300` ($T=3{,}333\text{ ns}$, atau tepatnya $10/3\text{ ns}$) memiliki $T_{\text{base}}=10{,}0\text{ ns}$. Tepi `clk_200` berada di $\{0, 5, 10\}$ ns; tepi `clk_300` berada di $\{0, 3{,}333, 6{,}667, 10\}$ ns. Pasangan terketat dari `clk_200` ke `clk_300` adalah $t_L=5{,}0\text{ ns} \to t_C=6{,}667\text{ ns}$ dengan jendela setup hanya $1{,}667\text{ ns}$! Dari `clk_300` ke `clk_200`, $t_L=3{,}333\text{ ns} \to t_C=5{,}0\text{ ns}$ juga $1{,}667\text{ ns}$. Latihan: Hitung jendela setup terketat antara `clk_A` ($T=4{,}0\text{ ns}$) dan `clk_B` ($T=5{,}0\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalkulasi pasangan tepi oleh STA; implementasi PLL fraksional dibahas di ranah sirkuit analog.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logis menuju pemisahan domain asinkron pada subbab D. (Rujukan utama: Bhasker & Chadha (2009), Bab 8 & Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua clock dari PLL yang sama dengan frekuensi berbeda (misal 133 MHz dan 200 MHz) aman berinteraksi tanpa memeriksa seberapa sempit celah LCM-nya.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Kelompok Clock (`set_clock_groups`): Asynchronous, Logically Exclusive, dan Physically Exclusive</h3></summary>
  <p><strong>Catatan:</strong> Cara memisahkan domain clock yang tidak saling berinteraksi secara sinkron agar mesin STA tidak mengevaluasi jalur palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih flag yang tepat (`-asynchronous`, `-logically_exclusive`, `-physically_exclusive`) pada `set_clock_groups` beserta implikasinya terhadap analisis crosstalk.</p>
  <h4>Poin bahasan</h4><p>Perbedaan semantik ketiga flag terhadap analisis timing dan analisis crosstalk SI; mengapa `-physically_exclusive` mematikan crosstalk antar-dua clock pada kabel yang sama, sedangkan `-asynchronous` tetap mempertahankan pemeriksaan crosstalk agresor-korban!</p>
  <h4>Definisi &amp; notasi</h4><p>`-asynchronous`: kedua clock berjalan bersamaan secara fisik namun tanpa hubungan fase (crosstalk TETAP aktif). `-logically_exclusive`: secara logika hanya satu aktif dalam satu waktu, tetapi jalur fisik berbeda bisa mengalami kopling. `-physically_exclusive`: tidak mungkin ada bersama di jaringan fisik yang sama (misal dua clock pada satu port/output mux; crosstalk DIMATIKAN).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan `-physically_exclusive` hanya untuk beberapa definisi clock yang berbagi port atau keluaran mux yang sama. 2. Gunakan `-asynchronous` untuk dua osilator/PLL independen yang aktif bersamaan pada chip. 3. Pastikan setiap sinyal yang menyeberangi batas `-asynchronous` telah dilindungi rangkaian CDC (2FF synchronizer / FIFO) sebelum didaftarkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah chip memiliki `clk_spi` (50 MHz) dan `clk_cpu` (800 MHz) dari dua kristal berbeda. Jika desainer keliru memakai `set_clock_groups -physically_exclusive`, mesin SI crosstalk akan mengabaikan kopling kapasitif saat kabel `clk_spi` bersebelahan dengan kabel data domain `clk_cpu`. Perintah yang benar adalah `set_clock_groups -asynchronous -group {clk_spi} -group {clk_cpu}`. Latihan: Mengapa pada keluaran clock mux `u_mux/Y` yang memiliki `gclk_fast` dan `gclk_slow`, flag `-physically_exclusive` adalah pilihan yang tepat?</p>
  <h4>Batas Cakupan</h4><p>Membahas deklarasi `set_clock_groups` pada SDC; teknik verifikasi struktural CDC (seperti SpyGlass CDC) bukan fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan kopling agresor-korban pada Bab 17 (Signal Integrity). (Rujukan utama: Bhasker & Chadha (2009), Bab 8 & Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `-asynchronous` pada clock mux yang seharusnya `-physically_exclusive`, atau sebaliknya memakai `-physically_exclusive` untuk dua osilator berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi Multi-Clock pada Jalur Konvergen (Reconvergent Multi-Clock Paths)</h3></summary>
  <p><strong>Catatan:</strong> Kasus kompleks saat satu register penangkap dapat menerima data dari lebih dari satu domain clock melalui logika mux atau gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario multi-clock konvergen dan memeriksa interaksi `report_timing` antar-kombinasi pasangan clock.</p>
  <h4>Poin bahasan</h4><p>Propagasi banyak *clock tag* pada satu simpul graf STA; bagaimana STA mengevaluasi semua kombinasi `(launch_clk, capture_clk)` di endpoint kecuali diputus oleh `set_clock_groups` atau `case_analysis`; biaya memori dan waktu komputasi saat tag clock menumpuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Clock Tag: penanda identitas clock beserta polaritas tepi yang dibawa oleh setiap berkas nilai $AT$ pada simpul graf timing.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa laporan `report_clock_interaction` untuk melihat matriks seluruh pasangan `(launch_clk, capture_clk)` dalam desain. 2. Pastikan pasangan yang berstatus `timed` memang benar-benar sinkron dan dapat ditutup. 3. Pastikan pasangan `false` atau `async` telah dikonfirmasi oleh arsitek RTL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok kontrol menerima sinyal dari `clk_a` dan `clk_b` melalui gerbang OR menuju `FF_c` yang berclock `clk_c`. Simpul keluaran gerbang OR membawa dua *clock tag* (`clk_a` dan `clk_b`). Jika `clk_a` adalah 100 MHz dan `clk_b` adalah 250 MHz, STA memeriksa dua jalur terpisah ke `FF_c`: `(clk_a -> clk_c)` dan `(clk_b -> clk_c)`. Latihan: Bagaimana `report_clock_interaction` membantu menemukan persilangan domain clock tak terduga yang lupa diberi sinkronizer?</p>
  <h4>Batas Cakupan</h4><p>Membahas pelacakan multi-tag dalam graf STA; desain sinkronizer multidomain dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman penelusuran graf Bab 4 dan audit SDC di Bab 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 8 & Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengira satu simpul graf hanya menyimpan satu nilai $AT$ tunggal, padahal pada sistem multi-clock satu simpul menyimpan vektor nilai per *clock tag*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Timing Berbasis Latch dan Time Borrowing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perilaku waktu elemen sekuensial level-sensitive (D-Latch) serta teknik Time Borrowing (cycle stealing) yang memungkinkan jalur kritis meminjam waktu dari jendela transparan latch.</p>
  <details>
  <summary><h3>A. Perilaku Level-Sensitive Latch: Transparan vs Hold-State dan Arc D-to-Q</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan fundamental antarmuka timing D-Latch dibandingkan D-Flip-Flop, khususnya keberadaan busur transparan D-ke-Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme penangkapan sinyal pada latch saat fase transparan (enable aktif) dan fase penahanan (closing edge), termasuk dua jalur propagasi `CK->Q` dan `D->Q`.</p>
  <h4>Poin bahasan</h4><p>Fase transparan (misal saat clock/gate=1 pada active-high latch); fase latch tertutup (falling edge); busur `D->Q` ketika data tiba di dalam jendela transparan; busur `G->Q` ketika data sudah siap sebelum tepi pembukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Opening Edge ($t_{\text{open}}$): tepi clock saat latch mulai transparan. Closing Edge ($t_{\text{close}}$): tepi clock saat latch menutup dan menahan data. $t_{\text{dq}}$: delay propagasi dari pin D ke Q selama fase transparan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika data tiba sebelum $t_{\text{open}}$, sinyal menunggu di pin D dan diluncurkan pada $t_{\text{open}}$ dengan tunda $t_{\text{gq}}$. 2. Jika data tiba setelah $t_{\text{open}}$ (selama fase transparan), sinyal langsung menembus latch menuju Q dengan tunda $t_{\text{dq}}$! 3. Evaluasi setup dan hold di pin D terhadap $t_{\text{close}}$ latch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah active-high latch beroperasi pada $T=2{,}0\text{ ns}$ ($t_{\text{open}}=0\text{ ns}$, $t_{\text{close}}=1{,}0\text{ ns}$) dengan $t_{\text{gq}}=90\text{ ps}$ dan $t_{\text{dq}}=70\text{ ps}$. Jika data tiba di pin D pada $t=0{,}30\text{ ns}$ (di dalam fase transparan), sinyal keluar di pin Q pada $0{,}30 + 0{,}07 = 0{,}37\text{ ns}$ alih-alih $0{,}09\text{ ns}$. Latihan: Kapan waktu keluar sinyal di pin Q jika data sudah tiba lebih awal pada $t=-0{,}15\text{ ns}$ sebelum $t_{\text{open}}$?</p>
  <h4>Batas Cakupan</h4><p>Membahas model timing single-latch; integrasi rangkaian latch dua-fase (non-overlapping) dibahas pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami perhitungan otomatis time borrowing di subbab B. (Rujukan utama: Weste & Harris (2011), Bab 10; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap latch hanya meluncurkan data pada tepi pembukaan seperti flip-flop, sehingga mengabaikan busur transparan `D->Q`.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Time Borrowing (Cycle Stealing) pada Rangkaian Latch</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana logika lambat di belakang latch dapat melewati batas tepi pembukaan dan 'meminjam' waktu dari jendela transparan latch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar waktu yang dipinjam (*time borrowed*), batas maksimum peminjaman, dan sisa waktu yang tersedia bagi tahap berikutnya.</p>
  <h4>Poin bahasan</h4><p>Definisi $T_{\text{borrow}}$; syarat agar data tetap selesai sebelum $t_{\text{close}} - t_{\text{setup}}$; pengaruh peminjaman waktu terhadap pergeseran $AT$ keluaran Q untuk tahap berikutnya; konsep *negative borrow* (tidak perlu meminjam).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{borrow}} = \max(0,\; AT_{\text{D}} - t_{\text{open}})$. $T_{\text{borrow,max}} = (t_{\text{close}} - t_{\text{open}}) - t_{\text{setup}} - U_{\text{setup}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung waktu kedatangan data $AT_{\text{D}}$ di pin D latch. 2. Bandingkan dengan tepi pembukaan latch $t_{\text{open}}$: jika $AT_{\text{D}} \le t_{\text{open}}$, $T_{\text{borrow}} = 0$. 3. Jika $AT_{\text{D}} > t_{\text{open}}$, waktu yang dipinjam adalah $T_{\text{borrow}} = AT_{\text{D}} - t_{\text{open}}$, dengan batas maksimum tidak melampaui $t_{\text{close}} - t_{\text{setup}}$. 4. Perbarui waktu peluncuran tahap berikutnya menjadi $AT_{\text{Q}} = AT_{\text{D}} + t_{\text{dq}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem $500\text{ MHz}$ ($T=2{,}0\text{ ns}$) menggunakan latch transparan $0\text{--}1{,}0\text{ ns}$ dengan $t_{\text{setup}}=0{,}08\text{ ns}$, $t_{\text{dq}}=0{,}07\text{ ns}$, dan $U=0{,}02\text{ ns}$. Batas pinjam maksimum adalah $1{,}0 - 0{,}08 - 0{,}02 = 0{,}90\text{ ns}$. Jika logika tahap 1 selesai pada $AT_{\text{D}} = 0{,}35\text{ ns}$ (melewati $t_{\text{open}}=0\text{ ns}$), latch meminjam $0{,}35\text{ ns}$ (sah karena $\le 0{,}90\text{ ns}$), dan pin Q meluncur pada $0{,}35 + 0{,}07 = 0{,}42\text{ ns}$, menyisakan anggaran $2{,}0 - 0{,}42 = 1{,}58\text{ ns}$ untuk tahap logika berikutnya. Latihan: Berapa slack setup jika tahap 1 tiba pada $AT_{\text{D}} = 0{,}95\text{ ns}$?</p>
  <h4>Batas Cakupan</h4><p>Membahas kalkulasi analitis time borrowing tanpa batas SDC buatan; pembatasan eksplisit dengan `set_max_time_borrow` dibahas pada subbab E.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemecahan loop latch dan kasus jalur campuran FF-to-Latch (subbab D). (Rujukan utama: Weste & Harris (2011), Bab 10; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu yang dipinjam bersifat 'gratis'; setiap pikodetik yang dipinjam di tahap N secara langsung mengurangi waktu tersedia bagi tahap N+1.</p>
  </details>
  <details>
  <summary><h3>C. Pipeline Latch Dua-Fase (Two-Phase Non-Overlapping Clock) dan Hold Check</h3></summary>
  <p><strong>Catatan:</strong> Analisis jalur antar-latch berfase berlawanan ($\phi_1 \to \phi_2$) serta pencegahan tembusnya data (race-through) selama fase tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung syarat setup dan hold pada rangkaian latch dua-fase (master-slave terpisah atau desain berkecepatan tinggi).</p>
  <h4>Poin bahasan</h4><p>Jalur $\phi_1$-latch ke $\phi_2$-latch; syarat non-overlapping (dead time) antar-fase; bagaimana tumpang tindih fase menimbulkan risiko hold violation antar-latch; perhitungan hold check terhadap closing edge latch peluncur.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_1, \phi_2$: dua fase clock yang aktif bergantian (atau berlawanan polaritas). Race-Through: kondisi saat dua latch berurutan sama-sama transparan sehingga data baru langsung menembus dua tahap sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan fase transparan $\phi_1$ selesai ($t_{\text{close},1}$) sebelum atau bersamaan dengan hold window $\phi_2$ berakhir ($t_{\text{close},2}$? Tidak: hold check antara latch 1 ke latch 2 memeriksa agar peluncuran dari $t_{\text{open},1}$ tidak menimpa data yang ditangkap pada $t_{\text{close},2}$ sebelumnya!). 2. Verifikasi $AT_{\text{D,min}} \ge t_{\text{close,prev}} + t_{\text{hold}} + U_{\text{hold}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Latch L1 aktif high ($0\text{--}1{,}0\text{ ns}$) mendorong Latch L2 aktif low ($1{,}0\text{--}2{,}0\text{ ns}$). Saat L1 baru membuka di $t=0\text{ ns}$, L2 baru saja menutup di $t=0\text{ ns}$ ($t_{\text{close,prev}}$ dari siklus sebelumnya). Jika L1 memiliki $t_{\text{gq,min}} = 0{,}06\text{ ns}$, logika antar-latch $T_{\text{comb,min}} = 0{,}02\text{ ns}$, dan L2 memiliki $t_{\text{hold}} = 0{,}04\text{ ns}$ serta $t_{\text{skew}} = +0{,}06\text{ ns}$ (L2 menutup $60\text{ ps}$ lebih lambat), maka $AT_{\text{min}} = 0{,}08\text{ ns}$ sedangkan $RAT_{\text{min}} = 0{,}06 + 0{,}04 = 0{,}10\text{ ns}$ -> gagal hold $-0{,}02\text{ ns}$! Latihan: Mengapa desain dua-fase non-overlapping dengan jeda mati $100\text{ ps}$ sangat tahan terhadap race-through?</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip STA pada dua-fase latch; sintesis clock generator non-overlapping dibahas pada Buku 02/03.</p>
  <h4>Keterkaitan</h4><p>Menjadi latar belakang penting untuk analisis jalur campuran Flip-Flop dan Latch di subbab D. (Rujukan utama: Weste & Harris (2011), Bab 10; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan rangkaian berbasis latch tidak pernah mengalami hold violation karena dianggap lambat.</p>
  </details>
  <details>
  <summary><h3>D. Jalur Campuran Flip-Flop ke Latch dan Latch ke Flip-Flop</h3></summary>
  <p><strong>Catatan:</strong> Analisis perpindahan sinyal di perbatasan antara domain register flip-flop konvensional dan domain latch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persamaan setup dan hold untuk topologi FF-to-Latch serta Latch-to-FF, termasuk efek ICG (Integrated Clock Gating).</p>
  <h4>Poin bahasan</h4><p>Jalur FF -> Latch (meminjam waktu ke dalam jendela transparan latch); jalur Latch -> FF (waktu Q latch tergantung apakah latch sempat meminjam waktu sebelumnya); kasus khusus ICG latch (mengapa pin EN pada ICG bertindak seperti latch-to-gate timing).</p>
  <h4>Definisi &amp; notasi</h4><p>FF-to-Latch: startpoint tepi clock FF, endpoint latch transparan. Latch-to-FF: startpoint bisa berupa $t_{\text{open}}$ latch atau $AT_{\text{D}} + t_{\text{dq}}$ bila terjadi borrow.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada FF -> Latch: hitung $AT_{\text{D}}$ di input latch dari tepi FF; jika melampaui $t_{\text{open}}$, selisihnya dipinjam dari jendela transparan latch (maksimal hingga $t_{\text{close}} - t_{\text{setup}}$). 2. Pada Latch -> FF: jumlahkan waktu borrow (jika ada) ke waktu mulai jalur menuju FF sehingga tidak terjadi pelanggaran setup di FF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `FF1` (posedge $0\text{ ns}$) menuju active-high latch `L2` ($0\text{--}1{,}0\text{ ns}$? Tidak: bila active-low latch $1{,}0\text{--}2{,}0\text{ ns}$ atau active-high $0\text{--}1{,}0\text{ ns}$ pada siklus $2{,}0\text{ ns}$). Misal `L2` aktif high di $t=2{,}0\text{--}3{,}0\text{ ns}$. Jika logika dari `FF1` ($t=0$) selesai di $t=2{,}3\text{ ns}$, `L2` meminjam $0{,}3\text{ ns}$ (keluar di Q pada $2{,}37\text{ ns}$). Kemudian `FF3` (posedge $4{,}0\text{ ns}$) hanya memiliki sisa waktu $4{,}0 - 2{,}37 = 1{,}63\text{ ns}$ untuk logika setelah `L2`. Latihan: Apa bahaya jika STA menghitung tahap `FF1->L2` dan `L2->FF3` secara terpisah tanpa meneruskan nilai $T_{\text{borrow}}$?</p>
  <h4>Batas Cakupan</h4><p>Membahas interaksi timing umum FF-Latch; pemeriksaan khusus sel ICG dibahas lengkap pada Bab 12 Subbab D.</p>
  <h4>Keterkaitan</h4><p>Langsung melandasi mekanisme clock gating checks pada Bab 12. (Rujukan utama: Weste & Harris (2011), Bab 10; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengira `L2` otomatis memulihkan waktu di pin Q menjadi tepat di $t_{\text{open}}$ meskipun terjadi peminjaman waktu di pin D.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Time Borrowing di SDC dan Penanganan Loop Latch</h3></summary>
  <p><strong>Catatan:</strong> Membatasi peminjaman waktu maksimum pada STA serta menangani siklus umpan balik antar-latch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan `set_max_time_borrow` dan menganalisis konvergensi iterasi pada rantai atau loop latch.</p>
  <h4>Poin bahasan</h4><p>Sintaks `set_max_time_borrow`; mengapa desainer membatasi borrow agar latch tetap punya margin terhadap jitter/variasi; iterasi konvergensi mesin STA pada loop latch (misal 2 atau 3 latch dalam umpan balik); peringatan `TIM-120` atau konvergensi borrow.</p>
  <h4>Definisi &amp; notasi</h4><p>`set_max_time_borrow <val> [get_pins/cells ...]`: batas atas buatan dalam SDC untuk membatasi $T_{\text{borrow}}$ di bawah batas fisik lebar pulsa clock.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika tidak ingin bergantung penuh pada lebar pulsa clock untuk stage margin, tetapkan `set_max_time_borrow [expr 0.35 * $T_clk] [get_cells *latch*]`. 2. Pada loop antar-latch, verifikasi laporan `report_timing -loops` atau konvergensi borrow bahwa total tunda satu putaran loop kurang dari satu periode clock $T_{\text{clk}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain mikroprosesor memakai latch dengan lebar pulsa transparan $0{,}50\text{ ns}$ ($T=1{,}0\text{ ns}$). Untuk melindungi sistem dari variasi DCD $50\text{ ps}$ dan noise catu daya, tim menetapkan `set_max_time_borrow 0.30 [all_registers -level_sensitive]`. Jalur yang mencoba meminjam $0{,}38\text{ ns}$ kini ditandai gagal setup sebesar $-0{,}08\text{ ns}$ agar segera diperbaiki saat sintesis. Latihan: Jelaskan mengapa suatu rantai loop berisi dua latch berfase berlawanan tetap harus memenuhi syarat total delay $\sum d < T_{\text{clk}}$ meskipun masing-masing meminjam waktu.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kendala SDC dan konvergensi graf latch STA; desain mikroarsitektur latch-based pipeline ada di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan latch dan menyambung ke pemeriksaan sekuensial asinkron di Bab 12. (Rujukan utama: Weste & Harris (2011), Bab 10; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan `time_borrow` mencapai 99% lebar pulsa clock sehingga variasi DCD kecil langsung menyebabkan kegagalan fungsi pada silikon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pemeriksaan Recovery, Removal, dan Clock Gating Timing</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua kelas pemeriksaan waktu khusus yang kerap terlupakan pada desain awal: sinyal kontrol asinkron (set/reset) melalui recovery/removal serta keutuhan gerbang clock gating.</p>
  <details>
  <summary><h3>A. Definisi Recovery Time dan Removal Time untuk Sinyal Reset/Preset Asinkron</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pin asinkron (clear/preset) flip-flop tetap memiliki syarat waktu sinkron pada saat pelepasan (de-assertion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan `recovery time` dan `removal time` pada pin kontrol asinkron serta menyetarakan analoginya dengan setup dan hold.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fase assertion (asinkron, langsung memaksa Q) vs fase de-assertion (harus sinkron terhadap tepi clock!); definisi `recovery time` (analog setup sebelum clock); definisi `removal time` (analog hold sesudah clock); risiko metastabilitas saat pelepasan reset berdekatan dengan tepi clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Recovery Time ($t_{\text{rec}}$): waktu minimum sinyal reset asinkron harus dilepas (inaktif) **sebelum** tepi aktif clock berikutnya. Removal Time ($t_{\text{rem}}$): waktu minimum sinyal reset asinkron harus tetap bertahan aktif **sesudah** tepi aktif clock sebelum boleh dilepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi de-assertion reset dengan rumus identik Setup Check: $Slack_{\text{rec}} = (t_{\text{capture}} + T_{\text{ck,cap,min}} - t_{\text{rec}} - U) - AT_{\text{rst,max}}$. 2. Evaluasi agar pelepasan tidak terlambat melewati tepi sebelumnya dengan rumus identik Hold Check: $Slack_{\text{rem}} = AT_{\text{rst,min}} - (t_{\text{capture,hold}} + T_{\text{ck,cap,max}} + t_{\text{rem}} + U)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah flip-flop memiliki `recovery = 0.15 ns` dan `removal = 0.08 ns` untuk sinyal `rst_n` active-low (pelepasan adalah transisi `0 -> 1`). Pada clock $500\text{ MHz}$ ($T = 2{,}00\text{ ns}$, $T_{\text{ck,cap}} = 0{,}40\text{ ns}$, $U = 0{,}05\text{ ns}$), sinyal `rst_n` dilepas pada $AT_{\text{rst,max}} = 2{,}10\text{ ns}$. Maka $RAT_{\text{rec}} = 2{,}00 + 0{,}40 - 0{,}15 - 0{,}05 = 2{,}20\text{ ns}$, sehingga $Slack_{\text{rec}} = +0{,}10\text{ ns}$ (LULUS). Latihan: Jika sinyal `rst_n` berasal dari domain luar asinkron tanpa sinkronizer pelepasan reset, mengapa seluruh chip terancam keluar dari reset pada siklus clock yang berbeda-beda?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemeriksaan STA recovery/removal; desain rangkaian Reset Synchronizer (asynchronous assert, synchronous de-assert) dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan dari pemeriksaan setup/hold standar di Bab 3. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memasang `set_false_path` pada seluruh pohon reset tanpa menyadari bahwa fase pelepasan (*de-assertion*) wajib sinkron dan lolos recovery/removal.</p>
  </details>
  <details>
  <summary><h3>B. Mengaktifkan dan Memverifikasi Recovery/Removal Checks di PrimeTime/OpenSTA</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan variabel mesin STA untuk mengaktifkan pemeriksaan recovery/removal serta cara membaca laporannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi variabel `enable_recovery_removal_arcs`, memfilter laporan recovery/removal, dan mengevaluasi jalur reset berfanout besar.</p>
  <h4>Poin bahasan</h4><p>Variabel `timing_enable_recovery_removal_arcs` (di OpenSTA atau PrimeTime `enable_recovery_removal_arcs`); perintah `report_timing -recovery` dan `-removal`; tantangan pohon reset dengan ribuan fanout (buffer tree reset vs CTS); perlakuan khusus pada reset sinkron.</p>
  <h4>Definisi &amp; notasi</h4><p>Reset Tree: jaringan buffer yang mendistribusikan sinyal `rst_n` dari Reset Synchronizer ke ribuan flip-flop tujuan dengan tunda dan skew terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan variabel pemeriksaan recovery/removal bernilai `true` pada skrip STA signoff. 2. Pastikan sinyal reset berasal dari Reset Synchronizer pada domain clock yang sama (bukan langsung dari port eksternal asinkron tanpa kendala). 3. Periksa pelanggaran dengan `report_checks -path_delay min_max` atau `report_timing -delay_type recovery`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok memiliki 15.000 register yang menerima `rst_n` dari satu Reset Synchronizer pada clock $400\text{ MHz}$ ($T=2{,}5\text{ ns}$). Karena jaringan reset belum dibuat seimbang (unbuffered), ujung terjauh menerima pelepasan `rst_n` pada $2{,}85\text{ ns}$ sementara ujung terdekat pada $0{,}45\text{ ns}$, memicu kegagalan recovery sebesar $-0{,}45\text{ ns}$. Solusinya ialah membangun *reset tree* seimbang atau menerapkan multi-cycle pada pelepasan reset jika diizinkan arsitektur. Latihan: Mengapa pada pin reset sinkron biasa, alat STA hanya memeriksa `setup`/`hold` standar dan tidak memeriksa `recovery`/`removal`?</p>
  <h4>Batas Cakupan</h4><p>Membahas konfigurasi dan pelaporan STA; strategi buffering fisik reset tree ada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan skrip signoff di Bab 19 dan penutupan timing Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah `enable_recovery_removal_arcs` aktif di skrip sintesis/STA, sehingga pelanggaran pelepasan reset baru ketahuan saat gate-level simulation.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Data-to-Data Timing (`set_data_check`) dan Non-Sequential Checks</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat waktu relatif antara dua sinyal data atau kontrol tanpa melibatkan elemen clock standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan `set_data_check` untuk memverifikasi syarat skew atau setup/hold antar-dua pin sinyal non-clock.</p>
  <h4>Poin bahasan</h4><p>Kasus penggunaan `set_data_check` (misal antarmuka bus paralel asinkron, sinyal strobe-to-data pada memori eksternal, atau kontrol mux bebas glitch); parameter `-setup` dan `-hold` pada `set_data_check`; perbedaan perilaku pergeseran siklus default dibanding FF check (`-from` sebagai related pin, `-to` sebagai constrained pin).</p>
  <h4>Definisi &amp; notasi</h4><p>`set_data_check`: kendala SDC untuk menentukan hubungan setup dan hold relatif antara dua pin non-clock pada siklus yang sama (zero-cycle check).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan sinyal referensi (`-from pin_ref`) dan sinyal yang dikendala (`-to pin_data`). 2. Terapkan `set_data_check -from [get_pins ...] -to [get_pins ...] -setup <val>` dan `-hold <val>`. 3. Verifikasi bahwa pemeriksaan berjalan pada tepi/siklus yang sama (bukan bergeser satu periode seperti FF-to-FF).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok analog/mixed-signal (ADC macro) mensyaratkan sinyal kontrol `gain_sel[1:0]` stabil minimal $0{,}25\text{ ns}$ sebelum dan $0{,}15\text{ ns}$ sesudah tepi sinyal `sample_strobe` (keduanya berasal dari logika internal). Kendalanya ditulis `set_data_check -from [get_pins u_adc/sample_strobe] -to [get_pins u_adc/gain_sel*] -setup 0.25` dan `-hold 0.15`. Latihan: Apa perbedaan antara pemeriksaan `set_data_check` dengan `set_max_delay` ketika membatasi kedatangan dua sinyal kontrol?</p>
  <h4>Batas Cakupan</h4><p>Membahas kendala SDC `set_data_check` pada STA; tidak membahas desain blok analog/mixed-signal.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai bersamaan dengan pemeriksaan I/O dan clock gating di subbab D. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Tertukar menempatkan pin referensi di `-to` dan pin data di `-from` pada perintah `set_data_check`.</p>
  </details>
  <details>
  <summary><h3>D. Clock Gating Checks: Gerbang AND/OR Kombinasional vs Sel ICG Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme verifikasi waktu agar sinyal `enable` tidak berubah saat clock sedang aktif (mencegah glitch atau pemotongan pulsa clock).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara STA memeriksa clock gating pada gerbang AND/OR sederhana serta pada sel ICG berbasis latch.</p>
  <h4>Poin bahasan</h4><p>Bahaya glitch pada gerbang AND clock gating; syarat `active-high` vs `active-low` clock gating check (`set_clock_gating_check`); bagaimana sel Integrated Clock Gating (ICG) mengubah jendela pemeriksaan dari tepi aktif ke tepi tak-aktif menggunakan latch internal; membaca laporan `report_clock_gating_check`.</p>
  <h4>Definisi &amp; notasi</h4><p>Clock Gating Check: pemeriksaan setup dan hold pada pin `enable` sebuah gerbang clock gating terhadap sinyal `clock` agar tidak memicu pulsa palsu (runt pulse). ICG: Integrated Clock Gating cell (kombinasi latch + AND/OR).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada gerbang AND (`CLK & EN`), sinyal `EN` hanya boleh berubah saat `CLK = 0` (diperiksa setup sebelum tepi naik `CLK` dan hold sesudah tepi turun `CLK`). 2. Pada sel ICG (`latch_n + AND`), latch menahan `EN` saat `CLK = 1` dan transparan saat `CLK = 0`, sehingga syarat `EN` hanyalah setup/hold terhadap tepi naik/turun sesuai polaritas latch di dalam `.lib` ICG. 3. Periksa dengan `report_clock_gating_check`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada clock $1\text{ GHz}$ ($T=1{,}0\text{ ns}$, pulsa high $0{,}5\text{ ns}$), suatu ICG sel aktif-high memiliki $t_{\text{setup,EN}} = 60\text{ ps}$ sebelum tepi naik clock ($t=1{,}0\text{ ns}$) dan $t_{\text{hold,EN}} = 30\text{ ps}$ sesudah tepi naik ($t=0\text{ ns}$). Jika logika pembangkit `EN` dari `FF1` terlambat tiba di $t=0{,}97\text{ ns}$, `Slack_setup` ICG bernilai $1{,}0 - 0{,}06 - 0{,}97 = -0{,}03\text{ ns}$ (GAGAL!). Latihan: Mengapa pemeriksaan clock gating pada gerbang AND murni tanpa latch menyisakan waktu paruh siklus (half-cycle) atau risiko glitch jika `EN` berubah saat `CLK = 1`?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis timing clock gating oleh STA; teknik penghematan daya dinamis dengan ICG dibahas pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip latch Bab 11 dengan kendala I/O dan optimasi Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pin `EN` pada sel ICG saat mengoptimalkan timing jalur data, padahal jalur menuju `ICG/EN` sering menjadi jalur paling kritis dalam chip!</p>
  </details>
  <details>
  <summary><h3>E. Pin Slew, Minimum Period, dan Pemeriksaan Timing Makro (SRAM/PLL/SerDes)</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan kendala waktu khusus yang terdapat pada blok hard-macro seperti SRAM compiler dan blok antarmuka kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kendala `min_period`, `min_pulse_width`, serta aturan setup/hold pin alamat/data/WE pada hard-macro SRAM.</p>
  <h4>Poin bahasan</h4><p>Pembacaan model Liberty `.lib` untuk SRAM (timing arc dari `CLK` ke `ADDR/DATA/CEN/WEN`); pemeriksaan `min_period` pada port clock makro; kasus *transparent read* atau *write-through* SRAM; penanganan macro pin dengan `max_transition` ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>`min_period`: batas periode clock terpendek yang diizinkan pada sebuah blok makro agar siklus precharge dan sense-amplifier internal selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Muat `.lib` khusus corner untuk setiap makro SRAM/ROM. 2. Pastikan `check_timing` tidak melaporkan `no_clock` pada pin clock makro. 3. Periksa `report_min_period`, `report_min_pulse_width`, dan jalur masuk (`Reg2Macro`) serta jalur keluar (`Macro2Reg`) yang biasanya memiliki `t_cq` makro cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah makro SRAM 32 KB memiliki `t_cq_max = 0.65 ns` dan `min_period = 1.10 ns`. Jika SoC mencoba menjalankan blok pada $1\text{ GHz}$ ($T = 1{,}00\text{ ns}$), meskipun semua jalur logika sekitar memiliki slack positif, `report_min_period` akan menandai pelanggaran $-0{,}10\text{ ns}$ pada pin `u_sram/CLK` karena siklus internal SRAM tidak sanggup beroperasi di atas $909\text{ MHz}$. Latihan: Mengapa jalur dari keluaran data SRAM (`Q`) ke register penangkap pertama sering menjadi pembatas frekuensi puncak SoC?</p>
  <h4>Batas Cakupan</h4><p>Membahas verifikasi timing antarmuka black-box makro pada STA; arsitektur internal sel 6T SRAM dibahas di buku memori.</p>
  <h4>Keterkaitan</h4><p>Merupakan bagian tak terpisahkan dari signoff SoC pada Bab 16 dan 19. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelanggaran `min_period` pada makro SRAM dapat diperbaiki dengan mengecilkan ukuran gerbang di sekitarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Graph-Based Analysis (GBA) vs Path-Based Analysis (PBA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sumber pesimisme bawaan pada penelusuran graf GBA dan bagaimana Path-Based Analysis (PBA) memulihkan margin timing secara aman saat signoff tanpa mengubah netlist.</p>
  <details>
  <summary><h3>A. Sumber Pesimisme pada Graph-Based Analysis (GBA)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penggabungan nilai max/min di setiap simpul graf GBA menghasilkan nilai slew dan delay yang lebih buruk dari kenyataan jalur tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif bagaimana *slew merging* pada gerbang multi-input dalam GBA menciptakan pesimisme buatan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme `max_slew` merging di keluaran gerbang konvergen pada GBA; kasus jalur cepat memiliki slew lambat atau jalur lambat membawa slew terburuk dari jalur lain yang tidak dilalui; efek berganda pada delay sel hilir (NLDM/CCS) dan crosstalk.</p>
  <h4>Definisi &amp; notasi</h4><p>GBA: Graph-Based Analysis (evaluasi satu kali lintas topologis di mana setiap simpul hanya menyimpan slew terburuk dari seluruh fanin-nya). Slew Merging: pemilihan $S_{\text{out,max}} = \max_i(S_{\text{out},i})$ pada titik konvergensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada gerbang dengan 2 input (misal NAND2): input A tiba pada $t_A = 0{,}80\text{ ns}$ dengan output slew $S_{A,\text{out}} = 25\text{ ps}$; input B tiba pada $t_B = 0{,}50\text{ ns}$ dengan output slew $S_{B,\text{out}} = 95\text{ ps}$. 2. GBA mengambil $AT_{\text{max}} = 0{,}80\text{ ns}$ (dari A) dan $S_{\text{max}} = 95\text{ ps}$ (dari B) sebagai satu paket ke gerbang berikutnya! 3. Akibatnya jalur A mewarisi penalti slew lambat milik jalur B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kasus di atas, gerbang hilir `BUF_X2` memiliki delay $35\text{ ps}$ jika $S_{\text{in}} = 25\text{ ps}$, tetapi memiliki delay $68\text{ ps}$ jika $S_{\text{in}} = 95\text{ ps}$. GBA menyimpulkan $AT$ setelah `BUF_X2` adalah $0{,}80 + 0{,}068 = 0{,}868\text{ ns}$, padahal di sepanjang jalur nyata melalui A, nilainya hanya $0{,}80 + 0{,}035 = 0{,}835\text{ ns}$ (pesimisme GBA $= 33\text{ ps}$ per tingkat!). Latihan: Jelaskan apakah fenomena slew merging pada GBA juga dapat membuat analisis hold menjadi terlalu pesimistis (`min_slew` dari jalur berbeda).</p>
  <h4>Batas Cakupan</h4><p>Membahas sumber pesimisme graf GBA; perhitungan ulang per-jalur dibahas pada subbab B–D.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa signoff chip modern wajib menjalankan PBA setelah GBA. (Rujukan utama: Synopsys (2023), PrimeTime User Guide (GBA & PBA); Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengira pesimisme GBA hanya berasal dari OCV/CRPR, padahal slew merging dan AOCV depth merging di simpul graf juga menyumbang puluhan pikodetik.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Path-Based Analysis (PBA) dan Kalkulasi Ulang Slew Spesifik Jalur</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana PBA menelusuri ulang jalur-jalur gagal GBA satu per satu dengan slew, AOCV depth, dan crosstalk window yang terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan langkah kerja mesin PBA dalam menghitung ulang delay sejati suatu jalur dari startpoint ke endpoint.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi kandidat jalur terburuk dari hasil GBA; penonaktifan slew merging dari cabang samping (side-inputs); evaluasi ulang cell delay, wire slew, AOCV/POCV, dan CRPR khusus untuk rantai sel jalur tersebut; perbandingan hasil GBA vs PBA.</p>
  <h4>Definisi &amp; notasi</h4><p>PBA: Path-Based Analysis (analisis ulang jalur individual yang menggunakan slew aktual dari arc pendahulu di jalur itu saja, tanpa pencampuran dari cabang lain).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan GBA untuk mengidentifikasi seluruh endpoint dengan $Slack_{\text{GBA}} < \text{threshold}$ (misal $+50\text{ ps}$). 2. Untuk setiap jalur kandidat, hitung ulang maju dari startpoint ke endpoint: pakai output slew murni dari arc sebelumnya di jalur tersebut sebagai input slew arc berikutnya. 3. Hitung ulang AOCV depth berdasarkan jumlah tingkat aktual jalur tersebut dan evaluasi ulang slack PBA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain memiliki 142 jalur dengan $Slack_{\text{GBA}}$ antara $-0{,}06\text{ ns}$ hingga $0{,}00\text{ ns}$. Setelah dievaluasi dengan PBA (`report_timing -pba_mode path`), 118 jalur langsung pulih menjadi positif ($+0{,}01\text{ ns}$ hingga $+0{,}09\text{ ns}$) karena hilangnya penalti *slew merging* dan *AOCV depth* konvergen, menyisakan hanya 24 jalur pelanggaran sejati untuk diperbaiki ECO! Latihan: Jika suatu jalur tunggal hanya melewati gerbang 1-input (buffer/inverter) tanpa percabangan konvergen, apakah nilai slack PBA akan berbeda jauh dari GBA?</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep dan mekanisme PBA; batasan jumlah jalur (`max_paths`) dan runtime dibahas di subbab C.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan mode pelaporan `-pba_mode path` dan `exhaustive` di PrimeTime (Bab 19). (Rujukan utama: Synopsys (2023), PrimeTime User Guide (GBA & PBA); Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan PBA untuk menutup pelanggaran $-0{,}40\text{ ns}$ yang terlalu besar; PBA umumnya hanya memulihkan 5%–15% dari total delay jalur akibat slew/AOCV/SI.</p>
  </details>
  <details>
  <summary><h3>C. Mode PBA di Industri: `path` vs `exhaustive` dan Bahaya Path Pruning</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan antara mode PBA standar (`path`) yang hanya mengevaluasi N-jalur teratas GBA vs mode `exhaustive` yang menjamin tidak ada jalur tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode PBA yang tepat sesuai tahap verifikasi serta menjelaskan risiko jika `max_paths` pada mode `path` terlalu kecil.</p>
  <h4>Poin bahasan</h4><p>Kelemahan mode `-pba_mode path` (urutan peringkat jalur di GBA bisa berubah di PBA sehingga jalur peringkat ke-501 di GBA mungkin lebih buruk dari peringkat ke-1 setelah PBA); prinsip mode `exhaustive` (pencarian cabang-dan-batas / branch-and-bound pada graf); trade-off waktu komputasi dan memori.</p>
  <h4>Definisi &amp; notasi</h4><p>`-pba_mode path`: menghitung ulang tepat $N$ jalur terburuk hasil GBA. `-pba_mode exhaustive`: mencari jalur terburuk PBA sejati di seluruh graf menggunakan *bounding* agar tidak melewatkan jalur mana pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selama iterasi desain harian, gunakan `-pba_mode path -max_paths 50` untuk memeriksa jalur kritis utama dengan cepat. 2. Pada tahap signoff pra-tapeout, wajib jalankan `-pba_mode exhaustive` pada semua grup jalur yang mendekati nol atau gagal di GBA. 3. Pastikan tidak ada endpoint baru yang muncul gagal di mode `exhaustive`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada satu endpoint, Jalur 1 memiliki $Slack_{\text{GBA}} = -40\text{ ps}$ (terburuk di GBA karena tercemar slew cabang samping $90\text{ ps}$), sedangkan Jalur 2 memiliki $Slack_{\text{GBA}} = -25\text{ ps}$ (slew asli). Saat dicek dengan `-pba_mode path -max_paths 1`, hanya Jalur 1 yang dicek ulang dan membaik menjadi $+15\text{ ps}$, lalu mesin melapor LULUS - padahal Jalur 2 tetap $-25\text{ ps}$! Mode `exhaustive` mendeteksi Jalur 2 secara otomatis. Latihan: Jelaskan bagaimana algoritma branch-and-bound pada mode `exhaustive` menghindari penelusuran seluruh jutaan jalur eksponensial.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan mode PBA pada mesin STA komersial/terbuka; implementasi internal struktur data C++ di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Merupakan standar wajib sebelum menyatakan signoff selesai di Bab 20. (Rujukan utama: Synopsys (2023), PrimeTime User Guide (GBA & PBA); Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Memakai `-pba_mode path -max_paths 1` per endpoint saat signoff lalu langsung menyatakan chip bebas pelanggaran.</p>
  </details>
  <details>
  <summary><h3>D. Dampak PBA terhadap Analisis Crosstalk (SI) dan AOCV/POCV</h3></summary>
  <p><strong>Catatan:</strong> Sinergi pemulihan margin ketika PBA digabungkan dengan pembaruan jendela crosstalk dan kedalaman logika AOCV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana PBA memangkas pesimisme berlapis yang berasal dari kombinasi GBA slew, AOCV depth, dan crosstalk arrival window.</p>
  <h4>Poin bahasan</h4><p>Pelebaran *arrival window* (jendela waktu transisi) pada GBA yang membuat banyak agresor crosstalk dianggap aktif bersamaan; penyempitan jendela transisi pada PBA sehingga beberapa agresor tidak lagi tumpang tindih; peningkatan kedalaman jalur aktual pada AOCV.</p>
  <h4>Definisi &amp; notasi</h4><p>Arrival Window: rentang waktu $[AT_{\text{min}}, AT_{\text{max}}]$ di mana suatu net berpotensi beralih, dipakai untuk memeriksa tumpang tindih dengan net agresor di sebelahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dalam GBA, nilai $AT_{\text{min}}$ berasal dari jalur tercepat dan $AT_{\text{max}}$ dari jalur terlambat, memperlebar arrival window net. 2. Dalam PBA, satu jalur spesifik memiliki rentang transisi sempit karena hanya ada satu rantai logika yang ditelusuri. 3. Hitung ulang delta-delay SI hanya dengan agresor yang jendelanya masih beririsan dengan jalur PBA tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah net korban dalam GBA memiliki arrival window $[0{,}45,\; 1{,}15]\text{ ns}$ (lebar $700\text{ ps}$), sehingga terkena kopling dari 3 net agresor sekaligus (delta delay $+48\text{ ps}$). Saat dievaluasi dalam konteks satu jalur PBA kritis, transisi di net tersebut hanya terjadi di sekitar $[1{,}08,\; 1{,}15]\text{ ns}$, di mana hanya 1 agresor yang aktif bersamaan (delta delay turun menjadi $+16\text{ ps}$). Latihan: Mengapa perbaikan margin terbesar dari PBA biasanya terlihat pada desain node lanjut ($\le 16\text{ nm}$) dengan SI dan AOCV aktif?</p>
  <h4>Batas Cakupan</h4><p>Membahas interaksi PBA dengan SI dan AOCV; teori kopling kapasitif Miller dibahas terpisah di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13 langsung dengan Bab 15 (AOCV/POCV) dan Bab 17 (SI). (Rujukan utama: Synopsys (2023), PrimeTime User Guide (GBA & PBA); Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan PBA tanpa mengaktifkan `si_enable_analysis` atau re-evaluasi CRPR per-jalur.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Tetap Menggunakan GBA vs PBA dalam Alur Desain dan ECO</h3></summary>
  <p><strong>Catatan:</strong> Strategi praktis menentukan kapan pengoptimalan P&R harus menargetkan kelulusan GBA vs kapan kelulusan PBA sudah sah untuk tapeout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kebijakan target margin desain (GBA during P&R, PBA at signoff) untuk menghindari over-design daya dan area sekaligus menjaga keamanan produksi.</p>
  <h4>Poin bahasan</h4><p>Mengapa alat P&R (placement/routing) mengoptimalkan berdasarkan GBA (kecepatan iterasi); bahaya jika desainer memaksa $WNS_{\text{GBA}} \ge 0$ terlalu agresif (area dan daya melonjak oleh buffer berlebih); kebijakan umum: target GBA ringan (misal $\ge -30\text{ ps}$) lalu validasi ketat PBA $= 0\text{ ps}$ saat signoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Signoff Closure Target: kriteria kelulusan akhir sebelum GDSII dikirim ke foundry (umumnya $WNS_{\text{PBA}} \ge 0$ pada seluruh corner MMMC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada tahap Place & Route, gunakan GBA untuk kecepatan dan dorong WNS mendekati nol atau sedikit negatif dalam batas kemampuan pemulihan PBA. 2. Pada tahap ECO Timing Signoff, jalankan PBA exhaustive untuk menyaring hanya pelanggaran sejati. 3. Perbaiki sisa pelanggaran PBA tersebut dengan ECO minimal agar tidak merusak routing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok SoC 2 GHz setelah routing memiliki 85 endpoint gagal di GBA (WNS $-42\text{ ps}$), namun semuanya lulus pada PBA exhaustive ($WNS_{\text{PBA}} = +4\text{ ps}$). Jika insinyur memaksa menutup GBA menjadi $0\text{ ps}$, alat ECO harus menyisipkan ribuan sel LVT berdaya bocor tinggi; sebaliknya dengan menerima kelulusan PBA exhaustive yang terverifikasi, daya statis blok hemat 14% dan siap tapeout. Latihan: Sebutkan syarat mutlak agar kelulusan PBA dapat diterima sebagai pengganti GBA pada signoff.</p>
  <h4>Batas Cakupan</h4><p>Membahas kebijakan alur engineering STA; eksekusi perintah ECO fisik dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman pengambilan keputusan pada studi kasus signoff di Bab 20. (Rujukan utama: Synopsys (2023), PrimeTime User Guide (GBA & PBA); Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil PBA yang tidak exhaustive saat optimasi, sehingga jalur tersembunyi gagal di silikon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: On-Chip Variation (OCV) dan Common Path Pessimism Removal (CRPR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan variasi manufaktur intra-die (dalam satu keping silikon yang sama), pemodelan derating OCV klasik, serta keharusan menghapus pesimisme buatan pada jalur clock bersama melalui CRPR.</p>
  <details>
  <summary><h3>A. Sumber Fisik Variasi Dalam-Die (Intra-Die Variation): Proses, Tegangan, dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua transistor identik di dalam satu chip yang sama tidak pernah memiliki kecepatan persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan komponen variasi sistematik dan acak pada satu die (L-eff, Vth, IR drop lokal, gradien termal) yang memicu kebutuhan OCV.</p>
  <h4>Poin bahasan</h4><p>Variasi die-to-die / wafer-to-wafer (dimodelkan oleh corner PVT) vs variasi within-die / on-chip (dimodelkan oleh OCV); variasi panjang kanal gerbang ($L_{\text{eff}}$), fluktuasi dopan acak (RDF), ketebalan oksida, IR drop dinamis pada jalur clock, dan hotspot suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Inter-Die Variation: variasi antar-chip/wafer yang berbeda. Intra-Die (On-Chip) Variation (OCV): variasi lokal antar-transistor atau antar-kawat di dalam satu keping chip yang sama pada saat yang bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Corner PVT global menangkap variasi antar-chip (semua lambat atau semua cepat). 2. OCV memodelkan ketidakseimbangan lokal di dalam satu chip: misalnya jalur peluncur data sedikit lebih lambat dari rata-rata sementara jalur clock penangkap sedikit lebih cepat dari rata-rata. 3. Terapkan faktor derating terpisah untuk jalur `late` dan jalur `early`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada corner SS (Slow-Slow, $0{,}72\text{ V}, 125^\circ\text{C}$), sebuah chip sudah berada pada kondisi terburuk global. Namun akibat *IR drop* lokal sebesar $35\text{ mV}$ di area ALU dan perbedaan ketebalan metal, jalur data mengalami perlambatan tambahan $+6\%$ dibanding jalur clock penangkap di sisi lain blok. Tanpa OCV, STA mengasumsikan seluruh chip seragam $100\%$ sama persis. Latihan: Jelaskan perbedaan antara *random variation* (misal RDF) dan *systematic variation* (misal gradien IR drop) pada satu die.</p>
  <h4>Batas Cakupan</h4><p>Membahas asal-usul fisik OCV dari sudut pandang pemodelan STA; fisika semikonduktor variasi RDF ada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi penerapan `set_timing_derate` di subbab B. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mengira menjalankan analisis pada dua corner ekstrem (SS dan FF) sudah cukup tanpa perlu mengaktifkan OCV di masing-masing corner.</p>
  </details>
  <details>
  <summary><h3>B. Flat OCV (`set_timing_derate`) untuk Analisis Setup dan Hold</h3></summary>
  <p><strong>Catatan:</strong> Cara kerja faktor pengali konstan (flat derate) pada sel dan net untuk sudut early dan late dalam mode OCV klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arrival time dan slack saat `set_timing_derate -early` dan `-late` diterapkan pada jalur data dan jalur clock.</p>
  <h4>Poin bahasan</h4><p>Sintaks `set_timing_derate -early <f_e>` dan `-late <f_l>`; pemisahan `-cell_delay` dan `-net_delay` serta `-clock` dan `-data`; skenario Setup (launch clock & data pakai `late`, capture clock pakai `early`); skenario Hold (launch clock & data pakai `early`, capture clock pakai `late`).</p>
  <h4>Definisi &amp; notasi</h4><p>Timing Derate Factor: pengali skalar terhadap delay nominal ($d_{\text{late}} = f_{\text{late}} \cdot d_{\text{nom}}$, $d_{\text{early}} = f_{\text{early}} \cdot d_{\text{nom}}$), dengan $f_{\text{late}} \ge 1{,}0$ dan $f_{\text{early}} \le 1{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk Setup: kalikan `launch_clock` dan `data_path` dengan $f_{\text{late}}$ (misal $1{,}08$), serta kalikan `capture_clock` dengan $f_{\text{early}}$ (misal $0{,}92$). 2. Untuk Hold: kalikan `launch_clock` dan `data_path` dengan $f_{\text{early}}$ ($0{,}92$), serta kalikan `capture_clock` dengan $f_{\text{late}}$ ($1{,}08$). 3. Catat bahwa `t_setup` dan `t_hold` register tidak ikut di-derate kecuali diatur khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur memiliki $T_{\text{clk}}=2{,}00\text{ ns}$, $T_{\text{ck,L}}=0{,}50\text{ ns}$, $T_{\text{ck,C}}=0{,}50\text{ ns}$, $T_{\text{data}}=1{,}30\text{ ns}$, $t_{\text{setup}}=0{,}08\text{ ns}$, $U=0{,}02\text{ ns}$. Tanpa OCV, $Slack_{\text{setup}} = (2{,}00 + 0{,}50 - 0{,}08 - 0{,}02) - (0{,}50 + 1{,}30) = 2{,}40 - 1{,}80 = +0{,}60\text{ ns}$. Dengan Flat OCV ($f_{\text{late}}=1{,}10, f_{\text{early}}=0{,}90$): $AT_{\text{max}} = 1{,}10(0{,}50 + 1{,}30) = 1{,}98\text{ ns}$ dan $RAT_{\text{max}} = 2{,}00 + 0{,}90(0{,}50) - 0{,}08 - 0{,}02 = 2{,}35\text{ ns}$, sehingga $Slack_{\text{setup}} = +0{,}37\text{ ns}$ (turun $230\text{ ps}$!). Latihan: Hitung hold slack untuk jalur yang sama dengan $T_{\text{data,min}}=0{,}10\text{ ns}$, $t_{\text{hold}}=0{,}04\text{ ns}$, sebelum dan sesudah Flat OCV ($1{,}10 / 0{,}90$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada Flat OCV klasik; keterbatasan pengali konstan terhadap jumlah tahap logika diatasi oleh AOCV/POCV di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Langsung memicu munculnya Common Path Pessimism yang harus dibersihkan pada subbab C. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menerapkan `-late 1.10` pada capture clock saat setup atau `-early 0.90` pada capture clock saat hold (terbalik arahnya).</p>
  </details>
  <details>
  <summary><h3>C. Common Path Pessimism (CPP) dan Algoritma CRPR/CPPR</h3></summary>
  <p><strong>Catatan:</strong> Mengapa Flat OCV secara keliru menerapkan faktor `late` dan `early` sekaligus pada segmen pohon clock yang sama, serta bagaimana CRPR memperbaikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kredit CRPR (Common Path Pessimism Removal) secara eksak dari tunda early dan late di segmen jalur clock bersama.</p>
  <h4>Poin bahasan</h4><p>Mustahilnya satu buffer clock bersama menjadi cepat dan lambat secara bersamaan pada satu siklus hold (atau jalur sama); rumus $CRPR_{\text{credit}} = T_{\text{common,late}} - T_{\text{common,early}}$; penambahan kredit CRPR pada slack setup dan hold; aktivasi `timing_remove_clock_reconvergence_pessimism`.</p>
  <h4>Definisi &amp; notasi</h4><p>CPP: Common Path Pessimism (selisih tunda buatan antara versi `late` dan `early` pada segmen common path hingga titik divergensi). CRPR (Synopsys) / CPPR (Cadence): mekanisme mengembalikan selisih tersebut ke dalam slack.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi *common point* pada pohon clock antara launch FF dan capture FF. 2. Hitung $T_{\text{common,late}}$ dan $T_{\text{common,early}}$ dari sumber clock hingga *common point*. 3. Hitung $CRPR = T_{\text{common,late}} - T_{\text{common,early}}$. 4. Tambahkan $+CRPR$ ke dalam $Slack_{\text{setup}}$ dan $+CRPR$ ke dalam $Slack_{\text{hold}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh di Subbab B, misalkan $0{,}40\text{ ns}$ dari total $0{,}50\text{ ns}$ clock latency merupakan *common path* bersama hingga titik percabangan terakhir (`B4`). Dengan derate $1{,}10 / 0{,}90$: $T_{\text{common,late}} = 1{,}10(0{,}40) = 0{,}44\text{ ns}$ dan $T_{\text{common,early}} = 0{,}90(0{,}40) = 0{,}36\text{ ns}$. Maka kredit $CRPR = 0{,}44 - 0{,}36 = +0{,}08\text{ ns}$ ($80\text{ ps}$). Dengan menambahkan $+0{,}08\text{ ns}$, $Slack_{\text{setup}}$ pulih dari $+0{,}37\text{ ns}$ menjadi $+0{,}45\text{ ns}$! Latihan: Jika dua register berbagi seluruh buffer pohon clock hingga tepat 1 buffer terakhir ($T_{\text{common}} = 0{,}85\text{ ns}$, derate $1{,}08 / 0{,}92$), hitung besar kredit CRPR-nya.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip CRPR untuk derate skalar; penyesuaian CRPR pada AOCV/POCV dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali konsep titik divergensi yang diperkenalkan pada Bab 7 Subbab F. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan OCV (`set_timing_derate`) tanpa mengaktifkan CRPR, yang memicu ribuan kegagalan hold palsu di seluruh chip.</p>
  </details>
  <details>
  <summary><h3>D. CRPR pada Sinyal Rise vs Fall (Same-Transition vs Opposite-Transition CRPR)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan aturan penghapusan pesimisme ketika tepi launch dan capture di common point memiliki polaritas sama vs berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaturan mode `timing_clock_reconvergence_pessimism` (`normal` vs `same_transition`) dan implikasinya pada jalur half-cycle.</p>
  <h4>Poin bahasan</h4><p>Pada jalur full-cycle (rising-to-rising), tepi yang sama melewati common point (untuk hold: benar-benar tepi fisik yang sama; untuk setup: tepi berurutan polaritas sama); pada jalur half-cycle (rising-to-falling), tepi berlawanan melewati common point dengan selisih $T/2$ sehingga asimetri rise/fall buffer tidak selalu bisa dikreditkan penuh; pengaturan `same_transition`.</p>
  <h4>Definisi &amp; notasi</h4><p>Same-Transition CRPR: kebijakan hanya mengizinkan kredit CRPR penuh untuk bagian variasi proses yang konstan jika polaritas transisi di common point sama, atau membatasi kredit pada transisi berlawanan (rise vs fall).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah jalur menggunakan tepi sama (posedge->posedge) atau berlawanan (posedge->negedge). 2. Jika posedge->negedge melewati buffer non-simetris, pisahkan selisih delay nominal $(d_{\text{rise}} - d_{\text{fall}})$ dari variasi OCV. 3. Pastikan `timing_clock_reconvergence_pessimism` diatur sesuai pedoman foundry (umumnya `same_transition` atau `normal` sesuai skema signoff).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jalur half-cycle posedge->negedge, di *common point* tepi naik memiliki $d_{\text{rise,late}}=220\text{ ps}, d_{\text{rise,early}}=180\text{ ps}$ sedangkan tepi turun memiliki $d_{\text{fall,late}}=250\text{ ps}, d_{\text{fall,early}}=210\text{ ps}$. Kredit CRPR yang sah hanyalah variasi OCV murni (bukan selisih $250-220=30\text{ ps}$ yang memang perbedaan fisis rise vs fall). Dengan mode `same_transition`, alat mencegah penghapusan selisih rise-fall tersebut. Latihan: Mengapa pada pemeriksaan hold full-cycle (tepi clock fisik yang sama persis), penghapusan pesimisme common path bernilai 100% eksak?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada semantik transisi CRPR pada STA; detail implementasi sel clock simetris ada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan analisis half-cycle di Bab 10 Subbab A. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan CRPR menghapus selisih fisis antara transisi naik dan transisi turun pada jalur half-cycle.</p>
  </details>
  <details>
  <summary><h3>E. CRPR dengan Crosstalk Delta-Delay dan Clock Gating</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana CRPR menangani variasi tunda akibat kopling noise di pohon clock bersama serta pada jalur melewati sel ICG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perlakuan CRPR terhadap *clock delta-delay* akibat crosstalk serta penelusuran titik common pada topologi clock bercabang dan clock gating.</p>
  <h4>Poin bahasan</h4><p>Variasi crosstalk di common path clock (apakah delta-delay dihitung pada hold vs setup); pemakaian `si_xtalk_reselect_clock_network`; titik common pada sel ICG (pin clock ICG vs pin output Q ICG); jalur clock rekonvergen pada mux.</p>
  <h4>Definisi &amp; notasi</h4><p>Clock Network Delta-Delay: pergeseran waktu tiba tepi clock akibat switching net agresor di dekat jalur distribusi clock.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada jalur hold (tepi clock fisik yang sama), agresor yang sama tidak bisa mempercepat launch dan memperlambat capture di segmen common path secara bersamaan - sehingga delta-delay common path juga harus masuk kredit CRPR. 2. Untuk setup (dua siklus berbeda $t=0$ dan $t=T$), agresor bisa aktif di satu siklus saja! 3. Aktifkan opsi CRPR sadar-crosstalk sesuai manual PrimeTime.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Segmen common path clock sepanjang $400\,\mu\text{m}$ berdampingan dengan bus data lebar yang menyuntikkan crosstalk $\pm 15\text{ ps}$. Pada hold check (tepi $t=0$ yang sama), bila bus data menyuntikkan $+15\text{ ps}$, baik launch FF maupun capture FF menerimanya bersamaan sehingga CRPR membatalkan penalti $30\text{ ps}$ tersebut. Namun pada setup check (siklus 0 vs siklus 1), bus data bisa diam di siklus 0 dan beralih di siklus 1, sehingga selisih crosstalk di common path tetap harus dipertahankan! Latihan: Mengapa disarankan menjaga jarak shielding (NDR spacing/shielding) pada jalur pohon clock daripada mengandalkan CRPR crosstalk?</p>
  <h4>Batas Cakupan</h4><p>Membahas interaksi CRPR dan SI pada pohon clock; analisis SI jalur data dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14 dengan mekanisme SI Bab 17. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menghapus penalti crosstalk pada segmen common path saat analisis setup, padahal tepi launch dan capture terjadi pada dua siklus waktu yang berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Flat OCV dan Alasan Transisi ke OCV Berbasis Kedalaman/Statistik</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kasus di mana pengali Flat OCV terlalu pesimistis pada jalur panjang atau terlalu optimis pada jalur sangat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi akar kelemahan model Flat OCV sebagai transisi menuju AOCV dan POCV.</p>
  <h4>Poin bahasan</h4><p>Hukum bilangan besar (Central Limit Theorem): variasi acak pada jalur 30 tingkat saling meniadakan ($\propto 1/\sqrt{N}$), sedangkan pada jalur 2 tingkat variasinya penuh; bagaimana Flat OCV $8\%$ menghukum jalur 30 tingkat terlalu berat sekaligus kurang melindungi jalur 2 tingkat; ketidaksensitifan terhadap jarak spasial di die.</p>
  <h4>Definisi &amp; notasi</h4><p>Random Averaging Effect: reduksi deviasi standar relatif total tunda jalur sebanding dengan $1/\sqrt{N}$ untuk $N$ tahap gerbang independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan tiap gerbang identik memiliki delay rata-rata $\mu$ dan deviasi standar acak $\sigma$. 2. Untuk $N$ tingkat seri independen, rata-rata total $\mu_{\text{tot}} = N\mu$, sedangkan deviasi standar total $\sigma_{\text{tot}} = \sqrt{N}\sigma$. 3. Rasio variasi relatif $\frac{\sigma_{\text{tot}}}{\mu_{\text{tot}}} = \frac{\sigma}{\mu\sqrt{N}}$ mengecil seiring bertambahnya $N$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 1 tingkat gerbang ($100\text{ ps}$) memiliki variasi $3\sigma = 15\%$ ($15\text{ ps}$), maka pada jalur berisi $N=25$ tingkat identik ($2.500\text{ ps}$), variasi acak $3\sigma_{\text{tot}} = \sqrt{25} \times 15 = 75\text{ ps}$, yaitu hanya **$3\%$** dari total delay! Jika Flat OCV memaksakan derate $15\%$ untuk semua kedalaman, jalur 25 tingkat akan dihukum $375\text{ ps}$ (kelebihan pesimisme $300\text{ ps}$!). Latihan: Hitung persentase variasi relatif $3\sigma$ untuk jalur $N=4$ tingkat dan $N=16$ tingkat pada parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis statistik keterbatasan Flat OCV; model solusi AOCV dan POCV dibahas langsung di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan transisi langsung menuju Bab 15. (Rujukan utama: Bhasker & Chadha (2009), Bab 10 (OCV & CRPR); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan angka Flat OCV menjadi 15% pada node 7 nm/5 nm adalah solusi aman, padahal itu membuat penutupan setup pada jalur dalam menjadi mustahil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Advanced OCV (AOCV) dan Parametric OCV (POCV / LVF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua generasi pemodelan variasi intra-die modern di teknologi nanometer lanjut: AOCV berbasis tabel kedalaman/jarak dan POCV berbasis distribusi Gaussian per-sel (LVF).</p>
  <details>
  <summary><h3>A. Prinsip Advanced OCV (AOCV): Depth-Based dan Distance-Based Derating</h3></summary>
  <p><strong>Catatan:</strong> Mengganti faktor derate tunggal dengan tabel derate dinamis yang bergantung pada jumlah tingkat logika (depth) dan jarak fisik (bounding box).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara tabel AOCV menentukan nilai derate berdasarkan `logic_depth` dan diagonal `bounding_box` suatu jalur.</p>
  <h4>Poin bahasan</h4><p>Dua dimensi AOCV: kedalaman gerbang (mengakomodasi variasi acak yang saling meniadakan) dan jarak spasial (mengakomodasi variasi sistematik lintas die); struktur berkas tabel AOCV (8 nilai per sel/depth atau tabel global); mengapa jalur panjang mendapat derate lebih kecil daripada jalur pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Logic Depth ($N$): jumlah sel sepanjang jalur (atau bagian jalur unik non-common). Bounding Box Diagonal ($D_{\text{bbox}}$): jarak diagonal persegi panjang terkecil yang melingkupi seluruh sel pada jalur tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung kedalaman logika $N$ jalur (pada GBA, gunakan metode konservatif; pada PBA, gunakan kedalaman aktual jalur). 2. Hitung diagonal bounding box dari koordinat fisik DEF/placement. 3. Cari nilai derate $f_{\text{early}}(N, D_{\text{bbox}})$ dan $f_{\text{late}}(N, D_{\text{bbox}})$ dari tabel AOCV pustaka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tabel AOCV untuk sel `NAND2_X1` mencantumkan derate late: `depth=1 -> 1.12`, `depth=4 -> 1.07`, `depth=10 -> 1.04`, `depth=20 -> 1.025`. Pada jalur data berisi 10 tingkat gerbang dengan total delay nominal $800\text{ ps}$, Flat OCV ($1{,}12$) menambah margin $+96\text{ ps}$, sedangkan AOCV ($1{,}04$) hanya menambah $+32\text{ ps}$, langsung memulihkan $+64\text{ ps}$ margin setup! Latihan: Mengapa dua sel yang berjarak $3\text{ mm}$ di sudut berlawanan chip memerlukan faktor derate lebih besar dibanding dua sel yang berjarak $20\,\mu\text{m}$ pada kedalaman yang sama?</p>
  <h4>Batas Cakupan</h4><p>Membahas penggunaan tabel AOCV pada STA; metode karakterisasi tes-chip foundry berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan GBA vs PBA Bab 13 (karena GBA mengambil depth terburuk yang sering terlalu kecil pada percabangan). (Rujukan utama: Synopsys (2023), PrimeTime AOCV/POCV & LVF Reference; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Mengira tabel AOCV dapat berjalan akurat tanpa data penempatan fisik (DEF/koordinat), padahal komponen jarak membutuhkan posisi fisik sel.</p>
  </details>
  <details>
  <summary><h3>B. Kalkulasi Kedalaman Jalur dan CRPR di Bawah Mode AOCV</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana mesin STA menghitung `depth` secara tepat pada segmen data, launch clock, dan capture clock saat CRPR aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman efektif dan interaksi CRPR pada pohon clock bersama di bawah aturan AOCV.</p>
  <h4>Poin bahasan</h4><p>Pengeluaran segmen *common clock path* dari perhitungan depth jalur unik (`aocv_clock_depth` hanya menghitung buffer setelah *common point*); perbedaan depth pada GBA (mengambil $\min$ depth untuk late dan $\min$ untuk early) vs PBA (mengambil depth eksak jalur); faktor jarak pada *common path*.</p>
  <h4>Definisi &amp; notasi</h4><p>Unique Clock Depth: jumlah tingkat buffer clock dari titik divergensi bersama (*common point*) hingga pin CK register.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan jalur clock menjadi segmen bersama dan segmen unik. 2. Pada segmen unik launch dan capture, hitung jumlah buffer masing-masing untuk mencari derate AOCV-nya. 3. Pada segmen bersama, terapkan CRPR sehingga pesimisme pada segmen bersama terhapus tuntas sebelum variasi jalur unik dievaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pohon clock menuju `FF1` dan `FF2` memiliki 8 tingkat buffer bersama dan 2 tingkat buffer unik di masing-masing cabang. Saat menghitung derate AOCV untuk jalur clock unik `FF1`, kedalaman yang dipakai adalah `depth = 2` (misal derate $1{,}09$) untuk 2 buffer unik tersebut, bukan `depth = 10`! Di dalam GBA, jika cabang data konvergen memiliki jalur pendek 2 tingkat dan jalur panjang 12 tingkat, GBA memilih `depth = 2` yang sangat pesimistis, sedangkan PBA mengevaluasi `depth = 12` untuk jalur panjang tersebut. Latihan: Jelaskan mengapa membiarkan GBA menentukan `depth` pada jalur AOCV sering menghasilkan angka lebih buruk dari Flat OCV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada mekanisme depth & CRPR di AOCV; transisi ke POCV dibahas di subbab C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi wajib antara AOCV dan PBA (Bab 13). (Rujukan utama: Synopsys (2023), PrimeTime AOCV/POCV & LVF Reference; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menghitung total kedalaman seluruh pohon clock dari port PLL saat menentukan derate segmen unik setelah common point.</p>
  </details>
  <details>
  <summary><h3>C. Parametric OCV (POCV) dan Liberty Variation Format (LVF)</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan statistik penuh pada level per-sel di mana setiap timing arc dimodelkan sebagai distribusi acak $(\mu, \sigma)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan format LVF pada berkas Liberty serta menurunkan rumus penjumlahan varians kuadratik $(\sigma_{\text{path}} = \sqrt{\sum \sigma_i^2})$ pada POCV.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan AOCV pada teknologi FinFET ($\le 16\text{ nm}$) di mana variasi per-sel sangat sensitif terhadap slew dan beban; representasi POCV (`ocv_sigma_cell_rise`, `ocv_sigma_constraint`, `ocv_sigma_transition` di LVF); propagasi rata-rata $\mu$ dan deviasi standar $\sigma$; konsep kuantil signoff (misal $\mu \pm 3\sigma$).</p>
  <h4>Definisi &amp; notasi</h4><p>LVF: Liberty Variation Format (ekstensi resmi `.lib` yang menyimpan tabel $\sigma(S_{\text{in}}, C_{\text{load}})$ bersama nilai nominal $\mu$). $\sigma_i$: deviasi standar acak tunda sel ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk setiap sel ke-$i$ di jalur, baca nominal $\mu_i$ dan deviasi $\sigma_i$ dari tabel LVF. 2. Jumlahkan nilai rata-rata secara linier: $\mu_{\text{path}} = \sum_i \mu_i$. 3. Jumlahkan varians secara kuadratik (asumsi independen): $\sigma_{\text{path}} = \sqrt{\sum_i \sigma_i^2}$. 4. Hitung batas waktu pada $k$-sigma (umumnya $k=3$): $D_{\text{late}} = \mu_{\text{path}} + 3\sigma_{\text{path}}$ dan $D_{\text{early}} = \mu_{\text{path}} - 3\sigma_{\text{path}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu jalur terdiri atas 4 gerbang identik dengan $\mu_i = 50\text{ ps}$ dan $\sigma_i = 4\text{ ps}$ per gerbang. Rata-rata jalur $\mu_{\text{path}} = 4 \times 50 = 200\text{ ps}$. Deviasi standar jalur $\sigma_{\text{path}} = \sqrt{4 \times 4^2} = \sqrt{64} = 8\text{ ps}$. Pada batas signoff $3\sigma$, tunda late adalah $200 + 3(8) = 224\text{ ps}$ dan early adalah $200 - 3(8) = 176\text{ ps}$. Latihan: Jika jalur di atas diperpanjang menjadi 16 gerbang identik, hitung $\mu_{\text{path}}$, $\sigma_{\text{path}}$, dan batas $3\sigma$ late-nya.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip propagasi $(\mu, \sigma)$ independen pada POCV; efek non-Gaussian (skewness/moments LVF) dibahas singkat di subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar emas signoff teknologi FinFET/GAAFET di Bab 16 dan 20. (Rujukan utama: Synopsys (2023), PrimeTime AOCV/POCV & LVF Reference; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $\sigma_i$ secara linier ($\sum \sigma_i$) alih-alih secara akar-jumlah-kuadrat ($\sqrt{\sum \sigma_i^2}$), yang kembali merusak keunggulan statistik POCV.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Slack dan CRPR Statistik dalam Mode POCV</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana selisih jalur data, launch clock, dan capture clock digabungkan secara statistik (RSS) dengan penghapusan varians common path.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Setup Slack dan Hold Slack berbasis $(\mu, \sigma)$ menggunakan penjumlahan akar-jumlah-kuadrat (RSS) termasuk kontribusi $\sigma_{\text{constraint}}$.</p>
  <h4>Poin bahasan</h4><p>Penggabungan varians independen antara $AT_{\text{data}}$, $T_{\text{ck,launch,uniq}}$, $T_{\text{ck,capture,uniq}}$, dan $\sigma_{\text{setup/hold}}$; mengapa *common clock path* memiliki korelasi 100% sehingga variansnya otomatis hilang pada selisih $(T_{\text{ck,L}} - T_{\text{ck,C}})$!; perbandingan ketelitian terhadap simulasi Monte Carlo SPICE.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{slack}} = \sqrt{\sigma_{\text{data}}^2 + \sigma_{\text{ck,L,uniq}}^2 + \sigma_{\text{ck,C,uniq}}^2 + \sigma_{\text{constraint}}^2}$. $Slack_{\text{POCV}} = \mu_{\text{slack}} - k \cdot \sigma_{\text{slack}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai rata-rata slack: $\mu_{\text{slack}} = RAT_{\mu} - AT_{\mu}$ (untuk setup). 2. Hitung total varians dari semua segmen **non-common**: $\sigma_{\text{total}}^2 = \sigma_{\text{data}}^2 + \sigma_{\text{ck,L,uniq}}^2 + \sigma_{\text{ck,C,uniq}}^2 + \sigma_{\text{setup}}^2$. 3. Hitung $Slack_{\text{3}\sigma} = \mu_{\text{slack}} - 3\sigma_{\text{total}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diketahui nilai nominal ($\mu$) menghasilkan $\mu_{\text{slack,setup}} = +120\text{ ps}$. Komponen variasi $1\sigma$ segmen independen adalah: $\sigma_{\text{data}} = 18\text{ ps}$, $\sigma_{\text{ck,L,uniq}} = 6\text{ ps}$, $\sigma_{\text{ck,C,uniq}} = 6\text{ ps}$, dan $\sigma_{\text{setup}} = 8\text{ ps}$. Maka $\sigma_{\text{total}} = \sqrt{18^2 + 6^2 + 6^2 + 8^2} = \sqrt{324 + 36 + 36 + 64} = \sqrt{460} \approx 21{,}45\text{ ps}$. Pada $3\sigma$: $Slack_{\text{POCV}} = 120 - 3(21{,}45) = +55{,}65\text{ ps}$. Latihan: Hitung $Slack_{\text{POCV}}$ untuk hold jika $\mu_{\text{slack,hold}} = +55\text{ ps}$, $\sigma_{\text{data}} = 10\text{ ps}$, $\sigma_{\text{ck,L,uniq}} = 8\text{ ps}$, $\sigma_{\text{ck,C,uniq}} = 8\text{ ps}$, dan $\sigma_{\text{hold}} = 5\text{ ps}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan variabel acak antar-segmen independen; korelasi jarak (distance derating) ditambahkan sebagai pengali tambahan bila tersedia.</p>
  <h4>Keterkaitan</h4><p>Merupakan formulasi inti laporan `report_timing -variation` pada PrimeTime modern. (Rujukan utama: Synopsys (2023), PrimeTime AOCV/POCV & LVF Reference; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\sigma$ dari segmen common clock path ke dalam $\sigma_{\text{total}}$, yang bertentangan dengan prinsip CRPR.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Moments LVF (Asimetri Non-Gaussian) dan Distance Derating</h3></summary>
  <p><strong>Catatan:</strong> Penanganan distribusi tunda yang miring (skewed distribution) pada tegangan rendah (near-threshold) serta kombinasi POCV dengan komponen sistematik jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan asumsi Gaussian simetris pada tegangan rendah dan peran Moments LVF (mean shift, std dev, skewness) serta jarak die.</p>
  <h4>Poin bahasan</h4><p>Mengapa distribusi tunda transistor pada $V_{DD}$ rendah (0,5 V–0,65 V) bersifat miring ke kanan (log-normal/skewed); tiga momen pada Moments LVF (`mean_shift`, `std_dev`, `skewness`); penggabungan `POCV` (variasi acak lokal) dengan `pocv_distance_factor` (variasi sistematik antar-posisi chip).</p>
  <h4>Definisi &amp; notasi</h4><p>Moments LVF: perluasan format LVF yang menyimpan momen ke-1 (mean shift), ke-2 (std dev), dan ke-3 (skewness) untuk merekonstruksi ekor distribusi non-Gaussian secara akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada tegangan operasi nominal ($\ge 0{,}8\text{ V}$), model Gaussian 1-momen ($\sigma$) umumnya memadai. 2. Pada domain ultra-low-voltage ($< 0{,}65\text{ V}$), aktifkan Moments LVF agar ekor kanan (setup) tidak diremehkan dan ekor kiri (hold) tidak terlalu pesimistis. 3. Kombinasikan $\sigma_{\text{acak}}$ dengan tabel jarak sistematik foundry.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mode operasi hemat daya $0{,}55\text{ V}$, distribusi delay sel memiliki rata-rata nominal $120\text{ ps}$, tetapi karena variasi $V_{\text{th}}$ eksponensial, kurva distribusi miring ke kanan (*positive skewness*): kuantil $+3\sigma$ aktual jatuh di $195\text{ ps}$ (selisih $+75\text{ ps}$), sedangkan kuantil $-3\sigma$ jatuh di $80\text{ ps}$ (selisih hanya $-40\text{ ps}$). Model Gaussian simetris akan keliru memprediksi $120 \pm 57{,}5\text{ ps}$. Latihan: Mengapa kurva distribusi delay pada tegangan rendah selalu miring ke kanan (ekor lambat lebih panjang)?</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep statistik tingkat lanjut untuk signoff node $< 7\text{ nm}$ / tegangan rendah; penurunan matematis ekspansi Cornish-Fisher berada di ranah statistik EDA.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sudut analisis tegangan rendah pada skenario MMMC di Bab 16. (Rujukan utama: Synopsys (2023), PrimeTime AOCV/POCV & LVF Reference; Bhasker & Chadha (2009), Bab 10.)</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model OCV atau Gaussian simetris standar tanpa Moments LVF pada blok SoC yang beroperasi di mode *ultra-low-power*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis Multi-Mode Multi-Corner (MMMC) dan PVT Signoff</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengorganisasian seluruh kombinasi mode operasi fungsional/uji dan sudut proses-tegangan-suhu (PVT) serta sudut RC parasitik menjadi satu matriks signoff yang efisien.</p>
  <details>
  <summary><h3>A. Matriks PVT (Process, Voltage, Temperature) dan Sudut Ekstraksi RC</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kombinasi variasi proses transistor, tegangan pasokan, suhu, dan ketebalan interkoneksi menentukan kondisi tercepat dan terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan corner PVT standar (SSG, TT, FFG) dan corner RC (Cmax, Cmin, RCmax, RCmin) terhadap kebutuhan setup dan hold.</p>
  <h4>Poin bahasan</h4><p>Variasi proses (Slow-NMOS/Slow-PMOS = SS, Typical = TT, Fast = FF); dampak tegangan rendah ($V_{DD\text{,min}}$ memperlambat sel) vs tinggi ($V_{DD\text{,max}}$ mempercepat); efek inversi suhu (temperature inversion) pada node $\le 28\text{ nm}$ di mana suhu dingin ($-40^\circ\text{C}$) bisa lebih lambat daripada panas ($125^\circ\text{C}$)!; 4 sudut ekstraksi RC.</p>
  <h4>Definisi &amp; notasi</h4><p>PVT Corner: titik operasi tetap yang didefinisikan oleh Process, Voltage, dan Temperature. Temperature Inversion: fenomena di FinFET/node rendah tegangan di mana penurunan suhu menaikkan $V_{\text{th}}$ lebih dominan daripada kenaikan mobilitas pembawa, sehingga sel menjadi lebih lambat pada $-40^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sudut setup terburuk: umumnya `SSG` + $V_{DD\text{,min}}$ + suhu terburuk (baik $125^\circ\text{C}$ atau $-40^\circ\text{C}$ jika terjadi temperature inversion) + `RCmax`/`Cmax`. 2. Identifikasi sudut hold terburuk: umumnya `FFG` + $V_{DD\text{,max}}$ + suhu tercepat + `RCmin`/`Cmin`. 3. Pastikan semua sudut parasitik (termasuk `RCmax` untuk jalur dominan kawat dan `Cmax` untuk jalur dominan gerbang) terwakili.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proses FinFET 7 nm, di $V_{DD} = 0{,}675\text{ V}$, tunda gerbang inverter `INV_X2` pada `SSG` adalah $14{,}2\text{ ps}$ di $125^\circ\text{C}$ namun meningkat menjadi $19{,}8\text{ ps}$ di $-40^\circ\text{C}$ karena efek *temperature inversion*. Akibatnya tim wajib memasukkan corner `SSG_0p675V_m40C` ke dalam daftar corner setup signoff, bukan hanya `125C`. Latihan: Mengapa pada jalur panjang berbasis kawat logam tipis, sudut `RCmax` (resistansi maksimum) bisa lebih kritis daripada `Cmax` (kapasitansi maksimum)?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan corner PVT/RC pada STA; fisika mobilitas pembawa dan $V_{\text{th}}(T)$ berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pembentuk `analysis_view` / `scenario` pada subbab B dan C. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime DMSA User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan suhu tinggi ($125^\circ\text{C}$) selalu paling lambat pada semua node teknologi modern.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Mode Operasi: Functional, Scan Shift, Scan Capture, MBIST, dan Low-Power</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi seluruh skenario SDC yang mencerminkan berbagai mode kerja chip di dunia nyata dan selama pengujian pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan berkas kendala SDC berdasarkan mode operasi chip dan mengenali perbedaan sifat jalur kritis masing-masing mode.</p>
  <h4>Poin bahasan</h4><p>Mode Fungsional (kecepatan penuh, `scan_en=0`); Mode Scan Shift (frekuensi rendah misal 50 MHz, jalur *shift register* panjang yang sangat rentan hold!); Mode Scan Capture (at-speed transition fault test); Mode MBIST; Mode DVFS/Overdrive.</p>
  <h4>Definisi &amp; notasi</h4><p>Operating Mode: konfigurasi logika kontrol (`set_case_analysis`) dan definisi clock yang merepresentasikan satu keadaan penggunaan chip.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan SDC menjadi `common.sdc` (definisi port/fisik umum) dan `mode_<nama>.sdc` (clock + `case_analysis` + exceptions khusus mode). 2. Pada mode `scan_shift`, nonaktifkan jalur fungsional lewat `scan_enable=1` dan periksa hold secara ketat di seluruh rantai scan. 3. Pastikan semua mode diuji pada corner PVT yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chip IoT beroperasi pada mode `func_normal` ($400\text{ MHz}, 0{,}9\text{ V}$), mode `func_turbo` ($800\text{ MHz}, 1{,}05\text{ V}$), dan mode `scan_shift` ($50\text{ MHz}, 0{,}9\text{ V}$). Meskipun `scan_shift` hanya $50\text{ MHz}$, ratusan ribu flip-flop terhubung langsung `Q -> SI` tanpa logika kombinasional sehingga menghasilkan ribuan pelanggaran hold yang tidak muncul di mode fungsional! Latihan: Mengapa perbaikan pelanggaran hold pada jalur `scan_shift` harus dilakukan hati-hati agar tidak merusak jalur fungsional `D`?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan mode pada MMMC STA; desain arsitektur DFT scan chain dan MBIST dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Digabungkan dengan corner PVT untuk membentuk skenario MMMC di subbab C. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime DMSA User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Hanya menutup timing pada mode fungsional lalu melupakan mode `scan_shift`, yang berujung kegagalan uji produksi ATE di pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur MMMC (Multi-Mode Multi-Corner) dan Distributed STA (DMSA)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola ledakan jumlah skenario ($N_{\text{mode}} \times N_{\text{PVT}} \times N_{\text{RC}}$) secara paralel menggunakan *Distributed Multi-Scenario Analysis*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur skenario MMMC yang terarah dan menjelaskan cara DMSA menggabungkan pelaporan serta ECO lintas skenario.</p>
  <h4>Poin bahasan</h4><p>Ledakan kombinatorial skenario (misal 4 mode $\times$ 8 PVT $\times$ 4 RC = 128 skenario potensial); pemangkasan skenario tidak relevan (pruning); arsitektur *Master-Worker* pada PrimeTime DMSA (`create_scenario`, `current_scenario`); penggabungan metrik WNS/TNS lintas skenario.</p>
  <h4>Definisi &amp; notasi</h4><p>Scenario (View): pasangan unik `(Mode, PVT Corner, RC Extraction Corner)`. DMSA: Distributed Multi-Scenario Analysis (eksekusi paralel banyak skenario pada beberapa mesin pekerja yang dikoordinasikan satu proses induk).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat matriks lengkap Mode $\times$ Corner, lalu pangkas kombinasi yang tidak fisik (misal mode `turbo` 1.05 V tidak perlu dicek pada corner 0.72 V). 2. Luncurkan satu worker per skenario aktif di DMSA. 3. Gunakan `report_global_timing` untuk melihat ringkasan setup/hold terburuk di seluruh skenario secara serempak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 64 kombinasi awal (4 mode $\times$ 4 PVT $\times$ 4 RC), tim memilih 14 skenario signoff aktif (misal `func_turbo_ssg_1p05_m40_cmax` untuk setup, `func_normal_ffg_0p99_125_cmin` untuk hold, `scan_shift_ffg_0p99_m40_rcmin` untuk hold shift). DMSA menyatukan 14 worker tersebut sehingga satu perintah `fix_eco_timing` dapat memperbaiki hold di `scan_shift` tanpa melanggar setup di `func_turbo`. Latihan: Hitung jumlah skenario aktif jika ada 2 mode tegangan (0,75 V dan 0,95 V), 2 suhu (-40°C dan 125°C), 2 proses (SSG dan FFG), serta 2 sudut RC (Cmax dan RCmin) setelah kombinasi lintas tegangan dipangkas.</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep dan pengelolaan skenario MMMC/DMSA; konfigurasi klaster LSF/Slurm berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja langsung bagi skrip signoff Bab 19 dan ECO multi-skenario Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime DMSA User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki pelanggaran setup di skenario A secara terpisah tanpa memantau dampaknya pada skenario B (efek ping-pong).</p>
  </details>
  <details>
  <summary><h3>D. Timing Lintas Domain Tegangan (Multi-Voltage / UPF-Aware STA)</h3></summary>
  <p><strong>Catatan:</strong> Analisis timing pada desain hemat daya (DVFS / Power Domains) yang menggunakan *Level Shifter* dan *Isolation Cell*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara STA memodelkan jalur yang melintasi batas dua domain tegangan berbeda serta interaksi dengan berkas UPF.</p>
  <h4>Poin bahasan</h4><p>Skenario dua domain tegangan independen (misal Domain A di 0,75 V menuju Domain B di 0,95 V); penggunaan sel *Level Shifter* dan *Isolation Cell* yang memiliki dua pin catu daya; pemuatan `.lib` multi-rail; kasus *cross-voltage skew* ketika satu domain turun tegangan (DVFS) sedangkan domain lain tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>UPF (IEEE 1801): Unified Power Format. Multi-Rail Liberty: pustaka sel untuk Level Shifter/Isolation yang mencantumkan tabel delay bergantung pada pasangan tegangan $(V_{DD\text{,in}}, V_{DD\text{,out}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Muat deskripsi UPF dan peta tegangan per domain pada setiap skenario MMMC (`set_voltage`). 2. Pastikan seluruh jalur lintas domain melewati Level Shifter yang valid (tidak ada koneksi langsung tegangan rendah ke tinggi tanpa shifter). 3. Uji kombinasi skenario asimetris: `(Domain A = 0,75 V, Domain B = 0,95 V)` dan sebaliknya `(Domain A = 0,95 V, Domain B = 0,75 V)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Domain CPU (DVFS: 0,70 V–1,00 V) mengirim data ke Domain Memori (tetap 0,90 V) pada clock yang sama. Pada skenario `(CPU=0,70 V, Mem=0,90 V)`, sel di Domain CPU lambat (kritis setup), sedangkan pada skenario `(CPU=1,00 V, Mem=0,90 V)`, sel di Domain CPU jauh lebih cepat dari pohon clock Memori (kritis hold!). Tanpa corner tegangan silang, pelanggaran hold tidak akan terdeteksi. Latihan: Mengapa sel Level Shifter memiliki pin timing yang sensitif terhadap selisih tegangan $V_{DD\text{,in}}$ dan $V_{DD\text{,out}}$?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak multi-voltage terhadap STA; penulisan lengkap berkas UPF dan perancangan power switch dibahas pada desain low-power/physical.</p>
  <h4>Keterkaitan</h4><p>Memperluas matriks skenario MMMC di subbab C. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime DMSA User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji corner di mana seluruh chip berada pada tegangan yang sama (`SS_lowV` dan `FF_highV`) pada desain DVFS multi-domain.</p>
  </details>
  <details>
  <summary><h3>E. Dynamic Voltage (IR) Drop-Aware STA dan Margin Signoff Akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan hasil analisis IR drop (penurunan tegangan lokal dinamis) ke dalam kalkulasi delay STA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penurunan tegangan lokal ($\Delta V_{\text{IR}}$) pada jaringan distribusi daya memperlambat sel data maupun buffer clock serta cara memodelkannya di STA.</p>
  <h4>Poin bahasan</h4><p>Hubungan sensitivitas tunda terhadap tegangan ($\approx 2\text{--}3\%$ per $10\text{ mV}$ pada tegangan rendah); metode margin seragam (guardband) vs *Instance-Based Voltage-Aware STA* (anotasi peta tegangan per-sel dari RedHawk/Voltus); efek asimetris IR drop pada launch clock vs capture clock.</p>
  <h4>Definisi &amp; notasi</h4><p>IR Drop: penurunan tegangan lokal ($V_{\text{eff}} = V_{DD} - I\cdot R_{\text{PDN}}$) akibat arus switching sesaat pada kisi daya. Voltage-Aware STA: STA yang menghitung delay tiap sel berdasarkan tegangan lokal aktualnya, bukan tegangan global konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor peta *effective voltage* per instansi dari alat analisis PDN/EM-IR. 2. Anotasikan nilai tegangan per-sel atau gunakan derate berbasis sensitivitas $dD/dV$ pada skenario signoff. 3. Periksa kembali jalur kritis dan jalur pohon clock yang melewati area hotspot IR drop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok memiliki tegangan nominal corner `SS` sebesar $0{,}72\text{ V}$. Hasil analisis IR drop dinamis menunjukkan area tengah blok mengalami penurunan tegangan lokal sebesar $45\text{ mV}$ ($V_{\text{eff}} = 0{,}675\text{ V}$). Jika sensitivitas tunda adalah $0{,}35\%/\text{mV}$, maka sel-sel di area hotspot tersebut melambat $45 \times 0{,}35\% = 15{,}75\%$! Jalur dengan slack nominal $+50\text{ ps}$ berisiko gagal di silikon jika tidak dimodelkan oleh STA sadar-IR-drop. Latihan: Mengapa IR drop pada jalur buffer capture clock saat setup (mempercepat? Tidak: memperlambat capture atau mempercepat launch?) justru berbahaya bila terjadi secara asimetris pada jalur launch vs capture?</p>
  <h4>Batas Cakupan</h4><p>Membahas integrasi data IR drop ke dalam STA; analisis EM-IR jaringan PDN berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan sumber variasi sistematik OCV di Bab 14 dan strategi guardband Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime DMSA User Guide.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka tegangan pada `.lib` corner `SS` sudah mencakup dynamic IR drop spesifik desain tanpa verifikasi ulang terhadap anggaran PDN.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Signal Integrity (SI), Crosstalk Delta-Delay, dan Glitch</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas efek kopling kapasitif antar-kawat berdekatan (crosstalk) di teknologi nanometer serta bagaimana mesin SI-STA menghitung delta-delay dan glitch noise.</p>
  <details>
  <summary><h3>A. Fisika Kopling Kapasitif Antar-Kawat dan Efek Miller pada Timing</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perubahan tegangan pada net agresor menyuntikkan muatan ke net korban melalui kapasitansi kopling ($C_c$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kuantitatif perbedaan antara peralihan searah (speed-up) dan berlawanan arah (slow-down) menggunakan faktor Miller.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kapasitansi ke ground ($C_g$) vs kapasitansi antar-dinding samping ($C_c$) yang mendominasi pada node lanjut ($> 70\%$ total kapasitansi net); tiga kondisi switching agresor terhadap korban: diam ($C_{\text{eff}} = C_c$), searah ($C_{\text{eff}} \approx 0$), dan berlawanan arah ($C_{\text{eff}} \approx 2C_c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aggressor Net: kawat yang beralih dan menyuntikkan gangguan. Victim Net: kawat yang terdampak. $C_c$: kapasitansi kopling (coupling capacitance) antar-dua net. Delta-Delay ($\Delta D_{\text{xtalk}}$): selisih tunda net korban akibat aktivitas agresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total kapasitansi korban tanpa crosstalk: $C_{\text{nom}} = C_g + C_c$. 2. Jika agresor beralih berlawanan arah bersamaan dengan korban, tegangan melintasi $C_c$ berubah sebesar $2\Delta V$, sehingga beban efektif menjadi $C_{\text{max}} \approx C_g + 2C_c$ (memperlambat korban -> kritis setup!). 3. Jika agresor beralih searah bersamaan, beban efektif menyusut menjadi $C_{\text{min}} \approx C_g$ (mempercepat korban -> kritis hold!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah net korban memiliki $C_g = 10\text{ fF}$ dan kopling ke satu agresor $C_c = 25\text{ fF}$ ($C_{\text{nom}} = 35\text{ fF}$). Saat agresor beralih berlawanan arah bersamaan, kapasitansi efektif korban melonjak menjadi $10 + 2(25) = 60\text{ fF}$ (+71%!). Sebaliknya saat searah, kapasitansi efektif menyusut menjadi $10\text{ fF}$ (-71%!). Latihan: Mengapa rasio aspek kawat logam (tinggi kawat lebih besar dari lebar kawat) di node lanjut membuat $C_c$ jauh lebih dominan daripada $C_g$?</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip kopling kapasitif untuk SI-STA; kopling induktif pada saluran transmisi GHz dibahas pada elektrodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi analisis crosstalk delta-delay di subbab B–D. (Rujukan utama: Bhasker & Chadha (2009), Bab 9 (Signal Integrity & Crosstalk); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efek Miller selalu tepat bernilai $2\times C_c$ tanpa memperhitungkan kekuatan driver korban/agresor dan rasio slew keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Crosstalk Delta-Delay: Timing Window Overlap dan Iterasi Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa STA tidak langsung menjumlahkan seluruh agresor, melainkan menyaring agresor berdasarkan irisan jendela waktu transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep *timing window alignment* dan proses konvergensi iteratif mesin SI-STA.</p>
  <h4>Poin bahasan</h4><p>Definisi *timing window* $[AT_{\text{min}}, AT_{\text{max}}]$ tiap net; syarat irisan jendela waktu antara agresor dan korban; mengapa diperlukan beberapa iterasi (karena pergeseran delta-delay mengubah timing window itu sendiri); pengaruh `set_clock_groups` dan hubungan logis dalam menyaring agresor mustahil.</p>
  <h4>Definisi &amp; notasi</h4><p>Timing Window: interval waktu di mana sebuah net dapat mengalami transisi logika. Logical/Timing Filtering: proses menyingkirkan agresor yang tidak mungkin beralih bersamaan dengan korban (misal berbeda mode atau clock eksklusif fisik).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan STA awal tanpa crosstalk untuk memperoleh timing window $[AT_{\text{min}}, AT_{\text{max}}]$ setiap net. 2. Untuk setiap net korban, pilih agresor yang memiliki kopling signifikan ($C_c$) DAN timing window-nya beririsan dengan korban. 3. Hitung delta-delay positif (late) dan negatif (early) menggunakan model CCS/driver, lalu perbarui timing window. 4. Ulangi hingga delta-delay konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Net korban `V` memiliki jendela $[0{,}80,\; 1{,}05]\text{ ns}$. Net agresor `A1` memiliki jendela $[0{,}20,\; 0{,}45]\text{ ns}$ ($C_c = 15\text{ fF}$) dan `A2` memiliki jendela $[0{,}90,\; 1{,}20]\text{ ns}$ ($C_c = 12\text{ fF}$). Karena jendela `A1` tidak beririsan dengan `V`, agresor `A1` disaring keluar; hanya `A2` yang menyuntikkan delta-delay pada `V`. Latihan: Apa yang terjadi pada hasil analisis SI jika sebuah desain memiliki banyak `unconstrained_endpoints` sehingga timing window net tidak terbatas (*infinite window*)?</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme penyaringan jendela waktu dan iterasi SI-STA; pengaturan variabel PrimeTime SI dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan penyempitan jendela oleh PBA pada Bab 13 Subbab D. (Rujukan utama: Bhasker & Chadha (2009), Bab 9 (Signal Integrity & Crosstalk); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Membiarkan net tanpa clock atau `infinite timing window` aktif saat SI, yang menyebabkan agresor diperlakukan aktif setiap saat secara berlebihan.</p>
  </details>
  <details>
  <summary><h3>C. Crosstalk Glitch (Noise Bump) dan Kriteria Kegagalan Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Ketika net korban sedang diam (statis 0 atau 1) dan dihantam pulsa gangguan dari agresor hingga melewati ambang gerbang penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tinggi dan lebar pulsa *crosstalk glitch* terhadap kurva kekebalan noise (noise immunity curve) sel penerima.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pembagian kapasitif pada glitch ($\Delta V_{\text{peak}} \propto \frac{C_c}{C_g + C_c}$ ketika driver korban lemah dan agresor sangat cepat); klasifikasi glitch: `VH` (overshoot di atas $V_{DD}$), `VL` (undershoot di bawah $V_{SS}$), `Vth_above_low` (risiko salah baca 1 pada nilai 0), dan `Vth_below_high`; kurva DC/AC noise margin gerbang penerima.</p>
  <h4>Definisi &amp; notasi</h4><p>Crosstalk Glitch: lonjakan tegangan sementara (bump) pada net statis akibat peralihan cepat agresor. Noise Immunity Curve (NIC): batas tinggi dan lebar pulsa glitch pada input gerbang sebelum merambat keluar menjadi kesalahan logika.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi net korban dengan rasio $\frac{C_c}{C_{\text{total}}}$ tinggi atau driver beresistansi besar (seperti sel `X1` atau kawat panjang). 2. Hitung puncak tegangan glitch dan lebar pulsa menggunakan model driver CCS-Noise dari Liberty. 3. Bandingkan pulsa glitch yang terpropagasi ke pin input gerbang penerima (terutama pin D atau pin clock/reset flip-flop!) terhadap batas NIC-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah net `rst_n` yang panjang memiliki driver lemah `BUF_X1` ($R_{\text{drv}} = 800\,\Omega$), $C_g = 12\text{ fF}$, dan berdampingan dengan 4 bit bus data cepat ($\sum C_c = 28\text{ fF}$, $S_{\text{aggr}} = 15\text{ ps}$). Ketika keempat bit bus turun bersamaan dari $0{,}80\text{ V}$ ke $0\text{ V}$, pembagian kapasitif menyuntikkan *undershoot/dip* pada `rst_n` sebesar $\sim 0{,}38\text{ V}$ (turun dari $0{,}80\text{ V}$ menjadi $0{,}42\text{ V}$ selama $65\text{ ps}$), melewati ambang batas $V_{\text{IL}}$ register dan memicu reset palsu! Latihan: Mengapa pulsa glitch yang sangat sempit ($5\text{ ps}$) namun cukup tinggi ($0{,}45\,V_{DD}$) sering kali tersaring oleh kapasitansi internal gerbang penerima dibanding pulsa yang lebih lebar ($80\text{ ps}$)?</p>
  <h4>Batas Cakupan</h4><p>Membahas analisis glitch pada SI-STA (`report_noise`); analisis integritas catu daya/subtrat dibahas di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan daftar perbaikan SI pada subbab E dan Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 9 (Signal Integrity & Crosstalk); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa crosstalk delta-delay tanpa menjalankan `report_noise` untuk memeriksa glitch pada net statis, reset, dan clock.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Crosstalk pada Jalur Clock dan Interaksi dengan Hold Check</h3></summary>
  <p><strong>Catatan:</strong> Mengapa crosstalk pada jalur clock atau jalur data cepat dapat memicu kegagalan hold yang sulit dilacak setelah chip diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis skenario crosstalk terburuk untuk hold (launch & data dipercepat oleh *same-direction switching*, capture clock diperlambat oleh *opposite-direction switching*).</p>
  <h4>Poin bahasan</h4><p>Bagaimana peralihan searah pada jalur data menyusutkan tunda (`negative delta-delay`) dan membahayakan hold; bahaya kopling pada jalur clock yang menghasilkan *clock jitter/skew* instan; perlunya aturan *Non-Default Rule (NDR)* (double spacing / shielding) pada net clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Negative Delta-Delay: pengurangan waktu propagasi net akibat agresor beralih pada arah yang sama dengan korban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada analisis hold SI: aktifkan sudut tercepat (*early*) pada jalur data dengan memperhitungkan negative delta-delay (agresor searah), serta sudut terlambat (*late*) pada capture clock dengan positive delta-delay (agresor berlawanan arah). 2. Periksa apakah ada net agresor yang beralih di dekat cabang unik pohon clock.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur pendek `FF1 -> FF2` memiliki hold slack tanpa SI sebesar $+18\text{ ps}$. Namun net data berjalan sejajar dengan bus paralel yang sering beralih searah (`0->1` bersamaan), menghasilkan negative delta-delay sebesar $-24\text{ ps}$, sementara cabang unik capture clock menerima positive delta-delay $+10\text{ ps}$ dari sinyal lain. Hold slack aktual turun menjadi $18 - 24 - 10 = -16\text{ ps}$ (GAGAL HOLD di silikon!). Latihan: Mengapa perlindungan `double-spacing` atau `ground shielding` pada net clock merupakan investasi paling efektif melawan pelanggaran SI?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada analisis SI pada clock dan hold; pembuatan aturan NDR routing fisik berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan CRPR crosstalk pada Bab 14 Subbab E. (Rujukan utama: Bhasker & Chadha (2009), Bab 9 (Signal Integrity & Crosstalk); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Menjalankan analisis SI hanya pada sudut setup (`max` / `late`) dan mengabaikan dampak negative delta-delay pada sudut hold (`min` / `early`).</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Pelanggaran Crosstalk: Upsizing Driver, Shielding, dan Layer Promotion</h3></summary>
  <p><strong>Catatan:</strong> Pilihan perbaikan ECO paling efektif untuk menghilangkan pelanggaran delta-delay dan glitch tanpa merusak timing jalur lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik perbaikan SI yang tepat (driver upsizing, victim buffering, aggressor downsizing, net spacing/rerouting) berdasarkan akar penyebabnya.</p>
  <h4>Poin bahasan</h4><p>Mengapa memperbesar ukuran driver korban (*upsizing victim driver*) menurunkan resistansi efektif driver sehingga muatan kopling cepat diredam ke rel catu daya; memutus net panjang korban dengan buffer; memperlambat slew agresor (*downsizing aggressor* jika slack agresor longgar); penggeseran jalur (spacing/layer promotion) di P&R.</p>
  <h4>Definisi &amp; notasi</h4><p>Victim Upsizing: mengganti driver net korban dengan sel berkekuatan lebih besar (misal `X1 -> X4`) untuk memperkecil impedansi sumber terhadap gangguan arus kopling.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa laporan `report_noise` dan `report_timing -crosstalk_delta` untuk mengidentifikasi pasangan victim-aggressor teratas. 2. Jika driver victim kecil (`X1`/`X2`), lakukan *upsizing* driver victim (selama tidak memicu hold pada jalur pendek). 3. Jika net victim terlalu panjang, sisipkan buffer di tengah net untuk memangkas $C_c$ per segmen. 4. Jika agresor punya slack berlebih, kecilkan ukuran driver agresor atau beri perintah `reroute` dengan *double spacing*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Net korban `v_sig` mengalami delta-delay $+58\text{ ps}$ dan glitch $0{,}36\,V_{DD}$ karena didorong oleh `NAND2_X1` melalui kawat $450\,\mu\text{m}$ di Metal 2. Dengan menaikkan driver menjadi `NAND2_X4` dan menyisipkan satu `BUF_X4` di tengah kawat, impedansi pendorong turun hampir 4 kali lipat sehingga glitch turun menjadi $0{,}11\,V_{DD}$ (aman) dan delta-delay menyusut menjadi $+14\text{ ps}$. Latihan: Kapan *downsizing* net agresor lebih disarankan dibanding *upsizing* net korban?</p>
  <h4>Batas Cakupan</h4><p>Membahas pilihan strategi ECO untuk SI; implementasi skrip ECO otomatis dibahas di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kotak perkakas mitigasi fisik di Bab 20. (Rujukan utama: Bhasker & Chadha (2009), Bab 9 (Signal Integrity & Crosstalk); Synopsys (2023).)</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki glitch pada net korban dengan memperbesar kapasitor tambahan di ujung penerima tanpa memperkuat driver atau memisahkan kawatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Analisis Timing Antarmuka I/O: System-Synchronous, Source-Synchronous, dan DDR</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis timing pada perbatasan chip ke dunia luar (PCB dan perangkat eksternal) mencakup antarmuka system-synchronous klasik, source-synchronous kecepatan tinggi, dan Double Data Rate (DDR).</p>
  <details>
  <summary><h3>A. Antarmuka System-Synchronous dan Anggaran Waktu PCB (Flight Time & Skew)</h3></summary>
  <p><strong>Catatan:</strong> Topologi di mana satu sumber clock eksternal tunggal mengemudikan baik chip pengirim maupun chip penerima di papan PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan anggaran timing lengkap antarmuka system-synchronous untuk setup dan hold termasuk *clock skew* antar-chip dan *flight time* jejak PCB.</p>
  <h4>Poin bahasan</h4><p>Batas frekuensi antarmuka system-synchronous ($\le 200\text{ MHz}$) akibat total flight time PCB + $t_{\text{cq}}$ + $t_{\text{setup}}$ + skew papan harus muat dalam 1 periode; perhitungan anggaran `set_input_delay` dan `set_output_delay` dari spesifikasi datasheet IC eksternal dan panjang jejak FR4 ($pprox 6\text{--}7\text{ ps/mm}$).</p>
  <h4>Definisi &amp; notasi</h4><p>System-Synchronous Interface: antarmuka I/O di mana chip pengirim dan penerima berbagi sumber clock yang sama dari pembangkit clock papan (board clock). Flight Time ($T_{\text{flt}}$): waktu rambat sinyal di jejak tembaga PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk Setup (dari pengirim luar ke chip kita): $T_{\text{clk}} \ge T_{\text{cq,ext,max}} + T_{\text{flt,max}} + T_{\text{in,internal,max}} + t_{\text{setup,int}} + T_{\text{skew,board}}$. 2. Untuk Hold: $T_{\text{ccq,ext,min}} + T_{\text{flt,min}} + T_{\text{in,internal,min}} \ge t_{\text{hold,int}} + T_{\text{skew,board}}$. 3. Petakan suku eksternal ke `set_input_delay -max` dan `-min`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka $100\text{ MHz}$ ($T = 10{,}0\text{ ns}$) memiliki chip eksternal dengan $t_{\text{cq}} \in [1{,}5,\; 4{,}0]\text{ ns}$, jejak data PCB $T_{\text{flt}} \in [0{,}4,\; 0{,}8]\text{ ns}$, dan board clock skew $T_{\text{ck,int}} - T_{\text{ck,ext}} \in [-0{,}3,\; +0{,}3]\text{ ns}$. Nilai terburuk input delay: `-max` $= 4{,}0 + 0{,}8 - (-0{,}3) = 5{,}1\text{ ns}$, dan `-min` $= 1{,}5 + 0{,}4 - (+0{,}3) = 1{,}6\text{ ns}$. Latihan: Hitung frekuensi maksimum teoritis jika total penjumlahan tunda eksternal dan internal setup mencapai $6{,}25\text{ ns}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas perumusan kendala SDC antarmuka system-synchronous; simulasi integritas sinyal garis transmisi PCB (IBIS/S-parameter) berada di ranah desain PCB.</p>
  <h4>Keterkaitan</h4><p>Memperdalam aplikasi praktis kendala I/O dari Bab 8 Subbab C. (Rujukan utama: Bhasker & Chadha (2009), Bab 7 & Bab 10; Synopsys (2023), SDC I/O Constraints.)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif *board clock skew* saat mengonversi datasheet eksternal ke nilai `set_input_delay -max` dan `-min`.</p>
  </details>
  <details>
  <summary><h3>B. Antarmuka Source-Synchronous: Data-Aligned vs Center-Aligned</h3></summary>
  <p><strong>Catatan:</strong> Mengapa antarmuka berkecepatan tinggi (> 400 MHz) mengirimkan clock bersama-sama dengan data, serta dua mode penyelarasan fasenya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kendala SDC untuk antarmuka *edge-aligned* (data berubah bersama tepi clock) dan *center-aligned* (tepi clock di tengah jendela valid data).</p>
  <h4>Poin bahasan</h4><p>Keunggulan source-synchronous (flight time PCB data dan clock saling meniadakan karena panjang jejak disamakan/length-matched!); mode *edge-aligned* (memerlukan pergeseran fase 90° di penerima dengan PLL/DLL atau delay line); mode *center-aligned* (tepi tangkap berada tepat di tengah mata data); perumusan `create_generated_clock` pada pin output clock.</p>
  <h4>Definisi &amp; notasi</h4><p>Source-Synchronous Interface: protokol di mana pengirim memancarkan sinyal clock/strobe bersamaan dengan bus data (contoh: RGMII, SPI high-speed, LVDS). Edge-Aligned vs Center-Aligned: posisi tepi clock terhadap transisi data (0° vs 90°/180°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada sisi pengirim (TX): definisikan `create_generated_clock` pada port `tx_clk` dengan `-source` dari pin register/mux pembangkit clock agar tunda I/O pad ikut terlacak! 2. Jadikan `tx_clk` hasil generate tersebut sebagai `-clock` referensi bagi `set_output_delay` pada `tx_data*`. 3. Pada sisi penerima (RX): definisikan clock masuk pada `rx_clk` dan nyatakan skew maksimum data terhadap clock sebagai `input_delay` positif/negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada antarmuka RX *center-aligned* $500\text{ MHz}$ ($T = 2{,}0\text{ ns}$, tepi naik `rx_clk` berada di tengah jendela data $t=1{,}0\text{ ns}$ dari peluncuran $t=0\text{ ns}$). Jika total ketidakpastian skew antar-bit (PCB + pengirim) adalah $\pm 0{,}25\text{ ns}$, maka sinyal data paling lambat tiba pada $0 + 0{,}25\text{ ns}$ dan paling cepat berubah untuk bit baru pada $2{,}0 - 0{,}25\text{ ns}$ (atau relatif terhadap tepi capture: `set_input_delay -max 0.25` dan `-min -0.25` dengan pergeseran waveform atau multicycle). Latihan: Mengapa pada sisi TX source-synchronous, `set_output_delay` harus merujuk ke `generated_clock` di port output `tx_clk` dan bukan ke `clk_internal`?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan SDC dan STA antarmuka source-synchronous; perancangan PLL/DLL pergeseran fase ada di cabang analog.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke antarmuka DDR pada subbab C. (Rujukan utama: Bhasker & Chadha (2009), Bab 7 & Bab 10; Synopsys (2023), SDC I/O Constraints.)</p>
  <h4>Kesalahan umum</h4><p>Merujuk `set_output_delay` antarmuka source-synchronous ke clock inti internal, sehingga seluruh insertion delay pohon clock dan pad output merusak hasil analisis.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Timing Double Data Rate (DDR) untuk Input dan Output</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi jalur data yang meluncur dan ditangkap baik pada tepi naik maupun tepi turun clock secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan kendala SDC ganda (`-max`, `-min`, `-clock_fall`, `-add_delay`) serta `set_false_path` penyaringan tepi untuk antarmuka DDR.</p>
  <h4>Poin bahasan</h4><p>Empat kombinasi transfer pada DDR (Rise->Rise, Rise->Fall, Fall->Rise, Fall->Fall); kapan menggunakan `-add_delay` agar kendala tepi naik dan tepi turun tidak saling menimpa; pemotongan jalur silang yang tidak valid (`-setup` hanya Rise->Fall dan Fall->Rise pada center-aligned, atau Rise->Rise / Fall->Fall sesuai arsitektur ODDR/IDDR).</p>
  <h4>Definisi &amp; notasi</h4><p>`-clock_fall`: opsi pada `set_input_delay`/`set_output_delay` untuk menyatakan data eksternal diluncurkan/ditangkap oleh tepi turun clock referensi. `-add_delay`: opsi wajib agar kendala kedua pada port yang sama tidak menghapus kendala pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan `set_input_delay` / `set_output_delay` untuk tepi naik (`-max`, `-min`). 2. Tambahkan kendala kedua untuk tepi turun menggunakan `-clock_fall -add_delay`. 3. Gunakan `set_false_path -setup -rise_from ... -rise_to ...` (atau sesuai protokol DDR target) untuk membuang pasangan tepi yang tidak terjadi di protokol fisik, menyisakan hanya jendela setengah siklus yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antarmuka DDR RX *edge-aligned* $400\text{ MHz}$ ($T = 2{,}5\text{ ns}$, setengah siklus $= 1{,}25\text{ ns}$) dengan skew eksternal $\pm 0{,}15\text{ ns}$ terhadap masing-masing tepi clock: tuliskan `set_input_delay -clock rx_clk -max 0.15 [get_ports ddr_dq*]`, `... -min -0.15 ...`, lalu `set_input_delay -clock rx_clk -clock_fall -max 0.15 -add_delay ...` dan `... -min -0.15 -add_delay ...`. Kemudian saring pasangan tepi yang salah dengan `set_false_path -setup -rise_from [get_clocks rx_clk] -rise_to ...` (bila capture menggunakan tepi berlawanan setelah pergeseran 90°). Latihan: Apa akibatnya jika flag `-add_delay` lupa ditulis pada baris `-clock_fall`?</p>
  <h4>Batas Cakupan</h4><p>Membahas kendala dan pengecualian STA untuk DDR; kalibrasi *write-leveling* / *DQS training* dinamis pada PHY memori DDR4/DDR5 berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan konsep half-cycle (Bab 10) dan SDC exceptions (Bab 9) sekaligus. (Rujukan utama: Bhasker & Chadha (2009), Bab 7 & Bab 10; Synopsys (2023), SDC I/O Constraints.)</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan `-add_delay`, yang menyebabkan seluruh kendala tepi naik terhapus diam-diam oleh baris tepi turun.</p>
  </details>
  <details>
  <summary><h3>D. Dampak I/O Pad Delay, ODT, dan Pemodelan Kapasitansi Paket (Package Parasitics)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan efek tunda sel I/O pad (bidirectional/tri-state), beban paket/bondwire, dan slew pad ke dalam penutupan timing antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan beban paket (C_pkg, R_pkg) serta memeriksa busur `OE -> PAD` (output enable) pada pin dua arah.</p>
  <h4>Poin bahasan</h4><p>Asimetri tunda I/O pad (biasanya ratusan pikodetik hingga $> 1\text{ ns}$); pemodelan kapasitansi dan resistansi paket/pin pada `set_load` atau model beban eksternal; pemeriksaan jalur `output_enable` (`tri-state enable/disable`) pada pin I/O bidirectional.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidirectional Pad: sel I/O yang memiliki pin data keluar (`I`), pin data masuk (`O`), pin kontrol arah (`OE`/`OEN`), dan port fisik (`PAD`).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan `.lib` I/O pad dimuat pada corner yang sama dengan inti chip. 2. Sertakan kapasitansi pin paket + jejak papan dalam `set_load` port output. 3. Periksa jalur `OE -> PAD` sebagai jalur Reg2Out (biasanya dikendala bersama `set_output_delay` agar bus tidak mengalami kontensi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pin bidirectional `gpio_io` memiliki pad output delay $1{,}2\text{ ns}$ pada beban paket $3\text{ pF}$ + beban papan $7\text{ pF}$ (`set_load 10.0`). Jika jalur dari `FF_out` menuju `pad/I` memakan $0{,}35\text{ ns}$, maka total tunda internal Reg2Out adalah $1{,}55\text{ ns}$ (sebagian besar berasal dari pad itu sendiri). Selain itu, jalur `FF_oe -> pad/OEN -> pad/PAD` juga harus memenuhi batas waktu agar driver tidak telat melepas bus. Latihan: Mengapa sel I/O pad memiliki delay jauh lebih besar daripada gerbang logika inti di dalam chip?</p>
  <h4>Batas Cakupan</h4><p>Membahas pemodelan I/O pad dan beban paket di STA; simulasi IBIS atau S-parameter paket berkecepatan multi-Gbps tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan `set_load` dan `set_driving_cell` pada Bab 8 Subbab D. (Rujukan utama: Bhasker & Chadha (2009), Bab 7 & Bab 10; Synopsys (2023), SDC I/O Constraints.)</p>
  <h4>Kesalahan umum</h4><p>Menguji timing I/O blok tanpa memuat sel I/O pad dan kapasitansi paket pada sesi STA top-level chip.</p>
  </details>
  <details>
  <summary><h3>E. Virtual Clock Latency Adjustment dan Penutupan Timing I/O pada Level Blok vs Chip</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi batas waktu I/O saat sebuah sub-blok dianalisis terpisah (block-level STA) sebelum digabungkan ke tingkat atas (top-level STA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan latensi virtual clock dan merumuskan *timing budget* I/O agar hasil block-level STA berkorelasi dengan top-level STA.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara blok yang belum tahu insertion delay clock tetangga vs kondisi top-level setelah CTS; teknik `set_clock_latency -source` pada virtual clock untuk menyamai insertion delay clock fisik internal; pemisahan anggaran (budgeting) $40\%\text{--}60\%$ periode untuk jalur In2Reg/Reg2Out antar-blok.</p>
  <h4>Definisi &amp; notasi</h4><p>I/O Timing Budgeting: pembagian total waktu satu siklus antara blok pengirim (Reg2Out) dan blok penerima (In2Reg) sebelum top-level digabungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saat CTS selesai di blok A (`insertion_delay = 0.65 ns`), setel `set_clock_latency -source 0.65 [get_clocks vclk_ext]` agar referensi virtual clock sejajar dengan clock fisik blok A! 2. Jika tidak, selisih $0{,}65\text{ ns}$ akan membuat seluruh jalur In2Reg gagal setup $0{,}65\text{ ns}$ dan Reg2Out gagal hold $0{,}65\text{ ns}$. 3. Pada batas antar-blok internal SoC, usahakan melakukan registrasi output (`flop-out`) agar jalur Reg2Out sangat pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok `dsp_core` bekerja pada $T=2{,}0\text{ ns}$ dengan *propagated clock latency* sebesar $0{,}70\text{ ns}$. Port `in_data` berasal dari blok luar dengan `set_input_delay -clock vclk_ext -max 1.10`. Jika `vclk_ext` dibiarkan berlatensi $0{,}00\text{ ns}$, maka waktu dari `vclk_ext` ($0{,}00 + 1{,}10 = 1{,}10\text{ ns}$) dibandingkan terhadap capture clock internal ($2{,}00 + 0{,}70 = 2{,}70\text{ ns}$) memberi kelonggaran palsu $+0{,}70\text{ ns}$ pada setup dan penalti palsu $-0{,}70\text{ ns}$ pada hold! Menyetel `set_clock_latency 0.70 [get_clocks vclk_ext]` memulihkan keseimbangan. Latihan: Mengapa aturan desain SoC modern mewajibkan sebisa mungkin *register-all-outputs* di batas tiap blok?</p>
  <h4>Batas Cakupan</h4><p>Membahas koherensi latensi I/O antara block-level dan top-level STA; manajemen model ETM/ILM hierarkis dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 (Latency) dan Bab 8 (Virtual Clock) ke praktik signoff nyata. (Rujukan utama: Bhasker & Chadha (2009), Bab 7 & Bab 10; Synopsys (2023), SDC I/O Constraints.)</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan `set_propagated_clock` pada clock internal tanpa menyamakan latensi `virtual_clock` referensi port I/O.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Alur Kerja Praktis Synopsys PrimeTime dan OpenSTA</h2></summary>
<p><strong>Catatan:</strong> Bab ini membimbing pembaca mengeksekusi analisis timing secara langsung menggunakan dua mesin STA utama: Synopsys PrimeTime (standar industri komersial) dan OpenSTA (standar ekosistem open-source OpenROAD).</p>
  <details>
  <summary><h3>A. Anatomi Skrip Signoff PrimeTime dan Alur Eksekusi OpenSTA</h3></summary>
  <p><strong>Catatan:</strong> Langkah demi langkah menyusun skrip Tcl STA yang bersih, reprodusibel, dan terstruktur dari pembacaan pustaka hingga laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis dan menjelaskan setiap tahapan skrip Tcl STA standar baik pada Synopsys PrimeTime maupun OpenSTA.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: Set `search_path`, `link_path`/`target_library` (atau `read_liberty -min/-max`); Tahap 2: `read_verilog` + `current_design` + `link_design`; Tahap 3: `read_parasitics` / `read_spef`; Tahap 4: `read_sdc` + `set_propagated_clock`; Tahap 5: pengaturan OCV/CRPR/SI dan `update_timing`; Tahap 6: pelaporan.</p>
  <h4>Definisi &amp; notasi</h4><p>`link_design`: proses resolusi referensi seluruh modul dan sel standar di netlist terhadap berkas Liberty yang dimuat. `update_timing`: perintah memicu kalkulasi penuh graf timing (AT, RAT, slack).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Muat pustaka sudut lambat dan cepat secara konsisten (atau per skenario MMMC). 2. Baca gate-level netlist dan jalankan `link_design`; pastikan nol *unresolved references*. 3. Baca SPEF dan periksa statistik `report_annotated_parasitics` (harus ~100% net teranotasi). 4. Baca SDC, jalankan `check_timing`, lalu jalankan `update_timing`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skrip minimal OpenSTA untuk analisis dual-corner: `read_liberty -max slow.lib; read_liberty -min fast.lib; read_verilog top.v; link_design top; read_spef top.spef; read_sdc top.sdc; set_propagated_clock [all_clocks]; check_timing -verbose; report_checks -path_delay min_max -fields {slew cap input_pins nets}`. Pada PrimeTime, pola identik memakai `read_parasitics -format spef` dan `report_timing`. Latihan: Mengapa `read_spef` harus dijalankan setelah `link_design` dan bukan sebelumnya?</p>
  <h4>Batas Cakupan</h4><p>Membahas skrip eksekusi standar PrimeTime/OpenSTA; fitur proprietary komersial lanjut seperti HyperScale dibahas singkat di subbab E.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh berkas standar dari Bab 1 Subbab E ke dalam alur kerja nyata. (Rujukan utama: Synopsys (2023), PrimeTime User Guide; Cherry / OpenROAD (2024); IEEE Std 1497-2001 (SDF).)</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pesan kesalahan `unresolved reference` saat `link_design`, yang membuat sel hilang diperlakukan sebagai black-box ber-delay nol.</p>
  </details>
  <details>
  <summary><h3>B. Membaca dan Mendiagnosis Laporan `report_timing` / `report_checks` Secara Mendalam</h3></summary>
  <p><strong>Catatan:</strong> Membedah baris demi baris anatomi laporan timing path agar insinyur langsung tahu di mana dan mengapa sebuah jalur gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan seluruh kolom laporan timing (Point, Fanout, Cap, Trans/Slew, Incr, Path, Derate, Delta) dan membedakan bagian launch, data, dan capture.</p>
  <h4>Poin bahasan</h4><p>Header laporan (Startpoint, Endpoint, Path Group, Path Type: max/min); kolom `Trans` (slew), `Cap` (kapasitansi), `Incr` (tunda inkremental sel/net), `Path` (kumulatif); pemisahan bagian `clock network delay`, `data path`, `clock reconvergence pessimism`, `clock uncertainty`, dan `library setup/hold time`.</p>
  <h4>Definisi &amp; notasi</h4><p>`Incr`: tambahan delay dari baris sebelumnya ke baris ini (untuk sel = cell delay, untuk net = wire delay jika dipisah). `Path`: total waktu tiba kumulatif sejak awal siklus referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa header: konfirmasi `Path Group` dan `Path Type` (max=setup, min=hold) serta `launch`/`capture` clock-nya. 2. Pindai kolom `Trans` dan `Cap`: cari nilai lonjakan besar (misal slew $> 300\text{ ps}$) yang menandakan driver terlalu kecil atau kawat terlalu panjang. 3. Pindai kolom `Incr`: temukan sel atau net mana yang menyumbang proporsi delay terbesar. 4. Cek baris `clock reconvergence pessimism` untuk memastikan CRPR aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada laporan setup: `data arrival time = 1.942`, `clock capture edge = 2.000`, `+ clock network delay = 0.410`, `+ CRPR = 0.045`, `- clock uncertainty = -0.050`, `- library setup time = -0.065`, menghasilkan `data required time = 2.340` -> `slack = +0.398` (MET). Jika ditemukan baris `u_buf/Y (BUF_X1)  0.420  0.312  1.105` (`Trans=0.420 ns`, `Incr=0.312 ns`), langsung terlihat bottleneck-nya ialah sel `BUF_X1` yang kewalahan mendorong beban besar. Latihan: Dari sebuah laporan timing dengan `Incr` sel `0.045 ns` diikuti oleh lonjakan `Incr` net/sel berikutnya `0.380 ns` dan `Trans 0.510 ns`, diagnosis apakah masalahnya di sel tersebut atau di kawat/beban keluarannya?</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan laporan tekstual `report_timing`/`report_checks`; antarmuka GUI visualisasi graf tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan diagnosis utama sebelum melakukan perbaikan ECO di Bab 20. (Rujukan utama: Synopsys (2023), PrimeTime User Guide; Cherry / OpenROAD (2024); IEEE Std 1497-2001 (SDF).)</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat angka `slack` di baris paling bawah tanpa memeriksa apakah ada *clock skew* aneh atau *slew* raksasa di tengah jalur.</p>
  </details>
  <details>
  <summary><h3>C. Perintah Audit Kesehatan Desain: `check_timing`, `report_qor`, `report_constraints`, dan `report_analysis_coverage`</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan perintah diagnostik tingkat desain penuh untuk memastikan tidak ada lubang verifikasi sebelum melihat jalur individual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan empat laporan audit global untuk memverifikasi kelengkapan kendala, DRC timing, dan ringkasan kesehatan seluruh grup jalur.</p>
  <h4>Poin bahasan</h4><p>Audit SDC lewat `check_timing`; ringkasan per-path-group (WNS, TNS, NVP, jumlah sel, pelanggaran DRC) lewat `report_qor`; daftar semua pelanggaran DRC (`max_trans`, `max_cap`, `max_fanout`, `min_pulse_width`) lewat `report_constraints -all_violators`; status ketercakupan endpoint (`tested`, `untested`, `false_path`) lewat `report_analysis_coverage`.</p>
  <h4>Definisi &amp; notasi</h4><p>`report_analysis_coverage`: laporan audit yang merinci persentase endpoint setup/hold/recovery/removal yang benar-benar diperiksa vs yang tidak diperiksa (unconstrained atau excluded).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jalankan `check_timing -verbose` -> targetkan nol isu kritis (`no_clock`, `unconstrained_endpoints`). 2. Jalankan `report_analysis_coverage` -> audit setiap item yang berstatus `untested` atau `user_disabled`. 3. Jalankan `report_constraints -all_violators -nosplit` untuk memastikan pelanggaran DRC (`max_transition`/`max_capacitance`) bersih. 4. Pantau progres lewat `report_qor`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `report_analysis_coverage` menunjukkan 99,2% check berstatus `met`, 0,0% `violated`, dan 0,8% (320 checks) berstatus `untested` karena `false_path` pada register konfigurasi statis - ini dapat diterima setelah diaudit. Sebaliknya, jika `report_constraints -all_violators` menunjukkan 45 pelanggaran `max_transition` bernilai $-0{,}18\text{ ns}$, maka signoff belum boleh diluluskan meski WNS setup bernilai $+0{,}05\text{ ns}$. Latihan: Mengapa `report_qor` memisahkan laporan berdasarkan `Path Group` (misal per clock dan `IN2REG`/`REG2OUT`)?</p>
  <h4>Batas Cakupan</h4><p>Membahas perintah audit standar PrimeTime dan padanannya di OpenSTA; skrip kustom pengolah log Python/Tcl di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Merupakan daftar periksa resmi pada tahap validasi signoff di Bab 20. (Rujukan utama: Synopsys (2023), PrimeTime User Guide; Cherry / OpenROAD (2024); IEEE Std 1497-2001 (SDF).)</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kelulusan timing hanya dari `report_timing` satu jalur atau grup clock inti tanpa mengecek `report_constraints -all_violators`.</p>
  </details>
  <details>
  <summary><h3>D. Ekspor SDF (`write_sdf`) untuk Verifikasi Gate-Level Simulation (GLS)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani hasil kalkulasi delay STA ke simulator dinamis Verilog melalui berkas Standard Delay Format (SDF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara menghasilkan berkas `.sdf` yang konsisten dari STA (termasuk triple `min:typ:max` dan `TIMINGCHECK`), serta jebakan umum pada GLS.</p>
  <h4>Poin bahasan</h4><p>Struktur entri `IOPATH`, `INTERCONNECT`, dan `TIMINGCHECK` (SETUP/HOLD/RECOVERY/REMOVAL) di dalam berkas SDF (IEEE 1497); perbedaan anotasi `SDF min` (dari corner cepat) dan `SDF max` (dari corner lambat); isu ketidakcocokan nama port/hierarki atau *pulse rejection* pada simulator saat GLS; mengapa delta-delay SI perlu diekspor ke SDF.</p>
  <h4>Definisi &amp; notasi</h4><p>SDF (IEEE 1497): format teks standar berisi nilai tunda terhitung `(min:typ:max)` untuk setiap sel dan net serta nilai timing check register yang dibaca oleh simulator (`$sdf_annotate`).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pada sesi STA yang telah memuat SPEF dan SI aktif, jalankan `write_sdf -version 3.0 -context verilog -include {SETUPHOLD RECREM} ...`. 2. Pastikan corner lambat dipakai untuk mengisi slot `max` dan corner cepat untuk slot `min`. 3. Di simulator Verilog, jalankan GLS pada kedua ekstrem (`-sdfmax` dan `-sdfmin`) untuk memverifikasi fungsi reset, CDC, dan mode startup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Entri SDF `(INTERCONNECT u_inv/Y u_nand/A (0.012:0.018:0.029))` menyatakan tunda kawat antara dua pin adalah $12\text{ ps}$ (min), $18\text{ ps}$ (typ), dan $29\text{ ps}$ (max). Bila saat ekspor `write_sdf` lupa menyertakan `-no_negative_values` atau simulator tidak mendukung hold negatif dari `.lib`, simulator dapat membidik angka hold ke nol dan menyembunyikan pelanggaran hold nyata di GLS. Latihan: Mengapa Gate-Level Simulation dengan SDF tetap dilakukan saat signoff meskipun STA sudah dinyatakan 100% lulus?</p>
  <h4>Batas Cakupan</h4><p>Membahas ekspor dan validasi SDF dari sudut pandang STA; teknik debugging X-propagation di simulator Verilog dibahas pada verifikasi RTL/GLS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus berkas standar EDA yang diperkenalkan di Bab 1 Subbab E. (Rujukan utama: Synopsys (2023), PrimeTime User Guide; Cherry / OpenROAD (2024); IEEE Std 1497-2001 (SDF).)</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka timing di SDF dapat menggantikan STA, padahal SDF tetap hanya menguji jalur yang dieksitasi oleh testbench GLS.</p>
  </details>
  <details>
  <summary><h3>E. STA Hierarkis untuk SoC Besar: Extracted Timing Models (ETM) dan Interface Logic Models (ILM)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi keterbatasan memori dan waktu komputasi pada SoC ratusan juta gerbang melalui abstraksi model timing per-blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pendekatan *Flat STA*, *Interface Logic Model (ILM)*, dan *Extracted Timing Model (ETM)* pada analisis top-level SoC.</p>
  <h4>Poin bahasan</h4><p>Batas kapasitas *Flat STA* (RAM ratusan GB); prinsip **ILM** (menyimpan netlist hanya untuk jalur I/O hingga register perbatasan pertama, membuang jalur Reg2Reg internal yang sudah ditutup di block-level); prinsip **ETM** (mengekstrak blok menjadi berkas `.lib` black-box dengan arc antar-port dan clock); kelebihan dan keterbatasan masing-masing untuk CRPR dan SI top-level.</p>
  <h4>Definisi &amp; notasi</h4><p>ILM (Interface Logic Model): sub-netlist hasil pemangkasan jalur internal Reg2Reg sehingga hanya jalur antarmuka I/O dan pohon clock terkait yang tersisa. ETM (Extracted Timing Model): abstraksi satu blok menjadi model `.lib` berbasis tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tutup seluruh jalur internal Reg2Reg di tingkat blok (*block-level signoff*). 2. Ekstrak ILM (`create_ilm`) atau ETM (`extract_model`) untuk blok tersebut (satu per skenario MMMC!). 3. Pada level SoC (*top-level*), muat ILM/ETM seluruh sub-blok bersama netlist interkoneksi top-level untuk memverifikasi jalur antar-blok dengan konsumsi RAM jauh lebih hemat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah SoC memiliki 16 core prosesor identik, masing-masing 10 juta gerbang (total 160 juta gerbang). Menjalankan *flat STA* membutuhkan $> 512\text{ GB}$ RAM per skenario. Dengan memakai ILM yang hanya menyisakan 400 ribu gerbang antarmuka per core (total 6,4 juta gerbang), *top-level STA* selesai dalam 15 menit dengan $< 40\text{ GB}$ RAM, sambil tetap mempertahankan struktur pohon clock untuk akurasi CRPR! Latihan: Mengapa ETM kurang akurat dibanding ILM ketika menganalisis CRPR pada jalur yang masuk ke dalam sub-blok dari pohon clock top-level?</p>
  <h4>Batas Cakupan</h4><p>Membahas abstraksi model timing hierarkis untuk STA SoC; manajemen fisik partisi floorplan ada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi skalabilitas untuk alur signoff industri pada Bab 20. (Rujukan utama: Synopsys (2023), PrimeTime User Guide; Cherry / OpenROAD (2024); IEEE Std 1497-2001 (SDF).)</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan ETM hanya pada satu corner saja lalu memakainya pada seluruh corner MMMC di level atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Strategi Timing Closure, ECO Timing, dan Studi Kasus Signoff</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum metodologi sistematis menutup pelanggaran setup, hold, dan DRC timing melalui Engineering Change Order (ECO) fisik serta studi kasus signoff menyeluruh dari awal hingga tapeout.</p>
  <details>
  <summary><h3>A. Prioritas Penutupan Timing: Urutan Perbaikan DRC, Setup, dan Hold</h3></summary>
  <p><strong>Catatan:</strong> Mengapa urutan perbaikan pelanggaran di dalam ECO tidak boleh dibolak-balik agar tidak memicu iterasi tanpa akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan prioritas perbaikan ECO timing (DRC -> Setup -> Hold -> Crosstalk/Noise) dan menjelaskan alasan teknis di baliknya.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: Selesaikan pelanggaran DRC (`max_trans`, `max_cap`, `max_fanout`) karena angka delay sebelum DRC beres tidak akurat; Langkah 2: Perbaiki Setup (jalur lambat dipercepat melalui sizing/VT/buffering); Langkah 3: Perbaiki Hold (baru dilakukan setelah CTS final dan setup stabil, agar buffer hold tidak merusak setup); Langkah 4: Bersihkan sisa SI/noise.</p>
  <h4>Definisi &amp; notasi</h4><p>ECO (Engineering Change Order): perubahan terarah dan minimal pada netlist/placement pasca-routing untuk memperbaiki pelanggaran timing tanpa mengulang seluruh alur Place & Route dari nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bereskan semua `max_transition` dan `max_capacitance` terlebih dahulu. 2. Tutup WNS/TNS Setup di seluruh skenario MMMC. 3. Perbaiki Hold di seluruh skenario MMMC menggunakan sel buffer tunda khusus pada jalur yang memiliki margin setup cukup. 4. Jalankan ulang routing inkremental dan ekstraksi SPEF pasca-ECO untuk memverifikasi tidak ada pelanggaran baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah blok memiliki 120 pelanggaran setup (WNS $-180\text{ ps}$) dan 400 pelanggaran hold (WNS $-90\text{ ps}$), serta 18 pelanggaran `max_transition`. Jika insinyur langsung menyisipkan buffer hold terlebih dahulu, sebagian besar jalur akan berubah saat perbaikan setup dan buffer hold bisa memperburuk setup pada jalur bersama. Dengan membereskan 18 `max_transition` dulu, 45 pelanggaran setup langsung hilang otomatis karena slew membaik! Latihan: Jelaskan mengapa perbaikan hold besar-besaran tidak pernah dilakukan pada tahap sebelum CTS selesai.</p>
  <h4>Batas Cakupan</h4><p>Membahas strategi urutan ECO timing dari sudut pandang STA; detail algoritma legalisasi sel fisik dan metal-only ECO dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja bagi seluruh teknik ECO spesifik di subbab B–D. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki hold sebelum setup dan DRC selesai, yang mengakibatkan lingkaran setan penyisipan buffer hold vs perbaikan setup.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Perbaikan Setup Violation: VT Swapping, Gate Sizing, dan Buffer Splitting</h3></summary>
  <p><strong>Catatan:</strong> Tiga tuas utama perbaikan jalur kritis lambat tanpa harus mengulang sintesis RTL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik ECO setup yang paling hemat daya dan aman terhadap kepadatan fisik (*congestion*).</p>
  <h4>Poin bahasan</h4><p>VT Swapping (`HVT -> SVT -> LVT -> ULVT`): mempercepat gerbang tanpa mengubah ukuran fisik (`footprint` identik, nol gangguan placement, namun menaikkan *leakage power*!); Gate Sizing (`X1 -> X2 -> X4`): menaikkan arus penggerak tetapi menambah beban kapasitif pada gerbang sebelumnya; Repeater/Buffer Insertion pada kawat panjang (mengubah ketergantungan kuadratik $O(L^2)$ menjadi linier $O(L)$); Cloning untuk memecah fanout tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>VT Swapping: penggantian sel dengan varian tegangan ambang ($V_{\text{th}}$) lebih rendah yang memiliki footprint geometri sama. Buffer Splitting / Cloning: menduplikasi driver berfanout besar untuk memisahkan beban kritis dari cabang non-kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Prioritaskan **VT Swapping** (`HVT->LVT`) di tahap ECO akhir karena jejak fisiknya sama persis sehingga tidak memicu reroute! 2. Jika VT sudah paling cepat (`ULVT`), lakukan **Gate Sizing** pada sel yang mendorong beban besar, sambil memeriksa gerbang di hulu agar tidak melambat. 3. Jika jalur didominasi kawat panjang tanpa buffer, sisipkan repeater. 4. Jika satu sel mendorong 1 endpoint kritis + 15 endpoint longgar, lakukan **cloning**.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur kritis memiliki 8 sel `SVT` dengan setup slack $-75\text{ ps}$. Mengubah 5 sel di jalur tersebut dari `SVT` ke `LVT` (`footprint` sama) mengurangi delay masing-masing sebesar $18\text{ ps}$, memulihkan total $90\text{ ps}$ sehingga slack menjadi $+15\text{ ps}$ dengan nol perubahan routing (SPEF tetap valid, hanya `.lib` sel berubah!). Latihan: Mengapa memperbesar ukuran gerbang (`X4 -> X16`) pada gerbang yang berada tepat di sebelah gerbang kecil (`X1`) justru dapat memperlambat total delay jalur?</p>
  <h4>Batas Cakupan</h4><p>Membahas pilihan teknik ECO netlist-level; rekayasa ulang arsitektur RTL (pipelining/retiming) dibahas di Buku 03 dan 05.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan alur inkremental STA di Bab 4 Subbab D. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Mengubah seluruh sel chip menjadi `ULVT` untuk mengejar timing, yang menyebabkan kebocoran daya statis melonjak drastis di atas anggaran termal.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Perbaikan Hold Violation: Delay Cell, Sizing Down, dan Perlindungan Setup</h3></summary>
  <p><strong>Catatan:</strong> Cara memperlambat jalur terlalu cepat secara aman tanpa menciptakan pelanggaran setup baru pada jalur yang berbagi segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perbaikan hold ECO yang efisien menggunakan *delay buffer*, pengurangan ukuran gerbang, dan pengecekan margin setup dua arah.</p>
  <h4>Poin bahasan</h4><p>Penyisipan *Hold Buffer / Delay Cell* (`DLY1/DLY2` atau rantai inverter) di dekat endpoint pin D (agar tidak memengaruhi cabang lain yang mungkin kritis setup!); teknik *downsizing* (`X4 -> X2`) atau *reverse VT swap* (`LVT -> HVT`) bila jalur tidak berbagi cabang setup; pentingnya *setup margin check* saat DMSA ECO memperbaiki hold.</p>
  <h4>Definisi &amp; notasi</h4><p>Delay Cell: sel standar khusus dengan saluran transistor panjang atau rantai internal untuk menghasilkan tunda besar dalam satu sel kecil guna memperbaiki hold. Setup-Safe Hold Fixing: penyisipan tunda hanya jika slack setup di seluruh fanout masih di atas ambang aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah sel pada jalur hold gagal hanya mendorong endpoint hold gagal atau bercabang ke jalur setup kritis. 2. Jika bercabang ke jalur setup kritis, **jangan** memperlambat pangkal cabang; sisipkan `DLY` buffer tepat sebelum pin `D` flip-flop yang gagal hold! 3. Jika jalur terisolasi dan punya banyak margin setup, lakukan *reverse VT swap* (`LVT -> SVT/HVT`) terlebih dahulu karena hemat area dan bebas routing baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `FF1/Q` mendorong `FF2/D` (hold $-45\text{ ps}$, setup $+900\text{ ps}$) sekaligus bercabang ke `U_alu` menuju `FF3/D` (setup $+12\text{ ps}$). Jika insinyur menyisipkan buffer $60\text{ ps}$ tepat di keluaran `FF1/Q`, jalur ke `FF3/D` langsung gagal setup $-48\text{ ps}$! Solusi yang benar adalah menyisipkan 1 buah `DLY_X1` ($60\text{ ps}$) di segmen net cabang khusus menuju `FF2/D`, sehingga `FF2` lulus hold ($+15\text{ ps}$) dan `FF3` tetap $+12\text{ ps}$. Latihan: Kapan *reverse VT swap* (`LVT -> HVT`) lebih dianjurkan daripada menyisipkan `DLY` cell?</p>
  <h4>Batas Cakupan</h4><p>Membahas strategi hold fixing di STA ECO; legalisasi ruang kosong (*whitespace*) untuk penyisipan sel dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan rumus setup dan hold dari Bab 3. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan buffer hold di dekat pin Q register peluncur yang memiliki banyak cabang fanout kritis setup.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Useful Skew dan Pin Swapping pada ECO Akhir</h3></summary>
  <p><strong>Catatan:</strong> Teknik halus tingkat lanjut ketika jalur data tidak lagi bisa dipercepat dengan VT/sizing karena kepadatan routing sudah penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan *pin swapping* pada gerbang multi-input dan *useful skew* terukur pada pohon clock untuk menyelamatkan jalur setup yang mentok.</p>
  <h4>Poin bahasan</h4><p>Pin Swapping: menukar pin kritis ke pin input gerbang yang memiliki tunda internal lebih kecil (contoh pin A vs pin C pada `NAND3/AOI22`); Useful Skew ECO: menyisipkan atau menggeser buffer kecil pada cabang leaf pohon clock capture untuk meminjam $+30\text{--}60\text{ ps}$ bila tahap berikutnya punya margin melimpah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pin Swapping: penukaran koneksi logika antar-pin simetris pada satu sel (misal input `A` dan `B` pada `NAND2`) sehingga sinyal yang datang paling akhir masuk ke pin dengan jalur transistor tercepat menuju output.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah sel kritis di jalur data adalah gerbang multi-input (`NAND3`, `NOR3`, `OAI`); tukar net kritis ke pin terdekat dengan node output di skema transistor (pin dengan `cell_rise/fall` terkecil di `.lib`) - nol perubahan area! 2. Jika masih kurang, periksa apakah flip-flop endpoint memiliki margin setup $> +100\text{ ps}$ di tahap berikutnya dan margin hold $> +100\text{ ps}$ di tahap masuknya; geser leaf clock-nya melalui ECO clock buffer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gerbang `NAND3_X2`, input `C` (transistor NMOS paling dekat ke ground) memiliki delay $18\text{ ps}$ lebih cepat daripada input `A` (paling dekat ke output). Dengan menukar net paling kritis dari pin `A` ke pin `C` dan net longgar dari `C` ke `A`, jalur membaik $+18\text{ ps}$ tanpa mengubah ukuran sel atau memindah lokasi sel. Latihan: Berapa batas maksimum pergeseran clock capture (`useful skew`) pada contoh jika jalur keluar dari flip-flop tersebut hanya memiliki setup slack $+85\text{ ps}$ pada salah satu corner MMMC?</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip pin swapping dan useful skew dalam konteks ECO signoff; implementasi fisik modifikasi CTS ada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan konsep useful skew yang diperkenalkan pada Bab 7 Subbab B. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Melakukan pin swapping pada gerbang non-simetris (seperti `MUX2` pin `S` vs `I0`, atau `AOI21` lintas grup) yang merusak fungsi logika.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Loop Tertutup Pasca-ECO dan Daftar Periksa Signoff (Signoff Checklist)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap perubahan ECO telah melewati ekstraksi parasitik ulang, pengecekan formal ekuivalensi (LEC), dan seluruh gerbang signoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa signoff STA lengkap sebelum tapeout GDSII.</p>
  <h4>Poin bahasan</h4><p>Alur loop tertutup: `PT DMSA ECO script -> P&R legalize & incremental route -> StarRC/Quantus incremental SPEF -> PT Signoff Re-run`; verifikasi fungsional LEC (Logic Equivalence Check) bahwa ECO tidak merusak logika; daftar periksa 10 butir (nol `unconstrained`, nol `loops`, 100% SPEF, DRC=0, WNS_PBA>=0 Setup/Hold/Rec/Rem/MPW/ICG, Noise=0).</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-Loop ECO: siklus verifikasi ulang wajib di mana perubahan netlist dari mesin STA diimplementasikan secara fisik di P&R, diekstrak kembali SPEF-nya, lalu diverifikasi ulang oleh STA signoff.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor skrip perubahan ECO (`write_changes -format icc2/innovus`). 2. Jalankan legalisasi sel dan *incremental routing* di alat P&R, lalu ekstrak SPEF baru. 3. Jalankan ulang STA signoff MMMC dengan PBA exhaustive dan pastikan seluruh butir *Signoff Checklist* berstatus hijau. 4. Jalankan LEC terhadap netlist pra-ECO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 2 putaran ECO pada blok CPU 1,8 GHz, laporan signoff akhir mencatat: 100% net teranotasi SPEF, `check_timing` bersih, 0 pelanggaran DRC, $WNS_{\text{setup,PBA}} = +0{,}008\text{ ns}$, $WNS_{\text{hold,PBA}} = +0{,}004\text{ ns}$, 0 pelanggaran recovery/removal/MPW/ICG, dan 0 pelanggaran glitch di seluruh 16 skenario MMMC. Blok dinyatakan siap tapeout. Latihan: Mengapa insinyur dilarang keras melakukan tapeout hanya berdasarkan hasil `estimate_eco` di dalam memori PrimeTime tanpa menjalankan P&R routing ulang dan ekstraksi SPEF baru?</p>
  <h4>Batas Cakupan</h4><p>Membahas penutupan signoff STA dan korelasinya dengan P&R/LEC; detail algoritma LEC dibahas di Buku 05 dan DRC/LVS GDSII di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penutup seluruh alur STA dari Bab 1 hingga Bab 19. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Menganggap chip sudah lulus hanya dari estimasi delta tunda ECO di memori STA sebelum rute fisik dan SPEF diperbarui.</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus End-to-End: Penutupan Timing Blok Akselerator SoC 1,2 GHz</h3></summary>
  <p><strong>Catatan:</strong> Simulasi menyeluruh pemecahan masalah timing dunia nyata dari diagnosis laporan hingga kelulusan signoff MMMC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan seluruh konsep STA (SDC, SPEF, OCV/POCV, CRPR, PBA, SI, MMMC, dan ECO) untuk menyelesaikan satu kasus blok SoC lengkap.</p>
  <h4>Poin bahasan</h4><p>Profil blok (akselerator DSP 1,2 GHz / $T=833\text{ ps}$, 450k sel, 3 skenario MMMC utama, antarmuka SRAM + domain asinkron); diagnosis 4 akar masalah nyata (1. jalur kritis konvergen dengan slew merging GBA; 2. pelanggaran hold di mode `scan_shift` + SI; 3. pelanggaran recovery pohon reset; 4. bottleneck ICG enable); rencana aksi terukur dan hasil akhir pasca-ECO.</p>
  <h4>Definisi &amp; notasi</h4><p>End-to-End Timing Closure: proses sistematis menggabungkan audit SDC, penyaringan GBA/PBA, dan eksekusi ECO terarah hingga seluruh metrik WNS/TNS/DRC mencapai nol pelanggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Audit awal (`check_timing` dan `report_qor`): temukan masalah struktural SDC (misal `virtual_clock` tanpa latensi atau pengecualian hilang) sebelum menyentuh netlist. 2. Pisahkan pelanggaran GBA palsu lewat PBA exhaustive. 3. Selesaikan pelanggaran nyata dengan urutan DRC -> Reset/Setup -> Hold -> SI. 4. Verifikasi ulang seluruh skenario pasca-SPEF baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada blok akselerator 1,2 GHz ($T=833\text{ ps}$), audit awal menampilkan WNS setup $-145\text{ ps}$ dan WNS hold $-68\text{ ps}$. Diagnosis mengungkap: (a) $55\text{ ps}$ dari $-145\text{ ps}$ pulih oleh PBA exhaustive (slew merging); (b) $90\text{ ps}$ sisanya pada jalur ke makro SRAM dan `ICG/EN` ditutup lewat *VT swap* (`SVT->LVT`) + *pin swapping*; (c) pelanggaran hold pada `scan_shift` ditutup dengan `DLY_X1` pada pin `SI`; (d) pelanggaran recovery reset $-40\text{ ps}$ ditutup dengan menyeimbangkan buffer *reset tree*. Hasil pasca-SPEF baru: $WNS_{\text{setup,PBA}} = +12\text{ ps}$, $WNS_{\text{hold,PBA}} = +7\text{ ps}$, TNS = $0\text{ ps}$. Latihan: Susunlah urutan prioritas tindakan Anda jika menerima laporan awal blok dengan kondisi `no_clock=12`, `max_transition=35`, `setup WNS=-110 ps`, dan `hold WNS=-50 ps`.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus terintegrasi tingkat blueprint buku STA; skrip implementasi penuh P&R bukan bagian dari blueprint ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–20 ke dalam satu skenario kerja industri yang kohesif. (Rujukan utama: Bhatnagar (2002), Bab 9; Bhasker & Chadha (2009), Bab 10; Synopsys (2023), PrimeTime ECO.)</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke `fix_eco_timing` sebelum mengaudit `check_timing` dan memeriksa apakah kendala SDC serta mode PBA sudah benar.</p>
  </details>
</details>
