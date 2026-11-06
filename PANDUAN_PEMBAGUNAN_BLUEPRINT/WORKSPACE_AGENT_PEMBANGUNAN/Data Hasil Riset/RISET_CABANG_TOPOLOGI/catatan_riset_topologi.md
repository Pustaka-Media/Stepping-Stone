# RISET CABANG TOPOLOGI — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_topologi.json` (5 sumber, 38 buku/8 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID) — dari metrik ke manifold**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Struktur ruang — metrik → topologi → konektivitas/kompak → separasi/metrisasi → fungsi/Baire/dimensi → homotopi/covering → permukaan/homologi → manifold/grup topologis

## 2. Miskonsepsi utama untuk Brief
- **01. Ruang Metrik**: lengkap = tertutup (lengkap butuh metrik, tertutup butuh ruang ambien); semua metrik berasal dari norma (tidak)
- **02. Ruang Topologi dan Konstruksi**: produk = produk kotak semua terbuka (perlu finitely many restrictions); kuosien = subset saja
- **03. Keterhubungan dan Kekompakan**: kompak = tertutup+terbatas di semua ruang (hanya R^n); terhubung-lintas = terhubung selalu (hanya untuk lokal nice)
- **04. Separasi, Keterbilangan, dan Metrisasi**: Hausdorff selalu normal (tidak); Urysohn di semua ruang; metrisasi = berikan metrik apa saja
- **05. Ruang Fungsi, Baire, dan Dimensi**: konvergensi pointwise = seragam; Baire trivial tanpa lengkap; dimensi = derajat kebebasan Euclidean saja
- **06. Homotopi, Grup Pokok, dan Ruang Berkover**: homotopi = homeomorfi; π1 abelian selalu (S^1 saja, figure-8 bebas); covering selalu trivial
- **07. Permukaan, Bidang, dan Homologi**: semua permukaan = orientable; homologi = homotopi; Euler = V-E+F hanya untuk planar
- **08. Manifold Topologis dan Grup Topologis**: manifold = permukaan di R^3 selalu (bisa abstrak); grup topologis = grup diskrit; aksi bebas ⇒ orbit = ruang asli

## 3. Rumpun (8) — rincian di JSON `daftar_buku`
- **01. Ruang Metrik** (01-05)
- **02. Ruang Topologi dan Konstruksi** (06-10)
- **03. Keterhubungan dan Kekompakan** (11-14)
- **04. Separasi, Keterbilangan, dan Metrisasi** (15-18)
- **05. Ruang Fungsi, Baire, dan Dimensi** (19-23)
- **06. Homotopi, Grup Pokok, dan Ruang Berkover** (24-28)
- **07. Permukaan, Bidang, dan Homologi** (29-33)
- **08. Manifold Topologis dan Grup Topologis** (34-38)

## 4. Batas utama
- ke Analisis Real: ε-δ di R^n → Topologi hanya pakai untuk contoh; analisis fokus metrik R^n
- ke Geometri: metrik geometris & kelengkungan = Geometri; Topologi fokus kontinuitas & invarian
- ke Aljabar: grup fundamental & homologi sebagai aplikasi aljabar; teori grup murni tetap di Aljabar

## 5. Celah
- C1: Knot & 3-manifold lanjut — S2, tidak dibuat
- C2: Homologi koefisien umum & kohomologi ring — S2

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `metrik, bola, terbuka, tertutup, kontinuitas, homeomorfisma...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://www.math.lsu.edu/gradfiles/2010JanQualPrep.pdf — `hasil_pencarian_tercatat`
- **S2** — https://www.math.columbia.edu/~khovanov/topology_2022/ — `hasil_pencarian_tercatat`
- **S3** — https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/ — `PERLU VERIFIKASI`
- **S4** — https://books.google.com/books/about/Topology.html?id=XjoZAQAAIAAJ — `PERLU VERIFIKASI`
- **S5** — https://math.utk.edu/graduate/preliminary-examinations/topology/ — `PERLU VERIFIKASI`
