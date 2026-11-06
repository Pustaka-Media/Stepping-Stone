# Catatan Riset Materi — Buku 11: *Teknik Integrasi*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 11.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 11.md` (`SHA256: 5070f6a928a6b320e0e32feb0b87fe606f8ced550319322d3a9b271c572657dd`, `160` baris, `22` bab kerangka luar, `0` subbab).
- **Misi Buku 11:** Menjadi gudang senjata simbolik utama seluruh seri *Calculus* — mengubah ekspresi aljabar, transenden, trigonometri, radikal kuadratik, dan fungsi rasional sembarang menjadi bentuk kanonik yang dapat diintegralkan secara eksak, sekaligus memberi pembaca ketajaman diagnostik untuk **membedakan integral yang dapat diselesaikan secara elementer dari integral tak-elementer Liouville** (sehingga tidak membuang jam kerja untuk mengejar rumus tertutup yang secara matematis tidak ada!).
- **Apa yang Dipertahankan dari Draf Lama (`22` bab):**
  - Jumlah bab `22` pada draf lama sudah sangat proporsional dan mempertahankan alur: penyegaran substitusi struktur $\to$ IBP dasar, berulang, & siklik $\to$ integral trigonometri $\to$ tiga substitusi trigonometri radikal $\to$ pecahan parsial 4 kasus (pembagian polinomial lebih dulu, faktor linear berbeda, linear berulang, kuadrat tak-tereduksi, kuadrat berulang) $\to$ rasionalisasi akar $\sqrt[n]{ax+b}$ $\to$ substitusi setengah sudut Weierstrass $t=\tan(x/2)$ $\to$ substitusi hiperbolik $\to$ integral tak-elementer & pohon strategi pemilihan metode.
- **Perbaikan Kritis atas Kekosongan Materi Draf Lama (`22 bab` dipertahankan $\to$ **`22 bab, 129 subbab`**):**
  1. **Menambal Kekosongan Fatal Keluarga $\int \tan^m x \sec^n x\,dx$, $\int \sec x\,dx$, $\int \sec^3 x\,dx$, dan Hasil Kali Sudut-Berbeda $\sin(\alpha x)\cos(\beta x)$:**
     - Draf lama hanya memiliki satu bab pangkat $\sin$ dan $\cos$, melupakan sama sekali $\tan^m x \sec^n x$! Padahal di `Buku 13`, panjang busur parabola $y = x^2$, panjang busur spiral Archimedes $r = \theta$, dan luas hiperbola bermuara langsung pada $\int \sec^3\theta\,d\theta$ dan $\int \sec\theta\,d\theta$, sementara ortogonalitas $\sin(mx)\cos(nx)$ dibutuhkan di `Buku 34` (*Deret Fourier dan Aplikasi*)!
  2. **Menambahkan Bab Melengkapkan Kuadrat Umum $ax^2 + bx + c$:** Menjembatani secara sistematis pemecahan turunan penyebut $\frac{A(2ax+b)+B}{ax^2+bx+c}$ dengan substitusi trigonometri segitiga siku-siku pada $\sqrt{ax^2+bx+c}$ (`MIT 18.01 Lec 28`).
  3. **Memformalkan Metode Tabular IBP & Rumus Reduksi Umum (Termasuk Rumus Wallis $\int_0^{\pi/2}\sin^n x\,dx$):** Memadatkan duplikasi bab "manipulasi awal" pada draf lama agar setiap bab benar-benar padat substansi.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP2-INT-01` (`clp_integral_notes.tex`, `L5618–L6025` & `L6854–L7120`):**
   - Menyajikan **5 kasus paritas lengkap** untuk $\int \tan^m x \sec^n x\,dx$: (1) $m$ ganjil sebarang $n$ via $u=\cos x$; (2) $m$ ganjil, $n\ge 1$ via $u=\sec x$; (3) $n \ge 2$ genap via $u=\tan x$; (4) $m$ genap, $n=0$ via reduksi $\tan^2 x = \sec^2 x - 1$; (5) $m$ genap, $n$ ganjil via reduksi IBP $\sec^n x$ atau substitusi rasional $u = \sin x$.
   - Menyajikan **tiga derivasi jujur $\int \sec x\,dx$**: (a) pengali $\frac{\sec x+\tan x}{\sec x+\tan x}$ (terkait proyeksi peta navigasi Mercator!), (b) penemuan kembali tanpa hafalan dari penjumlahan $\frac{d}{dx}(\sec x + \tan x) = \sec x(\sec x + \tan x)$, dan (c) substitusi $u = \sin x \implies \int \frac{du}{1-u^2} = \frac{1}{2}\ln\frac{1+\sin x}{1-\sin x}+C$, lengkap dengan bukti aljabar bahwa kedua bentuk logaritma tersebut **identik eksak** karena $\frac{1+\sin x}{1-\sin x} = \frac{(1+\sin x)^2}{\cos^2 x} = (\sec x + \tan x)^2$!
2. **`SRC-MIT1801-INT-06` (`lec28.pdf`, `lec29.pdf`, `lec30.pdf`):**
   - **Segitiga Siku-Siku Pembalik Substitusi (`lec28.pdf`):** Menyederhanakan $\sin(2u) = 2\sin u\cos u$ pada $\int \sqrt{a^2-x^2}\,dx$ sehingga bebas dari ekspresi canggung $\sin(2\arcsin(x/a))$.
   - **Metode Tutup Heaviside (*Cover-Up Method*, `lec29.pdf`):** Berlaku super cepat bukan hanya untuk seluruh faktor linear tunggal, tetapi juga langsung memberikan **koefisien pangkat tertinggi** $B_k$ pada faktor linear berulang $(x-r)^k$ sebelum sisa koefisien diselesaikan lewat evaluasi titik mudah ($x=0, \pm 1$) atau perbandingan koefisien!
   - **Filosofi Integral Tak-Elementer (`lec30.pdf`):** Perubahan satu eksponen saja mengubah $\int x e^x\,dx$ (mudah) menjadi $\int \frac{e^x}{x}\,dx$ (tak-elementer) dan $\int \arctan x\,dx$ (mudah via IBP dengan $dv=1\,dx$) menjadi $\int (\arctan x)^2\,dx$ (tak-elementer).

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Integrasi Parsial Siklik Peredaman-Osilasi (`int e^{2x} sin(3x) dx`):**
   - Dua langkah IBP mengembalikan kelipatan integral semula $I = \frac{1}{3}e^{2x}(-\cos 3x) + \frac{2}{9}e^{2x}\sin 3x - \frac{4}{9}I \implies \frac{13}{9}I = \dots$, menghasilkan rumus umum tertutup $\int e^{ax}\sin(bx)\,dx = \frac{e^{ax}(a\sin bx - b\cos bx)}{a^2+b^2} + C$.
2. **Integral Kubik Sekan Penopang Panjang Busur Parabola (`int sec^3 x dx`):**
   - Memilih $u = \sec x, dv = \sec^2 x\,dx$ menghasilkan $I = \sec x\tan x - \int \sec x(\sec^2 x - 1)\,dx = \sec x\tan x - I + \int \sec x\,dx$, sehingga:
     $$\int \sec^3 x\,dx = \frac{1}{2}\Big(\sec x\tan x + \ln|\sec x + \tan x|\Big) + C.$$
3. **Melengkapkan Kuadrat + Substitusi Sekan (`MIT 18.01 Lec 28`, `int dx / sqrt(x^2 + 4x)`):**
   - Menulis $x^2 + 4x = (x+2)^2 - 4$ dan $x+2 = 2\sec u$ mereduksi integral ke $\int \sec u\,du = \ln\left|\frac{x+2}{2} + \frac{\sqrt{x^2+4x}}{2}\right| + C = \ln\left|x + 2 + \sqrt{x^2+4x}\right| + \tilde{C}$ (penyerapan $-\ln 2$ ke dalam konstanta integrasi $\tilde{C}$, sebuah jebakan favorit saat membandingkan jawaban manual vs CAS!).
4. **Dekomposisi Pecahan Parsial Campuran Faktor Berulang & Kuadrat Tak-Tereduksi (`1 / ((x-1)^2 (x^2+1))`):**
   - Cover-up Heaviside di $x=1$ langsung memberi koefisien $(x-1)^{-2}$ sebesar $B = \frac{1}{1^2+1} = \frac{1}{2}$; evaluasi aljabar memberi identitas rasional eksak:
     $$\frac{1}{(x-1)^2(x^2+1)} = -\frac{1}{2(x-1)} + \frac{1}{2(x-1)^2} + \frac{x}{2(x^2+1)},$$
     dengan antiturunan $-\frac{1}{2}\ln|x-1| - \frac{1}{2(x-1)} + \frac{1}{4}\ln(x^2+1) + C$ (suku $\arctan x$ lenyap murni karena koefisien konstanta di atas $x^2+1$ bernilai $0$!).

---

## 4. Rencana Arsitektur 22 Bab (`129 Subbab`) — Buku 11

1. **Bab 1 — Anatomi Struktur Aljabar Integran dan Strategi Substitusi Bertingkat** (`6` subbab)
2. **Bab 2 — Integrasi Parsial Dasar: Kebalikan Aturan Hasil Kali dan Pemilihan $u$-$dv$ (LIATE)** (`5` subbab)
3. **Bab 3 — Integrasi Parsial Berulang dan Metode Tabular Bertanda (*DI Method*)** (`6` subbab)
4. **Bab 4 — Integrasi Parsial Siklik, Penggeseran Konstanta $v$, dan Integrasi Fungsi Invers Tunggal** (`7` subbab)
5. **Bab 5 — Rumus Reduksi Rekursif ($\int x^n e^{ax}\,dx$, $\int (\ln x)^n\,dx$, dan Rumus Wallis)** (`5` subbab)
6. **Bab 6 — Integral Pangkat Sinus-Kosinus $\int \sin^m x \cos^n x\,dx$ dan Hasil Kali Sudut Berbeda** (`6` subbab)
7. **Bab 7 — Integral Keluarga Tangen-Sekan $\int \tan^m x \sec^n x\,dx$ dan Kotangen-Kosekan** (`6` subbab)
8. **Bab 8 — Tiga Derivasi $\int \sec x\,dx$, Rumus Reduksi $\int \sec^n x\,dx$, dan Ekuivalensi Antar-Wujud Jawaban** (`7` subbab)
9. **Bab 9 — Melengkapkan Kuadrat Bentuk $ax^2 + bx + c$ dan Pemisahan Pembilang Linear** (`5` subbab)
10. **Bab 10 — Substitusi Trigonometri Bentuk $\sqrt{a^2 - x^2}$ dengan $x = a\sin\theta$** (`6` subbab)
11. **Bab 11 — Substitusi Trigonometri Bentuk $\sqrt{a^2 + x^2}$ dengan $x = a\tan\theta$** (`6` subbab)
12. **Bab 12 — Substitusi Trigonometri Bentuk $\sqrt{x^2 - a^2}$ dengan $x = a\sec\theta$ dan Kehati-hatian Tanda Domain** (`7` subbab)
13. **Bab 13 — Substitusi Hiperbolik ($x = a\sinh t, a\cosh t, a\tanh t$) sebagai Alternatif Bebas Segitiga** (`6` subbab)
14. **Bab 14 — Pembagian Polinomial Panjang dan Reduksi Fungsi Rasional Tak-Sejati** (`5` subbab)
15. **Bab 15 — Dekomposisi Pecahan Parsial I: Faktor Linear Berbeda dan Metode Tutup Heaviside** (`6` subbab)
16. **Bab 16 — Dekomposisi Pecahan Parsial II: Faktor Linear Berulang** (`6` subbab)
17. **Bab 17 — Dekomposisi Pecahan Parsial III: Faktor Kuadrat Tak-Tereduksi Tunggal** (`5` subbab)
18. **Bab 18 — Dekomposisi Pecahan Parsial IV: Faktor Kuadrat Tak-Tereduksi Berulang dan Substitusi Tangen** (`6` subbab)
19. **Bab 19 — Substitusi Rasionalisasi Akar ($\sqrt[n]{ax+b}$, Pangkat Pecahan Campuran, dan Bentuk Euler Ringan)** (`6` subbab)
20. **Bab 20 — Substitusi Rasional Setengah Sudut Weierstrass $t = \tan(x/2)$ dan Alternatif $t = \tan x$** (`5` subbab)
21. **Bab 21 — Batas Simbolik Liouville: Mengenali Integral Tak-Elementer dan Rekonsiliasi Keluaran CAS** (`6` subbab)
22. **Bab 22 — Pohon Keputusan Pemilihan Teknik Integrasi dan Latihan Sintesis Multi-Tahap** (`6` subbab)
