# Bekal riset Buku 32 — Aljabar Boolean: Logika, Himpunan, dan Rangkaian Digital

**Batas asli:** Batas: aljabar Boolean — operasi logika, sifatnya, dan penerapannya pada rangkaian digital. Logika pembuktian serta teori model menjadi milik cabang Logika Matematika, hukum ekuivalensi proposisi serta bentuk normal dan fungsi Boolean menjadi milik cabang Logika Matematika Buku 06–07; teori kisi umum di Buku 33.

**Status:** pembacaan selektif; bukan Blueprint/Brief. Derivasi lokal dibedakan dari bukti sumber.

## R06-B32-T01 — Complement unik memakai distributivitas
- **Layak:** Aljabar Boolean menjadi struktur, bukan sekadar hafalan logika.
- **Inti:** Dalam bounded distributive lattice, complement bila ada unik: b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c, lalu simetri.
- **Batas:** 0≠1 untuk catatan ini; Boolean algebra↔bounded complemented distributive lattice dibahas di Buku 32 sesuai batas seri.
- **Ide lokal:** P({1,2}): complement {1} adalah {2}; bandingkan M3 yang punya multiple complements tetapi bukan Boolean.
- **Miskonsepsi:** Complement unik pada setiap lattice hanya karena memiliki 0 dan 1.
- **Pemilik/rujukan:** Teori lattice umum pemilik Buku 33; equivalence Boolean algebra/lattice pemilik Buku 32.
- **Sumber:** R06-S08; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B32-T02 — Atom finite Boolean algebra mengkode semua elemen
- **Layak:** Hasil klasifikasi yang spesifik tanpa mengambil kursus fungsi Boolean.
- **Inti:** Finite Boolean algebra dipetakan ke powerset atom melalui a↦{atom p:p≤a}; join/meet menjadi union/intersection.
- **Batas:** Finite, nontrivial; bukti node sumber dibaca, lemma atom pendukung belum penuh. Klasifikasi infinite/Stone duality tidak dibuka.
- **Ide lokal:** Tiga atom menghasilkan delapan elemen; top berkorespondensi dengan semua atom, bottom empty set.
- **Miskonsepsi:** Finite Boolean algebra bisa berorde 6; atom sama dengan setiap nonzero element.
- **Pemilik/rujukan:** Tidak membangun normal forms dan Boolean functions yang dimiliki Logika Buku 06–07.
- **Sumber:** R06-S08; lihat lingkup pada `sumber_riset_r06.json`.

## R06-B32-T03 — Rangkaian berbeda dapat menyatakan elemen Boolean yang sama
- **Layak:** Membedakan sintaks kabel dari fungsi switching ideal.
- **Inti:** Dalam model saklar ideal, series=meet dan parallel=join; circuit quotient modulo kesamaan fungsi mendukung aljabar Boolean.
- **Batas:** Bukan semua diagram literal identik; delay, hazards, tegangan/fisika dan optimasi implementasi di luar model ideal.
- **Ide lokal:** Rangkaian (a∨b)∧(a∨b′)∧(a∨b) dapat diganti switch a; verifikasi empat input, lalu jelaskan pengurangan sambungan.
- **Miskonsepsi:** Aljabar Boolean menjamin timing/hazard fisik; jumlah gate minimum terbukti oleh satu penyederhanaan.
- **Pemilik/rujukan:** Aplikasi rangkaian sah Buku 32; ekuivalensi proposisi/normal forms sebagai teori tetap Logika.
- **Sumber:** R06-S08; lihat lingkup pada `sumber_riset_r06.json`.
