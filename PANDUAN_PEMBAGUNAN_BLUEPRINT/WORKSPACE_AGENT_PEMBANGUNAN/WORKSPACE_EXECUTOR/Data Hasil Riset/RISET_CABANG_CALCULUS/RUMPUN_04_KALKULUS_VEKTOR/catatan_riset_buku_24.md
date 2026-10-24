# Catatan Riset Materi — Buku 24: *Integral Garis pada Medan Vektor*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 24.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 24.md` (`SHA256: bcd371d903109f965ede4fac5831c88d6025a0fb16183b363e7be55c1d89c217`, `152` baris, `21` bab kerangka luar, `0` subbab).
- **Misi Buku 24:** Menguasai secara tuntas **integral garis medan vektor berorientasi** — baik dalam tafsir **kerja mekanis & sirkulasi tangensial** $\int_C \mathbf{F}\cdot d\mathbf{r} = \int_C \mathbf{F}\cdot\mathbf{T}\,ds = \int_C (P\,dx + Q\,dy + R\,dz)$ maupun pasangannya di bidang datar yaitu **fluks normal lintas-kurva** $\int_C \mathbf{F}\cdot\mathbf{n}\,ds = \int_C (P\,dy - Q\,dx)$ (`MIT 18.02 V3`), lengkap dengan kepekaan orientasi $\int_{-C} = -\int_C$, invariansi kelajuan parametrisasi, Teorema Kerja–Energi Kinetik 3D, serta penaksiran tanda langsung dari plot panah medan!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-ACV-VEC-03` (`S_Vector_IdeaLineIntegral.ptx`, `S_Vector_ParamLineIntegrals.ptx`) & `SRC-CLP4-VF-01` (`clp_vector_fields.tex`, `L1518–L1788`):**
   - Memperlihatkan secara mencolok **pembatalan otomatis faktor kelajuan $\|\mathbf{r}'(t)\|$**:
     $$\int_C \mathbf{F}\cdot\mathbf{T}\,ds = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\frac{\mathbf{r}'(t)}{\|\mathbf{r}'(t)\|}\,\|\mathbf{r}'(t)\|\,dt = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt,$$
     yang menjelaskan mengapa integral garis medan vektor **sering kali jauh lebih mudah dihitung daripada integral garis skalar `Buku 21`** (tanpa akar kuadrat $\sqrt{x'^2+y'^2+z'^2}$!), **NAMUN sebagai konsekuensi langsungnya berganti tanda saat arah lintasan dibalik**!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Tiga Lintasan Berbeda Antara Titik Ujung yang Sama pada $\mathbf{F} = \langle y, -x, z^2\rangle$ dari $(1,0,0)$ ke $(-1,0,\pi)$:** Heliks maju memberi $\frac{\pi^3}{3} - \pi \approx 7.193833$, heliks berlawanan memberi $\frac{\pi^3}{3} + \pi \approx 13.477018$, dan segmen lurus memberi $\frac{\pi^3}{3} \approx 10.335426$ (ketiganya terverifikasi kuadratur `N=10000`).
   - **Invariansi Reparametrisasi Positif vs Antisimetri Pembalikan Arah $\int_{-C} = -\int_C$:** Terverifikasi analitik & numerik.
   - **Dualitas Sirkulasi Tangensial vs Fluks Normal 2D pada Lingkaran $x^2+y^2 = R^2$:** Pada $\mathbf{F}_1 = \langle x, y\rangle$ diperoleh $(\text{Sirkulasi}, \text{Fluks}) = (0, 2\pi R^2)$, sedangkan pada $\mathbf{F}_2 = \langle -y, x\rangle$ diperoleh $(\text{Sirkulasi}, \text{Fluks}) = (2\pi R^2, 0)$.
   - **Teorema Kerja–Energi Kinetik Ruang 3D & Disipasi Ketat Gaya Hambat Viscous $-k\mathbf{v}$:** $W = \int_{t_0}^{t_1} m\mathbf{r}''(t)\cdot\mathbf{r}'(t)\,dt = \frac{1}{2}m\|\mathbf{v}(t_1)\|^2 - \frac{1}{2}m\|\mathbf{v}(t_0)\|^2$, sedangkan gesekan viscous selalu menyerap energi $W_{\text{gesek}} = -k\int_{t_0}^{t_1}\|\mathbf{v}(t)\|^2\,dt < 0$.

---

## 3. Rencana Arsitektur 21 Bab (`123 Subbab`) — Buku 24

1. **Bab 1 — Orientasi Kurva Ruang dan Perbedaan Mendasar Integral Garis Vektor vs Integral Garis Skalar (`Buku 21`)** (`6` subbab)
2. **Bab 2 — Penurunan Jumlah Riemann Kerja $\int_C \mathbf{F}\cdot\mathbf{T}\,ds$ dan Pembatalan Ajaib Faktor $\|\mathbf{r}'(t)\|$** (`6` subbab)
3. **Bab 3 — Tiga Notasi Setara Integral Garis Vektor: $\int_C \mathbf{F}\cdot\mathbf{T}\,ds$, $\int_C \mathbf{F}\cdot d\mathbf{r}$, dan $\int_C P\,dx + Q\,dy + R\,dz$** (`6` subbab)
4. **Bab 4 — Menentukan Tanda Positif, Negatif, atau Nol Integral Garis Langsung dari Plot Panah Medan** (`6` subbab)
5. **Bab 5 — Evaluasi Integral Garis pada Segmen Garis, Busur Lingkaran, Grafik Fungsi, dan Heliks 3D** (`6` subbab)
6. **Bab 6 — Invariansi terhadap Reparametrisasi Searah dan Pembalikan Tanda $\int_{-C}\mathbf{F}\cdot d\mathbf{r} = -\int_C\mathbf{F}\cdot d\mathbf{r}$** (`6` subbab)
7. **Bab 7 — Aditivitas pada Lintasan Majemuk Sepotong-Mulus (*Piecewise Smooth Paths*)** (`5` subbab)
8. **Bab 8 — Teorema Kerja–Energi Kinetik Lintasan Melengkung 3D dan Gaya Tegak Lurus Tanpa Kerja (Gaya Lorentz Magnetik)** (`6` subbab)
9. **Bab 9 — Perhitungan Langsung Kerja pada Medan Pegas, Gravitasi Kuadrat Terbalik, dan Gaya Hambat Fluida** (`6` subbab)
10. **Bab 10 — Eksperimen Ketergantungan Lintasan: Membandingkan Berbagai Jalur di Antara Dua Titik yang Sama** (`6` subbab)
11. **Bab 11 — Integral Garis Tertutup $\oint_C \mathbf{F}\cdot d\mathbf{r}$: Sirkulasi Fluida dan Gaya Gerak Listrik Induksi** (`6` subbab)
12. **Bab 12 — Pasangan Kembar di Bidang $\mathbb{R}^2$: Integral Garis Fluks Lintas-Batas $\int_C \mathbf{F}\cdot\mathbf{n}\,ds = \int_C (P\,dy - Q\,dx)$** (`7` subbab)
13. **Bab 13 — Ketaksamaan Batas Atas $|\int_C \mathbf{F}\cdot d\mathbf{r}| \le M L(C)$ dan Analisis Dimensi Satuan** (`5` subbab)
14. **Bab 14 — Pengaruh Ketakkontinuan, Lompatan, dan Titik Singular Medan pada Keberadaan Integral Garis** (`5` subbab)
15. **Bab 15 — Strategi Memilih Parametrisasi Paling Ringan (Kartesius, Polar, dan Segmen Vektor $(1-t)A + tB$)** (`6` subbab)
16. **Bab 16 — Hampiran Numerik Integral Garis Vektor pada Lintasan Data Diskrit GPS / Sensor Robotika** (`5` subbab)
17. **Bab 17 — Katalog Kesalahan Umum: Salah Orientasi Sudut Menurun, Lupa Mengalikan $x'(t)$, dan Mencampur $ds$ vs $d\mathbf{r}$** (`6` subbab)
18. **Bab 18 — Jembatan ke `Buku 25`: Kapan Semua Lintasan Memberikan Kerja yang Persis Sama?** (`5` subbab)
19. **Bab 19 — Jembatan ke `Buku 26`: Mengaitkan Sirkulasi & Fluks Kurva Tertutup dengan Turunan di Dalam Daerah** (`6` subbab)
20. **Bab 20 — Latihan Terpadu Lintas Topik: Kerja, Sirkulasi, Fluks 2D, dan Lintasan Poligonal-Lengkung** (`6` subbab)
21. **Bab 21 — Studi Kasus Komprehensif: Audit Konsumsi Energi Wahana Terbang dalam Medan Angin Berputar 3D** (`7` subbab)
