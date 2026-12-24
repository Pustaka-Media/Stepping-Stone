<h1>Kendali Cerdas dan Nonlinier: Fuzzy, Adaptif, dan Prediktif</h1>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &mdash; Cabang 02: Kontrol Mekatronika dan Robotika &mdash; Rumpun: Teori Sistem Kendali &mdash; Blueprint Buku 80 (ID #161).</p>
<p><strong>Sasaran Pembaca &amp; Prasyarat:</strong> Mahasiswa tingkat akhir, insinyur mekatronika, dan peneliti sistem kendali yang telah menguasai pemodelan ruang keadaan, aljabar linear, kestabilan linear (Buku 75&ndash;79), serta kalkulus diferensial dasar.</p>
<p><strong>Ringkasan Cakupan:</strong> Blueprint ini menyusun kerangka buku 18 bab (92 subbab) yang menjembatani teori kendali nonlinier klasik (bidang fasa, Lyapunov, linearisasi umpan balik, mode luncur), kendali logika fuzzy (Mamdani dan Takagi&ndash;Sugeno), kendali adaptif (Least Squares Rekursif, MRAC, Gain Scheduling, STR, dan modifikasi ketahanan), kendali prediktif model (MPC linear berbatas, QP, kelayakan rekursif, komputasi waktu nyata), hingga integrasi jaringan saraf tiruan dan empat studi kasus rekayasa terpadu.</p>

<details>
<summary><h2>Daftar Bab Buku 80</h2></summary>
<ol>
  <li>Bab 1: Pengantar Sistem Nonlinier dan Perbedaannya dari Sistem Linear (5 subbab)</li>
  <li>Bab 2: Analisis Bidang Fasa (Phase Plane) untuk Sistem Orde-2 (5 subbab)</li>
  <li>Bab 3: Teori Kestabilan Lyapunov untuk Sistem Nonlinier (5 subbab)</li>
  <li>Bab 4: Linearisasi Umpan Balik (Feedback Linearization) Dasar (5 subbab)</li>
  <li>Bab 5: Kendali Mode Luncur (Sliding Mode Control) Pengantar (5 subbab)</li>
  <li>Bab 6: Himpunan Fuzzy, Fungsi Keanggotaan, dan Operasi Logika (5 subbab)</li>
  <li>Bab 7: Arsitektur Kendali Fuzzy Mamdani (Fuzzifikasi hingga Defuzzifikasi) (5 subbab)</li>
  <li>Bab 8: Model dan Kendali Fuzzy Takagi–Sugeno (TS) (5 subbab)</li>
  <li>Bab 9: Perancangan, Penyetelan, dan Batasan Pengendali Fuzzy (5 subbab)</li>
  <li>Bab 10: Estimasi Parameter Waktu Nyata (Least Squares Rekursif) (5 subbab)</li>
  <li>Bab 11: Kendali Adaptif Acuan Model (MRAC) dan Aturan MIT (5 subbab)</li>
  <li>Bab 12: Self-Tuning Regulator (STR) dan Gain Scheduling (5 subbab)</li>
  <li>Bab 13: Kestabilan, Ketahanan, dan Batas Implementasi Kendali Adaptif (5 subbab)</li>
  <li>Bab 14: Konsep Dasar Kendali Prediktif Model (MPC) dan Receding Horizon (5 subbab)</li>
  <li>Bab 15: Formulasi Optimasi MPC Linear Tanpa dan Dengan Kendala (5 subbab)</li>
  <li>Bab 16: Penyetelan, Kestabilan, dan Komputasi MPC Waktu Nyata (5 subbab)</li>
  <li>Bab 17: Pengantar Kendali Berbasis Jaringan Saraf Tiruan dan Pemilihan Arsitektur (5 subbab)</li>
  <li>Bab 18: Studi Kasus Terpadu dan Arah Riset Terbuka Kendali Cerdas (7 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
  <li>Khalil, H. K. (2002). <em>Nonlinear Systems</em> (3rd ed.). Prentice Hall / Pearson. ISBN-13: 978-0130673893. URL: https://www.hassankhalil.net/NonlinearSystems/index.html</li>
  <li>Slotine, J.-J. E., &amp; Li, W. (1991). <em>Applied Nonlinear Control</em>. Prentice Hall. ISBN-13: 978-0130408907.</li>
  <li>Mamdani, E. H., &amp; Assilian, S. (1975). An Experiment in Linguistic Synthesis with a Fuzzy Logic Controller. <em>International Journal of Man-Machine Studies</em>, 7(1), 1&ndash;13. DOI: https://doi.org/10.1016/S0020-7373(75)80002-2</li>
  <li>Takagi, T., &amp; Sugeno, M. (1985). Fuzzy Identification of Systems and Its Applications to Modeling and Control. <em>IEEE Transactions on Systems, Man, and Cybernetics</em>, SMC-15(1), 116&ndash;132. DOI: https://doi.org/10.1109/TSMC.1985.6313399</li>
  <li>&Aring;str&ouml;m, K. J., &amp; Wittenmark, B. (2008). <em>Adaptive Control</em> (2nd rev. Dover ed., reprint of 1995 ed.). Dover Publications. ISBN-13: 978-0486462783. URL: https://store.doverpublications.com/products/9780486462783</li>
  <li>Rawlings, J. B., Mayne, D. Q., &amp; Diehl, M. M. (2017/2020). <em>Model Predictive Control: Theory, Computation, and Design</em> (2nd ed.). Nob Hill Publishing. ISBN-13: 978-0975937730 / 978-0975937754. URL: https://sites.engineering.ucsb.edu/~jbraw/mpc/</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Pengantar Sistem Nonlinier dan Perbedaannya dari Sistem Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan fenomena khas sistem fisik nonlinier (titik setimbang jamak, limit cycle, waktu lolos berhingga, dan saturasi aktuator) serta alasan teori linear gagal memprediksinya.</p>
  <details>
  <summary><h3>A. Karakteristik Dasar dan Pelanggaran Prinsip Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara matematis dan fisik mengapa superposisi tidak berlaku pada plant mekanis nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kegagalan prinsip superposisi pada model nonlinier orde-1 dan orde-2 secara numerik.</p>
  <h4>Poin bahasan</h4><ul><li>Uji homogenitas f(αu) ≠ αf(u) dan aditivitas f(u_1 + u_2) ≠ f(u_1) + f(u_2).</li><li>Sumber nonlinieritas mekanis: gaya pegas kubik, redaman kuadratik, gesekan Coulomb, dan gravitasi sin(θ).</li><li>Perbandingan respons terhadap masukan kecil vs masukan besar.</li><li>Kedudukan Buku 80 terhadap analisis linear di Buku 75 dan LQR di Buku 78.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem f(x, u); prinsip superposisi; homogenitas; aditivitas; nonlinieritas keras (hard) vs lunak (soft).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji linearitas: (1) hitung y_1 = T[u_1], y_2 = T[u_2]; (2) hitung y_12 = T[u_1 + u_2]; (3) bandingkan dengan y_1 + y_2; (4) jika residu ||y_12 − (y_1 + y_2)|| &gt; 0, sistem nonlinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pegas pengeras (hardening spring) F(x) = 10x + 2x^3 (N, x dalam m), pada x_1 = 1 m diperoleh F(1) = 12 N dan x_2 = 2 m diperoleh F(2) = 36 N. Jika linear seharusnya F(1 + 2) = 12 + 36 = 48 N, tetapi kenyataannya F(3) = 10(3) + 2(27) = 84 N (selisih +36 N). Latihan: uji aditivitas untuk gaya hambat aerodinamika F_d(v) = 0,5 v|v| pada v_1 = 2 m/s dan v_2 = 3 m/s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi sifat nonlinier statis dan dinamis dasar; analisis stabilitas Lyapunov dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fondasi pemodelan ruang keadaan pada Buku 75 menuju sistem nonlinier. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 1; Khalil (2002), Nonlinear Systems (ed. 3), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap respon yang mulus pada amplitudo kecil pasti tetap linear saat amplitudo masukan digandakan.</p>
  </details>
  <details>
  <summary><h3>B. Titik Setimbang Jamak (Multiple Equilibria)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sistem nonlinier dapat memiliki lebih dari satu titik kesetimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan seluruh titik setimbang sistem nonlinier dan mengelompokkannya berdasarkan sifat fisik lokal.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi titik setimbang f(x*, 0) = 0.</li><li>Contoh pendulum sederhana dengan tak hingga banyak titik setimbang (kπ, 0).</li><li>Contoh bistable mechanical latch / pegas Duffing pelunak.</li><li>Implikasi terhadap pemilihan titik operasi dan strategi kendali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik setimbang x*; sistem otonom x' = f(x); kestabilan lokal vs global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) setel x' = 0 dan u = 0; (2) selesaikan seluruh akar riil persamaan aljabar/trigonometri; (3) periksa matriks Jacobian J(x*) = ∂f/∂x|_{x*}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem Duffing tanpa redaman x'' − 4x + x^3 = 0 memiliki titik setimbang saat −4x + x^3 = x(x^2 − 4) = 0, yaitu x* ∈ {−2, 0, +2} dengan kecepatan 0. Jacobian pada x = 0 memiliki nilai eigen ±2 (pelana/tidak stabil), sedangkan pada x = ±2 memiliki nilai eigen ±j√8 ≈ ±j2,828 (pusat stabil lokal). Latihan: cari seluruh titik setimbang sistem x' = x(x − 1)(x − 3) dan tentukan kestabilan lokalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis bifurkasi parameter kontinu lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan potret fasa pada Bab 2. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 1 &amp; 2; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil solusi trivial x* = 0 dan melewatkan titik setimbang non-nol.</p>
  </details>
  <details>
  <summary><h3>C. Limit Cycle (Osilasi Mandiri) dan Resonansi Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan osilasi periodik terisolasi yang tidak bergantung pada kondisi awal (limit cycle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan limit cycle stabil, tidak stabil, dan semi-stabil serta menghitung amplitudo osilasi sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan osilasi linear (bergantung kondisi awal) vs limit cycle nonlinier.</li><li>Osilator Van der Pol sebagai model kanonik redaman nonlinier.</li><li>Limit cycle pada sistem kendali akibat gesekan kering (stick-slip) atau relai.</li><li>Fenomena jump resonance dan subharmonik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Limit cycle; osilator Van der Pol: x'' − μ(1 − x^2)x' + x = 0, μ &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis energi/aproksimasi amplitudo: untuk Van der Pol dengan μ kecil (0 &lt; μ ≪ 1), amplitudo limit cycle stasioner mendekati A ≈ 2 dengan frekuensi ω ≈ 1 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Van der Pol dengan μ = 0,1, kondisi awal x(0) = 0,1 maupun x(0) = 4,0 sama-sama konvergen ke orbit periodik hampir sinusoidal beramplitudo A ≈ 2,0 dan periode T ≈ 2π ≈ 6,28 s. Jika x(0) = 0,1 (energi kecil), faktor (1 − x^2) &gt; 0 bertindak sebagai redaman negatif sehingga amplitudo membesar hingga mencapai A ≈ 2. Latihan: jelaskan arah perubahan energi saat |x| &gt; 1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada osilasi orde-2; analisis describing function frekuensi tinggi dibahas ringkas di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perilaku energi nonlinier ke potret fasa Bab 2C. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 2; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 1 &amp; 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan osilasi tak teredam linear (x'' + x = 0) dengan limit cycle stabil.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Lolos Berhingga (Finite Escape Time)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa solusi persamaan diferensial nonlinier dapat meledak ke tak hingga dalam waktu berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan ODE nonlinier sederhana secara analitik dan menghitung waktu lolos t_esc.</p>
  <h4>Poin bahasan</h4><ul><li>Batas pertumbuhan eksponensial linear vs superlinear.</li><li>Syarat Lipschitz lokal untuk keberadaan dan keunikan solusi.</li><li>Contoh klasik x' = x^2 dan dampaknya pada keselamatan sistem.</li><li>Pentingnya proteksi batas perangkat lunak (saturation/watchdog).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Finite escape time t_esc; konstanta Lipschitz L pada domain D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi pemisahan variabel: untuk x' = k x^2 dengan x(0) = x_0 &gt; 0, diperoleh x(t) = x_0 / (1 − k x_0 t), sehingga t_esc = 1 / (k x_0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem x' = 0,5 x^2 dengan x(0) = 2 memiliki solusi x(t) = 2 / (1 − t). Pada t = 0,5 s, x = 4; pada t = 0,9 s, x = 20; dan pada t_esc = 1/(0,5 × 2) = 1,0 s, keadaan menuju +∞ (berbeda dari sistem linear yang selalu terdefinisi untuk semua t ≥ 0). Latihan: hitung t_esc untuk x' = 2 x^2 dengan x(0) = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal teorema Picard–Lindelöf dirujuk ke Khalil Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menekankan perlunya pembuktian kestabilan global di Bab 3. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 3; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kestabilan lokal di sekitar x = 0 menjamin lintasan dari x(0) besar akan tetap terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Saturasi Aktuator, Deadzone, dan Histeresis pada Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tiga nonlinieritas keras (hard nonlinearities) paling umum pada perangkat mekanikal dan mekatronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi sepotong-sepotong untuk saturasi, deadzone, dan menghitung efek windup integrator.</p>
  <h4>Poin bahasan</h4><ul><li>Saturasi torsi/tegangan motor dan bahaya integrator windup.</li><li>Deadzone (zona mati) pada katup hidrolik dan celah roda gigi (backlash).</li><li>Histeresis pada aktuator piezoelektrik dan kopling elektromagnetik.</li><li>Kapan pendekatan linearisasi Jacobian gagal total pada nonlinieritas tak terdiferensialkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sat(u) = sign(u)·min(|u|, u_max); lebar deadzone δ; celah backlash 2b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemodelan: (1) ukur kurva masukan-keluaran statis naik dan turun; (2) pisahkan batas u_max, lebar δ, dan loop histeresis; (3) uji apakah f'(0) ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup proporsional memiliki deadzone δ = 0,5 V dan saturasi u_max = 10 V dengan gain slope k = 2,0 L/min/V di daerah aktif. Pada v = 0,3 V, debit Q = 0 L/min; pada v = 3,0 V, Q = 2,0(3,0 − 0,5) = 5,0 L/min; pada v = 12 V, Q tersaturasi di 2,0(10 − 0,5) = 19,0 L/min. Latihan: tentukan tegangan v yang diperlukan untuk menghasilkan debit Q = 8,0 L/min.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemodelan karakteristik keras; strategi anti-windup pada MPC ditangani melalui kendala eksplisit di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi perancangan pengendali cerdas di Bab 6–16. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 1 &amp; 5; Khalil (2002), Nonlinear Systems (ed. 3), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan deret Taylor (linearisasi) pada deadzone atau relai ideal yang tidak terdiferensialkan di nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Analisis Bidang Fasa (Phase Plane) untuk Sistem Orde-2</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan analisis grafis dan analitik lintasan sistem orde-2 otonom di bidang fasa (x_1, x_2), klasifikasi titik singular, dan metode deteksi limit cycle.</p>
  <details>
  <summary><h3>A. Konstruksi Potret Fasa dan Metode Isoklin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun potret fasa sistem orde-2 dengan memetakan kemiringan lintasan dx_2/dx_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persamaan isoklin dan menggambar arah lintasan di sekitar titik setimbang.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi lintasan fasa (trajectory) dan potret fasa (phase portrait).</li><li>Penurunan kemiringan dx_2/dx_1 = f_2(x_1, x_2) / f_1(x_1, x_2).</li><li>Kurva isoklin dengan kemiringan konstan m.</li><li>Arah waktu berdasarkan tanda x_1' = x_2 (ke kanan di setengah bidang atas).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Variabel fasa x_1 = x, x_2 = x'; kemiringan isoklin m = dx_2/dx_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis x_1' = x_2, x_2' = g(x_1, x_2); (2) bentuk dx_2/dx_1 = g(x_1, x_2)/x_2 = m; (3) plot kurva untuk m ∈ {0, ±1, ±2, ∞}; (4) gambar tanda panah lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem massa-pegas tanpa redaman x_1' = x_2, x_2' = −4x_1, persamaan isoklin adalah −4x_1/x_2 = m → x_2 = (−4/m)x_1. Untuk m = 0, garis isoklin adalah sumbu x_1 = 0 (lintasan memotong vertikal/horizontal di sumbu x_2); untuk m = −1, garis x_2 = 4x_1. Integrasi memberi elips 4x_1^2 + x_2^2 = C (dengan C = 16 saat x_1(0) = 2, x_2(0) = 0). Latihan: tentukan kemiringan lintasan di titik (1, 2).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem otonom orde-2 tanpa masukan eksternal berubah waktu.</p>
  <h4>Keterkaitan</h4><p>Menggunakan titik setimbang Bab 1B. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 2; Khalil (2002), Nonlinear Systems (ed. 3), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggambar panah lintasan ke kiri pada kuadran atas (x_2 &gt; 0), padahal x_1' = x_2 &gt; 0 selalu bergerak ke kanan.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Titik Singular Melalui Linearisasi Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan perilaku lokal di sekitar titik setimbang menggunakan nilai eigen matriks Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks Jacobian dan mengklasifikasikan titik singular menjadi node, fokus, pelana, atau pusat.</p>
  <h4>Poin bahasan</h4><ul><li>Ekspansi Taylor orde-1 di sekitar x*.</li><li>Klasifikasi berdasarkan nilai eigen λ_1, λ_2: stable/unstable node, focus, saddle, center.</li><li>Teorema Hartman–Grobman: keabsahan lokal pada titik hiperbolik (Re(λ) ≠ 0).</li><li>Kasus kritis (center / non-hiperbolik) di mana suku orde tinggi menentukan kestabilan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks Jacobian A = [∂f_i/∂x_j]_{x*}; determinan Δ = det(A); jejak τ = tr(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat 2D: (1) jika Δ &lt; 0 → saddle; (2) jika Δ &gt; 0 dan τ^2 − 4Δ &gt; 0 → node (stabil bila τ &lt; 0); (3) jika Δ &gt; 0 dan τ^2 − 4Δ &lt; 0 → focus (stabil bila τ &lt; 0) atau center (bila τ = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pendulum teredam θ'' + 0,5θ' + 9 sin(θ) = 0, pada θ* = 0 Jacobiannya A = [[0, 1], [−9, −0,5]] dengan τ = −0,5, Δ = 9, dan τ^2 − 4Δ = 0,25 − 36 = −35,75 &lt; 0 → fokus stabil (spiral masuk, ω_d ≈ 2,99 rad/s). Pada θ* = π, A = [[0, 1], [9, −0,5]] dengan Δ = −9 &lt; 0 → titik pelana (saddle, tidak stabil). Latihan: klasifikasikan titik setimbang x' = y, y' = −2x − 3y.</p>
  <h4>Batas Cakupan</h4><p>Tidak memprediksi struktur global jauh dari x*.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep nilai eigen dari Buku 75. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 2; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem nonlinier memiliki orbit periodik hanya karena linearisasi lokal menghasilkan nilai eigen imajiner murni (τ = 0).</p>
  </details>
  <details>
  <summary><h3>C. Teorema Poincaré–Bendixson dan Kriteria Bendixson</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kriteria analitik untuk membuktikan keberadaan atau ketiadaan limit cycle pada bidang fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan uji divergensi Bendixson untuk menyingkirkan kemungkinan limit cycle di suatu daerah.</p>
  <h4>Poin bahasan</h4><ul><li>Teorema Poincaré–Bendixson untuk daerah kompak tanpa titik setimbang.</li><li>Kriteria Bendixson (uji divergensi ∂f_1/∂x_1 + ∂f_2/∂x_2).</li><li>Contoh aplikasi pada osilator mekanis dan rangkaian RLC nonlinier.</li><li>Keterbatasan teorema pada dimensi n ≥ 3 (munculnya chaos).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Divergensi medan vektor div(f) = ∂f_1/∂x_1 + ∂f_2/∂x_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur Bendixson: hitung div(f) pada daerah terhubung sederhana D. Jika div(f) tidak pernah bernilai nol dan tidak berubah tanda di D, maka tidak ada orbit periodik tertutup (limit cycle) yang seluruhnya berada di dalam D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem x_1' = x_2, x_2' = −x_1 − (1 + x_1^2)x_2, divergensinya adalah div(f) = 0 + [−(1 + x_1^2)] = −(1 + x_1^2) ≤ −1 &lt; 0 di seluruh R^2. Karena bertanda negatif tegas di mana-mana, menurut Kriteria Bendixson tidak mungkin ada limit cycle di bidang fasa. Latihan: uji keberadaan limit cycle pada osilator Van der Pol (div(f) = μ(1 − x_1^2)) dan tunjukkan mengapa kriteria tidak dapat menyingkirkannya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem planar (orde-2).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hasil simulasi limit cycle dari Bab 1C. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 2; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan bahwa perubahan tanda div(f) otomatis membuktikan adanya limit cycle (itu hanya syarat perlu, bukan cukup).</p>
  </details>
  <details>
  <summary><h3>D. Separatrix dan Domain of Attraction (Daerah Tarik)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas wilayah kondisi awal yang berhasil konvergen ke titik setimbang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan daerah tarik lokal pendulum menggunakan kurva separatrix energi.</p>
  <h4>Poin bahasan</h4><ul><li>Pengertian separatrix pada titik pelana (saddle).</li><li>Domain of attraction (ROA) untuk titik setimbang stabil lokal.</li><li>Estimasi konservatif ROA menggunakan kontur energi mekanik.</li><li>Pentingnya margin energi terhadap gangguan impulsif pada mesin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan tarik R_A = {x_0 : lim_{t→∞} φ(t, x_0) = x*}; energi total E(θ, θ').</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi energi pendulum: (1) hitung energi pada puncak tak stabil E_s = mgl(1 − cos π) = 2mgl; (2) semua kondisi awal dengan E(θ_0, ω_0) &lt; 2mgl dan |θ_0| &lt; π tetap terperangkap di lembah stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendulum dengan m = 1 kg, l = 1 m, g = 9,81 m/s^2 memiliki E_s = 2(9,81) = 19,62 J. Bila pendulum dilepas dari θ_0 = 0 dengan kecepatan awal ω_0 = 5 rad/s, energinya E = 0,5(1)(1^2)(5^2) = 12,5 J &lt; 19,62 J (masih terperangkap/berayun di sekitar 0). Jika ω_0 = 7 rad/s, E = 24,5 J &gt; 19,62 J (berputar terus melewati puncak). Latihan: hitung ω_0 kritis maksimum agar pendulum tidak terbalik.</p>
  <h4>Batas Cakupan</h4><p>Analisis berbasis energi eksak hanya berlaku untuk sistem konservatif/teredam sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju fungsi Lyapunov pada Bab 3. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 2; Khalil (2002), Nonlinear Systems (ed. 3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menentukan batas operasi hanya dari posisi sudut |θ_0| &lt; π tanpa memperhitungkan energi kinetik kecepatan awal.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Describing Function untuk Prediksi Limit Cycle</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aproksimasi harmonik pertama untuk menganalisis loop tertutup berisi nonlinieritas ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi deskripsi elemen saturasi dan mencari titik potong dengan kurva Nyquist G(jω).</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi filter lolos rendah (low-pass filtering) pada plant linear G(s).</li><li>Definisi describing function N(A) = Y_1 / A.</li><li>Persamaan keseimbangan harmonik 1 + N(A)G(jω) = 0.</li><li>Cara membaca plot Nyquist G(jω) vs −1/N(A) untuk memprediksi amplitudo dan frekuensi limit cycle.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N(A) = (b_1 + ja_1)/A; kurva lokus kritis −1/N(A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk elemen relai ideal bermagnitudo M: N(A) = 4M / (πA) sehingga −1/N(A) = −πA / (4M) di sumbu riil negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan G(s) = 2 / [s(s + 1)^2] dihubungkan seri dengan relai ideal M = 1. Sudut fasa G(jω) = −90° − 2 arctan(ω) = −180° saat ω = 1 rad/s. Pada ω = 1 rad/s, |G(j1)| = 2 / [1 × (√2)^2] = 1,0 sehingga G(j1) = −1. Keseimbangan −1 = −πA/4 memberi prediksi amplitudo limit cycle A = 4/π ≈ 1,273 dan ω = 1 rad/s. Latihan: hitung amplitudo baru jika magnitudo relai dinaikkan menjadi M = 2.</p>
  <h4>Batas Cakupan</h4><p>Metode aproksimasi; tidak memberi jaminan matematis mutlak bila plant tidak memiliki sifat low-pass kuat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis waktu Bab 2A–D dengan pandangan domain frekuensi. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 5; Khalil (2002), Nonlinear Systems (ed. 3), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan describing function pada plant yang hanya memiliki derajat relatif 0 atau 1 tanpa menyaring harmonisa ke-3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teori Kestabilan Lyapunov untuk Sistem Nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan metode langsung Lyapunov sebagai tulang punggung pembuktian kestabilan global dan lokal sistem nonlinier, kendali adaptif, serta mode luncur.</p>
  <details>
  <summary><h3>A. Definisi Kestabilan Lyapunov, Asimtotik, dan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kestabilan dalam arti Lyapunov (margin ε-δ), kestabilan asimtotik, dan laju peluruhan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi sifat kestabilan solusi menggunakan ketidaksamaan norma.</p>
  <h4>Poin bahasan</h4><ul><li>Kestabilan Lyapunov (tetap dekat jika dimulai dekat).</li><li>Kestabilan asimtotik (konvergen ke x* saat t → ∞).</li><li>Kestabilan asimtotik global (GAS) dan kestabilan eksponensial.</li><li>Perbedaan sifat konvergen lokal vs global.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>||x(t)|| ≤ k ||x(0)|| e^(−αt) dengan k ≥ 1, α &gt; 0 (eksponensial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi definisi: (1) tetapkan bola target ε &gt; 0; (2) cari radius awal δ(ε) &gt; 0 sehingga ||x(0)|| &lt; δ ⇒ ||x(t)|| &lt; ε; (3) periksa limit t → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem x' = −3x memiliki solusi x(t) = x(0)e^(−3t), sehingga stabil eksponensial global dengan k = 1 dan α = 3 (waktu paruh ln(2)/3 ≈ 0,231 s). Sebaliknya, x' = −x^3 memiliki solusi x(t) = x(0)/√(1 + 2x(0)^2 t) yang stabil asimtotik global tetapi TIDAK eksponensial karena peluruhan hanya seorde 1/√t. Latihan: periksa apakah x' = −2x + 0,5x^2 stabil asimtotik global.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem otonom; sistem tak-otonom (time-varying) memerlukan lema Barbalat di Bab 3E.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa formal bagi seluruh pembuktian di Bab 5, 11, dan 13. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 4; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sistem stabil asimtotik otomatis memiliki laju konvergensi eksponensial.</p>
  </details>
  <details>
  <summary><h3>B. Metode Langsung Lyapunov dan Syarat Fungsi V(x)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat defenit positif fungsi kandidat Lyapunov V(x) dan turunan waktunya V'(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji suatu kandidat fungsi energi V(x) dan menghitung V'(x) = ∇V(x) f(x).</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi definit positif (PD), semidefinit positif (PSD), definit negatif (ND), semidefinit negatif (NSD).</li><li>Syarat radially unbounded: V(x) → ∞ saat ||x|| → ∞ untuk hasil global.</li><li>Interpretasi fisik V(x) sebagai energi mekanik total (kinetik + potensial).</li><li>Syarat cukup (bukan perlu) jika kandidat V(x) gagal membuktikan kestabilan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V: D → R, C^1; V(0) = 0, V(x) &gt; 0 ∀x ≠ 0; V'(x) = (∂V/∂x) f(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih kandidat V(x) &gt; 0; (2) periksa V(x) → ∞ saat ||x|| → ∞; (3) turunkan sepanjang lintasan V' = Σ (∂V/∂x_i) f_i(x); (4) jika V' &lt; 0 (ND) → stabil asimtotik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem x_1' = x_2 − x_1^3, x_2' = −x_1 − x_2, pilih kandidat V(x) = 0,5(x_1^2 + x_2^2). Fungsi ini definit positif dan radially unbounded. Turunannya V' = x_1(x_2 − x_1^3) + x_2(−x_1 − x_2) = −x_1^4 − x_2^2 &lt; 0 untuk semua (x_1, x_2) ≠ (0, 0). Dengan demikian titik asal stabil asimtotik global (GAS). Latihan: uji kandidat V(x) = 0,5(x_1^2 + x_2^2) pada sistem x_1' = −x_1 + x_2^2, x_2' = −x_2 − x_1 x_2.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kandidat V(x) untuk sistem tanpa energi fisik jelas memerlukan intuisi atau pendekatan sum-of-squares di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Meneruskan intuisi energi dari Bab 2D. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 3; Khalil (2002), Nonlinear Systems (ed. 3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem tidak stabil hanya karena satu kandidat fungsi Lyapunov tertentu menghasilkan V'(x) yang tidak definit negatif.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Invariansi LaSalle untuk V'(x) Semidefinit Negatif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kestabilan asimtotik ketika turunan Lyapunov V'(x) hanya bernilai ≤ 0 (seperti pada sistem mekanis berperedam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan himpunan E = {x : V'(x) = 0} dan himpunan invarian terbesar M ⊂ E.</p>
  <h4>Poin bahasan</h4><ul><li>Keterbatasan teorema dasar Lyapunov pada gaya gesek (hanya bergantung kecepatan).</li><li>Pernyataan Teorema LaSalle (global dan lokal).</li><li>Langkah mencari himpunan invarian terbesar M.</li><li>Contoh klasik pegas-massa-peredam nonlinier.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E = {x ∈ Ω : V'(x) = 0}; M = himpunan invarian terbesar di dalam E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tunjukkan V' ≤ 0; (2) bentuk himpunan E = {x : V'(x) = 0}; (3) substitusikan syarat di E kembali ke ODE x' = f(x) untuk mengecek apakah lintasan bisa bertahan di sana; (4) jika hanya x* yang bertahan → GAS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pegas pengeras berperedam x_1' = x_2, x_2' = −x_1 − x_1^3 − 2x_2, pilih energi total V = 0,5 x_1^2 + 0,25 x_1^4 + 0,5 x_2^2 (radially unbounded). Turunannya V' = x_1 x_2 + x_1^3 x_2 + x_2(−x_1 − x_1^3 − 2x_2) = −2x_2^2 ≤ 0 (hanya NSD). Himpunan E = {x : x_2 = 0}. Di dalam E, x_2' = 0 ⇒ −x_1 − x_1^3 = −x_1(1 + x_1^2) = 0 ⇒ x_1 = 0. Jadi M = {(0, 0)}, membuktikan GAS via LaSalle. Latihan: terapkan LaSalle pada pendulum teredam θ'' + bθ' + sin(θ) = 0 dengan b &gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem otonom (tidak bergantung waktu t secara eksplisit).</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap langsung Bab 3B. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 4; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada V' ≤ 0 dan lupa memeriksa apakah ada titik setimbang lain di dalam himpunan E.</p>
  </details>
  <details>
  <summary><h3>D. Metode Tidak Langsung Lyapunov dan Persamaan Lyapunov</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kestabilan sistem linearisasi Jacobian dengan persamaan aljabar Lyapunov A^T P + P A = −Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung matriks P dari persamaan Lyapunov dan menggunakannya untuk memperkirakan daerah tarik lokal.</p>
  <h4>Poin bahasan</h4><ul><li>Teorema kestabilan lokal dari matriks Jacobian A.</li><li>Penyelesaian persamaan matriks A^T P + P A = −Q untuk sistem linear stabil.</li><li>Penggunaan fungsi kuadratik V(x) = x^T P x pada sistem nonlinier dengan suku sisa g(x).</li><li>Penentuan batas daerah bola kestabilan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>A^T P + P A = −Q dengan Q = Q^T &gt; 0 dan P = P^T &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) linearisasi x' = Ax + g(x) dengan lim_{||x||→0} ||g(x)||/||x|| = 0; (2) pecahkan A^T P + P A = −I; (3) turunkan V' = −x^T Q x + 2x^T P g(x); (4) cari radius r sehingga 2||P|| ||g(x)|| &lt; λ_min(Q) ||x||.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem skalar x' = −2x + x^2, linearisasinya A = −2. Pilih Q = 1 sehingga 2(−2)P = −1 → P = 0,25 dan V = 0,25x^2. Turunan lengkapnya V' = 0,5x(−2x + x^2) = −x^2 + 0,5x^3 = −x^2(1 − 0,5x). Selama |x| &lt; 2, V' &lt; 0; estimasi batas bola simetris adalah |x| &lt; 2 (cocok dengan titik setimbang tak stabil tepat di x = 2). Latihan: hitung matriks P untuk A = [[0, 1], [−1, −1]] dan Q = I.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat menyimpulkan kestabilan bila Jacobian memiliki nilai eigen di sumbu imajiner (kasus kritis).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan persamaan Lyapunov kontinu pada Bab 8E/18C Buku 75. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 4; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil A^T P + P A = −Q untuk menyimpulkan kestabilan global padahal g(x) dominan pada x besar.</p>
  </details>
  <details>
  <summary><h3>E. Lema Barbalat untuk Sistem Tak-Otonom dan Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Lema Barbalat yang menggantikan LaSalle ketika dinamika bergantung waktu t secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Lema Barbalat (versi Lyapunov-like) untuk membuktikan e(t) → 0 pada sistem pelacakan dan adaptif.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa LaSalle gagal untuk sistem non-otonom x' = f(x, t).</li><li>Syarat Lema Barbalat: f(t) kontinu seragam (f' terbatas) dan ∫_0^∞ f(t) dt berhingga.</li><li>Versi Lyapunov-like: V(x, t) terbatas di bawah, V' ≤ 0, dan V' kontinu seragam ⇒ V' → 0.</li><li>Contoh aplikasi pada galat pelacakan dengan sinyal referensi r(t).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>V' ≤ −g(x) ≤ 0; V'' terbatas ⇒ lim_{t→∞} V'(t) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tunjukkan V(t) ≥ 0 dan V'(t) ≤ 0 sehingga V(t) terbatas dan x(t) terbatas; (2) tunjukkan V''(t) terbatas agar V'(t) kontinu seragam; (3) simpulkan V'(t) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengendali adaptif skalar, V(e, θ̃) = 0,5 e^2 + 0,5 θ̃^2 menghasilkan V' = −4 e^2 ≤ 0. Dari sini V(t) ≤ V(0) sehingga e(t) dan θ̃(t) terbatas, dan ∫_0^∞ 4e(t)^2 dt ≤ V(0) &lt; ∞. Jika e'(t) terbukti terbatas (karena masukan dan keadaan terbatas), maka V'' = −8 e e' terbatas sehingga Lema Barbalat menjamin lim_{t→∞} e(t) = 0 meskipun θ̃(t) belum tentu konvergen ke nol. Latihan: jelaskan mengapa V' ≤ 0 saja belum cukup tanpa pembuktian V'' terbatas.</p>
  <h4>Batas Cakupan</h4><p>Lema Barbalat membuktikan galat e → 0, bukan otomatis menjamin konvergensi parameter θ̃ → 0.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk membuktikan kestabilan MRAC pada Bab 11C. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 4; Khalil (2002), Nonlinear Systems (ed. 3), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan parameter adaptif pasti konvergen ke nilai sejati hanya karena Lema Barbalat memberi e(t) → 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Linearisasi Umpan Balik (Feedback Linearization) Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pembatalan nonlinieritas secara eksak melalui transformasi keadaan dan umpan balik aljabar, beserta syarat derajat relatif dan bahaya zero dynamics.</p>
  <details>
  <summary><h3>A. Konsep Pembatalan Nonlinieritas vs Linearisasi Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Membedakan linearisasi aproksimasi Taylor (hanya lokal) dari linearisasi eksak dengan umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hukum kendali pembatal nonlinieritas untuk sistem mekanis orde-1 dan orde-2.</p>
  <h4>Poin bahasan</h4><ul><li>Keterbatasan linearisasi Jacobian saat rentang operasi lebar.</li><li>Ide dasar: u = α(x) + β(x)v sehingga dinamika loop tertutup menjadi linear persis.</li><li>Perbandingan struktur terhadap computed torque control pada robotika.</li><li>Kebutuhan informasi parameter model yang akurat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem afine dalam masukan: x' = f(x) + g(x)u, y = h(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur orde-2 mekanis: untuk m x'' + b x'|x'| + k sin(x) = u, pilih u = b x'|x'| + k sin(x) + m v sehingga diperoleh x'' = v (integrator ganda linear eksak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan robot 1-DOF dengan I θ'' + mgl sin(θ) = τ (I = 2 kg·m^2, mgl = 10 N·m). Pilih kendali τ = 10 sin(θ) + 2(−9(θ − θ_d) − 6θ'). Dinamika loop tertutup menjadi θ'' + 6θ' + 9(θ − θ_d) = 0 (terdamping kritis dengan kutub ganda s = −3 rad/s) untuk SELURUH sudut θ ∈ (−π, π). Latihan: hitung torsi τ yang dibutuhkan pada θ = π/2, θ' = 0, θ_d = π/2.</p>
  <h4>Batas Cakupan</h4><p>Mensyaratkan nonlinieritas berada pada kanal yang sama dengan masukan kontrol (matched condition).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi menuju turunan Lie di Bab 4B. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 6; Khalil (2002), Nonlinear Systems (ed. 3), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan linearisasi umpan balik dengan linearisasi Jacobian yang mengabaikan suku orde tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Turunan Lie dan Konsep Derajat Relatif (Relative Degree)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan turunan berarah (Lie derivative) untuk menurunkan hubungan masukan-keluaran secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung L_f h(x), L_g h(x), dan menentukan derajat relatif r suatu sistem SISO afine.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi turunan Lie: L_f h(x) = (∂h/∂x) f(x).</li><li>Penurunan berulang y', y'', ..., y^(r) sampai u muncul pertama kali.</li><li>Syarat derajat relatif r: L_g L_f^k h(x) = 0 untuk k &lt; r − 1 dan L_g L_f^(r−1) h(x) ≠ 0.</li><li>Hubungan r = n (tanpa dinamika internal) vs r &lt; n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>L_f h = ∇h · f; L_f^2 h = L_f(L_f h); derajat relatif r ≤ n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung y' = L_f h + (L_g h)u; (2) jika L_g h = 0, turunkan lagi y'' = L_f^2 h + (L_g L_f h)u; (3) ulangi hingga koefisien u tak-nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem x_1' = sin(x_2), x_2' = −x_1 + u dengan keluaran y = x_1. Diperoleh y' = sin(x_2) (L_g h = 0). Turunan kedua: y'' = cos(x_2) x_2' = −x_1 cos(x_2) + cos(x_2) u. Selama |x_2| &lt; π/2, L_g L_f h = cos(x_2) ≠ 0 sehingga derajat relatif sistem adalah r = 2 = n. Latihan: tentukan nilai x_2 tempat derajat relatif menjadi tidak terdefinisi (singular).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem SISO afine dalam masukan; perluasan MIMO dirujuk ke Slotine &amp; Li Bab 6.5.</p>
  <h4>Keterkaitan</h4><p>Mendasari hukum kendali input-output linearization pada Bab 4C. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 6; Khalil (2002), Nonlinear Systems (ed. 3), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian oleh L_g L_f^(r−1) h(x) di titik singular tempat koefisien tersebut bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Input-Output Linearization dan Perancangan Kendali Linear v</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum kendali umpan balik u yang memetakan keluaran menjadi rantai integrator sepanjang r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang u(x, v) dan memilih gain kutub linear untuk pelacakan lintasan y_d(t).</p>
  <h4>Poin bahasan</h4><ul><li>Hukum kendali u = [v − L_f^r h(x)] / [L_g L_f^(r−1) h(x)].</li><li>Pemilihan v = y_d^(r) − k_(r−1) e^(r−1) − ... − k_0 e dengan e = y − y_d.</li><li>Contoh pelacakan sinyal sinusoidal dengan galat konvergen eksponensial.</li><li>Perhitungan batas torsi dan daya saat melacak referensi cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>e(t) = y(t) − y_d(t); polinomial Hurwitz s^r + k_(r−1) s^(r−1) + ... + k_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung L_f^r h dan L_g L_f^(r−1) h; (2) substitusikan ke rumus u; (3) tentukan k_i menggunakan pole placement linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan Bab 4B (y'' = −x_1 cos(x_2) + cos(x_2) u), untuk pelacakan y_d = 0 dengan kutub ganda s = −2 rad/s, pilih v = −4y' − 4y = −4 sin(x_2) − 4x_1. Maka u = [−4 sin(x_2) − 4x_1 + x_1 cos(x_2)] / cos(x_2). Pada (x_1, x_2) = (0,5, 0), diperoleh u = (−2 + 0,5)/1 = −1,5. Latihan: hitung nilai u di titik (x_1, x_2) = (0,5, π/3).</p>
  <h4>Batas Cakupan</h4><p>Bila r &lt; n, keberhasilan pelacakan y(t) belum menjamin kestabilan keadaan internal (lihat Bab 4D).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan derajat relatif Bab 4B dengan pole placement Buku 75. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 6; Khalil (2002), Nonlinear Systems (ed. 3), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku feed-forward y_d^(r) saat melacak referensi yang berubah terhadap waktu.</p>
  </details>
  <details>
  <summary><h3>D. Zero Dynamics dan Risiko Ketakstabilan Internal (Non-Minimum Phase)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keadaan internal yang tidak terlihat pada keluaran ketika r &lt; n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan zero dynamics dan menguji kestabilannya untuk mencegah ledakan keadaan internal.</p>
  <h4>Poin bahasan</h4><ul><li>Dekomposisi normal form menjadi keadaan eksternal ξ (dimensi r) dan internal η (dimensi n − r).</li><li>Definisi zero dynamics: perilaku η saat y(t) ≡ 0.</li><li>Analogi non-minimum phase (zero RHP) pada sistem linear.</li><li>Dampak nyata pada kendaraan roda belakang dan pendulum terbalik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r &lt; n; koordinat normal (ξ, η); zero dynamics η' = q(0, η).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan y = y' = ... = y^(r−1) = 0; (2) pecahkan masukan u_0 yang mempertahankan y ≡ 0; (3) substitusikan ke persamaan keadaan sisa η'; (4) periksa kestabilan η' = q(0, η).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem x_1' = x_2 + u, x_2' = x_2 + x_1, y = x_1. Karena L_g h = 1 ≠ 0, derajat relatif r = 1 &lt; 2. Saat y = x_1 ≡ 0, harus berlaku x_1' = 0 ⇒ u_0 = −x_2. Zero dynamics menjadi x_2' = x_2, yang tidak stabil eksponensial (λ = +1)! Meskipun keluaran y terkendali sempurna di 0, keadaan internal x_2 meledak ke tak hingga. Latihan: periksa apakah sistem x_1' = x_2 + u, x_2' = −2x_2 + x_1, y = x_1 berfase minimum.</p>
  <h4>Batas Cakupan</h4><p>Teknik stabilisasi sistem non-minimum phase lanjut (mis. output redefinition) dibahas secara ringkas saja.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas keabsahan kritis bagi metode Bab 4C. Sumber: Khalil (2002), Nonlinear Systems (ed. 3), Bab 13; Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan input-output linearization tanpa memeriksa kestabilan zero dynamics ketika r &lt; n.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas terhadap Ketidakpastian Parameter dan Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa pembatalan nonlinieritas eksak rentan terhadap galat estimasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suku galat sisa Δ(x, u) akibat ketidakpastian parameter dan memilih pendekatan kendali kokoh.</p>
  <h4>Poin bahasan</h4><ul><li>Model nominal vs plant nyata: f(x) = f̂(x) + Δf(x).</li><li>Sisa nonlinieritas yang gagal terbatalkan.</li><li>Keunggulan menggabungkan feedback linearization dengan kendali kokoh (SMC) atau adaptif.</li><li>Perbandingan biaya sensor dan akurasi model.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>f̂(x), ĝ(x) estimasi; galat Δf = f − f̂; batas |Δf| ≤ ρ(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi residu: y^(r) = v + Δ(x, v) dengan Δ(x, v) = [L_f^r h − L_f̂^r h] + [L_g L_f^(r−1) h − L_ĝ L_f̂^(r−1) h] u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan robot 1-DOF Bab 4A, nilai sejati mgl = 12 N·m tetapi estimasi nominal mgl_hat = 10 N·m (galat −2 N·m). Kompensasi τ = 10 sin(θ) + 2v menghasilkan galat dinamika θ'' = v − (2/2)sin(θ) = v − sin(θ). Pada kondisi diam θ = π/2 dan v = −9(θ − θ_d), muncul galat tunak |e_ss| = 1/9 ≈ 0,111 rad (≈ 6,37°)! Latihan: hitung galat tunak sudut jika k_p dinaikkan dari 9 menjadi 25.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnostik ketahanan; solusi kokoh SMC dan adaptif dibahas pada Bab 5 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memotivasi peralihan ke Sliding Mode Control di Bab 5. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 6 &amp; 7; Khalil (2002), Nonlinear Systems (ed. 3), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pembatalan nonlinieritas di simulasi ideal akan tetap bekerja persis sama di perangkat keras nyata tanpa kalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kendali Mode Luncur (Sliding Mode Control) Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kendali kokoh berbasis permukaan luncur (SMC) untuk menanggulangi ketidakpastian parameter dan gangguan terikat, serta mitigasi fenomena chattering.</p>
  <details>
  <summary><h3>A. Konsep Permukaan Luncur (Sliding Surface) s(x) = 0</h3></summary>
  <p><strong>Catatan:</strong> Merancang permukaan manifold s(x) = 0 sehingga saat keadaan berada di atasnya, galat meluruh sesuai dinamika linear yang diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan s(e) untuk sistem orde-2 dan menentukan laju peluruhan galat saat mode luncur tercapai.</p>
  <h4>Poin bahasan</h4><ul><li>Dua fase SMC: fase pencapaian (reaching phase) dan fase luncur (sliding phase).</li><li>Bentuk standar Slotine: s = (d/dt + λ)^(n−1) e.</li><li>Invariansi terhadap gangguan terikat (matched disturbance) saat s = 0.</li><li>Konstanta waktu peluruhan 1/λ pada mode luncur.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s = e' + λe (orde-2, λ &gt; 0); e = x − x_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan konstanta peluruhan λ &gt; 0 sesuai spesifikasi waktu penetapan; (2) tulis s = e' + λe; (3) saat s = 0, selesaikan e' = −λe → e(t) = e(t_0)e^(−λ(t−t_0)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk lengan motor orde-2 dengan syarat waktu penetapan 2% (sekitar 4τ) ≤ 1,0 s, pilih λ = 4 s^(−1) sehingga s = e' + 4e. Ketika sistem mencapai s = 0 pada t_r = 0,2 s dengan galat e(0,2) = 0,5 rad, galat meluruh menjadi e(t) = 0,5 e^(−4(t−0,2)), sehingga pada t = 1,2 s tersisa e = 0,5 e^(−4) ≈ 0,0092 rad (&lt; 2%). Latihan: hitung nilai λ minimum agar galat turun 95% (e^(−3)) dalam 0,5 s setelah mencapai s = 0.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sistem dalam bentuk normal/kanonik dengan gangguan matched.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi kokoh terhadap galat parameter pada Bab 4E. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7; Khalil (2002), Nonlinear Systems (ed. 3), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu penetapan total hanya ditentukan oleh 1/λ tanpa memperhitungkan durasi reaching phase t_r.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Ketercapaian (Reaching Condition) via Lyapunov</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum kendali pensaklaran u yang menjamin permukaan s = 0 tercapai dalam waktu berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan V = 0,5 s^2 memenuhi V' ≤ −η|s| dan menghitung batas atas waktu pencapaian t_r.</p>
  <h4>Poin bahasan</h4><ul><li>Kandidat Lyapunov V = 0,5 s^2.</li><li>Syarat ketercapaian s · s' ≤ −η |s| dengan η &gt; 0.</li><li>Batas atas waktu pencapaian t_reach ≤ |s(0)| / η.</li><li>Struktur kendali u = u_eq + u_sw = u_eq − k sign(s).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s' = f + g u + d; batas gangguan |d| ≤ D; gain pensaklaran k = D + η.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) turunkan s' = 0 untuk mendapatkan u_eq; (2) tambahkan −k sign(s) dengan k ≥ D + η; (3) periksa s s' ≤ −η|s|; (4) hitung t_reach ≤ |s(0)| / η.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem x'' = −2x' + u + d(t) dengan gangguan terikat |d(t)| ≤ 3, pilih permukaan s = e' + 4e dan η = 2. Untuk x_d = 0, s' = x'' + 4x' = 2x' + u + d. Pilih u = −2x' − k sign(s) dengan k = D + η = 3 + 2 = 5. Jika kondisi awal x(0) = 1, x'(0) = 0 → s(0) = 4, maka permukaan s = 0 dijamin tercapai dalam waktu t_reach ≤ |4| / 2 = 2,0 s. Latihan: berapa nilai k yang diperlukan jika gangguan meningkat menjadi |d(t)| ≤ 7 dan diinginkan t_reach ≤ 1,0 s?</p>
  <h4>Batas Cakupan</h4><p>Gain k yang terlalu besar memperparah risiko saturasi aktuator dan chattering.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode langsung Lyapunov Bab 3B pada variabel tereduksi s. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7; Khalil (2002), Nonlinear Systems (ed. 3), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih gain k &lt; D sehingga permukaan luncur tidak pernah tercapai saat gangguan mencapai nilai maksimumnya.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Ekuivalen (Equivalent Control) dan Ketahanan Matched</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen kontinu u_eq (menjaga s' = 0 tanpa gangguan) dari komponen diskontinu u_sw (melawan gangguan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung u_eq secara eksplisit dan mengevaluasi syarat batas ketahanan terhadap gangguan.</p>
  <h4>Poin bahasan</h4><ul><li>Peran u_eq sebagai rata-rata kendali kontinu pada mode luncur.</li><li>Keunggulan menggabungkan model nominal u_eq untuk menurunkan nilai k.</li><li>Perbedaan gangguan matched (pada kanal u) vs unmatched.</li><li>Hubungan batas atas |d| dengan kebutuhan daya puncak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u = u_eq + u_sw; u_eq = −g^(−1)(f_nom + λ e').</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi: (1) bila tidak memakai u_eq, k harus melampaui |f_max| + D + η; (2) dengan u_eq nominal, k cukup melampaui |f − f_nom|_max + D + η.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada motor beban bervariasi dengan f_nom = −2x', galat model |Δf| ≤ 1,5, dan gangguan luar |d| ≤ 2,0, jika kita memakai u_eq = −(−2x' + λe') = 2x' − λe' (dengan η = 1), gain switching cukup k = 1,5 + 2,0 + 1,0 = 4,5. Tanpa u_eq (jika |f_nom| mencapai 10 pada kecepatan tinggi), k harus dinaikkan menjadi 14,5 (&gt; 3× lebih besar). Latihan: hitung penghematan gain k jika batas galat model berhasil diturunkan dari 1,5 menjadi 0,5.</p>
  <h4>Batas Cakupan</h4><p>SMC konvensional tidak kebal terhadap gangguan unmatched (di luar kanal kontrol).</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen pensaklaran Bab 5B. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira SMC tidak memerlukan model sama sekali dan selalu boleh memasang k sangat besar pada perangkat keras.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Chattering dan Lapisan Batas (Boundary Layer)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan osilasi frekuensi tinggi akibat ketidaksempurnaan pensaklaran diskontinu dan cara meredamnya dengan fungsi sat(s/Φ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti sign(s) dengan sat(s/Φ) serta menghitung kompromi (trade-off) antara kehalusan sinyal dan galat tunak.</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab fisik chattering: dinamika tak termodelkan dan jeda waktu cuplik T_s.</li><li>Bahaya chattering: keausan mekanis, panas motor, dan eksitasi mode resonansi.</li><li>Metode lapisan batas (boundary layer) menggunakan sat(s/Φ) atau tanh(s/Φ).</li><li>Kompromi lebar lapisan Φ terhadap galat tunak maksimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>sat(z) = z jika |z| ≤ 1, sign(z) jika |z| &gt; 1; lebar lapisan batas Φ &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ganti sign(s) dengan sat(s/Φ); (2) hitung batas galat tunak pelacakan di dalam lapisan |s| ≤ Φ sebagai |e_ss| ≤ Φ / λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem Bab 5B dengan λ = 4 s^(−1), k = 5, dan s = e' + 4e memakai lapisan batas Φ = 0,2 sehingga u_sw = −5 sat(s / 0,2). Di dalam |s| ≤ 0,2, gain efektif menjadi linier k/Φ = 25 dan sinyal kontrol bebas loncatan diskontinu, dengan konsekuensi batas galat posisi tunak |e_ss| ≤ Φ / λ = 0,2 / 4 = 0,05 rad. Latihan: tentukan nilai Φ maksimum jika galat posisi tunak harus ≤ 0,01 rad pada λ = 5 s^(−1).</p>
  <h4>Batas Cakupan</h4><p>Lapisan batas meniadakan invariansi mutlak di s = 0 dan mengubahnya menjadi ketahanan praktis (ultimate boundedness).</p>
  <h4>Keterkaitan</h4><p>Menjaga keawetan aktuator mekanis yang dikenalkan di Bab 1E. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7; Khalil (2002), Nonlinear Systems (ed. 3), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memperkecil Φ mendekati nol pada mikrokontroler lambat sehingga memicu kembali chattering akibat diskritisasi.</p>
  </details>
  <details>
  <summary><h3>E. Implementasi Diskrit SMC dan Perbandingan dengan Kendali PID</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan SMC pada mikrokontroler dengan periode cuplik T_s serta membandingkannya terhadap PID klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas gain k/Φ terhadap kestabilan diskrit dan memutuskan kapan SMC lebih layak daripada PID.</p>
  <h4>Poin bahasan</h4><ul><li>Efek zero-order hold (ZOH) pada quasi-sliding mode.</li><li>Syarat kestabilan gain efektif k/Φ &lt; ω_u (frekuensi lintas batas tak termodelkan).</li><li>Perbandingan kinerja PID vs SMC saat terjadi lonjakan beban mendadak.</li><li>Pengenalan singkat Super-Twisting (orde-2) sebagai arah lanjutan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita lapisan batas diskrit; periode cuplik T_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain praktis: pastikan frekuensi potong lokal k/Φ jauh di bawah 1/(10 T_s) dan di bawah mode resonansi mekanis terendah ω_res.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem servo dengan frekuensi cuplik f_s = 1 kHz (T_s = 1 ms) memiliki batas aturan praktis bandwidth efektif ≤ 100 Hz (≈ 628 rad/s). Dengan k = 5 dan Φ = 0,02, gain ekuivalen k/Φ = 250 rad/s &lt; 628 rad/s (aman). Jika Φ diperkecil ke 0,005, k/Φ = 1.000 rad/s &gt; 628 rad/s sehingga berisiko memicu osilasi diskrit. Latihan: tentukan nilai Φ minimum yang aman untuk f_s = 500 Hz dan k = 6.</p>
  <h4>Batas Cakupan</h4><p>Pengantar implementasi; algoritma SMC orde tinggi dibahas terpisah di literatur spesialis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bagian I (Kendali Nonlinier Analitik) sebelum masuk Bagian II (Kendali Fuzzy). Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7; Khalil (2002), Nonlinear Systems (ed. 3), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan gain k/Φ berdasarkan simulasi waktu kontinu tanpa mengecek batas frekuensi cuplik mikrokontroler.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Himpunan Fuzzy, Fungsi Keanggotaan, dan Operasi Logika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi matematis logika fuzzy (himpunan, derajat keanggotaan, operator t-norm/s-norm, dan aturan jika-maka) sebagai bahasa kendali berbasis aturan.</p>
  <details>
  <summary><h3>A. Himpunan Tegas (Crisp) vs Himpunan Fuzzy dan Derajat Keanggotaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keanggotaan biner {0, 1} dari derajat keanggotaan kontinu [0, 1] untuk memodelkan ketidakpastian linguistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan nilai numerik sensor sebagai pasangan (x, μ_A(x)) pada semesta pembicaraan X.</p>
  <h4>Poin bahasan</h4><ul><li>Semesta pembicaraan (universe of discourse) X.</li><li>Fungsi karakteristik biner χ_A(x) ∈ {0, 1} vs fungsi keanggotaan μ_A(x) ∈ [0, 1].</li><li>Intuisi linguistik pada rekayasa mesin: suhu 'Dingin', 'Hangat', 'Panas'.</li><li>Perbedaan ketidakpastian fuzzy (derajat) vs probabilitas (frekuensi kejadian).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan fuzzy A = {(x, μ_A(x)) | x ∈ X}; α-cut A_α = {x : μ_A(x) ≥ α}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan rentang fisik sensor X = [x_min, x_max]; (2) petakan nilai ukur x_0 ke fungsi μ_A(x_0) ∈ [0, 1]; (3) identifikasi himpunan α-cut jika diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sensor suhu oven X = [0, 100] °C dengan himpunan 'Panas' didefinisikan μ_Panas(T) = clamp((T − 50)/30, 0, 1), suhu T = 65 °C memiliki derajat keanggotaan μ_Panas(65) = (65 − 50)/30 = 0,50 (bukan semata 'Panas = 1' atau 'Tidak Panas = 0'). Latihan: hitung derajat keanggotaan untuk T = 40 °C, T = 56 °C, dan T = 95 °C.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dasar; tidak membahas teori ukuran probabilitas atau fuzzy tipe-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fuzzifikasi pada Bab 7A. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan derajat keanggotaan berbagai himpunan lalu menuntut totalnya harus selalu 1 seperti peluang probabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Fungsi Keanggotaan: Segitiga, Trapesium, dan Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan matematis fungsi keanggotaan standar beserta kelebihan komputasinya pada mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai μ(x) untuk fungsi segitiga, trapesium, dan Gaussian dengan parameter numerik.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi segitiga trimf(x; a, b, c) yang paling ringan dihitung.</li><li>Fungsi trapesium trapmf(x; a, b, c, d) untuk daerah bahu/jenuh.</li><li>Fungsi Gaussian gaussmf(x; c, σ) yang terdiferensialkan mulus.</li><li>Aturan tumpang tindih (overlap) 25%–50% antar himpunan bersebelahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>trimf(x; a, b, c) = max(min((x−a)/(b−a), (c−x)/(c−b)), 0); gaussmf(x; c, σ) = exp(−(x−c)^2/(2σ^2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pilih parameter pusat dan lebar berdasarkan rentang galat operasi nominal; pastikan tidak ada celah kosong (dead zone) di sepanjang semesta X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk trimf(x; 0, 10, 20), pada x = 4 diperoleh (4 − 0)/(10 − 0) = 0,40; pada x = 15 diperoleh (20 − 15)/(20 − 10) = 0,50. Untuk gaussmf(x; 10, 5) pada x = 15, diperoleh exp(−25/50) = e^(−0,5) ≈ 0,607. Latihan: hitung μ(x) untuk trapmf(x; 0, 5, 15, 20) pada x = 2,5, x = 10, dan x = 18.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan pemilihan praktis; optimasi parameter otomatis dibahas ringkas di Bab 9C.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan blok fuzzifikasi Bab 7A. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Merancang himpunan bersebelahan tanpa tumpang tindih sehingga keluaran pengendali meloncat kasar saat nilai sensor berpindah.</p>
  </details>
  <details>
  <summary><h3>C. Operasi Logika Fuzzy: Komplemen, t-norm (AND), dan s-norm (OR)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai kebenaran gabungan proposisi majemuk menggunakan operator min/max dan produk/jumlah probabilistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kekuatan aktivasi (firing strength) premis aturan DAN/ATAU.</p>
  <h4>Poin bahasan</h4><ul><li>Komplemen Zadeh: μ_¬A(x) = 1 − μ_A(x).</li><li>Operator AND (t-norm): minimum (Zadeh) dan produk aljabar.</li><li>Operator OR (s-norm): maksimum (Zadeh) dan jumlah probabilistik a + b − ab.</li><li>Pengaruh pilihan operator terhadap kelengkungan permukaan kendali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t_min(a, b) = min(a, b); t_prod(a, b) = a·b; s_max(a, b) = max(a, b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi premis: (1) hitung μ tiap variabel masukan; (2) gabungkan dengan t-norm (AND) atau s-norm (OR) sesuai aturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui μ_A = 0,6 dan μ_B = 0,4. Dengan operator Zadeh: AND = min(0,6, 0,4) = 0,40; OR = max(0,6, 0,4) = 0,60; NOT A = 1 − 0,6 = 0,40. Dengan operator produk/jumlah probabilistik: AND = 0,6 × 0,4 = 0,24; OR = 0,6 + 0,4 − 0,24 = 0,76. Latihan: evaluasi (A AND B) OR (NOT C) dengan μ_A = 0,8, μ_B = 0,5, μ_C = 0,7 memakai operator Zadeh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keluarga t-norm parametrik lanjut (Hamacher/Yager).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam mesin inferensi Bab 7B dan 8A. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Mencampur operator min dengan jumlah probabilistik tanpa konsistensi aksioma De Morgan.</p>
  </details>
  <details>
  <summary><h3>D. Relasi Fuzzy, Implikasi, dan Aturan JIKA–MAKA</h3></summary>
  <p><strong>Catatan:</strong> Menyusun basis pengetahuan (rule base) dalam bentuk tabel keputusan 2D dari galat (e) dan laju galat (e').</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan pengalaman operator manusia menjadi matriks aturan 3×3 atau 5×5 yang lengkap dan konsisten.</p>
  <h4>Poin bahasan</h4><ul><li>Format aturan linguistik: JIKA e adalah A DAN e' adalah B, MAKA u adalah C.</li><li>Operator implikasi Mamdani (min/clipping) dan Larsen (product/scaling).</li><li>Prinsip kelengkapan (completeness) dan konsistensi tabel aturan.</li><li>Simetri diagonal pada tabel pengendali PD/PI fuzzy.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Implikasi Mamdani: μ_R(x, y) = min(μ_A(x), μ_B(y)); jumlah aturan maksimum M = Π m_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan label himpunan (N, Z, P); (2) isi sel diagonal utama dengan keluaran netral (Z) sebagai batas pengereman; (3) periksa simetri tanda terhadap e dan e'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2 masukan masing-masing 3 label {N, Z, P}, terdapat 3 × 3 = 9 aturan. Bila e = P (terlalu rendah) dan e' = P (makin rendah), maka u = P (dorong kuat); bila e = P tetapi e' = N (sudah bergerak mendekati target), maka u = Z (tahan/rem agar tidak overshoot). Latihan: susun tabel aturan lengkap 3×3 untuk pengatur suhu pemanas ruangan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada basis aturan 2 masukan untuk kendali; ledakan aturan (curse of dimensionality) dibahas di Bab 9D.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung penalaran pada Bab 7 dan Bab 8. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Mengisi tabel aturan yang bertentangan secara fisik (mis. e = P, e' = P memberi aksi pemanasan turun) atau membiarkan sel kosong.</p>
  </details>
  <details>
  <summary><h3>E. Normalisasi Skala (Scaling Factor) Masukan dan Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan bentuk aturan linguistik yang generik dari satuan fisik plant menggunakan faktor skala K_e, K_de, K_u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor skala agar sinyal fisik termap rapi ke semesta ternormalisasi [−1, +1].</p>
  <h4>Poin bahasan</h4><ul><li>Semesta standar ternormalisasi [−1, +1].</li><li>Fungsi faktor skala K_e (setara P), K_de (setara D), dan K_u (gain keluaran).</li><li>Kemudahan portabilitas basis aturan ke plant berukuran berbeda.</li><li>Hubungan saturasi saat |K_e · e| &gt; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>e_norm = clip(K_e · e, −1, 1); u_fisik = K_u · u_norm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tetapkan K_e = 1 / e_max, K_de = 1 / e'_max, dan K_u = u_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor DC memiliki galat posisi operasi maksimum e_max = 20° (0,349 rad), laju perubahan maksimum e'_max = 50°/s, dan tegangan maksimum u_max = 24 V. Faktor skala menjadi K_e = 1/20 = 0,05 /°, K_de = 1/50 = 0,02 s/°, dan K_u = 24 V. Saat e = +10° dan e' = −25°/s, masukan ternormalisasi menjadi e_norm = +0,50 dan de_norm = −0,50. Latihan: tentukan K_e, K_de, dan K_u untuk tangki air dengan e_max = 0,5 m, e'_max = 0,1 m/s, dan bukaan katup 0–100%.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan halus (fine tuning) K_e, K_de, K_u dibahas lebih lanjut di Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Menjaga kepraktisan implementasi Bab 7 dan Bab 8. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Mengubah bentuk semua segitiga fungsi keanggotaan dari nol setiap kali ganti motor, alih-alih cukup menyesuaikan K_e dan K_u.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur Kendali Fuzzy Mamdani (Fuzzifikasi hingga Defuzzifikasi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur lengkap inferensi Mamdani dari nilai sensor tegas hingga sinyal aktuator tegas, termasuk contoh numerik penuh dan biaya komputasinya.</p>
  <details>
  <summary><h3>A. Diagram Blok dan Tahap Fuzzifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur empat blok utama kendali fuzzy Mamdani dan proses konversi nilai tegas (crisp) ke derajat keanggotaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh derajat keanggotaan aktif dari sepasang bacaan sensor (e, e').</p>
  <h4>Poin bahasan</h4><ul><li>Empat blok: fuzzifier, rule base, inference engine, defuzzifier.</li><li>Fuzzifikasi singleton vs non-singleton (untuk sensor sangat berderau).</li><li>Identifikasi himpunan yang aktif (μ &gt; 0) untuk efisiensi komputasi.</li><li>Contoh historis mesin uap Mamdani &amp; Assilian (1975).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Input crisp (e_0, e'_0) → vektor derajat keanggotaan {μ_A(e_0), μ_B(e'_0)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) normalisasi masukan; (2) evaluasi tiap fungsi keanggotaan; (3) simpan hanya pasangan (label, μ) yang bernilai &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada semesta e ∈ [−1, 1] dengan label N = trimf(−1, −1, 0), Z = trimf(−1, 0, 1), P = trimf(0, 1, 1), bacaan e_0 = 0,3 menghasilkan μ_N = 0, μ_Z = 0,70, dan μ_P = 0,30. Hanya dua himpunan (Z dan P) yang aktif sehingga menghemat evaluasi aturan. Latihan: fuzzifikasi e_0 = −0,45 pada partisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada singleton fuzzifier yang standar di industri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan fungsi keanggotaan Bab 6B. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi aturan yang derajat keanggotaannya nol dengan membebani CPU mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Aturan, Implikasi, dan Agregasi Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kekuatan aktivasi w_i, pemotongan fungsi keluaran (clipping), dan penggabungan (agregasi) menjadi satu bentuk fuzzy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan implikasi min-max dan membangun kurva keluaran teragregasi μ_agg(u).</p>
  <h4>Poin bahasan</h4><ul><li>Firing strength w_i = min(μ_Ai(e_0), μ_Bi(e'_0)).</li><li>Pemotongan (clipping) μ_Ci'(u) = min(w_i, μ_Ci(u)) vs penskalaan Larsen w_i · μ_Ci(u).</li><li>Agregasi union (operator max) atas seluruh aturan aktif.</li><li>Arti fisik ketinggian dan luas area kurva teragregasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>μ_agg(u) = max_i [min(w_i, μ_Ci(u))].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung w_i tiap aturan aktif; (2) potong setiap fungsi keanggotaan keluaran setinggi w_i; (3) ambil amplop maksimum di sepanjang sumbu u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua aturan aktif pada sumbu keluaran u ∈ [0, 10]: R1 memberi w_1 = 0,6 untuk Z = trimf(0, 2, 4) dan R2 memberi w_2 = 0,3 untuk P = trimf(3, 6, 9). Pemotongan memberi μ_Z'(u) = min(0,6, μ_Z(u)) dan μ_P'(u) = min(0,3, μ_P(u)). Di titik tumpang tindih u = 3,5, μ_Z = 0,25 → terpotong 0,25, sedangkan μ_P = 0,167 → terpotong 0,167, sehingga μ_agg(3,5) = max(0,25, 0,167) = 0,25. Latihan: hitung μ_agg pada u = 2,0 dan u = 6,0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada agregasi max-min dan max-prod.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan tahap fuzzifikasi Bab 7A. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai potongan melewati batas 1,0 alih-alih mengambil maksimum saat menggunakan agregasi Mamdani standar.</p>
  </details>
  <details>
  <summary><h3>C. Metode Defuzzifikasi: Centroid (COG), Bisector, dan MOM</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kurva keluaran teragregasi μ_agg(u) menjadi satu bilangan tegas u* untuk aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai keluaran tegas u* menggunakan metode Center of Gravity (COG) diskrit dan Mean of Maximum (MOM).</p>
  <h4>Poin bahasan</h4><ul><li>Center of Gravity (COG / centroid) dan sifat kemulusannya.</li><li>Bisector of Area (BOA).</li><li>Mean of Maximum (MOM), Smallest of Maximum (SOM), Largest of Maximum (LOM).</li><li>Perbandingan biaya komputasi integrasi diskrit antar metode.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u_COG = Σ u_k μ_agg(u_k) / Σ μ_agg(u_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur COG diskrit: (1) diskritisasi semesta u menjadi N titik {u_1, ..., u_N}; (2) hitung Σ u_k μ_agg(u_k); (3) bagi dengan Σ μ_agg(u_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari sampel 5 titik diskrit u ∈ {2, 4, 6, 8, 10} dengan nilai μ_agg = {0,2, 0,5, 0,5, 0,8, 0,4}: pembilang = 2(0,2) + 4(0,5) + 6(0,5) + 8(0,8) + 10(0,4) = 0,4 + 2,0 + 3,0 + 6,4 + 4,0 = 15,8; penyebut = 0,2 + 0,5 + 0,5 + 0,8 + 0,4 = 2,4; maka u_COG = 15,8 / 2,4 ≈ 6,58. Dengan MOM (puncak maksimum 0,8 hanya di u = 8), diperoleh u_MOM = 8,0. Latihan: hitung u_COG jika μ_agg(10) dinaikkan menjadi 0,8 (hitung juga u_MOM baru).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup defuzzifikasi type-reduction pada fuzzy tipe-2.</p>
  <h4>Keterkaitan</h4><p>Menutup alur satu siklus inferensi Mamdani dari Bab 7A–B. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Memakai MOM pada sistem mekanis presisi sehingga menyebabkan loncatan torsi mendadak saat puncak berpindah.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Perhitungan Penuh Kendali Suhu dengan Mamdani</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan fuzzifikasi, inferensi, agregasi, dan COG dalam satu contoh numerik utuh dari awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan satu siklus kendali fuzzy Mamdani lengkap di atas kertas tanpa perangkat lunak.</p>
  <h4>Poin bahasan</h4><ul><li>Spesifikasi plant pemanas listrik 0–100% daya.</li><li>Dua masukan: galat suhu e (°C) dan laju e' (°C/menit).</li><li>Evaluasi empat aturan aktif dan tabel titik diskrit COG.</li><li>Interpretasi fisik hasil persentase daya pemanas u*.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan 2×2 lokal aktif; grid COG 10 titik u ∈ [0, 100].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur berurutan Bab 7A → 7B → 7C dan catat setiap nilai antara dalam tabel verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui e = +4 °C (Z = 0,6, P = 0,4) dan e' = 0 °C/menit (Z = 1,0). Dua aturan aktif: R1 (e=Z &amp; e'=Z ⇒ Daya Sedang S) dengan w_1 = 0,6; R2 (e=P &amp; e'=Z ⇒ Daya Tinggi T) dengan w_2 = 0,4. Pada titik sampel u ∈ {20, 40, 60, 80, 100} dengan μ_S = {0, 1, 0, 0, 0} dan μ_T = {0, 0, 0,5, 1, 0,5}, agregasi memberi μ_agg = {0, 0,6, 0,4, 0,4, 0,4}. Maka u_COG = [40(0,6) + 60(0,4) + 80(0,4) + 100(0,4)] / (0,6 + 0,4 + 0,4 + 0,4) = (24 + 24 + 32 + 40) / 1,8 = 120 / 1,8 ≈ 66,7% daya. Latihan: ulangi perhitungan saat e = +8 °C (Z = 0,2, P = 0,8) dan bandingkan kenaikan daya.</p>
  <h4>Batas Cakupan</h4><p>Satu siklus statis; simulasi respons waktu kontinu dikerjakan pembaca di MATLAB/Python.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7A–C menjadi latihan operasional penuh. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa konsistensi jumlah titik diskrit COG sehingga hasil bergeser ketika batas [0, 100] tidak simetris.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan, Keterbatasan, dan Biaya Komputasi Mamdani</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan arsitektur Mamdani tepat dipilih dibanding metode analitik atau Takagi–Sugeno.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan operasi float per siklus dan mengidentifikasi kelemahan pembuktian kestabilan Mamdani.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan: intuitif, mudah dijelaskan ke operator pabrik.</li><li>Kelemahan: beban defuzzifikasi COG (N titik sampel) dan sulitnya analisis kestabilan formal.</li><li>Solusi Look-Up Table (LUT) untuk mikrokontroler 8-bit/16-bit.</li><li>Perbandingan ringkas dengan struktur Takagi–Sugeno di Bab 8.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Operasi ≈ R + k·N (R = jumlah aturan, N = titik sampel COG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi anggaran CPU: untuk f_s = 1 kHz (1 ms), pastikan waktu evaluasi seluruh aturan + integrasi COG &lt; 100 μs (margin 10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kendali Mamdani 25 aturan dengan N = 101 titik sampel COG memerlukan sekitar 2.500 perbandingan min/max dan 200 operasi perkalian-tambah per siklus. Jika dikonversi menjadi Look-Up Table (LUT) 2D berukuran 21×21 = 441 sel (1.764 byte float32), waktu eksekusi turun dari ratusan mikrodetik menjadi &lt; 5 μs menggunakan interpolasi bilinear. Latihan: hitung ukuran memori float32 untuk LUT 2D berukuran 51×51.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kode C tertanam tingkat rendah dirujuk ke seri Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan evaluasi menuju fuzzy Takagi–Sugeno di Bab 8. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan integrasi COG N = 1.000 titik secara langsung pada mikrokontroler lambat padahal keluaran tidak berubah jauh dari LUT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model dan Kendali Fuzzy Takagi–Sugeno (TS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arsitektur fuzzy Takagi–Sugeno (TS) yang mengganti konsekuen linguistik menjadi fungsi aljabar/linear sehingga lebih efisien dan dapat dianalisis kestabilannya.</p>
  <details>
  <summary><h3>A. Struktur Aturan Takagi–Sugeno (Orde-0 dan Orde-1)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsekuen konstanta (orde-0 / singleton) dan fungsi linear (orde-1) dari Mamdani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan aturan TS dan menghitung keluaran rata-rata berbobot secara eksak.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan TS orde-0: JIKA x_1 adalah A_i DAN x_2 adalah B_i, MAKA y_i = c_i.</li><li>Aturan TS orde-1: MAKA y_i = p_i0 + p_i1 x_1 + p_i2 x_2.</li><li>Penghapusan tahap agregasi min-max dan integrasi COG.</li><li>Rumus rata-rata berbobot (weighted average).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>w_i = μ_Ai(x_1)·μ_Bi(x_2); h_i = w_i / Σ w_j; y = Σ h_i y_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung firing strength w_i; (2) normalisasi h_i = w_i / Σ w_j (pastikan Σ w_j &gt; 0); (3) evaluasi fungsi linear lokal y_i; (4) hitung y = Σ h_i y_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem TS orde-1 memiliki 2 aturan aktif: w_1 = 0,6 dengan y_1 = 2x_1 + 1 dan w_2 = 0,4 dengan y_2 = 0,5x_1 + 4. Pada x_1 = 2, diperoleh y_1 = 5,0 dan y_2 = 5,0 → y = 0,6(5) + 0,4(5) = 5,0. Pada x_1 = 4, diperoleh y_1 = 9,0 dan y_2 = 6,0 → y = (0,6×9 + 0,4×6)/(0,6 + 0,4) = 7,80. Latihan: hitung keluaran y pada x_1 = 6 jika w_1 = 0,25 dan w_2 = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada model TS standar tanpa perluasan rekuren.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kelemahan komputasi Mamdani di Bab 7E. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Membagi hasil dengan jumlah aturan M alih-alih jumlah bobot aktivasi Σ w_j.</p>
  </details>
  <details>
  <summary><h3>B. Representasi Sistem Nonlinier Melalui Model Sektor-Nonlinear TS</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persamaan diferensial nonlinier secara eksak menjadi interpolasi cembung beberapa model ruang keadaan linear lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan model TS 2-aturan eksak untuk fungsi sin(θ)/θ pada pendulum terbalik.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip sector nonlinearity: f(z) = M_1(z) f_max + M_2(z) f_min.</li><li>Representasi x' = Σ h_i(z) (A_i x + B_i u).</li><li>Keunggulan: nol galat aproksimasi di dalam domain operasi z ∈ [z_min, z_max].</li><li>Persiapan analisis kestabilan dengan Lyapunov kuadratik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_1(z) = (z − z_min)/(z_max − z_min); M_2(z) = 1 − M_1(z); Σ h_i = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) isolasi suku nonlinier z(x); (2) tentukan batas minimum z_min dan maksimum z_max pada domain kerja; (3) bangun matriks A_1 (pada z_max) dan A_2 (pada z_min).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pendulum dengan suku nonlinier z(θ) = sin(θ)/θ pada domain |θ| ≤ π/2, diperoleh batas z_max = 1,0 (di θ = 0) dan z_min = 2/π ≈ 0,6366 (di θ = ±π/2). Bobot keanggotaannya h_1(θ) = (z − 0,6366)/(1 − 0,6366) dan h_2(θ) = 1 − h_1(θ). Saat θ = π/3 (60°), sin(π/3)/(π/3) = 0,866/1,047 ≈ 0,8270, sehingga h_1 = (0,8270 − 0,6366)/0,3634 ≈ 0,524 dan h_2 ≈ 0,476. Latihan: verifikasi kembali 0,524(1,0) + 0,476(0,6366).</p>
  <h4>Batas Cakupan</h4><p>Domain kerja z harus terbatas dan kompak; tidak sah untuk |θ| &gt; π/2 tanpa menambah aturan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan ruang keadaan Buku 75 ke logika fuzzy. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan representasi sektor di luar domain z ∈ [z_min, z_max] yang membuat bobot h_i bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Parameter Konsekuen dengan Least Squares</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi koefisien linear p_ij pada aturan TS secara optimal dari pasangan data masukan-keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks regresi Φ dan menghitung parameter konsekuen θ̂ = (Φ^T Φ)^(−1) Φ^T Y.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan identifikasi struktur premis (tetap) vs parameter konsekuen (linear).</li><li>Penyusunan vektor regresor φ_k = [h_1, h_1 x_k, h_2, h_2 x_k]^T.</li><li>Penyelesaian kuadrat terkecil (least squares) satu langkah.</li><li>Evaluasi galat RMSE pada data validasi terpisah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Y = Φ θ + ε; θ̂ = (Φ^T Φ)^(−1) Φ^T Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kumpulkan data {(x_k, y_k)}; (2) hitung bobot ternormalisasi h_i(x_k); (3) susun baris matriks Φ; (4) selesaikan persamaan normal (atau SVD/QR bila hampir singular).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk TS 1-aturan linear y = p_0 + p_1 x dengan 3 data (x, y) = {(0, 1), (1, 3), (2, 4)}, matriks Φ = [[1, 0], [1, 1], [1, 2]] memberi Φ^T Φ = [[3, 3], [3, 5]] (det = 6) dan Φ^T Y = [8, 11]^T. Maka p_0 = (5×8 − 3×11)/6 = 7/6 ≈ 1,17 dan p_1 = (−3×8 + 3×11)/6 = 9/6 = 1,50. RMSE prediksi pada 3 titik: √[(0,17^2 + 0,33^2 + 0,17^2)/3] ≈ 0,236. Latihan: tambahkan bobot h_1(x) dan tuliskan dimensi Φ untuk 2 aturan dan 50 titik data.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi konsekuen offline; pembaruan online dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan fondasi aljabar linear menuju regresi adaptif Bab 10. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Menguji nilai RMSE hanya pada data latih (in-sample) sehingga mengabaikan overfitting.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Terdistribusi Paralel (PDC) dan Kestabilan Lyapunov Bersama</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengendali fuzzy linear lokal u = −Σ h_i K_i x yang berbagi fungsi keanggotaan dengan model plant TS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan syarat cukup kestabilan menggunakan matriks Lyapunov bersama P &gt; 0.</p>
  <h4>Poin bahasan</h4><ul><li>Arsitektur PDC: setiap sub-model lokal (A_i, B_i) dipasangkan dengan gain K_i.</li><li>Dinamika loop tertutup x' = Σ_i Σ_j h_i h_j (A_i − B_i K_j) x.</li><li>Syarat cukup kestabilan Tanaka–Sugeno: ada P = P^T &gt; 0 sehingga G_ii^T P + P G_ii &lt; 0 dan [(G_ij+G_ji)/2]^T P + P [(G_ij+G_ji)/2] &lt; 0.</li><li>Keunggulan TS terhadap Mamdani dalam sertifikasi kestabilan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_ij = A_i − B_i K_j; kandidat V(x) = x^T P x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) rancang gain K_i untuk tiap (A_i, B_i) via pole placement/LQR; (2) periksa seluruh kondisi ketidaksamaan matriks G_ii dan pasangan silang G_ij + G_ji dengan satu matriks P &gt; 0 yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sub-model skalar A_1 = 1, B_1 = 1 dan A_2 = 2, B_2 = 1 dengan K_1 = 3, K_2 = 4 memberi G_11 = −2 &lt; 0, G_22 = −2 &lt; 0, serta suku silang (G_12 + G_21)/2 = [(1−4) + (2−3)]/2 = (−3 − 1)/2 = −2 &lt; 0. Untuk P = 1 &gt; 0, seluruh kondisi 2 G P = −4 &lt; 0 terpenuhi sehingga sistem TS stabil eksponensial global. Latihan: periksa apakah kestabilan masih terjaga jika B_2 = 2 (gunakan K_1 = 3, K_2 = 2).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian berbasis LMI (Linear Matrix Inequality) lanjutan dengan solver numerik hanya diuraikan konsepnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Teori Lyapunov Bab 3D dengan sistem TS Bab 8B. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132; Khalil (2002), Nonlinear Systems (ed. 3), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kestabilan masing-masing sub-model lokal G_ii &lt; 0 otomatis menjamin kestabilan sistem interpolasi secara keseluruhan tanpa menguji suku silang G_ij.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kinerja dan Pemilihan antara Mamdani vs TS</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks keputusan kuantitatif untuk memilih Mamdani atau Takagi–Sugeno pada proyek rekayasa mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur fuzzy yang tepat berdasarkan kemudahan interpretasi, data, dan kebutuhan pembuktian kestabilan.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan interpretabilitas aturan (Mamdani unggul).</li><li>Perbandingan efisiensi CPU dan memori (TS unggul).</li><li>Ketersediaan analisis kestabilan formal (TS + PDC unggul).</li><li>Kemudahan optimasi berbasis data (TS + ANFIS unggul).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria: komputasi, interpretabilitas, bukti kestabilan, kebutuhan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Mamdani bila aturan berasal murni dari pakar manusia dan plant lambat; gunakan TS bila kecepatan tinggi, data input-output tersedia, atau butuh bukti Lyapunov.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pengatur kecepatan motor BLDC 10 kHz (periode 100 μs) berbasis model pendulum/nonlinier, TS orde-0 dengan 9 aturan hanya butuh sekitar 9 perkalian + 1 pembagian (~2 μs), sedangkan Mamdani dengan COG 101 titik butuh ratusan mikrodetik (&gt; periode cuplik). Oleh karena itu TS jauh lebih tepat. Latihan: tentukan pilihan antara Mamdani dan TS untuk sistem pengeringan hasil pertanian berkonstanta waktu 30 menit yang aturannya dirumuskan operator senior.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan berfokus pada kontroler tertanam kelas industri dasar.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 7 dan Bab 8 sebelum masuk ke penyetelan Bab 9. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Memilih Mamdani karena populer tanpa memperhitungkan kebutuhan sertifikasi kestabilan atau batas waktu siklus 100 μs.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perancangan, Penyetelan, dan Batasan Pengendali Fuzzy</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyetelan praktis pengendali fuzzy PID-like, identifikasi sifat non-linearitas kurva permukaan kendali, risiko ledakan aturan, dan batas keabsahannya.</p>
  <details>
  <summary><h3>A. Arsitektur Fuzzy-PD, Fuzzy-PI, dan Fuzzy-PID</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan struktur integral dan derivatif klasik dengan penalaran fuzzy untuk menghilangkan galat tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih struktur Fuzzy-PD vs Fuzzy-PI vs Fuzzy-PD+I berdasarkan tipe plant dan spesifikasi galat tunak.</p>
  <h4>Poin bahasan</h4><ul><li>Fuzzy-PD: respons transien cepat tetapi menyisakan galat tunak pada plant tipe-0.</li><li>Fuzzy-PI (keluaran Δu diintegralkan): menghilangkan galat tunak tetapi lambat/rentan overshoot.</li><li>Fuzzy-PD+I paralel: menghindari ledakan aturan 3 masukan.</li><li>Pembatasan laju Δu untuk mencegah lonjakan aktuator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fuzzy-PI: u[k] = u[k−1] + Δu[k]; Fuzzy-PD+I: u = u_fuzzy(e, e') + K_i ∫ e dt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa tipe plant (ada integrator murni atau tidak); (2) bila tipe-0 dan butuh e_ss = 0, pilih Fuzzy-PI atau Fuzzy-PD+I; (3) tambahkan anti-windup pada integrator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada motor posisi (tipe-1, sudah ada 1/s dari kecepatan ke posisi), Fuzzy-PD cukup untuk memberi e_ss = 0 pada input step. Pada pemanas ruangan (tipe-0) dengan 25 aturan (5×5), jika dipakai Fuzzy-PID 3 masukan akan butuh 5^3 = 125 aturan. Dengan Fuzzy-PD+I paralel (25 aturan + 1 gain K_i), jumlah aturan tetap 25 (hemat 80%!) dan galat tunak tetap 0. Latihan: hitung penghematan aturan pada partisi 7 himpunan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada struktur 2-masukan standar industri.</p>
  <h4>Keterkaitan</h4><p>Memadukan pengetahuan PID klasik dengan fuzzy Bab 6–8. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Memakai Fuzzy-PD murni pada plant tipe-0 yang dikenai beban konstan lalu heran mengapa galat tunak tidak pernah nol.</p>
  </details>
  <details>
  <summary><h3>B. Penyetelan Sistematis Faktor Skala dan Bentuk Keanggotaan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan urutan penyetelan praktis yang cepat konvergen tanpa menebak-nebak acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan penyetelan (1) K_e &amp; K_u, (2) K_de, (3) jarak pusat himpunan untuk menekan overshoot.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan analogi K_e, K_de, K_u dengan K_p, K_d pada pengendali linear.</li><li>Dampak mempersempit pusat himpunan di sekitar nol (gain tinggi dekat target).</li><li>Prosedur uji respons step dan pemantauan sinyal kendali u(t).</li><li>Indikator jenuh (clipping) bila K_e terlalu besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gain lokal dekat nol: K_p,eff ≈ K_u · K_e; K_d,eff ≈ K_u · K_de.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) setel K_e = 1/e_max dan K_u = u_max; (2) naikkan K_de hingga overshoot turun di bawah 10%; (3) rapatkan segitiga di sekitar nol jika masih ada galat kecil; (4) verifikasi dengan gangguan step.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah Fuzzy-PD memiliki K_u = 10, K_e = 0,2, dan K_de = 0,05, sehingga gain efektif dekat nol adalah K_p,eff = 2,0 dan K_d,eff = 0,5. Jika respons terlalu lambat dan berosilasi ringan (redaman kurang), naikkan K_de dari 0,05 ke 0,10 sehingga rasio K_d,eff/K_p,eff meningkat dua kali lipat dari 0,25 s menjadi 0,50 s. Latihan: jika aktuator terus-menerus menabrak batas 10 V pada galat kecil 1°, parameter skala mana yang harus dikecilkan?</p>
  <h4>Batas Cakupan</h4><p>Prosedur penyetelan manual; optimasi evolusioner (GA/PSO) di luar cakupan inti.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep faktor skala Bab 6E. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13.</p>
  <h4>Kesalahan umum</h4><p>Mengubah bentuk fungsi keanggotaan, aturan, dan faktor skala sekaligus dalam satu percobaan sehingga sebab-akibat tidak terlacak.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan Kendali (Control Surface) dan Efek Nonlinieritas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk 3D fungsi u = f(e, e') untuk memastikan kehalusan, kemonotonan, dan tidak adanya anomali lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah sebuah pengendali fuzzy sekadar meniru PD linear atau benar-benar memberi keuntungan nonlinier.</p>
  <h4>Poin bahasan</h4><ul><li>Plot 3D permukaan kendali u(e, e').</li><li>Deteksi area datar (deadband), lonjakan tajam (chattering), atau lembah terbalik.</li><li>Keunggulan gain tinggi saat galat besar dan gain rendah (halus) dekat target (atau sebaliknya).</li><li>Kapan pengendali fuzzy seragam hanya menjadi bidang datar (setara PD linear).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Permukaan S = {(e, e', u) : u = Φ_fuzzy(e, e')}; gradien ∂u/∂e, ∂u/∂e'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit visual: (1) pastikan monotonic naik terhadap e; (2) periksa simetri ganjil Φ(−e, −e') = −Φ(e, e'); (3) pastikan tidak ada dataran datar di nol kecuali disengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali TS orde-0 dengan partisi segitiga simetris di {−1, 0, +1} dan nilai keluaran linear c = {−1, 0, +1} menghasilkan permukaan bidang datar persis u = 0,5e + 0,5e' (sama persis dengan PD linear!). Untuk memperoleh keuntungan nonlinier (cepat di awal, halus di akhir), geser pusat himpunan dalam ke ±0,3 dengan nilai keluaran c = ±0,15 sehingga kemiringan dekat nol turun menjadi 0,5 sedangkan di luar ±0,3 naik menjadi 1,21. Latihan: cek simetri ganjil untuk pasangan (0,4, −0,2) vs (−0,4, 0,2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnostik 2 masukan yang dapat diplot langsung.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori fungsi keanggotaan Bab 6B ke perilaku loop tertutup. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pengendali fuzzy lebih unggul daripada PID padahal permukaan kendalinya identik dengan bidang datar linear.</p>
  </details>
  <details>
  <summary><h3>D. Ledakan Aturan (Curse of Dimensionality) dan Reduksi Hierarkis</h3></summary>
  <p><strong>Catatan:</strong> Menangani pertumbuhan eksponensial jumlah aturan saat variabel masukan bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah aturan m^n dan merancang dekomposisi hierarkis untuk memangkas kompleksitas.</p>
  <h4>Poin bahasan</h4><ul><li>Pertumbuhan eksponensial M = m^n untuk n masukan dan m label.</li><li>Arsitektur fuzzy hierarkis (bertingkat dua).</li><li>Arsitektur single-input rule modules (SIRM).</li><li>Strategi menyederhanakan tabel dengan menggabungkan variabel korelatif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M_penuh = m^n; M_hierarkis = m^(n_1) + m^(n_2 + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: kelompokkan pasangan variabel yang paling erat kaitannya ke modul tingkat-1, lalu umpankan keluarannya bersama variabel tersisa ke modul tingkat-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 4 masukan dengan m = 5 himpunan per masukan, sistem fuzzy datar penuh membutuhkan 5^4 = 625 aturan (sulit diverifikasi pakar). Dengan struktur hierarkis 2 tingkat (masing-masing 2 masukan + 1 keluaran antara), jumlah aturan turun menjadi 5^2 + 5^2 + 5^2 = 75 aturan (penghematan 88%!), sementara tiap tabel tetap berukuran 5×5 yang mudah diaudit. Latihan: hitung pengurangan aturan untuk n = 3 masukan dengan m = 7 label.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dekomposisi struktural manual.</p>
  <h4>Keterkaitan</h4><p>Mengatasi kendala skalabilitas yang muncul pada Bab 6D. Sumber: Takagi &amp; Sugeno (1985), IEEE Trans. SMC-15(1), 116–132.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan semua sensor mentah langsung ke satu blok fuzzy tunggal tanpa analisis dimensi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kestabilan dan Kapan Tidak Memilih Kendali Fuzzy</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bukti formal pengendali fuzzy murni dan skenario kritis keselamatan di mana metode analitik lebih wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah kendali fuzzy memenuhi syarat keselamatan dan regulasi untuk suatu sistem mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Keterbatasan pembuktian kestabilan global pada Mamdani murni.</li><li>Bahaya aturan heuristik pada sistem tak stabil lingkar terbuka (open-loop unstable) seperti pesawat terbang.</li><li>Risiko perilaku tak terduga saat masukan melampaui rentang latih (ekstrapolasi).</li><li>Alternatif yang lebih aman: LQR/MPC/SMC tersertifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain validasi terverifikasi vs area luar batas (out-of-distribution).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa keselamatan: (1) apakah plant open-loop unstable? (2) apakah ada kendala keras keselamatan manusia? (3) apakah tersedia sertifikat Lyapunov/invariant set?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem pengatur suhu oven dapur (open-loop stabil, waktu tunda dominan, toleransi ±5 °C), kendali fuzzy sangat aman dan memadai. Sebaliknya, pada sistem pengereman aktif ABS atau stabilisasi drone berkecepatan tinggi dengan persyaratan sertifikasi keselamatan ketat, kendali fuzzy murni tanpa pembuktian Lyapunov TS/PDC atau fallback PID/MPC berisiko gagal saat kombinasi gangguan ekstrem tidak tercakup dalam tabel aturan. Latihan: berikan dua alasan teknis mengapa fallback ke PID tetap diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bagian II (Kendali Fuzzy) sebelum beralih ke Bagian III (Kendali Adaptif).</p>
  <h4>Keterkaitan</h4><p>Menjadi penyeimbang kritis atas optimisme fuzzy Bab 6–8. Sumber: Mamdani &amp; Assilian (1975), Int. J. Man-Machine Studies 7(1), 1–13; Khalil (2002), Nonlinear Systems (ed. 3), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logika fuzzy sebagai pengganti mutlak kendali analitik pada plant tak stabil berisiko keselamatan tinggi tanpa uji batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Estimasi Parameter Waktu Nyata (Least Squares Rekursif)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fondasi identifikasi parameter secara daring (on-line) untuk sistem yang parameternya tidak diketahui atau berubah perlahan terhadap waktu, menggunakan algoritma Least Squares Rekursif (RLS).</p>
  <details>
  <summary><h3>A. Model Linear dalam Parameter dan Formulasi Least Squares Batch</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model regresi linear dalam parameter dari persamaan beda sistem mekanis diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan dinamika sistem ARX diskret dalam bentuk y(t) = φ^T(t)θ dan menyelesaikan estimasi parameter batch dengan benar.</p>
  <h4>Poin bahasan</h4><ul><li>Representasi vektor regresor φ(t) dari masukan-keluaran terukur pada jendela waktu diskret.</li><li>Fungsi biaya kuadrat terkecil batch J(θ) = ½ Σ [y(i) − φ^T(i)θ]^2.</li><li>Penurunan persamaan normal (Φ^T Φ)θ̂ = Φ^T Y dan syarat keterbalikan matriks informasi.</li><li>Interpretasi geometris proyeksi ortogonal keluaran terukur pada ruang kolom Φ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>y(t) keluaran skalar; φ(t) ∈ R^n vektor regresor; θ ∈ R^n vektor parameter sebenarnya; θ̂ estimasi parameter; ε(t) = y(t) − φ^T(t)θ̂ galat prediksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi batch untuk N sampel: (1) susun matriks Φ berukuran N×n dengan baris ke-i berisi φ^T(i); (2) bentuk matriks Φ^T Φ dan vektor Φ^T Y; (3) periksa bilangan kondisi cond(Φ^T Φ); (4) hitung θ̂ = (Φ^T Φ)^{-1} Φ^T Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model statis gesekan kental y = b·v dengan tiga sampel (v, y) = {(1, 2,1), (2, 3,9), (3, 6,2)}. Diperoleh Φ^T Φ = 1^2 + 2^2 + 3^2 = 14 dan Φ^T Y = 1(2,1) + 2(3,9) + 3(6,2) = 28,5, sehingga b̂ = 28,5/14 = 2,0357 N·s/m. Galat kuadrat total = (2,1−2,0357)^2 + (3,9−4,0714)^2 + (6,2−6,1071)^2 = 0,0421 N^2. Latihan: tambahkan sampel (4, 8,0) dan hitung ulang b̂ secara batch.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model linear dalam parameter dengan derau pengukuran aditif; identifikasi nonlinier umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi algoritma rekursif pada Subbab B dan kendali adaptif tak langsung pada Bab 12. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan linear dalam parameter dengan linear dalam sinyal masukan; sistem nonlinier seperti y = a·sin(u) tetap linear dalam parameter a.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan dan Implementasi Algoritma Least Squares Rekursif (RLS)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah solusi batch menjadi pembaruan rekursif yang hemat memori dan siap jalan waktu nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan pembaruan RLS menggunakan Lemma Inversi Matriks dan mengimplementasikan satu iterasi numerik.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi matriks kovariansi estimasi P(t) = (Φ^T(t)Φ(t))^{-1}.</li><li>Penerapan Lemma Inversi Matriks (Woodbury) untuk menghindari inversi matriks setiap cuplik.</li><li>Perhitungan penguatan Kalman/RLS K(t), inovasi e(t), pembaruan θ̂(t), dan pembaruan P(t).</li><li>Pemilihan inisialisasi θ̂(0) = 0 dan P(0) = γI dengan γ besar (mis. 10^3–10^6).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(t) ∈ R^{n×n} matriks kovariansi simetris definit positif; K(t) ∈ R^n vektor penguatan pembaruan; e(t) = y(t) − φ^T(t)θ̂(t−1) galat inovasi satu langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma RLS per langkah t: (1) e(t) = y(t) − φ^T(t)θ̂(t−1); (2) K(t) = P(t−1)φ(t) / [1 + φ^T(t)P(t−1)φ(t)]; (3) θ̂(t) = θ̂(t−1) + K(t)e(t); (4) P(t) = [I − K(t)φ^T(t)]P(t−1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: estimasi skalar b dari θ̂(0) = 0, P(0) = 100. Pada t=1 dengan φ(1)=1, y(1)=2,1: e(1)=2,1; K(1)=100/(1+100)=0,9901; θ̂(1)=0+0,9901(2,1)=2,0792; P(1)=(1−0,9901)(100)=0,9901. Pada t=2 dengan φ(2)=2, y(2)=3,9: φ^T θ̂(1)=4,1584; e(2)=−0,2584; penyebut=1+4(0,9901)=4,9604; K(2)=1,9802/4,9604=0,3992; θ̂(2)=2,0792+0,3992(−0,2584)=1,9760; P(2)=(1−0,7984)(0,9901)=0,1996. Latihan: lanjutkan langkah t=3 dengan φ(3)=3, y(3)=6,2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada RLS standar untuk parameter konstan; penanganan parameter berubah terhadap waktu dibahas pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Mengubah solusi batch Subbab A menjadi bentuk waktu nyata. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembaruan P(t) = [I − Kφ^T]P tanpa memeriksa hilangnya simetri akibat pembulatan floating-point pada implementasi panjang.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Pelupa (Forgetting Factor) untuk Parameter Berubah Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kemampuan pelacakan estimator saat parameter fisik plant bergeser perlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih faktor pelupa λ yang sesuai dengan konstanta waktu perubahan parameter dan menghitung panjang jendela efektif.</p>
  <h4>Poin bahasan</h4><ul><li>Masalah kejenuhan penguatan (gain windup) saat P(t) → 0 pada RLS standar.</li><li>Fungsi biaya berbobot eksponensial Σ λ^{t−i} [y(i) − φ^T(i)θ]^2 dengan 0 &lt; λ ≤ 1.</li><li>Hubungan panjang memori asimtotik N_eff = 1/(1 − λ) dan trade-off kecepatan pelacakan vs kepekaan derau.</li><li>Risiko covariance windup saat sinyal eksitasi berhenti sementara λ &lt; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ ∈ (0, 1] faktor pelupa eksponensial; N_eff = 1/(1 − λ) jumlah sampel efektif dalam memori estimator; λ tipikal 0,95–0,995.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modifikasi RLS dengan faktor pelupa: (1) K(t) = P(t−1)φ(t) / [λ + φ^T(t)P(t−1)φ(t)]; (2) θ̂(t) = θ̂(t−1) + K(t)e(t); (3) P(t) = (1/λ)[I − K(t)φ^T(t)]P(t−1). Jika φ(t) ≈ 0 dalam waktu lama, bekukan pembaruan (dead-zone atau directional forgetting).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk waktu cuplik T_s = 0,05 s dan λ = 0,98, memori efektif adalah N_eff = 1/(1−0,98) = 50 sampel, setara rentang waktu 50 × 0,05 = 2,5 s. Bila λ diturunkan ke 0,90, N_eff = 10 sampel (0,5 s) sehingga pelacakan lebih cepat namun variansi estimasi akibat derau naik sekitar 5 kali lipat. Latihan: tentukan λ agar jendela efektif mendekati 4 s pada T_s = 0,02 s.</p>
  <h4>Batas Cakupan</h4><p>Membahas faktor pelupa eksponensial skalar dan pencegahannya secara praktis; algoritma Kalman filter penuh untuk random walk parameter dibahas ringkas sebagai alternatif.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan RLS Subbab B agar siap menghadapi keausan atau perubahan beban di industri. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 2 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih λ terlalu kecil (mis. 0,7) pada sinyal yang bising dan miskin eksitasi sehingga P(t) meledak secara eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Eksitasi Persisten (Persistent Excitation) dan Keteridentifikasian</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat sinyal masukan agar semua parameter tak diketahui dapat diestimasi secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah suatu sinyal uji memenuhi kondisi eksitasi persisten orde-n secara analitis atau numerik.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi eksitasi persisten: terdapat α &gt; 0, β &gt; 0, dan N sedemikian sehingga αI ≤ Σ φ(t)φ^T(t) ≤ βI.</li><li>Aturan jumlah komponen frekuensi: satu gelombang sinus cukup untuk mengidentifikasi maksimal 2 parameter.</li><li>Sinyal kaya frekuensi: PRBS (Pseudo-Random Binary Sequence), multi-sinus, dan chirp untuk identifikasi plant mekanis.</li><li>Dampak kegagalan PE terhadap konvergensi parameter menuju manifold tak unik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>α, β &gt; 0 batas spektral bawah dan atas matriks informasi; λ_min(Φ^T Φ) nilai eigen terkecil matriks informasi; PRBS sinyal biner acak semu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji PE praktis: (1) hitung jumlah parameter n pada vektor θ; (2) pastikan spektrum masukan memiliki minimal ⌈n/2⌉ frekuensi sinusoid berbeda yang berenergi cukup; (3) pantau λ_min(Σ φφ^T) &gt; 0 sepanjang jendela observasi; (4) jika λ_min mendekati nol, aktifkan proteksi atau tambahkan sinyal dither kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: identifikasi model orde-2 ARX y(t) + a_1 y(t−1) + a_2 y(t−2) = b_1 u(t−1) + b_2 u(t−2) memiliki n = 4 parameter. Satu masukan sinus u(t) = sin(ωt) hanya mengekstasi 2 mode frekuensi sehingga tidak cukup (minimal 2 frekuensi berbeda). Untuk masukan tangga konstan u(t) = c, hanya 1 parameter penguatan statis (b_1+b_2)/(1+a_1+a_2) yang dapat teridentifikasi secara unik. Latihan: tentukan jumlah minimal komponen sinusoid untuk mengidentifikasi model ARX dengan n = 6 parameter.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada syarat sinyal untuk konvergensi parameter RLS dan adaptif; optimasi desain eksperimen Fisher tingkat lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menentukan kualitas konvergensi parameter pada Subbab B–C dan kestabilan MRAC pada Bab 11–13. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 2; Slotine &amp; Li (1991), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan estimator mengidentifikasi 4 parameter dinamika motor hanya dari uji step tunggal tanpa transien berulang.</p>
  </details>
  <details>
  <summary><h3>E. Normalisasi, Proyeksi Parameter, dan Stabilitas Numerik RLS</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pengaman numerik agar estimator berjalan andal di mikrokontroler dan PLC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dead-zone, proyeksi kotak batas parameter, dan pembaruan bentuk Joseph atau faktorisasi U–D.</p>
  <h4>Poin bahasan</h4><ul><li>Risiko kehilangan sifat definit positif P(t) akibat aritmetika presisi terbatas (single-precision float).</li><li>Bentuk pembaruan Joseph yang simetris dan tahan galat pembulatan.</li><li>Proyeksi parameter θ̂ ∈ [θ_min, θ_max] berbasis batas fisik (massa &gt; 0, redaman ≥ 0).</li><li>Normalisasi regresor dan dead-zone terhadap derau pengukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>θ_min, θ_max batas fisik vektor parameter; δ_dz ambang batas dead-zone; P(t) = (P(t)+P^T(t))/2 simetrisasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist implementasi RLS embedded: (1) normalisasi φ_n = φ / √(1 + φ^T φ) bila amplitudo sinyal bervariasi lebar; (2) lewati pembaruan bila |e(t)| &lt; δ_dz; (3) proyeksi setiap elemen θ̂_i = clip(θ̂_i, θ_{i,min}, θ_{i,max}); (4) terapkan simetrisasi P ← 0,5(P + P^T) atau batas jejak trace(P) ≤ P_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada estimasi kekakuan pegas k dan redaman b dengan batas fisik k ∈ [50, 500] N/m dan b ∈ [0,5, 20] N·s/m, jika satu cuplik mengandung lonjakan derau yang menghasilkan pembaruan mentah θ̂ = [540; −0,3], maka proyeksi kotak langsung mengembalikannya ke θ̂_proj = [500; 0,5]. Dengan demikian hukum kendali berbasis θ̂ tidak pernah membagi dengan redaman negatif atau kekakuan tak masuk akal. Latihan: rancang ambang δ_dz jika deviasi standar derau sensor gaya adalah σ = 0,15 N (gunakan aturan 3σ).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengamanan algoritma RLS diskret waktu nyata; detail pemrograman floating-point spesifik perangkat keras tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan identifikasi daring sebelum masuk ke skema adaptif langsung (MRAC) pada Bab 11. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan estimasi inersia atau konstanta waktu menjadi negatif sehingga loop kendali adaptif berubah menjadi umpan balik positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kendali Adaptif Acuan Model (MRAC) dan Aturan MIT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan pengendali adaptif langsung berbasis Model Reference Adaptive Control (MRAC), membandingkan pendekatan gradien klasik (Aturan MIT) dengan hukum adaptasi berbasis Lyapunov yang menjamin kestabilan.</p>
  <details>
  <summary><h3>A. Arsitektur Dasar MRAC dan Spesifikasi Model Acuan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan struktur pengendali adaptif dengan model acuan sebagai spesifikasi performa dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram blok MRAC dan memilih model acuan orde-1 atau orde-2 yang sesuai dengan kemampuan aktuator.</p>
  <h4>Poin bahasan</h4><ul><li>Empat komponen MRAC: plant, model acuan (reference model), pengendali berparameter θ, dan mekanisme adaptasi.</li><li>Galat pelacakan e(t) = y(t) − y_m(t) sebagai pemicu pembaruan parameter.</li><li>Syarat pencocokan model (model matching condition): derajat relatif model acuan ≥ derajat relatif plant.</li><li>Perbedaan MRAC langsung (tanpa estimasi parameter plant eksplisit) dan tak langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>y_m(t) keluaran model acuan; r(t) sinyal referensi; e(t) = y(t) − y_m(t) galat pelacakan; u(t) = θ_1 r(t) − θ_2 y(t) contoh hukum kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan awal MRAC: (1) tentukan fungsi alih model acuan W_m(s) dengan waktu menetap t_s dan redaman ζ yang realistis bagi aktuator; (2) pastikan derajat relatif W_m(s) tidak lebih kecil dari plant; (3) parametrisasi hukum kendali agar terdapat nilai ideal θ* yang membuat loop tertutup identik dengan W_m(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plant motor DC orde-1 G(s) = b/(s + a) dengan a, b tidak diketahui (b &gt; 0). Dipilih model acuan W_m(s) = a_m/(s + a_m) dengan a_m = 2 rad/s (t_s 2% ≈ 4/2 = 2 s). Dengan hukum kendali u = θ_1 r − θ_2 y, diperoleh G_cl(s) = (bθ_1)/(s + a + bθ_2). Kondisi pencocokan tepat menghasilkan θ_1* = a_m/b dan θ_2* = (a_m − a)/b. Latihan: bila a = 1 dan b = 0,5, hitung nilai ideal θ_1* dan θ_2*.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur dasar MRAC SISO linear tanpa gangguan eksternal besar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil estimasi konsep adaptasi dari Bab 10 menuju kendali adaptif langsung. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih model acuan yang jauh lebih cepat dari pita lebar aktuator sehingga parameter adaptasi berosilasi karena saturasi.</p>
  </details>
  <details>
  <summary><h3>B. Aturan MIT dan Penurunan Berbasis Fungsi Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum adaptasi klasik berbasis penurunan gradien biaya kuadrat galat pelacakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hukum adaptasi Aturan MIT untuk plant penguatan tak diketahui maupun orde-1 dan mengidentifikasi batas kestabilannya.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi biaya kuadrat J(θ) = ½ e^2(θ) dan arah penurunan gradien dθ/dt = −γ ∂J/∂θ = −γ e (∂e/∂θ).</li><li>Konsep turunan sensitivitas (sensitivity derivative) ∂e/∂θ dan pendekatannya memakai model acuan.</li><li>Aturan MIT ternormalisasi untuk mengurangi ketergantungan terhadap amplitudo sinyal referensi.</li><li>Keterbatasan utama: Aturan MIT tidak selalu menjamin kestabilan global bila γ atau amplitudo r terlalu besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>γ &gt; 0 laju adaptasi (adaptation gain); ∂e/∂θ turunan sensitivitas; α &gt; 0 parameter regularisasi pada Aturan MIT ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah Aturan MIT: (1) tuliskan e(s) = W_cl(s, θ)r(s) − W_m(s)r(s); (2) turunkan ∂e/∂θ_i terhadap masing-masing parameter; (3) ganti parameter plant tak diketahui pada penyebut sensitivitas dengan parameter model acuan; (4) bentuk dθ_i/dt = −γ e (∂e/∂θ_i), atau versi ternormalisasi dθ_i/dt = −γ e φ / (α + φ^T φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penyesuaian penguatan statis y = k u dengan model acuan y_m = k_m r dan u = θ r. Galat e = (kθ − k_m)r sehingga ∂e/∂θ = k r. Dengan menyerap tanda/besaran k (diketahui tandanya &gt; 0) ke dalam γ' = γk, diperoleh dθ/dt = −γ' e r = −γ' (kθ − k_m) r^2. Jika k = 2, k_m = 4 (sehingga θ* = 2), r = 1, dan γ' = 0,5, maka dari θ(0) = 0 diperoleh dθ/dt = −0,5(2θ − 4) = 2 − θ, sehingga θ(t) = 2(1 − e^{−t}). Latihan: ulangi bila amplitudo r dinaikkan menjadi r = 5 dan hitung laju awal dθ/dt(0).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada Aturan MIT standar dan ternormalisasi; analisis bifukasi ketidakstabilan mendalam berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi historis untuk metode MRAC berbasis Lyapunov pada Subbab C. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih penguatan adaptasi γ berdasarkan satu nilai amplitudo r tanpa menyadari laju adaptasi efektif sebanding dengan r^2.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan MRAC Berbasis Kestabilan Lyapunov</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode langsung Lyapunov untuk memperoleh hukum adaptasi dengan jaminan kestabilan asimtotik galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang fungsi kandidat Lyapunov kuadratik dalam e dan θ̃ serta membuktikan lim_{t→∞} e(t) = 0.</p>
  <h4>Poin bahasan</h4><ul><li>Kesalahan parameter θ̃ = θ − θ* dan penurunan persamaan dinamika galat pelacakan.</li><li>Pemilihan fungsi Lyapunov V(e, θ̃) = ½(e^2 + (|b|/γ) θ̃^T θ̃) untuk plant orde-1.</li><li>Pembatalan suku silang yang mengandung parameter tak diketahui untuk memperoleh hukum adaptasi.</li><li>Penerapan Lemma Barbalat untuk membuktikan konvergensi galat pelacakan e(t) → 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>θ̃ = θ − θ* galat parameter; sgn(b) tanda penguatan frekuensi tinggi plant; V(e, θ̃) fungsi Lyapunov definit positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan MRAC Lyapunov orde-1 (ẏ = −ay + bu, ẏ_m = −a_m y_m + b_m r, u = θ_1 r − θ_2 y): (1) bentuk ė = −a_m e + b(θ̃_1 r − θ̃_2 y); (2) turunkan V̇ = −a_m e^2 + b e(θ̃_1 r − θ̃_2 y) + (|b|/γ)(θ̃_1 θ̇_1 + θ̃_2 θ̇_2); (3) pilih θ̇_1 = −γ sgn(b) e r dan θ̇_2 = γ sgn(b) e y sehingga V̇ = −a_m e^2 ≤ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem orde-1 dengan a_m = 4 rad/s, b &gt; 0, dan γ = 2, pada suatu saat terukur e = y − y_m = −0,5, r = 2,0, dan y = 1,5. Maka hukum adaptasi menghasilkan θ̇_1 = −2(−0,5)(2,0) = +2,0 s^{-1} (menaikkan penguatan umpan maju karena y masih tertinggal di bawah y_m) dan θ̇_2 = +2(−0,5)(1,5) = −1,5 s^{-1} (mengurangi redaman umpan balik). Nilai V̇ = −4(−0,5)^2 = −1,0 &lt; 0 menjamin energi galat menurun. Latihan: periksa tanda θ̇_1 dan θ̇_2 bila sgn(b) = −1.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembuktian MRAC derajat relatif 1 menggunakan Lyapunov; kasus derajat relatif ≥ 2 membutuhkan filter augmented error (hanya diringkas pada Subbab D).</p>
  <h4>Keterkaitan</h4><p>Menggunakan teori Lyapunov Bab 3 secara langsung untuk menjamin kestabilan adaptif. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8; Åström &amp; Wittenmark (2008), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap V̇ = −a_m e^2 ≤ 0 otomatis membuktikan parameter θ(t) konvergen ke θ* meskipun sinyal referensi r(t) tidak persisten eksitatif.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Adaptasi pada Sistem Orde Lebih Tinggi dan Kondisi SPR</h3></summary>
  <p><strong>Catatan:</strong> Memperluas MRAC berbasis Lyapunov ke sistem mekanis orde-2 dan konsep Strictly Positive Real (SPR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan definisi SPR melalui Lemma Kalman–Yakubovich–Popov (KYP) dan menyusun dinamika galat teraugmentasi.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi fungsi alih Strictly Positive Real (SPR): Re[H(jω)] &gt; 0 untuk semua ω dan derajat relatif ≤ 1.</li><li>Lemma Kalman–Yakubovich–Popov (KYP) yang menghubungkan SPR dengan matriks Lyapunov (P, Q).</li><li>Masalah ketika model acuan orde-2 tidak SPR dan teknik penyisipan filter/skema error teraugmentasi.</li><li>Aplikasi singkat pada pengendali torsi lengan robot 1-DOF dengan inersia tak diketahui.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>H(s) fungsi alih SPR; Re[H(jω)] bagian real respons frekuensi; (A_m, b_m, c_m) realisasi ruang keadaan model acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji SPR cepat untuk sistem orde-2 H(s) = (s + z)/(s^2 + p_1 s + p_2): (1) pastikan derajat relatif = 2 − 1 = 1; (2) periksa p_1, p_2, z &gt; 0 (Hurwitz); (3) periksa syarat fase −90° &lt; ∠H(jω) &lt; +90° atau secara aljabar z &lt; p_1. Jika tidak terpenuhi, gunakan keluaran kombinasi e_1 = e + c ė (perluasan sliding error) agar fungsi alih menjadi SPR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model acuan orde-2 W_m(s) = 4/(s^2 + 3s + 4) berderajat relatif 2 sehingga tidak SPR. Jika dibentuk sinyal galat terkombinasi H(s) = (s + 1)/(s^2 + 3s + 4), maka p_1 = 3, p_2 = 4, dan z = 1. Karena z = 1 &lt; p_1 = 3 serta semua koefisien positif, pada ω = 2 rad/s diperoleh H(j2) = (1 + j2)/(j6) = (2 − j)/6 dengan bagian real 2/6 = 0,333 &gt; 0. Latihan: uji apakah (s + 4)/(s^2 + 3s + 4) memenuhi syarat SPR.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan praktis SPR dan error teraugmentasi; pembuktian penuh Lemma KYP tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani MRAC orde-1 Subbab C ke kendali mekanis orde-2 dan kendali robotik. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8; Khalil (2002), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda dan fase model acuan saat merancang MRAC untuk sistem posisi massa-pegas-peredam yang berderajat relatif 2.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kualitatif dan Kuantitatif: Aturan MIT vs Lyapunov MRAC</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa transien, kebutuhan sinyal, dan keamanan operasi kedua hukum adaptasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara pendekatan gradien ternormalisasi dan hukum adaptasi Lyapunov sesuai spesifikasi keselamatan dan model plant.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan sifat jaminan kestabilan global (Lyapunov) vs lokal (Aturan MIT).</li><li>Perbandingan sensitivitas terhadap laju adaptasi γ, amplitudo sinyal referensi, dan parameter plant yang melonjak.</li><li>Kebutuhan pengetahuan tanda penguatan frekuensi tinggi sgn(b) pada kedua skema.</li><li>Pedoman simulasi uji stres sebelum penerapan di sistem mekatronika.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t_conv waktu konvergensi galat pelacakan; M_p overshoot maksimum selama adaptasi awal; γ_crit batas atas penguatan adaptasi sebelum tidak stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi komparatif: (1) uji plant dengan variasi parameter ±50%; (2) sapu nilai γ pada 3 orde besaran; (3) uji dengan sinyal tangga dan sinus multi-frekuensi; (4) bandingkan nilai IAE = ∫|e(t)|dt, puncak usaha kendali u_max, dan keberhasilan stabilitas tanpa saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji plant orde-1 ẏ = −y + 2u dengan model acuan a_m = 2, ketika referensi digandakan dari r = 1 ke r = 4 pada γ = 1, Aturan MIT tanpa normalisasi meningkatkan laju efektif sebesar 4^2 = 16 kali lipat sehingga rentan overshoot besar atau osilasi. Sebaliknya, MRAC Lyapunov menjaga V̇ = −2e^2 ≤ 0 tetap negatif untuk semua amplitudo r asalkan tidak terjadi saturasi aktuator. Latihan: susun tabel evaluasi untuk membandingkan MIT ternormalisasi vs Lyapunov MRAC pada kasus plant mengalami perubahan penguatan 2 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan difokuskan pada kondisi nominal tanpa derau sensor ekstrem; modifikasi ketahanan (σ-modification, dead-zone) dibahas khusus pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman MRAC sebelum beralih ke skema Gain Scheduling dan STR pada Bab 12. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MRAC Lyapunov tidak pernah mengalami osilasi transien; laju adaptasi γ terlalu besar tetap memicu osilasi parameter dan saturasi aktuator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Self-Tuning Regulator (STR) dan Gain Scheduling</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua pendekatan adaptasi yang paling luas dipakai di industri: Gain Scheduling untuk variasi titik operasi yang dapat diukur, dan Self-Tuning Regulator (STR) yang memadukan estimasi parameter daring dengan desain kendali otomatis.</p>
  <details>
  <summary><h3>A. Prinsip Gain Scheduling dan Pemetaan Titik Operasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan variabel penjadwal terukur untuk mengkompensasi perubahan dinamika plant yang telah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tabel penguatan (lookup table) berbasis variabel penjadwal dan melakukan interpolasi linear.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi variabel penjadwal (scheduling variable) yang berkorelasi erat dengan perubahan parameter plant.</li><li>Keunggulan Gain Scheduling: respons sangat cepat tanpa menunggu konvergensi estimator.</li><li>Keterbatasan: bersifat open-loop terhadap perubahan parameter tak terukur dan butuh pemetaan awal yang intensif.</li><li>Contoh industri: kecepatan udara pada pesawat, aliran pada penukar panas, dan beban pada turbin.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p(t) variabel penjadwal terukur; {p_1, …, p_M} titik-titik operasi kisi; K(p) matriks/vektor penguatan PID atau state-feedback hasil interpolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan Gain Scheduling: (1) identifikasi variabel p yang mengubah dinamika plant; (2) linearisasi plant di M titik operasi p_k; (3) rancang pengendali stabil K_k untuk tiap titik; (4) terapkan interpolasi halus antara titik kisi; (5) uji kestabilan saat p(t) berubah cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali proporsional K_p dijadwalkan terhadap laju aliran Q pada katup nonlinier dengan titik kisi Q_1 = 20 L/min (K_p1 = 1,8) dan Q_2 = 50 L/min (K_p2 = 0,9). Saat sensor aliran membaca Q = 35 L/min, interpolasi linear menghasilkan K_p(35) = 1,8 + [(35−20)/(50−20)](0,9−1,8) = 1,8 − 0,45 = 1,35. Latihan: hitung K_p pada Q = 42 L/min dengan interpolasi linear yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gain scheduling linear per titik; jaminan kestabilan LPV (Linear Parameter Varying) melalui LMI berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif praktis paling sederhana sebelum menerapkan estimasi daring pada Subbab B. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 1 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perpindahan penguatan secara diskret (hard switching) antar-zona tanpa interpolasi sehingga menimbulkan lonjakan torsi atau tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kepastian Setara (Certainty Equivalence) dan Arsitektur STR</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan estimator parameter daring dengan blok perancangan pengendali otomatis secara tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur STR tak langsung (indirect) dan langsung (direct) serta merinci blok aliran datanya.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip Certainty Equivalence (CE): desain kendali memakai θ̂(t) seolah-olah sama dengan parameter sejati θ.</li><li>Diagram blok STR tak langsung: estimator RLS → sintesis pole placement/LQR → hukum kendali.</li><li>Diagram blok STR langsung: reparametrisasi model agar estimator langsung memperbarui parameter pengendali.</li><li>Peran pemisahan skala waktu antara laju adaptasi estimator dan pita lebar loop tertutup.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>θ̂(t) vektor parameter hasil estimasi; K(θ̂) penguatan pengendali hasil sintesis; z^{-1} operator geser mundur diskret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus eksekusi STR tak langsung pada setiap langkah waktu k: (1) ukur u(k−1), y(k); (2) perbarui θ̂(k) memakai RLS (Bab 10); (3) hitung parameter pengendali dari θ̂(k) menggunakan aturan pole placement; (4) terapkan sinyal kendali u(k) yang dibatasi saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plant orde-1 diskret y(k) = −a y(k−1) + b u(k−1) ingin ditempatkan kutub tertutupnya di z_d = 0,5 memakai umpan balik u(k) = t_0 r(k) − s_0 y(k). Persamaan karakteristik tertutup adalah z + (a + b s_0) = 0, sehingga s_0 = (z_d − a)/b = (−0,5 − a)/b dan t_0 = (1 + a + b s_0)/b = 0,5/b. Bila RLS mengestimasi â = −0,8 dan b̂ = 0,4, maka s_0 = (−0,5 + 0,8)/0,4 = 0,75 dan t_0 = 0,5/0,4 = 1,25. Latihan: hitung ulang s_0 dan t_0 jika â bergeser ke −0,6 dan b̂ = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Membahas formulasi CE diskret dasar untuk plant berfasa minimum tanpa penundaan waktu tak diketahui.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan algoritma RLS Bab 10 ke dalam loop tertutup penuh. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai langsung nilai b̂ ≈ 0 pada langkah inisialisasi awal sehingga terjadi pembagian dengan nol saat menghitung s_0 dan t_0.</p>
  </details>
  <details>
  <summary><h3>C. STR Berbasis Pole Placement (Diophantine Equation)</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengendali RST (Reference-Signal-Tracking) adaptif melalui penyelesaian persamaan polinomial Diophantine.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun polinomial R, S, dan T untuk menentukan respons servo dan regulator secara terpisah.</p>
  <h4>Poin bahasan</h4><ul><li>Struktur pengendali dua derajat kebebasan R(q)u(t) = T(q)u_c(t) − S(q)y(t).</li><li>Persamaan Diophantine AR + BS = A_0 A_m yang menghubungkan model ARX dengan polinomial karakteristik tertutup.</li><li>Pemilihan polinomial pengamat A_0(q) dan polinomial model acuan A_m(q).</li><li>Pembatalan nol plant yang stabil vs pencegahan pembatalan nol non-minimum phase.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>A(q), B(q) polinomial plant; R(q), S(q), T(q) polinomial pengendali; A_0(q) polinomial observer; A_m(q) polinomial karakteristik yang diinginkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pole placement RST: (1) faktorkan B = B^+ B^- dengan B^+ berisi nol stabil terbatalkan; (2) susun derajat R, S minimal agar persamaan Diophantine A R' + B^- S = A_0 A_m memiliki solusi unik; (3) selesaikan sistem persamaan linear Sylvester; (4) bentuk R = B^+ R' dan T = A_0 A_m(1)/B^-(1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plant A(q) = q − 0,8, B(q) = 0,5 (tanpa nol). Target A_m(q) = q − 0,4 dan A_0(q) = 1. Dengan R = 1 dan S = s_0, persamaan Diophantine memberi (q − 0,8)(1) + 0,5 s_0 = q − 0,4 ⇒ s_0 = 0,4/0,5 = 0,8. Selanjutnya T = A_m(1)/B(1) = (1−0,4)/0,5 = 1,2. Jadi hukum kendali adalah u(k) = 1,2 u_c(k) − 0,8 y(k). Latihan: verifikasi bahwa penguatan DC loop tertutup sama dengan 1,0.</p>
  <h4>Batas Cakupan</h4><p>Difokuskan pada kasus derajat rendah tanpa gangguan stokastik berwarna (model ARMAX penuh tidak dibahas).</p>
  <h4>Keterkaitan</h4><p>Memperluas pole placement sederhana Subbab B ke arsitektur RST industri. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membatalkan nol plant yang berada di luar lingkaran satuan (|z| &gt; 1) sehingga menimbulkan mode internal tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Auto-Tuning PID Berbasis Metode Relay Feedback</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik frekuensi kritis plant secara aman tanpa membuat sistem tidak stabil untuk penyetelan PID otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan kritis K_u dan periode osilasi T_u dari uji relay Åström–Hägglund serta menyusun parameter PID.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip uji relay umpan balik dengan amplitudo relai ±d yang menghasilkan osilasi siklus batas stabil.</li><li>Pendekatan fungsi deskriptif (describing function) untuk penguatan kritis K_u = 4d/(πa).</li><li>Aturan penyetelan Ziegler–Nichols atau Tyreus–Luyben untuk menurunkan K_p, T_i, dan T_d.</li><li>Keunggulan dibanding uji Ziegler–Nichols klasik: amplitudo osilasi terkendali oleh d.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d amplitudo keluaran relai; a amplitudo gelombang sinus fundamental keluaran plant; K_u penguatan kritis; T_u periode osilasi kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur auto-tuning relay: (1) alihkan loop ke mode relai u = ±d (tambahkan histeresis kecil ε untuk tolak derau); (2) tunggu 3–5 siklus hingga osilasi stasioner; (3) ukur periode T_u dan amplitudo puncak a; (4) hitung K_u = 4d/(πa); (5) hitung parameter PID, misalnya Ziegler–Nichols klasik: K_p = 0,6K_u, T_i = 0,5T_u, T_d = 0,125T_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji pemanas ruangan menggunakan relai ±d = ±10% daya, teramati osilasi stabil berperiode T_u = 40 s dengan amplitudo suhu a = 1,5 °C. Penguatan kritis adalah K_u = 4(10)/(π × 1,5) = 40/4,7124 = 8,488 %/°C. Menggunakan aturan Ziegler–Nichols klasik: K_p = 0,6 × 8,488 = 5,093 %/°C, T_i = 0,5 × 40 = 20 s, dan T_d = 0,125 × 40 = 5 s. Latihan: hitung parameter PI memakai rumus Ziegler–Nichols (K_p = 0,45K_u, T_i = 0,83T_u).</p>
  <h4>Batas Cakupan</h4><p>Cocok untuk plant stabil atau berintegrator tunggal yang dapat menerima osilasi kecil sesaat selama kalibrasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode STR kontinu dengan prosedur commissioning awal praktis di industri proses. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan histeresis relai pada sensor yang bising sehingga terjadi switching sangat cepat (chattering) di sekitar setpoint.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Arsitektur: Gain Scheduling vs STR vs MRAC</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks keputusan praktis untuk memilih strategi adaptif berdasarkan karakteristik plant dan data operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur kendali adaptif terbaik untuk kasus mekanis atau termofluida nyata dengan argumen teknis terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Kriteria pemilihan: keterukuran sumber variasi parameter, kecepatan perubahan, ketersediaan model awal, dan syarat keselamatan.</li><li>Gain Scheduling untuk variasi terukur dan dapat dipetakan; STR untuk variasi lambat dengan model ARX; MRAC untuk pelacakan cepat model acuan.</li><li>Pertimbangan biaya komputasi dan kemudahan sertifikasi/audit keselamatan di industri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p(t) variabel penjadwal; N_par jumlah parameter tak diketahui; T_adapt skala waktu adaptasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) jika penyebab perubahan parameter dapat diukur langsung (kecepatan, suhu, beban) dan repeatable → pilih Gain Scheduling; (2) jika parameter bergeser lambat tak terukur dan plant mudah diidentifikasi ARX → pilih STR; (3) jika dibutuhkan pelacakan lintasan ketat tanpa langkah sintesis polinomial berulang → pilih MRAC berbasis Lyapunov.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali kecepatan mesin mobil berbahan bakar yang dinamikanya berubah tajam terhadap putaran RPM dan tekanan manifold (keduanya terukur oleh sensor) paling tepat memakai Gain Scheduling karena respons transiennya instan dan mudah divalidasi. Sebaliknya, pengendali suhu tungku pembakaran dengan penumpukan kerak lambat selama berhari-hari lebih cocok memakai auto-tuning PID berkala atau STR dengan faktor pelupa tinggi λ = 0,995. Latihan: tentukan arsitektur terbaik untuk lengan robot pengangkat beban yang massanya berganti-ganti tak terukur setiap siklus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan tingkat sistem; integrasi ke optimasi berbatas (MPC) mulai dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Merangkum keluarga adaptif Bab 10–12 sebelum menguji ketahanannya di Bab 13. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 1 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan STR penuh pada aplikasi di mana variabel penjadwal sudah terukur dengan baik, sehingga menambah risiko ketidakstabilan adaptasi yang tidak perlu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kestabilan, Ketahanan, dan Batas Implementasi Kendali Adaptif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji fenomena kegagalan nyata pada pengendali adaptif—seperti parameter drift akibat derau dan dinamika tak termodel—serta modifikasi robust untuk menjamin operasi industri yang aman.</p>
  <details>
  <summary><h3>A. Parameter Drift akibat Gangguan dan Dinamika Tak Termodel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem adaptif ideal dapat gagal secara mengejutkan saat menghadapi derau kecil (contoh Rohrs).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi mekanisme parameter drift ketika tidak ada eksitasi persisten dan gangguan beban selalu aktif.</p>
  <h4>Poin bahasan</h4><ul><li>Mekanisme feedback integral pada hukum adaptasi yang terus mengakumulasi galat akibat gangguan konstan atau derau frekuensi tinggi.</li><li>Pelajaran klasik dari contoh lawan Rohrs (Rohrs' counterexample) mengenai dinamika parasitik frekuensi tinggi.</li><li>Fenomena bursting: periode operasi tampak tenang diikuti lonjakan ketidakstabilan sesaat.</li><li>Alasan mengapa sifat keterbatasan sinyal (boundedness) tidak otomatis terjamin tanpa modifikasi robust.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d(t) gangguan eksternal terbatas; Δ(s) dinamika tak termodel (unmodeled dynamics); θ_drift laju penyimpangan parameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis risiko drift: (1) periksa apakah galat e(t) tetap bernilai tak nol di sekitar kondisi tunak akibat derau sensor; (2) periksa apakah sinyal referensi hampir konstan (PE hilang); (3) jika θ̂(t) terus berjalan satu arah tanpa perubahan fisik plant, sistem sedang mengalami drift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada MRAC orde-1 θ̇_2 = γ e y, bila sinyal referensi konstan membuat y ≈ 2,0 namun terdapat bias derau sensor kecil sehingga e rata-rata ≈ +0,02 selama t = 500 s dengan γ = 0,5, maka parameter θ_2 akan bergeser sebesar Δθ_2 = 0,5 × 0,02 × 2,0 × 500 = +10,0 satuan tanpa alasan fisik apa pun hingga akhirnya memicu osilasi keras (bursting). Latihan: hitung besar drift setelah t = 100 s jika bias derau e turun menjadi 0,005.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan bersifat mekanistik dan analitis ringkas; pembuktian lengkap contoh Rohrs berdimensi tinggi dirujuk ke literatur primer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan masalah praktis yang melatarbelakangi teknik proteksi pada Subbab B–D. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 6; Slotine &amp; Li (1991), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menguji kendali adaptif hanya dengan simulasi tanpa derau dan tanpa aktuator ordo lebih tinggi, lalu menyimpulkan siap diterapkan di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Modifikasi Kebocoran (σ-Modification dan e-Modification)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan suku redaman pada hukum adaptasi untuk mencegah pertumbuhan parameter tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan σ-modification (Ioannou–Kokotovic) dan e-modification pada persamaan pembaruan parameter.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum adaptasi σ-modification: θ̇ = −γ e φ − γ σ θ yang menarik parameter kembali ke nol saat e kecil.</li><li>Kelemahan σ-modification saat parameter sebenarnya θ* ≠ 0: menimbulkan galat tunak kecil.</li><li>Hukum e-modification: θ̇ = −γ e φ − γ ν |e| θ yang mematikan suku kebocoran saat galat pelacakan menuju nol.</li><li>Pemilihan bobot σ dan ν untuk menyeimbangkan ketahanan vs akurasi pelacakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>σ &gt; 0 konstanta kebocoran (leakage factor); ν &gt; 0 konstanta kebocoran berbasis galat; θ_0 nilai nominal awal (digunakan pada σ-modification terpusat: −σ(θ − θ_0)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Implementasi σ-modification terpusat: (1) tetapkan estimasi nominal θ_0 dari identifikasi awal; (2) ubah hukum adaptasi menjadi θ̇ = −γ e φ − γ σ (θ − θ_0); (3) pilih σ kecil (mis. 0,01–0,1) agar saat eksitasi aktif, suku gradien tetap mendominasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus drift Subbab A (e = 0,02, y = 2,0, γ = 0,5) dengan θ_0 = 1,0 dan σ = 0,1, kesetimbangan drift tercapai saat θ̇_2 = 0, yakni e y − σ(θ_2 − θ_0) = 0 ⇒ θ_2,ss = θ_0 + (e y)/σ = 1,0 + (0,02 × 2,0)/0,1 = 1,4. Alih-alih melonjak tanpa batas (+10,0 dalam 500 s), parameter terkunci aman di 1,4. Latihan: hitung θ_2,ss bila σ dinaikkan ke 0,2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada σ-modification dan e-modification skalar/vektor standar; analisis batas akhir UUB penuh dirujuk ke literatur.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kelemahan drift dari hukum Lyapunov ideal Bab 11. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 6; Slotine &amp; Li (1991), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai σ terlalu besar sehingga pengendali adaptif tidak mampu menyesuaikan diri terhadap perubahan nyata parameter plant.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Dead-Zone, Proyeksi Parameter, dan Normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan mekanisme pembatas berbasis ambang galat dan domain fisik yang mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lebar dead-zone dari batas atas gangguan yang diketahui dan menggabungkannya dengan proyeksi parameter.</p>
  <h4>Poin bahasan</h4><ul><li>Dead-zone adaptif: hentikan adaptasi bila |e(t)| ≤ d_0 agar derau kecil tidak memicu pembaruan.</li><li>Dead-zone halus (smooth dead-zone) untuk menghindari osilasi hidup-mati di sekitar ambang.</li><li>Operator proyeksi parameter untuk menjaga θ(t) selalu berada di dalam himpunan cembung aman Ω.</li><li>Kombinasi normalisasi sinyal agar pembaruan kebal terhadap lonjakan sesaat masukan besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_0 batas atas galat akibat derau/gangguan; Ω himpunan batas parameter fisik aman; e_dz = e − d_0 sgn(e) untuk |e| &gt; d_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perancangan dead-zone: (1) ukur atau estimasi simpangan baku derau sensor σ_n saat plant diam; (2) tetapkan ambang d_0 = 3σ_n hingga 4σ_n; (3) terapkan pembaruan hanya ketika |e(t)| &gt; d_0; (4) selipkan proyeksi kotak θ_i ∈ [θ_{i,min}, θ_{i,max}].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor posisi sudut memiliki derau Gaussian dengan simpangan baku σ_n = 0,08°. Dipilih ambang dead-zone d_0 = 3,5 × 0,08° = 0,28°. Saat plant berada di kondisi tunak dan galat hanya berfluktuasi di rentang ±0,20°, mekanisme adaptasi berhenti total (θ̇ = 0) sehingga parameter tetap bersih. Ketika gangguan beban menyebabkan galat 1,28°, galat efektif pemicu adaptasi adalah e_dz = 1,28° − 0,28° = 1,00°. Latihan: hitung galat efektif e_dz ketika galat terukur e = −0,78°.</p>
  <h4>Batas Cakupan</h4><p>Menangani gangguan terbatas yang besarnya dapat diestimasi; tidak menggantikan penapisan sinyal (low-pass filter) pada derau berfrekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan dengan teknik σ-modification Subbab B dan RLS Bab 10. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan d_0 terlalu besar sehingga sistem adaptif kehilangan akurasi pelacakan pada kondisi beban nominal.</p>
  </details>
  <details>
  <summary><h3>D. Anti-Windup dan Penanganan Saturasi Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Mencegah rusaknya estimasi dan parameter adaptasi saat aktuator mencapai batas fisik (gaya, torsi, atau bukaan katup).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan skema modifikasi galat acuan (pseudo-control hedging) atau pembekuan adaptasi saat terjadi saturasi.</p>
  <h4>Poin bahasan</h4><ul><li>Bahaya saturasi aktuator pada MRAC: estimator mengira plant tiba-tiba melemah sehingga menaikkan penguatan secara berlebihan.</li><li>Konsep sinyal defisit saturasi Δu = u_sat − u_cmd.</li><li>Teknik Pseudo-Control Hedging (PCH): memodifikasi dinamika model acuan sebesar Δu saat aktuator jenuh.</li><li>Alternatif sederhana: membekukan hukum adaptasi dan RLS saat u_sat ≠ u_cmd.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u_cmd sinyal perintah pengendali; u_sat sinyal aktual setelah dibatasi [u_min, u_max]; Δu = u_sat − u_cmd defisit kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pembekuan adaptasi dan integrasi anti-windup: (1) hitung u_cmd dan terapkan fungsi klip u_sat = clip(u_cmd, u_min, u_max); (2) deteksi saturasi bila |u_sat − u_cmd| &gt; ε_sat; (3) jika jenuh, bekukan pembaruan θ̇ = 0 dan hentikan akumulasi estimator; (4) aktifkan kembali setelah keluar dari batas jenuh selama beberapa cuplik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aktuator motor memiliki batas torsi u_max = 10 N·m. Selama lonjakan referensi besar, pengendali meminta u_cmd = 16 N·m sehingga terjadi defisit Δu = 10 − 16 = −6 N·m. Tanpa proteksi, galat e = y − y_m tetap negatif besar dan memaksa θ_1 naik terus. Dengan menghentikan θ̇ = 0 selama u_cmd &gt; 10 N·m, parameter tetap berada di nilai nominalnya hingga motor mengejar lintasan kembali. Latihan: tuliskan logika pseudocode 4 baris untuk mengimplementasikan deteksi saturasi dengan histeresis lepas.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perlindungan tingkat hukum adaptasi; optimasi kendali eksplisit yang sejak awal memperhitungkan batas u_min/u_max dibahas pada Bab 14–16 (MPC).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan kuat beralih dari kendali adaptif ke kendali prediktif berbatas (MPC) pada Bab 14. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tetap menjalankan estimator RLS dengan masukan terhitung u_cmd alih-alih masukan aktual terbatasi u_sat yang benar-benar diterima plant.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Supervisor, Watchdog, dan Kepatuhan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun lapisan pengawas (safety jacket) agar sistem kendali adaptif layak beroperasi di lingkungan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang state machine pengawas dengan mode normal, adaptasi beku, dan fallback ke pengendali tetap teruji.</p>
  <h4>Poin bahasan</h4><ul><li>Konsep supervisor loop ganda (dual-loop safety supervisory control) untuk aplikasi kritis.</li><li>Indikator kesehatan estimator: bilangan kondisi P(t), laju perubahan |θ̇|, residu prediksi, dan deteksi saturasi.</li><li>Transisi otomatis ke pengendali cadangan linear (safe PID/LQR fallback) jika anomali terdeteksi.</li><li>Pencatatan log (audit trail) perubahan parameter untuk keperluan inspeksi dan sertifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>cond(P) bilangan kondisi matriks kovariansi; θ_safe parameter pengendali cadangan tersertifikasi; T_wd batas waktu watchdog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa lapisan pengawas: (1) pastikan residu inovasi |e(t)| &lt; e_max; (2) periksa seluruh parameter berada di dalam batas fisik Ω; (3) periksa laju perubahan |θ_i(k) − θ_i(k−1)| ≤ Δθ_max; (4) jika salah satu dilanggar selama N_fault cuplik berurutan, kunci alarm dan alihkan ke mode bumpless transfer menuju θ_safe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem kemudi otomatis, batas perubahan penguatan adalah Δθ_max = 0,05/cuplik dan batas N_fault = 3 cuplik berturut-turut (pada T_s = 10 ms). Jika sebuah lonjakan sensor merusak estimasi selama 1 cuplik, filter N_fault menahan alarm palsu. Jika anomali bertahan ≥ 30 ms, supervisor segera mengalihkan kendali ke pengendali PID tetap θ_safe yang telah lolos uji stabilitas statis. Latihan: sebutkan 3 metrik log yang wajib disimpan untuk investigasi kegagalan pasca-operasi.</p>
  <h4>Batas Cakupan</h4><p>Kerangka konseptual lapisan pengawas; standar sertifikasi keselamatan spesifik industri (seperti ISO 26262 atau IEC 61508) tidak dibahas secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Kendali Adaptif (Bab 10–13) dan membuka transisi menuju Kendali Prediktif Model (MPC) pada Bab 14. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan algoritma adaptif langsung di pabrik tanpa tombol bypass atau mekanisme fallback ke pengendali tetap yang stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konsep Dasar Kendali Prediktif Model (MPC) dan Receding Horizon</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan paradigma Model Predictive Control (MPC), yang mengganti hukum kendali statis dengan penyelesaian optimasi berbatas secara berulang pada horison waktu bergerak.</p>
  <details>
  <summary><h3>A. Prinsip Receding Horizon dan Analogi Mengemudi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gagasan inti MPC dalam memprediksi perilaku masa depan dan menerapkan hanya langkah kendali pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental antara optimasi open-loop sekali jalan dan mekanisme umpan balik receding horizon.</p>
  <h4>Poin bahasan</h4><ul><li>Empat tahap pada setiap waktu cuplik k: ukur keadaan x(k), prediksi lintasan masa depan, optimalkan urutan kendali, terapkan u(k) saja.</li><li>Analogi mengemudi mobil: melihat jauh ke depan sejauh horison prediksi namun hanya memutar setir saat ini.</li><li>Peran umpan balik implisit: pembaruan pengukuran pada langkah k+1 otomatis mengoreksi gangguan dan ketidakcocokan model.</li><li>Perbedaan horison prediksi N_p dan horison kendali N_u (dengan N_u ≤ N_p).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N_p horison prediksi (prediction horizon); N_u horison kendali (control horizon); u*(k|k) aksi kendali optimal pertama yang diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus kerja receding horizon pada langkah k: (1) peroleh x(k) dari sensor atau pengamat; (2) selesaikan masalah optimasi untuk urutan {u(k|k), …, u(k+N_u−1|k)} di sepanjang N_p; (3) terapkan hanya u(k) = u*(k|k) ke aktuator; (4) geser jendela waktu ke k+1 dan ulangi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengendali suhu reaktor dengan T_s = 1 menit, dipilih N_p = 20 langkah (20 menit ke depan) dan N_u = 5 langkah (hanya 5 aksi kendali pertama yang bebas berubah, sisanya diasumsikan konstan). Pada t = 10 menit, optimasi menghasilkan urutan daya pemanas [65%, 60%, 55%, 52%, 50%]. Hanya 65% yang dikirim ke pemanas pada menit ke-10; pada menit ke-11 seluruh optimasi dihitung ulang menggunakan suhu terukur baru. Latihan: sebutkan dampak komputasi dan performa jika N_u diperkecil dari 5 menjadi 2 sementara N_p tetap 20.</p>
  <h4>Batas Cakupan</h4><p>Membahas prinsip konseptual receding horizon dalam waktu diskret; formulasi matriks optimasi QP dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan penanganan saturasi secara ad-hoc pada Bab 13D. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan seluruh urutan optimal open-loop selama N_u langkah sekaligus tanpa membaca ulang sensor, sehingga kehilangan ketahanan terhadap gangguan.</p>
  </details>
  <details>
  <summary><h3>B. Model Prediksi Ruang Keadaan Diskret</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan prediksi berjenjang untuk memperkirakan evolusi keadaan dan keluaran N_p langkah ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan prediksi rekursif x(k+j|k) dari model ruang keadaan diskret linear.</p>
  <h4>Poin bahasan</h4><ul><li>Model diskret waktu linear: x(k+1) = A x(k) + B u(k), y(k) = C x(k).</li><li>Notasi prediksi kondisional x(k+j|k) yang berarti keadaan pada waktu k+j yang diprediksi dari informasi pada waktu k.</li><li>Ekspansi rekursif untuk j = 1, 2, …, N_p menghasilkan pemisahan respons bebas (free response) dan respons paksa (forced response).</li><li>Penggunaan model inkremental Δu(k) = u(k) − u(k−1) untuk mendapatkan aksi integral tanpa offset.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>A ∈ R^{n×n}, B ∈ R^{n×m}, C ∈ R^{p×n} matriks sistem diskret; x(k+j|k) prediksi keadaan; Δu(k) perubahan sinyal kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspansi prediksi: (1) j=1: x(k+1|k) = A x(k) + B u(k|k); (2) j=2: x(k+2|k) = A^2 x(k) + AB u(k|k) + B u(k+1|k); (3) secara umum x(k+j|k) = A^j x(k) + Σ_{i=0}^{j−1} A^{j−1−i} B u(k+i|k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem skalar x(k+1) = 0,8 x(k) + 0,5 u(k) dengan keadaan awal x(0) = 10 dan kandidat masukan u(0) = −4, u(1) = −2, diperoleh x(1|0) = 0,8(10) + 0,5(−4) = 6,0 dan x(2|0) = 0,8(6,0) + 0,5(−2) = 3,8. Respons bebasnya adalah 0,8^2(10) = 6,4, sedangkan kontribusi respons paksanya adalah 0,8(0,5)(−4) + 0,5(−2) = −1,6 − 1,0 = −2,6, dan 6,4 − 2,6 = 3,8. Latihan: hitung x(3|0) bila u(2) = −1.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada model ruang keadaan linear invariansi waktu (LTI); prediksi model nonlinier (NMPC) disinggung ringkas pada Bab 16–18.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan penyusun matriks prediksi padat F dan Φ pada Bab 15. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku feedthrough D pada sistem diskret yang memiliki transmisi langsung atau mencampurkan konvensi indeks u(k) dan u(k−1).</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Biaya, Penalti Keadaan Terminal, dan Trade-Off Performa</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sasaran optimasi yang menyeimbangkan akurasi pelacakan dengan penghematan usaha kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi biaya kuadratik sepanjang horison dan menjelaskan peran fisik matriks bobot Q, R, dan Q_f.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi biaya kuadratik: J = Σ_{j=0}^{N_p−1} [x^T Q x + u^T R u] + x^T(N_p) Q_f x(N_p).</li><li>Arti fisik matriks Q (penalti deviasi keadaan/keluaran) dan R (penalti besar/laju usaha kendali).</li><li>Peran krusial biaya terminal Q_f dalam meniru ekor tak hingga (infinite horizon) untuk menjaga stabilitas.</li><li>Dampak rasio Q/R terhadap kecepatan respons dan beban energi aktuator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Q ≽ 0 matriks bobot keadaan; R ≻ 0 matriks bobot masukan; Q_f ≽ 0 matriks bobot terminal (umumnya solusi Persamaan Riccati Diskret).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman penyusunan fungsi biaya: (1) pastikan Q simetris semidefinit positif dan R simetris definit positif agar masalah strictly convex; (2) normalisasi setiap bobot menggunakan kuadrat nilai batas maksimumnya (aturan Bryson: Q_ii = 1/x_{i,max}^2, R_jj = 1/u_{j,max}^2); (3) pilih Q_f sebagai solusi P_∞ dari Discrete Algebraic Riccati Equation (DARE).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem suspensi aktif memiliki batas simpangan pegas x_{1,max} = 0,05 m dan batas gaya aktuator u_{max} = 2.000 N. Menggunakan aturan Bryson diperoleh bobot awal q_1 = 1/(0,05)^2 = 400 m^{-2} dan r = 1/(2.000)^2 = 2,5×10^{-7} N^{-2}. Normalisasi ini mencegah gaya bernilai ribuan mendominasi simpangan yang bernilai sentimeter. Latihan: hitung ulang bobot q_1 dan r bila batas simpangan diperketat menjadi 0,025 m dan batas gaya 1.000 N.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi biaya kuadratik L2; biaya ekonomi non-kuadratik (Economic MPC) hanya disinggung sebagai topik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memperluas biaya LQR klasik menuju formulasi berbatas Bab 15. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih R = 0 sehingga sinyal kendali mengalami perubahan ekstrem (deadbeat/ringing) dan merusak aktuator mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Representasi Kendala Fisik dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan batasan nyata perangkat keras dan keselamatan secara eksplisit ke dalam masalah optimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan batas amplitudo, laju perubahan aktuator, dan batas keselamatan keluaran menjadi pertidaksamaan linear.</p>
  <h4>Poin bahasan</h4><ul><li>Kendala amplitudo masukan: u_min ≤ u(k) ≤ u_max (batas torsi, tegangan, bukaan katup).</li><li>Kendala laju perubahan masukan: Δu_min ≤ u(k) − u(k−1) ≤ Δu_max (mencegah kejut mekanis dan keausan).</li><li>Kendala keadaan dan keluaran: y_min ≤ y(k) ≤ y_max (batas suhu, tekanan, ruang gerak mekanis).</li><li>Kendala keras (hard constraints) pada masukan vs kendala lunak (soft constraints) dengan variabel slack pada keluaran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u_min, u_max batas amplitudo; Δu_min, Δu_max batas laju; ε ≥ 0 variabel slack; ρ bobot penalti pelanggaran kendala lunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah formulasi kendala: (1) tuliskan kendala keras wajib untuk batas fisik aktuator; (2) tuliskan kendala keluaran/keadaan dengan menambahkan variabel slack ε ≥ 0 menjadi y_min − ε ≤ y ≤ y_max + ε; (3) tambahkan penalti ρ ε^2 + s ε pada fungsi biaya agar optimasi tetap feasible saat terjadi gangguan mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup pengatur aliran memiliki rentang bukaan 0%–100% dan kecepatan gerak maksimum 10%/s. Pada waktu cuplik T_s = 0,5 s, kendala laju per langkah menjadi −5% ≤ Δu(k) ≤ +5%. Bila posisi sebelumnya u(k−1) = 78%, maka pada langkah k kendala efektifnya adalah 73% ≤ u(k) ≤ 83%. Latihan: tentukan rentang kendala efektif u(k) jika u(k−1) = 97%.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendala pertidaksamaan linear cembung; kendala non-cembung seperti penghindaran rintangan poligonal kompleks dibahas singkat di Bab 17–18.</p>
  <h4>Keterkaitan</h4><p>Menjadi keunggulan utama MPC atas kendali adaptif dan LQR klasik. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan semua batas suhu/jarak sebagai kendala keras tanpa slack sehingga satu lonjakan gangguan menyebabkan optimizer gagal (infeasible).</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan Keterbatasan MPC dibanding PID, LQR, dan Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan MPC secara objektif di dalam peta besar strategi kendali modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kesiapan penerapan MPC terhadap PID, LQR, dan kendali adaptif pada sistem teknik mesin nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Kelebihan MPC: penanganan sistematis MIMO, interaksi variabel kuat, kendala eksplisit, dan kemampuan feed-forward terencana.</li><li>Keterbatasan MPC: beban komputasi waktu nyata, ketergantungan pada akurasi model, dan kerumitan penyetelan banyak parameter.</li><li>Hubungan reduksi: MPC linear tanpa kendala dengan horison tak hingga identik dengan LQR.</li><li>Kriteria kapan PID tetap menjadi pilihan paling efisien.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t_comp waktu komputasi optimizer per cuplik; T_s periode cuplik sistem (wajib memenuhi t_comp &lt; T_s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan: gunakan MPC apabila (1) plant bersifat MIMO dengan kopling kuat, (2) operasi dekat dengan batas keselamatan/aktuator, (3) lintasan referensi masa depan diketahui (mis. kontur CNC atau rute kendaraan), dan (4) prosesor mampu menyelesaikan optimasi jauh di bawah T_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengendali proses kimia lambat (T_s = 10 s) dengan 4 masukan, 4 keluaran, dan batas ketat tekanan serta suhu, MPC menyelesaikan masalah dalam ~20 ms (hanya 0,2% dari T_s) dan meningkatkan margin efisiensi secara signifikan dibanding 4 loop PID terpisah. Sebaliknya, pada loop arus motor FOC (T_s = 50 μs), PID dengan anti-windup lebih realistis daripada QP daring konvensional. Latihan: identifikasi satu sistem mekanis di sekitar Anda yang memiliki referensi masa depan diketahui sehingga cocok untuk MPC.</p>
  <h4>Batas Cakupan</h4><p>Analisis pada level pemilihan arsitektur; detail matematis konversi ke QP dibahas tuntas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Membuka gerbang ke formulasi komputasi MPC pada Bab 15–16. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MPC untuk loop SISO sederhana yang jauh dari batas kendala sehingga menambah beban perawatan tanpa peningkatan performa berarti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Formulasi Optimasi MPC Linear Tanpa dan Dengan Kendala</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan konversi masalah kendali prediktif linear menjadi bentuk standar Quadratic Programming (QP) padat (condensed) maupun jarang (sparse) serta membahas syarat optimalitas KKT.</p>
  <details>
  <summary><h3>A. Penyusunan Matriks Prediksi Padat (Condensed Formulation)</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi variabel keadaan masa depan agar variabel keputusan hanya berupa urutan sinyal kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk vektor keluaran prediksi Y dan matriks F, Φ untuk horison pendek N_p.</p>
  <h4>Poin bahasan</h4><ul><li>Menumpuk vektor keadaan masa depan X = [x(k+1|k); …; x(k+N_p|k)] dan vektor masukan U = [u(k|k); …; u(k+N_p−1|k)].</li><li>Persamaan matriks prediksi X = F x(k) + Φ U dengan F berisi pangkat matriks A dan Φ matriks Toeplitz blok bawah segitiga.</li><li>Substitusi ke dalam fungsi biaya kuadratik untuk memperoleh bentuk standar J(U) = ½ U^T H U + g^T(x(k)) U + c.</li><li>Keunggulan formulasi padat untuk N_p kecil dan kelemahannya (matriks H menjadi padat) untuk N_p besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X vektor prediksi keadaan; U vektor urutan masukan; H matriks Hessian simetris definit positif; g(x(k)) vektor gradien linear terhadap keadaan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kondensasi: (1) bangun F = [A; A^2; …; A^{N_p}]; (2) bangun matriks blok bawah segitiga Φ dari A^{j−1−i}B; (3) bentuk Q̄ = diag(Q, …, Q, Q_f) dan R̄ = diag(R, …, R); (4) hitung H = 2(Φ^T Q̄ Φ + R̄) dan g(x(k)) = 2 Φ^T Q̄ F x(k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem skalar x(k+1) = 0,8x(k) + 0,5u(k), N_p = 2, Q = Q_f = 1, R = 0,25. Diperoleh F = [0,8; 0,64] dan Φ = [[0,5, 0], [0,4, 0,5]]. Maka Φ^T Φ = [[0,41, 0,20], [0,20, 0,25]] sehingga H = 2(Φ^T Φ + 0,25I) = [[1,32, 0,40], [0,40, 1,00]]. Matriks H simetris definit positif karena H_11 = 1,32 &gt; 0 dan det(H) = 1,32 − 0,16 = 1,16 &gt; 0. Latihan: hitung vektor gradien g(x(0)) apabila x(0) = 5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada formulasi padat untuk sistem LTI; struktur jarang (sparse) dibandingkan pada Subbab D.</p>
  <h4>Keterkaitan</h4><p>Mengubah persamaan rekursif Bab 14B menjadi masalah optimasi standar QP. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 2 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung H tanpa memastikan Q̄ ≽ 0 dan R̄ ≻ 0 sehingga H kehilangan sifat definit positif dan solusi QP menjadi tidak unik.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Analitik MPC Tanpa Kendala dan Kaitan dengan LQR</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan optimasi MPC tanpa batas secara tertutup dan membuktikan struktur umpan balik linearnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan penguatan umpan balik MPC K_MPC dari matriks H dan Φ^T Q̄ F serta memverifikasi kestabilannya.</p>
  <h4>Poin bahasan</h4><ul><li>Kondisi optimalitas orde pertama ∇_U J(U) = H U + g(x(k)) = 0.</li><li>Solusi optimal global U* = −H^{-1} Φ^T Q̄ F x(k) (selama H ≻ 0).</li><li>Ekstraksi aksi pertama u*(k) = [I_m, 0, …, 0] U* = −K_MPC x(k).</li><li>Konvergensi K_MPC menuju penguatan LQR K_∞ saat N_p → ∞ atau saat Q_f = P_∞ (solusi DARE).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>K_MPC matriks penguatan umpan balik keadaan MPC; E_1 = [I_m, 0, …, 0] matriks pemilih blok masukan pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung K_MPC: (1) hitung matriks H dan F_g = 2 Φ^T Q̄ F; (2) selesaikan H^{-1} F_g (di implementasi numerik gunakan faktorisasi Cholesky); (3) ambil m baris pertama untuk membentuk K_MPC = E_1 H^{-1} F_g; (4) periksa nilai eigen matriks loop tertutup (A − B K_MPC) harus berada di dalam lingkaran satuan |λ_i| &lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan Subbab A (A=0,8, B=0,5, N_p=2, Q=Q_f=1, R=0,25, H=[[1,32, 0,40], [0,40, 1,00]]). Diperoleh Φ^T Q̄ F = [0,5(0,8)+0,4(0,64); 0,5(0,64)] = [0,656; 0,320], sehingga F_g = [1,312; 0,640]. Dengan det(H) = 1,16, baris pertama H^{-1} adalah [1,00, −0,40]/1,16 = [0,8621, −0,3448]. Jadi K_MPC = (1,00×1,312 − 0,40×0,640)/1,16 = 1,056/1,16 = 0,9103. Kutub tertutup menjadi 0,8 − 0,5(0,9103) = 0,3448 (jauh di dalam lingkaran satuan, stabil!). Latihan: bandingkan dengan nilai K_MPC bila R dinaikkan menjadi R = 1,0.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya ketika tidak ada kendala yang aktif pada langkah k; untuk kendala aktif gunakan solver QP (Subbab C–D).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori optimasi klasik dengan prinsip receding horizon Bab 14. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi tak berbatas yang kemudian dipotong (clipped) u = clip(−K_MPC x, u_min, u_max) selalu sama optimalnya dengan solusi MPC berbatas.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Kendala Menjadi Pertidaksamaan Linear dan Kondisi KKT</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh kendala masukan dan keadaan menjadi bentuk matriks M U ≤ γ dan memeriksa syarat optimalitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks kendala QP dan memverifikasi solusi optimal menggunakan kondisi Karush–Kuhn–Tucker (KKT).</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk standar QP cembung: min ½ U^T H U + g^T U terhadap M U ≤ γ.</li><li>Penyusunan kendala batas amplitudo U_min ≤ U ≤ U_max dan kendala keadaan Φ U ≤ X_max − F x(k).</li><li>Empat syarat KKT: stasioneritas (∇J + M^T λ = 0), kelayakan primal (MU ≤ γ), kelayakan dual (λ ≥ 0), dan complementary slackness (λ_i (M_i U − γ_i) = 0).</li><li>Makna fisik pengganda Lagrange λ_i sebagai harga bayangan (shadow price) pelanggaran kendala.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>M matriks kendala pertidaksamaan; γ(x(k)) vektor batas sisi kanan; λ ≥ 0 vektor pengganda Lagrange (dual variables).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi KKT pada kandidat solusi (U*, λ*): (1) periksa M U* ≤ γ; (2) periksa λ* ≥ 0; (3) periksa λ_i* = 0 untuk setiap kendala yang tidak aktif (M_i U* &lt; γ_i); (4) periksa ||H U* + g + M^T λ*|| ≈ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: masalah skalar min ½(1,32)u^2 − 2,0u dengan kendala u ≤ 1,0 (yakni M = 1, γ = 1,0). Solusi tanpa kendala adalah u = 2,0/1,32 = 1,5152, yang melanggar batas u ≤ 1,0. Maka kendala menjadi aktif (u* = 1,0) dan syarat stasioneritas memberi 1,32(1,0) − 2,0 + λ* = 0 ⇒ λ* = 0,68 ≥ 0. Semua empat syarat KKT terpenuhi secara eksak. Latihan: tentukan u* dan λ* jika batas dilonggarkan menjadi u ≤ 2,0.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada optimasi kuadratik cembung (H ≻ 0); pada QP non-cembung, KKT hanya menjadi syarat perlu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teoretis bagi algoritma Active-Set dan Interior-Point pada Subbab D. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya nilai primal U* tanpa memeriksa tanda λ* ≥ 0 sehingga salah mengidentifikasi titik aktif yang bukan optimum.</p>
  </details>
  <details>
  <summary><h3>D. Solver QP: Active-Set vs Interior-Point dan Formulasi Jarang</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode penyelesaian numerik QP yang paling cepat dan stabil sesuai ukuran masalah kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kompleksitas per iterasi dan perilaku warm-starting antara Active-Set dan Interior-Point.</p>
  <h4>Poin bahasan</h4><ul><li>Metode Active-Set: bergerak di sepanjang batas himpunan aktif; sangat cepat dengan warm-starting dari solusi langkah sebelumnya.</li><li>Metode Interior-Point (Primal-Dual): bergerak di bagian dalam daerah layak; waktu komputasi sangat konsisten dan unggul pada masalah besar.</li><li>Formulasi padat (O(N_p^3 m^3)) vs formulasi jarang (O(N_p (n+m)^3)) yang mempertahankan struktur blok tridiagonal.</li><li>Peran metode First-Order (ADMM / OSQP) untuk implementasi mikrokontroler hemat memori.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n dimensi keadaan; m dimensi masukan; N_p panjang horison; k_iter jumlah iterasi solver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman pemilihan solver QP: (1) untuk masalah kecil-menengah (n+m ≤ 10, N_p ≤ 30) dengan kendala sedikit berubah antar-cuplik → gunakan Active-Set (dengan warm-start) pada formulasi padat; (2) untuk masalah besar atau batas keras waktu nyata (deterministik) → gunakan Interior-Point jarang atau ADMM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan ukuran matriks Hessian padat vs jarang untuk sistem n = 6, m = 2, N_p = 40. Formulasi padat menghasilkan matriks H berukuran (40×2) = 80×80 (6.400 elemen terisi penuh). Formulasi jarang memiliki 40×(6+2) = 320 variabel, tetapi karena struktur Markov waktu, blok-bloknya terpisah sehingga faktorisasi KKT hanya tumbuh linear terhadap N_p (O(N_p)) bukan kubik (O(N_p^3)). Latihan: hitung rasio pertumbuhan operasi teoritis O(N_p^3) jika horison digandakan dari N_p = 20 menjadi N_p = 40.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan arsitektur solver numerik; implementasi pengkodean matriks sparse dari nol tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar praktis untuk optimasi waktu nyata pada Bab 16C. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan solver Interior-Point tanpa warm-start pada masalah kecil atau sebaliknya memakai Active-Set tanpa batas iterasi maksimum pada sistem waktu nyata keras.</p>
  </details>
  <details>
  <summary><h3>E. Explicit MPC (Multi-Parametric QP) untuk Sistem Berdimensi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan beban optimasi daring ke tahap luring (off-line) menjadi tabel wilayah poligonal afine.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kerja Explicit MPC dan menghitung batas kelayakan jumlah dimensi keadaan.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat solusi QP parametrik terhadap x(k): berupa hukum kendali piecewise affine (PWA) di atas partisi politop ruang keadaan.</li><li>Setiap wilayah kritis (critical region) memiliki hukum kendali u*(x) = F_i x + g_i.</li><li>Keunggulan: waktu eksekusi sangat cepat (hanya pencarian wilayah dan perkalian matriks kecil), cocok untuk T_s sub-milidetik.</li><li>Batas ledakan kombinatorial: jumlah wilayah tumbuh eksponensial terhadap jumlah kendala dan horison.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CR_i wilayah kritis ke-i; H_i x ≤ k_i pertidaksamaan batas politop CR_i; u*(x) = F_i x + g_i hukum kendali afine per wilayah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur evaluasi Explicit MPC waktu nyata: (1) baca x(k); (2) cari indeks i sehingga H_i x(k) ≤ k_i (dapat dipercepat dengan binary search tree); (3) hitung u*(k) = F_i x(k) + g_i; (4) kirim ke aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada regulator arus DC-DC converter berdimensi n = 2, m = 1, N_p = 3 dengan 2 kendala arus/tegangan, partisi ruang keadaan hanya menghasilkan sekitar 7–15 wilayah kritis. Evaluasi daring cukup memeriksa beberapa pertidaksamaan linear (memakan waktu &lt; 10 μs pada mikrokontroler ARM Cortex-M). Namun untuk sistem n = 10, N_p = 20, jumlah wilayah bisa melampaui jutaan dan tidak muat di memori Flash. Latihan: sebutkan dua syarat utama sistem yang cocok memakai Explicit MPC.</p>
  <h4>Batas Cakupan</h4><p>Hanya efektif untuk sistem berdimensi rendah (umumnya n ≤ 4, N_p ≤ 5–10); kasus lebih besar memakai QP daring Bab 15D.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif waktu nyata berkecepatan tinggi sebelum membahas penyetelan dan stabilitas MPC di Bab 16. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengkompilasi Explicit MPC pada sistem MIMO berdimensi tinggi hingga memori penyimpanan habis atau waktu pencarian melampaui solver QP daring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penyetelan, Kestabilan, dan Komputasi MPC Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat teoretis kelayakan rekursif dan kestabilan asimtotik MPC, prosedur penyetelan parameter praktis, kompensasi gangguan bebas-offset, serta rekayasa komputasi waktu nyata.</p>
  <details>
  <summary><h3>A. Kelayakan Rekursif dan Kestabilan Asimtotik (Terminal Set &amp; Cost)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana biaya terminal dan himpunan terminal menjamin MPC tidak pernah gagal di langkah berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan tiga syarat standar stabilitas MPC (biaya terminal, himpunan terminal invarian positif, dan kendali terminal lokal).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi kelayakan rekursif (recursive feasibility): jika masalah QP layak pada waktu k, maka dijamin tetap layak pada waktu k+1.</li><li>Fungsi nilai optimal J*(x(k)) sebagai fungsi kandidat Lyapunov diskret.</li><li>Syarat tiga serangkai: (1) kendali terminal κ_f(x) memenuhi kendala dalam himpunan X_f; (2) X_f invarian positif di bawah κ_f; (3) V_f(f(x, κ_f(x))) − V_f(x) ≤ −ℓ(x, κ_f(x)).</li><li>Teknik praktis: memperbesar N_p untuk mengurangi ketergantungan pada ukuran X_f.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X_f himpunan terminal invarian positif; V_f(x) = x^T Q_f x biaya terminal; ℓ(x, u) biaya tahap (stage cost).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas MPC standar: (1) tentukan penguatan LQR lokal K_∞ dan matriks P_∞ dari persamaan DARE; (2) tetapkan Q_f = P_∞; (3) hitung himpunan elipsoida invarian X_f = {x | x^T P_∞ x ≤ α} sehingga seluruh x ∈ X_f memenuhi batas masukan |K_∞ x| ≤ u_max; (4) tambahkan kendala x(k+N_p|k) ∈ X_f pada QP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem skalar x(k+1) = 0,8x(k) + 0,5u(k) dengan batas |u| ≤ 1,0, jika kendali lokal terminal u = −0,9x dipilih, maka syarat batas masukan |−0,9x| ≤ 1,0 membatasi wilayah keadaan terminal aman menjadi |x| ≤ 1/0,9 = 1,111. Selanjutnya pada kondisi tersebut x(k+1) = (0,8 − 0,45)x = 0,35x, sehingga |x(k+1)| = 0,35|x| ≤ |x| (jelas invarian positif!). Latihan: tentukan batas X_f jika batas aktuator diperketat menjadi |u| ≤ 0,5.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian disajikan pada kasus nominal tanpa gangguan; analisis Robust MPC (Tube MPC) dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep fungsi Lyapunov Bab 3 ke dunia optimasi diskret MPC. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih horison prediksi N_p terlalu pendek tanpa himpunan terminal sehingga pengendali bertindak rabun (myopic) dan memicu ketidakstabilan.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Penyetelan Parameter: T_s, N_p, N_u, Q, dan R</h3></summary>
  <p><strong>Catatan:</strong> Memberikan langkah kerja sistematis untuk menyetel parameter MPC tanpa menebak-nebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai awal periode cuplik T_s, horison N_p dan N_u, serta bobot Q dan R dari respons transien plant.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan periode cuplik: T_s ≈ t_r / 10 hingga t_r / 20 (t_r adalah waktu naik loop terbuka/tertutup yang diinginkan).</li><li>Aturan horison prediksi: N_p · T_s ≥ t_s (waktu menetap plant), tipikal N_p = 15–40 cuplik.</li><li>Aturan horison kendali: mulai dari N_u = 2–5 untuk efisiensi komputasi; naikkan jika respons kurang lincah.</li><li>Teknik move blocking untuk memperpanjang jangkauan N_p tanpa memperbanyak variabel keputusan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t_r waktu naik (rise time); t_s waktu menetap (settling time); R_Δu bobot penalti laju perubahan sinyal kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penyetelan 5 langkah: (1) pilih T_s dari dinamika dominan; (2) tetapkan N_p ≈ t_s / T_s; (3) pilih N_u ≈ 20%–30% dari N_p; (4) inisialisasi Q dan R memakai aturan Bryson (Bab 14C) ditambah bobot awal R_Δu = 0,1 R; (5) sesuaikan Q untuk akurasi pelacakan dan R_Δu untuk kehalusan aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu tungku pemanas memiliki waktu naik t_r = 40 s dan waktu menetap t_s = 120 s. Diambil T_s = t_r / 10 = 4 s. Agar horison prediksi mencakup penuh waktu menetap, N_p = 120 / 4 = 30 cuplik. Horison kendali awal dipilih N_u = 6 cuplik (20% dari N_p). Ini menjaga jumlah variabel keputusan hanya 6 per masukan (ringan untuk QP) sambil tetap melihat keseluruhan respons termal. Latihan: hitung T_s, N_p, dan N_u awal untuk motor servo dengan t_r = 0,2 s dan t_s = 0,6 s.</p>
  <h4>Batas Cakupan</h4><p>Panduan empiris untuk perancangan awal; verifikasi akhir tetap wajib melalui simulasi uji gangguan dan ketidakcocokan model.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan kerangka biaya Bab 14C menjadi langkah kerja insinyur kendali. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Memilih T_s terlalu kecil tanpa memperbesar N_p sehingga jendela waktu prediksi N_p · T_s menjadi jauh lebih pendek dari konstanta waktu plant.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Gangguan dan Pelacakan Bebas-Offset (Offset-Free MPC)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan galat tunak (steady-state offset) saat terjadi ketidakcocokan model atau gangguan beban konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaugmentasikan model gangguan d(k) ke dalam pengamat keadaan (observer) untuk mencapai zero offset.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa MPC berbasis model nominal rentan galat tunak jika terdapat gangguan beban konstan atau selisih penguatan DC.</li><li>Augmentasi keadaan dengan model gangguan integrator: d(k+1) = d(k).</li><li>Syarat keteramatan sistem teraugmentasi: jumlah gangguan p_d ≤ jumlah pengukuran p.</li><li>Penerapan pengamat Luenberger atau Kalman Filter pada pasangan (x̂, d̂) setiap langkah k.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d(k) vektor gangguan konstan tak terukur; x_aug = [x; d] vektor keadaan teraugmentasi; L matriks penguatan pengamat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah offset-free MPC: (1) perluas model menjadi x(k+1) = Ax(k) + Bu(k) + B_d d(k), d(k+1) = d(k), y(k) = Cx(k) + C_d d(k); (2) pastikan matriks observabilitas pasangan (A_aug, C_aug) berperingkat penuh; (3) perbarui [x̂(k); d̂(k)] memakai pengamat tiap cuplik; (4) selesaikan target tunak (x_s, u_s) yang mengkompensasi d̂(k) lalu jalankan QP deviasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plant skalar y = x dengan x(k+1) = 0,8x(k) + 0,5u(k) + d. Pada kondisi tunak untuk target y_s = 10, bila pengamat mendeteksi gangguan beban konstan d̂ = −1,0, maka syarat kesetimbangan x_s = 0,8x_s + 0,5u_s − 1,0 memberi 0,2(10) = 0,5u_s − 1,0 ⇒ u_s = 3,0/0,5 = 6,0. Tanpa estimasi d̂, pengendali hanya meminta u_s = 2,0/0,5 = 4,0 sehingga keluaran sebenarnya hanya mencapai y = (0,5×4,0 − 1,0)/0,2 = 5,0 (galat tunak 50%!). Latihan: hitung ulang u_s jika d̂ = +0,5.</p>
  <h4>Batas Cakupan</h4><p>Menangani gangguan konstan atau berubah lambat; gangguan periodik cepat memerlukan model osilator internal (internal model principle).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kinerja MPC nominal agar setara dengan aksi integral pada PID. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai model gangguan d dengan dimensi lebih besar daripada jumlah sensor terukur sehingga sistem teraugmentasi kehilangan keteramatan (unobservable).</p>
  </details>
  <details>
  <summary><h3>D. Komputasi Waktu Nyata, Real-Time Iteration (RTI), dan Warm-Start</h3></summary>
  <p><strong>Catatan:</strong> Menekan waktu eksekusi optimizer agar mampu memenuhi deadline keras pada sistem mekatronika cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan strategi warm-start, early termination, dan Real-Time Iteration (RTI) untuk MPC waktu nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Anggaran waktu komputasi: t_solve + t_obs + t_io ≤ T_s (dengan margin keamanan minimal 30%).</li><li>Teknik warm-start (shifting): geser urutan solusi U*(k−1) satu langkah sebagai tebakan awal di langkah k.</li><li>Real-Time Iteration (RTI) untuk NMPC: lakukan tepat satu iterasi SQP per waktu cuplik tanpa menunggu konvergensi penuh.</li><li>Penggunaan presisi tetap (single precision) dan pembatasan jumlah iterasi maksimum (anytime feasibility).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>t_solve waktu penyelesaian QP; N_iter,max batas atas iterasi solver; U_init(k) tebakan awal yang digeser dari U*(k−1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pengamanan waktu nyata: (1) geser solusi sebelumnya U_init = [u*(k|k−1), …, u*(k+N_u−2|k−1), u*(k+N_u−2|k−1)]; (2) jalankan solver dengan batas waktu/iterasi maksimum N_iter,max; (3) jika batas waktu tercapai sebelum optimum penuh, terapkan solusi layak terakhir (suboptimal feasible MPC); (4) catat statistik waktu terburuk (WCET).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali traksi kendaraan listrik memiliki periode cuplik T_s = 10 ms. Pengukuran sensor dan pengamat memakan t_obs = 1,2 ms, komunikasi CAN memakan t_io = 0,8 ms. Dengan margin keamanan 30% (3,0 ms), sisa anggaran komputasi maksimum untuk solver QP adalah t_solve,max = 10 − 1,2 − 0,8 − 3,0 = 5,0 ms. Jika satu iterasi ADMM memakan 0,25 ms, maka batas keras iterasi adalah N_iter,max = 20 iterasi. Latihan: hitung ulang N_iter,max jika waktu cuplik dipercepat menjadi T_s = 5 ms.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi algoritmik waktu nyata; detail optimasi SIMD/FPGA perangkat keras di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teknis MPC linear sebelum beralih ke integrasi jaringan saraf tiruan pada Bab 17. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya rata-rata waktu komputasi di laptop alih-alih waktu terburuk (WCET) pada prosesor tertanam aktual.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktis: Checklist Validasi MPC Sebelum Uji Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh uji kelayakan struktural, stabilitas, gangguan, dan waktu nyata sebelum commissioning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rencana pengujian berlapis (MIL, SIL, HIL) untuk memvalidasi MPC secara aman.</p>
  <h4>Poin bahasan</h4><ul><li>Pengujian Model-in-the-Loop (MIL): uji sensitivitas terhadap ketidakcocokan parameter plant ±20–30%.</li><li>Uji stres batas kendala: paksa sistem mendekati batas saturasi dan periksa kinerja variabel slack (tidak boleh terjadi infeasible).</li><li>Uji gangguan langkah mendadak untuk memverifikasi kinerja offset-free.</li><li>Pengujian Hardware-in-the-Loop (HIL) untuk mengaudit jitter dan WCET di perangkat keras target.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>MIL Model-in-the-Loop; SIL Software-in-the-Loop; HIL Hardware-in-the-Loop; WCET Worst-Case Execution Time.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan gerbang validasi: (1) lulus simulasi nominal dengan N_p, Q, R; (2) lulus uji variasi parameter ±25% tanpa melanggar stabilitas; (3) lulus 1.000 siklus Monte Carlo dengan derau sensor dan gangguan; (4) verifikasi WCET &lt; 0,7 T_s di target tertanam; (5) siapkan fallback ke PID aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam uji HIL terhadap 10.000 siklus kendali dengan T_s = 20 ms, waktu rata-rata solver adalah 4,2 ms namun satu lonjakan gangguan menyebabkan 2 kendala keluaran aktif serentak dan menaikkan waktu maksimum ke 11,8 ms (59% dari T_s). Karena masih di bawah ambang 70% (14 ms), sistem dinyatakan lulus uji waktu nyata. Latihan: tentukan tindakan mitigasi bila WCET terukur mencapai 18,5 ms.</p>
  <h4>Batas Cakupan</h4><p>Kerangka validasi rekayasa umum; protokol uji spesifik regulasi otomotif/dirgantara disesuaikan per sektor.</p>
  <h4>Keterkaitan</h4><p>Menutup blok MPC (Bab 14–16) dan menyiapkan evaluasi arsitektur hibrida bersama AI pada Bab 17–18. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang kode MPC ke plant fisik tanpa tahap HIL dan mekanisme fallback ke pengendali konvensional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Kendali Berbasis Jaringan Saraf Tiruan dan Pemilihan Arsitektur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara kritis peran Jaringan Saraf Tiruan (JST) dalam sistem kendali mekanis sebagai aproksimator fungsi nonlinier, serta menyusun kriteria teknis untuk memilih arsitektur kendali cerdas.</p>
  <details>
  <summary><h3>A. Peran JST sebagai Aproksimator Universal dalam Sistem Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapabilitas teoretis dan batas praktis jaringan saraf tiruan dalam memodelkan dinamika nonlinier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penggunaan JST untuk identifikasi plant, aproksimasi hukum kendali, dan kompensasi residu gangguan.</p>
  <h4>Poin bahasan</h4><ul><li>Teorema Aproksimasi Universal (Cybenko/Hornik): MLP dengan satu lapisan tersembunyi cukup mengaproksimasi fungsi kontinu pada himpunan kompak.</li><li>Tiga peran utama JST di kendali: (1) pemodelan dinamika/identifikasi (NNARX); (2) pengendali langsung (invers model); (3) aproksimator adaptif ketidakpastian f(x) + Δ(x).</li><li>Pentingnya batas domain pelatihan (compact set): risiko ekstrapolasi liar di luar data latih.</li><li>Keunggulan arsitektur hibrida (physics-informed) dibanding black-box murni.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>W, b bobot dan bias jaringan; σ(·) fungsi aktivasi nonlinier (tanh, ReLU); D_train himpunan kompak data pelatihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penerapan JST dalam kendali secara aman: (1) pisahkan model fisika diketahui f_0(x) dari ketidakpastian residual Δ(x); (2) latih JST hanya untuk mempelajari Δ(x) pada rentang operasi terukur; (3) batasi keluaran JST dengan saturasi aman; (4) validasi pada data uji independen di luar data latih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan robot 1-DOF dengan torsi gravitasi mgl sin(θ) dan gesekan Stribeck tak diketahui, gunakan model analitik mgl sin(θ) sebagai feed-forward fisika dan latih JST kecil (2 masukan, 8 neuron tersembunyi, 1 keluaran) hanya untuk mengaproksimasi torsi gesekan. Jika jumlah parameter JST adalah N_w = (2×8 + 8) + (8×1 + 1) = 33 bobot, ukuran ini jauh lebih aman dan hemat data daripada memaksa JST mempelajari seluruh dinamika robot dari nol. Latihan: hitung total bobot dan bias MLP berarsitektur 4–12–6–2.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual terfokus pada integrasi kendali; algoritma deep learning visi/NLP berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep aproksimasi fungsi dari sistem Fuzzy Bab 6–9 ke JST. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8; Khalil (2002), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai JST black-box penuh untuk menggantikan seluruh persamaan Newton–Euler sehingga sistem gagal total saat memasuki titik kerja baru.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Sistem Nonlinier dan Arsitektur Pengendali Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur pelatihan NARX dan integrasi JST ke dalam loop kendali berbasis model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan arsitektur seri-paralel vs paralel untuk identifikasi serta skema kompensasi adaptif JST.</p>
  <h4>Poin bahasan</h4><ul><li>Model NNARX: ŷ(k) = f_NN(y(k−1), …, y(k−n_y), u(k−1), …, u(k−n_u)).</li><li>Perbedaan pelatihan seri-paralel (teacher forcing memakai y aktual) vs evaluasi paralel (free-run memakai ŷ rekursif).</li><li>Arsitektur kendali hibrida: u = u_nominal (PID/SMC/MPC) + u_NN (kompensator ketidakpastian).</li><li>Penggunaan JST untuk menggantikan solver optimasi berat (approximate MPC / imitation learning).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n_y, n_u orde keterlambatan (lag) keluaran dan masukan; MSE Mean Squared Error; RMSE_free galat prediksi simulasi bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi NNARX: (1) kumpulkan data eksitasi kaya (PRBS atau chirp) pada rentang operasi penuh; (2) bagi data menjadi latih (70%), validasi (15%), uji (15%) berdasarkan urutan waktu (bukan acak); (3) latih dengan teacher forcing; (4) wajib uji ulang secara free-run multi-langkah untuk memastikan galat tidak divergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model NNARX untuk penukar panas mencatat MSE satu-langkah sebesar 0,04 °C^2 (RMSE = 0,2 °C). Namun ketika diuji secara simulasi bebas (free-run 100 langkah ke depan), galat terakumulasi menjadi RMSE_free = 4,5 °C karena bias kecil terumpan balik. Solusinya adalah menghentikan pelatihan lebih awal atau menambahkan regularisasi bobot L2 sebelum memakai model tersebut di dalam MPC. Latihan: mengapa pembagian data latih/uji secara acak berbahaya untuk data deret waktu sistem dinamis?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi input-output diskret dasar; arsitektur LSTM/Transformer kompleks tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan identifikasi RLS Bab 10 dengan pemodelan berbasis data nonlinier. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8; Rawlings, Mayne, &amp; Diehl (2017/2020), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menilai kelayakan model kendali hanya dari akurasi prediksi 1-langkah tanpa menguji stabilitas simulasi multi-langkah.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Adaptif Berbasis JST dengan Jaminan Lyapunov</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana bobot lapisan keluaran JST dapat diperbarui secara daring memakai hukum adaptasi Lyapunov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hukum pembaruan bobot daring Ŵ̇ untuk menjaga keterbatasan galat pelacakan.</p>
  <h4>Poin bahasan</h4><ul><li>Parametrisasi linier pada bobot lapisan keluaran: f(x) = W^T φ(x) + ε(x) dengan |ε(x)| ≤ ε_N.</li><li>Pemilihan fungsi Lyapunov yang memuat energi galat dan energi kesalahan bobot tr(W̃^T Γ^{-1} W̃).</li><li>Hukum adaptasi bobot daring dengan σ-modification atau e-modification untuk menolak drift akibat galat aproksimasi ε(x).</li><li>Hasil kestabilan: Uniformly Ultimately Bounded (UUB), bukan konvergensi nol eksak karena ε_N &gt; 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>W* bobot ideal; φ(x) vektor fungsi aktivasi tersembunyi (mis. RBF Gaussian); ε_N batas atas galat aproksimasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan NN-adaptif RBF: (1) tempatkan titik pusat c_j fungsi basis Gaussian merata di domain operasi kompak; (2) bentuk hukum kendali u = u_lin − Ŵ^T φ(x); (3) perbarui bobot Ŵ̇ = Γ φ(x) e − Γ σ Ŵ; (4) pastikan σ &gt; 0 agar bobot tetap terbatas saat ada galat ε(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aproksimator RBF 1-D dengan pusat c_1 = 0, c_2 = 1, dan lebar b = 0,5, fungsi aktivasi adalah φ_j(x) = exp(−(x−c_j)^2 / (2b^2)). Saat x = 0,5, diperoleh φ_1 = φ_2 = exp(−0,25/0,5) = exp(−0,5) = 0,6065. Dengan Γ = 2, galat pelacakan e = 0,4, dan bobot saat ini Ŵ = [0,5; 0,2] tanpa kebocoran (σ=0), laju pembaruan bobot adalah Ŵ̇ = 2(0,4)[0,6065; 0,6065] = [0,4852; 0,4852] s^{-1}. Latihan: hitung ulang Ŵ̇ bila ditambahkan σ-modification dengan σ = 0,1.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bobot lapisan keluaran linear-dalam-parameter (RBF atau MLP dengan lapisan tersembunyi tetap); backpropagation penuh dalam loop tertutup memerlukan analisis stabilitas khusus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori Lyapunov Bab 3, modifikasi robust Bab 13B, dan struktur JST Bab 17A. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 8; Khalil (2002), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan backpropagation standar langsung sebagai hukum adaptasi daring tanpa modifikasi kebocoran sehingga bobot meledak saat menghadapi gangguan.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Sertifikasi, Transparansi, dan Risiko Keselamatan JST</h3></summary>
  <p><strong>Catatan:</strong> Menilai hambatan nyata penerapan pengendali berbasis pembelajaran mesin pada sistem mekanis berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merinci risiko verifikasi, shift distribusi data, dan kebutuhan lapisan pengaman (safety filter) pada kendali JST.</p>
  <h4>Poin bahasan</h4><ul><li>Kesulitan pembuktian matematis formal (sertifikasi keselamatan) pada jaringan dalam berdimensi tinggi.</li><li>Kerentanan terhadap pergeseran distribusi (distribution shift) akibat keausan mekanis atau perubahan lingkungan.</li><li>Konsep Control Barrier Function (CBF) atau Safety Filter berbasis optimasi yang mengawasi keluaran JST.</li><li>Kewajiban keterlacakan data latih dan skenario pengujian sudut ekstrem (edge cases).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>u_NN perintah mentah dari JST; u_safe perintah aman keluaran safety filter; h(x) ≥ 0 himpunan keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola arsitektur aman (Safety-Filtered Learning): (1) biarkan JST mengusulkan u_NN untuk mengoptimalkan efisiensi/performa; (2) lewatkan u_NN ke filter keselamatan minimal-intervensi min ||u − u_NN||^2 dengan kendala batas keselamatan; (3) jika u_NN aman, lewatkan tanpa ubah; jika berbahaya, koreksi secara halus; (4) simpan log intervensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengendali JST mengusulkan torsi pengereman u_NN = −12 N·m saat roda hampir terkunci. Filter keselamatan berbasis kendala slip rasio menetapkan batas torsi aman minimum u_min,safe = −7,5 N·m. Penyelesaian min (u − (−12))^2 s.t. u ≥ −7,5 langsung memodifikasi sinyal menjadi u_safe = −7,5 N·m tanpa mematikan kontrol kendaraan. Latihan: sebutkan 2 kelemahan jika JST langsung terhubung ke aktuator rem tanpa safety filter.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan rekayasa keselamatan konseptual; sertifikasi spesifik standar otomotif (ISO 26262/SOTIF) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi lapisan supervisor industri pada Bab 13E. Sumber: Khalil (2002), Nonlinear Systems, Bab 1–4; Rawlings, Mayne, &amp; Diehl (2017/2020), Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap performa tinggi pada dataset simulasi menjamin keamanan fisik saat sensor mengalami bias atau gangguan tak terduga.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Arsitektur Kendali Cerdas dan Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan komprehensif memilih antara PID/LQR, SMC, Fuzzy, Adaptif, MPC, dan JST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off enam paradigma kendali buku ini berdasarkan model, kendala, komputasi, dan kebutuhan sertifikasi.</p>
  <h4>Poin bahasan</h4><ul><li>Ringkasan kekuatan dan syarat utama: Linearisasi Umpan Balik, SMC, Fuzzy (Mamdani/TS), Adaptif (MRAC/STR), MPC, dan JST.</li><li>Lima sumbu evaluasi: ketersediaan model fisika, adanya kendala keras, tingkat ketidakpastian parameter, daya komputasi waktu nyata, dan kemudahan verifikasi keselamatan.</li><li>Pola kombinasi hibrida yang paling berhasil di industri (mis. MPC + Gain Scheduling, PID + Fuzzy, Fisika + JST).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sumbu penilaian 1–5 (kualitatif terstruktur): kebutuhan model, penanganan kendala, beban komputasi, kemudahan audit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi arsitektur: (1) jika kendala keras dan MIMO dominan → utamakan MPC; (2) jika model cukup akurat dan butuh ketahanan gangguan cepat → pilih SMC (dengan lapisan batas) atau Feedback Linearization; (3) jika hanya ada pengetahuan pakar kualitatif → pilih Fuzzy; (4) jika parameter bergeser lambat/cepat tanpa model lengkap → pilih Gain Scheduling / Adaptif; (5) gunakan JST sebagai pelengkap residual hanya jika data berlimpah dan terdapat safety filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek otomasi lengan robot las industri dengan model kinematika/dinamika akurat, perubahan massa kecil, tetapi menuntut akurasi jalur tinggi dan sertifikasi keselamatan jelas lebih tepat memakai Computed Torque (Feedback Linearization) atau MPC dibanding JST black-box. Sebaliknya, pengaturan kenyamanan HVAC gedung dengan banyak variabel sulit dimodelkan tepat namun memiliki batas aman suhu jelas cocok memakai Fuzzy atau MPC hibrida. Latihan: pilih dua arsitektur terbaik untuk drone pengirim paket yang menghadapi angin kencang dan batas kemiringan sudut.</p>
  <h4>Batas Cakupan</h4><p>Panduan desain tingkat sistem yang mengintegrasikan seluruh Bab 1–17 sebelum studi kasus terpadu pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh pilihan metode buku menuju implementasi kasus nyata Bab 18. Sumber: Khalil (2002); Slotine &amp; Li (1991); Åström &amp; Wittenmark (2008); Rawlings, Mayne, &amp; Diehl (2017/2020).</p>
  <h4>Kesalahan umum</h4><p>Memilih metode paling rumit (mis. JST atau NMPC) hanya karena sedang tren padahal PID terjadwal atau Fuzzy sederhana sudah melampaui spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu dan Arah Riset Terbuka Kendali Cerdas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh spektrum metode buku (nonlinier, fuzzy, adaptif, dan MPC) pada empat studi kasus rekayasa nyata, serta menutup dengan peta jalan pengujian, evaluasi komparatif, dan arah riset terbuka.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Kendali Sudut dan Posisi Pendulum Terbalik Berkereta</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan analisis nonlinier, stabilitas Lyapunov, dan MPC pada tolok ukur klasik sistem tidak stabil dan underactuated.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan strategi swing-up berbasis energi dan penyeimbangan tegak lurus menggunakan MPC berbatas.</p>
  <h4>Poin bahasan</h4><ul><li>Karakteristik plant: 2 derajat kebebasan (posisi kereta x, sudut pendulum θ) dengan 1 aktuator gaya F.</li><li>Fase swing-up nonlinier: pemompaan energi mekanis memakai fungsi Lyapunov energi E − E_0.</li><li>Fase penyeimbangan (stabilisasi): peralihan mulus (switching) menuju MPC linear di sekitar θ ≈ 0 dengan kendala panjang rel |x| ≤ x_max dan gaya |F| ≤ F_max.</li><li>Uji gangguan dorongan sesaat pada ujung batang pendulum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E = ½ J θ̇^2 + mgl(cos θ − 1) energi mekanis pendulum (E = 0 di puncak tegak); x_max batas panjang rel; F_max batas gaya motor kereta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali dua fase: (1) jika |θ| &gt; θ_sw (mis. 20°), aktifkan kendali energi u = k_E (E − E_0) sgn(θ̇ cos θ) yang dibatasi F_max; (2) saat |θ| ≤ θ_sw dan |θ̇| kecil, lakukan transisi ke MPC linear untuk menahan θ → 0 dan x → 0 di dalam batas rel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendulum dengan massa m = 0,2 kg, panjang pusat massa l = 0,3 m, dan g = 9,81 m/s^2 memiliki energi potensial maksimum di atas dibanding posisi bawah sebesar ΔE = 2 mgl = 2(0,2)(9,81)(0,3) = 1,1772 J. Bila saat swing-up posisi di bawah (cos θ = −1, θ = π) dan kecepatan θ̇ = 0, energi relatifnya adalah E = −1,1772 J. Pengendali memberi gaya positif/negatif selaras arah gerak hingga E mendekati 0 J di dekat puncak. Latihan: hitung kecepatan sudut minimum θ̇ yang diperlukan di posisi bawah agar pendulum tepat mencapai puncak tanpa dorongan tambahan (anggap J = m l^2).</p>
  <h4>Batas Cakupan</h4><p>Analisis difokuskan pada arsitektur kendali hibrida konseptual dan perhitungan energi dasar; kode simulasi lengkap disediakan sebagai proyek mandiri.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan teori Lyapunov Bab 3 dan MPC berbatas Bab 14–16. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 3–4; Rawlings, Mayne, &amp; Diehl (2017/2020), Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan MPC linear di sekitar θ = 0 sejak posisi menggantung bawah (θ = π) tanpa fase swing-up sehingga gaya keluar dari linearitas dan menabrak batas rel.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Manipulator Robot 2-DOF dengan Variasi Beban</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengendali adaptif dan mode luncur untuk menghadapi kopling inersia, Coriolis, dan massa beban tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kinerja Computed Torque nominal vs SMC dan MRAC saat massa ujung lengan berubah tiba-tiba.</p>
  <h4>Poin bahasan</h4><ul><li>Struktur persamaan manipulator: M(q)q̈ + C(q, q̇)q̇ + G(q) = τ.</li><li>Sifat linear dalam parameter dinamis (Y(q, q̇, q̈) θ = τ) yang memungkinkan adaptasi massa beban.</li><li>Perancangan SMC dengan lapisan batas (boundary layer φ) untuk meredam gangguan gesekan tanpa chattering.</li><li>Evaluasi batas torsi maksimum sendi bahu dan siku selama lintasan pick-and-place.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>q = [q_1, q_2]^T sudut sendi; M(q) matriks inersia simetris definit positif; C(q, q̇) matriks Coriolis/sentrifugal; G(q) vektor gravitasi; Y(·) matriks regresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur perbandingan kendali: (1) uji Computed Torque dengan massa nominal m_load = 0 kg; (2) ubah tiba-tiba m_load = 2 kg dan catat galat puncak lintasan; (3) terapkan SMC berlapis batas atau MRAC berbasis regresor Slotine–Li; (4) bandingkan RMSE sudut sendi dan kehalusan sinyal torsi τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan robot dengan panjang l_1 = l_2 = 0,5 m mengangkat beban m_load = 2 kg saat terentang penuh (r = 1,0 m). Beban gravitasi tambahan di sendi bahu mencapai Δτ_g = m_load · g · r = 2 × 9,81 × 1,0 = 19,62 N·m. Jika penguatan proporsional sendi bahu hanya K_p = 100 N·m/rad tanpa aksi adaptif/integral, maka galat posisi statis akibat beban tersebut adalah e_ss = 19,62 / 100 = 0,1962 rad (≈ 11,24°!). Latihan: hitung galat sudut statis bila massa beban naik ke 3 kg dan K_p = 150 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Kasus difokuskan pada dinamika benda kaku (rigid body); fleksibilitas sendi dan peredam harmonik dibahas sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Feedback Linearization Bab 4, SMC Bab 5, dan adaptasi Lyapunov Bab 11. Sumber: Slotine &amp; Li (1991), Applied Nonlinear Control, Bab 7–9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SMC dengan penguatan switching besar tanpa lapisan batas sehingga memicu getaran frekuensi tinggi yang merusak gearbox robot.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Kendali Suhu dan Kelembaban Termal dengan Fuzzy dan Offset-Free MPC</h3></summary>
  <p><strong>Catatan:</strong> Menangani sistem termofluida lambat yang memiliki keterlambatan waktu (dead-time), kopling silang, dan batas efisiensi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pendekatan linguistik Fuzzy Mamdani dengan Offset-Free MPC pada sistem multi-variabel.</p>
  <h4>Poin bahasan</h4><ul><li>Karakteristik plant termal: konstanta waktu besar, respons lambat, kopling antara pemanas dan pelembab, serta batas daya.</li><li>Pendekatan Fuzzy Mamdani: merangkum aturan operator berpengalaman ke dalam tabel aturan 5×5 untuk pengoperasian cepat.</li><li>Pendekatan Offset-Free MPC: memodelkan kopling silang secara eksplisit, memperkirakan gangguan panas lingkungan d̂(k), dan meminimalkan konsumsi listrik.</li><li>Evaluasi perbandingan konsumsi energi kWh dan waktu menetap terhadap gangguan pintu terbuka.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T suhu ruang (°C); RH kelembaban relatif (%); P_h daya pemanas (W); P_c daya pendingin (W); d̂ gangguan beban termal eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah implementasi terpadu: (1) identifikasi matriks penguatan dan waktu tunda dari uji tangga terukur; (2) rancang basis aturan Fuzzy sebagai pengendali awal/cadangan; (3) bangun Offset-Free MPC dengan kendala keras 0 ≤ P_h ≤ P_max dan penalti konsumsi energi R; (4) bandingkan respons gangguan langkah antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang pengering memiliki kehilangan panas konstan ke lingkungan sebesar Q_loss = 400 W saat pintu tertutup, dan melonjak ke Q_loss = 1.000 W saat pintu dibuka sebentar. Pengendali MPC berbatas daya P_max = 1.500 W dengan pengamat gangguan segera menaikkan u_s dari 400 W ke 1.000 W sambil menjaga selisih 500 W untuk akselerasi pemulihan suhu tanpa overshoot. Latihan: bila rasio bobot energi R dinaikkan dua kali lipat, jelaskan perubahan kualitatif pada waktu pemulihan suhu dan konsumsi energi puncak.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada pengendalian termal terpusat; dinamika aliran CFD 3-D di dalam ruang tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Fuzzy Bab 7–9 dengan Offset-Free MPC Bab 16C. Sumber: Mamdani &amp; Assilian (1975); Rawlings, Mayne, &amp; Diehl (2017/2020), Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kopling psikrometrik suhu-kelembaban saat merancang dua pengendali Fuzzy SISO terpisah sehingga keduanya saling bertarung.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Kendali Jelajah Adaptif (ACC) dan Keselamatan Kendaraan Otonom</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan integrasi kendala jarak aman, kenyamanan penumpang, dan batas pengereman dalam satu kerangka MPC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan fungsi biaya dan kendala jarak aman kendaraan menggunakan prinsip time headway.</p>
  <h4>Poin bahasan</h4><ul><li>Variabel keadaan ACC: jarak relatif d, kecepatan kendaraan sendiri v_e, kecepatan relatif Δv = v_lead − v_e, dan percepatan a_e.</li><li>Aturan jarak aman konstan time headway: d_safe = d_0 + h · v_e.</li><li>Kendala keras pengereman/akselerasi fisik (−a_min ≤ a_e ≤ a_max) dan kendala lunak batas kenyamanan (jerk |ȧ_e| ≤ j_max).</li><li>Integrasi supervisor keselamatan dan batas pengawasan (fallback ke pengereman darurat AEB).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d jarak antar-bumper (m); d_0 jarak henti aman (m); h konstanta time headway (s); v_e kecepatan kendaraan sendiri (m/s); j jerk (m/s^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Formulasi ACC berbasis MPC: (1) definisikan galat jarak e_d = d − (d_0 + h v_e); (2) bentuk fungsi biaya yang meminimalkan e_d^2, Δv^2, dan jerk^2; (3) terapkan kendala keras −5 ≤ a ≤ 2,5 m/s^2; (4) terapkan kendala lunak d ≥ d_0 dengan variabel slack dan penalti sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kendaraan melaju dengan kecepatan v_e = 20 m/s (72 km/jam). Dengan jarak henti aman d_0 = 5 m dan time headway h = 1,5 s, jarak aman targetnya adalah d_safe = 5 + 1,5(20) = 35 m. Jika kendaraan di depan mengerem mendadak hingga jarak turun menjadi d = 29 m, maka galat jarak e_d = −6 m. MPC secara otomatis membagi upaya deselerasi di sepanjang horison prediksi agar jarak pulih ke ≥ 35 m tanpa melampaui batas kenyamanan deselerasi −3 m/s^2 jika masih aman. Latihan: hitung jarak aman target d_safe pada kecepatan jalan tol 108 km/jam (30 m/s) dengan parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada dinamika longitudinal 1-D; dinamika lateral (kemudi) dan persepsi sensor radar/LiDAR berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan nyata kendala lunak/keras Bab 14D dan lapisan keselamatan Bab 17D. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan kendala jarak aman terlalu kaku tanpa slack atau tanpa mempertimbangkan keterlambatan aktuator rem hidrolik.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Pengujian Komparatif dan Metrik Evaluasi Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar penilaian objektif untuk membandingkan beberapa algoritma kendali pada satu tolok ukur yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung metrik IAE, ISE, TV (Total Variation), dan persentase waktu komputasi untuk laporan eksperimen.</p>
  <h4>Poin bahasan</h4><ul><li>Metrik akurasi pelacakan: IAE = ∫|e(t)|dt, ISE = ∫e^2(t)dt, dan ITAE = ∫t|e(t)|dt.</li><li>Metrik efisiensi dan keausan aktuator: usaha energi ∫u^2(t)dt dan variasi total TV = Σ|u(k) − u(k−1)|.</li><li>Metrik ketahanan: simpangan maksimum saat gangguan langkah dan tingkat degradasi performa pada variasi parameter ±20%.</li><li>Metrik kelayakan waktu nyata: rata-rata dan maksimum waktu komputasi (WCET) dibanding T_s.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IAE Integral Absolute Error; ISE Integral Squared Error; TV Total Variation sinyal kendali; WCET Worst-Case Execution Time.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur benchmark yang adil: (1) kunci skenario referensi, derau sensor, batas aktuator u_min/u_max, dan periode cuplik T_s yang identik; (2) jalankan seluruh pengendali kandidat tanpa mengubah batas keras; (3) laporkan minimal 4 metrik: IAE, puncak overshoot, TV, dan WCET; (4) tampilkan grafik Pareto trade-off antara IAE dan TV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pengendali diuji selama 4 langkah dengan sinyal kendali U_A = [2, 8, 2, 8] dan U_B = [4, 5, 5, 6]. Nilai variasi totalnya adalah TV_A = |8−2|+|2−8|+|8−2| = 18 satuan, sedangkan TV_B = |5−4|+|5−5|+|6−5| = 2 satuan. Meskipun keduanya mungkin menghasilkan galat IAE yang mirip, pengendali B menghemat keausan mekanis aktuator sekitar 9 kali lipat dibanding A. Latihan: hitung TV untuk sinyal kendali U_C = [3, 6, 4, 4, 5].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metrik evaluasi kendali waktu diskret; uji hipotesis statistik multi-eksperimen berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman evaluasi objektif untuk keempat studi kasus Subbab A–D. Sumber: Åström &amp; Wittenmark (2008), Adaptive Control, Bab 11; Rawlings, Mayne, &amp; Diehl (2017/2020), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan pengendali berdasarkan satu metrik tunggal (misalnya IAE terkecil) sambil mengabaikan lonjakan usaha kendali dan chattering aktuator.</p>
  </details>
  <details>
  <summary><h3>F. Arah Riset Terbuka: Data-Driven MPC, Physics-Informed Control, dan Robust MPC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perkembangan frontier di bidang kendali cerdas dan nonlinier yang aktif diteliti saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan gagasan inti Tube MPC, Stochastic MPC, Learning-Based MPC, dan Physics-Informed Neural Control.</p>
  <h4>Poin bahasan</h4><ul><li>Robust/Tube MPC: mengendalikan lintasan nominal dengan batas kendala diperketat agar lintasan aktual tetap aman di dalam 'pipa' invarian.</li><li>Stochastic MPC (SMPC): mengganti kendala keras menjadi chance constraints P(x ∈ X) ≥ 1 − ε.</li><li>Data-Driven / Willems' Fundamental Lemma (DeePC): memprediksi respons sistem langsung dari matriks Hankel data tanpa identifikasi parametrik eksplisit.</li><li>Physics-Informed Neural Networks (PINN) dan Differentiable Predictive Control (DPC) untuk mengurangi ketergantungan data besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ε toleransi risiko pelanggaran kendala probabilistik; H_L matriks Hankel data masukan-keluaran; X_tight = X ⊖ Z himpunan kendala terperketat (Pontryagin difference).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menelusuri literatur riset: (1) identifikasi keterbatasan utama metode klasik di kasus Anda (gangguan besar, ketidakpastian probabilistik, atau biaya pemodelan tinggi); (2) petakan ke paradigma frontier yang tepat (mis. gangguan terbatas → Tube MPC; ketidakpastian distribusi → SMPC; data melimpah tanpa model → DeePC); (3) periksa jaminan kelayakan rekursif dan kompleksitas komputasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam perancangan kendala terperketat (constraint tightening) Tube MPC 1-D, bila batas keselamatan posisi adalah |x| ≤ 1,0 m dan ketidakpastian akibat gangguan terbatas maksimum adalah |z| ≤ 0,15 m, maka optimizer MPC nominal dijalankan pada batas terperketat |x̄| ≤ 1,0 − 0,15 = 0,85 m. Dengan demikian, selama pengendali lokal menahan galat |x − x̄| ≤ 0,15 m, posisi aktual dijamin tidak pernah melanggar batas 1,0 m. Latihan: tentukan batas terperketat jika batas keselamatan 50 °C dan batas galat gangguan adalah ±4 °C.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar arah riset terbuka; pembuktian formal untuk masing-masing metode lanjutan merujuk ke literatur khusus terbaru.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca dari materi inti buku menuju jurnal kendali kontemporer. Sumber: Rawlings, Mayne, &amp; Diehl (2017/2020), Model Predictive Control, Bab 3 dan Bab 8; Khalil (2002), Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode riset mutakhir seperti DeePC otomatis menghilangkan kebutuhan akan eksitasi persisten atau kualitas data sensor.</p>
  </details>
  <details>
  <summary><h3>G. Penutup dan Peta Jalan Pembelajaran Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah buku dan memberikan rekomendasi langkah belajar lanjutan bagi pembaca dari berbagai latar belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan jalur pendalaman lanjutan di bidang teori nonlinier, kendali adaptif, atau optimasi waktu nyata sesuai minat profesinya.</p>
  <h4>Poin bahasan</h4><ul><li>Sintesis benang merah: stabilitas (Lyapunov) sebagai fondasi, kompromi fleksibilitas vs jaminan, serta peran krusial kendala fisik.</li><li>Tiga jalur lanjutan: (1) jalur teori nonlinier (Khalil, Slotine &amp; Li), (2) jalur kendali adaptif industri (Åström &amp; Wittenmark), (3) jalur MPC &amp; optimasi numerik (Rawlings, Mayne, &amp; Diehl).</li><li>Rekomendasi proyek mandiri penutup menggunakan Python/MATLAB/Simulink dengan evaluasi metrik lengkap.</li><li>Kaitan buku ini sebagai penutup seri Teori Sistem Kendali (melanjutkan Buku 75–79).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta kompetensi akhir: analisis bidang fasa &amp; Lyapunov, sintesis Fuzzy/SMC/Adaptif, formulasi QP/MPC, dan integrasi supervisor keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencana aksi 4 minggu pasca-buku: (1) Minggu 1: bangun simulasi pendulum terbalik nonlinier; (2) Minggu 2: terapkan satu metode adaptif atau Fuzzy dengan proteksi drift; (3) Minggu 3: implementasikan MPC berbatas dengan offset-free observer; (4) Minggu 4: susun laporan benchmark Pareto (IAE vs TV vs WCET).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur mekatronika yang ingin mendalami kendaraan otonom dapat mengikuti jalur Rawlings, Mayne, &amp; Diehl (2017/2020) sambil membangun proyek MPC longitudinal dan lateral 2-D dalam Python, sedangkan peneliti robotika manipulatif dapat memperdalam Slotine &amp; Li (1991) Bab 9 mengenai kendali adaptif ruang tugas. Latihan: pilih satu dari empat studi kasus pada Bab 18A–D dan tetapkan target metrik kuantitatif (IAE, overshoot, dan waktu komputasi) untuk proyek mandiri Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat kode program lengkap di dalam Blueprint; fokus pada peta jalan konseptual dan penutupan kurikulum Buku 80.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 80 sekaligus merangkum seri Teori Sistem Kendali pada cabang Kontrol Mekatronika dan Robotika. Sumber: Khalil (2002); Slotine &amp; Li (1991); Åström &amp; Wittenmark (2008); Rawlings, Mayne, &amp; Diehl (2017/2020).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada pemahaman persamaan matematis tanpa pernah mencoba simulasi uji gangguan dan saturasi pada minimal satu studi kasus nyata.</p>
  </details>
</details>
