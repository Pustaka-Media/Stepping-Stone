# Indeks Paket Riset Materi — Rumpun 04 (`04. Kalkulus Vektor`, `Buku 22` s.d. `Buku 28`)

## 1. Identitas Paket Riset

- **Cabang Ilmiah:** `01. MATEMATIKA / Calculus`
- **Rumpun Aktif:** `Rumpun 04 — Kalkulus Vektor` (`Buku 22` s.d. `Buku 28`, total `7` buku)
- **Status Blueprint Produksi (`BLUEPRINT_PRODUKSI_EBOOK/`):** **TIDAK DISENTUH (`0` perubahan byte)** — murni fase riset & verifikasi sesuai instruksi Operator **`Lanjut Riset untuk Rumpun 04.`**
- **Total Struktur Terverifikasi:** **`7` Buku, `141` Bab, `830` Subbab, `28` Bukti Matematika & Lawan Contoh Terverifikasi Python (`LOLOS_100_PERSEN`)**

---

## 2. Daftar Lengkap 18 Berkas Artefak Riset Rumpun 04

1. `sumber_riset_r04.json` — Registri sumber primer terverifikasi SHA-256 (`arechnitzer/CLP4` `5` berkas `.tex`, `active-calculus/active-calculus-vector` `10` berkas `.ptx`, `APEXCalculus/APEXCalculusV5` `5` berkas `.tex`, `leanprover-community/mathlib4` `4` berkas `.lean`, serta `4` berkas PDF MIT OCW `18.02` Part II `V6, V10, V14, V15`).
2. `audit_kerangka_awal_r04.md` — Audit non-destruktif 100% atas `Blueprint Buku 22.md` s.d. `Blueprint Buku 28.md`, termasuk perbaikan pelanggaran Pasal 8 pada `Buku 28` (`17 bab` $\to$ `20 bab`) dan penutupan celah prasyarat fluks vektor & orientasi permukaan di pembuka `Buku 27` (`18 bab` $\to$ `21 bab`).
3. `indeks_riset_r04.md` — Peta navigasi paket riset Rumpun 04 (berkas ini).
4. `catatan_riset_buku_22.md` & `bekal_riset_buku_22.json` — *Medan Vektor: Definisi, Visualisasi, dan Operasi Dasar* (`20` bab, `117` subbab).
5. `catatan_riset_buku_23.md` & `bekal_riset_buku_23.json` — *Divergensi dan Curl: Definisi dan Interpretasi* (`19` bab, `112` subbab).
6. `catatan_riset_buku_24.md` & `bekal_riset_buku_24.json` — *Integral Garis pada Medan Vektor* (`21` bab, `123` subbab).
7. `catatan_riset_buku_25.md` & `bekal_riset_buku_25.json` — *Medan Konservatif dan Potensial Skalar* (`20` bab, `118` subbab).
8. `catatan_riset_buku_26.md` & `bekal_riset_buku_26.json` — *Teorema Green dan Penerapannya* (`20` bab, `118` subbab).
9. `catatan_riset_buku_27.md` & `bekal_riset_buku_27.json` — *Teorema Stokes* (`21` bab, `124` subbab).
10. `catatan_riset_buku_28.md` & `bekal_riset_buku_28.json` — *Teorema Divergensi Gauss* (`20` bab, `118` subbab).
11. `hasil_validasi_riset_r04.json` — Laporan keluaran validator otomatis `validasi_riset_calculus_r04.py` (`LOLOS_100_PERSEN`).

---

## 3. Peta Estafet Lintas-Rumpun (`Buku 01` $\to$ `Buku 21` $\to$ **`Buku 22–28`** $\to$ `Buku 29–40`)

- **Hulu yang diterima dari `Rumpun 03` (`Buku 15–21`):**
  - `Buku 15`: Vektor ruang 3D, kali titik, kali silang, determinan volume, permukaan silinder/kuadrik, dan sistem koordinat silinder & bola.
  - `Buku 16`: Kurva ruang $\mathbf{r}(t)$, panjang busur $s$, vektor singgung satuan $\mathbf{T}$, dan kerangka TNB.
  - `Buku 17`: Gradien $\nabla f$, turunan berarah, ortogonalitas gradien terhadap himpunan level, dan Teorema Clairaut $f_{xy}=f_{yx}$.
  - `Buku 19–20`: Integral lipat dua & tiga dalam Kartesius, polar, silinder, bola, serta Jacobian transformasi koordinat.
  - `Buku 21`: Integral garis **skalar** $\int_C f\,ds$, luas permukaan $\iint_S dS$, dan integral permukaan **skalar** $\iint_S g\,dS$.
- **Hilir yang diserahkan mulus ke `Rumpun 05` (`Buku 29–33`) dan `Rumpun 06` (`Buku 34–40`):**
  - `Buku 33` (*Pengantar Kalkulus di Ruang Berdimensi-$n$*): perluasan umum diferensial & bentuk eksterior ke dimensi $n \ge 4$.
  - `Buku 34` (*PDB Orde Satu*): persamaan diferensial eksak $M\,dx + N\,dy = 0$ & faktor pengintegrasi (terhubung langsung ke `Buku 25`).
  - `Buku 35 & Buku 37` (*Pemodelan & Sistem PDB Linear*): potret fase otonom umum & kestabilan titik ekuilibrium (memperluas pengenalan garis alir `Buku 22`).
  - `Buku 39` (*Pengantar Persamaan Diferensial Parsial*): penyelesaian analitik persamaan panas $\frac{\partial u}{\partial t} = \alpha\nabla^2 u$, persamaan gelombang, dan persamaan Laplace $\nabla^2 u = 0$ yang diturunkan hukum fisisnya di `Buku 28`.
