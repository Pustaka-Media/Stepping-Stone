# Indeks bekal riset Rumpun 04 — Gelanggang, Lapangan & Galois

## Status dan mandat

Riset materi untuk naskah Buku 17–22, sesuai batas asli dan `Data Hasil Riset/README_RISET_PARALEL.md`. Hasil berupa bahan terpilih, bukan daftar Bab/Sub Bab final, Blueprint atau izin pembangunan. Judul dan cakupan asli disimpan pada setiap JSON bekal.

Branch sesi: `arena/b05be8bf-panduan-kerja-arena-agent`. Seluruh catatan, ledger dan pemeriksaan wajib di-commit serta di-push; bukan hanya tersimpan lokal. Blueprint, spec produksi, pipeline, workspace Auditor serta PR tidak diubah pada putaran ini.

## Pintu masuk per buku

| Buku | Materi yang layak dikembangkan | Catatan / data terstruktur |
|---|---|---|
| 17 | Konvensi identitas/subring; unit, nol-pembagi dan idempoten; matrix units sebagai ring nonkomutatif | `catatan_riset_buku_17.md` / `bekal_riset_buku_17.json` |
| 18 | Ideal untuk perkalian bebas wakil; kernel evaluasi dan isomorfisme pertama; maximal/prime dan CRT struktural | `catatan_riset_buku_18.md` / `bekal_riset_buku_18.json` |
| 19 | Norma Gaussian dan sisa Euclid; Bézout dengan perubahan medan; UFD yang bukan PID | `catatan_riset_buku_19.md` / `bekal_riset_buku_19.json` |
| 20 | Adjoin akar via quotient; basis produk pada tower law; normalitas dan klosur aljabar | `catatan_riset_buku_20.md` / `bekal_riset_buku_20.json` |
| 21 | Korespondensi Galois pada biquadratic field; kegagalan jumlah automorfisme tanpa normalitas; radikal dan batas implikasi solvabilitas | `catatan_riset_buku_21.md` / `bekal_riset_buku_21.json` |
| 22 | F4 versus Z4; irreducible bukan otomatis primitive; Frobenius dan titik tetap subfield | `catatan_riset_buku_22.md` / `bekal_riset_buku_22.json` |

Setiap kartu memuat ID topik, alasan menarik/penting, metode inti, syarat, ide contoh lokal, miskonsepsi, sumber dan pemilik topik. JSON menyimpan judul/batas/hash target asli. Istilah derajat ekstensi dipakai untuk [E:F]; tidak mengganti judul asli Buku 20 yang memakai kata kedalaman.

## Sumber internet dan mutu pembacaan

Bahan diakses dari repository upstream melalui GitHub API dan dipatok pada commit immutable; URL serta SHA berkas tersedia pada `sumber_riset_r04.json`.

- **Judson, Abstract Algebra: Theory and Applications**: sumber buku ajar S1 terbuka, PreTeXt upstream https://github.com/twjudson/aata/tree/3069910e3ded72ff5e18837a97a0e810c92790e2 . R04-S01–S06 adalah bab rings, domains, poly, fields, galois dan finite dari **satu karya**, bukan enam karya independen.
- **Dokumentasi resmi SageMath**: R04-S07, https://github.com/sagemath/sage/blob/93682d1f51a6a0568dae1f75e25bd05e4af02dff/src/sage/rings/finite_rings/finite_field_constructor.py . Bagian contoh dokumentasi membedakan generator field, primitive generator dan modulus irreducible. Hanya dibaca; **Sage tidak dijalankan**. Ini pembanding komputasi, bukan sumber pembuktian seluruh teorema.

Pembacaan selektif: ledger membedakan pernyataan yang dibaca, node bukti yang tampil, dan bagian yang tidak dibaca. Sumber penuh tidak disalin ke repository; catatan ditulis ulang secara ringkas. Ide contoh lokal bukan kutipan soal sumber.

## Pagar yang wajib diwariskan

1. **Konvensi ring/subring/homomorfisme:** AATA mengizinkan ring tanpa 1 dan subring yang tidak berbagi 1. Jangan menulis uji unital tetapi tetap memakai 2Z sebagai unital subring Z. Pilih konvensi produksi secara eksplisit sebelum membangun.
2. **Kernel/image dan quotient:** ideal dua sisi untuk ring nonkomutatif; quotient oleh subring sembarang tidak sah. Teorema isomorfisme menuju image, bukan otomatis seluruh kodomain. Ideal maksimal/prima proper dan ring komutatif ber-1.
3. **Normalisasi:** gcd polinomial unik setelah monik, sebelumnya hanya sampai faktor unit. Sumber memilih monik dalam bukti; pagar itu jangan hilang.
4. **Adjoin akar dan klosur:** irreducibility membuat quotient field dan membenarkan F[α]=F(α). Sekadar image evaluasi memuat F dan α belum cukup sebagai bukti. Klosur unik hingga F-isomorfisme; relative algebraic closure dalam E sembarang tidak otomatis algebraically closed. C bukan algebraic closure Q karena mengandung elemen transendental.
5. **Galois dan radikal:** jangan menghapus finite/normal/separable. Teorema korespondensi sumber yang dibaca dibatasi base finite atau characteristic zero; contoh dipilih atas Q. Node solvabilitas yang dibaca hanya arah perlu, bukan bukti iff.
6. **Finite fields:** field generator tidak otomatis generator grup perkalian. Polinomial irreducible degree 4 dapat punya root orde 5, bukan 15. Semua operasi contoh berada pada modulus dan karakteristik yang dinyatakan.

## Pembagian pemilik dan pencegahan overlap

Buku 17 memiliki definisi/subring; Buku 18 memiliki ideal/kernel/quotient. Buku 19 menggunakan ideal untuk ED/PID/UFD, bukan membuka ideal lanjut. Buku 20 memiliki ekstensi/derajat/normalitas; Buku 21 menggunakan bekal itu untuk korespondensi dan solvabilitas. Buku 22 mengkhususkan konstruksi dan struktur finite fields, bukan menduplikasi seluruh ekstensi umum.

Faktorisasi elementer tetap Buku 05; matriks/basis/kompleks adalah prasyarat Buku 08–10; grup/solvable adalah prasyarat Rumpun 03. Noetherian/dekomposisi primer Buku 24, lokalisasi/spektrum Buku 25, aplikasi kode/kripto Buku 34–37. Teori Bilangan dan konstruksi geometris tidak diambil alih.

## Cek contoh dan celah sebelum pembangunan

`hasil_validasi_riset_r04.json` memuat keluaran nyata cek eksak terpilih: unit/idempoten Z12, matrix units, CRT, sisa Gaussian, identitas Bézout, invers quadratic field, automorfisme tanda, reduksi quintic menjadi dua persamaan kuadrat, irreducibility/order root F16 serta titik tetap Frobenius. Ini bukan pemeriksaan semua fakta atau bukti umum.

Celah yang masih perlu keputusan/pembacaan tambahan:
- Bukti umum ED⇒PID⇒UFD, Gauss, konstruksi field of fractions dan beberapa isomorfisme baru dibaca pernyataannya, bukan seluruh bukti.
- Algoritme Gaussian memerlukan bukti pembulatan/norma umum; satu sisa lokal yang lolos tidak mengesahkan teoremanya.
- Eksistensi/keunikan algebraic closure serta splitting field belum dibaca buktinya penuh. Basis dan normalitas contoh masih memerlukan uraian pembuktian saat authoring.
- Converse solvable group⇒solvable by radicals dan generalisasi korespondensi ke arbitrary finite Galois extension tetap `[PERLU VERIFIKASI]` sebelum dipakai di luar batas yang terbaca.
- Triangulasi karya teori independen belum dilakukan. Sage membandingkan terminologi/perilaku komputasi finite fields saja.

## Reproduksi dan gerbang berhenti

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 validasi_riset_r04.py
git diff --check
```

Python standar, tidak perlu Sage atau unduhan ulang. Validator mengecek struktur kartu, ID sumber, judul/batas/hash target dan contoh terpilih; bukan validator produksi.

**Riset dicatat; berhenti dan menunggu persetujuan Operator untuk membangun atau meriset lanjutan.** Tidak menandai pembangunan/audit selesai, tidak merge atau menutup PR #17.
