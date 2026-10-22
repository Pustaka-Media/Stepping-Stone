# Catatan Riset Mendalam — Buku 03: Limit dan Kekontinuan Satu Variabel

## 1. Posisi Pedagogis & Pembersihan Pelanggaran Cakupan
- **Peran dalam Rumpun 01:** Jembatan konseptual dan komputasional yang memperkenalkan gagasan pendekatan lokal tak terbatas ($\lim_{x\to a} f(x)$) dan keutuhan grafik kontinu tanpa melompat ke pembuktian analisis real tingkat lanjut maupun aturan turunan.
- **Koreksi Tegas atas Draf Lama (`Blueprint Buku 03.md`):**
  1. Draf lama hanya memiliki **17 bab (`< 18` bab minimum Master Spec)**.
  2. Draf lama **mengingkari catatan cakupannya sendiri** dengan memasukkan pembuktian formal $\varepsilon$-$\delta$ dan $\varepsilon$-$M$ (Bab 2 & Bab 4), kekonvergenan barisan monoton (Bab 14 -> milik `Buku 29`/`Buku 39`), serta kekontinuan seragam Heine–Cantor (Bab 16 -> milik `Buku 39`).
  3. Rekonstruksi kita membangun **19 bab (`110` subbab, variasi `5–7`)** yang 100% setia pada cakupan non-bukti kalkulus dasar sekaligus jauh lebih tajam secara analitik dan algoritmik.

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Intuisi Jendela Toleransi Tanpa Bukti Formal $\varepsilon$-$\delta$ (`CLP1` `clp_limits_notes.tex`, `Boelkins Single` `sec-1-7-lim-cont-diff.xml`):**
   - Jelaskan makna presisi "membuat $|f(x)-L|$ sekecil apa pun dengan memilih $0 < |x-a| < \delta$" secara **numerik-grafis** (menentukan lebar jendela input $\delta$ pada grafik agar grafik tetap di dalam pita horizontal $L \pm \varepsilon$), sambil menegaskan bahwa pembuktian deduktif aksiomatik $\varepsilon$-$\delta$ berada di `Buku 39` (*Analisis Real*).
2. **Jebakan Tabel Numerik & Osilasi Tak Terbatas (`CLP1` `clp_limits_notes.tex`, `MIT OCW 18.01` `unit1_sept08.pdf`):**
   - Pada $f(x) = \sin(\pi/x)$, evaluasi pada barisan $x = 0.1, 0.01, 0.001$ memberi $0, 0, 0$ sehingga menipu kalkulator seolah-olah limitnya $0$, padahal pada $x_k = \frac{1}{2k + 1/2}$ nilainya selalu $1$!
   - Sebaliknya, pada $g(x) = x^2 \sin(1/x)$, **Teorema Apit (*Squeeze Theorem*)** $-x^2 \le x^2\sin(1/x) \le x^2$ membuktikan secara ketat $\lim_{x\to 0} x^2\sin(1/x) = 0$ meskipun faktor $\sin(1/x)$ sendiri tak punya limit!
3. **Bukti Geometris Juring Lingkaran untuk Limit Trigonometri Fundamental (`MIT OCW 18.01` `unit1_sept08.pdf` Lecture 3):**
   - Untuk $0 < \theta < \pi/2$ dalam radian, perbandingan luas segitiga dalam, juring satuan, dan segitiga singgung luar memberi $\frac{1}{2}\sin\theta \cos\theta < \frac{1}{2}\theta < \frac{1}{2}\tan\theta$ (atau busur vs tali busur $\sin\theta < \theta < \tan\theta$), menghasilkan $\cos\theta < \frac{\sin\theta}{\theta} < \frac{1}{\cos\theta} \implies \lim_{\theta\to 0}\frac{\sin\theta}{\theta} = 1$, lalu melalui sekawan $1+\cos\theta$ langsung diperoleh $\lim_{\theta\to 0}\frac{1-\cos\theta}{\theta^2} = \frac{1}{2}$ dan $\lim_{\theta\to 0}\frac{1-\cos\theta}{\theta} = 0$ **tanpa Aturan L'Hôpital** (sehingga bebas melingkar logika saat menurunkan $\frac{d}{dx}\sin x$ di `Buku 04`!).
4. **Limit Komposisi Ketika Fungsi Luar Tak Kontinu (`APEXCalculusV5` `01_Continuity.tex` `L103–L113`):**
   - Teorema substitusi $\lim_{x\to a} f(g(x)) = f(\lim_{x\to a} g(x))$ **gagal** jika $f$ tak kontinu di $b = \lim_{x\to a} g(x)$, tetapi limit komposisi tetap dapat dihitung dengan melacak apakah $g(x)$ mendekati $b$ dari atas ($b^+$, dari bawah ($b^-$), atau bernilai konstan $b$!
5. **Asimtot Miring Fungsi Rasional & Akar Tak Rasional (`MIT OCW 18.01`, `CLP1`):**
   - Bandingkan asimtot miring tunggal $y = mx + c$ pada $\frac{p(x)}{q(x)}$ berderajat $\deg p = \deg q + 1$ dengan **dua asimtot miring berbeda di $\pm\infty$** pada $f(x) = \sqrt{x^2 + 2x}$: menggunakan $\sqrt{x^2} = |x|$, untuk $x \to +\infty$ asimtotnya $y = x + 1$, sedangkan untuk $x \to -\infty$ asimtotnya $y = -x - 1$!
6. **Kekontinuan Selang Tertutup, Teorema Nilai Antara (*IVT*), dan Algoritma Bagi Dua (`APEX5` `01_Continuity.tex` `L55–L65`, `Mathlib4` `IntermediateValue.lean` `L74–L128`, `CLP1` `clp_root_finding.tex`):**
   - Hipotesis tepat IVT menuntut kekontinuan pada **selang tertutup penuh $[a,b]$** (kontinu di $(a,b)$, kontinu kanan di $a$, kontinu kiri di $b$).
   - Lima langkah eksak pecahan biner metode bagi dua pada $x^3 + x - 1 = 0$ di $[0,1]$ mengurung akar tunggal di dalam $\left[\frac{21}{32}, \frac{11}{16}\right] = [0.65625, 0.6875]$ dengan lebar galat terjamin $\le 2^{-5} = \frac{1}{32}$.

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Mengira nilai limit $\lim_{x\to a} f(x)$ bergantung pada nilai $f(a)$ (padahal $x=a$ dikecualikan secara definisional).
- Memecah $\lim [f(x)g(x)] = (\lim f(x))(\lim g(x))$ ketika salah satu faktor tak punya limit (mis. pada $x^2 \sin(1/x)$).
- Menggunakan derajat alih-alih radian pada $\lim_{x\to 0}\frac{\sin x^\circ}{x} = \frac{\pi}{180} \neq 1$!
- Menerapkan Teorema Nilai Antara tanpa memeriksa kekontinuan (mis. mengklaim $1/x$ pada $[-1,1]$ harus memotong $0$).

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`19` Bab, `110` Subbab)
- **Bab 01** (`6` subbab) — *Masalah Garis Singgung, Kecepatan Sesaat, dan Kelahiran Konsep Limit*
- **Bab 02** (`5` subbab) — *Pengertian Intuitif Limit Dua Sisi melalui Grafik, Tabel, dan Jendela Toleransi* (non-bukti formal)
- **Bab 03** (`6` subbab) — *Limit Sepihak Kiri-Kanan dan Kriteria Keberadaan Limit Dua Sisi*
- **Bab 04** (`5` subbab) — *Kegagalan Keberadaan Limit: Lompatan, Ledakan Tak Terbatas, dan Osilasi Liar*
- **Bab 05** (`6` subbab) — *Hukum-Hukum Aljabar Limit, Substitusi Langsung, dan Syarat Keberlakuan*
- **Bab 06** (`7` subbab) — *Teknik Aljabar Bentuk 0/0: Pemfaktoran, Pecahan Bersusun, dan Substitusi Peubah*
- **Bab 07** (`5` subbab) — *Limit Fungsi Akar, Perkalian Sekawan Ganda, dan Nilai Mutlak Sepotong*
- **Bab 08** (`6` subbab) — *Teorema Perbandingan dan Teorema Apit (Squeeze Theorem)*
- **Bab 09** (`6` subbab) — *Limit Trigonometri Fundamental dalam Radian dan Variasi Identitasnya*
- **Bab 10** (`5` subbab) — *Limit Fungsi Eksponensial, Logaritmik, dan Transenden Elementer*
- **Bab 11** (`6` subbab) — *Limit Tak Hingga, Perilaku Tanda Penyebut Nol, dan Asimtot Tegak*
- **Bab 12** (`6` subbab) — *Limit di Tak Hingga, Dominasi Suku Utama, dan Asimtot Datar*
- **Bab 13** (`5` subbab) — *Asimtot Miring Fungsi Rasional dan Fungsi Irasional Berekor Ganda*
- **Bab 14** (`6` subbab) — *Kekontinuan di Satu Titik, Uji Tiga Syarat, dan Perluasan Kontinu*
- **Bab 15** (`6` subbab) — *Taksonomi Ketakkontinuan: Terhapuskan, Lompatan, Tak Hingga, dan Esensial*
- **Bab 16** (`5` subbab) — *Aljabar Kekontinuan, Limit Komposisi Fungsi, dan Kekontinuan Fungsi Invers*
- **Bab 17** (`7` subbab) — *Kekontinuan pada Selang Terbuka, Setengah Terbuka, dan Selang Tertutup [a, b]*
- **Bab 18** (`6` subbab) — *Teorema Nilai Antara (IVT): Eksistensi Akar, Titik Tetap, dan Aplikasi Geometris*
- **Bab 19** (`6` subbab) — *Algoritma Bagi Dua (Bisection), Estimasi Galat, dan Sintesis Menuju Turunan*
