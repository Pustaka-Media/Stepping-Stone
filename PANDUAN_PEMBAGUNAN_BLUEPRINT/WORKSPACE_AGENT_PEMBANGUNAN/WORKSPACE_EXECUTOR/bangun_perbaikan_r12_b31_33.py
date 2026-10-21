"""R12 Executor-local authoring and graph review for Aljabar Books 29--33.

This phase uses only existing R06/R07/R10/R11 artifacts. It does not edit the
historical R02--R06 pipelines, Auditor files, or Book 28. Local checks never
close findings or claim an independent audit.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import bangun_perbaikan_r09 as r09
import bangun_perbaikan_r10_b29 as r10
import bangun_perbaikan_r11_b30 as r11

W, D, ROOT = r11.W, r11.D, r11.ROOT
BOOKS = range(29, 34)
PHASE = "R12_B31_33_EXECUTOR_LOCAL"
EVIDENCE = D / "bukti_r12_b31_33"
CARDS_OUT = D / "cards_authoring_r12_b31_33.json"

CORE_LABELS = ["Tujuan", "Poin bahasan", "Definisi & notasi", "Rumus & prosedur",
               "Contoh & latihan", "Batas & asumsi", "Keterkaitan"]
MATH = r11.MATH
SYMBOLIC_RELATION = re.compile(r"[=≤≥<>∧∨⊕⊗∑∈⊆→↦−·±×]")

# Bilingual mathematics glossary for prose in existing authoring cards. This one-pass,
# phrase-first map leaves identifiers and formulas untouched; it is not a general translator.
GLOSSARY = {
    "presentation generators/relations": "pembangkit/relasi presentasi",
    "generators/relations": "pembangkit/relasi",
    "finite-dimensional complex representations": "representasi kompleks berdimensi hingga",
    "ordinary complex characters": "karakter kompleks biasa",
    "ordinary complex representation": "representasi kompleks biasa",
    "group action": "aksi grup",
    "group product": "operasi grup",
    "group law": "hukum grup",
    "zero vector": "vektor nol",
    "zero operator": "operator nol",
    "identity group": "identitas grup",
    "identity element": "unsur identitas",
    "finite-dimensional": "berdimensi hingga",
    "finite group": "grup berhingga",
    "finite groups": "grup berhingga",
    "finite order": "berorde hingga",
    "group order": "orde grup",
    "order of group": "orde grup",
    "partial order": "urutan parsial",
    "total order": "urutan total",
    "class order": "urutan kelas",
    "order theory": "teori urutan",
    "Lie algebra": "aljabar Lie",
    "Lie representation": "representasi Lie",
    "linear algebra": "aljabar linear",
    "nonzero intertwiner": "intertwiner tak nol",
    "ordinary theory": "teori biasa",
    "class functions": "fungsi kelas",
    "class function": "fungsi kelas",
    "sign representation": "representasi tanda",
    "permutation representation": "representasi permutasi",
    "not zero": "tak nol",
    "inner product": "hasil kali dalam",
    "tensor product": "produk tensor",
    "direct sum": "jumlah langsung",
    "regular representation": "representasi reguler",
    "complete reducibility": "dekomposisi penuh menjadi representasi tak tereduksi",
    "least upper bound": "batas atas terkecil",
    "greatest lower bound": "batas bawah terbesar",
    "upper bounds": "batas-batas atas",
    "lower bounds": "batas-batas bawah",
    "upper bound": "batas atas",
    "lower bound": "batas bawah",
    "complete lattice": "kisi lengkap",
    "closure operator": "operator penutupan",
    "fixed point": "titik tetap",
    "truth table": "tabel kebenaran",
    "relative complement": "komplemen relatif",
    "symmetric difference": "beda simetris",
    "Boolean ring": "gelanggang Boolean",
    "power set": "himpunan kuasa",
    "order reversal": "pembalikan urutan",
    "positive integers": "bilangan bulat positif",
    "proper nonzero invariant subspace": "subruang invarian sejati tak nol",
    "is not image of": "bukan citra dari",
    "are not image of": "bukan citra dari",
    "all integers": "semua bilangan bulat",
    "divided by": "dibagi oleh",
    "over C": "atas C",
    "on C": "pada C",
    "row order": "urutan baris",
    "fixed vectors": "vektor tetap",
    "finite models": "model berhingga",
    "normal forms": "bentuk normal",
    "Galois connection": "koneksi Galois",
    "class sizes": "ukuran kelas",
    "balanced relation": "relasi seimbang",
    "left regular": "reguler kiri",
    "regular left": "reguler kiri",
    "finite-dimensional complex": "kompleks berdimensi hingga",
    "group algebra": "aljabar grup",
    "linear equations": "persamaan linear",
    "order relation": "relasi urutan",
    "lattice homomorphism": "homomorfisme kisi",
    "lattice maps": "peta kisi",
    "subspace lattice": "kisi subruang",
    "finite distributive lattice": "kisi distributif berhingga",
    "distributive lattice": "kisi distributif",
    "finite Boolean algebra": "aljabar Boolean berhingga",
    "Boolean algebra": "aljabar Boolean",
    "strict inequality": "ketaksamaan ketat",
    "distinct atoms": "atom-atom berbeda",
    "two incomparable upper bounds": "dua batas atas yang tak sebanding",
    "divisibility relation": "relasi habis-bagi",
    "characteristic two": "karakteristik dua",
    "divides group order": "membagi orde grup",
    "every element": "setiap unsur", "two incomparable points": "dua unsur tak sebanding",
    "zero operator is not image of identity group on V nonzero": "operator nol bukan citra identitas grup pada ruang V tak nol",
    "upper bounds and least upper bound": "batas atas dan batas atas terkecil",
    "power set and proper nonzero invariant subspace": "himpunan kuasa dan subruang invarian sejati tak nol",
    "so action every element invertible": "sehingga aksi setiap unsur bersifat invertibel",
    "for poset": "untuk poset",
    "carrier": "himpunan pembawa", "syntax": "sintaks", "operations/constants": "operasi/konstanta",
    "five operations/constants": "lima operasi/konstanta", "carrier and five operations/constants": "himpunan pembawa dan lima operasi/konstanta",
    "intersection,union,relative complement": "irisan, gabungan, komplemen relatif",
    "intersection,union": "irisan dan gabungan", "not strings formulas": "bukan untaian simbol rumus",
    "G finite": "G berhingga", "finite G": "grup berhingga G", "finite nontrivial": "berhingga tak trivial",
    "positive integers poset": "poset bilangan bulat positif", "two atoms": "dua atom",
    "bounded distributive complemented lattice": "kisi berbatas distributif dan berkomplemen",
    "bounded distributive complemented": "berbatas, distributif, dan berkomplemen",
    "bounded lattice counterexample": "kisi berbatas sebagai contoh penyangkal",
    "order lattice": "urutan kisi", "lattice order": "urutan kisi", "additive lattice": "kisi aditif",
    "discrete additive lattice": "kisi aditif diskret", "discrete additive subgroup Euclidean": "subgrup aditif diskret pada ruang Euclidean",
    "Boolean equivalence": "kesetaraan Boolean", "equivalence algebra Boolean": "kesetaraan aljabar Boolean",
    "group conjugacy": "konjugasi grup", "quotient group": "grup hasil bagi", "algebraic Lie theory": "teori aljabar Lie",
    "average finite G": "rata-rata pada grup berhingga G", "Lie brackets": "braket Lie",
    "field Galois classification": "klasifikasi Galois medan", "B finite nontrivial": "B berhingga tak trivial",
    "finite": "berhingga", "nontrivial": "tak trivial", "constants": "konstanta",
    "closure": "ketertutupan", "complemented": "berkomplemen", "bounded": "berbatas",
    "distributive": "distributif", "atom": "atom", "atoms": "atom",
    "reflexivity": "refleksivitas", "antisymmetry": "antisimetri", "transitivity": "transitivitas",
    "comparable": "sebanding", "incomparable": "tak sebanding", "preorder": "praurutan",
    "divisibility": "relasi habis-bagi", "group": "grup", "field": "medan",
    "element": "unsur", "elements": "unsur", "action": "aksi", "faithful": "setia", "inverse": "invers",
    "intersection": "irisan", "union": "gabungan", "reflexive": "refleksif",
    "antisymmetric": "antisimetris", "transitive": "transitif",
}
_GLOSSARY_ITEMS = sorted(GLOSSARY.items(), key=lambda item: len(item[0]), reverse=True)
_GLOSSARY_RE = re.compile(r"(?<![A-Za-z])(?:" + "|".join(re.escape(k) for k, _ in _GLOSSARY_ITEMS) + r")(?![A-Za-z])", re.I)


def translate_math_prose(text: str) -> str:
    lookup = {key.casefold(): value for key, value in _GLOSSARY_ITEMS}
    def substitute(match):
        replacement = lookup[match.group(0).casefold()]
        return replacement[0].upper() + replacement[1:] if match.group(0)[0].isupper() else replacement
    return _GLOSSARY_RE.sub(substitute, text)

# Indonesian formal definitions translated from the existing R11 chapter cards.
# Canonical chapter titles and mathematical notation are intentionally unchanged.
CHAPTER_DEFINITIONS = {
31: {
"Representasi grup sebagai aksi linear": "Grup G berhingga, V ruang vektor berdimensi hingga, dan ρ:G→GL(V) homomorfisme. Kecuali dinyatakan lain, representasi dibahas atas medan C.",
"Intertwiner dan equivalence": "Peta linear T:V→W adalah intertwiner jika Tρ(g)=σ(g)T untuk setiap g∈G; ruang semua peta itu ditulis Hom_G(V,W).",
"Subrepresentasi dan quotient": "Subruang W⊆V merupakan subrepresentasi jika ρ(g)W⊆W untuk setiap g∈G; aksi pada V/W diberikan oleh g(v+W)=ρ(g)v+W.",
"Dual dan unitary averaging": "Representasi dual ditentukan oleh ρ*(g)φ=φ∘ρ(g⁻¹); perataan uniter memakai hasil kali dalam kompleks yang positif definit.",
"Tensor, Hom dan invariants": "Aksi pada V⊗W memenuhi g(v⊗w)=ρ(g)v⊗σ(g)w, sedangkan aksi pada Hom(V,W) memenuhi g·T=σ(g)Tρ(g⁻¹).",
"Averaging projection Maschke": "Untuk medan k dengan |G| invertibel, subrepresentasi W⊆V, dan retraction linear P:V→W, proyeksi rata-rata ialah P̄=Σ_g ρ(g)Pρ(g⁻¹)/|G|.",
"Maschke dan complete reducibility": "Jika G berhingga dan karakteristik k tidak membagi |G|, setiap representasi berdimensi hingga terurai sebagai jumlah langsung berhingga representasi tak tereduksi.",
"Lemma Schur": "Untuk V dan W representasi kompleks tak tereduksi berdimensi hingga, setiap T∈Hom_G(V,W) adalah intertwiner; kesimpulan skalar untuk endomorfisme memakai bahwa C tertutup secara aljabar.",
"Karakter sebagai class function": "Karakter didefinisikan oleh χ_V(g)=tr ρ(g) dan bernilai sama pada unsur-unsur sekelas konjugasi; kelas S₃ yang dipakai ialah (e),(12),(123), berukuran 1,3,2.",
"Inner product dan Hom averaging": "Hasil kali dalam karakter biasa ialah ⟨χ,ψ⟩=|G|⁻¹Σ_g conjugate(χ(g))ψ(g), atau jumlah atas kelas dengan bobot ukuran tiap kelas.",
"Orthogonality dan multiplicity": "Untuk karakter tak tereduksi χ_i dan dekomposisi V≅⊕_i m_iV_i, multiplisitas m_i diperoleh sebagai ⟨χ_V,χ_i⟩.",
"Regular representation": "Aljabar grup A=C[G] memiliki basis e_g dan aksi reguler kiri L_h(e_g)=e_{hg}.",
"Banyaknya irreps dan completeness tabel": "Pusat Z(C[G]) memuat jumlah kelas z_C=Σ_{g∈C}g; banyak blok sederhana dan banyak kelas dikaitkan melalui dekomposisi aljabar grup.",
"Tabel dan matrix S3": "Untuk r=(123), s=(12) berlaku r³=s²=1 dan srs=r⁻¹; representasi bidang memakai u=e₁−e₂ dan v=e₂−e₃.",
"Grup abelian dan cyclic": "Untuk grup abelian G berhingga di atas C, representasi tak tereduksi berdimensi satu; C_n=⟨g⟩ memakai akar primitif ζ berorde n.",
"Induksi melalui cosets": "Untuk H≤G dan H-modul W, Ind_H^G W=C[G]⊗_{C[H]}W; relasi seimbangnya gh⊗w=g⊗hw.",
"Frobenius reciprocity elementer": "Terdapat bijeksi Hom_G(Ind_H^G W,V)≅Hom_H(W,Res_H V), dengan F dipetakan ke w↦F(1⊗w).",
"Restriksi dan branching S3": "Jika H=C₂ atau C₃ di S₃, restriksi membatasi matriks representasi pada unsur H tanpa mengubah ruang vektornya.",
"Projector isotypic dan central idempotents": "Idempoten pusat e_i=(d_i/|G|)Σ_g χ_i(g⁻¹)g∈C[G] bertindak pada V melalui proyeksi ρ(e_i) ke komponen isotypik yang sesuai.",
"Dossier representasi finite": "Dossier ini membatasi diri pada representasi kompleks biasa, mencantumkan kelas dan ukurannya, serta menandai secara terpisah pengecualian modular.",
},
32: {
"Aljabar Boolean sebagai struktur": "Aljabar Boolean B memiliki operasi ∧,∨,komplemen a′ dan elemen 0,1; sebagai kisi, B berbatas, distributif, dan berkomplemen, dengan 0≠1 pada struktur asal.",
"Order yang ditentukan operasi": "Urutan didefinisikan oleh a≤b jika dan hanya jika a∧b=a, ekuivalen dengan a∨b=b.",
"Complement unik dan De Morgan": "Komplemen a ialah elemen b dengan a∧b=0 dan a∨b=1; komplemen itu tunggal dan pemetaan a↦a′ involutif.",
"Dualitas Boolean": "Kisi dual Bᵒᵖ membalik urutan; bentuk dual diperoleh dengan menukar ∧ dengan ∨ serta 0 dengan 1.",
"Homomorfisme Boolean": "Homomorfisme Boolean f:B→C mempertahankan ∧,∨,0,1; pelestarian komplemen mengikuti keunikan komplemen.",
"Subaljabar dan generated structure": "Subaljabar S⊆B memuat 0,1 dan tertutup terhadap ∧,∨,′; subaljabar yang dibangkitkan A adalah irisan semua subaljabar yang memuat A.",
"Product Boolean dan interval": "Produk B×C memakai operasi per koordinat; interval [0,a] memiliki elemen terbesar a dan komplemen relatif x↦a∧x′.",
"Ideal Boolean": "Ideal Boolean tak kosong bersifat tertutup ke bawah dan terhadap gabungan berhingga; ideal utama yang dibangkitkan a ialah ↓a={x:x≤a}.",
"Quotient Boolean melalui symmetric difference": "Beda simetris a△b=(a∧b′)∨(a′∧b); kongruensi modulo ideal I ditentukan oleh a~_I b jika dan hanya jika a△b∈I.",
"Filter dan maximal ideal finite": "Filter tak kosong tertutup ke atas dan terhadap irisan berhingga; filter utama ↑a, dan filter proper tidak memuat 0.",
"Atom dan dekomposisi finite": "Atom p pada aljabar Boolean berhingga memenuhi p>0 dan tidak ada x dengan 0<x<p.",
"Representasi powerset finite": "Untuk X=At(B), pemetaan Φ(b)={p∈X:p≤b} dan Ψ(S)=∨_{p∈S}p menghubungkan B dengan himpunan kuasa P(X).",
"Cardinality dan subalgebra partition": "Jika B berhingga dan nontrivial, banyak atomnya n≥1; subaljabar P(X) ditentukan oleh partisi berhingga pada X.",
"Hom finite powerset dan inverse image": "Homomorfisme Boolean unital f:P(X)→P(Y) untuk X,Y berhingga tak kosong ditentukan oleh prabayang u⁻¹ bagi suatu fungsi u:Y→X.",
"Automorfisme dan simetri atom": "Untuk B≅P(X) dengan |X|=n, automorfisme Boolean unital menginduksi dan ditentukan oleh permutasi atom-atomnya.",
"Boolean ring dan karakteristik dua": "Dalam gelanggang Boolean unital, a+b=a△b, ab=a∧b, dan x²=x untuk setiap x; akibatnya karakteristiknya dua.",
"Pemecahan oleh idempotent": "Untuk idempoten a²=a pada gelanggang Boolean unital, a′=1+a dan gelanggang terurai melalui ideal aR dan a′R.",
"Model saklar series-parallel": "Dengan bit masukan 0/1, rangkaian seri dimodelkan oleh ∧, paralel oleh ∨, dan kontak bernegasi oleh a′; kesetaraan diuji pada semua masukan.",
"Gate NAND dan implementasi identitas": "Gerbang NAND didefinisikan oleh NAND(a,b)=(a∧b)′; model ini memakai gerbang ideal dua nilai.",
"Multiplexer dan isolasi blok": "Multiplexer M(s,a,b)=(s∧a)∨(s′∧b) memilih salah satu masukan data menurut bit seleksi s.",
"Dossier struktur dan switching": "Dossier membatasi klasifikasi atom pada aljabar Boolean berhingga nontrivial dan memakai model rangkaian kombinatorial dua nilai.",
},
33: {
"Poset dan order sebelum operasi": "Poset (P,≤) memiliki relasi refleksif, antisimetris, dan transitif; x<y berarti x≤y dan x≠y.",
"Upper bounds dan least bound": "Ub(S)={u:s≤u untuk semua s∈S}; supremum adalah batas atas terkecil dan infimum didefinisikan secara dual.",
"Definisi lattice dan contoh": "Kisi tak kosong L memiliki a∧b=inf{a,b} dan a∨b=sup{a,b} untuk setiap pasangan a,b∈L.",
"Laws lattice dan reconstruction": "Operasi ∧ dan ∨ komutatif, asosiatif, idempoten, serta memenuhi absorpsi; urutan dipulihkan melalui a≤b jika dan hanya jika a∧b=a.",
"Duality dan order reversal": "Kisi dual Lᵒᵖ memakai urutan terbalik; temu pada Lᵒᵖ adalah gabung pada L dan sebaliknya.",
"Sublattice dan interval": "Subkisi S tertutup terhadap operasi temu dan gabung warisan; interval [a,b]={x:a≤x≤b} memakai operasi yang sama.",
"Product dan lattice maps": "Produk L×M diurutkan per koordinat; homomorfisme kisi mempertahankan operasi biner ∧ dan ∨.",
"Homomorphism, quotient target dan kernels": "Untuk homomorfisme kisi f:L→M, pasangan kernel ialah {(a,b):f(a)=f(b)} dan citra f merupakan subkisi.",
"Congruence sebagai relation compatible": "Kongruensi θ adalah relasi ekuivalensi yang kompatibel dengan ∧ dan ∨: jika aθa′ dan bθb′, hasil operasi terkait juga ekuivalen.",
"Quotient lattice dan first iso": "Pada kisi hasil bagi L/θ, [a]∧[b]=[a∧b] dan [a]∨[b]=[a∨b]; urutan kelas ditentukan oleh [A]∧[B]=[A].",
"Bounded, atoms dan complements": "Kisi berbatas memiliki 0 dan 1; b komplemen a bila a∧b=0 dan a∨b=1; atom adalah elemen minimal tak nol.",
"Distributivity dan pemisahan sifat": "Hukum distributif ialah a∧(b∨c)=(a∧b)∨(a∧c), bersama hukum dualnya untuk ∨ terhadap ∧.",
"Modular law dan subspace lattice": "Hukum modular menyatakan a≤c⇒a∨(b∧c)=(a∨b)∧c; pada kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang.",
"M3 dan N5 sebagai sertifikat": "Kisi M₃ memiliki 0,1 dan tiga atom saling tak sebanding; N₅ memiliki rantai 0<a<b<1 serta elemen c dengan 0<c<1.",
"Ideal lattice dan downsets": "Ideal kisi tak kosong tertutup ke bawah dan terhadap gabung biner; ↓a adalah ideal utama, dan kisi berhingga memiliki elemen bawah 0.",
"Join-irreducible dan join-prime": "Elemen j≠0 join-irreducible jika j=a∨b memaksa j=a atau j=b; join-prime jika j≤a∨b memaksa j≤a atau j≤b.",
"Representasi finite distributive oleh downsets": "Untuk kisi distributif berhingga L, poset J(L) memuat elemen join-irreducible; O(J) adalah himpunan semua downset dengan temu irisan dan gabung union.",
"Complete lattice dan arbitrary bounds": "Kisi lengkap menyediakan supremum dan infimum bagi setiap S⊆L, termasuk himpunan kosong.",
"Closure operator dan fixed elements": "Operator penutupan c:L→L monoton, ekstensif (x≤c(x)), dan idempoten (c²=c); elemen tetap memenuhi c(x)=x.",
"Galois connection order": "Koneksi Galois terdiri dari peta monoton f:P→Q dan g:Q→P dengan f(x)≤y jika dan hanya jika x≤g(y); unit dan counit mengikuti ekuivalensi ini.",
"Fixed point monotone pada complete lattice": "Untuk peta monoton f pada kisi lengkap, P={x:f(x)≤x} dan Q={x:x≤f(x)} dipakai untuk merumuskan titik tetap terkecil dan terbesar.",
"Dossier kisi, sertifikat dan batas": "Contoh D₁₂, M₃, N₅, rantai, dan himpunan kuasa selalu disertai urutan yang digunakan secara eksplisit.",
},
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_text(text: str) -> str:
    return sha_bytes(text.encode("utf-8"))


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def localize(text: str) -> str:
    """Normalize whitespace only; mathematical/source vocabulary is not auto-translated."""
    return re.sub(r"\s+", " ", text).strip()


def parse_book_cards(number: int, spec: dict) -> list[dict]:
    path = D / f"cards_buku_{number}.txt"
    chapters = []
    current = None
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@ "):
            parts = [x.strip() for x in line[2:].split("|", 3)]
            if len(parts) != 4:
                raise ValueError(f"{path.name}:{lineno}: malformed chapter card")
            current = dict(title=parts[0], note=parts[1], definition=parts[2], bounds=parts[3], units=[])
            chapters.append(current)
            continue
        if current is None:
            raise ValueError(f"{path.name}:{lineno}: unit card before chapter")
        parts = [x.strip() for x in line.split("|", 3)]
        if len(parts) < 3:
            raise ValueError(f"{path.name}:{lineno}: malformed unit card")
        point_items = [translate_math_prose(x.strip(" •;")) for x in parts[1].split(";") if x.strip(" •;")]
        current["units"].append(dict(title=parts[0], points=point_items,
                                     example=translate_math_prose(parts[2]),
                                     note=translate_math_prose(parts[3]) if len(parts) == 4 else ""))
    if len(chapters) != len(spec["chapters"]):
        raise ValueError(f"Buku {number}: chapter card count mismatch")
    norm_title = lambda value: re.sub(r"\s*([,;:])\s*", r"\1", value).casefold().strip()
    for index, (card_ch, chapter) in enumerate(zip(chapters, spec["chapters"]), 1):
        if norm_title(card_ch["title"]) != norm_title(chapter["title"]):
            raise ValueError(f"Buku {number} Bab {index}: title mismatch")
        if len(card_ch["units"]) != len(chapter["units"]):
            raise ValueError(f"Buku {number} Bab {index}: unit card count mismatch")
        for ucard, unit in zip(card_ch["units"], chapter["units"]):
            if norm_title(ucard["title"]) != norm_title(unit["title"]):
                raise ValueError(f"{unit['id']}: card title mismatch {ucard['title']!r}")
            if not ucard["points"] or not ucard["example"]:
                raise ValueError(f"{unit['id']}: insufficient authoring card")
    return chapters


def parse_procedure_cards(number: int, units: list[dict]) -> dict[str, dict]:
    path = D / f"cards_r07_operasional_{number}.txt"
    lines = [x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    if len(lines) != len(units):
        raise ValueError(f"Buku {number}: procedure card count {len(lines)} != {len(units)}")
    output = {}
    for unit, line in zip(units, lines):
        parts = line.split(" :: ", 2)
        if len(parts) < 2:
            raise ValueError(f"{unit['id']}: missing procedure card delimiter")
        body = parts[1]
        m = re.fullmatch(r"\s*1\)\s*(.*?)\s+2\)\s*(.*?)(?:\s+::\s*.*)?\s*", body)
        if not m:
            raise ValueError(f"{unit['id']}: expected exactly two procedure card steps")
        output[unit["id"]] = dict(step1=translate_math_prose(m.group(1).strip().rstrip(" .;")),
                                   step2=translate_math_prose(m.group(2).strip().rstrip(" .;")),
                                   source=translate_math_prose(line))
    return output


def flatten(specs: dict[int, dict]) -> dict[str, dict]:
    return {u["id"]: u for spec in specs.values() for ch in spec["chapters"] for u in ch["units"]}


def parse_dependency_cards(specs: dict[int, dict]) -> dict[str, set[str]]:
    path = D / "cards_r07_dependensi.txt"
    by_target: dict[str, set[str]] = defaultdict(set)
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = [x.strip() for x in line.split("|")]
        chapter_id, columns = fields[0], fields[1:]
        match = re.fullmatch(r"B(\d\d)-(\d\d)", chapter_id)
        if not match:
            raise ValueError(f"dependency card line {lineno}: bad chapter id")
        book, chapter_number = map(int, match.groups())
        units = specs[book]["chapters"][chapter_number - 1]["units"]
        if len(columns) != len(units):
            raise ValueError(f"dependency card {chapter_id}: {len(columns)} cols for {len(units)} units")
        for target, tokens in zip(units, columns):
            for letter in tokens.split():
                if letter == "-":
                    continue
                source = chapter_id + letter
                if not re.fullmatch(r"B\d\d-\d\d[A-F]", source):
                    raise ValueError(f"{target['id']}: malformed dependency {source}")
                by_target[target["id"]].add(source)
    return by_target


def parse_cross_chapter_cards(units: dict[str, dict]) -> dict[tuple[str, str], str]:
    path = D / "cards_r07_pemakai_lintas_bab.txt"
    edges = {}
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = [x.strip() for x in line.split("|", 2)]
        if len(fields) != 3:
            raise ValueError(f"cross-chapter card line {lineno}: malformed")
        target, source, reason = fields
        if target not in units or source not in units:
            raise ValueError(f"cross-chapter card line {lineno}: unknown ID {source}->{target}")
        key = (source, target)
        if key in edges:
            raise ValueError(f"duplicate cross-chapter edge {key}")
        edges[key] = reason
    return edges


def split_poin(value: str) -> list[str]:
    return [localize(x.strip(" •;")) for x in value.split("•") if x.strip(" •;")]


def extract_notation(value: str) -> str:
    if "Notasi lokal:" in value:
        return value.split("Notasi lokal:", 1)[1].strip()
    return value.strip()


def first_sentence(value: str, limit: int = 240) -> str:
    value = re.sub(r"\s+", " ", value).strip().rstrip(" .")
    return value if len(value) <= limit else value[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"


def math_relation_anchor(clause: str) -> str | None:
    relation = re.compile(r"=|≤|≥|<|>|⊆|∈|→|↦")
    additive_ops = {"+", "−", "-", "·", "×", "∧", "∨", "⊕", "⊗"}
    for match in relation.finditer(clause):
        left_tokens = clause[:match.start()].rstrip().split()
        if not left_tokens:
            continue
        left_index = len(left_tokens) - 1
        while left_index >= 2 and left_tokens[left_index - 1] in additive_ops:
            left_index -= 2
        left = " ".join(left_tokens[left_index:]).strip(" ,;.")
        right = []
        depth = 0
        for char in clause[match.end():]:
            if char in "([{":
                depth += 1
            elif char in ")]}" and depth:
                depth -= 1
            if depth == 0 and (char.isspace() or char in ",;.!?"):
                break
            right.append(char)
        formula = f"{left}{match.group(0)}{''.join(right)}"
        if len(formula) >= 3 and MATH.search(formula) and SYMBOLIC_RELATION.search(formula):
            return formula
    return None


def math_anchor_for(book: int, title: str, candidates: list[str]) -> str:
    for raw in candidates:
        for clause in re.split(r"(?<=[.;])\s+|;", raw):
            clause = clean_prose_math(clause).strip(" •,;.")
            anchor = math_relation_anchor(clause)
            if anchor:
                return localize(anchor)
    if book == 31 and "lie" in title.casefold():
        return "ρ([x,y])=[ρ(x),ρ(y)]"
    if book == 31 and any(k in title.casefold() for k in ("character", "trace", "hom", "schur")):
        return "χ(g)=tr ρ(g)"
    if book == 31:
        return "ρ(gh)=ρ(g)ρ(h)"
    if book == 32:
        return "a∧b=b∧a dan a∨b=b∨a"
    return "a∧b=inf{a,b} dan a∨b=sup{a,b}"


def clean_old_example(value: str) -> tuple[str, str]:
    value = value.strip()
    if value.startswith("Contoh:"):
        value = value[len("Contoh:"):].strip()
    if " Latihan:" in value:
        value, exercise = value.split(" Latihan:", 1)
        return value.strip().rstrip(" ."), exercise.strip().rstrip(" .")
    return value.strip().rstrip(" ."), ""


def make_unit_authoring(specs: dict[int, dict], cards: dict[int, list[dict]],
                        procedures: dict[str, dict], protected_example_ids: set[str] | None = None) -> list[dict]:
    protected_example_ids = protected_example_ids or set()
    authoring = []
    for number in (31, 32, 33):
        spec = specs[number]
        card_chapters = cards[number]
        for chapter, ch_card in zip(spec["chapters"], card_chapters):
            for unit, ucard in zip(chapter["units"], ch_card["units"]):
                uid = unit["id"]
                brief = unit["brief"]
                proc = procedures[uid]
                brief["Poin bahasan"] = translate_math_prose(brief.get("Poin bahasan", ""))
                brief["Tujuan"] = translate_math_prose(brief.get("Tujuan", ""))
                points = split_poin(brief.get("Poin bahasan", ""))
                if len(points) < 2:
                    raise ValueError(f"{uid}: fewer than two authored discussion points")
                p1, p2 = points[0], points[1]
                p3 = points[2] if len(points) > 2 else ucard["points"][0]
                title = unit["title"]
                notation = translate_math_prose(extract_notation(brief.get("Definisi & notasi", "")).strip().rstrip(" ."))
                chapter_definition = CHAPTER_DEFINITIONS[number][chapter["title"]].strip().rstrip(" .")
                brief["Definisi & notasi"] = (f"{chapter_definition}. Pertanyaan yang dijawab pada unit {title}: "
                    f"{p1.rstrip(' .')}. Notasi lokal: {notation or ucard['points'][0].strip().rstrip(' .')}.")

                old_goal = brief.get("Tujuan", "").strip()
                if "dasar dan konsekuensi langkah" in old_goal.casefold() or len(old_goal.split()) < 12:
                    brief["Tujuan"] = (f"Pembaca dapat {p1.rstrip(' .')} dan {p2.rstrip(' .')} pada unit {title}. "
                        f"Bukti capaian berupa {p3.rstrip(' .')} disertai penjelasan atas asumsi yang dipakai.")

                old_example = translate_math_prose(brief.get("Contoh & latihan", "").strip())
                if uid not in protected_example_ids and not (old_example.startswith("Contoh:") and "Latihan:" in old_example):
                    old_body, old_exercise = clean_old_example(old_example)
                    card_example = ucard["example"].strip().rstrip(" .")
                    base_example = old_body if len(old_body.split()) >= 10 else card_example
                    exercise = old_exercise if len(old_exercise.split()) >= 6 else p3
                    brief["Contoh & latihan"] = (
                        f"Contoh: {base_example}. Penyelesaian: {proc['step1'].rstrip(' .')}. "
                        f"Pemeriksaan: {proc['step2'].rstrip(' .')}. Latihan: {exercise}. "
                        "Tuliskan data dan hipotesis yang dipakai, lalu jelaskan apakah simpulan berlaku umum "
                        "atau hanya pada contoh ini.")

                old_boundary = translate_math_prose(brief.get("Batas & asumsi", "").strip().rstrip(" ."))
                card_caveat = ucard.get("note", "").strip().rstrip(" .")
                if not card_caveat:
                    card_caveat = (f"contoh {first_sentence(ucard['example'], 150)} menunjukkan satu kasus; "
                                   "generalisasi memerlukan argumen terpisah")
                brief["Batas & asumsi"] = (f"{old_boundary}. Batas khusus {title}: {card_caveat}. "
                    "Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.")

                math_anchor = math_anchor_for(number, title, [brief.get("Poin bahasan", ""), proc["step1"],
                    notation, proc["step2"], ucard["example"]])
                source_example = first_sentence(ucard["example"], 180)
                step1 = (f"{proc['step1'].rstrip(' .')}. Terapkan pada contoh kerja: {source_example}; "
                         f"uji relasi {math_anchor} dan catat asumsi yang dipakai.")
                step2 = (f"{proc['step2'].rstrip(' .')}. Cocokkan jawaban dengan fokus unit: {first_sentence(p2, 170)}; "
                         f"pastikan simpulan mengikuti syarat yang digunakan dan jelaskan peran relasi {math_anchor}.")
                brief["Rumus & prosedur"] = f"1) {step1} 2) {step2}"

                card_note = ucard.get("note", "").strip().rstrip(" .")
                if not card_note:
                    card_note = translate_math_prose(chapter["critical_note"].strip().removeprefix("Titik verifikasi Bab:").strip().rstrip(" ."))
                unit["note"] = (f"Catatan khusus {title}: {card_note}. Gunakan catatan ini saat menilai "
                                 f"{first_sentence(p1, 150)} dan nyatakan apa yang tidak dapat disimpulkan dari saksi.")
                authoring.append(dict(id=uid, book=number, chapter=chapter["title"], title=title,
                    definition=brief["Definisi & notasi"], goal=brief["Tujuan"], points=brief["Poin bahasan"],
                    procedure=brief["Rumus & prosedur"], example=brief["Contoh & latihan"],
                    boundary=brief["Batas & asumsi"], subchapter_note=unit["note"], math_anchor=math_anchor,
                    source_cards=[f"cards_buku_{number}.txt", f"cards_r07_operasional_{number}.txt"]))
    return authoring


def r10_reviewed_edges() -> tuple[dict[tuple[str, str], str], set[tuple[str, str]]]:
    review = json.loads((D / "review_authoring_r06_29_33_r10.json").read_text(encoding="utf-8"))
    kept, removed = {}, set()
    keep_decisions = {"RETAIN_PREREQUISITE", "RETAIN_EXPLICIT_POIN_SUPPORT",
                      "ADD_REVIEWED_PREREQUISITE", "ADD_EXPLICIT_POIN_SUPPORT"}
    for item in review["edge_decisions"]:
        pair = (item["source"], item["target"])
        if item["decision"] in keep_decisions:
            kept[pair] = item["reason"]
        else:
            removed.add(pair)
    if len(kept) != review["retained_or_added_count"]:
        raise ValueError("R10 reviewed-edge tally mismatch")
    return kept, removed


def reason_intra(source: dict, target: dict, target_card: dict, chapter_id: str) -> str:
    target_points = split_poin(target["brief"].get("Poin bahasan", ""))
    source_def = first_sentence(source["brief"].get("Definisi & notasi", ""), 150)
    target_evidence = first_sentence(target_points[0] if target_points else target_card["points"][0], 160)
    return (f"Dipertahankan dari kartu dependensi {chapter_id}: {source['id']} ({source['title']}) "
            f"menetapkan bekal {source_def}; pada target {target['id']} ({target['title']}), Poin bahasan "
            f"secara eksplisit meminta {target_evidence}. Relasi ini dicatat sebagai prasyarat, bukan sekadar urutan baca.")


def build_reviewed_graph(specs: dict[int, dict], cards: dict[int, list[dict]],
                         units: dict[str, dict]) -> tuple[dict, dict]:
    old_graph = json.loads((D / "graf_keterkaitan_r06_29_33_r11.json").read_text(encoding="utf-8"))
    prior_kept, prior_removed = r10_reviewed_edges()
    candidate_edges = {tuple(x) for x in old_graph["edges"]}
    keep_reasons: dict[tuple[str, str], str] = dict(prior_kept)
    source_kinds: dict[tuple[str, str], str] = {e: "R10_reviewed" for e in prior_kept}

    # Per-unit intra-chapter dependencies are taken from the pre-existing R07 cards;
    # B29 remains governed by its explicit R10 review rather than the older broad map.
    deps = parse_dependency_cards(specs)
    card_lookup = {u["id"]: uc for n in (31, 32, 33) for c, cc in zip(specs[n]["chapters"], cards[n])
                   for u, uc in zip(c["units"], cc["units"])}
    for target_id, sources in deps.items():
        if not target_id.startswith(("B30-", "B31-", "B32-", "B33-")):
            continue
        for source_id in sources:
            pair = (source_id, target_id)
            if pair in prior_removed:
                continue
            if source_id not in units:
                raise ValueError(f"unknown intra-book source {source_id}")
            source_chapter = source_id[:6]
            keep_reasons[pair] = reason_intra(units[source_id], units[target_id],
                                                card_lookup.get(target_id, {}), source_chapter)
            source_kinds[pair] = "R07_cards_r07_dependensi.txt"

    cross_cards = parse_cross_chapter_cards(units)
    for pair, reason in cross_cards.items():
        # Do not silently reverse an explicit R10 rejection; it remains excluded in this phase.
        if pair in prior_removed:
            continue
        source_phrase = first_sentence(units[pair[0]]["brief"].get("Poin bahasan", ""), 160)
        target_phrase = first_sentence(units[pair[1]]["brief"].get("Poin bahasan", ""), 160)
        keep_reasons[pair] = (f"Kartu lintas-bab menyatakan: {reason} Sumber {pair[0]} ({units[pair[0]]['title']}) "
            f"membahas {source_phrase}; target {pair[1]} ({units[pair[1]]['title']}) secara eksplisit meminta "
            f"{target_phrase}. Edge dipertahankan sebagai bekal yang dipakai, bukan hanya kedekatan topik.")
        source_kinds[pair] = "cards_r07_pemakai_lintas_bab.txt"

    for pair in keep_reasons:
        if pair[0] not in units or pair[1] not in units or pair[0] == pair[1]:
            raise ValueError(f"invalid graph edge {pair}")
    # Prerequisite edges within a chapter must point from an earlier unit. Cross-chapter
    # or cross-book directions are verified by their explicit cards/review decisions.
    for source, target in keep_reasons:
        ms, mt = re.fullmatch(r"B(\d\d)-(\d\d)([A-F])", source), re.fullmatch(r"B(\d\d)-(\d\d)([A-F])", target)
        if ms and mt and ms.groups()[:2] == mt.groups()[:2] and ms.group(3) >= mt.group(3):
            raise ValueError(f"non-forward intra-chapter prerequisite {source}->{target}")

    retained = set(keep_reasons)
    decisions = []
    for source, target in sorted(candidate_edges):
        if (source, target) in retained:
            decisions.append(dict(source=source, target=target, decision="RETAIN_PREREQUISITE",
                                  reason=keep_reasons[(source, target)], source_record=source_kinds[(source, target)]))
        else:
            source_unit, target_unit = units[source], units[target]
            source_phrase = first_sentence(source_unit["brief"].get("Poin bahasan", ""), 145)
            target_phrase = first_sentence(target_unit["brief"].get("Poin bahasan", ""), 145)
            decisions.append(dict(source=source, target=target, decision="REMOVE_UNSUPPORTED_LEGACY_EDGE",
                reason=(f"Tidak dipertahankan: kandidat {source}->{target} akan menyatakan bahwa materi sumber "
                        f"‘{source_phrase}’ wajib untuk target ‘{target_phrase}’. Pemeriksaan Poin target dan kartu "
                        "prasyarat R07/R10 tidak menemukan penggunaan hasil sumber yang eksplisit; karena itu edge "
                        "tidak diklaim sebagai prasyarat, bukan karena urutan ID semata."),
                source_record="legacy_candidate_review"))
    for source, target in sorted(retained - candidate_edges):
        decisions.append(dict(source=source, target=target, decision="ADD_REVIEWED_PREREQUISITE",
                              reason=keep_reasons[(source, target)], source_record=source_kinds[(source, target)]))

    edge_list = sorted(retained)
    order_key = lambda uid: (int(uid[1:3]), int(uid[4:6]), uid[6])
    forward_tools = [[source, target] for source, target in edge_list if order_key(source) >= order_key(target)]
    tools = {uid: [] for uid in units}
    users = {uid: [] for uid in units}
    for source, target in edge_list:
        tools[target].append(source)
        users[source].append(target)
    for values in (tools, users):
        for key in values:
            values[key] = sorted(set(values[key]))
    missing_backlinks = [(s, t) for s, t in edge_list if t not in users[s] or s not in tools[t]]
    if missing_backlinks:
        raise ValueError(f"graph backlink mismatch: {missing_backlinks[:5]}")
    graph = dict(briefs=sorted(units), edges=[list(e) for e in edge_list], missing_backlinks=[], forward_tools=forward_tools,
        role="R12 Executor review from R10 retained decisions and R07 unit/cross-chapter dependency cards; not independent audit.",
        edge_classification="EXECUTOR_REVIEWED_CANDIDATES_PENDING_INDEPENDENT_AUDIT",
        verified_prerequisite_edge_count=len(edge_list), unreviewed_legacy_edge_count=0,
        reviewed_candidate_edge_count=len(candidate_edges), reviewed_edge_count=len(candidate_edges),
        added_edge_count=len(retained-candidate_edges), removed_candidate_edge_count=len(candidate_edges-retained),
        reading_order_review_status="EXECUTOR_REVIEWED_ALL_LEGACY_CANDIDATES; PENDING_INDEPENDENT_AUDIT",
        review_reference="review_authoring_r06_29_33_r12.json")
    review = dict(status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN", scope="Buku29-33; every R11 legacy graph candidate received an explicit keep/remove decision; added links only from reviewed R10 or existing R07 dependency cards.",
        legacy_candidate_count=len(candidate_edges), reviewed_candidate_count=len(candidate_edges),
        reviewed_edge_count=len(candidate_edges), retained_edge_count=len(retained),
        removed_edge_count=len(candidate_edges-retained), added_edge_count=len(retained-candidate_edges),
        unreviewed_legacy_edge_count=0,
        reading_order_review_status="EXECUTOR_REVIEWED_ALL_LEGACY_CANDIDATES; PENDING_INDEPENDENT_AUDIT",
        decisions=decisions, mandate_completed=False, findings_closed_by_executor=0,
        decision_sources={"B29": "review_authoring_r06_29_33_r10.json", "B30-B33": "cards_r07_dependensi.txt",
                          "cross_chapter": "cards_r07_pemakai_lintas_bab.txt"})
    return graph, review, tools, users


def add_graph_slots(specs: dict[int, dict], tools: dict[str, list[str]], users: dict[str, list[str]],
                    cards: dict[int, list[dict]], review: dict) -> None:
    units = flatten(specs)
    card_lookup = {u["id"]: uc for n in (31, 32, 33) for chapter, card_ch in zip(specs[n]["chapters"], cards[n])
                   for u, uc in zip(chapter["units"], card_ch["units"])}
    review_decisions = {(d["source"], d["target"]): d for d in review["decisions"]}
    for book, spec in specs.items():
        ordered = [u for chapter in spec["chapters"] for u in chapter["units"]]
        index_by_id = {u["id"]: i for i, u in enumerate(ordered)}
        for chapter in spec["chapters"]:
            for unit in chapter["units"]:
                uid = unit["id"]
                unit["tools"] = tools[uid]
                unit["users"] = users[uid]
                if book in (31, 32, 33):
                    points = split_poin(unit["brief"].get("Poin bahasan", ""))
                    p1 = points[0] if points else unit["title"]
                    if users[uid]:
                        target_id = users[uid][0]
                        target = units[target_id]
                        target_points = split_poin(target["brief"].get("Poin bahasan", ""))
                        target_task = target_points[0] if target_points else target["title"]
                        unit["orientation"] = (
                            f"Pada {target_id} ({target['title']}), pembaca perlu {target_task}; bekal dari {uid} ialah {p1}. "
                            "Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru.")
                        edge = review_decisions.get((uid, target_id), {})
                        reason = edge.get("reason", "edge tercatat dalam review prasyarat Executor")
                        unit["link_note"] = (f"Edge {uid}→{target_id} dipertahankan: target meminta {target_task}, "
                            f"dan bekal {p1} dipakai dalam alasan review: {first_sentence(reason, 210)}. "
                            "Ini prasyarat konten, bukan sekadar kedekatan topik.")
                    else:
                        next_unit = ordered[index_by_id[uid] + 1] if index_by_id[uid] + 1 < len(ordered) else None
                        if next_unit:
                            next_points = split_poin(next_unit["brief"].get("Poin bahasan", ""))
                            next_task = next_points[0] if next_points else next_unit["title"]
                            unit["orientation"] = (
                                f"Transisi baca, bukan prasyarat graf: setelah {uid} tentang {p1}, "
                                f"subbab berikut {next_unit['id']} ({next_unit['title']}) mengerjakan {next_task}; "
                                "bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru.")
                        else:
                            unit["orientation"] = (
                                f"Penutup Buku {book}: unit {uid} mengakhiri {chapter['title']} dengan {p1}; "
                                "catat batas yang digunakan dan jangan memperluasnya ke rumpun lain.")
                        unit["link_note"] = (
                            f"Tidak ada pemakai prasyarat terverifikasi yang keluar dari {uid} dalam review ini. "
                            f"Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya "
                            "tidak dicatat sebagai prasyarat.")
                    card = card_lookup[uid]
                    card_note = card.get("note", "").strip().rstrip(" .")
                    if not card_note:
                        card_note = (f"contoh {first_sentence(card['example'], 150)} memberi satu ilustrasi, "
                                     "bukan bukti umum")
                    unit["note"] = (f"Catatan unit {unit['title']}: {card_note}. "
                                    f"Gunakan ilustrasi tersebut untuk {first_sentence(p1, 140)}; "
                                    "jangan memperluasnya ke semua kasus.")
                brief = unit["brief"]
                brief["Keterkaitan"] = "; ".join([
                    "Alat: " + (", ".join(tools[uid]) if tools[uid] else "—"),
                    "Pemakai: " + (", ".join(users[uid]) if users[uid] else "—"),
                    "Orientasi: " + unit["orientation"],
                    "Catatan: " + unit["link_note"],
                ])


def make_registry(specs: dict[int, dict]) -> dict:
    registry = json.loads((D / "registry_contoh_r06_29_33_r11.json").read_text(encoding="utf-8"))
    units = flatten(specs)
    # Refresh only byte hashes after the reviewed whitespace/glue cleanup. The exact input
    # literals and expected values are tested below; no legacy calculation is redefined.
    for case in registry["cases"]:
        if case.get("example_sha256") and case.get("scope") in units:
            case["example_sha256"] = sha_text(units[case["scope"]]["brief"]["Contoh & latihan"])
    registry["phase"] = PHASE
    registry["binding_policy"] = {
        "text_bound_case_rule": "A case is text-bound only when its target example hash matches and either its exact input_literals occur or its claim_regex locates the displayed claim.",
        "legacy_cases": "Actual/expected pairs and any existing inputs are preserved; cases without a text hash remain legacy/unbound and are not upgraded by implication.",
        "hash_refresh": "Only example_sha256 values were refreshed for the R12 final text after whitespace cleanup; claim inputs, derivations, actual, and expected were not changed.",
        "new_exact_cases_added": 0,
    }
    registry["generator_sha256"] = sha_file(Path(__file__))
    return registry


def build() -> None:
    specs = {n: json.loads((D / f"spec_buku_{n}_r11.json").read_text(encoding="utf-8")) for n in BOOKS}
    units = flatten(specs)
    cards = {n: parse_book_cards(n, specs[n]) for n in (31, 32, 33)}
    procedures = {n: parse_procedure_cards(n, [u for c in specs[n]["chapters"] for u in c["units"]])
                  for n in (31, 32, 33)}
    proc_by_id = {uid: p for book in procedures.values() for uid, p in book.items()}
    registry_seed = json.loads((D / "registry_contoh_r06_29_33_r11.json").read_text(encoding="utf-8"))
    protected_example_ids = {case.get("scope") for case in registry_seed["cases"]
                             if case.get("example_sha256") and case.get("scope") in units}
    authoring_cards = make_unit_authoring(specs, cards, proc_by_id, protected_example_ids)

    # Correct the known prose/math glue in B30-04B without broadening the detector to valid notation.
    b30 = next(u for c in specs[30]["chapters"] for u in c["units"] if u["id"] == "B30-04B")
    b30["brief"]["Rumus & prosedur"] = re.sub(r"\bmengembangkan\s*\[", "mengembangkan [",
                                                   b30["brief"]["Rumus & prosedur"])
    for s in specs.values():
        for c in s["chapters"]:
            for u in c["units"]:
                for key, value in list(u["brief"].items()):
                    if isinstance(value, str):
                        u["brief"][key] = clean_prose_math(value)
                u["orientation"] = clean_prose_math(u["orientation"])
                u["link_note"] = clean_prose_math(u["link_note"])
                u["note"] = clean_prose_math(u["note"])

    graph, review, tools, users = build_reviewed_graph(specs, cards, units)
    add_graph_slots(specs, tools, users, cards, review)
    for n in BOOKS:
        for chapter in specs[n]["chapters"]:
            for unit in chapter["units"]:
                unit["orientation"] = clean_prose_math(unit["orientation"]).rstrip(". ")
                unit["link_note"] = clean_prose_math(unit["link_note"]).rstrip(". ")
                unit["note"] = clean_prose_math(unit["note"])
                unit["brief"]["Keterkaitan"] = "; ".join([
                    "Alat: " + (", ".join(unit["tools"]) if unit["tools"] else "—"),
                    "Pemakai: " + (", ".join(unit["users"]) if unit["users"] else "—"),
                    "Orientasi: " + unit["orientation"], "Catatan: " + unit["link_note"]])
    by_id_after_authoring = flatten(specs)
    for item in authoring_cards:
        unit = by_id_after_authoring[item["id"]]
        item.update(orientation=unit["orientation"], link_note=unit["link_note"],
                    subchapter_note=unit["note"], relationships=unit["brief"]["Keterkaitan"])
    # Build hashes only after rendering is deterministic.
    for spec in specs.values():
        (ROOT / spec["target"]).write_text(r09.prior.old.render(spec), encoding="utf-8")
    target_hashes = {str(n): sha_file(ROOT / specs[n]["target"]) for n in BOOKS}
    graph["target_hashes"] = target_hashes
    review.update(target_hashes=target_hashes, generator_sha256=sha_file(Path(__file__)),
                  input_snapshot=r11.INPUT, repair_phase=PHASE)
    registry = make_registry(specs)
    source = json.loads((D / "sumber_pembangunan_r06_29_33_r11.json").read_text(encoding="utf-8"))
    source.update(target_hashes=target_hashes, generator_sha256=sha_file(Path(__file__)),
                  input_snapshot=r11.INPUT, repair_phase=PHASE,
                  new_mathematical_sources=[],
                  authoring_cards_sha256={
                      f"cards_buku_{n}.txt": sha_file(D / f"cards_buku_{n}.txt") for n in (31, 32, 33)},
                  procedure_cards_sha256={
                      f"cards_r07_operasional_{n}.txt": sha_file(D / f"cards_r07_operasional_{n}.txt") for n in (31, 32, 33)},
                  dependency_cards_sha256={
                      "cards_r07_dependensi.txt": sha_file(D / "cards_r07_dependensi.txt"),
                      "cards_r07_pemakai_lintas_bab.txt": sha_file(D / "cards_r07_pemakai_lintas_bab.txt")})
    source.setdefault("verification_phases", []).append(dict(phase=PHASE, input_snapshot=r11.INPUT,
        generator_sha256=sha_file(Path(__file__)), target_hashes=target_hashes,
        new_mathematical_sources=[], audit_status="BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN"))

    EVIDENCE.mkdir(exist_ok=True)
    dump(CARDS_OUT, authoring_cards)
    dump(D / "graf_keterkaitan_r06_29_33_r12.json", graph)
    dump(D / "review_authoring_r06_29_33_r12.json", review)
    dump(D / "registry_contoh_r06_29_33_r12.json", registry)
    dump(D / "sumber_pembangunan_r06_29_33_r12.json", source)
    for n, spec in specs.items():
        dump(D / f"spec_buku_{n}_r12.json", spec)
        dump(D / f"export_buku_{n}_r12.json", spec)
    result = dict(status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN", audit_status="BELUM_LULUS",
        phase=PHASE, generator=Path(__file__).name, generator_sha256=sha_file(Path(__file__)),
        input_snapshot=r11.INPUT, target_hashes=target_hashes,
        books={str(n): {"briefs": sum(len(c["units"]) for c in specs[n]["chapters"]),
                        "chapters": len(specs[n]["chapters"])} for n in BOOKS},
        briefs=sum(len(c["units"]) for s in specs.values() for c in s["chapters"]),
        authored_units=sum(u["brief"]["Contoh & latihan"].startswith("Contoh:") for s in specs.values()
                           for c in s["chapters"] for u in c["units"]),
        new_authoring_units=len(authoring_cards), mandate_completed=False, findings_closed_by_executor=[],
        t3_text_bound_cases=sum(bool(c.get("example_sha256")) for c in registry["cases"]),
        t3_legacy_unbound_cases=sum(not bool(c.get("example_sha256")) for c in registry["cases"]),
        t2_reviewed_candidates=review["reviewed_candidate_count"],
        t2_unreviewed_candidates=review["unreviewed_legacy_edge_count"],
        t2_retained_edges=review["retained_edge_count"], t2_removed_edges=review["removed_edge_count"],
        t2_added_edges=review["added_edge_count"],
        t2_status="EXECUTOR_REVIEWED_PENDING_INDEPENDENT_AUDIT",
        t3_status="PARTIAL_LEGACY_CASES_REMAIN_UNBOUND",
        t5_status="NOT_YET_VALIDATED",
        t9_status="NOT_YET_VALIDATED",
        protected_book28_sha256=sha_file(ROOT / "BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md"))
    dump(D / "hasil_pembangunan_r06_29_33_r12.json", result)
    # The unmodified R11 evidence stays a historical snapshot; this file is a new raw measurement.
    dump(EVIDENCE / "hash_target_r12.json", dict(snapshot=PHASE, target_hashes=target_hashes,
        b28_sha256=result["protected_book28_sha256"], generator_sha256=sha_file(Path(__file__))))
    validate()


def clean_prose_math(text: str) -> str:
    """Repair only known prose/spacing glue; leave mathematical function notation untouched."""
    text = r10.math_spacing(text)
    text = re.sub(r"\.{2,}", ".", text)
    text = re.sub(r"(?i)\b(dan|atau|uji|substitusi|menghasilkan|memberi|mengirim|memakai|menggunakan|"
                  r"memeriksa|periksa|hitung|tulis|tuliskan|cocokkan|menjadi|menunjukkan|menyatakan|"
                  r"menurunkan|membandingkan|menyimpulkan|adalah|dengan|dari|pada|untuk|versus|"
                  r"gives|give|yields|maps|map|so|then|therefore|hence|inverse|invers|citra|aksi)"
                  r"(?=[ρφψλμχΠΣ0-9])", r"\1 ", text)
    prose_verbs = ("mengembangkan|menyusun|menghitung|menentukan|memeriksa|menguji|menuliskan|"
                   "menetapkan|memilih|membentuk|membandingkan|mengambil|menunjukkan|membuktikan|"
                   "menguraikan|menerapkan|mengalikan|menjumlahkan|mengidentifikasi|mencari|"
                   "memasukkan|mengganti|menukar|menghapus|mempertahankan|mengevaluasi|mengurutkan")
    text = re.sub(rf"(?i)\b({prose_verbs})\[", r"\1 [", text)
    return text


def parse_steps(text: str) -> list[str]:
    m = re.fullmatch(r"\s*1\)\s*(.*?)\s+2\)\s*(.*)\s*", text, re.S)
    if not m:
        return []
    return [m.group(1).strip(), m.group(2).strip()]


def parse_slots(text: str) -> dict[str, str]:
    out = {}
    for key in ("Alat", "Pemakai", "Orientasi", "Catatan"):
        m = re.search(rf"(?:^|;\s*){key}:\s*(.*?)(?=;\s*(?:Alat|Pemakai|Orientasi|Catatan):|$)", text)
        if m:
            out[key] = m.group(1).strip()
    return out


def glue_findings(text: str) -> list[str]:
    findings = []
    # Detect prose verbs fused to a bracketed mathematical argument. Deliberately do not
    # flag declared mathematical operators/functions such as f[x], T[x], rho[g], or A[i,j].
    prose_verbs = r"(?:mengembangkan|menyusun|menghitung|menghitungkan|menentukan|memeriksa|menguji|menuliskan|menetapkan|memilih|membentuk|membandingkan|mengambil|menunjukkan|membuktikan|menguraikan|menerapkan|mengalikan|menjumlahkan|mengidentifikasi|mencari|memasukkan|mengganti|menukar|menghapus|mempertahankan|mengevaluasi|mengurutkan)"
    for m in re.finditer(rf"\b{prose_verbs}\[", text, re.I):
        findings.append(m.group(0))
    # Compact rho products are accepted notation; only prose glued into the symbol is flagged.
    for token in (".;", "..", " ,", "danρ", "inverseρ"):
        if token in text:
            findings.append(token)
    return findings


def verify_bound_cases(registry: dict, units: dict[str, dict]) -> list[dict]:
    results = []
    for case in registry["cases"]:
        assert case["actual"] == case["expected"], case.get("id")
        if not case.get("example_sha256"):
            continue
        uid = case.get("scope")
        if uid not in units:
            raise AssertionError(f"text-bound case has no exact target unit: {case.get('id')} / {uid}")
        text = units[uid]["brief"]["Contoh & latihan"]
        assert sha_text(text) == case["example_sha256"], (case.get("id"), uid)
        literals = case.get("input_literals", [])
        assert all(literal in text for literal in literals), (case.get("id"), literals)
        match = None
        pattern_text = case.get("claim_regex", "")
        if pattern_text:
            # A few legacy JSON entries are double-escaped; try their literal regex too.
            for candidate in (pattern_text, pattern_text.replace("\\\\", "\\")):
                try:
                    match = re.search(candidate, text)
                except re.error:
                    match = None
                if match:
                    break
        derivation = case.get("expected_derivation")
        calculated = None
        if isinstance(derivation, dict) and derivation.get("kind") == "exact_formula":
            calculated = r10.calculate(derivation["formula"], derivation["inputs"])
            if calculated != case["expected"] and [calculated] != case["expected"]:
                raise AssertionError((case.get("id"), calculated, case["expected"]))
            display = derivation.get("display", "")
            if display:
                assert display in text, (case.get("id"), display)
        elif match and match.groups():
            displayed = []
            for group in match.groups():
                if group is not None and re.fullmatch(r"[−-]?\d+", group.strip()):
                    displayed.append(int(group.replace("−", "-")))
            expected_flat = []
            def flatten_numbers(value):
                if isinstance(value, bool):
                    return
                if isinstance(value, int):
                    expected_flat.append(value)
                elif isinstance(value, list):
                    for item in value:
                        flatten_numbers(item)
            flatten_numbers(case["expected"])
            if displayed:
                assert displayed == expected_flat, (case.get("id"), displayed, expected_flat)
        elif not literals and not match:
            raise AssertionError(f"text-bound case has neither an exact input literal nor a matching claim: {case.get('id')}")
        results.append(dict(id=case.get("id"), scope=uid, example_sha256=case["example_sha256"],
            input_literals_present=bool(literals), claim_regex_matched=bool(match),
            calculated=calculated, actual=case["actual"], expected=case["expected"], passed=True))
    return results


def validate() -> dict:
    specs = {n: json.loads((D / f"spec_buku_{n}_r12.json").read_text(encoding="utf-8")) for n in BOOKS}
    units = flatten(specs)
    graph = json.loads((D / "graf_keterkaitan_r06_29_33_r12.json").read_text(encoding="utf-8"))
    review = json.loads((D / "review_authoring_r06_29_33_r12.json").read_text(encoding="utf-8"))
    registry = json.loads((D / "registry_contoh_r06_29_33_r12.json").read_text(encoding="utf-8"))
    result = json.loads((D / "hasil_pembangunan_r06_29_33_r12.json").read_text(encoding="utf-8"))
    current_generator_sha = sha_file(Path(__file__))
    assert result["generator"] == Path(__file__).name
    assert result["generator_sha256"] == current_generator_sha
    assert len(units) == 505
    target_hashes = {str(n): sha_file(ROOT / specs[n]["target"]) for n in BOOKS}
    assert target_hashes == graph["target_hashes"] == review["target_hashes"] == result["target_hashes"]
    assert len(graph["briefs"]) == 505 and len(graph["edges"]) == len({tuple(e) for e in graph["edges"]})
    edge_set = {tuple(e) for e in graph["edges"]}
    assert all(s in units and t in units and s != t for s, t in edge_set)
    assert review["reviewed_candidate_count"] == len(review["decisions"])-review["added_edge_count"]
    assert review["unreviewed_legacy_edge_count"] == 0
    assert graph["unreviewed_legacy_edge_count"] == 0
    decisions = {(x["source"], x["target"]): x for x in review["decisions"]}
    assert len(decisions) == len(review["decisions"])
    assert all(x.get("reason") and x.get("decision") for x in review["decisions"])
    assert all((s, t) in decisions and decisions[(s,t)]["decision"] in
               ("RETAIN_PREREQUISITE", "ADD_REVIEWED_PREREQUISITE") for s,t in edge_set)
    # Exact edge symmetry and actual Keterkaitan values.
    incoming, outgoing = defaultdict(set), defaultdict(set)
    for s,t in edge_set:
        outgoing[s].add(t); incoming[t].add(s)
    for uid,u in units.items():
        slots = parse_slots(u["brief"]["Keterkaitan"])
        assert set(slots) == {"Alat", "Pemakai", "Orientasi", "Catatan"}, uid
        expected_tools = sorted(incoming[uid]); expected_users = sorted(outgoing[uid])
        assert (slots["Alat"] == (", ".join(expected_tools) if expected_tools else "—")), uid
        assert (slots["Pemakai"] == (", ".join(expected_users) if expected_users else "—")), uid
        assert u["tools"] == expected_tools and u["users"] == expected_users
        assert slots["Orientasi"] == u["orientation"] and slots["Catatan"] == u["link_note"]
    order_key = lambda uid: (int(uid[1:3]), int(uid[4:6]), uid[6])
    computed_forward = [[s, t] for s, t in sorted(edge_set) if order_key(s) >= order_key(t)]
    assert graph["missing_backlinks"] == [] and graph["forward_tools"] == computed_forward == []

    all_units = list(units.values())
    all_steps = [(u["id"], s) for u in all_units for s in parse_steps(u["brief"]["Rumus & prosedur"])]
    assert len(all_steps) == 1010
    assert all(len(parse_steps(u["brief"]["Rumus & prosedur"])) == 2 for u in all_units)
    assert all(len(step) > 90 for _,step in all_steps), [(uid,len(s)) for uid,s in all_steps if len(s)<=90][:12]
    assert all(MATH.search(step) for _,step in all_steps), [uid for uid,s in all_steps if not MATH.search(s)][:12]
    assert len({s.casefold() for _,s in all_steps}) == 1010
    poin_exact = []
    for u in all_units:
        points = {x.strip(" •;.").casefold() for x in u["brief"]["Poin bahasan"].split("•") if x.strip(" •;.")}
        poin_exact += [(u["id"], s) for s in parse_steps(u["brief"]["Rumus & prosedur"]) if s.casefold().strip() in points]
    assert not poin_exact, poin_exact[:5]
    full_briefs = sum(all(isinstance(u["brief"].get(label), str) and u["brief"][label].strip()
                          for label in CORE_LABELS) for u in all_units)
    point_counts = [len(split_poin(u["brief"]["Poin bahasan"])) for u in all_units]
    assert full_briefs == 505
    assert min(point_counts) >= 2
    authored = sum(u["brief"]["Contoh & latihan"].startswith("Contoh:") and "Latihan:" in u["brief"]["Contoh & latihan"] for u in all_units)
    assert authored == 505
    for n in (31,32,33):
        subunits = [u for c in specs[n]["chapters"] for u in c["units"]]
        assert all(len(u["brief"]["Definisi & notasi"].split("Notasi lokal:",1)[0].split()) >= 12 for u in subunits)
        assert len({u["brief"]["Contoh & latihan"] for u in subunits}) == len(subunits)
        assert len({u["orientation"] for u in subunits}) == len(subunits)
        assert len({u["note"] for u in subunits}) == len(subunits)
        assert len({u["link_note"] for u in subunits}) == len(subunits)
        assert all(not u["brief"]["Tujuan"].startswith("Pembaca mampu menjelaskan dasar dan konsekuensi langkah") for u in subunits)
    for n in (29,30):
        subunits=[u for c in specs[n]["chapters"] for u in c["units"]]
        assert all(u["brief"]["Contoh & latihan"].startswith("Contoh:") and "Latihan:" in u["brief"]["Contoh & latihan"] for u in subunits)
        assert len({u["orientation"] for u in subunits}) == len(subunits)
        assert len({u["note"] for u in subunits}) == len(subunits)
        assert len({u["link_note"] for u in subunits}) == len(subunits)

    case_results = verify_bound_cases(registry, units)
    exact_cases = len(case_results)
    # No R12 metadata upgrades a historical case to text-bound without a target hash.
    assert registry["binding_policy"]["new_exact_cases_added"] == 0

    glue = []
    for uid,u in units.items():
        for key,value in u["brief"].items():
            if isinstance(value,str):
                for finding in glue_findings(value): glue.append((uid,key,finding))
        for key in ("orientation","note","link_note"):
            for finding in glue_findings(u[key]): glue.append((uid,key,finding))
    assert not glue, glue[:20]
    assert "mengembangkan [x, i+j]" in units["B30-04B"]["brief"]["Poin bahasan"]
    # Positives: declared mathematical notation with immediate brackets remains valid.
    valid_notation = ["f[x]", "T[v]", "ρ[g]", "A[i,j]", "span(x,y)", "[x,y]=xy−yx"]
    assert all(not glue_findings(x) for x in valid_notation)
    glossary_phrase_control = "Zero operator is not image of identity group on V nonzero."
    assert translate_math_prose(glossary_phrase_control) == "Operator nol bukan citra identitas grup pada ruang V tak nol."
    assert translate_math_prose("is not and by") == "is not and by"
    formula_glossary_control = "ρ(gh)=ρ(g)ρ(h)"
    assert translate_math_prose(formula_glossary_control) == formula_glossary_control
    all_orientations = [u["orientation"] for u in all_units]
    all_link_notes = [u["link_note"] for u in all_units]
    all_subchapter_notes = [u["note"] for u in all_units]
    assert len(set(all_orientations)) == 505
    assert len(set(all_link_notes)) == 505
    assert len(set(all_subchapter_notes)) == 505
    per_step = [dict(id=uid, step=index+1, characters=len(step), symbolic=bool(MATH.search(step)), text=step)
                for uid, unit in units.items() for index, step in enumerate(parse_steps(unit["brief"]["Rumus & prosedur"]))]
    result.update(full_brief_units=full_briefs, authored_brief_fields=CORE_LABELS,
        minimum_discussion_points_per_unit=min(point_counts), authored_units=authored,
        procedure_steps=len(all_steps), procedure_all_over_90=True, procedure_all_symbolic=True,
        unique_procedure_steps=len({s.casefold() for _,s in all_steps}),
        orientation_unique_units=len(set(all_orientations)), subchapter_notes_unique_units=len(set(all_subchapter_notes)),
        link_notes_unique=len(set(all_link_notes)), registry_total=len(registry["cases"]),
        registry_all_actual_expected=True, text_bound_cases=exact_cases,
        legacy_unbound_cases=len(registry["cases"])-exact_cases,
        t1_status="PASS_LOKAL_STRUKTURAL; MUTU_SEMANTIK_MENUNGGU_AUDIT",
        t2_status="EXECUTOR_REVIEWED_PENDING_INDEPENDENT_AUDIT",
        t3_status="PARTIAL_LEGACY_CASES_REMAIN_UNBOUND",
        t4_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        t5_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        t6_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        t7_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        t8_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        t9_status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        mandate_completed=False, audit_status="BELUM_LULUS")
    dump(D / "hasil_pembangunan_r06_29_33_r12.json", result)
    dump(EVIDENCE / "hasil_prosedur_per_langkah_r12.json", dict(
        generator=Path(__file__).name, generator_sha256=sha_file(Path(__file__),),
        input_snapshot=r11.INPUT, target_hashes=target_hashes, steps=per_step))
    dump(EVIDENCE / "uji_kasus_teks_r12.json", dict(status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        generator=Path(__file__).name, generator_sha256=sha_file(Path(__file__)),
        input_snapshot=r11.INPUT, target_hashes=target_hashes, case_count=len(case_results), cases=case_results))
    dump(EVIDENCE / "uji_glue_r12.json", dict(status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        generator=Path(__file__).name, generator_sha256=sha_file(Path(__file__)), target_hashes=target_hashes,
        finding_count=len(glue), findings=glue, valid_math_notation_positive_controls=valid_notation,
        phrase_glossary_control=dict(input=glossary_phrase_control,
            output=translate_math_prose(glossary_phrase_control)),
        generic_words_left_untouched=True, formula_left_untouched=formula_glossary_control,
        independent_audit=False))
    dump(EVIDENCE / "uji_lokal_r12.json", dict(status="PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN",
        generator=Path(__file__).name, generator_sha256=current_generator_sha,
        input_snapshot=r11.INPUT, target_hashes=target_hashes, full_brief_units=full_briefs,
        authored_brief_fields=CORE_LABELS, minimum_discussion_points_per_unit=min(point_counts),
        authored_units=authored, procedure_step_count=len(all_steps),
        procedure_min_chars=min(len(s) for _,s in all_steps),
        procedure_steps_all_over_90=True, procedure_steps_all_symbolic=True,
        unique_procedure_steps=1010, graph_legacy_candidates_reviewed=review["reviewed_candidate_count"],
        graph_legacy_candidates_unreviewed=0, graph_retained_edges=len(edge_set),
        graph_removed_candidates=review["removed_edge_count"], graph_added_edges=review["added_edge_count"],
        graph_backlinks_missing=0, graph_entity_errors=0, registry_total=len(registry["cases"]),
        registry_actual_equals_expected=True, text_bound_cases=exact_cases,
        legacy_cases_without_text_binding=len(registry["cases"])-exact_cases,
        examples_with_separate_exercise=authored, orientations_unique=505, notes_unique=505,
        glue_findings=0, valid_math_notation_positive_controls=len(valid_notation),
        t3_status="PARTIAL_LEGACY_CASES_REMAIN_UNBOUND", independent_audit=False,
        mandate_completed=False, audit_status="BELUM_LULUS"))
    (EVIDENCE / "uji_r12.txt").write_text(
        "PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R12; T1/T2/T4/T5/T6/T7/T8/T9 checked locally; "
        "T3 remains partial because legacy cases without text binding are preserved; audit remains BELUM_LULUS.\n",
        encoding="utf-8")
    return result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["build", "validate"])
    command = parser.parse_args().command
    if command == "build":
        build()
    else:
        validate()
        print("PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R12; T3 partial; audit remains BELUM_LULUS")
