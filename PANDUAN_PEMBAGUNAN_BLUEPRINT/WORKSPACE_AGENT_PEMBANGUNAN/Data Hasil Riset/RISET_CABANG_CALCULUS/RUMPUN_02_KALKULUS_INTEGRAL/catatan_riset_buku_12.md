# Catatan Riset Materi — Buku 12: *Integral Tak Wajar*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 12.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 12.md` (`SHA256: ee600957e5b557dbce9d1bf6a2e8d2b13cd865ae2839702484d75c74a3b296df`, `118` baris, **`16` bab kerangka luar**, `0` subbab).
- **Temuan Kepatuhan Kritis:** Draf lama hanya memiliki **`16` bab**, melanggar batas bawah wajib **Pasal 8 Master Spec (`18–24` bab per buku)**. Melalui riset sumber primer, buku ini dimekarkan secara organik tanpa pengisi (*zero filler*) menjadi **`19 bab` (`110 subbab`)** dengan melengkapi tiga pilar teoretis dan aplikatif yang memang absen pada draf lama.
- **Apa yang Dipertahankan dari Draf Lama:**
  - Klasifikasi tajam **Tipe I** (batas tak hingga: $[a,\infty), (-\infty,b], (-\infty,\infty)$) dan **Tipe II** (singularitas ujung kiri, ujung kanan, dan titik interior), uji perbandingan langsung, uji perbandingan limit, konvergensi mutlak vs bersyarat, fungsi Gamma Euler $\Gamma(s)$, serta bab transisi menuju uji integral deret tak hingga (`Buku 30`) dan domain konvergensi transformasi Laplace (`Buku 36`).
- **Perbaikan Struktural dari Draf Lama (`16 bab` $\to$ **`19 bab, 110 subbab`**):**
  1. **Bab Simetri Cermin Eksponen-$p$ dan Keluarga Logaritmik Bertrand:** Mengontraskan secara berdampingan mengapa $\int_1^\infty x^{-p}\,dx$ konvergen untuk **$p > 1$**, sedangkan $\int_0^1 x^{-p}\,dx$ konvergen untuk **$p < 1$** (serta mengapa $p = 1$ gagal di **kedua rezim sekaligus**!), dilanjutkan keluarga Bertrand $\int_e^\infty \frac{dx}{x (\ln x)^q}$.
  2. **Bab Integral Tak Wajar Campuran (Tipe I + Tipe II Sekaligus) dan Pemecahan Multi-Singularitas:** Memformalkan kewajiban memecah integral di titik interior aman dengan masing-masing limit merdeka — dicontohkan langsung oleh permata `MIT 18.01 Lec 35`: $\int_0^\infty \frac{dx}{\sqrt{x^3+1}}$ dan $\int_0^\infty \frac{e^{-x}}{\sqrt{x}}\,dx$.
  3. **Bab Nilai Utama Cauchy (*Cauchy Principal Value*) vs Konvergensi Sejati, serta Bab Paradoks Geometri Tak-Terbatas (Terompet Gabriel) & Aplikasi Peluang/Laplace:** Mencegah kesalahan fatal menyamakan $\lim_{R\to\infty}\int_{-R}^R f(x)\,dx = 0$ dengan konvergensi $\int_{-\infty}^\infty f(x)\,dx$.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP2-INT-01` (`clp_integral_notes.tex`, `L10242–L10920`) & `SRC-APEX5-INT-04` (`text/06_Improper_Integration.tex`, `L1–L337`):**
   - Menegaskan aturan emas dekomposisi multi-titik: integral dengan $k$ buah ketakwajaran (ujung tak hingga maupun asimtot vertikal interior) wajib dipecah ke dalam $k$ sub-selang yang masing-masing hanya memuat **tepat satu** ketakwajaran di salah satu ujungnya, dan integral keseluruhan disebut **konvergen jika dan hanya jika ke-$k$ limit merdeka tersebut semuanya berhingga** (tidak boleh saling meniadakan $\infty - \infty$!).
2. **`SRC-MIT1801-INT-06` (`lec35.pdf`, Chunks `0–1` penuh):**
   - **Peluruhan Radioaktif Polonium-210:** Aktivitas awal $R$ dengan peluruhan $R e^{-kt}$ selama $[0,\infty)$ menghasilkan cacah inti total $\int_0^\infty R e^{-kt}\,dt = \frac{R}{k}$.
   - **Paradoks Kemudahan di Tak-Hingga:** $\int_0^M e^{-x^2}\,dx$ tak punya rumus elementer untuk $M$ berhingga mana pun, tetapi pada $M \to \infty$ bernilai eksak $\frac{\sqrt{\pi}}{2}$!
   - **Trik Laju Pertumbuhan untuk $\Gamma(n+1) = \int_0^\infty x^n e^{-x}\,dx$:** Pertidaksamaan naif $x^n < e^x$ hanya memberi $x^n e^{-x} < 1$ yang tak berguna di $[1,\infty)$; trik tajam Jerison adalah memakai **setengah eksponen** $\lim_{x\to\infty} \frac{x^n}{e^{x/2}} = 0$ sehingga untuk $x \ge A$ berlaku $x^n e^{-x} \le e^{x/2} e^{-x} = e^{-x/2}$ yang terintegralkan!
3. **`SRC-AC-INT-03` (`source/sec-6-5-improper.xml`, `L38–L90`):** Memotivasi integral tak wajar melalui fungsi rapat peluang eksponensial masa pakai lampu pijar $f(t) = 0.3 e^{-0.3t}$ pada $[0,\infty)$ dengan total peluang $\int_0^\infty 0.3 e^{-0.3t}\,dt = 1$.

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Simetri Cermin Geometris pada Kurva $y = x^{-3/2}$ vs $y = x^{-1/2}$:**
   - Kurva $y = x^{-1/2}$ dan inversnya $x = y^{-2} \iff y = x^{-1/2}$ memperlihatkan secara visual mengapa ekor $\int_1^\infty x^{-3/2}\,dx = 2$ dan cerobong vertikal $\int_0^1 x^{-1/2}\,dx = 2$ memiliki luas berhingga yang sama persis ($= 2$), sedangkan $y = 1/x$ gagal pada keduanya.
2. **Pemecahan Selang di $x = 1$ pada $\int_0^\infty \frac{dx}{\sqrt{x^3+1}}$ (`MIT 18.01 Lec 35` + Nilai Eksak Gamma):**
   - Pembandingan tunggal $\frac{1}{\sqrt{x^3+1}} < x^{-3/2}$ pada $[0,\infty)$ **gagal palsu** karena $\int_0^1 x^{-3/2}\,dx = +\infty$. Dengan memecah di $x = 1$: pada $[0,1]$ integran kontinu terbatas oleh $1$, pada $[1,\infty)$ terbatas oleh $x^{-3/2}$ dengan integral $2$, sehingga konvergen ketat dengan batas $\frac{1}{\sqrt{2}} < I < 3$ (nilai eksak terverifikasi Python 14 digit: $I = \frac{\Gamma(1/3)\Gamma(1/6)}{3\sqrt{\pi}} \approx 2.80436421065091$).
3. **Konvergensi Bersyarat Integral Dirichlet $\int_1^\infty \frac{\sin x}{x}\,dx$ via Integrasi Parsial:**
   - Pada $[1, R]$, integrasi parsial dengan $u = 1/x, dv = \sin x\,dx$ menghasilkan identitas eksak $\int_1^R \frac{\sin x}{x}\,dx = \cos 1 - \frac{\cos R}{R} - \int_1^R \frac{\cos x}{x^2}\,dx$. Ketika $R \to \infty$, $\frac{\cos R}{R} \to 0$ dan $\int_1^\infty \left|\frac{\cos x}{x^2}\right|dx \le \int_1^\infty \frac{dx}{x^2} = 1$, membuktikan konvergensi; sebaliknya $\int_1^\infty \frac{|\sin x|}{x}\,dx = +\infty$ (konvergen bersyarat, **tidak** konvergen mutlak!).
4. **Jebakan Nilai Utama Cauchy pada $\int_{-\infty}^\infty \frac{x}{1+x^2}\,dx$:**
   - Limit simetris $\lim_{R\to\infty}\int_{-R}^R \frac{x}{1+x^2}\,dx = 0$ untuk setiap $R > 0$, namun $\int_0^R \frac{x}{1+x^2}\,dx = \frac{1}{2}\ln(1+R^2) \to +\infty$, sehingga integral tak wajarnya **divergen**!

---

## 4. Rencana Arsitektur 19 Bab (`110 Subbab`) — Buku 12

1. **Bab 1 — Mengapa Integral Riemann Klasik Tidak Cukup: Ketakhinggaan Domain dan Ledakan Integran** (`6` subbab)
2. **Bab 2 — Integral Tak Wajar Tipe I pada Selang $[a, \infty)$ dan $(-\infty, b]$** (`5` subbab)
3. **Bab 3 — Integral Tak Wajar Dua Ujung $(-\infty, \infty)$ dan Jebakan Nilai Utama Cauchy** (`6` subbab)
4. **Bab 4 — Integral Tak Wajar Tipe II: Asimtot Vertikal di Ujung Kiri atau Ujung Kanan Selang** (`6` subbab)
5. **Bab 5 — Singularitas di Titik Interior dan Diagnosis Runtuhnya Teorema Dasar Kalkulus Naif** (`5` subbab)
6. **Bab 6 — Keluarga Acuan Eksponen-$p$, Simetri Cermin $\infty$ vs $0^+$, dan Integral Logaritmik Bertrand** (`6` subbab)
7. **Bab 7 — Integral Tak Wajar Campuran (Tipe I + Tipe II) dan Aturan Dekomposisi Multi-Titik** (`7` subbab)
8. **Bab 8 — Substitusi Peubah dan Integrasi Parsial di Bawah Tanda Limit Tak Wajar** (`6` subbab)
9. **Bab 9 — Sifat Monoton Terbatas dan Uji Perbandingan Langsung Integran Non-Negatif** (`5` subbab)
10. **Bab 10 — Asimtotik Ekor vs Asimtotik Singularitas dan Uji Perbandingan Limit** (`6` subbab)
11. **Bab 11 — Hirarki Laju Pertumbuhan Eksponensial-Polinomial-Logaritma dalam Uji Konvergensi** (`6` subbab)
12. **Bab 12 — Konvergensi Mutlak untuk Integran Berganti Tanda** (`5` subbab)
13. **Bab 13 — Konvergensi Bersyarat dan Mekanisme Peredaman Osilasi ($\int_1^\infty \frac{\sin x}{x^p}\,dx$)** (`7` subbab)
14. **Bab 14 — Geometri Daerah Tak-Terbatas dan Paradoks Terompet Gabriel ($V = \pi$, $S = +\infty$)** (`6` subbab)
15. **Bab 15 — Fungsi Gamma Euler $\Gamma(s)$ dan Pengantar Fungsi Beta sebagai Integral Tak Wajar** (`5` subbab)
16. **Bab 16 — Integral Gaussian, Fungsi Galat Komplemen $\operatorname{erfc}(x)$, dan Rapat Peluang Tak-Terbatas** (`6` subbab)
17. **Bab 17 — Integral Berparameter Berdomain Tak-Hingga: Absis Konvergensi Transformasi Laplace** (`6` subbab)
18. **Bab 18 — Penaksiran Sisa Ekor (*Tail Bound*) untuk Penghitungan Numerik Integral Tak Wajar** (`6` subbab)
19. **Bab 19 — Sintesis Diagnostik Integral Tak Wajar dan Jembatan ke Uji Integral Deret (`Buku 30`)** (`5` subbab)
