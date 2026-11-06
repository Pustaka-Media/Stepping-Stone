# Catatan Riset Materi — Buku 10: *Integral Tentu dan Teorema Dasar Kalkulus*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 10.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 10.md` (`SHA256: de04f252bede93bcb776ec1087eabff8410613769de02965579db7d9c6fb5a93`, `138` baris, `19` bab kerangka luar, `0` subbab).
- **Misi Buku 10:** Menjadi jantung teoretis seluruh Rumpun 02 — membangun **integral tentu Riemann** secara mandiri dari limit penjumlahan pias berhingga, mengukuhkan **eksistensi, sifat aljabar-urutan, dan Teorema Nilai Rata-Rata Integral**, lalu menyatukan dua cabang besar kalkulus (turunan di Rumpun 01 dan antiturunan di `Buku 09`) melalui **Teorema Dasar Kalkulus Bagian I dan Bagian II**.
- **Apa yang Dipertahankan dari Draf Lama:**
  1. Konstruksi bertahap: masalah luas & akumulasi laju $\to$ partisi & jumlah Riemann kiri/kanan/tengah/umum $\to$ definisi limit norma partisi $\|P\|\to 0$ $\to$ kriteria keterintegralan fungsi kontinu, monoton, dan kontinu bagian demi bagian $\to$ sifat linearitas, aditivitas selang, monotonisitas, nilai mutlak $|\int f| \le \int |f|$, dan TNR Integral $\to$ TDK I & aturan Leibniz batas bergerak $\to$ TDK II $\to$ substitusi integral tentu $\to$ simetri paritas & pergeseran periodik $\to$ hampiran numerik pengantar.
  2. Kepemilikan eksklusif **Teorema Nilai Rata-Rata untuk Integral** di `Buku 10` (sehingga `Buku 14` cukup mengacu tanpa pengulangan bukti).
- **Perbaikan Struktural dari Draf Lama (`19 bab` $\to$ **`21 bab, 123 subbab`**):**
  1. **Menambahkan Bab Notasi Sigma, Teleskopik, & Rumus Kuasa Faulhaber (Beserta Bukti Geometris Piramida Tangga 3D):** Tanpa bab ini, limit jumlah Riemann polinomial hanya menjadi klaim tanpa perhitungan tuntas.
  2. **Menghapus Penyerobotan Integral Tak Wajar pada Bab 16 Draf Lama & Menggantinya dengan Dua Bab Sah Milik `Buku 10`:**
     - **Bab Fungsi Integral Tak-Elementer & Konstruksi Deduktif Logaritma Natural** ($\operatorname{erf}(x)$, Fresnel $S(x), C(x)$, integral logaritmik prima $\operatorname{Li}(x)$, serta konstruksi $\ln x := \int_1^x \frac{dt}{t}$ yang membuktikan $\ln(ab)=\ln a + \ln b$ murni dari aditivitas + substitusi skala!);
     - **Bab Audit Hipotesis TDK & Diagnosis Kegagalan pada Ketidakkontinuan / Singularitas Interior** (menjelaskan secara formal mengacu `FundThmCalculus.lean` mengapa menerapkan $F(b)-F(a)$ secara buta pada $\int_{-1}^1 x^{-2}\,dx = -2$ melanggar syarat keterdiferensialan di $x=0$, sambil mengarahkan evaluasi limit tak wajarnya secara tertib ke `Buku 12`).
  3. **Memisahkan Perpindahan Bertanda vs Jarak Tempuh Total $\int_a^b |v(t)|\,dt$ dalam Bab Teorema Perubahan Bersih.**

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP2-INT-01` (`clp_integral_notes.tex`, `L2426–L2590`) & `SRC-MATHLIB4-INT-05` (`FundThmCalculus.lean`, `L664` & `L1128–L1180`):**
   - Menunjukkan bukti non-sirkular TDK I melalui apitan selisih akumulasi $\frac{F(x+h)-F(x)}{h} = \frac{1}{h}\int_x^{x+h} f(t)\,dt$ di antara $\min_{[x,x+h]} f$ dan $\max_{[x,x+h]} f$, lalu menurunkan TDK II dari TDK I + Teorema Selisih Konstanta (`Buku 09`) melalui $G(x) - \int_a^x f(t)\,dt = \text{konstan}$.
   - Di `FundThmCalculus.lean` (`integral_eq_sub_of_hasDerivAt`, `L1148`), syarat `∀ x ∈ uIcc a b, HasDerivAt f (f' x) x` memperlihatkan bahwa **satu titik tunggal** tempat $F'$ gagal ada sudah cukup menggugurkan rumus $F(b)-F(a)$.
2. **`SRC-MIT1801-INT-06` (`unit3_who_sept24.pdf`, Chunks `0–2`):**
   - **Bukti Geometris Piramida Tangga 3D (Lecture 18):** Menyusun balok-balok $k \times k \times 1$ membungkus limas persegi bervolume $\frac{1}{3}n^3$ dari luar dan dibungkus limas bervolume $\frac{1}{3}(n+1)^3$ dari luar, menghasilkan $\frac{1}{3}n^3 < \sum_{k=1}^n k^2 < \frac{1}{3}(n+1)^3$ tanpa induksi!
   - **Model Pinjaman Kontinu Berbunga Sederhana/Majemuk (Lecture 18 Ex 3):** Meminjam uang dengan laju kontinu $f(t)$ sepanjang $t \in [0,1]$ dengan bunga $r$ menghasilkan kewajiban akhir tahun $\int_0^1 f(t)(1 + r(1-t))\,dt$.
   - **Penaksiran Kriptografi RSA Cacah Bilangan Prima 200-Digit (Lecture 20):** Banyaknya bilangan prima 200-digit didekati oleh $\int_{10^{200}}^{10^{201}} \frac{dt}{\ln t}$. Sekalipun $\int \frac{dt}{\ln t}$ tak-elementer, sifat monoton turun $\frac{1}{\ln t}$ pada $[10^{200}, 10^{201}]$ langsung mengapit nilainya secara ketat menggunakan pertidaksamaan perbandingan integral!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Evaluasi Limit Jumlah Riemann Kanan Eksak pada Selang Tidak Dimulai dari Nol (`[1, 3]`):**
   - Untuk $f(x) = x^2 - 2x$ pada $[1,3]$ dengan $\Delta x = \frac{2}{n}$ dan $x_k = 1 + \frac{2k}{n}$, penyederhanaan $(1 + \frac{2k}{n})^2 - 2(1 + \frac{2k}{n}) = \frac{4k^2}{n^2} - 1$ menghasilkan bentuk tertutup rasional eksak untuk setiap $n \ge 1$:
     $$R_n = \frac{2}{3} + \frac{4}{n} + \frac{4}{3n^2} \xrightarrow{n \to \infty} \frac{2}{3} = \left[\frac{x^3}{3} - x^2\right]_1^3,$$
     meskipun daerahnya memotong sumbu-$x$ di $x=2$ (luas bertanda negatif pada $[1,2)$ dan positif lebih besar pada $(2,3]$!).
2. **Aturan Leibniz Dua Batas Bergerak Tak-Elementer (`G(x) = int_{x^2}^{x^3} exp(-t^2) dt`):**
   - Tanpa perlu mencari antiturunan $e^{-t^2}$, pemecahan di titik tetap $0$ dan aturan rantai menghasilkan eksak $G'(x) = 3x^2 e^{-x^6} - 2x e^{-x^4}$ (terverifikasi numerik presisi $10^{-14}$).
3. **Teorema Nilai Rata-Rata Integral Eksak (`f(x) = x^2` pada `[0, 3]`):**
   - $f_{\text{rata}} = \frac{1}{3-0}\int_0^3 x^2\,dx = 3$, tercapai di $c = \sqrt{3} \approx 1.732 > 1.5$ (di sebelah kanan titik tengah selang karena kurva cekung ke atas!).
4. **Apitan Kriptografi Bilangan Prima 200-Digit Murni via Pertidaksamaan Integral (`MIT 18.01 Lec 20`):**
   - Karena $\frac{1}{201\ln 10} \le \frac{1}{\ln t} \le \frac{1}{200\ln 10}$ untuk seluruh $t \in [10^{200}, 10^{201}]$ dengan panjang selang $9\times 10^{200}$:
     $$1.9446 \times 10^{198} < \int_{10^{200}}^{10^{201}} \frac{dt}{\ln t} < 1.9544 \times 10^{198},$$
     membuktikan ketersediaan hampir $2 \times 10^{198}$ kandidat prima kunci RSA hanya dengan pertidaksamaan dasar integral tentu!

---

## 4. Rencana Arsitektur 21 Bab (`123 Subbab`) — Buku 10

1. **Bab 1 — Masalah Luas Daerah Melengkung, Laju Akumulasi, dan Pendekatan Poligon Dalam-Luar** (`6` subbab)
2. **Bab 2 — Notasi Sigma, Penjumlahan Teleskopik, dan Rumus Jumlah Kuasa Bilangan Asli** (`5` subbab)
3. **Bab 3 — Partisi Selang, Titik Sampel, dan Konstruksi Jumlah Riemann Kiri, Kanan, dan Tengah** (`6` subbab)
4. **Bab 4 — Definisi Integral Tentu Riemann, Limit Norma Partisi, dan Interpretasi Luas Bertanda** (`7` subbab)
5. **Bab 5 — Evaluasi Integral Tentu Langsung dari Limit Jumlah Riemann dan Geometri Dasar** (`6` subbab)
6. **Bab 6 — Kriteria Keterintegralan Riemann: Fungsi Kontinu, Monoton, dan Diskontinu Berhingga** (`5` subbab)
7. **Bab 7 — Fungsi Tak-Terintegralkan Riemann (Contoh Dirichlet) dan Batas Konsep Integral Riemann** (`6` subbab)
8. **Bab 8 — Kelinearan Integral Tentu, Konvensi Pembalikan Batas, dan Aditivitas Selang** (`6` subbab)
9. **Bab 9 — Sifat Urutan, Pertidaksamaan Perbandingan, Ketaksamaan Nilai Mutlak, dan Penaksiran Integral** (`5` subbab)
10. **Bab 10 — Nilai Rata-Rata Kontinu dan Teorema Nilai Rata-Rata untuk Integral** (`6` subbab)
11. **Bab 11 — Fungsi Akumulasi Luas $F(x) = \int_a^x f(t)\,dt$ dan Sifat Kekontinuan-Kemonotonannya** (`6` subbab)
12. **Bab 12 — Teorema Dasar Kalkulus Bagian Pertama dan Aturan Diferensiasi Leibniz Berbatas Bergerak** (`7` subbab)
13. **Bab 13 — Teorema Dasar Kalkulus Bagian Kedua: Jembatan Evaluasi Antiturunan dan Integral Tentu** (`6` subbab)
14. **Bab 14 — Teorema Perubahan Bersih (*Net Change*), Perpindahan vs Jarak Tempuh Total $\int_a^b |v(t)|\,dt$** (`5` subbab)
15. **Bab 15 — Fungsi yang Didefinisikan oleh Integral ($\ln x$, $\operatorname{erf}(x)$, Fresnel, $\operatorname{Li}(x)$)** (`6` subbab)
16. **Bab 16 — Metode Substitusi pada Integral Tentu dan Transformasi Batas Integrasi** (`6` subbab)
17. **Bab 17 — Eksploitasi Simetri Fungsi Genap-Ganjil dan Invariansi Pergeseran Selang Fungsi Periodik** (`5` subbab)
18. **Bab 18 — Integrasi Tentu Fungsi Nilai Mutlak, Tangga (*Floor*), dan Sepotong-Sepotong** (`6` subbab)
19. **Bab 19 — Audit Hipotesis TDK: Ketidakkontinuan Loncatan vs Jebakan Singularitas Interior** (`7` subbab)
20. **Bab 20 — Pengantar Kuadratur Numerik: Aturan Titik Tengah, Trapesium, dan Simpson** (`6` subbab)
21. **Bab 21 — Sintesis Arsitektur Integral Tentu dan Peta Menuju Teknik Integrasi, Tak Wajar, & Aplikasi** (`5` subbab)
