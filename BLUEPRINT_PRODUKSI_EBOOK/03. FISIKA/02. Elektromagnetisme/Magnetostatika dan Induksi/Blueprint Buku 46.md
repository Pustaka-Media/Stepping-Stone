<h1>Rangkaian Arus Bolak-Balik: RL, RC, dan Resonansi</h1>

**Identitas Buku**
- **Bidang:** 03. FISIKA
- **Cabang:** 02. Elektromagnetisme
- **Rumpun:** Magnetostatika dan Induksi
- **Nomor Buku:** Blueprint Buku 46
- **Level Pembaca:** Mahasiswa fisika/rekayasa tingkat dasar-menengah dan pembaca mandiri yang telah menguasai kalkulus dasar, fungsi trigonometri, serta dasar induksi dan induktansi
- **Prasyarat:** Induksi Faraday dan hukum Lenz (Buku 44) serta induktansi, energi medan magnet, dan transformator dasar (Buku 45)
- **Batas Cakupan:** Buku ini membahas resistor, induktor, dan kapasitor pada sumber arus bolak-balik (AC) sinusoidal; nilai rms dan tegangan puncak; reaktansi induktif dan kapasitif; impedansi kompleks dan diagram fasor; analisis rangkaian seri dan paralel RL, RC, serta RLC terpaksa; daya sesaat, daya rata-rata, faktor daya (cos phi), dan koreksi faktor daya; resonansi RLC seri dan paralel, faktor kualitas Q, dan lebar pita; filter frekuensi pasif (lolos rendah, lolos tinggi, lolos pita, tolak pita) dan plot Bode pengantar; serta aplikasi pada penala radio dan kualitas daya pengantar. Buku ini TIDAK membahas fisika gelombang elektromagnetik (milik rumpun Gelombang Elektromagnetik dan Radiasi di cabang ini), TIDAK membahas perancangan elektronika aktif dan penguat (Bidang 04 KELISTRIKAN), dan TIDAK membahas perancangan motor listrik DC penuh (cakupan Buku 47).

<h2>Daftar Bab Buku 46</h2>
<details>
<summary><h2>Bab 1: Sumber Arus Bolak-Balik Sinusoidal dan Nilai Efektif (RMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi tegangan dan arus bolak-balik sinusoidal, parameter frekuensi, fasa, serta nilai rata-rata dan RMS sebagai landasan seluruh buku.</p>
  <details>
  <summary><h3>A. Perbedaan Arus Searah (DC) dan Arus Bolak-Balik (AC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan polaritas konstan versus pembalikan periodik arus listrik dalam rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan sumber tegangan DC dan AC sinusoidal dari bentuk gelombang serta respon elemen dasar.</p>
  <h4>Poin bahasan</h4><p>Pengertian arus bolak-balik periodik; contoh sumber jala-jala 50 Hz dan 60 Hz; notasi huruf kecil untuk nilai sesaat ($v, i$) dan huruf kapital untuk amplitudo puncak ($V_0, I_0$) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan sesaat $v(t) = V_0\sin(\omega t)$ (V); tegangan puncak $V_0$ (V); frekuensi sudut $\omega = 2\pi f$ (rad/s) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$v(t) = V_0\sin(\omega t + \phi_v), \qquad T = \frac{1}{f} = \frac{2\pi}{\omega}$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jaringan listrik rumah tangga 50 Hz di Indonesia dan Eropa ($V_{\text{rms}} = 220-230\text{ V}$) memiliki $\omega = 100\pi\text{ rad/s}$ dan $V_0 \approx 311\text{ V}$ [S-2]. Latihan: Hitung periode $T$ untuk sinyal AC 60 Hz dan 1 kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan mekanis generator AC tiga fasa (cakupan Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan pengantar transformator dari Buku 45 menuju analisis rangkaian AC penuh.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai puncak $V_0$ dengan nilai efektif $V_{\text{rms}}$ saat menuliskan persamaan gelombang sinus.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi, Periode, dan Pergeseran Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti fisis sudut fasa awal dan perbedaan fasa antara dua gelombang sinusoidal berfrekuensi sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung selisih waktu dan sudut fasa (radian/derajat) antara dua sinyal AC sinkron.</p>
  <h4>Poin bahasan</h4><p>Konsep gelombang mendahului (leading) dan tertinggal (lagging); konversi waktu tunda $\Delta t$ menjadi beda fasa $\phi = \omega\Delta t$; batas kesamaan frekuensi [S-1], [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa $\phi$ (rad atau $^\circ$); selisih waktu antar-puncak $\Delta t$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\phi = 2\pi f \Delta t = \frac{360^\circ \Delta t}{T}$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 50 Hz ($T = 20\text{ ms}$), arus mencapai puncak $2{,}5\text{ ms}$ setelah tegangan, berarti arus tertinggal $45^\circ$ ($\pi/4\text{ rad}$). Latihan: Tentukan sudut fasa jika tunda waktunya $5{,}0\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan sudut fasa konstan hanya berlaku untuk dua sinyal dengan frekuensi yang identik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggambaran diagram fasor pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan 'mendahului' sebagai puncak yang berada di sebelah kanan sumbu waktu (sebenarnya puncak muncul lebih dulu atau lebih ke kiri).</p>
  </details>
  <details>
  <summary><h3>C. Nilai Rata-Rata dan Nilai Efektif (Root-Mean-Square)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan $V_{\text{rms}} = V_0/\sqrt{2}$ dari kesetaraan disipasi panas Joule pada resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung nilai RMS dan nilai rata-rata setengah siklus untuk gelombang sinusoidal.</p>
  <h4>Poin bahasan</h4><p>Mengapa nilai rata-rata satu siklus penuh sinus adalah nol; definisi integral RMS; bukti faktor $1/\sqrt{2} \approx 0{,}707$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai efektif $V_{\text{rms}}$ dan $I_{\text{rms}}$ (V, A).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T v^2(t)\,dt} = \frac{V_0}{\sqrt{2}}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tegangan puncak $170\text{ V}$ pada jala-jala AS 60 Hz setara dengan $V_{\text{rms}} \approx 120\text{ V}$ [S-2]. Latihan: Hitung $I_0$ jika amperemeter AC membaca $I_{\text{rms}} = 2{,}5\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Faktor $1/\sqrt{2}$ khusus untuk gelombang sinus murni; gelombang kotak simetris memiliki $V_{\text{rms}} = V_0$.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh rumus daya rata-rata di Bab 12 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan nilai RMS dengan $1{,}414$ untuk mencari nilai rata-rata setengah siklus (nilai rata-rata setengah siklus adalah $2V_0/\pi$).</p>
  </details>
  <details>
  <summary><h3>D. Nilai Puncak-ke-Puncak dan Faktor Bentuk Gelombang Non-Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perbandingan sederhana antara sinus, kotak, dan segitiga pada alat ukur osiloskop dan multimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan pembacaan $V_{\text{pp}}, V_0$, dan $V_{\text{rms}}$ untuk beberapa bentuk gelombang dasar.</p>
  <h4>Poin bahasan</h4><p>Definisi $V_{\text{pp}} = 2V_0$; faktor puncak (crest factor) $V_0/V_{\text{rms}}$; mengapa multimeter AC non-true-RMS keliru mengukur gelombang kotak/segitiga [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor puncak (crest factor) $= V_0/V_{\text{rms}}$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinus: $V_{\text{rms}} = V_0/\sqrt{2}$; segitiga simetris: $V_{\text{rms}} = V_0/\sqrt{3}$; kotak simetris: $V_{\text{rms}} = V_0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal segitiga beramplitudo $V_{\text{pp}} = 12\text{ V}$ ($V_0 = 6\text{ V}$) memiliki $V_{\text{rms}} = 6/\sqrt{3} \approx 3{,}46\text{ V}$. Latihan: Hitung faktor puncak gelombang segitiga tersebut ($\sqrt{3} \approx 1{,}73$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deret Fourier penuh dari sinyal periodik kompleks (disinggung singkat di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Membekali keterampilan pembacaan instrumen sebelum praktikum di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $V_{\text{rms}} = V_0/\sqrt{2}$ untuk gelombang kotak atau pulsa PWM.</p>
  </details>
  <details>
  <summary><h3>E. Frekuensi Sudut, Linear, dan Respon Elemen R Murni</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan perilaku acuan resistor murni ketika dihubungkan ke sumber AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa tegangan dan arus pada resistor murni selalu sefasa.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm sesaat $i(t) = v(t)/R$; amplitudo $I_0 = V_0/R$; ketidakbergantungan resistansi ideal $R$ terhadap frekuensi $\omega$ [S-2], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi ideal $R$ ($\Omega$); arus puncak $I_0 = V_0/R$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$v_R(t) = V_0\sin(\omega t) \implies i_R(t) = \frac{V_0}{R}\sin(\omega t), \qquad \phi = 0$$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Resistor $100\,\Omega$ pada sumber $v(t) = 20\sin(100\pi t)\text{ V}$ mengalirkan $i(t) = 0{,}20\sin(100\pi t)\text{ A}$ dengan daya rata-rata $2{,}0\text{ W}$ [S-6]. Latihan: Cek ulang apakah nilai $I_{\text{rms}}$ berubah bila frekuensi dinaikkan ke 10 kHz.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi dan kapasitansi parasit kaki resistor pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding sefasa sebelum memasuki induktor dan kapasitor di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus bolak-balik menghasilkan daya rata-rata nol pada resistor karena arusnya berubah arah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Elemen Reaktif Tunggal: Induktor dan Kapasitor di Sumber AC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan konsep reaktansi induktif $X_L$ dan reaktansi kapasitif $X_C$ serta beda fasa $90^\circ$ yang menjadi ciri khas keduanya.</p>
  <details>
  <summary><h3>A. Induktor Murni pada Sumber AC dan Reaktansi Induktif $X_L$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan tegangan mendahului arus $90^\circ$ serta sifat $X_L = \omega L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $i_L(t)$ dari $v_L(t) = V_0\sin(\omega t)$ dan menghitung reaktansi induktif $X_L$.</p>
  <h4>Poin bahasan</h4><p>Integrasi $v_L = L\,di/dt$; kemunculan pergeseran fasa $-\pi/2$ pada arus (tegangan mendahului arus $90^\circ$); definisi $X_L = \omega L = 2\pi f L$ [S-1], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Reaktansi induktif $X_L$ ($\Omega$); induktansi $L$ (H).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$X_L = \omega L = 2\pi f L, \qquad I_0 = \frac{V_0}{X_L}, \qquad i_L(t) = I_0\sin\left(\omega t - \frac{\pi}{2}\right)$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $L = 50\text{ mH}$ pada $f = 60\text{ Hz}$ memiliki $X_L \approx 18{,}85\,\Omega$; pada $f = 6\text{ kHz}$, $X_L \approx 1885\,\Omega$. Latihan: Hitung arus efektif bila dipasang tegangan $V_{\text{rms}} = 10\text{ V}$ pada kedua frekuensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan resistansi DC kawat $R_L$ (dibahas pada Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat induktor dari Buku 45 ke domain frekuensi sinus mantap.</p>
  <h4>Kesalahan umum</h4><p>Tertukar fasa antara induktor dan kapasitor (ingat ELI: tegangan $E$ mendahului arus $I$ pada induktor $L$).</p>
  </details>
  <details>
  <summary><h3>B. Kapasitor Murni pada Sumber AC dan Reaktansi Kapasitif $X_C$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan arus mendahului tegangan $90^\circ$ serta sifat $X_C = 1/(\omega C)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $i_C(t)$ dari $v_C(t) = V_0\sin(\omega t)$ dan menghitung reaktansi kapasitif $X_C$.</p>
  <h4>Poin bahasan</h4><p>Turunan $i_C = C\,dv_C/dt$; kemunculan pergeseran fasa $+\pi/2$ pada arus (arus mendahului tegangan $90^\circ$); definisi $X_C = 1/(\omega C)$ [S-1], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Reaktansi kapasitif $X_C$ ($\Omega$); kapasitansi $C$ (F).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$X_C = \frac{1}{\omega C} = \frac{1}{2\pi f C}, \qquad I_0 = \frac{V_0}{X_C}, \qquad i_C(t) = I_0\sin\left(\omega t + \frac{\pi}{2}\right)$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor $C = 10\,\mu\text{F}$ pada $f = 50\text{ Hz}$ memiliki $X_C \approx 318{,}3\,\Omega$; pada $f = 5\text{ kHz}$, $X_C \approx 3{,}18\,\Omega$. Latihan: Hitung arus puncak jika dipasang tegangan $V_0 = 15\text{ V}$ di $f = 1\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi seri ekivalen (ESR) dan arus bocor dielektrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan unsur kapasitif bagi rangkaian RC (Bab 6) dan resonansi RLC (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor memblokir seluruh arus AC; kapasitor hanya memblokir DC ($f = 0 \implies X_C \to \infty$).</p>
  </details>
  <details>
  <summary><h3>C. Asimtotik Frekuensi Ekstrem: DC ($f \to 0$) dan Frekuensi Tinggi ($f \to \infty$)</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi cepat untuk menebak perilaku rangkaian tanpa menghitung seluruh rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan status ekivalen induktor dan kapasitor (terbuka atau hubung singkat) pada batas $f \to 0$ dan $f \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Batas $f \to 0$: $L$ menjadi hubung singkat ($X_L \to 0$), $C$ menjadi terbuka ($X_C \to \infty$); batas $f \to \infty$: $L$ terbuka, $C$ hubung singkat [S-1], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi hubung singkat (short circuit, $|Z| \to 0$) dan rangkaian terbuka (open circuit, $|Z| \to \infty$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\lim_{\omega\to 0} X_L = 0, \quad \lim_{\omega\to\infty} X_L = \infty, \quad \lim_{\omega\to 0} X_C = \infty, \quad \lim_{\omega\to\infty} X_C = 0$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jelaskan mengapa kapasitor seri dipakai untuk memblokir offset DC sekaligus meloloskan sinyal audio. Latihan: Prediksi perilaku arus pada induktor paralel di frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi RF sangat tinggi (GHz), model komponen ideal gagal akibat efek parasit.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci intuisi perancangan filter frekuensi rendah, tinggi, dan lolos pita pada Bab 15-16.</p>
  <h4>Kesalahan umum</h4><p>Menukar perilaku frekuensi rendah dan tinggi antara induktor dan kapasitor.</p>
  </details>
  <details>
  <summary><h3>D. Daya Sesaat dan Daya Rata-Rata Nol pada Elemen Reaktif Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara matematis bahwa induktor dan kapasitor ideal hanya menyimpan dan mengembalikan energi tanpa membuang panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa $P_{\text{avg}} = 0$ pada induktor maupun kapasitor murni.</p>
  <h4>Poin bahasan</h4><p>Perkalian $v(t)i(t)$ dengan beda fasa $\pm 90^\circ$ menghasilkan identitas $\sin(2\omega t)$; rata-rata satu siklus penuh bernilai nol [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya sesaat $p(t) = v(t)i(t)$ (W); daya reaktif puncak $Q = V_{\text{rms}} I_{\text{rms}}$ (VAR).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$p_L(t) = V_0 I_0 \sin(\omega t)\cos(\omega t) = \frac{V_0 I_0}{2}\sin(2\omega t) \implies P_{\text{avg}} = 0$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kapasitor menarik arus $2\text{ A}_{\text{rms}}$ dari sumber $220\text{ V}_{\text{rms}}$; daya semunya $440\text{ VA}$, namun daya aktif terdisipasinya tetap $0\text{ W}$. Latihan: Tunjukkan bahwa frekuensi osilasi energi sesaat adalah $2f$.</p>
  <h4>Batas Cakupan</h4><p>Komponen nyata tetap memiliki rugi panas kecil akibat $R_{\text{kawat}}$ dan ESR.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konsep daya reaktif dan faktor daya di Bab 12-13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap reaktansi $X_L$ atau $X_C$ mendisipasikan panas $I^2 X_L$ seperti resistor.</p>
  </details>
  <details>
  <summary><h3>E. Konsep Susceptansi ($B$) dan Reaktansi Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kebalikan reaktansi untuk menyederhanakan analisis cabang paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung susceptansi induktif $B_L$ dan kapasitif $B_C$ dalam satuan siemens (S).</p>
  <h4>Poin bahasan</h4><p>Definisi admitansi murni reaktif; satuan siemens ($\Omega^{-1}$); tanda berlawanan antara $B_L$ dan $B_C$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Susceptansi $B$ (siemens, S); reaktansi induktif $X_L$ dan kapasitif $X_C$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$B_L = -\frac{1}{\omega L}, \qquad B_C = +\omega C$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $C = 10\,\mu\text{F}$ pada $\omega = 1000\text{ rad/s}$, $B_C = 0{,}01\text{ S}$ ($10\text{ mS}$). Latihan: Bandingkan $B_L$ dari induktor $0{,}1\text{ H}$ pada frekuensi sudut yang sama.</p>
  <h4>Batas Cakupan</h4><p>Analisis admitansi kompleks penuh dibahas pada Bab 4 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mempermudah penurunan resonansi paralel di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan susceptansi induktif dan kapasitif dengan tanda yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Perbandingan R, L, dan C di Sumber AC</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hubungan amplitudo, sudut fasa, daya rata-rata, dan ketergantungan frekuensi dalam satu tabel konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan ketiga elemen pasif dasar secara utuh sebelum dirangkai bersama.</p>
  <h4>Poin bahasan</h4><p>Sintesis amplitudo $V_0/I_0$; sudut fasa ($0, +90^\circ, -90^\circ$); daya rata-rata ($V_{\text{rms}} I_{\text{rms}}, 0, 0$); perilaku terhadap $f$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi umum masing-masing elemen: $R$, $j\omega L$, dan $1/(j\omega C)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan cepat: $v_R \parallel i$, $v_L \perp_+ i$, $v_C \perp_- i$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 1 kHz, tentukan elemen mana yang memiliki magnitudo hambatan AC paling kecil di antara $R = 100\,\Omega$, $L = 10\text{ mH}$, dan $C = 1\,\mu\text{F}$. Latihan: Pada frekuensi berapakah $X_L = X_C$?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk elemen linier, pasif, dan invarian waktu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka representasi grafis fasor di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $R + X_L + X_C$ secara skalar aljabar alih-alih penjumlahan vektor/fasor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Diagram Fasor dan Aljabar Vektor Sinusoidal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun representasi visual vektor berputar (fasor) agar penjumlahan sinyal AC berbeda fasa dapat dilakukan secara geometris tanpa identitas trigonometri rumit.</p>
  <details>
  <summary><h3>A. Definisi Fasor dan Proyeksi Sumbu Vertikal/Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi sinusoidal berfrekuensi sama ke vektor diam dalam bidang kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengubah fungsi waktu $v(t) = V_0\sin(\omega t + \phi)$ menjadi fasor polar dan menggambarkannya pada diagram fasor.</p>
  <h4>Poin bahasan</h4><p>Konsep vektor berputar dengan kecepatan sudut $\omega$; pemilihan kerangka referensi diam (snapshot $t = 0$); konvensi panjang vektor ($V_0$ vs $V_{\text{rms}}$) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor tegangan $\mathbf{V} = V_m \angle \phi_v$ (atau $V_{\text{rms}} \angle \phi_v$) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$v(t) = \operatorname{Im}\left\{V_0 e^{j(\omega t + \phi)}\right\} \longleftrightarrow \mathbf{V} = V_0 e^{j\phi} = V_0\angle\phi$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubahlah $v(t) = 10\sin(100t + 30^\circ)\text{ V}$ menjadi fasor puncak $10\angle 30^\circ\text{ V}$ atau fasor RMS $7{,}07\angle 30^\circ\text{ V}$. Latihan: Nyatakan kembali fasor $5\angle -60^\circ\text{ A}$ ke dalam domain waktu pada $f = 50\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Metode fasor hanya sah untuk kondisi mantap sinusoidal pada satu frekuensi tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa utama mulai Bab 3 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan fasor dari dua sinyal yang memiliki frekuensi berbeda ($f_1 \ne f_2$).</p>
  </details>
  <details>
  <summary><h3>B. Fasor Arus dan Tegangan untuk R, L, dan C</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan perbedaan fasa $0^\circ$ dan $\pm 90^\circ$ menjadi arah vektor tegak lurus di bidang fasor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambarkan diagram fasor individu untuk resistor, induktor, dan kapasitor dengan referensi arus $\mathbf{I}$ horizontal.</p>
  <h4>Poin bahasan</h4><p>$\mathbf{V}_R$ sejajar $\mathbf{I}$; $\mathbf{V}_L$ mengarah ke $+90^\circ$ ($+j$); $\mathbf{V}_C$ mengarah ke $-90^\circ$ ($-j$) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Operator rotasi $j = \sqrt{-1} = 1\angle 90^\circ$ (di fisika sering juga dipakai $i$, namun $j$ dipilih agar tidak rancu dengan arus listrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{V}_R = R\mathbf{I}, \qquad \mathbf{V}_L = j\omega L\mathbf{I}, \qquad \mathbf{V}_C = \frac{1}{j\omega C}\mathbf{I} = -jX_C\mathbf{I}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\mathbf{I} = 2\angle 0^\circ\text{ A}$, $R = 3\,\Omega$, $X_L = 5\,\Omega$, $X_C = 1\,\Omega$, gambarkan $\mathbf{V}_R = 6\angle 0^\circ$, $\mathbf{V}_L = 10\angle 90^\circ$, dan $\mathbf{V}_C = 2\angle -90^\circ\text{ V}$. Latihan: Tentukan hasil penjumlahan $\mathbf{V}_L + \mathbf{V}_C$ ($8\angle 90^\circ\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvensi sumbu putar searah jarum jam.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penerapan hukum Kirchhoff pada rangkaian AC di Bab 5 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggambar $\mathbf{V}_L$ dan $\mathbf{V}_C$ saling menjumlah searah alih-alih berlawanan $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Penjumlahan dan Pengurangan Fasor Secara Geometris</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan jajargenjang dan teorema Pythagoras untuk menghitung tegangan atau arus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjumlahkan dua atau lebih tegangan sinusoidal berbeda fasa melalui metode komponen persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi komponen real (sejajar referensi) dan imajiner (tegak lurus referensi); perhitungan magnitudo dan sudut $\arctan(\text{Im}/\text{Re})$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Bagian real $V_x = V\cos\phi$; bagian imajiner $V_y = V\sin\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_{\text{tot}} = \sqrt{(\sum V_x)^2 + (\sum V_y)^2}, \qquad \phi_{\text{tot}} = \operatorname{atan2}\left(\sum V_y, \sum V_x\right)$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh 3B, $\mathbf{V}_{\text{tot}} = 6 + j(10 - 2) = 6 + j8 = 10\angle 53{,}1^\circ\text{ V}$. Latihan: Hitung magnitudo dan sudut untuk $v_1 = 4\sin(\omega t)$ dan $v_2 = 3\sin(\omega t - 90^\circ)$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan konfirmasi kuadran sudut saat $V_x < 0$ agar hasil $\arctan$ tidak meleset $180^\circ$.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi segitiga impedansi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan langsung $6 + 10 + 2 = 18\text{ V}$ alih-alih $10\text{ V}$ (penjumlahan vektor).</p>
  </details>
  <details>
  <summary><h3>D. Hukum Kirchhoff dalam Bentuk Fasor (KVL dan KCL)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa hukum Kirchhoff tetap berlaku eksak apabila seluruh tegangan dan arus ditulis sebagai fasor kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan $\sum \mathbf{V}_k = 0$ dan $\sum \mathbf{I}_k = 0$ pada simpul dan loop AC.</p>
  <h4>Poin bahasan</h4><p>KVL fasor untuk rangkaian seri; KCL fasor untuk rangkaian paralel; konsistensi fasa dan referensi [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor cabang $\mathbf{V}_k, \mathbf{I}_k$ pada frekuensi sudut $\omega$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\sum_{\text{loop}} \mathbf{V}_k = 0, \qquad \sum_{\text{simpul}} \mathbf{I}_k = 0$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian seri dengan sumber $10\text{ V}_{\text{rms}}$, tegangan resistor $6\text{ V}_{\text{rms}}$ dan tegangan induktor $8\text{ V}_{\text{rms}}$ tetap memenuhi KVL fasor karena $\sqrt{6^2 + 8^2} = 10\text{ V}$. Latihan: Jelaskan mengapa pembacaan voltmeter AC pada tiap komponen dapat berjumlah lebih besar dari tegangan sumber.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kondisi transien saat sakelar baru ditutup.</p>
  <h4>Keterkaitan</h4><p>Mengatasi kebingungan eksperimental ketika $V_R + V_L > V_{\text{sumber}}$ di laboratorium (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan $V_R = 6\text{ V}$ dan $V_L = 8\text{ V}$ dari sumber $10\text{ V}$ adalah kesalahan kalibrasi multimeter.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Referensi Fasor untuk Seri vs Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan strategi praktis agar gambar diagram fasor selalu ringkas dan intuitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih arus $\mathbf{I}$ sebagai referensi untuk rangkaian seri dan tegangan $\mathbf{V}$ sebagai referensi untuk rangkaian paralel.</p>
  <h4>Poin bahasan</h4><p>Rangkaian seri memiliki arus bersama; rangkaian paralel memiliki tegangan bersama; kemudahan menentukan arah sudut total [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor referensi ditetapkan bersudut $0^\circ$ di sumbu horizontal positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri: $\mathbf{I} = I\angle 0^\circ$; paralel: $\mathbf{V} = V\angle 0^\circ$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian RLC paralel, $\mathbf{I}_R$ di $0^\circ$, $\mathbf{I}_C$ di $+90^\circ$, dan $\mathbf{I}_L$ di $-90^\circ$, berkebalikan posisi vertikal dengan tegangan seri. Latihan: Gambarkan kedua diagram berdampingan.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian campuran seri-paralel memerlukan penyederhanaan impedansi kompleks (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang kali pada Bab 5-11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus sebagai referensi di rangkaian paralel sehingga harus menghitung sudut berbeda pada setiap cabang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Impedansi Kompleks, Admitansi, dan Segitiga Impedansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode aljabar bilangan kompleks yang membuat hukum Ohm dan aturan seri-paralel berlaku seragam di dunia AC.</p>
  <details>
  <summary><h3>A. Definisi Impedansi Kompleks $Z = R + jX$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan resistansi nyata dan reaktansi imajiner ke dalam satu besaran kompleks bersatuan ohm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyatakan impedansi $Z$ dalam bentuk kartesius ($R + jX$) maupun polar ($|Z|\angle\phi$).</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm fasor $\mathbf{V} = \mathbf{Z}\mathbf{I}$; magnitudo $|Z| = \sqrt{R^2 + X^2}$; sudut fasa $\phi = \arctan(X/R)$ [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi kompleks $\mathbf{Z}$ ($\Omega$); bagian real $R$ (resistansi); bagian imajiner $X = X_L - X_C$ (reaktansi netto).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{Z} = R + j(X_L - X_C) = |Z|\angle\phi, \qquad |Z| = \sqrt{R^2 + X^2}, \qquad \tan\phi = \frac{X}{R}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $R = 30\,\Omega$, $X_L = 80\,\Omega$, dan $X_C = 40\,\Omega$, maka $\mathbf{Z} = 30 + j40 = 50\angle 53{,}1^\circ\,\Omega$. Latihan: Ubah $\mathbf{Z} = 100\angle -36{,}9^\circ\,\Omega$ ke bentuk kartesius.</p>
  <h4>Batas Cakupan</h4><p>Bilangan kompleks adalah alat bantu matematis linier; besaran fisik terukur tetaplah magnitudo $|Z|$ dan beda fasa $\phi$.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung komputasi seluruh Bab 5 sampai Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $j$ sebagai bagian dari magnitudo $|Z|$ atau salah tanda pada $-jX_C$.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga Impedansi dan Klasifikasi Beban Induktif vs Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan hubungan geometris $R, X, |Z|$, dan sudut $\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi sifat beban (resistif, induktif, atau kapasitif) dari tanda $X$ dan sudut $\phi$.</p>
  <h4>Poin bahasan</h4><p>Segitiga siku-siku dengan alas $R$, tinggi $X_L - X_C$, sisi miring $|Z|$; syarat beban induktif ($X_L > X_C, \phi > 0$) dan kapasitif ($X_C > X_L, \phi < 0$) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut impedansi $\phi = \phi_v - \phi_i$ (positif untuk induktif, negatif untuk kapasitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R = |Z|\cos\phi, \qquad X = |Z|\sin\phi$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah motor kecil berimpedansi $10\angle 60^\circ\,\Omega$ bersifat induktif dengan $R = 5\,\Omega$ dan $X_L = 8{,}66\,\Omega$. Latihan: Gambarkan segitiga impedansi untuk beban $R = 10\,\Omega$ dan $X_C = 10\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk elemen pasif ($R \ge 0$, sehingga $-90^\circ \le \phi \le +90^\circ$).</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan sejajar segitiga daya pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sudut $\phi$ negatif pada beban induktif.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Impedansi Seri dan Paralel</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kesamaan struktural antara reduksi jaringan DC dan jaringan AC kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mereduksi kombinasi seri, paralel, dan campuran dari impedansi kompleks.</p>
  <h4>Poin bahasan</h4><p>Impedansi seri dijumlahkan langsung $\mathbf{Z}_{\text{eq}} = \sum \mathbf{Z}_k$; impedansi paralel memakai kebalikan $1/\mathbf{Z}_{\text{eq}} = \sum 1/\mathbf{Z}_k$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi ekivalen $\mathbf{Z}_{\text{eq}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{Z}_{\text{seri}} = \mathbf{Z}_1 + \mathbf{Z}_2, \qquad \mathbf{Z}_{\text{par}} = \frac{\mathbf{Z}_1 \mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung impedansi paralel antara $R = 10\,\Omega$ dan $X_C = 10\,\Omega$ ($\mathbf{Z}_2 = -j10$): $\mathbf{Z}_{\text{par}} = 5 - j5 = 7{,}07\angle -45^\circ\,\Omega$. Latihan: Hitung ulang jika $X_C$ diganti $X_L = 10\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi bintang-segitiga ($Y-\Delta$) kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan jaringan filter dan rangkaian tangki paralel pada Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung paralel menggunakan magnitudo $|Z_1||Z_2|/(|Z_1|+|Z_2|)$ tanpa mempertahankan bagian real dan imajiner.</p>
  </details>
  <details>
  <summary><h3>D. Admitansi Kompleks $Y = G + jB$</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kebalikan impedansi yang sangat efektif pada analisis rangkaian paralel banyak cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi antara $\mathbf{Z}$ dan $\mathbf{Y}$ serta menghitung konduktansi $G$ dan susceptansi $B$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathbf{Y} = 1/\mathbf{Z} = G + jB$; penjumlahan langsung pada cabang paralel $\mathbf{Y}_{\text{tot}} = \sum \mathbf{Y}_k$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Admitansi $\mathbf{Y}$ (S); konduktansi $G = R/(R^2 + X^2)$ (S); susceptansi $B = -X/(R^2 + X^2)$ (S).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{Y} = \frac{1}{R + jX} = \frac{R - jX}{R^2 + X^2} = G + jB$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\mathbf{Z} = 3 + j4\,\Omega$, diperoleh $\mathbf{Y} = (3 - j4)/25 = 0{,}12 - j0{,}16\text{ S}$. Latihan: Tunjukkan bahwa $G \ne 1/R$ apabila $X \ne 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian linier pasif.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk menghitung resonansi paralel nyata di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira $G = 1/R$ dan $B = 1/X$ pada beban seri $R + jX$.</p>
  </details>
  <details>
  <summary><h3>E. Pembagi Tegangan dan Pembagi Arus Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum pembagi tegangan/arus DC ke bentuk kompleks untuk menghitung fungsi alih filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan aturan pembagi tegangan AC kompleks untuk menentukan tegangan keluaran pada elemen tertentu.</p>
  <h4>Poin bahasan</h4><p>Rumus $\mathbf{V}_k = \mathbf{V}_{\text{in}} \mathbf{Z}_k / (\mathbf{Z}_1 + \mathbf{Z}_2)$; pembagi arus $\mathbf{I}_1 = \mathbf{I}_{\text{in}} \mathbf{Z}_2 / (\mathbf{Z}_1 + \mathbf{Z}_2)$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan kompleks (fungsi alih) $\mathbf{H}(j\omega) = \mathbf{V}_{\text{out}}/\mathbf{V}_{\text{in}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{V}_2 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\mathbf{V}_{\text{in}}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembagi $R = 1\text{ k}\Omega$ dan $X_C = 1\text{ k}\Omega$ menghasilkan $|\mathbf{V}_C/\mathbf{V}_{\text{in}}| = 1/\sqrt{2} \approx 0{,}707$ dengan pergeseran fasa $-45^\circ$. Latihan: Hitung magnitudo tegangan di atas resistor pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban luar pada terminal keluaran berimpedansi tak berhingga (tidak membebani).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk menurunkan kurva Bode filter RC dan RL pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan penjumlahan skalar $R + X_C$ alih-alih magnitudo vektor $\sqrt{R^2 + X_C^2}$.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Dimensi dan Cek Cepat Nilai Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan aritmetika polar-kartesius dengan prosedur pengecekan kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memvalidasi perhitungan impedansi dengan uji batas sudut ($\pm 90^\circ$) dan batas $|Z| \ge R$.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan wajib $|Z| \ge R$ dan $|Z| \ge |X|$ pada seri; $|Z_{\text{par}}| \le \min(|Z_1|, |Z_2|)$ jika sudut berseberangan kecil; pengecekan ulang perkalian $\mathbf{Z}\mathbf{Y} = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi aljabar dan fisis impedansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib: $\text{Re}(\mathbf{Z}) \ge 0$ untuk setiap jaringan pasif [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hasil perhitungan rangkaian seri menghasilkan $R = 10\,\Omega$, $X = 5\,\Omega$, namun $|Z| = 8\,\Omega$, dipastikan salah hitung. Latihan: Periksa konsistensi $\mathbf{Z} = 6 - j8$ dan $\mathbf{Y} = 0{,}06 + j0{,}08$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian sifat positif-real untuk sintesis jaringan aktif.</p>
  <h4>Keterkaitan</h4><p>Disiplin perhitungan sebelum masuk ke studi kasus RL/RC/RLC Bab 5-11.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan kuadran sudut saat memakai kalkulator untuk $\arctan(y/x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rangkaian AC RL Seri dan Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis respon frekuensi, impedansi, beda fasa, serta sifat penyaringan pada pasangan resistor-induktor.</p>
  <details>
  <summary><h3>A. Impedansi dan Sudut Fasa Rangkaian RL Seri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung magnitudo arus dan keterlambatan fasa arus terhadap tegangan sumber pada rangkaian RL seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan $|Z|, \phi, I_{\text{rms}}, V_R$, dan $V_L$ untuk rangkaian RL seri.</p>
  <h4>Poin bahasan</h4><p>Penggabungan $\mathbf{Z} = R + j\omega L$; $|Z| = \sqrt{R^2 + (\omega L)^2}$; $\tan\phi = \omega L/R$ (tegangan mendahului arus) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi potong (corner frequency) RL: $f_c = R/(2\pi L)$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$|Z| = \sqrt{R^2 + (\omega L)^2}, \qquad \phi = \arctan\left(\frac{\omega L}{R}\right), \qquad \omega_c = \frac{R}{L}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $L = 0{,}1\text{ H}$ dan $R = 31{,}4\,\Omega$ pada $f = 50\text{ Hz}$ memiliki $X_L = 31{,}4\,\Omega$, sehingga $|Z| \approx 44{,}4\,\Omega$ dan $\phi = 45^\circ$. Latihan: Hitung arus jika $V_{\text{rms}} = 100\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas transien sakelar $I(t) = I_0(1 - e^{-t/\tau_L})$ (telah dibahas tuntas pada Buku 45).</p>
  <h4>Keterkaitan</h4><p>Memodelkan induktor nyata beresistansi kawat $R_L$ pada frekuensi AC.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sudut $\phi = \arctan(R/\omega L)$ (terbalik dari $\omega L/R$).</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Tegangan $V_R, V_L$ terhadap Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran peran tegangan jatuh dari resistor ke induktor saat frekuensi meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memplot secara kualitatif $V_R(f)$ dan $V_L(f)$ pada tegangan sumber konstan.</p>
  <h4>Poin bahasan</h4><p>Pada $f \ll f_c$: hampir seluruh tegangan jatuh di $R$; pada $f = f_c$: $V_R = V_L = 0{,}707 V_s$; pada $f \gg f_c$: hampir seluruh tegangan jatuh di $L$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keluaran $V_R/V_s = R/\sqrt{R^2 + (\omega L)^2}$ dan $V_L/V_s = \omega L/\sqrt{R^2 + (\omega L)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas Pythagoras setiap frekuensi: $V_R^2 + V_L^2 = V_s^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $R = 100\,\Omega$ dan $L = 10\text{ mH}$, $f_c \approx 1592\text{ Hz}$. Di frekuensi tersebut, jika $V_s = 10\text{ V}$, maka $V_R = V_L \approx 7{,}07\text{ V}$. Latihan: Hitung $V_R$ dan $V_L$ pada $f = 159\text{ Hz}$ ($0{,}1 f_c$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada tegangan masukan sinusoidal murni tanpa beban sekunder.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fungsi alih filter lolos rendah/tinggi RL pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencari $V_L = V_s - V_R$ secara aljabar skalar.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian RL Paralel dan Diagram Fasor Arus</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembagian arus antara cabang resistif dan induktif yang terhubung ke tegangan bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung arus total, sudut fasa, dan impedansi ekivalen RL paralel.</p>
  <h4>Poin bahasan</h4><p>Referensi tegangan $\mathbf{V} = V\angle 0^\circ$; arus cabang $\mathbf{I}_R = V/R$ dan $\mathbf{I}_L = -jV/(\omega L)$; arus total $I = \sqrt{I_R^2 + I_L^2}$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Admitansi $\mathbf{Y} = \frac{1}{R} - j\frac{1}{\omega L}$ (S).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_{\text{tot}} = V\sqrt{\frac{1}{R^2} + \frac{1}{(\omega L)^2}}, \qquad \tan\phi = \frac{R}{\omega L}$$ (tegangan tetap mendahului arus) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $R = 100\,\Omega$ paralel dengan $X_L = 100\,\Omega$ pada $100\text{ V}$ menarik $I_R = 1\text{ A}$, $I_L = 1\text{ A}$, sehingga $I_{\text{tot}} = 1{,}41\text{ A}$ pada $-45^\circ$. Latihan: Hitung $|Z_{\text{eq}}|$ ($70{,}7\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi internal kawat cabang induktor.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan model beban induktif pabrik/motor pada analisis faktor daya Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus sudut seri $\arctan(\omega L/R)$ untuk rangkaian RL paralel.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Seri-ke-Paralel Ekivalen RL</h3></summary>
  <p><strong>Catatan:</strong> Mengubah model induktor nyata seri ($R_s + jX_s$) menjadi model paralel ($R_p \parallel jX_p$) pada satu frekuensi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi antara representasi RL seri dan RL paralel menggunakan faktor kualitas kumparan $Q_L = X_s/R_s$.</p>
  <h4>Poin bahasan</h4><p>Penyamaan $\mathbf{Y} = 1/(R_s + jX_s) = 1/R_p - j/X_p$; peran faktor kualitas $Q_L$; kevalidan hanya pada satu frekuensi kerja [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas induktor $Q_L = \omega L_s/R_s$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$R_p = R_s(1 + Q_L^2), \qquad X_p = X_s\left(1 + \frac{1}{Q_L^2}\right)$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor nyata dengan $R_s = 2\,\Omega$ dan $X_s = 20\,\Omega$ ($Q_L = 10$) setara dengan $R_p = 202\,\Omega$ paralel dengan $X_p = 20{,}2\,\Omega$. Latihan: Tunjukkan bahwa untuk $Q_L \gg 1$, $L_p \approx L_s$.</p>
  <h4>Batas Cakupan</h4><p>Ekivalensi hanya berlaku tepat pada satu frekuensi $\omega$ yang dipilih.</p>
  <h4>Keterkaitan</h4><p>Krusial saat memodelkan tangki RLC paralel nyata di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $R_p$ ekivalen sama dengan resistansi DC $R_s$ kawat.</p>
  </details>
  <details>
  <summary><h3>E. Induktor Choke dan Pembatas Arus AC</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana induktor membatasi arus AC dengan kerugian panas yang jauh lebih rendah daripada resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung nilai induktansi choke untuk membatasi arus lampu atau beban AC tanpa disipasi panas besar.</p>
  <h4>Poin bahasan</h4><p>Penggunaan reaktansi $X_L$ sebagai pembatas arus reaktif; perbandingan rugi panas resistor ballast vs induktor choke [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Induktor pembatas arus (ballast/choke).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target arus $I$ pada beban resistif $R_L$: $X_L = \sqrt{(V_s/I)^2 - R_L^2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban $100\,\Omega$ harus dibatasi arusnya pada $0{,}5\text{ A}$ dari sumber $100\text{ V}$, 50 Hz. Dibutuhkan $Z = 200\,\Omega$, sehingga $X_L \approx 173{,}2\,\Omega$ ($L \approx 0{,}55\text{ H}$). Latihan: Bandingkan daya terbuang bila pembatasannya memakai resistor seri $100\,\Omega$ ($25\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Daya balik faktor daya rendah yang ditimbulkan choke tidak dibahas detail di sini (lihat Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat reaktansi induktif Bab 2A ke aplikasi teknik nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $X_L = 200 - 100 = 100\,\Omega$ secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rangkaian AC RC Seri dan Paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku pasangan resistor-kapasitor yang mendominasi rangkaian kopling, pewaktu, dan filter sinyal elektronik.</p>
  <details>
  <summary><h3>A. Impedansi dan Sudut Fasa Rangkaian RC Seri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan impedansi dan pergeseran fasa arus mendahului tegangan pada rangkaian RC seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $|Z|, \phi, I_{\text{rms}}, V_R$, dan $V_C$ untuk rangkaian RC seri.</p>
  <h4>Poin bahasan</h4><p>$\mathbf{Z} = R - j/(\omega C)$; $|Z| = \sqrt{R^2 + (1/\omega C)^2}$; sudut $\phi = -\arctan(1/\omega RC)$ (arus mendahului tegangan) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut potong RC: $\omega_c = 1/(RC)$ (rad/s), $f_c = 1/(2\pi RC)$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$|Z| = \sqrt{R^2 + \left(\frac{1}{\omega C}\right)^2}, \qquad \phi = -\arctan\left(\frac{1}{\omega RC}\right)$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $R = 1\text{ k}\Omega$ dan $C = 1\,\mu\text{F}$ memiliki $f_c \approx 159{,}2\text{ Hz}$. Di $f = 159{,}2\text{ Hz}$, $X_C = 1\text{ k}\Omega$, $|Z| = 1{,}414\text{ k}\Omega$, dan $\phi = -45^\circ$. Latihan: Hitung arus pada $V_{\text{rms}} = 10\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pengisian/pengosongan transien DC $v_C(t) = V_0(1 - e^{-t/RC})$.</p>
  <h4>Keterkaitan</h4><p>Menjadi kembaran kapasitif dari rangkaian RL seri di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif pada sudut impedansi rangkaian RC seri.</p>
  </details>
  <details>
  <summary><h3>B. Respon Tegangan $V_R(f)$ dan $V_C(f)$ serta Kapasitor Kopling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara kerja RC sebagai pemisah frekuensi tinggi dan frekuensi rendah (termasuk pemblokir DC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menganalisis fungsi $V_C/V_s$ (lolos rendah) dan $V_R/V_s$ (lolos tinggi) terhadap perubahan frekuensi.</p>
  <h4>Poin bahasan</h4><p>Pada $f \ll f_c$: tegangan jatuh terutama di $C$; pada $f \gg f_c$: tegangan jatuh terutama di $R$; pemilihan kapasitor kopling $X_C \le 0{,}1 R$ di frekuensi terendah [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan $V_C/V_s = 1/\sqrt{1 + (f/f_c)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X_C = R/10$, frekuensi potong $f_c = f_{\text{min}}/10$ sehingga $|V_R/V_s| \approx 0{,}995$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar sinyal audio 20 Hz melintas tanpa pelemahan berarti menuju beban $R = 10\text{ k}\Omega$, pilih $X_C \le 1\text{ k}\Omega$ di 20 Hz ($C \ge 8\,\mu\text{F}$, misalnya $10\,\mu\text{F}$). Latihan: Hitung pelemahan pada 20 Hz jika dipakai $C = 1\,\mu\text{F}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distorsi non-linier kapasitor keramik tipe kelas 2 (X7R/Y5V).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar langsung bagi analisis filter aktif/pasif di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitor kopling terlalu kecil sehingga memotong frekuensi bass audio.</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian RC Paralel dan Admitansi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis arus total dan pergeseran fasa pada pasangan RC paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung arus cabang, arus total, dan impedansi ekivalen RC paralel.</p>
  <h4>Poin bahasan</h4><p>Admitansi $\mathbf{Y} = 1/R + j\omega C$; arus cabang $\mathbf{I}_C$ mendahului $\mathbf{I}_R$ sebesar $90^\circ$; sudut impedansi negatif [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut arus total terhadap tegangan $\theta_i = +\arctan(\omega RC) > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_{\text{tot}} = V\sqrt{\frac{1}{R^2} + (\omega C)^2}, \qquad |Z_{\text{eq}}| = \frac{R}{\sqrt{1 + (\omega RC)^2}}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $R = 1\text{ k}\Omega$ paralel dengan $C = 1\,\mu\text{F}$ pada $f = 159{,}2\text{ Hz}$ memiliki $|Z_{\text{eq}}| = 707\,\Omega$ dan arus mendahului tegangan $45^\circ$. Latihan: Tentukan nilai $|Z_{\text{eq}}|$ jika frekuensi dinaikkan 10 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi parasit jalur PCB.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam model kabel panjang dan jaringan koreksi faktor daya (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira impedansi RC paralel membesar ketika frekuensi meningkat (sebenarnya mengecil karena $X_C$ mengecil).</p>
  </details>
  <details>
  <summary><h3>D. Penggeser Fasa (Phase Shifter) RC</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemanfaatan beda fasa kontinyu $0^\circ - 90^\circ$ dari jaringan RC untuk menggeser sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih nilai $R$ atau $C$ untuk memperoleh pergeseran fasa keluaran tertentu pada frekuensi tetap.</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa pada $V_C$ bernilai $-\arctan(\omega RC)$ ($0^\circ$ hingga $-90^\circ$); pergeseran fasa pada $V_R$ bernilai $+\arctan(1/\omega RC)$ ($+90^\circ$ hingga $0^\circ$) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa keluaran relatif terhadap masukan $\Delta\phi$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendapatkan lag $-60^\circ$ pada $V_C$: $\omega RC = \tan(60^\circ) = \sqrt{3}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f = 1\text{ kHz}$ dan $C = 10\text{ nF}$, nilai $R$ agar tegangan kapasitor tertinggal $45^\circ$ adalah $15{,}9\text{ k}\Omega$. Latihan: Hitung nilai $R$ untuk pergeseran fasa $-30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Satu tingkat RC tidak dapat mencapai pergeseran $90^\circ$ penuh tanpa amplitudo menjadi nol.</p>
  <h4>Keterkaitan</h4><p>Konsep dasar yang kelak dipakai dalam osilator RC (materi elektronika Bidang 04).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penggeser fasa RC tanpa menyadari bahwa amplitudo keluaran ikut berubah saat $R$ diputar.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sifat RC vs RL di Domain Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sifat dualitas antara kedua rangkaian orde satu ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan secara sistematis sifat impedansi, fasa, dan respon filter dari RL dan RC.</p>
  <h4>Poin bahasan</h4><p>Dualitas $\omega L \leftrightarrow 1/(\omega C)$; penukaran peran lolos rendah ($V_R$ pada RL vs $V_C$ pada RC) dan lolos tinggi ($V_L$ pada RL vs $V_R$ pada RC) [S-1], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dualitas rangkaian: pertukaran elemen $L \leftrightarrow C$ dan fungsi seri $\leftrightarrow$ paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi potong: $\omega_{c,\text{RL}} = R/L$ dan $\omega_{c,\text{RC}} = 1/(RC)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jelaskan mengapa pada rangkaian audio berdaya rendah, perancang lebih memilih filter RC dibandingkan RL (kapasitor lebih ringan, murah, bebas derau magnetik, dan lebih ideal). Latihan: Bandingkan kedua rangkaian dari sisi rugi tembaga.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi RF tinggi atau arus daya besar, induktor kembali unggul karena tidak memerlukan resistansi seri besar.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan orde satu sebelum memasuki kombinasi lengkap RLC di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira RC dan RL memiliki rumus frekuensi potong dengan bentuk sama ($R/C$ vs $R/L$).</p>
  </details>
  <details>
  <summary><h3>F. Jembatan Pengukuran RC Sederhana (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemanfaatan keseimbangan fasor pada jembatan AC untuk mengukur kapasitansi dan faktor disipasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan syarat kesetimbangan amplitudo dan fasa pada jembatan AC sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat nol detektor $\mathbf{Z}_1 \mathbf{Z}_4 = \mathbf{Z}_2 \mathbf{Z}_3$; pemisahan bagian real dan imajiner [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi lengan jembatan $\mathbf{Z}_1, \mathbf{Z}_2, \mathbf{Z}_3, \mathbf{Z}_4$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jembatan setimbang: $|Z_1||Z_4| = |Z_2||Z_3|$ dan $\phi_1 + \phi_4 = \phi_2 + \phi_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dua lengan adalah resistor murni, maka produk kapasitansi dan resistansi pada lengan lain harus seimbang agar selisih tegangan bernilai nol. Latihan: Tunjukkan secara singkat bahwa jembatan DC Wheatstone adalah kasus khusus dengan seluruh $\phi = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan instrumen LCR meter digital otomatis.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik jembatan Maxwell pada Buku 45 Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyamakan magnitudo $|Z|$ tanpa menyamakan sudut fasa sehingga tegangan detektor tidak benar-benar nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rangkaian AC RLC Seri: Impedansi, Fasa, dan Tegangan Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga elemen $R, L,$ dan $C$ dalam satu loop seri berpenggerak sumber AC sinusoidal sebagai dasar utama resonansi.</p>
  <details>
  <summary><h3>A. Persamaan Impedansi dan Arus Rangkaian RLC Seri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi impedansi total, arus puncak, dan sudut fasa rangkaian RLC seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $|Z|, \phi$, dan $I_{\text{rms}}$ untuk sembarang nilai $R, L, C,$ dan frekuensi $f$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $X_L = \omega L$ dan $X_C = 1/(\omega C)$ ke $\mathbf{Z} = R + j(X_L - X_C)$; hukum Ohm AC $I_0 = V_0/|Z|$ [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi total RLC seri $|Z| = \sqrt{R^2 + (X_L - X_C)^2}$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_0 = \frac{V_0}{\sqrt{R^2 + (\omega L - 1/\omega C)^2}}, \qquad \tan\phi = \frac{\omega L - 1/\omega C}{R}$$ [S-1], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $R = 50\,\Omega$, $L = 0{,}2\text{ H}$, $C = 50\,\mu\text{F}$ pada $f = 50\text{ Hz}$ memberi $X_L \approx 62{,}8\,\Omega$ dan $X_C \approx 63{,}7\,\Omega$, sehingga $|Z| \approx 50{,}0\,\Omega$ dan $\phi \approx -1{,}0^\circ$. Latihan: Hitung ulang pada $f = 100\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kondisi mantap sinusoidal (steady-state).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi analisis resonansi seri pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $X_L + X_C$ alih-alih selisih $X_L - X_C$ ke dalam rumus impedansi.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Wilayah Operasi: Kapasitif, Resonansi, dan Induktif</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan tanda sudut fasa $\phi$ sepanjang sumbu frekuensi dari nol hingga tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memprediksi sifat rangkaian RLC seri bila frekuensi berada di bawah, tepat pada, atau di atas $f_0$.</p>
  <h4>Poin bahasan</h4><p>Untuk $f < f_0$: $X_C > X_L$ (sifat kapasitif, $\phi < 0$); untuk $f = f_0$: $X_L = X_C$ (resistif murni, $\phi = 0$); untuk $f > f_0$: $X_L > X_C$ (induktif, $\phi > 0$) [S-3], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi $f_0 = 1/(2\pi\sqrt{LC})$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan fasa mulus dari $-90^\circ$ (saat $f \to 0$) melewati $0^\circ$ (di $f_0$) menuju $+90^\circ$ (saat $f \to \infty$) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Bab 7A, $f_0 = 1/(2\pi\sqrt{0{,}2\times 50\times 10^{-6}}) \approx 50{,}3\text{ Hz}$. Maka pada $50\text{ Hz}$ sedikit kapasitif, dan pada $100\text{ Hz}$ dominan induktif. Latihan: Tentukan wilayah operasi pada $f = 25\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk konfigurasi seri ideal dengan komponen invarian waktu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A dengan resonansi penuh pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira rangkaian bersifat induktif pada frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Pembesaran Tegangan pada Induktor dan Kapasitor ($V_L, V_C > V_s$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena tak intuitif ketika tegangan jepit $L$ atau $C$ melampaui tegangan sumber di dekat resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung tegangan tiap komponen RLC seri dan membuktikan syarat terjadinya $V_L = V_C = Q V_s$.</p>
  <h4>Poin bahasan</h4><p>Penghapusan vektor $V_L$ dan $V_C$ yang berlawanan $180^\circ$; besar tegangan komponen $V_L = I X_L$, $V_C = I X_C$; bahaya lonjakan tegangan dielektrik pada kapasitor [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembesaran tegangan resonansi $= Q = \omega_0 L / R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di $f = f_0$: $V_R = V_s$, sedangkan $V_L = V_C = \frac{\omega_0 L}{R} V_s = Q V_s$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada resonansi dengan $V_s = 10\text{ V}_{\text{rms}}$, $R = 5\,\Omega$, $X_L = X_C = 100\,\Omega$, arus mencapai $2\text{ A}_{\text{rms}}$ sehingga $V_L = V_C = 200\text{ V}_{\text{rms}}$ (20 kali tegangan sumber!). Latihan: Hitung rating tegangan puncak kapasitor yang aman dipakai.</p>
  <h4>Batas Cakupan</h4><p>Tidak berarti energi diciptakan; energi hanya bersirkulasi antara medan listrik dan medan magnet.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan faktor kualitas $Q$ di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyangka tegangan pada kapasitor atau induktor dalam rangkaian seri tidak pernah bisa melebihi tegangan sumber.</p>
  </details>
  <details>
  <summary><h3>D. Diagram Fasor Lengkap RLC Seri</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan seluruh empat vektor tegangan ($\mathbf{V}_R, \mathbf{V}_L, \mathbf{V}_C, \mathbf{V}_s$) terhadap referensi arus $\mathbf{I}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambar diagram fasor RLC seri secara proporsional untuk ketiga wilayah operasi.</p>
  <h4>Poin bahasan</h4><p>Panjang $\mathbf{V}_R = IR$, $\mathbf{V}_L = IX_L$ ke atas, $\mathbf{V}_C = IX_C$ ke bawah; resultan $\mathbf{V}_s = \mathbf{V}_R + (\mathbf{V}_L + \mathbf{V}_C)$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa $\phi$ adalah sudut antara $\mathbf{V}_s$ dan $\mathbf{I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$V_s = \sqrt{V_R^2 + (V_L - V_C)^2}, \qquad \tan\phi = \frac{V_L - V_C}{V_R}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian memiliki $V_R = 12\text{ V}$, $V_L = 25\text{ V}$, $V_C = 9\text{ V}$; diperoleh $V_s = \sqrt{12^2 + 16^2} = 20\text{ V}$ dan $\phi = 53{,}1^\circ$ (induktif). Latihan: Gambarkan ulang jika $V_L = 9\text{ V}$ dan $V_C = 25\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada satu nilai frekuensi tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan visual bagi kurva resonansi di Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\sqrt{V_R^2 + V_L^2 + V_C^2}$ karena lupa bahwa $V_L$ dan $V_C$ sejajar berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>E. Daya dan Keseimbangan Energi pada RLC Seri</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh daya aktif masukan hanya terdisipasi pada resistor $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung daya aktif $P = I_{\text{rms}}^2 R = V_{\text{rms}} I_{\text{rms}}\cos\phi$ dan membuktikan kesetaraannya.</p>
  <h4>Poin bahasan</h4><p>Pembuktian $\cos\phi = R/|Z|$; substitusi ke $V_{\text{rms}} I_{\text{rms}}\cos\phi$ menghasilkan $I_{\text{rms}}^2 R$ [S-6], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor daya $\text{PF} = \cos\phi = R/|Z|$ (rentang $0$ hingga $1$ untuk beban pasif).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{avg}} = V_{\text{rms}} I_{\text{rms}}\cos\phi = V_{\text{rms}} I_{\text{rms}}\frac{R}{|Z|} = I_{\text{rms}}^2 R = \frac{V_{\text{rms}}^2 R}{R^2 + (X_L - X_C)^2}$$ [S-6], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Bab 7A dengan $V_{\text{rms}} = 100\text{ V}$, $I_{\text{rms}} \approx 2{,}0\text{ A}$, dan $\cos\phi \approx 1{,}0$, daya rata-rata adalah $200\text{ W}$. Latihan: Hitung daya jika $R$ tetap $50\,\Omega$ namun $X_L - X_C = 50\,\Omega$ ($100\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam daya reaktif, daya semu, dan koreksi faktor daya dibahas di Bab 12-13.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 ke kurva daya rata-rata vs frekuensi pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $P = V_{\text{rms}}^2 / R$ di luar frekuensi resonansi (lupa faktor $R^2/|Z|^2$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Resonansi RLC Seri: Frekuensi, Arus, dan Kondisi Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kondisi resonansi seri ketika reaktansi induktif dan kapasitif saling meniadakan sehingga arus dan daya aktif mencapai puncak.</p>
  <details>
  <summary><h3>A. Syarat Resonansi Seri dan Frekuensi Resonansi $f_0$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi $X_L = X_C$ dan membuktikan impedansi minimum bernilai $|Z| = R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus $\omega_0 = 1/\sqrt{LC}$ dan membuktikan fasa $\phi = 0$ pada resonansi seri.</p>
  <h4>Poin bahasan</h4><p>Penyamaan $\omega_0 L = 1/(\omega_0 C)$; impedansi minimum $|Z|_{\min} = R$; kesamaan nilai $f_0$ dengan frekuensi alami LC (Buku 45 Bab 17) [S-3], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut resonansi $\omega_0$ (rad/s); frekuensi resonansi $f_0$ (Hz) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L = 3{,}00\text{ mH}$ dan $C = 800\,\mu\text{F}$, diperoleh $f_0 \approx 103\text{ Hz}$; dengan $V_0 = 0{,}100\text{ V}$ dan $R = 4{,}00\,\Omega$, $I_0 = 25{,}0\text{ mA}$ [S-3]. Latihan: Hitung $C$ yang diperlukan untuk resonansi $1\text{ MHz}$ bersama $L = 250\,\mu\text{H}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pergeseran frekuensi teredam bebas $\omega_d$ (yang telah dibahas di Buku 45 Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil Bab 7A ke kurva selektivitas pada Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan resistansi $R$ mengubah nilai frekuensi resonansi seri $f_0$.</p>
  </details>
  <details>
  <summary><h3>B. Kurva Arus $I_0(\omega)$ dan Pengaruh Resistansi $R$</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bentuk lonceng asimetris arus puncak terhadap frekuensi untuk berbagai nilai $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menafsirkan bagaimana peningkatan $R$ meratakan puncak arus dan melebarkan kurva resonansi.</p>
  <h4>Poin bahasan</h4><p>Batas $I_0 \to 0$ saat $\omega \to 0$ dan $\omega \to \infty$; puncak $I_{0,\max} = V_0/R$ di $\omega_0$; asimetri skala linier vs simetri skala logaritmik [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus puncak resonansi $I_{0,\max} = V_0/R$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\frac{I_0(\omega)}{I_{0,\max}} = \frac{R}{\sqrt{R^2 + (\omega L - 1/\omega C)^2}}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan puncak arus untuk $R = 10\,\Omega$, $50\,\Omega$, dan $200\,\Omega$ pada $L = 10\text{ mH}, C = 1\,\mu\text{F}, V_0 = 10\text{ V}$. Latihan: Jelaskan mengapa resistansi kecil menghasilkan selektivitas tinggi.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sumber tegangan AC ideal berimpedansi dalam nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar grafis bagi definisi titik setengah daya pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva $I_0(\omega)$ bernilai tak nol di $\omega = 0$ (padahal kapasitor memblokir DC).</p>
  </details>
  <details>
  <summary><h3>C. Kurva Pergeseran Fasa $\phi(\omega)$ di Sekitar Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kecuraman perubahan fasa dari $-90^\circ$ ke $+90^\circ$ ketika melintasi $\omega_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memprediksi kemiringan transisi fasa sebagai fungsi faktor kualitas $Q$.</p>
  <h4>Poin bahasan</h4><p>Nilai $\phi = -45^\circ$ di $\omega_1$ (setengah daya bawah) dan $\phi = +45^\circ$ di $\omega_2$ (setengah daya atas); perubahan tajam untuk $Q$ tinggi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi setengah daya bawah dan atas $\omega_1, \omega_2$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\tan\phi(\omega) = Q\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)$$ [S-3], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $Q = 100$, pergeseran frekuensi sebesar hanya $0{,}5\%$ di atas $\omega_0$ sudah mendorong sudut fasa mendekati $+45^\circ$. Latihan: Hitung sudut fasa pada $\omega = 0{,}99\omega_0$ untuk $Q = 50$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian seri orde dua.</p>
  <h4>Keterkaitan</h4><p>Mempermudah identifikasi frekuensi resonansi presisi di laboratorium lewat Lissajous/osiloskop (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Mencari $\omega_0$ hanya dari puncak amplitudo yang landai padahal titik silang nol fasa ($\phi = 0$) jauh lebih tajam.</p>
  </details>
  <details>
  <summary><h3>D. Konservasi Energi Sirkulasi di Kondisi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pada $\omega = \omega_0$, daya reaktif pertukaran $L$ dan $C$ sepenuhnya berlangsung internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung energi magnetik dan listrik maksimum pada kondisi resonansi seri.</p>
  <h4>Poin bahasan</h4><p>Saat $i(t)$ maksimum, $q(t) = 0$; seluruh energi tersimpan di $L$; seperempat periode kemudian seluruhnya di $C$; sumber hanya menyuplai panas $I^2 R$ [S-3], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan puncak $U_{\max} = \frac{1}{2}LI_0^2 = \frac{1}{2}CV_{C,0}^2$ (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{sumber}} = P_R = V_{\text{rms}} I_{\text{rms}} = \frac{V_{\text{rms}}^2}{R}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L = 4{,}00\text{ mH}, C = 2{,}00\,\mu\text{F}, R = 0{,}200\,\Omega$, $V_0 = 4{,}00\text{ V}$, diperoleh $\omega_0 = 1{,}12\times 10^4\text{ rad/s}$ dan $P_{\text{ave}} = 40{,}0\text{ W}$ [S-3]. Latihan: Hitung rasio energi tersimpan terhadap energi terdisipasi per siklus.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan radiasi gelombang EM.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung definisi $Q$ di Buku 45 Bab 18E dengan resonansi AC terpaksa di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumber harus menyuplai energi bolak-balik $V_L I$ dan $V_C I$ pada resonansi.</p>
  </details>
  <details>
  <summary><h3>E. Pencocokan Nilai L dan C untuk Frekuensi Resonansi Sama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran rasio $L/C$ ketika hasil kali $LC$ dijaga tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan dampak mengubah rasio $L/C$ terhadap faktor kualitas $Q$, arus resonansi, dan tegangan komponen.</p>
  <h4>Poin bahasan</h4><p>Produk $LC$ menetapkan $\omega_0$; rasio $\sqrt{L/C}$ menetapkan impedansi karakteristik $Z_0$ dan $Q = Z_0/R$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik resonansi $Z_0 = \sqrt{L/C}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{Z_0}{R}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua rangkaian memiliki $f_0 = 1\text{ kHz}$: (a) $L = 10\text{ mH}, C = 2{,}53\,\mu\text{F}$ ($Z_0 \approx 63\,\Omega$) vs (b) $L = 100\text{ mH}, C = 0{,}253\,\mu\text{F}$ ($Z_0 \approx 629\,\Omega$). Dengan $R = 10\,\Omega$, (b) menghasilkan puncak 10 kali lebih tajam. Latihan: Tentukan nilai $Z_0$ jika $L$ digandakan dan $C$ dibelah dua.</p>
  <h4>Batas Cakupan</h4><p>Nilai $L$ yang terlalu besar pada praktiknya menambah resistansi kawat dan kapasitansi parasit.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan strategi perancangan filter pita sempit pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pasangan $(L, C)$ dengan hasil kali sama menghasilkan ketajaman resonansi yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Lebar Pita (Bandwidth), Titik Setengah Daya, dan Daya Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi seberapa lebar rentang frekuensi yang masih meloloskan daya signifikan di sekitar frekuensi resonansi.</p>
  <details>
  <summary><h3>A. Daya Rata-Rata sebagai Fungsi Frekuensi $P_{\text{ave}}(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi daya aktif yang diserap rangkaian RLC seri sepanjang spektrum frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung daya rata-rata pada sembarang frekuensi $\omega$ dan membandingkannya dengan $P_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Puncak daya $P_{\max} = V_{\text{rms}}^2 / R$ tepat di $\omega_0$; penurunan cepat saat menjauhi resonansi [S-3], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya rata-rata $P_{\text{ave}}(\omega)$ (W) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P_{\text{ave}}(\omega) = \frac{V_{\text{rms}}^2 R}{R^2 + (\omega L - 1/\omega C)^2}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kondisi $X_L - X_C = R$, daya rata-rata tepat turun menjadi $P_{\max}/2$ (setengah daya) [S-3]. Latihan: Hitung fraksi daya ketika $|X_L - X_C| = 3R$ ($1/10$ atau $-10\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian RLC seri ideal dengan sumber tegangan konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar definisi titik $-3\text{ dB}$ pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik setengah daya terjadi saat arus turun ke $0{,}5 I_{\max}$ (sebenarnya saat arus turun ke $0{,}707 I_{\max}$).</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Setengah Daya $\omega_1, \omega_2$ dan Rata-Rata Geometris</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi eksak batas bawah dan batas atas lebar pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyelesaikan $\omega L - 1/(\omega C) = \pm R$ untuk memperoleh $\omega_1, \omega_2$ serta membuktikan $\omega_0 = \sqrt{\omega_1\omega_2}$.</p>
  <h4>Poin bahasan</h4><p>Dua persamaan kuadrat; sifat simetri logaritmik $\omega_0 = \sqrt{\omega_1\omega_2}$; aproksimasi aritmetis untuk $Q \ge 10$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi cutoff bawah $\omega_1$ dan atas $\omega_2$ (rad/s) pada daya $-3\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}, \qquad \omega_0 = \sqrt{\omega_1\omega_2}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian dengan $f_0 = 10\text{ kHz}$ dan $BW = 1\text{ kHz}$ ($Q = 10$) memiliki $f_1 \approx 9{,}51\text{ kHz}$ dan $f_2 \approx 10{,}51\text{ kHz}$; cek $\sqrt{9{,}51\times 10{,}51} \approx 10{,}0\text{ kHz}$. Latihan: Hitung selisih dari pendekatan simetris $f_0 \pm BW/2$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan simetris $\omega_{1,2} \approx \omega_0 \mp \Delta\omega/2$ hanya akurat untuk $Q \ge 10$.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke lebar pita $\Delta\omega$ pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengasumsikan $f_0 = (f_1 + f_2)/2$ bahkan saat $Q$ sangat rendah (mis. $Q = 1$).</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Lebar Pita (Bandwidth) $\Delta\omega = R/L$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan sangat sederhana antara lebar pita, resistansi, dan induktansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $\Delta\omega = \omega_2 - \omega_1 = R/L$ dan menghitung lebar pita dalam Hz.</p>
  <h4>Poin bahasan</h4><p>Pengurangan langsung akar $\omega_2 - \omega_1$; independensi $\Delta\omega$ terhadap nilai kapasitansi $C$! [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita sudut $\Delta\omega = \omega_2 - \omega_1$ (rad/s); lebar pita siklik $BW = \Delta f = R/(2\pi L)$ (Hz) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\Delta\omega = \frac{R}{L}, \qquad \Delta f = \frac{R}{2\pi L}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada contoh OpenStax Bab 8D ($L = 4{,}00\text{ mH}, R = 0{,}200\,\Omega$), $\Delta\omega = 50{,}0\text{ rad/s}$ ($BW \approx 7{,}96\text{ Hz}$) [S-3]. Latihan: Jelaskan mengapa mengubah $C$ untuk menala radio AM menggeser $f_0$ tanpa mengubah $\Delta\omega$ (dalam rad/s).</p>
  <h4>Batas Cakupan</h4><p>Berlaku eksak pada model RLC seri murni dengan $R$ konstan terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada aplikasi penala radio di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar $C$ akan memperlebar bandwidth sudut $\Delta\omega$.</p>
  </details>
  <details>
  <summary><h3>D. Skala Desibel (dB) untuk Pengukuran Daya dan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konvensi $-3\text{ dB}$ sebagai padanan rasio setengah daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi rasio daya dan rasio tegangan ke dalam satuan desibel (dB).</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{dB} = 10\log_{10}(P/P_0) = 20\log_{10}(V/V_0)$; bukti $-3{,}01\text{ dB}$ untuk $P = P_0/2$ atau $V = 0{,}707 V_0$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Decibel (dB): satuan logaritmik tak berdimensi untuk rasio daya/amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$G_{\text{dB}} = 10\log_{10}\left(\frac{P}{P_{\max}}\right) = 20\log_{10}\left(\frac{I}{I_{\max}}\right)$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio tegangan $0{,}5$ setara $-6\text{ dB}$; rasio tegangan $0{,}1$ setara $-20\text{ dB}$; rasio tegangan $0{,}707$ setara $-3\text{ dB}$. Latihan: Hitung nilai dB untuk penurunan daya menjadi $1/4$ daya puncak.</p>
  <h4>Batas Cakupan</h4><p>Hanya rasio daya/tegangan (bukan dBm absolut).</p>
  <h4>Keterkaitan</h4><p>Dipakai secara ekstensif dalam grafik respon filter pada Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor $10$ untuk rasio tegangan atau faktor $20$ untuk rasio daya.</p>
  </details>
  <details>
  <summary><h3>E. Trade-Off antara Lebar Pita dan Daya Sinyal Informasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa selektivitas ekstrem (bandwidth terlalu sempit) justru dapat memotong sisi sinyal informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menilai batas bawah bandwidth yang diperlukan agar sinyal termodulasi tidak terdistorsi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kebutuhan bandwidth siaran AM ($\sim 10\text{ kHz}$), FM ($\sim 200\text{ kHz}$), dan penolakan derau [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Selektivitas rangkaian sebagai kemampuan memilih kanal target dan menolak kanal tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar: $BW_{\text{rangkaian}} \ge BW_{\text{sinyal}}$ agar pita samping informasi tetap lolos [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi pembawa AM 1 MHz dengan bandwidth 10 kHz, faktor kualitas yang ideal adalah sekitar $Q \approx 100$. Latihan: Apa yang terjadi pada suara radio jika $Q = 1000$ ($BW = 1\text{ kHz}$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori modulasi AM/FM secara matematis (cakupan telekomunikasi).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Bab 9-10 langsung ke studi kasus tuner radio di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin tinggi $Q$ selalu semakin baik untuk semua aplikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Faktor Kualitas (Q) dan Selektivitas Rangkaian AC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan tiga cara pandang faktor kualitas $Q$: perbandingan frekuensi/lebar pita, rasio reaktansi/resistansi, dan rasio energi.</p>
  <details>
  <summary><h3>A. Tiga Definisi Setara Faktor Kualitas $Q$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara $Q = \omega_0/\Delta\omega$, $Q = \omega_0 L/R$, dan definisi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $Q$ dari data respon frekuensi maupun dari nilai komponen $R, L, C$.</p>
  <h4>Poin bahasan</h4><p>Definisi lebar pita $Q = \omega_0/\Delta\omega = f_0/BW$; substitusi $\Delta\omega = R/L$ menjadi $Q = \omega_0 L/R = 1/(\omega_0 RC) = (1/R)\sqrt{L/C}$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas $Q$ (tak berdimensi) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q = \frac{\omega_0}{\Delta\omega} = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari contoh OpenStax Bab 8D, $Q = (1{,}12\times 10^4)(4{,}00\times 10^{-3})/0{,}200 = 224$ [S-3]. Latihan: Cek ulang $Q$ dengan membagi $\omega_0$ oleh $\Delta\omega = 50\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4><p>Pada induktor nyata, $R$ harus memasukkan rugi kulit dan rugi inti pada frekuensi kerja.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan $Q$ rangkaian resonansi terpaksa dengan $Q$ osilasi bebas Buku 45 Bab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Q$ memakai $\omega$ sembarang di luar frekuensi resonansi $\omega_0$.</p>
  </details>
  <details>
  <summary><h3>B. Q Tak Berbeban ($Q_u$) vs Q Berbeban ($Q_L$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana resistansi sumber dan beban eksternal menurunkan selektivitas rangkaian resonansi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $Q$ berbeban ketika rangkaian RLC dihubungkan ke sumber beresistansi $R_s$ dan beban $R_L$.</p>
  <h4>Poin bahasan</h4><p>Penambahan resistansi seri total $R_{\text{tot}} = R_{\text{coil}} + R_s + R_L$; penurunan $Q_L < Q_u$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_u$ (unloaded Q, hanya rugi komponen); $Q_L$ (loaded Q, termasuk sumber dan beban).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q_L = \frac{\omega_0 L}{R_{\text{coil}} + R_s + R_L}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan $L = 10\,\mu\text{H}$ beresistansi dalam $1\,\Omega$ di 10 MHz memiliki $Q_u \approx 628$. Saat dihubungkan seri ke generator $50\,\Omega$, $Q_L$ anjlok menjadi $\sim 12{,}3$. Latihan: Hitung bandwidth baru akibat efek pembebanan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembebanan seri; pembebanan paralel dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Sangat penting saat menguji rangkaian resonansi di laboratorium dengan generator fungsi $50\,\Omega$ (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Melupakan resistansi dalam generator fungsi $50\,\Omega$ sehingga bingung mengapa puncak resonansi melebar.</p>
  </details>
  <details>
  <summary><h3>C. Penolakan Kanal Tetangga sebagai Fungsi Q</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa kuat sinyal pengganggu di luar frekuensi resonansi diredam oleh rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan kurva respon ternormalisasi untuk menghitung pelemahan sinyal pada pergeseran frekuensi $\delta f$.</p>
  <h4>Poin bahasan</h4><p>Parameter pergeseran frekuensi ternormalisasi $x = Q(\omega/\omega_0 - \omega_0/\omega)$; pelemahan amplitudo $1/\sqrt{1 + x^2}$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor redaman di luar resonansi (off-resonance attenuation) dalam dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\left|\frac{I(\omega)}{I_0}\right| = \frac{1}{\sqrt{1 + Q^2\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)^2}}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tuner di $1000\text{ kHz}$ dengan $Q = 100$ menerima sinyal pengganggu di $1050\text{ kHz}$ ($\sim 5\%$ bergeser); diperoleh $x \approx 9{,}76$ dan pelemahan hampir $20\text{ dB}$ ($1/10$ amplitudo). Latihan: Hitung pelemahan pada $1010\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan selektivitas multi-tahap (cascaded tuned stages).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada studi kasus tuner radio di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pelemahan tumbuh linier, padahal secara asimtotik hanya $-20\text{ dB/dekade}$ per tahap tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Efek Resistansi Inti dan Efek Kulit terhadap Q Induktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nilai $Q$ kumparan nyata tidak naik tanpa batas seiring peningkatan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan secara kualitatif puncak kurva $Q(f)$ pada induktor fisik.</p>
  <h4>Poin bahasan</h4><p>Di frekuensi rendah: $R$ relatif konstan sehingga $Q \propto f$; di frekuensi tinggi: efek kulit ($R \propto \sqrt{f}$) dan rugi inti menekan $Q$ hingga akhirnya turun [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi AC efektif $R_{\text{AC}}(f) > R_{\text{DC}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi sederhana: $Q(f) = \frac{2\pi f L}{R_{\text{DC}} + R_{\text{skin}}(f) + R_{\text{core}}(f)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diskusikan mengapa induktor radio AM menggunakan kawat Litz (banyak serabut tipis terisolasi) untuk menekan efek kulit dan menjaga $Q$ tinggi. Latihan: Jelaskan perbedaan tren $Q$ ideal vs $Q$ nyata saat $f \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Bessel untuk kedalaman kulit.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan keterbatasan rugi inti Buku 45 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $R_{\text{DC}}$ hasil ohmmeter untuk memprediksi $Q$ induktor pada frekuensi MHz.</p>
  </details>
  <details>
  <summary><h3>E. Batas Praktis Q untuk Berbagai Teknologi Resonator</h3></summary>
  <p><strong>Catatan:</strong> Memberi acuan skala angka nyata faktor kualitas dari komponen biasa hingga kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan orde nilai $Q$ pada rangkaian RC, LC diskret, rongga gelombang, dan kristal kuarsa.</p>
  <h4>Poin bahasan</h4><p>Orde besaran: RC ($< 1$), LC udara ($50-300$), keramik/SAW ($10^3$), kristal kuarsa ($10^4-10^6$) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas frekuensi resonator sebagai fungsi $Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan lebar pita relatif $\Delta f/f_0 = 1/Q$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kristal jam tangan $32{,}768\text{ Hz}$ dengan $Q = 50{,}000$ memiliki lebar pita kurang dari $0{,}7\text{ Hz}$. Latihan: Hitung lebar pita sinyal 10 MHz pada resonator $Q = 100$ vs $Q = 10{,}000$.</p>
  <h4>Batas Cakupan</h4><p>Hanya konteks perbandingan; fisika piezoelektrik kristal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan resonansi seri sebelum beralih ke resonansi paralel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membangun filter ber-$Q = 10{,}000$ menggunakan kumparan kawat biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Resonansi RLC Paralel dan Analisis Admitansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi paralel (anti-resonansi) di mana impedansi mencapai nilai maksimum dan arus suplai luar mencapai minimum.</p>
  <details>
  <summary><h3>A. Rangkaian RLC Paralel Ideal dan Anti-Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi $B_L + B_C = 0$ menggunakan admitansi kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung impedansi maksimum dan arus minimum pada rangkaian RLC paralel ideal.</p>
  <h4>Poin bahasan</h4><p>Admitansi $\mathbf{Y} = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right)$; pada $\omega_0 = 1/\sqrt{LC}$, bagian imajiner lenyap sehingga $|Z|_{\max} = R$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-resonansi (resonansi paralel): kondisi minimum arus masuk dan maksimum impedansi [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{Y} = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right), \qquad |Z|_{\max} = R \text{ di } \omega_0 = \frac{1}{\sqrt{LC}}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $R = 10\text{ k}\Omega$, $L = 1\text{ mH}$, $C = 10\text{ nF}$ beresonansi paralel di $f_0 \approx 50{,}3\text{ kHz}$ dengan impedansi maksimum $10\text{ k}\Omega$. Latihan: Tentukan sifat rangkaian (induktif vs kapasitif) pada $f < f_0$ (induktif!).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk model ideal ketika resistansi kawat induktor $R_L = 0$.</p>
  <h4>Keterkaitan</h4><p>Menyajikan kebalikan dualitas penuh dari resonansi seri Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyangka di frekuensi $f < f_0$ rangkaian paralel bersifat kapasitif seperti rangkaian seri (pada paralel justru induktif karena arus paling besar lewat cabang $L$).</p>
  </details>
  <details>
  <summary><h3>B. Pembesaran Arus Sirkulasi pada Cabang Tangki Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana arus di dalam loop $L-C$ dapat bernilai $Q$ kali lebih besar dari arus sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung arus sirkulasi $I_L = I_C = Q I_{\text{sumber}}$ pada resonansi paralel.</p>
  <h4>Poin bahasan</h4><p>Daya aktif dari sumber hanya $I_R = V/R$; arus cabang $I_L = V/(\omega_0 L)$ dan $I_C = \omega_0 C V$ saling meniadakan di simpul [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas paralel $Q_p = R/(\omega_0 L) = R\omega_0 C = R\sqrt{C/L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di $\omega_0$: $I_L = I_C = Q_p I_{\text{sumber}}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Bab 11A ($Z_0 = \sqrt{L/C} \approx 316\,\Omega$), $Q_p = 10000/316 \approx 31{,}6$. Jika arus sumber $1\text{ mA}$, arus yang berputar di dalam $L$ dan $C$ mencapai $31{,}6\text{ mA}$. Latihan: Hitung rating arus maksimum kawat induktor yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sumber arus atau sumber tegangan ideal.</p>
  <h4>Keterkaitan</h4><p>Merupakan dual dari pembesaran tegangan seri pada Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus seri $Q = \omega_0 L/R$ untuk rangkaian paralel (yang benar kebalikannya $R/\omega_0 L$).</p>
  </details>
  <details>
  <summary><h3>C. Lebar Pita dan Selektivitas Rangkaian Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $\Delta\omega = 1/(RC)$ sebagai dual dari $\Delta\omega = R/L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung lebar pita dan frekuensi setengah daya pada rangkaian RLC paralel.</p>
  <h4>Poin bahasan</h4><p>Persamaan $|\mathbf{Y}| = \sqrt{2}/R$; penyelesaian $\omega C - 1/(\omega L) = \pm 1/R$; hubungan $Q_p = \omega_0/\Delta\omega$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita paralel $\Delta\omega = 1/(RC)$ (rad/s) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\Delta\omega = \frac{1}{RC}, \qquad Q_p = \frac{\omega_0}{\Delta\omega} = \omega_0 R C$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Bab 11A ($R = 10\text{ k}\Omega, C = 10\text{ nF}$), $\Delta\omega = 10{,}000\text{ rad/s}$ ($BW \approx 1{,}59\text{ kHz}$). Latihan: Tentukan nilai $R$ yang dibutuhkan jika ingin mempersempit $BW$ menjadi $500\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk model RLC paralel sejajar murni.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan dualitas langsung dengan Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperkecil $R$ paralel membuat puncak lebih tajam (pada paralel, memperbesar $R$ yang memperkecil rugi daya).</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Tangki Nyata (Induktor Beresistansi $R_L$ Paralel Kapasitor)</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan kasus paling realistis di laboratorium saat resistansi kawat berada seri dengan induktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan frekuensi resonansi fasa nol $\omega_p$ dan impedansi dinamis $R_d = L/(R_L C)$.</p>
  <h4>Poin bahasan</h4><p>Bagian imajiner admitansi $= \omega C - \omega L/(R_L^2 + \omega^2 L^2) = 0$; pergeseran frekuensi $\omega_p < \omega_0$; definisi impedansi dinamis $R_d$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi dinamis resonansi $R_d = L/(R_L C)$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\omega_p = \sqrt{\frac{1}{LC} - \frac{R_L^2}{L^2}} = \omega_0\sqrt{1 - \frac{1}{Q_L^2}}, \qquad R_d = \frac{L}{R_L C}$$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Induktor $L = 1\text{ mH}, R_L = 50\,\Omega$ diparalelkan dengan $C = 10\text{ nF}$ memberi $\omega_0 = 316{,}2\text{ krad/s}$, $Q_L = 6{,}32$, $\omega_p \approx 312{,}3\text{ krad/s}$, dan $R_d = 2\text{ k}\Omega$. Latihan: Apa yang terjadi jika $R_L > \sqrt{L/C}$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ESR kapasitor yang jauh lebih kecil dari $R_L$.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan pergeseran eksperimental yang akan teramati pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tangki nyata tetap selalu memiliki resonansi fasa nol berapa pun besarnya $R_L$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Komparatif Resonansi Seri vs Paralel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh sifat dualitas dalam satu panduan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih topologi resonansi seri atau paralel sesuai kebutuhan aplikasi filter lolos atau tolak.</p>
  <h4>Poin bahasan</h4><p>Impedansi (minimum vs maksimum); arus suplai (maksimum vs minimum); sifat fasa $f < f_0$ (kapasitif vs induktif); efek $R$ besar (meratakan vs menajamkan) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel dualitas resonansi seri-paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri: $Z_{\text{min}} = R, Q = \omega_0 L/R$. Paralel ideal: $Z_{\text{max}} = R, Q = R/(\omega_0 L)$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pilih topologi yang tepat jika Anda ingin membuang satu frekuensi pengganggu ke ground (seri ke ground atau paralel di jalur sinyal). Latihan: Sebutkan aplikasi pemakaian tangki paralel sebagai beban penala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup filter kristal atau tangga LC bertingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju analisis daya AC (Bab 12-14) dan filter (Bab 15-16).</p>
  <h4>Kesalahan umum</h4><p>Menukar fungsi band-pass dan band-stop saat memasang tangki paralel di cabang shunt vs seri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Daya dalam Rangkaian AC dan Segitiga Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tuntas konsep daya sesaat, daya aktif ($P$), daya reaktif ($Q$), daya semu ($S$), dan perannya dalam sistem kelistrikan.</p>
  <details>
  <summary><h3>A. Daya Sesaat $p(t) = v(t)i(t)$ pada Beban Umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi trigonometri daya sesaat untuk sudut beda fasa sembarang $\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguraikan daya sesaat menjadi komponen rata-rata konstan dan komponen osilasi berfrekuensi $2f$.</p>
  <h4>Poin bahasan</h4><p>Perkalian $V_0\sin(\omega t) \cdot I_0\sin(\omega t - \phi)$; identitas kosinus; makna fisis daya sesaat bernilai negatif saat energi kembali ke sumber [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya sesaat $p(t)$ (W) pada beban dengan sudut impedansi $\phi$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$p(t) = V_{\text{rms}} I_{\text{rms}}\cos\phi - V_{\text{rms}} I_{\text{rms}}\cos(2\omega t - \phi)$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V_{\text{rms}} = 100\text{ V}, I_{\text{rms}} = 2\text{ A}, \phi = 60^\circ$, nilai rata-rata adalah $100\text{ W}$, sedangkan daya berayun antara $-100\text{ W}$ dan $+300\text{ W}$. Latihan: Tunjukkan bahwa untuk $\phi = 0$, $p(t)$ tidak pernah negatif.</p>
  <h4>Batas Cakupan</h4><p>Daya negatif bukan berarti alat menghasilkan energi baru, melainkan mengembalikan energi simpanan sesaat.</p>
  <h4>Keterkaitan</h4><p>Menyambung daya elemen tunggal Bab 2D ke beban umum.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya AC berosilasi pada frekuensi $f$ (sebenarnya pada frekuensi $2f$).</p>
  </details>
  <details>
  <summary><h3>B. Daya Aktif ($P$), Daya Reaktif ($Q$), dan Daya Semu ($S$)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ketiga jenis daya AC lengkap dengan satuan SI khususnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $P$ (W), $Q$ (VAR), dan $S$ (VA) dari tegangan, arus, dan sudut fasa.</p>
  <h4>Poin bahasan</h4><p>Daya aktif (daya nyata yang terkonversi menjadi kerja/panas); daya reaktif (energi bolak-balik antar-sumber dan medan $L/C$); daya semu (kapasitas total arus-tegangan) [S-6], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>$P = V_{\text{rms}} I_{\text{rms}}\cos\phi$ (W); $Q = V_{\text{rms}} I_{\text{rms}}\sin\phi$ (VAR); $S = V_{\text{rms}} I_{\text{rms}}$ (VA) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$S = \sqrt{P^2 + Q^2}, \qquad \mathbf{S} = P + jQ = \mathbf{V}_{\text{rms}} \mathbf{I}_{\text{rms}}^*$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor listrik menarik $10\text{ A}$ pada $220\text{ V}$ dengan $\phi = 36{,}9^\circ$ ($\cos\phi = 0{,}8$); maka $S = 2200\text{ VA}$, $P = 1760\text{ W}$, dan $Q = 1320\text{ VAR}$ (induktif). Latihan: Hitung ketiga daya jika $\phi = -30^\circ$ (kapasitif).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem tiga fasa simetris ($\sqrt{3}V_L I_L$) yang merupakan materi Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar wajib bagi perhitungan koreksi faktor daya di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan daya reaktif induktif ($+Q_L$) dan kapasitif ($-Q_C$) tanpa tanda negatif sehingga salah menghitung $S$.</p>
  </details>
  <details>
  <summary><h3>C. Segitiga Daya dan Hubungannya dengan Segitiga Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kesebangunan geometris antara segitiga impedansi dan segitiga daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambar segitiga daya dari beban seri maupun paralel dan memverifikasi kesamaan sudut $\phi$.</p>
  <h4>Poin bahasan</h4><p>Perkalian ketiga sisi segitiga impedansi ($R, X, |Z|$) dengan $I_{\text{rms}}^2$ menghasilkan $(P, Q, S)$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi $+Q$ untuk beban induktif (lagging) dan $-Q$ untuk beban kapasitif (leading).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$P = I_{\text{rms}}^2 R, \qquad Q = I_{\text{rms}}^2 X, \qquad S = I_{\text{rms}}^2 |Z|$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban $Z = 6 + j8\,\Omega$ dialiri $I_{\text{rms}} = 5\text{ A}$ menghasilkan $P = 150\text{ W}$, $Q = 200\text{ VAR}$, dan $S = 250\text{ VA}$. Latihan: Gambarkan segitiga daya jika beban berubah menjadi $6 - j8\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Untuk beban dengan harmonisa tinggi, diperlukan komponen daya distorsi $D$ (disinggung di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4B dan Bab 12B secara visual.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $Q = V_{\text{rms}}^2 / X$ pada beban seri (hanya benar bila elemen murni paralel langsung ke sumber $V$).</p>
  </details>
  <details>
  <summary><h3>D. Penjumlahan Daya Kompleks pada Beban Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum kekekalan daya kompleks (Teorema Boucherot) untuk menggabungkan beberapa beban AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $P_{\text{tot}}, Q_{\text{tot}}, S_{\text{tot}}$, dan arus sumber total dari beberapa beban paralel.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan $P_{\text{tot}} = \sum P_k$ dan $Q_{\text{tot}} = \sum Q_k$ (memperhatikan tanda induktif vs kapasitif); perhitungan $S_{\text{tot}} = \sqrt{P_{\text{tot}}^2 + Q_{\text{tot}}^2}$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema konservasi daya aktif dan reaktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$S_{\text{tot}} = \sqrt{\left(\sum P_k\right)^2 + \left(\sum Q_k\right)^2}, \qquad I_{\text{tot}} = \frac{S_{\text{tot}}}{V_{\text{rms}}}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban 1: $1000\text{ W}$ ($+600\text{ VAR}$); Beban 2: $500\text{ W}$ ($-200\text{ VAR}$). Total: $P = 1500\text{ W}$, $Q = +400\text{ VAR}$, $S \approx 1552\text{ VA}$. Latihan: Hitung arus total jika $V_{\text{rms}} = 220\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh beban disuplai pada tegangan yang sama tanpa jatuh tegangan kabel.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk merancang bank kapasitor di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung daya semu $S_1 + S_2$ dari beban yang berbeda faktor daya.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Daya AC dan Keterbatasan Perkalian V x I</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa multimeter biasa tidak cukup untuk mengukur daya aktif AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan pembacaan daya semu dari tang ampere/voltmeter dengan daya aktif dari wattmeter.</p>
  <h4>Poin bahasan</h4><p>Perkalian $V_{\text{rms}} I_{\text{rms}}$ selalu menghasilkan $S$ (VA), bukan $P$ (W); prinsip wattmeter elektrodinamometer/digital yang mengalikan $v(t)\cdot i(t)$ sesaat [S-6], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $P/S$ yang terbaca pada power meter sebagai faktor daya aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\cos\phi = \frac{P_{\text{wattmeter}}}{V_{\text{rms}} I_{\text{rms}}}$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tang ampere membaca $4\text{ A}$ pada $220\text{ V}$ ($S = 880\text{ VA}$) sedangkan wattmeter membaca $528\text{ W}$, maka faktor dayanya adalah $0{,}60$. Latihan: Jelaskan bahaya memilih genset hanya berdasarkan angka Watt lampu pijar untuk beban motor induksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelas akurasi CT/PT atau pengkabelan kWh meter industri (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman keselamatan dan pengukuran di Bab 18 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka $V\times I$ dari multimeter AC sebagai daya yang ditagihkan atau dikonsumsi panas.</p>
  </details>
  <details>
  <summary><h3>F. Transfer Daya Maksimum untuk Beban Impedansi Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teorema $R_L = R_s$ dari Buku 45 Bab 15A ke kasus sumber dan beban reaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan kondisi pencocokan konjugat kompleks $\mathbf{Z}_L = \mathbf{Z}_s^*$ untuk memaksimalkan transfer daya aktif AC.</p>
  <h4>Poin bahasan</h4><p>Penghapusan reaktansi sumber dengan reaktansi beban berlawanan tanda ($X_L = -X_s$); penyamaan resistansi $R_L = R_s$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Konjugat kompleks $\mathbf{Z}_s^* = R_s - jX_s$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{Z}_L = \mathbf{Z}_s^* \implies P_{L,\max} = \frac{V_{\text{rms}}^2}{4 R_s}$$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber AC memiliki $\mathbf{Z}_s = 50 + j20\,\Omega$; beban yang menarik daya aktif maksimum adalah $\mathbf{Z}_L = 50 - j20\,\Omega$. Latihan: Hitung daya maksimum bila $V_{\text{rms}} = 10\text{ V}$ ($0{,}5\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Pada jaringan distribusi listrik, tujuannya adalah efisiensi maksimum (bukan transfer daya maksimum).</p>
  <h4>Keterkaitan</h4><p>Melengkapi teorema pencocokan resistif yang telah dibahas di Buku 45.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\mathbf{Z}_L = \mathbf{Z}_s$ (lupa membalik tanda bagian imajiner).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Faktor Daya (cos φ) dan Koreksi Faktor Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dampak fisis faktor daya rendah terhadap rugi transmisi dan cara memperbaikinya menggunakan kapasitor paralel.</p>
  <details>
  <summary><h3>A. Definisi Faktor Daya dan Dampaknya pada Arus Saluran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa faktor daya rendah memaksa kabel mengalirkan arus jauh lebih besar untuk daya aktif yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung kenaikan arus dan rugi panas saluran $I^2 R_{\text{kabel}}$ akibat penurunan $\cos\phi$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $I_{\text{rms}} = P/(V_{\text{rms}}\cos\phi)$; penskalaan rugi kabel $P_{\text{rugi}} \propto 1/\cos^2\phi$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor daya (Power Factor, PF) $= \cos\phi = P/S$ ($0 \le \text{PF} \le 1$) [S-7].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_{\text{rms}} = \frac{P}{V_{\text{rms}}\cos\phi}, \qquad P_{\text{rugi}} = \frac{P^2 R_{\text{kabel}}}{V_{\text{rms}}^2 \cos^2\phi}$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban $10\text{ kW}$ pada $220\text{ V}$ menarik $45{,}5\text{ A}$ bila $\cos\phi = 1{,}0$, namun melonjak ke $90{,}9\text{ A}$ bila $\cos\phi = 0{,}5$, sehingga rugi panas kabel menjadi **empat kali lipat**. Latihan: Hitung persentase kenaikan rugi kabel saat $\cos\phi$ turun dari $0{,}95$ ke $0{,}70$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tarif penalti kVARh perusahaan listrik tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama perlunya koreksi faktor daya pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor daya rendah membuat rugi kabel naik secara linier $1/\cos\phi$, bukan kuadratik $1/\cos^2\phi$.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Koreksi Faktor Daya dengan Kapasitor Paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kapasitor paralel menyuplai kebutuhan daya reaktif lokal beban induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus $Q_C$ dan kapasitansi $C$ yang diperlukan untuk menaikkan faktor daya dari $\cos\phi_1$ ke $\cos\phi_2$.</p>
  <h4>Poin bahasan</h4><p>Daya aktif $P$ beban tetap tidak berubah; kapasitor menurunkan $Q_{\text{tot}}$ dari $P\tan\phi_1$ menjadi $P\tan\phi_2$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi koreksi $C$ (F) dan daya reaktif kapasitor $Q_C$ (VAR) [S-7].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$Q_C = P(\tan\phi_1 - \tan\phi_2), \qquad C = \frac{Q_C}{\omega V_{\text{rms}}^2} = \frac{P(\tan\phi_1 - \tan\phi_2)}{2\pi f V_{\text{rms}}^2}$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban motor $P = 2000\text{ W}$ pada $220\text{ V}, 50\text{ Hz}$ memiliki $\cos\phi_1 = 0{,}6$ ($\tan\phi_1 = 1{,}333$). Untuk dinaikkan ke $\cos\phi_2 = 0{,}95$ ($\tan\phi_2 = 0{,}329$), diperlukan $Q_C = 2009\text{ VAR}$ dan $C \approx 132\,\mu\text{F}$. Latihan: Hitung penghematan arus saluran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem kontrol panel kapasitor bank otomatis (APFC) industri (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan penjumlahan daya kompleks Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor koreksi secara seri alih-alih paralel dengan beban induktif.</p>
  </details>
  <details>
  <summary><h3>C. Risiko Koreksi Berlebih (Over-Correction) dan Resonansi Harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa target perbaikan faktor daya umumnya 0,92-0,95 lagging, bukan selalu 1,00.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi bahaya tegangan lebih dan beban kapasitif saat kapasitor tetap terhubung ketika beban mati.</p>
  <h4>Poin bahasan</h4><p>Dampak arus leading berlebih; risiko membentuk tangki resonansi paralel antara $C_{\text{bank}}$ dan induktansi trafo $L_{\text{trafo}}$ pada frekuensi harmonisa ke-5 atau ke-7 [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi berlebih (over-correction): kondisi $Q_C > Q_L$ yang membuat beban berubah sifat menjadi kapasitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi resonansi paralel jaringan-kapasitor: $f_r = \frac{1}{2\pi\sqrt{L_{\text{trafo}} C_{\text{bank}}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika motor $2\text{ kW}$ dimatikan namun kapasitor $132\,\mu\text{F}$ tetap menyala, jaringan tetap menarik arus reaktif $9{,}1\text{ A}$ sepanjang waktu. Latihan: Jelaskan mengapa kapasitor bank harus diputus atau diswitching bertahap mengikuti beban.</p>
  <h4>Batas Cakupan</h4><p>Analisis reaktor detuned 7%/14% secara penuh diserahkan ke Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik kualitas daya pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah kapasitor sebesar mungkin selalu menurunkan arus saluran.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Daya pada Beban Lampu LED dan Catu Daya Switching</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor daya pergeseran (displacement PF) dari faktor daya distorsi akibat gelombang non-sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa arus pulsa non-sinusoidal menghasilkan faktor daya rendah meskipun beda fasa dasarnya mendekati nol.</p>
  <h4>Poin bahasan</h4><p>Arus masukan penyearah jembatan menarik pulsa sempit di puncak sinus; definisi total PF $= \cos\phi_1 \times (I_{1,\text{rms}}/I_{\text{rms}})$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Total Harmonic Distortion arus ($\text{THD}_i$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\text{PF}_{\text{tot}} = \frac{\cos\phi_1}{\sqrt{1 + \text{THD}_i^2}}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Catu daya tanpa PFC memiliki $\cos\phi_1 \approx 1{,}0$ tetapi $\text{THD}_i = 1{,}2$ ($120\%$), sehingga $\text{PF}_{\text{tot}} \approx 0{,}64$. Latihan: Jelaskan mengapa kapasitor paralel biasa tidak bisa memperbaiki faktor daya yang rusak akibat harmonisa.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian Active PFC boost converter (cakupan elektronika daya Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 18 tentang kualitas daya dan harmonisa.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki faktor daya komputer atau lampu LED murah dengan menambahkan kapasitor AC paralel.</p>
  </details>
  <details>
  <summary><h3>E. Studi Hitung Ekonomi-Fisika Koreksi Faktor Daya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan jatuh tegangan kabel dan disipasi rugi panas setelah pemasangan kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi rasio manfaat teknis (penurunan arus dan jatuh tegangan) dari koreksi faktor daya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rugi $I^2 R_{\text{kabel}}$ sebelum dan sesudah koreksi; penurunan $\Delta V_{\text{kabel}}$; penentuan kapasitas optimal [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi penyaluran daya jaringan internal $\eta = P/(P + I^2 R_{\text{kabel}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio rugi panas sesudah vs sebelum: $\frac{P_{\text{rugi,2}}}{P_{\text{rugi,1}}} = \left(\frac{\cos\phi_1}{\cos\phi_2}\right)^2$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan faktor daya dari $0{,}60$ ke $0{,}95$ memangkas rugi panas kabel hingga sekitar $60\%$ ($(0{,}60/0{,}95)^2 \approx 0{,}40$). Latihan: Hitung pengurangan arus total pada beban $10\text{ kW}, 220\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan parameter fisika sederhana tanpa pajak atau inflasi finansial.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan daya AC sebelum memasuki perancangan filter frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitor koreksi mengurangi daya aktif $P$ yang digunakan motor itu sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Rangkaian AC Multi-Loop dan Teorema Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas alat analisis standar untuk rangkaian AC yang memiliki lebih dari satu sumber atau lebih dari satu loop.</p>
  <details>
  <summary><h3>A. Metode Arus Mesh dan Tegangan Simpul dalam Bentuk Fasor</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aljabar linier rangkaian DC ke matriks impedansi dan admitansi kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun sistem persamaan dua loop (mesh) atau dua simpul (node) AC dalam domain fasor.</p>
  <h4>Poin bahasan</h4><p>Hukum Kirchhoff dalam matriks; penggunaan aturan Cramer atau substitusi untuk sistem $2\times 2$ kompleks [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus mesh fasor $\mathbf{I}_1, \mathbf{I}_2$; tegangan simpul fasor $\mathbf{V}_1, \mathbf{V}_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\begin{pmatrix} \mathbf{Z}_{11} & \mathbf{Z}_{12} \\ \mathbf{Z}_{21} & \mathbf{Z}_{22} \end{pmatrix} \begin{pmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{pmatrix} = \begin{pmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{pmatrix}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyelesaikan dua loop AC berisi $R, L,$ dan $C$ bersama satu sumber $10\angle 0^\circ\text{ V}$. Latihan: Tunjukkan bahwa elemen diagonal bernilai positif pada bagian realnya.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada jaringan pasif kecil 2-3 loop untuk menjaga fokus fisika.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi analisis filter bertingkat dan jembatan AC.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa impedansi bersama antar-loop harus dikurangkan saat arah kedua arus mesh berlawanan.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Superposisi pada Sumber Multi-Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan satu-satunya cara sah menganalisis rangkaian linier yang dipacu dua frekuensi berbeda sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan superposisi dengan menghitung respon pada tiap frekuensi secara terpisah lalu menjumlahkannya kembali di domain waktu.</p>
  <h4>Poin bahasan</h4><p>Mengapa fasor tidak boleh dijumlahkan lintas frekuensi; penghitungan ulang $X_L$ dan $X_C$ untuk setiap frekuensi; penjumlahan $i(t) = i_1(t) + i_2(t)$ [S-1], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi domain waktu: $i_{\text{tot}}(t) = I_{\text{DC}} + I_1\sin(\omega_1 t + \phi_1) + I_2\sin(\omega_2 t + \phi_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daya rata-rata lintas frekuensi ortogonal: $P_{\text{tot}} = I_{\text{DC}}^2 R + I_{1,\text{rms}}^2 R + I_{2,\text{rms}}^2 R$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber $v(t) = 5 + 10\sin(100t)\text{ V}$ melewati $R = 10\,\Omega$ seri $C = 1\text{ mF}$. Pada DC, arus nol; pada $\omega = 100$, $X_C = 10\,\Omega$ sehingga $i(t) = 0{,}707\sin(100t + 45^\circ)\text{ A}$. Latihan: Hitung daya rata-rata total.</p>
  <h4>Batas Cakupan</h4><p>Superposisi daya langsung tidak berlaku untuk dua sumber dengan frekuensi yang sama persis.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar memahami filtrasi harmonisa pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung superposisi untuk dua frekuensi lalu menjumlahkan nilai fasornya secara langsung.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Thevenin dan Norton dalam Domain AC</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan jaringan linier rumit di balik dua terminal menjadi satu sumber dan satu impedansi kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\mathbf{V}_{\text{Th}}$ dan $\mathbf{Z}_{\text{Th}}$ untuk rangkaian pembagi reaktif sederhana.</p>
  <h4>Poin bahasan</h4><p>Tegangan rangkaian terbuka $\mathbf{V}_{\text{oc}}$; impedansi dilihat dari terminal keluaran saat semua sumber independen dinonaktifkan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi Thevenin $\mathbf{Z}_{\text{Th}} = R_{\text{Th}} + jX_{\text{Th}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{I}_L = \frac{\mathbf{V}_{\text{Th}}}{\mathbf{Z}_{\text{Th}} + \mathbf{Z}_L}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembagi $R$ dan $C$ menghasilkan $\mathbf{V}_{\text{Th}} = \frac{1/j\omega C}{R + 1/j\omega C}\mathbf{V}_s$ dan $\mathbf{Z}_{\text{Th}} = R \parallel \frac{1}{j\omega C}$. Latihan: Tentukan beban $\mathbf{Z}_L$ agar terjadi transfer daya maksimum.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian linier pada satu frekuensi tunggal.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memprediksi efek pembebanan ketika filter dihubungkan ke rangkaian luar.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\mathbf{Z}_{\text{Th}}$ dengan menjumlahkan seri komponen yang sebenarnya terhubung paralel saat sumber dihubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Alih Frekuensi $H(j\omega)$ dan Magnitudo-Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan notasi formal $H(j\omega) = V_{\text{out}}/V_{\text{in}}$ untuk pembahasan filter di Bab 15 dan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan fungsi alih kompleks, magnitudo $|H(j\omega)|$, dan pergeseran fasa $\angle H(j\omega)$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan aturan pembagi tegangan kompleks; sifat normalisasi $\omega/\omega_c$; konsep pole frekuensi sudut [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih $\mathbf{H}(j\omega) = \mathbf{V}_{\text{out}}/\mathbf{V}_{\text{in}}$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$|\mathbf{H}(j\omega)| = \frac{|\mathbf{V}_{\text{out}}|}{|\mathbf{V}_{\text{in}}|}, \qquad \phi_H(\omega) = \angle\mathbf{V}_{\text{out}} - \angle\mathbf{V}_{\text{in}}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk filter RC lolos rendah, $\mathbf{H}(j\omega) = \frac{1}{1 + j(\omega/\omega_c)}$, sehingga $|H| = 1/\sqrt{1 + (\omega/\omega_c)^2}$ dan $\phi_H = -\arctan(\omega/\omega_c)$. Latihan: Hitung $|H|$ dan $\phi_H$ pada $\omega = 10\omega_c$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Laplace umum $s = \sigma + j\omega$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai sepanjang Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda fasa keluaran saat membandingkan sinyal masukan dan keluaran di osiloskop.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Plot Bode Magnitudo dan Fasa</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara membaca respon frekuensi dalam skala log-log standar rekayasa dan fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambar sketsa asimtotik plot Bode untuk filter orde satu.</p>
  <h4>Poin bahasan</h4><p>Sumbu datar $\log_{10} f$ (dekade/oktaf); sumbu tegak $|H|$ dalam dB; kemiringan roll-off $-20\text{ dB/dekade}$ ($-6\text{ dB/oktaf}$); galat $-3\text{ dB}$ di $f_c$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Dekade: kelipatan 10 kali frekuensi; oktaf: kelipatan 2 kali frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Asimtot frekuensi tinggi orde satu: $|H|_{\text{dB}} \approx -20\log_{10}(f/f_c)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f = 10 f_c$, pelemahan orde satu adalah $-20\text{ dB}$; pada $f = 100 f_c$, $-40\text{ dB}$. Latihan: Sketsa plot Bode fasa dari $0{,}1 f_c$ ($-5{,}7^\circ$) ke $10 f_c$ ($-84{,}3^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Hanya sketsa asimtotik dasar tanpa analisis kestabilan Nyquist/margin fasa.</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan seluruh filter di Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut fasa turun mendadak dari $0^\circ$ ke $-90^\circ$ tepat di $f_c$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Filter Frekuensi Pasif Orde Satu: Lolos Rendah dan Lolos Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep reaktansi dan fungsi alih pada rangkaian RC dan RL sebagai pemilah spektrum frekuensi sederhana.</p>
  <details>
  <summary><h3>A. Filter Lolos Rendah (Low-Pass Filter) RC dan RL</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pelemahan komponen frekuensi tinggi sambil meloloskan DC dan frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang nilai $R, C$ (atau $R, L$) untuk target frekuensi potong $f_c$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Pengambilan keluaran pada $C$ (untuk RC) atau pada $R$ (untuk RL); fungsi alih $|H| = 1/\sqrt{1 + (f/f_c)^2}$; kemiringan $-20\text{ dB/dekade}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi potong $-3\text{ dB}$: $f_c = 1/(2\pi RC)$ (RC) atau $f_c = R/(2\pi L)$ (RL) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{H}_{\text{LP}}(j\omega) = \frac{1}{1 + j(\omega/\omega_c)}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter RC lolos rendah dengan $R = 10\text{ k}\Omega, C = 10\text{ nF}$ memiliki $f_c \approx 1{,}59\text{ kHz}$. Pada $f = 15{,}9\text{ kHz}$, sinyal teredam menjadi $0{,}0995$ ($-20\text{ dB}$). Latihan: Rancang filter lolos rendah dengan $f_c = 100\text{ Hz}$ memakai $C = 1\,\mu\text{F}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter aktif berbasis op-amp (cakupan elektronika Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pembagi tegangan kompleks Bab 4E dan plot Bode Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban beresistansi kecil ke keluaran filter sehingga menggeser $f_c$ secara drastis.</p>
  </details>
  <details>
  <summary><h3>B. Filter Lolos Tinggi (High-Pass Filter) RC dan RL</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penolakan DC dan frekuensi rendah sambil meloloskan frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung respon amplitudo dan fasa filter lolos tinggi RC dan RL.</p>
  <h4>Poin bahasan</h4><p>Pengambilan keluaran pada $R$ (untuk RC) atau pada $L$ (untuk RL); pelemahan frekuensi rendah $+20\text{ dB/dekade}$ menuju $f_c$; fasa mendahului $+90^\circ$ ke $0^\circ$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pemblokir DC (DC-blocking filter) sebagai aplikasi langsung HPF.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{H}_{\text{HP}}(j\omega) = \frac{j(\omega/\omega_c)}{1 + j(\omega/\omega_c)}, \qquad |H_{\text{HP}}| = \frac{f/f_c}{\sqrt{1 + (f/f_c)^2}}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menekan dengung 50 Hz pada jalur audio dengan $R = 10\text{ k}\Omega$ dan target $f_c = 200\text{ Hz}$, diperlukan $C \approx 79{,}6\text{ nF}$. Latihan: Hitung pelemahan sinyal 50 Hz oleh filter tersebut (sekitar $-12{,}3\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk filter pasif orde satu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kapasitor kopling Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal 50 Hz langsung hilang 100% hanya karena $f_c = 200\text{ Hz}$.</p>
  </details>
  <details>
  <summary><h3>C. Efek Pembebanan (Loading Effect) pada Filter Pasif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua tahap filter RC identik yang disambung seri tidak sekadar mengalikan fungsi alihnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung pergeseran frekuensi potong akibat penambahan resistansi beban $R_L$ pada keluaran filter RC.</p>
  <h4>Poin bahasan</h4><p>Teorema Thevenin keluaran filter: $R_{\text{eff}} = R \parallel R_L$; kenaikan $f_c$ akibat $R_{\text{eff}} \lt R$; syarat penyangga $R_L \ge 10 R$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembebanan $R_L/R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan beban $R_L$ paralel terhadap $C$, fungsi alih LPF menjadi $\frac{R_L}{R + R_L} \frac{1}{1 + j\omega(R\parallel R_L)C}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter $R = 10\text{ k}\Omega, C = 10\text{ nF}$ ($f_c = 1{,}59\text{ kHz}$) dibebani $R_L = 10\text{ k}\Omega$; tegangan DC turun menjadi separuh dan $f_c$ melonjak dua kali menjadi $3{,}18\text{ kHz}$. Latihan: Hitung pergeseran jika $R_L = 100\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Penyangga penguat (buffer op-amp) tidak dirancang di buku fisika ini (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan teorema Thevenin Bab 14C secara konkret.</p>
  <h4>Kesalahan umum</h4><p>Merangkai dua filter RC identik ($R, C$) langsung berurutan lalu mengharapkan roll-off $-40\text{ dB/dekade}$ tepat di $f_c$ semula.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan Crossover Audio Pasif Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan satu LPF dan satu HPF untuk memisahkan sinyal bass (woofer) dan treble (tweeter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang crossover orde satu 6 dB/oktaf untuk speaker berimpedansi $R_{\text{spk}}$.</p>
  <h4>Poin bahasan</h4><p>Penentuan frekuensi silang $f_x$; penggunaan $L$ seri untuk woofer ($L = R/(2\pi f_x)$) dan $C$ seri untuk tweeter ($C = 1/(2\pi f_x R)$) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi crossover $f_x$ (Hz) tempat kedua jalur sama-sama turun $-3\text{ dB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$L = \frac{R_{\text{spk}}}{2\pi f_x}, \qquad C = \frac{1}{2\pi f_x R_{\text{spk}}}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk speaker $8\,\Omega$ dan $f_x = 2\text{ kHz}$, diperoleh $L \approx 0{,}64\text{ mH}$ dan $C \approx 9{,}95\,\mu\text{F}$. Latihan: Hitung nilai $L$ dan $C$ untuk speaker $4\,\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan impedansi speaker murni resistif dan konstan terhadap frekuensi (pada kenyataannya kumparan suara bersifat induktif).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan dualitas filter RL dan RC Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitor elektrolit terpolarisasi biasa pada jalur crossover AC speaker.</p>
  </details>
  <details>
  <summary><h3>E. Filter RC sebagai Integrator dan Diferensiator Pendekatan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan antara respon frekuensi dan operasi kalkulus domain waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan syarat frekuensi agar filter LPF bertindak sebagai integrator dan HPF sebagai diferensiator.</p>
  <h4>Poin bahasan</h4><p>LPF sebagai integrator pada $f \gg f_c$ ($v_{\text{out}} \propto \int v_{\text{in}} dt$); HPF sebagai diferensiator pada $f \ll f_c$ ($v_{\text{out}} \propto dv_{\text{in}}/dt$) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat waktu: $RC \gg T$ (integrator) vs $RC \ll T$ (diferensiator).</p>
  <h4>Rumus &amp; prosedur</h4><p>LPF pada $\omega RC \gg 1$: $v_C(t) \approx \frac{1}{RC}\int v_{\text{in}}(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gelombang kotak $1\text{ kHz}$ melewati LPF dengan $f_c = 50\text{ Hz}$ akan berubah mendekati gelombang segitiga. Latihan: Apa bentuk gelombang keluaran jika gelombang segitiga tersebut masuk ke HPF dengan $f_c = 20\text{ kHz}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian integrator/diferensiator aktif op-amp.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan analisis frekuensi AC kembali ke pemahaman domain waktu.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu rangkaian RC sekaligus mengintegrasi pada frekuensi rendah dan mendeferensiasi pada frekuensi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Filter Lolos Pita (Band-Pass) dan Tolak Pita (Band-Stop / Notch)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan resonansi RLC untuk memilih satu pita frekuensi sempit atau membuang satu frekuensi pengganggu spesifik.</p>
  <details>
  <summary><h3>A. Filter Lolos Pita (Band-Pass) RLC Seri</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengambilan tegangan keluaran pada resistor $R$ di dalam loop RLC seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan fungsi alih, frekuensi tengah $f_0$, dan lebar pita $BW$ filter lolos pita RLC.</p>
  <h4>Poin bahasan</h4><p>Keluaran maksimum $|H| = 1$ ($0\text{ dB}$) tepat di $f_0$; pelemahan menuju nol di $f \to 0$ dan $f \to \infty$; hubungan $BW = f_0/Q$ [S-3], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tengah $f_0$ (Hz); pita lolos $f_1 < f < f_2$ (Hz) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{H}_{\text{BP}}(j\omega) = \frac{R}{R + j(\omega L - 1/\omega C)} = \frac{1}{1 + jQ\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Merancang filter lolos pita di $f_0 = 10\text{ kHz}$ dengan $BW = 1\text{ kHz}$ ($Q = 10$) menggunakan $L = 10\text{ mH}$; diperoleh $R = 62{,}8\,\Omega$ dan $C \approx 25{,}3\text{ nF}$. Latihan: Hitung pelemahan pada $f = 5\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis filter Butterworth/Chebyshev orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung resonansi seri Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keluaran di atas $L$ atau $C$ saja ketika menginginkan filter band-pass simetris.</p>
  </details>
  <details>
  <summary><h3>B. Filter Tolak Pita (Band-Stop / Notch) RLC Seri</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengambilan tegangan keluaran gabungan $L + C$ untuk memblokir satu frekuensi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan fungsi alih band-stop dan menjelaskan peran resistansi kawat terhadap kedalaman lekukan (notch depth).</p>
  <h4>Poin bahasan</h4><p>Pada $f_0$, $X_L$ dan $X_C$ saling menghapus sehingga tegangan keluaran di atas pasangan $L-C$ idealnya nol; pelemahan maksimum dibatasi oleh resistansi parasit $R_L$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman notch (notch depth) dalam dB pada $f_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\mathbf{H}_{\text{BS}}(j\omega) = \frac{j(\omega L - 1/\omega C)}{R + j(\omega L - 1/\omega C)}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Notch filter 50 Hz ideal membuang dengung jala-jala. Jika induktor memiliki $R_L = 10\,\Omega$ dan resistor seri $R = 990\,\Omega$, pelemahan maksimum di 50 Hz adalah $10/1000 = -40\text{ dB}$. Latihan: Mengapa notch filter $50\text{ Hz}$ jarang memakai induktor besar di dunia audio?</p>
  <h4>Batas Cakupan</h4><p>Notch aktif Twin-T RC berada di luar cakupan fisika dasar.</p>
  <h4>Keterkaitan</h4><p>Menyajikan komplemen dari filter lolos pita Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengira induktor nyata dapat menghasilkan penolakan tak terhingga ($-\infty\text{ dB}$) di $f_0$.</p>
  </details>
  <details>
  <summary><h3>C. Filter Berbasis Tangki RLC Paralel</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan konfigurasi paralel sebagai band-pass (dipasang shunt) dan band-stop (dipasang seri).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan fungsi filter berdasarkan letak tangki RLC paralel terhadap sumber dan beban.</p>
  <h4>Poin bahasan</h4><p>Tangki paralel di cabang shunt: meloloskan $f_0$ ke beban (impedansi maksimum); tangki paralel di cabang seri: memblokir $f_0$ menuju beban [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi shunt-resonant vs series-trap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan resistor seri $R_s$ dan tangki paralel shunt: $\mathbf{H} = \mathbf{Z}_{\text{tank}}/(R_s + \mathbf{Z}_{\text{tank}})$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah trap 50 kHz dipasang seri untuk menghalangi interferensi sinyal pemancar lokal masuk ke alat ukur. Latihan: Gambarkan skema jika tujuan sebaliknya adalah mengambil sinyal 50 kHz saja.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rangkaian satu tingkat sederhana.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan analisis admitansi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi tangki paralel antara seri dan shunt sehingga justru membuang sinyal yang diinginkan.</p>
  </details>
  <details>
  <summary><h3>D. Filter Kaskade RC (Band-Pass Lebar Pita Besar)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan satu LPF dan satu HPF secara seri untuk memperoleh filter pita lebar ($Q < 0{,}5$) tanpa induktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung pita lolos ketika $f_{c,\text{HP}} \ll f_{c,\text{LP}}$.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan penyangga atau rasio impedansi 10:1 agar tahap kedua tidak membebani tahap pertama; keterbatasan roll-off $-20\text{ dB/dekade}$ di tiap sisi [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pita lebar (wideband filter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang lolos efektif kira-kira dari $f_{c,\text{HP}}$ hingga $f_{c,\text{LP}}$ bila terpisah minimal 1 dekade [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pita suara manusia ($300\text{ Hz} - 3{,}4\text{ kHz}$) dapat dibentuk dari HPF $300\text{ Hz}$ diikuti LPF $3{,}4\text{ kHz}$ dengan impedansi tahap kedua 10 kali lebih besar. Latihan: Hitung nilai komponen jika $R_1 = 1\text{ k}\Omega$ dan $R_2 = 10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat mencapai selektivitas sempit ($Q > 0{,}5$) seperti rangkaian LC.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung Bab 15A-15C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio impedansi 1:1 tanpa buffer sehingga pita tengah melemah signifikan.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kurva Respon Filter Menggunakan Sapuan Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah sistematis memverifikasi kurva Bode filter di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengambil titik data logaritmik untuk memverifikasi $f_0, f_1, f_2, BW$, dan roll-off.</p>
  <h4>Poin bahasan</h4><p>Pengambilan 3-5 titik per dekade di daerah datar dan lebih rapat di sekitar $f_0$; pengamatan beda fasa saluran 1-2 osiloskop; menjaga $V_{\text{in}}$ konstan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Sapuan frekuensi (frequency sweep) manual maupun otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi data: $|H|_{\text{dB}} = 20\log_{10}(V_{\text{out,pp}}/V_{\text{in,pp}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel contoh 8 titik sapuan dari 100 Hz hingga 100 kHz untuk memverifikasi $f_c = 1{,}59\text{ kHz}$ dan kemiringan $-20\text{ dB/dekade}$. Latihan: Tentukan berapa titik minimum yang harus diukur di sekitar puncak $Q = 20$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penganalisis jaringan vektor (VNA) gelombang mikro.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol langsung bagi praktikum akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Tidak memantau ulang tegangan $V_{\text{in}}$ saat melintasi resonansi (resistansi dalam generator menyebabkan $V_{\text{in}}$ turun di puncak arus).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Pemilihan Topologi Filter</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemilihan filter berdasarkan frekuensi kerja, pita lebar, dan kendala komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih di antara RC orde satu, kaskade RC, atau RLC resonan untuk kebutuhan aplikasi spesifik.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan: rentang $Q$, keberadaan induktor, ukuran fisik, dan tingkat roll-off [S-1], [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria seleksi: selektivitas, ukuran, rugi sisipan (insertion loss).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio $Q$: RC $\le 0{,}5$; RLC pasif $0{,}5 - 200$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilih filter untuk pemisah pita suara 300-3400 Hz vs penala sinyal radio 1 MHz ber-$BW = 10\text{ kHz}$. Latihan: Jelaskan alasan praktis di balik masing-masing pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup filter digital (FIR/IIR).</p>
  <h4>Keterkaitan</h4><p>Menutup teori filter sebelum masuk ke studi aplikasi utama di Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksa penggunaan filter LC raksasa untuk memfilter sinyal 10 Hz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi 1: Penala Radio (Tuner) dan Seleksi Kanal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan penerapan langsung resonansi LC dan faktor kualitas $Q$ dalam memilih satu stasiun radio dari banyak gelombang yang diterima antena.</p>
  <details>
  <summary><h3>A. Prinsip Penalaan Kapasitor Variabel pada Pita AM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana mengubah $C$ dengan $L$ tetap menyapu seluruh pita frekuensi radio AM menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rentang nilai kapasitor variabel yang dibutuhkan untuk menala pita AM $530 - 1700\text{ kHz}$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $f_0 \propto 1/\sqrt{C}$; rasio frekuensi $\sim 3{,}2:1$ memerlukan rasio kapasitansi $(3{,}2)^2 \approx 10{,}3:1$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang penalaan (tuning ratio) $f_{\max}/f_{\min} = \sqrt{C_{\max}/C_{\min}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$C = \frac{1}{4\pi^2 f_0^2 L}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan induktor antena ferit $L = 250\,\mu\text{H}$, untuk mencapai $530\text{ kHz}$ dibutuhkan $C_{\max} \approx 361\text{ pF}$ dan untuk $1700\text{ kHz}$ dibutuhkan $C_{\min} \approx 35\text{ pF}$. Latihan: Cek rentang bila dipakai $L = 180\,\mu\text{H}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya bagian rangkaian penala pasif LC; tidak membahas mixer, detektor, atau amplifier radio (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8A dan Bab 9C dalam sistem nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan rentang frekuensi cukup dengan menggandakan rentang kapasitansi (sebenarnya harus dikuadratkan).</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Perubahan C terhadap Lebar Pita di Ujung Pita AM</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan fenomena menarik bahwa selektivitas penala LC sederhana tidak seragam di seluruh pita AM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa bandwidth tetap konstan ($R/2\pi L$) sementara $Q$ berubah di ujung atas dan bawah pita AM.</p>
  <h4>Poin bahasan</h4><p>Pada $R$ tetap, $BW = R/(2\pi L)$ tidak bergantung $C$; namun $Q = f_0/BW$ menjadi tiga kali lebih tinggi di $1700\text{ kHz}$ dibanding $530\text{ kHz}$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas efektif sebagai fungsi frekuensi penalaan $Q(f_0) = 2\pi f_0 L / R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$BW = \frac{R}{2\pi L} = \text{konstan}, \qquad Q(f_0) = \frac{f_0}{BW}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $L = 250\,\mu\text{H}$ dan $R = 15\,\Omega$, maka $BW \approx 9{,}55\text{ kHz}$ di seluruh pita; $Q \approx 55$ di $530\text{ kHz}$ dan $Q \approx 178$ di $1700\text{ kHz}$. Latihan: Diskusikan dampak efek kulit yang membuat $R$ ikut naik di frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur superheterodin (frekuensi antara IF konstan) hanya disinggung sebagai solusi industri.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan sifat $BW$ Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $Q$ penala LC tetap konstan saat kapasitor variabel diputar.</p>
  </details>
  <details>
  <summary><h3>C. Kopling Induktif Antena dan Penghindaran Beban Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggunaan kumparan sekunder kecil (pickup coil) untuk menjaga $Q$ rangkaian penala tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan peran rasio lilitan transformator RF mini dalam menjaga selektivitas.</p>
  <h4>Poin bahasan</h4><p>Penggunaan lilitan tap/sekunder berjumlah kecil untuk mencocokkan impedansi rendah ke tangki paralel berimpedansi tinggi [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi refleksi beban $R_{\text{ref}} = (N_1/N_2)^2 R_{\text{beban}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $N_1/N_2 = 10$, beban $50\,\Omega$ terlihat sebagai $5\text{ k}\Omega$ paralel terhadap tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghubungkan headphone $32\,\Omega$ langsung ke tangki paralel meruntuhkan $Q$ menjadi kurang dari 1; dengan tap 1:10, beban terpantul menjadi $3{,}2\text{ k}\Omega$. Latihan: Hitung pengaruhnya terhadap bandwidth.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika propagasi gelombang radio atmosfer (milik rumpun Gelombang EM).</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep refleksi beban Buku 45 Bab 15 dengan resonansi paralel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan beban berimpedansi rendah langsung di puncak tangki LC.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Parasit dan Batas Atas Frekuensi Penala</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kapasitansi antar-lilitan dan kapasitansi tangan/kabel yang mengganggu penalaan di atas beberapa MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan pergeseran frekuensi resonansi akibat tambahan kapasitansi parasit $C_p$.</p>
  <h4>Poin bahasan</h4><p>Penambahan $C_{\text{tot}} = C_{\text{var}} + C_p$; efek paling parah saat $C_{\text{var}}$ disetel minimum (ujung frekuensi tinggi) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi liar (stray capacitance) $C_p$ (umumnya $5-20\text{ pF}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$f_0 = \frac{1}{2\pi\sqrt{L(C_{\text{var}} + C_p)}}$$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada contoh 17A ($C_{\min} = 35\text{ pF}$), tambahan $C_p = 15\text{ pF}$ mengubah $C_{\text{tot}}$ menjadi $50\text{ pF}$ sehingga frekuensi maksimum anjlok dari $1700\text{ kHz}$ ke $1423\text{ kHz}$. Latihan: Sebutkan cara meminimalkan $C_p$ saat merangkai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan PCB mikrostrip RF.</p>
  <h4>Keterkaitan</h4><p>Membekali praktikan menghadapi perbedaan angka teori vs pengukuran pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitansi parasit hanya signifikan pada nilai $C$ besar.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan: Sistem Penerima Lengkap dan Gelombang EM</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara fisika rangkaian AC dengan ilmu gelombang EM dan teknik elektronika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memetakan mana bagian sistem radio yang merupakan fisika rangkaian AC dan mana yang diserahkan ke cabang/bidang lain.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara analisis tangki LC (Buku 46), perambatan gelombang EM/antena (rumpun Gelombang EM), serta penguat RF/demodulator/speaker (Bidang 04 KELISTRIKAN) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas antarmuka disiplin fisika vs rekayasa elektronika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal induksi antena dimodelkan cukup sebagai sumber tegangan AC kecil $v_s(t) = V_s\sin(\omega t)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Susun diagram blok penerima radio dan beri warna berbeda antara blok yang dianalisis memakai hukum Buku 46 dan blok yang memakai Bidang 04. Latihan: Sebutkan 2 topik gelombang EM yang tidak dibahas di buku ini.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan resmi Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menyambung transisi ke rumpun Gelombang Elektromagnetik dan Radiasi di cabang yang sama.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan tegangan di tangki LC sama dengan analisis radiasi medan jauh antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi 2: Kualitas Daya (Power Quality) dan Harmonisa Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan masalah kualitas daya modern akibat beban non-linier dan cara filter AC pasif mengatasinya secara konseptual.</p>
  <details>
  <summary><h3>A. Beban Linier vs Non-Linier dan Asal-Usul Harmonisa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana perangkat berpenyearah mengubah gelombang arus sinus menjadi pulsa terdistorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan bentuk gelombang arus beban linier (pemanas, motor induksi) dari beban non-linier (charger, komputer, inverter).</p>
  <h4>Poin bahasan</h4><p>Pengertian harmonisa sebagai komponen frekuensi kelipatan bulat ($f_h = h f_1$, mis. 150 Hz, 250 Hz, 350 Hz pada 50 Hz); keberadaan arus harmonisa ganjil dominan [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonisa ke-$h$: komponen sinusoidal pada frekuensi $h\cdot f_1$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$i(t) = I_{1,0}\sin(\omega_1 t + \phi_1) + \sum_{h=2}^\infty I_{h,0}\sin(h\omega_1 t + \phi_h)$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem 50 Hz, harmonisa ke-3 adalah 150 Hz, ke-5 adalah 250 Hz, dan ke-7 adalah 350 Hz. Latihan: Hitung frekuensi harmonisa ke-3 dan ke-5 pada jaringan 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan koefisien deret Fourier secara penuh untuk setiap topologi penyearah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan bahasan total PF pada Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya gelombang tegangan yang dapat terdistorsi (arus beban non-linier justru paling sering terdistorsi).</p>
  </details>
  <details>
  <summary><h3>B. Total Harmonic Distortion (THD) dan Nilai RMS Gabungan</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi tingkat distorsi gelombang menggunakan satu angka persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\text{THD}_i$ dan $I_{\text{rms,tot}}$ dari komponen fundamental dan beberapa harmonisa.</p>
  <h4>Poin bahasan</h4><p>Rumus kuadratur RMS lintas frekuensi ortogonal; hubungan $\text{THD} = \sqrt{\sum_{h\ge 2} I_h^2}/I_1$; dampak terhadap panas ekstra di kabel dan trafo [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Distorsi harmonisa total (THD, %).</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\text{THD}_i = \frac{\sqrt{I_2^2 + I_3^2 + I_4^2 + \cdots}}{I_1}, \qquad I_{\text{rms,tot}} = I_1\sqrt{1 + \text{THD}_i^2}$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus fundamental $I_1 = 10\text{ A}$, harmonisa ke-3 $= 3\text{ A}$, ke-5 $= 4\text{ A}$; maka $\text{THD}_i = 5/10 = 50\%$ dan $I_{\text{rms,tot}} \approx 11{,}18\text{ A}$ (rugi panas naik 25%). Latihan: Hitung $I_{\text{rms,tot}}$ bila $\text{THD}_i = 10\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ambang regulasi IEEE 519 secara mendetail (cakupan rekayasa tenaga Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan superposisi multi-frekuensi Bab 14B ke penilaian kualitas daya.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan amplitudo harmonisa secara linier ($3 + 4 = 7\text{ A}$) alih-alih kuadratur ($\sqrt{3^2+4^2} = 5\text{ A}$).</p>
  </details>
  <details>
  <summary><h3>C. Dampak Reaktansi dan Harmonisa pada Kapasitor dan Transformator</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kapasitor sangat rentan terhadap arus harmonisa frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan peningkatan arus kapasitor pada harmonisa tinggi ($X_C \propto 1/h$) dan peningkatan rugi eddy pada transformator.</p>
  <h4>Poin bahasan</h4><p>Arus harmonisa ke-5 melihat reaktansi kapasitor 5 kali lebih kecil dibanding fundamental; peningkatan rugi inti eddy $\propto h^2$ (rujukan Buku 45 Bab 13B) [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor beban berlebih termal (thermal overload) akibat harmonisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$X_C(h f_1) = \frac{X_C(f_1)}{h}, \qquad X_L(h f_1) = h X_L(f_1)$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tegangan distorsi harmonisa ke-7 sebesar hanya 5% dari tegangan dasar dapat menarik arus kapasitor sebesar $7\times 5\% = 35\%$ arus dasar. Latihan: Jelaskan mengapa induktor seri kecil dipasang di depan kapasitor bank (detuned reactor).</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis fisika dasar tanpa perhitungan derating K-factor trafo industri.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan konsep $X_L, X_C$ Bab 2 dengan rugi inti Buku 45.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitor koreksi daya selalu kebal terhadap gangguan frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Filter Harmonisa Pasif (Series-Tuned Trap)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pemakaian filter lolos pita seri RLC yang ditala tepat pada satu frekuensi harmonisa pengganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan $L$ dan $C$ untuk membuat jalur shunt berimpedansi sangat rendah pada harmonisa ke-5 atau ke-7.</p>
  <h4>Poin bahasan</h4><p>Pemasangan cabang RLC seri ke ground yang ditala sedikit di bawah frekuensi harmonisa (mis. $4{,}7 f_1$ untuk harmonisa ke-5); peran ganda sebagai penyuplai daya reaktif di $f_1$ [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Filter harmonisa ditala tunggal (single-tuned passive harmonic filter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f_r = h f_1$: $LC = \frac{1}{(2\pi h f_1)^2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk meredam harmonisa ke-5 ($250\text{ Hz}$) pada jaringan 50 Hz memakai $C = 100\,\mu\text{F}$, diperlukan $L \approx 4{,}05\text{ mH}$. Latihan: Periksa nilai $X_C$ dan $X_L$ pada frekuensi fundamental $50\text{ Hz}$ (bersifat kapasitif!).</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter harmonisa aktif berbasis inverter adalah cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8 (resonansi seri) dengan Bab 13 (koreksi faktor daya).</p>
  <h4>Kesalahan umum</h4><p>Menyetel filter pasif tepat sama persis tanpa memperhitungkan toleransi komponen yang dapat menggesernya ke resonansi paralel berbahaya.</p>
  </details>
  <details>
  <summary><h3>E. Gangguan Kualitas Daya Lain: Voltage Sag, Swell, dan Flicker</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan secara ringkas kategori gangguan tegangan AC selain harmonisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan tegangan kedip (sag), lonjakan (swell), dan transien singkat dari durasi serta amplitudonya.</p>
  <h4>Poin bahasan</h4><p>Definisi voltage sag (penurunan sementara 10-90% selama 0,5 siklus hingga 1 menit); swell (kenaikan >110%); gangguan pada catu daya dan motor [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kedip tegangan (voltage sag) dan lonjakan tegangan (voltage swell).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi persentase deviasi tegangan: $\%\Delta V = \frac{V_{\text{rms}} - V_{\text{nom}}}{V_{\text{nom}}}\times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat motor pompa besar dinyalakan, arus start tinggi menimbulkan jatuh tegangan di impedansi saluran sehingga tegangan rumah turun sementara dari $220\text{ V}$ menjadi $185\text{ V}$ (sag $-15{,}9\%$). Latihan: Sebutkan perbedaan sag dengan pemadaman total (interruption).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian kekebalan EMC IEC 61000-4 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan spektrum dasar kualitas daya AC.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua gangguan lampu berkedip sebagai masalah harmonisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kesalahan Umum, Validasi Numerik, dan Intuisi Rangkaian AC</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering ditemui dalam analisis AC beserta daftar periksa cepat untuk memverifikasi kewajaran setiap jawaban.</p>
  <details>
  <summary><h3>A. Daftar Kesalahan Konseptual Utama dalam Rangkaian AC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan enam kekeliruan klasik yang muncul sejak nilai RMS hingga daya AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendeteksi dan memperbaiki enam kesalahan konseptual AC secara cepat.</p>
  <h4>Poin bahasan</h4><p>(1) Penjumlahan skalar tegangan $V_R + V_L + V_C$; (2) mencampur RMS dan puncak; (3) lupa tanda $-j$ untuk $X_C$; (4) membagi $V^2/R$ untuk daya di luar resonansi; (5) salah kuadran $\arctan$; (6) mengabaikan efek pembebanan [S-4], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kesalahan konseptual domain frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: $V_R^2 + (V_L - V_C)^2 = V_s^2$; $0 \le \cos\phi \le 1$; $P \le S$ [S-6], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang mahasiswa melaporkan $V_s = 10\text{ V}$, $V_R = 6\text{ V}$, $V_L = 8\text{ V}$, dan $P = 100\text{ W}$ dengan $S = 80\text{ VA}$; identifikasi pelanggaran $P > S$. Latihan: Perbaiki dua contoh hitungan keliru lainnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada rangkaian AC linier satu fasa.</p>
  <h4>Keterkaitan</h4><p>Merangkum peringatan kesalahan dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka kalkulator tanpa uji batas fisis.</p>
  </details>
  <details>
  <summary><h3>B. Validasi melalui Uji Batas Frekuensi Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas $f \to 0$ dan $f \to \infty$ sebagai penangkap kesalahan aljabar paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji setiap rumus impedansi dan fungsi alih menggunakan dua batas frekuensi ekstrem.</p>
  <h4>Poin bahasan</h4><p>Pengecekan batas DC ($\omega \to 0$) dan batas frekuensi tinggi ($\omega \to \infty$) pada fungsi alih; konsistensi fisik dengan intuisi Bab 2C [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode uji asimtotik (limiting-case check).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk filter lolos rendah ideal: $\lim_{\omega\to 0} |H| = 1$ dan $\lim_{\omega\to\infty} |H| = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika penurunan fungsi alih LPF Anda malah menghasilkan $0$ saat $\omega \to 0$, pasti komponen keluaran tertukar. Latihan: Terapkan uji batas ekstrem pada rumus resonansi paralel Bab 11D.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat mendeteksi kesalahan faktor numerik konstan seperti lupa angka $2\pi$.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali Bab 2C ke tahap verifikasi analitik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan batas karena merasa sudah mahir manipulasi aljabar kompleks.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Konsistensi Dimensi dan Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap suku penjumlahan memiliki dimensi ohm, siemens, volt, atau watt yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memverifikasi dimensi $\omega L$, $1/(\omega C)$, $1/\sqrt{LC}$, $Q$, dan $\cos\phi$.</p>
  <h4>Poin bahasan</h4><p>Pembuktian $[\omega L] = (\text{s}^{-1})(\Omega\cdot\text{s}) = \Omega$; $[1/(\omega C)] = \Omega$; $[Q] = 1$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip homogenitas dimensional persamaan AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: $[\omega R C] = \text{s}^{-1}\cdot\Omega\cdot(\text{s}/\Omega) = 1$ (tak berdimensi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Periksa rumus $f_0 = 1/(2\pi\sqrt{LC})$ dan tunjukkan mengapa satuan $L$ (mH) dan $C$ ($\mu$F) harus diubah dulu ke H dan F sebelum dihitung. Latihan: Verifikasi satuan $R_d = L/(R_L C)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memeriksa faktor tak berdimensi seperti $2$ atau $\sqrt{2}$.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan panduan satuan SI Buku 45 Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $C$ dalam $\mu$F langsung ke $1/(2\pi\sqrt{LC})$.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Memilih Metode Solusi: Trigonometri, Fasor, atau Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih alat tercepat sesuai tingkat kerumitan rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan kapan cukup memakai segitiga impedansi sederhana vs aljabar kompleks penuh.</p>
  <h4>Poin bahasan</h4><p>Rangkaian satu loop/paralel sederhana (segitiga impedansi/fasor); campuran seri-paralel (aljabar kompleks); multi-frekuensi (superposisi domain waktu) [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi pemilihan metode analitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan: tunggal frekuensi + campuran $\to$ kompleks; tunggal frekuensi + seri/paralel $\to$ segitiga fasor [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tunjukkan betapa jauh lebih cepat memakai admitansi kompleks dibanding rumus trigonometri untuk tiga cabang paralel RL/RC. Latihan: Tentukan metode terbaik untuk sinyal DC + 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian non-linier tidak dapat diselesaikan dengan fasor sama sekali.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perkakas Bab 1 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai aljabar kompleks untuk komponen dioda/penyearah non-linier.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Bahaya Listrik AC dalam Eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Menekankan batas tegangan aman laboratorium fisika dan bahaya referensi ground osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyusun prosedur kerja aman saat mengukur rangkaian AC.</p>
  <h4>Poin bahasan</h4><p>Penggunaan sumber AC tegangan rendah ($\le 12-24\text{ V}_{\text{rms}}$) atau generator fungsi; larangan menyambung klip ground osiloskop ke fasa jala-jala; pengecekan rating tegangan kapasitor [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran diferensial dan penggunaan transformator isolasi (Buku 45 Bab 16A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan uji puncak pada kapasitor di dekat resonansi: $V_{C,\text{peak}} = \sqrt{2} Q V_{s,\text{rms}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sumber resonansi hanya $10\text{ V}_{\text{rms}}$ namun $Q = 30$, maka tegangan puncak kapasitor mencapai $424\text{ V}$ yang berisiko menyetrum dan merusak kapasitor 50 V. Latihan: Sebutkan 3 tindakan keselamatan sebelum menyalakan daya.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan keselamatan instalasi PLN bertegangan tinggi (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keamanan praktikan menuju eksperimen akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira sumber tegangan rendah 10 V selalu aman tanpa memperhitungkan pembesaran tegangan resonansi $Q V_s$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Laboratorium: Pengukuran Impedansi dan Resonansi RLC</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh konsep buku ke dalam satu protokol eksperimen karakterisasi rangkaian AC yang lengkap dan terverifikasi.</p>
  <details>
  <summary><h3>A. Perancangan Rangkaian Uji RLC Seri Berdaya Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai komponen aman agar frekuensi resonansi berada pada rentang audio yang mudah diamati osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang kit uji RLC seri dengan $f_0$ di kisaran $1 - 10\text{ kHz}$ dan $Q$ terukur ($5 - 20$).</p>
  <h4>Poin bahasan</h4><p>Pemilihan $L, C$ (kapasitor film stabil non-polar), dan resistor sensor arus $R_s$; estimasi resistansi dalam kawat $R_L$ dan generator fungsi $50\,\Omega$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Resistansi total pengujian $R_{\text{tot}} = R_s + R_L + R_{\text{gen}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target $f_0 = \frac{1}{2\pi\sqrt{LC}}$ dan prediksi $Q = \frac{1}{R_{\text{tot}}}\sqrt{\frac{L}{C}}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $L = 10\text{ mH}$, $C = 100\text{ nF}$, $R_s = 22\,\Omega$, $R_L = 8\,\Omega$, $R_{\text{gen}} = 50\,\Omega$: prediksi $f_0 \approx 5{,}03\text{ kHz}$, $Q \approx 3{,}95$, dan $BW \approx 1{,}27\text{ kHz}$. Latihan: Tentukan ukuran $C$ untuk menggeser $f_0$ menjadi $2\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Daya sinyal dibatasi skala generator fungsi laboratorium ($\sim 1-5\text{ V}_{\text{pp}}$).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8, Bab 9, dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitor elektrolit terpolarisasi di dalam rangkaian uji AC.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Pengukuran Magnitudo Arus dan Sudut Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan osiloskop dua kanal untuk menangkap tegangan sumber dan tegangan resistor sensor secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengukur $I_{\text{rms}}(f)$ dan $\phi(f)$ dari selisih waktu dua jejak osiloskop.</p>
  <h4>Poin bahasan</h4><p>Penggunaan $v_R(t)$ sebagai proksi arus (sefasa dengan arus); pengukuran $\Delta t$ antar-persilangan nol; verifikasi tanda leading/lagging [S-1], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fasa eksperimental $\phi = 360^\circ f \Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$I_{\text{rms}} = \frac{V_{R,\text{rms}}}{R_s}, \qquad |Z| = \frac{V_{s,\text{rms}}}{I_{\text{rms}}}$$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f = 6\text{ kHz}$, jika tegangan sumber mendahului $v_R$ sebesar $15\,\mu\text{s}$, maka $\phi = +32{,}4^\circ$ (bersifat induktif). Latihan: Buat tabel kolom pencatatan data 15 baris di sekitar $f_0$.</p>
  <h4>Batas Cakupan</h4><p>Menempatkan klip ground kedua probe di simpul bersama yang sama agar tidak terjadi hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 1B dan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menjepit klip ground probe kedua di kaki tengah antara induktor dan kapasitor (menyebabkan hubung singkat melalui tanah osiloskop).</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi $f_0, f_1, f_2, BW$, dan Faktor Q dari Data</h3></summary>
  <p><strong>Catatan:</strong> Menentukan parameter kunci resonansi baik dari kurva amplitudo maupun dari titik silang nol fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengolah data pengukuran untuk menghitung $f_0$, $Q_{\text{ukur}}$, dan membandingkannya dengan prediksi teori.</p>
  <h4>Poin bahasan</h4><p>Pencarian $f_0$ dari $\phi = 0$; pencarian $f_1, f_2$ saat $I = 0{,}707 I_{\max}$; cek silang $\sqrt{f_1 f_2} \approx f_0$; hitung $Q = f_0/(f_2 - f_1)$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif eksperimen terhadap model teoritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\%\text{galat} = \frac{|Q_{\text{ukur}} - Q_{\text{teori}}|}{Q_{\text{teori}}}\times 100\%$$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran memberi $f_0 = 5{,}00\text{ kHz}$, $f_1 = 4{,}38\text{ kHz}$, dan $f_2 = 5{,}70\text{ kHz}$; cek $\sqrt{f_1 f_2} \approx 5{,}00\text{ kHz}$, $BW = 1{,}32\text{ kHz}$, $Q_{\text{ukur}} \approx 3{,}79$ (galat $\sim 4\%$ dari teori). Latihan: Identifikasi sumber rugi ekstra yang menjelaskan $Q_{\text{ukur}} < Q_{\text{teori}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi kurva Lorentzian non-linier perangkat lunak lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menguji secara nyata Bab 9B dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi pabrik kapasitor ($\pm 5\%$ hingga $\pm 10\%$) saat menilai galat $f_0$.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Pembesaran Tegangan dan Pengujian Tangki Paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengamati langsung $V_L, V_C > V_s$ pada seri serta minimum arus pada konfigurasi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendemonstrasikan pembesaran tegangan resonansi seri dan anti-resonansi paralel dengan aman.</p>
  <h4>Poin bahasan</h4><p>Pengukuran $V_R, V_L, V_C$ di $f_0$ dan verifikasi $V_R^2 + (V_L - V_C)^2 \approx V_s^2$; penyusunan ulang komponen menjadi paralel untuk mengamati $I_{\min}$ [S-3], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi hukum KVL fasor di kondisi resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek eksak di resonansi: $V_L \approx V_C \approx Q V_s$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_s = 1{,}0\text{ V}_{\text{rms}}$ dan $Q = 3{,}8$, tegangan di atas induktor maupun kapasitor mencapai $\approx 3{,}8\text{ V}_{\text{rms}}$ meskipun tegangan sumber tetap $1{,}0\text{ V}_{\text{rms}}$. Latihan: Jelaskan perbedaan bacaan $V_L$ dan $V_C$ jika induktor memiliki resistansi kawat $R_L$ signifikan.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan input tegangan kecil agar tegangan $V_C$ tetap di bawah batas rating.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7C dan Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung selisih $|V_L - V_C| = 0$ lalu menganggap $V_L$ dan $V_C$ masing-masing bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Daya, Faktor Daya, dan Koreksi Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Mengamati langsung penurunan arus total setelah kapasitor koreksi dihubungkan paralel ke beban RL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\cos\phi$ dari beda fasa sebelum dan sesudah pemasangan kapasitor koreksi.</p>
  <h4>Poin bahasan</h4><p>Pengujian beban RL sederhana; pengukuran penurunan $\phi$ dan $I_{\text{tot}}$ saat kapasitor $C_{\text{kor}}$ ditambahkan paralel; verifikasi kesamaan daya aktif $P$ [S-6], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi arus sebelum vs sesudah koreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$$\text{PF} = \cos\phi = \frac{P}{V_{\text{rms}} I_{\text{rms}}}$$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban RL ($R = 100\,\Omega, L = 0{,}3\text{ H}$) pada $50\text{ Hz}$ memiliki $\phi \approx 43{,}3^\circ$ ($\cos\phi \approx 0{,}73$); penambahan kapasitor paralel $C \approx 16\,\mu\text{F}$ menurunkan arus total secara nyata mendekati $\cos\phi \approx 1$. Latihan: Cek pergeseran fasa setelah koreksi.</p>
  <h4>Batas Cakupan</h4><p>Skala tegangan rendah laboratorium; bukan instalasi listrik tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi secara eksperimental seluruh teori Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan tegangan beban naik dua kali saat kapasitor koreksi dipasang paralel.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis Akhir Buku 46 dan Jembatan ke Buku 47</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta konsep keseluruhan rangkaian AC dan mengarahkan pembaca menuju studi kasus motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merangkum hubungan utuh antara $R, L, C, \omega, Z, \phi, P, Q, S, BW$, dan faktor kualitas serta menyiapkan pemahaman menuju Buku 47.</p>
  <h4>Poin bahasan</h4><p>Peta konsep terpadu rangkaian AC; daftar periksa laporan laboratorium lengkap; transisi ke Buku 47 (Studi Kasus Magnetostatika: Merancang Motor Listrik Sederhana) yang memanfaatkan prinsip elektromagnetik dan GGL balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi lintas-bab seluruh kajian rangkaian arus bolak-balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan konsistensi akhir: $S^2 = P^2 + Q^2$ dan $\omega_0 = \sqrt{\omega_1\omega_2} = 1/\sqrt{LC}$ [S-3], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Susun lembar ringkasan formula satu halaman berisi segitiga impedansi, segitiga daya, rumus resonansi seri/paralel, dan filter orde satu. Latihan: Identifikasi 3 konsep dari Buku 45-46 yang relevan pada analisis motor listrik sederhana di Buku 47.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ulang teori transformator penuh (Buku 45), gelombang EM (rumpun berikutnya), atau desain elektronika aktif (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menutup tuntas cakupan Buku 46 dan membuka langkah ke Buku 47 (penutup rumpun Magnetostatika dan Induksi).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan bab resonansi, filter, dan faktor daya sebagai topik terpisah padahal seluruhnya berakar pada sifat yang sama: impedansi kompleks $Z(\omega)$.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<ol>
<li><strong>[S-1] Ling, S. J., Moebs, W., & Sanny, J. (2016; edisi web 2026).</strong> University Physics Volume 2, Chapter 15: Alternating-Current Circuits. Houston, TX: OpenStax, Rice University. ISBN 978-1-947172-21-0. Tautan: <a href="https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/15%3A_Alternating-Current_Circuits">https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax)/15%3A_Alternating-Current_Circuits</a></li>
<li><strong>[S-2] Ling, S. J., Moebs, W., & Sanny, J. (2016; edisi web 2026).</strong> University Physics Volume 2, Section 15.1: AC Sources. Houston, TX: OpenStax, Rice University. Tautan: <a href="https://openstax.org/books/university-physics-volume-2/pages/15-1-ac-sources">https://openstax.org/books/university-physics-volume-2/pages/15-1-ac-sources</a></li>
<li><strong>[S-3] Ling, S. J., Moebs, W., & Sanny, J. (2016; edisi web 2026).</strong> University Physics Volume 2, Section 15.5: Resonance in an AC Circuit. Houston, TX: OpenStax, Rice University. Tautan: <a href="https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit">https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit</a></li>
<li><strong>[S-4] OpenStax (2016; edisi web 2026).</strong> University Physics Volume 2, Chapter 15 Summary (Simple AC, RLC Series, Power, and Resonance). Tautan: <a href="https://openstax.org/books/university-physics-volume-2/pages/15-summary">https://openstax.org/books/university-physics-volume-2/pages/15-summary</a></li>
<li><strong>[S-5] Nave, R. / Georgia State University (diakses 2026).</strong> HyperPhysics: RLC Series Circuit (Impedance, Phase Angle, and Resonance). Tautan: <a href="http://hyperphysics.phy-astr.gsu.edu/hbase/electric/rlcser.html">http://hyperphysics.phy-astr.gsu.edu/hbase/electric/rlcser.html</a></li>
<li><strong>[S-6] Nave, R. / Georgia State University (diakses 2026).</strong> HyperPhysics: Power in AC Circuits (Instantaneous and Average Power). Tautan: <a href="http://hyperphysics.phy-astr.gsu.edu/hbase/electric/powerac.html">http://hyperphysics.phy-astr.gsu.edu/hbase/electric/powerac.html</a></li>
<li><strong>[S-7] Nave, R. / Georgia State University (diakses 2026).</strong> HyperPhysics: Power Factor for AC Power and Power Factor Correction. Tautan: <a href="http://hyperphysics.phy-astr.gsu.edu/hbase/electric/powfac.html">http://hyperphysics.phy-astr.gsu.edu/hbase/electric/powfac.html</a></li>
</ol>
</details>
