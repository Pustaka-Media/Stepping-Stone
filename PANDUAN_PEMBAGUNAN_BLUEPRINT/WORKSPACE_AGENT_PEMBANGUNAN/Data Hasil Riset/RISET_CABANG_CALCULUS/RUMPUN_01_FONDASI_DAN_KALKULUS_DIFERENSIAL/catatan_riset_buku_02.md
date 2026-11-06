# Catatan Riset Mendalam — Buku 02: Fungsi, Grafik, dan Pemodelan pra-Kalkulus

## 1. Posisi Pedagogis & Pemulihan Cakupan Kritis
- **Peran dalam Rumpun 01:** Mengubah cara pandang pembaca dari "rumus statis" menjadi **pemetaan dinamis antarbesaran yang berubah beriringan (*changing in tandem*)**, sekaligus menguasai penuh seluruh keluarga fungsi transenden elementer sebelum memasuki limit (`Buku 03`) dan diferensiasi (`Buku 04` & `Buku 07`).
- **Temuan Korektif Utama atas Draf Lama:** Draf lama `Blueprint Buku 02.md` melewatkan **100% keluarga fungsi eksponensial, bilangan Euler $e$, fungsi logaritma, model pendinginan/logistik, dan fungsi siklometrik (invers trigonometri)**, padahal catatan cakupannya sendiri menugaskan sifat elementer fungsi eksponensial dan logaritmik di buku ini! Rekonstruksi kita memulihkan seluruh keluarga fungsi elementer tersebut secara tuntas tanpa menggunakan turunan.

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Perubahan Beriringan & Geometri Wadah Air Tanpa Kalkulus (`active-calculus/prep` `source/sec-changing-in-tandem.xml` `L95–L255`):**
   - Bandingkan pengisian debit konstan ke akuarium balok ($V = 8h \implies h = V/8$, grafik linear) dengan tangki kerucut terbalik berjari-jari puncak $2\text{ ft}$ dan tinggi $4\text{ ft}$ ($r/h = 1/2 \implies V = \frac{\pi}{12}h^3 \implies h(V) = \sqrt[3]{\frac{12}{\pi}V}$). Tanpa satu pun rumus turunan, pembaca melihat secara kuantitatif mengapa kenaikan permukaan air pada kerucut awalnya sangat curam lalu melambat (cekung ke bawah) — fondasi intuitif tak ternilai bagi kecekungan (`Buku 06`) dan laju berkaitan (`Buku 05`)!
2. **Urutan Transformasi Grafik yang Tak Komutatif (`active-calculus/prep` `source/sec-changing-transformations.xml` `L253–L356`):**
   - Buktikan secara aljabar dan titik jangkar mengapa $2r(x+1) - 1 \neq 2[r(x+1) - 1]$: pada titik $(2,-1)$ milik $r$, ekspresi pertama memetakan $(2,-1) \to (1,-1) \to (1,-2) \to (1,-3)$, sedangkan urutan terbalik memetakannya ke $(1,-4)$!
3. **Kegagalan Perangkat Lunak Plot & Anatomi Fungsi Rasional (`active-calculus/prep` `source/sec-poly-rational-features.xml` `L85–L315`):**
   - Pada $q(x) = \frac{(x-2)(x^2-9)}{(x-3)(x-1)^2} = \frac{(x-2)(x-3)(x+3)}{(x-3)(x-1)^2}$, faktor $(x-3)$ yang tercoret menciptakan **lubang terhapuskan di $(3, 3/2)$** yang luput dari Desmos/perangkat plot, sementara faktor kuadrat $(x-1)^2$ di penyebut dengan pembilang $(1-2)(1+3) = -4 < 0$ menyebabkan grafik **meluncur ke $-\infty$ di KEDUA sisi $x = 1$ tanpa berganti tanda**!
   - Tegaskan pula jebakan maut: $p(a)=0$ sekaligus $q(a)=0$ **TIDAK menjamin lubang** — pada $r(x) = \frac{x-a}{(x-a)^2}$, titik $x=a$ tetap merupakan **asimtot tegak**!
4. **Basis Alami $e$, Pendinginan Newton, dan Daya Dukung Logistik (`active-calculus/prep` `source/sec-exp-e.xml` `L52–L95`, `sec-exp-temp-pop.xml` `L1–L156`):**
   - Setiap fungsi eksponensial $b^t$ ($b>0, b\neq 1$) adalah penskalaan horizontal $e^{kt}$ dengan $k = \ln b$.
   - Model eksponensial tergeser $F(t) = a e^{-kt} + c$ menangkap suhu kesetimbangan ruangan $c$ pada Hukum Pendinginan Newton, sedangkan fungsi logistik $P(t) = \frac{A}{1 + M e^{-kt}}$ menjelaskan transisi bentuk-S dari pertumbuhan hampir eksponensial di awal menuju batas daya dukung (*carrying capacity*) $A$.
5. **Perspektif Ganda Fungsi Invers & Segitiga Siku-Siku Siklometrik (`active-calculus/prep` `sec-changing-inverse.xml` `L59–L95`, `sec-trig-inverse.xml` `L1–L95`, `Mathlib4` `IntermediateValue.lean` `L42–L43`):**
   - Dalam pemodelan fisis (mis. $F = g(C) = \frac{9}{5}C + 32 \iff C = g^{-1}(F) = \frac{5}{9}(F - 32)$), **jangan menukar simbol $C$ dan $F$** karena keduanya melambangkan besaran fisis nyata!
   - Pembatasan domain kanonik $\sin: [-\pi/2,\pi/2] \to [-1,1]$, $\cos: [0,\pi] \to [-1,1]$, $\tan: (-\pi/2,\pi/2) \to \mathbb{R}$ melahirkan identitas aljabar murni $\cos(\arcsin x) = \sqrt{1-x^2}$ dan $\sec(\arctan x) = \sqrt{1+x^2}$ yang akan langsung dipakai pada penurunan turunan fungsi invers di `Buku 07`.

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Mengira $f(a+b) = f(a) + f(b)$ berlaku untuk semua fungsi (padahal $(a+b)^2 \neq a^2+b^2$, $\sin(a+b)\neq\sin a+\sin b$, $\ln(a+b)\neq\ln a+\ln b$).
- Menerapkan urutan transformasi vertikal terbalik pada $g(x) = a f(x-b) + c$ (menggeser vertikal $c$ sebelum meregangkan $a$).
- Menyamakan notasi fungsi invers $f^{-1}(x)$ dengan kebalikan perkalian $[f(x)]^{-1} = \frac{1}{f(x)}$ (terutama pada $\sin^{-1} x = \arcsin x \neq \csc x$).
- Mengira $\arcsin(\sin \theta) = \theta$ untuk semua $\theta \in \mathbb{R}$, padahal untuk $\theta = \frac{3\pi}{4}$ nilainya adalah $\frac{\pi}{4}$!

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`20` Bab, `116` Subbab)
- **Bab 01** (`6` subbab) — *Konsep Pemetaan Fungsi, Domain Alami, dan Empat Representasi*
- **Bab 02** (`5` subbab) — *Besaran yang Berubah Beriringan dan Laju Perubahan Rata-Rata* (akuarium balok vs tangki kerucut Boelkins)
- **Bab 03** (`6` subbab) — *Monotonisitas, Ekstremum Grafis Awal, dan Paritas Genap-Ganjil*
- **Bab 04** (`5` subbab) — *Fungsi Sepotong-Sepotong, Nilai Mutlak, dan Fungsi Tangga Bilangan Bulat* ($\lfloor x \rfloor$, $\lceil x \rceil$)
- **Bab 05** (`6` subbab) — *Transformasi Grafik: Pergeseran, Penskalaan, Pencerminan, dan Urutan Non-Komutatif*
- **Bab 06** (`7` subbab) — *Aljabar Fungsi, Komposisi Bersarang, dan Dekomposisi Ekspresi* (persiapan langsung Aturan Rantai `Buku 04`)
- **Bab 07** (`5` subbab) — *Fungsi Satu-Satu, Uji Garis Mendatar, dan Konstruksi Fungsi Invers*
- **Bab 08** (`6` subbab) — *Fungsi Linear, Kuadrat, dan Pemodelan Titik Impas serta Optimasi Kuadratik*
- **Bab 09** (`6` subbab) — *Fungsi Pangkat, Akar, dan Hukum Penskalaan Alometrik* ($x^p$ bulat positif, negatif, pecahan)
- **Bab 10** (`5` subbab) — *Fungsi Polinomial: Multiplisitas Akar, Titik Balik Lokal, dan Perilaku Ujung*
- **Bab 11** (`6` subbab) — *Fungsi Rasional: Lubang Terhapuskan, Tiang Ganda, Asimtot, dan Diagram Tanda*
- **Bab 12** (`6` subbab) — *Keluarga Fungsi Eksponensial, Pertumbuhan-Peluruhan, dan Basis Alami Euler e* (**DIPULIHKAN PENUH**)
- **Bab 13** (`5` subbab) — *Fungsi Logaritma sebagai Invers Eksponensial dan Hukum Aljabar Logaritma* (**DIPULIHKAN PENUH**)
- **Bab 14** (`6` subbab) — *Persamaan Eksponensial-Logaritmik dan Skala Logaritmik Sains* (pH, desibel, magnitudo momen)
- **Bab 15** (`6` subbab) — *Model Eksponensial Tergesernya Newton dan Kurva Pertumbuhan Logistik* ($P(t) = A/(1+Me^{-kt})$)
- **Bab 16** (`5` subbab) — *Fungsi Melingkar Periodik dan Parameterisasi Gelombang Sinusoidal* ($A\cos(B(t-C))+D$)
- **Bab 17** (`7` subbab) — *Pembatasan Domain Fungsi Siklometrik (Arcsin, Arccos, Arctan) dan Identitas Segitiga* (**DIPULIHKAN PENUH**)
- **Bab 18** (`6` subbab) — *Pengantar Fungsi Hiperbolik Katenaria sebagai Kombinasi Eksponensial* ($\sinh, \cosh, \tanh$)
- **Bab 19** (`6` subbab) — *Konstruksi Model Matematika dari Geometri, Fisika, dan Ekonomi*
- **Bab 20** (`6` subbab) — *Pencocokan Model Linearisasi Logaritmik dan Sintesis Pra-Kalkulus Menuju Limit*
