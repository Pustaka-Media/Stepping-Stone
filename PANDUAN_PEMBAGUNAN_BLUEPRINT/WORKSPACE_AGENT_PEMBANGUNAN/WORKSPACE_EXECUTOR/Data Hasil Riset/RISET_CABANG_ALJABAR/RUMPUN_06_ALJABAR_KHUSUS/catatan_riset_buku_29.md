# Bekal riset Buku 29 — Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor

**Batas asli:** Batas: bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar di Buku 09–11; kalkulus tensor atas ruang dan koordinat menjadi milik cabang Calculus, serta aplikasi medan fisika menjadi milik bidang Fisika.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B29-T01 — Universal property dan tensor yang bukan pure
- **Layak:** Mencegah menyamakan tensor product dengan Cartesian product.
- **Inti:** Bilinear V×W→U memfaktor unik melalui linear V⊗W→U. Jumlah pure tensors tidak selalu pure.
- **Batas:** V,W finite-dimensional atas field k; contoh rank matrix adalah derivasi lokal.
- **Ide lokal:** Pada k²⊗k², e1⊗f1+e2⊗f2 memberi matrix I2 rank2, bukan satu outer product rank≤1.
- **Miskonsepsi:** Semua tensor berbentuk v⊗w; universal map V×W→V⊗W linear bersama-sama.
- **Pemilik/rujukan:** Buku 09 menyediakan basis; Tensor untuk Tor module Buku 26 tidak diulang sebagai homological course.
- **Sumber:** R06-S03; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B29-T02 — Kontraksi dual mengubah tensor menjadi peta
- **Layak:** Memakai dual yang sudah dikenal untuk hasil baru.
- **Inti:** φ⊗w mengirim v↦φ(v)w; secara finite-dimensional V*⊗W≅Hom(V,W). Bukti lokal lewat dual basis dan matrix units.
- **Batas:** Dimensi hingga diperlukan untuk surjectivity umum; infinite-dimensional kasusnya hanya finite-rank maps.
- **Ide lokal:** V=k²,W=k²: e1*⊗(1,2)+e2*⊗(3,4) memberi matrix [[1,3],[2,4]].
- **Miskonsepsi:** V⊗W identik dengan ruang map tanpa menyebut dual atau finite-dimensional.
- **Pemilik/rujukan:** Definisi dual Buku 09 cukup dirujuk; calculus tensor dan fisika di luar buku.
- **Sumber:** R06-S03; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B29-T03 — Exterior product harus alternating, termasuk characteristic 2
- **Layak:** Syarat v∧v=0 tidak boleh diganti hanya tanda minus.
- **Inti:** Λ(V)=T(V)/(v⊗v); basis wedge meningkat. Untuk dim V=n, dim Λ^r V=binomial(n,r) dan total 2^n.
- **Batas:** Alternating v∧v=0 tetap wajib dalam char2; u∧v=−v∧u saja tidak memaksanya dalam char2.
- **Ide lokal:** Di k³, (e1+e2)∧(e2+e3)=e1∧e2+e1∧e3+e2∧e3; Λ² dim3 dan Λ³ dim1.
- **Miskonsepsi:** Antisymmetry otomatis cukup dalam semua characteristic; e1∧e1 nonzero karena tensor e1⊗e1 nonzero.
- **Pemilik/rujukan:** Tidak membuka differential forms, manifold atau tensor calculus.
- **Sumber:** R06-S04; lihat lingkup pada `sumber_riset_r06.json`.
