# Catatan Riset Materi — Buku 19: *Integral Lipat Dua dan Tiga*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 19.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 19.md` (`SHA256: 6ba01b16b8753d20b56110a33294c7bb4605d7e240a736ff197b0facf7f81cbe`, `166` baris, `23` bab kerangka luar, `0` subbab).
- **Misi Buku 19:** Membangun fondasi dan keahlian penuh integrasi Riemann dua dan tiga dimensi dalam koordinat Kartesius: jumlah Riemann kotak & balok, volume bertanda, Teorema Fubini beserta batas hipotesisnya, daerah sederhana vertikal/horizontal (Tipe I & II), **seni membalik urutan integrasi untuk menjinakkan integran tak-elementer**, **enam permutasi urutan $dz\,dy\,dx$ pada benda pejal umum**, eksploitasi simetri paritas & domain, aplikasi mekanika benda tak-homogen (**massa, pusat massa, momen inersia $I_x, I_y, I_z$**), **fungsi rapat peluang gabungan 2D**, serta **kuadratur kisi hasil-kali tensor 2D/3D mandiri** (sinkron dengan `Buku 33` Bab 6 yang hanya 1D!).

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP3-INT-03` (`clp3_integrals.tex`, `L1–L5405`) & `SRC-ACV-MV-04` (`S_mult_ints_double_ints_general.ptx`):**
   - Menekankan bahwa batas integral terdalam **boleh bergantung pada peubah luar**, sedangkan batas integral terluar **wajib berupa konstanta murni** (jika hasil akhir integral tentu masih memuat $x, y$, atau $z$, terjadi kesalahan fatal penulisan batas!).
   - Merumuskan dua kaidah simetri kembar: **integran harus ganjil terhadap peubah yang batasnya simetris terhadap cermin yang bersesuaian** (mis. $f(-x,y) = -f(x,y)$ pada daerah cermin terhadap sumbu-$y$ langsung memberi $0$ tanpa satu baris antiturunan pun!).
2. **`SRC-MIT1802-MV-07` (`Supp Note I: Limits in Iterated Integrals`) & `SRC-APEX5-MV-05` (`13_Triple_Integration.tex`, `13_Center_of_Mass.tex`):**
   - Mengajarkan teknik dua-langkah **tembak sinar + bayangan proyeksi** untuk integral lipat tiga: (1) tembak sinar sejajar peubah terdalam menembus lantai masuk $z_{\text{masuk}}(x,y)$ hingga atap keluar $z_{\text{keluar}}(x,y)$, lalu (2) proyeksikan bayangan 2D benda ke bidang dua peubah tersisa untuk memasang integral ganda luar!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Pembalikan Urutan Fubini pada Integran Tak-Elementer Klasik:**
   - $\int_0^1 \int_y^1 e^{x^2}\,dx\,dy$ mustahil diintegralkan secara elementer pada langkah pertama, tetapi sketsa segitiga $0 \le y \le x \le 1$ mengubahnya menjadi $\int_0^1 \int_0^x e^{x^2}\,dy\,dx = \int_0^1 x e^{x^2}\,dx = \frac{e - 1}{2}$.
2. **Lawan Contoh Fichtenholz $\int_0^1\int_0^1 \frac{x^2-y^2}{(x^2+y^2)^2}\,dy\,dx = +\frac{\pi}{4} \neq -\frac{\pi}{4}$:**
   - Membuktikan mengapa hipotesis kekontinuan/keterintegralan mutlak dalam Teorema Fubini bukan hiasan kosong: singularitas tak-terintegralkan di $(0,0)$ membuat dua urutan berulang menghasilkan dua bilangan berlawanan tanda!
3. **Massa, Pusat Massa, & Momen Inersia Simpleks 3D Tak-Homogen (`Python Fraction Exact`):**
   - Baji tetrahedral $x,y,z \ge 0,\; x+y+z \le 1$ berkerapatan $\rho(x,y,z) = x + 2y + 3z$ memiliki massa eksak $M = \frac{1}{4}$, pusat massa $(\bar x, \bar y, \bar z) = \left(\frac{7}{30}, \frac{4}{15}, \frac{3}{10}\right)$, dan momen inersia terhadap sumbu-$z$ tepat $I_z = \iiint_E (x^2+y^2)\rho\,dV = \frac{1}{20}$.
4. **Rapat Peluang Gabungan pada Domain Segitiga Tak-Bebas (`Python Fraction Exact`):**
   - Pada $f(x,y) = c xy$ di $0 \le y \le x \le 1$, normalisasi memberi $c = 8$, peluang $P(X+Y \le 1) = \frac{1}{6}$, ekspektasi $E[X] = \frac{4}{5},\; E[Y] = \frac{8}{15}$, dan kovarians $\operatorname{Cov}(X,Y) = \frac{4}{225} \neq 0$ (membuktikan ketakbebasan stokastik hanya dari bentuk domain segitiga meskipun rumus $8xy$ tampak terfaktor!).

---

## 4. Rencana Arsitektur 23 Bab (`134 Subbab`) — Buku 19

1. **Bab 1 — Jumlah Riemann Dua Dimensi di Atas Persegi Panjang dan Tafsir Volume Bertanda** (`6` subbab)
2. **Bab 2 — Sifat Linearitas, Aditivitas Domain, Monotonisitas, dan Batas Atas-Bawah Integral Lipat Dua** (`6` subbab)
3. **Bab 3 — Integral Berulang dan Teorema Fubini pada Persegi Panjang beserta Lawan Contoh Fichtenholz** (`6` subbab)
4. **Bab 4 — Integral Lipat Dua di Atas Daerah Umum Tipe I (Sederhana Vertikal) dan Tipe II (Sederhana Horizontal)** (`7` subbab)
5. **Bab 5 — Seni Menggambar Daerah Integrasi dan Membalik Urutan $dy\,dx \leftrightarrow dx\,dy$** (`6` subbab)
6. **Bab 6 — Dekomposisi Daerah Non-Konveks/Berlubang dan Eksploitasi Simetri Genap-Ganjil Dua Dimensi** (`6` subbab)
7. **Bab 7 — Luas Daerah Bidang, Volume di Antara Dua Permukaan $z_{\text{bawah}} \le z \le z_{\text{atas}}$, dan Nilai Rata-Rata 2D** (`5` subbab)
8. **Bab 8 — Massa dan Pusat Massa $(\bar x, \bar y)$ Lamina Tak-Homogen Berkerapatan Umum $\rho(x,y)$** (`6` subbab)
9. **Bab 9 — Momen Kedua (Momen Inersia $I_x, I_y, I_0$) dan Jari-Jari Girasi Pelat Datar** (`6` subbab)
10. **Bab 10 — Jumlah Riemann Tiga Dimensi pada Balok dan Teorema Fubini Lipat Tiga** (`5` subbab)
11. **Bab 11 — Integral Lipat Tiga pada Daerah Umum: Metode Tembak Sinar Dalam dan Proyeksi Bayangan Luar** (`6` subbab)
12. **Bab 12 — Enam Permutasi Urutan Integrasi ($dz\,dy\,dx$, dst.) dan Strategi Memilih Proyeksi Termudah** (`6` subbab)
13. **Bab 13 — Volume Benda Pejal Terpotong Silinder-Bidang-Paraboloida dan Nilai Rata-Rata Ruang 3D** (`7` subbab)
14. **Bab 14 — Massa, Pusat Massa $(\bar x,\bar y,\bar z)$, dan Eksploitasi Bidang Simetri pada Benda Pejal 3D** (`6` subbab)
15. **Bab 15 — Momen Inersia Rotasi Benda Pejal Tiga Dimensi ($I_x, I_y, I_z$) dan Teorema Sumbu Sejajar** (`5` subbab)
16. **Bab 16 — Integral Lipat Dua Tak Wajar Pengantar pada Kuadran dan Bidang Tak-Terbatas Berintegran Positif** (`6` subbab)
17. **Bab 17 — Fungsi Rapat Peluang Gabungan 2D: Normalisasi, Peluang Kejadian Geometri, dan Distribusi Marginal** (`6` subbab)
18. **Bab 18 — Nilai Harapan $E[g(X,Y)]$, Kovarians, dan Jebakan Ketakbebasan Akibat Domain Non-Persegi Panjang** (`5` subbab)
19. **Bab 19 — Kuadratur Numerik Hasil-Kali Tensor (Titik-Tengah & Trapesium Kisi 2D/3D) dan Taksiran Galatnya** (`6` subbab)
20. **Bab 20 — Katalog Kesalahan Umum: Batas Luar Berpeubah, Salah Irisan Masuk-Keluar, dan Simetri Palsu** (`6` subbab)
21. **Bab 21 — Kapan Koordinat Kartesius Menjadi Buntu: Motivasi Geometri Menuju `Buku 20`** (`5` subbab)
22. **Bab 22 — Latihan Terpadu Lintas Topik: Pembalikan Urutan, Enam Permutasi Baji 3D, Inersia, dan Peluang** (`6` subbab)
23. **Bab 23 — Studi Kasus Komprehensif: Audit Massa, Titik Berat, dan Inersia Komponen Struktur Komposit 3D** (`5` subbab)
