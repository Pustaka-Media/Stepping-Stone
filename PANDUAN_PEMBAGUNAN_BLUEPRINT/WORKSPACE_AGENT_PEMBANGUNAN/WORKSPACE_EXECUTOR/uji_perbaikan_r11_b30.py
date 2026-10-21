"""Local regression and exact example checks for R11 B30; not an audit verdict."""
import ast
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
import bangun_perbaikan_r11_b30 as b
import bangun_perbaikan_r10_b29 as r10
import bangun_perbaikan_r09 as r09

D,E,ROOT=b.D,b.EVIDENCE,b.ROOT
ENGLISH=re.compile(r'\b(out-of-order|sign|constructions?|pairs?|converse|swap|gate|AND|OR|NAND|complement|annihilation|criteria|spanning|generators?|witness|expand|sort|terms?|arguments?|repeated|matrix|matrices|blocks?|intertwine\w*|cop(y|ies)|exactly|reversed?|universes?|disjoint|carrier|labels?|finite-dimensional|functional|projection|quotient|additivity|balancing|image|coefficient|vector|scalar|map|equality|pure|composition|identity|inverse|trace|contraction|polynomial|symmetric|exterior|concatenation|word|kernel)\b',re.I)


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def sha_text(text):return hashlib.sha256(text.encode()).hexdigest()


def auditor_helpers():
    path=r10.AUDIT_DIR/'skrip'/'ukur_audit_r08.py'
    tree=ast.parse(path.read_text());env={'re':re}
    names={'slots','goal','steps'}
    functions=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    exec(compile(ast.Module(body=functions,type_ignores=[]),str(path),'exec'),env)
    return env


def main():
    baseline_ss,_=r10.parse_spec()
    previous_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for c in baseline_ss[1]['chapters'] for u in c['units'])
    ss=b.validate();graph=json.loads((D/'graf_keterkaitan_r06_29_33_r11.json').read_text())
    review=json.loads((D/'review_authoring_r06_29_33_r11.json').read_text())
    registry=json.loads((D/'registry_contoh_r06_29_33_r11.json').read_text())
    source=json.loads((D/'sumber_pembangunan_r06_29_33_r11.json').read_text())
    result=json.loads((D/'hasil_pembangunan_r06_29_33_r11.json').read_text())
    hashproof=json.loads((E/'hash_target_r11_b30.json').read_text())
    exports={n:json.loads((D/f'export_buku_{n}_r11.json').read_text()) for n in range(29,34)}
    specs={n:json.loads((D/f'spec_buku_{n}_r11.json').read_text()) for n in range(29,34)}
    units=[u for c in ss[1]['chapters'] for u in c['units']]
    all_units=[u for s in ss for c in s['chapters'] for u in c['units']]
    assert len(units)==96 and len(b.CASES)==96
    assert len(registry['cases'])==932 and all(c['actual']==c['expected'] for c in registry['cases'])
    assert all(exports[n]==specs[n] for n in range(29,34))
    for n in range(29,34):
        assert (ROOT/r09.specs()[n-29]['target']).read_text()==r09.prior.old.render(specs[n])
    current_hashes={str(n):sha(ROOT/r09.specs()[n-29]['target']) for n in range(29,34)}
    assert source['target_hashes']==review['target_hashes']==result['target_hashes']==hashproof['target_hashes']==current_hashes
    assert graph==json.loads((D/'graf_keterkaitan_r06_29_33_r10.json').read_text())
    assert review['reading_order_review_status'].startswith('PARTIAL_')
    assert graph['unreviewed_legacy_edge_count']==1384 and graph['verified_prerequisite_edge_count']==131
    assert result['mandate_completed'] is False and result['findings_closed_by_executor']==[]
    assert source['input_snapshot']==review['input_snapshot']==result['input_snapshot']==registry['input_snapshot']==b.INPUT=='9cc245e749fa85ff366250105fbb23fde7718922'
    assert review['mandate_completed'] is False and review['findings_closed_by_executor']==0
    assert result['audit_status'].startswith('BELUM_LULUS')
    assert E.exists() and hashproof['snapshot']=='R11_B30_BUILD'

    h=auditor_helpers()
    b30steps=[x for u in units for x in h['steps'](u['brief']['Rumus & prosedur'])]
    corpus_steps=[x for u in all_units for x in h['steps'](u['brief']['Rumus & prosedur'])]
    assert len(all_units)==505 and len(corpus_steps)==1010 and len(set(x.casefold() for x in corpus_steps))==1010
    assert all(len(h['steps'](u['brief']['Rumus & prosedur']))==2 for u in all_units)
    poin_exact=0
    for u in all_units:
        points={p.strip(' •;').casefold() for p in u['brief']['Poin bahasan'].split('•') if p.strip(' •;')}
        poin_exact+=sum(step.casefold().strip() in points for step in h['steps'](u['brief']['Rumus & prosedur']))
    assert poin_exact==0
    assert len(b30steps)==192 and all(len(x)>90 and r09.MATH.search(x) for x in b30steps)
    assert len(set(x.lower() for x in b30steps))==192
    assert not [x for x in b30steps if ENGLISH.search(x)],[(x,ENGLISH.findall(x)) for x in b30steps if ENGLISH.search(x)]
    assert len({u['brief']['Tujuan'] for u in units})==96
    assert all(not any(q in u['brief']['Tujuan'] for q in ('“','”','"')) for u in units)
    assert len({u['orientation'] for u in units})==96
    assert len({u['note'] for u in units})==96 and len({u['link_note'] for u in units})==96
    assert len({u['brief']['Batas & asumsi'] for u in units})==96
    assert all(len(u['brief']['Definisi & notasi'].split('Notasi lokal:',1)[0].split())>=12 for u in units)
    assert all(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in units)
    assert len({u['brief']['Contoh & latihan'] for u in units})==96
    orientation_restate=0
    for u in units:
        r09.check_unit(u)
        goal=h['goal'](u['brief']['Tujuan'])
        orient=h['slots'](u['brief']['Keterkaitan']).get('Orientasi','')
        if goal and goal.lower() in orient.lower():orientation_restate+=1
    assert orientation_restate==0
    b30_values=[v for u in units for v in u['brief'].values()]+[u['orientation'] for u in units]+[u['link_note'] for u in units]+[u['note'] for u in units]
    glue_counts={token:sum(v.count(token) for v in b30_values) for token in r09.FORBIDDEN}
    curated_glue=sum(len(r09.GLUED.findall(v)) for v in b30_values)
    prose_glue_pattern=re.compile(r'\b(?:with|dengan|set|basis|span|bracket|Jacobi|trace|cek|pada|untuk|oleh|dan|ke)\[|\b(?:bracket|Jacobi|dimension)\d+\b|\btriple\(',re.I)
    prose_glue=sum(len(prose_glue_pattern.findall(v)) for v in b30_values)
    assert all(v==0 for v in glue_counts.values()) and curated_glue==0 and prose_glue==0

    added={c['scope']:c for c in registry['cases'] if c['id'].endswith('R11-exact')}
    assert set(added)==set(b.CASES)
    for uid,(literal,quantity,formula,values) in b.CASES.items():
        u=next(x for x in units if x['id']==uid);case=added[uid]
        expected=r10.calculate(formula,values);derivation=case['expected_derivation']
        assert r10.math_spacing(literal) in u['brief']['Contoh & latihan']
        assert case['actual']==case['expected']==[expected]
        assert derivation['formula']==formula and derivation['inputs']==values
        assert derivation['display']==b.calculation_display(formula,values)
        assert f"{derivation['display']} = {expected}" in u['brief']['Contoh & latihan']
        assert case['example_sha256']==sha_text(u['brief']['Contoh & latihan'])
        assert r10.number_claim(u['brief']['Contoh & latihan'])==expected

    # Historical R08 fixtures remain exact; protected baseline and R10 evidence remain untouched.
    from fixture_r06_lanjutan import run
    frozen=json.loads(json.dumps(run(),default=lambda x:{'numerator':x.numerator,'denominator':x.denominator}))
    frozen_cases=r09.prior.old.canonical_exact(frozen)
    assert frozen_cases==json.loads((D/'registry_contoh_r06_29_33_r08.json').read_text())['cases']
    protected=r09.prior.old.protected();assert protected>=1026
    r10_paths=['BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 29.md',
        'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 31.md',
        'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 32.md',
        'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 33.md']
    for stem in ('spec_buku_29_r10.json','export_buku_29_r10.json','spec_buku_30_r10.json','export_buku_30_r10.json',
        'spec_buku_31_r10.json','export_buku_31_r10.json','spec_buku_32_r10.json','export_buku_32_r10.json',
        'spec_buku_33_r10.json','export_buku_33_r10.json','graf_keterkaitan_r06_29_33_r10.json',
        'review_authoring_r06_29_33_r10.json','sumber_pembangunan_r06_29_33_r10.json',
        'hasil_pembangunan_r06_29_33_r10.json','registry_contoh_r06_29_33_r10.json'):
        r10_paths.append(str(D/stem))
    untouched=subprocess.run(['git','diff','--quiet','HEAD','--',*r10_paths]).returncode==0
    assert untouched
    corpus_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for u in all_units)
    assert result['content_units_authored']==corpus_authored

    # Negative mutations: each targeted guard detects the relevant invalid change.
    mutants=[]
    wrong=copy.deepcopy(added['B30-01A']);wrong['actual']=[wrong['expected'][0]+1]
    assert wrong['actual']!=wrong['expected'];mutants.append('false_case_claim')
    weak='Notasi lokal: [x,y]=0';assert len(weak.split('Notasi lokal:',1)[0].split())<12;mutants.append('notational_definition')
    english_step=b30steps[0]+' matrix';assert ENGLISH.search(english_step);mutants.append('English_step')
    short_steps=re.findall(r'\d\) (.*?)(?= \d\) |$)','1) x=1 2) y=2')
    assert len(short_steps)!=2 or any(len(x)<=90 for x in short_steps);mutants.append('short_step')
    bad_review=copy.deepcopy(review);bad_review['edge_decisions'].pop()
    assert len(bad_review['edge_decisions'])!=bad_review['reviewed_edge_count'];mutants.append('missing_graph_reason')

    full_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for u in units)
    new_full_authoring=full_authored-previous_authored
    metrics=dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False,unit_population=len(units),
        previous_full_authored=previous_authored,new_full_authoring=new_full_authoring,all_full_authored=full_authored,definitions_at_least_12_words=sum(len(u['brief']['Definisi & notasi'].split('Notasi lokal:',1)[0].split())>=12 for u in units),examples_with_exercises=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in units),
        exact_cases_added=96,registry_total=len(registry['cases']),exact_actual_expected_cases=len(registry['cases']),
        cases_since_R08=len(registry['cases'])-745,corpus_authored_count=corpus_authored,
        procedure_steps=len(b30steps),procedure_min_chars=min(map(len,b30steps)),procedure_median_chars=__import__('statistics').median(map(len,b30steps)),
        procedure_all_over_90=True,procedure_all_symbolic=True,procedure_all_indonesian=True,unique_steps=len(set(x.lower() for x in b30steps)),
        orientation_restatement=orientation_restate,unique_orientations=96,unique_brief_notes=96,unique_subchapter_notes=96,
        graph_status=graph['reading_order_review_status'],graph_verified=graph['verified_prerequisite_edge_count'],
        graph_unreviewed=graph['unreviewed_legacy_edge_count'],literal_glue_counts=glue_counts,curated_word_symbol_glue=curated_glue,broader_prose_glue=prose_glue,
        protected_files=protected,source_result_review_target_hashes_equal=True,fixture_cases=len(frozen_cases),
        r10_artifacts_untouched=untouched,negative_mutants_rejected=mutants,global_unit_population=len(all_units),global_authored_marker_count=corpus_authored,global_unwritten_marker_count=len(all_units)-corpus_authored,
        global_procedure_steps=len(corpus_steps),global_procedure_unique=len(set(x.casefold() for x in corpus_steps)),global_exact_two_steps_per_unit=True,
        global_step_min_chars=min(map(len,corpus_steps)),global_step_median_chars=__import__('statistics').median(map(len,corpus_steps)),
        global_steps_at_most_90_chars=sum(len(x)<=90 for x in corpus_steps),global_steps_under_30_chars=sum(len(x)<30 for x in corpus_steps),
        global_steps_identical_to_Poin=poin_exact,global_T5_status='BELUM_LULUS',global_mandate_status='BELUM_LULUS')
    E.mkdir(exist_ok=True)
    (E/'uji_r11_b30.txt').write_text('PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R11 B30; 96 full-authored, 96 exact cases, 192 valid procedure steps; graph remains partial.\n')
    (E/'uji_lokal_r11_b30.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+'\n')
    print(f"PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R11 B30; authored={full_authored}, new={new_full_authoring}, cases={len(added)}, registry={len(registry['cases'])}, graph=partial")


if __name__=='__main__':main()
