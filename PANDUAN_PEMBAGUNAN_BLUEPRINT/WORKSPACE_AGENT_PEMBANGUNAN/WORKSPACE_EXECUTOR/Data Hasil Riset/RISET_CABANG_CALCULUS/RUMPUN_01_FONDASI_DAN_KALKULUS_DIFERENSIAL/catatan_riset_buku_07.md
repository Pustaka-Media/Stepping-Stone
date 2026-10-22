# Catatan Riset Mendalam — Buku 07: Turunan Implisit, Logaritmik, dan Invers

## 1. Posisi Pedagogis & Pemulihan Tiga Pilar Utuh Buku 07
- **Peran dalam Rumpun 01:** Memperluas jangkauan diferensiasi satu variabel melampaui fungsi eksplisit elementer ke tiga ranah yang tidak dapat dipisahkan: (1) **persamaan implisit $F(x,y) = C$** yang gagal uji garis tegak, (2) **diferensiasi logaritmik $\ln|f(x)|$** dan fungsi menara peubah $u(x)^{v(x)}$, serta (3) **turunan fungsi invers umum $f^{-1}$, keenam fungsi siklometrik, dan keenam fungsi hiperbolik invers** — semuanya diturunkan secara organik dari satu prinsip tunggal: **Aturan Rantai pada identitas implisit**.
- **Koreksi Tegas atas Draf Lama (`Blueprint Buku 07.md`):**
  1. Draf lama adalah kerangka kosong (`0` brief), **melewatkan 100% diferensiasi logaritmik dan fungsi $u(x)^{v(x)}$** (padahal tercantum langsung pada judul buku!), dan membocorkan turunan parsial $\partial F/\partial x, \partial F/\partial y$ multivariabel di Bab 16 (milik `Buku 16`).
  2. Rekonstruksi kita membangun **19 bab penuh (`112` subbab, variasi `5–7`)** tanpa satu pun notasi turunan parsial, namun mencakup seluruh kedalaman analitik-geometris ketiga pilar tersebut.

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Linearitas Lokal pada Kurva yang Gagal Uji Garis Tegak (`Boelkins Single` `source/sec-2-7-implicit.xml` `L49–L95`, `APEX5` `02_Implicit_Differentiation.tex` `L1–L35`):**
   - Pada lingkaran $x^2 + y^2 = 16$, titik $(-3, \sqrt{7})$ dan $(-3, -\sqrt{7})$ memiliki absis sama tetapi cabang fungsi lokal berbeda ($y = \sqrt{16-x^2}$ vs $y = -\sqrt{16-x^2}$) dan kemiringan berlawanan tanda $dy/dx = -x/y = \pm 3/\sqrt{7}$.
   - **Folium Descartes $x^3 + y^3 = 3axy$ ($a > 0$):** Diferensiasi implisit memberi $\frac{dy}{dx} = \frac{ay - x^2}{y^2 - ax}$. Di puncak daun simetris $\left(\frac{3a}{2}, \frac{3a}{2}\right)$ diperoleh kemiringan eksak $-1$; garis singgung mendatar muncul saat $x^2 = ay$ (selain $(0,0)$), garis singgung tegak saat $y^2 = ax$ (selain $(0,0)$), sedangkan di titik potong diri $(0,0)$ bentuk $0/0$ menyingkap **dua cabang garis singgung berbeda** ($y=0$ dan $x=0$)!
   - **Turunan Implisit Orde Kedua:** Pada $x^2 + y^2 = r^2$, substitusi balik relasi awal menyederhanakan $\frac{d^2y}{dx^2} = -\frac{y^2 + x^2}{y^3} = -\frac{r^2}{y^3}$ secara elegan!
2. **Diferensiasi Logaritmik Bernilai Mutlak & Menara Eksponen $u(x)^{v(x)}$ (`CLP1` `clp_differentiation_notes.tex` `L3801–L3866`, `MIT OCW 18.01` `unit1_sept08.pdf` Lecture 5):**
   - Karena $\frac{d}{dx}\ln|y| = \frac{y'}{y}$ berlaku baik saat $y > 0$ maupun $y < 0$ (`CLP1` `L3840–L3849`), diferensiasi logaritmik sah pada pecahan rasional/akar di selang tempat faktor-faktornya bertanda negatif (selama tidak bernilai nol)!
   - **Jebakan Fatal #1 Mahasiswa di Seluruh Dunia:** Menurunkan $y = x^x$ ($x > 0$) menggunakan aturan pangkat menjadi "$x \cdot x^{x-1} = x^x$" **ATAU** menggunakan aturan eksponensial menjadi "$x^x \ln x$"! Padahal melalui $y = e^{x\ln x}$ atau $\ln y = x\ln x$, turunan sejatinya adalah **JUMLAH KEDUA EFEK TERSEBUT**:
     $$\frac{d}{dx}\!\left(u(x)^{v(x)}\right) = v(x)\,u(x)^{v(x)-1}\,u'(x) + u(x)^{v(x)}\ln(u(x))\,v'(x), \qquad \frac{d}{dx}(x^x) = x^x(\ln x + 1)$$
     dengan minimum global unik pada $(0,\infty)$ di $x = 1/e$, bernilai $(1/e)^{1/e} = e^{-1/e} \approx 0.6922$!
3. **Teorema Turunan Fungsi Invers & Konstruksi Segitiga Siku-Siku (`APEX5` `02_Derivative_Inverse_Functions.tex` `L1–L90`, `Boelkins Single` `sec-2-6-inverse.xml`):**
   - Refleksi terhadap garis $y = x$ membalik kemiringan $m \mapsto 1/m$: dari $f(g(x)) = x \implies f'(g(x))\,g'(x) = 1 \implies g'(x) = \frac{1}{f'(g(x))}$ asalkan $f'(g(x)) \neq 0$ (jika $f'(a) = 0$, garis singgung mendatar pada $f$ tercermin menjadi **garis singgung tegak** pada $f^{-1}$, contohnya $f(x)=x^3$ di $0 \implies g(x)=x^{1/3}$ tak terdiferensialkan di $0$!).
   - Perhatikan tanda nilai mutlak halus pada $\frac{d}{dx}(\operatorname{arcsec} x) = \frac{1}{|x|\sqrt{x^2 - 1}}$ ketika domain standar membuat $\operatorname{arcsec}$ monoton naik di $(-\infty, -1) \cup (1, \infty)$!
4. **Masalah Puncak Sintesis Implisit: *Ring on a String* (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 13):**
   - Cincin pada tali sepanjang $L$ berujung $(0,0)$ dan $(a,b)$ memenuhi persamaan elips implisit $\sqrt{x^2+y^2} + \sqrt{(x-a)^2+(y-b)^2} = L$. Syarat titik terendah $y'(x) = 0$ langsung memberikan keseimbangan sudut $\sin\alpha = \sin\beta = \frac{a}{L}$ serta koordinat eksak $y^* = \frac{1}{2}\left(b - \sqrt{L^2-a^2}\right)$ dan $x^* = \frac{a}{2}\left(1 - \frac{b}{\sqrt{L^2-a^2}}\right)$ **murni dengan diferensiasi implisit satu variabel**!

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Lupa aturan hasil kali pada suku campuran $xy$: menulis $\frac{d}{dx}(xy) = x y'$ atau $y'$, alih-alih $y + x y'$!
- Lupa mengalikan hasil diferensiasi logaritmik kembali dengan $y = f(x)$, sehingga berhenti pada $\frac{y'}{y}$ dan mengklaimnya sebagai $y'$.
- Salah memasukkan titik pada rumus invers $(f^{-1})'(b) = \frac{1}{f'(b)}$ alih-alih nilai sejatinya $\frac{1}{f'(a)}$ dengan $a = f^{-1}(b)$!
- Substitusi titik sembarang $(x_0, y_0)$ yang sebenarnya **tidak terletak pada kurva implisit** $F(x_0, y_0) \neq C$ (sehingga menghasilkan "garis singgung hantu").

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`19` Bab, `112` Subbab)
- **Bab 01** (`6` subbab) — *Relasi Implisit vs Fungsi Eksplisit dan Cabang Lokal pada Kurva Bidang*
- **Bab 02** (`5` subbab) — *Mekanisme Diferensiasi Implisit Berbasis Aturan Rantai d/dx[g(y)] = g'(y) dy/dx*
- **Bab 03** (`6` subbab) — *Garis Singgung, Garis Normal, serta Titik Singgung Mendatar dan Tegak pada Kurva Implisit*
- **Bab 04** (`6` subbab) — *Turunan Implisit Orde Kedua d^2y/dx^2 dan Penyederhanaan Menggunakan Persamaan Awal*
- **Bab 05** (`5` subbab) — *Geometri Diferensial Irisan Kerucut Implisit dan Sifat Reflektif Optik Fokus*
- **Bab 06** (`6` subbab) — *Kurva Aljabar Klasik: Folium Descartes, Lemniskat Bernoulli, Astroid, dan Kurva Lamé*
- **Bab 07** (`7` subbab) — *Kurva Implisit Transenden Campuran, Sudut Potong Dua Kurva, dan Keluarga Kurva Ortogonal*
- **Bab 08** (`5` subbab) — *Turunan Fungsi Logaritma Alami ln|x| dan Logaritma Basis Umum dari Identitas Eksponensial*
- **Bab 09** (`6` subbab) — *Teknik Diferensiasi Logaritmik untuk Hasil Kali, Hasil Bagi, dan Akar Multi-Faktor*
- **Bab 10** (`6` subbab) — *Diferensiasi Fungsi Menara Peubah u(x)^{v(x)}: Dekomposisi Dua Efek dan Grafik x^x*
- **Bab 11** (`6` subbab) — *Bukti Umum Aturan Pangkat Eksponen Real x^r dan Sensitivitas Elastisitas Logaritmik*
- **Bab 12** (`5` subbab) — *Geometri Refleksi y = x dan Teorema Turunan Fungsi Invers Satu Variabel*
- **Bab 13** (`6` subbab) — *Menghitung (f^{-1})'(b) Tanpa Rumus Eksplisit f^{-1}(y) dan Jebakan Titik Kritis f'(a) = 0*
- **Bab 14** (`6` subbab) — *Turunan Fungsi Invers Trigonometri Utama: Arcsin, Arccos, dan Arctan*
- **Bab 15** (`6` subbab) — *Turunan Arcsec, Arccsc, Arccot, Konvensi Domain Nilai Mutlak, dan Identitas Konstanta Jumlah*
- **Bab 16** (`5` subbab) — *Fungsi Hiperbolik Invers: Rumus Logaritmik Eksplisit dan Penurunan Turunan Aljabarnya*
- **Bab 17** (`7` subbab) — *Aturan Rantai Terpadu pada Komposisi Implisit, Logaritmik, dan Siklometrik*
- **Bab 18** (`7` subbab) — *Optimasi Terkendala Satu Derajat Kebebasan melalui Diferensiasi Implisit (Studi Kasus Ring on a String)*
- **Bab 19** (`6` subbab) — *Sintesis Teknik Diferensiasi Lanjut dan Jembatan Menuju Rumus Integral Invers*
