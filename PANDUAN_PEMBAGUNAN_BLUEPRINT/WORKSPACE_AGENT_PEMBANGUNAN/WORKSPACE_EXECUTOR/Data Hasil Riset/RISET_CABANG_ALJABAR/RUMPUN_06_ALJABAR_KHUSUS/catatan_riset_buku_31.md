# Bekal riset Buku 31 — Teori Representasi: Representasi Grup Terhingga, Karakter, dan Dekomposisi

**Batas asli:** Batas: representasi grup terhingga — karakter, dekomposisi, dan teorema dasarnya. Representasi aljabar Lie di Buku 30; teori modul pendukung di Buku 23.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B31-T01 — Karakter adalah trace, bukan daftar eigenvector
- **Layak:** Mengubah basis-dependent matrices menjadi class function.
- **Inti:** χ(g)=tr ρ(g); conjugate elements memberi trace sama. Permutation representation S3 pada C³ memberi χ=(3,1,0) untuk e, transpositions, 3-cycles.
- **Batas:** G finite, representasi finite-dimensional; urutan kelas harus ditulis, tidak mengasumsikan urutan default GAP.
- **Ide lokal:** Split C³ menjadi garis (1,1,1) dan sum-zero plane; karakter standard adalah (2,0,−1).
- **Miskonsepsi:** Daftar karakter tanpa class sizes/order dapat langsung dibandingkan; trivial character selalu baris pertama software.
- **Pemilik/rujukan:** Teori permutation/konjugasi Buku 13–15 prasyarat, bukan diajarkan ulang.
- **Sumber:** R06-S06, R06-S07; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B31-T02 — Averaging berhasil hanya saat |G| invertibel
- **Layak:** Memperlihatkan alasan dan batas Maschke.
- **Inti:** Derivasi lokal: pilih projection P ke invariant W dan rata-ratakan Pbar=(1/|G|)Σρ(g)Pρ(g)^−1. Image tetap W, restriction ke W identitas, commute dengan action; kernel memberi invariant complement.
- **Batas:** Field dengan char tidak membagi |G|; dokumen terbaca bukan bukti teorema Maschke. Triangulasi buku teori/bukti lengkap masih [PERLU VERIFIKASI].
- **Ide lokal:** Atas F2, generator C2 bertindak J=[[1,1],[0,1]]; J²=I tetapi invariant line <e1> tidak punya invariant complement.
- **Miskonsepsi:** Semua group representation semisimple dalam setiap characteristic.
- **Pemilik/rujukan:** Tidak membuka modular representation theory penuh; cukup counterexample dan batas.
- **Sumber:** R06-S06; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B31-T03 — Inner product karakter perlu bobot ukuran kelas
- **Layak:** Kesalahan bobot mengubah multiplicity walau tabelnya benar.
- **Inti:** Untuk ordinary complex characters gunakan <χ,ψ>=(1/|G|)Σkelas |C|χ(c)conj(ψ(c)). Pada S3 rows trivial, sign, standard bernilai (1,1,1),(1,−1,1),(2,0,−1).
- **Batas:** Kelas berukuran (1,3,2); orthogonality/multiplicity theorem umum belum dibaca buktinya: [PERLU VERIFIKASI]. Cek tabel lokal tidak menggantikan theorem.
- **Ide lokal:** Weighted Gram table adalah I3; χ_permutation=(3,1,0)=χ_trivial+χ_standard; regular character=(6,0,0) punya multiplicity (1,1,2).
- **Miskonsepsi:** Rata-rata per kelas tanpa bobot sama dengan inner product; ordinary characters berlaku apa adanya dalam characteristic pembagi |G|.
- **Pemilik/rujukan:** Dekomposisi finite groups milik Buku 31; Lie characters tidak diselundupkan dari Buku 30.
- **Sumber:** R06-S06, R06-S07; lihat lingkup pada `sumber_riset_r06.json`.
