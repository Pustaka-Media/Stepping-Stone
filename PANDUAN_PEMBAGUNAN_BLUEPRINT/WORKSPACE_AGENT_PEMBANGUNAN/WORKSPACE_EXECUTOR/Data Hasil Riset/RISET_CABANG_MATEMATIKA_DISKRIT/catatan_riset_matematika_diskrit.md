# RISET CABANG MATEMATIKA DISKRIT — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_matematika_diskrit.json` (4 sumber, 35 buku/6 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Struktur diskrit — hitung → identitas → rekursi → graf → pohon/algoritma → kompleksitas; jembatan ke Ilmu Komputer & Aljabar

## 2. Miskonsepsi utama untuk Brief
- **01. Prinsip dan Pemilihan Dasar**: permutasi vs kombinasi tertukar; overcount tanpa koreksi duplikat; pigeonhole dipakai untuk eksistensi tapi diklaim konstruksi
- **02. Identitas dan Penghitungan Lanjut**: C(n,k)=n/k!; inklusi-eksklusi lupa tanda selang-seling; derangement dianggap n!/e dibulatkan tanpa bukti
- **03. Rekursi dan Fungsi Pembangkit**: rekursi tanpa basis dianggap selesai; GF dikira fungsi biasa tanpa domain konvergensi; solusi homogen saja, lupa partikular
- **04. Teori Graf Dasar**: graf isomorfik = gambar sama; Euler dianggap butuh Hamilton juga; planar cukup tak ada K5 (butuh Kuratowski: K5 & K3,3)
- **05. Pohon, Algoritma, dan Optimasi Graf**: semua pohon = spanning tree (spanning butuh mencakup semua V); Dijkstra untuk bobot negatif
- **06. Fungsi, Kompleksitas, dan Pemodelan Diskret**: O = Θ (upper vs tight); Master Theorem untuk semua rekurens; fungsi vs barisan tertukar

## 3. Rumpun (6) — rincian di JSON `daftar_buku`
- **01. Prinsip dan Pemilihan Dasar** (01-06)
- **02. Identitas dan Penghitungan Lanjut** (07-11)
- **03. Rekursi dan Fungsi Pembangkit** (12-16)
- **04. Teori Graf Dasar** (17-23)
- **05. Pohon, Algoritma, dan Optimasi Graf** (24-31)
- **06. Fungsi, Kompleksitas, dan Pemodelan Diskret** (32-35)

## 4. Batas utama
- ke Aljabar: struktur abstrak pembuktian = Aljabar; Di Diskrit hanya pakai sebagai alat (grup untuk counting)
- ke Probabilitas: peluang kombinatorial ringan boleh; teori peluang formal = Probabilitas
- ke Ilmu Komputer: implementasi algoritma & struktur data → Ilmu Komputer; Diskrit fokus analisis matematis
- ke Logika Matematika: dasar logika & bukti = Logika; Diskrit memakai induksi & inferensi

## 5. Celah
- C1: Kompleksitas lanjut (NP-complete proof) — → Ilmu Komputer
- C2: Kombinatorika enumeratif riset — S2

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `kombinasi, permutasi, prinsip pigeonhole, inklusi-eksklusi, rekursi, fungsi pembangkit...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://sriindu.ac.in/wp-content/uploads/2023/10/R20CSE2201-DISCRETE-MATHEMATICS.pdf — `hasil_pencarian_tercatat`
- **S2** — https://www.geeksforgeeks.org/maths/discrete-mathematics-for-gate-cse-exam/ — `hasil_pencarian_tercatat`
- **S3** — https://www.math.cmu.edu/~ploh/2021-228.shtml — `PERLU VERIFIKASI`
- **S4** — https://www.academia.edu/88618598/Integrating_A_Graph_Theory_In_A_School_Math_Curriculum_Of_Indonesia_Under_Realistic_Mathematics_Education — `PERLU VERIFIKASI`
- **S5** — https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science/ — `PERLU VERIFIKASI`
