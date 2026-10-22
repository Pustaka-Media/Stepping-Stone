# Catatan Riset Mendalam — Buku 01: Pra-Kalkulus untuk Kalkulus: Aljabar, Geometri Analitik, dan Trigonometri

## 1. Posisi Pedagogis & Batas Cakupan Tegas
- **Peran dalam Rumpun 01:** Fondasi manipulatif dan geometris bagi pembaca mandiri maupun mahasiswa tahun pertama agar tidak tersandung aljabar/trigonometri ketika memasuki limit (`Buku 03`), kuosien selisih (`Buku 04`), optimasi geometri (`Buku 05`), dan irisan kerucut/kurva aljabar (`Buku 07`).
- **Batas Cakupan Ketat:**
  - **Wajib Masuk:** Sistem bilangan real & selang, pertidaksamaan tanda & nilai mutlak sebagai jarak $|x-a| < \delta$ (sebagai bahasa geometri selang, *bukan* bukti limit $\varepsilon$-$\delta$), eksponen rasional & rasionalisasi pembilang/penyebut (termasuk sekawan akar pangkat dua dan pangkat tiga), penyederhanaan **kuosien selisih aljabar** $\frac{f(x+h)-f(x)}{h}$ sebelum $h=0$, pembagian polinomial & pecahan parsial dasar pra-integral, geometri analitik garis-lingkaran, **irisan kerucut berbasis lokus fokus–direktriks** (`APEX5`), ukuran radian murni dari panjang busur lingkaran satuan (`CLP1`), identitas trigonometri analitik (jumlah sudut, sudut ganda, setengah sudut, hasil kali ke jumlah), hukum sinus-cosinus, serta pengantar koordinat polar & kurva parametrik **murni aljabar-geometri**.
  - **Dilarang Masuk:** Pemodelan fungsi eksponensial/logaritma/logistik mendalam (`Buku 02`), notasi limit $\lim_{x\to a}$ (`Buku 03`), aturan turunan (`Buku 04`), serta kemiringan garis singgung parametrik $dy/dx = (dy/dt)/(dx/dt)$ dan luas/panjang busur polar (`Buku 13`).

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Aljabar Kuosien Selisih sebagai "Latihan Otot Kalkulus" (`CLP1` `clp_highschool.tex`, `Boelkins Prep` `sec-changing-aroc.xml`):**
   - Pembaca gagal menghitung turunan dari definisi bukan karena tidak paham limit, melainkan karena salah menyederhanakan $\frac{\frac{1}{x+h}-\frac{1}{x}}{h} = -\frac{1}{x(x+h)}$ dan $\frac{\sqrt{x+h}-\sqrt{x}}{h} = \frac{1}{\sqrt{x+h}+\sqrt{x}}$ untuk $h \neq 0$. Menyajikan kuosien selisih murni sebagai identitas aljabar domain $h \neq 0$ di Bab 06 membuat transisi ke `Buku 03`–`Buku 04` mulus sempurna.
2. **Irisan Kerucut Berbasis Lokus Jarak, Bukan Sekadar Hafalan Rumus (`APEXCalculusV5` `text/09_Conic_Sections.tex` `L45–L150`):**
   - **Parabola:** Himpunan titik berjarak sama ke fokus $F(h, k+p)$ dan direktriks $y = k-p$ menghasilkan $(x-h)^2 = 4p(y-k)$. Contoh konkret terverifikasi Python: parabola $x = \frac{1}{8}y^2 - y + 1 = \frac{1}{8}(y-4)^2 - 1$ memiliki puncak $(-1,4)$, $p = 2$, fokus $(1,4)$, dan direktriks $x = -3$; uji titik $(7,12)$ memberi jarak ke direktriks $7 - (-3) = 10$ dan jarak ke fokus $\sqrt{(7-1)^2 + (12-4)^2} = \sqrt{100} = 10$!
   - **Elips & Hiperbola:** Konstruksi paku-dan-benang $\sqrt{(x+c)^2+y^2} + \sqrt{(x-c)^2+y^2} = 2a$ dengan $b^2 = a^2 - c^2$ mempersiapkan pembaca memahami kendala elips *Ring on a String* di `Buku 07`.
3. **Mengapa Kalkulus Wajib Memakai Radian (`CLP1` `clp_highschool.tex` `L59–L69`, `L587–L616`):**
   - Radian didefinisikan tak berdimensi sebagai rasio $\theta = s/r$ sehingga panjang busur $s = r\theta$ dan luas juring $A = \frac{1}{2}r^2\theta$ bebas faktor konversi $\pi/180$. Inilah alasan geometris yang kelak melahirkan $\lim_{\theta\to 0}\frac{\sin\theta}{\theta}=1$ di `Buku 03`.
4. **Eliminasi Parameter dengan Domain Terwaris (`APEX5` `09_Parametric_Equations.tex` konsep aljabar):**
   - Kurva $x(t) = \cos^2 t,\; y(t) = \sin^2 t$ memenuhi $x + y = 1$, **tetapi grafiknya HANYA ruas garis tertutup dari $(0,1)$ ke $(1,0)$** karena $0 \le x \le 1$ — bukan seluruh garis lurus! Contoh klasik ini melatih ketelitian domain sebelum pembaca menyentuh kalkulus.

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Mencoret $(x-a)$ pada pertidaksamaan rasional $\frac{x-2}{x-5} > 1$ dengan mengalikan kedua ruas oleh $(x-5)$ tanpa memecah tanda $(x-5) > 0$ vs $(x-5) < 0$ (solusi benar: kurangi 1 lalu samakan penyebut menjadi $\frac{3}{x-5} > 0$).
- Menulis $\sqrt{x^2} = x$ alih-alih identitas sejati $\sqrt{x^2} = |x|$ (sangat fatal kelak saat menghitung limit $x \to -\infty$ dari $\frac{\sqrt{x^2+1}}{x} = -\sqrt{1 + 1/x^2}$ di `Buku 03`!).
- Mengira $\sin^2 x + \cos^2 x = 1$ mengizinkan $\cos\theta = \sqrt{1 - \sin^2\theta}$ tanpa tanda kuadran $\pm$.

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`21` Bab, `121` Subbab)
Keputusan terhadap 24 bab draf lama: pertahankan fondasi aljabar-geometri-trigonometri, lebur bab pecahan/persamaan/pertidaksamaan yang terpecah terlalu tipis, sisipkan Bab 06 khusus aljabar kuosien selisih, dan kunci Bab 20–21 murni pra-kalkulus:
- **Bab 01** (`6` subbab) — *Sistem Bilangan Real, Garis Bilangan, dan Notasi Selang*: aksioma urutan, kerapatan rasional-irasional, irisan/gabungan selang.
- **Bab 02** (`5` subbab) — *Nilai Mutlak sebagai Jarak Geometris dan Lingkungan Berlubang*: $|x-a|<\delta$, ketaksamaan segitiga, terjemahan jarak ke selang.
- **Bab 03** (`6` subbab) — *Eksponen Bulat, Akar, dan Eksponen Rasional*: hukum pangkat, domain akar indeks genap vs ganjil, jebakan $\sqrt{x^2}=|x|$.
- **Bab 04** (`5` subbab) — *Aljabar Polinomial, Pemfaktoran Struktur, dan Teorema Sisa*: selisih pangkat $a^n-b^n$, pembagian bersusun/Horner, akar rasional.
- **Bab 05** (`7` subbab) — *Ekspresi Rasional, Pecahan Bersusun, dan Dekomposisi Pecahan Parsial Dasar*: domain implisit sebelum pencoretan, pecahan bersusun kalkulus, pecahan parsial faktor linear/kuadrat tak tereduksi.
- **Bab 06** (`6` subbab) — *Rasionalisasi Sekawan dan Aljabar Kuosien Selisih Pra-Kalkulus*: sekawan kuadratik & kubik, penyederhanaan $\frac{f(x+h)-f(x)}{h}$ untuk polinomial, pecahan, dan akar pada $h \neq 0$.
- **Bab 07** (`5` subbab) — *Persamaan Linear, Kuadrat, dan Reduksi Polinomial Derajat Tinggi*: diskriminan, melengkapkan kuadrat, persamaan bentuk kuadratik & akar dengan uji solusi semu (*extraneous roots*).
- **Bab 08** (`6` subbab) — *Pertidaksamaan Polinomial, Rasional, dan Diagram Tanda Faktor*: nol pembilang vs kutub penyebut, efek faktor berpangkat genap vs ganjil.
- **Bab 09** (`5` subbab) — *Pertidaksamaan Nilai Mutlak dan Pertidaksamaan Irasional*: syarat domain di bawah tanda akar digabung syarat tanda kuadrat kedua ruas.
- **Bab 10** (`6` subbab) — *Sistem Koordinat Kartesius, Jarak, Titik Tengah, dan Simetri Grafik*: uji aljabar simetri sumbu-$x$, sumbu-$y$, dan titik asal.
- **Bab 11** (`6` subbab) — *Garis Lurus, Kemiringan, Garis Sejajar-Tegak Lurus, dan Jarak Titik ke Garis*: bentuk titik-kemiringan $y-y_0=m(x-x_0)$ sebagai format baku garis singgung kalkulus.
- **Bab 12** (`5` subbab) — *Lingkaran, Melengkapkan Kuadrat Dua Peubah, dan Garis Singgung Aljabar*: ketegaklurusan jari-jari terhadap garis singgung lingkaran.
- **Bab 13** (`6` subbab) — *Irisan Kerucut I: Parabola dan Definisi Lokus Fokus-Direktriks*: sumbu tegak & mendatar, verifikasi lokus jarak, sifat cermin parabolik.
- **Bab 14** (`6` subbab) — *Irisan Kerucut II: Elips, Hiperbola, dan Eksentrisitas*: definisi jumlah/selisih jarak fokus, asimtot miring hiperbola $\frac{y-k}{b}=\pm\frac{x-h}{a}$.
- **Bab 15** (`5` subbab) — *Ukuran Sudut Radian, Busur, Juring, dan Geometri Segitiga Sebangun*: radian tak berdimensi, kecepatan sudut $\omega = v/r$, Teorema Thales.
- **Bab 16** (`7` subbab) — *Definisi Fungsi Trigonometri pada Lingkaran Satuan dan Segitiga Siku-Siku*: keenam rasio trigonometri, tanda empat kuadran, sudut acuan, nilai eksak sudut istimewa.
- **Bab 17** (`6` subbab) — *Identitas Pythagoras, Paritas, Kofungsi, dan Penyederhanaan Ekspresi Trigonometri*: $\sin(-x)=-\sin x$, $\cos(\frac{\pi}{2}-x)=\sin x$, penulisan satu fungsi dalam fungsi lain dengan tanda kuadran.
- **Bab 18** (`6` subbab) — *Rumus Penjumlahan Sudut, Sudut Ganda, Setengah Sudut, dan Hasil Kali-Jumlah*: reduksi pangkat $\sin^2 x = \frac{1-\cos 2x}{2}$ yang kelak vital pada integral trigonometri.
- **Bab 19** (`5` subbab) — *Persamaan Trigonometri Analitik serta Aturan Sinus dan Cosinus*: himpunan solusi periodik umum $2\pi k$, kasus ambigu SSA, luas segitiga $\frac{1}{2}ab\sin C$.
- **Bab 20** (`6` subbab) — *Sistem Koordinat Polar dan Grafik Kurva Polar Dasar Pra-Kalkulus*: konversi $(r,\theta)\leftrightarrow(x,y)$, kardioida, limaçon, mawar polar (`0` kalkulus polar).
- **Bab 21** (`6` subbab) — *Representasi Kurva Parametrik Aljabar dan Eliminasi Parameter Berdomain*: arah lintasan seiring parameter $t$, parameterisasi lingkaran/elips, batas domain terwaris.
