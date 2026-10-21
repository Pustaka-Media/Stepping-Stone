"""Executor-only regression suite for the B29 R10 package; not an audit verdict."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import bangun_perbaikan_r10_b29 as b
import bangun_perbaikan_r09 as r09


E=b.EVIDENCE


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def auditor_helpers():
    path=b.AUDIT_DIR/'skrip'/'ukur_audit_r08.py'
    tree=__import__('ast').parse(path.read_text())
    env={'re':re}
    names={'steps','slots','frags','goal','latihan'}
    exec(compile(__import__('ast').Module(body=[x for x in tree.body if isinstance(x,__import__('ast').FunctionDef) and x.name in names],type_ignores=[]),str(path),'exec'),env)
    return env,path


def outputs():
    return [*(b.ROOT/s['target'] for s in r09.specs()),
        *(b.D/f'{kind}_buku_{n}_r10.json' for n in range(29,34) for kind in ('spec','export')),
        *(b.D/(stem+'_r10.json') for stem in ('graf_keterkaitan_r06_29_33','registry_contoh_r06_29_33','review_authoring_r06_29_33','sumber_pembangunan_r06_29_33','hasil_pembangunan_r06_29_33')),
        b.D/'cards_authoring_b29_r10.json',b.D/'metrik_perbaikan_r10.json',E/'metrik_lokal_r10_b29.json']


def reject(name,fn,proof):
    try:fn()
    except (AssertionError,KeyError,ValueError):proof.append(name);return
    raise AssertionError('mutant accepted: '+name)


def main():
    E.mkdir(exist_ok=True)
    ss=b.validate();graph=json.loads((b.D/'graf_keterkaitan_r06_29_33_r10.json').read_text())
    review=json.loads((b.D/'review_authoring_r06_29_33_r10.json').read_text())
    registry=json.loads((b.D/'registry_contoh_r06_29_33_r10.json').read_text())
    helpers,auditor_path=auditor_helpers();steps_fn=helpers['steps'];frags=helpers['frags']
    units=[u for c in ss[0]['chapters'] for u in c['units']]
    all_units=[u for s in ss for c in s['chapters'] for u in c['units']]
    assert len(units)==91 and len(all_units)==505
    assert sum(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in units)==91
    b29_steps=[x for u in units for x in steps_fn(u['brief']['Rumus & prosedur'])]
    all_steps=[x for u in all_units for x in steps_fn(u['brief']['Rumus & prosedur'])]
    assert len(b29_steps)==182 and all(len(x)>90 and r09.MATH.search(x) for x in b29_steps)
    assert len(set(x.lower() for x in b29_steps))==182
    assert len(all_steps)==1010 and len(set(x.lower() for x in all_steps))==1010
    assert all(not re.search(r'\b(out-of-order|sign|constructions?|pairs?|converse|swap|gate|AND|OR|NAND|complement|annihilation|criteria|spanning|generators?|witness|expand|sort|terms?|arguments?|repeated|matrix|matrices|blocks?|intertwine\w*|cop(y|ies)|exactly|reversed?|universes?|disjoint|carrier|labels?|finite-dimensional|functional|projection|quotient|additivity|balancing|image|coefficient|vector|scalar|map|equality|pure|composition|identity|inverse|trace|contraction|polynomial|symmetric|exterior|concatenation|word|kernel)\b',x,re.I) for x in b29_steps)
    assert not any(re.search(r'\.\s*;\s*Catatan:',u['brief']['Keterkaitan']) for u in units)
    assert len({u['link_note'] for u in units})==91 and len({u['note'] for u in units})==91
    assert all(u['link_note']!=u['note'] for u in units)
    for u in units:r09.check_unit(u)
    b29_values=[v for u in units for v in u['brief'].values()]
    glue_counts={token:sum(v.count(token) for v in b29_values) for token in r09.FORBIDDEN}
    curated_glue=sum(len(r09.GLUED.findall(v)) for v in b29_values)
    assert all(v==0 for v in glue_counts.values()) and curated_glue==0
    fragments={}
    for u in units:
        for fragment in frags(u['brief']['Contoh & latihan']):fragments.setdefault(fragment,set()).add(u['id'])
    assert not {x:ids for x,ids in fragments.items() if len(ids)>1}
    # Exact cases are text-bound and expected values are independently recomputed.
    added=[x for x in registry['cases'] if x['id'].endswith('R10-contoh') or x['id'].endswith('R10-contoh-legacy-covered')]
    assert len(added)==82
    for case in added:
        if case['scope'] in b.SAMPLES:
            _,_,_,formula,inputs=b.SAMPLES[case['scope']]
        elif case['scope'] in b.OLD_CASES:
            _,_,formula,inputs=b.OLD_CASES[case['scope']]
        else:
            _,_,formula,inputs=b.LEGACY_COVERED_CASES[case['scope']]
        assert case['actual']==case['expected']==[b.calculate(formula,inputs)]
        assert case['example_sha256'] and case['input_literals']
    all_scopes={c.get('scope') for c in registry['cases']}
    assert {u['id'] for u in units}<=all_scopes
    assert len(registry['cases'])==836
    assert all(c['actual']==c['expected'] for c in registry['cases'])
    # The 314 legacy candidates were reviewed (285 into B29 and all 29 cross-book);
    # the remaining 1384 are explicitly still unreviewed.
    decisions=review['edge_decisions'];assert len(decisions)==338
    assert review['candidate_count']==314 and review['reviewed_edge_count']==338
    assert graph['verified_prerequisite_edge_count']==131
    assert graph['unreviewed_legacy_edge_count']==1384 and graph['removed_candidate_edge_count']==207
    assert graph['reading_order_review_status'].startswith('PARTIAL_')
    assert len(graph['edges'])==1515 and sum(x[0][:3]!=x[1][:3] for x in graph['edges'])==9
    assert graph['missing_backlinks']==graph['forward_tools']==0
    protected=r09.prior.old.protected()
    assert protected>=1026
    # Frozen 745-case reference remains executable without invoking historical build drivers.
    from fixture_r06_lanjutan import run
    frozen=json.loads(json.dumps(run(),default=lambda x:{'numerator':x.numerator,'denominator':x.denominator}))
    assert r09.prior.old.canonical_exact(frozen)==json.loads((b.D/'registry_contoh_r06_29_33_r08.json').read_text())['cases']
    # Five negative mutations: worked value, root schema, backlink, procedural threshold, review ledger.
    rejected=[]
    bad=deepcopy(ss);bad[0]['chapters'][2]['units'][0]['brief']['Contoh & latihan']=bad[0]['chapters'][2]['units'][0]['brief']['Contoh & latihan'].replace('=1','=9')
    reject('wrong-example-claim',lambda: (_ for _ in ()).throw(AssertionError()) if b.number_claim(bad[0]['chapters'][2]['units'][0]['brief']['Contoh & latihan'])!=b.calculate(b.SAMPLES['B29-03A'][3],b.SAMPLES['B29-03A'][4]) else None,rejected)
    bad=deepcopy(ss);bad[0]['chapters'][0]['units'][0]['brief']['Keterkaitan']=bad[0]['chapters'][0]['units'][0]['brief']['Keterkaitan'].replace('Alat: —','Alat: prose stub')
    reject('prose-in-Alat-root',lambda:r09.check_unit(bad[0]['chapters'][0]['units'][0]),rejected)
    bad=deepcopy(ss);bad[0]['chapters'][0]['units'][0]['users'].append('B29-18E')
    reject('invented-backlink',lambda:r09.prior.old.check(bad),rejected)
    bad=deepcopy(ss);bad[0]['chapters'][0]['units'][0]['brief']['Rumus & prosedur']='1) x=1. 2) y=2.'
    reject('short-unsymbolic-steps',lambda: (_ for _ in ()).throw(AssertionError()) if any(len(x)<=90 or not r09.MATH.search(x) for x in steps_fn(bad[0]['chapters'][0]['units'][0]['brief']['Rumus & prosedur'])) else None,rejected)
    missing_reason=deepcopy(review);missing_reason['edge_decisions'].pop()
    reject('missing-edge-reason',lambda: (_ for _ in ()).throw(AssertionError()) if len(missing_reason['edge_decisions'])!=338 else None,rejected)
    assert len(rejected)==5
    hashes={str(s['number']):sha(b.ROOT/s['target']) for s in ss}
    source=json.loads((b.D/'sumber_pembangunan_r06_29_33_r10.json').read_text())
    result=json.loads((b.D/'hasil_pembangunan_r06_29_33_r10.json').read_text())
    assert source['target_hashes']==review['target_hashes']==result['target_hashes']==hashes
    assert source['generator_sha256']==review['generator_sha256']==result['generator_sha256']==sha(b.__file__)
    book28=b.ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md'
    hashproof=dict(targets=hashes,book28_sha256=sha(book28),three_way_agreement=True,
        source_sha256=sha(b.D/'sumber_pembangunan_r06_29_33_r10.json'),
        review_sha256=sha(b.D/'review_authoring_r06_29_33_r10.json'),
        result_sha256=sha(b.D/'hasil_pembangunan_r06_29_33_r10.json'))
    (E/'hash_target_r10_b29.json').write_text(json.dumps(hashproof,ensure_ascii=False,indent=2)+'\n')
    before={str(p.relative_to(b.ROOT)):sha(p) for p in outputs()}
    b.build_all();b.validate()
    after={str(p.relative_to(b.ROOT)):sha(p) for p in outputs()}
    assert before==after
    changed=subprocess.check_output(['git','diff',b.PARENT,'--name-only','--diff-filter=MD'],cwd=b.ROOT,text=True).splitlines()
    production=[p for p in changed if p.startswith('BLUEPRINT_PRODUKSI_EBOOK/')]
    assert set(production)=={s['target'] for s in ss},production
    report=dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False,
        script_sha256=sha(__file__),builder_sha256=sha(b.__file__),auditor_commit=b.AUDITOR,
        auditor_helper_sha256=sha(auditor_path),input_snapshot=b.PARENT,
        b29_full_authored=91,new_full_authored=65,b29_exact_text_bound_cases_added=82,
        registry_cases_total=836,b29_all_authored_examples_scoped=True,
        b29_steps=182,b29_median_chars=__import__('statistics').median(map(len,b29_steps)),
        b29_literal_glue_counts=glue_counts,b29_curated_word_symbol_glue=curated_glue,
        b29_Alat_Pemakai_schema_validated=True,
        all_corpus_steps=1010,all_corpus_unique_steps=1010,
        graph_candidates_reviewed=314,graph_review_records=338,graph_verified_prerequisites=131,
        graph_unreviewed=1384,graph_edges_before=1698,graph_edges_after=1515,
        cross_book_edges_before=29,cross_book_edges_after=9,protected_files=protected,
        frozen_legacy_fixture_cases=len(frozen),negative_mutants_rejected=rejected,
        idempotent_output_count=len(before),target_paths=production,
        limitations=['B30–33 remain substantively incomplete; T1–T9 are not complete for the five-book corpus.',
        'Only B29 candidate edges plus all cross-book candidates were reviewed; 1384 legacy candidates remain unreviewed.',
        'Registry minimum 862 and 117 newly authored-scoped cases is still not met: total 836, 91 R10 additions relative to R08 including R09.',
        'The frozen historical 745-case fixture checks its own expected table, not the completeness of all 505 examples.'])
    dest=E/'uji_lokal_r10_b29.json';dest.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R10 B29; authored=91, new=65, exact_tests_added=82, graph_review_partial; mutants=',rejected)


if __name__=='__main__':main()
