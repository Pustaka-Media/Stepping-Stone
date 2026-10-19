# Indeks bekal riset Rumpun 07 — Terapan & Komputasi

## Status dan mandat

Riset materi terpilih untuk Buku 34–38 sesuai judul/batas asli. Ini **bekal riset, bukan Blueprint/Brief, struktur Bab final, atau izin pembangunan**. Aturan aktif mengikuti `Data Hasil Riset/README_RISET_PARALEL.md`.

Branch Executor: `arena/b05be8bf-panduan-kerja-arena-agent`. Hasil wajib commit dan push. Tidak mengubah Blueprint, spec/pipeline produksi, workspace Auditor, ataupun merge/menutup PR #17. Setiap JSON menyimpan metadata dan hash target asli; `izin_membangun=false`.

## Materi layak per buku

| Buku | Tiga pilihan pembahasan | Pintu masuk |
|---|---|---|
| 34 — Teori Kode Aljabar | Syndrome mengidentifikasi error; jarak minimum/disjoint Hamming balls; cyclic shift sebagai perkalian dalam quotient polynomial ring | `catatan_riset_buku_34.md`, `bekal_riset_buku_34.json` |
| 35 — Kriptografi Kunci Publik | Correctness RSA untuk seluruh residues, termasuk nonunits; factoring versus raw RSA deterministik/multiplikatif; OAEP encryption berbeda dari PSS signature | `catatan_riset_buku_35.md`, `bekal_riset_buku_35.json` |
| 36 — Kriptografi Kurva Elips | Group law/titik infinity dengan finite-field toy; ECDH dan batas autentikasi/KDF; ECDSA serta model aljabar nonce reuse | `catatan_riset_buku_36.md`, `bekal_riset_buku_36.json` |
| 37 — Kriptografi Pasca-Kuantum Berbasis Kisi | SIS membutuhkan short nonzero integer kernel; noise membuat LWE berbeda dari linear solve; ML-KEM/FIPS203 dan role KEM | `catatan_riset_buku_37.md`, `bekal_riset_buku_37.json` |
| 38 — Algoritma Simbolik | Domain-aware Euclidean division/GCD; exact factorization Q versus F2; Gröbner membership dengan S-polynomial certificate | `catatan_riset_buku_38.md`, `bekal_riset_buku_38.json` |

Lima belas kartu masing-masing mempunyai ID, alasan layak, metode/fakta, syarat, ide contoh lokal, miskonsepsi, pemilik dan sumber. Contoh kecil dipakai untuk menguji matematika, **bukan ukuran kunci/parameter keamanan produksi**.

## Sumber, kredibilitas dan lingkup baca

Jejak akses: metadata/tree/contents/blob melalui **GitHub API pada commit immutable**, bukan pencarian web umum. GitHub hanyalah sarana akses, bukan jaminan validitas. Ledger `sumber_riset_r07.json` merekam URL, SHA commit, SHA-256 berkas dan bagian yang benar-benar dibaca.

- **S01, S03 — Thomas W. Judson, Abstract Algebra: Theory and Applications** (`twjudson/aata`): upstream buku ajar S1, bagian coding dan RSA. Bukti jarak/syndrome serta argumen correctness RSA dibaca selektif. Angka estimasi waktu faktorisasi historis tidak dianggap rekomendasi masa kini.
- **S02, S05, S07, S12–13 — SageMath** (`sagemath/sage`, metadata repository: Main repository of SageMath): definisi, formula implementasi dan contoh pada cyclic codes, EC points, LWE dan polynomial algorithms. Tidak menganggap dokumentasi software sebagai bukti seluruh teorema.
- **S04, S06 — pyca/cryptography**: upstream library, rujukan engineering untuk membedakan tujuan padding/signature/key exchange, validasi titik dan batas pemakaian. Bukan buku bukti keamanan protokol.
- **S08 — malb/lattice-estimator**: model penelitian untuk SIS attack estimation, dibaca halaman SIS Lattice Attacks. Heuristic/model/parameter scope tetap eksplisit; bukan lembaga standardisasi atau sertifikat keamanan.
- **S09, S11 — pq-code-package/mlkem-native**: upstream implementasi yang README-nya mengidentifikasi dukungan PQCA/Linux Foundation. Dibaca identitas FIPS203 dan contoh alur API, termasuk peringatan RNG test-only. Klaim formal verification penulis tidak dieksekusi atau diaudit di sini.
- **S10 — usnistgov/ACVP-Server**: metadata validasi NIST untuk ML-KEM keyGen/FIPS203. Mendukung nama/revisi/parameter-set, bukan pembacaan seluruh standar atau hasil menjalankan vectors.

**13 entri berkas berasal dari enam proyek/karya, bukan 13 buku atau teori independen.** Source lengkap tidak disalin ke repository. File lain yang sempat diambil (misalnya EC finite-field docs atau SIS parameter/estimator code) tidak dipromosikan menjadi bukti teorema yang tidak dibaca. RFC, paper dan PDF standar pada link keluar tidak otomatis terbaca.

## Batas antarbuku dan koreksi penting

1. **Buku 34:** Hamming distance dan decoding algebra miliknya; model kanal, probabilitas transmisi, Shannon theory serta implementasi sistem tetap Matematika Terapan/CS. Sage hanya mendukung single-root cyclic codes pada bagian terbaca; gcd(n,q)=1 adalah batas implementasi itu, bukan definisi universal cyclic code. Cyclic example dan parity-check example memakai parameter [7,4,3], tidak diklaim identik koordinatnya.
2. **Buku 35:** kongruensi/CRT tetap prasyarat Teori Bilangan. Raw modular exponentiation bukan secure encryption. Mengetahui faktor memberi jalan mendapatkan d; **tidak mengklaim ekuivalensi umum RSA inversion dengan factoring**. Koreksi sempit sumber: encoding alfabet yang tertulis tidak konsisten dan estimasi 150-digit historis tidak disalin. Argumen lokal mencakup m=0 eksplisit.
3. **Buku 36:** kurva sebagai geometri murni dimiliki Buku 27, field Buku 22. On-curve check berbeda dari seluruh validasi subgroup/protokol. ECDH tidak otomatis autentik; ECDHE/forward secrecy memerlukan syarat protokol yang benar. Jangan mengajarkan nonce tetap sebagai deterministic ECDSA.
4. **Buku 37:** **Euclidean lattice kriptografi bukan order-theoretic lattice Buku 33.** Kata “kisi” dan rujukan batas kanonik tidak membuat integer span/norm sama dengan meet/join. Perbedaan dicatat tanpa mengubah Blueprint. ML-KEM telah diidentifikasi sebagai FIPS203 melalui README yang menunjuk `/final`, diperkuat metadata NIST; jangan menulis semua masih sekadar kandidat. Ini bukan survei lengkap status standar/errata pada 2026.
5. **Buku 38:** teori faktor Buku 05, ideal/Noetherian/lokalisasi Buku 24–25 dan geometri afin Buku 27 cukup dirujuk. Coefficient domain serta monomial order wajib. Batas degree pada software tidak menjamin basis sudah lengkap; nonzero remainder terhadap generator sembarang bukan nonmembership certificate.

## Pemeriksaan lokal yang sudah dijalankan

`hasil_validasi_riset_r07.json`: **37 cek terpilih**, dengan Python standar dan arithmetic exact.

- Enumerasi code kernel, d_min, seluruh single-error syndromes, zero-syndrome nonzero error, double-error miscorrection, disjoint balls; cyclic closure dan divisibility certificate.
- Seluruh 187 residues toy RSA dan identitas multiplicativity.
- Enumerasi 19 titik toy EC, small multiples/order, closure dan finite associativity, invalid point, kesamaan kedua shared points ECDH, signature/nonce model lokal.
- Congruence dan norm toy SIS, trivial q-vector, noisy LWE samples serta kegagalan exact fit.
- Euclidean remainder/GCD exact, rational versus binary factor certificates; original S-polynomial, generators reduced by GB, remainder terhadap generator sembarang versus GB, serta sepasang solusi rational.

Cek finite EC tidak membuktikan associativity semua kurva. Perkalian ulang faktor belum membuktikan irreducibility semua faktor. OAEP/PSS/KDF/ML-KEM dibaca untuk role, **tidak dieksekusi/dibuktikan aman**; tidak menjalankan Sage, pyca, ML-KEM KAT, estimator, CBMC atau HOL-Light. PASS hanya gerbang bekal/contoh, bukan audit independen atau audit keamanan.

## Celah yang harus diselesaikan sebelum klaim naskah lengkap

- Klasifikasi ideal/cyclic codes dan pengembangan BCH/RS belum menjadi bukti/riset lengkap; tidak mengisi seluruh naskah dari tiga kartu ini.
- Security reductions OAEP/PSS, model serangan dan standar RSA lengkap belum dibaca. Asumsi factoring tidak boleh dijadikan bukti keamanan menyeluruh.
- Bukti umum EC associativity, ECDSA standar/RFC6979/FIPS186-5 dan subgroup validation lengkap masih **[PERLU VERIFIKASI]**; formula nonce di kartu adalah model/derivasi lokal, bukan bukti sumber pyca telah memuatnya.
- Rumusan SIS di catatan perlu triangulasi buku/paper teori independen; bukti worst-case/average-case dan reduksi quantum LWE/module-LWE belum dibaca. Estimator heuristic bukan hardness proof. Kata post-quantum tidak berarti terbukti kebal selamanya.
- PDF FIPS203 final/errata tidak diakses langsung; metadata NIST bukan keseluruhan standar. Basic example memakai test-only RNG yang tidak boleh menjadi resep produksi; contoh/kontrak tidak menjamin keamanan sistem.
- Buku teori algoritma untuk Euclid polynomial, modular factorization/Hensel dan Buchberger/termination/elimination perlu triangulasi. Selected docs/certificates tidak menutup seluruh bukti umum.

## Reproduksi dan gerbang berhenti

Dari `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`:

```bash
python3 validasi_riset_r07.py
git diff --check
```

Validator tidak mengunduh ulang source; memeriksa struktur/ID/URL frozen, sinkronisasi catatan, hash/judul/batas target terhadap HEAD serta contoh terpilih. Hash source ledger berasal dari bytes yang diunduh saat riset, bukan pembacaan ulang remote oleh validator.

**Berhenti setelah pencatatan dan commit/push. Tunggu persetujuan Operator untuk pembangunan atau riset lanjutan.**
