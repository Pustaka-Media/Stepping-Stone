# Mandat audit penyelesaian Rumpun06 — Buku29–33

## 1. Snapshot,paths dan kewenangan

Repository pusakamediaid-dotcom/PANDUAN_KERJA_ARENA_AGENT. Branch sumber arena/b05be8bf-panduan-kerja-arena-agent;commit hasil penyerahan ditunjuk di chat. Baseline566f37591e9c1fab7e333119f3db7fc337e51127 masih skeleton29–33,bukan hasil yang harus diaudit. Auditor memakai branch platformnya sendiri dan membaca files aktual pada commit penyerahan,bukan salinan chat.

Targets `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 29.md` sampai `Blueprint Buku 33.md` dalam folder yang sama. Lingkup seluruh505 Brief baru/100 Bab,lalu boundary dengan95 Brief Buku28 yang tidak diubah. Buku28 mempunyai mandat historis sendiri;tidak otomatis ditutup oleh audit ini.

Workspace bukti `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`. Status `README_STATUS_R06_29_33.md`§1–6. Artefak rinci `Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS/`:baseline,cards/spec/export29–33,sumber_pembangunan_r06_29_33.json,penutupan_celah_bukti_r06_29_33.md§1–7,review_authoring_r06_29_33.json,graf,registry dan hasil_pembangunan_r06_29_33.json.

Jangan edit target/Executor,mengubah riwayat atau merge/close PR17. Laporan hanya di workspace Auditor. Tidak ada audit sela29–30 atau31–32 yang diklaim telah dilakukan;periksa pasangan dan batas lintas pasangan secara independen.

## 2. Lensa kebenaran — Buku29–30

Periksa setiap Brief/label,termasuk Tujuan,Poin,Catatan,definisi lokal,hypotheses,Rumus,contoh dan map domain-codomain. Export mirror dan anchor lexical bukan bukti matematika. Proof lokal dalam dokumen celah adalah objek audit,bukan keputusan wajib benar.

Buku29:bilinear terpisah versus linear bersama,free quotient dan factor map well-defined,uniqueness compositions bertipe benar,basis independence via dual coefficients,zero-dimensional cases,canonical map versus chosen basis,HOM identification finite-dimensional dan finite-rank boundary. Periksa perubahan bilinear form PᵀBP versus similarity,rank dua-faktor versus general tensor rank,symmetric quotient versus symmetrizer saat factorial tidak invertible,alternating diagonal di char2,exterior subset-model associativity/independence,top wedge determinant dan contraction signs. Jangan menerima basis exterior hanya karena docstring menyatakan rank2ⁿ.

Buku30:bilinear alternating/Jacobi,formal cancellation versus sampling,subalgebra bukan ideal,quotient bebas wakil,kernel ad=center,Der closed commutator dan inner ideal,outer derivation example,derived versus lower central,nilpotent⇒solvable dan nonconverse. Verifikasi Heisenberg center/automorphism determinant/central shifts,sl2 simplicity melalui weight projection hanya char0,tracezero bukan ordinary associative subalgebra,char2 contrast. Representasi Lie dual minus,tensor sum bukan product,polynomial sl2 relations/irreducibility tanpa classification semua irrep. Central extension condition dan sign change splitting harus diperiksa;tidak ada claim H² theorem.

## 3. Lensa kebenaran — Buku31–33

Buku31:finite/nonmodular assumption untuk Maschke,image/restriction/equivariance average sebelum complement,modular Jordan witness,Schur scalar perlu C,eigenvalue dan finite dimension. Hom action/character trace average,complex conjugation inverse,weighted class sizes,actual-character norm criterion,multiplicity dan noncanonical embedded copies. Periksa completeness melalui center regular tanpa mengasumsikan class-count theorem yang sedang dibuktikan. S3 generator convention/class labels/matrices harus cocok,ordinary characters tidak ditransfer langsung ke characteristic pembagi order. Induction balanced relations,left cosets,Frobenius inverse maps/transitivity,restriction branching dan isotypic projector rank versus multiplicity.

Buku32:equivalence Boolean dengan bounded complemented distributive lattice dimiliki buku ini,nontrivial asal versus singleton quotient khusus. Uniqueness complement membutuhkan distributivity. Ideal relation symmetric difference,triangle/compatibility inequalities,first iso dan quotient menghapus atom,filter classification hanya finite. Atom residual proof sebelum finite powerset representation;all-join formula koreksi typo source. Hom finite powerset contravariant,injection/surjection directions,automorphism direct permutation versus inverse-image convention. Boolean ring char2/commutativity dan associative symmetric difference pada arbitrary B perlu proof,tidak hanya finite examples. Circuits modulo equality ideal behavior,series/parallel/NAND/MUX counts,tidak physical timing/hazard/minimum-cost claims.

Buku33:poset minimal versus least,binary lattice versus complete,internal lattice subset versus inherited sublattice,monotone versus hom,zero-kernel Boolean criterion bukan general lattice. Kernel pair congruence,convexity necessary bukan sufficient umum,quotient class order bukan arbitrary representatives. M3,N5 labels/operations/witnesses,positive modular proof M3 dan subspaces. Finite join-irreducible/unique lower cover,join-prime butuh distributivity,Birkhoff inverse downset maps termasuk empty/singleton cases. Closure fixed family meet/join,monotone adjunction convention versus antitone,least prefixed infimum benar-benar fixed,finite iteration tidak digeneralisasi keω pada arbitrary complete lattice.

## 4. Lensa overlap,generik,kualitas dan kelayakan

Audit dalam Bab,antar Bab,antar lima buku dan batas Buku28. Bandingkan pemilik lain tanpa menulis ulang courses:linear algebra09–11,modules23/homological tensor26,finite group12–16,logic normal forms di cabang Logika,kalkulus tensor/manifold/physics,crypto lattice37. Lie representation30 berbeda finite group31. Boolean32 atom classification berbeda lattice33 join-irreducible downsets. Equivalence Boolean/lattice jangan diajarkan ulang penuh di33. Galois connection order jangan disamakan field21.

Uji recall berfungsi baru:dual29 untuk tensor coefficients,quotient28/30/33 menjaga operasi yang berbeda,bukan template sama. Splitting interval32-Bab7 kembali sebagai ring dictionary Bab17;nilai apakah pengulangan terkendali cukup atau perlu pemadatan. Finite generated subalgebra partition32 bukan tempat mengimpor propositional normal-form course.

Sebagian Tujuan,kerangka Rumus dan Catatan default diturunkan dari taskcard. Definisi/Batas dibagi per Bab. Nilai apakah tiap unit cukup spesifik,langkah/contoh substantif,local notation cukup,dan apakah level/urutan S1 masuk akal. Bedakan temuan cosmetic uniformity dari hilangnya isi atau mathematical proof gap. Jangan menerima variasi semantic hanya karena string judul unik. Audit semua505 units,bukan hanya yang mempunyai fixtures. Daftar chapter/decisions Executor bukan bukti overlap pairwise exhaustive.

## 5. Reproduksi,sumber dan batas mesin

Dari Executor jalankan `python3 bangun_r06_lanjutan.py validate`, `python3 uji_r06_lanjutan.py`, `git diff --check`. Rebuild `python3 bangun_r06_lanjutan.py build` menulis lewat `python3 -m blueprint_tools run <absolute-spec>` dalam cwd pipeline_r06_lanjutan. Package R02 dan pipelines historis tetap terlindungi,tidak dilonggarkan. Spec asing/terubah wajib ditolak sebelum target write. Parser layout reused generic dari uji_r04_lanjutan.py tanpa perubahan module tersebut;export mirror,tidak disebut independent semantic export.

Cocokkan SHA target/cards pada source ledger,review dan laporan. Baseline melindungi1026 berkas lama termasuk28,R02–R05,Auditor,old statuses/tools. Riset lama tetap snapshot sebelum build;tidak menuntut tetap skeleton sambil mengubah validatornya. Deleted DAFTAR_STATUS_BRIEF_ALJABAR.md harus tetap tidak ada.

Ledger memuat read scopes aktual:Stacks/Judson selective proof,software docs bukan theory proof,mathlib selective visible proofs tanpa imports/helper audit dan tanpa Lean execution. Baca ulang sumber immutable untuk memeriksa attribution. Proof lokal exterior/Schur/completeness/induction,Boolean residual/quotient/ring,Birkhoff dan Tarski jangan otomatis dianggap certified oleh nama sumber.

Hasil lokal745 fixtures,56 mutants,16 file idempotent,824 edges reciprocal tanpa Alat maju. Fixtures subset finite/exact;Jacobi word cancellation schema universal via associative-word evaluation,bukan semua theorem proven. Graph adalah bekal Bab plus selected intraBab proof links,bukan semua/minimal lemma dependencies. Periksa prerequisite yang belum tercatat sendiri.

## 6. Laporan dan penutupan

Laporkan coverage seluruh505 Brief,masing-masing buku,kedua lensa dan aspek generik/duplikat/kualitas/kelayakan. Tiap finding:ID,lensa,priority,path/Brief/label/baris,minimum quote,saksi/alasan,dampak,repair dan cara verifikasi. Nyatakan apa yang belum terverifikasi dan boundary95 Brief28. Jangan menutup temuan lama atau status audit28 hanya karena no-change hash. Jangan mengubah PASS lokal menjadi independent audit lulus atau menandai seluruh Aljabar selesai. Serahkan path lengkap laporan Auditor,branch,commit dan bagian sesuai Pasal40,tanpa salinan laporan ke chat.

## 7. Audit lanjutan R07 — bukan penutupan Executor

Mandat§1–6 dan riwayat98916e3 tetap disimpan. Audit independen R06 commit89f181b491975be554da8a1aab3c2231f0f96f0b menjadi baseline temuan: Rumpun06 BELUM_LULUS,kelima buku LAYAK_DENGAN_PERBAIKAN. Gunakan `laporan_perbaikan_r07.md`§1–7,metrik/hash dan log raw untuk snapshot repair yang ditunjuk pada handoff branch arena/b05be8bf-panduan-kerja-arena-agent.

Audit dua lensa tetap wajib: (1) kebenaran matematis beserta hipotesis dan proof, (2) overlap/pemilik materi serta mutu generik/editorial. Telusuri R06-L2-01–03 dan R06-L3-01–07 satu per satu. Periksa bukan hanya turunnya angka: apakah dua langkah benar operasional,notasi lokal tepat,Catatan sungguh membantu,Alat benar-benar dipakai,dan contoh tambahan relevan meski beberapa merupakan latihan pengikat Bab yang berulang. Encoding registry wajib actual==expected pada JSON langsung,tanpa normalisasi sesudah baca.

Jangan mengubah Buku28/1026protected,jangan menyamakan rerun skrip Auditor oleh Executor dengan audit independen,jangan memakai expected=5 hardcoded di checker historis sebagai target format baru. Temuan ditutup hanya oleh Auditor setelah review snapshot baru;tidak ada keputusan lulus dari laporan ini.
