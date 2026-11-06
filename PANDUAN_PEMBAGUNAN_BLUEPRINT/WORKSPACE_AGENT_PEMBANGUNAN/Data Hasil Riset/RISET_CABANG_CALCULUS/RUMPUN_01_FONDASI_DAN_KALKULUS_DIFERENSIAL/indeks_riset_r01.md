# Indeks Riset Cabang Calculus — Rumpun 01 (`01. Fondasi dan Kalkulus Diferensial`)

## 1. Identitas & Ruang Lingkup Riset
- **Cabang Ilmu:** `01. MATEMATIKA / Calculus`
- **Rumpun Aktif:** `01. Fondasi dan Kalkulus Diferensial` (`Buku 01` s.d. `Buku 08`, total 8 buku)
- **Cabang Git Aktif:** `arena/6cbb81ed-stepping-stone` (PR `#20` `OPEN`)
- **Status Tahap Aktif:** **Riset Materi Naskah Komersial Rumpun 01 Selesai — Berhenti untuk Menunggu Instruksi Operator** (`0` perubahan pada `BLUEPRINT_PRODUKSI_EBOOK/`).
- **Aturan Wajib Operator yang Mengikat Tahap Selanjutnya:**
  1. **DILARANG KERAS membangun/menulis berkas Blueprint `.md` menggunakan skrip Python (`Dilarang membangun (menulis) Blueprint dengan phyton`).** Penulisan dan pemolesan Blueprint wajib dilakukan langsung oleh Agent, sedangkan Python **hanya boleh dipakai untuk pemeriksaan/validasi (`Gunakan phyton hanya untuk pemeriksaan/Validasi`)**.
  2. **Audit Selektif Tanpa Menghapus Buta:** Pertahankan dan tajamkan fondasi struktural/pedagogis pada draf lama yang memang tepat cakupan, sembari mengganti bab/subbab yang melanggar batas buku atau melewatkan topik wajib cakupan.

---

## 2. Metodologi Riset Primer & Kejujuran Akademik
Seluruh temuan pada folder `RUMPUN_01_FONDASI_DAN_KALKULUS_DIFERENSIAL/` bersumber dari pembacaan langsung (*line-level & chunk-level inspection*) atas lima repositori sumber terbuka bereputasi pada *commit SHA* tetap via `gh api` (di memori RAM tanpa menulis berkas di luar repositori) serta tiga bundel catatan kuliah resmi MIT OpenCourseWare `18.01`:

1. **`active-calculus/prep`** (`@ c8a3976c8f91cb6ac9549dfb6536de819f113a43`, *Active Prelude to Calculus*, Matt Boelkins, CC BY-SA 4.0) — fondasi pra-kalkulus berbasis perubahan besaran beriringan (*changing in tandem*), transformasi terurut, lubang vs tiang ganda fungsi rasional, fungsi melingkar/sinusoidal, basis alami $e$, pendinginan Newton, pertumbuhan logistik, dan fungsi siklometrik (`Buku 01`–`Buku 02`).
2. **`active-calculus/active-calculus-single-mbx`** (`@ ed0b64b295f6a8ac8db79823e1e7948345750fff`, *Active Calculus Single Variable*, Matt Boelkins, CC BY-SA 4.0) — satuan turunan & beda pusat, rantai keterkaitan limit–kekontinuan–keterdiferensialan, linearisasi & aproksimasi kuadratik lokal, turunan invers & implisit, laju berkaitan, Aturan L'Hôpital, analisis keluarga fungsi berparameter, dan optimasi terapan (`Buku 03`–`Buku 08`).
3. **`arechnitzer/CLP1`** (`@ 9f0295936d395bec68dab7915057135a2c7f0414`, *CLP-1 Differential Calculus*, Feldman–Rechnitzer–Yeager, Univ. of British Columbia, CC BY-NC-SA 4.0) — bukti elementer Aturan Rantai bebas pembagian nol, diferensiasi logaritmik bernilai mutlak $\ln|f(x)|$, contoh turunan tak kontinu $x^2\sin(1/x)$, optimasi sudut pandang Regiomontanus & Hukum Pembiasan Fermat–Snellius, tiga peringatan kegagalan Aturan L'Hôpital, batas galat polinomial Taylor orde rendah via MVT, dan analisis konvergensi kuadratik Metode Newton (`Buku 01`–`Buku 08`).
4. **`APEXCalculus/APEXCalculusV5`** (`@ ef1af9cead027b50b84c1319e2644769bf867faa`, *APEX Calculus V5*, Hartman dkk., CC BY-NC-SA 4.0) — definisi kekontinuan selang tertutup $[a,b]$, kurva irisan kerucut fokus–direktriks & sifat reflektif optik, diferensiasi implisit & invers trigonometri, fungsi hiperbolik, Teorema Rolle & MVT, laju berkaitan, diferensial $dy = f'(x)\,dx$, dan bentuk tak tentu eksponensial (`Buku 01`–`Buku 08`).
5. **`leanprover-community/mathlib4`** (`@ 0db93bb44438a03c84317df5f033136cdd14c91f`, *Mathlib4 Formal Library*, Apache-2.0) — verifikasi hipotesis formal minimal tanpa syarat berlebih untuk *Intermediate Value Theorem* (`IntermediateValue.lean`), *Rolle's Theorem* (`Rolle.lean`), *Mean Value Theorem* & teorema pemagaran turunan (`MeanValue.lean`), serta *L'Hôpital's Rule* (`LHopital.lean`) (`Buku 02`, `Buku 03`, `Buku 06`, `Buku 07`, `Buku 08`).
6. **MIT OpenCourseWare `18.01 Single Variable Calculus` (Fall 2006, Prof. David Jerison, CC BY-NC-SA 4.0)** — `unit1_sept08.pdf` (chunk `0`–`4`), `unit2_sept08.pdf` (chunk `0`–`4`), dan `lec34.pdf` (chunk `0`): luas segitiga garis singgung invarian pada $y=1/x$, ekstraksi turunan orde tinggi via aljabar aproksimasi polinomial, kalibrasi relativistik jam atom satelit GPS, jebakan titik kritis minimum pada kawat dua persegi, rasio tak berdimensi kaleng silinder terbuka vs tertutup, masalah keseimbangan elips *Ring on a String*, iterasi rasional Metode Newton & siklus gagal, serta prinsip *"Look Before You L'Hôp!"*.

Setiap penurunan numerik, koreksi pembulatan sumber, dan konstruksi contoh pembanding lokal ditandai jujur sebagai `DERIVASI_LOKAL_TERVERIFIKASI_PYTHON` dan diverifikasi 100% menggunakan pustaka standar Python (`fractions.Fraction`, `math`, `cmath` *complex-step differentiation*) pada `validasi_riset_calculus_r01.py`.

---

## 3. Peta Batas Cakupan Tegas & Rencana Arsitektur 8 Buku Rumpun 01

Seluruh rencana jumlah bab berada di dalam koridor `18–24` bab per buku dan seluruh rencana subbab per bab bervariasi alami di dalam koridor `5–7` subbab per bab (tanpa seragam mekanis `5,5,5,...`):

- **Buku 01 — Pra-Kalkulus untuk Kalkulus: Aljabar, Geometri Analitik, dan Trigonometri**
  - **Fokus & Batas Tegas:** Manipulasi aljabar tingkat kalkulus (rasionalisasi akar sekawan, kuosien selisih aljabar, pertidaksamaan tanda & nilai mutlak), geometri analitik bidang & irisan kerucut berbasis lokus fokus-direktriks, ukuran radian & fungsi trigonometri lingkaran satuan, identitas analitik trigonometri, serta pengantar aljabar-geometri kurva parametrik & koordinat polar **murni pra-kalkulus** (`0` turunan, `0` limit, `0` panjang busur/luas polar yang menjadi milik `Buku 13`).
  - **Rencana Struktur:** **21 Bab**, **121 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 02 — Fungsi, Grafik, dan Pemodelan pra-Kalkulus**
  - **Fokus & Batas Tegas:** Konsep pemetaan domain-kodomain-range, laju perubahan rata-rata pra-turunan & perubahan beriringan (*changing in tandem*), transformasi grafik tak-komutatif, komposisi & dekomposisi rantai, keterbalikan (*invertibility*), katalog fungsi polinomial-rasional (lubang vs tiang ganda & diagram tanda), **pemulihan penuh fungsi eksponensial, basis alami $e$, fungsi logaritma, hukum pendinginan Newton, model logistik**, fungsi sinusoidal berparameter, dan fungsi siklometrik ($\arcsin, \arccos, \arctan$) beserta identitas aljabar segitiga siku-sikunya (`0` aturan turunan, `0` evaluasi limit formal).
  - **Rencana Struktur:** **20 Bab**, **116 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 03 — Limit dan Kekontinuan Satu Variabel**
  - **Fokus & Batas Tegas:** Intuisi kecepatan sesaat & garis sekan, limit dua sisi & sepihak, hukum aljabar limit, teknik faktorisasi/sekawan/substitusi peubah, **Teorema Apit (*Squeeze Theorem*)** & limit trigonometri dasar $\frac{\sin\theta}{\theta}$, limit tak hingga & di tak hingga beserta asimtot tegak-datar-miring, taksonomi ketakkontinuan, kekontinuan pada selang tertutup $[a,b]$, serta **Teorema Nilai Antara (*IVT*)** dan algoritma bagi dua (*bisection*). **Batas tegas:** tanpa bukti $\varepsilon$-$\delta$ formal, tanpa barisan monoton & kekontinuan seragam (milik `Buku 29` & `Buku 39`), dan tanpa Aturan L'Hôpital (milik `Buku 08`).
  - **Rencana Struktur:** **19 Bab**, **110 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 04 — Konsep Turunan dan Aturan Diferensiasi Dasar**
  - **Fokus & Batas Tegas:** Definisi turunan sebagai limit kuosien selisih, garis singgung & garis normal kurva eksplisit, interpretasi fisis-satuan & beda pusat (*central difference*), hubungan keterdiferensialan vs kekontinuan beserta patologi sudut/taring/singgung tegak & osilasi $x^2\sin(1/x)$, aturan linearitas-pangkat-hasil kali-hasil bagi, turunan eksponensial alami $e^x$, turunan trigonometri & hiperbolik dasar, **Aturan Rantai berlapis**, turunan tingkat tinggi & rumus Leibniz $D^n(uv)$, ekstraksi turunan ke-$n$ di titik pusat via aljabar polinomial lokal, serta kinematika gerak lurus satu dimensi ($s, v, a, j$). **Batas tegas:** `0` laju berkaitan (`Buku 05`), `0` implisit/invers/logaritmik (`Buku 07`), `0` diferensial/MVT (`Buku 08`).
  - **Rencana Struktur:** **20 Bab**, **115 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 05 — Aplikasi Turunan dalam Optimasi dan Laju Berkaitan**
  - **Fokus & Batas Tegas:** **Pemulihan penuh Laju Berkaitan (*Related Rates*)** (geometri ruang mengembang, segitiga siku-siku & radar bergerak, kerucut sebangun, sudut pandang kamera berputar, sensitivitas pengukuran satelit) **dan Optimasi Satu Variabel** (Teorema Nilai Ekstrem pada $[a,b]$ termasuk jebakan kawat dua persegi, optimasi selang terbuka/tak terbatas dengan uji batas domain, rasio tak berdimensi kaleng terbuka vs tertutup, persegi panjang maksimum dalam kurva/segitiga, Prinsip Fermat & Hukum Pembiasan Snellius, masalah sudut pandang maksimum Regiomontanus, serta optimasi biaya-pendapatan-laba marginal & elastisitas harga satu variabel). **Batas tegas:** `0` Pengali Lagrange, `0` gradien multivariabel (`Buku 18`).
  - **Rencana Struktur:** **21 Bab**, **120 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 06 — Analisis Grafik dan Perilaku Fungsi dengan Turunan**
  - **Fokus & Batas Tegas:** Klasifikasi ekstremum lokal vs global, Teorema Fermat & taksonomi lengkap titik kritis (stasioner vs singular/puncak tajam), Uji Turunan Pertama & garis tanda $f'$ yang menghormati domain berlubang/asimtot, kecekungan (*concavity*), titik belok sejati vs stasioner belok semu ($x^4$ vs $x^3$), Uji Turunan Kedua, membaca grafik $f$ dari grafik $f'$ & $f''$, protokol lengkap sketsa kurva analitik (rasional berekor miring, rasio eksponensial-logaritmik, faktor radikal/taring), serta **analisis kurva berparameter multi-konstanta** (keluarga lonjakan $ax e^{-bx}$, distribusi Weibull/logistik). **Batas tegas:** `0` kurva implisit aljabar (`Buku 07`), `0` kalkulus parametrik/polar (`Buku 13`).
  - **Rencana Struktur:** **19 Bab**, **111 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 07 — Turunan Implisit, Logaritmik, dan Invers**
  - **Fokus & Batas Tegas:** Relasi implisit vs cabang fungsi eksplisit lokal, diferensiasi implisit orde pertama & kedua, garis singgung tegak/mendatar & titik potong diri (*Folium Descartes*, *Lemniskat Bernoulli*, kurva superelips/Lamé), perpotongan ortogonal keluarga kurva satu variabel, **pemulihan penuh Diferensiasi Logaritmik $\frac{d}{dx}\ln|f(x)|$** untuk hasil kali/bagi raksasa dan **menara peubah $u(x)^{v(x)}$** ($x^x$, $(\sin x)^{\cos x}$), **Teorema Turunan Fungsi Invers** $(f^{-1})'(b) = 1/f'(a)$, penurunan lengkap $\ln x$, keenam fungsi siklometrik ($\arcsin, \arccos, \arctan, \operatorname{arcsec}, \operatorname{arccsc}, \operatorname{arccot}$) dan keenam fungsi hiperbolik invers ($\operatorname{arsinh}, \operatorname{arcosh}, \operatorname{artanh}$), ditutup oleh sintesis keseimbangan implisit *Ring on a String*. **Batas tegas:** `0` turunan parsial $\partial F/\partial x$ & Jacobian (`Buku 16`).
  - **Rencana Struktur:** **19 Bab**, **112 Subbab** (distribusi bervariasi `5–7` subbab/bab).
- **Buku 08 — Aproksimasi Linear, Diferensial, dan Teorema Nilai Rata-Rata**
  - **Fokus & Batas Tegas:** Linearisasi garis singgung $L(x)$, diferensial $dy = f'(x)\,dx$ vs perubahan sejati $\Delta y$, perambatan galat mutlak-relatif-persentase dalam metrologi fisis, aproksimasi kuadratik lokal $P_2(x)$, **Teorema Rolle, Teorema Nilai Rata-Rata Lagrange, dan Teorema Nilai Rata-Rata Cauchy** beserta konsekuensi ketunggalan antiturunan, monotonisitas, dan pembuktian pertidaksamaan klasik, batas galat sisa Lagrange orde rendah $|R_1(x)|, |R_2(x)|$, **Metode Newton–Raphson** (konvergensi kuadratik rasional eksak + patologi akar rangkap/siklus/divergensi), serta **pemulihan penuh ketujuh Bentuk Tak Tentu (`0/0`, `∞/∞`, `0·∞`, `∞-∞`, `0^0`, `1^∞`, `∞^0`), Aturan L'Hôpital beserta 3 jebakan fatalnya, dan hierarki laju pertumbuhan fungsi asimtotik** ($\ln x \ll x^p \ll e^{ax}$). **Batas tegas:** `0` kekonvergenan deret Taylor tak hingga, jari-jari kekonvergenan, dan deret kuasa (`Buku 32`).
  - **Rencana Struktur:** **20 Bab**, **118 Subbab** (distribusi bervariasi `5–7` subbab/bab).

---

## 4. Daftar Berkas Artefak Riset dalam Folder Ini
1. `indeks_riset_r01.md` — Dokumen indeks & arsitektur lintas buku Rumpun 01 ini.
2. `sumber_riset_r01.json` — Registri sumber primer terverifikasi (commit SHA, `sha256` per berkas, rentang baris/chunk dibaca, lisensi, dan koreksi audit numerik).
3. `audit_kerangka_awal_r01.md` — Audit forensik ke-8 draf `Blueprint Buku 01.md`..`08.md` beserta keputusan pertahankan/perbaiki/pindahkan.
4. `catatan_riset_buku_01.md` & `bekal_riset_buku_01.json` — Riset mendalam & bekal terstruktur Buku 01.
5. `catatan_riset_buku_02.md` & `bekal_riset_buku_02.json` — Riset mendalam & bekal terstruktur Buku 02.
6. `catatan_riset_buku_03.md` & `bekal_riset_buku_03.json` — Riset mendalam & bekal terstruktur Buku 03.
7. `catatan_riset_buku_04.md` & `bekal_riset_buku_04.json` — Riset mendalam & bekal terstruktur Buku 04.
8. `catatan_riset_buku_05.md` & `bekal_riset_buku_05.json` — Riset mendalam & bekal terstruktur Buku 05.
9. `catatan_riset_buku_06.md` & `bekal_riset_buku_06.json` — Riset mendalam & bekal terstruktur Buku 06.
10. `catatan_riset_buku_07.md` & `bekal_riset_buku_07.json` — Riset mendalam & bekal terstruktur Buku 07.
11. `catatan_riset_buku_08.md` & `bekal_riset_buku_08.json` — Riset mendalam & bekal terstruktur Buku 08.
12. `hasil_validasi_riset_r01.json` — Laporan otomatis hasil pemeriksaan `WORKSPACE_EXECUTOR/validasi_riset_calculus_r01.py`.
