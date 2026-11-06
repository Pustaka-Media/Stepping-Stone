# Catatan Riset Mendalam — Buku 08: Aproksimasi Linear, Diferensial, dan Teorema Nilai Rata-Rata

## 1. Posisi Pedagogis & Penutup Puncak Rumpun 01
- **Peran dalam Rumpun 01:** Buku pamungkas Rumpun 01 yang menyatukan **tiga puncak kalkulus diferensial satu variabel**:
  1. **Aproksimasi lokal & numerik** (linearisasi $L(x)$, diferensial $dy$ & perambatan galat pengukuran, polinomial kuadratik/orde rendah lokal, serta iterasi akar **Metode Newton–Raphson**);
  2. **Fondasi teoretis jembatan lokal-ke-global** (**Teorema Rolle**, **Teorema Nilai Rata-Rata Lagrange**, **Teorema Nilai Rata-Rata Cauchy**, teorema pemagaran pertidaksamaan turunan, dan batas galat sisa Lagrange orde rendah $|R_1(x)|, |R_2(x)|$);
  3. **Evaluasi limit lanjut berbasis turunan** (**ketujuh Bentuk Tak Tentu**, **Aturan L'Hôpital**, tiga perangkap kegagalannya, serta **hierarki laju pertumbuhan fungsi asimtotik**).
- **Koreksi Tegas atas Draf Lama (`Blueprint Buku 08.md`):**
  1. Draf lama adalah kerangka kosong (`0` brief), **melewatkan 100% Bentuk Tak Tentu & Aturan L'Hôpital** (padahal diwajibkan eksplisit oleh catatan cakupan Buku 08!), dan membocorkan kekonvergenan deret Taylor tak hingga di Bab 15 (milik `Buku 32`).
  2. Rekonstruksi kita membangun **20 bab penuh (`118` subbab, variasi `5–7`)** dengan batas tajam: aproksimasi polinomial dibatasi pada **orde hingga $n \in \{1, 2, 3\}$ beserta rumus sisa Lagrange** tanpa deret kuasa tak hingga.

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Linearisasi Relativistik GPS & Batas Galat Non-Melingkar via MVT (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 9, `CLP1` `clp_applications_notes.tex` `L3333–L3440`):**
   - Dilatasi waktu jam atom satelit GPS $T(1 - v^2/c^2)^{-1/2} \approx T\left(1 + \frac{1}{2}\frac{v^2}{c^2}\right)$ memberi koreksi harian mikrodetik yang krusial bagi akurasi meter navigasi bumi, sementara batas galat sisa kuadratik membuktikan suku berikutnya $\sim 10^{-20}$ aman diabaikan!
   - Tekankan peringatan `CLP1 L3425–L3440`: saat membatasi galat hampiran $e^{0.1}$, **jangan menulis batas melingkar $|R(0.1)| \le \frac{1}{10}e^{0.1}$**, melainkan gunakan batas atas rasional eksplisit $e < 3$ sehingga $|R_1(0.1)| \le \frac{3}{2}(0.1)^2 = 0.015$!
2. **Hipotesis Minimal Teorema Rolle, MVT Lagrange, dan MVT Cauchy (`Mathlib4` `Rolle.lean` `L54–L74`, `APEX5` `03_Mean_Value_Theorem.tex` `L25–L76`):**
   - Tunjukkan dua contoh penyangkal tajam pada $[-1, 1]$ (`APEX5 L25–L50`): $f_1(x) = 1/x^2$ gagal karena tak kontinu di $0$; $f_2(x) = |x|$ gagal karena tak terdiferensialkan di titik dalam $0$; **sebaliknya $f_3(x) = \sqrt{1-x^2}$ TETAP MEMENUHI Teorema Rolle pada $[-1,1]$** meskipun turunannya meledak di kedua titik ujung $\pm 1$, karena keterdiferensialan hanya disyaratkan pada selang terbuka $(-1,1)$!
   - Jelaskan mengapa pembuktian MVT Cauchy **tidak boleh** membagi langsung dua persamaan MVT biasa $\frac{f(b)-f(a)}{g(b)-g(a)} = \frac{f'(c_1)}{g'(c_2)}$ sebab pada umumnya $c_1 \neq c_2$! Konstruksi fungsi bantu $h(x) = [f(b)-f(a)]g(x) - [g(b)-g(a)]f(x)$ pada Teorema Rolle menghasilkan **satu titik $c \in (a,b)$ yang sama** untuk $f'(c)$ dan $g'(c)$!
3. **Metode Newton–Raphson: Penggandaan Digit Kuadratik vs Siklus Periodik Gagal (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 13, `CLP1` `clp_root_finding.tex` `L440–L545`):**
   - Barisan pecahan eksak $x_{k+1} = \frac{1}{2}x_k + \frac{3}{2x_k}$ untuk $\sqrt{3}$ dari $x_0 = 1$:
     $$x_0 = 1,\quad x_1 = 2,\quad x_2 = \frac{7}{4},\quad x_3 = \frac{97}{56},\quad x_4 = \frac{18817}{10864}$$
     dengan galat $|x_4 - \sqrt{3}| \approx 2.45 \times 10^{-9}$ hanya dalam 4 langkah, dijelaskan oleh $|x_{n+1} - r| = \frac{|f''(c)|}{2|f'(x_n)|}|x_n - r|^2$ (`CLP1 L470`).
   - **Contoh Eksak Siklus 2-Titik Gagal Konvergen (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):** Pada kubik $f(x) = x^3 - 2x + 2$, iterasi Newton $N(x) = x - \frac{x^3 - 2x + 2}{3x^2 - 2}$ memetakan **$N(0) = 1$ dan $N(1) = 0$**, sehingga barisan $0, 1, 0, 1, \dots$ terjebak selamanya tanpa pernah mendekati akar real di sekitar $-1.76929$!
4. **Tiga Jebakan Fatal Aturan L'Hôpital & Strategi 7 Bentuk Tak Tentu (`MIT OCW 18.01` `lec34.pdf`, `CLP1` `clp_applications_notes.tex` `L8152–L8295`, `Mathlib4` `LHopital.lean` `L54–L77`):**
   - **Jebakan 1 — *"Look Before You L'Hôp!"* (`MIT 18.01 Lec 34 Ex 6`):** Pada $\lim_{x\to 0}\frac{\sin x}{x^2} = \lim_{x\to 0}\frac{\cos x}{2x}$ (bentuk $1/0$, bukan $0/0$!), menerapkan L'Hôpital sekali lagi secara buta menghasilkan jawaban salah $0$!
   - **Jebakan 2 — Konvers Palsu saat $\lim f'/g'$ Tidak Ada (`CLP1 Warning L8217–L8267`):** Pada $\lim_{x\to 0} \frac{x^2\sin(1/x)}{x}$, rasio turunan $\lim_{x\to 0} (2x\sin(1/x) - \cos(1/x))$ **TIDAK ADA**, tetapi limit aslinya **ADA dan bernilai $0$**!
   - **Jebakan 3 — Lingkaran Logika (*Circular Reasoning*):** Dilarang memakai L'Hôpital pada $\lim_{x\to 0}\frac{\sin x}{x}$ untuk "membuktikan" $\frac{d}{dx}\sin x = \cos x$!

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Memasukkan $\Delta\theta$ dalam satuan **derajat** ke dalam rumus linearisasi $\sin(a + \Delta\theta) \approx \sin a + (\cos a)\,\Delta\theta$ tanpa mengubah $\Delta\theta$ ke **radian** (`CLP1 Warning L6283`)!
- Menurunkan rasio $\frac{f(x)}{g(x)}$ dalam Aturan L'Hôpital memakai **Aturan Hasil Bagi** $\frac{f'g - fg'}{g^2}$ alih-alih rasio turunan terpisah $\frac{f'(x)}{g'(x)}$!
- Mengira bentuk $1^\infty$ otomatis bernilai $1$ (padahal $\lim_{x\to\infty}(1 + 1/x)^x = e$!), atau mengira $\infty - \infty = 0$ dan $0^\infty$ tak tentu (padahal $0^{+\infty} = 0$ **ADALAH bentuk tentu**, bukan tak tentu!).
- Lupa mengeksponensialkan kembali hasil $\lim \ln y = L$ pada bentuk eksponensial sehingga menjawab $L$ alih-alih $e^L$!

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`20` Bab, `118` Subbab)
- **Bab 01** (`6` subbab) — *Linearitas Lokal dan Aproksimasi Garis Singgung L(x) = f(a) + f'(a)(x - a)*
- **Bab 02** (`5` subbab) — *Aproksimasi Linear Baku di Sekitar Titik Pusat Nol dan Aritmetika Hampiran Kecil*
- **Bab 03** (`6` subbab) — *Diferensial dy = f'(x) dx, Geometri Selisih Garis Singgung vs Kurva (Delta y - dy), dan Aljabar Bentuk Diferensial*
- **Bab 04** (`6` subbab) — *Perambatan Galat Pengukuran, Galat Relatif-Persentase, dan Sensitivitas Rumus Sains*
- **Bab 05** (`5` subbab) — *Aproksimasi Kuadratik Lokal P_2(x) dan Pencocokan Kelengkungan Orde Kedua*
- **Bab 06** (`6` subbab) — *Polinomial Taylor Orde Rendah Bersejarah Hingga Derajat n dan Ekstraksi Aljabar Koefisien*
- **Bab 07** (`7` subbab) — *Teorema Rolle: Hipotesis Minimal pada [a, b], Bukti Ekstremum Dalam, dan Pemisahan Akar Real*
- **Bab 08** (`5` subbab) — *Teorema Nilai Rata-Rata Lagrange: Makna Tali Busur Sejajar dan Contoh Penyangkal Hipotesis*
- **Bab 09** (`6` subbab) — *Konsekuensi Fundamental MVT: Fungsi Ber-Turunan Nol, Ketunggalan Antiturunan + C, dan Kriteria Monoton*
- **Bab 10** (`6` subbab) — *Membuktikan Ketaksamaan Klasik dan Sifat Lipschitz melalui Teorema Pemagaran Turunan*
- **Bab 11** (`6` subbab) — *Teorema Nilai Rata-Rata Diperumum (Cauchy) dan Tafsiran Kurva Parametrik Lokal*
- **Bab 12** (`5` subbab) — *Rumus Sisa Lagrange dan Estimasi Batas Galat Eksplisit Non-Melingkar untuk Aproksimasi Linear & Kuadratik*
- **Bab 13** (`6` subbab) — *Metode Newton-Raphson: Konstruksi Garis Singgung Iteratif, Konvergensi Kuadratik, dan Perbandingan dengan Sekan*
- **Bab 14** (`6` subbab) — *Patologi dan Kegagalan Metode Newton: Titik Stasioner, Akar Tak Terduga, Siklus Periodik, dan Akar Rangkap*
- **Bab 15** (`6` subbab) — *Pengantar Tujuh Bentuk Tak Tentu vs Bentuk Tentu dan Aturan L'Hopital Dasar Bentuk 0/0*
- **Bab 16** (`6` subbab) — *Aturan L'Hopital Umum (oo/oo, Limit Sepihak, x -> +-oo) dan Bukti Ketat via MVT Cauchy*
- **Bab 17** (`7` subbab) — *Reduksi Bentuk Tak Tentu Perkalian 0 * oo dan Selisih oo - oo*
- **Bab 18** (`6` subbab) — *Bentuk Tak Tentu Eksponensial 0^0, 1^oo, dan oo^0 melalui Transformasi Logaritma Alami*
- **Bab 19** (`6` subbab) — *Tiga Perangkap Fatal Aturan L'Hopital, Loop Tak Berujung, dan Kapan Aljabar/Taylor Lokal Jauh Lebih Unggul*
- **Bab 20** (`6` subbab) — *Hierarki Laju Pertumbuhan Asimtotik Fungsi (ln x << x^p << e^{ax}) dan Sintesis Penutup Kalkulus Diferensial*
