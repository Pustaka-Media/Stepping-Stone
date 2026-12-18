<h1>Inverter: PWM dan Gelombang Sinus</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Single-phase dan three-phase inverter; PWM sinusoidal; SPWM; THD; aplikasi UPS dan solar inverter. TIDAK membahas grid-tie inverter certification (dibahas di Buku 10 Integrasi PLTS dan Grid Code, rumpun Integrasi Energi Terbarukan dan Jaringan Cerdas)</p>

<p><strong>Ringkasan Arsitektur:</strong> 20 bab, 102 subbab (Bab 1–18 masing-masing 5 subbab; Bab 19–20 masing-masing 6 subbab). Setiap subbab disusun dengan 8 label Brief baku dengan elemen lipat HTML baku dengan hierarki <code>H2</code>–<code>H3</code>–<code>H4</code>.</p>

<details>
<summary><h2>Bab 1: Fondasi Konversi DC ke AC dan Topologi Inverter Sumber Tegangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan klasifikasi inverter sumber tegangan (VSI) dibandingkan sumber arus (CSI), struktur jembatan-H satu fasa dan tiga fasa, serta neraca daya fundamental antara bus DC dan sisi beban AC.</p>
  <details>
  <summary><h3>A. Perbedaan Inverter Sumber Tegangan (VSI) dan Sumber Arus (CSI)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria pemilihan topologi VSI untuk aplikasi UPS dan inverter surya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perbedaan impedansi sumber DC, elemen penyimpanan energi, dan arah aliran daya antara VSI dan CSI pada sistem 230 Vrms hingga 400 Vrms.</p>
  <h4>Poin bahasan</h4><p>Karakteristik bus DC kapasitif pada VSI versus induktif pada CSI; kebutuhan dioda anti-paralel pada sakelar VSI; karakteristik keluaran tegangan kotak/PWM versus arus pulsa; profil kehilangan daya pada beban induktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Inverter sumber tegangan (<em>Voltage Source Inverter</em>, VSI) menggunakan kapasitor bus DC ($C_{\mathrm{dc}}$) agar tegangan $V_{\mathrm{dc}}$ relatif kaku; inverter sumber arus (CSI) memakai induktor seri ($L_{\mathrm{dc}}$) agar arus $I_{\mathrm{dc}}$ konstan. Rasio riak tegangan bus $\Delta V_{\mathrm{dc}}/V_{\mathrm{dc}}$ dinyatakan dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tersimpan kapasitor bus DC: $E_C = \frac{1}{2} C_{\mathrm{dc}} V_{\mathrm{dc}}^2$. Kapasitansi minimum satu fasa untuk daya $P_o$ dan frekuensi jala $f_1$: $C_{\mathrm{dc}} \ge \frac{P_o}{2\pi f_1 V_{\mathrm{dc}} \Delta V_{\mathrm{dc,pk}}}$. Prosedur: (1) tetapkan $P_o$ dan $V_{\mathrm{dc}}$, (2) tentukan $\Delta V_{\mathrm{dc}}$ puncak-ke-puncak (misal 5%), (3) hitung $C_{\mathrm{dc}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter VSI 1 fasa $P_o = 2000\text{ W}$, $f_1 = 50\text{ Hz}$, $V_{\mathrm{dc}} = 400\text{ V}$, riak puncak $\Delta V_{\mathrm{dc,pk}} = 10\text{ V}$ (2,5%): $C_{\mathrm{dc}} \ge \frac{2000}{2\pi \cdot 50 \cdot 400 \cdot 10} = 1591{,}5\,\mu\text{F}$ (pilih dua kapasitor 1000 $\mu$F/450 V paralel). Latihan: Hitung $C_{\mathrm{dc}}$ bila daya dinaikkan menjadi 3000 W dengan riak puncak 15 V (jawaban: $1591{,}5\,\mu\text{F}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prinsip VSI versus CSI dan ukuran bus DC dasar; tidak membahas fisika switching MOSFET/IGBT yang telah dibahas pada Buku 19 (Elektronika Daya).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Subbab 1B (jembatan setengah) dan Bab 14 (kapasitor DC-link pada UPS dan surya); merujuk Erickson &amp; Maksimović (2020) Bab 4 dan Rashid (2014) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan dioda anti-paralel pada VSI beban induktif menyebabkan lonjakan tegangan balik yang merusak sakelar.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Inverter Setengah Jembatan (Half-Bridge) Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan tegangan titik tengah kapasitor dan batas pemanfaatan bus DC pada half-bridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan keluaran fundamental, arus beban, dan ketegangan tegangan (<em>voltage stress</em>) sakelar pada inverter setengah jembatan.</p>
  <h4>Poin bahasan</h4><p>Pembagi kapasitor $C_1, C_2$ di bus DC; tegangan keluaran $\pm V_{\mathrm{dc}}/2$; syarat arus rata-rata titik tengah nol; ketimpangan pengisian kapasitor akibat beban dengan komponen DC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada half-bridge, sakelar $S_1$ dan $S_2$ bekerja komplementer dengan tegangan blok maksimum $V_{\mathrm{sw,max}} = V_{\mathrm{dc}}$. Tegangan fasa ke titik tengah netral $v_{ao}(t) \in \{+V_{\mathrm{dc}}/2, -V_{\mathrm{dc}}/2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang kotak murni, deret Fourier: $v_{ao}(t) = \frac{2 V_{\mathrm{dc}}}{\pi} \sum_{n=1,3,5,\dots}^{\infty} \frac{1}{n} \sin(n\omega_1 t)$. Nilai RMS fundamental: $V_{ao,1,\mathrm{rms}} = \frac{\sqrt{2} V_{\mathrm{dc}}}{\pi} \approx 0{,}450 V_{\mathrm{dc}}$. RMS total: $V_{ao,\mathrm{rms}} = 0{,}5 V_{\mathrm{dc}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_{\mathrm{dc}} = 700\text{ V}$, keluaran kotak half-bridge memiliki $V_{ao,1,\mathrm{rms}} = 0{,}450 \cdot 700 = 315{,}1\text{ V}$ dan $V_{ao,\mathrm{rms}} = 350\text{ V}$. Untuk memperoleh 230 Vrms fundamental (gelombang kotak), diperlukan $V_{\mathrm{dc}} = 230/0{,}450 = 511\text{ V}$. Latihan: Tentukan nilai puncak harmonisa ke-3 pada $V_{\mathrm{dc}} = 400\text{ V}$ (jawaban: $\frac{2 \cdot 400}{3\pi} = 84{,}88\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada half-bridge dua level; modulasi SPWM unipolar dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Subbab 1C (full-bridge) dan Bab 12 (UPS split-bus); merujuk Rashid (2014) §6.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan blok $V_{\mathrm{dc}}/2$ saat memilih rating MOSFET/IGBT; kenyataannya setiap sakelar memikul penuh $V_{\mathrm{dc}}$.</p>
  </details>
  <details>
  <summary><h3>C. Topologi Inverter Jembatan Penuh (Full-Bridge) Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peningkatan pemanfaatan tegangan bus DC dua kali lipat pada full-bridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan tegangan keluaran diferensial, faktor utilisasi bus DC, serta efisiensi terhadap beban resistif dan induktif.</p>
  <h4>Poin bahasan</h4><p>Empat sakelar ($S_1$–$S_4$) membentuk dua lengan (leg A dan leg B); keluaran tiga keadaan ($+V_{\mathrm{dc}}, 0, -V_{\mathrm{dc}}$); sirkulasi arus bebas (<em>freewheeling</em>) pada keadaan nol; kehilangan konduksi dua sakelar seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan keluaran $v_{ab} = v_{ao} - v_{bo}$. Dua lengan memberi dua kali tegangan fundamental dibanding half-bridge untuk $V_{\mathrm{dc}}$ yang sama, yaitu $V_{ab,1,\mathrm{rms}} = \frac{2\sqrt{2} V_{\mathrm{dc}}}{\pi} \approx 0{,}900 V_{\mathrm{dc}}$ pada gelombang kotak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan rugi konduksi per sakelar $V_{\mathrm{on}}$, daya masuk $P_{\mathrm{in}} = V_{\mathrm{dc}} I_{\mathrm{dc}}$ dan rugi konduksi total $P_{\mathrm{cond}} \approx 2 V_{\mathrm{on}} I_{o,\mathrm{avg}}$. Efisiensi $\eta = \frac{P_o}{P_o + P_{\mathrm{cond}} + P_{\mathrm{sw}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Full-bridge gelombang kotak $V_{\mathrm{dc}} = 400\text{ V}$ memberi $V_{ab,1,\mathrm{rms}} = 0{,}900 \cdot 400 = 360{,}1\text{ V}$. Untuk SPWM linier ($m_a = 0{,}9$), $V_{ab,1,\mathrm{rms}} = \frac{m_a V_{\mathrm{dc}}}{\sqrt{2}} = \frac{0{,}9 \cdot 400}{1{,}414} = 254{,}6\text{ V}$. Latihan: Hitung $m_a$ untuk keluaran tepat 230 Vrms dari bus 400 V (jawaban: $m_a = 0{,}813$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik modulasi pergeseran fasa untuk konverter DAB (EV/OBC, Buku 23).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1B dan menjadi arsitektur utama Bab 2–4 (SPWM bipolar/unipolar). Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan jatuh dua sakelar seri ketika menghitung batas minimum $V_{\mathrm{dc}}$ pada arus beban tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Daya Sisi DC–AC dan Arus Harmonisa Kedua (100/120 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi riak daya sesaat dua kali frekuensi jala pada inverter satu fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung amplitudo arus riak 100 Hz pada bus DC dan membedakannya dari arus riak frekuensi tinggi akibat PWM.</p>
  <h4>Poin bahasan</h4><p>Daya sesaat $p(t) = v(t)i(t) = VI\cos\phi - VI\cos(2\omega_1 t - \phi)$; komponen DC $I_{\mathrm{dc}}$ dan komponen AC $2f_1$; stres termal ESR pada kapasitor elektrolitik/film.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya aktif beban satu fasa: $P_o = V_{\mathrm{rms}} I_{\mathrm{rms}} \cos\phi$. Daya semu: $S_o = V_{\mathrm{rms}} I_{\mathrm{rms}}$. Amplitudo komponen arus bus DC pada $2f_1$: $I_{\mathrm{dc},2f_1,\mathrm{rms}} = \frac{S_o}{\sqrt{2} V_{\mathrm{dc}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi ESR kapasitor akibat arus riak 100 Hz: $P_{\mathrm{ESR},2f_1} = I_{\mathrm{dc},2f_1,\mathrm{rms}}^2 \cdot \mathrm{ESR}$. Prosedur: (1) hitung $S_o = P_o / \mathrm{PF}$, (2) hitung $I_{\mathrm{dc},2f_1,\mathrm{rms}}$, (3) kalikan kuadratnya dengan ESR datasheet pada 100 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 1 fasa $P_o = 3000\text{ W}$, $\mathrm{PF} = 0{,}85$, $V_{\mathrm{dc}} = 400\text{ V}$: $S_o = 3529{,}4\text{ VA}$, maka $I_{\mathrm{dc},2f_1,\mathrm{rms}} = \frac{3529{,}4}{1{,}414 \cdot 400} = 6{,}24\text{ A}_{\mathrm{rms}}$. Jika $\mathrm{ESR} = 80\text{ m}\Omega$, rugi panas $P_{\mathrm{ESR}} = 6{,}24^2 \cdot 0{,}08 = 3{,}11\text{ W}$. Latihan: Tentukan arus riak $2f_1$ saat $\mathrm{PF} = 1{,}0$ (jawaban: $5{,}30\text{ A}_{\mathrm{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya komponen riak frekuensi rendah $2f_1$; riak arus PWM frekuensi tinggi dihitung pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dengan manajemen termal kapasitor bus DC pada Bab 14 dan aplikasi solar inverter Bab 17. Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih kapasitor berdasarkan nilai kapasitansi ($\mu$F) tanpa memverifikasi rating arus riak $I_{\mathrm{ripple,rms}}$ pada 100/120 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kinerja Inverter: THD, Efisiensi, Faktor Daya, dan Regulasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tolok ukur kuantitatif kinerja inverter berdasarkan standar IEEE 519-2022 dan kebutuhan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung THD tegangan, faktor puncak (<em>crest factor</em>), efisiensi tertimbang, dan regulasi tegangan beban penuh ke beban nol.</p>
  <h4>Poin bahasan</h4><p>Total Harmonic Distortion (THD) hingga harmonisa ke-50 menurut IEEE 519-2022; batas tegangan PCC $\le 1{,}0\text{ kV}$ (THD $\le 8{,}0\%$, harmonisa individu $\le 5{,}0\%$); efisiensi Eropa ($\eta_{\mathrm{EU}}$) untuk solar inverter; regulasi tegangan VR.</p>
  <h4>Definisi &amp; notasi</h4><p>THD tegangan: $\mathrm{THD}_V = \frac{\sqrt{\sum_{h=2}^{50} V_h^2}}{V_1} \times 100\%$. Regulasi tegangan: $\mathrm{VR} = \frac{V_{\mathrm{NL}} - V_{\mathrm{FL}}}{V_{\mathrm{FL}}} \times 100\%$. Faktor puncak: $\mathrm{CF} = V_{\mathrm{pk}} / V_{\mathrm{rms}}$ (ideal sinus $= \sqrt{2} \approx 1{,}414$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi Eropa solar inverter: $\eta_{\mathrm{EU}} = 0{,}03\eta_{5\%} + 0{,}06\eta_{10\%} + 0{,}13\eta_{20\%} + 0{,}10\eta_{30\%} + 0{,}48\eta_{50\%} + 0{,}20\eta_{100\%}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya memiliki $\eta_{5\%}=91\%, \eta_{10\%}=94\%, \eta_{20\%}=96\%, \eta_{30\%}=96{,}8\%, \eta_{50\%}=97{,}5\%, \eta_{100\%}=96{,}5\%$. Maka $\eta_{\mathrm{EU}} = 0{,}03(91)+0{,}06(94)+0{,}13(96)+0{,}10(96{,}8)+0{,}48(97{,}5)+0{,}20(96{,}5) = 96{,}63\%$. Latihan: Jika harmonisa $V_3=3\%$ dan $V_5=2{,}5\%$ (lainnya nol), hitung $\mathrm{THD}_V$ (jawaban: $\sqrt{9+6{,}25} = 3{,}91\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji sertifikasi grid-tie (UL 1741 / IEEE 1547) karena diserahkan ke Buku 10 Integrasi PLTS dan Grid Code.</p>
  <h4>Keterkaitan</h4><p>Acuan verifikasi untuk Bab 6 (analisis spektral THD), Bab 16 (UPS), dan Bab 17 (solar inverter); merujuk IEEE Std 519-2022. (merujuk Erickson &amp; Maksimović (2020); Rashid (2014)).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan efisiensi puncak saja padahal profil beban surya dan UPS lebih dominan bekerja pada rentang beban 30%–50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Inverter Gelombang Kotak, Gelombang Sinus Termodifikasi, dan Eliminasi Harmonisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi metode pensaklaran frekuensi fundamental (gelombang kotak dan kuasi-sinus), pengaruh spektral harmonisa orde rendah, serta pengenalan Selective Harmonic Elimination (SHE).</p>
  <details>
  <summary><h3>A. Analisis Fourier Inverter Gelombang Kotak Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya kandungan harmonisa orde rendah pada inverter non-PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan magnitudo harmonisa ganjil hingga orde ke-11 dan menghitung $\mathrm{THD}_V$ intrinsik gelombang kotak.</p>
  <h4>Poin bahasan</h4><p>Simetri setengah gelombang menghilangkan harmonisa genap; laju peluruhan $1/n$; dominasi harmonisa ke-3 (33,3%), ke-5 (20,0%), dan ke-7 (14,3%); dampak pemanasan inti motor dan transformator.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai RMS harmonisa ke-$n$ terhadap fundamental: $V_n / V_1 = 1/n$ untuk $n$ ganjil. Nilai RMS total $V_{\mathrm{rms}} = V_{\mathrm{dc}}$ (full-bridge) dan fundamental $V_{1,\mathrm{rms}} = \frac{2\sqrt{2}}{\pi} V_{\mathrm{dc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus eksak $\mathrm{THD}_V$ tak hingga: $\mathrm{THD}_V = \sqrt{\left(\frac{V_{\mathrm{rms}}}{V_{1,\mathrm{rms}}}\right)^2 - 1} = \sqrt{\frac{\pi^2}{8} - 1} \approx 48{,}34\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada full-bridge gelombang kotak $V_{\mathrm{dc}} = 230\text{ V}$, $V_{\mathrm{rms}} = 230\text{ V}$, $V_{1,\mathrm{rms}} = 207{,}1\text{ V}$, $V_3 = 69{,}0\text{ V}$, $V_5 = 41{,}4\text{ V}$. Verifikasi $\mathrm{THD}_V = \sqrt{(230/207{,}1)^2 - 1} = 48{,}3\%$. Latihan: Hitung persentase harmonisa hingga orde ke-7 saja (jawaban: $\sqrt{(1/3)^2+(1/5)^2+(1/7)^2} = 41{,}41\%$).</p>
  <h4>Batas Cakupan</h4><p>Analisis hanya untuk gelombang kotak simetris tanpa dead-time.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar bagi teknik kuasi-sinus (2B) dan SPWM (Bab 3); merujuk Rashid (2014) §6.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $\mathrm{THD}_V$ gelombang kotak aman untuk motor induksi atau beban elektronik modern tanpa filter besar.</p>
  </details>
  <details>
  <summary><h3>B. Gelombang Sinus Termodifikasi (Modified Sine Wave / Quasi-Square Wave)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh sudut jeda nol ($\alpha$) terhadap tegangan RMS dan eliminasi harmonisa ke-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut konduksi optimum $\beta = \pi - 2\alpha$ untuk menekan $\mathrm{THD}_V$ atau menghilangkan harmonisa ke-3.</p>
  <h4>Poin bahasan</h4><p>Lebar pulsa $\beta$ dan sudut tunda nol $\alpha$; faktor harmonisa $V_n = \frac{4V_{\mathrm{dc}}}{n\pi}\cos(n\alpha)$; kondisi khusus $\alpha = 30^\circ$ menghilangkan seluruh harmonisa kelipatan 3 (<em>triplen</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan RMS total: $V_{\mathrm{rms}} = V_{\mathrm{dc}}\sqrt{\frac{\pi - 2\alpha}{\pi}}$. Fundamental: $V_{1,\mathrm{rms}} = \frac{2\sqrt{2}V_{\mathrm{dc}}}{\pi}\cos\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghilangkan harmonisa ke-3: $\cos(3\alpha) = 0 \implies 3\alpha = 90^\circ \implies \alpha = 30^\circ$ ($\beta = 120^\circ$). Untuk meminimalkan THD total: $\alpha \approx 23{,}2^\circ$ ($\beta \approx 133{,}6^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\alpha = 30^\circ$ dan $V_{\mathrm{dc}} = 300\text{ V}$: $V_{\mathrm{rms}} = 300\sqrt{120/180} = 244{,}9\text{ V}$, $V_{1,\mathrm{rms}} = \frac{2\sqrt{2}(300)}{\pi}\cos 30^\circ = 233{,}9\text{ V}$, $V_3 = 0\text{ V}$, dan $\mathrm{THD}_V = \sqrt{(244{,}9/233{,}9)^2 - 1} = 31{,}1\%$. Latihan: Hitung $V_5/V_1$ pada $\alpha = 30^\circ$ (jawaban: $|\cos(150^\circ)/(5\cos 30^\circ)| = 20\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi tegangan loop tertutup dengan variasi bus DC lebar.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju konsep pemotongan sudut terprogram (SHE) pada Subbab 2C dan 2D. Sumber rujukan: Rashid (2014), §6.3–6.5; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira inverter gelombang sinus termodifikasi dapat langsung menyuplai beban sensitif seperti SMPS tanpa PFC atau motor induksi kecil tanpa peningkatan panas.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Selective Harmonic Elimination (SHE-PWM)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik pensaklaran terprogram untuk meniadakan harmonisa spesifik berfrekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sistem persamaan transendental sudut pensaklaran $\alpha_1, \alpha_2, \dots, \alpha_k$ untuk mengatur $V_1$ dan meniadakan $k-1$ harmonisa ganjil.</p>
  <h4>Poin bahasan</h4><p>Jumlah sudut kuartal-gelombang $k$ memberi 1 derajat kebebasan untuk $V_1$ dan $k-1$ harmonisa tereliminasi; solusi nonlinier menggunakan Newton-Raphson; tabel sudut (<em>look-up table</em>) pada mikrokontroler.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo harmonisa ke-$n$ untuk $k$ sudut kuartal-gelombang: $V_n = \frac{4V_{\mathrm{dc}}}{n\pi}\left[1 + 2\sum_{i=1}^{k}(-1)^i \cos(n\alpha_i)\right]$, dengan syarat $0 < \alpha_1 < \alpha_2 < \dots < \alpha_k < \pi/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k = 3$ (mengatur $V_1$, menghilangkan $V_5$ dan $V_7$ pada sistem 3 fasa): $1 - 2\cos\alpha_1 + 2\cos\alpha_2 - 2\cos\alpha_3 = \frac{\pi}{4}m_a$; $1 - 2\cos 5\alpha_1 + 2\cos 5\alpha_2 - 2\cos 5\alpha_3 = 0$; $1 - 2\cos 7\alpha_1 + 2\cos 7\alpha_2 - 2\cos 7\alpha_3 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi untuk $k=2$ menghilangkan harmonisa ke-3 tanpa kontrol $V_1$ (menghilangkan $V_3, V_5$ sekaligus butuh $\alpha_1, \alpha_2$): jika $\alpha_1=23{,}6^\circ, \alpha_2=33{,}3^\circ$, evaluasi $1 - 2\cos(3\alpha_1)+2\cos(3\alpha_2) = 1 - 2(0{,}3289)+2(-0{,}1719) \approx -0{,}0016 \approx 0$. Latihan: Tentukan berapa harmonisa ganjil non-triplen yang dapat dihilangkan dengan $k = 5$ sudut pada inverter 3 fasa (jawaban: 4 harmonisa, yaitu ke-5, 7, 11, dan 13).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan analitik; algoritma optimasi metaheuristik lanjutan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Fourier (2A–2B) dengan komparasi efisiensi rugi pensaklaran rendah terhadap SPWM (Bab 3). Sumber rujukan: Rashid (2014), §6.3–6.5; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sudut SHE secara langsung di dalam loop kontrol cepat tanpa pra-komputasi LUT.</p>
  </details>
  <details>
  <summary><h3>D. Beban Induktif dan Arus Puncak Saat Pergeseran Fasa Beban</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk gelombang arus beban RL di bawah eksitasi tegangan kotak dan kuasi-sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus harmonisa $I_n$ dan redaman alami beban induktif terhadap orde harmonisa tinggi.</p>
  <h4>Poin bahasan</h4><p>Impedansi beban $Z_n = \sqrt{R^2 + (n\omega_1 L)^2}$; penyaringan arus orde tinggi oleh induktansi beban; konduksi dioda anti-paralel saat tegangan dan arus berlawanan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus harmonisa ke-$n$: $I_n = V_n / \sqrt{R^2 + (n\omega_1 L)^2}$. THD arus: $\mathrm{THD}_I = \frac{\sqrt{\sum_{n=2}^{\infty} I_n^2}}{I_1} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V_n$ dari deret Fourier tegangan, (2) hitung $Z_n$ tiap orde $n=3,5,7,\dots$, (3) bagi $V_n/Z_n$ untuk memperoleh $I_n$, (4) hitung $\mathrm{THD}_I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban RL $R = 10\,\Omega$, $L = 30\text{ mH}$, $f_1 = 50\text{ Hz}$ ($X_1 = 9{,}42\,\Omega$) disuplai gelombang kotak $V_{1,\mathrm{rms}} = 230\text{ V}$. $Z_1 = 13{,}74\,\Omega \implies I_1 = 16{,}74\text{ A}$. Untuk $n=3$: $V_3=76{,}7\text{ V}, Z_3=30{,}0\,\Omega \implies I_3 = 2{,}56\text{ A}$ (15,3%). Untuk $n=5$: $V_5=46{,}0\text{ V}, Z_5=48{,}2\,\Omega \implies I_5 = 0{,}95\text{ A}$ (5,7%). Latihan: Hitung $I_7$ (jawaban: $V_7=32{,}9\text{ V}, Z_7=66{,}7\,\Omega \implies I_7 = 0{,}49\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi parameter $R, L$ linier dan konstan tanpa saturasi inti magnetik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi perancangan filter LC pada Bab 7 dan Bab 8. Sumber rujukan: Rashid (2014), §6.3–6.5; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mathrm{THD}_V$ langsung sebagai $\mathrm{THD}_I$ tanpa memperhitungkan sifat low-pass induktansi beban.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Efisiensi Rugi Pensaklaran: Frekuensi Fundamental vs PWM</h3></summary>
  <p><strong>Catatan:</strong> Menilai kompromi antara ukuran filter magnetik dan rugi daya pensaklaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rugi pensaklaran inverter pada 50 Hz dibandingkan 20 kHz dan menentukan titik imbang untuk aplikasi daya besar.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan linear $P_{\mathrm{sw}} \propto f_{\mathrm{sw}}$; ukuran inti filter $L_f, C_f$ berbanding terbalik dengan $f_{\mathrm{sw}}$; alasan pemakaian frekuensi 50–400 Hz pada UPS statis multi-MW versus 16–40 kHz pada inverter surya rumah tangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi pensaklaran per sakelar: $P_{\mathrm{sw}} = (E_{\mathrm{on}} + E_{\mathrm{off}}) f_{\mathrm{sw}} + E_{\mathrm{rr}} f_{\mathrm{sw}}$, dengan $E_{\mathrm{on}}, E_{\mathrm{off}}, E_{\mathrm{rr}}$ diambil dari datasheet pada $V_{\mathrm{dc}}$ dan $I_o$ aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total rugi 4 sakelar full-bridge: $P_{\mathrm{sw,tot}} = 4 (E_{\mathrm{on}} + E_{\mathrm{off}}) f_{\mathrm{sw}}$ (pendekatan tanpa diode reverse recovery terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IGBT dengan $E_{\mathrm{on}} + E_{\mathrm{off}} = 1{,}2\text{ mJ}$ pada 400 V/20 A. Pada gelombang kotak $f_{\mathrm{sw}} = 50\text{ Hz}$: $P_{\mathrm{sw,tot}} = 4 \cdot 1{,}2\times 10^{-3} \cdot 50 = 0{,}24\text{ W}$. Pada SPWM $f_{\mathrm{sw}} = 20\text{ kHz}$: $P_{\mathrm{sw,tot}} = 4 \cdot 1{,}2\times 10^{-3} \cdot 20000 = 96\text{ W}$. Latihan: Jika digunakan MOSFET SiC dengan $E_{\mathrm{tot}} = 0{,}15\text{ mJ}$ pada 20 kHz, hitung rugi total (jawaban: $12\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik ZVS/ZCS resonansi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka motivasi perancangan SPWM pada Bab 3. Sumber rujukan: Rashid (2014), §6.3–6.5; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $f_{\mathrm{sw}}$ setinggi mungkin demi mengecilkan filter tanpa memperhitungkan batas termal heatsink.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Modulasi Lebar Pulsa Sinusoidal (SPWM) Satu Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas inti pembangkitan sinyal SPWM menggunakan gelombang referensi sinusoidal dan pembawa segitiga, termasuk perbandingan mendalam skema bipolar dan unipolar.</p>
  <details>
  <summary><h3>A. Indeks Modulasi Amplitudo ($m_a$) dan Indeks Modulasi Frekuensi ($m_f$)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan dua parameter kendali fundamental SPWM dan daerah kerjanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar pulsa, tegangan fundamental keluaran, dan memilih nilai $m_f$ agar harmonisa pita sisi mudah disaring.</p>
  <h4>Poin bahasan</h4><p>Definisi $m_a = \hat{V}_{\mathrm{ref}}/\hat{V}_{\mathrm{tri}}$; daerah linear ($0 < m_a \le 1$), overmodulasi ($m_a > 1$), dan transisi gelombang kotak; definisi $m_f = f_c / f_1$; sinkronisasi $m_f$ ganjil untuk menghilangkan harmonisa genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daerah linear ($m_a \le 1$), amplitudo puncak fundamental $V_{1,\mathrm{pk}} = m_a V_{\mathrm{dc}}$ (full-bridge) atau $m_a V_{\mathrm{dc}}/2$ (half-bridge). Nilai RMS: $V_{ab,1,\mathrm{rms}} = \frac{m_a V_{\mathrm{dc}}}{\sqrt{2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan $m_f$: (1) tentukan frekuensi jala $f_1$ (50/60 Hz), (2) pilih $f_c$ di atas batas pendengaran atau sesuai batas sakelar (misal 16–24 kHz), (3) pastikan $m_f$ bilangan bulat ganjil (misal $m_f = 321$ atau $401$) pada sinkron SPWM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 1 fasa full-bridge $V_{\mathrm{dc}} = 380\text{ V}$, $f_1 = 50\text{ Hz}$, $f_c = 16050\text{ Hz}$ ($m_f = 321$). Untuk target 230 Vrms: $m_a = \frac{230\sqrt{2}}{380} = 0{,}856$. Latihan: Jika $V_{\mathrm{dc}}$ turun ke 340 V, hitung $m_a$ baru untuk mempertahankan 230 Vrms (jawaban: $m_a = 0{,}957$, masih linear).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan daerah linear; distorsi overmodulasi diulas khusus pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi Subbab 3B (bipolar) dan 3C (unipolar); merujuk Erickson &amp; Maksimović (2020) dan Rashid (2014) §6.6.</p>
  <h4>Kesalahan umum</h4><p>Memilih $m_f$ bilangan genap atau tidak sinkron pada $m_f < 21$ sehingga muncul harmonisa sub-harmonik dan offset DC.</p>
  </details>
  <details>
  <summary><h3>B. SPWM Bipolar: Pola Pensaklaran dan Spektrum Harmonisanya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pensaklaran diagonal serentak dan distribusi pita sisi pada SPWM bipolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi frekuensi harmonisa dominan pada SPWM bipolar dan menghitung lompatan tegangan $\Delta v$ per transisi.</p>
  <h4>Poin bahasan</h4><p>Pasangan sakelar $(S_1, S_4)$ dan $(S_2, S_3)$ dikendalikan komplementer; tegangan keluaran berayun antara $+V_{\mathrm{dc}}$ dan $-V_{\mathrm{dc}}$ ($\Delta v = 2V_{\mathrm{dc}}$); harmonisa pita sisi muncul di $f_h = (j m_f \pm k) f_1$ dengan $j$ ganjil/$k$ genap dan $j$ genap/$k$ ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi harmonisa pita sisi utama pertama di sekitar $f_c$ ($j=1$): $f_c \pm 2f_1, f_c \pm 4f_1, \dots$. Rasio tegangan puncak pada $m_f$ (karier murni) terhadap $V_{\mathrm{dc}}$ bergantung pada fungsi Bessel $J_0(m_a \pi / 2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Riak arus induktor puncak-ke-puncak maksimum pada SPWM bipolar (full-bridge, beban filter $L_f$): $\Delta I_{L,\mathrm{max}} \approx \frac{V_{\mathrm{dc}}}{2 L_f f_c}$ (terjadi pada $v_o = 0$, $D = 0{,}5$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Full-bridge SPWM bipolar $V_{\mathrm{dc}} = 400\text{ V}$, $f_c = 20\text{ kHz}$, $L_f = 1\text{ mH}$: $\Delta I_{L,\mathrm{max}} = \frac{400}{2 \cdot 10^{-3} \cdot 20000} = 10{,}0\text{ A}_{\mathrm{pp}}$. Harmonisa dominan pertama muncul pada $20\text{ kHz}$, $19{,}9\text{ kHz}$, dan $20{,}1\text{ kHz}$ (untuk $f_1=50\text{ Hz}$). Latihan: Hitung $L_f$ minimum agar $\Delta I_{L,\mathrm{max}} \le 4\text{ A}_{\mathrm{pp}}$ (jawaban: $L_f = 2{,}5\text{ mH}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada topologi full-bridge satu fasa tanpa analisis EMI common-mode.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi SPWM unipolar (3C); merujuk Mohan, Undeland, &amp; Robbins (2003) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus riak bipolar untuk menghitung ukuran induktor skema unipolar sehingga induktor menjadi 2 kali lebih besar dari kebutuhan.</p>
  </details>
  <details>
  <summary><h3>C. SPWM Unipolar: Penggandaan Frekuensi Efektif dan Penekanan Riak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan pensaklaran dua sinyal referensi berlawanan fasa pada full-bridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan posisi harmonisa pada $2f_c$, pengurangan riak arus induktor, dan kompromi tegangan common-mode terhadap bumi.</p>
  <h4>Poin bahasan</h4><p>Sinyal referensi $+v_{\mathrm{ref}}$ untuk lengan A dan $-v_{\mathrm{ref}}$ untuk lengan B dibandingkan dengan satu pembawa $v_{\mathrm{tri}}$; keluaran tiga level ($+V_{\mathrm{dc}}, 0, -V_{\mathrm{dc}}$); pembatalan seluruh harmonisa di sekitar kelipatan ganjil $f_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi riak efektif $f_{\mathrm{eff}} = 2f_c$. Pita sisi harmonisa dominan bergeser ke $2f_c \pm f_1, 2f_c \pm 3f_1, \dots$. Riak arus induktor puncak-ke-puncak maksimum: $\Delta I_{L,\mathrm{max}} = \frac{V_{\mathrm{dc}}}{8 L_f f_c}$ (seperempat dari bipolar untuk $f_c$ yang sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk nilai riak arus maksimum yang sama $\Delta I_{L,\mathrm{max}}$, induktansi filter unipolar $L_{f,\mathrm{uni}} = \frac{1}{4} L_{f,\mathrm{bi}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kondisi sama ($V_{\mathrm{dc}} = 400\text{ V}$, $f_c = 20\text{ kHz}$, $L_f = 1\text{ mH}$), SPWM unipolar menghasilkan $\Delta I_{L,\mathrm{max}} = \frac{400}{8 \cdot 10^{-3} \cdot 20000} = 2{,}5\text{ A}_{\mathrm{pp}}$ (4 kali lebih kecil dari bipolar 10 A). Harmonisa utama muncul di $40\text{ kHz} \pm 50\text{ Hz}$. Latihan: Untuk $L_f = 0{,}5\text{ mH}$, hitung $\Delta I_{L,\mathrm{max}}$ pada unipolar (jawaban: $5{,}0\text{ A}_{\mathrm{pp}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi unipolar untuk pengurangan arus bocor kapasitif PV (topologi H5/HERIC dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan rugi dan pemilihan skema pada Subbab 3D dan 3E. Sumber rujukan: Holmes &amp; Lipo (2003), Bab 3; Erickson &amp; Maksimović (2020), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan SPWM unipolar standar pada inverter surya transformerless tanpa mengatasi lonjakan tegangan common-mode pada panel PV.</p>
  </details>
  <details>
  <summary><h3>D. SPWM Asimetris dan Simetris dalam Implementasi Mikrokontroler Digital</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori perbandingan analog dengan timer PWM pusat-sejajar (center-aligned) pada DSP/MCU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai register periode (PRD/ARR), nilai pembanding (CMP/CCR), dan penundaan sampling setengah periode.</p>
  <h4>Poin bahasan</h4><p>Regular-sampled PWM (simetris 1 pembaruan per $T_c$ versus asimetris 2 pembaruan per $T_c$); keterlambatan fasa efektif $T_c$ (simetris) vs $0{,}5 T_c$ (asimetris); counter up-down menghasilkan sinyal simetris alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai register periode timer: $\mathrm{ARR} = \frac{f_{\mathrm{clk}}}{2 f_c}$. Nilai pembanding: $\mathrm{CCR}(n) = \frac{\mathrm{ARR}}{2} \left[1 + m_a \sin\left(\frac{2\pi n}{m_f}\right)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $f_{\mathrm{clk}}$ dan $f_c$, (2) hitung ARR bulat, (3) evaluasi fungsi sinus atau LUT pada interupsi puncak/lembah counter, (4) batasi nilai CCR di rentang $[0, \mathrm{ARR}]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCU STM32/C2000 dengan $f_{\mathrm{clk}} = 100\text{ MHz}$, $f_c = 20\text{ kHz}$: $\mathrm{ARR} = \frac{100\times 10^6}{2 \cdot 20000} = 2500$. Saat $m_a = 0{,}8$ dan $\theta = 90^\circ$ ($\sin = 1$): $\mathrm{CCR} = 1250(1+0{,}8) = 2250$ (duty cycle 90%). Saat $\theta = 270^\circ$: $\mathrm{CCR} = 250$ (duty cycle 10%). Latihan: Hitung resolusi duty cycle dalam bit untuk $\mathrm{ARR} = 2500$ (jawaban: $\log_2(2500) \approx 11{,}29$ bit).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konfigurasi register PWM linier; implementasi loop arus dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori SPWM Bab 3 dengan praktik firmware pada Bab 10 (SVPWM digital). Sumber rujukan: Holmes &amp; Lipo (2003), Bab 3; Erickson &amp; Maksimović (2020), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui register CCR secara asinkron tanpa mode shadow register sehingga memicu pulsa sempit palsu (<em>glitch</em>) dan risiko shoot-through.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kuantitatif SPWM Bipolar versus Unipolar pada UPS 3 kVA</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan pemilihan skema modulasi dengan tabel neraca rugi, ukuran filter, dan EMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi total rugi daya dan biaya komponen magnetik antara skema bipolar dan unipolar untuk UPS 3 kVA.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $f_{\mathrm{eff}}$, $\Delta I_L$, ukuran inti induktor, rugi inti, rugi pensaklaran, serta amplitudo tegangan common-mode ($dv/dt$ ke bumi).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi inti induktor (Steinmetz sederhana): $P_{\mathrm{core}} \propto f_{\mathrm{eff}}^\alpha B_{\mathrm{pk}}^\beta$, dengan $B_{\mathrm{pk}} \propto \Delta I_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) tetapkan target riak arus 20%–30% $I_{o,\mathrm{pk}}$, (2) hitung $L_f$ dan volume inti untuk kedua skema, (3) verifikasi batas emisi common-mode sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 3 kVA ($V_{\mathrm{dc}}=400\text{ V}, f_c=20\text{ kHz}, I_{o,\mathrm{pk}}=18{,}4\text{ A}$, target riak 20% = 3,68 A). Bipolar butuh $L_f = \frac{400}{2\cdot 20000\cdot 3{,}68} = 2{,}72\text{ mH}$; unipolar butuh $L_f = \frac{400}{8\cdot 20000\cdot 3{,}68} = 0{,}68\text{ mH}$. Latihan: Jika bobot tembaga dan inti sebanding dengan $L_f^{0{,}75}$, hitung rasio berat inti unipolar terhadap bipolar (jawaban: $(0{,}25)^{0{,}75} = 0{,}354$, hemat 64,6%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan dengan inverter multi-level (NPC/T-type).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi referensi desain Bab 16 (UPS). Sumber rujukan: Holmes &amp; Lipo (2003), Bab 3; Erickson &amp; Maksimović (2020), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan tegangan common-mode saat memilih skema unipolar pada aplikasi tanpa transformator isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Inverter Tiga Fasa dan SPWM Tiga Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep VSI ke sistem tiga fasa enam sakelar, hubungan tegangan line-to-line versus fasa, serta sifat pembatalan alami harmonisa kelipatan tiga (triplen).</p>
  <details>
  <summary><h3>A. Arsitektur Jembatan Tiga Fasa Enam Sakelar (Six-Switch VSI)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keadaan pensaklaran valid dan hubungan tegangan fasa terhadap netral beban seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan tegangan fasa ($v_{an}, v_{bn}, v_{cn}$) dari tegangan kaki inverter ($v_{ao}, v_{bo}, v_{co}$) untuk delapan kombinasi pensaklaran.</p>
  <h4>Poin bahasan</h4><p>Tiga lengan (A, B, C) membentuk $2^3 = 8$ keadaan; 6 vektor aktif dan 2 vektor nol (000 dan 111); rumus tegangan titik netral mengambang $v_{no} = \frac{1}{3}(v_{ao}+v_{bo}+v_{co})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan fasa ke netral beban bintang seimbang: $v_{an} = \frac{2}{3}v_{ao} - \frac{1}{3}v_{bo} - \frac{1}{3}v_{co}$. Tegangan saluran: $v_{ab} = v_{ao} - v_{bo}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan aktif (100): $v_{ao}=V_{\mathrm{dc}}/2$, $v_{bo}=v_{co}=-V_{\mathrm{dc}}/2 \implies v_{an} = \frac{2}{3}V_{\mathrm{dc}}$, $v_{bn}=v_{cn}=-\frac{1}{3}V_{\mathrm{dc}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V_{\mathrm{dc}} = 600\text{ V}$, keadaan (100) menghasilkan $v_{an} = +400\text{ V}$, $v_{bn} = -200\text{ V}$, $v_{cn} = -200\text{ V}$, dan $v_{ab} = +600\text{ V}$. Latihan: Hitung $v_{an}, v_{bn}, v_{cn}$ untuk keadaan (110) dengan $V_{\mathrm{dc}} = 600\text{ V}$ (jawaban: $+200\text{ V}, +200\text{ V}, -400\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban bintang tiga kawat seimbang tanpa jalur netral keempat.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk Subbab 4B (six-step) dan Bab 9 (Space Vector PWM); merujuk TI SPRA524. (merujuk Rashid (2014); TI SPRA524 (1999)).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tegangan kaki terhadap titik tengah DC ($v_{ao}$) dengan tegangan fasa beban terhadap netral mengambang ($v_{an}$).</p>
  </details>
  <details>
  <summary><h3>B. Operasi Enam Langkah (Six-Step 180° Conduction Mode)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mode pensaklaran fundamental tiga fasa sebagai batas atas pemanfaatan tegangan bus DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan RMS saluran, tegangan fundamental, dan harmonisa orde ke-5, 7, 11, 13 pada mode six-step.</p>
  <h4>Poin bahasan</h4><p>Setiap sakelar menghantar selama $180^\circ$ listrik; perubahan keadaan setiap $60^\circ$; ketiadaan harmonisa kelipatan 3 pada tegangan saluran; pola harmonisa karakteristik $6k \pm 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan saluran RMS total: $V_{LL,\mathrm{rms}} = \sqrt{\frac{2}{3}} V_{\mathrm{dc}} \approx 0{,}8165 V_{\mathrm{dc}}$. Fundamental saluran: $V_{LL,1,\mathrm{rms}} = \frac{\sqrt{6}}{\pi} V_{\mathrm{dc}} \approx 0{,}7797 V_{\mathrm{dc}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>THD tegangan saluran six-step: $\mathrm{THD}_{V,LL} = \sqrt{\left(\frac{0{,}8165}{0{,}7797}\right)^2 - 1} \approx 31{,}08\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 fasa $V_{\mathrm{dc}} = 540\text{ V}$ mode six-step menghasilkan $V_{LL,\mathrm{rms}} = 440{,}9\text{ V}$, $V_{LL,1,\mathrm{rms}} = 421{,}0\text{ V}$, $V_5 = 84{,}2\text{ V}$, $V_7 = 60{,}1\text{ V}$. Latihan: Hitung $V_{\mathrm{dc}}$ minimum untuk memperoleh $V_{LL,1,\mathrm{rms}} = 400\text{ V}$ pada mode six-step (jawaban: $513{,}0\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mode konduksi $120^\circ$ (BLDC trapezium).</p>
  <h4>Keterkaitan</h4><p>Menjadi batas atas daerah overmodulasi yang diulas pada Bab 5 dan Bab 9. Sumber rujukan: Rashid (2014), §6.4; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan tegangan six-step memenuhi batas IEEE 519-2022 tanpa filter pasif besar.</p>
  </details>
  <details>
  <summary><h3>C. SPWM Tiga Fasa: Utilisasi Bus DC dan Syarat Kelipatan 3</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas linier maksimum SPWM tiga fasa dan alasan pemilihan $m_f$ ganjil kelipatan 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tegangan saluran maksimum pada daerah linier ($m_a = 1$) dan menjelaskan pembatalan harmonisa karier.</p>
  <h4>Poin bahasan</h4><p>Tiga gelombang referensi terpisah $120^\circ$ dibandingkan satu karier segitiga; $V_{LL,1,\mathrm{rms}} = \frac{\sqrt{3}}{2\sqrt{2}} m_a V_{\mathrm{dc}} \approx 0{,}6124 m_a V_{\mathrm{dc}}$; syarat $m_f = 3(2k+1)$ meniadakan harmonisa pembawa pada tegangan saluran.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas utilisasi bus DC SPWM linier dibanding six-step: $\frac{0{,}6124}{0{,}7797} = 78{,}54\%$. Untuk menghasilkan $400\text{ V}_{LL,\mathrm{rms}}$ pada $m_a = 1$, dibutuhkan $V_{\mathrm{dc}} = \frac{400}{0{,}6124} = 653{,}2\text{ V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan bus DC dengan margin 10% (misal $m_a \le 0{,}9$): $V_{\mathrm{dc}} = \frac{2\sqrt{2} V_{LL,\mathrm{rms}}}{\sqrt{3} m_a}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 3 fasa 400 Vrms ($50\text{ Hz}$), target $m_a = 0{,}90$: $V_{\mathrm{dc}} = \frac{2{,}828 \cdot 400}{1{,}732 \cdot 0{,}90} = 725{,}8\text{ V}$ (standar desain industri: 750–800 V). Latihan: Untuk sistem 208 Vrms ($60\text{ Hz}$) pada $m_a = 0{,}85$, hitung $V_{\mathrm{dc}}$ (jawaban: $399{,}6\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Tanpa injeksi harmonisa ke-3 (THIPWM dibahas pada Bab 5).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 5 (injeksi harmonisa ke-3) dan Bab 9 (SVPWM). Sumber rujukan: Rashid (2014), §6.4; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $V_{\mathrm{dc}} = \sqrt{2} V_{LL} = 566\text{ V}$ untuk sistem 400 V tanpa menyadari SPWM linier membutuhkan minimal 653 V.</p>
  </details>
  <details>
  <summary><h3>D. Pembatalan Harmonisa Triplen dan Efek Beban Tak Seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat harmonisa ke-3, ke-9, dan ke-15 menghilang di sisi saluran serta kapan muncul kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perbedaan jalur arus urutan nol pada sistem tiga kawat versus empat kawat (netral terhubung).</p>
  <h4>Poin bahasan</h4><p>Harmonisa urutan nol (triplen) sefasa di ketiga lengan sehingga $v_{ab,3} = v_{ao,3} - v_{bo,3} = 0$; namun pada inverter UPS empat kawat (<em>3-phase 4-wire</em>) dengan beban tak seimbang, arus netral membawa jumlah harmonisa triplen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem 4 kawat, arus netral: $i_N(t) = i_a(t) + i_b(t) + i_c(t) = 3 \sum_{k=1}^{\infty} I_{3k} \sin(3k\omega_1 t + \phi_{3k})$. Untuk beban nonlinier komputer kantor, $I_N$ dapat mencapai $1{,}5$–$1{,}73\times I_{\mathrm{fasa}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa apakah topologi menggunakan 3 kaki + transformator delta atau 4 kaki (4-leg), (2) hitung kapasitas konduktor dan sakelar lengan netral sebesar minimal $1{,}5\times$ rating arus fasa untuk beban UPS IT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 3 fasa 4 kawat 30 kVA ($400\text{ V}_{LL}$, $I_{\mathrm{fasa}} = 43{,}3\text{ A}_{\mathrm{rms}}$) menyuplai beban penyearah dengan $I_3/I_1 = 45\%$. Arus harmonisa ke-3 pada netral: $I_{N,3} = 3 \cdot (0{,}45 \cdot 43{,}3) = 58{,}5\text{ A}_{\mathrm{rms}}$ (lebih besar dari arus fasa!). Latihan: Jika $I_3/I_1 = 30\%$, hitung $I_{N,3}$ (jawaban: $39{,}0\text{ A}_{\mathrm{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku arus urutan nol di sisi inverter; transformator zig-zag distribusi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung untuk arsitektur UPS 3 fasa pada Bab 16. Sumber rujukan: Rashid (2014), §6.4; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan ukuran konduktor atau IGBT lengan netral di bawah rating fasa pada UPS 4 kawat.</p>
  </details>
  <details>
  <summary><h3>E. Topologi Inverter Tiga Fasa Empat Lengan (Four-Leg Inverter)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kendali aktif tegangan netral untuk beban satu fasa yang tidak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan inverter 3 fasa split-capacitor versus 4-leg dalam hal ukuran kapasitor DC-link dan kualitas regulasi tegangan fasa.</p>
  <h4>Poin bahasan</h4><p>Lengan ke-4 dikendalikan untuk menahan tegangan titik netral terhadap ketimpangan beban; pengurangan drastis kapasitansi DC-link dibanding split-capacitor; kemampuan operasi pada beban 100% tidak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada split-capacitor dengan ketidakseimbangan arus $\Delta I$, riak tegangan titik tengah: $\Delta V_{\mathrm{mid}} = \frac{\Delta I}{2\pi f_1 C_{\mathrm{mid}}}$. Pada 4-leg, arus ketidakseimbangan dialirkan langsung melalui lengan ke-4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan arus ketidakseimbangan maksimum $\Delta I_{\mathrm{max}}$; bila $C_{\mathrm{mid}}$ melebihi batas biaya/volume, pilih arsitektur 4-leg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 fasa 15 kVA melayani beban 1 fasa 5 kVA hanya di fasa A ($I_A = 21{,}7\text{ A}_{\mathrm{rms}}$). Dengan split-capacitor $C_1 = C_2 = 2200\,\mu\text{F}$ ($C_{\mathrm{mid}} = 4400\,\mu\text{F}$), riak tegangan netral puncak-ke-puncak: $\Delta V_{\mathrm{mid}} = \frac{21{,}7\sqrt{2}}{\pi \cdot 50 \cdot 4400\times 10^{-6}} = 44{,}4\text{ V}_{\mathrm{pp}}$ (terlalu besar!). Latihan: Hitung $C_{\mathrm{mid}}$ agar riak $\le 10\text{ V}_{\mathrm{pp}}$ (jawaban: $19{,}5\text{ mF}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modulasi 3D-SVPWM rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan aplikasi UPS tiga fasa beban tidak seimbang pada Bab 16. Sumber rujukan: Rashid (2014), §6.4; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Memakai split-capacitor kecil untuk UPS 3 fasa kantor yang dominan disambung ke beban 1 fasa acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teknik Peningkatan Utilisasi Bus DC: Injeksi Harmonisa Ketiga dan Overmodulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memaksimalkan tegangan keluaran inverter tiga fasa tanpa menaikkan tegangan bus DC melalui THIPWM, DPWM, dan analisis daerah overmodulasi.</p>
  <details>
  <summary><h3>A. Injeksi Harmonisa Ketiga (THIPWM) untuk Kenaikan Tegangan 15,47%</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mekanisme pendataran puncak gelombang referensi tanpa mendistorsi tegangan saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan amplitudo injeksi optimum $k_3 = 1/6$ dan membuktikan kenaikan indeks modulasi linier menjadi $m_{a,\mathrm{max}} = 2/\sqrt{3} \approx 1{,}1547$.</p>
  <h4>Poin bahasan</h4><p>Referensi baru $v_{a}^* = m_a \left[\sin\theta + \frac{1}{6}\sin(3\theta)\right]$; titik puncak turun dari $1{,}0$ ke $\frac{\sqrt{3}}{2} = 0{,}866$; sifat urutan nol saling meniadakan pada tegangan line-to-line.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai puncak fungsi $f(\theta) = \sin\theta + k_3\sin(3\theta)$ mencapai minimum mutlak $\frac{\sqrt{3}}{2}$ saat $k_3 = \frac{1}{6}$. Oleh karena itu $m_a$ dapat dinaikkan hingga $\frac{2}{\sqrt{3}} \approx 1{,}1547$ sebelum menyentuh puncak karier $\pm 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan saluran RMS maksimum THIPWM: $V_{LL,1,\mathrm{rms}} = \frac{1}{\sqrt{2}} V_{\mathrm{dc}} \approx 0{,}7071 V_{\mathrm{dc}}$ (naik 15,47% dari $0{,}6124 V_{\mathrm{dc}}$). Untuk $400\text{ V}_{LL,\mathrm{rms}}$, bus DC minimum turun dari $653{,}2\text{ V}$ ke $565{,}7\text{ V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 3 fasa 400 Vrms dengan bus DC 600 V. Pada SPWM biasa, $m_a$ butuh $400/(0{,}6124 \cdot 600) = 1{,}089$ (sudah overmodulasi!). Dengan THIPWM ($k_3=1/6$), nilai puncak referensi hanya $1{,}089 \cdot 0{,}866 = 0{,}943 < 1{,}0$ (sepenuhnya linear!). Latihan: Evaluasi $f(\theta)$ pada $\theta = 60^\circ$ untuk $k_3=1/6$ (jawaban: $0{,}866 + 0 = 0{,}866$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk beban tiga kawat tanpa jalur netral keempat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan SPWM tiga fasa (Bab 4) dengan kesetaraan SVPWM (Bab 9). Sumber rujukan: Holmes &amp; Lipo (2003), Bab 5–6; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan injeksi harmonisa ke-3 pada inverter empat kawat karena akan menyebabkan tegangan harmonisa ke-3 besar di terminal fasa ke netral.</p>
  </details>
  <details>
  <summary><h3>B. Injeksi Sinyal Offset Min-Max (Kesetaraan dengan SVPWM)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan metode injeksi zero-sequence berbasis tegangan sesaat minimum dan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sinyal offset $v_{\mathrm{off}}$ dari tiga referensi fasa dan membuktikan identitasnya dengan Space Vector PWM.</p>
  <h4>Poin bahasan</h4><p>Rumus $v_{\mathrm{off}} = -\frac{1}{2}(\max(v_a, v_b, v_c) + \min(v_a, v_b, v_c))$; bentuk gelombang referensi berbentuk pelana (<em>saddle wave</em>); kesederhanaan implementasi pada MCU tanpa perhitungan sektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi termodifikasi: $v_x' = v_x + v_{\mathrm{off}}$ untuk $x \in \{a, b, c\}$. Tegangan keluaran line-to-line identik 100% dengan $v_a - v_b$, sedangkan utilisasi bus DC mencapai batas $2/\sqrt{3}$ ($0{,}7071 V_{\mathrm{dc}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur digital tiap siklus PWM: (1) hitung $v_a, v_b, v_c$, (2) cari nilai $\max$ dan $\min$, (3) hitung $v_{\mathrm{off}} = -0{,}5(\max+\min)$, (4) tambahkan ke ketiga fasa lalu skala ke register CCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $\theta = 30^\circ$ dengan $m_a = 1{,}0$: $v_a = 0{,}500$, $v_b = -1{,}000$, $v_c = 0{,}500$. Maka $\max = 0{,}500$, $\min = -1{,}000$, $v_{\mathrm{off}} = +0{,}250$. Hasil: $v_a' = 0{,}750$, $v_b' = -0{,}750$, $v_c' = 0{,}750$. Latihan: Hitung $v_a', v_b', v_c'$ pada $\theta = 90^\circ, m_a = 1{,}0$ (jawaban: $v_a=1, v_b=-0{,}5, v_c=-0{,}5 \implies v_{\mathrm{off}}=-0{,}25 \implies 0{,}75, -0{,}75, -0{,}75$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada inverter dua level tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual langsung menuju Bab 9 (SVPWM); merujuk TI SPRA524. (merujuk Holmes &amp; Lipo (2003); Mohan et al. (2003)).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan offset $v_{\mathrm{off}}$ tanpa memeriksa batas saturasi saat overmodulasi.</p>
  </details>
  <details>
  <summary><h3>C. Discontinuous PWM (DPWM) untuk Penurunan Rugi Pensaklaran 33%</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan efisiensi inverter melalui penguncian satu lengan sakelar ke rel DC positif atau negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan rugi pensaklaran DPWM1 terhadap CPWM/SVPWM pada faktor daya mendekati satu.</p>
  <h4>Poin bahasan</h4><p>Setiap lengan diklem (tidak switching) selama $120^\circ$ dalam satu periode ($60^\circ$ ke $+V_{\mathrm{dc}}/2$ dan $60^\circ$ ke $-V_{\mathrm{dc}}/2$); variasi DPWM0, DPWM1, DPWM2 sesuai sudut faktor daya beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan rata-rata rugi pensaklaran efektif: $\frac{P_{\mathrm{sw,DPWM}}}{P_{\mathrm{sw,CPWM}}} = \frac{2}{3} \approx 66{,}7\%$ (penghematan 33,3% saat $\mathrm{PF} = 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada DPWM1, klem terjadi tepat di sekitar puncak arus fasa untuk beban $\mathrm{PF} = 1$. Untuk beban induktif $\mathrm{PF} = 0{,}866$ (sudut $30^\circ$), gunakan DPWM2 agar klem sejajar puncak arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya 10 kW menggunakan CPWM dengan rugi pensaklaran total $P_{\mathrm{sw}} = 120\text{ W}$ pada $\mathrm{PF}=1$. Beralih ke DPWM1 memangkas rugi pensaklaran menjadi $\frac{2}{3} \cdot 120 = 80\text{ W}$ (efisiensi naik $+0{,}4\%$). Latihan: Hitung penghematan daya jika inverter 20 kW memiliki $P_{\mathrm{sw,CPWM}} = 210\text{ W}$ (jawaban: hemat $70\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Performa harmonisa arus pada indeks modulasi rendah ($m_a < 0{,}5$) lebih buruk dari CPWM sehingga perlu peralihan dinamis.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada Bab 17 (optimasi efisiensi solar inverter daya menengah). Sumber rujukan: Holmes &amp; Lipo (2003), Bab 5–6; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan DPWM1 pada beban motor induktif berat ($\mathrm{PF} = 0{,}6$) tanpa menggeser fase klem sehingga sakelar tetap berpindah di sekitar arus puncak.</p>
  </details>
  <details>
  <summary><h3>D. Daerah Overmodulasi ($1{,}0 < m_a \le 3{,}24$) dan Munculnya Harmonisa Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemotongan puncak referensi dan pertumbuhan harmonisa ke-5, 7, 11 saat masuk daerah non-linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan non-linear antara $m_a$ dan tegangan fundamental keluaran serta memetakan batas transisi menuju mode six-step.</p>
  <h4>Poin bahasan</h4><p>Pemotongan (<em>clipping</em>) puncak gelombang referensi saat $|v_{\mathrm{ref}}| > |v_{\mathrm{tri}}|$; hubungan gain fundamental melengkung (saturasi bertahap); kenaikan tajam harmonisa orde 5 dan 7; hilangnya respon linear pengontrol arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas teoritis SPWM menuju gelombang kotak (six-step): $V_{1,\mathrm{pk}}$ meningkat dari $V_{\mathrm{dc}}/2$ (pada $m_a=1$) menuju $\frac{2}{\pi}V_{\mathrm{dc}}$ (pada $m_a \ge 3{,}24$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: bila sistem harus menopang lonjakan sementara melewati $m_a=1$, terapkan tabel linearisasi gain agar loop tegangan/arus tidak berosilasi akibat penurunan penguatan efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $V_{\mathrm{dc}} = 540\text{ V}$, inverter 3 fasa SPWM murni pada $m_a = 1$ memberi $V_{LL,1,\mathrm{rms}} = 330{,}7\text{ V}$. Saat dipaksa ke six-step ($m_a \ge 3{,}24$), keluaran naik menjadi $421{,}0\text{ V}$ (+27,3%), tetapi $\mathrm{THD}_{V,LL}$ melonjak ke 31,1%. Latihan: Tentukan berapa persen tambahan tegangan fundamental dari THIPWM ($0{,}7071$) ke six-step ($0{,}7797$) (jawaban: $+10{,}27\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma dual-mode overmodulation berbasis vektor ruang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas operasi pada Bab 4 dan menjadi catatan kehati-hatian pada Bab 11. Sumber rujukan: Holmes &amp; Lipo (2003), Bab 5–6; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan regulator PI mendorong $m_a$ masuk ke overmodulasi tanpa <em>anti-windup</em> sehingga menimbulkan distorsi berat dan trip arus lebih.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Skema Modulasi Berbasis Target Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks keputusan pemilihan antara SPWM, THIPWM, DPWM, dan SHE berdasarkan daya, THD, dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan skema modulasi optimal untuk UPS kantor 5 kVA, solar inverter 50 kW, dan drive daya besar 500 kW.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tiga parameter: utilisasi bus DC, rugi pensaklaran, dan kompleksitas pemrograman DSP/MCU.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi relatif bus DC terhadap six-step: SPWM linier = 78,5%; THIPWM/SVPWM/DPWM linier = 90,7%; Six-step = 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) sistem 4 kawat $\implies$ SPWM murni; (2) sistem 3 kawat daya menengah $\implies$ SVPWM/THIPWM atau DPWM1; (3) frekuensi sakelar sangat terbatas ($< 1\text{ kHz}$) $\implies$ SHE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solar inverter 3 fasa 50 kW tanpa netral beroperasi pada $\mathrm{PF}=1$ dengan target $\eta_{\mathrm{EU}} > 98{,}5\%$. Pemilihan DPWM1 pada beban $>50\%$ dan SVPWM pada beban $<50\%$ memaksimalkan efisiensi sekaligus menjaga $\mathrm{THD}_I < 3\%$. Latihan: Skema mana yang wajib dipilih untuk UPS 3 fasa 4 kawat? (jawaban: SPWM murni per fasa tanpa injeksi triplen).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup topologi dua level.</p>
  <h4>Keterkaitan</h4><p>Rangkuman paruh pertama (Bab 1–5) sebelum masuk ke analisis spektral THD di Bab 6. Sumber rujukan: Holmes &amp; Lipo (2003), Bab 5–6; Mohan et al. (2003), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu skema modulasi tunggal untuk seluruh spektrum beban tanpa menyesuaikan profil rugi dan kebutuhan netral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Spektral, Fungsi Bessel, dan Total Harmonic Distortion (THD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan matematika formal deret Fourier ganda pada sinyal PWM, interpretasi standar IEEE 519-2022, dan perhitungan faktor distorsi tertimbang (WTHD).</p>
  <details>
  <summary><h3>A. Pengantar Deret Fourier Ganda untuk Sinyal PWM Alami</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur harmonisa pembawa dan pita sisi menggunakan indeks dua dimensi $(m, n)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi frekuensi harmonisa pembawa dan pita sisi menggunakan fungsi Bessel jenis pertama $J_n(x)$.</p>
  <h4>Poin bahasan</h4><p>Variabel sudut karier $x = \omega_c t$ dan sudut referensi $y = \omega_1 t$; tiga kelompok harmonisa: baseband ($m=0$), harmonisa karier ($n=0$), dan pita sisi ($m\ge 1, n\neq 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo harmonisa pita sisi pada SPWM bipolar (natural sampling): $V_{m,n} = \frac{4V_{\mathrm{dc}}}{m\pi} J_n\left(m\frac{\pi}{2} m_a\right) \sin\left((m+n)\frac{\pi}{2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi indeks $m$ (kelipatan $f_c$) dan $n$ (offset $f_1$), (2) periksa faktor $\sin((m+n)\pi/2)$: bernilai nol bila $m+n$ genap, (3) evaluasi $J_n(m\pi m_a / 2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SPWM bipolar $m_a = 0{,}8$, evaluasi komponen karier utama ($m=1, n=0$): argumen $z = 1 \cdot \frac{\pi}{2} \cdot 0{,}8 = 1{,}2566$. Dengan $J_0(1{,}2566) \approx 0{,}6426$, maka $V_{1,0} = \frac{4V_{\mathrm{dc}}}{\pi}(0{,}6426) = 0{,}818 V_{\mathrm{dc}}$! Latihan: Tentukan apakah harmonisa $(m=1, n=1)$ ada pada SPWM bipolar (jawaban: $\sin(2\pi/2)=0$, tidak ada).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada natural sampling; regular sampling menambah suku koreksi Bessel kecil.</p>
  <h4>Keterkaitan</h4><p>Dasar matematis untuk perancangan filter LC pada Bab 7 dan 8; merujuk Holmes &amp; Lipo (2003) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan harmonisa pita sisi $(m=1, n=\pm 2)$ dan hanya mengira frekuensi harmonisa tunggal tepat di $f_c$.</p>
  </details>
  <details>
  <summary><h3>B. Weighted Total Harmonic Distortion (WTHD) untuk Beban Induktif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan metrik distorsi yang langsung berkorelasi dengan arus harmonisa motor dan filter induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\mathrm{WTHD}$ dari spektrum tegangan dan membandingkannya dengan $\mathrm{THD}_V$ mentah.</p>
  <h4>Poin bahasan</h4><p>Pembobotan $1/h$ mencerminkan impedansi induktif $X_L = h\omega_1 L$; mengapa $\mathrm{THD}_V$ PWM mentah selalu besar ($>50\%$) tetapi arus bebannya halus ($\mathrm{THD}_I < 3\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi WTHD: $\mathrm{WTHD} = \frac{\sqrt{\sum_{h=2}^{\infty} (V_h / h)^2}}{V_1} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) lakukan FFT tegangan keluaran inverter sebelum filter, (2) bagi setiap magnitudo $V_h$ dengan ordenya $h$, (3) hitung akar jumlah kuadrat dibagi $V_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tegangan sebelum filter memiliki $V_5/V_1 = 20\%$ (gelombang kotak) vs $V_{400}/V_1 = 80\%$ (PWM 20 kHz, $f_1=50\text{ Hz}$). Kontribusi WTHD dari $V_5$ adalah $20/5 = 4{,}0\%$, sedangkan dari $V_{400}$ hanya $80/400 = 0{,}20\%$! Latihan: Hitung kontribusi WTHD dari harmonisa $V_{200}/V_1 = 60\%$ (jawaban: $0{,}30\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan $\mathrm{THD}_V$ di terminal beban setelah filter LC.</p>
  <h4>Keterkaitan</h4><p>Penghubung konseptual langsung menuju perancangan frekuensi sudut filter $f_{\mathrm{res}}$ pada Bab 7. Sumber rujukan: IEEE Std 519-2022; IEC 61000-4-7; Holmes &amp; Lipo (2003), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menolak desain PWM hanya karena $\mathrm{THD}_V$ tanpa filter terbaca 70%–100%.</p>
  </details>
  <details>
  <summary><h3>C. Batas Distorsi Harmonisa Menurut IEEE Std 519-2022</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan batas resmi tegangan THD dan arus TDD pada titik sambung bersama (PCC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan $\mathrm{THD}_I$ dari $\mathrm{TDD}$ dan menentukan batas harmonisa di PCC berdasarkan rasio hubung singkat $I_{SC}/I_L$.</p>
  <h4>Poin bahasan</h4><p>Tabel batas tegangan IEEE 519-2022 (THD $\le 8{,}0\%$ untuk $V \le 1{,}0\text{ kV}$, individu $\le 5{,}0\%$); definisi Total Demand Distortion ($\mathrm{TDD}$); perubahan edisi 2022 untuk harmonisa genap orde 2, 4, 6 (50% dari batas ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi TDD: $\mathrm{TDD} = \frac{\sqrt{\sum_{h=2}^{50} I_h^2}}{I_L} \times 100\%$, di mana $I_L$ adalah arus beban permintaan maksimum (rata-rata 12 bulan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur/hitung $I_{SC}$ dari impedansi trafo ($I_{SC} \approx I_{\mathrm{rated}}/Z_{\mathrm{pu}}$), (2) hitung rasio $I_{SC}/I_L$, (3) baca batas TDD (5% untuk $<20$, 8% untuk 20–50, 12% untuk 50–100, 15% untuk 100–1000, 20% untuk $>1000$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fasilitas 400 V dengan trafo 500 kVA ($Z = 4\% \implies I_{SC} = 18{,}0\text{ kA}$) dan beban puncak $I_L = 500\text{ A}$ memiliki $I_{SC}/I_L = 36$. Batas TDD adalah $8{,}0\%$ dan harmonisa $h < 11$ maksimal $7{,}0\%$. Saat beban ringan 50 A dengan arus harmonisa 5 A: $\mathrm{THD}_I = 10\%$ (terlihat besar), tetapi $\mathrm{TDD} = 5/500 = 1{,}0\%$ (lulus!). Latihan: Tentukan batas TDD bila $I_{SC}/I_L = 15$ (jawaban: $5{,}0\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji sertifikasi grid-tie lokal (diserahkan ke Buku 10 Integrasi PLTS dan Grid Code).</p>
  <h4>Keterkaitan</h4><p>Tolok ukur resmi untuk verifikasi desain UPS dan solar inverter pada Bab 16–17; merujuk IEEE Std 519-2022. (merujuk IEEE Std 519-2022 (2022); IEC 61000-4-7 (2002)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mathrm{THD}_I$ saat beban ringan 10% untuk menyatakan inverter gagal memenuhi IEEE 519-2022.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Spektrum FFT dengan Osiloskop dan Power Analyzer</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan bocor spektral (<em>spectral leakage</em>) dan aliasing saat memverifikasi THD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi pencuplikan ($f_s$), panjang jendela akuisisi, dan batas resolusi frekuensi ($\Delta f$).</p>
  <h4>Poin bahasan</h4><p>Teorema Nyquist ($f_s > 2 f_{\mathrm{max}}$); sinkronisasi jendela tepat sejumlah bulat siklus fundamental (pengukuran koheren); penggunaan jendela Hanning bila tidak sinkron; standar IEC 61000-4-7 (jendela 200 ms untuk 10 siklus 50 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi frekuensi FFT: $\Delta f = \frac{f_s}{N} = \frac{1}{T_{\mathrm{win}}}$. Untuk standar IEC 61000-4-7: $T_{\mathrm{win}} = 0{,}2\text{ s} \implies \Delta f = 5\text{ Hz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pasang probe diferensial tegangan terisolasi sesuai kategori CAT III, (2) atur filter anti-aliasing, (3) tangkap 10 siklus penuh (50 Hz) atau 12 siklus (60 Hz), (4) hitung RMS tiap harmonisa hingga orde 50.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran inverter 50 Hz dengan $T_{\mathrm{win}} = 200\text{ ms}$ dan $f_s = 100\text{ kS/s}$ menghasilkan $N = 20000$ sampel, resolusi $\Delta f = 5\text{ Hz}$, dan batas Nyquist $50\text{ kHz}$ (cukup menangkap harmonisa ke-50 di 2,5 kHz serta karier PWM 20 kHz). Latihan: Berapa $N$ minimum untuk $T_{\mathrm{win}} = 200\text{ ms}$ bila ingin Nyquist di 100 kHz? (jawaban: $40000$ sampel).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada instrumentasi laboratorium tegangan rendah ($\le 1000\text{ V}$).</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan langsung pada Bab 18 (pengujian dan validasi prototipe). Sumber rujukan: IEEE Std 519-2022; IEC 61000-4-7; Holmes &amp; Lipo (2003), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan probe osiloskop ground-referenced standar pada keluaran inverter full-bridge sehingga menyebabkan hubung singkat lewat kabel ground.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Akibat Dead-Time pada Spektrum Frekuensi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tambahan harmonisa orde 5, 7, 11 yang muncul dari penyisipan waktu mati (blanking time).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat tegangan rata-rata akibat dead-time $t_d$ dan kontribusinya terhadap $\mathrm{THD}_V$.</p>
  <h4>Poin bahasan</h4><p>Pergeseran lebar pulsa sebanding dengan polaritas arus beban; munculnya harmonisa ke-3 (1 fasa) atau ke-5, 7 (3 fasa) meskipun $m_a$ berada di daerah linear; efek memburuk pada frekuensi sakelar tinggi dan tegangan bus DC rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tegangan per lengan inverter: $\Delta V_d = f_c t_d V_{\mathrm{dc}} \cdot \mathrm{sgn}(i_o)$. Nilai puncak komponen fundamental galat (full-bridge): $V_{\mathrm{err},1} = \frac{4}{\pi} (2 f_c t_d V_{\mathrm{dc}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung rasio galat $2 f_c t_d$, (2) kalikan $V_{\mathrm{dc}}$ untuk mendapatkan drop tegangan efektif, (3) terapkan kompensasi perangkat lunak (Bab 10) jika galat $> 2\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Full-bridge $V_{\mathrm{dc}} = 400\text{ V}$, $f_c = 20\text{ kHz}$, $t_d = 1{,}0\,\mu\text{s}$: $2 f_c t_d = 0{,}04$ (4%). Drop tegangan rata-rata per setengah siklus: $0{,}04 \cdot 400 = 16{,}0\text{ V}$, menimbulkan distorsi harmonisa ke-3 sebesar $\frac{16\cdot 4}{3\pi} = 6{,}79\text{ V}$ (~2,1% dari $V_1 = 325\text{ V}$). Latihan: Jika $t_d$ dipangkas menjadi $0{,}25\,\mu\text{s}$ (pakai GaN/SiC), hitung $V_3$ (jawaban: $1{,}70\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis polaritas ideal di luar daerah zero-crossing clamp.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis THD (Bab 6) dengan mekanisme kompensasi dead-time (Bab 10). Sumber rujukan: IEEE Std 519-2022; IEC 61000-4-7; Holmes &amp; Lipo (2003), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $f_c$ dari 10 kHz ke 40 kHz sambil mempertahankan dead-time $1{,}5\,\mu\text{s}$ sehingga THD justru memburuk drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perancangan Filter Keluaran LC untuk Inverter Stand-Alone</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis perancangan filter pasif LC orde dua guna menghasilkan tegangan gelombang sinus murni dengan THD di bawah 3%.</p>
  <details>
  <summary><h3>A. Fungsi Alih Filter LC dan Pemilihan Frekuensi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria penempatan frekuensi resonansi $f_r$ di antara frekuensi fundamental dan frekuensi karier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fungsi alih tegangan $G(s) = V_o(s)/V_{\mathrm{inv}}(s)$ dan memilih rentang optimal $f_r$.</p>
  <h4>Poin bahasan</h4><p>Aturan emas $10 f_1 \le f_r \le f_{\mathrm{eff}} / 10$; pelemahan $-40\text{ dB/dekade}$ di atas $f_r$; kompromi antara respon transien beban dan ukuran $L_f, C_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi: $f_r = \frac{1}{2\pi\sqrt{L_f C_f}}$. Fungsi alih tanpa beban: $G(s) = \frac{1}{s^2 L_f C_f + 1}$. Rasio redaman beban resistif $R_L$: $\zeta = \frac{1}{2 R_L}\sqrt{\frac{L_f}{C_f}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $f_1$ dan $f_{\mathrm{eff}}$, (2) pilih $f_r$ di rentang $0{,}1 f_{\mathrm{eff}}$ (misal $f_r = 1{,}5$–$2{,}5\text{ kHz}$ untuk $f_{\mathrm{eff}} = 20$–$40\text{ kHz}$), (3) hitung produk $L_f C_f = \frac{1}{(2\pi f_r)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 1 fasa unipolar $f_c = 20\text{ kHz}$ ($f_{\mathrm{eff}} = 40\text{ kHz}$), $f_1 = 50\text{ Hz}$. Pilih $f_r = 1{,}6\text{ kHz}$ ($32 f_1$ dan $f_{\mathrm{eff}}/25$). Redaman pada $40\text{ kHz}$: $20\log_{10}((1{,}6/40)^2) = -55{,}9\text{ dB}$ (sisa riak $< 0{,}2\%$). Latihan: Hitung produk $L_f C_f$ untuk $f_r = 2\text{ kHz}$ (jawaban: $6{,}33\times 10^{-9}\text{ s}^2$).</p>
  <h4>Batas Cakupan</h4><p>Khusus filter LC inverter stand-alone (UPS/off-grid); filter LCL grid-tie dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan induktor (7B) dan kapasitor (7C); merujuk Rashid (2014) dan Mohan et al. (2003).</p>
  <h4>Kesalahan umum</h4><p>Menaruh $f_r$ terlalu dekat ke $f_c/3$ sehingga riak tegangan keluaran melampaui batas THD.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Nilai Induktansi Filter ($L_f$) dan Batas Drop Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan batas riak arus induktor terhadap jatuh tegangan fundamental pada beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $L_f$ dari kriteria riak arus (20%–30% arus puncak) serta memverifikasi drop tegangan $\le 5\%$ pada beban penuh.</p>
  <h4>Poin bahasan</h4><p>Riak arus puncak-ke-puncak; saturasi inti magnetik pada $I_{\mathrm{pk}} = I_{o,\mathrm{pk}} + \Delta I_L / 2$; drop tegangan reaktif $\Delta V_L = 2\pi f_1 L_f I_{o,\mathrm{rms}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk SPWM unipolar: $L_f = \frac{V_{\mathrm{dc}}}{8 f_c \Delta I_{L,\mathrm{max}}}$. Syarat drop tegangan fundamental: $X_{L,1} = 2\pi f_1 L_f \le 0{,}05 \cdot \frac{V_{o,\mathrm{rms}}}{I_{o,\mathrm{rms}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $L_f$ dari batas $\Delta I_L = 0{,}25 I_{o,\mathrm{pk}}$, (2) hitung $X_{L,1}$ dan cek persentase drop tegangan, (3) pastikan inti tidak saturasi pada $1{,}25 I_{\mathrm{pk}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 kW, 230 Vrms ($I_{o,\mathrm{rms}} = 13{,}0\text{ A}$, $I_{o,\mathrm{pk}} = 18{,}4\text{ A}$), $V_{\mathrm{dc}} = 400\text{ V}$, unipolar $f_c = 20\text{ kHz}$. Target $\Delta I_L = 0{,}25 \cdot 18{,}4 = 4{,}6\text{ A}$: $L_f = \frac{400}{8\cdot 20000\cdot 4{,}6} = 0{,}543\text{ mH}$ (pilih 0,56 mH). Cek drop: $X_{L,1} = 2\pi\cdot 50\cdot 0{,}56\times 10^{-3} = 0{,}176\,\Omega \implies \Delta V_L = 2{,}29\text{ V}$ (1,0% dari 230 V, sangat baik). Latihan: Hitung arus saturasi desain $1{,}25 I_{\mathrm{pk}}$ (jawaban: $1{,}25(18{,}4 + 2{,}3) = 25{,}9\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi induktor memiliki karakteristik linier hingga arus puncak beban.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penentuan kapasitor $C_f$ pada Subbab 7C. Sumber rujukan: Mohan et al. (2003), Bab 8; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih $L_f$ terlalu besar ($>10\%$ drop tegangan) sehingga inverter kehilangan kemampuan menghasilkan 230 Vrms saat bus DC turun.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Kapasitansi Filter ($C_f$) dan Batas Arus Reaktif Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $C_f$ untuk meredam riak tegangan tanpa membebani inverter dengan arus reaktif berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $C_f$ maksimum dari batas arus reaktif 5%–10% $I_{o,\mathrm{rms}}$ serta verifikasi rating kapasitor film AC.</p>
  <h4>Poin bahasan</h4><p>Daya reaktif $Q_c = 2\pi f_1 C_f V_o^2$; pemakaian kapasitor film polypropylene (MKP/X2) untuk riak frekuensi tinggi dan stabilitas suhu; pengaruh $C_f$ terhadap arus konduksi tanpa beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas kapasitansi: $C_f \le \frac{k_q P_o}{2\pi f_1 V_{o,\mathrm{rms}}^2}$ dengan $k_q \in [0{,}03, 0{,}08]$. Nilai riak tegangan: $\Delta V_{o,\mathrm{pp}} \approx \frac{\Delta I_L}{8 f_{\mathrm{eff}} C_f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $C_f$ dari $f_r$ dan $L_f$ terpilih, (2) verifikasi $Q_c / P_o \le 5\%$–8%, (3) periksa rating tegangan AC RMS dan $dv/dt$ kapasitor film.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh 7B ($L_f = 0{,}56\text{ mH}, f_r = 1{,}6\text{ kHz}$): $C_f = \frac{1}{(2\pi\cdot 1600)^2 \cdot 0{,}56\times 10^{-3}} = 17{,}67\,\mu\text{F}$ (pilih $15\,\mu\text{F}$ atau $18\,\mu\text{F}$ MKP). Cek daya reaktif ($18\,\mu\text{F}$, 230 V, 50 Hz): $Q_c = 2\pi\cdot 50\cdot 18\times 10^{-6}\cdot 230^2 = 299\text{ VAR}$ (10% dari 3 kW, batas atas). Latihan: Hitung $f_r$ baru bila diturunkan menjadi $10\,\mu\text{F}$ (jawaban: $2127\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kapasitor film murni; tidak direkomendasikan memakai elektrolitik polar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran $L_f, C_f$ dengan analisis redaman resonansi pada Subbab 7D. Sumber rujukan: Mohan et al. (2003), Bab 8; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor elektrolitik DC pada keluaran AC atau menaikkan $C_f$ secara drastis hingga rugi tanpa beban menguras baterai UPS.</p>
  </details>
  <details>
  <summary><h3>D. Redaman Pasif Resonansi Filter LC pada Beban Ringan</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lonjakan penguatan resonansi pada $f_r$ saat inverter bekerja tanpa beban atau beban sangat ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jaringan peredam pasif paralel $R_d$–$C_d$ tanpa menimbulkan rugi panas berlebihan di frekuensi 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Puncak resonansi tak teredam dapat memicu osilasi dan trip tegangan lebih; komparasi resistor seri kapasitor ($R_s$) vs cabang paralel $R_d$–$C_d$; pemilihan $R_d \approx \sqrt{L_f/C_f}$ dan $C_d \approx (2\text{–}4) C_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik filter: $Z_0 = \sqrt{\frac{L_f}{C_f}}$. Untuk faktor kualitas $Q \approx 1$: $R_d \approx Z_0$, dan kapasitor pemblokir frekuensi jala $C_d = 3 C_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi daya cabang $R_d$–$C_d$ pada frekuensi jala $f_1$: $P_{\mathrm{damp},1} \approx \frac{V_{o,\mathrm{rms}}^2 (2\pi f_1 C_d)^2 R_d}{1 + (2\pi f_1 C_d R_d)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter $L_f = 0{,}56\text{ mH}, C_f = 15\,\mu\text{F}$ memiliki $Z_0 = \sqrt{0{,}56\times 10^{-3}/15\times 10^{-6}} = 6{,}11\,\Omega$. Pilih $R_d = 6{,}8\,\Omega$ dan $C_d = 33\,\mu\text{F}$ (atau cek rugi pada $230\text{ V}, 50\text{ Hz}$: $X_{Cd} = 96{,}5\,\Omega$, $I_d \approx 2{,}38\text{ A}$, $P_{\mathrm{damp}} \approx 2{,}38^2 \cdot 6{,}8 = 38{,}5\text{ W}$ — cukup tinggi!). Solusi praktis: gunakan $R_d$ kecil hanya di seri $C_f$ atau aktif damping pada kontrol. Latihan: Jika $R_s = 0{,}5\,\Omega$ seri dengan $C_f = 15\,\mu\text{F}$ ($I_{C,1}=1{,}08\text{ A}$), hitung rugi pada 50 Hz (jawaban: $0{,}58\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan redaman pasif; active damping berbasis sensor arus kapasitor diuraikan pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mencegah osilasi pada pengujian beban nol di Bab 18. Sumber rujukan: Mohan et al. (2003), Bab 8; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor peredam paralel langsung melintasi $C_f$ tanpa $C_d$ sehingga daya terbuang terus-menerus pada 230 V.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Rugi Tembaga, Rugi Inti, dan Pemilihan Material Induktor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tipe inti magnetik (sendust/kool mµ, ferit gapped, atau baja silikon) untuk induktor keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off antara rugi arus eddy frekuensi tinggi, kerapatan fluks jenuh ($B_{\mathrm{sat}}$), dan biaya fisik induktor.</p>
  <h4>Poin bahasan</h4><p>Kool Mµ/Sendust ($B_{\mathrm{sat}} \approx 1{,}05\text{ T}$, rugi menengah, celah terdistribusi); Ferit ($B_{\mathrm{sat}} \approx 0{,}35$–$0{,}45\text{ T}$, rugi sangat rendah, butuh celah udara presisi); Amorf/Nanokristalin; kawat Litz vs kawat solid untuk efek kulit (<em>skin effect</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman kulit tembaga pada suhu 25 °C: $\delta = \frac{66{,}1}{\sqrt{f}}\text{ mm}$. Pada $f_{\mathrm{eff}} = 40\text{ kHz}$, $\delta = 0{,}33\text{ mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung rasio $I_{\mathrm{ripple}}/I_1$, (2) pilih Sendust bila riak $\le 30\%$ (murah, tahan saturasi lunak) atau ferit gapped bila $f_{\mathrm{eff}} > 40\text{ kHz}$, (3) cek kenaikan suhu $\Delta T \le 40^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_{\mathrm{eff}} = 40\text{ kHz}$, kedalaman kulit $\delta = 0{,}33\text{ mm}$ sehingga kawat tunggal AWG 14 (diameter $1{,}63\text{ mm}$) mengalami rugi AC tinggi pada arus riak. Pemakaian kawat paralel AWG 24 (diameter $0{,}51\text{ mm}$) atau Litz menekan rugi AC riak. Latihan: Hitung kedalaman kulit tembaga pada $f = 20\text{ kHz}$ (jawaban: $0{,}467\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Desain termal rinci heatsink sakelar mengacu pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan filter LC stand-alone dan membuka bahasan filter LCL pada Bab 8. Sumber rujukan: Mohan et al. (2003), Bab 8; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inti baja silikon laminasi 50 Hz biasa pada inverter SPWM 20 kHz sehingga inti terbakar akibat arus eddy.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perancangan Filter LCL dan Redaman Aktif untuk Inverter Terhubung Jala</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas filter orde tiga LCL yang mampu mencapai redaman harmonisa tinggi (-60 dB/dekade) dengan nilai induktansi total jauh lebih kecil dibanding filter L tunggal.</p>
  <details>
  <summary><h3>A. Keunggulan Filter LCL Dibandingkan Filter L Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurangan volume induktor dan laju pelemahan $-60\text{ dB/dekade}$ pada frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan fungsi alih arus inverter-ke-jala $i_g(s)/v_i(s)$ antara filter L dan filter LCL.</p>
  <h4>Poin bahasan</h4><p>Struktur induktor sisi inverter ($L_1$), kapasitor filter ($C_f$), dan induktor sisi jala ($L_2$); pelemahan frekuensi tinggi $-60\text{ dB/dekade}$ di atas $f_{\mathrm{res}}$; pengurangan biaya tembaga dan inti hingga 40%–60% pada daya $>10\text{ kW}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih ideal LCL: $\frac{i_g(s)}{v_i(s)} = \frac{1}{s^3 L_1 L_2 C_f + s(L_1 + L_2)}$. Frekuensi resonansi: $\omega_{\mathrm{res}} = \sqrt{\frac{L_1 + L_2}{L_1 L_2 C_f}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan batas desain: (1) tetapkan daya dasar $S_n$ dan impedansi dasar $Z_b = V_{LL}^2 / S_n$, (2) batasi $C_f \le 0{,}05 C_b$ (faktor daya reaktif $\le 5\%$), (3) batasi $L_1 + L_2 \le 0{,}10 L_b$ (drop tegangan total $\le 10\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 fasa surya 10 kW, $V_{LL} = 400\text{ V}$, $f_1 = 50\text{ Hz}$: $Z_b = 400^2/10000 = 16\,\Omega$, $C_b = \frac{1}{2\pi\cdot 50\cdot 16} = 198{,}9\,\mu\text{F}$, $L_b = \frac{16}{2\pi\cdot 50} = 50{,}9\text{ mH}$. Maka batas atas $C_f \le 9{,}95\,\mu\text{F}$ (pilih 6,8–8 $\mu$F) dan $L_1+L_2 \le 5{,}09\text{ mH}$. Latihan: Hitung $Z_b$ dan $C_b$ untuk inverter 20 kW, 400 V, 50 Hz (jawaban: $8\,\Omega$, $397{,}9\,\mu\text{F}$).</p>
  <h4>Batas Cakupan</h4><p>Membahas desain listrik LCL saja; aturan proteksi anti-islanding dan kode jala dibahas di Buku 10 Integrasi PLTS dan Grid Code.</p>
  <h4>Keterkaitan</h4><p>Merujuk metodologi Liserre, Blaabjerg, &amp; Hansen (2005) serta dokumentasi teknis TI C2000 / Plexim NPC.</p>
  <h4>Kesalahan umum</h4><p>Memilih $L_1+L_2$ terlalu besar sehingga kapasitor bus DC harus dinaikkan jauh untuk mendorong daya aktif ke jala.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Langkah-demi-Langkah Perhitungan $L_1$, $C_f$, dan $L_2$</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alur desain kuantitatif yang memenuhi batas riak arus inverter dan syarat frekuensi resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai eksak $L_1$, $C_f$, dan $L_2$ dengan memvalidasi aturan $10 f_1 < f_{\mathrm{res}} < 0{,}5 f_{\mathrm{sw}}$.</p>
  <h4>Poin bahasan</h4><p>Batas riak arus sisi inverter (15%–25% puncak); rasio atenuasi $r = L_2 / L_1$; verifikasi pergeseran frekuensi resonansi akibat impedansi jala ($L_g$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi inverter: $L_1 = \frac{V_{\mathrm{dc}}}{6 f_{\mathrm{sw}} \Delta I_{L1,\mathrm{max}}}$ (untuk 3 fasa SVPWM/SPWM). Syarat resonansi aman: $10 f_1 < f_{\mathrm{res}} < 0{,}5 f_{\mathrm{sw}}$ (dan idealnya $\approx f_{\mathrm{sw}}/6$ hingga $f_{\mathrm{sw}}/4$ untuk kontrol stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $L_1$ dari riak arus, (2) pilih $C_f \le 0{,}05 C_b$, (3) tetapkan $L_2 = \alpha L_1$ (biasanya $0{,}3$–$1{,}0$), (4) hitung $f_{\mathrm{res}}$ dan cek terhadap $10 f_1$ serta $0{,}5 f_{\mathrm{sw}}$, (5) iterasi bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan 10 kW ($V_{\mathrm{dc}}=700\text{ V}, f_{\mathrm{sw}}=16\text{ kHz}, I_{1,\mathrm{pk}}=20{,}4\text{ A}$), target riak 20% ($4{,}08\text{ A}$): $L_1 = \frac{700}{6\cdot 16000\cdot 4{,}08} = 1{,}79\text{ mH}$ (pilih 1,8 mH). Pilih $C_f = 6{,}8\,\mu\text{F}$ (3,4% $C_b$) dan $L_2 = 0{,}9\text{ mH}$ ($\alpha=0{,}5$). Maka $f_{\mathrm{res}} = \frac{1}{2\pi}\sqrt{\frac{2{,}7\times 10^{-3}}{1{,}8\times 10^{-3}\cdot 0{,}9\times 10^{-3}\cdot 6{,}8\times 10^{-6}}} = 2{,}49\text{ kHz}$ (memenuhi $500\text{ Hz} < 2{,}49\text{ kHz} < 8\text{ kHz}$!). Latihan: Hitung $f_{\mathrm{res}}$ jika $L_2 = 1{,}8\text{ mH}$ (jawaban: $2{,}04\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi jala kaku ($L_g = 0$); analisis jala lemah dibahas pada Subbab 8E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A dan menjadi input perancangan redaman pada Subbab 8C–8D. Sumber rujukan: Teodorescu et al. (2011), Bab 11; Liserre et al. (2005).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan $f_{\mathrm{res}}$ di sekitar $f_{\mathrm{sw}}/6$ tanpa memverifikasi pergeseran ke bawah ketika impedansi jala lemah terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Redaman Pasif LCL: Resistor Seri Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menekan puncak resonansi LCL secara sederhana dengan meminimalkan rugi daya termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai optimum resistor redam $R_d$ dan total rugi dayanya pada arus fundamental serta harmonisa karier.</p>
  <h4>Poin bahasan</h4><p>Aturan baku $R_d = \frac{1}{3 \omega_{\mathrm{res}} C_f}$; kompromi antara penekanan puncak resonansi dan penurunan kemiringan atenuasi frekuensi tinggi dari $-60$ menjadi $-40\text{ dB/dekade}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus praktis: $R_d = \frac{1}{3 \cdot 2\pi f_{\mathrm{res}} C_f}$. Rugi daya total per fasa: $P_{R_d} = R_d (I_{C_f,1}^2 + I_{C_f,\mathrm{sw}}^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $R_d$, (2) hitung arus reaktif fundamental kapasitor $I_{C_f,1} = 2\pi f_1 C_f V_{\mathrm{ph}}$, (3) hitung rugi panas dan pilih resistor daya dengan margin 2×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh 8B ($f_{\mathrm{res}} = 2{,}49\text{ kHz}, C_f = 6{,}8\,\mu\text{F}$): $R_d = \frac{1}{3\cdot 2\pi\cdot 2490\cdot 6{,}8\times 10^{-6}} = 3{,}13\,\Omega$ (pilih $3{,}3\,\Omega$). Arus kapasitor 50 Hz ($V_{\mathrm{ph}}=230\text{ V}$): $I_{C_f,1} = 2\pi\cdot 50\cdot 6{,}8\times 10^{-6}\cdot 230 = 0{,}49\text{ A}$. Rugi fundamental per fasa: $0{,}49^2 \cdot 3{,}3 = 0{,}79\text{ W}$ (3 fasa = 2,38 W; ditambah rugi frekuensi tinggi $\approx 4$–$8\text{ W}$). Latihan: Jika $C_f = 10\,\mu\text{F}$ dan $f_{\mathrm{res}} = 2\text{ kHz}$, hitung $R_d$ (jawaban: $2{,}65\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Khusus skema resistor seri kapasitor tanpa jebakan resonansi RC tambahan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan redaman aktif pada Subbab 8D. Sumber rujukan: Teodorescu et al. (2011), Bab 11; Liserre et al. (2005).</p>
  <h4>Kesalahan umum</h4><p>Memasang $R_d$ terlalu besar ($>20\,\Omega$) yang merusak kinerja penyaringan harmonisa pada frekuensi PWM.</p>
  </details>
  <details>
  <summary><h3>D. Redaman Aktif Berbasis Umpan Balik Arus Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan rugi panas resistor redam dengan menyimulasikan impedansi virtual melalui loop kontrol digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan penguatan redaman virtual ($K_{\mathrm{AD}}$) pada umpan balik arus kapasitor $i_c$.</p>
  <h4>Poin bahasan</h4><p>Konsep resistor virtual paralel $C_f$; pengaruh keterlambatan komputasi digital ($1{,}5 T_s$); batas kestabilan daerah redaman aktif ($f_{\mathrm{res}} < f_s / 6$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan kontrol umpan balik arus kapasitor $v_{\mathrm{damp}} = -K_{\mathrm{AD}} i_c$, resistor paralel ekivalen virtual bernilai $R_{\mathrm{eq}} = \frac{L_1}{C_f K_{\mathrm{AD}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur $i_c$ (atau estimasi lewat pengamat), (2) kurangkan $K_{\mathrm{AD}} i_c$ dari referensi modulasi tegangan, (3) batasi $K_{\mathrm{AD}}$ agar tetap stabil terhadap tunda sampling.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter LCL $L_1 = 1{,}8\text{ mH}, C_f = 6{,}8\,\mu\text{F}$. Untuk membentuk redaman virtual $R_{\mathrm{eq}} = 50\,\Omega$: $K_{\mathrm{AD}} = \frac{1{,}8\times 10^{-3}}{6{,}8\times 10^{-6} \cdot 50} = 5{,}29\,\text{V/A}$. Latihan: Jika $K_{\mathrm{AD}}$ dinaikkan menjadi $10\,\text{V/A}$, berapa $R_{\mathrm{eq}}$ yang terbentuk? (jawaban: $26{,}5\,\Omega$, redaman lebih kuat).</p>
  <h4>Batas Cakupan</h4><p>Teori kestabilan Nyquist penuh dengan tunda $1{,}5 T_s$ hanya diberikan sebagai panduan batas operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain LCL (Bab 8) dengan arsitektur kontrol arus (Bab 11). Sumber rujukan: Teodorescu et al. (2011), Bab 11; Liserre et al. (2005).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan active damping arus kapasitor standar saat $f_{\mathrm{res}} > f_s/6$ sehingga resistansi virtual justru bernilai negatif dan memicu osilasi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Impedansi Jala Lemah (Grid Impedance $L_g$) pada Kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran $f_{\mathrm{res}}$ akibat variasi induktansi transformator dan kabel distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi resonansi minimum pada kondisi jala lemah dan memverifikasi margin kestabilan.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan seri $L_{2,\mathrm{tot}} = L_2 + L_g$; pergeseran turun $f_{\mathrm{res}}$ menuju batas frekuensi harmonisa ke-7 atau bandwidth loop arus; teknik proteksi adaptif.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi dengan impedansi jala: $f_{\mathrm{res}}' = \frac{1}{2\pi}\sqrt{\frac{L_1 + L_2 + L_g}{L_1 (L_2 + L_g) C_f}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji nilai $L_g$ dari $0$ (jala kaku) hingga $0{,}1 L_b$ (jala lemah), (2) pastikan $f_{\mathrm{res}}'$ terendah tetap $> 10 f_1$ (500 Hz) dan di atas bandwidth pengontrol arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh 8B ($L_1=1{,}8\text{ mH}, L_2=0{,}9\text{ mH}, C_f=6{,}8\,\mu\text{F}, f_{\mathrm{res}}=2{,}49\text{ kHz}$), masuk jala lemah $L_g = 2{,}0\text{ mH}$ ($L_{2,\mathrm{tot}}=2{,}9\text{ mH}$): $f_{\mathrm{res}}' = \frac{1}{2\pi}\sqrt{\frac{4{,}7\times 10^{-3}}{1{,}8\times 10^{-3}\cdot 2{,}9\times 10^{-3}\cdot 6{,}8\times 10^{-6}}} = 1{,}83\text{ kHz}$ (turun 26,5%). Latihan: Hitung batas asimtotis $f_{\mathrm{res}}'$ saat $L_g \to \infty$ (jawaban: $\frac{1}{2\pi\sqrt{L_1 C_f}} = 1{,}44\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi proteksi jala/grid code (Buku 10 Integrasi PLTS dan Grid Code).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mempersiapkan analisis modulasi vektor ruang (SVPWM) pada Bab 9. Sumber rujukan: Teodorescu et al. (2011), Bab 11; Liserre et al. (2005).</p>
  <h4>Kesalahan umum</h4><p>Mendesain LCL hanya di laboratorium pada sumber AC ideal tanpa mensimulasikan rentang $L_g$ aktual lokasi pemasangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Space Vector PWM (SVPWM) pada Inverter Tiga Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perumusan geometris SVPWM, transformasi Clarke, perhitungan waktu aplikasi vektor aktif dan vektor nol, serta implementasi pusat-sejajar tujuh segmen.</p>
  <details>
  <summary><h3>A. Transformasi Clarke dan Representasi Delapan Vektor Ruang</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga tegangan fasa ke bidang kompleks dua sumbu diam ($\alpha$–$\beta$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat keenam vektor tegangan aktif ($V_1$–$V_6$) dan panjang heksagon tegangan maksimum.</p>
  <h4>Poin bahasan</h4><p>Transformasi Clarke invarian-amplitudo; vektor aktif berjarak $60^\circ$ dengan panjang $\frac{2}{3}V_{\mathrm{dc}}$; dua vektor nol ($V_0=000, V_7=111$) di titik asal; lingkaran inskripsi maksimum berjari-jari $V_{\mathrm{dc}}/\sqrt{3}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Clarke: $\begin{bmatrix}v_\alpha\\v_\beta\end{bmatrix} = \frac{2}{3}\begin{bmatrix}1 & -1/2 & -1/2\\0 & \sqrt{3}/2 & -\sqrt{3}/2\end{bmatrix}\begin{bmatrix}v_a\\v_b\\v_c\end{bmatrix}$. Vektor referensi: $\vec{V}_{\mathrm{ref}} = v_\alpha + j v_\beta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks modulasi vektor ruang: $m = \frac{|\vec{V}_{\mathrm{ref}}|}{V_{\mathrm{dc}}/\sqrt{3}}$ untuk daerah linear $0 \le m \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V_{\mathrm{dc}} = 600\text{ V}$, panjang vektor aktif $|V_1| = \frac{2}{3}(600) = 400\text{ V}$, jari-jari lingkaran linear maksimum $V_{\mathrm{max}} = 600/\sqrt{3} = 346{,}4\text{ V}$ (setara $V_{LL,\mathrm{rms}} = \sqrt{3/2}\cdot 346{,}4 = 424{,}3\text{ V}$!). Latihan: Hitung koordinat $(\alpha, \beta)$ vektor $V_2$ (110) pada $V_{\mathrm{dc}} = 600\text{ V}$ (jawaban: $(200, 346{,}4)\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Khusus inverter dua level; vektor 3-level NPC tidak termasuk lingkup utama buku.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan durasi $T_1, T_2, T_0$ pada Subbab 9B; merujuk TI SPRA524. (merujuk TI SPRA524 (1999); Holmes &amp; Lipo (2003)).</p>
  <h4>Kesalahan umum</h4><p>Mencampur faktor skala transformasi Clarke invarian-amplitudo ($2/3$) dengan invarian-daya ($\sqrt{2/3}$).</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Sektor dan Perhitungan Waktu Dwell ($T_1, T_2, T_0$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan durasi pengaktifan dua vektor batas sektor agar nilai rata-rata sama dengan $\vec{V}_{\mathrm{ref}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai eksak $T_1, T_2, T_0$ dalam satu periode PWM ($T_s$) untuk sembarang sudut sektor $\theta_s \in [0^\circ, 60^\circ]$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan volt-detik: $T_s \vec{V}_{\mathrm{ref}} = T_1 \vec{V}_k + T_2 \vec{V}_{k+1} + T_0 \vec{V}_0$; syarat linearitas $T_1 + T_2 \le T_s$; penentuan sektor 1–6 dari tanda proyeksi $(v_\alpha, v_\beta)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi vektor aktif pada sektor 1: $T_1 = \frac{\sqrt{3} T_s |\vec{V}_{\mathrm{ref}}|}{V_{\mathrm{dc}}} \sin(60^\circ - \theta_s)$; $T_2 = \frac{\sqrt{3} T_s |\vec{V}_{\mathrm{ref}}|}{V_{\mathrm{dc}}} \sin(\theta_s)$; $T_0 = T_s - T_1 - T_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan sektor $k \in \{1..6\}$, (2) hitung sudut lokal $\theta_s = \theta - (k-1)60^\circ$, (3) hitung $T_1, T_2, T_0$, (4) verifikasi $T_0 \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $V_{\mathrm{dc}} = 600\text{ V}, T_s = 100\,\mu\text{s}$ ($f_s=10\text{ kHz}$), $|\vec{V}_{\mathrm{ref}}| = 300\text{ V}$, $\theta = 20^\circ$ (sektor 1, $\theta_s = 20^\circ$): $T_1 = \frac{1{,}732\cdot 100\cdot 300}{600}\sin 40^\circ = 55{,}67\,\mu\text{s}$, $T_2 = 86{,}60\sin 20^\circ = 29{,}62\,\mu\text{s}$, $T_0 = 100 - 85{,}29 = 14{,}71\,\mu\text{s}$. Latihan: Hitung $T_1, T_2, T_0$ saat $\theta = 30^\circ$ dengan $|\vec{V}_{\mathrm{ref}}| = 300\text{ V}$ (jawaban: $T_1=T_2=43{,}30\,\mu\text{s}, T_0=13{,}40\,\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada daerah linear di dalam heksagon ($T_1+T_2 \le T_s$).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penyusunan pola 7-segmen pada Subbab 9C. Sumber rujukan: TI SPRA524 (1999); Holmes &amp; Lipo (2003), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut absolut $\theta$ langsung ke dalam $\sin(60^\circ - \theta)$ di luar sektor 1 sehingga menghasilkan waktu negatif.</p>
  </details>
  <details>
  <summary><h3>C. Urutan Pensaklaran Tujuh Segmen Simetris (Center-Aligned)</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan rugi pensaklaran dan harmonisa arus dengan urutan hanya satu perubahan kaki per transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan $V_0 - V_1 - V_2 - V_7 - V_2 - V_1 - V_0$ dan menghitung waktu pembanding $T_{cm1}, T_{cm2}, T_{cm3}$.</p>
  <h4>Poin bahasan</h4><p>Pembagian simetris waktu nol $T_0/4$ di $V_0$ dan $T_0/2$ di $V_7$; hanya satu lengan sakelar berpindah setiap segmen; spektrum riak simetris tanpa harmonisa genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sektor 1: waktu hidup sakelar atas (dalam satu periode $T_s$): $T_a = T_1 + T_2 + T_0/2$, $T_b = T_2 + T_0/2$, $T_c = T_0/2$. Nilai banding register timer (up-down): $T_{cmA} = T_0/4$, $T_{cmB} = T_{cmA} + T_1/2$, $T_{cmC} = T_{cmB} + T_2/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: urutkan waktu duty cycle ketiga fasa menggunakan pemetaan sektor baku (Sektor 1: $a>b>c$, Sektor 2: $b>a>c$, dst.).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh 9B ($T_1=55{,}67, T_2=29{,}62, T_0=14{,}71\,\mu\text{s}$): $T_a = 55{,}67+29{,}62+7{,}36 = 92{,}65\,\mu\text{s}$ (duty 92,65%), $T_b = 29{,}62+7{,}36 = 36{,}98\,\mu\text{s}$ (36,98%), $T_c = 7{,}36\,\mu\text{s}$ (7,36%). Latihan: Verifikasi selisih $T_a - T_b$ dan $T_b - T_c$ (jawaban: tepat sama dengan $T_1 = 55{,}67$ dan $T_2 = 29{,}62\,\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus 7-segmen CPWM; variasi 5-segmen DPWM dirujuk ke Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Diterjemahkan ke kode DSP/MCU pada Subbab 9D. Sumber rujukan: TI SPRA524 (1999); Holmes &amp; Lipo (2003), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghapus keadaan $V_7$ secara tidak simetris sehingga menimbulkan dua kali lebih banyak transisi sakelar di batas sektor.</p>
  </details>
  <details>
  <summary><h3>D. Implementasi Cepat SVPWM pada Mikrokontroler (Tanpa Fungsi Trigonometri)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan algoritma SVPWM menggunakan variabel bantu $(X, Y, Z)$ agar waktu eksekusi $< 2\,\mu\text{s}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma TI SPRA524 berbasis pemetaan $(v_\alpha, v_\beta)$ ke variabel $X, Y, Z$ dan penentuan sektor melalui kombinatorika biner.</p>
  <h4>Poin bahasan</h4><p>Menghindari pemanggilan mahal `sin()`/`cos()`/`atan2()`; kode sektor $N = A + 2B + 4C$; skala pensaklaran langsung ke integer fixed-point Q15/Q24.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel antara: $X = \frac{\sqrt{3} T_s}{V_{\mathrm{dc}}} v_\beta$; $Y = \frac{\sqrt{3} T_s}{V_{\mathrm{dc}}} \left(\frac{\sqrt{3}}{2} v_\alpha + \frac{1}{2} v_\beta\right)$; $Z = \frac{\sqrt{3} T_s}{V_{\mathrm{dc}}} \left(-\frac{\sqrt{3}}{2} v_\alpha + \frac{1}{2} v_\beta\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sektor 1 ($N=3$): $T_1 = -Z, T_2 = X$. Sektor 2 ($N=1$): $T_1 = Z, T_2 = Y$. Bila $T_1+T_2 > T_s$, lakukan normalisasi saturasi: $T_1' = T_1 \frac{T_s}{T_1+T_2}, T_2' = T_2 \frac{T_s}{T_1+T_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji nilai $v_\alpha = 281{,}9\text{ V}, v_\beta = 102{,}6\text{ V}$ ($300\angle 20^\circ$), $V_{\mathrm{dc}} = 600\text{ V}, T_s = 100\,\mu\text{s}$: $X = 0{,}2887(102{,}6) = 29{,}62\,\mu\text{s}$; $Y = 0{,}2887(244{,}1+51{,}3) = 85{,}28\,\mu\text{s}$; $Z = 0{,}2887(-244{,}1+51{,}3) = -55{,}66\,\mu\text{s}$. Maka $T_1 = -Z = 55{,}66\,\mu\text{s}$, $T_2 = X = 29{,}62\,\mu\text{s}$ (identik dengan 9B!). Latihan: Apa yang harus dilakukan jika $T_1 + T_2 = 120\,\mu\text{s}$ pada $T_s = 100\,\mu\text{s}$? (jawaban: skala keduanya dengan faktor $100/120 = 0{,}8333$).</p>
  <h4>Batas Cakupan</h4><p>Implementasi aritmatika integer/FPU MCU kelas C2000 atau STM32G4.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung implementasi loop kendali arus pada Bab 11; merujuk TI SPRA524. (merujuk TI SPRA524 (1999); Holmes &amp; Lipo (2003)).</p>
  <h4>Kesalahan umum</h4><p>Melupakan normalisasi saturasi saat $T_1+T_2 > T_s$ sehingga nilai register pembanding mengalami overflow/underflow.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan SVPWM, SPWM, dan THIPWM pada Sistem 400 V</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan keunggulan praktis SVPWM dibanding skema pembawa segitiga klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan utilisasi bus DC, kandungan harmonisa arus ($\mathrm{WTHD}$), dan kemudahan eksekusi digital ketiga metode.</p>
  <h4>Poin bahasan</h4><p>Kesamaan spektrum dasar THIPWM dengan SVPWM; keuntungan utama SVPWM pada pengurangan riak arus di indeks modulasi tinggi dan fleksibilitas transisi ke DPWM/overmodulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio faktor distorsi arus SVPWM terhadap SPWM pada $m_a = 0{,}9$ berkisar $15\%$–$25\%$ lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) jika memakai DSP/MCU modern $\implies$ SVPWM atau min-max offset, (2) jika memakai IC PWM analog lama $\implies$ SPWM murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem 3 fasa 400 Vrms pada $V_{\mathrm{dc}} = 650\text{ V}$: SPWM linier bekerja di $m_a = 0{,}999$ (tanpa margin), sedangkan SVPWM bekerja di $m = 0{,}866$ (margin regulasi dinamis 13,4% saat terjadi penurunan tegangan bus DC!). Latihan: Hitung margin persentase bus DC SVPWM dibanding SPWM pada $V_{\mathrm{dc}} = 680\text{ V}, V_{LL}=400\text{ V}$ (jawaban: $m_{\mathrm{SPWM}}=0{,}96$, $m_{\mathrm{SVPWM}}=0{,}832$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada topologi dua level tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka bahasan dead-time serta proteksi perangkat keras pada Bab 10. Sumber rujukan: TI SPRA524 (1999); Holmes &amp; Lipo (2003), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira SVPWM selalu menaikkan tegangan sebesar 15,47% tanpa menyadari batas maksimum tetap dibatasi oleh $V_{\mathrm{dc}}/\sqrt{3}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dead-Time, Kompensasi Galat, dan Proteksi Perangkat Keras Inverter</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek operasional kritis saat sinyal PWM diubah menjadi tegangan daya nyata: pencegahan shoot-through, kompensasi dead-time, catu daya bootstrap, dan proteksi desaturasi.</p>
  <details>
  <summary><h3>A. Perhitungan Waktu Mati (Dead-Time) Minimum untuk Mencegah Shoot-Through</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selang waktu tunda aman agar sakelar atas dan bawah satu lengan tidak menghantar bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan $t_d$ minimum dari parameter datasheet $t_{d(\mathrm{off})}, t_f, t_{d(\mathrm{on})}$, propagasi gate driver, dan faktor keamanan termal.</p>
  <h4>Poin bahasan</h4><p>Definisi shoot-through (cross-conduction); variasi $t_{d(\mathrm{off})}$ terhadap suhu tinggi ($125^\circ\text{C}$) dan resistansi gate $R_g$; pengaruh perbedaan propagasi driver high-side vs low-side.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus desain dead-time minimum: $t_{d,\mathrm{min}} = \left[(t_{d(\mathrm{off}),\mathrm{max}} + t_{f,\mathrm{max}}) - (t_{d(\mathrm{on}),\mathrm{min}} + t_{r,\mathrm{min}}) + |t_{\mathrm{pd,max}} - t_{\mathrm{pd,min}}|\right] \times k_s$, dengan faktor aman $k_s = 1{,}2$–$1{,}5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil nilai terburuk dari datasheet IGBT/MOSFET dan gate driver pada suhu kerja maksimum, (2) masukkan ke rumus, (3) verifikasi lewat uji double-pulse di osiloskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IGBT dengan $t_{d(\mathrm{off}),\mathrm{max}}=450\text{ ns}, t_f=120\text{ ns}, t_{d(\mathrm{on}),\mathrm{min}}=100\text{ ns}, t_r=30\text{ ns}$, dan skew driver $50\text{ ns}$. $t_{d,\mathrm{min}} = [(450+120)-(100+30)+50] \cdot 1{,}3 = 637\text{ ns}$ (pilih dead-time perangkat keras 750 ns). Latihan: Jika digunakan MOSFET SiC cepat ($t_{d(\mathrm{off})}=60, t_f=25, t_{d(\mathrm{on})}=20, t_r=10, \text{skew}=15\text{ ns}$, $k_s=1{,}3$), hitung $t_d$ (jawaban: $91\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Parameter fisika internal gate driver mengacu pada Buku 19 (Elektronika Daya).</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan kompensasi tegangan dead-time pada Subbab 10B. Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Mohan et al. (2003), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tipikal ($25^\circ\text{C}$) alih-alih nilai maksimum saat menetapkan dead-time.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Kompensasi Dead-Time Berbasis Polaritas Arus</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan distorsi gelombang nol-crossing dan jatuh tegangan akibat waktu mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai koreksi register duty cycle ($\Delta D$) dan merancang pita histeresis di sekitar arus nol.</p>
  <h4>Poin bahasan</h4><p>Kompensasi berbasis tanda arus ($+t_d$ saat $i_o > 0$, $-t_d$ saat $i_o < 0$); bahaya getaran/noise di sekitar $i_o \approx 0$ (<em>zero-crossing chatter</em>); penggunaan jendela linier/histeresis di rentang $\pm I_{\mathrm{th}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi duty cycle: $\Delta D = \pm \frac{t_d}{T_s}$. Untuk interpolasi linier di daerah kecil $|i_o| < I_{\mathrm{th}}$: $\Delta D = \frac{t_d}{T_s} \cdot \frac{i_o}{I_{\mathrm{th}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur arus fasa tepat sebelum pembaruan PWM, (2) terapkan filter anti-noise atau prediksi arah arus referensi, (3) tambahkan $\Delta D$ ke nilai banding sebelum ditulis ke register CCR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter $f_s = 20\text{ kHz}$ ($T_s = 50\,\mu\text{s}$), $t_d = 1{,}0\,\mu\text{s}$, $\mathrm{ARR} = 2500$. Koreksi maksimum: $\Delta D = 1/50 = 0{,}02$ (2%), setara $\Delta\mathrm{CCR} = \pm 50$ hitungan. Untuk $I_{\mathrm{th}} = 0{,}5\text{ A}$, saat $i_o = +0{,}25\text{ A}$ koreksi adalah $+25$ hitungan. Latihan: Hitung $\Delta\mathrm{CCR}$ untuk $t_d = 0{,}5\,\mu\text{s}$ pada $T_s = 50\,\mu\text{s}, \mathrm{ARR} = 2500$ (jawaban: $\pm 25$).</p>
  <h4>Batas Cakupan</h4><p>Membahas kompensasi perangkat lunak; kompensasi berbasis deteksi tegangan kolektor/drain perangkat keras hanya disebutkan sebagai alternatif.</p>
  <h4>Keterkaitan</h4><p>Menjawab temuan harmonisa dead-time dari Subbab 6E. Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Mohan et al. (2003), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Mengompenasi langsung dengan fungsi `sign()` mentah pada sensor arus ber-noise sehingga menimbulkan harmonisa frekuensi acak di sekitar arus nol.</p>
  </details>
  <details>
  <summary><h3>C. Catu Daya Gate Driver Bootstrap dan Batas Duty Cycle Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Merancang kapasitor bootstrap agar sakelar sisi atas tetap jenuh penuh tanpa drop tegangan UVLO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitansi minimum $C_{\mathrm{boot}}$ berdasarkan muatan gate total $Q_g$, arus bocor, dan waktu nyala terlama.</p>
  <h4>Poin bahasan</h4><p>Siklus pengisian saat sakelar bawah ON; tegangan jatuh dioda bootstrap $V_F$; batas pengosongan $\Delta V_{\mathrm{boot}} \le 0{,}5$–$1{,}0\text{ V}$; risiko kehabisan muatan pada duty cycle 100% atau saat DPWM mengunci lengan ke $+V_{\mathrm{dc}}/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus kapasitas bootstrap: $C_{\mathrm{boot}} \ge \frac{Q_g + (I_{q,\mathrm{hs}} + I_{\mathrm{lk}}) t_{\mathrm{on,max}}}{\Delta V_{\mathrm{boot}}}$, dikali faktor keamanan 5–10 untuk kompensasi penurunan kapasitansi keramik akibat DC bias.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil $Q_g$ maksimum datasheet dan $t_{\mathrm{on,max}}$, (2) hitung $C_{\mathrm{boot}}$, (3) pilih kapasitor keramik X7R tegangan minimal 25–50 V dan dioda Schottky ultra-cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IGBT dengan $Q_g = 120\text{ nC}$, $I_{q,\mathrm{hs}} = 200\,\mu\text{A}$, $t_{\mathrm{on,max}} = 5\text{ ms}$ (kondisi klem DPWM/start-up), dan $\Delta V_{\mathrm{boot}} = 1{,}0\text{ V}$: $C_{\mathrm{boot}} \ge \frac{120\times 10^{-9} + 200\times 10^{-6}\cdot 5\times 10^{-3}}{1{,}0} = 1{,}12\,\mu\text{F}$ (pilih minimal $4{,}7\,\mu\text{F}$–$10\,\mu\text{F}$ X7R). Latihan: Jika digunakan catu daya terisolasi DC-DC alih-alih bootstrap, apakah batas duty cycle 100% masih berlaku? (jawaban: tidak berlaku, aman di 100%).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas batas ukuran bootstrap untuk pola PWM inverter.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pilihan skema DPWM pada Bab 5C. Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Mohan et al. (2003), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Memakai $C_{\mathrm{boot}} = 100\text{ nF}$ kecil untuk inverter 50 Hz dengan klem DPWM sehingga tegangan gate high-side anjlok di bawah batas UVLO.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Arus Lebih Cepat dan Deteksi Desaturasi (DESAT)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi semikonduktor daya dari hubung singkat terminal keluaran dalam hitungan mikrodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang tegangan deteksi DESAT, waktu blanking, dan batas waktu pemutusan aman ($t_{\mathrm{sc}} < 2$–$10\,\mu\text{s}$).</p>
  <h4>Poin bahasan</h4><p>Tahan uji hubung singkat IGBT ($t_{\mathrm{sc}} \approx 5$–$10\,\mu\text{s}$) versus MOSFET SiC ($1$–$2\,\mu\text{s}$); mekanisme pengosongan kapasitor blanking oleh dioda tegangan tinggi; fitur soft turn-off untuk mencegah lonjakan induktansi parasitik $L_s di/dt$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengisian kapasitor blanking: $t_{\mathrm{blank}} = \frac{C_{\mathrm{blk}} V_{\mathrm{th,DESAT}}}{I_{\mathrm{chg}}}$. Waktu pemutusan total harus lebih pendek dari rating hubung singkat sakelar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan $t_{\mathrm{blank}}$ sedikit di atas waktu transisi turn-on sakelar ($1$–$2\,\mu\text{s}$ IGBT, $<0{,}5\,\mu\text{s}$ SiC), (2) hitung $C_{\mathrm{blk}}$, (3) aktifkan soft turn-off.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gate driver dengan sumber arus $I_{\mathrm{chg}} = 250\,\mu\text{A}$ dan ambang $V_{\mathrm{th}} = 7{,}0\text{ V}$. Untuk target $t_{\mathrm{blank}} = 1{,}5\,\mu\text{s}$: $C_{\mathrm{blk}} = \frac{250\times 10^{-6}\cdot 1{,}5\times 10^{-6}}{7{,}0} = 53{,}6\text{ pF}$ (pilih $56\text{ pF}$ C0G). Latihan: Hitung $t_{\mathrm{blank}}$ bila $C_{\mathrm{blk}} = 100\text{ pF}$ (jawaban: $2{,}8\,\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fungsi MCB/sekering proteksi instalasi eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan proteksi sakelar (Buku 19) dengan pengujian aman prototipe inverter (Bab 18). Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Mohan et al. (2003), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan interupsi perangkat lunak ADC biasa untuk proteksi hubung singkat sehingga IGBT terbakar sebelum firmware sempat merespons.</p>
  </details>
  <details>
  <summary><h3>E. Snubber RC/RCD dan Tata Letak Loop Komutasi Rendah Induktansi</h3></summary>
  <p><strong>Catatan:</strong> Menekan lonjakan tegangan transien saat pemutusan arus tinggi di loop DC-link ke jembatan sakelar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan tegangan parasitik $V_{\mathrm{spike}} = L_{\sigma} \frac{di}{dt}$ dan memverifikasi margin aman terhadap rating $V_{\mathrm{DS}}/V_{\mathrm{CE}}$.</p>
  <h4>Poin bahasan</h4><p>Induktansi loop komutasi (kapasitor DC-link + busbar + modul); pemakaian busbar laminasi/bidang tembaga bertumpuk; penempatan kapasitor decoupling keramik/film dekat pin drain/collector; ukuran snubber RC.</p>
  <h4>Definisi &amp; notasi</h4><p>Lonjakan tegangan puncak: $V_{\mathrm{pk}} = V_{\mathrm{dc}} + L_{\sigma} \frac{I_{\mathrm{off}}}{t_f}$. Margin desain aman: $V_{\mathrm{pk}} \le 0{,}80 V_{\mathrm{rated}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) estimasi $L_\sigma$ dari geometri layout (~1 nH/mm jalur tanpa bidang balik), (2) hitung $V_{\mathrm{pk}}$ pada arus beban maksimum, (3) kecilkan $L_\sigma$ atau tambah snubber jika $V_{\mathrm{pk}} > 0{,}8 V_{\mathrm{rated}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter $V_{\mathrm{dc}} = 400\text{ V}$ memakai MOSFET 600 V ($0{,}8 \cdot 600 = 480\text{ V}$). Saat $I_{\mathrm{off}} = 40\text{ A}$ dengan $t_f = 30\text{ ns}$, jika layout buruk ($L_\sigma = 100\text{ nH}$): $V_{\mathrm{spike}} = 100\times 10^{-9} \cdot \frac{40}{30\times 10^{-9}} = 133{,}3\text{ V} \implies V_{\mathrm{pk}} = 533\text{ V}$ (bahaya!). Jika diperbaiki dengan busbar/decoupling ($L_\sigma = 25\text{ nH}$): $V_{\mathrm{spike}} = 33{,}3\text{ V} \implies V_{\mathrm{pk}} = 433\text{ V}$ (aman!). Latihan: Tentukan $L_\sigma$ maksimum agar $V_{\mathrm{pk}} \le 480\text{ V}$ (jawaban: $60\text{ nH}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada layout mekanik-elektrikal di sekitar jembatan inverter.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 (aspek perangkat keras) dan membuka Bab 11 (pengendalian loop tertutup). Sumber rujukan: Erickson &amp; Maksimović (2020), Bab 4; Mohan et al. (2003), Bab 22.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kapasitor decoupling film jauh dari pin jembatan sakelar dengan jalur PCB panjang sehingga memicu dering tegangan destruktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengendalian Loop Tertutup Inverter: Kontroller PI, PR, dan Transformasi dq</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur kendali tegangan dan arus inverter pada kerangka acuan diam (alpha-beta) dan berputar (d-q) untuk menghasilkan regulasi gelombang sinus presisi terhadap beban linier maupun nonlinier.</p>
  <details>
  <summary><h3>A. Pengendali Proportional-Resonant (PR) untuk Referensi Sinus Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan pengendali PR menghilangkan galat keadaan tunak pada sinyal AC 50/60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih pengendali PR ideal dan non-ideal (quasi-PR) serta memilih penguatan $K_p, K_r, \omega_c$.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan PI pada kerangka diam (galat magnitudo dan fasa); penguatan tak hingga PI di DC vs PR di $\omega_1$; kompensator harmonisa selektif ($h=3,5,7$).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih quasi-PR: $G_{PR}(s) = K_p + \frac{2 K_r \omega_c s}{s^2 + 2\omega_c s + \omega_1^2}$. Parameter $\omega_c$ adalah bandwidth resonansi (tipikal $5$–$15\text{ rad/s}$) untuk toleransi pergeseran frekuensi jala $\pm 0{,}5\text{ Hz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan $\omega_1 = 2\pi f_1$, (2) pilih $\omega_c = 10\text{ rad/s}$, (3) atur $K_p$ untuk bandwidth lintasan crossover, (4) atur $K_r$ untuk kecepatan eliminasi galat tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f_1 = 50\text{ Hz}$ ($\omega_1 = 314{,}16\text{ rad/s}$), $\omega_c = 10\text{ rad/s}$, $K_p = 0{,}5$, $K_r = 20$: tepat di $\omega = \omega_1$, penguatan bagian resonansi bernilai $K_r = 20$ (sekitar $+26\text{ dB}$ tambahan). Saat frekuensi menyimpang $1\text{ Hz}$ ($\Delta\omega = 6{,}28\text{ rad/s}$), penguatan tetap kuat dibanding PR ideal yang langsung turun tajam. Latihan: Hitung penguatan di $\omega = \omega_1$ bila $K_r = 50$ (jawaban: $50$, atau $34\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan domain kontinu $s$; diskretisasi Tustin/bilinier dibahas pada Subbab 11E.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontroler utama UPS 1 fasa (Bab 16); merujuk Teodorescu, Liserre, &amp; Rodríguez (2011).</p>
  <h4>Kesalahan umum</h4><p>Memakai pengendali PR ideal ($\omega_c = 0$) pada sistem nyata sehingga kehilangan kestabilan ketika frekuensi jala bergeser 0,2 Hz.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Park (dq) dan Pengendalian Arus Terdekopel Tiga Fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sinyal AC tiga fasa menjadi besaran DC ($i_d, i_q$) sehingga pengendali PI mampu melacak tanpa galat tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan tegangan sumbu $d$–$q$ termasuk suku kopling silang ($\omega L$) dan umpan maju tegangan jala.</p>
  <h4>Poin bahasan</h4><p>Transformasi Clarke-Park; kendali daya aktif melalui $i_d$ dan daya reaktif melalui $i_q$; penghilangan kopling silang dengan $+\omega L i_q$ dan $-\omega L i_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dinamika filter L/LCL pada sumbu $dq$: $v_{i,d} = R i_d + L \frac{di_d}{dt} - \omega L i_q + v_{g,d}$; $v_{i,q} = R i_q + L \frac{di_q}{dt} + \omega L i_d + v_{g,q}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kunci sudut $\theta$ dengan PLL, (2) ubah $i_{abc} \to i_{dq}$, (3) jalankan PI untuk $i_d$ dan $i_q$, (4) tambahkan decoupling dan feedforward $v_{g,d}, v_{g,q}$, (5) ubah balik ke $v_{\alpha\beta}$ untuk SVPWM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 fasa $L = 2\text{ mH}, f_1 = 50\text{ Hz}$ ($\omega L = 0{,}628\,\Omega$), $i_d = 20\text{ A}, i_q = 0\text{ A}$. Suku kopling silang pada sumbu $q$ adalah $+\omega L i_d = +12{,}56\text{ V}$. Tanpa kompensasi decoupling, regulator PI sumbu $q$ dipaksa menghasilkan offset 12,56 V selama transien daya aktif. Latihan: Jika $i_d = 15\text{ A}$ dan $i_q = 5\text{ A}$, hitung kedua suku kopling silang (jawaban: $-3{,}14\text{ V}$ di $d$ dan $+9{,}42\text{ V}$ di $q$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arus urutan positif seimbang.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan PLL (11D) dan SVPWM (Bab 9). Sumber rujukan: Teodorescu et al. (2011), Bab 4 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada suku $-\omega L i_q$ sehingga justru memicu ketidakstabilan umpan balik positif.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Dual-Loop (Tegangan Luar + Arus Dalam) untuk UPS</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan regulasi tegangan keluaran dari proteksi arus cepat untuk menangani beban kejut dan nonlinier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rasio bandwidth antara loop arus dalam ($f_{bw,i}$) dan loop tegangan luar ($f_{bw,v}$).</p>
  <h4>Poin bahasan</h4><p>Loop arus dalam bertindak sebagai sumber arus cepat dan pembatas arus intrinsik; loop tegangan luar menjaga 230 Vrms sinusoidal; aturan pemisahan bandwidth minimal 5–10×.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika bandwidth loop arus $f_{bw,i} = 1{,}5\text{ kHz}$ (dengan $f_s = 20\text{ kHz}$), maka bandwidth loop tegangan $f_{bw,v} \approx f_{bw,i}/5 = 300\text{ Hz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) desain loop arus dalam dulu hingga phase margin $\ge 45^\circ$–$60^\circ$, (2) anggap loop arus sebagai gain mendekati 1 pada frekuensi rendah, (3) desain loop tegangan luar dengan batas saturasi arus $I_{\mathrm{ref,max}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 5 kVA ($I_{\mathrm{rms}}=21{,}7\text{ A}, I_{\mathrm{pk}}=30{,}7\text{ A}$). Dengan $f_{sw}=20\text{ kHz}$, tetapkan $f_{bw,i} = 1{,}8\text{ kHz}$ dan $f_{bw,v} = 300\text{ Hz}$. Batas saturasi referensi arus dipasang di $1{,}5 \cdot 30{,}7 = 46\text{ A}$ untuk tahan arus start-up beban motor/SMPS. Latihan: Jika $f_{sw} = 10\text{ kHz}$, estimasi batas atas praktis $f_{bw,i}$ (sekitar $f_{sw}/10$) (jawaban: $1\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis kontroler linier; kontrol deadbeat/MPC tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada studi kasus UPS Bab 16. Sumber rujukan: Teodorescu et al. (2011), Bab 4 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Menyetel bandwidth loop tegangan sama cepatnya dengan loop arus sehingga kedua loop berinteraksi dan berosilasi.</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi Fasa: Phase-Locked Loop (PLL) SRF dan SOGI</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan referensi sudut fasa $\theta$ yang bersih dari distorsi harmonisa jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prinsip kerja SRF-PLL (tiga fasa) dan SOGI-PLL (satu fasa) dalam mengunci frekuensi 50/60 Hz.</p>
  <h4>Poin bahasan</h4><p>Pada SRF-PLL, komponen $v_q$ dipaksa menuju nol oleh PI; pada satu fasa, SOGI (<em>Second-Order Generalized Integrator</em>) membangkitkan sinyal ortogonal ($v_\alpha, v_\beta$) terfilter; batas bandwidth PLL terhadap gangguan tegangan jala.</p>
  <h4>Definisi &amp; notasi</h4><p>Transfer function SOGI: $D(s) = \frac{k\omega_1 s}{s^2 + k\omega_1 s + \omega_1^2}$ (band-pass $v_\alpha$) dan $Q(s) = \frac{k\omega_1^2}{s^2 + k\omega_1 s + \omega_1^2}$ (low-pass $90^\circ$ tertinggal $v_\beta$). Nilai optimum redaman $k = \sqrt{2} \approx 1{,}414$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan frekuensi tengah $\omega_1$, (2) pilih $k = 1{,}414$, (3) atur bandwidth PI PLL di rentang $15$–$30\text{ Hz}$ agar kebal harmonisa orde 5/7 namun tetap tanggap terhadap perubahan frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem 50 Hz ($\omega_1 = 314{,}16\text{ rad/s}$) dengan $k = 1{,}414$, magnitudo harmonisa ke-5 ($250\text{ Hz}$) pada keluaran kuadratur $Q(s)$ teredam sebesar $|Q(j5\omega_1)| \approx \frac{1{,}414}{24} = 0{,}059$ ($-24{,}6\text{ dB}$). Latihan: Berapa redaman kira-kira untuk harmonisa ke-3 ($150\text{ Hz}$) pada keluaran $Q(s)$? (jawaban: $\frac{1{,}414}{8} = 0{,}177$, atau $-15{,}0\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi fault ride-through LVRT/HVRT (Buku 10 Integrasi PLTS dan Grid Code).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak bagi pengendalian $dq$ (11B) dan operasi solar inverter Bab 17. Sumber rujukan: Teodorescu et al. (2011), Bab 4 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih bandwidth PLL terlalu tinggi ($>100\text{ Hz}$) sehingga riak harmonisa jala masuk ke referensi sudut $\theta$ dan mendistorsi arus keluaran.</p>
  </details>
  <details>
  <summary><h3>E. Diskretisasi Kontroler (Tustin Pre-Warped) dan Pengaruh Tunda Digital</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan fungsi alih domain-$s$ menjadi persamaan beda yang akurat pada interrupt MCU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan transformasi bilinier Tustin dan memperhitungkan marjin fasa akibat tunda komputasi $1{,}5 T_s$.</p>
  <h4>Poin bahasan</h4><p>Pemetaan $s = \frac{2}{T_s}\frac{1-z^{-1}}{1+z^{-1}}$; efek pergeseran kutub resonansi (<em>frequency warping</em>); kerugian fasa $\Delta\phi = -\omega \cdot 1{,}5 T_s$ pada frekuensi crossover.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlambatan fasa akibat tunda sampling + ZOH ($1{,}5 T_s$): $\Delta\phi(\text{deg}) = -540^\circ \cdot f \cdot T_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung tunda fasa pada $f_c = f_{bw,i}$, (2) kurangkan dari phase margin kontinu, (3) diskretisasi quasi-PR dengan Tustin pre-warped pada $\omega_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kontroler berjalan pada $f_s = 10\text{ kHz}$ ($T_s = 100\,\mu\text{s}$). Pada frekuensi crossover loop arus $f_{bw} = 1\text{ kHz}$, tunda digital memakan fasa sebesar $\Delta\phi = -540^\circ \cdot 1000 \cdot 100\times 10^{-6} = -54^\circ$! Latihan: Jika $f_s$ dinaikkan ke $20\text{ kHz}$ ($T_s = 50\,\mu\text{s}$), berapa pengurangan kerugian fasa pada $1\text{ kHz}$? (jawaban: menjadi $-27^\circ$, hemat margin $27^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada implementasi kontroler linier digital.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 11 dengan firmware praktis pada Bab 18. Sumber rujukan: Teodorescu et al. (2011), Bab 4 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi Euler maju untuk resonator PR sehingga kutub bergeser keluar lingkaran satuan dan berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Inverter Multilevel: NPC, T-Type, dan Cascaded H-Bridge</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan keuntungan inverter tiga level dan multilevel dalam menurunkan tegangan blok sakelar, mengurangi THD keluaran, serta menekan ukuran filter pada sistem daya menengah.</p>
  <details>
  <summary><h3>A. Topologi Three-Level Neutral-Point Clamped (NPC)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur empat sakelar dan dua dioda penjepit per lengan pada inverter tiga level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tegangan blok sakelar ($V_{\mathrm{dc}}/2$) dan keluaran tiga keadaan ($+V_{\mathrm{dc}}/2, 0, -V_{\mathrm{dc}}/2$) per lengan NPC.</p>
  <h4>Poin bahasan</h4><p>Dioda clamping mengunci tegangan sakelar ke setengah bus DC; keluaran line-to-line lima level; penurunan $dv/dt$ sebesar 50% dibanding 2-level; distribusi rugi tidak merata antara sakelar dalam dan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan keluaran fasa ke titik tengah netral: $v_{ao} \in \{+V_{\mathrm{dc}}/2, 0, -V_{\mathrm{dc}}/2\}$. Rating tegangan tiap sakelar: $V_{\mathrm{sw}} = V_{\mathrm{dc}}/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: untuk bus DC $1000\text{ V}$ (solar inverter 3 fasa 100 kW), topologi 2-level butuh IGBT 1200–1700 V, sedangkan NPC 3-level cukup memakai IGBT/MOSFET 650 V (rugi pensaklaran jauh lebih rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus DC $800\text{ V}$ pada NPC 3-level memberi tegangan blok per sakelar $400\text{ V}$ (aman memakai IGBT 650 V dengan margin 61%). Dengan $f_{\mathrm{sw}} = 16\text{ kHz}$, lompatan tegangan per langkah hanya $400\text{ V}$, menurunkan rugi inti filter secara signifikan dibanding $800\text{ V}$ pada 2-level. Latihan: Berapa level tegangan line-to-line yang dihasilkan oleh inverter NPC 3-level tiga fasa? (jawaban: $2(3)-1 = 5$ level).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dasar topologi; algoritma penyeimbangan titik netral kompleks dibatasi pada konsep Subbab 12C.</p>
  <h4>Keterkaitan</h4><p>Merujuk TI SPRABS6 (*Center-Aligned SVPWM Realization for 3-Phase 3-Level Inverter*). (merujuk TI SPRABS6 (2012); Holmes &amp; Lipo (2003)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rating sakelar 650 V untuk bus DC 1000 V tanpa memastikan proteksi keseimbangan tegangan kapasitor titik tengah.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Three-Level T-Type untuk Efisiensi Solar Inverter 400 V</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi konduksi topologi T-Type terhadap NPC pada tegangan bus 650–800 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jalur konduksi sakelar vertikal (rating $V_{\mathrm{dc}}$) versus sakelar bidirectional horizontal ($V_{\mathrm{dc}}/2$).</p>
  <h4>Poin bahasan</h4><p>Hanya satu sakelar seri saat menghubungkan ke $+V_{\mathrm{dc}}/2$ atau $-V_{\mathrm{dc}}/2$ (dibanding dua sakelar seri pada NPC); rugi konduksi lebih rendah di indeks modulasi tinggi ($m_a > 0{,}8$); efisiensi puncak $> 98{,}5\%$ pada 16–20 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan rugi konduksi keadaan puncak ($+V_{\mathrm{dc}}/2$): $P_{\mathrm{cond,T}} = V_{CE,\mathrm{sat}} I$ versus $P_{\mathrm{cond,NPC}} = 2 V_{CE,\mathrm{sat}} I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: untuk $V_{\mathrm{dc}} \le 800\text{ V}$ dan $f_{\mathrm{sw}} \le 24\text{ kHz}$, pilih T-Type; untuk $V_{\mathrm{dc}} \ge 1000\text{ V}$ (PLTS utilitas 1500 V), pilih NPC/ANPC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya 50 kW ($V_{\mathrm{dc}} = 750\text{ V}$, $I_{\mathrm{rms}} = 72\text{ A}$). Pada T-Type, rugi konduksi sakelar utama hanya melalui 1 IGBT 1200 V ($V_{CE}=1{,}8\text{ V}$), bukan 2 IGBT 650 V seri ($2 \times 1{,}4 = 2{,}8\text{ V}$). Penurunan rugi konduksi per fasa saat puncak mendekati $72 \cdot (2{,}8-1{,}8) = 72\text{ W}$ (pada konduksi penuh). Latihan: Berapa rating tegangan minimum sakelar horizontal ke netral pada T-Type bus 800 V? (jawaban: $600\text{–}650\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur T-Type 3-level.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung untuk arsitektur solar inverter modern Bab 17. Sumber rujukan: TI SPRABS6 (2012); Holmes &amp; Lipo (2003), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan rating sakelar vertikal atas/bawah ke 650 V seperti pada NPC padahal sakelar tersebut wajib memikul penuh $V_{\mathrm{dc}}$.</p>
  </details>
  <details>
  <summary><h3>C. Keseimbangan Tegangan Titik Tengah Kapasitor (Neutral-Point Balancing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab pergeseran tegangan titik netral ($V_{C1} \neq V_{C2}$) dan metode penyeimbangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arah arus titik tengah $i_{\mathrm{np}}$ untuk vektor kecil positif dan negatif pada modulasi tiga level.</p>
  <h4>Poin bahasan</h4><p>Pasangan vektor redundan (PO/ON) menghasilkan tegangan line-to-line sama tetapi arah arus $i_{\mathrm{np}}$ berlawanan; pengatur proporsional memodifikasi rasio durasi vektor redundan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih tegangan kapasitor: $\Delta V_{\mathrm{np}} = V_{C1} - V_{C2}$. Laju perubahan: $C \frac{d(\Delta V_{\mathrm{np}})}{dt} = -i_{\mathrm{np}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur $V_{C1}$ dan $V_{C2}$, (2) hitung $\Delta V_{\mathrm{np}}$, (3) bila $\Delta V_{\mathrm{np}} > 0$ dan arus fasa keluar positif, perpanjang vektor redundan yang mengosongkan $C_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor bus atas dan bawah $C_1 = C_2 = 1000\,\mu\text{F}$. Jika arus netral tak seimbang rata-rata $i_{\mathrm{np}} = 2\text{ A}$ bertahan selama $10\text{ ms}$, pergeseran tegangan adalah $\Delta V = \frac{2 \cdot 0{,}01}{2 \cdot 1000\times 10^{-6}} = 10\text{ V}$. Latihan: Jika $i_{\mathrm{np}}$ berosilasi pada $3f_1 = 150\text{ Hz}$ dengan amplitudo $3\text{ A}$, hitung riak tegangan puncak-ke-puncak (jawaban: $\approx 3{,}18\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Virtual Space Vector (VSV) lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 12A dan 12B. Sumber rujukan: TI SPRABS6 (2012); Holmes &amp; Lipo (2003), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua kapasitor bus DC seri tanpa resistor penyeimbang statis dan tanpa kontrol penyeimbang dinamis.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Cascaded H-Bridge (CHB) untuk Daya Besar & Energi Surya</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan modul full-bridge secara seri untuk menghasilkan $2N+1$ level tegangan tanpa dioda penjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah level keluaran dan pergeseran fasa karier (PS-PWM) untuk $N$ modul H-bridge seri.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan sumber DC terpisah (sangat cocok untuk string panel surya independen atau paket baterai BESS); pergeseran fasa karier $\phi_k = \frac{180^\circ}{N}$ melipatgandakan frekuensi harmonisa efektif menjadi $2 N f_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah level tegangan keluaran: $M = 2N + 1$. Frekuensi riak efektif PS-PWM: $f_{\mathrm{eff}} = 2 N f_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: untuk $N = 3$ modul H-bridge seri ($M = 7$ level), geser ketiga karier segitiga sebesar $0^\circ, 60^\circ, 120^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter CHB 7-level ($N=3$) dengan $V_{\mathrm{dc}} = 200\text{ V}$ per sel ($600\text{ V}$ total) dan $f_c = 2\text{ kHz}$ menghasilkan frekuensi riak efektif $f_{\mathrm{eff}} = 2 \cdot 3 \cdot 2 = 12\text{ kHz}$ dan langkah tegangan hanya $200\text{ V}$. Latihan: Berapa level tegangan keluaran dan frekuensi efektif untuk $N = 4$ sel dengan $f_c = 1{,}5\text{ kHz}$? (jawaban: $9$ level, $12\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip CHB dasar; arsitektur MMC HVDC berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep full-bridge (Bab 1C) dengan aplikasi solar inverter string besar. Sumber rujukan: TI SPRABS6 (2012); Holmes &amp; Lipo (2003), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyuplai seluruh sel CHB dari satu baterai DC tunggal tanpa isolasi galvanik sehingga memicu hubung singkat langsung.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kuantitatif 2-Level versus 3-Level NPC/T-Type</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks pemilihan jumlah level berdasarkan daya, tegangan bus, dan target THD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jumlah sakelar, rating tegangan, ukuran filter, dan rugi pensaklaran antar-topologi.</p>
  <h4>Poin bahasan</h4><p>Biaya driver lebih tinggi pada 3-level (12 sakelar/driver vs 6) terbayar oleh ukuran filter yang mengecil 40%–50% dan efisiensi puncak yang naik 0,8%–1,5% pada daya $>15\text{ kW}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi tegangan riak efektif pada 3-level: $\Delta I_{L,3L} \approx 0{,}25$–$0{,}50 \times \Delta I_{L,2L}$ untuk $f_{\mathrm{sw}}$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: untuk daya $<5\text{ kW}$ dan $V_{\mathrm{dc}} \le 450\text{ V}$, 2-level unipolar paling ekonomis; untuk daya $>15\text{ kW}$ dan $V_{\mathrm{dc}} \ge 700\text{ V}$, pilih 3-level T-Type/NPC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada solar inverter 30 kW ($V_{\mathrm{dc}} = 750\text{ V}$), menaikkan efisiensi dari 97,2% (2-level) ke 98,5% (T-Type) memangkas panas yang harus dibuang dari $840\text{ W}$ menjadi $450\text{ W}$ (penghematan panas $390\text{ W}$!). Latihan: Berapa penghematan ukuran heatsink kira-kira (proporsional dengan rugi daya)? (jawaban: ~46%).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tingkat sistem dua vs tiga level.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka bahasan isolasi/transformator pada Bab 13. Sumber rujukan: TI SPRABS6 (2012); Holmes &amp; Lipo (2003), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih 3-level NPC untuk inverter 1 kW 12 V di mana tambahan rugi konduksi dan biaya 12 gate driver justru merugikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Inverter Bertransformator Frekuensi Rendah versus Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua arsitektur utama UPS dan inverter surya off-grid: transformator besi 50 Hz di keluaran versus tahap DC-DC push-pull/LLC frekuensi tinggi.</p>
  <details>
  <summary><h3>A. Arsitektur Inverter Transformator Besi (LF 50/60 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis karakteristik daya tahan beban kejut dan isolasi galvanik penuh pada inverter LF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio lilitan transformator, tegangan bus DC baterai rendah (12/24/48 V), dan rugi tanpa beban inti besi.</p>
  <h4>Poin bahasan</h4><p>Input baterai 48 V langsung ke jembatan-H tegangan rendah; transformator step-up 32 Vrms ke 230 Vrms; induktansi bocor trafo berfungsi sebagai bagian filter; tahan lonjakan arus 300% sesaat; bobot fisik sangat berat (~10–15 kg/kW).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio belitan trafo: $N_2/N_1 = \frac{V_{2,\mathrm{rms}}}{V_{1,\mathrm{rms}}}$, dengan $V_{1,\mathrm{rms}} \approx \frac{m_a V_{\mathrm{bat,min}}}{\sqrt{2}}$ (beri margin 10% untuk jatuh tegangan belitan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan tegangan baterai minimum (misal $42\text{ V}$ untuk sistem 48 V), (2) pilih $m_a = 0{,}85$, (3) hitung $V_{1,\mathrm{rms}}$, (4) hitung rasio belitan $N_2/N_1$ untuk $230\text{ V}_{\mathrm{rms}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter LF 48 V ($V_{\mathrm{bat,min}}=42\text{ V}, m_a=0{,}85$): $V_{1,\mathrm{rms}} = \frac{0{,}85 \cdot 42}{1{,}414} = 25{,}2\text{ V}$. Untuk keluaran 230 Vrms (dengan rugi beban 5%), target tanpa beban 242 Vrms: rasio $N_2/N_1 = 242 / 25{,}2 = 9{,}60$. Latihan: Jika sistem 24 V ($V_{\mathrm{min}}=21\text{ V}$), berapa rasio $N_2/N_1$? (jawaban: $19{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan sistem inverter; prosedur lilitan inti EI/toroid dibahas pada rumpun Transformator.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan inverter HF pada Subbab 13B. Sumber rujukan: IEC 62109; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio belitan memakai tegangan baterai nominal 48 V atau float 54 V sehingga tegangan keluaran anjlok saat baterai mulai kosong.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Inverter Frekuensi Tinggi (HF DC-DC + Jembatan-H 400 V)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan arsitektur ringan dan kompak yang mendominasi UPS desktop dan solar inverter modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi kaskade dua tahap ($\eta_{\mathrm{tot}} = \eta_{\mathrm{dc}} \times \eta_{\mathrm{inv}}$) dan penghematan bobot magnetik.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: konverter DC-DC push-pull/full-bridge terisolasi 48 V ke 400 V pada 50–100 kHz; Tahap 2: jembatan-H SPWM 400 V ke 230 Vrms; bobot ~1,5–3 kg/kW; biaya tembaga rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi total sistem kaskade: $\eta_{\mathrm{tot}} = \eta_{\mathrm{dc-dc}} \cdot \eta_{\mathrm{inv}}$. Volume inti transformator HF berbanding terbalik terhadap $f_{\mathrm{sw}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan efisiensi tahap DC-DC $\ge 95\%$ dan tahap inverter $\ge 97\%$, (2) verifikasi arus lonjakan puncak (biasanya dibatasi 150%–200% karena tidak ada inersia magnetik besar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter HF 3 kW dengan $\eta_{\mathrm{dc-dc}} = 94{,}5\%$ dan $\eta_{\mathrm{inv}} = 97{,}0\%$: $\eta_{\mathrm{tot}} = 0{,}945 \cdot 0{,}970 = 91{,}67\%$, total rugi panas $P_{\mathrm{loss}} = 3000(1/0{,}9167 - 1) = 272{,}7\text{ W}$. Latihan: Jika tahap inverter dinaikkan menjadi 98%, hitung efisiensi total (jawaban: $92{,}61\%$).</p>
  <h4>Batas Cakupan</h4><p>Topologi rinci DC-DC push-pull/LLC dibahas pada Buku 20 (Konverter DC-DC).</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur dasar bagi UPS kompak (Bab 16). Sumber rujukan: IEC 62109; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperhitungkan efisiensi jembatan-H 97% tanpa mengalikan rugi tahap DC-DC step-up sehingga heatsink cepat panas.</p>
  </details>
  <details>
  <summary><h3>C. Inverter Tanpa Transformator (Transformerless) dan Arus Bocor Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan efisiensi $>98\%$ dan tantangan arus bocor kapasitansi parasitik panel PV ke bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus bocor common-mode ($i_{\mathrm{cm}}$) yang timbul akibat variasi tegangan common-mode ($v_{\mathrm{cm}}$).</p>
  <h4>Poin bahasan</h4><p>Kapasitansi parasitik bingkai panel surya ke bumi ($C_{\mathrm{pv}} \approx 50$–$150\text{ nF/kW}$); syarat keselamatan VDE 0126-1-1 / IEC 62109 (pemutusan cepat bila $I_{\mathrm{cm}} > 300\text{ mA}$); mengapa SPWM unipolar konvensional gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan common-mode full-bridge: $v_{\mathrm{cm}} = \frac{v_{ao} + v_{bo}}{2}$. Arus bocor kapasitif: $i_{\mathrm{cm}} = C_{\mathrm{pv}} \frac{d v_{\mathrm{cm}}}{dt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan topologi menghasilkan $v_{\mathrm{cm}}$ konstan (bipolar, H5, HERIC, atau half-bridge), (2) pasang sensor arus residu (RCD tipe B/RCMU) di keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Array PV 5 kW memiliki $C_{\mathrm{pv}} = 500\text{ nF}$. Pada SPWM unipolar biasa, $v_{\mathrm{cm}}$ berayun $200\text{ V}_{\mathrm{pp}}$ ($V_{\mathrm{dc}}/2$) pada $f_c = 20\text{ kHz}$ dengan waktu naik $t_r = 100\text{ ns}$: lonjakan arus bocor puncak $i_{\mathrm{cm}} = 500\times 10^{-9} \cdot \frac{200}{100\times 10^{-9}} = 1{,}0\text{ A}$ (jauh melampaui batas trip 300 mA!). Latihan: Jika $v_{\mathrm{cm}}$ dijaga konstan dengan HERIC (hanya sisa riak 1 V pada 100 ns), hitung $i_{\mathrm{cm}}$ (jawaban: $5\text{ mA}$, aman!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji sertifikasi IEC 62109 lengkap.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung bagi topologi H5/HERIC pada Bab 17 (Solar Inverter). Sumber rujukan: IEC 62109; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kutub negatif PV langsung ke netral AC pada jembatan penuh tanpa isolasi.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi dan Pencegahan Komponen DC pada Transformator Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Mencegah saturasi inti transformator LF akibat asimetri pulsa PWM atau offset sensor arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus magnetisasi DC dari sedikit ketidakseimbangan volt-detik ($\Delta V_{\mathrm{dc}}$).</p>
  <h4>Poin bahasan</h4><p>Resistansi belitan primer sangat kecil ($R_p \approx 10$–$50\text{ m}\Omega$); offset DC 50 mV saja dapat mengalirkan arus bias beberapa ampere; teknik injeksi kompensasi loop lambat atau kapasitor blokir DC.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus DC magnetisasi: $I_{\mathrm{mag,dc}} = \frac{V_{\mathrm{offset,dc}}}{R_{\mathrm{primer}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur komponen DC keluaran dengan integrator RC lambat ($\tau \approx 0{,}5$–$2\text{ s}$), (2) kurangkan nilainya dari referensi sinus untuk menjaga offset $< 10\text{ mV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Trafo LF 3 kW memiliki resistansi primer $R_p = 20\text{ m}\Omega$. Ketidakseimbangan dead-time menyebabkan $V_{\mathrm{offset}} = 80\text{ mV}$. Arus DC yang mengalir: $I_{\mathrm{dc}} = 0{,}080 / 0{,}020 = 4{,}0\text{ A}$ (cukup membuat inti jenuh dan berbunyi dengung keras!). Latihan: Berapa $V_{\mathrm{offset}}$ maksimum agar $I_{\mathrm{dc}} \le 0{,}5\text{ A}$? (jawaban: $10\text{ mV}$).</p>
  <h4>Batas Cakupan</h4><p>Khusus pencegahan saturasi trafo pada inverter LF.</p>
  <h4>Keterkaitan</h4><p>Diuji pada prosedur validasi Bab 18. Sumber rujukan: IEC 62109; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen DC 0,1 V di keluaran inverter aman bagi transformator besi berdaya besar.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Arsitektur Isolasi: LF vs HF vs Transformerless</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria biaya, bobot, efisiensi, dan keamanan listrik ketiga arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arsitektur paling tepat untuk UPS industri, UPS rumah tangga, dan inverter PLTS atap.</p>
  <h4>Poin bahasan</h4><p>Evaluasi efisiensi puncak, rasio daya-ke-bobot (W/kg), ketahanan arus lebih, dan tingkat isolasi keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kepadatan daya: LF $\approx 0{,}08\text{ kW/kg}$; HF $\approx 0{,}4$–$0{,}6\text{ kW/kg}$; Transformerless $\approx 0{,}8$–$1{,}2\text{ kW/kg}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) UPS beban motor/induktif berat $\implies$ LF; (2) UPS komputer kompak $\implies$ HF; (3) Solar inverter string efisiensi maksimum $\implies$ Transformerless + RCMU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya atap 10 kW yang dipasang di dinding memerlukan bobot $<25\text{ kg}$ dan $\eta_{\mathrm{EU}} > 98\%$. Hanya arsitektur transformerless yang memenuhi kedua syarat tersebut secara ekonomis (LF akan berbobot $>100\text{ kg}$!). Latihan: Berapa perkiraan bobot inverter LF 5 kW dengan kepadatan $0{,}08\text{ kW/kg}$? (jawaban: $\approx 62{,}5\text{ kg}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas microinverter modular satu panel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum mendalami kapasitor DC-link pada Bab 14. Sumber rujukan: IEC 62109; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arsitektur transformerless pada sistem baterai rumah sakit yang mewajibkan isolasi galvanik penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perancangan Bus DC, Kapasitor DC-Link, dan Sirkuit Pre-Charge</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghitungan kapasitansi dan arus riak gabungan (frekuensi rendah dan PWM) pada bus DC, umur pakai kapasitor elektrolitik, serta perancangan resistor pre-charge.</p>
  <details>
  <summary><h3>A. Arus Riak Frekuensi Tinggi (PWM) pada Kapasitor DC-Link</h3></summary>
  <p><strong>Catatan:</strong> Menghitung stres arus RMS dari pensaklaran PWM untuk mencegah kegagalan termal prematur kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus Kolar/Round untuk mengestimasi $I_{C,\mathrm{rms}}$ sebagai fungsi $m_a$, faktor daya $\cos\phi$, dan arus beban $I_o$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arus riak inverter 1 fasa (didominasi 100 Hz + PWM) dan 3 fasa (hanya PWM frekuensi tinggi, tanpa 100 Hz!); pengaruh $\cos\phi$ maksimum pada $m_a \approx 0{,}6$–$0{,}8$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Kolar untuk inverter 3 fasa: $I_{C,\mathrm{rms}} = I_{o,\mathrm{rms}} \sqrt{2 M \left[\frac{\sqrt{3}}{4\pi} + \cos^2\phi\left(\frac{\sqrt{3}}{\pi} - \frac{9}{16} M\right)\right]}$, dengan $M = \frac{V_{LL,\mathrm{pk}}}{V_{\mathrm{dc}}}$ (atau $m_a$ pada batas SVPWM/SPWM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $I_{C,\mathrm{rms}}$ pada kasus terburuk ($\cos\phi = 1$ dan $M \approx 0{,}61$), (2) bandingkan dengan rating $I_{\mathrm{ripple}}$ kapasitor pada $f_{\mathrm{sw}}$ dan suhu $85^\circ\text{C}/105^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 fasa $I_{o,\mathrm{rms}} = 20\text{ A}, \cos\phi = 1, M = 0{,}61$: nilai di dalam akar adalah $1{,}22 [0{,}1378 + (0{,}5513 - 0{,}3431)] = 0{,}422 \implies I_{C,\mathrm{rms}} = 20 \cdot \sqrt{0{,}422} = 13{,}0\text{ A}_{\mathrm{rms}}$! Latihan: Jika $I_{o,\mathrm{rms}} = 10\text{ A}$ pada kondisi sama, berapa $I_{C,\mathrm{rms}}$? (jawaban: $6{,}5\text{ A}_{\mathrm{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi arus keluaran sinusoidal murni tanpa ketidakseimbangan fasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan riak 100 Hz dari Subbab 1D. Sumber rujukan: Kolar &amp; Round (2006); IEC 62109.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitor DC-link hanya untuk menekan riak tegangan tanpa mengecek apakah rating arus RMS mampu menahan $65\%$ arus fasa beban.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitor Elektrolitik Aluminium versus Kapasitor Film Polypropylene</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi masa pakai (lifetime) terhadap suhu lingkungan dan riak arus internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi umur pakai kapasitor elektrolitik menggunakan hukum Arrhenius (penggandaan umur tiap turun $10^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4><p>Elektrolitik: kepadatan energi tinggi ($\mu$F/cm³), murah, tetapi umur terbatas (2000–5000 jam @ $105^\circ\text{C}$); Film (MKP): ESR sangat kecil, umur $>100.000$ jam, tahan arus riak tinggi, namun volume lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus umur pakai elektrolitik: $L = L_0 \cdot 2^{\frac{T_{\mathrm{max}} - T_{\mathrm{core}}}{10}}$, di mana $T_{\mathrm{core}} = T_{\mathrm{amb}} + P_{\mathrm{ESR}} R_{\mathrm{th}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $P_{\mathrm{ESR}} = I_{C,\mathrm{rms}}^2 \cdot \mathrm{ESR}$, (2) hitung kenaikan suhu internal $\Delta T$, (3) terapkan rumus umur pakai untuk target operasi 10–15 tahun (87.600 jam) pada inverter surya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor elektrolitik berlabel $L_0 = 3000\text{ jam}$ @ $105^\circ\text{C}$. Jika suhu inti aktual dijaga $T_{\mathrm{core}} = 65^\circ\text{C}$ (turun $40^\circ\text{C}$): $L = 3000 \cdot 2^4 = 48.000\text{ jam}$ (~5,5 tahun operasi kontinu). Jika dipaksa beroperasi di $85^\circ\text{C}$: $L = 3000 \cdot 2^2 = 12.000\text{ jam}$ (1,4 tahun!). Latihan: Berapa umur pakai bila $T_{\mathrm{core}} = 55^\circ\text{C}$? (jawaban: $96.000\text{ jam}$, ~11 tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas superkapasitor atau bank baterai.</p>
  <h4>Keterkaitan</h4><p>Pertimbangan keandalan kritis untuk solar inverter 10+ tahun (Bab 17). Sumber rujukan: Kolar &amp; Round (2006); IEC 62109.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kapasitor elektrolitik tepat di sebelah heatsink IGBT panas sehingga umur turun drastis menjadi di bawah 2 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Penyeimbangan Tegangan Kapasitor Seri pada Bus DC 800 V</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resistor bleeding dan memastikan pembagian tegangan merata saat dua kapasitor 450 V diseri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai resistansi $R_b$ berdasarkan arus bocor maksimum kapasitor datasheet dan rugi daya statis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arus bocor ($I_{\mathrm{leak}}$) menyebabkan salah satu kapasitor menerima tegangan lebih dari rating 450 V; aturan praktis $I_{\mathrm{bleed}} \approx 10 \times I_{\mathrm{leak,max}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai resistor bleeding: $R_b = \frac{V_{\mathrm{dc}}/2}{10 I_{\mathrm{leak,max}}}$. Rugi daya per resistor: $P_b = \frac{(V_{\mathrm{dc}}/2)^2}{R_b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cari $I_{\mathrm{leak}}$ maksimum pada suhu tinggi dari datasheet, (2) pilih $R_b$ sehingga arus bleeding 5–10× lebih besar, (3) verifikasi daya resistor dengan margin 2×.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kapasitor $1000\,\mu\text{F}/450\text{ V}$ diseri untuk bus $V_{\mathrm{dc}} = 750\text{ V}$ ($375\text{ V}$ masing-masing). Jika $I_{\mathrm{leak,max}} = 1\text{ mA}$, tetapkan $I_{\mathrm{bleed}} = 10\text{ mA}$: $R_b = 375 / 0{,}01 = 37{,}5\text{ k}\Omega$ (pilih $39\text{ k}\Omega$). Rugi per resistor: $P_b = 375^2 / 39000 = 3{,}61\text{ W}$ (pilih resistor 10 W atau dua resistor $82\text{ k}\Omega$ paralel). Latihan: Jika $V_{\mathrm{dc}} = 800\text{ V}$ dan $R_b = 47\text{ k}\Omega$, hitung rugi daya total kedua resistor (jawaban: $6{,}81\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Mencakup penyeimbangan statis DC; penyeimbangan dinamis NPC dibahas pada Bab 12C.</p>
  <h4>Keterkaitan</h4><p>Prasyarat keamanan pada bus DC tegangan tinggi UPS 3 fasa dan solar inverter. Sumber rujukan: Kolar &amp; Round (2006); IEC 62109.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kapasitor 450 V secara seri tanpa resistor penyeimbang sehingga salah satu kapasitor meledak akibat tegangan berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan Sirkuit Pre-Charge Bus DC dan Relai Bypass</h3></summary>
  <p><strong>Catatan:</strong> Membatasi arus kejut (<em>inrush current</em>) saat kapasitor DC-link kosong pertama kali disambungkan ke sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai resistansi, energi pulsa ($E_{\mathrm{pulse}}$), dan waktu tunggu pengisian hingga 95% $V_{\mathrm{dc}}$.</p>
  <h4>Poin bahasan</h4><p>Tanpa pre-charge, arus lonjakan dapat mencapai ratusan ampere dan melas kontak relai/MCB; penggunaan resistor daya NTC/wirewound + kontaktor bypass; deteksi tegangan siap sebelum menutup relai.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengisian hingga 95% ($3\tau$): $t_{95\%} = 3 R_{\mathrm{pre}} C_{\mathrm{dc}}$. Energi yang diserap resistor (identik dengan energi tersimpan kapasitor): $E_{\mathrm{pre}} = \frac{1}{2} C_{\mathrm{dc}} V_{\mathrm{dc}}^2$. Arus puncak awal: $I_{\mathrm{pk}} = V_{\mathrm{dc}} / R_{\mathrm{pre}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) batasi $I_{\mathrm{pk}} \le 10$–$20\text{ A}$, (2) hitung $R_{\mathrm{pre}}$, (3) hitung energi pulsa $E_{\mathrm{pre}}$ dan pastikan resistor tahan pulsa tunggal tersebut, (4) atur timer bypass $> 3\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus DC $C_{\mathrm{dc}} = 2200\,\mu\text{F}, V_{\mathrm{dc}} = 400\text{ V}$. Target arus puncak $I_{\mathrm{pk}} \le 10\text{ A} \implies R_{\mathrm{pre}} = 40\,\Omega$ (pilih $47\,\Omega$). Arus awal $8{,}5\text{ A}$, energi pulsa $E_{\mathrm{pre}} = 0{,}5 \cdot 2200\times 10^{-6} \cdot 400^2 = 176\text{ J}$, waktu $t_{95\%} = 3 \cdot 47 \cdot 2{,}2\times 10^{-3} = 0{,}31\text{ s}$. Latihan: Hitung $t_{95\%}$ jika $R_{\mathrm{pre}} = 100\,\Omega$ (jawaban: $0{,}66\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian PFC boost (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Bagian wajib dari prosedur penyalaan aman Bab 18. Sumber rujukan: Kolar &amp; Round (2006); IEC 62109.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor film tipis 2 W biasa sebagai pre-charge untuk energi 176 J sehingga resistor langsung putus atau terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Sirkuit Pengosongan Aman (Active/Passive Discharge) Pasca-Pemutusan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tegangan bus DC berbahaya di bawah 60 V DC dalam waktu aman saat inverter dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu pengosongan $t_{\mathrm{dis}}$ untuk memenuhi batas keselamatan pemeliharaan (IEC 62109 / EN 62477).</p>
  <h4>Poin bahasan</h4><p>Batas aman sentuh $< 60\text{ V}_{\mathrm{dc}}$ dalam waktu standar $\le 5$–$60\text{ detik}$ (bergantung kelas alat); penggunaan resistor bleeding yang sama atau sakelar pengosong aktif saat daya padam.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pengosongan eksponensial: $t_{\mathrm{dis}} = R_{\mathrm{tot}} C_{\mathrm{dc}} \ln\left(\frac{V_{\mathrm{dc}}}{60}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $t_{\mathrm{dis}}$ dari resistor bleeding terpasang, (2) jika terlalu lama ($> 60\text{ s}$), tambahkan jalur pengosongan aktif MOSFET yang menutup saat rel daya kontrol hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bus DC $C_{\mathrm{dc}} = 2200\,\mu\text{F}, V_{\mathrm{dc}} = 400\text{ V}$, resistor bleeding $R_b = 47\text{ k}\Omega$: $t_{\mathrm{dis}} = 47000 \cdot 2{,}2\times 10^{-3} \cdot \ln(400/60) = 196\text{ detik}$ (terlalu lama untuk target 60 s!). Untuk tepat 60 s, butuh $R \le 14{,}4\text{ k}\Omega$. Latihan: Hitung waktu pengosongan dengan $R = 10\text{ k}\Omega$ (jawaban: $41{,}7\text{ detik}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keselamatan tegangan sisa bus DC.</p>
  <h4>Keterkaitan</h4><p>Diuji pada checklist keselamatan Bab 18. Sumber rujukan: Kolar &amp; Round (2006); IEC 62109.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyentuh heatsink atau busbar pasca-mematikan MCB tanpa mengukur tegangan kapasitor bus DC terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Penanganan Beban Nonlinier, Arus Puncak, dan Beban Tidak Seimbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi desain inverter ketika menghadapi beban nyata seperti komputer/SMPS (crest factor tinggi), start-up motor induksi, dan ketimpangan fasa.</p>
  <details>
  <summary><h3>A. Karakteristik Beban Nonlinier (Crest Factor 3:1) pada Inverter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh arus pulsa penyearah terhadap tegangan keluaran dan ukuran sakelar inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arus puncak sakelar dan distorsi tegangan akibat impedansi keluaran inverter pada beban $CF = 3$.</p>
  <h4>Poin bahasan</h4><p>Beban IT (server, monitor, LED driver) menarik arus hanya di puncak tegangan sinus; drop tegangan sesaat pada $L_f$ memotong puncak gelombang sinus (*flat-topping*); kebutuhan rating arus puncak UPS.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor puncak arus: $\mathrm{CF} = I_{\mathrm{pk}} / I_{\mathrm{rms}}$. Untuk beban sinus murni $\mathrm{CF} = 1{,}414$; untuk beban komputer standar UPS (IEC 62040-3) $\mathrm{CF} = 3{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan rating arus puncak MOSFET/IGBT dan batas proteksi arus lebih $\ge 3 \times I_{\mathrm{rms,rated}}$, (2) cek bahwa induktor $L_f$ tidak jenuh pada arus puncak beban nonlinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 2 kVA ($V_o = 230\text{ V}_{\mathrm{rms}}$, $I_{\mathrm{rms}} = 8{,}7\text{ A}$) menyuplai beban SMPS dengan $\mathrm{CF} = 3{,}0$. Arus puncak yang harus ditopang sakelar dan induktor adalah $I_{\mathrm{pk}} = 3 \cdot 8{,}7 = 26{,}1\text{ A}$ (bukan $12{,}3\text{ A}$ seperti beban resistif!). Latihan: Jika UPS 5 kVA ($230\text{ V}$) memiliki spesifikasi $\mathrm{CF} = 2{,}8$, hitung $I_{\mathrm{pk}}$ (jawaban: $60{,}9\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dampak di sisi inverter; perbaikan faktor daya di sisi beban dibahas pada Buku 22 (PFC).</p>
  <h4>Keterkaitan</h4><p>Acuan langsung untuk Bab 16 (UPS sesuai IEC 62040-3). (merujuk IEC 62040-3 (2021); Teodorescu et al. (2011)).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan batas saturasi induktor dan trip arus lebih hanya di $1{,}5\times I_{\mathrm{rms}}$ sehingga UPS langsung trip saat menyalakan PC.</p>
  </details>
  <details>
  <summary><h3>B. Penekanan Distorsi Tegangan dengan Kontrol Harmonik Selektif</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki bentuk gelombang sinus saat menyuplai beban nonlinier menggunakan kontroler multi-resonan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kompensator harmonisa ke-3, ke-5, dan ke-7 secara paralel dengan pengendali PR fundamental.</p>
  <h4>Poin bahasan</h4><p>Penurunan impedansi keluaran virtual inverter tepat pada frekuensi 150 Hz, 250 Hz, dan 350 Hz; kompromi kestabilan fasa bila orde harmonisa mendekati batas bandwidth.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontroler multi-resonansi: $G_{MR}(s) = K_p + \frac{2K_{r1}\omega_c s}{s^2+2\omega_c s+\omega_1^2} + \sum_{h=3,5,7} \frac{2K_{rh}\omega_c s}{s^2+2\omega_c s+(h\omega_1)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan $h\omega_1 < \omega_{\mathrm{bw,loop}}/2$, (2) atur $K_{r3}, K_{r5}, K_{r7}$ bertahap sambil memantau $\mathrm{THD}_V$ pada beban penyearah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 50 Hz dengan $f_{bw} = 800\text{ Hz}$ aman menambahkan resonator hingga $h=7$ ($350\text{ Hz} < 400\text{ Hz}$). Pada beban CF=3: tanpa resonator $\mathrm{THD}_V = 8{,}5\%$, dengan resonator $h=3,5,7$ turun menjadi $\mathrm{THD}_V = 2{,}8\%$! Latihan: Jika $f_{bw} = 600\text{ Hz}$, harmonisa ganjil tertinggi yang aman dikompensasi (jawaban: $h=5$, $250\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi harmonisa di atas orde 13.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung dari kontroler PR Subbab 11A. Sumber rujukan: IEC 62040-3; Teodorescu et al. (2011), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan resonator pada harmonisa ke-11/13 saat loop bandwidth terlalu rendah sehingga memicu dering osilasi frekuensi menengah.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitas Arus Start-Up (Inrush) Motor Induksi dan Beban Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kemampuan overload sesaat inverter untuk menyalakan pompa, kulkas, atau kompresor AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arus start DOL (5–7×) terhadap kemampuan termal sementara (150%–300%) inverter.</p>
  <h4>Poin bahasan</h4><p>Arus rotor terkunci (*locked-rotor current*) berlangsung 0,5–3 detik; kurva overload bertingkat (125% selama 10 menit, 150% selama 60 detik, 300% selama 100 ms); proteksi pembatasan arus siklus-demi-siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat daya semu inverter untuk motor DOL: $S_{\mathrm{inv,pk}} \ge k_{\mathrm{start}} \frac{P_{\mathrm{motor}}}{\eta \cdot \mathrm{PF}}$, dengan $k_{\mathrm{start}} \approx 4$–$6$ (kecuali ada soft-starter/VFD).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa arus LRA (<em>Locked Rotor Amps</em>) motor, (2) pastikan kemampuan overload sesaat inverter menopang arus tersebut tanpa trip UVLO bus DC, (3) terapkan soft-start tegangan bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa air 1 HP ($750\text{ W}$), $\eta=0{,}8, \mathrm{PF}=0{,}8$ ($I_{\mathrm{run}} = 5{,}1\text{ A}$). Saat start DOL ($6\times$), arus lonjakan mencapai $30{,}6\text{ A}$ (~7 kVA sesaat). Inverter 1 kW HF biasa akan trip, sedangkan inverter LF 2,5 kW (overload 300% sesaat) atau VFD/soft-start mampu menjalankannya. Latihan: Jika motor 1,5 kW memiliki $I_{\mathrm{run}} = 10\text{ A}$ dan LRA = $50\text{ A}$, berapa faktor arus start? (jawaban: $5\times$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada respons inverter stand-alone; kendali motor VFD lengkap dibahas pada cabang Mesin Listrik.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk aplikasi inverter off-grid Bab 16–17. Sumber rujukan: IEC 62040-3; Teodorescu et al. (2011), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membeli inverter 1000 W untuk pompa air 750 W tanpa memeriksa lonjakan arus start 5–6×.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi Keluaran Virtual (Virtual Impedance) untuk Operasi Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus sirkulasi berlebih ketika dua atau lebih inverter dihubungkan paralel tanpa kabel sinkronisasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemiringan kurva droop $P$–$f$ dan $Q$–$V$ serta ukuran resistansi/induktansi virtual.</p>
  <h4>Poin bahasan</h4><p>Konsep kendali droop: frekuensi turun saat daya aktif naik ($f = f_0 - m_p P$), tegangan turun saat daya reaktif naik ($V = V_0 - n_q Q$); peran impedansi virtual memastikan pembagian beban proporsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan droop: $f = f_0 - m_p P$ dengan $m_p = \frac{\Delta f_{\mathrm{max}}}{P_{\mathrm{rated}}}$; $V = V_0 - n_q Q$ dengan $n_q = \frac{\Delta V_{\mathrm{max}}}{Q_{\mathrm{rated}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan deviasi maksimum ($\Delta f = 0{,}5\text{ Hz}$, $\Delta V = 5\%$), (2) hitung $m_p, n_q$, (3) terapkan pengurangan $Z_v i_o$ pada referensi tegangan untuk menstabilkan pembagian arus harmonisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua inverter 5 kW diparalel dengan $\Delta f_{\mathrm{max}} = 0{,}5\text{ Hz}$ dan $\Delta V_{\mathrm{max}} = 11{,}5\text{ V}$ (5% dari 230 V). Koefisien $m_p = 0{,}5/5000 = 10^{-4}\text{ Hz/W}$ dan $n_q = 11{,}5/5000 = 0{,}0023\text{ V/VAR}$. Saat beban bersama 6 kW, masing-masing memikul 3 kW pada frekuensi $49{,}7\text{ Hz}$. Latihan: Jika satu inverter 10 kW diparalel dengan 5 kW (berbagi proporsional), berapa $m_p$ untuk unit 10 kW? (jawaban: $0{,}5\times 10^{-4}\text{ Hz/W}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pengantar operasi paralel; kontrol mikrogrid lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada sistem UPS modular redundan N+1 (Bab 16). Sumber rujukan: IEC 62040-3; Teodorescu et al. (2011), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran AC dua inverter stand-alone secara paralel tanpa sinkronisasi fasa/droop sehingga terjadi arus sirkulasi destruktif.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Arus Ketidakseimbangan pada Sistem Tiga Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjaga simetri tegangan ketiga fasa saat hanya satu fasa yang dibebani berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi tegangan fasa akibat impedansi berbeda dan membandingkan skema kontrol per-fasa versus urutan negatif.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi komponen simetris (urutan positif, negatif, nol); pengendalian independen tiap fasa pada inverter 4-leg; standar batas ketidakseimbangan tegangan $< 2\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor ketidakseimbangan tegangan (VUF): $\mathrm{VUF} = \frac{V_-}{V_+} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan topologi memiliki jalur netral aktif (4-leg atau split-bus besar), (2) gunakan tiga pengendali PR independen untuk $v_a, v_b, v_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ketiga tegangan fasa setelah beban tak seimbang terukur $V_+ = 230\text{ V}$ dan komponen urutan negatif $V_- = 3{,}45\text{ V}$, maka $\mathrm{VUF} = 1{,}5\%$ (lulus standar $<2\%$). Latihan: Berapa batas maksimum $V_-$ agar $\mathrm{VUF} \le 2\%$ pada sistem $230\text{ V}$? (jawaban: $4{,}6\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Khusus sisi beban inverter UPS/off-grid.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan arsitektur 4-leg pada Subbab 4E. Sumber rujukan: IEC 62040-3; Teodorescu et al. (2011), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hanya satu regulator tegangan urutan positif untuk beban 3 fasa tak seimbang sehingga fasa berbeban berat mengalami drop tegangan tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi 1: Uninterruptible Power Supply (UPS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh teori inverter PWM ke dalam perancangan UPS offline, line-interactive, dan online double-conversion sesuai klasifikasi IEC 62040-3.</p>
  <details>
  <summary><h3>A. Klasifikasi UPS Menurut IEC 62040-3: VFD, VI, dan VFI</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga kelas UPS berdasarkan waktu alih dan stabilitas tegangan/frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur UPS yang tepat untuk PC rumah, server rack, dan peralatan medis kritis.</p>
  <h4>Poin bahasan</h4><p>VFD (Offline/Standby, waktu alih 4–10 ms); VI (Line-Interactive + AVR, 2–6 ms); VFI (Online Double-Conversion, 0 ms waktu alih, isolasi penuh dari gangguan jala).</p>
  <h4>Definisi &amp; notasi</h4><p>Kode klasifikasi IEC 62040-3 (contoh `VFI-SS-111`): 3 huruf pertama = kestabilan keluaran; 2 huruf tengah = bentuk gelombang normal/baterai (`SS` = sinusoidal); 3 digit akhir = waktu transien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi toleransi waktu jeda beban (server modern ATX tahan ~16 ms, beban medis/PLC butuh 0 ms), (2) pilih kelas VFD/VI/VFI dan pastikan bentuk gelombang `SS` untuk beban PFC aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Server dengan PSU PFC aktif sering trip saat diberi UPS gelombang kotak/kuasi-sinus (waktu alih 8 ms). Solusi minimal adalah UPS `VI-SS` atau `VFI-SS-111` (waktu alih 0 ms, sinus murni). Latihan: Apa arti kode `S` pertama pada `VFI-SS-111`? (jawaban: keluaran sinusoidal pada mode normal).</p>
  <h4>Batas Cakupan</h4><p>Standar internasional IEC 62040-3; instalasi gedung diatur standar ketenagalistrikan nasional (PUIL).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1–15 ke studi kasus aplikasi nyata. Sumber rujukan: IEC 62040-3; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang UPS standby gelombang kuasi-sinus untuk server modern yang menggunakan SMPS PFC aktif.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Online Double-Conversion dan Static Bypass Switch</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis aliran daya kontinu rectifier-baterai-inverter serta proteksi perpindahan ke bypass jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus pengisian baterai, ukuran bus DC, dan koordinasi perpindahan static bypass tanpa jeda.</p>
  <h4>Poin bahasan</h4><p>Tahap penyearah PFC menjaga bus DC 380–400 V (1 fasa) atau 700–800 V (3 fasa); inverter bekerja 100% waktu; sakelar statis TRIAC/SCR memindahkan beban ke jala bila inverter overload/rusak dalam $< 2\text{ ms}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi mode double-conversion: $\eta_{\mathrm{DC}} = \eta_{\mathrm{rect}} \cdot \eta_{\mathrm{inv}}$. Mode Eco (bypass langsung dengan pantauan jala) menaikkan efisiensi ke ~99%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bypass mulus: (1) kunci fasa inverter agar selaras sudut dengan jala ($\Delta\theta < 2^\circ$), (2) pemicuan TRIAC bypass saat inverter dimatikan agar tidak terjadi arus hubung singkat silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS online 10 kVA ($P_o = 9\text{ kW}, \mathrm{PF}=0{,}9$) dengan $\eta_{\mathrm{rect}} = 97\%, \eta_{\mathrm{inv}} = 96{,}5\%$: $\eta_{\mathrm{tot}} = 93{,}6\%$, panas terbuang $P_{\mathrm{loss}} = 615\text{ W}$ (memerlukan ventilasi paksa). Latihan: Hitung daya input dari jala pada beban penuh 9 kW (jawaban: $9615\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail penyearah PFC boost (Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan inverter PWM dengan proteksi SCR/TRIAC (Buku 18). Sumber rujukan: IEC 62040-3; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perpindahan bypass ke jala tanpa sinkronisasi fasa sehingga memicu arus kejut setara hubung singkat.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Ukuran Bank Baterai dan Arus Bus DC Saat Padam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas Ampere-jam (Ah) baterai untuk durasi cadangan (*runtime*) tertentu dengan koreksi efisiensi dan Peukert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah sel baterai seri, kapasitas Ah, dan arus DC puncak pada akhir pengosongan (*end-of-discharge*).</p>
  <h4>Poin bahasan</h4><p>Tegangan sel nominal 12 V (VRLA/AGM) vs LiFePO₄ (3,2 V/sel); penurunan tegangan hingga 1,75 V/sel (10,5 V per blok 12 V); batas faktor pemakaian (*DoD*) 80% untuk LiFePO₄ vs 50% untuk timbal-asam.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus baterai maksimum (kondisi terburuk): $I_{\mathrm{bat,max}} = \frac{P_o}{\eta_{\mathrm{inv}} \cdot V_{\mathrm{bat,min}}}$. Energi baterai minimum: $E_{\mathrm{bat}} = \frac{P_o \cdot t_{\mathrm{h}}}{\eta_{\mathrm{inv}} \cdot \mathrm{DoD}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan beban $P_o$ dan durasi $t_{\mathrm{h}}$ (jam), (2) hitung energi bersih dibagi efisiensi dan DoD, (3) pilih string baterai dan periksa kabel/sekering DC terhadap $I_{\mathrm{bat,max}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 3 kW, backup 30 menit ($0{,}5\text{ jam}$), $\eta_{\mathrm{inv}} = 92\%$, bus baterai 96 V ($8\times 12\text{ V}$, $V_{\mathrm{min}} = 84\text{ V}$), LiFePO₄ $\mathrm{DoD}=0{,}85$: $E_{\mathrm{bat}} = \frac{3000 \cdot 0{,}5}{0{,}92 \cdot 0{,}85} = 1918\text{ Wh}$ ($\approx 20\text{ Ah}$ @ 96 V). Arus puncak akhir pengosongan: $I_{\mathrm{bat,max}} = \frac{3000}{0{,}92 \cdot 84} = 38{,}8\text{ A}$. Latihan: Hitung $I_{\mathrm{bat,max}}$ jika menggunakan bus 48 V ($V_{\mathrm{min}} = 42\text{ V}$) (jawaban: $77{,}6\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada neraca daya listrik; manajemen sel BMS dibahas pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perancangan detail studi kasus UPS 3 kVA pada Subbab 16D. Sumber rujukan: IEC 62040-3; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ukuran sekering baterai dari arus nominal 48 V tanpa memperhitungkan lonjakan arus saat tegangan baterai turun ke batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Terpadu: Spesifikasi Inverter UPS Online 3 kVA / 230 V</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus dari Bab 1–16 menjadi satu lembar spesifikasi rekayasa lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran komponen utama (DC-link, $L_f, C_f, f_{\mathrm{sw}}, m_a$, dead-time, rating sakelar) untuk UPS 3 kVA.</p>
  <h4>Poin bahasan</h4><p>Bus DC 380–400 V; topologi full-bridge SPWM unipolar 20 kHz ($f_{\mathrm{eff}} = 40\text{ kHz}$); target $\mathrm{THD}_V < 2\%$ beban linier dan $< 5\%$ beban nonlinier $\mathrm{CF}=3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan parameter: $I_{o,\mathrm{rms}}=13{,}0\text{ A}$, $I_{o,\mathrm{pk}}=18{,}4\text{ A}$ (linier), $I_{\mathrm{pk,NL}}=39{,}0\text{ A}$ (CF=3), $m_a = 0{,}856$ (@ 380 V), $L_f = 0{,}56\text{ mH}$, $C_f = 15\,\mu\text{F}$ ($f_r = 1{,}74\text{ kHz}$), $C_{\mathrm{dc}} = 2\times 1000\,\mu\text{F}/450\text{ V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi desain: cek (1) margin $V_{\mathrm{DS}}$ terhadap 600–650 V MOSFET/IGBT, (2) riak arus induktor $\approx 24\%$, (3) arus riak kapasitor 100 Hz = $6{,}2\text{ A}$, (4) batas proteksi arus puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi riak arus pada $V_{\mathrm{dc}}=400\text{ V}, L_f=0{,}56\text{ mH}, f_c=20\text{ kHz}$: $\Delta I_L = \frac{400}{8\cdot 20000\cdot 0{,}56\times 10^{-3}} = 4{,}46\text{ A}_{\mathrm{pp}}$ (24,2% dari $18{,}4\text{ A}$). Energi tersimpan pada bus DC 2000 $\mu$F: $E = 160\text{ J}$ (cukup menopang beban penuh 2,7 kW selama $\approx 15\text{ ms}$ hingga 340 V). Latihan: Jika $f_c$ dinaikkan menjadi 40 kHz dengan MOSFET SiC, berapa nilai $L_f$ baru untuk riak yang sama? (jawaban: $0{,}28\text{ mH}$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus desain konseptual sebelum perakitan fisik dan pengujian Bab 18.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali Subbab 3C, 7B–7C, 10A, dan 14A. Sumber rujukan: IEC 62040-3; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $V_{\mathrm{dc}} = 350\text{ V}$ tanpa menyadari cadangan hold-up time hampir nol saat jatuh tegangan jala singkat.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi Mode Beban Ringan dan Fitur Green/Burst Mode</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan rugi tanpa beban UPS yang sebagian besar hidup pada utilisasi 20%–40%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyumbang rugi tetap (<em>no-load loss</em>) dan cara menguranginya.</p>
  <h4>Poin bahasan</h4><p>Rugi tetap meliputi kipas, relai, catu daya kontrol, arus reaktif $C_f$, dan rugi pensaklaran PWM; penurunan $f_{\mathrm{sw}}$ adaptif pada beban ringan; kompromi THD saat burst mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pada beban sebagian $k$: $\eta(k) = \frac{k P_n}{k P_n + P_0 + k^2 P_{\mathrm{cu}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ukur $P_0$ tanpa beban (target $< 1\%$ dari $P_n$ pada UPS modern); kurangi rugi tetap melalui gate driver hemat energi dan pemilihan kapasitor $C_f$ proporsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UPS 3 kW memiliki $P_0 = 35\text{ W}$ dan $P_{\mathrm{cu}} = 90\text{ W}$. Pada beban 100%: $\eta = 3000/3125 = 96{,}0\%$. Pada beban 20% ($600\text{ W}$): $\eta = 600/(600+35+3{,}6) = 93{,}96\%$. Jika $P_0$ turun ke $18\text{ W}$, efisiensi beban 20% naik ke $96{,}53\%$! Latihan: Hitung efisiensi pada beban 50% dengan $P_0 = 35\text{ W}$ (jawaban: $1500/1557{,}5 = 96{,}31\%$).</p>
  <h4>Batas Cakupan</h4><p>Khusus strategi manajemen rugi beban ringan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka Bab 17 (Solar Inverter). Sumber rujukan: IEC 62040-3; Rashid (2014), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kualitas UPS hanya dari efisiensi beban 100% padahal rata-rata beban ruang server sering berada di 25%–40%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi 2: Solar Inverter (PLTS Off-Grid dan String On-Grid)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas integrasi inverter PWM dengan karakteristik sumber panel surya (PV), topologi pengurang arus bocor H5/HERIC, dan antarmuka tegangan MPPT.</p>
  <details>
  <summary><h3>A. Karakteristik Sumber PV dan Kebutuhan Rentang Tegangan Bus DC</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan desain indeks modulasi inverter terhadap variasi tegangan rangkaian terbuka ($V_{oc}$) dan titik daya maksimum ($V_{mp}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan string PV maksimum pada suhu dingin dan minimum pada suhu panas untuk menjamin operasi linear.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu negatif tegangan PV ($-0{,}28\%$ hingga $-0{,}35\%/^\circ\text{C}$); perbedaan antara $V_{oc,\mathrm{max}}$ (pagi dingin) dan $V_{mp,\mathrm{min}}$ (siang panas); perlunya tahap boost MPPT di depan inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi suhu $V_{oc}$: $V_{oc}(T) = V_{oc,\mathrm{STC}} \cdot [1 + \beta_V (T - 25^\circ\text{C})]$, dengan $\beta_V < 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $V_{oc}$ pada suhu minimum lokasi (misal $5^\circ\text{C}$), pastikan $< V_{\mathrm{dc,max}}$ inverter (600/1000/1500 V), (2) pastikan $V_{mp}$ minimum $> \sqrt{2} V_{o,\mathrm{rms}}$ (atau dibantu boost MPPT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: String 10 panel ($V_{oc,\mathrm{STC}} = 49\text{ V}, V_{mp} = 41\text{ V}, \beta_V = -0{,}30\%/^\circ\text{C}$). Pada suhu dingin $5^\circ\text{C}$ ($\Delta T = -20^\circ\text{C}$): $V_{oc} = 490 \cdot [1 + (-0{,}003)(-20)] = 519{,}4\text{ V}$ (aman di bawah 600 V!). Pada suhu sel panas $65^\circ\text{C}$ ($\Delta T = +40^\circ\text{C}$): $V_{mp} = 410 \cdot [1 - 0{,}12] = 360{,}8\text{ V}$ (butuh sedikit boost untuk 230 Vrms dengan margin). Latihan: Jika ada 12 panel, berapa $V_{oc}$ pada $5^\circ\text{C}$? (jawaban: $623{,}3\text{ V}$, melampaui 600 V!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas tegangan bus DC inverter; algoritma MPPT (P&amp;O/IncCond) dan sertifikasi grid-tie dibahas di Buku 10 Integrasi PLTS dan Grid Code.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas indeks modulasi Bab 3 dengan realitas sumber surya. Sumber rujukan: IEC 62109; Teodorescu et al. (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Merancang jumlah panel seri hanya memakai nilai $V_{mp}$ STC ($25^\circ\text{C}$) sehingga inverter meledak oleh lonjakan $V_{oc}$ saat cuaca dingin.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Transformerless Populer: H5 dan HERIC</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengisolasi panel PV dari jala saat fase freewheeling untuk meniadakan arus bocor common-mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jalur arus bebas (*freewheeling*) dan jumlah sakelar aktif pada H5 dan HERIC.</p>
  <h4>Poin bahasan</h4><p>H5 (SMA): menambah 1 sakelar seri di rel DC positif untuk memutus PV saat nol; HERIC (Sunways): menambah cabang AC bypass dua sakelar bidirectional di sisi AC sehingga arus bebas tidak lewat DC-link.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada H5 dan HERIC, tegangan common-mode terjaga hampir konstan di $v_{\mathrm{cm}} \approx V_{\mathrm{dc}}/2$ sepanjang siklus PWM, menurunkan $i_{\mathrm{cm}}$ di bawah $20\text{ mA}$ (jauh di bawah ambang 300 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: H5 hemat satu sakelar tetapi rugi konduksi sedikit lebih tinggi (3 sakelar seri saat aktif); HERIC butuh 6 sakelar tetapi rugi konduksi rendah (2 sakelar seri saat aktif) dan efisiensi Eropa tertinggi ($>98\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya 5 kW 1 fasa ($V_{\mathrm{dc}}=400\text{ V}, I_{\mathrm{rms}}=21{,}7\text{ A}$). Dengan $V_{CE}=1{,}5\text{ V}$, rugi konduksi keadaan aktif H5 ($\sim 3 V_{CE} I$) lebih tinggi daripada HERIC ($\sim 2 V_{CE} I$) sekitar $21{,}7\text{ W}$ pada konduksi penuh. Latihan: Mengapa cabang bypass HERIC tidak dapat mengalirkan daya reaktif tanpa modifikasi pola PWM? (jawaban: karena jalur freewheeling AC harus mengizinkan arus berlawanan arah terhadap tegangan jala).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kerja elektrik topologi H5/HERIC; uji sertifikasi grid-tie tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Solusi langsung atas masalah arus bocor dari Subbab 13C. Sumber rujukan: IEC 62109; Teodorescu et al. (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SPWM unipolar full-bridge standar untuk inverter surya atap tanpa pemutusan DC/AC bypass sehingga RCD terus-menerus trip.</p>
  </details>
  <details>
  <summary><h3>C. Inverter Surya Off-Grid dan Hybrid dengan Integrasi Baterai</h3></summary>
  <p><strong>Catatan:</strong> Memadukan masukan panel surya, penyimpanan baterai, beban lokal, dan mode cadangan jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan neraca daya bus DC bersama dan prioritas aliran daya pada inverter hybrid.</p>
  <h4>Poin bahasan</h4><p>Topologi bus DC bersama 380–450 V: PV boost MPPT + DC-DC dua arah baterai 48 V + jembatan-H inverter; proteksi pemutus baterai otomatis saat SOC rendah; peralihan mulus on-grid ke off-grid.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan neraca daya sesaat bus DC: $P_{\mathrm{pv}} + P_{\mathrm{bat,dis}} - P_{\mathrm{bat,chg}} = P_{\mathrm{load}} / \eta_{\mathrm{inv}} + P_{\mathrm{grid,exp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kontrol: bila $P_{\mathrm{pv}} > P_{\mathrm{load}}$, arahkan surplus untuk mengisi baterai; setelah baterai penuh, ekspor ke jala (jika diizinkan) atau kurangi daya PV (<em>curtailment</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siang hari panel menghasilkan $4{,}2\text{ kW}$, beban rumah $1{,}8\text{ kW}$ ($\eta_{\mathrm{inv}}=95\% \implies 1{,}89\text{ kW}$ dari bus DC). Surplus daya ke pengisian baterai adalah $4{,}2 - 1{,}89 = 2{,}31\text{ kW}$ (pada bus baterai 52 V, arus isi $\approx 44{,}4\text{ A}$). Latihan: Jika sore hari $P_{\mathrm{pv}} = 0{,}8\text{ kW}$ dan beban $2{,}5\text{ kW}$ ($\eta_{\mathrm{inv}}=95\%$), berapa daya yang harus ditarik dari baterai? (jawaban: $1{,}83\text{ kW}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan ekspor-impor utilitas PLN/SPLN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem inverter Bab 16–17 dengan penyimpanan EV/baterai (Buku 23). Sumber rujukan: IEC 62109; Teodorescu et al. (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mematikan manajemen beban baterai saat kapasitas tersisa kritis sehingga bus DC ambruk dan inverter mati mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Efisiensi Eropa ($\eta_{\mathrm{EU}}$) dan CEC untuk Inverter Surya</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan desain inverter pada beban 30%–50% sesuai profil radiasi matahari aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan bobot efisiensi Eropa ($\eta_{\mathrm{EU}}$) versus California Energy Commission ($\eta_{\mathrm{CEC}}$).</p>
  <h4>Poin bahasan</h4><p>Profil iradiasi Eropa lebih banyak beban rendah; profil California lebih tinggi di beban 50%–75%; strategi pemakaian kapasitor film dan DPWM untuk memaksimalkan efisiensi paruh-beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus CEC: $\eta_{\mathrm{CEC}} = 0{,}04\eta_{10\%} + 0{,}05\eta_{20\%} + 0{,}12\eta_{30\%} + 0{,}21\eta_{50\%} + 0{,}53\eta_{75\%} + 0{,}05\eta_{100\%}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: hitung kedua angka tertimbang dari pengukuran efisiensi di 6 titik beban; prioritaskan perbaikan rugi pada titik bobot terbesar (50% untuk EU, 75% untuk CEC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter surya memiliki $\eta_{10\%}=94{,}5, \eta_{20\%}=96{,}5, \eta_{30\%}=97{,}4, \eta_{50\%}=98{,}1, \eta_{75\%}=98{,}0, \eta_{100\%}=97{,}2\%$. Hitung $\eta_{\mathrm{CEC}} = 0{,}04(94{,}5)+0{,}05(96{,}5)+0{,}12(97{,}4)+0{,}21(98{,}1)+0{,}53(98{,}0)+0{,}05(97{,}2) = 97{,}69\%$. Latihan: Titik beban mana yang memiliki pengaruh terbesar pada $\eta_{\mathrm{CEC}}$? (jawaban: beban 75% dengan bobot 53%).</p>
  <h4>Batas Cakupan</h4><p>Melengkapi perhitungan $\eta_{\mathrm{EU}}$ pada Subbab 1E.</p>
  <h4>Keterkaitan</h4><p>Standar evaluasi kinerja inverter komersial. Sumber rujukan: IEC 62109; Teodorescu et al. (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya mempromosikan efisiensi puncak ($\eta_{\mathrm{max}}$) tanpa melaporkan efisiensi tertimbang EU/CEC.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Cakupan Solar Inverter terhadap Grid Code</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas teknis buku ini terhadap persyaratan sertifikasi koneksi jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fitur internal inverter PWM versus fitur kepatuhan jala yang dibahas di Buku 10 Integrasi PLTS dan Grid Code.</p>
  <h4>Poin bahasan</h4><p>Dalam buku ini: pembangkitan PWM, filter LCL, $\mathrm{THD}$, arus bocor H5/HERIC, neraca daya bus DC. Di luar buku ini: anti-islanding aktif (SFS/AFD), LVRT/HVRT, uji sertifikasi IEEE 1547 / UL 1741 / IEC 62116.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan; pemetaan antarmuka berbasis daftar tanggung jawab sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: tim elektronika daya memvalidasi performa perangkat keras (THD, efisiensi, proteksi DESAT), lalu menyerahkan ke tim sistem tenaga untuk verifikasi kode jala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika solar inverter 10 kW diuji di bangku laboratorium dengan beban resistif/simulator jala, target buku ini adalah $\mathrm{TDD} < 5\%$, $\eta_{\mathrm{EU}} > 97{,}5\%$, dan $i_{\mathrm{cm}} < 30\text{ mA}$. Pengujian trip pemutusan jala selama 2 detik (anti-islanding) diserahkan ke Buku 10. Latihan: Dokumen mana yang mengatur batas THD di PCC secara umum? (jawaban: IEEE Std 519-2022).</p>
  <h4>Batas Cakupan</h4><p>Penegasan batas cakupan disiplin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka Bab 18 (pengujian dan validasi laboratorium). Sumber rujukan: IEC 62109; Teodorescu et al. (2011), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira lulus uji THD laboratorium sudah otomatis membuat inverter memenuhi izin sambung jala utilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Simulasi, Prototipe, dan Pengujian Laboratorium Inverter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur verifikasi aman dari tahap simulasi (PLECS/LTspice/PSIM) hingga penyalaan awal (*bring-up*) dan pengujian beban penuh di laboratorium.</p>
  <details>
  <summary><h3>A. Pemodelan dan Simulasi Inverter PWM di LTspice/PLECS/PSIM</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi desain filter, riak arus, dan logika kontrol sebelum memesan PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun simulasi rangkaian termasuk parasitik ($L_\sigma$, ESR, dead-time) dan melakukan ekstraksi FFT.</p>
  <h4>Poin bahasan</h4><p>Model sakelar ideal vs realistis ($R_{DS(\mathrm{on})}$, $V_{CE}$, kapasitansi); penetapan langkah waktu maksimum (*max timestep*) minimal $1/100$ periode PWM; analisis FFT jendela 10 siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah waktu simulasi maksimum: $\Delta t_{\mathrm{max}} \le \frac{1}{100 f_c}$. Untuk $f_c = 20\text{ kHz}$, gunakan $\Delta t_{\mathrm{max}} \le 0{,}5\,\mu\text{s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji open-loop dulu untuk cek $V_{o,\mathrm{rms}}$ dan bentuk gelombang, (2) sisipkan dead-time dan periksa arus shoot-through, (3) aktifkan loop tertutup dan beri beban kejut 10%→100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simulasi inverter 20 kHz ($T_c = 50\,\mu\text{s}$) selama 200 ms (10 siklus 50 Hz) dengan langkah $0{,}25\,\mu\text{s}$ menghasilkan 800.000 titik data, cukup tajam untuk melihat efek dead-time $0{,}5\,\mu\text{s}$ dan mengukur THD akurat hingga orde 50. Latihan: Berapa $\Delta t_{\mathrm{max}}$ untuk inverter 40 kHz? (jawaban: $0{,}25\,\mu\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan metodologi simulasi umum tanpa ketergantungan lisensi perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penghematan biaya sebelum perakitan perangkat keras (Subbab 18B–18E). Sumber rujukan: IEC 61000-4-7; IEEE Std 519-2022. (merujuk IEC 61000-4-7 (2002); IEEE Std 519-2022 (2022)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan langkah waktu otomatis terlalu besar sehingga pulsa PWM sempit hilang dan hasil THD tampak lebih bagus dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Penyalaan Awal Aman (Power-On Bring-Up Sequence)</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan risiko kerusakan semikonduktor saat menyalakan prototipe pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan pengujian bertahap dari tegangan kontrol hingga beban penuh dengan catu daya terbatas arus.</p>
  <h4>Poin bahasan</h4><p>Uji kontinuitas tanpa daya (cek hubung singkat DC+ ke DC- dan gate ke source); uji sinyal gate dengan osiloskop tanpa bus DC; uji bus DC rendah (24–48 V) dengan batas arus 1 A; kenaikan bertahap menuju 400 V.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas arus catu daya laboratorium saat uji awal: $I_{\mathrm{limit}} = 0{,}5$–$2{,}0\text{ A}$ (di bawah batas kerusakan termal sesaat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 langkah: (1) verifikasi rel $\pm 15\text{ V}/5\text{ V}/3{,}3\text{ V}$, (2) verifikasi dead-time komplementer langsung di pin gate, (3) sambung bus DC 30 V + beban lampu pijar, (4) periksa polaritas sensor arus/tegangan, (5) naikkan tegangan bertahap hingga nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji 30 V DC dengan $m_a = 0{,}8$ dan beban resistif $30\,\Omega$, keluaran sinus seharusnya $V_{o,\mathrm{rms}} = \frac{0{,}8\cdot 30}{1{,}414} = 17{,}0\text{ V}_{\mathrm{rms}}$ dan arus $0{,}57\text{ A}$. Jika arus melonjak menyentuh batas 1 A, segera matikan dan periksa dead-time/wiring. Latihan: Berapa tegangan keluaran harapan pada uji 48 V DC dengan $m_a = 0{,}85$? (jawaban: $28{,}8\text{ V}_{\mathrm{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan dasar tegangan tinggi laboratorium ($>60\text{ V}_{\mathrm{dc}}$).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan verifikasi proteksi DESAT dan pre-charge (Bab 10 &amp; 14). Sumber rujukan: IEC 61000-4-7; IEEE Std 519-2022. (merujuk IEC 61000-4-7 (2002); IEEE Std 519-2022 (2022)).</p>
  <h4>Kesalahan umum</h4><p>Langsung mencolokkan prototipe inverter baru ke jala 230 V atau bus DC 400 V tanpa uji tegangan rendah terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Uji Beban Dinamis, Beban Nonlinier, dan Termal Heatsink</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kestabilan kontrol dan keandalan suhu kerja pada kondisi batas terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur *overshoot/undershoot* transien tegangan dan suhu kasus/heatsink ($T_c, T_h$) setelah kesetimbangan termal.</p>
  <h4>Poin bahasan</h4><p>Uji lompatan beban 0%→100%→0% (waktu pulih $< 20\text{ ms}$, dip tegangan $< 10\%$); uji beban penyearah CF=3; pemindaian kamera termal inframerah (*thermal imaging*) pada beban penuh selama 60 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi suhu junction: $T_j = T_c + P_{\mathrm{sw+cond}} \cdot R_{\theta jc}$. Pastikan $T_j \le T_{j,\mathrm{max}} - 25^\circ\text{C}$ (derating aman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rekam transien dengan osiloskop saat kontaktor beban menutup, (2) jalankan beban penuh hingga laju perubahan suhu heatsink $< 1^\circ\text{C}$ per 10 menit, (3) ukur hotspot induktor, kapasitor DC-link, dan sakelar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IGBT memiliki $R_{\theta jc} = 0{,}45^\circ\text{C/W}$ dan $T_{j,\mathrm{max}} = 150^\circ\text{C}$. Pada beban penuh, rugi per IGBT $28\text{ W}$ dan suhu casing terukur $T_c = 85^\circ\text{C}$. Maka $T_j = 85 + 28(0{,}45) = 97{,}6^\circ\text{C}$ (margin aman $52{,}4^\circ\text{C}$!). Latihan: Jika kipas mati dan $T_c$ naik ke $125^\circ\text{C}$, hitung $T_j$ (jawaban: $137{,}6^\circ\text{C}$, wajib trip proteksi termal).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi pengukuran; perhitungan detail heatsink mengacu pada Buku 19.</p>
  <h4>Keterkaitan</h4><p>Validasi desain UPS dan solar inverter Bab 16–17. Sumber rujukan: IEC 61000-4-7; IEEE Std 519-2022. (merujuk IEC 61000-4-7 (2002); IEEE Std 519-2022 (2022)).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan uji termal setelah 5 menit padahal kapasitor dan inti induktor baru mencapai suhu jenuh setelah 45–60 menit.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Efisiensi Akurat dan Verifikasi THD</h3></summary>
  <p><strong>Catatan:</strong> Menghindari galat perhitungan efisiensi palsu (>100%) akibat kesalahan pengukuran daya AC PWM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi dari wattmeter ber-bandwidth lebar dan memverifikasi pembacaan THD menggunakan power analyzer.</p>
  <h4>Poin bahasan</h4><p>Pentingnya mencuplik daya aktif sejati $P = \frac{1}{T}\int v(t)i(t)dt$ (bukan mengalikan $V_{\mathrm{rms}} I_{\mathrm{rms}}$!); penggunaan shunt non-induktif atau sensor Hall bandwidth $>100\text{ kHz}$; kabel pengukuran pendek untuk mencegah interferensi EMI.</p>
  <h4>Definisi &amp; notasi</h4><p>Ralat pengukuran akibat kesalahan fasa probe ($\Delta\phi$): $\frac{\Delta P}{P} \approx -\tan\phi \cdot \Delta\phi$. Pada faktor daya rendah ($\mathrm{PF} = 0{,}2$), error fasa $1^\circ$ menyebabkan galat daya ~8,5%!</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) lakukan <em>deskew</em> probe tegangan dan arus sebelum mengukur, (2) ukur $P_{\mathrm{in}}$ (DC) dan $P_{\mathrm{out}}$ (AC sesudah filter), (3) hitung $\eta = P_{\mathrm{out}} / P_{\mathrm{in}}$ di minimal 6 titik beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 3 kW terukur $V_{\mathrm{dc}} = 400{,}2\text{ V}, I_{\mathrm{dc}} = 7{,}76\text{ A}$ ($P_{\mathrm{in}} = 3105{,}6\text{ W}$) dan $P_{\mathrm{out}} = 3003{,}1\text{ W}$. Efisiensi: $\eta = 3003{,}1 / 3105{,}6 = 96{,}70\%$. Ketidakpastian daya 0,5% dapat menggeser efisiensi sekitar $\pm 0{,}48\%$. Latihan: Jika efisiensi terukur tiba-tiba 100,4%, apa penyebab paling umum? (jawaban: kesalahan kalibrasi/skew probe atau bandwidth wattmeter terlalu rendah).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengujian efisiensi bangku laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori FFT dari Subbab 6D. Sumber rujukan: IEC 61000-4-7; IEEE Std 519-2022. (merujuk IEC 61000-4-7 (2002); IEEE Std 519-2022 (2022)).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan multimeter True-RMS murah untuk mengukur tegangan PWM mentah sebelum filter LC (melampaui batas bandwidth multimeter).</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting Gejala Umum Prototipe Inverter</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan diagnostik cepat dari gejala osiloskop ke akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab distorsi crossover, osilasi resonansi, panas berlebih, dan trip DESAT palsu.</p>
  <h4>Poin bahasan</h4><p>Gejala 1: takik di sekitar titik nol (dead-time terlalu lebar / belum dikompensasi); Gejala 2: dering frekuensi 1–3 kHz (resonansi filter LC/LCL kurang redaman); Gejala 3: trip arus lebih tanpa beban (shoot-through atau bootstrap kosong); Gejala 4: dengung trafo (offset DC).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran diagnostik: periksa frekuensi osilasi ($f_{\mathrm{osc}}$) lalu bandingkan dengan $f_r = \frac{1}{2\pi\sqrt{L_f C_f}}$ atau $f_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) dokumentasikan bentuk gelombang tegangan gate, tegangan node switching, dan arus induktor, (2) bandingkan dengan pola referensi, (3) perbaiki satu variabel pada satu waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keluaran 50 Hz tampak memiliki riak sinus kecil $2{,}5\text{ kHz}$ yang membesar saat beban dilepas. Perhitungan $f_r$ filter LCL memberi $2{,}49\text{ kHz}$ — akar masalah dipastikan adalah kurangnya redaman pasif/aktif (Bab 8C–8D). Latihan: Jika keluaran 50 Hz terpotong datar hanya saat bus DC turun di bawah 320 V, apa penyebabnya? (jawaban: indeks modulasi $m_a$ menyentuh batas saturasi overmodulasi).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemecahan masalah berbasis pengujian perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan membuka dua bab sintesis/studi kasus mendalam (Bab 19 dan 20). Sumber rujukan: IEC 61000-4-7; IEEE Std 519-2022. (merujuk IEC 61000-4-7 (2002); IEEE Std 519-2022 (2022)).</p>
  <h4>Kesalahan umum</h4><p>Mengubah beberapa parameter firmware dan perangkat keras secara bersamaan saat troubleshooting sehingga akar masalah tidak pernah terisolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Rekayasa: Inverter Tiga Fasa 10 kW SVPWM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rancangan terintegrasi inverter tiga fasa dua level 10 kW (400 Vrms, 50 Hz) berbasis SVPWM, filter LCL, dan pengendali arus d-q.</p>
  <details>
  <summary><h3>A. Spesifikasi Sistem dan Perhitungan Bus DC Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan seluruh target elektrikal inverter 10 kW tiga fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus fasa nominal, puncak, dan batas bus DC dengan margin regulasi dinamis.</p>
  <h4>Poin bahasan</h4><p>Daya 10 kW ($\mathrm{PF} = 1$), $V_{LL,\mathrm{rms}} = 400\text{ V}$, $f_1 = 50\text{ Hz}$, $f_{\mathrm{sw}} = 16\text{ kHz}$, target $\mathrm{THD}_I < 3\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus fasa RMS: $I_{o,\mathrm{rms}} = \frac{P_o}{\sqrt{3} V_{LL,\mathrm{rms}} \cdot \mathrm{PF}}$. Bus DC minimum SVPWM ($m=1$): $V_{\mathrm{dc,min}} = \sqrt{2} V_{LL,\mathrm{rms}} = 565{,}7\text{ V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ambil margin regulasi ~18%–24% terhadap jatuh tegangan jala/filter sehingga dipilih $V_{\mathrm{dc}} = 700\text{ V}$ (atau 720 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $I_{o,\mathrm{rms}} = \frac{10000}{1{,}732 \cdot 400} = 14{,}43\text{ A}_{\mathrm{rms}}$, $I_{o,\mathrm{pk}} = 20{,}41\text{ A}$. Pada $V_{\mathrm{dc}} = 700\text{ V}$, indeks modulasi SVPWM kerja nominal adalah $m = \frac{565{,}7}{700} = 0{,}808$. Latihan: Hitung $m$ bila tegangan jala naik $+10\%$ menjadi 440 Vrms (jawaban: $0{,}889$, tetap linear).</p>
  <h4>Batas Cakupan</h4><p>Desain sistem dua level tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 dan Bab 9 pada satu proyek penuh. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Memilih bus DC 580 V yang langsung masuk ke daerah saturasi saat tegangan jala naik 5%.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Semikonduktor Daya dan Perkiraan Rugi Konduksi/Switching</h3></summary>
  <p><strong>Catatan:</strong> Memilih modul atau diskret IGBT/MOSFET SiC 1200 V dan menyusun anggaran rugi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total rugi enam sakelar untuk memverifikasi target efisiensi $> 97{,}5\%$.</p>
  <h4>Poin bahasan</h4><p>Margin tegangan $V_{\mathrm{dc}} = 700\text{ V} \to$ pilih rating 1200 V (margin 41,7%); perbandingan rugi IGBT 1200 V vs SiC MOSFET 1200 V pada 16 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi konduksi total MOSFET SiC 3 fasa: $P_{\mathrm{cond,tot}} = 3 \cdot I_{o,\mathrm{rms}}^2 \cdot R_{DS(\mathrm{on}),100^\circ\text{C}}$. Rugi switching total: $P_{\mathrm{sw,tot}} = 6 (E_{\mathrm{on}}+E_{\mathrm{off}}) f_{\mathrm{sw}} \cdot \frac{2}{\pi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: kalikan energi switching pada arus puncak dengan faktor rata-rata setengah gelombang sinus $2/\pi \approx 0{,}637$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Enam MOSFET SiC 1200 V ($R_{DS(\mathrm{on}),100^\circ\text{C}} = 60\text{ m}\Omega$, $E_{\mathrm{tot}} = 0{,}45\text{ mJ}$ @ 700 V/20 A). $P_{\mathrm{cond,tot}} = 3 \cdot 14{,}43^2 \cdot 0{,}06 = 37{,}5\text{ W}$. $P_{\mathrm{sw,tot}} = 6 \cdot 0{,}45\times 10^{-3} \cdot 16000 \cdot 0{,}637 = 27{,}5\text{ W}$. Total rugi sakelar: $65{,}0\text{ W}$ (0,65% dari 10 kW!). Latihan: Hitung rugi total jika $f_{\mathrm{sw}}$ dinaikkan ke 32 kHz (jawaban: $37{,}5 + 55{,}0 = 92{,}5\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis termal terperinci merujuk Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mendukung penentuan ukuran filter LCL pada Subbab 19C. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $R_{DS(\mathrm{on})}$ pada $25^\circ\text{C}$ alih-alih $100^\circ\text{C}$ untuk memperkirakan panas beban penuh.</p>
  </details>
  <details>
  <summary><h3>C. Finalisasi Filter LCL dan Pengujian Redaman Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Mengunci nilai komponen $L_1, C_f, L_2$, dan $R_d$ sesuai prosedur Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi frekuensi resonansi $f_{\mathrm{res}}$, daya reaktif $Q_c$, dan drop tegangan fundamental.</p>
  <h4>Poin bahasan</h4><p>Nilai terpilih dari perhitungan Bab 8B: $L_1 = 1{,}8\text{ mH}, L_2 = 0{,}9\text{ mH}, C_f = 6{,}8\,\mu\text{F}, R_d = 3{,}3\,\Omega$; verifikasi arus saturasi $L_1$ dan rating tegangan AC $C_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi total $L_1+L_2 = 2{,}7\text{ mH} \implies X_{L,\mathrm{tot}} = 0{,}848\,\Omega$ (5,3% dari $Z_b = 16\,\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa (1) drop tegangan fundamental $14{,}43 \cdot 0{,}848 = 12{,}2\text{ V}$ (5,3% dari 230 V), (2) arus saturasi $L_1 > 1{,}25 (20{,}4 + 2{,}0) = 28\text{ A}$, (3) $f_{\mathrm{res}} = 2{,}49\text{ kHz}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rugi tembaga $L_1$ ($R_{\mathrm{dc}}=35\text{ m}\Omega$) dan $L_2$ ($R_{\mathrm{dc}}=20\text{ m}\Omega$) untuk 3 fasa: $P_{\mathrm{cu}} = 3 \cdot 14{,}43^2 \cdot 0{,}055 = 34{,}4\text{ W}$. Ditambah rugi inti (~25 W) dan rugi redaman (~6 W), total rugi filter $\approx 65{,}4\text{ W}$. Latihan: Gabungkan dengan rugi sakelar 65 W (19B) untuk estimasi efisiensi listrik murni (jawaban: $10000 / 10130{,}4 = 98{,}71\%$).</p>
  <h4>Batas Cakupan</h4><p>Tanpa rugi catu daya kontrol dan kipas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8 dengan Subbab 19B. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Melupakan rugi tembaga induktor saat mengklaim efisiensi inverter di atas 99%.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan Kapasitor DC-Link dan Sirkuit Pre-Charge 700 V</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan kapasitansi, penyeimbang seri, dan pre-charge bus 700 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi kapasitor film/elektrolitik agar arus riak dan tegangan kerja terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Pakai dua bank elektrolitik seri $680\,\mu\text{F}/450\text{ V}$ atau bank kapasitor film $40\text{–}60\,\mu\text{F}/900\text{ V}$ (karena 3 fasa tidak punya riak 100 Hz!); resistor pre-charge 68 $\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi arus riak kapasitor 3 fasa ($I_{o,\mathrm{rms}} = 14{,}43\text{ A}, M=0{,}81, \mathrm{PF}=1$): $I_{C,\mathrm{rms}} \approx 0{,}55 \cdot 14{,}43 \approx 7{,}9\text{ A}_{\mathrm{rms}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: jika menggunakan dua kapasitor elektrolitik seri dengan resistor bleeding $47\text{ k}\Omega$, tambahkan 2–4 kapasitor film $2{,}2\,\mu\text{F}/1000\text{ V}$ dekat modul daya untuk menyerap arus riak PWM frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi pengisian bus film $50\,\mu\text{F}$ pada 700 V hanya $E = 0{,}5 \cdot 50\times 10^{-6} \cdot 700^2 = 12{,}25\text{ J}$ (bandingkan dengan elektrolitik $340\,\mu\text{F}$ seri: $83{,}3\text{ J}$). Latihan: Hitung arus puncak pre-charge pada $V_{\mathrm{dc}}=700\text{ V}$ dengan $R_{\mathrm{pre}}=68\,\Omega$ (jawaban: $10{,}3\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Mengacu langsung pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mendukung perakitan dan keselamatan Subbab 19E–19F. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor DC-link tunggal 500 V pada bus 700 V.</p>
  </details>
  <details>
  <summary><h3>E. Penyetelan Parameter Kontrol Arus d-q dan SVPWM Digital</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penguatan PI loop arus ($K_p, K_i$) untuk MCU 16 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konstanta $K_p$ dan $K_i$ berdasarkan model plant $L = L_1 + L_2 = 2{,}7\text{ mH}$ dan bandwidth target 1,2 kHz.</p>
  <h4>Poin bahasan</h4><p>Pendekatan frekuensi rendah LCL sebagai induktor total $L = 2{,}7\text{ mH}$; perhitungan $K_p = 2\pi f_{bw} L$ dan $K_i = 2\pi f_{bw} R$ (metode pole-zero cancellation); eksekusi rutin SVPWM setiap $62{,}5\,\mu\text{s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus tuning PI arus: $K_p = \omega_{bw} L$; $K_i = \omega_{bw} R_{\mathrm{eq}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\omega_{bw} = 2\pi \cdot 1200 = 7540\text{ rad/s}$, (2) hitung $K_p$ dan $K_i$, (3) terapkan anti-windup batas keluaran $V_{\mathrm{dc}}/\sqrt{3} = 404\text{ V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $L = 2{,}7\text{ mH}$ dan $R_{\mathrm{eq}} = 0{,}15\,\Omega$: $K_p = 7540 \cdot 2{,}7\times 10^{-3} = 20{,}36\,\text{V/A}$, $K_i = 7540 \cdot 0{,}15 = 1131\,\text{V/(A}\cdot\text{s)}$. Tunda fasa digital pada $1{,}2\text{ kHz}$ ($f_s=16\text{ kHz}$): $\Delta\phi = -540^\circ(1200/16000) = -40{,}5^\circ$ (masih menyisakan phase margin $\approx 49{,}5^\circ$). Latihan: Hitung $K_p$ jika target bandwidth diturunkan menjadi $800\text{ Hz}$ (jawaban: $13{,}57\,\text{V/A}$).</p>
  <h4>Batas Cakupan</h4><p>Diskretisasi penuh Tustin mengikuti Subbab 11E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dan Bab 11 pada satu studi kasus utuh. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Menyetel bandwidth di atas $f_{\mathrm{res}}/2$ ($1{,}25\text{ kHz}$) tanpa redaman aktif sehingga memicu resonansi LCL.</p>
  </details>
  <details>
  <summary><h3>F. Rencana Uji Penerimaan Pabrik (FAT) Inverter 10 kW</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pengukuran terukur sebelum produk dinyatakan lolos uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang lulus/gagal untuk efisiensi, THD arus, respon transien, proteksi DESAT, dan kenaikan suhu.</p>
  <h4>Poin bahasan</h4><p>Checklist 6 pengujian utama sesuai IEEE 519-2022 dan standar keselamatan perangkat keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: $\eta_{100\%} \ge 97{,}5\%$, $\mathrm{THD}_I \le 3{,}0\%$ beban penuh, $V_{\mathrm{pk}}$ sakelar $\le 960\text{ V}$, $\Delta T_{\mathrm{heatsink}} \le 45^\circ\text{C}$, pengosongan bus $< 60\text{ V}$ dalam $\le 60\text{ s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: catat nilai ukur aktual, nomor seri instrumen kalibrasi, serta tangkapan layar osiloskop untuk setiap item uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\mathrm{THD}_I$ terbaca $3{,}4\%$ pada beban penuh, periksa kembali kompensasi dead-time (Subbab 10B) dan keseimbangan sinyal PWM ketiga fasa. Latihan: Mengapa batas $V_{\mathrm{pk}}$ sakelar ditetapkan $\le 960\text{ V}$ untuk MOSFET 1200 V? (jawaban: margin keamanan 80% dari rating maksimum 1200 V).</p>
  <h4>Batas Cakupan</h4><p>Khusus pengujian internal pabrik; bukan uji sertifikasi lembaga eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 dan mengantar ke evaluasi akhir/tren masa depan di Bab 20. Sumber rujukan: IEEE Std 519-2022; TI SPRA524 (1999).</p>
  <h4>Kesalahan umum</h4><p>Meloloskan unit yang baru diuji pada beban 20% tanpa verifikasi suhu penuh 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Perkembangan Teknologi Inverter: GaN/SiC, Grid-Forming, dan Sintesis Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum arah evolusi inverter modern dengan semikonduktor pita lebar (WBG), konsep kendali grid-forming, serta peta keterkaitan seluruh buku.</p>
  <details>
  <summary><h3>A. Pengaruh Semikonduktor SiC dan GaN terhadap Desain PWM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lompatan frekuensi switching ke 60–200 kHz dan penyusutan filter magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off ukuran filter LC, rugi switching, dan tantangan EMI $dv/dt$ antara Si IGBT, SiC, dan GaN.</p>
  <h4>Poin bahasan</h4><p>GaN sangat optimal untuk bus 400 V (1 fasa hingga 3–10 kW); SiC dominan pada bus 700–1500 V (3 fasa 10–500 kW); laju $dv/dt$ tinggi ($50$–$100\text{ V/ns}$) menuntut layout 4-lapis rendah parasitik dan filter EMI common-mode.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika frekuensi PWM naik $4\times$ (dari 20 kHz ke 80 kHz), nilai $L_f$ dan $C_f$ dapat turun hingga $4\times$ untuk frekuensi resonansi relatif dan riak yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi ke WBG: (1) perpendek dead-time ($<100\text{ ns}$), (2) minimalkan induktansi loop gate dan power, (3) verifikasi $dv/dt$ tidak memicu false turn-on akibat kapasitansi Miller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inverter 1 fasa 3 kW memakai GaN pada $f_c = 100\text{ kHz}$ ($f_{\mathrm{eff}} = 200\text{ kHz}$ unipolar). Induktor $L_f$ yang semula $0{,}56\text{ mH}$ (pada 20 kHz) menyusut menjadi $0{,}11\text{ mH}$ — hemat bobot dan ruang PCB secara dramatis! Latihan: Mengapa GaN 650 V cocok untuk inverter 1 fasa 400 V tetapi jarang untuk 3 fasa 800 V tanpa topologi 3-level? (jawaban: margin tegangan 650 V tidak cukup untuk bus DC 800 V dua level).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dampak sistem inverter; fisika material WBG tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemajuan komponen (Buku 19) dengan masa depan inverter. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengganti IGBT dengan GaN di PCB lama berjalur panjang sehingga memicu osilasi gate dan lonjakan tegangan destruktif.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Dasar Inverter Grid-Forming (GFM) vs Grid-Following (GFL)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan inverter sumber arus terhubung PLL (GFL) dari inverter sumber tegangan mandiri (GFM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip dasar Virtual Synchronous Machine (VSM) dan dukungan inersia sintetis pada jaringan modern.</p>
  <h4>Poin bahasan</h4><p>GFL memerlukan tegangan jala stabil untuk sinkronisasi PLL; GFM mengatur sendiri tegangan dan frekuensi menggunakan hukum droop atau emulasi inersia $J\frac{d\omega}{dt}$, memungkinkan operasi *black-start* dan jala lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ayunan VSM sederhana: $J \omega_0 \frac{d\omega}{dt} = P_{\mathrm{ref}} - P_{\mathrm{out}} - D_p (\omega - \omega_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: memahami bahwa peralihan dari GFL ke GFM mengubah loop arus dalam tetap sama, tetapi loop luar beralih dari injeksi arus ($i_d, i_q$) menjadi pembangkitan tegangan dan sudut referensi secara otonom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat beban sistem naik mendadak sehingga frekuensi turun $0{,}2\text{ Hz}$, inverter GFL biasa tetap menginjeksi arus konstan, sedangkan inverter GFM seketika menambah daya aktif sesuai konstanta inersia virtual $J$ dan redaman $D_p$. Latihan: Apa syarat mutlak agar inverter GFM mampu melakukan operasi <em>black-start</em>? (jawaban: membutuhkan sumber energi primer/baterai yang mampu menopang lonjakan beban awal).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar arsitektur kontrol; analisis kestabilan jaringan besar dibahas di Buku 10 Integrasi PLTS dan Grid Code.</p>
  <h4>Keterkaitan</h4><p>Perluasan konseptual dari kendali droop Subbab 15D. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengira inverter surya grid-tie biasa dapat tetap menyala saat listrik utilitas padam.</p>
  </details>
  <details>
  <summary><h3>C. Mitigasi Interferensi Elektromagnetik (EMI) Konduksi pada Inverter</h3></summary>
  <p><strong>Catatan:</strong> Menangani kebisingan diferensial (DM) dan common-mode (CM) pada frekuensi 150 kHz–30 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sumber arus DM versus arus CM dan penempatan komponen filter EMI (kapasitor X, kapasitor Y, dan common-mode choke).</p>
  <h4>Poin bahasan</h4><p>Kapasitor X (melintasi fasa-netral) meredam DM; kapasitor Y (ke bumi PE) dan CM choke meredam CM; batas arus bocor kapasitor Y terhadap keselamatan sengatan listrik (IEC 60950/62368).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor bumi akibat kapasitor Y: $I_{Y} = 2\pi f_1 C_Y V_{\mathrm{ph}}$. Batas arus sentuh tipikal $< 3{,}5\text{ mA}$ untuk peralatan colokan industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan grounding pelindung utuh, (2) pasang CM choke berinti nanokristalin/ferit permeabilitas tinggi, (3) jaga agar kapasitor Y tidak melampaui batas arus bocor keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kapasitor Y sebesar $C_Y = 4{,}7\text{ nF}$ dipasang dari fasa dan netral ke ground ($230\text{ V}, 50\text{ Hz}$). Arus bocor per jalur fasa ke bumi: $I_Y = 2\pi \cdot 50 \cdot 4{,}7\times 10^{-9} \cdot 230 = 0{,}34\text{ mA}$ (aman di bawah 3,5 mA!). Latihan: Berapa batas $C_Y$ maksimum bila arus bocor dari satu fasa dibatasi $\le 1{,}0\text{ mA}$? (jawaban: $13{,}8\text{ nF}$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar EMI inverter; perancangan kepatuhan CISPR/FCC lengkap berada pada rumpun EMC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan layout PCB dari Subbab 10E. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor Y berukuran besar ($100\text{ nF}$) yang membuat RCCB/ELCB 30 mA mudah trip.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan, Pemeliharaan Prediktif, dan Estimasi MTBF</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komponen titik kegagalan utama pada inverter lapangan dan strategi pemantauan kesehatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peringkat risiko kegagalan relatif antara kapasitor elektrolitik, modul daya, kipas pendingin, dan PCB kontrol.</p>
  <h4>Poin bahasan</h4><p>Survei industri menunjukkan kapasitor elektrolitik dan kipas pendingin menyumbang $>50\%$ kegagalan inverter; pemantauan kenaikan ESR dan jumlah siklus termal (*thermal cycling*) untuk memperkirakan sisa umur IGBT.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan seri keandalan komponen: $\lambda_{\mathrm{tot}} = \sum \lambda_i$, dan $\mathrm{MTBF} = 1 / \lambda_{\mathrm{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat suhu internal dan kecepatan kipas secara berkala, (2) deteksi anomali riak tegangan bus DC sebagai indikator penuaan kapasitor, (3) jadwalkan penggantian kipas/filter udara preventif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah inverter memiliki laju kegagalan $\lambda_{\mathrm{cap}} = 5\times 10^{-6}/\text{jam}$, $\lambda_{\mathrm{fan}} = 6\times 10^{-6}/\text{jam}$, dan $\lambda_{\mathrm{semi}} = 3\times 10^{-6}/\text{jam}$ (total $14\times 10^{-6}/\text{jam}$), maka $\mathrm{MTBF} \approx 71.428\text{ jam}$ (~8,15 tahun). Latihan: Jika kipas dihilangkan dengan desain konveksi pasif, berapa MTBF baru? (jawaban: $125.000\text{ jam}$, ~14,3 tahun!).</p>
  <h4>Batas Cakupan</h4><p>Konsep rekayasa keandalan praktis.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan estimasi umur kapasitor Subbab 14B. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perawatan debu pada sirip heatsink yang menaikkan suhu operasi $20^\circ\text{C}$ dan memangkas umur kapasitor hingga 75%.</p>
  </details>
  <details>
  <summary><h3>E. Peta Keterkaitan Materi dalam Rumpun Elektronika Daya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah keilmuan antara Buku 17 hingga Buku 24 tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan prasyarat ke belakang dan kelanjutan materi ke depan untuk pembaca.</p>
  <h4>Poin bahasan</h4><p>Buku 19 (MOSFET/IGBT &amp; gate drive dasar) dan Buku 20 (Konverter DC-DC) sebagai prasyarat; Buku 21 (Inverter PWM &amp; Sinus) sebagai inti konversi DC-AC; Buku 22 (PFC), Buku 23 (EV/OBC), dan Buku 10 (Grid Code) sebagai kelanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan linier lintas buku berbasis tabel batas cakupan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur navigasi pembaca: gunakan Buku 21 untuk merancang inverter lengkap hingga tahap uji laboratorium, lalu rujuk Buku 22 saat merancang penyearah input PFC UPS dan Buku 10 untuk regulasi sambung jala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembaca yang membangun UPS online double-conversion akan menggunakan Buku 22 untuk tahap rectifier PFC input, Buku 20 untuk charger DC-DC baterai, Buku 19 untuk gate driver, dan Buku 21 untuk inverter keluaran sinus murni. Latihan: Buku mana yang membahas spesifikasi konektor CCS/CHAdeMO pada pengisian EV? (jawaban: Buku 23 Elektronika Daya untuk EV dan Charger).</p>
  <h4>Batas Cakupan</h4><p>Sintesis peta kurikulum rumpun Elektronika Daya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh daftar pustaka pada Subbab 20F. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengulang pembahasan konverter boost PFC atau motor listrik EV di dalam naskah Buku 21.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Pustaka Primer, Standar Resmi, dan Dokumen Rujukan Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh literatur baku, standar IEEE/IEC, dan catatan aplikasi pabrikan yang dirujuk di sepanjang 20 bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap klaim rumus, batas harmonisa, dan prosedur kontrol dapat ditelusuri ke sumber primer tepercaya.</p>
  <h4>Poin bahasan</h4><p>Buku teks otoritatif (Erickson &amp; Maksimović 2020, Rashid 2014, Holmes &amp; Lipo 2003, Mohan et al. 2003, Teodorescu et al. 2011), standar IEEE/IEC (IEEE 519-2022, IEC 62040-3, IEC 61000-4-7, IEC 62109), dan catatan aplikasi TI/Plexim.</p>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi konsisten: Penulis/Lembaga (Tahun). <em>Judul</em>. Penerbit/Nomor Dokumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Erickson, R. W., &amp; Maksimović, D. (2020). <em>Fundamentals of Power Electronics</em> (3rd ed.). Springer.<br>2. Rashid, M. H. (2014). <em>Power Electronics: Devices, Circuits, and Applications</em> (4th ed.). Pearson.<br>3. Mohan, N., Undeland, T. M., &amp; Robbins, W. P. (2003). <em>Power Electronics: Converters, Applications, and Design</em> (3rd ed.). Wiley.<br>4. Holmes, D. G., &amp; Lipo, T. A. (2003). <em>Pulse Width Modulation for Power Converters: Principles and Practice</em>. IEEE Press / Wiley.<br>5. Teodorescu, R., Liserre, M., &amp; Rodríguez, P. (2011). <em>Grid Converters for Photovoltaic and Wind Power Systems</em>. Wiley-IEEE Press.</p>
  <h4>Contoh &amp; latihan</h4><p>6. IEEE Std 519-2022. <em>IEEE Standard for Harmonic Control in Electric Power Systems</em>. IEEE Standards Association.<br>7. IEC 62040-3. <em>Uninterruptible Power Systems (UPS) — Part 3: Method of Specifying the Performance and Test Requirements</em>.<br>8. IEC 61000-4-7. <em>Testing and Measurement Techniques — General Guide on Harmonics and Interharmonics Measurements</em>.<br>9. Texas Instruments (1999). <em>Space-Vector PWM With TMS320C24x/F24x</em> (Application Report SPRA524).<br>10. Texas Instruments (2012). <em>Center-Aligned SVPWM Realization for 3-Phase 3-Level Inverter</em> (Application Report SPRABS6).</p>
  <h4>Batas Cakupan</h4><p>Daftar rujukan fokus pada sumber primer rekayasa elektronika daya dan standar internasional terkait inverter.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 21: Inverter: PWM dan Gelombang Sinus. Sumber rujukan: Erickson &amp; Maksimović (2020); Teodorescu et al. (2011).</p>
  <h4>Kesalahan umum</h4><p>Mengutip situs blog umum tanpa memverifikasi ke standar IEEE/IEC atau buku teks primer.</p>
  </details>
</details>

