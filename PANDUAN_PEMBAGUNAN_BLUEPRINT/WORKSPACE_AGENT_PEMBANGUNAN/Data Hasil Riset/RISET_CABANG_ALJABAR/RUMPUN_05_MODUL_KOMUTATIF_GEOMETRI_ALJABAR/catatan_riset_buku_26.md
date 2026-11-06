# Bekal riset Buku 26 — Aljabar Homologis: Urutan Eksak, Tor, dan Ext

**Batas asli:** Batas: urutan eksak, funktorial Tor dan Ext, serta homologi atas modul. Homologi ruang dan topologi aljabar menjadi milik cabang Topologi.

**Status:** riset selektif, bukan Blueprint/Brief; contoh lokal tidak mengesahkan teorema umum.

## R05-B26-T01 — Eksak tidak berarti split
- **Layak:** Menjadikan kernel=image sebagai pemeriksaan yang dapat dikerjakan.
- **Inti:** Pada 0→Z --×2→ Z →Z2→0, kernel reduksi adalah 2Z; tidak ada section Z2→Z karena Z torsion-free.
- **Batas:** Module atas Z. Klaim nonsplit dibuktikan lokal dengan elemen berorde 2, bukan hanya hitungan rank.
- **Ide lokal:** Tensor dengan Z2 mengubah ×2 menjadi map nol Z2→Z2, sehingga injektif semula tidak bertahan.
- **Miskonsepsi:** Tensor melestarikan semua exactness; setiap short exact sequence split.
- **Pemilik/rujukan:** Buku 23 hanya presentasi; Buku 26 pemilik urutan eksak dan kegagalan exactness. Homologi ruang milik Topologi.
- **Sumber:** R05-S04, R05-S08; lingkup pada `sumber_riset_r05.json`.

## R05-B26-T02 — Tor dari resolusi dua langkah
- **Layak:** Satu hitungan umum kecil mengukur kegagalan tensor.
- **Inti:** Resolusi 0→Z --×m→ Z→Z/m→0 memberi Tor_1^Z(Z/m,Z/n)=ker(×m pada Z/n)≅Z/gcd(m,n).
- **Batas:** m,n positif; identifikasi isomorfisme, bukan literal equality sets. Tor_i=0 untuk i≥2 pada resolusi ini.
- **Ide lokal:** m=6,n=4: kernel kali6 pada Z4={0,2}, sehingga Tor1≅Z2.
- **Miskonsepsi:** Tor adalah cokernel map kali m yang sama dengan definisi Tor1; semua ring punya resolusi panjang satu.
- **Pemilik/rujukan:** Dokumentasi M2 hanya pembanding antarmuka; tidak dijalankan dan tidak menjadi bukti formula.
- **Sumber:** R05-S04, R05-S08; lingkup pada `sumber_riset_r05.json`.

## R05-B26-T03 — Ext membalik argumen pertama
- **Layak:** Menjaga arah panah, sekaligus membedakan kernel dan cokernel.
- **Inti:** Hom dari resolusi yang sama memberi Ext^1_Z(Z/m,Z/n)=(Z/n)/m(Z/n)≅Z/gcd(m,n); Ext contravariant pada argumen pertama dan covariant kedua.
- **Batas:** Ring Z, m,n>0. Setup Stacks dan dokumentasi M2 dibandingkan; panah lemma-ext-welldefined pada snapshot perlu dikoreksi arah precomposition.
- **Ide lokal:** m=6,n=4: image kali6={0,2}, dua coset; bandingkan Tor1 yang memakai kernel meski isomorphism type sama.
- **Miskonsepsi:** Ext^1 adalah kernel, atau map M1→M2 menginduksi Ext(M1,N)→Ext(M2,N).
- **Pemilik/rujukan:** No derived categories/spectral sequences; target S1 pengayaan dengan resolusi eksplisit, bukan materi Stacks lanjut keseluruhan.
- **Sumber:** R05-S04, R05-S07; lingkup pada `sumber_riset_r05.json`.
