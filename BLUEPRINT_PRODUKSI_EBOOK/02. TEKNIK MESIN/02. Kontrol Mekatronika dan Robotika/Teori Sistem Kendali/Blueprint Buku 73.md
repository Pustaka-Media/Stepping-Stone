<h1>Membaca di Domain Frekuensi: Bode, Nyquist, dan Margin Kestabilan</h1>
<h2>Daftar Bab Buku 73</h2>
<p><strong>Batas Cakupan:</strong> Buku 73 membahas analisis sistem kendali linier invarian waktu (LTI) pada domain frekuensi: respons frekuensi sinusoidal $G(j\omega)$, skala desibel dan oktaf/dekade, konstruksi serta pembacaan diagram Bode asimtotik dan eksak (gain, integrator, pole/zero orde-1 dan orde-2, tunda waktu murni), diagram polar/Nyquist, prinsip argumen Cauchy dan kriteria kestabilan Nyquist, margin penguatan (GM), margin fasa (PM), bandwidth lup tertutup, puncak resonansi ($M_r$), pengenalan singkat diagram Nichols, serta kompensator lead/lag berbasis domain frekuensi. Tidak membahas penalaan praktis PID di lapangan (Buku 74), pemodelan awal persamaan diferensial dan root locus (Buku 69-72), atau perancangan state-space/LQR.</p>
<h3>Daftar Rujukan Utama</h3>
<ol>
  <li>Ogata, K. (2010). *Modern Control Engineering* (ed. ke-5). Pearson. ISBN `978-0-13-615673-4`. https://www.pearson.com/en-us/subject-catalog/p/modern-control-engineering/P200000003521/9780136156734</li>
  <li>Nise, N. S. (2019). *Control Systems Engineering* (ed. ke-8). John Wiley & Sons. ISBN `978-1-119-47422-7`. https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227</li>
  <li>Åström, K. J., & Murray, R. M. (2021). *Feedback Systems: An Introduction for Scientists and Engineers* (ed. ke-2). Princeton University Press. ISBN `978-0-691-19398-4`. https://books.google.com/books/about/Feedback_Systems.html?hl=id&id=l50DEAAAQBAJ</li>
</ol>
<details><summary><h2>Bab 1: Fondasi Respons Frekuensi dan Skala Logaritmik</h2></summary>
<details><summary><h3>A. Pengertian respons frekuensi keadaan tunak $G(j\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengertian respons frekuensi keadaan tunak $G(j\omega)$ pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa masukan sinusoidal pada sistem LTI stabil selalu menghasilkan keluaran sinusoidal berfrekuensi sama dengan perubahan amplitudo dan fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $s = j\omega$ ke fungsi alih $G(s)$</li>
    <li>Penguatan magnitudo $|G(j\omega)|$ dan pergeseran fasa $\angle G(j\omega)$</li>
    <li>Syarat sistem stabil sebelum respons tunak dapat diamati</li>
    <li>Hubungan eksperimental uji sinus (frequency sweep) di lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Respons frekuensi $G(j\omega)$ adalah fungsi bilangan kompleks yang menyatakan rasio amplitudo dan beda fasa antara keluaran tunak dan masukan sinusoidal $u(t) = A \sin(\omega t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran tunak: $y_{\text{ss}}(t) = A |G(j\omega)| \sin(\omega t + \angle G(j\omega))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem $G(s) = 10/(s+2)$ diberi masukan $u(t) = 3\sin(2t)$. Nilai $G(j2) = 10/(2+j2)$ memiliki $|G(j2)| = 10/\sqrt{8} \approx 3,536$ dan fasa $-45^\circ$, sehingga $y_{\text{ss}}(t) \approx 10,61\sin(2t - 45^\circ)$. Latihan: berapa beda fasa jika $\omega = 0$ (masukan DC)? Jawaban: $0^\circ$ (selama penguatan DC positif).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas respons transien awal (meluruh eksponensial).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh Bab 2 hingga Bab 18. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus respons sinusoidal tunak pada plant yang tidak stabil.</p>
</details>
<details><summary><h3>B. Skala desibel (dB), dekade, dan oktaf</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas skala desibel (dB), dekade, dan oktaf pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah perkalian rasio penguatan menjadi penjumlahan logaritmik agar grafik mudah dijumlahkan secara visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi magnitudo dalam dB: $20\log_{10}|G(j\omega)|$</li>
    <li>Pengertian satu dekade (10x frekuensi) dan satu oktaf (2x frekuensi)</li>
    <li>Pasangan hafal cepat: 0 dB = 1, +20 dB = 10, -3 dB = 0,707</li>
    <li>Konversi kemiringan $-20$ dB/dekade setara $-6$ dB/oktaf</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desibel pada fungsi alih kontrol selalu menggunakan pengali 20 (berbasis rasio amplitudo, bukan daya). Perkalian dua blok $G_1(j\omega)G_2(j\omega)$ berubah menjadi penjumlahan langsung dalam dB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$|G|_{\text{dB}} = 20\log_{10}|G(j\omega)|$; konversi balik $|G| = 10^{|G|_{\text{dB}}/20}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rasio penguatan $5$ setara $20\log_{10}(5) \approx +13,98$ dB, sedangkan penguatan $0,25$ setara $20\log_{10}(0,25) \approx -12,04$ dB. Latihan: berapa desibel yang setara dengan rasio amplitudo $100$? Jawaban: $+40$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dBm atau dBW pada sistem telekomunikasi RF.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada seluruh diagram Bode Bab 2 sampai Bab 5. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $10\log_{10}|G|$ (rumus daya) alih-alih $20\log_{10}|G|$ untuk fungsi alih sistem kendali.</p>
</details>
<details><summary><h3>C. Hubungan domain waktu dan domain frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan domain waktu dan domain frekuensi pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menautkan parameter respons undak (rise time, overshoot) dengan ciri frekuensi (bandwidth, puncak resonansi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi tinggi berkaitan dengan bagian cepat respons transien</li>
    <li>Frekuensi rendah berkaitan dengan kesalahan keadaan tunak</li>
    <li>Pengaruh bandwidth lebih lebar terhadap kecepatan reaksi dan kepekaan derau</li>
    <li>Trade-off antara kinerja pelacakan dan peredaman noise sensor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis frekuensi tidak menggantikan domain waktu, melainkan memberi kacamata pelengkap yang memudahkan desain filter dan analisis kestabilan relatif secara aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan kasar sistem orde-2 dominan: $\omega_{\text{BW}} \approx \omega_n \sqrt{1 - 2\zeta^2 + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem orde-2 dengan $\zeta = 0,707$ dan $\omega_n = 10$ rad/s memiliki bandwidth tepat $\omega_{\text{BW}} = 10$ rad/s. Latihan: apabila bandwidth lup tertutup diperbesar 3 kali lipat, apa risiko utamanya pada sinyal sensor? Jawaban: derau sensor frekuensi tinggi ikut lolos lebih kuat ke aktuator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi wavelet waktu-frekuensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 69-71 dengan Bab 11 (margin dan bandwidth). Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bandwidth tak terbatas selalu menghasilkan kinerja mesin terbaik di dunia nyata.</p>
</details>
<details><summary><h3>D. Bentuk standar Bode (time-constant form) vs pole-zero form</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk standar Bode (time-constant form) vs pole-zero form pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah fungsi alih dari bentuk faktor $(s + a)$ ke bentuk konstanta waktu $(\tau s + 1)$ sebelum menggambar Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran seluruh pole dan zero riil agar konstanta di belakang bernilai `1`</li>
    <li>Pengeluaran penguatan DC statis $K_{\text{DC}}$</li>
    <li>Kemudahan membaca langsung frekuensi sudut (corner frequency) $\omega_c = 1/\tau$</li>
    <li>Pencegahan salah hitung penguatan pada frekuensi rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Bode menormalkan setiap faktor menjadi $(1 + s/\omega_c)$ sehingga nilai magnitudo setiap faktor pada $\omega \ll \omega_c$ bernilai 0 dB dan seluruh penguatan statis terkumpul di konstanta $K$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh konversi: $\frac{20}{s + 5} = \frac{20/5}{1 + s/5} = \frac{4}{1 + s/5}$, sehingga $K_{\text{DC}} = 4$ ($+12,04$ dB) dan $\omega_c = 5$ rad/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ubah $G(s) = \frac{10(s + 2)}{s(s + 4)}$ ke bentuk Bode. Keluarkan 2 dari pembilang dan 4 dari penyebut: $G(s) = \frac{5(1 + s/2)}{s(1 + s/4)}$, sehingga penguatan awal $K = 5$ ($+13,98$ dB). Latihan: berapa konstanta $K$ bentuk Bode untuk $G(s) = \frac{30}{s+10}$? Jawaban: $K = 3$ ($+9,54$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk canonical state-space.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dilakukan sebelum menggambar diagram Bode pada Bab 2. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membaca angka `20` pada $20/(s+5)$ sebagai penguatan DC padahal nilai DC sebenarnya `4`.</p>
</details>
<details><summary><h3>E. Pembacaan logaritmik dan akurasi interpolasi frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembacaan logaritmik dan akurasi interpolasi frekuensi pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan posisi titik frekuensi antara (seperti 2, 3, dan 5 rad/s) pada sumbu mendatar logaritmik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak relatif $\log_{10}(2) \approx 0,301$ dekade dan $\log_{10}(5) \approx 0,699$ dekade</li>
    <li>Simetri letak angka 2 dari 1 dan angka 5 dari 10 pada skala log</li>
    <li>Kesalahan membaca titik tengah fisik dekade sebagai `5` (sebenarnya $\sqrt{10} \approx 3,16$)</li>
    <li>Penggunaan frekuensi sudut dalam rad/s vs Hz ($\omega = 2\pi f$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kertas semilog, jarak fisik sebanding dengan $\log_{10}(\omega)$; titik tengah antara 1 dan 10 adalah $10^{0,5} \approx 3,16$, bukan 5,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Posisi pecahan di dalam satu dekade $[\omega_0, 10\omega_0]$: $x = \log_{10}(\omega / \omega_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dekade 1 hingga 10 rad/s, titik $2$ rad/s terletak di $30,1\%$ lebar dekade, titik $3,16$ rad/s di $50\%$, dan titik $5$ rad/s di $69,9\%$. Latihan: konversikan frekuensi sudut $\omega = 62,83$ rad/s ke Hertz. Jawaban: $f = 62,83 / (2\pi) \approx 10$ Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grafik skala log-log PSD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian pembacaan frekuensi crossover di Bab 9-11. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $2\pi$ ketika membandingkan frekuensi dalam Hz (datasheet sensor) dengan $\omega$ dalam rad/s.</p>
</details>
<details><summary><h3>F. Pengantar blok pembentuk sistem kendali lup terbuka $L(s)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengantar blok pembentuk sistem kendali lup terbuka $L(s)$ pada cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan tegas antara fungsi alih lup terbuka $L(s) = C(s)P(s)$ dan fungsi alih lup tertutup $T(s)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran $L(s) = C(s)P(s)H(s)$ sebagai objek utama uji kestabilan Bode/Nyquist</li>
    <li>Pengaruh umpan balik tidak satuan $H(s) \ne 1$</li>
    <li>Pengaitan $T(s) = L(s)/(1+L(s))$ dan sensitivitas $S(s) = 1/(1+L(s))$</li>
    <li>Alasan akar penyebut $1 + L(s) = 0$ menentukan kestabilan sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Bode dan Nyquist hampir selalu digambar untuk fungsi alih **lup terbuka** $L(j\omega)$ karena sifat stabilitas lup tertutup sepenuhnya ditentukan oleh seberapa dekat kurva $L(j\omega)$ mendekati titik kritis $-1 + j0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T(j\omega) = \frac{L(j\omega)}{1 + L(j\omega)}$ dan $S(j\omega) = \frac{1}{1 + L(j\omega)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada suatu frekuensi $L(j\omega) = -0,9 + j0$, maka $1 + L(j\omega) = 0,1$, sehingga penguatan lup tertutup melonjak menjadi $|T(j\omega)| = 0,9 / 0,1 = 9$ (mendekati tidak stabil). Latihan: kapan $|T(j\omega)|$ menuju tak terhingga? Jawaban: ketika $L(j\omega) = -1 + j0$ (magnitudo 1 = 0 dB dan fasa $-180^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem umpan balik MIMO.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama menuju kriteria Nyquist (Bab 7-8). Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar diagram Bode dari $T(s)$ lup tertutup lalu mencoba membaca margin fasa darinya.</p>
</details>
</details>
<details><summary><h2>Bab 2: Konstruksi Diagram Bode Asimtotik: Faktor Dasar</h2></summary>
<details><summary><h3>A. Faktor penguatan konstan $K$ dan tanda negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas faktor penguatan konstan $K$ dan tanda negatif pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan kontribusi garis datar magnitudo dan fasa dari penguatan konstan positif maupun negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnitudo konstan $20\log_{10}|K|$ dB di semua frekuensi</li>
    <li>Fasa $0^\circ$ jika $K > 0$ dan $-180^\circ$ (atau $+180^\circ$) jika $K < 0$</li>
    <li>Efek menaikkan $K$ menggeser seluruh kurva magnitudo ke atas tanpa mengubah fasa</li>
    <li>Dampak langsung kenaikan $K$ terhadap pergeseran frekuensi crossover</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan statis $K$ hanya menggeser vertikal kurva magnitudo Bode sebesar $20\log_{10}|K|$ dB; kurva fasa tidak bergeser sama sekali selama $K$ tetap positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M(\omega) = 20\log_{10}|K|$ dB; $\phi(\omega) = 0^\circ$ ($K > 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan $K$ dari 2 ($+6,02$ dB) menjadi 20 ($+26,02$ dB) mengangkat seluruh diagram magnitudo tepat $+20$ dB. Latihan: berapa pergeseran fasa oleh faktor $K = 50$? Jawaban: $0^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penguatan tak linier saturasi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar Bab 2.B hingga Bab 3. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan penguatan proporsional $K$ akan ikut mengubah bentuk kurva fasa.</p>
</details>
<details><summary><h3>B. Faktor integrator ($1/s$) dan diferensiator ($s$) di titik asal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas faktor integrator ($1/s$) dan diferensiator ($s$) di titik asal pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar kemiringan $\pm 20$ dB/dekade dan fasa konstan $\pm 90^\circ$ dari faktor $s^{\pm n}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrator $1/(j\omega)$: kemiringan $-20$ dB/dekade, lewat 0 dB di $\omega = 1$ rad/s, fasa $-90^\circ$</li>
    <li>Diferensiator $j\omega$: kemiringan $+20$ dB/dekade, lewat 0 dB di $\omega = 1$ rad/s, fasa $+90^\circ$</li>
    <li>Faktor ganda $1/s^2$: kemiringan $-40$ dB/dekade, fasa $-180^\circ$</li>
    <li>Kaitannya dengan tipe sistem (Type 0, 1, 2) dan kesalahan tunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pole di titik asal ($1/s$) memberi kemiringan konstan $-20$ dB/dekade serta fasa $-90^\circ$ di seluruh spektrum frekuensi; setiap zero di titik asal ($s$) memberi efek kebalikannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $G(s) = 1/s^n$: $M(\omega) = -20n\log_{10}(\omega)$ dB dan $\phi(\omega) = -90n^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: faktor $1/(j\omega)^2$ pada $\omega = 10$ rad/s memiliki magnitudo $-40\log_{10}(10) = -40$ dB dan fasa konstan $-180^\circ$. Latihan: pada frekuensi berapa garis magnitudo $K/s$ dengan $K = 5$ memotong sumbu 0 dB? Jawaban: di $\omega = 5$ rad/s (karena $|5/(j5)| = 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrator fraksional.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penentuan tipe sistem dari kemiringan awal Bode (Bab 5.A). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan titik acuan bahwa garis $1/(j\omega)$ selalu melintasi 0 dB tepat pada $\omega = 1$ rad/s.</p>
</details>
<details><summary><h3>C. Pole orde-1 riil $(1 + s/\omega_c)^{-1}$ dan koreksi eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pole orde-1 riil $(1 + s/\omega_c)^{-1}$ dan koreksi eksak pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar asimtot magnitudo dan fasa pole orde-1 serta menambahkan koreksi $-3$ dB di frekuensi sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtot magnitudo: 0 dB ($ω < ω_c$), turun $-20$ dB/dekade ($ω > ω_c$)</li>
    <li>Koreksi magnitudo eksak: $-3,01$ dB di $\omega_c$ dan $-0,97$ dB di $0,5\omega_c$ / $2\omega_c$</li>
    <li>Asimtot fasa: $0^\circ$ ($\le 0,1\omega_c$), $-45^\circ$ ($\omega_c$), $-90^\circ$ ($\ge 10\omega_c$)</li>
    <li>Penggunaan nilai eksak $-\arctan(\omega/\omega_c)$ untuk menghitung margin fasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pole orde-1 bertindak seperti filter lolos rendah (low-pass) yang mulai melemahkan amplitudo di atas frekuensi sudut $\omega_c$ dengan pengurangan fasa maksimum $-90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M(\omega) = -20\log_{10}\sqrt{1 + (\omega/\omega_c)^2}$; $\phi(\omega) = -\arctan(\omega/\omega_c)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $G(s) = 1/(1 + s/4)$ pada $\omega = 4$ rad/s, magnitudo eksaknya $-3,01$ dB ($0,707$) dan fasanya tepat $-45^\circ$. Pada $\omega = 40$ rad/s, magnitudo $\approx -20,04$ dB dan fasa $\approx -84,3^\circ$. Latihan: berapa beda fasa asimtot vs eksak pada $\omega = 0,1\omega_c$? Jawaban: asimtot $0^\circ$, eksak $-\arctan(0,1) \approx -5,7^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pole kompleks konjugat (dibahas di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Komponen paling sering muncul pada model motor dan filter termal. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fasa sudah benar-benar $0^\circ$ di $\omega = 0,2\omega_c$ sehingga hitungan margin fasa meleset sekitar $11^\circ$.</p>
</details>
<details><summary><h3>D. Zero orde-1 riil $(1 + s/\omega_c)$ dan sifat kebalikannya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas zero orde-1 riil $(1 + s/\omega_c)$ dan sifat kebalikannya pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar diagram Bode dari zero di bidang kiri (LHP) sebagai pencerminan vertikal pole orde-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtot magnitudo: 0 dB ($ω < ω_c$), naik $+20$ dB/dekade ($ω > ω_c$)</li>
    <li>Koreksi eksak $+3,01$ dB tepat di $\omega_c$</li>
    <li>Fasa naik dari $0^\circ$ menuju $+90^\circ$ ($+45^\circ$ di $\omega_c$)</li>
    <li>Peran zero LHP dalam memperbaiki margin fasa (kompensator lead/PD)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zero orde-1 di bidang kiri menaikkan magnitudo pada frekuensi tinggi sekaligus menyumbang fasa positif (phase lead) yang sangat berguna untuk menstabilkan sistem umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M(\omega) = +20\log_{10}\sqrt{1 + (\omega/\omega_c)^2}$; $\phi(\omega) = +\arctan(\omega/\omega_c)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: zero $(1 + s/10)$ pada $\omega = 20$ rad/s menyumbang magnitudo $20\log_{10}\sqrt{1 + 4} \approx +6,99$ dB dan fasa $+\arctan(2) \approx +63,4^\circ$. Latihan: pada frekuensi berapa sebuah zero $(1 + s/5)$ menyumbang fasa tepat $+45^\circ$? Jawaban: tepat di $\omega = 5$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas zero bidang kanan / non-minimum phase (dibahas di Bab 4.B).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada kompensator lead (Bab 14). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa zero LHP menaikkan penguatan frekuensi tinggi sehingga memperkuat noise sensor.</p>
</details>
<details><summary><h3>E. Penjumlahan superposisi banyak faktor orde-1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penjumlahan superposisi banyak faktor orde-1 pada cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan beberapa pole dan zero riil menjadi satu diagram Bode utuh secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurutan seluruh frekuensi sudut dari terkecil ke terbesar</li>
    <li>Pembuatan tabel perubahan kemiringan magnitudo di tiap frekuensi sudut</li>
    <li>Penjumlahan aljabar fasa dari masing-masing faktor</li>
    <li>Verifikasi cepat kemiringan akhir ($-20(p - z)$ dB/dekade)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena skala magnitudo bersifat logaritmik, diagram Bode dari fungsi alih kompleks diperoleh cukup dengan menjumlahkan grafik sederhana masing-masing faktor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan frekuensi tinggi: $m_{\infty} = -20(n_p - n_z)$ dB/dekade; fasa frekuensi tinggi (minimum-phase): $-90(n_p - n_z)^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L(s) = \frac{10}{s(1+s/2)(1+s/20)}$ memiliki $n_p = 3, n_z = 0$: kemiringan awal $-20$ dB/dekade (dari $1/s$), berubah ke $-40$ di $\omega = 2$, lalu $-60$ dB/dekade di $\omega = 20$, dengan fasa menuju $-270^\circ$. Latihan: berapa kemiringan akhir jika ada 4 pole dan 1 zero? Jawaban: $-20(4 - 1) = -60$ dB/dekade.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus pole/zero berimpit persis yang saling meniadakan.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada seluruh analisis Bode Bab 5 sampai Bab 12. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan nilai dB antar blok alih-alih menjumlahkannya.</p>
</details>
</details>
<details><summary><h2>Bab 3: Faktor Orde-2 dan Fenomena Resonansi</h2></summary>
<details><summary><h3>A. Bentuk standar pole kompleks konjugat orde-2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk standar pole kompleks konjugat orde-2 pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali frekuensi alami $\omega_n$ dan rasio redaman $\zeta$ pada penyebut kuadratik di diagram Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk normal: $\big(1 + \frac{2\zeta}{\omega_n}s + \frac{s^2}{\omega_n^2}\big)^{-1}$</li>
    <li>Asimtot magnitudo datar 0 dB hingga $\omega_n$, lalu turun $-40$ dB/dekade</li>
    <li>Pengaruh besar $\zeta$ terhadap tinggi lonjakan di sekitar $\omega_n$</li>
    <li>Perbedaan kasus underdamped ($0 < \zeta < 1$) dari dua pole riil terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan pole kompleks konjugat menghasilkan perubahan kemiringan dua kali lebih tajam ($-40$ dB/dekade) dan pergeseran fasa total $-180^\circ$ di sekitar $\omega_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M(\omega) = -20\log_{10}\sqrt{(1 - u^2)^2 + (2\zeta u)^2}$ dengan $u = \omega/\omega_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega = \omega_n$ ($u = 1$), magnitudo bernilai $-20\log_{10}(2\zeta)$. Untuk $\zeta = 0,1$, terjadi lonjakan resonansi sebesar $-20\log_{10}(0,2) \approx +13,98$ dB tepat di $\omega_n$. Latihan: berapa koreksi magnitudo di $\omega_n$ bila $\zeta = 0,5$? Jawaban: $-20\log_{10}(1) = 0$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem mekanis multi-DOF beresonansi banyak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan lonjakan getaran mekanis pada Bab 16. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua sistem orde-2 selalu memiliki lonjakan resonansi (padahal hanya terjadi jika $\zeta < 0,707$).</p>
</details>
<details><summary><h3>B. Puncak resonansi $M_r$ dan frekuensi resonansi $\omega_r$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas puncak resonansi $M_r$ dan frekuensi resonansi $\omega_r$ pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tinggi maksimum kurva magnitudo dan letak frekuensinya untuk sistem underdamped.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat munculnya puncak resonansi: $0 < \zeta < 1/\sqrt{2} \approx 0,707$</li>
    <li>Rumus frekuensi resonansi $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$</li>
    <li>Rumus puncak resonansi $M_r = 1 / (2\zeta\sqrt{1 - \zeta^2})$</li>
    <li>Pergeseran $\omega_r$ selalu sedikit di bawah $\omega_n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak resonansi menunjukkan penguatan energi terbesar ketika frekuensi eksitasi sejajar dengan mode getar alami sistem yang kurang teredam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$; $M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$ (untuk $\zeta \le 0,707$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suspensi/lengan dengan $\omega_n = 20$ rad/s dan $\zeta = 0,25$ memiliki $\omega_r = 20\sqrt{1 - 0,125} \approx 18,71$ rad/s dan $M_r = 1/(0,5\sqrt{0,9375}) \approx 2,066$ ($+6,30$ dB). Latihan: berapa nilai puncak $M_r$ jika $\zeta = 0,8$? Jawaban: tidak ada puncak resonansi di atas penguatan DC ($M_r = 1$ atau $0$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi parameter modal dari uji ketuk.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan margin fasa di Bab 11.C. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan frekuensi resonansi $\omega_r$ persis dengan frekuensi alami $\omega_n$ tanpa faktor $\sqrt{1 - 2\zeta^2}$.</p>
</details>
<details><summary><h3>C. Ketajaman transisi fasa pole orde-2 terhadap nilai $\zeta$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ketajaman transisi fasa pole orde-2 terhadap nilai $\zeta$ pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana nilai $\zeta$ yang sangat kecil membuat fasa jatuh drastis dari $0^\circ$ ke $-180^\circ$ di sekitar $\omega_n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fasa tepat $-90^\circ$ selalu terjadi di $\omega = \omega_n$ untuk semua $\zeta > 0$</li>
    <li>Semakin kecil $\zeta$, semakin curam kemiringan penurunan fasa</li>
    <li>Dampak jatuhnya fasa mendadak terhadap kestabilan lup tertutup</li>
    <li>Rumus fasa eksak dengan `atan2` agar tidak salah kuadran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $\omega$ melintasi $\omega_n$, bagian riil penyebut $(1 - u^2)$ berganti tanda dari positif ke negatif sehingga fasa melompat melewati $-90^\circ$ menuju $-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\phi(\omega) = -\text{atan2}(2\zeta u,\; 1 - u^2)$ (selalu berada di $[0^\circ, -180^\circ]$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\zeta = 0,1$, di $u = 0,8$ fasa baru $-\text{atan2}(0,16,\; 0,36) \approx -24,0^\circ$, di $u = 1$ tepat $-90^\circ$, dan di $u = 1,2$ langsung anjlok ke $-\text{atan2}(0,24,\; -0,44) \approx -151,4^\circ$. Latihan: mengapa rumus $\arctan(2\zeta u / (1 - u^2))$ biasa sering salah saat $u > 1$? Jawaban: karena `atan` mengembalikan sudut positif kuadran I alih-alih negatif kuadran II/III.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter notch digital.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai saat membaca grafik margin fasa pada plant lentur. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $-180^\circ$ pada hasil `atan()` ketika $\omega > \omega_n$.</p>
</details>
<details><summary><h3>D. Zero kompleks konjugat (anti-resonansi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas zero kompleks konjugat (anti-resonansi) pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali bentuk takik (dip) pada diagram Bode akibat sepasang zero kompleks konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemunculan lembah tajam pada magnitudo di sekitar $\omega_z$</li>
    <li>Kenaikan kemiringan $+40$ dB/dekade di atas $\omega_z$</li>
    <li>Perubahan fasa $+180^\circ$ dari nol menuju $+180^\circ$</li>
    <li>Contoh fisik pada sistem mekanis dua massa terhubung pegas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anti-resonansi terjadi pada sistem mekanis bercabang ketika massa sekunder menyerap seluruh energi getaran sehingga keluaran titik ukur hampir diam pada frekuensi $\omega_z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M(\omega) = +20\log_{10}\sqrt{(1 - u^2)^2 + (2\zeta_z u)^2}$ dengan $u = \omega/\omega_z$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan zero dengan $\zeta_z = 0,05$ di $\omega_z = 50$ rad/s menciptakan cekungan tajam sebesar $20\log_{10}(0,1) = -20$ dB tepat di $\omega = 50$ rad/s. Latihan: berapa total kenaikan fasa dari zero kompleks konjugat LHP saat $\omega \to \infty$? Jawaban: $+180^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan tuned mass damper.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan pole resonansi pada plant fleksibel (Bab 16). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cekungan anti-resonansi berarti penguatan sensor selalu rusak pada frekuensi tersebut.</p>
</details>
<details><summary><h3>E. Pendekatan estimasi $\zeta$ dari tinggi puncak resonansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pendekatan estimasi $\zeta$ dari tinggi puncak resonansi pada cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan redaman sistem secara cepat langsung dari kurva Bode hasil pengukuran eksperimen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tinggi puncak $M_{r,\text{dB}}$ terhadap nilai datar frekuensi rendah</li>
    <li>Penggunaan rumus aproksimasi untuk redaman kecil ($\zeta \approx 1 / (2 M_r)$)</li>
    <li>Pengecekan konsistensi dengan lebar pita setengah daya ($-3$ dB)</li>
    <li>Pengenalan batasan derau pengukuran saat membaca puncak tajam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem yang sedikit teredam ($\zeta < 0,3$), faktor $\sqrt{1 - \zeta^2}$ mendekati 1 sehingga rasio redaman dapat ditaksir cepat langsung dari tinggi puncak resonansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi $\zeta < 0,3$: $M_r \approx \frac{1}{2\zeta} \Rightarrow \zeta \approx \frac{1}{2 \cdot 10^{M_{r,\text{dB}}/20}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik Bode terukur menunjukkan puncak resonansi $+12$ dB ($M_r \approx 3,98$) di atas level DC; estimasi cepat redamannya adalah $\zeta \approx 1 / (2 \times 3,98) \approx 0,126$. Latihan: apakah estimasi $1/(2M_r)$ akurat jika $M_r = 1,2$ dB? Jawaban: kurang akurat karena $\zeta$ sudah cukup besar (~0,55).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi subspace atau fitting kurva kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan faktor orde-2 sebelum tunda waktu (Bab 4). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\zeta$ dari puncak absolut tanpa mengurangkan penguatan frekuensi rendah (DC gain) terlebih dahulu.</p>
</details>
</details>
<details><summary><h2>Bab 4: Tunda Waktu Murni dan Sistem Non-Minimum Phase</h2></summary>
<details><summary><h3>A. Respons frekuensi tunda waktu murni $e^{-sT}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas respons frekuensi tunda waktu murni $e^{-sT}$ pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa waktu tunda (dead time) tidak mengubah magnitudo tetapi menggerus fasa secara linier terhadap frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnitudo konstan $|e^{-j\omega T}| = 1$ (0 dB di semua frekuensi)</li>
    <li>Penurunan fasa linier: $\phi(\omega) = -\omega T$ radian ($-57,3\,\omega T$ derajat)</li>
    <li>Mengapa pada sumbu logaritmik kurva fasa melengkung jatuh sangat curam</li>
    <li>Dampak fatal tunda waktu terhadap batas bandwidth maksimum sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunda murni $T$ (misal akibat konveyor, pipa aliran fluida, atau jeda komunikasi digital) tidak melemahkan amplitudo sinyal sama sekali, tetapi menggeser fasa mundur tanpa batas seiring naiknya frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$|e^{-j\omega T}|_{\text{dB}} = 0$ dB; $\phi(\omega) = -\omega T \cdot \frac{180^\circ}{\pi}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu tunda hanya $T = 0,05$ detik pada $\omega = 10$ rad/s sudah memakan fasa $-10 \times 0,05 \times 57,3^\circ = -28,65^\circ$. Jika bandwidth didorong ke $\omega = 40$ rad/s, fasa langsung habis $-114,6^\circ$! Latihan: pada frekuensi berapa tunda waktu $T = 0,1$ s menghasilkan pergeseran fasa tepat $-90^\circ$? Jawaban: $\omega = (\pi/2) / 0,1 \approx 15,71$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prediktor Smith secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan kontrol proses pada Bab 17. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu tunda sampling/komunikasi digital pada desain loop berkecepatan tinggi.</p>
</details>
<details><summary><h3>B. Zero bidang kanan (RHP zero) dan efek inverse response</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas zero bidang kanan (RHP zero) dan efek inverse response pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan zero bidang kiri (minimum phase) dari zero bidang kanan (non-minimum phase) yang memiliki magnitudo sama tetapi fasa negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $(1 + s/\omega_z)$ vs $(1 - s/\omega_z)$: magnitudo identik</li>
    <li>Fasa zero RHP turun dari $0^\circ$ ke $-90^\circ$ (seperti pole!)</li>
    <li>Hubungan fisik dengan respons awal bergerak berlawanan (undershoot)</li>
    <li>Batas bandwidth lup tertutup akibat zero RHP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem non-minimum phase mengandung zero di sebelah kanan sumbu imajiner (RHP) atau waktu tunda murni; secara Bode, magnitudo naik $+20$ dB/dekade tetapi fasa justru **turun** $-90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $G(s) = (1 - s/\omega_z)$: $M(\omega) = +20\log_{10}\sqrt{1 + (\omega/\omega_z)^2}$; $\phi(\omega) = -\arctan(\omega/\omega_z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: zero RHP $(1 - s/5)$ pada $\omega = 5$ rad/s menambah magnitudo $+3,01$ dB namun sekaligus memotong fasa sebesar $-45^\circ$. Latihan: apa yang biasanya terlihat di domain waktu bila plant memiliki zero RHP? Jawaban: respons undak awalnya turun/bergerak ke arah berlawanan sebelum naik menuju nilai akhir (inverse response).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pengendali optimal $H_\infty$ untuk RHP zero.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan batas fundamental di Bab 11.E. Rujukan: Åström & Murray (2021), Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar fasa zero RHP naik $+90^\circ$ karena hanya melihat letaknya di pembilang.</p>
</details>
<details><summary><h3>C. Aproksimasi Padé untuk tunda waktu murni</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas aproksimasi Padé untuk tunda waktu murni pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi fungsi transendental $e^{-sT}$ menjadi fungsi rasional agar dapat dianalisis menggunakan pole-zero atau root locus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi Padé orde-1: $e^{-sT} \approx \frac{1 - sT/2}{1 + sT/2}$</li>
    <li>Pemisahan 1 pole LHP dan 1 zero RHP simetris</li>
    <li>Rentang keabsahan frekuensi (akurat fasa hingga $\omega T \approx 1$ rad)</li>
    <li>Peningkatan akurasi memakai Padé orde-2 untuk $\omega T$ lebih besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi Padé menjaga magnitudo tetap tepat 1 (0 dB, sifat all-pass) sambil meniru penurunan fasa tunda waktu murni memakai zero RHP dan pole LHP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padé orde-1: $e^{-sT} \approx \frac{1 - (T/2)s}{1 + (T/2)s}$, fasa $\phi_{\text{Padé}}(\omega) = -2\arctan(\omega T/2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $T = 0,2$ s pada $\omega = 5$ rad/s ($\omega T = 1$), fasa eksak adalah $-57,3^\circ$ sedangkan Padé orde-1 memberi $-2\arctan(0,5) \approx -53,1^\circ$ (galat hanya $4,2^\circ$). Latihan: berapa magnitudo Padé orde-1 di seluruh frekuensi? Jawaban: tepat 1 (0 dB) karena pembilang dan penyebut memiliki magnitudo sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret Taylor tak stabil untuk $e^{-sT}$.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa tunda waktu berperilaku mirip zero RHP (Bab 4.B). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Padé orde-1 jauh di atas $\omega T = 2$ rad di mana fasanya mendatar di $-180^\circ$ alih-alih terus turun.</p>
</details>
<details><summary><h3>D. Menghitung selisih fasa sistem non-minimum phase vs minimum phase</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung selisih fasa sistem non-minimum phase vs minimum phase pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dari kurva Bode eksperimen apakah sebuah plant menyembunyikan waktu tunda atau zero RHP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema hubungan Bode antara kemiringan magnitudo dan fasa pada sistem minimum phase</li>
    <li>Gejala fasa jauh lebih negatif dibanding yang diprediksi kemiringan magnitudo</li>
    <li>Perkiraan besar tunda waktu tersembunyi dari grafik selisih fasa</li>
    <li>Implikasi ketidakmampuan membatalkan zero RHP dengan pole kontroler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem minimum phase, fasa dapat dihitung tunggal dari kemiringan magnitudo; kelebihan lag fasa yang terus membesar linier terhadap frekuensi menyingkap keberadaan waktu tunda atau zero RHP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{est}} \approx \Delta\phi_{\text{rad}} / \omega$ pada frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plant dengan kemiringan $-20$ dB/dekade seharusnya memiliki fasa $-90^\circ$, tetapi terukur $-147,3^\circ$ pada $\omega = 10$ rad/s; kelebihan lag $57,3^\circ$ ($1$ rad) menandakan adanya tunda waktu sekitar $1/10 = 0,1$ detik. Latihan: bolehkah kontroler menempatkan pole RHP untuk membatalkan zero RHP? Jawaban: tidak, karena menimbulkan ketidakstabilan internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral sensitivitas Bode penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan saat identifikasi sistem Bab 5.B. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengompensasi tunda waktu murni hanya dengan menambahkan penguatan P yang makin besar.</p>
</details>
<details><summary><h3>E. Efek tunda sampling digital dan zero-order hold (ZOH)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas efek tunda sampling digital dan zero-order hold (ZOH) pada cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir kerugian fasa akibat siklus sampling mikroprosesor dan DAC agar desain analog tetap aman saat didigitalkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu tunda efektif rata-rata ZOH sebesar setengah periode sampling ($T_s / 2$)</li>
    <li>Penurunan fasa tambahan $\Delta\phi_{\text{ZOH}} \approx -\omega_c T_s / 2$ radian</li>
    <li>Aturan praktis laju sampling $\omega_s \ge 10 \omega_c$ hingga $20 \omega_c$</li>
    <li>Pengaitan langsung dengan margin fasa yang tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali kontroler analog diterapkan pada mikrokontroler dengan periode sampling $T_s$, proses menahan keluaran (ZOH) menyuntikkan tunda efektif sekitar $T_s / 2$ yang langsung memakan margin fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerugian fasa ZOH: $\Delta\phi_{\text{ZOH}} \approx -\frac{\omega_c T_s}{2} \cdot \frac{180^\circ}{\pi}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontroler dengan bandwidth $\omega_c = 20$ rad/s dijalankan pada loop digital 50 Hz ($T_s = 0,02$ s) kehilangan fasa $\approx 20 \times 0,01 \times 57,3^\circ = 11,5^\circ$. Menaikkan laju ke 200 Hz ($T_s = 0,005$ s) memangkas kerugian menjadi hanya $2,9^\circ$. Latihan: jika hanya boleh kehilangan maksimal $5^\circ$ akibat ZOH pada $\omega_c = 50$ rad/s, berapa $T_s$ maksimumnya? Jawaban: $T_s \le 2 \times (5 \pi / 180) / 50 \approx 3,5$ ms ($f_s \ge 286$ Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi bilinear Tustin (kontrol digital penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori frekuensi dengan implementasi timer Buku 61. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lag ZOH saat memindahkan rancangan kontinu ke firmware mikrokontroler.</p>
</details>
</details>
<details><summary><h2>Bab 5: Membaca Tipe Sistem dan Identifikasi dari Diagram Bode</h2></summary>
<details><summary><h3>A. Menentukan tipe sistem dan konstanta kesalahan tunak dari Bode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menentukan tipe sistem dan konstanta kesalahan tunak dari Bode pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca langsung apakah sistem ber-tipe 0, 1, atau 2 dari kemiringan awal frekuensi rendah diagram Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan 0 dB/dekade = Tipe 0 ($K_p$ terbaca dari level DC)</li>
    <li>Kemiringan $-20$ dB/dekade = Tipe 1 ($K_v$ adalah frekuensi perpotongan asimtot awal dengan 0 dB)</li>
    <li>Kemiringan $-40$ dB/dekade = Tipe 2 ($\sqrt{K_a}$ adalah perpotongan asimtot awal dengan 0 dB)</li>
    <li>Hubungan dengan kesalahan keadaan tunak $e_{ss}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perilaku frekuensi rendah lup terbuka $L(j\omega)$ ditentukan sepenuhnya oleh jumlah pole integrator $1/s^N$ di titik asal sehingga kemiringan awal Bode langsung mengungkap tipe sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tipe 0: $K_p = 10^{M(0)/20}$, $e_{ss,\text{step}} = 1/(1+K_p)$. Tipe 1: $K_v = \omega$ saat asimtot awal $= 0$ dB, $e_{ss,\text{ramp}} = 1/K_v$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: asimtot awal turun $-20$ dB/dekade dan memotong 0 dB pada $\omega = 8$ rad/s; maka sistem bertipe 1 dengan $K_v = 8\,\text{s}^{-1}$ dan galat tunak ramp sebesar $1/8 = 0,125$. Latihan: jika asimtot awal datar di $+26$ dB, berapa tipe sistem dan perkiraan $K_p$? Jawaban: Tipe 0 dengan $K_p = 10^{26/20} \approx 20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan terhadap gangguan beban eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat integrator Bab 2.B. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca frekuensi perpotongan kurva **aktual** bukan perpanjangan **asimtot awal** saat menentukan $K_v$.</p>
</details>
<details><summary><h3>B. Ekstraksi model fungsi alih dari data Bode eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ekstraksi model fungsi alih dari data Bode eksperimen pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun taksiran fungsi alih $G(s)$ dari kurva magnitudo dan fasa hasil uji frequency sweep di laboratorium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan penguatan DC atau tipe sistem dari ujung kiri</li>
    <li>Pencatatan setiap frekuensi sudut perubahan kemiringan $\pm 20$ atau $\pm 40$ dB/dekade</li>
    <li>Pengecekan kecocokan kurva fasa untuk mendeteksi waktu tunda atau RHP zero</li>
    <li>Validasi model dengan mensimulasikan ulang respons undak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identifikasi frekuensi dilakukan dengan memecah kurva Bode eksperimen menjadi potongan garis lurus ber-kemiringan kelipatan $20$ dB/dekade lalu memverifikasi selisih fasanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kemiringan awal. 2. Cari setiap patah kemiringan $\Delta m = \pm 20k$ dB/dekade. 3. Periksa tinggi puncak resonansi untuk $\zeta$. 4. Hitung selisih fasa untuk tunda $T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva mulai datar di $+14$ dB ($K = 5$), patah turun $-20$ dB/dekade di $\omega = 2$ rad/s, lalu turun lagi ke $-40$ dB/dekade di $\omega = 20$ rad/s tanpa lag fasa ekstra; taksiran modelnya adalah $G(s) = \frac{5}{(1+s/2)(1+s/20)}$. Latihan: apa petunjuk utama jika kemiringan akhir $-20$ dB/dekade tetapi fasa jatuh melewati $-180^\circ$? Jawaban: terdapat waktu tunda murni $e^{-sT}$ atau zero bidang kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi ARX/OE berbasis komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sistem non-minimum phase Bab 4.D. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kurva fasa saat mencocokkan model sehingga waktu tunda murni terlewat.</p>
</details>
<details><summary><h3>C. Hubungan respons frekuensi dan kesalahan tunak terhadap gangguan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan respons frekuensi dan kesalahan tunak terhadap gangguan pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kemampuan penolakan gangguan (disturbance rejection) melalui besarnya fungsi sensitivitas $S(j\omega)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian fungsi sensitivitas $S = 1/(1 + L)$</li>
    <li>Syarat $|L(j\omega)| \gg 1$ ($> +20$ dB) pada frekuensi gangguan agar $|S| \ll 1$</li>
    <li>Batasan integral sensitivitas Bode (waterbed effect)</li>
    <li>Mengapa penguatan tinggi di frekuensi rendah menekan gangguan lambat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gangguan yang masuk ke keluaran plant dilemahkan oleh faktor $|S(j\omega)| = 1/|1 + L(j\omega)|$; makin tinggi $|L|$ di frekuensi gangguan, makin bersih keluaran sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $|L(j\omega)| \ge 10$ ($+20$ dB), $|S(j\omega)| \le 1/9 \approx 0,11$ (redaman gangguan sekitar 19 dB).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gangguan beban 50 Hz tidak bisa ditolak jika $|L(j2\pi 50)| = 0,1$ ($-20$ dB), namun gangguan lambat $0,1$ rad/s dengan $|L| = 100$ ($+40$ dB) ditekan hingga tersisa $\sim 1\%$. Latihan: apa efek jika kita menaikkan $|L|$ terlalu tinggi dekat frekuensi crossover? Jawaban: timbul efek *waterbed*, yakni sensitivitas melonjak di atas 0 dB di pita frekuensi berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis loop-shaping $H_\infty$.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan konsep $L(s)$ Bab 1.F. Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai penolakan gangguan hanya dari besarnya penguatan DC tanpa memeriksa frekuensi gangguan aktual.</p>
</details>
<details><summary><h3>D. Peredaman derau pengukuran sensor melalui roll-off frekuensi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas peredaman derau pengukuran sensor melalui roll-off frekuensi tinggi pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan $|L(j\omega)|$ turun tajam di atas bandwidth sehingga noise sensor tidak diteruskan ke aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian fungsi sensitivitas komplementer $T = L/(1 + L)$</li>
    <li>Peran $|T(j\omega)| \approx |L(j\omega)|$ pada frekuensi tinggi ($|L| \ll 1$)</li>
    <li>Keunggulan kemiringan $-40$ dB/dekade di frekuensi tinggi untuk meredam noise</li>
    <li>Penambahan filter low-pass ringan pada pengukuran atau suku derivatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derau pengukuran sensor masuk ke lup kendali melalui fungsi alih $-T(j\omega)$; karena itu menjaga $|L(j\omega)|$ turun tajam di atas bandwidth mencegah aktuator bergetar kasar akibat noise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $|L| \ll 1$: $|T(j\omega)| \approx |L(j\omega)|$. Redaman 1 dekade di atas $\omega_c$ adalah $-20(n_p - n_z)$ dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila frekuensi crossover $10$ rad/s dan derau sensor berada di $1000$ rad/s (2 dekade di atas), kemiringan $-40$ dB/dekade melemahkan derau hingga $-80$ dB (faktor $1/10000$). Latihan: mengapa menaikkan penguatan derivatif murni memperburuk keausan aktuator? Jawaban: karena kemiringan $+20$ dB/dekade memperkuat derau frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter Kalman statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan Bab 5.C dan pengantar Buku 74 (PID filter derivatif). Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kompensator yang memiliki kemiringan datar 0 dB pada frekuensi sangat tinggi.</p>
</details>
<details><summary><h3>E. Contoh lengkap pembacaan dan pengecekan diagram Bode multi-faktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas contoh lengkap pembacaan dan pengecekan diagram Bode multi-faktor pada cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih analisis menyeluruh satu plant motor + sensor + tunda waktu dalam satu lembar kerja terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi bentuk Bode untuk fungsi alih gabungan</li>
    <li>Pembuatan tabel titik uji magnitudo dan fasa pada 5 frekuensi kunci</li>
    <li>Verifikasi selisih antara kurva asimtotik dan eksak</li>
    <li>Identifikasi potensi risiko kestabilan sebelum melangkah ke Nyquist</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembacaan terpadu memastikan seluruh keterampilan Bab 1 sampai Bab 4 bekerja serempak sebelum memasuki metode polar dan Nyquist.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah $L(s)$ ke bentuk Bode. 2. Susun tabel $\omega$, $M_{\text{dB}}$, dan $\phi^\circ$. 3. Tandai frekuensi saat $M = 0$ dB dan saat $\phi = -180^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $L(s) = \frac{10}{s(1+s/5)(1+s/20)}$ pada $\omega = 5$ rad/s: $|L| = 10 / (5 \sqrt{2} \sqrt{1,0625}) \approx 1,372$ ($+2,75$ dB) dan $\phi = -90^\circ - 45^\circ - 14,04^\circ = -149,04^\circ$. Latihan: pada $\omega = 10$ rad/s untuk fungsi alih yang sama, berapa nilai fasanya? Jawaban: $-90^\circ - \arctan(2) - \arctan(0,5) = -90^\circ - 63,43^\circ - 26,57^\circ = -180,0^\circ$ tepat!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan grafik di Python/MATLAB secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok Bode dasar sebelum masuk ke plot polar (Bab 6). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan sketsa asimtot kasar untuk menilai jarak fasa terhadap $-180^\circ$.</p>
</details>
</details>
<details><summary><h2>Bab 6: Diagram Polar dan Pemetaan Kontur Nyquist</h2></summary>
<details><summary><h3>A. Pengertian plot polar $L(j\omega)$ pada bidang kompleks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengertian plot polar $L(j\omega)$ pada bidang kompleks pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah pasangan magnitudo dan fasa dari Bode menjadi satu titik vektor di bidang kompleks $\text{Re}-\text{Im}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat polar $(|L(j\omega)|, \angle L(j\omega))$ vs kartesius $(\text{Re}, \text{Im})$</li>
    <li>Arah pergerakan kurva saat $\omega$ naik dari $0$ ke $+\infty$</li>
    <li>Perubahan sudut searah jarum jam untuk tiap pole tambahan</li>
    <li>Menandai titik perpotongan sumbu riil negatif dan sumbu imajiner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram polar (plot Nyquist untuk $\omega \ge 0$) menampilkan seluruh respons frekuensi dalam satu kurva parametrik pada bidang kompleks sehingga jaraknya ke titik kritis $-1 + j0$ langsung terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Re} = |L|\cos\phi$, $\text{Im} = |L|\sin\phi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem $G(s) = 1/(1 + s)$ memiliki titik $\omega = 0$ di $(1, 0)$, titik $\omega = 1$ di $(0,5, -0,5)$ ($|G| = 0,707, \phi = -45^\circ$), dan $\omega \to \infty$ menuju titik asal $(0, 0)$ dari arah $-90^\circ$. Latihan: di kuadran mana kurva polar $1/(1+s)$ berada untuk seluruh $\omega > 0$? Jawaban: kuadran IV (riil positif, imajiner negatif).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram Nichols.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bode (Bab 2-5) ke kriteria kestabilan Nyquist (Bab 7-8). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan panah arah kenaikan frekuensi $\omega$ pada kurva polar.</p>
</details>
<details><summary><h3>B. Konversi titik kunci Bode ke koordinat polar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas konversi titik kunci Bode ke koordinat polar pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memindahkan titik potong 0 dB, $-180^\circ$, dan frekuensi sudut dari tabel Bode ke bidang kompleks dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik perpotongan sumbu riil negatif terjadi tepat di frekuensi $\omega_{pc}$ ($\phi = -180^\circ$)</li>
    <li>Lingkaran satuan $|L| = 1$ sejajar dengan garis 0 dB pada Bode</li>
    <li>Titik $\omega = 0^+$ untuk sistem Tipe 0, Tipe 1, dan Tipe 2</li>
    <li>Pencerminan simetris konjugat untuk $\omega < 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu riil negatif pada plot Nyquist bersesuaian langsung dengan garis fasa $-180^\circ$ pada Bode, sedangkan lingkaran jari-jari 1 bersesuaian dengan garis 0 dB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $\phi(\omega_{pc}) = -180^\circ$, posisi titik potong sumbu riil negatif adalah $x = -|L(j\omega_{pc})|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi alih $L(s) = \frac{10}{s(1+s/5)(1+s/20)}$ (Bab 5.E), saat $\omega = 10$ rad/s fasa tepat $-180^\circ$ dan magnitudo $|L(j10)| = 10/(10 \sqrt{5} \sqrt{1,25}) = 1/2,5 = 0,4$, sehingga kurva memotong sumbu riil negatif di $(-0,4, 0)$. Latihan: apakah titik $-0,4$ berada di sebelah kanan atau kiri titik kritis $-1$? Jawaban: di sebelah kanan (sistem masih stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus banyak perpotongan sumbu riil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke GM dan PM pada Bab 9. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan jarak lingkaran satuan sebagai lingkaran jari-jari 0 dB (jari-jarinya 1, bukan 0).</p>
</details>
<details><summary><h3>C. Kontur Nyquist penuh di bidang-$s$ dan lekukan pole di titik asal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kontur Nyquist penuh di bidang-$s$ dan lekukan pole di titik asal pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jalur tertutup kontur Nyquist yang mengelilingi seluruh bidang kanan (RHP) dengan menghindari pole tepat di sumbu imajiner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: sumbu imajiner positif $\omega: 0^+ \to +\infty$</li>
    <li>Bagian 2: busur setengah lingkaran besar $R \to \infty$ di RHP</li>
    <li>Bagian 3: sumbu imajiner negatif (cermin konjugat)</li>
    <li>Bagian 4: lekukan kecil setengah lingkaran $\epsilon \to 0$ ke kanan untuk menghindari pole $1/s^n$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar pemetaan $L(s)$ tidak bernilai tak terhingga pada pole di titik asal ($s = 0$), kontur Nyquist membuat lekukan setengah lingkaran kecil berjari-jari $\epsilon \to 0$ ke sebelah kanan sumbu imajiner.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lekukan kecil $s = \epsilon e^{j\theta}$ ($\theta: -90^\circ \to +90^\circ$), faktor $1/s^n$ memetakan ke busur besar berjari-jari tak hingga dengan sudut bergerak **searah jarum jam** sebesar $-n \times 180^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu integrator $1/s$ menghasilkan busur besar setengah lingkaran ($180^\circ$) searah jarum jam yang menyambungkan ujung $\omega = 0^-$ ($+j\infty$) ke ujung $\omega = 0^+$ ($-j\infty$). Latihan: berapa besar sapuan sudut busur besar untuk sistem Tipe 2 ($1/s^2$)? Jawaban: $360^\circ$ penuh searah jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pole imajiner murni non-nol $\pm j\omega_0$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak menggunakan kriteria Nyquist pada sistem Tipe 1 dan Tipe 2 (Bab 7-8). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan busur tak hingga akibat integrator $1/s$ sehingga salah menghitung jumlah kelilingan titik $-1$.</p>
</details>
<details><summary><h3>D. Bentuk polar sistem dengan tunda waktu murni $e^{-sT}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk polar sistem dengan tunda waktu murni $e^{-sT}$ pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola spiral menuju titik asal yang dihasilkan oleh sistem berwaktu tunda pada diagram polar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Magnitudo meluruh sesuai bagian rasional plant</li>
    <li>Sudut fasa berputar terus searah jarum jam tanpa batas ($-\omega T$)</li>
    <li>Terbentuknya banyak titik perpotongan pada sumbu riil negatif</li>
    <li>Penentuan batas penguatan maksimum dari perpotongan pertama paling kiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari sistem rasional yang hanya berputar terbatas, waktu tunda membuat kurva Nyquist berpilin (spiral) mengelilingi titik asal berulang kali saat frekuensi meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perpotongan sumbu riil terjadi tiap kali $\angle G(j\omega) - \omega T = -(2k + 1)\pi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L(s) = e^{-s}/s$ memotong sumbu riil negatif pertama kali saat $-\pi/2 - \omega = -\pi \Rightarrow \omega = \pi/2 \approx 1,57$ rad/s di titik $-1/1,57 \approx -0,637$. Latihan: mengapa kurva $e^{-s}/s$ memotong sumbu riil negatif berkali-kali? Jawaban: karena tunda waktu terus menambah sudut negatif tanpa batas seiring naiknya $\omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilitas sistem tunda netral.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.A. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik perpotongan kedua/ketiga yang lebih dekat ke nol menentukan kestabilan jika perpotongan pertama sudah melewati $-1$.</p>
</details>
<details><summary><h3>E. Sifat simetri konjugat dan sketsa cepat tanpa kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sifat simetri konjugat dan sketsa cepat tanpa kalkulator pada cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran sketsa plot Nyquist memakai sifat simetri terhadap sumbu riil dan perilaku ekstrem $\omega = 0, \infty$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian $\omega < 0$ selalu merupakan cerminan vertikal bagian $\omega > 0$</li>
    <li>Sistem minimum phase tanpa pole asal mulai di sumbu riil positif</li>
    <li>Sistem dengan $n_p - n_z \ge 1$ selalu berakhir di $(0, 0)$</li>
    <li>Pemanfaatan 3-4 titik uji untuk memastikan lengkungan tidak salah kuadran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena fungsi alih fisik memiliki koefisien riil, selalu berlaku $L(-j\omega) = L^*(j\omega)$ sehingga cukup menghitung $\omega \ge 0$ lalu mencerminkannya terhadap sumbu riil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: hitung $L(0)$, $L(\infty)$, dan perpotongan sumbu riil negatif (bila ada).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kurva $\omega > 0$ berakhir di $(0, 0)$ dari arah $-270^\circ$ (kuadran II, dari atas), maka cerminannya ($\omega < 0$) mulai dari $(0, 0)$ di kuadran III (dari bawah). Latihan: jika suatu kurva Nyquist tidak simetris terhadap sumbu riil, apa yang pasti terjadi? Jawaban: salah hitung atau koefisien fungsi alih tidak riil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plot Nyquist untuk sistem waktu diskrit $z$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup konstruksi polar sebelum kriteria Cauchy-Nyquist (Bab 7). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda cermin konjugat sehingga loop tertutup terlihat tidak menyambung.</p>
</details>
</details>
<details><summary><h2>Bab 7: Prinsip Argumen Cauchy dan Kriteria Kestabilan Nyquist</h2></summary>
<details><summary><h3>A. Prinsip argumen Cauchy dan persamaan $N = Z - P$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip argumen Cauchy dan persamaan $N = Z - P$ pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami rumus inti kriteria Nyquist dan makna setiap variabel ($N, Z, P$) tanpa menghafal buta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$P$: jumlah pole **lup terbuka** $L(s)$ di bidang kanan (RHP)</li>
    <li>$Z$: jumlah pole **lup tertutup** (akar $1 + L(s) = 0$) di RHP</li>
    <li>$N$: jumlah kelilingan **searah jarum jam** kurva $L(s)$ mengelilingi titik $-1 + j0$</li>
    <li>Syarat stabil lup tertutup: wajib $Z = 0$, artinya $N = -P$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip argumen Cauchy menghubungkan jumlah kelilingan kurva terpetakan di sekitar titik $-1 + j0$ dengan selisih antara jumlah akar tak stabil lup tertutup ($Z$) dan jumlah pole tak stabil lup terbuka ($P$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Z = N + P$ (dengan $N$ positif bila mengelilingi $-1$ **searah jarum jam**, negatif bila **berlawanan jarum jam**).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika plant lup terbuka stabil ($P = 0$) dan kurva Nyquist tidak mengelilingi $-1$ ($N = 0$), maka $Z = 0 + 0 = 0$ (stabil). Jika kurva mengelilingi $-1$ sebanyak 2 kali searah jarum jam ($N = 2$), maka $Z = 2$ (tidak stabil dengan 2 pole RHP). Latihan: bila plant lup terbuka punya $P = 1$ pole tak stabil, berapa kelilingan yang wajib terjadi agar lup tertutup stabil? Jawaban: $N = -1$ (1 kali **berlawanan arah jarum jam** mengelilingi $-1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal integral kontur analisis kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jantung seluruh Bab 8 dan Bab 9. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda konvensi $N$ (tertukar antara searah dan berlawanan jarum jam).</p>
</details>
<details><summary><h3>B. Menghitung jumlah kelilingan $N$ dengan metode sinar (ray crossing)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung jumlah kelilingan $N$ dengan metode sinar (ray crossing) pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai $N$ secara objektif bahkan pada kurva Nyquist berpilin rumit menggunakan penarikan sinar lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tarik satu sinar lurus dari titik $-1 + j0$ ke luar menuju tak hingga</li>
    <li>Hitung panah kurva yang memotong sinar dari kiri ke kanan ($+1$, CW) dan kanan ke kiri ($-1$, CCW)</li>
    <li>Jumlah aljabar seluruh perpotongan menghasilkan nilai eksak $N$</li>
    <li>Menggunakan sinar yang tidak tepat melewati titik perpotongan ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode ray crossing menghilangkan kebingungan visual pada plot Nyquist yang melingkar beberapa lapis di sekitar titik kritis $-1 + j0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$N = N_{\text{CW}} - N_{\text{CCW}}$ (jumlah perpotongan bersih searah jarum jam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinar ke arah kanan memotong 1 busur berlawanan jarum jam dan 0 busur searah jarum jam; maka $N = 0 - 1 = -1$. Latihan: apa yang terjadi jika kurva Nyquist melewati **tepat** di titik $-1 + j0$? Jawaban: sistem berada pada batas kestabilan marginal (memiliki pole tepat di sumbu imajiner).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas winding number komputasional untuk poligon.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada analisis plant tak stabil Bab 8.B. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan busur tak hingga saat menarik sinar sehingga perpotongan terlewat.</p>
</details>
<details><summary><h3>C. Kasus khusus plant lup terbuka stabil ($P = 0$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus khusus plant lup terbuka stabil ($P = 0$) pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan kriteria Nyquist menjadi aturan praktis untuk sebagian besar plant industri yang stabil alami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $P = 0$, syarat stabil cukup $N = 0$</li>
    <li>Kurva polar tidak boleh mengelilingi titik $-1 + j0$</li>
    <li>Aturan cepat sistem minimum-phase: titik potong sumbu riil negatif harus di sebelah kanan $-1$</li>
    <li>Mengapa aturan sederhana ini gagal jika ada lebih dari satu perpotongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada plant stabil lup terbuka tanpa resonansi ganda, sistem lup tertutup stabil selama penguatan pada fasa $-180^\circ$ kurang dari 1 ($|L(j\omega_{pc})| < 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat praktis $P = 0$: $|L(j\omega_{pc})| < 1$ (titik potong di antara $-1$ dan $0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kurva polar memotong sumbu riil negatif di $-0,25$, sistem stabil dan penguatan $K$ masih boleh dinaikkan hingga hampir $4$ kali lipat ($1/0,25 = 4$). Latihan: apakah aturan 'kiri dari $-1$ berarti tidak stabil' berlaku untuk plant yang sejak awal punya $P = 1$? Jawaban: tidak, justru plant $P = 1$ harus melingkari $-1$ satu kali berlawanan jarum jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kondisional stabil (dibahas di Bab 8.C).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pembacaan GM dan PM pada diagram Bode (Bab 9). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan Bode sederhana pada plant lup terbuka yang tidak stabil ($P > 0$).</p>
</details>
<details><summary><h3>D. Pengaruh penskalaan penguatan $K$ terhadap plot Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengaruh penskalaan penguatan $K$ terhadap plot Nyquist pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rentang penguatan $K$ agar sistem stabil langsung dari satu sketsa Nyquist untuk $K = 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengalikan $L(s)$ dengan $K > 0$ memperbesar kurva secara radial tanpa mengubah sudut</li>
    <li>Pemetaan titik kritis $-1$ menjadi titik $-1/K$ pada plot $K = 1$</li>
    <li>Penentuan rentang stabil $K_{\text{min}} < K < K_{\text{maks}}$</li>
    <li>Kecepatan analisis dibanding menggambar ulang plot untuk tiap nilai $K$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah penguatan proporsional $K$ cukup dianalisis dengan menggeser titik kritis dari $-1$ menjadi $-1/K$ pada plot Nyquist asli untuk $K = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem $1 + K L(s) = 0$ setara dengan memeriksa kelilingan $L(s)$ terhadap titik $-1/K + j0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila plot $L(s)$ ($K = 1, P = 0$) memotong sumbu riil negatif hanya di $-0,2$, maka titik $-1/K$ tetap di sebelah kiri $-0,2$ selama $-1/K < -0,2 \Rightarrow 0 < K < 5$. Latihan: apa yang terjadi bila $K = 5$? Jawaban: $-1/K = -0,2$, tepat menyentuh kurva sehingga sistem berosilasi marginal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penskalaan penguatan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada kasus stabil kondisional Bab 8.C. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik perpotongan $-0,2$ berarti $K_{\text{maks}} = 0,2$ alih-alih $1/0,2 = 5$.</p>
</details>
<details><summary><h3>E. Kriteria Nyquist untuk stabilitas relatif dan lingkaran-M</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kriteria Nyquist untuk stabilitas relatif dan lingkaran-M pada cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan jarak terdekat kurva Nyquist ke titik $-1$ sebagai ukuran kekuatan stabilitas (modulus margin).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak minimum $s_m = \min_\omega |1 + L(j\omega)|$</li>
    <li>Hubungan $s_m$ langsung dengan puncak sensitivitas $M_s = 1 / s_m$</li>
    <li>Mengapa GM dan PM terpisah bisa menipu jika jarak terdekat bukan di $-180^\circ$ atau $0$ dB</li>
    <li>Batas aman industri: $s_m \ge 0,5$ ($M_s \le 2$ atau $+6$ dB)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas vektor (modulus margin $s_m$) adalah jari-jari lingkaran terbesar berpusat di $-1 + j0$ yang tidak disentuh kurva Nyquist; ukuran ini sekaligus mengendalikan GM dan PM secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$s_m = \min_\omega |1 + L(j\omega)| = 1 / M_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Nyquist yang jarak terdekatnya ke titik $-1$ adalah $0,5$ menjamin puncak sensitivitas $M_s \le 2,0$ ($+6$ dB), margin penguatan $\text{GM} \ge 2$ ($+6$ dB), dan margin fasa $\text{PM} \ge 29^\circ$. Latihan: mana yang lebih aman, sistem dengan $M_s = 1,4$ atau $M_s = 5,0$? Jawaban: $M_s = 1,4$ (jauh dari titik kritis $-1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi penuh chart Nichols.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metrik ketahanan tambahan di Bab 11. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap GM dan PM besar selalu menjamin jarak aman terhadap titik $-1$ pada semua plant.</p>
</details>
</details>
<details><summary><h2>Bab 8: Penerapan Kriteria Nyquist pada Sistem Kompleks</h2></summary>
<details><summary><h3>A. Analisis Nyquist untuk sistem lup terbuka stabil dengan 3 pole riil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas analisis Nyquist untuk sistem lup terbuka stabil dengan 3 pole riil pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengerjakan perhitungan eksak titik potong sumbu riil dan batas penguatan stabil sistem orde-3 klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model uji $L(s) = K / ((s+1)(s+2)(s+5))$</li>
    <li>Penentuan frekuensi $\omega_{pc}$ dari bagian imajiner sama dengan nol</li>
    <li>Evaluasi bagian riil negatif pada $\omega_{pc}$</li>
    <li>Penetapan batas penguatan $K_{\text{maks}}$ dan konfirmasi dengan Routh-Hurwitz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem orde-3 riil adalah contoh jembatan paling jernih untuk memvalidasi bahwa kriteria Nyquist menghasilkan batas $K_{\text{maks}}$ yang persis sama dengan metode Routh-Hurwitz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penyebut: $(s+1)(s+2)(s+5) = s^3 + 8s^2 + 17s + 10$. Pada $s = j\omega$: bagian imajiner $\omega(17 - \omega^2) = 0 \Rightarrow \omega_{pc} = \sqrt{17}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega_{pc} = \sqrt{17} \approx 4,123$ rad/s, bagian riil penyebut adalah $10 - 8(17) = -126$, sehingga titik potong sumbu riil $L(j\omega_{pc}) = -K/126$. Sistem stabil untuk $0 < K < 126$. Latihan: jika $K = 42$, berapa margin penguatan sistem dalam kali dan dB? Jawaban: $126/42 = 3$ kali ($+9,54$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akar kompleks lup tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi hasil Bab 7.D. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensubstitusikan $j^2 = -1$ dan $j^3 = -j$ saat memisahkan bagian riil dan imajiner.</p>
</details>
<details><summary><h3>B. Menstabilkan plant lup terbuka tak stabil ($P = 1$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menstabilkan plant lup terbuka tak stabil ($P = 1$) pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang penguatan proporsional minimum agar kurva Nyquist melingkari titik $-1$ tepat satu kali berlawanan jarum jam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh plant tak stabil alami: $L(s) = K / (s - 1)$ atau $K / ((s-1)(s+2))$</li>
    <li>Sketsa arah lintasan dari $\omega = 0$ (sumbu riil negatif) menuju $(0, 0)$</li>
    <li>Menentukan batas bawah penguatan $K > K_{\text{min}}$ agar $-1$ masuk di dalam kelilingan CCW</li>
    <li>Bukti aljabar sederhana dari polinomial karakteristik $1 + L(s) = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada plant tak stabil lup terbuka ($P > 0$), penguatan terlalu **kecil** justru membuat sistem tetap tidak stabil karena titik $-1$ berada di luar kelilingan kurva Nyquist.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $L(s) = K/(s - 1)$ ($P = 1$): $L(0) = -K$. Agar $-1$ terlingkari 1 kali CCW ($N = -1$), wajib $-K < -1 \Rightarrow K > 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $L(s) = K/(s-1)$, jika $K = 0,5$, kurva mulai di $-0,5$ (di kanan $-1$), sehingga $N = 0$ dan $Z = 0 + 1 = 1$ (tak stabil). Jika $K = 2$, kurva mulai di $-2$ (di kiri $-1$) lalu bergerak CCW menuju $0$, sehingga $N = -1$ dan $Z = -1 + 1 = 0$ (stabil!). Latihan: cek polinomial karakteristik $s - 1 + K = 0$ untuk $K = 2$. Jawaban: pole pindah ke $s = -1$ (stabil di LHP).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali roket fleksibel orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan pentingnya rumus penuh $Z = N + P$ Bab 7.A. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan penguatan $K$ pada plant tak stabil dengan anggapan 'penguatan lebih kecil selalu lebih stabil'.</p>
</details>
<details><summary><h3>C. Sistem stabil secara kondisional (conditionally stable)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sistem stabil secara kondisional (conditionally stable) pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali sistem yang hanya stabil di rentang penguatan menengah $K_1 < K < K_2$ dan tidak stabil baik di bawah $K_1$ maupun di atas $K_2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva Nyquist yang memotong sumbu riil negatif di dua titik berbeda</li>
    <li>Dampak penurunan penguatan akibat saturasi aktuator terhadap kestabilan</li>
    <li>Pengecekan kelilingan $N$ pada masing-masing segmen sumbu riil</li>
    <li>Pentingnya memahami perilaku plant saat daya dibatasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem stabil kondisional memiliki dua perpotongan pada sumbu riil negatif sehingga menaikkan maupun menurunkan penguatan keluar dari pita $[K_1, K_2]$ sama-sama memicu ketidakstabilan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua perpotongan di $-a$ dan $-b$ ($a < b$), segmen tengah $-b < -1/K < -a$ menghasilkan $N = 0$ jika lintasan kiri dan kanan saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kurva memotong di $-0,2$ dan $-0,5$ dengan segmen tengah stabil, maka rentang stabilnya adalah $2 < K < 5$. Ketika aktuator jenuh (gain efektif turun di bawah 2), sistem mendadak berosilasi tak stabil! Latihan: mengapa diagram Bode GM saja rawan membingungkan pada sistem ini? Jawaban: karena hanya mencantumkan satu batas atas kenaikan penguatan tanpa menyoroti batas bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode describing function untuk saturasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan Nyquist atas aturan Bode sederhana. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem stabil kondisional tetap aman saat penguatan berkurang karena aktuator melemah.</p>
</details>
<details><summary><h3>D. Plant dengan pole di sumbu imajiner (integrator ganda $1/s^2$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas plant dengan pole di sumbu imajiner (integrator ganda $1/s^2$) pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa sistem tanpa redaman murni $K/s^2$ tidak stabil untuk seluruh penguatan proporsional positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva polar $1/s^2$ menempel tepat di sepanjang sumbu riil negatif</li>
    <li>Ketidakstabilan marginal dengan pole tepat di $\pm j\sqrt{K}$</li>
    <li>Kebutuhan menambahkan zero LHP (kendali PD/lead) agar kurva terangkat ke bawah sumbu riil</li>
    <li>Contoh fisik pada satelit, pendulum terbalik, dan suspensi udara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrator ganda memiliki fasa konstan $-180^\circ$ di seluruh frekuensi sehingga tanpa kompensasi fasa positif, kurva polar tepat menghantam atau melintasi titik $-1 + j0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penambahan lead/PD $(1 + T_d s)$ memutar fasa dari $-180^\circ$ naik menuju $-90^\circ$ di frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $L(s) = K(1 + 0,5s)/s^2$, fasa pada $\omega = 2$ rad/s naik dari $-180^\circ$ menjadi $-180^\circ + \arctan(1) = -135^\circ$ sehingga memberi margin fasa sebesar $45^\circ$. Latihan: berapa margin fasa $L(s) = 4/s^2$ tanpa kontroler derivatif? Jawaban: $0^\circ$ (osilasi kontinu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali LQR pendulum terbalik.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari kompensator lead Bab 14. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menstabilkan motor posisi bebas gesekan ($1/s^2$) hanya memakai kontroler proporsional murni.</p>
</details>
<details><summary><h3>E. Ringkasan perbandingan Root Locus, Bode, dan Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan perbandingan Root Locus, Bode, dan Nyquist pada cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan memilih masing-masing metode analisis sesuai jenis plant dan informasi yang tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Root Locus: kuat melihat pergerakan pole terhadap $K$, lemah untuk tunda waktu murni</li>
    <li>Bode: unggul untuk desain cepat, data eksperimen, dan pembacaan GM/PM</li>
    <li>Nyquist: paling umum dan eksak untuk plant tak stabil, tunda waktu, dan stabil kondisional</li>
    <li>Sinergi memakai ketiganya bersama-sama dalam proses desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga metode klasik menganalisis persamaan karakteristik $1 + L(s) = 0$ yang sama melalui representasi grafis berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Punya tunda waktu / data sweep -> Bode & Nyquist. 2. Plant tak stabil lup terbuka -> wajib cek Nyquist. 3. Penempatan pole langsung -> Root Locus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada plant pemanas dengan tunda waktu 10 detik hasil uji step/sweep, diagram Bode dan Nyquist langsung memberi hasil eksak tanpa aproksimasi Padé. Latihan: metode mana yang paling cocok jika kita ingin melihat apakah penguatan rendah membuat plant $P = 1$ tetap tak stabil? Jawaban: kriteria Nyquist.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis state-space Kalman.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok Nyquist sebelum membahas margin kestabilan kuantitatif (Bab 9). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode tunggal untuk seluruh jenis sistem.</p>
</details>
</details>
<details><summary><h2>Bab 9: Margin Penguatan (GM) dan Margin Fasa (PM)</h2></summary>
<details><summary><h3>A. Definisi dan perhitungan Gain Margin (GM)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas definisi dan perhitungan Gain Margin (GM) pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seberapa besar penguatan lup masih boleh dinaikkan sebelum sistem tepat menyentuh ambang ketidakstabilan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi crossover fasa $\omega_{pc}$ saat $\angle L(j\omega_{pc}) = -180^\circ$</li>
    <li>Rumus GM rasio: $\text{GM} = 1 / |L(j\omega_{pc})|$</li>
    <li>Rumus GM desibel: $\text{GM}_{\text{dB}} = -20\log_{10}|L(j\omega_{pc})|$</li>
    <li>Arti GM positif (aman), 0 dB (marginal), dan negatif dB (tak stabil untuk $P = 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gain Margin menyatakan cadangan kenaikan penguatan lup sebelum magnitudo tepat mencapai 1 (0 dB) pada frekuensi saat fasa sudah $-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{GM}_{\text{dB}} = 0 - M_{\text{dB}}(\omega_{pc}) = -|L(j\omega_{pc})|_{\text{dB}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pada $\omega_{pc} = 10$ rad/s (fasa $-180^\circ$) nilai magnitudo $|L(j10)| = -12$ dB ($\approx 0,251$), maka $\text{GM} = +12$ dB (penguatan boleh naik hingga ~4 kali lipat). Latihan: berapa GM dalam dB untuk sistem orde-1 $L(s) = 10/(s+2)$? Jawaban: tak terhingga ($\infty$ dB), karena fasanya tidak pernah mencapai $-180^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus banyak $\omega_{pc}$ (ambil yang terdekat/terkecil untuk $P = 0$).</p>
  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan PM pada Bab 9.B. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis GM bertanda negatif saat kurva magnitudo berada di bawah 0 dB (tanda seharusnya positif).</p>
</details>
<details><summary><h3>B. Definisi dan perhitungan Phase Margin (PM)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas definisi dan perhitungan Phase Margin (PM) pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cadangan tambahan keterlambatan fasa sebelum sistem menyentuh ambang osilasi tak teredam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frekuensi crossover penguatan $\omega_{gc}$ saat $|L(j\omega_{gc})| = 1$ ($0$ dB)</li>
    <li>Rumus $\text{PM} = 180^\circ + \angle L(j\omega_{gc})$</li>
    <li>Arti PM positif (stabil), $0^\circ$ (marginal), dan negatif (tak stabil untuk $P = 0$)</li>
    <li>Nilai target standar industri: $\text{PM} \approx 45^\circ$ hingga $60^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Phase Margin menyatakan berapa derajat lagi kurva fasa boleh turun (misal akibat waktu tunda ekstra atau perubahan beban) sebelum menyentuh $-180^\circ$ tepat pada frekuensi $\omega_{gc}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{PM} = 180^\circ + \phi(\omega_{gc})$ (dengan $\phi$ bernilai negatif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pada $\omega_{gc} = 5$ rad/s ($0$ dB) fasa lup terbuka adalah $-125^\circ$, maka $\text{PM} = 180^\circ + (-125^\circ) = 55^\circ$ (respons mantap dengan overshoot kecil). Latihan: jika fasa di $\omega_{gc}$ adalah $-195^\circ$, berapa PM dan bagaimana status stabilitasnya ($P = 0$)? Jawaban: $\text{PM} = -15^\circ$ (tidak stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus lebih dari satu crossover 0 dB.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk penentuan batas tunda waktu (Bab 9.D). Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara $\omega_{gc}$ dan $\omega_{pc}$ saat membaca kedua margin dari grafik Bode.</p>
</details>
<details><summary><h3>C. Hubungan langsung antara Phase Margin dan overshoot (%OS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan langsung antara Phase Margin dan overshoot (%OS) pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan seberapa besar lonjakan (overshoot) respons undak domain waktu langsung dari nilai PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pendekatan $\zeta \approx \text{PM (derajat)} / 100$ (untuk PM $\le 60^\circ$)</li>
    <li>Hubungan eksak sistem orde-2 standar $\text{PM} = \arctan\big(2\zeta / \sqrt{-2\zeta^2 + \sqrt{1 + 4\zeta^4}}\big)$</li>
    <li>Estimasi cepat: PM $45^\circ \rightarrow \zeta \approx 0,45 \rightarrow \%\text{OS} \approx 20\%$</li>
    <li>Estimasi cepat: PM $60^\circ \rightarrow \zeta \approx 0,60 \rightarrow \%\text{OS} \approx 9\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem yang didominasi dua pole kompleks konjugat, margin fasa lup terbuka hampir sebanding lurus dengan rasio redaman lup tertutup sehingga desainer bisa langsung mengendalikan overshoot dari grafik Bode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan praktis: $\zeta \approx \text{PM}^\circ / 100$; $\%\text{OS} \approx 100 e^{-\pi\zeta / \sqrt{1 - \zeta^2}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target overshoot $<10\%$ memerlukan $\zeta \ge 0,60$, sehingga pada perancangan Bode kita menargetkan $\text{PM} \ge 60^\circ$. Latihan: jika sebuah sistem memiliki $\text{PM} = 20^\circ$, kira-kira bagaimana respons undaknya? Jawaban: sangat berosilasi ($\zeta \approx 0,20$, overshoot $> 50\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat bila terdapat banyak zero atau pole lambat tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.C dan target desain kompensator Bab 14. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan $\zeta \approx \text{PM}/100$ untuk PM sangat besar (misal $85^\circ$) yang menghasilkan $\zeta = 0,85$ terlalu kasar.</p>
</details>
<details><summary><h3>D. Menghitung batas maksimum tunda waktu tambahan (Delay Margin)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung batas maksimum tunda waktu tambahan (Delay Margin) pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi Phase Margin (derajat) menjadi batas maksimum tambahan waktu tunda (detik) yang sanggup ditahan sistem sebelum tidak stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi PM dari derajat ke radian</li>
    <li>Rumus Delay Margin: $\tau_m = \text{PM}_{\text{rad}} / \omega_{gc}$</li>
    <li>Mengapa bandwidth tinggi ($\omega_{gc}$ besar) mempersempit toleransi terhadap tunda waktu</li>
    <li>Aplikasi langsung pada batas latensi komunikasi jaringan RS-485/Ethernet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Delay Margin menunjukkan berapa detik tunda waktu ekstra (misal dari antrean jaringan atau penundaan sensor) yang dapat masuk ke lup sebelum sistem mulai berosilasi tanpa henti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\tau_m = \frac{\text{PM}^\circ \cdot (\pi / 180^\circ)}{\omega_{gc}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem memiliki $\omega_{gc} = 10$ rad/s dan $\text{PM} = 50^\circ$ ($0,8727$ rad); batas tambahan tunda waktunya adalah $\tau_m = 0,8727 / 10 \approx 87,3$ ms. Latihan: jika $\omega_{gc}$ digandakan ke 20 rad/s dengan PM tetap $50^\circ$, berapa Delay Margin barunya? Jawaban: turun setengahnya menjadi $43,6$ ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem tunda berubah-ubah terhadap waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan efek ZOH (Bab 4.E) dengan batas PM. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi PM ke radian sebelum membaginya dengan $\omega_{gc}$ (rad/s).</p>
</details>
<details><summary><h3>E. Contoh perhitungan lengkap GM, PM, dan Delay Margin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas contoh perhitungan lengkap GM, PM, dan Delay Margin pada cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengerjakan evaluasi kestabilan relatif secara analitik untuk plant motor dengan pole ganda dan penguatan tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan $\omega_{gc}$ dari persamaan $|L(j\omega)| = 1$</li>
    <li>Penentuan $\omega_{pc}$ dari persamaan $\angle L(j\omega) = -180^\circ$</li>
    <li>Perhitungan GM (rasio dan dB), PM (derajat), dan $\tau_m$ (ms)</li>
    <li>Rekomendasi apakah sistem perlu kompensator atau cukup menurunkan $K$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan analitik menegaskan pemahaman rumus GM, PM, dan Delay Margin sebelum melangkah ke kasus desain kompensator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan $|L(j\omega_{gc})| = 1$. 2. Hitung $\text{PM} = 180^\circ + \angle L(j\omega_{gc})$. 3. Selesaikan $\angle L(j\omega_{pc}) = -180^\circ$. 4. Hitung $\text{GM} = 1/|L(j\omega_{pc})|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $L(s) = \frac{10}{s(1+s/5)(1+s/20)}$ (Bab 5.E dan 6.B), $\omega_{pc} = 10$ rad/s dengan $|L(j10)| = 0,4$, sehingga $\text{GM} = 1/0,4 = 2,5$ kali ($+7,96$ dB). Pada $\omega = 5$ rad/s $|L| = 1,372$ dan di sekitar $\omega_{gc} \approx 6,16$ rad/s fasanya sekitar $-158^\circ$, memberi $\text{PM} \approx 22^\circ$ dan $\tau_m \approx 62$ ms. Latihan: apakah PM $22^\circ$ cukup aman untuk mesin industri? Jawaban: terlalu kecil (perlu diturunkan $K$ atau diberi kompensator lead agar PM $\ge 45^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik Python.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori margin sebelum masuk ke topik lanjutan dan studi kasus. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima nilai GM besar sebagai jaminan aman padahal PM sangat tipis ($< 25^\circ$).</p>
</details>
</details>
<details><summary><h2>Bab 10: Sensitivitas, Ketahanan (Robustness), dan Diagram Nichols</h2></summary>
<details><summary><h3>A. Fungsi sensitivitas $S(s)$ dan sensitivitas komplementer $T(s)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi sensitivitas $S(s)$ dan sensitivitas komplementer $T(s)$ pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami identitas fundamental $S(j\omega) + T(j\omega) = 1$ sebagai dasar trade-off utama desain kendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti $S$: pelemahan gangguan keluaran dan kepekaan terhadap variasi plant</li>
    <li>Arti $T$: pelacakan setpoint dan penguatan noise pengukuran</li>
    <li>Mengapa mustahil membuat $|S|$ dan $|T|$ sama-sama kecil di frekuensi yang sama</li>
    <li>Solusi pemisahan frekuensi: $|S|$ kecil di rendah, $|T|$ kecil di tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan $S(s) + T(s) = 1$ menegaskan hukum kekekalan desain kontrol: di setiap frekuensi $\omega$, penguatan pelacakan/noise dan penolakan gangguan tidak dapat sama-sama dibuat nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$S(s) = \frac{1}{1+L(s)}$, $T(s) = \frac{L(s)}{1+L(s)}$, $S(s) + T(s) = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada frekuensi rendah $|L| = 100$, maka $|S| \approx 0,01$ (gangguan ditekan 99%) dan $|T| \approx 0,99$ (setpoint diikuti akurat). Sebaliknya di frekuensi tinggi $|L| = 0,01$, maka $|T| \approx 0,01$ (noise ditolak 99%) dan $|S| \approx 0,99$. Latihan: mengapa $|S|$ dan $|T|$ dapat melonjak di atas 1 dekat frekuensi crossover? Jawaban: karena pada fasa dekat $-180^\circ$, nilai $1 + L(j\omega)$ menjadi kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori $H_\infty$ mixed-sensitivity penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 1.F dan Bab 5.C. Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan $L$ di pita frekuensi derau sensor dengan harapan memperbaiki akurasi.</p>
</details>
<details><summary><h3>B. Puncak sensitivitas $M_s$ dan batas ketahanan terhadap variasi plant</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas puncak sensitivitas $M_s$ dan batas ketahanan terhadap variasi plant pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan puncak kurva $|S(j\omega)|$ untuk mengukur ketahanan terhadap ketidakpastian parameter fisik plant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $M_s = \max_\omega |S(j\omega)|$</li>
    <li>Batas aman praktis: $M_s$ antara $1,2$ dan $2,0$ ($+1,6$ dB s.d. $+6$ dB)</li>
    <li>Hubungan langsung $M_s$ ke jarak Nyquist $s_m = 1/M_s$</li>
    <li>Jaminan bawah GM dan PM yang otomatis diberikan oleh nilai $M_s$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari GM dan PM yang masing-masing hanya memeriksa satu arah gangguan, $M_s$ adalah ukuran ketahanan tunggal terhadap perubahan penguatan sekaligus pergeseran fasa secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas bawah terjamin: $\text{GM} \ge \frac{M_s}{M_s - 1}$ dan $\text{PM} \ge 2\arcsin\big(\frac{1}{2M_s}\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desain yang menjaga $M_s \le 1,5$ otomatis menjamin $\text{GM} \ge 1,5/0,5 = 3,0$ ($+9,54$ dB) dan $\text{PM} \ge 2\arcsin(1/3) \approx 38,9^\circ$. Latihan: apa makna jika sebuah sistem punya $M_s = 6$? Jawaban: sistem berada sangat dekat dengan ambang ketidakstabilan ($s_m = 0,167$) sehingga sedikit variasi suhu atau beban langsung membuatnya berosilasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas $\mu$-synthesis untuk ketidakpastian terstruktur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi modulus margin Bab 7.E. Rujukan: Åström & Murray (2021), Bab 10 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan GM/PM tanpa memeriksa $M_s$ pada plant yang memiliki resonansi dekat crossover.</p>
</details>
<details><summary><h3>C. Ketahanan terhadap perubahan penguatan (gain uncertainty)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ketahanan terhadap perubahan penguatan (gain uncertainty) pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah perubahan massa beban, gesekan, atau konstanta motor sebesar $\pm 50\%$ masih menjaga sistem stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak pergeseran vertikal kurva Bode sebesar $+3,5$ dB (naik 50%) dan $-6$ dB (turun 50%)</li>
    <li>Syarat $\text{GM} > 6$ dB sebagai margin standar industri</li>
    <li>Evaluasi batas bawah penguatan pada sistem stabil kondisional</li>
    <li>Pengujian beberapa skenario beban ekstrem (kosong vs penuh)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam mesin nyata, penguatan plant jarang konstan; desain yang memiliki GM cukup memastikan pergeseran kurva magnitudo tidak mendorong titik crossover melewati fasa $-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pergeseran dB untuk perubahan penguatan faktor $\alpha$: $\Delta M = 20\log_{10}(\alpha)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat beban robot berubah dari 1 kg menjadi 2 kg (penguatan efektif turun setengah, $\alpha = 0,5$), kurva Bode turun $-6,02$ dB. Jika sistem ber-PM datar di pita lebar, respons tetap stabil tanpa perlu penalaan ulang. Latihan: berapa dB pergeseran magnitudo saat penguatan plant melonjak $2,5$ kali lipat? Jawaban: $+20\log_{10}(2,5) \approx +7,96$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol adaptif gain-scheduling.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9.A pada kondisi lapangan. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel kontroler tepat untuk satu kondisi beban nominal tanpa memeriksa kondisi beban kosong.</p>
</details>
<details><summary><h3>D. Pengantar diagram Nichols (Magnitudo dB vs Fasa derajat)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengantar diagram Nichols (Magnitudo dB vs Fasa derajat) pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca kurva lup terbuka $L(j\omega)$ pada sumbu vertikal dB dan sumbu mendatar fasa agar GM dan PM tampak langsung pada satu bidang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu X = fasa ($-360^\circ$ s.d. $0^\circ$), Sumbu Y = magnitudo (dB)</li>
    <li>Titik kritis berada di $(-180^\circ, 0\text{ dB})$</li>
    <li>GM terbaca sebagai jarak vertikal ke bawah di $-180^\circ$</li>
    <li>PM terbaca sebagai jarak horizontal ke kanan di $0$ dB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Nichols menggabungkan dua panel Bode menjadi satu kurva parametrik tunggal sehingga efek menaikkan penguatan $K$ cukup menggeser seluruh kurva lurus ke atas atau ke bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik kritis: $(-180^\circ, 0\text{ dB})$. Mengalikan $K$ menggeser kurva secara vertikal sebesar $+20\log_{10}(K)$ dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada chart Nichols, sebuah titik di $(-130^\circ, 0\text{ dB})$ langsung menunjukkan $\text{PM} = 180 - 130 = 50^\circ$, sementara titik di $(-180^\circ, -10\text{ dB})$ langsung menunjukkan $\text{GM} = +10$ dB. Latihan: jika kontur tertutup M-circle $+3$ dB tersentuh kurva $L(j\omega)$, apa maknanya? Jawaban: puncak resonansi lup tertutup $M_r$ mencapai $+3$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain QFT (Quantitative Feedback Theory).</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif visual dari Bode dan Nyquist (Bab 6 dan 9). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira pergeseran penguatan $K$ menggeser kurva Nichols secara horizontal.</p>
</details>
<details><summary><h3>E. Ringkasan target spesifikasi desain domain frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan target spesifikasi desain domain frekuensi pada cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan angka target terukur untuk GM, PM, $\omega_{\text{BW}}$, $M_r$, dan $M_s$ sebelum mulai merancang kompensator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas relatif: $\text{GM} \ge 6$ dB dan $\text{PM} \in [45^\circ, 60^\circ]$</li>
    <li>Ketahanan puncak: $M_s \le 2,0$ ($+6$ dB) dan $M_r \le 1,5$ ($+3,5$ dB)</li>
    <li>Kecepatan: $\omega_{\text{BW}} \approx 1,0\text{--}1,6\,\omega_{gc}$</li>
    <li>Pengecekan kesalahan tunak dari penguatan frekuensi rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki daftar spesifikasi numerik mencegah proses desain kompensator berjalan tanpa arah jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat $e_{ss}$ (tentukan $K$ minimum). 2. Cek target $\text{PM}$ dan $\text{GM}$. 3. Cek target kecepatan $\omega_{gc}$. 4. Pilih kompensator sesuai kekurangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesifikasi servo mekatronika: galat kecepatan $\le 5\%$, $\text{PM} \ge 50^\circ$, $\text{GM} \ge 10$ dB, dan $\omega_{gc} \ge 15$ rad/s. Latihan: apabila PM sudah $55^\circ$ tetapi $e_{ss}$ masih terlalu besar, kompensator jenis apa yang biasanya dipilih? Jawaban: kompensator lag (atau PI) untuk mengangkat penguatan frekuensi rendah tanpa menurunkan $\omega_{gc}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi bobot LQR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka langsung bagi Bab 11 (bandwidth/M_r) dan Bab 12-13 (kompensator). Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menargetkan PM $90^\circ$ pada semua sistem tanpa sadar bahwa responnya akan sangat lamban.</p>
</details>
</details>
<details><summary><h2>Bab 11: Bandwidth Lup Tertutup, Puncak Resonansi, dan Batas Fundamental</h2></summary>
<details><summary><h3>A. Definisi bandwidth $-3$ dB pada fungsi alih lup tertutup $T(j\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas definisi bandwidth $-3$ dB pada fungsi alih lup tertutup $T(j\omega)$ pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas frekuensi tertinggi di mana keluaran masih mampu mengikuti masukan sinusoidal dengan baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: frekuensi $\omega_{\text{BW}}$ saat $|T(j\omega_{\text{BW}})| = |T(0)| / \sqrt{2}$ ($-3$ dB di bawah DC)</li>
    <li>Estimasi cepat dari frekuensi crossover lup terbuka ($\omega_{\text{BW}} \approx 1,3\text{--}1,6\,\omega_{gc}$)</li>
    <li>Kaitan terbalik bandwidth terhadap rise time ($t_r \cdot \omega_{\text{BW}} \approx 1,8\text{--}2,2$)</li>
    <li>Pengaruh penurunan penguatan di atas $\omega_{\text{BW}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth lup tertutup adalah rentang frekuensi pelacakan efektif sistem; semakin lebar $\omega_{\text{BW}}$, semakin cepat respons undak sistem dalam domain waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sistem orde-1 $T(s) = \frac{1}{\tau s + 1}$: $\omega_{\text{BW}} = 1/\tau$ dan $t_r (10\text{--}90\%) \approx 2,2\tau = 2,2/\omega_{\text{BW}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor dengan konstanta waktu lup tertutup $\tau = 0,05$ s memiliki $\omega_{\text{BW}} = 20$ rad/s ($3,18$ Hz) dan rise time $\approx 0,11$ s. Latihan: jika sebuah sistem diminta melacak sinyal sinus 5 Hz ($31,4$ rad/s) dengan penurunan di bawah 3 dB, berapa bandwidth minimumnya? Jawaban: minimal di atas $31,4$ rad/s (idealnya $\ge 60$ rad/s agar fasa dan amplitudo tetap setia).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bandwidth noise ekuivalen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.C dengan analisis $T(j\omega)$ Bab 10.A. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara bandwidth $-3$ dB dari **$T(j\omega)$ lup tertutup** dan frekuensi crossover $0$ dB dari **$L(j\omega)$ lup terbuka**.</p>
</details>
<details><summary><h3>B. Menaksir $M_r$ dan $\omega_{\text{BW}}$ dari diagram Bode $L(j\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menaksir $M_r$ dan $\omega_{\text{BW}}$ dari diagram Bode $L(j\omega)$ pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan kinerja lup tertutup langsung dari kurva lup terbuka tanpa perlu menghitung ulang pecahan $L/(1+L)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $|L| \gg 1$, $|T| \approx 1$ ($0$ dB)</li>
    <li>Pada $|L| \ll 1$, $|T| \approx |L|$</li>
    <li>Dekat $\omega_{gc}$, tinggi $M_r$ ditentukan terutama oleh margin fasa</li>
    <li>Pendekatan cepat $M_r \approx 1 / (2\sin(\text{PM}/2))$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi logaritmik cepat memungkinkan insinyur melihat seketika bagaimana perubahan bentuk $L(j\omega)$ mengubah puncak resonansi dan bandwidth $T(j\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkiraan puncak lup tertutup dari PM: $M_r \approx \frac{1}{2\sin(\text{PM}/2)}$ (paling tepat sekitar PM $\le 60^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\text{PM} = 40^\circ$, maka $\sin(20^\circ) \approx 0,342$ sehingga $M_r \approx 1/(2 \times 0,342) \approx 1,46$ ($+3,3$ dB). Jika PM turun menjadi $20^\circ$, $M_r$ melonjak ke $\approx 2,88$ ($+9,2$ dB). Latihan: kapan $|T(j\omega)|$ memiliki nilai tepat $0$ dB pada $\omega = \omega_{gc}$? Jawaban: ketika $\text{PM} = 60^\circ$ (karena $|1 + e^{-j120^\circ}| = 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bacaan presisi lingkaran-M pada Nichols.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan PM terhadap overshoot (Bab 9.C). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat bahwa $|T(j\omega_{gc})| = 1$ (0 dB) hanya tepat pada $\text{PM} = 60^\circ$.</p>
</details>
<details><summary><h3>C. Batas fundamental dari tunda waktu dan zero bidang kanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas fundamental dari tunda waktu dan zero bidang kanan pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui batas kecepatan maksimum fisik ($\omega_{gc,\text{maks}}$) yang tidak dapat dilampaui oleh kontroler linier manapun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis untuk tunda waktu $T$: $\omega_{gc} \le 0,5 / T$ hingga $1 / T$</li>
    <li>Aturan praktis untuk zero RHP $z$: $\omega_{gc} \le z / 2$</li>
    <li>Dampak memaksakan $\omega_{gc}$ di atas batas tersebut (lonjakan sensitivitas & saturasi)</li>
    <li>Strategi realistis: kurangi tunda fisik atau perbaiki sensor/aktuator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak peduli seberapa canggih kontroler PID atau lead yang dirancang, tunda waktu $T$ dan zero RHP $z$ membatasi bandwidth lup tertutup yang masih menyisakan margin fasa aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis: $\omega_{\text{BW}} \lesssim \frac{1}{T}$ (tunda murni) dan $\omega_{\text{BW}} \lesssim \frac{z}{2}$ (zero RHP di $+z$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proses pencampuran kimia dengan tunda pipa $T = 4$ detik memiliki batas praktis $\omega_{gc} \le 0,25$ rad/s (konstanta waktu respons terbaik sekitar 4-8 detik). Latihan: apa yang terjadi jika operator memaksa loop 4 detik tersebut selesai dalam 0,5 detik? Jawaban: sistem menjadi tidak stabil atau berosilasi liar karena fasa habis oleh waktu tunda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori limit integral Poisson.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 4.A dan Bab 4.B. Rujukan: Åström & Murray (2021), Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengompensasi masalah fisik waktu tunda besar semata-mata lewat penalaan perangkat lunak.</p>
</details>
<details><summary><h3>D. Saturasi aktuator dan kegagalan analisis linier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas saturasi aktuator dan kegagalan analisis linier pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kapan sinyal kendali melampaui batas fisik aktuator sehingga model Bode/Nyquist linier tidak lagi berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan penguatan kontroler terhadap amplitudo kesalahan maksimum</li>
    <li>Hubungan antara bandwidth tinggi dan ukuran lonjakan perintah aktuator</li>
    <li>Fenomena integrator windup saat aktuator mentok</li>
    <li>Penyesuaian target $\omega_{gc}$ agar aktuator beroperasi di zona linier</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Bode mengasumsikan seluruh komponen bersifat linier tanpa batas atas/bawah; apabila bandwidth dipaksa terlalu tinggi, lonjakan kecil error langsung menjenuhkan motor atau katup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sinyal kendali perkiraan awal untuk step ukuran $A$: $u_{\text{pk}} \approx A \cdot |C(j\omega_{\text{BW}})|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika penguatan kontroler pada frekuensi crossover terlalu besar sehingga perintah torsi meminta 50 Nm padahal motor hanya mampu 5 Nm, respons nyata menjadi jauh lebih lambat daripada prediksi Bode dan memicu overshoot akibat windup. Latihan: mengapa pemeriksaan sinyal kontrol $u(t)$ wajib menyertai pemeriksaan $y(t)$? Jawaban: untuk memastikan aktuator tidak bekerja jenuh secara terus-menerus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail anti-windup PID (dibahas lengkap pada Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan praktis menuju Buku 74 (PID nyata). Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kompensator yang memberi PM sempurna $60^\circ$ di kertas tetapi membutuhkan tegangan motor 1000 V.</p>
</details>
<details><summary><h3>E. Ringkasan perbandingan efek P, PI, PD, dan PID pada diagram Bode</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan perbandingan efek P, PI, PD, dan PID pada diagram Bode pada cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat secara visual bagaimana masing-masing suku kontroler PID membentuk ulang kurva magnitudo dan fasa $L(j\omega)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aksi P: menggeser magnitudo naik/turun secara merata tanpa ubah fasa</li>
    <li>Aksi I (PI): mengangkat magnitudo di frekuensi rendah (tekan $e_{ss}$) tetapi memotong fasa di dekat $0$ dB</li>
    <li>Aksi D (PD): mengangkat fasa (phase lead) dan menaikkan magnitudo di frekuensi tinggi</li>
    <li>Aksi PID terfilter: mengangkat frekuensi rendah, menjaga PM di tengah, dan roll-off di tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loop shaping dengan PID pada domain frekuensi adalah seni menggabungkan keuntungan PI di frekuensi rendah dan PD di sekitar crossover sambil tetap meredam noise di frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk paralel terfilter: $C(s) = K_p \big(1 + \frac{1}{T_i s} + \frac{T_d s}{1 + T_d s / N}\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempatkan frekuensi sudut integrator $1/T_i$ sekitar 1 dekade di bawah $\omega_{gc}$ membatasi kerugian fasa dari suku I menjadi hanya $-\arctan(0,1) \approx -5,7^\circ$ di crossover. Latihan: suku mana yang paling tepat untuk menambah Phase Margin tanpa mengorbankan penguatan DC? Jawaban: suku D (atau kompensator lead).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus penalaan Ziegler-Nichols atau Cohen-Coon (fokus utama Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 73 langsung dengan Buku 74. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan zero PI tepat di atas $\omega_{gc}$ sehingga menggerus margin fasa hingga puluhan derajat.</p>
</details>
</details>
<details><summary><h2>Bab 12: Kompensator Lead (Mendahului Fasa) pada Domain Frekuensi</h2></summary>
<details><summary><h3>A. Fungsi alih dan sifat penguatan-fasa kompensator lead</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi alih dan sifat penguatan-fasa kompensator lead pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja pasangan zero-pole dengan zero lebih dekat ke titik asal dalam menyuntikkan fasa positif terarah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar: $C_{\text{lead}}(s) = K_c \frac{1 + \alpha T s}{1 + T s}$ dengan $\alpha > 1$</li>
    <li>Lokasi frekuensi sudut zero $\omega_z = 1/(\alpha T)$ di bawah pole $\omega_p = 1/T$</li>
    <li>Rumus sudut fasa maksimum $\phi_{\text{maks}}$ dan frekuensi tengah $\omega_m$</li>
    <li>Harga yang harus dibayar: kenaikan penguatan frekuensi tinggi sebesar $20\log_{10}(\alpha)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensator lead menaikkan kurva fasa secara lokal di sekitar frekuensi crossover baru $\omega_m$ sambil membatasi kenaikan penguatan frekuensi tinggi agar tidak setinggi diferensiator murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sin(\phi_{\text{maks}}) = \frac{\alpha - 1}{\alpha + 1} \Leftrightarrow \alpha = \frac{1 + \sin\phi_{\text{maks}}}{1 - \sin\phi_{\text{maks}}}$; $\omega_m = \frac{1}{T\sqrt{\alpha}}$; $M(\omega_m) = +10\log_{10}(\alpha)$ dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mendapat tambahan fasa $\phi_{\text{maks}} = 30^\circ$ ($\sin 30^\circ = 0,5$), dibutuhkan $\alpha = 1,5 / 0,5 = 3$. Kenaikan magnitudo di titik $\omega_m$ adalah $10\log_{10}(3) \approx +4,77$ dB, dan penguatan frekuensi tinggi total naik $+9,54$ dB. Latihan: berapa nilai $\alpha$ untuk tambahan fasa maksimum $50^\circ$ ($\sin 50^\circ \approx 0,766$)? Jawaban: $\alpha = 1,766 / 0,234 \approx 7,55$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi rangkaian op-amp pasif/aktif detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat zero LHP pada Bab 2.D. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $\alpha$ terlalu besar (>15) dalam satu tahap sehingga noise sensor frekuensi tinggi melonjak terlalu kuat.</p>
</details>
<details><summary><h3>B. Prosedur perancangan kompensator lead langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prosedur perancangan kompensator lead langkah demi langkah pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai $K_c, \alpha,$ dan $T$ secara sistematis untuk mencapai target margin fasa dan $K_v$ sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: tentukan $K$ untuk memenuhi syarat $e_{ss}$ (konstanta $K_p$ atau $K_v$)</li>
    <li>Langkah 2: hitung PM awal dan tentukan tambahan fasa $\phi_{\text{add}} = \text{PM}_{\text{target}} - \text{PM}_{\text{awal}} + (5^\circ\text{--}12^\circ)$</li>
    <li>Langkah 3: hitung $\alpha$ dan cari frekuensi baru $\omega_m$ di mana $|G(j\omega_m)|_{\text{dB}} = -10\log_{10}(\alpha)$</li>
    <li>Langkah 4: hitung $T = 1/(\omega_m\sqrt{\alpha})$ dan verifikasi PM akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin tambahan $5^\circ\text{--}12^\circ$ wajib disisipkan karena kompensator lead ikut mengangkat kurva magnitudo sehingga menggeser frekuensi crossover ke kanan tempat fasa plant asli lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik penempatan frekuensi tengah: $|L_{\text{awal}}(j\omega_m)|_{\text{dB}} = -10\log_{10}(\alpha)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $\alpha = 4$ ($10\log_{10}(4) = +6,02$ dB), maka letakkan $\omega_m$ tepat di frekuensi di mana magnitudo plant awal bernilai $-6,02$ dB. Setelah kompensator dipasang, total magnitudo di $\omega_m$ tepat menjadi $0$ dB dengan fasa naik $+36,9^\circ$. Latihan: mengapa frekuensi $\omega_m$ selalu lebih tinggi daripada crossover awal $\omega_{gc}$? Jawaban: karena kompensator menyumbang penguatan positif di sekitar $\omega_m$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik kompensator.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan target desain Bab 10.E. Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan safety factor $5^\circ\text{--}12^\circ$ saat menghitung $\phi_{\text{maks}}$ sehingga PM akhir selalu kurang dari target.</p>
</details>
<details><summary><h3>C. Dampak kompensator lead terhadap kecepatan dan peredaman noise</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas dampak kompensator lead terhadap kecepatan dan peredaman noise pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi efek samping melebarnya bandwidth setelah pemasangan kompensator lead.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: rise time lebih cepat dan overshoot turun drastis</li>
    <li>Efek samping: kenaikan penguatan frekuensi tinggi sebesar $20\log_{10}(\alpha)$ dB</li>
    <li>Pengecekan batas arus/tegangan aktuator akibat lonjakan awal lebih besar</li>
    <li>Kapan membagi menjadi dua tahap lead bertingkat untuk $\phi > 60^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensator lead bekerja dengan memperlebar bandwidth sekaligus mengangkat fasa; bila fasa yang dibutuhkan sangat besar ($> 60^\circ$), memakai dua blok lead seri lebih ramah terhadap noise dibanding satu blok dengan $\alpha$ ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan noise frekuensi tinggi: $\Delta M_{\infty} = +20\log_{10}(\alpha)$ dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membutuhkan $\phi = 60^\circ$ dalam satu tahap memerlukan $\alpha = 13,9$ ($+22,9$ dB di frekuensi tinggi). Memakai dua tahap masing-masing $30^\circ$ ($\alpha = 3$) hanya butuh $\alpha_{\text{total}} = 9$ ($+19,1$ dB). Latihan: bagaimana cara mengetahui apakah kompensator lead sudah terlalu memperkuat noise sensor? Jawaban: sinyal keluaran aktuator tampak bergetar tajam meski setpoint diam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain filter pre-emphasis tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan kompensator lag pada Bab 13. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kompensator lead pada sensor yang sudah sangat bising tanpa menyaring derau terlebih dahulu.</p>
</details>
<details><summary><h3>D. Verifikasi ulang kestabilan setelah penambahan kompensator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas verifikasi ulang kestabilan setelah penambahan kompensator pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak muncul perpotongan baru, puncak resonansi tersembunyi, atau kegagalan $M_s$ sesudah kompensator dipasang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ulang $|L_{\text{baru}}(j\omega)|$ dan $\angle L_{\text{baru}}(j\omega)$ di minimal 5 titik sekitar $\omega_m$</li>
    <li>Pastikan GM tetap $\ge 6$ dB dan PM memenuhi target</li>
    <li>Periksa kurva sensitivitas $S$ agar $M_s \le 2,0$</li>
    <li>Uji simulasi respons undak di domain waktu untuk memastikan %OS dan settling time</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena rumus desain Bode bersifat asimtotik dan mengandalkan kurva fasa plant, verifikasi numerik akhir selalu wajib dilakukan sebelum kompensator diimplementasikan pada mesin nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: $M_{\text{dB}}(\omega_m) \approx 0$ dB, $\text{PM}(\omega_m) \ge \text{PM}_{\text{target}}$, dan $\text{GM} \ge 6$ dB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil verifikasi menunjukkan $\omega_{gc}$ berpindah dari $4$ rad/s ke $7,5$ rad/s dengan PM naik dari $24^\circ$ menjadi $52^\circ$ dan GM tetap $+11$ dB. Latihan: bila PM terverifikasi ternyata masih $42^\circ$ (kurang $8^\circ$ dari target), penyesuaian cepat apa yang dilakukan? Jawaban: naikkan sedikit $\alpha$ atau geser $\omega_m$ sedikit lebih kiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diskretisasi Tustin untuk kode MCU.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada Studi Kasus 1 (Bab 16). Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakhiri perancangan segera setelah menemukan $\alpha$ dan $T$ tanpa memverifikasi ulang GM dan PM aktual.</p>
</details>
<details><summary><h3>E. Contoh numerik lengkap kompensator lead pada plant Tipe 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas contoh numerik lengkap kompensator lead pada plant Tipe 1 pada cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengerjakan satu rancangan kompensator lead utuh dari plant $G(s) = 4/(s(s+2))$ hingga verifikasi PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target: $K_v = 20\,\text{s}^{-1}$ dan $\text{PM} \ge 50^\circ$</li>
    <li>Hitung penguatan awal $K = 10$ untuk mencapai $K_v = 20$</li>
    <li>Hitung PM awal ($\approx 18^\circ$) dan kebutuhan tambahan fasa $+37^\circ$</li>
    <li>Tentukan $\alpha, \omega_m, T$ serta nilai akhir PM</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh numerik utuh menyatukan seluruh langkah Bab 12.A-12.D dalam satu alur kerja yang dapat langsung ditiru pada soal ujian maupun proyek nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $L_0(s) = \frac{40}{s(s+2)}$: pada $\omega = 6,16$ rad/s $|L_0| \approx 1$, $\phi \approx -162^\circ \Rightarrow \text{PM} \approx 18^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pilih $\phi_{\text{maks}} = 40^\circ$ ($\alpha \approx 4,6$, $10\log_{10}(4,6) \approx 6,6$ dB). Cari $|L_0(j\omega_m)| = -6,6$ dB ($0,467$) di sekitar $\omega_m = 9,1$ rad/s. Dengan $T = 1/(9,1\sqrt{4,6}) \approx 0,051$ s, kompensatornya $C(s) = 10 \frac{1 + 0,236s}{1 + 0,051s}$ yang mengangkat PM menjadi sekitar $50^\circ$. Latihan: berapa penguatan DC kompensator pada $\omega = 0$? Jawaban: tetap $10$ (sehingga syarat $K_v = 20$ tetap terjaga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembanding kompensator lag untuk soal yang sama (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi langsung Studi Kasus 1. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perkalian $1 + \alpha Ts$ mengubah nilai $K_v$ pada frekuensi nol.</p>
</details>
</details>
<details><summary><h2>Bab 13: Kompensator Lag dan Lead-Lag pada Domain Frekuensi</h2></summary>
<details><summary><h3>A. Fungsi alih dan prinsip atenuasi kompensator lag</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi alih dan prinsip atenuasi kompensator lag pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana kompensator lag mempertahankan penguatan DC tinggi sambil menurunkan kurva magnitudo di frekuensi crossover.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar: $C_{\text{lag}}(s) = K_c \frac{1 + T s}{1 + \beta T s}$ dengan $\beta > 1$</li>
    <li>Lokasi frekuensi sudut pole $\omega_p = 1/(\beta T)$ di bawah zero $\omega_z = 1/T$</li>
    <li>Penekanan magnitudo frekuensi tinggi sebesar $-20\log_{10}(\beta)$ dB</li>
    <li>Syarat menempatkan zero 1 dekade di bawah $\omega_{gc}$ baru agar fasa tidak tergerus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari lead yang menambah fasa positif, kompensator lag **memotong magnitudo** di frekuensi menengah-tinggi agar titik crossover turun ke daerah di mana fasa plant asli masih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\omega \gg 1/T$: $|C_{\text{lag}}(j\omega)|_{\text{dB}} \approx -20\log_{10}(\beta)$ dB; $\phi(\omega) \approx -\arctan(1 / (\omega T))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\beta = 10$, kompensator mempertahankan penguatan DC penuh ($0$ dB relatif di rendah) tetapi menekan magnitudo frekuensi tinggi tepat $-20$ dB. Jika zero ditempatkan di $\omega_z = 0,1\,\omega_{gc}$, kerugian fasa di crossover hanya $-5,7^\circ$. Latihan: apa efek samping utama kompensator lag terhadap respons waktu? Jawaban: bandwidth menyempit sehingga respons sistem menjadi lebih lamban.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi rangkaian analog RC.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan kebalikan dari kompensator lead (Bab 12). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan zero kompensator lag terlalu dekat dengan $\omega_{gc}$ sehingga fasa turun $-20^\circ$ hingga $-45^\circ$.</p>
</details>
<details><summary><h3>B. Prosedur perancangan kompensator lag langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prosedur perancangan kompensator lag langkah demi langkah pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan $\beta$ dan $T$ untuk memenuhi target $e_{ss}$ sekaligus PM tanpa memperkuat derau sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: set $K$ awal agar memenuhi target $K_p$ atau $K_v$</li>
    <li>Langkah 2: cari frekuensi $\omega_{gc}'$ tempat fasa plant asli = $-180^\circ + \text{PM}_{\text{target}} + 6^\circ$</li>
    <li>Langkah 3: ukur besar atenuasi yang diperlukan: $20\log_{10}(\beta) = |L_0(j\omega_{gc}')|_{\text{dB}}$</li>
    <li>Langkah 4: letakkan zero $\omega_z = 1/T = 0,1\,\omega_{gc}'$ dan pole $\omega_p = \omega_z / \beta$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensator lag ideal bila kecepatan plant awal sudah cukup (atau boleh sedikit melambat) tetapi galat tunak harus diperkecil tajam tanpa menambah penguatan noise.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\beta = 10^{|L_0(j\omega_{gc}')|_{\text{dB}}/20}$; $T = 10 / \omega_{gc}'$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada $\omega_{gc}' = 2$ rad/s fasa plant sudah memenuhi PM target + $6^\circ$ tetapi $|L_0(j2)| = +18$ dB, maka pilih $\beta = 10^{18/20} \approx 7,94$, $\omega_z = 0,2$ rad/s ($T = 5$ s), dan $\omega_p = 0,025$ rad/s. Latihan: berapa penguatan yang diberikan blok lag di frekuensi $\omega = 2$ rad/s? Jawaban: sekitar $-18$ dB sehingga tepat membawa crossover ke 2 rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik lag bertingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kompensator lead Bab 12.B. Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan margin $5^\circ\text{--}12^\circ$ untuk mengompensasi sedikit sisa fasa negatif dari blok lag.</p>
</details>
<details><summary><h3>C. Pemilihan rasional: kapan memilih lead, lag, atau lead-lag?</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan rasional: kapan memilih lead, lag, atau lead-lag? pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan trade-off kecepatan, noise, dan galat tunak dari ketiga keluarga kompensator frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lead: butuh respons cepat & PM besar, tetapi siap sedikit memperkuat noise</li>
    <li>Lag: butuh galat tunak sangat kecil & noise rendah, tetapi siap respons melambat</li>
    <li>Lead-Lag: butuh ketiganya sekaligus (cepat, akurat tunak, dan PM kokoh)</li>
    <li>Kaitan ke kontroler industri: Lead $\approx$ PD, Lag $\approx$ PI, Lead-Lag $\approx$ PID</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan kompensator bergantung pada spesifikasi mana yang paling ketat: bila kecepatan sudah memadai gunakan lag; bila kecepatan kurang gunakan lead; bila keduanya kurang gabungkan lead-lag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah $\omega_{gc}'$ dari prosedur lag masih memenuhi target kecepatan. 2. Jika terlalu lambat, beralih ke lead atau lead-lag.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem posisi teleskop luar ruangan dengan sensor berderau kecil dan syarat galat sangat ketat lebih cocok memakai lag (atau PI); lengan robot pemindah cepat lebih cocok memakai lead atau lead-lag. Latihan: kompensator mana yang lebih kebal terhadap noise sensor frekuensi tinggi? Jawaban: kompensator lag karena justru menekan magnitudo frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensator notch khusus resonansi sempit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar Studi Kasus 1 dan 2. Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kompensator lag pada mesin cepat yang mensyaratkan bandwidth tinggi.</p>
</details>
<details><summary><h3>D. Kompensator lead-lag untuk memenuhi kecepatan dan akurasi sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kompensator lead-lag untuk memenuhi kecepatan dan akurasi sekaligus pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan seksi lag (frekuensi rendah) dan seksi lead (frekuensi tengah) dalam satu fungsi alih orde-2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk gabungan: $C(s) = K_c \frac{1 + T_1 s}{1 + \beta T_1 s} \cdot \frac{1 + \alpha T_2 s}{1 + T_2 s}$</li>
    <li>Pemisahan pita kerja agar seksi lag dan lead tidak saling mengganggu</li>
    <li>Urutan desain: rancang lag secukupnya lalu lead untuk mengejar bandwidth</li>
    <li>Verifikasi GM, PM, $M_s$, dan roll-off frekuensi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensator lead-lag menyatukan keunggulan atenuasi noise & akurasi DC dari lag dengan tambahan fasa & kecepatan dari lead.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Umumnya dipilih $\alpha = \beta$ pada bentuk pasif simetris, atau nilai independen pada implementasi digital/op-amp.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sistem memerlukan $K_v$ 10x lebih tinggi tanpa mengorbankan bandwidth awal 10 rad/s. Seksi lag menaikkan $K_v$ di bawah 1 rad/s sementara seksi lead menambahkan $+40^\circ$ di sekitar 10 rad/s. Latihan: mengapa frekuensi sudut seksi lag dan lead perlu dipisahkan minimal 1 dekade? Jawaban: agar sisa fasa negatif seksi lag tidak membatalkan fasa positif seksi lead.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi otomatis lead-lag ke PID paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori kompensator sebelum studi kasus (Bab 14). Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan zero lag dan pole lead di frekuensi berdekatan sehingga bentuk kurva saling meniadakan.</p>
</details>
<details><summary><h3>E. Filter notch untuk meredam resonansi mekanis sempit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas filter notch untuk meredam resonansi mekanis sempit pada cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuang satu frekuensi getaran tajam ($\omega_r$) pada diagram Bode tanpa merusak margin fasa di frekuensi crossover.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar: $N(s) = \frac{s^2 + 2\zeta_z \omega_n s + \omega_n^2}{s^2 + 2\zeta_p \omega_n s + \omega_n^2}$ dengan $\zeta_z \ll \zeta_p$</li>
    <li>Kedalaman takik ditentukan rasio $\zeta_z / \zeta_p$</li>
    <li>Lebar pita takik harus cukup agar aman terhadap pergeseran frekuensi beban</li>
    <li>Dampak minimal pada fasa bila $\omega_n \gg \omega_{gc}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter notch (band-stop sempit) memotong puncak resonansi struktural tajam pada lengan robot atau gantry tanpa memaksa desainer menurunkan bandwidth seluruh sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman takik tepat di $\omega = \omega_n$: $|N(j\omega_n)|_{\text{dB}} = 20\log_{10}(\zeta_z / \zeta_p)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resonansi struktural $+15$ dB pada $\omega_n = 120$ rad/s diredam memakai $\zeta_z = 0,05$ dan $\zeta_p = 0,5$, memberi cekungan $20\log_{10}(0,1) = -20$ dB tepat di $120$ rad/s. Latihan: apa risikonya jika takik notch dibuat terlalu sempit ($\zeta_z = 0,001$) pada mesin yang massanya berubah-ubah? Jawaban: sedikit pergeseran frekuensi resonansi membuat puncak lolos melewati filter.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas adaptive notch filter.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan resonansi orde-2 Bab 3. Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter notch tepat pada frekuensi yang sama dengan crossover $\omega_{gc}$.</p>
</details>
</details>
<details><summary><h2>Bab 14: Studi Kasus 1: Analisis Bode dan Desain Kompensator Motor DC</h2></summary>
<details><summary><h3>A. Pemodelan fungsi alih motor DC posisi dan parameter fisik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemodelan fungsi alih motor DC posisi dan parameter fisik pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan model linier sederhana $P(s) = K_m / (s(\tau_m s + 1))$ dari konstanta motor dan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi penguatan kecepatan $K_m$ (rad/s per volt) dan konstanta waktu $\tau_m$</li>
    <li>Integrasi kecepatan ke posisi menambah faktor $1/s$ (Tipe 1)</li>
    <li>Konversi ke bentuk standar Bode</li>
    <li>Penentuan target: $e_{ss}$ ramp $\le 5\%$, $\text{PM} \ge 50^\circ$, $\text{GM} \ge 10$ dB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus pertama menerapkan seluruh alur Bode, margin, dan kompensator lead (Bab 2, 5, 9, dan 12) pada kendali posisi motor DC mekatronika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model uji: $P(s) = \frac{10}{s(0,1s + 1)} = \frac{10}{s(1 + s/10)}$ (Tipe 1, pole mekanis di $\omega_p = 10$ rad/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk target galat ramp $\le 5\%$ ($K_v \ge 20\,\text{s}^{-1}$), diperlukan penguatan proporsional awal $K = 2$, sehingga $L_0(s) = \frac{20}{s(1 + s/10)}$. Latihan: berapa konstanta $K_v$ aktual bila $K = 2$? Jawaban: tepat $20\,\text{s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induktansi jangkar cepat atau gesekan Coulomb nonlinier.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1, 2, 5, 9, dan 12. Rujukan: Nise (2019), Bab 10-11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor integrator $1/s$ saat memodelkan posisi (bukan kecepatan) motor.</p>
</details>
<details><summary><h3>B. Evaluasi Bode awal, $\omega_{gc}$, dan margin fasa sebelum kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas evaluasi Bode awal, $\omega_{gc}$, dan margin fasa sebelum kompensasi pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kinerja lup terbuka awal $L_0(s)$ untuk membuktikan bahwa kontroler P murni belum memenuhi spesifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan titik $\omega_{gc}$ dari $|L_0(j\omega)| = 1$</li>
    <li>Perhitungan fasa $\angle L_0(j\omega_{gc})$ dan PM awal</li>
    <li>Evaluasi GM dan estimasi overshoot dari $\zeta \approx \text{PM}/100$</li>
    <li>Identifikasi besar tambahan fasa yang dibutuhkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi awal menjadi tolok ukur objektif untuk memutuskan apakah diperlukan kompensator lead atau cukup menurunkan penguatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $|L_0(j\omega)| = 20 / (\omega\sqrt{1 + (\omega/10)^2}) = 1 \Rightarrow \omega^4 + 100\omega^2 - 40000 = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyelesaikan persamaan kuadrat dalam $\omega^2$ menghasilkan $\omega_{gc} \approx 12,49$ rad/s. Fasanya $-90^\circ - \arctan(1,249) \approx -141,3^\circ$, sehingga $\text{PM} \approx 38,7^\circ$ (belum mencapai target $50^\circ$). Latihan: kira-kira berapa persen overshoot untuk PM $38,7^\circ$ ($\zeta \approx 0,39$)? Jawaban: sekitar $26\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi domain waktu non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9.B dan Bab 9.C. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan $K$ agar lebih cepat padahal justru memperkecil PM.</p>
</details>
<details><summary><h3>C. Perancangan kompensator lead untuk mencapai PM $52^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perancangan kompensator lead untuk mencapai PM $52^\circ$ pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter $\alpha, \omega_m,$ dan $T$ agar motor memenuhi syarat $K_v = 20$ sekaligus $\text{PM} \ge 50^\circ$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target tambahan fasa $\phi_{\text{maks}} = 50^\circ - 38,7^\circ + 8^\circ \approx 20^\circ$ (pilih aman $25^\circ$)</li>
    <li>Hitung $\alpha = (1 + \sin 25^\circ)/(1 - \sin 25^\circ) \approx 2,46$</li>
    <li>Cari $\omega_m$ di mana $|L_0(j\omega_m)| = -10\log_{10}(2,46) \approx -3,9$ dB ($0,637$)</li>
    <li>Hitung $T = 1/(\omega_m\sqrt{\alpha})$ dan tulis $C(s)$ lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan lead ringan ($\alpha = 2,46$) sudah cukup mengangkat margin fasa melewati target $50^\circ$ tanpa memperkuat noise encoder secara berlebihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk akhir: $C(s) = 2 \cdot \frac{1 + \alpha T s}{1 + T s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega_m = 16$ rad/s, $|L_0(j16)| = 20/(16\sqrt{3,56}) \approx 0,662$ ($-3,58$ dB, sangat dekat). Menggunakan $T = 1/(16\sqrt{2,46}) \approx 0,040$ s memberi zero di $\omega_z = 10,2$ rad/s dan pole di $\omega_p = 25,1$ rad/s. Latihan: berapa kenaikan penguatan frekuensi tinggi akibat kompensator lead ini? Jawaban: $20\log_{10}(2,46) \approx +7,82$ dB (sangat moderat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi filter turunan digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 12.B. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\alpha = 10$ padahal tambahan fasa yang diperlukan hanya $20^\circ$.</p>
</details>
<details><summary><h3>D. Verifikasi tunda sampling digital dan batas $M_s$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas verifikasi tunda sampling digital dan batas $M_s$ pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah loop kendali yang dijalankan pada mikrokontroler 100 Hz ($T_s = 10$ ms) masih memenuhi PM target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung kehilangan fasa ZOH di $\omega_{gc} = 16$ rad/s</li>
    <li>Evaluasi PM tersisa setelah dikurangi rugi ZOH</li>
    <li>Saran menaikkan laju sampling bila PM jatuh di bawah batas</li>
    <li>Pengecekan bahwa GM tetap $\infty$ dB (karena orde-2 tanpa tunda besar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memverifikasi efek digitalisasi ZOH memastikan hasil analisis analog tetap berlaku ketika ditulis ke timer 10 ms atau 5 ms di mikrokontroler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta\phi_{\text{ZOH}} = -16 \times (T_s/2) \times 57,3^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada loop 100 Hz ($T_s = 0,01$ s), kerugian fasa adalah $16 \times 0,005 \times 57,3^\circ = 4,58^\circ$. Menaikkan loop ke 500 Hz ($T_s = 0,002$ s, seperti pada Buku 61) memangkas rugi fasa menjadi hanya $0,92^\circ$. Latihan: mengapa loop motor posisi sebaiknya minimal $\ge 200$ Hz pada $\omega_{gc} = 16$ rad/s? Jawaban: untuk menjaga rugi fasa ZOH tetap kecil ($< 2,5^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantisasi encoder.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori frekuensi dengan timer Buku 61. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang kompensator kontinu tanpa memeriksa apakah kecepatan loop CPU memadai.</p>
</details>
<details><summary><h3>E. Daftar periksa validasi simulasi dan pengujian perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa validasi simulasi dan pengujian perangkat keras pada cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan verifikasi mulai dari simulasi respons frekuensi hingga uji langkah kecil di motor nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji step kecil ($5^\circ$) agar tidak memicu saturasi tegangan motor</li>
    <li>Ukur overshoot dan waktu naik nyata lalu bandingkan dengan prediksi PM</li>
    <li>Periksa tingkat getaran arus saat setpoint diam (uji noise)</li>
    <li>Catat ulang margin bila beban inersia motor diganti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian bertahap dari simulasi ke langkah kecil meminimalkan risiko kerusakan mekanis akibat salah tanda umpan balik atau penguatan berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi polaritas umpan balik negatif. 2. Uji langkah kecil 10% rentang. 3. Bandingkan %OS terhadap prediksi Bab 9.C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan PM terverifikasi $\approx 55^\circ$, respons undak kecil diharapkan memiliki overshoot sekitar $12\text{--}15\%$ tanpa dering berkepanjangan. Latihan: bila respons nyata justru langsung menabrak batas tanpa melambat, apa yang wajib dicek pertama kali? Jawaban: tanda polaritas umpan balik (mungkin umpan balik positif) atau arah kabel encoder terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi keamanan robot.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menguji langkah $180^\circ$ penuh pada percobaan pertama.</p>
</details>
</details>
<details><summary><h2>Bab 15: Studi Kasus 2: Proses Termal dengan Tunda Waktu dan Filter Notch</h2></summary>
<details><summary><h3>A. Pemodelan proses pemanas FOPDT (First-Order Plus Dead Time)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemodelan proses pemanas FOPDT (First-Order Plus Dead Time) pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model fungsi alih standar industri untuk proses termal yang memiliki jeda transportasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model FOPDT: $P(s) = \frac{K e^{-sT}}{\tau s + 1}$</li>
    <li>Penentuan $K$ (penguatan statis °C/%), konstanta waktu $\tau$, dan waktu tunda $T$</li>
    <li>Konversi ke bentuk respons frekuensi $P(j\omega)$</li>
    <li>Pembatasan bandwidth maksimum akibat $T$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar proses suhu, tekanan, dan aliran di pabrik dapat dimodelkan cukup akurat dengan satu pole orde-1 ditambah satu waktu tunda murni (FOPDT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada uji ini: $P(s) = \frac{2 e^{-2s}}{10s + 1} = \frac{2 e^{-2s}}{1 + s/0,1}$ ($K = 2, \tau = 10$ s, $T = 2$ s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega = 0,1$ rad/s, magnitudo adalah $2/\sqrt{2} \approx 1,414$ ($+3,01$ dB) dan fasa adalah $-45^\circ - (0,1 \times 2 \times 57,3^\circ) = -56,46^\circ$. Latihan: berapa batas perkiraan bandwidth praktis $\omega_{gc}$ menurut aturan $1/T$ (Bab 11.C)? Jawaban: di bawah $0,5$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan elemen hingga termal 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.A dan Bab 11.C. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi orde-1 tanpa tunda waktu untuk proses pemanas berpemanas jauh.</p>
</details>
<details><summary><h3>B. Penentuan frekuensi crossover fasa dan batas penguatan $K_{\text{maks}}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penentuan frekuensi crossover fasa dan batas penguatan $K_{\text{maks}}$ pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari tepat di mana fasa FOPDT menyentuh $-180^\circ$ untuk menetapkan penguatan proporsional maksimum stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan fasa: $-\arctan(10\omega) - 2\omega \cdot (180^\circ/\pi) = -180^\circ$</li>
    <li>Uji numerik/tabel beberapa nilai $\omega$</li>
    <li>Evaluasi magnitudo $|P(j\omega_{pc})|$ dan GM</li>
    <li>Perbandingan dengan penguatan aman (GM minimal 6 dB)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena waktu tunda membuat fasa turun sangat cepat, menentukan $\omega_{pc}$ secara langsung memastikan batas kestabilan diketahui tepat tanpa aproksimasi Padé.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji $\omega = 0,8$ rad/s: $-\arctan(8) - 1,6 \times 57,3^\circ \approx -82,87^\circ - 91,68^\circ = -174,55^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\omega = 0,85$ rad/s, fasa $-\arctan(8,5) - 1,7 \times 57,3^\circ \approx -83,29^\circ - 97,41^\circ = -180,70^\circ$, sehingga $\omega_{pc} \approx 0,84$ rad/s. Pada frekuensi itu $|P(j0,84)| = 2 / \sqrt{1 + 70,56} \approx 0,236$, sehingga $K_{p,\text{maks}} \approx 1 / 0,236 \approx 4,23$. Latihan: agar sistem memiliki $\text{GM} \ge 6$ dB ($2$ kali), berapa penguatan $K_p$ maksimum yang aman? Jawaban: sekitar $4,23 / 2 \approx 2,1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalaan Ziegler-Nichols penuh (Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6.D dan Bab 9.A. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $K_p$ di atas 4,23 dengan mengira plant orde-1 selalu stabil untuk semua penguatan.</p>
</details>
<details><summary><h3>C. Mengompensasi beban lambat dengan kontroler PI pada domain frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mengompensasi beban lambat dengan kontroler PI pada domain frekuensi pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan galat suhu tunak tanpa memotong terlalu banyak margin fasa dari plant berwaktu tunda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan zero PI ($1/T_i$) jauh di bawah $\omega_{gc}$</li>
    <li>Evaluasi rugi fasa PI di frekuensi crossover</li>
    <li>Pemeriksaan $M_s$ agar tidak melebihi $2,0$</li>
    <li>Evaluasi kestabilan saat waktu tunda bertambah +25%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontroler PI bekerja seperti kompensator lag ideal yang memberi penguatan tak hingga pada DC (galat suhu tunak = 0) sekaligus tetap mudah ditala pada Bode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk standar PI: $C(s) = K_p \big(1 + \frac{1}{T_i s}\big)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menetapkan $\omega_{gc} = 0,2$ rad/s dan $T_i = 15$ s (zero di $0,067$ rad/s) membuat kerugian fasa suku I hanya $-\arctan(0,067/0,2) \approx -18,4^\circ$. Latihan: bila tunda waktu nyata naik dari 2 s ke 2,5 s, berapa tambahan rugi fasa pada $\omega = 0,2$ rad/s? Jawaban: $0,2 \times 0,5 \times 57,3^\circ \approx 5,73^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma anti-windup (fokus Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kompensator lag Bab 13. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih waktu integral $T_i$ terlalu kecil sehingga menggerus habis margin fasa dan memicu osilasi suhu lambat.</p>
</details>
<details><summary><h3>D. Menjinakkan resonansi mekanis sempit dengan filter notch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menjinakkan resonansi mekanis sempit dengan filter notch pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan getaran struktural gantry pada 15 Hz tanpa menurunkan kecepatan gerak loop posisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi puncak resonansi tajam $+14$ dB pada $\omega_n = 94,25$ rad/s (15 Hz)</li>
    <li>Perancangan filter notch dengan $\zeta_z = 0,04$ dan $\zeta_p = 0,40$</li>
    <li>Perhitungan kedalaman takik $-20$ dB</li>
    <li>Pengecekan fasa residual pada frekuensi crossover $\omega_{gc} = 10$ rad/s</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menempatkan filter notch tepat di frekuensi getar struktural memungkinkan gain loop tetap tinggi di frekuensi rendah-menengah sekaligus meredam suara dan getaran rangka mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$N(s) = \frac{s^2 + 2(0,04)(94,25)s + 94,25^2}{s^2 + 2(0,40)(94,25)s + 94,25^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tepat di 15 Hz ($u = 1$), rasio magnitudo filter adalah $0,04 / 0,40 = 0,1$ ($-20$ dB), menurunkan puncak $+14$ dB menjadi $-6$ dB. Latihan: di frekuensi crossover 10 rad/s (hampir 1 dekade di bawah 94,25 rad/s), apakah filter notch merusak PM secara besar? Jawaban: tidak, rugi fasanya relatif kecil ($< 5^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain filter Butterworth digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 13.E pada plant mekanis nyata. Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kemungkinan bergesernya frekuensi resonansi saat berat benda kerja berubah.</p>
</details>
<details><summary><h3>E. Evaluasi ketahanan akhir ($M_s$, GM, PM, dan Delay Margin)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas evaluasi ketahanan akhir ($M_s$, GM, PM, dan Delay Margin) pada cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum seluruh metrik domain frekuensi dalam satu tabel verifikasi sebelum menyerahkan rancangan ke tahap produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek GM $\ge 6$ dB, PM $\ge 45^\circ$, $M_s \le 2,0$</li>
    <li>Cek Delay Margin $\tau_m$ terhadap batas jitter komunikasi</li>
    <li>Cek peredaman noise di atas 10x $\omega_{gc}$</li>
    <li>Dokumentasi kurva dan asumsi batas beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar evaluasi akhir memadukan seluruh indikator stabilitas relatif agar tidak ada titik lemah tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tidak ada metrik tunggal yang keluar batas aman. 2. Uji ulang pada kondisi beban minimum dan maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil evaluasi sistem termal setelah penyesuaian menunjukkan $\text{GM} = 9,2$ dB, $\text{PM} = 52^\circ$, $\tau_m = 4,5$ detik, dan $M_s = 1,45$ sehingga seluruhnya memenuhi batas aman. Latihan: jika Delay Margin hanya 0,3 s sementara sensor suhu diperbarui tiap 1 s, apakah desain aman? Jawaban: tidak aman, sistem perlu diperlambat agar $\tau_m$ jauh di atas waktu tunda sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji sertifikasi keselamatan termal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 2. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui desain hanya karena grafik respons undak terlihat bagus di satu nilai nominal.</p>
</details>
</details>
<details><summary><h2>Bab 16: Komputasi Domain Frekuensi dan Eksperimen Sweep</h2></summary>
<details><summary><h3>A. Pengukuran Bode eksperimental dengan swept-sine</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran Bode eksperimental dengan swept-sine pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pengujian respons frekuensi langsung pada mesin nyata tanpa mengetahui model fisik di awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyuntikan sinyal sinus amplitudo kecil pada beberapa titik frekuensi logaritmik</li>
    <li>Menunggu transien awal mereda sebelum mengukur amplitudo dan beda fasa</li>
    <li>Pencatatan rasio $A_{\text{out}}/A_{\text{in}}$ ke dB dan jeda waktu $\Delta t$ ke derajat</li>
    <li>Pencegahan saturasi aktuator dan resonansi destruktif saat uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode swept-sine mengukur langsung nilai aktual $G(j\omega_k)$ di beberapa titik frekuensi sehingga model matematis dapat dibangun atau diverifikasi di dunia nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beda fasa derajat dari jeda waktu puncak $\Delta t$: $\phi = -360^\circ \cdot f \cdot \Delta t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengujian sinus $f = 5$ Hz ($T = 200$ ms), keluaran tertinggal $\Delta t = 25$ ms dengan amplitudo $0,5$ kali masukan; maka $M = -6,02$ dB dan $\phi = -360^\circ \times 5 \times 0,025 = -45^\circ$. Latihan: mengapa amplitudo eksitasi harus dijaga kecil saat uji frekuensi? Jawaban: agar plant tetap beroperasi pada daerah linier (bebas saturasi dan gesekan besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis spektral chirp atau PRBS otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 1.A dengan pengujian fisik. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil data amplitudo tepat di siklus pertama saat respons transien belum hilang.</p>
</details>
<details><summary><h3>B. Menghitung titik Bode numerik dengan Python/NumPy sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung titik Bode numerik dengan Python/NumPy sederhana pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat vektor frekuensi logaritmik dan mengevaluasi $L(j\omega)$ langsung sebagai bilangan kompleks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkitan `w = np.logspace(-1, 3, 400)`</li>
    <li>Evaluasi `s = 1j * w` pada rumus fungsi alih</li>
    <li>Ekstraksi magnitudo dB dan fasa dengan `np.unwrap()`</li>
    <li>Deteksi otomatis $\omega_{gc}$, $\omega_{pc}$, GM, dan PM</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung $L(j\omega)$ menggunakan array bilangan kompleks di Python membebaskan insinyur dari kesalahan tangan dan langsung menangani fungsi alih ber-tunda waktu `np.exp(-s*T)`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>`mag_db = 20 * np.log10(np.abs(L))`; `phase = np.degrees(np.unwrap(np.angle(L)))`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi `np.unwrap()` mencegah lompatan semu dari $-180^\circ$ ke $+180^\circ$ pada kurva fasa sistem orde tinggi atau berwaktu tunda. Latihan: mengapa `np.logspace` lebih baik daripada `np.linspace` untuk diagram Bode? Jawaban: karena `np.logspace` menempatkan kepadatan titik merata di setiap dekade frekuensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan GUI plotting interaktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah verifikasi hitungan Bab 9 dan Bab 12-15. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memakai `np.unwrap()` sehingga grafik fasa melompat vertikal $360^\circ$.</p>
</details>
<details><summary><h3>C. Membaca data output penganalisis spektrum dan koherensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas membaca data output penganalisis spektrum dan koherensi pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu titik pengukuran Bode eksperimen dapat dipercaya berdasarkan tingkat koherensi sinyal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fungsi koherensi $\gamma^2(\omega) \in [0, 1]$</li>
    <li>Syarat praktis $\gamma^2 \ge 0,8$ agar titik frekuensi layak dipakai</li>
    <li>Penyebab koherensi rendah: noise eksternal besar atau perilaku non-linier</li>
    <li>Tindakan perbaikan: ulangi dengan rata-rata waktu lebih panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koherensi mengukur seberapa besar bagian sinyal keluaran yang benar-benar disebabkan secara linier oleh sinyal uji masukan pada frekuensi $\omega$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai $\gamma^2 \approx 1$ menandakan hubungan linier bersih; $\gamma^2 < 0,5$ menandakan titik data tercemar noise atau nonlinieritas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada titik $120$ rad/s koherensi turun ke $0,25$ akibat getaran mesin sebelah; titik tersebut sebaiknya dikeluarkan dari pencocokan kurva Bode. Latihan: apakah koherensi rendah berarti penguatan plant pasti nol? Jawaban: tidak, bisa berarti derau luar atau gesekan kering sedang mendominasi keluaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi Welch PSD lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi identifikasi eksperimen Bab 16.A. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa model orde tinggi mencocokkan titik frekuensi berkoherensi rendah.</p>
</details>
<details><summary><h3>D. Perbedaan pembacaan Bode kontinu $s = j\omega$ vs diskrit $z = e^{j\omega T_s}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perbedaan pembacaan Bode kontinu $s = j\omega$ vs diskrit $z = e^{j\omega T_s}$ pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan analisis kontinu cukup dan kapan efek pelipatan Nyquist pada $f_s/2$ wajib diperhatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberlakuan kontinu selama $\omega \ll \omega_s / 10$</li>
    <li>Batas atas sumbu frekuensi diskrit tepat di $\omega_N = \pi / T_s$ (frekuensi Nyquist)</li>
    <li>Perilaku simetri cermin respons frekuensi di atas $\omega_N$</li>
    <li>Munculnya penurunan fasa ekstra dekat batas Nyquist</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem kontrol digital, respons frekuensi tidak berlanjut hingga $\omega = \infty$ melainkan berhenti dan berulang secara periodik setiap kelipatan frekuensi sampling $\omega_s = 2\pi / T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi diskrit: $z = e^{j\omega T_s}$ untuk $0 \le \omega \le \pi / T_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem digital $f_s = 100$ Hz ($T_s = 0,01$ s), seluruh diagram Bode diskrit hanya unik hingga $50$ Hz ($\omega_N = 314,16$ rad/s). Latihan: kapan kita boleh mengabaikan perbedaan diskrit-kontinu dalam sketsa Bode awal? Jawaban: ketika laju sampling minimal 10-20 kali lebih cepat dari $\omega_{gc}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kontroler $z$-plane penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis ZOH Bab 4.E. Rujukan: Åström & Murray (2021), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar diagram Bode sistem kontrol digital melampaui frekuensi Nyquist $f_s/2$.</p>
</details>
<details><summary><h3>E. Menghindari jebakan salah skala dan satuan di perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghindari jebakan salah skala dan satuan di perangkat lunak pada cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan satuan rad/s vs Hz, dB amplitudo vs daya, dan tanda fasa negatif saat bertukar data antar alat ukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah grafik sumbu X memakai rad/s (MATLAB/Python control) atau Hz (osiloskop)</li>
    <li>Periksa apakah fasa dibungkus $(-180^\circ, +180^\circ]$ atau kontinu</li>
    <li>Periksa apakah plot menggambar $L(j\omega)$ atau $T(j\omega)$</li>
    <li>Sertakan satuan eksplisit pada setiap judul sumbu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering di proyek kolaboratif bukan kesalahan teori kalkulus, melainkan mencampur angka Hz dengan rad/s ($6,28\times$ salah skala!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi wajib: $\omega_{\text{rad/s}} = 2\pi f_{\text{Hz}}$; $f_{\text{Hz}} = \omega_{\text{rad/s}} / (2\pi)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan bandwidth target `10` (maksudnya 10 Hz) langsung ke fungsi alih dalam rad/s membuat sistem sebenarnya $6,28$ kali lebih lambat ($1,59$ Hz). Latihan: jika osiloskop menunjukkan crossover di `4 Hz`, berapa nilainya dalam rad/s? Jawaban: $2\pi \times 4 \approx 25,13$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman grafik matplotlib.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin kerja sebelum masuk ke analisis lanjutan dan evaluasi. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai $\omega_{gc}$ tanpa menyebutkan satuannya (rad/s atau Hz).</p>
</details>
</details>
<details><summary><h2>Bab 17: Jembatan Menuju Desain PID Praktis dan Evaluasi</h2></summary>
<details><summary><h3>A. Menerjemahkan spesifikasi Bode menjadi intuisi penalaan PID</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menerjemahkan spesifikasi Bode menjadi intuisi penalaan PID pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan keputusan menggeser kurva Bode secara visual dengan tindakan menaikkan atau menurunkan $K_p, K_i, K_d$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaikkan $K_p$: mengangkat seluruh kurva magnitudo ke atas</li>
    <li>Memperkecil $T_i$ (menaikkan $K_i$): mengangkat ujung kiri kurva tetapi menggerus fasa dekat crossover</li>
    <li>Memperbesar $T_d$ (menaikkan $K_d$): menambah fasa positif dan menaikkan sisi kanan</li>
    <li>Menambahkan filter $N$: mengembalikan roll-off frekuensi tinggi agar aman dari noise</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memahami efek Bode dari $K_p, K_i,$ dan $K_d$ menghilangkan kebiasaan menebak angka secara acak saat menala kontroler PID di mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontroler PID dengan filter derivatif: $C(s) = K_p + \frac{K_i}{s} + \frac{K_d s}{1 + s/\omega_f}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika mesin merespons lambat namun sudah sangat stabil tanpa overshoot, menaikkan $K_p$ menggeser crossover ke kanan untuk memperlebar bandwidth. Bila kemudian mulai muncul osilasi, menambahkan $K_d$ mengangkat PM kembali. Latihan: bila respons sudah mantap dan cepat namun masih menyisakan selisih suhu tetap $2\,^\circ$C, parameter mana yang perlu dinaikkan? Jawaban: aksi integral ($K_i$, atau kecilkan $T_i$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur step-test penalaan lapangan (fokus utama Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Buku 73 ke Buku 74. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan $K_i$ untuk mempercepat respons transien padahal justru memperbesar overshoot dan memperburuk PM.</p>
</details>
<details><summary><h3>B. Diagnosis gejala lapangan menggunakan wawasan domain frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas diagnosis gejala lapangan menggunakan wawasan domain frekuensi pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali penyebab fisik masalah osilasi atau getaran langsung dari frekuensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Osilasi lambat ($<0,5$ Hz): biasanya PM kecil akibat $K_i$ terlalu besar atau tunda waktu</li>
    <li>Osilasi menengah ($1\text{--}10$ Hz): biasanya $K_p$ terlalu tinggi atau saturasi/backlash</li>
    <li>Dering cepat / bunyi mendesis ($>20$ Hz): biasanya noise sensor diperkuat oleh suku D</li>
    <li>Pemanasan motor saat diam: bandwidth terlalu tinggi atau tidak ada deadband</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengamati frekuensi osilasi langsung menunjuk wilayah diagram Bode tempat masalah bersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur periode osilasi $T_{\text{osc}}$ di grafik data. 2. Hitung frekuensi $\omega_{\text{osc}} = 2\pi / T_{\text{osc}}$. 3. Periksa margin fasa atau resonansi di sekitar $\omega_{\text{osc}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: osilasi lembut dengan periode 20 detik ($0,05$ Hz) pada kendali level tangki menandakan masalah fasa frekuensi rendah akibat $T_i$ terlalu kecil, bukan noise sensor. Latihan: bila aktuator mendesis kasar begitu suku D diaktifkan, apa perbaikan pertama yang tepat? Jawaban: tambahkan/kecilkan frekuensi cutoff filter derivatif ($\omega_f$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosa keausan mekanis bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan noise Bab 5.D dan Bab 13.E. Rujukan: Åström & Murray (2021), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan aksi D atau menurunkan $K_p$ secara drastis tanpa mengukur apakah penyebabnya noise frekuensi tinggi atau resonansi sempit.</p>
</details>
<details><summary><h3>C. Bank soal evaluasi Bode dan konversi bentuk standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bank soal evaluasi Bode dan konversi bentuk standar pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan menormalkan fungsi alih, menghitung dB, kemiringan akhir, dan nilai sudut fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi $G(s) = \frac{15(s+4)}{s(s+3)(s+10)}$ ke bentuk Bode</li>
    <li>Perhitungan magnitudo dalam dB dan kemiringan akhir</li>
    <li>Evaluasi fasa eksak pada $\omega = 3$ rad/s</li>
    <li>Identifikasi rasio redaman dari puncak resonansi $+8$ dB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi Bab 17.C memakai angka baru yang berbeda dari contoh Bab 1 hingga Bab 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan semua konstanta dari $(s + a)$ menjadi $a(1 + s/a)$. 2. Jumlahkan dB setiap faktor. 3. Hitung fasa dengan `arctan`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: berapa konstanta penguatan awal $K$ bentuk Bode untuk $G(s) = \frac{15(s+4)}{s(s+3)(s+10)}$? Jawaban: $K = (15 \times 4)/(3 \times 10) = 60 / 30 = 2$ ($+6,02$ dB), dengan kemiringan akhir $-20(3 - 1) = -40$ dB/dekade.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 1-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 1 hingga Bab 3. Rujukan: Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung penguatan $K$ karena lupa mengeluarkan angka konstanta di pembilang maupun penyebut.</p>
</details>
<details><summary><h3>D. Bank soal evaluasi Nyquist, GM, PM, dan Delay Margin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bank soal evaluasi Nyquist, GM, PM, dan Delay Margin pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji penerapan prinsip argumen $Z = N + P$, batas penguatan $K_{\text{maks}}$, GM, PM, dan Delay Margin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan $Z$ dari nilai $P$ dan jumlah kelilingan $N$</li>
    <li>Perhitungan GM (dB) dari titik potong sumbu riil negatif $-0,125$</li>
    <li>Perhitungan Delay Margin untuk $\omega_{gc} = 25$ rad/s dan $\text{PM} = 40^\circ$</li>
    <li>Evaluasi kestabilan plant $P = 2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi menguji ketelitian tanda positif/negatif $N$ dan satuan radian pada Delay Margin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $Z = N + P$, $\text{GM}_{\text{dB}} = -20\log_{10}|L(\omega_{pc})|$, dan $\tau_m = \text{PM}_{\text{rad}}/\omega_{gc}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: pada plant stabil ($P = 0$), kurva Nyquist memotong sumbu riil negatif hanya di $-0,125$. Berapa GM dalam kali dan dB? Jawaban: $1/0,125 = 8$ kali atau $+18,06$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 7-9.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 7 hingga Bab 9. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda positif/negatif arah kelilingan CW vs CCW.</p>
</details>
<details><summary><h3>E. Daftar periksa akhir sebelum menerapkan desain frekuensi ke plant</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa akhir sebelum menerapkan desain frekuensi ke plant pada cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan daftar verifikasi akhir untuk memastikan rancangan frekuensi aman dijalankan pada mesin fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $P$ (apakah plant awal stabil atau tak stabil)</li>
    <li>Konfirmasi $\text{GM} \ge 6$ dB, $\text{PM} \in [45^\circ, 60^\circ]$, $M_s \le 2,0$</li>
    <li>Konfirmasi rugi fasa ZOH sampling dan batas saturasi aktuator</li>
    <li>Verifikasi perilaku noise pada frekuensi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memastikan seluruh prinsip teori frekuensi telah diterjemahkan menjadi batasan operasi fisik yang aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa polaritas umpan balik. 2. Pastikan seluruh margin lolos pada beban ekstrem. 3. Uji langkah kecil lebih dulu sebelum skala penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sebuah desain digital 20 Hz ($T_s = 0,05$ s) memiliki $\omega_{gc} = 15$ rad/s dan PM kontinu $45^\circ$. Apakah aman dijalankan? Jawaban: tidak aman, karena rugi fasa ZOH saja mencapai $15 \times 0,025 \times 57,3^\circ \approx 21,5^\circ$, memangkas PM menjadi tinggal $\sim 23,5^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi RTOS/firmware (Buku 61 dan 63).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 73 dan mengantar ke Buku 74 (PID Praktis). Rujukan: Åström & Murray (2021), Bab 10-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perhitungan analog kontinu otomatis valid tanpa mengecek rugi fasa sampling digital.</p>
</details>
</details>
<details><summary><h2>Bab 18: Latihan Lanjutan Kompensator, Resonansi, dan Evaluasi Akhir</h2></summary>
<details><summary><h3>A. Latihan kompensator lead untuk meningkatkan bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan kompensator lead untuk meningkatkan bandwidth pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penentuan nilai $\alpha$ dan $\omega_m$ ketika tambahan fasa yang diminta adalah $35^\circ$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai $\alpha = (1+\sin 35^\circ)/(1-\sin 35^\circ)$</li>
    <li>Hitung penguatan di frekuensi tengah $10\log_{10}(\alpha)$ dB</li>
    <li>Hitung kenaikan penguatan frekuensi tinggi $20\log_{10}(\alpha)$ dB</li>
    <li>Evaluasi batas kepekaan noise sensor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mandiri ini memperkuat kecekatan menghitung parameter lead tanpa bergantung penuh pada perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $\sin 35^\circ \approx 0,5736$ dan $\alpha = (1+\sin\phi_m)/(1-\sin\phi_m)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: untuk tambahan fasa maksimum $35^\circ$, berapa nilai $\alpha$ dan kenaikan penguatan di $\omega_m$? Jawaban: $\alpha = 1,5736 / 0,4264 \approx 3,69$; di titik $\omega_m$ penguatan naik $10\log_{10}(3,69) \approx +5,67$ dB.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 12. Rujukan: Ogata (2010), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $20\log_{10}(\alpha)$ untuk mencari titik penempatan $\omega_m$ (seharusnya $10\log_{10}(\alpha)$).</p>
</details>
<details><summary><h3>B. Latihan kompensator lag untuk menekan galat tunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan kompensator lag untuk menekan galat tunak pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penentuan faktor atenuasi $\beta$ dan lokasi zero $\omega_z$ agar kerugian fasa tetap kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $\beta$ untuk atenuasi $-14$ dB di crossover baru</li>
    <li>Tentukan lokasi zero $\omega_z = 0,1\,\omega_{gc}'$</li>
    <li>Hitung lokasi pole $\omega_p = \omega_z / \beta$</li>
    <li>Verifikasi rugi fasa aktual di $\omega_{gc}'$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan $\omega_z$ satu dekade di bawah $\omega_{gc}'$ adalah kunci agar kompensator lag bekerja tenang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\beta = 10^{14/20} \approx 5,01$; $\phi_{\text{lag}}(\omega_{gc}') = -\arctan(0,1) \approx -5,7^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: bila $\omega_{gc}' = 5$ rad/s dan butuh atenuasi $14$ dB, di mana lokasi zero dan pole kompensator lag? Jawaban: $\omega_z = 0,5$ rad/s dan $\omega_p = 0,5 / 5,01 \approx 0,10$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 13. Rujukan: Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan $\omega_p$ lebih besar dari $\omega_z$ (menjadi lead, bukan lag).</p>
</details>
<details><summary><h3>C. Latihan evaluasi puncak sensitivitas $M_s$ dan $M_r$</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan evaluasi puncak sensitivitas $M_s$ dan $M_r$ pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan jarak terdekat kurva Nyquist ke titik $-1$ dengan batas bawah GM dan PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $M_s$ dari jarak minimum $s_m = 0,4$</li>
    <li>Tentukan batas bawah GM terjamin dari $M_s$</li>
    <li>Tentukan batas bawah PM terjamin dari $M_s$</li>
    <li>Bandingkan kelayakan terhadap standar industri ($M_s \le 2,0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi $M_s$ memberikan ukuran tunggal paling jujur terhadap ketahanan sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_s = 1/s_m$; $\text{GM} \ge M_s/(M_s-1)$; $\text{PM} \ge 2\arcsin(1/(2M_s))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: kurva Nyquist memiliki jarak terdekat $s_m = 0,4$ dari $-1$. Berapa nilai $M_s$ dan batas bawah GM terjamin? Jawaban: $M_s = 2,5$ ($+7,96$ dB, agak rapat); batas bawah $\text{GM} \ge 2,5/1,5 \approx 1,67$ ($+4,44$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 10. Rujukan: Åström & Murray (2021), Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $M_s = 2,5$ berarti sistem tidak stabil (sistem masih stabil namun margin ketahanannya tipis).</p>
</details>
<details><summary><h3>D. Latihan tunda waktu dan perkiraan batas bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan tunda waktu dan perkiraan batas bandwidth pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas atas kecepatan kontrol yang masih realistis untuk plant berwaktu tunda murni dan zero RHP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksir $\omega_{gc,\text{maks}}$ dari tunda pipa $T = 1,5$ s</li>
    <li>Taksir $\omega_{gc,\text{maks}}$ dari zero RHP di $s = +6$</li>
    <li>Hitung rugi fasa tambahan akibat sampling $T_s = 20$ ms pada $\omega_{gc} = 10$ rad/s</li>
    <li>Rekomendasikan langkah perbaikan fisik bila target terlalu cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung batas fundamental sejak awal mencegah waktu terbuang merancang kontroler yang secara fisik mustahil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\omega_{gc} \le 1/T$ dan $\omega_{gc} \le z/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sebuah proses memiliki zero RHP di $s = +6$ rad/s. Berapa perkiraan batas atas bandwidth lup tertutup yang masih aman? Jawaban: sekitar $6 / 2 = 3$ rad/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario baru dari Bab 4 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 4 dan Bab 11. Rujukan: Åström & Murray (2021), Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas fisik RHP zero saat menyusun spesifikasi kecepatan mesin.</p>
</details>
<details><summary><h3>E. Ringkasan peta konsep domain frekuensi Buku 73</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan peta konsep domain frekuensi Buku 73 pada cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum alur kerja utuh mulai dari model $G(s)$, sketsa Bode/Nyquist, pembacaan margin, hingga kompensator dan jembatan ke PID.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur 1: bentuk Bode -> plot magnitudo/fasa -> identifikasi tipe sistem</li>
    <li>Alur 2: plot Nyquist -> cek $Z = N + P$ -> pastikan $Z = 0$</li>
    <li>Alur 3: ukur GM, PM, $M_s$, dan Delay Margin -> bandingkan target</li>
    <li>Alur 4: pilih kompensator (lead/lag/lead-lag/notch) -> validasi ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta konsep menyatukan seluruh 18 bab menjadi satu prosedur rekayasa linier yang utuh dan siap dipakai langsung pada proyek sistem kendali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan baku: `Model -> Bentuk Bode -> Nyquist Z=N+P -> Margin GM/PM/Ms -> Kompensasi -> Validasi ZOH & Step`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh & latihan: sebutkan dua pemeriksaan wajib terakhir sebelum desain domain frekuensi boleh diuji pada perangkat keras nyata. Jawaban: verifikasi rugi fasa ZOH/sampling digital dan pemeriksaan batas saturasi sinyal kendali $u(t)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi C/firmware detail (Buku 61).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 73 menuju Buku 74 (PID Praktis). Rujukan: Ogata (2010), Bab 7; Åström & Murray (2021), Bab 10-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan $P$ dan saturasi aktuator sebelum menyalakan kontroler di mesin asli.</p>
</details>
</details>
