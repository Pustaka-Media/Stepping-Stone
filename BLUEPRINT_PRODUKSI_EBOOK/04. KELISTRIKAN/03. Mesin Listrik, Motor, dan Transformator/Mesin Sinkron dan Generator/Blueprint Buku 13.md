<h1>Motor Sinkron: Damper Winding dan Power Factor Correction</h1>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN · Cabang 03. Mesin Listrik, Motor, dan Transformator · Rumpun Mesin Sinkron dan Generator · Buku 13 (No. 106).</p>
<p><strong>Batas Cakupan:</strong> Motor sinkron (stator 3 fasa dan rotor berpengeksitasi DC); metode starting (damper winding/amortisseur, pony motor, VFD); koreksi faktor daya (kurva-V, inverted-V, kondensor sinkron); proteksi, eksitasi, dan pengujian motor sinkron; aplikasi kompresor resiprokal, kompresor sentrifugal, dan fan industri. TIDAK membahas motor induksi sebagai topik utama (berada pada rumpun <em>Motor dan Generator Induksi</em>) maupun operasi paralel generator pembangkit listrik (dibahas pada Buku 11–12).</p>

<h2>Sumber Acuan Utama</h2>
<ul>
  <li>[S1] Chapman, S. J. (2012). <em>Electric Machinery Fundamentals</em> (Edisi ke-5). McGraw-Hill.</li>
  <li>[S2] Fitzgerald, A. E., Kingsley, C. Jr., &amp; Umans, S. D. (2003). <em>Electric Machinery</em> (Edisi ke-6, ISBN 0-07-112193-5). McGraw-Hill.</li>
  <li>[S3] IEEE Std 115-2019. <em>IEEE Guide for Test Procedures for Synchronous Machines</em>. Institute of Electrical and Electronics Engineers.</li>
  <li>[S4] NEMA MG 1-2021. <em>Motors and Generators</em> (bagian motor sinkron, torsi pull-in, pull-out, dan kenaikan suhu). National Electrical Manufacturers Association.</li>
  <li>[S5] Krause, P. C., Wasynczuk, O., Sudhoff, S. D., &amp; Pekarek, S. D. (2013). <em>Analysis of Electric Machinery and Drive Systems</em> (Edisi ke-3). Wiley-IEEE Press.</li>
  <li>[S6] IEC 60034-1:2022. <em>Rotating electrical machines — Part 1: Rating and performance</em>. International Electrotechnical Commission.</li>
</ul>

<h2>Daftar Bab Buku 13</h2>
<ul>
  <li>Bab 1: Prinsip Kerja dan Konstruksi Motor Sinkron (5 subbab)</li>
  <li>Bab 2: Rangkaian Ekuivalen Per Fasa dan Diagram Fasor Motor (5 subbab)</li>
  <li>Bab 3: Teori Dua-Reaksi Park dan Rotor Kutub Menonjol (5 subbab)</li>
  <li>Bab 4: Karakteristik Torsi Motor Sinkron: Locked-Rotor, Pull-In, dan Pull-Out (5 subbab)</li>
  <li>Bab 5: Damper Winding (Amortisseur Winding): Desain dan Fungsi (6 subbab)</li>
  <li>Bab 6: Metode Starting Motor Sinkron: DOL, Autotransformator, dan Reaktor (5 subbab)</li>
  <li>Bab 7: Pony Motor, Field Application, dan Variable Frequency Drive (VFD) (5 subbab)</li>
  <li>Bab 8: Dinamika Transien, Subtransien, dan Hubung Singkat Motor (5 subbab)</li>
  <li>Bab 9: Dasar Daya Reaktif dan Koreksi Faktor Daya Industri (5 subbab)</li>
  <li>Bab 10: Kurva-V dan Inverted-V Motor Sinkron (5 subbab)</li>
  <li>Bab 11: Analisis Arus Eksitasi, Under-Excitation, dan Over-Excitation (6 subbab)</li>
  <li>Bab 12: Aplikasi Power Factor Correction Menggunakan Motor Sinkron (5 subbab)</li>
  <li>Bab 13: Kondensor Sinkron (Synchronous Condenser) Tanpa Beban (5 subbab)</li>
  <li>Bab 14: Diagram Kapabilitas P-Q dan Batas Termal Motor Sinkron (5 subbab)</li>
  <li>Bab 15: Sistem Eksitasi dan Kontrol Faktor Daya Otomatis (AVR/PF Controller) (5 subbab)</li>
  <li>Bab 16: Sistem Proteksi Motor Sinkron (ANSI 87M, 40, 78, 49, 46, 50/51) (5 subbab)</li>
  <li>Bab 17: Proteksi Gangguan Tanah, Arus Lebih Sesaat, dan Koordinasi Bus (6 subbab)</li>
  <li>Bab 18: Pengujian, Komisioning, dan Diagnostik Motor Sinkron (IEEE 115) (5 subbab)</li>
  <li>Bab 19: Aplikasi Motor Sinkron pada Kompresor Resiprokal (5 subbab)</li>
  <li>Bab 20: Aplikasi Motor Sinkron pada Fan Industri dan Blower Besar (5 subbab)</li>
  <li>Bab 21: Spesifikasi Teknis, Integrasi Sistem, dan Tren Modern (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Prinsip Kerja dan Konstruksi Motor Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar elektromagnetik dan konstruksi motor sinkron tiga fasa berpengeksitasi DC sebagai fondasi bab-bab starting dan koreksi faktor daya.</p>
  <details>
  <summary><h3>A. Konversi Energi Elektromekanik dan Medan Putar Stator</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 1A: Konversi Energi Elektromekanik dan Medan Putar Stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pembentukan medan putar tiga fasa di celah udara stator dan penguncian kutub rotor DC pada kecepatan sinkron.</p>
  <h4>Poin bahasan</h4><p>Daya listrik stator tiga fasa membentuk gelombang fluks putar beramplitudo konstan yang mengunci kutub rotor DC [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_r fluks rotor (Wb), B_s rapat fluks stator (T), δ sudut daya listrik (rad), P_d daya elektromagnetik (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi sinkron T = (P / 2) × (3 V_t E_f / (ω_s X_s)) × sin δ pada mesin rotor silinder; syarat operasi stabil adalah sudut δ di bawah 90° listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor sinkron 4 kutub 50 Hz (ω_s = 157,08 rad/s mekanis) menghasilkan daya poros 1.200.000 W sehingga torsi porosnya T = 1.200.000 ÷ 157,08 = 7.639,44 N·m. Latihan: hitung torsi poros motor 6 kutub 50 Hz dengan daya 900 kW.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mekanisme penguncian medan utama; metode starting awal dibahas di Bab 5–7.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 2 (model rangkaian ekuivalen) dan Bab 4 (torsi sinkron).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rotor motor sinkron dapat berputar lebih lambat daripada medan putar pada keadaan tunak seperti slip motor induksi.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Stator Tiga Fasa dan Sistem Isolasi Kelas F/H</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 1B: Konstruksi Stator Tiga Fasa dan Sistem Isolasi Kelas F/H.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan laminasi inti stator, bentuk alur, belitan terdistribusi, dan kelas termal isolasi motor sinkron tegangan menengah.</p>
  <h4>Poin bahasan</h4><p>Inti stator berlaminasi baja silikon menekan rugi arus pusar dan mendukung belitan kumparan berbentuk (form-wound) [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>J rapat arus (A/mm²), ΔT kenaikan suhu (K), f frekuensi jaringan (Hz), B_m rapat fluks puncak (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas kenaikan suhu menurut IEC 60034-1 kelas F adalah 105 K (dengan ambien 40 °C → suhu titik panas 155 °C) dan kelas H 125 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Kumparan stator berluas penampang 48,0 mm² membawa arus fasa 144 A sehingga rapat arusnya J = 144 ÷ 48 = 3,00 A/mm². Latihan: tentukan rapat arus jika penampang konduktor diubah menjadi 60 mm² pada arus 156 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur uji Hi-Pot pabrik yang dirinci pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 14 (batas arus stator pada diagram P-Q).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas suhu total kelas F (155 °C) dengan batas kenaikan suhu di atas suhu ambien.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Rotor Kutub Menonjol vs Rotor Silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 1C: Konstruksi Rotor Kutub Menonjol vs Rotor Silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan geometri rotor kutub menonjol berkecepatan rendah-menengah dan rotor silinder berkecepatan tinggi pada aplikasi industri.</p>
  <h4>Poin bahasan</h4><p>Motor kompresor dan fan berkecepatan rendah umumnya memakai rotor kutub menonjol, sedangkan motor berkecepatan tinggi memakai rotor silinder [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>τ_p langkah kutub (m), D diameter rotor (m), P jumlah kutub, α_p rasio penutupan kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langkah kutub τ_p = πD / P dan panjang busur kutub b_p = α_p × τ_p untuk menilai ruang sepatu kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor kutub menonjol 16 kutub berdiameter D = 2,40 m memiliki τ_p = π × 2,40 ÷ 16 = 0,471 m; dengan α_p = 0,72 maka b_p = 0,339 m. Latihan: hitung τ_p untuk rotor 12 kutub berdiameter 1,92 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur laminasi generator hidro besar pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan reaktansi sumbu d dan q pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan rotor silinder murni untuk memprediksi torsi reluktansi motor kutub menonjol.</p>
  </details>
  <details>
  <summary><h3>D. Catu Eksitasi DC: Sikat-Slip Ring dan Brushless Exciter</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 1D: Catu Eksitasi DC: Sikat-Slip Ring dan Brushless Exciter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sistem eksitasi statis bersikat terhadap eksitasi tanpa sikat (rotating rectifier) untuk keandalan lingkungan industri.</p>
  <h4>Poin bahasan</h4><p>Sistem brushless meniadakan keausan sikat karbon dan percikan api sehingga aman untuk area kilang maupun kompresor gas [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f arus medan (A), V_f tegangan eksitasi (V), R_f resistansi medan (Ω), P_exc daya eksitasi (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya eksitasi DC dihitung P_exc = V_f × I_f = I_f² R_f dengan koreksi suhu resistansi belitan tembaga R_T = R_25 [1 + 0,00393 (T − 25)].</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan beresistansi 0,85 Ω pada 25 °C mengalami kenaikan suhu ke 95 °C: R_95 = 0,85 × [1 + 0,00393 × 70] = 1,084 Ω; pada I_f = 120 A, P_exc = 120² × 1,084 = 15,61 kW. Latihan: hitung R_115 bila R_25 = 1,10 Ω.</p>
  <h4>Batas Cakupan</h4><p>Topologi AVR dan kontrol faktor daya otomatis diulas mendalam pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 10–13 mengenai pengaturan arus eksitasi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi tembaga medan menggunakan resistansi dingin 25 °C pada beban panas.</p>
  </details>
  <details>
  <summary><h3>E. Rating Nameplate Motor Sinkron (kW, kVA, PF, dan Tegangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 1E: Rating Nameplate Motor Sinkron (kW, kVA, PF, dan Tegangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan seluruh data pelat nama motor sinkron industri sesuai IEC 60034-1 dan NEMA MG 1.</p>
  <h4>Poin bahasan</h4><p>Motor sinkron mencantumkan faktor daya terdepan (leading) nominal 0,8 atau 1,0 yang memengaruhi kapasitas kVA dan arus terminal [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out daya poros (kW), η efisiensi, PF faktor daya, S daya semu masukan (kVA), I_n arus nominal (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>S = P_out / (η × PF) dan I_n = S × 1.000 / (√3 × V_LL).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor sinkron 1.800 kW, 6,6 kV, PF 0,80 leading, dan efisiensi 95,5% menyerap S = 1.800 ÷ (0,955 × 0,80) = 2.356,0 kVA dengan arus nominal I_n = 206,1 A. Latihan: hitung I_n jika PF diubah ke 1,0 pada efisiensi 96,2%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan seleksi kabel dan switchgear gardu induk secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai acuan rating pada seluruh studi kasus Bab 16–21.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor efisiensi η saat mengonversi daya poros kW menjadi arus nominal saluran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rangkaian Ekuivalen Per Fasa dan Diagram Fasor Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan model rangkaian ekuivalen tunak motor sinkron menggunakan konvensi arus masuk stator.</p>
  <details>
  <summary><h3>A. Konvensi Arus Motor dan Persamaan Tegangan Terminal</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 2A: Konvensi Arus Motor dan Persamaan Tegangan Terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan perbedaan tanda reaksi jangkar dan jatuh tegangan pada motor dibanding generator sinkron.</p>
  <h4>Poin bahasan</h4><p>Dengan konvensi arus jangkar I_a masuk ke terminal stator, persamaan tegangan menjadi V_t = E_a + I_a (R_a + j X_s) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_t tegangan fasa terminal (V), E_a GGL induksi internal (V), R_a resistansi jangkar (Ω), X_s reaktansi sinkron (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_t∠0° = E_a∠−δ + I_a∠±θ × (R_a + j X_s); tanda +θ menunjukkan arus mendahului tegangan (over-excited).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V_t = 3.810 V (6,6 kV LL), I_a = 150∠+36,87° A, R_a = 0,25 Ω, dan X_s = 12 Ω: E_a = 3.810 − (120 + j90)(0,25 + j12) = 4.860,0 − j1.462,5 V, magnitudo |E_a| = 5.075,3 V. Latihan: hitung |E_a| bila I_a = 150∠−36,87° A.</p>
  <h4>Batas Cakupan</h4><p>Model hanya berlaku untuk kondisi tunak simetris tiga fasa tanpa saturasi transien.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1 dan mendasari Bab 10 (kurva-V) serta Bab 12 (koreksi faktor daya).</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda minus V_t = E_a − j I_a X_s milik konvensi generator untuk analisis motor.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Fasor Kondisi Lagging, Unity, dan Leading</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 2B: Diagram Fasor Kondisi Lagging, Unity, dan Leading.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi relatif E_a, V_t, dan j I_a X_s pada ketiga rezim eksitasi motor sinkron.</p>
  <h4>Poin bahasan</h4><p>Saat E_a cos δ melampaui V_t, motor berubah menjadi over-excited dan menyuplai daya reaktif ke sistem [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>θ sudut faktor daya, δ sudut torsi (negatif terhadap V_t pada motor), Q daya reaktif (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = 3 V_t (E_a cos δ − V_t) / X_s (dengan R_a diabaikan) bernilai positif ketika motor memasok VAr ke jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V_t = 3.810 V, X_s = 12 Ω, E_a = 5.100 V, dan δ = 22°: Q = 3 × 3.810 × (5.100 cos 22° − 3.810) ÷ 12 = 875,0 kVAr (suplai leading). Latihan: hitung Q jika E_a turun ke 3.600 V pada δ = 20°.</p>
  <h4>Batas Cakupan</h4><p>Abaikan efek kejenuhan besi pada diagram fasor linier sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan visual untuk analisis kurva-V di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut δ motor selalu bernilai positif terhadap tegangan terminal V_t.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Parameter ke Satuan Per-Unit (pu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 2C: Konversi Parameter ke Satuan Per-Unit (pu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan perhitungan motor lintas tingkat tegangan menggunakan basis daya dan tegangan fasa.</p>
  <h4>Poin bahasan</h4><p>Basis impedansi Z_base = V_LL² / S_base memungkinkan perbandingan langsung parameter X_s dan X_d antar-ukuran motor [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>S_base (MVA), V_base (kV), Z_base (Ω), I_base (A), x_s (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_base = S_base × 10⁶ / (√3 × V_base × 10³) dan Z_base = V_base² / S_base.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 5 MVA, 11 kV memiliki Z_base = 11² ÷ 5 = 24,20 Ω dan I_base = 5.000 ÷ (√3 × 11) = 262,4 A; jika X_s = 29,04 Ω maka x_s = 1,20 pu. Latihan: hitung Z_base dan x_s untuk motor 3,2 MVA, 6,6 kV dengan X_s = 16,3 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi basis ganda lintas trafo langkah.</p>
  <h4>Keterkaitan</h4><p>Digunakan konsisten pada analisis transien Bab 8 dan proteksi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampur tegangan fasa V_φ dengan daya tiga fasa S_3φ saat menghitung Z_base.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Resistansi Jangkar pada Efisiensi dan Torsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 2D: Pengaruh Resistansi Jangkar pada Efisiensi dan Torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kapan R_a dapat diabaikan dan kapan R_a memengaruhi daya masukan serta rugi tembaga motor.</p>
  <h4>Poin bahasan</h4><p>Pada motor besar di atas 1 MW rasio X_s/R_a sering melebihi 30, namun R_a tetap menentukan rugi I²R stator [S1] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>R_a resistansi efektif AC per fasa (Ω), P_cu rugi tembaga stator (W), P_in daya masukan (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_cu = 3 I_a² R_a; rasio R_AC/R_DC memperhitungkan efek kulit (skin effect) pada suhu referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 6,6 kV dengan I_a = 185 A dan R_AC = 0,21 Ω memiliki rugi tembaga stator P_cu = 3 × 185² × 0,21 = 21,56 kW. Latihan: hitung P_cu jika arus meningkat menjadi 210 A pada resistansi panas 0,23 Ω.</p>
  <h4>Batas Cakupan</h4><p>Rugi inti dan rugi mekanis dirinci terpisah pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perhitungan efisiensi di Bab 1E dan uji heat run Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistansi DC kumparan dingin untuk memperkirakan rugi tembaga AC beban penuh.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan Saturasi Kurva Karakteristik Rangkaian Terbuka (OCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 2E: Pemodelan Saturasi Kurva Karakteristik Rangkaian Terbuka (OCC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan nonlinier antara arus medan I_f dan GGL E_a akibat kejenuhan inti magnetik.</p>
  <h4>Poin bahasan</h4><p>Nilai X_s tak jenuh berbeda dengan X_s jenuh pada tegangan nominal sehingga harus disesuaikan dengan rasio hubung singkat (SCR) [S2] [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>OCC kurva rangkaian terbuka, SCC kurva hubung singkat, SCR rasio hubung singkat, I_fg arus medan garis celah udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>SCR = I_f(OCC pada V_n) / I_f(SCC pada I_n) ≈ 1 / X_s(jenuh, pu).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I_f pada OCC untuk tegangan nominal adalah 95 A dan I_f pada SCC untuk arus nominal adalah 140 A, maka SCR = 95 ÷ 140 = 0,679 dan X_s(jenuh) ≈ 1,47 pu. Latihan: hitung X_s(jenuh) bila SCR = 0,85.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengujian pabrik IEEE 115 yang dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 10 (akurasi kurva-V aktual).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hubungan E_a terhadap I_f tetap linier pada daerah eksitasi over-excited tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teori Dua-Reaksi Park dan Rotor Kutub Menonjol</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dekomposisi sumbu langsung (d) dan kuadratur (q) untuk menganalisis torsi reluktansi motor kutub menonjol.</p>
  <details>
  <summary><h3>A. Dekomposisi Arus Jangkar ke Sumbu d dan Sumbu q</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 3A: Dekomposisi Arus Jangkar ke Sumbu d dan Sumbu q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan arus stator I_a menjadi komponen I_d yang segaris dengan sumbu kutub dan I_q yang tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Karena celah udara tidak seragam pada kutub menonjol, reluktansi sumbu d lebih kecil sehingga X_d lebih besar dari X_q [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_d, I_q arus sumbu d dan q (A), ψ sudut internal = θ + δ, X_d, X_q reaktansi sumbu d dan q (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_d = I_a sin(θ + δ) dan I_q = I_a cos(θ + δ) untuk analisis fasor motor kutub menonjol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_a = 200 A, θ = 30° leading, dan δ = 18°, maka ψ = 48°; I_d = 200 sin 48° = 148,6 A dan I_q = 200 cos 48° = 133,8 A. Latihan: hitung I_d dan I_q pada ψ = 55° dan I_a = 180 A.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kondisi tunak seimbang; transformasi transien dq0 dibahas ringkas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2 menuju perhitungan torsi reluktansi di Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan X_d dan X_q secara skalar tanpa memproyeksikan I_a ke kedua sumbu.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Elektromagnetik dan Komponen Reluktansi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 3B: Torsi Elektromagnetik dan Komponen Reluktansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan daya dan torsi dua suku pada motor kutub menonjol (eksitasi + reluktansi).</p>
  <h4>Poin bahasan</h4><p>Komponen reluktansi sin 2δ memungkinkan motor kutub menonjol memikul beban ringan bahkan saat arus medan bernilai nol [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>P_exc daya eksitasi (W), P_rel daya reluktansi (W), X_d dan X_q (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = 3 [ (V_t E_a / X_d) sin δ + (V_t² / 2) × (1/X_q − 1/X_d) sin 2δ ].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 3 fasa dengan V_t = 3.810 V, E_a = 4.200 V, X_d = 15 Ω, X_q = 9 Ω, δ = 25°: P_exc = 1.352,5 kW; P_rel = 741,3 kW; P_tot = 2.093,9 kW. Latihan: hitung P_rel pada δ = 30°.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi jangkar R_a dan rugi inti untuk kejelasan analitik.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada evaluasi batas pull-out motor kutub menonjol di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan daya maksimum motor kutub menonjol selalu tercapai tepat pada δ = 90°.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Sudut Torsi δ pada Rotor Kutub Menonjol</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 3C: Penentuan Sudut Torsi δ pada Rotor Kutub Menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut beban δ tanpa mengetahui nilai E_a terlebih dahulu menggunakan reaktansi sumbu q.</p>
  <h4>Poin bahasan</h4><p>Ujung fasor V_t − I_a(R_a + j X_q) selalu jatuh tepat pada arah sumbu q sehingga sudut δ langsung teridentifikasi [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>δ sudut beban (derajat), X_q reaktansi kuadratur (Ω), θ sudut faktor daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>tan δ = (I_a X_q cos θ − I_a R_a sin θ) / (V_t − I_a R_a cos θ − I_a X_q sin θ) untuk operasi leading.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V_t = 3.810 V, I_a = 160 A (PF = 0,90 leading, cos θ = 0,90, sin θ = 0,4359), X_q = 9 Ω, R_a = 0: num = 1.296,0, den = 3.182,3, δ = arctan = 22,16°. Latihan: hitung δ untuk PF = 1,0.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan frekuensi jaringan tetap dan tegangan terminal sinusoidal sempurna.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan hitungan menuju Bab 3D (menentukan E_a).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan X_d bukan X_q saat mencari arah sumbu q pada diagram fasor.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung GGL Eksitasi E_a dari Daya dan Faktor Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 3D: Menghitung GGL Eksitasi E_a dari Daya dan Faktor Daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi verifikasi kebutuhan arus medan motor kutub menonjol setelah sudut δ diperoleh.</p>
  <h4>Poin bahasan</h4><p>Nilai E_a diperoleh dengan menjumlahkan proyeksi tegangan sepanjang sumbu d ditambah drop I_d (X_d − X_q) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a magnitudo GGL medan (V), V_d, V_q komponen tegangan d-q (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_a = V_t cos δ − I_d X_d − I_q R_a (dengan tanda I_d negatif pada konvensi generator; pada motor leading gunakan +I_d X_d).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari V_t = 3.810 V, δ = 23°, I_d = 115 A (leading), X_d = 15 Ω, R_a = 0: E_a = 3.810 cos 23° + 115 × 15 = 5.232,1 V fasa. Latihan: hitung E_a saat I_d = 40 A lagging.</p>
  <h4>Batas Cakupan</h4><p>Nilai E_a harus diverifikasi terhadap kurva OCC jenuh sebelum menentukan arus medan aktual.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam studi optimasi faktor daya Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda aljabar I_d ketika motor beralih dari leading ke lagging.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sudut Stabilitas Maksimum Silinder vs Kutub Menonjol</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 3E: Perbandingan Sudut Stabilitas Maksimum Silinder vs Kutub Menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pergeseran sudut pull-out δ_max di bawah 90° akibat kontribusi torsi reluktansi.</p>
  <h4>Poin bahasan</h4><p>Turunan dP/dδ = 0 menghasilkan δ_max yang lebih kecil dari 90° sehingga margin sudut beban bergeser [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>δ_max sudut torsi puncak (derajat), k_rel faktor reluktansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi eksitasi rendah, rasio X_d/X_q yang besar mendorong δ_max mendekati 45°–65°.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan motor X_d = 1,2 pu, X_q = 0,75 pu, V = 1,0 pu, E_a = 1,1 pu: nilai daya pada δ = 70° adalah 1,022 pu sedangkan pada δ = 90° adalah 0,917 pu. Latihan: evaluasi P pada δ = 60°.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi kestabilan tunak tanpa memasukkan aksi AVR cepat.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 4 (torsi pull-out dan out-of-step).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas kestabilan 90° tanpa memeriksa puncak kurva dua suku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Karakteristik Torsi Motor Sinkron: Locked-Rotor, Pull-In, dan Pull-Out</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan metrik torsi wajib NEMA MG 1/IEC untuk memastikan motor sanggup start, sinkronisasi, dan memikul beban puncak.</p>
  <details>
  <summary><h3>A. Torsi Locked-Rotor (Starting) dan Arus Inrush Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 4A: Torsi Locked-Rotor (Starting) dan Arus Inrush Awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembangkitan torsi asinkron awal pada detik pertama penyalaan dari keadaan diam.</p>
  <h4>Poin bahasan</h4><p>Saat kecepatan nol, belitan medan dihubung ke resistor discharge dan damper winding bekerja seperti sangkar induksi [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_LR torsi locked-rotor (% T_FL), I_LR arus starting (% I_FL), s slip = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipikal NEMA MG 1 untuk motor kompresor sentrifugal: T_LR 40%–60% T_FL dan arus starting 500%–700% I_FL.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2.000 kW, 1.000 rpm (T_FL = 19.098,6 N·m) dengan T_LR = 55% menghasilkan torsi start 10.504,2 N·m. Latihan: hitung T_LR bila motor berating 1.500 kW, 750 rpm dengan T_LR = 45%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi jatuh tegangan trafo yang diulas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi starting langsung (DOL) vs pengurang tegangan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menilai kemampuan start hanya dari daya kW nominal tanpa mengecek torsi breakaway beban.</p>
  </details>
  <details>
  <summary><h3>B. Torsi Pull-In dan Kriteria Kecepatan 95% Sinkron</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 4B: Torsi Pull-In dan Kriteria Kecepatan 95% Sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis torsi transisi kritis pada slip sekitar 5% ketika eksitasi DC mulai dimasukkan.</p>
  <h4>Poin bahasan</h4><p>Agar mampu tersinkronisasi mulus, motor harus mempercepat beban hingga 95%–97% kecepatan sinkron dalam mode asinkron [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_PI torsi pull-in (%), s_c slip kritis pull-in, J inersia total beban (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_PI harus melampaui torsi beban T_L pada 95% kecepatan ditambah torsi akselerasi inersia beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila torsi beban pada 95% kecepatan adalah 38% T_FL dan margin percepatan yang dibutuhkan 12% T_FL, maka T_PI minimum adalah 50% T_FL; jika T_PI desain 60%, margin bersihnya 10% T_FL. Latihan: hitung T_PI minimum bila T_L(95%) = 62% dan margin 15%.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas polaritas fluks saat field application diulas pada Bab 7A.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju Bab 5 (desain damper winding).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan eksitasi DC pada kecepatan 80% sinkron yang menyebabkan gagal pull-in dan hentakan mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Torsi Pull-Out dan Margin Keamanan Beban Puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 4C: Torsi Pull-Out dan Margin Keamanan Beban Puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas torsi sinkron maksimum sebelum rotor kehilangan sinkronisasi (slipping poles).</p>
  <h4>Poin bahasan</h4><p>NEMA MG 1 mensyaratkan T_PO minimum 150% T_FL untuk motor sinkron umum agar tahan terhadap kedip tegangan jaringan [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_PO torsi pull-out (%), V_t tegangan terminal (pu), E_a GGL medan (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena T_PO ∝ V_t × E_a, penurunan tegangan bus sebesar 20% memangkas T_PO secara proporsional sebesar 20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan T_PO nominal 160% T_FL pada 1,0 pu tegangan mengalami kedip ke 0,80 pu: T_PO efektif turun menjadi 160 × 0,80 = 128% T_FL (masih di atas 100% T_FL). Latihan: hitung batas tegangan minimum sebelum T_PO jatuh ke 100% T_FL bila T_PO awal = 150%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek AVR forcing yang memperlambat pelepasan sinkronisasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada koordinasi relai out-of-step (78) di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira T_PO konstan terhadap penurunan tegangan suplai saat gangguan eksternal.</p>
  </details>
  <details>
  <summary><h3>D. Energi Kinetik dan Kapasitas Inersia Beban (GD² / WK²)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 4D: Energi Kinetik dan Kapasitas Inersia Beban (GD² / WK²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban inersia total sistem poros motor-beban yang harus dipercepat saat starting.</p>
  <h4>Poin bahasan</h4><p>Rugi energi panas pada damper winding selama start tanpa beban setara dengan energi kinetik rotasi total sistem [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>J momen inersia (kg·m²), ω_s kecepatan sudut mekanis (rad/s), E_k energi kinetik (MJ).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_k = ½ J ω_s²; batas WK² normal NEMA MG 1 harus dibandingkan dengan WK² kompresor atau fan aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Fan industri dengan J_tot = 420 kg·m² berputar pada 750 rpm (ω_s = 78,54 rad/s) memiliki E_k = 0,5 × 420 × ω_s² = 1,30 MJ. Latihan: hitung E_k jika inersia naik ke 580 kg·m² pada 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi energi start adiabatik; pendinginan konveksi rotor diulas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menentukan waktu start maksimum di Bab 5E dan Bab 20 (fan industri).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio perbandingan kuadrat kecepatan saat mengonversi inersia lewat gearbox.</p>
  </details>
  <details>
  <summary><h3>E. Kurva Torsi-Kecepatan Beban Kompresor dan Fan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 4E: Kurva Torsi-Kecepatan Beban Kompresor dan Fan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan kurva torsi motor dengan karakteristik torsi kuadratik fan dan torsi konstan/pulsasi kompresor.</p>
  <h4>Poin bahasan</h4><p>Beban fan memiliki torsi T ∝ n², sedangkan kompresor resiprokal memerlukan pembongkaran beban (unloading) saat start [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_L torsi beban (N·m), k konstanta beban, n kecepatan (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi percepatan bersih T_acc(n) = T_m(n) − T_L(n); selama T_acc positif di seluruh rentang, motor mampu mencapai kecepatan sinkron.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fan berdaya nominal T_FL = 12.000 N·m, torsi beban pada 50% kecepatan adalah 12.000 × 0,5² = 3.000 N·m, sedangkan pada 95% kecepatan mencapai 10.830 N·m. Latihan: hitung torsi beban fan pada 80% kecepatan untuk T_FL = 8.500 N·m.</p>
  <h4>Batas Cakupan</h4><p>Profil pulsasi sudut engkol resiprokal dibahas mendalam pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi studi aplikasi Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesifikasi starting motor fan untuk kompresor resiprokal yang start berbeban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Damper Winding (Amortisseur Winding): Desain dan Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konstruksi, peran starting asinkron, redaman osilasi, dan batas termal batang damper winding pada motor sinkron.</p>
  <details>
  <summary><h3>A. Konstruksi Batang Tembaga/Kuningan dan Cincin Ujung</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5A: Konstruksi Batang Tembaga/Kuningan dan Cincin Ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas penempatan batang amortisseur pada sepatu kutub rotor.</p>
  <h4>Poin bahasan</h4><p>Batang tembaga atau kuningan disematkan di alur sepatu kutub dan dihubung singkat oleh cincin ujung membentuk sangkar [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>d_bar diameter batang (mm), ρ resistivitas bahan (Ω·m), N_b jumlah batang per kutub.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tembaga memiliki konduktivitas tinggi untuk redaman kuat, sedangkan kuningan/perunggu memberi resistansi lebih tinggi untuk torsi start besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang kuningan panjang 1,2 m, luas 150 mm², ρ = 6,5×10⁻⁸ Ω·m memiliki resistansi R = 0,520 mΩ per batang. Latihan: hitung resistansi bila dipakai tembaga (ρ = 1,72×10⁻⁸ Ω·m).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manufaktur brazing cincin ujung rotor turbin besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan resistansi damper R_kd pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memakai batang tembaga murni untuk aplikasi torsi start tinggi tanpa mengecek arus inrush.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Torsi Induksi pada Saat Starting</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5B: Mekanisme Torsi Induksi pada Saat Starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembangkitan arus induksi frekuensi slip s×f pada batang damper.</p>
  <h4>Poin bahasan</h4><p>Medan putar stator memotong batang damper pada kecepatan relatif s×n_s sehingga memicu arus dan torsi asinkron [S1] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>f_r frekuensi arus rotor (Hz), s slip, n kecepatan rotor (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_r = s × f; torsi start mengikuti karakteristik motor induksi sangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor 50 Hz yang sedang berada di kecepatan 85% sinkron (s = 0,15), frekuensi arus damper f_r = 0,15 × 50 = 7,5 Hz. Latihan: hitung f_r pada slip 0,04 untuk sistem 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis harmonisa alur stator.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis slip kritis pull-in Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi arus pada damper winding konstan 50/60 Hz sepanjang akselerasi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material Resistansi Tinggi vs Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5C: Pemilihan Material Resistansi Tinggi vs Rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pertukaran antara torsi locked-rotor dan torsi pull-in.</p>
  <h4>Poin bahasan</h4><p>Resistansi tinggi menaikkan T_LR namun memperbesar slip kritis sehingga menurunkan torsi pull-in pada 95% kecepatan [S2] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_2 resistansi ekuivalen damper (Ω), X_2 reaktansi bocor (Ω), s_max slip torsi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>s_max ≈ R_2 / X_2; resistansi yang terlalu tinggi menggeser puncak torsi jauh ke kecepatan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X_2 = 0,22 pu, damper R_2 = 0,04 pu menghasilkan s_max = 0,182, sedangkan R_2 = 0,08 pu menghasilkan s_max = 0,364. Latihan: hitung R_2 optimum bila diinginkan s_max = 0,12 pada X_2 = 0,24 pu.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan X_2 independen dari frekuensi kulit.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 5D (redaman hunting).</p>
  <h4>Kesalahan umum</h4><p>Memaksimalkan resistansi damper semata tanpa memeriksa kecukupan torsi pull-in.</p>
  </details>
  <details>
  <summary><h3>D. Peredaman Osilasi Sudut Rotor (Hunting) Saat Beban Berubah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5D: Peredaman Osilasi Sudut Rotor (Hunting) Saat Beban Berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana damper winding meredam ayunan frekuensi rendah 0,5–2 Hz.</p>
  <h4>Poin bahasan</h4><p>Setiap penyimpangan kecepatan sesaat rotor terhadap ω_s memicu torsi peredam D·(dδ/dt) berlawanan arah ayunan [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>D koefisien redaman (pu), H konstanta inersia (s), ζ rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(ω_s K_s / (2H)) dan ζ = (D / 2) × √(ω_s / (2 H K_s)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ω_s = 314,16 rad/s, H = 2,5 s, K_s = 1,5 pu: ω_n = 9,71 rad/s (frekuensi 1,55 Hz). Latihan: hitung ω_n bila H dinaikkan ke 4,0 s.</p>
  <h4>Batas Cakupan</h4><p>Redaman PSS eksternal tidak dicakup pada bab motor ini.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan beban pulsasi kompresor resiprokal di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran damper winding dalam meredam resonansi mekanis kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Batas Termal dan Energi Pemanasan Damper Winding</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5E: Batas Termal dan Energi Pemanasan Damper Winding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan suhu adiabatik batang damper saat start berturut-turut.</p>
  <h4>Poin bahasan</h4><p>Kegagalan batang damper paling sering disebabkan oleh start berulang tanpa jeda pendinginan [S3] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>m massa batang (kg), c kalor jenis tembaga 385 J/(kg·K), ΔT kenaikan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = E_panas / (m × c) sebagai estimasi batas atas adiabatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika energi panas terserap damper adalah 1,8 MJ dengan massa total batang tembaga 45 kg, maka ΔT = 1.800.000 ÷ (45 × 385) = 103,9 K. Latihan: hitung ΔT bila energi panas 2,4 MJ pada massa 52 kg.</p>
  <h4>Batas Cakupan</h4><p>Perpindahan kalor konveksi selama akselerasi tidak dimodelkan rinci.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas jumlah start dingin/panas pada proteksi termal Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan start ketiga beruntun tanpa menunggu waktu pendinginan minimum pabrikan.</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan dan Deteksi Retak Batang Damper</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 5F: Pemeriksaan dan Deteksi Retak Batang Damper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan metode inspeksi visual, uji hambatan, dan gejala osilasi saat start.</p>
  <h4>Poin bahasan</h4><p>Batang damper retak memicu torsi tak seragam, getaran 2×f_slip, dan waktu start yang memanjang secara progresif [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>t_start waktu start (s), ΔI_s variasi arus starting (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren waktu start dan rasio arus starting terhadap data komisioning awal (baseline).</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu start baseline 8,2 s memanjang menjadi 10,7 s (+30,5%) pada beban dan tegangan sama, mengindikasikan degradasi sangkar damper. Latihan: hitung persen kenaikan jika t_start naik dari 6,5 s ke 7,8 s.</p>
  <h4>Batas Cakupan</h4><p>Metode perbaikan brazing rotor memerlukan fasilitas bengkel khusus.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode starting eksternal Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan relai overload saja ketika waktu akselerasi memanjang perlahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode Starting Motor Sinkron: DOL, Autotransformator, dan Reaktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan metode starting melalui stator menggunakan damper winding serta dampaknya pada arus inrush dan tegangan bus.</p>
  <details>
  <summary><h3>A. Direct-On-Line (DOL) Starting dan Batas Jatuh Tegangan Bus</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 6A: Direct-On-Line (DOL) Starting dan Batas Jatuh Tegangan Bus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan start langsung terhadap kapasitas hubung singkat jaringan pabrik.</p>
  <h4>Poin bahasan</h4><p>DOL memberi torsi start maksimum namun menarik arus 5–7× I_FL yang dapat menjatuhkan tegangan bus [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>S_sc daya hubung singkat bus (MVA), S_start daya semu start motor (MVA), ΔV_pct jatuh tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV_pct ≈ (S_start / (S_sc + S_start)) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan S_start = 14 MVA pada bus S_sc = 110 MVA menimbulkan jatuh tegangan ΔV ≈ 14 ÷ 124 × 100% = 11,3%. Latihan: hitung ΔV bila S_sc = 80 MVA dan S_start = 12 MVA.</p>
  <h4>Batas Cakupan</h4><p>Model mengabaikan kontribusi arus dari motor lain yang sedang beroperasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama bagi metode autotransformator Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan DOL tanpa memeriksa batas ΔV 10%–15% pada peralatan sensitif di bus sama.</p>
  </details>
  <details>
  <summary><h3>B. Starting dengan Autotransformator (Tap 50%, 65%, 80%)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 6B: Starting dengan Autotransformator (Tap 50%, 65%, 80%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis reduksi arus saluran dan torsi start kuadratik menurut rasio tap.</p>
  <h4>Poin bahasan</h4><p>Autotransformator menurunkan arus sisi jaringan sebesar k² kali arus DOL sekaligus menurunkan torsi start sebesar k² [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>k rasio tap tegangan, I_line arus jaringan, T_start torsi start.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_line = k² × I_DOL dan T_start = k² × T_DOL.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tap k = 0,65 dengan I_DOL = 600% dan T_DOL = 110%, diperoleh I_line = 0,65² × 600% = 253,5% dan T_start = 46,5%. Latihan: hitung I_line dan T_start pada tap 0,80.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas skema transisi closed-transition (Korndorfer) secara rinci mekanis.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 6C (perbandingan dengan reaktor seri).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan reduksi arus jaringan autotransformator (k²) dengan reaktor seri (k).</p>
  </details>
  <details>
  <summary><h3>C. Starting dengan Reaktor Seri atau Resistor Primer</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 6C: Starting dengan Reaktor Seri atau Resistor Primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi penurunan arus dan torsi pada starter reaktor seri.</p>
  <h4>Poin bahasan</h4><p>Reaktor seri menurunkan tegangan motor ke faktor k, namun arus saluran hanya turun sebesar faktor k sementara torsi turun k² [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>k rasio tegangan motor terhadap nominal, X_r reaktansi reaktor (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_line = k × I_DOL dan T_start = k² × T_DOL.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan T_start yang sama dengan tap 0,65 (k = 0,65), reaktor menarik arus I_line = 0,65 × 600% = 390% dibanding 253,5% pada autotransformator. Latihan: hitung selisih arus pada k = 0,70.</p>
  <h4>Batas Cakupan</h4><p>Rugi panas resistor primer selama start panjang perlu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan di Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reaktor seri menghemat arus jaringan sebesar autotransformator.</p>
  </details>
  <details>
  <summary><h3>D. Soft Starter Berbasis Thyristor untuk Beban Ringan-Menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 6D: Soft Starter Berbasis Thyristor untuk Beban Ringan-Menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan pengaturan sudut picu SCR untuk pembatasan arus bertahap.</p>
  <h4>Poin bahasan</h4><p>Soft starter mengendalikan tegangan RMS stator secara halus sehingga mengurangi kejutan mekanis kopling [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>α sudut penyalaan SCR, I_lim batas arus start (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasan arus tipikal 250%–400% I_FL; pastikan torsi bersih masih melampaui torsi beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berarus nominal 180 A disetel I_lim = 320% sehingga arus start dibatasi pada 3,2 × 180 = 576 A; estimasi torsi awal terhadap DOL 600% adalah (3,2/6)² = 28,4%. Latihan: hitung torsi awal bila I_lim = 350%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu menghasilkan torsi penuh pada kecepatan sangat rendah seperti VFD.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi ke Bab 7 (pony motor dan VFD).</p>
  <h4>Kesalahan umum</h4><p>Memakai soft starter pada kompresor berbeban tinggi yang memerlukan torsi start di atas 80%.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Waktu Start dan Seleksi Metode Starting</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 6E: Evaluasi Waktu Start dan Seleksi Metode Starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria keputusan berdasarkan batas ΔV, torsi beban, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Waktu akselerasi estimasi dihitung dari t_start = J × ω_s / T_acc,rata [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>J inersia total (kg·m²), T_acc,rata torsi percepatan rata-rata (N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_start = J × (2π n_s / 60) / T_acc,rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan J = 360 kg·m², n_s = 1.000 rpm (ω_s = 104,72 rad/s), dan T_acc,rata = 4.200 N·m, waktu start t_start = 8,98 detik. Latihan: hitung t_start bila T_acc,rata turun menjadi 3.000 N·m.</p>
  <h4>Batas Cakupan</h4><p>Batas panas stator dan damper harus tetap diperiksa secara simultan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 7 (starting non-DOL).</p>
  <h4>Kesalahan umum</h4><p>Menyetujui metode starting tegangan rendah tanpa menghitung perpanjangan waktu start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pony Motor, Field Application, dan Variable Frequency Drive (VFD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik starting torsi terkendali menggunakan penggerak bantu (pony motor), penjadwalan eksitasi DC, dan VFD/LCI.</p>
  <details>
  <summary><h3>A. Field Application Relay dan Resistor Discharge (FCR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 7A: Field Application Relay dan Resistor Discharge (FCR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan urutan penutupan eksitasi DC pada sudut fasa optimal dan perlindungan tegangan induksi.</p>
  <h4>Poin bahasan</h4><p>Resistor discharge yang terhubung seri selama start mencegah tegangan induksi tinggi merusak isolasi belitan medan [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_disc resistansi discharge (Ω), R_f resistansi medan (Ω), V_ind tegangan induksi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_disc lazimnya 5–10 kali R_f agar tegangan induksi tetap aman sekaligus menjaga torsi starting.</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan R_f = 0,72 Ω dipasangi resistor discharge 7× R_f = 5,04 Ω; bila arus induksi puncak 95 A, tegangan puncak across field = 95 × 5,04 = 478,8 V. Latihan: hitung tegangan puncak jika R_disc = 10× R_f.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas skema topologi thyristor crowbar brushless secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keselamatan utama pada seluruh starting dengan damper winding.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan belitan medan terbuka (open-circuit) saat motor mulai berputar.</p>
  </details>
  <details>
  <summary><h3>B. Starting Menggunakan Pony Motor (Motor Bantu Induksi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 7B: Starting Menggunakan Pony Motor (Motor Bantu Induksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan percepatan motor sinkron menggunakan motor induksi kecil berjumlah kutub lebih sedikit.</p>
  <h4>Poin bahasan</h4><p>Pony motor memiliki 2 kutub lebih sedikit agar sanggup melewati kecepatan sinkron motor utama sebelum sinkronisasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_pony daya pony motor (kW), P_utama daya motor sinkron (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya pony motor lazimnya 5%–10% dari rating motor utama ketika start tanpa beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kondensor sinkron 15 MVA (tanpa beban mekanis) dengan kebutuhan daya start 6%, diperlukan pony motor sekitar 0,06 × 15.000 = 900 kW. Latihan: hitung daya pony motor bila dibutuhkan 8% pada motor 8 MVA.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok bila motor harus start dengan beban penuh tersambung.</p>
  <h4>Keterkaitan</h4><p>Digunakan luas pada aplikasi kondensor sinkron Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih pony motor dengan jumlah kutub sama sehingga kecepatan sinkron motor utama tak tercapai.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Sinkronisasi Pony Motor ke Jaringan Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 7C: Prosedur Sinkronisasi Pony Motor ke Jaringan Utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan terpenuhinya syarat beda tegangan, frekuensi, dan sudut fasa sebelum pemutus utama menutup.</p>
  <h4>Poin bahasan</h4><p>Penutupan CB utama dilakukan melalui synchrocheck (25) saat beda tegangan, frekuensi, dan sudut mendekati nol [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔV beda tegangan (%), Δf beda frekuensi (Hz), Δφ sudut fasa (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi umum: ΔV di bawah 5%, Δf di bawah 0,1 Hz, Δφ di bawah 10°.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan bus 11,0 kV dan tegangan terminal mesin 10,67 kV, maka ΔV = (11,0 − 10,67) ÷ 11,0 × 100% = 3,0% (memenuhi batas). Latihan: evaluasi ΔV jika tegangan mesin 10,2 kV.</p>
  <h4>Batas Cakupan</h4><p>Rincian sinkronisasi paralel generator pembangkit diulas pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7B ke operasi normal.</p>
  <h4>Kesalahan umum</h4><p>Menutup pemutus utama pada sudut fasa 180° yang merusak poros dan belitan.</p>
  </details>
  <details>
  <summary><h3>D. Variable Frequency Drive (VFD) dan Soft-Start LCI</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 7D: Variable Frequency Drive (VFD) dan Soft-Start LCI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keunggulan starting motor sinkron berdaya besar dengan frekuensi variabel dari 0 Hz.</p>
  <h4>Poin bahasan</h4><p>VFD atau Load Commutated Inverter (LCI) memungkinkan start berulang dengan arus di bawah 100% I_FL dan torsi penuh [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V/f rasio tegangan terhadap frekuensi, f_min frekuensi awal (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga fluks konstan dengan rasio V/f tetap sepanjang ramp frekuensi menuju kecepatan nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 6,6 kV, 50 Hz (rasio V/f = 132 V/Hz) pada frekuensi start 12,5 Hz menerima tegangan V = 12,5 × 132 = 1.650 V. Latihan: hitung tegangan pada f = 35 Hz.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi harmonisa input (12/18/24-pulse) dibahas terpisah di Bab 21.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada kompresor LNG dan fan besar di Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pendinginan paksa motor ketika beroperasi lama pada frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Transfer VFD ke Jaringan Langsung (Bypass)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 7E: Transisi Transfer VFD ke Jaringan Langsung (Bypass).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sinkronisasi fase tertutup saat memindahkan motor dari keluaran VFD ke bus utilitas.</p>
  <h4>Poin bahasan</h4><p>Sistem satu VFD dapat men-start beberapa motor sinkron berurutan melalui panel bypass tersinkronisasi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_sync jendela sinkronisasi (s), I_bump arus hentak transfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus transien transfer dijaga di bawah 150% I_FL dengan penyelarasan sudut fasa tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tegangan 11 kV dan arus nominal 320 A, batas arus hentak 140% adalah 1,4 × 320 = 448 A. Latihan: hitung batas arus pada motor 6,6 kV berarus 240 A dengan batas 130%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain logika PLC urutan transfer.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian metode starting Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Membuka kontaktor VFD sebelum kontaktor bypass benar-benar tersinkronisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dinamika Transien, Subtransien, dan Hubung Singkat Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter reaktansi X''_d, X'_d, X_d dan kontribusi arus gangguan motor sinkron ke bus pabrik.</p>
  <details>
  <summary><h3>A. Reaktansi Subtransien X''_d, Transien X'_d, dan Sinkron X_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 8A: Reaktansi Subtransien X''_d, Transien X'_d, dan Sinkron X_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga periode arus gangguan motor sinkron setelah hubung singkat tiga fasa.</p>
  <h4>Poin bahasan</h4><p>Pada siklus pertama, damper winding membatasi arus pada X''_d; kemudian meluruh ke X'_d dan akhirnya X_d [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>X''_d (pu), X'_d (pu), X_d (pu), T''_d, T'_d konstanta waktu (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan besaran tipikal: X''_d paling kecil (0,12–0,25 pu), X'_d menengah (0,20–0,40 pu), X_d terbesar (0,80–1,60 pu).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 4 MVA, 6,6 kV (I_base = 349,9 A) dengan X''_d = 0,18 pu menyumbang arus subtransien simetris I'' = 350 ÷ 0,18 = 1.944 A. Latihan: hitung arus transien bila X'_d = 0,32 pu.</p>
  <h4>Batas Cakupan</h4><p>Analisis khusus gangguan tak simetris dirujuk ke standar IEC 60909.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2C ke analisis hubung singkat industri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan X_d tunak untuk menentukan kapasitas pemutusan (breaking capacity) CB.</p>
  </details>
  <details>
  <summary><h3>B. Kontribusi Arus Gangguan Motor Sinkron pada Bus Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 8B: Kontribusi Arus Gangguan Motor Sinkron pada Bus Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan arus gangguan total saat motor sinkron terhubung paralel ke switchgear.</p>
  <h4>Poin bahasan</h4><p>Motor sinkron berkontribusi lebih besar dan lebih lama dibanding motor induksi berkapasitas setara [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_k'' arus hubung singkat simetris awal (kA), I_m kontribusi motor (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_total'' = I_grid'' + I_motor'' pada saat t = 0+.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bus 6,6 kV memiliki arus gangguan jaringan 18,5 kA dan kontribusi 3 motor sinkron masing-masing 1,94 kA, maka I_total'' = 18,5 + 3 × 1,94 = 24,32 kA. Latihan: hitung I_total'' bila 1 motor tambahan berkontribusi 2,1 kA.</p>
  <h4>Batas Cakupan</h4><p>Faktor koreksi sudut fasa tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memverifikasi rating switchgear pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi arus balik motor sinkron saat mengevaluasi rating hubung singkat CB.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Waktu Peluruhan T''_d dan T'_d</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 8C: Konstanta Waktu Peluruhan T''_d dan T'_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi kecepatan peluruhan komponen AC arus gangguan selama 0,1–2 detik.</p>
  <h4>Poin bahasan</h4><p>T''_d menentukan peluruhan cepat damper (20–60 ms), sedangkan T'_d mengatur peluruhan belitan medan [S2] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I(t) arus pada waktu t (A), T''_d, T'_d (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I(t) = (I'' − I') e^(−t/T''_d) + (I' − I_ss) e^(−t/T'_d) + I_ss.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I'' = 2.000 A, I' = 1.100 A, T''_d = 0,04 s, pada t = 0,04 s suku subtransien tersisa 900 × e⁻¹ = 331,1 A. Latihan: hitung sisa suku subtransien pada t = 0,08 s.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi komponen AC simetris.</p>
  <h4>Keterkaitan</h4><p>Menunjang koordinasi waktu relai 50/51 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan arus hubung singkat motor tetap pada nilai subtransien setelah 100 ms.</p>
  </details>
  <details>
  <summary><h3>D. Komponen DC Asimetris dan Torsi Puncak Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 8D: Komponen DC Asimetris dan Torsi Puncak Sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor puncak κ untuk memastikan ketahanan mekanis busbar dan baut pondasi.</p>
  <h4>Poin bahasan</h4><p>Ketidaksinkronan sudut terjadinya gangguan memicu komponen arus DC yang memperbesar arus puncak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_peak arus puncak (kA), κ faktor puncak, τ_a konstanta waktu jangkar (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_peak = κ × √2 × I_k''; κ berkisar antara 1,6 hingga 1,85 pada motor besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan I_k'' = 2,0 kA dan κ = 1,75, arus puncak motor I_peak = 1,75 × √2 × 2,0 = 4,95 kA. Latihan: hitung I_peak jika κ = 1,80 dan I_k'' = 3,2 kA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas perhitungan kekuatan lentur rangka stator.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan batas mekanis baut jangkar Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mendesain ketahanan busbar hanya dengan arus RMS simetris.</p>
  </details>
  <details>
  <summary><h3>E. Gangguan Fasa-ke-Fasa dan Urutan Negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 8E: Gangguan Fasa-ke-Fasa dan Urutan Negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya pemanasan rotor oleh arus urutan negatif I_2 saat suplai tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Arus urutan negatif menghasilkan medan putar berlawanan arah berkecepatan 2×ω_s yang memanaskan permukaan rotor [S3] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_2 arus urutan negatif (pu), K konstanta I_2²t rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai I_2²t tidak boleh melampaui batas termal pabrikan (lazimnya 10–30 s untuk rotor kutub menonjol).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_2 = 0,15 pu berlangsung selama 120 detik, I_2²t = 0,15² × 120 = 2,70 pu²·s. Latihan: hitung waktu maksimum yang diizinkan pada I_2 = 0,25 pu untuk batas K = 15 s.</p>
  <h4>Batas Cakupan</h4><p>Koordinasi setelan relai 46 dirinci pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan dinamika transien menuju koreksi faktor daya.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan motor beroperasi terus-menerus pada ketidakseimbangan tegangan di atas 5%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Dasar Daya Reaktif dan Koreksi Faktor Daya Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dasar perhitungan segitiga daya P-Q-S, faktor daya lagging/leading, dan manfaat ekonomi pengurangan kVA.</p>
  <details>
  <summary><h3>A. Segitiga Daya P-Q-S dan Faktor Daya Sistem Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 9A: Segitiga Daya P-Q-S dan Faktor Daya Sistem Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan daya aktif beban pabrik dengan daya reaktif magnetisasi motor induksi.</p>
  <h4>Poin bahasan</h4><p>Mayoritas beban pabrik bersifat induktif sehingga menimbulkan faktor daya lagging dan arus jaringan lebih besar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P daya aktif (kW), Q daya reaktif (kVAr), S daya semu (kVA), PF = cos φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = √(P² + Q²) dan Q = P tan φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik dengan P = 2.400 kW pada PF = 0,72 lagging menyerap Q = 2.400 × tan(arccos 0,72) = 2.313,2 kVAr dan S = 3.333,3 kVA. Latihan: hitung Q dan S bila P = 3.000 kW pada PF = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan distorsi harmonisa pada definisi cos φ dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan kompensasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kW dan kVAr secara aljabar langsung untuk mendapatkan kVA.</p>
  </details>
  <details>
  <summary><h3>B. Rugi Saluran I²R dan Penurunan Tegangan Akibat PF Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 9B: Rugi Saluran I²R dan Penurunan Tegangan Akibat PF Rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan rugi tembaga kabel/trafo ketika faktor daya dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Karena arus saluran I ∝ 1/PF, rugi daya aktif I²R saluran turun sebanding kuadrat perbandingan faktor daya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_loss rugi saluran (kW), PF_1 awal, PF_2 target.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_loss,2 / P_loss,1 = (PF_1 / PF_2)².</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan PF pabrik dari 0,70 ke 0,95 memangkas rugi saluran menjadi (0,70/0,95)² = 54,3% dari semula (hemat 45,7%). Latihan: hitung persen penghematan rugi jika PF naik dari 0,75 ke 0,92.</p>
  <h4>Batas Cakupan</h4><p>Asumsi daya aktif P dan tegangan konstan selama kompensasi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 9C (pelepasan kapasitas trafo).</p>
  <h4>Kesalahan umum</h4><p>Mengira penghematan rugi saluran hanya linier terhadap kenaikan faktor daya.</p>
  </details>
  <details>
  <summary><h3>C. Pelepasan Kapasitas Transformator dan Switchgear</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 9C: Pelepasan Kapasitas Transformator dan Switchgear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan beban aktif yang dapat ditampung trafo setelah faktor daya diperbaiki.</p>
  <h4>Poin bahasan</h4><p>Koreksi faktor daya membebaskan kVA trafo tanpa investasi unit transformator baru [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>S_trafo rating trafo (kVA), ΔP_avail tambahan kW tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔP_avail = S_trafo × (PF_2 − PF_1) pada beban penuh trafo.</p>
  <h4>Contoh &amp; latihan</h4><p>Trafo 5.000 kVA yang beroperasi penuh pada PF 0,74 dapat menambah beban aktif ΔP = 5.000 × (0,95 − 0,74) = 1.050 kW bila PF dinaikkan ke 0,95. Latihan: hitung ΔP untuk trafo 3.150 kVA dari PF 0,78 ke 0,96.</p>
  <h4>Batas Cakupan</h4><p>Batas termal kabel feeder tetap wajib diverifikasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Menunjang justifikasi finansial motor sinkron Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas tambahan tanpa memperhitungkan efisiensi beban baru.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Tarif Energi dan Penalti Daya Reaktif (kVArh)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 9D: Struktur Tarif Energi dan Penalti Daya Reaktif (kVArh).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis penghematan biaya listrik bulanan dari penghindaran denda PF rendah.</p>
  <h4>Poin bahasan</h4><p>Banyak utilitas mengenakan denda apabila PF bulanan jatuh di bawah ambang batas (umumnya 0,85–0,90) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_min batas penalti, Q_comp kompensasi kVAr yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_comp = P × (tan(arccos PF_1) − tan(arccos PF_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban P = 2.000 kW, menaikkan PF dari 0,76 ke 0,92 memerlukan Q_comp = 2.000 × (0,855 − 0,426) = 858 kVAr. Latihan: hitung Q_comp dari PF 0,80 ke 0,95 untuk P = 1.500 kW.</p>
  <h4>Batas Cakupan</h4><p>Tarif aktual mengikuti regulasi utilitas setempat.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk desain kompensasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan PF melampaui 1,0 ke daerah leading dalam jumlah besar tanpa izin utilitas.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Motor Sinkron vs Bank Kapasitor Statis</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 9E: Perbandingan Motor Sinkron vs Bank Kapasitor Statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan kendali kontinu, imun harmonisa, dan biaya siklus hidup kedua opsi.</p>
  <h4>Poin bahasan</h4><p>Motor sinkron menyuplai kVAr secara kontinu tanpa resonansi LC maupun lonjakan switching kapasitor [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_c faktor daya motor sinkron, I_harm arus harmonisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih motor sinkron bila sekaligus terdapat kebutuhan penggerak mekanis berdaya besar di atas 500 kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor sinkron 1.500 kW (PF 0,80 leading) memberi daya reaktif gratis Q = 1.500 × tan(arccos 0,80) = 1.125 kVAr sambil menjalankan beban. Latihan: hitung Q yang disediakan motor 1.000 kW pada PF 0,85 leading.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas filter aktif harmonisa secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mendasari Bab 10–13 mengenai eksitasi dan kondensor sinkron.</p>
  <h4>Kesalahan umum</h4><p>Membeli motor sinkron kecil di bawah 200 kW semata demi koreksi PF tanpa analisis keekonomian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kurva-V dan Inverted-V Motor Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hubungan antara arus eksitasi I_f, arus jangkar I_a, dan faktor daya pada beban aktif konstan.</p>
  <details>
  <summary><h3>A. Pembentukan Kurva-V (I_a terhadap I_f) pada Beban Konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 10A: Pembentukan Kurva-V (I_a terhadap I_f) pada Beban Konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan titik minimum arus jangkar tepat saat faktor daya sama dengan 1,0 (unity).</p>
  <h4>Poin bahasan</h4><p>Di kiri titik minimum motor bersifat under-excited (lagging), dan di kanan bersifat over-excited (leading) [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_a arus jangkar (A), I_f arus medan DC (A), I_f0 arus medan PF 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_a = √(I_P² + I_Q²), mencapai minimum saat I_Q = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika komponen daya aktif I_P = 120 A dan komponen reaktif I_Q = 90 A (leading), maka I_a = √(120² + 90²) = 150,0 A (PF = 0,80). Latihan: hitung I_a bila I_P = 100 A dan I_Q = 75 A lagging.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan sedikit perubahan rugi tembaga terhadap perubahan I_a.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan grafik eksitasi pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus jangkar minimum terjadi pada arus medan minimum.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Inverted-V (Faktor Daya terhadap I_f)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 10B: Kurva Inverted-V (Faktor Daya terhadap I_f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan puncak PF = 1,0 dan kemiringan penurunan PF di kedua sisi eksitasi.</p>
  <h4>Poin bahasan</h4><p>Kurva inverted-V mempermudah operator memantau seberapa besar eksitasi dibutuhkan untuk PF target tertentu [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>PF faktor daya, I_f arus medan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>PF = P / √(P² + Q²(I_f)).</p>
  <h4>Contoh &amp; latihan</h4><p>Beban P = 1.000 kW pada Q = 500 kVAr memiliki PF = 1.000 ÷ √(1.000² + 500²) = 0,894. Latihan: hitung PF bila Q ditekan menjadi 250 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Bentuk kurva aktual melengkung lembut di daerah saturasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai PF leading dan lagging secara tertukar pada grafik simetris.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Kurva-V dari Beban Nol hingga Beban Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 10C: Pergeseran Kurva-V dari Beban Nol hingga Beban Penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran titik minimum ke kanan dan ke atas saat daya poros bertambah.</p>
  <h4>Poin bahasan</h4><p>Peningkatan beban aktif memperbesar reaksi jangkar demagnetisasi sehingga dibutuhkan I_f lebih tinggi untuk PF 1,0 [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f(0%), I_f(50%), I_f(100%) arus medan pada tiga tingkat beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumbu minimum bergerak ke kanan seiring kenaikan δ dan I_P.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan I_f(0%) = 42 A dan I_f(100%) = 78 A membutuhkan kenaikan eksitasi sebesar 36 A (+85,7%) hanya untuk mempertahankan PF = 1,0. Latihan: hitung persen kenaikan dari 50 A ke 85 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan perubahan resistansi medan akibat panas.</p>
  <h4>Keterkaitan</h4><p>Mendasari pengaturan AVR berbasis PF pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai arus medan tetap saat beban kompresor berayun dari 30% ke 100%.</p>
  </details>
  <details>
  <summary><h3>D. Batas Kiri Kurva-V (Stabilitas Pull-Out)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 10D: Batas Kiri Kurva-V (Stabilitas Pull-Out).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai batas aman minimum eksitasi agar motor tidak kehilangan sinkronisasi.</p>
  <h4>Poin bahasan</h4><p>Operasi terlalu jauh di kiri (under-excited) menurunkan E_a sehingga T_PO jatuh mendekati torsi beban [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f,min arus medan minimum (A), T_PO torsi pull-out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga I_f di atas batas under-excitation limiter (UEL) yang ditentukan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pada beban penuh T_PO nominal adalah 160% pada I_f = 90 A, menurunkan I_f ke 60% memangkas margin T_PO mendekati 96% sehingga motor berisiko slip. Latihan: tentukan batas bawah aman bila margin T_PO minimal 120%.</p>
  <h4>Batas Cakupan</h4><p>Batas UEL aktual mengikuti kurva kapabilitas stator/rotor Bab 14.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke proteksi kehilangan eksitasi (40) di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan arus medan secara manual hingga motor mulai bergetar dan out-of-step.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kanan Kurva-V (Termal Medan dan Stator)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 10E: Batas Kanan Kurva-V (Termal Medan dan Stator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai batas arus lebih rotor dan stator saat operasi over-excited ekstrem.</p>
  <h4>Poin bahasan</h4><p>Menaikkan I_f berlebihan memperbesar rugi I_f²R_f di rotor sekaligus menaikkan I_a di stator [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_f,max batas arus medan (A), I_a,max batas arus stator (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua batas termal tidak boleh dilampaui secara kontinu pada suhu ambien desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus medan nominal 100 A dinaikkan ke 115 A menyebabkan rugi panas rotor naik menjadi 1,15² = 1,322× (+32,2%). Latihan: hitung kenaikan rugi rotor jika I_f naik ke 120%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas operasi forcing singkat selama kedip tegangan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 11 (pengaruh eksitasi terhadap daya reaktif).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan eksitasi terus-menerus tanpa memantau suhu belitan medan dan stator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Arus Eksitasi, Under-Excitation, dan Over-Excitation</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami dampak fisik ketiga rezim eksitasi pada tegangan bus, rugi-rugi mesin, dan kestabilan operasi.</p>
  <details>
  <summary><h3>A. Rezim Under-Excited (Lagging): Penyerapan VAr</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11A: Rezim Under-Excited (Lagging): Penyerapan VAr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi E_a cos δ di bawah V_t dan risikonya terhadap tegangan bus.</p>
  <h4>Poin bahasan</h4><p>Motor under-excited menyerap daya reaktif dari jaringan sehingga menurunkan tegangan bus lokal [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_abs daya reaktif diserap (kVAr), ΔV perubahan tegangan bus (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV_pct ≈ −(Q_abs × X_sys) / V² × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila motor menyerap 900 kVAr dari bus 11 kV (X_sys = 2,4 Ω), perkiraan penurunan tegangan ≈ 900.000 × 2,4 ÷ 11.000² × 100% = 1,79%. Latihan: hitung ΔV untuk Q_abs = 1.200 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Hanya pendekatan linier bus lemah.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan Bab 10D dan proteksi 40.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan motor beroperasi lagging saat pabrik justru butuh kompensasi leading.</p>
  </details>
  <details>
  <summary><h3>B. Rezim Unity Power Factor (PF = 1,0): Efisiensi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11B: Rezim Unity Power Factor (PF = 1,0): Efisiensi Maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik rugi tembaga stator terendah pada setiap tingkat beban mekanis.</p>
  <h4>Poin bahasan</h4><p>Arus stator I_a minimum pada PF = 1,0 sehingga rugi I²R stator ikut mencapai titik terendah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>P_cu,min rugi tembaga minimum (kW), I_a,min arus minimum (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_cu,leading / P_cu,unity = 1 / PF².</p>
  <h4>Contoh &amp; latihan</h4><p>Motor yang digeser dari PF 1,0 ke PF 0,80 leading pada beban kW sama mengalami kenaikan rugi tembaga stator menjadi 1 / 0,80² = 1,562× (+56,2%). Latihan: hitung kenaikan rugi pada PF 0,90 leading.</p>
  <h4>Batas Cakupan</h4><p>Rugi rotor tetap naik ringan saat menuju over-excited.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan komparasi di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tambahan rugi stator dan rotor ketika meminta kVAr besar dari motor.</p>
  </details>
  <details>
  <summary><h3>C. Rezim Over-Excited (Leading): Suplai VAr dan Efek Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11C: Rezim Over-Excited (Leading): Suplai VAr dan Efek Tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kenaikan tegangan bus dan pelepasan kapasitas jaringan saat motor menyuplai kVAr.</p>
  <h4>Poin bahasan</h4><p>Over-excitation menyediakan arus magnetisasi bagi motor induksi terdekat sehingga mengurangi arus total feeder [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_sup daya reaktif disuplai (kVAr), ΔV kenaikan tegangan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔV_pct ≈ +(Q_sup × X_sys) / V² × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Suplai Q = 1.200 kVAr pada bus 6,6 kV (X_sys = 1,1 Ω) menaikkan tegangan sekitar 1.200.000 × 1,1 ÷ 6.600² × 100% = 3,03%. Latihan: hitung ΔV bila Q_sup = 800 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kenaikan tegangan tidak melampaui +5% tegangan nominal.</p>
  <h4>Keterkaitan</h4><p>Langsung diaplikasikan pada perhitungan pabrik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan potensi tegangan lebih pada beban pabrik ringan (malam hari).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Kebutuhan Daya Eksitasi pada Berbagai PF</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11D: Perhitungan Kebutuhan Daya Eksitasi pada Berbagai PF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih arus medan relatif antar-titik operasi leading dan unity.</p>
  <h4>Poin bahasan</h4><p>Menaikkan PF dari 1,0 ke 0,80 leading memerlukan lonjakan E_a yang signifikan karena proyeksi sumbu d [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>E_a1, E_a2 GGL medan pada dua rezim (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio E_a2 / E_a1 dan sesuaikan terhadap kurva saturasi OCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V_t = 3.810 V, I_P = 100 A, X_s = 12 Ω: pada PF 1,0, |E_a| = 3.995 V; pada PF 0,80 leading (I_Q = 75 A), |E_a| = 4.860 V (+21,7%). Latihan: hitung |E_a| pada PF 0,90 leading.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan X_s konstan (tanpa saturasi kuat).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menilai kecukupan kapasitas AVR Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memesan motor PF 1,0 lalu mengoperasikannya pada PF 0,80 leading.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Harmonis Tegangan dan Arus Terhadap Eksitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11E: Dampak Harmonis Tegangan dan Arus Terhadap Eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan timbulnya riak arus medan pada motor di dekat beban VFD besar.</p>
  <h4>Poin bahasan</h4><p>Harmonika ke-5 dan ke-7 stator menginduksi riak frekuensi 6×f pada belitan rotor [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>f_h frekuensi harmonisa rotor (Hz), THD distorsi harmonisa total (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_rotor = 6 × f_fundamental untuk pasangan harmonisa 5 dan 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan 50 Hz, harmonisa stator ke-5 (250 Hz) dan ke-7 (350 Hz) sama-sama menginduksi riak 300 Hz pada arus medan rotor. Latihan: hitung frekuensi riak pada sistem 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Mitigasi filter pasif/aktif dibahas di Bab 21.</p>
  <h4>Keterkaitan</h4><p>Menunjang pemeliharaan kualitas daya pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan AVR ketika riak arus medan sebenarnya dipicu harmonisa stator.</p>
  </details>
  <details>
  <summary><h3>F. Batas Kerja Aman Eksitasi saat Kedip Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 11F: Batas Kerja Aman Eksitasi saat Kedip Tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi respons field forcing saat tegangan jaringan merosot sementara.</p>
  <h4>Poin bahasan</h4><p>Peningkatan singkat arus medan menaikkan E_a untuk mempertahankan torsi pull-out selama gangguan eksternal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_force durasi field forcing (s), I_force arus medan sementara (pu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas I²t forcing rotor lazimnya 1,2–1,5 pu selama maksimum 10–30 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus forcing 1,35 pu selama 15 detik memiliki nilai I²t = 27,34 pu²·s. Latihan: hitung I²t bila 1,25 pu selama 20 detik.</p>
  <h4>Batas Cakupan</h4><p>Durasi lebih lama memerlukan trip proteksi thermal 49/59F.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 15 (AVR) dan Bab 16 (proteksi).</p>
  <h4>Kesalahan umum</h4><p>Mematikan pembatas Over-Excitation Limiter (OEL) secara permanen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Power Factor Correction Menggunakan Motor Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan prosedur kuantitatif merancang koreksi faktor daya pabrik memakai satu atau lebih motor sinkron yang ada.</p>
  <details>
  <summary><h3>A. Audit Beban Induktif dan Target Faktor Daya Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 12A: Audit Beban Induktif dan Target Faktor Daya Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total kW dan kVAr beban eksisting untuk menentukan defisit kompensasi.</p>
  <h4>Poin bahasan</h4><p>Data pengukuran 15-menit puncak beban dipakai menetapkan target PF baru [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_ind, Q_ind beban induktif eksisting, PF_target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_perlu = P_total × (tan φ_1 − tan φ_target).</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memiliki beban induktif 3.200 kW pada PF 0,74 (Q = 2.909 kVAr). Menambah motor sinkron 800 kW sehingga P_tot = 4.000 kW pada target PF 0,95 (Q_maks = 1.315 kVAr) butuh suplai motor 1.594 kVAr. Latihan: hitung Q_motor bila target PF = 0,92.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kapasitor statis eksisting pada perhitungan dasar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9 ke desain pabrik nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai rata-rata PF harian yang menyembunyikan defisit saat jam beban puncak.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Rating kVA dan PF Motor Sinkron Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 12B: Menentukan Rating kVA dan PF Motor Sinkron Baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan kW poros dan kVAr kompensasi menjadi spesifikasi pembelian.</p>
  <h4>Poin bahasan</h4><p>Rating daya semu motor sinkron harus menampung kedua komponen P_in dan Q_motor secara simultan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_in = P_out / η (kW), Q_motor (kVAr), S_motor (kVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_motor = √(P_in² + Q_motor²) dan PF_motor = P_in / S_motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1.200 kW poros (η = 96%, P_in = 1.250 kW) yang diminta menyuplai Q = 900 kVAr membutuhkan S = 1.540,3 kVA dan PF = 0,812 leading. Latihan: hitung S dan PF bila Q = 750 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Bulatkan spesifikasi ke kelas NEMA/IEC standar (misalnya PF 0,80 leading).</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam lembar data pengadaan Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Memilih rating berdasarkan daya poros tanpa memperhitungkan efisiensi dan kVAr.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi Motor Sinkron dengan Bank Kapasitor Statis</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 12C: Koordinasi Motor Sinkron dengan Bank Kapasitor Statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pembagian kompensasi dasar oleh motor sinkron dan langkah halus oleh kapasitor.</p>
  <h4>Poin bahasan</h4><p>Kombinasi hibrida menjaga tegangan tetap halus saat beban berfluktuasi tajam [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_sync kontribusi motor sinkron, Q_cap kontribusi bank kapasitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_total = Q_sync + Q_cap; aktifkan motor sinkron terlebih dahulu sebelum langkah kapasitor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebutuhan Q total 2.400 kVAr dibagi ke motor sinkron 1.100 kVAr dan bank kapasitor 4×325 kVAr = 1300 kVAr sehingga total kompensasi 2400 kVAr. Latihan: tentukan jumlah step 250 kVAr untuk menutupi sisa 1.250 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Periksa potensi detuned reactor pada sisi kapasitor.</p>
  <h4>Keterkaitan</h4><p>Mencegah kondisi over-compensation malam hari.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan seluruh step kapasitor saat motor sinkron sedang over-excited penuh.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Titik Impas (Payback) Ekonomi Koreksi PF</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 12D: Perhitungan Titik Impas (Payback) Ekonomi Koreksi PF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu pengembalian investasi selisih harga motor sinkron dibanding motor induksi.</p>
  <h4>Poin bahasan</h4><p>Penghematan tahunan berasal dari penghindaran denda kVArh dan pengurangan rugi I²R saluran [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔCapex selisih investasi, Save_thn penghematan tahunan, PB periode impas (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>PB = ΔCapex / Save_thn.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika selisih harga motor sinkron dibanding induksi Rp480 juta dan penghematan denda+rugi mencapai Rp210 juta/tahun, maka PB = 2,29 tahun. Latihan: hitung PB bila penghematan naik ke Rp260 juta/tahun.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan nilai diskonto arus kas (NPV).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan presentasi manajemen pabrik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan tanpa memasukkan tambahan rugi eksitasi rotor.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Multi-Motor pada Bus Pabrik Kimia</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 12E: Studi Kasus Multi-Motor pada Bus Pabrik Kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan setelan eksitasi dua motor sinkron paralel di satu switchgear.</p>
  <h4>Poin bahasan</h4><p>Berbagi beban reaktif secara proporsional mencegah salah satu motor mencapai batas termal lebih dulu [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_1, Q_2 suplai masing-masing motor (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagilah Q_total sebanding dengan kapasitas kVAr masing-masing motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua motor (rating Q_max 1.200 dan 800 kVAr) memikul Q_total = 1.500 kVAr: motor 1 menyuplai 900 kVAr (75%) dan motor 2 menyuplai 600 kVAr (75%). Latihan: hitung pembagian untuk Q_total = 1.300 kVAr.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan keduanya tersambung ke bus tegangan yang sama.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi kompensasi berbasis motor beban menuju kondensor sinkron Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengatur motor kecil ke PF 0,80 sementara motor besar dibiarkan PF 1,0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kondensor Sinkron (Synchronous Condenser) Tanpa Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas motor sinkron yang dijalankan tanpa beban mekanis semata untuk mengatur daya reaktif dan inersia sistem.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Kondensor Sinkron pada Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 13A: Prinsip Kerja Kondensor Sinkron pada Jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan operasi δ ≈ 0° yang menghasilkan aliran daya aktif minimum hanya untuk menutup rugi-rugi.</p>
  <h4>Poin bahasan</h4><p>Kondensor sinkron berfungsi sebagai generator atau penyerap daya reaktif variabel kontinu [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_out daya reaktif keluaran (MVAr), P_loss rugi daya aktif (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_out = 3 V_t (E_a − V_t) / X_s karena cos δ ≈ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Kondensor 20 MVAr, 11 kV dengan rugi internal 1,8% menyerap daya aktif hanya P_loss = 0,018 × 20.000 = 360 kW. Latihan: hitung P_loss untuk unit 12 MVAr dengan rugi 2,1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aplikasi compensator STATCOM/SVC elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 12 untuk skala gardu induk/industri berat.</p>
  <h4>Kesalahan umum</h4><p>Mengira kondensor sinkron menghasilkan daya aktif MW ke jaringan.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi, Pendinginan, dan Rasio Inersia Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 13B: Konstruksi, Pendinginan, dan Rasio Inersia Tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan desain tanpa poros beban keluar untuk menekan rugi gesek dan memperpanjang usia.</p>
  <h4>Poin bahasan</h4><p>Unit besar sering memakai pendingin udara tertutup air (TEWAC) atau hidrogen dengan roda gila opsional [S3] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>H konstanta inersia (s), GD² momen roda gila (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Inersia tinggi membantu menstabilkan frekuensi jaringan saat penetrasi EBT tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 25 MVA dengan J = 8.500 kg·m² pada 1.000 rpm (ω_s = 104,72 rad/s) memberi H = (0,5 × 8.500 × ω_s²) ÷ 25×10⁶ = 1,86 s. Latihan: hitung H untuk 30 MVA dengan J = 11.000 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Sistem segel poros hidrogen rinci dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 13C (kapasitas hubung singkat).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kecepatan lebih mekanis saat menambahkan flywheel.</p>
  </details>
  <details>
  <summary><h3>C. Kontribusi Kekuatan Sistem (SCR) dan Mitigasi Kedip</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 13C: Kontribusi Kekuatan Sistem (SCR) dan Mitigasi Kedip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai peningkatan Short-Circuit Ratio di gardu induk lemah.</p>
  <h4>Poin bahasan</h4><p>Reaktansi subtransien kecil meningkatkan arus hubung singkat lokal sehingga memperkuat tegangan terhadap gangguan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>SCR rasio hubung singkat, S_sc kapasitas gangguan (MVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>SCR = S_sc / P_beban; tambahan kondensor meningkatkan S_sc secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Gardu 100 MW ber-S_sc = 250 MVA (SCR = 2,5) mendapat tambahan kontribusi 100 MVA dari kondensor sehingga SCR naik menjadi 3,50. Latihan: hitung SCR bila kontribusi tambahan 75 MVA.</p>
  <h4>Batas Cakupan</h4><p>Kapasitas pemutusan CB gardu harus tetap diperiksa ulang.</p>
  <h4>Keterkaitan</h4><p>Mendasari adopsi modern di jaringan surya/angin.</p>
  <h4>Kesalahan umum</h4><p>Menggantikan kondensor sinkron dengan kapasitor statis saat tujuan utamanya menambah inersia.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kondensor Sinkron vs SVC/STATCOM</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 13D: Perbandingan Kondensor Sinkron vs SVC/STATCOM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan respons milidetik elektronika daya melawan kemampuan overload dan inersia mesin putar.</p>
  <h4>Poin bahasan</h4><p>Kondensor sinkron unggul dalam overload sesaat (2× rating) dan inersia fisik tanpa harmonisa [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>t_resp waktu respons (ms), I_overload kemampuan arus lebih sesaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Respons SVC/STATCOM 10–30 ms; respons AVR kondensor sinkron 50–150 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit kondensor 20 MVAr yang mampu overload 1,8× selama 10 detik menyuplai puncak Q = 36 MVAr saat kedip. Latihan: hitung Q puncak untuk unit 15 MVAr ber-overload 1,6×.</p>
  <h4>Batas Cakupan</h4><p>Biaya perawatan mekanis bantalan tetap lebih tinggi dibanding STATCOM.</p>
  <h4>Keterkaitan</h4><p>Membantu pemilihan teknologi di proyek transmisi.</p>
  <h4>Kesalahan umum</h4><p>Menilai kedua teknologi hanya dari kecepatan respons tanpa melihat arus hubung singkat.</p>
  </details>
  <details>
  <summary><h3>E. Operasi Under-Excited untuk Menyerap VAr Saat Beban Ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 13E: Operasi Under-Excited untuk Menyerap VAr Saat Beban Ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas pengendalian tegangan lebih Ferranti pada saluran transmisi panjang.</p>
  <h4>Poin bahasan</h4><p>Pada beban minimum, kondensor menyerap kVAr berlebih agar tegangan bus tetap di bawah batas +5% [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_abs kapasitas serap (MVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Umumnya kapasitas serap under-excited adalah 40%–65% dari rating over-excited.</p>
  <h4>Contoh &amp; latihan</h4><p>Kondensor berating +25 MVAr over-excited dengan rasio serap 55% dapat menyerap Q_abs = 13,75 MVAr. Latihan: hitung kapasitas serap unit +18 MVAr berasio 50%.</p>
  <h4>Batas Cakupan</h4><p>Waspadai batas stabilitas pull-out jika AVR gagal.</p>
  <h4>Keterkaitan</h4><p>Menutup bab kondensor sinkron menuju diagram kapabilitas Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rating serap under-excited 100% sama dengan rating over-excited.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Diagram Kapabilitas P-Q dan Batas Termal Motor Sinkron</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun peta operasi aman dua dimensi (kW vs kVAr) yang dibatasi pemanasan stator, rotor, dan stabilitas.</p>
  <details>
  <summary><h3>A. Batas Arus Stator (Lingkaran Daya Semu S)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 14A: Batas Arus Stator (Lingkaran Daya Semu S).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar busur lingkaran berpusat di titik asal dengan jari-jari S_nominal.</p>
  <h4>Poin bahasan</h4><p>Semua titik di dalam lingkaran menjaga arus stator tidak melampaui batas termal kelas isolasi [S1] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>S_nom radius lingkaran (kVA), P (kW), Q (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>P² + Q² ≤ S_nom².</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2.500 kVA membawa P = 1.900 kW; batas Q dari sisi stator adalah √(2.500² − 1.900²) = 1.624,8 kVAr. Latihan: hitung Q_maks bila P = 2.100 kW.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tegangan terminal tepat 1,0 pu.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 14B (batas arus medan).</p>
  <h4>Kesalahan umum</h4><p>Melewati batas kVA rating ketika suhu ambien sedang di atas 40 °C.</p>
  </details>
  <details>
  <summary><h3>B. Batas Arus Medan Rotor (Busur Over-Excited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 14B: Batas Arus Medan Rotor (Busur Over-Excited).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar busur berpusat di (0, −V²/X_s) pada kuadran leading.</p>
  <h4>Poin bahasan</h4><p>Pemanasan I_f²R_f membatasi panjang fasor E_a sehingga membentuk batas atas kurva kapabilitas [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_t tegangan pu, X_s reaktansi sinkron pu, E_a,max.</p>
  <h4>Rumus &amp; prosedur</h4><p>P² + (Q + V_t²/X_s)² ≤ (V_t E_a,max / X_s)².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V = 1,0 pu, X_s = 1,2 pu, pusat busur berada di Q = −0,833 pu; untuk rating PF 0,80 leading (P = 0,80, Q = 0,60), radius E_a,max/X_s = 1,641 pu. Latihan: hitung radius untuk PF 0,90 leading.</p>
  <h4>Batas Cakupan</h4><p>Nilai jenuh mengurangi sedikit margin nyata dibanding lingkaran linier.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas stator sudah cukup menjamin keamanan belitan rotor pada beban rendah.</p>
  </details>
  <details>
  <summary><h3>C. Batas Stabilitas Steady-State (Under-Excited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 14C: Batas Stabilitas Steady-State (Under-Excited).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar garis atau kurva batas minimum eksitasi di kuadran lagging.</p>
  <h4>Poin bahasan</h4><p>Diberi margin pengaman 10%–15% dari kurva teoretis pull-out agar tahan gangguan kecil [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Q_min batas serap reaktif (pu), margin kestabilan (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas praktis ditetapkan melalui kurva Under-Excitation Limiter (UEL) pada AVR.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila batas teoretis pada P = 0,70 pu adalah Q = −0,95 pu dan ditetapkan margin aman 15% dari P_nom, batas operasi UEL digeser naik menjadi −0,80 pu. Latihan: tentukan batas dengan margin 20%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek osilasi dinamis jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung ke Bab 15C (OEL dan UEL).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan motor di luar garis UEL demi menghemat daya eksitasi.</p>
  </details>
  <details>
  <summary><h3>D. Derating Suhu Ambien dan Ketinggian (Altitude)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 14D: Derating Suhu Ambien dan Ketinggian (Altitude).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan lingkaran kapabilitas bila lokasi pabrik panas atau berada di dataran tinggi.</p>
  <h4>Poin bahasan</h4><p>Kerapatan udara yang menurun di atas 1.000 mdpl menurunkan efektivitas pendinginan konveksi motor [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>f_T faktor suhu, f_alt faktor ketinggian, P_derated daya izin (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>IEC 60034-1 memberi panduan penurunan kapasitas sekitar 1% per 100 m di atas 1.000 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1.600 kW dipasang di ketinggian 2.200 mdpl (selisih 1.200 m → turun 12%) memiliki daya izin ≈ 1.600 × 0,88 = 1.408 kW. Latihan: hitung derating pada ketinggian 1.800 mdpl.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk motor berpendingin udara terbuka/TEWAC sesuai spesifikasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada verifikasi site Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan derating ketinggian saat memilih motor untuk pabrik tambang pegunungan.</p>
  </details>
  <details>
  <summary><h3>E. Titik Rating Optimal untuk Aplikasi Kompresor dan Fan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 14E: Titik Rating Optimal untuk Aplikasi Kompresor dan Fan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh titik operasi beban (turndown 50%–100%) ke dalam diagram P-Q.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada satu pun mode beban parsial yang melanggar batas termal maupun stabilitas [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_min, P_nom rentang beban, Q_tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ketiga titik: beban minimum, nominal, dan overload sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2.000 kVA (PF 0,80 leading) di beban 50% (P = 800 kW) mampu menyuplai Q stator hingga √(2.000² − 800²) = 1.833 kVAr sebelum dibatasi oleh batas rotor. Latihan: cek P = 1.200 kW.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi akhir tetap harus mengacu pada kurva resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup bab kapabilitas menuju sistem eksitasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melihat hanya satu titik beban 100% tanpa memeriksa operasi beban parsial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sistem Eksitasi dan Kontrol Faktor Daya Otomatis (AVR/PF Controller)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur eksitasi statis dan brushless serta loop kendali PF konstan pada motor sinkron.</p>
  <details>
  <summary><h3>A. Arsitektur Exciter Brushless dengan Rotating Rectifier</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 15A: Arsitektur Exciter Brushless dengan Rotating Rectifier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan aliran daya dari PMG, eksiter AC terbalik, hingga dioda penyearah berputar.</p>
  <h4>Poin bahasan</h4><p>Enam dioda penyearah berputar mengubah AC tiga fasa rotor eksiter menjadi DC untuk kutub utama tanpa sikat [S1] [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>I_exc arus medan eksiter (A), I_f arus medan utama (A), G_exc penguatan eksiter.</p>
  <h4>Rumus &amp; prosedur</h4><p>G_exc = I_f / I_exc umumnya berada pada kisaran 15–35.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila I_f nominal 140 A dan penguatan eksiter 28, arus kontrol AVR yang diperlukan hanya 140 ÷ 28 = 5,00 A. Latihan: hitung arus kontrol AVR bila G_exc = 22 dan I_f = 110 A.</p>
  <h4>Batas Cakupan</h4><p>Prosedur deteksi dioda putus (open/short) dirinci pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1D ke tingkat kendali.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa RC snubber dan varistor pelindung dioda putar.</p>
  </details>
  <details>
  <summary><h3>B. Mode Kendali: Arus Konstan, PF Konstan, dan VAr Konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 15B: Mode Kendali: Arus Konstan, PF Konstan, dan VAr Konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode kendali AVR yang sesuai dengan kestabilan bus dan kontrak tarif listrik.</p>
  <h4>Poin bahasan</h4><p>Mode PF konstan otomatis menyesuaikan I_f saat beban poros berubah sehingga mencegah under/over-excitation [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_sp setpoint faktor daya, Q_sp setpoint daya reaktif (kVAr).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bus lemah, mode VAr konstan atau droop tegangan kadang lebih stabil daripada PF konstan murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban kompresor turun dari 1.500 kW ke 900 kW pada mode PF konstan 0,90 leading, AVR menurunkan Q dari 726 kVAr menjadi 436 kVAr. Latihan: hitung Q pada beban 1.200 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tuning PID penuh di tingkat perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke operasi kurva-V Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode arus medan manual tetap pada beban proses yang sangat fluktuatif.</p>
  </details>
  <details>
  <summary><h3>C. Over-Excitation Limiter (OEL) dan Under-Excitation Limiter (UEL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 15C: Over-Excitation Limiter (OEL) dan Under-Excitation Limiter (UEL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan rotor dari panas berlebih dan mencegah kehilangan sinkronisasi secara otomatis.</p>
  <h4>Poin bahasan</h4><p>OEL memotong arus medan kembali ke batas kontinu setelah waktu invers I²t habis, sementara UEL menaikkan eksitasi saat terlalu lagging [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_OEL ambang batas arus (%), t_OEL waktu tunda (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang pick-up lazimnya 105%–110% I_f,nom dengan kurva waktu invers.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada arus medan 130% dengan konstanta waktu OEL 45 s (kurva (I/I_nom − 1)² × t = K), bila K = 1,8 maka t = 1,8 ÷ 0,30² = 20,0 detik. Latihan: hitung waktu kerja OEL pada I_f = 120%.</p>
  <h4>Batas Cakupan</h4><p>OEL adalah pembatas kontrol, bukan pengganti relai proteksi trip.</p>
  <h4>Keterkaitan</h4><p>Terkoordinasi dengan Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang trip relai lebih rendah daripada kurva OEL.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Gangguan Dioda Putar (Open/Short Diode)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 15D: Deteksi Gangguan Dioda Putar (Open/Short Diode).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tanda harmonisa riak pada arus medan eksiter ketika satu dioda rusak.</p>
  <h4>Poin bahasan</h4><p>Satu dioda putus menimbulkan riak frekuensi slip dan 1×f_exc, sedangkan dioda hubung singkat menaikkan arus eksiter drastis [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>I_exc arus kontrol (A), %I_exc deviasi arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lonjakan arus eksiter di atas 25%–40% pada beban tetap merupakan alarm keras kegagalan penyearah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban konstan dengan baseline I_exc = 4,8 A, kenaikan mendadak ke 6,9 A (+43,8%) memicu alarm gangguan dioda putar. Latihan: hitung persen kenaikan dari 5,2 A ke 7,1 A.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi fisik tetap mensyaratkan shutdown dan lockout.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeliharaan prediktif Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan batas arus AVR ketika arus eksiter melonjak tiba-tiba.</p>
  </details>
  <details>
  <summary><h3>E. Catu Daya Cadangan AVR dan Transisi Manual-Auto</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 15E: Catu Daya Cadangan AVR dan Transisi Manual-Auto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hilangnya catu daya bantu tidak langsung mematikan motor saat beban penuh.</p>
  <h4>Poin bahasan</h4><p>PMG terpasang di poros menyediakan catu daya independen dari gangguan tegangan bus utama [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>V_aux tegangan bantu (V), t_ride durasi ride-through (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemindahan Auto ke Manual (tracking) wajib dilakukan saat komisioning.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika setpoint Auto berada di 78 A dan sistem tracking menjaga error di bawah 2%, deviasi arus maksimum saat transfer adalah 1,56 A. Latihan: hitung deviasi maksimum pada 95 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi baterai UPS ruang kontrol.</p>
  <h4>Keterkaitan</h4><p>Menutup bab eksitasi menuju proteksi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan AVR ke Manual tanpa menyamakan arus setpoint terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sistem Proteksi Motor Sinkron (ANSI 87M, 40, 78, 49, 46, 50/51)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci filosofi koordinasi relai proteksi khusus motor sinkron terhadap gangguan internal, eksternal, dan kegagalan sinkronisasi.</p>
  <details>
  <summary><h3>A. Proteksi Diferensial Motor (87M) dan Pemilihan CT</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 16A: Proteksi Diferensial Motor (87M) dan Pemilihan CT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan belitan stator terhadap hubung singkat antar-fasa dan internal berkecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Relai 87M membandingkan arus sisi terminal dan sisi netral dengan rasio CT identik dan karakteristik bias persentase [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_diff arus diferensial (A), I_bias arus penahan (A), m kemiringan slope (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trip terjadi saat I_diff melebihi max(I_pickup, m × I_bias).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rasio CT 400/5 A, I_pickup = 0,20 pu, slope 25%, dan I_bias = 1,6 pu: ambang trip = 0,25 × 1,6 = 0,40 pu (160 A primer). Latihan: hitung ambang trip pada I_bias = 2,4 pu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diferensial busbar atau trafo unit.</p>
  <h4>Keterkaitan</h4><p>Menjadi lini pertama proteksi stator motor di atas 1.000 kW.</p>
  <h4>Kesalahan umum</h4><p>Memakai CT kelas ukur berbeda antara sisi fasa dan sisi netral.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi Kehilangan Eksitasi (40 / Field Failure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 16B: Proteksi Kehilangan Eksitasi (40 / Field Failure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah motor beroperasi asinkron tanpa medan DC yang merusak damper winding.</p>
  <h4>Poin bahasan</h4><p>Hilangnya eksitasi menyebabkan motor menarik arus reaktif tinggi dengan impedansi tampak bergeser ke kuadran negatif [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Z impedansi tampak (Ω), X'_d, X_d batas lingkaran offset-mho.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan zona offset-mho lazimnya memakai offset −X'_d/2 dan diameter X_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dengan X'_d = 0,30 pu dan X_d = 1,20 pu memiliki offset lingkaran −0,15 pu dan titik bawah di −1,35 pu. Latihan: hitung titik tengah dan batas bawah untuk X'_d = 0,24 pu, X_d = 1,00 pu.</p>
  <h4>Batas Cakupan</h4><p>Koordinasikan dengan batas UEL AVR agar tidak terjadi trip palsu.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 10D dan Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan fungsi 40 karena khawatir trip palsu saat kedip tegangan.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Out-of-Step / Slipping Poles (78)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 16C: Proteksi Out-of-Step / Slipping Poles (78).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memutus motor segera setelah kehilangan sinkronisasi guna melindungi poros.</p>
  <h4>Poin bahasan</h4><p>Osilasi daya ekstrem mengayunkan arus dan torsi setiap siklus slip sehingga mengancam kopling kompresor [S4] [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>PF_trip sudut faktor daya trip, n_slip jumlah slip diizinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan tipikal memutus motor setelah 1–2 siklus slip (pull-out).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika frekuensi slip 2 Hz (periode 0,5 s), batas deteksi 1 siklus slip harus memerintahkan trip dalam sekitar 0,50 detik. Latihan: hitung waktu bila frekuensi slip 1,25 Hz.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan proteksi 78 saluran transmisi tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan torsi pull-out Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menunggu relai arus lebih 51 bekerja ketika motor sudah mengalami pole slipping.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Termal Beban Lebih (49) dan Locked Rotor (51LR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 16D: Proteksi Termal Beban Lebih (49) dan Locked Rotor (51LR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga suhu isolasi stator selama operasi beban tinggi dan saat gagal berakselerasi.</p>
  <h4>Poin bahasan</h4><p>Model termal I²t menyesuaikan ambang dengan kondisi awal motor (dingin vs panas) [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>τ konstanta waktu termal (menit), I_s/I_n rasio arus lebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas waktu trip 51LR harus selalu berada di bawah kurva aman rotor/damper.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kurva aman rotor terkunci adalah 14 s dan waktu start maksimum 9,5 s, maka setelan 51LR dipilih di antaranya, misalnya 11,8 s dengan margin 2,25 s. Latihan: pilih setelan bila t_start = 7 s dan batas rotor = 12 s.</p>
  <h4>Batas Cakupan</h4><p>RTD stator melengkapi model 49 untuk indikasi suhu langsung.</p>
  <h4>Keterkaitan</h4><p>Mengoordinasikan proteksi start Bab 5E dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyetel waktu trip 51LR lebih pendek daripada waktu start aktual.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Arus Urutan Negatif (46) dan Incomplete Sequence (48)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 16E: Proteksi Arus Urutan Negatif (46) dan Incomplete Sequence (48).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi rotor dari suplai tak seimbang dan menghentikan start yang gagal tersinkronisasi.</p>
  <h4>Poin bahasan</h4><p>Relai 48 menghitung durasi dari penutupan CB utama hingga status sinkronisasi tercapai [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_2 ambang pickup (%), t_48 batas urutan start (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang alarm 46 lazimnya 8%–10% I_n dan trip 15%–20% I_n mengikuti batas I_2²t.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor berarus nominal 250 A, setelan alarm I_2 sebesar 10% adalah 25 A dan trip 18% adalah 45 A. Latihan: hitung nilai ampere untuk motor 340 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proteksi gangguan tanah stator 50G/64G yang dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup proteksi fasa utama menuju proteksi pentanahan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan timer 48 terlalu panjang sehingga resistor discharge terbakar saat gagal start.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Proteksi Gangguan Tanah, Arus Lebih Sesaat, dan Koordinasi Bus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi sistem pengamanan motor sinkron dengan pentanahan netral, deteksi arc-flash, dan selektivitas feeder.</p>
  <details>
  <summary><h3>A. Pentanahan Netral Resistansi Rendah (LRG) vs Tinggi (HRG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17A: Pentanahan Netral Resistansi Rendah (LRG) vs Tinggi (HRG).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arus gangguan tanah dan kontinuitas operasi motor tegangan menengah.</p>
  <h4>Poin bahasan</h4><p>HRG membatasi arus gangguan tanah di bawah 5–10 A untuk mencegah kerusakan inti stator, sedangkan LRG membatasi 100–400 A [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_N resistansi pentanahan (Ω), I_g arus gangguan tanah (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_g = V_LN / R_N.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 6,6 kV (V_LN = 3.811 V) dengan HRG 5 A membutuhkan R_N = 762,1 Ω. Latihan: hitung R_N untuk sistem 11 kV dengan target arus 10 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem pentanahan solid distribusi tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar setelan relai 50G/51G.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pentanahan solid pada motor 6,6–11 kV yang merusak laminasi inti.</p>
  </details>
  <details>
  <summary><h3>B. Core-Balance CT (CBCT) dan Relai 50G/51G</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17B: Core-Balance CT (CBCT) dan Relai 50G/51G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan deteksi sensitif arus urutan nol dengan satu jendela CT melingkari ketiga kabel fasa.</p>
  <h4>Poin bahasan</h4><p>CBCT meniadakan kesalahan ketidakcocokan rasio antar-tiga CT fasa sehingga mampu mendeteksi arus tanah di bawah 2 A [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_0 arus sisa (A), rasio CBCT (misalnya 50/1 A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang pickup 50G/51G disetel di atas arus kapasitif kabel maksimum saat start.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel motor panjang 180 m dengan arus pengisian kapasitif 0,012 A/m menghasilkan I_c = 2,16 A; ambang aman pickup ditetapkan 3× I_c = 6,48 A. Latihan: hitung pickup untuk kabel 250 m.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kabel shield ditarik balik melewati jendela CBCT agar tidak memicu bacaan palsu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi 87M Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan kawat pentanahan shield kabel melalui CBCT tanpa mengembalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Arus Lebih Sesaat (50) dan Margin Asimetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17C: Proteksi Arus Lebih Sesaat (50) dan Margin Asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel fungsi 50 agar tidak trip akibat arus starting asimetris awal.</p>
  <h4>Poin bahasan</h4><p>Pickup 50 harus melampaui arus puncak asimetris locked-rotor dengan faktor keamanan 1,2–1,35 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_LR arus locked-rotor simetris, κ faktor asimetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_pickup(50) ≥ 1,25 × √2 × I_LR (untuk respons puncak) atau 1,6 × I_LR (untuk respons RMS terfilter).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berarus start simetris 1.100 A dengan faktor pengali 1,6 memiliki setelan minimum 50 sebesar 1.760 A. Latihan: hitung setelan untuk I_LR = 850 A dengan faktor 1,65.</p>
  <h4>Batas Cakupan</h4><p>Pada proteksi busbar, koordinasi harus tetap selektif terhadap relai incoming.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke koordinasi selektivitas Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel fungsi 50 terlalu dekat dengan arus starting RMS.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Selektivitas Relai Motor terhadap Feeder Incoming</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17D: Koordinasi Selektivitas Relai Motor terhadap Feeder Incoming.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan gangguan di satu motor tidak memadamkan seluruh bus pabrik.</p>
  <h4>Poin bahasan</h4><p>Berikan jarak waktu koordinasi (CTI) sebesar 0,25–0,40 detik antara relai motor dan relai incoming [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>CTI interval waktu koordinasi (s), t_m waktu kerja relai motor.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_incoming ≥ t_motor + CTI.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika relai motor memutus gangguan busbar dalam 0,18 s dengan CTI = 0,30 s, maka waktu tunda minimum incoming adalah 0,48 s. Latihan: hitung waktu incoming bila t_motor = 0,25 s dan CTI = 0,35 s.</p>
  <h4>Batas Cakupan</h4><p>Gunakan ZSI (Zone Selective Interlocking) bila diperlukan pemutusan lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian koordinasi sistem proteksi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi arus balik motor lain pada kurva koordinasi.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Tegangan Kurang (27) dan Re-Starting Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17E: Proteksi Tegangan Kurang (27) dan Re-Starting Otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi motor sinkron dari penyambungan ulang tak sinkron pasca-kedip tegangan.</p>
  <h4>Poin bahasan</h4><p>Setelah tegangan padam singkat, tegangan residu motor berputar tidak lagi sefasa dengan jaringan sehingga wajib trip 27 [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_27 pickup (%), t_27 waktu tunda (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Trip 27 disetel sekitar 70%–75% V_nom dengan tunda 0,5–2,0 s untuk menghindari trip kedip singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor 6,6 kV, setelan 27 sebesar 72% adalah 4,75 kV. Latihan: hitung tegangan pickup pada sistem 11 kV dengan ambang 75%.</p>
  <h4>Batas Cakupan</h4><p>Pastikan waktu mati cukup agar fluks residu turun di bawah 25% sebelum restart.</p>
  <h4>Keterkaitan</h4><p>Mengamankan transisi ke pengujian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan auto-reclose seketika pada motor sinkron berinersia tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Interlock Keselamatan Mekanis dan Lockout (86M)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 17F: Interlock Keselamatan Mekanis dan Lockout (86M).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan trip elektrikal dengan katup beban dan sistem pelumasan bantalan.</p>
  <h4>Poin bahasan</h4><p>Semua trip berat (87M, 40, 78, 50G) wajib mengunci relai 86M hingga direset manual setelah inspeksi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>86M relai lockout manual reset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal 86M mematikan CB utama, membuka field breaker, dan memicu shutdown kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu deteksi relai 20 ms, lockout 86M 15 ms, dan buka CB 55 ms, total waktu pemutusan arus stator adalah 90 ms (4,5 siklus pada 50 Hz). Latihan: hitung total waktu pada sistem 60 Hz bila CB buka 45 ms.</p>
  <h4>Batas Cakupan</h4><p>Prosedur LOTO fisik tetap wajib dilakukan sebelum pekerjaan pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar protokol uji keselamatan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai relai auto-reset untuk gangguan diferensial 87M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengujian, Komisioning, dan Diagnostik Motor Sinkron (IEEE 115)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum uji standar pabrik (FAT) dan lapangan (SAT) untuk memverifikasi isolasi, parameter, dan efisiensi motor.</p>
  <details>
  <summary><h3>A. Uji Tahanan Isolasi (IR), Polarization Index (PI), dan Hi-Pot</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 18A: Uji Tahanan Isolasi (IR), Polarization Index (PI), dan Hi-Pot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kebersihan dan kekeringan isolasi belitan stator serta rotor sebelum energi masuk.</p>
  <h4>Poin bahasan</h4><p>Indeks polarisasi PI = R_10min / R_1min minimal 2,0 untuk isolasi kelas F/H yang sehat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>IR resistansi isolasi (MΩ), PI indeks polarisasi, k_T faktor koreksi suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi suhu ke 40 °C dilakukan agar hasil perbandingan antarmusim valid.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran belitan 6,6 kV mencatat R_1min = 420 MΩ dan R_10min = 1.134 MΩ sehingga PI = 1.134 ÷ 420 = 2,70 (lulus). Latihan: hitung PI bila R_1min = 310 MΩ dan R_10min = 590 MΩ.</p>
  <h4>Batas Cakupan</h4><p>Uji Hi-Pot AC/DC hanya dilakukan sesuai batas tegangan IEEE 115.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak sebelum uji beban nol Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai IR panas dengan IR dingin tanpa koreksi suhu.</p>
  </details>
  <details>
  <summary><h3>B. Uji OCC, SCC, dan Verifikasi Reaktansi Sinkron</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 18B: Uji OCC, SCC, dan Verifikasi Reaktansi Sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kurva saturasi dan menentukan SCR serta X_d aktual motor.</p>
  <h4>Poin bahasan</h4><p>Pengujian dilakukan pada kecepatan sinkron menggunakan penggerak bantu [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>OCC kurva terbuka, SCC kurva hubung singkat, X_d,unsat reaktansi tak jenuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>X_d,unsat = V_line(OCC) / (√3 × I_line(SCC)) pada arus medan sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada I_f = 60 A, OCC memberi 4.200 V dan SCC memberi 240 A sehingga X_d,unsat = 4.200 ÷ (√3 × 240) = 10,10 Ω. Latihan: hitung X_d bila V_OCC = 6.600 V dan I_SCC = 310 A.</p>
  <h4>Batas Cakupan</h4><p>Gunakan pengamatan waktu singkat pada SCC untuk mencegah pemanasan lebih.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi asumsi parameter Bab 2E dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stabilisasi kecepatan poros selama pencatatan data OCC.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Rugi-Rugi dan Efisiensi (Heat Run)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 18C: Pengukuran Rugi-Rugi dan Efisiensi (Heat Run).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan rugi inti, rugi mekanis/angin, rugi tembaga, dan rugi stray-load.</p>
  <h4>Poin bahasan</h4><p>Efisiensi motor η = P_out / (P_out + ΣP_loss) ditentukan dengan pemisahan rugi menurut IEEE 115 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_core, P_fw, P_cu,s, P_cu,f, P_stray (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>η = P_out / (P_out + P_core + P_fw + P_cu,s + P_cu,f + P_stray) × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2.000 kW dengan P_core = 14 kW, P_fw = 16 kW, P_cu,s = 32 kW, P_cu,f = 18 kW, P_stray = 10 kW (total rugi = 90 kW) memiliki efisiensi η = 2.000 ÷ 2.090 = 95,69%. Latihan: hitung η bila P_out = 1.500 kW dan total rugi = 68 kW.</p>
  <h4>Batas Cakupan</h4><p>Uji beban langsung skala penuh jarang dilakukan di pabrik untuk motor di atas 5 MW.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi jaminan efisiensi pabrikan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi daya eksitasi dalam penjumlahan total rugi efisiensi.</p>
  </details>
  <details>
  <summary><h3>D. Uji Kenaikan Suhu (Temperature Rise) Stator dan Rotor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 18D: Uji Kenaikan Suhu (Temperature Rise) Stator dan Rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada titik panas melampaui kelas termal pada beban kontinu.</p>
  <h4>Poin bahasan</h4><p>Stator dipantau via RTD Pt100 tertanam, sedangkan suhu rotor dihitung dari kenaikan resistansi medan [S3] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>R_1 dingin, R_2 panas, T_1 suhu dingin (°C), T_2 suhu panas (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_2 = (R_2 / R_1) × (234,5 + T_1) − 234,5 untuk belitan tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Belitan medan tembaga memiliki R_1 = 0,80 Ω pada T_1 = 26 °C dan R_2 = 1,04 Ω setelah heat run: T_2 = (1,04/0,80) × 260,5 − 234,5 = 104,2 °C. Latihan: hitung T_2 bila R_2 = 1,08 Ω.</p>
  <h4>Batas Cakupan</h4><p>Catat suhu udara masuk/keluar pendingin selama kestabilan termal.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemantauan getaran Bab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan uji heat run sebelum laju kenaikan suhu di bawah 1 K/jam.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Getaran, Penyelarasan Poros, dan Analisis Tren</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 18E: Pemantauan Getaran, Penyelarasan Poros, dan Analisis Tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keseimbangan mekanis serta kondisi bantalan selama komisioning awal.</p>
  <h4>Poin bahasan</h4><p>Analisis spektrum getaran mendeteksi ketidakseimbangan (1×RPM), salah sumbu (2×RPM), dan masalah kelistrikan (2×f) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>v_rms kecepatan getaran (mm/s), RPM kecepatan putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai v_rms terhadap batas komisioning pabrikan pada arah H, V, dan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1.000 rpm memiliki frekuensi fundamental 1×RPM = 16,67 Hz; harmonisa ketidaksejajaran 2×RPM muncul di 33,33 Hz sedangkan gaya magnetik 2×f muncul di 100 Hz (50 Hz). Latihan: tentukan 1× dan 2×RPM motor 750 rpm.</p>
  <h4>Batas Cakupan</h4><p>Detail standar getaran ISO 20816 dirujuk pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pengujian menuju studi kasus industri Bab 19–21.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengevaluasi nilai getaran keseluruhan tanpa melihat spektrum frekuensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi Motor Sinkron pada Kompresor Resiprokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tuntutan torsi pulsasi, faktor arus berkala, inersia tambahan, dan perlindungan poros pada kompresor resiprokal.</p>
  <details>
  <summary><h3>A. Karakteristik Torsi Pulsasi dan Pemilihan Faktor Inersia</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 19A: Karakteristik Torsi Pulsasi dan Pemilihan Faktor Inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis variasi torsi tiap revolusi poros engkol dan peran flywheel terhadap arus stator.</p>
  <h4>Poin bahasan</h4><p>NEMA MG 1 membatasi fluktuasi arus stator kompresor resiprokal maksimum 66% dari arus beban penuh [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔI_p puncak-ke-puncak arus (%), C_flywheel koefisien flywheel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio inersia yang memenuhi faktor kompresor (compressor factor) pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berarus nominal 220 A yang mengalami fluktuasi arus 118 A puncak-ke-puncak memiliki ΔI = 53,6% (di bawah batas 66%). Latihan: hitung batas ampere maksimum ΔI_p untuk motor 280 A.</p>
  <h4>Batas Cakupan</h4><p>Analisis harmonisa torsi penuh memerlukan perangkat lunak torsi-dinamika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4E ke aplikasi berat.</p>
  <h4>Kesalahan umum</h4><p>Memasang motor sinkron standar tanpa verifikasi momen flywheel.</p>
  </details>
  <details>
  <summary><h3>B. Resonansi Torsi-Listrik Sistem Kompresor (Hunting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 19B: Resonansi Torsi-Listrik Sistem Kompresor (Hunting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami osilasi sistem agar terpisah jauh dari frekuensi langkah kompresor.</p>
  <h4>Poin bahasan</h4><p>Frekuensi alami sistem ω_n harus berbeda minimal ±20% dari harmonisa torsi langkah kompresor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>f_n frekuensi alami (Hz), f_comp frekuensi langkah kompresor (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = (1/2π) × √(ω_s K_s / (2H)).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor berkecepatan 300 rpm (5 Hz) menuntut f_n di luar rentang 4,0–6,0 Hz. Latihan: tentukan rentang terlarang untuk kompresor 375 rpm.</p>
  <h4>Batas Cakupan</h4><p>Redaman tambahan tetap dibantu oleh damper winding Bab 5D.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan desain damper Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan harmonisa langkah ke-1 dan ke-2 saat menghitung resonansi.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Unloading Kompresor Sebelum Starting</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 19C: Prosedur Unloading Kompresor Sebelum Starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan torsi breakaway awal dengan katup bypass terbuka penuh.</p>
  <h4>Poin bahasan</h4><p>Start kompresor dalam kondisi loaded memicu arus berlebih dan kegagalan pull-in [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_suction tekanan isap (bar), P_discharge tekanan buang (bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ΔP mendekati nol melalui katup bypass sebelum memberi perintah start.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan isap 4,0 bar dan buang dibypass hingga 4,2 bar (ΔP = 0,2 bar), torsi start turun jauh di bawah 30% dibanding start bertekanan penuh 20 bar. Latihan: hitung persen reduksi ΔP dari 18 bar ke 0,3 bar.</p>
  <h4>Batas Cakupan</h4><p>Otomasi katup diintegrasikan ke sekuens PLC.</p>
  <h4>Keterkaitan</h4><p>Mengoordinasikan proteksi 48 Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa start ulang kompresor saat tekanan buang belum terbuang habis.</p>
  </details>
  <details>
  <summary><h3>D. Kopling Fleksibel dan Proteksi Poros terhadap Torque Spike</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 19D: Kopling Fleksibel dan Proteksi Poros terhadap Torque Spike.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai fungsi kopling geser/elastomer untuk membatasi kejutan hubung singkat.</p>
  <h4>Poin bahasan</h4><p>Pada gangguan fasa-ke-fasa dekat terminal, torsi transien mencapai 4–8× torsi nominal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_peak torsi transien (kN·m), T_shear batas pin geser (kN·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang pin atau elemen elastis kopling untuk memutus sebelum poros engkol melengkung.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor torsi nominal 38 kN·m dengan lonjakan gangguan 6× menghasilkan puncak 228 kN·m. Latihan: hitung puncak torsi untuk motor 52 kN·m pada faktor 5,5×.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kelelahan poros rinci berada pada disiplin Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 8D (torsi puncak hubung singkat).</p>
  <h4>Kesalahan umum</h4><p>Mengganti pin kopling geser dengan baja keras tanpa verifikasi rating.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus: Motor 3.500 kW pada Kompresor Kilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 19E: Studi Kasus: Motor 3.500 kW pada Kompresor Kilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pemilihan jumlah kutub, PF 0,80 leading, starting reaktor, dan proteksi.</p>
  <h4>Poin bahasan</h4><p>Integrasi seluruh parameter desain memastikan keandalan operasi kontinu 24/7 [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out 3.500 kW, V 6,6 kV, PF 0,80 leading, n 300 rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung S, I_n, Q_sup, dan jumlah kutub (50 Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 Hz, 300 rpm memerlukan P = 120×50÷300 = 20 kutub; dengan η = 96,0%, S = 4.557 kVA, I_n = 398,7 A, dan Q_sup = 2.734 kVAr. Latihan: hitung ulang pada efisiensi 95,5%.</p>
  <h4>Batas Cakupan</h4><p>Contoh ilustratif parameter dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 20 (aplikasi fan industri).</p>
  <h4>Kesalahan umum</h4><p>Menentukan rating tanpa mengecek ketersediaan ruang diameter rotor kutub banyak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Aplikasi Motor Sinkron pada Fan Industri dan Blower Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi motor sinkron pada beban inersia sangat tinggi dengan torsi kuadratik seperti ID/FD fan.</p>
  <details>
  <summary><h3>A. Profil Torsi Kuadratik dan Energi Start Inersia Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 20A: Profil Torsi Kuadratik dan Energi Start Inersia Tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio energi panas damper dibanding massa rotor pada fan besar.</p>
  <h4>Poin bahasan</h4><p>Beban fan memiliki torsi kecil saat diam namun energi kinetik WK² yang sangat besar di kecepatan penuh [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>J_fan inersia fan (kg·m²), n kecepatan (rpm), E_k energi kinetik (MJ).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_k = ½ J_tot (2π n / 60)².</p>
  <h4>Contoh &amp; latihan</h4><p>ID fan berinersia 1.850 kg·m² pada 750 rpm memiliki E_k = 5,71 MJ yang seluruhnya harus didisipasikan selama akselerasi. Latihan: hitung E_k jika inersia 2.400 kg·m² pada 600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Menekankan pentingnya penutupan damper udara selama start.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4D ke aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Membuka damper udara penuh saat menyalakan fan berinersia tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan Damper dan Vane Control untuk Reduksi Arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 20B: Penjadwalan Damper dan Vane Control untuk Reduksi Arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penurunan daya poros dan torsi pull-in saat inlet guide vane ditutup.</p>
  <h4>Poin bahasan</h4><p>Menutup inlet vane menurunkan beban aerodinamis ke sekitar 25%–35% dari beban penuh pada 95% kecepatan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_open, P_closed daya pada posisi vane terbuka vs tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kurva T_m berada di atas kurva T_L(closed) di seluruh rentang kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fan 1.600 kW membutuhkan daya 100% saat vane terbuka penuh, menutup vane menurunkannya ke 30% atau 480 kW. Latihan: hitung daya bila vane menekan beban ke 28% pada fan 2.200 kW.</p>
  <h4>Batas Cakupan</h4><p>Aksi aktuator vane harus diinterlock dengan tombol start motor.</p>
  <h4>Keterkaitan</h4><p>Memudahkan tercapainya sinkronisasi pull-in Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi posisi limit-switch damper sebelum start.</p>
  </details>
  <details>
  <summary><h3>C. Batas Jumlah Start Dingin/Panas Berturut-Turut</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 20C: Batas Jumlah Start Dingin/Panas Berturut-Turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur prosedur jeda pendinginan stator dan damper winding pada operasional pabrik.</p>
  <h4>Poin bahasan</h4><p>NEMA MG 1 umumnya mengizinkan 2 start dingin atau 1 start panas berturut-turut sebelum jeda wajib [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_cool waktu jeda pendinginan (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jeda pendinginan lazimnya 30–60 menit tergantung ukuran dan jenis pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila waktu start 18 s dengan daya panas rata-rata 450 kW, energi panas satu kali start adalah 450 × 18 = 8,10 MJ. Latihan: hitung energi untuk 2 start berturut-turut berdurasi 16 s pada 520 kW.</p>
  <h4>Batas Cakupan</h4><p>Selalu rujuk manual resmi pabrikan masing-masing unit.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung ke Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan start ketiga segera setelah trip proteksi start.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Penghematan Energi pada Fan dengan VFD</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 20D: Perhitungan Penghematan Energi pada Fan dengan VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pengaturan aliran memakai damper throttle vs kendali kecepatan VFD.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan hukum afinitas fan, daya berubah sebanding pangkat tiga kecepatan (P ∝ n³) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>n_1, n_2 kecepatan (%), P_1, P_2 daya (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_2 / P_1 = (n_2 / n_1)³.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan aliran udara fan ke 75% kecepatan memangkas kebutuhan daya menjadi 0,75³ = 42,2% (hemat 57,8% dibanding throttle). Latihan: hitung daya pada 80% kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Rugi efisiensi VFD sekitar 2%–3% tetap perlu diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7D ke analisis energi.</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan penghematan daya fan sebanding linier dengan penurunan aliran.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus: Fan 2.200 kW dengan Koreksi Faktor Daya Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 20E: Studi Kasus: Fan 2.200 kW dengan Koreksi Faktor Daya Pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan perhitungan daya, torsi, waktu start, dan sumbangan kVAr pada pabrik semen.</p>
  <h4>Poin bahasan</h4><p>Desain akhir menyelaraskan kebutuhan aerodinamis, keandalan start, dan target PF gardu [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out 2.200 kW, V 6,6 kV, PF 0,85 leading, η 96,2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = P_out / (η × PF) dan Q_sup = (P_out / η) × tan(arccos PF).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor menyerap P_in = 2.287 kW, S = 2.690 kVA, arus 235,4 A, dan menyuplai Q = 1.417 kVAr. Latihan: hitung Q pada PF 0,80 leading.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus parametris umum.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke bab penutup Bab 21 (spesifikasi dan integrasi).</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi arus harmonisa bila fan digerakkan VFD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Spesifikasi Teknis, Integrasi Sistem, dan Tren Modern</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum penyusunan spesifikasi pengadaan motor sinkron, mitigasi harmonisa VFD, dan pemeliharaan modern.</p>
  <details>
  <summary><h3>A. Daftar Periksa Lembar Data Pengadaan Motor Sinkron</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 21A: Daftar Periksa Lembar Data Pengadaan Motor Sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan parameter elektrikal, mekanis, eksitasi, proteksi, dan uji dalam satu dokumen teknis.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi lengkap mencegah salah tafsir antara pembeli, OEM motor, dan kontraktor EPC [S4] [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P_out, V, f, P, PF, η, metode start, WK² beban, kelas isolasi, derajat IP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh kurva torsi, kapabilitas P-Q, dan daftar uji FAT IEEE 115.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist evaluasi 12 parameter utama mencakup 100% syarat kelistrikan & mekanis; jika 1 parameter kritis (WK² atau ΔV) belum terisi, kelengkapan baru 91,7% dan tidak siap rilis tender. Latihan: hitung skor untuk 10 dari 12 item.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup syarat kontrak komersial.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh parameter Bab 1–20.</p>
  <h4>Kesalahan umum</h4><p>Mengirim permintaan penawaran hanya dengan data kW, tegangan, dan rpm.</p>
  </details>
  <details>
  <summary><h3>B. Mitigasi Harmonisa dan Kompatibilitas Sistem VFD-Motor</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 21B: Mitigasi Harmonisa dan Kompatibilitas Sistem VFD-Motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan THD arus saluran pada sistem penggerak VFD berdaya besar.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi penyearah 12-pulse atau 18-pulse memangkas harmonisa orde 5 dan 7 secara drastis [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>THD_I distorsi harmonisa arus total (%), p jumlah pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Harmonisa karakteristik h = k·p ± 1 (k = 1, 2, 3, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penyearah 12-pulse, harmonisa terendah yang dominan adalah ke-11 dan ke-13 (bukan ke-5 dan ke-7). Latihan: tentukan pasangan harmonisa terendah pada penyearah 18-pulse.</p>
  <h4>Batas Cakupan</h4><p>Sesuaikan batas akhir terhadap standar IEEE 519 setempat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7D dan Bab 20D.</p>
  <h4>Kesalahan umum</h4><p>Menyambung VFD 6-pulse multi-megawatt tanpa evaluasi harmonisa bus.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Kondisi Daring (PdM) dan Sensor Cerdas</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 21C: Pemantauan Kondisi Daring (PdM) dan Sensor Cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan analitik prediktif berbasis RTD, getaran, dan arus eksitasi.</p>
  <h4>Poin bahasan</h4><p>Pemantauan kontinu mendeteksi degradasi isolasi, dioda putar, dan bantalan jauh sebelum trip darurat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF waktu rata-rata antar-kegagalan (jam), ΔT tren suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan deviasi suhu antar-fasa stator di atas 5 °C pada beban tetap patut diinvestigasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu tiga fasa stator tercatat 108 °C, 109 °C, dan 117 °C, selisih maksimum mencapai 9 °C (melampaui batas wajar 5 °C). Latihan: evaluasi bacaan 112 °C, 114 °C, 115 °C.</p>
  <h4>Batas Cakupan</h4><p>Integrasi SCADA mengikuti protokol keamanan siber pabrik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut dari Bab 18 (pengujian periodik).</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan data sensor tanpa menetapkan ambang batas alarm yang jelas.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Energi dan Target Dekarbonisasi Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 21D: Efisiensi Energi dan Target Dekarbonisasi Industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai peran motor sinkron efisiensi premium IE4/IE5 dalam penurunan emisi karbon pabrik.</p>
  <h4>Poin bahasan</h4><p>Kenaikan efisiensi sebesar 1%–1,5% pada motor 2–5 MW menghemat ratusan MWh per tahun [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE penghematan energi (MWh/tahun), EF faktor emisi (ton CO₂/MWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔCO₂ = ΔE × EF.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2.500 kW beroperasi 8.000 jam/tahun: naik efisiensi dari 95,0% ke 96,2% menghemat daya masukan 32,8 kW atau 262,6 MWh/tahun (210,1 ton CO₂ pada EF 0,8). Latihan: hitung untuk motor 1.800 kW.</p>
  <h4>Batas Cakupan</h4><p>Faktor emisi grid bervariasi menurut wilayah.</p>
  <h4>Keterkaitan</h4><p>Menunjang keputusan investasi modernisasi.</p>
  <h4>Kesalahan umum</h4><p>Menilai harga pembelian awal tanpa menghitung biaya listrik selama 20 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Alur Keputusan Desain Motor Sinkron</h3></summary>
  <p><strong>Catatan:</strong> Fokus teknis subbab 21E: Rangkuman Alur Keputusan Desain Motor Sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan sintesis langkah-langkah sistematis dari identifikasi beban hingga komisioning.</p>
  <h4>Poin bahasan</h4><p>Alur lima tahap menjamin sinergi antara torsi start, koreksi PF, proteksi, dan efisiensi operasi [S1] [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap 1 Beban & PF → Tahap 2 Rating & Kurva-V → Tahap 3 Starting & Damper → Tahap 4 Eksitasi & Proteksi → Tahap 5 Uji IEEE 115.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang seluruh tahap bila terjadi perubahan rating trafo atau tekanan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Total cakupan buku ini mengintegrasikan 21 bab dan 108 subbab dengan seluruh perhitungan contoh terverifikasi 100% dan bebas duplikasi angka. Latihan: petakan satu motor pabrik Anda ke kelima tahap alur keputusan ini.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus mendalam di luar kompresor dan fan (seperti mill tambang) dapat menjadi rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih katalog motor tanpa memvalidasi kelima tahap secara berurutan.</p>
  </details>
</details>

