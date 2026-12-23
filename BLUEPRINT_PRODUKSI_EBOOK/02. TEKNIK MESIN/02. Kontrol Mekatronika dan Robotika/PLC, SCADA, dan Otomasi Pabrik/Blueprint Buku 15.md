<h1>Tangga yang Hidup: Ladder Diagram dan Interlock Dasar</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika | <strong>Rumpun:</strong> PLC, SCADA, dan Otomasi Pabrik | <strong>Buku:</strong> 15</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas pemrograman Ladder Diagram (LD) menurut standar IEC 61131-3:2025 (edisi ke-4.0, termasuk perbandingan dengan edisi ke-3.0 tahun 2013): siklus scan PLC, instruksi bit (NO/XIC, NC/XIO, OTE, SET/RESET, SR/RS, R_TRIG/F_TRIG), aljabar Boolean dan De Morgan, timer (TON, TOF, TP, RTO/cascading), counter (CTU, CTD, CTUD), Master Control Relay (MCR) dan alternatif bit permisif, rangkaian start/stop 3-wire dengan seal-in, interlock motor maju-mundur (lunak dan keras), pengantar starter bintang-segitiga (star-delta), konvensi penamaan tag, troubleshooting/simulasi/force aman, serta tiga studi kasus industri terpadu. Buku ini secara tegas <strong>tidak</strong> membahas bahasa pemrograman IEC lain seperti ST/FBD/SFC/IL (Buku 16), instruksi aritmatika/analog/gerak (Buku 17), maupun arsitektur komunikasi SCADA/HMI/jaringan industri.</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>IEC 61131-3:2025. <em>Programmable controllers - Part 3: Programming languages</em> (ed. ke-4.0; menggantikan IEC 61131-3:2013 ed. ke-3.0). International Electrotechnical Commission.</li>
<li>IEC 61131-6:2012. <em>Programmable controllers - Part 6: Functional safety</em>. International Electrotechnical Commission.</li>
<li>Petruzella, F. D. (2023). <em>Programmable Logic Controllers</em> (ed. ke-6). McGraw-Hill LLC. (Bab 4-9, 13).</li>
<li>Bolton, W. (2015). <em>Programmable Logic Controllers</em> (ed. ke-6). Newnes / Elsevier. (Bab 4, 6-8).</li>
</ul>


<details>
<summary><h2>Bab 1: Fondasi Ladder Diagram dan Siklus Scan PLC</h2></summary>
<p><strong>Catatan:</strong> Memahami sejarah relai ke Ladder Diagram (LD), anatomi rail dan rung, serta eksekusi siklik CPU PLC menurut IEC 61131-3.</p>
  <details>
  <summary><h3>A. Dari Rangkaian Relai Elektromekanis ke Ladder Diagram IEC 61131-3</h3></summary>
  <p><strong>Catatan:</strong> Transisi simbol kontak relai fisik ke bahasa grafis standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan diagram kontrol relai dengan Ladder Diagram modern.</p>
  <h4>Poin bahasan</h4><p>Relai elektromagnetik vs memori bit PLC; standar IEC 61131-3:2025 ed. ke-4 (dan ed. ke-3 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>LD = bahasa pemrograman grafis berbentuk tangga dengan dua rail vertikal dan rung horizontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca selalu setiap rung dari rail daya kiri menuju rail kanan sebagai aliran logika virtual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 rangkaian start-stop relai fisik butuh 1 kontaktor dan 3 kabel bantu; di PLC cukup 1 rung 4 instruksi bit. Latihan: sebutkan edisi terbaru IEC 61131-3 per 2025 (kunci: edisi 4.0, IEC 61131-3:2025).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa ST, FBD, SFC, atau IL (Buku 16).</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh materi Buku 15. Sumber: IEC 61131-3:2025 &amp; Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Rail Daya, Rung, Cabang Paralel, dan Power Flow Virtual</h3></summary>
  <p><strong>Catatan:</strong> Memetakan struktur dasar satu anak tangga program LD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali posisi sah untuk kontak masukan di kiri dan koil keluaran di kanan.</p>
  <h4>Poin bahasan</h4><p>Left Power Rail (sumber logika TRUE), Right Power Rail (pengembalian), Rung (baris logika), Branch (cabang OR).</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran logika selalu searah dari kiri ke kanan (tidak ada aliran balik kanan-ke-kiri di IEC 61131-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kondisi input di sisi kiri-tengah dan letakkan satu atau lebih koil paralel hanya di ujung kanan rung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu rung dengan dua cabang paralel input ke satu koil motor ekivalen gerbang OR. Latihan: apakah koil keluaran boleh dipasang di tengah seri sebelum kontak input? (kunci: tidak diizinkan pada LD klasik IEC 61131-3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak jaringan FBD.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penulisan seluruh rung Bab 2-18. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Tahap Siklus Scan PLC: Input, Eksekusi Program, dan Output</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana PLC membaca status fisik secara berulang setiap beberapa milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu respons maksimum sistem kendali dari waktu scan T_scan.</p>
  <h4>Poin bahasan</h4><p>T_scan = T_input + T_prog + T_output + T_overhead (ms).</p>
  <h4>Definisi &amp; notasi</h4><p>Input Image Table (salinan masukan), Output Image Table (penyangga keluaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu respons terburuk terhadap pulsa sesaat mendekati 2 * T_scan + waktu filter modul input.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PLC dengan T_scan = 8 ms dan filter input 2 ms memiliki waktu respons terburuk sekitar 2(8) + 2 = 18 ms. Latihan: apakah sensor berpulsa lebar 4 ms dijamin selalu terbaca oleh T_scan = 8 ms? (kunci: tidak, rawan terlewat; butuh high-speed counter atau interrupt).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman interrupt perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa urutan rung sangat menentukan hasil. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua rung di PLC dieksekusi serentak paralel seperti rangkaian kabel tembaga nyata.</p>
  </details>
  <details>
  <summary><h3>D. Urutan Evaluasi Kiri-ke-Kanan dan Atas-ke-Bawah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek nyata penulisan urutan rung terhadap nilai memori bit internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi hasil logika ketika rung 2 membaca bit yang ditulis pada rung 1.</p>
  <h4>Poin bahasan</h4><p>Last-rung-wins untuk koil ganda pada satu alamat memori yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>CPU mengevaluasi rung 0, rung 1, ..., rung N berurutan; hasil tulis ke Output Image baru dikirim ke terminal fisik di akhir scan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu susun rung berurutan secara kausal dari pembacaan sensor, logika antara, hingga aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila bit M0 di-SET di rung 1 dan di-RESET di rung 2 saat kedua kondisi aktif, nilai akhir M0 di output fisik adalah FALSE (rung terakhir menang!). Latihan: apakah output fisik berkedip saat bit diubah dua kali dalam satu scan? (kunci: tidak, hanya nilai akhir image table yang ditulis).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas instruksi double coil hazard penuh (Bab 4E).</p>
  <h4>Keterkaitan</h4><p>Penting untuk debugging program nyata. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Batas Perangkat Lunak PLC Biasa versus Keselamatan Hardwired</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara logika operasional PLC dan fungsi keselamatan darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa tombol Emergency Stop (E-stop) tidak boleh hanya mengandalkan rung LD biasa.</p>
  <h4>Poin bahasan</h4><p>IEC 61131-6 (safety PLC) vs PLC standar; IEC 60204-1 kategori henti 0 dan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Hardwired safety relay memutus daya koil kontaktor secara fisik saat E-stop ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim satu kontak bantu safety relay ke input PLC hanya untuk indikasi alarm dan reset logika, bukan sebagai pemutus utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila output PLC standar mengalami gagal hubung singkat (shorted triac/relay stuck), E-stop perangkat lunak gagal menghentikan mesin. Latihan: komponen apa yang wajib memutus daya motor secara fisik saat E-stop? (kunci: safety relay/kontaktor hardwired atau Safety PLC tersertifikasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan PL/SIL penuh ISO 13849-1.</p>
  <h4>Keterkaitan</h4><p>Prinsip keselamatan wajib di seluruh seri otomasi. Sumber: IEC 61131-6:2012 &amp; Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Instruksi Bit Dasar: Kontak NO, NC, dan Koil</h2></summary>
<p><strong>Catatan:</strong> Menguasai pasangan kontak Normally Open (XIC), Normally Closed (XIO), dan koil keluaran (OTE) beserta pemetaan tombol fisik.</p>
  <details>
  <summary><h3>A. Kontak Normally Open (--| |-- / XIC) pada Alamat Bit</h3></summary>
  <p><strong>Catatan:</strong> Memahami perilaku instruksi kontak terbuka terhadap status bit memori 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi hantaran logika XIC secara tepat.</p>
  <h4>Poin bahasan</h4><p>XIC (Examine If Closed / NO): TRUE jika bit memori = 1, FALSE jika bit memori = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol grafis --| |--.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah bit alamat ini sedang bernilai 1? Jika ya, alirkan logika ke kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bit DI_Start = 1 membuat kontak --| |-- DI_Start bernilai TRUE. Latihan: jika DI_Start = 0, apakah arus virtual melewati --| |-- DI_Start? (kunci: tidak, FALSE).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengalamatan word 16-bit.</p>
  <h4>Keterkaitan</h4><p>Instruksi paling dasar di seluruh program PLC. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Kontak Normally Closed (--|/|-- / XIO) dan Efek Pembalikan Logika</h3></summary>
  <p><strong>Catatan:</strong> Memahami instruksi pembalik bit yang TRUE saat alamat memori bernilai 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi hantaran logika XIO tanpa tertukar dengan kontak fisik kabel.</p>
  <h4>Poin bahasan</h4><p>XIO (Examine If Open / NC): TRUE jika bit memori = 0, FALSE jika bit memori = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol grafis --|/|--.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pisahkan status fisik tombol (NO/NC di panel) dari jenis instruksi di dalam program LD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor penghalang bernilai 0 saat kosong membuat --|/|-- Sensor_Ada bernilai TRUE. Latihan: bila bit DI_Overload = 1, berapa hasil logika --|/|-- DI_Overload? (kunci: FALSE / 0).</p>
  <h4>Batas Cakupan</h4><p>Jangan samakan langsung NC fisik dengan NC di LD (dibahas di 2D).</p>
  <h4>Keterkaitan</h4><p>Dasar rangkaian interlock dan fault detection. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Koil Keluaran Standar (--( )-- / OTE) dan Koil Negasi (--(/)--)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penulisan hasil logika rung ke bit output atau memori internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan beban digital melalui instruksi koil standar.</p>
  <h4>Poin bahasan</h4><p>OTE (Output Energize): menulis 1 bila rung TRUE, menulis 0 bila rung FALSE.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol grafis --( )--.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hanya satu OTE untuk setiap alamat bit di seluruh program guna menghindari konflik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kondisi rung TRUE selama 5 detik lalu FALSE, koil DO_Lamp otomatis ON 5 detik lalu OFF. Latihan: apakah OTE mempertahankan nilai 1 setelah rung menjadi FALSE? (kunci: tidak, langsung kembali ke 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koil retentif Set/Reset (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menutup setiap rung kendali dasar. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Jebakan Kabel Tombol STOP Fisik (NC vs NO)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan prinsip fail-safe saat tombol STOP dikabel NC di panel fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis instruksi LD yang benar untuk tombol STOP berkabel fisik NC.</p>
  <h4>Poin bahasan</h4><p>Saat tidak ditekan, tombol STOP NC mengalirkan 24 VDC sehingga bit input PLC = 1!</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai instruksi --| |-- (NO/XIC) di dalam LD untuk tombol STOP berkabel NC fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua skenario: (1) normal -> kabel terhubung -> bit=1 -> rung jalan; (2) tombol ditekan atau kabel putus -> bit=0 -> rung berhenti aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol STOP NC fisik memberi bit DI_Stop = 1 saat normal; memakai --| |-- DI_Stop menghasilkan TRUE saat normal dan FALSE saat ditekan atau kabel putus. Latihan: apa yang terjadi jika teknisi salah memasang --|/|-- DI_Stop untuk tombol NC fisik? (kunci: mesin tidak mau jalan saat normal dan justru jalan saat tombol ditekan!).</p>
  <h4>Batas Cakupan</h4><p>Wajib dikuasai setiap pemrogram PLC.</p>
  <h4>Keterkaitan</h4><p>Aturan keselamatan kabel putus (wire-break fail-safe). Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai instruksi --|/|-- pada alamat tombol STOP yang sudah berkabel NC fisik di panel.</p>
  </details>
  <details>
  <summary><h3>E. Kontak Memori Internal (%M / Internal Relay) sebagai Penyangga Logika</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bit bantu perangkat lunak untuk menyederhanakan rung kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan status kondisi sistem (Run_Permissive) dari output fisik solenoid.</p>
  <h4>Poin bahasan</h4><p>Bit internal tidak terhubung langsung ke terminal sekrup I/O luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh alamat IEC: %MX0.0 atau tag boolean M_System_Ready.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bit internal untuk menyimpan status 'Mesin Siap', 'Mode Auto', atau 'Ada Gangguan'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan 5 syarat aman ke satu koil internal M_Ready membuat 10 rung aktuator di bawahnya cukup memanggil 1 kontak M_Ready. Latihan: sebutkan satu manfaat pemakaian bit internal dibanding menyalin 5 kontak di 10 rung (kunci: mudah diubah di satu tempat dan menghemat waktu scan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur data array/struct.</p>
  <h4>Keterkaitan</h4><p>Dasar keterbacaan program rapi. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>F. Pembuktian Tabel Kebenaran untuk Kombinasi Kontak Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kebenaran setiap rung bit dengan menuliskan seluruh kombinasi input 0 dan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah baris tabel kebenaran 2^n untuk n input digital.</p>
  <h4>Poin bahasan</h4><p>Evaluasi seluruh kombinasi seri (AND) dan paralel (OR) terhadap output akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>n input digital memiliki 2^n kombinasi status biner.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kolom tiap kontak antara lalu evaluasi output akhir sesuai seri (AND) atau paralel (OR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 input (A, B, C) menghasilkan 2^3 = 8 baris tabel kebenaran lengkap. Latihan: berapa baris tabel kebenaran untuk 4 input digital independen? (kunci: 16 baris).</p>
  <h4>Batas Cakupan</h4><p>Praktis untuk audit logika kritis.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju gerbang logika Boolean Bab 3. Sumber: Petruzella (2023), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemetaan Aljabar Boolean ke Ladder Diagram</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan fungsi AND, OR, NOT, NAND, NOR, dan XOR menjadi rangkaian kontak seri-paralel yang efisien.</p>
  <details>
  <summary><h3>A. Gerbang AND (Seri) dan Gerbang OR (Paralel)</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan langsung operasi perkalian dan penjumlahan Boolean ke tangga LD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rung AND dan OR untuk syarat banyak sensor.</p>
  <h4>Poin bahasan</h4><p>AND: Y = A . B (kontak seri); OR: Y = A + B (kontak paralel).</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan: Y = (A + B) . C (cabang paralel A,B lalu seri dengan C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kata 'DAN' sebagai hubungan seri dan 'ATAU' sebagai cabang paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa menyala bila (Level_Tinggi OR Mode_Manual) AND NOT_Overload ditulis sebagai dua kontak paralel lalu seri dengan XIC/XIO overload. Latihan: berapa jumlah kontak untuk Y = A . B . C? (kunci: 3 kontak seri).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan Karnaugh 5+ variabel.</p>
  <h4>Keterkaitan</h4><p>Prasyarat interlock Bab 11-12. Sumber: Petruzella (2023), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Teorema De Morgan untuk Menyederhanakan Kontak NC Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ekspresi NOT(A . B) menjadi NOT(A) + NOT(B) dan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan logika saat menegasikan kombinasi sensor.</p>
  <h4>Poin bahasan</h4><p>Hukum dualitas gerbang NAND dan NOR pada kontak LD.</p>
  <h4>Definisi &amp; notasi</h4><p>!(A . B) = !A + !B; !(A + B) = !A . !B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membalik kondisi gabungan, balik setiap kontak (NO menjadi NC, NC menjadi NO) dan tukar seri dengan paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alarm aktif jika tidak (Suhu_Aman AND Tekanan_Aman) diubah menjadi (!Suhu_Aman OR !Tekanan_Aman). Latihan: ubah !(A + B) ke bentuk ekivalen De Morgan (kunci: !A . !B).</p>
  <h4>Batas Cakupan</h4><p>Alat audit logika alarm paling sering dipakai.</p>
  <h4>Keterkaitan</h4><p>Mengurangi kesalahan syarat berhenti darurat. Sumber: Petruzella (2023), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Gerbang XOR untuk Pembanding Dua Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Membangun detektor ketidakcocokan dua sensor redundan memakai 4 kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan Y = (A . !B) + (!A . B) dalam satu rung LD.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua sinyal biner untuk mendeteksi perbedaan status.</p>
  <h4>Definisi &amp; notasi</h4><p>XOR bernilai 1 hanya bila kedua input berbeda status.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua cabang paralel: cabang atas A seri !B; cabang bawah !A seri B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sakelar batas pintu pengaman harus bernilai sama; keluaran XOR aktif memicu alarm 'Discrepancy Fault'. Latihan: berapa nilai keluaran XOR saat A = 1 dan B = 1? (kunci: 0 / FALSE).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas operasi XOR tingkat word 16-bit.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk diagnosa kerusakan sensor. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Penyederhanaan Rung Menggunakan Sifat Distribusi dan Absorpsi</h3></summary>
  <p><strong>Catatan:</strong> Memangkas kontak ganda yang tidak perlu agar rung mudah dibaca teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan A + A . B = A dan A . (A + B) = A.</p>
  <h4>Poin bahasan</h4><p>Buang cabang redundan yang sudah tercakup oleh syarat lebih sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>A + A.B = A; A.(A+B) = A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesetaraan dengan tabel kebenaran sebelum menghapus kontak lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Y = Start + (Start . Ready) dapat disederhanakan menjadi Y = Start. Latihan: sederhanakan Y = A . (A + B) (kunci: A).</p>
  <h4>Batas Cakupan</h4><p>Jangan menghapus kontak pengaman eksplisit meski secara aljabar tampak berlebih.</p>
  <h4>Keterkaitan</h4><p>Menjaga kode tetap ringkas. Sumber: Petruzella (2023), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Pemetaan Sensor Keamanan pada Sisi Kiri Rung</h3></summary>
  <p><strong>Catatan:</strong> Konvensi tata letak visual agar syarat izin utama langsung terlihat di awal rung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan permisif keselamatan dan Stop di posisi paling kiri.</p>
  <h4>Poin bahasan</h4><p>Urutan: Permisif / Stop / Overload -> Cabang Start &amp; Seal-in -> Koil Output.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi kiri-ke-kanan memudahkan pembacaan darurat oleh teknisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan seluruh kondisi pemutus utama secara seri di sisi kiri sebelum cabang paralel Start/Seal-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meletakkan kontak I_Overload dan I_Estop_OK tepat setelah rail kiri mencegah seal-in tetap mengunci saat gangguan terjadi. Latihan: apa akibatnya jika tombol Stop hanya diletakkan di cabang Start saja tanpa memutus seal-in? (kunci: motor tidak mau berhenti setelah berjalan).</p>
  <h4>Batas Cakupan</h4><p>Konvensi gaya pemrograman industri.</p>
  <h4>Keterkaitan</h4><p>Standar kerapian Bab 11-18. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Instruksi Set/Reset (Latch/Unlatch) dan Bahaya Double Coil</h2></summary>
<p><strong>Catatan:</strong> Menguasai koil pengunci retentif S/R, dominasi SR vs RS, serta cara menghilangkan konflik penulisan ganda.</p>
  <details>
  <summary><h3>A. Koil Set (--(S)-- / OTL) dan Reset (--(R)-- / OTU)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan instruksi penulisan satu arah yang mempertahankan status meski rung kembali FALSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pasangan Set/Reset untuk penguncian status alarm atau langkah.</p>
  <h4>Poin bahasan</h4><p>Instruksi pengunci memori satu arah (latch dan unlatch).</p>
  <h4>Definisi &amp; notasi</h4><p>SET menulis 1 bila TRUE (diam bila FALSE); RESET menulis 0 bila TRUE (diam bila FALSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap alamat bit yang memiliki SET wajib memiliki minimal satu kondisi RESET yang jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor bocor memicu SET M_Alarm; meski air surut dan sensor kembali 0, M_Alarm tetap 1 sampai operator menekan tombol Ack (RESET). Latihan: apa status M_Alarm bila keduanya (SET dan RESET) bernilai FALSE? (kunci: mempertahankan nilai terakhir sebelumnya).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari OTE yang langsung kembali ke 0.</p>
  <h4>Keterkaitan</h4><p>Alternatif seal-in Bab 11. Sumber: IEC 61131-3:2025 &amp; Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Dominasi Reset (SR) versus Dominasi Set (RS)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan hasil ketika kondisi Set dan Reset aktif bersamaan pada satu scan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih blok prioritas yang aman untuk kendali motor dan alarm.</p>
  <h4>Poin bahasan</h4><p>Blok standar IEC untuk prioritas ketika Set dan Reset bernilai TRUE serentak.</p>
  <h4>Definisi &amp; notasi</h4><p>SR dominan Reset (output = 0 bila S=1 dan R=1); RS dominan Set (output = 1 bila S=1 dan R=1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan instruksi Reset di bawah instruksi Set (last-rung-wins) atau pakai blok standar IEC SR/RS sesuai kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tombol Start ditekan macet bersamaan dengan tombol Stop, logika Reset-Dominant memastikan motor tetap mati. Latihan: kondisi mana yang lebih aman untuk katup bahan bakar darurat? (kunci: Reset/Close-Dominant).</p>
  <h4>Batas Cakupan</h4><p>Aturan keselamatan dasar.</p>
  <h4>Keterkaitan</h4><p>Wajib dipahami sebelum merancang interlock Bab 12. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku Retentif (Non-Volatile) Saat Listrik Panel Padam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bit yang otomatis reset menjadi 0 saat power cycle dari bit yang tetap bertahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah mesin tiba-tiba berjalan sendiri saat listrik menyala kembali.</p>
  <h4>Poin bahasan</h4><p>Retentive memory mempertahankan status terakhir melewati kehilangan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-retentive bit kembali ke 0 saat PLC cold restart.</p>
  <h4>Rumus &amp; prosedur</h4><p>JANGAN gunakan bit retentif untuk perintah gerak motor tanpa prosedur restart operator!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan jumlah total produksi botol di memori retentif itu tepat, tetapi menyimpan bit Run_Conveyor di memori retentif berbahaya. Latihan: apa yang terjadi bila motor langsung menyala kembali begitu listrik PLN pulih? (kunci: bahaya cedera teknisi dan tabrakan produk).</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan industri IEC 60204-1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11 start-stop. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Sisi Naik (R_TRIG / P) dan Sisi Turun (F_TRIG / N)</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan pulsa tepat satu siklus scan saat tombol ditekan atau dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penghitungan berulang ketika tombol hanya ditekan satu kali.</p>
  <h4>Poin bahasan</h4><p>R_TRIG (rising edge) = TRUE 1 scan pada transisi 0 -> 1; F_TRIG = TRUE 1 scan pada 1 -> 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap instruksi edge membutuhkan 1 bit memori status scan sebelumnya yang unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan R_TRIG pada input counter atau tombol toggle agar 1 tekanan 200 ms tidak terbaca 25 kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T_scan = 10 ms, menahan tombol 0,5 detik memberi tepat 1 pulsa R_TRIG bukan 50 pulsa. Latihan: bila dua rung berbagi bit memori edge yang sama, apa akibatnya? (kunci: deteksi pulsa gagal/hilang).</p>
  <h4>Batas Cakupan</h4><p>Prasyarat langsung Bab 8 (Counter).</p>
  <h4>Keterkaitan</h4><p>Penting untuk tombol toggle dan counter. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Double Coil (Duplicate Destructive Bit) dan Solusinya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cacat paling klasik di Ladder Diagram: dua koil OTE pada satu alamat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan konflik penulisan ganda dengan menggabungkan kondisi paralel.</p>
  <h4>Poin bahasan</h4><p>Jika dua OTE menulis DO_Valve, rung bawah selalu menimpa rung atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Double coil = penulisan destruktif ganda ke satu alamat keluaran sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi: gabungkan cabang Auto dan Manual memakai bit internal M_Auto_Cmd dan M_Man_Cmd ke satu koil OTE DO_Valve.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rung 3 menyalakan katup untuk Auto, tetapi rung 10 (mode Manual tidak aktif) menulis 0 sehingga katup tidak pernah menyala di mode Auto. Latihan: bagaimana cara terbaik mengecek double coil di IDE PLC? (kunci: fitur Cross-Reference untuk memastikan hanya 1 OTE per alamat output).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian sah hanya untuk pasangan terkelola SET/RESET.</p>
  <h4>Keterkaitan</h4><p>Keterampilan debugging wajib. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis dua koil OTE pada alamat DO_Motor yang sama untuk mode Auto dan mode Manual.</p>
  </details>
  <details>
  <summary><h3>F. Audit Keterbacaan: Kapan Memakai Seal-In vs Set/Reset</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pilihan paling bersih dan mudah dilacak teknisi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan paling bersih dan mudah dilacak teknisi lapangan.</p>
  <h4>Poin bahasan</h4><p>Memilih seal-in untuk kontrol kontinyu satu lokasi dan Set/Reset untuk kejadian lintas rung.</p>
  <h4>Definisi &amp; notasi</h4><p>Seal-in memusatkan syarat Start dan Stop di satu rung tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Set/Reset cocok untuk alarm/event lintas banyak rung berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkaian start/stop motor tunggal paling jelas memakai seal-in, sedangkan alarm pabrik dari 12 sensor memakai SET yang di-RESET di tombol pusat. Latihan: mana yang lebih mudah menyebabkan bit 'nyangkut' lupa dimatikan? (kunci: Set/Reset bila penulis lupa menambahkan rung Reset).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh instruksi bit dasar.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju blok Timer Bab 5-7. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Timer On-Delay (TON) untuk Penundaan Nyala</h2></summary>
<p><strong>Catatan:</strong> Memahami diagram waktu TON, preset PT, akumulasi ET, serta aplikasi debounce dan urutan start bertahap.</p>
  <details>
  <summary><h3>A. Anatomi Blok TON: IN, PT, Q, dan ET Menurut IEC 61131-3</h3></summary>
  <p><strong>Catatan:</strong> Memetakan keempat pin standar blok fungsi timer On-Delay.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi saat Q menjadi TRUE dan saat ET kembali ke nol.</p>
  <h4>Poin bahasan</h4><p>IN (input pemicu), PT (Preset Time, tipe TIME), Q (output boolean), ET (Elapsed Time).</p>
  <h4>Definisi &amp; notasi</h4><p>TON menunda transisi 0 -> 1 pada keluaran Q selama durasi PT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat IN = 1, ET menghitung naik dari 0 menuju PT; ketika ET >= PT, Q berubah jadi 1 dan bertahan selama IN tetap 1. Begitu IN = 0, ET dan Q langsung reset ke 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan PT = T#5s, bila IN aktif selama 7 detik, Q baru ON di detik ke-5 dan bertahan ON selama 2 detik sisanya. Latihan: jika IN dimatikan pada detik ke-3 (sebelum mencapai 5 s), apakah Q pernah menyala? (kunci: tidak, langsung reset ke 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas timer retentif RTO (dibahas pada Bab 7).</p>
  <h4>Keterkaitan</h4><p>Blok timer paling sering dipakai di industri. Sumber: IEC 61131-3:2025 &amp; Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Waktu (Timing Diagram) TON pada Pulsa Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menggambar dan membaca respons Q terhadap pulsa input lebih pendek maupun lebih panjang dari PT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perilaku filter waktu terhadap derau sensor.</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal = waktu t; kurva bertingkat IN, ET (tanjakan linear), dan Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulsa input berdurasi < PT ditolak sepenuhnya dan tidak pernah mengaktifkan Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan lebar pulsa masuk t_p terhadap nilai preset PT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran daun konveyor memicu sensor palsu berdurasi 80 ms; memasang TON dengan PT = T#300ms menyaring habis pulsa palsu tersebut. Latihan: berapa durasi minimum agar benda asli memicu Q pada PT = T#300ms? (kunci: >= 300 ms).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter RC perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fungsi debounce Bab 5C. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Filter Debounce Sensor dan Sakelar Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemicuan ganda dari pantulan kontak tombol atau goyangan produk di konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai PT debounce yang tidak mengganggu kecepatan produksi.</p>
  <h4>Poin bahasan</h4><p>T_debounce umum: 10-50 ms untuk tombol; 100-500 ms untuk sensor fotolistrik produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aman: T_debounce <= 0,3 * t_produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur durasi lewat produk asli di konveyor, lalu pilih PT di bawah 30% durasi tersebut namun di atas noise.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: botol melintas selama 600 ms di depan sensor; debounce PT = T#150ms aman (25% dari 600 ms) dan menolak kilatan cahaya sesaat 50 ms. Latihan: apakah PT = T#800ms aman untuk botol 600 ms? (kunci: tidak, botol tidak akan pernah terdeteksi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laju konveyor tinggi > 10 produk/detik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis TON paling umum. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Start Bertahap (Staggered Start) Tiga Motor untuk Menekan Lonjakan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menyalakan konveyor A, B, dan C berjeda waktu agar arus start tidak jatuh serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kaskade dua timer TON berurutan.</p>
  <h4>Poin bahasan</h4><p>Motor 1 langsung ON -> TON_1 (T#5s) menyalakan Motor 2 -> TON_2 (T#5s) menyalakan Motor 3.</p>
  <h4>Definisi &amp; notasi</h4><p>t_total = jumlah seluruh nilai PT antar motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkai Q dari timer sebelumnya sebagai syarat IN bagi motor dan timer tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 motor masing-masing arus start 60 A; start bertahap jeda 5 s menjaga puncak arus jauh di bawah 180 A (hanya 1 motor start tiap saat). Latihan: kapan Motor 3 menyala bila tombol Start ditekan pada t = 0? (kunci: pada t = 10 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ukuran MCCB atau kabel daya.</p>
  <h4>Keterkaitan</h4><p>Menerapkan TON pada pengendalian beban pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Peringatan Awal (Pre-Start Alarm) Sebelum Konveyor Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan sirene peringatan 3 detik sebelum motor utama diizinkan hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan keselamatan operator di sekitar mesin berputar.</p>
  <h4>Poin bahasan</h4><p>Start -> Sirene menyala + TON (T#3s) -> setelah 3 s, motor ON dan sirene mati.</p>
  <h4>Definisi &amp; notasi</h4><p>M_Start_Seq = perintah jalan; TON_Ready.Q = izin gerak motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tombol Stop selalu memutus kedua sirene dan motor seketika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirene dinyalakan oleh M_Start_Seq seri !TON_Ready.Q, sedangkan motor dinyalakan oleh TON_Ready.Q. Latihan: apa yang terjadi jika operator menekan Stop pada detik ke-2? (kunci: sirene langsung mati dan motor batal start).</p>
  <h4>Batas Cakupan</h4><p>Wajib pada lini konveyor panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan timer dengan K3 industri. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Timer Off-Delay (TOF) dan Pulse Timer (TP)</h2></summary>
<p><strong>Catatan:</strong> Menguasai tunda mati untuk kipas pendingin, serta pulsa berdurasi tetap untuk ejektor dan pelumas otomatis.</p>
  <details>
  <summary><h3>A. Anatomi dan Diagram Waktu Timer Off-Delay (TOF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana Q langsung aktif saat IN = 1 dan bertahan selama PT setelah IN jatuh ke 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi respons TOF terhadap perubahan sinyal masukan.</p>
  <h4>Poin bahasan</h4><p>TOF menunda transisi 1 -> 0 keluaran Q selama durasi PT.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat IN = 1: Q = 1 dan ET = 0. Saat IN turun 1 -> 0: ET naik menuju PT sementara Q tetap 1; ketika ET >= PT, Q mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika IN kembali menjadi 1 di tengah hitungan tunda mati, ET langsung di-reset ke 0 dan Q tetap menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas pendingin panel dikendalikan TOF T#60s setelah pemanas mati agar panas sisa terbuang. Latihan: bila pemanas hidup kembali 20 detik setelah mati pada PT = 60 s, berapa lama lagi kipas berjalan setelah pemanas benar-benar mati nanti? (kunci: kembali penuh 60 detik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termostat analog.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap TON Bab 5. Sumber: IEC 61131-3:2025 &amp; Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan Reset Saat Power Loss pada TOF</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa banyak insinyur lebih memilih kombinasi TON dibanding TOF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko status awal Q saat PLC baru menyala.</p>
  <h4>Poin bahasan</h4><p>Perbedaan implementasi perilaku booting TOF antar vendor PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu uji perilaku timer setelah siklus power OFF-ON di bangku uji sebelum ke pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk portabilitas tinggi, evaluasi apakah logika dapat ditulis memakai TON + kontak NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas pendingin aman bila tetap OFF saat baru booting dingin, berbeda dari alarm proses. Latihan: sebutkan satu keunggulan memakai TON dengan kontak NC dibanding TOF pada tim lintas merek PLC (kunci: perilaku TON lebih seragam dan mudah dipahami teknisi listrik).</p>
  <h4>Batas Cakupan</h4><p>Catatan portabilitas kode IEC.</p>
  <h4>Keterkaitan</h4><p>Mencegah kejutan saat migrasi PLC. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi dan Diagram Waktu Pulse Timer (TP)</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan satu pulsa keluaran berdurasi tepat PT tanpa peduli apakah input singkat atau panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan katup tiup udara atau ejektor pneumatik secara presisi.</p>
  <h4>Poin bahasan</h4><p>TP membangkitkan pulsa tunggal non-retriggerable berdurasi tetap PT.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sisi naik IN (0 -> 1), Q langsung = 1 dan ET menghitung dari 0 hingga PT (tidak dapat dipotong lebih awal!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama Q = 1, perubahan IN (menjadi 0 maupun 1 lagi) diabaikan hingga ET mencapai PT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder penolak produk cacat membutuhkan pulsa solenoid tepat 400 ms (TP PT=T#400ms) walau sensor hanya tersentuh 50 ms. Latihan: jika sensor tertahan terus selama 2 detik pada PT = 400 ms, berapa lama solenoid menyala? (kunci: tepat 400 ms, lalu mati).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol posisi servo.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluarga 3 timer standar IEC 61131-3. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Langsung TON, TOF, dan TP dalam Satu Tabel</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis timer paling tepat dari kebutuhan urutan waktu kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pemicu mulai, perilaku pulsa pendek, dan reset ketiga timer.</p>
  <h4>Poin bahasan</h4><p>TON: tunda ON; TOF: tunda OFF; TP: pulsa tetap tidak terinterupsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga blok timer baku menurut standar IEC 61131-3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan skenario aplikasi terhadap respons saat IN naik dan saat IN turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jeda start motor -> TON; kipas pasca-henti -> TOF; tembakan udara ejektor -> TP. Latihan: timer mana yang tetap menyelesaikan hitungan PT meski IN langsung turun ke 0? (kunci: TP).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman Bab 5-6.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah pilih blok timer. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>E. Merangkai Lampu Berkedip (Flasher / Blinker) dari Dua Timer TON</h3></summary>
  <p><strong>Catatan:</strong> Membangun generator gelombang kotak 1 Hz (0,5 s ON / 0,5 s OFF) memakai dua TON saling mengunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun generator gelombang kotak 1 Hz (0,5 s ON / 0,5 s OFF) memakai dua TON saling mengunci.</p>
  <h4>Poin bahasan</h4><p>Menghitung frekuensi kedip lampu indikator alarm dari dua preset PT.</p>
  <h4>Definisi &amp; notasi</h4><p>T_period = PT_ON + PT_OFF; f = 1 / T_period (Hz); duty cycle = PT_ON / T_period.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kontak NC dari TON_2 untuk memicu TON_1 dan kontak Q dari TON_1 untuk memicu TON_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PT_ON = T#500ms dan PT_OFF = T#500ms menghasilkan periode 1,0 s (1 Hz) dengan duty cycle 50%. Latihan: atur PT_ON dan PT_OFF untuk lampu peringatan cepat 2 Hz duty cycle 25% (kunci: PT_ON = 125 ms, PT_OFF = 375 ms).</p>
  <h4>Batas Cakupan</h4><p>Ketelitian dipengaruhi variasi T_scan.</p>
  <h4>Keterkaitan</h4><p>Latihan klasik penguasaan timer berinteraksi. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Timer Retentif, Cascading, dan Presisi Waktu Scan</h2></summary>
<p><strong>Catatan:</strong> Mengenal penghitung waktu kumulatif (RTO), rantai waktu berjam-jam, serta dampak T_scan terhadap akurasi timer.</p>
  <details>
  <summary><h3>A. Konsep Timer Retentif (RTO) untuk Menghitung Jam Operasi</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan nilai akumulasi ET ketika input berhenti sementara, hingga reset eksplisit diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan RTO untuk pengingat jadwal perawatan bantalan atau ganti oli.</p>
  <h4>Poin bahasan</h4><p>ET tidak kembali ke 0 saat IN = 0; hanya kembali ke 0 saat pin R (Reset) bernilai TRUE.</p>
  <h4>Definisi &amp; notasi</h4><p>Timer akumulatif memerlukan reset eksplisit dari operator atau logika perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada IEC 61131-3 murni yang tidak memiliki blok RTO bawaan, kombinasikan timer pendek dengan counter jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor bekerja 3 jam pagi dan 4 jam sore; RTO menyimpan total 7 jam tanpa hilang saat istirahat siang. Latihan: kapan ET pada RTO kembali ke nol? (kunci: hanya saat input Reset diaktifkan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem CMMS perawatan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan TON dengan Counter Bab 8. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Merangkai Timer + Counter (Cascading) untuk Durasi Sangat Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi batas tipe data atau memantau durasi hari/minggu dengan kombinasi pulsa 1 menit dan counter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung preset counter untuk target durasi jam atau hari.</p>
  <h4>Poin bahasan</h4><p>1 jam = 60 pulsa 1 menit; 1 hari = 1.440 pulsa 1 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Cascading timer-counter membagi durasi besar menjadi hitungan integer kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan timer osilator 1 menit untuk memberi pulsa CU pada counter CTU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memantau interval pelumasan 10 jam memakai pulsa 1 menit dengan PV counter = 600. Latihan: berapa PV counter untuk interval 72 jam berbasis pulsa 1 menit? (kunci: 4.320).</p>
  <h4>Batas Cakupan</h4><p>Mengurangi risiko overflow integer kecil.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Bab 8 (Counter). Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Waktu Scan terhadap Galat Resolusi Timer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa timer 100 ms pada PLC ber-scan 15 ms bisa aktif terlambat hingga 15 ms.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir batas deviasi waktu maksimum timer perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Rentang waktu aktif aktual berada di antara PT hingga PT ditambah satu waktu scan T_scan pada timer sinkron per-scan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif maksimum = T_scan / PT * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengandalkan timer LD biasa untuk aplikasi sinkronisasi < 5 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T_scan = 12 ms dan PT = 100 ms, output Q dapat aktif di rentang 100 hingga 112 ms (galat hingga +12%). Latihan: berapa galat relatif maksimum jika PT = 1.000 ms pada T_scan yang sama? (kunci: +1,2%, jauh lebih akurat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas timer perangkat keras interrupt.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin presisi otomasi. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Mengonversi Format Tipe Data TIME IEC 61131-3</h3></summary>
  <p><strong>Catatan:</strong> Menulis satuan waktu secara eksplisit (ms, s, m, h, d) agar bebas salah faktor 1.000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kekeliruan antara milidetik dan detik pada preset PT.</p>
  <h4>Poin bahasan</h4><p>T#500ms, T#2s500ms, T#1m30s, T#1h.</p>
  <h4>Definisi &amp; notasi</h4><p>Literal TIME diawali prefiks T# diikuti angka dan satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan penulisan literal IEC yang jelas alih-alih angka mentah integer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem berbasis ms, menulis angka 5 hanya memberi tunda 5 ms, bukan 5 detik (5.000 ms). Latihan: tuliskan durasi 2 menit 15 detik dalam format literal IEC TIME (kunci: T#2m15s).</p>
  <h4>Batas Cakupan</h4><p>Mencegah kesalahan satuan waktu paling umum.</p>
  <h4>Keterkaitan</h4><p>Standar IEC 61131-3:2025.</p>
  <h4>Kesalahan umum</h4><p>Kewaspadaan dasar setiap pemrogram PLC.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Penggunaan Timer dalam Proyek</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap blok timer memiliki nama tag unik, nilai PT logis, dan tidak ada reset konflik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tabrakan instance data block timer yang menyebabkannya macet.</p>
  <h4>Poin bahasan</h4><p>Setiap instans TON/TOF/TP wajib memakai tag memori terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Instans timer = struktur memori terdedikasi berisi PT, ET, IN, dan Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dengan Cross-Reference agar satu nama timer tidak pernah dipakai di dua rung berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyalin rung timer tanpa mengganti nama tag T_Delay_1 membuat kedua rung saling mengacaukan ET. Latihan: sebutkan dampak memanggil instans TON yang sama pada dua rung paralel (kunci: waktu melompat tidak menentu dan Q gagal bekerja benar).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Bab Timer.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Counter Bab 8-9. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Counter Naik (CTU) dan Turun (CTD)</h2></summary>
<p><strong>Catatan:</strong> Menguasai penghitung kejadian diskrit standar IEC 61131-3 untuk pengepakan, batch produksi, dan pemantauan stok.</p>
  <details>
  <summary><h3>A. Anatomi Blok CTU: CU, R, PV, Q, dan CV</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima pin standar penghitung naik IEC 61131-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan nilai CV bertambah, kapan Q aktif, dan kapan reset terjadi.</p>
  <h4>Poin bahasan</h4><p>CU (count up edge), R (reset), PV (preset value), Q (done bit), CV (current value).</p>
  <h4>Definisi &amp; notasi</h4><p>CTU menaikkan CV sebesar 1 setiap sisi naik (0 -&gt; 1) pada pin CU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q menjadi TRUE saat CV &gt;= PV; saat R = TRUE, CV langsung menjadi 0 dan Q menjadi FALSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotak menampung PV = 12 botol; setelah 12 botol lewat, CV = 12 dan Q menyalakan lampu 'Kotak Penuh'. Latihan: bila botol ke-13 lewat tanpa reset, berapa nilai CV? (kunci: 13, Q tetap TRUE).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas High-Speed Counter (HSC) &gt; 10 kHz.</p>
  <h4>Keterkaitan</h4><p>Blok penghitung paling umum. Sumber: IEC 61131-3:2025 &amp; Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Blok CTD: CD, LD, PV, Q, dan CV</h3></summary>
  <p><strong>Catatan:</strong> Memahami penghitung mundur dari nilai PV menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan CTD untuk menghitung sisa stok atau sisa pukulan mesin.</p>
  <h4>Poin bahasan</h4><p>CD (count down edge), LD (load preset), PV, Q, CV.</p>
  <h4>Definisi &amp; notasi</h4><p>CTD memuat nilai PV ke CV saat LD = TRUE dan mengurangi CV sebesar 1 tiap sisi naik CD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q menjadi TRUE ketika CV &lt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pelubang dijatah PV = 50 siklus sebelum inspeksi; setiap pukulan mengurangi CV hingga CV = 0 mengaktifkan Q. Latihan: apakah CV pada CTD otomatis memuat ulang PV saat mencapai 0? (kunci: tidak, harus dipicu LD).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tipe data INT/DINT dasar.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung CTU. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Counter Bekerja Berbasis Sisi Naik (Edge-Triggered)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa menahan sensor ON selama 3 detik tetap hanya menambah hitungan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan counter internal yang sudah ber-edge dari kebutuhan debounce.</p>
  <h4>Poin bahasan</h4><p>Transisi 0 -&gt; 1 memicu kenaikan CV tepat satu kali per siklus scan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal yang berkedip (bounce) 4 kali dalam 100 ms akan menambah hitungan 4 kali!</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasang filter debounce TON (Bab 5C) di depan input CU bila sensor rentan getar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kardus tergetar di depan sensor fotolistrik menghasilkan 3 pulsa palsu; debounce 100 ms menjaga hitungan tepat 1. Latihan: berapa kenaikan CV bila sensor menyala kontinu 10 detik tanpa turun? (kunci: 1).</p>
  <h4>Batas Cakupan</h4><p>Penting untuk akurasi jumlah produksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dengan Bab 8A. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Reset Otomatis Batch Counter untuk Pengepakan Berulang</h3></summary>
  <p><strong>Catatan:</strong> Mereset CTU otomatis sesaat setelah Q aktif sambil menggerakkan konveyor kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereset CTU otomatis sesaat setelah Q aktif sambil menggerakkan konveyor kotak.</p>
  <h4>Poin bahasan</h4><p>Menghindari kehilangan hitungan kotak saat proses pemindahan sedang berlangsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungkan Q (atau pulsa selesai dorong) ke pin R pada CTU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sinyal R tidak hanya hidup 1 scan bila ada lampu indikator atau silinder yang perlu waktu bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat CV = 12, aktifkan timer TP 2 s untuk mendorong kotak penuh keluar dan reset counter saat dorongan selesai. Latihan: mengapa mereset CTU langsung oleh Q tanpa tunda dapat membuat silinder pendorong gagal bergerak? (kunci: Q hanya aktif 1 scan lalu langsung hilang).</p>
  <h4>Batas Cakupan</h4><p>Pola pemrograman industri penting.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug paling sering pada batching. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Cascading Dua CTU untuk Menghitung Jutaan Produk</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan counter satuan dan counter ribuan untuk melewati batas INT 16-bit (32.767).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan counter satuan dan counter ribuan untuk melewati batas INT 16-bit (32.767).</p>
  <h4>Poin bahasan</h4><p>Menghindari integer overflow pada penghitung produksi tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas INT bertanda 16-bit = +32.767.</p>
  <h4>Rumus &amp; prosedur</h4><p>CTU_1 (PV = 1.000) memberi pulsa ke CTU_2 lalu auto-reset; total = CV_2 * 1.000 + CV_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CV_2 = 14 dan CV_1 = 235 berarti total produksi 14.235 unit. Latihan: berapa total unit jika CV_2 = 50 dan CV_1 = 8? (kunci: 50.008 unit).</p>
  <h4>Batas Cakupan</h4><p>Alternatif modern: gunakan tipe data DINT/UDINT 32-bit.</p>
  <h4>Keterkaitan</h4><p>Keterampilan praktis pada PLC kompak. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Batas INT (16-bit) vs DINT (32-bit) pada Counter</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan counter 16-bit cukup dan kapan wajib memakai 32-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan counter 16-bit cukup dan kapan wajib memakai 32-bit.</p>
  <h4>Poin bahasan</h4><p>Menghitung waktu sebelum counter mengalami overflow pada laju produksi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>INT maksimum = 32.767; DINT maksimum = 2.147.483.647.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_overflow = max_count / laju_per_detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju 2 botol/detik, INT 16-bit penuh dalam 32.767 / 2 = 16.383 detik (~4,5 jam!). Latihan: apakah INT aman untuk penghitung total harian pada laju 2 botol/detik? (kunci: tidak, wajib memakai DINT atau cascading).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan overflow.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 8. Sumber: IEC 61131-3:2025.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Counter Dua Arah (CTUD) untuk Kapasitas Sistem</h2></summary>
<p><strong>Catatan:</strong> Menggunakan penghitung naik-turun CTUD untuk memantau jumlah benda di dalam konveyor akumulasi atau ruang parkir.</p>
  <details>
  <summary><h3>A. Anatomi Blok CTUD: CU, CD, R, LD, PV, QU, QD, dan CV</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh delapan pin standar blok counter dua arah IEC 61131-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantau kondisi penuh (QU) dan kondisi kosong (QD) sekaligus.</p>
  <h4>Poin bahasan</h4><p>QU = TRUE jika CV &gt;= PV; QD = TRUE jika CV &lt;= 0.</p>
  <h4>Definisi &amp; notasi</h4><p>CTUD menggabungkan fungsi CTU dan CTD dalam satu nilai CV tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>R mereset CV ke 0; LD memuat PV ke CV; CU menambah 1 dan CD mengurangi 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang oven menampung maks PV = 8 baki; QU mengunci pintu masuk saat penuh, QD mengizinkan pemanasan mati saat kosong. Latihan: bila CV = 0 dan ada 1 barang keluar tanpa pengaman, apa nilai CV pada CTUD bertanda INT? (kunci: -1, sehingga wajib dikunci dengan !QD).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas encoder kuadratur A/B.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik pelacakan inventori zona. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan Pulsa CU dan CD Serentak pada Satu Scan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku CTUD ketika satu benda masuk dan satu benda keluar bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada hitungan yang hilang saat proses kontinu.</p>
  <h4>Poin bahasan</h4><p>Secara matematis: +1 - 1 = 0 sehingga CV tetap sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada implementasi IEC standar, kedua sisi naik dievaluasi dalam satu pemanggilan blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji simulasi skenario CU=1 dan CD=1 pada scan sama sebelum komisioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila 5 botol berada di jalur akumulasi lalu 1 masuk dan 1 keluar serentak, CV tetap 5. Latihan: apakah CV berubah bila keduanya aktif bersamaan? (kunci: tidak, tetap 5).</p>
  <h4>Batas Cakupan</h4><p>Sifat deterministik kontrol digital.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat penghitungan jalur cepat. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Mengunci Nilai CV pada Rentang 0 sampai PV</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan syarat kontak NC dari QU pada CU dan NC dari QD pada CD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan syarat kontak NC dari QU pada CU dan NC dari QD pada CD.</p>
  <h4>Poin bahasan</h4><p>Mencegah hitungan negatif atau melampaui kapasitas fisik jalur.</p>
  <h4>Definisi &amp; notasi</h4><p>CU_izin = Sensor_Masuk AND !CTUD.QU; CD_izin = Sensor_Keluar AND !CTUD.QD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan juga alarm jika sensor tetap terpicu saat jalur sudah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika parkir berkapasitas 20 mobil, !QU memutus penghitung naik bila ada mobil mencoba memicu sensor saat penuh. Latihan: apa yang dicegah oleh kontak !QD pada jalur CD? (kunci: nilai negatif palsu saat jalur kosong).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integritas logika.</p>
  <h4>Keterkaitan</h4><p>Praktik terbaik pemrograman lapangan. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Produk Baik vs Cacat untuk Statistik Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memakai dua counter terpisah (Total dan Reject) untuk memantau mutu lini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai dua counter terpisah (Total dan Reject) untuk memantau mutu lini.</p>
  <h4>Poin bahasan</h4><p>Menghitung persentase cacat harian sederhana dari dua nilai CV.</p>
  <h4>Definisi &amp; notasi</h4><p>Reject_Rate (%) = (CV_Reject / CV_Total) * 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua counter di-reset serentak setiap pergantian shift kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CV_Total = 500 dan CV_Reject = 15 memberi reject rate 3,0%. Latihan: apakah pembagian harus dicek agar CV_Total != 0? (kunci: ya, mencegah galat division-by-zero).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi statistik OEE penuh (SCADA).</p>
  <h4>Keterkaitan</h4><p>Menjembatani PLC dasar ke pemantauan mutu. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Counter Sebelum Uji Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi preset, memori retentif, filter debounce, dan reset shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi preset, memori retentif, filter debounce, dan reset shift.</p>
  <h4>Poin bahasan</h4><p>Mencegah salah hitung produk saat start-up lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek PV &gt; 0; cek R/LD tidak aktif terus; cek debounce input; cek overflow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat status retentif CV sesuai kebijakan pabrik (hilang saat mati vs bertahan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membiarkan pin R terhubung langsung ke tombol reset yang macet TRUE membuat counter selamanya di 0. Latihan: apa dampak lupa memfilter sinyal fotolistrik produk bening? (kunci: hitungan ganda akibat pantulan).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh Bab Counter.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju MCR Bab 10. Sumber: Bolton (2015), ed. ke-6, Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Master Control Relay (MCR) dan Kontrol Zona</h2></summary>
<p><strong>Catatan:</strong> Mengenal zona aktif/nonaktif MCR, perilakunya terhadap koil OTE vs S/R, serta alternatif aman berbasis bit permisif.</p>
  <details>
  <summary><h3>A. Cara Kerja Pasangan Instruksi MCR (Start Zone dan End Zone)</h3></summary>
  <p><strong>Catatan:</strong> Mematikan sekelompok rung sekaligus ketika kondisi zona MCR bernilai FALSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mematikan sekelompok rung sekaligus ketika kondisi zona MCR bernilai FALSE.</p>
  <h4>Poin bahasan</h4><p>Memahami efek MCR terhadap koil OTE dan timer di dalam zona.</p>
  <h4>Definisi &amp; notasi</h4><p>MCR aktif (TRUE): semua rung di dalam zona dieksekusi normal; MCR FALSE: koil OTE dipaksa 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>MCR wajib selalu ditutup dengan instruksi penutup zona (END MCR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: zona 10 rung proses pemanasan dibungkus MCR yang dikendalikan oleh bit M_Heater_Zone_OK. Latihan: apa yang terjadi pada OTE di dalam zona saat MCR FALSE? (kunci: dipaksa menjadi 0 / OFF).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lompatan subrutin JMP/LBL.</p>
  <h4>Keterkaitan</h4><p>Pengenalan instruksi kontrol zona klasik. Sumber: Petruzella (2023), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Koil Set/Reset dan Timer Retentif di Dalam Zona MCR</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa MCR FALSE tidak otomatis mereset bit SET/OTL yang sudah menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari jebakan aktuator tetap ON meski zona MCR dimatikan.</p>
  <h4>Poin bahasan</h4><p>OTE dipaksa 0 oleh MCR FALSE; bit SET/OTL dan RTO tetap mempertahankan nilai terakhirnya!</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa jenis koil di dalam zona sebelum memakai MCR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: bila katup dinyalakan dengan koil SET di dalam zona MCR, mematikan MCR tidak menutup katup tersebut. Latihan: instruksi koil mana yang aman dimatikan otomatis saat MCR FALSE? (kunci: OTE standar).</p>
  <h4>Contoh &amp; latihan</h4><p>Peringatan keselamatan penting.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan mengapa banyak standar melarang MCR. Sumber: Petruzella (2023), ed. ke-6, Bab 9.</p>
  <h4>Keterkaitan</h4><p>Memasukkan koil Set (OTL) di dalam zona MCR lalu mengira ia ikut mati saat MCR OFF.</p>
  </details>
  <details>
  <summary><h3>C. MCR Perangkat Lunak Bukan Pengganti Safety Relay Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa MCR di dalam Ladder Diagram tidak memenuhi syarat E-stop IEC 60204-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa MCR di dalam Ladder Diagram tidak memenuhi syarat E-stop IEC 60204-1.</p>
  <h4>Poin bahasan</h4><p>Memisahkan fungsi kontrol zona dari fungsi keselamatan jiwa.</p>
  <h4>Definisi &amp; notasi</h4><p>MCR lunak bergantung penuh pada eksekusi CPU PLC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu kontaktor dan safety relay hardwired untuk memutus catu daya zona berisiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika CPU PLC hang atau freeze saat output ON, MCR lunak gagal mematikan motor. Latihan: di mana MCR keras (hardwired) dipasang? (kunci: pada rangkaian catu daya modul output atau koil kontaktor utama).</p>
  <h4>Batas Cakupan</h4><p>Sejalan dengan Bab 1E.</p>
  <h4>Keterkaitan</h4><p>Konsistensi standar K3 listrik. Sumber: IEC 61131-6:2012.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif Modern yang Lebih Jelas: Bit Permisif Seri di Setiap Rung</h3></summary>
  <p><strong>Catatan:</strong> Mengganti blok MCR tersembunyi dengan kontak M_Zone_Enable eksplisit di awal tiap rung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti blok MCR tersembunyi dengan kontak M_Zone_Enable eksplisit di awal tiap rung.</p>
  <h4>Poin bahasan</h4><p>Mempermudah troubleshooting teknisi saat memantau online status rung.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat teknisi membuka rung di layar laptop, syarat M_Zone_Enable langsung terlihat merah/hijau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak perlu menggulir ke atas untuk mencari pasangan MCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 rung pompa yang memakai kontak M_Auto_Enable di sisi kiri jauh lebih cepat dilacak daripada dibungkus MCR. Latihan: sebutkan alasan utama standar pemrograman pabrik modern melarang pemakaian MCR? (kunci: menyulitkan pelacakan status aktif/nonaktif rung dan rawan membiarkan bit SET menyangkut).</p>
  <h4>Batas Cakupan</h4><p>Gaya pemrograman standar industri modern.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus Bab 11-18. Sumber: Petruzella (2023), ed. ke-6, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Aturan Pengendalian Zona Aman</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist keputusan kapan menghindari MCR dan cara membersihkan program lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist keputusan kapan menghindari MCR dan cara membersihkan program lama.</p>
  <h4>Poin bahasan</h4><p>Menjaga kode program selalu transparan dan mudah dirawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit: cek SET/R di dalam MCR, cek batas akhir zona, cek E-stop hardwired.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merefaktor program lama, ganti MCR satu per satu dengan kontak permisif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan 8 rung dari zona MCR ke kontak M_Run_OK menghilangkan kebingungan saat pemeliharaan. Latihan: bagaimana cara mendeteksi zona MCR yang belum ditutup? (kunci: periksa pesan peringatan kompilator IDE).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju rangkaian praktis Bab 11-14. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rangkaian Start/Stop dan Seal-In Praktis</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi kontrol motor industri: seal-in 3-wire, multi-station start/stop, serta indikasi status dan overload.</p>
  <details>
  <summary><h3>A. Anatomi Rangkaian Start/Stop 3-Wire dengan Seal-In</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu rung standar industri untuk menghidupkan dan mematikan motor dengan tombol sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rung Start-Stop yang tahan gagal (fail-safe) dan Reset-Dominant.</p>
  <h4>Poin bahasan</h4><p>Rail Kiri -&gt; Stop (XIC, fisik NC) -&gt; Overload (XIC, fisik NC) -&gt; [Start (NO) OR Seal-in (DO_Motor)] -&gt; Koil DO_Motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak seal-in mengambil alamat koil motor sendiri (atau kontak bantu kontaktor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga kondisi: tekan Start (mengunci), lepas Start (tetap jalan), tekan Stop (langsung putus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol Start ditekan 0,3 s cukup untuk menyalakan motor hingga tombol Stop ditekan. Latihan: jika tombol Start ditekan terus dan Stop ditekan sesaat, apakah motor berhenti? (kunci: ya, karena Stop berada di luar cabang paralel).</p>
  <h4>Batas Cakupan</h4><p>Standar paling fundamental di seluruh industri.</p>
  <h4>Keterkaitan</h4><p>Dasar Bab 12-14. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Multi-Station: Banyak Tombol Start dan Stop</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan 2 atau lebih lokasi kendali (misal lokal panel dan ruang operator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang seluruh tombol Start secara paralel dan seluruh tombol Stop secara seri.</p>
  <h4>Poin bahasan</h4><p>Start total = Start_1 OR Start_2; Stop total = Stop_1 AND Stop_2 (untuk NC fisik).</p>
  <h4>Definisi &amp; notasi</h4><p>Salah menyambung Stop secara paralel akan melumpuhkan seluruh tombol Stop!</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap stasiun operator dapat mematikan mesin tanpa terhalang stasiun lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua tombol Stop NC dipasang seri sehingga menekan salah satu langsung membuka rung dan mematikan motor. Latihan: jika ada 3 tombol Start dan 3 tombol Stop NC, bagaimana hubungan masing-masing? (kunci: 3 Start paralel, 3 Stop seri).</p>
  <h4>Batas Cakupan</h4><p>Menghindari cacat keselamatan fatal.</p>
  <h4>Keterkaitan</h4><p>Wajib pada konveyor dan crane. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Umpan Balik Kontaktor (Feedback Verify) dan Alarm Gagal Jalan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perintah DO_Motor terhadap kontak bantu NO kontaktor DI_Run_FB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kontaktor macet, kabel putus, atau MCB trip dalam 2 detik.</p>
  <h4>Poin bahasan</h4><p>Jika DO_Motor = 1 AND !DI_Run_FB selama TON T#2s -&gt; SET Alarm_Fail_To_Start.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda 1-2 detik memberi waktu mekanis bagi kontaktor untuk menutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sinyal yang sama terbalik (!DO_Motor AND DI_Run_FB) untuk alarm 'Contactor Welded / Stuck Closed'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila perintah jalan aktif namun kontak bantu tidak menutup setelah 2 s, PLC memutus perintah jalan dan menyalakan alarm gangguan. Latihan: berapa waktu tunda umum untuk verifikasi kontaktor 3-fasa kecil? (kunci: 0,5 hingga 2,0 detik).</p>
  <h4>Batas Cakupan</h4><p>Meningkatkan keandalan diagnostik pabrik.</p>
  <h4>Keterkaitan</h4><p>Memakai TON Bab 5 bersama logika seal-in. Sumber: Bolton (2015), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Indikasi Lampu Status: Running, Stopped, dan Fault</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga warna lampu panel standar IEC 60073 / IEC 60204-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga warna lampu panel standar IEC 60073 / IEC 60204-1.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan status logika motor ke lampu indikator yang konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Merah/Kuning = Gangguan/Stop (sesuai standar pabrik); Hijau = Berjalan; Kuning berkedip = Alarm belum diakui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bit internal tunggal untuk status lalu arahkan ke lampu masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu hijau dinyalakan oleh DI_Run_FB (bukan hanya DO_Motor) agar mencerminkan keadaan nyata kontaktor. Latihan: mengapa lebih baik menyalakan lampu 'Running' dari kontak bantu kontaktor? (kunci: agar operator tidak tertipu saat kabel koil putus).</p>
  <h4>Batas Cakupan</h4><p>Standar antarmuka operator dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian kontrol motor. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Mode Seleksi Hand-Off-Auto (HOA)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perintah manual teknisi (jog/hand) dari perintah otomatis proses (auto).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan perintah manual teknisi (jog/hand) dari perintah otomatis proses (auto).</p>
  <h4>Poin bahasan</h4><p>Memastikan syarat overload dan Stop darurat tetap aktif di kedua mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga posisi sakelar pemilih: HAND (manual), OFF (mati), AUTO (otomatis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gabungkan cabang HAND dan AUTO ke satu koil OTE tunggal agar bebas double coil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat HOA di posisi OFF, baik tombol lokal maupun sinyal otomatis tidak bisa menyalakan pompa. Latihan: apakah kontak overload boleh di-bypass pada mode HAND? (kunci: tidak boleh, motor tetap wajib terlindungi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka HMI/SCADA.</p>
  <h4>Keterkaitan</h4><p>Pola standar pompa dan kipas industri. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>F. Fitur Jogging (Inching) Tanpa Mengunci Seal-In</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan operator menggerakkan mesin sebentar untuk penyetelan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengizinkan operator menggerakkan mesin sebentar untuk penyetelan mekanis.</p>
  <h4>Poin bahasan</h4><p>Memutus jalur seal-in ketika tombol Jog ditekan agar motor langsung berhenti saat dilepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan tombol Jog ber-kontak ganda (NO untuk nyala, NC untuk memutus cabang seal-in).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alternatif PLC: tombol Jog mengaktifkan motor langsung tanpa melewati cabang seal-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menyetel sabuk konveyor, teknisi menekan Jog sesaat; begitu jari dilepas, motor langsung berhenti tanpa perlu menekan Stop. Latihan: apa bahaya bila tombol Jog masih terhubung ke seal-in? (kunci: mesin terus melaju tak terkendali saat dilepas).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian dasar motor.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju interlock Bab 12. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Interlock (Saling Kunci) dan Motor Maju-Mundur</h2></summary>
<p><strong>Catatan:</strong> Mencegah hubung singkat fasa-ke-fasa pada motor forward-reverse melalui interlock perangkat lunak sekaligus perangkat keras.</p>
  <details>
  <summary><h3>A. Pengertian Interlock: Permisif, Eksklusif, dan Sekuensial</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan tiga jenis saling kunci dalam otomasi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan tiga jenis saling kunci dalam otomasi industri.</p>
  <h4>Poin bahasan</h4><p>Memilih pola interlock yang tepat sesuai risiko mekanis dan listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Permisif (izin kondisi awal); Eksklusif (tidak boleh aktif bersamaan); Sekuensial (A harus jalan sebelum B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Interlock eksklusif wajib dipasang pada motor maju-mundur dan starter bintang-segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa pelumas wajib aktif (sekuensial) sebelum motor utama spindel diizinkan berputar. Latihan: jenis interlock apa yang mencegah kontaktor Maju dan Mundur menutup serentak? (kunci: interlock eksklusif).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada logika LD dasar.</p>
  <h4>Keterkaitan</h4><p>Konsep inti keamanan proses. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Motor Maju-Mundur (Forward-Reverse) dengan Interlock Ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kontak NC saling silang antar koil Maju dan Mundur di dalam Ladder Diagram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis dua rung forward-reverse yang aman dari perintah bersamaan.</p>
  <h4>Poin bahasan</h4><p>Rung FWD memuat kontak --|/|-- REV; rung REV memuat kontak --|/|-- FWD.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada satu scan yang sama, keduanya tidak akan pernah sama-sama bernilai TRUE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kontak NC dari feedback fisik DI_REV_FB di rung FWD dan sebaliknya untuk pengamanan ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila operator menekan tombol REV saat motor sedang FWD, perintah REV ditolak sampai motor berhenti dulu. Latihan: apa akibat hubung singkat pada daya 3-fasa jika kontaktor FWD dan REV menutup serentak? (kunci: short-circuit fasa-ke-fasa berbahaya/ledakan busur listrik!).</p>
  <h4>Batas Cakupan</h4><p>Wajib disertai interlock mekanis/listrik hardwired (Subbab 12C).</p>
  <h4>Keterkaitan</h4><p>Pola paling krusial di pengendalian motor. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan interlock di PLC tanpa memasang interlock mekanis pada kontaktor.</p>
  </details>
  <details>
  <summary><h3>C. Interlock Mekanis dan Listrik Hardwired sebagai Lapisan Kedua</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa interlock di perangkat lunak saja tidak cukup untuk kontaktor daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa interlock di perangkat lunak saja tidak cukup untuk kontaktor daya.</p>
  <h4>Poin bahasan</h4><p>Memahami prinsip pertahanan berlapis (defense in depth) pada panel kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock mekanis = palang plastik antar dua kontaktor; interlock listrik = kontak bantu NC saling silang di kabel koil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi PLC + kontak bantu NC + palang mekanis memberi perlindungan terhadap kontaktor macet/welded.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kontak utama FWD meleleh menempel (welded), software PLC tidak tahu jika tanpa feedback, namun interlock mekanis/listrik mencegah REV menarik. Latihan: komponen apa yang secara fisik menghalangi dua kontaktor menutup bersamaan? (kunci: mechanical interlock bar).</p>
  <h4>Batas Cakupan</h4><p>Wajib pada setiap starter reversing dan star-delta.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 1E. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Jeda Waktu Pembalikan Arah (Dead-Time) Menggunakan TON</h3></summary>
  <p><strong>Catatan:</strong> Memberi waktu henti aman (misal 3-5 detik) agar motor berhenti berputar sebelum berbalik arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi waktu henti aman (misal 3-5 detik) agar motor berhenti berputar sebelum berbalik arah.</p>
  <h4>Poin bahasan</h4><p>Mencegah arus lonjakan tinggi dan tegangan mekanis poros saat pembalikan mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat FWD berhenti -&gt; TON_DeadTime (T#3s) -&gt; setelah selesai, izin REV baru aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar inersia beban (kipas besar, flywheel), semakin lama dead-time dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengaduk berhenti dari FWD dan menunggu 4 detik hingga baling-baling diam sebelum REV menyala. Latihan: sebutkan satu kerugian membalik arah motor 3-fasa saat masih berputar cepat (kunci: arus plugging sangat tinggi dan torsi kejut merusak kopling/poros).</p>
  <h4>Batas Cakupan</h4><p>Untuk pengereman dinamis lanjut gunakan VFD (di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Memadukan timer TON Bab 5 dengan interlock Bab 12. Sumber: Bolton (2015), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Pembatas Posisi Fisik (Limit Switch) pada Gerak Maju-Mundur</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan motor tepat saat pintu atau meja mencapai ujung lintasan kiri/kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghentikan motor tepat saat pintu atau meja mencapai ujung lintasan kiri/kanan.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan limit switch NC fail-safe pada rung FWD dan REV.</p>
  <h4>Definisi &amp; notasi</h4><p>LS_Right (NC) memutus FWD; LS_Left (NC) memutus REV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat LS_Right tertekan, motor masih tetap diizinkan bergerak ke kiri (REV) untuk keluar dari ujung!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja bor mencapai ujung kanan menekan LS_Right; jalur FWD terputus seketika namun tombol REV tetap aktif menarik meja kembali. Latihan: apa yang terjadi jika LS_Right dipasang pada jalur bersama sebelum percabangan FWD dan REV? (kunci: meja terjebak tidak bisa mundur kembali!).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh topik interlock motor.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Star-Delta Bab 13. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Starter Bintang-Segitiga (Star-Delta)</h2></summary>
<p><strong>Catatan:</strong> Memahami alasan pengurangan arus start menjadi 1/3, urutan tiga kontaktor (KM, KS, KD), serta jeda transisi aman di LD.</p>
  <details>
  <summary><h3>A. Prinsip Pengurangan Arus Start: Hubungan Bintang (Y) vs Segitiga (D)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa motor besar di-start dengan bintang sebelum pindah ke segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara ringkas mengapa motor besar di-start dengan bintang sebelum pindah ke segitiga.</p>
  <h4>Poin bahasan</h4><p>Memahami rasio tegangan, arus, dan torsi start 1/3 pada starter star-delta.</p>
  <h4>Definisi &amp; notasi</h4><p>V_phase(Y) = V_line / sqrt(3); I_start(Y) = (1/3) * I_start(D); T_start(Y) = (1/3) * T_start(D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berlaku pada motor induksi 3-fasa yang didesain bekerja normal dalam hubungan Delta (misal 380/400 V Delta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor 15 kW memiliki arus start DOL 180 A; dengan start bintang-segitiga, arus start awal turun menjadi 60 A (1/3-nya!). Latihan: berapa persentase torsi start bintang dibanding segitiga? (kunci: sekitar 33,3% atau 1/3).</p>
  <h4>Batas Cakupan</h4><p>Pengantar tingkat dasar; tidak membahas perhitungan soft-starter atau VFD.</p>
  <h4>Keterkaitan</h4><p>Dasar urutan tiga kontaktor Subbab 13B. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Urutan Tiga Kontaktor: Main (KM), Star (KS), dan Delta (KD)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan urutan penutupan kontaktor dari tombol Start hingga operasi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan penutupan kontaktor dari tombol Start hingga operasi kontinu.</p>
  <h4>Poin bahasan</h4><p>Menulis logika rung KM, KS, dan KD lengkap dengan interlock eksklusif.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap 1: KM dan KS ON (motor jalan bintang) -&gt; TON_Star (T#5s) -&gt; Tahap 2: KS OFF, jeda transisi, KD ON.</p>
  <h4>Rumus &amp; prosedur</h4><p>KS dan KD WAJIB di-interlock silang (lunak dan keras) karena keduanya menyambung ujung lilitan secara berbeda!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama 5 detik pertama hanya KM dan KS yang aktif; setelah motor mendekati ~80% rpm nominal, KS lepas lalu KD masuk. Latihan: apa akibatnya jika KS dan KD menutup serentak? (kunci: hubung singkat 3-fasa langsung pada terminal motor).</p>
  <h4>Batas Cakupan</h4><p>Wajib memakai mechanical interlock antara KS dan KD.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung interlock Bab 12 dan TON Bab 5. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Jeda Transisi Terbuka (Open-Transition Dead-Time 50-100 ms)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan jeda singkat antara lepasnya KS dan masuknya KD agar busur api sempat padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan jeda singkat antara lepasnya KS dan masuknya KD agar busur api sempat padam.</p>
  <h4>Poin bahasan</h4><p>Mencegah arc-over saat berpindah dari bintang ke segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>TON_Trans (T#50ms sampai T#100ms) antara !KS_FB dan penyalaan KD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terlalu singkat (&lt; 20 ms): risiko busur api; terlalu lama (&gt; 300 ms): putaran motor turun drastis sehingga arus melonjak lagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan TON_Trans T#80ms setelah kontak bantu NC KS terbuka memberi ruang padam busur yang aman. Latihan: mengapa jeda transisi sebaiknya tidak disetel 5 detik? (kunci: motor melambat jauh sehingga arus re-energizing segitiga sangat besar).</p>
  <h4>Batas Cakupan</h4><p>Catatan desain praktis panel industri.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan kontaktor. Sumber: Bolton (2015), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Preset Waktu Star (T_star) Secara Praktis</h3></summary>
  <p><strong>Catatan:</strong> Panduan memilih durasi mode bintang sesuai ukuran dan beban motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Panduan memilih durasi mode bintang sesuai ukuran dan beban motor.</p>
  <h4>Poin bahasan</h4><p>Menghindari perpindahan terlalu cepat (lonjakan arus) atau terlalu lama (panas lilitan).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban ringan (pompa/kipas kecil): 3-6 detik; beban inersia besar: 8-15 detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transisi ideal terjadi saat arus motor di mode bintang sudah turun mendekati stabil (~75-85% rpm penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa sentrifugal ringan 11 kW umumnya cukup T_star = T#5s. Latihan: apakah motor berbeban berat seperti crusher harus berpindah ke delta lebih cepat atau lebih lambat dari kipas ringan? (kunci: lebih lambat agar rpm tercapai dulu).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti studi koordinasi proteksi penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan star-delta pengantar. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Keamanan Sebelum Menjalankan Motor Star-Delta</h3></summary>
  <p><strong>Catatan:</strong> Audit empat poin wajib pada simulasi dan panel sebelum diberi daya 380 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Audit empat poin wajib pada simulasi dan panel sebelum diberi daya 380 V.</p>
  <h4>Poin bahasan</h4><p>Memastikan urutan KS -&gt; dead-time -&gt; KD benar tanpa celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek interlock lunak; cek interlock mekanis; cek polaritas kabel 6 terminal U1-V1-W1/U2-V2-W2; cek OL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pertama selalu dilakukan tanpa beban mekanis atau dengan kontaktor terpisah dari daya utama (dry test).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji kering di panel 24 V memastikan LED KS menyala 5 s, mati 80 ms, lalu KD menyala tanpa pernah tumpang tindih. Latihan: sebutkan dua komponen interlock yang wajib ada antara KS dan KD (kunci: kontak bantu NC silang dan palang interlock mekanis).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju konvensi tag Bab 14. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konvensi Penamaan Tag dan Struktur Program Rapi</h2></summary>
<p><strong>Catatan:</strong> Menetapkan standar penamaan tag, komentar rung, dan pengelompokan rutin agar program PLC mudah dibaca dan dirawat tim lintas shift.</p>
  <details>
  <summary><h3>A. Pola Penamaan Tag Berbasis Prefiks I/O dan Area</h3></summary>
  <p><strong>Catatan:</strong> Mengganti alamat mentah (%I0.0, %Q0.1) dengan nama simbolik yang langsung menjelaskan fungsi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti alamat mentah (%I0.0, %Q0.1) dengan nama simbolik yang langsung menjelaskan fungsi fisik.</p>
  <h4>Poin bahasan</h4><p>Menyusun konvensi penamaan tag yang konsisten di seluruh proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Format: [Tipe]_[Area]_[Perangkat]_[Fungsi] (contoh: DI_CV1_PE_BoxDetect, DO_CV1_M1_Run).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prefiks baku: DI (Digital Input), DO (Digital Output), M (Internal Bit), T (Timer), C (Counter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nama tag DI_PMP1_OL_OK langsung memberi tahu teknisi itu adalah input overload pompa 1 tanpa membuka wiring diagram. Latihan: buatkan nama tag simbolik untuk keluaran katup buang tangki 2 (kunci: DO_TNK2_VLV_Drain).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar alamat OPC UA atau tag SCADA.</p>
  <h4>Keterkaitan</h4><p>Dasar pemeliharaan profesional. Sumber: Petruzella (2023), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Sinyal Negatif (Active-Low) yang Tidak Membingungkan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan akhiran _OK, _Healthy, atau _NC pada input fail-safe agar arti logika 1 selalu jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan akhiran _OK, _Healthy, atau _NC pada input fail-safe agar arti logika 1 selalu jelas.</p>
  <h4>Poin bahasan</h4><p>Menghindari nama ambigu seperti DI_Fault yang bernilai 1 saat normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika bit = 1 saat kondisi aman/normal, beri nama _OK atau _NotFault (contoh: DI_M1_Overload_OK).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bit = 1 saat sedang terjadi gangguan, beri nama _Fault atau _Trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol Stop fisik NC diberi nama DI_Stop_OK (1 = tidak ditekan/normal, 0 = ditekan/kabel putus). Latihan: mengapa nama DI_Estop_Pressed bernilai 1 saat normal sangat berbahaya? (kunci: membalik makna bacaan teknisi saat troubleshooting).</p>
  <h4>Batas Cakupan</h4><p>Mencegah galat tafsir saat darurat.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi Bab 2D. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Komentar Rung dan Dokumentasi Perubahan (Revision Header)</h3></summary>
  <p><strong>Catatan:</strong> Menulis keterangan maksud logika (mengapa), bukan sekadar mengulang teks simbol kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis keterangan maksud logika (mengapa), bukan sekadar mengulang teks simbol kontak.</p>
  <h4>Poin bahasan</h4><p>Memudahkan serah terima proyek dan audit pemeliharaan tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Header rutin: Nama Mesin, Versi, Tanggal, Penulis, Ringkasan Perubahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Komentar rung menjelaskan tujuan bisnis/keselamatan dari anak tangga tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih menulis 'Jika Start dan bukan Stop maka Motor ON', tulislah 'Menyalakan konveyor pengisian dengan interlock pintu pengaman tertutup'. Latihan: informasi apa yang wajib ada pada catatan revisi ketika preset timer diubah di lapangan? (kunci: tanggal, nilai lama-baru, alasan, dan nama teknisi).</p>
  <h4>Batas Cakupan</h4><p>Standar dokumentasi teknik dasar.</p>
  <h4>Keterkaitan</h4><p>Penting untuk ISO 9001 dan audit pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Organisasi Program ke Dalam Rutin Logis</h3></summary>
  <p><strong>Catatan:</strong> Memecah program besar menjadi blok rutin terpisah (Input Map, Logic, Interlock, Output Map, Alarms).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah program besar menjadi blok rutin terpisah (Input Map, Logic, Interlock, Output Map, Alarms).</p>
  <h4>Poin bahasan</h4><p>Mencegah ratusan rung bercampur aduk dalam satu file raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan eksekusi: (1) Pemetaan Input + Debounce -&gt; (2) Permisif/Mode -&gt; (3) Sekuens -&gt; (4) Output Interlock -&gt; (5) Alarm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan I/O (I/O Buffering) memudahkan mengganti nomor terminal rusak hanya di satu rung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila modul input DI0.3 rusak, cukup pindahkan kabel ke DI0.7 dan ubah 1 rung di Input Map tanpa menyentuh 20 rung logika. Latihan: mengapa memisahkan Output Map di bagian akhir mengurangi risiko double coil? (kunci: setiap koil fisik hanya muncul tepat satu kali di Output Map).</p>
  <h4>Batas Cakupan</h4><p>Pengantar struktur modular.</p>
  <h4>Keterkaitan</h4><p>Fondasi menuju SFC/POU di Buku 16. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>E. Penomoran Alamat Kertas Gambar vs Tag Memori</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan label kabel fisik di panel listrik (wire ferrule) dengan nama tag di IDE PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan label kabel fisik di panel listrik (wire ferrule) dengan nama tag di IDE PLC.</p>
  <h4>Poin bahasan</h4><p>Mempercepat pencarian kabel di panel 200+ terminal saat mesin berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Cantumkan kedua informasi (alamat terminal + nama tag) pada deskripsi tag dan daftar I/O.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan tabel I/O List resmi dalam format spreadsheet sebelum mulai mengoding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tag DI_CV1_Start dipetakan ke terminal X1:10 / %IX0.0 dengan deskripsi 'Tombol Hijau Panel Lokal'. Latihan: apa akibatnya bila label kabel fisik tidak cocok dengan daftar I/O program? (kunci: waktu downtime membengkak tajam saat troubleshooting).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14.</p>
  <h4>Keterkaitan</h4><p>Siap digunakan di studi kasus Bab 15-18. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Troubleshooting, Simulasi Offline, dan Forcing Aman</h2></summary>
<p><strong>Catatan:</strong> Menguasai metode pelacakan gangguan online monitoring, pengujian meja (FAT), dan larangan berbahaya seputar force I/O.</p>
  <details>
  <summary><h3>A. Membaca Status Rung Online (Highlight Hijau/Biru vs Abu-Abu)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri titik pemutus aliran logika virtual dari kiri ke kanan saat mesin tidak mau hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri titik pemutus aliran logika virtual dari kiri ke kanan saat mesin tidak mau hidup.</p>
  <h4>Poin bahasan</h4><p>Menemukan kondisi permisif mana yang sedang FALSE dalam hitungan detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai selalu dari koil output yang mati, lalu telusuri mundur ke kiri hingga kontak pertama yang putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah seluruh kontak di sebelah kanan titik putus bernilai TRUE atau tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor gagal jalan; saat online terlihat kontak DI_Safety_Door berwarna abu-abu (FALSE), langsung mengarah pada sakelar pintu yang kendor. Latihan: apa penyebab klasik koil tetap mati walau semua kontak di kiri tampak hijau (TRUE)? (kunci: double coil di rung bawah, rutin tidak dipanggil, atau mode Force aktif).</p>
  <h4>Batas Cakupan</h4><p>Keterampilan lapangan nomor satu.</p>
  <h4>Keterkaitan</h4><p>Memangkas waktu henti produksi. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Gangguan Perangkat Keras vs Perangkat Lunak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan LED modul I/O fisik sebagai batas pemisah tegas antara kabel lapangan dan program PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan LED modul I/O fisik sebagai batas pemisah tegas antara kabel lapangan dan program PLC.</p>
  <h4>Poin bahasan</h4><p>Menentukan cepat apakah tim listrik (kabel/sensor) atau tim otomasi (program) yang perlu bertindak.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek LED modul input: jika tombol ditekan namun LED modul mati, gangguan ada di kabel/sensor/24 VDC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika LED modul menyala tetapi status di IDE tidak sesuai, cek alamat tag atau modul rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor fotolistrik menyala LED oranye di bodi sensor, tetapi LED kanal input PLC mati -&gt; berarti kabel sinyal putus atau salah polaritas PNP/NPN. Latihan: jika DO_Valve menyala hijau di IDE dan LED output PLC menyala tetapi solenoid tidak bunyi, di mana letak gangguan? (kunci: di kabel ke solenoid, koil solenoid putus, atau sumber daya output terputus).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan isolasi bertahap.</p>
  <h4>Keterkaitan</h4><p>Prosedur wajib teknisi pemeliharaan. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Program pada Simulator Offline Sebelum Ke Panel</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi seluruh logika bit, timer, counter, dan interlock tanpa risiko kerusakan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi seluruh logika bit, timer, counter, dan interlock tanpa risiko kerusakan mekanis.</p>
  <h4>Poin bahasan</h4><p>Menyusun skenario uji (test case) lengkap sebelum hari komisioning.</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal uji 4 skenario: Normal Start-Stop, Interlock Konflik, Gangguan Overload, dan Power Cycle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil tiap skenario pada lembar checklist pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada motor maju-mundur, tekan FWD dan REV bersamaan di simulator untuk memastikan hanya satu atau nol koil yang aktif. Latihan: sebutkan satu kerugian langsung melompati uji simulasi ke panel nyata? (kunci: bug interlock dapat langsung menyebabkan hubung singkat atau tabrakan silinder).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan kualitas sebelum rilis.</p>
  <h4>Keterkaitan</h4><p>Menghemat biaya dan waktu komisioning. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Aman Penggunaan Force I/O dan Tanggung Jawab Hapus Force</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya besar meninggalkan Force ON setelah uji selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi penggunaan force hanya untuk diagnostik singkat dengan catatan tertulis.</p>
  <h4>Poin bahasan</h4><p>Force mengabaikan sinyal fisik sensor nyata dan memaksa bit tetap 0 atau 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dilarang keras mem-force sinyal E-stop, pintu pengaman, atau overload motor!</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: mem-force sensor level penuh menjadi 0 agar pompa jalan terus saat uji dapat membuat tangki meluap. Latihan: langkah wajib apa sebelum meninggalkan panel seusai debugging? (kunci: bersihkan seluruh Force aktif dan verifikasi indikator Force pada CPU mati).</p>
  <h4>Contoh &amp; latihan</h4><p>Standar K3 otomasi ketat.</p>
  <h4>Batas Cakupan</h4><p>Melindungi operator dan aset pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  <h4>Keterkaitan</h4><p>Meninggalkan status Force aktif pada sensor pengaman setelah pemeliharaan selesai.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Cross-Reference Sebelum Serah Terima</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi alamat yatim (unused tag), koil ganda, dan instans timer/counter duplikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi alamat yatim (unused tag), koil ganda, dan instans timer/counter duplikat.</p>
  <h4>Poin bahasan</h4><p>Menjamin program bersih bebas cacat tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa: 0 double coil OTE; 0 duplikat instance TON/CTU; 0 SET tanpa RESET.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus atau dokumentasikan tag cadangan sebelum rilis produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan Cross-Reference langsung menyoroti 2 kemunculan '( )' pada DO_Pump_1. Latihan: mana yang harus dicari di Cross-Reference untuk mendeteksi double coil: kontak atau penulisan koil (write)? (kunci: penulisan/write koil).</p>
  <h4>Batas Cakupan</h4><p>Alat audit standar IDE PLC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
  <details>
  <summary><h3>F. Pencadangan (Backup) Program dan Kontrol Versi Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menjaga salinan proyek terverifikasi lengkap beserta komentar dan nilai preset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga salinan proyek terverifikasi lengkap beserta komentar dan nilai preset.</p>
  <h4>Poin bahasan</h4><p>Menghindari kehilangan logika kerja jika CPU PLC rusak mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan file backup dengan penamaan Mesin_Tanggal_Versi.ext di minimal 2 lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan (compare online/offline) sebelum mengunduh perubahan baru ke pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan versi 'Conveyor_20261223_v1.2' memudahkan rollback instan jika perubahan baru menimbulkan gangguan. Latihan: mengapa upload dari PLC lama kadang kehilangan komentar rung? (kunci: beberapa PLC lama hanya menyimpan kode terkompilasi tanpa teks komentar).</p>
  <h4>Batas Cakupan</h4><p>Praktik manajemen aset otomasi.</p>
  <h4>Keterkaitan</h4><p>Penting untuk keberlanjutan operasi. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 1: Sistem Pencampur Tangki Otomatis</h2></summary>
<p><strong>Catatan:</strong> Merancang program Ladder Diagram lengkap untuk mengisi tangki hingga level penuh, mengaduk 15 detik, dan mengosongkan tangki.</p>
  <details>
  <summary><h3>A. Spesifikasi Operasi dan Daftar I/O Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel input (Start, Stop, Low/High Level, OL) dan output (Valve In, Mixer, Valve Out).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel input (Start, Stop, Low/High Level, OL) dan output (Valve In, Mixer, Valve Out).</p>
  <h4>Poin bahasan</h4><p>Memetakan seluruh sinyal fisik sebelum menulis satu rung pun.</p>
  <h4>Definisi &amp; notasi</h4><p>5 DI (Start, Stop_NC, LS_Low, LS_High, OL_OK) dan 3 DO (VLV_In, MTR_Mix, VLV_Out).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan: IDLE -&gt; FILL -&gt; MIX (15 s) -&gt; DRAIN -&gt; kembali ke IDLE atau ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat tangki kosong (LS_Low = 0) dan Start ditekan, VLV_In terbuka mengisi hingga LS_High = 1. Latihan: mengapa katup buang VLV_Out wajib di-interlock tertutup selama tahap FILL dan MIX? (kunci: mencegah cairan tumpah keluar sebelum tercampur).</p>
  <h4>Batas Cakupan</h4><p>Penerapan terpadu Bab 2-5 dan 11-12.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru proyek mini pertama. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Logika Pengisian (FILL) dengan Seal-In dan Interlock Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menulis rung pengisian yang mengunci diri dan berhenti tepat saat LS_High aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rung pengisian yang mengunci diri dan berhenti tepat saat LS_High aktif.</p>
  <h4>Poin bahasan</h4><p>Mencegah pengisian meluap melalui interlock eksklusif terhadap VLV_Out.</p>
  <h4>Definisi &amp; notasi</h4><p>M_Fill aktif saat Start (dan !M_Mix, !M_Drain), mengunci sampai LS_High = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kontak Stop_OK NC fisik dan pengaman level tinggi darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat LS_High menjadi 1, M_Fill langsung lepas dan memicu transisi ke M_Mix. Latihan: apa yang terjadi jika kabel LS_High putus saat tangki penuh (bila salah pakai NO)? (kunci: tangki meluap; gunakan NO untuk deteksi penuh atau sensor fail-safe ganda).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan seal-in Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi keamanan tangki. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Logika Pengadukan (MIX) dengan Timer TON 15 Detik</h3></summary>
  <p><strong>Catatan:</strong> Menyalakan motor pengaduk tepat 15 detik menggunakan TON dan memutus saat selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyalakan motor pengaduk tepat 15 detik menggunakan TON dan memutus saat selesai.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan interlock level minimum (mixer tidak boleh jalan kering).</p>
  <h4>Definisi &amp; notasi</h4><p>M_Mix menyalakan MTR_Mix dan TON_Mix (PT = T#15s) selama LS_Low = 1 dan OL_OK = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah TON_Mix.Q aktif, matikan M_Mix dan aktifkan M_Drain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila motor pengaduk trip overload di detik ke-8, timer berhenti dan alarm fault aktif. Latihan: berapa durasi pengadukan jika operator menekan Stop di detik ke-6? (kunci: berhenti langsung di detik ke-6, motor aman mati).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan TON Bab 5.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke tahap drain Subbab 16D. Sumber: Petruzella (2023), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Logika Pengosongan (DRAIN) hingga Level Rendah Tercapai</h3></summary>
  <p><strong>Catatan:</strong> Membuka katup buang hingga tangki benar-benar kosong lalu kembali ke status siap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuka katup buang hingga tangki benar-benar kosong lalu kembali ke status siap.</p>
  <h4>Poin bahasan</h4><p>Mengendalikan pengosongan bersih tanpa meninggalkan sisa cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>M_Drain membuka VLV_Out sampai LS_Low turun menjadi 0 (dengan opsi TOF tunda 3 s untuk tetesan akhir).</p>
  <h4>Rumus &amp; prosedur</h4><p>Interlock memastikan VLV_In dan MTR_Mix mati selama M_Drain aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan tunda ekstra TOF 3 detik setelah LS_Low = 0 membantu sisa cairan terkuras bersih dari dasar kerucut. Latihan: berapa jumlah koil OTE yang menulis VLV_Out? (kunci: tepat 1 koil OTE untuk menghindari double coil).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan TOF Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menutup satu siklus penuh proses batch. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengujian Empat Skenario Kritis Tangki</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi alur penuh, kondisi darurat Stop di tengah proses, dan trip overload.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi alur penuh, kondisi darurat Stop di tengah proses, dan trip overload.</p>
  <h4>Poin bahasan</h4><p>Membuktikan tangki bebas kebocoran dan konflik keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji normal, uji Stop saat FILL, uji OL saat MIX, uji LS_Low putus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tidak ada dua tahap (FILL/MIX/DRAIN) yang pernah aktif bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menekan Stop di tahap MIX langsung mematikan MTR_Mix dan menjaga kedua katup tertutup aman. Latihan: sebutkan syarat awal wajib agar tombol Start dapat memulai siklus baru (kunci: tangki tidak dalam status fault dan Stop_OK aktif).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Studi Kasus 2 Bab 17. Sumber: Petruzella (2023), ed. ke-6, Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 2: Konveyor Pengepakan dan Penolak Cacat</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan sensor debounce TON, pulsa ejektor TP, dan batch counter CTU pada satu lini pengemasan.</p>
  <details>
  <summary><h3>A. Spesifikasi Lini Konveyor dan Daftar I/O</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sensor deteksi botol, sensor cacat, motor konveyor, silinder ejektor, dan lampu kotak penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sensor deteksi botol, sensor cacat, motor konveyor, silinder ejektor, dan lampu kotak penuh.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan daftar I/O terstruktur sesuai konvensi Bab 14.</p>
  <h4>Definisi &amp; notasi</h4><p>DI: Start, Stop_OK, PE_Bottle, PE_Reject, OL_OK. DO: CV_Run, SOL_Reject, Lamp_Full.</p>
  <h4>Rumus &amp; prosedur</h4><p>Preset batch: PV = 12 botol baik per kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: botol cacat yang ditolak ejektor tidak boleh ikut terhitung sebagai botol baik di kotak. Latihan: bagaimana cara mencegah botol cacat terhitung oleh CTU botol baik? (kunci: gunakan kontak NC penanda cacat !M_Reject atau letakkan sensor hitung setelah zona reject).</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 5, 6, 8, dan 14.</p>
  <h4>Keterkaitan</h4><p>Kasus industri pengemasan nyata. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Debounce Sensor Produk dan Pulsa Silinder Ejektor (TP)</h3></summary>
  <p><strong>Catatan:</strong> Menyaring kilatan palsu pada PE_Bottle dan menembakkan silinder penolak selama 350 ms.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kilatan palsu pada PE_Bottle dan menembakkan silinder penolak selama 350 ms.</p>
  <h4>Poin bahasan</h4><p>Menjamin akurasi deteksi dan konsistensi gaya dorong ejektor.</p>
  <h4>Definisi &amp; notasi</h4><p>TON_Debounce (T#80ms) pada PE_Bottle; TP_Eject (T#350ms) memicu SOL_Reject.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunda sedikit (TON_Delay) bila sensor cacat berada di hulu silinder ejektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jarak sensor ke silinder 0,30 m pada laju sabuk 0,50 m/s memberi jeda tepat 600 ms sebelum TP_Eject aktif. Latihan: berapa jeda bila laju sabuk dipercepat menjadi 1,0 m/s? (kunci: 300 ms).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan TP Bab 6C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kinematika sabuk dengan timing PLC. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Batch Counter 12 Botol dengan Penghentian Sementara Kotak</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan pengumpanan saat kotak mencapai 12 botol dan menyalakan indikator ganti kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghentikan pengumpanan saat kotak mencapai 12 botol dan menyalakan indikator ganti kotak.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada botol ke-13 jatuh sebelum kotak baru siap.</p>
  <h4>Definisi &amp; notasi</h4><p>CTU_Batch (PV = 12) menghitung sisi naik PE_Bottle_Clean.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat CTU_Batch.Q aktif -&gt; CV_Run berhenti, Lamp_Full menyala hingga operator menekan tombol Reset/NextBox.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: begitu operator meletakkan kotak kosong dan menekan NextBox, counter di-reset ke 0 dan konveyor kembali berjalan. Latihan: apakah tombol NextBox sebaiknya melewati R_TRIG atau langsung ke pin R? (kunci: langsung ke R aman, asalkan tombol tidak tertahan macet).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan CTU Bab 8A.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke reset otomatis/manual. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Alarm Kotak Tidak Diganti (Timeout 30 Detik) dengan Blinker</h3></summary>
  <p><strong>Catatan:</strong> Menyalakan lampu berkedip 1 Hz jika kotak penuh dibiarkan terlalu lama tanpa diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyalakan lampu berkedip 1 Hz jika kotak penuh dibiarkan terlalu lama tanpa diganti.</p>
  <h4>Poin bahasan</h4><p>Mempercepat respons operator di lini produksi sibuk.</p>
  <h4>Definisi &amp; notasi</h4><p>CTU_Batch.Q memicu TON_Timeout (T#30s) -&gt; mengaktifkan generator flasher Bab 6E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suara buzzer dapat dimatikan sementara oleh tombol Silence tanpa mematikan lampu berkedip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 30 detik kotak penuh tak terganti, lampu kuning berubah dari nyala tetap menjadi berkedip 1 Hz. Latihan: berapa nilai PT_ON dan PT_OFF untuk flasher 1 Hz duty cycle 50%? (kunci: masing-masing T#500ms).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan flasher Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ergonomi peringatan operator. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Penghitungan Total Produksi Shift dengan DINT/Cascading</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan counter total harian agar manajemen dapat mencatat hasil shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan counter total harian agar manajemen dapat mencatat hasil shift.</p>
  <h4>Poin bahasan</h4><p>Mencegah overflow ketika produksi melampaui 32.767 botol.</p>
  <h4>Definisi &amp; notasi</h4><p>C_Box_Total menghitung setiap kali CTU_Batch.Q naik (1 kotak = 12 botol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total botol = C_Box_Total.CV * 12 + CTU_Batch.CV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila 250 kotak penuh sudah lewat dan 7 botol ada di kotak aktif, total produksi adalah 3.007 botol. Latihan: berapa total jika 100 kotak penuh dan 11 botol di kotak aktif? (kunci: 1.211 botol).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan PLC dasar ke pelaporan produksi. Sumber: Petruzella (2023), ed. ke-6, Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 3: Pintu Gerbang dan Pengaman Area</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan motor maju-mundur, limit switch, sensor halangan fotolistrik, dan dead-time pembalikan arah.</p>
  <details>
  <summary><h3>A. Spesifikasi Gerak dan Daftar I/O Pintu Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Merancang kendali aman gerbang industri memakai dua tombol (Open/Close), dua limit switch, dan sensor halangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kendali aman gerbang industri memakai dua tombol (Open/Close), dua limit switch, dan sensor halangan.</p>
  <h4>Poin bahasan</h4><p>Memastikan pintu tidak pernah menjepit kendaraan atau operator.</p>
  <h4>Definisi &amp; notasi</h4><p>DI: PB_Open, PB_Close, Stop_OK, LS_Open_NC, LS_Close_NC, PE_Safety_OK, OL_OK. DO: MTR_Open, MTR_Close.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interlock eksklusif lunak dan keras antara MTR_Open dan MTR_Close.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat gerbang menutup dan ada orang memutus PE_Safety_OK, gerbang langsung berhenti dan berbalik membuka. Latihan: mengapa sensor PE_Safety_OK sebaiknya aktif-rendah (putus kabel = 0)? (kunci: fail-safe sehingga kabel putus menghentikan gerak tutup).</p>
  <h4>Batas Cakupan</h4><p>Penerapan Bab 12 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Kasus nyata keselamatan area pabrik. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Rung Buka dan Tutup dengan Limit Switch Ujung</h3></summary>
  <p><strong>Catatan:</strong> Memutus motor buka tepat di LS_Open dan motor tutup tepat di LS_Close.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus motor buka tepat di LS_Open dan motor tutup tepat di LS_Close.</p>
  <h4>Poin bahasan</h4><p>Memastikan arah kebalikan selalu tetap tersedia di masing-masing ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>MTR_Open berhenti saat LS_Open_NC = 0; MTR_Close berhenti saat LS_Close_NC = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kontak NC silang antar MTR_Open dan MTR_Close di dalam masing-masing rung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pintu terbuka penuh (LS_Open_NC = 0), menekan PB_Open tidak berefek, tetapi PB_Close langsung menutup gerbang. Latihan: apa akibat salah menempatkan LS_Open di seri sebelum percabangan kedua motor? (kunci: pintu terkunci terbuka selamanya).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan Bab 12E.</p>
  <h4>Keterkaitan</h4><p>Pencegahan cacat mekanis ujung lintasan. Sumber: Bolton (2015), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan Aman Saat Sensor Halangan Terpicu (Dead-Time)</h3></summary>
  <p><strong>Catatan:</strong> Memberi jeda 1,5 detik ketika menutup dihentikan oleh sensor halangan sebelum motor berbalik membuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi jeda 1,5 detik ketika menutup dihentikan oleh sensor halangan sebelum motor berbalik membuka.</p>
  <h4>Poin bahasan</h4><p>Mencegah arus plugging dan kejut roda gigi saat pintu berbalik arah cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>PE_Safety_OK = 0 saat menutup -&gt; lepas MTR_Close -&gt; TON_Rev (T#1500ms) -&gt; nyalakan MTR_Open.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan lampu berkedip dan klakson selama pintu bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kendaraan melintas memutus sinar fotolistrik; gerbang berhenti 1,5 s lalu membuka penuh kembali. Latihan: komponen apa yang tetap melindungi operator jika PLC gagal membaca sensor? (kunci: tepi pengaman mekanis/safety edge hardwired).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan Bab 12D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan elektrikal dan mekanis. Sumber: Petruzella (2023), ed. ke-6, Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Timer Timeout Gerak Macet (Travel Time Supervision)</h3></summary>
  <p><strong>Catatan:</strong> Mematikan motor otomatis bila pintu tidak mencapai limit switch dalam 20 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mematikan motor otomatis bila pintu tidak mencapai limit switch dalam 20 detik.</p>
  <h4>Poin bahasan</h4><p>Melindungi motor dari terbakar jika rel macet atau rantai putus.</p>
  <h4>Definisi &amp; notasi</h4><p>MTR_Open ATAU MTR_Close aktif -&gt; TON_Travel (T#20s) -&gt; SET Alarm_Jam, lepas motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Preset waktu dipilih sekitar 130-150% dari waktu buka/tutup normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu tempuh normal pintu 14 detik; preset pengawas 20 detik aman untuk operasi normal namun cepat memutus jika rel terganjal batu. Latihan: berapa preset yang wajar bila gerak normal 10 detik? (kunci: 13 hingga 15 detik).</p>
  <h4>Batas Cakupan</h4><p>Fitur proteksi industri wajib.</p>
  <h4>Keterkaitan</h4><p>Memakai TON sebagai watchdog proses. Sumber: Bolton (2015), ed. ke-6, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan Otomatis Opsional (Auto-Close Delay)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan opsi TOF/TON 30 detik untuk menutup pintu otomatis hanya saat mode Auto aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan opsi TOF/TON 30 detik untuk menutup pintu otomatis hanya saat mode Auto aktif.</p>
  <h4>Poin bahasan</h4><p>Menjaga area tetap tertutup aman tanpa bergantung pada ingatan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>LS_Open penuh AND Mode_Auto AND PE_Safety_OK -&gt; TON_AutoClose (T#30s) -&gt; perintah tutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali ada kendaraan memutus PE_Safety_OK, hitungan 30 detik di-reset ulang ke 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila truk masih berdiri di depan pintu, pintu tidak akan pernah mulai menutup. Latihan: apakah fitur Auto-Close boleh aktif saat sakelar HOA di posisi HAND? (kunci: tidak, hanya pada posisi AUTO).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 3.</p>
  <h4>Keterkaitan</h4><p>Sintesis lengkap kontrol diskrit Buku 15. Sumber: Petruzella (2023), ed. ke-6, Bab 6-7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Penutup dan Transisi Menuju Buku 16</h2></summary>
<p><strong>Catatan:</strong> Merangkum daftar periksa kompetensi Ladder Diagram serta memetakan batas lanjut menuju bahasa IEC 61131-3 lainnya.</p>
  <details>
  <summary><h3>A. Daftar Periksa Audit Mandiri Program Ladder Diagram</h3></summary>
  <p><strong>Catatan:</strong> Merangkum delapan syarat mutu wajib sebelum program diunduh ke pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum delapan syarat mutu wajib sebelum program diunduh ke pabrik.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap proyek LD bebas bug fatal dan mudah dirawat.</p>
  <h4>Definisi &amp; notasi</h4><p>8 cek: E-stop hardwired, STOP fail-safe NC, 0 double coil, Reset-dominant, tag unik timer/counter, debounce, dead-time motor, dan force bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan checklist pada setiap rilis revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa Cross-Reference untuk memastikan 0 double coil hanya memakan 2 menit namun menghemat berjam-jam downtime. Latihan: mana yang lebih aman untuk koil darurat: Set-Dominant atau Reset-Dominant? (kunci: Reset-Dominant).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kualitas menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup inti Buku 15. Sumber: Petruzella (2023), ed. ke-6, Bab 5-9.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Tetap Memakai Ladder Diagram vs Beralih Bahasa</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batasan praktis LD ketika logika matematika atau urutan multi-langkah mulai rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batasan praktis LD ketika logika matematika atau urutan multi-langkah mulai rumit.</p>
  <h4>Poin bahasan</h4><p>Memilih bahasa IEC 61131-3 terbaik per bagian proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>LD: interlock diskrit &amp; kontrol motor; ST: rumus matematika &amp; loop; FBD: aliran proses/PID; SFC: urutan tahap besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu proyek PLC modern umumnya menggabungkan beberapa bahasa sesuai kekuatannya masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tetap tulis interlock motor dan E-stop status dalam LD agar mudah dibaca teknisi listrik, lalu panggil blok ST untuk kalkulasi skala suhu. Latihan: bahasa mana yang paling ideal untuk rumus regresi atau loop array? (kunci: Structured Text / ST).</p>
  <h4>Batas Cakupan</h4><p>Menghindari fanatisme satu bahasa.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke Buku 16. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>C. Peta Transisi ke Buku 16: Bahasa IEC 61131-3 Lainnya</h3></summary>
  <p><strong>Catatan:</strong> Memetakan materi yang sengaja tidak dibahas di Buku 15 agar tidak tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan materi yang sengaja tidak dibahas di Buku 15 agar tidak tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Mengenalkan ST, FBD, SFC, dan IL secara garis besar sebagai kelanjutan seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 16 mengupas tuntas sintaks ST, blok FBD, langkah-transisi SFC, dan transisi IL yang deprecated.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan seluruh konsep tag, timer, dan counter dari Buku 15 sebagai fondasi Buku 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok TON, TOF, TP, CTU, CTD, dan CTUD memiliki nama pin identik baik di LD maupun di ST dan FBD. Latihan: apakah IEC 61131-3:2025 masih mempertahankan IL sebagai bahasa aktif penuh? (kunci: tidak, IL telah dinyatakan deprecated pada edisi ke-3/4).</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan tegas antar-buku.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi ke Blueprint Buku 16.md. Sumber: IEC 61131-3:2025.</p>
  </details>
  <details>
  <summary><h3>D. Peta Transisi ke Buku 17: Instruksi Aritmatika, Analog, dan Gerak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perpindahan dari dunia bit biner (0/1) ke angka nyata (INT, REAL) dan sinyal 4-20 mA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perpindahan dari dunia bit biner (0/1) ke angka nyata (INT, REAL) dan sinyal 4-20 mA.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan dasar diskrit Buku 15 dengan pengendalian kontinu industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 17 membahas scaling analog, komparator, instruksi matematika, serta blok gerak dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh logika boolean Buku 15 tetap dipakai untuk mengaktifkan atau mengunci mode gerak di Buku 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komparator suhu &gt; 80 C menghasilkan bit boolean yang masuk langsung ke rung interlock LD Buku 15. Latihan: rentang arus standar instrumen analog industri yang akan ditemui di Buku 17? (kunci: 4-20 mA).</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan tegas antar-buku.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Blueprint Buku 17.md. Sumber: Petruzella (2023), ed. ke-6, Bab 10-11.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan Utama dan Standar Resmi yang Disarankan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar bacaan terverifikasi untuk memperdalam pemrograman PLC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan daftar bacaan terverifikasi untuk memperdalam pemrograman PLC industri.</p>
  <h4>Poin bahasan</h4><p>Mengarahkan pembaca ke sumber primer resmi dan buku teks akademik.</p>
  <h4>Definisi &amp; notasi</h4><p>IEC 61131-3:2025 (ed. ke-4.0); IEC 61131-6:2012; Petruzella (2023) ed. ke-6; Bolton (2015) ed. ke-6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu rujuk dokumentasi manual vendor (Siemens, Rockwell, Mitsubishi, Omron) untuk detail alamat perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa Annex B IEC 61131-3:2025 untuk daftar perubahan fitur dibanding edisi 2013. Latihan: standar IEC bagian berapa yang mengatur keselamatan fungsional PLC? (kunci: IEC 61131-6).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh isi Buku 15.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Blueprint Buku 15.md. Sumber: IEC 61131-3:2025.</p>
  </details>
</details>
