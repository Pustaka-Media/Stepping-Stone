"""Validasi bekal R07/contoh toy eksak, BUKAN audit atau uji keamanan kriptografi."""
import hashlib
import json
import re
import subprocess
from fractions import Fraction as F
from itertools import product
from pathlib import Path

W = Path(__file__).resolve().parent
ROOT = W.parents[2]
D = W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI'


def main():
    ledger = json.loads((D/'sumber_riset_r07.json').read_text())['sumber']
    source_ids = {s['id'] for s in ledger}
    assert len(source_ids) == len(ledger) == 13
    for s in ledger:
        assert re.fullmatch('[0-9a-f]{40}', s['commit_sumber'])
        assert re.fullmatch('[0-9a-f]{64}', s['sha256'])
        assert '/blob/'+s['commit_sumber']+'/' in s['url']
        assert s['bagian_dibaca'].strip()
    ids, hashes = [], {}
    for n in range(34, 39):
        o = json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
        assert o['buku'] == n and o['izin_membangun'] is False
        raw = (ROOT/o['target']).read_bytes()
        assert raw == subprocess.check_output(['git', 'show', 'HEAD:'+o['target']], cwd=ROOT)
        assert hashlib.sha256(raw).hexdigest() == o['sha_target_sebelum']
        assert o['judul_asli'] in raw.decode() and o['batas_asli'] in raw.decode()
        hashes[str(n)] = o['sha_target_sebelum']
        md = (D/f'catatan_riset_buku_{n}.md').read_text()
        assert len(o['topik']) == 3
        for t in o['topik']:
            ids.append(t['id'])
            assert t['sumber'] and set(t['sumber']) <= source_ids
            assert t['id'] in md and all(s in md for s in t['sumber'])
            for key in ['topik', 'alasan_layak', 'fakta_metode_inti', 'syarat_batas', 'ide_contoh_lokal', 'miskonsepsi', 'keterkaitan_dan_pemilik']:
                assert t[key].strip() and t[key] in md
    assert len(ids) == len(set(ids)) == 15
    checks = []

    def ck(name, got, expected):
        assert got == expected, (name, got, expected)
        checks.append(dict(id=name, hasil=got, harapan=expected, status='PASS_CONTOH_TOY_BUKAN_UJI_KEAMANAN'))

    # Column j (1..7) of H is the binary encoding of j; bit j-1 is coordinate j.
    def syndrome(word):
        result = 0
        for j in range(1, 8):
            if word & (1 << (j-1)):
                result ^= j
        return result

    code = [w for w in range(128) if syndrome(w) == 0]
    distance = lambda a, b: (a ^ b).bit_count()
    ck('B34-kernel-cardinality', len(code), 16)
    ck('B34-min-distance', min(distance(a, b) for a in code for b in code if a != b), 3)
    ck('B34-all-single-bit-errors', all(syndrome(c ^ (1 << i)) == i+1 for c in code for i in range(7)), True)
    ck('B34-zero-syndrome-nonzero-error', [syndrome(7), distance(7, 0)], [0, 3])
    ck('B34-double-error-miscorrection', [syndrome(3), 3 ^ (1 << (syndrome(3)-1))], [3, 7])
    ck('B34-disjoint-balls-perfect', all(sum(distance(w, c) <= 1 for c in code) == 1 for w in range(128)), True)
    ck('B34-Hamming-packing', len(code)*(1+7), 128)

    def binary_mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            a <<= 1
            b >>= 1
        return result

    cyclic = [binary_mul(m, 0b1011) for m in range(16)]
    ck('B34-cyclic-code-size-distance', [len(set(cyclic)), min(w.bit_count() for w in cyclic if w)], [16, 3])
    ck('B34-cyclic-shift', all((((w << 1) & 127) | (w >> 6)) in cyclic for w in cyclic), True)
    # g * h = x^7+1 over F2, including a certificate of divisibility.
    ck('B34-generator-divides', binary_mul(0b1011, 0b10111), 0b10000001)
    ck('B35-inverse-exponent', pow(7, -1, 160), 23)
    ck('B35-all-residues-including-nonunits', all(pow(pow(m, 7, 187), 23, 187) == m for m in range(187)), True)
    ck('B35-textbook-multiplicativity', [pow(5, 7, 187), pow(2, 7, 187), pow(10, 7, 187), pow(5, 7, 187)*pow(2, 7, 187) % 187], [146, 128, 175, 175])

    p, a, b = 17, 2, 2
    O = None

    def on_curve(P):
        return P is O or (P[1]**2-P[0]**3-a*P[0]-b) % p == 0

    def add(P, Q):
        if P is O:
            return Q
        if Q is O:
            return P
        x, y = P
        u, v = Q
        if x == u and (y+v) % p == 0:
            return O
        slope = ((3*x*x+a)*pow(2*y, -1, p) if P == Q else (v-y)*pow(u-x, -1, p)) % p
        xx = (slope*slope-x-u) % p
        return (xx, (slope*(x-xx)-y) % p)

    def mul(k, P):
        R = O
        for _ in range(k):
            R = add(R, P)
        return R

    points = [O]+[(x, y) for x, y in product(range(p), repeat=2) if on_curve((x, y))]
    G = (5, 1)
    ck('B36-nonsingular-cardinality', [(4*a**3+27*b*b) % p, len(points)], [4, 19])
    ck('B36-small-multiples', [list(mul(2, G)), list(mul(3, G))], [[6, 3], [10, 6]])
    ck('B36-order-G', next(i for i in range(1, 20) if mul(i, G) is O), 19)
    ck('B36-finite-closure', all(add(P, Q) in points for P, Q in product(points, repeat=2)), True)
    ck('B36-finite-associativity-only', all(add(add(P, Q), R) == add(P, add(Q, R)) for P, Q, R in product(points, repeat=3)), True)
    ck('B36-invalid-point', on_curve((0, 0)), False)
    ck('B36-ECDH', [list(mul(5, mul(7, G))), list(mul(7, mul(5, G)))], [[10, 11], [10, 11]])
    n, d, k, z1, z2 = 19, 7, 3, 4, 9
    r = mul(k, G)[0] % n
    s1, s2 = [(pow(k, -1, n)*(z+r*d)) % n for z in (z1, z2)]
    kk = (z1-z2)*pow(s1-s2, -1, n) % n
    dd = (s1*kk-z1)*pow(r, -1, n) % n
    ck('B36-local-nonce-model', [r, s1, s2, kk, dd], [10, 12, 1, 3, 7])
    Q = mul(d, G)
    ck('B36-local-signature-equations', [add(mul(z*pow(s, -1, n) % n, G), mul(r*pow(s, -1, n) % n, Q))[0] % n for z, s in [(z1, s1), (z2, s2)]], [r, r])
    A = [1, 2, 3]
    x = [1, 1, -1]
    ck('B37-SIS-toy', [sum(u*v for u, v in zip(A, x)) % 7, sum(u*u for u in x)], [0, 3])
    ck('B37-trivial-q-vector', [7*A[0] % 7, 7**2], [0, 49])
    rows = [[1, 2], [4, 1], [2, 3]]
    secret, noise = [3, 5], [1, -1, 0]
    noisy = [(sum(u*v for u, v in zip(row, secret))+err) % 17 for row, err in zip(rows, noise)]
    det_inv = pow(1*1-2*4, -1, 17)
    exact = [(noisy[0]-2*noisy[1])*det_inv % 17, (noisy[1]-4*noisy[0])*det_inv % 17]
    ck('B37-LWE-noisy-samples', noisy, [14, 16, 4])
    ck('B37-LWE-noiseless-fit-fails', [exact, sum(u*v for u, v in zip(rows[2], exact)) % 17], [[5, 13], 15])

    # Exact univariate arithmetic over Q, coefficients ascending by exponent.
    def trim(f):
        f = list(map(F, f))
        while f and f[-1] == 0:
            f.pop()
        return f

    def divide(f, g):
        f, g = trim(f), trim(g)
        assert g
        q = [F(0)]*max(0, len(f)-len(g)+1)
        while f and len(f) >= len(g):
            i, c = len(f)-len(g), f[-1]/g[-1]
            q[i] += c
            for j, gg in enumerate(g):
                f[i+j] -= c*gg
            f = trim(f)
        return trim(q), f

    f, g = [1, -2, 0, 1], [-1, 0, 1]
    ck('B38-first-division', divide(f, g), ([F(0), F(1)], [F(1), F(-1)]))
    u, v = trim(f), trim(g)
    while v:
        u, v = v, divide(u, v)[1]
    ck('B38-monic-gcd', [c/u[-1] for c in u], [F(-1), F(1)])
    ck('B38-field-division', divide([0, 1], [0, 2]), ([F(1, 2)], []))

    def pmul(f, g):
        h = [0]*(len(f)+len(g)-1)
        for i, x in enumerate(f):
            for j, y in enumerate(g):
                h[i+j] += x*y
        return h

    ck('B38-Q-factor-certificate', pmul(pmul([-1, 1], [1, 1]), [1, 0, 1]), [-1, 0, 0, 0, 1])
    ck('B38-F2-multiplicity', [c % 2 for c in pmul(pmul([1, 1], [1, 1]), pmul([1, 1], [1, 1]))], [1, 0, 0, 0, 1])
    # Multivariate lex x>y division. Each dict maps exponent pairs to exact coefficients.
    def clean(f):
        return {m: F(c) for m, c in f.items() if c}

    def normal_form(f, generators):
        f, remainder = clean(f), {}
        while f:
            m = max(f)
            c = f[m]
            for h in generators:
                lead = max(h)
                if all(a >= b for a, b in zip(m, lead)):
                    shift = tuple(a-b for a, b in zip(m, lead))
                    for e, value in h.items():
                        shifted = tuple(a+b for a, b in zip(e, shift))
                        f[shifted] = f.get(shifted, F(0))-c*value/h[lead]
                    f = clean(f)
                    break
            else:
                remainder[m] = c
                del f[m]
        return clean(remainder)

    original = [{(1, 1): F(1), (0, 0): F(-1)}, {(0, 2): F(1), (0, 0): F(-1)}]
    target = {(1, 0): F(1), (0, 1): F(-1)}
    gb = [target, original[1]]
    def shifted(poly, shift):
        return {tuple(a+b for a, b in zip(e, shift)): c for e, c in poly.items()}

    def difference(f, g):
        return clean({e: f.get(e, 0)-g.get(e, 0) for e in set(f) | set(g)})

    certificate = difference(shifted(original[0], (0, 1)), shifted(original[1], (1, 0)))
    ck('B38-original-S-polynomial-certificate', certificate == target, True)
    ck('B38-original-generators-reduce-by-GB', [not normal_form(f, gb) for f in original], [True, True])
    ck('B38-arbitrary-generators-nonzero-remainder', normal_form(target, original) == target, True)
    ck('B38-GB-membership-remainder', normal_form(target, gb), {})
    # S(g1,g2)=y^2*(x-y)-x*(y^2-1)=x-y^3.
    ck('B38-Buchberger-pair-example', normal_form({(1, 0): F(1), (0, 3): F(-1)}, gb), {})
    ck('B38-two-rational-solutions', [[xx, yy] for xx, yy in product([-1, 1], repeat=2) if xx*yy == 1 and yy*yy == 1], [[-1, -1], [1, 1]])
    assert not subprocess.check_output(['git', 'diff', '--name-only', 'HEAD', '--', 'BLUEPRINT_PRODUKSI_EBOOK'], cwd=ROOT).strip()
    result = dict(status='PASS_BEKAL_DAN_CONTOH_TOY_BUKAN_AUDIT_KEAMANAN', jumlah_buku=5, jumlah_topik=len(ids), jumlah_entri_sumber=len(ledger), jumlah_cek_lokal=len(checks), contoh=checks, sha_target_tetap=hashes, blueprint_tidak_diubah=True, izin_membangun=False, batas='Tidak mengeksekusi Sage/pyca/ML-KEM/KAT/estimator atau membuktikan keamanan produksi. Finite EC check bukan general associativity proof. Model signature lokal bukan verifikasi standar. OAEP/PSS/KDF/KEM diperiksa pada catatan sumber/role saja.')
    (D/'hasil_validasi_riset_r07.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, default=lambda x: str(x) if isinstance(x, F) else x)+'\n')
    print(result['status'], 'cek:', len(checks))


if __name__ == '__main__':
    main()
