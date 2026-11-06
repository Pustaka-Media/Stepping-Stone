# Indeks Riset Materi Cabang Calculus — Rumpun 02 (`02. Kalkulus Integral`, Buku 09 s.d. Buku 14)

## 1. Ringkasan Eksekutif Riset Rumpun 02

Paket riset ini menyajikan fondasi keilmuan primer, audit kerangka awal tanpa penghapusan membabi buta, contoh-contoh komersial & rekayasa dunia nyata yang telah dibuktikan secara simbolik/numerik 100%, serta arsitektur bab-per-bab siap tulis untuk keenam buku pada **Rumpun 02 (`02. Kalkulus Integral`)**:

1. **Buku 09 — *Integral Tak Tentu dan Antiturunan***: **`20 bab`**, **`116 subbab`** *(sebelumnya: 19 bab kerangka kosong, 0 subbab)*.
2. **Buku 10 — *Integral Tentu dan Teorema Dasar Kalkulus***: **`21 bab`**, **`123 subbab`** *(sebelumnya: 19 bab kerangka kosong, 0 subbab)*.
3. **Buku 11 — *Teknik Integrasi***: **`22 bab`**, **`129 subbab`** *(sebelumnya: 22 bab kerangka kosong, 0 subbab)*.
4. **Buku 12 — *Integral Tak Wajar***: **`19 bab`**, **`110 subbab`** *(sebelumnya: **16 bab** — melanggar batas bawah Pasal 8 `< 18` bab, 0 subbab)*.
5. **Buku 13 — *Aplikasi Integral pada Luas, Volume, dan Panjang Kurva***: **`23 bab`**, **`135 subbab`** *(sebelumnya: 18 bab kerangka kosong dengan kekosongan kalkulus parametrik & kutub, 0 subbab)*.
6. **Buku 14 — *Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata***: **`20 bab`**, **`117 subbab`** *(sebelumnya: 20 bab kerangka kosong, 0 subbab)*.

- **Total Cakupan Rumpun 02 Terencana:** **`6 buku`**, **`125 bab`** (distribusi bervariasi alami: `20, 21, 22, 19, 23, 20` — 100% di dalam koridor `18–24` bab Pasal 8), **`730 subbab`** (distribusi bervariasi alami `5–7` subbab/bab pada setiap buku — 0% keseragaman mekanis).
- **Status Berkas Produksi `BLUEPRINT_PRODUKSI_EBOOK/`:** **`0` modifikasi** (seluruh 40 berkas Blueprint Calculus & seluruh berkas Aljabar utuh 100% sesuai SHA-256 baseline).

---

## 2. Sintesis Enam Sumber Primer Terverifikasi (`sumber_riset_r02.json`)

1. **`SRC-CLP2-INT-01` (`arechnitzer/CLP2 @ d84ac1a86f71a7cac4946c53df9ed19e32a8c28e`, `clp_integral_notes.tex`, `11.244` baris):** Menyuplai fondasi ketat jumlah Riemann, bukti geometris dan analitik FTC-1/FTC-2, substitusi tak tentu vs tentu, taksonomi 5 kasus penuh $\int \tan^m x\sec^n x\,dx$, tiga derivasi berbeda $\int \sec x\,dx$ beserta rekonsiliasi aljabarnya, pembenaran aljabar pecahan parsial, batas galat Midpoint/Trapezoid/Simpson, serta jebakan singularitas interior $\int_{-1}^1 x^{-2}\,dx$.
2. **`SRC-CLP2-APP-02` (`arechnitzer/CLP2 @ d84ac1a86f71a7cac4946c53df9ed19e32a8c28e`, `clp_int_app_notes.tex`, `3.760` baris):** Menyuplai derivasi Teorema Kerja–Energi Kinetik, kerja pegas Hooke, pemompaan tangki, penarikan kabel gantung, kecepatan lepas gravitasi, serta **Teorema Kerja dan Pusat Massa** ($W = Mg(\bar Z - \bar z)$) yang menyatukan bab Kerja dan bab Pusat Massa di `Buku 14`.
3. **`SRC-AC-INT-03` (`active-calculus/active-calculus-single-mbx @ ed0b64b295f6a8ac8db79823e1e7948345750fff`, `sec-4-4` s.d. `sec-6-5`):** Menyuplai pedagogi visual konstruksi grafik antiturunan dari tanda/luas bertanda $f'$, pemisahan perpindahan bersih vs jarak tempuh total, Teorema Perubahan Total, serta disiplin **analisis satuan hasil kali $[f(x)]\cdot[x]$** sebagai fondasi tunggal pemodelan irisan tipis pada geometri, fisika, dan peluang.
4. **`SRC-APEX5-INT-04` (`APEXCalculus/APEXCalculusV5 @ ef1af9cead027b50b84c1319e2644769bf867faa`, Bab 5, 6, 7, 9):** Menyuplai secara lengkap kalkulus kurva parametrik ($\frac{dy}{dx}, \frac{d^2y}{dx^2}$, garis singgung ganda, panjang busur, luas permukaan putar) dan kalkulus fungsi kutub ($\frac{dy}{dx}$ kutub, garis singgung di kutub, **jebakan perpotongan kutub**, luas juring, luas antara dua kurva kutub, panjang busur kutub, dan luas permukaan putar kutub) untuk `Buku 13`, serta formulasi gaya hidrostatik pelat vertikal untuk `Buku 14`.
5. **`SRC-MATHLIB4-INT-05` (`leanprover-community/mathlib4 @ 0db93bb44438a03c84317df5f033136cdd14c91f`):** Menyuplai hipotesis formal presisi tinggi pada `FundThmCalculus.lean` (mengapa putusnya turunan di **satu titik interior saja** membatalkan FTC-2), syarat eksistensi suku pada `IntegrationByParts.lean`, TNR Integral berbobot pada `MeanValue.lean`, dan struktur periodik pada `Periodic.lean`.
6. **`SRC-MIT1801-INT-06` (`MIT OCW 18.01 Fall 2006`, Prof. David Jerison — `unit3_who_sept24.pdf`, `lec28.pdf`..`lec32.pdf`, `lec35.pdf`, dibaca penuh 100% chunk):** Menyuplai permata-permata pembeda kelas dunia yang menjadikan naskah jauh melampaui buku teks generik:
   - Bukti geometris piramida tangga 3D untuk $\sum_{k=1}^n k^2$ (`Buku 10`);
   - Penaksiran kriptografi RSA banyaknya bilangan prima 200-digit via $\operatorname{Li}(x)$ murni dengan sifat monotonisitas integral tanpa antiturunan elementer (`Buku 10`);
   - Konstruksi deduktif $\ln x := \int_1^x \frac{dt}{t}$ yang menurunkan $\ln(ab)=\ln a + \ln b$ hanya dari aditivitas selang + substitusi skala $t=au$ (`Buku 10`);
   - **Paradoks Ketidak-invarianan Skala Kawah $y = x^2$** ($a=1\text{ m} \implies 1571\text{ L}$ vs salah substitusi $a=100\text{ cm} \implies 15.7\text{ L}$) untuk bab Verifikasi Dimensi (`Buku 13`);
   - **Teorema Zona Bola / Kulit Jeruk Archimedes** $A = 2\pi R(b-a)$ di mana akar kuadrat saling mencoret sempurna (`Buku 13`);
   - **Hukum Aliran Pipa Laminar Poiseuille $Q = \frac{\pi}{2}c R^4$** pada arteri koroner (`Buku 14`);
   - **Kontras Dua Rata-Rata Berbeda Setengah Lingkaran** ($\frac{\pi}{4}$ terhadap $x$ vs $\frac{2}{\pi}$ terhadap busur $\theta$) dan **Suhu Rata-Rata Berbobot Volume Kawah** ($80^\circ\text{C}$ vs $85^\circ\text{C}$) (`Buku 14`);
   - **Peluruhan Radioaktif Polonium-210** & **Pemecahan Selang di $x=1$ pada $\int_0^\infty \frac{dx}{\sqrt{x^3+1}}$** (`Buku 12`).

---

## 3. Daftar 24 Pembuktian Matematika Lokal Terverifikasi (`validasi_riset_calculus_r02.py`)

Seluruh 24 klaim aljabar, turunan kompleks, identitas rasional `Fraction`, dan kuadratur berpresisi $10^{-13}$ dibuktikan otomatis dalam skrip pemeriksa `validasi_riset_calculus_r02.py`:

- **Buku 09 (4 bukti):** (9.1) Antiturunan bercabang domain tak-terhubung $1/x$ dengan dua konstanta merdeka $C_-=3, C_+=5-\ln 2$; (9.2) Pemecahan aljabar-invers-trigonometri $\int \frac{3x-5}{\sqrt{4-x^2}}\,dx$; (9.3) Dekomposisi antiturunan periodik $\int \cos^2 x\,dx = \frac{1}{2}x + \frac{1}{4}\sin(2x) + C$ murni via turunan; (9.4) Nilai awal pengereman non-konstan $a(t)=-6t, v(0)=27, s(0)=10 \implies s(3)=64\text{ m}$.
- **Buku 10 (4 bukti):** (10.1) Rumus tertutup rasional jumlah Riemann kanan $R_n = \frac{2}{3} + \frac{4}{n} + \frac{4}{3n^2} \to \frac{2}{3}$ pada $\int_1^3 (x^2-2x)\,dx$; (10.2) Leibniz dua batas bergerak $\frac{d}{dx}\int_{x^2}^{x^3} e^{-t^2}\,dt$; (10.3) TNR Integral $f(x)=x^2$ pada $[0,3]$ tercapai di $c=\sqrt{3}$; (10.4) Apitan analitik prima 200-digit $\frac{9}{201\ln 10}10^{200} < \int_{10^{200}}^{10^{201}}\frac{dt}{\ln t} < \frac{9}{200\ln 10}10^{200}$.
- **Buku 11 (4 bukti):** (11.1) IBP siklik $\int e^{2x}\sin(3x)\,dx$; (11.2) Reduksi kubik sekan $\int \sec^3 x\,dx$; (11.3) Melengkapkan kuadrat + substitusi sekan $\int \frac{dx}{\sqrt{x^2+4x}} = \ln|x+2+\sqrt{x^2+4x}|+C$; (11.4) Dekomposisi pecahan parsial campuran faktor linear berulang & kuadrat tak-tereduksi $\frac{1}{(x-1)^2(x^2+1)}$.
- **Buku 12 (4 bukti):** (12.1) Simetri eksponen-$p$ $\int_1^\infty x^{-3/2}\,dx = 2 = \int_0^1 x^{-1/2}\,dx$; (12.2) Pemecahan di $x=1$ pada $\int_0^\infty \frac{dx}{\sqrt{x^3+1}} = \frac{\Gamma(1/3)\Gamma(1/6)}{3\sqrt{\pi}} \approx 2.80436421065091 < 3$; (12.3) Jembatan IBP konvergensi bersyarat $\int_1^R \frac{\sin x}{x}\,dx$; (12.4) Kontras Nilai Utama Cauchy $= 0$ vs divergensi sejati $+\infty$ pada $\int_{-\infty}^\infty \frac{x}{1+x^2}\,dx$.
- **Buku 13 (4 bukti):** (13.1) Ekuivalensi eksak metode cincin horizontal vs kulit silinder vertikal bersumbu geser $x=-1$ menghasilkan $V = \frac{16\pi}{3}$; (13.2) Panjang busur kurva semikubik parametrik $x=t^2, y=t^3$ sebesar $\frac{13^{3/2}-8}{27}$; (13.3) Invariansi luas zona bola Archimedes $S = 2\pi R(b-a)$; (13.4) Luas daerah kutub di dalam $r=3\sin\theta$ dan di luar kardioida $r=1+\sin\theta$ bernilai eksak $\pi$, serta keliling penuh kardioida $r=a(1+\cos\theta)$ bernilai $8a$.
- **Buku 14 (4 bukti):** (14.1) Ekuivalensi eksak integrasi lapisan vs Teorema Kerja–Pusat Massa $W = Mg(\bar Z - \bar z) = 15\pi\rho g$ pada pemompaan tangki kerucut terbalik; (14.2) Gaya hidrostatik pintu air trapesium $F = 24\rho g$; (14.3) Sentroid lamina setengah lingkaran $\bar y = \frac{4R}{3\pi}$ yang via Teorema Pappus menurunkan kembali volume bola $\frac{4}{3}\pi R^3$; (14.4) Kontras suhu rata-rata berbobot volume kawah ($80^\circ\text{C}$) vs tak-berbobot ($85^\circ\text{C}$) serta nilai efektif AC $V_{\text{rms}} = V_p/\sqrt{2}$.

---

## 4. Daftar Berkas dalam Folder `RUMPUN_02_KALKULUS_INTEGRAL/`

1. `indeks_riset_r02.md` *(dokumen induk ini)*
2. `sumber_riset_r02.json` *(katalog 6 sumber primer ber-SHA & ber-baris)*
3. `audit_kerangka_awal_r02.md` *(audit 6 draf kerangka awal & penguncian batas lintas 40 buku)*
4. `catatan_riset_buku_09.md` s.d. `catatan_riset_buku_14.md` *(catatan riset mendalam per buku)*
5. `bekal_riset_buku_09.json` s.d. `bekal_riset_buku_14.json` *(spesifikasi bab & contoh terverifikasi per buku)*
6. `hasil_validasi_riset_r02.json` *(keluaran pemeriksaan otomatis `validasi_riset_calculus_r02.py`)*
