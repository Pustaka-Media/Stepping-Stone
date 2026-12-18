<h1>Power Factor Correction (PFC): Aktif dan Pasif</h1>

<h2>Daftar Bab Buku 22</h2>

<ul>
<li><strong>Bidang:</strong> 04. KELISTRIKAN</li>
<li><strong>Cabang:</strong> 01. Elektronika, Semikonduktor, dan Mikroelektronika</li>
<li><strong>Rumpun:</strong> Elektronika Daya</li>
<li><strong>Batas Cakupan:</strong> PFC pasif (induktor seri); PFC aktif (boost converter + controller); IEC 61000-3-2 compliance; unity power factor. TIDAK membahas harmonic filter (di rumpun Kualitas Daya dan Harmonisa (Sistem Tenaga, Pembangkit, dan Distribusi))</li>
<li><strong>Total Bab &amp; Subbab:</strong> 19 bab, 97 subbab</li>
<li><strong>Prinsip Pemetaan:</strong> Setiap bab menguraikan landasan fisik, persamaan kuantitatif, contoh perhitungan numerik, prosedur perancangan praktis, batas cakupan, dan rujukan standar primer (IEC 61000-3-2:2018, IEC 61000-4-7, Texas Instruments SLUA479B/SLUA517/UCC28180, Infineon CCM Boost PFC Design Guide).</li>
</ul>

<p><strong>Petunjuk Penggunaan Blueprint:</strong> Gunakan dokumen ini sebagai spesifikasi produksi naskah teknis buku <em>Power Factor Correction (PFC): Aktif dan Pasif</em>. Seluruh persamaan ditulis dalam notasi LaTeX standar, seluruh batas harmonisa mengacu pada edisi terbaru IEC 61000-3-2 yang terverifikasi, dan setiap subbab mencantumkan penanda tahun rujukan agar keterlacakan akademik terjaga penuh.</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Faktor Daya dan Distorsi Arus pada Penyearah</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan definisi faktor daya sejati, pergeseran fasa versus distorsi harmonisa, serta alasan teknis mengapa penyearah dioda-kapasitor menghasilkan arus puncak tajam.</p>
  <details>
  <summary><h3>A. Faktor Daya Pergeseran (DPF) dan Faktor Distorsi (DF)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor daya beban linier reaktif dari beban non-linier penyearah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor daya total sebagai hasil kali faktor pergeseran dan faktor distorsi berdasarkan Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Hubungan daya aktif $P$, semu $S$, reaktif $Q$, dan daya distorsi $D$; perbedaan sudut fasa $\phi_1$ dan THD arus; makna fisis faktor daya sejati pada jaringan 50/60 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor daya total $\mathrm{PF} = P/S = \mathrm{DPF} \cdot \mathrm{DF}$, dengan $\mathrm{DPF} = \cos\phi_1$ dan $\mathrm{DF} = I_{1,\mathrm{rms}}/I_{\mathrm{rms}} = 1/\sqrt{1+\mathrm{THD}_I^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tegangan sinus murni $v_s(t) = \sqrt{2} V_s \sin(\omega_1 t)$: $\mathrm{THD}_I = \frac{\sqrt{\sum_{h=2}^{\infty} I_h^2}}{I_1}$. Prosedur: (1) ukur $I_{1,\mathrm{rms}}$ dan $I_{\mathrm{rms}}$, (2) hitung $\mathrm{DF}$, (3) kalikan dengan $\cos\phi_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyearah tanpa PFC memiliki $\cos\phi_1 = 0{,}98$ dan $\mathrm{THD}_I = 120\%$. Maka $\mathrm{DF} = 1/\sqrt{1+1{,}2^2} = 0{,}640$, sehingga $\mathrm{PF} = 0{,}98 \times 0{,}640 = 0{,}627$. Latihan: Hitung PF bila $\mathrm{THD}_I$ diturunkan menjadi 10% dengan $\cos\phi_1 = 0{,}995$ (jawaban: 0,990).</p>
  <h4>Batas Cakupan</h4><p>Membahas definisi faktor daya pada tingkat konverter; tidak membahas analisis filter harmonisa jaringan distribusi (rumpun Kualitas Daya dan Harmonisa).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan bagi Subbab 1B–1E dan Bab 3 (IEC 61000-3-2); merujuk Erickson &amp; Maksimović (2020) Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan faktor daya dengan $\cos\phi_1$ saja pada beban penyearah sehingga mengabaikan distorsi harmonisa arus yang dominan.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Gelombang Arus Penyearah Dioda-Kapasitor Tanpa PFC</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sudut konduksi sempit pada penyearah jembatan dioda dengan tapis kapasitor besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan durasi pulsa pengisian kapasitor dan faktor puncak (crest factor) arus jala menurut Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Selisih tegangan puncak jala terhadap tegangan kapasitor; sudut konduksi $\theta_c$ tipikal 25°–45°; lonjakan arus RMS dan kerugian tembaga pada kabel serta transformator.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut konduksi $\theta_c$ adalah interval ketika $|v_s(t)| > v_C(t)$. Faktor puncak arus $\mathrm{CF}_I = I_{\mathrm{pk}}/I_{\mathrm{rms}}$; gelombang sinus murni bernilai $\sqrt{2} \approx 1{,}414$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus puncak kira-kira $I_{\mathrm{pk}} \approx \frac{\pi}{\theta_c} I_{\mathrm{avg}}$ dengan $\theta_c$ dalam radian. Prosedur: (1) estimasi riak tegangan kapasitor $\Delta V_C$, (2) hitung $\theta_c \approx \sqrt{2\Delta V_C/V_{\mathrm{pk}}}$, (3) evaluasi $I_{\mathrm{pk}}$ dan rugi konduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jala 230 Vrms (50 Hz), $V_{\mathrm{pk}} = 325{,}3\text{ V}$, riak $\Delta V_C = 20\text{ V}$: $\theta_c \approx \sqrt{40/325{,}3} = 0{,}351\text{ rad}$ ($20{,}1^\circ$). Durasi pulsa per setengah siklus hanya $1{,}12\text{ ms}$ dari $10\text{ ms}$. Latihan: Hitung durasi pulsa bila riak dinaikkan ke 40 V (jawaban: 1,58 ms).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku penyearah satu fasa input IEC 61000-3-2 ($\le 16\text{ A}$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke analisis harmonisa ganjil Subbab 1C dan kebutuhan induktor seri pada Bab 5; merujuk Rashid (2014) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar kapasitor filter DC dengan harapan memperbaiki kualitas daya; kenyataannya kapasitor lebih besar mempersempit $\theta_c$ dan memperburuk THD arus.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Harmonisa Arus Penyearah dan Dampaknya pada Jala</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan magnitudo harmonisa orde ke-3, ke-5, ke-7, hingga ke-39 pada penyearah satu fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kontribusi setiap harmonisa ganjil terhadap arus netral sistem tiga fasa dan rugi panas transformator berdasarkan Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Harmonisa triplen (3, 9, 15, ...) yang menjumlah di konduktor netral sistem tiga fasa empat kawat; distorsi tegangan jala (*flat-topping*); penurunan kapasitas kVA terpakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus netral akibat harmonisa triplen: $I_N = 3\sqrt{I_3^2 + I_9^2 + I_{15}^2 + \dots}$ untuk tiga beban satu fasa identik seimbang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi tembaga total termasuk harmonisa: $P_{\mathrm{cu}} = R \sum_{h=1}^{40} I_h^2 = R I_1^2 (1 + \mathrm{THD}_I^2)$. Prosedur: (1) peroleh spektrum FFT arus, (2) jumlahkan kuadrat harmonisa triplen untuk arus netral, (3) bandingkan $P_{\mathrm{cu}}$ terhadap kasus $\mathrm{THD}_I = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga beban identik 1 fasa masing-masing $I_1 = 5\text{ A}$ dengan $I_3 = 0{,}8 I_1 = 4\text{ A}$ menghasilkan arus netral $I_N = 3 \times 4 = 12\text{ A}$ walau beban fundamental seimbang! Latihan: Hitung kenaikan rasio rugi tembaga $P_{\mathrm{cu}}/P_{\mathrm{cu},1}$ untuk $\mathrm{THD}_I = 80\%$ (jawaban: $1 + 0{,}64 = 1{,}64\times$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain filter pasif LCL/trap di gardu distribusi (dibahas di rumpun Kualitas Daya dan Harmonisa).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar batas arus mutlak IEC 61000-3-2 pada Bab 3; merujuk Mohan et al. (2003) Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan arus konduktor netral mendekati nol pada beban tiga fasa seimbang yang didominasi catu daya elektronik non-PFC.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Daya Semu, Rugi Saluran, dan Utilisasi Stopkontak</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kapasitas daya aktif maksimum yang dapat ditarik dari pemutus arus (MCB) 16 A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya aktif tersedia sebagai fungsi PF dan menjelaskan manfaat ekonomi menuju unity power factor menurut Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Batas termal stopkontak 230 V / 16 A ($S = 3680\text{ VA}$); selisih daya nyata saat $\mathrm{PF}=0{,}6$ versus $\mathrm{PF}=0{,}99$; penghematan rugi $I^2R$ pada kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya aktif maksimum: $P_{\max} = V_{\mathrm{rms}} I_{\max} \cdot \mathrm{PF}$. Rasio rugi saluran untuk daya aktif $P$ tetap: $P_{\mathrm{loss}} \propto 1/\mathrm{PF}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $V_{\mathrm{rms}}$ dan $I_{\max}$ jala, (2) bandingkan $P_{\max}$ sebelum dan sesudah PFC, (3) hitung persentase penghematan rugi kabel: $1 - (\mathrm{PF}_1/\mathrm{PF}_2)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada stopkontak 230 V / 16 A ($3680\text{ VA}$), perangkat dengan $\mathrm{PF} = 0{,}62$ hanya mampu menyediakan $P_{\max} = 2281{,}6\text{ W}$; dengan PFC aktif $\mathrm{PF} = 0{,}99$, tersedia $3643{,}2\text{ W}$ (rugi kabel turun $1 - (0{,}62/0{,}99)^2 = 60{,}8\%$). Latihan: Hitung arus RMS yang ditarik beban 2000 W pada 230 V bila PF meningkat dari 0,65 ke 0,98 (jawaban: dari 13,38 A turun ke 8,87 A).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk beban elektronik satu fasa/tiga fasa kecil; tidak membahas tarif denda kVARh industri besar.</p>
  <h4>Keterkaitan</h4><p>Memotivasi konsep unity power factor (Bab 2) dan target efisiensi PFC aktif (Bab 8–10).</p>
  <h4>Kesalahan umum</h4><p>Menentukan rating MCB dan penampang kabel hanya dari daya aktif (Watt) tanpa membagi dengan faktor daya total (PF).</p>
  </details>
  <details>
  <summary><h3>E. Peta Perbandingan Topologi PFC: Pasif versus Aktif</h3></summary>
  <p><strong>Catatan:</strong> Memberikan ikhtisar keputusan rekayasa dalam memilih antara PFC pasif, PFC aktif, atau hybrid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi, faktor daya tipikal, ukuran magnetik, kompleksitas kontrol, biaya, dan kepatuhan IEC 61000-3-2 berdasarkan Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>PFC pasif (induktor seri, valley-fill); PFC aktif boost DCM/CrCM/CCM; PFC interleaved dan totem-pole bridgeless; rentang daya ekonomis masing-masing arsitektur.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang PF tipikal: tanpa PFC ($0{,}55$–$0{,}65$), PFC pasif induktor seri ($0{,}70$–$0{,}85$), PFC aktif boost ($0{,}95$–$0{,}995$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: (1) periksa daya terukur $P_o$ dan kelas IEC 61000-3-2, (2) periksa rentang tegangan input (tetap 230 V vs universal 85–265 V), (3) bandingkan biaya BOM terhadap batas volume dan berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk adaptor PC desktop 150 W universal (85–265 Vac) yang wajib lolos Kelas D IEC 61000-3-2, PFC aktif CrCM boost lebih ringkas daripada induktor besi 50 Hz seberat 1,2 kg. Latihan: Tentukan pilihan awal untuk catu daya LED 40 W 230 Vac tetap yang mengutamakan biaya rendah (jawaban: PFC pasif atau single-stage flyback).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan keputusan arsitektur; tidak membahas harmonic filter aktif shunt skala pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan pembaca menuju Bab 4–6 (PFC pasif) dan Bab 7–15 (PFC aktif); merujuk Infineon (2013) hlm. 1–3.</p>
  <h4>Kesalahan umum</h4><p>Memilih PFC pasif untuk sistem input universal 85–265 Vac sehingga tegangan DC bus turun drastis pada jala rendah dan komponen menjadi terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Unity Power Factor dan Resistor Emulator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep ideal beban resistif murni (unity power factor), arsitektur resistor emulator berbasis konverter switching, serta neraca daya sesaat 100/120 Hz pada bus DC.</p>
  <details>
  <summary><h3>A. Definisi Unity Power Factor dan Kondisi Arus Sinusoidal Sefasa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat matematis agar beban daya tampak seperti resistor murni $R_e$ bagi jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika $i_g(t) = v_g(t)/R_e$, maka $\mathrm{DPF}=1$, $\mathrm{DF}=1$, dan $\mathrm{PF}=1$ berdasarkan Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Hubungan resistansi emulasi $R_e = V_g^2/P$; bentuk gelombang daya sesaat $p(t) = \frac{V_g^2}{R_e}(1 - \cos 2\omega_1 t)$; implikasi terhadap kapasitor penyimpan energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi emulasi: $R_e = V_{\mathrm{rms}}^2 / P_{\mathrm{in}}$, dengan $P_{\mathrm{in}} = P_o/\eta$. Arus input ideal $i_g(t) = \frac{v_g(t)}{R_e}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan daya keluaran $P_o$ dan target efisiensi $\eta$, (2) hitung $P_{\mathrm{in}}$, (3) hitung $R_e$ pada tegangan nominal dan tegangan minimum untuk menetapkan batas arus puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konverter $P_o = 300\text{ W}$, $\eta = 95\%$, $V_{\mathrm{rms}} = 230\text{ V}$ memiliki $P_{\mathrm{in}} = 315{,}8\text{ W}$ dan $R_e = 230^2/315{,}8 = 167{,}5\,\Omega$. Pada $V_{\mathrm{rms}} = 85\text{ V}$, $R_e = 22{,}9\,\Omega$. Latihan: Hitung arus puncak input pada 85 Vrms (jawaban: $\frac{85\sqrt{2}}{22{,}9} = 5{,}25\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Konsep beban resistif ideal; toleransi praktis ($\mathrm{PF} \ge 0{,}98$) akibat filter EMI kapasitif dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kendali loop arus pada Bab 9–10; merujuk Erickson &amp; Maksimović (2020) §18.1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arus reaktif kapasitor X pada filter EMI input yang menurunkan PF menjadi 0,92–0,95 pada beban ringan.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Rectifier Ideal dan Arsitektur Resistor Emulator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana konverter boost setelah jembatan dioda bertindak sebagai resistor emulasi frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih daya sesaat antara masukan AC berdenyut dan keluaran DC terregulasi menurut Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Mengapa dioda jembatan tetap mempertahankan sifat $|v_g(t)|$; persyaratan agar konverter mampu bekerja dari $v_g(t) = 0$ hingga $V_{\mathrm{pk}}$; peran induktor boost sebagai pembentuk arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan masukan terrectifikasi $v_{\mathrm{rec}}(t) = |V_{\mathrm{pk}} \sin(\omega_1 t)|$, dan referensi arus $i_{\mathrm{ref}}(t) = v_{\mathrm{rec}}(t)/R_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mode boost ideal, rasio kerja sesaat mengikuti $d(t) = 1 - \frac{|v_g(t)|}{V_o}$ selama rugi dan penurunan induktor diabaikan. Prosedur: (1) pastikan $V_o > V_{\mathrm{pk,max}}$, (2) hitung $d_{\max}$ dekat zero-crossing dan $d_{\min}$ di puncak jala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V_o = 400\text{ V}$ dan $V_{\mathrm{rms}} = 230\text{ V}$ ($V_{\mathrm{pk}} = 325{,}3\text{ V}$), di puncak jala $d_{\min} = 1 - 325{,}3/400 = 0{,}187$ (18,7%). Di zero-crossing $d(t) \to 1$ (dibatasi $d_{\max}$ IC, misal 0,96 pada UCC28180). Latihan: Hitung $d_{\min}$ untuk jala 265 Vrms (jawaban: $1 - 374{,}8/400 = 0{,}063$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prinsip emulasi boost PFC; topologi buck/buck-boost PFC diulas singkat pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk Bab 7 (boost converter PFC) dan Bab 10 (UCC28180/UCC28070).</p>
  <h4>Kesalahan umum</h4><p>Memilih tegangan bus $V_o$ terlalu rendah (misal 350 V untuk jala 265 Vrms) sehingga dioda boost konduksi tak terkendali dan distorsi puncak melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Pulsasi Daya Dua Kali Frekuensi Jala dan Kapasitor Bulk</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi riak tegangan 100/120 Hz yang tak terhindarkan pada PFC satu fasa unity PF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran kapasitor bulk $C_o$ berdasarkan persyaratan riak tegangan dan waktu tahan (*hold-up time*) berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Keseimbangan energi sesaat $p_{\mathrm{in}}(t) - P_o = -P_o \cos(2\omega_1 t)$; hubungan ukuran $C_o$ terhadap bandwidth loop tegangan yang rendah; kriteria hold-up time 20 ms (1 siklus 50 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Riak tegangan puncak-ke-puncak akibat daya 100/120 Hz: $\Delta V_{o,\mathrm{pp}} = \frac{P_o}{\pi f_1 C_o V_o}$. Hold-up time: $C_o \ge \frac{2 P_o t_{\mathrm{hold}}}{\eta_{\mathrm{dcdc}} (V_{o,\mathrm{nom}}^2 - V_{o,\min}^2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $C_o$ dari kriteria riak tegangan (umumnya $\le 5\%$ dari $V_o$), (2) hitung $C_o$ dari kriteria hold-up time (misal $20\text{ ms}$), (3) pilih nilai terbesar dengan margin penuaan $+20\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_o = 300\text{ W}$, $V_o = 400\text{ V}$, $V_{o,\min} = 300\text{ V}$, $t_{\mathrm{hold}} = 20\text{ ms}$, $\eta_{\mathrm{dcdc}} = 0{,}92$: $C_o \ge \frac{2 \cdot 300 \cdot 0{,}02}{0{,}92(400^2 - 300^2)} = 186{,}3\,\mu\text{F}$. Jika memilih $220\,\mu\text{F}$ pada 50 Hz, riak $\Delta V_{o,\mathrm{pp}} = \frac{300}{\pi \cdot 50 \cdot 220\times 10^{-6} \cdot 400} = 21{,}7\text{ V}$ (5,4%). Latihan: Hitung $C_o$ untuk $P_o = 600\text{ W}$ dengan spesifikasi sama (jawaban: $372{,}7\,\mu\text{F}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik pengurangan kapasitor bulk aktif (active power decoupling) skala riset.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali dalam desain boost PFC Bab 8 dan manajemen termal ESR Bab 14; merujuk TI SLUA479B (2010).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan hold-up time ketika hanya menghitung $C_o$ dari batas riak 5%, sehingga catu daya reset saat kehilangan jala setengah siklus.</p>
  </details>
  <details>
  <summary><h3>D. Pertukaran Bandwidth Loop Tegangan terhadap THD Arus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa loop tegangan luar pada PFC harus lambat (tipikal $f_{c,v} \le 10$–$20\text{ Hz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi harmonisa ke-3 yang muncul akibat riak 100 Hz masuk ke loop pengatur tegangan menurut TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Riak tegangan $2f_1$ termodulasi dengan sinyal sinus input menghasilkan komponen harmonisa ke-3 ($2f_1 + f_1 = 3f_1$); kompensator tegangan frekuensi rendah; tradeoff respons transien beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan kasar rasio harmonisa ke-3 akibat riak tegangan: $I_3/I_1 \approx \frac{\Delta V_{o,\mathrm{pk}}}{V_o} \cdot |G_v(2\omega_1)|$, dengan $|G_v(2\omega_1)|$ adalah penguatan loop tegangan pada 100/120 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan frekuensi crossover $f_{c,v} \approx 8$–$15\text{ Hz}$, (2) atur kutub filter pada $f_p \approx 10$–$25\text{ Hz}$, (3) verifikasi atenuasi pada 100 Hz minimal $-20\text{ dB}$ agar harmonisa ke-3 $< 1$–$2\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Riak puncak $\Delta V_{o,\mathrm{pk}} = 10\text{ V}$ pada $V_o = 400\text{ V}$ (2,5%) dengan atenuasi loop tegangan $-20\text{ dB}$ (0,1) hanya memicu $I_3/I_1 \approx 0{,}25\%$. Bila loop terlalu cepat ($|G_v| = 1$), $I_3/I_1$ dapat menembus $2{,}5\%$ bahkan lebih. Latihan: Tentukan atenuasi minimum pada 100 Hz bila riak 5% dan target tambahan $I_3/I_1 \le 0{,}5\%$ (jawaban: $-20\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis linier loop luar; skema feedforward dan notch filter digital dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Kunci dari kestabilan kontrol mode arus rata-rata pada Bab 9; merujuk Erickson &amp; Maksimović (2020) §18.4.</p>
  <h4>Kesalahan umum</h4><p>Merancang kompensator tegangan dengan bandwidth 1 kHz seperti konverter DC-DC biasa sehingga arus input terdistorsi parah oleh harmonisa ke-3.</p>
  </details>
  <details>
  <summary><h3>E. Efek Zero-Crossing Distortion dan Batas Praktis PF</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penyebab distorsi arus di sekitar persilangan nol tegangan AC pada PFC nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran kapasitor X, arus bias sensor, dan penundaan pergantian siklus terhadap THD arus menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa leading akibat filter EMI kapasitor X; dead-zone pada dioda dan tegangan minimum kontrol; batasan *line sensing* dan saturasi duty cycle.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pergeseran akibat kapasitor EMI total $C_{\mathrm{EMI}}$: $\phi_{\mathrm{EMI}} = \arctan(\omega_1 C_{\mathrm{EMI}} R_e)$. Pada beban ringan ($R_e$ besar), $\phi_{\mathrm{EMI}}$ meningkat tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung arus reaktif $I_C = 2\pi f_1 C_{\mathrm{EMI}} V_{\mathrm{rms}}$, (2) evaluasi $\cos\phi_{\mathrm{EMI}}$ pada 100% dan 20% beban, (3) batasi ukuran kapasitor X bila target $\mathrm{PF} > 0{,}90$ pada 20% beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $C_{\mathrm{EMI}} = 1{,}0\,\mu\text{F}$ pada $230\text{ V}, 50\text{ Hz}$ menarik $I_C = 2\pi \cdot 50 \cdot 10^{-6} \cdot 230 = 72{,}3\text{ mA}$. Pada beban 500 W ($I_1 = 2{,}17\text{ A}$), $\cos\phi \approx 0{,}999$; namun pada beban 30 W ($I_1 = 0{,}13\text{ A}$), $\cos\phi = 0{,}13/\sqrt{0{,}13^2 + 0{,}072^2} = 0{,}875$. Latihan: Hitung arus reaktif pada 230 V, 60 Hz (jawaban: 86,7 mA).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas praktis unity PF pada sisi konverter; desain filter EMI CISPR berada di rumpun EMC.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 2 dengan kepatuhan uji beban ringan dan Bab 16 (EMI &amp; filter input).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kapasitor X berlebihan ($> 4{,}7\,\mu\text{F}$) untuk lulus uji EMI sehingga menggagalkan target faktor daya pada beban 20%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Standar IEC 61000-3-2: Klasifikasi, Batas, dan Kepatuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas standar internasional IEC 61000-3-2:2018 secara akurat, mencakup cakupan arus terukur ≤ 16 A per fasa, definisi Kelas A/B/C/D, tabel batas harmonisa mutlak, dan metodologi pengukuran IEC 61000-4-7.</p>
  <details>
  <summary><h3>A. Ruang Lingkup IEC 61000-3-2:2018 dan Klasifikasi Peralatan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan peralatan dikelompokkan dengan benar ke dalam Kelas A, B, C, atau D sebelum pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kelas kepatuhan peralatan listrik berdasarkan daya terukur, jenis produk, dan pembaruan edisi kelima IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Batas ruang lingkup arus input terukur $\le 16\text{ A}$ per fasa (di atas 16 A hingga 75 A berlaku IEC 61000-3-12); pengecualian produk di bawah 75 W (kecuali lampu $\ge 5\text{ W}$); perubahan edisi 2018.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat kelas peralatan: Kelas A (seimbang 3 fasa, peralatan rumah tangga, alat non-portabel, selain B/C/D), Kelas B (alat portabel &amp; las non-profesional), Kelas C (peralatan pencahayaan), Kelas D (PC, monitor PC, TV dengan daya $75\text{ W} \le P \le 600\text{ W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: (1) periksa apakah $I_{\mathrm{rated}} \le 16\text{ A}$ per fasa, (2) periksa apakah termasuk peralatan lampu ($\ge 5\text{ W}$ -> Kelas C), (3) periksa apakah PC/monitor/TV 75–600 W (-> Kelas D), (4) sisanya portabel (-> Kelas B) atau umum (-> Kelas A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Catu daya server 800 W 1 fasa ($I < 16\text{ A}$) tidak termasuk Kelas D karena $> 600\text{ W}$, sehingga masuk Kelas A. Laptop charger 90 W masuk Kelas D. Lampu LED driver 18 W masuk Kelas C (di atas ambang 5 W edisi 2018). Latihan: Klasifikasikan bor tangan portabel 550 W (jawaban: Kelas B).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kepatuhan emisi harmonisa arus tingkat peralatan ($\le 16$ A); tidak membahas batas harmonisa jaringan gardu (IEEE 519).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Subbab 3B–3E serta studi kasus kepatuhan pada Bab 18; merujuk IEC 61000-3-2 (2018).</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan catu daya komputer $> 600\text{ W}$ ke Kelas D sehingga salah menghitung batas arus harmonisa.</p>
  </details>
  <details>
  <summary><h3>B. Batas Arus Harmonisa Kelas A dan Kelas B</h3></summary>
  <p><strong>Catatan:</strong> Merinci nilai arus maksimum absolut (Ampere) untuk harmonisa orde 2 hingga 40 pada Kelas A dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi margin keamanan desain terhadap tabel batas mutlak IEC 61000-3-2 (2018) untuk peralatan Kelas A dan B.</p>
  <h4>Poin bahasan</h4><p>Batas ganjil Kelas A ($h=3: 2{,}30\text{ A}$; $h=5: 1{,}14\text{ A}$; $h=7: 0{,}77\text{ A}$; $h=9: 0{,}40\text{ A}$; $h=11: 0{,}33\text{ A}$; $h=13: 0{,}21\text{ A}$; $15 \le h \le 39: 0{,}15 \times 15/h\text{ A}$); genap ($h=2: 1{,}08\text{ A}$; $h=4: 0{,}43\text{ A}$; $h=6: 0{,}30\text{ A}$; $8 \le h \le 40: 0{,}23 \times 8/h\text{ A}$); Kelas B = $1{,}5 \times$ Kelas A.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus harmonisa ganjil Kelas A orde tinggi ($15 \le h \le 39$): $I_{h,\max} = 0{,}15 \times \frac{15}{h}\text{ A}$. Kelas B adalah faktor pengali tepat $1{,}5\times$ dari Kelas A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) ukur spektrum RMS tiap harmonisa pada tegangan nominal 230 V, 50 Hz, (2) bandingkan $I_h$ dengan batas Kelas A/B, (3) pastikan margin minimal 15–20% untuk toleransi produksi komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $h=15$ Kelas A, batas adalah $0{,}15\text{ A}$; untuk $h=21$, batas adalah $0{,}15 \times 15/21 = 0{,}107\text{ A}$. Untuk Kelas B, batas $h=3$ adalah $1{,}5 \times 2{,}30 = 3{,}45\text{ A}$ dan $h=5$ adalah $1{,}5 \times 1{,}14 = 1{,}71\text{ A}$. Latihan: Hitung batas Kelas A untuk $h=25$ (jawaban: 0,090 A).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pengujian tipe 230 V, 50 Hz standar Eropa/IEC; sistem 120 V memiliki pertimbangan terpisah.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk mengevaluasi PFC pasif induktor seri pada Bab 5; merujuk IEC 61000-3-2 (2018) Tabel 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas Kelas A bersifat persentase terhadap arus fundamental; faktanya Kelas A adalah batas arus absolut (Ampere).</p>
  </details>
  <details>
  <summary><h3>C. Batas Arus Harmonisa Kelas C (Pencahayaan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas relatif berbasis persentase arus fundamental dan faktor daya $\lambda$ untuk pencahayaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas harmonisa lampu dan driver LED dengan daya $> 25\text{ W}$ serta ketentuan khusus $5\text{ W} \le P \le 25\text{ W}$ menurut IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Tabel batas persentase terhadap $I_1$ untuk $P > 25\text{ W}$ ($h=2: 2\%$; $h=3: 30\% \times \lambda$; $h=5: 10\%$; $h=7: 7\%$; $h=9: 5\%$; $11 \le h \le 39: 3\%$); aturan ambang 5 W pada edisi 2018.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor daya sirkuit dilambangkan $\lambda$ pada standar IEC. Batas harmonisa ke-3 untuk pencahayaan $> 25\text{ W}$ adalah $30\lambda\,\%$ dari arus input fundamental.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur daya terukur $P$ dan faktor daya $\lambda$, (2) untuk $P > 25\text{ W}$ hitung batas $I_3 \le 0{,}30 \cdot \lambda \cdot I_1$, (3) untuk $5\text{ W} \le P \le 25\text{ W}$ terapkan metode alternatif bentuk gelombang atau batas mA/W sesuai edisi 2018.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver LED 100 W pada 230 V dengan $\lambda = 0{,}95$ memiliki $I_1 \approx 0{,}458\text{ A}$. Batas harmonisa ke-3 adalah $30\% \times 0{,}95 = 28{,}5\%$ dari $I_1$, yaitu $0{,}130\text{ A}$. Harmonisa ke-5 maksimal $10\%$ ($0{,}046\text{ A}$). Latihan: Hitung batas harmonisa ke-7 untuk driver yang sama (jawaban: 7% = 0,032 A).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi batas arus driver LED; tidak membahas desain optik pencahayaan.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan pemilihan PFC pasif valley-fill dan PFC aktif CrCM pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $30\%$ langsung tanpa mengalikan dengan faktor daya sirkuit $\lambda$, atau menerapkan batas ke lampu $< 5\text{ W}$.</p>
  </details>
  <details>
  <summary><h3>D. Batas Arus Harmonisa Kelas D (mA/W) dan Batas Atas</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan batas proporsional daya (mA/W) untuk PC, monitor PC, dan televisi (75–600 W).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus harmonisa maksimum yang diizinkan untuk perangkat Kelas D dan memverifikasi bahwa nilainya tidak melebihi batas atas Kelas A menurut IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Nilai mA/W Kelas D: $h=3: 3{,}40\text{ mA/W}$; $h=5: 1{,}90\text{ mA/W}$; $h=7: 1{,}00\text{ mA/W}$; $h=9: 0{,}50\text{ mA/W}$; $h=11: 0{,}35\text{ mA/W}$; $13 \le h \le 39: 3{,}85/h\text{ mA/W}$; plafon batas atas sama dengan Kelas A.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Kelas D: $I_{h,\max} = \min\left(k_h \cdot P_{\mathrm{in}},\; I_{h,\text{Kelas A}}\right)$, dengan $P_{\mathrm{in}}$ dalam Watt dan $k_h$ dalam mA/W (hasil dalam mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur daya input $P_{\mathrm{in}}$ pada beban terukur, (2) kalikan dengan koefisien $k_h$, (3) bandingkan dengan batas mutlak Kelas A dan ambil nilai terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Adaptor PC 200 W (Kelas D) memiliki batas $h=3$: $3{,}40 \times 200 = 680\text{ mA} = 0{,}68\text{ A}$ (di bawah batas Kelas A $2{,}30\text{ A}$). Batas $h=5$: $1{,}90 \times 200 = 0{,}38\text{ A}$; batas $h=7$: $1{,}00 \times 200 = 0{,}20\text{ A}$. Latihan: Pada daya berapa batas $h=3$ Kelas D mencapai plafon Kelas A 2,30 A? (jawaban: $2300/3{,}40 = 676{,}5\text{ W}$, namun Kelas D berakhir di 600 W).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk produk yang masuk definisi Kelas D 75–600 W.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa catu daya PC/TV modern hampir selalu memakai PFC aktif (Bab 8–10) dibanding induktor seri.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas atas Kelas A atau menggunakan daya keluaran DC ($P_o$) bukannya daya input AC ($P_{\mathrm{in}}$) saat menguji.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pengukuran IEC 61000-4-7 dan Toleransi Jendela</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara alat uji (*power analyzer*) memproses FFT arus untuk uji kepatuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat sumber tegangan uji, jendela pengamatan 200 ms, dan kriteria lulus/gagal IEC 61000-4-7 berdasarkan Schaffner/IEC (2018).</p>
  <h4>Poin bahasan</h4><p>Jendela FFT 10 siklus (50 Hz) atau 12 siklus (60 Hz) = 200 ms; penghalusan (*smoothing*) 1,5 detik; toleransi lonjakan transien sementara 150% limit dan waktu $> 100\%$ maks 10%; syarat distorsi sumber AC uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi spektral dasar jendela 200 ms: $\Delta f = 1/0{,}2\text{ s} = 5\text{ Hz}$. Pengelompokan energi di sekitar harmonisa disebut *harmonic subgroup* ($C_{n,\mathrm{sg}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) pastikan tegangan sumber AC stabil dan memiliki THD tegangan rendah sesuai IEC 61000-3-2, (2) rekam jendela 200 ms dengan smoothing 1,5 s selama periode pengamatan representatif, (3) verifikasi semua jendela $< 150\%$ limit dan rata-rata $< 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengukuran 50 Hz, 10 siklus = 200 ms. Untuk harmonisa ke-5 (250 Hz), subgroup mencakup bin 245, 250, dan 255 Hz. Jika rata-rata $I_5 = 0{,}36\text{ A}$ terhadap batas $0{,}38\text{ A}$, namun satu transien menyentuh $0{,}50\text{ A}$ ($131\% < 150\%$), pengujian tetap dapat lulus selama durasi $>0{,}38\text{ A}$ kurang dari 10%. Latihan: Berapa siklus 60 Hz untuk jendela 200 ms? (jawaban: 12 siklus).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan metodologi uji laboratorium untuk perancang catu daya; prosedur kalibrasi instrumen lengkap berada di manual metrologi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dengan praktik pengujian laboratorium Bab 18 dan desain pra-kepatuhan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oscilloscope FFT tanpa sinkronisasi fasa atau tanpa jendela tepat 200 ms sehingga terjadi *spectral leakage* yang menyesatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: PFC Pasif: Analisis Induktor Seri pada Sisi AC dan DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teori dan perancangan PFC pasif paling sederhana dan andal: penambahan induktor seri pada sisi AC (sebelum dioda) atau sisi DC (setelah jembatan dioda) untuk memperlebar sudut konduksi.</p>
  <details>
  <summary><h3>A. Prinsip Induktor Seri Sisi AC versus Sisi DC</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan letak fisik induktor seri sebelum dan sesudah jembatan penyearah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perbedaan bentuk gelombang fluks magnetik, kebutuhan inti besi, dan rugi dioda antara PFC pasif sisi AC dan sisi DC berdasarkan Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Pada sisi AC, induktor membawa arus bolak-balik simetris (tanpa bias DC); pada sisi DC, induktor membawa arus searah berdenyut (memerlukan celah udara/*air gap* besar agar tidak jenuh); efek pada sudut konduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi seri $L_s$ memperlambat laju perubahan arus $di/dt = (v_s - v_C)/L_s$, sehingga memperlebar sudut konduksi $\theta_c$ dan menurunkan harmonisa orde tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan posisi: (1) jika menginginkan inti tanpa celah udara besar (arus AC murni), tempatkan di sisi AC; (2) jika ruang menuntut tapis riak DC terpadu dan arus relatif kecil, pertimbangkan sisi DC dengan inti ber-gap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penyearah 230 V, 300 W, penempatan induktor di sisi AC memungkinkan inti laminasi baja silikon (EI) tanpa celah udara khusus, sementara induktor sisi DC dengan arus rata-rata $\approx 1{,}3\text{ A}$ memerlukan gap $l_g$ agar kerapatan fluks puncak $B_{\mathrm{pk}} < 1{,}4\text{ T}$. Latihan: Mengapa induktor sisi DC juga tidak memiliki masalah penurunan arus harmonisa akibat tegangan drop dua dioda? (jawaban: karena letaknya di belakang jembatan, arus selalu searah dan dioda menyearahkan pulsa langsung).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada induktor seri pasif satu fasa; tidak membahas filter harmonisa aktif atau pasif paralel di jaringan.</p>
  <h4>Keterkaitan</h4><p>Dasar untuk Bab 5 (perancangan induktor seri) dan Bab 6 (valley-fill &amp; perbandingan); merujuk Mohan et al. (2003) Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai inti induktor AC tanpa celah udara pada posisi sisi DC sehingga inti jenuh seketika dan arus harmonisa justru naik.</p>
  </details>
  <details>
  <summary><h3>B. Model Matematis Sudut Konduksi dengan Induktor Seri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial pengisian kapasitor ketika dibatasi induktor seri $L_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara parameter induktansi ter-normalisasi $\omega_1 L_s / R_L$ terhadap lebar sudut konduksi dan faktor daya menurut Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial $L_s \frac{di}{dt} + v_C = V_{\mathrm{pk}} \sin(\omega_1 t)$; arus puncak ter-normalisasi; kurva PF dan THD terhadap rasio $X_L/R_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Reaktansi induktor seri pada frekuensi jala: $X_L = 2\pi f_1 L_s$. Resistansi beban DC ekuivalen: $R_L = V_o^2/P_o$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi awal: (1) tentukan $R_L$, (2) pilih rasio $X_L/R_L$ antara $0{,}05$ hingga $0{,}15$ (menghasilkan PF tipikal $0{,}75$–$0{,}88$), (3) hitung $L_s = (X_L/R_L) \cdot \frac{R_L}{2\pi f_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban $P_o = 200\text{ W}$, $V_o \approx 300\text{ V}$, $R_L = 300^2/200 = 450\,\Omega$. Memilih $X_L/R_L = 0{,}08$ pada 50 Hz memberi $X_L = 36\,\Omega$ dan $L_s = 36/(2\pi \cdot 50) = 114{,}6\text{ mH}$. Latihan: Hitung $L_s$ bila beban 60 Hz (jawaban: 95,5 mH).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi tegangan kapasitor relatif rata; simulasi SPICE direkomendasikan untuk verifikasi eksak.</p>
  <h4>Keterkaitan</h4><p>Diteruskan langsung pada Subbab 4C (drop tegangan) dan Bab 5 (desain magnetik).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar $L_s$ secara berlebihan ($X_L/R_L > 0{,}25$) demi mengejar PF tinggi tanpa menyadari tegangan DC bus anjlok tajam.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Tegangan DC Bus dan Regulasi Beban</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi trade-off utama PFC pasif: semakin besar $L_s$, semakin buruk regulasi tegangan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih tegangan bus DC dari kondisi tanpa beban ke beban penuh berdasarkan Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Tegangan tanpa beban tetap mendekati $V_{\mathrm{pk}}$; jatuh tegangan induktif saat beban penuh $\Delta V \propto \omega_1 L_s I_{\mathrm{rms}}$; dampak pada rentang input tahap DC-DC hilir.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor regulasi tegangan: $\mathrm{VR} = \frac{V_{o,\mathrm{NL}} - V_{o,\mathrm{FL}}}{V_{o,\mathrm{FL}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V_{o,\mathrm{NL}} \approx \sqrt{2} V_{\mathrm{rms}}$, (2) estimasi $V_{o,\mathrm{FL}}$ melalui penurunan tegangan reaktif dan resistansi lilitan $R_{\mathrm{Cu}}$, (3) pastikan tahap DC-DC berikutnya mampu beroperasi pada rentang $[V_{o,\mathrm{FL}}, V_{o,\mathrm{NL}}]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 230 Vrms ($V_{o,\mathrm{NL}} \approx 325\text{ V}$), jika induktor seri menyebabkan tegangan beban penuh turun ke 275 V, regulasi $\mathrm{VR} = (325 - 275)/275 = 18{,}2\%$. Tahap DC-DC hilir harus dirancang stabil mulai dari 250 V hingga 340 V. Latihan: Jika arus DC $1{,}2\text{ A}$ melewati resistansi tembaga $R_{\mathrm{Cu}} = 2{,}5\,\Omega$, berapa tambahan rugi panas? (jawaban: $3{,}6\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada penyearah tanpa pengatur tegangan aktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas keabsahan utama PFC pasif yang dibahas kembali pada perbandingan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penurunan tegangan DC bus saat beban penuh sehingga tahap buck/forward berikutnya mengalami kehilangan regulasi (*dropout*).</p>
  </details>
  <details>
  <summary><h3>D. Arus Lonjakan Awal (Inrush Current) dan Pengamanan Dioda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana induktor seri secara alami meredam lonjakan arus pengisian awal kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus inrush puncak dan membandingkannya dengan penyearah tanpa induktor seri menurut Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Induktor seri membatasi $di/dt$ saat sakelar dinyalakan tepat di puncak gelombang AC; koordinasi dengan termistor NTC; pengurangan stres $I^2t$ pada jembatan dioda.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi puncak resonansi LC saat penyalaan: $\frac{1}{2} L_s I_{\mathrm{inrush,pk}}^2 \le \frac{1}{2} C_o V_{\mathrm{pk}}^2$, sehingga $I_{\mathrm{inrush,pk}} \le V_{\mathrm{pk}} \sqrt{\frac{C_o}{L_s}}$ (tanpa redaman $R$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{\mathrm{inrush,pk}}$ maksimum untuk kasus terburuk penyalaan pada $90^\circ$, (2) periksa rating arus lonjakan non-repetitif $I_{\mathrm{FSM}}$ dioda, (3) tambahkan NTC bila $I_{\mathrm{inrush,pk}}$ masih berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $V_{\mathrm{pk}} = 325\text{ V}$, $C_o = 470\,\mu\text{F}$, $L_s = 10\text{ mH}$. Tanpa redaman, $I_{\mathrm{inrush,pk}} \le 325\sqrt{470\times 10^{-6}/0{,}01} = 70{,}5\text{ A}$ (jauh lebih kecil dari ratusan Ampere tanpa induktor!). Latihan: Hitung arus lonjakan bila $L_s$ dinaikkan ke 40 mH (jawaban: 35,2 A).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas efek peredaman inrush oleh induktor seri; tidak mencakup rangkaian soft-start relay aktif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spesifikasi proteksi dioda dan NTC pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan *overshoot* di atas $V_{\mathrm{pk}}$ akibat resonansi seri $L_s$–$C_o$ saat penyalaan pertama kali.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kinerja Harmonisa PFC Pasif terhadap IEC 61000-3-2</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kelas dan rentang daya di mana induktor seri masih mampu lolos uji IEC 61000-3-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efektivitas penurunan harmonisa orde ke-3, ke-5, ke-7 dibanding batas Kelas A, B, C, dan D menurut IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Kemampuan induktor seri menekan harmonisa tinggi ($h \ge 7$) lebih cepat dibanding harmonisa ke-3; batas daya praktis untuk Kelas A ($\le 600$–$1000\text{ W}$) dan kesulitan memenuhi Kelas D pada daya tinggi tanpa inti sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi induktor meningkat linier terhadap orde harmonisa: $Z_L(h) = h \omega_1 L_s$, sehingga peredaman efektif terutama pada harmonisa orde menengah-tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji atau simulasi spektrum arus dengan $L_s$ terpilih, (2) bandingkan $I_3$ dan $I_5$ (umumnya paling kritis) terhadap batas IEC 61000-3-2, (3) jika $I_3$ gagal, tingkatkan $L_s$ atau beralih ke topologi PFC aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peralatan Kelas A 250 W dengan induktor seri 25 mH dapat menurunkan $I_3$ dari 1,6 A ke 1,05 A (batas 2,30 A — lulus!) dan $I_5$ ke 0,58 A (batas 1,14 A — lulus!). Namun peralatan Kelas D 250 W hanya mengizinkan $I_3 \le 0{,}85\text{ A}$ dan $I_5 \le 0{,}475\text{ A}$, sehingga induktor pasif biasa gagal. Latihan: Mengapa Kelas C sulit dipenuhi hanya dengan induktor seri tunggal? (jawaban: batas $30\lambda\%$ untuk $I_3$ sangat ketat bagi penyearah pasif).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi batas teknis induktor seri; tidak mencakup filter resonansi seri-paralel jaringan distribusi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 4 ke studi desain magnetik Bab 5 dan solusi valley-fill Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mendesain induktor pasif hanya berdasarkan target PF > 0,8 tanpa mengecek kepatuhan tiap orde harmonisa ganjil IEC 61000-3-2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perancangan Magnetik Induktor PFC Pasif (50/60 Hz)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan panduan perancangan fisik induktor besi laminasi 50/60 Hz untuk PFC pasif: pemilihan inti baja silikon, perhitungan jumlah lilitan, celah udara, serta verifikasi rugi inti dan tembaga.</p>
  <details>
  <summary><h3>A. Pemilihan Material Inti: Baja Silikon Laminasi versus Serbuk Besi</h3></summary>
  <p><strong>Catatan:</strong> Memilih material inti magnetik yang ekonomis dan memiliki kerapatan fluks jenuh tinggi pada 50/60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $B_{\mathrm{sat}}$, rugi inti, dan permeabilitas antara baja silikon laminasi (EI), amorphous, dan inti serbuk besi berdasarkan Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Baja silikon berorientasi butir ($B_{\mathrm{sat}} \approx 1{,}5$–$1{,}8\text{ T}$) cocok untuk 50/60 Hz; ketebalan laminasi 0,35–0,5 mm menekan arus eddy; tidak cocok memakai inti ferit ($B_{\mathrm{sat}} \approx 0{,}35$–$0{,}45\text{ T}$) karena dimensi menjadi masif.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks puncak: $B_{\mathrm{pk}} = \frac{L_s I_{\mathrm{pk}}}{N A_e}$, dengan $A_e$ luas penampang efektif inti (m$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan frekuensi 50/60 Hz dan $B_{\max}$ (umumnya $1{,}2$–$1{,}4\text{ T}$ untuk baja silikon), (2) pilih ketebalan laminasi $\le 0{,}5\text{ mm}$, (3) hindari ferit untuk frekuensi jala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L_s = 15\text{ mH}$, $I_{\mathrm{pk}} = 3{,}0\text{ A}$, $N = 180$ lilit, dan $A_e = 2{,}0\times 10^{-4}\text{ m}^2$: $B_{\mathrm{pk}} = \frac{0{,}015 \cdot 3{,}0}{180 \cdot 2\times 10^{-4}} = 1{,}25\text{ T}$ (aman untuk baja silikon, namun akan menjenuhkan ferit $0{,}4\text{ T}$ lebih dari 3 kali lipat!). Latihan: Berapa luas inti $A_e$ minimum jika memakai ferit dengan $B_{\max} = 0{,}35\text{ T}$ dan $N, L_s, I_{\mathrm{pk}}$ sama? (jawaban: $7{,}14\times 10^{-4}\text{ m}^2$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada magnetik frekuensi rendah 50/60 Hz; inti ferit/serbuk untuk PFC aktif frekuensi tinggi dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Fondasi untuk metode produk area Subbab 5B; merujuk Mohan et al. (2003) Bab 30.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inti ferit untuk induktor seri 50 Hz yang menyebabkan saturasi cepat, bunyi dengung keras, dan panas berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Metode Produk Area (Area Product $A_p$) untuk Ukuran Inti</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi inti EI standar sebelum melakukan penggulungan kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai produk area $A_p = A_w A_e$ dari energi magnetik tersimpan $\frac{1}{2} L_s I_{\mathrm{pk}}^2$ menurut McLyman/Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Faktor pengisian jendela $K_u$ (tipikal 0,4–0,5 untuk kawat bulat enamel); kerapatan arus $J$ (tipikal $3$–$4\text{ A/mm}^2$ konveksi alami); pemilihan bobin EI standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Produk area: $A_p = A_w A_e = \frac{L_s I_{\mathrm{pk}} I_{\mathrm{rms}}}{K_u J B_{\max}}$ (dalam satuan konsisten m$^4$, atau konversi ke cm$^4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{\mathrm{pk}}$ dan $I_{\mathrm{rms}}$, (2) pilih $K_u = 0{,}4$, $J = 3{,}5\times 10^6\text{ A/m}^2$, $B_{\max} = 1{,}25\text{ T}$, (3) hitung $A_p$ dan pilih inti EI katalog dengan $A_p$ sedikit lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $L_s = 15\text{ mH}$, $I_{\mathrm{pk}} = 3{,}5\text{ A}$, $I_{\mathrm{rms}} = 2{,}0\text{ A}$, $K_u = 0{,}4$, $J = 3{,}5\times 10^6\text{ A/m}^2$, $B_{\max} = 1{,}25\text{ T}$. Maka $A_p = \frac{0{,}015 \cdot 3{,}5 \cdot 2{,}0}{0{,}4 \cdot 3{,}5\times 10^6 \cdot 1{,}25} = 6{,}0\times 10^{-8}\text{ m}^4 = 6{,}0\text{ cm}^4$. Pilih inti EI yang memenuhi $A_p \ge 6\text{ cm}^4$. Latihan: Jika $L_s$ digandakan ke 30 mH, berapa $A_p$ baru? (jawaban: $12{,}0\text{ cm}^4$).</p>
  <h4>Batas Cakupan</h4><p>Estimasi awal ukuran inti EI; harus diikuti verifikasi suhu dan panjang celah udara.</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada Subbab 5C (celah udara &amp; jumlah lilitan) dan Subbab 5D (kerugian panas).</p>
  <h4>Kesalahan umum</h4><p>Memakai $I_{\mathrm{avg}}$ bukannya $I_{\mathrm{pk}}$ saat menghitung $A_p$ sehingga inti kekecilan dan jenuh pada puncak arus.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Jumlah Lilitan dan Celah Udara (Air Gap)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan $N$ dan panjang celah udara $l_g$ untuk mencapai induktansi $L_s$ tanpa saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan celah udara dominan dengan memperhitungkan faktor *fringing* menurut Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Reluktansi inti versus reluktansi celah udara; peran kertas insulasi (mylar/nomex) sebagai spacer gap pada inti EI; *fringing flux* yang sedikit menaikkan induktansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang celah udara total: $l_g \approx \frac{\mu_0 N^2 A_e}{L_s}$, dengan $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$. Jumlah lilitan minimum: $N \ge \frac{L_s I_{\mathrm{pk}}}{B_{\max} A_e}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $N$ minimum dari batas $B_{\max}$, (2) hitung $l_g$ dari persamaan reluktansi gap dominan, (3) jika memakai spacer pada kaki tengah dan samping EI, bagi ketebalan spacer menjadi $l_g/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L_s = 15\text{ mH}$, $I_{\mathrm{pk}} = 3{,}5\text{ A}$, $B_{\max} = 1{,}25\text{ T}$, $A_e = 2{,}5\times 10^{-4}\text{ m}^2$: $N_{\min} = \frac{0{,}015 \cdot 3{,}5}{1{,}25 \cdot 2{,}5\times 10^{-4}} = 168$ lilit (pilih 170). Maka $l_g = \frac{4\pi\times 10^{-7} \cdot 170^2 \cdot 2{,}5\times 10^{-4}}{0{,}015} = 0{,}605\text{ mm}$ (pasang spacer 0,30 mm di kedua celah). Latihan: Berapa perubahan $l_g$ jika $N$ dinaikkan 10% menjadi 187 lilit? (jawaban: naik 21% ke 0,732 mm).</p>
  <h4>Batas Cakupan</h4><p>Abaikan permeabilitas inti terbatas hanya bila $\mu_r l_g \gg l_e$.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5B menuju evaluasi ukuran kawat dan suhu Subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua ketebalan spacer pada konstruksi inti E-I sehingga celah total menjadi dua kali lipat dan induktansi turun separuhnya.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Kawat Tembaga, Rugi Tembaga, dan Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menghitung diameter kawat enamel, resistansi DC, rugi panas tembaga, dan rugi inti besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kenaikan suhu permukaan induktor agar tidak melebihi kelas insulasi termal menurut IEC/Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Luas penampang kawat dari $I_{\mathrm{rms}}/J$; panjang rata-rata per lilitan (MLT); resistansi tembaga pada suhu kerja $80^\circ\text{C}$; estimasi rugi inti W/kg untuk baja silikon 50 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi lilitan pada suhu $T$: $R_{\mathrm{Cu}}(T) = \rho_{20}[1 + 0{,}00393(T - 20)] \frac{N \cdot \mathrm{MLT}}{A_{\mathrm{Cu}}}$. Rugi tembaga $P_{\mathrm{Cu}} = I_{\mathrm{rms}}^2 R_{\mathrm{Cu}}(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $A_{\mathrm{Cu}} = I_{\mathrm{rms}}/J$, pilih ukuran AWG/SWG terdekat, (2) periksa faktor isi $K_u = N A_{\mathrm{Cu}}/A_w \le 0{,}45$, (3) hitung $P_{\mathrm{tot}} = P_{\mathrm{Cu}} + P_{\mathrm{core}}$ dan estimasi $\Delta T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $I_{\mathrm{rms}} = 2{,}0\text{ A}$, $J = 3{,}5\text{ A/mm}^2 \implies A_{\mathrm{Cu}} = 0{,}571\text{ mm}^2$ (diameter $\approx 0{,}85\text{ mm}$, AWG 20). Jika $N = 170$ dan $\mathrm{MLT} = 0{,}10\text{ m}$ ($17\text{ m}$ total), $R_{20} \approx 0{,}51\,\Omega$ dan $R_{80} \approx 0{,}63\,\Omega$, sehingga $P_{\mathrm{Cu}} = 2^2 \cdot 0{,}63 = 2{,}52\text{ W}$. Latihan: Bila rugi inti 1,2 W dan resistansi termal induktor $12^\circ\text{C/W}$, berapa kenaikan suhu $\Delta T$? (jawaban: $44{,}6^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan termal lumped-parameter; efek kulit (*skin effect*) pada 50 Hz ($\delta \approx 9{,}3\text{ mm}$) umumnya dapat diabaikan untuk kawat tipis.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus desain magnetik Bab 5 sebelum beranjak ke alternatif pasif Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi tembaga hanya menggunakan resistansi pada $20^\circ\text{C}$ sehingga meremehkan disipasi daya sebesar ~24% pada suhu kerja $80^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Dengung Mekanis (Magnetostriksi), Varnish, dan Insulasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kebisingan akustik 100/120 Hz dan menjamin keselamatan dielektrik pada induktor 230 Vac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik impregnasi varnish, pengencangan inti laminasi, dan pemilihan kelas insulasi kawat berdasarkan standar keselamatan IEC 62368-1.</p>
  <h4>Poin bahasan</h4><p>Getaran mekanis pada frekuensi dua kali jala ($2f_1 = 100/120\text{ Hz}$) akibat gaya tarik celah udara dan magnetostriksi; pengelasan/pengekleman inti EI; kelas termal B ($130^\circ\text{C}$) dan F ($155^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tarik magnetik melintasi celah udara: $F = \frac{B^2 A_e}{2\mu_0}$. Karena sebanding dengan $B^2$, getaran terjadi pada frekuensi $2f_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) lakukan impregnasi varnish vakum pada bobin dan laminasi, (2) kencangkan braket logam EI secara simetris, (3) lakukan uji *hipot* insulasi antara lilitan dan inti logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $B = 1{,}25\text{ T}$ dan $A_e = 2{,}5\times 10^{-4}\text{ m}^2$, gaya tarik celah mencapai $F = \frac{1{,}25^2 \cdot 2{,}5\times 10^{-4}}{2 \cdot 4\pi\times 10^{-7}} = 155{,}4\text{ N}$ yang berdenyut 100 kali per detik! Tanpa varnish/penjepit kaku, inti akan berdengung keras. Latihan: Berapa gaya tarik jika $B$ diturunkan ke 1,0 T? (jawaban: 99,5 N, turun 36%).</p>
  <h4>Batas Cakupan</h4><p>Praktik perakitan induktor pasif catu daya; pengujian sertifikasi UL/EN penuh mengacu pada dokumen keselamatan terkait. Sumber: Mohan et al. (2003), Ch. 30 Magnetic Design; Infineon CCM Boost PFC Design Guide (2013).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menyiapkan pembaca membandingkan dengan solusi *solid-state* Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang induktor EI tanpa pengekleman atau lem celah udara sehingga menimbulkan dengung 100 Hz yang mengganggu pengguna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Alternatif PFC Pasif: Valley-Fill dan Evaluasi Perbandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sirkuit pasif valley-fill yang populer untuk lampu LED/ballast berbiaya rendah serta menyusun matriks perbandingan akhir sebelum masuk ke PFC aktif.</p>
  <details>
  <summary><h3>A. Topologi Sirkuit Valley-Fill Tiga Dioda Dua Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara sirkuit valley-fill memperlebar sudut konduksi tanpa induktor besi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mode pengisian seri dan pengosongan paralel kapasitor $C_1, C_2$ menurut Mohan et al. (2003).</p>
  <h4>Poin bahasan</h4><p>Tiga dioda ($D_1, D_2, D_3$) dan dua kapasitor sama besar ($C_1 = C_2$); pengisian seri saat $|v_s| > V_{\mathrm{dc}}$; pengosongan paralel saat $|v_s| < V_{\mathrm{pk}}/2$; sudut konduksi meningkat menjadi ~$120^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan bus DC minimum pada lembah (*valley*): $V_{\mathrm{dc,\min}} = \frac{V_{\mathrm{pk}}}{2}$ (mengasumsikan $C_1 = C_2$ ideal tanpa drop dioda). Riak tegangan puncak-ke-puncak = $50\%$ dari $V_{\mathrm{pk}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih $C_1 = C_2$ untuk membatasi riak saat beban penuh, (2) gunakan dioda cepat/ultrafast atau standar sesuai arus lonjakan, (3) pastikan tahap konverter hilir toleran terhadap riak tegangan 50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jala 230 Vrms ($V_{\mathrm{pk}} = 325\text{ V}$), bus DC valley-fill berayun antara $162{,}5\text{ V}$ hingga $325\text{ V}$ pada 100 Hz, menghasilkan PF tipikal $0{,}90$–$0{,}95$ tanpa induktor 50 Hz. Latihan: Berapa tegangan minimum valley-fill pada jala 120 Vrms? (jawaban: 84,9 V).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk beban daya kecil-menengah (misal LED driver) yang tahan riak bus besar; tidak untuk server/PSU ber-hold-up ketat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi PFC pasif Bab 4–5; merujuk Literatur driver LED IEC 61000-3-2 Kelas C (2018).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban sensitif riak langsung ke keluaran valley-fill sehingga menimbulkan *flicker* 100 Hz pada lampu LED.</p>
  </details>
  <details>
  <summary><h3>B. Varian Modified Valley-Fill untuk Mengurangi Lonjakan Arus</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pulsa pengisian tajam di sudut $60^\circ$ pada valley-fill standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan resistor pembatas kecil atau induktor mini pada jalur pengisian seri untuk menekan harmonisa ke-3 dan ke-5 berdasarkan standar IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Penempatan resistor/induktor kecil seri dengan dioda tengah; penurunan efisiensi minimal ($< 1$–$2\%$) sebagai ganti penurunan *crest factor* arus dan peningkatan PF di atas 0,95.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi resistor pembatas: $P_R = I_{\mathrm{chg,rms}}^2 R_s$. Umumnya dipilih $R_s$ agar $P_R < 1\%$ dari $P_o$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur arus pengisian awal pada sudut $60^\circ$, (2) tambahkan $R_s$ atau induktor mH kecil, (3) verifikasi harmonisa ke-3 turun di bawah batas Kelas C ($30\lambda\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver LED 30 W dengan valley-fill standar memiliki $P_R$ pada $R_s = 10\,\Omega$ sekitar $0{,}3\text{ W}$ (1% daya), sementara puncak arus turun 30% dan PF naik dari 0,91 menjadi 0,96. Latihan: Mengapa valley-fill tetap sulit menyaingi PFC aktif untuk daya $> 100\text{ W}$? (jawaban: riak bus 50% memperberat rating arus tahap konverter hilir).</p>
  <h4>Batas Cakupan</h4><p>Topologi pasif biaya rendah untuk aplikasi penerangan dan adaptor daya kecil.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju perbandingan menyeluruh Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor $R_s$ berdaya kecil (0,25 W) tanpa memeriksa arus RMS transien sehingga resistor gosong saat penyalaan.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Perbandingan: Induktor Seri vs Valley-Fill vs PFC Aktif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun acuan objektif untuk memilih arsitektur PFC tepat guna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan 7 metrik utama antar tiga keluarga PFC berdasarkan Infineon (2013) dan Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Metrik: PF tipikal, THD arus, regulasi tegangan bus DC, rentang tegangan input, berat/volume, efisiensi puncak, dan kepatuhan IEC 61000-3-2 Kelas A–D.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria terukur: PFC pasif induktor seri (PF 0,75–0,85, THD 45–75%), valley-fill (PF 0,90–0,95, riak 50%), PFC aktif boost (PF 0,98–0,995, THD 3–10%, bus stabil 400 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) tetapkan skor bobot untuk biaya, volume, PF, dan tegangan input, (2) eliminasi topologi yang gagal standar IEC 61000-3-2, (3) pilih solusi paling ekonomis yang lulus dengan margin 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk server PSU 1200 W (universal 85–265 Vac, $V_o = 400\text{ V} \pm 5\%$, efisiensi $> 96\%$), hanya PFC aktif boost CCM/interleaved/totem-pole yang memenuhi syarat. Untuk pemanas air/kompresor kecil tetap 230 Vac, induktor seri dapat mencukupi. Latihan: Topologi mana yang paling sesuai untuk driver LED 20 W biaya sangat rendah? (jawaban: valley-fill atau single-stage aktif CrCM).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan teknis tingkat arsitektur konverter.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian PFC Pasif (Bab 4–6) dan membuka bagian PFC Aktif (Bab 7–15).</p>
  <h4>Kesalahan umum</h4><p>Memilih PFC aktif yang kompleks untuk produk non-universal daya kecil tanpa menghitung perbandingan biaya BOM total.</p>
  </details>
  <details>
  <summary><h3>D. Batas Ekonomis dan Regulasi Perpindahan ke PFC Aktif</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik impas biaya tembaga/besi terhadap silikon/kontroler aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan berat induktor 50 Hz menjadi tidak layak secara komersial dibanding induktor ferit frekuensi tinggi berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Tren kenaikan harga tembaga dan penurunan harga IC controller PFC (seperti UCC28180); kepadatan daya (W/in$^3$); persyaratan efisiensi energi (80 PLUS Platinum/Titanium).</p>
  <h4>Definisi &amp; notasi</h4><p>Volume magnetik kira-kira berbanding terbalik terhadap frekuensi switching $f_s$ (dibatasi rugi inti dan panas): $V_{\mathrm{mag}} \propto 1/f_s^\alpha$ ($\alpha \approx 0{,}6$–$0{,}8$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bandingkan total biaya BOM induktor 50 Hz + braket terhadap induktor 65–100 kHz + MOSFET + IC controller + dioda boost, (2) hitung tambahan biaya pengiriman akibat berat produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di atas 250–300 W input universal, induktor 50 Hz sering kali berbobot $> 1{,}5\text{ kg}$, sementara induktor boost 100 kHz berbobot $< 150\text{ g}$ dengan efisiensi sistem $> 95\%$. Latihan: Apa dampak tambahan sertifikasi 80 PLUS Titanium (efisiensi $\ge 96\%$ pada 50% beban) terhadap pemilihan PFC? (jawaban: mendorong peralihan dari boost konvensional ke totem-pole bridgeless GaN/SiC).</p>
  <h4>Batas Cakupan</h4><p>Analisis tekno-ekonomis umum industri catu daya.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pembahasan mendalam boost converter PFC aktif mulai Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga komponen tanpa memperhitungkan penalti efisiensi dan biaya mekanik/bobot casing.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktis dan Studi Transisi ke Bab PFC Aktif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum poin kunci dari Bab 1–6 sebelum memasuki perancangan rinci boost PFC aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi penguasaan konsep faktor daya total, IEC 61000-3-2, dan batas PFC pasif menurut standar IEC (2018).</p>
  <h4>Poin bahasan</h4><p>Checklist kesiapan sebelum merancang PFC aktif: mengetahui kelas IEC, daya input maksimum, tegangan bus target ($V_o$), dan batas efisiensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan verifikasi akhir Bab 1–6: $\mathrm{PF} = \cos\phi_1 / \sqrt{1 + \mathrm{THD}_I^2}$ dan batas harmonisa Kelas A–D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat seluruh parameter masukan sistem ($V_{\mathrm{in,min}}$, $V_{\mathrm{in,max}}$, $f_1$, $P_o$, $\eta$), (2) tetapkan kelas kepatuhan IEC 61000-3-2, (3) lanjutkan ke pemilihan mode konduksi pada Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi siap lanjut: Adaptor/PSU 300 W, $V_{\mathrm{in}} = 85$–$265\text{ V}_{\mathrm{rms}}$, 50/60 Hz, $V_o = 400\text{ V}_{\mathrm{dc}}$, $\eta \ge 95\%$, $\mathrm{PF} \ge 0{,}99$, Kelas D/A. Latihan: Tentukan arus input RMS maksimum pada 85 Vrms (jawaban: $300/(0{,}95 \cdot 85) = 3{,}72\text{ A}_{\mathrm{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Sintesis tengah buku; tidak menggantikan verifikasi simulasi atau uji lab.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi antara PFC pasif dan PFC aktif.</p>
  <h4>Kesalahan umum</h4><p>Langsung merancang komponen boost PFC tanpa menetapkan tegangan input minimum terburuk (85 atau 90 Vac).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: PFC Aktif: Topologi Boost Converter dan Mode Konduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alasan dominasi topologi boost converter untuk PFC aktif dan membandingkan secara kuantitatif tiga mode operasinya: CCM, CrCM (BCM/TM), dan DCM.</p>
  <details>
  <summary><h3>A. Mengapa Topologi Boost Dominan pada PFC Aktif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keunggulan intrinsik boost converter dibandingkan buck dan buck-boost.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan arus input kontinu, tegangan ground referensi bersama, dan kemampuan bekerja pada zero-crossing menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Arus induktor boost langsung berada di seri dengan input sehingga mudah difilter EMI; sakelar MOSFET berada di sisi bawah (*low-side*) memudahkan gate drive; tegangan keluaran $> V_{\mathrm{pk}}$ cocok untuk bus DC 380–400 V.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penguatan tegangan boost ideal: $\frac{V_o}{|v_{\mathrm{in}}(t)|} = \frac{1}{1 - d(t)}$, dengan $d(t) \in [0, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kesesuaian: (1) pastikan tegangan keluaran $V_o$ dapat dipilih $> \sqrt{2} V_{\mathrm{in,max}}$, (2) cek apakah efisiensi $> 95\%$ diharapkan, (3) manfaatkan driver low-side non-isolated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk input universal 85–265 Vrms ($V_{\mathrm{pk,max}} = 374{,}8\text{ V}$), pemilihan $V_o = 400\text{ V}$ (atau 390 V) menjamin fungsi step-up di seluruh siklus jala tanpa kehilangan kendali. Latihan: Mengapa buck PFC tidak dapat membentuk arus sinusoidal dekat zero-crossing? (jawaban: karena buck tidak dapat mengalirkan arus saat $|v_{\mathrm{in}}(t)| < V_o$, menciptakan *dead angle* besar).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada boost PFC konvensional; varian buck/flyback PFC diulas singkat pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi Bab 8 (perhitungan komponen boost PFC); merujuk Infineon (2013) §2.</p>
  <h4>Kesalahan umum</h4><p>Memilih $V_o = 360\text{ V}$ untuk input universal hingga 265 Vrms sehingga pada puncak jala dioda boost konduksi langsung tanpa kendali.</p>
  </details>
  <details>
  <summary><h3>B. Mode Konduksi Kontinu (CCM): Karakteristik dan Rentang Daya</h3></summary>
  <p><strong>Catatan:</strong> Mengulas operasi arus induktor tidak pernah kembali ke nol pada daya menengah hingga tinggi ($> 250$–$300\text{ W}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keunggulan arus RMS dan arus puncak rendah pada CCM beserta konsekuensi rugi pemulihan balik dioda menurut TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Bentuk gelombang arus trapesium; riak arus $\Delta I_L$ kecil (20–40% dari puncak); filter EMI lebih ringkas; keharusan memakai dioda pemulihan cepat ekstrem atau SiC Schottky untuk menekan $Q_{rr}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor riak induktor CCM pada puncak jala rendah: $K_r = \frac{\Delta I_L}{I_{L,\mathrm{pk,avg}}}$, lazim dipilih $0{,}2$–$0{,}4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) evaluasi apakah $P_o \ge 300\text{ W}$, (2) gunakan frekuensi switching konstan (misal 65–100 kHz pada UCC28180), (3) jadwalkan penggunaan dioda SiC atau ultra-fast *hard-switching*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PSU 1000 W, CCM dengan $K_r = 0{,}3$ menurunkan arus puncak MOSFET hampir separuhnya dibanding CrCM, sehingga rugi konduksi $I_{\mathrm{rms}}^2 R_{\mathrm{ds(on)}}$ turun signifikan. Latihan: Apa kerugian utama CCM saat memakai dioda Si biasa? (jawaban: *reverse recovery charge* $Q_{rr}$ menyebabkan lonjakan arus turn-on MOSFET yang sangat panas dan bising EMI).</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar mode operasi CCM; perancangan komponen terperinci di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kontrol arus rata-rata Bab 9 dan IC UCC28180 Bab 10; merujuk TI UCC28180 (2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dioda *standard recovery* atau *fast* lambat pada PFC CCM hard-switching yang segera memicu kegagalan termal MOSFET.</p>
  </details>
  <details>
  <summary><h3>C. Mode Konduksi Kritis (CrCM / BCM / TM): Zero-Current Switching</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan operasi frekuensi variabel saat siklus baru tepat dimulai ketika arus induktor menyentuh nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung variasi frekuensi switching sepanjang setengah siklus jala dan manfaat hilangnya rugi *reverse recovery* dioda menurut Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Arus segitiga dengan puncak $2 \times$ arus rata-rata; penyalaan MOSFET pada arus nol (*Zero-Current Switching*, ZCS turn-on) atau lembah (*valley switching*); sangat ekonomis untuk daya 75–300 W.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi switching sesaat CrCM: $f_s(t) = \frac{V_o - |v_{\mathrm{in}}(t)|}{2 L_b V_o} \cdot \frac{v_{\mathrm{in}}(t)}{i_{\mathrm{avg}}(t)} = \frac{R_e (V_o - |v_{\mathrm{in}}(t)|)}{2 L_b V_o}$ (mengasumsikan $t_{\mathrm{on}}$ konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan frekuensi minimum di puncak jala rendah tetap $> 20$–$25\text{ kHz}$ (di atas rentang dengar manusia), (2) batasi frekuensi maksimum di beban ringan atau zero-crossing agar rugi switching tidak melonjak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CrCM konstan $t_{\mathrm{on}}$, puncak arus induktor otomatis proporsional terhadap $|v_{\mathrm{in}}(t)|$, sehingga rata-rata arus mengikuti gelombang sinus secara alami tanpa memerlukan loop arus rumit! Latihan: Mengapa CrCM kurang ideal untuk daya $> 500\text{ W}$? (jawaban: arus puncak segitiga $2\times$ lebih besar meningkatkan rugi konduksi dan ukuran filter EMI diferensial).</p>
  <h4>Batas Cakupan</h4><p>Operasi CrCM satu fasa; teknik *interleaved* CrCM untuk memperluas daya dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada kontrol mode tegangan/COT Bab 9 dan studi aplikasi adaptor/LED Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa frekuensi minimum CrCM di puncak jala rendah sehingga induktor bersiul pada frekuensi audio ($< 20\text{ kHz}$).</p>
  </details>
  <details>
  <summary><h3>D. Mode Konduksi Diskontinu (DCM) dan Follower Boost</h3></summary>
  <p><strong>Catatan:</strong> Mengulas operasi arus induktor berhenti di nol untuk jangka waktu tertentu sebelum siklus switching berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi batas induktansi $L_{\mathrm{crit}}$ dan sifat *self-PFC* alami pada DCM berdasarkan Rashid (2014).</p>
  <h4>Poin bahasan</h4><p>Arus input mengikuti amplop tegangan tanpa sensor arus cepat; rugi konduksi dan EMI puncak paling tinggi; sering dimanfaatkan pada daya rendah ($< 150\text{ W}$) atau saat beban ringan pada kontroler multi-mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi kritis maksimum: $L_{\mathrm{crit}} = \frac{V_{\mathrm{in,min}}^2 (V_o - \sqrt{2} V_{\mathrm{in,min}})}{2 f_s P_{\mathrm{in}} V_o}$ (evaluasi di puncak tegangan minimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan $P_{\mathrm{in}}$ dan $f_s$ tetap, (2) hitung $L_{\mathrm{crit}}$, (3) pilih $L_b < L_{\mathrm{crit}}$ agar operasi dijamin selalu DCM pada beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $V_{\mathrm{in,min}} = 90\text{ V}$, $V_o = 400\text{ V}$, $f_s = 100\text{ kHz}$, $P_{\mathrm{in}} = 100\text{ W}$: $L_{\mathrm{crit}} = \frac{90^2 (400 - 127{,}3)}{2 \cdot 10^5 \cdot 100 \cdot 400} = 276\,\mu\text{H}$. Memilih $L_b = 200\,\mu\text{H}$ menjamin mode DCM. Latihan: Pada beban 20 W, bagaimana mode konduksi PFC CCM dengan $L_b = 500\,\mu\text{H}$? (jawaban: akan otomatis berpindah ke DCM di sebagian besar siklus).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar DCM; tidak membahas kendali burst-mode mendalam selain catatan efisiensi beban ringan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum perbandingan mode konduksi Subbab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan fungsi alih daya CCM tetap berlaku saat beban sangat ringan ketika konverter sudah tergelincir masuk ke DCM.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kuantitatif CCM, CrCM, dan DCM</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tabel keputusan teknik berdasarkan daya, biaya, EMI, dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode konduksi paling sesuai untuk spesifikasi proyek tertentu menurut Infineon (2013) dan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Perbandingan: faktor bentuk arus induktor, arus puncak/RMS sakelar, kebutuhan dioda SiC/ultrafast, kompleksitas loop kendali, ukuran filter EMI diferensial, dan efisiensi pada beban penuh vs ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio arus puncak terhadap rata-rata siklus: CCM ($1{,}1$–$1{,}2$), CrCM ($2{,}0$), DCM ($> 2{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) $< 150\text{ W}$ -> pertimbangkan CrCM/DCM; (2) $150$–$350\text{ W}$ -> CrCM (atau *interleaved* CrCM) vs CCM; (3) $> 350\text{ W}$ -> CCM (atau *interleaved* CCM / totem-pole).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk charger EV onboard 6,6 kW atau server 3 kW, CCM/interleaved CCM adalah pilihan wajib karena arus puncak rendah; sedangkan untuk driver TV 120 W, CrCM sangat efisien dan murah. Latihan: Mode mana yang mengizinkan pemakaian dioda fast-recovery silikon murah tanpa lonjakan $Q_{rr}$ parah? (jawaban: CrCM atau DCM).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan umum sebelum masuk ke perhitungan komponen detail Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menjadi titik tolak desain langkah-demi-langkah pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memaksa mode CrCM pada PSU 1 kW satu fasa yang memicu kerugian EMI besar dan ukuran inti induktor berlebihan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perancangan Tahap Daya Boost PFC Mode CCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur perhitungan lengkap komponen daya CCM Boost PFC: induktor boost, MOSFET, dioda boost, kapasitor bulk, jembatan dioda input, dan resistor sensor arus.</p>
  <details>
  <summary><h3>A. Perhitungan Induktor Boost ($L_b$) dan Arus Puncak/RMS</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai induktansi minimum dan arus kerja terburuk pada tegangan jala rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $L_b$, $\Delta I_L$, $I_{L,\mathrm{pk}}$, dan $I_{L,\mathrm{rms}}$ berdasarkan Infineon (2013) dan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Kondisi terburuk arus terjadi pada $V_{\mathrm{in,min}}$ (misal 85 Vrms); penentuan rasio riak $K_r = 0{,}2$–$0{,}4$; rumus duty cycle puncak jala rendah $D_{\mathrm{pk}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata puncak jala rendah: $I_{\mathrm{in,pk}} = \frac{\sqrt{2} P_o}{\eta V_{\mathrm{in,min}}}$. Duty cycle puncak: $D_{\mathrm{pk}} = 1 - \frac{\sqrt{2} V_{\mathrm{in,min}}}{V_o}$. Induktansi: $L_b = \frac{V_{\mathrm{in,min}} \sqrt{2} \cdot D_{\mathrm{pk}}}{K_r I_{\mathrm{in,pk}} f_s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{\mathrm{in,pk}}$, (2) hitung $D_{\mathrm{pk}}$, (3) pilih $K_r = 0{,}3$ dan $f_s = 65$–$100\text{ kHz}$, (4) hitung $L_b$, lalu verifikasi $I_{L,\mathrm{pk}} = I_{\mathrm{in,pk}}(1 + K_r/2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain CCM $P_o = 500\text{ W}$, $\eta = 0{,}95$, $V_{\mathrm{in,min}} = 85\text{ V}_{\mathrm{rms}}$, $V_o = 400\text{ V}$, $f_s = 65\text{ kHz}$, $K_r = 0{,}3$. Diperoleh $I_{\mathrm{in,pk}} = 8{,}75\text{ A}$, $D_{\mathrm{pk}} = 1 - 120{,}2/400 = 0{,}700$, dan $L_b = \frac{120{,}2 \cdot 0{,}700}{0{,}3 \cdot 8{,}75 \cdot 65000} = 493\,\mu\text{H}$ (pilih $500\,\mu\text{H}$). Arus puncak desain $I_{L,\mathrm{pk}} = 8{,}75 \cdot 1{,}15 = 10{,}06\text{ A}$. Latihan: Hitung $L_b$ jika $f_s$ dinaikkan ke 100 kHz (jawaban: $320{,}5\,\mu\text{H}$).</p>
  <h4>Batas Cakupan</h4><p>Rumus desain untuk CCM satu fasa; induktor interleaved dua fasa diulas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi perancangan inti magnetik Bab 13; merujuk Infineon (2013) hlm. 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $L_b$ pada tegangan nominal 230 Vrms sehingga pada jala rendah 85 Vrms riak arus melonjak dan induktor jenuh.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan MOSFET Daya: Rating Tegangan, Arus, dan Rugi</h3></summary>
  <p><strong>Catatan:</strong> Memilih sakelar MOSFET Si super-junction 600–650 V atau GaN/SiC dengan rugi minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus RMS, rugi konduksi, dan rugi switching turn-on/turn-off MOSFET menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Tegangan blok 600–650 V (margin untuk lonjakan 400 V bus); trade-off $R_{\mathrm{ds(on)}}$ vs kapasitansi keluaran $C_{\mathrm{oss}}$ dan muatan gate $Q_g$; perhitungan panas pada suhu junction $T_j = 125^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus RMS MOSFET CCM (pendekatan klasik): $I_{Q,\mathrm{rms}} = \frac{P_o}{\eta V_{\mathrm{in,min}}} \sqrt{1 - \frac{8\sqrt{2} V_{\mathrm{in,min}}}{3\pi V_o}}$. Rugi konduksi: $P_{\mathrm{cond}} = I_{Q,\mathrm{rms}}^2 R_{\mathrm{ds(on)}}(T_j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{Q,\mathrm{rms}}$ pada $V_{\mathrm{in,min}}$, (2) kalikan $R_{\mathrm{ds(on)}}(25^\circ\text{C})$ dengan faktor suhu ~1,8–2,2 untuk Si MOSFET, (3) tambahkan rugi switching $P_{\mathrm{sw}} \approx \frac{1}{2} V_o I_{\mathrm{in,avg}} (t_r + t_f) f_s + \frac{1}{2} C_{\mathrm{oss}} V_o^2 f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh 500 W ($I_{\mathrm{in,rms}} = 6{,}19\text{ A}$, $V_{\mathrm{in,min}} = 85\text{ V}$, $V_o = 400\text{ V}$): $I_{Q,\mathrm{rms}} = 6{,}19 \sqrt{1 - \frac{8\cdot 1{,}414\cdot 85}{3\pi \cdot 400}} = 6{,}19 \sqrt{0{,}745} = 5{,}34\text{ A}$. Jika $R_{\mathrm{ds(on)}}(100^\circ\text{C}) = 0{,}15\,\Omega$, $P_{\mathrm{cond}} = 4{,}28\text{ W}$. Latihan: Hitung $I_{Q,\mathrm{rms}}$ pada 230 Vrms (jawaban: $1{,}27\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan rugi MOSFET Si; kehilangan pemulihan balik dioda dihitung pada Subbab 8C.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan desain heatsink Bab 14 dan efisiensi konverter.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $R_{\mathrm{ds(on)}}$ datasheet pada $25^\circ\text{C}$ sehingga meremehkan rugi panas hampir separuhnya pada beban penuh.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Dioda Boost: Ultra-Fast Si versus SiC Schottky</h3></summary>
  <p><strong>Catatan:</strong> Menekan rugi *reverse recovery* ($Q_{rr}$) yang menjadi musuh utama CCM hard-switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus rata-rata, arus RMS, dan kontribusi rugi dioda boost menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Perbedaan mendasar muatan pemulihan balik $Q_{rr}$ pada dioda Si PN versus arus kapasitif $Q_c$ sangat kecil pada SiC Schottky; rating tegangan 600–650 V; rating *surge current* saat penyalaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata dioda boost: $I_{D,\mathrm{avg}} = \frac{P_o}{V_o}$. Rugi konduksi: $P_D = V_F I_{D,\mathrm{avg}} + I_{D,\mathrm{rms}}^2 R_d$. Tambahan rugi di MOSFET akibat $Q_{rr}$: $P_{rr} \approx Q_{rr} V_o f_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{D,\mathrm{avg}}$, (2) estimasi $P_{rr}$ pada $f_s = 65$–$100\text{ kHz}$, (3) pilih SiC Schottky bila $P_{rr}$ pada dioda Si melebihi ~2–3 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 500 W, $V_o = 400\text{ V}$: $I_{D,\mathrm{avg}} = 1{,}25\text{ A}$. Jika $V_F = 1{,}5\text{ V}$, rugi konduksi sekitar $1{,}88\text{ W}$. Dioda Si fast dengan $Q_{rr} = 100\text{ nC}$ pada 100 kHz menimbulkan $P_{rr} = 100\times 10^{-9} \cdot 400 \cdot 10^5 = 4{,}0\text{ W}$ pada MOSFET, sedangkan SiC Schottky ($Q_c \approx 20\text{ nC}$) memangkasnya menjadi $\sim 0{,}8\text{ W}$! Latihan: Berapa penghematan daya $P_{rr}$ pada 65 kHz? (jawaban: $2{,}08\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya dioda boost utama; dioda *bypass* pre-charge dibahas pada Subbab 8D.</p>
  <h4>Keterkaitan</h4><p>Menentukan efisiensi total dan suhu heatsink pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dioda boost tanpa dioda *bypass* paralel ke keluaran saat arus inrush tinggi, sehingga dioda boost bertegangan jatuh besar rusak saat start-up.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Dioda Input, Bypass Inrush, dan Kapasitor Bulk</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan dimensi komponen pasif utama di depan dan belakang tahap boost.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi jembatan dioda input, fungsi dioda *inrush bypass*, dan arus riak RMS total pada kapasitor bulk berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Rugi konduksi dua dioda seri pada jembatan ($\approx 1{,}6$–$2{,}0\text{ V}$ total); dioda bypass ($D_{\mathrm{bypass}}$) mengalirkan arus pengisian awal langsung dari jembatan ke $C_o$; pemisahan arus riak $2f_1$ dan frekuensi tinggi $f_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi jembatan dioda: $P_{\mathrm{br}} \approx 2 V_F I_{\mathrm{in,avg}}$, dengan $I_{\mathrm{in,avg}} = \frac{2\sqrt{2}}{\pi} I_{\mathrm{in,rms}}$. Arus riak RMS kapasitor bulk: $I_{C,\mathrm{rms}} = \sqrt{I_{D,\mathrm{rms}}^2 - I_{D,\mathrm{avg}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $P_{\mathrm{br}}$ pada $V_{\mathrm{in,min}}$ (terburuk), (2) pasang $D_{\mathrm{bypass}}$ (misal 1N5408/S3M) dari input rectifikasi ke $+V_o$, (3) verifikasi $I_{C,\mathrm{rms}}$ pada frekuensi rendah dan tinggi terhadap spesifikasi kapasitor 450 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 500 W, $V_{\mathrm{in,min}} = 85\text{ V}$, $I_{\mathrm{in,rms}} = 6{,}19\text{ A}$, $I_{\mathrm{in,avg}} = 5{,}57\text{ A}$. Dengan $V_F = 0{,}85\text{ V}$ per dioda, $P_{\mathrm{br}} = 2 \cdot 0{,}85 \cdot 5{,}57 = 9{,}47\text{ W}$ (ini alasan mengapa efisiensi boost konvensional sulit menembus 97% pada low-line!). Latihan: Hitung $P_{\mathrm{br}}$ pada 230 Vrms (jawaban: $3{,}50\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Rugi jembatan konvensional; cara menghilangkannya lewat *bridgeless totem-pole* dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi utama Bab 12 (Bridgeless PFC) dan manajemen umur kapasitor Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor bulk 400 V tepat pada bus $V_o = 400\text{ V}$ tanpa margin untuk lonjakan OVP (420–430 V); wajib memakai rating 450 V.</p>
  </details>
  <details>
  <summary><h3>E. Resistor Sensor Arus ($R_{\mathrm{sense}}$) dan Sirkuit Pembagi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian penginderaan yang akurat dengan rugi daya rendah dan kebal derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $R_{\mathrm{sense}}$, daya ratingnya, dan pembagi tegangan $V_{\mathrm{sense}}$ berdasarkan TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Peletakan $R_{\mathrm{sense}}$ di jalur balik (bukan di sumber MOSFET) untuk arus rata-rata; batas tegangan pin ISENSE (misal $-0{,}35\text{ V}$ pada UCC28180); resistansi rendah induktansi; proteksi OVP pada pembagi $V_{\mathrm{sense}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai resistor sensor: $R_{\mathrm{sense}} = \frac{|V_{\mathrm{ISENSE,lim}}|}{I_{L,\mathrm{pk,ov}}}$. Rugi panas: $P_{R_s} = I_{\mathrm{in,rms}}^2 R_{\mathrm{sense}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan batas arus proteksi $I_{L,\mathrm{pk,ov}} \approx 1{,}25 \times I_{L,\mathrm{pk}}$, (2) hitung $R_{\mathrm{sense}}$, (3) pilih resistor shunt metal strip/non-induktif dengan rating daya $2\times$ disipasi terburuk, (4) rancang pembagi tegangan $V_{\mathrm{sense}}$ dengan arus minimal $100\,\mu\text{A}$–$1\text{ mA}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $I_{L,\mathrm{pk}} = 10{,}06\text{ A}$, pilih batas proteksi $12{,}5\text{ A}$. Jika IC memiliki ambang $|V_{\mathrm{ISENSE}}| = 0{,}35\text{ V}$, maka $R_{\mathrm{sense}} = 0{,}35/12{,}5 = 28\text{ m}\Omega$ (pilih 25 m$\Omega$). Pada $I_{\mathrm{in,rms}} = 6{,}19\text{ A}$, $P_{R_s} = 6{,}19^2 \cdot 0{,}025 = 0{,}96\text{ W}$ (pakai resistor 2–3 W). Latihan: Mengapa resistor pembagi tegangan atas 400 V sering dibagi menjadi 2–3 resistor seri? (jawaban: untuk memenuhi rating tegangan kerja per resistor dan jarak *creepage*).</p>
  <h4>Batas Cakupan</h4><p>Sensor arus resistif shunt; alternatif *current transformer* (CT) untuk daya tinggi dibahas pada Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Diteruskan langsung pada perancangan loop kontrol UCC28180 di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor shunt kawat lilit (*wirewound*) berinduktansi tinggi yang menimbulkan lonjakan tegangan palsu saat switching dan memicu *false tripping*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Strategi Kontrol PFC Aktif: Average Current Mode dan Loop Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur kendali klasik PFC CCM dua loop: loop arus dalam cepat (Average Current Mode Control, ACMC) dan loop tegangan luar lambat beserta kompensasi Bode.</p>
  <details>
  <summary><h3>A. Arsitektur Dua Loop: Loop Arus Dalam vs Loop Tegangan Luar</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan skala waktu antara pengaturan bentuk gelombang (kHz) dan regulasi tegangan bus (Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan blok diagram multiplier, kompensator arus, kompensator tegangan, dan feedforward tegangan jala berdasarkan Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Reference arus $i_{\mathrm{ref}}(t) = \frac{V_{\mathrm{ea}} \cdot |v_{\mathrm{in}}(t)|}{V_{\mathrm{rms}}^2}$; mengapa $f_{c,i} \gg 2f_1$ (tipikal $f_s/10$–$f_s/6$) sedangkan $f_{c,v} \ll 2f_1$ ($8$–$15\text{ Hz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi arus ideal: $i_{\mathrm{ref}}(t) = K_m \frac{v_{\mathrm{err}} \cdot v_{\mathrm{rec}}(t)}{V_{\mathrm{ff}}^2}$, di mana $V_{\mathrm{ff}}$ adalah tegangan feedforward proporsional terhadap $V_{\mathrm{rms}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan bandwidth loop arus cukup tinggi untuk melacak gelombang sinus terrectifikasi 100/120 Hz tanpa pergeseran fasa, (2) pastikan feedforward menstabilkan penguatan loop tegangan terhadap perubahan 85–265 Vrms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_s = 100\text{ kHz}$, frekuensi crossover loop arus dipilih $f_{c,i} \approx 8$–$12\text{ kHz}$ (jauh di atas 100 Hz namun minimal $8\times$ di bawah $f_s$), sedangkan loop tegangan $f_{c,v} \approx 10\text{ Hz}$. Latihan: Apa akibatnya bila tidak ada pembagi feedforward $V_{\mathrm{ff}}^2$ saat tegangan jala naik dari 85 V ke 265 V? (jawaban: penguatan loop tegangan melonjak $(265/85)^2 = 9{,}7\times$, berisiko tidak stabil atau meningkatkan harmonisa).</p>
  <h4>Batas Cakupan</h4><p>Arsitektur analog/digital klasik ACMC; kendali digital modern DSP/MCU diulas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk Subbab 9B–9E dan Bab 10; merujuk Erickson &amp; Maksimović (2020) §18.4.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengendalikan arus PFC hanya dengan loop tegangan tunggal tanpa loop arus dalam sehingga arus tidak bisa dibatasi.</p>
  </details>
  <details>
  <summary><h3>B. Average Current Mode Control (ACMC) vs Peak Current Mode</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan kekebalan derau dan akurasi faktor daya ACMC dibanding Peak Current Mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan *slope compensation* dan distorsi puncak-ke-rata-rata antara kedua metode menurut TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Penguat kesalahan arus bermode transkonduktansi/op-amp dengan penguatan DC sangat tinggi; kekebalan terhadap lonjakan switching (*leading-edge spike*); tidak membutuhkan kompensasi kemiringan (*slope compensation*) eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan modulator PWM: $F_m = 1/V_{\mathrm{osc}}$. Fungsi alih daya dari duty cycle ke arus induktor (di atas $2f_1$): $G_{id}(s) \approx \frac{V_o}{s L_b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gunakan $G_{id}(s) = V_o/(s L_b)$ untuk merancang kompensator arus Tipe II, (2) periksa margin fasa $\ge 45^\circ$–$60^\circ$, (3) pastikan kemiringan turun keluaran kompensator tidak melampaui kemiringan gergaji osilator $V_{\mathrm{osc}} f_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $V_o = 400\text{ V}$, $L_b = 500\,\mu\text{H}$, di $f_{c,i} = 10\text{ kHz}$: $|G_{id}(10\text{ kHz})| = \frac{400}{2\pi \cdot 10^4 \cdot 5\times 10^{-4}} = 12{,}73\text{ A}$. Jika $R_s = 0{,}025\,\Omega$ dan $V_{\mathrm{osc}} = 2\text{ V}$, penguatan loop tanpa kompensator adalah $12{,}73 \cdot 0{,}025 / 2 = 0{,}159$. Latihan: Berapa penguatan kompensator arus yang dibutuhkan di 10 kHz untuk menyilangkan loop pada 0 dB? (jawaban: $1/0{,}159 = 6{,}29$, atau $+16{,}0\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis linier domain frekuensi loop arus dalam.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada contoh numerik Subbab 9C dan UCC28180 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan nol kompensator arus terlalu tinggi atau penguatan terlalu besar sehingga muncul osilasi sub-harmonik pada $f_s/2$.</p>
  </details>
  <details>
  <summary><h3>C. Desain Kompensator Arus Tipe II (Zero-Pole Placement)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai resistor dan kapasitor kompensasi ($R_z, C_z, C_p$) pada penguat arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kompensator arus Tipe II agar stabil dengan margin fasa $> 50^\circ$ menurut TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Penempatan kutub asal (integrator murni), zero $f_z \approx f_{c,i}/5$ hingga $f_{c,i}/3$ untuk mengangkat fasa, dan kutub frekuensi tinggi $f_p \approx f_s/2$ untuk meredam riak switching.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih kompensator Tipe II (op-amp): $G_{ci}(s) = \frac{1 + s R_z C_z}{s R_i (C_z + C_p)(1 + s R_z \frac{C_z C_p}{C_z + C_p})}$, dengan $f_z = \frac{1}{2\pi R_z C_z}$ dan $f_p \approx \frac{1}{2\pi R_z C_p}$ (bila $C_z \gg C_p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $f_{c,i} = 10\text{ kHz}$, (2) pilih $f_z = 2\text{ kHz}$ dan $f_p = 32\text{ kHz}$ (untuk $f_s = 65\text{ kHz}$), (3) hitung $R_z$ dari penguatan datar di $f_{c,i}$, lalu hitung $C_z$ dan $C_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan penguatan dibutuhkan $6{,}29$ di 10 kHz dengan $R_i = 10\text{ k}\Omega$: $R_z = 6{,}29 \cdot 10\text{ k}\Omega = 62{,}9\text{ k}\Omega$ (pilih $62\text{ k}\Omega$). Untuk $f_z = 2\text{ kHz}$, $C_z = \frac{1}{2\pi \cdot 62000 \cdot 2000} = 1{,}28\text{ nF}$ (pilih $1{,}2\text{ nF}$). Untuk $f_p = 32\text{ kHz}$, $C_p = \frac{1}{2\pi \cdot 62000 \cdot 32000} = 80\text{ pF}$ (pilih $82\text{ pF}$). Latihan: Hitung fasa boost pada 10 kHz (jawaban: $\arctan(10/2) - \arctan(10/32) = 78{,}7^\circ - 17{,}4^\circ = 61{,}3^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Kompensator op-amp klasik; kompensator OTA transkonduktansi memiliki rumus serupa berbasis $g_m$.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada simulasi SPICE Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kapasitor $C_p$ frekuensi tinggi sehingga riak arus switching ikut diperkuat dan memicu jitter PWM.</p>
  </details>
  <details>
  <summary><h3>D. Desain Kompensator Tegangan Lambat (Tipe I/II)</h3></summary>
  <p><strong>Catatan:</strong> Menstabilkan bus DC 400 V tanpa mencemari referensi arus dengan riak 100/120 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi crossover $f_{c,v}$ dan memastikan atenuasi riak $-20\text{ dB}$ pada 100 Hz menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Fungsi alih daya ke tegangan bus pada frekuensi rendah: $G_{vp}(s) = \frac{\Delta V_o(s)}{\Delta \tilde{p}(s)} \approx \frac{P_{\mathrm{in}}}{s C_o V_o}$ (dengan $\tilde{p} = P_{\mathrm{in}}/P_{\mathrm{in,nom}}$ perintah daya ternormalisasi tak berdimensi); penempatan $f_{c,v} \approx 8$–$15\text{ Hz}$; pemilihan kapasitor kompensasi non-elektrolitik film/keramik.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih pembagi tegangan: $H_v = V_{\mathrm{ref}}/V_o$. Atenuasi loop pada $2f_1$: $|T_v(2\omega_1)| \approx \frac{f_{c,v}}{2f_1}$ (bila respon integrator dominan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $f_{c,v} = 10\text{ Hz}$, (2) hitung $|G_{vp}(10\text{ Hz})|$, (3) rancang kompensator OTA/op-amp agar $|T_v(10\text{ Hz})| = 1$ dan $|T_v(100\text{ Hz})| \le 0{,}1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $P_o = 500\text{ W}$, $V_o = 400\text{ V}$, $C_o = 330\,\mu\text{F}$: $|G_{vp}(10\text{ Hz})| = \frac{500}{2\pi \cdot 10 \cdot 330\times 10^{-6} \cdot 400} = 60{,}3\text{ V}$ (per satuan perubahan daya ternormalisasi $\Delta\tilde{p}$). Dengan $f_{c,v} = 10\text{ Hz}$ dan kutub tambahan di 15–20 Hz, atenuasi pada 100 Hz dengan mudah menembus $-24\text{ dB}$ ($< 0{,}06$). Latihan: Hitung perkiraan $|T_v|$ pada 100 Hz bila $f_{c,v}$ dinaikkan ke 30 Hz tanpa kutub tambahan (jawaban: ~0,3 atau $-10{,}5\text{ dB}$, terlalu tinggi).</p>
  <h4>Batas Cakupan</h4><p>Loop tegangan analog kontinu; teknik *dynamic OVP / fast transient* dijelaskan singkat.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kendali dua loop Bab 9 sebelum implementasi IC Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $f_{c,v}$ di atas 30 Hz demi respons cepat terhadap lonjakan beban tanpa menggunakan *sample-and-hold* atau notch filter, merusak THD arus.</p>
  </details>
  <details>
  <summary><h3>E. Feedforward Tegangan Jala, Dynamic Response, dan Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menangani transien beban mendadak, *brown-out*, dan lonjakan tegangan jala (*surge*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran *enhanced dynamic response* (EDR) dan proteksi OVP/UVP pada kontroler PFC modern berdasarkan TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Kelebihan tegangan (*overshoot*) saat beban tiba-tiba hilang dari 100% ke 0% akibat loop tegangan lambat; mekanisme *window comparator* yang langsung mempercepat penurunan duty; batas *brown-out*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan tegangan akibat energi sisa induktor atau respons lambat: $\Delta V_{\mathrm{ov}} \approx \frac{\Delta P \cdot \Delta t}{C_o V_o}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan ambang OVP (misal 107–109% dari $V_o$, ~428–436 V untuk bus 400 V), (2) tetapkan histeresis mati-nyala OVP (misal kembali aktif di 102% = 408 V), (3) aktifkan proteksi *brown-out* di sekitar 70–75 Vrms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk bus 400 V dengan UCC28180, ambang OVP aktif pada 109% ($436\text{ V}$) dan kembali normal pada 102% ($408\text{ V}$). Bila beban 500 W lepas mendadak dan loop lambat butuh 15 ms memutus PWM, energi $7{,}5\text{ J}$ pada $C_o = 330\,\mu\text{F}$ akan menaikkan tegangan menjadi $\sqrt{400^2 + 2\cdot 7{,}5 / 330\times 10^{-6}} = 453\text{ V}$ jika tidak ada EDR/OVP cepat! Latihan: Mengapa fitur OVP perangkat keras wajib independen dari loop tegangan? (jawaban: untuk mencegah ledakan kapasitor 450 V saat umpan balik $V_{\mathrm{sense}}$ terbuka/putus).</p>
  <h4>Batas Cakupan</h4><p>Fitur proteksi internal controller PFC; proteksi *surge* varistor MOV dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan dalam skematik aplikasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan loop tegangan lambat semata untuk menahan *overshoot* saat lepas beban penuh sehingga kapasitor 450 V mengalami tegangan lebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Implementasi IC Kontroler PFC: UCC28180, UCC28070, dan Komparasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan praktis menggunakan IC kontroler PFC standar industri, berfokus pada UCC28180 (8-pin tanpa line-sensing) dan UCC28070 (interleaved 2-fasa), berdasarkan datasheet resmi Texas Instruments.</p>
  <details>
  <summary><h3>A. Arsitektur UCC28180: CCM 8-Pin Tanpa Line Sensing</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cara IC modern menyederhanakan BOM dengan menghilangkan pembagi tegangan AC input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi ke-8 pin UCC28180 dan mekanisme rekonstruksi resistansi emulasi internal menurut TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Pin 1 GND, 2 ICOMP, 3 ISENSE, 4 FREQ, 5 VCOMP, 6 VSENSE, 7 VCC, 8 GATE; rentang frekuensi terprogram 18 kHz–250 kHz; *duty cycle* maks 96%; driver push-pull 2,0 A sink / 1,5 A source.</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan frekuensi switching UCC28180 memakai satu resistor $R_{\mathrm{FREQ}}$ pada pin 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) tetapkan $f_s$ (misal 65 kHz atau 100 kHz) dan pasang $R_{\mathrm{FREQ}}$, (2) sambungkan $R_{\mathrm{sense}}$ ke ISENSE dengan filter RC kecil, (3) hubungkan pembagi tegangan $V_o$ ke VSENSE ($V_{\mathrm{ref}} = 5{,}0\text{ V}$ tipikal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan UCC28180 dalam paket SOIC-8 menghemat 4–6 resistor tegangan tinggi serta kapasitor filter pada jalur *line sensing* AC dibanding kontroler generasi lama (seperti UC3854), sambil mempertahankan PF $> 0{,}99$ dan THD $< 5\%$. Latihan: Apa fungsi mode *burst* pada UCC28180? (jawaban: mematikan sementara switching pada beban nol untuk mencegah bus DC naik melewati OVP).</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan datasheet resmi TI SLUSBQ5D (2016); periksa revisi terbaru pabrikan untuk desain produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan tahap daya Bab 8 dan kompensasi Bab 9 ke IC nyata.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur kembali pin GND daya dan GND sinyal menyatu di jalur arus switching besar sehingga mengganggu pengukuran ISENSE (-0,35 V).</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Langkah-demi-Langkah Desain UCC28180 (500 W)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh utuh penyambungan nilai komponen eksternal UCC28180.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $R_{\mathrm{sense}}$, pembagi $V_{\mathrm{sense}}$, resistor gate $R_g$, dan jaringan start-up $V_{CC}$ berdasarkan TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Kapasitor decoupling $V_{CC}$ ($0{,}1\,\mu\text{F}$ + $10$–$22\,\mu\text{F}$); UVLO dan arus start-up rendah ($< 75\,\mu\text{A}$); lilitan bantu (*auxiliary winding*) pada induktor boost untuk pasokan $V_{CC}$ 15 V.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus pembagi tegangan $V_{\mathrm{sense}}$: $I_{\mathrm{div}} = V_o / (R_{\mathrm{top}} + R_{\mathrm{bot}})$. Rasio: $R_{\mathrm{bot}} = R_{\mathrm{top}} \frac{V_{\mathrm{ref}}}{V_o - V_{\mathrm{ref}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $R_{\mathrm{top}} = 3 \times 1{,}0\text{ M}\Omega = 3{,}0\text{ M}\Omega$, (2) untuk $V_o = 400\text{ V}$ dan $V_{\mathrm{ref}} = 5{,}0\text{ V}$, hitung $R_{\mathrm{bot}} = 3{,}0\times 10^6 \cdot \frac{5}{395} = 37{,}97\text{ k}\Omega$, (3) pasang resistor gate $R_g = 4{,}7$–$15\,\Omega$ dengan dioda anti-paralel untuk turn-off cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Disipasi pada tiga resistor $1{,}0\text{ M}\Omega$ seri adalah $400^2 / 3\times 10^6 = 53{,}3\text{ mW}$ (hanya $17{,}8\text{ mW}$ per resistor, sangat dingin dan hemat standby). Lilitan bantu $N_{\mathrm{aux}}$ dihitung terhadap tegangan bus dan jatuh dioda untuk memberi 14–16 V pada $V_{CC}$. Latihan: Bila arus konsumsi IC saat switching 10 mA pada 15 V, berapa daya rugi suplai $V_{CC}$? (jawaban: 0,15 W).</p>
  <h4>Batas Cakupan</h4><p>Spesifik untuk famili UCC28180; varian IC pabrikan lain memiliki ambang $V_{\mathrm{ref}}$ dan $V_{\mathrm{ISENSE}}$ berbeda.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan skematik untuk verifikasi simulasi Bab 15 dan layout PCB Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan resistor pull-down gate-source (10 k$\Omega$) sehingga MOSFET berisiko menyala tidak sengaja saat IC belum terdaya.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur UCC28070: Kontroler Interleaved Two-Phase</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan arsitektur dua fasa tergeser $180^\circ$ untuk daya 300 W hingga beberapa kilowatt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fitur *current synthesizer*, *frequency dithering*, dan pembatalan riak arus pada UCC28070 berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Pengurangan arus riak input dan kapasitor bulk akibat superposisi $180^\circ$; penggunaan dua induktor kecil ($L_1, L_2$); peredaman EMI terkonduksi lewat modulasi frekuensi (*dithering*).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pengurangan riak arus input (dua fasa $180^\circ$): $K_{\mathrm{cancel}}(D) = \frac{1 - 2D}{1 - D}$ untuk $D < 0{,}5$, dan $\frac{2D - 1}{D}$ untuk $D > 0{,}5$. Riak tepat **nol** saat $D = 0{,}5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) bagi daya total $P_o$ rata ke dua fasa ($P_o/2$ per fasa), (2) gunakan sensor *current transformer* (CT) per fasa sesuai SLUA479B, (3) atur resistor $R_{\mathrm{SYNTH}}$ sesuai induktansi $L_B$ dan rasio CT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada TI SLUA479B (300 W, dua fasa), digunakan dua induktor $140\,\mu\text{H}$ (CTX16-18060). Saat $D = 0{,}5$ ($V_{\mathrm{in}} = 200\text{ V}$, $V_o = 400\text{ V}$), riak arus kedua induktor saling meniadakan total di titik penjumlahan input, sehingga filter EMI diferensial jauh lebih kecil! Latihan: Berapa nilai $K_{\mathrm{cancel}}$ saat $D = 0{,}25$? (jawaban: $0{,}5 / 0{,}75 = 0{,}667$).</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan TI SLUA479B (2010) dan SLUA517 (2009); detail layout CT dijelaskan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 11 (Interleaved PFC) dan Bab 12 (Bridgeless PFC).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu sensor arus bersama untuk kedua fasa tanpa keseimbangan arus (*current sharing*) sehingga satu fasa menanggung beban lebih besar dan panas.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Kontroler PFC Analog Populer (CCM & CrCM)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan referensi pemilihan cepat antara beberapa IC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan UCC28180, UCC28070, L6562/L6563 (CrCM), dan FAN7930 berdasarkan spesifikasi pabrikan (2010–2016).</p>
  <h4>Poin bahasan</h4><p>Mode konduksi, jumlah pin, dukungan *line sensing*, frekuensi switching, proteksi, dan daya sasaran tipikal masing-masing IC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan berdasarkan rentang daya dan kebutuhan topologi: 1-fasa CCM (UCC28180), 2-fasa interleaved CCM (UCC28070), 1-fasa CrCM (L6562/UCC28056).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cocokkan mode konduksi dari Bab 7, (2) periksa jumlah pin &amp; ukuran PCB, (3) pastikan ketersediaan dokumentasi desain referensi resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk adaptor laptop/TV 100 W berbiaya ketat, kontroler CrCM 8-pin adalah pilihan optimal; untuk PSU server 1,5 kW, interleaved CCM dua fasa (UCC28070) atau DSP totem-pole menjadi standar industri. Latihan: Mengapa *current synthesizer* pada UCC28070 bermanfaat untuk mode *bridgeless*? (jawaban: menyederhanakan sensor arus karena jalur ground kedua fasa tidak selalu terhubung saat siklus berganti).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman firmware MCU C2000 secara baris per baris.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk eksplorasi topologi efisiensi tinggi Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan IC CrCM untuk desain CCM tanpa memeriksa apakah arsitektur deteksi zero-current internalnya bisa dinonaktifkan.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Start-Up, Lilitan Bantu, dan Proteksi Brown-Out</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pengoperasian andal saat transisi nyala/mati dan kondisi jala tidak normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian suplai daya $V_{CC}$ dan mendeteksi tegangan rendah input untuk mencegah arus berlebih menurut TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Resistor *bleed* start-up daya kecil; pemakaian lilitan bantu (*aux winding*) dari induktor boost; proteksi *brown-out* (UVLO AC) agar MOSFET tidak bekerja melampaui batas arus pada jala 60 Vrms.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengisian kapasitor $V_{CC}$ saat start-up: $t_{\mathrm{start}} \approx \frac{C_{\mathrm{VCC}} V_{\mathrm{UVLO,on}}}{I_{\mathrm{chg}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih resistor start-up agar $I_{\mathrm{chg}} \gg I_{\mathrm{start,max}}$ ($75\,\mu\text{A}$ pada UCC28180), (2) verifikasi rugi standby resistor start-up, (3) atur rasio $N_{\mathrm{aux}}/N_b$ sehingga $V_{CC}$ stabil di 14–16 V sepanjang beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_{\mathrm{in}} = 230\text{ V}_{\mathrm{rms}}$, tiga resistor start-up memberi $I_{\mathrm{chg}} = 0{,}5\text{ mA}$ rata-rata. Untuk $C_{\mathrm{VCC}} = 22\,\mu\text{F}$ dan $V_{\mathrm{UVLO,on}} = 12\text{ V}$, waktu start-up $\approx 0{,}53\text{ s}$. Latihan: Apa yang terjadi jika lilitan bantu salah polaritas? (jawaban: $V_{CC}$ tidak terisi, menyebabkan kondisi *hiccup* berulang).</p>
  <h4>Batas Cakupan</h4><p>Rangkaian suplai IC PFC dasar; topologi *bias flyback* terpisah dipakai pada PSU server daya besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi implementasi skematik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan puncak *aux winding* saat jala 265 Vrms sehingga $V_{CC}$ melebihi rating absolut IC (misal 20–25 V) tanpa dioda Zener pembatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Interleaved Boost PFC Dua Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik interleaving dua fasa tergeser 180° untuk meningkatkan kepadatan daya, menekan riak arus input/output, dan membagi disipasi termal di atas 300 W hingga beberapa kilowatt.</p>
  <details>
  <summary><h3>A. Prinsip Pergeseran Fasa 180° dan Pembatalan Riak Arus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis bagaimana dua fasa paralel saling meniadakan komponen riak fundamental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan faktor pembatalan riak $K(D)$ terhadap rasio kerja $D$ untuk PFC dua fasa menurut TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Frekuensi riak efektif pada input dan kapasitor bulk menjadi $2 f_s$; penurunan ukuran filter EMI diferensial; titik pembatalan sempurna pada $D = 0{,}5$ ($V_{\mathrm{in}} = V_o/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio riak input total terhadap satu fasa: $K(D) = \frac{1 - 2D}{1 - D}$ ($D \le 0{,}5$) dan $\frac{2D - 1}{D}$ ($D > 0{,}5$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $D(t) = 1 - \frac{|v_{\mathrm{in}}(t)|}{V_o}$ di sepanjang setengah siklus, (2) plot $\Delta I_{\mathrm{in}}(t)$, (3) ukur pengurangan ukuran kapasitor X/induktor EMI dibanding satu fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bus $V_o = 400\text{ V}$, pembatalan riak maksimum terjadi tepat pada $|v_{\mathrm{in}}| = 200\text{ V}$. Bahkan pada $D = 0{,}35$ ($|v_{\mathrm{in}}| = 260\text{ V}$), riak input tereduksi hingga $K(0{,}35) = 0{,}30/0{,}65 = 0{,}462$ (kurang dari setengah satu fasa!). Latihan: Hitung $K(D)$ pada $D = 0{,}75$ (jawaban: 0,667).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada 2 fasa ($180^\circ$); prinsip yang sama diperluas ke 3 fasa ($120^\circ$) untuk sistem $> 3\text{ kW}$.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan UCC28070 dari Subbab 10C; merujuk TI SLUA479B (2010) §3.</p>
  <h4>Kesalahan umum</h4><p>Mengira interleaving juga menghapus kebutuhan akan kapasitor bulk frekuensi rendah 100/120 Hz; kapasitor bulk tetap wajib untuk daya pulsa $2f_1$.</p>
  </details>
  <details>
  <summary><h3>B. Pengurangan Arus Riak Kapasitor Bulk ($I_{C,\mathrm{rms}}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan stres pemanasan ESR pada kapasitor output akibat interleaving.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arus riak frekuensi tinggi $I_{C,\mathrm{rms}}$ antara satu fasa dan dua fasa menurut TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Daya output terbagi ke dua dioda yang bergantian menyalurkan pulsa arus; penurunan signifikan rugi ESR ($I^2 \cdot \mathrm{ESR}$); perpanjangan umur pakai kapasitor elektrolitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena frekuensi riak menjadi $2 f_s$ dan amplitudo arus pulsa terbagi dua, arus riak frekuensi tinggi RMS berkurang sekitar 30–50% bergantung pada $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{C,\mathrm{rms,HF}}$ untuk desain 1 fasa, (2) hitung ulang untuk superposisi 2 fasa pada $V_{\mathrm{in,min}}$ dan $V_{\mathrm{in,nom}}$, (3) evaluasi pengurangan jumlah kapasitor paralel yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PSU server 1200 W, interleaving 2 fasa menurunkan disipasi ESR kapasitor bulk frekuensi tinggi lebih dari 40%, memungkinkan penggunaan 2 buah kapasitor $330\,\mu\text{F}$ alih-alih 3 buah paralel untuk batas suhu yang sama. Latihan: Mengapa komponen arus riak 100 Hz pada $C_o$ tidak berubah akibat interleaving? (jawaban: karena kedua fasa bersama tetap menarik daya aktif sinus yang sama pada $2f_1$).</p>
  <h4>Batas Cakupan</h4><p>Analisis pengurangan riak kapasitor sisi output.</p>
  <h4>Keterkaitan</h4><p>Menunjang desain manajemen termal kapasitor Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi nilai kapasitansi ($\mu$F) hanya karena arus riak HF turun, padahal kriteria *hold-up time* tetap menuntut nilai $\mu$F yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Desain Induktor dan Sensor Arus (*Current Transformer*) per Fasa</h3></summary>
  <p><strong>Catatan:</strong> Merancang dua induktor identik dan sensor CT bebas rugi daya besar pada daya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio lilitan CT ($N_{\mathrm{CT}}$), resistor beban (*burden*), dan resistor reset CT berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Mengapa CT lebih efisien dari shunt pada arus $> 10\text{ A}$; keharusan reset fluks CT selama waktu mati ($t_{\mathrm{off}}$) agar tidak jenuh; toleransi induktansi $\pm 5\%$ antar fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sinyal pada resistor burden: $V_{\mathrm{CT}} = \frac{I_{\mathrm{MOS,pk}}}{N_{\mathrm{CT}}} R_{\mathrm{burden}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pilih CT dengan rasio $1:100$ atau $1:50$, (2) pasang dioda penyearah dan resistor reset cepat, (3) letakkan CT di jalur drain/source MOSFET dan sintesiskan arus turun di UCC28070.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk arus puncak per fasa $10\text{ A}$, CT $1:100$ mengalirkan $0{,}1\text{ A}$ ke $R_{\mathrm{burden}} = 10\,\Omega$ menghasilkan $1{,}0\text{ V}$, dengan rugi beban hanya $\sim 0{,}05\text{ W}$ dibanding shunt resistif yang membuang $> 1\text{ W}$! Latihan: Apa dampak jika fasa 1 memakai induktor $140\,\mu\text{H}$ dan fasa 2 memakai $190\,\mu\text{H}$ pada kontrol terpisah? (jawaban: perbedaan riak dan suhu operasi yang timpang).</p>
  <h4>Batas Cakupan</h4><p>Implementasi CT pada CCM interleaved; sensor shunt terintegrasi juga dipakai pada daya $< 500\text{ W}$.</p>
  <h4>Keterkaitan</h4><p>Mendukung konstruksi magnetik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan rangkaian reset fluks CT sehingga inti CT jenuh setelah beberapa siklus dan kehilangan perlindungan arus puncak.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Distribusi Termal dan Keseimbangan Arus</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kedua fasa membagi beban daya 50%/50% secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek ketidakseimbangan impedansi PCB, offset penguat arus, dan penyebaran panas di heatsink berdasarkan Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Pengurangan titik panas lokal (*hotspot*) karena dua MOSFET dan dua dioda menyebarkan panas di area lebih luas; toleransi offset $\pm 5\%$ antar fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakseimbangan arus relatif: $\Delta I_{\%} = \frac{|I_1 - I_2|}{(I_1 + I_2)/2} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) samakan panjang jalur PCB (simetri cermin) untuk kedua fasa, (2) gunakan sensor arus dan penguat dengan toleransi offset ketat ($< 2\text{ mV}$), (3) ukur suhu tiap induktor dan MOSFET dengan kamera termal saat beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konverter 2 kW dengan efisiensi 96% (rugi 80 W), pembagian dua fasa memangkas disipasi lokal per sakelar dari ~20 W menjadi ~10 W sehingga memungkinkan penggunaan heatsink ekstrusi standar tanpa pipa panas (*heatpipe*). Latihan: Mengapa *interleaved* CrCM membutuhkan sinkronisasi fasa aktif? (jawaban: karena frekuensi switching berubah-ubah sepanjang siklus jala).</p>
  <h4>Batas Cakupan</h4><p>Konsep praktis layout dan termal dua fasa.</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada Bab 14 (Termal) dan Bab 16 (Layout PCB).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan komponen fasa A dan fasa B saling berhimpitan tanpa jarak alir udara sehingga panas keduanya tetap terakumulasi di satu titik.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Beban Ringan: *Phase Shedding*</h3></summary>
  <p><strong>Catatan:</strong> Menonaktifkan satu fasa saat beban ringan untuk menjaga efisiensi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ambang batas perpindahan 2-fasa ke 1-fasa dan manfaatnya pada standar efisiensi 80 PLUS berdasarkan referensi TI (2010).</p>
  <h4>Poin bahasan</h4><p>Pada beban $< 20$–$30\%$, rugi switching dan rugi inti dua fasa melebihi penghematan rugi konduksi; mematikan satu fasa (*phase shedding*) memotong rugi tetap hingga separuhnya; histeresis agar tidak berosilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik impas: daya ketika $P_{\mathrm{loss,1\phi}}(P_o) = P_{\mathrm{loss,2\phi}}(P_o)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) plot kurva rugi total 1 fasa vs 2 fasa terhadap beban, (2) tentukan ambang turun (misal 25%) dan ambang naik (misal 35%) untuk histeresis, (3) pastikan fasa yang tersisa mampu menampung arus transien seketika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PSU server 1200 W memiliki rugi tetap gate/switching/inti per fasa sebesar 3,5 W. Pada beban 10% (120 W), mematikan 1 fasa langsung menghemat 3,5 W sehingga efisiensi melonjak dari 92,0% ke 94,5%. Latihan: Mengapa histeresis 10% penting pada *phase shedding*? (jawaban: mencegah fasa hidup-mati berulang kali di sekitar titik ambang).</p>
  <h4>Batas Cakupan</h4><p>Fitur optimasi efisiensi beban ringan pada konverter multi-fasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan desain efisiensi tinggi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *phase shedding* tanpa memastikan transien arus ketika fasa kedua menyala kembali tidak menimbulkan kedipan arus input.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bridgeless dan Totem-Pole PFC Berbasis SiC/GaN</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lompatan efisiensi modern PFC aktif: menghilangkan jembatan dioda input untuk menembus efisiensi 98–99% menggunakan arsitektur semi-bridgeless dan totem-pole SiC/GaN.</p>
  <details>
  <summary><h3>A. Eliminasi Rugi Jembatan Dioda dan Perbandingan Arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas efisiensi PFC boost konvensional (~96,5% low-line) dan solusinya lewat bridgeless.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah komponen semikonduktor di jalur arus antara boost konvensional, dual-boost bridgeless, semi-bridgeless, dan totem-pole menurut TI SLUA517 (2009).</p>
  <h4>Poin bahasan</h4><p>Boost konvensional: 3 semikonduktor seri (2 dioda jembatan + 1 MOSFET/dioda boost); totem-pole: hanya 2 sakelar seri (1 sakelar cepat + 1 sakelar lambat 50/60 Hz); penghematan rugi 1–2%.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan rugi jembatan: $\Delta P \approx 2 V_F I_{\mathrm{in,avg}} - I_{\mathrm{in,rms}}^2 R_{\mathrm{ds(on),LF}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung rugi jembatan pada $V_{\mathrm{in,min}}$, (2) bandingkan terhadap rugi satu MOSFET sinkron frekuensi jala ($R_{\mathrm{ds(on)}}$ rendah), (3) evaluasi tambahan kerumitan EMI dan sensor arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konverter 2 kW, 230 Vrms ($I_{\mathrm{in,avg}} = 7{,}83\text{ A}$), rugi jembatan dioda ($2 \times 0{,}85\text{ V}$) mencapai $13{,}3\text{ W}$. Menggantinya dengan MOSFET $20\text{ m}\Omega$ ($I_{\mathrm{rms}} = 8{,}7\text{ A}$) memangkas rugi menjadi $1{,}5\text{ W}$ (efisiensi naik +0,6% di high-line dan hingga +1,8% di low-line!). Latihan: Mengapa TI SLUA517 mencatat kenaikan efisiensi 1–2% dengan bridgeless PFC? (jawaban: karena eliminasi rugi konduksi jembatan dioda input).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip bridgeless; perancangan digital penuh DSP C2000 diulas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 &amp; 11 dan terhubung ke aplikasi OBC EV pada Buku 23; merujuk TI SLUA517 (2009).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan *dual-boost bridgeless* paling sederhana tanpa dioda penjepit ground sehingga tegangan common-mode EMI melonjak ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Semi-Bridgeless PFC: Menekan Derau Common-Mode (CM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbaikan praktis pada bridgeless klasik lewat penambahan dua dioda pengembali lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jalur arus balik terikat ground dan implementasinya dengan UCC28070 menurut TI SLUA517 (2009).</p>
  <h4>Poin bahasan</h4><p>Dioda lambat $D_a, D_b$ menghubungkan saluran AC ke ground bus DC saat siklus masing-masing; menurunkan derau common-mode (CM) drastis mendekati level boost konvensional; memungkinkan sensor tegangan input sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi puncak terdokumentasi pada desain semi-bridgeless TI SLUA517: $96{,}1\%$ (meningkat 1–2% dibanding konvensional dengan kehilangan MOSFET hanya $5{,}18\text{ W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tempatkan dua induktor terpisah $L_1, L_2$ atau induktor terkopel, (2) tambahkan $D_a, D_b$ ke bus negatif, (3) terapkan *current synthesizer* atau sensor arus terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada semi-bridgeless TI SLUA517, kedua dioda lambat menjamin ground keluaran selalu terhubung ke salah satu jalur jala melalui dioda selama setengah siklus penuh, sehingga kapasitansi parasit heatsink ke ground tidak lagi disuntik tegangan gelombang kotak frekuensi tinggi. Latihan: Apa tantangan sensor arus pada semi-bridgeless? (jawaban: sebagian arus balik dapat mengalir melalui *body diode* MOSFET yang tidak sedang switching).</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan TI SLUA517 (2009); detail filter CM berada pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Alternatif lebih sederhana sebelum melangkah ke totem-pole SiC/GaN pada Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jalur arus balik melalui *body diode* MOSFET pasif sehingga pembacaan arus sensor menjadi meleset.</p>
  </details>
  <details>
  <summary><h3>C. Totem-Pole Bridgeless PFC dengan SiC dan GaN</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan topologi PFC paling efisien saat ini (>98,5%) untuk PSU server, telekom, dan EV OBC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa Si MOSFET gagal di mode CCM totem-pole dan mengapa SiC/GaN berhasil berdasarkan prinsip $Q_{rr}$.</p>
  <h4>Poin bahasan</h4><p>Lengan cepat (*fast leg*: 2 sakelar GaN/SiC pada 65–100 kHz) dan lengan lambat (*slow leg*: 2 Si MOSFET pada 50/60 Hz); hilangnya *reverse recovery* ($Q_{rr} \approx 0$ pada GaN, sangat rendah pada SiC); operasi dua arah intrinsik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi *body diode recovery*: $P_{rr} = Q_{rr} V_o f_s$. Pada Si MOSFET biasa ($Q_{rr}$ beberapa $\mu\text{C}$), $P_{rr}$ menyebabkan *shoot-through* fatal; pada GaN HEMT ($Q_{rr} = 0$) rugi ini lenyap total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gunakan GaN/SiC pada lengan cepat, (2) gunakan Si MOSFET $R_{\mathrm{ds(on)}}$ ultra-rendah pada lengan lambat, (3) wajibkan driver terisolasi dengan CMTI tinggi ($> 100\text{ kV}/\mu\text{s}$) dan waktu mati (*dead-time*) presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Totem-pole PFC 6,6 kW dengan SiC MOSFET untuk EV OBC (seperti desain referensi TI) mencapai efisiensi puncak $98{,}86\%$ dengan $\mathrm{PF} \ge 0{,}99$ dan harmonisa $< 2\%$. Latihan: Apa kelebihan tambahan totem-pole yang tidak dimiliki boost konvensional? (jawaban: kemampuan aliran daya dua arah intrinsik untuk aplikasi V2G/inverter).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kerja dan syarat semikonduktor; integrasi EV OBC mendalam ada di Buku 23. Sumber: TI SLUA517 (2009) Bridgeless PFC Pre-Regulator Design; TI TIDUE54B (2018).</p>
  <h4>Keterkaitan</h4><p>Mewakili puncak teknologi PFC aktif modern; terhubung langsung ke Bab 13 dan Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoperasikan totem-pole CCM dengan Silicon super-junction MOSFET biasa di lengan cepat yang langsung hancur akibat *reverse recovery*.</p>
  </details>
  <details>
  <summary><h3>D. Transisi Zero-Crossing dan Mitigasi Lonjakan Arus Totem-Pole</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi masalah lonjakan arus (*current spike*) saat polaritas tegangan AC berbalik arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sekuens *soft-start* PWM dan pematian sementara sakelar pada daerah $\pm 5^\circ$ sekitar zero-crossing.</p>
  <h4>Poin bahasan</h4><p>Saat tegangan jala berbalik, perubahan tiba-tiba tegangan bus pada *body diode* menghasilkan pulsa arus tinggi; strategi *zero-crossing blanking* dan *gradual duty ramp*; kontrol digital MCU/DSP.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi zona blanking tipikal: 200–500 $\mu\text{s}$ di sekitar zero-crossing (sekitar 1–3% setengah siklus 50 Hz) yang berdampak minimal pada THD total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) deteksi polaritas jala secara akurat lewat komparator cepat/PLL, (2) matikan sementara kedua lengan saat zero-crossing, (3) naikkan duty cycle secara bertahap pada lengan cepat sebelum mengaktifkan lengan lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan *soft PWM transition* selama $300\,\mu\text{s}$ di zero-crossing pada jala 50 Hz, lonjakan arus dapat ditekan dari $> 25\text{ A}$ menjadi $< 2\text{ A}$ sementara THD tetap terjaga di bawah 3%. Latihan: Apa akibatnya bila deteksi zero-crossing meleset 1 ms? (jawaban: hubung singkat transien melintasi lengan lambat dan lonjakan arus jala).</p>
  <h4>Batas Cakupan</h4><p>Konsep kontrol transisi polaritas totem-pole. Sumber: TI SLUA517 (2009); Erickson & Maksimović (2020), Ch. 18.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kendali totem-pole Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menukar status sakelar lengan lambat sebelum sakelar lengan cepat benar-benar dimatikan, memicu lonjakan arus merusak.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Digital PFC Menggunakan DSP/MCU</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pergeseran dari kontroler analog ke digital pada konverter daya berkinerja tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur interrupt ADC, compensator 2P2Z/3P3Z digital, dan keunggulan fleksibilitas komunikasi PMBus.</p>
  <h4>Poin bahasan</h4><p>Sampling tersinkronisasi di titik tengah PWM untuk menghindari derau switching; implementasi digital PI/PR; kemudahan *phase shedding*, proteksi adaptif, dan pemantauan suhu/daya waktu nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan beda kontroler 2P2Z digital: $u[n] = b_0 e[n] + b_1 e[n-1] + b_2 e[n-2] - a_1 u[n-1] - a_2 u[n-2]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan frekuensi sampling $f_{\mathrm{samp}} = f_s$ (misal 100 kHz), (2) diskretisasi kompensator domain-$s$ memakai transformasi bilinear (*Tustin*), (3) terapkan *anti-windup* pada keluaran kontroler.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah MCU kelas kontrol daya dengan resolusi PWM $< 150\text{ ps}$ mampu menjalankan dua loop arus, satu loop tegangan, PLL sinkronisasi jala, dan deteksi zero-crossing dalam satu chip tunggal sambil berkomunikasi lewat I2C/PMBus. Latihan: Mengapa sampling ADC selalu dipicu tepat di tengah pulsa PWM? (jawaban: karena saat itu tegangan dan arus sedang jauh dari tepi transisi switching sehingga bebas derau ringing).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan arsitektur kendali digital; detail pemrograman DSP berada pada rumpun Sistem Tertanam. Sumber: TI SLUA479B (2010); Erickson & Maksimović (2020), Ch. 18.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan topologi canggih Bab 11–12 sebelum masuk ke perancangan magnetik HF Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan sampling arus tanpa filter *anti-aliasing* atau di dekat tepi transisi sakelar sehingga hasil kontrol berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perancangan Induktor Frekuensi Tinggi PFC Aktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan desain induktor boost PFC aktif pada 65–150 kHz: pemilihan material serbuk besi vs ferit, perhitungan rugi inti Steinmetz, dan teknik lilitan kawat litz untuk menekan rugi AC.</p>
  <details>
  <summary><h3>A. Pemilihan Material Inti HF: Powder Cores versus Ferrite</h3></summary>
  <p><strong>Catatan:</strong> Memilih material inti optimal untuk kombinasi fluks bias DC besar dan riak AC tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik *soft saturation* inti Sendust/Kool M$\mu$/High Flux dengan *hard saturation* ferit ber-gap berdasarkan Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Inti serbuk (*powder core*) memiliki *distributed air gap* sehingga minim *fringing loss* dan saturasi lembut; inti ferit (PQ, ETD, RM) memiliki rugi inti sangat rendah di $> 100\text{ kHz}$ namun memerlukan *gap* mekanis presisi dan saturasi tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas fluks bias DC: $B_{\mathrm{dc}} \propto H_{\mathrm{dc}} = \frac{N I_{\mathrm{dc}}}{l_e}$. Ayunan fluks AC: $\Delta B = B_{\max} - B_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) jika menginginkan ukuran kompak dan ketahanan terhadap lonjakan arus (*soft saturation*), pilih Sendust/High Flux; (2) jika rugi inti minimum pada daya $> 1\text{ kW}$ dan frekuensi $> 100\text{ kHz}$ menjadi prioritas, pilih ferit PQ/ETD dengan *gap*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada desain Infineon (2013) untuk CCM Boost PFC (85–265 Vac, 400 V), digunakan inti toroid serbuk magnetik dengan $l_e = 98{,}4\text{ mm}$, $A_e = 207\text{ mm}^2$, $V_e = 20.600\text{ mm}^3$ untuk mencapai penurunan permeabilitas bertahap saat beban puncak. Latihan: Apa risiko menggunakan inti ferit tanpa margin arus puncak? (jawaban: *hard saturation* menyebabkan induktansi anjlok seketika di atas $0{,}35\text{ T}$ dan merusak MOSFET dalam satu siklus).</p>
  <h4>Batas Cakupan</h4><p>Desain inti frekuensi tinggi ($20$–$200\text{ kHz}$); inti baja silikon 50 Hz sudah dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spesifikasi $L_b$ dari Bab 8; merujuk Infineon (2013) §3.</p>
  <h4>Kesalahan umum</h4><p>Memilih inti ferit tepat pada batas saturasi $0{,}35\text{ T}$ di suhu ruang; saat suhu inti naik ke $100^\circ\text{C}$, $B_{\mathrm{sat}}$ ferit turun ke ~0,28–0,30 T.</p>
  </details>
  <details>
  <summary><h3>B. Model Kurva Permeabilitas Bias DC dan Perhitungan $N$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah lilitan inti toroid serbuk besi sambil memperhitungkan penurunan nilai $A_L$ oleh arus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan iterasi perhitungan $N$, gaya magnetik $H$, dan induktansi efektif $L(I)$ berdasarkan katalog pabrikan inti (2013).</p>
  <h4>Poin bahasan</h4><p>Penurunan permeabilitas (*roll-off*) akibat arus bias; verifikasi induktansi minimum pada $I_{\mathrm{pk}}$ tetap cukup agar riak arus terkendali; faktor koefisien $A_L$ (nH/lilit$^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi pada arus nol: $L_0 = A_L N^2$. Gaya magnetik: $H = \frac{0{,}4\pi N I}{l_e}$ (dalam Oersted, dengan $l_e$ dalam cm). Induktansi beban penuh: $L(I) = \%\mu(H) \cdot L_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung estimasi awal $N = \sqrt{L_b / (0{,}7 \cdot A_L)}$, (2) hitung $H_{\mathrm{pk}}$ pada arus puncak, (3) baca $\%\mu$ dari kurva *DC bias* inti, (4) ulangi hingga $L(I_{\mathrm{pk}}) \ge L_{\mathrm{min,target}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inti Sendust dengan $A_L = 135\text{ nH/lilit}^2$ dan $l_e = 9{,}84\text{ cm}$. Dengan $N = 68$ lilit, $L_0 = 624\,\mu\text{H}$. Pada $I = 8{,}75\text{ A}$, $H = \frac{0{,}4\pi \cdot 68 \cdot 8{,}75}{9{,}84} = 76{,}0\text{ Oe}$. Jika kurva datasheet memberi $\%\mu \approx 60\%$, maka $L_{\mathrm{eff}} = 374\,\mu\text{H}$ (perlu tambah lilitan jika target $500\,\mu\text{H}$). Latihan: Mengapa induktansi yang berayun naik pada zero-crossing menguntungkan PFC? (jawaban: menekan riak arus switching saat arus rata-rata sedang kecil).</p>
  <h4>Batas Cakupan</h4><p>Metode iterasi standar untuk *powder cores* (Sendust/Kool M$\mu$/MPP/High Flux).</p>
  <h4>Keterkaitan</h4><p>Diteruskan pada perhitungan rugi inti Steinmetz Subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menentukan $N$ hanya dari nilai $A_L$ tanpa memeriksa penurunan permeabilitas *DC bias* sehingga induktansi aktual turun separuhnya saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>C. Rugi Inti Steinmetz pada Eksitasi Frekuensi Ganda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panas yang dibangkitkan di dalam inti akibat ayunan fluks switching berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan Steinmetz untuk memperkirakan rugi inti rata-rata sepanjang setengah siklus jala menurut Erickson & Maksimović (2020) dan Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Rugi inti spesifik $P_v = k f_s^\alpha B_{\mathrm{ac}}^\beta$; fakta bahwa $B_{\mathrm{ac}}$ (setengah dari $\Delta B$) bervariasi terhadap sudut fasa $\theta$ mengikuti fungsi $\sin\theta(1 - \frac{\sqrt{2} V_{\mathrm{in}}}{V_o}\sin\theta)$; evaluasi di sudut terburuk ($D = 0{,}5$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ayunan fluks setengah puncak: $B_{\mathrm{ac}}(t) = \frac{\Delta B(t)}{2} = \frac{|v_{\mathrm{in}}(t)| D(t)}{2 N A_e f_s}$. Rugi inti total: $P_{\mathrm{core}} = V_e \cdot k f_s^\alpha B_{\mathrm{ac,eff}}^\beta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $B_{\mathrm{ac}}$ pada beberapa titik sudut $0^\circ$–$90^\circ$ (atau gunakan nilai maksimum pada $D = 0{,}5$), (2) masukkan ke kurva/persamaan Steinmetz pabrikan, (3) kalikan dengan volume inti $V_e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada inti $V_e = 20{,}6\text{ cm}^3$ dengan rugi spesifik $P_v = 120\text{ mW/cm}^3$ di titik ayunan efektif pada $f_s = 65\text{ kHz}$, rugi inti total $P_{\mathrm{core}} = 20{,}6 \times 0{,}12 = 2{,}47\text{ W}$. Latihan: Jika eksponen $\beta = 2{,}1$ dan $B_{\mathrm{ac}}$ turun 20%, berapa persen penurunan rugi inti? (jawaban: $1 - 0{,}8^{2{,}1} = 37{,}4\%$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Steinmetz terverifikasi untuk gelombang segitiga/trapesium PFC.</p>
  <h4>Keterkaitan</h4><p>Menentukan disipasi total induktor pada evaluasi termal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $B_{\mathrm{pk}}$ (termasuk bias DC) ke dalam rumus Steinmetz alih-alih $B_{\mathrm{ac}}$, menghasilkan angka rugi inti ratusan kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Efek Kulit (*Skin Effect*), Kedekatan (*Proximity*), dan Kawat Litz</h3></summary>
  <p><strong>Catatan:</strong> Menekan rugi tembaga AC yang meningkat tajam pada frekuensi switching 65–150 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman kulit tembaga $\delta$ dan memilih diameter untaian kawat litz atau foil yang tepat menurut Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Kedalaman kulit $\delta \propto 1/\sqrt{f_s}$; pemakaian kawat tunggal tebal memboroskan penampang bagian dalam; rugi *proximity* dari celah udara inti ferit yang memanaskan lilitan terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman kulit tembaga (pada $100^\circ\text{C}$): $\delta \approx \frac{75}{\sqrt{f_s}}\text{ mm}$ ($f_s$ dalam Hz), atau $\approx \frac{2{,}37}{\sqrt{f_s}}\text{ mm}$ ($f_s$ dalam kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\delta$ pada $f_s$, (2) pilih diameter untaian kawat tunggal/litz $d_s \le 2\delta$, (3) pada inti ferit ber-gap, jauhkan lilitan minimal $2 l_g$ dari celah udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_s = 100\text{ kHz}$ ($100^\circ\text{C}$), $\delta \approx 0{,}237\text{ mm}$. Menggunakan kawat tunggal diameter $1{,}2\text{ mm}$ akan memicu rugi AC tinggi pada komponen riak switching; menggunakan untaian litz $0{,}25\text{ mm}$ atau dua kawat paralel $0{,}45\text{ mm}$ menjaga $R_{\mathrm{ac}}/R_{\mathrm{dc}}$ mendekati 1. Latihan: Hitung $\delta$ pada $f_s = 65\text{ kHz}$ (jawaban: $0{,}294\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi desain lilitan praktis untuk frekuensi PFC standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13 menuju manajemen termal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggulung lilitan tembaga tepat di atas celah udara inti ferit sehingga fluks *fringing* memanaskan kawat hingga merusak enamel.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Kenaikan Suhu Induktor dan Uji Saturasi Lab</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keandalan magnetik baik secara perhitungan maupun pengujian osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan perhitungan suhu permukaan dan prosedur uji pulsa ganda/beban puncak untuk mendeteksi saturasi awal menurut Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Rumus empiris kenaikan suhu berdasarkan luas permukaan ($\Delta T = (P_{\mathrm{tot}}/A_{\mathrm{surf}})^{0{,}833}$); tanda-tanda visual saturasi pada arus induktor (ujung pulsa melengkung tajam ke atas).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi total induktor: $P_{\mathrm{tot}} = P_{\mathrm{Cu,dc}} + P_{\mathrm{Cu,ac}} + P_{\mathrm{core}}$. Target suhu maksimum inti/kawat biasanya $\le 105$–$120^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji lab: (1) amati arus induktor $I_L$ di tegangan input minimum ($85\text{ V}_{\mathrm{rms}}$) pada beban 100% dan 120%, (2) pastikan bentuk kemiringan naik $di/dt$ tetap linier, (3) ukur suhu lilitan setelah 1 jam kondisi tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika induktor memiliki $P_{\mathrm{Cu}} = 2{,}8\text{ W}$ dan $P_{\mathrm{core}} = 2{,}2\text{ W}$ ($P_{\mathrm{tot}} = 5{,}0\text{ W}$) pada suhu ruang $40^\circ\text{C}$ dengan resistansi termal $11^\circ\text{C/W}$, maka suhu permukaan mencapai $95^\circ\text{C}$ (aman di bawah batas kelas B $130^\circ\text{C}$). Latihan: Apa indikasi pasti saturasi pada layar osiloskop arus? (jawaban: kemiringan garis naik arus melengkung naik drastis di dekat puncak pulsa).</p>
  <h4>Batas Cakupan</h4><p>Metode verifikasi praktis sebelum produksi PCB.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan magnetik HF Bab 13 dan membuka Bab 14 (Termal).</p>
  <h4>Kesalahan umum</h4><p>Menguji induktor hanya selama 5 menit saat masih dingin sehingga gagal menangkap pelarian termal inti ferit saat suhu mencapai $100^\circ\text{C}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Manajemen Termal, Efisiensi, dan Umur Kapasitor Bulk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun anggaran disipasi panas seluruh komponen PFC, ukuran heatsink semikonduktor, dan kalkulasi umur pakai kapasitor elektrolitik berdasarkan hukum Arrhenius.</p>
  <details>
  <summary><h3>A. Anggaran Rugi Daya (*Loss Budget*) Lengkap pada PFC</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi seluruh sumber panas untuk menentukan efisiensi sistem dan kebutuhan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel neraca kerugian daya untuk desain contoh 500 W CCM berdasarkan Infineon (2013).</p>
  <h4>Poin bahasan</h4><p>Rincian rugi pada $V_{\mathrm{in,min}}$ vs $V_{\mathrm{in,nom}}$: jembatan dioda, induktor ($P_{\mathrm{Cu}} + P_{\mathrm{core}}$), MOSFET ($P_{\mathrm{cond}} + P_{\mathrm{sw}} + P_{rr}$), dioda boost, resistor shunt, kapasitor ESR, dan suplai IC.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi konverter: $\eta = \frac{P_o}{P_o + \sum P_{\mathrm{loss},i}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung setiap pos kerugian pada tegangan terburuk (low-line 85/90 Vac) untuk desain termal, (2) hitung ulang pada tegangan nominal (230 Vac) untuk klaim efisiensi katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh anggaran rugi 500 W CCM pada 85 Vrms: jembatan $9{,}5\text{ W}$, induktor $5{,}0\text{ W}$, MOSFET $7{,}0\text{ W}$, dioda boost $2{,}5\text{ W}$, shunt+ESR+IC $2{,}5\text{ W}$ (total rugi $26{,}5\text{ W}$, $\eta = 500/526{,}5 = 94{,}97\%$). Pada 230 Vrms total rugi turun ke ~$11{,}5\text{ W}$ ($\eta = 97{,}75\%$). Latihan: Komponen mana yang menyumbang rugi terbesar di low-line pada boost konvensional? (jawaban: jembatan dioda input).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan perhitungan desain sistem; nilai riil selalu diverifikasi dengan *power analyzer*.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan heatsink Subbab 14B; merujuk Infineon (2013) hlm. 10–14.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem pendinginan hanya memakai nilai rugi daya di tegangan nominal 230 Vac sehingga catu daya kepanasan saat diuji di 90 Vac.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Heatsink untuk MOSFET, Dioda, dan Jembatan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka kerugian daya (Watt) menjadi persyaratan resistansi termal heatsink ($^\circ\text{C/W}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model jaringan resistansi termal seri dari junction ke udara ambien berdasarkan hukum Ohm termal.</p>
  <h4>Poin bahasan</h4><p>Resistansi junction-to-case ($R_{\theta JC}$), case-to-sink ($R_{\theta CS}$, pasta termal/insulator mika/silikon), dan sink-to-ambient ($R_{\theta SA}$); penurunan performa akibat ketinggian dan arah aliran udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu junction: $T_j = T_a + P_d (R_{\theta JC} + R_{\theta CS} + R_{\theta SA})$, sehingga $R_{\theta SA} \le \frac{T_{j,\max} - T_a}{P_d} - (R_{\theta JC} + R_{\theta CS})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $T_a$ dalam casing (misal $50^\circ\text{C}$) dan batas derating $T_{j,\max} = 115^\circ\text{C}$ (di bawah batas absolut $150^\circ\text{C}$), (2) hitung $R_{\theta SA}$ untuk beberapa komponen berbagi heatsink: $T_s = T_a + P_{\mathrm{tot}} R_{\theta SA}$, (3) verifikasi masing-masing $T_j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Heatsink bersama menanggung $P_{\mathrm{tot}} = 9{,}5 + 7{,}0 + 2{,}5 = 19{,}0\text{ W}$ pada $T_a = 50^\circ\text{C}$. Jika suhu heatsink target $\le 90^\circ\text{C}$, diperlukan $R_{\theta SA} \le (90-50)/19{,}0 = 2{,}11^\circ\text{C/W}$. Cek MOSFET ($P_d = 7\text{ W}$, $R_{\theta JC} = 0{,}6$, $R_{\theta CS} = 0{,}5$): $T_j = 90 + 7(1{,}1) = 97{,}7^\circ\text{C}$ (sangat aman!). Latihan: Berapa suhu heatsink bila memakai kipas kecil yang menurunkan $R_{\theta SA}$ ke $1{,}0^\circ\text{C/W}$? (jawaban: $69^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan termal keadaan tunak (*steady-state*). Sumber: Infineon CCM Boost PFC Design Guide (2013); Rashid (2014).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan anggaran rugi Subbab 14A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan kenaikan suhu udara internal casing tertutup ($T_a$ di dalam kotak sering $15$–$25^\circ\text{C}$ lebih panas dari suhu ruangan).</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan Umur Kapasitor Bulk Elektrolitik (Hukum Arrhenius)</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi masa pakai kapasitor elektrolitik 450 V terhadap suhu inti dan arus riak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung umur operasi kapasitor bulk menggunakan rumus kelipatan-dua setiap penurunan $10^\circ\text{C}$ menurut standar pabrikan (Nichicon/Rubycon/TDK).</p>
  <h4>Poin bahasan</h4><p>Efek pemanasan sendiri (*self-heating*) akibat rugi ESR; aturan $10^\circ\text{C}$ Arrhenius; pengaruh tegangan operasi; mengapa kapasitor adalah pembatas umur nomor satu catu daya PFC.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi umur kapasitor: $L = L_0 \cdot 2^{\frac{T_{\max} - T_{\mathrm{core}}}{10}}$, dengan $T_{\mathrm{core}} = T_a + \Delta T_{\mathrm{ripple}}$ dan $\Delta T_{\mathrm{ripple}} \propto I_{C,\mathrm{rms}}^2 \cdot \mathrm{ESR}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat rating $L_0$ dan $T_{\max}$ (misal $2000\text{ jam}$ pada $105^\circ\text{C}$), (2) estimasi $T_{\mathrm{core}}$ pada kondisi operasi rata-rata, (3) pastikan $L \ge 40.000$–$50.000\text{ jam}$ untuk produk industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor rating $2000\text{ jam}$ pada $105^\circ\text{C}$ beroperasi pada $T_a = 50^\circ\text{C}$ dengan kenaikan self-heating $\Delta T = 5^\circ\text{C}$ ($T_{\mathrm{core}} = 55^\circ\text{C}$). Maka $L = 2000 \cdot 2^{(105-55)/10} = 2000 \cdot 32 = 64.000\text{ jam}$ (~7,3 tahun operasi nonstop). Bila diletakkan dekat heatsink hingga $T_{\mathrm{core}} = 75^\circ\text{C}$, umur anjlok menjadi $16.000\text{ jam}$ (~1,8 tahun)! Latihan: Berapa umur kapasitor pada $T_{\mathrm{core}} = 65^\circ\text{C}$? (jawaban: $32.000\text{ jam}$).</p>
  <h4>Batas Cakupan</h4><p>Model standar perkiraan umur komponen pasif elektrolitik.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan tata letak termal PCB Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor rating $85^\circ\text{C}$ atau menempelkannya langsung di samping resistor daya/heatsink untuk menghemat ruang.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Konveksi Alami versus Udara Paksa</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi pendinginan berdasarkan daya, keheningan akustik, dan keandalan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas praktis konveksi alami dan risiko kegagalan kipas pada lingkungan berdebu.</p>
  <h4>Poin bahasan</h4><p>Konveksi alami cocok hingga ~200–350 W (efisiensi tinggi memperluas batas ini); udara paksa (kipas DC) memangkas ukuran heatsink hingga 3–4$\times$; pemantauan kecepatan kipas (tachometer) dan proteksi OTP.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan $R_{\theta SA}$ khas saat kecepatan udara meningkat dari $0\text{ m/s}$ (alami) ke $2\text{ m/s}$ (paksa) adalah faktor $2{,}5$–$3{,}5\times$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) utamakan konveksi alami bila target kebisingan rendah atau lingkungan keras/berdebu, (2) bila memakai kipas, arahkan aliran udara melintasi sirip heatsink dan induktor terlebih dahulu sebelum menyapu kapasitor bulk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PSU tertutup 150 W dengan efisiensi PFC 97% hanya membuang ~4,5 W panas pada tahap PFC sehingga sangat nyaman memakai konveksi alami. PSU server 2 kW selalu menggunakan kipas tekanan statis tinggi. Latihan: Mengapa suhu PCB di atas induktor selalu lebih tinggi daripada di bawahnya? (jawaban: karena aliran udara konveksi alami bergerak ke atas/efek cerobong).</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan mekanik sistem catu daya. Sumber: Mohan et al. (2003), Ch. 29 Thermal Management; Infineon (2013).</p>
  <h4>Keterkaitan</h4><p>Menutup perencanaan termal sebelum simulasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi sirip heatsink (memasang sirip secara horizontal bukannya vertikal pada konveksi alami) yang memperburuk pembuangan panas 25–30%.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Tertimbang dan Kepatuhan Regulasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi profil efisiensi di 20%, 50%, dan 100% beban sesuai standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan strategi peningkatan efisiensi di beban ringan, menengah, dan penuh menurut standar 80 PLUS / ErP.</p>
  <h4>Poin bahasan</h4><p>Rugi dominan beban ringan (switching, inti, bias IC) vs beban penuh (konduksi $I^2R$); peran *burst mode* dan *frequency foldback*; dampak pemilihan SiC/GaN terhadap kurva efisiensi datar.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi beban ringan: $\eta_{20\%}$ sangat sensitif terhadap rugi tetap ($P_{\mathrm{fixed}}$). Contoh: pada beban 100 W, rugi tetap 3 W sudah memakan 3% efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur efisiensi pada 10%, 20%, 50%, 75%, dan 100% beban, (2) identifikasi dominasi rugi di tiap titik, (3) terapkan optimasi tepat sasaran (misal *phase shedding* atau frekuensi adaptif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memenuhi 80 PLUS Titanium (efisiensi total PSU $\ge 96\%$ pada beban 50%), tahap PFC depan harus menyumbang efisiensi $\ge 98{,}2$–$98{,}5\%$ pada 230 Vac, yang mendorong penggunaan totem-pole bridgeless. Latihan: Jika rugi tetap turun dari 4 W menjadi 1,5 W pada output 50 W, berapa kenaikan efisiensi? (jawaban: dari 92,6% menjadi 97,1%).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kinerja energi tahap PFC. Sumber: IEC 61000-3-2 (2018); TI SLUA479B (2010).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14 dengan aplikasi server/EV Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan efisiensi pada beban 100% sehingga produk gagal memenuhi syarat batas daya *standby* ($< 0{,}5\text{ W}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Simulasi dan Analisis Stabilitas PFC (SPICE / SIMPLIS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu verifikasi perilaku PFC aktif sebelum fabrikasi PCB: model pensaklaran versus model rata-rata (*averaged*), analisis harmonisa FFT, serta verifikasi margin fasa Bode.</p>
  <details>
  <summary><h3>A. Pemilihan Model Simulasi: Switching vs State-Space Averaged</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis simulasi yang tepat untuk mempercepat waktu komputasi tanpa kehilangan akurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan pemakaian model pensaklaran penuh (*cycle-by-cycle*) dan model rata-rata (*averaged*) berdasarkan Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Simulasi *switching* akurat untuk mengamati riak arus, puncak $I_L$, *overshoot*, dan FFT harmonisa namun lambat (puluhan siklus 50 Hz = jutaan titik); model *averaged* sangat cepat untuk analisis AC Bode dan respons transien loop tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada simulasi switching 100 kHz selama 100 ms (5 siklus 50 Hz), terdapat $10.000$ siklus PWM. Pengambilan langkah waktu 100 titik/siklus = $10^6$ titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rancang kompensator di domain AC dengan model *averaged* (selesai < 1 detik), (2) pindah ke model *switching* untuk menguji start-up, beban penuh 2–5 siklus AC, dan FFT arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan model *averaged* pada SIMPLIS/LTspice memampatkan verifikasi margin fasa loop tegangan (1 Hz–1 kHz) dari puluhan menit menjadi di bawah 2 detik. Latihan: Kapan model *averaged* tidak boleh dipakai? (jawaban: saat menguji rugi pemulihan balik dioda $Q_{rr}$, ringing parasit PCB, dan EMI frekuensi tinggi).</p>
  <h4>Batas Cakupan</h4><p>Metodologi simulasi umum (LTspice/PSIM/SIMPLIS/PLECS).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh Bab 8–10; merujuk Erickson &amp; Maksimović (2020) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi *switching* lengkap untuk analisis AC sweep yang tidak akan pernah selesai.</p>
  </details>
  <details>
  <summary><h3>B. Menyiapkan Skematik Uji Transien dan Pengukuran THD</h3></summary>
  <p><strong>Catatan:</strong> Memastikan simulasi kondisi tunak (*steady-state*) tercapai sebelum mengambil data FFT arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi durasi simulasi, *initial condition* tegangan bus $C_o$, dan pengambilan jendela FFT tepat bilangan bulat siklus 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Menginisialisasi tegangan kapasitor bulk mendekati 400 V (`ic=400`) untuk memotong waktu *start-up*; penggunaan langkah waktu maksimum ketat (`maxstep`); FFT arus hanya pada siklus terakhir yang sudah stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi FFT untuk 1 siklus penuh 50 Hz adalah $50\text{ Hz}$; untuk 10 siklus (200 ms) sesuai IEC 61000-4-7 adalah $5\text{ Hz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) set `ic` kapasitor $C_o$ di 395–400 V, (2) jalankan simulasi minimal 4–6 siklus 50 Hz agar loop tegangan tenang, (3) eksekusi perintah FFT/`.four` tepat pada 1–2 siklus terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LTspice, direktif `.four 50 40 I(L1)` setelah waktu tenang `t=80ms` hingga `100ms` langsung menghitung THD dan magnitudo 40 harmonisa pertama untuk dibandingkan dengan tabel IEC 61000-3-2. Latihan: Mengapa `maxstep` perlu dibatasi (misal `100ns`) saat melakukan FFT pada PFC 100 kHz? (jawaban: mencegah *aliasing* numerik dan kehilangan puncak riak PWM).</p>
  <h4>Batas Cakupan</h4><p>Panduan teknis pengambilan data FFT simulasi. Sumber: IEC 61000-4-7 (2009); TI UCC28180 SLUSBQ5D (2016).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Subbab 15C dan uji laboratorium Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan FFT pada interval waktu yang bukan kelipatan penuh periode jala (misal 25 ms pada 50 Hz) sehingga angka THD melambung palsu.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Margin Fasa dan Penguatan Loop pada Plot Bode</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi kestabilan baik loop arus maupun loop tegangan secara simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca margin fasa (PM), margin penguatan (GM), dan memastikan respon transien bebas osilasi berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Target minimal: loop arus $PM \ge 45^\circ$ ($GM \ge 6\text{ dB}$); loop tegangan $PM \ge 50^\circ$ dengan atenuasi $\le -20\text{ dB}$ pada 100/120 Hz; sensitivitas terhadap toleransi kapasitor $\pm 20\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin fasa: $\mathrm{PM} = 180^\circ + \angle T(f_c)$. Margin penguatan: $\mathrm{GM} = -|T(f_{-180})|\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) lakukan simulasi sudut terburuk ($V_{\mathrm{in,min}}$ dan $V_{\mathrm{in,max}}$, beban 10% dan 100%), (2) catat PM dan GM terendah, (3) ubah nilai kompensator bila PM turun di bawah $45^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika plot Bode loop arus menunjukkan $f_{c,i} = 10{,}2\text{ kHz}$ dengan $\mathrm{PM} = 58^\circ$ dan $GM = 11\text{ dB}$, maka respons arus kokoh terhadap toleransi komponen. Loop tegangan pada $f_{c,v} = 10{,}5\text{ Hz}$ memiliki $\mathrm{PM} = 62^\circ$ dan $|T_v(100\text{ Hz})| = -23\text{ dB}$. Latihan: Apa tanda defisit PM di domain waktu saat terjadi langkah beban? (jawaban: lonjakan *overshoot* dan osilasi berdering yang lama reda).</p>
  <h4>Batas Cakupan</h4><p>Kriteria stabilitas linier klasik.</p>
  <h4>Keterkaitan</h4><p>Verifikasi langsung terhadap perhitungan kompensator Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji stabilitas di satu titik beban (100%, 230 Vac) tanpa memeriksa sudut jala rendah 85 Vac dan beban ringan.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Langkah Beban (*Load Step*) dan *Line Dropout*</h3></summary>
  <p><strong>Catatan:</strong> Menguji respons proteksi OVP, EDR, dan hold-up time sebelum papan PCB dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai lonjakan tegangan bus DC saat beban turun 100% $\to$ 10% dan penurunan tegangan saat jala putus 20 ms menurut standar IEC.</p>
  <h4>Poin bahasan</h4><p>Lonjakan $V_o$ harus selalu di bawah rating kapasitor 450 V; pemulihan cepat tanpa jatuh di bawah ambang reset konverter hilir; verifikasi arus inrush saat jala kembali menyala.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji *dropout* 1 siklus 50 Hz = kehilangan tegangan AC selama tepat $20\text{ ms}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) terapkan *step* beban dari 500 W ke 50 W dalam 100 $\mu\text{s}$, catat puncak $V_o$, (2) putus sumber AC selama 20 ms saat beban penuh, pastikan $V_o$ tetap $> V_{o,\min}$ (misal 300 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban penuh 500 W dengan $C_o = 330\,\mu\text{F}$, saat AC terputus selama 20 ms tepat setelah puncak sinus, tegangan bus turun dari 400 V ke sekitar 328 V (aman di atas batas 300 V tahap DC-DC). Latihan: Bila lonjakan lepas beban menyentuh 448 V, apa tindakan perancangan yang paling aman? (jawaban: perbesar $C_o$, turunkan ambang OVP ke 425–430 V, atau aktifkan respons dinamis cepat).</p>
  <h4>Batas Cakupan</h4><p>Skenario pengujian simulasi ketahanan sistem. Sumber: TI UCC28180 SLUSBQ5D (2016); Infineon CCM Boost PFC Design Guide (2013).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan spesifikasi kapasitor bulk Bab 2 dan proteksi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi terburuk kehilangan jala yang terjadi tepat di lembah tegangan bus (bukan di puncak riak 100 Hz).</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang Model Simulasi terhadap Pengukuran Awal</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah antara dunia ideal SPICE dan perangkat keras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan parameter parasit utama (ESR kapasitor, DCR induktor, $L_{\mathrm{stray}}$ PCB) ke skematik simulasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tipikal simulasi vs lab (efisiensi meleset 0,5–1,5% jika tanpa parasit); cara mengkalibrasi nilai $R_{\mathrm{ac}}$ induktor dan kapasitansi parasit heatsink ke ground.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi resonansi parasit loop switching: $E = \frac{1}{2} L_{\mathrm{stray}} I_{\mathrm{pk}}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tambahkan ESR dan DCR datasheet ke simulasi awal, (2) bandingkan bentuk gelombang tegangan $V_{DS}$ dan arus $I_L$ dengan probe osiloskop, (3) sesuaikan nilai $L_{\mathrm{stray}}$ (10–30 nH tipikal) agar *overshoot* cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan induktansi parasit jejak $20\text{ nH}$ dan kapasitansi $C_{\mathrm{oss}}$ pada simulasi 100 kHz memperlihatkan *ringing* 60 MHz sebesar $+45\text{ V}$ di atas 400 V yang sebelumnya tidak tampak di simulasi ideal. Latihan: Mengapa membandingkan selisih efisiensi simulasi vs ukur membantu mendeteksi rugi tersembunyi? (jawaban: lonjakan rugi berlebih sering mengungkap saturasi inti atau *reverse recovery* dioda yang tidak terduga).</p>
  <h4>Batas Cakupan</h4><p>Jembatan antara simulasi Bab 15 dan perangkat keras Bab 16/18. Sumber: TI SLUA479B (2010); Erickson & Maksimović (2020).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan transisi ke tata letak PCB dan filter EMI Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil simulasi ideal tanpa ESR, DCR, dan $L_{\mathrm{stray}}$ sudah cukup untuk memesan PCB massal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Tata Letak PCB, Pengurangan EMI, dan Filter Input</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan layout PCB berdaya tinggi agar PFC aktif beroperasi tenang, efisien, dan siap melewati uji emisi terkonduksi CISPR/EN 55032.</p>
  <details>
  <summary><h3>A. Meminimalkan Area Loop Switching Arus Tinggi ($di/dt$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan emas layout PCB: persempit loop MOSFET–dioda–kapasitor bulk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga loop arus kritis pada PFC boost dan cara mengurangi induktansi parasitnya berdasarkan TI SLUA479B (2010).</p>
  <h4>Poin bahasan</h4><p>Loop switching utama ($C_o$–dioda–MOSFET–$R_s$); loop gate drive (IC–$R_g$–Gate–Source–IC); loop arus pengisian berfrekuensi rendah; penempatan kapasitor decoupling keramik film 0,1–1 $\mu\text{F}$ tepat di sebelah dioda dan MOSFET.</p>
  <h4>Definisi &amp; notasi</h4><p>Lonjakan tegangan induktif saat turn-off: $V_{\mathrm{spike}} = L_{\mathrm{stray}} \frac{di}{dt}$. Untuk $L_{\mathrm{stray}} = 30\text{ nH}$ dan $di/dt = 1\text{ A/ns}$, lonjakan mencapai $30\text{ V}$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tempatkan MOSFET, dioda boost, dan kapasitor decoupling HF rapat dalam satu garis pendek, (2) gunakan lapisan tembaga balik (*return plane*) tepat di bawah jalur switching, (3) jaga agar loop gate drive memiliki area sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengurangi keliling loop switching dari $10\text{ cm}$ ke $3\text{ cm}$ pada PCB 2 lapis menurunkan $L_{\mathrm{stray}}$ dari ~$80\text{ nH}$ ke ~$20\text{ nH}$, memangkas lonjakan $V_{DS}$ hingga 75% dan menekan emisi radiasi HF. Latihan: Mengapa resistor $R_g$ harus diletakkan sedekat mungkin ke pin gate MOSFET? (jawaban: untuk meredam osilasi parasit LC antara induktansi kaki gate dan $C_{\mathrm{iss}}$).</p>
  <h4>Batas Cakupan</h4><p>Prinsip layout PCB PFC; aturan rinci *high-speed digital* tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mendukung desain filter EMI Subbab 16C dan keamanan *creepage* Subbab 16E.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan dioda boost dan kapasitor bulk di ujung berlawanan PCB sehingga terbentuk antena pemancar EMI raksasa.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Ground Daya (PGND) dan Ground Sinyal (SGND)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus switching Ampere merusak akurasi pembacaan milivolt oleh IC kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik *star ground* / *Kelvin connection* pada kaki resistor sensor $R_{\mathrm{sense}}$ menurut TI UCC28180 (2016).</p>
  <h4>Poin bahasan</h4><p>Jalur balik arus besar (PGND) disatukan ke SGND tepat di **satu titik** yaitu kaki resistor $R_{\mathrm{sense}}$ atau kaki negatif kapasitor bulk; penarikan pasangan jalur diferensial ISENSE secara rapat (*Kelvin sense*).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan galat akibat jejak ground bersama: $V_{\mathrm{err}} = R_{\mathrm{trace}} I_{\mathrm{sw}} + L_{\mathrm{trace}} \frac{di}{dt}$. Bahkan $5\text{ m}\Omega$ pada 10 A menimbulkan galat 50 mV!</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) isolasi pulau tembaga SGND untuk seluruh komponen kompensasi, $V_{\mathrm{sense}}$, dan kapasitor $V_{CC}$, (2) tarik dua jejak tipis paralel dari tepat kedua ujung pad $R_{\mathrm{sense}}$ menuju pin ISENSE dan GND IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada UCC28180 (ambang ISENSE $-0{,}35\text{ V}$), derau ground sebesar $50\text{ mV}$ sudah merupakan kesalahan **14%** yang mengakibatkan distorsi bentuk arus atau trip proteksi dini. Koneksi Kelvin langsung memangkas kesalahan itu di bawah 1%. Latihan: Di mana letak titik sambung terbaik antara SGND dan PGND? (jawaban: satu titik tepat di kaki penginderaan $R_{\mathrm{sense}}$ sisi referensi IC).</p>
  <h4>Batas Cakupan</h4><p>Praktik layout mixed-signal untuk elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Krusial bagi keberhasilan uji THD arus pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu bidang ground penuh tanpa memikirkan jalur arus balik switching sehingga arus 10 A melintasi bawah pin kompensator ICOMP/VCOMP.</p>
  </details>
  <details>
  <summary><h3>C. Filter EMI Terkonduksi: Mode Diferensial (DM) dan Common-Mode (CM)</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter masukan LC agar emisi terkonduksi turun di bawah batas CISPR 32 / EN 55032 Kelas B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jalur arus derau DM dan CM beserta komponen peredamnya (kapasitor X, kapasitor Y, CM choke, DM inductor).</p>
  <h4>Poin bahasan</h4><p>Derau DM akibat riak arus induktor boost (frekuensi $f_s$ dan harmonisanya); derau CM akibat pergeseran tegangan cepat ($dv/dt$) tab MOSFET terhadap heatsink/ground PE; posisi kapasitor X (fasa-netral) dan Y (fasa/netral-PE).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi potong filter LC DM: $f_0 = \frac{1}{2\pi \sqrt{L_{\mathrm{DM}} C_X}}$. Atenuasi ideal di atas $f_0$ adalah $-40\text{ dB/dekade}$ (filter orde 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung kebutuhan atenuasi DM pada $150\text{ kHz}$–$1\text{ MHz}$, (2) pasang CM choke berinti permeabilitas tinggi (ferit MnZn/nanokristalin), (3) batasi ukuran $C_Y$ ($2{,}2$–$4{,}7\text{ nF}$) agar arus bocor bumi aman ($< 3{,}5\text{ mA}$ atau $< 0{,}25\text{ mA}$ untuk medis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $L_{\mathrm{DM}} = 100\,\mu\text{H}$ dan $C_X = 0{,}47\,\mu\text{F}$, $f_0 = \frac{1}{2\pi\sqrt{10^{-4}\cdot 4{,}7\times 10^{-7}}} = 23{,}2\text{ kHz}$. Pada harmonisa ke-2 dari $f_s = 100\text{ kHz}$ ($200\text{ kHz}$), filter memberikan atenuasi teoretis $\sim 37\text{ dB}$! Latihan: Hitung arus bocor bumi satu kapasitor $C_Y = 4{,}7\text{ nF}$ pada $230\text{ V}, 50\text{ Hz}$ (jawaban: $0{,}34\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar filter EMI terpadu input PFC; kepatuhan EMC penuh dibahas di rumpun EMC. Sumber: Mohan et al. (2003), Ch. 18 EMC; TI SLUA479B (2010).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan efek $C_X$ kembali ke faktor daya beban ringan Subbab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor Y berkapasitas besar yang membuat RCCB 30 mA di instalasi rumah mudah trip atau gagal uji arus sentuh.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Lonjakan (*Surge*) MOV dan Sekering Pengaman</h3></summary>
  <p><strong>Catatan:</strong> Melindungi PFC aktif dari petir tidak langsung dan lonjakan tegangan jala (IEC 61000-4-5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rating sekering, NTC, dan varistor MOV (*Metal Oxide Varistor*) yang tepat koordinasinya.</p>
  <h4>Poin bahasan</h4><p>Penempatan MOV melintasi fasa-netral setelah sekering; rating tegangan AC kontinu MOV ($V_{\mathrm{rms}} \ge 275$–$300\text{ V}_{\mathrm{ac}}$ untuk jala 230 V); koordinasi dengan termistor NTC untuk membatasi inrush.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan jepit (*clamping voltage*) puncak MOV harus lebih rendah dari rating tegangan dioda jembatan ($600$–$1000\text{ V}$) saat arus surge nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pasang sekering *slow-blow* di jalur fasa, (2) pasang MOV $275\text{ V}_{\mathrm{ac}}$–$300\text{ V}_{\mathrm{ac}}$ (diameter 10–14 mm untuk 1–2 kV surge), (3) pertimbangkan relay *bypass* NTC pada daya $> 300\text{ W}$ untuk mencegah rugi panas permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk catu daya universal 85–265 Vrms, MOV harus dipilih dengan rating $V_{\mathrm{rms}} = 300\text{ V}_{\mathrm{ac}}$ (jangan 250 Vac karena akan cepat aus atau meledak saat tegangan jala naik +10% menjadi 264 Vac!). Latihan: Mengapa sekering harus ditempatkan di depan MOV? (jawaban: agar saat MOV hubung singkat akibat surge berlebih, sekering memutus arus dan mencegah kebakaran).</p>
  <h4>Batas Cakupan</h4><p>Proteksi standar input AC peralatan elektronik. Sumber: Infineon CCM Boost PFC Design Guide (2013); IEC 62368-1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan rangkaian input Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Memilih MOV bertegangan rating tepat di nominal 230 Vac tanpa memperhitungkan toleransi lonjakan jala $+10$–$15\%$.</p>
  </details>
  <details>
  <summary><h3>E. Jarak *Clearance*, *Creepage*, dan Keselamatan Tegangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tata letak PCB memenuhi standar keselamatan sengatan listrik IEC 62368-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak fisik minimum antara konduktor tegangan jala (230 Vac / 400 Vdc) dan ground atau sisi tegangan rendah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan *clearance* (jarak terpendek di udara) vs *creepage* (jarak sepanjang permukaan PCB); pengaruh *pollution degree* 2 (lingkungan dalam ruangan normal); penggunaan alur potong (*slot*) PCB untuk memperpanjang *creepage*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tegangan kerja 400 Vdc (*Pollution Degree 2*, insulasi dasar), jarak *clearance* dan *creepage* tipikal minimal $\approx 2{,}0$–$3{,}0\text{ mm}$; untuk insulasi diperkuat (*reinforced*) minimal $4{,}0$–$6{,}4\text{ mm}$ (periksa tabel spesifik IEC 62368-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tandai semua jalur fasa, netral, dan +400 Vdc di software PCB sebagai kelas *HV net*, (2) terapkan aturan jarak DRC sesuai tabel insulasi, (3) pastikan jarak kaki komponen SMD (seperti $R_{\mathrm{top}}$ pada $V_{\mathrm{sense}}$) tidak lebih pendek dari batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai 3 buah resistor SMD 1206 seri untuk pembagi 400 Vdc tidak hanya membagi disipasi daya, namun juga menyediakan jarak *creepage* kumulatif $> 4{,}5\text{ mm}$ sehingga tahan lonjakan tegangan tanpa loncatan bunga api (*arcing*). Latihan: Apa kegunaan memotong alur sempit (*milled slot*) antara pad fasa dan netral pada soket input? (jawaban: memutus jalur permukaan debu sehingga memperpanjang jarak *creepage*).</p>
  <h4>Batas Cakupan</h4><p>Pedoman umum layout HV; sertifikasi keselamatan akhir merujuk penuh pada IEC 62368-1. Sumber: IEC 62368-1; Infineon CCM Boost PFC Design Guide (2013).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian desain fisik Bab 16 sebelum beralih ke aplikasi khusus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur sinyal tegangan rendah tepat melintasi di bawah jejak +400 Vdc di lapisan seberang tanpa batas ketebalan insulasi memadai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Khusus PFC: Adaptor, Server, LED, dan Sistem Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menampilkan penerapan arsitektur PFC pasif dan aktif di berbagai segmen industri nyata lengkap dengan persyaratan standar yang mengikat masing-masing sektor.</p>
  <details>
  <summary><h3>A. PFC pada Catu Daya Server dan Telekomunikasi (80 PLUS)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis desain daya tinggi (1–3 kW) yang menuntut efisiensi puncak $> 96\%$ dan kepadatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemilihan interleaved CCM dan totem-pole GaN/SiC untuk memenuhi standar efisiensi server (2010–2024).</p>
  <h4>Poin bahasan</h4><p>Kepatuhan 80 PLUS Platinum/Titanium; *hold-up time* ketat 12–20 ms; fitur *phase shedding*, proteksi komunikasi PMBus, dan *active inrush relay bypass*.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi puncak tahap PFC server modern: $\ge 98{,}0$–$98{,}8\%$ pada 230 Vac beban 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan target efisiensi 80 PLUS pada 20/50/100%, (2) eliminasi rugi jembatan dengan totem-pole, (3) optimalkan kapasitor bulk 450 V untuk kepadatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Server PSU 2 kW dengan totem-pole PFC GaN pada 230 Vac hanya kehilangan ~28 W di tahap PFC (efisiensi 98,6%), memangkas beban pendinginan ruang pusat data (*data center*) secara masif. Latihan: Mengapa relay bypass NTC menjadi wajib di PSU server $> 1\text{ kW}$? (jawaban: karena rugi permanen NTC pada arus tinggi dapat mencapai 10–15 W terus-menerus).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tahap PFC depan PSU server; konverter LLC DC-DC hilir berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11–12 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor elektrolitik tunggal murah dengan arus riak rendah pada ruang server bersuhu ambien tinggi.</p>
  </details>
  <details>
  <summary><h3>B. PFC pada Adaptor Laptop, TV, dan Catu Daya PC (Kelas D)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas optimasi biaya, dimensi tipis, dan kepatuhan ketat batas mA/W Kelas D IEC 61000-3-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara CrCM boost dan single-stage/multi-mode untuk perangkat 75–300 W menurut IEC 61000-3-2 (2018).</p>
  <h4>Poin bahasan</h4><p>Profil ketinggian rendah (*low-profile* inti PQ/RM); efisiensi daya standby sangat ketat ($< 75$–$150\text{ mW}$ sesuai CoC/DoE Level VI); mematikan PFC (*PFC disable*) saat beban ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas mA/W Kelas D paling ketat berada pada harmonisa ganjil rendah dan menengah ($h=3: 3{,}40\text{ mA/W}$; $h=5: 1{,}90\text{ mA/W}$; $h=7: 1{,}00\text{ mA/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cek apakah $P_{\mathrm{in}} \in [75, 600]\text{ W}$, (2) gunakan kontroler CrCM/multi-mode hemat biaya, (3) tambahkan *light-load shutdown* agar daya standby lulus regulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Adaptor TV LED 150 W menggunakan boost CrCM dengan induktor PQ2620 menghasilkan $\mathrm{PF} = 0{,}98$ dan lolos batas Kelas D $I_3 \le 0{,}51\text{ A}$ dengan margin $> 60\%$. Latihan: Apa manfaat mematikan tahap boost PFC saat TV dalam mode standby 0,3 W? (jawaban: meniadakan rugi switching dan suplai IC sehingga daya standby tetap sangat rendah).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tahap PFC peralatan konsumen Kelas D.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung batas Kelas D Subbab 3D dan mode CrCM Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tahap PFC tetap aktif selama mode standby sehingga gagal regulasi konsumsi daya tanpa beban.</p>
  </details>
  <details>
  <summary><h3>C. PFC pada Driver Pencahayaan LED (Kelas C)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan solusi PFC untuk lampu LED mulai 5 W hingga lampu jalan raya ratusan Watt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan *valley-fill*, *single-stage flyback PFC*, dan *two-stage boost PFC* terhadap batas Kelas C edisi 2018.</p>
  <h4>Poin bahasan</h4><p>Ketentuan baru edisi 2018: batas harmonisa berlaku mulai $\ge 5\text{ W}$; keunggulan *single-stage flyback* (kompak, biaya rendah, tetapi riak 100 Hz besar -> potensi *flicker*) vs *two-stage* (bebas *flicker*, umur panjang).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas harmonisa ke-3 Kelas C ($P > 25\text{ W}$): $I_3/I_1 \le 30\lambda\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pisahkan segmen daya ($5$–$25\text{ W}$ vs $> 25\text{ W}$), (2) periksa persyaratan indeks *flicker* IEEE 1789, (3) pilih arsitektur *two-stage* untuk lampu stadion/studio atau jalan raya berdaya tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lampu jalan LED 150 W hampir selalu menggunakan konfigurasi *two-stage* (CrCM boost PFC 400 V diikuti konverter LLC/buck arus konstan) untuk menjamin $\mathrm{PF} > 0{,}95$, THD $< 10\%$, dan bebas *flicker* 100 Hz. Latihan: Mengapa lampu LED 3 W tidak wajib melewati uji batas harmonisa IEC 61000-3-2:2018? (jawaban: karena berada di bawah ambang pengecualian 5 W).</p>
  <h4>Batas Cakupan</h4><p>Spesifik untuk driver pencahayaan; tidak membahas desain termal chip LED. Sumber: IEC 61000-3-2 (2018) Tabel Kelas C; Schaffner EMC (2006).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 3C dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai topologi *single-stage* tanpa kapasitor filter besar untuk penerangan video/kamera sehingga menimbulkan kedipan garis pada rekaman.</p>
  </details>
  <details>
  <summary><h3>D. PFC pada Peralatan Rumah Tangga dan Kompresor Inverter</h3></summary>
  <p><strong>Catatan:</strong> Membahas penerapan PFC pasif induktor seri maupun PFC aktif pada AC inverter, kulkas, dan mesin cuci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai pemilihan antara PFC pasif murah dan PFC aktif CCM pada beban motor induksi bervariasi berdasarkan standar Kelas A (2018).</p>
  <h4>Poin bahasan</h4><p>Kelas A menetapkan batas mutlak ($I_3 \le 2{,}30\text{ A}$, $I_5 \le 1{,}14\text{ A}$); rentang daya 500 W–2,5 kW; kompromi biaya induktor besi 50 Hz versus PFC aktif CCM/interleaved dengan IGBT/MOSFET.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada AC inverter 1 PK (~800 W), arus input fundamental ~3,6 A; tanpa PFC harmonisa ke-3 mudah menembus $2{,}5\text{ A}$ sehingga gagal batas Kelas A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur spektrum arus pada daya maksimum kompresor, (2) bandingkan biaya induktor seri terhadap modul PFC aktif terintegrasi (IPM/PIM), (3) pertimbangkan *soft-start* untuk menghindari trip MCB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: AC inverter modern 1–2 PK di pasar Eropa/global memakai boost PFC aktif CCM (sering kali IGBT/SiC pada 20–40 kHz) yang mampu bekerja mulus bersama inverter 3-fasa kompresor dari bus DC 380–400 V stabil. Latihan: Mengapa tegangan jala rumah 230 V tetap mengizinkan PFC pasif untuk mesin cuci berdaya sedang? (jawaban: karena tegangan jala relatif tetap tanpa rentang universal 85–265 V).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyearah input PFC; kendali vektor motor kompresor berada di cabang Mesin Listrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4–5 (pasif) dan Bab 8 (aktif) dengan beban peralatan rumah tangga.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan induktor seri pasif pada AC inverter efisiensi tinggi (SEER tinggi) sehingga rugi panas tambahan di induktor menurunkan rating energi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Topologi PFC Buck dan Flyback (*Non-Boost*)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alternatif topologi PFC aktif ketika tegangan keluaran yang dibutuhkan lebih rendah dari $V_{\mathrm{pk}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keuntungan dan keterbatasan buck PFC dan flyback PFC dibanding boost standar menurut Erickson & Maksimović (2020).</p>
  <h4>Poin bahasan</h4><p>Buck PFC cocok untuk tegangan DC bus rendah (~80–160 V) namun memiliki *dead angle* di sekitar zero-crossing (PF tipikal 0,90–0,95); flyback PFC menyediakan isolasi galvanik satu tahap namun stres tegangan sakelar tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut mati buck PFC: $\theta_{\mathrm{dead}} = \arcsin(V_o / V_{\mathrm{pk}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa apakah $V_o < V_{\mathrm{pk}}$ dan apakah isolasi satu tahap diperlukan, (2) pada buck PFC, verifikasi bahwa harmonisa akibat *dead angle* masih lolos IEC 61000-3-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buck PFC dengan $V_o = 120\text{ V}$ pada 230 Vrms ($V_{\mathrm{pk}} = 325\text{ V}$) memiliki $\theta_{\mathrm{dead}} = \arcsin(120/325) = 21{,}7^\circ$ di kedua sisi zero-crossing, cukup baik untuk lulus Kelas C/A daya kecil dengan efisiensi tinggi. Latihan: Mengapa flyback PFC jarang dipakai di atas 100–150 W? (jawaban: ukuran transformator inti ber-gap dan stres tegangan puncak tinggi pada MOSFET).</p>
  <h4>Batas Cakupan</h4><p>Catatan perbandingan pelengkap terhadap fokus utama buku (boost PFC).</p>
  <h4>Keterkaitan</h4><p>Melengkapi wawasan arsitektur sebelum masuk ke pengujian kepatuhan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan PF 0,995 dari buck PFC murni yang secara fisik tidak mampu menarik arus saat tegangan AC di bawah $V_o$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Prosedur Pengujian Laboratorium dan Pemecahan Masalah PFC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan praktis pengujian bangku kerja (*bench testing*), keselamatan uji tegangan tinggi, daftar periksa pra-kepatuhan IEC 61000-3-2, dan pohon diagnosis kegagalan umum.</p>
  <details>
  <summary><h3>A. Persiapan Bangku Uji Aman dan Isolasi Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kecelakaan sengatan listrik dan kerusakan fatal osiloskop saat mengukur rangkaian non-terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penggunaan transformator isolasi, *differential probe*, dan prosedur penyalaan bertahap dengan *Variac*.</p>
  <h4>Poin bahasan</h4><p>Mengapa ground osiloskop tidak boleh langsung dijepit ke rangkaian primer PFC (memicu hubung singkat fasa-bumi); kewajiban memakai *high-voltage differential probe* untuk $V_{DS}$ dan *current probe* Hall-effect untuk $I_L$; urutan *power-up* bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus hubung singkat bila probe biasa dijepit ke ground primer: $I_{\mathrm{fault}} = V_{\mathrm{ph}}/R_{\mathrm{PE}}$ (ratusan Ampere sesaat sebelum MCB trip dan probe terbakar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) sambungkan PFC lewat transformator isolasi daya penuh (atau *Variac* terisolasi), (2) gunakan probe diferensial terisolasi untuk sinyal HV, (3) naikkan tegangan bertahap dari 30 V $\to$ 85 V $\to$ 120 V $\to$ 230 V sambil memantau arus input.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahap penyalaan awal dengan beban lampu pijar seri (atau pembatas arus sumber AC), bila ada kesalahan polaritas atau hubung singkat MOSFET, arus terbatas aman tanpa meledakkan jejak PCB. Latihan: Mengapa sumber AC yang dipakai untuk uji kepatuhan IEC 61000-3-2 tidak boleh menggunakan *Variac* sederhana? (jawaban: impedansi tinggi *Variac* mendistorsi tegangan AC input sehingga memengaruhi hasil ukur harmonisa).</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan dasar laboratorium elektronika daya. Sumber: IEC 62368-1; TI UCC28180 SLUSBQ5D (2016).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak sebelum menjalankan Subbab 18B–18F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan adaptor pemutus ground (*cheater plug*) pada kabel daya osiloskop agar bisa menjepit rangkaian HV — tindakan ini sangat berbahaya!</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Bentuk Gelombang Arus, Tegangan, dan PF/THD</h3></summary>
  <p><strong>Catatan:</strong> Menilai kualitas operasi PFC melalui pengukuran *power analyzer* dan osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur PF, DPF, THD arus, efisiensi, dan spektrum harmonisa orde 2–40 secara tepat menurut IEC 61000-4-7 (2018).</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kesesuaian bentuk arus sinusoidal terhadap tegangan; deteksi *zero-crossing distortion* dan *clipping* di puncak jala; perbandingan tabel pengukuran langsung terhadap batas IEC 61000-3-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat lulus praktis pra-kepatuhan: margin minimal $15$–$20\%$ di bawah garis batas IEC 61000-3-2 untuk setiap orde harmonisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) panaskan unit hingga kondisi tunak termal (~30 menit), (2) catat data pada $V_{\mathrm{in,min}}$, nominal, dan $V_{\mathrm{in,max}}$ untuk beban 20%, 50%, dan 100%, (3) simpan tangkapan layar gelombang untuk dokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil uji *power analyzer* pada prototipe 500 W (230 Vac, 50 Hz, beban penuh) menunjukkan $\mathrm{PF} = 0{,}994$, $\mathrm{THD}_I = 4{,}8\%$, $I_3 = 0{,}092\text{ A}$ (batas Kelas A $2{,}30\text{ A}$ — margin 96%), dan $\eta = 97{,}5\%$. Latihan: Jika $I_1 = 2{,}2\text{ A}$ dan $I_3 = 0{,}15\text{ A}$, berapa persen harmonisa ke-3 terhadap fundamental? (jawaban: $6{,}8\%$).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran laboratorium pra-kepatuhan; sertifikasi resmi dilakukan di lab terakreditasi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Verifikasi nyata dari simulasi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengukur efisiensi PFC dengan multimeter RMS biasa pada sisi input sehingga salah menghitung daya aktif (VA tercampur Watt).</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketahanan Transien: Inrush, Load Step, dan Short-Circuit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan unit PFC selamat dari kondisi ekstrem dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji penyalaan berulang pada puncak jala, pelepasan beban mendadak, dan evaluasi *over-current protection*.</p>
  <h4>Poin bahasan</h4><p>Menghitung energi $I^2t$ saat *cold start* (NTC dingin) dan *hot restart* (NTC panas!); verifikasi puncak tegangan OVP selalu $< 450\text{ V}$; pengujian *burn-in* pada suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating puncak arus kapasitor/jembatan saat *hot restart* adalah skenario paling kejam karena resistansi NTC sudah turun drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) picu penyalaan pada sudut $90^\circ$ saat NTC dingin dan saat NTC panas (matikan 1 detik lalu nyalakan lagi), (2) terapkan *load step* 100% $\leftrightarrow$ 10%, (3) periksa tidak ada aktivasi proteksi palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pengujian *hot restart* 265 Vac tanpa *inrush bypass*, arus lonjakan dapat menembus $60\text{ A}$ — wajib dipastikan berada jauh di bawah $I_{\mathrm{FSM}}$ dioda jembatan ($150$–$200\text{ A}$). Latihan: Mengapa pengujian termal akhir dilakukan di dalam bilik bersuhu $45$–$50^\circ\text{C}$? (jawaban: mensimulasikan kondisi operasi terburuk di dalam casing produk tertutup).</p>
  <h4>Batas Cakupan</h4><p>Uji validasi desain (DVT) rekayasa. Sumber: TI UCC28180 SLUSBQ5D (2016); Infineon CCM Boost PFC Design Guide (2013).</p>
  <h4>Keterkaitan</h4><p>Menutup celah keamanan desain proteksi Subbab 9E dan 16D.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan uji penyalaan *cold start* sekali lalu mengabaikan uji *hot restart*.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Kegagalan Umum: THD Tinggi dan Distorsi Arus</h3></summary>
  <p><strong>Catatan:</strong> Pohon pemecahan masalah terstruktur saat arus input tidak berbentuk sinus bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi akar penyebab distorsi puncak (*flat-topping*), lonjakan zero-crossing, dan harmonisa ke-3 tinggi.</p>
  <h4>Poin bahasan</h4><p>Penyebab: (1) loop tegangan terlalu cepat (riak 100 Hz bocor), (2) induktor mulai jenuh di puncak arus, (3) derau switching pada jalur $R_{\mathrm{sense}}$, (4) kapasitor EMI X terlalu besar di beban ringan, (5) tegangan bus $V_o$ terlalu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri khas osiloskop: *clipping* datar di puncak -> $V_o$ terlalu rendah atau *duty max* tercapai; lonjakan tajam di puncak -> saturasi inti induktor; *notch* lebar di zero-crossing -> *dead zone* kontroler/kapasitor X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) amati bentuk $I_L$ di sudut $90^\circ$, (2) periksa tegangan $V_{\mathrm{COMP}}$ (harus relatif datar bebas riak 100 Hz besar), (3) lakukan uji *bypass* kapasitor X sementara untuk mengisolasi efek EMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika *waveform* arus menunjukkan gelombang segitiga tajam tepat di puncak tegangan 85 Vac dan THD naik ke 28%, segera cek suhu dan saturasi induktor boost (kemungkinan induktansi efektif anjlok). Latihan: Apa pemeriksaan tercepat saat $I_3$ melonjak tinggi di semua level tegangan? (jawaban: periksa riak 100 Hz pada pin VCOMP menggunakan probe AC-coupled).</p>
  <h4>Batas Cakupan</h4><p>Panduan *troubleshooting* praktis lapangan. Sumber: IEC 61000-3-2 (2018); TI SLUA479B (2010).</p>
  <h4>Keterkaitan</h4><p>Merangkum diagnosa kegagalan dari Bab 2, 8, 9, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti IC kontroler sebelum memeriksa riak pada VCOMP dan saturasi induktor boost.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis Kegagalan Umum: Panas Berlebih dan Tripping Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri sumber panas tidak wajar dan pemadaman mendadak (*shutdown*) unit PFC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab kerusakan akibat *reverse recovery*, osilasi gate, *ground bounce*, dan *thermal runaway*.</p>
  <h4>Poin bahasan</h4><p>Gejala: MOSFET mendidih padahal beban ringan (cek rugi switching/kapasitif atau *ringing* gate); suara mendesis/siul (loop tidak stabil atau induktor bergetar); IC *hiccup* berulang (UVLO $V_{CC}$ atau *false trip* OVP).</p>
  <h4>Definisi &amp; notasi</h4><p>Alat bantu utama: kamera termal IR untuk menemukan titik panas pertama dalam 60 detik penyalaan beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur $V_{GS}$ tepat di kaki MOSFET untuk melihat apakah ada osilasi atau *Miller turn-on*, (2) ukur riak $V_{CC}$, (3) cek tegangan ISENSE untuk derau *leading-edge spike*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika PFC terus melakukan *hiccup* tepat ketika beban dinaikkan di atas 50%, periksa tegangan $V_{CC}$ — kemungkinan resistansi atau rasio lilitan bantu kurang sehingga jatuh di bawah ambang UVLO saat arus gate tinggi. Latihan: Mengapa suara mendesis seperti pasir (*hissing*) dari induktor biasanya menandakan ketidakstabilan loop arus? (jawaban: siklus PWM bolak-balik antara pulsa lebar dan sempit secara acak pada frekuensi audio).</p>
  <h4>Batas Cakupan</h4><p>Panduan *troubleshooting* perangkat keras PFC. Sumber: TI UCC28180 SLUSBQ5D (2016); Infineon CCM Boost PFC Design Guide (2013).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan beban penuh tanpa kamera termal atau pemantauan suhu saat melakukan *debugging* awal, berisiko merusak PCB secara menyeluruh.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Pra-Kepatuhan Akhir Sebelum Sertifikasi</h3></summary>
  <p><strong>Catatan:</strong> Daftar verifikasi terpadu untuk memastikan desain siap diajukan ke laboratorium uji resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi 10 poin krusial teknis dan keselamatan sebelum rilis produksi massal menurut IEC 61000-3-2 (2018) dan IEC 62368-1.</p>
  <h4>Poin bahasan</h4><p>10 poin: margin IEC 61000-3-2, suhu junction/inti terburuk, rating tegangan kapasitor/MOV, *hold-up time*, *hot restart* inrush, EMI DM/CM margin $\ge 6\text{ dB}$, arus bocor kapasitor Y, jarak *creepage/clearance*, dokumentasi BOM, dan stabilitas sudut terburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria rilis: seluruh 10 butir wajib berstatus lulus tanpa pengecualian kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) isi formulir verifikasi menggunakan data pengujian aktual Subbab 18B–18C, (2) tanda tangani tinjauan desain (*design review*), (3) arsipkan file Gerber, BOM, dan laporan uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menemukan margin EMI hanya $1{,}5\text{ dB}$ saat pra-kepatuhan mengharuskan revisi nilai CM choke/kapasitor X sekarang juga alih-alih gagal mahal di lab sertifikasi resmi. Latihan: Apa margin standar industri yang aman untuk uji emisi terkonduksi pra-kepatuhan? (jawaban: minimal $6\text{ dB}$ di bawah garis batas).</p>
  <h4>Batas Cakupan</h4><p>Penutup teknis operasional Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kendali mutu sebelum sintesis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan produk ke laboratorium sertifikasi dengan mengandalkan satu kali uji tanpa memperhitungkan toleransi produksi $\pm 10\%$ pada komponen magnetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Arsitektur, Peta Rumpun, dan Daftar Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum evolusi teknologi PFC, memetakan posisi Buku 22 di dalam rumpun Elektronika Daya tanpa tumpang tindih, dan menghimpun seluruh referensi primer yang digunakan.</p>
  <details>
  <summary><h3>A. Tren Masa Depan PFC: Densitas Daya Tinggi dan GaN/SiC</h3></summary>
  <p><strong>Catatan:</strong> Melihat arah perkembangan konverter PFC dekade mendatang menuju efisiensi $> 99\%$ dan ukuran mini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak semikonduktor *wide-bandgap* (WBG), frekuensi MHz, dan integrasi magnetik planar.</p>
  <h4>Poin bahasan</h4><p>Adopsi GaN IC terintegrasi driver; kontrol totem-pole tanpa sensor arus eksternal kompleks; standar efisiensi data center dan kendaraan listrik generasi terbaru.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan daya PFC modern meningkat dari ~15 W/in$^3$ (konvensional Si) menjadi $> 50$–$100\text{ W/in}^3$ (totem-pole GaN frekuensi tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan teknologi: ikuti pembaruan standar efisiensi (80 PLUS, Energy Star, ERP) dan dokumen referensi pabrikan semikonduktor (TI, Infineon, Navitas, ST).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain PFC 3 kW–6,6 kW saat ini telah memadukan SiC/GaN dengan DSP tunggal sehingga mencapai efisiensi puncak mendekati 99% dengan ukuran kurang dari separuh generasi 2010. Latihan: Tantangan baru apa yang muncul saat frekuensi switching PFC naik melampaui 500 kHz? (jawaban: manajemen termal lokal tinggi, rugi AC lilitan planar, dan penekanan emisi radiasi MHz).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan tren rekayasa mutakhir tanpa mengklaim produk komersial spesifik yang belum terverifikasi. Sumber: TI SLUA517 (2009); Erickson & Maksimović (2020).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menyambut teknologi elektronika daya otomotif pada Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan GaN otomatis selalu lebih murah tanpa menghitung penghematan heatsink, induktor, dan efisiensi sistem total.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Keputusan Cepat: Dari Spesifikasi ke Topologi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pohon keputusan ringkas satu halaman bagi insinyur untuk memulai proyek PFC baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan input daya, kelas IEC 61000-3-2, rentang tegangan, dan target efisiensi langsung ke topologi terpilih.</p>
  <h4>Poin bahasan</h4><p>Alur: $P < 75\text{ W}$ non-lampu -> cek regulasi; lampu $5$–$25\text{ W}$ -> Kelas C; 75–300 W universal -> CrCM boost; 300–1000 W -> CCM boost (UCC28180); 1–3 kW+ -> Interleaved CCM (UCC28070) atau Totem-Pole SiC/GaN.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan berbasis aturan ambang daya dan standar internasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi $P_{\mathrm{in}}$ dan tegangan input, (2) tentukan kelas IEC 61000-3-2, (3) pilih kandidat utama dan siapkan satu kandidat cadangan biaya rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek PSU medis 450 W, input universal, arus bocor $< 0{,}25\text{ mA}$, target $\eta > 96\%$ -> langsung pilih CCM boost (UCC28180) atau 2-fasa interleaved dengan filter DM diperkuat dan $C_Y$ ultra-kecil. Latihan: Untuk pengisi daya laptop 100 W ramping, jalur mana yang diambil? (jawaban: Kelas D -> CrCM boost atau totem-pole mini GaN).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan operasional seluruh isi buku. Sumber: IEC 61000-3-2 (2018); TI SLUA479B (2010); Infineon (2013).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4, 6, 7, 10, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih topologi berdasarkan kebiasaan pribadi semata tanpa memeriksa kelas IEC 61000-3-2 dan batas suhu operasional.</p>
  </details>
  <details>
  <summary><h3>C. Batas Cakupan Tegas dengan Harmonic Filter Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan lingkup PFC peralatan ($\le 16\text{ A}$) dan filter harmonisa sistem tenaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada tumpang tindih bahasan dengan rumpun Kualitas Daya dan Harmonisa (Sistem Tenaga, Pembangkit, dan Distribusi).</p>
  <h4>Poin bahasan</h4><p>PFC aktif/pasif di dalam buku ini beroperasi terintegrasi di dalam **peralatan** listrik ($\le 16\text{ A}$ per fasa, IEC 61000-3-2); *harmonic filter* pasif/aktif (shunt APF, tuned trap LC, DSTATCOM) di gardu distribusi/pabrik dibahas pada rumpun terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas standar: IEC 61000-3-2 ($\le 16\text{ A}$) -> buku ini; IEC 61000-3-12 ($16$–$75\text{ A}$) &amp; IEEE 519 (PCC gardu) -> rumpun Kualitas Daya dan Harmonisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rujukan lintas rumpun: gunakan PFC di sumber beban agar kualitas daya tetap baik sejak awal; bila beban industri besar tidak dapat dimodifikasi, rujuk rumpun Kualitas Daya dan Harmonisa untuk desain filter shunt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah server rack memiliki 20 unit PSU masing-masing 10 A yang sudah dilengkapi PFC aktif unity PF (Buku 22), sehingga beban total panel tidak memerlukan *active harmonic filter* raksasa di gardu. Latihan: Di mana pembaca mencari perhitungan *single-tuned passive filter* orde ke-5 untuk pabrik baja? (jawaban: pada rumpun Kualitas Daya dan Harmonisa, Sistem Tenaga).</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas cakupan sesuai dokumen spesifikasi Buku 22. Sumber: IEC 61000-3-2 (2018); dokumen cakupan kurikulum Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian kurikulum antar rumpun bidang 04. KELISTRIKAN.</p>
  <h4>Kesalahan umum</h4><p>Menulis bab khusus perancangan *active power filter* shunt gardu 380 V di dalam buku PFC catu daya ini.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Istilah Teknis dan Simbol Utama</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun singkatan, notasi, dan satuan yang digunakan secara konsisten sepanjang 19 bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan rujukan cepat makna simbol matematis dan akronim elektronika daya menurut standar IEEE/IEC.</p>
  <h4>Poin bahasan</h4><p>ACMC, BCM/CrCM, CCM, CM/DM, DCM, DF, DPF, EDR, EMI, ESR, GaN, IEC, MOV, NTC, OVP, PCB, PFC, PF, PLL, PWM, $Q_{rr}$, SiC, THD, UVLO, WBG, ZCS.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol utama: $\mathrm{PF}$ (faktor daya total), $\lambda$ (notasi PF IEC), $D$ (rasio kerja/*duty cycle*), $L_b$ (induktor boost), $L_s$ (induktor seri pasif), $R_e$ (resistansi emulasi), $V_o$ (tegangan bus DC), $f_s$ (frekuensi switching).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penggunaan: gunakan glosarium ini saat membaca ulang persamaan di Bab 2, 4, 8, 9, dan 13 agar tidak terjadi kebingungan antara simbol arus RMS ($I_{\mathrm{rms}}$), puncak ($I_{\mathrm{pk}}$), dan rata-rata ($I_{\mathrm{avg}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhatikan perbedaan simbol $f_1$ (frekuensi jala 50/60 Hz) dengan $f_s$ (frekuensi switching 65–150 kHz) dan $f_{c,v}$ (frekuensi crossover loop tegangan ~10 Hz). Latihan: Apa perbedaan antara DPF dan DF? (jawaban: DPF mengukur pergeseran fasa fundamental, sedangkan DF mengukur kemurnian bentuk gelombang terhadap harmonisa).</p>
  <h4>Batas Cakupan</h4><p>Glosarium istilah inti PFC. Sumber: IEC 61000-3-2 (2018); Erickson & Maksimović (2020); Rashid (2014).</p>
  <h4>Keterkaitan</h4><p>Mendukung keterbacaan seluruh bab Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simbol $\cos\phi$ sebagai pengganti $\mathrm{PF}$ di beban non-linier.</p>
  </details>
  <details>
  <summary><h3>E. Peta Keterkaitan Materi dalam Rumpun Elektronika Daya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 22 secara presisi di antara Buku 19, 20, 21, dan 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memandu alur belajar pembaca dari dasar sakelar hingga aplikasi EV charger terpadu.</p>
  <h4>Poin bahasan</h4><p>Prasyarat: Buku 19 (Semikonduktor Daya &amp; Gate Drive) dan Buku 20 (Konverter DC-DC). Paralel: Buku 21 (Inverter PWM &amp; Gelombang Sinus). Lanjutan: Buku 23 (Elektronika Daya untuk EV dan Charger, memanfaatkan totem-pole PFC pada OBC).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai konversi daya lengkap: Jala AC $\xrightarrow{\text{Buku 22: PFC}}$ Bus DC 400 V $\xrightarrow{\text{Buku 20/21/23}}$ Beban/Baterai/AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur navigasi: rancang penyearah input UPS memakai Buku 22, tahap inverter keluarannya memakai Buku 21, dan jika membangun pengisi daya EV dua arah, lanjutkan ke Buku 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah UPS online *double-conversion* menyatukan tahap PFC CCM (Buku 22), charger baterai DC-DC (Buku 20), dan inverter SPWM sinus murni (Buku 21). Latihan: Buku mana yang mengulas antarmuka komunikasi BMS dan konektor CCS/CHAdeMO pada EV? (jawaban: Buku 23 Elektronika Daya untuk EV dan Charger).</p>
  <h4>Batas Cakupan</h4><p>Sintesis kurikulum rumpun Elektronika Daya. Sumber: dokumen kurikulum bidang 04. KELISTRIKAN (Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku saudara di bidang 04. KELISTRIKAN.</p>
  <h4>Kesalahan umum</h4><p>Mengulang uraian lengkap modulasi inverter SPWM atau protokol ISO 15118 EV di dalam naskah Buku 22.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Pustaka Primer, Standar Resmi, dan Dokumen Rujukan Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh literatur baku, standar IEC, dan catatan aplikasi pabrikan yang dirujuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh batas harmonisa, rumus desain, dan nilai referensi dapat diverifikasi secara ilmiah.</p>
  <h4>Poin bahasan</h4><p>Buku teks primer (Erickson &amp; Maksimović 2020, Rashid 2014, Mohan et al. 2003), standar resmi (IEC 61000-3-2:2018, IEC 61000-4-7, IEC 62368-1), dan dokumen pabrikan resmi (TI SLUA479B, TI SLUA517, TI UCC28180, Infineon CCM Boost PFC Design Guide).</p>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi konsisten: Penulis/Lembaga (Tahun). <em>Judul</em>. Penerbit/Nomor Dokumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Erickson, R. W., &amp; Maksimović, D. (2020). <em>Fundamentals of Power Electronics</em> (3rd ed.). Springer.<br>2. Rashid, M. H. (2014). <em>Power Electronics: Devices, Circuits, and Applications</em> (4th ed.). Pearson.<br>3. Mohan, N., Undeland, T. M., &amp; Robbins, W. P. (2003). <em>Power Electronics: Converters, Applications, and Design</em> (3rd ed.). Wiley.<br>4. IEC 61000-3-2 (2018). <em>Electromagnetic compatibility (EMC) — Part 3-2: Limits — Limits for harmonic current emissions (equipment input current ≤ 16 A per phase)</em> (5th ed.). International Electrotechnical Commission.<br>5. IEC 61000-4-7 (2002+A1:2009). <em>General guide on harmonics and interharmonics measurements and instrumentation</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>6. Texas Instruments (2010). <em>UCC28070 300-W Interleaved PFC Pre-Regulator Design Review</em> (Application Report SLUA479B).<br>7. Texas Instruments (2009). <em>UCC28070 Implement Bridgeless Power Factor Correction (PFC) Pre-Regulator Design</em> (Application Report SLUA517).<br>8. Texas Instruments (2016). <em>UCC28180 Programmable Frequency, CCM, Boost PFC Controller Datasheet</em> (SLUSBQ5D).<br>9. Infineon Technologies (2013). <em>Design guide PFC CCM boost converter</em> (Application Note V1.0).<br>10. Schaffner EMC / Abidin, M. N. Z. (2006). <em>IEC 61000-3-2 Harmonics Standards Overview</em>.</p>
  <h4>Batas Cakupan</h4><p>Seluruh rujukan fokus pada sumber primer resmi dan standar internasional terkait PFC.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 22: Power Factor Correction (PFC): Aktif dan Pasif.</p>
  <h4>Kesalahan umum</h4><p>Mengutip batas arus harmonisa lama tanpa mencantumkan edisi IEC 61000-3-2 yang berlaku.</p>
  </details>
</details>

