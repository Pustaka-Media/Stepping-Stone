# Catatan Riset Mendalam — Buku 06: Analisis Grafik dan Perilaku Fungsi dengan Turunan

## 1. Posisi Pedagogis & Pemisahan Tajam Cakupan
- **Peran dalam Rumpun 01:** Membekali pembaca kemampuan membaca dan melukis secara analitik arsitektur kualitatif lengkap grafik fungsi satu variabel $y = f(x)$ — naik-turun, puncak-lembah lokal, taring/sudut tajam, kelengkungan (*concavity*), titik belok, perilaku asimtotik, rekonstruksi grafik $f$ dari grafik $f'$ dan $f''$, hingga **analisis simbolik keluarga kurva berparameter**.
- **Pemisahan Tegas Batas Cakupan (`Buku 03` vs `Buku 06` vs `Buku 07`):**
  - Menghitung limit asimtot secara murni aljabar milik `Buku 03`; di **Buku 06** asimtot digabungkan langsung dengan diagram tanda $f'(x)$ dan $f''(x)$ dalam rubrik sketsa kurva terpadu.
  - Kurva implisit $F(x,y)=0$ (Bab 15 pada draf lama `Blueprint Buku 06.md`) dikeluarkan karena menjadi milik sah **Buku 07**.

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Jebakan Maut $f'(x) < 0$ di Seluruh Domain $\not\implies$ $f$ Monoton Turun Global (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 10):**
   - Pada $f(x) = \frac{1}{x}$, turunan $f'(x) = -\frac{1}{x^2} < 0$ untuk setiap $x \neq 0$, tetapi $f(-1) = -1 < +1 = f(1)$! Mengapa? Karena $x = 0$ memutus domain menjadi dua selang terpisah $(-\infty, 0)$ dan $(0, \infty)$! Oleh sebab itu, **setiap titik luar domain / asimtot tegak WAJIB dicantumkan pada garis tanda $f'(x)$ maupun $f''(x)$**!
2. **Tiga Wajah Titik dengan $f''(c) = 0$ atau Tak Terdefinisi (`CLP1` `clp_applications_notes.tex` `L6602–L6927`, `MIT OCW 18.01` Lecture 10):**
   - $y = x^4$: $y''(0) = 0$, namun $y''(x) = 12x^2 > 0$ di kedua sisi $0 \implies$ **minimum lokal murni, BUKAN titik belok**!
   - $y = x^3 - 3x^2 + 3x = (x-1)^3 + 1$: $y'(1) = 0$ dan $y''(1) = 0$ dengan perubahan tanda $y''$ dari $-$ ke $+ \implies$ **titik belok stasioner ber-garis singgung mendatar**!
   - $y = x^{1/3}$: $y''(0)$ **tidak terdefinisi** (garis singgung tegak di $(0,0)$), namun $y''(x) = -\frac{2}{9}x^{-5/3}$ berubah tanda dari $+$ ($x<0$, cekung ke atas) ke $-$ ($x>0$, cekung ke bawah) $\implies$ **$(0,0)$ tetap merupakan titik belok sejati**!
3. **Kurva Klasik Rasio Logaritmik $f(x) = \frac{\ln x}{x}$ (`MIT OCW 18.01` Lecture 10 + Bonus Ketaksamaan $e^\pi > \pi^e$):**
   - Domain $(0,\infty)$; $\lim_{x\to 0^+} \frac{\ln x}{x} = -\infty$; $\lim_{x\to\infty} \frac{\ln x}{x} = 0^+$.
   - $f'(x) = \frac{1 - \ln x}{x^2} = 0 \iff x = e$ memberi maksimum global unik $f(e) = \frac{1}{e}$; $f''(x) = \frac{2\ln x - 3}{x^3} = 0 \iff x = e^{3/2}$ memberi titik belok $\left(e^{3/2}, \frac{3}{2e^{3/2}}\right)$.
   - **Aplikasi Permata Tak Terlupakan:** Karena $f(x) = \frac{\ln x}{x}$ turun murni pada $[e, \infty)$ dan $e < \pi$, maka $\frac{\ln e}{e} > \frac{\ln \pi}{\pi} \iff \pi \ln e > e \ln \pi \iff \mathbf{e^\pi > \pi^e}$ **tanpa kalkulator sama sekali**!!
4. **Analisis Keluarga Fungsi Berparameter Simbolik (`Boelkins Single` `source/sec-3-4-families.xml` `L15–L95`):**
   - Pada keluarga kurva lonjakan obat/konsentrasi $f(x) = a x e^{-bx}$ ($a, b > 0, x \ge 0$): titik puncak selalu berada di $x = \frac{1}{b}$ dengan tinggi $\frac{a}{be}$, dan titik belok selalu tepat di dua kali waktu puncak $x = \frac{2}{b}$! Parameter $b$ mengendalikan skala waktu peluruhan, sedangkan $a$ murni menskalakan amplitudo vertikal.

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Mengabaikan titik di mana $f'(x)$ **tidak terdefinisi** padahal $f$ kontinu (sehingga melewatkan ekstremum taring $f(x) = x^{2/3}$ atau sudut $|x-2|$).
- Menyimpulkan $f''(c) = 0 \implies$ titik belok tanpa memeriksa **pergantian tanda** $f''(x)$ di kiri dan kanan $c$.
- Mengira grafik kurva **tidak pernah boleh memotong asimtot datar atau asimtot miringnya** (padahal $\frac{\sin x}{x}$ dan $\frac{x^2 + x - 2}{x^2 + 1}$ memotong asimtot datarnya!).
- Saat membaca grafik $y = f'(x)$, keliru mengidentifikasi puncak $f'(x)$ sebagai puncak $f(x)$, padahal puncak/lembah $f'(x)$ adalah **titik belok** $f(x)$!

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`19` Bab, `111` Subbab)
- **Bab 01** (`6` subbab) — *Ekstremum Lokal vs Global, Teorema Fermat, dan Taksonomi Titik Kritis*
- **Bab 02** (`5` subbab) — *Tanda Turunan Pertama, Kriteria Kemonotonan pada Selang, dan Jebakan Domain Terputus*
- **Bab 03** (`6` subbab) — *Konstruksi Diagram Tanda f'(x) dan Uji Turunan Pertama untuk Ekstremum Lokal*
- **Bab 04** (`6` subbab) — *Titik Kritis Singular: Sudut Tajam, Puncak Taring (Cusp), dan Garis Singgung Tegak*
- **Bab 05** (`5` subbab) — *Kecekungan ke Atas vs ke Bawah: Interpretasi Garis Singgung, Tali Busur, dan Laju Perubahan Kemiringan*
- **Bab 06** (`6` subbab) — *Titik Belok Sejati vs Titik Stasioner Datar Semu dan Belok Ber-Turunan Tak Terdefinisi*
- **Bab 07** (`7` subbab) — *Uji Turunan Kedua, Kondisi Gagal Inkonklusif f''(c) = 0, dan Kriteria Turunan Orde Tinggi*
- **Bab 08** (`5` subbab) — *Membaca dan Merekonstruksi Grafik f(x) dari Grafik f'(x) dan f''(x)*
- **Bab 09** (`6` subbab) — *Integrasi Domain, Simetri, Perpotongan Sumbu, dan Asimtot dalam Kerangka Sketsa Kurva*
- **Bab 10** (`6` subbab) — *Protokol Sistematis Sketsa Kurva Polinomial dan Penentuan Cacah Akar Real*
- **Bab 11** (`5` subbab) — *Analisis Lengkap Grafik Fungsi Rasional: Lubang, Tiang Genap-Ganjil, dan Memotong Asimtot Datar/Miring*
- **Bab 12** (`6` subbab) — *Sketsa Kurva Aljabar Irasional: Faktor Akar Pangkat Genap, Akar Ganjil, dan Taring*
- **Bab 13** (`6` subbab) — *Analisis Grafik Eksponensial Teredam, Gaussian e^{-x^2}, dan Rasio Logaritmik ln(x)/x*
- **Bab 14** (`6` subbab) — *Analisis Grafik Fungsi Trigonometri Berosilasi dan Gelombang Teredam e^{-ax} sin(bx)*
- **Bab 15** (`5` subbab) — *Mendeteksi Fitur Skala Mikro yang Luput dari Kalkulator Grafik dan Perangkat Lunak Plot*
- **Bab 16** (`6` subbab) — *Keluarga Fungsi Berparameter I: Polinomial Kubik/Kuartik dan Pergeseran Bifurkasi Titik Kritis*
- **Bab 17** (`6` subbab) — *Keluarga Fungsi Berparameter II: Kurva Lonjakan ax e^{-bx}, Logistik, dan Hill-Michaelis*
- **Bab 18** (`7` subbab) — *Membuktikan Ketaksamaan dan Ketunggalan Solusi Persamaan melalui Monotonisitas & Kecekungan*
- **Bab 19** (`6` subbab) — *Sintesis Diagnostik Grafik Kalkulus Diferensial Satu Variabel*
