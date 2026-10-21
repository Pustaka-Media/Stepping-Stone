"""Executor test and supplemental metrics. All results are local, not independent audit."""
import ast
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess
import bangun_perbaikan_r09 as b


def auditor_helpers():
    path=Path('/home/user/audit_r08_indep/skrip/ukur_audit_r08.py')
    tree=ast.parse(path.read_text())
    names={'slots','steps','goal','latihan','frags'}
    env={'re':re}
    exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),str(path),'exec'),env)
    return env,path


def measure(ss, helpers):
    units=[u for s in ss for c in s['chapters'] for u in c['units']]
    steps=helpers['steps'];slots=helpers['slots'];goal=helpers['goal'];frags=helpers['frags']
    body=lambda u:u['brief']
    sts=[x for u in units for x in steps(body(u)['Rumus & prosedur'])]
    duplicates={}
    for u in units:
        for f in set(frags(body(u)['Contoh & latihan'])):duplicates.setdefault(f,[]).append(u['id'])
    last={s['chapters'][-1]['units'][-1]['id'] for s in ss}
    empty=[u['id'] for u in units if not u['users'] and u['id'] not in last]
    authored=[u['id'] for u in units if body(u)['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in body(u)['Contoh & latihan']]
    relation=lambda u:slots(body(u)['Keterkaitan'])
    return dict(authored=len(authored),authored_ids=authored,not_authored=505-len(authored),
        formulaic_goals=sum(body(u)['Tujuan'].startswith('Pembaca mampu menjelaskan dasar dan konsekuensi') for u in units),
        quoted_goals=sum('“' in body(u)['Tujuan'] for u in units),
        notation_only=sum(body(u)['Definisi & notasi'].startswith('Notasi lokal:') for u in units),
        duplicate_example_fragments=sum(len(owners)>1 for owners in duplicates.values()),
        units_without_symbol=sum(not any(b.MATH.search(x) for x in steps(body(u)['Rumus & prosedur'])) for u in units),
        steps_without_symbol=sum(not b.MATH.search(x) for x in sts),
        procedure_median_chars=statistics.median(map(len,sts)),short_steps=sum(len(x)<30 for x in sts),
        steps_total=len(sts),steps_unique=len(set(x.lower() for x in sts)),
        orientation_restatement=sum(bool(goal(body(u)['Tujuan'])) and goal(body(u)['Tujuan']).lower() in relation(u)['Orientasi'].lower() for u in units),
        malformed_separator=sum(bool(re.search(r'\.\s*;\s*Catatan:',body(u)['Keterkaitan'])) for u in units),
        ungrammatical_connector=sum('Lanjutkan dengan ' in relation(u)['Orientasi'] for u in units),
        invalid_tools=sum(not re.fullmatch(r'—|B(?:29|30|31|32|33)-\d{2}[A-G](?:, B(?:29|30|31|32|33)-\d{2}[A-G])*',relation(u)['Alat']) for u in units),
        unspecified_users=sum('tidak dicatat' in relation(u)['Pemakai'] for u in units),
        nonterminal_empty_users=len(empty),nonterminal_empty_users_ids=empty,
        repeated_note_templates=sum('Titik verifikasi Bab:' in relation(u)['Catatan'] for u in units),
        unique_relation_notes=len({relation(u)['Catatan'] for u in units}),
        note_equals_relation=sum(u['note']==relation(u)['Catatan'] for u in units),
        literal_gluing={token:sum(v.count(token) for u in units for v in body(u).values()) for token in b.FORBIDDEN},
        curated_word_symbol_gluing=sum(len(b.GLUED.findall(v)) for u in units for v in body(u).values()))


def main():
    E=b.D/'bukti_r09';E.mkdir(exist_ok=True)
    ss=b.validate()
    before=[json.loads((b.D/f'spec_buku_{n}_r08.json').read_text()) for n in range(29,34)]
    helpers,auditor_path=auditor_helpers()
    a,z=measure(before,helpers),measure(ss,helpers)
    assert z['units_without_symbol']==0 and z['steps_total']==z['steps_unique']==1010
    assert z['invalid_tools']==z['unspecified_users']==z['malformed_separator']==z['ungrammatical_connector']==0
    assert all(v==0 for v in z['literal_gluing'].values()) and z['curated_word_symbol_gluing']==0
    ops=b.procedures()
    assert len(ops)==a['units_without_symbol']
    assert all(len(x)>90 and b.MATH.search(x) for pair in ops.values() for x in pair)
    # No suffix-only/whitespace-only unit is counted as a full authored repair.
    new_units=set(b.authoring())
    assert set(z['authored_ids'])-set(a['authored_ids'])==new_units
    for u in [u for s in ss for c in s['chapters'] for u in c['units'] if u['id'] in new_units]:
        definition=u['brief']['Definisi & notasi'].split('Notasi lokal:')[0]
        assert len(definition.split('.')[0].split())>=12
        assert all(len(x)>90 and b.MATH.search(x) for x in helpers['steps'](u['brief']['Rumus & prosedur']))
        assert not any(ch in u['brief']['Tujuan'] for ch in '“”')
    hashes={str(p.relative_to(b.ROOT)):b.sha(p) for p in b.output_paths(ss)}
    b.build();assert hashes=={str(p.relative_to(b.ROOT)):b.sha(p) for p in b.output_paths(ss)}
    changed=subprocess.check_output(['git','diff',b.INPUT,'--name-only','--diff-filter=MD'],cwd=b.ROOT,text=True).splitlines()
    assert set(changed)=={s['target'] for s in ss},changed
    # Execute frozen pure fixture, never its historical build driver.
    from fixture_r06_lanjutan import run
    frozen=json.loads(json.dumps(run(),default=lambda f:{'numerator':f.numerator,'denominator':f.denominator}))
    assert b.prior.old.canonical_exact(frozen)==json.loads((b.D/'registry_contoh_r06_29_33_r08.json').read_text())['cases']
    rejected=[]
    def reject(name, call):
        try:call()
        except (AssertionError,KeyError):rejected.append(name);print('REJECTED',name)
        else:raise AssertionError('Mutant accepted: '+name)
    unit=deepcopy(ss[0]['chapters'][0]['units'][0]);unit['brief']['Keterkaitan']=unit['brief']['Keterkaitan'].replace('Alat: —','Alat: bekal metadata buku')
    reject('root-prose',lambda:b.check_unit(unit))
    unit2=deepcopy(ss[0]['chapters'][0]['units'][0]);unit2['brief']['Poin bahasan']+='; dan(1−q)=0'
    reject('word-symbol-glue',lambda:b.check_unit(unit2))
    bad=deepcopy(ss);bad[0]['chapters'][0]['units'][0]['brief']['Contoh & latihan']=bad[0]['chapters'][0]['units'][0]['brief']['Contoh & latihan'].replace('=16','=17')
    reject('wrong-new-example-claim',lambda:b.new_cases(bad))
    bad2=deepcopy(ss);bad2[0]['chapters'][2]['units'][2]['brief']['Poin bahasan']='• titik pertama; • titik kedua; • titik ketiga'
    reject('lost-critical-anchor',lambda:b.prior.old.check(bad2))
    bad3=deepcopy(ss);bad3[0]['chapters'][0]['units'][0]['brief']['Contoh & latihan']=bad3[0]['chapters'][0]['units'][0]['brief']['Contoh & latihan'].replace('x1y2+2x2y1','x1y2+3x2y1')
    reject('fixture-definition-drift',lambda:b.new_cases(bad3))
    target_hashes={str(s['number']):dict(before=hashlib.sha256(subprocess.check_output(['git','show',b.INPUT+':'+s['target']])).hexdigest(),after=b.sha(b.ROOT/s['target'])) for s in ss}
    cases=b.new_cases(ss)
    result=json.loads((b.D/'hasil_pembangunan_r06_29_33_r09.json').read_text())
    assert result['negative_mutants_rejected']==rejected
    assert {k:v['target_sha256'] for k,v in result['books'].items()}=={k:v['after'] for k,v in target_hashes.items()}
    EVIDENCE='uji_perbaikan_r09.py -> bukti_r09/metrik_lokal_r09.json and uji_r09.txt'
    report=dict(role='Executor local only; mandate unfinished; no findings closed',script_sha256=b.sha(__file__),
        builder_sha256=b.sha(b.__file__),audit_reference=b.AUDITOR,auditor_helper_sha256=b.sha(auditor_path),
        before=a,after=z,new_full_authoring_ids=sorted(new_units),rewritten_procedure_ids=sorted(ops),
        registry_cases=745+len(cases),new_executed_cases=cases,new_example_units_tested=sorted({c['scope'] for c in cases}),
        authored_without_new_claim_test_ids=sorted(set(z['authored_ids'])-{c['scope'] for c in cases}),
        target_hashes=target_hashes,idempotent_outputs=len(hashes),protected_files=b.prior.old.protected(),
        critical_anchors=len(b.prior.old.CONTRACTS),historical_fixture_cases_executed=len(frozen),mutants_rejected=rejected,
        graph_edges_unchanged=b.graph(ss)['edges']==json.loads((b.D/'graf_keterkaitan_r06_29_33_r08.json').read_text())['edges'],
        limits=['T1 remains incomplete despite mechanical relationship changes on all units.',
            'T2 no necessity review; no count of verified prerequisites invented.',
            'T3 selected9 worked claims tested, not all122 authored examples.',
            'T4 grammar fixed; restatement and substantive navigation remain unresolved.',
            'T5 zero units with BOTH steps without symbols does not mean all individual steps contain math.',
            'T6 old chapter-note templates remain outside new authoring.',
            'T7 local schema target met, Auditor alone closes finding.',
            'T8 replacing stub with dash does not create genuine consumers.',
            'T9 detector expanded for specified literals and curated function words; declaration-aware general detection not complete.'])
    b.dump(E/'hash_target_r09.json',dict(targets=target_hashes,
        book28=b.sha(b.ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md'),
        three_way_agreement=True))
    b.dump(E/'metrik_lokal_r09.json',report)
    b.dump(b.D/'metrik_perbaikan_r09.json',dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False,
        findings={f'T{i}':dict(status='TERBUKA_MENUNGGU_AUDITOR',numeric_proof=EVIDENCE) for i in range(1,10)},measurements=report))
    print(json.dumps(dict(before=a,after=z,new_registry=len(cases),idempotent_outputs=len(hashes),mutants_rejected=rejected),ensure_ascii=False,indent=2))


if __name__=='__main__':main()
