# Catatan Riset Materi — Buku 14: *Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 14.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 14.md` (`SHA256: bd173af223beaec09a900ffa51d155cdb99592797b4ea7a7c1598d5cd3d5a4f0`, `145` baris, `20` bab kerangka luar, `0` subbab).
- **Misi Buku 14:** Menutup seluruh **Rumpun 02 (`02. Kalkulus Integral`)** dengan menerjemahkan mesin akumulasi integral tentu ke dalam **pemodelan fisis, mekanika fluida, rekayasa struktur, ekonomi kuantitatif, dan peluang kontinu satu peubah**, berlandaskan satu benang merah metodologis tunggal: **analisis satuan hasil kali $[f(x)]\cdot[x]$ + keseragaman nilai besaran fisis pada elemen tipis berdimensi rendah**.
- **Apa yang Dipertahankan dari Draf Lama (`20` bab):**
  - Jumlah bab `20` serta struktur empat pilar utamanya sudah sangat solid: (1) Kerja gaya berubah (pegas Hooke, pemompaan tangki, penarikan kabel gantung, gravitasi); (2) Tekanan & gaya hidrostatik pelat tercelup; (3) Kerapatan, massa batang/lamina tipis, momen pertama, pusat massa, & sentroid; (4) Nilai rata-rata, rata-rata berbobot, aplikasi ekonomi/rekayasa, serta penguncian batas menuju integral lipat `Buku 19–20`.
- **Penajaman Substansial Berbasis Sumber Primer (`20 bab` dipertahankan $\to$ **`20 bab, 117 subbab`**):**
  1. **Menyatukan Kerja dan Pusat Massa via Teorema Kerja–Pusat Massa (`CLP-2` `L950–L1009`):** Membuktikan $W = Mg(\bar Z - \bar z)$ sehingga setiap soal pemompaan tangki di Bab 5 memiliki **uji kebenaran dua arah instan** di Bab 15!
  2. **Menambahkan Hukum Aliran Pipa Laminar Poiseuille $Q = \int_0^R 2\pi r v(r)\,dr = \frac{\pi}{2}c R^4$ (`MIT 18.01 Lec 22`):** Aplikasi cincin konsentris paling ikonik dalam biofisika kardiovaskular dan teknik fluida.
  3. **Mempertajam Kontras Peubah Integrasi & Bobot pada Nilai Rata-Rata (`MIT 18.01 Lec 23`) + RMS Kelistrikan AC:** Menampilkan secara berdampingan mengapa rata-rata besaran yang sama berubah bergantung peubah pengukur ($\frac{\pi}{4}$ vs $\frac{2}{\pi}$; $80^\circ\text{C}$ vs $85^\circ\text{C}$) serta menurunkan nilai efektif tegangan bolak-balik $V_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T V_p^2\sin^2(\omega t)\,dt} = \frac{V_p}{\sqrt{2}}$ (mengapa stopkontak rumah tangga $220\text{ V}$ sebenarnya mencapai puncak $\pm 311\text{ V}$!).
  4. **Menambahkan Akumulasi Nilai Ekonomi Waktu Kontinu (Surplus Konsumen/Produsen & Nilai Sekarang Aliran Kas $\int_0^T C(t)e^{-rt}\,dt$) dan Pengantar Rapat Peluang Kontinu 1D** sebagai puncak integrasi lintas disiplin Rumpun 02.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP2-APP-02` (`clp_int_app_notes.tex`, `L26–L220` & `L882–L1060`):**
   - Menurunkan Teorema Kerja–Energi Kinetik langsung dengan aturan rantai: $F = m\frac{dv}{dt} = m v\frac{dv}{dx} \implies \int_a^b F(x)\,dx = \frac{1}{2}mv_b^2 - \frac{1}{2}mv_a^2$.
   - Membuktikan **Teorema Kerja dan Pusat Massa (`L950–L1009`)**: untuk sebarang sistem diskrit maupun kontinu bermassa total $M$ yang diangkat melawan gravitasi dari konfigurasi berpusat massa $\bar z$ ke $\bar Z$, kerja totalnya $W = Mg(\bar Z - \bar z)$ **persis sama dengan mengangkat satu partikel titik bermassa $M$ pada pusat massanya**.
2. **`SRC-AC-INT-03` (`sec-6-3-mass.xml` & `sec-6-4-physics.xml`) & `SRC-APEX5-INT-04` (`07_Fluid_Force.tex`):**
   - Menekankan disiplin **pilihan sumbu koordinat eksplisit** pada soal pemompaan dan hidrostatika: menetapkan titik nol $y=0$ (di puncak tangki, di dasar tangki, atau di permukaan bebas fluida) mengubah rumus jarak angkat/kedalaman $d(y)$ dan lebar pelat $w(y)$, tetapi **wajib menghasilkan integral bernilai fisis identik**!
3. **`SRC-MIT1801-INT-06` (`unit3_who_sept24.pdf`, Chunks `3–4`):**
   - **Pemanasan Kawah Bergradien Suhu Linear ($H = \int_0^1 (100-30y)\pi y\,dy = 40\pi\text{ deg}\cdot\text{m}^3$):** Irisan wajib berupa cakram horizontal (bukan kulit silinder vertikal!) karena suhu konstan pada setiap ketinggian $y$, bukan pada setiap jari-jari $x$!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Verifikasi Ganda Pemompaan Tangki Kerucut Terbalik via Lapisan vs Teorema Pusat Massa:**
   - Tangki kerucut terbalik penuh air berjari-jari atas $R = 2\text{ m}$ dan tinggi $H = 5\text{ m}$ dipompa keluar melalui pipa setinggi $1\text{ m}$ di atas bibir tangki ($y_{\text{keluar}} = 6\text{ m}$):
     - Integrasi lapisan cakram ($r(y) = \frac{2}{5}y$, jarak angkat $6 - y$): $W = \rho g \pi \int_0^5 \frac{4}{25}y^2(6-y)\,dy = 15\pi\rho g\text{ Joule}$.
     - Teorema Kerja–Pusat Massa (`CLP-2`): volume kerucut $V = \frac{20}{3}\pi$, tinggi sentroid kerucut $\bar y = \frac{3}{4}H = \frac{15}{4}\text{ m}$, jarak angkat sentroid $6 - \frac{15}{4} = \frac{9}{4}\text{ m} \implies W = \rho g \left(\frac{20}{3}\pi\right)\left(\frac{9}{4}\right) = 15\pi\rho g\text{ Joule}$ — **cocok eksak 100%**!
2. **Gaya Hidrostatik pada Pintu Bendungan Trapesium Terendam:**
   - Pintu air vertikal berbentuk trapesium sama kaki (lebar atas $8\text{ m}$ tepat di permukaan air $y=0$, lebar bawah $4\text{ m}$ pada kedalaman $y=3\text{ m}$) memiliki lebar linear $w(y) = 8 - \frac{4}{3}y$, sehingga $F = \rho g \int_0^3 y\left(8 - \frac{4}{3}y\right)dy = 24\rho g\text{ Newton}$.
3. **Sentroid Lamina Setengah Lingkaran + Verifikasi Teorema Pappus (`y_bar = 4R/(3*pi)`):**
   - Untuk lamina homogen setengah lingkaran $0 \le y \le \sqrt{R^2-x^2}$ berluas $A = \frac{1}{2}\pi R^2$, momen terhadap sumbu-$x$ adalah $M_x = \frac{1}{2}\int_{-R}^R (R^2-x^2)\,dx = \frac{2}{3}R^3 \implies \bar y = \frac{4R}{3\pi}$, yang bila diputar mengelilingi sumbu-$x$ langsung memberi $V = A \cdot (2\pi \bar y) = \frac{4}{3}\pi R^3$!
4. **Suhu Rata-Rata Berbobot Volume Kawah (`80 C` vs `85 C`) & Nilai Efektif Tegangan AC (`220 V` dari Puncak `220*sqrt(2) V`):**
   - Membuktikan $\bar T_{\text{vol}} = \frac{\int_0^1 (100-30y)\pi y\,dy}{\int_0^1 \pi y\,dy} = 80^\circ\text{C} < 85^\circ\text{C} = \bar T_y$ serta $V_{\text{rms}} = \sqrt{\frac{1}{2\pi}\int_0^{2\pi} (220\sqrt{2}\sin t)^2\,dt} = 220\text{ V}$.

---

## 4. Rencana Arsitektur 20 Bab (`117 Subbab`) — Buku 14

1. **Bab 1 — Anatomi Pemodelan Integral Fisika-Rekayasa dan Disiplin Analisis Satuan $[f(x)]\cdot[x]$** (`6` subbab)
2. **Bab 2 — Kerja oleh Gaya Berubah Sepanjang Garis Lurus dan Teorema Kerja-Energi Kinetik** (`5` subbab)
3. **Bab 3 — Kerja Gaya Elastis: Hukum Hooke, Kalibrasi Konstanta Pegas, dan Pegas Non-Linear** (`6` subbab)
4. **Bab 4 — Kerja Medan Gaya Kuadrat Terbalik Newton, Energi Potensial, dan Kecepatan Lepas** (`7` subbab)
5. **Bab 5 — Kerja Pemompaan Fluida dari Tangki Berpenampang Berubah dan Invariansi Pilihan Sumbu** (`6` subbab)
6. **Bab 6 — Kerja Pengangkatan Kabel, Rantai Gantung, dan Sistem Bermassa Berubah (*Leaky Bucket*)** (`5` subbab)
7. **Bab 7 — Tekanan Fluida Statis dan Gaya Hidrostatik pada Pelat Vertikal Berbentuk Sembarang** (`7` subbab)
8. **Bab 8 — Gaya Hidrostatik pada Permukaan Tercelup Dalam, Pelat Miring, dan Pusat Tekanan** (`6` subbab)
9. **Bab 9 — Akumulasi Cincin Silindris: Hukum Aliran Pipa Laminar Poiseuille ($Q = \frac{\pi}{2}c R^4$) dan Gradien Termal** (`5` subbab)
10. **Bab 10 — Kerapatan Linear Tak-Homogen dan Massa Total Batang Tipis satu Dimensi** (`6` subbab)
11. **Bab 11 — Kerapatan Radial $\sigma(r)$ dan Massa Cakram, Lempeng Lingkaran, serta Kolom Atmosfer** (`6` subbab)
12. **Bab 12 — Momen Pertama, Kesetimbangan Torsi Jungkat-Jungkit, dan Pusat Massa Batang Kontinu** (`5` subbab)
13. **Bab 13 — Momen dan Sentroid $(\bar x, \bar y)$ Lamina Datar Homogen via Pias Vertikal dan Horizontal** (`6` subbab)
14. **Bab 14 — Sentroid Daerah di Antara Dua Kurva, Eksploitasi Simetri, dan Komposisi Benda Gabungan** (`7` subbab)
15. **Bab 15 — Teorema Kerja-Pusat Massa ($W = Mg(\bar Z - \bar z)$) dan Verifikasi Silang Teorema Pappus** (`5` subbab)
16. **Bab 16 — Nilai Rata-Rata Fungsi Kontinu dalam Pemodelan Fisika dan Kepekaan terhadap Peubah Integrasi** (`6` subbab)
17. **Bab 17 — Nilai Rata-Rata Berbobot $w(x)$ dan Nilai Akar Kuadrat Rata-Rata (*RMS*) Sinyal Bolak-Balik** (`6` subbab)
18. **Bab 18 — Akumulasi Ekonomi Kontinu: Surplus Konsumen-Produsen, Aliran Kas, dan Nilai Sekarang** (`6` subbab)
19. **Bab 19 — Pengantar Fungsi Rapat Peluang Kontinu 1D: Normalisasi, Nilai Harapan $\mu$, dan Varians $\sigma^2$** (`6` subbab)
20. **Bab 20 — Batas Reduksi Satu Peubah dan Peta Transisi Menuju Integral Lipat Dua & Tiga (`Buku 19–25`)** (`5` subbab)
