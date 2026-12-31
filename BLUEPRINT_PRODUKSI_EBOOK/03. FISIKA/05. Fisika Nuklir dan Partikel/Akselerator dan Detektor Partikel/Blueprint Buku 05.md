<h1>Blueprint Buku 05: Detektor Radiasi: Geiger-Muller, Scintillator, dan Semikonduktor</h1>
<p><strong>Catatan:</strong> Cetak biru produksi buku teks tingkat sarjana lanjut dan pascasarjana awal mengenai fisika dan instrumentasi detektor radiasi pengion non-pencitraan: detektor gas Geiger-Muller (alpha, beta, gamma), sintilator anorganik NaI(Tl) dan CsI(Tl), detektor semikonduktor HPGe dan Si(Li), serta analisis spektrum gamma beresolusi tinggi. Tidak membahas aplikasi pencitraan medis (bidang 05 KEDOKTERAN DAN ILMU KESEHATAN).</p>
<h2>Daftar Bab Buku 05</h2>
<ol>
  <li>Bab 1: Interaksi Radiasi Pengion dengan Materi Detektor (6 subbab)</li>
  <li>Bab 2: Statistika Pencacahan dan Ketidakpastian Pengukuran (5 subbab)</li>
  <li>Bab 3: Prinsip Detektor Gas dan Wilayah Operasi Tegangan (5 subbab)</li>
  <li>Bab 4: Detektor Geiger-Muller (GM) untuk Alpha, Beta, dan Gamma (5 subbab)</li>
  <li>Bab 5: Fisika Sintilasi pada Kristal Anorganik (5 subbab)</li>
  <li>Bab 6: Sintilator CsI(Tl): Karakteristik dan Penggunaan (5 subbab)</li>
  <li>Bab 7: Sintilator NaI(Tl): Desain Detektor dan Respons (5 subbab)</li>
  <li>Bab 8: Sensor Cahaya: PMT dan Fotodioda Silikon (5 subbab)</li>
  <li>Bab 9: Elektronika Pembentukan Pulsa dan Penguatan (5 subbab)</li>
  <li>Bab 10: Analog-to-Digital Converter (ADC) dan MCA (5 subbab)</li>
  <li>Bab 11: Detektor Semikonduktor dan HPGe (5 subbab)</li>
  <li>Bab 12: Detektor Silikon: Si(Li), Surface Barrier, dan PIN (5 subbab)</li>
  <li>Bab 13: Perbandingan Detektor: GM, Sintilator, dan Semikonduktor (5 subbab)</li>
  <li>Bab 14: Analisis Spektrum Gamma: Fitur, Kalibrasi, dan Identifikasi (5 subbab)</li>
  <li>Bab 15: Pengukuran Kuantitatif Aktivitas dan Efisiensi (5 subbab)</li>
  <li>Bab 16: Kalibrasi, Kontrol Kualitas, dan Diagnostik (5 subbab)</li>
  <li>Bab 17: Studi Kasus Perancangan Sistem Deteksi (5 subbab)</li>
  <li>Bab 18: Sintesis, Batasan Disiplin, dan Perkembangan Detektor (5 subbab)</li>
</ol>
<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Knoll, G. F. (2010). <em>Radiation Detection and Measurement</em> (4th ed.). John Wiley &amp; Sons. ISBN 978-0-470-13148-0.</li>
  <li><strong>[S2]</strong> Grupen, C., &amp; Shwartz, B. (2023). <em>Particle Detectors</em> (2nd ed.). Cambridge University Press. ISBN 978-1-009-40153-1.</li>
</ul>
<details>
<summary><h2>Bab 1: Interaksi Radiasi Pengion dengan Materi Detektor</h2></summary>
<p><strong>Catatan:</strong> Fondasi mekanisme transfer energi alpha, beta, dan gamma sebelum sinyal listrik terbentuk.</p>
  <details>
  <summary><h3>A. Penghentian Partikel Bermuatan Berat dan Kurva Bragg</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya henti Bethe-Bloch untuk partikel alpha dalam medium gas dan padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Daya henti $dE/dx$ partikel alpha bergantung pada $z^2/\beta^2$ dan rapat elektron medium; puncak Bragg muncul menjelang akhir jangkauan $R$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung daya henti Bethe-Bloch untuk partikel alpha dalam medium gas dan padat. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$-dE/dx$: daya henti (MeV/cm); $z$: muatan proyektil; $I$: potensial eksitasi rata-rata (eV); $R$: jangkauan partikel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Formula Bethe-Bloch: $-\frac{dE}{dx}=\frac{4\pi e^4 z^2}{m_e v^2}NZ\left[\ln\frac{2m_e v^2}{I}-\ln(1-\beta^2)-\beta^2\right]$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel alpha 5,5 MeV ($^{241}$Am) dalam udara STP memiliki jangkauan $R\approx 4,1$ cm dan $dE/dx$ rata-rata $\approx 1,34$ MeV/cm. Latihan: perkirakan energi yang hilang bila jendela mika ekuivalen 0,8 cm udara; jawaban: $\Delta E\approx 1,07$ MeV (sisa $\approx 4,43$ MeV).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dosimetri jaringan biologis atau pencitraan medis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi seluruh desain jendela detektor GM (Bab 3) dan detektor silikon (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan energi di jendela masuk saat menganalisis puncak alpha.</p>
  </details>
  <details>
  <summary><h3>B. Interaksi Elektron dan Partikel Beta dalam Detektor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rugi energi kolisional dan radiatif (bremsstrahlung) untuk elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk elektron, rugi kolisional dan bremsstrahlung bersaing; rasio $(dE/dx)_{rad}/(dE/dx)_{col}\approx EZ/800$ dengan $E$ dalam MeV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan rugi energi kolisional dan radiatif (bremsstrahlung) untuk elektron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_c$: energi kritis (MeV); $Z$: nomor atom absorber; $\theta_{rms}$: sudut hamburan Coulomb berganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi $R_{max}$ (g/cm$^2$) empiris Katz-Penfold untuk beta dan bandingkan efisiensi bremsstrahlung pada bahan $Z$ tinggi vs rendah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beta $E=2,0$ MeV pada aluminium ($Z=13$), rasio radiatif/kolisional $\approx 2,0\times 13/800=0,0325$ (3,25%). Latihan: hitung rasio yang sama pada timbal ($Z=82$); jawaban: $\approx 20,5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalorimetri elektromagnetik energi GeV (dibahas di Buku 04).</p>
  <h4>Keterkaitan</h4><p>Mendasari hamburan balik (backscattering) pada spektrum beta (Bab 4 dan Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perisai timbal dekat sumber beta kuat tanpa lapisan plastik dalam sehingga memicu sinar-X bremsstrahlung.</p>
  </details>
  <details>
  <summary><h3>C. Efek Fotolistrik pada Foton Gamma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyerapan penuh energi foton gamma dan peran kulit K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penampang lintang fotolistrik $\tau\propto Z^n/E_\gamma^{3,5}$ dengan $n\approx 4\text{--}5$, menjadi dasar pemilihan material $Z$ tinggi untuk spektroskopi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan penyerapan penuh energi foton gamma dan peran kulit K. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau$: koefisien atenuasi fotolistrik (cm$^{-1}$); $E_B$: energi ikat elektron kulit K (keV); $E_e=E_\gamma-E_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi fotoelektron dan periksa kemungkinan lolosnya sinar-X karakteristik $K_\alpha$ sebagai puncak escape [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Foton 662 keV ($^{137}$Cs) diserap kulit K iodin ($E_B=33,2$ keV) dalam NaI(Tl) menghasilkan fotoelektron $E_e=628,8$ keV. Latihan: bila sinar-X 28,6 keV lolos dari kristal, di mana posisi puncak escape?; jawaban: $662-28,6=633,4$ keV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada energi gamma nuklir 10 keV hingga beberapa MeV.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam interpretasi photopeak NaI(Tl) (Bab 7) dan HPGe (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan puncak escape sinar-X karakteristik dengan noise elektronik.</p>
  </details>
  <details>
  <summary><h3>D. Hamburan Compton dan Tepi Compton</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi foton terhambur dan posisi tepi Compton pada spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Foton gamma menumbuk elektron hampir bebas dan menghasilkan kontinum Compton hingga energi maksimum $E_C$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menurunkan energi foton terhambur dan posisi tepi Compton pada spektrum. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_\gamma'$: energi foton terhambur; $\theta$: sudut hamburan; $m_e c^2=511$ keV; $\alpha=E_\gamma/(m_e c^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E_\gamma'=\frac{E_\gamma}{1+\alpha(1-\cos\theta)}$ dan tepi Compton $E_C=E_\gamma\frac{2\alpha}{1+2\alpha}$ untuk $\theta=180^\circ$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{137}$Cs ($E_\gamma=661,7$ keV), $\alpha=1,295$, sehingga tepi Compton $E_C=661,7\times 2,590/3,590=477,4$ keV dan puncak backscatter $E_b=184,3$ keV. Latihan: hitung $E_C$ untuk foton 1332 keV ($^{60}$Co); jawaban: $\approx 1118$ keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hamburan Compton terbalik astrofisika.</p>
  <h4>Keterkaitan</h4><p>Dasar rasio puncak-ke-Compton (P/C) pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira puncak backscatter dari perisai sebagai garis gamma sumber baru.</p>
  </details>
  <details>
  <summary><h3>E. Produksi Pasangan dan Puncak Escape</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang 1,022 MeV dan pembentukan puncak escape tunggal serta ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Saat $E_\gamma > 2m_e c^2$, produksi pasangan $\kappa\propto Z^2$ membuka puncak single-escape ($E_\gamma-511$ keV) dan double-escape ($E_\gamma-1022$ keV) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan ambang 1,022 MeV dan pembentukan puncak escape tunggal serta ganda. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa$: koefisien produksi pasangan; $SE$: single-escape; $DE$: double-escape.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi energi $E_{SE}=E_\gamma-511$ keV dan $E_{DE}=E_\gamma-1022$ keV pada kristal berukuran kecil maupun besar [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Foton 2614,5 keV ($^{208}$Tl) menghasilkan $SE=2103,5$ keV dan $DE=1592,5$ keV. Latihan: hitung $SE$ dan $DE$ untuk gamma 1779 keV ($^{28}$Al); jawaban: $SE=1268$ keV, $DE=757$ keV.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada detektor spektroskopi gamma nuklir.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fitur energi tinggi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak double-escape sebagai isotop terpisah saat identifikasi otomatis.</p>
  </details>
  <details>
  <summary><h3>F. Koefisien Atenuasi Linier dan Efisiensi Intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi foton yang berinteraksi dalam detektor dengan ketebalan $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Koefisien total $\mu=\tau+\sigma_C+\kappa$ menentukan probabilitas interaksi $P_{int}=1-e^{-\mu x}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung fraksi foton yang berinteraksi dalam detektor dengan ketebalan $x$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu$: koefisien atenuasi linier (cm$^{-1}$); $\mu/\rho$: koefisien atenuasi massa (cm$^2$/g); $\varepsilon_{int}$: efisiensi intrinsik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $\mu=(\mu/\rho)\rho$, lalu evaluasi $1-e^{-\mu x}$ untuk berkas gamma terkolimasi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\mu/\rho=0,077$ cm$^2$/g dan $\rho=3,67$ g/cm$^3$ untuk NaI(Tl) pada 662 keV, maka $\mu=0,283$ cm$^{-1}$; untuk $x=5,08$ cm, $P_{int}=1-e^{-1,436}=76,2\%$. Latihan: hitung $P_{int}$ bila $x=2,54$ cm; jawaban: $\approx 51,2\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan hamburan berganda untuk efisiensi foto-puncak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri detektor ke Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi interaksi total dengan efisiensi photopeak.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Statistika Pencacahan dan Ketidakpastian Pengukuran</h2></summary>
<p><strong>Catatan:</strong> Kerangka statistik Poisson, waktu mati, dan propagasi galat pada laju cacah.</p>
  <details>
  <summary><h3>A. Distribusi Poisson dan Galat Cacah Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan simpangan baku $\sqrt{N}$ untuk cacahan radiasi acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peluruhan radioaktif mengikuti statistik Poisson dengan varians sama dengan rerata, sehingga $\sigma_N=\sqrt{N}$ untuk cacahan cukup besar [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menerapkan simpangan baku $\sqrt{N}$ untuk cacahan radiasi acak. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N$: jumlah cacahan total; $t$: waktu hidup (s); $R=N/t$: laju cacah (cps).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketidakpastian relatif $\sigma_N/N=1/\sqrt{N}$ untuk menentukan durasi ukur guna mencapai presisi target [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Cacahan $N=10.000$ memberi $\sigma_N=100$ (1,0%). Latihan: berapa cacahan minimum untuk ketidakpastian relatif 0,5%?; jawaban: $N=(1/0,005)^2=40.000$ cacahan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada laju cacah rendah hingga menengah tanpa efek waktu mati dominan.</p>
  <h4>Keterkaitan</h4><p>Wajib digunakan di setiap praktikum GM, NaI(Tl), dan HPGe.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan presisi 0,1% dari hanya 100 cacahan.</p>
  </details>
  <details>
  <summary><h3>B. Pengurangan Latar Belakang dan Alokasi Waktu Optimum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju cacah bersih $R_n=R_g-R_b$ beserta simpangan bakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ketidakpastian laju bersih $\sigma_{R_n}=\sqrt{R_g/t_g+R_b/t_b}$; rasio waktu optimum memenuhi $t_g/t_b=\sqrt{R_g/R_b}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung laju cacah bersih $R_n=R_g-R_b$ beserta simpangan bakunya. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_g$: laju bruto; $R_b$: laju latar; $t_g, t_b$: waktu ukur sampel dan latar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan propagasi galat kuadratur dan uji signifikansi sinyal terhadap latar belakang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_g=100$ cps dan $R_b=25$ cps, rasio waktu optimum $t_g/t_b=\sqrt{100/25}=2$. Latihan: dengan total waktu 900 s, berapa $t_g$ dan $t_b$?; jawaban: $t_g=600$ s, $t_b=300$ s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekonvolusi spektrum kompleks (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Mendasari batas deteksi minimum (MDA) pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur latar belakang hanya 10 detik saat sinyal sangat lemah.</p>
  </details>
  <details>
  <summary><h3>C. Batas Keputusan Currie ($L_C$) dan MDA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung aktivitas minimum terdeteksi dengan risiko galat tipe I dan II 5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Formulasi Currie memberi $L_C=2,326\sqrt{B}$ dan $L_D=2,706+4,653\sqrt{B}$ untuk $t_g=t_b$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung aktivitas minimum terdeteksi dengan risiko galat tipe I dan II 5%. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$B$: cacahan latar dalam jendela energi; $L_C$: batas keputusan; $L_D$: batas deteksi; $\varepsilon$: efisiensi; $I_\gamma$: probabilitas emisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $MDA=\frac{L_D}{\varepsilon\cdot I_\gamma\cdot t}$ dalam becquerel (Bq) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $B=100$ cacahan, $L_D=2,706+4,653(10)=49,24$ cacahan. Bila $\varepsilon=0,05$, $I_\gamma=0,85$, $t=1000$ s, maka $MDA=49,24/42,5=1,16$ Bq. Latihan: hitung $L_C$ untuk $B=100$; jawaban: $23,3$ cacahan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan latar mengikuti Poisson murni.</p>
  <h4>Keterkaitan</h4><p>Penting untuk verifikasi sampel lingkungan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan cacahan negatif atau di bawah $L_C$ sebagai nilai deteksi pasti.</p>
  </details>
  <details>
  <summary><h3>D. Model Waktu Mati Non-Paralyzable dan Paralyzable</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kehilangan cacahan pada laju tinggi akibat waktu mati $\tau$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Non-paralyzable: $n=m/(1-m\tau)$; paralyzable: $m=n e^{-n\tau}$ dengan $m$ laju terukur dan $n$ laju sebenarnya [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengoreksi kehilangan cacahan pada laju tinggi akibat waktu mati $\tau$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$n$: laju sebenarnya (cps); $m$: laju terukur (cps); $\tau$: waktu mati (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur dengan metode dua sumber atau kurva live-time untuk mengekstrak $\tau$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GM non-paralyzable $\tau=200\,\mu$s dan $m=1000$ cps, maka $n=1000/(1-0,2)=1250$ cps. Latihan: hitung $n$ bila $m=2500$ cps; jawaban: $2500/0,5=5000$ cps.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada waktu mati detektor dan pengolah pulsa tunggal.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung dengan GM (Bab 3) dan antrian MCA (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai koreksi linier saat produk $m\tau > 0,5$ pada tabung GM.</p>
  </details>
  <details>
  <summary><h3>E. Uji Chi-Kuadrat untuk Stabilitas Detektor</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa deret pencacahan benar-benar acak sesuai Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Statistik $\chi^2=\sum_{i=1}^K (N_i-\bar{N})^2/\bar{N}$ diuji terhadap derajat bebas $\nu=K-1$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memverifikasi bahwa deret pencacahan benar-benar acak sesuai Poisson. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$K$: jumlah pengulangan; $\bar{N}$: rata-rata cacahan; $\chi^2_{red}=\chi^2/\nu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai $\chi^2_{red}$ mendekati 1 menandakan kestabilan; nilai jauh lebih besar menandakan derau tegangan tinggi atau drift gain [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lima pengukuran $[980, 1015, 990, 1030, 985]$ memberi $\bar{N}=1000$ dan $\chi^2=1850/1000=1,85$ ($\nu=4$, $\chi^2_{red}=0,46$). Latihan: apakah ini konsisten dengan Poisson pada taraf 5%?; jawaban: ya (berada dalam rentang normal).</p>
  <h4>Batas Cakupan</h4><p>Tidak mendiagnosis sumber drift perangkat keras spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol QA sebelum kalibrasi (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan detektor rusak hanya karena satu nilai sedikit menyimpang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Prinsip Detektor Gas dan Wilayah Operasi Tegangan</h2></summary>
<p><strong>Catatan:</strong> Peta wilayah ionisasi, proporsional, streamer terbatas, dan Geiger-Muller.</p>
  <details>
  <summary><h3>A. Mobilitas Ion, Rekombinasi, dan Energi Ionisasi Rata-Rata ($W$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah pasangan ion awal dalam gas pengisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pasangan ion primer $n_0=E/W$ dengan $W\approx 26\text{--}35$ eV untuk gas mulia; rekombinasi awal dicegah medan listrik [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung jumlah pasangan ion awal dalam gas pengisi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$W$: energi rata-rata per pasangan ion (eV); $n_0$: jumlah pasangan ion; $\mu_e, \mu_+$: mobilitas elektron dan ion.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $Q_0=e\cdot n_0$ untuk menilai kebutuhan amplifikasi gas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Alpha 5,5 MeV dalam argon ($W=26,4$ eV) membentuk $n_0=2,08\times 10^5$ pasangan ion ($Q_0=33,4$ fC). Latihan: hitung $n_0$ dalam helium ($W=41,3$ eV); jawaban: $1,33\times 10^5$ pasangan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gas pengisi detektor radiasi meja.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan ruang ionisasi vs GM di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $W$ sama dengan potensial ionisasi pertama gas.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Karakteristik Arus-Tegangan Detektor Gas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lima rezim operasi dari rekombinasi hingga pelepasan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peningkatan tegangan membawa detektor dari rekombinasi, ionisasi, proporsional, proporsional terbatas, ke Geiger-Muller [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan lima rezim operasi dari rekombinasi hingga pelepasan kontinu. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$M$: faktor amplifikasi gas; $V_T$: tegangan ambang; $V_G$: tegangan mulai GM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot log($Q$) terhadap tegangan anoda untuk radiasi alpha dan beta secara berdampingan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rezim ionisasi $M=1$, proporsional $M\sim 10^2\text{--}10^5$, sedangkan GM $M\sim 10^8\text{--}10^{10}$ sehingga pulsa alpha dan beta sama tinggi. Latihan: mengapa rezim GM tidak bisa membedakan energi alpha dan beta?; jawaban: karena longsoran Townsend menjenuhkan amplitudo pulsa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas chamber TPC energi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta kerja untuk Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan tabung proporsional pada tegangan plateau GM.</p>
  </details>
  <details>
  <summary><h3>C. Longsoran Townsend dan Koefisien Townsend Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan eksponensial perkalian elektron di sekitar kawat anoda tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Medan silinder $E(r)=\frac{V}{r\ln(b/a)}$ memicu amplifikasi $M=\exp\left(\int \alpha(r)\,dr\right)$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan eksponensial perkalian elektron di sekitar kawat anoda tipis. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$a, b$: jari-jari anoda dan katoda; $\alpha$: koefisien Townsend pertama (cm$^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E(a)$ pada permukaan kawat anoda untuk memverifikasi kondisi ambang longsoran [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $V=1000$ V, $a=0,0025$ cm, $b=1,0$ cm: $\ln(b/a)=5,99$, sehingga $E(a)=66.760$ V/cm. Latihan: berapa $E(r)$ di $r=0,1$ cm?; jawaban: $1669$ V/cm.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada geometri silinder koaksial ideal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan terbentuknya pulsa besar pada GM (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira medan listrik homogen di seluruh volume tabung GM.</p>
  </details>
  <details>
  <summary><h3>D. Gas Pengisi dan Gas Quenching (Halogen vs Organik)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menghentikan pelepasan berulang akibat foton UV dan ion positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gas mulia utama (Ar/Ne) dicampur quenching gas (etanol 5–10% atau Br$_2$/Cl$_2$ ~0,1%) untuk menyerap UV dan transfer muatan [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami cara menghentikan pelepasan berulang akibat foton UV dan ion positif. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_d$: waktu mati; $t_r$: waktu pemulihan; umur tabung organik $\sim 10^9$ cacah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketahanan umur tabung halogen (rekombinasi ulang otomatis) vs organik (terdisosiasi permanen) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tabung GM organik yang beroperasi pada 1000 cps akan mencapai $10^9$ cacah dalam $10^6$ s ($\approx 11,6$ hari). Latihan: mengapa tabung halogen memiliki umur hampir tak terbatas?; jawaban: karena molekul halogen yang terdisosiasi berekombinasi kembali.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas campuran gas RPC akselerator.</p>
  <h4>Keterkaitan</h4><p>Menentukan keandalan instrumen survei di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan berlebih yang memicu pelepasan kontinu dan merusak quench halogen.</p>
  </details>
  <details>
  <summary><h3>E. Geometri Tabung End-Window vs Silinder Dinding Tipis</h3></summary>
  <p><strong>Catatan:</strong> Memilih konstruksi tabung GM sesuai jenis radiasi alpha, beta, atau gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>End-window berjendela mika tipis (1,5–2 mg/cm$^2$) menembus alpha, sedangkan dinding silinder tipis hanya menembus beta/gamma [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih konstruksi tabung GM sesuai jenis radiasi alpha, beta, atau gamma. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho x$: kerapatan ketebalan jendela (mg/cm$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung transmisi kasar beta dan alpha terhadap ketebalan jendela [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jendela mika 2 mg/cm$^2$ meloloskan alpha 5 MeV (jangkauan $\sim 4$ mg/cm$^2$), sedangkan dinding aluminium 50 mg/cm$^2$ menghentikannya total. Latihan: radiasi apa yang lolos dinding 50 mg/cm$^2$?; jawaban: beta berenergi tinggi ($>0,25$ MeV) dan gamma.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi dosis personal.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian praktis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh jendela mika GM dengan jari hingga pecah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Detektor Geiger-Muller (GM) untuk Alpha, Beta, dan Gamma</h2></summary>
<p><strong>Catatan:</strong> Karakterisasi kurva plateau, waktu mati, efisiensi intrinsik, dan batas penggunaan.</p>
  <details>
  <summary><h3>A. Pengukuran Kurva Plateau dan Kemiringan Plateau</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tegangan kerja optimum tabung GM dari kurva cacah-tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Plateau baik memiliki panjang $\ge 100$ V dan kemiringan $\le 5\text{--}10\%$ per 100 V [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan tegangan kerja optimum tabung GM dari kurva cacah-tegangan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$S=\frac{(R_2-R_1)/\bar{R}}{(V_2-V_1)/100}\times 100\%$ per 100 V; $V_{op}\approx V_1+\frac{1}{3}(V_2-V_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan tegangan bertahap 25 V, catat cacahan stabil, lalu hindari wilayah discharge kontinu [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_1=1000$ cpm pada 850 V dan $R_2=1060$ cpm pada 1050 V, maka $S=(60/1030)/2\times 100=2,91\%$ per 100 V dan $V_{op}\approx 917$ V. Latihan: tentukan apakah tabung memenuhi syarat ($<10\%$/100 V); jawaban: ya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengujian tabung GM komersial.</p>
  <h4>Keterkaitan</h4><p>Langkah awal sebelum kalibrasi efisiensi Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan tegangan kerja tepat di ujung kanan plateau.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Intrinsik GM terhadap Alpha, Beta, dan Gamma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa efisiensi gamma GM hanya ~1% dibanding ~100% untuk beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Alpha/beta terionisasi langsung di gas ($\varepsilon\approx 100\%$ bila lolos jendela), sedangkan gamma bergantung interaksi dinding katoda ($\varepsilon\approx 0,5\text{--}2\%$) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan mengapa efisiensi gamma GM hanya ~1% dibanding ~100% untuk beta. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_{int}=N_{terdeteksi}/N_{masuk}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan probabilitas interaksi gamma pada gas tekanan rendah vs elektron sekunder dari dinding katoda [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju fluks gamma 1000 foton/s mengenai GM efisiensi 1%, laju cacah $\approx 10$ cps; untuk beta yang menembus jendela, laju cacah mendekati 1000 cps. Latihan: mengapa laju cacah gamma naik pada GM berdinding logam berat?; jawaban: karena penampang fotolistrik dinding meningkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi energi dosis.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan perlunya sintilator NaI(Tl) di Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira laju cacah GM yang sama untuk alpha dan gamma berarti aktivitas sumber sama.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Mati, Waktu Pemulihan, dan Pulsa Ganda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan waktu mati ($t_d$) saat pulsa tak terdeteksi dan waktu pemulihan ($t_r$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selubung ion positif menurunkan medan di dekat anoda selama $t_d\approx 100\text{--}300\,\mu$s, lalu pulih penuh hingga $t_r$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan waktu mati ($t_d$) saat pulsa tak terdeteksi dan waktu pemulihan ($t_r$). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_d$: waktu mati; $t_r$: waktu pemulihan; $V_{disc}$: ambang diskriminator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati jejak pulsa di osiloskop dengan sumber kuat untuk memisahkan $t_d$ dan $t_r$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan metode dua sumber ($R_1=500$ cps, $R_2=600$ cps, $R_{12}=980$ cps, $R_b\approx 0$), $\tau\approx\frac{R_1+R_2-R_{12}}{2R_1R_2}=\frac{120}{600.000}=200\,\mu$s. Latihan: hitung $n$ sejati bila $m=980$ cps (non-paralyzable); jawaban: $980/(1-0,196)=1219$ cps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ASIC pemrosesan cepat semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas laju pencacahan GM.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi waktu mati pada laju di atas 1000 cps.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Faktor Geometri dan Koreksi Hamburan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju cacah GM terukur ke aktivitas sumber absolut (Bq).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hubungan $A=\frac{R_n}{G\cdot f_w\cdot f_b\cdot \varepsilon_{int}}$ dengan faktor geometri sudut ruang $\Omega/4\pi$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghubungkan laju cacah GM terukur ke aktivitas sumber absolut (Bq). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$G=\frac{1}{2}\left(1-\frac{d}{\sqrt{d^2+r^2}}\right)$ untuk sumber titik pada sumbu detektor lingkaran jari-jari $r$ jarak $d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $G$, ukur transmisi jendela, lalu koreksi hamburan balik penyangga sumber [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=1,5$ cm dan $d=4,0$ cm, $\sqrt{d^2+r^2}=4,272$ cm sehingga $G=0,5(1-0,9363)=0,0318$. Latihan: bila $R_n=318$ cps dan $\varepsilon\cdot f=1$, berapa aktivitas $A$?; jawaban: $10.000$ Bq (10 kBq).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi sumber titik pada sumbu simetri.</p>
  <h4>Keterkaitan</h4><p>Digunakan juga pada kalibrasi efisiensi geometri HPGe (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus sudut ruang jauh saat jarak $d < r$.</p>
  </details>
  <details>
  <summary><h3>E. Pemrosesan Sinyal dan Keselamatan Radiasi Dasar GM</h3></summary>
  <p><strong>Catatan:</strong> Merangkai resistor anoda, kapasitor kopling, dan diskriminator untuk tabung GM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tegangan tinggi disuplai lewat resistor anoda besar ($R_a\approx 1\text{--}10$ M$\Omega$) dengan kapasitor pemisah HV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merangkai resistor anoda, kapasitor kopling, dan diskriminator untuk tabung GM. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_{RC}=R_a C$; $V_{HV}$: tegangan DC tinggi (400–1200 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kopling AC ke pencacah dan terapkan prosedur kerja aman terhadap bahaya tegangan tinggi dan kontaminasi jendela [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R_a=2,2$ M$\Omega$ dan $C=47$ pF, konstanta waktu $\tau_{RC}=103,4\,\mu$s. Latihan: jika $R_a$ terlalu kecil (10 k$\Omega$), apa akibatnya?; jawaban: pelepasan muatan bisa terus berlangsung dan tidak padam.</p>
  <h4>Batas Cakupan</h4><p>Batas keselamatan terbatas pada instrumentasi lab fisika.</p>
  <h4>Keterkaitan</h4><p>Menutup blok GM sebelum masuk sintilator (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel koaksial langsung ke input osiloskop tanpa kapasitor pemblokir HV.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Fisika Sintilasi pada Kristal Anorganik</h2></summary>
<p><strong>Catatan:</strong> Mekanisme pita energi, aktivator talium, hasil cahaya, dan waktu peluruhan.</p>
  <details>
  <summary><h3>A. Struktur Pita Energi dan Peran Aktivator Talium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana doping Tl$^+$ menciptakan pusat luminesensi di celah pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada kristal murni foton emisi terlalu berenergi dan diserap ulang; aktivator Tl$^+$ menggeser emisi ke tampak (415 nm pada NaI(Tl)) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan bagaimana doping Tl$^+$ menciptakan pusat luminesensi di celah pita. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_g$: celah pita (eV); $\lambda_{em}$: panjang gelombang emisi puncak (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri siklus eksitasi elektron-hole, migrasi eksiton, dan de-eksitasi di pusat Tl$^+$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>NaI(Tl) memancarkan puncak 415 nm ($E=hc/\lambda=2,99$ eV) di dalam celah pita 5,9 eV sehingga transparan terhadap cahayanya sendiri. Latihan: hitung energi foton emisi CsI(Tl) pada 550 nm; jawaban: $\approx 2,25$ eV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sintilator anorganik alkali halida.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan NaI(Tl) dan CsI(Tl) di Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira cahaya sintilasi berasal dari transisi inti atom.</p>
  </details>
  <details>
  <summary><h3>B. Hasil Cahaya (Light Yield) dan Efisiensi Konversi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah foton sintilasi yang dihasilkan per energi gamma terserap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>NaI(Tl) menghasilkan $\sim 38.000$ foton/MeV ($\sim 12\%$ efisiensi konversi energi), sedangkan CsI(Tl) $\sim 54.000$ foton/MeV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung jumlah foton sintilasi yang dihasilkan per energi gamma terserap. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Y_L$: hasil cahaya (foton/MeV); $N_{ph}=Y_L\cdot E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $N_{ph}$ dan hubungkan dengan ketidakpastian Poisson pada katoda cahaya (Bab 8) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Gamma 662 keV dalam NaI(Tl) menghasilkan $N_{ph}\approx 38.000\times 0,662=25.156$ foton. Latihan: berapa foton pada CsI(Tl) untuk gamma yang sama?; jawaban: $\approx 35.748$ foton.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintilator organik cair atau plastik.</p>
  <h4>Keterkaitan</h4><p>Input utama simulasi resolusi energi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh foton sintilasi selalu mencapai fotokatoda.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Peluruhan Eksponensial dan Afterglow</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan komponen cepat dan lambat peluruhan cahaya NaI(Tl) dan CsI(Tl).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>NaI(Tl) memiliki $\tau\approx 230$ ns, sedangkan CsI(Tl) memiliki komponen 0,68 $\mu$s dan 3,34 $\mu$s [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan komponen cepat dan lambat peluruhan cahaya NaI(Tl) dan CsI(Tl). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I(t)=I_0 e^{-t/\tau}$; afterglow (% sisa cahaya setelah beberapa ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih waktu pembentukan (shaping time) penguat $t_s\ge 3\tau$ agar tidak terjadi defisit balistik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk NaI(Tl) $\tau=230$ ns, fraksi cahaya terkumpul dalam 1 $\mu$s adalah $1-e^{-1000/230}=98,7\%$. Latihan: hitung fraksi yang sama pada CsI(Tl) komponen $\tau=680$ ns; jawaban: $1-e^{-1000/680}=77,0\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada respons waktu spektroskopi gamma.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi laju maksimum dan pile-up (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai shaping time 0,25 $\mu$s untuk CsI(Tl) sehingga resolusi memburuk drastis.</p>
  </details>
  <details>
  <summary><h3>D. Non-Proporsionalitas Respons Cahaya Sintilator</h3></summary>
  <p><strong>Catatan:</strong> Memahami penyimpangan hubungan linier cahaya terhadap energi elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Efisiensi sintilasi NaI(Tl) bervariasi ~10–15% antara 10 keV dan 1 MeV, menyumbang batas intrinsik resolusi energi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami penyimpangan hubungan linier cahaya terhadap energi elektron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{int}$: kontribusi resolusi intrinsik kristal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi deviasi hasil cahaya relatif per MeV terhadap energi gamma referensi 662 keV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila resolusi terukur NaI(Tl) 7,0% dan kontribusi statistik fotoelektron 5,2%, maka kontribusi intrinsik $R_{int}=\sqrt{7,0^2-5,2^2}=4,69\%$. Latihan: hitung $R_{int}$ bila $R_{total}=6,5\%$ dan $R_{stat}=4,5\%$; jawaban: $\approx 4,69\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan mikroskopis Birks untuk partikel berat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas bawah resolusi NaI(Tl) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan efisiensi PMT saja dapat menembus resolusi intrinsik 4% pada NaI(Tl).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Suhu dan Sifat Higroskopis Kristal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas optik NaI(Tl) dan stabilitas keluaran cahaya terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>NaI(Tl) sangat higroskopis sehingga wajib dikapsulkan kedap udara; koefisien suhu cahaya sekitar $-0,3\%$/$^\circ$C [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjaga integritas optik NaI(Tl) dan stabilitas keluaran cahaya terhadap suhu. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta Y_L/Y_L\approx \alpha_T \Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pemanasan stabil sebelum kalibrasi dan cegah kejutan termal $>5\,^\circ$C/jam [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan suhu ruang $10\,^\circ$C menggeser puncak 662 keV sebesar $-3\%$ ($\approx -20$ keV). Latihan: jika suhu turun $5\,^\circ$C dengan $\alpha_T=-0,3\%$/$^\circ$C, ke arah mana puncak bergeser?; jawaban: naik sekitar $+1,5\%$ ($+9,9$ keV).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada operasi laboratorium normal.</p>
  <h4>Keterkaitan</h4><p>Mendasari perlunya stabilisasi gain di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kristal NaI(Tl) tanpa peredam termal dekat ventilasi pendingin udara.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Sintilator CsI(Tl): Karakteristik dan Penggunaan</h2></summary>
<p><strong>Catatan:</strong> Keunggulan mekanik, non-higroskopisitas, dan kesesuaian dengan fotodioda silikon.</p>
  <details>
  <summary><h3>A. Sifat Fisik, Densitas Tinggi, dan Non-Higroskopisitas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat mekanik dan daya serap gamma CsI(Tl) vs NaI(Tl).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>CsI(Tl) berdensitas $\rho=4,51$ g/cm$^3$ ($Z_{eff}=54$) dan tidak rapuh atau sangat higroskopis seperti NaI(Tl) ($\rho=3,67$ g/cm$^3$) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan sifat mekanik dan daya serap gamma CsI(Tl) vs NaI(Tl). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho$: massa jenis (g/cm$^3$); $X_0$: panjang radiasi (cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya henti gamma energi tinggi per satuan tebal antara CsI(Tl) dan NaI(Tl) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Panjang radiasi CsI(Tl) 1,86 cm dibanding NaI(Tl) 2,59 cm; ketebalan 10 cm CsI(Tl) setara $5,38 X_0$. Latihan: berapa tebal NaI(Tl) untuk setara $5,38 X_0$?; jawaban: $13,93$ cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencitraan tomografi industri atau medis.</p>
  <h4>Keterkaitan</h4><p>Alternatif kompak untuk detektor portabel.</p>
  <h4>Kesalahan umum</h4><p>Mengira CsI(Tl) kebal kelembapan ekstrem tanpa pelindung permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Kesesuaian Spektrum Emisi dengan Fotodioda Silikon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pasangan ideal CsI(Tl) (550 nm) dengan fotodioda PIN silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Puncak emisi 550 nm berada di wilayah efisiensi kuantum tinggi ($QE\approx 75\text{--}85\%$) fotodioda Si dibanding hanya ~10% pada PMT bi-alkali [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan pasangan ideal CsI(Tl) (550 nm) dengan fotodioda PIN silikon. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$QE(\lambda)$: efisiensi kuantum fotodioda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor kecocokan spektral dan jumlah pembawa muatan per MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 54.000 foton/MeV, pengumpulan 60%, dan $QE=80\%$, terbentuk $\approx 25.920$ pasangan elektron-hole/MeV. Latihan: berapa elektron pada PMT dengan $QE=12\%$?; jawaban: $\approx 3.888$ fotoelektron/MeV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ASIC preamp CMOS.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke perbandingan PMT vs fotodioda di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang CsI(Tl) dengan PMT bi-alkali tanpa memeriksa pergeseran sensitivitas.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Pulsa Ganda (Pulse Shape Discrimination) CsI(Tl)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan partikel alpha/proton dari gamma memakai rasio komponen cepat dan lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rasio intensitas komponen cepat terhadap lambat berubah terhadap densitas ionisasi $dE/dx$ partikel [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan partikel alpha/proton dari gamma memakai rasio komponen cepat dan lambat. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$PSD=Q_{short}/Q_{total}$; $FOM=\frac{|\mu_1-\mu_2|}{FWHM_1+FWHM_2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan pulsa dalam dua gerbang waktu untuk memisahkan populasi alpha vs gamma [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila puncak distribusi $PSD$ gamma di 0,25 (FWHM 0,06) dan alpha di 0,55 (FWHM 0,09), maka $FOM=0,30/0,15=2,0$. Latihan: apakah pemisahan cukup baik ($FOM>1,27$)?; jawaban: ya, sangat baik.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi partikel ringan di detektor fisika nuklir.</p>
  <h4>Keterkaitan</h4><p>Menambah kemampuan spektrometer CsI(Tl).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gerbang waktu terlalu sempit sehingga sinyal terpotong derau.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Derau Elektronik Fotodioda pada Energi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi ambang bawah yang masih terbaca bersih pada CsI(Tl)-PIN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kapasitansi fotodioda menimbulkan derau muatan ekuivalen ($ENC$) yang membatasi deteksi foton $<50$ keV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung energi ambang bawah yang masih terbaca bersih pada CsI(Tl)-PIN. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$ENC$: derau muatan ekuivalen (elektron rms); $FWHM_e=2,355\cdot ENC/G$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $ENC$ ke keV menggunakan hasil muatan per MeV CsI(Tl)-PIN [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $ENC=500$ elektron rms dan sensitivitas 25 e/keV, maka $\sigma_E=20$ keV dan $FWHM_e=47,1$ keV. Latihan: berapa $FWHM_e$ bila $ENC$ turun ke 250 elektron rms?; jawaban: $23,6$ keV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan sistem tanpa pendinginan kriogenik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendorong penggunaan HPGe di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi dioda saat membandingkan resolusi CsI(Tl) pada 60 keV vs 662 keV.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Spektrometri Gamma Lapangan CsI(Tl)</h3></summary>
  <p><strong>Catatan:</strong> Merancang spektrometer portabel tahan guncangan untuk energi gamma menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ukuran kompak, konsumsi daya rendah (bias $<100$ V untuk PIN), dan kekokohan mekanik menjadikan CsI(Tl) unggul di lapangan [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang spektrometer portabel tahan guncangan untuk energi gamma menengah. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{bias}$: tegangan bias fotodioda; $R_{662}$: resolusi energi pada 662 keV (~6–7%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kompromi antara ukuran kristal, konsumsi daya, dan resolusi energi terhadap NaI(Tl) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Detektor CsI(Tl) $2\times 2\times 2$ cm$^3$ bermassa $m=36,1$ g dibanding NaI(Tl) berukuran sama $m=29,4$ g namun dengan serapan fotolistrik lebih tinggi. Latihan: hitung massa silinder CsI(Tl) diameter 3 cm panjang 3 cm; jawaban: $V=21,21$ cm$^3$, $m=95,6$ g.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas survei udara berskala besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan NaI(Tl) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih CsI(Tl) untuk memisahkan garis gamma berjarak 5 keV.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Sintilator NaI(Tl): Desain Detektor dan Respons</h2></summary>
<p><strong>Catatan:</strong> Konstruksi kapsul kristal, reflektor optik, dan respons photopeak standar.</p>
  <details>
  <summary><h3>A. Enkapsulasi Aluminium, Reflektor MgO/PTFE, dan Jendela Optik</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur mekanik detektor NaI(Tl) komersial standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Reflektor difus MgO atau PTFE memantulkan cahaya ke jendela kuarsa/kaca borosilikat dan pelumas optik silikon [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami arsitektur mekanik detektor NaI(Tl) komersial standar. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$n_1, n_2$: indeks bias kristal (1,85) dan kaca (1,52); $\theta_c=\arcsin(n_2/n_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut kritis pemantulan total internal pada antarmuka NaI(Tl)-kaca [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk NaI(Tl) ($n_1=1,85$) ke jendela kaca ($n_2=1,52$), $\theta_c=\arcsin(0,822)=55,3^\circ$. Latihan: mengapa grease optik mutlak diperlukan di antara jendela dan PMT?; jawaban: menghilangkan celah udara ($n=1,0$, $\theta_c=32,7^\circ$) yang menjebak cahaya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi silinder standar 2x2 hingga 3x3 inci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan efisiensi pengumpulan cahaya Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang kristal langsung ke PMT tanpa pelumas optik sehingga resolusi jatuh.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Detektor Silinder vs Sumur (Well-Type)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan efisiensi geometri sampel kecil di dalam sumur kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Detektor well-type membungkus sampel hampir $4\pi$ sr sehingga efisiensi naik tajam, namun memunculkan efek coincidence summing [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung peningkatan efisiensi geometri sampel kecil di dalam sumur kristal. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Omega\approx 4\pi$ sr; $P_{sum}=\varepsilon_1\varepsilon_2$ untuk gamma kaskade.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan aktivitas $^{60}$Co (1173 & 1332 keV) pada detektor silinder luar vs well-type [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada detektor well dengan $\varepsilon_{peak}=0,30$ per gamma, probabilitas puncak jumlah 2505 keV mencapai $0,30^2=0,09$ (9%). Latihan: jika $\varepsilon_{peak}=0,02$, berapa $P_{sum}$?; jawaban: $0,0004$ (0,04%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas well-counter otomatis laboratorium klinik.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke koreksi summing Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan hitungan photopeak akibat summing di sumur NaI(Tl).</p>
  </details>
  <details>
  <summary><h3>C. Resolusi Energi Standar NaI(Tl) dan Hukum $1/\sqrt{E}$</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi FWHM NaI(Tl) pada berbagai energi dari satu titik referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Karena didominasi fluktuasi statistik fotoelektron, resolusi mengikuti $R(E)=\frac{FWHM}{E}\propto 1/\sqrt{E}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memprediksi FWHM NaI(Tl) pada berbagai energi dari satu titik referensi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{662}\approx 6,5\text{--}8,0\%$ untuk detektor 3x3 inci berkualitas baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $R(E)=R_{662}\sqrt{662/E}$ sebagai perkiraan cepat dan verifikasi penyimpangan non-proporsionalitas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R_{662}=7,0\%$, maka pada 1332 keV $R=7,0\sqrt{662/1332}=4,94\%$ ($FWHM=65,7$ keV). Latihan: berapa $FWHM$ perkiraan pada 122 keV?; jawaban: $R=16,3\%$, $FWHM=19,9$ keV.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde pertama untuk spektrometer sintilasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai membandingkan NaI(Tl) terhadap HPGe di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan resolusi NaI(Tl) 2% pada 662 keV.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Puncak Penuh ($\varepsilon_p$) dan Rasio Puncak-ke-Total</h3></summary>
  <p><strong>Catatan:</strong> Memahami ketergantungan efisiensi photopeak terhadap ukuran kristal dan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peningkatan volume kristal dari 2x2 ke 3x3 inci memperbesar peluang foton Compton terserap ulang sehingga menaikkan rasio P/T [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami ketergantungan efisiensi photopeak terhadap ukuran kristal dan energi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$P/T=N_{photopeak}/N_{total}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva efisiensi intrinsik puncak penuh dari $^{241}$Am hingga $^{60}$Co [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika total cacahan spektrum $^{137}$Cs adalah 50.000 dan luas photopeak bersih 17.500, maka $P/T=0,35$. Latihan: apa yang terjadi pada $P/T$ jika ukuran kristal diperbesar dari 1x1 menjadi 3x3 inci?; jawaban: meningkat signifikan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalibrasi gamma monoenergetik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kinerja spektrometer di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi puncak penuh dengan efisiensi total tanpa koreksi Compton.</p>
  </details>
  <details>
  <summary><h3>E. Perisai Timbal, Lapisan Dalam Cd/Cu, dan Sinar-X Fluoresensi</h3></summary>
  <p><strong>Catatan:</strong> Menekan latar belakang ruang serta sinar-X timbal 73–85 keV pada spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Perisai Pb meredam latar gamma luar, namun menghasilkan fluoresensi Pb ($K_\alpha\approx 75$ keV) yang diserap lapisan dalam Cd (1 mm) dan Cu (0,5 mm) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menekan latar belakang ruang serta sinar-X timbal 73–85 keV pada spektrum. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I=I_0 e^{-\mu x}$ (atenuasi perisai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tebal timbal untuk meredam 99% latar 662 keV menggunakan $\mu_{Pb}=1,23$ cm$^{-1}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $I/I_0=0,01$, dibutuhkan $x=\ln(100)/1,23=3,74$ cm timbal. Latihan: berapa tebal Pb untuk meredam 99,9% pada 662 keV?; jawaban: $5,62$ cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perisai aktif anti-Compton.</p>
  <h4>Keterkaitan</h4><p>Praktik standar untuk Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membaca puncak 75 keV dari perisai timbal sebagai emisi sampel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Sensor Cahaya: PMT dan Fotodioda Silikon</h2></summary>
<p><strong>Catatan:</strong> Konversi foton sintilasi ke pulsa listrik serta penguatan elektron sekunder.</p>
  <details>
  <summary><h3>A. Efek Fotolistrik di Fotokatoda dan Efisiensi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah fotoelektron yang keluar dari fotokatoda bi-alkali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fotokatoda bi-alkali (K$_2$CsSb) memiliki efisiensi kuantum puncak $QE\approx 25\text{--}30\%$ pada panjang gelombang 400–420 nm [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung jumlah fotoelektron yang keluar dari fotokatoda bi-alkali. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{pe}=N_{ph}\cdot f_{coll}\cdot QE$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kontribusi statistik fotoelektron terhadap resolusi energi $R_{stat}=2,355/\sqrt{N_{pe}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gamma 662 keV di NaI(Tl) menghasilkan 25.000 foton, $f_{coll}=0,6$, $QE=0,25$: $N_{pe}=3750$, sehingga $R_{stat}=2,355/\sqrt{3750}=3,85\%$. Latihan: hitung $R_{stat}$ jika $N_{pe}$ turun menjadi 1500; jawaban: $6,08\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katoda super-bi-alkali khusus.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan korelasi langsung dengan resolusi NaI(Tl) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pengumpulan cahaya dalam estimasi $N_{pe}$.</p>
  </details>
  <details>
  <summary><h3>B. Penguatan Dynode Bertingkat dan Total Gain PMT</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penguatan total $G=\delta^N$ untuk PMT $N$-tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap elektron sekunder memukul dynode bertegangan naik sehingga $G=f\cdot\delta^N$ dengan $\delta\propto V_d^\alpha$ ($\alpha\approx 0,7$) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung penguatan total $G=\delta^N$ untuk PMT $N$-tingkat. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N$: jumlah dynode (8–12); $\delta$: rasio emisi sekunder; $V_{HV}$: tegangan total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sensitivitas gain PMT terhadap fluktuasi kecil tegangan tinggi: $\Delta G/G\approx N\alpha(\Delta V/V)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PMT 10 dynode dengan $\delta=4$, gain $G=4^{10}=1,05\times 10^6$. Jika $\alpha=0,7$ dan HV naik 1%, gain naik $10\times 0,7\times 1\%=7\%$. Latihan: berapa kenaikan gain bila HV naik 0,5%?; jawaban: $+3,5\%$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada operasi linier tanpa saturasi arus ruang.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan perlunya catu daya HV ultra-stabil (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai catu daya HV beriak tinggi sehingga puncak gamma melebar.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Pembagi Tegangan (Voltage Divider Base)</h3></summary>
  <p><strong>Catatan:</strong> Merancang rasio arus pembagi terhadap arus anoda agar respons linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Arus bleeder pembagi tegangan harus $\ge 10\text{--}20$ kali arus rata-rata anoda pada laju cacah tinggi guna mencegah non-linieritas [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang rasio arus pembagi terhadap arus anoda agar respons linier. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{bleeder}=V_{HV}/R_{total}$; $C_{hold}$: kapasitor penyangga tahap akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kapasitor pada tiga dynode terakhir untuk menjaga tegangan saat pulsa puncak [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V_{HV}=1000$ V dan total tahanan 10 M$\Omega$, $I_{bleeder}=100\,\mu$A; arus anoda rata-rata aman dijaga $<5\text{--}10\,\mu$A. Latihan: jika arus anoda mencapai 50 $\mu$A, apa yang terjadi pada amplitudo puncak?; jawaban: gain bergeser non-linier dan puncak melenceng.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada basis pasif resistif.</p>
  <h4>Keterkaitan</h4><p>Mendukung operasi laju tinggi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyambung basis PMT tanpa memperhitungkan arus pulsa puncak.</p>
  </details>
  <details>
  <summary><h3>D. Arus Gelap, Transit Time Spread, dan Perisai Mu-Metal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas sinyal PMT dari medan magnet bumi dan derau termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Medan magnet lemah (~0,05 mT bumi) membelokkan elektron di antara dynode sehingga PMT wajib dibungkus silinder mu-metal [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjaga stabilitas sinyal PMT dari medan magnet bumi dan derau termal. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{dark}$: arus gelap (nA); $TTS$: sebaran waktu transit (ns).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pergeseran puncak saat detektor diputar $180^\circ$ di dalam medan magnet bumi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran puncak 2% saat diputar tanpa mu-metal pada 662 keV setara salah kalibrasi 13,2 keV. Latihan: apa efek utama $TTS$ kecil pada pengukuran waktu?; jawaban: resolusi koinsidensi waktu lebih tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas PMT kanal mikro (MCP-PMT).</p>
  <h4>Keterkaitan</h4><p>Relevan saat mengoperasikan detektor dekat magnet akselerator.</p>
  <h4>Kesalahan umum</h4><p>Melepas perisai mu-metal saat merakit ulang tabung PMT.</p>
  </details>
  <details>
  <summary><h3>E. Fotodioda PIN Silikon dan SiPM sebagai Alternatif PMT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ukuran, tegangan kerja, dan kepekaan magnetik sensor padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SiPM beroperasi pada bias 25–60 V, kebal medan magnet, namun memiliki derau gelap dan crosstalk antar-sel yang bergantung suhu [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan ukuran, tegangan kerja, dan kepekaan magnetik sensor padat. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$PDE$: efisiensi deteksi foton SiPM; $G_{SiPM}\sim 10^5\text{--}10^6$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan PMT vs PIN vs SiPM untuk spektrometer gamma kompak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika SiPM memiliki $G=10^6$ dan koefisien suhu tegangan breakdown $+25$ mV/$^\circ$C, perubahan suhu $10\,^\circ$C menggeser $V_{br}$ sebesar $+0,25$ V. Latihan: jika overvoltage awal 2,5 V, berapa persen perubahan overvoltage?; jawaban: $-10\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pendinginan SiPM untuk fisika energi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok sensor cahaya sebelum semikonduktor langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan SiPM tanpa kompensasi suhu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Elektronika Pembentukan Pulsa dan Penguatan</h2></summary>
<p><strong>Catatan:</strong> Rantai sinyal dari preamplifier peka muatan hingga amplifier Gaussian.</p>
  <details>
  <summary><h3>A. Preamplifier Peka Muatan (Charge-Sensitive Preamplifier)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pulsa muatan kecil $Q$ menjadi tegangan puncak $V_o=Q/C_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kapasitor umpan balik $C_f$ menghasilkan gain tak bergantung pada perubahan kapasitansi detektor [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengubah pulsa muatan kecil $Q$ menjadi tegangan puncak $V_o=Q/C_f$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_o=Q/C_f$; $\tau_f=R_f C_f\approx 50\text{--}1000\,\mu$s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung amplitudo keluaran preamp dari jumlah pasangan muatan detektor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $C_f=1$ pF dan $Q=100$ fC, $V_o=100$ mV; dengan $\tau_f=50\,\mu$s, sinyal meluruh eksponensial lambat. Latihan: berapa $V_o$ bila $Q=45$ fC dan $C_f=0,5$ pF?; jawaban: $90$ mV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transimpedance amplifier arus ultra-cepat.</p>
  <h4>Keterkaitan</h4><p>Tautan wajib sebelum shaping amplifier (subbab B).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan preamp jauh dari detektor sehingga kapasitansi kabel menaikkan derau.</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan Pulsa CR-RC dan Semi-Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Memilih waktu pembentukan $\tau_s$ untuk memaksimalkan rasio sinyal terhadap derau (SNR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Filter diferensiator ($CR$) menghilangkan ekor panjang dan integrator ($RC$) meredam derau frekuensi tinggi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih waktu pembentukan $\tau_s$ untuk memaksimalkan rasio sinyal terhadap derau (SNR). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_s$: konstanta waktu shaping ($\mu$s); puncak pada $t=n\tau_s$ untuk $(CR)-(RC)^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kurva derau ENC vs $\tau_s$ untuk menemukan titik minimum antara derau seri dan paralel [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\tau_s$ terlalu kecil ($0,25\,\mu$s) pada HPGe berwaktu kumpul 0,5 $\mu$s, terjadi defisit balistik dan puncak melemah. Latihan: berapa waktu shaping tipikal optimal HPGe koaksial besar?; jawaban: $4\text{--}6\,\mu$s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rangkaian analog klasik.</p>
  <h4>Keterkaitan</h4><p>Menentukan laju pile-up di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\tau_s=12\,\mu$s pada laju cacah 50 kcps.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Pole-Zero Cancellation</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan undershoot negatif setelah rangkaian CR akibat ekor preamp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Resistor $R_{pz}$ sejajar kapasitor $C_d$ membatalkan kutub eksponensial preamp $\tau_f$ sehingga baseline cepat kembali ke nol [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghilangkan undershoot negatif setelah rangkaian CR akibat ekor preamp. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi pole-zero: $R_{pz} C_d = R_f C_f = \tau_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati ekor pulsa pada osiloskop dan putar trimmer PZ hingga kembali mulus ke nol tanpa melampaui baseline [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $C_d=100$ pF dan $\tau_f=50\,\mu$s, maka $R_{pz}=500$ k$\Omega$. Latihan: apa akibat PZ salah pada laju cacah tinggi?; jawaban: baseline bergeser negatif sehingga puncak turun dan melebar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalibrasi amplifier NIM standar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk resolusi puncak HPGe (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penyetelan PZ setiap kali mengganti detektor.</p>
  </details>
  <details>
  <summary><h3>D. Baseline Restorer (BLR) dan Pile-Up Rejector (PUR)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah distorsi spektrum akibat tumpang tindih pulsa pada laju cacah menengah-tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>BLR mengunci aras nol di antara pulsa, sedangkan PUR membuang dua pulsa yang jaraknya lebih rapat dari lebar aktif pulsa [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mencegah distorsi spektrum akibat tumpang tindih pulsa pada laju cacah menengah-tinggi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{pileup}=1-e^{-n T_w}$ dengan $T_w$ lebar jendela inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi kejadian yang terganggu pile-up pada laju input $n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=20.000$ cps dan $T_w=10\,\mu$s, fraksi pulsa terganggu pile-up $1-e^{-0,2}=18,1\%$. Latihan: berapa laju maksimum bila fraksi pile-up dibatasi $<5\%$?; jawaban: $n=-\ln(0,95)/10\,\mu$s $\approx 5129$ cps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur filter trapesium digital (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menentukan strategi pengoperasian laju tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mematikan PUR pada pengukuran sampel sangat aktif.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Derau Seri, Paralel, dan $1/f$</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis sumber pelebaran elektronik menggunakan generator pulsa uji (pulser).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Masukkan sinyal pulser stabil ke input test preamp untuk mengukur kontribusi $FWHM_{elec}$ tanpa komponen statistik detektor [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mendiagnosis sumber pelebaran elektronik menggunakan generator pulsa uji (pulser). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$FWHM_{total}^2=FWHM_{stat}^2+FWHM_{comp}^2+FWHM_{elec}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan puncak pulser di spektrum MCA terhadap lebar puncak 122 keV ($^{57}$Co) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika HPGe memiliki $FWHM_{total}=1,80$ keV dan puncak pulser $FWHM_{elec}=1,10$ keV pada 1332 keV, maka kontribusi detektor $\sqrt{1,80^2-1,10^2}=1,42$ keV. Latihan: hitung $FWHM_{total}$ bila $FWHM_{elec}$ membengkak ke 1,60 keV; jawaban: $2,14$ keV.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada diagnostik spektroskopi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Dipakai rutin pada Bab 16 (QA HPGe).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pelebaran puncak HPGe berasal dari kerusakan kristal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Analog-to-Digital Converter (ADC) dan MCA</h2></summary>
<p><strong>Catatan:</strong> Digitasi tinggi pulsa ke kanal spektrum beserta koreksi waktu hidup.</p>
  <details>
  <summary><h3>A. ADC Wilkinson vs Successive Approximation (SAR)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan mekanisme konversi dan linearitas diferensial (DNL) dua tipe ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Wilkinson mengisi/mengosongkan kapasitor dengan clock cepat ($DNL<1\%$ tetapi waktu konversi bergantung kanal), sedangkan SAR berwaktu tetap [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan mekanisme konversi dan linearitas diferensial (DNL) dua tipe ADC. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{conv,W}=k\cdot C_{ch}/f_{clk}+t_0$; $DNL$: linearitas diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu konversi maksimum Wilkinson 8192 kanal pada clock 100 MHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kanal 8192 dan $f_{clk}=100$ MHz, waktu konversi $81,92\,\mu$s plus overhead $2\,\mu$s ($\approx 83,9\,\mu$s). Latihan: jika rata-rata kanal 2048, berapa $t_{conv}$ rata-rata?; jawaban: $\approx 22,5\,\mu$s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada digitasi MCA spektroskopi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber waktu mati sistem MCA.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ADC SAR murah tanpa sliding-scale sehingga pita kanal bergerigi.</p>
  </details>
  <details>
  <summary><h3>B. Linearitas Integral (INL) dan Diferensial (DNL)</h3></summary>
  <p><strong>Catatan:</strong> Menguji keakuratan posisi energi dan keseragaman lebar kanal MCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$INL$ menyatakan deviasi maksimum garis kalibrasi energi ($<0,05\%$ untuk MCA presisi), $DNL$ menyatakan deviasi lebar kanal ($<1\%$) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menguji keakuratan posisi energi dan keseragaman lebar kanal MCA. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$INL=\frac{|E_{meas}-E_{fit}|}{E_{FS}}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pulser ramp acak untuk memeriksa variasi isi antar-kanal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skala penuh 2000 keV, $INL=0,05\%$ mengizinkan deviasi energi hingga $\pm 1,0$ keV. Latihan: bila teramati deviasi 0,8 keV pada skala 2000 keV, berapa $INL$?; jawaban: $0,04\%$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada standar pengujian perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Wajib dicek sebelum kalibrasi energi presisi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan INL saat menentukan energi gamma presisi sub-keV.</p>
  </details>
  <details>
  <summary><h3>C. Mode PHA, MCS, dan List-Mode</h3></summary>
  <p><strong>Catatan:</strong> Memilih mode akuisisi sesuai eksperimen energi, waktu peluruhan, atau koinsidensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>PHA menghistogramkan tinggi pulsa, MCS mencatat jumlah cacah vs jendela waktu, dan list-mode merekam $(E_i, t_i)$ per kejadian [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih mode akuisisi sesuai eksperimen energi, waktu peluruhan, atau koinsidensi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta t_{dwell}$: waktu tinggal kanal MCS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih MCS untuk mengukur waktu paruh isotop berumur pendek ($T_{1/2}<10$ s) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk isotop $T_{1/2}=5$ s, dwell time $\Delta t=0,5$ s selama 100 kanal merekam 50 s ($10T_{1/2}$). Latihan: berapa cacahan sisa di kanal ke-100 dibanding kanal ke-1?; jawaban: $(1/2)^{10}=0,098\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpanan basis data berskala terabyte.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat ukur eksperimen waktu-berubah.</p>
  <h4>Kesalahan umum</h4><p>Memakai PHA biasa untuk memantau peluruhan cepat.</p>
  </details>
  <details>
  <summary><h3>D. Pemrosesan Sinyal Digital (DSP) dan Filter Trapesium</h3></summary>
  <p><strong>Catatan:</strong> Mengganti rangkaian shaping analog dengan sampling ADC cepat dan FPGA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Filter trapesium digital (waktu naik $t_r$ dan puncak datar $t_{flat}$) langsung mengurangi defisit balistik pada HPGe [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengganti rangkaian shaping analog dengan sampling ADC cepat dan FPGA. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{peak}=2t_r+t_{flat}$; laju sampling tipikal 100 MSPS 14-bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel $t_{flat}$ lebih besar dari waktu kumpul maksimum detektor koaksial [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t_r=4\,\mu$s dan $t_{flat}=0,8\,\mu$s, durasi total filter $8,8\,\mu$s. Latihan: mengapa $t_{flat}$ membantu detektor HPGe besar?; jawaban: seluruh muatan terkumpul terintegrasi merata tanpa defisit balistik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fungsional DSP komersial.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada sistem HPGe modern (Bab 11 dan 16).</p>
  <h4>Kesalahan umum</h4><p>Memasang $t_{flat}=0$ saat waktu kumpul muatan bervariasi.</p>
  </details>
  <details>
  <summary><h3>E. Dead-Time Extended (Gedcke-Hale) dan Live Time Clock</h3></summary>
  <p><strong>Catatan:</strong> Memastikan waktu hidup ($LT$) otomatis mengoreksi kehilangan selama konversi dan PUR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Persentase waktu mati $DT\%=\frac{RT-LT}{RT}\times 100\%$; sistem spektroskopi ideal dijaga di bawah $DT<10\text{--}20\%$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memastikan waktu hidup ($LT$) otomatis mengoreksi kehilangan selama konversi dan PUR. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$RT$: real time; $LT$: live time; koreksi aktivitas $A\propto N_{net}/LT$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pembacaan $DT\%$ saat mendekatkan sumber kuat dan jauhkan bila melebihi 30% [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $RT=1000$ s dan $LT=850$ s, maka $DT=15\%$. Untuk luas bersih 17.000 cacahan, laju sebenarnya $17.000/850=20,0$ cps. Latihan: jika seseorang keliru membagi dengan $RT$, berapa persen galat?; jawaban: $-15\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan aktivitas sumber konstan selama pengukuran.</p>
  <h4>Keterkaitan</h4><p>Protokol baku di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjaga sumber terlalu dekat hingga $DT>60\%$ lalu memercayai koreksi otomatis.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Detektor Semikonduktor dan HPGe</h2></summary>
<p><strong>Catatan:</strong> Keunggulan celah pita rendah, pendinginan nitrogen cair, dan resolusi ultra-tinggi.</p>
  <details>
  <summary><h3>A. Fisika Celah Pita dan Energi Pasangan Elektron-Hole ($\epsilon$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung mengapa semikonduktor memiliki resolusi jauh melampaui sintilator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi rata-rata pembentukan pasangan hanya $\epsilon=2,96$ eV (Ge, 77 K) dan $3,62$ eV (Si, 300 K) dibanding ~30 eV di gas atau ~100 eV per fotoelektron di NaI(Tl) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung mengapa semikonduktor memiliki resolusi jauh melampaui sintilator. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$n=E/\epsilon$; $\sigma_n=\sqrt{F\cdot n}$ dengan faktor Fano $F$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah pembawa muatan primer antara Ge, Si, dan NaI(Tl) pada 662 keV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Foton 662 keV dalam HPGe menghasilkan $662.000/2,96=223.649$ pasangan elektron-hole, $\approx 60\times$ lebih banyak dari fotoelektron NaI(Tl). Latihan: hitung jumlah pasangan di Si pada 662 keV; jawaban: $182.873$ pasangan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada Ge dan Si kristal tunggal.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan resolusi terhadap NaI(Tl) di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $\epsilon$ dengan celah pita $E_g$ (0,73 eV di Ge pada 77 K).</p>
  </details>
  <details>
  <summary><h3>B. Faktor Fano dan Batas Statistik Intrinsik HPGe</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resolusi energi batas teoretis HPGe pada 1332 keV ($^{60}$Co).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Karena ionisasi tidak sepenuhnya independen, varians ditekan oleh faktor Fano ($F_{Ge}\approx 0,10\text{--}0,13$): $FWHM_{stat}=2,355\sqrt{F\epsilon E}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung resolusi energi batas teoretis HPGe pada 1332 keV ($^{60}$Co). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$F$: faktor Fano tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kontribusi $FWHM_{stat}$ pada 122 keV dan 1332 keV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ge ($F=0,11$, $\epsilon=2,96$ eV) untuk $E=1332$ keV: $FWHM_{stat}=2,355\sqrt{0,11\times 2,96\times 1,332\times 10^6}=1,55$ keV ($0,12\%$). Latihan: hitung $FWHM_{stat}$ pada 122 keV; jawaban: $0,47$ keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk pelebaran derau elektronik preamp.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur kualitas detektor HPGe komersial.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $F=1$ (Poisson murni) sehingga memprediksi FWHM Ge terlalu besar 3 kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Geometri HPGe Koaksial Tipe-p, Tipe-n, dan Planar</h3></summary>
  <p><strong>Catatan:</strong> Memilih tipe HPGe sesuai rentang energi gamma dari 5 keV hingga 10 MeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tipe-p memiliki lapisan mati Li luar tebal (~0,5 mm) sehingga memotong $<40$ keV; tipe-n berjendela Be tipis membaca hingga 3–5 keV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih tipe HPGe sesuai rentang energi gamma dari 5 keV hingga 10 MeV. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{dead}$: ketebalan lapisan kontak mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung transmisi foton 20 keV menembus lapisan mati Ge 0,5 mm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\mu_{Ge}(20\,\text{keV})\approx 220$ cm$^{-1}$, transmisi melalui 0,05 cm Ge adalah $e^{-11}\approx 1,7\times 10^{-5}$ (praktis habis). Latihan: tipe HPGe apa yang cocok untuk sinar-X 15 keV?; jawaban: tipe-n berjendela Be atau planar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detektor array HPGe tracking nuklir kompleks.</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan kristal sebelum kalibrasi efisiensi (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Membeli tipe-p standar untuk spektrometri sinar-X energi rendah.</p>
  </details>
  <details>
  <summary><h3>D. Deplesi Penuh, Kemurnian Kristal, dan Tegangan Bias</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedalaman daerah deplesi $d\propto\sqrt{V/N_{imp}}$ pada HPGe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Konsentrasi pengotor ultra-rendah ($N_{imp}\sim 10^{10}$ cm$^{-3}$) memungkinkan deplesi penuh beberapa cm pada tegangan 2000–5000 V [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung kedalaman daerah deplesi $d\propto\sqrt{V/N_{imp}}$ pada HPGe. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d=\sqrt{\frac{2\varepsilon_s V}{e|N_A-N_D|}}$ (aproksimasi planar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebutuhan kemurnian germanium dibanding Si yang sulit dideplesi tebal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Ge ($\varepsilon_r=16$) dan $N_{imp}=10^{10}$ cm$^{-3}$, tegangan $V=1000$ V memberi kedalaman deplesi $d\approx 1,33$ cm. Latihan: berapa $V$ yang diperlukan agar $d$ berlipat dua (2,66 cm)?; jawaban: $4000$ V.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi planar untuk ilustrasi fisik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kebutuhan pendinginan kriogenik di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tegangan bias di bawah nilai deplesi penuh saat akuisisi.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan Nitrogen Cair (77 K) vs Kriokooler Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah arus bocor termal di Ge dengan menjaga suhu operasi ~77 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Celah pita kecil Ge ($0,7$ eV) memicu arus termal besar pada suhu ruang; pendinginan 77 K menekannya hingga orde pA [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mencegah arus bocor termal di Ge dengan menjaga suhu operasi ~77 K. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{th}\propto T^{3/2}e^{-E_g/(2kT)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelola jadwal pengisian dewar LN$_2$ dan prosedur aman mencegah penyalaan HV saat kristal hangat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dewar 30 liter dengan laju penguapan 0,8 L/hari perlu diisi ulang setiap 37 hari (praktik aman tiap 3 minggu). Latihan: mengapa interlock HV wajib dipasang pada HPGe?; jawaban: mencegah kerusakan FET preamp dan kristal bila suhu naik saat LN$_2$ habis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengoperasian lab rutin.</p>
  <h4>Keterkaitan</h4><p>Prosedur QA utama di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan bias 3500 V segera setelah mengisi LN$_2$ sebelum kristal stabil dingin (~4–6 jam).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Detektor Silikon: Si(Li), Surface Barrier, dan PIN</h2></summary>
<p><strong>Catatan:</strong> Spektroskopi sinar-X beresolusi tinggi dan partikel bermuatan berat.</p>
  <details>
  <summary><h3>A. Prinsip Kompensasi Drift Litium pada Si(Li)</h3></summary>
  <p><strong>Catatan:</strong> Membentuk lapisan intrinsik tebal 3–5 mm di silikon melalui drift ion Li$^+$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ion Li$^+$ didorong medan listrik pada suhu tinggi untuk menetralkan akseptor tipe-p sehingga diperoleh daerah aktif tebal [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membentuk lapisan intrinsik tebal 3–5 mm di silikon melalui drift ion Li$^+$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{eff}=|N_A-N_{Li}|\approx 0$ di wilayah terkompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penyimpanan dingin Si(Li) vs HPGe karena mobilitas Li pada suhu ruang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan Si(Li) tebal 5 mm menyerap 99% foton 10 keV dan ~40% foton 30 keV. Latihan: mengapa Si(Li) harus tetap disimpan dingin meski tidak digunakan?; jawaban: agar ion Li tidak berdifusi keluar dan merusak kompensasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada detektor spektroskopi sinar-X energi 1–30 keV.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan HPGe di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan Si(Li) lama pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Spektroskopi Sinar-X Energi Rendah dengan Si(Li) dan SDD</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resolusi energi pada garis standar Mn $K_\alpha$ (5,9 keV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Detektor Si(Li) mencapai $FWHM\approx 130\text{--}150$ eV pada 5,9 keV berkat kapasitansi kecil dan pendinginan LN$_2$ atau Peltier [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung resolusi energi pada garis standar Mn $K_\alpha$ (5,9 keV). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$FWHM_{5,9}=\sqrt{(2,355)^2 F\epsilon E + FWHM_{elec}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas statistik Fano pada 5,9 keV untuk silikon ($F=0,115$, $\epsilon=3,62$ eV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 5,9 keV, $FWHM_{stat}=2,355\sqrt{0,115\times 3,62\times 5900}=116,7$ eV. Jika $FWHM_{elec}=70$ eV, maka $FWHM_{total}=136,1$ eV. Latihan: hitung $FWHM_{total}$ bila $FWHM_{elec}=100$ eV; jawaban: $153,7$ eV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencitraan X-ray medis.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk karakterisasi fluoresensi sinar-X lab.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jendela polimer tebal yang memotong garis $<2$ keV.</p>
  </details>
  <details>
  <summary><h3>C. Detektor Silikon Surface Barrier (SSB) untuk Partikel Alpha</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan lapisan kontak emas tipis (~40 $\mu$g/cm$^2$) untuk spektroskopi alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Operasi pada vakum ($<10^{-2}$ mbar) menghasilkan resolusi alpha $FWHM\approx 12\text{--}20$ keV pada 5,5 MeV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memanfaatkan lapisan kontak emas tipis (~40 $\mu$g/cm$^2$) untuk spektroskopi alpha. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$dE_{win}$: rugi energi di lapisan emas kontak depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rugi energi alpha di jendela emas tipis dan pilih bias deplesi sesuai jangkauan alpha [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Alpha 5,5 MeV dalam silikon memiliki jangkauan hanya $\sim 28\,\mu$m, sehingga ketebalan deplesi $100\,\mu$m sudah menghentikannya penuh. Latihan: mengapa SSB tidak boleh terpapar cahaya ruang saat beroperasi?; jawaban: foton tampak menciptakan arus bocor fotolistrik dan merusak resolusi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada spektrometri alpha nuklir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat teknik vakum Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaruh sumber alpha di udara jarak 2 cm sehingga puncak melebar dan bergeser.</p>
  </details>
  <details>
  <summary><h3>D. Kerusakan Radiasi pada Detektor Semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali degradasi resolusi akibat fluks neutron cepat atau ion berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tumbukan elastis membentuk cacat kisi (vacancy/interstitial) yang memerangkap muatan dan meningkatkan arus bocor [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengenali degradasi resolusi akibat fluks neutron cepat atau ion berat. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Phi$: fluks radiasi terintegrasi (partikel/cm$^2$); $ECE$: energi ekuivalen perangkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau lebar puncak dan arus bocor terhadap dosis akumulatif [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPGe tipe-p, degradasi resolusi mulai teramati sekitar $\Phi_n\sim 10^9$ n/cm$^2$; tipe-n tahan sekitar $10\times$ lebih tinggi. Latihan: bagaimana memulihkan HPGe tipe-p yang rusak ringan akibat neutron?; jawaban: proses annealing terkontrol pada suhu ruang/sedang di fasilitas pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pelacak LHC tahan radiasi ekstrem.</p>
  <h4>Keterkaitan</h4><p>Penting untuk umur pakai detektor di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan HPGe langsung di berkas neutron cepat tanpa moderator/perisai.</p>
  </details>
  <details>
  <summary><h3>E. Lapisan Mati dan Defisit Tinggi Pulsa (Pulse Height Defect)</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi respons silikon yang lebih rendah pada ion berat dibanding partikel alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rekombinasi plasma rapat di sepanjang jejak fragmen fisi menyebabkan tinggi pulsa terbaca lebih kecil dari energi sebenarnya [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengoreksi respons silikon yang lebih rendah pada ion berat dibanding partikel alpha. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$PHD=E_{true}-E_{apparent}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi detektor fragmen fisi menggunakan dua puncak massa referensi (Schmitt method) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika energi asli fragmen fisi 100 MeV tetapi terbaca di posisi kalibrasi alpha 92 MeV, maka $PHD=8$ MeV (8%). Latihan: mengapa $PHD$ alpha jauh lebih kecil dari fragmen fisi?; jawaban: karena kerapatan ionisasi alpha lebih rendah.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada detektor silikon spektroskopi ion.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bagian spektroskopi alpha Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan garis kalibrasi alpha langsung untuk menimbang energi fragmen fisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Perbandingan Detektor: GM, Sintilator, dan Semikonduktor</h2></summary>
<p><strong>Catatan:</strong> Analisis komparatif teknis untuk memilih detektor sesuai tujuan eksperimen.</p>
  <details>
  <summary><h3>A. Resolusi Energi: HPGe vs NaI(Tl) vs CsI(Tl) vs GM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemampuan pemisahan dua garis gamma berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada 1332 keV ($^{60}$Co): HPGe $\approx 0,15\%$ (2 keV), NaI(Tl) $\approx 5\text{--}6\%$ (70 keV), CsI(Tl) $\approx 6\text{--}7\%$, sedangkan GM tidak memiliki resolusi energi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan kemampuan pemisahan dua garis gamma berdekatan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria Rayleigh energi: $\Delta E\ge FWHM$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemisahan puncak 1173 dan 1332 keV ($\Delta E=159$ keV) serta pasangan rapat 121 keV dan 122 keV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua puncak $^{60}$Co berjarak 159 keV mudah dipisahkan NaI(Tl) ($FWHM\approx 70$ keV), tetapi puncak 122 keV ($^{57}$Co) dan 136 keV ($^{57}$Co, $\Delta E=14$ keV) hanya terpisah oleh HPGe ($FWHM\approx 1$ keV). Latihan: berapa banyak kali lebih tajam resolusi HPGe dibanding NaI(Tl) pada 662 keV?; jawaban: $\approx 30\text{--}35\times$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terbatas pada instrumen laboratorium standar.</p>
  <h4>Keterkaitan</h4><p>Rangkuman pengambilan keputusan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membeli NaI(Tl) untuk analisis aktivasi neutron multi-isotop.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Intrinsik dan Efisiensi Relatif HPGe</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi efisiensi relatif HPGe terhadap standar NaI(Tl) 3x3 inci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Efisiensi relatif HPGe didefinisikan pada 1332 keV jarak 25 cm terhadap efisiensi photopeak NaI(Tl) 3x3 inci ($1,2\times 10^{-3}$) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami definisi efisiensi relatif HPGe terhadap standar NaI(Tl) 3x3 inci. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_{rel}=\frac{\varepsilon_{HPGe}(1332, 25\,\text{cm})}{1,2\times 10^{-3}}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efisiensi absolut HPGe 40% pada jarak 25 cm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Detektor HPGe dengan efisiensi relatif 40% memiliki $\varepsilon_{abs}=0,40\times 1,2\times 10^{-3}=4,8\times 10^{-4}$ pada 1332 keV jarak 25 cm. Latihan: berapa $\varepsilon_{abs}$ untuk HPGe 25%?; jawaban: $3,0\times 10^{-4}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada definisi standar IEEE 325.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi relatif 100% berarti mendeteksi 100% semua foton gamma yang dipancarkan sumber.</p>
  </details>
  <details>
  <summary><h3>C. Respons Waktu dan Kemampuan Laju Cacah Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan detektor paling tepat untuk laju cacah rendah, sedang, dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>NaI(Tl) ($\tau=230$ ns) menangani laju lebih tinggi dibanding CsI(Tl) (0,68 $\mu$s), HPGe (shaping 4 $\mu$s), atau GM ($t_d\sim 200\,\mu$s) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan detektor paling tepat untuk laju cacah rendah, sedang, dan tinggi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{max}\approx 1/(5\tau_s)$ untuk operasi nyaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi laju maksimum aman tanpa distorsi besar tiap jenis detektor [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan aturan $1/(5\tau_s)$: NaI(Tl) ($\tau_s=0,5\,\mu$s) hingga $\approx 400$ kcps, HPGe ($\tau_s=4\,\mu$s) hingga $\approx 50$ kcps, GM ($\tau=200\,\mu$s) praktis $<1$ kcps. Latihan: detektor mana terbaik untuk survei cepat sumber beta lemah?; jawaban: GM end-window.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan mode digitasi list-mode paralel.</p>
  <h4>Keterkaitan</h4><p>Panduan praktis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai GM untuk mengukur laju sumber industri ratusan kilobecquerel dekat jendela.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Lingkungan, Suhu, dan Biaya Operasional</h3></summary>
  <p><strong>Catatan:</strong> Menilai kebutuhan pendinginan, kepekaan kelembapan, dan total biaya kepemilikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>HPGe memerlukan dewar LN$_2$ atau kriokooler mahal; NaI(Tl) sensitif kejutan termal dan lembap; CsI(Tl) paling tangguh di lapangan; GM paling ekonomis [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menilai kebutuhan pendinginan, kepekaan kelembapan, dan total biaya kepemilikan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor pemilihan berbobot: resolusi, efisiensi, laju, portabilitas, biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks pemilihan untuk tiga skenario: monitoring lab nuklir, lapangan portabel, dan praktikum mahasiswa [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bobot portabilitas 40% dan biaya 30% dengan resolusi menengah cukup, CsI(Tl)-PIN atau NaI(Tl) kompak menang. Jika bobot resolusi 60% untuk sampel lingkungan, HPGe mutlak dipilih. Latihan: sebut satu kelemahan operasional utama HPGe dibanding NaI(Tl); jawaban: kewajiban pendinginan kriogenik 77 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas harga merek komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan strategi sistem di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang HPGe di lapangan panas tanpa sumber listrik/LN$_2$ terjamin.</p>
  </details>
  <details>
  <summary><h3>E. Detektor Hibrida dan Sintilator Modern (LaBr$_3$(Ce))</h3></summary>
  <p><strong>Catatan:</strong> Mengenal perkembangan sintilator halida lantanum di antara NaI(Tl) dan HPGe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>LaBr$_3$(Ce) mencapai $R_{662}\approx 2,8\text{--}3,0\%$, $\tau\approx 16$ ns, namun memiliki latar intrinsik dari radioisotop $^{138}$La [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengenal perkembangan sintilator halida lantanum di antara NaI(Tl) dan HPGe. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{LaBr_3}\approx 2,8\%$ pada 662 keV; $\tau_{decay}\approx 16$ ns.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi kinerja LaBr$_3$(Ce) terhadap NaI(Tl) dan HPGe [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 662 keV, $FWHM$ LaBr$_3$(Ce) $\approx 18,5$ keV dibanding NaI(Tl) $\approx 46,3$ keV dan HPGe $\approx 1,3$ keV. Latihan: apa kelemahan latar intrinsik LaBr$_3$(Ce)?; jawaban: $^{138}$La dan $^{227}$Ac mengganggu pengukuran aktivitas sangat rendah.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan tren terbaru tanpa pembahasan produksi kristal.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke masa depan teknologi deteksi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira LaBr$_3$(Ce) bebas latar belakang untuk uji sampel pangan ultra-rendah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Analisis Spektrum Gamma: Fitur, Kalibrasi, dan Identifikasi</h2></summary>
<p><strong>Catatan:</strong> Langkah sistematis mengubah histogram kanal menjadi daftar isotop dan energi akurat.</p>
  <details>
  <summary><h3>A. Identifikasi Fitur Spektrum Gamma Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan photopeak, tepi Compton, puncak backscatter, single/double escape, dan X-ray.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap energi gamma $>1,022$ MeV menghasilkan tanda tangan lengkap yang dapat diuji secara konsisten pada spektrum [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memetakan photopeak, tepi Compton, puncak backscatter, single/double escape, dan X-ray. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_C=E_\gamma\frac{2\alpha}{1+2\alpha}$; $E_b=E_\gamma\frac{1}{1+2\alpha}$; $E_{SE/DE}=E_\gamma-511/1022$ keV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selisih kanal antara puncak dugaan $SE$, $DE$, dan photopeak utama [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada spektrum $^{60}$Co (1173 dan 1332 keV), tepi Compton muncul di 963 keV dan 1118 keV, sementara puncak backscatter keduanya di $\approx 210$ keV. Latihan: berapa posisi puncak sum-coincidence $^{60}$Co?; jawaban: $2505,7$ keV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi fisika murni.</p>
  <h4>Keterkaitan</h4><p>Prasyarat analisis kuantitatif Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencatat puncak backscatter 184 keV sebagai isotop asing.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Energi Polinomial dan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nomor kanal ($ch$) ke energi gamma ($E$) dalam keV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kalibrasi linier $E=a_0+a_1\cdot ch$ cukup untuk NaI(Tl), sedangkan HPGe presisi tinggi memakai kuadratik $E=a_0+a_1\cdot ch+a_2\cdot ch^2$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghubungkan nomor kanal ($ch$) ke energi gamma ($E$) dalam keV. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R^2\approx 1$; residu $\Delta E_i=E_{tab,i}-E_{fit,i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan minimal 4–6 puncak kalibrasi standar ($^{241}$Am, $^{137}$Cs, $^{60}$Co, $^{152}$Eu) mencakup seluruh rentang energi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak 661,7 keV berada di kanal 661,2 dan 1332,5 keV di kanal 1332,1, kemiringan $a_1=670,8/670,9=0,9999$ keV/kanal dan $a_0=0,57$ keV. Latihan: perkirakan energi kanal 1173,0; jawaban: $\approx 1173,5$ keV.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan gain stabil tanpa drift selama akuisisi.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada dekonvolusi multiplet (subbab D).</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi kalibrasi 100–300 keV hingga 2600 keV.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi Bentuk Puncak (FWHM vs Energi)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan lebar puncak sebagai fungsi energi untuk fitting otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada HPGe, $FWHM(E)=\sqrt{c_0+c_1 E+c_2 E^2}$ di mana $c_0$ mewakili derau elektronik dan $c_1$ statistik Fano [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memodelkan lebar puncak sebagai fungsi energi untuk fitting otomatis. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma=FWHM/2,355$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur FWHM pada beberapa puncak tunggal bersih dan regresi kuadrat terhadap $E$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $c_0=0,81$ keV$^2$ dan $c_1=1,8\times 10^{-3}$ keV ($c_2\approx 0$), maka pada 1000 keV $FWHM=\sqrt{2,61}=1,62$ keV. Latihan: berapa $FWHM$ prediksi pada 200 keV?; jawaban: $\sqrt{1,17}=1,08$ keV.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada puncak simetris Gaussian ideal.</p>
  <h4>Keterkaitan</h4><p>Esensial untuk pemisahan doublet di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai FWHM tetap di semua energi untuk mencari puncak otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Metode Pengurangan Latar Region-of-Interest (ROI) dan Fitting</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas bersih ($N_{net}$) puncak tunggal beserta ketidakpastiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk puncak tunggal di atas latar linier, $B=\frac{n}{2m}(B_1+B_2)$ dan $N_{net}=G-B$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung luas bersih ($N_{net}$) puncak tunggal beserta ketidakpastiannya. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$n$: jumlah kanal ROI; $m$: lebar kanal latar kiri/kanan; $\sigma_{N_{net}}=\sqrt{G+\left(\frac{n}{2m}\right)^2(B_1+B_2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan metode trapesium Covell untuk puncak terpisah dan non-linear least squares (Gaussian + tail) untuk doublet [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $G=1200$, $n=10$, $m=5$, $B_1=90$, $B_2=110$, maka $B=\frac{10}{10}(200)=200$, $N_{net}=1000$, dan $\sigma=\sqrt{1200+200}=37,4$ cacahan. Latihan: hitung ketidakpastian relatif $N_{net}$; jawaban: $3,74\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekonvolusi Bayesian lanjut.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung perhitungan aktivitas di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan propagasi ketidakpastian kanal latar belakang.</p>
  </details>
  <details>
  <summary><h3>E. Pencocokan Pustaka Isotop dan Deteksi Artefak Sum/Escape</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kandidat nuklida dengan memeriksa seluruh garis emisi utama dan rasio intensitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Isotop valid harus menampilkan garis gamma berintensitas tinggi sesuai probabilitas emisi ($I_\gamma$) setelah dikoreksi efisiensi detektor [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memverifikasi kandidat nuklida dengan memeriksa seluruh garis emisi utama dan rasio intensitasnya. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensitas: $(N_1/\varepsilon_1)/(N_2/\varepsilon_2)\approx I_{\gamma 1}/I_{\gamma 2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kandidat $^{60}$Co atau $^{152}$Eu dengan minimal dua garis signifikan sebelum menyatakan keberadaan isotop [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $^{60}$Co ($I_{1173}=99,85\%$, $I_{1332}=99,98\%$), rasio $(N_{1173}/\varepsilon_{1173})/(N_{1332}/\varepsilon_{1332})$ wajib mendekati 1,00. Latihan: mengapa keberadaan satu puncak 1173 keV tanpa 1332 keV harus ditolak?; jawaban: bertentangan dengan rasio percabangan $^{60}$Co.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi gamma nuklir laboratorium.</p>
  <h4>Keterkaitan</h4><p>Protokol verifikasi hasil akhir Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pencocokan otomatis perangkat lunak tanpa tinjauan manual fisika.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Pengukuran Kuantitatif Aktivitas dan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Menentukan aktivitas absolut (Bq) dengan koreksi efisiensi, summing, dan atenuasi diri.</p>
  <details>
  <summary><h3>A. Kurva Efisiensi Puncak Penuh ($\varepsilon_p(E)$)</h3></summary>
  <p><strong>Catatan:</strong> Membangun model log-log efisiensi photopeak terhadap energi gamma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada energi $>150$ keV, $\ln\varepsilon_p$ mendekati fungsi polinomial $\ln E$ dengan penurunan tajam di energi rendah akibat atenuasi jendela [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membangun model log-log efisiensi photopeak terhadap energi gamma. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_p(E)=\frac{N_{net}}{A\cdot I_\gamma\cdot t_{live}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur sumber kalibrasi bersertifikat pada geometri persis sama dengan sampel uji [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sumber $^{137}$Cs $A=37$ kBq ($I_\gamma=0,851$) menghasilkan $N_{net}=31.487$ dalam $t_{live}=100$ s, maka $\varepsilon_p=31.487/(37.000\times 0,851\times 100)=0,010$ (1,0%). Latihan: hitung $N_{net}$ harapan dalam 500 s; jawaban: $157.435$ cacahan.</p>
  <h4>Batas Cakupan</h4><p>Valid hanya untuk geometri sumber-detektor identik.</p>
  <h4>Keterkaitan</h4><p>Dasar penentuan aktivitas sampel tak dikenal.</p>
  <h4>Kesalahan umum</h4><p>Memakai kurva efisiensi jarak 10 cm untuk sampel yang menempel langsung di tutup detektor.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi True Coincidence Summing (TCS)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kehilangan/penambahan puncak akibat emisi kaskade serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada geometri dekat ($<5$ cm), dua foton kaskade yang mengenai detektor bersamaan mengurangi puncak individu sebesar faktor $(1-\varepsilon_t)$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memperbaiki kehilangan/penambahan puncak akibat emisi kaskade serentak. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{sum}=1/(1-\varepsilon_t)$ untuk kehilangan dua foton (summing-out).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur sampel pada jarak dekat dan jauh (15 cm) untuk membuktikan apakah koreksi TCS signifikan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk isotop kaskade sederhana dengan efisiensi total $\varepsilon_t=0,15$, faktor koreksi summing-out $\approx 1/(1-0,15)=1,176$ (+17,6%). Latihan: berapa kesalahan bila efek ini diabaikan?; jawaban: aktivitas terbaca terlalu rendah 15%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan Monte Carlo penuh diserahkan ke perangkat lunak khusus.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali efisiensi $^{60}$Co atau $^{134}$Cs pada geometri dekat.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi HPGe dengan $^{60}$Co di tutup detektor lalu menerapkannya ke $^{137}$Cs tanpa koreksi TCS.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Atenuasi Diri Sampel (Self-Absorption)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor koreksi $F_{sa}$ ketika sampel berdensitas besar menyerap gamma sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk geometri silinder seragam, $F_{sa}=\frac{1-e^{-\mu x}}{\mu x}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung faktor koreksi $F_{sa}$ ketika sampel berdensitas besar menyerap gamma sendiri. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu$: koefisien atenuasi linier matriks sampel; $x$: tebal efektif sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi faktor koreksi untuk sampel air, tanah, atau logam pada energi rendah (60 keV) vs tinggi (1332 keV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tanah $\mu=0,4$ cm$^{-1}$ pada 60 keV dan tebal 5 cm ($\mu x=2,0$), $F_{sa}=(1-e^{-2})/2=0,432$ (efisiensi turun menjadi 43%). Latihan: berapa $F_{sa}$ jika $\mu x=0,1$?; jawaban: $0,952$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi berkas sejajar orde pertama.</p>
  <h4>Keterkaitan</h4><p>Penting untuk sampel lingkungan dan geologi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalibrasi air untuk mengukur sampel logam atau semen padat pada 60 keV.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Peluruhan Selama Pengukuran dan Penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan aktivitas saat waktu paruh sebanding dengan durasi akuisisi atau tunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Aktivitas rata-rata selama waktu ukur $T_c$ dikoreksi oleh faktor $\frac{\lambda T_c}{1-e^{-\lambda T_c}}$ dan waktu tunda $e^{\lambda t_d}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyesuaikan aktivitas saat waktu paruh sebanding dengan durasi akuisisi atau tunda. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda=\ln 2/T_{1/2}$; $t_d$: waktu tunda dari titik referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung aktivitas pada waktu referensi $t=0$ dari cacahan yang diambil beberapa waktu paruh kemudian [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $^{18}$F ($T_{1/2}=109,8$ menit) diukur selama $T_c=60$ menit, $\lambda T_c=0,379$, sehingga faktor koreksi peluruhan selama ukur $=0,379/(1-e^{-0,379})=1,202$. Latihan: hitung faktor tunda bila $t_d=T_{1/2}$; jawaban: $2,000$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada peluruhan tunggal tanpa pertumbuhan anak luruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari pelaporan standar di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peluruhan selama akuisisi saat mengukur isotop berumur pendek.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Ketidakpastian Lengkap (ISO GUM)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan semua sumber ketidakpastian ke satu nilai standar gabungan $u_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>$u_c/A=\sqrt{(\sigma_N/N)^2+(u_\varepsilon/\varepsilon)^2+(u_{I_\gamma}/I_\gamma)^2+(u_m/m)^2}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menggabungkan semua sumber ketidakpastian ke satu nilai standar gabungan $u_c$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$U=k\cdot u_c$ dengan faktor cakupan $k=2$ (~95% tingkat kepercayaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel komponen tipe A (statistik) dan tipe B (sertifikat efisiensi, massa, probabilitas emisi) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sigma_N/N=2,0\%$, $u_\varepsilon/\varepsilon=3,0\%$, $u_{I_\gamma}/I_\gamma=0,5\%$, $u_m/m=0,2\%$, maka $u_c/A=\sqrt{4+9+0,25+0,04}=3,65\%$ dan $U(k=2)=7,3\%$. Latihan: komponen mana yang paling dominan untuk diperbaiki?; jawaban: ketidakpastian efisiensi ($3,0\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan variabel masukan tidak berkorelasi.</p>
  <h4>Keterkaitan</h4><p>Menutup prosedur pengukuran kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya ketidakpastian statistik $\sqrt{N}$ tanpa komponen efisiensi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Kalibrasi, Kontrol Kualitas, dan Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Protokol pemeliharaan jangka panjang GM, sintilator, dan HPGe.</p>
  <details>
  <summary><h3>A. Grafik Kendali (Control Chart) Energi dan Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pergeseran sistem sebelum kualitas data eksperimen terganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Catat posisi kanal puncak, FWHM, dan luas bersih harian pada grafik kendali dengan batas peringatan $\pm 2\sigma$ dan aksi $\pm 3\sigma$ [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mendeteksi pergeseran sistem sebelum kualitas data eksperimen terganggu. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator: centroid (keV), FWHM (keV), rasio P/C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pengecekan 5 menit harian dengan sumber cek lemah ($^{137}$Cs atau $^{60}$Co) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika FWHM referensi 1332 keV adalah 1,85 keV ($\sigma=0,04$ keV), batas peringatan di 1,93 keV dan aksi di 1,97 keV. Latihan: jika FWHM mencapai 2,15 keV, tindakan apa yang diambil?; jawaban: hentikan akuisisi, cek pulser, HV, PZ, dan suhu LN$_2$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada QA rutin laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas pengukuran Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa FWHM hanya setahun sekali.</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi Gain Digital untuk Spektrometer Sintilasi</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi drift suhu NaI(Tl) dan PMT secara waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pengontrol gain memantau puncak referensi tetap (mis. $^{40}$K 1461 keV atau LED pulser) dan menyesuaikan HV/gain digital otomatis [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengoreksi drift suhu NaI(Tl) dan PMT secara waktu nyata. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta G_{corr}=-\Delta G_{drift}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur jendela stabilisasi sekitar puncak acuan dan uji respons terhadap perubahan suhu ruang $10\,^\circ$C [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa stabilisasi, drift $-0,3\%$/$^\circ$C pada $10\,^\circ$C menggeser puncak 662 keV sebesar $-19,9$ keV; stabilisasi digital menekannya di bawah $\pm 1$ keV. Latihan: mengapa LED referensi perlu dikontrol suhunya juga?; jawaban: agar drift LED tidak disalahartikan sebagai drift detektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak diperlukan pada HPGe yang sangat stabil.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kelemahan suhu Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan stabilisasi gain berjalan saat puncak acuan tidak ada.</p>
  </details>
  <details>
  <summary><h3>C. Diagnostik Pulser dan Pemetaan Sumber Derau</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan derau akibat getaran mekanik (mikrofonik), kapasitansi, dan kebocoran HV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Puncak pulser berbentuk ganda atau berekor menandakan gangguan 50/60 Hz atau loop tanah (ground loop) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memisahkan derau akibat getaran mekanik (mikrofonik), kapasitansi, dan kebocoran HV. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ground loop: dua jalur pentanahan berbeda potensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan star-grounding satu titik dan tes efek mengetuk pelan meja detektor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penghilangan ground loop dapat menurunkan $FWHM_{elec}$ HPGe dari 2,1 keV menjadi 1,1 keV. Latihan: gejala apa yang paling khas dari gangguan mikrofonik akibat pendingin?; jawaban: pelebaran acak atau puncak satelit di sisi puncak pulser.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada troubleshooting perangkat keras lab.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kristal germanium sebelum memeriksa kabel koaksial dan pentanahan.</p>
  </details>
  <details>
  <summary><h3>D. Pengecekan Latar Belakang Periodik dan Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Memantau kestabilan spektrum latar kosong untuk mendeteksi kontaminasi detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latar ruang normal didominasi $^{40}$K (1460,8 keV), rantai $^{238}$U/$^{232}$Th, dan puncak anihilasi 511 keV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memantau kestabilan spektrum latar kosong untuk mendeteksi kontaminasi detektor. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi ukur latar panjang: 24–72 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan spektrum latar tahunan untuk mendeteksi masuknya radon ($^{214}$Bi 609 keV) atau residu sampel [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan mendadak garis 609,3 keV ($^{214}$Bi) tanpa perubahan garis 1460,8 keV ($^{40}$K) umumnya menandakan fluktuasi gas radon di ruang detektor. Latihan: bagaimana menekan fluktuasi radon di dalam perisai timbal?; jawaban: alirkan gas nitrogen kering bertekanan sedikit positif ke dalam rongga perisai.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada ruang spektrometri gamma.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan batas deteksi MDA Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sampel kuat langsung di atas tutup detektor tanpa pelindung plastik.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Kalibrasi, Ketertelusuran, dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi standar audit laboratorium dan protokol keselamatan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap kurva kalibrasi wajib mencantumkan nomor sertifikat sumber, tanggal referensi, ketidakpastian, dan geometri [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memenuhi standar audit laboratorium dan protokol keselamatan radiasi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip ALARA: waktu, jarak, dan perisai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan salinan log LN$_2$, grafik kendali, dan laporan ketidakpastian pada repositori laboratorium [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Hukum kuadrat terbalik menurunkan laju paparan $4\times$ saat jarak digandakan dari 10 cm ke 20 cm. Latihan: berapa penurunan bila jarak naik dari 5 cm ke 25 cm?; jawaban: $25\times$ lebih rendah.</p>
  <h4>Batas Cakupan</h4><p>Batas edukasi keselamatan lab fisika.</p>
  <h4>Keterkaitan</h4><p>Syarat kelengkapan operasional Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghapus berkas kalibrasi lama sebelum selesai membandingkan tren drift.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Perancangan Sistem Deteksi</h2></summary>
<p><strong>Catatan:</strong> Integrasi teori dan praktik dalam empat arsitektur detektor nyata.</p>
  <details>
  <summary><h3>A. Sistem Pemantauan Area dengan Tabung GM Terkompensasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang pencacah kontinu sederhana dengan alarm laju cacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih tabung GM halogen berdinding tipis berfilter energi untuk meratakan respons gamma di atas 80 keV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang pencacah kontinu sederhana dengan alarm laju cacah. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Target: laju latar 0,2–0,5 cps, alarm di 5 cps.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan interval integrasi waktu ($\tau_{int}$) agar alarm tidak sering memicu positif palsu [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada latar 0,5 cps dan $\tau_{int}=10$ s, rata-rata cacahan $5\pm 2,24$; ambang 5 cps (50 cacahan) berjarak $>20\sigma$ sehingga positif palsu praktis nol. Latihan: mengapa filter timah-tembaga dipasang pada GM area?; jawaban: meratakan lonjakan respons berlebih di sekitar 50–100 keV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi proteksi radiasi medis.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Memasang alarm langsung tanpa perataan statistik.</p>
  </details>
  <details>
  <summary><h3>B. Spektrometer Gamma Portabel CsI(Tl) + SiPM</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem ringkas baterai 5 V untuk identifikasi isotop lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Padukan kristal CsI(Tl) 1x1 inci, larik SiPM dengan kompensasi suhu, dan DSP FPGA kompak [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang sistem ringkas baterai 5 V untuk identifikasi isotop lapangan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi target: $\le 7\%$ pada 662 keV; daya $<1,5$ W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas baterai minimum untuk operasi 8 jam kontinu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konsumsi daya 1,2 W dan tegangan 5 V ($I=0,24$ A), operasi 8 jam membutuhkan $1,92$ Ah (pilih paket 2,5 Ah untuk margin). Latihan: mengapa CsI(Tl) dipilih dibanding HPGe untuk misi portabel?; jawaban: tidak butuh kriogenik dan tahan guncangan mekanik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan sistem tingkat blok.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6 dan 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kompensasi suhu SiPM pada penggunaan luar ruang.</p>
  </details>
  <details>
  <summary><h3>C. Stasiun Spektrometri Gamma Lingkungan HPGe Perisai Rendah-Latar</h3></summary>
  <p><strong>Catatan:</strong> Merancang bilik ukur sampel tanah/air beresolusi tinggi dengan MDA sub-Bq/kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan HPGe efisiensi relatif 40%, perisai timbal 10 cm berlapis Sn/Cu, dan pembersihan gas N$_2$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang bilik ukur sampel tanah/air beresolusi tinggi dengan MDA sub-Bq/kg. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Target: MDA $^{137}$Cs $<0,5$ Bq/kg untuk massa 1 kg waktu ukur 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pengurangan latar belakang perisai 10 cm vs tanpa perisai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $t=86.400$ s, $\varepsilon=0,015$, $I_\gamma=0,85$, dan latar $B=200$ cacahan ($L_D=68,5$), $MDA=68,5/(0,015\times 0,85\times 86.400)=0,062$ Bq/kg. Latihan: berapa kali lipat $MDA$ turun jika waktu ukur naik $4\times$?; jawaban: kira-kira $2\times$ lebih rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengambilan sampel geologi lapangan.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 11, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih timbal biasa tercemar $^{210}$Pb untuk perisai dalam.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Koinsidensi Anti-Compton HPGe + NaI(Tl)</h3></summary>
  <p><strong>Catatan:</strong> Menekan kontinum Compton hingga 5–10 kali menggunakan perisai aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Foton Compton yang lolos dari HPGe ditangkap cincin NaI(Tl) dan menghasilkan sinyal veto untuk membuang cacahan tidak lengkap [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menekan kontinum Compton hingga 5–10 kali menggunakan perisai aktif. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio P/C dapat meningkat dari 50:1 menjadi $>300:1$ pada $^{60}$Co.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel jendela waktu koinsidensi veto sekitar 100–200 ns agar tidak membuang photopeak asli [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila laju latar cincin NaI(Tl) 2000 cps dan jendela veto $\Delta t=200$ ns, kehilangan acak photopeak hanya $2000\times 2\times 10^{-7}=0,04\%$. Latihan: apa efek jika foton gamma kaskade masuk simultan ke HPGe dan NaI(Tl)?; jawaban: photopeak kaskade ikut ter-veto sebagian.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip veto elektronik dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sinyal veto dengan koreksi waktu mati.</p>
  </details>
  <details>
  <summary><h3>E. Rancangan Praktikum Terpadu Laboratorium Fisika Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rangkaian 4 modul eksperimen bertingkat untuk mahasiswa sarjana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Urutan: (1) Kurva plateau & waktu mati GM, (2) Kalibrasi energi & P/C NaI(Tl), (3) Resolusi HPGe vs NaI(Tl), (4) Aktivitas absolut & anggaran galat [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyusun rangkaian 4 modul eksperimen bertingkat untuk mahasiswa sarjana. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu per modul: 3 jam laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap modul menghasilkan metrik kuantitatif terukur beserta propagasi ketidakpastian [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Modul 1 memakai dua sumber beta rendah aktivitas ($<1$ kBq); Modul 3 membandingkan doublet 1173/1332 keV ($^{60}$Co) dan 122/136 keV ($^{57}$Co). Latihan: mengapa GM wajib dipelajari sebelum HPGe?; jawaban: membangun intuisi statistik Poisson dan waktu mati dengan biaya rendah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengajaran laboratorium fisika.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian praktikum buku ini.</p>
  <h4>Kesalahan umum</h4><p>Langsung meminta mahasiswa mengukur sampel tanpa kalibrasi energi dan waktu mati.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Batasan Disiplin, dan Perkembangan Detektor</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan detektor radiasi laboratorium dengan frontier fisika nuklir dan partikel.</p>
  <details>
  <summary><h3>A. Keterbatasan Fundamental Spektrometri Radiasi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas fisik dari faktor Fano, waktu kumpul muatan, dan noise termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Batas Fano di Ge membatasi resolusi energi di sekitar 0,1% (1 MeV), jauh di atas kalorimeter kriogenik mikro (0,01%) [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memetakan batas fisik dari faktor Fano, waktu kumpul muatan, dan noise termal. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas teoretis: $\Delta E/E\propto \sqrt{F\epsilon/E}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan energi per pembawa informasi: eV (semikonduktor) vs meV (kuasipartikel superkonduktor) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1 MeV, $FWHM_{stat}$ Ge $\approx 1,3$ keV dibanding mikrokalorimeter TES beresolusi $\approx 50$ eV pada sinar-X. Latihan: mengapa semikonduktor tetap mendominasi lab harian?; jawaban: biaya, efisiensi, dan kemudahan operasi 77 K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas fisika energi gamma nuklir.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke literatur riset lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan bit ADC melampaui 16-bit akan menembus batas Fano.</p>
  </details>
  <details>
  <summary><h3>B. Detektor Semikonduktor Suhu Ruang (CZT/CdTe)</h3></summary>
  <p><strong>Catatan:</strong> Menilai potensi kristal $Z$ tinggi berbandgap lebar (1,5 eV) tanpa pendinginan LN$_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>CdZnTe beroperasi di suhu ruang dengan efisiensi fotolistrik tinggi, tetapi mobilitas hole rendah menuntut koreksi bentuk pulsa atau anoda piksel [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menilai potensi kristal $Z$ tinggi berbandgap lebar (1,5 eV) tanpa pendinginan LN$_2$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu_h\tau_h\ll \mu_e\tau_e$ menyebabkan ekor energi rendah (hole tailing).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi fotolistrik CZT 5 mm pada 662 keV dibanding Si(Li) dan Ge [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio produk mobilitas-umur pada CZT tipikal: $\mu_e\tau_e\approx 10^{-2}$ cm$^2$/V vs $\mu_h\tau_h\approx 10^{-4}$ cm$^2$/V ($100\times$ lebih kecil). Latihan: bagaimana desain anoda Frisch-grid atau piksel kecil mengatasi tailing?; jawaban: sinyal didominasi oleh gerak elektron cepat di dekat anoda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencitraan tomografi CZT medis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan detektor Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CZT murah sudah menyamai resolusi 1,8 keV HPGe.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku Ini dalam Peta Akselerator dan Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan keterkaitan Buku 05 dengan Buku 04 (Kalorimeter) dan Buku 06 (Linac).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Detektor radiasi energi keV–MeV (GM, NaI(Tl), CsI(Tl), HPGe, Si(Li)) berbeda rezim dari kalorimeter energi GeV–TeV (Buku 04) dan sumber berkas (Buku 06) [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menegaskan keterkaitan Buku 05 dengan Buku 04 (Kalorimeter) dan Buku 06 (Linac). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi keV–MeV vs energi GeV–TeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan overlap terkendali agar tidak mengulang topik pencitraan medis (bidang 05) atau desain magnet akselerator [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>HPGe memiliki resolusi $0,15\%$ pada 1 MeV, sedangkan kalorimeter hadron memiliki resolusi $50\%/\sqrt{E}$ pada energi GeV. Latihan: sebutkan satu perbedaan fisik utama pengukuran radiasi vs kalorimeter energi tinggi; jawaban: detektor radiasi menjaga penyerapan tunggal dalam volume kecil tanpa membentuk shower hadronik masif.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas antar-buku dalam seri Fisika Nuklir dan Partikel.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan makro seri buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah detektor radiasi lab dengan detektor vertex LHC.</p>
  </details>
  <details>
  <summary><h3>D. Arah Riset: Spektroskopi Digital Cerdas dan Pemisahan Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mengenal peran pembelajaran mesin dalam pengenalan isotop cepat pada spektrum berderau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Model jaringan saraf ringan membantu identifikasi cepat spektrum NaI(Tl) beresolusi rendah, tetapi tetap wajib divalidasi dengan fisika garis gamma [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengenal peran pembelajaran mesin dalam pengenalan isotop cepat pada spektrum berderau. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi: presisi, recall, dan laju alarm palsu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pencocokan pustaka klasik ROI vs klasifikasi spektral berbantuan algoritma pada waktu ukur sangat singkat (5 s) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada waktu ukur 5 s dengan total hanya 200 cacahan, metode klasik sering gagal memisahkan puncak dari fluktuasi Poisson; model berbasis fitur seluruh spektrum meningkatkan akurasi klasifikasi namun rawan salah bila isotop belum terlatih. Latihan: mengapa validasi fisik wajib dipertahankan?; jawaban: menghindari prediksi spekulatif akibat pergeseran gain.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan konseptual, bukan tutorial pemrograman ML.</p>
  <h4>Keterkaitan</h4><p>Penutup wawasan modern.</p>
  <h4>Kesalahan umum</h4><p>Memercayai keluaran algoritma kotak hitam tanpa memeriksa spektrum mentah.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Peta Jalan Pembelajaran Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kompetensi inti detektor radiasi dan referensi studi lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menguasai pemilihan, pengoperasian, kalibrasi, serta analisis spektrum GM, NaI(Tl), CsI(Tl), HPGe, dan Si(Li) secara kuantitatif [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merangkum kompetensi inti detektor radiasi dan referensi studi lanjutan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kompetensi: interaksi, statistik, perangkat keras, kalibrasi, QA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk edisi lengkap Knoll [S1] untuk instrumen mendalam dan Grupen & Shwartz [S2] untuk detektor fisika partikel lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji mandiri akhir: diberikan sampel tak dikenal berenergi 122, 662, 1173, dan 1332 keV, pembaca mampu merancang strategi ukur (HPGe), koreksi waktu mati ($<15\%$), kalibrasi efisiensi, dan anggaran ketidakpastian ($k=2$). Latihan: sebutkan tiga hal utama sebelum menyalakan detektor radiasi baru; jawaban: periksa tegangan operasi/interlock, kondisi jendela/lingkungan, dan lakukan uji latar.</p>
  <h4>Batas Cakupan</h4><p>Penutup buku tanpa topik baru.</p>
  <h4>Keterkaitan</h4><p>Selesai.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan catatan keselamatan dasar ketika beralih ke fasilitas riset nyata.</p>
  </details>
</details>
