"""Incremental R09 repair: immutable R08 inputs, no claims of full T1-T9 completion."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import bangun_r06_lanjutan_r08 as prior

W,D,ROOT=prior.W,prior.D,prior.ROOT
INPUT='efbf240fc3694f99fb8854a9651c4bc2df35ecca'
AUDITOR='6dbec1258c4a736df294b250c1fde254dca54722'
MATH=re.compile(r'[=≤≥<>∧∨⊕⊗√∑∈⊆→↦−·±×²³ⁿᵀΑ-ω0-9]')
GLUED=re.compile(r'\b(ke|dengan|cek|dan|jika|maka|sehingga|untuk|ialah|adalah|memberi|memperoleh|menjadi|karena)(?=[(Σ⊗−=])',re.I)
FORBIDDEN=('ke(','dengan−','cekΣ','dan(', ',(', '⊗(')
sha,dump=prior.sha,prior.dump


def format_text(t):
    t=prior.clean(t)
    t=GLUED.sub(lambda m:m.group(0)+' ',t)
    return t.replace('⊗(', '⊗ (')


def authoring():
    return json.loads((D/'cards_authoring_r09.json').read_text())


def procedures():
    out={}
    for line in (D/'cards_prosedur_r09.txt').read_text().splitlines():
        if not line or line.startswith('#'):continue
        uid,a,b=line.split(' | ')
        assert uid not in out and all(len(x)>90 and MATH.search(x) for x in (a,b))
        out[uid]=[format_text(a),format_text(b)]
    return out


def specs():
    ss=[json.loads((D/f'spec_buku_{n}_r08.json').read_text()) for n in range(29,34)]
    authored=authoring();ops=procedures()
    for s in ss:
        for c in s['chapters']:
            for key in ('note','definition','bounds'):c[key]=format_text(c[key])
            for u in c['units']:
                uid=u['id']
                for key in u['brief']:u['brief'][key]=format_text(u['brief'][key])
                for key in ('note','orientation','link_note'):u[key]=format_text(u[key])
                if uid in authored:
                    p=authored[uid]
                    for key in prior.old.LABELS:
                        if key in p:u['brief'][key]=format_text(p[key])
                    u.update(note=p['note'],orientation=p['orientation'],link_note=p['check'])
                if uid in ops:u['brief']['Rumus & prosedur']='1) '+ops[uid][0]+' 2) '+ops[uid][1]
                # Typed sentinel means no edge in the current graph, NOT verified mathematical non-use.
                u['orientation']=u['orientation'].replace('Lanjutkan dengan ', 'Selanjutnya, ').rstrip('. ')
                tools=', '.join(u['tools']) or '—'
                users=', '.join(u['users']) or '—'
                u['brief']['Keterkaitan']='; '.join(['Alat: '+tools,'Pemakai: '+users,
                    'Orientasi: '+u['orientation'],'Catatan: '+u['link_note']])
                if uid=='B31-12D':u['brief']['Definisi & notasi']=u['brief']['Definisi & notasi'].replace('di=dim Vi','d_i = dim V_i')
                if uid=='B33-06D':u['brief']['Batas & asumsi']='L lattice tak kosong; A⊆L tak kosong dan setiap Si adalah sublattice yang memuat A. Irisan keluarga indeks kosong ditafsirkan sebagai L.'
            c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
        s['metadata']['hasil_belajar']=[c['outcomes'] for c in s['chapters']]
    prior.old.check(ss)
    return ss


def new_cases(ss):
    """Actual is parsed from the worked example; expected is evaluated from its definition.

    These anchored regexes intentionally fail when the claimed calculation changes.
    They do not use the presence of arbitrary small-number substrings as coverage.
    """
    text={u['id']:u['brief']['Contoh & latihan'] for s in ss for c in s['chapters'] for u in c['units']}
    required_inputs={
        'B29-01A':['b(x, y)=x1y2+2x2y1'],
        'B29-01B':['b(x, y)=xy'],
        'B29-01C':['t(x, y, z)=x1y2z1','((2, 1), (0, 3), (5, 4))'],
        'B29-01D':['B=[[1, 2], [0, 3]]','b((2, 1), (1, 4))'],
        'B29-02A':['v=5e1−7e2+2e3'],
        'B29-02B':['φ=2ε1−ε2','v=3e1+5e2'],
        'B29-02C':['v=2e1−e2'],
        'B29-02D':['[[1, 2], [0, 3]]'],
        'B29-02E':['h(v, w)=conj(v)w','φ(z)=z']}
    for uid, literals in required_inputs.items():
        assert all(literal in text[uid] for literal in literals),('fixture input changed',uid)
    out=[]
    def add(uid,operation,pattern,expected,definition):
        m=re.search(pattern,text[uid]);assert m,(uid,pattern)
        actual=[int(x.replace('−','-')) for x in m.groups()]
        expected=list(expected)
        assert actual==expected,(uid,actual,expected)
        out.append(dict(id=uid+'-'+operation,scope=uid,actual=actual,expected=expected,
            example_sha256=__import__('hashlib').sha256(text[uid].encode()).hexdigest(),
            claim_regex=pattern,expected_derivation=definition))
    add('B29-01A','bilinear-value',r'b\(\(1,\s*2\),\s*\(3,\s*4\)\)=(\d+)',[1*4+2*2*3], 'b(x,y)=x1*y2+2*x2*y1, x=(1,2), y=(3,4)')
    add('B29-01B','joint-additivity',r'b\(\(1,\s*0\)\+\(0,\s*1\)\)=(\d+)',[(1+0)*(0+1)],'Multiply the coordinates of (1,0)+(0,1)')
    add('B29-01C','trilinear-value',r'bernilai (\d+) pada',[2*3*5], 't(x,y,z)=x1*y2*z1, x=(2,1), y=(0,3), z=(5,4)')
    A=((1,2),(0,3));x=(2,1);y=(1,4)
    add('B29-01D','matrix-bilinear',r'\)=(\d+) melalui',[sum(x[i]*A[i][j]*y[j] for i in range(2) for j in range(2))], 'Double sum x_i*A_ij*y_j over two coordinates')
    v=(5,-7,2)
    add('B29-02A','dual-coordinates',r'ε2\(v\)=(−?\d+) dan 2ε1\(v\)\+ε3\(v\)=(\d+)',[v[1],2*v[0]+v[2]], 'Coordinate functional ε_i(v)=v_i on Q^3')
    ev=lambda coefficients,vector:sum(a*b for a,b in zip(coefficients,vector))
    add('B29-02B','evaluation-scaling',r'ev\(φ,\s*v\)=(\d+), sedangkan ev\(3φ,\s*v\)=(\d+)',[ev((2,-1),(3,5)),ev((6,-3),(3,5))], 'Exact dot product of covector coefficients and vector coordinates')
    add('B29-02C','double-dual',r'J\(v\)\(3ε1\+4ε2\)=(\d+)',[ev((3,4),(2,-1))], 'J(v)(phi)=phi(v), using phi=(3,4) and v=(2,-1)')
    add('B29-02D','transpose-pullback',r'f\*\(ε2\)=(\d+)ε2 dan f\*\(ε1\)=ε1\+(\d+)ε2',[A[1][1],A[0][1]],'Entries of A transpose from evaluation on standard basis vectors')
    # Gaussian integers are encoded as integer pairs, not floating-point complex numbers.
    t=text['B29-02E'];assert re.search(r'h\(i,\s*1\)=−i tetapi φ\(i\)=i',t)
    actual=[[0,-1],[0,1]];z=(0,1);expected=[[z[0],-z[1]],list(z)]
    out.append(dict(id='B29-02E-Hermitian-versus-linear',scope='B29-02E',actual=actual,expected=expected,
        example_sha256=__import__('hashlib').sha256(t.encode()).hexdigest(),
        expected_derivation='h(z,1)=conj(z), phi(z)=z at Gaussian integer z=(0,1)',
        claim_regex=r'h\(i,\s*1\)=−i tetapi φ\(i\)=i'))
    assert all(c['actual']==c['expected'] for c in out)
    return out


def graph(ss):
    g=prior.old.check(ss)
    g.update(role='Legacy candidates; unchanged topology is NOT a completed necessity review.',
        edge_classification='UNREVIEWED_LEGACY_CANDIDATES',verified_prerequisite_edge_count=None,
        unreviewed_legacy_edge_count=len(g['edges']),reading_order_review_status='NOT_COMPLETED')
    return g


def output_paths(ss):
    return [ROOT/s['target'] for s in ss]+[D/f'{kind}_buku_{n}_r09.json' for n in range(29,34) for kind in ('spec','export')]+[D/(stem+'_r09.json') for stem in ('graf_keterkaitan_r06_29_33','registry_contoh_r06_29_33','review_authoring_r06_29_33','sumber_pembangunan_r06_29_33','hasil_pembangunan_r06_29_33')]


def build():
    prior.old.protected();ss=specs()
    for s in ss:
        for kind in ('spec','export'):dump(D/f'{kind}_buku_{s["number"]}_r09.json',s)
        (ROOT/s['target']).write_text(prior.old.render(s))
    dump(D/'graf_keterkaitan_r06_29_33_r09.json',graph(ss))
    registry=json.loads((D/'registry_contoh_r06_29_33_r08.json').read_text())
    registry['cases']+=new_cases(ss)
    registry['coverage_limit']='Only appended scoped cases test selected R08/R09 worked claims. Historical745 are not coverage of all authored examples.'
    dump(D/'registry_contoh_r06_29_33_r09.json',registry)
    hashes={str(s['number']):sha(ROOT/s['target']) for s in ss}
    for name in ('review_authoring_r06_29_33','sumber_pembangunan_r06_29_33','hasil_pembangunan_r06_29_33'):
        value=json.loads((D/(name+'_r08.json')).read_text())
        value.update(target_hashes=hashes,generator_sha256=sha(__file__),input_snapshot=INPUT,
            repair_phase='R09_PARSIAL_T1_T9',audit_reference_commit=AUDITOR,
            repair_cards_hashes={p.name:sha(p) for p in [D/'cards_authoring_r09.json',D/'cards_prosedur_r09.txt']})
        value.setdefault('verification_phases',[]).append(dict(phase='R09_PARSIAL',input_commit=INPUT,
            historical_input_sha256=sha(D/(name+'_r08.json')),new_mathematical_source_downloads=False,
            limitations='No completed graph review; only incremental authoring and selected new numeric tests.'))
        if name.startswith('review'):
            value['chapter_index']=[dict(book=s['number'],chapter=i,title=c['title'],bounds=c['bounds'],
                units=[u['id'] for u in c['units']],evidence=c['evidence'])
                for s in ss for i,c in enumerate(s['chapters'],1)]
            value.update(status='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R09',repair_review=dict(
                new_full_authoring_units=len(authoring()),new_procedure_units=len(procedures()),
                findings_closed_by_executor=0,mandate_completed=False))
        if name.startswith('hasil'):
            value.update(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',phase='R09_PARSIAL',export_independent=False,
                fixtures=len(registry['cases']),idempotent_files=len(output_paths(ss)),
                negative_mutants_rejected=['root-prose','word-symbol-glue','wrong-new-example-claim','lost-critical-anchor','fixture-definition-drift'],
                negative_mutants_rejected_provenance='uji_perbaikan_r09.py; historical mutant counts not inherited.',
                mandate_completed=False)
            for s in ss:value['books'][str(s['number'])]['target_sha256']=hashes[str(s['number'])]
        dump(D/(name+'_r09.json'),value)
    validate()


def check_unit(u):
    for v in u['brief'].values():
        assert not any(t in v for t in FORBIDDEN),(u['id'],'literal gluing')
        assert not GLUED.search(v),(u['id'],'word-symbol gluing')
    kt=u['brief']['Keterkaitan']
    assert not re.search(r'\.\s*;\s*Catatan:',kt)
    assert 'Lanjutkan dengan ' not in u['orientation']
    slots={x.split(':',1)[0]:x.split(':',1)[1].strip() for x in re.split(r'; (?=Alat:|Pemakai:|Orientasi:|Catatan:)',kt)}
    assert set(slots)=={'Alat','Pemakai','Orientasi','Catatan'}
    pattern=r'—|B(?:29|30|31|32|33)-\d{2}[A-G](?:, B(?:29|30|31|32|33)-\d{2}[A-G])*'
    assert re.fullmatch(pattern,slots['Alat']),('non-ID Alat',u['id'])
    assert re.fullmatch(pattern,slots['Pemakai']),('non-ID Pemakai',u['id'])


def validate():
    ss=specs();prior.old.protected()
    for s in ss:
        assert (ROOT/s['target']).read_text()==prior.old.render(s)
        for kind in ('spec','export'):assert json.loads((D/f'{kind}_buku_{s["number"]}_r09.json').read_text())==s
    assert json.loads((D/'graf_keterkaitan_r06_29_33_r09.json').read_text())==graph(ss)
    hashes={str(s['number']):sha(ROOT/s['target']) for s in ss}
    for stem in ('review_authoring_r06_29_33','sumber_pembangunan_r06_29_33','hasil_pembangunan_r06_29_33'):
        o=json.loads((D/(stem+'_r09.json')).read_text());assert o['target_hashes']==hashes and o['generator_sha256']==sha(__file__)
    registry=json.loads((D/'registry_contoh_r06_29_33_r09.json').read_text())
    historical=json.loads((D/'registry_contoh_r06_29_33_r08.json').read_text())['cases']
    assert registry['cases']==historical+new_cases(ss)
    assert len({c['id'] for c in registry['cases']})==len(registry['cases'])
    assert all(c['actual']==c['expected'] for c in registry['cases'])
    for s in ss:
        for c in s['chapters']:
            for u in c['units']:
                check_unit(u)
    print('PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R09 PARSIAL; full_authoring_added=',len(authoring()),'procedures_rewritten=',len(procedures()),'new_claim_tests=',len(new_cases(ss)))
    return ss


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);args=p.parse_args()
    (build if args.command=='build' else validate)()
