# Indeks bekal riset Rumpun 05 — Modul, Komutatif & Geometri Aljabar

## Status dan mandat

Riset materi naskah Buku 23–27 mengikuti batas asli serta aturan `Data Hasil Riset/README_RISET_PARALEL.md`. Hasil adalah materi terpilih, **bukan Blueprint, daftar Bab/Sub Bab final, atau izin pembangunan**. Judul dan batas asli disimpan pada tiap JSON beserta hash target.

Branch sesi: `arena/b05be8bf-panduan-kerja-arena-agent`. Semua catatan, ledger dan hasil pemeriksaan harus commit dan push ke branch ini, bukan hanya tersimpan lokal. Tidak mengubah Blueprint/spec produksi, pipeline, workspace Auditor, atau PR #17.

## Pintu masuk per buku

| Buku | Fokus materi terpilih | Catatan / data terstruktur |
|---|---|---|
| 23 | Generator bukan basis; presentasi generator–relasi; free bergantung ring skalar | `catatan_riset_buku_23.md` / `bekal_riset_buku_23.json` |
| 24 | ACC versus principal; Hilbert basis versus rantai turun; komponen primer tertanam | `catatan_riset_buku_24.md` / `bekal_riset_buku_24.json` |
| 25 | Witness lokalisasi pada nol-pembagi; Spec prima dan D(f); ring lokal versus residue field | `catatan_riset_buku_25.md` / `bekal_riset_buku_25.json` |
| 26 | Eksak tetapi nonsplit; Tor lewat resolusi Z/m; Ext dan arah panah | `catatan_riset_buku_26.md` / `bekal_riset_buku_26.json` |
| 27 | Batas medan Nullstellensatz; ring koordinat parabola; crossing axes dan nol-pembagi | `catatan_riset_buku_27.md` / `bekal_riset_buku_27.json` |

Setiap topik memuat alasan layak, fakta/metode, syarat, ide contoh lokal, miskonsepsi, pemilik dan sumber. Catatan Markdown dan JSON disinkronkan validator. Semua contoh lokal adalah derivasi Executor, bukan kutipan soal sumber.

## Kredibilitas sumber: karya, bukan sekadar platform

**The Stacks Project** adalah proyek buku matematika kolaboratif tentang geometri aljabar dan fondasinya. Identitas proyek diperiksa pada README upstream dan sebagian daftar CONTRIBUTORS; README menunjuk https://stacks.math.columbia.edu/ . Sumber teks yang dibaca diakses melalui GitHub API dari repository proyek, dipatok ke commit `a04446e57ec1fbc252a871afcec7752fb2807b14`:
https://github.com/stacks/stacks-project/blob/a04446e57ec1fbc252a871afcec7752fb2807b14/algebra.tex .

**Macaulay2** adalah sistem komputasi untuk aljabar komutatif/geometri aljabar. Dokumentasi upstream proyek dipakai sebagai pembanding independen untuk primary decomposition, Ext dan Tor, pada commit `1a37f6fe95badb1e5f99707a485503d213fd9d49`:
https://github.com/Macaulay2/M2/tree/1a37f6fe95badb1e5f99707a485503d213fd9d49/M2/Macaulay2/packages .

Ini **pencarian repository dan pembacaan sumber daring melalui GitHub**, bukan penelusuran web umum. Hasil pencarian berupa retypesetting buku atau catatan personal tidak otomatis dipakai karena judul bukunya terkenal. Sumber yang diterima adalah upstream proyek dengan identitas jelas dan isi yang bisa diperiksa.

R05-S01–S05 adalah irisan satu bab Stacks; R05-S06–S08 adalah berkas dokumentasi satu proyek Macaulay2. Tidak disebut delapan karya independen. Sumber lengkap tidak disalin ke repository; URL immutable, hash dan lingkup baca tersedia pada `sumber_riset_r05.json`. Mengunduh bab tidak berarti membaca seluruhnya. Macaulay2 **tidak dijalankan**.

## Pembacaan kritis dan temuan sumber

- **Arah Ext:** pada snapshot Stacks `lemma-ext-welldefined`, panah yang tampil untuk α:F→G berlawanan dengan precomposition Hom. Materi menggunakan arah benar: M1→M2 menginduksi Ext^i(M2,N)→Ext^i(M1,N). Node resmi M2 `Ext^i(f,N)` menjadi pembanding eksplisit. Jangan menyalin panah sumber tanpa pemeriksaan tipe domain/kodomain.
- **Embedded primes:** kalimat dokumentasi M2 bahwa associated primes sesuai irreducible components terlalu luas. Untuk underlying variety, komponen irreducible bersesuaian dengan minimal primes; embedded prime bukan komponen baru. Contoh (x²,xy)=(x)∩(x²,y) disiapkan untuk memperlihatkan perbedaannya.
- Dua catatan ini tidak berarti seluruh proyek telah diaudit atau semua bagian sumber lain salah. Status masing-masing bagian tetap sesuai ledger.

## Level dan peta pemilik

Stacks adalah referensi lanjut; seluruh cakupannya **tidak** dijadikan target S1. Inti yang dipilih berupa contoh Z, quotient sederhana, polinomial dua variabel dan resolusi eksplisit. Eksistensi/keunikan teorema besar dinyatakan hanya dengan hipotesis dan batas yang telah dibaca; tidak menyalin proof machinery lanjut.

- Buku 23: definisi module unital atas ring komutatif ber-1, generator/relasi/free. Presentasi cukup dijelaskan sebagai quotient; teori exactness milik Buku 26.
- Buku 24: Noetherian, Hilbert basis, primary decomposition. **Prima = prime**, **primer = primary**; jangan mencampur istilah.
- Buku 25: lokalisasi dan prime spectrum sebagai topologi; tidak membuka scheme/sheaf atau mengambil dekomposisi primer Buku 24.
- Buku 26: exactness, homologi module, Tor/Ext; derived categories, spectral sequences dan homologi ruang tidak diambil alih.
- Buku 27: affine algebraic sets dan kurva melalui coordinate rings. Gröbner milik Buku 38, kriptografi kurva Buku 36, geometri bilangan milik Teori Bilangan.

Fondasi ideal/quotient, domain dan ekstensi dari Buku 18–22 dirujuk, bukan dibangun ulang. Ruang vektor Buku 09 hanya pembanding untuk menunjukkan apa yang gagal saat skalar bukan medan.

## Contoh terpilih dan celah

`hasil_validasi_riset_r05.json` merekam hasil cek struktur/jejak serta contoh lokal eksak: kelas presentasi diagonal, aksi nilpoten, membership monomial dekomposisi, kernel lokalisasi Z6, standard opens Spec Z6, residue map, Tor/Ext pada cyclic modules dan substitusi parabola.

Cek grid berhingga **bukan bukti teorema umum**. Contoh juga tidak mengesahkan semua fakta atau klaim sumber. Celah sebelum pembangunan:

1. Definisi/bukti umum free module dan presentasi perlu pembacaan pengantar lebih lengkap; Stacks dibaca selektif pada finite modules/presentation. Bukti general finite generated versus finite presented tidak diklaim selesai.
2. Existence/uniqueness dan syarat lengkap primary decomposition belum memiliki bukti umum yang dibaca. Contoh eksplisit sah tidak menggantikan teorema Lasker–Noether.
3. Definisi localization dibaca; verifikasi seluruh well-defined/universal property dan teori local-global yang lebih luas belum dibaca penuh.
4. Setup free resolutions, Tor/Ext dan perbandingan resolusi dibaca, tetapi seluruh lemma pendukung dan long exact sequences belum dituntaskan. Koreksi arah panah perlu dipertahankan pada authoring.
5. Nullstellensatz baru dibaca pernyataan dan awal bukti. Versi klasik atas medan algebraically closed memerlukan penjelasan penerapan dari finite residue fields/Jacobson; tidak diklaim seluruh buktinya terbaca.
6. Pembanding M2 hanya dokumentasi, bukan buku pengantar teori independen; triangulasi karya teori lain masih dapat diperlukan sebelum pembangunan.

Celah tersebut **[PERLU VERIFIKASI]** sebelum klaim yang melampaui lingkup terbaca dimasukkan ke Brief. Jangan menutup celah dengan uji contoh atau nama besar sumber.

## Reproduksi dan gerbang berhenti

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 validasi_riset_r05.py
git diff --check
```

Python standar; tidak membutuhkan Macaulay2 dan tidak mengambil sumber internet ulang. Validator memeriksa sinkronisasi catatan, ID sumber, judul/batas/hash target dan contoh terpilih, bukan audit produksi.

**Riset dicatat; berhenti dan menunggu persetujuan Operator untuk membangun atau meriset lanjutan.** Tidak menandai audit selesai atau merge/menutup PR #17.
