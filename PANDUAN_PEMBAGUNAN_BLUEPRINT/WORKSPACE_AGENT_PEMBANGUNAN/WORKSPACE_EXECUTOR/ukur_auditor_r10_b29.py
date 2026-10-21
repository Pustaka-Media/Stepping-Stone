"""Run the pinned, unmodified R08 Auditor scripts against the R10 snapshot.

R08 filenames are mapped only inside a scratch archive view. Hard-coded R08
status/count assertions are preserved verbatim and remain failures where expected.
This Executor runner is not an independent audit verdict.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import bangun_perbaikan_r10_b29 as b


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser();p.add_argument('snapshot');p.add_argument('--audit-dir',type=Path,default=b.AUDIT_DIR);a=p.parse_args()
    E=b.EVIDENCE;E.mkdir(exist_ok=True)
    commit=subprocess.check_output(['git','rev-parse',a.snapshot],cwd=b.ROOT,text=True).strip()
    def archive(ref,name):
        folder=Path('/home/user')/name;folder.mkdir(exist_ok=True)
        tarpath=Path('/home/user')/(name+'.tar')
        with tarpath.open('wb') as f:subprocess.run(['git','archive','--format=tar',ref],stdout=f,check=True,cwd=b.ROOT)
        with tarfile.open(tarpath) as f:
            for member in f.getmembers():
                dest=(folder/member.name).resolve()
                assert dest==folder.resolve() or folder.resolve() in dest.parents
                assert member.isfile() or member.isdir(),member.name
            f.extractall(folder)
        return folder
    view=archive(commit,'r10_b29_audit_view')
    old=archive(b.r09.prior.SNAPSHOT,'r10_b29_reference_r07')
    base=archive('98916e31fca51c1ac65a6ed4c29106aeecd9f9ee','r10_b29_reference_r06')
    commands=[]
    def run(name,args,raw):
        script=a.audit_dir/'skrip'/name
        result=subprocess.run([sys.executable,'-B',str(script),*map(str,args)],cwd=b.ROOT,text=True,capture_output=True)
        (E/raw).write_text(result.stdout+result.stderr)
        commands.append(dict(script=name,sha256=sha(script),arguments=list(map(str,args)),exit_code=result.returncode,
            raw=raw,output_sha256=sha(E/raw)))
        print(name,'exit',result.returncode,'raw',raw)
        return result
    run('parse_r07.py',[commit],'parse_r10_b29.json')
    run('parse_r07.py',[b.r09.prior.SNAPSHOT],'parse_r07_b29.json')
    run('parse_r07.py',[b.r09.INPUT],'parse_r08_b29.json')
    run('cek_struktur_r07.py',[E/'parse_r10_b29.json'],'cek_struktur_r10_b29.txt')
    run('cek_graf_r07.py',[E/'parse_r10_b29.json',b.D/'graf_keterkaitan_r06_29_33_r10.json'],'cek_graf_r10_b29.txt')
    run('ukur_prosedur_r07.py',[E/'parse_r10_b29.json'],'ukur_prosedur_r10_b29.txt')
    run('ukur_restate_r07.py',[E/'parse_r10_b29.json'],'ukur_restate_r10_b29.txt')
    run('ukur_amplifikasi_r07.py',[E/'parse_r08_b29.json',E/'parse_r10_b29.json'],'amplifikasi_r08_ke_r10_b29.txt')
    run('verifikasi_r07_69.py',[],'verifikasi_historis_r10_b29.txt')
    vd=view/b.D.relative_to(b.ROOT);mapping={}
    for n in range(29,34):
        for kind in ('spec','export'):
            source=b.D/f'{kind}_buku_{n}_r10.json'
            dest=vd/f'{kind}_buku_{n}_r08.json';shutil.copyfile(source,dest)
            mapping[str(dest.relative_to(view))]=str(source.relative_to(b.ROOT))
    for stem in ('graf_keterkaitan_r06_29_33','registry_contoh_r06_29_33','review_authoring_r06_29_33','sumber_pembangunan_r06_29_33','hasil_pembangunan_r06_29_33'):
        source=b.D/f'{stem}_r10.json';dest=vd/f'{stem}_r08.json';shutil.copyfile(source,dest)
        mapping[str(dest.relative_to(view))]=str(source.relative_to(b.ROOT))
    vb=vd/'bukti_r08';vb.mkdir(exist_ok=True)
    parse_src=E/'parse_r10_b29.json';parse_dest=vb/'parse_r08.json'
    shutil.copyfile(parse_src,parse_dest);mapping[str(parse_dest.relative_to(view))]=str(parse_src.relative_to(b.ROOT))
    # The unchanged R08 artifact checker expects {targets:{before,after},book28};
    # adapt only that schema in scratch, with exact hashes of archived R07 and R10.
    target_map={}
    for n in range(29,34):
        rel=Path(b.r09.specs()[n-29]['target'])
        target_map[str(n)]={'before':sha(old/rel),'after':sha(view/rel)}
    hash_alias={'targets':target_map,'book28':sha(view/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md')}
    hash_dest=vb/'hash_target_r08.json';hash_dest.write_text(json.dumps(hash_alias,ensure_ascii=False,indent=2)+'\n')
    mapping[str(hash_dest.relative_to(view))]=dict(adapted_from=str((E/'hash_target_r10_b29.json').relative_to(b.ROOT)),
        schema='R08 compatibility shape; before/after SHA-256 computed from archived commits, no thresholds/status/counts edited.')
    b.dump(E/'mapping_view_r10_b29.json',dict(view=str(view),mapping=mapping,contents_edited=False,
        warning='R08 filenames only inside scratch tree; hash file schema adapted to unchanged R08 checker, values are exact snapshot hashes; no thresholds/status/count claims modified.'))
    run('ukur_audit_r08.py',[view,old,E/'parse_r10_b29.json',E/'parse_r07_b29.json',E/'ukur_auditor_asli_r10_b29.json'],'ukur_auditor_asli_r10_b29.txt')
    run('cek_artefak_r08.py',[view,base,old,E/'parse_r10_b29.json'],'cek_artefak_r08_pada_r10_b29.txt')
    manifest=dict(snapshot=commit,auditor_commit=b.AUDITOR,role='Executor rerun using pinned unchanged Auditor scripts; not an independent review verdict.',
        commands=commands,pinned_files={str(f.relative_to(a.audit_dir)):sha(f) for f in sorted(a.audit_dir.rglob('*')) if f.is_file()},
        limitations=['ukur_audit_r08 hardcodes R08 registry new-case count=0; use the R10 executed case evidence for actual new coverage.',
        'R08 phase/input/status assertions remain unchanged; preserve and report their failures.',
        'Full-corpus audit rerun is for residual measurement after the B29 batch; it cannot close T1-T9.'])
    b.dump(E/'manifest_auditor_r10_b29.json',manifest)


if __name__=='__main__':main()
