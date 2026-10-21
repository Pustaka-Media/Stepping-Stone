"""Rerun Auditor unchanged + transparent supplemental R08 counters.

Usage from repo root: python3 -B <this file> --audit-dir /home/user/r08_audit
Requires the pinned read-only Auditor scripts and local R06 archive (no downloads).
The legacy artifact checker is run on both real paths and an explicitly mapped
scratch view. Its failing R07-only status/count expectations are never rewritten.
"""
import argparse
import collections as co
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import shutil
import statistics as stat
import subprocess
import sys
import bangun_r06_lanjutan_r08 as b


def load(path):
    return json.loads(Path(path).read_text())


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--audit-dir', type=Path, required=True)
    p.add_argument('--base06', type=Path, default=Path('/home/user/r08_compare_base'))
    p.add_argument('--snapshot', default='HEAD')
    a = p.parse_args()
    audit = a.audit_dir
    E = b.D / 'bukti_r08'
    E.mkdir(exist_ok=True)
    snap = subprocess.check_output(['git', 'rev-parse', a.snapshot], text=True).strip()
    commands = []

    def run(script, args, output):
        file = audit / 'skrip' / script
        r = subprocess.run([sys.executable, '-B', str(file), *map(str, args)], capture_output=True, text=True, cwd=b.ROOT)
        (E / output).write_text(r.stdout + r.stderr)
        commands.append(dict(script=script, sha256=b.sha(file), arguments=list(map(str, args)),
                             exit_code=r.returncode, output=output, output_sha256=b.sha(E / output),
                             reported_failure_count=(int(re.search(r'RINGKASAN: \d+ cek, gagal (\d+)', r.stdout)[1])
                                 if re.search(r'RINGKASAN: \d+ cek, gagal (\d+)', r.stdout) else None)))
        print(script, output, 'EXIT', r.returncode)
        return r

    for commit, out in [(b.SNAPSHOT, 'parse_r07_lama_r08.json'),
                        ('98916e31fca51c1ac65a6ed4c29106aeecd9f9ee', 'parse_r06_pembanding_r08.json'),
                        (snap, 'parse_r08.json')]:
        assert run('parse_r07.py', [commit], out).returncode == 0
    old, new, r06 = [load(E / name) for name in ('parse_r07_lama_r08.json', 'parse_r08.json', 'parse_r06_pembanding_r08.json')]
    current = E / 'parse_r08.json'
    run('cek_struktur_r07.py', [current], 'cek_struktur_r08.txt')
    run('cek_graf_r07.py', [current, b.D / 'graf_keterkaitan_r06_29_33_r08.json'], 'cek_graf_r08.txt')
    run('cek_artefak_r07.py', [b.ROOT, a.base06, current], 'cek_artefak_path_historis_r08.txt')
    # New snapshot view, not a modification to production or Auditor.
    view = Path('/home/user/r08_checker_view')
    if view.exists():
        shutil.rmtree(view)
    shutil.copytree(b.ROOT, view, ignore=shutil.ignore_patterns('.git', '__pycache__', 'node_modules', '.arena', '.cache'))
    mapping = {}
    vd = view / b.D.relative_to(b.ROOT)
    for source in list(b.D.glob('*_r08.json')):
        if source.name.startswith(('metrik_',)):
            continue
        canonical = source.name.replace('_r08.json', '.json')
        if (b.D / canonical).exists():
            shutil.copyfile(source, vd / canonical)
            mapping[str((vd / canonical).relative_to(view))] = str(source.relative_to(b.ROOT))
    b.dump(E / 'mapping_checker_view_r08.json', dict(view=str(view), mapping=mapping,
        contents_changed=False, warning='Filename mapping only; R08 statuses/counts remain truthful. Historical R07 assertions may FAIL.'))
    run('cek_artefak_r07.py', [view, a.base06, current], 'cek_artefak_view_r08.txt')
    run('verifikasi_r07_69.py', [], 'verifikasi_numerik_r08.txt')
    run('ukur_amplifikasi_r07.py', [E / 'parse_r07_lama_r08.json', current], 'ukur_amplifikasi_r07_ke_r08.txt')
    run('ukur_amplifikasi_r07.py', [E / 'parse_r06_pembanding_r08.json', current], 'ukur_amplifikasi_r06_ke_r08.txt')
    run('ukur_prosedur_r07.py', [current], 'ukur_prosedur_r08.txt')
    run('ukur_restate_r07.py', [current], 'ukur_restate_r08.txt')
    b.dump(E / 'manifest_skrip_r08.json', dict(target_snapshot_commit=snap,
        role='Executor rerun, not independent audit', auditor_commit=b.AUDITOR,
        scripts={str(path.relative_to(audit)): b.sha(path) for path in sorted(audit.rglob('*')) if path.is_file()},
        commands=commands))
    amp = module('auditor_amp', audit / 'skrip/ukur_amplifikasi_r07.py')
    proc = module('auditor_proc', audit / 'skrip/ukur_prosedur_r07.py')
    struct = module('auditor_struct', audit / 'skrip/cek_struktur_r07.py')
    english = re.compile(r'\b(?:criterion|proof|the|and|of|meet|for|with|map|case)\b')
    # Auditor report gives no complete process-note detector. Supplemental detector,
    # disclosed verbatim; baseline51 remains quoted separately, never substituted.
    negative = re.compile(r'^(?:Tidak|Jangan|Tanpa|Bukan|Belum)\b', re.I)
    process = re.compile(r'akan diuji|proof sumber|Koreksi|Tidak membuka|Tidak mengklaim|Jangan|Tanpa|Bukan', re.I)

    def units(d, allbooks=False):
        return [u for book in d['books'] if allbooks or book['book'] != '28' for c in book['chapters'] for u in c['subs']]

    def measure(d, baseline):
        us, aus = units(d), units(d, True)
        oldmap = {u['id']: u for u in units(baseline)}
        byid = {u['id']: u for u in aus}
        cs = [c for book in d['books'] if book['book'] != '28' for c in book['chapters']]
        get = lambda u, k: u['fields'][k]
        st = {u['id']: proc.steps(get(u, 'Rumus & prosedur')) for u in us}
        allst = [x for xs in st.values() for x in xs]
        changed = [u for u in us if get(u, 'Contoh & latihan') != get(oldmap[u['id']], 'Contoh & latihan')]
        fixed = [u for u in us if u not in changed]
        fragments = co.defaultdict(set)
        nooverlap = []
        totalnew = 0
        for u in us:
            text = get(u, 'Contoh & latihan')
            for f in set(amp.frags(text)):
                fragments[f].add(u['id'])
            if u in changed:
                prev = set(amp.frags(get(oldmap[u['id']], 'Contoh & latihan')))
                totalnew += len(set(amp.frags(text)) - prev)
                base = amp.tok(get(u, 'Poin bahasan') + ' ' + u['judul'] + ' ' + get(u, 'Definisi & notasi'))
                nooverlap += [(u['id'], f) for f in amp.frags(text) if f not in prev and not (amp.tok(f) & base)]
        dup = {f: sorted(ids) for f, ids in fragments.items() if len(ids) > 1}
        slots = {u['id']: struct.slots(u) for u in aus}
        idre = re.compile(r'B\d{2}-\d{2}[A-G]')
        edges = sorted({(source, u['id']) for u in aus for source in idre.findall(slots[u['id']]['Alat'])})
        stop = set('dan yang pada dari untuk dengan dalam oleh atau tidak bukan sebagai adalah bila jika serta antara terhadap melalui tanpa hanya juga akan dapat harus satu dua tiga'.split())
        tok = lambda x: {w for w in re.findall(r'[A-Za-zΑ-ω]{4,}', x.lower()) if w not in stop}
        weak = [(source, target) for source, target in edges if not (
            tok(byid[source]['judul']) & tok(byid[target]['judul'] + ' ' + ' '.join(v for k, v in byid[target]['fields'].items() if k != 'Keterkaitan')))]
        no_users = [u['id'] for u in us if not idre.findall(slots[u['id']]['Pemakai'])]
        terminal = {c['subs'][-1]['id'] for c in cs}
        middle = [uid for uid in no_users if uid not in terminal]
        glued = [proc.GLUE.findall(' '.join(u['fields'].values())) for u in us]
        notes = [get(u, 'Contoh & latihan') for u in us]
        nosym = [uid for uid, xs in st.items() if xs and not any(proc.MATH.search(x) for x in xs)]
        m = dict(briefs=len(us), examples_changed=len(changed), examples_unchanged=len(fixed),
            example_unchanged_ids=[u['id'] for u in fixed],
            fragments_new=totalnew, fragments_no_overlap=len(nooverlap),
            fragments_duplicate=len(dup), duplicate_affected_units=len(set().union(*map(set, dup.values()))) if dup else 0,
            examples_leq6=sum(len(x.split()) <= 6 for x in notes),
            examples_with_explicit_example_and_exercise=sum(x.startswith('Contoh: ') and ' Latihan: ' in x for x in notes),
            negation_led=sum(bool(negative.search(x)) for x in notes),
            process_notes_supplemental=sum(bool(process.search(x)) for x in notes),
            leaked_editor_phrases=sum(len(re.findall(r'akan diuji|proof sumber|Koreksi', x, re.I)) for x in notes),
            goals_formulaic=sum(get(u, 'Tujuan').startswith('Pembaca mampu menjelaskan dasar dan konsekuensi langkah') for u in us),
            goals_quote_r1=sum(bool(st[u['id']]) and len(st[u['id']][0]) > 15 and st[u['id']][0] in get(u, 'Tujuan') for u in us),
            goals_semicolon=sum('; ' in get(u, 'Tujuan') for u in us),
            goals_english=sum(bool(english.search(get(u, 'Tujuan'))) for u in us),
            units_english=sum(bool(english.search(' '.join(u['fields'].values()))) for u in us),
            definition_median=stat.median(len(get(u, 'Definisi & notasi').split()) for u in us),
            definition_leq5=sum(len(get(u, 'Definisi & notasi').split()) <= 5 for u in us),
            definition_notation_only=sum(get(u, 'Definisi & notasi').startswith('Notasi lokal:') for u in us),
            identical_bounds_chapters=sum(len({get(u, 'Batas & asumsi') for u in c['subs']}) == 1 for c in cs),
            identical_notes_chapters=sum(len({slots[u['id']]['Catatan'] for u in c['subs']}) == 1 for c in cs),
            orientation_unique=len({slots[u['id']]['Orientasi'] for u in us}),
            steps_total=len(allst), steps_unique=len(set(allst)), steps_distribution=dict(co.Counter(map(len, st.values()))),
            steps_without_symbol_units=len(nosym), steps_median_chars=stat.median(map(len, allst)),
            steps_lt30=sum(len(x) < 30 for x in allst), individual_steps_without_symbol=sum(not proc.MATH.search(x) for x in allst),
            glued_occurrences=sum(map(len, glued)), glued_units=sum(bool(x) for x in glued),
            graph_total600=len(edges), graph_pure29_33=sum(not source.startswith('B28') for source, target in edges),
            graph_weak_all600=len(weak), graph_weak_pure29_33=sum(not source.startswith('B28') for source, target in weak),
            graph_no_id_tools=sum(not idre.findall(slots[u['id']]['Alat']) for u in us),
            graph_no_users=len(no_users), graph_middle_no_users=len(middle), graph_middle_no_users_ids=middle,
            forward_edges=sum(source >= target for source, target in edges),
            missing_backlinks=sum(target not in idre.findall(slots[source]['Pemakai']) for source, target in edges),
            entity_occurrences=sum(len(struct.ENT.findall(v)) for u in us for v in list(u['fields'].values()) + [u['catatan']]),
            missing_comma_spaces=sum(len(struct.KOMA.findall(v)) for u in us for v in list(u['fields'].values()) + [u['catatan']]))
        details = dict(duplicates=dup, fragments_no_overlap=nooverlap, weak_edges=weak,
            middle_unused_ids=middle, no_symbol_unit_ids=nosym,
            no_explicit_example_exercise_ids=[u['id'] for u in us if not (get(u, 'Contoh & latihan').startswith('Contoh: ') and ' Latihan: ' in get(u, 'Contoh & latihan'))])
        return m, details

    before, before_detail = measure(old, r06)
    after, detail = measure(new, r06)
    vsr07, _ = measure(new, old)
    hashes = {str(s['number']): dict(before=hashlib.sha256(subprocess.check_output(['git', 'show', b.SNAPSHOT + ':' + s['target']])).hexdigest(), after=b.sha(b.ROOT / s['target'])) for s in b.specs()}
    assert all(hashlib.sha256(subprocess.check_output(['git', 'show', snap + ':' + s['target']])).hexdigest() == hashes[str(s['number'])]['after'] for s in b.specs())
    for name in ('sumber_pembangunan_r06_29_33_r08.json', 'review_authoring_r06_29_33_r08.json', 'hasil_pembangunan_r06_29_33_r08.json'):
        assert load(b.D / name)['target_hashes'] == {n: value['after'] for n, value in hashes.items()}
    b.dump(E / 'hash_target_r08.json', dict(targets=hashes, book28=b.sha(b.ROOT / 'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md'), three_way_agreement=True))
    b.dump(E / 'pengukuran_tambahan_r08.json', dict(script=str(Path(__file__).relative_to(b.ROOT)), script_sha256=b.sha(__file__), before=before, after=after, r07_to_r08=vsr07,
        detail=detail, before_middle_unused_ids=before_detail['middle_unused_ids'],
        detector_notes=dict(process_regex=process.pattern, negation_regex=negative.pattern, english_regex=english.pattern,
        process_not_comparable_to_manual51=True, negation_not_comparable_to_manual45=True, english_units_not_comparable_to_manual187=True, graph_798_reference='all600 edges, not pure29_33; both counters disclosed',
        example_coverage='Explicit prefixes only, not a semantic classifier',
        empty_median_rule='No median for an empty comparison group, not applicable to current nonempty groups.')))
    example_map = lambda d: {u['id']: u['fields']['Contoh & latihan'] for u in units(d)}
    prev, now = example_map(old), example_map(new)
    authored = set(b.cards())
    changed_ids = {uid for uid in now if now[uid] != prev[uid]}
    priority_plan = {29: [1,16], 30: [5,11,12,17], 31: [2,4,10,15], 32: [2,3,11], 33: [5,17,20]}
    priority_ids = {u['id'] for s in b.specs() for i,c in enumerate(s['chapters'],1)
                    if i in priority_plan[s['number']] for u in c['units']}
    assert priority_ids <= authored <= changed_ids
    assert all(b.clean(prev[uid]) == now[uid] for uid in changed_ids - authored)
    b.dump(E / 'cakupan_authoring_r08.json', dict(script=str(Path(__file__).relative_to(b.ROOT)),
        script_sha256=b.sha(__file__), authored_ids=sorted(authored), authored_units=len(authored),
        priority_ids=sorted(priority_ids), priority_count=len(priority_ids),
        new_procedure_ids=sorted(load(b.D / 'cards_prosedur_r08.json')),
        unchanged_content_example_ids=sorted(set(now) - authored),
        content_untouched_count=len(set(now) - authored),
        whitespace_only_cplus_changed_ids=sorted(changed_ids - authored),
        whitespace_only_cplus_changed_count=len(changed_ids - authored)))
    metric = dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN', review_status='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R08',
        mandate_completion=False, export_independent=False, target_snapshot_commit=snap,
        authoring_units=len(b.cards()), procedure_units=len(load(b.D / 'cards_prosedur_r08.json')),
        before_auditor=load(audit / 'metrik_audit_r07.json'), before_recomputed=before, after=after,
        r07_to_r08=vsr07, target_hashes=hashes, commands_manifest='bukti_r08/manifest_skrip_r08.json',
        numeric_proof='ukur_perbaikan_r08.py -> bukti_r08/pengukuran_tambahan_r08.json',
        nonclaims=['No finding closed by Executor', 'No complete505-unit repair', 'No substantive graph necessity review',
                   'No Sage/GAP/Lean execution or new mathematical sources', '111 numeric checks do not prove all1010 steps',
                   'Legacy68/68 is not claimed for R08; all raw failures retained', 'Historical56 mutants not rerun; R08 eight only'])
    groups = {
        'R07-L2-01': (['fragments_duplicate', 'fragments_no_overlap'], {'fragments_duplicate': '==0', 'fragments_no_overlap': '<=50'}, 'Unrewritten reused chapter fragments remain.'),
        'R07-L2-02': (['examples_unchanged', 'examples_leq6', 'examples_with_explicit_example_and_exercise'], {'examples_unchanged': '==0', 'examples_leq6': '==0', 'semantic_example_and_exercise_units': '==505'}, 'Partial per-unit authoring; explicit-prefix coverage is only a lower bound on semantic coverage.'),
        'R07-L2-03': (['graph_weak_all600', 'graph_weak_pure29_33', 'graph_middle_no_users', 'graph_no_id_tools'], {'graph_weak_pure29_33': '<200', 'graph_middle_no_users': '==0', 'graph_no_id_tools': '==0'}, 'Necessity/reading-order review not performed; root/boundary design unresolved.'),
        'R07-L2-04': (['negation_led', 'process_notes_supplemental', 'leaked_editor_phrases'], {'negation_led': '==0', 'leaked_editor_phrases': '==0'}, 'Remaining old restrictions/meta prose; equivalent manual45/51 after counts unavailable.'),
        'R07-L2-05': (['goals_formulaic', 'goals_quote_r1', 'goals_semicolon', 'goals_english'], {'goals_formulaic': '<100', 'goals_quote_r1': '==0', 'goals_semicolon': '==0', 'goals_english': '<=20'}, 'Goals outside authored cards retained.'),
        'R07-L2-06': (['definition_median', 'definition_leq5', 'definition_notation_only', 'identical_bounds_chapters'], {'definition_median': '>12', 'definition_leq5': '<50', 'identical_bounds_chapters': '<20'}, 'Remaining units still notation-only; no generic padding.'),
        'R07-L2-07': (['steps_without_symbol_units', 'individual_steps_without_symbol', 'steps_median_chars', 'steps_total', 'steps_unique'], {'steps_without_symbol_units': '==0', 'individual_steps_without_symbol': '==0', 'steps_median_chars': '>90'}, 'Only selected procedures substantively rewritten; all-step semantic verification absent.'),
        'R07-L3-01': (['glued_occurrences', 'glued_units'], {'glued_occurrences': '==0'}, 'Local numeric target met, Auditor closure still pending.'),
        'R07-L3-02': (['units_english', 'goals_english'], {'manual_equivalent_english_units': '<40'}, 'Proxy fields count not equivalent to manual187; remaining prose not fully edited.'),
        'R07-L3-03': (['identical_notes_chapters', 'orientation_unique'], {'identical_notes_chapters': '==0', 'orientation_unique': '>=480'}, 'Repeated legacy notes/orientations outside cards remain.'),
    }
    metric['findings'] = {fid: dict(status='TERBUKA_MENUNGGU_AUDITOR',
        before={k: before[k] for k in keys}, after={k: after[k] for k in keys}, targets=targets,
        reason_unfinished=reason, attempt='Prioritized per-unit cards and disclosed whitespace normalization; graph classification remains unreviewed.',
        script=str(Path(__file__).relative_to(b.ROOT)), raw_proof='bukti_r08/pengukuran_tambahan_r08.json')
        for fid, (keys, targets, reason) in groups.items()}
    metric['not_reproduced_manual_after'] = {'negation_meta45': None, 'process_notes51': None, 'english_units187': None}
    b.dump(b.D / 'metrik_perbaikan_r08.json', metric)
    print(json.dumps(dict(before=before, after=after), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
