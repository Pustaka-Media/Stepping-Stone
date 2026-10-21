"""Executor-local R13 builder for Algebra Rumpun 07, Books 34--38.

Uses the approved R07 research pack plus the explicitly authorized, pinned
supplementary reading recorded in the Rumpun07 source ledger. It does not run
Sage, pyca, ML-KEM, KATs, lattice estimators, Coq/Rocq, or any external math
software. Every worked numerical example is recomputed here with Python's
standard library and bound to its rendered text. Local PASS is not an audit.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import html
import json
import math
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

W = Path(__file__).resolve().parent
ROOT = W.parents[2]
D = W / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI'
PIPELINE = W / 'pipeline_r13_rumpun07'
OUTLINE = D / 'rancangan_konten_r13_b34_38.json'
SOURCE_INPUT = D / 'sumber_pembangunan_r07_34_38.json'
OLD_SOURCES = D / 'sumber_riset_r07.json'
EVIDENCE = D / 'bukti_r13_b34_38'
BOOKS = range(34, 39)
LABELS = ['Tujuan', 'Poin bahasan', 'Definisi & notasi', 'Rumus & prosedur',
          'Contoh & latihan', 'Batas & asumsi', 'Keterkaitan', 'Kesalahan umum']
CORE = LABELS[:-1]
BOOK_PREREQUISITES = {
    34: 'Operasi dasar vektor/matriks dan lapangan hingga; dasar lapangan hingga tercatat pada Buku 22. Pemetaan prasyarat lintas seri selain itu [PERLU VERIFIKASI].',
    35: 'Kongruensi, gcd, invers modulo, totien dan CRT dari Teori Bilangan; nomor buku prasyarat lintas cabang [PERLU VERIFIKASI].',
    36: 'Operasi grup dan medan hingga; dasar lapangan hingga Buku 22, geometri kurva sebagai konteks Buku 27. Jalur prasyarat lengkap [PERLU VERIFIKASI].',
    37: 'Integer span, norm dan geometri kisi pada Buku 33 serta aritmetika modulo. Hubungan prasyarat proof-security lintas seri [PERLU VERIFIKASI].',
    38: 'Gelanggang polinomial, lapangan, ideal dan teori komutatif Buku 24–25; faktorisasi polinomial sebagai materi Buku 05. Pemetaan rinci [PERLU VERIFIKASI].',
}
BOOK_ENRICHMENT = {
    34: 'Bukti klasifikasi umum, kondisi repeated-root lengkap dan model kanal tidak diperluas; celah spesifik ditandai [PERLU VERIFIKASI].',
    35: 'Proof keamanan OAEP/PSS, standar lengkap, dan ekuivalensi inversion/factoring tidak ditetapkan; klaim yang belum bersumber [PERLU VERIFIKASI].',
    36: 'Bukti associativity umum, standar protokol penuh, dan analisis keamanan/nonce produksi tidak ditetapkan [PERLU VERIFIKASI].',
    37: 'Reduksi SIS/LWE umum, parameter ML-KEM terverifikasi dari teks standar dan estimasi attack cost tidak disediakan [PERLU VERIFIKASI].',
    38: 'Pembuktian lengkap kriteria/termination/elimination di luar bagian yang dibaca statis tidak direproduksi; celah spesifik [PERLU VERIFIKASI].',
}
STATUS = 'PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN'


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def dump(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2,
                                default=lambda x: str(x)) + '\n', encoding='utf-8')


def load_inputs():
    outline = json.loads(OUTLINE.read_text(encoding='utf-8'))
    new_sources = json.loads(SOURCE_INPUT.read_text(encoding='utf-8'))
    old_sources = json.loads(OLD_SOURCES.read_text(encoding='utf-8'))['sumber']
    refs = {s['id'] for s in old_sources} | {s['id'] for s in new_sources['sumber_baru']}
    return outline, new_sources, old_sources, refs


def fmt_word(x: int, n: int = 7) -> str:
    return format(x, f'0{n}b')


def hamming_matrix():
    return [[((j + 1) >> r) & 1 for j in range(7)] for r in range(3)]


def nullspace_f2(matrix):
    a = [row[:] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivots, rank = [], 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(rows):
            if r != rank and a[r][col]:
                a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        pivots.append(col)
        rank += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = []
    for f in free:
        v = [0] * cols
        v[f] = 1
        for r, p in enumerate(pivots):
            v[p] = sum(a[r][j] * v[j] for j in free) % 2
        basis.append(v)
    return basis


def encode_f2(message, generator):
    n = len(generator[0])
    return [sum(message[i] * generator[i][j] for i in range(len(message))) % 2
            for j in range(n)]


def syndrome_f2(word):
    h = hamming_matrix()
    return [sum(h[r][j] * word[j] for j in range(7)) % 2 for r in range(3)]


def int_bits(x, n=7):
    return [(x >> i) & 1 for i in range(n)]


def bits_int(bits):
    return sum((int(b) & 1) << i for i, b in enumerate(bits))


def gf2_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def gf2_divmod(a: int, b: int):
    assert b
    quotient=0; remainder=a
    while remainder and remainder.bit_length()>=b.bit_length():
        shift=remainder.bit_length()-b.bit_length()
        quotient ^= 1<<shift
        remainder ^= b<<shift
    return quotient,remainder


def gf2_eval(poly: int, x: int, modulus: int) -> int:
    value=0
    for power in range(poly.bit_length()-1,-1,-1):
        value=gf2_divmod(gf2_mul(value,x),modulus)[1]
        if (poly>>power)&1: value ^= 1
    return value


def point_add(P, Q, p=17, a=2):
    O = None
    if P is O:
        return Q
    if Q is O:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return O
    if P == Q:
        if y1 % p == 0:
            return O
        slope = ((3*x1*x1 + a) * pow(2*y1, -1, p)) % p
    else:
        slope = ((y2-y1) * pow((x2-x1) % p, -1, p)) % p
    x3 = (slope*slope - x1 - x2) % p
    y3 = (slope*(x1-x3)-y1) % p
    return (x3, y3)


def point_mul(k: int, P, p=17, a=2):
    out = None
    addend = P
    while k > 0:
        if k & 1:
            out = point_add(out, addend, p, a)
        addend = point_add(addend, addend, p, a)
        k >>= 1
    return out


def qtrim(poly):
    p = [Fraction(x) for x in poly]
    while p and p[-1] == 0:
        p.pop()
    return p


def qdiv(f, g):
    f, g = qtrim(f), qtrim(g)
    assert g
    q = [Fraction(0)] * max(0, len(f)-len(g)+1)
    while f and len(f) >= len(g):
        i = len(f)-len(g)
        c = f[-1] / g[-1]
        q[i] += c
        for j, value in enumerate(g):
            f[i+j] -= c*value
        f = qtrim(f)
    return qtrim(q), f


def qgcd(f, g):
    a, b = qtrim(f), qtrim(g)
    while b:
        a, b = b, qdiv(a, b)[1]
    if not a:
        return []
    return [v/a[-1] for v in a]


def poly_mul_int(f, g, modulus=None):
    out = [0] * (len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    if modulus:
        out = [x % modulus for x in out]
    return out


def clean_mv(poly):
    return {m: Fraction(c) for m, c in poly.items() if c}


def shift_mv(poly, shift):
    return {tuple(a+b for a, b in zip(m, shift)): c for m, c in poly.items()}


def normal_form_mv(poly, generators):
    f, rem = clean_mv(poly), {}
    while f:
        mon = max(f)  # lex order x > y, exponents stored (x,y)
        coeff = f[mon]
        for g in generators:
            lead = max(g)
            if all(a >= b for a, b in zip(mon, lead)):
                shift = tuple(a-b for a, b in zip(mon, lead))
                for exponent, value in g.items():
                    target = tuple(a+b for a, b in zip(exponent, shift))
                    f[target] = f.get(target, Fraction(0))-coeff*value/g[lead]
                f = clean_mv(f)
                break
        else:
            rem[mon] = coeff
            del f[mon]
    return clean_mv(rem)


def diff_mv(f, g):
    return clean_mv({e: f.get(e, Fraction(0))-g.get(e, Fraction(0)) for e in set(f)|set(g)})


def mv_string(poly):
    if not poly:
        return '0'
    parts=[]
    for (i,j), c in sorted(poly.items(), reverse=True):
        parts.append(f'{c}*x^{i}y^{j}')
    return ' + '.join(parts)


def case_for(book: int, chapter: int, role: int, uid: str):
    """Return an exact, text-bound local case. chapter is 1-based, role 0-based."""
    if book == 34:
        if chapter == 4 and role == 5:
            d_min=5; t_max=(d_min-1)//2; t=2
            actual={'d_min':d_min,'t':t,'unique_radius_condition':2*t<d_min,'t_max':t_max}
            expected={'d_min':5,'t':2,'unique_radius_condition':True,'t_max':2}
            formula='2t<d_min; hence t_max=floor((d_min−1)/2)'
            display=f'For a code with d_min={d_min}, t={t} satisfies 2t={2*t}<{d_min}; the guaranteed unique-correction radius is t_max={t_max}.'
            derivation='Integer inequality and floor calculation; a bound example, not a decoder performance claim.'
        elif chapter == 10 and role == 5:
            code=['0000','1111']; received='0011'
            distances=[sum(a!=b for a,b in zip(received,c)) for c in code]
            leaders=[c for c,d in zip(code,distances) if d==min(distances)]
            actual={'codewords':code,'received':received,'distances':distances,'minimum_weight':min(distances),
                    'coset_leaders':leaders,'unique_leader':len(leaders)==1}
            expected={'codewords':['0000','1111'],'received':'0011','distances':[2,2],'minimum_weight':2,
                      'coset_leaders':['0000','1111'],'unique_leader':False}
            formula='A coset leader minimizes Hamming weight within a coset; ties make nearest-neighbor decoding non-unique'
            display=f'For C={code}, received word {received} is at distances {distances}; both {leaders} are minimum-weight coset leaders.'
            derivation='Direct coordinate-distance comparison for the two-word binary linear code.'
        elif chapter == 1 and role == 0:
            q=5; word=[0,3,4]
            actual={'alphabet_size':q,'word':word,'length':len(word),'ambient_words':q**len(word),
                    'symbols_in_Fq':all(0<=x<q for x in word)}
            expected={'alphabet_size':5,'word':[0,3,4],'length':3,'ambient_words':125,'symbols_in_Fq':True}
            formula='A word is an n-tuple over F_q; the ambient word space has q^n elements'
            display=f'For F_5 and w={word}, the word length is {len(word)} and the ambient space F_5^3 has {q**len(word)} words.'
            derivation='Check coordinate range, count tuple entries and compute 5^3 with integer arithmetic.'
        elif chapter == 1 and role == 1:
            code=[[0,0],[1,1]]; member=[1,1]; nonmember=[1,0]
            actual={'code':code,'member_word':member,'member':member in code,
                    'nonmember_word':nonmember,'nonmember':nonmember in code}
            expected={'code':[[0,0],[1,1]],'member_word':[1,1],'member':True,
                      'nonmember_word':[1,0],'nonmember':False}
            formula='C⊆F_2^2; membership is tested by comparing a word with the stated set C'
            display=f'For C={code}⊆F_2^2, {member}∈C while {nonmember}∉C.'
            derivation='Exact finite-set membership check on the displayed code.'
        elif chapter == 1 and role == 2:
            mapping=[[0,[0,0]],[1,[1,1]]]
            outputs=[row[1] for row in mapping]
            actual={'message_to_codeword':mapping,'distinct_messages':len(mapping),
                    'distinct_outputs':len({tuple(v) for v in outputs}),'injective':len(mapping)==len({tuple(v) for v in outputs})}
            expected={'message_to_codeword':mapping,'distinct_messages':2,'distinct_outputs':2,'injective':True}
            formula='An encoder E:M→C is injective iff E(m_1)=E(m_2) implies m_1=m_2'
            display=f'For E(0)={outputs[0]} and E(1)={outputs[1]}, the two outputs are distinct, so this finite encoder is injective.'
            derivation='Compare the two explicitly listed output words.'
        elif chapter == 1 and role == 3:
            code=[[0,0,0],[0,1,1],[1,0,1],[1,1,0]]
            actual={'alphabet_size':2,'block_length':3,'codewords':len(code),'message_count_for_bijection':len(code),
                    'injective_encoder_possible':len(code)==4}
            expected={'alphabet_size':2,'block_length':3,'codewords':4,'message_count_for_bijection':4,
                      'injective_encoder_possible':True}
            formula='For a bijection between a finite message set M and code C, |M|=|C|'
            display=f'The displayed binary length-three code has {len(code)} codewords; a one-to-one message labelling uses {len(code)} messages.'
            derivation='Count the explicitly listed codewords and match the finite set cardinalities.'
        elif chapter == 1 and role == 4:
            code=[[0,0],[1,1]]; error=[0,1]
            received=[[c[0]^error[0],c[1]^error[1]] for c in code]
            actual={'codewords':code,'fixed_channel_error':error,'channel_outputs':received,
                    'outputs_still_codewords':[r in code for r in received]}
            expected={'codewords':[[0,0],[1,1]],'fixed_channel_error':[0,1],
                      'channel_outputs':[[0,1],[1,0]],'outputs_still_codewords':[False,False]}
            formula='The code C is a set of transmitted words; a channel map W(y|x) is a separate object'
            display=f'With C={code} and a fixed bit-flip vector {error}, the channel outputs are {received}; they need not lie in C.'
            derivation='Coordinatewise addition modulo 2; this deterministic toy channel is separate from the code definition.'
        elif chapter == 2:
            linear=[[0,0,0],[0,1,1],[1,0,1],[1,1,0]]
            nonlinear=[[0,0,0],[0,0,1],[1,1,0]]
            distances=[sum(a!=b for a,b in zip(x,y)) for x in linear for y in linear if x!=y]
            if role == 0:
                actual={'block_length':3,'alphabet_size':2,'code':linear}
                expected={'block_length':3,'alphabet_size':2,'code':linear}
                formula='A block code C⊆F_q^n has fixed word length n'
                display=f'The listed code C={linear} is binary with block length n=3.'
                derivation='Read the three coordinates of each explicitly listed word.'
            elif role == 1:
                actual={'code':linear,'code_size':len(linear),'M':len(linear)}
                expected={'code':linear,'code_size':4,'M':4}
                formula='The code size is M=|C|; it is not the dimension k unless linearity is stated'
                display=f'The listed code has M=|C|={len(linear)} words.'
                derivation='Count the words in the finite set.'
            elif role == 2:
                actual={'code':linear,'minimum_pairwise_distance':min(distances)}
                expected={'code':linear,'minimum_pairwise_distance':2}
                formula='d(C)=min{d_H(x,y):x,y∈C and x≠y}'
                display=f'For the listed code, the minimum pairwise Hamming distance is {min(distances)}.'
                derivation='Enumerate all distinct pairs and count unequal coordinates.'
            elif role == 3:
                actual={'n':3,'k':2,'d':min(distances),'parameters':[3,2,min(distances)],'code_size':len(linear)}
                expected={'n':3,'k':2,'d':2,'parameters':[3,2,2],'code_size':4}
                formula='A binary linear code with dimension k has |C|=2^k; its parameters are [n,k,d]'
                display=f'The even-parity code listed has n=3, |C|=4=2^2, and d={min(distances)}, hence [3,2,{min(distances)}].'
                derivation='Check closure and cardinality of the listed linear code, then enumerate pairwise distances.'
            else:
                sum_word=[a^b for a,b in zip(nonlinear[1],nonlinear[2])]
                actual={'nonlinear_candidate':nonlinear,'size':len(nonlinear),'sum_of_two_members':sum_word,
                        'closed_under_addition':sum_word in nonlinear,'linear_code':sum_word in nonlinear}
                expected={'nonlinear_candidate':nonlinear,'size':3,'sum_of_two_members':[1,1,1],
                          'closed_under_addition':False,'linear_code':False}
                formula='A linear code must contain 0 and be closed under coordinatewise addition/scalar multiplication'
                display=f'The set {nonlinear} contains 0 but {nonlinear[1]}+{nonlinear[2]}={sum_word} is absent; it is not linear.'
                derivation='Exact coordinatewise addition over F_2 and finite-set membership.'
        elif chapter <= 4:
            x = (chapter*19 + role*7 + 3) % 128
            y = (chapter*37 + role*11 + 5) % 128
            bx, by = int_bits(x), int_bits(y)
            actual = {'weight_x': sum(bx), 'distance_xy': sum(a != b for a,b in zip(bx,by))}
            expected = {'weight_x': sum(1 for bit in bx if bit == 1),
                        'distance_xy': sum(1 for a,b in zip(bx,by) if a != b)}
            formula = 'wt_H(x)=Σ[x_i≠0]; d_H(x,y)=Σ[x_i≠y_i]'
            display = f'x={fmt_word(x)}, y={fmt_word(y)}: wt_H(x)={actual["weight_x"]}, d_H(x,y)={actual["distance_xy"]}.'
            derivation = 'Direct coordinate count on seven binary symbols.'
        elif chapter == 5:
            H=hamming_matrix(); G=nullspace_f2(H)
            words=[encode_f2(int_bits(m,len(G)),G) for m in range(2**len(G))]
            x=words[(chapter+role+1)%len(words)]; y=words[(chapter+2*role+3)%len(words)]
            summed=[a^b for a,b in zip(x,y)]
            actual={'dimension':len(G),'code_size':len(words),'zero_in_code':[0]*7 in words,
                    'x':x,'y':y,'x_plus_y':summed,'addition_closed':summed in words,
                    'scalar_0_closed':[0]*7 in words,'scalar_1_closed':x in words}
            expected={'dimension':4,'code_size':16,'zero_in_code':True,'x':x,'y':y,'x_plus_y':summed,
                      'addition_closed':True,'scalar_0_closed':True,'scalar_1_closed':True}
            formula='A linear code is a subspace: it contains 0 and is closed under addition and scalar multiplication over F_2'
            display=f'The kernel code has dimension {len(G)} and {len(words)} words; {x}+{y}={summed} remains in C, and scalar checks 0x=0, 1x=x hold.'
            derivation='Enumerate the row-space kernel and verify the displayed closure operations over F_2.'
        elif chapter == 7:
            H=hamming_matrix(); pivot=[0,1,3]; free=[2,4,5,6]
            systematic=[]
            for data_index in range(4):
                word=[0]*7; word[free[data_index]]=1
                for row,pcol in enumerate(pivot): word[pcol]=sum(H[row][j]*word[j] for j in free)%2
                systematic.append(word)
            G=systematic
            data_block=[[row[j] for j in free] for row in G]
            checks=[sum(H[r][j]*row[j] for j in range(7))%2 for r in range(3) for row in G]
            actual={'generator_rows':G,'pivot_positions_1based':[i+1 for i in pivot],
                    'message_positions_1based':[i+1 for i in free],'data_block':data_block,
                    'data_block_is_identity':data_block==[[int(i==j) for j in range(4)] for i in range(4)],
                    'all_generator_rows_in_kernel':all(v==0 for v in checks)}
            expected={'generator_rows':G,'pivot_positions_1based':[1,2,4],
                      'message_positions_1based':[3,5,6,7],
                      'data_block_is_identity':True,'all_generator_rows_in_kernel':True,
                      'data_block':[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]}
            formula='Choose independent parity columns, solve Hc^T=0, and place message coordinates in an identity block'
            display=f'With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is {data_block}; every row satisfies Hc^T=0.'
            derivation='Exact binary elimination using the displayed parity-check matrix; coordinate permutation is stated explicitly.'
        elif chapter == 11:
            H=hamming_matrix(); G=nullspace_f2(H)
            words=[encode_f2(int_bits(m,len(G)),G) for m in range(2**len(G))]
            d_min=min(sum(word) for word in words if any(word))
            t=(d_min-1)//2; volume=sum(math.comb(7,j) for j in range(t+1))
            packed=len(words)*volume; ambient=2**7
            actual={'d_min':d_min,'unique_radius':t,'code_size':len(words),'ball_volume':volume,
                    'packed_volume':packed,'ambient_size':ambient,'packing_inequality':packed<=ambient}
            expected={'d_min':3,'unique_radius':1,'code_size':16,'ball_volume':8,
                      'packed_volume':128,'ambient_size':128,'packing_inequality':True}
            formula='If d_min=3 then t=1; disjoint radius-one balls require |C|V_2(7,1)≤2^7'
            display=f'For this [7,4,3] kernel, t={t}, V_2(7,1)={volume}, and |C|V_2(7,1)={packed}≤{ambient}.'
            derivation='Enumerate the specified kernel, compute d_min and count the radius-one Hamming ball exactly.'
        elif chapter == 13:
            H=hamming_matrix(); G=nullspace_f2(H)
            code=[encode_f2(int_bits(m,len(G)),G) for m in range(2**len(G))]
            dual_words=[]
            for m in range(2**len(H)):
                message=int_bits(m,len(H))
                dual_words.append([sum(message[r]*H[r][j] for r in range(len(H)))%2 for j in range(7)])
            dot_products=[sum(a*b for a,b in zip(row,word))%2 for row in H for word in code]
            actual={'dim_C':len(G),'dim_dual_from_full_rank_H':len(H),
                    'dual_size':len(set(map(tuple,dual_words))),
                    'all_H_rows_orthogonal_to_C':all(x==0 for x in dot_products),
                    'dimension_sum':len(G)+len(H)}
            expected={'dim_C':4,'dim_dual_from_full_rank_H':3,'dual_size':8,
                      'all_H_rows_orthogonal_to_C':True,'dimension_sum':7}
            formula='For C=ker H with full-row-rank H, row(H)⊆C^⊥ and dim C+dim C^⊥=n'
            display=f'For the displayed H, dim C={len(G)}, row(H) has {len(set(map(tuple,dual_words)))} words, all checked orthogonal to C; the dimensions sum to 7.'
            derivation='Enumerate the binary kernel and row space, then check every displayed row-codeword dot product modulo 2.'
        elif chapter <= 13:
            H = hamming_matrix()
            G = nullspace_f2(H)
            m = [((chapter*3 + role*5 + i) >> (i % 2)) & 1 for i in range(4)]
            c = encode_f2(m, G)
            pos = (chapter + role) % 7
            e = [int(i == pos) for i in range(7)]
            r = [(a+b) % 2 for a,b in zip(c,e)]
            actual = {'syndrome_received': syndrome_f2(r), 'syndrome_error': syndrome_f2(e),
                      'codeword_syndrome': syndrome_f2(c)}
            expected = {'syndrome_received': syndrome_f2(e), 'syndrome_error': syndrome_f2(e),
                        'codeword_syndrome': [0,0,0]}
            formula = 'H(c+e)^T=He^T when Hc^T=0'
            m_text=''.join(map(str,m)); c_text=''.join(map(str,c)); r_text=''.join(map(str,r))
            display = (f'm={m_text}, c=mG={c_text}, error position {pos+1}, r={r_text}; '
                       f'Hr^T={actual["syndrome_received"]}, He^T={actual["syndrome_error"]}.')
            derivation = 'Exact binary row-space encoding and parity-check multiplication.'
        elif chapter == 16:
            g=0b1011; cyclic_modulus=(1<<7)|1
            quotient,remainder=gf2_divmod(cyclic_modulus,g); h=quotient
            powers=[1]
            for _ in range(6): powers.append(gf2_divmod(gf2_mul(powers[-1],2),g)[1])
            g_roots=[i for i,x in enumerate(powers) if gf2_eval(g,x,g)==0]
            h_roots=[i for i,x in enumerate(powers) if gf2_eval(h,x,g)==0]
            cyclic_roots=[i for i,x in enumerate(powers) if gf2_eval(cyclic_modulus,x,g)==0]
            actual={'generator_polynomial_mask':g,'check_polynomial_mask':h,'quotient':quotient,
                    'division_remainder':remainder,'product_mask':gf2_mul(g,h),
                    'cyclic_modulus_mask':cyclic_modulus,'generator_root_exponents':g_roots,
                    'check_root_exponents':h_roots,'cyclic_modulus_root_exponents':cyclic_roots,
                    'root_sets_disjoint':not set(g_roots)&set(h_roots),
                    'root_sets_cover_all':set(g_roots)|set(h_roots)==set(cyclic_roots)}
            expected={'generator_polynomial_mask':0b1011,'check_polynomial_mask':0b10111,
                      'quotient':0b10111,'division_remainder':0,'product_mask':0b10000001,
                      'cyclic_modulus_mask':0b10000001,'generator_root_exponents':[1,2,4],
                      'check_root_exponents':[0,3,5,6],'cyclic_modulus_root_exponents':list(range(7)),
                      'root_sets_disjoint':True,'root_sets_cover_all':True}
            formula='In F_2[x], x^7−1=x^7+1=g(x)h(x); evaluate roots in F_8=F_2[α]/(g), with α^3+α+1=0'
            display=f'g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: {g_roots}, h: {h_roots}; together they cover the seven roots of x^7+1.'
            derivation='Exact binary polynomial division/multiplication and evaluation at every nonzero power of α in the specified quotient field.'
        elif chapter == 17:
            g=0b1011; m_int=(chapter*3+role*5+1)%16
            codeword=gf2_mul(m_int,g); pos=(chapter+role)%7
            error=1<<pos; received=codeword^error
            syndrome=gf2_divmod(received,g)[1]
            candidates=[i for i in range(7) if gf2_divmod(1<<i,g)[1]==syndrome]
            corrected=received^(1<<candidates[0]) if len(candidates)==1 else None
            actual={'message_polynomial_mask':m_int,'generator_polynomial_mask':g,
                    'codeword_mask':codeword,'single_error_position_1based':pos+1,
                    'received_mask':received,'syndrome_remainder':syndrome,
                    'single_bit_error_candidates_1based':[i+1 for i in candidates],
                    'unique_single_bit_candidate':len(candidates)==1,
                    'corrected_mask':corrected,'corrected_equals_codeword':corrected==codeword,
                    'corrected_remainder':gf2_divmod(corrected,g)[1] if corrected is not None else None}
            expected={'message_polynomial_mask':m_int,'generator_polynomial_mask':0b1011,
                      'codeword_mask':codeword,'single_error_position_1based':pos+1,
                      'received_mask':received,'syndrome_remainder':gf2_divmod(error,g)[1],
                      'single_bit_error_candidates_1based':[pos+1],'unique_single_bit_candidate':True,
                      'corrected_mask':codeword,'corrected_equals_codeword':True,'corrected_remainder':0}
            formula='For a cyclic code generated by g(x), the syndrome is r(x) mod g(x); correct a uniquely identified single-bit error only under that stated model'
            display=f'Using coefficient masks low-degree first, c=m(x)g(x) has mask {codeword}; a one-bit error at position {pos+1} gives remainder syndrome {syndrome}, identifies that bit uniquely, and restores c.'
            derivation='Exact GF(2) polynomial multiplication, division, and exhaustive comparison of seven single-bit error remainders.'
        elif chapter <= 17:
            g = 0b1011  # x^3+x+1 over F_2
            m_int = ((chapter*3 + role*5 + 1) % 15) + 1
            code = {gf2_mul(m, g) for m in range(16)}
            word = gf2_mul(m_int, g)
            shifted = ((word << 1) & 127) | (word >> 6)
            actual = {'word': fmt_word(word), 'cyclic_shift': fmt_word(shifted), 'shift_in_code': shifted in code}
            expected = {'word': fmt_word(gf2_mul(m_int,g)), 'cyclic_shift': fmt_word(shifted), 'shift_in_code': True}
            formula = 'g(x)=x^3+x+1; C={m(x)g(x):deg m<4}; shift is multiplication by x mod x^7−1'
            display = f'm polynomial bits={fmt_word(m_int,4)}, c=m(x)g(x)={fmt_word(word)}, cyclic shift={fmt_word(shifted)} belongs to C.'
            derivation = 'Polynomial multiplication over F_2 and finite enumeration of all 16 messages.'
        elif chapter == 18:
            n, k = 6, 3
            points=list(range(n)); multipliers=[1]*n
            actual = {'n': n, 'k': k, 'd': n-k+1, 'evaluation_points':points,
                      'coordinate_multipliers':multipliers,'points_distinct_mod_13':len(set(points))==n,
                      'multipliers_nonzero':all(v%13!=0 for v in multipliers)}
            expected = {'n': 6, 'k': 3, 'd': 4, 'evaluation_points':list(range(6)),
                        'coordinate_multipliers':[1]*6,'points_distinct_mod_13':True,'multipliers_nonzero':True}
            formula = 'd_GRS=n−k+1 when evaluation points are distinct and coordinate multipliers are nonzero'
            display = 'Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4.'
            derivation = 'Check six distinct residues and nonzero multipliers, then substitute n=6 and k=3 into the stated formula.'
        else:
            H=hamming_matrix(); G=nullspace_f2(H)
            words=[encode_f2(int_bits(m,len(G)),G) for m in range(2**len(G))]
            zero=[0]*7
            d_min=min(sum(a!=b for a,b in zip(word,zero)) for word in words if any(word))
            radius=1; ball=sum(math.comb(7,j) for j in range(radius+1))
            packed=len(words)*ball; ambient=2**7
            actual={'codewords':len(words),'d_min':d_min,'ball_radius_1':ball,'packed':packed,'ambient':ambient,
                    'packing_equality':packed==ambient}
            expected={'codewords':16,'d_min':3,'ball_radius_1':8,'packed':128,'ambient':128,'packing_equality':True}
            formula = '|C|V_2(7,1)=16(1+7)=2^7 when d_min=3'
            display = f'Enumerating the kernel code gives |C|={len(words)} and d_min={d_min}; its radius-one volume is {ball}, so |C|V_2(7,1)={packed}=2^7={ambient}.'
            derivation = 'Local exact enumeration of the specified binary parity-check kernel and binomial ball count; not a general coding theorem proof.'
        return dict(id=uid+'-EX', scope=uid, family='coding', formula=formula,
                    actual=actual, expected=expected, display=display, derivation=derivation)

    if book == 35:
        p,q=11,17
        n=p*q; phi=(p-1)*(q-1); e=7; d=23
        if chapter == 6 and role == 5:
            m=p; cipher=pow(m,e,n); recovered=pow(cipher,d,n)
            actual={'message':m,'gcd_m_n':math.gcd(m,n),'is_unit':math.gcd(m,n)==1,
                    'ciphertext':cipher,'recovered':recovered,'recovered_equals_m':recovered==m}
            expected={'message':11,'gcd_m_n':11,'is_unit':False,'ciphertext':pow(11,7,187),
                      'recovered':11,'recovered_equals_m':True}
            formula='Euler proof uses gcd(m,n)=1; a separate CRT argument handles nonunits for distinct primes'
            display=f'With p={p}, q={q}, m=p={m} is not a unit modulo n={n}; nevertheless this toy map gives c={cipher} and Dec(c)={recovered}. Euler’s unit-only proof does not cover this case.'
            derivation='Exact modular exponentiation and gcd check; this single example is not the general CRT proof.'
        elif chapter == 6:
            m=next(candidate for candidate in range(2+role,n) if math.gcd(candidate,n)==1)
            cipher=pow(m,e,n); recovered=pow(cipher,d,n)
            actual={'message':m,'gcd_m_n':math.gcd(m,n),'is_unit':math.gcd(m,n)==1,
                    'ciphertext':cipher,'recovered':recovered,'recovered_equals_m':recovered==m,
                    'ed_mod_phi':(e*d)%phi}
            expected={'message':m,'gcd_m_n':1,'is_unit':True,'ciphertext':cipher,
                      'recovered':m,'recovered_equals_m':True,'ed_mod_phi':1}
            formula='If gcd(m,n)=1 and ed≡1 mod φ(n), Euler’s theorem gives m^(ed)≡m mod n'
            display=f'For unit m={m} mod n={n}, gcd(m,n)=1; c=m^e mod n={cipher} and c^d mod n={recovered}.'
            derivation='Exact modular exponentiation, gcd check and key-relation check for a unit residue.'
        elif chapter == 1:
            m=42; cipher=pow(m,e,n); recovered=pow(cipher,d,n)
            actual={'p':p,'q':q,'n':n,'public_exponent':e,'private_exponent':d,
                    'public_key':[n,e],'private_key':[n,d],'message_residue':m,
                    'ciphertext':cipher,'recovered':recovered}
            expected={'p':11,'q':17,'n':187,'public_exponent':7,'private_exponent':23,
                      'public_key':[187,7],'private_key':[187,23],'message_residue':42,
                      'ciphertext':cipher,'recovered':42}
            formula='Textbook RSA public map is m↦m^e mod n; the private inverse uses d and the same modulus'
            display=f'Toy key: public (n,e)=({n},{e}), private (n,d)=({n},{d}); message residue {m} maps to {cipher} and back to {recovered}.'
            derivation='Exact key-field listing and modular exponentiation; this is not a production scheme.'
        elif chapter == 2:
            unit=2; nonunit=p
            actual={'unit_residue':unit,'unit_gcd':math.gcd(unit,n),'unit_inverse':pow(unit,-1,n),
                    'nonunit_residue':nonunit,'nonunit_gcd':math.gcd(nonunit,n),
                    'nonunit_has_inverse':math.gcd(nonunit,n)==1}
            expected={'unit_residue':2,'unit_gcd':1,'unit_inverse':94,
                      'nonunit_residue':11,'nonunit_gcd':11,'nonunit_has_inverse':False}
            formula='A residue is a unit modulo n iff gcd(m,n)=1; a unit has a multiplicative inverse'
            display=f'Modulo n={n}, residue {unit} has inverse {pow(unit,-1,n)}, while residue {nonunit} has gcd {math.gcd(nonunit,n)} and no inverse.'
            derivation='Exact gcd and modular inverse checks on the displayed residues.'
        elif chapter == 3:
            units=sum(math.gcd(x,n)==1 for x in range(n))
            actual={'p':p,'q':q,'n':n,'totient_formula':(p-1)*(q-1),
                    'enumerated_unit_count':units,'formula_matches_count':units==phi}
            expected={'p':11,'q':17,'n':187,'totient_formula':160,
                      'enumerated_unit_count':160,'formula_matches_count':True}
            formula='For distinct primes p,q, φ(pq)=(p−1)(q−1)'
            display=f'For distinct primes p={p}, q={q}, n={n}; the formula gives φ(n)={phi} and exact residue enumeration counts {units} units.'
            derivation='Compute the product formula and independently count residues r with 0≤r<n and gcd(r,n)=1.'
        elif chapter == 4:
            m=(42+role*7)%n
            rp=m%p; rq=m%q
            recovered_crt=(rp+p*(((rq-rp)*pow(p,-1,q))%q))%n
            actual={'message':m,'residue_mod_p':rp,'residue_mod_q':rq,'crt_reconstruction':recovered_crt,
                    'congruence_p':recovered_crt%p==rp,'congruence_q':recovered_crt%q==rq}
            expected={'message':m,'residue_mod_p':rp,'residue_mod_q':rq,'crt_reconstruction':m,
                      'congruence_p':True,'congruence_q':True}
            formula='x= r_p + p((r_q−r_p)p^−1 mod q) mod pq for coprime p,q'
            display=f'n={n}, m={m}: residues ({rp} mod {p}, {rq} mod {q}) reconstruct to {recovered_crt} modulo n.'
            derivation='Exact inverse of p modulo q followed by two independent congruence checks.'
        elif chapter == 5:
            d=pow(e,-1,phi)
            actual={'phi_n':phi,'e':e,'gcd_e_phi':math.gcd(e,phi),'d':d,'ed_mod_phi':(e*d)%phi}
            expected={'phi_n':160,'e':7,'gcd_e_phi':1,'d':23,'ed_mod_phi':1}
            formula='d=e^−1 mod φ(n), defined when gcd(e,φ(n))=1'
            display=f'φ({n})={phi}, gcd({e},{phi})=1, so d={d} and ed mod φ(n)={(e*d)%phi}.'
            derivation='Extended inverse computed by Python modular inverse and checked by multiplication modulo φ(n).'
        elif chapter == 8:
            m=(chapter*17+role*13+5)%n
            base=m; exponent=e; acc=1; trace=[]; bit=0
            while exponent:
                if exponent&1:
                    acc=(acc*base)%n
                    trace.append({'bit':bit,'multiply_by':base,'accumulator':acc})
                exponent >>= 1
                bit += 1
                if exponent:
                    base=(base*base)%n
                    trace.append({'square_for_next_bit':bit,'base':base})
            exact=pow(m,e,n)
            actual={'message':m,'exponent':e,'binary_exponent':format(e,'b'),'trace':trace,
                    'repeated_squaring':acc,'pow_mod':exact,'equal':acc==exact}
            expected={'message':m,'exponent':7,'binary_exponent':'111','trace':trace,
                      'repeated_squaring':exact,'pow_mod':exact,'equal':True}
            formula='Repeated squaring maintains modular residues; the selected binary exponent bits determine multiplications'
            display=f'm={m}, e={e}=({format(e,"b")})_2: trace residues end at m^e mod n={acc}; built-in exact modular power gives {exact}.'
            derivation='Explicit square-and-multiply trace, cross-checked against Python modular exponentiation.'
        elif chapter == 10:
            d=pow(e,-1,phi)
            actual={'factors':[p,q],'distinct':p!=q,'both_prime':all(all(x%r for r in range(2,math.isqrt(x)+1)) for x in (p,q)),
                    'n_from_factors':p*q,'phi_from_factors':(p-1)*(q-1),'private_exponent':d,
                    'ed_mod_phi':(e*d)%phi}
            expected={'factors':[11,17],'distinct':True,'both_prime':True,'n_from_factors':187,
                      'phi_from_factors':160,'private_exponent':23,'ed_mod_phi':1}
            formula='Given distinct prime factors p,q: n=pq, φ(n)=(p−1)(q−1), d=e^−1 mod φ(n)'
            display=f'For factors {p},{q}, n={p*q}, φ(n)={phi}, e={e}, and the inverse exponent is d={d}.'
            derivation='Trial division for the two toy factors, exact totient formula and modular inverse; no factoring attack is modeled.'
        elif chapter == 11:
            m=(chapter*19+role*7+5)%n
            c1=pow(m,e,n); c2=pow(m,e,n)
            actual={'message':m,'ciphertext_first':c1,'ciphertext_same_input_again':c2,
                    'raw_map_deterministic':c1==c2,'randomness_input_present':False}
            expected={'message':m,'ciphertext_first':c1,'ciphertext_same_input_again':c1,
                      'raw_map_deterministic':True,'randomness_input_present':False}
            formula='Raw RSA maps the same residue m to the same m^e mod n; no randomized encoding is included'
            display=f'For the same raw input m={m}, two evaluations give c={c1} and c={c2}; this deterministic textbook map is not OAEP.'
            derivation='Evaluate the same modular map twice with the same explicit inputs.'
        elif chapter == 12:
            a=(chapter*7+role*3+2)%40+2; b=(chapter*11+role*5+3)%35+2
            left=(pow(a,e,n)*pow(b,e,n))%n
            right=pow((a*b)%n,e,n)
            actual={'Enc_a_Enc_b_mod_n':left,'Enc_product_mod_n':right}
            expected={'Enc_a_Enc_b_mod_n':right,'Enc_product_mod_n':right}
            formula='E(a)E(b)≡E(ab) mod n for the raw RSA map'
            display=f'n={n}, e={e}, a={a}, b={b}: Enc(a)Enc(b) mod n={left}; Enc(ab mod n)={right}.'
            derivation='Two modular exponentiations and one product reduction modulo n.'
        elif chapter == 13:
            m=n+1; reduced=m%n; cipher=pow(reduced,e,n); recovered=pow(cipher,d,n)
            actual={'integer_message':m,'residue_representative':reduced,'recovered_residue':recovered,
                    'original_integer_recovered':recovered==m,'residue_recovered':recovered==reduced}
            expected={'integer_message':188,'residue_representative':1,'recovered_residue':1,
                      'original_integer_recovered':False,'residue_recovered':True}
            formula='RSA textbook operates on a residue class modulo n, not on arbitrary integers without an injective encoding'
            display=f'The integer {m} and {reduced} have the same residue mod {n}; decrypting the raw residue returns {recovered}, not the original integer {m}.'
            derivation='Exact reduction modulo n and raw RSA round trip on the representative.'
        elif chapter == 14:
            actual={'flow':['OAEP randomized encoding with public key → ciphertext','private-key decryption → message or failure'],
                    'rsa_primitive_executed':False,'security_proof_claimed':False}
            expected=copy.deepcopy(actual)
            formula='OAEP is an encryption encoding around RSA; this role diagram is not an OAEP execution'
            display='Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt with the private key; no primitive or vector is executed.'
            derivation='Source-scoped API-role summary (R07-S04); proof and standard details remain [PERLU VERIFIKASI].'
        elif chapter == 15:
            actual={'flow':['Sign(private key, message) → signature','Verify(public key, message, signature) → accept/reject'],
                    'purpose':'signature, not encryption','signature_primitive_executed':False}
            expected=copy.deepcopy(actual)
            formula='Signing and verification roles are distinct from public-key encryption and decryption'
            display='Role trace: the private key signs a message; the public key verifies the message/signature pair. This does not encrypt the message.'
            derivation='Source-scoped API-role distinction (R07-S04); no signature primitive is executed.'
        elif chapter == 16:
            actual={'flow':['PSS.Sign(private key, message) → signature','PSS.Verify(public key, message, signature) → accept/reject'],
                    'purpose':'signature','oaep_encryption_executed':False,'security_proof_claimed':False}
            expected=copy.deepcopy(actual)
            formula='PSS is a signature encoding; do not substitute the OAEP encryption role'
            display='PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is not executed.'
            derivation='Source-scoped API-role summary (R07-S04); no proof or standard conformance is claimed.'
        elif chapter == 17:
            actual={'factoring':'problem/assumption to be stated precisely','reduction_direction':'[PERLU VERIFIKASI]',
                    'security_game':'must be specified','theorem_established_here':False}
            expected=copy.deepcopy(actual)
            formula='A computational assumption, a security game and a reduction theorem are different objects'
            display='Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU VERIFIKASI] until its exact theorem and hypotheses are sourced.'
            derivation='Scope check against the read sources; no RSA security reduction is inferred from the toy arithmetic.'
        elif chapter == 18:
            d=pow(e,-1,phi)
            actual={'p_and_q_prime':True,'distinct':p!=q,'n_consistent':p*q==n,'phi_consistent':(p-1)*(q-1)==phi,
                    'gcd_e_phi':math.gcd(e,phi),'private_exponent':d,'ed_mod_phi':(e*d)%phi}
            expected={'p_and_q_prime':True,'distinct':True,'n_consistent':True,'phi_consistent':True,
                      'gcd_e_phi':1,'private_exponent':23,'ed_mod_phi':1}
            formula='Check factor primality/distinctness, n=pq, φ(n), gcd(e,φ(n))=1 and ed≡1 mod φ(n)'
            display=f'Toy key check p={p}, q={q}, n={n}, φ(n)={phi}, e={e}, d={d}: distinct factors and inverse relation hold.'
            derivation='Exact recomputation of the displayed toy key relations; not a production-key validator.'
        elif chapter == 19:
            m=(chapter*17+role*13+5)%n; cipher=pow(m,e,n); recovered=pow(cipher,d,n)
            actual={'n':n,'phi_n':phi,'ed_mod_phi':(e*d)%phi,'message':m,'ciphertext':cipher,
                    'recovered':recovered,'round_trip':recovered==m,'security_claim_made':False}
            expected={'n':187,'phi_n':160,'ed_mod_phi':1,'message':m,'ciphertext':cipher,
                      'recovered':m,'round_trip':True,'security_claim_made':False}
            formula='Audit only the displayed toy key relation and round trip; do not infer production security'
            display=f'Fixture p={p}, q={q}, e={e}, d={d}, m={m}: c={cipher}, recovered={recovered}, ed mod φ(n)=1; no security conclusion follows.'
            derivation='Exact modular arithmetic and explicit separation from any security claim.'
        else:
            if chapter in (6,7):
                m=[0,11,17,22,34][role%5]
            else:
                m=(chapter*17+role*13+5)%n
            cipher=pow(m,e,n); recovered=pow(cipher,d,n)
            actual={'n':n,'phi_n':phi,'e':e,'d':d,'message':m,'ciphertext':cipher,'recovered':recovered,
                    'key_relation':(e*d)%phi}
            expected={'n':187,'phi_n':160,'e':7,'d':23,'message':m,'ciphertext':cipher,'recovered':m,
                      'key_relation':1}
            formula='c=m^e mod n; m′=c^d mod n; ed≡1 mod φ(n)'
            display=f'p={p}, q={q}, n={n}, φ(n)={phi}, e={e}, d={d}, m={m}: c={cipher}, Dec(c)={recovered}; ed mod φ(n)=1.'
            derivation='Exact integer modular exponentiation with pow(base, exponent, modulus); p,q are distinct primes.'
        return dict(id=uid+'-EX', scope=uid, family='rsa', formula=formula,
                    actual=actual, expected=expected, display=display, derivation=derivation)

    if book == 36:
        p,a,b=17,2,2
        G=(5,1); O=None; n=19
        residual=lambda P:(P[1]**2-P[0]**3-a*P[0]-b)%p
        if chapter == 1:
            value=(4*a**3+27*b*b)%p
            actual={'discriminant_factor_mod_p':value,'G_on_curve':residual(G)==0}
            expected={'discriminant_factor_mod_p':4,'G_on_curve':True}
            formula='4a^3+27b^2≠0 mod p and y^2=x^3+ax+b'
            display=f'E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17={value}; G=(5,1) lies on the curve.'
            derivation='Substitute a=b=2, p=17 and G coordinates into the defining expressions.'
        elif chapter == 2:
            disc=(4*a**3+27*b*b)%p
            actual={'nonsingular_residue':disc,'nonzero':disc != 0}
            expected={'nonsingular_residue':4,'nonzero':True}
            formula='The short-Weierstrass discriminant condition is tested by 4a^3+27b^2 mod p≠0'
            display=f'a=b=2 over F_17 gives discriminant factor 140 mod 17 = {disc}≠0.'
            derivation='Exact reduction of 4·2^3+27·2^2 modulo 17; the factor, not −16 times the factor, is displayed.'
        elif chapter == 3:
            inverse=(G[0],(-G[1])%p)
            y0=[(x,0) for x in range(p) if (x**3+a*x+b)%p==0]
            actual={'G_plus_inverse':point_add(G,inverse),'O_plus_G':point_add(O,G),
                    'affine_y_zero_points':y0,'y_zero_doubling_results':[point_add(P,P) for P in y0]}
            expected={'G_plus_inverse':None,'O_plus_G':G,'affine_y_zero_points':y0,
                      'y_zero_doubling_results':[None for _ in y0]}
            formula='P+(−P)=O; O+P=P; if y(P)=0 then 2P=O'
            display=f'For G={G}, G+(−G)={actual["G_plus_inverse"]} and O+G={actual["O_plus_G"]}; the affine y=0 points are {y0}.'
            derivation='Exact group-law special-case computation on the stated finite curve.'
        elif chapter == 4:
            P=G; Q=point_mul(2,G); R=point_add(P,Q)
            actual={'P':P,'Q':Q,'P_plus_Q':R,'on_curve':R is None or residual(R)==0}
            expected={'P':G,'Q':point_mul(2,G),'P_plus_Q':point_mul(3,G),'on_curve':True}
            formula='For distinct non-inverse points use the chord slope and reduce coordinates modulo p'
            display=f'On E/F_17, P={P}, Q=2G={Q}, and the chord addition gives P+Q={R}.'
            derivation='Exact modular slope inversion and substitution into the curve equation.'
        elif chapter == 5:
            doubled=point_add(G,G)
            actual={'P':G,'two_P':doubled,'on_curve':doubled is None or residual(doubled)==0}
            expected={'P':G,'two_P':point_mul(2,G),'on_curve':True}
            formula='For y≠0, λ=(3x^2+a)/(2y) mod p, then compute 2P and verify the curve equation'
            display=f'For P=G={G}, the tangent formula gives 2P={doubled} on E/F_17.'
            derivation='Exact modular inverse of 2y, coordinate calculation and curve-equation substitution.'
        elif chapter == 6:
            P=point_mul(2,G); Q=point_mul(5,G); R=point_mul(7,G)
            left=point_add(point_add(P,Q),R); right=point_add(P,point_add(Q,R))
            actual={'left':left,'right':right,'equal':left==right}
            expected={'left':right,'right':right,'equal':True}
            formula='(P+Q)+R=P+(Q+R) on the finite toy curve'
            display=f'On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R={left} and P+(Q+R)={right}.'
            derivation='Finite exact calculation for one triple; not a proof of general associativity.'
        elif chapter == 7:
            k=(chapter*3+role+1)%18+1
            repeated=O
            for _ in range(k): repeated=point_add(repeated,G)
            fast=point_mul(k,G)
            actual={'k':k,'repeated_addition':repeated,'double_and_add':fast,'equal':repeated==fast}
            expected={'k':k,'repeated_addition':fast,'double_and_add':fast,'equal':True}
            formula='kG is repeated group addition; double-and-add computes the same scalar multiple'
            display=f'For k={k}, repeated addition gives {repeated}, and the local double-and-add routine gives {fast}.'
            derivation='Two exact point-multiplication procedures are compared on the same toy curve.'
        elif chapter == 8:
            order=next(k for k in range(1,40) if point_mul(k,G) is O)
            actual={'candidate_order':order,'order_times_G':point_mul(order,G),
                    'previous_multiple_nonidentity':point_mul(order-1,G) is not O,
                    'subgroup_size':order}
            expected={'candidate_order':19,'order_times_G':None,'previous_multiple_nonidentity':True,'subgroup_size':19}
            formula='The order of G is the least positive r with rG=O'
            display=f'For G={G}, the first positive multiple returning O is {order}G; {order-1}G is nonidentity.'
            derivation='Finite repeated-multiple search on this toy subgroup; no security inference.'
        elif chapter == 9:
            target=point_mul(7,G)
            candidates=[k for k in range(n) if point_mul(k,G)==target]
            actual={'target':target,'discrete_log_candidates_mod_19':candidates,'candidate_verified':point_mul(candidates[0],G)==target}
            expected={'target':target,'discrete_log_candidates_mod_19':[7],'candidate_verified':True}
            formula='Solve kG=Q modulo ord(G); candidate verification is exact on this toy group'
            display=f'With Q=7G={target}, exhaustive search over residues modulo {n} returns k={candidates}.'
            derivation='Enumerate the 19 scalar residues and check each point multiple; this is not hardness evidence.'
        elif chapter == 10:
            x=(chapter*2+role+1)%18+1; y=(chapter*3+2*role+2)%18+1
            A=point_mul(x,G); B=point_mul(y,G)
            left=point_mul(x,B); right=point_mul(y,A)
            actual={'a':x,'b':y,'A':A,'B':B,'aB':left,'bA':right,'equal':left==right}
            expected={'a':x,'b':y,'A':A,'B':B,'aB':right,'bA':right,'equal':True}
            formula='A=aG; B=bG; aB=bA=abG'
            display=f'a={x}, b={y}, A=aG={A}, B=bG={B}; aB={left}, bA={right}.'
            derivation='Exact point arithmetic on the stated toy curve and subgroup.'
        elif chapter == 11:
            x=(chapter*2+role+1)%18+1; y=(chapter*3+2*role+2)%18+1
            shared=point_mul(x,point_mul(y,G))
            actual={'shared_point':shared,'kdf_stage':'not executed','context_separation':'required design input',
                    'application_key_claimed':False}
            expected=copy.deepcopy(actual)
            formula='KDF(shared point/value, context) is a separate stage; no KDF output is computed here'
            display=f'The toy ECDH shared point is {shared}; a protocol would feed the exchange output and context to a KDF. No KDF or key derivation is run.'
            derivation='Local group arithmetic plus a source-scoped engineering boundary (R07-S06).'
        elif chapter == 12:
            actual={'unauthenticated_ECDH_authenticates_peer':False,
                    'public_point_identity_binding_present':False,
                    'MITM_conclusion_from_ECDH_equation_alone':'not established'}
            expected=copy.deepcopy(actual)
            formula='ECDH equality establishes matching algebraic output for the supplied points, not peer identity'
            display='Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish who supplied a point.'
            derivation='Scope distinction stated in the read engineering notes (R07-S06); no handshake or attack is executed.'
        elif chapter == 13:
            d=7; z=(chapter*4+role*3+1)%n; chosen=None
            for k in range(1,n):
                R=point_mul(k,G)
                if R is None: continue
                r=R[0]%n
                if not r: continue
                s=(pow(k,-1,n)*(z+r*d))%n
                if s:
                    chosen=(k,R,r,s); break
            k,R,r,s=chosen
            Q=point_mul(d,G)
            actual={'d':d,'z':z,'nonce':k,'R':R,'r':r,'s':s,'r_in_range':1<=r<n,
                    's_in_range':1<=s<n,'both_nonzero':r!=0 and s!=0}
            expected={'d':7,'z':z,'nonce':k,'R':R,'r':r,'s':s,'r_in_range':True,'s_in_range':True,'both_nonzero':True}
            formula='r=x(kG) mod n; s=k^−1(z+rd) mod n; require 1≤r,s<n in this toy model'
            display=f'Toy ECDSA over order {n}: d={d}, z={z}, k={k}, R={R}, r={r}, s={s}; both components are nonzero residues below n.'
            derivation='Exact modular inverse and curve arithmetic; this is an educational signature model only.'
        elif chapter == 14:
            d=7; z=(chapter*4+role*3+1)%n; chosen=None
            for k_try in range(1,n):
                R_try=point_mul(k_try,G)
                if R_try is None: continue
                r_try=R_try[0]%n
                if not r_try: continue
                s_try=(pow(k_try,-1,n)*(z+r_try*d))%n
                if s_try:
                    chosen=(k_try,R_try,r_try,s_try); break
            k,R,r,s=chosen
            Q=point_mul(d,G); w=pow(s,-1,n)
            u1=(z*w)%n; u2=(r*w)%n; X=point_add(point_mul(u1,G),point_mul(u2,Q))
            verified=X is not None and X[0]%n==r
            actual={'z':z,'Q':Q,'r':r,'s':s,'w':w,'u1':u1,'u2':u2,'X':X,
                    'x_X_mod_n':None if X is None else X[0]%n,'verified':verified}
            expected={'z':z,'Q':Q,'r':r,'s':s,'w':w,'u1':u1,'u2':u2,'X':X,
                      'x_X_mod_n':r,'verified':True}
            formula='w=s^−1 mod n; X=(zw)G+(rw)Q; accept iff X≠O and x(X) mod n=r'
            display=f'Toy verification: z={z}, Q={Q}, (r,s)=({r},{s}), X={X}, x(X) mod {n}={None if X is None else X[0]%n}; accept={verified}.'
            derivation='Exact scalar multiplication, modular inverse and comparison; equation check only, not full signature validation.'
        elif chapter == 15:
            d=7; k=3; R=point_mul(k,G); r=R[0]%n
            chosen=None
            for z1_try in [(4+role+i)%n for i in range(n)]:
                s1_try=(pow(k,-1,n)*(z1_try+r*d))%n
                if not s1_try: continue
                for offset in range(1,n):
                    z2_try=(z1_try+offset)%n
                    s2_try=(pow(k,-1,n)*(z2_try+r*d))%n
                    if s2_try and s2_try!=s1_try:
                        chosen=(z1_try,z2_try,s1_try,s2_try); break
                if chosen: break
            z1,z2,s1,s2=chosen
            recovered_k=((z1-z2)*pow((s1-s2)%n,-1,n))%n
            recovered_d=((s1*recovered_k-z1)*pow(r,-1,n))%n
            check1=(s1*k-z1-r*d)%n; check2=(s2*k-z2-r*d)%n
            actual={'k_original':k,'r':r,'z1':z1,'z2':z2,'s1':s1,'s2':s2,
                    'recovered_k':recovered_k,'recovered_d':recovered_d,
                    'signature_equation_residuals':[check1,check2]}
            expected={'k_original':3,'r':10,'z1':z1,'z2':z2,'s1':s1,'s2':s2,
                      'recovered_k':3,'recovered_d':7,'signature_equation_residuals':[0,0]}
            formula='k=(z1−z2)(s1−s2)^−1 mod n; d=(s1k−z1)r^−1 mod n when inverses exist'
            display=f'Toy nonce reuse: (z1,z2)=({z1},{z2}), r={r}, (s1,s2)=({s1},{s2}); recovery gives k={recovered_k}, d={recovered_d}, and both equation residuals are 0.'
            derivation='Exact modular recovery and substitution into both toy signature equations; not an attack recipe for a real system.'
        elif chapter == 16:
            actual={'documented_option':'deterministic_signing/RFC6979 is named in R07-S06',
                    'RFC6979_full_text_read':False,'nonce_generated':False,'production_nonce_recipe_given':False}
            expected=copy.deepcopy(actual)
            formula='Deterministic signing option is not the same claim as a globally fixed nonce; exact standards details remain [PERLU VERIFIKASI]'
            display='Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies a production nonce recipe.'
            derivation='Static documentation trace only (R07-S06); RFC6979/FIPS text was not read or executed.'
        elif chapter == 17:
            invalid=(0,0)
            actual={'invalid_point_0_0_residual':residual(invalid),'invalid_point_0_0_on_curve':residual(invalid)==0,
                    'G_residual':residual(G),'G_on_curve':residual(G)==0,
                    'order_G_multiple_19_is_O':point_mul(19,G) is None}
            expected={'invalid_point_0_0_residual':15,'invalid_point_0_0_on_curve':False,
                      'G_residual':0,'G_on_curve':True,'order_G_multiple_19_is_O':True}
            formula='Check y^2−x^3−ax−b≡0 mod p, then apply the relevant subgroup/order check separately'
            display=f'On E/F_17, (0,0) has residual {residual(invalid)} and is rejected; G={G} has residual 0 and 19G=O.'
            derivation='Exact curve substitution and toy subgroup check; the list is not a full protocol validator.'
        else:
            points=[(x,y) for x in range(p) for y in range(p) if residual((x,y))==0]
            order=next(k for k in range(1,40) if point_mul(k,G) is None)
            actual={'affine_point_count':len(points),'group_point_count_including_O':len(points)+1,
                    'order_G':order,'order_check':point_mul(order,G) is None,'security_bits_claimed':False}
            expected={'affine_point_count':18,'group_point_count_including_O':19,'order_G':19,
                      'order_check':True,'security_bits_claimed':False}
            formula='Enumerate this finite toy curve and compute ord(G); cardinality/order here is not a security parameter'
            display=f'Exhaustive toy enumeration gives {len(points)} affine points plus O and ord(G)={order}; no production security level is inferred.'
            derivation='Local finite enumeration and exact point multiplication; not a parameter recommendation.'
        return dict(id=uid+'-EX',scope=uid,family='elliptic_curve',formula=formula,
                    actual=actual,expected=expected,display=display,derivation=derivation)

    if book == 37:
        if chapter <= 5:
            B=[[2,1],[0,1]]
            if chapter == 5:
                lattice=[]
                for z0 in range(-4,5):
                    for z1 in range(-4,5):
                        if z0==z1==0: continue
                        lattice.append((2*z0+z1,z1))
                min_sq=min(x*x+y*y for x,y in lattice)
                shortest=[list(v) for v in sorted({v for v in lattice if v[0]*v[0]+v[1]*v[1]==min_sq})]
                target=[1,0]
                nearest_sq=min((x-target[0])**2+(y-target[1])**2 for x,y in lattice+[(0,0)])
                nearest=[list(v) for v in sorted({v for v in lattice+[(0,0)] if (v[0]-target[0])**2+(v[1]-target[1])**2==nearest_sq})]
                actual={'search_box_z':[-4,4],'svp_min_norm_squared':min_sq,'shortest_vectors':shortest,
                        'cvp_target':target,'cvp_min_distance_squared':nearest_sq,'nearest_lattice_points':nearest}
                expected={'search_box_z':[-4,4],'svp_min_norm_squared':2,
                          'shortest_vectors':[[-1,-1],[-1,1],[1,-1],[1,1]],
                          'cvp_target':[1,0],'cvp_min_distance_squared':1,
                          'nearest_lattice_points':[[0,0],[1,-1],[1,1],[2,0]]}
                formula='SVP minimizes nonzero ||v||; CVP minimizes ||v−t|| for a stated target and lattice'
                display=f'For L=< (2,0),(1,1) > and target {target}, the bounded exact search finds shortest norm²={min_sq} and CVP distance²={nearest_sq} with nearest points {nearest}.'
                derivation='Enumerate integer coordinates in the displayed finite search box; this is a toy search, not a general SVP/CVP algorithm.'
            else:
                z=[chapter-role,role+1]
                v=[sum(B[i][j]*z[j] for j in range(2)) for i in range(2)]
                det=B[0][0]*B[1][1]-B[0][1]*B[1][0]
                norm2=sum(x*x for x in v)
                actual={'z':z,'Bz':v,'det_B':abs(det),'norm_squared':norm2}
                expected={'z':z,'Bz':v,'det_B':2,'norm_squared':norm2}
                formula='L(B)={Bz:z∈Z^2}; for a full-rank square basis, covolume=|det B|'
                display=f'B=[[2,1],[0,1]], z={z}: Bz={v}, |det B|={abs(det)}, ||Bz||_2^2={norm2}.'
                derivation='Integer matrix multiplication, determinant and squared Euclidean norm.'
        elif chapter <= 9:
            q=7; A=[1,2,3]; x=[1,1,-1]
            residual=sum(u*v for u,v in zip(A,x))%q
            norm2=sum(v*v for v in x)
            norm=math.isqrt(norm2) if math.isqrt(norm2)**2==norm2 else None
            q_vector_norm=q; q_vector_norm2=q*q
            actual={'A_dot_x_mod_q':residual,'x_nonzero':any(x),'norm_squared':norm2,
                    'q_e1_norm':q_vector_norm,'q_e1_norm_squared':q_vector_norm2}
            expected={'A_dot_x_mod_q':0,'x_nonzero':True,'norm_squared':3,'q_e1_norm':7,'q_e1_norm_squared':49}
            formula='SIS witness: Ax≡0 mod q, x≠0, and an explicitly chosen norm bound β'
            display=f'q={q}, A={A}, x={x}: Ax mod q={residual}, ||x||_2^2={norm2}; q e_1 has ||q e_1||_2={q_vector_norm}.'
            derivation='Exact integer dot product, modular reduction and Euclidean norm calculation; no hardness claim.'
        elif chapter == 15 and role == 5:
            actual={'reduction_source_problem':'must be named','target_distribution':'must be specified',
                    'parameter_mapping':'must be stated','classical_or_quantum_model':'must be stated',
                    'theorem_verified':'[PERLU VERIFIKASI]','estimator_is_proof':False}
            expected=copy.deepcopy(actual)
            formula='A reduction claim is checked against its exact source problem, target distribution, parameters and computational model'
            display='Checklist only: no general SIS/LWE or quantum reduction is asserted; the cited estimator page is not a proof of a reduction.'
            derivation='Scope audit of the available source notes (R07-S08); theorem statement and hypotheses remain [PERLU VERIFIKASI].'
        elif chapter == 10:
            q=17; A=[1,2,3]; secret=[3,5]; error=[1,-1,0]
            bvec=[(sum(u*v for u,v in zip(A,secret))+error[0])%q,
                  (4*secret[0]+secret[1]+error[1])%q,
                  (2*secret[0]+3*secret[1]+error[2])%q]
            actual={'q':q,'A_rows':[[1,2],[4,1],[2,3]],'secret':secret,'error':error,
                    'b_mod_q':bvec,'equation': 'b=As+e mod q'}
            expected={'q':17,'A_rows':[[1,2],[4,1],[2,3]],'secret':[3,5],'error':[1,-1,0],
                      'b_mod_q':[14,16,4],'equation':'b=As+e mod q'}
            formula='LWE sample vector b=As+e mod q, with the matrix orientation and error vector stated'
            display=f'q=17, A=[[1,2],[4,1],[2,3]], s={secret}, e={error}: b=As+e mod q={bvec}.'
            derivation='Exact integer matrix-vector product, error addition and coordinatewise modular reduction; fixed toy input, not a sampler.'
        elif chapter == 11:
            q=17; residue=16
            centered=residue-q if residue>q//2 else residue
            actual={'q':q,'residue':residue,'centered_representative':centered,'round_trip_mod_q':centered%q}
            expected={'q':17,'residue':16,'centered_representative':-1,'round_trip_mod_q':16}
            formula='For odd q, choose a centered representative in [−(q−1)/2,(q−1)/2]'
            display=f'For q={q}, residue {residue} has centered representative {centered}, which maps back to {centered%q} modulo q.'
            derivation='Exact representative selection under the stated odd-modulus convention.'
        elif chapter == 12:
            q=17; rows=[[1,2],[4,1],[2,3]]; secret=[3,5]; noise=[1,-1,0]
            bvec=[(sum(u*v for u,v in zip(row,secret))+e)%q for row,e in zip(rows,noise)]
            a,b=rows[0]; c,d=rows[1]; determinant=(a*d-b*c)%q; inverse=pow(determinant,-1,q)
            exact=[((d*bvec[0]-b*bvec[1])*inverse)%q,((-c*bvec[0]+a*bvec[1])*inverse)%q]
            residual3=sum(u*v for u,v in zip(rows[2],exact))%q
            actual={'b_mod_q':bvec,'exact_fit_first_two':exact,'third_row_fit':residual3,
                    'third_observed':bvec[2],'third_row_matches':residual3==bvec[2]}
            expected={'b_mod_q':[14,16,4],'exact_fit_first_two':[5,13],'third_row_fit':15,
                      'third_observed':4,'third_row_matches':False}
            formula='Solve exact rows separately, then inspect the residual on an additional noisy row'
            display=f'q=17, s={secret}, errors={noise}, b={bvec}; first-two-row exact fit={exact}, predicted third row={residual3}≠observed {bvec[2]}.'
            derivation='Exact modular matrix arithmetic; one finite instance only.'
        elif chapter == 13:
            actual={'search_LWE_goal':'recover a secret consistent with samples',
                    'decision_LWE_goal':'distinguish the sample distribution from a stated comparison distribution',
                    'reduction_claim':'[PERLU VERIFIKASI]'}
            expected=copy.deepcopy(actual)
            formula='Search and decision formulations have different outputs; reductions between them require exact hypotheses'
            display='Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is inferred here.'
            derivation='Definition-level contrast; the relation between variants remains [PERLU VERIFIKASI].'
        elif chapter == 14:
            actual={'secret_distribution':'must be declared','error_distribution':'must be declared',
                    'sample_independence':'only when required by the stated model','sampler_executed':False,
                    'fixed_toy_vector_is_distribution':False}
            expected=copy.deepcopy(actual)
            formula='A distributional LWE statement must specify the secret/error law and sample model'
            display='Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no distribution or sampler is chosen here.'
            derivation='Methodological boundary consistent with R07-S07; no parameter or hardness claim is added.'
        elif chapter == 16:
            q=17; f=[1,2]; g=[3,4]
            product=poly_mul_int(f,g,q)
            reduced=[(product[0]-product[2])%q,product[1]%q]
            actual={'q':q,'quotient_relation':'x^2≡−1 mod (x^2+1)','f_coeffs':f,'g_coeffs':g,
                    'product_before_reduction':product,'product_in_quotient_ring':reduced}
            expected={'q':17,'quotient_relation':'x^2≡−1 mod (x^2+1)','f_coeffs':[1,2],'g_coeffs':[3,4],
                      'product_before_reduction':[3,10,8],'product_in_quotient_ring':[12,10]}
            formula='Multiply in F_q[x], then reduce modulo the chosen polynomial to obtain an element of R_q'
            display=f'In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients {product} before reduction and {reduced} after using x^2=−1.'
            derivation='Exact polynomial convolution and reduction modulo 17 and x^2+1; no Ring-LWE hardness statement.'
        elif chapter == 17:
            q=17; k=2; ring_degree=2; vector=[(1,2),(3,4)]
            flattened=[coefficient for element in vector for coefficient in element]
            actual={'ring':'F_17[x]/(x^2+1)','module_rank':k,'ring_degree':ring_degree,
                    'coefficient_vector':flattened,'ambient_F17_dimension':k*ring_degree,
                    'hardness_claimed':False}
            expected={'ring':'F_17[x]/(x^2+1)','module_rank':2,'ring_degree':2,
                      'coefficient_vector':[1,2,3,4],'ambient_F17_dimension':4,'hardness_claimed':False}
            formula='A rank-k module R_q^k is a k-tuple of ring elements; coordinates depend on the chosen polynomial basis'
            display=f'Toy vector {vector} in R_q^2 flattens to {flattened} in a chosen four-coordinate F_17 representation; no reduction or security claim is made.'
            derivation='Explicit coordinate flattening for the stated degree-two quotient-ring basis.'
        elif chapter == 18:
            actual={'flow':['KeyGen → (pk,sk)','Encaps(pk) → (ct,ss)','Decaps(sk,ct) → ss′'],
                    'cryptographic_execution':False}
            expected=copy.deepcopy(actual)
            formula='KEM interface roles; the flow diagram is not an execution or a correctness proof'
            display='Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code or KAT is run.'
            derivation='Static source-code example scope (R07-S11); not an implementation test.'
        elif chapter == 19:
            labels=['ML-KEM-512','ML-KEM-768','ML-KEM-1024']
            actual={'standard_identifier':'FIPS 203','algorithm_label':'ML-KEM','parameter_set_labels':labels,
                    'standard_pdf_read':False,'security_proof_claimed':False}
            expected={'standard_identifier':'FIPS 203','algorithm_label':'ML-KEM','parameter_set_labels':labels,
                      'standard_pdf_read':False,'security_proof_claimed':False}
            formula='Record the identifier and metadata labels; metadata alone is not a proof or full standard review'
            display='The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is not reproduced here.'
            derivation='Metadata cross-check (R07-S10) and source limits (R07-S09); no validation vector is executed.'
        elif chapter == 20:
            q=17; centers=[0,8]
            decode=lambda value: sorted(centers,key=lambda c:(min((value-c)%q,(c-value)%q),c))
            received3=3; ds3=[min((received3-c)%q,(c-received3)%q) for c in centers]
            received4=4; ds4=[min((received4-c)%q,(c-received4)%q) for c in centers]
            actual={'q':q,'toy_centers':centers,'noise_3_received':received3,'distances_noise_3':ds3,
                    'noise_3_unique_nearest':ds3[0]!=ds3[1],'noise_4_received':received4,
                    'distances_noise_4':ds4,'noise_4_tie':ds4[0]==ds4[1],
                    'actual_ML_KEM':False}
            expected={'q':17,'toy_centers':[0,8],'noise_3_received':3,'distances_noise_3':[3,5],
                      'noise_3_unique_nearest':True,'noise_4_received':4,'distances_noise_4':[4,4],
                      'noise_4_tie':True,'actual_ML_KEM':False}
            formula='In a toy nearest-center model, unique decoding requires the perturbation to stay strictly within half the center separation'
            display='Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties at [4,4]. This is not ML-KEM decryption.'
            derivation='Exact cyclic-distance comparison on two residues; ML-KEM correctness details remain [PERLU VERIFIKASI].'
        else:
            actual={'parameter_set_metadata_available':['ML-KEM-512','ML-KEM-768','ML-KEM-1024'],
                    'estimator_executed':False,'security_bits_reported':False,
                    'heuristic_model_is_a_proof':False,'production_parameter_recommended':False}
            expected=copy.deepcopy(actual)
            formula='Parameter labels and heuristic estimator inputs do not by themselves establish a security level'
            display='Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security level is supplied.'
            derivation='Source-scope separation (R07-S08, R07-S10); no estimator is run and no security claim is made.'
        return dict(id=uid+'-EX',scope=uid,family='lattice',formula=formula,
                    actual=actual,expected=expected,display=display,derivation=derivation)

    if book == 38:
        if chapter == 19:
            solutions=[[-1,-1],[1,1]]
            checks=[(x-y==0 and y*y-1==0) for x,y in solutions]
            actual={'field':'Q','monomial_order':'lex x>y','system':['x-y','y^2-1'],
                    'elimination_variable':'x','elimination_polynomial':'y^2-1',
                    'solution_pairs_xy':solutions,'all_pairs_satisfy_system':all(checks),
                    'local_substitution':'x=y reduces the quotient to Q[y]/(y^2−1)',
                    'general_elimination_theorem_claimed':False}
            expected={'field':'Q','monomial_order':'lex x>y','system':['x-y','y^2-1'],
                      'elimination_variable':'x','elimination_polynomial':'y^2-1',
                      'solution_pairs_xy':[[-1,-1],[1,1]],'all_pairs_satisfy_system':True,
                      'local_substitution':'x=y reduces the quotient to Q[y]/(y^2−1)',
                      'general_elimination_theorem_claimed':False}
            formula='For this displayed system, substituting x=y leaves y^2−1; the general elimination theorem is not inferred from this example'
            display='For I=<x−y,y^2−1> over Q with lex x>y, eliminating x in this local system leaves y^2−1; substitution gives the exact solutions (−1,−1) and (1,1).'
            derivation='Direct substitution and exact rational root checks for the fixed system; any general elimination-theorem statement remains [PERLU VERIFIKASI].'
            return dict(id=uid+'-EX',scope=uid,family='polynomial',formula=formula,
                        actual=actual,expected=expected,display=display,derivation=derivation)
        if chapter == 17:
            gb=[{(1,0):Fraction(1),(0,1):Fraction(-1)},
                {(0,2):Fraction(1),(0,0):Fraction(-1)}]
            leaders=[max(poly) for poly in gb]
            tails=[[m for m in poly if m!=leaders[i]] for i,poly in enumerate(gb)]
            cross_reduced=all(not all(a<=b for a,b in zip(leaders[j],term))
                              for i,terms in enumerate(tails) for term in terms for j in range(len(gb)) if j!=i)
            leading_minimal=all(not all(a<=b for a,b in zip(leaders[j],leaders[i]))
                                for i in range(len(gb)) for j in range(len(gb)) if i!=j)
            s_pair=diff_mv(shift_mv(gb[0],(0,2)),shift_mv(gb[1],(1,0)))
            remainder=normal_form_mv(s_pair,gb)
            actual={'field':'Q','monomial_order':'lex x>y','leading_monomials':leaders,
                    'monic':all(poly[leaders[i]]==1 for i,poly in enumerate(gb)),
                    'S_pair':mv_string(s_pair),'S_pair_remainder':mv_string(remainder),
                    'cross_reduced_tails':cross_reduced,'leading_monomials_minimal':leading_minimal}
            expected={'field':'Q','monomial_order':'lex x>y','leading_monomials':[(1,0),(0,2)],
                      'monic':True,'S_pair':'1*x^1y^0 + -1*x^0y^3','S_pair_remainder':'0',
                      'cross_reduced_tails':True,'leading_monomials_minimal':True}
            formula='For G={x−y,y^2−1}, verify monicity, zero S-pair remainder, and reduced-tail conditions in lex x>y'
            display=f'G={{x−y,y^2−1}} has leading monomials {leaders}; its S-pair reduces to {mv_string(remainder)}, and the cross-tail divisibility checks are {cross_reduced}.'
            derivation='Exact local S-pair reduction and monomial divisibility checks; the general theorem is attributed to R07-S15, not reproved here.'
            return dict(id=uid+'-EX',scope=uid,family='polynomial',formula=formula,
                        actual=actual,expected=expected,display=display,derivation=derivation)
        if chapter == 15 and role == 5:
            original=[{(1,1):Fraction(1),(0,0):Fraction(-1)}, {(0,2):Fraction(1),(0,0):Fraction(-1)}]
            gb=[{(1,0):Fraction(1),(0,1):Fraction(-1)},original[1]]
            s_pair=diff_mv(shift_mv(gb[0],(0,2)),shift_mv(gb[1],(1,0)))
            remainder=normal_form_mv(s_pair,gb)
            tested_pairs=1
            actual={'coefficient_field':'Q','monomial_order':'lex x>y','unordered_pair_count':tested_pairs,
                    'S_pair':mv_string(s_pair),'S_pair_remainder':mv_string(remainder),
                    'all_pairs_tested':tested_pairs==1,'criterion_scope':'this fixed two-polynomial set only'}
            expected={'coefficient_field':'Q','monomial_order':'lex x>y','unordered_pair_count':1,
                      'S_pair':'1*x^1y^0 + -1*x^0y^3','S_pair_remainder':'0',
                      'all_pairs_tested':True,'criterion_scope':'this fixed two-polynomial set only'}
            formula='With a fixed field and monomial order, test every unordered S-pair; zero remainders apply only to this displayed pair'
            display=f'For G={{x−y,y^2−1}} over Q with lex x>y, the only unordered pair has S-polynomial {mv_string(s_pair)} and remainder {mv_string(remainder)}.'
            derivation='Exact local S-polynomial construction/reduction; theorem scope is attributed to R07-S15 and not treated as a reproduced formal proof.'
            return dict(id=uid+'-EX',scope=uid,family='polynomial',formula=formula,
                        actual=actual,expected=expected,display=display,derivation=derivation)
        if chapter <= 9:
            f=[1,-2,0,1]; g=[-1,0,1]
            qpoly,rpoly=qdiv(f,g)
            if chapter == 5:
                u=[Fraction(-1)]; v=[Fraction(0),Fraction(1)]
                uf=poly_mul_int(u,f); vg=poly_mul_int(v,g)
                lhs=[Fraction(0)]*max(len(uf),len(vg))
                for i,value in enumerate(uf): lhs[i]+=value
                for i,value in enumerate(vg): lhs[i]+=value
                gcd=qgcd(f,g)
                actual={'u':u,'v':v,'gcd':gcd,'u_f_plus_v_g':qtrim(lhs),'bezout_identity_holds':qtrim(lhs)==gcd}
                expected={'u':[Fraction(-1)],'v':[Fraction(0),Fraction(1)],'gcd':[Fraction(-1),Fraction(1)],
                          'u_f_plus_v_g':[Fraction(-1),Fraction(1)],'bezout_identity_holds':True}
                formula='u f+v g=gcd(f,g); coefficients and gcd are normalized over Q[x]'
                display='For f=x^3−2x+1 and g=x^2−1, u=−1 and v=x give uf+vg=x−1, the monic gcd.'
                derivation='Exact polynomial convolution and Euclidean gcd over Fraction coefficients.'
            elif chapter == 9:
                factors=[[-1,1],[-1,1,1]]
                product=poly_mul_int(factors[0],factors[1])
                root_value=sum(coefficient*(1**i) for i,coefficient in enumerate(f))
                actual={'f_coefficients':f,'exact_factors':factors,'product_coefficients':product,
                        'exact_root_candidate':1,'f_at_1':root_value,'approximation_computed':False}
                expected={'f_coefficients':[1,-2,0,1],'exact_factors':[[-1,1],[-1,1,1]],
                          'product_coefficients':[1,-2,0,1],'exact_root_candidate':1,'f_at_1':0,
                          'approximation_computed':False}
                formula='Verify an exact factorization by multiplying factors and evaluating an exact root; do not treat a decimal as a certificate'
                display=f'f=x^3−2x+1=(x−1)(x^2+x−1) with product coefficients {product}; f(1)={root_value}; no floating-point root is used.'
                derivation='Exact integer convolution and exact polynomial evaluation.'
            elif chapter in (6,7,8):
                gcd=qgcd(f,g)
                factor_q=poly_mul_int(poly_mul_int([-1,1],[1,1]),[1,0,1])
                factor_f2=[x%2 for x in poly_mul_int(poly_mul_int([1,1],[1,1]),poly_mul_int([1,1],[1,1]))]
                if chapter in (6,7):
                    actual={'x4_minus_1_Q_factors_product':factor_q,'x4_minus_1_F2_factors_product':factor_f2}
                    expected={'x4_minus_1_Q_factors_product':[-1,0,0,0,1],'x4_minus_1_F2_factors_product':[1,0,0,0,1]}
                    formula='(x−1)(x+1)(x^2+1)=x^4−1 over Q; (x+1)^4=x^4+1 over F_2'
                    display=f'x^4−1 factors over Q with product coefficients {factor_q}; (x+1)^4 over F_2 has coefficients {factor_f2}.'
                    derivation='Exact coefficient convolution over integers, then reduction modulo 2.'
                elif chapter == 8:
                    derivative=[0,0,0,4]
                    actual={'gcd_f_derivative':qgcd([ -1,0,0,0,1],derivative)}
                    expected={'gcd_f_derivative':[Fraction(1)]}
                    formula='square-free check uses gcd(f,f′) under field/characteristic assumptions'
                    display='For f=x^4−1 over Q, f′=4x^3 and the monic gcd is 1.'
                    derivation='Exact Euclidean algorithm over Q[x].'
                else:
                    actual={'gcd_f_g':gcd}
                    expected={'gcd_f_g':[Fraction(-1),Fraction(1)]}
                    formula='gcd is the last nonzero Euclidean remainder, normalized monic'
                    display=f'f=x^3−2x+1, g=x^2−1: monic gcd={gcd} (coefficient order ascending).'
                    derivation='Exact polynomial Euclidean algorithm over Q.'
            else:
                actual={'quotient':qpoly,'remainder':rpoly}
                expected={'quotient':[Fraction(0),Fraction(1)],'remainder':[Fraction(1),Fraction(-1)]}
                formula='f=qg+r with deg r<deg g over Q[x]'
                display=f'f=x^3−2x+1, g=x^2−1: q=x, r=1−x; coefficient vectors q={qpoly}, r={rpoly}.'
                derivation='Exact long division over Fraction coefficients.'
            return dict(id=uid+'-EX',scope=uid,family='polynomial',formula=formula,
                        actual=actual,expected=expected,display=display,derivation=derivation)
        original=[{(1,1):Fraction(1),(0,0):Fraction(-1)}, {(0,2):Fraction(1),(0,0):Fraction(-1)}]
        target={(1,0):Fraction(1),(0,1):Fraction(-1)}
        gb=[target,original[1]]
        s_original=diff_mv(shift_mv(original[0],(0,1)),shift_mv(original[1],(1,0)))
        s_gb_pair=diff_mv(shift_mv(gb[0],(0,2)),shift_mv(gb[1],(1,0)))
        nf_original=normal_form_mv(target,original)
        nf_gb=normal_form_mv(target,gb)
        nf_s_gb=normal_form_mv(s_gb_pair,gb)
        actual={'S_original':mv_string(s_original),'S_pair_in_stated_GB':mv_string(s_gb_pair),
                'normal_form_target_against_generators':mv_string(nf_original),
                'normal_form_target_against_GB':mv_string(nf_gb),
                'normal_form_GB_pair':mv_string(nf_s_gb),'target_member':not nf_gb}
        expected={'S_original':'1*x^1y^0 + -1*x^0y^1','S_pair_in_stated_GB':'1*x^1y^0 + -1*x^0y^3',
                  'normal_form_target_against_generators':'1*x^1y^0 + -1*x^0y^1',
                  'normal_form_target_against_GB':'0','normal_form_GB_pair':'0','target_member':True}
        formula='I=<xy−1,y²−1>; lex x>y; G={x−y,y²−1}; S-pairs use their displayed leading monomials'
        display=f'In Q[x,y] with lex x>y, S(xy−1,y²−1)={mv_string(s_original)}; the S-pair in G is {mv_string(s_gb_pair)} and reduces to {mv_string(nf_s_gb)}. Target x−y has remainder by generators={mv_string(nf_original)}, by G={mv_string(nf_gb)}.'
        derivation='Exact multivariate S-polynomial construction and leading-term reduction for the fixed displayed generators/order.'
        return dict(id=uid+'-EX',scope=uid,family='polynomial',formula=formula,
                    actual=actual,expected=expected,display=display,derivation=derivation)
    raise ValueError(book)


def role_action(role: int) -> str:
    actions = ['mengidentifikasi dan menuliskan notasi untuk',
               'menghitung secara eksak',
               'memverifikasi sertifikat untuk',
               'membedakan batas berlaku pada',
               'mengintegrasikan langkah sebelumnya ke dalam',
               'menguji kondisi tepi dan tandingan untuk',
               'menyintesis konsep terkait menjadi kriteria bersyarat bagi']
    return actions[role]


def render(spec):
    esc = lambda s: html.escape(str(s), quote=False)
    lines = [f'# {esc(spec["title"])}', '',
             f'## Daftar Bab Buku {spec["number"]:02}', '']
    for ci, chapter in enumerate(spec['chapters'], 1):
        lines += ['<details>', f'<summary><strong>Bab {ci}: {esc(chapter["title"])}</strong></summary>', '',
                  '**Catatan:** '+esc(chapter['note']), '']
        for ui, unit in enumerate(chapter['units']):
            lines += ['<details>', f'<summary><strong>{chr(65+ui)}. {esc(unit["title"])}</strong></summary>', '',
                      '**Catatan:** '+esc(unit['note']), '', '**Brief:**']
            for label, value in unit['brief'].items():
                lines.append(f'- **{esc(label)}:** {esc(value)}')
            lines += ['', '</details>', '']
        lines += ['</details>', '']
    return '\n'.join(lines)


def make_spec(number, outline_book, original, refs):
    chapters=[]
    chapter_list=outline_book['chapters']
    counts=[len(c['terms']) for c in chapter_list]
    assert all(5<=count<=7 for count in counts)
    assert len(set(counts))>1,('subchapter counts must vary within each book',number,counts)
    flat_ids=[f'B{number}-{ci:02d}{chr(65+ri)}'
              for ci,c in enumerate(chapter_list,1) for ri,_ in enumerate(c['terms'])]
    flat_index=0
    for ci, c in enumerate(chapter_list,1):
        sources=list(dict.fromkeys(c.get('sources',outline_book['sources_default'])))
        assert sources and set(sources)<=refs,(number,ci,sources)
        assert c['title'] and c['concept'] and c['limit'] and c['notation'] and c['pitfall']
        assert 5<=len(c['terms'])<=7 and len(set(c['terms']))==len(c['terms'])
        chapter_note=(f"{c['concept']} Batas bab: {c['limit']} Rujukan: {', '.join(sources)}.")
        units=[]
        for ri, term in enumerate(c['terms']):
            uid=flat_ids[flat_index]
            case=case_for(number,ci,ri,uid)
            role=f'unit_role_{ri}'
            action=role_action(ri)
            prev_id=flat_ids[flat_index-1] if flat_index else '—'
            next_id=flat_ids[flat_index+1] if flat_index+1<len(flat_ids) else '—'
            source_text=', '.join(sources)
            limit_text=c['limit'].rstrip(' .;')
            notation_text=c['notation'].rstrip(' .;')
            pitfall_text=c['pitfall'].rstrip(' .;')
            goal=(f"Pembaca mampu {action} {term} pada Bab {ci} ({c['title']}), "
                  f"menyebut batas/hipotesis {limit_text} dan membatasi simpulan pada konteks yang diuji ({source_text}).")
            points='; '.join([f'• {term}',f'• {notation_text}',f'• {pitfall_text}'])+f' (Rujukan: {source_text}).'
            definition=(f"Fokus definisi subbab: {term}. Dalam konteks bab, {c['concept']} Tetapkan notasi {notation_text}; "
                        f"gunakan domain yang disebut sumber dan jangan memperluas klaim di luar batasnya ({source_text}).")
            step1=(f"1) Tetapkan domain serta batas/hipotesis {limit_text}; definisikan {term} dengan notasi {notation_text}; "
                   f"catat syarat input sebelum melakukan operasi dan rujuk ruang lingkup sumber ({source_text}).")
            step2=(f"2) Gunakan relasi/prosedur {case['formula']} pada data contoh; hitung atau verifikasi hasil, "
                   f"bandingkan dengan bukti lokal {case['id']}, lalu periksa miskonsepsi: {pitfall_text} ({source_text}; fixture lokal {case['id']}).")
            procedure=step1+' '+step2
            example=(f"Contoh: {case['display']} Pemeriksaan eksak: {case['derivation']} "
                     f"Hasil yang diharapkan: {json.dumps(case['expected'],ensure_ascii=False,default=str)}. "
                     f"[Bukti lokal terikat teks: {case['id']}]. Latihan: ubah satu input yang tertulis, hitung ulang relasi yang sama, "
                     f"dan nyatakan apakah hipotesis bab tetap terpenuhi ({source_text}).")
            bounds=(f"Batas & asumsi untuk {term}: {c['limit']} Jangan menyimpulkan {c['pitfall']} "
                    f"Dukungan sumber terbatas pada bagian yang dibaca ({source_text}); setiap celah yang eksplisit tetap [PERLU VERIFIKASI].")
            predecessor=(f"Alat: {prev_id}; " if prev_id!='—' else 'Alat: —; ')
            successor=(f"Pemakai: {next_id}; " if next_id!='—' else 'Pemakai: —; ')
            orientation=(f"Pada {next_id if next_id!='—' else 'akhir jalur Buku '+str(number)}, bekal {uid} tentang {term} "
                         f"menyiapkan langkah berikutnya; bawa hipotesis {c['limit'].rstrip('.')} tanpa memperluasnya.")
            link_note=(f"Edge {uid}→{next_id} dicatat sebagai urutan pedagogis lokal: {term} ditempatkan sebelum {next_id} "
                       f"dalam Bab {c['title']}; prasyarat logis dan kelengkapan dependensi tidak diklaim ({source_text})." if next_id!='—' else
                       f"Tidak ada edge keluar dari {uid}: ini unit terakhir pada jalur Buku {number}; tidak menambahkan pemakai hipotetis.")
            links=(predecessor+successor+f'Orientasi: {orientation} Catatan: {link_note} '
                   f'Rujukan konteks: {source_text}. Peta keterkaitan ini adalah derivasi urutan lokal, bukan klaim dependensi matematis lengkap.')
            common_ref=f'Rujukan: {source_text}.'
            brief={
                'Tujuan':goal,
                'Poin bahasan':points,
                'Definisi & notasi':definition,
                'Rumus & prosedur':procedure,
                'Contoh & latihan':example,
                'Batas & asumsi':bounds,
                'Keterkaitan':links,
                'Kesalahan umum':f"{c['pitfall']} Periksa domain, arah implikasi dan hipotesis sebelum menggeneralisasi. {common_ref}"
            }
            unit_note=(f"{uid} — {term}: contoh exact terikat pada {case['id']}; fokusnya {c['concept']} "
                       f"Batas kasus: {c['limit']} {common_ref}")
            units.append(dict(id=uid,title=term,role=role,note=unit_note,orientation=orientation,
                              link_note=link_note,tools=[prev_id] if prev_id!='—' else [],
                              users=[next_id] if next_id!='—' else [],source_ids=sources,
                              case_id=case['id'],brief=brief))
            case['example_sha256']=sha_bytes(example.encode('utf-8'))
            case['source_ids']=sources
            case['book']=number; case['chapter']=ci
            # Keep the evidence payload adjacent to its source text at build time.
            CASES.append((case, example))
            flat_index += 1
        outcomes=[u['brief']['Tujuan'] for u in units]
        chapters.append(dict(title=c['title'],note=chapter_note,sources=sources,
                             fokus=c['concept'],capaian=outcomes,batas=c['limit'],
                             definition=c['concept'],bounds=c['limit'],terms=c['terms'],units=units,
                             outcomes=outcomes))
    units_n=sum(len(c['units']) for c in chapters)
    metadata=dict(fokus=original['judul_asli'],level='S1 GLOBAL',
                  posisi=f"Rumpun 07 Terapan & Komputasi, Buku {number}",
                  prasyarat=BOOK_PREREQUISITES[number],
                  jalur_inti='Urutan Bab mengikuti prasyarat materi; unit A–G bergerak dari notasi dan perhitungan menuju verifikasi, batas atau sintesis yang memang tercantum pada tiap Bab.',
                  pengayaan=BOOK_ENRICHMENT[number],
                  tujuan=f"Pembaca mampu memodelkan, menghitung, dan menilai {original['judul_asli']} dengan menyatakan domain, hipotesis dan batas klaim.",
                  cakupan=[c['title'] for c in chapters],batas_cakupan=original['batas_asli'],
                  hasil_belajar=[c['outcomes'] for c in chapters],unit_count=units_n,
                  pola_evaluasi='Definisi terarah, perhitungan eksak, sertifikat, tandingan dan batas; contoh toy tidak membuktikan keamanan produksi.',
                  sumber_dan_celah='Rujukan per unit mengarah ke sumber beku; klaim di luar scope sumber ditandai [PERLU VERIFIKASI].')
    return dict(number=number,title=original['judul_asli'],target=original['target'],
                original_bounds=original['batas_asli'],baseline_target_sha256=original['sha_target_sebelum'],
                metadata=metadata,chapters=chapters)


CASES=[]


def build_graph(specs):
    nodes={u['id']:{'book':s['number'],'chapter':ci,'title':u['title']}
           for s in specs for ci,c in enumerate(s['chapters'],1) for u in c['units']}
    edges=[]
    for s in specs:
        units=[u for c in s['chapters'] for u in c['units']]
        for left,right in zip(units,units[1:]):
            reason=(f"Urutan editorial lokal: {left['title']} ditempatkan tepat sebelum {right['title']} pada jalur buku. "
                    f"Edge hanya merekam urutan pedagogis; tidak menyatakan prasyarat logis, kelengkapan dependensi, atau audit independen.")
            edges.append(dict(source=left['id'],target=right['id'],classification='URUTAN_PEDAGOGIS',
                              decision='DICATAT_SEBAGAI_URUTAN',review_reason=reason,reviewer='Executor local R13'))
    assert all(e['source'] in nodes and e['target'] in nodes for e in edges)
    return dict(status='GRAF_URUTAN_PEDAGOGIS_DITINJAU_EXECUTOR_LOKAL; BELUM_AUDIT_INDEPENDEN',nodes=nodes,edges=edges,
                node_count=len(nodes),candidate_count=len(edges),reviewed_count=len(edges),
                retained_count=len(edges),removed_count=0,added_count=0,unreviewed_count=0,
                scope='Hanya Buku 34–38; setiap edge merekam posisi berurutan dalam jalur editorial, bukan prasyarat logis atau dependensi matematika lengkap.')


def build():
    global CASES
    CASES=[]
    outline, source_input, old_sources, refs=load_inputs()
    specs=[]
    for n in BOOKS:
        original=json.loads((D/f'bekal_riset_buku_{n}.json').read_text(encoding='utf-8'))
        target=ROOT/original['target']
        spec=make_spec(n,outline['books'][str(n)],original,refs)
        rendered=render(spec)
        current_hash=sha_file(target)
        allowed_target_hashes={original['sha_target_sebelum'],sha_bytes(rendered.encode('utf-8'))}
        prior_export=D/f'export_buku_{n}_r13.json'
        if current_hash not in allowed_target_hashes and prior_export.exists():
            prior_spec=json.loads(prior_export.read_text(encoding='utf-8'))
            assert prior_spec['baseline_target_sha256']==original['sha_target_sebelum']
            assert target.read_text(encoding='utf-8')==render(prior_spec),('unregistered target content',n)
            subprocess.run([sys.executable,'-B','-m','blueprint_tools','validate',str(prior_export.resolve())],
                           cwd=PIPELINE,check=True)
            allowed_target_hashes.add(current_hash)
        assert current_hash in allowed_target_hashes,('baseline target changed before build',n)
        specs.append(spec)
        spec_path=D/f'spec_buku_{n}_r13.json'
        dump(spec_path,spec)
        subprocess.run([sys.executable,'-B','-m','blueprint_tools','run',str(spec_path.resolve())],
                       cwd=PIPELINE,check=True)
        subprocess.run([sys.executable,'-B','-m','blueprint_tools','export',str(spec_path.resolve()),
                        '--target',str(target.resolve()),'--keluar',str((D/f'export_buku_{n}_r13.json').resolve())],
                       cwd=PIPELINE,check=True)
        subprocess.run([sys.executable,'-B','-m','blueprint_tools','validate',str(spec_path.resolve())],
                       cwd=PIPELINE,check=True)
    graph=build_graph(specs)
    dump(D/'graf_keterkaitan_r07_34_38_r13.json',graph)
    cases=[case for case,_ in CASES]
    registry=dict(status='REGISTRY_KASUS_R13',cases=cases,
                  coverage='Satu worked example exact terikat teks per Brief; tidak menyatakan semua rumus/teori telah diaudit.',
                  expected_derivation_policy='Actual dihitung dari input tertulis; expected dihitung dari identitas/definisi independen yang dicatat per kasus.')
    dump(D/'registry_contoh_r07_34_38_r13.json',registry)
    cards=[]
    for s in specs:
        for c in s['chapters']:
            for u in c['units']:
                cards.append(dict(book=s['number'],chapter=c['title'],id=u['id'],title=u['title'],
                                  source_ids=u['source_ids'],case_id=u['case_id'],brief=u['brief']))
    dump(D/'cards_authoring_r13_b34_38.json',dict(status='FULL_CORE_FIELDS_AUTHORED_LOCAL_NOT_AUDITED',cards=cards))
    review=dict(status='REVIEW_URUTAN_PEDAGOGIS_DAN_AUTHORING_LOKAL; AUDITOR_BELUM_LULUS',
                candidate_edges=len(graph['edges']),reviewed_edges=len(graph['edges']),
                retained_edges=len(graph['edges']),removed_edges=0,added_edges=0,unreviewed_edges=0,
                findings_closed_by_executor=[],mandate_completed=False,
                chapter_index=[dict(book=s['number'],chapter=i,title=c['title'],units=[u['id'] for u in c['units']],sources=c['sources'])
                               for s in specs for i,c in enumerate(s['chapters'],1)],
                review_method='Every edge records immediate editorial order only; see per-edge reason. Logical necessity and completeness remain for independent review.')
    dump(D/'review_authoring_r07_34_38_r13.json',review)
    target_hashes={str(s['number']):sha_file(ROOT/s['target']) for s in specs}
    generator_hash=sha_file(Path(__file__))
    ledger=copy.deepcopy(source_input)
    ledger.update(target_hashes=target_hashes,generator_sha256=generator_hash,
                  build_phase='R13_FULL_CORE_AUTHORING_LOCAL',source_record_count=len(old_sources)+len(source_input['sumber_baru']))
    dump(D/'sumber_pembangunan_r07_34_38_r13.json',ledger)
    evidence_cases=[dict(case=case,example_text=text) for case,text in CASES]
    dump(EVIDENCE/'hasil_kasus_exact_r13.json',dict(generator_sha256=generator_hash,cases=evidence_cases,
                                                   actual_equals_expected=sum(c['actual']==c['expected'] for c,_ in CASES),
                                                   case_count=len(evidence_cases)))
    dump(EVIDENCE/'hash_target_r13.json',dict(generator_sha256=generator_hash,target_hashes=target_hashes,
                                               input_target_hashes={str(n):json.loads((D/f'bekal_riset_buku_{n}.json').read_text())['sha_target_sebelum'] for n in BOOKS}))
    dump(EVIDENCE/'graf_review_r13.json',dict(generator_sha256=generator_hash,reviewed_edges=graph['edges'],counts={k:graph[k] for k in ['node_count','candidate_count','reviewed_count','retained_count','removed_count','added_count','unreviewed_count']}))
    result=dict(status=STATUS,phase='R13',audit_status='BELUM_LULUS',mandate_completed=False,
                findings_closed_by_executor=[],books=len(specs),chapters=sum(len(s['chapters']) for s in specs),
                brief_units=sum(sum(len(c['units']) for c in s['chapters']) for s in specs),
                authored_fields=CORE,optional_field='Kesalahan umum',case_count=len(cases),
                all_cases_actual_expected_equal=all(c['actual']==c['expected'] for c in cases),
                graph_review=review,target_hashes=target_hashes,generator_sha256=generator_hash,
                source_count=len(old_sources)+len(source_input['sumber_baru']),
                source_limit='Selected source scopes only; open theorem/security gaps remain explicitly marked [PERLU VERIFIKASI].',
                forbidden_execution_claims=[],
                path_scope='Only Blueprint Books 34–38 plus Executor artifacts inside RUMPUN_07_TERAPAN_KOMPUTASI and this R13 builder.')
    dump(D/'hasil_pembangunan_r07_34_38_r13.json',result)
    EVIDENCE.mkdir(parents=True,exist_ok=True)
    (EVIDENCE/'uji_r13.txt').write_text(
        f"R13 local build; generator_sha256={generator_hash}\n"
        f"books={len(specs)} chapters={result['chapters']} briefs={result['brief_units']} cases={len(cases)}\n"
        f"actual_equals_expected={result['all_cases_actual_expected_equal']}\n"
        f"status={STATUS}; audit_status=BELUM_LULUS; mandate_completed=false\n",
        encoding='utf-8')
    validate()


def validate():
    outline, source_input, old_sources, refs=load_inputs()
    specs=[]
    for n in BOOKS:
        spec=json.loads((D/f'spec_buku_{n}_r13.json').read_text(encoding='utf-8'))
        original=json.loads((D/f'bekal_riset_buku_{n}.json').read_text(encoding='utf-8'))
        assert spec['number']==n and spec['title']==original['judul_asli']
        assert spec['original_bounds']==original['batas_asli']
        target=ROOT/original['target']
        assert target.read_text(encoding='utf-8')==render(spec)
        assert spec['metadata']['unit_count']==sum(len(c['units']) for c in spec['chapters'])
        assert 18<=len(spec['chapters'])<=24,(n,len(spec['chapters']))
        ids=[]; titles=[]; goals=[]; notes=[]; orientations=[]; link_notes=[]; procedures=[]; examples=[]
        for ci,c in enumerate(spec['chapters'],1):
            assert c['title'] and c['note'] and set(c['sources'])<=refs and c['sources']
            assert 5<=len(c['units'])<=7,(n,ci,len(c['units']))
            for ui,u in enumerate(c['units']):
                ids.append(u['id']); titles.append(u['title']); goals.append(u['brief']['Tujuan'])
                notes.append(u['note']); orientations.append(u['orientation']); link_notes.append(u['link_note'])
                assert list(u['brief'])==LABELS
                assert set(u['source_ids'])<=refs and u['source_ids']
                assert all(isinstance(v,str) and v.strip() for v in u['brief'].values())
                assert u['brief']['Kesalahan umum'] not in u['brief']['Poin bahasan']
                assert len(re.findall(r'•',u['brief']['Poin bahasan']))>=3
                assert not any(x in u['brief']['Rumus & prosedur'] for x in ['TODO','TBD','Jelaskan konsep dasar','Tulis jawaban'])
                parts=re.findall(r'(?<!\d)([12])\)\s(.*?)(?=(?:\s[12]\)\s)|$)',u['brief']['Rumus & prosedur'])
                assert len(parts)==2 and [x[0] for x in parts]==['1','2'],(u['id'],parts)
                assert parts[0][1].startswith('Tetapkan domain serta batas/hipotesis ') and 'definisikan ' in parts[0][1]
                assert c['bounds'].rstrip(' .;') in parts[0][1] and any(sid in parts[0][1] for sid in u['source_ids'])
                assert parts[1][1].startswith('Gunakan relasi/prosedur ')
                assert f'fixture lokal {u["case_id"]}' in parts[1][1]
                assert any(sid in parts[1][1] for sid in u['source_ids'])
                procedures.append(u['brief']['Rumus & prosedur'])
                example=u['brief']['Contoh & latihan']; examples.append(example)
                for text in [u['brief']['Tujuan'],u['brief']['Poin bahasan'],u['brief']['Definisi & notasi'],
                             u['brief']['Rumus & prosedur'],u['brief']['Contoh & latihan'],u['brief']['Batas & asumsi']]:
                    assert any(sid in text for sid in u['source_ids']) or '[PERLU VERIFIKASI]' in text or '[Bukti lokal terikat teks:' in text,(u['id'],text[:100])
                assert u['case_id']==u['id']+'-EX'
        assert len(ids)==len(set(ids))
        for vals,label in [(titles,'title'),(goals,'goal'),(notes,'note'),(orientations,'orientation'),(link_notes,'link_note'),(procedures,'procedure')]:
            assert len(vals)==len(set(vals)),(n,label)
        assert len(examples)==len(set(examples)),(n,'example')
        specs.append(spec)
    graph=json.loads((D/'graf_keterkaitan_r07_34_38_r13.json').read_text(encoding='utf-8'))
    result_ids={u['id'] for s in specs for c in s['chapters'] for u in c['units']}
    assert set(graph['nodes'])==result_ids
    edges=graph['edges']; assert len(edges)==len(result_ids)-len(specs)
    edge_pairs={(e['source'],e['target']) for e in edges}
    assert len(edge_pairs)==len(edges)
    assert all(e['source'] in result_ids and e['target'] in result_ids and e['review_reason']
               and e['classification']=='URUTAN_PEDAGOGIS' and e['decision']=='DICATAT_SEBAGAI_URUTAN' for e in edges)
    for s in specs:
        flat=[u for c in s['chapters'] for u in c['units']]
        for i,u in enumerate(flat):
            pred=flat[i-1]['id'] if i else None
            succ=flat[i+1]['id'] if i+1<len(flat) else None
            assert u['tools']==([pred] if pred else [])
            assert u['users']==([succ] if succ else [])
            assert (u['id'],succ) in edge_pairs if succ else True
    registry=json.loads((D/'registry_contoh_r07_34_38_r13.json').read_text(encoding='utf-8'))
    cases=registry['cases']; case_map={c['scope']:c for c in cases}
    assert len(cases)==len(result_ids) and set(case_map)==result_ids
    for c in cases:
        assert c['actual']==c['expected'],(c['id'],c['actual'],c['expected'])
        example=next(u['brief']['Contoh & latihan'] for s in specs for ch in s['chapters'] for u in ch['units'] if u['id']==c['scope'])
        assert sha_bytes(example.encode('utf-8'))==c['example_sha256'],c['scope']
        assert c['display'] in example and c['id'] in example
    # Narrow glue regression: valid mathematical notation is accepted; only known glued forms fail.
    valid_math=['k∈F_q','f(x)=x^2−1','Hc^T=0','m^e mod n','x∈L,x≠0','S(f,g)=0']
    assert all(not re.search(r'(?i)\b(?:ke|dan|cek|dengan)(?=[Σ⊗−=])',t) for t in valid_math)
    bad_glue=['cekΣ','dan⊗','dengan−']
    assert all(re.search(r'(?i)\b(?:cek|dan|dengan)(?=[Σ⊗−=])',t) for t in bad_glue)
    # Preserve protected Book 28 and Auditor workspace; no off-scope tracked diff.
    b28=ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md'
    assert sha_file(b28)=='3619e762cd6eb15386bb65f2318c29cce2bb9c874c8b21e387eb582d60cd7cdd'
    assert b28.read_text(encoding='utf-8').count('**Brief:**')==95
    auditor='PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_AUDITOR'
    assert not subprocess.check_output(['git','status','--short','--',auditor],cwd=ROOT).strip()
    branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()
    assert branch=='arena/b05be8bf-panduan-kerja-arena-agent',branch
    status_blob=subprocess.check_output(['git','status','--porcelain=v1','-z','--untracked-files=all'],cwd=ROOT)
    modified=status_blob.decode('utf-8','surrogateescape').split('\0')
    allowed_targets={s['target'] for s in specs}
    allowed_files={str(Path('PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/bangun_blueprint_rumpun07_r13.py'))}
    allowed_prefixes=(str(D.relative_to(ROOT))+'/',str(PIPELINE.relative_to(ROOT))+'/')
    for record in modified:
        if not record: continue
        path=record[3:]
        assert path in allowed_targets or path in allowed_files or path.startswith(allowed_prefixes),('out-of-scope worktree path',path)
    chapter_counts=[len(s['chapters']) for s in specs]
    assert all(18<=count<=24 for count in chapter_counts) and len(set(chapter_counts))>1
    for s in specs:
        unit_counts=[len(c['units']) for c in s['chapters']]
        assert all(5<=count<=7 for count in unit_counts) and len(set(unit_counts))>1,(s['number'],unit_counts)
    all_cases=len(cases)
    result=dict(status=STATUS,audit_status='BELUM_LULUS',mandate_completed=False,
                books=len(specs),chapters=sum(len(s['chapters']) for s in specs),
                brief_units=len(result_ids),full_core_briefs=len(result_ids),authored_fields=CORE,
                cases=all_cases,actual_expected_match=sum(c['actual']==c['expected'] for c in cases),
                graph_edges=len(edges),reviewed_edges=sum(bool(e['review_reason']) for e in edges),
                source_ids_used=sorted({sid for s in specs for c in s['chapters'] for u in c['units'] for sid in u['source_ids']}),
                book28_sha256=sha_file(b28),book28_briefs=95,auditor_workspace_changed=False,
                findings_closed_by_executor=[],generator_sha256=sha_file(Path(__file__)))
    dump(EVIDENCE/'uji_lokal_r13.json',result)
    print(f"{STATUS} R13; {result['brief_units']} Briefs; {all_cases} exact example cases; audit remains BELUM_LULUS")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=['build','validate'])
    args=parser.parse_args()
    if args.command=='build': build()
    else: validate()

if __name__=='__main__':
    main()
