"""Pemeriksaan mandiri R03: struktur, round-trip, regresi scope, contoh exact terpilih.
Tidak mengubah inventaris/status audit R02 atau milik Auditor.
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, gcd, lcm, comb
from pathlib import Path
import hashlib
import json
import re
import subprocess

from bangun_r03 import W, ROOT, D, BASELINE, LABELS, read_fields, check_spec, render, parse_target, dump


def main():
    specs = [read_fields(n) for n in range(12, 17)]
    summaries, cases = [], []

    def ck(name, got, expected, books):
        assert got == expected, (name, got, expected)
        cases.append(dict(id=name, buku=books, hasil=got, harapan=expected, status='PASS_CONTOH_TERPILIH'))

    for s in specs:
        n = s['number']; target = ROOT/s['target']; text = target.read_text()
        assert parse_target(text, s) == s
        assert json.loads((D/f'spec_buku_{n}.json').read_text()) == s
        assert json.loads((D/f'export_buku_{n}.json').read_text()) == s
        assert not re.search(r'^#{3,6} |^\s*\|.*\|\s*$', text, re.M)
        assert text.count('**Brief:**') == check_spec(s)
        assert text.count('**Catatan:**') == len(s['chapters'])+check_spec(s)
        original = subprocess.check_output(['git', 'show', BASELINE+':'+s['target']], cwd=ROOT)
        assert hashlib.sha256(original).hexdigest() == s['baseline_target_sha256']
        assert s['title'] in original.decode() and s['metadata']['batas_cakupan'] in original.decode()
        summaries.append(dict(buku=n, target=s['target'], bab=len(s['chapters']), distribusi_subbab=[len(c['subchapters']) for c in s['chapters']], brief=check_spec(s), sha256=hashlib.sha256(target.read_bytes()).hexdigest(), catatan_kosong=0, label_inti=LABELS, status='DIBANGUN_DICEK_LOKAL_MENUNGGU_AUDITOR'))
    assert len({s['bab'] for s in summaries}) > 1
    # Negative tests: validators must reject damaged content, never be loosened to pass it.
    mutants = []
    for name in ['hilang_label', 'sumber_tidak_ada', 'duplikat_tujuan', 'tanggal_target', 'batas_asli_hilang']:
        s = deepcopy(specs[0]); sub = s['chapters'][0]['subchapters'][0]
        if name == 'hilang_label':
            del sub['brief']['Tujuan']
        elif name == 'sumber_tidak_ada':
            s['chapters'][0]['sources'] = ['SUMBER_PALSU']
        elif name == 'duplikat_tujuan':
            s['chapters'][0]['subchapters'][1]['brief']['Tujuan'] = sub['brief']['Tujuan']
        elif name == 'tanggal_target':
            sub['note'] += ' 2026-10-20'
        else:
            s['metadata']['batas_cakupan'] = ''
        try:
            check_spec(s)
        except AssertionError:
            mutants.append(name)
        else:
            raise AssertionError('Mutant lolos: '+name)
    damaged = render(specs[0]).replace('</details>', '', 1)
    try:
        parse_target(damaged, specs[0])
    except AssertionError:
        mutants.append('nesting_rusak')
    else:
        raise AssertionError('Nesting rusak lolos')

    # Exact 2x2 arithmetic, noncommutative witnesses.
    def mm(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

    def inv(a):
        d = F(a[0][0]*a[1][1]-a[0][1]*a[1][0]); assert d
        return [[F(a[1][1])/d, -F(a[0][1])/d], [-F(a[1][0])/d, F(a[0][0])/d]]

    A = [[1, 1], [0, 1]]; B = [[1, 0], [1, 1]]
    ck('matriks-nonkomutatif', [mm(A, B), mm(B, A)], [[[2, 1], [1, 1]], [[1, 1], [1, 2]]], [12])
    ck('invers-produk-urutan', inv(mm(A, B)), mm(inv(B), inv(A)), [12])
    ck('invers-matriks-numerik', inv([[2, 1], [1, 1]]), [[1, -1], [-1, 2]], [12])
    ck('XA-equals-B', mm(mm(B, inv(A)), A), B, [12])
    ck('rata-rata-bukan-asosiatif', [F((F(0)+0)/2+4)/2, F(0+F((0+4), 2))/2], [F(2), F(1)], [12])

    # Finite groups represented by permutations of 0..n-1; compose right first.
    def mul(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def pinv(p):
        return tuple(p.index(i) for i in range(len(p)))

    def cyc(n, *cycles):
        p = list(range(n))
        for c in cycles:
            for a, b in zip(c, c[1:]+c[:1]):
                p[a-1] = b-1
        return tuple(p)

    def order(p):
        e = tuple(range(len(p))); q = e
        for k in range(1, factorial(len(p))+1):
            q = mul(q, p)
            if q == e:
                return k
        raise AssertionError('no period')

    def sign(p):
        return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

    def closure(gens, n):
        seen = {tuple(range(n))}; todo = list(seen)
        while todo:
            p = todo.pop()
            for q in gens:
                r = mul(p, q)
                if r not in seen:
                    seen.add(r); todo.append(r)
        return seen

    def conjugate(g, h):
        return mul(mul(g, h), pinv(g))

    def normal(H, G):
        return all(conjugate(g, h) in H for g in G for h in H)

    S3 = list(permutations(range(3))); e3 = tuple(range(3))
    t12 = cyc(3, (1, 2)); t13 = cyc(3, (1, 3)); t23 = cyc(3, (2, 3))
    H = closure([t12], 3)
    ck('S3-komposisi-dua-urutan', [mul(t12, t23), mul(t23, t12)], [cyc(3, (1, 2, 3)), cyc(3, (1, 3, 2))], [13])
    ck('S3-asosiatif-exhaustive', all(mul(mul(a, b), c) == mul(a, mul(b, c)) for a, b, c in product(S3, repeat=3)), True, [12, 13])
    left = {mul(t13, h) for h in H}; other = {mul(mul(t12, t13), h) for h in H}
    ck('koset-nonnormal-kegagalan-wakil', left == other, False, [14])
    ck('stabilizer-natural-S3', sum(p[0] == 0 for p in S3), 2, [15])
    ck('kernel-natural-S3', sum(all(p[i] == i for i in range(3)) for p in S3), 1, [15])
    ck('kelas-S3', sorted(len({conjugate(g, h) for g in S3}) for h in [e3, t12, cyc(3, (1, 2, 3))]), [1, 2, 3], [15])
    ck('pusat-S3', sum(all(mul(p, q) == mul(q, p) for q in S3) for p in S3), 1, [15])
    A3 = {p for p in S3 if sign(p) == 1}
    ck('normalitas-A3', [len(A3), normal(A3, S3), normal(H, S3)], [3, True, False], [14, 15])
    ck('normalizer-v-centralizer', [sum({conjugate(g, h) for h in A3} == A3 for g in S3), sum(all(mul(g, h) == mul(h, g) for h in A3) for g in S3)], [6, 3], [15])
    ck('commutator-generates-A3', closure([mul(mul(mul(a, b), pinv(a)), pinv(b)) for a, b in product(S3, repeat=2)], 3) == A3, True, [14])
    sigma = cyc(7, (1, 2, 3), (4, 5, 6, 7))
    ck('permutasi-orde-tanda', [order(sigma), sign(sigma), order(mul(sigma, sigma)), sign(mul(sigma, sigma))], [12, -1, 6, 1], [13])
    ck('cycle-power6', mul(cyc(6, (1, 2, 3, 4, 5, 6)), cyc(6, (1, 2, 3, 4, 5, 6))), cyc(6, (1, 3, 5), (2, 4, 6)), [13])
    ck('ekspansi-4cycle', mul(mul(cyc(4, (1, 4)), cyc(4, (1, 3))), cyc(4, (1, 2))), cyc(4, (1, 2, 3, 4)), [13])
    ck('double-transposition-3cycles', mul(cyc(4, (1, 3, 2)), cyc(4, (1, 3, 4))), cyc(4, (1, 2), (3, 4)), [16])
    S4 = list(permutations(range(4))); A4 = {p for p in S4 if sign(p) == 1}
    V4 = closure([cyc(4, (1, 2), (3, 4)), cyc(4, (1, 3), (2, 4))], 4)
    N = closure([cyc(4, (1, 2), (3, 4))], 4)
    ck('normalitas-tidak-transitif', [len(V4), normal(N, V4), normal(V4, A4), normal(N, A4)], [4, True, True, False], [14, 16])
    ck('orde-mungkin-S4', sorted({order(p) for p in S4}), [1, 2, 3, 4], [13])
    S5 = list(permutations(range(5))); A5 = {p for p in S5 if sign(p) == 1}
    classes = []; unseen = set(A5)
    while unseen:
        x = next(iter(unseen)); cls = {conjugate(g, x) for g in A5}
        classes.append(cls); unseen -= cls
    sizes = sorted(map(len, classes)); ck('kelas-A5', sizes, [1, 12, 12, 15, 20], [16])
    possible = sorted({1+sum(v for v, choose in zip(sizes[1:], mask) if choose) for mask in product([False, True], repeat=4) if 60 % (1+sum(v for v, choose in zip(sizes[1:], mask) if choose)) == 0})
    ck('A5-normal-union-size-divisors', possible, [1, 60], [16])
    ck('parity-hom-S4', all(sign(mul(a, b)) == sign(a)*sign(b) for a, b in product(S4, repeat=2)), True, [13, 14])

    def znorder(n, k):
        return next(j for j in range(1, n+1) if j*k % n == 0)

    ck('orde-gcd-grid', all(znorder(n, k) == n//gcd(n, k) for n in range(1, 31) for k in range(n)), True, [13])
    ck('generators-Z18', [k for k in range(18) if znorder(18, k) == 18], [1, 5, 7, 11, 13, 17], [13])
    ck('subgroup-Z12', sorted({4*k % 12 for k in range(12)}), [0, 4, 8], [12, 13])
    ck('kernel-Z12-Z4', [x for x in range(12) if x % 4 == 0], [0, 4, 8], [14])
    ck('kernel-image-doubling-Z12', [[x for x in range(12) if 2*x % 12 == 0], sorted({2*x % 12 for x in range(12)})], [[0, 6], [0, 2, 4, 6, 8, 10]], [14])
    ck('preimage-subgroup-doubling', [x for x in range(12) if 2*x % 12 in [0, 4, 8]], [0, 2, 4, 6, 8, 10], [14])
    ck('quotient-chain-Z24', [24//2, 6//2, 24//6], [12, 3, 4], [14])
    ck('second-isomorphism-Z12', [6//2, 12//4], [3, 3], [14])
    ck('hom-C6-C4', [k for k in range(4) if 6*k % 4 == 0], [0, 2], [14])
    ck('unit-U8', [a for a in range(8) if gcd(a, 8) == 1], [1, 3, 5, 7], [12])
    ck('unit-inverses', [3*5 % 7, 3*7 % 10], [1, 1], [12])
    ck('C12-primary-split', [9 % 12, 4 % 12, (9+4) % 12, znorder(12, 9), znorder(12, 4)], [9, 4, 1, 4, 3], [16])
    for factors, expected in [([8], 1), ([4, 2], 3), ([2, 2, 2], 7)]:
        elements = list(product(*[range(d) for d in factors]))
        exact2 = sum(all(2*a % d == 0 for a, d in zip(x, factors)) and any(x) for x in elements)
        ck('involuties-'+str(factors), exact2, expected, [16])
    ck('kernel-pj-C8C2', [sum(all(2**j*a % d == 0 for a, d in zip(x, [8, 2])) for x in product(range(8), range(2))) for j in [1, 2, 3]], [4, 8, 16], [16])
    ck('kernel3-distinguishes-order72', [sum(all(3*a % d == 0 for a, d in zip(x, ds)) for x in product(*[range(d) for d in ds])) for ds in [[6, 12], [2, 36]]], [9, 3], [16])
    ck('card-order72-types', 3*2, 6, [16])
    for size, prime, expected in [(20, 5, [1]), (12, 3, [1, 4]), (56, 7, [1, 8]), (30, 5, [1, 6]), (30, 3, [1, 10])]:
        m = size
        while m % prime == 0:
            m //= prime
        ck(f'Sylow-candidates-{size}-{prime}', [d for d in range(1, m+1) if m % d == 0 and d % prime == 1], expected, [16])
    ck('order56-count', 8*(7-1), 48, [16])
    ck('order30-overcount', [6*(5-1)+10*(3-1), 30-1], [44, 29], [16])

    def words(n, weight=None):
        return [w for w in product([0, 1], repeat=n) if weight is None or sum(w) == weight]

    def shift(w, r):
        return tuple(w[(i-r) % len(w)] for i in range(len(w)))

    def reversal(w, r):
        return tuple(w[(r-i) % len(w)] for i in range(len(w)))

    def word_orbits(n, reflect=False, weight=None):
        unseen = set(words(n, weight)); orbits = []
        while unseen:
            w = next(iter(unseen)); orb = {shift(w, r) for r in range(n)}
            if reflect:
                orb |= {reversal(w, r) for r in range(n)}
            unseen -= orb; orbits.append(orb)
        return orbits

    fixed6 = [sum(shift(w, r) == w for w in words(6)) for r in range(6)]
    ck('C6-fixed-counts', fixed6, [64, 2, 4, 8, 4, 2], [15])
    ck('C6-Burnside-enumeration', [sum(fixed6)//6, len(word_orbits(6))], [14, 14], [15])
    ck('C4-Burnside-enumeration', [sum(sum(shift(w, r) == w for w in words(4)) for r in range(4))//4, len(word_orbits(4))], [6, 6], [15])
    ck('C4-weight2', len(word_orbits(4, weight=2)), 2, [15])
    reflections = [sum(reversal(w, r) == w for w in words(6)) for r in range(6)]
    ck('reversal-fixed-counts', reflections, [16, 8, 16, 8, 16, 8], [15])
    ck('reversal-Burnside-enumeration', [(sum(fixed6)+sum(reflections))//12, len(word_orbits(6, reflect=True))], [13, 13], [15])
    ck('weight3-shift-and-reversal', [len(word_orbits(6, weight=3)), len(word_orbits(6, reflect=True, weight=3))], [4, 3], [15])
    ck('S3-tuple-orbit-patterns', len({tuple(tuple(w[i] == w[j] for j in range(3)) for i in range(3)) for w in product(range(3), repeat=3)}), 5, [15])
    # Test universal-looking source formulas on disjoint symbolic-label representatives.
    for n in [5, 6, 7]:
        sig = cyc(n, tuple(range(1, n+1)))
        t = cyc(n, (1, 2, 3))
        comm = mul(mul(mul(pinv(sig), t), sig), pinv(t))
        ck('An-long-cycle-source-formula-'+str(n), comm, cyc(n, (1, 3, n)), [16])
    def cycle_type(p):
        unseen = set(range(len(p))); sizes = []
        while unseen:
            i = next(iter(unseen)); orbit = set(); j = i
            while j not in orbit:
                orbit.add(j); j = p[j]
            unseen -= orbit; sizes.append(len(orbit))
        return tuple(sorted(sizes))

    counts4 = Counter(cycle_type(p) for p in S4)
    ck('S4-type-counts', [counts4[t] for t in [(1,1,1,1),(1,1,2),(2,2),(1,3),(4,)]], [1,6,3,8,6], [13])
    ck('S5-type-3-2', sum(cycle_type(p) == (2,3) for p in S5), 20, [13])
    ck('inverse-cycle4', pinv(cyc(4,(1,2,3,4))), cyc(4,(1,4,3,2)), [13])
    ck('adjacent-transposition-expansion', mul(mul(cyc(3,(1,2)),cyc(3,(2,3))),cyc(3,(1,2))),cyc(3,(1,3)), [13])
    ck('Z7-relative-generator', 3*5 % 7, 1, [13])
    ck('coprime-product-order', lcm(3,4), 12, [13])
    ck('noncoprime-product-order', lcm(4,6), 12, [13])
    ck('U5-powers2', sorted({pow(2,k,5) for k in range(4)}), [1,2,3,4], [12,14])
    ck('C4C4-filtration', [sum(all(2**j*a % 4 == 0 for a in x) for x in product(range(4),repeat=2)) for j in [1,2,3]], [4,16,16], [16])
    primary2 = [[8],[2,4],[2,2,2]]; primary3 = [[9],[3,3]]
    invariant_forms = []
    for aa,bb in product(primary2,primary3):
        k = max(len(aa),len(bb)); aa=[1]*(k-len(aa))+aa;bb=[1]*(k-len(bb))+bb
        invariant_forms.append([a*b for a,b in zip(aa,bb)])
    ck('all-invariant-types-order72', sorted(invariant_forms), [[2,2,18],[2,6,6],[2,36],[3,24],[6,12],[72]], [16])
    ck('Cauchy-S3-root-counts', [sum(order(p) in [1,prime] for p in S3) for prime in [2,3]], [4,3], [16])
    triples = [(a,b,c) for a,b,c in product(S3, repeat=3) if mul(mul(a,b),c)==e3]
    ck('Cauchy-tuple-rotation', [len(triples), all(mul(mul(b,c),a)==e3 for a,b,c in triples)], [36,True], [16])
    for size,prime in [(20,2),(72,2),(72,3)]:
        m=size;pp=1
        while m%prime==0:
            m//=prime;pp*=prime
        ck(f'Sylow-binomial-lemma-{size}-{prime}', comb(size,pp)%prime, m%prime, [16])
    # SL2(F2) acts on the three nonzero vectors: PSL2(2)=S3, so not simple.
    vectors=[(1,0),(0,1),(1,1)]
    matrices=[(a,b,c,d) for a,b,c,d in product(range(2),repeat=4) if (a*d-b*c)%2==1]
    images={tuple(vectors.index(((a*x+b*y)%2,(c*x+d*y)%2)) for x,y in vectors) for a,b,c,d in matrices}
    ck('PSL2-2-exception-via-three-vectors', [len(matrices),images==set(S3)], [6,True], [16])
    sig=cyc(6,(1,2,3),(4,5,6)); t=cyc(6,(1,2,4))
    comm=mul(mul(mul(pinv(sig),t),sig),pinv(t))
    ck('An-two-3cycles-source-formula',comm,cyc(6,(1,4,2,6,3)),[16])
    sig=cyc(5,(1,2),(3,4));t=cyc(5,(1,2,3))
    ck('An-double-transposition-source-formula',mul(mul(mul(pinv(sig),t),sig),pinv(t)),cyc(5,(1,3),(2,4)),[16])
    double=cyc(5,(1,3),(2,4));mu=cyc(5,(1,3,5))
    ck('An-fifth-label-source-formula',mul(mul(mul(pinv(mu),double),mu),double),cyc(5,(1,3,5)),[16])
    # Reference registry retains every example and numeric token, without claiming all proof text is machine verified.
    registry = []
    for s in specs:
        for i, c in enumerate(s['chapters'], 1):
            for j, sub in enumerate(c['subchapters']):
                registry.append(dict(lokasi=f'B{s["number"]}-{i:02}{chr(65+j)}', contoh=sub['brief']['Contoh & latihan'], token_angka=re.findall(r'[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+', sub['brief']['Contoh & latihan']), sumber=sub['research_ids'], status='KASUS_AUTHORING; lihat fixture exact terpilih per buku; bukan semua proof diperiksa mesin'))
    dump(D/'registry_contoh_r03.json', dict(contoh=registry, fixture=cases, batas='Registry lengkap lokasi/contoh/token; fixture menghitung contoh terpilih. Parameter atau indeks bukan klaim hasil perhitungan. Proof theorem umum dan seluruh bahasa naskah tetap tugas audit independen.'))
    # Protect all tracked files outside allowed five targets/Executor workspace against the build baseline.
    changed = subprocess.check_output(['git', 'diff', '--name-only', BASELINE], cwd=ROOT, text=True).splitlines()
    allowed = {s['target'] for s in specs}
    prefix = str(W.relative_to(ROOT))+'/'
    assert all(p in allowed or p.startswith(prefix) for p in changed), changed
    from regresi_target_r02 import audit_authorized
    assert all(audit_authorized(n) for n in range(7,12))
    status = dict(regresi_r02='PASS_07_11_TANPA_MENULIS_ULANG_INVENTARIS', status='PASS_PEMERIKSAAN_MANDIRI_BUKAN_AUDIT', buku=summaries, total_bab=sum(s['bab'] for s in summaries), total_brief=sum(s['brief'] for s in summaries), cek_contoh_terpilih=len(cases), cek_negatif_validator=mutants, label_dan_toggle='PASS_PARSER_ROUND_TRIP', target_di_luar_scope='TIDAK_DIUBAH', baseline_commit=BASELINE, batas='Belum diaudit independen; tidak mengesahkan seluruh proof matematika atau CFSG. Uji angka exact terpilih tercatat, bukan klaim setiap angka dalam seluruh teks dibuktikan otomatis.')
    dump(D/'hasil_pembangunan_r03.json', status)
    print(status['status'], 'Buku', len(summaries), 'Bab', status['total_bab'], 'Brief', status['total_brief'], 'cek', len(cases))


if __name__ == '__main__':
    main()
